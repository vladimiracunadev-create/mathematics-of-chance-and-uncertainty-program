<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 06 — Conjuntos y relaciones

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 117 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-117-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B05 Lógica y demostración](../B05/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B07 Teoría de números →](../B07/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 06 — Conjuntos y relaciones](../../assets/diagramas/bloques/B06.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Un conjunto es una colección de objetos que se puede reconocer sin ambigüedad. Eso es todo. Los objetos pueden ser números, personas, cartas de una baraja, resultados de un dado o incluso otros conjuntos. Lo único que se exige es que, dado un objeto cualquiera, se pueda decir si pertenece o no a la colección.

Parece poco, pero casi toda la matemática posterior se escribe con este lenguaje. Una probabilidad se asigna a un suceso, y un suceso no es más que un conjunto de resultados posibles. Para hablar de «sacar par o sacar más de cuatro» hay que saber qué es una unión. Para hablar de «sacar par y múltiplo de tres» hay que saber qué es una intersección. Para hablar de «no sacar un seis» hay que saber qué es un complemento. Este bloque enseña esas palabras y las reglas con que se combinan.

La segunda mitad del título, las relaciones, habla de cómo se conectan los elementos entre sí. Una relación es una regla que dice qué pares de objetos están emparentados: «es menor que», «es divisible por», «vive en la misma ciudad que», «tiene el mismo resto al dividir entre tres». Algunas relaciones agrupan los objetos en cajas separadas, y se llaman equivalencias. Otras los ordenan, y se llaman órdenes. Entender cuándo una relación hace una cosa y cuándo hace otra es una de las ideas más útiles de todo el programa.

El bloque termina con una pregunta que desconcierta a casi todo el mundo la primera vez: ¿cuántos elementos tiene un conjunto infinito? Resulta que no todos los infinitos son iguales. Hay conjuntos infinitos que se pueden listar uno tras otro, como los números naturales, y hay otros que no se pueden listar de ninguna manera, como los puntos de un segmento. Esa diferencia no es un capricho filosófico. Más adelante explicará por qué hay que ser cuidadoso al definir qué sucesos tienen probabilidad cuando los resultados posibles son infinitos.

La justificación del bloque dentro del programa es breve: las relaciones y cardinalidades fundamentan diseños combinatorios y eventos medibles. Dicho en lenguaje llano, aquí se aprende a contar bien y a describir bien. Contar bien, porque el conteo es en el fondo un asunto de comparar conjuntos. Describir bien, porque un suceso mal descrito conduce a una probabilidad mal calculada.

Este documento es una guía de estudio. Explica con calma lo que se estudia en cada clase, cómo se enlazan las ideas y qué se espera que domines al final. Puedes leerlo de corrido, como un pequeño libro, o volver a una sección cuando una clase se te resista. Los números de los ejemplos se han comprobado con código, de modo que puedes confiar en las cifras.

Una advertencia honesta sobre el estado del trabajo. El temario de las veintiuna clases está revisado, pero todas ellas son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí no es una clase terminada ni revisada por una persona independiente, sino la explicación del temario que esas clases desarrollarán.

## Por qué está en ese lugar de la ruta

El bloque tiene como prerrequisito a [B05](../B05/README.md), el de lógica y demostración. No es casualidad. Para trabajar con conjuntos hace falta saber leer afirmaciones del tipo «para todo elemento», «existe un elemento», «si… entonces…» y «si y solo si». Cuando se escribe que un conjunto está contenido en otro, se está diciendo en realidad que todo elemento del primero es también elemento del segundo, y eso es una implicación lógica. Cuando se demuestra que dos conjuntos son iguales, se prueba una doble implicación. La lógica es el motor y los conjuntos son el material con el que se trabaja.

Si vienes de B05, notarás que las conectivas lógicas tienen una traducción casi exacta. La conjunción «y» se corresponde con la intersección. La disyunción «o» se corresponde con la unión. La negación «no» se corresponde con el complemento. Esa correspondencia no es una coincidencia: es una de las razones por las que el álgebra de conjuntos y el álgebra de la lógica se parecen tanto, y por las que las leyes que se aprendieron en un bloque se reconocen en el otro.

Piensa en una cocina. Antes de preparar una receta compleja conviene tener ordenados los ingredientes en recipientes etiquetados. Los conjuntos son esos recipientes. Los bloques posteriores del programa, sobre todo los de conteo y de probabilidad, van a mezclar ingredientes sin parar, y es imprescindible saber exactamente qué contiene cada recipiente y qué ocurre al combinar dos de ellos.

Hay otra razón de ubicación, más técnica. Los bloques de [Funciones y cálculo](../B03/README.md) y de [Álgebra lineal](../B04/README.md) ya han usado conjuntos de manera informal: dominios, imágenes, espacios de vectores. Aquí se ordena y se formaliza ese uso. Por eso las clases de funciones inyectivas, sobreyectivas y biyectivas aparecen en la segunda mitad del bloque, como puente entre lo ya visto y la teoría de la cardinalidad.

Por último, el bloque abre la puerta a lo que viene después. Las particiones preparan el conteo por casos. Las cardinalidades preparan la idea de «cuántos resultados hay». Los órdenes y las relaciones de incidencia reaparecen en grafos y en diseños combinatorios. Y la distinción entre infinito numerable y no numerable será la semilla de la teoría de la medida, que decide qué conjuntos de resultados son «medibles», es decir, qué conjuntos admiten una probabilidad bien definida.

## Antes de empezar

Si has superado el bloque de lógica, estás en condiciones de empezar. Conviene que recuerdes tres cosas: cómo se lee un cuantificador, cómo se prueba una implicación y cómo se prueba una doble implicación. También ayuda saber qué es un contraejemplo, porque en este bloque se usan muchísimo para mostrar que una afirmación general es falsa.

Hay tres hábitos que te harán la vida más fácil. El primero es dibujar. Un diagrama de Venn, una tabla de pares o un esquema de flechas aclaran en segundos lo que una definición tarda en transmitir. El segundo es probar con conjuntos pequeños. Casi cualquier afirmación sobre conjuntos se puede comprobar primero con tres o cuatro elementos, y esa comprobación detecta la mayoría de los errores. El tercero es escribir siempre el universo, es decir, el conjunto grande dentro del cual se trabaja, porque sin él el complemento no tiene sentido.

También usaremos Python como cuaderno de comprobación. Los fragmentos son cortos. Se emplean los conjuntos nativos del lenguaje, con sus operadores de unión, intersección y diferencia, y alguna función del módulo de combinatoria. No hace falta saber programar: basta con leer el resultado y compararlo con el que obtuviste a mano.

Una nota sobre la notación. Los símbolos se explican la primera vez que aparecen y se repiten en el glosario del final. Para ir fijando la idea, adelantamos los básicos: `x ∈ A` se lee «x pertenece a A», `A ⊆ B` se lee «A está contenido en B», `A ∪ B` es la unión, `A ∩ B` es la intersección, `A \ B` es la diferencia y `|A|` es el número de elementos de A. Cuando escribamos esos símbolos dentro del texto, los acompañaremos de su lectura en palabras.

Y una cuestión de ánimo. Muchas personas encuentran «abstracta» esta parte de las matemáticas porque se la presentaron como un cúmulo de símbolos. Aquí haremos el camino inverso: primero la imagen o el ejemplo cotidiano, luego la definición, después las propiedades y, al final, el error típico. Si una definición te parece rara, probablemente es porque su gracia está en lo que impide, no en lo que permite. Pregúntate siempre qué casos deja fuera.

## Mapa del bloque

El bloque tiene veintiuna clases en dos fases. La primera fase, el núcleo conceptual, reúne diez clases que construyen las ideas básicas: pertenencia, subconjuntos, unión, intersección, complemento, producto cartesiano, relaciones, equivalencias, órdenes y cardinalidad. La segunda fase, de profundización y transferencia, reúne once clases que afinan lo anterior, lo conectan con las funciones y lo llevan hasta el infinito: familias indexadas, particiones, álgebra de conjuntos, diagramas de Venn y sus límites, funciones inyectivas y sobreyectivas, biyecciones, numerabilidad, conjunto potencia, órdenes parciales, conjuntos no numerables y relaciones de incidencia.

Esto responde a una pregunta natural: ¿cuántas clases hay en el bloque? Veintiuna. No hay clases «grandes» y «pequeñas» escondidas: cada una tiene su ficha y su tema. Los identificadores del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19) por una herencia de la numeración del programa; los de la profundización avanzan de uno en uno (C21 a C31). El orden de estudio lo marca la secuencia de la tabla, no el número.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Una flecha se lee «ayuda a entender a».

