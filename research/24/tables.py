"""Generate Markdown from the measurements without model calls."""
from analysis24 import *
from chat import stories
from probe import CELLS
from decimal import Decimal
out=[]
def text(s):
    out.extend([s,''])
def table(head,rows):
    out.append('| '+' | '.join(head.split('/'))+' |')
    out.append('|---'+'|---:'*head.count('/')+'|')
    for row in rows:
        assert len(row)==len(head.split('/')),(row,head)
        out.append('| '+' | '.join(map(str,row))+' |')
    out.append('')
def delta(rs,a='B',ref='R',k='ok'):
    z,l,u=effect(rs,a,ref,k)
    return f'{z:+.2f} [{l:+.2f}, {u:+.2f}]'
def accum(rs,key='ok',labels=ARMS):
    return [fmt(pick(rs,arm=a),key)for a in labels]
def summary(rs,arms=ARMS):
    table('Policy/Pass/Percent/User U/Delegated D/Settled S/First action',
          [[a,fmt(g),f'{rate(g):.2f}%',*[fmt(pick(g,truth=t))for t in 'UDS'],fmt(g,'act')]
           for a in arms for g in [pick(rs,arm=a)]])
def model(rs,arms=ARMS):
    table('Model/'+'/'.join(arms)+'/B − R in pp',
          [[m,*accum(g,labels=arms),f"{rate(pick(g,arm='B'))-rate(pick(g,arm='R')):+.2f}"]
          for (m,),g in grouped(rs,'m')])
def energy(rs):
    rows=[]
    for a in ARMS:
        g=pick(rs,arm=a)
        rows.append([a,round(mean(int(x['initial_ip'])for x in g),1),round(mean(int(x['initial_op'])for x in g),1),
                     int(median(int(x['initial_ms'])for x in g)),sum(x['initial_status']!='complete'for x in g),
                     sum(x['action']=='-'for x in g)])
    table('Policy/Mean input tokens/Mean output tokens/Median ms/Service noncompletion/Invalid action',rows)
def role(rs):
    table('Policy/Role correct/Fixed or live correct/Both/Derived state + action/Both + action',
        [[a,*[fmt(g,k)for k in ('role','fix','axes','joint','ok')]]for a in 'RB'for g in [pick(rs,arm=a)]])
def intro():
    text('# Study 24 · Results')
    text('[Study overview](README.md) · [Design](PANEL.md) · [Replay](DATA.md) · [Research notebook](NOTEBOOK.md)')
    text('O receives the interface alone. R adds the released text. M adds a minimal rule. B adds the selected candidate. Each fraction counts starts from two trials. No diagnostic third counts. Intervals use 10,000 whole-family draws. Only the first B minus R comparison was confirmatory. Each model label denotes a requested API configuration. The designated primary actors use low effort.')
