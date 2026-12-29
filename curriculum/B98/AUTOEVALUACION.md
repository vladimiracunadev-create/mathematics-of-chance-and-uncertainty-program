<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B98

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1603 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1603-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B97 Contramedidas y política pública](../B97/README.md) · [↩ Volver a la guía del bloque B98](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B99 Observatorio científico →](../B99/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B98](../../assets/diagramas/paginas/curriculum_b98_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Los datos son sintéticos y las verificaciones numéricas se comprobaron con Python. Las preguntas sobre normas dependen de la jurisdicción y de la fecha: sirven para practicar conceptos, no como asesoría legal.

### Pregunta 1

Una encuesta escolar exige responder para poder salir al recreo y todo el alumnado firma. ¿Hay consentimiento válido?

**Respuesta**: no. El consentimiento válido es informado, libre y específico. Aquí no es libre, porque negarse tiene un castigo, y firmar no basta. La solución es hacer la participación voluntaria y explicar para qué se usarán las respuestas.

### Pregunta 2

Un equipo quiere medir el tiempo que tardan las personas en resolver un problema de lógica. Propone guardar nombre, correo, fecha de nacimiento exacta, tiempo y respuesta. ¿Qué datos sobran?

**Respuesta**: sobran nombre, correo y fecha de nacimiento exacta. La pregunta solo necesita el tiempo y la respuesta, quizá una identificación por código. Es el principio de minimización: lo que no se recoge no puede filtrarse.

### Pregunta 3

¿En qué se diferencian cita, licencia y atribución?

**Respuesta**: la cita reconoce académicamente de dónde viene una idea o un dato. La licencia es el permiso con condiciones que concede quien creó la obra. La atribución es el cumplimiento de la condición de una licencia que pide mencionar a la autoría. Un mismo gesto puede cumplir una, dos o las tres, y se debe leer qué pide cada obra.

### Pregunta 4

Una persona consiguió la financiación de un estudio pero no participó en el análisis ni en la redacción. ¿Debe figurar como autora?

**Respuesta**: por lo general no, si solo aportó la financiación. La autoría exige una contribución intelectual sustancial y asumir responsabilidad por el texto. Se reconoce mejor en los agradecimientos. Los criterios concretos varían según la disciplina y la revista, y deben consultarse.

### Pregunta 5

¿Por qué declarar un conflicto de interés no equivale a confesar una falta?

**Respuesta**: porque el conflicto existe aunque nadie haya actuado mal; es una situación en la que un interés podría influir en el juicio. Declararlo permite que el lector valore el trabajo con información completa. El problema es el conflicto oculto, no el declarado.

### Pregunta 6

¿Qué diferencia hay entre azar y sesgo? ¿Cuál se corrige con más datos?

**Respuesta**: el azar es un error que cambia de signo y tiende a compensarse con más datos. El sesgo empuja siempre en la misma dirección y más datos no lo corrigen, solo lo hacen parecer más sólido. Por eso se intenta evitar el sesgo en el diseño, antes de recoger datos.

### Pregunta 7

¿Es «las cosas pasan por algo» una hipótesis falsable? Compárala con «esta moneda está equilibrada».

**Respuesta**: la primera no es falsable, porque cualquier resultado se interpreta a su favor y no existe una observación que la contradiga. La segunda sí: si en mil lanzamientos salen novecientas caras, los datos son muy difíciles de conciliar con una moneda equilibrada, y la hipótesis queda seriamente en duda.

### Pregunta 8

Un equipo prueba veinte comparaciones independientes con un umbral del 0,05 sobre un efecto que en realidad no existe. ¿Cuál es la probabilidad de obtener al menos un resultado significativo? ¿Qué umbral por comparación propone la corrección de Bonferroni?

**Respuesta**: la probabilidad de que ninguna sea significativa es 0,95 elevado a 20, que vale 0,3585. Por tanto, la de al menos una es 1 menos 0,3585, es decir, 0,6415. La corrección de Bonferroni divide el umbral entre el número de pruebas: 0,05 entre 20 es 0,0025. Verificación: `1 - 0.95**20` da 0.6415 y `0.05/20` da 0.0025.

### Pregunta 9

En un campo donde una de cada diez hipótesis es verdadera, con potencia del 80 % y umbral del 5 %, ¿qué proporción de resultados significativos corresponde a efectos reales?

**Respuesta**: de 1.000 hipótesis, 100 son verdaderas y 900 falsas. Detectamos 80 de las verdaderas y damos 45 falsos positivos entre las falsas. Hay 125 significativos y 80 reales, es decir, 0,64. Verificación: `0.1*0.8/(0.1*0.8+0.9*0.05)` da 0.64.

### Pregunta 10

En una simulación de 2.000 estudios con efecto real 0,2, solo 260 resultan significativos y su promedio es 0,611, mientras que el promedio de todos es 0,205. ¿Qué enseña esto sobre el sesgo de publicación?

**Respuesta**: enseña que, aunque cada estudio sea honesto, el filtro de publicar solo lo significativo hace que lo visible sobrestime el efecto: 0,611 frente a 0,2, casi tres veces más. Con un efecto pequeño y muestras pequeñas, solo resultan significativos los estudios que por azar dieron una estimación alta. Los remedios incluyen prerregistrar y publicar también los resultados nulos.

### Pregunta 11

Una tabla sintética agrupa por edad, código postal y sexo, y algunas combinaciones tienen una sola fila. ¿Cuál es su k? ¿Qué pasa al quitar la columna de sexo en el ejemplo del bloque?

**Respuesta**: el k es el tamaño del grupo más pequeño con la misma combinación, y aquí vale 1: hay personas que quedan señaladas. Al quitar el sexo, los grupos pasan a tener 4, 4 y 2 filas, y el k sube a 2. Se gana protección y se pierde detalle; esa compensación se decide según la pregunta de investigación.

### Pregunta 12

Una encuesta sintética a 400 personas da 232 respuestas a favor. Calcula la proporción y un intervalo aproximado del 95 %. ¿Qué advertencia añadirías?

**Respuesta**: la proporción es 232 entre 400, es decir, 0,58. El error estándar es la raíz de 0,58 por 0,42 entre 400, aproximadamente 0,0247. El intervalo es 0,58 más y menos 1,96 por 0,0247, de 0,532 a 0,628. Advertencia: supone una muestra aleatoria y sin sesgo de selección; si la participación fue voluntaria, el intervalo no corrige ese sesgo. Verificación: el cálculo con `math.sqrt` da 0.532 y 0.628.

### Pregunta 13

¿Qué diferencia hay entre reproducir y replicar? ¿Por qué una réplica fallida no prueba fraude?

**Respuesta**: reproducir es obtener el mismo resultado con los mismos datos y el mismo código; replicar es obtenerlo en un estudio nuevo con datos nuevos. Una réplica puede fallar por azar, por diferencias en la población o porque el efecto real sea menor que el publicado, algo que el sesgo de publicación hace esperable. No indica por sí sola una mala práctica.

### Pregunta 14

Un estudio pequeño no detectó el efecto buscado. ¿Se puede afirmar que no hay efecto? ¿Cómo debería informarse?

**Respuesta**: no. Un resultado nulo puede ser compatible con ausencia de efecto o con uno modesto que el estudio no pudo detectar por falta de potencia. Debe informarse con su intervalo de incertidumbre y con una indicación de qué tamaños de efecto quedan descartados y cuáles no.

### Pregunta 15

Una persona estudiante plantea pedir historiales de apuestas reales a jugadores para estudiar rachas. Propón un diseño alternativo y explica por qué es mejor.

**Respuesta**: puede simular secuencias aleatorias con datos sintéticos y estudiar la longitud de las rachas en un modelo de moneda justa. Responde a la misma pregunta sin exponer a personas, sin riesgo de identificar a individuos vulnerables y sin conflictos con operadores. La reflexión ética no prohíbe el estudio: mejora su diseño.

<!-- pie:inicio -->
---

<div align="center">

**[← B97 Contramedidas y política pública](../B97/README.md) · [↩ Volver a la guía del bloque B98](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B99 Observatorio científico →](../B99/README.md)**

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
