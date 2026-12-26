import tempfile, unittest
from pathlib import Path
from scripts.validate_lesson import validate, check_svg, duplication_ratio

GOOD_SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><title>t</title><desc>d</desc><rect width="%d" height="5"/></svg>'


def make(tmp, words=6500, svgs=3, exercises=5, refs=3, lic=True, bad_svg=None):
    tmp = Path(tmp)
    (tmp / 'a').mkdir(exist_ok=True)
    body = ' '.join(f'Concepto{i} explica una idea distinta sobre el tema {i}.' for i in range(words // 9 + 1))
    parts = ['# X-C01 | T\n', '## Resultados de aprendizaje\n', body + '\n', '## Errores frecuentes\n']
    for i in range(svgs):
        f = tmp / 'a' / f'{i}.svg'
        f.write_text(bad_svg if (bad_svg and i == 0) else GOOD_SVG % (i + 1), encoding='utf-8')
        parts.append(f'![fig](a/{i}.svg)\n')
    for i in range(exercises):
        parts.append(f'### Ejercicio {i+1}\n**Enunciado** x\n**Solución** y\n**Verificación** z\n')
    parts.append('## Referencias\n' + ''.join(f'- Obra {i}\n' for i in range(refs)))
    if lic:
        parts.append('CC BY-NC-SA 4.0\n')
    p = tmp / 'X-C01.md'
    p.write_text('\n'.join(parts), encoding='utf-8')
    return p


class ValidateLesson(unittest.TestCase):
    def run_case(self, **kw):
        with tempfile.TemporaryDirectory() as d:
            return validate(make(d, **kw))['errors']

    def test_ok(self):
        self.assertEqual(self.run_case(), [])

    def test_short(self):
        self.assertTrue(any('palabras' in e for e in self.run_case(words=3000)))

    def test_missing_svgs(self):
        self.assertTrue(any('SVG' in e for e in self.run_case(svgs=2)))

    def test_invalid_svg(self):
        self.assertTrue(any('SVG inválido' in e for e in self.run_case(bad_svg='<svg')))

    def test_unsafe_svg(self):
        bad = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1 1"><title>t</title><desc>d</desc><script>1</script></svg>'
        self.assertTrue(any('prohibida' in e for e in self.run_case(bad_svg=bad)))

    def test_exercises_refs_license(self):
        self.assertTrue(any('ejercicios' in e for e in self.run_case(exercises=4)))
        self.assertTrue(any('referencias' in e for e in self.run_case(refs=2)))
        self.assertTrue(any('licencia' in e for e in self.run_case(lic=False)))

    def test_comparisons_are_not_stripped_as_html(self):
        from scripts.audit_curriculum import count_words
        self.assertEqual(count_words('si a < b\nentonces esto cuenta\ny c > d'), 9)

    def test_pending_list_only_shrinks(self):
        from scripts.validate_lesson import PENDING
        self.assertLessEqual(len(PENDING), 226)
        self.assertFalse([i for i in PENDING if i >= 'B11'])

    def test_duplication(self):
        s = 'Esta oración larga se repite de forma artificial muchas veces. '
        self.assertGreater(duplication_ratio(s * 20), 0.5)


class RealLessons(unittest.TestCase):
    def test_declared_developed_lessons_pass(self):
        root = Path(__file__).resolve().parents[1]
        for p in sorted((root / 'curriculum').glob('B*/B*-C*.md')):
            if 'Estado: desarrollada' in p.read_text(encoding='utf-8'):
                self.assertEqual(validate(p, run=False)['errors'], [], p.name)


if __name__ == '__main__':
    unittest.main()
