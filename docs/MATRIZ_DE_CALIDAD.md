<!-- cabecera:inicio -->
<div align="center">

# 🧮 Matriz de calidad

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 138 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-138-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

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
![Mapa de la página: Matriz de calidad](../assets/diagramas/paginas/docs_matriz_de_calidad.svg)
<!-- figura:fin -->

Estado de los controles de publicación al **18 de diciembre de 2026**. Estados: **PASS**, **FAIL**, **NOT RUN** y **Pendiente de revisión humana**. Nada se marca aprobado sin haberse ejecutado.

| # | Control | Estado | Evidencia o motivo |
|---:|---|---|---|
| 1 | Pruebas automatizadas | **PASS** | `python3 -m unittest discover -s tests`; CI en Linux, macOS y Windows |
| 2 | Notebooks | **PASS** (parcial) | Sus celdas se ejecutan en la prueba; **NOT RUN** en Colab ni Jupyter reales |
| 3 | Integridad de SQLite | **PASS** | `pragma integrity_check` en las pruebas |
| 4 | Catálogos | **PASS** | Conteos e identificadores coherentes con `summary.json` |
| 5 | Enlaces internos | **PASS** | `scripts/check_links.py`; **NOT RUN** para enlaces externos |
| 6 | Consistencia de identificadores y alias | **PASS** | `tests/test_curriculum_revision.py` |
| 7 | SVG (XML, seguridad, `title`/`desc`) | **PASS** | Prueba sobre todos los SVG de `assets/`; **NOT RUN** en móvil, tema oscuro e impresión |
| 8 | Seguridad | **PASS** (automática) / Pendiente de revisión humana | gitleaks y comprobación de SVG en CI; sin auditoría externa |
| 9 | Dependencias | **PASS** | Sin dependencias obligatorias; Dependabot en acciones |
| 10 | Ausencia de secretos | **PASS** | gitleaks en CI |
| 11 | Licencias | Pendiente de revisión humana | [Auditoría técnica](../LICENSING_AUDIT.md), no dictamen jurídico |
| 12 | Consistencia de `VERSION` | **PASS** | Prueba entre `VERSION`, `package.json`, `pyproject.toml` y `CITATION.cff` |
| 13 | Fuentes | **NOT RUN** | Las 33 referencias están «localizadas», no verificadas |
| 14 | Resultados matemáticos | **PASS** (laboratorios y código de clases) / Pendiente de revisión humana | Salidas de referencia y ejecución del código; sin revisión experta |
| 15 | Accesibilidad | **NOT RUN** | Véase [accesibilidad](ACCESIBILIDAD.md) |
| 16 | Estado real del currículo | **PASS** | Solo se declara «desarrollada» lo que pasa el validador; ninguna «completa» |
| 17 | Revisión del diff de Git | **PASS** | Revisado antes de cada commit |
| 18 | Documentos al día | **PASS** | `build_chrome.py --check`, `build_catalogs.py --check`, `build_docs.py` en CI |
| 19 | Rendimiento y recursos | **NOT RUN** | No medidos |
| 20 | Plataformas (Android, ChromeOS, Colab, RStudio, Docker) | **NOT RUN** | No probadas |
| 21 | GitHub Pages | **NOT RUN** | Flujo manual, no ejecutado |

```mermaid
pie showData
    title Controles por estado
    "PASS" : 11
    "PASS parcial o pendiente de revisión humana" : 5
    "NOT RUN" : 5
```

## 🎓 Matriz por clase

| Criterio | Cómo se comprueba | Quién |
|---|---|---|
| ≥ 5.000 caracteres de prosa | `validate_lesson.py` | Automático |
| ≥ 2 SVG originales y seguros | `validate_lesson.py` | Automático |
| ≥ 3 ejercicios resueltos | `validate_lesson.py` | Automático |
| ≥ 3 referencias | `validate_lesson.py` | Automático |
| Código ejecutable | `validate_lesson.py --run-code` | Automático |
| Exactitud matemática | Revisión experta | **Persona** |
| Fuentes reales y que respalden lo afirmado | Abrir y leer | **Persona** |
| Pedagogía y claridad | Revisión independiente | **Persona** |

Hoy, las 5 clases desarrolladas cumplen los criterios automáticos; **ninguna** tiene aún los humanos.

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
