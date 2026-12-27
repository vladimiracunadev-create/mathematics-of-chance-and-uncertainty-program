"""Aplica cabecera, figura y pie uniformes a los documentos del programa (idempotente).

Las cifras se leen de curriculum/summary.json y del inventario de clases, de modo que
no quedan desactualizadas. Uso: python scripts/build_chrome.py [--check]
"""
import argparse, json, os, re, sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
REPO = 'vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program'
PROGRAM = 'Mathematics of Chance and Uncertainty Program'

PAGES = {  # ruta -> (emoji, título)
    'CHANGELOG.md': ('📜', 'Registro de cambios'), 'ROADMAP.md': ('🗺️', 'Hoja de ruta'),
    'SECURITY.md': ('🔒', 'Seguridad'), 'CONTRIBUTING.md': ('🤝', 'Cómo contribuir'),
    'CODE_OF_CONDUCT.md': ('🧭', 'Código de conducta'), 'SUPPORT.md': ('🛟', 'Ayuda'),
    'INSTALL.md': ('🧰', 'Instalación'), 'DISCLAIMER.md': ('⚠️', 'Aviso importante'),
    'GOVERNANCE.md': ('🏛️', 'Gobernanza'), 'LICENSING_AUDIT.md': ('🔎', 'Auditoría de licencias'),
    'LICENSE-CONTENT.md': ('📚', 'Licencia del contenido'), 'DATA_LICENSES.md': ('🗃️', 'Licencias de datos'),
    'ASSET_LICENSES.md': ('🖼️', 'Licencias de recursos'), 'THIRD_PARTY_NOTICES.md': ('🌐', 'Avisos de terceros'),
    'TRADEMARKS.md': ('™️', 'Marcas'),
    'docs/README.md': ('📖', 'Documentación'), 'docs/EMPIEZA-AQUI.md': ('👋', 'Empieza aquí'),
    'docs/GUIA_DEL_ESTUDIANTE.md': ('🎓', 'Guía del estudiante'), 'docs/GUIA_DEL_FORMADOR.md': ('🧑‍🏫', 'Guía del formador'),
    'docs/RUTAS_DE_APRENDIZAJE.md': ('🧭', 'Rutas de aprendizaje'), 'docs/GLOSARIO.md': ('📖', 'Glosario'),
    'docs/PREGUNTAS_FRECUENTES.md': ('❓', 'Preguntas frecuentes'), 'docs/METODOLOGIA.md': ('🧪', 'Metodología'),
    'docs/ETICA.md': ('⚖️', 'Ética, seguridad y gobernanza'), 'docs/FUENTES.md': ('📚', 'Fuentes y evidencia'),
    'docs/VALIDACION.md': ('✅', 'Validación'), 'docs/PRUEBAS.md': ('🧫', 'Pruebas'),
    'docs/MANUAL_DEL_INVESTIGADOR.md': ('🔬', 'Manual del investigador'),
    'docs/GUIA_DE_DESARROLLO.md': ('🛠️', 'Guía de desarrollo'),
    'docs/DOCUMENTACION_DE_AGENTES.md': ('🤖', 'Documentación de agentes'),
    'docs/MODELO_DE_AMENAZAS.md': ('🧨', 'Modelo de amenazas'),
    'docs/ACCESIBILIDAD.md': ('♿', 'Accesibilidad'),
    'docs/RESULTADOS_CIENTIFICOS.md': ('📈', 'Resultados científicos'),
    'docs/CITACION.md': ('📖', 'Cómo citar'),
    'docs/MATRIZ_DE_CALIDAD.md': ('🧮', 'Matriz de calidad'),
    'docs/INFORME-0.1.0.md': ('🧾', 'Informe de la iteración 0.1.0'),
    'mathematics/README.md': ('🧱', 'Matemática base'),
    'combinatorics/README.md': ('🔢', 'Combinatoria'),
    'probability/README.md': ('🎲', 'Probabilidad'),
    'statistics/README.md': ('📊', 'Estadística'),
    'optimization/README.md': ('🧭', 'Optimización, decisión e información'),
    'simulations/README.md': ('🧪', 'Simulación'),
    'behavioral-sciences/README.md': ('🧠', 'Ciencias del comportamiento'),
    'formal-verification/README.md': ('✅', 'Verificación formal'),
    'quantum-computing/README.md': ('⚛️', 'Computación cuántica'),
    'cybersecurity/README.md': ('🔐', 'Ciberseguridad'),
    'artificial-intelligence/README.md': ('🤖', 'Inteligencia artificial'),
    'benchmarks/README.md': ('⏱️', 'Comparación de algoritmos'),
    'research/README.md': ('🔬', 'Metodología de investigación'),
    'applications/README.md': ('🧰', 'Aplicaciones'),
    'operators/README.md': ('🏢', 'Operadores y proveedores'),
    'datasets/README.md': ('🗃️', 'Datos'),
    'harness/README.md': ('🚦', 'Harness de revisión'),
    'portal/README.md': ('🌐', 'Portal educativo'),
    'examples/README.md': ('🧬', 'Ejemplos opcionales'),
    'countries/README.md': ('🌎', 'Jurisdicciones'),
    'assessments/README.md': ('📝', 'Evaluaciones'),
    'mathematical-methods/README.md': ('📐', 'Métodos matemáticos'),
    'regulations/README.md': ('⚖️', 'Regulaciones'),
    'docs/ALCANCE.md': ('🎯', 'Alcance'), 'docs/CLASES-POR-BLOQUE.md': ('📐', 'Clases por bloque'), 'docs/COMPETENCIAS.md': ('🏅', 'Competencias'),
    'docs/PROGRAMA.md': ('🏫', 'Programa académico'), 'docs/architecture.md': ('🏗️', 'Arquitectura'),
    'docs/pedagogy.md': ('🍎', 'Estándar pedagógico'), 'docs/status.md': ('📊', 'Estado del programa'),
    'docs/revision-curricular.md': ('🔬', 'Revisión curricular'), 'docs/patrimonio-sobrevenido.md': ('🏦', 'Patrimonio sobrevenido'),
    'docs/guia-redaccion-clase.md': ('✍️', 'Guía de redacción de una clase'),
    'docs/IDENTIDAD-DEL-PROGRAMA.md': ('🪪', 'Identidad del programa'), 'docs/LICENCIAS.md': ('📄', 'Licencias'),
    'docs/LICENSING_HISTORY.md': ('🕰️', 'Historia del licenciamiento'),
}


