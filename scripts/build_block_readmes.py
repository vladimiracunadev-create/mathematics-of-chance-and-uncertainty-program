"""Regenera, en los README de bloque ya redactados, la tabla de clases y el mapa SVG del bloque.

Uso: python scripts/build_block_readmes.py   (después, scripts/build_chrome.py)
"""
import json, re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARK = '<!-- bloque:redactado -->'


def lessons_of(bid):
    return [x for x in json.loads((ROOT / 'curriculum/lessons.json').read_text(encoding='utf-8')) if x['block'] == bid]


def status(lesson):
    f = ROOT / 'curriculum' / f'B{lesson["block"]}' / f'{lesson["id"]}.md'
    return 'desarrollada' if f.is_file() and re.search(r'(?m)^Estado:\s*desarrollada', f.read_text(encoding='utf-8')) else 'ficha'


def table(bid):
    rows = ['| Clase | Estado | Prerrequisitos |', '|---|---|---|']
    for x in lessons_of(bid):
        st = '✅ desarrollada' if status(x) == 'desarrollada' else '📝 ficha (por desarrollar)'
        rows.append(f'| [{x["id"]} — {x["title"]}]({x["id"]}.md) | {st} | {x["prerequisite"]} |')
    return '\n'.join(rows)


def svg(bid, title):
    ls = lessons_of(bid)
    cols = 10
    rows = (len(ls) + cols - 1) // cols
    h = 90 + rows * 54 + 40
    cells = []
    for i, x in enumerate(ls):
        r, c = divmod(i, cols)
        dev = status(x) == 'desarrollada'
        fill, stroke = ('#d9f2e3', '#2e8b57') if dev else ('#eceaf7', '#7c5cff')
        cells.append(f'<rect x="{30 + c*86}" y="{80 + r*54}" width="76" height="42" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
                     f'<text x="{68 + c*86}" y="{99 + r*54}" text-anchor="middle" font-size="12" font-weight="bold" fill="#1a1a2e">{x["id"].split("-")[1]}</text>'
                     f'<text x="{68 + c*86}" y="{114 + r*54}" text-anchor="middle" font-size="9" fill="#333">{"✔ escrita" if dev else "ficha"}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 910 %d" role="img">' % h +
            f'<title>Mapa de clases del bloque B{bid}: {escape(title)}</title>'
            f'<desc>Cuadrícula con las {len(ls)} clases del bloque B{bid} en orden de secuencia; las verdes están desarrolladas y las violetas son fichas por desarrollar.</desc>'
            f'<rect width="910" height="{h}" rx="12" fill="#f8f7ff" stroke="#7c5cff"/>'
            f'<text x="30" y="42" font-size="20" font-weight="bold" fill="#2b1f6b" font-family="sans-serif">B{bid} · {escape(title)}</text>'
            f'<text x="30" y="64" font-size="12" fill="#444" font-family="sans-serif">{len(ls)} clases en orden de secuencia (la cuadrícula se lee de izquierda a derecha)</text>'
            f'<g font-family="sans-serif">{"".join(cells)}</g>'
            f'<g font-family="sans-serif" font-size="11" fill="#333"><rect x="30" y="{h-30}" width="14" height="14" fill="#d9f2e3" stroke="#2e8b57"/><text x="50" y="{h-19}">desarrollada</text>'
            f'<rect x="150" y="{h-30}" width="14" height="14" fill="#eceaf7" stroke="#7c5cff"/><text x="170" y="{h-19}">ficha por desarrollar</text></g></svg>\n')


def build():
    (ROOT / 'assets/diagramas/bloques').mkdir(parents=True, exist_ok=True)
    n = 0
    for p in sorted((ROOT / 'curriculum').glob('B*/README.md')):
        t = p.read_text(encoding='utf-8')
        if MARK not in t:
            continue
        bid = p.parent.name[1:]
        title = next(b['title'] for b in json.loads((ROOT / 'curriculum/blocks.json').read_text(encoding='utf-8')) if b['id'] == bid)
        t = re.sub(r'<!-- clases:inicio -->.*?<!-- clases:fin -->', lambda m: f'<!-- clases:inicio -->\n{table(bid)}\n<!-- clases:fin -->', t, flags=re.S)
        p.write_text(t, encoding='utf-8')
        (ROOT / f'assets/diagramas/bloques/B{bid}.svg').write_text(svg(bid, title), encoding='utf-8')
        n += 1
    return n


if __name__ == '__main__':
    print(build(), 'bloques actualizados')
