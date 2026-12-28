<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B18

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1177 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1177-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B17 Probabilidad condicional](../B17/README.md) · [↩ Volver a la guía del bloque B18](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B19 Distribuciones discretas →](../B19/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B18](../../assets/diagramas/paginas/curriculum_b18_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los datos son ficticios y de ejercicio.

### Pregunta 1

Se lanzan dos monedas justas y X es el número de caras. Escribe la función de masa de X y su esperanza.

**Respuesta**: X vale 0, 1 o 2 con probabilidades 1/4, 1/2 y 1/4, porque de los cuatro resultados igualmente probables uno da cero caras, dos dan una y uno da dos. La esperanza es 0·1/4 + 1·1/2 + 2·1/4 = 1. Verificación: `sum(k*p for k,p in {0:.25,1:.5,2:.25}.items())` da 1.0.

### Pregunta 2

¿Por qué se dice que una variable aleatoria es una función y no un número? Pon un ejemplo con dos dados.

**Respuesta**: porque asigna un número a cada resultado del experimento, y el azar está en cuál resultado ocurre, no en la regla. Con dos dados, la regla «suma» manda el par (3, 5) al número 8 siempre. Sobre el mismo experimento se pueden definir otras variables, como el máximo, que manda el par (3, 5) al 5.

### Pregunta 3

Para la suma de dos dados, calcula la probabilidad de que sea menor o igual que 7 y la de que esté estrictamente entre 4 y 9.

**Respuesta**: la acumulada en 7 vale 21/36 = 7/12 ≈ 0,5833. Estrictamente entre 4 y 9 son los valores 5, 6, 7 y 8: 4+5+6+5 = 20 casos de 36, es decir, 5/9 ≈ 0,5556. Con la acumulada, F(8) − F(4) = 26/36 − 6/36 = 20/36. Verificación: se cuentan los pares con `itertools.product` y se obtiene 21 y 20.

### Pregunta 4

Sea f(x) = 2x en el intervalo [0, 1] y 0 fuera. Comprueba que es una densidad, halla su acumulada y calcula P(X ≤ 0,5).

**Respuesta**: el área bajo la recta es la de un triángulo de base 1 y altura 2, que vale 1, y f nunca es negativa. La acumulada es F(x) = x² en [0, 1], 0 a la izquierda y 1 a la derecha. Entonces P(X ≤ 0,5) = 0,25. Verificación: la integral de 2x de 0 a 0,5 es 0,5² = 0,25.

### Pregunta 5

¿Puede una densidad valer más que 1? ¿Y una probabilidad?

**Respuesta**: una densidad sí puede valer más que 1, porque lo que debe sumar 1 es su área, no su altura. La uniforme en [0, 1/4] vale 4 en todo su soporte y su área es 4·1/4 = 1. Una probabilidad nunca puede superar 1. La densidad se convierte en probabilidad solo al multiplicarla por una anchura, es decir, al integrar.

### Pregunta 6

Calcula la esperanza y la varianza de un dado justo, y de Y = 3X + 2.

**Respuesta**: E(X) = 7/2 y E(X²) = 91/6, así que Var(X) = 91/6 − 49/4 = 35/12 ≈ 2,9167. Para Y = 3X + 2, la esperanza es 3·7/2 + 2 = 25/2 = 12,5 y la varianza es 3²·35/12 = 105/4 = 26,25; sumar 2 no cambia la dispersión. Verificación con `Fraction`: `91/6 - 49/4` da 35/12 y `9*Fraction(35,12)` da 105/4.

### Pregunta 7

Con la densidad f(x) = 2x en [0, 1], halla la esperanza, la varianza y la mediana. ¿Qué relación hay entre la mediana y la esperanza, y por qué?

**Respuesta**: E(X) = ∫ x·2x dx = 2/3 ≈ 0,6667. E(X²) = ∫ 2x³ dx = 1/2, luego Var(X) = 1/2 − 4/9 = 1/18 ≈ 0,0556. La mediana cumple x² = 1/2, es decir, x = √(1/2) ≈ 0,7071. La mediana supera a la esperanza porque la cola larga está a la izquierda, y esa cola arrastra la media hacia abajo. Verificación: `math.sqrt(0.5)` da 0,7071 y 1/18 da 0,0556.

### Pregunta 8

Una variable X vale −1, 0 o 1 con probabilidad 1/3 cada una. Halla la distribución de Y = X² y comprueba que E(Y) puede obtenerse de dos maneras.

**Respuesta**: Y vale 0 con probabilidad 1/3 y vale 1 con probabilidad 2/3, porque −1 y 1 se reúnen en el mismo valor. Su esperanza es 2/3 si se usa la distribución de Y. Si se promedia g(x) = x² sobre X, da (1 + 0 + 1)/3 = 2/3, el mismo resultado, sin construir la distribución de Y.

### Pregunta 9

Dada la tabla conjunta P(0,0) = 0,1, P(0,1) = 0,2, P(1,0) = 0,3 y P(1,1) = 0,4, halla las marginales, P(Y = 1 | X = 1) y decide si X e Y son independientes.

**Respuesta**: la marginal de X es 0,3 para el valor 0 y 0,7 para el 1; la de Y es 0,4 para el 0 y 0,6 para el 1. P(Y = 1 | X = 1) = 0,4/0,7 = 4/7 ≈ 0,5714, que no coincide con P(Y = 1) = 0,6. Tampoco son independientes porque P(0,0) = 0,1 pero 0,3·0,4 = 0,12. Verificación: `Fraction(4,10)/Fraction(7,10)` da 4/7.

### Pregunta 10

Para la tabla de la pregunta 9, calcula la covarianza, la correlación y la varianza de X + Y. Comprueba la varianza de la suma por dos caminos.

**Respuesta**: E(X) = 0,7, E(Y) = 0,6 y E(XY) = 0,4, así que Cov = 0,4 − 0,42 = −0,02. Las varianzas son 0,21 y 0,24, y la correlación es −0,02/√(0,21·0,24) ≈ −0,0891. Por la fórmula, Var(X + Y) = 0,21 + 0,24 + 2·(−0,02) = 0,41. Directamente, X + Y vale 0, 1 o 2 con 0,1, 0,5 y 0,4, con esperanza 1,3 y varianza 0,41. Los dos caminos coinciden.

### Pregunta 11

Sea X igual a −1, 0 o 1 con la misma probabilidad e Y = X². Calcula Cov(X, Y) y explica si son independientes.

**Respuesta**: E(X) = 0 y E(XY) = E(X³) = 0, así que Cov(X, Y) = 0. Sin embargo, no son independientes: P(Y = 0) = 1/3, pero P(Y = 0 | X = 0) = 1. La covarianza solo mide la parte lineal, y la relación aquí es una parábola simétrica que se compensa. Moraleja: correlación cero no implica independencia.

### Pregunta 12

Con un dado, compara E(X²) con (E X)² y E(√X) con √(E X). ¿Qué dice Jensen?

**Respuesta**: E(X²) = 91/6 ≈ 15,1667 y (E X)² = 12,25, así que el primero es mayor; x² es convexa y la diferencia, 35/12, es la varianza. Con la raíz, E(√X) ≈ 1,8053 y √3,5 ≈ 1,8708, así que el primero es menor; √x es cóncava. Verificación: `sum(math.sqrt(k) for k in range(1,7))/6` da 1,8053.

### Pregunta 13

En el juego de San Petersburgo se lanza una moneda justa hasta que sale cara y se paga 2^k si sale en el lanzamiento k. ¿Cuál es la esperanza del pago? ¿Y si el juego se corta tras n lanzamientos?

**Respuesta**: la cara sale por primera vez en el lanzamiento k con probabilidad 1/2^k, así que cada término de la esperanza vale 2^k · 1/2^k = 1. La suma de infinitos unos diverge: la esperanza es infinita. Si el juego se corta tras n lanzamientos, la esperanza vale n, que crece sin tope. Por eso los promedios de muchas partidas simuladas no se estabilizan.

### Pregunta 14

¿Qué diferencia hay entre la función generadora de momentos y la función característica, y por qué la segunda se usa con variables como la de Cauchy?

**Respuesta**: la generadora es E(e^{tX}) y puede no existir en ningún entorno del cero si la cola es pesada. La característica es E(e^{itX}), con i la unidad imaginaria; como el módulo de e^{itX} vale siempre 1, la esperanza existe para toda variable. La variable de Cauchy no tiene esperanza ni generadora, pero su función característica existe y vale e^{−|t|} en su versión estándar.

<!-- pie:inicio -->
---

<div align="center">

**[← B17 Probabilidad condicional](../B17/README.md) · [↩ Volver a la guía del bloque B18](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B19 Distribuciones discretas →](../B19/README.md)**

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
