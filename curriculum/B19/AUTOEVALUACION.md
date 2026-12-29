<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B19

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

**[← B18 Variables aleatorias](../B18/README.md) · [↩ Volver a la guía del bloque B19](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B20 Distribuciones continuas →](../B20/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B19](../../assets/diagramas/paginas/curriculum_b19_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora cuando sea posible, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Una máquina produce piezas que salen defectuosas con probabilidad 0,3, de forma independiente. Se examinan diez. ¿Cuál es la probabilidad de exactamente tres defectuosas, y cuáles son la media y la varianza?

**Respuesta**: es una binomial con n = 10 y p = 0,3. La probabilidad es C(10,3)·0,3³·0,7⁷ = 120·0,027·0,0823543 = 0,2668. La media es np = 3 y la varianza es np(1−p) = 2,1. Verificación: la suma de los términos de k = 0 a 3 da 0,6496 para «como máximo tres».

### Pregunta 2

Un dado justo se tira hasta que sale un seis. ¿Cuál es la probabilidad de que el primer seis aparezca en la cuarta tirada? ¿Cuántas tiradas se esperan?

**Respuesta**: hay que fallar tres veces y acertar una: (5/6)³·(1/6) = 125/1296 = 0,0965. La media de la geométrica es 1/p = 6 tiradas. Verificación: `Fraction(125, 1296)` coincide con (5/6)³/6.

### Pregunta 3

Con el mismo dado, ya llevas 4 tiradas sin seis. ¿Cuál es la probabilidad de necesitar más de 10 tiradas en total? Compárala con la probabilidad de necesitar más de 6 tiradas desde el principio.

**Respuesta**: P(más de 10 | más de 4) = (5/6)¹⁰/(5/6)⁴ = 0,1615/0,4823 = 0,3349. Y P(más de 6) = (5/6)⁶ = 0,3349. Son iguales porque la geométrica no tiene memoria: los fallos pasados no cambian lo que falta. Pensar que el seis «ya toca» es la falacia del jugador.

### Pregunta 4

Un lote ficticio tiene 20 piezas, 4 defectuosas. Se extraen 5 sin reposición. ¿Probabilidad de exactamente 1 defectuosa? ¿Qué daría una binomial equivocada?

**Respuesta**: es hipergeométrica: C(4,1)·C(16,4)/C(20,5) = 4·1820/15504 = 455/969 = 0,4696. Una binomial con n = 5 y p = 0,2 daría 0,4096. La diferencia aparece porque, al no devolver, las extracciones no son independientes. La media es 5·4/20 = 1 en ambos casos.

### Pregunta 5

En una centralita ficticia llegan en promedio 3 llamadas por minuto. Con Poisson, ¿cuál es la probabilidad de un minuto sin llamadas y la de cinco o más?

**Respuesta**: P(0) = e⁻³ = 0,0498. Para cinco o más se resta de 1 la suma de P(0) a P(4): resulta 0,1847. La media y la varianza son ambas 3. Verificación con `exp` y `factorial` de Python.

### Pregunta 6

Compara la binomial con n = 200 y p = 0,01 con una Poisson de λ = 2 en el valor 2. ¿Es buena la aproximación? ¿Por qué se justifica?

**Respuesta**: la binomial da 0,2720 y la Poisson, 0,2707. La diferencia está en el tercer decimal. Se justifica porque n es grande, p es pequeña y np = 2 es moderado, que es la situación en la que la binomial converge a Poisson. Con n = 5 y p = 0,2 la aproximación sería pobre.

### Pregunta 7

Se lanza una moneda justa hasta obtener tres caras. ¿Probabilidad de necesitar exactamente seis lanzamientos? ¿Cuántos se esperan?

**Respuesta**: binomial negativa con r = 3 y p = 0,5. El sexto lanzamiento es cara y en los cinco anteriores hay dos caras: C(5,2)·0,5³·0,5³ = 10/64 = 0,15625. La media es r/p = 6 lanzamientos.

### Pregunta 8

¿De cuántas maneras puede sumar 7 con dos dados, y qué probabilidad tiene? ¿Qué operación explica el resultado?

**Respuesta**: hay 6 pares de 36: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1). La probabilidad es 6/36 = 0,1667. La operación es la convolución: se suman todos los pares de valores que dan el total. La lista completa de casos para las sumas de 2 a 12 es 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1.

