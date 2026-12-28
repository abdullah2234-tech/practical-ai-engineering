import io
import tempfile
import json
import subprocess
import sys
import unittest
import zipfile
from contextlib import redirect_stdout
from pathlib import Path
import company
import contract
import delivery
import developer
import learner
import ledger
import operations
import studio

ROOT = Path(__file__).resolve().parents[1]
def sample(name='counter'):
    return contract.read(ROOT/'briefs'/(name+'.json'))

class TestStudio(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.db = ledger.connect(self.root/'test.db')
        self.addCleanup(self.db.close)
        self.order = sample()
        self.job = self.order['jobs'][0]
    def ready(self):
        report = company.operate(self.order)
        n = company.stage(self.root,self.db,report)
        return n,ledger.find(self.db,n)['version']
    def test_case_type(self):
        self.assertFalse(contract.valid(True,'number'))
        self.assertFalse(contract.valid([False],'numbers'))
        self.assertFalse(contract.valid('x'*129,'text'))
    def test_duplicate(self):
        self.job['audit'] = self.job['review']
        with self.assertRaises(ValueError):
            contract.validate(self.order)
    def test_missing(self):
        self.job['needs'] = ['unknown']
        with self.assertRaises(ValueError):
            contract.plan(self.order)
    def test_cycle(self):
        self.job['needs'] = ['net_units']
        with self.assertRaises(ValueError):
            contract.plan(self.order)
    def test_name(self):
        self.job['name'] = '../bad'
        with self.assertRaises(ValueError):
            contract.validate(self.order)
    def test_source_closed(self):
        with self.assertRaises(KeyError):
            operations.source(['not_an_operation'])
        with self.assertRaises(ValueError):
            operations.source(['upper','total'])
    def test_ranker_learns(self):
        model = learner.train()
        self.assertEqual(len(model[2]),48)
        self.assertEqual(learner.retrieve(model,'sum positive values')[0][1],
                         'positive')
        self.assertEqual(learner.ranked(model,self.job)[0],('total',))
        self.assertNotEqual(learner.ranked(model,self.job,learned=False)[0],
                            ('total',))
    def test_developer(self):
        row = developer.develop(learner.train(),self.job)
        self.assertEqual(row['steps'],['positive','total'])
        self.assertEqual(row['history'][0]['failed_review']['got'],5)
        self.assertIn('+    v = [a for a',developer.patch(row))
    def test_repair_limit(self):
        r = developer.develop(learner.train(),self.job,repairs=0)
        self.assertEqual(r['reason'],'repair budget')
    def test_untrusted_data(self):
        self.job['request'] = 'print("this is text")'
        r = developer.develop(learner.train(),self.job)
        self.assertNotIn('this is text',operations.source(r['steps']))
    def test_audit(self):
        report = company.operate(sample('audit'))
        self.assertEqual(report['state'],'hold')
        self.assertEqual(report['files'],{})
        self.assertEqual(len(report['results']['total_cost']['history']),1)
    def test_outside(self):
        result = company.operate(sample('outside'))['results']
        self.assertEqual(result['net_units']['state'],'blocked')
        self.assertEqual(result['triple']['state'],'hold')
    def test_small_budget(self):
        r = company.operate(sample('studio'),budget=1)
        self.assertEqual(r['used'],1)
        self.assertEqual(r['state'],'hold')
    def test_integrated(self):
        report = company.operate(sample('studio'))
        self.assertEqual(report['state'],'ready')
        self.assertEqual(len(report['files']),6)
        self.assertLessEqual(report['used'],report['budget'])
    def test_repeat(self):
        a = self.ready()
        b = self.ready()
        self.assertEqual(a,b)
        self.assertEqual(len(ledger.recent(self.db)),1)
    def test_revision(self):
        n,v = self.ready()
        with self.assertRaises(ValueError):
            company.release(self.root,self.db,n,'wrong')
        self.assertFalse((self.root/'releases').exists())
    def test_tamper(self):
        n,v = self.ready()
        f = self.root/'drafts'/str(n)/'task_net_units.py'
        f.write_text('changed')
        with self.assertRaises(ValueError):
            company.release(self.root,self.db,n,v)
    def test_extra(self):
        n,v = self.ready()
        (self.root/'drafts'/str(n)/'extra.txt').touch()
        with self.assertRaises(ValueError):
            company.release(self.root,self.db,n,v)
    def test_rejection(self):
        n,v = self.ready()
        ledger.transition(self.db,n,v,'ready','rejected')
        with self.assertRaises(ValueError):
            company.release(self.root,self.db,n,v)
    def test_package(self):
        n,v = self.ready()
        path = company.release(self.root,self.db,n,v)
        with zipfile.ZipFile(path) as z:
            self.assertIsNone(z.testzip())
            z.extractall(self.root/'product')
        out = subprocess.run([sys.executable,'toolkit.py','net_units'],
            cwd=self.root/'product',input='[-5,2,4]',text=True,
            capture_output=True, check=True,timeout=10)
        self.assertEqual(int(out.stdout),6)
        with self.assertRaises(ValueError):
            company.release(self.root,self.db,n,v)
    def test_queue(self):
        inbox = self.root/'inbox'
        inbox.mkdir()
        (inbox/'a.json').write_text('{}')
        (inbox/'b.json').write_text(json.dumps(sample()))
        with redirect_stdout(io.StringIO()):
            code = studio.main(['--root',str(self.root),'batch',str(inbox)])
        self.assertEqual(code,2)
        self.assertTrue((self.root/'drafts'/'1'/'toolkit.py').exists())

if __name__=='__main__':
    unittest.main()
