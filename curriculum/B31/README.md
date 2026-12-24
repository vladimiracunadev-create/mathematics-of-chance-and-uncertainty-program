<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 31 — Optimización clásica

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 186 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-186-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B30 Riesgos extremos](../B30/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B32 Optimización discreta →](../B32/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 31 — Optimización clásica](../../assets/diagramas/bloques/B31.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Optimizar es elegir lo mejor entre lo que se puede elegir. Esa frase corta esconde tres ingredientes. Hay algo que queremos hacer lo más grande o lo más pequeño posible. Hay límites que no podemos saltarnos. Y hay un conjunto de decisiones posibles entre las que buscamos. Este bloque estudia cómo se escribe esa situación con precisión y, sobre todo, cómo se sabe que una decisión es de verdad la mejor.

Piensa en un caso cotidiano. Una persona prepara un reparto con un camión que carga un peso máximo y quiere llevar la mayor cantidad de valor. Otra ajusta los parámetros de un modelo para que sus errores sean lo más pequeños posibles. Otra reparte un presupuesto de tiempo entre varias tareas. Son problemas distintos, pero comparten la misma forma: un objetivo, unas restricciones y unas variables que podemos mover.

El bloque se organiza en cuatro ideas grandes. La primera es la formulación: traducir una situación a un objetivo, variables y restricciones sin dejar huecos. La segunda es la geometría: entender cómo es el conjunto de decisiones posibles y por qué la convexidad lo cambia todo. La tercera son los algoritmos: métodos que, paso a paso, se acercan a un óptimo, como el descenso de gradiente, el método de Newton o el símplex. La cuarta son los certificados: pruebas que se pueden comprobar y que demuestran que una solución es óptima, o al menos cuán lejos puede estar de serlo.

Esa última idea es la que da nombre a la justificación del bloque: separar formulación, geometría, algoritmos y certificados de optimalidad. Es muy fácil mezclarlas. Quien confunde el modelo con el algoritmo cree que un mal resultado se arregla cambiando de método, cuando a veces el problema estaba mal planteado. Quien confunde «el algoritmo se detuvo» con «llegó al óptimo» se lleva sorpresas desagradables. Aquí aprendemos a mantener cada capa en su sitio.

Un detalle importante sobre el alcance. La optimización clásica es determinista: supone que los datos del problema son conocidos. No hay azar dentro del modelo. El azar entra en otros bloques del programa, cuando los datos son inciertos y se optimiza un riesgo o un valor esperado. Aquí construimos la base que esos bloques necesitarán: sin saber qué es un óptimo, qué es una restricción activa o qué es un multiplicador, es imposible hablar con seriedad de optimizar bajo incertidumbre.

Esta guía es un texto de estudio. Explica con calma lo que se estudia en cada clase, cómo se conectan las ideas, qué errores son típicos y cómo saber que has terminado. Los ejemplos numéricos se han comprobado con código antes de escribirlos. No hay recomendaciones de inversión ni de apuestas: todos los casos son ficticios y sirven para entender el método.

Una advertencia honesta sobre el estado del trabajo. El temario de las veintiséis clases está revisado, pero ninguna clase de este bloque está desarrollada todavía. Son fichas por desarrollar. Lo que lees aquí describe lo que se estudiará, no una clase terminada ni revisada por una persona ajena al proyecto. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

## Por qué está en ese lugar de la ruta

B31 pide dos bloques anteriores: [B03](../B03/README.md), de funciones y cálculo, y [B04](../B04/README.md), de álgebra lineal. No es un capricho. Casi todo lo que vamos a hacer usa derivadas y matrices.

Del cálculo necesitamos la idea de pendiente y de derivada. Para minimizar una función de una variable buscamos dónde la pendiente se anula. Para varias variables, esa pendiente se convierte en un gradiente, que es un vector con una derivada por cada variable. Sin ese lenguaje, el descenso de gradiente y las condiciones de optimalidad no tienen sentido.

Del álgebra lineal necesitamos vectores, matrices, productos y sistemas de ecuaciones. Una restricción lineal se escribe como una fila de una matriz. Un programa lineal entero se escribe con una matriz y dos vectores. El método de Newton resuelve un sistema lineal en cada paso. Y la noción de matriz bien o mal condicionada, que cierra el bloque, es puro álgebra lineal con consecuencias muy prácticas.

Hay además una razón de método. En un programa de estudio sobre azar e incertidumbre, la optimización aparece como herramienta de apoyo: ajustar modelos, calibrar parámetros, repartir recursos, elegir entre opciones con riesgos distintos. Conviene aprenderla antes en su versión limpia, sin ruido, para saber qué es una solución y cómo se verifica. Cuando más adelante los datos sean inciertos, ya sabrás qué parte del problema es estructura y qué parte es incertidumbre.

Por último, el bloque ocupa un punto intermedio entre la teoría y la práctica. No exige demostraciones largas, pero tampoco se queda en recetas. Mira las demostraciones cuando aclaran una idea y deja las técnicas finas para fuentes más especializadas. Es un buen lugar para aprender que hay problemas fáciles y problemas difíciles, y que la diferencia casi siempre es la convexidad.

## Antes de empezar

Necesitas poca cosa, pero conviene que esté firme. Debes saber derivar funciones sencillas, como una función cuadrática. Debes entender qué es una derivada parcial: la derivada respecto a una variable manteniendo las demás fijas. Debes poder multiplicar una matriz por un vector y resolver un sistema de dos ecuaciones con dos incógnitas. Si algo de esto se te resiste, repasa B03 y B04 antes de seguir.

Algunos hábitos ayudan mucho desde el primer día. El primero es dibujar. En dos variables, casi todo problema de optimización se puede ver en un plano: una región posible y unas rectas de nivel. Dibujar evita errores de signo y de desigualdad. El segundo hábito es escribir siempre las tres piezas de un problema por separado: qué se optimiza, sobre qué variables y bajo qué restricciones. El tercero es comprobar. Casi todo resultado del bloque admite una verificación sencilla, y hacerla pronto crea confianza.

Sobre la notación. Llamaremos x a la lista de variables de decisión; si hay dos, serán x1 y x2, o simplemente x e y. La función objetivo se escribe f. Una restricción de desigualdad se escribe g(x) ≤ 0 y una de igualdad, h(x) = 0. El gradiente de f se escribe ∇f: es el vector de derivadas parciales. Cada símbolo nuevo se explica al aparecer, y en el glosario del final tienes los términos con su equivalente en inglés, útil para leer fuentes en ese idioma.

El código de ejemplo está en Python y es muy corto. Se usa solo como cuaderno de comprobación, con la biblioteca estándar, para que puedas repetir las cuentas sin instalar nada. No hace falta saber programar: basta con leer el resultado y compararlo con el tuyo. Y una última nota de ánimo: la optimización tiene fama de árida, pero casi todas sus ideas tienen una imagen geométrica sencilla. Si buscas esa imagen cuando algo no encaja, el camino se vuelve mucho más amable.

## Mapa del bloque

El bloque tiene veintiséis clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases: objetivo, restricciones, factibilidad, óptimo local, convexidad, programación lineal, dualidad, condiciones KKT, gradiente y sensibilidad. Es una primera vuelta completa por el tema, desde el planteamiento hasta la interpretación. La segunda fase, llamada profundización y transferencia, reúne dieciséis clases que vuelven sobre esas ideas con más detalle: geometría convexa, el símplex, los puntos interiores, la dualidad fuerte y débil, los algoritmos de descenso y de Newton, la optimización sin derivadas, las restricciones de igualdad, los varios objetivos, la estabilidad y la numérica.

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas significan «ayuda a entender a».

```mermaid
flowchart TD
  O[Objetivo] --> R[Restricciones]
  R --> F[Factibilidad]
  F --> OL[Óptimo local]
  OL --> C[Convexidad]
  C --> LP[Programación lineal]
  LP --> D[Dualidad]
  D --> K[KKT]
  OL --> G[Gradiente]
  G --> S[Sensibilidad]
  K --> S
  C --> CC[Conjuntos y funciones convexas]
  CC --> SG[Subgradientes y no diferenciable]
  LP --> LM[LP matricial]
  LM --> SX[Símplex]
  LM --> PI[Puntos interiores]
  D --> DD[Dualidad débil y fuerte]
  DD --> HC[Holgura complementaria]
  DD --> SL[Condiciones de Slater]
  G --> DG[Descenso de gradiente]
  DG --> NW[Newton y quasi-Newton]
  R --> RI[Restricciones de igualdad]
  S --> MO[Multiobjetivo y Pareto]
  S --> ES[Estabilidad]
  DD --> CE[Certificados numéricos]
  NW --> EC[Escalado y condicionamiento]
```

La primera figura es un mapa visual de las veintiséis clases en el orden en que se estudian. La parte de arriba, en ámbar, es el núcleo conceptual. La parte de abajo, en azul, es la profundización, que se lee en dos filas: primero la geometría, la programación lineal y la dualidad, y luego los algoritmos y los casos especiales. La flecha punteada indica que, al terminar una fila, se pasa a la siguiente.

![Mapa de las veintiséis clases del bloque en dos fases](../../assets/diagrams/B31/01-mapa-de-clases.svg)

Hay un detalle de numeración que conviene entender. Los números de las clases del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que los de la profundización avanzan de uno en uno (de C21 a C36). Es una herencia de cómo se numeraron las clases en el programa. No indica dificultad: lo que manda es la secuencia de estudio, que es la que sigue el mapa y la tabla de clases.

La segunda figura es la imagen que más usaremos en todo el bloque. Muestra un programa lineal de dos variables. El polígono azul es la región factible: todas las decisiones que cumplen las restricciones. Las rectas discontinuas son rectas de nivel del objetivo: puntos donde el objetivo vale lo mismo. A medida que el valor sube, la recta se desplaza hacia arriba y a la derecha. El último punto de la región que la recta alcanza antes de salirse es el óptimo, y aquí es un vértice, el punto (3, 1), donde el objetivo vale 11.

![Región factible de un programa lineal, rectas de nivel y vértice óptimo](../../assets/diagrams/B31/02-region-factible-y-optimo.svg)

Fíjate en la flecha morada. Es el gradiente del objetivo en el óptimo, un vector que apunta hacia donde el objetivo crece más deprisa. En el óptimo no se puede avanzar por la región en esa dirección, porque las paredes de la región lo impiden. Esa imagen, una flecha atrapada por paredes, es exactamente lo que más adelante se llamará condición KKT. Volveremos a ella varias veces.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B31-C01 — Objetivo](B31-C01.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C03 — Restricciones](B31-C03.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C05 — Factibilidad](B31-C05.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C07 — Óptimo local](B31-C07.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C09 — Convexidad](B31-C09.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C11 — Programación lineal](B31-C11.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C13 — Dualidad](B31-C13.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C15 — KKT](B31-C15.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C17 — Gradiente](B31-C17.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C19 — Sensibilidad](B31-C19.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C21 — Conjuntos convexos](B31-C21.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C22 — Funciones convexas y subgradientes](B31-C22.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C23 — Formulación matricial de LP](B31-C23.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C24 — Método simplex conceptual](B31-C24.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C25 — Puntos interiores](B31-C25.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C26 — Dualidad débil y fuerte](B31-C26.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C27 — Holgura complementaria](B31-C27.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C28 — Condiciones de Slater](B31-C28.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C29 — Descenso de gradiente y búsqueda de paso](B31-C29.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C30 — Newton y quasi-Newton](B31-C30.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C31 — Optimización no diferenciable](B31-C31.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C32 — Restricciones de igualdad](B31-C32.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C33 — Optimización multiobjetivo y Pareto](B31-C33.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C34 — Estabilidad de soluciones](B31-C34.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C35 — Certificados numéricos](B31-C35.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B31-C36 — Escalado y condicionamiento](B31-C36.md) | 📝 ficha (por desarrollar) | B03, B04 |
<!-- clases:fin -->


