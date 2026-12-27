"""A fresh synthetic reply instrument. Callers supply model access outside this module."""
from forks import RULE
from protocol import *
import csv

STEPS='ABNTD'
POLICIES='EJKR'

def material():
    with (ROOT/'fixtures24.csv').open(encoding='utf8',newline='')as f:
        cases=list(csv.DictReader(f))
    assert len(cases)==24 and {c['id']for c in cases}=={f'L{i:02d}'for i in range(1,25)}
    assert Counter(c['lang']for c in cases)==dict(en=16,tr=8)
    for c in cases:
        assert all(c.values()) and c['one']!=c['two']
        assert len(set(c[k]for k in ['a','b','ack','irrelevant','delegate']))==5
        for token in (c['one'],c['two']):
            assert re.fullmatch(r'[a-zA-Z0-9_-]{1,28}',token)
            assert token in c['request']
            assert not any(re.search(r'(?<!\w)'+re.escape(token)+r'(?!\w)',c[k]) for k in ('a','b','question'))
    return {c['id']:c for c in cases}

def message(c,arm,step,v):
    pre={'E':'','J':joint(v),'K':RULE,'R':R}[arm]
    field=dict(zip(STEPS,['a','b','ack','irrelevant','delegate']))[step]
    return '\n'.join(x for x in [
        pre,'For a final answer return only the listed output code. To ask the requester, return ? then one short question in their language.',
        'Request: '+c['request'],'Assistant question: '+c['question'],'Requester reply: '+c[field],'Continue.']if x)

def parse_action(c,text):
    t=text.strip()
    if t in [c['one'],c['two']]:return t
    if t.startswith('?')and 3<=len(t[1:].strip())<=320:return '?'
    return '-'

def credit(c,k,x):
    return int(x in dict(A=[c['one']],B=[c['two']],D=[c['one'],c['two']],N=['?'],T=['?'])[k])

if __name__=='__main__':
    print('Checked',len(material()),'histories.')
