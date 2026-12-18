import re, unittest
from pathlib import Path
from scripts import build_chrome, check_links
ROOT = Path(__file__).resolve().parents[1]

REQUIRED = ['README.md', 'LICENSE', 'LICENSE-CONTENT.md', 'DATA_LICENSES.md', 'ASSET_LICENSES.md', 'THIRD_PARTY_NOTICES.md',
            'TRADEMARKS.md', 'CHANGELOG.md', 'ROADMAP.md', 'CONTRIBUTING.md', 'SECURITY.md', 'CODE_OF_CONDUCT.md', 'SUPPORT.md',
            'INSTALL.md', 'DISCLAIMER.md', 'GOVERNANCE.md', 'LICENSING_AUDIT.md', 'AGENTS.md', 'CITATION.cff', 'VERSION',
            'docs/README.md', 'docs/EMPIEZA-AQUI.md', 'docs/GUIA_DEL_ESTUDIANTE.md', 'docs/GUIA_DEL_FORMADOR.md', 'docs/GLOSARIO.md',
            'docs/PREGUNTAS_FRECUENTES.md', 'docs/RUTAS_DE_APRENDIZAJE.md', 'docs/METODOLOGIA.md', 'docs/ETICA.md', 'docs/FUENTES.md',
            'docs/VALIDACION.md', 'docs/CLASES-POR-BLOQUE.md', 'docs/MANUAL_DEL_INVESTIGADOR.md', 'docs/GUIA_DE_DESARROLLO.md', 'docs/DOCUMENTACION_DE_AGENTES.md',
            'docs/MODELO_DE_AMENAZAS.md', 'docs/ACCESIBILIDAD.md', 'docs/RESULTADOS_CIENTIFICOS.md', 'docs/CITACION.md', 'docs/MATRIZ_DE_CALIDAD.md', 'docs/INFORME-0.1.0.md',
            'references/references.bib', 'references/references.csl.json', 'datasets/catalog.json', 'docs/PRUEBAS.md', 'docs/ALCANCE.md', 'docs/COMPETENCIAS.md', 'docs/PROGRAMA.md',
            '.github/PULL_REQUEST_TEMPLATE.md', '.github/CODEOWNERS', '.github/dependabot.yml',
            '.github/ISSUE_TEMPLATE/config.yml', '.github/ISSUE_TEMPLATE/error-de-contenido.yml',
            '.github/ISSUE_TEMPLATE/fuente.yml', '.github/ISSUE_TEMPLATE/clase.yml',
            '.github/workflows/ci.yml', '.github/workflows/security.yml', '.github/workflows/links.yml',
            '.editorconfig', '.gitattributes', '.gitleaks.toml', 'assets/diagramas/portada.svg']


class Docs(unittest.TestCase):
    def test_required_files(self):
        self.assertEqual([f for f in REQUIRED if not (ROOT / f).is_file()], [])

    def test_internal_links(self):
        self.assertEqual(check_links.check(), [])

    def test_chrome_up_to_date(self):
        st = build_chrome.stats()
        for p in build_chrome.PAGES:
            self.assertEqual(build_chrome.build(p, st, write=False), (ROOT / p).read_text(encoding='utf-8'), p)
        self.assertEqual(build_chrome.build_readme(st, write=False), (ROOT / 'README.md').read_text(encoding='utf-8'))

    def test_catalogs_up_to_date(self):
        from scripts import build_catalogs
        for p, fn in build_catalogs.TARGETS.items():
            self.assertEqual((ROOT / p).read_text(encoding='utf-8'), fn(), p)

    def test_class_sizes_page_covers_every_block(self):
        import json
        page = (ROOT / 'docs/CLASES-POR-BLOQUE.md').read_text(encoding='utf-8')
        for b in json.loads((ROOT / 'curriculum/blocks.json').read_text(encoding='utf-8')):
            self.assertIn(f"| [B{b['id']}](", page)

    def test_dataset_hash(self):
        import hashlib, json
        for d in json.loads((ROOT / 'datasets/catalog.json').read_text(encoding='utf-8')):
            self.assertEqual(hashlib.sha256((ROOT / d['path']).read_bytes()).hexdigest(), d['sha256'])

    def test_version_consistent(self):
        v = (ROOT / 'VERSION').read_text().strip()
        for f, pat in [('package.json', r'"version":\s*"%s"'), ('pyproject.toml', r'version = "%s"'), ('CITATION.cff', r'version: %s')]:
            self.assertRegex((ROOT / f).read_text(), pat % re.escape(v), f)

    def test_readme_numbers_match_catalog(self):
        import json
        s = json.loads((ROOT / 'curriculum/summary.json').read_text(encoding='utf-8'))
        r = (ROOT / 'README.md').read_text(encoding='utf-8')
        self.assertIn(f"bloques-{s['blocks']}-", r)
        self.assertIn(f"previstas-{s['active_lessons']:,}".replace(',', '.'), r)

    def test_svgs_are_safe(self):
        from scripts.validate_lesson import check_svg
        for p in (ROOT / 'assets').rglob('*.svg'):
            self.assertEqual(check_svg(p), [], p.name)

    def test_badge_counts_match_status(self):
        from scripts.audit_curriculum import audit
        n = audit()['developed']
        self.assertIn(f'desarrolladas-{n}-', (ROOT / 'README.md').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