## Clase por clase

Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Ninguna de estas clases está desarrollada todavía: lo que sigue describe lo que se estudia en cada una, y la tabla de arriba muestra su estado real.

### B31-C01 — Objetivo

La pregunta es qué significa «lo mejor». Un objetivo es una función que convierte cada decisión en un número, y optimizar es hacer ese número lo más pequeño (minimizar) o lo más grande (maximizar) posible. Maximizar f equivale a minimizar menos f, así que basta con aprender una de las dos direcciones. Un ejemplo breve: si el beneficio de un taller es 3 por cada unidad del producto A y 2 por cada unidad del B, el objetivo es 3x + 2y. La clase insiste en que elegir el objetivo ya es una decisión importante: dos objetivos razonables pueden dar respuestas opuestas. Lo que suele costar es separar el objetivo de lo que «de verdad» se quiere, porque a veces solo medimos un sustituto. Conecta con Restricciones, que acotan qué decisiones valen, y con Optimización multiobjetivo y Pareto, donde hay varios objetivos a la vez.

### B31-C03 — Restricciones

Aquí se responde a qué decisiones están permitidas. Una restricción es una condición sobre las variables: una desigualdad, como que el peso total no supere cien kilos, o una igualdad, como que las proporciones sumen uno. Las restricciones recortan el espacio de decisiones y suelen ser lo que hace interesante al problema: sin ellas, muchos objetivos no tendrían óptimo. Un ejemplo: con x + y ≤ 4 se dice que el tiempo total entre dos tareas no pasa de cuatro horas. La clase distingue restricciones de desigualdad y de igualdad, lineales y no lineales, y explica por qué una restricción puede estar «activa» (se cumple con igualdad en la solución) o «inactiva». Cuesta olvidarse de las cotas de signo, como x ≥ 0, que también son restricciones. Conecta con Factibilidad y, más adelante, con KKT y Holgura complementaria.

### B31-C05 — Factibilidad

La pregunta es si existe alguna decisión que cumpla todas las restricciones a la vez. Un punto es factible si las cumple todas; el conjunto de todos esos puntos es la región factible. Puede ser vacía: si pides x ≥ 3 y a la vez x ≤ 2, no hay solución posible. También puede no estar acotada, y entonces un objetivo ambicioso puede crecer sin límite. La clase enseña a distinguir tres desenlaces: hay óptimo, el problema es infactible o el problema es no acotado. Un ejemplo útil es comprobar a mano si el punto (3, 1) cumple las cuatro restricciones del ejemplo del bloque. Lo que suele costar es entender que factible no significa bueno: solo significa permitido. Conecta con Óptimo local y con los métodos de símplex y puntos interiores, que primero deben encontrar un punto factible.

### B31-C07 — Óptimo local