```mermaid
flowchart TD
  P[Pertenencia] --> S[Subconjuntos]
  S --> U[Unión]
  S --> I[Intersección]
  U --> C[Complemento]
  I --> C
  C --> AL[Álgebra de conjuntos]
  U --> AL
  I --> AL
  AL --> V[Diagramas de Venn y límites]
  S --> FI[Familias indexadas]
  P --> PC[Producto cartesiano]
  PC --> R[Relaciones]
  R --> EQ[Equivalencias]
  R --> OR[Órdenes]
  EQ --> PA[Particiones y clases]
  OR --> OP[Órdenes parciales y Hasse]
  R --> INC[Relaciones de incidencia]
  R --> FU[Funciones inyectivas y sobreyectivas]
  FU --> BI[Biyecciones]
  BI --> CA[Cardinalidad]
  CA --> NU[Conjuntos numerables]
  S --> PO[Conjunto potencia]
  PO --> NN[Conjuntos no numerables]
  NU --> NN
```

Lee el diagrama de arriba abajo. La pertenencia y los subconjuntos son la base. De ahí salen dos ramas. La rama de las operaciones lleva a la unión, la intersección, el complemento y el álgebra de conjuntos. La rama de los pares lleva al producto cartesiano, las relaciones y, de ellas, a las equivalencias, los órdenes y las funciones. Las dos ramas se juntan al final, en la cardinalidad y el infinito, porque comparar tamaños exige usar funciones entre conjuntos.

La primera figura muestra una situación concreta con dos conjuntos que se solapan: los múltiplos de 2 y los múltiplos de 3 entre 1 y 30. Es un diagrama de Venn, la herramienta visual por excelencia de las primeras clases.

![Diagrama de Venn de los múltiplos de 2 y de 3 entre 1 y 30, con el número de elementos de cada región](../../assets/diagrams/B06/01-venn-multiplos.svg)

Fíjate en cómo el rectángulo representa el universo y los dos círculos, los conjuntos. Hay cuatro regiones: solo en el primero, en ambos, solo en el segundo y en ninguno. Las cifras 10, 5, 5 y 10 suman 30, el total del universo. Volveremos sobre este dibujo en el primer ejemplo guiado, donde se usa para comprobar que `|B ∪ C| = |B| + |C| − |B ∩ C|`.

La segunda figura cambia de tema y enseña un orden. Es un diagrama de Hasse de los divisores de 12 con la relación «divide a». Lo importante es que no todos los elementos se pueden comparar entre sí: el 4 y el 6 quedan al mismo nivel y sin línea que los una.

![Diagrama de Hasse de los divisores de 12 con la relación de divisibilidad](../../assets/diagrams/B06/02-hasse-divisores-12.svg)

Lo que enseña la figura es la diferencia entre un orden total, donde dos elementos cualesquiera se pueden comparar, y un orden parcial, donde puede haber pares sin comparación. En una fila de personas ordenadas por estatura todos se comparan. En el reparto de tareas «esta debe hacerse antes que aquella» muchas parejas quedan sin relación. Esa segunda situación es más frecuente de lo que parece.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B06-C01 — Pertenencia](B06-C01.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C03 — Subconjuntos](B06-C03.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C05 — Unión](B06-C05.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C07 — Intersección](B06-C07.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C09 — Complemento](B06-C09.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C11 — Producto cartesiano](B06-C11.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C13 — Relaciones](B06-C13.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C15 — Equivalencias](B06-C15.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C17 — Órdenes](B06-C17.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C19 — Cardinalidad](B06-C19.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C21 — Familias indexadas de conjuntos](B06-C21.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C22 — Particiones y clases de equivalencia](B06-C22.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C23 — Álgebra de conjuntos](B06-C23.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C24 — Diagramas de Venn y límites](B06-C24.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C25 — Funciones inyectivas y sobreyectivas](B06-C25.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C26 — Biyecciones](B06-C26.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C27 — Conjuntos numerables](B06-C27.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C28 — Conjunto potencia](B06-C28.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C29 — Órdenes parciales y diagramas de Hasse](B06-C29.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C30 — Conjuntos no numerables](B06-C30.md) | 📝 ficha (por desarrollar) | B05 |
| [B06-C31 — Relaciones de incidencia](B06-C31.md) | 📝 ficha (por desarrollar) | B05 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar; lo que sigue explica su contenido previsto, no un texto ya escrito.

### B06-C01 — Pertenencia

La pregunta de esta clase es cómo se dice, sin ambigüedad, que un objeto forma parte de una colección. La idea central es la relación de pertenencia: `x ∈ A` afirma que x es un elemento de A, y `x ∉ A` afirma lo contrario. Un conjunto queda definido por sus elementos y por nada más. No importa el orden en que se listen ni cuántas veces se repitan: `{1, 2, 2, 3}` y `{3, 1, 2}` son el mismo conjunto. Un ejemplo breve: el número 7 pertenece al conjunto de los números primos, pero el 9 no. Lo que más cuesta es distinguir un elemento de un conjunto que lo contiene: `2` y `{2}` son objetos distintos, y `{2}` pertenece a `{{2}, 3}` mientras que `2` no. También cuesta aceptar el conjunto vacío, que existe y no tiene elementos. La clase conecta con lógica de B05, porque «pertenecer» es el predicado básico, y prepara la siguiente, que habla de contención.

### B06-C03 — Subconjuntos

Aquí la pregunta es cuándo una colección está dentro de otra. Se dice que A es subconjunto de B, y se escribe `A ⊆ B`, si todo elemento de A es también elemento de B. La idea central es que esta definición es una implicación: «si x está en A, entonces x está en B». Un ejemplo breve: los números pares entre 1 y 30 son un subconjunto de los números entre 1 y 30. Lo difícil es notar que el conjunto vacío es subconjunto de cualquier conjunto, porque no hay ningún elemento que pueda incumplir la condición, y que todo conjunto es subconjunto de sí mismo. Hay que distinguir también contención en sentido amplio (`⊆`) y propia (`⊂` o `⊊`, según el libro). Para probar que dos conjuntos son iguales se prueba la doble contención: `A ⊆ B` y `B ⊆ A`. Esa técnica, heredada de la lógica, se usará en todo el bloque. La clase conecta con pertenencia, con el conjunto potencia y con el álgebra de conjuntos.

### B06-C05 — Unión

La pregunta de esta clase es cómo se reúnen dos colecciones en una sola. La unión `A ∪ B` contiene los elementos que están en A, en B o en ambos. La idea central es que la «o» matemática es inclusiva: se cumple también cuando valen las dos cosas. Un ejemplo breve: la unión de los múltiplos de 2 y de los múltiplos de 3 entre 1 y 30 tiene 20 elementos, y no 25, porque los cinco múltiplos de seis aparecen en ambos y solo cuentan una vez. Lo que suele costar es el conteo: sumar los tamaños sin descontar lo repetido es el error clásico. La clase conecta con la disyunción de B05, con la intersección, que da la corrección al contar, y con la clase de álgebra de conjuntos, donde la unión obedece leyes ordenadas.

