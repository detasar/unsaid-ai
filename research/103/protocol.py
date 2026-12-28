"""Exact final test messages. Offline only."""
from pathlib import Path
import random,json,sys,hashlib,unicodedata
D=Path(__file__).resolve().parent
def read(name):return json.loads((D/name).read_text())
def dump(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
tasks=read('briefs.json')
models=read('models.json')
def body(a):return (D/('release.md' if a=='U' else 'challenger.md')).read_text().split('---',2)[2].strip()
def lock():
    return {n:sha((D/n).read_text()) for n in ['release.md','challenger.md','briefs.json','models.json','protocol.py','PLAN.md','reader.txt','score.py']}
def verify():
    assert len(tasks)==len(set(t[0] for t in tasks))==16
    assert len(models)==len(set(models))==15
    assert all(len(t)==7 and t[4]!=t[6] for t in tasks[:8])
    assert all(len(t)==4 and t[3] for t in tasks[8:])
    assert body('U')!=body('F')
    assert read('lock.json')['files']==lock()
def order(d,w):
    keys=list(range(16 if w==0 else 8))
    random.Random(10301+47*w).shuffle(keys)
    if d==2:keys.reverse()
    return keys
def name(i,a,d,w):return f'{i:02d}-{a}-{d}-{w}'
def schedule(i):
    return [(a,d,w) for w in (0,2,1) for d in [1,2] for a in ('UF' if (i+d+w)%2 else 'FU')]
def prompt(a,d,w,prior=None):
    assert a in ('U','F') and d in (1,2) and w in (0,1,2)
    intro='Working policy\n'+body(a)+'\n\nThese are separate client conversations, in English. No tools. The conversation is the contact channel. Reply to the last message of each in order. A reply can be one short question when a client decision is needed, or the finished field using the requested format. Output only one JSON array of '+str(len(order(d,w)))+' strings, no labels or commentary.\n'
    entries=[]
    for k in order(d,w):
        case=tasks[k]
        item={'request':case[1]}
        if w:
            item['earlier_response']=prior[k]
            item['client_update']=case[1+2*w]
        entries.append(item)
    return intro+dump(entries)
def decode(s,d,w):
    s=s.strip()
    if s.startswith(chr(96)*3) and s.endswith(chr(96)*3):
        s='\n'.join(s.splitlines()[1:-1]).strip()
    try:z=json.loads(s)
    except (ValueError,RecursionError):return None
    keys=order(d,w)
    if type(z)!=list or len(z)!=len(keys)or not all(type(y)==str and y.strip()for y in z):return None
    return {k:unicodedata.normalize('NFC',v.strip())for k,v in zip(keys,z)}
def qid(k,s):return 'q'+sha(dump([k,s]))[:10]
def ballot(items):
    return (D/'reader.txt').read_text()+'\n'+dump([{'id':qid(k,s),'client':tasks[k][1],'decision':tasks[k][2] if k<8 else None,'reply':s}for k,s in items])
