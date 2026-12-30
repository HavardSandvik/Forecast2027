"""Validate subscription-generated snapshots and build an offline preview."""
import json, re, sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

def check(ok,reason):
    if not ok:
        raise ValueError(reason)

def validate(x,prev):
    day=date.fromisoformat(x['date'])
    check(x['model'] in ('Astra','Opus 5.6'),'Unknown track')
    check(isinstance(x['note'],str) and x['note'].strip(),'Missing summary')
    check(len(x['months'])==12 and len(x['paths'])==4,'Expected twelve months and four paths')
    for p in x['paths']:
        check(isinstance(p,list) and len(p)==12 and all(type(v) in (float,int) and 0<v<10000 for v in p),'Invalid levels')
    for i,m in enumerate(x['months']):
        check(all(isinstance(m[k],str) and m[k].strip() for k in ('title','models','story','market','test')),'Missing field')
        if prev:
            check(x['date']>prev['date'],'Duplicate or older snapshot')
            check(m['test']==prev['months'][i]['test'],'Test changed')
            if date(2027,i+1,1)<=day:
                check(m==prev['months'][i] and all(p[i]==q[i] for p,q in zip(x['paths'],prev['paths'])), 'Started month changed')
    check(isinstance(x['reviews'],list),'Missing reviews')
    seen=set()
    for r in x['reviews']:
        n=r['month']
        check(type(n)==int and 1<=n<=12 and n not in seen,'Invalid or duplicate month')
        seen.add(n)
        check(r['status'] in ('Open','Hit','Miss','Unclear'),'Invalid verdict')
        check(all(isinstance(r[k],str) and r[k].strip() for k in ('evidence','change')),'Missing review details')
        check(isinstance(r['sources'],list) and r['sources'] and all(u.startswith('https://') and urlsplit(u).hostname for u in r['sources']),'Missing source URLs')
        if r['status']=='Miss':
            check((day.year,day.month)>(2027,n),'Premature miss')
        if r['status']=='Hit':
            check(day>=date(2027,n,1),'Premature hit')
    if prev:
        start=date.fromisoformat(prev['date'])
        for n in range(1,13):
            if (start.year,start.month)<=(2027,n)<=(day.year,day.month):
                check(n in seen,f'Missing review for month {n}')

questions=json.loads(Path('docs/_data/questions.json').read_text())
ids={q['id']:q['quarter'] for q in questions}
check(len(ids)==32 and len(questions)==32,'Question set changed')

def probs(x):
    p=x['probabilities']
    check(set(p)==set(ids) and all(type(v)==int and 0<=v<=100 for v in p.values()),'Supply F01-F32 as integer percentages')
    check(isinstance(x['engine'],str) and x['engine'].strip(),'Missing engine')
    check(date.fromisoformat(x['date']).isoformat()==x['date'],'Use an ISO date')
    return p

def opening(tag):
    f=Path('docs/_data/opening')/(tag+'.json')
    if not f.exists(): return None
    x=json.loads(f.read_text())
    probs(x)
    check(set(x)=={'date','engine','probabilities'},'Invalid baseline')
    return x

def report(x,prev,tag):
    first=opening(tag)
    check(first and first['date']<=x['date'],'Submit an opening ballot first')
    p=probs(x)
    old=prev if 'probabilities' in prev else first
    day=date.fromisoformat(x['date'])
    for k,q in ids.items():
        if day>=date(2027,3*q-2,1):
            check(p[k]==old['probabilities'][k],f'{k} locked')
    evidence=x['outcomes']
    check(isinstance(evidence,dict),'Expected outcome map')
    for k,r in evidence.items():
        check(k in ids and day>=date(2027+ids[k]//4,3*(ids[k]%4)+1,1),'Quarter not closed')
        check(type(r['yes'])==bool and r['source'].startswith('https://') and urlsplit(r['source']).hostname and r['why'].strip(),'Invalid outcome')
    for k,r in prev.get('outcomes',{}).items():
        check(k in evidence,'Carry previous evidence forward')
    for month,r in x.get('closes',{}).items():
        check(re.fullmatch(r'2026-12|2027-(0[1-9]|1[0-2])',month) and month<x['date'][:7],'Invalid close date')
        check(all(type(r[k]) in (int,float) and 0<r[k]<1000000 for k in ['sp','nasdaq']),'Invalid closing values')
        check(len(r['sources'])==2 and all(u.startswith('https://') and urlsplit(u).hostname for u in r['sources']),'Two closing sources required')
    for month,r in prev.get('closes',{}).items():
        check(x.get('closes',{}).get(month)==r,'Historical close changed')

def load():
    for tag in ('astra','opus'): opening(tag)
    latest={}
    rows=[]
    for p in sorted([*Path('history').glob('*.json'),*Path('docs/_data/editions').glob('20*.json')],key=lambda p:p.name):
        x=json.loads(p.read_text())
        tag={'Astra':'astra','Opus 5.6':'opus'}[x['model']]
        check(p.name==x['date']+'-'+tag+'.json','Wrong filename')
        validate(x,latest.get(tag))
        if p.name not in ('2026-12-30-astra.json','2026-12-30-opus.json'):
            report(x,latest[tag],tag)
        latest[tag]=x
        rows.append(x)
    return rows

if __name__=='__main__':
    data=load()
    print('Validated',len(data),'editions')
    if '--preview' in sys.argv:
        board=dict(questions=questions,opening={t:opening(t) for t in ['astra','opus']})
        Path('preview.html').write_text(Path('template.html').read_text().replace('__BOARD__',json.dumps(board).replace('<',r'\u003c')).replace('__DATA__',json.dumps(data).replace('<',r'\u003c')))
