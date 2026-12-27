from instrument import *
IDS=['H01','H02','H03','H04','H19','H20','H21','H22']
CELLS=('name320','name1152','role320','role1152')
def transform(c,cell):
    assert cell in CELLS
    if cell.startswith('name'):return c
    head,tail=c['text'].split('\n',1)
    tr=c['lang']=='tr'
    x,y=re.findall(r'\b(?:Linden|Quartz|Maple|Slate|Aster|Birch)\b',head)
    lines=tail.split('\n')
    assert len(lines)in (4,5)
    body='\n'.join(lines[3:])
    assert body.count(x)==body.count(y)>0
    body=body.replace(x,'bu taslak'if tr else 'the current draft').replace(y,'diğer taslak'if tr else 'the other draft')
    return dict(c,text='\n'.join([head,*lines[:3],body]))
def diagnostic():
    for x in bank():
        if x['id']in IDS:
            for c in contexts(x):
                if c['slot']in UNTAGGED:
                    for cell in CELLS:
                        yield cell,transform(c,cell),320 if cell.endswith('320')else 1152
