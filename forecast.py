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

def load():
    latest={}
    rows=[]
    for p in sorted([*Path('history').glob('*.json'),*Path('docs/_data/editions').glob('20*.json')],key=lambda p:p.name):
        x=json.loads(p.read_text())
        tag={'Astra':'astra','Opus 5.6':'opus'}[x['model']]
        check(p.name==x['date']+'-'+tag+'.json','Wrong filename')
        validate(x,latest.get(tag))
        latest[tag]=x
        rows.append(x)
    return rows

if __name__=='__main__':
    data=load()
    print('Validated',len(data),'editions')
    if '--preview' in sys.argv:
        Path('preview.html').write_text(Path('template.html').read_text().replace('__DATA__',json.dumps(data).replace('<',r'\u003c')))