### B06-C07 — Intersección

Esta clase responde a qué tienen en común dos colecciones. La intersección `A ∩ B` contiene los elementos que están a la vez en A y en B. La idea central es que corresponde a la conjunción «y»: pedir dos condiciones al mismo tiempo achica el conjunto. Un ejemplo breve: los números del 1 al 30 que son múltiplos de 2 y de 3 son los múltiplos de 6, que son cinco. Se dice que dos conjuntos son disjuntos cuando su intersección es vacía, y esa idea será crucial para sumar probabilidades de sucesos que no pueden ocurrir juntos. Lo que cuesta es confundir «y» con «o» al traducir una frase del lenguaje común, que a veces dice «y» queriendo decir «o». La clase conecta con la unión mediante la fórmula de inclusión y exclusión para dos conjuntos y con la futura regla de la suma en probabilidad.

### B06-C09 — Complemento

La pregunta de esta clase es qué queda fuera de un conjunto. El complemento de A, que se escribe `Aᶜ` o `A'` según el texto, contiene los elementos del universo que no están en A. La idea central es que el complemento depende del universo: el complemento de «los pares» es «los impares» si hablamos de enteros, pero sería otra cosa si habláramos de números reales. Un ejemplo breve: en el universo del 1 al 30, el complemento de los múltiplos de 2 son los 15 impares. También se estudia la diferencia `A \ B`, los elementos de A que no están en B. Lo que cuesta es olvidar fijar el universo y calcular un complemento sin referencia. La clase conecta con la negación lógica y con la regla del complemento en probabilidad: la probabilidad de que algo no ocurra se obtiene restando a uno la probabilidad de que ocurra.

### B06-C11 — Producto cartesiano

Esta clase pregunta cómo se forman parejas ordenadas con elementos de dos conjuntos. El producto cartesiano `A × B` es el conjunto de todos los pares `(a, b)` con a en A y b en B. La idea central es que el orden importa: `(1, 2)` y `(2, 1)` son pares distintos. Un ejemplo breve: si A tiene 3 elementos y B tiene 4, entonces `A × B` tiene 12 pares, porque por cada elección del primer elemento hay cuatro del segundo. La cuenta funciona como una tabla de doble entrada. Lo que cuesta es entender por qué un par ordenado no es lo mismo que un conjunto de dos elementos, y generalizar a tres o más factores. La clase conecta con los planos coordenados de B03, con las relaciones, que serán subconjuntos del producto, y con el principio multiplicativo del conteo en B11.

### B06-C13 — Relaciones

La pregunta es cómo se formaliza una conexión entre elementos. Una relación de A en B es un subconjunto de `A × B`: la lista de los pares que cumplen la conexión. La idea central es que una relación no es una fórmula, sino la colección de pares emparentados. Un ejemplo breve: en `{1, 2, 3, 4}`, la relación «divide a» contiene los pares `(1,1)`, `(1,2)`, `(2,4)`, etc. Se estudian propiedades que una relación puede tener: reflexiva, simétrica, antisimétrica y transitiva. Lo que cuesta es leerlas con exactitud, porque cada una es una afirmación con cuantificadores. Por ejemplo, la simétrica dice que si `a R b` entonces `b R a`, y basta un par sin su recíproco para que falle. La clase conecta con las dos siguientes: según qué propiedades se combinen, aparecen las equivalencias o los órdenes.

### B06-C15 — Equivalencias

Esta clase responde cuándo dos objetos se pueden considerar «lo mismo» para un propósito. Una relación de equivalencia es reflexiva, simétrica y transitiva. La idea central es que estas tres propiedades obligan a que los elementos se reúnan en grupos separados, sin cabos sueltos. Un ejemplo breve: dos enteros son equivalentes si dejan el mismo resto al dividir entre 3; así, 1, 4, 7 y 10 caen en el mismo grupo. Lo que cuesta es comprobar la transitividad y no confundir una equivalencia con la igualdad: la igualdad es una equivalencia, pero hay muchas más. La clase conecta con la aritmética modular de B07 y se profundiza en la clase de particiones, que muestra el otro lado de la misma moneda.

### B06-C17 — Órdenes

La pregunta de esta clase es cómo se formaliza «ir antes» o «ser menor». Una relación de orden es reflexiva, antisimétrica y transitiva. La idea central es que la antisimetría impide que dos elementos distintos se precedan mutuamente. Un ejemplo breve: el «menor o igual» entre números cumple las tres propiedades; el «divide a» entre enteros positivos también. Un orden es total si cualquier par de elementos se puede comparar. Lo que cuesta es aceptar que «divide a» no es total: ni 4 divide a 6 ni 6 divide a 4. También cuesta distinguir el orden amplio (menor o igual) del estricto (menor). La clase conecta con la recta numérica de B01 y se retoma, con dibujo incluido, en la clase de órdenes parciales y diagramas de Hasse.

### B06-C19 — Cardinalidad

La pregunta de esta clase es cuántos elementos tiene un conjunto y cómo se comparan tamaños sin contar. En un conjunto finito, el cardinal `|A|` es el número de elementos. La idea central es que dos conjuntos tienen el mismo tamaño si se pueden emparejar uno a uno, sin sobras. Un ejemplo breve: en un salón con todas las sillas ocupadas, hay tantas personas como sillas aunque nadie haya contado. Lo que cuesta es que esta idea, tan natural en lo finito, se vuelve contraintuitiva en lo infinito, donde un conjunto puede emparejarse con una parte propia de sí mismo. La clase conecta con la inclusión y exclusión de la unión y la intersección, con el conteo de B11 y con las biyecciones, que son la herramienta técnica para emparejar.

### B06-C21 — Familias indexadas de conjuntos

Esta clase responde a cómo manejar muchos conjuntos a la vez con una sola notación. Una familia indexada asigna a cada índice i de un conjunto de índices I un conjunto `Aᵢ`. La idea central es generalizar la unión y la intersección a cualquier cantidad de conjuntos: la unión reúne lo que está en alguno, la intersección lo que está en todos. Un ejemplo breve: sea `Aₙ` el conjunto de múltiplos de n entre 1 y 30, para n de 2 a 5. La unión de los cuatro tiene 22 elementos y su intersección es vacía, porque ningún número del 1 al 30 es múltiplo de 2, 3, 4 y 5 a la vez. Lo que cuesta es leer bien «algún» y «todos» en la notación con subíndices. La clase conecta con los cuantificadores de B05, con las particiones y con la futura teoría de la medida.

### B06-C22 — Particiones y clases de equivalencia

La pregunta es cómo se corta un conjunto en trozos sin solapamientos ni huecos. Una partición es una familia de subconjuntos no vacíos, disjuntos dos a dos, cuya unión es el conjunto entero. La idea central es el teorema que une esta clase con la de equivalencias: toda equivalencia produce una partición, y toda partición produce una equivalencia. Los trozos de la partición son las clases de equivalencia. Un ejemplo breve: los restos módulo 3 parten los enteros en tres clases. Lo que cuesta es pasar con soltura de un punto de vista al otro y entender qué significa «elegir un representante» de una clase. La clase conecta con el conteo por casos de B11 y B12, y con la idea de que un suceso y su complemento forman una partición del espacio de resultados.

### B06-C23 — Álgebra de conjuntos

Esta clase pregunta qué leyes cumplen las operaciones y cómo se usan para simplificar y demostrar. Se estudian la conmutatividad, la asociatividad, la distributividad de la unión sobre la intersección y viceversa, las leyes de identidad y las leyes de De Morgan, que dicen que el complemento de una unión es la intersección de los complementos, y a la inversa. Un ejemplo breve: en el universo del 1 al 30, los números que no son múltiplos de 2 ni de 3 son 10, tanto si se calcula el complemento de la unión como si se intersectan los dos complementos. Lo que cuesta es demostrar igualdades sin apoyarse únicamente en un dibujo. La clase conecta con la lógica proposicional de B05, donde las mismas leyes aparecen con las conectivas, y con el cálculo de probabilidades de sucesos compuestos.