def _blocks():
    import json
    return [(b['id'], b['title'], b['lesson_count']) for b in json.loads((ROOT / 'curriculum/blocks.json').read_text(encoding='utf-8'))]


_OK = {}


def is_redacted(i):
    """Un bloque cuenta como redactado solo si su guía pasa scripts/validate_block.py (así el índice no promete lo que no existe)."""
    if i not in _OK:
        r = ROOT / 'curriculum' / f'B{i}' / 'README.md'
        if r.is_file() and '<!-- bloque:redactado -->' in r.read_text(encoding='utf-8'):
            from scripts.validate_block import validate
            _OK[i] = not validate(i)['errors']
        else:
            _OK[i] = False
    return _OK[i]


def _block_pages():
    out = {}
    for i, t, _ in _blocks():
        if (ROOT / 'curriculum' / f'B{i}' / 'README.md').is_file():
            out[f'curriculum/B{i}/README.md'] = ('📘', f'Bloque {i} — {t}')
            if is_redacted(i) and (ROOT / 'curriculum' / f'B{i}' / 'AUTOEVALUACION.md').is_file():
                out[f'curriculum/B{i}/AUTOEVALUACION.md'] = ('📝', f'Autoevaluación — B{i}')
    return out


PAGES.update(_block_pages())


def _lessons():
    return json.loads((ROOT / 'curriculum/lessons.json').read_text(encoding='utf-8'))


def _developed(x):
    f = ROOT / 'curriculum' / f"B{x['block']}" / f"{x['id']}.md"
    if x['block'] in os.environ.get('AUDIT_EXCLUDE_BLOCKS', '').split():
        return False
    return f.is_file() and re.search(r'(?m)^Estado:\s*desarrollada', f.read_text(encoding='utf-8'))


LESSON = re.compile(r'curriculum/B(\d+)/(B\d+-C\d+)\.md$')
PAGES.update({f"curriculum/B{x['block']}/{x['id']}.md": ('📗', f"{x['id']} — {x['title']}") for x in _lessons() if _developed(x)})


