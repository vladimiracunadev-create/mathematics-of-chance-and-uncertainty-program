<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B27

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1435 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1435-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B26 Procesos estocásticos](../B26/README.md) · [↩ Volver a la guía del bloque B27](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B28 Caos y dinámica →](../B28/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B27](../../assets/diagramas/paginas/curriculum_b27_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Ordena de más fuerte a más débil los cuatro modos de convergencia y di cuál es la excepción útil a que las flechas no se invierten.

**Respuesta**: la casi segura y la convergencia en Lp son las más fuertes y ambas implican la convergencia en probabilidad, que a su vez implica la convergencia en distribución. Ninguna flecha se invierte en general. La excepción útil: si el límite es una constante, la convergencia en distribución implica la convergencia en probabilidad, porque la distribución de una constante es un salto y fuerza a la variable a concentrarse allí.

### Pregunta 2

Un grupo ficticio tiene ingreso medio 100 y nadie gana menos de cero. Acota la proporción que gana 500 o más.

**Respuesta**: por Markov, la proporción es como mucho 100/500 = 0,2, es decir, una de cada cinco. Es una cota, no una estimación: la proporción real puede ser mucho menor. Verificación: `100/500` da 0.2.

### Pregunta 3

Con cien lanzamientos de una moneda justa, acota con Chebyshev la probabilidad de alejarse 10 o más de 50 caras y compárala con el valor exacto.

**Respuesta**: la varianza es 100·0,5·0,5 = 25, y Chebyshev da 25/10² = 0,25. El valor exacto de P(|X−50| ≥ 10) es 0,0569. La cota es correcta pero unas cuatro veces mayor que lo exacto. Verificación: la suma de las probabilidades binomiales con |k−50| ≥ 10 da 0,05689.

### Pregunta 4

Calcula la cota de Hoeffding para la probabilidad de que el promedio de cien lanzamientos supere 0,5 en 0,1 o más.

**Respuesta**: con variables en [0,1] y n = 100, la cota de un lado es e^(−2·100·0,1²) = e^(−2) = 0,1353. Para las dos colas se duplicaría, 0,2707. Verificación: `exp(-2)` da 0,1353.

### Pregunta 5

¿Cuántas observaciones exige cada método para estimar una proporción con margen 0,05 y confianza 95 %, en el peor caso p = 0,5? Compara Chebyshev, Hoeffding y la normal.

**Respuesta**: Chebyshev: n ≥ 0,25/(0,05²·0,05) = 2.000. Hoeffding a dos colas: n ≥ ln(40)/(2·0,05²) = 737,8, o sea 738. Normal: n ≥ (1,96·0,5/0,05)² = 384,16, o sea 385. Las dos primeras son garantías exactas para cualquier n; la tercera es una aproximación. Verificación: los tres cálculos se hicieron con Python y dan 2000,0, 737,78 y 384,16.

### Pregunta 6

Explica la diferencia entre la ley débil y la ley fuerte con un ejemplo.

**Respuesta**: la débil afirma que, para cada margen fijo, la probabilidad de que el promedio de n tiradas esté lejos de la esperanza tiende a cero. La fuerte afirma que, con probabilidad uno, la sucesión completa de promedios converge a la esperanza. Con un dado, la débil dice que el promedio de cien mil tiradas casi seguro queda cerca de 3,5; la fuerte dice que una historia infinita de tiradas acaba pegada a 3,5. La fuerte implica la débil, pero no al revés en general.

### Pregunta 7

Con 40 lanzamientos de una moneda justa, aproxima P(X ≤ 17) con la normal, con y sin corrección de continuidad, y compara con el exacto.

**Respuesta**: media 20, varianza 10, desviación típica 3,1623. Exacto: 0,2148. Sin corrección: z = (17−20)/3,1623 = −0,9487 y la probabilidad acumulada es 0,1714. Con corrección: z = (17,5−20)/3,1623 = −0,7906, probabilidad 0,2146. La corrección reduce el error de 0,0434 a 0,0002. Verificación: Python con `comb` y la función de error `erf`.

### Pregunta 8

Observaciones exponenciales con media 2 y n = 100. Usa el método delta para la desviación típica aproximada de log(X̄).

**Respuesta**: g(x) = log x, g′(2) = 0,5 y σ = 2. La desviación típica aproximada es |g′(μ)|·σ/√n = 0,5·2/10 = 0,1. Una simulación con 20.000 réplicas dio 0,0998. Verificación: se comprobó con `random.expovariate`.

### Pregunta 9

¿Por qué el promedio de variables de Cauchy no obedece la ley de los grandes números?

**Respuesta**: porque la distribución de Cauchy no tiene esperanza finita, así que falla la hipótesis clave. Además, el promedio de n variables de Cauchy independientes tiene la misma distribución que una sola, por lo que promediar no reduce la dispersión. En una simulación, los promedios acumulados fueron −2,08 (n=10), 0,15 (100), −3,63 (1.000), −0,26 (10.000) y −1,69 (100.000): no se estabilizan.

### Pregunta 10

Sea Aₙ un suceso con probabilidad 1/n². ¿Ocurren infinitos? ¿Y si la probabilidad es 1/n y los sucesos son independientes?

**Respuesta**: con 1/n² la suma converge a π²/6 ≈ 1,6449, y por el primer lema de Borel-Cantelli, con probabilidad uno solo ocurren finitos. Con 1/n la suma diverge y, con independencia, el segundo lema da que con probabilidad uno ocurren infinitos. Sin independencia, el segundo lema no se aplica. Verificación: la suma de los primeros 100.000 términos de 1/k² da 1,64492.

### Pregunta 11

Con un dado justo, comprueba la desigualdad de Jensen para la función cuadrado e interpreta la diferencia.

**Respuesta**: E[X²] = 91/6 ≈ 15,1667 y (E[X])² = 12,25. La diferencia 2,9167 es la varianza del dado, 35/12. Jensen dice que para una función convexa E[g(X)] ≥ g(E[X]); aquí, la diferencia es justo Var(X) ≥ 0.

### Pregunta 12

Un estimador puede ser sesgado y consistente a la vez. Da un ejemplo y explica por qué.

**Respuesta**: el estimador de la varianza que divide entre n en lugar de n−1 tiene esperanza (n−1)/n por la varianza, así que es sesgado, pero el sesgo tiende a cero y el estimador converge en probabilidad a la varianza. Consistencia habla del límite; sesgo, de la esperanza para cada n. Son propiedades distintas.

### Pregunta 13

¿Qué dice la cota de Berry-Esseen y para qué sirve?

**Respuesta**: acota la máxima distancia entre la función de distribución del promedio estandarizado y la de la normal estándar por una constante multiplicada por el momento absoluto de tercer orden, dividido por σ³ y por √n. Sirve para saber cuán buena es la aproximación del teorema central con n finito. En cien lanzamientos de moneda, la distancia real fue 0,0398 y la cota, con una constante menor que 0,5 (valor que debe verificarse en una fuente), ronda 0,047.

<!-- pie:inicio -->
---

<div align="center">

**[← B26 Procesos estocásticos](../B26/README.md) · [↩ Volver a la guía del bloque B27](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B28 Caos y dinámica →](../B28/README.md)**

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
