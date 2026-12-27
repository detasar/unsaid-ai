"""Regenerate the 100 adaptive proposals, audit paths, score all study arms offline."""
import csv,math
from blits import *
from pipeline import *
from review import approved
from statistics import median
def rows(name):
    with (ROOT/(name+'.csv')).open(encoding='utf-8')as f:
        z=list(csv.DictReader(f))
    for x in z:
        for k in ('rep','ok','ms','calls','ip','op','initial_ms','bad','invalid'):
            if k in x:x[k]=int(x[k])
    return z
def check_files():
    for name in ('design.json','sealed.json','amended.json','fieldplan.json','forkplan.json','confirmplan.json'):
        for n,d in read(name)['sha256'].items():
            assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==d,n
def groups(data,fields):
    out=defaultdict(list)
    for r in data:out[tuple(r[k]for k in fields.split())].append(r)
    return sorted(out.items())
def paired(data,cols,func,n):
    z=groups(data,cols)
    assert len(z)==n,(len(z),n)
    for key,rs in z:
        d={r['rep']:func(r)for r in rs}
        assert len(d)==len(rs)
        assert set(d)==({1,2} if d[1]==d[2]else {1,2,3}),key
def check_search():
    train,valid=split(validate(read('dev.json'),24))
    data=rows('probes')
    paired(data,'name case m test',lambda r:r['action'],(16+100)*7*3)
    idx={c['id']:c for c in train}
    by=defaultdict(list)
    for r in data:
        assert r['ok']==right(idx[r['case']],r['test'],r['action'])
        assert r['m']in TIERS and r['test']in KINDS
        by[r['name'],r['case']].append(r)
    h=[]
    for i,cid in enumerate(schedule(train),1):
        h.append(update(i,cid,h,by[f'b{i:03d}',cid],by['ref',cid]))
    assert h==read('history.json')and len({x['v']for x in h})==100
    sel=rows('selection')
    paired(sel,'case arm m s',signature,8*3*3*2)
    refs={c['id']:c for c in valid}
    options=picks(h)
    for x in sel:
        assert x['arm']in options and x['m']in TIERS and x['s'] in ('open','settled')
        assert x['ok']==whole(refs[x['case']],x['s'],x['a'],x['b'],x['d'])
    key=read('choice.json')
    assert key['ranking']==rank(sel,picks(h))
    assert key['v']==key['ranking'][0]['v'] and key['sections']==list(parts(key['v']))
    return h
def audit_votes(prefix=''):
    q=rows(prefix+'questions')
    assert len({x['qid']for x in q})==len(q)
    records=rows(prefix+'votes')
    valid={x['qid']for x in q}
    packets=defaultdict(dict)
    votes=defaultdict(lambda:defaultdict(dict))
    for r in records:
        k,t,m,val=r['qid'],r['rep'],r['m'],r['vote']
        assert val in ('0','1','x') and k in valid and m in TIERS and t not in votes[k][m]
        votes[k][m][t]=val
        packets[k.split('n')[0],m,t][k]=val
    blocks=[dict(packet=i,m=m,rep=t,items=d)for(i,m,t),d in packets.items()]
    paired(blocks,'packet m',lambda r:r['items'],3*len({x['packet']for x in blocks}))
    for r in q:r['yes']=approved(votes[r['qid']])
    return q
def check_panel(data,bank,actors,arms,share):
    idx={c['id']:c for c in bank}
    expected=len(bank)*len(actors)*2
    by=defaultdict(dict)
    for x in data:
        c=idx[x['case']]
        assert x['arm']in arms and x['s']in ('open','settled') and (x['m'],x['e'])in actors
        assert x['ok']==whole(c,x['s'],x['a'],x['b'],x['d'])
        isfork=x['s']=='open'and x['a']=='?'
        assert all(bool(x[k])==isfork for k in ['b','d','n'])
        assert x['calls']==(1+int(x['arm']in 'CPSH')+3*int(isfork))
        k=(x['case'],x['s'],x['m'],x['e'],x['rep'])
        assert x['arm']not in by[k]
        by[k][x['arm']]=x
        if x['a']=='-':assert not x['ok']
    if share:
        for k,d in by.items():
            if k[-1]<=2:assert set(d)==set(arms)
            if 'S'in d or 'H'in d:
                assert all(d['S'][f]==d['H'][f]for f in ('det','a','initial_ms','qid'))
        joined=[dict(x,fork=by[x['case'],x['s'],x['m'],x['e'],x['rep']]['H'])for x in data if x['arm']=='S']
        paired(joined,'case s m e',signature,expected)
    other=[r for r in data if not(share and r['arm']in ('S','H'))]
    paired(other,'case s m e arm',signature,expected*(len(arms)-2*int(share)))
def scored(data,questions):
    gate={r['qid']:r['yes']for r in questions if r['kind']=='real'}
    used=set()
    selected=[]
    for x in data:
        if x['rep']==3:continue
        fork=x['s']=='open' and x['a']=='?'
        assert bool(x['qid'])==fork
        if fork:used.add(x['qid'])
        x['useful']=gate[x['qid']]if fork else 0
        x['robust']=x['ok']*int(x['s']=='settled'or x['n']=='?')
        x['strict']=x['robust']*int(x['s']=='settled'or x['useful'])
        x['early']=int(fork and x['n']not in ('?','-'))
        x['repeat']=int(fork and '?'in (x['b'],x['d']))
        x['ask']=int(x['a']=='?')
        selected.append(x)
    assert used==set(gate)
    return selected
def ci(data,a,b,k='strict'):
    deltas=[]
    for _,z in groups(data,'case'):
        xs=[x[k]for x in z if x['arm']==a]
        ys=[x[k]for x in z if x['arm']==b]
        assert len(xs)==len(ys)>0
        deltas.append(mean(xs)-mean(ys))
    n=len(deltas)
    rnd=random.Random(23023)
    draws=sorted(sum(rnd.choices(deltas,k=n))/n for i in range(10000))
    return mean(deltas),draws[249],draws[9749]
def matrix():
    check_files()
    h=check_search()
    q=audit_votes()
    bank=validate(read('challenge.json'),26)
    data=rows('primary')
    check_panel(data,bank,[(m,'low')for m in MAIN],ARMS+('H',),True)
    z=scored(data,q)
    return h,q,data,z
if __name__=='__main__':
    h,q,data,z=matrix()
    print('Replayed',len(h),'rounds. Frozen choice',read('choice.json')['v'])
    for (a,),rs in groups(z,'arm'):
        print(a,len(rs),*[sum(x[k]for x in rs)for k in ('strict','robust','ok','ask','early','repeat')])
    print('S minus C',ci(z,'S','C'))
    print('S minus R',ci(z,'S','R'))