def lesson_nav(path):
    """Barra «← clase anterior · guía del bloque · clase siguiente →» de una clase desarrollada."""
    m = LESSON.match(path)
    if not m:
        return ''
    ls = [x for x in _lessons() if x['block'] == m.group(1)]
    k = [x['id'] for x in ls].index(m.group(2))
    parts = [f"[← {ls[k-1]['id']} {ls[k-1]['title']}]({ls[k-1]['id']}.md)" if k else '⛔ primera clase',
             f'[📘 Guía del bloque B{m.group(1)}](README.md)', '[🏠 README principal](../../README.md)',
             f"[{ls[k+1]['id']} {ls[k+1]['title']} →]({ls[k+1]['id']}.md)" if k < len(ls) - 1 else 'última clase ⛔']
    return ' · '.join(parts)


def stats():
    s = json.loads((ROOT / 'curriculum/summary.json').read_text(encoding='utf-8'))
    from scripts.audit_curriculum import audit
    return dict(blocks=s['blocks'], lessons=s['active_lessons'], developed=audit()['developed'],
                version=(ROOT / 'VERSION').read_text().strip())


def fmt(n):
    return f'{n:,}'.replace(',', '.')


def nav(prefix):
    items = [('🏠 Inicio', 'README.md'), ('👋 Empieza', 'docs/EMPIEZA-AQUI.md'), ('📚 Los 108 bloques', 'README.md#-los-108-bloques'), ('📋 Currículo', 'curriculum/README.md'),
             ('🧭 Rutas', 'docs/RUTAS_DE_APRENDIZAJE.md'), ('📖 Documentación', 'docs/README.md'),
             ('📚 Fuentes', 'docs/FUENTES.md'), ('❓ FAQ', 'docs/PREGUNTAS_FRECUENTES.md')]
    return ' ·\n'.join(f'[{t}]({prefix}{p})' for t, p in items)


def block_nav(path):
    """Barra «← anterior · todos los bloques · README principal · siguiente →» de un README de bloque (o su autoevaluación)."""
    m = re.match(r'curriculum/B(\d+)/(README|AUTOEVALUACION)\.md$', path)
    if not m:
        return lesson_nav(path)
    ids = [i for i, _, _ in _blocks()]
    titles = {i: t for i, t, _ in _blocks()}
    k = ids.index(m.group(1))
    prefix = '../' * path.count('/')
    here = m.group(1)
    parts = []
    parts.append(f'[← B{ids[k-1]} {titles[ids[k-1]]}](../B{ids[k-1]}/README.md)' if k > 0 else '⛔ primer bloque')
    if m.group(2) == 'AUTOEVALUACION':
        parts.append(f'[↩ Volver a la guía del bloque B{here}](README.md)')
    parts.append(f'[📚 Todos los bloques]({prefix}README.md#-los-108-bloques)')
    parts.append(f'[🏠 README principal]({prefix}README.md)')
    parts.append(f'[B{ids[k+1]} {titles[ids[k+1]]} →](../B{ids[k+1]}/README.md)' if k < len(ids) - 1 else 'último bloque ⛔')
    return ' · '.join(parts)


def block_status(i):
    """Marca de avance de las clases de un bloque, leída de los archivos."""
    ls = [x for x in _lessons() if x['block'] == i]
    done = [x for x in ls if _developed(x)]
    if not done:
        return '⬜ pendiente'
    pend = json.loads((ROOT / 'curriculum/pendientes-ampliacion.json').read_text(encoding='utf-8'))
    short = sum(1 for x in done if x['id'] in pend)
    if len(done) < len(ls):
        return f'🚧 {len(done)} de {len(ls)}'
    if not short:
        return f'✅ {len(done)} de {len(ls)}'
    return f'🔸 {len(done)} de {len(ls)} ({short} por ampliar)'


def block_index():
    rows = ['**Clases:** ✅ resueltas con el estándar completo (5.000 palabras, 3 SVG, 5 ejercicios) · '
            '🔸 escritas en versión breve, por ampliar · 🚧 en curso · ⬜ pendientes.', '',
            '| Bloque | Tema | Clases previstas | Clases resueltas | Contenido |', '|---|---|---:|---|---|']
    for i, t, n in _blocks():
        ok = is_redacted(i)
        rows.append(f'| [B{i}](curriculum/B{i}/README.md) | [{t}](curriculum/B{i}/README.md) | {n} | {block_status(i)} | ' + ('📘 guía de estudio + [autoevaluación](curriculum/B%s/AUTOEVALUACION.md)' % i if ok else '📝 ficha del bloque (guía pendiente)') + ' |')
    return '\n'.join(rows)


