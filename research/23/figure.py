"""Build the repository chart from the two scored panels."""
from html import escape
from replay import ROOT,matrix,scored,rows,audit_votes
_,_,_,main=matrix()
field=scored(rows('fields'),audit_votes('field-'))
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 490" width="1120" height="490" role="img" aria-labelledby="t d">',
     '<title id="t">No clear lead for the separated policy</title>',
     '<desc id="d">Full passes on two synthetic panels. All bars start at zero. Each column uses its own total.</desc>',
     '<rect width="1120" height="490" rx="22" fill="#f3f7f6"/>',
     '<g font-family="Arial, Helvetica, sans-serif">']
def text(x,y,msg,size=19,weight=400,color='#19384a'):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(msg)}</text>')
def bar(x,y,w,c):
    out.append(f'<rect x="{x}" y="{y}" width="{w:.2f}" height="23" rx="4" fill="{c}"/>')
text(42,43,'UNSAID    /    STUDY 23',16,700,'#00685d')
text(804,43,'FOUR MODELS   ·   TWO RUNS',16,700,'#00685d')
text(41,99,'Did a separate discovery step improve delivery?',36,700)
text(42,136,'Each bar shows the share of starts that met every requirement. The two panels use different tasks.',20)
for x,title,data in [(298,'Three options',main),(709,'JSON import',field)]:
    n=sum(r['arm']=='R'for r in data)
    text(x,194,f'{title}   /   {n} starts',20,700)
    for j,(arm,label,c)in enumerate([('O','Ordinary instructions','#708796'),('R','Released Unsaid','#00685d'),('C','Draft and revise','#28547c'),('S','Separate stages','#af542b')]):
        y=221+49*j
        if x==298:text(42,y+19,label,21,700 if arm=='R'else 400)
        k=sum(r['strict'] for r in data if r['arm']==arm)
        bar(x,y,256,'#dae5e3')
        bar(x,y,256*k/n,c)
        text(x+269,y+19,str(k),21,700,c if arm!='O'else '#314d5e')
        text(x+315,y+18,f'{100*k/n:.0f}%',17,400,'#43606b')
out.append('<path d="M42 418H1076" stroke="#bed2cd"/>')
text(42,457,'Synthetic requests and model reviewers. A passing output may still need changes in real use.',19)
out.append('</g></svg>\n')
(ROOT/'outcomes.svg').write_text('\n'.join(out),encoding='utf8')
