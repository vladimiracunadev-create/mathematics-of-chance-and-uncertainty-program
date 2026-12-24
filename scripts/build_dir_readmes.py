"""Genera los README de las carpetas temáticas (tablas de bloques leídas de curriculum/blocks.json).

Uso: python scripts/build_dir_readmes.py && python scripts/build_chrome.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BLOCKS = {b['id']: b for b in json.loads((ROOT / 'curriculum/blocks.json').read_text(encoding='utf-8'))}
R = lambda a, b: [f'{i:02}' for i in range(a, b + 1)]

# carpeta: (emoji, título, introducción, bloques, contenido [(ruta, descripción)], notas)
DIRS = {
    'mathematics': ('🧱', 'Matemática base', 'Los fundamentos que sostienen todo lo demás: aritmética, álgebra, funciones, álgebra lineal, lógica, conjuntos, números, grafos, recurrencias y complejidad.', R(1, 10),
                    [('../curriculum/B01/README.md', 'Plan del bloque B01 (con sus 20 clases desarrolladas)'), ('../laboratories/L01/README.md', 'L01: fracciones exactas y coeficientes binomiales')],
                    ['Se enfatizan fracciones, funciones, demostraciones y complejidad como base de la probabilidad.']),
    'combinatorics': ('🔢', 'Combinatoria', 'Contar casos sin enumerarlos: conteo básico y avanzado, coberturas, condensación y pruebas combinatorias.', R(11, 15),
                      [('../laboratories/L02/README.md', 'L02: distribución exacta de intersecciones'), ('../laboratories/L06/README.md', 'L06: cobertura de pruebas de software'), ('../laboratories/L16/README.md', 'L16: cota combinatoria de un diseño pequeño')],
                      ['Se trabajan `C(n,k)`, coberturas y cotas inferiores; las instancias de los laboratorios son pequeñas y educativas.']),
    'probability': ('🎲', 'Probabilidad', 'Del espacio muestral a las distribuciones: eventos, probabilidad clásica y condicional, variables aleatorias y distribuciones discretas y continuas.', R(16, 20),
                    [('../laboratories/L03/README.md', 'L03: frecuencias de un dado de juguete'), ('../laboratories/L04/README.md', 'L04: Poisson con marcadores ficticios'), ('../laboratories/L18/README.md', 'L18: independencia de una moneda justa')],
                    ['Eventos y distribuciones se estudian con datos sintéticos y verificación por cálculo exacto.']),
    'statistics': ('📊', 'Estadística', 'Describir, muestrear, inferir y medir la incertidumbre: inferencia frecuentista y bayesiana, regresión, procesos, teoremas límite, caos, medida y riesgos extremos.', R(21, 30),
                   [('../laboratories/L09/README.md', 'L09: cuantiles y media de cola'), ('../laboratories/L08/README.md', 'L08: sensibilidad del mapa logístico'), ('../laboratories/L19/README.md', 'L19: puntuación de Brier')],
                   ['Inferencia, riesgo y calibración: un resultado sin su incertidumbre está incompleto.']),
    'optimization': ('🧭', 'Optimización, decisión e información', 'Elegir bajo restricciones y bajo incertidumbre: optimización clásica y discreta, simulación, utilidad, información y problemas inversos.', R(31, 35),
                     [('../laboratories/L17/README.md', 'L17: equivalencia numérica de dos métodos')], ['Objetivos, restricciones y certificación de óptimos. No se implementan optimizadores de apuestas monetarias.']),
    'simulations': ('🧪', 'Simulación', 'Reproducir experimentos aleatorios con semilla explícita y compararlos con el cálculo exacto.', ['33'],
                    [('../src/chance_lab.py', 'Motor de los laboratorios (biblioteca estándar)'), ('../laboratories/README.md', 'Catálogo de laboratorios')],
                    ['Motor reproducible sin conexiones externas. Toda simulación registra su semilla y se contrasta con un resultado analítico cuando existe.']),
    'behavioral-sciences': ('🧠', 'Ciencias del comportamiento', 'Cómo las personas perciben y deciden frente al azar: psicología, economía conductual, psicometría, diseño responsable e impacto social.', R(66, 70),
                            [('../laboratories/L18/README.md', 'L18: independencia y sesgos')], ['Independencia, sesgos y prevención de daño. Se estudia sin perfilar personas ni diseñar mecanismos persuasivos.']),
    'formal-verification': ('✅', 'Verificación formal', 'Distinguir comprobar de demostrar: razonamiento matemático y verificación asistida.', ['82'],
                            [('../laboratories/L14/README.md', 'L14: identidad de Pascal en dominio finito')], ['Distinguir comprobación finita de demostración. Lean es una herramienta opcional futura.']),
    'quantum-computing': ('⚛️', 'Computación cuántica', 'Fundamentos, algoritmos, optimización y aleatoriedad cuántica, siempre comparados con métodos clásicos.', R(86, 90),
                          [('../laboratories/L13/README.md', 'L13: simulación clásica de un qubit y regla de Born')], ['Simulación clásica; hardware opcional no validado. Un algoritmo cuántico **no** predice resultados genuinamente aleatorios.']),
    'cybersecurity': ('🔐', 'Ciberseguridad', 'Seguridad informática, criptografía, auditoría de aleatoriedad, antifraude y estándares, solo sobre sistemas propios o autorizados.', R(91, 95),
                      [('../SECURITY.md', 'Política de seguridad del programa'), ('../docs/ETICA.md', 'Ética y límites')], ['Controles, RNG, privacidad y auditoría autorizada. No se investiga ni explota ninguna plataforma real.']),
    'artificial-intelligence': ('🤖', 'Inteligencia artificial', 'Aprendizaje automático, evaluación predictiva, agentes, descubrimiento algorítmico y ciencia supervisada, con líneas base y falsación.', R(76, 85),
                                [('../laboratories/L12/README.md', 'L12: búsqueda exhaustiva de coeficientes'), ('../agents/catalog.json', 'Catálogo de agentes')],
                                ['Validación temporal, búsqueda simbólica, agentes y revisión. La IA no sustituye la demostración, la evidencia ni la revisión experta.']),
    'benchmarks': ('⏱️', 'Comparación de algoritmos', 'Medir con honestidad: primero equivalencia, después rendimiento.', ['108'],
                   [('../laboratories/L17/README.md', 'L17: equivalencia numérica de dos métodos'), ('../curriculum/B81/README.md', 'B81: descubrimiento algorítmico')],
                   ['Equivalencia antes de rendimiento; registrar entorno, versiones y repeticiones. No se declaran aceleraciones sin medirlas.']),
    'research': ('🔬', 'Metodología de investigación', 'Protocolo común para cualquier experimento o afirmación del programa.', R(98, 100),
                 [('protocol.md', 'Protocolo de investigación'), ('example-review.json', 'Ejemplo de registro de revisión'), ('../harness/README.md', 'Harness de revisión')],
                 ['Prerregistro, hipótesis falsables, fuentes y revisión independiente.']),
    'applications': ('🧰', 'Aplicaciones', 'Las herramientas del programa: portal estático y laboratorios por línea de comandos.', R(71, 75),
                     [('../portal/README.md', 'Portal educativo'), ('../laboratories/README.md', 'Laboratorios'), ('../notebooks/', 'Notebooks')],
                     ['Portal estático y CLI de 20 experimentos; no son plataformas comerciales ni de apuestas.']),
    'operators': ('🏢', 'Operadores y proveedores', 'Estudio de operadores y proveedores a partir de documentación pública y modelos sintéticos.', R(61, 65),
                  [('catalog.json', 'Catálogo inicial (estado: pendiente de verificación específica)'), ('../laboratories/L10/README.md', 'L10: simulador de operador')],
                  ['No inferir algoritmos propietarios, perfiles personales ni reglas internas. Estudiar únicamente documentación pública, regulación y modelos sintéticos.']),
    'datasets': ('🗃️', 'Datos', 'Conjuntos de datos del programa, con su catálogo de procedencia.', [],
                 [('synthetic_events.csv', 'Eventos artificiales con semilla fija (200 filas)'), ('catalog.json', 'Catálogo con hash, esquema, versión, procedencia y limitaciones'), ('../DATA_LICENSES.md', 'Licencias de datos')],
                 ['Datos artificiales, semilla fija. No históricos, sin PII. El catálogo de jurisdicciones no está verificado en su totalidad. No redistribuir datos externos sin licencia.',
                  'Cada dataset nuevo debe registrar: identificador, descripción, fuente, fecha, licencia, hash, esquema, tamaño, versión, procedencia, limitaciones y condiciones de uso. `python scripts/build_catalogs.py --check` verifica el catálogo.']),
}


def table(ids):
    if not ids:
        return ''
    rows = ['| Bloque | Tema | Clases previstas | Estado |', '|---|---|---:|---|']
    for i in ids:
        b = BLOCKS[i]
        rows.append(f'| [B{i}](../curriculum/B{i}/README.md) | {b["title"]} | {b["lesson_count"]} | temario revisado |')
    return '## 📚 Bloques relacionados\n\n' + '\n'.join(rows) + '\n\nEl estado real de cada clase está en el [estado del programa](../docs/status.md).\n\n'


def build():
    for d, (emoji, title, intro, ids, items, notes) in DIRS.items():
        parts = [f'# {title}\n\n{intro}\n\n', table(ids)]
        if items:
            parts.append('## 🔗 Recursos\n\n' + '\n'.join(f'- [{t}]({p})' for p, t in items) + '\n\n')
        parts.append('## ⚠️ Notas y límites\n\n' + '\n'.join(f'- {n}' for n in notes) +
                     '\n- Todo el material es educativo: datos sintéticos, sin dinero real ni conexión a operadores.\n')
        (ROOT / d / 'README.md').write_text(''.join(parts), encoding='utf-8')


if __name__ == '__main__':
    build()