### Pregunta 9

Tres intentos tienen probabilidades de éxito 0,1, 0,5 y 0,9. Calcula la distribución del número de éxitos y su varianza. Compárala con una binomial n = 3, p = 0,5.

**Respuesta**: con la recurrencia, las probabilidades de 0, 1, 2 y 3 éxitos son 0,045, 0,455, 0,455 y 0,045. La media es 1,5 y la varianza es 0,09+0,25+0,09 = 0,43. La binomial con n = 3 y p = 0,5 tiene la misma media pero varianza 0,75. Los ensayos heterogéneos reducen la dispersión respecto a usar la probabilidad media.

### Pregunta 10

El 70 % de una población tiene probabilidad de éxito 0,2 y el 30 % tiene 0,8. ¿Cuál es la probabilidad global de éxito en un intento? ¿Y la de dos éxitos seguidos del mismo individuo? ¿Por qué no es 0,38²?

**Respuesta**: la probabilidad global es 0,7·0,2+0,3·0,8 = 0,38. La de dos éxitos del mismo individuo es 0,7·0,04+0,3·0,64 = 0,22, no 0,38² = 0,1444. Los dos intentos comparten el subgrupo, así que no son independientes en la población mezclada. Una mezcla no es una binomial con la media promedio.

### Pregunta 11

Una variable es 30 % de ceros estructurales y, en el 70 % restante, sigue una Poisson de media 2. ¿Cuál es P(X = 0)? Si solo observas valores positivos de una Poisson de media 2, ¿cuál es P(X = 1)?

**Respuesta**: P(X = 0) = 0,3 + 0,7·e⁻² = 0,3 + 0,7·0,1353 = 0,3947, frente a 0,1353 de una Poisson pura. En la Poisson truncada en cero, P(X = 1) = 0,2707/(1−0,1353) = 0,3130. Hay que renormalizar: al quitar el cero, las demás probabilidades se dividen entre lo que queda.

### Pregunta 12

Lanzas un dado seis veces. ¿Cuál es la probabilidad de que cada cara salga exactamente una vez? ¿Y la de un reparto 5-3-2 en diez intentos con probabilidades 0,5, 0,3 y 0,2?

**Respuesta**: es multinomial. Para el dado, 6!/(1!)⁶·(1/6)⁶ = 720/46656 = 0,0154. Para el segundo caso, 10!/(5!·3!·2!)·0,5⁵·0,3³·0,2² = 2520·0,03125·0,027·0,04 = 0,0851.

### Pregunta 13

Explica con tus palabras por qué la media de un conteo puede calcularse con indicadores aunque los intentos no sean independientes, y qué parte sí exige independencia.

**Respuesta**: la esperanza de una suma es la suma de las esperanzas, sin necesitar independencia. Si el conteo es la suma de indicadores, su media es la suma de las probabilidades de cada suceso. En cambio, la varianza de la suma solo es la suma de las varianzas cuando las variables no se influyen entre sí. Con dependencia aparecen términos adicionales que miden cómo varían juntas.

### Pregunta 14

Una muestra de datos de conteos tiene media 3 y varianza 9. ¿Qué te sugiere sobre un modelo de Poisson y qué alternativas considerarías?

**Respuesta**: una Poisson tiene varianza igual a la media, así que una varianza triple indica sobredispersión: hay agrupación o heterogeneidad que el modelo no recoge. Se pueden considerar una mezcla de subgrupos, una binomial negativa o un modelo con exceso de ceros, y comprobar con frecuencias observadas frente a esperadas. Un buen ajuste no probaría el mecanismo, solo la compatibilidad.

<!-- pie:inicio -->
---

<div align="center">

**[← B18 Variables aleatorias](../B18/README.md) · [↩ Volver a la guía del bloque B19](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B20 Distribuciones continuas →](../B20/README.md)**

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