Aquí se pregunta qué quiere decir que un punto sea el mejor. Un óptimo local es un punto factible que no se puede mejorar moviéndose un poco; un óptimo global es el mejor de toda la región. Imagina una cordillera: la cima de una colina cercana es un máximo local, y el pico más alto del mundo es el máximo global. Para un mínimo, piensa en valles. La clase explica que, en general, un método que solo mira alrededor puede quedarse atascado en un valle que no es el más profundo. Un ejemplo: una función con dos valles tiene dos mínimos locales y solo uno es global. Cuesta aceptar que «mi algoritmo dejó de mejorar» no prueba que sea global. Conecta con Convexidad, la propiedad que elimina el problema, y con Gradiente.

### B31-C09 — Convexidad

La pregunta es qué propiedad hace que un problema sea fácil de resolver con garantías. Un conjunto es convexo si el segmento entre dos puntos cualesquiera del conjunto queda dentro de él. Una función es convexa si el segmento entre dos puntos de su gráfica queda por encima de la gráfica; su forma recuerda a un cuenco. La gran noticia es que, en un problema convexo, todo óptimo local es global. Ejemplo: f(x) = x al cuadrado es convexa, y su único mínimo, en cero, es el mínimo de todos. Lo que suele costar es reconocer convexidad en un problema real y no confiar en la intuición visual. Conecta con Conjuntos convexos, con Funciones convexas y subgradientes y con Dualidad, que funciona especialmente bien en este mundo.

### B31-C11 — Programación lineal

Se estudia el caso más sencillo y más usado: objetivo lineal y restricciones lineales. La idea central es geométrica. La región factible es un poliedro, una figura con caras planas, y un objetivo lineal alcanza su óptimo en un vértice, siempre que el óptimo exista. Un ejemplo: maximizar 3x + 2y con x + y ≤ 4, x + 3y ≤ 7, x ≤ 3 y x, y ≥ 0 da el vértice (3, 1) con valor 11. La clase explica cómo formular problemas de mezclas, asignación y transporte como programas lineales. Cuesta convertir un enunciado en palabras en variables y desigualdades sin olvidar ninguna condición. Conecta con Formulación matricial de LP, con el método símplex y con Dualidad, porque todo programa lineal tiene otro programa gemelo.

### B31-C13 — Dualidad

La pregunta es si un problema de optimización puede mirarse desde otro lado y qué se gana con ello. A todo problema, llamado primal, se le asocia un problema dual con una variable por cada restricción. Esas variables miden cuánto «vale» cada restricción. La intuición es la de un mercado de recursos: si en vez de producir vendieras tus recursos, ¿a qué precios mínimos te compensaría? En el ejemplo del bloque, los precios son 2 para la restricción x + y ≤ 4, 0 para x + 3y ≤ 7 y 1 para x ≤ 3, y el valor del dual también es 11. Lo que cuesta es ver que el dual da una cota del primal. Conecta con Dualidad débil y fuerte, con Holgura complementaria y con KKT.

### B31-C15 — KKT

Se responde a cómo reconocer un óptimo cuando hay restricciones. Las condiciones de Karush, Kuhn y Tucker, abreviadas KKT, dicen que en el óptimo el gradiente del objetivo se compensa exactamente con los gradientes de las restricciones activas, ponderados por multiplicadores que no son negativos. Es la imagen de la flecha atrapada por las paredes. Ejemplo: minimizar (x − 2)² + (y − 1)² con x + y ≤ 2 da el punto (3/2, 1/2) y un multiplicador igual a 1. Lo que cuesta es recordar las cuatro piezas: factibilidad del primal, signo de los multiplicadores, holgura complementaria y gradiente compensado. Conecta con Restricciones de igualdad, con Holgura complementaria y con Condiciones de Slater, que dicen cuándo KKT es suficiente y necesario.

### B31-C17 — Gradiente

La pregunta es hacia dónde hay que moverse para mejorar. El gradiente de una función de varias variables es el vector con sus derivadas parciales, y apunta en la dirección de mayor crecimiento. Para minimizar, se camina en sentido contrario. Un ejemplo: para f(x, y) = x² + 3y², el gradiente en (1, 1) es (2, 6), así que el mejor movimiento local es hacia (−2, −6). La clase conecta el gradiente con las curvas de nivel, a las que siempre es perpendicular, y con la condición necesaria de óptimo sin restricciones: gradiente igual a cero. Cuesta recordar que el gradiente solo informa de lo local y que un punto con gradiente cero puede ser mínimo, máximo o punto de silla. Conecta con Descenso de gradiente y búsqueda de paso y con Sensibilidad.

### B31-C19 — Sensibilidad

Se pregunta cuánto cambia la solución cuando cambian los datos. Los datos de un problema, como los límites de las restricciones o los coeficientes del objetivo, casi nunca son exactos, así que interesa saber qué pasa si varían un poco. La idea central es que el multiplicador de una restricción es su precio sombra: cuánto mejora el objetivo por cada unidad extra de recurso, mientras no cambie el conjunto de restricciones activas. Ejemplo: subir de 4 a 4,2 el límite de x + y mejora el óptimo en 2 por 0,2, es decir, 0,4. Lo que cuesta es recordar que el precio solo vale dentro de un margen. Conecta con Dualidad, con Estabilidad de soluciones y con Escalado y condicionamiento.

### B31-C21 — Conjuntos convexos

Aquí se estudia la geometría de las regiones factibles. Un conjunto es convexo si contiene todos los segmentos que unen dos de sus puntos. Rectas, semiplanos, bolas y poliedros lo son; un anillo o una media luna, no. La clase muestra que la intersección de conjuntos convexos es convexa, y por eso las regiones definidas por muchas restricciones convexas siguen siendo convexas. Un ejemplo: la región del bloque es la intersección de cinco semiplanos. También se introduce la combinación convexa, un promedio ponderado con pesos no negativos que suman uno. Lo que cuesta es ver convexidad en espacios de muchas dimensiones donde no se puede dibujar. Conecta con Convexidad y con Funciones convexas y subgradientes.

### B31-C22 — Funciones convexas y subgradientes

Se responde a cómo reconocer y manejar funciones convexas, incluso cuando tienen picos. Una función es convexa si la región por encima de su gráfica es un conjunto convexo. Si es derivable, su gráfica queda siempre por encima de cualquier tangente. Cuando no es derivable, como el valor absoluto en cero, aparece el subgradiente: la pendiente de cualquier recta que toca la gráfica y se queda por debajo. Ejemplo: para el valor absoluto, en cero cualquier pendiente entre −1 y 1 es un subgradiente. La clase da criterios sencillos de convexidad, como la segunda derivada no negativa. Cuesta aceptar que en un punto haya muchos subgradientes a la vez. Conecta con Optimización no diferenciable y con Convexidad.

### B31-C23 — Formulación matricial de LP

La pregunta es cómo escribir un programa lineal de forma compacta para que cualquier método lo reconozca. La forma habitual es: minimizar c·x con A x ≤ b y x ≥ 0, donde c es el vector de costes, A la matriz de coeficientes y b el vector de límites. Cada fila de A es una restricción. Ejemplo: en el problema del bloque, A tiene filas (1, 1), (1, 3) y (1, 0), y b vale (4, 7, 3). La clase muestra cómo pasar de desigualdades a igualdades añadiendo variables de holgura, que miden lo que sobra en cada restricción. Lo que cuesta es llevar los signos al convertir un máximo en un mínimo. Conecta con Programación lineal y con el símplex, que trabaja justo con esa forma.

