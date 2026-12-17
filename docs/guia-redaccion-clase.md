# Guía de redacción de una clase desarrollada

Archivo canónico: `curriculum/Bxx/Bxx-Cyy.md` (se reemplaza la ficha, conservando el título `# ID | Título`).

Requisitos que verifica `python scripts/validate_lesson.py <archivo> --run-code`:

1. Al menos 5.000 palabras válidas de prosa pedagógica original en español (no cuentan código, fórmulas `$..$`, tablas, líneas que empiezan por `#`, `|`, `>`, ni la sección `## Referencias`). Sin relleno ni oraciones repetidas (duplicación < 5 %).
2. Al menos 3 SVG originales y distintos en `assets/diagrams/<ID>/01-…svg`, enlazados con `![descripción](../../assets/diagrams/<ID>/01-x.svg)` y cada uno explicado en el texto. Cada SVG: `viewBox`, `<title>`, `<desc>`, texto en español, sin script, foreignObject, eventos ni enlaces externos, legible en tema claro y oscuro (fondo propio explícito).
3. Al menos 5 ejercicios con encabezado `### Ejercicio N`, cada uno con `**Enunciado**`, `**Solución**` paso a paso, `**Verificación**` e interpretación.
4. Sección `## Referencias` con al menos 3 viñetas `- `, solo obras cuya existencia el autor conozca con certeza; sin DOI, páginas ni URLs inventados; indicar «consulta en línea no verificada» cuando no se haya abierto la fuente.
5. Aviso: `Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.`
6. Línea `Estado: desarrollada; revisión independiente pendiente.` (nunca «completa»: la aprobación es humana).
7. Código Python comentado, ejecutable desde cero con la biblioteca estándar.
