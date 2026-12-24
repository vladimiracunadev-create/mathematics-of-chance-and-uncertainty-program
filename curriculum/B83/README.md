<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 83 — Regresión simbólica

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

**[← B82 Razonamiento matemático](../B82/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B84 IA adversarial y robustez →](../B84/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 83 — Regresión simbólica](../../assets/diagramas/bloques/B83.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

La regresión clásica te pide que elijas la forma de la fórmula y luego busca los números que mejor la ajustan. Tú decides que la relación es una recta, y el método calcula la pendiente y la ordenada. La regresión simbólica da un paso más audaz. Busca a la vez la forma de la fórmula y sus números. Parte de un conjunto de datos y pregunta: ¿qué expresión matemática, escrita con sumas, productos, potencias o funciones conocidas, reproduce lo que veo?

La palabra «simbólica» importa. El resultado no es una caja negra con miles de pesos internos. Es una expresión que puedes leer, derivar, comprobar con unidades y discutir con otra persona. Si el método devuelve que la distancia recorrida es la mitad de la aceleración por el tiempo al cuadrado, tienes algo que se puede interpretar. Por eso la regresión simbólica atrae a quien quiere descubrir leyes y no solo predecir.

Ese atractivo trae un peligro, y el bloque entero gira en torno a él. Con suficiente libertad, una búsqueda puede encontrar una fórmula que encaje con los datos por pura casualidad. La justificación del bloque lo dice sin rodeos: la regresión simbólica debe distinguir el descubrimiento de una ley del ajuste accidental. Aprender a hacer esa distinción es la meta.

El bloque se organiza en tres movimientos. El primero presenta las piezas: árboles de expresión, operadores, restricciones dimensionales, complejidad y parsimonia. El segundo introduce el contacto con el mundo real: ruido, validación, extrapolación, descubrimiento de leyes y falsación. El tercero profundiza en la maquinaria y en sus límites: el espacio de expresiones, las gramáticas, la búsqueda evolutiva, la optimización de parámetros, la frontera entre error y complejidad, la identificabilidad, la comparación con la regresión clásica, los contraejemplos, las pruebas formales de identidades y los resultados negativos.

Este documento es una guía de estudio. Explica con calma qué se estudia en cada clase, cómo se conectan las ideas y qué se espera que domines al final. Los ejemplos numéricos se han comprobado con código antes de escribirse. Los datos son sintéticos o proceden de valores astronómicos muy conocidos, y se rotulan como tales.

Una advertencia sobre el estado del trabajo. El temario de las veintiséis clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio del temario, no un conjunto de clases terminadas ni revisadas por una persona independiente.

Una segunda advertencia, esta de contenido. Este bloque trata de ciencia y de datos, no de juegos de azar. Cuando aparezcan sorteos, será para mostrar lo que una fórmula no puede hacer: ninguna búsqueda de expresiones, ni clásica ni basada en inteligencia artificial o computación cuántica, predice un sorteo genuinamente aleatorio. Lo retomaremos con un ejemplo numérico más adelante.

## Por qué está en ese lugar de la ruta

El bloque tiene tres prerrequisitos y cada uno aporta una pieza distinta. De [B03](../B03/README.md), dedicado a funciones y cálculo, viene el lenguaje de las expresiones: qué es una función, cómo se compone, cuál es su dominio y cómo se comporta una exponencial o un logaritmo. Sin eso, un árbol de expresión es un dibujo sin significado.

De [B25](../B25/README.md), dedicado a regresión y causalidad, viene la idea de ajustar un modelo a datos con ruido, de mirar residuos y de desconfiar de las correlaciones. La regresión simbólica es, en buena parte, una regresión con un abanico enorme de formas posibles. Todo lo que aprendiste sobre sobreajuste y sobre la diferencia entre correlación y causa se aplica con más fuerza aquí.

De [B76](../B76/README.md), dedicado al aprendizaje automático, viene la disciplina de entrenar, validar y probar, y la costumbre de compararse siempre con una línea base. Una línea base es un modelo sencillo que sirve de vara de medir. Un método sofisticado que no supera a una recta bien ajustada no ha demostrado nada.

Piensa en un cartógrafo que quiere dibujar un mapa sin haber visto el terreno. Necesita saber geometría (B03), saber cómo se corrigen las mediciones con error (B25) y saber cómo comprobar que el mapa sirve para caminos nuevos (B76). La regresión simbólica pide las tres cosas a la vez.

Hay además una razón de ubicación dentro del programa. La regresión simbólica exige un nivel de cuidado estadístico mayor que el de una regresión lineal, porque el número de fórmulas candidatas crece de forma explosiva. Por eso llega después de haber visto cómo se valida un modelo. Y lo que sigue en la ruta, como el estudio de la robustez de los modelos de inteligencia artificial, se apoya en esa cultura de la falsación: intentar romper lo que has encontrado antes de creértelo.

## Antes de empezar

Necesitas manejar con soltura las funciones elementales: polinomios, potencias, raíces, exponencial y logaritmo. Debes saber evaluar una expresión sustituyendo valores y reconocer cuándo una operación no está definida, como dividir entre cero o tomar el logaritmo de un número negativo. Si has estudiado B03, B25 y B76, ya cuentas con la base.

Tres hábitos te ayudarán desde la primera clase. El primero es dibujar los datos antes de ajustar nada. Una gráfica sencilla suele sugerir más que cualquier algoritmo. El segundo es reservar datos de prueba antes de empezar a buscar, y no tocarlos hasta el final. El tercero es anotar qué esperabas antes de ver el resultado, para poder juzgar con honestidad si te has sorprendido.

El programa usa Python como cuaderno de comprobación. Los fragmentos son cortos y emplean la librería estándar, sobre todo el módulo de matemáticas y el de números aleatorios con semilla fija. No hace falta instalar nada especial. Una semilla fija significa que el generador aleatorio produce siempre la misma secuencia, de modo que tú puedes repetir el experimento y obtener los mismos números.

Algunas convenciones. En el texto, la coma separa la parte entera de la decimal. Dentro del código se usa el punto. Cuando escribimos x al cuadrado queremos decir x multiplicada por sí misma. Cuando hablamos de «MSE» nos referimos al error cuadrático medio: el promedio de los cuadrados de las diferencias entre lo observado y lo predicho. Cada símbolo se explica la primera vez que aparece, y el glosario final recoge los términos con su equivalente en inglés, útil para leer la bibliografía.

Una última distinción que usaremos a lo largo del bloque, porque las afirmaciones sobre estos métodos se mezclan con facilidad. Una cosa es la teoría: lo que se puede demostrar sobre un método. Otra es la simulación: lo que ocurre en un experimento con datos que tú mismo fabricas. Otra es el resultado experimental: lo que se obtiene con datos reales de un fenómeno. Y otra distinta es la afirmación comercial: lo que una empresa o una publicación promete. Conviene rotular cada frase con su categoría. Los resultados de este documento son de simulación y de teoría elemental. No hay en él ningún rendimiento prometido.

## Mapa del bloque

El bloque tiene veintiséis clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que construyen el vocabulario y la actitud crítica: árboles de expresión, operadores, restricciones dimensionales, complejidad, parsimonia, ruido, validación, extrapolación, descubrimiento de leyes y falsación. La segunda, llamada profundización y transferencia, reúne dieciséis clases que explican la maquinaria, sus fallos y sus comparaciones.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  A[Árboles de expresión] --> O[Operadores]
  O --> D[Restricciones dimensionales]
  A --> C[Complejidad]
  C --> P[Parsimonia]
  A --> E[Espacios de expresiones]
  E --> G[Gramáticas y operadores válidos]
  E --> BE[Búsqueda evolutiva]
  BE --> OP[Optimización de parámetros]
  C --> F[Frontera error-complejidad]
  R[Ruido] --> V[Validación]
  V --> X[Extrapolación]
  V --> VF[Validación fuera de muestra]
  X --> XF[Extrapolación y fallos]
  F --> I[Identificabilidad]
  V --> L[Descubrimiento de leyes]
  L --> FA[Falsación]
  FA --> CE[Contraejemplos]
  VF --> RC[Comparación con regresión clásica]
  CE --> RN[Resultados negativos]
  D --> U[Unidades y consistencia]
  L --> S[Relaciones en datos sintéticos]
  S --> PF[Pruebas formales de identidades]
```

La primera figura muestra un árbol de expresión concreto, el de la fórmula (x + 2) · x − 3. Los círculos azules son operadores y los ámbar son hojas, es decir, variables o constantes. A la derecha se resume lo que dice el árbol: tiene siete nodos, cuatro niveles de profundidad, y vale 12 cuando x es 3. Es la imagen que sostiene las primeras clases del bloque.

![Árbol de expresión de (x + 2) · x − 3, con operadores y hojas](../../assets/diagrams/B83/01-arbol-de-expresion.svg)

La segunda figura muestra el tema central del bloque en un caso pequeño. Se generan datos sintéticos a partir de la ley y = 2x² + 1 con ruido. Se ajustan tres modelos de complejidad creciente y se comparan sus errores sobre los datos de entrenamiento y sobre datos reservados. La recta falla en los dos. La parábola acierta en ambos. El polinomio de grado seis mejora un poco más el entrenamiento, pero a cambio de siete parámetros, y extrapola de forma desastrosa. Volveremos a estas cifras en el segundo ejemplo guiado.

![Error de entrenamiento y de prueba de tres modelos de complejidad creciente](../../assets/diagrams/B83/02-frontera-error-complejidad.svg)

Fíjate en que los números de las clases del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que los de la profundización avanzan de uno en uno desde C21. Es un detalle de la numeración heredada del programa y no indica dificultad. Lo que manda es la secuencia de estudio, que es la de la tabla de clases.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B83-C01 — Árboles de expresión](B83-C01.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C03 — Operadores](B83-C03.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C05 — Restricciones dimensionales](B83-C05.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C07 — Complejidad](B83-C07.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C09 — Parsimony](B83-C09.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C11 — Ruido](B83-C11.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C13 — Validación](B83-C13.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C15 — Extrapolación](B83-C15.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C17 — Descubrimiento de leyes](B83-C17.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C19 — Falsación](B83-C19.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C21 — Espacios de expresiones](B83-C21.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C22 — Gramáticas y operadores válidos](B83-C22.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C23 — Complejidad de expresiones](B83-C23.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C24 — Unidades y consistencia dimensional](B83-C24.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C25 — Búsqueda evolutiva](B83-C25.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C26 — Optimización de parámetros](B83-C26.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C27 — Frontera error-complejidad](B83-C27.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C28 — Ruido y errores de medición](B83-C28.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C29 — Identificabilidad](B83-C29.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C30 — Validación fuera de muestra](B83-C30.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C31 — Extrapolación y fallos](B83-C31.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C32 — Comparación con regresión clásica](B83-C32.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C33 — Contraejemplos](B83-C33.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C34 — Descubrimiento de relaciones en datos sintéticos](B83-C34.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C35 — Pruebas formales de identidades](B83-C35.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
| [B83-C36 — Resultados negativos](B83-C36.md) | 📝 ficha (por desarrollar) | B03, B25, B76 |
<!-- clases:fin -->

## Clase por clase

Cada descripción sigue un mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Describe lo que se estudia, no que la clase esté terminada: todas las de este bloque son fichas por desarrollar, tal como indica la tabla anterior.

### B83-C01 — Árboles de expresión

La pregunta es cómo representar una fórmula para que una máquina pueda manipularla. La respuesta es un árbol. Cada nodo interno es un operador, como la suma o el producto, y cada hoja es una variable o una constante. La expresión (x + 2) · x − 3 se convierte en un árbol de siete nodos cuya raíz es la resta. Para evaluarla se empieza por las hojas y se sube hacia la raíz, aplicando cada operador a los valores de sus hijos.

El ejemplo concreto es el de la primera figura del bloque. Con x igual a 3, la suma da 5, el producto da 15 y la resta final da 12. Lo que suele costar es ver que una misma fórmula admite varios árboles equivalentes: x + 2 y 2 + x son árboles distintos que valen lo mismo. Esa multiplicidad será un problema real más adelante. Esta clase conecta de inmediato con operadores (C03) y con complejidad (C07), y es la base del espacio de expresiones.

### B83-C03 — Operadores

Aquí se pregunta qué piezas permitimos en los nodos internos. Los operadores binarios, como suma, resta, producto y división, combinan dos hijos. Los unarios, como el seno, la exponencial, el logaritmo o la raíz cuadrada, actúan sobre uno solo. El conjunto de operadores elegido es una decisión de modelado: definir el menú de la búsqueda.

El ejemplo concreto es la división. Dividir entre cero no está definido, y el logaritmo de un número negativo tampoco lo está en los reales. Por eso muchos programas usan versiones protegidas de estas operaciones, que devuelven un valor seguro cuando la entrada no es válida. La dificultad está en que esa protección puede esconder errores y producir fórmulas que parecen buenas por razones artificiales. La clase se conecta con las gramáticas (C22), que fijan qué combinaciones son legales, y con las restricciones dimensionales (C05).

### B83-C05 — Restricciones dimensionales

La pregunta es qué fórmulas tienen sentido físico. Una cantidad tiene dimensiones: longitud, tiempo, masa. Solo se pueden sumar magnitudes de la misma dimensión, y el argumento de una exponencial o de un seno debe ser adimensional, es decir, sin unidades. Esto descarta muchísimas fórmulas antes de mirar un solo dato.

El ejemplo concreto es el péndulo. El periodo en segundos depende de la longitud en metros y de la gravedad en metros por segundo al cuadrado. El cociente longitud entre gravedad tiene unidades de segundo al cuadrado, y su raíz da segundos. Una fórmula que multiplicara longitud por gravedad daría metros cuadrados por segundo al cuadrado, que no es un tiempo. Lo que suele costar es llevar la contabilidad de las unidades con disciplina. La clase conecta con C24, que la amplía a la consistencia de unidades en general.

### B83-C07 — Complejidad

Se pregunta cuánto «cuesta» una fórmula. Hay varias medidas: el número de nodos del árbol, su profundidad, el número de constantes libres o una combinación. La idea es que una fórmula más larga tiene más grados de libertad para ajustarse a casi cualquier cosa, incluido el ruido.

El ejemplo concreto es el árbol de la primera figura, con siete nodos y cuatro niveles. Una expresión equivalente más corta tendría menos nodos. Lo difícil es que no existe una medida única y correcta. Contar nodos ignora que un seno es más «caro» conceptualmente que una suma. La clase prepara la parsimonia (C09) y se prolonga en C23, que trata la complejidad de expresiones con más detalle.

### B83-C09 — Parsimony

Esta clase conserva el término inglés que usa la literatura. La pregunta es cuánto debemos preferir lo simple. El principio de parsimonia, cercano a la navaja de Ockham, dice que entre dos explicaciones que ajustan igual de bien debe preferirse la más simple. En regresión simbólica se traduce en penalizar el tamaño de la fórmula al evaluarla.

El ejemplo concreto: si dos fórmulas tienen el mismo error y una usa tres nodos y la otra treinta, la corta es la candidata natural. Lo que cuesta es justificar el método. La parsimonia es una preferencia razonable, no una garantía de verdad, y la naturaleza no está obligada a ser simple. La clase conecta con complejidad (C07) y con la frontera error-complejidad (C27), donde la penalización se estudia como un compromiso explícito.

### B83-C11 — Ruido

La pregunta es qué pasa cuando los datos no son exactos. Toda medición real lleva un error, y a veces una parte de la variación es genuinamente aleatoria. El ruido es esa parte que ninguna fórmula determinista puede explicar. Un modelo que intente explicarla la memoriza, y deja de servir con datos nuevos.

El ejemplo concreto procede de los ejemplos guiados: se parte de y = 2x² + 1 y se suma un error aleatorio de desviación típica 0,5. Con ese ruido, el mejor modelo posible sigue teniendo un error cercano a 0,25, que es la varianza del ruido. Lo difícil es reconocer ese suelo de error y no perseguirlo. La clase conecta con la validación (C13) y con C28, que distingue el ruido de la medición de otras fuentes de error.

### B83-C13 — Validación

Aquí se pregunta cómo saber si una fórmula funciona de verdad. La respuesta es probarla con datos que no usó para ajustarse. Se separa el conjunto de datos en una parte de entrenamiento y otra de prueba. La fórmula se construye con la primera y se juzga con la segunda. Un error bajo en entrenamiento y alto en prueba delata sobreajuste.

El ejemplo concreto es el de la segunda figura: el grado seis consigue 0,01 en entrenamiento, pero su error de prueba de 0,22 es más de veinte veces mayor. Lo que suele costar es la disciplina: no mirar los datos de prueba mientras se busca. Conecta con la validación fuera de muestra (C30) y con la extrapolación (C15), que es una forma más exigente de prueba.

### B83-C15 — Extrapolación

Se pregunta qué ocurre cuando usamos la fórmula fuera del rango donde se ajustó. Interpolar es predecir entre puntos conocidos. Extrapolar es predecir más allá de ellos. Las fórmulas flexibles pueden comportarse bien dentro del rango y disparatadamente fuera.

El ejemplo concreto: los datos están entre menos dos y dos, y se predice en x igual a 4, donde la ley verdadera da 33. La parábola predice 35,09 y el polinomio de grado seis, 260,23. Lo que cuesta es aceptar que un buen error de prueba dentro del rango no garantiza nada fuera. La clase conecta con C31, que estudia los fallos de la extrapolación, y con la falsación (C19), porque predecir fuera del rango es una de las pruebas más duras.

### B83-C17 — Descubrimiento de leyes

La pregunta es qué distingue una ley de una fórmula que solo ajusta. Una ley se mantiene al cambiar las condiciones, tiene sentido en sus unidades, es simple y predice casos nuevos. El descubrimiento de leyes es el objetivo ambicioso de la regresión simbólica y también su mayor tentación.

El ejemplo concreto es la tercera ley de Kepler, que se retoma en los ejemplos guiados. Con valores aproximados de semieje y periodo de cuatro planetas, una regresión en escala logarítmica da una pendiente de 1,4992, muy cercana a 3/2. Lo difícil es no confundir un ajuste con una ley: la ley exige además contraste y explicación. La clase conecta con la falsación (C19) y con los datos sintéticos (C34).

### B83-C19 — Falsación

Se pregunta cómo intentar romper una fórmula antes de creérnosla. Una hipótesis científica es útil si corre el riesgo de ser refutada. Falsar significa diseñar pruebas en las que, si la fórmula es falsa, tenga muchas probabilidades de fallar: valores extremos, otras unidades, datos de otro laboratorio.

El ejemplo concreto: la ley de Kepler predice que el cuadrado del periodo de Marte es 3,5396 con el semieje de 1,524, y el valor observado es 3,5382, una diferencia relativa de 0,04 %. Que no falle en esta prueba aumenta la confianza, aunque no la vuelve definitiva. Lo que cuesta es que buscar refutaciones va contra la tendencia natural a confirmar. La clase conecta con los contraejemplos (C33) y los resultados negativos (C36).

### B83-C21 — Espacios de expresiones

La pregunta es cuántas fórmulas posibles hay. Si fijamos un menú de operadores y de hojas, el número de árboles con un tamaño dado se puede contar. Con los cuatro operadores aritméticos y las hojas x y 1, hay 16 expresiones con un operador, 256 con dos, 5.120 con tres y 114.688 con cuatro.

El ejemplo concreto está en esas cifras: cada operador añadido multiplica el espacio por un factor grande, y con seis operadores ya hay más de sesenta y nueve millones. Esto se llama explosión combinatoria. Lo difícil es aceptar que no se puede recorrer todo el espacio y que hay que buscar con astucia. La clase conecta con la búsqueda evolutiva (C25) y con las gramáticas (C22).

### B83-C22 — Gramáticas y operadores válidos

Se pregunta cómo imponer reglas a qué árboles se permiten. Una gramática es un conjunto de reglas de formación: una expresión puede ser una variable, una constante, o dos expresiones unidas por un operador. Se pueden añadir restricciones: no anidar más de cierta profundidad, no aplicar el logaritmo a algo que puede ser negativo, o exigir coherencia de unidades.

El ejemplo concreto: una gramática que solo permita el seno sobre argumentos adimensionales evita de entrada fórmulas absurdas y recorta el espacio. Lo que cuesta es equilibrar la libertad con la restricción, porque una gramática demasiado estrecha impide descubrir lo inesperado. La clase conecta con operadores (C03) y con el espacio de expresiones (C21).

### B83-C23 — Complejidad de expresiones

Esta clase profundiza en C07 y pregunta cómo medir bien el tamaño de una fórmula. Se comparan medidas: nodos, profundidad, número de constantes, coste de cada operador. Se estudia además que dos medidas pueden ordenar distinto las mismas fórmulas.

El ejemplo concreto: x multiplicada por x tiene tres nodos, mientras que x al cuadrado tiene tres también si se cuenta el exponente como hoja, pero dos si se considera la potencia como un operador unario. La elección afecta a qué fórmula se considera más simple. Lo que cuesta es decidir con criterio y reportar la medida usada. Conecta con parsimonia (C09) y con la frontera error-complejidad (C27).

### B83-C24 — Unidades y consistencia dimensional

Aquí se pregunta cómo comprobar de forma sistemática que una fórmula respeta las unidades. Cada variable lleva un vector de exponentes de las dimensiones básicas. Sumar exige vectores iguales. Multiplicar suma los exponentes. Dividir los resta. Una función trascendente exige un argumento con todos los exponentes en cero.

El ejemplo concreto es el péndulo de C05, con periodo 2π por la raíz de la longitud entre la gravedad, que da 2,0061 segundos para un metro. Con un cuarto de metro da 1,0030 segundos, la mitad, porque la raíz de un cuarto es un medio. Lo que cuesta es que los datos reales a veces vienen sin unidades claras. La clase amplía C05 y se conecta con la identificabilidad (C29).

### B83-C25 — Búsqueda evolutiva

La pregunta es cómo recorrer un espacio demasiado grande para explorarlo entero. La búsqueda evolutiva, en su forma de programación genética, mantiene una población de árboles. Evalúa cada uno, se queda con los mejores, y genera nuevos mezclando partes de dos árboles, que se llama cruce, o cambiando un nodo al azar, que se llama mutación.

El ejemplo concreto: se parte de cien árboles aleatorios, la mayoría malos. Tras muchas generaciones aparecen fórmulas mejores, aunque nada garantiza que se encuentre la óptima. Lo difícil es que la búsqueda es aleatoria: dos ejecuciones con semillas distintas dan resultados distintos, y hay que repetir y reportar la variación. Conecta con la optimización de parámetros (C26) y con el espacio de expresiones (C21).

### B83-C26 — Optimización de parámetros

Se pregunta cómo ajustar las constantes numéricas de una fórmula cuyo esqueleto ya está elegido. Dada la forma a·x² + b, hay que hallar a y b. Si la expresión es lineal en los parámetros, el ajuste se resuelve de forma exacta. Si no lo es, se usan métodos iterativos que parten de una suposición inicial y mejoran paso a paso.

El ejemplo concreto es el segundo ejemplo guiado: el ajuste de la parábola da coeficientes 0,887, 0,128 y 2,106, que se acercan a los valores verdaderos 1, 0 y 2 sin igualarlos, porque hay ruido. Lo que cuesta es que los métodos iterativos pueden quedarse en un mínimo local. Conecta con la búsqueda evolutiva (C25) y con el ruido (C11).

### B83-C27 — Frontera error-complejidad

La pregunta es cómo presentar el compromiso entre precisión y simplicidad. En lugar de elegir una sola fórmula, se calcula un conjunto de candidatas que no pueden ser superadas a la vez en error y en complejidad. Ese conjunto se llama frontera de Pareto. Quien decide elige un punto de esa frontera.

El ejemplo concreto: con la recta, la parábola y el grado seis, el error de prueba baja de 5,741 a 0,324 y a 0,215. El salto grande ocurre al pasar de dos a tres parámetros. El siguiente, de tres a siete, mejora poco y cuesta mucho, y una buena práctica es detenerse en el «codo». Lo que cuesta es decidir dónde está el codo. Conecta con parsimonia (C09) y con la identificabilidad (C29).

### B83-C28 — Ruido y errores de medición

Esta clase pregunta de dónde viene el error. Se distinguen el ruido de medición, que afecta a lo que observamos, y el error de modelo, que viene de lo que la fórmula no recoge. También se distingue el error en la variable que predecimos del error en las variables de entrada, que suele ser más traicionero.

El ejemplo concreto: si x se mide con error, la relación observada parece más débil de lo real, y la pendiente se subestima. Lo difícil es que los métodos habituales suponen que x es exacta. La clase profundiza en C11 y se conecta con la identificabilidad (C29) y con la validación (C30).

### B83-C29 — Identificabilidad

La pregunta es si los datos determinan de forma única la fórmula. Dos expresiones pueden producir exactamente los mismos valores. Los parámetros pueden estar entrelazados: en la fórmula a · b · x, solo importa el producto a·b, así que con a igual a 2 y b igual a 3, o con a igual a 1 y b igual a 6, el resultado es idéntico.

El ejemplo concreto: con x igual a 5, tanto 2·3·5 como 6·5 dan 30. Ningún dato, por abundante que sea, separará a de b. Lo que cuesta es detectar estas redundancias en fórmulas grandes. La clase se conecta con la complejidad (C23) y con la frontera error-complejidad (C27).

### B83-C30 — Validación fuera de muestra

Aquí se profundiza en C13. Se pregunta cómo diseñar la partición de los datos para que la validación sea honesta. Se estudian las particiones aleatorias, las particiones por rango y la validación cruzada, que reparte los datos en varios bloques y rota cuál se reserva.

El ejemplo concreto: si los datos están ordenados en el tiempo, mezclarlos al azar filtra información del futuro hacia el pasado, y el error de prueba sale demasiado optimista. Hay que separar por orden temporal o por rango. Lo que cuesta es detectar esa fuga de información. La clase conecta con la extrapolación y fallos (C31) y con la comparación con la regresión clásica (C32).

### B83-C31 — Extrapolación y fallos

Esta clase estudia cómo y por qué fallan las fórmulas fuera de su rango. Los polinomios de grado alto oscilan, las exponenciales crecen sin freno, y las divisiones protegidas pueden producir saltos. Se estudia cómo detectar que un punto nuevo está lejos de los datos de ajuste.

El ejemplo concreto es el del polinomio de grado seis, que predice 260,23 donde la ley da 33. Una alerta de rango habría avisado de que x igual a 4 queda fuera del intervalo de ajuste. Lo que cuesta es poner esas alertas en la práctica. Profundiza en C15 y se conecta con los contraejemplos (C33).

### B83-C32 — Comparación con regresión clásica

La pregunta es cuándo vale la pena usar regresión simbólica en lugar de una regresión lineal o polinómica. La comparación honesta usa la misma partición de datos, las mismas métricas y una línea base clásica bien ajustada. Se miden también la interpretabilidad y el coste de cálculo.

El ejemplo concreto: sobre los datos de y = 2x² + 1, una regresión polinómica de grado dos recupera la forma verdadera con tres parámetros. Una búsqueda simbólica compleja no aporta mejora si el esqueleto correcto ya es conocido. Lo que cuesta es resistir la tentación de comparar contra una línea base mal ajustada. Se conecta con C30 y con los resultados negativos (C36).

### B83-C33 — Contraejemplos

Se pregunta cómo construir casos que rompan una fórmula candidata. Un contraejemplo es un dato donde la fórmula falla. Basta uno para refutar una ley universal, mientras que cientos de aciertos no la demuestran. Se estudia cómo buscar contraejemplos en los bordes del dominio, cerca de singularidades y en escalas extremas.

El ejemplo concreto: una fórmula que ajusta bien entre 0 y 1 pero que contiene una división por x tiene un problema evidente en el origen. Un contraejemplo cerca de cero la deja al descubierto. Lo que cuesta es imaginar dónde puede fallar. Conecta con la falsación (C19) y con las pruebas formales (C35).

### B83-C34 — Descubrimiento de relaciones en datos sintéticos

La pregunta es cómo probar un método cuando conocemos la respuesta. Con datos sintéticos, uno mismo fija la ley verdadera, genera datos con ruido controlado y comprueba si el método la recupera. Es el banco de pruebas natural: el único lugar donde se sabe con seguridad cuál era la solución.

El ejemplo concreto: se generan puntos a partir de y = 2x² + 1, se añade ruido, y se observa con qué nivel de ruido el método deja de encontrar la forma correcta. Lo difícil es no extraer conclusiones sobre datos reales a partir de problemas sintéticos demasiado fáciles. Es una simulación, no un resultado experimental. Conecta con descubrimiento de leyes (C17) y con las pruebas formales (C35).

### B83-C35 — Pruebas formales de identidades

Se pregunta cómo demostrar que dos expresiones son iguales para todos los valores y no solo en los datos. Verificar en cien puntos no es una prueba. Una identidad se demuestra por manipulación algebraica o por reglas de reescritura. Se estudia también la simplificación automática de expresiones.

El ejemplo concreto: x multiplicada por x y x al cuadrado son idénticas, y eso se demuestra con la definición de potencia. En cambio, una fórmula que coincide con la ley en cincuenta puntos puede diferir en otros. Lo que cuesta es la rigurosidad de la prueba y reconocer los casos en que la simplificación automática cambia el dominio. Conecta con los contraejemplos (C33) y con la identificabilidad (C29).

### B83-C36 — Resultados negativos

La última clase pregunta qué hacemos cuando no se encuentra nada. Un resultado negativo es una conclusión legítima: con estos datos, este menú de operadores y este presupuesto de búsqueda, no hay una fórmula que supere la línea base. Se estudia cómo documentarlo y por qué es valioso.

El ejemplo concreto: se intenta ajustar una serie de números de un sorteo aleatorio. Cualquier fórmula que lo consiga solo ajusta lo ya ocurrido, y no predice el siguiente sorteo. El resultado correcto es «no hay estructura detectable». Lo que cuesta es publicar o registrar ese resultado sin sentirlo como fracaso. La clase cierra el bloque y conecta con la falsación (C19) y la comparación con la regresión clásica (C32).

## Conceptos clave paso a paso

### Qué es una expresión y por qué conviene verla como árbol

Una expresión matemática es una receta para calcular un número a partir de otros. La forma textual, como (x + 2) · x − 3, engaña porque depende de reglas de precedencia y de paréntesis. El árbol hace explícito el orden: lo que está más abajo se calcula antes.

Esta representación tiene una ventaja decisiva. Es fácil modificar un árbol: se cambia un nodo, se reemplaza un subárbol o se combinan partes de dos árboles. Todo el mecanismo de búsqueda del bloque se apoya en esas operaciones sencillas. Además, medir la complejidad es directo, porque basta contar nodos.

Una analogía útil es el árbol genealógico de una frase: la frase se descompone en partes, cada parte en partes más pequeñas. La analogía llega hasta ahí: en una frase el orden de las palabras importa, mientras que en una suma el orden de los sumandos no cambia el valor.

### Descubrir frente a ajustar

Ajustar es encontrar una fórmula que se acerque a los datos que tienes. Descubrir es encontrar una fórmula que además se mantenga con datos que no tienes. La diferencia está en el futuro. Un ajuste mira hacia atrás. Un descubrimiento mira hacia delante.

Por eso el bloque insiste tanto en la validación y en la falsación. Un buen ajuste es condición necesaria de un descubrimiento, pero nunca suficiente. Si lo fuera, el polinomio que pasa exactamente por todos los puntos sería siempre la ley correcta, y sabemos que no lo es.

Un criterio práctico para saber en qué terreno estás es preguntarte qué evidencia independiente tienes. Si toda la evidencia proviene de los datos con los que buscaste, tienes un ajuste. Si hay datos reservados, condiciones distintas o una explicación teórica que concuerda, empiezas a tener un candidato a ley.

### El compromiso entre error y complejidad

Una fórmula más grande puede reproducir mejor los datos, pero también reproduce mejor el ruido. Este es el compromiso entre error y complejidad. No se resuelve eligiendo siempre lo más simple, ni lo más preciso, sino entendiendo qué se gana y qué se pierde con cada paso.

Imagina que cada parámetro extra es una palanca más para acomodar la fórmula a los datos. Con pocos datos y muchas palancas, se puede acomodar cualquier cosa. La frontera error-complejidad dibuja las mejores fórmulas posibles a cada nivel de tamaño, y permite elegir con los ojos abiertos.

Una regla de uso es buscar el codo: el punto donde añadir complejidad deja de mejorar el error de prueba de forma apreciable. En la segunda figura, ese punto está en la parábola. La recta es demasiado simple, y el polinomio de grado seis gasta cuatro parámetros más para ganar una centésima.

### Dimensiones como filtro previo

Las unidades no son un adorno. Funcionan como un filtro lógico que descarta fórmulas antes de mirar los datos. Si una fórmula suma metros con segundos, es incorrecta por construcción, aunque ajuste bien.

Aplicar el filtro reduce el espacio de búsqueda y mejora la interpretabilidad. Además, introduce conocimiento previo de forma natural: sabes de qué magnitudes depende el fenómeno. Por eso las restricciones dimensionales son una de las ideas más fructíferas del bloque.

Hay un límite. En muchos problemas, como los de datos económicos o de comportamiento, las variables no tienen unidades físicas bien definidas. El filtro dimensional deja de aportar. El bloque lo tiene presente y no lo vende como universal.

### Interpolar frente a extrapolar

Interpolar es predecir dentro del rango de los datos. Extrapolar es hacerlo fuera. Son tareas de dificultad muy distinta. Casi cualquier curva flexible interpola bien. Solo una fórmula que capture la estructura verdadera extrapola bien.

Esta diferencia convierte a la extrapolación en una prueba de descubrimiento. Si una fórmula acierta fuera del rango, es que probablemente refleja algo real. Si falla, probablemente solo aprendió la forma local de los datos. De ahí que la clase de extrapolación y sus fallos sea de las más reveladoras.

### Identificabilidad: ¿los datos pueden decidir?

A veces no es el método el que falla, sino que los datos no contienen la información necesaria. En la fórmula a · b · x, ningún conjunto de datos puede separar a de b. Es un problema de identificabilidad: la pregunta está mal planteada, no mal resuelta.

Reconocerlo ahorra mucho esfuerzo. Antes de buscar una solución, conviene preguntarse si es única. A veces basta reparametrizar, es decir, sustituir a·b por una sola constante c. Otras veces hace falta más información: datos de otro tipo o un experimento que varíe cada factor por separado.

### Qué prueba un resultado y qué no

Un resultado de simulación prueba que el método funciona en las condiciones de la simulación. No prueba que funcione con datos reales. Un resultado experimental prueba algo sobre un fenómeno concreto, con sus condiciones. Un anuncio comercial no prueba nada por sí mismo.

Esta cautela se aplica con especial fuerza a las promesas sobre inteligencia artificial y computación cuántica. Ninguna de las dos predice un sorteo genuinamente aleatorio, porque no hay estructura que aprender. Y cuando se presenta una mejora, la pregunta de control es siempre la misma: ¿frente a qué línea base clásica se midió, con qué datos reservados y repetido cuántas veces?

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirse. Los datos son sintéticos, salvo el caso de los planetas, cuyos valores son aproximaciones muy conocidas que conviene verificar con una fuente primaria. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: evaluar un árbol de expresión

Queremos evaluar (x + 2) · x − 3 para tres valores de x. El árbol tiene siete nodos: tres operadores y cuatro hojas.

Con x igual a 3: la suma da 3 + 2 = 5. El producto da 5 · 3 = 15. La resta da 15 − 3 = 12. Con x igual a 0: la suma da 2, el producto 0 y la resta menos 3. Con x igual a menos 2: la suma da 0, el producto 0 y la resta menos 3.

Observa que menos 2 y 0 dan el mismo valor, menos 3. Esa fórmula no es inyectiva: dos entradas distintas producen la misma salida. Es un detalle que importará cuando se piense en identificabilidad.

```python
f = lambda x: (x + 2) * x - 3
print(f(3), f(0), f(-2))   # 12 -3 -3
```

### Ejemplo 2: ajuste, validación y extrapolación con datos sintéticos

La ley verdadera es y = 2x² + 1. Se toman diecisiete valores de x equiespaciados entre menos dos y dos. Los puntos pares forman el entrenamiento (nueve puntos) y los impares la prueba (ocho puntos). A cada y se le suma ruido gaussiano de desviación 0,5, con una semilla fija igual a 7.

Se ajustan tres polinomios por mínimos cuadrados. La recta da coeficientes 4,397 y 0,128, con error de entrenamiento 9,538 y de prueba 5,741. La parábola da 0,887, 0,128 y 2,106, con errores 0,052 y 0,324. El grado seis da siete coeficientes y errores 0,012 y 0,215.

Lectura: pasar de la recta a la parábola reduce el error de prueba de 5,741 a 0,324. Pasar de la parábola al grado seis lo reduce solo a 0,215, a cambio de cuatro parámetros más. Y fuera del rango: en x igual a 4, la ley da 33, la parábola predice 35,09 y el grado seis predice 260,23. El grado seis, aunque «mejor» en prueba, es el peor extrapolando. Esta comprobación es una simulación, y los valores exactos dependen de la semilla.

```python
import random
random.seed(7)
# se generan los puntos, se ajusta por mínimos cuadrados y se evalúa
# resultados obtenidos: grado 2 -> prueba 0.324; grado 6 -> prueba 0.215
```

### Ejemplo 3: comprobar unidades en el péndulo

El periodo de un péndulo simple de pequeñas oscilaciones es 2π por la raíz de L entre g, donde L es la longitud en metros y g es la gravedad, de unos 9,81 metros por segundo al cuadrado. Comprobamos las dimensiones: L entre g es metros dividido entre metros por segundo al cuadrado, es decir, segundos al cuadrado. Su raíz son segundos. La fórmula es consistente.

Calculamos para L igual a 1 metro: la raíz de 1/9,81 es 0,3193, y por 2π da 2,0061 segundos. Para L igual a 0,25 metros: la raíz de 0,25/9,81 es 0,1596, y por 2π da 1,0030 segundos. Reducir la longitud a la cuarta parte reduce el periodo a la mitad, porque la raíz de un cuarto es un medio.

Una fórmula rival, 2π por L por g, daría metros cuadrados por segundo al cuadrado, que no es un tiempo. Se descarta antes de mirar datos. Este valor de g es aproximado y depende del lugar; para un uso serio debe verificarse con una fuente primaria.

### Ejemplo 4: contar el espacio de expresiones

Con operadores binarios de suma, resta, producto y división y hojas x y 1, contamos árboles con k operadores. El número de formas del árbol es el número de Catalan de k. Cada operador se elige entre cuatro opciones, y hay k + 1 hojas con dos opciones cada una. El total es Catalan(k) por cuatro elevado a k por dos elevado a k + 1.

Con k igual a 1: 1 · 4 · 4 = 16. Con k igual a 2: 2 · 16 · 8 = 256. Con k igual a 3: 5 · 64 · 16 = 5.120. Con k igual a 4: 14 · 256 · 32 = 114.688. Con k igual a 5: 2.752.512, y con k igual a 6: 69.206.016.

El factor de crecimiento entre pasos consecutivos es grande, de 16 a 20 veces o más. Un espacio tan vasto no se recorre entero, y con operadores unarios y constantes continuas, todavía menos. Por eso hacen falta la búsqueda evolutiva y las restricciones de gramática.

```python
from math import comb
c = lambda k: comb(2*k, k) // (k + 1)
print([c(k) * 4**k * 2**(k+1) for k in range(1, 7)])
```

### Ejemplo 5: identificabilidad en a · b · x

Consideramos la fórmula y = a · b · x, con a y b constantes desconocidas. Supón que los datos proceden de y = 30 cuando x = 5. Con a igual a 2 y b igual a 3: 2 · 3 · 5 = 30. Con a igual a 1 y b igual a 6: 6 · 5 = 30. Con a igual a 3 y b igual a 2: (3 · 2) · 5 = 30. Tres pares distintos, el mismo resultado.

La conclusión es que los datos solo determinan el producto, que vale 6. La solución es reparametrizar con una sola constante c igual a a·b. Esa fórmula, c · x, tiene un parámetro menos y es identificable.

Este tipo de redundancia es frecuente en las fórmulas que produce una búsqueda automática, que no tiene motivo para evitar constantes que se multiplican entre sí. Una buena herramienta las simplifica o las avisa.

### Ejemplo 6: la tercera ley de Kepler como caso de descubrimiento

La tercera ley de Kepler afirma que el cuadrado del periodo orbital es proporcional al cubo del semieje mayor. Con semieje a en unidades astronómicas y periodo T en años, T² = a³. Usamos valores aproximados de uso común: Mercurio, a = 0,387 y T = 0,241; Tierra, 1 y 1; Marte, 1,524 y 1,881; Júpiter, 5,204 y 11,86.

Un ajuste lineal de logaritmos, log T contra log a, da una pendiente de 1,4992. Si T² = a³, entonces T = a elevado a 3/2, y la pendiente esperada es 1,5. La coincidencia es notable.

Para falsar con Marte: a³ = 1,524³ = 3,5396, y T² = 1,881² = 3,5382. La diferencia relativa es de 0,04 %. La ley sobrevive a esta prueba. Observa que un conjunto de cuatro puntos no es una demostración, y que los valores son aproximados. Es un caso didáctico de lo que sería un descubrimiento: forma simple, unidades coherentes, coincidencia con datos que no se usaron al proponerla.

```python
a, T = 1.524, 1.881
print(a**3, T**2, abs(a**3 - T**2) / a**3)   # 3.5396 3.5382 0.0004
```

### Ejemplo 7: un polinomio que «explica» un sorteo

Supón cinco números de un sorteo ficticio, numerados del 1 al 49: 12, 7, 31, 3 y 25, en los instantes 1 a 5. Existe un único polinomio de grado cuatro que pasa exactamente por esos cinco puntos. Su error en los datos es cero, el mejor posible.

Ahora pidamos que prediga. En el instante 6 da 382, y en el 7 da 1.542. Son valores imposibles para un sorteo de números entre 1 y 49. El ajuste perfecto no contiene ninguna información sobre el siguiente número, porque los números eran independientes y no había estructura que aprender.

Esto ilustra lo que dice el aviso del bloque: ningún método, ni siquiera uno que use inteligencia artificial o cómputo cuántico, predice un sorteo genuinamente aleatorio. Un error de entrenamiento cero indica solo que había tantos parámetros como datos. Los números son ficticios y no hay aquí ninguna recomendación de juego.

```python
from fractions import Fraction as F
ys = [12, 7, 31, 3, 25]
def L(t):
    s = F(0)
    for i, yi in enumerate(ys):
        p = F(yi)
        for j in range(5):
            if j != i: p *= F(t - (j+1), (i+1) - (j+1))
        s += p
    return s
print(L(6), L(7))   # 382 1542
```

## Errores frecuentes y malentendidos

El primer error es creer que un ajuste excelente demuestra una ley. Un error bajo en los datos de entrenamiento solo dice que la fórmula acomoda esos datos. Se necesita evidencia fuera de ellos. El ejemplo del polinomio que pasa por cinco números aleatorios lo deja claro: error cero y ninguna capacidad de predicción.

El segundo error es medir el éxito con los mismos datos con los que se buscó. Parece obvio, pero ocurre con facilidad cuando los datos se reutilizan durante la búsqueda para afinar el menú de operadores. Cada decisión tomada mirando los datos de prueba los contamina un poco. La regla es reservar un conjunto final que se usa una sola vez.

El tercer error es confundir simple con verdadero. La parsimonia es una guía, no una prueba. A veces la explicación correcta es más compleja de lo que esperábamos. Y a la inversa: una fórmula corta que ajusta bien puede ser una coincidencia, sobre todo si se buscó entre millones de candidatas.

El cuarto error es olvidar cuántas fórmulas se probaron. Si se exploran millones de expresiones y se elige la mejor, es esperable que alguna encaje bien por azar. Es el problema de las comparaciones múltiples: cuantas más hipótesis pruebas, más fácil es que una parezca buena sin serlo. Hay que contar el esfuerzo de búsqueda al juzgar el resultado.

El quinto error es ignorar las unidades. Una fórmula que mezcla magnitudes incompatibles es incorrecta aunque ajuste. Y al revés, aplicar restricciones dimensionales a variables sin unidades definidas, como un índice económico, no aporta filtro real.

El sexto error es extrapolar sin aviso. Una fórmula validada en un rango puede fallar fuera de él. Si el uso previsto incluye valores fuera del rango de ajuste, hay que validar justo ahí, o declarar que no se sabe.

El séptimo error es comparar con una línea base débil. Presentar una mejora frente a una regresión lineal mal ajustada, o sin ajustar, infla el mérito del método. La comparación honesta usa una línea base clásica bien tratada, con los mismos datos y las mismas métricas.

El octavo error es tomar el ruido por señal. Si el error de prueba no baja de cierto suelo, puede que sea el ruido irreducible. Perseguirlo lleva al sobreajuste. En los datos del ejemplo 2, ese suelo ronda 0,25, que es el cuadrado de la desviación 0,5 del ruido, y el error de prueba de la parábola, 0,324, ya está cerca.

El noveno error es creer que la inteligencia artificial o la computación cuántica ven estructura donde no la hay. Ninguna de las dos predice un sorteo genuinamente aleatorio, y una afirmación comercial en sentido contrario debe tratarse como una hipótesis que hay que contrastar, no como un resultado. Siempre se pide la línea base clásica.

El décimo error es descartar los resultados negativos. Que una búsqueda no encuentre nada es información. Registrar con qué datos, qué menú y qué presupuesto se buscó evita que otras personas repitan el esfuerzo y evita autoengaños.

El undécimo error es olvidar que una misma función puede escribirse de muchas formas. Las simplificaciones no siempre son evidentes, y un método que no las detecta cuenta como distintas expresiones que son la misma. Eso infla el espacio y confunde los informes de complejidad.

## Glosario bilingüe

- **Regresión simbólica / symbolic regression**: búsqueda conjunta de la forma y de las constantes de una fórmula que describe los datos.
- **Árbol de expresión / expression tree**: representación de una fórmula con operadores en los nodos internos y variables o constantes en las hojas.
- **Operador / operator**: símbolo que combina valores, como la suma o el seno.
- **Hoja / leaf**: nodo sin hijos; una variable o una constante.
- **Complejidad / complexity**: medida del tamaño de una fórmula, por ejemplo el número de nodos.
- **Parsimonia / parsimony**: preferencia por la fórmula más simple entre las que ajustan igual de bien.
- **Ruido / noise**: variación que ninguna fórmula determinista explica.
- **Sobreajuste / overfitting**: ajuste excesivo a los datos de entrenamiento, que falla con datos nuevos.
- **Validación / validation**: prueba de una fórmula con datos no usados al ajustarla.
- **Extrapolación / extrapolation**: predicción fuera del rango de los datos de ajuste.
- **Falsación / falsification**: intento deliberado de refutar una hipótesis.
- **Consistencia dimensional / dimensional consistency**: coherencia de unidades en una fórmula.
- **Gramática / grammar**: reglas que definen qué expresiones están permitidas.
- **Programación genética / genetic programming**: búsqueda evolutiva sobre programas o árboles.
- **Frontera de Pareto / Pareto front**: conjunto de soluciones que no se pueden mejorar en un criterio sin empeorar otro.
- **Identificabilidad / identifiability**: propiedad de que los datos determinen de forma única los parámetros o la fórmula.
- **Línea base / baseline**: modelo sencillo usado como referencia.
- **Contraejemplo / counterexample**: caso concreto en el que una afirmación general falla.
- **Error cuadrático medio / mean squared error (MSE)**: promedio de los cuadrados de las diferencias entre lo observado y lo predicho.
- **Validación cruzada / cross-validation**: reparto de los datos en bloques que se rotan como conjunto de prueba.

## Al terminar podrás

Al terminar el bloque podrás representar una fórmula como árbol, contar sus nodos y evaluarla a mano. Podrás decidir qué operadores permitir y por qué, y comprobar la consistencia de unidades de una fórmula candidata antes de mirar los datos.

Sabrás distinguir un buen ajuste de un posible descubrimiento. Para ello, reservarás datos de prueba, medirás la extrapolación y diseñarás pruebas pensadas para refutar. Sabrás también calcular el tamaño de un espacio de expresiones y explicar por qué la búsqueda debe ser inteligente.

Podrás presentar un compromiso entre error y complejidad en lugar de una única fórmula, detectar parámetros no identificables y reparametrizarlos. Compararás con honestidad la regresión simbólica con la regresión clásica, usando una línea base bien ajustada y los mismos datos.

Y, quizá lo más importante, sabrás qué no puede afirmarse. No dirás que una fórmula es una ley porque ajusta, no extrapolarás sin aviso, no atribuirás a la inteligencia artificial ni a la computación cuántica capacidades de predecir lo aleatorio, y registrarás los resultados negativos como lo que son: información.

## El hilo entre las clases

El bloque cuenta una historia con cuatro actos. En el primero, aprendes a representar y a restringir. Los árboles de expresión dan la forma, los operadores el menú, las restricciones dimensionales el primer filtro. Todo lo que sigue se apoya en poder escribir una fórmula como un objeto que una máquina manipula.

En el segundo acto aparece el coste. La complejidad y la parsimonia convierten la simplicidad en algo medible. Por primera vez la pregunta no es solo «¿ajusta?» sino «¿cuánto cuesta lo que ajusta?». Esa pregunta reaparece, ya formalizada, en la frontera error-complejidad.

En el tercer acto entra el mundo. El ruido recuerda que los datos son imperfectos. La validación pregunta si el ajuste sobrevive a datos nuevos. La extrapolación lo exige fuera del rango. El descubrimiento de leyes y la falsación ponen un objetivo y un método para alcanzarlo: proponer y tratar de romper.

El cuarto acto es la maquinaria y sus límites. El espacio de expresiones muestra por qué la búsqueda es difícil. La gramática y los operadores válidos la acotan. La búsqueda evolutiva y la optimización de parámetros la ejecutan. La identificabilidad advierte que a veces los datos no deciden. La comparación con la regresión clásica, los contraejemplos, las pruebas formales y los resultados negativos son el control de calidad de todo lo anterior.

Hay un hilo más fino que recorre todo el bloque: la desconfianza organizada. Cada clase añade una manera de equivocarse y una manera de detectarlo. El ruido se detecta con validación. La complejidad con parsimonia. La extrapolación con alertas de rango. La coincidencia casual con falsación y contraejemplos. La redundancia de parámetros con identificabilidad.

Por último, el bloque enlaza con el resto del programa. De [B25](../B25/README.md) hereda la mirada sobre residuos y correlaciones, de [B76](../B76/README.md) la disciplina de entrenar, validar y probar, y de [B03](../B03/README.md) el lenguaje de las funciones. Lo que aquí aprendes sobre falsación y sobre línea base será útil en cualquier bloque posterior que evalúe métodos de inteligencia artificial.

## Debates abiertos y límites

El primer debate es qué cuenta como simple. Contar nodos es cómodo, pero no refleja cuánto cuesta entender una fórmula. Un seno anidado puede ser más difícil de interpretar que tres sumas. No hay una medida universal, y distintas medidas ordenan de forma diferente las mismas fórmulas.

El segundo debate es si la simplicidad es una propiedad del mundo o de nuestra manera de describirlo. Las leyes que más usamos resultan ser compactas, pero esto puede reflejar nuestro sesgo de selección: recordamos las leyes que pudimos descubrir. No hay prueba de que toda ley relevante sea corta.

El tercer debate es entre interpretabilidad y precisión. Una fórmula legible puede rendir menos que un modelo opaco. Elegir depende del propósito: si hay que explicar o decidir con responsabilidad, la legibilidad pesa más. Si solo se quiere predecir, puede pesar menos. Conviene declarar la elección en lugar de esconderla.

El cuarto es el papel del conocimiento previo. Las restricciones dimensionales y las gramáticas introducen supuestos. Ayudan, pero pueden impedir un hallazgo inesperado. Cada restricción es una apuesta, y el método debería permitir relajarla para ver qué cambia.

Entre los límites está el alcance de los datos. Con pocos datos y mucho ruido, ninguna técnica puede separar con seguridad una ley de un ajuste casual. Otro límite es el coste de búsqueda: los espacios son enormes, y los resultados dependen del presupuesto y de la semilla. Informar de una sola ejecución sería engañoso.

Un límite de honestidad científica: la literatura informa de casos de éxito, y los fracasos se publican menos. Esa asimetría puede dar una imagen demasiado optimista de la técnica. Por eso el bloque dedica una clase a los resultados negativos.

Y un límite que merece subrayarse. La regresión simbólica no es una máquina de predecir el azar. Los sorteos genuinamente aleatorios no tienen estructura que descubrir, y cualquier fórmula que parezca encontrarla es un ajuste accidental, como muestra el ejemplo 7. Esto vale igual si la búsqueda la hace un programa clásico, un modelo de inteligencia artificial o un procesador cuántico. En cualquier afirmación sobre estas tecnologías, separa teoría, simulación, resultado experimental y afirmación comercial, y exige siempre la comparación con una línea base clásica.

## Cómo estudiar el bloque

Sigue la secuencia de la tabla de clases, no el orden numérico de los identificadores. Dedica la primera semana a las diez clases del núcleo: son las que construyen el vocabulario. Haz a mano los ejercicios de árboles y de unidades, aunque te parezcan sencillos, porque son la base de las comprobaciones posteriores.

Cuando llegues al ruido y la validación, empieza a trabajar con código. Fija una semilla, genera datos con una ley conocida, separa entrenamiento y prueba, y ajusta modelos de distinta complejidad. Repite con otras semillas y observa cuánto cambian los resultados. Esa variación es parte del aprendizaje.

Adopta una rutina de cuatro preguntas antes de aceptar cualquier fórmula. Primera: ¿respeta las unidades? Segunda: ¿cuánto error tiene con datos que no vio? Tercera: ¿qué pasa fuera del rango? Cuarta: ¿gana a una línea base clásica bien ajustada? Si alguna respuesta es «no lo sé», aún no hay conclusión.

Escribe un cuaderno de resultados negativos. Anota cada búsqueda que no condujo a nada, con los datos, el menú de operadores y el presupuesto. Te servirá de memoria y de freno contra el autoengaño.

Explica en voz alta. Para cada clase, intenta contar a otra persona, o a ti mismo, la pregunta que responde, la idea central y un ejemplo propio. Si no puedes, vuelve al apartado correspondiente de este documento. Y al final de cada fase, contesta la autoevaluación del bloque sin mirar las respuestas.

Por último, pide ayuda cuando una idea se atasque. Un error frecuente es seguir adelante con una duda sin resolver sobre validación o sobre identificabilidad: las clases posteriores las usan sin avisar.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintiséis clases en su secuencia, con los ejercicios hechos. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los siete ejemplos guiados de este documento, justificando cada paso.

Como prueba final, intenta lo siguiente sin mirar. Dibuja el árbol de una fórmula dada y evalúalo. Comprueba las unidades de una fórmula de física elemental. Cuenta cuántas expresiones hay con tres operadores en un menú dado. Explica por qué un polinomio de grado alto que pasa por todos los puntos no demuestra nada. Explica qué haría falta para tratar una fórmula como candidata a ley. Si lo logras con calma y con comprobación, estás listo para el siguiente bloque.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas. Las veintiséis clases de B83 son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

## Referencias

- Koza, J. R., *Genetic Programming: On the Programming of Computers by Means of Natural Selection*, MIT Press: obra clásica que introdujo la programación genética sobre árboles. Consulta en línea no verificada de la edición concreta.
- Schmidt, M. y Lipson, H., «Distilling Free-Form Natural Laws from Experimental Data», *Science*: artículo sobre el descubrimiento automático de leyes a partir de datos experimentales. Consulta en línea no verificada de los detalles de publicación.
- Udrescu, S.-M. y Tegmark, M., «AI Feynman: A physics-inspired method for symbolic regression», *Science Advances*: propone usar simetrías y análisis dimensional para guiar la búsqueda. Consulta en línea no verificada.
- Cranmer, M., «Interpretable Machine Learning for Science with PySR and SymbolicRegression.jl»: documento técnico sobre una herramienta abierta de regresión simbólica. Consulta en línea no verificada.
- Hastie, T., Tibshirani, R. y Friedman, J., *The Elements of Statistical Learning*, Springer: referencia general sobre ajuste, validación y sobreajuste. Consulta en línea no verificada de la edición.
- Kepler, J., *Harmonices Mundi*: fuente histórica de la tercera ley del movimiento planetario. Consulta en línea no verificada de la edición.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B82 Razonamiento matemático](../B82/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B84 IA adversarial y robustez →](../B84/README.md)**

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
