<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 11 — Conteo básico

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 162 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-162-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B10 Complejidad discreta](../B10/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B12 Conteo avanzado →](../B12/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 11 — Conteo básico](../../assets/diagramas/bloques/B11.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque enseña a contar sin contar uno por uno. Parece una contradicción, pero es justo lo que hace la combinatoria elemental: encontrar cuántos casos hay sin tener que escribirlos todos. Cuántas claves de cuatro letras existen, de cuántas maneras se puede formar un comité, cuántos repartos distintos admite un montón de monedas entre varias cajas. Son preguntas de apariencia sencilla que, mal planteadas, producen respuestas absurdas.

¿Por qué importa en un programa sobre azar e incertidumbre? Porque en muchos modelos la probabilidad de un suceso se calcula como un cociente: casos favorables entre casos posibles. Esa idea es la base de la probabilidad clásica, y solo funciona si sabemos contar con exactitud el numerador y el denominador. Un error de conteo no se corrige después con una fórmula más elegante. Se arrastra hasta el final y contamina todo el cálculo.

El bloque empieza por las dos reglas que sostienen todo lo demás. La regla aditiva dice cómo contar cuando hay alternativas que no se solapan. La regla multiplicativa dice cómo contar cuando hay decisiones sucesivas. A partir de ellas se construyen el factorial, las permutaciones, las variaciones, las combinaciones y los multiconjuntos. Es decir, las respuestas a una misma pregunta, elegir objetos de un grupo, según dos detalles: si el orden importa y si se pueden repetir elementos.

Después aparecen los coeficientes binomiales, que son los números de las combinaciones, y el triángulo de Pascal, que los ordena en una tabla con una regla de formación muy sencilla. Con esos ingredientes se estudian ideas más finas: el principio de biyección, la diferencia entre muestrear con y sin reemplazo, el conteo de arreglos con elementos repetidos, los coeficientes multinomiales, las identidades de Pascal y de Vandermonde y la técnica de estrellas y barras.

La última parte del bloque trata de estrategias y de hábitos. Contar por complemento, es decir, contar lo que no queremos y restarlo del total. Contar dos veces la misma cosa de dos maneras para obtener una igualdad. Enumerar combinaciones en orden lexicográfico, que es el orden del diccionario. Elegir una combinación al azar de modo que todas tengan la misma probabilidad. Verificar con ordenador los conteos pequeños. Y, por fin, entender cómo crece la cantidad de combinaciones cuando cambian los parámetros, algo que explica por qué ciertos problemas pasan en pocos pasos de «manejables» a «imposibles de enumerar».

Una advertencia sobre el estado del trabajo. El temario de las veintitrés clases está revisado, pero todas ellas son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento es, por tanto, una guía de estudio que explica con calma lo que se estudiará, no una colección de clases terminadas ni revisadas por una persona independiente. Los ejemplos numéricos que aparecen aquí se comprobaron con código antes de escribirlos.

Un último matiz sobre el espíritu del bloque. Aquí no hay apuestas, ni sistemas, ni consejos para ganar. Los ejemplos hablan de claves, comités, cajas, palabras y barajas, y cualquier mención a sorteos es solo un caso de conteo. Contar bien las posibilidades no permite predecir un sorteo honesto; permite, como mucho, saber qué tan pequeña es la parte favorable dentro del conjunto total.

## Por qué está en ese lugar de la ruta

B11 se apoya en dos bloques anteriores: [B01](../B01/README.md), de aritmética, y [B06](../B06/README.md), de conjuntos y relaciones. De B01 necesita soltura con enteros, fracciones, potencias y orden de magnitud, porque las fórmulas de conteo mezclan productos, cocientes y números que crecen muy deprisa. Quien se atasca al simplificar una fracción como cuarenta entre veinticuatro tendrá que repetir esa práctica aquí, una y otra vez.

De B06 necesita el lenguaje de los conjuntos. Contar es, en el fondo, hablar del tamaño de un conjunto. Los términos «unión», «intersección», «complemento», «par ordenado», «subconjunto» y «partición» aparecen en casi todas las clases. La regla aditiva es el tamaño de una unión de conjuntos disjuntos. La regla multiplicativa es el tamaño de un producto cartesiano. El conteo por complemento usa el complemento de un conjunto dentro del universo. Si esos conceptos no están claros, las fórmulas se memorizan sin entenderlas, y eso es lo que hay que evitar.

La justificación del bloque en el currículo es esta: antes de condensar combinaciones, aprender a reconocer qué se cuenta y qué queda fuera. La palabra clave es «reconocer». Casi nadie falla en multiplicar; la dificultad está en decidir qué multiplicar. Este bloque entrena esa decisión. Por eso se insiste tanto en preguntas como «¿importa el orden?», «¿puede repetirse un elemento?» y «¿cómo sé que no estoy contando dos veces lo mismo?».

El lugar en la ruta tiene también una razón de sentido práctico. Los bloques de probabilidad que vienen después usan el conteo de forma constante: la probabilidad uniforme, las distribuciones binomial e hipergeométrica, los problemas de muestreo y las simulaciones. Cuando lleguen, será un alivio no tener que detenerse a recordar si una cifra sale de `C(n,k)` o de `n^k`. Aquí se paga esa deuda con calma, con ejemplos pequeños que se pueden listar a mano.

Por último, el bloque es un buen ejercicio de honestidad intelectual. Contar mal es fácil y suena convincente. Quien dice «hay 50 formas» con seguridad puede estar equivocado por un factor de dos o de seis. El hábito que se entrena aquí, comprobar con un caso pequeño antes de confiar en una fórmula, será útil en todo el programa.

## Antes de empezar

Necesitas saber sumar, multiplicar y dividir con enteros, simplificar fracciones sencillas y manejar potencias pequeñas. Necesitas también reconocer qué es un conjunto, cuándo dos conjuntos no se solapan y qué significa «el resto» de un conjunto dentro de otro más grande. Si esas ideas te suenan, estás listo. Si no, un repaso rápido de B01 y B06 te ahorrará tropiezos.

Tres hábitos te ayudarán desde la primera clase. El primero es empezar siempre por un caso diminuto: tres objetos, dos elecciones. Con casos así puedes escribir todas las posibilidades en una hoja, y esa lista es tu juez final. El segundo hábito es describir el proceso de elección como una secuencia de decisiones: primero elijo esto, luego aquello. Casi todo conteo se resuelve así. El tercero es preguntarte, antes de usar una fórmula, qué dice el enunciado sobre el orden y sobre las repeticiones.

El código que aparece en el bloque es Python y sirve como cuaderno de comprobación. Se usan sobre todo tres herramientas: la función `math.comb` para las combinaciones, la función `math.factorial` para los factoriales y el módulo `itertools` para generar todas las posibilidades de un caso pequeño. No hace falta programar de antemano. Basta con leer la salida y compararla con tu cálculo a mano. Si ambas cifras coinciden, ganas confianza; si no, has descubierto algo que merece una segunda mirada.

Una nota de notación. Escribiremos `n!` para el factorial de n, que se lee «n factorial». Escribiremos `C(n,k)` para el número de combinaciones de k elementos tomados entre n, que se lee «n sobre k» o «combinaciones de n tomados de k en k». Escribiremos `n^k` para n elevado a k. Cada símbolo se explica de nuevo la primera vez que aparece en una sección, y en el glosario del final encontrarás los términos con su equivalente en inglés, útil para leer fuentes en ese idioma.

Una última recomendación de ánimo. Mucha gente cree que la combinatoria es un territorio de trucos y que o se tiene «el ojo» o no se tiene. No es así. Hay pocas ideas, y se repiten. Quien las domina resuelve problemas nuevos reconociendo la misma estructura bajo otro disfraz. Lo que se necesita es práctica con ejemplos pequeños y paciencia para plantear bien antes de calcular.

## Mapa del bloque

El bloque tiene veintitrés clases repartidas en dos fases desiguales, y conviene decirlo con claridad porque aquí las fases no pesan lo mismo. La primera fase, de núcleo conceptual, reúne diez clases que construyen las herramientas: regla aditiva, regla multiplicativa, factorial, permutaciones, variaciones, combinaciones, repeticiones, multiconjuntos, coeficientes binomiales y triángulo de Pascal. La segunda fase, de profundización y transferencia, reúne trece clases que afinan, conectan y ponen a prueba lo anterior. Es la fase más larga, porque es donde se aprende a elegir la herramienta adecuada ante un problema nuevo.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  RA[Regla aditiva] --> RM[Regla multiplicativa]
  RM --> FA[Factorial]
  FA --> PE[Permutaciones]
  RM --> VA[Variaciones]
  PE --> VA
  VA --> CO[Combinaciones]
  CO --> CB[Coeficientes binomiales]
  CB --> TP[Triángulo de Pascal]
  VA --> RE[Repeticiones]
  CO --> MU[Multiconjuntos]
  RE --> MU
  RA --> BI[Principio de biyección]
  BI --> CP[Conteo por complemento]
  BI --> DC[Doble conteo]
  RM --> SR[Orden con y sin reemplazo]
  CO --> SO[Selección sin orden]
  PE --> AR[Arreglos con repetidos]
  AR --> MN[Coeficientes multinomiales]
  TP --> PV[Pascal y Vandermonde]
  MU --> EB[Estrellas y barras]
  CO --> LX[Enumeración lexicográfica]
  LX --> MZ[Muestreo uniforme]
  CB --> CR[Crecimiento de C n k]
  DC --> VE[Verificación de conteos pequeños]
```

La primera figura es un mapa visual de las veintitrés clases, ordenadas tal como se estudian. Cada fila se lee de izquierda a derecha, y la flecha punteada indica que se baja a la fila siguiente. Los tonos ámbar corresponden al núcleo conceptual y los azules a la profundización. Fíjate en la diferencia de tamaño entre ambas franjas: diez cajas arriba y trece abajo. Es una forma visual de recordar que lo más largo del bloque no es aprender fórmulas, sino aprender a usarlas con criterio.

![Mapa de las veintitrés clases del bloque en dos fases](../../assets/diagrams/B11/01-mapa-de-clases.svg)

Hay un detalle de numeración que puede confundir. Los números de las clases del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que los de la profundización avanzan de uno en uno (C21 a C33). Es una herencia de la numeración antigua del programa y no indica dificultad. Lo que manda es la secuencia de estudio, que es la que sigue el mapa y la tabla de clases.

La segunda figura resume el corazón conceptual del bloque: las cuatro maneras de elegir k objetos entre n según dos preguntas. La primera pregunta es si el orden importa, es decir, si «A y luego B» cuenta como algo distinto de «B y luego A». La segunda es si se permite repetir un objeto. Las cuatro combinaciones de respuestas dan cuatro fórmulas. El cuadro muestra un ejemplo pequeño, con cuatro objetos y dos elecciones, donde los resultados son dieciséis, doce, diez y seis.

![Cuadro de las cuatro formas de elegir k objetos entre n](../../assets/diagrams/B11/02-cuatro-formas-de-elegir.svg)

Para leer el cuadro, empieza por la casilla de arriba a la derecha: elegir sin repetir y con orden. Con cuatro objetos hay cuatro opciones para el primer puesto y tres para el segundo, de modo que salen doce. Si el orden deja de importar, cada pareja se cuenta dos veces, una por cada orden, y el resultado baja de doce a seis. Esa es la casilla de abajo a la derecha, la de las combinaciones. Si, en cambio, se permite repetir y el orden importa, hay cuatro opciones en cada puesto y salen dieciséis, arriba a la izquierda. La casilla restante, la de los multiconjuntos, es la más sutil, y por eso se le dedican clases propias.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B11-C01 — Regla aditiva](B11-C01.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C03 — Regla multiplicativa](B11-C03.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C05 — Factorial](B11-C05.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C07 — Permutaciones](B11-C07.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C09 — Variaciones](B11-C09.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C11 — Combinaciones](B11-C11.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C13 — Repeticiones](B11-C13.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C15 — Multiconjuntos](B11-C15.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C17 — Coeficientes binomiales](B11-C17.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C19 — Triángulo de Pascal](B11-C19.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C21 — Principio de biyección](B11-C21.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C22 — Orden con y sin reemplazo](B11-C22.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C23 — Selección sin orden](B11-C23.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C24 — Conteo de arreglos con elementos repetidos](B11-C24.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C25 — Coeficientes multinomiales](B11-C25.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C26 — Identidades de Pascal y Vandermonde](B11-C26.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C27 — Estrellas y barras](B11-C27.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C28 — Conteo por complemento](B11-C28.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C29 — Doble conteo](B11-C29.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C30 — Enumeración lexicográfica](B11-C30.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C31 — Muestreo uniforme de combinaciones](B11-C31.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C32 — Verificación de conteos pequeños](B11-C32.md) | 📝 ficha (por desarrollar) | B01, B06 |
| [B11-C33 — Crecimiento de C(n,k) con k fijo y variable](B11-C33.md) | 📝 ficha (por desarrollar) | B01, B06 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Las veintitrés clases de este bloque son fichas por desarrollar: el temario está revisado, pero su redacción completa está pendiente. Lo que sigue describe lo que se estudiará, no clases ya escritas.

### B11-C01 — Regla aditiva

La pregunta de esta clase es cómo se cuenta cuando hay varias alternativas excluyentes. Si puedes ir al trabajo en bus o en bicicleta, y nunca de las dos formas a la vez, el número total de maneras es la suma de las maneras de cada alternativa. La idea central es que sumar solo es correcto cuando los casos no se solapan. En lenguaje de conjuntos, el tamaño de una unión de conjuntos disjuntos es la suma de sus tamaños.

Un ejemplo breve: una biblioteca tiene 12 novelas y 8 libros de ciencia. Si eliges un solo libro, hay 20 opciones. Pero si algunos libros contaran como novela y como ciencia a la vez, esa suma contaría dos veces los repetidos. Lo que suele costar es justamente ese filo: comprobar que las alternativas de verdad son excluyentes. La clase enseña a dividir un problema en casos que no se pisan. Conecta con la clase de conteo por complemento, que es la regla aditiva escrita al revés, y con la regla multiplicativa, que gobierna las decisiones sucesivas.

### B11-C03 — Regla multiplicativa

Aquí se responde a cómo se cuenta cuando hay decisiones una detrás de otra. Si para vestirte eliges una camisa entre 3 y un pantalón entre 4, el total de conjuntos distintos es 3 por 4, es decir, 12. La idea central es el árbol de decisiones: cada rama del primer paso se abre en tantas ramas como opciones tenga el segundo, y el total son las hojas del árbol. En lenguaje de conjuntos, es el tamaño de un producto cartesiano.

Un ejemplo breve: una clave con dos letras, la primera entre 26 y la segunda entre 26, admite 26 por 26, es decir, 676 claves. Lo que más cuesta es advertir cuándo el número de opciones del segundo paso depende del primero. Si la segunda letra debe ser distinta de la primera, ya no son 26, sino 25. La regla sigue valiendo, pero hay que contar las opciones que quedan en cada paso. La clase conecta con casi todo el resto del bloque: el factorial, las permutaciones y las variaciones son aplicaciones directas de este principio.

### B11-C05 — Factorial

La pregunta es de cuántas maneras se pueden ordenar n objetos distintos en fila. Para el primer puesto hay n candidatos, para el segundo quedan n menos uno, y así hasta el último puesto, donde queda uno solo. El producto de todos esos números es el factorial de n, que se escribe `n!`. Por convenio, el factorial de cero vale uno, porque hay exactamente una manera de ordenar nada: la fila vacía.

Un ejemplo breve: tres libros se pueden alinear en una estantería de 3 por 2 por 1, es decir, 6 maneras. Con diez libros son 3.628.800 maneras. La idea que más cuesta es la rapidez del crecimiento. Cada libro nuevo multiplica el total, y no lo suma, así que los números se disparan: con veinte libros ya son más de dos trillones, y con cincuenta y dos cartas de una baraja la cifra tiene sesenta y ocho dígitos. La clase conecta con las permutaciones, que son el uso inmediato del factorial, y con la clase de crecimiento, donde se compara la velocidad de distintas funciones.

### B11-C07 — Permutaciones

Aquí se estudia qué es ordenar todos los elementos de un grupo y cómo cambia el resultado cuando algunos elementos se parecen. Una permutación es una ordenación de todos los objetos del conjunto. Si los objetos son distintos, hay `n!` permutaciones. La clase también introduce las permutaciones circulares, donde girar la fila entera no genera un orden nuevo, y las que imponen condiciones, como que dos personas estén juntas o separadas.

Un ejemplo breve: cuatro amigos se sientan en una fila, pero dos de ellos exigen estar uno al lado del otro. Se pegan en un bloque, se ordenan los tres elementos resultantes de 3 por 2 por 1 maneras y se multiplica por 2 por el orden interno del bloque: 12 en total. Lo que suele costar es decidir si las posiciones cuentan como distintas. En una mesa redonda sin cabecera, los giros se consideran el mismo arreglo. La clase conecta con el factorial, del que depende, y con los arreglos con elementos repetidos, donde el recuento baja porque ciertos objetos son indistinguibles.

### B11-C09 — Variaciones

La pregunta ahora es de cuántas maneras se pueden elegir k objetos de entre n, cuando el orden importa y no se repite ninguno. Es la situación de un podio: oro, plata y bronce entre diez corredores. Para el primero hay 10 candidatos, para el segundo 9 y para el tercero 8, y el total es 10 por 9 por 8, es decir, 720. La fórmula general es `n!/(n−k)!`, que equivale a multiplicar k factores decrecientes empezando por n.

Un ejemplo breve: con 26 letras y claves de cuatro letras todas distintas, hay 26 por 25 por 24 por 23, o sea 358.800 claves. Lo que más cuesta es reconocer que «variaciones» y «permutaciones» son la misma idea con distinto alcance: la permutación ordena todos, la variación ordena solo una parte. En algunos textos se llaman «permutaciones de n tomados de k en k», y conviene saberlo para leer otras fuentes. La clase conecta con las combinaciones, que se obtienen de las variaciones al olvidar el orden, y con el muestreo sin reemplazo.

### B11-C11 — Combinaciones

Aquí se responde a cuántos grupos de k elementos se pueden formar entre n cuando el orden no importa y no hay repetición. Un comité de tres personas elegido entre diez es un caso típico: da lo mismo en qué orden se nombren. La idea central es dividir. Las variaciones cuentan cada grupo tantas veces como órdenes tiene, que son `k!`, así que el número de combinaciones es `n!/(k!(n−k)!)`, que se escribe `C(n,k)`.

Un ejemplo breve: las parejas posibles entre cuatro personas son 4 por 3 entre 2, es decir, 6. Entre diez personas, los comités de tres son 120. Lo que cuesta es la pregunta de arranque, la de saber cuándo el orden es irrelevante. Si los tres elegidos tienen cargos distintos, el orden sí importa y se vuelve a las variaciones. La clase conecta con los coeficientes binomiales, que son estos mismos números con otro nombre, y con la selección sin orden, que la amplía con más ejemplos y confusiones típicas.

### B11-C13 — Repeticiones

La pregunta es qué pasa cuando se puede elegir el mismo objeto más de una vez y el orden sigue importando. Es el caso de las claves de cuatro letras en las que cada letra puede repetirse. En cada puesto hay las mismas opciones, así que el total es `n^k`: con 26 letras y 4 puestos son 26 elevado a 4, que da 456.976 claves. Es la regla multiplicativa en su forma más limpia, porque las opciones no dependen de lo ya elegido.

Un ejemplo breve: lanzar una moneda 10 veces y anotar la secuencia de caras y cruces da 2 elevado a 10, es decir, 1.024 secuencias. Lo que suele costar es distinguir esta situación de la de las variaciones sin repetición, porque ambas parecen elegir «k de n con orden». La diferencia está en si el objeto elegido vuelve a estar disponible. La clase conecta con el orden con y sin reemplazo y con los multiconjuntos, donde se mantiene la repetición pero se olvida el orden.

### B11-C15 — Multiconjuntos

Aquí se estudia cómo contar selecciones con repetición donde el orden no importa. Un multiconjunto es una colección en la que un elemento puede aparecer varias veces, y solo cuenta cuántas veces aparece cada uno. Si compras 4 helados entre 3 sabores, lo que importa es cuántos de cada sabor te llevas, no el orden en que los pides.

Un ejemplo breve: con 3 sabores y 4 helados hay `C(3+4−1,4)`, que es `C(6,4)`, es decir, 15 selecciones posibles. Se puede comprobar listándolas con `itertools.combinations_with_replacement`. Lo que más cuesta es entender por qué la fórmula tiene ese «más k menos uno»: no es magia, es el truco de estrellas y barras que se verá más adelante. La clase conecta con ese truco, con las repeticiones, de las que se obtiene al olvidar el orden, y con las combinaciones, de las que se diferencia en que aquí un elemento puede elegirse varias veces.

### B11-C17 — Coeficientes binomiales

La pregunta es qué relación hay entre los números de combinaciones y el desarrollo de una potencia de un binomio. Al desarrollar `(a+b)^n`, el coeficiente que acompaña a `a^(n−k) b^k` es exactamente `C(n,k)`. La razón es de conteo: de los n factores `(a+b)`, hay que elegir en cuáles k se toma `b`, y hay `C(n,k)` maneras de hacerlo. Por eso a `C(n,k)` se le llama coeficiente binomial.

Un ejemplo breve: `(a+b)^3` es `a^3 + 3a^2b + 3ab^2 + b^3`, y los coeficientes 1, 3, 3, 1 son `C(3,0)`, `C(3,1)`, `C(3,2)` y `C(3,3)`. Lo que cuesta es ver la relación entre un cálculo algebraico y un conteo. La clase también muestra propiedades útiles, como la simetría `C(n,k) = C(n,n−k)`, y que la suma de los coeficientes de una fila es `2^n`. Conecta con el triángulo de Pascal, que los dispone en una tabla, y con el álgebra de B02.

### B11-C19 — Triángulo de Pascal

Aquí se responde a cómo calcular los coeficientes binomiales sin fórmulas ni factoriales. El triángulo de Pascal es una tabla triangular: cada fila empieza y termina con uno, y cada número interior es la suma de los dos que tiene encima. La fila n contiene los coeficientes `C(n,0)`, `C(n,1)` y así hasta `C(n,n)`. La regla de formación equivale a la identidad `C(n,k) = C(n−1,k−1) + C(n−1,k)`.

Un ejemplo breve: la fila 4 es 1, 4, 6, 4, 1, y la fila 5 sale sumando: 1, 5, 10, 10, 5, 1. Lo que suele costar es la numeración, porque la primera fila es la número cero. La clase muestra patrones que se pueden descubrir con un lápiz: la simetría, que cada fila suma una potencia de dos y que la diagonal siguiente a los bordes contiene los números naturales. Conecta con los coeficientes binomiales, que es lo que contiene, y con las identidades de Pascal y Vandermonde, que explican por qué funciona.

### B11-C21 — Principio de biyección

La pregunta de esta clase es cómo contar algo difícil comparándolo con algo fácil. Una biyección es una correspondencia uno a uno entre dos conjuntos: a cada elemento del primero le toca exactamente uno del segundo, y viceversa. Si existe, los dos conjuntos tienen el mismo tamaño, aunque sus elementos sean de naturaleza muy distinta.

Un ejemplo breve: los subconjuntos de un conjunto de 3 elementos se corresponden con las cadenas de tres bits, donde un 1 significa «el elemento está» y un 0 «no está». Hay 2 elevado a 3, es decir, 8 cadenas, y por tanto 8 subconjuntos. Lo que cuesta es diseñar la correspondencia y demostrar que no pierde ni duplica casos. La clase conecta con el doble conteo, otra técnica de demostración, y con las estrellas y barras, que es una biyección entre repartos y cadenas de símbolos.

### B11-C22 — Orden con y sin reemplazo

Aquí se pregunta qué ocurre al muestrear una población según si el elemento extraído vuelve o no a ella. Con reemplazo, cada extracción es una nueva decisión con las mismas opciones, y el número de secuencias de k extracciones entre n elementos es `n^k`. Sin reemplazo, cada extracción reduce las opciones, y el número de secuencias es `n!/(n−k)!`.

Un ejemplo breve: sacar 3 bolas de una urna de 10 bolas numeradas y anotar el orden da 1.000 secuencias si la bola se devuelve y 720 si no se devuelve. Lo que suele costar es que el enunciado no siempre lo dice con claridad, y hay que leerlo con atención. La clase conecta con las repeticiones y las variaciones, a las que da un marco común, y anticipa las distribuciones binomial e hipergeométrica de bloques posteriores, que se distinguen justamente por esta pregunta.

### B11-C23 — Selección sin orden

La pregunta es qué cambia cuando el resultado de una selección es un grupo y no una secuencia. Aquí se vuelve a las combinaciones y se practica con más variedad: comités con restricciones, manos de cartas, equipos con roles repartidos, selecciones de varias categorías a la vez. El método habitual es dividir la selección en partes independientes y multiplicar.

Un ejemplo breve: un comité de 5 personas con exactamente 2 mujeres y 3 hombres, elegidas entre 4 mujeres y 6 hombres, se cuenta como `C(4,2)` por `C(6,3)`, es decir, 6 por 20, o sea 120. Lo que suele costar es combinar bien las dos reglas, la multiplicativa entre grupos y la de combinaciones dentro de cada grupo. Conecta con el conteo por complemento, útil cuando la condición es «al menos uno», y con las identidades de Pascal y Vandermonde, que cuentan lo mismo de otra forma.

### B11-C24 — Conteo de arreglos con elementos repetidos

Aquí se responde a cuántas palabras distintas se pueden formar reordenando las letras de una palabra que tiene letras repetidas. Si todas las letras fueran distintas, serían `n!`. Pero intercambiar dos letras iguales no produce una palabra nueva, de modo que hay que dividir por los factoriales de las repeticiones.

Un ejemplo breve: las letras de «AABBC» pueden ordenarse de 5! entre 2! por 2!, que es 30 maneras. Se puede comprobar generando las permutaciones con `itertools` y eliminando duplicados. Lo que cuesta es entender por qué se divide: cada ordenación aparece tantas veces como formas hay de permutar las letras iguales entre sí. La clase conecta con las permutaciones, de las que es una extensión natural, y con los coeficientes multinomiales, que son su forma general.

### B11-C25 — Coeficientes multinomiales

La pregunta es cómo repartir n objetos distintos en grupos de tamaños fijos, y cómo se generaliza el binomio a más de dos términos. El coeficiente multinomial es `n!` dividido entre el producto de los factoriales de los tamaños de los grupos. Cuando hay dos grupos, es el coeficiente binomial de siempre.

Un ejemplo breve: repartir 10 personas en un grupo de 5, otro de 3 y otro de 2 admite 10! entre 5! por 3! por 2!, es decir, 2.520 maneras. Lo que suele costar es distinguir si los grupos tienen nombre o son intercambiables. Si dos grupos son del mismo tamaño y no se distinguen, hay que dividir otra vez. La clase conecta con los arreglos con elementos repetidos, que son el mismo cálculo con otro enunciado, y con el desarrollo de `(a+b+c)^n`.

### B11-C26 — Identidades de Pascal y Vandermonde

Aquí se estudia por qué ciertas igualdades entre coeficientes binomiales son ciertas, y no solo cómo comprobarlas. La identidad de Pascal dice que `C(n,k)` es `C(n−1,k−1) + C(n−1,k)`. Se explica con un argumento de conteo: al formar un grupo de k entre n, o contiene a un elemento fijado, o no lo contiene, y esos dos casos no se solapan. La identidad de Vandermonde dice que la suma de `C(m,j)` por `C(n,k−j)` sobre todos los valores de j es `C(m+n,k)`.

Un ejemplo breve: formar un grupo de 3 entre 5 hombres y 4 mujeres da 84 grupos, y también se obtiene sumando según cuántos hombres contenga el grupo. Lo que cuesta es pasar de una prueba algebraica a una prueba por conteo, que es más corta y más reveladora. La clase conecta con el triángulo de Pascal, del que explica la regla, y con el doble conteo, que es la técnica detrás de estas demostraciones.

### B11-C27 — Estrellas y barras

La pregunta es cuántas maneras hay de repartir n objetos idénticos entre k cajas. Se dibujan los objetos como estrellas y las separaciones entre cajas como barras. Un reparto es una fila de n estrellas y k menos uno barras, y basta elegir en cuáles de las `n+k−1` posiciones van las barras. El resultado es `C(n+k−1,k−1)`.

Un ejemplo breve: repartir 10 monedas iguales entre 4 cajas admite `C(13,3)`, es decir, 286 maneras. Si cada caja debe tener al menos una moneda, se reparten primero cuatro monedas, una a cada caja, y se distribuyen las seis restantes: `C(9,3)`, es decir, 84. Lo que suele costar es adaptar el método cuando hay mínimos o máximos en cada caja. La clase conecta con los multiconjuntos, que cuentan lo mismo con otro disfraz, y con el principio de biyección, que justifica el dibujo.

### B11-C28 — Conteo por complemento

Aquí se responde a cómo contar «al menos uno» sin enumerar todos los casos. La idea es contar lo contrario y restarlo del total: el número de casos favorables es el total menos los casos desfavorables. Funciona cuando la condición opuesta es más sencilla de contar que la condición original.

Un ejemplo breve: en un comité de 5 personas elegido entre 4 mujeres y 6 hombres, ¿cuántos tienen al menos una mujer? El total es `C(10,5)`, que vale 252, y los comités sin ninguna mujer son `C(6,5)`, que vale 6. La respuesta es 246, sin tener que sumar los casos con 1, 2, 3 o 4 mujeres. Lo que cuesta es definir bien el complemento: lo contrario de «al menos una» es «ninguna», y no «exactamente una». La clase conecta con la regla aditiva, de la que es una consecuencia directa, y con las probabilidades de bloques posteriores, donde la misma idea se llama probabilidad del suceso contrario.

### B11-C29 — Doble conteo

La pregunta es cómo obtener una igualdad contando la misma colección de dos maneras distintas. Si dos procedimientos correctos cuentan lo mismo, sus resultados deben coincidir. Esa coincidencia se convierte en una identidad, y muchas veces en una demostración sin álgebra.

Un ejemplo breve: en una reunión de 6 personas, cada una saluda a las otras 5. Sumando los saludos desde el punto de vista de cada persona salen 30, pero cada apretón de manos se ha contado dos veces, uno por cada persona, así que hay 15 apretones, que es `C(6,2)`. Lo que cuesta es elegir qué cosa se cuenta y desde qué dos puntos de vista. La clase conecta con el principio de biyección, con las identidades de Pascal y Vandermonde y con la verificación de conteos pequeños, donde se contrasta un conteo con el otro.

### B11-C30 — Enumeración lexicográfica

Aquí se estudia cómo listar todas las combinaciones de manera ordenada, sin saltarse ninguna y sin repetirla. El orden lexicográfico es el del diccionario: se compara la primera posición, y si coinciden, la siguiente. Con él, cada combinación ocupa un lugar único en la lista, y se puede pasar de una a la siguiente con un procedimiento mecánico.

Un ejemplo breve: las combinaciones de 3 elementos entre 1 y 6 son 20, y la lista empieza por 123, 124, 125, 126 y 134. La combinación 2, 4, 5 ocupa el lugar 14. Lo que suele costar es el paso de «siguiente combinación», que consiste en avanzar la última posición que aún puede crecer y reiniciar las siguientes. La clase conecta con el muestreo uniforme, que necesita numerar las combinaciones, y con la verificación de conteos, que depende de listar los casos.

### B11-C31 — Muestreo uniforme de combinaciones

La pregunta es cómo elegir un grupo al azar de modo que todos los grupos posibles tengan la misma probabilidad. Una idea ingenua es sortear un elemento tras otro, pero esa idea solo es correcta si se hace sin reemplazo y con cuidado. Otra es numerar las combinaciones, sortear un número y recuperar la combinación asociada.

Un ejemplo breve: para elegir 3 estudiantes entre 6, hay 20 grupos posibles, y cada uno debe salir con probabilidad un veinteavo. Lo que cuesta es convencerse de que un procedimiento es de verdad uniforme, y no solo «parece razonable». La clase enseña a comprobarlo contando frecuencias en una simulación pequeña. Conecta con la enumeración lexicográfica, que da la numeración, y con el muestreo sin reemplazo de la clase de orden con y sin reemplazo. Se trabaja siempre con datos sintéticos y generadores pseudoaleatorios.

### B11-C32 — Verificación de conteos pequeños

Aquí se responde a cómo comprobar que un conteo es correcto antes de confiar en él. La técnica es sencilla: tomar una versión pequeña del problema, enumerar todos los casos con un programa o a mano y comparar con la fórmula. Si coinciden en varios tamaños, la confianza crece. Si no, algo está mal en el planteamiento.

Un ejemplo breve: para contar cadenas de 8 bits sin dos unos seguidos se podría proponer una fórmula, pero generar las 256 cadenas y filtrarlas da la respuesta exacta, que es 55. Lo que suele costar es resistir la tentación de fiarse de una fórmula que «suena bien». La clase conecta con todas las anteriores, porque cada conteo del bloque se puede verificar así, y con el doble conteo, que ofrece un segundo método independiente.

### B11-C33 — Crecimiento de C(n,k) con k fijo y variable

La pregunta final del bloque es qué tan deprisa crecen los coeficientes binomiales. Con k fijo, `C(n,k)` crece como un polinomio en n: para k igual a 2 es `n(n−1)/2`, que se multiplica por algo más de cuatro cada vez que n se duplica. Con n fijo y k variable, los valores suben hasta el centro y bajan de nuevo, con el máximo en torno a `k = n/2`.

Un ejemplo breve: `C(n,2)` vale 45, 190, 780 y 3.160 para n igual a 10, 20, 40 y 80, mientras que `C(20,10)` es 184.756 y `C(100,50)` tiene 30 dígitos. Lo que cuesta es intuir que el máximo de una fila crece casi como una exponencial. La clase conecta con el factorial, con el triángulo de Pascal, donde se ve el abultamiento central, y con la verificación de conteos, porque dice cuándo ya no es posible enumerar y hay que confiar en la fórmula.

## Conceptos clave paso a paso

Esta sección recorre las ideas del bloque en el orden en que conviene aprenderlas. No sustituye a las clases: es el hilo que las une. Léela con lápiz y papel y, cuando un ejemplo te parezca demasiado fácil, cámbialo por otro con números distintos.

### Contar es decidir

Toda la combinatoria elemental parte de una forma de pensar: describir lo que quieres contar como el resultado de un proceso. «Elegir una clave de cuatro letras» es un proceso de cuatro decisiones. «Formar un comité» es un proceso en el que se decide quién entra. Una vez descrito el proceso, el conteo es mecánico. Lo difícil no es la aritmética, sino escribir bien el proceso.

Un buen proceso cumple dos condiciones. La primera es que cada resultado se pueda obtener. La segunda es que cada resultado se obtenga exactamente de una manera. Si falla la primera, contarás de menos. Si falla la segunda, contarás de más. Casi todos los errores de este bloque son una de esas dos fallas, y revisarlas es el mejor control de calidad que tienes.

### Las dos reglas madre

La regla aditiva trata de alternativas. Si una tarea puede hacerse de `a` formas o de `b` formas, y ninguna forma está en las dos listas, hay `a + b` formas en total. La regla multiplicativa trata de pasos. Si una tarea consta de dos pasos, con `a` formas de hacer el primero y, para cada una, `b` formas de hacer el segundo, hay `a × b` formas en total. Aquí `×` es el signo de multiplicar, y la condición esencial es que el número `b` no cambie según cómo se hizo el primer paso.

Una manera de recordar cuál usar es la palabra clave. Cuando el enunciado dice «o» entre cosas excluyentes, piensa en sumar. Cuando dice «y luego», piensa en multiplicar. No es una regla infalible, pero ayuda a arrancar.

### El factorial como producto de opciones que se agotan

Imagina cinco sillas y cinco personas. Para la primera silla hay cinco candidatos. Para la segunda ya solo hay cuatro, porque una persona se sentó. Para la tercera, tres, y así hasta que queda una sola persona para la última silla. El número total de ordenaciones es `5 × 4 × 3 × 2 × 1`, que vale 120. Ese producto se llama factorial de 5 y se escribe `5!`. La definición general es `n! = n × (n−1) × … × 2 × 1`.

El factorial de cero vale uno por convenio. Parece raro, pero tiene sentido: hay exactamente una manera de ordenar un grupo vacío, que es no hacer nada. Además, esa convención hace que las fórmulas posteriores funcionen sin casos especiales. Una propiedad práctica es que `n! = n × (n−1)!`, y por eso el factorial se puede calcular por pasos.

### Variaciones: ordenar solo una parte

¿Y si solo hay que llenar tres sillas con cinco personas? Se multiplican solo tres factores: `5 × 4 × 3`, que vale 60. En general, elegir y ordenar k objetos entre n distintos da `n × (n−1) × … × (n−k+1)`, k factores. Esa cantidad se escribe como `n!/(n−k)!`, porque al dividir entre `(n−k)!` desaparecen los factores que sobran. Las variaciones son entonces una fracción de factoriales con un significado claro: «ordenar todos y quedarse con los k primeros».

### Combinaciones: olvidar el orden

Si el orden no importa, cada grupo de k elementos aparece repetido tantas veces como maneras hay de ordenarlo, y esas maneras son `k!`. Por eso se divide: `C(n,k) = n!/(k!(n−k)!)`. Es una división exacta, porque cada grupo aparece exactamente `k!` veces en la lista de variaciones, ni una más ni una menos. Ese argumento es más importante que la fórmula, porque sirve en muchos otros contextos: siempre que cada objeto se cuente `m` veces de forma pareja, se divide entre `m`.

Una propiedad que conviene ver pronto es la simetría `C(n,k) = C(n,n−k)`. Elegir los k que entran es lo mismo que elegir los `n−k` que se quedan fuera. Otra es `C(n,0) = 1` y `C(n,n) = 1`: hay una sola manera de no elegir nada y una sola de elegirlo todo.

### Los cuatro casos de elegir k entre n

Con dos preguntas, orden y repetición, se obtienen cuatro casos. Con orden y con repetición: `n^k`. Con orden y sin repetición: `n!/(n−k)!`. Sin orden y sin repetición: `C(n,k)`. Sin orden y con repetición: `C(n+k−1,k)`. La segunda figura del bloque los pone en un solo cuadro con un ejemplo de cuatro objetos y dos elecciones. Conviene aprender el cuadro y, sobre todo, aprender a deducir cada casilla, no a memorizarla.

El caso menos intuitivo es el último. Para entenderlo, piensa en k bolas idénticas que se reparten en n cajas, una caja por cada objeto posible. Lo que importa es cuántas bolas hay en cada caja. Esa imagen conduce al método de estrellas y barras, que se explica enseguida.

### Estrellas y barras

Para repartir `k` objetos idénticos entre `n` cajas, dibuja los objetos como estrellas y las separaciones entre cajas como barras. Se necesitan `n−1` barras para separar `n` cajas. Un reparto es una fila de `k + n − 1` símbolos, y queda determinado al decidir cuáles son barras. Por eso el número de repartos es `C(n+k−1, n−1)`, que es igual a `C(n+k−1, k)` por simetría.

El método admite variantes. Si cada caja debe recibir al menos un objeto, se reparte uno a cada caja de entrada y se reparte el resto libremente. Si hay un máximo por caja, se complica y suele resolverse por complemento. Lo importante es que la imagen convierte un problema de reparto en un problema de elegir posiciones, que ya sabemos resolver.

### Coeficientes binomiales y triángulo de Pascal

Los números `C(n,k)` aparecen en el desarrollo de `(a+b)^n`. La razón es un conteo: al multiplicar `n` factores iguales a `a+b`, de cada factor se toma `a` o se toma `b`. Los términos con `k` letras `b` aparecen tantas veces como maneras hay de elegir en cuáles k factores se toma `b`, es decir, `C(n,k)` veces. Por eso estos números se llaman coeficientes binomiales.

El triángulo de Pascal los ordena en filas. Cada número es la suma de los dos que tiene encima porque `C(n,k) = C(n−1,k−1) + C(n−1,k)`. La explicación por conteo es de las más bonitas del bloque. Fija un objeto especial. Los grupos de k que lo contienen se forman eligiendo los otros `k−1` entre los `n−1` restantes. Los grupos que no lo contienen se forman eligiendo los k entre los `n−1` restantes. Ambos casos cubren todo y no se solapan, así que se suman.

### Arreglos con elementos repetidos y multinomiales

Cuando algunos objetos son indistinguibles, hay menos ordenaciones. Para contar las palabras que se obtienen al reordenar las letras de «AABBC», se cuentan primero las `5!` ordenaciones como si todas las letras fueran distintas. Luego se corrige: cada palabra real se ha contado `2!` veces por las dos A y `2!` veces por las dos B, así que se divide entre `2! × 2!`. El resultado es 30.

La generalización es el coeficiente multinomial: `n!/(k₁! k₂! … kₘ!)`, donde los `k` suman `n`. Cuenta de cuántas maneras se pueden repartir n objetos distintos en grupos de tamaños `k₁`, `k₂`, y así sucesivamente, o cuántas palabras distintas hay con `k₁` letras de un tipo, `k₂` de otro, y así. El subíndice solo sirve para numerar los tamaños. Cuando hay dos grupos, el multinomial coincide con el binomial.

### Complemento, biyección y doble conteo

Tres técnicas generales atraviesan el bloque. El conteo por complemento resta del total lo que no interesa, y es ideal para «al menos uno». El principio de biyección sustituye un conjunto difícil de contar por otro del mismo tamaño pero más fácil, mediante una correspondencia uno a uno. El doble conteo cuenta un mismo conjunto de dos maneras y obtiene una igualdad al comparar los resultados.

Las tres son más una actitud que un algoritmo. Piden preguntarse: ¿hay una forma más cómoda de mirar este problema? Quien se acostumbra a hacerse esa pregunta resuelve problemas nuevos con mucha más facilidad que quien solo busca la fórmula.

### Enumerar, muestrear y verificar

Cuando el conteo es pequeño, se pueden listar todos los casos. El orden lexicográfico asegura que la lista sea completa y sin repeticiones. Un número de orden permite, además, sortear un caso uniformemente: se elige un número al azar entre 1 y el total, y se recupera la combinación que ocupa ese lugar. Con datos sintéticos y un generador pseudoaleatorio se puede comprobar que cada caso sale con frecuencia parecida.

La verificación con casos pequeños cierra el círculo. Antes de aplicar una fórmula a un problema grande, se prueba con una versión pequeña, se enumeran los casos y se compara. Si la fórmula acierta con tamaños 3, 4 y 5, ya merece cierta confianza. Si falla en uno, hay que revisar el planteamiento. Ese hábito vale más que cualquier truco.

### Cómo crece `C(n,k)`

Con k fijo, `C(n,k)` crece como un polinomio de grado k en n. Para `k = 2`, es `n(n−1)/2`: cuadrático. Para `k = 3`, cúbico. Con n fijo y k variable, los valores suben hasta la mitad de la fila y bajan simétricamente. El máximo de la fila n está en `k = n/2` cuando n es par, y el máximo es mucho mayor que el resto de la fila. Cuando ambos crecen a la vez, el crecimiento es casi exponencial. Esto explica por qué enumerar todos los subconjuntos de un conjunto grande es inviable aunque cada paso sea trivial.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: claves con y sin repetición

Una clave consta de cuatro letras elegidas entre las 26 del alfabeto, que aquí tomamos sin tildes ni eñe para simplificar. ¿Cuántas claves hay si pueden repetirse letras? ¿Y si todas deben ser distintas?

Con repetición, cada una de las cuatro posiciones admite 26 letras, así que hay `26 × 26 × 26 × 26 = 26^4`, es decir, 456.976 claves. Sin repetición, la primera letra admite 26, la segunda 25, la tercera 24 y la cuarta 23, lo que da `26 × 25 × 24 × 23 = 358.800`. La diferencia, 98.176, son las claves que repiten alguna letra. Estimación previa: 26 por 26 es unos 700, y 700 por 700 es unos 490.000, cerca de lo obtenido, así que el orden de magnitud es plausible.

```python
from math import perm
print(26**4, 26*25*24*23, perm(26, 4), 26**4 - perm(26, 4))
```

La función `perm(26, 4)` calcula directamente las variaciones y coincide con el producto escrito a mano. Fíjate en que esta cuenta es una instancia de conteo por complemento: las claves con alguna repetición son todas menos las que no repiten.

### Ejemplo 2: un comité con al menos una mujer

Se forma un comité de 5 personas entre 10 candidatos: 4 mujeres y 6 hombres. ¿Cuántos comités tienen al menos una mujer?

Contar directamente exige sumar los casos con 1, 2, 3 y 4 mujeres. Es más corto el complemento. El total de comités es `C(10,5) = 252`. Los comités sin ninguna mujer se forman solo con hombres: `C(6,5) = 6`. Por tanto, los que tienen al menos una mujer son `252 − 6 = 246`. Hay que fijarse en que el complemento de «al menos una» es «ninguna», no «exactamente una».

```python
from math import comb
print(comb(10, 5), comb(6, 5), comb(10, 5) - comb(6, 5))
```

Comprobación de plausibilidad: casi todos los comités tienen mujeres, porque con 4 de 10 candidatas es difícil que ninguna salga. Que 246 sea casi 252 concuerda con esa intuición. Un ejercicio útil es repetir el cálculo sumando los cuatro casos directos y verificar que da lo mismo.

### Ejemplo 3: repartir monedas con estrellas y barras

Se reparten 10 monedas idénticas entre 4 cajas. ¿Cuántos repartos hay? ¿Y si cada caja debe tener al menos una moneda?

Se dibuja una fila de 10 estrellas y 3 barras, 13 símbolos en total. Un reparto queda fijado al elegir cuáles 3 de las 13 posiciones son barras, así que hay `C(13,3) = 286` repartos. Si cada caja debe tener al menos una moneda, se coloca una moneda en cada caja y quedan 6 monedas por repartir libremente entre 4 cajas. Eso da una fila de 6 estrellas y 3 barras, 9 símbolos, y `C(9,3) = 84` repartos.

```python
from math import comb
print(comb(13, 3), comb(9, 3))
```

La segunda cifra es menor que la primera, como debe ser: pedir más condiciones nunca aumenta la cantidad de casos. Es un buen control de coherencia para cualquier conteo con restricciones.

### Ejemplo 4: palabras con letras repetidas

¿Cuántas palabras, con sentido o sin él, se obtienen reordenando las letras de «ABRACADABRA»? Esa palabra tiene 11 letras: 5 aes, 2 bes, 2 erres, una ce y una de.

Si todas las letras fueran distintas habría `11!` ordenaciones. Como las aes son indistinguibles, cada palabra se ha contado `5!` veces; lo mismo con las bes y las erres, `2!` veces cada una. Las letras que aparecen una sola vez no necesitan corrección, porque `1! = 1`. El resultado es `11! / (5! × 2! × 2!) = 83.160`.

```python
from math import factorial as f
print(f(11) // (f(5) * f(2) * f(2)))
```

Una comprobación a pequeña escala usa una palabra más corta, «AABBC», donde la fórmula da 30 y la enumeración con `itertools.permutations` y un conjunto para quitar duplicados da también 30. Si la fórmula coincide en el caso pequeño, se gana confianza en el grande, donde listar las palabras sería impráctico.

### Ejemplo 5: Vandermonde con un grupo mixto

Hay 5 hombres y 4 mujeres. ¿Cuántos grupos de 3 personas se pueden formar? Se puede responder de dos maneras.

La primera ignora el sexo: son 9 personas y se eligen 3, es decir, `C(9,3) = 84`. La segunda clasifica por número de hombres j, de 0 a 3, y suma `C(5,j) × C(4,3−j)`: con 0 hombres, 1 por 4, que es 4; con 1 hombre, 5 por 6, que es 30; con 2 hombres, 10 por 4, que es 40; con 3 hombres, 10 por 1, que es 10. La suma es `4 + 30 + 40 + 10 = 84`. Ambas respuestas coinciden, y esa coincidencia es la identidad de Vandermonde en miniatura.

```python
from math import comb
print(comb(9, 3), sum(comb(5, j) * comb(4, 3 - j) for j in range(4)))
```

Este ejemplo es también un doble conteo: se cuenta el mismo conjunto de grupos desde dos puntos de vista, y la igualdad entre ambos resultados es la demostración.

### Ejemplo 6: cadenas de bits y verificación por enumeración

¿Cuántas cadenas de 8 bits no tienen dos unos seguidos? Se puede razonar por casos: sea `a(n)` el número de cadenas de longitud n sin dos unos seguidos. Si la cadena termina en 0, antes puede ir cualquiera de longitud `n−1`. Si termina en 1, el bit anterior debe ser 0, y antes de él va cualquiera de longitud `n−2`. Así `a(n) = a(n−1) + a(n−2)`. Con `a(1) = 2` y `a(2) = 3`, se obtiene 2, 3, 5, 8, 13, 21, 34, 55, y `a(8) = 55`.

Para verificarlo se generan las 256 cadenas y se descartan las que contienen dos unos consecutivos.

```python
from itertools import product
print(sum(1 for t in product('01', repeat=8) if '11' not in ''.join(t)))
```

El programa devuelve 55, igual que el razonamiento. Este ejemplo ilustra la verificación de conteos pequeños: el razonamiento da una fórmula general y la enumeración la confirma en un caso concreto. Si el razonamiento hubiera dado otra cifra, la enumeración habría delatado el error.

### Ejemplo 7: cuánto crece una fila del triángulo

La fila 10 del triángulo de Pascal es 1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1. Suma 1.024, que es `2^10`, porque cada uno de los 10 elementos puede estar o no en un subconjunto. El valor central, 252, es casi una cuarta parte del total. En la fila 20 el valor central es `C(20,10) = 184.756`, entre los 1.048.576 subconjuntos posibles, es decir, aproximadamente un 18 %.

Con k fijo, los valores son más modestos: `C(n,2)` vale 45, 190, 780 y 3.160 para n igual a 10, 20, 40 y 80, y `C(n,3)` vale 120, 1.140, 9.880 y 82.160. Con las mismas n, el grado pasa de 2 a 3 y la tabla se hincha más rápido. Todas estas cifras se comprueban con `math.comb`.

```python
from math import comb
print([comb(10, k) for k in range(11)], sum(comb(10, k) for k in range(11)))
print([comb(n, 2) for n in (10, 20, 40, 80)], comb(20, 10))
```

La lección es doble. Por un lado, la fila de Pascal es un reparto completo de los `2^n` subconjuntos según su tamaño. Por otro, el valor central domina, y por eso el número de subconjuntos de tamaño intermedio es el que hace inviable enumerar.

## Errores frecuentes y malentendidos

El primer error es sumar cuando hay que multiplicar, o al revés. Se debe a mirar las palabras del enunciado en lugar de la estructura del proceso. La cura es dibujar el árbol de decisiones o escribir los pasos. Si hay que hacer una cosa y luego otra, se multiplica; si hay que hacer una cosa o la otra, se suma.

El segundo error es aplicar la regla aditiva a casos que se solapan. Si cuentas los alumnos que estudian francés y los que estudian inglés, y algunos estudian ambos, la suma cuenta dos veces a esos alumnos. La regla simple solo vale para conjuntos disjuntos. Para los demás hace falta corregir el solapamiento, que es un tema que se retoma en bloques posteriores.

El tercer error es confundir el orden. Muchos enunciados no lo dicen con claridad, y la pregunta correcta es si dos resultados con los mismos elementos en distinto orden son «lo mismo» para el problema. Un comité no distingue orden; un podio sí. Si dudas, imagina que escribes los resultados en una lista y pregúntate si los repetirías.

El cuarto error es olvidar que las opciones disponibles en cada paso pueden depender de los pasos anteriores. La regla multiplicativa funciona con cualquier número de opciones por paso, siempre que ese número sea el mismo para cada ruta anterior. Si no lo es, hay que dividir el problema en casos.

El quinto error es dividir de más o de menos al corregir por repeticiones. Al contar palabras con letras repetidas, se divide por el factorial de cada multiplicidad, y no por el factorial de las letras distintas. Un truco para no equivocarse es probar con una palabra de tres o cuatro letras y enumerar.

El sexto error es confundir «al menos uno» con «exactamente uno». El primero incluye el segundo y más casos. Por eso su complemento es «ninguno», un solo caso, y no «más de uno».

El séptimo malentendido es creer que una fórmula correcta ya garantiza un modelo correcto. El número de combinaciones de seis entre cuarenta y nueve es 13.983.816, pero ese número no dice nada sobre si un sorteo real es justo, ni sobre qué conviene hacer. Es solo el tamaño de un conjunto. Otro malentendido relacionado es pensar que un resultado improbable en conjunto es «menos posible» que otro: en un reparto uniforme, cualquier combinación concreta tiene exactamente la misma probabilidad que cualquier otra.

El octavo error es desconfiar del ordenador cuando se pasa de enteros pequeños, o confiar de más. Los enteros de Python no se desbordan, así que `math.comb(100, 50)` es exacto. Pero un programa que enumera todos los casos puede tardar un tiempo inmenso. Antes de ejecutar una enumeración, estima cuántos casos habrá con la propia fórmula de conteo.

## Glosario bilingüe

- **Regla aditiva / addition rule (sum rule)**: el número de maneras de hacer una tarea con alternativas excluyentes es la suma de las maneras de cada alternativa.
- **Regla multiplicativa / multiplication rule (product rule)**: el número de maneras de hacer una tarea en pasos sucesivos es el producto de las maneras de cada paso.
- **Factorial / factorial**: producto de los enteros de 1 a n, escrito `n!`.
- **Permutación / permutation**: ordenación de todos los elementos de un conjunto.
- **Variación / k-permutation (arrangement)**: ordenación de k elementos elegidos entre n sin repetir.
- **Combinación / combination**: grupo de k elementos elegidos entre n sin orden y sin repetición.
- **Muestreo con reemplazo / sampling with replacement**: extracción en la que el elemento sacado vuelve a la población.
- **Muestreo sin reemplazo / sampling without replacement**: extracción en la que el elemento sacado no vuelve.
- **Multiconjunto / multiset**: colección en la que un elemento puede aparecer varias veces y no importa el orden.
- **Coeficiente binomial / binomial coefficient**: el número `C(n,k)`, que cuenta combinaciones y acompaña al desarrollo de `(a+b)^n`.
- **Triángulo de Pascal / Pascal's triangle**: tabla triangular de coeficientes binomiales donde cada número es la suma de los dos superiores.
- **Coeficiente multinomial / multinomial coefficient**: `n!` dividido entre los factoriales de los tamaños de los grupos.
- **Biyección / bijection**: correspondencia uno a uno entre dos conjuntos.
- **Complemento / complement**: lo que queda del universo al quitar un conjunto.
- **Doble conteo / double counting**: contar un mismo conjunto de dos maneras para obtener una igualdad.
- **Estrellas y barras / stars and bars**: método que convierte un reparto en una fila de símbolos.
- **Orden lexicográfico / lexicographic order**: orden de diccionario aplicado a secuencias.
- **Muestreo uniforme / uniform sampling**: elección en la que todos los casos posibles tienen la misma probabilidad.
- **Identidad de Vandermonde / Vandermonde's identity**: igualdad que expresa `C(m+n,k)` como suma de productos de dos coeficientes binomiales.
- **Orden de magnitud / order of magnitude**: potencia de diez más próxima a una cantidad.

## Al terminar podrás

Al terminar el bloque podrás decidir, ante un problema de conteo, qué se está contando y qué queda fuera. Podrás describir el proceso de elección como una secuencia de decisiones y comprobar que cada resultado se obtiene exactamente de una manera.

Podrás aplicar con soltura la regla aditiva y la multiplicativa, y reconocer cuándo una de ellas no es válida por solapamientos o por dependencia entre pasos. Podrás calcular factoriales, variaciones, combinaciones y multiconjuntos y explicar por qué cada fórmula tiene la forma que tiene, no solo recitarla.

Podrás usar el triángulo de Pascal para obtener coeficientes binomiales sin factoriales, y explicar con un argumento de conteo por qué sus números se forman sumando los dos de arriba. Podrás contar arreglos con elementos repetidos y repartos con estrellas y barras, incluyendo variantes con mínimos por caja.

Podrás recurrir al complemento, a la biyección o al doble conteo cuando el camino directo sea largo. Podrás listar combinaciones en orden lexicográfico y numerarlas, y diseñar un procedimiento de muestreo uniforme que puedas comprobar con una simulación pequeña de datos sintéticos.

Por último, podrás verificar cualquier conteo con una versión reducida, escribir el código mínimo que lo comprueba y estimar de antemano si una enumeración completa es viable. Y tendrás una idea clara de cómo crecen los coeficientes binomiales, que es lo que permite distinguir un problema manejable de uno imposible.

## El hilo entre las clases

El bloque se puede leer como una sola historia. Empieza con las dos reglas madre, la aditiva y la multiplicativa, que son todo lo que se necesita para empezar. De la multiplicativa nace el factorial, que cuenta ordenaciones, y de ahí las permutaciones y las variaciones, que ordenan todo o una parte.

Al olvidar el orden, las variaciones se dividen por `k!` y aparecen las combinaciones. Al permitir repeticiones con orden, se obtienen las potencias. Al permitir repeticiones sin orden, aparecen los multiconjuntos. Esas cuatro situaciones forman el cuadro central del bloque. Los coeficientes binomiales son los números de las combinaciones, y el triángulo de Pascal es su tabla.

En la segunda fase, el bloque cambia de ritmo. Ya no se trata de aprender una fórmula más, sino de aprender a pensar. El principio de biyección, el conteo por complemento y el doble conteo son tres maneras de mirar. Las identidades de Pascal y de Vandermonde son sus mejores demostraciones. Los arreglos con elementos repetidos y los multinomiales generalizan las permutaciones y los binomios. Estrellas y barras da la imagen que justifica los multiconjuntos.

Las últimas clases dan un cierre práctico. La enumeración lexicográfica convierte las combinaciones en una lista que se puede recorrer y numerar. El muestreo uniforme usa esa numeración para elegir al azar con justicia. La verificación de conteos pequeños pone a prueba todo lo anterior. Y el crecimiento de `C(n,k)` explica por qué esa verificación solo es posible con tamaños pequeños.

Hacia adelante, el bloque prepara lo que viene. La probabilidad uniforme es casos favorables entre casos posibles. Las distribuciones binomial, hipergeométrica y multinomial son, en el fondo, conteos pesados por probabilidades. Cuando aparezcan, reconocerás sus coeficientes como viejos conocidos.

## Debates abiertos y límites

El primer límite es de lenguaje. La nomenclatura de la combinatoria no es uniforme. Lo que aquí se llama variación, otros textos lo llaman permutación de n tomados de k en k o arreglo. Lo que aquí se llama multiconjunto, otros lo llaman combinación con repetición. No hay una versión correcta; hay que leer cada fuente con su propia definición. Por eso el glosario incluye los términos en inglés, que también varían entre autores.

El segundo límite es el de la hipótesis de equiprobabilidad. Contar casos favorables entre posibles solo da una probabilidad si todos los casos son igual de probables. En muchas situaciones reales esa hipótesis es falsa o discutible, y ese debate pertenece a los bloques de probabilidad. Aquí conviene retener que el conteo es una herramienta previa, no una afirmación sobre el mundo.

El tercer límite es computacional. Las fórmulas permiten contar sin enumerar, pero la enumeración sigue siendo útil para verificar. Cuando el conteo es enorme, la verificación exhaustiva no es posible y hay que recurrir a pruebas en tamaños pequeños, a casos límite y a un segundo método independiente. Ningún método sustituye al sentido crítico.

El cuarto es el de las demostraciones. En combinatoria, una misma identidad se puede demostrar con álgebra o con un argumento de conteo, y los dos estilos tienen defensores. El argumento de conteo suele ser más corto y más informativo, pero exige más imaginación. Este bloque favorece el segundo sin despreciar el primero.

Por último, está la cuestión de qué hace «interesante» un problema de conteo. Hay problemas que se resuelven con un buen cambio de punto de vista y otros que requieren técnicas avanzadas, como la inclusión y exclusión o las funciones generadoras, que no se tratan aquí. Parte de la madurez matemática es saber reconocer cuándo una herramienta elemental ya no basta.

Un último límite es ético y de método. Los ejemplos de este bloque son ficticios y sirven para aprender. Nada de lo estudiado permite predecir sorteos honestos, ni la inteligencia artificial ni la computación cuántica cambian eso. Quien cuenta bien solo conoce el tamaño del conjunto de posibilidades.

## Cómo estudiar el bloque

Sigue la secuencia de clases tal como aparece en la tabla, no el orden numérico de los identificadores. Dedica más tiempo a la segunda fase, porque ahí se concentra lo difícil. En cada clase, intenta resolver el ejemplo antes de leer la solución, aunque te equivoques. Equivocarse con un caso pequeño es barato, y enseña más que acertar a la primera.

Adopta una rutina de cuatro pasos para cada problema. Primero, describe el proceso de elección con palabras. Segundo, decide si importa el orden y si hay repeticiones. Tercero, calcula con la fórmula o con la regla que corresponda. Cuarto, comprueba con una versión pequeña, a mano o con código. Si los cuatro pasos están escritos, un error es fácil de localizar.

Lleva un cuaderno de «familias de problemas». En una página anota los tipos que ya has visto: claves, comités, palabras, repartos, caminos, manos de cartas. Para cada tipo, apunta la pregunta clave y la fórmula con su razón. Al cabo de un tiempo verás que todos los problemas nuevos se parecen a alguno de los anteriores.

Usa el código con moderación. Calcular con `math.comb` ahorra aritmética, pero la tarea importante es plantear. Escribe primero el cálculo a mano y luego lo contrastas. Cuando enumeres con `itertools`, hazlo solo con tamaños pequeños, y estima antes cuántos casos saldrán para no bloquear tu ordenador.

Estudia en voz alta. Explicar a otra persona, o a un muñeco de goma, por qué se divide entre `k!` revela enseguida si lo has entendido. Si no puedes explicar una fórmula con un ejemplo, todavía no es tuya.

Reparte el esfuerzo con paciencia: unas pocas sesiones cortas rinden más que una larga. Y si una clase te atasca, vuelve a los ejemplos mínimos: tres objetos, dos elecciones, todo listado. Casi siempre el obstáculo desaparece al ver la lista.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas, honestamente, las siguientes condiciones. Primero, resuelves sin ayuda un conjunto variado de problemas: claves con y sin repetición, comités con y sin restricciones, palabras con letras repetidas, repartos de objetos idénticos y al menos un problema de «al menos uno» por complemento.

Segundo, explicas con tus palabras, y con un ejemplo, por qué `C(n,k) = n!/(k!(n−k)!)`, por qué cada número del triángulo de Pascal es suma de los dos superiores y por qué el método de estrellas y barras funciona. Si solo recuerdas las fórmulas, todavía no es suficiente.

Tercero, comprobaste al menos tres de tus conteos con una enumeración pequeña en Python y entiendes por qué esa comprobación aporta confianza. Cuarto, respondes con soltura la autoevaluación de este bloque: [AUTOEVALUACION.md](AUTOEVALUACION.md), con la mayoría de las preguntas resueltas antes de leer las respuestas.

Quinto, puedes decir qué parte del bloque sigue siendo temario por desarrollar. Las veintitrés clases son fichas, y cerrar el bloque como estudiante no equivale a que el programa lo dé por completo ni a que haya habido revisión humana independiente. Esa honestidad forma parte del criterio.

Cuando todo lo anterior se cumpla, estás listo para pasar a los bloques de probabilidad, donde estos conteos se convierten en probabilidades.

## Referencias

- Graham, R. L., Knuth, D. E. y Patashnik, O., *Concrete Mathematics*: tratamiento clásico de coeficientes binomiales, identidades y sumas. Consulta en línea no verificada de la edición concreta.
- Grinstead, C. M. y Snell, J. L., *Introduction to Probability*: capítulo de combinatoria con ejemplos de conteo aplicados a la probabilidad. Consulta en línea no verificada de la edición y de su disponibilidad.
- Feller, W., *An Introduction to Probability Theory and Its Applications*, volumen 1: tratamiento clásico del conteo y de las distribuciones discretas. Consulta en línea no verificada de la edición concreta.
- Stanley, R. P., *Enumerative Combinatorics*, volumen 1: referencia avanzada sobre conteo. Consulta en línea no verificada de la edición concreta.
- Documentación oficial de Python sobre `math.comb`, `math.perm`, `math.factorial` y el módulo `itertools`: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B10 Complejidad discreta](../B10/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B12 Conteo avanzado →](../B12/README.md)**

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
