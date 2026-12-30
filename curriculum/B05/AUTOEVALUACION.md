<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B05

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2043 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2043-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B04 Álgebra lineal](../B04/README.md) · [↩ Volver a la guía del bloque B05](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B06 Conjuntos y relaciones →](../B06/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B05](../../assets/diagramas/paginas/curriculum_b05_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin ordenador, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

¿Cuáles de estas frases son proposiciones? (a) «Siete es primo». (b) «Cierra la puerta». (c) «x es mayor que cinco». (d) «Nueve es primo».

**Respuesta**: (a) y (d) son proposiciones: la primera es verdadera y la segunda es falsa. (b) es una orden y no se califica de verdadera ni falsa. (c) es un predicado: depende de x y solo se vuelve proposición si se da valor a x o se cuantifica, por ejemplo «existe un entero x mayor que cinco».

### Pregunta 2

Construye la tabla de verdad de «si P entonces Q». ¿En qué única situación es falsa?

**Respuesta**: con P y Q valiendo verdadero-verdadero, verdadero-falso, falso-verdadero y falso-falso, la implicación vale verdadero, falso, verdadero, verdadero. Solo es falsa cuando la premisa es verdadera y la conclusión es falsa. Verificación: `(not p) or q` reproduce esa columna con `product([True, False], repeat=2)`.

### Pregunta 3

Escribe la recíproca, la inversa y la contrapositiva de «si n es múltiplo de 4, entonces n es par». ¿Cuáles son verdaderas?

**Respuesta**: la recíproca es «si n es par, entonces es múltiplo de 4», falsa porque 6 es par y no es múltiplo de 4. La inversa es «si n no es múltiplo de 4, entonces no es par», falsa por el mismo 6. La contrapositiva es «si n no es par, entonces no es múltiplo de 4», verdadera, y es equivalente a la original.

### Pregunta 4

Niega la frase «todos los estudiantes aprobaron». ¿Es correcto decir «ningún estudiante aprobó»?

**Respuesta**: no. La negación correcta es «existe al menos un estudiante que no aprobó». «Ningún estudiante aprobó» es más fuerte que la negación, porque exige que fallen todos. Basta un solo caso en contra para refutar el «para todo», y eso es un contraejemplo.

### Pregunta 5

Aplica De Morgan para negar «x es mayor que 2 y menor que 5».

**Respuesta**: la negación de una conjunción es la disyunción de las negaciones: «x es menor o igual que 2, o x es mayor o igual que 5». Se comprueba con x igual a 1, 3 y 6: el 3 cumple la frase original y no la negación, mientras que el 1 y el 6 cumplen la negación y no la original. Verificación: `all((not (p and q)) == ((not p) or (not q)) for p, q in product([True, False], repeat=2))` da verdadero.

### Pregunta 6

¿Dicen lo mismo «para todo número existe otro mayor» y «existe un número mayor que todos»? Responde para los enteros.

**Respuesta**: no. La primera es verdadera: dado cualquier entero n, el entero n más uno es mayor. La segunda es falsa, porque no hay ningún entero mayor que todos los demás. Cambiar el orden de los cuantificadores cambia el significado, y por eso se leen de izquierda a derecha.

### Pregunta 7

Demuestra por inducción que la suma de los primeros n enteros positivos es n por n más uno, dividido entre dos, y comprueba con n igual a 100.

**Respuesta**: el caso base, con n igual a 1, da suma 1 y la fórmula da 1 por 2 entre 2, que es 1. En el paso inductivo se supone la fórmula para n y se suma n más uno: n por n más uno entre dos, más n más uno, es n más uno por n más dos, entre dos, la fórmula con n más uno. Verificación: `sum(range(1, 101))` y `100*101//2` dan ambos 5050.

### Pregunta 8

Alguien afirma que n al cuadrado más n más 41 es primo para todo n entero no negativo, porque lo comprobó hasta n igual a 39. ¿Cómo se refuta?

**Respuesta**: con n igual a 40 se obtiene 1600 más 40 más 41, es decir, 1681, que es 41 por 41 y por tanto no es primo. Un solo contraejemplo refuta una afirmación universal, aunque haya cuarenta casos a favor. Verificación: `all(es_primo(n*n+n+41) for n in range(40))` da verdadero y `es_primo(1681)` da falso.

### Pregunta 9

Prueba por contraposición que, si el cuadrado de un entero es par, el entero es par.

**Respuesta**: la contrapositiva es «si el entero es impar, su cuadrado es impar». Un impar se escribe como 2k más 1, y su cuadrado es 4 por k al cuadrado más k, más uno, que es un número impar. Probada la contrapositiva, queda probada la original, porque son equivalentes. No se debe probar la recíproca creyendo que se probó la original.

### Pregunta 10

Se quitan dos esquinas opuestas a un tablero de ajedrez de 8 por 8. ¿Se puede cubrir lo que queda con fichas de dominó de dos casillas? Justifica con un invariante.

**Respuesta**: no. Cada ficha cubre una casilla de cada color, así que cualquier cubrimiento usaría igual cantidad de claras y oscuras. Las esquinas opuestas tienen el mismo color, por lo que quedan 30 casillas de un color y 32 del otro, entre 62. Como 30 no es igual a 32, el cubrimiento es imposible. Verificación: el recuento con `(r + c) % 2` da 62 casillas, 30 claras y 32 oscuras.

### Pregunta 11

Demuestra por casos que un cuadrado deja resto 0 o 1 al dividirlo entre 4. ¿Puede 4003 ser un cuadrado perfecto?

**Respuesta**: si n es par, es 2k y su cuadrado es 4k al cuadrado, resto 0. Si n es impar, es 2k más 1 y su cuadrado es 4 por k al cuadrado más k, más 1, resto 1. No hay más casos. Como 4003 deja resto 3 al dividirlo entre 4, no puede ser un cuadrado. Verificación: `{n*n % 4 for n in range(1000)}` da {0, 1} y `4003 % 4` da 3.

### Pregunta 12

La conjetura de Goldbach se ha comprobado con código para los pares de 4 a 10000. ¿Es ya un teorema? ¿Y qué ocurrió con la conjetura de que todos los números de Fermat son primos?

**Respuesta**: no es un teorema: comprobar un rango finito es evidencia, no prueba, de una afirmación sobre infinitos pares. Con Fermat se ve el riesgo contrario: los números 3, 5, 17, 257 y 65537 son primos, pero el siguiente, 4294967297, es 641 por 6700417 y no lo es. Verificación: `641 * 6700417 == 2**32 + 1` da verdadero. Los rangos hasta los que se ha comprobado Goldbach en la literatura deben consultarse en fuente primaria.

### Pregunta 13

¿Qué diferencia hay entre un axioma, una definición y un teorema? Da un ejemplo de cada uno.

**Respuesta**: una definición fija el significado de un término, por ejemplo «un número es primo si tiene exactamente dos divisores positivos». Un axioma es un punto de partida que se acepta sin prueba dentro de una teoría, como los postulados de la geometría de Euclides. Un teorema es una afirmación demostrada a partir de los anteriores, como que existen infinitos primos. Las definiciones se acuerdan, los axiomas se eligen y los teoremas se prueban.

### Pregunta 14

En una prueba por inducción se omitió el caso base, pero el paso inductivo es correcto. ¿Qué se ha probado realmente?

**Respuesta**: solo que, si la propiedad vale para algún n, vale para el siguiente. Sin primera ficha caída no se sabe que caiga ninguna. Un ejemplo es la propiedad «n es igual a n más uno»: el paso inductivo se puede cumplir en abstracto, pero la propiedad es falsa para todo n. El caso base es lo que ancla la cadena.

<!-- pie:inicio -->
---

<div align="center">

**[← B04 Álgebra lineal](../B04/README.md) · [↩ Volver a la guía del bloque B05](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B06 Conjuntos y relaciones →](../B06/README.md)**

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
