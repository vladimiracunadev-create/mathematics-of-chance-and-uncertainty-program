<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B06

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1485 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1485-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B05 Lógica y demostración](../B05/README.md) · [↩ Volver a la guía del bloque B06](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B07 Teoría de números →](../B07/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B06](../../assets/diagramas/paginas/curriculum_b06_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Explica la diferencia entre `2 ∈ {1, 2, 3}`, `{2} ⊆ {1, 2, 3}` y `{2} ∈ {1, 2, 3}`. ¿Cuáles son verdaderas?

**Respuesta**: las dos primeras son verdaderas y la tercera es falsa. La primera dice que el número 2 es un elemento de la lista. La segunda dice que el conjunto que solo contiene al 2 está contenido en la lista, porque su único elemento está en ella. La tercera pregunta si el conjunto `{2}` es un elemento de la lista, y los elementos de la lista son los números 1, 2 y 3, no conjuntos. La pertenencia relaciona un objeto con una colección y la contención relaciona dos colecciones.

### Pregunta 2

¿Cuántos subconjuntos tiene `{a, b, c, d}`? ¿Cuántos tienen exactamente dos elementos?

**Respuesta**: tiene `2⁴ = 16` subconjuntos, porque cada uno de los cuatro elementos puede estar o no estar. Los de exactamente dos elementos son `C(4, 2) = 6`: `{a,b}`, `{a,c}`, `{a,d}`, `{b,c}`, `{b,d}` y `{c,d}`. Los tamaños 0, 1, 2, 3 y 4 reparten 1, 4, 6, 4 y 1 subconjuntos, que suman 16. Verificación: `2**4` da 16 y `comb(4, 2)` da 6.

### Pregunta 3

Entre los enteros del 1 al 30, ¿cuántos no son múltiplos de 2 ni de 3?

**Respuesta**: son 10. Hay 15 múltiplos de 2, 10 múltiplos de 3 y 5 múltiplos de 6, que se cuentan en ambos grupos. La unión tiene `15 + 10 − 5 = 20` elementos, y los que quedan fuera son `30 − 20 = 10`. Verificación: en Python, `len(U - (B | C))` da 10.

### Pregunta 4

Escribe con palabras y comprueba en el universo `{1, …, 30}` una ley de De Morgan: que el complemento de `B ∩ C` es la unión de los complementos de B y de C.

**Respuesta**: lo que no cumple a la vez las dos propiedades es lo que no cumple al menos una de ellas. Con B los múltiplos de 2 y C los de 3, `B ∩ C` son los múltiplos de 6, que son 5, y su complemento tiene 25 elementos. Por otro lado, el complemento de B tiene 15 elementos y el de C tiene 20; su unión reúne los números que no son múltiplos de 2 o no son múltiplos de 3, es decir, todos menos los múltiplos de 6, que da 25. Verificación: `U - (B & C) == (U - B) | (U - C)` devuelve `True`.

### Pregunta 5

Sea `A × B` con A de 3 elementos y B de 4. ¿Cuántos pares tiene? ¿Cuántas relaciones distintas de A en B existen?

**Respuesta**: el producto tiene `3 · 4 = 12` pares. Una relación es cualquier subconjunto de esos 12 pares, y cada par puede estar o no estar, de modo que hay `2¹² = 4096` relaciones. Verificación: `len(list(product(range(3), range(4))))` da 12 y `2**12` da 4096.

### Pregunta 6

Sobre los enteros se define `a ~ b` si `a − b` es múltiplo de 3. Demuestra que es una relación de equivalencia y da sus clases entre 0 y 11.

**Respuesta**: reflexiva, porque `a − a = 0` es múltiplo de 3. Simétrica, porque si `a − b` es múltiplo de 3, también lo es `b − a`, que es su opuesto. Transitiva, porque si `a − b = 3k` y `b − c = 3m`, entonces `a − c = 3(k + m)`. Las clases son `{0, 3, 6, 9}`, `{1, 4, 7, 10}` y `{2, 5, 8, 11}`, de cuatro elementos cada una; forman una partición de los doce números.

### Pregunta 7

La relación «es hermano o hermana de» entre personas, ¿es simétrica? ¿Es reflexiva? ¿Es transitiva? Justifica con casos.

**Respuesta**: es simétrica, porque si Ana es hermana de Bruno, Bruno es hermano de Ana. No es reflexiva si se entiende que nadie es hermano de sí mismo. Sobre la transitividad hay un matiz: si Ana es hermana de Bruno y Bruno es hermano de Ana, la transitividad exigiría que Ana fuera hermana de sí misma, y eso falla en la lectura habitual. Por eso no es transitiva. Es un buen recordatorio de que una relación simétrica y transitiva con elementos sin relacionar no tiene por qué ser reflexiva, y de que conviene fijar con precisión el significado de la relación antes de clasificarla.

### Pregunta 8

¿Cuántas relaciones de equivalencia hay sobre un conjunto de tres elementos? ¿Y cuántas particiones de uno de cuatro?

**Respuesta**: sobre tres elementos hay 5 equivalencias, porque cada una corresponde a una partición: un solo trozo, tres trozos sueltos o un par más un suelto, con 3 elecciones del suelto, que suman `1 + 1 + 3 = 5`. Para cuatro elementos hay 15 particiones, el número de Bell correspondiente. Verificación: la enumeración de las 512 relaciones sobre tres elementos da 5 equivalencias, y la sucesión de Bell calculada con el triángulo de Bell empieza 1, 1, 2, 5, 15, 52, 203.

### Pregunta 9

Dibuja el diagrama de Hasse de los divisores de 12 con la relación «divide a». ¿Es un orden total? ¿Cuál es el mínimo y cuál el máximo?

**Respuesta**: los nodos son 1, 2, 3, 4, 6 y 12, con las líneas `1–2`, `1–3`, `2–4`, `2–6`, `3–6`, `4–12` y `6–12`. No es un orden total, porque 4 y 6 no se comparan: ni uno divide al otro. El mínimo es 1, que divide a todos, y el máximo es 12, que es múltiplo de todos. Verificación: contando los pares con a distinto de b y a que divide a b se obtienen 12 y, tras quitar los que se deducen por transitividad, quedan 7.

### Pregunta 10

¿Cuántas funciones inyectivas hay de un conjunto de 4 elementos en uno de 6? ¿Cuántas sobreyectivas de uno de 4 en uno de 3?

**Respuesta**: las inyectivas son `6 · 5 · 4 · 3 = 360`, porque cada elemento elige una imagen que no esté ya usada. Las sobreyectivas de 4 en 3 son `3⁴ − 3 · 2⁴ + 3 · 1⁴ = 81 − 48 + 3 = 36`: se parte de todas las funciones y se descuentan, con inclusión y exclusión, las que dejan algún elemento de llegada sin usar. Verificación: la fórmula calculada en Python devuelve 360 y 36.

### Pregunta 11

Construye una biyección entre los enteros y los naturales y comprueba los valores de −4 a 4.

**Respuesta**: la regla `f(n) = 2n` si `n ≥ 0` y `f(n) = −2n − 1` si `n < 0` es una biyección. Evaluada de −4 a 4 da 7, 5, 3, 1, 0, 2, 4, 6, 8. Es inyectiva porque los no negativos van a los pares y los negativos a los impares, sin repetirse. Es sobreyectiva porque todo par `2k` viene de `k` y todo impar `2k + 1` viene de `−k − 1`. Por tanto los enteros y los naturales tienen el mismo cardinal.

### Pregunta 12

¿Qué demuestra el argumento diagonal de Cantor y qué no demuestra?

**Respuesta**: demuestra que ninguna lista de secuencias infinitas de ceros y unos las contiene todas, porque siempre se puede fabricar una secuencia que difiere de la fila n en la posición n. De ahí se concluye que el conjunto de esas secuencias no es numerable. No demuestra que exista un número concreto «que falte» en una lista fija como si fuera una excepción aislada: lo que muestra es que cualquier lista que se proponga tiene un hueco. Tampoco, por sí solo, dice cuántos tamaños de infinito hay ni resuelve la hipótesis del continuo. En el ejemplo pequeño, las filas `0110`, `1010`, `0001` y `1111` producen la secuencia `1110`, que no está en la lista.

### Pregunta 13

En una familia `Aₙ` de múltiplos de n entre 1 y 30, con n de 2 a 5, ¿cuántos elementos tiene la unión y cuántos la intersección?

**Respuesta**: la unión tiene 22 elementos y la intersección es vacía. Un número en la intersección sería múltiplo de 2, 3, 4 y 5 a la vez, y por tanto múltiplo de 60, que supera el 30. Verificación: `len(set.union(*F.values()))` da 22 y la intersección de la familia da un conjunto vacío.

### Pregunta 14

En un plano de Fano con 7 puntos y 7 líneas de 3 puntos cada una, ¿cuántas incidencias hay y cuántas líneas pasan por cada punto?

**Respuesta**: hay `7 · 3 = 21` incidencias, contando por líneas. Contando por puntos, cada punto está en 3 líneas, y `7 · 3 = 21` coincide. La verificación con las líneas `{0,1,2}`, `{0,3,4}`, `{0,5,6}`, `{1,3,5}`, `{1,4,6}`, `{2,3,6}` y `{2,4,5}` confirma que cada punto aparece tres veces y que dos líneas cualesquiera comparten exactamente un punto. Contar la misma cantidad de dos maneras es una técnica habitual con las relaciones de incidencia.

<!-- pie:inicio -->
---

<div align="center">

**[← B05 Lógica y demostración](../B05/README.md) · [↩ Volver a la guía del bloque B06](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B07 Teoría de números →](../B07/README.md)**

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
