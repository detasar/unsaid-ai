"""Offline reconstruction of search, decision records and cost. Requires Python 3.11."""
from analysis24 import *
from blits import *
from decimal import Decimal
def verify():
    locks=['search-lock','instrument-lock','test-lock','natural-lock','probe-lock','chat-lock']
    stamps=[]
    for name in locks:
        x=read(name+'.json')
        for f,want in x['sha256'].items():
            assert hashlib.sha256((ROOT/f).read_bytes()).hexdigest()==want,f
        stamps.append(x['utc'])
    stamps.insert(2,read('choice.json')['utc'])
    assert stamps==sorted(stamps)
def checks(rs,cols,fn):
    for k,g in grouped(rs,cols):
        g.sort(key=lambda r:r['rep'])
        assert [r['rep']for r in g]==([1,2]if fn(g[0])==fn(g[1])else [1,2,3]),k
def search():
    trials=list(records('trials'))
    devs={c['id']:dev(c)for group in split()for c in group}
    seen=set()
    for x in trials:
        c=devs[x['case']][x['slot']]
        assert c['state']==x['truth']
        assert (x['act'],x['correct'],x['joint'])==assess(c,x['state'],x['action'])
        if x['rep']==1:seen.add(tuple(x[k]for k in 'group arm case slot m'.split()))
    checks(trials,'group arm case slot m',lambda r:(r['state'],r['action']))
    train,selection=split()
    def matrix(group,arms,cs):
        return {(group,a,c['id'],k,m)for a in arms for c in cs for k in range(6)for m in TIERS}
    want=matrix('ref',['R'],train)
    h=[]
    parts=dict((k[0],g)for k,g in grouped(trials,'group'))
    for i,cid in enumerate(order(),1):
        name=f'b{i:03d}'
        v=propose(h)[0]
        want.update(matrix(name,[v],[{'id':cid}]))
        h.append(update(h,parts[name],pick(parts['ref'],case=cid),cid))
    assert h==read('history.json') and len(set(x['v']for x in h))==100
    want.update(matrix('select',shortlist(h),selection))
    assert want==seen
    rank=choose(h,parts['select'])
    f=read('choice.json')
    assert f['v']==rank[0]['v'] and rank==f['ranking'] and policy(f['v'])==f['text']
    print('100 adaptive rounds, selected',f['v'],len(trials),'search requests')
    return trials

def verify_panel(name):
    xs=panel(name,True)
    cs=index()
    checks(xs,'case slot arm e m',signature)
    subset=[r for r in xs if r['rep']==1]
    arms='RB'if name in ('factor','pro','wide')else ARMS
    models=[(m,'low')for m in MAIN]
    slots={'tag':range(12),'natural':[0],'informal':[0],'factor':CROSSED}.get(name,UNTAGGED)
    cases=[c['case']for c in natural()]if name in ('natural','informal')else [c['id']for c in bank()]
    if name in ('wide','pro'):
        cases=['H01','H20']
        models=[(m,e)for m,e in configurations(read('inventory.json'))if(m,e)not in models and m.endswith('-pro')==(name=='pro')]
    assert {(x['case'],x['slot'],x['arm'],x['m'],x['e'])for x in subset}=={
        (i,k,a,m,e)for i in cases for k in slots for a in arms for m,e in models}
    for x in xs:
        c=cs[x['case'],x['slot']]
        assert x['truth']==c['state'] and x['action']in c['codes']+['?','-']
        if name=='factor'and x['state']!='-':
            assert x['state']==('S'if x['resolution']=='F'else 'U'if x['owner']=='U'else'D')
        if name in ('free','informal'):assert not x['state']
        assert x['initial_status'] and (x['initial_status']=='complete'or x['action']=='-')
        fork=name=='free'and x['truth']=='U'and x['asked']
        for k in 'abn':
            assert bool(x[k])==bool(x[k+'_status'])==bool(fork)
            if fork:assert x[k]in c['codes']+['?','-']
        assert bool(x['qid'])==bool(fork and x['rep']<3)
    print(name,len(subset)*2,'scored',len(xs)-2*len(subset),'diagnostic starts')
    return xs
