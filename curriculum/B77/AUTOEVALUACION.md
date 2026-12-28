<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B77

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1319 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1319-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B76 Aprendizaje automático](../B76/README.md) · [↩ Volver a la guía del bloque B77](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B78 IA avanzada →](../B78/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B77](../../assets/diagramas/paginas/curriculum_b77_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero sin mirar la respuesta. Las cuentas se verificaron con Python. Las clases del bloque son fichas por desarrollar; esta autoevaluación comprueba la comprensión de la guía.

### Pregunta 1

Un modelo dio probabilidad 0,7 a un evento y el evento ocurrió. En otro caso dio 0,7 y no ocurrió. ¿Qué error de Brier tiene cada caso?

**Respuesta**: cuando ocurrió, el error es (0,7 − 1)² = 0,09. Cuando no ocurrió, es (0,7 − 0)² = 0,49. La puntuación de Brier es el promedio de estos errores al cuadrado sobre todos los casos, así que premia las probabilidades altas para lo que ocurre y bajas para lo que no. Verificación: `(0.7-1)**2` da 0,09 y `0.7**2` da 0,49.

### Pregunta 2

¿Cuál es el Brier de una línea base que siempre predice 0,5, y por qué sirve como referencia?

**Respuesta**: cada caso aporta (0,5 − 0)² o (0,5 − 1)², que en ambos casos es 0,25, así que el Brier de la base es 0,25 sin importar los resultados. Sirve de referencia porque representa «no saber nada». Un modelo con Brier mayor que 0,25 es peor que ignorar los datos. Verificación: `0.5**2` da 0,25.

### Pregunta 3

Un modelo asigna probabilidad 0,8 a lo que ocurre. ¿Cuánto vale su pérdida logarítmica en ese caso, y qué pasaría si hubiera asignado 0,01?

**Respuesta**: con 0,8 la pérdida es −ln(0,8) = 0,223. Con 0,01 sería −ln(0,01) = 4,605, más de veinte veces mayor. Esto muestra que la pérdida logarítmica castiga con mucha dureza la seguridad equivocada. Verificación: `-math.log(0.8)` da 0,2231 y `-math.log(0.01)` da 4,6052.

### Pregunta 4

De cien días con pronóstico de lluvia del 90 %, llovió en sesenta. ¿Está el modelo calibrado? ¿Qué defecto tiene?

**Respuesta**: no está calibrado. Entre los días en que dijo 90 %, la frecuencia observada fue 60 %, lejos de lo prometido. El defecto se llama sobreconfianza: sus probabilidades son más extremas que la realidad. Podría tener un buen orden entre días, pero los números no cumplen lo que prometen. Una curva de calibración mostraría ese punto por debajo de la diagonal.

### Pregunta 5

En una muestra con 2 % de casos positivos, un modelo que siempre dice «negativo», ¿qué exactitud, precisión y recall tiene?

**Respuesta**: su exactitud es del 98 %, porque acierta todos los negativos. Su recall es cero, porque no encuentra ningún positivo. La precisión no está definida, ya que no marca ningún positivo. Muestra que la exactitud engaña con clases raras. Cualquier detector real debe compararse con esta línea base y medirse con recall y precisión.

### Pregunta 6

Un detector marca 42 casos, de los cuales 12 son positivos reales. Existen 20 positivos en total. Calcula precisión y recall.

**Respuesta**: la precisión es 12/42 ≈ 0,286 y el recall es 12/20 = 0,60. Menos de tres de cada diez alarmas son reales, aunque se encuentra el 60 % de los casos. Verificación: `12/42` da 0,2857 y `12/20` da 0,6.

### Pregunta 7

Con prevalencia del 2 %, un modelo tiene sensibilidad (recall) de 0,90 y especificidad de 0,95. ¿Qué fracción de las alarmas son positivos reales?

**Respuesta**: por cada mil casos hay 20 positivos y 980 negativos. Los aciertos son 0,90 × 20 = 18, y las falsas alarmas son 0,05 × 980 = 49. La precisión es 18/(18 + 49) ≈ 0,269. Aunque el modelo parezca muy bueno, casi tres de cuatro alarmas son falsas por culpa de la baja prevalencia. Verificación: `0.018/(0.018+0.049)` da 0,2687.

### Pregunta 8

Errores de un modelo: 1, −2, 0, 1, −1 y 10. Calcula MAE y RMSE y explica la diferencia.

**Respuesta**: el MAE es (1 + 2 + 0 + 1 + 1 + 10)/6 = 2,5. El RMSE es la raíz de (1 + 4 + 0 + 1 + 1 + 100)/6 = 17,83, es decir 4,22. El RMSE es mayor porque eleva al cuadrado, y el error de 10 domina. Que sean tan distintos delata la presencia de un error atípico. Verificación: el código da `2.5` y `4.2229`.

### Pregunta 9

Hay doce observaciones mensuales y se exige entrenar con al menos las seis primeras. ¿Cuántas pruebas da un origen móvil con horizonte de un mes?

**Respuesta**: seis. Se entrena con los meses uno a seis y se prueba el siete, luego uno a siete y el ocho, y así hasta uno a once y el doce. Cada entrenamiento usa solo datos anteriores a lo que se prueba. Esto es lo que diferencia el origen móvil de una mezcla aleatoria.

### Pregunta 10

Explica por qué normalizar todas las variables con la media de todo el conjunto, antes de separar entrenamiento y prueba, es una fuga.

**Respuesta**: la media de todo el conjunto incluye los valores de la prueba, así que el entrenamiento recibe información de ella. Parece inofensivo, pero el modelo ya «conoce» algo del futuro o de lo que debía ver por primera vez. La forma correcta es separar primero, calcular la media solo con el entrenamiento y aplicar esa misma transformación a la prueba.

### Pregunta 11

En una prueba de permutación con dos grupos de seis valores hay 924 repartos posibles. Si 18 dan una diferencia tan grande como la observada, ¿cuál es el valor p y qué significa?

**Respuesta**: el valor p es 18/924 ≈ 0,019. Significa que, si las etiquetas de los grupos no importaran, solo cerca del 1,9 % de los repartos daría una diferencia así de grande o mayor. No es la probabilidad de que un grupo sea mejor que el otro. Verificación: `math.comb(12, 6)` da 924 y `18/924` da 0,0195.

### Pregunta 12

Un modelo acierta 83 de 100 casos. Calcula un intervalo aproximado del 95 % para la exactitud.

**Respuesta**: el error estándar es √(0,83 × 0,17/100) ≈ 0,0376. El intervalo es 0,83 ± 1,96 × 0,0376, es decir de 0,756 a 0,904. Con cien casos, un 83 % es compatible con valores entre el 76 % y el 90 %. Por eso una diferencia de dos puntos con otro modelo no basta para declarar un ganador.

### Pregunta 13

Un amigo dice que un modelo de aprendizaje profundo, o uno cuántico, acierta el próximo número de una lotería justa mejor que el azar. ¿Qué preguntas haces y qué prueba propones?

**Respuesta**: se pregunta con qué datos, con qué partición, frente a qué línea base y con cuánta incertidumbre se midió. En un sorteo genuinamente aleatorio no hay regularidad que aprender, así que cualquier ventaja aparente suele ser fuga, sobreajuste o suerte de la muestra. La prueba propone una evaluación temporal sin fuga y una prueba negativa con etiquetas barajadas: el modelo debe rendir como el azar en ambas. Una afirmación comercial no equivale a un resultado experimental.

### Pregunta 14

¿Por qué probar doscientas configuraciones contra la misma validación y reportar la mejor produce una cifra optimista?

**Respuesta**: el máximo de muchos intentos incluye parte de suerte, porque alguna configuración encaja con el ruido de ese conjunto. Es un sobreajuste del proceso de ajuste. La solución es validación cruzada anidada o reservar un conjunto de prueba que nadie toque hasta el final, y reportar el rendimiento sobre ese conjunto.

<!-- pie:inicio -->
---

<div align="center">

**[← B76 Aprendizaje automático](../B76/README.md) · [↩ Volver a la guía del bloque B77](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B78 IA avanzada →](../B78/README.md)**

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
