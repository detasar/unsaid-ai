"""Adaptive matched search. First two decisions determine every score."""
from protocol import *
def order():
    ids=[c['id']for c in split()[0]]
    rng=random.Random(2401)
    rounds=[]
    while len(rounds)<100:
        rng.shuffle(ids)
        rounds.extend(ids)
    return rounds[:100]
def value(rows,per):
    subset=[r for r in rows if r['rep']<=2]
    assert len(subset)==per*len(TIERS)*12
    losses=Counter({'U':0,'D':0,'S':0,'choice':0})
    out={}
    for m in TIERS:
        rs=[r for r in subset if r['m']==m]
        assert len(rs)==per*12
        flip=mean(len({(a['state'],a['action'])for a in d})>1 for _,d in grouped(rs,'case slot'))
        for r in rs:
            if not r['correct']:losses[r['truth']]+=1
            elif not r['act']:losses['choice']+=1
        out[m]=mean(.7*r['joint']+.3*r['act'] for r in rs)-.025*flip
    return .75*mean(out.values())+.25*min(out.values()),out,dict(losses)
def propose(h):
    if not h:return '00000',0,'seed'
    i=len(h)+1
    rng=random.Random(24701+i)
    seen={r['v']for r in h}
    ranked=sorted(h,key=lambda r:(-r['delta'],len(policy(r['v'])),r['round']))
    parent=rng.choice(ranked[:6])
    loss=h[-1]['loss']
    key=rng.choice([k for k in sorted(loss)if loss[k]==max(loss.values())]) if any(loss.values())else 'explore'
    pos={'U':[0,2,4],'D':[2,3],'S':[0,1],'choice':[1,3,4],'explore':list(range(5))}[key]
    for attempt in range(400):
        v=list(parent['v'])
        slots=[rng.choice(pos)]if i%4 and attempt<8 else rng.sample(range(5),rng.randrange(2,6))
        for j in slots:
            def utility(x):
                gains=[r['delta'] for r in h if r['v'][j]==x]
                return sum(gains)/(len(gains)+5)+rng.gauss(0,.07/(len(gains)+1)**.5)
            v[j]=max((x for x in '01234'if x!=v[j]),key=utility)
        if ''.join(v)not in seen:return ''.join(v),parent['round'],key
    raise RuntimeError('proposal budget exhausted')
def update(h,rows,ref,cid):
    v,p,k=propose(h)
    x,models,loss=value(rows,1)
    base=value(ref,1)[0]
    return dict(round=len(h)+1,parent=p,reason=k,v=v,case=cid,loss=loss,models=models,score=x,base=base,delta=x-base)
def shortlist(h):
    vs=[]
    for j in range(5):
        def est(x):
            d=[r['delta']for r in h if r['v'][j]==x]
            return sum(d)/(len(d)+5)
        vs.append(max('01234',key=est))
    picks=[''.join(vs)]
    for r in sorted(h,key=lambda r:(-r['delta'],len(policy(r['v'])),r['round'])):
        if all(sum(x!=y for x,y in zip(r['v'],s))>=2 for s in picks):picks.append(r['v'])
        if len(picks)==3:break
    assert len(picks)==3
    return picks
def choose(h,rs):
    results=[]
    for v in shortlist(h):
        score,models,_=value([r for r in rs if r['arm']==v],8)
        results.append(dict(v=v,score=score,models=models))
    return sorted(results,key=lambda r:(-r['score'],len(policy(r['v'])),r['v']))
