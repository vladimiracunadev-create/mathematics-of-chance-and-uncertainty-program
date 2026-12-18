<!-- cabecera:inicio -->
<div align="center">

# ✍️ Guía de redacción de una clase

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 5 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-5-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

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
![Mapa de la página: Guía de redacción de una clase](../assets/diagramas/paginas/docs_guia_redaccion_clase.svg)
<!-- figura:fin -->

Archivo canónico: `curriculum/Bxx/Bxx-Cyy.md` (se reemplaza la ficha, conservando el título `# ID | Título`).

Requisitos que verifica `python scripts/validate_lesson.py <archivo> --run-code`:

1. Al menos 5.000 palabras válidas de prosa pedagógica original en español (no cuentan código, fórmulas `$..$`, tablas, líneas que empiezan por `#`, `|`, `>`, ni la sección `## Referencias`). Sin relleno ni oraciones repetidas (duplicación < 5 %).
2. Al menos 3 SVG originales y distintos en `assets/diagrams/<ID>/01-…svg`, enlazados con `![descripción](../../assets/diagrams/<ID>/01-x.svg)` y cada uno explicado en el texto. Cada SVG: `viewBox`, `<title>`, `<desc>`, texto en español, sin script, foreignObject, eventos ni enlaces externos, legible en tema claro y oscuro (fondo propio explícito).
3. Al menos 5 ejercicios con encabezado `### Ejercicio N`, cada uno con `**Enunciado**`, `**Solución**` paso a paso, `**Verificación**` e interpretación.
4. Sección `## Referencias` con al menos 3 viñetas `- `, solo obras cuya existencia el autor conozca con certeza; sin DOI, páginas ni URLs inventados; indicar «consulta en línea no verificada» cuando no se haya abierto la fuente.
5. Aviso: `Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.`
6. Línea `Estado: desarrollada; revisión independiente pendiente.` (nunca «completa»: la aprobación es humana).
7. Código Python comentado, ejecutable desde cero con la biblioteca estándar.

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
