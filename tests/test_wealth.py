from contextlib import closing
import unittest, json, sqlite3
from decimal import Decimal
from pathlib import Path
from src.wealth_lab import reconcile, purchasing_power
ROOT=Path(__file__).resolve().parents[1]
class WealthTests(unittest.TestCase):
    def test_reconcile(self):
        self.assertEqual(reconcile(100, '0.15', 5)['net'], Decimal('80'))
    def test_real_value(self):
        self.assertEqual(purchasing_power(110, '0.1', 1), Decimal('100'))
    def test_invalid(self):
        for args in [(100, 2, 0), (100, 0, 101), (-1, 0, 0), (100, 'NaN', 0)]:
            with self.assertRaises(ValueError): reconcile(*args)
        with self.assertRaises(ValueError): purchasing_power(100, -1, 2)
    def test_catalog_alignment(self):
        lessons=json.loads((ROOT/'curriculum/lessons.json').read_text(encoding='utf8'))
        portal=json.loads((ROOT/'portal/data.js').read_text(encoding='utf8').removeprefix('const DATA = ').strip().removesuffix(';'))
        self.assertEqual({x['id'] for x in lessons},{x['id'] for x in portal['lessons']})
        with closing(sqlite3.connect(ROOT/'knowledge-base/catalog.sqlite')) as c:
            self.assertEqual({x['id'] for x in lessons},{x[0] for x in c.execute('select id from lesson')})
        for block in range(101,107):
            expected=next(b['lesson_count'] for b in json.loads((ROOT/'curriculum/blocks.json').read_text(encoding='utf8')) if b['id']==str(block))
            self.assertEqual(sum(x['block']==str(block) for x in lessons),expected)
            self.assertGreater(expected,20)