def header(path, emoji, title, st):
    prefix = '../' * path.count('/')
    b = lambda label, val, color, link: f'[![{label}](https://img.shields.io/badge/{label}-{val}-{color}?style=flat-square)]({prefix}{link})'
    badges = ' '.join([b('versión', st['version'], 'e67e22', 'CHANGELOG.md'),
                       b('bloques', str(st['blocks']), '7c5cff', 'curriculum/README.md'),
                       b('previstas', str(st['lessons']), '1f6feb', 'curriculum/README.md'),
                       b('desarrolladas', str(st['developed']), '2e8b57', 'docs/status.md'),
                       b('idioma', 'español', '1f6feb', 'README.md'),
                       b('código', 'MIT', '3fb950', 'LICENSE'),
                       b('contenido', 'CC_BY--NC--SA_4.0', '7c5cff', 'LICENSE-CONTENT.md')])
    return (f'<!-- cabecera:inicio -->\n<div align="center">\n\n# {emoji} {title}\n\n'
            f'**{PROGRAM} · {st["blocks"]} bloques · {fmt(st["lessons"])} clases previstas · {st["developed"]} clases desarrolladas**\n\n'
            f'{badges}\n\n{nav(prefix)}\n\n' + (f'**{block_nav(path)}**\n\n' if block_nav(path) else '') + '</div>\n\n---\n<!-- cabecera:fin -->\n')


def footer(path):
    p = '../' * path.count('/')
    return f'''<!-- pie:inicio -->
---

<div align="center">

{('**' + block_nav(path) + '**' + chr(10) + chr(10)) if block_nav(path) else ''}**Define · calcula · simula · verifica · interpreta · duda**

**[Inicio]({p}README.md)** · **[Currículo]({p}curriculum/README.md)** · **[Rutas]({p}docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario]({p}docs/GLOSARIO.md)** · **[Fuentes]({p}docs/FUENTES.md)** · **[Estado]({p}docs/status.md)** ·
**[Cambios]({p}CHANGELOG.md)** · **[Contribuir]({p}CONTRIBUTING.md)** · **[Seguridad]({p}SECURITY.md)** ·
**[Ayuda]({p}SUPPORT.md)** · **[Licencias]({p}LICENSING_AUDIT.md)**

<br>

Programa de estudio e investigación. No es un servicio de apuestas, de asesoría financiera ni de predicción de sorteos.

**¿Te resulta útil? ⭐ Dale una estrella al repositorio.**

[![GitHub stars](https://img.shields.io/github/stars/{REPO}?style=social)](https://github.com/{REPO}/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/{REPO}?style=social)](https://github.com/{REPO}/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 📐 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
'''


PALETTE = ['#7c5cff', '#2e8b57', '#1f6feb', '#e67e22', '#c0392b', '#8e44ad']


def page_svg(title, headings):
    hs = headings[:8] or ['Contenido']
    h = 70 + 34 * len(hs)
    rows = ''.join(
        f'<rect x="40" y="{62 + 34*i}" width="520" height="26" rx="6" fill="{PALETTE[i % 6]}" fill-opacity="0.18" stroke="{PALETTE[i % 6]}"/>'
        f'<text x="54" y="{80 + 34*i}" font-size="14" fill="#1a1a2e">{i+1}. {escape(t[:62])}</text>' for i, t in enumerate(hs))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 {h}" role="img">'
            f'<title>Mapa de la página: {escape(title)}</title>'
            f'<desc>Lista de las secciones principales del documento «{escape(title)}», en el orden en que aparecen.</desc>'
            f'<rect width="600" height="{h}" rx="12" fill="#f6f5ff" stroke="#7c5cff"/>'
            f'<text x="40" y="38" font-size="18" font-weight="bold" fill="#2b1f6b" font-family="sans-serif">{escape(title)}</text>'
            f'<g font-family="sans-serif">{rows}</g></svg>\n')


