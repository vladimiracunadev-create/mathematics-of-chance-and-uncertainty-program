<!-- cabecera:inicio -->
<div align="center">

# 🛠️ Guía de desarrollo

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1151 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1151-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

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
![Mapa de la página: Guía de desarrollo](../assets/diagramas/paginas/docs_guia_de_desarrollo.svg)
<!-- figura:fin -->

Para quien modifica el código, los catálogos o la documentación. Complementa [CONTRIBUTING.md](../CONTRIBUTING.md) y [AGENTS.md](../AGENTS.md).

## 🧱 Mapa del repositorio

| Carpeta o archivo | Contenido |
|---|---|
| `src/` | Motor de laboratorios `chance_lab.py` y `wealth_lab.py` (biblioteca estándar) |
| `scripts/` | Auditoría, validador, constructores de documentos y catálogos, verificador de enlaces |
| `tests/` | Pruebas `unittest` |
| `curriculum/` | Catálogos (`blocks`, `lessons`, `aliases`, `review`, `summary`), una carpeta por bloque, plantilla y microclases |
| `laboratories/`, `notebooks/` | L01–L20 con resultados esperados, y 20 notebooks autónomos |
| `knowledge-base/` | `catalog.sqlite` y su documentación |
| `portal/` | Sitio estático |
| `harness/`, `agents/`, `subagents/`, `skills/` | Puerta de revisión y especificaciones de roles |
| `assets/diagrams/`, `assets/diagramas/` | SVG de las clases, y de portada y páginas |
| `docs/`, raíz | Documentación |

## 🔁 Flujo de trabajo

```mermaid
flowchart LR
    A["Rama de trabajo"] --> B["Cambio pequeño"]
    B --> C["Pruebas"]
    C --> D["build_docs / build_catalogs /<br/>build_chrome"]
    D --> E["check_links"]
    E --> F["Pull request"]
    F --> G["Revisión"]
```

## 🛠️ Comandos

| Tarea | Comando |
|---|---|
| Todas las pruebas | `python3 -m unittest discover -s tests -v` |
| Auditar el currículo | `python3 scripts/audit_curriculum.py --strict` |
| Validar una clase | `python3 scripts/validate_lesson.py <archivo> --run-code` |
| Regenerar rutas, fuentes y tamaños | `python3 scripts/build_docs.py` |
| Regenerar catálogos derivados | `python3 scripts/build_catalogs.py` |
| Regenerar README de carpetas | `python3 scripts/build_dir_readmes.py` |
| Aplicar cabeceras y pies | `python3 scripts/build_chrome.py` |
| Comprobar enlaces internos | `python3 scripts/check_links.py` |

Orden recomendado tras tocar documentos: `build_docs` → `build_catalogs` → `build_dir_readmes` → `build_chrome` → `check_links` → pruebas. Las páginas generadas **no se editan a mano**: se modifica el script o el catálogo.

## 📏 Convenciones

- Python 3.10+, solo biblioteca estándar en el núcleo; semillas explícitas.
- Identificadores estables (`B01-C03`); lo antiguo se redirige en `aliases.json`.
- Una versión: `VERSION`, `package.json`, `pyproject.toml` y `CITATION.cff` deben coincidir (hay una prueba).
- SVG: `viewBox`, `<title>`, `<desc>`, sin scripts, sin eventos, sin enlaces externos.
- Mensajes de commit convencionales (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).

## ➕ Añadir un laboratorio

1. Implementa la función en `src/chance_lab.py` con entradas validadas y semilla.
2. Añade `laboratories/Lxx/README.md` y `expected.json`.
3. Añade la prueba correspondiente y, si procede, el notebook.
4. Sin dinero real, sin red, sin credenciales.

## 🧪 Rendimiento y recursos

No se han medido de forma sistemática. Antes de afirmar rendimiento, medir y registrar entorno, versiones y repeticiones (véase [benchmarks](../benchmarks/README.md)).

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
