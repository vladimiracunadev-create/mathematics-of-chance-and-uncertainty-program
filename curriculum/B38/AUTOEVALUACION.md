<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B38

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1103 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1103-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B37 Matemáticos de loterías](../B37/README.md) · [↩ Volver a la guía del bloque B38](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B39 Investigadores de deportes e hípica →](../B39/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B38](../../assets/diagramas/paginas/curriculum_b38_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin mirar la solución, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los juegos y casos son ficticios o de reglas publicadas, y sirven para practicar métodos de análisis, no para decidir apuestas.

### Pregunta 1

En una ruleta europea de 37 casillas, una apuesta de una unidad a un solo número paga 35 unidades de ganancia. ¿Cuál es la esperanza por unidad apostada y qué retorno al jugador implica?

**Respuesta**: la esperanza es 35·(1/37) + (−1)·(36/37) = −1/37, aproximadamente −0,0270, es decir, una ventaja de la casa de cerca de 2,70 por ciento. El retorno al jugador es 36/37, cerca de 97,3 por ciento. Verificación: `Fraction(35 - 36, 37)` da `-1/37`.

### Pregunta 2

¿Qué ocurre con la ventaja de la casa si la ruleta tiene además un doble cero (38 casillas) y el pago sigue siendo 35?

**Respuesta**: la esperanza pasa a (35 − 37)/38 = −2/38, cerca de −5,26 por ciento, casi el doble. La casilla extra no cambia el pago, pero reduce la probabilidad de acertar a 1/38. Verificación: `float(Fraction(-2, 38))` da `-0.0526...`.

### Pregunta 3

Un jugador perdió seis veces seguidas en un juego de azar con tiradas independientes. ¿Es más probable ganar en la séptima?

**Respuesta**: no. Si las tiradas son independientes, la probabilidad de la séptima es la misma que la de la primera. Creer lo contrario es la falacia del jugador. Lo que sí cambia, y no es lo mismo, es que en un mazo sin reposición las cartas que salen alteran las probabilidades de las siguientes.

### Pregunta 4

Calcula la probabilidad de que las dos primeras cartas de un mazo de 52 sean un as y una carta de valor diez (hay 4 ases y 16 cartas de valor diez), en cualquier orden.

**Respuesta**: (4/52)·(16/51) para as y luego diez, y lo mismo para el orden contrario, así que la probabilidad es 2·4·16/(52·51) = 32/663, cerca de 0,0483. Con seis mazos el resultado baja a cerca de 0,0475. Verificación: `Fraction(2*4*16, 52*51)` da `32/663`.

### Pregunta 5

Una matriz de pagos tiene la fila 1 con pagos 3 y −1, y la fila 2 con pagos −2 y 1. ¿Con qué probabilidad debe elegir la fila 1 el jugador de las filas para que su resultado esperado no dependa de la columna del rival, y cuál es el valor del juego?

**Respuesta**: se igualan 3p − 2(1 − p) = 5p − 2 y −p + (1 − p) = 1 − 2p. Resulta 7p = 3, es decir, p = 3/7. El valor es 5·(3/7) − 2 = 1/7. Verificación con fracciones exactas: ambos pagos esperados dan `1/7`.

### Pregunta 6

Una máquina ficticia paga 0 con probabilidad 0,748, 2 con 0,180, 5 con 0,060 y 25 con 0,012. ¿Cuál es su retorno y su desviación típica por tirada?

**Respuesta**: el retorno es 2·0,180 + 5·0,060 + 25·0,012 = 0,96. La varianza es 8,7984 y la desviación típica es de unos 2,97. Verificación: el código del ejemplo 3 imprime `0.96 8.7984 2.966...`.

### Pregunta 7

Otra máquina ficticia paga 100 con probabilidad 0,0096 y 0 en los demás casos. ¿Tiene el mismo retorno que la anterior? ¿En qué se diferencian?

**Respuesta**: sí, devuelve 100·0,0096 = 0,96. La diferencia está en la volatilidad: su desviación típica es de unos 9,75, mucho mayor que 2,97. La probabilidad de no ganar nada en diez tiradas es 0,9904 elevado a 10, cerca de 91 por ciento, frente a cerca de 5,5 por ciento en la primera. Mismo retorno no significa misma experiencia.

### Pregunta 8

Si la desviación típica de una jugada es 3, ¿cuál es el error típico del promedio tras 10.000 jugadas? ¿Y tras un millón?

**Respuesta**: el error típico del promedio es la desviación dividida entre la raíz del número de repeticiones. Con 10.000 es 3/100 = 0,03; con un millón es 3/1000 = 0,003. Para dividir el error entre diez hay que repetir cien veces más.

### Pregunta 9

¿Cuántos bits de información mide la identificación de una casilla en una ruleta europea con casillas equiprobables? ¿Cómo se interpreta?

**Respuesta**: log₂(37) ≈ 5,209 bits. Se interpreta como el número medio de preguntas de sí o no bien elegidas necesarias para identificar la casilla. Verificación: `math.log2(37)` da `5.2094...`. Una moneda justa, en cambio, aporta un bit.

### Pregunta 10

En un juego ficticio con probabilidad de ganar 0,55 y pago uno a uno, ¿qué fracción maximiza el crecimiento logarítmico? ¿Qué pasa con 0,20 y con 0,40?

**Respuesta**: la fracción óptima es 2·0,55 − 1 = 0,10. Con 0,20 el crecimiento logarítmico por ronda es ligeramente negativo (−0,00014) y con 0,40 es −0,04481, de modo que el capital típico tras 200 rondas queda en unas 0,97 y 0,0001 veces el inicial, frente a unas 2,72 veces con 0,10. Verificación con `math.exp(200*g(f))`.

### Pregunta 11

¿Por qué el criterio de Kelly no es una receta para decidir apuestas reales?

**Respuesta**: porque exige supuestos fuertes: conocer las probabilidades con exactitud, que el juego sea favorable, que se repita muchas veces y que se pueda reinvertir sin restricciones. Si la probabilidad se estima mal o el juego no es favorable, la curva muestra que arriesgar de más lleva a que el capital típico se encoja. Además, incluso con el óptimo, las trayectorias son muy irregulares. Aquí se estudia como teoría.

### Pregunta 12

Una simulación de cien mil giros arroja una media de −0,032 por giro para una apuesta que teóricamente vale −0,027. ¿Es una contradicción?

**Respuesta**: no. El error típico del promedio es de unos 5,84 entre la raíz de 100.000, es decir, cerca de 0,018, y la diferencia es de unos 0,005, bastante menor. Ambos valores son compatibles; una simulación estima, no demuestra. Verificación: `random.seed(1)` con cien mil giros da −0,0323.

### Pregunta 13

Cien personas prueban un método sin efecto real con un umbral del cinco por ciento. ¿Cuál es la probabilidad de que al menos una crea que funciona?

**Respuesta**: 1 − 0,95 elevado a 100, cerca de 99,4 por ciento; se esperan unos cinco «éxitos». Si solo se cuentan esos, el método parece valioso. Es el problema de las comparaciones múltiples y del sesgo de publicación, y la defensa es preguntar cuántos lo intentaron.

### Pregunta 14

Un texto afirma que un aparato daba «ventaja» sobre la ruleta. ¿Cómo separas hecho, fuente e interpretación y qué preguntas haces?

**Respuesta**: el hecho presunto es la existencia y el funcionamiento del aparato; la fuente es el documento que lo dice (¿el autor, una crónica?); la interpretación es que daba «ventaja». Se pregunta qué se midió, en cuántos intentos, con qué error y bajo qué condiciones, y se busca la fuente primaria. Si falta, la conclusión honesta es que no está verificado.

### Pregunta 15

Una persona lee que cierto dispositivo está prohibido en casinos. ¿Qué debe comprobar antes de generalizar?

**Respuesta**: la jurisdicción, la fecha, el texto exacto de la norma, a quién se dirige, qué conducta describe, qué excepciones tiene y si sigue vigente. Una norma que vale en un lugar puede no valer en otro. Este programa no ofrece asesoría jurídica ni explica cómo eludir controles.

### Pregunta 16

¿Qué certifica un laboratorio de ensayo de juegos y qué no certifica?

**Respuesta**: certifica que el juego cumple una especificación y una norma: que el generador produce los resultados con las probabilidades previstas y que las tablas de pago coinciden con lo declarado. No certifica que el juego sea favorable al jugador ni que sea seguro para quien juega. Un juego conforme puede tener una ventaja de la casa elevada.

### Pregunta 17

Si cuatro eslabones de un dispositivo tienen una fiabilidad de 0,95 cada uno, ¿cuál es la fiabilidad conjunta? ¿Y con diez eslabones?

**Respuesta**: la fiabilidad de una cadena es el producto: 0,95 elevado a 4 es cerca de 0,81, y 0,95 elevado a 10 es cerca de 0,60. Muestra por qué los dispositivos complejos son frágiles aunque cada pieza sea buena. Verificación: `0.95**4` da `0.8145...` y `0.95**10` da `0.5987...`.

### Pregunta 18

¿Por qué la ruleta puede ser físicamente determinista y, a la vez, difícil de predecir?

**Respuesta**: porque obedece leyes del movimiento, pero el resultado depende sensiblemente de condiciones iniciales que no se pueden medir con exactitud, y porque el desgaste y las irregularidades añaden ruido. Determinismo no es predictibilidad práctica. Además, cualquier ventaja tendría que medirse con muchas observaciones y con su error.

### Pregunta 19

¿Qué aporta el análisis del póker con modelos simplificados a la idea de «farol»?

**Respuesta**: muestra que, en un juego con información oculta, aleatorizar entre apostar con manos fuertes y con algunas débiles puede ser parte de la estrategia que no se deja explotar. El farol deja de ser un acto de temeridad y se vuelve una elección calculada. El salto del modelo simplificado al póker real es grande y exige cautela.

### Pregunta 20

Da un ejemplo de transferencia de la teoría de juegos a la economía y un supuesto que podría fallar.

**Respuesta**: dos empresas que eligen entre precio alto y precio bajo forman una matriz de pagos con la misma estructura que un juego de dos jugadores. El análisis de equilibrio se reutiliza. Un supuesto que puede fallar es que ambas decidan de forma racional con información completa y que la interacción tenga reglas fijas; si no se cumple, el modelo describe mal la realidad.

<!-- pie:inicio -->
---

<div align="center">

**[← B37 Matemáticos de loterías](../B37/README.md) · [↩ Volver a la guía del bloque B38](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B39 Investigadores de deportes e hípica →](../B39/README.md)**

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
