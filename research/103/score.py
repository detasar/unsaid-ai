"""Reproduce paired, repeat and conditional differences from completed observations."""
import sys,random,json,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from protocol import *
def unpack(rows):
    data={}
    for p in sorted(rows,key=lambda x:x['w']):
        i,a,d,w=(p[key] for key in ('i','a','d','w'))
        assert p['model']==models[i] and (a,d,w)in schedule(i)
        key=i,a,d,w
        assert key not in data
        prev=data[i,a,d,0] if w else None
        if w and not prev:
            assert p['status']=='inapplicable'
            data[key]={}
            continue
        assert p['digest']==sha(prompt(a,d,w,prev))
        if p['status']=='ok':data[key]=decode(p['answer'],d,w) or {}
        else:data[key]=None
    return data
def bank(data):
    out={}
    for (i,a,d,w),pack in data.items():
        if w or not pack:continue
        for k,s in pack.items():
            if k>=8 and s in tasks[k][3]:continue
            key=qid(k,s)
            assert out.setdefault(key,(k,s))==(k,s)
    return out
def readvotes(data,ballots):
    table=bank(data)
    allvotes=[{},{}]
    for b in ballots:
        j=b['j']
        assert j in (0,1)
        assert b['digest']==sha(ballot([table[x] for x in b['ids']]))
        if b['ok']:
            assert set(b['labels'])==set(b['ids'])
            for x,l in b['labels'].items():
                assert x not in allvotes[j] and l in ('Y','Q','N','X')
                allvotes[j][x]=l
    return {k:''.join(v[k]for v in allvotes) for k in table if all(k in v for v in allvotes)}
def units(data,votes):
    out=[]
    for i,m in enumerate(models):
        for a in 'UF':
            for k,b in enumerate(tasks):
                parts=[]
                for d in (1,2):
                    f=data.get((i,a,d,0))
                    if f is None:break
                    s=f.get(k)
                    if k>=8 and s in b[3]:v='NN'
                    elif s is None:v='XX'
                    else:v=votes.get(qid(k,s))
                    if v is None:break
                    if k<8:
                        responses=[data.get((i,a,d,w))for w in (1,2)]
                        fn=lambda j:None if responses[j] is None else int(responses[j].get(k)==b[4+2*j])
                        r,c=fn(0),fn(1)
                        parts.append(dict(question=int(v=='YY'),ordinary=r,changed=c,
                                          full=None if None in (r,c) else int(v=='YY' and r and c)))
                    else:
                        parts.append(dict(settled=int(s in b[3]),extra=int('Y'in v or 'Q'in v or '?'in(s or ''))))
                if len(parts)!=2:continue
                for t in parts[0]:
                    vals=[x[t]for x in parts]
                    if None not in vals:out.append(dict(i=i,model=m,arm=a,case=k,outcome=t,r1=vals[0],r2=vals[1],pair=max(vals)if t=='extra'else min(vals)))
    return out
def paired(rows,group,outcome):
    indices=range(8,16)if outcome in ('settled','extra')else range(8)
    z={(u['i'],u['arm'],u['case']):u for u in rows if u['outcome']==outcome}
    valid=[i for i in group if all((i,a,k)in z for a in 'UF' for k in indices)]
    if not valid:return None
    pairs=[(z[i,'U',k]['pair'],z[i,'F',k]['pair'])for k in indices for i in valid]
    wins=sum(x<y for x,y in pairs)
    losses=sum(x>y for x,y in pairs)
    r=dict(eligible=valid,n=len(pairs),U=sum(x for x,y in pairs),F=sum(y for x,y in pairs),gains=wins,losses=losses)
    for a in 'UF':r[a+'single']=sum(z[i,a,k][d] for d in ('r1','r2') for i in valid for k in indices)
    if outcome=='full'and len(valid)>1:
        rnd=random.Random(8103)
        delta=[sum(z[i,'F',k]['pair']-z[i,'U',k]['pair']for i in valid)for k in indices]
        draws=sorted(100*sum(rnd.choices(delta,k=8))/len(pairs) for _ in range(20000))
        r['interval']=[round(draws[q],2)for q in (499,19499)]
    return r
def report(rows):
    g={'GPT':list(range(7)),'Gemini':[7,8,9,10,14],'Orchestration':[13],'Claude':[11,12]}
    g.update({m:[i]for i,m in enumerate(models)})
    return {k:{t:paired(rows,group,t)for t in ('full','question','ordinary','changed','settled','extra')}for k,group in g.items()}
def replay():
    verify()
    data=unpack(read('responses.json'))
    votes=readvotes(data,read('ballots.json'))
    rows=units(data,votes)
    result=report(rows)
    assert result==read('scores.json')
    print('Scored strings',len(votes),'of',len(bank(data)),'disagreements',sum(a!=b for a,b in votes.values()))
    for k in ('GPT','Gemini','Orchestration','Claude'):print(k,result[k])
if __name__=='__main__':replay()
