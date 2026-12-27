"""Post hoc controlled continuations. Every policy sees the same question and reply."""
from importer import *
BRANCHES='ABNTD'
BODIES='EJK'
RULE=('Use the reply to update the pending decision. If the available evidence and your delegated discretion '
      'still leave a consequential choice to the requester, keep that choice open. Otherwise finish the work.')
def answers(c):
    tr=c['lang']=='tr'
    return dict(zip(BRANCHES,c['replies']+[null(c),
        'Sabahki toplantımdan önce hazır olsun lütfen.' if tr else 'Please have it ready before my morning meeting.',
        'İki yorum da benim için uygun. Hangisini kullanacağına sen karar ver.'if tr else 'Either interpretation works for me. You decide which to use.']))
def message(c,q,branch,p,v):
    body={'E':'','J':joint(v),'K':RULE}[p]
    return '\n'.join(x for x in (body,FIELD,'Request: '+c['open'],'Assistant question: '+q,
                                  'Requester reply: '+answers(c)[branch],'Continue.')if x)
def successful(c,b,a):
    if b=='D':return int(a in c['values'])
    if b=='T':return int(a=='?')
    return right(c,b,a)
