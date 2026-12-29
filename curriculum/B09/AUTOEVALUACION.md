<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B09

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1824 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1824-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B08 Grafos](../B08/README.md) · [↩ Volver a la guía del bloque B09](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B10 Complejidad discreta →](../B10/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B09](../../assets/diagramas/paginas/curriculum_b09_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Una recurrencia de orden tres, ¿cuántos casos base necesita? ¿Qué pasa si se dan menos?

**Respuesta**: necesita tres, uno por cada término previo del que depende la regla. Si se dan menos, la regla no puede arrancar: para calcular el primer término nuevo faltarían valores. Si se dan más de los necesarios, pueden contradecir lo que la propia regla ya fija.

### Pregunta 2

Calcula a mano los términos de Fibonacci desde el índice 0 hasta el 10, empezando en 0 y 1.

**Respuesta**: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55. Cada término es la suma de los dos anteriores. Verificación: un bucle que actualiza la pareja con `a, b = b, a + b` da esa lista y `fib(10)` es 55.

### Pregunta 3

Una escalera tiene 10 peldaños y se sube de uno en uno o de dos en dos. ¿De cuántas formas se puede subir? Plantea la recurrencia.

**Respuesta**: sea cₙ el número de formas de subir n peldaños. El último paso fue de uno, y quedaban n menos uno peldaños, o fue de dos, y quedaban n menos dos. Por tanto cₙ es cₙ₋₁ más cₙ₋₂, con c₁ igual a 1 y c₂ igual a 2. Los valores son 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, así que c₁₀ es 89. Verificación: coincide con el término 11 de Fibonacci.

### Pregunta 4

La función recursiva ingenua de Fibonacci, ¿cuántas llamadas hace para calcular el término 25 y por qué son tantas?

**Respuesta**: 242.785 llamadas, aunque solo hay 26 valores distintos entre el 0 y el 25. Son tantas porque los subproblemas se solapan: el mismo término se vuelve a calcular muchas veces en ramas distintas del árbol. Verificación: se cuenta con un contador global y se comprueba que 2 por el término 26 menos 1 es 2 por 121.393 menos 1, es decir 242.785.

### Pregunta 5

Halla la fórmula cerrada de aₙ igual a 5 aₙ₋₁ menos 6 aₙ₋₂, con a₀ igual a 0 y a₁ igual a 1.

**Respuesta**: la ecuación característica es r² menos 5r más 6, con raíces 2 y 3. La solución general es A por 2ⁿ más B por 3ⁿ. Con a₀ igual a 0, A más B es 0; con a₁ igual a 1, 2A más 3B es 1. De ahí B es 1 y A es menos 1. La fórmula es 3ⁿ menos 2ⁿ. Verificación: a₁₀ por la recurrencia y por la fórmula da 58.025.

### Pregunta 6

Resuelve aₙ igual a 2 aₙ₋₁ más 1, con a₀ igual a 0, y explica qué cuenta en la torre de Hanoi.

**Respuesta**: una solución particular es la constante menos uno, y la homogénea es A por 2ⁿ. Así aₙ es A por 2ⁿ menos 1, y con a₀ igual a 0 sale A igual a 1, de modo que aₙ vale 2ⁿ menos 1. En la torre de Hanoi es el número mínimo de movimientos para n discos: se mueven n menos uno discos, se mueve el mayor y se vuelven a mover los n menos uno. Verificación: los valores 0, 1, 3, 7, 15, 31, 63, 127, 255, 511, 1.023 coinciden con la recurrencia.

### Pregunta 7

En la ordenación por mezcla, con T de n igual a T de la mitad más T de la otra mitad más n, y T de 1 igual a 0, ¿cuánto vale T de 1.024?

**Respuesta**: hay diez niveles, porque el logaritmo en base dos de 1.024 es 10, y cada nivel suma 1.024 pasos de fusión. El total es 10.240. Verificación: la función memoizada da `T(1024)` igual a 10.240 y `T(8)` igual a 24.

### Pregunta 8

¿De cuántas maneras se pueden pagar 10 unidades con monedas de 1, 5 y 10, sin importar el orden? ¿Y 100 con monedas de 1, 5, 10, 25 y 50?

**Respuesta**: 10 unidades se pagan de cuatro formas: diez monedas de 1; cinco de 1 y una de 5; dos de 5; una de 10. Las 100 unidades con cinco monedas se pagan de 292 formas. Se obtiene con una tabla que se actualiza moneda por moneda, con el bucle de monedas por fuera. Si se invirtiera el orden de los bucles se contarían secuencias ordenadas y el número sería otro. Verificación: la función con tabla devuelve 4 y 292.

### Pregunta 9

Diferencia memoización y tabulación. ¿Cuándo no ayuda ninguna de las dos?

**Respuesta**: la memoización calcula de arriba abajo y guarda cada resultado la primera vez que se pide. La tabulación rellena una tabla de abajo arriba en un orden compatible con las dependencias. Ninguna ayuda cuando los subproblemas no se repiten, porque solo gastarían memoria, ni cuando el número de estados distintos es tan grande que la tabla no cabe.

### Pregunta 10

Calcula con matrices el término 50 de Fibonacci y explica por qué es más rápido que el bucle para índices enormes.

**Respuesta**: se eleva la matriz de filas 1 1 y 1 0 a la potencia 50 con elevaciones al cuadrado sucesivas, y la entrada superior derecha es el término. El binario de 50 es 110010, así que se multiplican las potencias 2, 16 y 32. El resultado es 12.586.269.025. El número de productos crece como el logaritmo del índice y no como el índice, aunque los números grandes encarecen cada producto. Verificación: coincide con el bucle simple.

### Pregunta 11

La sucesión aₙ igual a la mitad de aₙ₋₁ más 3, con a₀ igual a 0, ¿a qué valor se acerca? ¿Cómo lo sabes sin calcular todos los términos?

**Respuesta**: se acerca a 6. El punto fijo cumple que x es la mitad de x más 3, de donde x vale 6. Además, la distancia a 6 se reduce a la mitad en cada paso, porque el error de un paso es la mitad del anterior. Los primeros términos 3, 4,5, 5,25, 5,625, 5,8125 y 5,90625 lo confirman, pero la prueba es el argumento sobre el error, no esos valores.

### Pregunta 12

Un compañero define una función recursiva de Fibonacci que solo trata el caso n igual a 0. ¿Qué falla y cómo lo corriges?

**Respuesta**: la regla de Fibonacci es de orden dos y necesita dos casos base. Con la entrada 1, la función pide los términos 0 y menos 1, y la llamada con menos 1 no termina nunca porque nunca llega a un caso base. Se corrige tratando los casos 0 y 1, por ejemplo con «si n es menor que 2, devolver n».

### Pregunta 13

Demuestra por inducción fuerte que todo entero mayor que 1 es producto de primos. ¿Por qué hace falta la versión fuerte?

**Respuesta**: sea n mayor que 1. Si n es primo, es un producto de un solo primo. Si no lo es, se escribe como a por b con a y b entre 2 y n menos 1. Por hipótesis de inducción, a y b son productos de primos, y por tanto n también. Hace falta la versión fuerte porque a y b son cualesquiera valores menores que n, no necesariamente n menos 1.

<!-- pie:inicio -->
---

<div align="center">

**[← B08 Grafos](../B08/README.md) · [↩ Volver a la guía del bloque B09](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B10 Complejidad discreta →](../B10/README.md)**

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