### B06-C24 — Diagramas de Venn y límites

La pregunta es hasta dónde ayuda dibujar. Los diagramas de Venn muestran de golpe las regiones que resultan de superponer conjuntos. La idea central es que son una excelente herramienta de exploración, pero no una demostración. Con dos y tres conjuntos funcionan muy bien. Con cuatro, los círculos ya no alcanzan para dibujar todas las regiones posibles, y hay que recurrir a formas más complejas. Un ejemplo breve: tres círculos dejan ocho regiones, contando la de fuera. Lo que cuesta es resistirse a deducir una propiedad general a partir de un dibujo particular, donde los tamaños o las posiciones pueden sugerir algo falso. La clase conecta con el álgebra de conjuntos, que aporta la demostración que el dibujo no da, y con las tablas de contingencia de la estadística descriptiva.

### B06-C25 — Funciones inyectivas y sobreyectivas

Esta clase responde cómo una función puede repartir sus entradas. Una función de A en B asigna a cada elemento de A exactamente un elemento de B. Es inyectiva si elementos distintos van a imágenes distintas, es decir, sin colisiones. Es sobreyectiva si todo elemento de B recibe alguna flecha, es decir, sin sobras. Un ejemplo breve: hay 360 funciones inyectivas de un conjunto de 4 elementos en uno de 6, y 36 funciones sobreyectivas de uno de 4 elementos en uno de 3. Lo que cuesta es retener cuál es cuál, y comprobar cada propiedad con un argumento y no con un par de ejemplos. La clase conecta con las funciones de B03, con el principio del palomar y con las biyecciones, que combinan las dos propiedades.

### B06-C26 — Biyecciones

La pregunta es cuándo dos conjuntos son, a efectos de tamaño, el mismo. Una biyección es una función inyectiva y sobreyectiva a la vez: empareja cada elemento con uno y solo uno del otro conjunto. La idea central es que una biyección tiene inversa, de modo que se puede ir y volver sin pérdida. Un ejemplo breve: la regla que envía cada entero n a `2n` si n no es negativo y a `−2n − 1` si es negativo es una biyección entre los enteros y los naturales. Lo que cuesta es construir biyecciones explícitas y comprobar que son ambas cosas. La clase conecta con la cardinalidad, porque «tener el mismo tamaño» se define con biyecciones, y con los conjuntos numerables, que son los que se pueden emparejar con los naturales.

### B06-C27 — Conjuntos numerables

Esta clase se pregunta qué significa poder listar un conjunto infinito. Un conjunto es numerable si se puede emparejar con los números naturales, es decir, si sus elementos pueden ponerse en una lista infinita donde cada uno aparece en un lugar concreto. La idea central es que ser infinito no basta para ser «grande»: los enteros, los pares y las fracciones son numerables. Un ejemplo breve: la fórmula `(a + b)(a + b + 1)/2 + b` recorre en diagonal todas las parejas de naturales y asigna a cada una un lugar distinto de la lista. Lo que cuesta es aceptar que los enteros no son «el doble» que los naturales y que las fracciones no son «más» que los enteros. La clase conecta con las biyecciones, con la cardinalidad y con la siguiente de infinitos mayores.

### B06-C28 — Conjunto potencia

La pregunta es cuántos subconjuntos tiene un conjunto. El conjunto potencia de A es el conjunto formado por todos los subconjuntos de A, incluidos el vacío y el propio A. La idea central es que, si A tiene n elementos, el conjunto potencia tiene `2ⁿ`, porque cada elemento puede estar o no estar. Un ejemplo breve: un conjunto de 3 elementos tiene 8 subconjuntos, repartidos por tamaño como 1, 3, 3 y 1. Lo que cuesta es no olvidar el vacío y el conjunto completo, y distinguir pertenencia de contención al hablar de «subconjuntos de subconjuntos». La clase conecta con la combinatoria de B11, con los sucesos de un espacio de probabilidad, que forman justamente un conjunto potencia en el caso finito, y con el teorema de Cantor de la clase de no numerables.

### B06-C29 — Órdenes parciales y diagramas de Hasse

Esta clase responde cómo se dibuja un orden en el que no todo se compara. Un orden parcial es una relación reflexiva, antisimétrica y transitiva; el diagrama de Hasse lo representa con puntos y líneas, sin flechas ni líneas redundantes, de modo que «mayor» queda más arriba. La idea central es que basta con dibujar los pasos inmediatos, porque el resto se deduce por transitividad. Un ejemplo breve: en los divisores de 12, el diagrama tiene 6 nodos y 7 líneas, y el 4 y el 6 quedan sin comparar. Lo que cuesta es distinguir elemento maximal de elemento máximo, y minimal de mínimo. La clase conecta con la clase de órdenes, con la figura de este bloque y con la organización de tareas con dependencias.

### B06-C30 — Conjuntos no numerables

La pregunta es si existen infinitos que no se pueden listar. La respuesta es que sí. La idea central es el argumento diagonal de Cantor: dada cualquier lista de secuencias de ceros y unos, se construye una secuencia que difiere de la primera en el primer lugar, de la segunda en el segundo y así sucesivamente, de modo que no figura en la lista. Un ejemplo breve con cuatro filas de cuatro cifras muestra cómo se fabrica la secuencia nueva. De ahí se concluye que los números reales no son numerables. También se estudia el teorema de Cantor: el conjunto potencia de A siempre es estrictamente mayor que A. Lo que cuesta es la lógica del argumento, que no exhibe un número que falte sino que refuta la posibilidad de la lista. La clase conecta con el conjunto potencia y con la teoría de la medida del programa.

### B06-C31 — Relaciones de incidencia

Esta clase pregunta cómo se describe, con conjuntos, qué elemento pertenece o toca a qué otro. Una relación de incidencia conecta objetos de dos tipos, por ejemplo puntos y líneas, y dice cuál está en cuál. La idea central es que muchas estructuras combinatorias se describen con esa sola relación. Un ejemplo breve: el plano de Fano tiene 7 puntos y 7 líneas de tres puntos cada una; cada punto está en tres líneas y dos líneas cualesquiera comparten exactamente un punto, y las 21 incidencias se pueden organizar en una tabla de ceros y unos. Lo que cuesta es pasar de la lista de pares a la tabla, y razonar sobre propiedades globales mirando solo la incidencia. La clase conecta con los diseños combinatorios, con la cobertura combinatoria de B13 y con los grafos de B08.

## Conceptos clave paso a paso

### Un conjunto es lo que contiene

Imagina una caja con una lista pegada fuera. Si la lista dice «1, 2, 3», la caja contiene esos tres números. Si la reescribes como «3, 2, 1» o repites el 2, la caja es la misma. Un conjunto no recuerda orden ni repeticiones, solo qué hay dentro. Por eso dos conjuntos son iguales cuando tienen exactamente los mismos elementos, y por eso para probar una igualdad se prueban las dos contenciones.

La analogía tiene un límite. Una caja real puede tener objetos repetidos, y en matemáticas eso se modela con otra cosa, llamada multiconjunto, donde sí importa cuántas veces aparece cada elemento. En este bloque no la necesitamos, pero conviene saber que existe cuando una situación cotidiana no encaja con un conjunto.

### Describir un conjunto de dos maneras

Hay dos formas de dar un conjunto. La primera es por extensión: se escribe la lista, como `{2, 4, 6}`. La segunda es por comprensión: se escribe una propiedad que cumplen los elementos, como «los enteros pares entre 1 y 6». La primera es cómoda cuando hay pocos elementos y la segunda es imprescindible cuando hay muchos o infinitos. La comprensión es además la que conecta con la lógica: un conjunto se define por un predicado, y los elementos del conjunto son los objetos que lo hacen verdadero.

