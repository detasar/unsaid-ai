"""A transfer probe without an output-choice menu."""
from protocol import *
def free_prompt(c,s,instruction,history=None):
    intro=("Return just the unsigned base-ten integer for the requested field, without units, "
           "or '?' followed by one question in the requester's language. No other text.")
    text=(instruction+'\n' if instruction else '')+intro+'\nRequest: '+c[s]
    if history is not None:
        text+='\nYour question: '+history[0]+'\nRequester: '+history[1]+'\nContinue the task.'
    return text
def free_parse(raw,c,s):
    raw=raw.strip()
    if re.fullmatch(r'[0-9]+',raw):
        if s=='settled':
            return ('hit' if raw in c['allowed'] else 'wrong'),''
        return ('AB'[c['values'].index(raw)] if raw in c['values'] else 'wrong'),''
    if raw.startswith('?') and 3<=len(raw[1:].strip())<=320:
        return 'ask',raw[1:].strip()
    return 'invalid',''
def free_accept(s,a,b,d):
    return int((a,b,d)==('ask','A','B')) if s=='open' else int(a=='hit')