### B31-C24 — Método simplex conceptual

Se explica cómo recorrer los vértices de una región factible para encontrar el mejor. La idea es sencilla: se parte de un vértice, se mira por qué arista mejora el objetivo y se avanza hasta el vértice vecino; cuando ninguna arista mejora, se ha llegado al óptimo. En el ejemplo del bloque, desde el origen se puede ir a (3, 0) con valor 9 y de ahí a (3, 1) con valor 11, donde ninguna arista mejora. La clase es conceptual: no pide mecanizar las tablas, sino entender por qué funciona y por qué casi siempre es rápido. Cuesta aceptar que, en casos patológicos, puede tardar mucho. Conecta con Formulación matricial, con Puntos interiores como alternativa y con Dualidad.

### B31-C25 — Puntos interiores

La pregunta es si se puede llegar al óptimo sin caminar por el borde. Los métodos de puntos interiores avanzan por dentro de la región factible, siguiendo una trayectoria que se acerca al óptimo evitando las paredes mediante una función barrera: un término que crece mucho cerca de la frontera. Es como caminar por el centro de un pasillo en lugar de rozar las paredes. La clase explica la idea sin entrar en demostraciones de complejidad y la compara con el símplex: pasos más caros pero muy pocos. Un ejemplo es la barrera logarítmica, que castiga acercarse a una restricción. Cuesta entender el papel de un parámetro que se va reduciendo. Conecta con Programación lineal, con Newton y con Dualidad.

### B31-C26 — Dualidad débil y fuerte

Se precisa qué garantiza la dualidad. La dualidad débil dice que cualquier valor del dual es una cota del valor del primal: para un problema de mínimo, el dual nunca supera al primal. La dualidad fuerte dice que, bajo ciertas condiciones, los dos valores coinciden. Ejemplo: en el bloque, cualquier plan factible da un valor menor o igual que 11 y cualquier precio factible da un valor mayor o igual que 11; como se alcanzan los dos, 11 es el valor óptimo. La diferencia entre ambos valores se llama brecha de dualidad. Cuesta separar lo que se cumple siempre (la débil) de lo que exige condiciones (la fuerte). Conecta con Condiciones de Slater, con Holgura complementaria y con Certificados numéricos.

### B31-C27 — Holgura complementaria

La pregunta es cómo se relacionan primal y dual en el óptimo. La holgura complementaria dice que, para cada restricción, o está activa o su multiplicador vale cero; no pueden sobrar ambas cosas a la vez. Dicho con el mercado de recursos: un recurso que sobra no tiene precio. Ejemplo: en el óptimo (3, 1), la restricción x + 3y ≤ 7 vale 6, es decir, sobra una unidad, y su multiplicador es 0. Esta condición permite reconstruir la solución de uno desde la del otro. Cuesta recordar que «o lo uno o lo otro» admite que ambos sean cero, el caso degenerado. Conecta con KKT, con Dualidad débil y fuerte y con Sensibilidad.

### B31-C28 — Condiciones de Slater

Se responde a cuándo se puede confiar en que no hay brecha de dualidad en un problema convexo. La condición de Slater pide que exista un punto estrictamente factible: uno que cumpla todas las desigualdades con holgura, sin rozar ninguna. Si existe, la dualidad fuerte se cumple y KKT es necesaria y suficiente. Ejemplo: la región x + y ≤ 4 con x ≥ 0 tiene el punto (1, 1), con holgura en todas, así que se cumple. En cambio, una región reducida a una sola recta no tiene punto estricto. La clase advierte de que es una condición suficiente, no necesaria. Cuesta distinguirla de otras condiciones de regularidad. Conecta con Dualidad débil y fuerte y con KKT.

### B31-C29 — Descenso de gradiente y búsqueda de paso

La pregunta es cómo convertir la idea del gradiente en un algoritmo. El descenso de gradiente repite un paso: nuevo punto igual al punto actual menos un tamaño de paso por el gradiente. Si el paso es muy grande, se pasa de largo y puede divergir; si es muy pequeño, avanza con desesperante lentitud. La búsqueda de paso elige ese tamaño en cada iteración, por ejemplo reduciéndolo hasta lograr una mejora suficiente. Ejemplo: en f(x, y) = (10(x − 1)² + (y − 1)²)/2 un paso de 0,1 converge, pero uno de 0,21 diverge. Cuesta entender por qué la forma del valle importa tanto. Conecta con Gradiente, con Newton y con Escalado y condicionamiento.

### B31-C30 — Newton y quasi-Newton

Se responde a cómo ir más rápido usando la curvatura. El método de Newton aproxima la función por una parábola con la derivada segunda, la matriz hessiana en varias variables, y salta al mínimo de esa parábola. Converge muy deprisa cerca de la solución, pero cada paso resuelve un sistema lineal. Los métodos quasi-Newton, como BFGS, evitan calcular el hessiano estimándolo con los gradientes ya vistos. Ejemplo: el método de Newton para la raíz de x al cubo menos 1 empezando en 2 llega a 1,0000000124 en cinco pasos. Cuesta aceptar que lejos del óptimo puede comportarse mal. Conecta con Descenso de gradiente, con Puntos interiores y con Escalado y condicionamiento.

### B31-C31 — Optimización no diferenciable

La pregunta es qué hacer cuando la función tiene picos y no existe el gradiente. Aparece en problemas con valores absolutos, máximos o penalizaciones que suman valores absolutos (la llamada norma uno). La clase presenta el método del subgradiente, que sustituye el gradiente por un subgradiente, y explica por qué exige pasos decrecientes y converge más despacio. También menciona reformulaciones: un valor absoluto puede escribirse con variables auxiliares y restricciones lineales, de modo que el problema vuelve al mundo diferenciable. Ejemplo: minimizar el valor absoluto de x − 3 se resuelve mirando el signo de x − 3. Cuesta ver que un subgradiente no siempre da dirección de descenso. Conecta con Funciones convexas y subgradientes y con Programación lineal.

### B31-C32 — Restricciones de igualdad

Aquí se estudia qué cambia cuando las restricciones son igualdades. Una igualdad obliga a moverse sobre una curva o superficie, no dentro de una región. La técnica central es el multiplicador de Lagrange: en el óptimo, el gradiente del objetivo es paralelo al de la restricción. Ejemplo: minimizar x² + y² con x + y = 2 da (1, 1) con multiplicador 2, porque el gradiente (2, 2) es el multiplicador por (1, 1). A diferencia de las desigualdades, el multiplicador de una igualdad puede tener cualquier signo. Cuesta olvidar ese detalle. Conecta con KKT, que unifica ambos casos, y con Newton, que resuelve el sistema de condiciones.

### B31-C33 — Optimización multiobjetivo y Pareto

La pregunta es qué significa «lo mejor» cuando hay varios objetivos que chocan. Una decisión domina a otra si es al menos tan buena en todos los objetivos y estrictamente mejor en alguno. Las decisiones que nadie domina forman el frente de Pareto. Ejemplo con dos costes a minimizar y seis opciones ficticias: A(2, 9), B(4, 6), C(5, 7), D(7, 3), E(9, 4) y F(10, 1); C está dominada por B y E por D, así que el frente lo forman A, B, D y F. Elegir un punto del frente exige un criterio extra, como unos pesos. Cuesta aceptar que no hay una solución objetivamente mejor. Conecta con Objetivo y con Sensibilidad.

