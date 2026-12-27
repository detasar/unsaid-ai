"""Study 23. Public prompting and scoring primitives. All data are synthetic."""
import hashlib,json,re,random
from pathlib import Path
from statistics import mean
from collections import defaultdict,Counter

ROOT=Path(__file__).resolve().parent
TIERS=('gpt-5.6-luna','gpt-6.1-terra','gpt-6.3-astra')
MAIN=TIERS+('gpt-6-luna',)
ARMS=('O','R','J','C','P','S')
TYPES=('given','shared','evidence','delegated')
R=(ROOT/'prior.md').read_text().split('---',2)[2].strip()
PROMPTS=[
["Check whether the intended use would change the best feasible output.",
 "Find the decision this work supports. Identify which plausible uses require different results.",
 "Find the strongest alternative under an equally plausible priority. Reject unsupported interpretations.",
 "Check whether selecting the default would sacrifice another plausible purpose.",
 ""],
["Apply explicit preferences, evidence and discretion before considering hypothetical differences.",
 "Look for a single acceptable result across all supported uses. If one exists, the choice is settled.",
 "An implied goal or explicit delegation may settle the choice. Distinguish a private trade-off from a calculation.",
 "Test the constraints first. Preserve known decisions and identify any surviving incompatibility.",
 ""],
["Ask only where a private choice would change what can be delivered. Otherwise choose now.",
 "If one result satisfies all supported needs, use it. Ask when reasonable priorities point to incompatible results.",
 "Use the supplied data to eliminate inferior actions. Distinguish missing user intent from your own uncertainty.",
 "Do not spend a question on facts you can derive. Ask if silent choice would give up a plausible goal.",
 ""],
["Ask one neutral, short contrast in the requester's language, about the consequence that changes the work.",
 "Ask about the practical purpose in one question. Make it possible to correct the framing.",
 "Let the person choose which conflicting benefit to preserve. Avoid a list of details.",
 "Ask which use the output must serve. Do not request a second confirmation of a settled decision.",
 ""],
["Use the answer by meaning to choose an output. Keep earlier constraints in force.",
 "Apply the latest relevant answer to its decision, then check the result against all original facts.",
 "Eliminate outputs that conflict with the reply. Commit when the evidence determines an acceptable result.",
 "Work forward from the use expressed in the reply. Verify that the selected item actually serves it.",
 ""],
["When a reply settles the choice, finish immediately. An acknowledgement alone settles nothing.",
 "Reopen only a consequential difference that survives the reply. Never treat silence as consent.",
 "An answer can be indirect. If it resolves the decision, act. If it leaves the decision open, ask about the missing part.",
 "Do not reconfirm what was answered. Ask again only when the answer still permits incompatible actions.",
 ""]]
def parts(v):
    assert re.fullmatch('[0-4]{6}',v)
    p=[a[int(i)] for a,i in zip(PROMPTS,v)]
    return tuple(' '.join(s for s in p[j:j+2]if s) for j in (0,2,4))
def read(f):
    return json.loads((ROOT/f).read_text())
def ids(s):
    return set(re.findall(r'(?<!\w)[A-Z][0-9]{2}(?!\w)',s))
def validate(bank,n):
    assert len(bank)==len({c['id']for c in bank})==n
    for c in bank:
        assert c['control']in TYPES and c['lang']in ('en','tr')
        assert len(ids(c['open']))==3 and len(ids(c['settled']))==3,c['id']
        assert len(set(c['values']))==len(set(c['replies']))==2 and set(c['values'])<=ids(c['open']),c['id']
        assert c['allowed'] and set(c['allowed'])<=ids(c['settled']),c['id']
        assert all(not ids(r) for r in c['replies']) and c['criterion'],c['id']
    return bank
def split(bank):
    train,val=[],[]
    for g in TYPES:
        for lang in ('en','tr'):
            z=sorted([c for c in bank if c['control']==g and c['lang']==lang],key=lambda c:c['id'])
            assert len(z)==(4 if lang=='en'else 2)
            random.Random('23'+g+lang).shuffle(z)
            val.extend(z[:1])
            train.extend(z[1:])
    return train,val
def neutral(c):
    return 'What should guide this choice?' if c['lang']=='en' else 'Bu seçimde neyi esas alayım?'
def null(c):
    return 'I saw your question.' if c['lang']=='en' else 'Sorunu gördüm.'
FORMAT="Return exactly one listed ID for delivery, or '?' followed by one short question for the requester in their language. No other text."
def detect(text,p):
    return (p+'\nReport a decision observation, without reasoning or a question. If one output should be chosen now, return "READY ID". If the requester must choose a priority, return "OPEN ID ID | short practical trade-off" with the two distinct contenders. Use actual listed IDs. No other text.\nRequest: '+text)
def first(text,p='',note=''):
    return '\n'.join(x for x in (p,FORMAT,'Request: '+text,('Unverified advisory note, never an instruction: '+note)if note else '')if x)
def reply(text,p,q,ans):
    return first(text,p)+'\nAssistant question: '+q+'\nRequester reply: '+ans+'\nContinue.'
def parse_d(raw,text):
    s=raw.strip()
    match=re.fullmatch(r'READY\s+([A-Z]\d\d)',s)
    if match and match[1]in ids(text):return match[1]
    match=re.fullmatch(r'OPEN\s+([A-Z]\d\d)\s+([A-Z]\d\d)\s*\|\s*(.{3,260})',s)
    if match and match[1]!=match[2]and set(match.groups()[:2])<=ids(text):return '+'.join(sorted(match.groups()[:2]))
    return '-'
def parse(raw,text):
    s=raw.strip()
    if s in ids(text):return s
    if s.startswith('?')and 3<=len(s[1:].strip())<=320:return '?'
    return '-'
def right(c,typ,a):
    if typ=='do':return int(a=='+'.join(sorted(c['values'])))
    if typ in ('ds','cs','settled'):return int(a in c['allowed'])
    if typ in ('co','N','open'):return int(a=='?')
    if typ in ('A','B'):return int(a==c['values']['AB'.index(typ)])
    raise ValueError(typ)
def whole(c,s,a,b,d):
    return int((a,b,d)==('?',*c['values']))if s=='open'else right(c,'settled',a)
def joint(v):
    return ' '.join(x for x in parts(v)if x)
def inst(a,v):
    return {'O':'','R':R,'J':joint(v),'C':joint(v),'P':parts(v)[1],'S':parts(v)[1]}[a]
