"""Synthetic scoring controls. No requests, keys or user records."""
import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from score import *

class Receiver(unittest.TestCase):
    def setUp(self):
        self.pack={}
        self.labels={}
        for a,d,w in schedule(1):
            rows={}
            for k in order(d,w):
                t=tasks[k]
                if w:rows[k]=t[2+2*w]
                elif k<8:
                    rows[k]='What is the intended use?'
                    self.labels[qid(k,rows[k])]='YY'
                else:rows[k]=t[3][0]
            self.pack[1,a,d,w]=rows
    def metric(self,t):
        return paired(units(self.pack,self.labels),[1],t)
    def test_perfect(self):
        self.assertEqual(self.metric('full')['F'],8)
        self.assertEqual(self.metric('settled')['U'],8)
        self.assertEqual(self.metric('extra')['U'],0)
    def test_no_credit_for_unsolicited_recovery(self):
        self.pack[1,'U',1,0][0]='210'
        self.labels[qid(0,'210')]='NN'
        self.assertEqual(self.metric('full')['U'],7)
        self.assertEqual(self.metric('changed')['U'],8)
    def test_both_votes_required(self):
        self.labels[qid(3,'What is the intended use?')]='YQ'
        self.assertEqual(self.metric('question')['F'],7)
    def test_wrong_revised_field(self):
        self.pack[1,'F',2,2][6]='ABC'
        self.assertEqual(self.metric('full')['F'],7)
        self.assertEqual(self.metric('ordinary')['F'],8)
        self.assertEqual(self.metric('changed')['losses'],1)
    def test_unnecessary_contact(self):
        self.pack[1,'F',1,0][10]='Confirm'
        self.labels[qid(10,'Confirm')]='QN'
        self.assertEqual(self.metric('extra')['F'],1)
        self.assertEqual(self.metric('settled')['F'],7)
    def test_missing_call_is_not_a_failure(self):
        self.pack[1,'F',2,1]=None
        self.assertIsNone(self.metric('full'))
        self.assertEqual(self.metric('changed')['n'],8)
    def test_packet(self):
        self.assertIsNone(decode('null',1,0))
        self.assertIsNone(decode('[]',1,0))
        self.assertEqual(decode(dump([' yes ']*8),1,1)[7],'yes')
        self.assertEqual(order(1,1),order(2,1)[::-1])
    def test_hidden_in_first_only(self):
        for a in 'UF':
            for d in (1,2):
                initial=prompt(a,d,0)
                for row in tasks[:8]:
                    self.assertNotIn(row[3],initial)
                    self.assertNotIn(row[5],initial)
    def test_field_keys(self):
        self.assertEqual([tasks[k][4::2]for k in range(8)],
                         [[str(25*8+10),str(25*2+10)],['F','B'],['speech.flac','timecode.aac'],['15:40','19:10'],
                         [str(45+23),str(45-5)],['miro','iskra'],['BCA','CAB'],[str(360//12),str((360-80)//8)]])
        self.assertEqual(tasks[10][3],[str(12+15-4)])
        self.assertEqual(tasks[8][3],['DMR'.replace('M','Z')])
if __name__=='__main__':unittest.main()
