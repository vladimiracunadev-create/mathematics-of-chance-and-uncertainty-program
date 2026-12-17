# Arquitectura

Portal estático (HTML/CSS/JS y datos locales) -> catálogos curriculares -> SQLite/JSON con fuentes -> motor Python estándar -> notebooks autónomos -> pruebas y harness de revisión.

Capas futuras: adaptadores DuckDB, vectorización local, agentes LLM con permisos mínimos, IA y cuántica experimental; ninguna se considera implementada.

Perfiles: ligero Windows/macOS/Linux/Chromebook; Android mediante navegador; Colab ejecuta notebooks sin archivos externos; RStudio opcional; Docker solo portal, no requiere nube.

CI multiplataforma configurada, ejecución remota no realizada. GitHub Pages manual; no publicar por defecto.

Controles: no PII, sin credenciales, sin transacciones, no optimización de apuestas reales; pruebas de límites, revisión independiente y licencias.

## Ampliación de patrimonio

B101–B106 se incorporan mediante los catálogos y la tabla `lesson`; las referencias nuevas se añaden a `source`. `src/wealth_lab.py` es independiente del motor L01–L20. No se almacenan datos personales ni credenciales, ni se conectan bancos, exchanges o asesores. Los índices del portal incluyen la especialización.

## Revisión curricular

`blocks.json`, `lessons.json`, `aliases.json`, `review.json` y `summary.json` son los catálogos vigentes; `lesson_alias` resuelve IDs históricos y `curriculum_block` conserva prerrequisitos y tamaños. El portal busca también por `legacy_ids`. Los conteos son derivados.

## Alcance institucional

Esta arquitectura presta apoyo al programa académico de aprendizaje e investigación; no constituye el propósito principal ni un producto de apuestas. La identidad vigente y el proceso de transición se documentan en [Identidad del programa](IDENTIDAD-DEL-PROGRAMA.md).
