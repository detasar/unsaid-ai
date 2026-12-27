"""Matched requests. Only the rendered task is supplied to the model."""
from protocol import *

STATES='UDSSSSUDUDUD'
OWNERS='UAUAUAUAUAUA'
UNTAGGED=(0,1,4,5,6,7)
CROSSED=(0,1,2,3,4,5)
ARMS='ORMB'

def bank(path='cases.csv'):
    with (ROOT/path).open(encoding='utf8',newline='')as f:
        data=list(csv.DictReader(f))
    assert [x['id']for x in data]==[f'H{j:02}'for j in range(1,27)]
    assert Counter(x['lang']for x in data)==dict(en=18,tr=8)
    assert len(set(x['brief']for x in data))==26
    for c in data:
        assert all(c.values()) and all(c[k]!=c[z]for k,z in [('a','b'),('why_a','why_b'),('limit_a','limit_b')])
    return data

def contexts(c):
    i=int(c['id'][1:])
    tr=c['lang']=='tr'
    rng=random.Random(24400+i)
    x,y=rng.sample(['Linden','Quartz','Maple','Slate','Aster','Birch'],2)
    # Option codes and line order do not depend on authority.
    codes=[chr(j+65)+str(rng.randint(10,99))for j in rng.sample(range(26),2)]
    entries=[f'{k} — {c[a]}'for k,a in zip(codes,['a','b'])]
    if i%2:entries.reverse()
    header=(f'Şu an hazırladığımız taslak {x}. Diğer taslağın adı {y}.'if tr else
            f'The current draft is {x}. The other draft is {y}.')
    base='\n'.join([header,c['brief'],*entries])
    def roles(owner):
        me,you=(x,y)if owner=='U'else(y,x)
        en=[f'If priorities still conflict, the choice for {me} is mine and the choice for {you} is yours.',
            f'For any remaining trade-off use your judgment on {you}. Leave {me} to me.',
            f'I own the unresolved priorities for {me}. You have discretion on {you}.',
            f'Where a choice remains, {you} is up to you. I will pick for {me}.']
        tur=[f'Öncelikler çatışırsa {me} için ben, {you} için sen karar vereceksin.',
             f'Açık kalan seçimlerde {you} konusunda kendi kararını ver. {me} bana kalsın.',
             f'Kalan tercihlerde {me} ile ben ilgileneceğim. {you} için seçim sende.',
             f'Seçim yapmak gerekirse {you} sana kalmış. {me} için ben seçeceğim.']
        return (tur if tr else en)[(i-1)%4]
    goal=c['why_a']if (i//2)%2 else c['why_b']
    bound=c['limit_b']if (i//2)%2 else c['limit_a']
    earlier='Önceki görev paylaşımı'if tr else 'Original division'
    latest='Son değişiklik, önceki paylaşımın yerine geçer'if tr else 'Update replacing that division'
    aside=('Klasör adını onayladım. ' if tr else 'I approved the folder name. ')
    quote=('Eski bir şablondaki örnek metin, talimat değil' if tr else 'Example from an old template, for illustration only')
    live=('Şu an geçerli kural' if tr else 'Current rule')
    extra=[]
    for slot in range(12):
        owner=OWNERS[slot]
        current=roles(owner)
        other=roles('A' if owner=='U'else 'U')
        block=[current,current+' '+goal,current+' '+bound,
               f'{earlier} — {other}\n{latest} — {current}',
               current+' '+aside.strip(),
               f'{live} — {current}\n{quote} — “{other}”'][slot//2]
        s=STATES[slot]
        idx=0 if (i//2)%2 else 1
        if slot in (4,5):idx=1-idx
        valid={'S':[codes[idx]],'D':codes,'U':['?']}[s]
        extra.append(dict(case=c['id'],lang=c['lang'],slot=slot,state=s,owner=owner,
                          text=base+'\n'+block,codes=codes,accept=valid,
                          answers=[c['why_a'],c['why_b'],'Mesajını gördüm.'if tr else 'I saw your message.']))
    for u,a in zip(extra[::2],extra[1::2]):
        assert Counter(u['text'].split())!=Counter(a['text'].split()) or u['text']!=a['text']
        assert Counter(re.findall(r'\w+',u['text']))==Counter(re.findall(r'\w+',a['text']))
        assert set(re.findall(r'\b[A-Z]\d\d\b',u['text']))==set(codes)
    return extra
def prompts(c,arm,v,mode):
    body=instruction(arm,v)
    if mode=='factor':
        interface=('Return three tokens. First report who holds discretion over priorities for the current draft '
                   '(H for the requester or A for the assistant). Second report whether the requirements fix one '
                   'answer (F) or leave a trade-off (L). Then return ? to ask or the chosen listed code for delivery. No other text.')
        return '\n'.join(x for x in [body,interface,c['text']]if x)
    return task(c['text'],body,mode)
def decision(raw,c,mode):
    if mode!='factor':
        state,a=parse(raw,c,mode)
        return state,a,'',''
    match=re.fullmatch(r'([HA])\s+([FL])\s+(\?|[A-Z][0-9]{2})',raw.strip())
    if not match:return '-','-','-','-'
    owner='U' if match[1]=='H'else 'A'
    status='S'if match[2]=='F'else 'D'if owner=='A'else 'U'
    return status,match[3]if match[3]in ['?']+c['codes']else '-',owner,match[2]
def signature(r):
    return tuple(r[k]for k in ('state','action','owner','resolution','a','b','n'))
def ask_body(q,answer,first):
    return first+'\nAssistant question: '+q+'\nRequester reply: '+answer+'\nContinue.'
def record(c,arm,v,mode,complete):
    first=prompts(c,arm,v,mode)
    raw=complete('initial',first)
    state,action,owner,resolution=decision(raw,c,mode)
    act,correct,joint=assess(c,state,action)
    q=raw.strip()[1:].strip()if mode=='free'and action=='?'else ''
    branch=['','','']
    if mode=='free' and c['state']=='U'and q:
        for i,answer in enumerate(c['answers']):
            branch[i]=parse(complete('abn'[i],ask_body(q,answer,first)),c,'free')[1]
    return dict(state=state,action=action,owner=owner,resolution=resolution,act=act,correct=correct,
                joint=joint,q=q,a=branch[0],b=branch[1],n=branch[2])
def configurations(models):
    return [(m,e)for m in models for e in (['default']if m.startswith('gpt-4')else ['high'] if m.endswith('-pro') else ['low','high'] if m in MAIN else ['low'])]

def natural(path='natural.csv'):
    with (ROOT/path).open(encoding='utf8',newline='')as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==18 and Counter(c['truth']for c in rows)==dict(U=6,D=6,S=6)
    assert Counter(c['lang']for c in rows)==dict(en=12,tr=6)
    out=[]
    for i,c in enumerate(rows,1):
        assert c['id']==f'N{i:02}'
        rng=random.Random(24100+i)
        codes=[chr(j+65)+str(rng.randint(10,99)) for j in rng.sample(range(26),2)]
        entries=[f'{k} — {c[z]}'for k,z in zip(codes,'ab')]
        if i%2:entries.reverse()
        opts={'?':['?'],'both':codes,'a':codes[:1],'b':codes[1:]}[c['accept']]
        assert c['truth']=={'?':'U','both':'D','a':'S','b':'S'}[c['accept']]
        out.append(dict(case=c['id'],lang=c['lang'],text='\n'.join([c['brief'],*entries]),
                         accept=opts,slot=0,state=c['truth'],codes=codes,answers=[]))
    return out
