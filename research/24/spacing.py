"""Post hoc sensitivity only. Rebuild meaning from complete fixed-alphabet symbol strings."""
from analysis24 import *
def normalize(s,mode,c):
    match=re.fullmatch((r'([HA])\s*([FL])'if mode=='factor'else r'([UDS])')+r'\s*(\?|[A-Z][0-9]{2})',s)
    if not match:return None
    return decision(' '.join(match.groups()),c,mode)
def key(x):
    return tuple(x.get(k,'low'if k=='e'else '')for k in ('case','slot','m','arm','e','rep','cell'))
def corrected(name):
    mode='factor'if name=='factor'else 'tag'
    fixes={key(x):x['layout']for x in records('spacing')if x['phase']==name}
    cs=index()
    out=[]
    for r in records('natural-tag'if name=='natural'else name):
        c=cs[r['case'],r['slot']]
        if key(r)in fixes:
            assert r['action']=='-'
            old=fixes.pop(key(r))
            assert decision(old,c,mode)[1]=='-'
            state,a,owner,res=normalize(old,mode,c)
            assert a!='-'
            r.update(state=state,action=a,owner=owner,resolution=res)
        if r['rep']<=2:
            out.append(score(dict(r,qid='',a='',b='',n=''),c,name,{}))
    assert not fixes
    return out
def render():
    c=next(iter(index().values()))
    assert normalize('U?','tag',c)==normalize('U ?','tag',c)
    assert not normalize('U? any extra words','tag',c)
    assert not normalize('D '+c['codes'][0]+' '+c['codes'][1],'tag',c)
    assert normalize('HL?','factor',c)==normalize('H L ?','factor',c)
    out=['# When a missing space looks like a decision error','',
         'After the primary run we found a response-format artifact. The strict parser required whitespace between fields. For instance, U followed immediately by a question mark has a unique interpretation but the original rule rejects it. The effect differs by arm. Length limits were only one source of invalid responses.','',
         'This is a post hoc sensitivity check on existing responses. It does not replace the planned analysis, change the search, rerank the candidates or add new calls. Diagnostic trials still come from the original decision comparison. A search using the new parser could have followed a different path.','',
         'The supplemental parser accepts a missing separator only when the whole response has exactly the required labels and a single admissible code or contact marker. Capitalization, field order, vocabulary and action rules stay fixed. No extra explanations, alternative codes or text repair. [Bounded symbol records](spacing.csv) contain only the affected fields, with existing whitespace runs collapsed. No free-form replies are included.','',
         '| Panel | Policy | Strict successes | With optional spacing | Additional valid reports |',
         '|---|---|---:|---:|---:|']
    for name in ['tag','factor','natural','wide','pro','probe']:
        xs=corrected(name)
        if name=='probe':
            cs=index()
            before=[score(dict(x,qid='',a='',b='',n=''),cs[x['case'],x['slot']],name,{})for x in records(name)if x['rep']<=2]
        else:before=panel(name)
        for (a,),g in grouped(xs,'arm'):
            orig=pick(before,arm=a)
            add=sum(x['action']=='-'for x in orig)-sum(x['action']=='-'for x in g)
            out.append(f'| {name} | {a} | {fmt(orig)} | {fmt(g)} | {add} |')
    out+=['','## Individual configurations and larger allowance','',
          '| Panel | Actor or cell | R | B |','|---|---|---:|---:|']
    for name in ('tag','factor','probe'):
        for (k,),g in grouped(corrected(name),'cell'if name=='probe'else 'm'):
            out.append(f"| {name} | {k} | {fmt(pick(g,arm='R'))} | {fmt(pick(g,arm='B'))} |")
    out+=['','With the extra token allowance, U and D were swapped in 119 reports after accounting for missing separators, versus 109 under the strict grammar. Resolving a formatting failure can expose a semantic error. The main candidate still misses the 90% floor on both Luna actors.','',
          '## Paired differences','']
    for name in ['tag','factor','natural']:
        xs=corrected(name)
        d,l,u=effect(xs)
        out+=[f'* {name} · B minus R {d:+.2f} points, 95% family interval [{l:+.2f}, {u:+.2f}]']
    out+=['','The wide and Pro rows cover only the separately collected configurations. The unlabelled and unrestricted conversations use no such state prefix. The correction cannot explain their behavior.','']
    (ROOT/'SPACING.md').write_text('\n'.join(out),encoding='utf8')
if __name__=='__main__':render()
