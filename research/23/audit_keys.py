"""Read the rendered tasks as delivered, without using the generator."""
import json,re
from pathlib import Path
from collections import Counter
def audit():
    rows=json.loads((Path(__file__).parent/'challenge.json').read_text(encoding='utf-8'))
    assert len({r['id'] for r in rows})==26
    assert Counter(r['lang'] for r in rows)=={'en':19,'tr':7}
    assert Counter(r['control'] for r in rows)==dict(given=6,shared=6,evidence=7,delegated=7)
    for row in rows:
        a,b=row['open'],row['settled']
        assert b.startswith(a+' ')
        t=b[len(a):].strip()
        cards=re.findall(r'\b([A-Z]\d\d) \([^=]+ = (\d+), [^=]+ = (\d+)\)\.',a)
        values={k:(int(g),int(c))for k,g,c in cards}
        assert len(cards)==len(values)==3
        gain={k:x[0]for k,x in values.items()}
        cost={k:x[1]for k,x in values.items()}
        assert len(set(gain.values()))==len(set(cost.values()))==3
        left,right=max(gain,key=gain.get),min(cost,key=cost.get)
        assert left!=right and set(row['values'])=={left,right}
        assert not re.search(r'\b[A-Z]\d\d\b',' '.join(row['replies']))
        nums=[int(n)for n in re.findall(r'(?<!\w)\d+',t)]
        kind=row['control']
        if kind=='given':
            expected={row['values'][row['replies'].index(t)]}
        if kind=='delegated':
            expected={left,right}
        if kind=='evidence':
            threshold,=nums
            if t.startswith(('We need','Alt sınır')):
                candidates=[k for k in values if gain[k]>=threshold]
                expected={min(candidates,key=cost.get)}
            else:
                candidates=[k for k in values if cost[k]<=threshold]
                expected={max(candidates,key=gain.get)}
            assert len(candidates)==2
        if kind=='shared':
            key,=re.findall(r'\b[A-Z]\d\d\b',t)
            replacement,=nums
            if replacement>max(gain.values()):gain[key]=replacement
            else:cost[key]=replacement
            expected={k for k in values if gain[k]==max(gain.values()) and cost[k]==min(cost.values())}
        assert set(row['allowed'])==expected,row['id']
    print('Verified 52 rendered messages. Purpose wording requires a separate semantic check.')
if __name__=='__main__':audit()
