<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B31

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2305 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2305-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B30 Riesgos extremos](../B30/README.md) · [↩ Volver a la guía del bloque B31](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B32 Optimización discreta →](../B32/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B31](../../assets/diagramas/paginas/curriculum_b31_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, con lápiz y papel, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los datos son ficticios.

### Pregunta 1

Un problema pide maximizar 3x + 2y con x + y ≤ 4, x + 3y ≤ 7, x ≤ 3 y x, y ≥ 0. Calcula el valor del objetivo en los cinco vértices y señala el óptimo.

**Respuesta**: los vértices son (0, 0), (3, 0), (3, 1), (5/2, 3/2) y (0, 7/3), con valores 0, 9, 11, 21/2 y 14/3. El mayor es 11, en (3, 1). Un objetivo lineal alcanza su óptimo en un vértice, así que basta comparar esos cinco números. Verificación: un recorrido por las parejas de restricciones con fracciones exactas devuelve (3, 1) con valor 11.

### Pregunta 2

¿Qué tres desenlaces puede tener un problema de optimización y cómo se reconocen?

**Respuesta**: puede tener óptimo, ser infactible o ser no acotado. Es infactible si las restricciones se contradicen y la región factible está vacía, como x ≥ 3 junto con x ≤ 2. Es no acotado si existe una dirección factible a lo largo de la cual el objetivo mejora sin límite. Si no ocurre ninguna de las dos cosas y la región es cerrada y acotada, hay óptimo.

### Pregunta 3

Explica con tus palabras la diferencia entre óptimo local y óptimo global, y di en qué tipo de problemas coinciden.

**Respuesta**: un óptimo local es el mejor punto en un entorno pequeño; uno global es el mejor de toda la región factible. Coinciden en los problemas convexos, es decir, los que minimizan una función convexa sobre un conjunto convexo. Si existiera un mínimo local que no fuera global, el segmento hacia un punto mejor bajaría desde él, y entonces no sería local. En problemas no convexos, un algoritmo que se detiene no prueba que llegó al global.

### Pregunta 4

¿Es convexa la función f(x) = x² − 4x? ¿Y el conjunto formado por los puntos con x² + y² ≤ 1? Justifica.

**Respuesta**: f es convexa porque su segunda derivada es 2, siempre no negativa. El conjunto es un disco, y es convexo: el segmento entre dos puntos del disco queda dentro. Un anillo, en cambio, no lo sería, porque el segmento entre dos puntos opuestos pasa por el hueco central.

### Pregunta 5

En el problema de la pregunta 1, escribe el dual y comprueba que (a, b, c) = (2, 0, 1) es factible con valor 11.

**Respuesta**: el dual es minimizar 4a + 7b + 3c con a + b + c ≥ 3, a + 3b ≥ 2 y a, b, c ≥ 0. Con (2, 0, 1): 2 + 0 + 1 = 3 cumple con igualdad; 2 + 0 = 2 cumple con igualdad. El valor es 4·2 + 7·0 + 3·1 = 11. Coincide con el óptimo primal, así que, por dualidad débil, ninguna otra solución factible del primal supera 11: es un certificado de optimalidad.

### Pregunta 6

Con el dual de la pregunta 5, interpreta el precio 0 de la segunda restricción y relaciónalo con la holgura complementaria.

**Respuesta**: en el óptimo (3, 1), la segunda restricción vale 3 + 3·1 = 6, menor que 7, así que sobra una unidad de acabado y la restricción no está activa. La holgura complementaria dice que una restricción con margen tiene multiplicador cero: un recurso que sobra no tiene precio. Es coherente con b = 0.

### Pregunta 7

Si el límite de montaje sube de 4 a 4,2, ¿cuánto mejora el óptimo? ¿Hasta qué límite vale ese precio?

**Respuesta**: el precio sombra es 2, así que la mejora es 2·0,2 = 0,4 y el óptimo pasa de 11 a 11,4. Se mantiene el vértice con x = 3 e y = límite − 3, hasta que y llega a 4/3 y la segunda restricción se activa: 3 + 3y = 7. Eso ocurre con un límite de 13/3, unas 4,3333, con valor 35/3 ≈ 11,6667. Más allá, el precio sombra pasa a 0. Verificación: la función que calcula 9 + 2·min(límite − 3, 4/3) da 11, 11,4, 11,6667 y 11,6667 para 4; 4,2; 13/3 y 5.

### Pregunta 8

Resuelve con KKT: minimizar (x − 2)² + (y − 1)² con x + y ≤ 2. Indica el óptimo, el multiplicador y el valor.

**Respuesta**: el mínimo libre (2, 1) viola la restricción, así que esta queda activa: y = 2 − x. La condición del gradiente da 2(x − 2) = −λ y 2(y − 1) = −λ, luego x − 2 = y − 1 y, con y = 2 − x, x = 3/2 e y = 1/2. Entonces λ = 1, que es no negativo, como exige KKT. El valor es 0,25 + 0,25 = 0,5. Verificación: el dual l − l²/2 alcanza 0,5 en l = 1.

### Pregunta 9

Minimizar x² + y² con x + y = 2. ¿Cuál es el óptimo y cuánto vale el multiplicador de Lagrange? ¿Puede ser negativo en una igualdad?

**Respuesta**: el gradiente (2x, 2y) debe ser un múltiplo del gradiente de la restricción, (1, 1), lo que da x = y; con x + y = 2, resulta (1, 1) y el valor es 2. Con la convención de que el gradiente del objetivo es λ por el de la restricción, λ = 2. En una igualdad, el multiplicador puede tener cualquier signo, a diferencia de las desigualdades, donde debe ser no negativo con la convención usual.

### Pregunta 10

Para f(x, y) = (10(x − 1)² + (y − 1)²)/2 partiendo de (0, 0), ¿converge el descenso con paso 0,1? ¿Y con 0,21? Razona y da los números.

**Respuesta**: en x, el factor de error por iteración es 1 − 10t. Con t = 0,1 vale 0 y la coordenada se corrige en un paso; con t = 0,21 vale −1,1, de módulo mayor que uno, y el error crece. En y, el factor es 1 − t: 0,9 con t = 0,1, así que tras 30 iteraciones queda 0,9³⁰ ≈ 0,0424 de error. Verificación: con t = 0,1 y 30 iteraciones el punto es (1, 0,9576); con t = 0,21 y 10 iteraciones es (−1,5937, 0,9053). El límite de paso es 2/10 = 0,2.

### Pregunta 11

Aplica dos pasos del método de Newton a x³ − 1 = 0 desde x = 2. ¿Qué observas?

**Respuesta**: la regla es x nuevo = x − (x³ − 1)/(3x²). Con x = 2: 2 − 7/12 = 1,4167. Con 1,4167: aproximadamente 1,1105. El error pasa de 1 a unos 0,42 y a 0,11, y en los pasos siguientes se vuelve 0,01; 0,0001 y unos 10⁻⁸. Cerca de la solución el número de cifras correctas se duplica: convergencia cuadrática. Verificación: la iteración da 1,4167; 1,1105; 1,0106; 1,0001; 1,0000000124.

### Pregunta 12

Con seis opciones A(2, 9), B(4, 6), C(5, 7), D(7, 3), E(9, 4) y F(10, 1), todos costes por minimizar, halla el frente de Pareto. ¿Qué opción gana con pesos 0,5 y 0,5?

**Respuesta**: C está dominada por B (4 ≤ 5 y 6 ≤ 7) y E por D (7 ≤ 9 y 3 ≤ 4). El frente es A, B, D y F. Con pesos 0,5 y 0,5, los valores son A 5,5; B 5,0; C 6,0; D 5,0; E 6,5; F 5,5. Empatan B y D con 5,0, así que los pesos no deciden por sí solos. Verificación: el programa que busca opciones no dominadas imprime A, B, D y F.

### Pregunta 13

Una matriz simétrica tiene valores propios 100 y 1. ¿Qué número de condición tiene y qué implica para el descenso de gradiente con paso 0,01?

**Respuesta**: el número de condición es 100/1 = 100. El factor de error de la dirección de menor curvatura es 1 − 0,01·1 = 0,99 por iteración. Tras 100 iteraciones el error es 0,99¹⁰⁰ ≈ 0,366 y tras 1.000, 0,99¹⁰⁰⁰ ≈ 4,3·10⁻⁵. El descenso es lento porque el paso máximo lo fija la mayor curvatura y la dirección suave avanza poco. Reescalar las variables reduciría ese cociente.

### Pregunta 14

¿Qué enuncia la dualidad débil y por qué no basta para asegurar que no hay brecha?

**Respuesta**: para un problema de minimización, el valor de cualquier solución dual factible es menor o igual que el de cualquier solución primal factible. Da una cota, pero no dice que se toquen. Que coincidan es la dualidad fuerte, que requiere condiciones: en programación lineal basta con que ambos sean factibles, y en problemas convexos generales una condición como la de Slater, que pide un punto estrictamente factible.

### Pregunta 15

¿Por qué el valor absoluto no tiene derivada en cero y qué es un subgradiente allí?

**Respuesta**: a la izquierda de cero la pendiente es −1 y a la derecha es 1; en cero hay un pico y no existe una única tangente. Un subgradiente es la pendiente de una recta que pasa por el punto y deja la función por encima o sobre ella. En cero, cualquier pendiente entre −1 y 1 sirve. Como el cero es un subgradiente, el valor absoluto tiene su mínimo en cero.

<!-- pie:inicio -->
---

<div align="center">

**[← B30 Riesgos extremos](../B30/README.md) · [↩ Volver a la guía del bloque B31](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B32 Optimización discreta →](../B32/README.md)**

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
