<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B13

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1882 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1882-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B12 Conteo avanzado](../B12/README.md) · [↩ Volver a la guía del bloque B13](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B14 Condensación combinatoria →](../B14/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B13](../../assets/diagramas/paginas/curriculum_b13_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin ayuda, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los datos son sintéticos y las preguntas no ofrecen recomendaciones de juego.

### Pregunta 1

En la notación C(v, k, t), ¿qué significa cada letra? ¿Qué quiere decir C(7, 3, 2)?

**Respuesta**: v es el número de puntos, k es el tamaño de cada bloque y t es el tamaño de los grupos que deben quedar cubiertos (la fuerza). C(v, k, t) es el menor número de bloques con el que todo grupo de t puntos queda dentro de algún bloque. Así, C(7, 3, 2) es el menor número de bloques de tres puntos que cubren todos los pares de siete puntos. Su valor es siete, como se razona en las preguntas siguientes.

### Pregunta 2

Entre siete puntos, ¿cuántos pares hay y cuántos pares cubre un bloque de tres puntos? ¿Qué cota inferior sale de dividir?

**Respuesta**: hay siete por seis entre dos, es decir, 21 pares. Un bloque de tres puntos contiene tres pares. La cota de conteo es 21 entre 3, que es 7, así que hacen falta al menos siete bloques. Verificación: `comb(7,2)` da 21 y `comb(3,2)` da 3.

### Pregunta 3

Calcula la cota de Schönheim para C(7, 3, 2) razonando punto por punto.

**Respuesta**: un punto debe encontrarse con otros seis. Cada bloque donde aparece le aporta dos compañeros, así que debe estar en al menos el techo de 6 entre 2, que es 3 bloques. Con siete puntos hay al menos 7 por 3, es decir, 21 apariciones, y como cada bloque tiene tres puntos, hacen falta al menos 21 entre 3, que son 7 bloques. La recurrencia lo expresa como el techo de 7/3 por L(6, 2, 1), con L(6, 2, 1) igual al techo de 6/2, o sea 3. Resultado: siete.

### Pregunta 4

Comprueba que los bloques {0,1,3}, {1,2,4}, {0,2,5}, {0,4,6}, {1,5,6}, {2,3,6} y {3,4,5} cubren todos los pares de siete puntos. ¿Cuántas veces aparece cada par?

**Respuesta**: cada bloque aporta tres pares y hay siete bloques, es decir, 21 incidencias de par. Como hay exactamente 21 pares posibles, basta comprobar que no hay repeticiones. Al enumerar los pares de cada bloque se obtienen 21 pares distintos, y cada uno aparece una sola vez. Es el plano de Fano, un diseño de Steiner S(2, 3, 7). Verificación: un recuento con `Counter` da 21 pares distintos y el conjunto de multiplicidades es {1}.

### Pregunta 5

Calcula la cota de Schönheim de C(8, 4, 3) y explica si se alcanza.

**Respuesta**: se fija un punto. Los bloques que lo contienen, sin él, deben cubrir todos los pares entre los otros siete puntos con bloques de tres, que es C(7, 3, 2) igual a 7. Cada punto está en al menos 7 bloques, así que hay al menos 8 por 7 igual a 56 apariciones; como cada bloque tiene cuatro puntos, hacen falta 56 entre 4, es decir, 14 bloques. Se alcanza con los 14 conjuntos de cuatro puntos que cumplen una ecuación de paridad sobre las cifras binarias de 0 a 7: cada una de las 56 ternas aparece exactamente una vez. Verificación: el código da 14 bloques, 56 ternas cubiertas y multiplicidades {1}. Por tanto C(8, 4, 3) vale 14.

### Pregunta 6

Para v igual a 9, k igual a 4 y t igual a 2, calcula la cota de conteo y la cota de Schönheim. ¿Qué valor real se encontró por búsqueda y qué indica?

**Respuesta**: hay 36 pares y cada bloque cubre 6, así que la cota de conteo es 6. En Schönheim, cada punto debe encontrarse con 8 y cada bloque le da 3 compañeros, luego está en al menos el techo de 8/3, que es 3 bloques; con 9 puntos hay 27 apariciones y 27 entre 4 es 6,75, que se redondea a 7. La búsqueda exacta realizada con nuestro código (26.694.004 nodos visitados) no halló solución con siete bloques y sí con ocho. Indica que la cota de Schönheim no siempre se alcanza. Como depende del código, conviene contrastarlo con tablas publicadas.

### Pregunta 7

¿Cuál es la diferencia entre una cobertura y un empaquetamiento (packing)? Da el máximo de bloques de un empaquetamiento de pares con seis puntos y bloques de tres.

**Respuesta**: en una cobertura cada grupo aparece al menos una vez y se minimizan los bloques. En un empaquetamiento cada grupo aparece como máximo una vez y se maximizan los bloques. Con seis puntos, cada punto tiene cinco posibles compañeros y cada bloque usa dos, así que aparece en como mucho dos bloques; entonces hay como mucho 6 por 2 entre 3, que son 4 bloques. La búsqueda exhaustiva confirma que 4 se alcanza. Cubrir los mismos pares exige 6 bloques, por lo que aquí empaquetar y cubrir no coinciden.

### Pregunta 8

El algoritmo codicioso obtuvo 7 bloques para (6, 3, 2) y 14 para (8, 4, 3). ¿Qué dice cada resultado sobre el método?

**Respuesta**: en (8, 4, 3) coincide con la cota de Schönheim, 14, así que es óptimo. En (6, 3, 2) el óptimo exacto es 6 (hallado por búsqueda exacta: por ejemplo {0,1,2}, {0,3,4}, {0,1,5}, {1,3,4}, {2,3,5}, {2,4,5}), y el codicioso da 7, un bloque más. Conclusión: el codicioso da una cobertura válida y rápida, pero no garantiza el mínimo. Un tamaño obtenido por un heurístico es una cota superior, nunca una prueba de optimalidad. Los resultados dependen del orden de desempate.

### Pregunta 9

Explica con un ejemplo la diferencia entre «para todo par existe un bloque que lo contiene» y «existe un bloque que contiene a todo par».

**Respuesta**: la primera frase es la cobertura: cada par, por separado, tiene su bloque, y puede ser distinto para cada par. La segunda exigiría un único bloque que contuviera a la vez los 21 pares de siete puntos, lo cual es imposible porque un bloque de tres puntos contiene solo tres pares. El orden de los cuantificadores cambia el significado, y de ahí que la notación sea una clase propia.

### Pregunta 10

Si a los siete bloques del plano de Fano se les quita el bloque {0,1,3}, ¿qué pares quedan sin cubrir? ¿Qué lección se extrae?

**Respuesta**: quedan sin cubrir exactamente {0,1}, {0,3} y {1,3}, los tres pares del bloque eliminado, porque cada par estaba en un solo bloque. Cualquiera de ellos es un contraejemplo de la cobertura. La lección es que un diseño perfecto es frágil: cada bloque es imprescindible. Con bitsets se ve así: la unión de las máscaras de los seis bloques restantes pierde exactamente tres bits.

### Pregunta 11

Los complementos de los siete bloques de Fano son bloques de cuatro puntos. ¿Cuántas veces aparece cada par? ¿Qué ventaja ofrece y qué precio?

**Respuesta**: siete bloques de cuatro puntos contienen 6 pares cada uno, es decir, 42 incidencias de par entre 21 pares; por simetría cada par aparece dos veces. La ventaja es la resiliencia: si falla un bloque, cada par que cubría sigue en otro bloque. El precio es que los bloques son más grandes y el diseño no es mínimo para pares. Además, no sirve como cobertura de ternas: cubre solo 28 de las 35 ternas (comprobado por código).

### Pregunta 12

Para pruebas de software con tres parámetros de dos valores, ¿bastan 4 pruebas para ver todas las parejas de valores? ¿Qué no garantizan?

**Respuesta**: sí. Con las pruebas 000, 011, 101 y 110, cada pareja de columnas muestra las cuatro combinaciones 00, 01, 10 y 11, lo que se comprobó para las tres parejas. Es la mitad de las ocho configuraciones posibles. No garantiza nada sobre fallos que necesiten los tres parámetros a la vez: la fuerza es dos. Además, una matriz de cobertura de pruebas es un objeto emparentado pero distinto de un diseño de cobertura.

### Pregunta 13

Una persona afirma que repartir sus números en bloques «de cobertura» aumenta su probabilidad de acertar en un sorteo aleatorio. ¿Qué respondes?

**Respuesta**: la cobertura no cambia la probabilidad de ningún resultado de un sorteo genuinamente aleatorio. Lo único que garantiza es algo condicional: si el resultado contiene cierto número de elementos elegidos, algún bloque contiene ese grupo. No dice nada de la probabilidad de que eso ocurra. Además, ni la inteligencia artificial ni la computación cuántica predicen sorteos de ese tipo. Este programa no ofrece recomendaciones de juego.

### Pregunta 14

El plano de Fano admite 168 cambios de nombre de los puntos que lo dejan igual. ¿Cuántas versiones distintas del plano existen sobre los mismos siete nombres? ¿Por qué importa en la búsqueda exacta?

**Respuesta**: hay 7 factorial, es decir, 5.040 maneras de reordenar siete puntos. Si 168 de ellas dejan el plano igual, las versiones distintas son 5.040 entre 168, que son 30. Verificación: el código cuenta 168 permutaciones que conservan el conjunto de bloques. En la búsqueda exacta, muchas soluciones son la misma con los puntos renombrados, y eliminar esas simetrías evita explorar 30 copias de lo mismo.

<!-- pie:inicio -->
---

<div align="center">

**[← B12 Conteo avanzado](../B12/README.md) · [↩ Volver a la guía del bloque B13](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B14 Condensación combinatoria →](../B14/README.md)**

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
