<!-- cabecera:inicio -->
<div align="center">

# 🏗️ Arquitectura

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2305 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2305-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[👋 Empieza](../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../README.md#-los-108-bloques) ·
[📋 Currículo](../curriculum/README.md) ·
[🧭 Rutas](../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../docs/README.md) ·
[📚 Fuentes](../docs/FUENTES.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura](../assets/diagramas/paginas/docs_architecture.svg)
<!-- figura:fin -->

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

<!-- pie:inicio -->
---

<div align="center">

**Define · calcula · simula · verifica · interpreta · duda**

**[Inicio](../README.md)** · **[Currículo](../curriculum/README.md)** · **[Rutas](../docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](../docs/GLOSARIO.md)** · **[Fuentes](../docs/FUENTES.md)** · **[Estado](../docs/status.md)** ·
**[Cambios](../CHANGELOG.md)** · **[Contribuir](../CONTRIBUTING.md)** · **[Seguridad](../SECURITY.md)** ·
**[Ayuda](../SUPPORT.md)** · **[Licencias](../LICENSING_AUDIT.md)**

<br>

Programa de estudio e investigación. No es un servicio de apuestas, de asesoría financiera ni de predicción de sorteos.

**¿Te resulta útil? ⭐ Dale una estrella al repositorio.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program?style=social)](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program?style=social)](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 📐 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
