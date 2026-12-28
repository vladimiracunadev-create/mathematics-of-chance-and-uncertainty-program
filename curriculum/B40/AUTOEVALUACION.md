<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B40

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

**[← B39 Investigadores de deportes e hípica](../B39/README.md) · [↩ Volver a la guía del bloque B40](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B41 Loterías: diseño →](../B41/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B40](../../assets/diagramas/paginas/curriculum_b40_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los casos son ficticios o simulados y el modelo es una ruleta europea con apuesta a color: ganar tiene probabilidad de 18/37 y perder de 19/37.

### Pregunta 1

¿Cuál es la expectativa por unidad apostada a color en ese modelo y qué ocurre si se apuestan ocho unidades?

**Respuesta**: la expectativa es 18/37 por 1 más 19/37 por menos 1, es decir menos 1/37, unas menos 0,027 unidades. Con ocho unidades se multiplica por ocho: unas menos 0,216, que sigue siendo negativa. Un multiplicador positivo no cambia el signo. Verificación: `Fraction(18,37) - Fraction(19,37)` da `-1/37`.

### Pregunta 2

En una martingala de doblar, ¿cuánto se ha perdido tras cinco derrotas seguidas y cuánto vale la siguiente apuesta?

**Respuesta**: se ha perdido 1 + 2 + 4 + 8 + 16 = 31 unidades y la siguiente apuesta es 32. Si esa gana, se cobran 32 y el balance del ciclo es 32 menos 31, igual a 1. En general, tras k derrotas se han perdido 2^k − 1.

### Pregunta 3

Con un capital de 1.000 unidades, ¿puede una martingala que parte de una unidad seguir tras nueve derrotas seguidas? ¿Y tras diez?

**Respuesta**: tras nueve derrotas se han perdido 511 y la siguiente apuesta es 512; juntas suman 1.023, que supera 1.000, así que no se puede hacer esa apuesta. Quien no puede apostar 512 queda con un saldo de 489. Verificación: `2**9 - 1` da 511 y `2**9` da 512.

### Pregunta 4

Si el capital solo permite siete derrotas seguidas, calcula la probabilidad de un ciclo malo y el balance esperado del ciclo.

**Respuesta**: la probabilidad de siete derrotas seguidas es (19/37) elevado a 7, igual a 0,009416. La pérdida en ese caso es 127. El ciclo bueno, con probabilidad 0,990584, gana 1. El balance esperado es 0,990584 menos 0,009416 por 127, que da menos 0,2052. Verificación con fracciones exactas: `(1-q**7) - q**7*127`, con `q = Fraction(19,37)`, da `-0.2052...`.

### Pregunta 5

En una simulación de una martingala, la mayoría de las trayectorias terminó con más capital del inicial, pero el promedio quedó por debajo. ¿Cómo es posible?

**Respuesta**: porque la distribución es asimétrica: muchas ganancias pequeñas y pocas pérdidas muy grandes. En la simulación de 20.000 trayectorias (semilla 40, capital 1.000, límite de mesa 500, 500 rondas), el 54,8 % terminó por encima del capital inicial, pero la media fue de 951,6. Las pocas pérdidas enormes arrastran el promedio. Por eso hay que mirar la forma de la distribución y no solo la frecuencia de victorias.

### Pregunta 6

La progresión de Fibonacci crece más despacio que doblar. ¿Eso la vuelve segura? Calcula lo perdido tras diez derrotas seguidas.

**Respuesta**: no. Que crezca más despacio solo retrasa el problema. Las apuestas son 1, 1, 2, 3, 5, 8, 13, 21, 34 y 55 y suman 143, y la siguiente sería 89. Sigue sin haber tope y no cambia el signo de la expectativa. Verificación: se suma la lista y da 143.

### Pregunta 7

Con la lista 1, 2, 3 de Labouchère, se pierde la primera apuesta y luego se ganan dos. ¿Cuál es el balance y qué lista queda?

**Respuesta**: la primera apuesta es 1 + 3 = 4 y se pierde; la lista pasa a 1, 2, 3, 4. La siguiente apuesta es 1 + 4 = 5 y se gana; se tachan los extremos y queda 2, 3. La siguiente es 2 + 3 = 5 y se gana: la lista queda vacía. El balance es menos 4 más 5 más 5, igual a 6, que es la suma de la lista inicial. El plan alcanza su objetivo solo si completa la lista, y esa es la parte que no está garantizada.

### Pregunta 8

Tras cinco caras seguidas en una moneda justa, ¿es más probable cruz? ¿Qué dice la simulación?

**Respuesta**: no. Las tiradas son independientes y la probabilidad de cara sigue siendo un medio. En una simulación de dos millones de lanzamientos (semilla 43) se hallaron 62.387 casos de cinco caras seguidas y en el 50,07 % de ellos salió cara. Pensar que «toca» cruz es la falacia del jugador.

### Pregunta 9

En cien lanzamientos de una moneda justa, ¿es raro ver una racha de seis resultados iguales?

**Respuesta**: no. La probabilidad de al menos una racha de seis o más iguales (de cualquier lado) es 0,807. Para siete es 0,542 y para ocho es 0,315. Una simulación de 20.000 secuencias dio 0,806. Una secuencia sin rachas largas es más sospechosa que una con ellas.

### Pregunta 10

Mil personas ficticias lanzan una moneda justa diez veces. ¿Cuántas acertarán las diez en promedio y cuál es la probabilidad de que haya al menos una?

**Respuesta**: cada una acierta las diez con probabilidad de 1/1.024. El número esperado es 1.000/1.024 = 0,977. La probabilidad de al menos una es 1 − (1 − 1/1.024) elevado a 1.000, igual a 0,6236. Anunciar a la ganadora y callar a las demás es sesgo de supervivencia. Verificación: `1 - (1 - 1/1024)**1000`.

### Pregunta 11

Se evalúan cien estrategias sin ventaja con un umbral del 5 %. ¿Cuántos falsos positivos se esperan y cuál es la probabilidad de al menos uno? ¿Qué pasa con un umbral corregido de 0,05/100?

**Respuesta**: se esperan 100 por 0,05 = 5 falsos positivos. La probabilidad de al menos uno es 1 − 0,95 elevado a 100, igual a 0,9941. Con el umbral de 0,0005, la probabilidad de no tener ningún falso positivo es (1 − 0,0005) elevado a 100, igual a 0,9512. El costo de la corrección es una menor sensibilidad ante ventajas pequeñas.

### Pregunta 12

Cincuenta sistemas sin ventaja juegan treinta rondas. ¿Por qué el mejor parece extraordinario?

**Respuesta**: porque el máximo de muchos valores está por encima del promedio incluso sin ventaja. La probabilidad de que un sistema concreto acierte 21 o más de 30 es 0,0214, pero la de que al menos uno de cincuenta lo haga es 0,6607. En la simulación (semilla 7), el mejor acertó en promedio 21,08 veces, frente a 15 esperadas. Presentar solo al mejor es sesgo de selección.

### Pregunta 13

Un resultado nulo, ¿es un fracaso? ¿Por qué importa publicarlo?

**Respuesta**: no es un fracaso: es información. Si solo se publican los hallazgos llamativos, la literatura aparenta apoyo a ideas que no tienen efecto. Con cien equipos y un umbral del 5 %, unos cinco «encontrarán» algo por azar; si solo ellos publican, nadie ve los noventa y cinco resultados nulos. Publicar los nulos corrige la imagen.

### Pregunta 14

¿Qué diferencia hay entre una martingala matemática y el sistema de doblar apuestas?

**Respuesta**: una martingala matemática es un proceso cuyo valor esperado futuro, dado el pasado, es el valor presente: modela un juego justo. El sistema de doblar es una regla de apuestas que comparte el nombre. En un juego con ventaja de la casa, el capital no es una martingala matemática sino que tiende a bajar. Usar la palabra del rigor para vender una regla de apuestas es una confusión común.

### Pregunta 15

Un folleto dice: «Gana siempre con este método. Resultados comprobados». Escribe cuatro preguntas para revisarlo.

**Respuesta**: algunas válidas: ¿cuántas personas o simulaciones respaldan el resultado y cuántas fracasaron? ¿Qué periodo y capital se usaron y qué límites se supusieron? ¿Los datos de evaluación eran independientes de los usados para diseñar el método? ¿Cuántos métodos se probaron antes de este? ¿Quién se beneficia si se cree? Si el folleto no responde, la afirmación está sin evidencia: no se concluye que sea falsa, sino que no está probada.

<!-- pie:inicio -->
---

<div align="center">

**[← B39 Investigadores de deportes e hípica](../B39/README.md) · [↩ Volver a la guía del bloque B40](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B41 Loterías: diseño →](../B41/README.md)**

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