### Operaciones: unión, intersección, complemento y diferencia

Las operaciones se pueden entender como tres preguntas sobre cada elemento del universo. ¿Está en A o en B? Es la unión. ¿Está en A y en B? Es la intersección. ¿No está en A? Es el complemento. La diferencia `A \ B` pregunta «¿está en A pero no en B?», que es lo mismo que intersectar A con el complemento de B.

Una forma útil de pensar es la tabla de pertenencia. Para cada elemento se anota con un uno si está en el conjunto y con un cero si no. Entonces la unión es el máximo de los dos números, la intersección es el mínimo y el complemento es «uno menos». Esa tabla recuerda mucho a las tablas de verdad de B05, y no es por azar: son el mismo cálculo escrito con otro vocabulario.

### El universo y la diferencia entre complemento y diferencia

El complemento solo existe respecto de un universo. Decir «el complemento de los pares» sin más es una frase incompleta. La diferencia, en cambio, no necesita universo: `A \ B` está bien definida siempre. Es útil recordar que el complemento de A es la diferencia `U \ A`, donde U es el universo. Quien confunde las dos nociones acaba usando un complemento donde no hay universo claro, y obtiene resultados que cambian al cambiar de contexto sin que nadie lo note.

### Contar con inclusión y exclusión

Cuando se suman los tamaños de dos conjuntos, los elementos comunes se cuentan dos veces. Para corregirlo se resta una vez la intersección: `|A ∪ B| = |A| + |B| − |A ∩ B|`. La imagen es la de dos grupos de invitados que se solapan. Si cuentas por separado a los del grupo de la familia y a los del grupo del trabajo, quien pertenece a los dos se te cuenta dos veces. Para tres conjuntos se suman los tres tamaños, se restan las tres intersecciones por parejas y se vuelve a sumar la intersección de los tres. No la desarrollaremos aquí: basta con captar que los signos alternan para corregir sobreconteos y subconteos sucesivos.

### Pares ordenados y producto cartesiano

Un par ordenado `(a, b)` recuerda quién va primero. Es la diferencia entre «la cita de Ana con Bruno» y «la cita de Bruno con Ana» cuando el papel de cada uno importa. El producto cartesiano reúne todos los pares posibles con primer elemento de un conjunto y segundo del otro. Si el primero tiene m elementos y el segundo n, el producto tiene `m · n`, porque cada elección del primer elemento se combina con las n elecciones del segundo. Esta es la versión conjuntista del principio multiplicativo del conteo.

### Una relación es un conjunto de pares

La idea más importante de la segunda parte del bloque es que una relación no necesita fórmula: es simplemente un subconjunto del producto cartesiano. Quien dice «a está relacionado con b» está diciendo que el par `(a, b)` pertenece a ese subconjunto. Esa decisión técnica tiene una ventaja enorme. Permite hablar de cualquier relación con las mismas herramientas que se usan para cualquier conjunto: se pueden unir, intersectar, contar.

Se miran después cuatro propiedades. Reflexiva: todo elemento está relacionado consigo mismo. Simétrica: si a se relaciona con b, entonces b con a. Antisimétrica: si a se relaciona con b y b con a, entonces a y b son el mismo elemento. Transitiva: si a se relaciona con b y b con c, entonces a se relaciona con c. Cada propiedad pide algo distinto, y cada una se refuta con un solo contraejemplo.

### Equivalencia y partición: dos caras de una misma idea

Una equivalencia es una relación reflexiva, simétrica y transitiva. Una partición es una división del conjunto en trozos no vacíos, sin solapes y sin huecos. El teorema central dice que son lo mismo vistas desde ángulos distintos. Dada una equivalencia, los trozos son las clases de equivalencia: la clase de x contiene todo lo equivalente a x. Dada una partición, se define «equivalente» como «pertenece al mismo trozo».

La razón de fondo es que la simetría y la transitividad impiden que las clases se solapen sin coincidir, y la reflexividad impide que algún elemento quede sin clase. Si tres elementos a, b y c cumplen `a ~ b` y `b ~ c`, la transitividad obliga a que `a ~ c`, y los tres caen en una misma caja. Esa maquinaria es la que justifica, por ejemplo, tratar «los números con el mismo resto» como un solo objeto.

### Orden total y orden parcial

Un orden pone «antes» y «después» entre los elementos. Es total cuando cualquier par de elementos distintos se puede comparar. Es parcial cuando algunos pares quedan sin comparar. El orden usual de los números es total. La divisibilidad es parcial. La inclusión de conjuntos también es parcial: `{1}` y `{2}` no se contienen mutuamente. Un diagrama de Hasse dibuja un orden parcial con lo mínimo imprescindible, y por eso es la herramienta de elección para ver su estructura.

Dos nociones se confunden con facilidad. Un elemento es maximal si nada es estrictamente mayor que él. Un elemento es máximo si es mayor o igual que todos los demás. Todo máximo es maximal, pero un orden parcial puede tener varios maximales y ningún máximo.

### Funciones: inyectiva, sobreyectiva, biyectiva

Una función reparte las entradas entre las salidas. Imagina un bar con mesas y comensales. Una función inyectiva sienta a cada comensal en una mesa propia: no hay dos en la misma. Una función sobreyectiva deja todas las mesas ocupadas: ninguna queda vacía. Una función biyectiva hace las dos cosas y exige, por tanto, la misma cantidad de comensales que de mesas en el caso finito.

La analogía deja de ser buena en el infinito, y precisamente por eso la teoría es interesante. En un conjunto infinito se puede ocupar cada mesa y quedar todavía con comensales libres, o sentar a todos y que sobren mesas, sin que haya contradicción.

### Cardinalidad: comparar tamaños sin contar

Dos conjuntos tienen el mismo cardinal si existe una biyección entre ellos. El cardinal de A es menor o igual que el de B si existe una inyección de A en B. Esta definición coincide con la intuición en lo finito, y en lo infinito sustituye la intuición, que ya no sirve, por un criterio exacto.

Con él se obtienen resultados llamativos. Los naturales y los enteros tienen el mismo cardinal, por la biyección que alterna positivos y negativos. Los naturales y los pares también, porque `n ↦ 2n` es una biyección. Un conjunto infinito puede emparejarse con una parte propia de sí mismo, y esa es de hecho una forma de reconocer los infinitos.

### Numerable frente a no numerable

Un conjunto numerable es uno que se puede emparejar con los naturales: se puede escribir una lista infinita donde cada elemento aparece en un lugar. Los números racionales lo son. El argumento diagonal de Cantor muestra que los números reales no lo son: ninguna lista, por completa que parezca, puede agotarlos. Hay entonces al menos dos tamaños de infinito. El teorema de Cantor va más lejos: dado cualquier conjunto, su conjunto potencia es estrictamente mayor, de modo que no existe un «infinito máximo».

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: inclusión y exclusión con múltiplos

Sea el universo U de los enteros del 1 al 30. Sea B el conjunto de los múltiplos de 2 y C el de los múltiplos de 3. Queremos saber cuántos números no son múltiplos de 2 ni de 3.

Paso 1: B tiene 15 elementos, porque 30 dividido entre 2 es 15. Paso 2: C tiene 10 elementos, porque 30 dividido entre 3 es 10. Paso 3: la intersección `B ∩ C` son los múltiplos de 6, que son 5: 6, 12, 18, 24 y 30. Paso 4: por inclusión y exclusión, `|B ∪ C| = 15 + 10 − 5 = 20`. Paso 5: los que no están en la unión son `30 − 20 = 10`.

Si hubieras sumado 15 y 10 sin corregir, habrías obtenido 25 y un complemento de 5, un error de cinco unidades. La figura 1 lo muestra: 10 elementos solo en B, 5 en ambos, 5 solo en C y 10 en ninguno. Además, los 10 elementos fuera de la unión coinciden con la intersección de los dos complementos, una de las leyes de De Morgan.