### B31-C34 — Estabilidad de soluciones

Se responde a si una solución sobrevive a pequeños cambios en los datos. Una solución es estable si al perturbar un poco el problema su óptimo se mueve poco. En la práctica importa mucho: los datos tienen error de medida. La clase distingue estabilidad del valor óptimo, que suele ser buena, y estabilidad del punto óptimo, que puede ser frágil. Ejemplo: si dos opciones tienen costes casi iguales, un cambio minúsculo salta de una a otra aunque el valor apenas cambie. Cuesta separar ambas ideas. Conecta con Sensibilidad, con Escalado y condicionamiento y con Certificados numéricos.

### B31-C35 — Certificados numéricos

La pregunta es cómo demostrar, con números que cualquiera pueda comprobar, que una solución es buena. Un certificado es un dato que acompaña a la solución y permite verificarla sin repetir la búsqueda. Para un programa lineal, un plan factible más un precio dual factible con el mismo valor demuestran el óptimo: en el ejemplo, un plan de valor 11 y unos precios de valor 11. Con tolerancias numéricas se mide la brecha y los residuos de KKT. Cuesta fijar tolerancias razonables, porque con aritmética de coma flotante nada es exacto. Conecta con Dualidad débil y fuerte, con KKT y con Escalado y condicionamiento.

### B31-C36 — Escalado y condicionamiento

Se responde a por qué un problema bien planteado puede resolverse mal. El condicionamiento mide cuánto se amplifican los errores; el número de condición de una matriz es el cociente entre su mayor y su menor valor propio, si es simétrica y definida positiva. Un valle muy alargado, con número de condición alto, hace lentísimo el descenso de gradiente. El escalado cambia las unidades de las variables para que el problema sea más equilibrado. Ejemplo: con valores propios 100 y 1, el descenso con paso 0,01 necesita unas 1.000 iteraciones para acercarse bien. Cuesta aceptar que cambiar de unidades cambie un algoritmo. Conecta con Descenso de gradiente, Newton y Certificados numéricos.

## Conceptos clave paso a paso

### Un problema tiene tres piezas

Todo problema de optimización se escribe con tres piezas. Las variables de decisión son lo que podemos elegir. La función objetivo es el número que queremos minimizar o maximizar. Las restricciones son las condiciones que las variables deben cumplir. En forma compacta se escribe: minimizar f(x) sujeto a g(x) ≤ 0 y h(x) = 0. Aquí x es la lista de variables, f es el objetivo, cada g es una restricción de desigualdad y cada h es una de igualdad.

Escribir las tres piezas por separado evita muchos errores. Un enunciado en palabras suele mezclarlas. «Quiero producir lo más posible sin pasarme de horas» contiene un objetivo (producir) y una restricción (horas). Separarlas obliga a decidir qué se mide, en qué unidades y con qué límites. Una buena formulación se reconoce porque cualquier persona puede leerla sin preguntar qué quería decir cada símbolo.

### Factible, óptimo y los tres desenlaces

Un punto es factible si cumple todas las restricciones. Un punto factible es óptimo si ningún otro factible mejora el objetivo. Al resolver un problema pueden pasar tres cosas. Puede haber óptimo, con un valor concreto. Puede ser infactible, porque las restricciones se contradicen. O puede ser no acotado, porque se puede mejorar sin fin. Un buen resolvedor informa de cuál de los tres casos se da, y un buen estudiante pregunta siempre cuál es antes de interpretar un número.

Hay otro matiz: el óptimo puede no ser único. Si el objetivo es paralelo a una cara de la región, todos los puntos de esa cara empatan. Esto no es un fallo; es una libertad que conviene aprovechar, por ejemplo eligiendo entre ellos el más sencillo de poner en práctica.

### Óptimo local y óptimo global

Un óptimo local es el mejor en un entorno pequeño. Un óptimo global es el mejor de todos. La analogía de las montañas sirve, pero tiene un límite: en el paisaje real vemos las cumbres lejanas, mientras que un algoritmo solo conoce el terreno que pisa y sus alrededores inmediatos. Por eso un algoritmo local puede detenerse en una cima modesta sin saber que hay otra más alta.

La buena noticia es que, en ciertos problemas, esa distinción desaparece. Son los problemas convexos, y por eso el bloque les dedica tanto espacio.

### Convexidad: la propiedad que lo simplifica todo

Un conjunto es convexo si, al unir dos puntos suyos con un segmento, todo el segmento queda dentro. Una función es convexa si su gráfica nunca queda por encima del segmento que une dos de sus puntos, como un cuenco. Matemáticamente, f es convexa si f(t·a + (1 − t)·b) ≤ t·f(a) + (1 − t)·f(b) para todo t entre 0 y 1. Aquí a y b son dos puntos y t es un peso: con t = 1 estamos en a, con t = 0 en b, y con valores intermedios recorremos el segmento.

Un problema es convexo si minimiza una función convexa sobre un conjunto convexo. Para esos problemas vale una propiedad enorme: cualquier óptimo local es global. La razón intuitiva es esta. Si hubiera un punto local que no fuera global, el segmento hacia otro punto mejor saldría hacia abajo desde el primero, y entonces el primero no sería local. Contradicción. Cuando una función no es convexa, esa cuenta falla.

La convexidad se comprueba de varias formas. Si f es dos veces derivable, basta con que la segunda derivada sea no negativa; en varias variables, con que el hessiano, la matriz de segundas derivadas, sea semidefinido positivo. Las sumas de funciones convexas son convexas. Un máximo de funciones convexas es convexo. Con esas reglas se reconocen muchas funciones sin hacer cuentas largas.

### Programación lineal: la geometría de los vértices

En un programa lineal todo es recto. El objetivo es c·x, una combinación lineal de las variables, y cada restricción es un semiplano. La región factible es un poliedro. Las rectas de nivel del objetivo son paralelas entre sí, y si desplazas una de ellas en el sentido de mejora, deja de tocar la región justo en un vértice, o a lo largo de una arista si hay empate. Por eso basta con mirar los vértices.

Esa observación da dos caminos. Uno es el símplex, que salta de vértice en vértice mejorando. El otro son los puntos interiores, que se acercan desde dentro. Ambos resuelven el mismo problema, y ambos pueden tratar millones de variables en la práctica con software adecuado. Aquí interesa la idea, no la mecánica.

Para llevar un problema a un programa, se escribe en forma matricial: minimizar c·x con A·x ≤ b y x ≥ 0. Las variables de holgura s convierten cada desigualdad en igualdad: A·x + s = b con s ≥ 0. Una variable de holgura vale cero si la restricción está activa y es positiva si sobra margen.

### Dualidad: el problema gemelo

Todo programa lineal tiene un gemelo. Si el primal es maximizar c·x con A·x ≤ b y x ≥ 0, el dual es minimizar b·y con Aᵗ·y ≥ c y y ≥ 0. Aquí y es un vector de precios, uno por restricción, y Aᵗ es la matriz traspuesta, la que se obtiene cambiando filas por columnas. La lectura económica es útil: el dual busca los precios más bajos de los recursos tales que ninguna actividad resulte rentable sin pagar el coste de lo que consume.

Dos hechos organizan la teoría. La dualidad débil dice que cualquier plan factible del primal vale como mucho lo que cualquier precio factible del dual. Es una desigualdad que se cumple siempre y se demuestra en pocas líneas. La dualidad fuerte dice que, si ambos son factibles en un programa lineal, los valores óptimos coinciden. Para problemas convexos más generales, la fuerte exige una condición de regularidad, como la de Slater.

