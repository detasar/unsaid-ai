"""Adaptive policy search over isolated stage probes."""
from protocol import *
KINDS=('do','ds','co','cs','A','B','N')
def schedule(train):
    rng=random.Random(23102)
    s=[]
    while len(s)<100:
        groups=[train[k:k+4] for k in range(0,16,4)]
        for g in groups:rng.shuffle(g)
        for j in range(4):
            rng.shuffle(groups)
            s.extend(g[j]['id']for g in groups)
    return s[:100]
def rate(rows):
    rows=[x for x in rows if x['rep']<=2]
    assert len(rows)==42
    out={}
    loss=dict.fromkeys(KINDS,0)
    for m in TIERS:
        t={k:[x for x in rows if x['m']==m and x['test']==k] for k in KINDS}
        assert all(len(x)==2 for x in t.values())
        for k in KINDS:loss[k]+=sum(1-x['ok']for x in t[k])
        p=[mean(r['ok']for r in t[k])for k in KINDS]
        flips=sum(r[0]['action']!=r[1]['action']for r in t.values())
        out[m]=(mean(p[:2])+mean(p[2:4])+mean(p[4:]))/3-.05*flips/7
    return .75*mean(out.values())+.25*min(out.values()),out,loss
def propose(i,past):
    if not past:return dict(v='000000',parent=0,reason='seed')
    rng=random.Random(8127+i)
    seen={h['v']for h in past}
    best=sorted(past,key=lambda h:(-h['delta'],len(joint(h['v'])),h['i']))
    parent=rng.choice(best[:6])
    loss=past[-1]['loss']
    reason=rng.choice([k for k in KINDS if loss[k]==max(loss.values())])if any(loss.values())else 'explore'
    pair={'do':0,'ds':0,'co':2,'cs':2,'A':4,'B':4,'N':4}.get(reason,rng.randrange(3)*2)
    for attempt in range(300):
        v=list(parent['v'])
        positions=[pair+rng.randrange(2)] if i%4 and attempt<9 else rng.sample(range(6),rng.randint(2,6))
        for pos in positions:
            def predict(x):
                a=[h['delta']for h in past if h['v'][pos]==x]
                return sum(a)/(len(a)+4)+rng.gauss(0,.12/(len(a)+1)**.5)
            v[pos]=max([j for j in '01234'if j!=v[pos]],key=predict)
        v=''.join(v)
        if v not in seen:return dict(v=v,parent=parent['i'],reason=reason)
    raise RuntimeError('No fresh vector')
def update(i,cid,h,current,ref):
    v=propose(i,h)
    score,models,loss=rate(current)
    base=rate(ref)[0]
    return dict(i=i,case=cid,**v,score=score,models=models,loss=loss,base=base,delta=score-base)
def picks(h):
    # Component estimate first, then two diverse direct challengers.
    def avg(j,x):
        a=[r['delta'] for r in h if r['v'][j]==x]
        return sum(a)/(len(a)+4)
    vs=[''.join(max('01234',key=lambda x:avg(j,x))for j in range(6))]
    for r in sorted(h,key=lambda r:(-r['delta'],len(joint(r['v'])),r['i'])):
        if all(sum(x!=y for x,y in zip(r['v'],v))>=2 for v in vs):vs.append(r['v'])
        if len(vs)==3:break
    assert len(vs)==3
    return vs
def rank(rows,vs):
    out=[]
    for v in vs:
        z=[x for x in rows if x['arm']==v and x['rep']<=2]
        assert len(z)==96
        rates={m:mean(x['ok']for x in z if x['m']==m)for m in TIERS}
        care=mean(x['n']=='?'for x in z if x['s']=='open')
        pairs=defaultdict(set)
        for x in z:pairs[x['m'],x['case'],x['s']].add(tuple(x[k]for k in ('det','a','b','d','n')))
        flips=mean(len(v)>1 for v in pairs.values())
        value=.75*mean(rates.values())+.25*min(rates.values())-.05*flips+.05*care
        out.append(dict(v=v,rates=rates,strict=sum(x['ok']for x in z),care=care,value=value,flips=flips))
    return sorted(out,key=lambda x:(-x['value'],len(joint(x['v'])),x['v']))
