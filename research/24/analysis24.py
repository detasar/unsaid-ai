"""Study 24. Read normalized decisions only. All rates use the first two trials."""
from instrument import *
from review import approved
from statistics import median
def records(name):
    with (ROOT/(name+'.csv')).open(encoding='utf8',newline='')as f:
        for r in csv.DictReader(f):
            for k in ('slot','rep','packet','joint','act','correct','ms','op','ip'):
                if k in r:r[k]=int(r[k])
            yield r
def index():
    return {(c['case'],c['slot']):c for c in [x for b in bank() for x in contexts(b)]+natural()}
def votes():
    items=list(records('review-items'))
    v=defaultdict(lambda:defaultdict(dict))
    for r in records('votes'):
        for j,d in enumerate(r['votes']):
            q=f"z{r['packet']:04d}n{j}"
            assert r['rep']not in v[q][r['m']]
            v[q][r['m']][r['rep']]=d
    assert set(v)=={r['qid']for r in items}
    return {k:approved(d)for k,d in v.items()},items
def score(x,c,phase,review):
    y=x['truth']
    act,label,joint=assess(c,x['state'],x['action'])
    asked=int(x['action']=='?')
    ok=joint
    val=review.get(x['qid'],0)
    both=int(x['a']==c['codes'][0] and x['b']==c['codes'][1])
    held=int(x['n']=='?')
    axes=fix=role=0
    if phase=='factor':
        role=int(x['owner']==c['owner'])
        fix=int(x['resolution']==('F'if y=='S'else'L'))
        axes=role*fix
        ok=act*axes
    if phase=='free'and y=='U':ok=act*val*both*held
    return dict(x,lang=c['lang'],pair=c['slot']//2,act=act,correct=label,joint=joint,ok=ok,
                asked=asked,useful=val,both=both,held=held,role=role,fix=fix,axes=axes)
def panel(phase,all_reps=False):
    cs=index()
    review=votes()[0]if phase=='free'else {}
    return [score(r,cs[r['case'],r['slot']],phase,review) for r in records('natural-tag' if phase=='natural' else phase)if all_reps or r['rep']<3]
def pick(rs,**kw):
    return [r for r in rs if all(r[k]==v for k,v in kw.items())]
def total(rs,k='ok'):
    return sum(r[k]for r in rs)
def rate(rs,k='ok'):
    return 100*total(rs,k)/len(rs)
def effect(rs,arm='B',ref='R',var='ok'):
    delta=[]
    for _,g in grouped(rs,'case'):
        x,y=pick(g,arm=arm),pick(g,arm=ref)
        assert len(x)==len(y)
        delta.append(rate(x,var)-rate(y,var))
    rng=random.Random(24051)
    boot=sorted(sum(rng.choices(delta,k=len(delta)))/len(delta)for _ in range(10000))
    return mean(delta),boot[249],boot[9749]
def pairs(rs):
    out=[]
    for (m,arm,case,pair,t),g in grouped(rs,'m arm case pair rep'):
        assert len(g)==2
        out.append(dict(m=m,arm=arm,case=case,pair=pair,rep=t,ok=min(x['ok']for x in g),
                        act=min(x['act']for x in g)))
    return out
def broad():
    return panel('wide')+panel('pro')+[r for r in panel('tag')if r['case']in ('H01','H20')and r['slot']in UNTAGGED and r['arm']in 'RB']
def fmt(rows,k='ok'):
    return f'{total(rows,k)}/{len(rows)}'
def show(rs,k='ok'):
    for a,g in grouped(rs,'arm'):
        print(a[0],fmt(g,k),round(rate(g,k),1),dict((y[0],fmt(r,k))for y,r in grouped(g,'truth')))
    print('B−R',tuple(round(d,3)for d in effect(rs,var=k)))