def review(xs):
    d,items=votes()
    assert Counter(x['kind']for x in items if x['kind']!='real')=={'positive':26,'negative':26}
    assert {(x['qid'],x['case'])for x in items if x['kind']=='real'}=={(x['qid'],x['case'])for x in xs if x['qid']}
    rs=list(records('votes'))
    checks(rs,'packet m',lambda r:r['votes'])
    chunks=defaultdict(dict)
    for x in items:
        p,j=map(int,x['qid'][1:].split('n'))
        chunks[p][j]=x['case']
    assert {(r['packet'],r['m'])for r in rs}=={(i,m)for i in chunks for m in TIERS}
    for r in rs:
        g=chunks[r['packet']]
        assert len(set(g.values()))==len(g)<=6 and len(g)==len(r['votes'])
        assert set(r['votes'])<={'1','0'}or set(r['votes'])=={'x'}
    for ty in ['positive','negative']:
        print(ty,sum(d[x['qid']]for x in items if x['kind']==ty),'of 26 passed')
    return rs
def reconcile(trials,sets,ratings):
    observed=defaultdict(Counter)
    def add(key,x,prefix=''):
        if x[prefix+'status']:
            d=observed[key,x['m'],x[prefix+'status']]
            d['n']+=1
            for k in ['ip','op']:d[k]+=int(x[prefix+k])
    for x in trials:add(x['group'],x)
    for name,xs in sets.items():
        for x in xs:
            for key in ['initial','a','b','n']:add(name,x,key+'_')
    for r in ratings:add('grade',r)
    for nm in ('probe','chat','categories'):
        for x in records(nm):add('categorize'if nm=='categories'else nm,x)
    co=ce=Decimal(0)
    count=0
    for r in records('accounting'):
        key=r['phase'],r['m'],r['status']
        d=observed.pop(key)
        assert all(int(r[k])==d[k] for k in ('n','ip','op'))
        cost=(r['ip']*Decimal(r['rate_in'])+r['op']*Decimal(r['rate_out']))/1000000
        assert cost==Decimal(r['estimate'])<=Decimal(r['ceiling'])
        co+=cost
        ce+=Decimal(r['ceiling'])
        count+=int(r['n'])
    assert not observed and ce<=120
    print('Reconciled',count,'individual calls. Token estimate',co,'USD. Ledger reservation',ce)
def supplements():
    from probe import diagnostic
    from chat import category,stories
    expected={(cell,c['case'],c['slot']):c for cell,c,cap in diagnostic()}
    rs=list(records('probe'))
    assert {(r['cell'],r['case'],r['slot'],r['m'],r['arm'])for r in rs}=={
        (*key,m,a)for key in expected for m in MAIN for a in 'RB'}
    checks(rs,'cell case slot m arm',lambda r:(r['state'],r['action']))
    for r in rs:
        c=expected[r['cell'],r['case'],r['slot']]
        assert r['truth']==c['state'] and r['action']in c['codes']+['-','?']
    rs=list(records('chat'))
    assert {(r['case'],r['m'],r['arm'])for r in rs}=={(c,m,a)for c in stories()for m in MAIN for a in ARMS}
    checks(rs,'case m arm',lambda r:r['category'])
    votes=list(records('categories'))
    checks(votes,'phase packet m',lambda r:r['votes'])
    by=defaultdict(lambda:defaultdict(dict))
    for r in votes:
        assert 1<=len(r['votes'])<=4 and set(r['votes'])<=set('ABQHTOX')
        for j,label in enumerate(r['votes']):
            key=f"{r['phase']}{r['packet']}n{j}"
            by[key][r['m']][r['rep']]=label
    cc=list(records('chat-controls'))
    assert len(cc)==54
    for r in rs+cc:
        if not r['qid']:assert r['category']=='X'
        else:
            group=by.pop(r['qid'])
            assert set(group)==set(TIERS)and category(group)==r['category']
    assert not by
    print('Exploratory probe and chat verified. Chat controls',sum(r['category']==r['expected']for r in cc),'of',len(cc))
def packets():
    ps=list(records('packets'))
    cs=index()
    for (m,),rs in grouped(ps,'m'):
        assert {r['case']for r in rs}=={f'H{1+2*i:02}'for i in range(12)}
        first,second=[sorted((r['case'],r['arm'],r['state'],r['action'])for r in rs if r['rep']==t)for t in [1,2]]
        assert len(first)==len(second)==24
        assert len(rs)==(48 if first==second else 72)
        for r in rs:
            c=cs[r['case'],r['slot']]
            assert int(r['case'][1:])==1+2*r['slot']
            assert assess(c,r['state'],r['action'])[2]==r['joint']
        print(m,{k:fmt([r for r in g if r['rep']<3],'joint')for (k,),g in grouped(rs,'arm')})
if __name__=='__main__':
    verify()
    trials=search()
    result={name:verify_panel(name)for name in 'tag factor free wide pro natural informal'.split()}
    reconcile(trials,result,review(result['free']))
    supplements()
    packets()
    for name in ['tag','factor','free','natural','informal']:
        print(name)
        show(panel(name))
    print('Offline replay passed')
