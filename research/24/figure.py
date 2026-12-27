"""Chart only the two specified types of error in the informal action task."""
from html import escape
from tradeoff import statistics,panel,pick,ROOT
xs=panel('informal')
v=[statistics(pick(xs,arm=a))for a in 'RB']
assert [x['n']for x in v]==[48,48]
assert [(x['false'],x['early'])for x in v]==[(32,11),(4,27)]
ink='#102f3e'
teal='#006c61'
rust='#a94126'
muted='#46616e'
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 510" width="1120" height="510" role="img" aria-labelledby="t d">',
     '<title id="t">Fewer interruptions, more premature choices</title>',
     '<desc id="d">In an exploratory test with 48 starts per decision type, unnecessary questions fell from 32 to 4. Premature choices rose from 11 to 27.</desc>',
     '<rect width="1120" height="510" rx="20" fill="#f2f6f5"/>',
     '<g font-family="Helvetica, Arial, sans-serif">']
def txt(x,y,message,size=19,weight=400,color=ink,align='start'):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{align}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(message)}</text>')
def line(x,y,x2,y2):
    out.append(f'<path d="M{x} {y} L{x2} {y2}" stroke="#bad0ce"/>')
txt(44,46,'UNSAID    /    STUDY 24',16,700,teal)
txt(1075,46,'EXPLORATORY    ·    INFORMAL REQUESTS',16,700,teal,'end')
txt(42,103,'Fewer interruptions, more premature choices',38,700)
txt(44,141,'Each comparison covers 48 decisions per policy. Smaller counts are better.',22,400,muted)
line(44,172,1076,172)
line(559,206,559,394)
for x,col,name,key,description in [(44,teal,'Asked unnecessarily','false','The user gave the assistant discretion.'),
                                   (594,rust,'Chose prematurely','early','The decision still belonged to the user.')]:
    txt(x,218,name,27,700)
    txt(x,251,description,19,400,muted)
    for j,title in enumerate(['Released','Candidate']):
        n=v[j][key]
        y=279+j*60
        txt(x,y+23,title,20,600)
        out.append(f'<rect x="{x+122}" y="{y}" width="296" height="28" fill="#dbe5e3" rx="4"/>')
        out.append(f'<rect x="{x+122}" y="{y}" width="{296*n/48:.2f}" height="28" fill="{col if j else "#577381"}" rx="4"/>')
        txt(x+434,y+24,str(n),24,700,col if j else ink)
line(44,414,1076,414)
txt(44,454,'Four models · Two trials · Six different examples per decision type',19,700)
txt(44,486,'The released policy also produced one invalid delegated response. The bars count only the two errors shown.',17,400,muted)
out+=['</g></svg>']
(ROOT/'outcomes.svg').write_text('\n'.join(out)+'\n',encoding='utf8')
