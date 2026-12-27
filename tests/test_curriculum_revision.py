from contextlib import closing
import json, sqlite3, unittest, zipfile
from collections import Counter
from graphlib import TopologicalSorter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def load(p): return json.loads((ROOT/p).read_text(encoding='utf8'))

class CurriculumRevision(unittest.TestCase):
    def test_counts_and_prerequisites(self):
        b=load('curriculum/blocks.json'); l=load('curriculum/lessons.json'); s=load('curriculum/summary.json')
        counts=Counter(x['block'] for x in l)
        self.assertEqual(dict(counts),{x['id']:x['lesson_count'] for x in b})
        self.assertEqual(len(l),s['active_lessons']); self.assertEqual(len(b),s['blocks'])
        self.assertEqual(len(set(counts.values())),s['distinct_block_sizes'])
        self.assertEqual(s['minimum_words'],5000*len(l)); self.assertEqual(s['minimum_svg'],3*len(l)); self.assertEqual(s['minimum_solved_exercises'],5*len(l))
        self.assertEqual(len(set((x['block'],x['title'].casefold()) for x in l)),len(l))
        g={x['id']:set(x['prerequisites']) for x in b}
        self.assertTrue(set.union(*g.values())<=set(g))
        order=list(TopologicalSorter(g).static_order()); self.assertEqual(len(order),len(b))
        saved=load('curriculum/prerequisite-order.json'); self.assertEqual(set(saved),set(g)); positions={x:i for i,x in enumerate(saved)}
        self.assertTrue(all(positions[p]<positions[x] for x in g for p in g[x]))
        for block in b:
            units=[x for x in l if x['block']==block['id']]
            self.assertEqual([x['sequence'] for x in units],list(range(1,len(units)+1)))
            self.assertEqual(block['topics'],[x['title'] for x in units])
            self.assertTrue(block['review_rationale'])
    def test_aliases_and_archive(self):
        l=load('curriculum/lessons.json'); a=load('curriculum/aliases.json'); old=load('curriculum/legacy/lesson-ids.json'); active={x['id'] for x in l}; aliases={x['id'] for x in a}; renum=load('curriculum/alias-clases.json')['mapa']
        self.assertFalse(active&aliases); self.assertEqual(len(aliases),len(a)); self.assertTrue(set(old)<=active|aliases|set(renum))
        self.assertTrue(all(v in active for v in renum.values())); self.assertFalse(aliases&set(renum)); self.assertTrue(all(x['target'] in active for x in a))
        for x in l+a:
            p=ROOT/'curriculum'/x['id'].split('-')[0]/(x['id']+'.md')
            if x['id'] not in aliases: self.assertTrue(p.is_file(),str(p))
            elif p.is_file(): self.assertIn(x['target'],p.read_text(encoding='utf8'))
        with zipfile.ZipFile(ROOT/'curriculum/legacy/curriculum-v0.1.0-patrimonio.zip') as z:
            self.assertIsNone(z.testzip()); self.assertEqual({p.rsplit('/',1)[-1][:-3] for p in z.namelist() if '-C' in p and p.endswith('.md')},set(old))
    def test_numeracion_consecutiva_desde_b16(self):
        l=load('curriculum/lessons.json'); blocks=Counter(x['block'] for x in l)
        for b,n in blocks.items():
            ids=[x['id'] for x in l if x['block']==b]
            self.assertEqual(ids,[f'B{b}-C{i:02d}' for i in range(1,n+1)] if int(b)>=16 else ids)
    def test_sqlite_portal_and_references(self):
        l=load('curriculum/lessons.json'); a=load('curriculum/aliases.json'); b=load('curriculum/blocks.json'); refs=load('references/catalog.json'); rids={r['id'] for r in refs}
        self.assertTrue(all(set(x['reference_seeds'])<=rids for x in l))
        portal=json.loads((ROOT/'portal/data.js').read_text(encoding='utf8').removeprefix('const DATA = ').strip().removesuffix(';'))
        self.assertEqual(portal['lessons'],l); self.assertEqual(portal['aliases'],a); self.assertEqual(portal['blocks'],b)
        with closing(sqlite3.connect(ROOT/'knowledge-base/catalog.sqlite')) as c:
            self.assertEqual(set(c.execute('SELECT id, target FROM lesson_alias')),{(x['id'],x['target']) for x in a})
            self.assertEqual(dict(c.execute('SELECT id,lesson_count FROM curriculum_block')),{x['id']:x['lesson_count'] for x in b})
            self.assertEqual(set(c.execute('SELECT id,title FROM lesson')),{(x['id'],x['title']) for x in l})
            self.assertEqual(c.execute('PRAGMA integrity_check').fetchone()[0],'ok')
