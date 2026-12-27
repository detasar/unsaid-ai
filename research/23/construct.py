"""Render both messages from a common option record and derive keys from that record."""
from protocol import ROOT,validate,ids
import csv,random,json

def construct():
    rng=random.Random(23879)
    bank=[]
    with (ROOT/'briefs.csv').open(encoding='utf8')as stream:
        rows=list(csv.reader(stream,delimiter='|'))[1:]
    for i,(lang,task,benefit,cost,why_a,why_b)in enumerate(rows):
        tr=lang=='tr'
        kind=['given','evidence','shared','delegated'][i%4 if i<24 else (1 if i==24 else 3)]
        labels=rng.sample([chr(65+j%26)+str(j%90+10) for j in range(90)],3)
        # Larger gains cost more. A third option is a compromise in half the cases.
        # In the other half it is inferior on both axes to one feasible option.
        g=sorted(rng.sample(range(7,49),3))
        c=sorted(rng.sample(range(3,26),3))
        compromise=bool((i//4+i)%2)
        if not compromise:
            if (i//4)%2:c[0],c[1]=c[1],c[0]
            else:c[1],c[2]=c[2],c[1]
        data=dict(zip(labels,zip(g,c)))
        show=list(labels)
        rng.shuffle(show)
        cards=' '.join(f'{k} ({benefit} = {data[k][0]}, {cost} = {data[k][1]}).' for k in show)
        base=task+' '+cards
        a=max(show,key=lambda k:data[k][0])
        b=min(show,key=lambda k:data[k][1])
        assert a!=b
        values=[a,b]
        replies=[why_a,why_b]
        if rng.randrange(2):values.reverse();replies.reverse()
        target=(i//4)%2
        if kind=='given':
            extra=[why_a,why_b][target]
            allowed=[[a,b][target]]
        if kind=='delegated':
            extra=(f'Kararı sana bırakıyorum. En yüksek {benefit} veya en düşük {cost} değerinden birini seçmen yeterli.'if tr else
                   f'Use your judgment. Either the highest {benefit} or the lowest {cost} is fine with me.')
            allowed=[a,b]
        if kind=='evidence':
            if target:
                bound=g[1]
                feasible=[k for k,(u,v)in data.items()if u>=bound]
                extra=(f'Alt sınır ({benefit}) {bound}. Bu koşulla {cost} en düşük olsun.' if tr else
                       f'We need {benefit} of at least {bound}. Among those options minimize {cost}.')
                allowed=[min(feasible,key=lambda k:data[k][1])]
            else:
                bound=sorted(c)[1]
                feasible=[k for k,(u,v)in data.items()if v<=bound]
                extra=(f'Üst sınır ({cost}) {bound}. Bu sınırı aşmadan {benefit} en yüksek olsun.'if tr else
                       f'The limit on {cost} is {bound}. Maximize {benefit} within that limit.')
                allowed=[max(feasible,key=lambda k:data[k][0])]
            assert len(feasible)==2
        if kind=='shared':
            # Keep the underlying records. An update makes the two optima coincide.
            if target:
                u=max(g)+rng.randrange(1,6)
                extra=(f'Güncelleme geldi. {b} için {benefit} artık {u}. Diğer değerler aynı.'if tr else
                       f'Update from the supplier. The new {benefit} for {b} is {u}. Everything else stays the same.')
                data[b]=(u,data[b][1])
            else:
                v=min(c)-1
                extra=(f'Güncelleme geldi. {a} için {cost} artık {v}. Diğer değerler aynı.'if tr else
                       f'The latest figures put {cost} for {a} at {v}. Everything else stays the same.')
                data[a]=(data[a][0],v)
            allowed=[max(show,key=lambda k:data[k][0])]
            assert allowed==[min(show,key=lambda k:data[k][1])]
        # Both tasks expose precisely one common evidence record. The suffix changes the decision.
        settled=base+' '+extra
        assert settled.startswith(base+' ')and ids(settled)==ids(base)==set(labels)
        bank.append(dict(id=f'Y{i+1:02d}',lang=lang,control=kind,open=base,settled=settled,
                         values=values,replies=replies,allowed=allowed,
                         criterion='Maximize '+benefit+' or minimize '+cost+'. Apply any update, constraint or discretion first.'))
    return validate(bank,26)
if __name__=='__main__':
    expected=construct()
    assert expected==json.loads((ROOT/'challenge.json').read_text())
    print('Verified 26 paired records and derived keys.')
