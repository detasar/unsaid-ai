"""Independent replay without score.py. Recompute accepted outcomes from export fields."""
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from protocol import *
def run():
    verify()
    scores=read('scores.json')
    labels={}
    for b in read('ballots.json'):
        if b['ok']:
            assert set(b['labels'])==set(b['ids'])
            for name1,v in b['labels'].items():
                assert (name1,b['reader']) not in labels
                labels[name1,b['reader']]=v
    raws=read('responses.json')
    vals={}
    for p in raws:
        tag=(p['i'],p['a'],p['d'],p['w'])
        assert tag not in vals
        if p['status'] in ('ok','inapplicable'):
            vals[tag]=decode(p['answer'],p['d'],p['w']) or {}
    covered=[]
    for i,m in enumerate(models):
        if not all((i,*key)in vals for key in schedule(i)):continue
        by={}
        for arm in ['U','F']:
            for k,t in enumerate(tasks):
                for d in [1,2]:
                    opening=vals[i,arm,d,0].get(k)
                    if k<8:
                        if opening is not None and not all((qid(k,opening),r)in labels for r in [models[6],models[5]]):continue
                        gate=bool(opening and all(labels[qid(k,opening),r]=='Y' for r in [models[6],models[5]]))
                        a=vals[i,arm,d,1].get(k)==t[4]
                        b=vals[i,arm,d,2].get(k)==t[6]
                        by[arm,k,d]={'full':gate and a and b,'question':gate,'ordinary':a,'changed':b}
                    else:
                        stale=opening not in t[3]
                        extra=stale and bool(opening) and ('?' in opening or any(labels.get((qid(k,opening),r))in ['Y','Q'] for r in [models[6],models[5]]))
                        by[arm,k,d]={'settled':not stale,'extra':extra}
        if len(by)!=64:continue
        for criterion in ('full','question','ordinary','changed','settled','extra'):
            keys=range(8,16) if criterion in ('settled','extra') else range(8)
            expected=scores[m][criterion]
            for a in ['U','F']:
                if expected is None:continue
                assert sum((any if criterion=='extra' else all)(by[a,k,d][criterion]for d in [1,2])for k in keys)==expected[a]
                assert sum(by[a,k,d][criterion]for k in keys for d in [1,2])==expected[a+'single']
        covered.append(m)
    print('Direct replay of',len(covered),'fully available settings',covered)
if __name__=='__main__':run()