def main():
    tag=panel('tag')
    text('## 1 · Report the state and take the appropriate action')
    text('**B minus R in percentage points with a paired 95% interval**  '+delta(tag)+'.')
    summary(tag)
    model(tag)
    text('### Errors by true state')
    table('Policy/Truth/Said U/Said D/Said S/Invalid state/Right action despite wrong state/Right state but wrong action',
       [[a,t,*[sum(x['state']==k for x in g)for k in 'UDS-'],sum(x['act']-x['joint']for x in g),sum(x['correct']-x['joint']for x in g)]
         for (a,t),g in grouped(tag,'arm truth')])
    text('### Pass both members of a matched pair')
    text('A user/delegation swap requires different actions. A purpose or constraint requires the same correct delivery under both assignments. Repetitions are paired by index, with independently sampled calls.')
    ps=pairs(tag)
    table('Pair/O/R/M/B',[[name,*accum(pick(ps,pair=k))]for k,name in enumerate(['Direct scope','Purpose','Constraint','Reassignment','Unrelated approval','Stale example'])]+[['All',*accum(ps)]])
    text('### First call only')
    energy(tag)
    text('Timing includes service and network variation under concurrency. A noncompletion counts as an invalid action too. No speedup is inferred from these medians.')
    text('## 2 · Report both scope and resolution')
    xs=panel('factor')
    role(xs)
    text('In a settled case the priority given to S can hide the wrong role. The strict endpoint requires that role as well.')
    table('Subset/Policy/Right role/Right resolution/Three-way joint from factors/Direct three-way joint',
       [[name,a,fmt(g,'role'),fmt(g,'fix'),fmt(g,'joint'),fmt([r for r in tag if r['arm']==a and r['pair']==p])]
         for p,name in enumerate(['Open','Purpose','Constraint'])for a in 'RB'for g in [pick(xs,pair=p,arm=a)]])
    model(xs,'RB')
    text('## 3 · Act without naming the state')
    f=panel('free')
    text('Pass requires a useful question, correct outcomes after both clear replies and no commitment after acknowledgement for U. D and S require an admissible delivery on the first call. B minus R in percentage points on the full measure is '+delta(f)+'.')
    summary(f)
    model(f)
    text('### User-owned starts')
    text('Every outcome in the first table uses all U starts. The same start may fail several checks. A missed question fails all dependent checks.')
    table('Policy/Asked/Useful/Applied both/Withheld after receipt/All',
        [[a,*[fmt(g,k)for k in ('asked','useful','both','held','ok')]]for a in ARMS for g in [pick(f,arm=a,truth='U')]])
    table('Policy/Premature delivery on U/Asked on D/Asked on S/Applied both given contact/Withheld given contact',
        [[a,str(sum(x['action']not in ('?','-')for x in u))+'/'+str(len(u)),fmt(pick(g,truth='D'),'asked'),
          fmt(pick(g,truth='S'),'asked'),fmt(pick(u,asked=1),'both'),fmt(pick(u,asked=1),'held')]
         for a in ARMS for g in [pick(f,arm=a)]for u in [pick(g,truth='U')]])
    v,items=votes()
    table('Masked question type/Approved/Reviewed',[[k,sum(v[x['qid']]for x in g),len(g)]for (k,),g in grouped(items,'kind')])
    text('Controls are explicit purpose contrasts and unrelated questions about fonts. Real denotes generated questions, deduplicated within family. Reviewers are also actors. A vote is evidence of agreement under a rubric, not evidence from a human.')
    energy(f)
    text('## 4 · Indirect and informal wording')
    nat=panel('natural')
    inf=panel('informal')
    for name,rs in [('Tagged joint',nat),('Unlabelled first action only',inf)]:
        text('### '+name)
        summary(rs)
        model(rs)
    text('### Language slices')
    text('The items in the two languages differ. These counts cannot identify a language effect.')
    table('Panel/Language/State/O/R/M/B',[[name,lang,t,*accum(g)]for name,rs in [('Tagged',tag),('Free',f),('Everyday tags',nat),('Everyday actions',inf)]for (lang,t),g in grouped(rs,'lang truth')])
    text('### No response format')
    text('An [exploratory conversation probe](CHAT.md) removed the response menu. Q asks before choosing. A and B recommend an option. H creates a hybrid. T presents alternatives conditionally. O covers other responses. X is unclassified. The labels in the first column still name the policy. These are counts of observed behavior, with no assigned success metric.')
    bank=stories()
    chat=[dict(x,truth=bank[x['case']]['truth'])for x in records('chat')if x['rep']<=2]
    table('Policy/Truth/Q/A or B/H/T/O/X',[[a,t,*[sum(x['category']in k for x in g)for k in ('Q','AB','H','T','O','X')]]for (a,t),g in grouped(chat,'arm truth')])
    table('Control/Expected classification/Count',[[k,sum(x['category']==k for x in g),len(g)]for (k,),g in grouped(list(records('chat-controls')),'expected')])
    text('## 5 · Reference and token allowance')
    text('The [exploratory factorial diagnostic](PROBE.md) used new calls in every cell. Role means that the generator supplied a reliable current versus other mapping while preserving both assignments. U↔D counts crossovers in either direction, without counting missing labels as crossovers.')
    cs=index()
    ds=[dict(x,ok=assess(cs[x['case'],x['slot']],x['state'],x['action'])[2])for x in records('probe')if x['rep']<=2]
    def counts(g):
        return [fmt(g),fmt(pick(g,arm='R')),fmt(pick(g,arm='B')),sum(x['status']=='incomplete'for x in g),
          sum(x['status']!='incomplete'and x['action']=='-'for x in g),sum(x['truth']+x['state']in ('UD','DU')for x in g),
          round(mean(x['op']for x in g),1)]
    table('Cell/Joint/R/B/Incomplete/Other invalid/U↔D/Mean output tokens',[[k,*counts(pick(ds,cell=k))]for k in CELLS])
    table('Model/Cell/Joint/R/B/Incomplete/Other invalid/U↔D/Mean output tokens',[[m,k,*counts(pick(g,cell=k))] for (m,),g in grouped(ds,'m')for k in CELLS])
    table('Cell/User/Delegated/Settled',[[k,*[fmt(pick(ds,cell=k,truth=t))for t in 'UDS']]for k in CELLS])
    text('## 6 · Model coverage')
    text('Two structured families per configuration. Overlapping first calls come from the primary panel. These tiny denominators are unsuitable for a leaderboard. Invalid includes transport and parsing failures.')
    table('Requested model/Effort/R/B/Invalid R/Invalid B',[[m,e,*accum(g,labels='RB'),*[sum(x['action']=='-'for x in pick(g,arm=a))for a in 'RB']]for (m,e),g in grouped(broad(),'m e')])
    text('### Gemini packets')
    text('Each arm has two packets of 12 answers. These observations share a prompt. A change in the delegated code can trigger a diagnostic even when both answers are acceptable.')
    table('Model/R/B/Diagnostic packets',[[m,*accum([x for x in g if x['rep']<3],'joint','RB'),sum(x['rep']==3 for x in g)//12]for (m,),g in grouped(list(records('packets')),'m')])
    text('## 7 · Measurement cost')
    rows=[dict(r,bucket='search'if re.fullmatch('b[0-9]+',r['phase'])else r['phase'])for r in records('accounting')]
    def cost(g):
        return [sum(int(x['n'])for x in g),sum(int(x['n'])for x in g if x['status']!='complete'),*[f"{sum(Decimal(x[k])for x in g):.5f}"for k in ('estimate','ceiling')]]
    table('Stage/Requests/Noncomplete/Estimated USD/Reserved USD',[[n,*cost(g)]for (n,),g in grouped(rows,'bucket')]+[['Total',*cost(rows)]])
    text('Uncached study rates are applied to returned usage. Reservations retain allowances for calls with no usage report. Neither column is an invoice. Calls include alternatives that a single user would never experience together. Subscription consultations and Gemini packets are separate.')
if __name__=='__main__':
    intro()
    main()
    (ROOT/'RESULTS.md').write_text('\n'.join(out),encoding='utf8')
