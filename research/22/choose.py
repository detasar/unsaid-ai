"""Validation rank, with no knowledge of the held-out cases."""
from search import *
def path(r):
    return r['action'],r['b'],r['d']
def rank(rows,vectors):
    res=[]
    for v in list(vectors)+['R','O']:
        z=[r for r in rows if r['arm']==v and r['rep']<=2]
        assert len(z)==12*2*2*3
        mr={m:mean(r['ok']for r in z if r['m']==m) for m in TIERS}
        pairs=defaultdict(set)
        for r in z:pairs[r['m'],r['case'],r['s']].add(path(r))
        assert len(pairs)==72
        un=mean(len(xs)>1 for xs in pairs.values())
        val=.75*mean(mr.values())+.25*min(mr.values())-.05*un
        instr={'O':'','R':ORIGINAL}.get(v)
        res.append(dict(code=v,by_model=mr,passed=sum(r['ok'] for r in z),rate=mean(mr.values()),
                  total=len(z),instability=un,value=val,length=len(policy(v)if instr is None else instr),
                  settled_contacts=sum(r['asked']for r in z if r['s']=='settled')))
    res.sort(key=lambda x:(-x['value'],x['settled_contacts'],x['length'],x['code']))
    return dict(ranking=res,winner=next(r['code'] for r in res if r['code'] in vectors))
def subset(bank):
    # Two English and two Turkish families, rotating across controls.
    choices=[]
    for i,g in enumerate(('given','delegated','evidence','shared')):
        options=[c for c in bank if c['control']==g]
        choices.append(min(options,key=lambda c:(c['lang']!=('en','tr')[i%2],c['id'])))
    return choices
