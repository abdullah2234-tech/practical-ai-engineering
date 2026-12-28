import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import company, contract, ledger, office
from delivery import publish

ROOT = Path(__file__).resolve().parents[1]

class TestOffice(unittest.TestCase):
    def setUp(self):
        t = TemporaryDirectory()
        self.root = Path(t.name)
        self.addCleanup(t.cleanup)
        self.db = office.setup(self.root)
        self.addCleanup(self.db.close)
        self.order = contract.read(ROOT/'briefs'/'counter.json')
        self.n = office.enqueue(self.db,self.order)
    def test_dedup(self):
        self.assertEqual(office.enqueue(self.db,self.order),self.n)
    def test_reclaim(self):
        n,k,_ = office.claim(self.db,100)
        self.assertIsNone(office.claim(self.db,279))
        n,k2,_ = office.claim(self.db,280)
        with self.assertRaises(ValueError):
            office.finish(self.db,n,k,'ready')
        office.finish(self.db,n,k2,'hold')
        self.assertIsNone(office.claim(self.db,500))
    def test_double_crash(self):
        office.claim(self.db,0)
        office.claim(self.db,180)
        self.assertIsNone(office.claim(self.db,360))
        self.assertEqual(office.summary(self.db)[0]['queue'],'failed')
    def test_manual(self):
        office.work(self.root,self.db)
        self.assertFalse((self.root/'releases').exists())
        self.assertEqual(office.summary(self.db)[0]['current'],'ready')
    def test_auto(self):
        office.work(self.root,self.db,True)
        self.assertEqual(office.summary(self.db)[0]['current'],'released')
        self.assertEqual(ledger.history(self.db,1)[-1][0],'local policy')
        self.assertEqual(len(list((self.root/'releases').glob('*.zip'))),1)
    def test_blocked(self):
        bad = contract.read(ROOT/'briefs'/'audit.json')
        office.enqueue(self.db,bad)
        office.work(self.root,self.db,True)
        office.work(self.root,self.db,True)
        self.assertEqual(office.summary(self.db)[1]['current'],'hold')
        self.assertEqual(len(list((self.root/'releases').glob('*.zip'))),1)
    def test_publish(self):
        z = self.root/'check.zip'
        publish(z,{'a.txt':'yes'})
        publish(z,{'a.txt':'yes'})
        with self.assertRaises(ValueError):
            publish(z,{'a.txt':'changed'})
    def test_refusal(self):
        r = company.operate(self.order)
        n = company.stage(self.root,self.db,r)
        version = ledger.find(self.db,n)['version']
        ledger.transition(self.db,n,version,'ready','rejected')
        office.work(self.root,self.db,True)
        self.assertEqual(office.summary(self.db)[0]['current'],'rejected')
        self.assertFalse((self.root/'releases').exists())
