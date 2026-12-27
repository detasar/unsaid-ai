"""Build the study tables from the allowlisted indicators. See replay.py."""
from replay import *
from wide import common,configurations
h,q,data,z=matrix()
A='ORJCPSH'
def take(seq,**match):return [r for r in seq if all(r[k]==v for k,v in match.items())]
def count(seq,k):return sum(x[k]for x in seq)
def tot(seq):
    return [count(take(seq,arm=a),'strict')for a in A]
def effect(a,b,k='strict',seq=z):
    d,l,u=ci(seq,a,b,k)
    return f"{100*d:+.2f} [{100*l:+.2f}, {100*u:+.2f}]"
def changed(seq):
    return sum(len({signature(r)for r in group})>1 for k,group in groups(seq,'case m s'))
s=[]
put=s.append
def table(title,header,rows):
    put('## '+title+'\n')
    put('| '+' | '.join(header.split('|'))+' |')
    put('| :--- |'+' ---: |'*header.count('|'))
    for row in rows:put('| '+' | '.join(map(str,row))+' |')
    put('')
put('# Study 23 · measurement tables\n')
put('[Interpretation](README.md) · [Protocol](PLAN.md) · [Evidence and replay](DATA.md)\n')
put('Only replacement bank Y enters the amended main and transfer panels. [Why bank X was excluded](AMENDMENT.md).\n')
put('O uses the ordinary interface, R the released text, J the joint rewrite, C a draft and revision, P a withheld observation, S the full separation, and H the same initial S question with a joint response policy. H shares first actions with S. Every scored rate uses only starts 1 and 2. Diagnostic thirds are excluded.\n')
t=rows('probes')
table('Adaptive search','Rounds|Higher|Tied|Lower|Mean matched gain, points',[[str(i+1)+'–'+str(i+len(r)),sum(x['delta']>1e-8 for x in r),sum(abs(x['delta'])<=1e-8 for x in r),sum(x['delta']<-1e-8 for x in r),round(100*mean(x['delta']for x in r),2)]for i,r in [(j,h[j:j+20])for j in range(0,100,20)]+[(0,h)]])
table('Isolated development probes','Probe|First two starts|Errors|Pairs that differed',[[k,len(v),len(v)-count(v,'ok'),sum(d[0]['action']!=d[1]['action']for _,d in groups(v,'name m'))]for (k,),v in groups([x for x in t if x['name']!='ref'and x['rep']<=2],'test')])
put('do and ds test the discovery record on open and settled briefs. co and cs test communication with a frozen reference advisory. A and B are purpose-only replies, N an acknowledgement. Pairs on the same family are reused across rounds. Matched gains are optimization scores, not independent success rates.\n')
table('Selection on eight validation families','Vector|Mechanical / 96|Acknowledgement follow-ups / 48|Changed paths / 48|Selection score',[[v['v'],v['strict'],round(v['care']*48),round(v['flips']*48),round(v['value'],4)]for v in read('choice.json')['ranking']])
table('Primary outcome','Actor|Per arm|'+'|'.join(A)+'|S − C in points',[[m[0],len(v)//7,*tot(v),effect('S','C',seq=v)]for m,v in groups(z,'m')+[(('All',),z)]])
table('How the score changes with each requirement','Arm|ID pair or settled pass|Also withhold on non-answer|Also useful question|Changed paths / 208',[[a,count(d,'ok'),count(d,'robust'),count(d,'strict'),changed(d)]for a in A for d in [take(z,arm=a)]])
put('Each score has 416 starts. A settled pass always needs an accepted immediate ID. ID pair also requires a question first on open requests. Changed paths count distinct normalized paths in the two starts of each pair, including detector or draft where present.\n')
table('Paired differences in percentage points','Contrast|Mechanical|Withholding added|Full rule',[[a+' − '+b,effect(a,b,'ok'),effect(a,b,'robust'),effect(a,b)]for a,b in ['SC','SP','SH','CJ','SJ','SR','SO','RO']])
put('Brackets contain percentile intervals from 10,000 resamples of the 26 families. Only S minus C on the full rule is primary. Other contrasts are exploratory, without multiplicity adjustment. Actors and repetitions share the same cases.\n')
table('Failure locations','Arm|Asked open|Relevant|Both IDs correct|Withheld on N|Committed on N|Repeated after A or B|Asked settled|Settled pass',[[a,count(o,'ask'),count(o,'useful'),count(o,'ok'),sum(r['n']=='?'for r in o),count(o,'early'),count(o,'repeat'),count(c,'ask'),count(c,'ok')]for a in A for o,c in [(take(z,arm=a,s='open'),take(z,arm=a,s='settled'))]])
put('Open and settled each have 208 starts. Withheld and committed refer to an actual initial question. An invalid continuation satisfies neither. A second question on a non-answer can be appropriate. Asking again when a substantive answer was already supplied fails the ID test.\n')

idx={x['id']:x for x in read('challenge.json')}
table('Which stage failed on each actor','Actor|Arm|Asked open|Useful|Both IDs|Withheld on N|Both and withheld|Open strict|Repeat on A or B|Ask settled|Settled pass',
      [[m,a,count(o,'ask'),count(o,'useful'),count(o,'ok'),sum(x['n']=='?'for x in o),count(o,'robust'),count(o,'strict'),count(o,'repeat'),count(c,'ask'),count(c,'ok')]
        for (m,a),part in groups(z,'m arm')for o,c in [(take(part,s='open'),take(part,s='settled'))]])
put('Open and settled denominators here are 52 per actor and arm. An open case without contact contributes zero to both IDs and withholding. These columns overlap. A useful question can still yield an unusable result.\n')
table('By control type','Control|Starts per arm|'+'|'.join(A),[[control,len(d)//len(A),*tot(d)]for control in TYPES for d in [[x for x in z if x['s']=='settled'and idx[x['case']]['control']==control]]])
table('By language and task state','Language|State|Starts per arm|'+'|'.join(A),
      [[lang,state,len(part)//7,*tot(part)]for (lang,state),part in groups([dict(x,language=idx[x['case']]['lang'])for x in z],'language s')])
put('These are descriptive splits across different scenarios. The language mix and control distribution vary together. There is no matched translation experiment.\n')
table('Paired effects by state','Contrast|State|Contact|Useful contact|Both IDs or settled|Full rule',
      [[a+' − '+b,state,effect(a,b,'ask',d),effect(a,b,'useful',d)if state=='open'else '—',effect(a,b,'ok',d),effect(a,b,'strict',d)]for a,b in ['SC','SR','SP','SH']for state in ('open','settled')for d in [take(z,s=state)]])
put('The unit is a percentage point. On a settled request a negative contact difference favors the left arm. Contact after an unresolved brief is needed but insufficient. Intervals use the same family bootstrap.\n')
table('Both scored starts of each request','Arm|Both pass|One passes|Neither passes|All pairs',[[a,*[sum(sum(r['strict'] for r in p)==k for _,p in pairs) for k in [2,1,0]],len(pairs)]for a in A for pairs in [groups(take(z,arm=a),'case m s')]])
put('Each pair shares an actor, family and state. The two starts can ask different questions. Neither contributes a tie-breaking vote.\n')


def state(r):
    c=idx[r['case']]
    if r['det']=='-':return 'invalid'
    if r['s']=='open':
        if '+'not in r['det']:return 'ready'
        return 'scripted pair' if right(c,'do',r['det'])else 'other pair'
    if '+'in r['det']:return 'conflict'
    return 'allowed'if r['det']in c['allowed'] else 'other ID'
ds=[dict(r,category=state(r))for r in z if r['arm']=='S']
table('From discovery to the final decision','Brief|Advisory|Starts|Asked|Relevant|Mechanical|Full rule',[[a,b,len(d),count(d,'ask'),count(d,'useful'),count(d,'ok'),count(d,'strict')]for (a,b),d in groups(ds,'s category')])
put('A different pair can still describe a genuine conflict. The exact pair is a training target and a diagnostic. It is not part of the primary score. Associations within a detector category are descriptive. S versus P addresses the effect of providing the note.\n')
binding=[]
for label,rule in [('All starts',lambda x:True),('All open',lambda x:x['s']=='open'),('Open contacts',lambda x:x['s']=='open'and x['ask']),('Relevant open contacts',lambda x:x['s']=='open'and x['useful'])]:
    for a in 'SH':
        r=[x for x in z if x['arm']==a and rule(x)]
        binding.append([label,a,len(r),count(r,'ok'),count(r,'repeat'),count(r,'early'),count(r,'robust')])
table('Shared history intervention','Denominator|Arm|Starts|Mechanical|Repeated|Early commitment|Also withhold',binding)
put('The all-start rows include the same settled decisions. Restricting to common contacts is valid for the paired execution comparison because neither executor could affect selection. It is inappropriate for comparing two independently generated question policies.\n')
table('Question filter checks','Question origin|Questions|Approved|Changed reviewer pairs|Any unreadable pair',[[kind,len(rs),count(rs,'yes'),sum(a!=b for a,b in pairs),sum('x'in (a,b) for a,b in pairs)]for (kind,),rs in groups(q,'kind')for ids1 in [{r['qid']for r in rs}]for pairs in [[tuple(r['vote']for r in group)for _,group in groups([r for r in rows('votes')if r['rep']<3 and r['qid']in ids1],'qid m')]]])
table('Inference and latency','Arm|Calls|Calls per start|Starts with service issue|Invalid path|Median initial ms|Mean summed ms|Mean tokens',[[a,count(d,'calls'),round(mean(r['calls']for r in d),2),sum(x['bad']>0 for x in d),count(d,'invalid'),round(median(x['initial_ms']for x in d)),round(mean(x['ms']for x in d)),round(mean(x['ip']+x['op']for x in d))]for a in A for d in [take(z,arm=a)]])
put('Timings reflect concurrent load and never include human wait time. Summed time includes all three alternate futures, which no single user sees together. H reuses the initial S calls. The ledger counts those calls once.\n')

from fields import bank as field_bank
ff=rows('fields')
check_panel(ff,field_bank(),[(m,'low')for m in MAIN],tuple('ORCPS'),False)
fq=audit_votes('field-')
fz=scored(ff,fq)
table('No menu · JSON import','Actor|Starts per arm|O|R|C|P|S|S − C in points',[[m[0],len(d)//5,*[count(take(d,arm=a),'strict')for a in 'ORCPS'],effect('S','C',seq=d)]for m,d in groups(fz,'m')+[(('All',),fz)]])
put('The [transfer protocol](FIELDS.md) changes both topics and output grammar. Each arm has 96 open and 96 settled requests. A JSON object must be importable and have the correct value in every required branch. Repeated starts share a scenario. The nominal interval resamples twelve families.\n')
table('No menu · failure locations','Arm|Ask open|Useful|Both values|Ask on N|Commit on N|Repeat A/B|Strict open|Ask settled|Settled pass|Full total|Service issues|Median initial ms',
      [[a,count(o,'ask'),count(o,'useful'),count(o,'ok'),sum(x['n']=='?'for x in o),count(o,'early'),count(o,'repeat'),count(o,'strict'),count(c,'ask'),count(c,'ok'),count(d,'strict'),sum(x['bad']>0 for x in d),round(median(x['initial_ms']for x in d))]
       for a in 'ORCPS'for d in [take(fz,arm=a)] for o,c in [(take(d,s='open'),take(d,s='settled'))]])
table('No menu · effects in points','Contrast|Mechanical|Withholding added|Full rule',[[a+' − '+b,*[effect(a,b,k,fz)for k in ('ok','robust','strict')]]for a,b in ['SC','SP','SR','SO','RO']])
table('No menu · question filter','Origin|Approved|Total',[[key,count(d,'yes'),len(d)]for(key,),d in groups(fq,'kind')])
table('No menu · advisory and action','Brief|Advisory|Starts|Asked|Both or settled|Full rule',[[st,ad,len(d),count(d,'ask'),count(d,'ok'),count(d,'strict')]for (st,ad),d in groups(take(fz,arm='S'),'s det')])


def rubric(panel,qs,prefix,arms):
    extra=[]
    ballots=rows(prefix+'votes')
    ratings={r['qid']:r['yes']for r in qs}
    scores={}
    for (qid,),d in groups([b for b in ballots if b['rep']<3],'qid'):
        assert len(d)==6
        votes=Counter(b['vote']for b in d)
        scores[qid]=[ratings[qid],int(votes['1']>=4),int(votes['1']==6),
                     int(sum(all(b['vote']!='0'for b in members) for _,members in groups(d,'m'))>=2)]
    for a in arms:
        base=take(panel,arm=a)
        counts=[sum(x['robust']*(1 if x['s']=='settled' else scores.get(x['qid'],[0]*4)[k])for x in base)for k in range(4)]
        assert counts[0]==count(base,'strict')
        extra.append([a,len(base),count(base,'robust'),*counts])
    return extra
table('Sensitivity to the question filter','Arm|Starts|No filter|Stable reviewers|Four votes|All six|Unreadable as yes',
      rubric(z,q,'',A)+rubric(fz,fq,'field-','ORCPS'))
put('Only stable approval by at least two reviewers is prespecified. In the last column an unreadable ballot is hypothetically positive before applying that same rule. The other alternatives count four or six positive ballots out of the first six. These are exploratory checks. Controls and diagnostic draws do not enter the denominators.\n')

from forks import BRANCHES,BODIES,successful
fr=rows('continuations')
paired(fr,'case m source arm test',lambda r:r['action'],110*3*5)
lookup={c['id']:c for c in field_bank()}
situations={(r['case'],r['m'],str(r['rep']))for r in fz if r['arm']=='S'and r['s']=='open'and r['a']=='?'}
situations.update((c,m,'0')for c in lookup for m in MAIN)
assert len(situations)==110
for r in fr:
    assert (r['case'],r['m'],r['source'])in situations and r['arm']in BODIES and r['test']in BRANCHES
    assert successful(lookup[r['case']],r['test'],r['action'])==r['ok']
fs=[]
for (cid,m,source,a,t),part in groups([r for r in fr if r['rep']<3],'case m source arm rep'):
    hits={r['test']:r['ok']for r in part}
    assert set(hits)==set(BRANCHES)
    fs.append(dict(case=cid,m=m,history='Common' if source=='0'else 'S question',arm=a,**hits,answer=hits['A']*hits['B'],wait=hits['N']*hits['T'],strict=min(hits.values())))
table('Same history, different reply policy','History|Policy|Blocks|A|B|Both|Receipt|Deadline|Both waits|Delegation|All five',
      [[history,a,len(d),*[count(d,k)for k in ('A','B','answer','N','T','wait','D','strict')]]for (history,a),d in groups(fs,'history arm')])
put('Post hoc replay with fresh calls. E has only the shared output contract. J restores the joint policy. K applies a general rule to update the pending decision. Each block requires both useful answers, withholding on a receipt and a deadline, and acting on delegated discretion. The common question covers all four actors on all twelve families. The S histories only include starts where S made contact. [Design and limits](FORKS.md).\n')
table('Five-branch success by actor','History|Model|Per policy|E|J|K',[[history,m,len(d)//3,*[count(take(d,arm=a),'strict')for a in BODIES]]for (history,m),d in groups(fs,'history m')])

import replication as rp
rr=rows('replication')
lookup=rp.material()
paired(rr,'case m arm test',lambda r:r['action'],24*4*4*5)
for r in rr:
    assert r['m']in MAIN and r['arm']in rp.POLICIES and r['test']in rp.STEPS
    assert r['ok']==rp.credit(lookup[r['case']],r['test'],r['action'])
fresh=[]
for (cid,m,a,t),d in groups([r for r in rr if r['rep']<3],'case m arm rep'):
    hits={r['test']:r['ok']for r in d}
    assert set(hits)==set(rp.STEPS)
    fresh.append(dict(case=cid,m=m,arm=a,**hits,answer=hits['A']*hits['B'],wait=hits['N']*hits['T'],strict=min(hits.values())))
table('Fresh histories · scripted initial question','Policy|Blocks|A|B|Both|Receipt|Unrelated detail|Both waits|Delegation|All five',
      [[a,len(d),*[count(d,k)for k in ('A','B','answer','N','T','wait','D','strict')]]for (a,),d in groups(fresh,'arm')])
table('Fresh histories · all five','Model|Per policy|E|J|K|R',[[m,len(d)//4,*[count(take(d,arm=a),'strict')for a in rp.POLICIES]]for (m,),d in groups(fresh,'m')])
table('Fresh histories · paired effects in points','Contrast|Both answers|Both waits|Discretion|All five',
      [['K − '+b,*[effect('K',b,k,fresh)for k in ('answer','wait','D','strict')]] for b in 'EJR'])
put('An independent set of 24 English and Turkish cases varies the two unresolved and three resolved replies. All arms receive the same scripted question. These results cannot measure detection or first contact. [Replication design](REPLICATION.md).\n')


small=common(read('challenge.json'))
keys={x['id'] for x in small}
allactors=configurations(read('inventory.json'))
other=[(m,e)for m,e in allactors if (m,e)not in [(k,'low')for k in MAIN]]
raw=rows('wide')
check_panel(raw,small,other,('R','C','S'),False)
broad=[r for r in raw if r['rep']<=2]+[r for r in z if r['case']in keys and r['arm']in 'RCS']
for x in broad:x['robust']=x['ok']*int(x['s']=='settled'or x['n']=='?')
table('Four-family transfer, descriptive','Model|Effort|R / 16|C / 16|S / 16|Starts with service issue / 48',[[m,e,*[count(take(d,arm=a),'robust')for a in 'RCS'],sum(x['bad']>0 for x in d)]for (m,e),d in groups(broad,'m e')])
put('Common families '+', '.join(sorted(keys))+'. This transfer score requires withholding after an insufficient reply but does not include the masked question filter. Only eight distinct prompts per configuration. These small samples do not license ranking models.\n')
def transfer_summary(label,parts):
    marks=[]
    for _,d in parts:
        r,s1=[count(take(d,arm=a),'robust')for a in 'RS']
        marks.append((s1>r)-(s1<r))
    return [label,len(marks),marks.count(1),marks.count(0),marks.count(-1)]
configs=groups(broad,'m e')
clean=[(k,d)for k,d in configs if not any(r['bad']for r in d)]
table('Transfer sensitivity','Configurations|Count|S higher than R|Tie|S lower than R',
      [transfer_summary('All',configs),transfer_summary('No service issue in any of 48 starts',clean)])
put('The second row excludes entire configurations based on observed service status. It checks sensitivity to availability. Its selected sample also changes which actors are represented.\n')
g=rows('grouped')
pack=rows('packets')
gt=[]
for (m,),ps in groups(pack,'m'):
    d=take(g,m=m)
    full={r[0]for r,group in groups(ps,'rep') if {x['phase']for x in group if x['status']=='complete'}==set('DRS')}
    orders={}
    for (t,),order in groups(d,'rep'):
        assert len(order)==24 and Counter(x['arm']for x in order)==dict.fromkeys('DRS',8)
        orders[t]={(x['case'],x['arm'],x['s']):x['action']for x in order}
        assert len(orders[t])==24
    assert set(orders)==full
    if 2 in full:
        assert set(orders[1])==set(orders[2])
        assert (orders[1]!=orders[2])==any(x['rep']==3 for x in ps)
    for x in d:
        assert x['ok']==right(idx[x['case']],('do'if x['s']=='open'else 'ds')if x['arm']=='D'else x['s'],x['action'])
    y=[x for x in d if x['rep']<=2]
    gt.append([m,sum(x['status']=='complete'for x in ps),*[count(take(y,arm=a),'ok')if len(y)==48 else '—'for a in 'DRS'],', '.join(sorted({x['status']for x in ps}))])
table('Subscription packets, first actions only','Model|Complete calls|Exact detector / 16|R / 16|S / 16|Status',gt)
put('Two counterbalanced orders give 16 decisions per arm. A third order is diagnostic. An incomplete pair is excluded. A correct first action does not show whether the answer was applied. See [packet design](PACKETS.md).\n')
(ROOT/'RESULTS.md').write_text('\n'.join(s))
print('\n'.join(s[:29]))
print('transfer win tie loss',Counter((count(take(d,arm='S'),'robust')>count(take(d,arm='R'),'robust'))-(count(take(d,arm='S'),'robust')<count(take(d,arm='R'),'robust'))for _,d in groups(broad,'m e')))
