# Guía de redacción de un bloque

Cada bloque `curriculum/Bxx/README.md` es una **guía de estudio completa del tema**, no un índice. Debe explicar con sencillez y fluidez todo el contenido del bloque, de modo que quien lo lea entienda qué se estudia, por qué, cómo se conecta y cómo se aprende, aunque las clases individuales aún no estén escritas. Se valida con `python scripts/validate_block.py Bxx`.

## Requisitos duros

1. **≥ 5.000 palabras válidas** de prosa pedagógica original en español (no cuentan encabezados, tablas, citas `>`, código, fórmulas `$…$` ni la sección Referencias). Sin relleno ni oraciones repetidas (duplicación < 5 %).
2. **Primera línea** `# Bxx — Título` y a continuación la línea `<!-- bloque:redactado -->`.
3. **Secciones obligatorias**, con estos encabezados `##` exactos y en este orden:
   `De qué trata` · `Por qué está en ese lugar de la ruta` · `Antes de empezar` · `Mapa del bloque` · `Las clases` · `Clase por clase` · `Conceptos clave paso a paso` · `Ejemplos guiados` · `Errores frecuentes y malentendidos` · `Glosario bilingüe` · `Al terminar podrás` · `El hilo entre las clases` · `Debates abiertos y límites` · `Cómo estudiar el bloque` · `Para dar el bloque por cerrado` · `Referencias`.
4. **`Las clases`** contiene solo las marcas `<!-- clases:inicio -->` y `<!-- clases:fin -->` (una tabla generada la rellena; no la escribas).
5. **`Clase por clase`**: un `###` por cada clase del bloque, con el encabezado exacto `### Bxx-Cyy — Título`, y debajo ≥ 100 palabras que expliquen en lenguaje simple qué pregunta responde la clase, la idea central, un ejemplo concreto breve, qué suele costar y con qué clases conecta. Describe lo que se **estudia**; no afirmes que la clase ya está escrita (solo lo están las que muestra la tabla como «desarrollada»).
6. **Diagramas**: un diagrama `mermaid` en `Mapa del bloque` y **dos SVG originales y distintos** en `assets/diagrams/Bxx/` (`01-…svg`, `02-…svg`) enlazados con `![descripción](../../assets/diagrams/Bxx/01-….svg)` y explicados en el texto. Cada SVG: `viewBox`, `<title>`, `<desc>`, fondo propio, texto en español, sin scripts, `foreignObject`, eventos ni enlaces externos.
7. **`Ejemplos guiados`**: al menos tres ejemplos resueltos paso a paso con números reales y comprobados (verifícalos con código). En bloques no numéricos, casos o ejercicios de análisis resueltos.
8. **`Referencias`**: al menos 3 viñetas con obras reales que conozcas con certeza; sin DOI, páginas ni URLs inventados; añade «consulta en línea no verificada».
9. Línea final de licencia: `Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.`
10. **`AUTOEVALUACION.md`** del bloque: encabezado `# Autoevaluación — Bxx`, y al menos 10 preguntas `### Pregunta N` con `**Respuesta**` explicada (y, si es numérica, su verificación).

## Estilo

Simple, claro, fluido y cercano: frases cortas, un concepto por párrafo, analogías con sus límites, definición intuitiva antes de la formal. Explica cada símbolo y término la primera vez. Evita la jerga innecesaria y las listas vacías. Progresión: intuición → definición → ejemplo → error típico → conexión.

## Honestidad (no negociable)

- No inventes hechos, fechas, cifras, leyes, nombres, biografías, ganancias ni resultados. En historia, derecho, regulación, finanzas y conducta explica **conceptos, preguntas y métodos de análisis**; cuando un dato concreto no sea universalmente conocido y seguro, di que debe verificarse con fuente primaria.
- Ninguna tasa, norma o cobertura se presume universal: depende de jurisdicción, fecha y texto vigente.
- Nada de recomendaciones de apuesta, asesoría financiera, tributaria o jurídica personalizada, ni instrucciones para evadir controles. Datos y casos ficticios.
- La IA y la computación cuántica no predicen sorteos genuinamente aleatorios.
- Marca el estado real: temario revisado; solo B01-C01, C03, C05, C07 y C09 están desarrolladas.
