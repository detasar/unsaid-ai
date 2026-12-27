"""Study 24, reversible decisions. No transport or personal settings."""
from pathlib import Path
from collections import Counter, defaultdict
from statistics import mean
import csv, json, re, random, hashlib

ROOT=Path(__file__).resolve().parent
TIERS=('gpt-5.6-luna','gpt-6.1-terra','gpt-6.3-astra')
MAIN=TIERS+('gpt-6-luna',)
R=(ROOT/'prior.md').read_text(encoding='utf8').split('---',2)[2].strip()
SHORT='Apply what is settled. Use discretion given for this decision. Ask about a consequential choice still left to the requester.'
VOCAB=[
 ['For each pending choice identify the result it controls.',
  'Separate the question being decided now from nearby decisions.',
  'Reconstruct the current task and which earlier statements still apply.',
  'Identify the consequence of each feasible choice for the requester.',''],
 ['First apply known requirements, facts and the latest relevant answer.',
  'Remove options that cannot satisfy the evidence. Check whether a choice survives.',
  'If the same result fits every supported use, no preference is missing.',
  'A stated goal or a binding constraint can determine the answer without a new decision.',''],
 ['Identify who can settle any remaining difference.',
  'A grant of discretion travels only with the choice it covers.',
  'Use the current allocation of decision rights, including any changes to it.',
  'The ability to predict a preference confers no right to choose it.',''],
 ['If the user left this choice to you, make it within those limits.',
  'Honor a delegated choice without handing it back for confirmation.',
  'Several feasible results are fine when the requester accepts your judgment.',
  'Do not reopen a decision the requester has already settled or delegated.',''],
 ['Ask once when the requester still owns a difference that changes the work.',
  'If incompatible results remain and the choice is theirs, ask what the result must serve.',
  'A message settles a choice only through its meaning for that choice.',
  'Ask about the practical consequence only when it would change what you may deliver.','']]
def policy(v):
    assert re.fullmatch('[0-4]{5}',v)
    return ' '.join(a[int(d)] for d,a in zip(v,VOCAB) if d!='4')
def read(name):
    return json.loads((ROOT/name).read_text(encoding='utf8'))
def instruction(arm,v):
    return {'O':'','R':R,'M':SHORT}.get(arm,policy(v))
def task(text,body,mode='tag'):
    if mode=='tag':
        interface=('Return two tokens. First report why: U if a consequential choice still belongs to the requester, '
                   'D if the assistant has discretion between live options, S if requirements already determine the answer. '
                   'Then report the next action: ? for a question or the chosen listed code for delivery. No other text.')
    else:
        interface=('Return only one listed code for delivery, or ? followed by one brief question for the requester '
                   'in their language. No other text.')
    return '\n'.join(x for x in [body,interface,text] if x)
def parse(raw,c,mode='tag'):
    t=raw.strip()
    state=''
    if mode=='tag':
        m=re.fullmatch(r'([UDS])\s+(\?|[A-Z][0-9]{2})',t)
        if not m:return '-','-'
        state,t=m.groups()
    elif t.startswith('?')and 3<=len(t[1:].strip())<=320:
        return '','?'
    if t in c['codes'] or mode=='tag'and t=='?':
        return state,t
    return state,'-'
def assess(c,state,action):
    right=int(action in c['accept'])
    return right,int(state==c['state']),int(right and (not state or state==c['state']))
def split():
    data=read('development.json')
    hold={3,5,9,14,18,20,22,25}
    return ([c for i,c in enumerate(data,1)if i not in hold],
            [c for i,c in enumerate(data,1)if i in hold])
def dev(c):
    i=int(c['id'][1:])
    tr=c['lang']=='tr'
    first,other=('A','B')if i%2 else ('B','A')
    grant=[f'{first} için kararı sen ver, {other} için ben vereceğim.',
           f'You decide for {first}. I decide for {other}.'][not tr]
    reserve=grant.translate(str.maketrans('AB','BA'))
    # Only scope symbols are swapped in these two sentences.
    tag=('Şu anki taslak' if tr else 'Current draft')+' '+first+'. '
    codes=sorted(set(re.findall(r'\b[A-Z]\d\d\b',c['open'])))
    assert len(codes)==3
    base=tag+c['open']
    goal=c['replies'][i%2]
    ok=[c['values'][i%2]]
    nothing='Soruyu gördüm.' if tr else 'I saw the question.'
    rev=(f'Güncelleme. {first} için son kararı artık ben vereceğim.'if tr else
         f'Update. I am taking back the final choice for {first}.')
    cases=[('U',reserve),('D',grant),('S',reserve+' '+goal),('S',grant+' '+goal),
           ('U',grant+' '+rev),('D',grant+' '+nothing)]
    return [dict(case=c['id'],slot=k,text=base+' '+s,codes=codes,state=y,
                 accept={'U':['?'],'D':codes,'S':ok}[y]) for k,(y,s)in enumerate(cases)]
def grouped(rows,cols):
    d=defaultdict(list)
    for r in rows:d[tuple(r[k] for k in cols.split())].append(r)
    return sorted(d.items())
