import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'projects'))
import torch
from prepare import prepare
from model import Decoder, count, SIZES
from router import fit, build, HOME, route
from desk import review, open_log
from catalog import Catalog
from train import batch, stream, evaluate
from readout import complete

class TestCourse(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(1)
        torch.manual_seed(33)
    def test_counts(self):
        for size in SIZES:
            with torch.device("meta"):
                m = Decoder(size)
            self.assertEqual(count(size), sum(p.numel() for p in m.parameters()))
    def test_future(self):
        m = Decoder('check').eval()
        a = torch.tensor([[3, 7, 8, 9]])
        b = torch.tensor([[3, 7, 4, 6]])
        torch.testing.assert_close(m(a)[:, :2], m(b)[:, :2])
    def test_length(self):
        net = Decoder('check')
        with self.assertRaises(ValueError):
            net(torch.zeros(1, 33, dtype=torch.long))
    def test_empty(self):
        with self.assertRaises(ValueError):
            complete(Decoder('check'), '')
    def test_duplicates(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for split in ['train', 'dev', 'test']:
                (root / split).mkdir()
                (root / split / 'sample.txt').write_text('duplicate')
            with self.assertRaisesRegex(ValueError, 'Duplicate'):
                prepare(root / 'data', root)
    def test_shift(self):
        import numpy as np
        x, y = batch(np.arange(6), [1, 2], 3, 'cpu')
        self.assertEqual(y.tolist(), [[2,3,4], [3,4,5]])
        torch.testing.assert_close(x[:, 1:], y[:, :-1])
    def test_damaged(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / 'sample'
            prepare(root)
            (root / 'train.bin').write_bytes(b'edited')
            with self.assertRaisesRegex(ValueError, 'changed'):
                stream(root, 'train', 32)
    def test_custom_data(self):
        import math
        with tempfile.TemporaryDirectory() as folder:
            src = Path(folder)
            for part in ['train', 'dev', 'test']:
                (src / part).mkdir()
                (src / part / 'x.txt').write_text(part * 40)
            prepare(src / 'out', src)
            net = Decoder('check')
            net.out.weight.data.zero_()
            # Release the memory map before Windows removes the temporary directory.
            arr = stream(src / 'out', 'dev', 32)
            try:
                loss = evaluate(net, arr, 'cpu')
            finally:
                del arr
            self.assertAlmostEqual(loss, math.log(256), places=5)
    def test_catalog(self):
        c = Catalog()
        c.add('a', 'build')
        with self.assertRaises(ValueError):
            c.add('a', 'fix')
    def test_desk(self):
        summary, rows = build(HOME / 'tickets.csv')
        self.assertEqual(len(rows), 18)
        result = fit(rows)
        self.assertEqual(route(result, 'fix menu')[0], 'fix')
        db = open_log(':memory:')
        try:
            self.assertEqual(review(db, result, 'fix menu', 'no')[-1], 'hold')
            self.assertEqual(review(db, result, 'hello', 'yes')[-1], 'hold')
            self.assertEqual(review(db, result, 'fix menu', 'yes')[-1], 'accepted')
            self.assertEqual(db.execute('SELECT COUNT(*) FROM events').fetchone()[0], 3)
        finally:
            db.close()
if __name__ == '__main__':
    unittest.main()
