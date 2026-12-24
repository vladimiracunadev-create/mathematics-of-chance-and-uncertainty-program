<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 07 — Teoría de números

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

**[← B06 Conjuntos y relaciones](../B06/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B08 Grafos →](../B08/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 07 — Teoría de números](../../assets/diagramas/bloques/B07.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

La teoría de números estudia los números enteros: los que usamos para contar y los que usamos para anotar deudas. Parece un tema pequeño, porque los enteros se aprenden en la escuela. Pero detrás de la pregunta «¿este número se reparte en partes iguales?» se esconde una de las ramas más profundas de las matemáticas, y también una de las más útiles para la computación.

Empezamos con algo que ya sabes hacer: dividir. Ocho se divide exactamente entre cuatro; ocho entre tres deja un resto de dos. A partir de ese gesto cotidiano se construye todo el bloque. La divisibilidad nos lleva a los primos, que son los ladrillos con los que se arman los demás enteros. Los primos nos llevan al máximo común divisor, que mide lo que dos números tienen en común. Y el resto de la división, mirado con atención, da origen a las congruencias y a la aritmética modular, una aritmética «de reloj» donde los números dan vueltas.

La segunda mitad del bloque usa esas herramientas para resolver problemas concretos. ¿Cómo se encuentra un inverso en el reloj, es decir, un número que «deshaga» una multiplicación? ¿Cómo se reconstruye un número a partir de sus restos? ¿Cómo se calcula una potencia gigantesca sin escribir cifras gigantescas? ¿Cómo se decide si un número es primo sin probar todos los divisores? Cada pregunta tiene una respuesta elegante, y casi todas se pueden programar en pocas líneas.

La justificación del bloque, tal como figura en el currículo, es que la teoría de números conecta el razonamiento discreto con la criptografía, aunque no requiere todavía criptografía aplicada. Eso fija el tono. Aquí se estudian las matemáticas que hacen posible la criptografía moderna, pero no se diseña ni se implementa ningún sistema de seguridad. Cuando aparezca una aplicación, se explicará qué supuesto matemático la sostiene y qué no demuestra.

Una advertencia sobre el estado del trabajo. El temario de las veinticuatro clases está revisado, pero las clases del bloque son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento es la guía de estudio del bloque B07: explica con calma lo que se estudiará en cada clase, cómo se conectan entre sí y qué se espera que domines al final. Nada de lo que leerás aquí debe entenderse como una clase terminada ni revisada por una persona ajena al proyecto.

Los números de los ejemplos se han comprobado ejecutando código. No hay cifras decorativas. Y los datos son siempre ejemplos ficticios o puramente matemáticos: no hay juegos de azar, premios ni dinero en este bloque.

## Por qué está en ese lugar de la ruta

El bloque tiene dos prerrequisitos: [B05](../B05/README.md), que enseña lógica y demostración, y [B06](../B06/README.md), que enseña conjuntos y relaciones. Los dos son necesarios, y por razones distintas.

De la lógica y la demostración se toma el oficio de argumentar. La teoría de números está llena de afirmaciones que parecen obvias y que hay que probar: «si un número divide a otros dos, divide a su suma», «todo entero mayor que uno se descompone en primos». Sin saber qué es un contraejemplo, una prueba por contradicción o una inducción, cada teorema parecería un truco. Con ellas, se vuelve una cadena de pasos que puedes revisar tú mismo.

De los conjuntos y las relaciones se toma el lenguaje de las clases de equivalencia. Decir que dos enteros son «congruentes módulo n» es definir una relación de equivalencia, y los restos posibles son los representantes de sus clases. Si no tienes presente que una relación puede ser reflexiva, simétrica y transitiva, la aritmética modular parece un conjunto de reglas sueltas. Con ese lenguaje, es una sola idea: agrupar los enteros según su resto.

El bloque también está colocado antes de los de conteo y probabilidad. No porque sea imprescindible para entenderlos, sino porque entrena una forma de pensar que ellos usan mucho: trabajar con estructuras finitas, razonar sobre casos y estimar cuánto cuesta un cálculo. Más adelante, cuando el programa llegue a la generación de números pseudoaleatorios y a la criptografía, las ideas de aquí reaparecerán: los generadores congruenciales, las potencias modulares y los supuestos de dificultad.

Por último, hay una razón de método. La teoría de números es un lugar excelente para ver la diferencia entre demostrar, comprobar y creer. Puedes comprobar un enunciado en un millón de casos y aun así no haberlo demostrado. Puedes demostrarlo sin saber calcular nada con él. Y puedes usarlo todos los días sin conocer su justificación. Aprender a distinguir esas tres situaciones es una de las lecciones más valiosas del bloque.

## Antes de empezar

Necesitas saber dividir con resto, multiplicar con soltura y reconocer los múltiplos más comunes. Si recuerdas cómo se simplifica una fracción, ya conoces sin saberlo la idea del máximo común divisor. Si recuerdas que «par» e «impar» son restos al dividir entre dos, ya estás en la puerta de las congruencias.

Del bloque de lógica conviene traer tres hábitos. El primero es leer un enunciado con cuantificadores: «para todo entero» no es lo mismo que «existe un entero». El segundo es buscar contraejemplos pequeños antes de creer una regla. El tercero es escribir una demostración como una lista de pasos justificados, no como un párrafo de fe.

Del bloque de conjuntos conviene traer la idea de partición: dividir un conjunto en grupos que no se solapan y que lo cubren todo. Los restos módulo un número parten los enteros en grupos exactamente así.

En este bloque se usa Python como cuaderno de comprobación. Las herramientas son pocas. El operador `%` da el resto, `//` da el cociente entero, `divmod` da los dos a la vez, `math.gcd` calcula el máximo común divisor y `pow(a, b, n)` calcula una potencia con resto de una sola vez y de forma eficiente. A partir de la versión 3.8, `pow(a, -1, n)` calcula el inverso modular cuando existe. No hace falta saber programar de antemano: basta con leer el resultado y compararlo con el tuyo.

Una nota sobre la notación. Escribiremos «a divide a b» con la barra vertical, `a | b`, y «a es congruente con b módulo n» como `a ≡ b (mod n)`. El máximo común divisor se escribe mcd o `gcd`, y la función totiente se escribe con la letra griega fi. Cada símbolo nuevo se explica la primera vez que aparece, y el glosario final recoge los términos con su equivalente en inglés, útil para leer fuentes en ese idioma.

Por último, una cuestión de ánimo. Mucha gente cree que la teoría de números es para genios. No lo es. Es un campo de ideas muy simples encadenadas con paciencia. Si una regla te parece misteriosa, haz una tabla pequeña y míralo con tus ojos: casi siempre el patrón aparece con números menores que veinte.

## Mapa del bloque

El bloque tiene veinticuatro clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que construyen las ideas básicas: divisibilidad, primos, máximo común divisor, congruencias, aritmética modular, Euclides, Euler, Fermat, residuos y primalidad. La segunda, llamada profundización y transferencia, reúne otras catorce que precisan, extienden y aplican lo anterior: el teorema fundamental de la aritmética, el algoritmo de Euclides extendido, la identidad de Bézout, los inversos modulares, el teorema chino del resto, la exponenciación modular, la función totiente, el pequeño teorema de Fermat con sus hipótesis, el orden multiplicativo, los residuos cuadráticos, las pruebas probabilísticas de primalidad, la criba de Eratóstenes, la diferencia entre factorizar y decidir primalidad, y las aplicaciones criptográficas con sus supuestos.

Dos aclaraciones sobre cómo leer esa estructura. La primera: el número de clases por fase es distinto, diez y catorce, porque el tema lo pide. El núcleo es compacto y la profundización tiene más piezas técnicas. La segunda: los números de las clases del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que los de la profundización avanzan de uno en uno (C21 a C34). Es un detalle de la numeración heredada del programa y no indica dificultad. Lo que manda es la secuencia de estudio, que sigue la tabla de clases.

El siguiente diagrama muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  DV[Divisibilidad] --> PR[Primos]
  DV --> MC[MCD]
  PR --> TF[Teorema fundamental]
  MC --> EU[Euclides]
  EU --> EE[Euclides extendido]
  EE --> BZ[Bézout]
  BZ --> IM[Inversos modulares]
  DV --> CG[Congruencias]
  CG --> AM[Aritmética modular]
  AM --> RS[Residuos]
  IM --> CH[Teorema chino del resto]
  AM --> EM[Exponenciación modular]
  TF --> TO[Función totiente]
  TO --> ER[Euler]
  ER --> FE[Pequeño teorema de Fermat]
  FE --> OR[Orden multiplicativo]
  OR --> RC[Residuos cuadráticos]
  PR --> CR[Criba de Eratóstenes]
  FE --> PP[Pruebas probabilísticas]
  EM --> PP
  CR --> FP[Factorización y primalidad]
  PP --> FP
  FP --> AC[Aplicaciones y supuestos]
  IM --> AC
```

La primera figura es un mapa visual de las veinticuatro clases ordenadas como se estudian. Las dos filas superiores corresponden al núcleo, en ámbar, y las tres inferiores a la profundización, en azul. Las flechas muestran los saltos de una fila a la siguiente.

![Mapa de las veinticuatro clases del bloque en dos fases](../../assets/diagrams/B07/01-mapa-de-clases.svg)

La segunda figura es un reloj de siete posiciones. Muestra la aritmética modular en acción: al multiplicar repetidamente por tres y reducir módulo siete, los restos recorren un ciclo completo de seis pasos antes de volver al uno. Ese ciclo es el corazón de las clases sobre orden multiplicativo, Euler y Fermat, y volveremos sobre él varias veces.

![Reloj módulo siete con el ciclo de potencias de tres](../../assets/diagrams/B07/02-reloj-modulo-siete.svg)

Léelo así. Los siete números del círculo son los restos posibles al dividir entre siete. Las flechas curvas parten de un resto y llegan al siguiente en la lista de potencias de tres: tres, nueve que deja dos, seis, y así hasta cerrar el círculo. El cero queda fuera, porque ninguna potencia de tres puede ser múltiplo de siete.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B07-C01 — Divisibilidad](B07-C01.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C03 — Primos](B07-C03.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C05 — MCD](B07-C05.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C07 — Congruencias](B07-C07.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C09 — Aritmética modular](B07-C09.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C11 — Euclides](B07-C11.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C13 — Euler](B07-C13.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C15 — Fermat](B07-C15.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C17 — Residuos](B07-C17.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C19 — Primalidad](B07-C19.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C21 — Teorema fundamental de la aritmética](B07-C21.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C22 — Algoritmo de Euclides extendido](B07-C22.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C23 — Identidad de Bézout](B07-C23.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C24 — Inversos modulares](B07-C24.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C25 — Teorema chino del resto](B07-C25.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C26 — Exponenciación modular](B07-C26.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C27 — Función totiente](B07-C27.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C28 — Pequeño teorema de Fermat y sus hipótesis](B07-C28.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C29 — Orden multiplicativo](B07-C29.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C30 — Residuos cuadráticos](B07-C30.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C31 — Pruebas probabilísticas de primalidad](B07-C31.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C32 — Criba de Eratóstenes](B07-C32.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C33 — Diferencia entre factorización y primalidad](B07-C33.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B07-C34 — Aplicaciones criptográficas y supuestos](B07-C34.md) | 📝 ficha (por desarrollar) | B05, B06 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases del bloque son por ahora fichas por desarrollar; este texto describe el temario, no clases ya escritas ni revisadas.

### B07-C01 — Divisibilidad

La pregunta de esta clase es cuándo un número cabe exactamente dentro de otro. Decimos que `a` divide a `b`, y escribimos `a | b`, si existe un entero `k` tal que `b = a·k`. En palabras llanas: `b` es un múltiplo de `a`. El cero es múltiplo de todo número, y el uno divide a todo número.

La idea central es que la divisibilidad se comporta bien con la suma. Si `a` divide a `b` y a `c`, entonces divide a `b + c` y a `b − c`. Un ejemplo breve: siete divide a veintiuno y a treinta y cinco, así que divide a su suma, cincuenta y seis, que es siete por ocho. De esa propiedad salen los criterios de divisibilidad que se aprenden en la escuela.

Lo que más cuesta es no confundir «divide a» con «dividido entre». La primera es una afirmación que puede ser verdadera o falsa; la segunda es una operación que da un número. También cuesta aceptar que el cero entra en la historia. La clase conecta con Primos y MCD, que se construyen directamente sobre ella, y con Congruencias, que la reescriben con restos.

### B07-C03 — Primos

La pregunta de esta clase es cuáles son los números que no se pueden romper en piezas más pequeñas. Un primo es un entero mayor que uno cuyos únicos divisores positivos son el uno y él mismo. Dos, tres, cinco, siete y once son primos; cuatro y nueve, no.

La idea central es que los primos son los átomos de la multiplicación. Todo entero mayor que uno se puede escribir como producto de primos, y esa idea se afina más tarde en el teorema fundamental. Un ejemplo breve: sesenta es dos por dos por tres por cinco. Para saber si un número es primo basta probar con divisores hasta su raíz cuadrada, porque si tuviera un divisor grande, tendría también uno pequeño.

Suele costar aceptar que el uno no es primo, que el dos es el único primo par y que hay infinitos primos. La clase conecta con Divisibilidad, de donde sale, con la Criba de Eratóstenes, que los lista, y con Primalidad y Teorema fundamental, que los usan como piezas básicas.

### B07-C05 — MCD

La pregunta es qué tienen en común dos números cuando se trata de repartir. El máximo común divisor de `a` y `b`, que se escribe mcd o `gcd`, es el mayor entero que divide a los dos. Es lo que usas, sin nombrarlo, cuando simplificas una fracción.

La idea central es que el mcd mide cuánto se parecen dos números como grupos de piezas. Un ejemplo breve: el mcd de trescientos sesenta y ochenta y cuatro es doce, y por eso la fracción trescientos sesenta sobre ochenta y cuatro se simplifica a treinta sobre siete. Se dice que dos números son coprimos si su mcd es uno.

Lo que más cuesta es ver que hay varios caminos para calcularlo. Se puede comparar la lista de divisores, usar la descomposición en primos o aplicar la división sucesiva. El último es el más potente y es el tema de la clase siguiente de la cadena. Esta clase conecta con Divisibilidad, con Euclides y con el mínimo común múltiplo, que se obtiene dividiendo el producto entre el mcd.

### B07-C07 — Congruencias

La pregunta es cómo hablar de restos sin hablar de cocientes. Decimos que `a` es congruente con `b` módulo `n`, y escribimos `a ≡ b (mod n)`, cuando `n` divide a la diferencia `a − b`. Dicho de otra manera, a y b dejan el mismo resto al dividirse entre `n`.

La idea central es que los enteros se agrupan en `n` clases según su resto. Un ejemplo breve: la hora del reloj. Si ahora son las diez y pasan cinco horas, el reloj marca las tres, porque quince y tres difieren en doce. Por eso quince es congruente con tres módulo doce.

Lo que cuesta es entender que `≡` no es un igual. Es una relación de equivalencia, con sus tres propiedades: reflexiva, simétrica y transitiva, que ya conoces del bloque de relaciones. La clase conecta con Divisibilidad, de la que es una reescritura, y con Aritmética modular, que estudia cómo operar con estas clases de restos.

### B07-C09 — Aritmética modular

La pregunta es si se puede sumar, restar y multiplicar con restos sin volver a los números grandes. La respuesta es sí: si `a ≡ b` y `c ≡ d` módulo `n`, entonces `a + c ≡ b + d` y `a·c ≡ b·d`. Puedes reducir los números en cualquier momento del cálculo y el resultado final no cambia.

La idea central es que el conjunto de restos con la suma y el producto reducidos forma un pequeño mundo cerrado. Un ejemplo breve: para saber el último dígito de siete elevado a cuatro, basta reducir módulo diez: siete por siete es cuarenta y nueve, que deja nueve; nueve por siete es sesenta y tres, que deja tres; tres por siete es veintiuno, que deja uno.

Lo que cuesta es la división. En el reloj no siempre se puede dividir, y qué significa «dividir» exige la noción de inverso, que se estudia más adelante. La clase conecta con Congruencias, de la que depende, con Residuos y con Inversos modulares, que completan el cuadro, y con Exponenciación modular.

### B07-C11 — Euclides

La pregunta es cómo calcular el máximo común divisor de dos números grandes sin factorizarlos. El algoritmo de Euclides es una receta de división sucesiva: se divide el mayor entre el menor, se reemplaza el mayor por el menor y el menor por el resto, y se repite hasta que el resto sea cero. El último resto no nulo es el mcd.

La idea central es que `gcd(a, b)` es igual a `gcd(b, a mod b)`, de modo que el problema se achica en cada paso. Un ejemplo breve: para mil setenta y uno y cuatrocientos sesenta y dos, los restos son ciento cuarenta y siete, veintiuno y cero, así que el mcd es veintiuno. El algoritmo aparece en los *Elementos* de Euclides y sigue siendo útil.

Lo que cuesta es convencerse de que funciona y de que es rápido. La clase explica por qué y cuenta pasos. Conecta con MCD, que es su objetivo, con Euclides extendido, que lo amplía para obtener coeficientes, y con Primalidad, donde se usa como filtro.

### B07-C13 — Euler

La pregunta es cuántos números menores que `n` son coprimos con `n`. Esa cantidad se llama función totiente de Euler y se escribe con la letra griega fi, `φ(n)`. Es una manera de medir cuántos restos son «invertibles».

La idea central es que, para un primo `p`, la cantidad es `p − 1`, porque todos los menores son coprimos con él. Un ejemplo breve: `φ(12) = 4`, porque entre uno y doce los coprimos con doce son uno, cinco, siete y once. Con ella se enuncia el teorema de Euler: si `a` y `n` son coprimos, `a` elevado a `φ(n)` deja resto uno módulo `n`.

Lo que cuesta es ver que el teorema de Euler es una versión general del de Fermat, y que la función fi no es una fórmula mágica sino un conteo. La clase conecta con la Función totiente, que la desarrolla en detalle, con Fermat y con Orden multiplicativo.

### B07-C15 — Fermat

La pregunta es qué pasa cuando se eleva un número a la potencia «primo menos uno». El pequeño teorema de Fermat afirma que, si `p` es primo y `a` no es múltiplo de `p`, entonces `a` elevado a `p − 1` deja resto uno módulo `p`. Es un resultado sorprendente: potencias enormes caen siempre en el uno.

La idea central es que los restos no nulos módulo un primo se reordenan al multiplicarlos por `a`, y por eso el producto total no cambia. Un ejemplo breve: con `p = 7` y `a = 3`, tres elevado a seis es setecientos veintinueve, que deja uno al dividirse entre siete.

Lo que cuesta es recordar las hipótesis: `p` primo y `a` no múltiplo de `p`. Sin ellas, la afirmación falla. La clase conecta con Euler, que la generaliza, con Exponenciación modular, que la aprovecha para reducir exponentes, y con Pruebas probabilísticas, que la usan como detector.

### B07-C17 — Residuos

La pregunta es qué restos pueden aparecer y cuáles quedan fuera cuando operamos módulo `n`. Un sistema completo de residuos es una lista de `n` enteros con restos distintos módulo `n`, de modo que cada entero cae exactamente en un representante. Un sistema reducido contiene solo los que son coprimos con `n`.

La idea central es que, al elegir representantes, podemos escoger los más cómodos: del cero al `n − 1`, o también los simétricos alrededor del cero. Un ejemplo breve: módulo siete, el menos uno y el seis son el mismo resto, y es más fácil calcular con menos uno que con seis.

Lo que cuesta es aceptar que un resto es una clase y no un solo número. La clase conecta con Aritmética modular, de la que es el vocabulario, con Función totiente, que cuenta los restos invertibles, y con Residuos cuadráticos, que estudia cuáles restos son cuadrados.

### B07-C19 — Primalidad

La pregunta es cómo decidir si un número es primo. El método más simple es la división de prueba: se intenta dividir entre todos los enteros hasta la raíz cuadrada. Funciona, pero se vuelve inviable para números de cientos de cifras.

La idea central es separar dos problemas. Decidir si un número es primo y encontrar sus factores no son la misma tarea, y la primera resulta mucho más fácil que la segunda. Un ejemplo breve: para saber si ciento uno es primo, basta probar con dos, tres, cinco y siete, que son los primos menores que su raíz, que es un poco mayor que diez.

Lo que cuesta es distinguir un criterio necesario de uno suficiente. Que un número pase una prueba no basta para llamarlo primo. La clase abre la línea que continúa con Pruebas probabilísticas y con Diferencia entre factorización y primalidad, y conecta con Primos y con la Criba de Eratóstenes.

### B07-C21 — Teorema fundamental de la aritmética

La pregunta es si la descomposición en primos es única. El teorema fundamental afirma que todo entero mayor que uno se escribe como producto de primos, y que esa escritura es única salvo el orden de los factores. Sesenta es dos por dos por tres por cinco, y no hay otra forma.

La idea central es que la unicidad no es evidente. Se apoya en un hecho clave: si un primo divide a un producto, divide a uno de los factores. Un ejemplo breve: con la descomposición se calcula el mcd y el mínimo común múltiplo comparando exponentes. Trescientos sesenta es dos al cubo por tres al cuadrado por cinco, y ochenta y cuatro es dos al cuadrado por tres por siete; el mcd toma los exponentes menores y da doce.

Lo que cuesta es apreciar que la unicidad puede fallar en otros sistemas numéricos, aunque eso queda fuera del bloque. La clase conecta con Primos, que la sostienen, con MCD, que la usa de otra forma, y con Función totiente, cuya fórmula depende de la factorización.

### B07-C22 — Algoritmo de Euclides extendido

La pregunta es si, además del mcd, podemos obtener una receta que lo escriba a partir de los dos números originales. El algoritmo extendido recorre los pasos de Euclides hacia atrás y entrega dos enteros `x` e `y` tales que `a·x + b·y = gcd(a, b)`.

La idea central es llevar la cuenta, en cada división, de cómo se expresa el resto como combinación de los números de partida. Un ejemplo breve: para mil setenta y uno y cuatrocientos sesenta y dos, el mcd es veintiuno y se obtiene como menos tres por mil setenta y uno más siete por cuatrocientos sesenta y dos. Se comprueba: menos tres mil doscientos trece más tres mil doscientos treinta y cuatro da veintiuno.

Lo que cuesta es la contabilidad de los signos y no perder el hilo de los coeficientes. Conviene hacerlo en una tabla. La clase conecta con Euclides, que la precede, con Identidad de Bézout, que es su enunciado teórico, y con Inversos modulares, que es su aplicación principal.

### B07-C23 — Identidad de Bézout

La pregunta es qué números se pueden fabricar sumando múltiplos de `a` y de `b`. La identidad de Bézout responde que los enteros de la forma `a·x + b·y` son exactamente los múltiplos del máximo común divisor. En particular, el mcd mismo se puede escribir así.

La idea central es que el mcd es el menor valor positivo que se puede construir con esas combinaciones. Un ejemplo breve: con monedas de seis y de diez unidades solo se pueden pagar cantidades pares, porque el mcd de seis y diez es dos; pagar una cantidad impar es imposible.

Lo que cuesta es distinguir existencia de cálculo. La identidad asegura que los coeficientes existen; el algoritmo extendido los encuentra. Además, hay infinitas parejas posibles, no una sola. La clase conecta con MCD, con Euclides extendido y con Inversos modulares, donde la identidad se vuelve herramienta.

### B07-C24 — Inversos modulares

La pregunta es cómo «deshacer» una multiplicación en el reloj. El inverso de `a` módulo `n` es un entero `x` con `a·x ≡ 1 (mod n)`. Existe exactamente cuando `a` y `n` son coprimos, y entonces se calcula con el algoritmo extendido.

La idea central es que, si hay inverso, se puede dividir: para resolver `a·x ≡ b` basta multiplicar por el inverso de `a`. Un ejemplo breve: el inverso de siete módulo cuarenta es veintitrés, porque siete por veintitrés es ciento sesenta y uno, que es cuatro veces cuarenta más uno.

Lo que cuesta es entender por qué a veces no existe. Módulo doce, el seis no tiene inverso, porque comparte factores con doce. La clase conecta con Euclides extendido y Bézout, que lo producen, con Teorema chino del resto, que lo necesita, y con Aplicaciones criptográficas, donde aparece constantemente.

### B07-C25 — Teorema chino del resto

La pregunta es cómo reconstruir un número a partir de sus restos respecto de varios módulos. El teorema afirma que, si los módulos son coprimos dos a dos, el sistema de congruencias tiene solución única módulo el producto de los módulos.

La idea central es que un número queda determinado por sus «sombras» en varios relojes de tamaños distintos. Un ejemplo breve: buscamos un número que deje dos al dividirse entre tres, tres al dividirse entre cinco y dos al dividirse entre siete. La única solución entre uno y ciento cinco es veintitrés.

Lo que cuesta es la construcción de la solución, que usa inversos modulares, y recordar la condición de coprimalidad. Si los módulos comparten factores, puede no haber solución o haber varias. La clase conecta con Inversos modulares, con Aritmética modular y con Aplicaciones, donde sirve para repartir un cálculo grande en varios pequeños.

### B07-C26 — Exponenciación modular

La pregunta es cómo calcular `a` elevado a `k` módulo `n` cuando `k` es enorme. Elevar primero y reducir después es imposible, porque el número intermedio tiene demasiadas cifras. La exponenciación rápida reduce en cada paso y usa la escritura binaria del exponente.

La idea central es elevar al cuadrado repetidamente y multiplicar solo cuando el bit del exponente vale uno. El costo crece con el número de cifras del exponente, no con su valor. Un ejemplo breve: tres elevado a doscientos módulo trece da nueve, y se obtiene con pocas multiplicaciones pequeñas.

Lo que cuesta es llevar el seguimiento de los bits y no olvidar reducir en cada multiplicación. La clase conecta con Aritmética modular, con Fermat y Euler, que permiten acortar el exponente, y con Pruebas probabilísticas, que dependen de esta operación para ser prácticas.

### B07-C27 — Función totiente

La pregunta es cómo calcular `φ(n)` sin contar uno por uno. La función cumple que `φ(p) = p − 1` para un primo, `φ(p^k) = p^k − p^(k−1)` para una potencia de primo, y es multiplicativa: `φ(m·n) = φ(m)·φ(n)` cuando `m` y `n` son coprimos.

La idea central es que, con la factorización de `n`, la función se obtiene multiplicando los factores por separado. Un ejemplo breve: treinta y seis es dos al cuadrado por tres al cuadrado, y `φ(36) = 2·1 · 3·2 = 12`. Se puede comprobar contando los coprimos con treinta y seis.

Lo que cuesta es recordar que la multiplicatividad exige coprimalidad: `φ(4)` no es `φ(2)·φ(2)`. La clase conecta con Teorema fundamental, que da la factorización, con Euler, que le da sentido, y con Orden multiplicativo, donde `φ(n)` acota el ciclo.

### B07-C28 — Pequeño teorema de Fermat y sus hipótesis

La pregunta es cuándo vale exactamente el teorema y qué ocurre cuando se violan sus condiciones. Si `p` es primo y no divide a `a`, entonces `a^(p−1) ≡ 1 (mod p)`. La clase trabaja con la forma equivalente `a^p ≡ a (mod p)`, válida incluso si `p` divide a `a`.

La idea central es separar el teorema de su recíproco. El teorema dice «primo implica la propiedad»; el recíproco, «la propiedad implica primo», es falso. Un ejemplo breve: quinientos sesenta y uno es compuesto, es tres por once por diecisiete, y aun así dos elevado a quinientos sesenta deja resto uno módulo quinientos sesenta y uno.

Lo que cuesta es aceptar que existen compuestos que imitan a los primos, y que dependen de la base elegida. La clase conecta con Fermat, que la introduce, con Pruebas probabilísticas, que parten de este límite, y con Primalidad.

### B07-C29 — Orden multiplicativo

La pregunta es cuánto tarda una potencia en volver al uno. El orden de `a` módulo `n`, con `a` coprimo con `n`, es el menor entero positivo `k` tal que `a^k ≡ 1 (mod n)`. Los valores de `k` que sirven son exactamente los múltiplos del orden.

La idea central es que las potencias de `a` recorren un ciclo, y el largo del ciclo divide a `φ(n)`. Un ejemplo breve: módulo siete, el orden de tres es seis, el de dos es tres y el de seis es dos, que son todos divisores de seis.

Lo que cuesta es distinguir entre «una potencia que da uno» y «la primera potencia que da uno». También cuesta ver que ciertos elementos recorren todos los restos invertibles; a esos se les llama raíces primitivas. La clase conecta con Euler y Fermat, que dan un exponente que siempre funciona, y con Residuos cuadráticos.

### B07-C30 — Residuos cuadráticos

La pregunta es qué restos son cuadrados perfectos módulo `n`. Un resto `a` es un residuo cuadrático módulo `p` si existe `x` con `x² ≡ a (mod p)`. Si no existe, se llama no residuo.

La idea central es que, para un primo impar, exactamente la mitad de los restos no nulos son residuos. Un ejemplo breve: módulo trece, los cuadrados de uno a doce son uno, cuatro, nueve, tres, doce y diez, o sea seis valores. El criterio de Euler dice que `a` es residuo cuando `a^((p−1)/2)` deja uno; si deja menos uno, no lo es. Para cinco módulo trece, la potencia vale doce, que es menos uno, y por tanto cinco no es residuo.

Lo que cuesta es ver el patrón de simetría: si `x` es raíz, también lo es `−x`. La clase conecta con Orden multiplicativo, con Euler y con Aplicaciones, donde la dificultad de extraer raíces cuadradas modulares sirve de base a algunas construcciones.

### B07-C31 — Pruebas probabilísticas de primalidad

La pregunta es cómo decidir con rapidez si un número enorme es primo, aceptando un pequeño margen de error. Una prueba probabilística elige bases al azar y aplica un test que un primo siempre supera y que un compuesto suele fallar. La más conocida es la de Miller y Rabin.

La idea central es que cada base aporta evidencia independiente. Si un compuesto impar puede engañar a lo sumo a una cuarta parte de las bases, tras `t` bases elegidas al azar la probabilidad de error se acota por un cuarto elevado a `t`. Un ejemplo breve: el quinientos sesenta y uno engaña al test de Fermat con base dos, pero la prueba de Miller y Rabin lo descarta con esa misma base.

Lo que cuesta es interpretar la probabilidad: no es la probabilidad de que el número sea primo, sino la de que un compuesto sobreviva. La clase conecta con Fermat y sus hipótesis, con Exponenciación modular y con la futura aleatorización del programa.

### B07-C32 — Criba de Eratóstenes

La pregunta es cómo listar todos los primos hasta un tope sin probar divisores uno por uno. La criba escribe los números desde dos hasta `N`, toma el primero sin tachar, tacha sus múltiplos y repite con el siguiente. Basta parar al llegar a la raíz de `N`.

La idea central es que cada compuesto cae por el menor de sus factores primos. Un ejemplo breve: hasta cincuenta sobreviven quince primos, desde el dos hasta el cuarenta y siete. Cuando se tachan los múltiplos de un primo, se puede empezar por su cuadrado, porque los anteriores ya cayeron.

Lo que cuesta es traducirla a un programa eficiente y entender su consumo de memoria. La criba sirve para listar, no para decidir si un número gigante es primo. La clase conecta con Primos, que son su objeto, con Teorema fundamental y con la Diferencia entre factorización y primalidad.

### B07-C33 — Diferencia entre factorización y primalidad

La pregunta es si saber que un número es compuesto equivale a saber de qué factores se compone. No. Existen pruebas que certifican que un número es compuesto sin entregar ningún divisor. Decidir y descomponer son problemas distintos y de dificultad práctica muy diferente.

La idea central es que la prueba de Fermat o la de Miller y Rabin pueden decir «compuesto» exhibiendo un testigo, un valor de la base, sin conocer factor alguno. Un ejemplo breve: para quinientos sesenta y uno, el testigo da una raíz del uno distinta de más y menos uno, y eso prueba que no es primo; recién después se factoriza a mano.

Lo que cuesta es evitar afirmar más de lo que se sabe. Decir que la factorización es «difícil» es una afirmación sobre los algoritmos conocidos, no un teorema demostrado. La clase conecta con Primalidad, con Pruebas probabilísticas y con Aplicaciones criptográficas y supuestos.

### B07-C34 — Aplicaciones criptográficas y supuestos

La pregunta es cómo se apoya la criptografía de clave pública en lo aprendido y qué se está suponiendo. Esquemas como RSA usan una potencia modular con un módulo que es producto de dos primos grandes, y su seguridad descansa en el supuesto de que factorizar ese producto es inviable para quien no conoce los primos.

La idea central es que el supuesto es una hipótesis de dificultad, no un teorema. Un ejemplo breve de juguete, solo para ver la mecánica: con módulo treinta y tres, que es tres por once, el totiente vale veinte, y se trabaja con exponentes e inversos módulo veinte. Con números tan pequeños no hay ninguna seguridad.

Lo que cuesta es separar la matemática de la ingeniería. Una implementación real exige parámetros grandes, aleatoriedad de calidad y protocolos revisados, y ningún ejemplo de este bloque debe usarse para proteger información. Los avances futuros, incluida la computación cuántica, pueden cambiar qué supuestos siguen vigentes. La clase conecta con casi todas las anteriores y abre la puerta al bloque de criptografía del programa.

## Conceptos clave paso a paso

Esta sección toma las ideas que sostienen el bloque y las explica con calma, una por una. Si alguna clase se te atasca, vuelve aquí.

### Dividir con resto: la raíz de todo

Todo parte de un hecho que ya conoces. Si tomas un entero `a` y un divisor positivo `n`, siempre existen un cociente `q` y un resto `r` con `a = n·q + r` y `0 ≤ r < n`. A eso se le llama división con resto, o división euclídea.

El resto está siempre entre cero y `n − 1`. Dividir entre doce deja doce restos posibles. Dividir entre dos solo deja dos, y por eso «par» e «impar» son los dos únicos restos módulo dos.

Hay un detalle con los negativos. En matemáticas, el resto nunca es negativo: menos diecisiete entre cinco tiene cociente menos cuatro y resto tres. Python respeta esa convención con `%` cuando el divisor es positivo. Otros lenguajes dan un resto negativo, y por eso conviene comprobar siempre qué convención usa la herramienta que estés usando.

### Divisor, múltiplo y mcd: tres palabras, una familia

«Divisor» y «múltiplo» son las dos caras de una misma relación. Si doce es múltiplo de cuatro, cuatro es divisor de doce. El máximo común divisor es el mayor número que es divisor de los dos a la vez, y el mínimo común múltiplo es el menor que es múltiplo de los dos.

Entre ellos hay una relación elegante: el producto de dos números positivos es igual al producto de su mcd por su mínimo común múltiplo. Para trescientos sesenta y ochenta y cuatro, el mcd es doce y el mínimo común múltiplo es dos mil quinientos veinte, y doce por dos mil quinientos veinte vale treinta mil doscientos cuarenta, que es trescientos sesenta por ochenta y cuatro.

### Por qué funciona Euclides

La idea tiene dos pasos. Primero: cualquier número que divida a `a` y a `b` también divide a `a − k·b` para cualquier `k`, porque la divisibilidad respeta sumas y restas. Segundo: lo mismo vale al revés. Por tanto, los divisores comunes de `a` y `b` son exactamente los de `b` y `a mod b`.

Como los dos tienen los mismos divisores comunes, tienen el mismo mayor divisor común. Y como el resto es siempre menor que el divisor, los números se achican en cada vuelta hasta que el resto se anula. Ese último divisor no nulo es el mcd.

Un dato sobre la velocidad: el número de pasos crece como el número de cifras, no como el tamaño del número. Para números de cientos de cifras bastan unos cientos de divisiones. Es una de las razones por las que el algoritmo sigue vivo después de más de dos mil años.

### Congruencia como relación de equivalencia

Decir que `a ≡ b (mod n)` equivale a decir que `n` divide a `a − b`. Es una relación de equivalencia: cada número es congruente consigo mismo, si `a ≡ b` entonces `b ≡ a`, y si `a ≡ b` y `b ≡ c` entonces `a ≡ c`.

Esas tres propiedades parten los enteros en `n` grupos, uno por resto. Cada grupo se llama clase de residuos. Operar con congruencias es operar con grupos enteros a la vez, y por eso se puede sustituir un número por cualquier otro de su clase sin cambiar el resultado de sumas y productos.

### Qué se puede y qué no se puede hacer con restos

Se puede sumar, restar y multiplicar. Se puede elevar a una potencia natural. Todo eso respeta las congruencias.

No siempre se puede dividir ni cancelar. De `6·a ≡ 6·b (mod 12)` no se deduce `a ≡ b (mod 12)`: por ejemplo, seis por uno y seis por tres dejan el mismo resto seis módulo doce, aunque uno y tres son distintos. Se puede cancelar un factor solo si es coprimo con el módulo, o si se divide también el módulo por el mcd. Tampoco se puede reducir un exponente módulo `n`: el exponente se reduce módulo `φ(n)`, y solo bajo las hipótesis del teorema de Euler.

### Inverso: la división del reloj

Un inverso de `a` módulo `n` es un número que, multiplicado por `a`, deja uno. Existe cuando el mcd de `a` y `n` es uno. La razón es la identidad de Bézout: si hay `x` e `y` con `a·x + n·y = 1`, al reducir módulo `n` queda `a·x ≡ 1`.

Cuando el mcd no es uno, no hay inverso, porque cualquier múltiplo de `a` comparte ese factor con `n` y jamás puede dejar resto uno. Este es el origen de que módulo un primo todo resto no nulo sea invertible, mientras que módulo doce solo lo sean uno, cinco, siete y once.

### Exponentes enormes, cálculos pequeños

Para calcular `a^k mod n` se escribe `k` en binario y se eleva al cuadrado una y otra vez, reduciendo en cada paso. Un exponente de mil bits necesita del orden de mil cuadrados y, como mucho, mil multiplicaciones más, todas con números menores que `n`.

Además, si `a` y `n` son coprimos, se puede reducir primero el exponente módulo `φ(n)`, por el teorema de Euler. Con ambas ideas, calcular una potencia enorme se vuelve cuestión de segundos.

### Probar que algo es compuesto frente a probar que es primo

Hay una asimetría útil. Para mostrar que un número es compuesto basta un testigo: un divisor, o una base que rompa el test. Para mostrar que es primo hace falta agotar todas las posibilidades o aportar un certificado más delicado.

Las pruebas probabilísticas aprovechan la asimetría. Cuando dicen «compuesto», tienen un testigo y no se equivocan. Cuando dicen «probablemente primo», puede que el número sea un compuesto con mala suerte, aunque cada base adicional reduce esa posibilidad.

### Conjeturas, teoremas y supuestos

En este bloque conviven tres tipos de afirmaciones. Los teoremas están demostrados: la unicidad de la factorización, el teorema de Euler, el teorema chino del resto. Los hechos computacionales se han comprobado con programas: por ejemplo, que hay veinticinco primos hasta cien. Y los supuestos de dificultad son hipótesis no demostradas, como que factorizar un producto de dos primos grandes es inviable con los algoritmos conocidos.

Confundir los tres tipos es la fuente del error más grave. Cuando alguien dice que un sistema es «seguro», conviene preguntar sobre qué supuesto descansa y quién ha intentado romperlo.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final con el resultado de Python.

### Ejemplo 1: máximo común divisor con Euclides

Queremos el máximo común divisor de 1071 y 462. Dividimos y nos quedamos con el resto.

Paso 1: 1071 entre 462 da cociente 2 y resto 147, porque 2 por 462 es 924 y 1071 menos 924 es 147. Paso 2: 462 entre 147 da cociente 3 y resto 21, porque 3 por 147 es 441. Paso 3: 147 entre 21 da cociente 7 y resto 0. El último resto distinto de cero es 21, y ese es el máximo común divisor.

Como control, comprueba que 21 divide a los dos: 1071 es 21 por 51, y 462 es 21 por 22. Y como 51 y 22 no comparten divisores, no hay un divisor común mayor.

```python
from math import gcd
print(gcd(1071, 462), 1071 // 21, 462 // 21, gcd(51, 22))
```

### Ejemplo 2: la combinación de Bézout y el inverso de 7 módulo 40

Primero buscamos el mcd de 7 y 40 y guardamos los pasos. 40 entre 7 da cociente 5 y resto 5, o sea 40 = 5·7 + 5. Luego 7 entre 5 da cociente 1 y resto 2, o sea 7 = 1·5 + 2. Después 5 entre 2 da cociente 2 y resto 1, o sea 5 = 2·2 + 1. El resto 1 nos dice que el mcd es 1, así que 7 y 40 son coprimos.

Ahora volvemos hacia atrás. Del último paso, 1 = 5 − 2·2. Sustituimos 2 = 7 − 5: queda 1 = 5 − 2·(7 − 5) = 3·5 − 2·7. Sustituimos 5 = 40 − 5·7: queda 1 = 3·(40 − 5·7) − 2·7 = 3·40 − 17·7.

Esa igualdad dice que −17 por 7 más 3 por 40 vale 1. Reduciendo módulo 40, −17·7 ≡ 1. El número −17 es congruente con 23 módulo 40, así que el inverso de 7 es 23. Comprobación: 7 por 23 es 161, y 161 menos 4 por 40 es 1.

```python
print(pow(7, -1, 40), 7 * 23 % 40, 3 * 40 - 17 * 7)
```

### Ejemplo 3: el teorema chino del resto con tres relojes

Buscamos un número `x` que deje resto 2 al dividirse entre 3, resto 3 al dividirse entre 5 y resto 2 al dividirse entre 7. Los módulos 3, 5 y 7 son coprimos dos a dos, así que el teorema garantiza una solución única módulo 3·5·7 = 105.

Paso 1: de la primera condición, `x` es de la forma 2, 5, 8, 11, 14, 17, 20, 23, ... Paso 2: quedamos con los que dejan resto 3 al dividirse entre 5; de la lista, el 8 lo cumple, y los siguientes con ese resto aparecen cada 15, es decir 8, 23, 38, ... Paso 3: de esos, buscamos el que deja resto 2 entre 7. El 8 deja 1, el 23 deja 2. Por tanto `x = 23`.

Verificación: 23 entre 3 es 7 con resto 2; entre 5 es 4 con resto 3; entre 7 es 3 con resto 2. Y, como indica el teorema, la solución es única entre 1 y 105.

```python
print([x for x in range(1, 106) if x % 3 == 2 and x % 5 == 3 and x % 7 == 2])
```

### Ejemplo 4: una potencia gigantesca con restos pequeños

Queremos 3 elevado a 200 módulo 13. Elevar y luego dividir daría un número de casi cien cifras. Hay un camino corto.

Paso 1: 13 es primo y 3 no es múltiplo de 13, así que, por Fermat, 3 elevado a 12 deja 1 módulo 13. Paso 2: dividimos el exponente entre 12: 200 = 16·12 + 8. Entonces 3^200 = (3^12)^16 · 3^8 ≡ 1·3^8. Paso 3: 3^4 = 81, que deja 3 módulo 13, porque 81 − 78 = 3. Luego 3^8 ≡ 3·3 = 9.

El resultado es 9. Fíjate en la lógica: la hipótesis de Fermat permitió acortar el exponente de 200 a 8. Si el módulo no fuera primo, habría que usar el totiente en lugar de `p − 1`.

```python
print(pow(3, 200, 13), pow(3, 200 % 12, 13))
```

### Ejemplo 5: la criba hasta 50 y la función totiente

Escribimos del 2 al 50. El 2 queda; tachamos 4, 6, 8, y así todos los pares. El 3 queda; tachamos 9, 15, 21, 27, 33, 39, 45, es decir, los múltiplos impares empezando por su cuadrado. El 5 queda; tachamos 25 y 35. El 7 queda; tachamos 49. Ya no hace falta seguir, porque el siguiente primo, 11, tiene cuadrado 121, mayor que 50.

Sobreviven 15 números: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43 y 47. Es una cantidad que se verifica contando uno por uno.

Para la totiente, tomamos 36 = 2²·3². Por la fórmula, φ(36) = (4 − 2)·(9 − 3) = 2·6 = 12. Los coprimos con 36 entre 1 y 36 son 1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31 y 35, que son doce.

```python
from math import gcd
n = 50
marca = [True] * (n + 1)
marca[0] = marca[1] = False
for i in range(2, 8):
    if marca[i]:
        for j in range(i * i, n + 1, i):
            marca[j] = False
print(sum(marca), sum(1 for k in range(1, 37) if gcd(k, 36) == 1))
```

### Ejemplo 6: un impostor, el número 561

El número 561 es compuesto: 3 por 11 por 17. Veamos cómo engaña al test de Fermat. Con base 2, que es coprima con 561, el cálculo da 2^560 ≡ 1 (mod 561), igual que si 561 fuera primo. Un test que solo mirara esto lo declararía «probablemente primo».

Aplicamos ahora la versión de Miller y Rabin. Escribimos 560 = 2⁴·35. Calculamos 2^35 ≡ 263 (mod 561). Luego elevamos al cuadrado: 263² ≡ 166, después 166² ≡ 67 y por último 67² ≡ 1. La cadena fue 263, 166, 67, 1. Nunca apareció 560, que es −1 módulo 561, antes de llegar al 1.

Eso es una señal clara. En un primo, la única raíz cuadrada de 1 distinta de 1 es −1. Aquí 67² ≡ 1 con 67 distinto de 1 y de 560, así que 561 no puede ser primo. Un solo testigo basta para declararlo compuesto, y no hizo falta factorizarlo.

Para contraste, el 97 es primo y supera la prueba con la base 2.

```python
def mr(n, a):
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    x = pow(a, d, n)
    if x in (1, n - 1):
        return "pasa"
    for _ in range(r - 1):
        x = x * x % n
        if x == n - 1:
            return "pasa"
    return "compuesto"
print(pow(2, 560, 561), mr(561, 2), mr(97, 2), 3 * 11 * 17)
```

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten. Reconocerlos con antelación es la mejor vacuna.

El primero es confundir «a divide a b» con «a dividido entre b». La primera es una afirmación que puede ser cierta o falsa. La segunda es una operación. Además, `a | b` no es lo mismo que `b | a`: tres divide a doce, pero doce no divide a tres.

El segundo es creer que el uno es primo o que el dos no lo es. Por definición, un primo tiene exactamente dos divisores positivos, y el uno solo tiene uno. El dos es primo, y es el único primo par.

El tercero es probar divisores sin parar. Para saber si un número es primo basta probar hasta su raíz cuadrada. Pasar de ahí es trabajo repetido.

El cuarto es tratar el signo de congruencia como un igual. De `a ≡ b (mod n)` no se deduce `a = b`. Y lo contrario también falla: dos números pueden ser iguales módulo uno y distintos módulo otro.

El quinto es cancelar sin permiso. De `6·a ≡ 6·b (mod 12)` no sale `a ≡ b`. Solo se cancela un factor que sea coprimo con el módulo. Ante la duda, mira si existe el inverso.

El sexto es reducir el exponente módulo `n` en lugar de módulo `φ(n)`. En `a^k mod n`, el exponente vive en un mundo distinto del de la base. Además, esa reducción exige que `a` y `n` sean coprimos.

El séptimo es aplicar Fermat sin mirar las hipótesis. El módulo debe ser primo, y la base no debe ser múltiplo suyo. Si el módulo es compuesto, usa Euler, y aun así con coprimalidad.

El octavo es creer que superar el test de Fermat prueba que un número es primo. No es así: los impostores existen, como 561 o 341. Un test que puede equivocarse en un sentido debe leerse con ese sesgo en mente.

El noveno es leer mal la probabilidad de las pruebas probabilísticas. El error acotado se refiere a la chance de que un compuesto sobreviva a las bases elegidas al azar. No es la «probabilidad de que el número sea primo», que no tiene sentido para un número fijo: o es primo o no lo es.

El décimo es olvidar que el inverso no siempre existe. Módulo un número compuesto, hay restos que no se pueden dividir. Antes de calcular un inverso, calcula el mcd.

El undécimo es confundir primalidad con factorización. Saber que un número es compuesto no da sus factores, y la dificultad práctica de ambos problemas es muy distinta.

El duodécimo es llamar «demostrado» a lo comprobado por ordenador en un rango. Comprobar mil millones de casos no prueba un enunciado para todos los enteros. Tampoco una conjetura bien conocida se convierte en teorema por haber resistido muchos intentos.

El decimotercero es tomar la criptografía de juguete por criptografía real. Un ejemplo con módulo treinta y tres sirve para ver la mecánica, y nada más. Ningún sistema real se protege con números de dos cifras, y cualquier diseño real exige revisión experta.

Y un último malentendido, más general: pensar que la teoría de números es solo curiosidad. Sus herramientas sostienen buena parte de los generadores pseudoaleatorios y de la seguridad informática, de modo que un error de comprensión aquí puede arrastrarse a bloques posteriores.

## Glosario bilingüe

- **Divisibilidad / divisibility**: relación `a | b` cuando existe un entero `k` con `b = a·k`.
- **Múltiplo / multiple**: número que resulta de multiplicar otro por un entero.
- **Divisor / divisor**: número que divide exactamente a otro.
- **Primo / prime**: entero mayor que uno con solo dos divisores positivos.
- **Compuesto / composite**: entero mayor que uno que no es primo.
- **Coprimos / coprime o relatively prime**: dos enteros cuyo máximo común divisor es uno.
- **Máximo común divisor (mcd) / greatest common divisor (gcd)**: el mayor entero que divide a dos números.
- **Mínimo común múltiplo / least common multiple (lcm)**: el menor entero positivo múltiplo de dos números.
- **Algoritmo de Euclides / Euclidean algorithm**: método de divisiones sucesivas para hallar el mcd.
- **Identidad de Bézout / Bézout's identity**: el mcd se escribe como `a·x + b·y` con `x` e `y` enteros.
- **Congruencia / congruence**: relación `a ≡ b (mod n)` cuando `n` divide a `a − b`.
- **Módulo / modulus**: el número `n` respecto del cual se toman los restos.
- **Residuo o resto / residue o remainder**: lo que sobra al dividir.
- **Clase de residuos / residue class**: conjunto de enteros con el mismo resto.
- **Inverso modular / modular inverse**: número `x` con `a·x ≡ 1 (mod n)`.
- **Teorema chino del resto / Chinese remainder theorem**: reconstrucción de un número desde sus restos con módulos coprimos.
- **Función totiente / Euler's totient function**: cantidad de enteros entre uno y `n` coprimos con `n`.
- **Teorema de Euler / Euler's theorem**: `a^φ(n) ≡ 1 (mod n)` si `a` y `n` son coprimos.
- **Pequeño teorema de Fermat / Fermat's little theorem**: caso de Euler con módulo primo.
- **Orden multiplicativo / multiplicative order**: menor exponente positivo que lleva una potencia al uno.
- **Raíz primitiva / primitive root**: elemento cuyo orden es el máximo posible.
- **Residuo cuadrático / quadratic residue**: resto que es cuadrado módulo `n`.
- **Criba de Eratóstenes / sieve of Eratosthenes**: método de tachado de múltiplos para listar primos.
- **Testigo / witness**: valor que prueba que un número es compuesto.
- **Pseudoprimo / pseudoprime**: compuesto que supera una prueba pensada para primos.
- **Número de Carmichael / Carmichael number**: compuesto que supera el test de Fermat con toda base coprima.
- **Prueba de Miller y Rabin / Miller–Rabin test**: prueba probabilística de primalidad con testigos.
- **Factorización / factorization**: descomposición de un entero en factores primos.
- **Supuesto de dificultad / hardness assumption**: hipótesis de que cierto problema es inviable de resolver con los métodos conocidos.

## Al terminar podrás

- Explicar qué significa que un entero divida a otro y justificar con pasos las propiedades básicas de la divisibilidad.
- Decidir si un número pequeño es primo, listar los primos hasta un tope con la criba y descomponer un entero en primos.
- Calcular un máximo común divisor con el algoritmo de Euclides y explicar por qué funciona.
- Escribir el mcd como combinación entera con el algoritmo extendido y comprobar la identidad de Bézout.
- Operar con congruencias, saber qué operaciones respetan y reconocer cuándo no se puede cancelar.
- Decidir si existe el inverso de un resto, calcularlo y usarlo para resolver una congruencia lineal.
- Resolver un sistema de congruencias con el teorema chino del resto.
- Calcular una potencia modular grande con exponenciación rápida y con reducción del exponente.
- Calcular la función totiente de un entero a partir de su factorización.
- Enunciar los teoremas de Euler y de Fermat con sus hipótesis, y dar un ejemplo donde fallan sin ellas.
- Calcular el orden de un resto y reconocer residuos cuadráticos con el criterio de Euler.
- Explicar cómo funciona una prueba probabilística de primalidad, qué prueba y qué no.
- Distinguir primalidad de factorización y enumerar los supuestos de dificultad que sostienen la criptografía de clave pública.

## El hilo entre las clases

El bloque se puede leer como una sola historia contada en cuatro actos.

En el primer acto se construye el vocabulario. La divisibilidad y los primos dicen de qué están hechos los enteros. El mcd y Euclides dicen cómo comparar dos de ellos. Hasta aquí todo es aritmética de siempre, mirada con más cuidado.

En el segundo acto aparece la idea nueva: el resto como objeto. Las congruencias y la aritmética modular permiten operar con restos, y los residuos ponen nombre a sus clases. A partir de este punto, los números dejan de ser una recta infinita y se vuelven un círculo finito, y todo el bloque pasa a ocurrir en mundos pequeños y completamente calculables.

En el tercer acto se afina la maquinaria. El teorema fundamental asegura que la factorización es única. El algoritmo extendido y Bézout permiten dividir en el reloj, y de ahí salen los inversos y el teorema chino. La exponenciación modular muestra que los exponentes enormes no son un problema, y la función totiente cuenta los restos invertibles que Euler y Fermat usan para domar esas potencias.

En el cuarto acto se aplica todo. El orden multiplicativo y los residuos cuadráticos dan estructura a los ciclos. La criba y las pruebas probabilísticas atacan la pregunta de qué números son primos. La diferencia entre factorizar y decidir primalidad aclara qué es fácil y qué es difícil, y las aplicaciones criptográficas muestran cómo esa diferencia se convierte en un supuesto del que depende la seguridad.

Un buen ejercicio de repaso es elegir una clase del final y rastrear hacia atrás de qué depende. El inverso modular necesita Bézout, que necesita el algoritmo extendido, que necesita Euclides, que necesita la división con resto. Esa cadena de dependencias es el esqueleto del bloque, y el diagrama del mapa la resume.

## Debates abiertos y límites

La teoría de números está llena de preguntas fáciles de formular y todavía abiertas. Este bloque no las resuelve; las nombra para que sepas dónde termina el terreno firme.

El primer límite es la distinción entre lo demostrado y lo observado. Hay enunciados sobre primos que se han comprobado en rangos enormes y que, sin embargo, no tienen demostración. Una comprobación por ordenador, por extensa que sea, no es una prueba. Si encuentras un enunciado de este tipo, conviene verificar su estado en fuentes especializadas, y en este documento no se afirma el estado de ninguna conjetura concreta.

El segundo límite es la dificultad de factorizar. Se cree que factorizar un producto de dos primos muy grandes es inviable con los métodos conocidos, y toda la criptografía de clave pública descansa en esa creencia, junto con otras de naturaleza parecida. Pero no hay una demostración de que sea inviable. Se trata de un supuesto, y un avance matemático o tecnológico podría modificarlo. Cuál sea el efecto de la computación cuántica sobre estos supuestos se estudia en otros bloques del programa, y aquí solo conviene retener que depende de máquinas y algoritmos que hay que examinar con fuentes fiables.

El tercer límite es el contraste entre probabilidad y certeza. Las pruebas probabilísticas de primalidad son rápidas y, usadas con cuidado, dan errores tan pequeños que en la práctica se ignoran. Existen también métodos que certifican la primalidad sin margen de error, y se ha demostrado que decidir si un número es primo se puede hacer en tiempo polinómico. Qué método conviene en cada contexto es una decisión de ingeniería con costos de velocidad y de garantías, no una cuestión de «verdad».

El cuarto límite es el paso de la matemática a la implementación. Entender que `a^e mod n` es una operación bien definida no basta para escribir un sistema seguro. Las fugas de información por tiempos de ejecución, la mala calidad de los números aleatorios y los errores de protocolo han roto sistemas cuya matemática era correcta. Por eso este bloque no incluye ninguna construcción criptográfica para uso real.

El quinto límite es el uso de la aritmética modular en el azar. Los generadores pseudoaleatorios congruenciales usan restos para producir secuencias que parecen aleatorias. Son deterministas, y por tanto predecibles para quien conozca sus parámetros. Esa predictibilidad se retomará cuando el programa llegue a la simulación y a la auditoría de aleatoriedad. En ningún caso la teoría de números permite predecir un sorteo genuinamente aleatorio, ni tampoco lo hace la inteligencia artificial ni la computación cuántica.

Un último debate, de carácter pedagógico: cuánto conviene calcular a mano y cuánto delegar en Python. La postura de este bloque es intermedia. Calcula a mano lo pequeño para entender el mecanismo, y verifica con código lo grande para no depender de tu paciencia.

## Cómo estudiar el bloque

Lo más importante es ir en orden. La secuencia de la tabla de clases está pensada para que cada clase use lo anterior, y saltarse una suele pagarse más adelante.

Estudia cada clase en tres pasadas. En la primera, lee con calma y trata de reproducir con tus palabras la pregunta que responde. En la segunda, haz a mano los ejemplos con números pequeños; los restos de reloj módulo siete o módulo doce son un laboratorio perfecto. En la tercera, comprueba con Python y compara. Si no coincide, el error casi siempre es de signo, de reducción olvidada o de una hipótesis que no se cumplía.

Haz tablas. Una tabla de multiplicar módulo siete, de seis por seis, enseña más que una página de teoría: verás que cada fila contiene los seis restos una sola vez. Una tabla módulo doce, en cambio, muestra filas con repeticiones y ceros, y explica de golpe por qué algunos restos no tienen inverso.

Pregúntate siempre por las hipótesis. Ante cada teorema, escribe en una línea qué se necesita para que valga y busca un ejemplo donde falte esa condición. Es el mejor antídoto contra el error de aplicar una regla fuera de su terreno.

Distingue lo que memorizas de lo que entiendes. Los criterios de divisibilidad, la fórmula de la totiente y el pequeño teorema son cosas que se pueden olvidar, y reconstruirlas es parte del aprendizaje. Si puedes derivar una regla en dos minutos, no la necesitas memorizada.

Dedica un rato a cada clase a pensar en el costo. ¿Cuántos pasos hace el método? ¿Crece con el número o con sus cifras? Esa pregunta, que parece secundaria, es la que separa un método útil de uno puramente teórico, y volverá en los bloques de complejidad.

Por último, usa la autoevaluación del bloque sin mirar las respuestas al principio. Responde a mano, anota dónde dudaste y vuelve a la clase correspondiente. Dos o tres vueltas bastan para que las ideas dejen de parecer trucos.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veinticuatro clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento, justificando por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Calcula un mcd con Euclides y escríbelo como combinación entera. Halla un inverso modular y úsalo para resolver una congruencia lineal. Resuelve un sistema de dos o tres congruencias con el teorema chino. Calcula una potencia modular grande reduciendo el exponente. Explica con un ejemplo por qué superar el test de Fermat no demuestra que un número sea primo. Y di con claridad qué se supone, y no se demuestra, cuando se afirma que un sistema de clave pública es seguro. Si lo logras con calma y con comprobación, estás listo para pasar al siguiente bloque.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las clases de B07 son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Euclides, *Elementos*, libro VII: fuente clásica del algoritmo de las divisiones sucesivas y de las primeras propiedades de la divisibilidad. Consulta en línea no verificada de la edición concreta.
- Hardy, G. H. y Wright, E. M., *An Introduction to the Theory of Numbers*: manual clásico que cubre divisibilidad, congruencias, primos y funciones aritméticas. Consulta en línea no verificada de la edición vigente.
- Ireland, K. y Rosen, M., *A Classical Introduction to Modern Number Theory*: introducción más técnica, con residuos cuadráticos y aplicaciones. Consulta en línea no verificada.
- Knuth, D. E., *The Art of Computer Programming*, volumen 2, «Seminumerical Algorithms»: análisis del algoritmo de Euclides y de la aritmética de números grandes. Consulta en línea no verificada.
- Crandall, R. y Pomerance, C., *Prime Numbers: A Computational Perspective*: pruebas de primalidad y factorización desde el punto de vista computacional. Consulta en línea no verificada.
- Documentación oficial de Python sobre `pow` con tres argumentos y sobre el módulo `math` (`gcd`): consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B06 Conjuntos y relaciones](../B06/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B08 Grafos →](../B08/README.md)**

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
