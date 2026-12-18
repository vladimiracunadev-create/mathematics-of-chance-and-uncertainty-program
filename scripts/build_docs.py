"""Genera las páginas derivadas de los catálogos: docs/RUTAS_DE_APRENDIZAJE.md y docs/FUENTES.md.

Las tablas se leen de curriculum/*.json y references/catalog.json (fuente de verdad).
Después ejecutar scripts/build_chrome.py para aplicar cabecera y pie.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
J = lambda p: json.loads((ROOT / p).read_text(encoding='utf-8'))

ROUTES = [
    ('🧱 Fundamentos matemáticos', 'Aritmética, álgebra, funciones, lógica, conjuntos, números y grafos.', ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10']),
    ('🔢 Conteo y combinatoria', 'De contar casos a cubrir, condensar y demostrar.', ['11', '12', '13', '14', '15']),
    ('🎲 Probabilidad y estadística', 'Del espacio muestral a la inferencia, la regresión y los teoremas límite.', ['16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27']),
    ('🌀 Dinámica, decisión e información', 'Caos, medida, riesgos extremos, optimización, simulación, utilidad e información.', ['28', '29', '30', '31', '32', '33', '34', '35']),
    ('📜 Historia e investigadores', 'Orígenes, matemáticos de loterías y casinos, métodos y fracasos.', ['36', '37', '38', '39', '40']),
    ('🌎 Industrias y regulación', 'Loterías, casinos, hípica, deportes, mercados y operadores; derecho comparado.', [str(i) for i in range(41, 66)] + ['96', '97', '107']),
    ('🧠 Conducta y sociedad', 'Psicología, economía conductual, psicometría, diseño responsable e impacto social.', ['66', '67', '68', '69', '70']),
    ('💻 Ingeniería y datos', 'Arquitectura, datos, sistemas transaccionales, infraestructura y cálculo numérico.', ['71', '72', '73', '74', '75', '108']),
    ('🤖 Inteligencia artificial', 'Aprendizaje automático, agentes, descubrimiento algorítmico y ciencia supervisada.', [str(i) for i in range(76, 86)]),
    ('⚛️ Computación cuántica', 'Fundamentos, algoritmos, optimización y aleatoriedad cuántica.', ['86', '87', '88', '89', '90']),
    ('🔐 Seguridad y confianza', 'Seguridad, criptografía, auditoría de aleatoriedad, antifraude y certificación.', ['91', '92', '93', '94', '95']),
    ('🔬 Investigación e integración', 'Ética, metodología, observatorio científico y proyecto integrador.', ['98', '99', '100']),
    ('🏦 Patrimonio sobrevenido', 'Gestión inmediata, impuestos, banca, inversiones, criptoactivos y seguridad personal.', ['101', '102', '103', '104', '105', '106']),
]


def routes():
    blocks = {b['id']: b for b in J('curriculum/blocks.json')}
    order = J('curriculum/prerequisite-order.json')
    covered = [b for _, _, ids in ROUTES for b in ids]
    assert sorted(covered) == sorted(blocks), 'las rutas deben cubrir los 108 bloques una vez'
    out = ['# Rutas de aprendizaje', '',
           'El número de un bloque **no** determina el orden de estudio: el orden lo marca el grafo de prerrequisitos '
           '([`curriculum/prerequisite-order.json`](../curriculum/prerequisite-order.json)). Esta página se genera con '
           '`python3 scripts/build_docs.py` a partir de los catálogos.', '',
           '## 🗺️ Mapa de rutas', '', '```mermaid', 'flowchart LR',
           '    F["🧱 Fundamentos"] --> C["🔢 Conteo"] --> P["🎲 Probabilidad y estadística"]',
           '    P --> D["🌀 Dinámica y decisión"]', '    P --> H["📜 Historia"]', '    C --> I["🌎 Industrias y regulación"]',
           '    P --> I', '    P --> A["🤖 IA"]', '    A --> Q["⚛️ Cuántica"]', '    F --> S["🔐 Seguridad"]',
           '    I --> W["🏦 Patrimonio"]', '    S --> W', '    D --> R["🔬 Investigación"]', '    A --> R', '    W --> R', '```', '',
           'Cada flecha indica una dependencia conceptual general; los prerrequisitos exactos de cada bloque están en las tablas.', '']
    for name, desc, ids in ROUTES:
        out += [f'## {name}', '', desc, '', '| Bloque | Tema | Unidades | Prerrequisitos |', '|---|---|---:|---|']
        for i in ids:
            b = blocks[i]
            pre = ', '.join(f'B{p}' for p in b['prerequisites']) or '—'
            out.append(f'| [B{i}](../curriculum/B{i}/README.md) | {b["title"]} | {b["lesson_count"]} | {pre} |')
        out.append('')
    out += ['## 🧭 Orden de estudio recomendado (topológico)', '',
            'Secuencia completa que respeta todos los prerrequisitos. Puedes saltar bloques que ya dominas si tus prerrequisitos están cubiertos.', '']
    out += [' → '.join(f'B{i}' for i in order[k:k + 12]) + ('  ' if k + 12 < len(order) else '') for k in range(0, len(order), 12)]
    out += ['', '> Las rutas **no** implican que todas las clases estén desarrolladas. Consulta el [estado real](status.md).', '']
    (ROOT / 'docs/RUTAS_DE_APRENDIZAJE.md').write_text('\n'.join(out), encoding='utf-8')


def sources():
    refs = J('references/catalog.json')
    out = ['# Fuentes y evidencia', '',
           'Catálogo de partida de referencias ([`references/catalog.json`](../references/catalog.json)). **«Localizada» significa identificada en una búsqueda, '
           'no leída íntegramente ni verificada.** Comprobar que un enlace abre no equivale a verificar científicamente una fuente.', '',
           '## 🧭 Cómo se trata la evidencia', '',
           '| Nivel | Qué es | Cómo se usa |', '|---|---|---|',
           '| 🥇 Primaria o académica | Artículo original, libro académico, norma oficial, estándar, autoridad reguladora | Respalda afirmaciones matemáticas, jurídicas y empíricas |',
           '| 🥈 Técnica oficial | Documentación de proveedor o institución | Respalda hechos técnicos con fecha y versión |',
           '| 🥉 Contexto | Prensa, divulgación, declaraciones empresariales | Da contexto; **nunca** evidencia única de un resultado |',
           '| ⚠️ Preprint | Sin revisión por pares | Se rotula como tal |', '',
           'Reglas: cada afirmación material se vincula a su fuente; no se inventan DOI, páginas ni autores; lo no consultado se marca '
           '«consulta en línea no verificada»; la legislación exige texto consolidado y fecha de vigencia; las fuentes contradictorias se documentan.', '',
           '```mermaid', 'flowchart LR', '    A["Fuente localizada"] --> B["Abierta y leída"] --> C["Respalda la afirmación"] --> D["Revisada por otra persona"]',
           '    A -.->|no basta| X["Citar"]', '```', '',
           f'## 📚 Catálogo ({len(refs)} referencias)', '', '| ID | Fuente | Alcance | Estado |', '|---|---|---|---|']
    for r in refs:
        out.append(f'| {r["id"]} | [{r["title"]}]({r["url"]}) | {r["scope"]} | {r["status"]} |')
    out += ['', 'Bibliografía específica por clase: sección «Referencias» de cada clase desarrollada. Catálogo estructurado opcional en BibTeX o CSL JSON: pendiente.', '']
    (ROOT / 'docs/FUENTES.md').write_text('\n'.join(out), encoding='utf-8')


if __name__ == '__main__':
    routes()
    sources()
    print('ok')