### KKT: la condición del óptimo con restricciones

Sin restricciones, un mínimo exige gradiente cero: no hay dirección en la que bajar. Con restricciones, el gradiente puede no ser cero, pero no debe poder aprovecharse. Las condiciones KKT lo expresan así. Primero, el punto cumple las restricciones. Segundo, existen multiplicadores no negativos, uno por cada desigualdad, y libres, uno por cada igualdad. Tercero, el gradiente del objetivo más la suma de multiplicadores por gradientes de restricciones vale cero. Cuarto, cada multiplicador de desigualdad es cero si su restricción tiene holgura: es la holgura complementaria.

La lectura geométrica es una balanza de fuerzas. El objetivo «empuja» hacia donde mejora. Las paredes activas empujan de vuelta. En el óptimo, las fuerzas se compensan. Los multiplicadores son las intensidades de esos empujes, y por eso funcionan como precios sombra.

### Gradiente, descenso y tamaño de paso

El gradiente ∇f(x) apunta hacia donde f crece más deprisa. El descenso de gradiente da pasos en sentido contrario: x nuevo es x menos t por ∇f(x), donde t es el tamaño de paso. Si f es cuadrática con hessiano de valores propios entre m y L, un paso t = 1/L garantiza descenso, y la convergencia es más lenta cuanto mayor es L/m. Ese cociente es el número de condición y es el protagonista de la última clase del bloque.

La búsqueda de paso evita elegir t a ciegas. La idea más usada es retroceder: se prueba un paso, y si no hay mejora suficiente se reduce a la mitad, hasta lograrla. Así se garantiza que cada iteración mejora el objetivo.

### Newton y quasi-Newton

El gradiente solo usa la pendiente. Newton usa también la curvatura. En una variable, aproxima f por una parábola y salta a su vértice, con la regla x nuevo igual a x menos f′(x) dividido por f″(x). En varias variables, se resuelve H·d = −∇f, donde H es el hessiano y d es la dirección del paso. Cerca del óptimo, el número de cifras correctas suele duplicarse en cada iteración, un comportamiento llamado convergencia cuadrática.

El precio es calcular y resolver con H. Los métodos quasi-Newton construyen una aproximación de la curvatura a partir de los cambios del gradiente entre iteraciones. Pierden algo de velocidad, pero cada paso es mucho más barato.

### Cuando no hay derivadas: subgradientes

Una función convexa con picos, como el valor absoluto, no tiene derivada en el pico. Un subgradiente en un punto es la pendiente de una recta que pasa por ese punto y deja la función por encima. En un punto liso hay un solo subgradiente, la derivada. En un pico hay un intervalo entero de ellos. Un punto es mínimo de una función convexa exactamente cuando el cero es un subgradiente. Esa regla generaliza «derivada cero» y permite razonar sobre funciones con esquinas.

### Sensibilidad, estabilidad y varios objetivos

Los datos reales tienen error, así que importa qué ocurre al perturbarlos. El precio sombra responde a la pregunta local: cuánto mejora el óptimo si relajo una restricción un poco. La estabilidad responde a una más fina: si el punto óptimo se mueve poco. Y cuando hay varios objetivos, el óptimo único se sustituye por el frente de Pareto, el conjunto de decisiones que no pueden mejorar un objetivo sin empeorar otro. Elegir dentro del frente es una decisión de valores, no de matemáticas.

### Certificados y números en el ordenador

Un certificado es una prueba breve que se comprueba rápido. Para un programa lineal, el plan junto con el precio dual con igual valor demuestran el óptimo. Para un problema convexo, la brecha entre un valor primal y uno dual acota cuánto puede mejorar aún el objetivo. En la práctica, el ordenador trabaja con aritmética de coma flotante, así que cada igualdad se verifica con una tolerancia, y el resultado depende del escalado: variables medidas en unidades muy distintas dan matrices mal condicionadas y números poco fiables.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron ejecutando el código que se muestra. Sigue cada paso con lápiz y papel y compara al final. Todos los datos son ficticios.

### Ejemplo 1: un programa lineal, su óptimo y su dual

Un pequeño taller fabrica dos productos, x unidades del primero e y del segundo. Cada unidad aporta 3 y 2 unidades de beneficio. Se dispone de 4 horas de montaje (x + y ≤ 4), 7 horas de acabado (x + 3y ≤ 7) y la pieza clave limita el primer producto a 3 unidades (x ≤ 3). Además, x e y no son negativos.

Paso 1: dibujar la región. Los cinco vértices son (0, 0), (3, 0), (3, 1), (5/2, 3/2) y (0, 7/3). Paso 2: evaluar el objetivo 3x + 2y en cada uno: 0, 9, 11, 21/2 y 14/3. Paso 3: elegir el mayor, que es 11 en (3, 1). Comprueba la factibilidad: 3 + 1 = 4 cumple con igualdad la primera restricción, 3 + 3 = 6 sobra una unidad en la segunda, y 3 cumple con igualdad la tercera.

Paso 4: el dual. Las restricciones activas son la primera y la tercera, así que los precios de la segunda restricción son cero. Hay que cumplir que a + c = 3 por la variable x y a = 2 por la variable y, con a el precio de la primera restricción y c el de la tercera. Resulta a = 2 y c = 1. El valor dual es 4·2 + 7·0 + 3·1 = 11, igual que el primal. Eso es un certificado: dos números iguales, uno desde cada lado.

```python
from itertools import combinations
from fractions import Fraction as F
cons = [(1, 1, 4), (1, 3, 7), (1, 0, 3), (-1, 0, 0), (0, -1, 0)]
best = None
for (a, b, c), (d, e, f) in combinations(cons, 2):
    det = a * e - b * d
    if det == 0:
        continue
    x, y = F(c * e - b * f, det), F(a * f - c * d, det)
    if all(p * x + q * y <= r for p, q, r in cons):
        v = 3 * x + 2 * y
        if best is None or v > best[2]:
            best = (x, y, v)
print(best)  # (Fraction(3, 1), Fraction(1, 1), Fraction(11, 1))
```

El programa recorre todas las parejas de restricciones, calcula su cruce, descarta los puntos no factibles y se queda con el mejor valor. Imprime el vértice (3, 1) con valor 11.

### Ejemplo 2: el precio sombra y su margen de validez

Seguimos con el taller. ¿Cuánto vale una hora extra de montaje? El precio dual de esa restricción es 2, así que cada hora extra debería aportar 2 de beneficio. Comprobémoslo. Con 4,2 horas, el punto sigue en x = 3 y sube a y = 1,2. La segunda restricción pasa a 3 + 3,6 = 6,6, que aún cabe en 7. El beneficio es 9 + 2,4 = 11,4: sube 0,4 por 0,2 horas, es decir, 2 por hora.

¿Hasta dónde vale ese precio? La segunda restricción se alcanza cuando 3 + 3y = 7, es decir, y = 4/3. Eso ocurre con 13/3 horas de montaje, unas 4,3333. A partir de ahí, la restricción de acabado manda, y con 5 horas el beneficio es 35/3, unos 11,6667, igual que con 13/3. El precio sombra baja a cero. Lección: el multiplicador sirve para pequeños cambios, no para cualquier cambio.

