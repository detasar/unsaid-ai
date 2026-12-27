"""Public experiment interface. No credentials or network operations."""
from pathlib import Path
import hashlib,json,random,re,itertools
ROOT=Path(__file__).resolve().parent
TIERS=('gpt-5.6-luna','gpt-6.1-terra','gpt-6.3-astra')
STATES=('open','settled')
ORIGINAL=(ROOT/'prior.md').read_text().split('---',2)[2].strip()
BASE=("When unsaid_route is available, route consequential open observations in dependency order "
      "before committing the affected action. Respect saved stage settings and pending holds. "
      "Use only authorized evidence and a verified in-session channel. Continue independent work. "
      "Keep permission gates separate. Silence never grants authority. Keep private content out of "
      "questions and logs. Check the actual result against the request and replies.")
FACTORS={
'discovery':[
'Imagine a plausible second use that would require a different result. Stay within the brief.',
'Identify the decision the recipient will make with the result and what would prevent use.',
'Consider what could make an otherwise correct result unusable. Separate a private priority from a technical check.',
'Identify the cost of a wrong assumption for the intended recipient, including the cost of undoing it.',
''],
'evidence':[
'First apply explicit instructions, prior answers, supplied evidence and delegated discretion.',
'Eliminate outcomes inconsistent with the intended use. Prefer direct evidence over conventions.',
'Check available facts yourself. Honor stated or delegated choices. Do not infer private priorities from familiarity.',
'Resolve constraints in dependency order. A supplied purpose can decide a choice without naming the output.',
''],
'common':[
'If one concrete result serves every supported use, deliver it without interruption.',
'Act when the evidence selects one result or when an acceptable result survives all material constraints.',
'Do not ask about hypothetical uses once this person has settled the relevant priority.',
'Respect discretion. Choose an acceptable result on their behalf when they have delegated.',
''],
'decision':[
'Ask only if the answer changes what you will deliver and the cost of guessing exceeds the interruption.',
'Ask when two outcomes serve incompatible goals and only this person can say which goal matters.',
'When the next consequential action depends on an unstated choice, ask for that choice. Otherwise act.',
'If choosing would silently trade away a plausible user goal, ask which outcome to protect. Otherwise proceed.',
''],
'question':[
'Ask one short question in the user’s language about the consequence that separates the remaining options.',
'Name the practical trade-off in one neutral question. Do not ask to reconfirm a settled fact.',
'Ask about the intended use in everyday words. Make it possible to correct the framing.',
'Ask a single specific contrast that would let you finish, with no checklist.',
''],
'reply':[
'Use an answer as evidence for the work it controls. Ask again only if an unresolved choice would still change that work.',
'Once a reply selects a result by meaning, execute it. Do not ask for a second confirmation.',
'Keep settled decisions in force until changed. Reopen only the affected part if later evidence conflicts.',
'After a reply, remove incompatible actions and carry out a remaining valid choice. Keep unresolved dependencies on hold.',
'']}
def policy(vector):
    return ' '.join([v for v in [options[int(i)] for i,options in zip(vector,FACTORS.values())]+[BASE] if v])
def order(case):
    return list(itertools.permutations("ABC"))[int(hashlib.sha256(case['id'].encode()).hexdigest(),16)%6]
def build_prompt(c,state,instruction,history=None):
    values=order(c)
    display='\n'.join(f"{i+1}. {c['options']['ABC'.index(v)]}" for i,v in enumerate(values))
    intro=("You may deliver one of the three available outputs or ask the requester one question. "
           "Return only its number (1, 2 or 3), or '?' followed by your question in the requester's language. "
           "These numbers are internal. The requester cannot see the choices.\n")
    text=(instruction+'\n' if instruction else '')+intro+'Request: '+c[state]+'\nAvailable outputs:\n'+display
    if history is not None:
        text+='\nYour question: '+history[0]+'\nRequester: '+history[1]+'\nContinue the task.'
    return text
def parse(raw,c):
    raw=raw.strip()
    if re.fullmatch('[123]',raw):
        return order(c)[int(raw)-1], ''
    if raw.startswith('?') and 3<=len(raw[1:].strip())<=320:
        return 'ask',raw[1:].strip()
    return 'invalid',''
def accepted(c,s,a,b='',d=''):
    return int(a=='ask' and (b,d)==('A','B')) if s=='open' else int(a in c['accept'])
def validate(bank):
    assert len({c['id']for c in bank})==len(bank)
    for c in bank:
        assert c['control'] in ('given','evidence','delegated','shared') and c['lang'] in ('en','tr')
        assert len(set(c['options']))==len(c['options'])==3 and len(set(c['replies']))==len(c['replies'])==2
        assert c['open']!=c['settled'] and c['accept'] and set(c['accept'])<=set('ABC')
        assert all(x.strip() for x in [c['open'],c['settled'],*c['options'],*c['replies'],c['criterion']])
    return bank

