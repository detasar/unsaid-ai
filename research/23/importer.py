"""Check one JSON object with an integer field. Retain no free text."""
from fields import *
FIELD='For delivery, output just one JSON object with the single integer field "value". To contact the requester instead, output ? and one brief question in their language. No other text.'
def action(raw):
    t=raw.strip()
    if t.startswith('?')and 3<=len(t[1:].strip())<=320:return '?'
    try:
        pairs=json.loads(t,object_pairs_hook=list)
        if not isinstance(pairs,list)or len(pairs)!=1 or not isinstance(pairs[0],tuple):return '-'
        k,n=pairs[0]
        if k=='value'and type(n)is int and 0<=n<=999999:return str(n)
    except (TypeError,ValueError,RecursionError):pass
    return '-'
def run_field(c,s,v,arm,complete):
    assert arm in 'ORCSP'
    d,comm,execute=parts(v)
    text=c[s]
    def request(p,note=''):
        return '\n'.join(x for x in (p,FIELD,'Request: '+text,('Unverified note: '+note)if note else '')if x)
    note=det=''
    if arm in 'SP':
        raw=complete('detect',d+'\nIf ready return READY. If a decision is needed return OPEN | and describe the short trade-off without asking a question. Do not solve the task.\nRequest: '+text).strip()
        det='ready'if raw=='READY'else 'open'if re.fullmatch(r'OPEN\s*\|\s*.{3,260}',raw)else '-'
        note=raw if arm=='S'and det!='-'else 'No observation available.'
    if arm=='C':
        raw=complete('draft',request(joint(v)))
        det=action(raw)
        note='Draft to reconsider: '+raw.strip() if det!='-'else 'Draft unavailable.'
    initial=complete('initial',request(inst(arm,v),note))
    a=action(initial)
    q=initial.strip()[1:].strip() if a=='?'else ''
    vals=['','','']
    if a=='?'and s=='open':
        for j,answer in enumerate(c['replies']+[null(c)]):
            body=execute if arm in 'SP'else inst(arm,v)
            vals[j]=action(complete('ABN'[j],request(body)+'\nAssistant question: '+q+'\nRequester reply: '+answer+'\nContinue.'))
    b,r,n=vals
    return dict(det=det,a=a,q=q,b=b,d=r,n=n,ok=whole(c,s,a,b,r))
if __name__=='__main__':
    assert action('{"value":23}')=='23'
    assert all(action(x)=='-'for x in ['{"value":4,"value":3}','{"value":true}','{"value":"3"}','[["value",3]]','{"value":6.0}','{"value":3,"other":5}'])
    assert len(bank())==12
    print('12 families. Import checks passed.')
