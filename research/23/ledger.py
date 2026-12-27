#!/usr/bin/env python3
"""Read-only reconciliation of published study CSVs with accounting.csv."""
import argparse, csv, re, sys
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT=Path(__file__).resolve().parent
NAMES=('accounting.csv','probes.csv','diagnostic-extras.csv','selection.csv','primary.csv','wide.csv','votes.csv','fields.csv','field-votes.csv','continuations.csv','replication.csv')

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--root',type=Path,default=ROOT); root=ap.parse_args().root
    errors=[]
    def read(name):
        p=root/name
        if not p.is_file(): errors.append(f'missing {name}'); return None
        with p.open(encoding='utf-8',newline='') as f: return list(csv.DictReader(f))
    t={n:read(n) for n in NAMES}; acct={}
    for r in t['accounting.csv'] or []:
        k=(r['phase'],r['m'],r['status'])
        if k in acct: errors.append(f'duplicate accounting row {k}')
        acct[k]=r
        cost=(Decimal(r['ip'])*Decimal(r['rate_in'])+Decimal(r['op'])*Decimal(r['rate_out']))/1_000_000
        est=cost.quantize(Decimal('.00000001'),rounding=ROUND_HALF_UP)
        if est!=Decimal(r['estimate']): errors.append(f'estimate mismatch {k}: {r["estimate"]} vs {est}')
        if Decimal(r['ceiling'])<Decimal(r['estimate']): errors.append(f'ceiling below estimate {k}')
    def iv(r,k): return int(r[k])
    def trace(r,fn):
        z=[]
        for x in r.get('statuses','').split():
            a,sep,b=x.rpartition('/')
            if not sep: errors.append(f'{fn}: malformed status {x}'); continue
            z.append((a,b))
        if len(z)!=iv(r,'calls'): errors.append(f'{fn}: calls/statuses mismatch')
        return z
    def compare(phase,cnt,toks=None):
        models={m for p,m,s in acct if p==phase}|{m for m,s in cnt}
        for m in models:
            actual=Counter({s:int(r['n']) for (p,mm,s),r in acct.items() if p==phase and mm==m})
            want=Counter({s:n for (mm,s),n in cnt.items() if mm==m})
            if actual!=want: errors.append(f'{phase}/{m} status counts accounting={dict(actual)} source={dict(want)}')
            if toks is not None:
                rr=[r for (p,mm,_),r in acct.items() if p==phase and mm==m]
                got=(sum(int(r['ip']) for r in rr),sum(int(r['op']) for r in rr))
                if got!=toks.get(m,(0,0)): errors.append(f'{phase}/{m} ip/op accounting={got} source={toks.get(m,(0,0))}')
    # Probe status and token reconciliation. Keep ref separate from bNNN search.
    counts=defaultdict(Counter); toks=defaultdict(lambda:[0,0]); seen=set()
    for r in t['probes.csv'] or []:
        k=tuple(r[x] for x in ('name','case','m','test','rep'))
        if k in seen: errors.append(f'duplicate probe {k}')
        seen.add(k); phase='ref' if r['name']=='ref' else 'search' if re.fullmatch(r'b\d+',r['name']) else None
        if phase is None: errors.append(f'unrecognized probe name {r["name"]}'); continue
        counts[(phase,r['m'])][r['status']]+=1
        if r.get('ip') and r.get('op'): toks[(phase,r['m'])][0]+=int(r['ip']); toks[(phase,r['m'])][1]+=int(r['op'])
    extras=t['diagnostic-extras.csv'] or []; xseen=set(); extra_phase=Counter()
    for r in extras:
        k=tuple(r[x] for x in ('name','case','m','test','rep'))
        if k in xseen or k in seen: errors.append(f'duplicate/overlapping extra probe {k}')
        if (*k[:-1],'1') not in seen:errors.append('extra missing parent')
        xseen.add(k)
        phase='ref' if r['name']=='ref' else 'search' if re.fullmatch(r'b\d+',r['name']) else None
        if r['rep']!='3' or phase is None: errors.append(f'extra not unscored third probe {k}')
        toks[(phase,r['m'])][0]+=int(r['ip']); toks[(phase,r['m'])][1]+=int(r['op'])
        if phase: counts[(phase,r['m'])][r['status']]+=1; extra_phase[phase]+=1
    print(f'extra unscored third probes={len(extras)} expected=104 by_phase={dict(extra_phase)} by_model={dict(Counter(r["m"] for r in extras))}')
    if len(extras)!=104: errors.append(f'expected 104 extra third probes, got {len(extras)}')
    for phase in ('ref','search'):
        c={(m,s):n for (p,m),v in counts.items() if p==phase for s,n in v.items()}
        tok={m:tuple(v) for (p,m),v in toks.items() if p==phase}
        compare(phase,c,tok)
    # Aggregate tables have status traces. H shares initial/detect with S; remove those counts.
    for fn,phase in (('selection.csv','select'),('primary.csv','primary'),('wide.csv','wide'),('fields.csv','fields')):
        rows=t[fn]
        if rows is None: continue
        c=defaultdict(Counter); tok=defaultdict(lambda:[0,0]); arms={}
        for r in rows:
            c[r['m']].update(s for _,s in trace(r,fn)); tok[r['m']][0]+=iv(r,'ip'); tok[r['m']][1]+=iv(r,'op')
            if r.get('arm') in ('S','H'): arms[((r['case'],r['s'],r['m'],r.get('e',''),r['rep']),r['arm'])]=r
        if phase=='primary':
            for (k,a),r in arms.items():
                if a!='H': continue
                if (k,'S') not in arms: errors.append(f'{phase} H without S mate {k}'); continue
                for stage,status in trace(r,fn):
                    if stage in ('initial','detect'):c[r['m']][status]-=1
                tok[r['m']][0]-=iv(r,'initial_ip')
                tok[r['m']][1]-=iv(r,'initial_op')
        compare(phase,{(m,s):n for m,v in c.items() for s,n in v.items()},{m:tuple(v) for m,v in tok.items()})
    # One grade call is one unique packet/model/rep, regardless of item count.
    for name,phase in [('votes.csv','grade'),('field-votes.csv','fgrade')]:
        if not t[name]:errors.append('missing '+name);continue
        req={}; items=set()
        for r in t[name]:
            q=r['qid']; mt=re.fullmatch(r'z(\d+)n\d+',q)
            if not mt: errors.append(f'invalid vote qid {q}'); continue
            key=(q,r['m'],r['rep'])
            if key in items: errors.append(f'duplicate vote item {key}')
            items.add(key); k=(mt.group(1),r['m'],r['rep'])
            if k in req and req[k]!=r['status']: errors.append(f'vote status varies within {k}')
            req[k]=r['status']
        grade=Counter((m,s) for (_,m,_),s in req.items())
        print(f'votes question_rows={len(t[name])} unique_packet_model_rep={len(req)} by_model={dict(Counter(m for _,m,_ in req))}')
        compare(phase,grade)
    for filename,phase in [('continuations.csv','branch'),('replication.csv','replicate')]:
        branches=t[filename] or []
        usage=defaultdict(lambda:[0,0])
        for r in branches:
            usage[r['m']][0]+=int(r['ip'])
            usage[r['m']][1]+=int(r['op'])
        compare(phase,Counter((r['m'],r['status'])for r in branches),{m:tuple(v)for m,v in usage.items()})
    phases=defaultdict(Counter)
    for r in t['accounting.csv'] or []:
        phases[r['phase']]['calls']+=int(r['n']); phases[r['phase']]['estimate']+=Decimal(r['estimate']); phases[r['phase']]['ceiling']+=Decimal(r['ceiling'])
    for p in ('pilot','withdrawn-primary','withdrawn-wide'):
        x=phases[p]; print(f'accounting {p}: calls={x["calls"]} estimate={x["estimate"]} ceiling={x["ceiling"]}')
    if set(phases)!=set('pilot withdrawn-primary withdrawn-wide search ref select primary wide fields grade fgrade branch replicate'.split()): errors.append('unexpected phase coverage')
    if not t['accounting.csv']: errors.append('accounting.csv is empty')
    if errors:
        print('RECONCILIATION FAILED')
        for x in errors: print(' -',x)
        return 1
    print('RECONCILIATION PASSED'); return 0

if __name__=='__main__':
    try: raise SystemExit(main())
    except (OSError,KeyError,ValueError) as e: print('ERROR',e,file=sys.stderr); raise SystemExit(2)
