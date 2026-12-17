# Mathematics of Chance and Uncertainty Program

**Programa de Aprendizaje e Investigación en Matemática del Azar, la Incertidumbre y la Computación Inteligente** · v0.1.0 · MIT (código) · CC BY-NC-SA 4.0 (nuevo contenido educativo original)

Programa de aprendizaje e investigación científica, desde los fundamentos hasta la investigación avanzada. Loterías, hípica, deportes, casinos y sistemas digitales como objetos de estudio; estadística, optimización, IA, computación cuántica, regulación y protección del consumidor. No permite apostar, no predice sorteos genuinamente aleatorios y no contiene conexiones a operadores.

La identidad del programa, la migración nominal y los documentos históricos están descritos en [Identidad del programa](docs/IDENTIDAD-DEL-PROGRAMA.md). El [mapa curricular vigente](curriculum/README.md) es la referencia académica actual. Los laboratorios, el portal y la infraestructura son recursos pedagógicos, no un sistema de apuestas.

## Inicio rápido

Requisitos: Python 3.10+; sin dependencias. Desde la raíz:

```sh
uv run python -m unittest discover -s tests -v
uv run python src/chance_lab.py 6
python -m http.server 8000 --directory portal
```

Sin uv: usar `python` directamente. Abrir http://localhost:8000 o `portal/index.html`. Node/pnpm opcionales: `pnpm run check`. Docker opcional: `docker compose up --build` y `docker compose down`. No ejecutar todos los perfiles simultáneamente.

## Navegación

- [Mapa curricular](curriculum/README.md): 108 bloques y 2.743 unidades activas de temario; conteos derivados del catálogo.
- [Microclases desarrolladas](curriculum/developed/README.md): 20 con ejemplos y autoevaluación resuelta.
- [Laboratorios](laboratories/README.md): 20 experimentos de referencia; [notebooks](notebooks/) autónomos.
- [Investigadores](researchers/README.md), [casos](historical-cases/), [métodos](mathematical-methods/README.md), [industrias](industries/), [operadores](operators/README.md).
- [Jurisdicciones](countries/README.md), [normas](regulations/README.md), [fuentes](references/README.md).
- [Base de conocimiento](knowledge-base/README.md), [agentes](agents/), [subagentes](subagents/), [skills](skills/), [harness](harness/README.md).
- [Arquitectura](docs/architecture.md), [pedagogía](docs/pedagogy.md), [estado y limitaciones](docs/status.md), [roadmap](ROADMAP.md).

Estado real: 5 de 2.743 clases desarrolladas (B01-C01, C03, C05, C07, C09), pendientes de revisión independiente; ver [estado](docs/status.md). El currículo completo es un objetivo, no una afirmación de que las clases están desarrolladas. Cada ficha identifica su estado. El ZIP no contiene el prompt maestro externo.

## Publicación

Probar localmente; crear rama e inspeccionar `git status`, no sobrescribir un repositorio existente. El workflow Pages es manual y requiere habilitar GitHub Actions como fuente de Pages. Publicar únicamente tras aprobación humana. Código original MIT; contenido educativo nuevo original CC BY-NC-SA 4.0; terceros según su licencia. Los permisos anteriores se conservan.


## Estándar académico ampliado

[![Código MIT](https://img.shields.io/badge/código-MIT-3fb950)](LICENSE) [![Contenido CC BY-NC-SA 4.0](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff)](LICENSE-CONTENT.md)

Cada clase completa: mínimo 5.000 palabras, 3 SVG originales, 3 fuentes verificadas salvo excepción revisada, 5 ejercicios resueltos y revisión independiente. Véanse [pedagogía](docs/pedagogy.md), [licencias](docs/LICENCIAS.md) y [estado](docs/status.md). Auditoría preliminar: `python scripts/audit_curriculum.py`.

## Especialización: patrimonio sobrevenido

[B101–B106](curriculum/README.md): gestión inmediata, impuestos, banca, inversiones, activos digitales y seguridad integral. [Guía de integración](docs/patrimonio-sobrevenido.md). 231 unidades activas de temario en la especialización. Laboratorio complementario independiente: `python src/wealth_lab.py`.

## Revisión curricular

[Informe por bloque](docs/revision-curricular.md). No se exige una cuota uniforme de clases. Los identificadores históricos se preservan o redirigen. Los conteos del catálogo se recalculan y las fichas no se presentan como enseñanza completa.
