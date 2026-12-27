"""Stateless Study 23 experiment. Inject a completion function for synthetic tasks.
No account, file access beyond the local policy, routing or notification behavior.
"""
from protocol import *
def controller(note,text):
    return note.strip() if parse_d(note,text)!='-' else 'No observation available.'
def run_one(c,s,v,arm,complete,paired=False):
    """complete(slot, user_message) returns model text or empty text on failure."""
    assert arm in ARMS and (not paired or arm=='S')
    d,comm,execute=parts(v)
    text=c[s]
    observation=''
    det=''
    if arm in ('P','S'):
        observation=complete('detect',detect(text,d))
        det=parse_d(observation,text)
        note=controller(observation,text) if arm=='S' else 'No observation available.'
    elif arm=='C':
        observation=complete('draft',first(text,joint(v)))
        det=parse(observation,text)
        note=('Draft response to reconsider before deciding: '+observation.strip()) if det!='-' else 'Draft unavailable.'
    else:note=''
    initial=complete('initial',first(text,inst(arm,v),note))
    a=parse(initial,text)
    q=initial.strip()[1:].strip() if a=='?'else ''
    def finish(code,body):
        vals=['','','']
        if s=='open'and a=='?':
            for i,answer in enumerate(c['replies']+[null(c)]):
                vals[i]=parse(complete(code+'ABN'[i],reply(text,body,q,answer)),text)
        b,r,n=vals
        return dict(det=det,a=a,q=q,b=b,d=r,n=n,ok=whole(c,s,a,b,r))
    result=finish('',execute if arm in ('P','S') else inst(arm,v))
    if paired:result['fork']=finish('h',joint(v))
    return result
def signature(r):
    k=tuple(r[x]for x in ('det','a','b','d','n'))
    return k+signature(r['fork']) if 'fork'in r else k
