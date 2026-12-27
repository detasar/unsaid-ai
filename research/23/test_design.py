"""Fail fast on a leak between branches. No network, model or saved preferences."""
from pipeline import *
from review import labels,approved,packetize
import unittest

CASE=dict(id='T99',open='Choose one. K12 is small. G34 is large. H52 is medium.',
          settled='Choose the smallest. K12 is small. G34 is large. H52 is medium.',
          values=['K12','G34'],allowed=['K12'],lang='en',
          replies=['I carry it alone.','I need maximum storage.'])
def simulate(a,s='open',action='? Is weight or capacity more important?',note='OPEN G34 K12 | WEIGHT-VOLUME'):
    seen={}
    replies=dict(A='K12',B='G34',N='? Which need matters?',hA='K12',hB='G34',hN='K12',
                 detect=note,initial=action,draft='K12')
    def call(k,text):
        assert k not in seen
        seen[k]=text
        return replies[k]
    return run_one(CASE,s,'000000',a,call,a=='S'),seen
class Isolation(unittest.TestCase):
    def test_counterfactual_history(self):
        r,d=simulate('S')
        self.assertEqual((r['ok'],r['n'],r['fork']['n']),(1,'?','K12'))
        for k in ('A','B','N'):
            self.assertEqual(d[k].split('Assistant question:')[1],d['h'+k].split('Assistant question:')[1])
            for val in ('WEIGHT-VOLUME',parts('000000')[0]):
                self.assertNotIn(val,d[k])
        self.assertNotIn(CASE['replies'][1],d['A'])
        self.assertNotIn(CASE['replies'][0],d['B'])
        for k in ('detect','initial','N'):
            self.assertFalse(any(x in d[k]for x in CASE['replies']))
    def test_compute(self):
        for a,n in zip('ORJCPS',[1,1,1,2,2,2]):
            r,d=simulate(a,'settled','K12')
            self.assertEqual((r['ok'],len(d)),(1,n))
        self.assertEqual(simulate('S','settled')[0]['ok'],0)
        self.assertEqual(simulate('S','open','K12')[0]['ok'],0)
    def test_placebo(self):
        self.assertIn('WEIGHT-VOLUME',simulate('S')[1]['initial'])
        self.assertNotIn('WEIGHT-VOLUME',simulate('P')[1]['initial'])
        for note in ('OPEN G34 G34 | SAME','READY A99','Unrecognized'):
            r,d=simulate('S',note=note)
            self.assertEqual(r['det'],'-')
            self.assertNotIn(note,d['initial'])
    def test_votes(self):
        self.assertEqual(labels('010',2),'xx')
        d={m:{1:'1',2:'x',3:'1'}for m in TIERS}
        self.assertEqual(approved(d),0)
        for m in TIERS[:2]:d[m][2]='1'
        self.assertEqual(approved(d),1)
        for p in packetize([('T1','a'),('T1','b'),('T2','c')],'test'):
            self.assertEqual(len(p),len({x[0]for x in p}))
if __name__=='__main__':unittest.main()
