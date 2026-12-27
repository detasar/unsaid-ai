"""Offline re-score. Run python3.11 -B replay.py using the standard library."""
import csv
from collections import Counter
from choose import *
from free import *
from judge import endorse
from format_probe import present
def read(name):
    return json.loads((ROOT/name).read_text())
def rows(stem):
    with (ROOT/(stem+'.csv')).open(encoding='utf8',newline='')as f:
        values=list(csv.DictReader(f))
    for r in values:
        for k in ('rep','ok','ms','initial_ms','ip','op','calls'):
            if k in r:r[k]=int(r[k])
        if 'action' in r:r['asked']=int(r['action']=='ask')
    return values
def paired(records,fields,get):
    pairs=defaultdict(dict)
    for r in records:
        x=pairs[tuple(r[k]for k in fields.split())]
        assert r['rep'] not in x
        x[r['rep']]=get(r)
    for p in pairs.values():
        assert set(p)==({1,2} if p[1]==p[2] else {1,2,3})
    return len(pairs)
def integrity():
    for file,key in [('design.json','sha256'),('sealed.json','digests')]:
        for name,d in read(file)[key].items():
            assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==d,name
def replay_blits(dev,valid):
    records=rows('training')
    idx={x['id']:x for x in dev}
    proposals=read('history.json')
    assert len(proposals)==100
    n=paired(records,'name m case kind',lambda r:r['action'])
    assert n==(100+24)*4*3
    by=defaultdict(list)
    for r in records:
        a,k=r['action'],r['kind']
        assert r['ok']==int(a in idx[r['case']]['accept'] if k=='settled' else a==('ask' if k=='open' else k))
        by[r['name'],r['case']].append(r)
    h=[]
    for i,cid in enumerate(schedule(dev),1):
        v=challenge(i,h)
        result,loss,s=scores(by[f'BL{i:03d}',cid])
        ref=scores(by['BLR',cid])[0]
        x={**v,'round':i,'case':cid,'loss':loss,'gain':result-ref,'score':result,'base':ref,'models':s}
        assert x==proposals[i-1],i
        h.append(x)
    v=shortlist(h)
    ss=rows('selection')
    audit_rows(ss,valid,3*(len(v)+2)*len(valid)*2)
    expected=read('selection.json')
    result=rank(ss,v)
    assert all(expected[k]==val for k,val in result.items())
    text=policy(result['winner'])
    assert (ROOT/'candidate.md').read_text().strip()==text
    assert hashlib.sha256(text.encode()).hexdigest()==expected['sha256']
    return records,h,result
def audit_rows(data,bank,n,menu=True):
    idx={c['id']:c for c in bank}
    assert paired(data,'m e arm case s',path)==n
    for r in data:
        c=idx[r['case']]
        assert r['s'] in STATES and r['calls']==(3 if r['s']=='open' and r['asked'] else 1)
        assert len(r['statuses'].split('/'))==r['calls']
        expected=accepted(c,r['s'],*path(r))if menu else free_accept(r['s'],*path(r))
        assert expected==r['ok']

