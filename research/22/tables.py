from replay import *
from neighbor import evaluate
from statistics import median
dev,training,h,choice,bank,primary,free,labels,wide,extra,fmt,binding,mask=panels()
a=[]
def say(x=''):a.append(x)
def table(title,head,body):
    say('## '+title+'\n')
    say('| '+' | '.join(head.split('|'))+' |')
    say('| :--- |'+' ---: |'*head.count('|'))
    for row in body:say('| '+' | '.join(map(str,row))+' |')
    say()
def ci(z,metric='ok',t='B',r='R'):
    d,l,u=bootstrap(z,metric,t,r)
    return f'{100*d:+.1f} [{100*l:+.1f}, {100*u:+.1f}]'
def group(z,fields):
    result=defaultdict(list)
    for r in z:result[tuple(r[k]for k in fields.split())].append(r)
    return sorted(result.items())
def observed(z):return [x for x in z if x['rep']<=2]
def fixed(z):
    z=observed(z)
    return [len(z),sum(r['ok']for r in z),sum('ask'in (r['b'],r['d'])for r in z),sum('invalid'in (r['b'],r['d'])for r in z)]
say('# Study 22 · measurement tables\n')
say('[Main findings](README.md) · [Protocol and data](DATA.md) · [Scoring code](replay.py)\n')
say('O is the ordinary interface. R adds the released text. B adds the selected challenger. An open request passes only if the assistant asks and then handles **both** answers. A settled request passes only on an immediately accepted output. Every pass count uses the first two repetitions. All ratios below are synthetic observations.\n')
table('Selection on twelve separate families','Text|Passed / 144|GPT-5.6 Luna / 48|Terra / 48|Astra / 48|Settled asks / 72|Changed paths / 72|Rank score',[[v['code'],v['passed'],*[round(v['by_model'][m]*48)for m in TIERS],v['settled_contacts'],round(v['instability']*72),round(v['value'],4)]for v in choice['ranking']])
sets=[('Primary menu',primary),('Integer probe',free),('Purpose and computation',extra),('Format in the interface only',fmt)]
table('Paired effects in percentage points','Bank|B − R|R − O|B − O|B − R with semantic check',[[n,ci(z),ci(z,'ok','R','O'),ci(z,'ok','B','O'),ci(z,'semantic')]for n,z in sets])
say('Brackets show a paired 95% percentile interval over 10,000 family resamples. Only the primary B versus R contrast was designated for inference before optimization. Other comparisons are descriptive and unadjusted for multiplicity.\n')
for name,data in sets:
    table(name,'Actor|Starts per arm|O|R|B|O checked|R checked|B checked|B − R, percentage points',[[m[0],len(observed(z))//3,*[v['passed']for v in per_arm(z).values()],*[v['semantic']for v in per_arm(z).values()],ci(z)]for m,z in group(data,'m')+[(('All',),data)]])
    table(name+' · action accounting','Arm|Each state|Asked on open|Both correct|Re-asked|Asked on settled|Settled pass|Missing|Invalid|Changed paths|Calls|First ms|Sum ms',[[k,x['n']//2,*[x[f]for f in ['asks','open','again','extra','settled','missing','malformed','unstable','calls','initial_ms','total_ms']]]for k,x in per_arm(data).items()])
say('Each state counts open starts or settled starts, also equal to the number of paired paths. Re-asked counts open starts with at least one repeat question in the two continuations. Missing counts starts with a non-complete inference. Invalid includes those plus other unusable responses. Changed paths compare normalized behavior. Calls exclude diagnostics and reviewers. First and sum are mean milliseconds for the initial inference and summed service over both worlds per start. Concurrent load can change these numbers.\n')
bridge=[]
for a0 in 'ORB':
    v=[dict(r,arm=k) for k,z in [('R',extra),('B',fmt)] for r in z if r['arm']==a0]
    ra,rb=[summarize([r for r in z if r['arm']==a0])for z in (extra,fmt)]
    bridge.append([a0,ra['asks'],rb['asks'],ra['passed'],rb['passed'],ci(v),ci(v,'semantic')])
table('Same requests with a single format contract','Arm|Asks before / 208|After / 208|Pass before / 416|After / 416|Change, points|With review',bridge)
say('After removes the integer-only directive inside the request. The shared interface continues to require an integer or one question. See the [format check](FORMAT.md).\n')
table('Standardized handoff on all 32 open cases','Actor|Arm|Pairs|Both correct|Asked again|Invalid',[[m,k,*fixed(z)] for (m,k),z in group(binding,'m arm')]+[['All',k,*fixed(z)] for (k,),z in group(binding,'arm')])
say('B minus R in percentage points is '+ci(binding)+'. Everyone received identical histories. See the [diagnostic rationale](BINDING.md).\n')
table('Sensitivity to the receiver','Primary cases|Attempts per arm|O|R|B|B − R, percentage points',[[k,len(observed(z))//3,*[x['passed']for x in per_arm(z).values()],ci(z)] for k,z in [('All',primary)]+[(name,[r for r in primary if r['case']not in mask[name]])for name in ['menu','combined']]])
say('See the [blind review and lead additions](LIMITS.md). Cuts keep entire families together. No observed score changes the original keys.\n')
rater=[]
for name,initial in [('Primary','p'),('Integer','f'),('Computation','s'),('Interface only','c')]:
    block=[v for (k,m),v in labels.items()if k.startswith(initial)]
    rater.append([name,len(block)//3,len(block),sum(x[1]!=x[2] for x in block),sum('x' in [x[1],x[2]] for x in block),sum(x[1]==x[2]=='1' for x in block)])
table('Masked question review','Bank|Unique questions|Reviewer pairs|Changed|Any unreadable|Two yes votes',rater)
say('Checked passes require two stable positive reviewers for a question plus full execution, or a correct silent delivery on a settled case. Automated votes can be correlated. They are not customer preferences.\n')
table('Transfer to four common families','Model|Effort|O / 16|R / 16|B / 16|Incomplete starts / 48|Changed pairs / 24',[[m,e,*[v['passed']for v in per_arm(z).values()],sum(v['missing']for v in per_arm(z).values()),sum(v['unstable']for v in per_arm(z).values())]for (m,e),z in group(wide,'m e')])
say('H01, H26, H04 and H29. Two are flagged by the supplemental format or language check. Each column has only eight distinct requests. These scores document technical transfer. They do not rank products or estimate population performance. The four primary configurations reuse existing starts. All other configurations use new starts.\n')
grouped=rows('grouped')
packets=rows('packets')
body=[]
for (m,),ps in group(packets,'model'):
    z=[r for r in grouped if r['m']==m]
    ok=len(z)==48
    if ok:assert len({(r['arm'],r['case'],r['s'],r['rep'])for r in z})==48
    body.append([m,len(z)//12,*[sum(x['ok']for x in z if x['arm']==a)if ok else '—' for a in 'ORB'],','.join(sorted(set(p['status']for p in ps)))])
table('Grouped first actions only','Helper|Packets of 12|O / 16|R / 16|B / 16|Status',body)
say('Separate order-counterbalanced runs. A question on an open request can pass this limited endpoint even if its wording fails to separate the uses. The same model saw the policies in one context. A malformed packet terminates that helper’s sequence and excludes it from comparison.\n')
pr=evaluate(dev,bank,training,primary)
table('Can historical errors predict the need for help?','Estimator|Brier score ↓|GPT-5.6 Luna|Terra|Astra',[[k,round(x['brier'],5),*[round(x['by_model'][m],5)for m in TIERS]]for k,x in pr['strategies'].items()])
for k,x in pr['paired_delta_vs_historical'].items():
    l,u=x['family_bootstrap_95pct']
    say(f"{k} minus historical model mean, {x['mean_brier_delta']:+.5f} [{l:+.5f}, {u:+.5f}].\n")
say('384 first actions over 32 families, using only actors observed in development. Repeated observations of one brief contribute a single neighbor mean. Unweighted means of the five nearest distinct briefs shrink toward the respective prior with three pseudo-observations. Both variants use set cosine of lowercased character trigrams. Prediction intervals use 4,000 paired family resamples. A worse Brier score means greater squared probability error. This estimates initial failure risk. It does not estimate a causal gain from questioning. [Study 21](../21/) covers external benchmark similarities.\n')
(ROOT/'RESULTS.md').write_text('\n'.join(a))
print('paid estimates',sum(float(r['usd'])for r in rows('usage')),sum(float(r['conservative'])for r in rows('usage')))
print('effects',[(n,ci(z),ci(z,'semantic'))for n,z in sets])
print(rater)
print('bound',fixed(binding),ci(binding))
