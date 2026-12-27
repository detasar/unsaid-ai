"""Exploratory comparison after seeing informal outcomes. No libraries or network."""
from analysis24 import *

def statistics(rs):
    u,d=pick(rs,truth='U'),pick(rs,truth='D')
    assert len(u)==len(d)>0
    return dict(n=len(u),hits=total(u,'asked'),false=total(d,'asked'),
                early=sum(r['action']not in ['?','-']for r in u),
                gap=100*(total(u,'asked')-total(d,'asked'))/len(u),
                safe=100*(total(u,'asked')+total(d,'act')-len(u))/len(u))
def resample(rs):
    xs=[]
    for _,g in grouped(rs,'case'):
        if len(set(r['truth']for r in g))==1:continue
        diff={a:statistics(pick(g,arm=a))for a in 'RB'}
        xs.append(diff['B']['gap']-diff['R']['gap'])
    rng=random.Random(24211)
    b=sorted(sum(rng.choices(xs,k=len(xs)))/len(xs)for _ in range(10000))
    return f'{mean(xs):+.1f} [{b[249]:+.1f}, {b[9749]:+.1f}]'
def report():
    out=['# Did the policy distinguish owners, or just ask less?','',
         'Exploratory analysis after the informal counts were available. This is a response to a trade-off observed during the study. It played no part in selecting B.','',
         'A policy that asks everyone can have perfect contact on user decisions. One that never asks can have perfect silence on delegated decisions. Neither separates them. Compare how often an assistant asks when the user owns the choice (hit) with how often it asks when the choice is delegated (false alarm). Subtract the two rates. A value of zero means no difference in questioning frequency. A score of 100 points means perfect separation at this operating point.','',
         'This contrast follows [Youden’s index](https://pubmed.ncbi.nlm.nih.gov/15405679/) and the distinction between hits and false alarms in [signal detection](https://pubmed.ncbi.nlm.nih.gov/10495845/). It cannot identify a latent sensitivity curve from a single threshold. Invalid answers are silence in the raw contrast. The conservative column subtracts all D failures, including invalid answers. We report settled decisions separately in [Results](RESULTS.md).','',
         '| Panel | Policy | U asked | D asked | U premature | Gap in pp | Conservative gap |',
         '|---|---|---:|---:|---:|---:|---:|']
    for name,key in [('Matched tags','tag'),('Matched actions','free'),('Everyday tags','natural'),('Everyday actions','informal')]:
        rs=panel(key)
        for a in ARMS:
            g=statistics(pick(rs,arm=a))
            out.append(f"| {name} | {a} | {g['hits']}/{g['n']} | {g['false']}/{g['n']} | {g['early']}/{g['n']} | {g['gap']:.1f} | {g['safe']:.1f} |")
    out+=['','## Compare only the same live trade-offs','']
    for name,key in [('Tagged','tag'),('No labels','free')]:
        rs=[x for x in panel(key)if x['pair']in (0,3)]
        out+=[f'{name} · Change in the questioning gap from R to B of {resample(rs)} percentage points on direct and updated assignments. Intervals resample whole families, including both assignments and all actors.','']
    out+=['The informal items do not swap roles in otherwise identical briefs. A larger gap there may reflect task mix. The matched cases provide the stronger test of whether the same decision changes with scope. These are contact measures, so a useless question can still count. The full branch measure in Results checks that weakness.','',
          '## Which mistake matters more?','',
          'An illustrative loss gives one unit to an interruption on D, w units to choosing prematurely on U, and one unit to each invalid action. It leaves out settled actions and all other consequences. There are equally many U and D starts in each row. The idea of making the trade-off explicit is related to [decision curves](https://journals.sagepub.com/doi/10.1177/0272989X06295361). These weights are illustrative. They were not learned from people.','',
          '| Action panel | Policy | Invalid U or D | Loss at w = 1 | Loss at w = 2 | Loss at w = 5 |',
          '|---|---|---:|---:|---:|---:|']
    for name,key in [('Matched','free'),('Everyday','informal')]:
        rs=panel(key)
        for a in ARMS:
            r=pick(rs,arm=a)
            g=statistics(r)
            invalid=sum(x['truth']in 'UD'and x['action']=='-'for x in r)
            loss=[str(invalid+g['false']+w*g['early'])for w in (1,2,5)]
            out.append(f"| {name} | {a} | {invalid} | "+' | '.join(loss)+' |')
    out+=['','For everyday actions the released text costs 33 + 11w and B costs 4 + 27w. They tie at w = 29/16, about 1.81. At equal cost B wins. If a premature selection costs twice an interruption, R wins this comparison. This empirical crossover is specific to the 18 vignettes. It cannot be used as an onboarding default.','',
          'A product should track the cost of getting a private preference wrong alongside the cost of asking. That does not authorize an assistant to cross a permission boundary. The test decisions here are reversible.','']
    (ROOT/'TRADEOFF.md').write_text('\n'.join(out),encoding='utf8')
if __name__=='__main__':report()
