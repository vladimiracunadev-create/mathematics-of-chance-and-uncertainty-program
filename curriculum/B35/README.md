<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 35 — Información y problemas inversos

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 138 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-138-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B34 Decisiones y utilidad](../B34/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B36 Orígenes históricos →](../B36/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 35 — Información y problemas inversos](../../assets/diagramas/bloques/B35.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a dos preguntas que parecen distintas y que en el fondo son hermanas. La primera: ¿cuánta información hay en un dato, en un mensaje o en una observación? La segunda: si veo el resultado de un proceso, ¿puedo deducir lo que lo produjo? La primera pregunta pertenece a la teoría de la información. La segunda pertenece a los problemas inversos. Las dos giran alrededor de una misma idea: la incertidumbre se puede medir, y esa medida dice qué se puede y qué no se puede saber.

Empezamos con una cantidad llamada entropía. Es la sorpresa media de un fenómeno aleatorio. Un dado equilibrado sorprende más que una moneda, y una moneda muy trucada que casi siempre sale cara no sorprende casi nada. La entropía pone un número a esa intuición, y lo expresa en bits, que son las respuestas de «sí» o «no» que harían falta, de media, para adivinar el resultado.

A partir de la entropía se construyen otras herramientas. La entropía cruzada y la divergencia de Kullback-Leibler (se abrevia KL) miden cuánto cuesta usar un modelo equivocado en lugar del verdadero. La información mutua mide cuánto nos dice una variable sobre otra. La codificación y la compresión muestran que la entropía no es solo una idea abstracta: es el límite práctico de cuánto se puede comprimir un mensaje. Los canales ruidosos y su capacidad explican hasta dónde se puede comunicar con errores. Esa es la primera mitad del bloque.

La segunda mitad cambia de escenario. Ya no nos preguntamos cuánto pesa un mensaje, sino qué podemos aprender de unos datos. Un problema inverso es el que va hacia atrás: tengo el efecto y quiero la causa, tengo la imagen borrosa y quiero la nítida, tengo la medida y quiero el parámetro. Aparecen entonces tres palabras que conviene aprender bien: identificabilidad (¿hay una sola causa posible?), condicionamiento (¿un error pequeño en los datos produce un error pequeño en la respuesta?) y regularización (¿cómo añadimos conocimiento previo para estabilizar la respuesta?). La información de Fisher y el enfoque bayesiano unen ambas mitades, porque dicen cuánta información sobre un parámetro contienen los datos.

El bloque cierra con una pregunta incómoda y muy actual: ¿qué se puede inferir mirando solo las salidas de un sistema aleatorio? Si una serie de números parece azarosa, ¿se puede reconstruir el mecanismo que la generó? Muchas veces la respuesta honesta es que no, y saber por qué es una de las lecciones más valiosas del programa.

Este documento es una guía de estudio. No sustituye a las clases, pero explica con calma qué se estudia, cómo se conecta y qué se espera que domines. Los ejemplos numéricos se han comprobado ejecutando código. Una advertencia sobre el estado del trabajo: el temario de las veintiséis clases está revisado, pero **en este bloque todas son todavía fichas por desarrollar**. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Nada de lo que sigue debe leerse como una clase terminada ni como un material revisado por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

El bloque tiene tres prerrequisitos: [B04](../B04/README.md) (álgebra lineal), [B18](../B18/README.md) (variables aleatorias) y [B25](../B25/README.md) (regresión y causalidad). Cada uno aporta una pieza distinta, y conviene saber cuál.

El álgebra lineal de B04 aporta el lenguaje de los problemas inversos. Casi todos los ejemplos de la segunda mitad se escriben con matrices: unos datos `y` se obtienen multiplicando una matriz `A` por unos parámetros `x`. Para entender por qué una matriz «casi singular» estropea una respuesta hace falta saber qué es un sistema de ecuaciones, qué es una inversa y qué significa que una matriz no tenga inversa. Sin eso, el mal condicionamiento parece magia negra.

Las variables aleatorias de B18 aportan el lenguaje de la información. La entropía es una esperanza, es decir, un promedio ponderado por probabilidades. La información mutua compara una distribución conjunta con el producto de las marginales. Si el cálculo de esperanzas y la idea de distribución conjunta no te resultan cómodos, este bloque se hará cuesta arriba. Conviene repasar antes qué es una distribución de probabilidad, qué es una esperanza y qué significa que dos variables sean independientes.

La regresión y la causalidad de B25 aportan el espíritu de los problemas inversos. Ajustar una recta a unos puntos es ya un problema inverso: de los datos se deduce un parámetro. Y la pregunta causal, «¿qué provocó esto?», es la misma pregunta de la identificabilidad vestida de otra forma. La justificación del propio bloque lo resume en una frase: hay que separar la entropía estadística, la información física y la identificabilidad de los modelos. Son tres cosas distintas que a menudo se mezclan por llevar nombres parecidos.

Esa separación es la razón de fondo de que el bloque esté aquí. A estas alturas de la ruta ya sabes calcular probabilidades y ajustar modelos. Toca aprender los límites. Cuánto se puede comprimir, cuánto se puede comunicar, cuánto se puede deducir de unos datos. Los límites no son pesimismo. Son lo que permite no prometer más de lo que se puede cumplir, algo especialmente importante en un programa que insiste en que ningún modelo, ni siquiera uno de inteligencia artificial, puede predecir lo genuinamente aleatorio.

## Antes de empezar

Necesitas tres cosas. Primero, soltura con logaritmos: saber que el logaritmo en base 2 de 8 es 3 porque 2 elevado a 3 es 8, y que el logaritmo de un producto es la suma de los logaritmos. Segundo, saber calcular una esperanza como suma de valores por probabilidades. Tercero, saber multiplicar una matriz por un vector y resolver un sistema pequeño de dos ecuaciones con dos incógnitas.

No hace falta cálculo avanzado. Aparecen derivadas e integrales en dos o tres clases, sobre todo en la entropía diferencial y en la información de Fisher, pero se explican con calma y con ejemplos sencillos. Tampoco hace falta saber programar, aunque Python se usa como cuaderno de comprobación con fragmentos muy cortos. Basta con leer el resultado y compararlo con el tuyo.

Dos hábitos te ayudarán durante todo el bloque. El primero es preguntarte siempre «¿en qué unidades estoy?». La entropía se mide en bits si el logaritmo es de base 2 y en nats si es neperiano, y mezclar ambas es un error clásico. El segundo es dibujar. Casi todo lo de este bloque tiene una imagen sencilla detrás: una barra de probabilidades, una flecha del parámetro a los datos, un valle largo y estrecho. Si lo dibujas, lo entiendes.

Una nota sobre los símbolos. Cada vez que aparezca uno nuevo se explicará la primera vez. `p` y `q` serán distribuciones de probabilidad, `H` será la entropía, `I` la información mutua, `D` la divergencia KL, `x` e `y` serán variables o vectores según el contexto, y `θ` (la letra griega theta) será un parámetro desconocido. Los ejemplos de juegos, dinero o apuestas que puedan aparecer son ejercicios ficticios de análisis. No son recomendaciones de ninguna clase.

## Mapa del bloque

El bloque tiene veintiséis clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que construyen las ideas básicas: entropía, entropía cruzada, KL, información mutua, codificación, identificabilidad, problemas mal condicionados, regularización inversa, complejidad descriptiva y límites predictivos. La segunda, llamada profundización y transferencia, reúne dieciséis clases que afinan lo anterior: entropía condicional, regla de la cadena, desigualdad de procesamiento de datos, entropía diferencial, divergencia de Jensen-Shannon, compresión, canales, capacidad, información de Fisher, identificabilidad estructural y práctica, Tikhonov, problemas inversos bayesianos, incertidumbre de observación, no identificabilidad en series aleatorias, límites de inferencia desde salidas y la comparación entre entropía y complejidad algorítmica.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  H[Entropía] --> CE[Entropía cruzada]
  CE --> KL[Divergencia KL]
  H --> HC[Entropía condicional]
  HC --> IM[Información mutua]
  IM --> RC[Regla de la cadena]
  RC --> DPI[Procesamiento de datos]
  H --> CO[Codificación]
  CO --> CR[Compresión y redundancia]
  IM --> CN[Canales ruidosos]
  CN --> CC[Capacidad de canal]
  KL --> JS[Jensen-Shannon]
  H --> HD[Entropía diferencial]
  KL --> FI[Información de Fisher]
  FI --> ID[Identificabilidad]
  ID --> IE[Estructural y práctica]
  ID --> MC[Mal condicionamiento]
  MC --> RI[Regularización]
  RI --> TK[Tikhonov]
  TK --> BA[Problemas inversos bayesianos]
  BA --> IO[Incertidumbre de observación]
  IE --> NS[No identificabilidad en series]
  NS --> LI[Límites de inferencia]
  H --> CD[Complejidad descriptiva]
  CD --> CA[Entropía y complejidad algorítmica]
  LI --> LP[Límites predictivos]
```

La primera figura es un mapa de tres familias de ideas. A la izquierda están las medidas de información, que son la base. En el centro, la comunicación y la compresión, donde esas medidas se convierten en límites prácticos. A la derecha, los problemas inversos, donde la información mide cuánto enseñan los datos. La flecha discontinua conecta la KL con la información de Fisher porque esta última es, en cierto sentido, la KL mirada con lupa para parámetros muy cercanos entre sí.

![Mapa de tres familias de ideas: medir la información, transmitir y comprimir, invertir con incertidumbre](../../assets/diagrams/B35/01-mapa-de-ideas.svg)

Fíjate en que la entropía es la raíz de casi todo el árbol. Por eso la primera clase merece más tiempo que las demás: si entiendes bien qué mide y qué no mide, el resto se apoya sobre terreno firme.

La segunda figura resume la segunda mitad del bloque. Arriba aparece el problema directo, que va del parámetro a los datos pasando por un modelo y por ruido. Esa dirección suele estar bien planteada: dado el parámetro, el modelo predice los datos. Abajo hay una flecha discontinua roja que vuelve en sentido contrario. Esa es la dirección del problema inverso, y es la difícil. En el dibujo inferior, dos parámetros muy distintos (el punto (2, 0) y el punto (0, 2)) producen datos casi idénticos, porque ambos viven en un valle largo y estrecho. El punto verde (1, 1) es la elección razonable que hace una regularización. Los números del recuadro se calculan paso a paso en el ejemplo guiado 4.

![Problema directo y problema inverso con ruido, y un caso de dos incógnitas casi indistinguibles](../../assets/diagrams/B35/02-problema-directo-e-inverso.svg)

Un detalle de numeración. Los números de las clases de la primera fase avanzan de dos en dos (C01, C03, C05, hasta C19) y los de la segunda avanzan de uno en uno (C21 a C36). Es una herencia de cómo se numeraron las clases del programa. No indica dificultad. Manda siempre la secuencia de estudio de la tabla.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B35-C01 — Entropía](B35-C01.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C03 — Entropía cruzada](B35-C03.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C05 — KL](B35-C05.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C07 — Información mutua](B35-C07.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C09 — Codificación](B35-C09.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C11 — Identificabilidad](B35-C11.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C13 — Problemas mal condicionados](B35-C13.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C15 — Regularización inversa](B35-C15.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C17 — Complejidad descriptiva](B35-C17.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C19 — Límites predictivos](B35-C19.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C21 — Entropía condicional](B35-C21.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C22 — Regla de cadena de información](B35-C22.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C23 — Desigualdad de procesamiento de datos](B35-C23.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C24 — Entropía diferencial](B35-C24.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C25 — Divergencia Jensen-Shannon](B35-C25.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C26 — Compresión y redundancia](B35-C26.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C27 — Canales ruidosos](B35-C27.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C28 — Capacidad de canal](B35-C28.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C29 — Información de Fisher y estimación](B35-C29.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C30 — Identificabilidad estructural y práctica](B35-C30.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C31 — Regularización de Tikhonov](B35-C31.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C32 — Problemas inversos bayesianos](B35-C32.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C33 — Incertidumbre de observación](B35-C33.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C34 — No identificabilidad en series aleatorias](B35-C34.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C35 — Límites de inferencia desde salidas](B35-C35.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
| [B35-C36 — Entropía frente a complejidad algorítmica](B35-C36.md) | 📝 ficha (por desarrollar) | B04, B18, B25 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Ninguna de estas veintiséis clases está desarrollada todavía: son fichas de temario revisado, y lo que sigue describe lo que se va a estudiar, no un texto ya escrito.

### B35-C01 — Entropía

La pregunta es: ¿cómo se mide cuánta incertidumbre hay en un fenómeno aleatorio? La idea central es la sorpresa. Un suceso muy probable sorprende poco y uno raro sorprende mucho. La entropía es la sorpresa media, ponderando cada resultado por su probabilidad. Se escribe `H(p) = −Σ p(x) log₂ p(x)`, donde `p(x)` es la probabilidad del resultado `x` y la suma recorre todos los resultados posibles. Un ejemplo breve: una moneda equilibrada tiene entropía de 1 bit, un dado equilibrado de 6 caras tiene unos 2,585 bits y una moneda que sale cara el 90 % de las veces tiene unos 0,469 bits. Lo que suele costar es aceptar que la entropía depende solo de las probabilidades, no de los nombres de los resultados, y que se mide en bits solo si el logaritmo es de base 2. Conecta con la entropía cruzada (C03), con la codificación (C09) y, mucho después, con la entropía condicional (C21).

### B35-C03 — Entropía cruzada

La pregunta es: ¿cuánto cuesta describir un fenómeno cuando se usa un modelo que no es el verdadero? La idea central es que a veces ponemos probabilidades `q` a los resultados mientras la realidad sigue `p`. La entropía cruzada promedia la sorpresa que da el modelo `q` sobre los datos que de verdad salen según `p`, y se escribe `H(p, q) = −Σ p(x) log₂ q(x)`. Un ejemplo: si la realidad es (0,5; 0,25; 0,125; 0,125) y un modelo ingenuo reparte por igual (0,25 en cada caso), la entropía cruzada vale 2 bits, mientras que la entropía verdadera era 1,75 bits. Cuesta distinguir el orden de los argumentos, porque `H(p, q)` no es igual a `H(q, p)`. Conecta con la KL (C05) y, en aprendizaje automático, con la función de pérdida con la que se entrenan los clasificadores, algo que se explica solo como idea y sin entrar en programación de modelos concretos.

### B35-C05 — KL

La pregunta es: ¿cuántos bits extra se pagan por equivocarse de modelo? La respuesta es la divergencia de Kullback-Leibler, `D(p‖q) = Σ p(x) log₂ (p(x)/q(x))`. Es la entropía cruzada menos la entropía: `D(p‖q) = H(p, q) − H(p)`. En el ejemplo de la clase anterior, la diferencia 2 − 1,75 da 0,25 bits de coste extra. La divergencia KL nunca es negativa y vale cero solo cuando `p` y `q` coinciden. Lo que más cuesta es que no es una distancia: no es simétrica. Entre p = (0,9; 0,1) y q = (0,5; 0,5), `D(p‖q)` vale unos 0,531 bits y `D(q‖p)` vale unos 0,737. Conecta con la entropía cruzada (C03), con la información mutua (C07), con Jensen-Shannon (C25) y con la información de Fisher (C29).

### B35-C07 — Información mutua

La pregunta es: ¿cuánto me dice una variable sobre otra? La idea central es comparar lo que vemos con lo que veríamos si las variables fueran independientes. La información mutua `I(X; Y)` es la KL entre la distribución conjunta de ambas y el producto de sus distribuciones individuales. Si son independientes vale cero; cuanto más se revelan una a otra, mayor es. Ejemplo: si dos bits iguales coinciden con probabilidad 0,8, la información mutua es unos 0,278 bits. Cuesta aceptar que mide cualquier dependencia, no solo la lineal, y que no dice nada sobre causalidad. Conecta con la entropía condicional (C21), con la regla de la cadena (C22), con los canales (C27 y C28) y con el bloque de regresión y causalidad que ya conoces.

### B35-C09 — Codificación

La pregunta es: ¿cómo se escribe un mensaje con el menor número posible de símbolos? La idea central es que a los resultados frecuentes se les asignan palabras de código cortas y a los raros, largas, como en el código Morse, que usa señales breves para las letras comunes. Hay una cota fundamental: la longitud media de un código sin ambigüedades nunca baja de la entropía. Ejemplo: para cuatro símbolos con probabilidades 0,4; 0,3; 0,2 y 0,1, un código de Huffman usa longitudes 1, 2, 3 y 3 y una media de 1,9 bits por símbolo, frente a una entropía de unos 1,846. Cuesta entender por qué «sin ambigüedades» importa tanto, y por qué un código de longitud fija malgasta bits. Conecta con la entropía (C01), con la compresión y la redundancia (C26) y con la capacidad de canal (C28).

### B35-C11 — Identificabilidad

La pregunta es: si conociera los datos con precisión perfecta, ¿podría saber cuál es el parámetro? Un modelo es identificable cuando parámetros distintos producen datos distintos. Ejemplo: si solo observamos el producto `a·b` de dos números y vale 6, hay infinitas parejas (1 y 6, 2 y 3, 1,5 y 4, y así) y nunca sabremos cuál es la verdadera, por mucho que midamos. No es falta de datos; es un defecto de la estructura del modelo. Cuesta separar la identificabilidad, que es una propiedad del modelo, de la falta de precisión, que es una propiedad de los datos. Conecta con el mal condicionamiento (C13), con la identificabilidad estructural y práctica (C30) y con la causalidad de B25.

### B35-C13 — Problemas mal condicionados

La pregunta es: ¿qué pasa si un error diminuto en los datos provoca un error enorme en la respuesta? Un problema está bien condicionado cuando cambios pequeños en los datos producen cambios pequeños en el resultado, y mal condicionado cuando no. El número de condición de una matriz mide cuánto se amplifica el error. Ejemplo: en un sistema de dos ecuaciones con matriz de filas (1, 1) y (1, 1,0001), cambiar un dato en una diezmilésima (0,0001) mueve la solución de (1, 1) a (0, 2). Cuesta aceptar que la culpa no es de la calculadora ni del método, sino del problema. Conecta con el álgebra lineal de B04, con la regularización inversa (C15) y con la de Tikhonov (C31).

### B35-C15 — Regularización inversa

La pregunta es: si un problema es inestable, ¿cómo se obtiene una respuesta útil? La idea central es añadir una preferencia. Entre todas las soluciones que explican los datos más o menos igual de bien, se elige la más sencilla o la más cercana a lo que ya sabíamos. A cambio se acepta un pequeño sesgo, y se gana estabilidad. Ejemplo: entre los puntos (2, 0), (0, 2) y (1, 1), que explican casi igual unos datos, se prefiere el que tiene menor tamaño total. Cuesta ver que regularizar no es «trampa»: es introducir conocimiento previo de forma explícita. Conecta con el mal condicionamiento (C13), con Tikhonov (C31) y con el enfoque bayesiano (C32), donde la preferencia se interpreta como una distribución a priori.

### B35-C17 — Complejidad descriptiva

La pregunta es: ¿qué tan corta puede ser la descripción de un objeto? La idea central es que algo muy regular se describe con pocas palabras y algo caótico necesita casi describirse entero. La cadena formada por mil repeticiones de «01» se resume en una frase, mientras que mil bits sacados de lanzar una moneda justa no tienen un resumen mejor que ellos mismos. Se formaliza con la complejidad de Kolmogorov, que se estudia solo como idea y con sus límites. Cuesta aceptar que la longitud de la descripción más corta no se puede calcular en general. Conecta con la codificación (C09), con la compresión (C26) y con la comparación final entre entropía y complejidad algorítmica (C36).

### B35-C19 — Límites predictivos

La pregunta es: ¿hasta qué punto se puede predecir algo? La idea central es que la entropía pone un techo a la predicción. Si cada resultado es genuinamente independiente y equiprobable, no hay patrón que aprender y ningún algoritmo, por potente que sea, puede acertar más que el azar. Ejemplo: en un sorteo equilibrado de una urna de seis bolas, acertar es 1 de cada 6 en media, y con cualquier método. Cuesta distinguir lo impredecible por naturaleza de lo que es difícil de predecir pero tiene estructura. Conecta con la entropía condicional (C21), con la no identificabilidad en series aleatorias (C34) y con los límites de inferencia desde salidas (C35). Aquí, como en todo el programa, la inteligencia artificial y la computación cuántica no predicen sorteos genuinamente aleatorios.

### B35-C21 — Entropía condicional

La pregunta es: ¿cuánta incertidumbre queda en `X` cuando ya conozco `Y`? Se escribe `H(X | Y)` y se lee «entropía de X dado Y». Es el promedio, sobre los valores de `Y`, de la entropía que le queda a `X` tras verlos. Si `Y` lo dice todo, vale cero; si no dice nada, vale `H(X)`. Ejemplo: con los dos bits que coinciden el 80 % de las veces, `H(X)` es 1 bit y `H(X | Y)` es unos 0,722 bits, así que saber `Y` ahorra unos 0,278. Cuesta recordar que, en promedio, conocer algo nunca aumenta la incertidumbre, aunque un dato concreto sí pueda desconcertarnos. Conecta con la información mutua (C07), con la regla de la cadena (C22) y con la predicción (C19).

### B35-C22 — Regla de cadena de información

La pregunta es: ¿cómo se descompone la incertidumbre de varias variables a la vez? La idea central es que la entropía conjunta se puede ir sumando por pasos: primero la de `X`, luego la de `Y` sabiendo `X`. Se escribe `H(X, Y) = H(X) + H(Y | X)`. Es la versión para entropías de la regla de la multiplicación de probabilidades. En el ejemplo de los bits coincidentes, `H(X, Y)` es unos 1,722 bits, que es 1 más 0,722. Cuesta entender que, como la suma funciona en cualquier orden, se obtienen identidades útiles para la información mutua. Conecta con la entropía condicional (C21), con la desigualdad de procesamiento (C23) y con la probabilidad condicionada que ya conoces de B18.

### B35-C23 — Desigualdad de procesamiento de datos

La pregunta es: ¿puede un cálculo posterior crear información que los datos no tenían? La respuesta es no. Si `X` produce `Y` y `Y` produce `Z`, en cadena, `Z` no puede saber de `X` más de lo que sabía `Y`. Se escribe `I(X; Z) ≤ I(X; Y)`. Ejemplo: dos canales ruidosos seguidos, cada uno con 10 % de errores, dejan una probabilidad total de error de 0,18, y la información que llega baja de unos 0,531 bits a unos 0,320. Cuesta desligarla de la intuición de que «procesar mejora los datos»: puede mejorar su utilidad, pero no su contenido. Conecta con la información mutua (C07), con los canales (C27) y con el límite de lo que se puede inferir desde salidas (C35).

### B35-C24 — Entropía diferencial

La pregunta es: ¿qué pasa con la entropía cuando la variable es continua? La idea central es sustituir la suma por una integral con la densidad de probabilidad. Ejemplo: una variable uniforme en un intervalo de longitud 4 tiene entropía diferencial de 2 bits, y una variable normal con desviación típica 2 tiene unos 3,047 bits. Cuesta mucho aceptar que la entropía diferencial puede ser negativa, que cambia al cambiar las unidades y que no cuenta bits en el mismo sentido que la entropía discreta. Lo que sí conserva su sentido son las diferencias, como la información mutua y la KL. Conecta con la entropía (C01), con las distribuciones continuas de B18 y con los canales gaussianos.

### B35-C25 — Divergencia Jensen-Shannon

La pregunta es: ¿cómo comparar dos distribuciones con una medida simétrica y acotada? La idea central es promediar las dos en una mezcla `m = (p + q)/2` y medir cuánto se aleja cada una de esa mezcla. Así, `JS(p, q) = ½ D(p‖m) + ½ D(q‖m)`. A diferencia de la KL, es simétrica y nunca infinita. Ejemplo: para p = (0,5; 0,25; 0,125; 0,125) y q uniforme, la JS vale unos 0,061 bits. Cuesta entender por qué la KL puede dar infinito y la JS no: la mezcla siempre da probabilidad positiva a todo lo que cualquiera de las dos considera posible. Conecta con la KL (C05) y con la comparación de distribuciones en general.

### B35-C26 — Compresión y redundancia

La pregunta es: ¿cuánto se puede comprimir un mensaje sin perder nada? La idea central es que la redundancia, es decir, la parte previsible, se puede eliminar, y que la entropía fija el suelo. Ejemplo: mil bits independientes que valen 1 con probabilidad 0,1 tienen una entropía total de unos 469 bits. Ningún método sin pérdidas puede, de media, usar menos que eso. Cuesta separar la compresión sin pérdida (se recupera todo) de la que tiene pérdida (se sacrifica algo). Conecta con la codificación (C09), con la complejidad descriptiva (C17) y con la comparación final con la complejidad algorítmica (C36).

### B35-C27 — Canales ruidosos

La pregunta es: ¿qué pasa cuando lo que se envía llega con errores? Un canal es una regla probabilística que dice qué se recibe según lo que se envía. El más sencillo es el canal binario simétrico, que cambia cada bit con probabilidad `e`. Ejemplo: con `e = 0,1`, una vez de cada diez, un bit enviado llega cambiado. Cuesta ver que el ruido no se corrige «poniendo más fuerza», sino añadiendo redundancia diseñada con cuidado. Conecta con la información mutua (C07), con la desigualdad de procesamiento (C23) y con la capacidad (C28).

### B35-C28 — Capacidad de canal

La pregunta es: ¿cuánta información se puede enviar de forma fiable por un canal ruidoso? La capacidad es el máximo de la información mutua entre la entrada y la salida, tomado sobre todas las formas de usar el canal. Para el canal binario simétrico vale `1 − H(e)`, con `H(e)` la entropía de un bit que sale mal con probabilidad `e`. Ejemplo: con `e = 0,1` la capacidad es unos 0,531 bits por uso, y con `e = 0,05` sube a unos 0,714. La idea sorprendente, que se estudia como enunciado y no se demuestra, es que por debajo de la capacidad se puede comunicar con error tan pequeño como se quiera. Cuesta aceptar que el límite sea un número y no una tecnología. Conecta con los canales (C27) y con la información mutua (C07).

### B35-C29 — Información de Fisher y estimación

La pregunta es: ¿cuánto enseñan los datos sobre un parámetro? La información de Fisher mide cuán rápido cambia la distribución de los datos al mover el parámetro: si cambia mucho, el parámetro es fácil de distinguir. Para una moneda con probabilidad `p` de cara, vale `1/(p(1 − p))`. Con p = 0,3 son unos 4,76. El límite de Cramér-Rao dice que ningún estimador sin sesgo puede tener varianza menor que el inverso de esa información. Con 100 lanzamientos y p = 0,3, la varianza mínima es 0,0021 y la desviación típica unos 0,046. Cuesta distinguir información de Fisher (local, para parámetros) de entropía (global, para distribuciones). Conecta con la KL (C05), con la identificabilidad (C11) y con la regresión de B25.

### B35-C30 — Identificabilidad estructural y práctica

La pregunta es: ¿un parámetro es imposible de conocer por el diseño del modelo o por la calidad de los datos? La identificabilidad estructural supone datos perfectos y sin ruido: si ya ahí no se distingue, no hay remedio. La práctica asume datos finitos y ruidosos: un parámetro estructuralmente identificable puede ser inalcanzable en la práctica. Ejemplo: el producto `a·b` es no identificable estructuralmente para `a` y `b`, mientras que dos parámetros casi equivalentes con datos ruidosos son un caso práctico. Cuesta entender que la solución es distinta: en el primer caso se cambia el modelo, y en el segundo se mide más o mejor. Conecta con la identificabilidad (C11), con Fisher (C29) y con el mal condicionamiento (C13).

### B35-C31 — Regularización de Tikhonov

La pregunta es: ¿cómo se estabiliza concretamente un sistema lineal mal condicionado? La idea central es minimizar el error de ajuste más una penalización sobre el tamaño de la solución, con un peso `λ` (lambda). Se resuelve `(AᵀA + λI) x = Aᵀy`. Ejemplo: con la matriz casi singular del ejemplo guiado 4 y `λ = 0,01`, los datos originales dan (0,9975; 0,9975) y los datos alterados dan (0,9975; 0,9976), casi lo mismo, mientras que sin regularizar daban (1, 1) y (0, 2). Cuesta elegir `λ`: pequeño no estabiliza, grande distorsiona. Conecta con la regularización inversa (C15), con el álgebra de B04 y con el enfoque bayesiano (C32).

### B35-C32 — Problemas inversos bayesianos

La pregunta es: ¿cómo se combinan datos y conocimiento previo de forma coherente? La respuesta bayesiana trata el parámetro como una variable aleatoria con una distribución a priori y calcula la distribución a posteriori dado el dato. No devuelve un solo valor sino una distribución, que muestra la incertidumbre. Ejemplo: con prior normal de media 0 y desviación 1, ruido de desviación 0,5 y un dato de 1,2, la posterior tiene media 0,96 y desviación unos 0,447. Cuesta entender que la elección del prior es una decisión que hay que declarar y justificar. Conecta con Tikhonov (C31), porque ambos coinciden en el caso gaussiano, y con la incertidumbre de observación (C33).

### B35-C33 — Incertidumbre de observación

La pregunta es: ¿cómo cuenta el error de medida en lo que concluimos? Cada dato viene con ruido, y ese ruido tiene forma: puede ser constante o crecer con la señal, independiente o correlacionado. La idea central es modelarlo y propagarlo hasta la conclusión, en lugar de ignorarlo. Ejemplo: con ruido de desviación 0,5 y un dato de 1,2, el intervalo creíble no puede ser más estrecho que lo que el ruido permite. Cuesta separar el error de medida (el instrumento) del error de modelo (la regla). Conecta con la información de Fisher (C29), con los problemas bayesianos (C32) y con la no identificabilidad en series (C34).

### B35-C34 — No identificabilidad en series aleatorias

La pregunta es: si veo una serie de números que parece aleatoria, ¿puedo reconstruir el mecanismo que la produjo? A menudo no: varios mecanismos distintos generan series con las mismas propiedades estadísticas. Ejemplo: una serie de bits que parecen independientes y equilibrados es compatible con muchos generadores diferentes, algunos puramente aleatorios y otros deterministas pero complicados. Cuesta resistir la tentación de «encontrar un patrón» en el ruido. Conecta con los límites predictivos (C19), con la complejidad (C17) y con los límites de inferencia (C35).

### B35-C35 — Límites de inferencia desde salidas

La pregunta es: ¿qué se puede deducir de un sistema viendo solo lo que produce? Por la desigualdad de procesamiento, ninguna transformación de la salida añade información sobre la entrada. Y por la identificabilidad, a veces entradas distintas dan salidas indistinguibles. Ejemplo: si solo vemos el producto `a·b`, no podemos recuperar `a` y `b` aunque tengamos infinitos datos. Cuesta aceptar que los límites son matemáticos y no una falta de potencia de cálculo. Conecta con C23, con C30 y C34, y con la advertencia general del programa sobre lo que la inteligencia artificial puede y no puede hacer.

### B35-C36 — Entropía frente a complejidad algorítmica

La pregunta es: ¿medir el azar con probabilidades o con descripciones? La entropía mide la incertidumbre de una fuente, es decir, de una distribución. La complejidad algorítmica mide la longitud de la descripción más corta de un objeto concreto. Una cadena puede parecer aleatoria y tener una descripción corta, como las cifras de un número famoso producidas por una fórmula. Cuesta ver que son conceptos distintos que se relacionan solo en promedio. La clase cierra el bloque comparando los dos lenguajes. Conecta con C01, C17, C26 y con la separación inicial entre entropía estadística, información física e identificabilidad de modelos.

## Conceptos clave paso a paso

### La sorpresa como punto de partida

Imagina que te dicen que mañana saldrá el sol. No te sorprende nada. Ahora imagina que te dicen que mañana nevará en pleno desierto en verano. Eso sí sorprende. La teoría de la información parte de esta observación cotidiana: cuanto menos probable es un suceso, más información lleva su aparición. Para medirlo se usa el logaritmo del inverso de la probabilidad. Si un suceso tiene probabilidad un medio, su sorpresa es de un bit. Si tiene probabilidad un octavo, es de tres bits, porque dos elevado a tres es ocho.

¿Por qué un logaritmo y no, simplemente, el inverso de la probabilidad? Porque queremos que las sorpresas se sumen cuando los sucesos son independientes. Si lanzas dos monedas, la probabilidad conjunta de un resultado concreto es un cuarto, y el logaritmo convierte ese producto de probabilidades en una suma de bits: un bit más un bit son dos bits. Esa propiedad aditiva es la razón de ser del logaritmo. La analogía con las preguntas de sí o no tiene un límite: funciona de forma exacta cuando las probabilidades son potencias de un medio. En los demás casos, el número de bits es una media teórica que puede ser decimal, como 0,469 bits.

### La entropía como media de sorpresas

Una sola sorpresa describe un resultado. La entropía describe el fenómeno completo, y para eso promedia. Cada resultado aporta su sorpresa multiplicada por la frecuencia con que ocurre. Es una esperanza, igual que la media de una variable aleatoria, solo que lo que se promedia es la sorpresa.

La entropía es máxima cuando todos los resultados son igual de probables, porque ahí es imposible hacer una apuesta mejor que otra. Y es mínima, cero, cuando hay un resultado seguro. Entre ambos extremos varía de forma suave. Una idea que ayuda: la entropía no mide el significado de un mensaje, solo su imprevisibilidad. Una novela y un texto de letras al azar de la misma longitud pueden tener entropías comparables, y nadie diría que dicen lo mismo.

### Entropía cruzada y KL: el precio de equivocarse

Supón que la realidad sigue una distribución `p` y que tú usas otra, `q`, para describirla. Cada vez que ocurre algo, tu modelo lo valora con su propia sorpresa, que no es la que corresponde. La entropía cruzada promedia esa sorpresa «prestada» con las frecuencias reales. Siempre sale mayor o igual que la entropía verdadera, y la diferencia, que se llama divergencia KL, es el coste extra por haberse equivocado.

Cuidado con dos trampas. La primera es que la KL no es simétrica: equivocarse de un lado no cuesta lo mismo que equivocarse del otro. La segunda es que, si el modelo `q` asigna probabilidad cero a algo que sí ocurre, la sorpresa se vuelve infinita. Un modelo que descarta por completo lo que puede pasar paga un precio ilimitado. De ahí viene una lección práctica: es prudente que un modelo deje un poco de probabilidad incluso a lo improbable.

### Información mutua: lo que una variable revela de otra

La información mutua responde a una pregunta precisa: ¿cuánto se reduce mi incertidumbre sobre `X` cuando me dan `Y`? Si saber `Y` no cambia nada, la información mutua es cero y las variables son independientes. Si saber `Y` determina `X`, la información mutua es toda la entropía de `X`.

A diferencia de la correlación, la información mutua detecta cualquier tipo de relación, también las que no son lineales. Una variable y su cuadrado, por ejemplo, pueden tener correlación nula y, sin embargo, mucha información mutua. Eso sí, es simétrica y no dice nada sobre quién causa a quién. Saber que dos cosas comparten información no responde a qué provoca qué. Esa pregunta pertenece a la causalidad de B25.

### Codificar es apostar por lo frecuente

Un código es un traductor entre los resultados y las secuencias de ceros y unos. Si todos los resultados reciben palabras del mismo largo, se desperdicia espacio cuando unos son mucho más frecuentes que otros. La idea inteligente es dar palabras cortas a lo común y largas a lo raro. El teorema fundamental dice que la longitud media de cualquier código sin ambigüedades no puede bajar de la entropía, y que se puede quedar muy cerca de ella.

«Sin ambigüedades» tiene un significado concreto. En un código de prefijo, ninguna palabra es el comienzo de otra, y por eso se puede leer un mensaje de corrido sin separadores. Para saber si unas longitudes son posibles basta una suma: la suma de dos elevado a menos cada longitud no debe pasar de uno. Con longitudes 1, 2, 3 y 3 esa suma es un medio más un cuarto más un octavo más un octavo, que es exactamente uno.

### Canales: comunicar a pesar del ruido

Un canal es un puente poco fiable. Entra un símbolo, sale otro, y a veces no coinciden. La información mutua entre la entrada y la salida dice cuánto se transmite realmente. Y la capacidad es lo mejor que se puede conseguir eligiendo con inteligencia cómo usar la entrada. El resultado de Shannon, que se estudia como enunciado, afirma que mientras se transmita por debajo de la capacidad, existe una forma de codificar que reduce el error tanto como se quiera. Por encima, es imposible.

Una analogía útil es una conversación en una calle ruidosa: si repites las palabras clave y hablas más despacio, te entienden, a costa de decir menos cosas por minuto. La analogía tiene un límite. En un canal real no se repite sin más, sino que se añade redundancia estructurada, con códigos que corrigen errores, y la teoría solo dice que existen, sin decir cómo se construyen.

### Información de Fisher: cuánto enseñan los datos sobre un parámetro

Pasamos del mensaje al parámetro. Supón que quieres estimar la probabilidad `p` de que una moneda salga cara. La información de Fisher responde a la pregunta: ¿qué tan fácil es distinguir un valor de `p` de otro cercano mirando los datos? Si la distribución de los datos casi no cambia al mover `p`, el parámetro es difícil de conocer. Si cambia mucho, es fácil.

La cota de Cramér-Rao convierte esa idea en un número: ninguna estimación sin sesgo puede tener varianza menor que el inverso de la información de Fisher total. Es un límite de precisión que no depende de qué método uses. Es honesto y a la vez desmoralizador: dice cuánto mejor se podría hacer, y a veces es poco.

### Identificabilidad y condicionamiento: dos problemas distintos

Aquí hay una confusión muy habitual. Identificabilidad pregunta si los parámetros se pueden distinguir con datos perfectos. Condicionamiento pregunta si, con datos imperfectos, el error se amplifica. Un problema puede ser identificable y estar mal condicionado: existe una única respuesta, pero cualquier ruido la dispara. O puede ser no identificable: ni siquiera con datos perfectos hay una única respuesta.

La figura 2 los muestra juntos. El valle largo y estrecho es lo que ocurre cuando el problema está mal condicionado: hay una dirección en la que los datos apenas cambian, y el ruido empuja la solución hacia allá. Si el valle fuera una línea perfectamente plana, el problema sería no identificable.

### Regularizar es decir lo que ya sabes

Cuando los datos no bastan, hay que aportar algo más. La regularización lo hace a través de una penalización: se premia ajustar los datos y se castiga una solución exagerada. El parámetro `λ` regula el equilibrio. La lectura bayesiana es más profunda: la penalización equivale a una distribución a priori que dice qué soluciones son más plausibles antes de ver datos. Un prior normal centrado en cero y una penalización cuadrática son, en el caso lineal gaussiano, la misma cosa.

Con ello se entiende por qué no hay una regularización «correcta» universal. Depende de lo que sepas del problema. Y por qué conviene siempre mostrar cuánto cambia la respuesta al variar `λ`.

### Entropía y complejidad: dos formas de hablar del azar

La entropía vale para fuentes, para distribuciones. La complejidad algorítmica vale para objetos concretos: es la longitud del programa más corto que lo produce. Una secuencia producida por una fórmula corta tiene complejidad baja aunque «parezca» aleatoria. No existe un método general para calcular la complejidad, y esa imposibilidad es un teorema, no una limitación técnica. Los dos conceptos coinciden en promedio para ciertas fuentes, pero no son lo mismo, y usarlos como sinónimos es un error frecuente.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: entropía de una moneda, de un dado y de una moneda trucada

Una moneda equilibrada tiene dos resultados con probabilidad 0,5. La sorpresa de cada uno es log₂(1/0,5) = 1 bit. Como ambos tienen la misma, la media es 1 bit.

Un dado equilibrado tiene seis resultados con probabilidad 1/6. La sorpresa de cada uno es log₂ 6, que vale unos 2,585. La media es la misma: 2,585 bits.

Una moneda que sale cara con probabilidad 0,9 y cruz con 0,1 tiene: 0,9·log₂(1/0,9) más 0,1·log₂(1/0,1). El primer término es 0,9 por 0,152, es decir, unos 0,137. El segundo es 0,1 por 3,322, es decir, unos 0,332. La suma es unos 0,469 bits. Tiene sentido: la moneda trucada sorprende menos que la justa. Si usaras logaritmo neperiano, el valor sería 0,325 nats, porque 0,469 por 0,693 da 0,325.

```python
from math import log2
H = lambda p: -sum(x * log2(x) for x in p if x > 0)
print(H([.5, .5]), H([1/6]*6), H([.9, .1]))
```

### Ejemplo 2: entropía cruzada y KL con un modelo ingenuo

La realidad sigue p = (0,5; 0,25; 0,125; 0,125) y un modelo ingenuo supone q = (0,25; 0,25; 0,25; 0,25).

Primero, la entropía de p: 0,5·1 + 0,25·2 + 0,125·3 + 0,125·3 = 0,5 + 0,5 + 0,375 + 0,375 = 1,75 bits.

Segundo, la entropía cruzada: cada resultado vale −log₂ 0,25 = 2 bits bajo q, así que la media ponderada por p es 2 bits.

Tercero, la KL es la diferencia: 2 − 1,75 = 0,25 bits. Es el coste extra por usar el modelo uniforme.

Para ver la asimetría, toma p = (0,9; 0,1) y q = (0,5; 0,5). Entonces D(p‖q) = 1 − 0,469 = unos 0,531 bits, porque la entropía cruzada con q uniforme vale justo 1 bit. En sentido contrario, D(q‖p) = 0,5·log₂(0,5/0,9) + 0,5·log₂(0,5/0,1), que da unos 0,737 bits. Los dos sentidos no coinciden.

```python
from math import log2
p=[.9,.1]; q=[.5,.5]
print(sum(a*log2(a/b) for a,b in zip(p,q)), sum(b*log2(b/a) for a,b in zip(p,q)))
```

### Ejemplo 3: información mutua de dos bits que coinciden el 80 % de las veces

Tomamos dos bits `X` e `Y` con distribución conjunta: (0,0) y (1,1) con probabilidad 0,4 cada uno; (0,1) y (1,0) con 0,1 cada uno. Los bits son equilibrados: cada marginal es 0,5 y 0,5, así que H(X) = 1 bit.

La entropía conjunta es la de la lista (0,4; 0,1; 0,1; 0,4): unos 1,722 bits. La entropía condicional se obtiene restando: H(X | Y) = H(X, Y) − H(Y) = 1,722 − 1 = 0,722 bits.

La información mutua es I(X; Y) = H(X) − H(X | Y) = 1 − 0,722 = 0,278 bits. Interpretación: saber `Y` ahorra, en promedio, 0,278 bits de incertidumbre sobre `X`. Es poco, porque aunque coinciden el 80 % de las veces, el 20 % restante deja bastante duda. Si coincidieran el 100 %, valdría 1 bit; si fueran independientes, 0.

```python
from math import log2
J=[[.4,.1],[.1,.4]]
mi=sum(J[i][j]*log2(J[i][j]/(.5*.5)) for i in range(2) for j in range(2))
print(mi)
```

### Ejemplo 4: un sistema mal condicionado y su regularización de Tikhonov

Resolvamos el sistema `x₁ + x₂ = 2` y `x₁ + 1,0001·x₂ = 2,0001`. La solución es (1, 1): sumando da 2 y 1 + 1,0001 da 2,0001. Ahora cambiamos el segundo dato en una diezmilésima, a 2,0002. Restando la primera ecuación de la segunda se obtiene `0,0001·x₂ = 0,0002`, así que `x₂ = 2` y `x₁ = 0`. Un cambio de 0,0001 en el dato mueve la solución de (1, 1) a (0, 2).

El número de condición, que es el cociente entre el mayor y el menor valor singular de la matriz, vale aproximadamente 40 002. Eso dice que un error relativo en los datos puede amplificarse hasta unas cuarenta mil veces en la solución.

Ahora aplicamos Tikhonov con `λ = 0,01`, resolviendo `(AᵀA + λI) x = Aᵀy`. Con los datos originales sale (0,9975; 0,9975). Con los datos alterados sale (0,9975; 0,9976). La respuesta ya casi no cambia. El precio es un pequeño sesgo, porque (1, 1) pasa a ser (0,9975; 0,9975). Con `λ = 0,001` el sesgo es aún menor, (0,9997; 0,9998), pero la estabilización también es más débil. Este equilibrio entre sesgo y estabilidad es el corazón de la regularización, y es lo que resume el recuadro de la figura 2.

```python
# resolver un sistema 2x2 con la fórmula de la inversa
def solve(A, y):
    (a, b), (c, d) = A; det = a*d - b*c
    return ((d*y[0]-b*y[1])/det, (-c*y[0]+a*y[1])/det)
A = [[1, 1], [1, 1.0001]]
print(solve(A, (2, 2.0001)), solve(A, (2, 2.0002)))
```

### Ejemplo 5: capacidad de un canal y desigualdad de procesamiento

Un canal binario simétrico cambia cada bit con probabilidad `e = 0,1`. Su capacidad es 1 − H(0,1), donde H(0,1) = 0,469 bits (es la entropía del ejemplo 1). Entonces la capacidad es 1 − 0,469 = unos 0,531 bits por cada bit enviado. Con `e = 0,05`, es unos 0,714.

Ahora ponemos dos canales iguales en cadena. Un bit llega correcto si hay cero errores o dos errores, y llega mal si hay exactamente uno. La probabilidad de error total es 2·0,1·0,9 = 0,18. La capacidad del canal compuesto es 1 − H(0,18), que vale unos 0,320 bits. Bajó de 0,531 a 0,320, tal como exige la desigualdad de procesamiento: el segundo canal no puede devolver información que el primero ya perdió.

### Ejemplo 6: información de Fisher y precisión mínima al estimar

Para una moneda con probabilidad `p = 0,3` de cara, la información de Fisher por lanzamiento es 1/(0,3·0,7) = 1/0,21, que son unos 4,76. Con 100 lanzamientos independientes, la información total es 476,19 aproximadamente, y la cota de Cramér-Rao para la varianza de un estimador sin sesgo es su inverso: 0,0021. La desviación típica mínima es la raíz, unos 0,0458. Es decir, con cien lanzamientos no se puede esperar conocer `p` mejor que a unos cuatro o cinco puntos porcentuales.

Un segundo caso, con una medida gaussiana de desviación 2 y 25 observaciones: la información total es 25/4 = 6,25 y la varianza mínima de la media es 0,16, con desviación 0,4.

### Ejemplo 7: un código de Huffman frente a la entropía

Cuatro símbolos con probabilidades 0,4; 0,3; 0,2 y 0,1. El procedimiento de Huffman une siempre los dos menos probables. Primero, 0,2 y 0,1 se unen en 0,3. Luego, 0,3 y 0,3 se unen en 0,6. Por último, 0,4 y 0,6 forman la raíz. Las longitudes resultantes son 1 para el 0,4, 2 para uno de los 0,3 y 3 para los otros dos. La media es 0,4·1 + 0,3·2 + 0,2·3 + 0,1·3 = 0,4 + 0,6 + 0,6 + 0,3 = 1,9 bits. La entropía es unos 1,846. Se cumple entonces 1,846 ≤ 1,9, y la diferencia, unos 0,054 bits por símbolo, es la redundancia que deja el código. Un código de longitud fija usaría 2 bits por símbolo.

### Ejemplo 8: el problema inverso bayesiano más pequeño posible

Supón un parámetro `θ` con prior normal de media 0 y desviación 1, y una medida `y = θ + ruido`, con ruido de desviación 0,5, que ha dado `y = 1,2`. La precisión, que es el inverso de la varianza, suma: la del prior es 1 y la del dato es 1/0,25 = 4, así que la posterior tiene precisión 5 y varianza 0,2, es decir, desviación unos 0,447. La media posterior es 0,2·(1,2/0,25) = 0,96. Es una media ponderada: el dato (1,2) tira hacia arriba y el prior (0) hacia abajo, y gana el dato porque es más preciso.

Ahora la conexión con Tikhonov: minimizar `(y − θ)² + λθ²` con `λ = 0,25/1 = 0,25` da `θ = y/(1 + λ) = 1,2/1,25 = 0,96`. Es la misma respuesta. La penalización de Tikhonov y el prior gaussiano coinciden, con `λ` igual al cociente entre la varianza del ruido y la del prior.

### Ejemplo 9: Jensen-Shannon entre un modelo y su versión ingenua

Con p = (0,5; 0,25; 0,125; 0,125) y q uniforme, la mezcla es m = (0,375; 0,25; 0,1875; 0,1875). Calculando ½·D(p‖m) + ½·D(q‖m) se obtiene unos 0,061 bits. Es mucho menor que la KL de 0,25 del ejemplo 2, y tiene la ventaja de ser la misma en ambos sentidos.

## Errores frecuentes y malentendidos

**«La entropía mide el desorden o el significado».** Mide la imprevisibilidad de una distribución. No dice nada sobre si el mensaje es útil, verdadero o importante. Un texto con sentido y otro sin él pueden tener entropía similar.

**«La entropía de la información y la entropía de la física son lo mismo».** Comparten fórmula en ciertos contextos, pero no son la misma cosa. Una mide la incertidumbre de nuestro conocimiento sobre un sistema; la otra se define para sistemas físicos con sus propias leyes. Es justo la distinción que pide la justificación del bloque. Mezclarlas lleva a conclusiones que no se sostienen.

**«La KL es una distancia».** No lo es: no es simétrica y no cumple la desigualdad triangular. Si necesitas simetría, usa Jensen-Shannon o declara en qué sentido calculas la KL.

**Mezclar bits y nats.** Si usas log₂, resulta bits. Si usas ln, nats. La conversión es multiplicar por 0,693. Compara siempre en la misma unidad.

**«Información mutua alta significa causalidad».** No: dos variables pueden compartir información por una causa común o por pura casualidad en una muestra pequeña. La causalidad se estudia con otros métodos.

**«Si dos variables no están correlacionadas, son independientes».** Falso en general. La correlación solo ve relaciones lineales, y la información mutua ve cualquier dependencia.

**«Un dato nuevo siempre reduce la incertidumbre».** En promedio, sí. Pero un dato concreto puede aumentar nuestra duda. Lo que nunca ocurre es que la entropía condicional media supere a la original.

**«Procesar los datos añade información».** No: la desigualdad de procesamiento lo impide. Puede hacerlos más útiles o más fáciles de leer, pero no añade nada sobre su origen.

**«Un problema mal condicionado se arregla con una calculadora más precisa».** Mayor precisión retrasa el problema, pero el ruido de las medidas reales sigue siendo mucho mayor que el error de la máquina. Lo que cambia la situación es modificar el problema, medir distinto o regularizar.

**«Regularizar es manipular los resultados».** Regularizar es declarar un supuesto. Lo deshonesto es regularizar sin decirlo o sin explorar cuánto depende el resultado de la elección de `λ`.

**Confundir identificabilidad con precisión.** Si un parámetro no es identificable, tener más datos no lo arregla. Si solo es impreciso, más datos sí ayudan.

**«Una serie que parece azar tiene un mecanismo aleatorio».** O no: puede ser un proceso determinista complicado. Y a la inversa, ver un patrón en un trozo corto de datos no prueba que exista. Los datos de salida rara vez bastan para distinguir ambas cosas.

**«Con inteligencia artificial se puede predecir cualquier serie».** Ningún método supera el límite que marca la entropía condicional de un proceso genuinamente aleatorio. Esto vale también para los sorteos, y cualquier promesa en sentido contrario debe leerse con desconfianza.

## Glosario bilingüe

- **Entropía / entropy**: sorpresa media de una distribución, en bits o nats.
- **Bit y nat / bit and nat**: unidades de información según el logaritmo sea de base 2 o neperiano.
- **Entropía cruzada / cross-entropy**: sorpresa media al describir datos de `p` con un modelo `q`.
- **Divergencia de Kullback-Leibler (KL) / Kullback-Leibler divergence**: coste extra de usar `q` en lugar de `p`; no es simétrica.
- **Divergencia de Jensen-Shannon / Jensen-Shannon divergence**: versión simétrica y acotada basada en una mezcla.
- **Información mutua / mutual information**: reducción media de incertidumbre de una variable al conocer otra.
- **Entropía condicional / conditional entropy**: incertidumbre que queda en `X` conociendo `Y`.
- **Regla de la cadena / chain rule**: descomposición de la entropía conjunta en términos condicionales.
- **Desigualdad de procesamiento de datos / data processing inequality**: ningún cálculo sobre `Y` aumenta lo que sabe de `X`.
- **Entropía diferencial / differential entropy**: análogo continuo de la entropía, con propiedades distintas.
- **Código de prefijo / prefix code**: código en el que ninguna palabra comienza otra.
- **Redundancia / redundancy**: parte previsible de un mensaje, eliminable al comprimir.
- **Canal / channel**: regla probabilística entre lo enviado y lo recibido.
- **Capacidad de canal / channel capacity**: máximo de información mutua entre entrada y salida.
- **Información de Fisher / Fisher information**: sensibilidad de la distribución de los datos a un parámetro.
- **Cota de Cramér-Rao / Cramér-Rao bound**: varianza mínima de un estimador sin sesgo.
- **Identificabilidad / identifiability**: capacidad de distinguir parámetros por los datos que generan.
- **Número de condición / condition number**: factor máximo de amplificación del error relativo.
- **Problema mal condicionado / ill-conditioned problem**: el que amplifica mucho los errores de los datos.
- **Problema inverso / inverse problem**: deducir causas o parámetros a partir de efectos observados.
- **Regularización / regularization**: añadir una preferencia para estabilizar una solución.
- **Tikhonov / Tikhonov regularization**: penalización cuadrática sobre el tamaño de la solución.
- **A priori y a posteriori / prior and posterior**: distribución antes y después de ver los datos.
- **Complejidad de Kolmogorov / Kolmogorov complexity**: longitud del programa más corto que produce un objeto.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás calcular la entropía de una distribución discreta, explicar con palabras qué mide y reconocer cuándo es máxima. Podrás calcular una entropía cruzada y una divergencia KL, saber que no es simétrica y decir cuándo se vuelve infinita.

Podrás calcular una información mutua a partir de una tabla conjunta, relacionarla con la entropía condicional y aplicar la regla de la cadena. Podrás enunciar la desigualdad de procesamiento de datos y dar un ejemplo en el que se vea.

Podrás comprobar si unas longitudes de código son posibles, construir un código de Huffman pequeño y compararlo con la entropía. Podrás calcular la capacidad de un canal binario simétrico e interpretar qué significa ese número.

Podrás calcular la información de Fisher de un modelo sencillo y la cota de Cramér-Rao que se deriva. Podrás distinguir un problema no identificable de uno mal condicionado, calcular cómo se amplifica un error y aplicar una regularización de Tikhonov a un sistema pequeño. Podrás plantear un problema inverso bayesiano elemental y relacionarlo con la regularización.

Y, por encima de cuanto antes, podrás explicar qué no se puede saber: por qué un cálculo posterior no recupera lo perdido, por qué a veces los datos no distinguen dos explicaciones, y por qué una serie aleatoria no se puede predecir con ningún método.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con la entropía, que es el nombre de la sorpresa media. De ella sale la entropía cruzada, que pregunta qué pasa si me equivoco de modelo, y de la diferencia entre ambas sale la KL. Con la KL en la mano aparece la información mutua, que no es otra cosa que la KL entre lo que ocurre y lo que ocurriría si las variables fueran independientes.

Por otro camino, la entropía fija el suelo de la codificación. Si no se puede escribir un mensaje en menos bits que su entropía, la compresión tiene un límite natural. Y si añadimos ruido entre quien envía y quien recibe, la información mutua se convierte en la medida de lo que llega, y su máximo es la capacidad del canal.

La segunda mitad del bloque cambia el punto de vista. La información de Fisher es como la KL, pero para pequeñas diferencias de un parámetro, y mide la fuerza con que los datos señalan un valor. Esa fuerza se llama identificabilidad cuando es cero o casi cero en alguna dirección. El mal condicionamiento es la misma debilidad vista desde el álgebra: una matriz con una dirección casi invisible. La regularización la corrige añadiendo conocimiento previo, y el enfoque bayesiano explica que ese conocimiento es una distribución. Todas estas ideas desembocan en las últimas clases, que preguntan qué se puede inferir a partir de salidas y cómo se distingue la entropía de la complejidad de un objeto.

Si miras el mapa del principio, verás que la KL es el eslabón que une las dos mitades. Eso es deliberado: se trata de que cada idea vuelva dos veces, la primera para entenderla en un contexto limpio y la segunda para usarla en un contexto donde los datos son escasos o ruidosos.

## Debates abiertos y límites

La teoría de la información parece cerrada, pero tiene zonas donde no hay una única respuesta correcta. Conviene saberlo para no convertir una convención en un dogma.

Un primer asunto es la relación entre entropía de la información y entropía física. Hay una larga tradición que las conecta, y otra que advierte contra mezclarlas. Este programa adopta una postura prudente: son conceptos distintos que comparten matemáticas, y cualquier puente entre ellos hay que justificarlo en cada caso. Un segundo asunto es qué significa «aleatorio» para una secuencia concreta. La complejidad algorítmica ofrece una definición, pero no es calculable, y por eso sirve para pensar más que para medir.

Hay también discusiones legítimas sobre la regularización y los priores. ¿Es objetivo un prior «no informativo»? Muchos autores sostienen que no existe un prior completamente neutral, porque depende de cómo se parametriza el problema. Del mismo modo, elegir `λ` sigue siendo en parte un arte, aunque existen criterios.

Un límite que no depende de opiniones: los resultados de la teoría de la información son asintóticos. Hablan de lo que ocurre con mensajes muy largos y con muchos datos. En la práctica, con pocos datos, los estimadores de la entropía y de la información mutua tienen sesgo y deben interpretarse con cuidado. Y las cotas como la de Cramér-Rao valen bajo condiciones técnicas que hay que comprobar.

Por último, una advertencia general. Los ejemplos de monedas, dados o urnas de este bloque son ejercicios ficticios. No son consejos de apuesta, finanzas ni predicción, y cualquier norma o tasa concreta depende de la jurisdicción, la fecha y el texto vigente, así que debe consultarse en su fuente primaria cuando importe. La inteligencia artificial y la computación cuántica no predicen sorteos genuinamente aleatorios, y este bloque explica con matemáticas por qué.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes clases aunque el título te suene conocido. Las de la segunda fase dan por sabidas las de la primera. Una buena rutina por clase tiene cinco pasos.

Primero, lee los resultados de aprendizaje y mira qué te suena y qué no. Segundo, lee la explicación sin prisa, anotando dudas y subrayando cada símbolo nuevo. Tercero, resuelve a mano los ejemplos antes de mirar la solución. Cuarto, comprueba con el código incluido y fíjate en las diferencias. Quinto, haz la autoevaluación y vuelve a la explicación solo para lo que fallaste.

Reparte el esfuerzo con sentido. La entropía y la KL merecen más tiempo de comprensión, porque casi todo lo demás se apoya en ellas. Las clases de problemas inversos piden más práctica con matrices pequeñas: resuelve a mano varios sistemas de dos ecuaciones y mira qué pasa al perturbar un dato.

Una técnica que funciona muy bien en este bloque es dibujar. Para cada medida, haz un diagrama con dos o tres círculos, con la entropía de cada variable y la zona compartida que representa la información mutua. Para cada problema inverso, dibuja la flecha del parámetro a los datos y la flecha de vuelta, y marca dónde se pierde información. Si no puedes dibujarlo, falta entender algo.

Usa también la técnica de explicarlo en voz alta como si se lo contaras a alguien que no sabe nada. Mantén un cuaderno de errores donde anotes cada fallo, su causa y cómo detectarlo, especialmente los de unidades (bits frente a nats) y los de orden de argumentos en la KL. Practica un poco cada día en lugar de mucho el fin de semana: la repetición espaciada con ejemplos variados afianza más que las maratones.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintiséis clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los nueve ejemplos guiados de este documento y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Calcula la entropía de una distribución de cuatro resultados, la KL entre dos distribuciones en ambos sentidos y comprueba que son distintas. Calcula una información mutua desde una tabla. Explica por qué una cadena de dos canales ruidosos no puede transmitir más que uno solo. Muestra con un sistema de dos ecuaciones qué es un problema mal condicionado y cómo lo estabiliza una penalización. Y razona por qué, viendo solo el producto de dos números, no se pueden recuperar ambos. Si lo logras con calma y con comprobación, estás listo para pasar al siguiente bloque.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las veintiséis siguen siendo fichas por desarrollar, y ninguna se considerará completa sin una revisión humana independiente.

## Referencias

- Shannon, C. E., «A Mathematical Theory of Communication», artículo clásico de 1948 que funda la teoría de la información. Consulta en línea no verificada de los detalles de la edición.
- Cover, T. M. y Thomas, J. A., *Elements of Information Theory*, manual de referencia sobre entropía, KL, información mutua, codificación y capacidad de canal. Consulta en línea no verificada de la edición.
- Kullback, S. y Leibler, R. A., «On Information and Sufficiency», artículo original de la divergencia que lleva su nombre. Consulta en línea no verificada.
- Hansen, P. C., *Discrete Inverse Problems: Insight and Algorithms*, introducción a los problemas inversos discretos y a la regularización. Consulta en línea no verificada de la edición.
- Li, M. y Vitányi, P., *An Introduction to Kolmogorov Complexity and Its Applications*, texto sobre complejidad algorítmica. Consulta en línea no verificada de la edición.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B34 Decisiones y utilidad](../B34/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B36 Orígenes históricos →](../B36/README.md)**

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