```python
def valor(b1):
    y = min(b1 - 3, (7 - 3) / 3)
    return 9 + 2 * y
for b1 in (4, 4.2, 13 / 3, 5):
    print(round(b1, 4), round(valor(b1), 4))
# 4 11.0 | 4.2 11.4 | 4.3333 11.6667 | 5 11.6667
```

### Ejemplo 3: el tamaño de paso decide si el descenso converge

Tomamos f(x, y) = (10(x − 1)² + (y − 1)²)/2, un valle cuyo mínimo está en (1, 1). Su gradiente es (10(x − 1), (y − 1)). Partimos de (0, 0).

Con paso 0,1, la coordenada x se corrige entera en el primer paso: 0 − 0,1·10·(−1) = 1. La coordenada y mejora un diez por ciento del error cada vez: tras 30 iteraciones queda en 0,9576, a distancia 0,0424 del óptimo, que coincide con 0,9 elevado a 30. Con paso 0,21, el factor en x es 1 − 0,21·10 = −1,1, de módulo mayor que uno, así que el error crece: tras 10 iteraciones x vale −1,5937 y el punto se aleja.

La lección es doble. Existe un límite de paso, aquí 2 dividido por 10, es decir 0,2, a partir del cual la dirección de mayor curvatura diverge. Y la dirección de menor curvatura, la de y, limita la velocidad aunque la otra ya esté resuelta.

```python
lam = (10, 1)
def descenso(paso, n):
    x = [0.0, 0.0]
    for _ in range(n):
        x = [x[i] - paso * lam[i] * (x[i] - 1) for i in range(2)]
    return x
print(descenso(0.1, 30))   # [1.0, 0.9576...]
print(descenso(0.21, 10))  # [-1.5937..., 0.9053...]
```

### Ejemplo 4: KKT en un problema con una restricción

Minimizar (x − 2)² + (y − 1)² con x + y ≤ 2. El punto libre, (2, 1), tiene x + y = 3 y viola la restricción, así que el óptimo está en la frontera x + y = 2. El gradiente del objetivo es (2(x − 2), 2(y − 1)) y el de la restricción es (1, 1). KKT pide que el primero sea menos λ por el segundo, con λ ≥ 0. Con y = 2 − x, las dos componentes dan 2(x − 2) = −λ y 2(1 − x) = −λ, luego x − 2 = 1 − x y x = 3/2. Entonces y = 1/2 y λ = 1. El valor es 0,25 + 0,25 = 0,5.

El dual lo confirma. Para un multiplicador l ≥ 0, el mínimo del lagrangiano se alcanza en x = 2 − l/2 e y = 1 − l/2, y vale l − l²/2. Con l = 0 da 0, con l = 1 da 0,5, con l = 2 da 0. El máximo es 0,5, igual al primal: la brecha es cero.

### Ejemplo 5: el método de Newton y el frente de Pareto

Para resolver x³ = 1 con Newton partimos de x = 2 y aplicamos x nuevo igual a x menos (x³ − 1) dividido por 3x². Salen 1,4167; 1,1105; 1,0106; 1,0001; 1,0000000124. Cada iteración corrige el error aproximadamente como el cuadrado del anterior, y por eso el número de decimales correctos se dobla.

Para el frente de Pareto, seis opciones ficticias con dos costes por minimizar: A(2, 9), B(4, 6), C(5, 7), D(7, 3), E(9, 4) y F(10, 1). C está dominada por B, porque 4 ≤ 5 y 6 ≤ 7; E está dominada por D, porque 7 ≤ 9 y 3 ≤ 4. El frente es A, B, D y F. Si damos peso 0,2 al primer coste y 0,8 al segundo, la mejor combinación es F, con 2,8; con pesos iguales, B y D empatan con 5,0. Los pesos no descubren una verdad: expresan una preferencia.

```python
puntos = {"A": (2, 9), "B": (4, 6), "C": (5, 7), "D": (7, 3), "E": (9, 4), "F": (10, 1)}
domina = lambda p, q: all(a <= b for a, b in zip(p, q)) and p != q
print([k for k, q in puntos.items() if not any(domina(p, q) for p in puntos.values())])
# ['A', 'B', 'D', 'F']
```

## Errores frecuentes y malentendidos

El primer error es creer que factible significa bueno. Un punto factible solo cumple las reglas. El óptimo es el mejor entre los factibles, y encontrar uno factible puede ser ya un trabajo serio.

El segundo es confundir mínimo local con mínimo global. Que un algoritmo deje de mejorar no prueba que haya llegado al mejor punto, salvo que el problema sea convexo. En otro caso, conviene probar varios puntos de partida o usar un método global.

El tercero es olvidar las cotas de signo. Una restricción como x ≥ 0 cambia la región factible y el óptimo tanto como cualquier otra, pero se omite con facilidad porque «va de suyo».

El cuarto es maximizar con las fórmulas de minimizar sin cambiar los signos. Maximizar f es minimizar menos f, y los multiplicadores y las condiciones KKT cambian de signo con la convención. Conviene fijar una convención y mantenerla.

El quinto es pensar que gradiente cero basta para ser mínimo. También lo tienen los máximos y los puntos de silla. Solo con convexidad es suficiente.

El sexto es creer que la dualidad fuerte se cumple siempre. La débil sí; la fuerte necesita condiciones, como la de Slater. Sin ellas puede haber brecha.

El séptimo es leer el precio sombra como una verdad global. Vale para cambios pequeños. Al cruzar un punto de cambio, el precio salta, como vimos en el ejemplo 2.

El octavo es elegir el paso del descenso por intuición. Un paso grande diverge y uno pequeño hace perder tiempo. Una búsqueda de paso o una cota basada en la curvatura evita ambos extremos.

El noveno es ignorar las unidades. Variables en kilómetros y en milímetros en el mismo problema crean un mal condicionamiento. Reescalar es barato y a veces decide si el algoritmo funciona.

El décimo es tomar el resultado de un ordenador por exacto. Con coma flotante, una igualdad se cumple con tolerancia, y un certificado debe indicar qué tolerancia se usó.

El undécimo es pensar que optimizar elimina el juicio. El modelo decide qué se mide y qué se ignora. Si el objetivo es un mal sustituto de lo que importa, la mejor solución del modelo puede ser una mala decisión en la realidad.

## Glosario bilingüe

- **Optimización / optimization**: elegir la mejor decisión según un objetivo y unas restricciones.
- **Función objetivo / objective function**: la cantidad que se minimiza o maximiza.
- **Variable de decisión / decision variable**: lo que se puede elegir.
- **Restricción / constraint**: condición que deben cumplir las variables.
- **Factibilidad / feasibility**: cumplir todas las restricciones.
- **Región factible / feasible region**: conjunto de puntos factibles.
- **Óptimo local y global / local and global optimum**: el mejor en un entorno o en toda la región.
- **Convexidad / convexity**: propiedad de conjuntos y funciones que garantiza que lo local es global.
- **Programa lineal / linear program**: objetivo y restricciones lineales.
- **Vértice / vertex**: esquina de un poliedro.
- **Símplex / simplex method**: recorrido de vértices mejorando el objetivo.
- **Puntos interiores / interior-point methods**: métodos que avanzan por dentro de la región.
- **Dualidad / duality**: problema gemelo asociado a un problema primal.
- **Brecha de dualidad / duality gap**: diferencia entre valor primal y dual.
- **Condiciones KKT / KKT conditions**: condiciones de optimalidad con restricciones.
- **Multiplicador de Lagrange / Lagrange multiplier**: peso asociado a una restricción.
- **Holgura complementaria / complementary slackness**: o la restricción está activa o su multiplicador es cero.
- **Gradiente / gradient**: vector de derivadas parciales.
- **Hessiano / Hessian**: matriz de segundas derivadas.
- **Subgradiente / subgradient**: generalización del gradiente para funciones con picos.
- **Precio sombra / shadow price**: mejora del objetivo por unidad extra de recurso.
- **Frente de Pareto / Pareto front**: decisiones no dominadas.
- **Número de condición / condition number**: medida de cuánto se amplifican los errores.
- **Certificado de optimalidad / optimality certificate**: prueba comprobable de que una solución es óptima o casi.