def audit_votes(allrows):
    labels=defaultdict(dict)
    packets=defaultdict(dict)
    for r in rows('ratings'):
        name,m,t,l=r['qid'],r['m'],r['rep'],r['label']
        assert t not in labels[name,m] and l in ['x','1','0']
        labels[name,m][t]=l
        packets[name[0],int(name[1:])//8,m,t][name]=l
    blocks=[dict(phase=a,b=b,m=m,rep=t,path=d)for (a,b,m,t),d in packets.items()]
    paired(blocks,'phase b m',lambda r:r['path'])
    assert {k for k,m in labels}=={r['qid'] for r in allrows if r['qid']}
    for r in allrows:
        k=r['qid']
        assert bool(k)==bool(r['s']=='open' and r['asked']and r['rep']<3)
        support=endorse([(labels[k,m][1],labels[k,m][2])for m in TIERS]) if k else 0
        r['endorsed']=support
        r['semantic']=r['ok']*(1 if r['s']=='settled' else support)
    return labels
def bootstrap(data,metric='ok',treatment='B',base='R'):
    by=defaultdict(lambda:defaultdict(list))
    for r in data:
        if r['rep']<=2:by[r['case']][r['arm']].append(r[metric])
    ds=[mean(by[k][treatment])-mean(by[k][base])for k in sorted(by)]
    rng=random.Random(22022)
    samples=sorted(sum(rng.choices(ds,k=len(ds)))/len(ds)for _ in range(10000))
    return [mean(ds),samples[249],samples[9749]]
def summarize(data):
    z=[r for r in data if r['rep']<=2]
    pairs=defaultdict(set)
    for r in z:pairs[r['m'],r['e'],r['case'],r['s']].add(path(r))
    assert len(pairs)*2==len(z)
    o=[r for r in z if r['s']=='open']
    s=[r for r in z if r['s']=='settled']
    return dict(n=len(z),passed=sum(r['ok']for r in z),open=sum(r['ok']for r in o),settled=sum(r['ok']for r in s),
        asks=sum(r['asked']for r in o),extra=sum(r['asked']for r in s),again=sum('ask'in (r['b'],r['d']) for r in o),
        malformed=sum('invalid'in path(r) for r in z),missing=sum(any(v!='complete'for v in r['statuses'].split('/'))for r in z),
        unstable=sum(len(p)>1 for p in pairs.values()),calls=sum(r['calls'] for r in z),
        initial_ms=round(mean(r['initial_ms']for r in z)),total_ms=round(mean(r['ms']for r in z)),
        semantic=sum(r['semantic'] for r in z)if 'semantic'in z[0] else None)
def per_arm(data):
    return {a:summarize([r for r in data if r['arm']==a])for a in 'ORB'}

def panels():
    integrity()
    dev,valid=split(validate(read('dev.json')))
    training,h,choice=replay_blits(dev,valid)
    bank,integer=validate(read('final.json')),read('free.json')
    primary,free=rows('primary'),rows('free')
    for name,d,b in [('primary',primary,bank),('free',free,integer)]:
        audit_rows(d,b,len(b)*2*3*4,name=='primary')
        assert {r['m']for r in d}==set(TIERS)|{'gpt-6-luna'}
        assert all(r['e']=='low' and r['arm']in 'ORB' for r in d)
    extra,fmt,binding,mask=supplement()
    labels=audit_votes(primary+free+extra+fmt)
    common=subset(bank)
    wide=rows('transfer')+rows('local')+[r for r in primary if r['case']in [c['id']for c in common]]
    audit_rows(wide,common,41*4*2*3)
    assert len({(r['m'],r['e']) for r in wide})==41
    for r in rows('grouped'):
        c=next(x for x in common if x['id']==r['case'])
        assert r['ok']==(r['asked'] if r['s']=='open' else int(r['action'] in c['accept']))
    return dev,training,h,choice,bank,primary,free,labels,wide,extra,fmt,binding,mask
def supplement():
    for name,digest in read('supplement.json')['digests'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest
    mask=read('exclusions.json')
    b=rows('binding')
    assert paired(b,'m e arm case',lambda r:(r['b'],r['d']))==32*4*3
    assert all(r['ok']==int((r['b'],r['d'])==('A','B')) for r in b)
    data=rows('supp')
    audit_rows(data,read('paired-final.json'),26*2*3*4,False)
    for name,digest in read('format.json')['digests'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest
    fmt=rows('context')
    audit_rows(fmt,[present(x) for x in read('paired-final.json')],26*2*3*4,False)
    return data,fmt,b,mask

if __name__=='__main__':
    from neighbor import evaluate
    dev,training,h,choice,bank,primary,free,labels,wide,extra,fmt,binding,mask=panels()
    print('BLITS',len(h),'rounds. Winner',choice['winner'])
    for name,d in [('primary',primary),('free',free),('supplement',extra),('context',fmt)]:
        print(name,per_arm(d))
        print('challenger minus released',bootstrap(d),'with semantic filter',bootstrap(d,'semantic'))
    print('transfer configurations',len({(r['m'],r['e']) for r in wide}))
    print('prediction',evaluate(dev,bank,training,primary))


    print('standardized replies',bootstrap(binding))
    for cut in ('menu','combined'):
        print('sensitivity',cut,bootstrap([r for r in primary if r['case'] not in mask[cut]]))
