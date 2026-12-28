<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B11

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1151 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1151-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B10 Complejidad discreta](../B10/README.md) · [↩ Volver a la guía del bloque B11](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B12 Conteo avanzado →](../B12/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B11](../../assets/diagramas/paginas/curriculum_b11_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los casos son ficticios y de conteo; ninguno sugiere apostar ni predecir un sorteo.

### Pregunta 1

Una persona tiene 3 camisas y 4 pantalones. ¿Cuántos conjuntos distintos de camisa y pantalón puede formar? ¿Cuántas prendas distintas tiene en total?

**Respuesta**: son dos preguntas distintas. Para los conjuntos hay que elegir camisa y luego pantalón, así que se multiplica: 3 por 4 es 12. Para el número de prendas se trata de alternativas excluyentes, ninguna camisa es pantalón, así que se suma: 3 más 4 es 7. La primera es la regla multiplicativa y la segunda la aditiva. Verificación: `3*4` da 12 y `3+4` da 7.

### Pregunta 2

¿De cuántas maneras se pueden ordenar 6 libros distintos en una estantería?

**Respuesta**: el primer puesto admite 6 libros, el segundo 5, y así hasta 1. El producto es `6!`, que vale 720. Verificación: `math.factorial(6)` devuelve 720. Conviene notar que con 7 libros serían 5.040, es decir, el factorial se multiplica por n cada vez que se añade un objeto.

### Pregunta 3

Diez corredores compiten y se premia a los tres primeros con oro, plata y bronce. ¿Cuántos podios distintos son posibles?

**Respuesta**: el orden importa y nadie puede ocupar dos puestos, así que son variaciones sin repetición: 10 por 9 por 8, que da 720. Con la fórmula, `10!/(10−3)!` es lo mismo. Verificación: `math.perm(10, 3)` devuelve 720.

### Pregunta 4

De un grupo de 8 personas se elige un comité de 3 sin cargos distintos. ¿Cuántos comités hay? Explica por qué no sale 336.

**Respuesta**: sin cargos el orden no importa, así que son combinaciones: `C(8,3) = 8!/(3! 5!) = 56`. El número 336 es 8 por 7 por 6, que cuenta los comités con orden. Cada comité de tres personas aparece en esa cuenta `3! = 6` veces, una por cada orden, y 336 entre 6 es 56. Verificación: `math.comb(8, 3)` devuelve 56.

### Pregunta 5

Se sacan 3 bolas, una tras otra, de una urna con 10 bolas numeradas y se anota la secuencia. ¿Cuántas secuencias hay si la bola se devuelve a la urna después de cada extracción? ¿Y si no se devuelve?

**Respuesta**: con reemplazo hay 10 opciones en cada extracción, así que `10^3 = 1000`. Sin reemplazo hay 10, 9 y 8 opciones, de modo que `10 × 9 × 8 = 720`. La diferencia, 280, son las secuencias que repiten alguna bola. Verificación: `10**3` y `math.perm(10, 3)` devuelven 1000 y 720.

### Pregunta 6

En una reunión de 12 personas todas se saludan con un apretón de manos exactamente una vez. ¿Cuántos apretones hay?

**Respuesta**: cada apretón es una pareja sin orden, así que son `C(12,2) = 66`. Con doble conteo: cada persona da 11 apretones, lo que suma 132 desde el punto de vista de las personas, pero cada apretón se ha contado dos veces, uno por cada participante, y 132 entre 2 es 66. Verificación: `math.comb(12, 2)` devuelve 66.

### Pregunta 7

¿Cuántas palabras distintas, con sentido o sin él, se forman reordenando las letras de AAABBCC?

**Respuesta**: son 7 letras con una letra repetida 3 veces y dos letras repetidas 2 veces cada una. El número es `7!/(3! 2! 2!) = 5040/24 = 210`. Se divide porque intercambiar entre sí las letras iguales no produce una palabra nueva. Verificación: `math.factorial(7)//(math.factorial(3)*math.factorial(2)*math.factorial(2))` devuelve 210.

### Pregunta 8

¿Cuántas cadenas de 6 bits tienen al menos un 1?

**Respuesta**: se cuenta por complemento. Hay `2^6 = 64` cadenas en total. La única que no tiene ningún 1 es 000000. Por tanto hay `64 − 1 = 63` cadenas con al menos un 1. Contar directamente exigiría sumar los casos con 1, 2, 3, 4, 5 y 6 unos. Verificación: `2**6 - 1` da 63.

### Pregunta 9

Se reparten 7 caramelos idénticos entre 3 niños. ¿De cuántas maneras si pueden quedar niños sin nada? ¿Y si cada niño recibe al menos uno?

**Respuesta**: con estrellas y barras, 7 estrellas y 2 barras forman una fila de 9 símbolos, y hay `C(9,2) = 36` repartos. Si cada niño recibe al menos uno, se entrega un caramelo a cada uno y quedan 4 por repartir libremente: 4 estrellas y 2 barras, 6 símbolos, `C(6,2) = 15`. Verificación: `math.comb(9, 2)` da 36 y `math.comb(6, 2)` da 15.

### Pregunta 10

Calcula `C(6,3)` con la regla del triángulo de Pascal a partir de la fila 5, y explica por qué esa regla es cierta.

**Respuesta**: la fila 5 es 1, 5, 10, 10, 5, 1. El número central de la fila 6 es la suma de los dos de arriba: 10 más 10, que da 20. Es `C(6,3) = C(5,2) + C(5,3)`. La razón es de conteo: se fija un elemento especial. Los grupos de 3 entre 6 que lo contienen son los `C(5,2)` que completan con 2 de los otros 5. Los que no lo contienen son los `C(5,3)` formados con 3 de los otros 5. Los dos casos no se solapan y cubren todo. Verificación: `math.comb(6, 3)` devuelve 20.

### Pregunta 11

¿Cuál es el coeficiente del término `a^2 b^3` en el desarrollo de `(a+b)^5`? ¿Cuánto suman los seis coeficientes de ese desarrollo?

**Respuesta**: el coeficiente es `C(5,3) = 10`, porque hay que elegir en cuáles 3 de los 5 factores se toma `b` (o, de forma equivalente, en cuáles 2 se toma `a`, que es `C(5,2) = 10`). Los coeficientes son 1, 5, 10, 10, 5, 1 y suman 32, que es `2^5`. Verificación: `math.comb(5, 3)` da 10 y `sum(math.comb(5, k) for k in range(6))` da 32.

### Pregunta 12

Hay 5 hombres y 4 mujeres. Cuenta los grupos de 2 personas de dos maneras y comprueba que coinciden.

**Respuesta**: ignorando el sexo hay `C(9,2) = 36` grupos. Clasificando por tipo: dos hombres, `C(5,2) = 10`; un hombre y una mujer, `5 × 4 = 20`; dos mujeres, `C(4,2) = 6`. La suma es `10 + 20 + 6 = 36`. Ambos conteos coinciden, y esa coincidencia es la identidad de Vandermonde en pequeño. Verificación: `math.comb(9, 2)` da 36 y `10 + 20 + 6` también.

### Pregunta 13

Lista, en orden lexicográfico, las tres primeras combinaciones de 3 elementos entre los números del 1 al 5 y di cuántas hay en total. ¿Cuál es la cuarta?

**Respuesta**: el total es `C(5,3) = 10`. En orden de diccionario empiezan por 123, 124, 125 y 134. Es decir, las tres primeras son 123, 124 y 125, y la cuarta es 134. Para pasar de una a la siguiente se avanza la última posición que aún puede crecer: después de 125 ya no se puede subir el 5, se sube el 2 a 3 y se reinicia. Verificación: `list(itertools.combinations(range(1, 6), 3))[3]` devuelve `(1, 3, 4)`.

### Pregunta 14

Calcula `C(n,2)` para n igual a 10 y a 20 y compara. ¿Se duplica el valor al duplicar n?

**Respuesta**: `C(10,2) = 45` y `C(20,2) = 190`. El valor no se duplica: se multiplica por algo más de 4, porque `C(n,2) = n(n−1)/2` crece como `n²`. Con k fijo, el crecimiento es polinómico; con k cerca de `n/2` es casi exponencial, como muestra `C(20,10) = 184.756`. Verificación: `math.comb(10, 2)`, `math.comb(20, 2)` y `math.comb(20, 10)`.

<!-- pie:inicio -->
---

<div align="center">

**[← B10 Complejidad discreta](../B10/README.md) · [↩ Volver a la guía del bloque B11](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B12 Conteo avanzado →](../B12/README.md)**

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
