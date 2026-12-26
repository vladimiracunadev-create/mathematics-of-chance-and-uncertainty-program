"""Validador estricto de clases desarrolladas (estándar de docs/pedagogy.md).

Comprueba: >=5000 palabras válidas, >=3 SVG originales distintos y seguros,
>=5 ejercicios resueltos, >=3 referencias, secciones mínimas, licencia,
duplicación y (opcional)
ejecución del código Python. No certifica exactitud ni sustituye la revisión humana.
"""
import argparse, hashlib, json, re, subprocess, sys, tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.audit_curriculum import count_words, prose  # noqa: E402

MIN_WORDS, MIN_SVG, MIN_EX, MIN_REF = 5000, 3, 5, 3
# Clases breves ya publicadas que todavía no cumplen el estándar. No se admiten nuevas.
PENDING = set(json.loads((ROOT / 'curriculum/pendientes-ampliacion.json').read_text(encoding='utf-8')))
SECTIONS = ('Resultados de aprendizaje', 'Errores frecuentes', 'Referencias')
CHROME = r'(?s)<!-- (cabecera|figura|pie):inicio -->.*?<!-- \1:fin -->'
FORBIDDEN_TAGS = {'script', 'foreignobject', 'iframe', 'object', 'embed'}


def check_svg(path):
    errors = []
    try:
        tree = ET.parse(path)
    except (ET.ParseError, OSError) as e:
        return [f'SVG inválido {path.name}: {e}']
    root = tree.getroot()
    if not root.tag.endswith('svg'):
        errors.append(f'{path.name}: raíz no es svg')
    if 'viewBox' not in root.attrib:
        errors.append(f'{path.name}: falta viewBox')
    names = {el.tag.split('}')[-1] for el in root.iter()}
    if 'title' not in names or 'desc' not in names:
        errors.append(f'{path.name}: faltan title/desc')
    for el in root.iter():
        tag = el.tag.split('}')[-1].lower()
        if tag in FORBIDDEN_TAGS:
            errors.append(f'{path.name}: etiqueta prohibida {tag}')
        for k, v in el.attrib.items():
            kn = k.split('}')[-1].lower()
            if kn.startswith('on'):
                errors.append(f'{path.name}: manejador de eventos {kn}')
            if kn == 'href' and not v.startswith('#'):
                errors.append(f'{path.name}: enlace externo {v}')
    return errors


def duplication_ratio(text):
    sents = [s.strip().lower() for s in re.split(r'(?<=[.!?])\s+', text) if len(s.split()) >= 8]
    return 0.0 if not sents else 1 - len(set(sents)) / len(sents)


def run_code(text):
    errors = []
    for i, block in enumerate(re.findall(r'```python\n(.*?)```', text, re.S), 1):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / 'b.py'
            f.write_text(block, encoding='utf-8')
            try:
                r = subprocess.run([sys.executable, '-I', str(f)], capture_output=True, text=True, timeout=60, cwd=d)
            except subprocess.TimeoutExpired:
                errors.append(f'bloque de código {i}: tiempo excedido')
                continue
            if r.returncode:
                errors.append(f'bloque de código {i}: {r.stderr.strip()[-200:]}')
    return errors


def validate(path, root=ROOT, run=False):
    path = Path(path)
    text = path.read_text(encoding='utf-8')
    errors = []
    body = re.sub(CHROME, '', text)
    words = count_words(body)
    chars = len(' '.join(prose(body).split()))
    short = path.stem in PENDING
    min_svg, min_ex = (2, 3) if short else (MIN_SVG, MIN_EX)
    if short and chars < 5000:
        errors.append(f'caracteres de prosa {chars} < 5000')
    elif not short and words < MIN_WORDS:
        errors.append(f'palabras válidas {words} < {MIN_WORDS}')
    for s in SECTIONS:
        if not re.search(rf'(?m)^## .*{s}', body):
            errors.append(f'falta la sección «{s}»')
    refs = [p for p in re.findall(r'!\[[^\]]*\]\(([^)]+\.svg)\)', text)]
    svgs = []
    for r in refs:
        p = (path.parent / r).resolve()
        if not p.is_file():
            errors.append(f'SVG inexistente {r}')
        else:
            svgs.append(p)
            errors += check_svg(p)
    if len({hashlib.sha256(p.read_bytes()).hexdigest() for p in svgs}) < min_svg:
        errors.append(f'menos de {min_svg} SVG distintos')
    sections = re.split(r'(?m)^### Ejercicio \d+', text)[1:]
    solved = [s for s in sections if re.search(r'\*\*Soluci[óo]n', s) and re.search(r'\*\*Verificaci[óo]n', s)]
    if len(solved) < min_ex:
        errors.append(f'ejercicios resueltos {len(solved)} < {min_ex}')
    m = re.search(r'(?ms)^## Referencias\s*\n(.*?)(?=^## |\Z)', text)
    nref = len(re.findall(r'(?m)^- ', m.group(1))) if m else 0
    if nref < MIN_REF:
        errors.append(f'referencias {nref} < {MIN_REF}')
    if 'CC BY-NC-SA 4.0' not in text:
        errors.append('falta aviso de licencia CC BY-NC-SA 4.0')
    dup = duplication_ratio(body)
    if dup > 0.05:
        errors.append(f'duplicación de oraciones {dup:.1%} > 5%')
    if run:
        errors += run_code(text)
    return dict(id=path.stem, chars=chars, words=words, svg=len(svgs), exercises=len(solved), references=nref, errors=errors)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('files', nargs='+')
    ap.add_argument('--run-code', action='store_true')
    a = ap.parse_args()
    bad = 0
    for f in a.files:
        r = validate(f, run=a.run_code)
        print(json.dumps(r, ensure_ascii=False))
        bad += bool(r['errors'])
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main())
