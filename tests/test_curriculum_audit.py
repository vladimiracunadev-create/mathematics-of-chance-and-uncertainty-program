import unittest, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
from scripts.audit_curriculum import count_words, audit

class CurriculumAudit(unittest.TestCase):
    def test_prose(self):
        self.assertEqual(count_words('# Título\nProbabilidad matemática.\n```python\nprint(123)\n```\n## Referencias\nBibliografía excluida'), 2)
    def test_inventory(self):
        data = audit()
        self.assertEqual(data['total'], len(json.loads((ROOT/'curriculum/lessons.json').read_text(encoding='utf8'))))
        self.assertEqual(data['certified_complete'], 0)
        self.assertEqual(len({x['id'] for x in data['lessons']}), data['total'])
