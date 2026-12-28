<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B14

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1203 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1203-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B13 Cobertura combinatoria](../B13/README.md) · [↩ Volver a la guía del bloque B14](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B15 Pruebas combinatorias →](../B15/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B14](../../assets/diagramas/paginas/curriculum_b14_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los casos son ficticios y didácticos.

### Pregunta 1

¿Qué significan los tres números de C(v, k, t) y en qué se diferencia ese símbolo de C(v, k) con dos números?

**Respuesta**: En C(v, k, t), v es el tamaño del universo, k el tamaño de cada bloque y t el tamaño de los grupos que deben quedar cubiertos; el valor es el mínimo de bloques necesarios. C(v, k) con dos números es un coeficiente binomial: cuenta las maneras de elegir k elementos de v sin orden. Por ejemplo, C(15, 6) vale 5.005, mientras que C(15, 6, 5) es un mínimo de bloques de un diseño, y su valor exacto debe consultarse en tablas fiables.

### Pregunta 2

Calcula la cota de conteo para v = 7, k = 3, t = 2.

**Respuesta**: Hay C(7, 2) = 21 parejas por cubrir y cada bloque de tres contiene C(3, 2) = 3 parejas. La cota es 21 entre 3 igual a 7. Verificación: `ceil(comb(7,2)/comb(3,2))` da 7. Además existe un diseño de siete bloques que cubre cada pareja exactamente una vez, así que la cota se alcanza.

### Pregunta 3

Calcula la cota de conteo para v = 15, k = 6, t = 5 y explica por qué se redondea hacia arriba.

**Respuesta**: Hay C(15, 5) = 3.003 grupos y cada bloque cubre C(6, 5) = 6. La división da 500,5. No existen medios bloques y con 500 se cubrirían como mucho 3.000 grupos, menos de 3.003, de modo que hacen falta al menos 501. La cota de Schönheim, más fina, da 548.

### Pregunta 4

¿Cubre la colección (1,2,3,4), (1,2,5,6), (3,4,5,6) todas las parejas del universo del uno al seis? ¿Bastarían dos bloques?

**Respuesta**: Sí. Cada una de las 15 parejas aparece en algún bloque: las que están dentro de {1,2}, {3,4} o {5,6} y las que cruzan grupos, repartidas entre los tres bloques. Con dos bloques de cuatro números se cubren como mucho 12 parejas (6 por bloque), menos de 15, así que no bastan. La cota de conteo, 15 entre 6, redondeada hacia arriba, es 3. Se comprobó por búsqueda completa.

### Pregunta 5

Enuncia en forma «si… entonces…» la garantía de un diseño de cobertura C(15, 6, 5) aplicado a un sorteo de seis números.

**Respuesta**: Si al menos cinco de los seis números del sorteo pertenecen al universo reducido de quince, entonces algún bloque del diseño contiene esos cinco y, por tanto, comparte al menos cinco números con el sorteo. Si menos de cinco números caen dentro, la garantía no afirma nada, y eso no la contradice.

### Pregunta 6

Calcula la probabilidad de que los seis números de un sorteo ficticio de 6 entre 49 caigan dentro de un universo reducido fijo de quince.

**Respuesta**: Son C(15, 6) = 5.005 casos favorables entre C(49, 6) = 13.983.816 casos posibles. La fracción simplificada es 65 entre 181.608, cerca de 0,036 %. Verificación con `Fraction(comb(15,6), comb(49,6))`.

### Pregunta 7

Calcula la probabilidad de que al menos cinco de los seis números caigan dentro de ese universo de quince, e interprétala.

**Respuesta**: Exactamente cinco dentro: C(15, 5) por C(34, 1) = 3.003 por 34 = 102.102. Exactamente seis: 5.005. Total 107.107 entre 13.983.816, que simplificado es 1.391 entre 181.608, cerca de 0,766 %, aproximadamente uno de cada 130,6. Interpretación: aunque el diseño sea perfecto, la condición que activa su garantía se da en menos de uno de cada cien sorteos.

### Pregunta 8

Un texto afirma: «con este diseño de cobertura aumenta tu probabilidad de acertar el premio mayor». ¿Qué respuesta merece?

**Respuesta**: Hay que distinguir. Jugar más combinaciones aumenta la probabilidad en proporción lineal, por ejemplo 548 combinaciones tienen 548 entre 13.983.816 de probabilidad conjunta de contener el resultado. Pero esa cifra es la misma para cualquier elección de 548 combinaciones distintas, cubran o no. La estructura de cobertura no añade probabilidad: cubrir no es acertar. Además, ninguna estructura permite predecir un sorteo aleatorio.

### Pregunta 9

¿En qué se diferencia el método de cobertura de la compra exhaustiva? ¿Qué costo abstracto tiene cada uno en el sorteo ficticio de 6 entre 49?

**Respuesta**: La compra exhaustiva toma todas las combinaciones, 13.983.816, y garantiza el acierto total sin necesidad de ningún diseño. Un diseño de cobertura toma muchas menos, por ejemplo del orden de quinientas a setecientas para grupos de cinco dentro de un universo de quince, pero solo promete algo bajo una condición. El costo abstracto se mide en bloques, no en dinero. Son puntos distintos del compromiso entre costo y garantía.

### Pregunta 10

¿Por qué la afirmación «el mínimo es 548» sería incorrecta para C(15, 6, 5) según lo visto en este bloque?

**Respuesta**: Porque 548 es la cota inferior de Schönheim, no una construcción. Una construcción voraz hecha para el bloque da 726. El mínimo real está entre 548 y 726, y su valor exacto debe consultarse en un repositorio de tablas de cobertura, cuya consulta en línea no está verificada aquí. Una cota inferior dice que con menos es imposible, no que se pueda con tantos.

### Pregunta 11

Para v = 15 y k = 6, calcula las cotas de conteo para t = 2, 3, 4 y 5 y comenta la tendencia.

**Respuesta**: Son 105 entre 15 = 7; 455 entre 20 = 22,75, es decir 23; 1.365 entre 15 = 91; y 3.003 entre 6 = 500,5, es decir 501. Cada paso de t multiplica el costo por un factor de entre tres y seis aproximadamente. Prometer más coincidencias sale mucho más caro.

### Pregunta 12

Dos artículos de prensa dan la misma cifra para un hecho histórico del tema y ambos citan a un tercero. ¿Cuántas fuentes independientes hay y qué conclusión cabe?

**Respuesta**: Hay una sola fuente independiente: el tercero. Los artículos repiten, no confirman. La conclusión se limita al grado de confianza de esa fuente, y se anota que debe consultarse la fuente primaria. La repetición no es evidencia adicional.

### Pregunta 13

Un método coincide en el tiempo con una mejora de resultados, pero a la vez cambiaron las reglas del juego. ¿Cómo se razona?

**Respuesta**: La sucesión en el tiempo no prueba causa. Hay una explicación rival, el cambio de reglas, que altera el espacio muestral y por tanto las probabilidades. Hay que comparar con las reglas vigentes antes y después, listar otras explicaciones posibles y no atribuir el cambio al método sin evidencia que descarte las demás.

### Pregunta 14

Con un universo reducido de nueve números dentro de doce, y un sorteo ficticio de cuatro números, calcula la probabilidad de que caigan al menos tres dentro.

**Respuesta**: Total C(12, 4) = 495. Exactamente cuatro dentro: C(9, 4) = 126. Exactamente tres dentro: C(9, 3) por C(3, 1) = 84 por 3 = 252. Favorables: 378. La probabilidad es 378 entre 495, que simplificada es 42 entre 55, cerca de 76,4 %. Verificación con `Fraction` y `comb`.

<!-- pie:inicio -->
---

<div align="center">

**[← B13 Cobertura combinatoria](../B13/README.md) · [↩ Volver a la guía del bloque B14](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B15 Pruebas combinatorias →](../B15/README.md)**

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