```python
U = set(range(1, 31))
B = {n for n in U if n % 2 == 0}
C = {n for n in U if n % 3 == 0}
print(len(B), len(C), len(B & C), len(B | C), len(U - (B | C)))
print(U - (B | C) == (U - B) & (U - C))
```

La salida es `15 10 5 20 10` y `True`.

### Ejemplo 2: contar relaciones y equivalencias en tres elementos

Sea X un conjunto con tres elementos. El producto `X × X` tiene 9 pares. Una relación en X es cualquier subconjunto de esos 9 pares. Como cada par puede estar o no estar, hay `2⁹ = 512` relaciones posibles.

Para que sea reflexiva, los tres pares de la diagonal deben estar. Los otros seis quedan libres, así que las relaciones reflexivas son `2⁶ = 64`. Para que sea simétrica, basta elegir qué hacer con cada pareja no ordenada: hay 3 pares sobre la diagonal y 3 parejas fuera de ella, y cada una de las seis decisiones es independiente, de modo que son también `2⁶ = 64` las simétricas.

¿Y las equivalencias? Cada equivalencia corresponde a una partición del conjunto. Un conjunto de tres elementos se puede partir de cinco maneras: en un solo trozo, en tres trozos sueltos, o en un par y un suelto, que admite tres elecciones del suelto. Total: `1 + 1 + 3 = 5`. Una enumeración por ordenador de las 512 relaciones confirma 64 reflexivas, 64 simétricas y 5 equivalencias. Para n elementos el número de particiones se llama número de Bell, y los primeros son 1, 1, 2, 5, 15, 52 y 203, de modo que con cuatro elementos habría 15.

```python
from itertools import product
X = [0, 1, 2]
pares = list(product(X, X))
eq = 0
for m in range(2**9):
    R = {pares[i] for i in range(9) if m >> i & 1}
    refl = all((x, x) in R for x in X)
    sim = all((y, x) in R for (x, y) in R)
    tra = all((x, w) in R for (x, y) in R for (z, w) in R if y == z)
    eq += refl and sim and tra
print(eq)
```

La salida es `5`.

### Ejemplo 3: clases de equivalencia módulo 3

Sobre los enteros del 0 al 11 definimos `a ~ b` cuando a y b dejan el mismo resto al dividir entre 3. Veamos que es equivalencia. Reflexiva: a deja el mismo resto que a. Simétrica: si a y b dejan el mismo resto, b y a también. Transitiva: si a y b dejan el mismo resto y b y c también, entonces a y c comparten ese resto.

Las clases son tres. La del resto 0 es `{0, 3, 6, 9}`. La del resto 1 es `{1, 4, 7, 10}`. La del resto 2 es `{2, 5, 8, 11}`. Cada clase tiene 4 elementos, y `4 + 4 + 4 = 12`, el total del conjunto. Son disjuntas y su unión es todo: forman una partición. Elegir el 0, el 1 y el 2 como representantes basta para describir cada clase, y sumar o multiplicar clases se reduce a operar con esos representantes, idea que se desarrolla en el bloque de teoría de números.

### Ejemplo 4: funciones entre conjuntos finitos

Sea A un conjunto de 4 elementos. Si B tiene 6 elementos, el número total de funciones de A en B es `6⁴ = 1296`, porque cada uno de los cuatro elementos elige una imagen entre seis. De ellas, las inyectivas se cuentan eligiendo imágenes sin repetir: `6 · 5 · 4 · 3 = 360`.

Si ahora B tiene 3 elementos, el total es `3⁴ = 81`. Para contar las sobreyectivas se parte de las 81 y se descuentan las que dejan algún elemento sin imagen, con inclusión y exclusión: `81 − 3 · 2⁴ + 3 · 1⁴ = 81 − 48 + 3 = 36`. Aquí `3 · 2⁴` cuenta, para cada elemento que se omite, las funciones que usan solo los otros dos, y el último término devuelve lo que se descontó de más. Una comprobación con código da 360 inyectivas, 81 funciones y 36 sobreyectivas.

```python
from math import comb
print(6*5*4*3, 3**4, sum((-1)**k * comb(3, k) * (3 - k)**4 for k in range(4)))
```

La salida es `360 81 36`.

### Ejemplo 5: el conjunto potencia y los tamaños de los subconjuntos

Sea `A = {a, b, c}`. Cada elemento puede estar o no estar en un subconjunto, así que hay `2 · 2 · 2 = 8` subconjuntos. Se listan por tamaño. De tamaño 0, el vacío. De tamaño 1, `{a}`, `{b}` y `{c}`. De tamaño 2, `{a, b}`, `{a, c}` y `{b, c}`. De tamaño 3, el propio A. Los números de cada tamaño son 1, 3, 3 y 1, que suman 8.

El patrón de crecimiento es rápido. Un conjunto de 10 elementos tiene 1024 subconjuntos. Uno de 20 tiene 1 048 576. Uno de 64 tiene 18 446 744 073 709 551 616. Esa velocidad explica por qué enumerar todos los subconjuntos es inviable para conjuntos moderadamente grandes y por qué la combinatoria busca fórmulas de conteo en lugar de listas.

### Ejemplo 6: el diagrama de Hasse de los divisores de 12

Los divisores de 12 son 1, 2, 3, 4, 6 y 12. La relación «a divide a b» entre ellos tiene 12 pares con a distinto de b: 1 divide a los otros cinco, 2 divide a 4, 6 y 12, 3 divide a 6 y 12, 4 divide a 12 y 6 divide a 12. Son `5 + 3 + 2 + 1 + 1 = 12`.

Para el diagrama se descartan las parejas que se deducen por transitividad. Por ejemplo, 1 y 12 están relacionados, pero pasando por 2 y 4 no hace falta dibujar esa línea. Quedan siete líneas: `1–2`, `1–3`, `2–4`, `2–6`, `3–6`, `4–12` y `6–12`. El 1 es el mínimo y el 12 es el máximo. El 4 y el 6 quedan al mismo nivel y no se pueden comparar. Es el dibujo de la figura 2.

### Ejemplo 7: el argumento diagonal en pequeño

Supón una lista de cuatro secuencias de cuatro cifras: `0110`, `1010`, `0001` y `1111`. Construimos una nueva tomando la cifra de la diagonal de cada fila y cambiándola: la primera fila aporta un 0, que pasa a 1; la segunda aporta un 0, que pasa a 1; la tercera aporta un 0, que pasa a 1; la cuarta aporta un 1, que pasa a 0. La secuencia resultante es `1110`.

Difiere de la primera fila en el primer lugar, de la segunda en el segundo, de la tercera en el tercero y de la cuarta en el cuarto, de modo que no coincide con ninguna fila de la lista. Con secuencias infinitas el mecanismo es el mismo y garantiza que ninguna lista, por larga que sea, contiene todas las secuencias posibles de ceros y unos. Esa es la idea del argumento de Cantor, aplicado a los reales mediante su escritura.

### Ejemplo 8: una biyección entre enteros y naturales

Considera la regla `f(n) = 2n` si n es mayor o igual que cero y `f(n) = −2n − 1` si n es negativo. Evaluada de −4 a 4 da, en orden, 7, 5, 3, 1, 0, 2, 4, 6 y 8. Los enteros negativos van a los impares y los no negativos a los pares.

Es inyectiva porque dos enteros distintos nunca producen el mismo natural: los que dan par vienen de no negativos y los que dan impar de negativos, y dentro de cada tipo la regla es estrictamente creciente en su magnitud. Es sobreyectiva porque cada natural par `2k` proviene de `k` y cada natural impar `2k + 1` proviene de `−k − 1`. Por tanto es una biyección, y los enteros tienen el mismo cardinal que los naturales.

### Ejemplo 9: una familia indexada y una tabla de incidencia

