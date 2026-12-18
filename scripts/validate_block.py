"""Valida el README y la autoevaluación de un bloque (docs/guia-redaccion-bloque.md).

Uso: python scripts/validate_block.py B01 [B02 ...] | --all-redacted
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.audit_curriculum import count_words  # noqa: E402
from scripts.validate_lesson import check_svg, duplication_ratio  # noqa: E402

MIN_WORDS = 5000
SECTIONS = ['De qué trata', 'Por qué está en ese lugar de la ruta', 'Antes de empezar', 'Mapa del bloque', 'Las clases', 'Clase por clase',
            'Conceptos clave paso a paso', 'Ejemplos guiados', 'Errores frecuentes y malentendidos', 'Glosario bilingüe', 'Al terminar podrás',
            'El hilo entre las clases', 'Debates abiertos y límites', 'Cómo estudiar el bloque', 'Para dar el bloque por cerrado', 'Referencias']
MARK = '<!-- bloque:redactado -->'


def validate(bid, root=ROOT):
    bid = bid.upper().lstrip('B')
    d = root / 'curriculum' / f'B{bid}'
    errors = []
    f = d / 'README.md'
    text = f.read_text(encoding='utf-8')
    if MARK not in text:
        return dict(id=f'B{bid}', words=0, errors=['no está marcado como redactado'])
    words = count_words(text)
    if words < MIN_WORDS:
        errors.append(f'palabras válidas {words} < {MIN_WORDS}')
    heads = re.findall(r'(?m)^## (.+?)\s*$', text)
    heads_clean = [re.sub(r'^[^\wÁÉÍÓÚÑ¿¡]+', '', h) for h in heads]
    pos = []
    for s in SECTIONS:
        if s not in heads_clean:
            errors.append(f'falta la sección «{s}»')
        else:
            pos.append(heads_clean.index(s))
    if pos != sorted(pos):
        errors.append('las secciones no están en el orden requerido')
    if '<!-- clases:inicio -->' not in text or '<!-- clases:fin -->' not in text:
        errors.append('faltan las marcas de la tabla de clases')
    lessons = [x for x in json.loads((root / 'curriculum/lessons.json').read_text(encoding='utf-8')) if x['block'] == bid]
    for x in lessons:
        if not re.search(rf'(?m)^### {re.escape(x["id"])} — ', text):
            errors.append(f'falta `### {x["id"]} — …` en «Clase por clase»')
    if '```mermaid' not in text:
        errors.append('falta un diagrama mermaid')
    svgs = [(d / m).resolve() for m in re.findall(r'!\[[^\]]*\]\(([^)]+\.svg)\)', text) if 'diagrams/' in m]
    if len(set(svgs)) < 2:
        errors.append('se requieren ≥ 2 SVG propios en assets/diagrams/')
    for s in set(svgs):
        errors += check_svg(s) if s.is_file() else [f'SVG inexistente {s.name}']
    m = re.search(r'(?ms)^## Referencias\s*\n(.*?)(?=^## |\Z)', text)
    if not m or len(re.findall(r'(?m)^- ', m.group(1))) < 3:
        errors.append('referencias < 3')
    if 'CC BY-NC-SA 4.0' not in text:
        errors.append('falta aviso de licencia')
    if duplication_ratio(text) > 0.05:
        errors.append('duplicación de oraciones > 5 %')
    if re.search(r'\b(TODO|XXX)\b|(?i:lorem ipsum)', text):
        errors.append('contiene marcadores de relleno')
    a = d / 'AUTOEVALUACION.md'
    if not a.is_file():
        errors.append('falta AUTOEVALUACION.md')
    else:
        t = a.read_text(encoding='utf-8')
        qs = re.split(r'(?m)^### Pregunta \d+', t)[1:]
        if len([q for q in qs if re.search(r'\*\*Respuesta', q)]) < 10:
            errors.append('autoevaluación: < 10 preguntas con respuesta')
    return dict(id=f'B{bid}', words=words, classes=len(lessons), svg=len(set(svgs)), errors=errors)


def redacted(root=ROOT):
    return [p.parent.name[1:] for p in sorted((root / 'curriculum').glob('B*/README.md')) if MARK in p.read_text(encoding='utf-8')]


if __name__ == '__main__':
    ids = redacted() if '--all-redacted' in sys.argv else [a for a in sys.argv[1:] if not a.startswith('--')]
    bad = 0
    for i in ids:
        r = validate(i)
        print(json.dumps(r, ensure_ascii=False))
        bad += bool(r['errors'])
    sys.exit(1 if bad else 0)
