<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B26

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1910 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1910-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B25 Regresión y causalidad](../B25/README.md) · [↩ Volver a la guía del bloque B26](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B27 Teoremas límite →](../B27/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B26](../../assets/diagramas/paginas/curriculum_b26_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a lápiz y sin calculadora cuando se pueda, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los datos son ficticios.

### Pregunta 1

Explica con tus palabras la diferencia entre un proceso estocástico y una trayectoria.

**Respuesta**: el proceso es la familia de variables aleatorias junto con la regla que reparte la probabilidad entre todas las historias posibles. Una trayectoria es una historia concreta, una sola realización. Con una trayectoria no se puede juzgar el proceso, igual que una tirada no permite juzgar un dado: hay que mirar muchas o razonar con distribuciones.

### Pregunta 2

En una caminata simple (pasos +1 o −1 con probabilidad 1/2), ¿cuál es la probabilidad de estar en 0 tras 4 pasos? ¿Y tras 10?

**Respuesta**: tras 4 pasos hacen falta 2 subidas y 2 bajadas: hay 6 secuencias de 16, es decir 6/16 = 0,375. Tras 10 pasos son 252 de 1024, casi 0,2461. Verificación: `comb(4,2)/16` da 0.375 y `comb(10,5)/2**10` da 0.24609375.

### Pregunta 3

Una caminata simple de 100 pasos: ¿cuáles son su media y su desviación típica final? ¿Qué ocurre con la dispersión al cuadruplicar los pasos?

**Respuesta**: la media es 0 y la varianza es 100, así que la desviación típica es 10. Al cuadruplicar los pasos, la varianza se cuadruplica a 400 y la desviación solo se duplica a 20: la dispersión crece como la raíz del número de pasos.

### Pregunta 4

Dada la matriz de transición de filas (0,8; 0,2) y (0,4; 0,6), con estados Seco y Lluvioso, calcula la probabilidad de estar seco dentro de dos días si hoy está seco.

**Respuesta**: hay dos caminos. Seco→Seco→Seco vale 0,8·0,8 = 0,64 y Seco→Lluvioso→Seco vale 0,2·0,4 = 0,08. La suma es 0,72 = 18/25. Verificación: el producto de la matriz por sí misma con fracciones exactas da 18/25 en la primera entrada.

### Pregunta 5

Para la misma cadena, halla la distribución estacionaria e interprétala.

**Respuesta**: se busca (a, b) con a + b = 1 y a = 0,8a + 0,4b. De ahí 0,2a = 0,4b, es decir a = 2b, y resulta a = 2/3 y b = 1/3. A la larga, dos de cada tres días son secos, sea cual sea el estado inicial. Verificación: la potencia 60 de la matriz tiene ambas filas en (0,6667; 0,3333).

### Pregunta 6

¿Por qué cada fila de una matriz de transición suma 1 y no tiene por qué sumar 1 cada columna?

**Respuesta**: la fila i reparte la probabilidad del estado siguiente cuando el actual es i, y desde un estado se debe ir a alguno, así que suma 1. Las columnas recogen cuánta probabilidad llega a un estado desde estados distintos y pueden sumar cualquier valor. Si lo que suma 1 son las columnas, estás leyendo la traspuesta.

### Pregunta 7

Un proceso de Poisson tiene tasa 3 llegadas por hora. ¿Cuál es la probabilidad de que en media hora no llegue nadie? ¿Y de que la espera hasta la siguiente llegada supere 20 minutos?

**Respuesta**: el número medio en media hora es 1,5, así que la probabilidad de cero llegadas es e elevado a −1,5, aproximadamente 0,2231. La espera es exponencial de tasa 3 por hora, y 20 minutos son 1/3 de hora, de modo que la probabilidad de superarla es e elevado a −1, cerca de 0,3679. Verificación: `exp(-1.5)` da 0.2231 y `exp(-1)` da 0.3679.

### Pregunta 8

Con la misma tasa, ¿cuál es la probabilidad de que en media hora lleguen dos o más clientes?

**Respuesta**: por complemento, 1 menos la probabilidad de cero menos la de uno. La de cero es 0,2231 y la de uno es 1,5·e elevado a −1,5, que vale 0,3347. Queda 1 − 0,2231 − 0,3347 = 0,4422. Verificación en Python con la fórmula de Poisson.

### Pregunta 9

Un jugador ficticio parte de 3 unidades, apuesta una cada vez con una moneda justa y se retira al llegar a 0 o a 10. ¿Cuál es la probabilidad de que llegue a 10? Justifícalo con una martingala.

**Respuesta**: su saldo es una martingala y el tiempo de parada, el primer instante en 0 o en 10, deja el proceso acotado. Por el teorema de parada opcional, la esperanza final es 3. Si p es la probabilidad de llegar a 10, entonces 10p = 3 y p = 0,3. Una simulación de 100.000 trayectorias dio 0,29896, coherente con 0,3.

### Pregunta 10

Con la misma situación pero con una moneda desfavorable que gana con probabilidad 0,45, ¿cómo cambia la probabilidad de llegar a 10? ¿Qué enseña?

**Respuesta**: con la fórmula clásica de la ruina, tomando el cociente r = 0,55/0,45, la probabilidad de llegar a 10 desde 3 es (1 − r³)/(1 − r¹⁰), que vale aproximadamente 0,128, y la de arruinarse es 0,872. Enseña que una pequeña desventaja por jugada se acumula y cambia mucho el resultado. Es un ejercicio de análisis, no una recomendación de apuesta.

### Pregunta 11

En la cadena absorbente de la caminata con barreras en 0 y 4, ¿cuántos pasos se tardan en promedio en quedar absorbido desde 2? ¿Y con qué probabilidad se acaba en 4?

**Respuesta**: la matriz fundamental es la inversa de I − Q, con filas (3/2, 1, 1/2), (1, 2, 1) y (1/2, 1, 3/2). La suma de la fila de 2 es 4 pasos. La probabilidad de acabar en 4 desde 2 es 1/2. Verificación con fracciones exactas.

### Pregunta 12

Un estado de una cadena es recurrente. ¿Significa eso que se vuelve pronto a él? Pon un ejemplo.

**Respuesta**: no. Recurrente significa que se vuelve con probabilidad 1, pero el tiempo medio de regreso puede ser muy largo o incluso infinito. En la caminata simple simétrica sobre los enteros se regresa al origen con certeza, y sin embargo la espera media de regreso no es finita.

### Pregunta 13

¿Qué es un tiempo de parada y por qué «parar justo antes de la mayor caída» no lo es?

**Respuesta**: un tiempo de parada es una regla de detención que decide con la información disponible hasta ese momento. «Parar justo antes de la mayor caída» exige conocer el futuro, así que no es un tiempo de parada. «Parar la primera vez que el saldo llegue a 10» sí lo es, porque se decide mirando solo el pasado y el presente.

### Pregunta 14

En el browniano discretizado, ¿qué se espera de la suma de los cuadrados de los incrementos y de la suma de sus valores absolutos al refinar la partición?

**Respuesta**: la suma de cuadrados converge a la duración del tramo, que es la variación cuadrática. La suma de valores absolutos crece sin límite al refinar, porque la trayectoria tiene variación total infinita. En una simulación con 1000 pasos en [0, 1] se obtuvo 1,0066 para los cuadrados y 25,43 para los valores absolutos, con una semilla fija.

### Pregunta 15

Un browniano geométrico parte de 100, con deriva 0,05 y volatilidad 0,2 por año. ¿Por qué la mediana al cabo de un año es menor que la media?

**Respuesta**: la media es 100·e^0,05 = 105,13. La mediana es 100·e^(0,05 − 0,2²/2) = 100·e^0,03 = 103,05, porque la distribución es asimétrica y su cola derecha larga tira de la media hacia arriba. Es un ejemplo matemático, no una indicación sobre ningún activo.

### Pregunta 16

Un proceso autorregresivo de orden 1 tiene coeficiente 0,6. ¿Cuál es su autocorrelación a dos pasos y por cuánto se multiplica la varianza del ruido para dar la del proceso?

**Respuesta**: la autocorrelación a k pasos es 0,6 elevado a k, así que a dos pasos es 0,36. La varianza del proceso es la del ruido dividida por 1 − 0,6² = 0,64, es decir, 1,5625 veces la varianza del ruido, siempre que el proceso sea estacionario.

### Pregunta 17

Una simulación de 100.000 caminatas da 0,299 para una probabilidad teórica de 0,3. ¿Es una contradicción? ¿Qué conclusión sacas?

**Respuesta**: no. Una simulación da una estimación con error de muestreo, y con 100.000 repeticiones se espera una desviación de unas milésimas. Con otra semilla saldría otro valor cercano. La simulación comprueba la teoría, pero no la demuestra, y conviene repetirla para ver la dispersión.

<!-- pie:inicio -->
---

<div align="center">

**[← B25 Regresión y causalidad](../B25/README.md) · [↩ Volver a la guía del bloque B26](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B27 Teoremas límite →](../B27/README.md)**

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
