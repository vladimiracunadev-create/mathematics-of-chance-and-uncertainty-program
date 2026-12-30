<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B76

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1963 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1963-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B75 Interfaces educativas](../B75/README.md) · [↩ Volver a la guía del bloque B76](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B77 Evaluación predictiva →](../B77/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B76](../../assets/diagramas/paginas/curriculum_b76_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python usando solo la biblioteca estándar. Los datos son sintéticos o ficticios.

### Pregunta 1

¿Para qué sirve cada uno de los tres tramos de datos: entrenamiento, validación y prueba?

**Respuesta**: el de entrenamiento sirve para ajustar los parámetros del modelo. El de validación sirve para decidir entre modelos, hiperparámetros y variables. El de prueba se usa una sola vez, al final, para estimar el rendimiento en datos nuevos. La regla es que lo que decide no puede ser lo que evalúa: si usas la prueba para decidir, deja de ser una medida neutral.

### Pregunta 2

Un modelo tiene un error muy bajo en entrenamiento y mucho más alto en validación. ¿Qué diagnóstico haces y qué podrías probar?

**Respuesta**: es una señal de sobreajuste: el modelo memoriza el ruido de los datos de entrenamiento. Se puede probar un modelo más simple, más regularización, más datos o menos variables. Si, en cambio, el error fuera alto en ambos tramos, el diagnóstico sería subajuste y convendría un modelo más flexible o mejores variables.

### Pregunta 3

En un problema con mil casos, veinte son positivos. Un modelo que siempre responde «negativo», ¿qué exactitud y qué exhaustividad tiene?

**Respuesta**: acierta los 980 negativos, así que la exactitud es 980/1000 = 0,98. No encuentra ningún positivo, de modo que la exhaustividad es 0. Esta es la razón por la que la exactitud engaña con clases desiguales y por la que se mira la matriz de confusión.

### Pregunta 4

Un modelo da 12 verdaderos positivos, 8 falsos negativos, 30 falsos positivos y 950 verdaderos negativos. Calcula exactitud, precisión y exhaustividad.

**Respuesta**: la exactitud es (12 + 950)/1000 = 0,962. La precisión es 12/(12 + 30) = 12/42 ≈ 0,2857. La exhaustividad es 12/(12 + 8) = 12/20 = 0,6. Aunque su exactitud sea menor que la del modelo trivial de la pregunta 3, este modelo es el único que detecta positivos. Verificación: las divisiones se calcularon con Python.

### Pregunta 5

¿Por qué se calcula una línea base antes de entrenar un modelo? Da un ejemplo.

**Respuesta**: porque un resultado solo significa algo frente a una comparación. Con cuarenta datos sintéticos (semilla 76), predecir siempre la media tuvo un error cuadrático medio de prueba de 59,699, y una recta ajustada, de 4,238. Sin la línea base, el 4,238 no dice si es bueno. Con ella, se ve que el error se reduce a casi una catorceava parte (4,238/59,699 ≈ 0,071).

### Pregunta 6

¿Qué diferencia hay entre un parámetro y un hiperparámetro? Pon un ejemplo de cada uno.

**Respuesta**: el parámetro lo aprende el modelo a partir de los datos, como la pendiente de una recta. El hiperparámetro lo fijas tú antes de entrenar, como el número k de vecinos o la profundidad máxima de un árbol. Los hiperparámetros se eligen con validación, no con el error de entrenamiento.

### Pregunta 7

Con doscientos datos de entrenamiento y mil de prueba, el método de un vecino (k = 1) tuvo 1,0 de acierto en entrenamiento y 0,781 en prueba. ¿Qué enseña esa diferencia?

**Respuesta**: cada punto de entrenamiento es su propio vecino más cercano, así que el acierto sobre esos datos siempre es 1,0 y no informa de nada. La caída a 0,781 en prueba es la medida del sobreajuste. Con k = 15 el acierto en prueba fue 0,801 y con k = 51, 0,814, y la línea base de la clase mayoritaria obtuvo 0,529. Por eso no se elige k mirando el entrenamiento.

### Pregunta 8

Calcula la impureza de Gini de un nodo con 50 positivos y 50 negativos, y la mejora de una pregunta que lo reparte en grupos de 45/5 y 5/45.

**Respuesta**: la impureza del nodo es 1 − 0,5² − 0,5² = 0,5. Cada grupo hijo tiene proporciones 0,9 y 0,1, así que su impureza es 1 − 0,81 − 0,01 = 0,18. Con grupos de igual tamaño, la impureza ponderada es 0,18 y la mejora es 0,5 − 0,18 = 0,32. Una pregunta que dejara grupos aún mitad y mitad no mejoraría nada.

### Pregunta 9

Explica qué es una fuga de datos y da un ejemplo de cómo se produce al escalar.

**Respuesta**: es la entrada, durante el entrenamiento, de información que no estará disponible al usar el modelo. Al escalar, si calculas la media y la desviación con todo el conjunto antes de separar, la prueba ya influyó en el entrenamiento. En los datos del bloque, la media con los cuarenta datos fue 5,042 y con los treinta de entrenamiento, 4,852. Esa diferencia, aunque pequeña, es la huella de la fuga. Se evita ajustando cada paso solo con el entrenamiento, por ejemplo con una tubería.

### Pregunta 10

En una validación cruzada de cinco partes los errores fueron 4,98, 3,95, 2,90, 2,48 y 4,97. ¿Cuál es el promedio y qué dice la dispersión?

**Respuesta**: el promedio es 3,856 y la desviación típica entre partes, 1,152. La dispersión muestra que el resultado depende de qué datos tocaron en cada parte, algo que una sola separación esconde. Se informa el promedio junto con su variación, no un único número.

### Pregunta 11

Con la regresión de cresta sobre treinta datos y una sola variable, el error de prueba pasó de 4,238 (sin regularizar) a 4,884, 12,242 y 42,997 con lambda 10, 100 y 1000. ¿Cómo se interpreta?

**Respuesta**: regularizar más empeoró el modelo. Una recta con una variable y treinta datos ya es muy simple y no sobreajusta, de modo que el castigo solo añade sesgo, encogiendo la pendiente de 1,832 a 1,755, 1,276 y 0,342. La regularización sirve para modelos con exceso de flexibilidad, y cuánta aplicar se decide con validación.

### Pregunta 12

¿Por qué conviene escalar las variables antes de usar vecinos cercanos o k-medias?

**Respuesta**: porque ambos métodos usan distancias. Si una variable tiene valores de cientos y otra de unos pocos, las diferencias de la primera dominan la distancia y la segunda casi no cuenta. Escalar, por ejemplo restando la media y dividiendo por la desviación típica, reparte el peso de forma justa. Los árboles, en cambio, no se ven afectados.

### Pregunta 13

Con los valores 1, 2, 3, 10, 11, 12 y 30 y centros iniciales en 1 y 12, ¿a qué medias converge k-medias con dos grupos y qué muestra el valor 30?

**Respuesta**: converge a los grupos {1, 2, 3} con media 2 y {10, 11, 12, 30} con media 63/4 = 15,75. El 30 arrastra la media del segundo grupo lejos del bloque 10-11-12, lo que muestra la sensibilidad a los valores extremos. Verificación: se ejecutó el algoritmo y las asignaciones no cambiaron entre rondas.

### Pregunta 14

Alguien dice que su modelo acierta el 51 % al predecir una moneda justa. ¿Qué preguntas harías antes de creerlo?

**Respuesta**: primero, contra qué línea base: en una simulación de diez mil lanzamientos (semilla 3) la clase mayoritaria acertó 0,5089 sin aprender nada. Segundo, con qué datos se midió: un acierto sobre los datos de entrenamiento no vale. Tercero, cuántas variantes se probaron, porque la mejor de muchas gana por azar. Y un proceso genuinamente aleatorio no contiene una regla que aprender, ni siquiera con computación cuántica.

### Pregunta 15

¿Por qué predecir bien no equivale a explicar una causa? Relaciónalo con los coeficientes de un modelo.

**Respuesta**: porque un modelo predictivo aprovecha cualquier asociación, incluso la producida por una causa común oculta. Un coeficiente grande indica que la variable ayuda a predecir, no que cambiarla produzca el efecto. Para afirmar causalidad hacen falta otros diseños y supuestos, como los vistos en B25.

<!-- pie:inicio -->
---

<div align="center">

**[← B75 Interfaces educativas](../B75/README.md) · [↩ Volver a la guía del bloque B76](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B77 Evaluación predictiva →](../B77/README.md)**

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
