<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B07

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1801 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1801-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B06 Conjuntos y relaciones](../B06/README.md) · [↩ Volver a la guía del bloque B07](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B08 Grafos →](../B08/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B07](../../assets/diagramas/paginas/curriculum_b07_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Las clases de este bloque están desarrolladas, cada una con diagramas, ejercicios resueltos y fuentes; ninguna se considera completa sin una revisión humana independiente.

### Pregunta 1

¿Es cierto que 7 divide a 21 y a 35? Si es así, ¿divide a su suma?

**Respuesta**: sí: 21 = 7·3 y 35 = 7·5. La suma es 56 = 7·8, así que 7 la divide. Es la propiedad general: si `a` divide a `b` y a `c`, divide a `b + c`. Verificación: `56 % 7` da `0`.

### Pregunta 2

Decide si 101 es primo probando solo los divisores necesarios.

**Respuesta**: basta probar los primos hasta la raíz cuadrada de 101, que es un poco mayor que 10: 2, 3, 5 y 7. 101 deja restos 1, 2, 1 y 3 respectivamente, ninguno cero. Por tanto 101 es primo. Verificación: `[101 % p for p in (2,3,5,7)]` da `[1, 2, 1, 3]`.

### Pregunta 3

Calcula el mcd de 1071 y 462 con el algoritmo de Euclides.

**Respuesta**: 1071 = 2·462 + 147; 462 = 3·147 + 21; 147 = 7·21 + 0. El último resto no nulo es 21. Verificación: `gcd(1071, 462)` da 21.

### Pregunta 4

Escribe el mcd de 1071 y 462 como combinación entera de ambos.

**Respuesta**: retrocediendo en los pasos: 21 = 462 − 3·147 y 147 = 1071 − 2·462, así que 21 = 462 − 3·(1071 − 2·462) = 7·462 − 3·1071. Se comprueba: 3234 − 3213 = 21. Hay otras parejas válidas, no es única. Verificación: `7*462 - 3*1071` da 21.

### Pregunta 5

¿Existe el inverso de 7 módulo 40? Si existe, calcúlalo.

**Respuesta**: existe, porque el mcd de 7 y 40 es 1. Con el algoritmo extendido, 3·40 − 17·7 = 1, así que −17 es inverso, y −17 ≡ 23 (mod 40). Comprobación: 7·23 = 161 = 4·40 + 1. Verificación: `pow(7, -1, 40)` da 23.

### Pregunta 6

¿Existe el inverso de 6 módulo 12? Explica por qué.

**Respuesta**: no existe. El mcd de 6 y 12 es 6, distinto de 1. Cualquier múltiplo de 6 es 0 o 6 módulo 12, y nunca 1. La condición para que haya inverso es que el resto sea coprimo con el módulo. Verificación: `gcd(6, 12)` da 6, y `pow(6, -1, 12)` lanza un error.

### Pregunta 7

Resuelve el sistema x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7).

**Respuesta**: los módulos son coprimos dos a dos, así que hay una solución única módulo 105. De la primera y la segunda sale x ≡ 8 (mod 15). Entre 8, 23, 38, ... el primero que deja 2 al dividirse entre 7 es 23. Respuesta: x = 23 (mod 105). Verificación: `[x for x in range(1,106) if x%3==2 and x%5==3 and x%7==2]` da `[23]`.

### Pregunta 8

Calcula 3^200 módulo 13 reduciendo el exponente.

**Respuesta**: 13 es primo y no divide a 3, así que 3^12 ≡ 1 (mod 13). Como 200 = 16·12 + 8, 3^200 ≡ 3^8. Ahora 3^4 = 81 ≡ 3, luego 3^8 ≡ 9. Verificación: `pow(3, 200, 13)` da 9.

### Pregunta 9

Calcula φ(36) y comprueba la fórmula contando.

**Respuesta**: 36 = 2²·3². La fórmula da φ(36) = (4 − 2)·(9 − 3) = 2·6 = 12. Contando, los coprimos con 36 son 1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31 y 35, o sea 12. Verificación: `sum(1 for k in range(1,37) if gcd(k,36)==1)` da 12.

### Pregunta 10

¿Por qué φ(4) no es φ(2)·φ(2)?

