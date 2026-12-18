import json, shutil, tempfile, unittest
from pathlib import Path
from scripts import validate_block as vb

ROOT = Path(__file__).resolve().parents[1]
GOOD_SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><title>t</title><desc>d</desc><rect width="%d" height="5"/></svg>'


def fake_root(tmp, words=6500, drop=None, svgs=2, qs=10):
    """Crea un repositorio mínimo con un bloque «99» de dos clases."""
    tmp = Path(tmp)
    (tmp / 'curriculum/B99').mkdir(parents=True)
    (tmp / 'curriculum/lessons.json').write_text(json.dumps([{'id': 'B99-C01', 'block': '99', 'title': 'A'}, {'id': 'B99-C02', 'block': '99', 'title': 'B'}]), encoding='utf-8')
    (tmp / 'assets/diagrams/B99').mkdir(parents=True)
    body = ' '.join(f'Concepto{i} explica una idea distinta sobre el tema {i}.' for i in range(words // 9 + 1))
    parts = ['# B99 — T\n<!-- bloque:redactado -->\n']
    for s in vb.SECTIONS:
        if s == drop:
            continue
        parts.append(f'## {s}\n')
        if s == 'Mapa del bloque':
            parts.append('```mermaid\nflowchart LR\n A-->B\n```\n' + ''.join(f'![f](../../assets/diagrams/B99/0{i}.svg)\n' for i in range(1, svgs + 1)))
        elif s == 'Las clases':
            parts.append('<!-- clases:inicio -->\n<!-- clases:fin -->\n')
        elif s == 'Clase por clase':
            parts.append('### B99-C01 — A\ntexto\n### B99-C02 — B\ntexto\n' + body + '\n')
        elif s == 'Referencias':
            parts.append('- a\n- b\n- c\nCC BY-NC-SA 4.0\n')
        else:
            parts.append('texto\n')
    for i in range(1, svgs + 1):
        (tmp / f'assets/diagrams/B99/0{i}.svg').write_text(GOOD_SVG % i, encoding='utf-8')
    (tmp / 'curriculum/B99/README.md').write_text('\n'.join(parts), encoding='utf-8')
    (tmp / 'curriculum/B99/AUTOEVALUACION.md').write_text('# A\n' + ''.join(f'### Pregunta {i}\n**Respuesta** x\n' for i in range(qs)), encoding='utf-8')
    return tmp


class ValidateBlock(unittest.TestCase):
    def errs(self, **kw):
        with tempfile.TemporaryDirectory() as d:
            return vb.validate('99', root=fake_root(d, **kw))['errors']

    def test_ok(self):
        self.assertEqual(self.errs(), [])

    def test_short(self):
        self.assertTrue(any('palabras' in e for e in self.errs(words=2000)))

    def test_missing_section(self):
        self.assertTrue(any('Glosario' in e for e in self.errs(drop='Glosario bilingüe')))

    def test_missing_svg(self):
        self.assertTrue(any('SVG' in e for e in self.errs(svgs=1)))

    def test_weak_selfassessment(self):
        self.assertTrue(any('autoevaluación' in e for e in self.errs(qs=5)))


class RealBlocks(unittest.TestCase):
    def test_redacted_blocks_pass(self):
        for i in vb.redacted():
            self.assertEqual(vb.validate(i)['errors'], [], f'B{i}')


if __name__ == '__main__':
    unittest.main()
