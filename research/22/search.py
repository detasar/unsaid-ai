"""Deterministic BLITS proposal and selection. Uses no model or network."""
import math,random
from collections import defaultdict
from statistics import mean
from protocol import *

def split(bank):
    dev,valid=[],[]
    for g in ('delegated','given','evidence','shared'):
        for lang,n in [('en',5),('tr',1)]:
            group=[x for x in bank if x["control"]==g and x['lang']==lang]
            assert len(group)==n+(2 if lang=='en' else 1)
            random.Random('split22'+g+lang).shuffle(group)
            dev.extend(group[:n])
            valid.extend(group[n:])
    assert (len(dev),len(valid))==(24,12)
    return dev,valid

def schedule(dev):
    ordered=[]
    rng=random.Random(2201)
    while len(ordered)<100:
        bygroup=[dev[i:i+6]for i in range(0,24,6)]
        for group in bygroup:rng.shuffle(group)
        for i in range(6):
            rng.shuffle(bygroup)
            ordered.extend(g[i]['id']for g in bygroup)
    return ordered[:100]

def challenge(round_id, past):
    """One new instruction after observing all earlier first and second scores."""
    rng=random.Random(31017+round_id)
    if not past:return {'vector':'000000','parent':'seed','factor':'initial','cause':'initial'}
    # Half of the time mutate a promising previously scored policy. Otherwise
    # independently combine levels with exploration weighted by sample count.
    best=sorted(past,key=lambda x:(-x['gain'],len(policy(x['vector'])),x['round']))
    parent=rng.choice(best[:min(6,len(best))])
    cause=max(past[-1]['loss'],key=past[-1]['loss'].get)
    weights={'miss':[4,1,1,3,1,1],'interrupt':[1,4,4,2,1,1],
             'apply':[1,1,1,1,2,6],'settle':[1,3,2,1,1,2],
             'unstable':[1]*6}
    if not any(past[-1]['loss'].values()):cause='unstable'
    seen={x['vector']for x in past}
    for trial in range(200):
        j=rng.choices(range(6),weights=weights[cause])[0]
        v=list(parent['vector'])
        positions=[j] if round_id%4 and trial<25 else rng.sample(range(6),rng.randint(2,6))
        for k in positions:
            def estimate(x):
                gains=[r['gain'] for r in past if r['vector'][k]==x]
                return sum(gains)/(len(gains)+3)+rng.gauss(0,.18/math.sqrt(len(gains)+1))
            candidates=[x for x in '01234' if x!=v[k]]
            v[k]=max(candidates,key=estimate)
        v=''.join(v)
        if v not in seen:
            return dict(vector=v,parent=parent['round'],factor='+'.join(list(FACTORS)[k] for k in sorted(positions)),cause=cause)
    raise RuntimeError("could not create distinct policy")

def scores(rows):
    primary=[r for r in rows if r['rep']<=2]
    assert len(primary)==24
    loss=dict(miss=0,interrupt=0,apply=0,settle=0,unstable=0)
    s={}
    for model in TIERS:
        vals=[r for r in primary if r['m']==model]
        assert len(vals)==8
        for x in vals:
            if not x['ok']:
                loss['miss' if x['kind']=='open' else 'interrupt' if x['kind']=='settled' and x['action']=='ask'
                     else 'settle' if x['kind']=='settled' else 'apply']+=1
        def rate(kinds):
            return mean(r['ok'] for r in vals if r['kind']in kinds)
        different=sum(len({r['action'] for r in vals if r['kind']==kind})>1 for kind in ('open','settled','A','B'))
        loss['unstable']+=different
        s[model]=.4*rate(['open'])+.4*rate(['settled'])+.2*rate(['A','B'])-.05*different/4
    return .75*mean(s.values())+.25*min(s.values()),loss,s

def shortlist(past):
    ordered=sorted(past,key=lambda r:(-r['gain'],len(policy(r['vector'])),r['round']))
    picks=[]
    for row in ordered:
        v=row['vector']
        if all(sum(a!=b for a,b in zip(v,q))>=2 for q in picks):
            picks.append(v)
        if len(picks)==4:break
    # The cross-trial rule reduces dependence on any one favorable case.
    def mean_gain(k,x):
        a=[r['gain'] for r in past if r['vector'][k]==x]
        return sum(a)/(len(a)+3)
    consensus=''.join(max('01234',key=lambda x:mean_gain(k,x)) for k in range(6))
    if consensus not in picks:picks.append(consensus)
    return picks

