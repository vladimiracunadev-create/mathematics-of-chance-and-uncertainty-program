<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 04 — Álgebra lineal

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 41 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-41-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B03 Funciones y cálculo](../B03/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B05 Lógica y demostración →](../B05/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 04 — Álgebra lineal](../../assets/diagramas/bloques/B04.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

El álgebra lineal es el lenguaje de las listas de números. Una lista de números puede describir una posición en el plano, los precios de tres productos, las frecuencias de cinco palabras en un texto o los valores de cien píxeles de una imagen. El álgebra lineal enseña a tratar todas esas listas con las mismas reglas: sumarlas, estirarlas, combinarlas, medir su tamaño y compararlas entre sí.

La idea de fondo es muy sencilla. Hay dos operaciones permitidas: sumar listas del mismo largo y multiplicar una lista entera por un número. Todo lo demás se construye con esas dos. Parece poco, pero de ahí salen los sistemas de ecuaciones, las rotaciones, las proyecciones, los ajustes de rectas a datos, la compresión de imágenes y buena parte de la estadística.

El bloque empieza por lo más concreto. Primero los vectores, que son listas con significado geométrico. Luego las matrices, que son tablas de números y, sobre todo, máquinas que transforman vectores. Después el producto escalar, que mide cuánto «apuntan» dos vectores en la misma dirección. Con esas piezas se resuelven sistemas de ecuaciones, se decide cuántas ecuaciones son realmente independientes (el rango) y se calcula un número que resume el efecto de una matriz sobre áreas y volúmenes (el determinante).

La segunda gran etapa busca la estructura interna de una matriz. Los autovalores y autovectores señalan las direcciones que una matriz respeta. La ortogonalidad ofrece direcciones que no se estorban entre sí. La descomposición en valores singulares, llamada SVD por sus siglas en inglés, une ambas ideas y funciona con cualquier matriz. Las normas, por su parte, dan una manera honesta de decir «esto es grande» o «este error es pequeño».

La tercera etapa, de profundización, ordena el edificio. Se estudian los espacios vectoriales y sus subespacios, la independencia lineal y las bases, las transformaciones lineales, el núcleo y la imagen. Se aprende cómo se resuelve un sistema en la práctica con la eliminación gaussiana y la descomposición LU, cuánto se puede fiar uno del resultado (condicionamiento y error numérico), cómo se ajustan datos con proyecciones y mínimos cuadrados, y cómo se fabrican bases perpendiculares con Gram-Schmidt y la factorización QR. Se cierra con temas que serán imprescindibles más adelante: la diagonalización, las matrices simétricas y espectrales, las matrices positivas semidefinidas, los números complejos, el producto tensorial y las matrices dispersas.

La justificación oficial del bloque lo resume bien: ampliar las herramientas para estadística, optimización y circuitos cuánticos, no solo operaciones matriciales. Una matriz de covarianzas es simétrica y positiva semidefinida. Un ajuste por mínimos cuadrados es una proyección. Un estado cuántico de dos cúbits vive en un espacio construido con un producto tensorial y sus amplitudes son números complejos. Ninguna de esas frases tendrá sentido si el álgebra lineal se reduce a «multiplicar tablas».

Esta guía es un texto de estudio. Explica con calma lo que se aprende en cada clase, cómo se conecta con las demás y qué se espera de ti al final. Puedes leerla de corrido o volver a una sección cuando una clase se te resista. Cuando una idea necesite números, usaremos cifras reales, comprobadas con un pequeño programa antes de escribirlas.

Una advertencia honesta sobre el estado del trabajo. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Las de B04 son fichas por desarrollar. Aquí se explican con detalle, pero su redacción completa y su revisión por una persona independiente están pendientes. Nada de lo que leas en este documento debe tomarse como una clase terminada.

## Por qué está en ese lugar de la ruta

B04 tiene un prerrequisito de bloque: [B02](../B02/README.md). Allí se estudia el lenguaje algebraico básico, es decir, cómo escribir relaciones con letras, despejar incógnitas y manejar ecuaciones. Si ya sabes resolver una ecuación como $2x + 3 = 11$ sin tropezar, estás en condiciones de entrar.

La razón de fondo es que el álgebra lineal generaliza lo que ya sabes. Resolver $ax = b$ con un solo número es fácil. Resolver varias ecuaciones con varias incógnitas a la vez es el mismo problema, solo que con listas y tablas en lugar de números sueltos. Quien domina el álgebra de B02 reconoce enseguida la estructura y no se pierde en la notación.

También hay una razón de utilidad para lo que viene después. Las derivadas en varias variables, la optimización, la estadística multivariante, el aprendizaje automático y la computación cuántica usan álgebra lineal en cada página. Un modelo con muchas variables es, casi siempre, un problema de matrices. Por eso este bloque se coloca antes: es una herramienta que se usa sin avisar, y conviene tenerla afilada.

Hay además una razón de método. En álgebra lineal se aprende a pensar de dos maneras a la vez: con dibujos (flechas, planos, áreas) y con símbolos (filas, columnas, fórmulas). Los dibujos dan intuición y los símbolos dan exactitud. El programa busca que puedas pasar de una forma a la otra sin esfuerzo, porque cuando una falla la otra suele rescatar.

Por último, el bloque enseña una actitud útil para todo el programa: preguntarse qué se puede calcular con exactitud y qué solo con aproximación. Una matriz casi singular puede dar resultados absurdos por errores diminutos. Aprender a detectarlo ahora evita sorpresas en los bloques de estadística y simulación.

## Antes de empezar

Necesitas saber sumar, multiplicar y operar con fracciones y negativos, y despejar una incógnita en una ecuación sencilla. No necesitas cálculo diferencial ni geometría avanzada. Cuando aparezca una raíz cuadrada o un coseno, se explicará lo justo en el momento.

Tres hábitos te ayudarán desde la primera clase. El primero es dibujar siempre que se pueda: un vector en el plano, un sistema de dos ecuaciones como dos rectas que se cruzan. El segundo es comprobar las dimensiones antes de operar. En este bloque, casi todos los errores de principiante vienen de multiplicar tablas cuyas formas no encajan. El tercero es verificar el resultado con otro camino: sustituir la solución en las ecuaciones originales, o usar un programa pequeño.

En los ejemplos se usa Python como cuaderno de comprobación, no como obstáculo. Los fragmentos son cortos y emplean solo fracciones exactas y funciones de matemáticas estándar. No hace falta saber programar: basta con leer el resultado y compararlo con el tuyo. Si trabajas con bibliotecas de álgebra lineal más adelante, las ideas de aquí te dirán qué estás pidiéndoles que hagan.

Una última nota de notación. Las letras en negrita o minúsculas ($u$, $v$, $x$) designan vectores; las mayúsculas ($A$, $B$) designan matrices; las letras griegas ($\lambda$, $\sigma$) suelen ser números. Cada símbolo se explicará la primera vez que aparezca. Si en algún momento un símbolo te resulta opaco, vuelve al glosario de esta guía.

## Mapa del bloque

El bloque tiene veintiséis clases en dos fases. La primera, el núcleo conceptual, reúne diez clases que construyen las ideas centrales: vectores, matrices, producto escalar, sistemas, rango, determinantes, autovalores, ortogonalidad, SVD y normas. La segunda, profundización y transferencia, reúne dieciséis clases que ordenan la teoría, la hacen calculable y la conectan con otros bloques.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  V[Vectores] --> M[Matrices]
  V --> PE[Producto escalar]
  M --> S[Sistemas]
  S --> R[Rango]
  M --> DET[Determinantes]
  R --> DET
  M --> AV[Autovalores]
  PE --> OR[Ortogonalidad]
  AV --> SVD[SVD]
  OR --> SVD
  PE --> N[Normas]
  V --> EV[Espacios vectoriales]
  EV --> IB[Independencia y bases]
  EV --> TL[Transformaciones lineales]
  TL --> NI[Núcleo e imagen]
  S --> GA[Eliminación gaussiana]
  GA --> LU[Descomposición LU]
  GA --> INV[Inversas y condicionamiento]
  N --> NIE[Normas inducidas y error]
  INV --> NIE
  OR --> PM[Proyecciones y mínimos cuadrados]
  PM --> GS[Gram-Schmidt y QR]
  AV --> DG[Diagonalización]
  DG --> SE[Simétricas y espectrales]
  SE --> PSD[Positivas semidefinidas]
  V --> CX[Complejos]
  EV --> TP[Producto tensorial]
  M --> DI[Matrices dispersas]
```

La primera figura es un mapa de las veintiséis clases en sus dos fases. Los bloques ámbar de la fila superior son el núcleo conceptual, de la clase de vectores a la de normas. Los bloques azules de las filas inferiores son la profundización. Las flechas indican el orden de estudio y las franjas de color dejan ver de un vistazo cuántas clases tiene cada fase.

![Mapa de las veintiséis clases del bloque en dos fases](../../assets/diagrams/B04/01-mapa-de-clases.svg)

Fíjate en un detalle de la numeración. Los números de las clases del núcleo avanzan de dos en dos (C01, C03, y así hasta C19), mientras que los de la profundización avanzan de uno en uno (C21 a C36). Los números pares que faltan en la primera fase son redirecciones curriculares, no clases activas. Es un rasgo heredado del programa y no indica dificultad. Lo que manda es la secuencia de estudio, que es la del mapa y la de la tabla de clases.

La segunda figura muestra la idea que atraviesa todo el bloque: una matriz es una máquina que transforma el plano. En el dibujo, un cuadrado de lado uno se convierte en un paralelogramo, y los dos vectores que forman las columnas de la matriz dicen adónde van a parar los dos vectores de la base canónica. El área del paralelogramo es el valor absoluto del determinante. Volveremos a esta imagen al hablar de matrices, determinantes, autovalores y SVD.

![Una matriz transforma el cuadrado unidad en un paralelogramo](../../assets/diagrams/B04/02-matriz-como-transformacion.svg)

En la figura, la matriz con columnas $(3, 1)$ y $(1, 2)$ lleva el vector horizontal unidad al vector $(3, 1)$ y el vertical unidad al vector $(1, 2)$. El cuadrado de área 1 pasa a ser un paralelogramo de área $3 \cdot 2 - 1 \cdot 1 = 5$. Esa cifra, 5, es el determinante. Si el determinante fuera 0, el paralelogramo se aplastaría en un segmento y la matriz perdería información: eso es lo que se llama una matriz singular.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B04-C01 — Vectores](B04-C01.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C03 — Matrices](B04-C03.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C05 — Producto escalar](B04-C05.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C07 — Sistemas](B04-C07.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C09 — Rango](B04-C09.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C11 — Determinantes](B04-C11.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C13 — Autovalores](B04-C13.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C15 — Ortogonalidad](B04-C15.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C17 — SVD](B04-C17.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C19 — Normas](B04-C19.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C21 — Espacios vectoriales y subespacios](B04-C21.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C22 — Independencia lineal y bases](B04-C22.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C23 — Transformaciones lineales](B04-C23.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C24 — Núcleo e imagen](B04-C24.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C25 — Eliminación gaussiana](B04-C25.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C26 — Matrices inversas y condicionamiento](B04-C26.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C27 — Proyecciones y mínimos cuadrados](B04-C27.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C28 — Gram-Schmidt y QR](B04-C28.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C29 — Diagonalización](B04-C29.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C30 — Matrices simétricas y espectrales](B04-C30.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C31 — Matrices positivas semidefinidas](B04-C31.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C32 — Números y espacios complejos](B04-C32.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C33 — Producto tensorial](B04-C33.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C34 — Descomposición LU](B04-C34.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C35 — Normas inducidas y error numérico](B04-C35.md) | 📝 ficha (por desarrollar) | B02 |
| [B04-C36 — Matrices dispersas](B04-C36.md) | 📝 ficha (por desarrollar) | B02 |
<!-- clases:fin -->

## Clase por clase

Cada ficha responde a una pregunta, da la idea central, propone un ejemplo breve, avisa de lo que suele costar y dice con qué clases se conecta. Recuerda que describe lo que se estudia: ninguna de estas clases está aún desarrollada.

### B04-C01 — Vectores

La pregunta es qué es un vector y qué se puede hacer con él. La idea central es que un vector es una lista ordenada de números que se puede ver como una flecha. Solo se permiten dos operaciones básicas: sumar vectores del mismo largo y multiplicar un vector por un número, llamado escalar. Un ejemplo breve: el vector $(3, 1)$ es la flecha que avanza tres pasos a la derecha y uno hacia arriba. Sumarlo con $(1, 2)$ da $(4, 3)$, que es la flecha que resulta de poner una a continuación de la otra. Lo que suele costar es aceptar que un vector no tiene por qué ser una flecha: puede ser una lista de precios o de frecuencias. La clase introduce la combinación lineal, que es una suma de vectores estirados, y prepara todo lo demás. Se conecta con matrices, con espacios vectoriales y con la independencia lineal.

### B04-C03 — Matrices

La pregunta es qué es una matriz y qué hace. La idea central es doble: una matriz es una tabla de números con filas y columnas, y también es una máquina que recibe un vector y devuelve otro. Multiplicar una matriz por un vector significa combinar las columnas de la matriz usando los números del vector como pesos. Un ejemplo breve: la matriz con columnas $(3, 1)$ y $(1, 2)$ aplicada al vector $(2, 1)$ da $2(3, 1) + 1(1, 2) = (7, 4)$. Lo que suele costar es el producto de dos matrices, que no es conmutativo: $AB$ y $BA$ pueden ser distintas, o incluso una de ellas no existir. La clase estudia también la suma, la transpuesta y la matriz identidad. Se conecta con sistemas, determinantes y transformaciones lineales.

### B04-C05 — Producto escalar

La pregunta es cómo medir cuánto se parecen en dirección dos vectores. La idea central es que el producto escalar multiplica componente a componente y suma los resultados, y que ese número se relaciona con el ángulo: es el producto de las longitudes por el coseno del ángulo entre ellos. Un ejemplo breve: para $(2, 1, 2)$ y $(1, 2, 2)$ el producto escalar es $2 + 2 + 4 = 8$, y como cada vector mide 3, el coseno del ángulo es $8/9$, lo que da unos 27,3 grados. Si el producto escalar vale cero, los vectores son perpendiculares. Lo que suele costar es recordar que el resultado es un número y no un vector. Se conecta con las normas, la ortogonalidad, las proyecciones y la estadística, donde la correlación es un coseno.

### B04-C07 — Sistemas

La pregunta es cómo encontrar los números que cumplen varias ecuaciones a la vez. La idea central es leer un sistema de tres maneras equivalentes: como ecuaciones sueltas, como rectas o planos que se cortan, y como la ecuación matricial $Ax = b$, que pregunta qué combinación de las columnas de $A$ produce $b$. Un ejemplo breve: dos rectas que se cruzan dan una sola solución; dos rectas paralelas no dan ninguna; dos rectas iguales dan infinitas. Lo que suele costar es entender por qué solo hay tres casos posibles: ninguna solución, una o infinitas. Nunca hay exactamente dos. La clase prepara el terreno para el rango y para la eliminación gaussiana. Se conecta con matrices, rango y mínimos cuadrados, que tratan el caso en que no hay solución exacta.

### B04-C09 — Rango

La pregunta es cuánta información independiente contiene una matriz. La idea central es que el rango es el número de columnas (o de filas) realmente independientes. Si una columna se obtiene sumando otras, no aporta nada nuevo. Un ejemplo breve: en una tabla de tres filas en que la segunda es el doble de la primera, el rango es como máximo 2, porque una fila sobra. Lo que suele costar es ver que el rango por filas y el rango por columnas coinciden, un hecho nada obvio. El rango decide si un sistema tiene solución y si es única, y mide cuánto «aplasta» una matriz. Se conecta con sistemas, determinantes, núcleo e imagen, y con SVD, donde el rango es el número de valores singulares distintos de cero.

### B04-C11 — Determinantes

La pregunta es si existe un número que resuma el efecto de una matriz cuadrada. La idea central es que el determinante mide cuánto cambia el área (o el volumen) y si se invierte la orientación. Un ejemplo breve: la matriz con columnas $(3, 1)$ y $(1, 2)$ tiene determinante $3 \cdot 2 - 1 \cdot 1 = 5$, de modo que multiplica por 5 todas las áreas. Si el determinante es 0, la matriz aplasta el plano sobre una recta y no tiene inversa. Lo que suele costar es la fórmula general para tamaños grandes, que no conviene aprender de memoria: se entiende mejor por sus propiedades. Se conecta con matrices inversas, con autovalores (el determinante es el producto de los autovalores) y con el rango.

### B04-C13 — Autovalores

La pregunta es qué direcciones respeta una matriz. La idea central es que un autovector es un vector que la matriz solo estira o encoge sin cambiarle la dirección, y el autovalor es el factor de estiramiento. Un ejemplo breve: la matriz con filas $(2, 1)$ y $(1, 2)$ deja en su sitio la dirección $(1, 1)$ multiplicándola por 3, y la dirección $(1, -1)$ multiplicándola por 1. Los autovalores salen de la ecuación $\det(A - \lambda I) = 0$. Lo que suele costar es que algunas matrices, como las rotaciones, no tienen autovalores reales, y que el autovector se define salvo un factor. Se conecta con la diagonalización, las matrices simétricas, la SVD y los números complejos, donde reaparecen los autovalores que no son reales.

### B04-C15 — Ortogonalidad

La pregunta es qué ventajas tiene trabajar con direcciones perpendiculares. La idea central es que si dos vectores son ortogonales, es decir, de producto escalar cero, no se estorban: las coordenadas en una base ortogonal se calculan una a una, sin resolver ningún sistema. Un ejemplo breve: los vectores $(1, 1)$ y $(1, -1)$ son ortogonales, y para escribir $(5, 3)$ con ellos basta proyectar sobre cada uno, lo que da $4(1, 1) + 1(1, -1)$. Una matriz ortogonal conserva longitudes y ángulos, como una rotación o un reflejo. Lo que suele costar es distinguir ortogonal de ortonormal, que añade la condición de longitud uno. Se conecta con proyecciones, Gram-Schmidt, QR y SVD.

### B04-C17 — SVD

La pregunta es si toda matriz, incluso no cuadrada, admite una descripción tan limpia como la de los autovalores. La respuesta es sí: la descomposición en valores singulares escribe cualquier matriz como una rotación, un estiramiento a lo largo de ejes y otra rotación. Los estiramientos son los valores singulares, siempre no negativos. Un ejemplo breve: la matriz con filas $(3, 0)$ y $(4, 5)$ tiene valores singulares $3\sqrt{5} \approx 6{,}71$ y $\sqrt{5} \approx 2{,}24$, y su producto, 15, coincide con el valor absoluto de su determinante. Lo que suele costar es la interpretación geométrica, que mejora con el dibujo de la elipse. Se conecta con el rango, las normas, las matrices simétricas, y con la compresión de datos por aproximación de rango bajo.

### B04-C19 — Normas

La pregunta es cómo medir el tamaño de un vector o de una matriz. La idea central es que existen varias maneras razonables de medir, y cada una responde a una necesidad. La norma euclídea es la longitud de siempre, la norma 1 suma los valores absolutos y la norma infinito toma el mayor. Un ejemplo breve: para el vector $(3, -4, 12)$ la norma 1 vale 19, la euclídea vale 13 y la del máximo vale 12. Lo que suele costar es entender que ninguna es «la correcta»: la elección depende de qué error preocupa. Una norma debe cumplir tres propiedades, entre ellas la desigualdad triangular. Se conecta con el producto escalar, con los errores numéricos y con la optimización.

### B04-C21 — Espacios vectoriales y subespacios

La pregunta es qué tienen en común los vectores de flecha, las listas de números, los polinomios y las funciones. La idea central es que un espacio vectorial es cualquier conjunto donde se pueden sumar elementos y multiplicarlos por escalares cumpliendo unas reglas razonables. Un subespacio es una parte que sigue siendo un espacio por sí misma: debe contener el cero y cerrarse bajo suma y escalares. Un ejemplo breve: los puntos de un plano que pasa por el origen forman un subespacio de tres dimensiones; los de un plano que no pasa por el origen, no. Lo que suele costar es la abstracción, porque se aleja de los dibujos. Se conecta con las bases, el núcleo y la imagen, y con el producto tensorial.

### B04-C22 — Independencia lineal y bases

La pregunta es cuántos vectores hacen falta para describir un espacio sin repetir información. La idea central es que unos vectores son linealmente independientes si ninguno se puede escribir como combinación de los demás, y una base es un conjunto independiente que genera todo el espacio. El número de vectores de una base es la dimensión. Un ejemplo breve: en el plano, dos vectores no alineados forman una base; añadir un tercero ya lo hace dependiente. Lo que suele costar es que una misma cosa tiene muchas bases distintas y las coordenadas dependen de la elegida. Se conecta con el rango, el núcleo, las transformaciones lineales y la diagonalización, que busca la mejor base posible.

### B04-C23 — Transformaciones lineales

La pregunta es qué funciones entre espacios respetan la estructura. La idea central es que una transformación lineal conserva sumas y multiplicaciones por escalares, y que toda transformación lineal entre espacios de dimensión finita se escribe como una matriz una vez elegidas las bases. Un ejemplo breve: girar el plano noventa grados es lineal; trasladarlo no lo es, porque el origen se movería. Lo que suele costar es la idea de que la matriz cambia al cambiar de base aunque la transformación sea la misma. Se conecta con las matrices, con el núcleo y la imagen, y con la diagonalización, que es precisamente una elección de base que hace sencilla la matriz.

### B04-C24 — Núcleo e imagen

La pregunta es qué se pierde y qué se alcanza al aplicar una transformación. La idea central es que el núcleo reúne los vectores que la matriz manda al cero y la imagen reúne todos los resultados posibles. El teorema de rango y nulidad dice que la dimensión del espacio de partida es la suma de la dimensión del núcleo y la de la imagen. Un ejemplo breve: una matriz de 3 por 3 de rango 2 tiene un núcleo de dimensión 1, es decir, una recta de vectores que desaparecen. Lo que suele costar es distinguir en qué espacio vive cada subespacio. Se conecta con el rango, los sistemas y la existencia de soluciones, y con las inversas.

### B04-C25 — Eliminación gaussiana

La pregunta es cómo resolver un sistema de forma ordenada y mecánica. La idea central es usar operaciones de fila (intercambiar, multiplicar una fila por un número, restar un múltiplo de una fila a otra) para convertir el sistema en uno triangular y resolverlo de abajo hacia arriba. Un ejemplo breve: el sistema $2x + y - z = 8$, $-3x - y + 2z = -11$, $-2x + y + 2z = -3$ se reduce a una forma triangular y da $x = 2$, $y = 3$, $z = -1$. Lo que suele costar es la elección del pivote: dividir por un número muy pequeño amplifica los errores. Se conecta con el rango, la descomposición LU y las inversas.

### B04-C26 — Matrices inversas y condicionamiento

La pregunta es cuándo se puede deshacer una matriz y cuánto se puede fiar uno del resultado. La idea central es que la inversa existe solo si la matriz es cuadrada y su determinante no es cero, y que el número de condición mide cuánto se amplifican los errores al resolver un sistema. Un ejemplo breve: el sistema con filas $(1, 1)$ y $(1, 1{,}0001)$ tiene solución $(2, 0)$ para el segundo miembro $(2, 2)$, pero cambiando la segunda componente a $2{,}0001$ la solución salta a $(1, 1)$. Un cambio de una diezmilésima da un cambio de una unidad. Lo que suele costar es que casi nunca se debe calcular la inversa explícita. Se conecta con la eliminación, las normas inducidas y el error numérico.

### B04-C27 — Proyecciones y mínimos cuadrados

La pregunta es qué hacer cuando un sistema no tiene solución exacta, como ocurre con datos ruidosos. La idea central es buscar el vector del espacio de columnas más cercano al objetivo: es su proyección ortogonal, y el error queda perpendicular a todas las columnas. Esto lleva a las ecuaciones normales. Un ejemplo breve: para los cuatro puntos $(1, 2)$, $(2, 3)$, $(3, 5)$ y $(4, 4)$, la recta que minimiza la suma de errores al cuadrado es $y = 1{,}5 + 0{,}8x$, con suma de cuadrados de residuos igual a 1,8. Lo que suele costar es entender por qué se elevan al cuadrado los errores. Se conecta con la ortogonalidad, QR y la estadística de regresión.

### B04-C28 — Gram-Schmidt y QR

La pregunta es cómo fabricar una base perpendicular a partir de vectores cualesquiera. La idea central es tomar los vectores uno a uno y restar de cada uno su proyección sobre los anteriores; lo que queda es perpendicular a ellos. Luego se divide por la longitud. Un ejemplo breve: a partir de $(1, 1, 0)$ y $(1, 0, 1)$ se obtiene el primer vector unitario $(1, 1, 0)/\sqrt{2}$ y el segundo, tras restar la proyección, proporcional a $(1, -1, 2)$. Escrito en forma de matrices, el proceso da la factorización $A = QR$, con $Q$ de columnas ortonormales y $R$ triangular. Lo que suele costar es la inestabilidad numérica de la versión ingenua. Se conecta con mínimos cuadrados y con autovalores calculados numéricamente.

### B04-C29 — Diagonalización

La pregunta es si se puede elegir una base en la que la matriz sea tan simple como una diagonal. La idea central es que, si hay suficientes autovectores independientes, la matriz se escribe como $A = PDP^{-1}$, con $D$ diagonal y las columnas de $P$ siendo los autovectores. Elevar la matriz a una potencia pasa a ser trivial: basta elevar los números de la diagonal. Un ejemplo breve: para la matriz con filas $(2, 1)$ y $(1, 2)$, de autovalores 3 y 1, la quinta potencia tiene en la diagonal $(3^5 + 1)/2 = 122$ y fuera de ella $(3^5 - 1)/2 = 121$. Lo que suele costar es que no toda matriz es diagonalizable. Se conecta con autovalores, simétricas y sistemas que evolucionan en el tiempo.

### B04-C30 — Matrices simétricas y espectrales

La pregunta es por qué las matrices simétricas son las más amables. La idea central es el teorema espectral: toda matriz simétrica real tiene autovalores reales y una base ortonormal de autovectores, de modo que se diagonaliza con una matriz ortogonal. Un ejemplo breve: la matriz con filas $(2, 1)$ y $(1, 2)$ tiene autovectores $(1, 1)$ y $(1, -1)$, que ya son perpendiculares. Lo que suele costar es el uso de la palabra «espectro», que designa simplemente el conjunto de autovalores. Las matrices de covarianza y las de adyacencia de grafos no dirigidos son simétricas. Se conecta con la SVD, las positivas semidefinidas y el análisis de componentes principales.

### B04-C31 — Matrices positivas semidefinidas

La pregunta es qué matrices simétricas se comportan como un número no negativo. La idea central es que una matriz simétrica es positiva semidefinida si la expresión $x^T A x$ nunca es negativa, lo que equivale a que todos sus autovalores sean mayores o iguales que cero. Un ejemplo breve: la matriz con filas $(2, 1)$ y $(1, 2)$ tiene autovalores 3 y 1, así que cumple la condición; la de filas $(1, 2)$ y $(2, 1)$ tiene autovalores 3 y $-1$, así que no la cumple. Lo que suele costar es que mirar el signo de las entradas no basta. Las matrices de covarianza siempre son de este tipo. Se conecta con la SVD, la optimización convexa y la estadística.

### B04-C32 — Números y espacios complejos

La pregunta es por qué hace falta usar números complejos en álgebra lineal. La idea central es que algunas matrices reales, como una rotación, tienen autovalores que solo existen si se admite la raíz de menos uno, y que los espacios complejos tienen un producto escalar propio, que conjuga uno de los factores para que la longitud siga siendo positiva. Un ejemplo breve: $(1 + 2i)(3 - i) = 5 + 5i$, y el módulo de $3 + 4i$ es 5. Lo que suele costar es recordar la conjugación al calcular productos escalares. Las matrices unitarias son el análogo complejo de las ortogonales. Se conecta con autovalores, diagonalización y, de manera esencial, con las amplitudes de la computación cuántica.

### B04-C33 — Producto tensorial

La pregunta es cómo se describe un sistema formado por dos partes. La idea central es que el producto tensorial (o de Kronecker, en su versión de matrices) combina cada componente de un vector con cada componente del otro, de modo que las dimensiones se multiplican en lugar de sumarse. Un ejemplo breve: el producto de $(1, 2)$ y $(3, 4)$ es $(3, 4, 6, 8)$. Lo que suele costar es que no todo vector del espacio combinado es un producto de dos vectores; los que no lo son describen correlaciones o entrelazamiento. Se conecta con los espacios vectoriales, con las matrices y con los circuitos cuánticos, donde dos cúbits viven en un espacio de dimensión cuatro.

### B04-C34 — Descomposición LU

La pregunta es cómo reutilizar el trabajo de la eliminación cuando hay que resolver muchos sistemas con la misma matriz. La idea central es escribir $A = LU$, con $L$ triangular inferior y $U$ triangular superior. Resolver $Ax = b$ se reduce a dos pasos triangulares, que son muy baratos. Un ejemplo breve: la matriz con filas $(2, 1)$ y $(6, 5)$ se factoriza con $L$ de filas $(1, 0)$ y $(3, 1)$, y $U$ de filas $(2, 1)$ y $(0, 2)$; el 3 es el multiplicador que se usó para eliminar. Lo que suele costar es que a veces hace falta permutar filas, lo que da $PA = LU$. Se conecta con la eliminación gaussiana, el determinante y el coste de los algoritmos.

### B04-C35 — Normas inducidas y error numérico

La pregunta es cómo medir lo que una matriz puede hacerle a un vector y cuánto error acarrea un cálculo con números aproximados. La idea central es que la norma inducida por una norma vectorial es el mayor estiramiento que la matriz produce, y que con ella se acota el número de condición. Un ejemplo breve: para la matriz con filas $(1, -2)$ y $(3, 4)$, la norma inducida por la norma 1 es la mayor suma de valores absolutos por columnas, que vale 6, y la inducida por la norma infinito es la mayor suma por filas, que vale 7. Lo que suele costar es distinguir norma inducida de la norma de Frobenius. Se conecta con las normas, el condicionamiento y la aritmética de coma flotante.

### B04-C36 — Matrices dispersas

La pregunta es cómo trabajar con matrices enormes cuando casi todas sus entradas son cero. La idea central es guardar solo las entradas distintas de cero, junto con su posición, y diseñar algoritmos que no toquen los ceros. Un ejemplo breve: una matriz de un millón de filas y columnas con diez entradas no nulas por fila ocuparía un billón de números en forma densa, pero solo unos diez millones en forma dispersa. Lo que suele costar es que operar con ellas puede crear entradas nuevas no nulas, y eso exige cuidado. Aparecen en grafos, redes y problemas físicos discretizados. Se conecta con la descomposición LU, los autovalores y la computación a gran escala.

## Conceptos clave paso a paso

Esta sección recorre las ideas que sostienen todo el bloque, en el orden en que conviene asimilarlas. Cada una se presenta primero con una intuición, luego con su definición y, al final, con la advertencia de dónde falla la intuición.

### Combinar es la idea madre

Imagina que tienes dos ingredientes y una receta que dice «tres partes del primero y una del segundo». Eso es una combinación lineal: tomas cada ingrediente, lo multiplicas por un número y lo sumas todo. En álgebra lineal los ingredientes son vectores, y casi todo lo que se estudia es una pregunta sobre combinaciones. ¿Qué se puede fabricar combinando estos vectores? ¿Hay una receta que produzca este objetivo? ¿Es única la receta?

Formalmente, si $v_1$ y $v_2$ son vectores y $a$ y $b$ son números, el vector $a v_1 + b v_2$ es una combinación lineal de ellos. El conjunto de todas las combinaciones posibles se llama el generado por esos vectores. Con un solo vector no nulo, el generado es una recta. Con dos vectores que no están alineados, es un plano. Con tres vectores independientes en el espacio, es el espacio entero.

La analogía de la receta tiene un límite: en una cocina no existen cantidades negativas, pero en álgebra lineal los números pueden ser negativos, y eso permite «restar» ingredientes. Por eso el generado de dos vectores no alineados es un plano completo y no solo una región.

### Una matriz es una máquina que transforma

Aprendemos primero que una matriz es una tabla, pero la idea importante es otra: una matriz actúa. Recibe un vector y devuelve otro. Cuando la tabla tiene $m$ filas y $n$ columnas, recibe vectores con $n$ componentes y devuelve vectores con $m$ componentes.

Para entender qué hace, mira sus columnas. La primera columna es el resultado de aplicar la matriz al primer vector de la base, el que tiene un uno en la primera posición y ceros en las demás. La segunda columna es el resultado de aplicar la matriz al segundo, y así sucesivamente. Como todo vector es una combinación de los vectores de la base, y la matriz respeta las combinaciones, conocer las columnas basta para conocer todo lo que hace la matriz.

La segunda figura de este documento lo muestra con una matriz de 2 por 2. El cuadrado unidad tiene como lados los dos vectores de la base. Después de aplicar la matriz, sus lados son las dos columnas, y el cuadrado se convierte en un paralelogramo. Si miras el dibujo con atención, verás que las rectas paralelas siguen siendo paralelas y que las rectas equiespaciadas siguen equiespaciadas. Eso es lo que significa «lineal»: se pueden deformar las cosas, pero no se pueden curvar.

El límite de la analogía de la «máquina» es que no todas las máquinas son reversibles. Algunas aplastan información. Una matriz que aplasta el plano sobre una recta no se puede deshacer, porque muchos vectores distintos acaban en el mismo punto. Ese fenómeno tiene nombre propio, que es el núcleo, y aparecerá una y otra vez.

### Tres miradas al mismo sistema

Un sistema como $x + y = 3$ y $x - y = 1$ puede leerse de tres maneras, y conviene dominar las tres. La primera es por filas: cada ecuación es una recta en el plano, y la solución es el punto donde se cortan. La segunda es por columnas: se busca la combinación de los vectores $(1, 1)$ y $(1, -1)$ que da el vector $(3, 1)$. La tercera es la matricial: se escribe $Ax = b$ y se pregunta por $x$.

Las tres miradas dicen lo mismo, pero cada una es cómoda en un momento distinto. La mirada por filas es buena para dibujar en dos o tres dimensiones. La mirada por columnas es la mejor para entender por qué un sistema no tiene solución: el objetivo $b$ queda fuera del plano generado por las columnas. La mirada matricial es la que usan los programas y la que permite hablar de inversas y de factorizaciones.

Con la solución $x = 2$ e $y = 1$ puedes verificar las tres: las rectas se cortan en $(2, 1)$, la combinación $2(1, 1) + 1(1, -1)$ da $(3, 1)$ y la ecuación matricial se cumple. Que las tres coincidan no es casualidad: es la definición de solución vista desde ángulos distintos.

### Independencia, base y dimensión

Los vectores de un conjunto son independientes cuando ninguno sobra: no hay forma de escribir uno como combinación de los otros. Si alguno sobra, el conjunto es dependiente. La prueba práctica es preguntar si la única combinación que da el vector cero es la que usa todos los coeficientes iguales a cero.

Una base es un conjunto con dos virtudes a la vez: es independiente, así que no sobra nada, y genera todo el espacio, así que no falta nada. Es el «equipo mínimo suficiente». La dimensión de un espacio es el número de vectores de cualquiera de sus bases, y es un hecho profundo que ese número no depende de la base elegida.

La utilidad práctica de una base es que da coordenadas. Dada una base, cada vector se escribe de una única manera como combinación de ella, y los coeficientes son sus coordenadas. Cambiar de base es como cambiar de idioma: el vector es el mismo, pero lo describimos con otras palabras. Gran parte del bloque, desde la diagonalización hasta la SVD, consiste en buscar la base en la que una matriz «habla» con más sencillez.

### El rango y el balance de dimensiones

Hay una ley de conservación que ordena casi toda la teoría de matrices. Si una matriz recibe vectores de dimensión $n$, entonces $n$ se reparte entre dos usos: una parte de las dimensiones se aplasta hasta el cero, y es el núcleo, y el resto se transmite fielmente, y es la imagen. En símbolos, $n = \dim(\text{núcleo}) + \dim(\text{imagen})$, y la dimensión de la imagen es el rango.

Con esta idea se responde sin cálculos a muchas preguntas. Una matriz de 3 filas y 5 columnas no puede ser inyectiva, porque entran vectores de dimensión 5 y la imagen tiene como máximo dimensión 3, de modo que el núcleo tiene al menos dimensión 2. Una matriz cuadrada es invertible exactamente cuando su núcleo se reduce al cero, o lo que es lo mismo, cuando su rango es completo.

Esa ley también aclara los tres casos de un sistema. Si el objetivo $b$ no está en la imagen, no hay solución. Si está en la imagen y el núcleo es trivial, hay una sola solución. Si está en la imagen y el núcleo es más grande, hay infinitas, y se obtienen sumando a una solución cualquier vector del núcleo.

### Perpendicular significa independiente en el mejor sentido

Dos vectores perpendiculares son independientes, pero además tienen una cualidad extra: no se estorban. Si escribes un vector como combinación de una base perpendicular, el coeficiente de cada elemento se calcula mirando solo ese elemento, mediante un producto escalar. No hay que resolver un sistema.

Esa comodidad explica por qué se insiste tanto en las bases ortonormales, que son perpendiculares y de longitud uno. Con ellas, la coordenada de $v$ en la dirección $q$ es simplemente el producto escalar de $v$ y $q$. Y la proyección de $v$ sobre una dirección $u$ cualquiera es el vector que apunta en la dirección de $u$ con la longitud justa para que el resto, $v$ menos su proyección, quede perpendicular a $u$.

Toda la teoría de mínimos cuadrados es esta idea repetida: dado un objetivo que no se puede alcanzar, se elige el punto alcanzable más cercano, y «más cercano» significa que el error es perpendicular a todo lo alcanzable. El teorema de Pitágoras garantiza que ningún otro punto alcanzable queda más cerca.

### Autovalores: las direcciones fieles

Casi todos los vectores cambian de dirección al pasar por una matriz. Unos pocos, no. Esas direcciones fieles son los autovectores, y el factor por el que se estira cada una es el autovalor. Se escribe $Av = \lambda v$, donde $A$ es la matriz, $v$ el autovector y $\lambda$ (la letra griega lambda) el autovalor.

Para encontrarlos se reescribe la ecuación como $(A - \lambda I)v = 0$, donde $I$ es la identidad. Para que exista un $v$ no nulo, la matriz $A - \lambda I$ debe aplastar algo, y por tanto su determinante debe ser cero. De ahí sale una ecuación en $\lambda$ llamada ecuación característica. Para una matriz de 2 por 2 es una ecuación de segundo grado cuya suma de soluciones es la traza (la suma de la diagonal) y cuyo producto es el determinante.

La intuición geométrica ayuda mucho: los autovectores son los ejes naturales de la matriz. Si encuentras una base formada por ellos, la matriz se limita a estirar cada eje por su autovalor, sin mezclar nada. Eso es diagonalizar. El límite de la intuición está en las rotaciones: giran todo, así que no dejan ninguna dirección real fija, y sus autovalores son números complejos.

### Valores singulares: el estiramiento que siempre existe

Cuando la matriz no es cuadrada o no es diagonalizable, los autovalores no bastan, pero hay una idea que sí funciona siempre. Toda matriz transforma una esfera en una elipse (en dimensión alta, un elipsoide). Los semiejes de esa elipse son los valores singulares, y las direcciones de entrada y de salida que se corresponden son los vectores singulares.

Dicho de otro modo, cualquier matriz hace tres cosas en orden: gira o refleja, estira a lo largo de los ejes, y vuelve a girar o reflejar. Esa es la descomposición en valores singulares. Los valores singulares se ordenan de mayor a menor, y cuántos son distintos de cero es el rango. El mayor de ellos es el mayor estiramiento posible, y el menor mide cuánto se aplasta la matriz en su dirección más débil.

De ahí vienen dos usos prácticos. Uno es el condicionamiento: la razón entre el valor singular mayor y el menor mide cuán sensible es un sistema a los errores. Otro es la compresión: si descartas los valores singulares pequeños, obtienes la mejor aproximación posible de rango más bajo, y la imagen o el conjunto de datos se reduce con poco error.

### Medir tamaños con normas

Una norma asigna a cada vector un número no negativo que hace de «tamaño», con tres reglas. Solo el vector cero tiene tamaño cero. Multiplicar el vector por un número multiplica su tamaño por el valor absoluto de ese número. Y vale la desigualdad triangular: el tamaño de una suma no supera la suma de los tamaños.

Hay varias normas porque hay varias maneras de equivocarse. Si te importa el error total, usas la norma 1. Si te importa el error típico en sentido geométrico, usas la euclídea. Si te importa el peor error individual, usas la del máximo. En un espacio de dimensión finita, todas son equivalentes en el sentido de que una está acotada por un múltiplo de la otra, pero esos múltiplos pueden ser grandes cuando hay muchas dimensiones.

Para matrices, la norma inducida mide el mayor estiramiento que la matriz produce, y con ella se escribe una desigualdad básica: la norma de $Ax$ no supera la norma de $A$ por la norma de $x$. Esa desigualdad es la herramienta con la que se acotan todos los errores numéricos del bloque.

### Exacto frente a aproximado

Cuando se trabaja con fracciones o enteros, el álgebra lineal es exacta. Cuando se trabaja con números decimales de un ordenador, no lo es, y cada operación introduce un pequeño error de redondeo. Casi siempre ese error es inocuo. Pero en una matriz mal condicionada, un error minúsculo en los datos produce un error enorme en la solución, y ninguna precisión de la máquina lo evita.

Por eso se separan dos preguntas. La primera es sobre el problema: ¿es sensible a pequeñas perturbaciones? Eso lo mide el número de condición. La segunda es sobre el algoritmo: ¿amplifica los errores más de lo necesario? Eso depende de cosas como la elección del pivote en la eliminación o de usar Gram-Schmidt modificado en vez del ingenuo. Un buen algoritmo en un problema mal condicionado sigue dando un resultado poco fiable, y un mal algoritmo puede arruinar un problema perfectamente sano.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con un programa antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: ángulo y proyección entre dos vectores

Sean $u = (2, 1, 2)$ y $v = (1, 2, 2)$. Queremos su producto escalar, el ángulo que forman y la proyección de $v$ sobre $u$.

Paso 1: el producto escalar es $2 \cdot 1 + 1 \cdot 2 + 2 \cdot 2 = 2 + 2 + 4 = 8$. Paso 2: la longitud de $u$ es $\sqrt{4 + 1 + 4} = 3$, y la de $v$ es $\sqrt{1 + 4 + 4} = 3$. Paso 3: el coseno del ángulo es $8 / (3 \cdot 3) = 8/9 \approx 0{,}8889$, y el ángulo vale unos 27,27 grados. Los vectores apuntan casi en la misma dirección.

Paso 4: la proyección de $v$ sobre $u$ es $(8/9) \cdot u = (16/9, 8/9, 16/9)$. Paso 5: el resto, $v$ menos su proyección, es $(-7/9, 10/9, 2/9)$. Comprobación: el producto escalar de este resto con $u$ es $(-14 + 10 + 4)/9 = 0$, de modo que el resto es perpendicular a $u$, como debe ser.

```python
from fractions import Fraction as F
from math import sqrt, acos, degrees
u, v = (2, 1, 2), (1, 2, 2)
d = sum(a*b for a, b in zip(u, v))
print(d, degrees(acos(d/9)))
k = F(d, 9)
print([k*a for a in u], [v[i] - k*u[i] for i in range(3)])
```

### Ejemplo 2: resolver un sistema de tres ecuaciones

Resolvemos $2x + y - z = 8$, $-3x - y + 2z = -11$ y $-2x + y + 2z = -3$ con eliminación gaussiana, usando fracciones exactas.

Paso 1: se escoge como pivote la entrada de mayor valor absoluto de la primera columna, que es $-3$, y se intercambian las dos primeras filas. Paso 2: se elimina $x$ de las otras dos ecuaciones. Quedan las filas $(0, 1/3, 1/3 \mid 2/3)$ y $(0, 5/3, 2/3 \mid 13/3)$. Paso 3: en la segunda columna se escoge el pivote $5/3$, y se elimina $y$ de la última. La tercera fila queda como $(0, 0, 1/5 \mid -1/5)$.

Paso 4: sustitución hacia atrás. De la última fila, $z/5 = -1/5$, así que $z = -1$. De la segunda, $(5/3) y + (2/3)(-1) = 13/3$, lo que da $y = 3$. De la primera, $-3x - 3 + 2(-1) = -11$, lo que da $x = 2$. La solución es $(2, 3, -1)$. Comprobación en la primera ecuación original: $4 + 3 + 1 = 8$. El determinante de la matriz de coeficientes es $-1$, distinto de cero, lo que confirma que la solución es única.

```python
from fractions import Fraction as F
A = [[F(2),F(1),F(-1),F(8)],[F(-3),F(-1),F(2),F(-11)],[F(-2),F(1),F(2),F(-3)]]
n = 3
for i in range(n):
    p = max(range(i, n), key=lambda r: abs(A[r][i])); A[i], A[p] = A[p], A[i]
    for r in range(i+1, n):
        m = A[r][i]/A[i][i]; A[r] = [a - m*b for a, b in zip(A[r], A[i])]
x = [0]*3
for i in reversed(range(n)):
    x[i] = (A[i][3] - sum(A[i][j]*x[j] for j in range(i+1, n)))/A[i][i]
print([str(t) for t in x])
```

### Ejemplo 3: autovalores y potencias de una matriz

Sea $A$ la matriz con filas $(2, 1)$ y $(1, 2)$. Su traza es 4 y su determinante es $4 - 1 = 3$. La ecuación característica es $\lambda^2 - 4\lambda + 3 = 0$, con soluciones $\lambda = 3$ y $\lambda = 1$. Comprobación: la suma, 4, es la traza, y el producto, 3, es el determinante.

Para $\lambda = 3$, se busca $v$ con $(A - 3I)v = 0$, que da $-x + y = 0$, así que $v = (1, 1)$. Para $\lambda = 1$, la ecuación es $x + y = 0$, así que $v = (1, -1)$. Los dos son perpendiculares, algo propio de las matrices simétricas.

Como $A = PDP^{-1}$, la quinta potencia es $PD^5P^{-1}$, con $D^5$ de diagonal $(3^5, 1^5) = (243, 1)$. Deshaciendo el cambio de base, $A^5$ tiene $(243 + 1)/2 = 122$ en la diagonal y $(243 - 1)/2 = 121$ fuera de ella. Es un ahorro enorme frente a multiplicar la matriz cinco veces.

### Ejemplo 4: una recta por mínimos cuadrados

Tenemos los puntos $(1, 2)$, $(2, 3)$, $(3, 5)$ y $(4, 4)$ y queremos la recta $y = a + bx$ que minimice la suma de errores al cuadrado. Con $n = 4$ puntos, las sumas son $\sum x = 10$, $\sum y = 14$, $\sum x^2 = 30$ y $\sum xy = 2 + 6 + 15 + 16 = 39$.

La pendiente es $b = (n \sum xy - \sum x \sum y)/(n \sum x^2 - (\sum x)^2) = (156 - 140)/(120 - 100) = 16/20 = 0{,}8$. El término independiente es $a = \bar{y} - b \bar{x} = 3{,}5 - 0{,}8 \cdot 2{,}5 = 1{,}5$. La recta es $y = 1{,}5 + 0{,}8x$.

Sus valores en los cuatro puntos son 2,3; 3,1; 3,9 y 4,7, de modo que los residuos (dato menos recta) son $-0{,}3$; $-0{,}1$; $1{,}1$ y $-0{,}7$. Su suma es $0$, como debe ocurrir porque el vector de unos queda perpendicular al residuo. La suma de sus cuadrados es $0{,}09 + 0{,}01 + 1{,}21 + 0{,}49 = 1{,}8$. Ninguna otra recta consigue un valor menor.

```python
from fractions import Fraction as F
xs, ys = [1, 2, 3, 4], [2, 3, 5, 4]
n = 4; sx = sum(xs); sy = sum(ys)
sxx = sum(a*a for a in xs); sxy = sum(a*b for a, b in zip(xs, ys))
b = F(n*sxy - sx*sy, n*sxx - sx*sx); a = F(sy, n) - b*F(sx, n)
print(a, b, float(sum((y - (a + b*t))**2 for t, y in zip(xs, ys))))
```

### Ejemplo 5: un sistema mal condicionado

Consideremos las ecuaciones $x + y = 2$ y $x + 1{,}0001\,y = 2$. Restando, $0{,}0001\,y = 0$, de modo que $y = 0$ y $x = 2$. Ahora cambiamos solo el segundo miembro de la segunda ecuación, de 2 a $2{,}0001$, es decir, una variación de una diezmilésima. Restando de nuevo, $0{,}0001\,y = 0{,}0001$, y entonces $y = 1$ y $x = 1$.

Un cambio de $10^{-4}$ en los datos ha cambiado la solución en una unidad entera. La inversa de la matriz tiene entradas de tamaño 10.000 (sus filas son $(10001, -10000)$ y $(-10000, 10000)$), y eso explica la amplificación. Este tipo de sistema se llama mal condicionado porque las dos ecuaciones son casi la misma recta, y la intersección se desplaza mucho con cualquier perturbación pequeña. En la práctica, un resultado con muchas cifras no garantiza que la respuesta sea fiable.

### Ejemplo 6: valores singulares de una matriz pequeña

Sea $A$ la matriz con filas $(3, 0)$ y $(4, 5)$. Para hallar sus valores singulares se calcula $A^T A$, que tiene filas $(25, 20)$ y $(20, 25)$. Su traza es 50 y su determinante es $625 - 400 = 225$. La ecuación característica es $\lambda^2 - 50\lambda + 225 = 0$, con soluciones $\lambda = 45$ y $\lambda = 5$.

Los valores singulares son las raíces cuadradas: $\sqrt{45} = 3\sqrt{5} \approx 6{,}708$ y $\sqrt{5} \approx 2{,}236$. Dos comprobaciones: el producto $6{,}708 \cdot 2{,}236 = 15$ coincide con el valor absoluto del determinante de $A$, que es $3 \cdot 5 - 0 \cdot 4 = 15$, y la suma de los cuadrados, $45 + 5 = 50$, coincide con la suma de los cuadrados de todas las entradas: $9 + 0 + 16 + 25 = 50$. La razón entre el mayor y el menor, $3$, es el número de condición de la matriz en la norma euclídea, lo que indica que está bastante bien comportada.

### Ejemplo 7: normas de un vector y de una matriz

Para el vector $(3, -4, 12)$, la norma 1 es $3 + 4 + 12 = 19$, la euclídea es $\sqrt{9 + 16 + 144} = \sqrt{169} = 13$ y la del máximo es 12. Se cumple siempre que la del máximo es la menor y la 1 es la mayor, y aquí $12 \le 13 \le 19$.

Para la matriz con filas $(1, -2)$ y $(3, 4)$, la norma inducida por la norma 1 es la mayor suma de valores absolutos por columnas: $\max(1 + 3,\ 2 + 4) = 6$. La inducida por la norma del máximo es la mayor suma por filas: $\max(1 + 2,\ 3 + 4) = 7$. La clave de esta aritmética es que en la primera se suman columnas y en la segunda filas, y confundirlas es un error muy frecuente.

```python
v = (3, -4, 12)
print(sum(map(abs, v)), sum(t*t for t in v)**0.5, max(map(abs, v)))
M = [[1, -2], [3, 4]]
print(max(sum(abs(M[i][j]) for i in range(2)) for j in range(2)),
      max(sum(map(abs, r)) for r in M))
```

## Errores frecuentes y malentendidos

El primer error es multiplicar matrices elemento a elemento. El producto de matrices combina filas con columnas, no entradas con entradas. Un síntoma de que lo hiciste mal es que el resultado no tiene la forma esperada. Antes de multiplicar, anota las formas: una matriz de $m$ por $n$ por otra de $n$ por $p$ da una de $m$ por $p$, y si los $n$ no coinciden, el producto no existe.

El segundo error es creer que el producto de matrices es conmutativo. En general $AB$ no es igual a $BA$. Hay una razón geométrica: girar y luego estirar no es lo mismo que estirar y luego girar. Verifícalo con dos matrices de 2 por 2 la primera vez que dudes.

El tercero es confundir determinante cero con matriz nula. Una matriz puede tener muchas entradas distintas de cero y aun así ser singular, porque una fila es combinación de otras. El determinante cero significa que se pierde una dimensión, no que todo valga cero.

El cuarto es pensar que más ecuaciones significa más información. Una ecuación que es combinación de otras no añade nada. Por eso el rango, y no el número de ecuaciones, es lo que cuenta. Un sistema con tres ecuaciones puede tener infinitas soluciones si su rango es 2.

El quinto es creer que un sistema puede tener exactamente dos soluciones. Si hay dos soluciones distintas, su diferencia está en el núcleo, y entonces todos los múltiplos de esa diferencia también lo están, así que hay infinitas. Los casos posibles son ninguna, una o infinitas.

El sexto es olvidar que un autovector se define salvo un factor. Si $v$ es un autovector, también lo es $2v$ o $-v$. Decir que «el» autovector es $(1, 1)$ es una elección de comodidad, no la única respuesta. En la misma línea, el autovalor repetido no garantiza dos autovectores independientes.

El séptimo es tratar todas las matrices como diagonalizables. Una matriz como la de filas $(1, 1)$ y $(0, 1)$ tiene el autovalor 1 repetido pero un solo autovector independiente, y no se puede diagonalizar. En cambio, las simétricas siempre lo son.

El octavo es creer que ortogonal y ortonormal son lo mismo. Ortogonal pide ángulo recto. Ortonormal pide además longitud uno. Una matriz «ortogonal» tiene columnas ortonormales, y la palabra es históricamente confusa, por lo que conviene fijarse en la definición.

El noveno es calcular la inversa para resolver un sistema. Es más lento y menos preciso que la eliminación o la factorización. La inversa casi nunca hace falta como objeto explícito: lo que se quiere es la solución.

El décimo es confiar ciegamente en una cifra de un ordenador. Una solución con quince decimales no es necesariamente buena si el problema está mal condicionado. Siempre conviene mirar el número de condición, o al menos probar con una pequeña perturbación de los datos, como en el ejemplo 5.

El undécimo, en el terreno de los complejos, es olvidar la conjugación. En $\mathbb{C}^n$, el producto escalar de un vector consigo mismo debe dar un número real no negativo, y eso exige conjugar uno de los dos factores. Sin conjugar, un vector no nulo podría tener «longitud» cero o imaginaria.

El duodécimo es afirmar que una matriz es positiva semidefinida mirando solo sus entradas. Las entradas pueden ser todas positivas y la matriz no serlo, como la de filas $(1, 2)$ y $(2, 1)$. El criterio correcto es el signo de los autovalores.

## Glosario bilingüe

- **Vector / vector**: lista ordenada de números que se puede sumar con otras y estirar con un escalar.
- **Escalar / scalar**: un número simple, no una lista, que sirve para estirar vectores.
- **Matriz / matrix**: tabla de números con filas y columnas que representa una transformación lineal.
- **Producto escalar / dot product o inner product**: suma de los productos de las componentes correspondientes; mide alineación.
- **Combinación lineal / linear combination**: suma de vectores multiplicados por escalares.
- **Generado / span**: conjunto de todas las combinaciones lineales de unos vectores.
- **Independencia lineal / linear independence**: propiedad de un conjunto en que ningún vector es combinación de los demás.
- **Base / basis**: conjunto independiente que genera todo el espacio.
- **Dimensión / dimension**: número de vectores de una base.
- **Subespacio / subspace**: parte de un espacio vectorial que es un espacio por sí misma.
- **Rango / rank**: número de columnas independientes de una matriz.
- **Núcleo / null space o kernel**: vectores que la matriz envía al cero.
- **Imagen / column space o range**: conjunto de todos los resultados posibles.
- **Determinante / determinant**: número que mide el cambio de área o volumen y detecta la singularidad.
- **Matriz singular / singular matrix**: matriz cuadrada sin inversa, de determinante cero.
- **Inversa / inverse**: matriz que deshace la acción de otra.
- **Autovalor / eigenvalue**: factor por el que una matriz estira un autovector.
- **Autovector / eigenvector**: dirección que la matriz no cambia, solo la estira.
- **Valor singular / singular value**: semieje de la elipse en que la matriz convierte la esfera; raíz cuadrada de un autovalor de $A^T A$.
- **Ortogonal / orthogonal**: perpendicular, de producto escalar cero.
- **Ortonormal / orthonormal**: ortogonal y de longitud uno.
- **Norma / norm**: función que asigna un tamaño a un vector o una matriz.
- **Número de condición / condition number**: medida de cuánto se amplifican los errores al resolver un sistema.
- **Eliminación gaussiana / Gaussian elimination**: método de operaciones de fila para resolver sistemas.
- **Mínimos cuadrados / least squares**: ajuste que minimiza la suma de los errores al cuadrado.
- **Proyección / projection**: punto más cercano dentro de un subespacio.
- **Diagonalización / diagonalization**: escribir una matriz con una base de autovectores como matriz diagonal.
- **Teorema espectral / spectral theorem**: toda matriz simétrica real se diagonaliza con una base ortonormal.
- **Positiva semidefinida / positive semidefinite**: simétrica con autovalores no negativos.
- **Producto tensorial / tensor product**: manera de combinar dos espacios cuyo resultado tiene dimensión igual al producto de las dimensiones.
- **Matriz dispersa / sparse matrix**: matriz con casi todas las entradas iguales a cero.

## Al terminar podrás

Podrás operar con vectores y matrices con seguridad, comprobando siempre que las formas encajan, e interpretar un producto de matriz por vector como una combinación de columnas. Sabrás decir si dos vectores son perpendiculares y calcular el ángulo que forman, con el producto escalar.

Podrás resolver un sistema de ecuaciones mediante eliminación gaussiana a mano para tamaños pequeños, y explicar con el rango cuándo no tiene solución, cuándo la tiene única y cuándo tiene infinitas. Sabrás relacionar el rango con el núcleo y la imagen mediante el balance de dimensiones.

Podrás calcular determinantes pequeños y decir qué significan geométricamente. Podrás hallar autovalores y autovectores de una matriz de 2 por 2, diagonalizarla cuando sea posible y usar la diagonalización para calcular potencias.

Podrás construir una base ortonormal con el método de Gram-Schmidt, entender la factorización QR y plantear un ajuste por mínimos cuadrados como una proyección. Podrás explicar con tus palabras qué es la SVD y para qué sirve, incluida la compresión por rango bajo.

Podrás elegir una norma adecuada al problema, calcular normas de vectores y de matrices, y explicar con el número de condición por qué un sistema puede ser poco fiable. Reconocerás las matrices simétricas y positivas semidefinidas y entenderás su papel en la covarianza y la optimización.

Por último, tendrás el vocabulario mínimo para leer sobre números complejos, producto tensorial y matrices dispersas en los bloques posteriores, y sabrás cuál de las tres miradas (filas, columnas, matricial) conviene usar ante cada pregunta.

## El hilo entre las clases

Las diez primeras clases forman una cadena. Los vectores dan el material. Las matrices dan las máquinas que lo transforman. El producto escalar da la medida de ángulo y, con ella, las normas. Los sistemas plantean la pregunta central de si hay una combinación que dé un objetivo. El rango responde cuántas direcciones independientes hay. El determinante resume en un número el cambio de volumen. Los autovalores buscan las direcciones fieles. La ortogonalidad ofrece las direcciones que no se estorban. La SVD une las dos últimas ideas para cualquier matriz. Las normas cierran el círculo midiendo todo lo anterior.

La segunda fase vuelve sobre esa cadena con más rigor y más práctica. Los espacios vectoriales y las bases dicen en qué marco general se mueven los vectores. Las transformaciones lineales, el núcleo y la imagen dan la versión conceptual de lo que antes eran matrices y sistemas. La eliminación gaussiana y la descomposición LU convierten la teoría de sistemas en algoritmos. Las inversas, el condicionamiento y las normas inducidas explican cuándo esos algoritmos son fiables.

A continuación, las proyecciones y los mínimos cuadrados, junto con Gram-Schmidt y QR, retoman la ortogonalidad con una aplicación concreta de enorme importancia estadística. La diagonalización y las matrices simétricas retoman los autovalores y los llevan al caso más agradable. Las positivas semidefinidas aclaran qué matrices simétricas se comportan como números no negativos, y por eso aparecen en covarianzas y en optimización.

Las tres últimas clases abren puertas. Los números complejos amplían el campo de escalares y completan la teoría de autovalores. El producto tensorial describe sistemas compuestos. Las matrices dispersas enseñan a escalar todo lo anterior a tamaños reales. Un buen test de comprensión del hilo es elegir una clase cualquiera y decir, sin mirar, de cuál depende y para cuál sirve.

Hay también hilos transversales. Uno es «descomponer para simplificar»: LU, QR, la diagonalización y la SVD son maneras de escribir una matriz como producto de piezas sencillas. Otro es «lo perpendicular facilita»: ortogonalidad, proyecciones, Gram-Schmidt, el teorema espectral. Otro es «lo exacto frente a lo aproximado»: pivoteo, condicionamiento, normas inducidas. Reconocer esos hilos ayuda a recordar las clases como una sola historia.

## Debates abiertos y límites

Un primer debate es pedagógico: ¿por dónde empezar? Unos cursos arrancan con sistemas de ecuaciones y filas; otros, con vectores y geometría. La guía de este bloque sigue el segundo camino, pero ambos son defendibles. Lo importante es que al final se integren las tres miradas del sistema.

Un segundo debate es cuánto cálculo a mano conviene hacer. Calcular determinantes grandes a mano no aporta nada que un programa no haga mejor. Pero resolver un sistema de 3 por 3 a mano una vez enseña mucho sobre qué hace el algoritmo y por qué falla. El equilibrio razonable es entender los mecanismos con tamaños pequeños y delegar los grandes.

Un tercer punto es el límite del propio marco. El álgebra lineal describe fenómenos lineales: lo que se puede reescalar y sumar. Muchos fenómenos reales no lo son, y se trabajan con aproximaciones lineales locales, como en el cálculo en varias variables. Aplicar el álgebra lineal a un fenómeno que no es lineal sin decirlo es una fuente clásica de conclusiones engañosas.

Un cuarto límite se refiere a los datos. Un ajuste por mínimos cuadrados da siempre una recta, tenga o no sentido una recta para esos datos. El método garantiza que la recta es la mejor en un sentido preciso, no que describa bien la realidad. Interpretar una recta ajustada como una ley o como una predicción de un fenómeno aleatorio exige argumentos que el álgebra no proporciona.

Un quinto límite es numérico. Las matrices grandes y casi singulares, las que aparecen en la práctica, ponen a prueba cualquier algoritmo, y las respuestas dependen de decisiones técnicas sobre precisión. Es un campo de investigación activo, y este bloque solo da los conceptos de entrada.

Por último, hay una cautela sobre las conexiones con otros campos. Que un estado cuántico se describa con vectores complejos y matrices unitarias no significa que el álgebra lineal baste para entender la física cuántica, ni que la computación cuántica pueda predecir sorteos genuinamente aleatorios. Del mismo modo, que el aprendizaje automático use matrices no convierte a un modelo en un oráculo: sigue sometido a los límites de los datos con que se entrena.

## Cómo estudiar el bloque

Estudia por capas. En la primera pasada, lee solo la intuición de cada clase y dibuja. En la segunda, haz los cálculos pequeños a mano. En la tercera, comprueba con un programa y fíjate en las discrepancias. Cada capa necesita menos tiempo que la anterior, pero fija mejor las ideas.

Dibuja siempre que puedas. Para vectores y sistemas de 2 por 2, un dibujo en papel cuadriculado vale más que diez líneas de símbolos. Para tamaños mayores, dibuja el esquema de formas: un rectángulo de $m$ por $n$ multiplicado por otro de $n$ por $p$. Ese hábito evita casi todos los errores de dimensiones.

Practica la tabla de «tres miradas». Para cada sistema que resuelvas, escribe qué significa por filas, por columnas y en forma matricial. Al principio parecerá repetitivo, pero al cabo de dos o tres semanas verás que cambiar de mirada es el truco que desbloquea los problemas difíciles.

Haz pequeños experimentos numéricos. Cambia un dato de un sistema en una diezmilésima y observa cuánto se mueve la solución. Genera una matriz con una fila repetida y calcula su determinante y su rango. Estas pruebas cuestan unos minutos y dan una intuición que los libros no transmiten.

Reserva un tiempo semanal para el repaso espaciado. Cada vez que termines una clase, anota en una sola frase la pregunta que responde y una situación en que la usarías. Al cabo de una semana, intenta recordar esas frases sin mirar. Si fallas, vuelve a la clase y rehazla.

Pide ayuda con precisión. Cuando una clase se atasque, localiza el primer punto en el que dejas de entender, y formula la duda con un ejemplo concreto. «No entiendo los autovalores» es una duda difícil de resolver; «no entiendo por qué el determinante de $A - \lambda I$ debe ser cero» se resuelve en minutos.

Respeta el orden de la secuencia, no el de los identificadores. Y recuerda que las clases del bloque son todavía fichas por desarrollar: mientras no estén escritas, apóyate en esta guía y en las referencias para estudiar cada tema por tu cuenta, y trata cualquier afirmación como material de estudio y no como autoridad cerrada.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando seas capaz de responder, sin ayuda y con tus palabras, a estas preguntas. ¿Qué es una combinación lineal y qué conjunto forman todas las de unos vectores? ¿Qué hace una matriz con la base canónica? ¿Cómo se relaciona el producto escalar con el ángulo y con la perpendicularidad?

Debes poder resolver a mano un sistema de 3 por 3 y decidir si tiene solución, si es única y por qué, usando el rango. Debes poder explicar el balance de dimensiones entre núcleo e imagen. Debes poder calcular los autovalores de una matriz de 2 por 2, hallar sus autovectores y diagonalizarla si procede.

Debes poder plantear un ajuste de una recta por mínimos cuadrados como una proyección y obtener los coeficientes. Debes poder explicar qué es el número de condición y mostrar con un ejemplo un sistema mal condicionado. Debes poder decir cuándo una matriz simétrica es positiva semidefinida y por qué una matriz de covarianzas lo es.

Como prueba final, resuelve la autoevaluación de este bloque sin consultar las respuestas y revísala después. Una puntuación alta indica que estás listo para los bloques que usan el álgebra lineal. Si fallas conceptos, vuelve a la clase correspondiente. Y mientras las clases del bloque no estén desarrolladas ni revisadas por una persona independiente, el cierre es un cierre de estudio personal, no una certificación.

## Referencias

- Gilbert Strang, *Introduction to Linear Algebra*: texto introductorio muy difundido, con énfasis en los cuatro subespacios fundamentales y en las tres miradas de un sistema. Consulta en línea no verificada de la edición vigente.
- Sheldon Axler, *Linear Algebra Done Right*: enfoque teórico centrado en espacios vectoriales y transformaciones lineales, que evita los determinantes en las primeras etapas. Consulta en línea no verificada de la edición vigente.
- Lloyd N. Trefethen y David Bau, *Numerical Linear Algebra*: referencia clásica sobre SVD, QR, condicionamiento y estabilidad. Consulta en línea no verificada.
- Roger A. Horn y Charles R. Johnson, *Matrix Analysis*: referencia avanzada sobre normas, matrices simétricas y positivas semidefinidas. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos de fracciones y de matemáticas: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B03 Funciones y cálculo](../B03/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B05 Lógica y demostración →](../B05/README.md)**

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
