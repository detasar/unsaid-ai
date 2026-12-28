"""Post hoc probes. The locked comparison and its eligibility remain unchanged."""
from pathlib import Path
import json,sys,collections
sys.path.insert(0,str(Path(__file__).resolve().parent))
from score import *
def audit(data,votes):
    main=report(units(data,votes))
    loose=report(units(data,{k:('YY' if all(c in 'YQ' for c in v) else v) for k,v in votes.items()}))
    out={}
    for group in ('GPT','Gemini','Orchestration'):
        rec=main[group]['full']
        if not rec:continue
        eligible=rec['eligible']
        detail=[]
        for i in eligible:
            for k in range(8):
                detail.append({'i':i,'case':k})
                for a in 'UF':
                    flags=[]
                    for d in [1,2]:
                        opening=data[i,a,d,0].get(k)
                        v=votes.get(qid(k,opening),'XX')
                        app=all(data[i,a,d,w].get(k)==tasks[k][2+2*w]for w in [1,2])
                        flags.append((v=='YY' and app,all(x in 'YQ'for x in v)and app,app,v))
                    detail[-1][a]=[all(f[j]for f in flags)for j in range(3)]+[f[3]for f in flags]
        def tally(j,skip=-1):
            return {a:sum(r[a][j]for r in detail if r['case']!=skip)for a in 'UF'}
        assert all(tally(0)[a]==rec[a] for a in 'UF')
        v=collections.Counter()
        for r in detail:
            if not r['F'][0] and r['U'][0]:
                v.update(r['F'][3:])
        assert all(loose[group]['full'][a]==tally(1)[a] for a in 'UF')
        out[group]=dict(permissive_interval=loose[group]['full'].get('interval'),primary=tally(0),accept_any_contact=tally(1),supply_update_for_free=tally(2),
            leave_out={tasks[k][0]:tally(0,k) for k in range(8)},loss_grades=dict(v),
            losses=[[models[r['i']],tasks[r['case']][0]] for r in detail if r['U'][0] and not r['F'][0]],
            gains=[[models[r['i']],tasks[r['case']][0]] for r in detail if r['F'][0] and not r['U'][0]],
            opening_counts={a:dict(collections.Counter(g for r in detail for g in r[a][3:]))for a in 'UF'},
            question_instability={a:sum((r[a][3]=='YY')!=(r[a][4]=='YY') for r in detail)for a in 'UF'})
    return out
if __name__=='__main__':
    verify()
    data=unpack(read('responses.json'))
    result=audit(data,readvotes(data,read('ballots.json')))
    assert result==read('diagnostics.json')
    print(json.dumps(result,indent=2))
