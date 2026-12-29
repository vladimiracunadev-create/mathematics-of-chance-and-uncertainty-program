<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B99

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1580 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1580-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B98 Ética y metodología](../B98/README.md) · [↩ Volver a la guía del bloque B99](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B100 Proyecto integrador →](../B100/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B99](../../assets/diagramas/paginas/curriculum_b99_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Los casos son ficticios y las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

¿Qué dos números sirven para evaluar una búsqueda bibliográfica y cómo se calculan?

**Respuesta**: la precisión y la exhaustividad. La precisión es relevantes obtenidos entre resultados totales. La exhaustividad es relevantes obtenidos entre relevantes que existen. Una búsqueda muy amplia sube la segunda y baja la primera.

### Pregunta 2

Una consulta devuelve 120 resultados, 18 relevantes, y se sabe que existen 30 relevantes. Calcula precisión, exhaustividad y F1.

**Respuesta**: la precisión es 18/120 = 0,15. La exhaustividad es 18/30 = 0,6. El F1 es 2·0,15·0,6/(0,15+0,6) = 0,24. Verificación: `round(2*0.15*0.6/0.75, 4)` devuelve `0.24`.

### Pregunta 3

Una segunda consulta devuelve 40 resultados con 15 relevantes. ¿Qué mejora y qué empeora respecto a la anterior?

**Respuesta**: la precisión sube de 0,15 a 0,375 y la exhaustividad baja de 0,6 a 0,5. El F1 pasa de 0,24 a 0,4286. Se limpia el ruido, pero se pierden tres documentos relevantes. Cuál conviene depende del objetivo.

### Pregunta 4

¿Qué es un DOI y qué no garantiza?

**Respuesta**: es un identificador estable de un objeto digital, con un prefijo que empieza por 10. y un sufijo, separados por una barra. Identifica, pero no garantiza calidad, ni que el enlace funcione hoy, ni que el contenido no haya sido corregido o retractado.

### Pregunta 5

Siete registros contienen estas formas de un mismo DOI y otros: tres variantes de 10.9999/ejemplo.a1, dos de 10.9999/ejemplo.b2, y los códigos c3 y d4. ¿Cuántas obras distintas hay y cuánto se inflaría el recuento sin normalizar?

**Respuesta**: hay cuatro obras. Sin normalizar se contarían siete, tres de más, es decir 3/4 = 75 % de exceso. Verificación: el conjunto de códigos normalizados tiene 4 elementos.

### Pregunta 6

¿Por qué hay que anotar la versión y la fecha de consulta de una fuente?

**Respuesta**: porque una obra puede existir como borrador, versión publicada y corrección, y algunos sitios sobrescriben el archivo. La versión dice qué texto se leyó y la fecha permite saber si cambió después. Un enlace sin fecha no demuestra lo que decía.

### Pregunta 7

Una norma ficticia tiene versiones del 1/3/2019, 15/7/2021 y 10/1/2023. ¿Cuál corresponde a un hecho del 20/5/2022 y cuántos días pasaron desde esa versión?

**Respuesta**: corresponde la de 15/7/2021, la más reciente anterior al hecho. Pasaron 309 días. Se elige por la fecha del hecho, no por la de hoy, y se verifica además la fecha de entrada en vigor. Es un método de registro, no asesoría jurídica.

### Pregunta 8

¿En qué se diferencian una fuente primaria, una secundaria y la literatura gris?

**Respuesta**: la primaria es el documento original con el dato o el texto. La secundaria lo comenta o resume. La literatura gris son documentos fuera de los canales editoriales habituales, como informes institucionales. Se evalúa cada una por autoría, fecha, método, finalidad e intereses.

### Pregunta 9

Dos avisos comparten 9 palabras y tienen 12 palabras distintas en total. ¿Cuál es su similitud de Jaccard y qué decides con un umbral de 0,7 y con uno de 0,8?

**Respuesta**: la similitud es 9/12 = 0,75. Con umbral 0,7 se agrupan como el mismo aviso. Con 0,8 quedan separados. Por eso el umbral se prueba con casos reales. Verificación: `9/12` da `0.75`.

### Pregunta 10

De una muestra de 50 enlaces fallan 4. ¿Qué proporción es y por qué conviene dar un intervalo?

**Respuesta**: la proporción es 4/50 = 0,08, es decir 8 %. Con el intervalo de Wilson al 95 % va de 0,0315 a 0,1884. La muestra es pequeña, así que el valor real del conjunto podría estar entre el 3 % y el 19 %. Dar solo el 8 % sugiere una exactitud que no existe.

### Pregunta 11

Dos informes dan 120 y 135 para el mismo indicador. ¿Qué compruebas antes de hablar de contradicción?

**Respuesta**: se comprueba que se refieran al mismo objeto, a la misma fecha, a la misma versión y a la misma definición. Si uno usa datos de 2022 y otro de 2023, o uno es borrador, no hay contradicción sino desfase. Solo si todo coincide el desacuerdo es real y se registra como abierto.

### Pregunta 12

Una fila de la matriz se verificó el 15/1/2026, hoy es el 20/12/2026 y el plazo de revisión es de 180 días. ¿Qué haces?

**Respuesta**: han pasado 339 días, más que 180, así que la fila se marca «por revisar». No se borra ni se declara falsa: un estado antiguo es un estado no verificado hace tiempo. Verificación: `(date(2026,12,20)-date(2026,1,15)).days` da 339.

### Pregunta 13

¿Por qué la revisión humana es el paso que no se automatiza y qué debe quedar registrado?

**Respuesta**: porque decidir si una afirmación sigue siendo cierta exige juicio, y un programa que reescribe la matriz puede propagar un error en minutos. Debe quedar la persona que revisó, la fecha, la decisión y el motivo. Es el principio de vigilancia trazable, no actualización automática sin pruebas.

### Pregunta 14

¿Cómo se debe corregir en público una nota que citó una versión antigua de una norma?

**Respuesta**: no se borra en silencio. Se añade un aviso con fecha, se explica el error, se enlaza la versión correcta y se anota en el registro de correcciones. Corregir de forma visible refuerza la confianza; el cambio silencioso la destruye.

### Pregunta 15

¿Puede un observatorio de literatura sobre juegos de azar predecir sorteos genuinamente aleatorios con inteligencia artificial?

**Respuesta**: no. Ni la inteligencia artificial ni la computación cuántica predicen sorteos genuinamente aleatorios. El observatorio ordena y verifica lo ya publicado, y no ofrece recomendaciones de apuesta ni asesoría jurídica o financiera.

<!-- pie:inicio -->
---

<div align="center">

**[← B98 Ética y metodología](../B98/README.md) · [↩ Volver a la guía del bloque B99](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B100 Proyecto integrador →](../B100/README.md)**

**Define · calcula · simula · verifica · interpreta · duda**

**[Inicio](../../README.md)** · **[Currículo](../../curriculum/README.md)** · **[Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](../../docs/GLOSARIO.md)** · **[Fuentes](../../docs/FUENTES.md)** · **[Estado](../../docs/status.md)** ·
**[Cambios](../../CHANGELOG.md)** · **[Contribuir](../../CONTRIBUTING.md)** · **[Seguridad](../../SECURITY.md)** ·
**[Ayuda](../../SUPPORT.md)** · **[Licencias](../../LICENSING_AUDIT.md)**

<br>

Programa de estudio e investigación. No es un servicio de apuestas, de asesoría financiera ni de predicción de sorteos.

**¿Te resulta útil? ⭐ Dale una estrella al repositorio.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program?style=social)](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program?style=social)](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 📐 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
