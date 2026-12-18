"""Genera catálogos derivados: references/references.bib, references/references.csl.json y datasets/catalog.json.

Las referencias son metadatos de partida: NO están verificadas (véase docs/FUENTES.md).
Uso: python scripts/build_catalogs.py [--check]
"""
import argparse, hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def refs():
    return json.loads((ROOT / 'references/catalog.json').read_text(encoding='utf-8'))


def bibtex():
    out = ['% Generado por scripts/build_catalogs.py a partir de references/catalog.json.',
           '% Metadatos de partida: las fuentes están localizadas, no verificadas ni leídas íntegramente.', '']
    for r in refs():
        esc = lambda s: s.replace('\\', '').replace('{', '(').replace('}', ')').replace('&', r'\&').replace('%', r'\%')
        out += [f'@misc{{{r["id"]},', f'  title = {{{esc(r["title"])}}},', f'  howpublished = {{\\url{{{r["url"]}}}}},',
                f'  note = {{{esc(r["scope"])}. Estado: {esc(r["status"])}}},', '}', '']
    return '\n'.join(out)


def csl():
    items = [{'id': r['id'], 'type': 'webpage', 'title': r['title'], 'URL': r['url'], 'note': f'{r["scope"]}. Estado: {r["status"]}'} for r in refs()]
    return json.dumps(items, ensure_ascii=False, indent=2) + '\n'


def datasets():
    f = ROOT / 'datasets/synthetic_events.csv'
    data = f.read_bytes()
    entry = {
        'id': 'DS01', 'path': 'datasets/synthetic_events.csv',
        'description': 'Eventos artificiales con semilla fija para ejercicios y laboratorios.',
        'source': 'Generado en este repositorio (sintético)', 'license': 'Dato sintético propio; licencia por confirmar por el titular (véase DATA_LICENSES.md)',
        'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data), 'rows': data.count(b'\n') - 1,
        'columns': data.split(b'\n', 1)[0].decode('utf-8').strip().split(','),
        'version': (ROOT / 'VERSION').read_text().strip(),
        'provenance': 'Producido por el programa; no histórico ni derivado de personas reales',
        'limitations': 'No representa ningún operador ni mercado real; no usar para inferir comportamiento real',
        'terms': 'Sin datos personales; no redistribuir fuera del proyecto hasta confirmar licencia'}
    return json.dumps([entry], ensure_ascii=False, indent=2) + '\n'


TARGETS = {'references/references.bib': bibtex, 'references/references.csl.json': csl, 'datasets/catalog.json': datasets}

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    bad = 0
    for p, fn in TARGETS.items():
        text = fn()
        if a.check:
            if not (ROOT / p).is_file() or (ROOT / p).read_text(encoding='utf-8') != text:
                print('desactualizado', p)
                bad = 1
        else:
            (ROOT / p).write_text(text, encoding='utf-8')
    sys.exit(bad)
