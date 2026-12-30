<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B43

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2177 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2177-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B42 Loterías de Chile](../B42/README.md) · [↩ Volver a la guía del bloque B43](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B44 Loterías de Europa →](../B44/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B43](../../assets/diagramas/paginas/curriculum_b43_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Los diseños, precios, tasas y reglas de las preguntas son ficticios; las verificaciones numéricas se comprobaron con Python. Ninguna respuesta afirma datos de una jurisdicción real.

### Pregunta 1

¿Por qué la justificación del bloque dice que «no basta una ficha por país»?

**Respuesta**: porque en América muchos países reparten la autoridad entre niveles (nacional, estatal, provincial, local), entre operadores distintos y entre canales de venta diferentes. Una sola ficha nacional mezclaría capas y ocultaría diferencias que cambian las reglas, el operador o la protección del ganador. La unidad de análisis correcta es la jurisdicción y la capa.

### Pregunta 2

Un juego ficticio elige cinco números entre cincuenta y una bola extra entre veinte. ¿Cuántas combinaciones tiene?

**Respuesta**: C(50, 5) = 2.118.760 formas de elegir los cinco números, y se multiplican por las 20 posibilidades de la bola extra: 42.375.200. Verificación: `comb(50, 5) * 20` devuelve 42375200.

### Pregunta 3

Si en el juego de la pregunta 2 se agranda la bola extra de 20 a 40 posibilidades, ¿cuántas veces disminuye la probabilidad del premio mayor?

**Respuesta**: el total de combinaciones se multiplica por 40/20 = 2, así que la probabilidad del premio mayor se divide entre 2. Solo cambió una urna, pero la probabilidad total depende del producto de ambas. Verificación: `comb(50,5)*40 / (comb(50,5)*20)` da 2.0.

### Pregunta 4

En un juego ficticio de seis números entre cuarenta y nueve, ¿cuál es la probabilidad de acertar exactamente tres?

**Respuesta**: casos favorables C(6,3)·C(43,3) = 20·12.341 = 246.820. El total es C(49,6) = 13.983.816. La probabilidad es 246.820/13.983.816, aproximadamente 0,01765, es decir, cerca del 1,77 %. Verificación: `comb(6,3)*comb(43,3)` da 246820 y la división da 0.01765.

### Pregunta 5

Un número ha salido en los últimos veinte sorteos de un juego uniforme e independiente. ¿Es más probable que salga en el siguiente?

**Respuesta**: no. En un sorteo uniforme e independiente, el mecanismo no recuerda los resultados anteriores, así que la probabilidad del siguiente sorteo no cambia. Pensar lo contrario es la falacia del jugador. Tampoco la inteligencia artificial ni la computación cuántica pueden predecir un sorteo genuinamente aleatorio.

### Pregunta 6

Con un juego de 136.537.800 combinaciones, se venden 50 millones de apuestas elegidas al azar. Estima la probabilidad de que un billete ganador del premio mayor no tenga que compartirlo.

**Respuesta**: se usa el modelo de Poisson con λ = S/N = 50.000.000/136.537.800 ≈ 0,366. La probabilidad de que no haya otro billete ganador es e^(−λ) ≈ 0,693, es decir, cerca del 69 %. Verificación: `math.exp(-50_000_000/136_537_800)` devuelve 0.6934. Límite: el modelo supone elecciones al azar; en la práctica la gente elige patrones y el reparto real puede ser distinto.

### Pregunta 7

Un premio anunciado de 100.000.000 se paga en 30 cuotas iguales al final de cada año. Con una tasa de descuento hipotética del 4 %, ¿qué fracción del anunciado vale hoy?

**Respuesta**: cada cuota es 3.333.333,33. El valor presente es c·(1 − 1,04^(−30))/0,04 ≈ 57.640.111, es decir, cerca del 57,6 % del monto anunciado. La tasa es de ejemplo: con otra tasa el resultado cambia, y ninguna jurisdicción real está representada. Verificación: `c*(1-(1.04)**-30)/0.04`.

### Pregunta 8

Un premio ficticio de 100.000.000 sufre una retención ficticia del 25 % y otra del 5 % aplicadas ambas sobre el monto bruto. ¿Cuánto queda y por qué esta cuenta no debe copiarse como cifra real?

**Respuesta**: se descuenta 25 % + 5 % = 30 % del bruto, quedan 70.000.000. La cuenta ilustra la mecánica de pasar de un bruto a un neto, pero las tasas son inventadas. En la realidad la fiscalidad depende de la jurisdicción, del tipo de premio y de la fecha, y se estudia con fuente primaria en B102. Nadie debe tomar esta cifra como orientación tributaria.

### Pregunta 9

Compara el precio final de cuatro apuestas con una apuesta nominal de 1,00: canal A sin comisión, canal B con comisión de 0,10 por apuesta. ¿Qué otras dimensiones faltan para comparar canales?

**Respuesta**: canal A cuesta 4,00 y canal B cuesta 4 × 1,10 = 4,40, una diferencia de 0,40 (10 %). Faltan dimensiones como las reglas de reclamo, la protección de datos, la disponibilidad y las garantías en caso de error. El precio es un dato; la comparación completa exige más campos. No es una recomendación de comprar por ningún canal.

### Pregunta 10

La cita ficticia dice: «El operador pagará los premios dentro del plazo que fije el reglamento». ¿Qué puedes afirmar y qué no?

**Respuesta**: puedes afirmar que la norma obliga al operador a pagar dentro de un plazo y que ese plazo lo fija otro texto, el reglamento. No puedes afirmar cuántos días son ni qué sanción hay, porque esos datos no están en la cita. El hueco se llena consultando el reglamento citado, en su versión vigente y con fecha de consulta.

### Pregunta 11

Una ley nueva se publicó en un año y las ventas subieron cuatro años después. ¿Puedes escribir «las ventas subieron a causa de la ley»?

**Respuesta**: no, salvo que exista un documento de la época o un estudio que vincule expresamente la ley con el aumento. Lo correcto es escribir «las ventas subieron después de la ley» y enumerar explicaciones alternativas, como cambios de precio, de canal o de la economía. Eso es pasar del nivel de hecho fechado al de correlación, sin saltar al de causalidad documentada.

### Pregunta 12

De 40 celdas de una tabla comparativa, 26 tienen fuente primaria, 9 secundaria y 5 están «por verificar». ¿Sobre cuántas celdas se debe comparar y por qué?

**Respuesta**: sobre las 26 con fuente primaria, el 65 % de la tabla. Las 9 de fuente secundaria son pistas y las 5 vacías no pueden usarse. Declarar que la comparación cubre el 65 % es más honesto que rellenar el resto con suposiciones. Verificación: 26 + 9 + 5 = 40 y 26/40 = 0,65.

### Pregunta 13

Estudias cinco jurisdicciones elegidas de una región con quince. ¿Qué puedes concluir sobre las otras diez?

**Respuesta**: nada con la misma seguridad. La conclusión vale para la muestra estudiada, y su alcance depende del criterio con que se eligió. Se debe declarar ese criterio y decir expresamente qué no se puede afirmar sobre las diez restantes. Generalizar a toda la región sería un error de muestreo.

<!-- pie:inicio -->
---

<div align="center">

**[← B42 Loterías de Chile](../B42/README.md) · [↩ Volver a la guía del bloque B43](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B44 Loterías de Europa →](../B44/README.md)**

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
