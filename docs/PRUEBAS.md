<!-- cabecera:inicio -->
<div align="center">

# 🧫 Pruebas

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1271 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1271-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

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
![Mapa de la página: Pruebas](../assets/diagramas/paginas/docs_pruebas.svg)
<!-- figura:fin -->

```bash
python3 -m unittest discover -s tests -v
```

| Archivo | Cubre |
|---|---|
| `tests/test_core.py` | Combinatoria, distribuciones, Brier, laboratorios L01–L20 contra sus resultados de referencia (con tolerancia de coma flotante), notebooks, catálogo, SQLite |
| `tests/test_curriculum_audit.py` | Conteo de palabras y inventario |
| `tests/test_curriculum_revision.py` | Alias, archivo histórico, identificadores |
| `tests/test_wealth.py` | Laboratorio patrimonial |
| `tests/test_validate_lesson.py` | Validador de clases: casos positivos y negativos |
| `tests/test_docs.py` | Documentación: archivos requeridos, enlaces internos, cabeceras al día, plantillas |

## CI

El flujo [`ci.yml`](../.github/workflows/ci.yml) ejecuta las pruebas en Linux, macOS y Windows (Python 3.11), la auditoría estricta y el validador de las clases desarrolladas. Otros flujos: seguridad (secretos), enlaces y Pages manual.

## Qué no se ha probado

Rendimiento y consumo de recursos medidos; accesibilidad del portal con lector de pantalla; ejecución en Android, ChromeOS, Colab y RStudio; Docker. Se registran como **no ejecutadas** hasta medirlas; el programa no inventa resultados de plataformas no probadas.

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
