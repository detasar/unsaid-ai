"""Render the complete development path as a human-readable research record."""
from analysis24 import *
from blits import *
h=read('history.json')
f=read('choice.json')
out=['# All 100 decisions','',
     'Every row below is a new hypothesis about the same class of decision. A leading component was sampled from the six best observed deltas, then one or more clauses were changed. The focus comes from the previous round, with random tie breaking. The reference is reused within case. Scores include a model floor, partial action credit and a disagreement penalty. Deltas are differences in this score, in points. These are development data. Different families have different difficulty, so the sequence is not a learning curve.','',
     '[Algorithm](blits.py) · [Inputs](development.json) · [History](history.json) · [Decision rows](trials.csv) · [Selection](choice.json)','',
     'Each of the five digits indicates which clause was used. Digit 4 omits that clause.','']
for i,title in enumerate(['Scope','Evidence','Ownership','Delegation','Question']):
    out+=['## '+title,'']+[f'* {j} · {line}'for j,line in enumerate(VOCAB[i][:4])]+['']
out+=['## Search','',
      'U, D and S count state errors. Action counts wrong actions among correctly reported states. The three actor columns follow the order GPT-5.6 Luna, GPT-6.1 Terra and GPT-6.3 Astra.','',
      '| Round | Family | Parent | Focus | Rule | U | D | S | Action | Luna | Terra | Astra | Overall | R | Δ points |',
      '|---:|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for z in h:
    entry=[z['round'],z['case'],z['parent'],z['reason'],z['v']]+[z['loss'][k]for k in ('U','D','S','choice')]
    entry+=[f'{z["models"][m]:.3f}'for m in TIERS]+[f'{z[x]:.4f}'for x in ('score','base')]+[f'{100*z["delta"]:+.2f}']
    out.append('| '+' | '.join(map(str,entry))+' |')
out+=['','## Three candidates on eight disjoint cases','']
for entry in f['ranking']:
    out+=[f'**{entry["v"]} · {entry["score"]:.5f}**','',policy(entry['v']),'']
(ROOT/'ROUNDS.md').write_text('\n'.join(out),encoding='utf8')