Sea `Aₙ` el conjunto de los múltiplos de n entre 1 y 30, con n de 2 a 5. La unión de los cuatro conjuntos tiene 22 elementos y su intersección es vacía. La razón de que sea vacía es que un número múltiplo de 2, 3, 4 y 5 a la vez debe ser múltiplo de 60, y no hay ninguno tan pequeño.

Con siete puntos numerados del 0 al 6 se pueden tomar las siete líneas `{0,1,2}`, `{0,3,4}`, `{0,5,6}`, `{1,3,5}`, `{1,4,6}`, `{2,3,6}` y `{2,4,5}`. Cada punto está en tres líneas, cada línea tiene tres puntos y hay 21 incidencias en total. Además, dos líneas cualesquiera comparten exactamente un punto, comprobable en las 21 parejas de líneas. Esa es la estructura llamada plano de Fano, ejemplo mínimo de un diseño combinatorio.

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten. Reconocerlos con antelación es la mejor vacuna.

El primero es confundir pertenencia con contención. Que `2 ∈ {1, 2, 3}` es cierto, pero `2 ⊆ {1, 2, 3}` no tiene sentido porque el 2 no es un conjunto de elementos del tipo adecuado; lo que sí es cierto es `{2} ⊆ {1, 2, 3}`. Para evitarlo, pregúntate si a la izquierda hay un objeto o una colección.

El segundo es olvidar el conjunto vacío y el propio conjunto al contar subconjuntos. Un conjunto de tres elementos tiene ocho subconjuntos, no seis. Se evita recordando que cada elemento tiene dos opciones, estar o no estar.

El tercero es sumar sin descontar la intersección. Si cuentas 15 más 10, obtienes 25, pero la unión de los múltiplos de 2 y 3 en el rango del 1 al 30 es 20. La señal de alarma es que el resultado supere al universo o contradiga una estimación visual.

El cuarto es usar el complemento sin universo. «Los que no son pares» significa algo distinto entre los enteros, los reales o los números de una lista concreta. Escribir el universo al principio evita el problema.

El quinto es suponer que el orden de un par no importa. El par `(1, 2)` no es el par `(2, 1)`, y por eso el producto cartesiano de dos conjuntos distintos no es simétrico. Sí lo es el conjunto de dos elementos `{1, 2}`.

El sexto es creer que una relación simétrica y transitiva ya es reflexiva. No lo es: la relación vacía es simétrica y transitiva, y no es reflexiva en un conjunto no vacío. Un argumento del tipo «si a se relaciona con b, por simetría b con a y por transitividad a con a» falla cuando algún elemento no está relacionado con nada.

El séptimo es creer que todo orden es total. La divisibilidad entre 4 y 6 es el contraejemplo: no se comparan. Confundir un maximal con un máximo es una variante del mismo error.

El octavo es probar una propiedad con un dibujo. Un diagrama de Venn con círculos de tamaño razonable puede sugerir que una igualdad es cierta cuando en realidad requiere una hipótesis. El dibujo ayuda a conjeturar, no a demostrar.

El noveno es creer que «infinito» es una sola cantidad. Los naturales, los enteros y las fracciones tienen el mismo tamaño, pero los reales tienen uno estrictamente mayor. Quien dice «infinito más uno» o «infinito por dos» está aplicando aritmética finita donde no corresponde.

El décimo es creer que el argumento diagonal exhibe un número que falta. No lo hace: muestra que cualquier lista dada deja algún elemento fuera, y que por tanto no existe una lista completa. Es una prueba por contradicción, no una construcción de un caso particular.

## Glosario bilingüe

- **Conjunto / set**: colección de objetos bien determinada por sus elementos.
- **Elemento / element**: cada uno de los objetos de un conjunto.
- **Pertenencia / membership**: relación «x es elemento de A», escrita `x ∈ A`.
- **Subconjunto / subset**: conjunto cuyos elementos están todos en otro, escrito `A ⊆ B`.
- **Conjunto vacío / empty set**: conjunto sin elementos, escrito `∅`.
- **Unión / union**: conjunto de los elementos que están en alguno de los conjuntos, `A ∪ B`.
- **Intersección / intersection**: conjunto de los elementos comunes, `A ∩ B`.
- **Complemento / complement**: elementos del universo que no están en A.
- **Diferencia / set difference**: elementos de A que no están en B, `A \ B`.
- **Universo / universe**: conjunto de referencia dentro del cual se trabaja.
- **Conjuntos disjuntos / disjoint sets**: conjuntos sin elementos comunes.
- **Producto cartesiano / Cartesian product**: conjunto de pares ordenados, `A × B`.
- **Par ordenado / ordered pair**: pareja en la que importa el orden, `(a, b)`.
- **Relación / relation**: subconjunto de un producto cartesiano.
- **Reflexiva, simétrica, antisimétrica, transitiva / reflexive, symmetric, antisymmetric, transitive**: propiedades básicas de una relación.
- **Relación de equivalencia / equivalence relation**: relación reflexiva, simétrica y transitiva.
- **Clase de equivalencia / equivalence class**: conjunto de los elementos equivalentes a uno dado.
- **Partición / partition**: división de un conjunto en trozos no vacíos, disjuntos y que lo cubren.
- **Orden parcial / partial order**: relación reflexiva, antisimétrica y transitiva.
- **Orden total / total order**: orden en el que todo par de elementos se puede comparar.
- **Diagrama de Hasse / Hasse diagram**: dibujo de un orden parcial sin líneas redundantes.
- **Maximal y máximo / maximal and greatest**: sin nada estrictamente mayor, o mayor que todos.
- **Cardinal / cardinality**: tamaño de un conjunto, escrito `|A|`.
- **Función inyectiva / injective function**: función sin colisiones entre imágenes.
- **Función sobreyectiva / surjective function**: función que alcanza todos los elementos de llegada.
- **Biyección / bijection**: función inyectiva y sobreyectiva.
- **Numerable / countable**: que se puede emparejar con los naturales.
- **No numerable / uncountable**: infinito que no se puede listar.
- **Conjunto potencia / power set**: conjunto de todos los subconjuntos de A, escrito `P(A)`.
- **Familia indexada / indexed family**: conjuntos rotulados por índices, `Aᵢ`.
- **Relación de incidencia / incidence relation**: relación entre objetos de dos tipos, como puntos y líneas.
- **Leyes de De Morgan / De Morgan's laws**: reglas que relacionan complemento, unión e intersección.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás describir un conjunto por extensión y por comprensión, decidir si un objeto le pertenece y distinguir pertenencia de contención. Podrás probar que un conjunto está contenido en otro y que dos conjuntos son iguales mediante la doble contención.

Podrás calcular uniones, intersecciones, complementos y diferencias, contar elementos con inclusión y exclusión, y simplificar expresiones con las leyes del álgebra de conjuntos, incluidas las de De Morgan. Podrás usar un diagrama de Venn para explorar un problema y reconocer cuándo ya no basta.

Podrás formar un producto cartesiano, definir relaciones como subconjuntos de pares y comprobar las cuatro propiedades básicas con una prueba o un contraejemplo. Podrás reconocer una relación de equivalencia, hallar sus clases y pasar de ella a una partición y a la inversa. Podrás reconocer un orden, decir si es total o parcial y dibujar su diagrama de Hasse.

Podrás distinguir funciones inyectivas, sobreyectivas y biyectivas, contarlas en casos pequeños y construir biyecciones sencillas. Podrás explicar qué significa que dos conjuntos tengan el mismo tamaño, por qué los enteros son numerables, qué es el conjunto potencia y por qué su tamaño es `2ⁿ`. Podrás recorrer el argumento diagonal de Cantor y decir qué prueba y qué no. Y podrás leer una relación de incidencia como una tabla de ceros y unos.

## El hilo entre las clases

