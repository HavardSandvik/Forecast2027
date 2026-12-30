import forecast as f, copy
x=next(row for row in f.load() if row['model']=='Astra')
y=dict(x,date='2027-01-03',engine='ChatGPT',outcomes={},probabilities=f.opening('astra')['probabilities'])
f.report(y,x,'astra')
for tweak in [dict(probabilities={}),dict(outcomes={'F01':{'yes':True,'source':'https://example.org','why':'too soon'}}), dict(probabilities=dict(y['probabilities'],F01=0)),dict(probabilities=dict(y['probabilities'],F32=101))]:
    try:f.report(dict(y,**tweak),x,'astra')
    except ValueError:pass
    else:raise AssertionError('Bad snapshot accepted')
print('Probability checks passed')