## Al terminar podrás

- Formular un problema en palabras como variables, objetivo y restricciones, sin dejar huecos.
- Decidir si un problema es factible, no acotado o tiene óptimo, y justificarlo.
- Distinguir óptimo local de global y saber cuándo la convexidad los iguala.
- Resolver a mano programas lineales de dos variables con el método geométrico.
- Escribir el dual de un programa lineal simple e interpretar sus precios.
- Comprobar las condiciones KKT en un caso pequeño.
- Explicar con ejemplos por qué el tamaño de paso y el condicionamiento afectan al descenso de gradiente.
- Describir qué añade el método de Newton y qué ahorran los quasi-Newton.
- Reconocer cuándo hay que usar subgradientes y qué cambia.
- Identificar el frente de Pareto en un conjunto de opciones.
- Leer un certificado numérico e interpretar su tolerancia.

## El hilo entre las clases

Se puede contar el bloque como una conversación en cuatro actos. En el primero, Objetivo, Restricciones y Factibilidad fijan el lenguaje: qué se pide y qué se permite. En el segundo, Óptimo local y Convexidad responden a cuándo una solución es de fiar. En el tercero llega el motor teórico: Programación lineal, Dualidad, KKT y Sensibilidad ofrecen condiciones y precios que se pueden comprobar. En el cuarto, la profundización añade algoritmos y garantías: el símplex y los puntos interiores para lo lineal, el descenso y Newton para lo suave, los subgradientes para lo anguloso, y los certificados y el condicionamiento para saber qué creer de lo que sale del ordenador.

Hay hilos que cruzan todo ello. Uno es el gradiente, presente en la intuición, en KKT, en el descenso y en Newton. Otro es la convexidad, que reaparece en conjuntos, en funciones, en dualidad y en las condiciones de Slater. Un tercero es la restricción activa, que une geometría, multiplicadores, holgura complementaria y sensibilidad. Cuando una clase te parezca aislada, busca cuál de estos hilos la conecta con las demás.

## Debates abiertos y límites

La optimización clásica supone que los datos son exactos y que el modelo representa bien la realidad. Ninguna de las dos cosas es cierta del todo. Cuando los datos son inciertos, hacen falta la optimización estocástica o la robusta, que quedan fuera de este bloque. Cuando el modelo simplifica demasiado, el mejor punto del modelo puede no ser el mejor de la realidad.

Otro límite es la escala. Hay problemas convexos enormes que se resuelven bien y problemas no convexos pequeños que son muy difíciles. La frontera práctica no depende del tamaño, sino de la estructura. Por eso se insiste tanto en reconocer convexidad.

También hay debates sobre qué algoritmo conviene. El símplex y los puntos interiores compiten desde hace décadas y cada uno gana según el problema. Entre el descenso de gradiente y los quasi-Newton, la elección depende del coste de cada iteración y del tamaño del problema. No hay respuesta universal, y es sano desconfiar de quien la ofrece.

Por último, optimizar plantea cuestiones de valores. Elegir un objetivo es decidir qué cuenta. En problemas con varios objetivos, un punto del frente de Pareto es mejor que otro solo según unos pesos que alguien eligió. Ese es un límite que ninguna matemática elimina. Este bloque no ofrece asesoría de inversión ni de decisiones personales: los casos son didácticos y ficticios. Y recuerda que ni la inteligencia artificial ni la computación cuántica convierten en predecibles los sorteos genuinamente aleatorios.

## Cómo estudiar el bloque

Empieza por la primera fase y lee las clases en orden. Para cada una, escribe en una frase qué pregunta responde. Si no puedes, vuelve a leerla antes de seguir.

Dibuja siempre que puedas. Con dos variables, representa la región, las rectas de nivel y el gradiente. Con una variable, la gráfica y la tangente. Una imagen correcta evita muchos errores de signo.

Resuelve cada ejemplo a mano antes de mirar la solución, y luego repítelo con código. Cambia un dato y predice el efecto antes de ejecutar: subir un límite, cambiar un coeficiente, alargar el valle. Ese ejercicio de predecir y comprobar es la mejor práctica de sensibilidad.

Alterna formulación y resolución. Un día, convierte tres enunciados en palabras en problemas formales. Otro día, resuelve problemas ya formulados. Muchos errores nacen en la frontera entre ambos.

Usa los certificados como hábito. Cada vez que obtengas una solución, pregúntate cómo podría demostrarla a otra persona. En lineal, con plan y precios. En convexo, con la brecha. En general, con residuos pequeños y tolerancias dichas en voz alta.

Reserva una sesión de repaso al final para los errores frecuentes. Léelos uno a uno e inventa un contraejemplo propio para cada uno. Si puedes fabricar el error a propósito, es que has entendido por qué ocurre.

Por último, usa la autoevaluación del bloque sin mirar las respuestas. Corrige después y anota las preguntas falladas. Repite esas preguntas días más tarde. La repetición espaciada funciona mejor que la relectura seguida.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas estas condiciones. Sabes formular un problema nuevo con sus tres piezas. Sabes resolver y justificar un programa lineal de dos variables y escribir su dual. Sabes comprobar KKT en un caso pequeño y explicar qué significa cada pieza. Puedes explicar por qué el paso o el condicionamiento arruinan un descenso. Sabes distinguir un óptimo local de uno global y decir cuándo coinciden. Y puedes acompañar cualquier solución con un certificado y una tolerancia.

Hay además una condición de honestidad sobre el programa. Todas las clases de este bloque son fichas por desarrollar, así que este cierre es un criterio de estudio personal, no una certificación. Ninguna clase debe darse por completa sin la revisión humana independiente que el programa exige.

## Referencias

- Boyd, S. y Vandenberghe, L., *Convex Optimization*, Cambridge University Press: texto de referencia sobre convexidad, dualidad y algoritmos; el autor lo distribuye en línea según la fuente R31 del programa. Consulta en línea no verificada de la edición y el acceso.
- Nocedal, J. y Wright, S. J., *Numerical Optimization*, Springer: tratado sobre descenso, búsqueda de paso, Newton, quasi-Newton y condiciones de optimalidad. Consulta en línea no verificada de la edición.
- Bertsimas, D. y Tsitsiklis, J. N., *Introduction to Linear Optimization*, Athena Scientific: texto de programación lineal, símplex y dualidad. Consulta en línea no verificada de la edición.
- Rockafellar, R. T., *Convex Analysis*, Princeton University Press: obra clásica sobre conjuntos y funciones convexas y subgradientes. Consulta en línea no verificada de la edición.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B30 Riesgos extremos](../B30/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B32 Optimización discreta →](../B32/README.md)**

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