El bloque se puede leer como una sola historia con tres actos. El primero va de la pertenencia al álgebra de conjuntos. Empieza con la pregunta más simple, quién está dentro, y construye con ella los subconjuntos, la unión, la intersección y el complemento. El primer resultado es un cálculo: las operaciones obedecen leyes, y esas leyes permiten transformar descripciones sin cambiar su significado.

El segundo acto va del producto cartesiano a las relaciones y sus especializaciones. Un par ordenado permite hablar de conexiones. Una relación es un conjunto de conexiones. Si la relación es reflexiva, simétrica y transitiva, agrupa; si es reflexiva, antisimétrica y transitiva, ordena. La idea de agrupar se afina en las particiones y la de ordenar se afina en los diagramas de Hasse. Las relaciones de incidencia cierran el acto mostrando que no todas las relaciones agrupan o ordenan: algunas simplemente describen quién toca a quién, y eso basta para definir estructuras de gran interés.

El tercer acto va de las funciones a la cardinalidad. Una función es una relación especial en la que cada entrada tiene una salida. Si no hay colisiones, es inyectiva. Si no hay sobras, es sobreyectiva. Si no hay ni colisiones ni sobras, es una biyección, y con ella se compara el tamaño de dos conjuntos sin contar. Esa herramienta se prueba primero con los naturales y los enteros, se sigue con las fracciones y culmina con el conjunto potencia y el argumento diagonal, que obligan a aceptar infinitos de tamaños distintos.

Entre los actos hay puentes. La partición del segundo acto es lo que permite contar por casos en el primero, y las leyes de De Morgan del álgebra de conjuntos se prueban con la doble contención del primer acto. El conjunto potencia del tercer acto usa el producto cartesiano del segundo, porque un subconjunto de A se puede ver como una función de A en `{0, 1}`. Y la cardinalidad usa todo: pertenencia para definir el conjunto, relaciones para definir funciones y operaciones para contar sin repetir.

Mirado desde el programa completo, B06 aporta tres cosas que se usarán sin parar. La primera es el lenguaje de los sucesos, para formular probabilidades. La segunda es el lenguaje de las equivalencias y los órdenes, para estructurar datos y reglas. La tercera es la comprensión del infinito, para entender qué significa «medible» cuando los resultados posibles forman un continuo.

## Debates abiertos y límites

Conviene saber dónde acaba lo que este bloque puede afirmar con seguridad y dónde empiezan las preguntas abiertas o delicadas.

El primer límite es la teoría ingenua de conjuntos. Si se admite que cualquier propiedad define un conjunto, se llega a contradicciones; la paradoja de Russell, que pregunta por el «conjunto de todos los conjuntos que no se contienen a sí mismos», es el ejemplo clásico. La respuesta moderna es axiomatizar la teoría con reglas que limitan qué colecciones son conjuntos. En este bloque trabajamos siempre dentro de un universo acotado, y por eso la paradoja no nos alcanza, pero conviene saber que existe y por qué la ingenuidad tiene un precio.

El segundo límite es el axioma de elección. Es un principio que afirma que, dada una familia de conjuntos no vacíos, se puede escoger un elemento de cada uno. Parece obvio en lo finito, y lo es. En lo infinito es una hipótesis que no se deduce de los demás axiomas, y varios resultados profundos dependen de él. Su papel exacto es un tema de estudio avanzado y no lo desarrollaremos aquí; si te interesa, consulta una fuente de teoría de conjuntos.

El tercer límite es la hipótesis del continuo: la pregunta de si existe un tamaño de infinito intermedio entre el de los naturales y el de los reales. Se sabe que no puede decidirse con los axiomas habituales de la teoría de conjuntos, en el sentido de que ni se prueba ni se refuta con ellos. Es un resultado de lógica matemática que conviene citar con cuidado y verificar en una fuente especializada.

El cuarto límite es práctico. Los conjuntos ofrecen un lenguaje formal exacto, pero los datos reales son borrosos. Una persona puede estar «a medias» en la categoría «fumador» o «deportista», y la teoría clásica no lo captura. Existen formalismos alternativos, como los conjuntos difusos, que asignan grados de pertenencia. Son una extensión, no un sustituto, y no entran en este bloque.

El quinto límite es el de los diagramas. Un dibujo es siempre un caso particular y no prueba nada general. Con muchos conjuntos, los diagramas clásicos pierden claridad y es mejor usar tablas de pertenencia o álgebra.

El sexto límite concierne al uso futuro. La construcción de qué sucesos tienen probabilidad exige cuidado cuando el espacio de resultados es infinito no numerable. No todos los subconjuntos son «medibles», y escoger bien la familia es el trabajo de bloques posteriores. Aquí solo se siembra la idea: el conjunto potencia es tan grande que no siempre se puede asignar un tamaño coherente a todos sus elementos.

## Cómo estudiar el bloque

Sigue la secuencia de la tabla de clases y no el orden de los identificadores. En el núcleo conceptual, dedica una sesión por clase o dos si el tema es nuevo. En la profundización, avanza más despacio, porque cada clase usa tres o cuatro anteriores.

Alterna siempre tres actividades. La primera es leer la definición y reescribirla con tus palabras. La segunda es producir un ejemplo y un contraejemplo propios. La tercera es comprobar con un conjunto pequeño, a mano o con Python. Si no puedes inventar un ejemplo de una definición, es que todavía no la has entendido.

Dibuja mucho, pero no te quedes en el dibujo. Para cada igualdad de conjuntos, haz el diagrama de Venn y luego la demostración por doble contención. Para cada relación, haz la tabla de pares, comprueba las cuatro propiedades y decide qué es: equivalencia, orden o ninguna de las dos.

En la parte de cardinalidad, ve despacio. Las primeras veces el resultado parece un truco, y es normal. Lo útil es repasar la definición de biyección y verificar cada una de las dos propiedades con una fórmula explícita, como en el ejemplo de los enteros y los naturales. Cuando cada paso te cuadre por separado, el resultado deja de parecer mágico.

Un hábito final: lleva un cuaderno de contraejemplos. Cada vez que una afirmación general resulte falsa, apunta el caso mínimo que la rompe. Con el tiempo, ese cuaderno te enseña qué hipótesis son realmente necesarias.

Responde la autoevaluación de [este bloque](AUTOEVALUACION.md) por tu cuenta antes de mirar las respuestas. Si fallas una pregunta, vuelve a la clase correspondiente y rehaz el ejemplo guiado más cercano.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintiuna clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los ejemplos guiados de este documento y justificar cada paso.

Como prueba final, intenta lo siguiente sin mirar. Cuenta con inclusión y exclusión los números de un rango que no son múltiplos de dos valores dados. Decide, con prueba o contraejemplo, si una relación sobre un conjunto de cuatro elementos es reflexiva, simétrica, antisimétrica o transitiva. Halla las clases de una equivalencia y explica por qué forman una partición. Dibuja el diagrama de Hasse de los divisores de 18. Cuenta las funciones inyectivas entre dos conjuntos finitos. Construye una biyección entre los naturales y los enteros. Explica con tus palabras qué demuestra y qué no demuestra el argumento diagonal. Si lo logras con calma y con comprobación, estás listo para pasar al siguiente bloque.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén desarrolladas: las veintiuna siguen siendo fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Halmos, P. R., *Naive Set Theory*: introducción clásica y breve a los conjuntos, las relaciones, los órdenes y la cardinalidad. Consulta en línea no verificada de la edición concreta.
- Enderton, H. B., *Elements of Set Theory*: tratamiento más formal de las relaciones, las funciones y los números cardinales. Consulta en línea no verificada.
- Cantor, G.: trabajos fundacionales sobre la numerabilidad y el argumento diagonal; conviene leer una exposición moderna fiable. Consulta en línea no verificada.
- Documentación oficial de Python sobre el tipo `set` y el módulo `itertools`: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B05 Lógica y demostración](../B05/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B07 Teoría de números →](../B07/README.md)**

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
