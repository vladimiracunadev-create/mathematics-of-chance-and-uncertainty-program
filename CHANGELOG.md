<!-- cabecera:inicio -->
<div align="center">

# 📜 Registro de cambios

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 254 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-254-2e8b57?style=flat-square)](docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[👋 Empieza](docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](README.md#-los-108-bloques) ·
[📋 Currículo](curriculum/README.md) ·
[🧭 Rutas](docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](docs/README.md) ·
[📚 Fuentes](docs/FUENTES.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Registro de cambios](assets/diagramas/paginas/changelog.svg)
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). El proyecto permanece en **0.1.0** durante la construcción inicial: las ampliaciones se registran dentro de esta versión mientras no se autorice un nuevo número.

## Sin publicar (sigue en 0.1.0)

- **Clases desarrolladas: los bloques B01 a B11** (254 clases; 118 cumplen el estándar de 5.000 palabras, 3 SVG y 5 ejercicios, y 136 son versiones breves por ampliar); sin revisión humana independiente.
- **Numeración consecutiva de clases en B16–B108** (2.385 clases): cada bloque pasa a C01…Cn sin saltos, en el mismo orden de secuencia. Los identificadores anteriores se conservan en [`curriculum/alias-clases.json`](curriculum/alias-clases.json) (2.933 correspondencias antiguo → nuevo, incluidas las 906 antiguas fichas de redirección, cuyos archivos ya no existen porque su número lo ocupa otra clase). Total de clases (2.743) y de bloques (108) sin cambios; B01–B15 no se tocan en este cambio. Se actualizan `lessons.json`, `aliases.json` (ahora solo B01–B15), el portal, el catálogo SQLite, el inventario de progreso, las guías de bloque y los diagramas que citan identificadores.
- **Clases desarrolladas: los bloques B01 a B11** (254 clases; 43 cumplen el estándar de 5.000 palabras, 3 SVG y 5 ejercicios, y 211 son versiones breves por ampliar); sin revisión humana independiente.
- **Bloque B02 con sus 21 clases desarrolladas** (41 en total), con 2 SVG, ejercicios resueltos, laboratorio en Python y referencias cada una; sin revisión humana independiente.
- **Bloque B01 con sus 20 clases desarrolladas**: 15 clases nuevas, cada una con 2 SVG, ejercicios resueltos, laboratorio en Python y referencias; sin revisión humana independiente.
- **Estándar de clase**: al menos 5.000 palabras de prosa, 3 SVG y 5 ejercicios. 226 clases ya publicadas son versiones breves pendientes de ampliar.
- **Guía de estudio de los 108 bloques** (`curriculum/Bxx/README.md`): más de 5.000 palabras cada una (983.839 en total; la menor tiene 5.644), 2 SVG originales por bloque, ejemplos con cifras comprobadas, glosario bilingüe y autoevaluación (`AUTOEVALUACION.md`, al menos 10 preguntas con respuesta). Validadas con `scripts/validate_block.py`; sin revisión humana independiente.
- **Navegación entre bloques** (anterior · todos los bloques · README principal · siguiente) e índice de los 108 bloques en el README principal.
- `docs/guia-redaccion-bloque.md`, `scripts/validate_block.py`, `scripts/build_block_readmes.py`, `tests/test_validate_block.py` y un paso nuevo del CI que valida los bloques.

## 0.1.0 — Base inicial

### Añadido
- **Documentación profesional**: cabecera, mapa visual y pie uniformes en todos los documentos (`scripts/build_chrome.py`); `CODE_OF_CONDUCT`, `SUPPORT`, `INSTALL`, `DISCLAIMER`, `GOVERNANCE`, `LICENSING_AUDIT`, `AGENTS`; guías de estudiante y formador, rutas generadas desde los catálogos, glosario, preguntas frecuentes, metodología, ética, fuentes, validación, pruebas, alcance, competencias y programa.
- **Plantillas de GitHub**: formularios de issues (clase, fuente, error), plantilla de pull request, `CODEOWNERS`, Dependabot y flujos de seguridad y enlaces.
- **Verificadores**: `scripts/check_links.py` (enlaces internos y anclas) y pruebas de documentación.
- **Cinco clases piloto desarrolladas** (B01-C01, C03, C05, C07, C09): más de 5.000 palabras válidas cada una, 3–4 SVG originales, 6–7 ejercicios resueltos y código verificado. Revisión independiente pendiente.
- **Validador estricto** `scripts/validate_lesson.py` con pruebas positivas y negativas; guía de redacción de una clase.
- Política de licencias: MIT para código y CC BY-NC-SA 4.0 para contenido educativo original nuevo; preservación de permisos históricos.
- Especialización de patrimonio sobrevenido (B101–B106) y laboratorio complementario `src/wealth_lab.py`, sin asesoría personalizada.
- Bloques B107 (África y Oriente Medio) y B108 (cálculo científico y reproducibilidad numérica).

### Cambiado
- Revisión curricular orgánica: **108 bloques y 2.743 unidades** de temario activo; 1.056 redirecciones históricas; sin cuota uniforme por bloque. Los ejercicios genéricos anteriores quedan archivados, sin soluciones simuladas.
- Identidad: el repositorio se denomina `mathematics-of-chance-and-uncertainty-program`; el nombre anterior es solo referencia histórica.
- Titular del copyright MIT: Vladimir Acuña, coherente con los demás programas del propietario.
- Las pruebas de laboratorio comparan con tolerancia de coma flotante para que el CI sea estable en Linux, macOS y Windows.

### Pendiente (explícito)
- Desarrollar y revisar las 2.738 unidades restantes; revisión humana independiente de las 5 clases piloto.
- Verificar las fuentes (hoy «localizadas»), investigar a fondo las 50 jurisdicciones y la vigencia normativa.
- Integraciones avanzadas: agentes ejecutables, índice vectorial, IA y cuántica experimentales.
- Mediciones reales de recursos; pruebas en Android, ChromeOS, Colab y RStudio; Docker.
- Revisión de accesibilidad del portal.

<!-- pie:inicio -->
---

<div align="center">

**Define · calcula · simula · verifica · interpreta · duda**

**[Inicio](README.md)** · **[Currículo](curriculum/README.md)** · **[Rutas](docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](docs/GLOSARIO.md)** · **[Fuentes](docs/FUENTES.md)** · **[Estado](docs/status.md)** ·
**[Cambios](CHANGELOG.md)** · **[Contribuir](CONTRIBUTING.md)** · **[Seguridad](SECURITY.md)** ·
**[Ayuda](SUPPORT.md)** · **[Licencias](LICENSING_AUDIT.md)**

<br>

Programa de estudio e investigación. No es un servicio de apuestas, de asesoría financiera ni de predicción de sorteos.

**¿Te resulta útil? ⭐ Dale una estrella al repositorio.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program?style=social)](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program?style=social)](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 📐 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
