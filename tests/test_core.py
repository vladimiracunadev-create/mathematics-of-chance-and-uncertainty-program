from contextlib import closing
import unittest, json, sqlite3, math
from pathlib import Path
from src.chance_lab import choose, coverage, exact_distribution, brier, run
from harness.review import validate
ROOT=Path(__file__).resolve().parents[1]
def close(a,b):
    if isinstance(a,float) and isinstance(b,float): return math.isclose(a,b,rel_tol=1e-6,abs_tol=1e-15)
    if isinstance(a,dict) and isinstance(b,dict): return a.keys()==b.keys() and all(close(a[k],b[k]) for k in a)
    if isinstance(a,list) and isinstance(b,list): return len(a)==len(b) and all(close(x,y) for x,y in zip(a,b))
    return a==b
class Core(unittest.TestCase):
    def test_combinations(self): self.assertEqual(choose(49,6),13983816)
    def test_invalid(self):
        with self.assertRaises(ValueError): choose(2,3)
    def test_distribution(self): self.assertEqual(sum(exact_distribution(10,3).values()),1)
    def test_coverage(self): self.assertEqual(coverage(4,3,2,[(0,1,2)])[0],3)
    def test_brier(self): self.assertAlmostEqual(brier([.5],[1]),.25)
    def test_labs(self):
        for i in range(1,21):
            with self.subTest(lab=i):
                expected=json.loads((ROOT/f'laboratories/L{i:02}/expected.json').read_text(encoding='utf8'))
                got=json.loads(json.dumps(run(i)));self.assertTrue(close(got,expected),f'lab {i}: {got} != {expected}')
    def test_catalog(self):
        x=json.loads((ROOT/'curriculum/lessons.json').read_text(encoding='utf8')); summary=json.loads((ROOT/'curriculum/summary.json').read_text(encoding='utf8'));self.assertEqual(len(x),summary['active_lessons']);self.assertEqual(len({a['id'] for a in x}),len(x))
    def test_database(self):
        with closing(sqlite3.connect(ROOT/'knowledge-base/catalog.sqlite')) as c: self.assertEqual(c.execute('select count(*) from jurisdiction').fetchone()[0],50);self.assertEqual(c.execute('pragma integrity_check').fetchone()[0],'ok')
    def test_review(self): self.assertFalse(validate({'claim':'test'}));self.assertFalse(validate(dict(claim='x',evidence_ids=['R01'],assumptions=[],limitations=[],status='human-reviewed',author='a',reviewer='a')))
    def test_notebooks(self):
        for p in sorted((ROOT/'notebooks').glob('*.ipynb')):
            with self.subTest(notebook=p.name):
                ns={'__name__':'notebook'}
                for cell in json.loads(p.read_text(encoding='utf8'))['cells']:
                    if cell['cell_type']=='code':
                        # Ejecuta definiciones y resultado, sin imprimir en pruebas.
                        import contextlib,io
                        with contextlib.redirect_stdout(io.StringIO()): exec(''.join(cell['source']),ns)
                self.assertIn('resultado',ns)
if __name__=='__main__': unittest.main()