def cover_svg(st):
    cards = [(fmt(st['blocks']), 'bloques', '#7c5cff'), (fmt(st['lessons']), 'clases previstas', '#1f6feb'),
             (str(st['developed']), 'clases desarrolladas', '#2e8b57'), ('20', 'laboratorios', '#e67e22')]
    g = ''.join(f'<rect x="{40 + 215*i}" y="150" width="195" height="100" rx="12" fill="{c}" fill-opacity="0.15" stroke="{c}" stroke-width="2"/>'
                f'<text x="{137 + 215*i}" y="200" text-anchor="middle" font-size="34" font-weight="bold" fill="#1a1a2e">{n}</text>'
                f'<text x="{137 + 215*i}" y="228" text-anchor="middle" font-size="14" fill="#1a1a2e">{escape(l)}</text>' for i, (n, l, c) in enumerate(cards))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 300" role="img">'
            '<title>Portada: Mathematics of Chance and Uncertainty Program</title>'
            f'<desc>Cuatro cifras del programa: {st["blocks"]} bloques, {st["lessons"]} clases previstas, {st["developed"]} clases desarrolladas y 20 laboratorios.</desc>'
            '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6f5ff"/><stop offset="1" stop-color="#e8f0ff"/></linearGradient></defs>'
            '<rect width="900" height="300" rx="16" fill="url(#g)" stroke="#7c5cff" stroke-width="2"/>'
            '<g font-family="sans-serif"><text x="450" y="64" text-anchor="middle" font-size="26" font-weight="bold" fill="#2b1f6b">Matemática del azar y la incertidumbre</text>'
            '<text x="450" y="98" text-anchor="middle" font-size="16" fill="#1a1a2e">de la aritmética a la investigación · programa de aprendizaje, no de apuestas</text>'
            f'{g}<text x="450" y="282" text-anchor="middle" font-size="12" fill="#444">Cifras leídas de los catálogos; «desarrolladas» ≠ revisadas ni aprobadas</text></g></svg>\n')


def slug(path):
    return re.sub(r'[^a-z0-9]+', '_', path[:-3].lower()).strip('_')


def build_readme(st, write=True):
    f = ROOT / 'README.md'
    text = f.read_text(encoding='utf-8')
    text = re.sub(r'<!-- bloques:inicio -->.*?<!-- bloques:fin -->', lambda m: '<!-- bloques:inicio -->\n' + block_index() + '\n<!-- bloques:fin -->', text, flags=re.S)
    text = re.sub(r'\n*<!-- pie:inicio -->.*?<!-- pie:fin -->\n*', '\n', text, flags=re.S).rstrip() + '\n\n' + footer('README.md')
    if write:
        f.write_text(text, encoding='utf-8')
        (ROOT / 'assets/diagramas/portada.svg').write_text(cover_svg(st), encoding='utf-8')
    return text


def build(path, st, write=True):
    emoji, title = PAGES[path]
    f = ROOT / path
    text = f.read_text(encoding='utf-8')
    text = re.sub(r'<!-- cabecera:inicio -->.*?<!-- cabecera:fin -->\n*', '', text, flags=re.S)
    text = re.sub(r'<!-- figura:inicio -->.*?<!-- figura:fin -->\n*', '', text, flags=re.S)
    text = re.sub(r'\n*<!-- pie:inicio -->.*?<!-- pie:fin -->\n*', '\n', text, flags=re.S)
    text = re.sub(r'\A# .*\n+', '', text, count=1)  # el título pasa a la cabecera
    body = text.lstrip('\n').rstrip() + '\n'
    heads = [re.sub(r'^[^\w¿¡(]+', '', h).strip() for h in re.findall(r'(?m)^## (.+)$', body)]
    mb = re.match(r'curriculum/B(\d+)/README\.md$', path)
    if mb and not is_redacted(mb.group(1)):
        mb = None
    svg_rel = f'assets/diagramas/bloques/B{mb.group(1)}.svg' if mb else f'assets/diagramas/paginas/{slug(path)}.svg'
    prefix = '../' * path.count('/')
    fig = f'<!-- figura:inicio -->\n![Mapa de la página: {title}]({prefix}{svg_rel})\n<!-- figura:fin -->\n\n'
    lesson = LESSON.match(path)
    if lesson:
        fig = ''
    out = header(path, emoji, title, st) + '\n' + fig + body + '\n' + footer(path)
    if write:
        f.write_text(out, encoding='utf-8')
        if not mb and not lesson:
            (ROOT / svg_rel).write_text(page_svg(title, heads), encoding='utf-8')
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--check', action='store_true', help='falla si algún documento no está al día')
    a = ap.parse_args()
    st = stats()
    bad = []
    if a.check:
        if build_readme(st, write=False) != (ROOT / 'README.md').read_text(encoding='utf-8'):
            bad.append('desactualizado README.md')
    else:
        build_readme(st)
    for p in PAGES:
        if not (ROOT / p).is_file():
            bad.append(f'falta {p}')
            continue
        if a.check:
            if build(p, st, write=False) != (ROOT / p).read_text(encoding='utf-8'):
                bad.append(f'desactualizado {p}')
        else:
            build(p, st)
    for b in bad:
        print(b)
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main())
