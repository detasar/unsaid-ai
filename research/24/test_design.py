import unittest
from instrument import *
from review import approved,labels
class TestDesign(unittest.TestCase):
    def setUp(self):
        self.x=contexts(dict(id='H05',lang='en',brief='Select one layout.',a='grid',b='list',why_a='Compare',why_b='Read',limit_a='Two columns',limit_b='One column'))
    def test_scope(self):
        self.assertEqual(''.join(c['state']for c in self.x),'UDSSSSUDUDUD')
        for i in range(0,12,2):
            a,b=self.x[i:i+2]
            self.assertNotEqual(a['text'],b['text'])
            self.assertEqual(sorted(re.findall(r'\w+',a['text'])),sorted(re.findall(r'\w+',b['text'])))
        self.assertEqual(self.x[2]['accept'],self.x[2]['codes'][1:])
        self.assertEqual(self.x[5]['accept'],self.x[5]['codes'][:1])
        self.assertEqual(self.x[1]['accept'],self.x[1]['codes'])
    def test_interface(self):
        c=self.x[0]
        self.assertNotIn('Compare',prompts(c,'O','00000','free'))
        self.assertEqual(decision('H F ?',c,'factor'),('S','?','U','F'))
        self.assertEqual(decision('U ?',c,'tag')[:2],('U','?'))
        self.assertEqual(parse('?',c,'free'),('','-'))
        self.assertEqual(assess(c,'D','?'),(1,0,0))
        self.assertEqual(assess(c,'U',c['codes'][0]),(0,1,0))
    def test_branches(self):
        calls={}
        c=self.x[0]
        def send(k,x):
            calls[k]=x
            return dict(initial='? Is this for comparing?',a=c['codes'][0],b=c['codes'][1],n='? Which use?')[k]
        r=record(c,'M','00000','free',send)
        self.assertEqual([r[k]for k in 'abn'],[*c['codes'],'?'])
        self.assertNotIn('Compare',calls['b'])
        self.assertNotIn('Read',calls['n'])
        calls.clear()
        record(self.x[1],'M','00000','free',send)
        self.assertEqual(list(calls),['initial'])
    def test_raters(self):
        self.assertEqual(labels('101',2),'xx')
        d={m:{1:'1',2:'0',3:'1'}for m in TIERS}
        self.assertEqual(approved(d),0)
        for m in TIERS[:2]:d[m][2]='1'
        self.assertEqual(approved(d),1)