**Respuesta**: porque la propiedad multiplicativa exige que los factores sean coprimos, y 2 y 2 no lo son. Además φ(4) = 2 (los coprimos son 1 y 3), mientras que φ(2)·φ(2) = 1·1 = 1. Verificación: `sum(1 for k in range(1,5) if gcd(k,4)==1)` da 2.

### Pregunta 11

Halla el orden de 3 módulo 7 y comprueba que divide a φ(7).

**Respuesta**: las potencias de 3 módulo 7 son 3, 2, 6, 4, 5, 1, así que el primer uno aparece en la sexta potencia: el orden es 6. φ(7) = 6, y 6 divide a 6. Para 2, las potencias son 2, 4, 1, de modo que su orden es 3, que también divide a 6. Verificación: `[pow(3,k,7) for k in range(1,7)]` da `[3, 2, 6, 4, 5, 1]`.

### Pregunta 12

¿Cuáles son los residuos cuadráticos módulo 13? ¿Es 5 uno de ellos?

**Respuesta**: los cuadrados de 1 a 12 módulo 13 son 1, 4, 9, 3, 12, 10, 10, 12, 3, 9, 4, 1, de modo que los residuos son {1, 3, 4, 9, 10, 12}, seis valores, la mitad de los doce restos no nulos. El 5 no está. Con el criterio de Euler, 5^6 ≡ 12 ≡ −1 (mod 13), lo que confirma que no es residuo. Verificación: `sorted({x*x%13 for x in range(1,13)})` y `pow(5,6,13)`.

### Pregunta 13

El número 561 cumple 2^560 ≡ 1 (mod 561). ¿Prueba esto que 561 es primo?

**Respuesta**: no. 561 = 3·11·17 es compuesto. Existen compuestos que superan el test de Fermat para algunas bases, y 561 supera incluso a todas las bases coprimas con él. El recíproco del pequeño teorema de Fermat es falso. Verificación: `pow(2,560,561)` da 1 y `3*11*17` da 561.

### Pregunta 14

Aplica la prueba de Miller y Rabin con base 2 a 561 y explica la conclusión.

**Respuesta**: 560 = 2⁴·35. Se calcula 2^35 ≡ 263, y al elevar al cuadrado sucesivamente salen 166, 67 y 1. Nunca apareció 560 (−1) antes del 1. Como 67² ≡ 1 con 67 distinto de 1 y de −1, hay una raíz cuadrada no trivial de 1, y por tanto 561 es compuesto, sin haberlo factorizado. Verificación: `pow(2,35,561)` da 263 y `pow(67,2,561)` da 1.

### Pregunta 15

Si una prueba probabilística dice «probablemente primo», ¿es correcto afirmar que el número es primo con probabilidad 99,9 %?

**Respuesta**: no, es una lectura equivocada. Un número fijo es primo o no lo es. Lo que se acota es la probabilidad de que un compuesto sobreviva a las bases elegidas al azar: para Miller y Rabin, a lo sumo un cuarto por base, así que con t bases independientes el error es como mucho un cuarto elevado a t. Es una garantía sobre el método, no sobre el número.

### Pregunta 16

Explica por qué decir que RSA es seguro no es un teorema matemático.

**Respuesta**: porque su seguridad descansa en un supuesto de dificultad: que factorizar el producto de dos primos grandes es inviable con los métodos conocidos. Nadie ha demostrado que sea inviable. Además, la seguridad real depende de parámetros adecuados, aleatoriedad de calidad e implementación correcta, que no son parte de la matemática. Un ejemplo con módulo 33 = 3·11 muestra la mecánica y no protege nada.

### Pregunta 17

Lista los primos hasta 50 con la criba y cuéntalos.

**Respuesta**: se tachan los múltiplos de 2, 3, 5 y 7, y se para porque 11² = 121 supera 50. Sobreviven 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43 y 47, es decir, 15 primos. Verificación: la criba en Python con `range(i*i, n+1, i)` da 15.

<!-- pie:inicio -->
---

<div align="center">

**[← B06 Conjuntos y relaciones](../B06/README.md) · [↩ Volver a la guía del bloque B07](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B08 Grafos →](../B08/README.md)**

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
