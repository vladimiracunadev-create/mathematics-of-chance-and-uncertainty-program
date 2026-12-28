<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B46

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1025 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1025-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B45 Loterías de Asia y Oceanía](../B45/README.md) · [↩ Volver a la guía del bloque B46](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B47 Juegos de cartas →](../B47/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B46](../../assets/diagramas/paginas/curriculum_b46_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Todos los casos son de modelo, con una rueda ideal y apuestas de ficción. Las verificaciones numéricas se comprobaron con Python. Nada de esto es una recomendación de apuesta.

### Pregunta 1

¿Cuántas casillas tiene la ruleta europea y cuántas la americana? ¿Cuál es la probabilidad de un número concreto en cada una?

**Respuesta**: la europea tiene 37 casillas (0 a 36) y la americana 38 (0, 00 y 1 a 36). En un modelo ideal con casillas igualmente posibles, la probabilidad de un número es 1/37, cerca de 2,70 %, en la europea, y 1/38, cerca de 2,63 %, en la americana. Verificación: `1/37` da 0,027027 y `1/38` da 0,026316.

### Pregunta 2

En la rueda europea, ¿cuál es la probabilidad de que salga rojo y cuál de que no salga ni rojo ni negro? ¿Por qué no es 50 %?

**Respuesta**: hay 18 casillas rojas, así que P(rojo) = 18/37, cerca de 48,65 %. «Ni rojo ni negro» es solo el cero: 1/37, cerca de 2,70 %. No es 50 % porque el cero no pertenece a ningún color. Si fuera 18/36 el juego sería justo; el 37 del denominador es lo que lo inclina. Verificación: 18/37 + 18/37 + 1/37 = 1.

### Pregunta 3

Calcula la esperanza de una apuesta de una unidad a un número, con pago de 35 a 1, en las dos ruedas.

**Respuesta**: en la europea, E = 35·(1/37) − 1·(36/37) = −1/37, unos −2,70 %. En la americana, E = 35·(1/38) − 1·(37/38) = −2/38 = −1/19, unos −5,26 %. Una casilla más casi duplica el costo esperado. Verificación con `Fraction`: −1/37 y −1/19.

### Pregunta 4

Una apuesta a una docena cubre 12 casillas y paga 2 a 1. ¿Cuál es su esperanza en la rueda europea? ¿Cómo se compara con la de número pleno?

**Respuesta**: se gana 2 con probabilidad 12/37 y se pierde 1 con probabilidad 25/37. E = 24/37 − 25/37 = −1/37. Es la misma que la del número pleno. Lo que cambia es la dispersión, no el costo esperado. Verificación: `Fraction(12,37)*2 - Fraction(25,37)` da −1/37.

### Pregunta 5

Compara la volatilidad de apostar a rojo y a un número en la rueda europea. ¿Cuál es la desviación típica de cada una por unidad apostada?

**Respuesta**: para rojo, el pago es +1 o −1 y la desviación típica es casi 1,00 (varianza 1 − (1/37)² ≈ 0,9993). Para número pleno, la varianza es cercana a 34,08 y la desviación típica a 5,84. Tienen el mismo promedio, pero el número pleno se mueve casi seis veces más. Verificación numérica con `math.sqrt` sobre las varianzas.

### Pregunta 6

Han salido cinco rojos seguidos en una rueda europea ideal. ¿Cuál es la probabilidad de que el sexto sea rojo? ¿Y la de seis rojos seguidos vista desde antes de empezar?

**Respuesta**: el sexto es rojo con probabilidad 18/37, cerca de 48,65 %, porque los giros son independientes. Seis rojos seguidos, vistos desde antes, tienen probabilidad (18/37)⁶ ≈ 1,33 %. La rareza es de la racha completa, no del último paso. Creer que «ya toca negro» es la falacia del jugador. Verificación: `(18/37)**6` da 0,01326.

### Pregunta 7

Con 100 giros de una unidad a rojo en la rueda europea, ¿cuál es el costo esperado y cuál la probabilidad aproximada de terminar con ganancia? ¿Se contradicen ambos datos?

**Respuesta**: el costo esperado es 100/37, unas 2,70 unidades. La desviación típica total es unas 10,0, de modo que el punto de partida queda a unas 0,27 desviaciones típicas del promedio; con aproximación normal, la probabilidad de terminar en positivo es cercana a 39 %. No se contradicen: el promedio es negativo y, aun así, una sesión corta termina a menudo por encima por la dispersión. Con 1.000 giros esa probabilidad baja a cerca de 20 %.

### Pregunta 8

En una rueda ideal europea de 3.700 giros, ¿cuántas veces se espera una casilla y con qué dispersión típica? ¿Un conteo de 135 prueba que la rueda está sesgada?

**Respuesta**: se esperan 100 veces, con desviación típica √(3700·(1/37)·(36/37)) ≈ 9,86. Un conteo de 135 está a unas 3,5 desviaciones, algo raro para una casilla elegida antes de mirar. Pero si se miran las 37 casillas y se destaca la más extrema, es más fácil que aparezca una así por azar. No prueba un sesgo por sí solo: pide repetir la medición y revisar la rueda. Verificación: 35/9,86 ≈ 3,55.

### Pregunta 9

Explica la diferencia entre desviación muestral y sesgo físico, y por qué detectar un sesgo pequeño exige muchos giros.

**Respuesta**: la desviación muestral es la diferencia entre lo observado y lo esperado que aparece por tener una muestra finita, incluso en una rueda perfecta. El sesgo físico es una diferencia real en la probabilidad causada por el aparato. Si una casilla tuviera un 20 % más de probabilidad, en 3.700 giros el exceso esperado sería unos 20 sobre una dispersión de 9,9, es decir, unas 2 desviaciones, apenas llamativo. Con 37.000 giros, el exceso es 200 sobre una dispersión de unos 31, más de 6 desviaciones. Lo pequeño necesita mucha muestra.

### Pregunta 10

Una regla ficticia devuelve la mitad de la apuesta en las apuestas de uno a uno cuando sale el cero (rueda europea). ¿Cuál es la esperanza de una apuesta a rojo con esa regla? ¿Qué precaución hay que tener al aplicarla a un caso real?

**Respuesta**: E = 18/37 − 18/37 − (1/37)·(1/2) = −1/74, cerca de −1,35 %, la mitad del −1/37 sin devolución. La precaución es que esa regla es solo una hipótesis de trabajo: si existe en una mesa real, su alcance y su vigencia dependen del reglamento y de la jurisdicción, y deben verificarse en el texto vigente. Verificación: `Fraction(-1,74)`.

### Pregunta 11

Una regla de duplicación tras pérdida, con reserva de 63 unidades y apuesta base de 1 a rojo, ¿cambia el signo de la esperanza? Calcula la esperanza por ciclo.

**Respuesta**: no. Con esa reserva se pueden cubrir seis pérdidas seguidas (1+2+4+8+16+32 = 63). La probabilidad de perder las seis es (19/37)⁶ ≈ 1,83 %. El ciclo gana 1 con probabilidad 98,17 % y pierde 63 con 1,83 %. La esperanza por ciclo es 0,9817·1 − 0,0183·63 ≈ −0,17, negativa. La regla cambia la forma del riesgo, no su signo. Verificación en Python con `q=19/37`: `(1-q**6) - 63*q**6` da −0,1735.

### Pregunta 12

¿Qué diferencia hay entre inspeccionar una rueda mecánica y auditar una ruleta digital? ¿Puede una técnica de inteligencia artificial predecir el siguiente resultado de una u otra?

**Respuesta**: en la mecánica se revisan nivel, desgaste, holguras y funcionamiento, y se comparan los resultados con el modelo. En la digital se audita el generador de números pseudoaleatorios, su semilla, su registro y el código, con pruebas de uniformidad e independencia. Ninguna técnica, ni de inteligencia artificial ni cuántica, puede predecir un sorteo genuinamente aleatorio. Un generador defectuoso es un problema de auditoría, no una oportunidad.

### Pregunta 13

Menciona tres medidas de protección del juego responsable y explica por qué conviene fijarlas antes de jugar.

**Respuesta**: por ejemplo, un límite de pérdida, un límite de tiempo y la autoexclusión. Conviene fijarlas antes porque, durante el juego, la emoción y la tendencia a perseguir pérdidas dificultan decidir con claridad. Como el costo esperado es negativo y la dispersión es alta, el límite se plantea como pérdida máxima aceptable, no como expectativa de ganancia. Ante dudas o malestar, lo adecuado es hablar con profesionales y recursos locales.

<!-- pie:inicio -->
---

<div align="center">

**[← B45 Loterías de Asia y Oceanía](../B45/README.md) · [↩ Volver a la guía del bloque B46](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B47 Juegos de cartas →](../B47/README.md)**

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
