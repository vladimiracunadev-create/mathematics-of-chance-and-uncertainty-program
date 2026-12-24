<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 29 — Medida y ergodicidad

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 231 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-231-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B28 Caos y dinámica](../B28/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B30 Riesgos extremos →](../B30/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 29 — Medida y ergodicidad](../../assets/diagramas/bloques/B29.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Hasta ahora, en el programa, la probabilidad se ha calculado sobre situaciones que se pueden contar: un dado, una moneda, una urna con bolas. Este bloque da un paso más. Pregunta cómo se puede hablar de probabilidad cuando los resultados posibles no se pueden enumerar uno por uno, por ejemplo cuando un número se elige al azar dentro de un intervalo. Y pregunta también qué significa, de verdad, la frase «a la larga el promedio se estabiliza».

Para responder hace falta una herramienta nueva: la teoría de la medida. Una medida es una manera de asignar «tamaño» a ciertos conjuntos. La longitud mide intervalos, el área mide figuras planas, el conteo mide conjuntos finitos. Una medida de probabilidad es la que asigna tamaño uno al conjunto de todos los resultados posibles. Verás que con tres ingredientes muy sobrios (un conjunto de resultados, una familia de eventos permitidos y una regla que mide) se reconstruye toda la probabilidad que ya conoces y mucha más.

La primera mitad del bloque construye ese lenguaje. Aparecen las sigma-álgebras, que son las familias de eventos a los que se les puede dar probabilidad. Aparecen las medidas, la integración, la esperanza condicional y los teoremas que permiten intercambiar un límite con una integral. La segunda mitad usa el lenguaje para estudiar sistemas que evolucionan en el tiempo: qué es una medida que no cambia al avanzar el sistema, qué significa que un sistema sea ergódico, qué dice el teorema de Birkhoff y qué ocurre cuando la ergodicidad falla.

La justificación del bloque en el programa es doble. Primero, formalizar la probabilidad sobre espacios generales. Segundo, corregir la interpretación de largo plazo. Esta segunda parte es la más práctica. Mucha gente cree que el promedio de lo que le pasa a una persona a lo largo del tiempo coincide con el promedio de lo que le pasa a mucha gente en un instante. A veces es verdad. A veces no. La ergodicidad es el nombre técnico de la condición que decide cuándo sí.

Este documento es una guía de estudio. No reemplaza a las clases, pero explica con calma lo que se estudia en ellas, cómo se conectan y qué se espera que domines al final. Aviso de honestidad sobre el estado del trabajo: el temario de las veintisiete clases está revisado, pero todas ellas son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Nada de lo que sigue debe leerse como una clase terminada ni como un texto revisado por una persona ajena al proyecto.

Un último comentario sobre el tono. La teoría de la medida tiene fama de árida. Aquí se enseña al revés: primero la intuición, luego la definición, después un ejemplo con cifras comprobadas y, al final, el error típico. Cuando un símbolo aparezca por primera vez, se explicará con palabras.

## Por qué está en ese lugar de la ruta

B29 tiene cuatro prerrequisitos de bloque: [B03](../B03/README.md), que enseña funciones y cálculo; [B06](../B06/README.md), que enseña conjuntos y relaciones; [B18](../B18/README.md), que presenta las variables aleatorias; y [B27](../B27/README.md), que reúne los teoremas límite. Cada uno aporta una pieza concreta.

De B06 viene el lenguaje de conjuntos: unión, intersección, complemento y familias de conjuntos. Una sigma-álgebra es, simplemente, una familia de conjuntos con reglas de cierre, así que sin ese vocabulario el bloque no arranca. De B03 vienen las funciones, los límites y las sumas infinitas. La integral de Lebesgue se entiende mejor si antes se ha visto la integral de Riemann y se ha sentido que a veces se queda corta. De B18 viene la idea de variable aleatoria como función que asigna un número a cada resultado. En este bloque esa idea gana precisión: una variable aleatoria es una función medible. De B27 vienen la ley de los grandes números y el teorema central del límite. Aquí se verá qué hay detrás de ellos y por qué el caso de datos no independientes necesita otra herramienta.

El bloque está al final de una larga cadena de formación porque es una reescritura rigurosa de lo ya aprendido. Piensa en un edificio que se ha usado durante meses y al que ahora se revisan los cimientos. Todo lo que se hacía a mano, con permisos implícitos, se vuelve a decir con todas las condiciones a la vista. Eso permite saber exactamente cuándo un resultado es válido y cuándo se está abusando de él.

Hay también una razón de seguridad intelectual. Cuando un modelo de riesgo promedia resultados a lo largo del tiempo, o promedia entre muchos individuos, está usando sin decirlo una hipótesis ergódica. Si la hipótesis es falsa, la cifra puede ser correcta como promedio del grupo y engañosa para quien vive una sola trayectoria. Los bloques posteriores que tratan de procesos estocásticos, de riesgo y de decisión a largo plazo suponen que ya sabes distinguir ambos promedios. B29 es el lugar donde se aprende a hacerlo con precisión.

## Antes de empezar

No necesitas saber teoría de la medida. Sí conviene traer cuatro hábitos y unas pocas ideas.

Primer hábito: escribir con claridad qué conjunto de resultados estás considerando. En probabilidad elemental ese conjunto casi nunca se nombra. Aquí se nombra siempre y se le da una letra mayúscula griega, omega. Cada elemento de omega es un resultado posible, como «sale el cinco» o «el número elegido es 0,37».

Segundo hábito: distinguir un resultado de un evento. Un resultado es un punto de omega. Un evento es un subconjunto de omega, como «sale un número par». El tamaño que asigna una medida se refiere siempre a eventos, no a puntos sueltos. Eso explica una rareza que verás pronto: en un intervalo, cada punto individual tiene probabilidad cero y, aun así, algo ocurre.

Tercer hábito: comprobar con un ejemplo finito antes de fiarte de una afirmación general. La mayoría de las ideas del bloque se pueden probar con un dado de cuatro caras o con tres estados de una cadena. Si la idea no funciona ahí, no funcionará en el caso infinito.

Cuarto hábito: calcular con código cuando haya números. En el bloque se usa Python como cuaderno de verificación, en fragmentos muy cortos. Se emplean el módulo de fracciones exactas y, para simulaciones, el generador de números pseudoaleatorios de la biblioteca estándar. No hace falta programar: basta con leer el resultado y compararlo con el tuyo.

Sobre notación: la coma es el separador decimal en el texto y el punto en el código. Un conjunto con elementos se escribe entre llaves. La palabra «casi seguro» se explicará en cuanto aparezca. Los símbolos matemáticos se describen con palabras la primera vez, y el glosario final recoge cada término con su equivalente en inglés, útil para leer las fuentes originales.

## Mapa del bloque

El bloque tiene veintisiete clases en dos fases. La primera, núcleo conceptual, reúne diez clases que van de la sigma-álgebra a la no ergodicidad. Es un recorrido completo, pero rápido, de la idea al teorema. La segunda, profundización y transferencia, reúne diecisiete clases que detallan la teoría de la medida (conjuntos de Borel, medidas exteriores, medida de Lebesgue, funciones medibles, integral, teoremas de convergencia, medidas producto, Radon-Nikodym) y ejemplos y matices de la ergodicidad.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas significan «ayuda a entender a».

```mermaid
flowchart TD
  SA[Sigma-álgebras] --> ME[Medidas]
  ME --> MP[Medida de probabilidad]
  SA --> FM[Funciones medibles]
  FM --> IN[Integración]
  MP --> IN
  IN --> CD[Convergencia dominada]
  IN --> EC[Esperanza condicional]
  CD --> EC
  MP --> MI[Medida invariante]
  MI --> ER[Ergodicidad]
  ER --> BI[Teorema de Birkhoff]
  ER --> NE[No ergodicidad]
  ME --> LE[Medida de Lebesgue]
  LE --> IL[Integral de Lebesgue]
  IL --> CM[Convergencia monótona y Fatou]
  CM --> CD
  ME --> PF[Producto y Fubini]
  ME --> RN[Radon-Nikodym]
  RN --> EF[Esperanza condicional formal]
  BI --> CE[Ergódico en cadenas]
  NE --> EJ[Ejemplos no ergódicos]
  CE --> EE[Ergodicidad y estacionariedad]
```

La primera figura es un mapa visual de las veintisiete clases en el orden en que se estudian. La fase uno aparece en ámbar y ocupa dos filas. La fase dos aparece en azul y ocupa tres. Cada recuadro lleva el número de orden y el código de la clase, y se lee por filas de izquierda a derecha.

![Mapa de las veintisiete clases del bloque en dos fases](../../assets/diagrams/B29/01-mapa-de-clases.svg)

Fíjate en un detalle de la numeración. Los códigos del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19), y los de la profundización avanzan de uno en uno (C21 a C37). Es una herencia de cómo se numeró el temario original. No indica dificultad. Lo que manda es la secuencia de estudio, que es la del mapa y la de la tabla de clases.

La segunda figura resume la idea más importante de la segunda mitad del bloque: la diferencia entre promediar a lo largo del tiempo y promediar a lo largo del espacio. A la izquierda hay un giro irracional del círculo, donde la órbita acaba por llenarlo. A la derecha hay un giro de media vuelta, donde la órbita salta entre dos puntos. Volveremos sobre ella en la explicación de la ergodicidad y en los ejemplos guiados.

![Giro irracional frente a giro de media vuelta: promedio temporal y espacial](../../assets/diagrams/B29/02-promedio-temporal-y-espacial.svg)

En el panel izquierdo, el arco rojo es el evento que nos interesa: que el punto caiga entre cero y un cuarto. Su medida es un cuarto. Si se sigue la órbita durante mucho tiempo, la fracción de instantes en que cae dentro del arco tiende a un cuarto, sea cual sea el punto de salida. En el panel derecho no pasa eso. El mismo arco se visita la mitad del tiempo o nunca, según desde dónde se empiece. La medida uniforme es invariante en los dos casos. Lo que cambia es que a la derecha existen partes del círculo que el movimiento no mezcla con el resto.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B29-C01 — Sigma-álgebras](B29-C01.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C03 — Medidas](B29-C03.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C05 — Medida de probabilidad](B29-C05.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C07 — Integración](B29-C07.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C09 — Esperanza condicional](B29-C09.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C11 — Convergencia dominada](B29-C11.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C13 — Medida invariante](B29-C13.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C15 — Ergodicidad](B29-C15.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C17 — Teorema de Birkhoff](B29-C17.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C19 — No ergodicidad](B29-C19.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C21 — Álgebras y sigma-álgebras generadas](B29-C21.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C22 — Conjuntos medibles de Borel](B29-C22.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C23 — Medidas exteriores](B29-C23.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C24 — Medida de Lebesgue](B29-C24.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C25 — Funciones medibles](B29-C25.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C26 — Integral de Lebesgue](B29-C26.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C27 — Teorema de convergencia monótona](B29-C27.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C28 — Lema de Fatou](B29-C28.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C29 — Medidas producto y Fubini](B29-C29.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C30 — Continuidad absoluta](B29-C30.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C31 — Radon-Nikodym](B29-C31.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C32 — Esperanza condicional formal](B29-C32.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C33 — Transformaciones que preservan medida](B29-C33.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C34 — Teorema ergódico en cadenas](B29-C34.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C35 — Ergodicidad frente a estacionariedad](B29-C35.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C36 — Ejemplos no ergódicos](B29-C36.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
| [B29-C37 — Medidas singulares y eventos nulos](B29-C37.md) | 📝 ficha (por desarrollar) | B03, B06, B18, B27 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue un guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar: lo que sigue es el temario revisado, no el texto de una clase terminada.

### B29-C01 — Sigma-álgebras

La pregunta de esta clase es cuáles son los eventos a los que tiene sentido asignar probabilidad. Con un dado la respuesta es fácil: cualquier subconjunto de los seis resultados. Con infinitos resultados, permitir cualquier subconjunto trae paradojas, y por eso se escoge una familia más modesta. Esa familia se llama sigma-álgebra y debe cumplir tres reglas: contiene al conjunto total, contiene el complemento de cada evento que contiene, y contiene la unión de cualquier sucesión de eventos que contiene.

Un ejemplo breve: en un dado de cuatro caras, la familia formada por el conjunto vacío, el total, el evento «sale uno» y su complemento es una sigma-álgebra de cuatro eventos. Dice que solo distingues si salió uno o no. Lo que suele costar es la palabra «sigma», que alude a las uniones contables. Basta recordar que significa «sucesión de infinitos pasos». Esta clase es la base de todas las demás y conecta de inmediato con Medidas y con Funciones medibles.

### B29-C03 — Medidas

Aquí se responde a cómo se le asigna un tamaño a un evento de manera coherente. Una medida es una función que toma eventos y devuelve números no negativos, posiblemente infinitos. Debe cumplir dos condiciones: al conjunto vacío le da cero, y al unir una sucesión de eventos que no se solapan, el tamaño del conjunto es la suma de los tamaños. A esa segunda condición se la llama aditividad numerable.

Un ejemplo breve: la medida de contar da a cada conjunto finito el número de sus elementos. Con ella, el tamaño del conjunto de números pares menores que diez es cinco. La longitud de intervalos es otra medida, y la clase pregunta qué tienen en común las dos. Lo que suele costar es aceptar que una medida puede valer infinito. Conecta con Medida de probabilidad, que es el caso particular donde el total vale uno, y con Medida de Lebesgue, que formaliza la longitud.

### B29-C05 — Medida de probabilidad

Esta clase responde a qué añade la probabilidad a la idea general de medida. La respuesta es corta: exige que el conjunto de todos los resultados mida uno. Con eso, todas las reglas conocidas de probabilidad se deducen. La probabilidad del complemento es uno menos la del evento. La de una unión es la suma menos la de la intersección. Si un evento está contenido en otro, su probabilidad no es mayor.

Un ejemplo breve: en un dado equilibrado, el evento «par» tiene probabilidad un medio, el evento «al menos cuatro» también, y su unión tiene probabilidad dos tercios, porque comparten dos resultados, el cuatro y el seis. La clase presenta además la continuidad de la probabilidad: si los eventos crecen uno dentro de otro, la probabilidad de la unión es el límite de las probabilidades. Suele costar ver que esa propiedad no es un añadido, sino una consecuencia de la aditividad numerable. Conecta con el bloque de probabilidad elemental y con Integración.

### B29-C07 — Integración

La pregunta es cómo se promedia una función respecto a una medida. La idea es sencilla: se parte de funciones que toman pocos valores, se calcula su promedio como la suma de cada valor por el tamaño del conjunto donde lo toma, y después se aproxima una función cualquiera por esas simples. La integral resultante es un promedio ponderado por la medida.

Un ejemplo breve: una función que vale dos sobre un conjunto de tamaño un tercio y cinco sobre otro de tamaño dos tercios tiene integral dos por un tercio más cinco por dos tercios, es decir, doce tercios, o cuatro. Cuando la medida es una probabilidad, esa integral es la esperanza. Lo que suele costar es dejar de pensar en «área bajo la curva» y pensar en «promedio ponderado». Conecta con Funciones medibles, con Esperanza condicional y con los teoremas de convergencia.

### B29-C09 — Esperanza condicional

Esta clase responde a cuál es el mejor resumen de una variable cuando solo conoces parte de la información. Si sabes si salió par o impar en un dado, tu mejor estimación del resultado es el promedio dentro de cada grupo. La esperanza condicional generaliza eso: es una variable aleatoria nueva, que depende solo de la información disponible y que reparte el promedio de forma consistente.

Un ejemplo breve: para un dado equilibrado, si sabes que salió impar, el promedio de uno, tres y cinco es tres. Si sabes que salió par, el promedio de dos, cuatro y seis es cuatro. La esperanza condicional vale tres o cuatro según el grupo, y su promedio total es tres y medio, igual que el del dado. Esa propiedad se llama ley de la esperanza total. Lo que suele costar es entender que el resultado es una variable y no un número. Conecta con Sigma-álgebras, porque «información» se modela con ellas, y con Esperanza condicional formal.

### B29-C11 — Convergencia dominada

La pregunta es cuándo se puede intercambiar un límite con una integral. En general no se puede, y la clase empieza mostrándolo con un ejemplo. El teorema de convergencia dominada da una condición suficiente: si las funciones convergen punto a punto y todas quedan por debajo en valor absoluto de una misma función integrable, el límite de las integrales es la integral del límite.

Un ejemplo breve: una función que vale n sobre un intervalo de longitud un n-ésimo tiene siempre integral uno, pero tiende a cero en cada punto. La integral del límite es cero y el límite de las integrales es uno. No hay función dominante integrable, y por eso falla el intercambio. Lo que suele costar es encontrar la dominante en un caso concreto. Conecta con Convergencia monótona, con Lema de Fatou y con las leyes de los grandes números.

### B29-C13 — Medida invariante

Esta clase responde a qué significa que una medida «no cambie» cuando el sistema avanza un paso. Se parte de una transformación, una regla que lleva cada punto del conjunto de resultados a otro punto. Una medida es invariante si el tamaño de un evento coincide con el tamaño del conjunto de puntos que, tras un paso, caen en él.

Un ejemplo breve: el giro del círculo en un ángulo fijo conserva la longitud, de modo que la longitud es una medida invariante. Otro ejemplo: una cadena de Markov con dos estados y probabilidades de transición dadas tiene una distribución estacionaria, que es una medida invariante en el espacio de estados. Lo que suele costar es distinguir invariante de estacionario. En una cadena de Markov son lo mismo, pero en general conviene mirar el espacio donde vive la medida. Conecta con Transformaciones que preservan medida y con Ergodicidad.

### B29-C15 — Ergodicidad

La pregunta es cuándo un sistema es «indivisible» desde el punto de vista de la medida. Un conjunto es invariante si el movimiento lo deja en sí mismo. Un sistema es ergódico si todo conjunto invariante tiene medida cero o medida total. Dicho en cristiano: no se puede partir el sistema en dos regiones de tamaño positivo que nunca se comuniquen.

Un ejemplo breve: el giro de media vuelta del círculo no es ergódico, porque la unión de los intervalos de cero a un cuarto y de un medio a tres cuartos queda en sí misma tras el giro, y mide un medio: ni cero ni uno. El giro por un ángulo irracional sí es ergódico. Lo que suele costar es la definición, que habla de conjuntos invariantes y no de trayectorias. Conecta con Medida invariante, con el teorema de Birkhoff y con No ergodicidad.

### B29-C17 — Teorema de Birkhoff

Esta clase responde a por qué el promedio a lo largo del tiempo tiene límite. El teorema dice que, para una transformación que conserva una medida de probabilidad y para una función integrable, el promedio de la función a lo largo de la órbita converge casi seguro. Si además el sistema es ergódico, el límite es una constante: el promedio de la función respecto de la medida.

Un ejemplo breve: en el giro irracional del círculo, la fracción de instantes que el punto pasa en el arco de cero a un cuarto tiende a un cuarto. Es la ley de los grandes números, pero sin exigir independencia. Lo que suele costar es la expresión «casi seguro», que admite un conjunto excepcional de medida cero, y entender qué pasa cuando el sistema no es ergódico: el límite existe, pero depende del punto de partida. Conecta con Ergodicidad y con Teorema ergódico en cadenas.

### B29-C19 — No ergodicidad

La pregunta es qué falla, y qué se aprende, cuando un sistema no es ergódico. Si hay un conjunto invariante de medida intermedia, la trayectoria que empieza dentro de él nunca sale. El promedio temporal depende entonces de en qué parte del sistema se haya empezado, y no coincide con el promedio sobre el espacio completo.

Un ejemplo breve: se escoge al azar una de dos monedas, una con probabilidad de cara de un quinto y otra de cuatro quintos, y después se lanza la elegida muchas veces. La proporción de caras tiende a un quinto o a cuatro quintos, pero el promedio sobre ambos mundos es un medio, un valor que ninguna trayectoria alcanza. Lo que suele costar es aceptar que el promedio del conjunto describa a nadie. Conecta con Ejemplos no ergódicos y con Ergodicidad frente a estacionariedad.

### B29-C21 — Álgebras y sigma-álgebras generadas

Esta clase responde a cómo se construye la sigma-álgebra mínima que contiene ciertos eventos de interés. Si solo quieres distinguir algunos conjuntos, la sigma-álgebra generada es la familia más pequeña que los contiene y cumple las reglas de cierre. Antes de llegar a ella se estudian las álgebras, que se parecen a las sigma-álgebras pero solo exigen uniones finitas.

Un ejemplo breve: con cuatro resultados y los conjuntos «el uno» y «el dos o el tres», la sigma-álgebra generada tiene ocho eventos, correspondientes a las ocho uniones posibles de tres bloques, el uno, el dos y tres juntos, y el cuatro. Suele costar ver que se trata de «cerrar» una familia añadiendo lo que haga falta. Conecta con Sigma-álgebras y con Conjuntos de Borel.

### B29-C22 — Conjuntos medibles de Borel

La pregunta es cuál es la sigma-álgebra natural sobre la recta real. Los conjuntos de Borel son los que se obtienen a partir de los intervalos abiertos tomando complementos y uniones numerables. Contienen a los intervalos, a los puntos, a los conjuntos abiertos y cerrados y a muchos conjuntos más complicados.

Un ejemplo breve: el conjunto de los números racionales entre cero y uno es de Borel, porque es una unión numerable de puntos. Lo que suele costar es la sensación de que los conjuntos de Borel son «todos». No lo son, pero casi cualquier conjunto que aparezca en una aplicación lo es. Conecta con Sigma-álgebras generadas, con Medida de Lebesgue y con Funciones medibles.

### B29-C23 — Medidas exteriores

Esta clase responde a cómo se extiende una noción de tamaño, definida solo para figuras sencillas, a conjuntos mucho más complicados. La idea es cubrir el conjunto con figuras sencillas y quedarse con el menor tamaño total posible de las coberturas. Eso da una medida exterior, que asigna tamaño a todos los conjuntos pero no es aditiva en general.

Un ejemplo breve: para medir un conjunto de puntos aislados, se cubre cada punto con un intervalo diminuto, de longitud cada vez más pequeña, y la suma total se puede hacer tan pequeña como se quiera. La medida exterior es cero. Lo que suele costar es el criterio de Carathéodory, que dice qué conjuntos se portan bien. Conecta con Medida de Lebesgue y con Medidas singulares y eventos nulos.

### B29-C24 — Medida de Lebesgue

La pregunta es cómo definir una longitud, un área o un volumen que funcione para conjuntos muy irregulares. La medida de Lebesgue es la extensión natural de la longitud de intervalos. Da a cada intervalo su longitud, es invariante por traslaciones y es completa: todo subconjunto de un conjunto de medida cero también se puede medir.

Un ejemplo breve: el conjunto de los números racionales del intervalo de cero a uno es contable y por eso su medida de Lebesgue es cero, aunque esté pegado a cada punto del intervalo. La medida del conjunto de los irracionales del mismo intervalo es uno. Lo que suele costar es aceptar que un conjunto «denso» pueda ser despreciable. Conecta con Medidas exteriores, con Integral de Lebesgue y con Continuidad absoluta.

### B29-C25 — Funciones medibles

Esta clase responde a cuáles son las funciones a las que se les puede calcular una integral. Una función es medible si la preimagen de cada intervalo es un evento, es decir, un conjunto de la sigma-álgebra. Con esa condición, preguntas como «¿cuál es la probabilidad de que la función valga más de tres?» tienen sentido.

Un ejemplo breve: la función que vale uno sobre los racionales y cero sobre los irracionales es medible, aunque no sea continua en ningún punto, porque los racionales forman un conjunto de Borel. Lo que suele costar es creer que se necesita una definición exótica. En realidad, casi todas las funciones que se construyen con operaciones habituales y límites son medibles. Conecta con Sigma-álgebras y con Integral de Lebesgue. Una variable aleatoria es, precisamente, una función medible.

### B29-C26 — Integral de Lebesgue

La pregunta es cómo se define la integral de una función general respecto a una medida. La definición avanza en tres pasos: funciones simples, funciones no negativas por aproximación desde abajo y funciones cualesquiera separando su parte positiva de su parte negativa. La diferencia con la integral de Riemann es que se parte el eje vertical, el de los valores, y no el horizontal.

Un ejemplo breve: la función que vale uno sobre los racionales y cero sobre los irracionales no tiene integral de Riemann en el intervalo de cero a uno, pero tiene integral de Lebesgue igual a cero. Lo que suele costar es la analogía de contar monedas: Riemann las cuenta según el orden en que aparecen, Lebesgue las agrupa por valor. Conecta con Integración, con Convergencia monótona y con Fatou.

### B29-C27 — Teorema de convergencia monótona

Esta clase responde a cuándo el límite de las integrales de una sucesión creciente es la integral del límite. El teorema dice que, si las funciones son no negativas y crecen, el intercambio siempre es válido, incluso cuando el resultado es infinito. No exige ninguna cota.

Un ejemplo breve: se suma una serie de términos no negativos como si fuera una integral respecto a la medida de contar. El teorema justifica que se pueda sumar por filas o por columnas con el mismo resultado. Lo que suele costar es recordar la condición de que las funciones deben ser no negativas y crecientes. Conecta con Integral de Lebesgue, con Fatou y con Convergencia dominada, que se demuestra a partir de él.

### B29-C28 — Lema de Fatou

La pregunta es qué se puede decir de la integral del límite cuando no hay ni monotonía ni dominación. El lema de Fatou da una desigualdad: la integral del límite inferior de funciones no negativas es menor o igual que el límite inferior de sus integrales. Es decir, al pasar al límite se puede «perder masa», pero nunca ganarla.

Un ejemplo breve: la sucesión de funciones que valen n sobre un intervalo de longitud un n-ésimo tiene integrales iguales a uno y límite puntual cero. La integral del límite, cero, es menor que el límite de las integrales, uno, y la desigualdad es estricta. Lo que suele costar es recordar el sentido de la desigualdad. Conecta con Convergencia monótona, con Convergencia dominada y con la idea de que la masa puede «escaparse al infinito».

### B29-C29 — Medidas producto y Fubini

Esta clase responde a cómo se mide un conjunto de pares cuando cada coordenada tiene su propia medida. La medida producto asigna a un rectángulo el producto de los tamaños de sus lados. El teorema de Fubini permite calcular una integral doble como dos integrales sucesivas, en cualquier orden, bajo condiciones de integrabilidad.

Un ejemplo breve: la probabilidad de que dos dados distintos den un cinco y un tres es un sexto por un sexto, porque la medida del par es el producto. Este es el significado de que dos variables sean independientes. Lo que suele costar es la hipótesis: si la función no es integrable, el orden puede importar. Conecta con Variables aleatorias independientes y con Esperanza condicional formal.

### B29-C30 — Continuidad absoluta

La pregunta es cuándo una medida está «dominada» por otra. Se dice que una medida es absolutamente continua respecto a otra si todo evento que la segunda considera imposible, la primera también. Es una relación de «no inventar sucesos nuevos de la nada».

Un ejemplo breve: una distribución con densidad es absolutamente continua respecto a la medida de Lebesgue, porque cualquier conjunto de longitud cero recibe probabilidad cero. Una distribución que concentra toda su masa en un punto no lo es. Lo que suele costar es distinguir esta noción de la continuidad de una función. Conecta con Radon-Nikodym, que dice cómo se reconstruye la densidad, y con Medidas singulares.

### B29-C31 — Radon-Nikodym

Esta clase responde a si toda medida absolutamente continua tiene una densidad. El teorema de Radon-Nikodym dice que sí, bajo condiciones de finitud: existe una función, llamada derivada de Radon-Nikodym, tal que integrar esa función respecto a la medida de referencia da la otra medida.

Un ejemplo breve: sobre tres resultados, una medida de referencia da probabilidades un medio, tres décimos y un quinto, y otra da un cuarto, un cuarto y un medio. La derivada es el cociente, un medio, cinco sextos y cinco medios. Al promediarla con la primera medida se obtiene uno, como debe ser. Lo que suele costar es ver que una densidad siempre es «relativa a algo». Conecta con Continuidad absoluta, con Esperanza condicional formal y con cambios de medida en estadística.

### B29-C32 — Esperanza condicional formal

La pregunta es cómo se define la esperanza condicional en el caso general, cuando no se puede dividir entre la probabilidad del evento condicionante. La definición pide una variable que sea medible respecto a la información disponible y que tenga la misma integral que la original sobre cada evento de esa información. Su existencia y unicidad casi seguras se obtienen con Radon-Nikodym.

Un ejemplo breve: para un dado y la información «par o impar», la variable que vale tres en los impares y cuatro en los pares cumple la definición, porque sobre el evento «impar» la integral original es la suma de uno, tres y cinco divididos entre seis, o sea un medio, igual que tres por un medio. Lo que suele costar es la abstracción. Conecta con Esperanza condicional, con Radon-Nikodym y con procesos como las martingalas.

### B29-C33 — Transformaciones que preservan medida

Esta clase responde a qué sistemas dinámicos se pueden estudiar con las herramientas del bloque. Una transformación preserva la medida si la probabilidad de un evento es igual a la del conjunto de puntos que caen en él tras un paso. Con esa propiedad, aplicar la transformación una y otra vez genera una sucesión de variables con la misma distribución.

Un ejemplo breve: duplicar un número del intervalo de cero a uno y quedarse con la parte decimal preserva la longitud. Es lo mismo que desplazar los dígitos binarios una posición. Lo que suele costar es ver que la preservación de la medida no implica que el sistema sea simple. Conecta con Medida invariante, con Ergodicidad y con el teorema de Birkhoff.

### B29-C34 — Teorema ergódico en cadenas

La pregunta es qué dice el teorema de Birkhoff para cadenas de Markov. Si la cadena es irreducible y tiene una distribución estacionaria, la fracción de tiempo que pasa en cada estado converge a la probabilidad estacionaria de ese estado, desde casi cualquier punto de partida. Así, la distribución estacionaria se puede estimar con una sola trayectoria larga.

Un ejemplo breve: una cadena con dos estados, que pasa del primero al segundo con probabilidad una décima y del segundo al primero con probabilidad una quinta, tiene probabilidad estacionaria dos tercios y un tercio. Una simulación de un millón de pasos da una fracción de tiempo en el primer estado de 0,6664. Lo que suele costar es la condición de irreducibilidad. Conecta con Cadenas de Markov y con No ergodicidad.

### B29-C35 — Ergodicidad frente a estacionariedad

Esta clase responde a una confusión muy frecuente. Un proceso es estacionario si sus propiedades estadísticas no cambian al desplazarse en el tiempo. Un proceso es ergódico si los promedios temporales coinciden con los de conjunto. Ninguna de las dos cosas implica la otra, pero la estacionariedad es la condición para que la pregunta tenga sentido.

Un ejemplo breve: un proceso que elige una vez una moneda y la lanza siempre es estacionario, pero no es ergódico. Lo que suele costar es memorizar quién implica a quién. La respuesta es que ninguna implica a la otra. Conecta con No ergodicidad, con Ejemplos no ergódicos y con la interpretación de series de datos reales.

### B29-C36 — Ejemplos no ergódicos

La pregunta es cómo reconocer casos en que el promedio de una vida no es el promedio de la población. La clase reúne ejemplos: mezclas de dinámicas, sistemas con regiones aisladas, procesos con estados absorbentes y modelos multiplicativos donde las ganancias se componen en lugar de sumarse.

Un ejemplo breve: una cadena con dos estados absorbentes, donde quien entra en uno no sale, no es ergódica. Si empiezas en el primero, el promedio temporal de estar en él es uno, y si empiezas en el segundo, es cero. Lo que suele costar es llevar esa lección a un contexto financiero o vital sin hacer afirmaciones que el modelo no sostiene. Conecta con No ergodicidad y con los bloques de riesgo y decisión a largo plazo.

### B29-C37 — Medidas singulares y eventos nulos

Esta clase responde a qué ocurre con los conjuntos de medida cero y con las medidas que viven en ellos. Un evento nulo es un evento de probabilidad cero; «casi seguro» significa «salvo en un evento nulo». Una medida singular respecto a otra concentra su masa en un conjunto que la otra considera nulo.

Un ejemplo breve: la distribución de un número que siempre vale tres es singular respecto a la medida de Lebesgue, porque toda su masa está en un punto, que mide cero. Existen también medidas singulares sin átomos, más sutiles. Lo que suele costar es aceptar que un evento de probabilidad cero puede ocurrir. Conecta con Continuidad absoluta, con Radon-Nikodym y con el sentido de «casi seguro» del teorema de Birkhoff.

## Conceptos clave paso a paso

Esta sección recorre las ideas centrales en el orden en que conviene aprenderlas. Cada una parte de una imagen cotidiana, pasa a la definición y termina con un aviso sobre dónde falla la analogía.

### El espacio de resultados y los eventos

Todo empieza con un conjunto de resultados posibles. Se le llama omega y es el «universo» del experimento. Para un dado, omega tiene seis elementos. Para elegir un número al azar entre cero y uno, omega es el intervalo completo, con infinitos elementos. Un evento es un subconjunto de omega: «sale par», «el número elegido es menor que un cuarto».

La palabra clave es «permitido». No todo subconjunto imaginable merece ser tratado como evento. En el caso finito sí lo merece, y no hay dificultad. En el caso del intervalo, existen subconjuntos tan raros que, si se les exigiera tamaño, se llegaría a contradicciones con la propiedad más básica de la longitud. Por eso se decide de antemano qué eventos son permitidos. Esa decisión es la sigma-álgebra.

### La sigma-álgebra como libro de preguntas permitidas

Imagina que la sigma-álgebra es un cuaderno donde están anotadas todas las preguntas que se pueden contestar. Si «¿salió par?» está en el cuaderno, también debe estar «¿salió impar?», porque es la pregunta contraria. Si «¿salió uno?» y «¿salió dos?» están, debe estar «¿salió uno o dos?». Y si hay infinitas preguntas anotadas, la pregunta «¿se cumple al menos una de ellas?» también debe estar. Esas tres exigencias son las reglas de cierre: complemento, unión y, con ellas, intersección.

La analogía tiene un límite útil. Un cuaderno de preguntas hace pensar en información, y de hecho se usa así: una sigma-álgebra más pequeña distingue menos resultados, y modela menos información. Pero la sigma-álgebra no dice qué respuesta es la verdadera. Solo dice qué preguntas pueden plantearse.

Cuando solo interesan unas cuantas preguntas, se construye la sigma-álgebra generada, que es la más pequeña que contiene a las deseadas. En un ejemplo con cuatro resultados y las preguntas «¿es el uno?» y «¿es el dos o el tres?», la sigma-álgebra generada tiene ocho eventos, como se comprueba en los ejemplos guiados. En la recta real, la sigma-álgebra generada por los intervalos abiertos se llama de Borel y es la más usada.

### La medida como regla de tamaño

Una medida es una regla que da un tamaño a cada evento permitido. Debe cumplir tres cosas. Nunca da un número negativo. Da cero al evento imposible. Y si los eventos son disjuntos, el tamaño de la unión es la suma de los tamaños, incluso cuando son infinitos eventos. Esa tercera exigencia, la aditividad numerable, es la que hace potente la teoría.

Conviene ver tres ejemplos para entender la variedad. La medida de contar da a cada conjunto su número de elementos, y vale infinito sobre conjuntos infinitos. La longitud da a cada intervalo su largo. Una medida de probabilidad da a todo el espacio el tamaño uno. Son la misma idea con distinta escala.

Dos consecuencias se usan constantemente. La primera es la monotonía: si un evento está dentro de otro, no mide más. La segunda es la continuidad: si una sucesión de eventos crece, la medida de su unión es el límite de las medidas, y si decrece, la de su intersección es el límite, siempre que la medida inicial sea finita. Con esas dos propiedades se justifican la mayoría de los pasos al límite del bloque.

### La medida de probabilidad y el significado de «casi seguro»

Una medida de probabilidad es una medida cuyo total es uno. Por eso, cuando se habla de «la probabilidad de un evento», se habla del tamaño de ese evento comparado con el todo. Las reglas de la probabilidad elemental no son axiomas aparte: se deducen de las de la medida.

Un concepto delicado es el de evento nulo, que es un evento de probabilidad cero. En un espacio finito con probabilidades positivas, un evento nulo es el vacío y no hay nada más que decir. En un continuo, cada punto es un evento nulo y, sin embargo, el resultado es siempre un punto. Eso no es contradictorio: la suma de infinitos ceros no tiene por qué ser cero cuando los sumandos no son contables. De ahí sale la expresión «casi seguro». Una propiedad se cumple casi seguro si el conjunto de resultados donde falla es un evento nulo.

### Funciones medibles y variables aleatorias

Una función es medible si responde con claridad a preguntas del tipo «¿en qué eventos cae la función dentro de este intervalo?». Formalmente, la preimagen de cualquier conjunto de Borel es un evento. Una variable aleatoria es exactamente eso: una función medible de omega en la recta real. Con esa definición, preguntas como «¿cuál es la probabilidad de que la variable sea menor que tres?» siempre tienen respuesta.

Lo importante es que la medibilidad se conserva en casi todas las operaciones habituales. Sumas, productos, máximos y límites de funciones medibles son medibles. Por eso, en la práctica, casi nunca se comprueba. Se comprueba cuando se construye algo con una opción arbitraria, por ejemplo escoger un representante de cada clase de equivalencia, y entonces sí puede fallar.

### La integral como promedio ponderado

La integral de una función respecto a una medida es el promedio de sus valores, ponderados por el tamaño de los conjuntos donde los toma. Cuando la medida es una probabilidad, se llama esperanza. La construcción es escalonada y conviene recordarla. Primero se define la integral de funciones simples, que toman un número finito de valores. Luego, para una función no negativa, se toma el mayor valor que alcanzan las integrales de simples que quedan por debajo. Por último, una función cualquiera se separa en parte positiva y negativa, y se integra cada una.

La diferencia con la integral de Riemann se explica con una imagen de monedas sobre una mesa. Riemann recorre la mesa de izquierda a derecha y suma el valor de lo que ve en cada tramo. Lebesgue agrupa las monedas por valor, cuenta cuántas hay de cada uno y suma. Cuando la mesa está ordenada, ambos métodos coinciden. Cuando está muy desordenada, el segundo sigue funcionando. La analogía falla en que Lebesgue no cuenta unidades sueltas, sino que mide con la medida elegida cada grupo.

### Intercambiar límites con integrales

Hay tres resultados que responden a una misma pregunta: cuándo se puede pasar un límite dentro de la integral. El primero, convergencia monótona, funciona para sucesiones crecientes de funciones no negativas y no necesita más hipótesis. El segundo, el lema de Fatou, funciona siempre para funciones no negativas, pero solo da una desigualdad: al pasar al límite no se gana masa, aunque sí puede perderse. El tercero, convergencia dominada, funciona cuando todas las funciones quedan acotadas por una misma función integrable y entonces da igualdad.

Para recordarlos, sirve la imagen de un recipiente de agua que se vierte. Con monotonía, cada vez entra más agua y nada se pierde. Con Fatou, el agua puede evaporarse al infinito pero nunca aparece de la nada. Con dominación, hay una tapa que impide que el agua se escape. La imagen falla en que el «agua» que se escapa en el caso de Fatou no se evapora de verdad: se concentra en regiones cada vez más estrechas y altas.

### Medidas producto y Fubini

Cuando se combinan dos experimentos, el espacio de resultados es el de los pares, y la medida natural asigna a cada rectángulo el producto de sus dos lados. A esa medida se la llama producto. Es la forma rigurosa de decir que dos experimentos son independientes: la probabilidad de que ocurran a la vez es el producto de las probabilidades.

El teorema de Fubini dice que, si la función es integrable respecto a la medida producto, se puede integrar primero en una variable y luego en la otra, o al revés, con el mismo resultado. Una variante, el teorema de Tonelli, vale sin integrabilidad cuando la función es no negativa. La advertencia es la de siempre: si no se cumple la hipótesis, el orden puede cambiar la respuesta.

### Continuidad absoluta y derivada de Radon-Nikodym

Una medida es absolutamente continua respecto a otra cuando no asigna tamaño positivo a ningún conjunto que la segunda considera nulo. El teorema de Radon-Nikodym asegura que, bajo condiciones de finitud, existe entonces una función que hace de densidad: integrándola respecto a la segunda medida se recupera la primera. Es el fundamento de las funciones de densidad que ya usabas.

La idea intuitiva es el cociente de tamaños. Si una medida da probabilidad un cuarto a un evento donde otra da un medio, la densidad vale un medio ahí. La derivada de Radon-Nikodym es ese cociente, pero entendido punto a punto. La analogía se rompe cuando la segunda medida da cero y la primera no. Entonces no hay cociente posible, y el teorema no se aplica: esa es la situación de una medida singular.

### Esperanza condicional

En un dado, si solo sabes si salió par o impar, tu mejor estimación del resultado es el promedio de cada grupo. En general, la esperanza condicional de una variable dada una sigma-álgebra es la variable más cercana que se puede construir usando solo esa información. Tiene dos propiedades que la definen. Es medible respecto a la información. Y sobre cada evento de la información tiene la misma integral que la variable original.

De ahí salen sus reglas. La esperanza de la esperanza condicional es la esperanza original. Si la información es toda, la esperanza condicional es la propia variable. Si la información es nula, es la constante que es la esperanza. Y si añades información, la estimación se refina por capas, lo que se llama propiedad de la torre.

### Transformaciones, medida invariante y ergodicidad

Un sistema dinámico, en este bloque, es un conjunto de estados, una regla que lleva cada estado al siguiente y una medida de probabilidad sobre los estados. La medida es invariante si el tamaño de un evento no cambia al avanzar un paso. Es como una piscina con corriente: el agua se mueve, pero el nivel en cada zona se mantiene constante.

Un conjunto es invariante si el movimiento lo deja en sí mismo. El sistema es ergódico si todo conjunto invariante mide cero o uno. Imagina una casa con dos habitaciones sin puerta entre ellas. Una persona que vive en una de las habitaciones nunca conocerá la otra, y su experiencia promedio describe solo su habitación. Con una puerta, y con tiempo suficiente, la persona visita las dos, y su experiencia promedio refleja la casa entera. La analogía tiene un límite: la ergodicidad no exige que la puerta sea ancha ni que el trayecto sea rápido, solo que exista y que se cruce con la frecuencia debida.

### El teorema de Birkhoff

Es el resultado estrella del bloque. Dice que, si la transformación preserva una medida de probabilidad y la función es integrable, el promedio de la función a lo largo de la trayectoria tiene un límite casi seguro. Si el sistema es ergódico, ese límite es siempre el mismo número: la integral de la función respecto a la medida. En lenguaje corriente, el promedio de una vida coincide con el promedio del espacio.

Lo que conviene retener son tres matices. El «casi seguro» deja fuera un conjunto de puntos de partida excepcionales. El teorema no dice cuán rápido converge, y la rapidez puede ser muy lenta. Y la ergodicidad es una hipótesis que hay que verificar, no un hecho que se pueda dar por supuesto. Cuando falla, el límite existe, pero es una función del punto de partida, constante en cada región invariante.

### Ergodicidad y estacionariedad

Un proceso es estacionario si el comportamiento estadístico no cambia al desplazar el origen del tiempo. Es ergódico si los promedios temporales sirven para estimar los promedios de conjunto. La primera propiedad es sobre la distribución. La segunda es sobre la capacidad de aprender de una sola trayectoria.

Un ejemplo corto lo aclara. Un proceso donde se elige una moneda al comienzo y luego se la lanza siempre es estacionario: cada lanzamiento tiene la misma distribución en cualquier instante. Pero no es ergódico, porque la fracción de caras de una trayectoria revela cuál moneda salió, no el promedio del conjunto. Moraleja práctica: una serie larga y estable no garantiza que su promedio describa a la población.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: la sigma-álgebra generada por dos conjuntos

Tomamos cuatro resultados, uno, dos, tres y cuatro. Queremos la sigma-álgebra mínima que contenga al evento «es el uno» y al evento «es el dos o el tres».

Paso 1: los dos eventos generadores no se solapan y no cubren todo. Falta el cuatro. Paso 2: el complemento de «es el uno» es «dos, tres o cuatro». El complemento de «dos o tres» es «uno o cuatro». Paso 3: al unir los generadores se obtiene «uno, dos o tres», y su complemento es «es el cuatro». Paso 4: con esos bloques elementales, que son el uno, el dos junto con el tres, y el cuatro, se pueden formar todas las uniones posibles. Hay tres bloques, así que hay dos elevado a tres, es decir, ocho eventos, contando el vacío y el total.

Un programa que cierra la familia añadiendo complementos y uniones hasta que no cambia más confirma que son ocho eventos. Moraleja: la sigma-álgebra generada por unos pocos conjuntos queda determinada por los bloques en que dividen el espacio, y su tamaño crece como una potencia de dos.

### Ejemplo 2: la medida de probabilidad en un dado y la continuidad

Con un dado equilibrado, cada resultado pesa un sexto. El evento A es «sale par» y vale un medio. El evento B es «al menos cuatro» y también vale un medio. Su intersección es «cuatro o seis», que vale dos sextos, es decir, un tercio. La unión vale un medio más un medio menos un tercio, que es dos tercios. Contando directamente, la unión es «dos, cuatro, cinco o seis», cuatro resultados de seis, que da dos tercios. Coincide.

Para ver la continuidad, tomemos un número de intentos hasta el primer éxito de una moneda justa. El evento «el éxito llega en a lo sumo n intentos» tiene probabilidad uno menos un medio elevado a n. Para n igual a uno, dos, tres y diez, las probabilidades son un medio, tres cuartos, siete octavos y 1023 entre 1024. Los eventos crecen uno dentro de otro y su unión es «el éxito llega alguna vez». La continuidad dice que la probabilidad de la unión es el límite de esa sucesión, que es uno. Efectivamente, 1023 entre 1024 ya está a menos de una milésima de uno.

### Ejemplo 3: esperanza condicional de un dado

Sea X el resultado de un dado equilibrado. La información disponible es solo la paridad. Sobre el evento «impar», que contiene uno, tres y cinco, el promedio es la suma, nueve, entre tres, o sea tres. Sobre el evento «par», que contiene dos, cuatro y seis, el promedio es doce entre tres, o sea cuatro. Por tanto, la esperanza condicional vale tres cuando sale impar y cuatro cuando sale par.

Comprobamos la ley de la esperanza total. Cada paridad ocurre con probabilidad un medio, de modo que el promedio de la esperanza condicional es tres por un medio más cuatro por un medio, igual a siete medios, es decir, tres y medio. Es la esperanza del dado, uno más dos más tres más cuatro más cinco más seis entre seis, que también da veintiuno sextos, o sea tres y medio. La comprobación con fracciones exactas devuelve 7/2 en ambos casos.

```python
from fractions import Fraction as F
imp = F(1+3+5, 3); par = F(2+4+6, 3)
print(imp, par, imp*F(1,2) + par*F(1,2), F(21, 6))
```

### Ejemplo 4: el giro del círculo, ergódico y no ergódico

El círculo se representa por el intervalo de cero a uno, y un giro suma un ángulo y se queda con la parte decimal. El evento A es «estar en el intervalo de cero a un cuarto», que tiene medida un cuarto. Queremos la fracción de instantes que la órbita pasa en A.

Con el ángulo raíz de dos menos uno, que es irracional, la simulación da fracciones muy cercanas a 0,25 desde cualquier salida. Con salida en 0,1 y cien pasos se obtiene 0,25; con diez mil, 0,2499; con un millón, 0,250001. Con salida en 0,9 y un millón de pasos se obtiene 0,249999. El promedio temporal coincide con el espacial, como predice Birkhoff en un sistema ergódico.

Con el ángulo un medio, que es racional, la órbita solo visita dos puntos. Desde 0,1 visita 0,1 y 0,6, y solo el primero está en A: la fracción es 0,5. Desde 0,3 visita 0,3 y 0,8, ninguno en A: la fracción es 0. Desde 0,6 visita 0,6 y 0,1: otra vez 0,5. El promedio depende de la salida, y ningún valor coincide con el espacial, 0,25. El sistema no es ergódico, aunque la longitud sigue siendo invariante. Esto es lo que muestra la segunda figura del bloque.

```python
import math
def frac(a, x, n):
    c = 0
    for _ in range(n):
        c += x < 0.25
        x = (x + a) % 1
    return c / n
print(frac(math.sqrt(2) - 1, 0.1, 10000), frac(0.5, 0.1, 10000), frac(0.5, 0.3, 10000))
```

### Ejemplo 5: una cadena de dos estados

Una cadena de Markov tiene dos estados. Desde el primero se queda en él con probabilidad 0,9 y pasa al segundo con 0,1. Desde el segundo vuelve al primero con 0,2 y se queda con 0,8. La distribución estacionaria p cumple que el flujo de salida iguala al de entrada: p por 0,1 es igual a q por 0,2, con p más q igual a uno. De ahí p es dos tercios y q es un tercio.

Una simulación con una sola trayectoria, que empieza en el primer estado, da una fracción de tiempo en él de 0,67 con cien pasos, 0,6618 con diez mil y 0,6664 con un millón, frente a 0,6667 teórico. Una única trayectoria larga aproxima el promedio de conjunto, porque la cadena es irreducible y por eso ergódica. Es el contenido del teorema ergódico en cadenas.

### Ejemplo 6: dos monedas y un promedio que nadie vive

Un proceso elige primero, con igual probabilidad, una de dos monedas: una sale cara con probabilidad 0,2 y otra con 0,8. Después lanza la elegida un número muy grande de veces. El promedio de conjunto de la fracción de caras es 0,5.

Sin embargo, en seis simulaciones de cien mil lanzamientos cada una se obtuvieron fracciones de 0,7994, 0,7979, 0,2006, 0,8003, 0,1999 y 0,7990. Ninguna se acerca a 0,5. Cada trayectoria converge a uno de los dos valores, el de su moneda. El proceso es estacionario y no es ergódico. Quien mirase solo una trayectoria nunca vería el 0,5, y quien mirase solo el promedio de muchas no sabría que cada vida es de uno de dos tipos.

### Ejemplo 7: cuando el límite no entra en la integral

Sea una función que vale n sobre el intervalo de cero a un n-ésimo y cero fuera. Su integral es n por un n-ésimo, es decir, uno, para cualquier n; se comprobó con n igual a 1, 2, 5, 10 y 100. En cada punto positivo, la función es cero a partir de cierto n, de modo que el límite puntual es cero casi en todas partes y su integral vale cero.

El límite de las integrales es uno y la integral del límite es cero. Fatou se cumple, porque cero es menor o igual que uno, pero la igualdad falla. No hay una función integrable que domine a toda la sucesión, porque la menor cota posible vale aproximadamente el entero más cercano a uno entre x en cada punto x, y su integral se comporta como la serie armónica, que diverge. Esta es la razón de que el teorema de convergencia dominada necesite la dominación.

### Ejemplo 8: una derivada de Radon-Nikodym discreta

Sobre tres resultados, la medida P asigna un medio, tres décimos y un quinto, y la medida Q asigna un cuarto, un cuarto y un medio. Ambas son probabilidades. Como ningún resultado tiene probabilidad cero bajo P, Q es absolutamente continua respecto a P. La derivada es el cociente punto a punto: un cuarto entre un medio es un medio; un cuarto entre tres décimos es cinco sextos; un medio entre un quinto es cinco medios.

Para verificar, se promedia la derivada con P: un medio por un medio es un cuarto, cinco sextos por tres décimos es un cuarto, y cinco medios por un quinto es un medio. La suma da uno, igual que la masa total de Q. Con fracciones exactas la comprobación devuelve exactamente 1. Esta densidad relativa es la que permite, en simulaciones, reponderar muestras de una distribución para estimar promedios de otra.

## Errores frecuentes y malentendidos

El primer error es creer que probabilidad cero significa imposible. No es así en el continuo. Al elegir un número al azar entre cero y uno, el resultado es un punto, y cada punto tenía probabilidad cero. Imposible es el conjunto vacío. «Casi imposible» es un evento nulo. Conviene escribirlo con precisión para no confundir los niveles.

El segundo error es pensar que todo subconjunto es un evento. En espacios finitos es cierto. En los infinitos no lo es y, además, no se puede exigir sin romper propiedades razonables de la longitud. Si una pregunta se vuelve extraña, lo primero que hay que revisar es si el conjunto de que habla es un evento permitido.

El tercer error es confundir aditividad finita con aditividad numerable. Que la medida de la unión de dos conjuntos disjuntos sea la suma no basta. Se pide para sucesiones infinitas. Sin esa condición, no se puede pasar al límite, y la teoría pierde su fuerza.

El cuarto error es intercambiar límite e integral sin comprobar nada. El ejemplo de la función que sube a n sobre un intervalo cada vez más estrecho es el aviso. Antes de intercambiar hay que preguntarse: ¿las funciones son crecientes y no negativas? ¿existe una dominante integrable? Si ninguna respuesta es afirmativa, no se puede asegurar el intercambio.

El quinto error es creer que la esperanza condicional es un número. Es una variable aleatoria, que toma un valor por cada situación posible de la información. Solo cuando la información es nula se convierte en una constante.

El sexto error es confundir una medida invariante con una medida cualquiera que «no cambia». Una transformación puede dejar invariantes varias medidas distintas. En el giro del círculo, la longitud es una. En un sistema con puntos fijos, la medida concentrada en uno de ellos es otra. La ergodicidad se define respecto a una medida invariante concreta.

El séptimo error es creer que la ergodicidad es un lujo técnico. Es el requisito que justifica casi todo uso de una serie temporal para estimar propiedades de una población, y viceversa. Cuando se omite, se corre el riesgo de describir con confianza un promedio que ninguna trayectoria experimenta.

El octavo error es confundir ergodicidad con estacionariedad. Una no implica la otra. Un proceso puede ser estacionario y no ergódico, como en el caso de la moneda elegida al azar. La estacionariedad dice que las reglas no cambian; la ergodicidad dice que una sola historia basta para conocerlas.

El noveno error es pensar que el teorema de Birkhoff da velocidad. Solo asegura que el límite existe. En un sistema ergódico, la convergencia puede ser muy lenta, y la fórmula no dice cuántos datos hacen falta. Para eso se necesitan otros resultados, que dependen del sistema y de la función.

El décimo error es dar al promedio de conjunto un valor de predicción individual. En un sistema no ergódico, ese promedio puede no describir la experiencia de nadie. Es una advertencia que el programa repite: este bloque es una herramienta de análisis, no una receta para decidir sobre dinero ni una manera de predecir sorteos genuinamente aleatorios.

## Glosario bilingüe

- **Espacio de resultados / sample space**: conjunto de todos los resultados posibles de un experimento.
- **Evento / event**: subconjunto de resultados al que se le puede asignar tamaño.
- **Sigma-álgebra / sigma-algebra**: familia de eventos cerrada por complemento y por uniones numerables.
- **Sigma-álgebra generada / generated sigma-algebra**: la más pequeña que contiene unos conjuntos dados.
- **Conjunto de Borel / Borel set**: conjunto obtenido de los intervalos abiertos por complementos y uniones numerables.
- **Espacio medible / measurable space**: par formado por un conjunto y una sigma-álgebra.
- **Medida / measure**: función no negativa y numerablemente aditiva sobre una sigma-álgebra.
- **Medida de probabilidad / probability measure**: medida cuyo total vale uno.
- **Medida exterior / outer measure**: asignación de tamaño a todos los conjuntos mediante coberturas.
- **Medida de Lebesgue / Lebesgue measure**: extensión de la longitud, el área y el volumen a conjuntos medibles.
- **Función medible / measurable function**: función cuya preimagen de cada conjunto de Borel es un evento.
- **Integral de Lebesgue / Lebesgue integral**: promedio de una función ponderado por una medida.
- **Casi seguro / almost surely**: salvo en un evento de probabilidad cero.
- **Casi en todas partes / almost everywhere**: salvo en un conjunto de medida cero.
- **Convergencia monótona / monotone convergence**: intercambio de límite e integral para sucesiones crecientes no negativas.
- **Lema de Fatou / Fatou's lemma**: desigualdad entre la integral del límite inferior y el límite inferior de las integrales.
- **Convergencia dominada / dominated convergence**: intercambio de límite e integral con una cota integrable.
- **Medida producto / product measure**: medida sobre pares definida por el producto de los lados de rectángulos.
- **Teorema de Fubini / Fubini's theorem**: permite integrar en cualquier orden bajo integrabilidad.
- **Continuidad absoluta / absolute continuity**: una medida no carga los conjuntos que la otra considera nulos.
- **Medida singular / singular measure**: medida concentrada en un conjunto que la otra considera nulo.
- **Derivada de Radon-Nikodym / Radon-Nikodym derivative**: densidad de una medida respecto a otra.
- **Esperanza condicional / conditional expectation**: mejor resumen de una variable dada una información.
- **Transformación que preserva la medida / measure-preserving transformation**: regla de avance que no altera la medida de los eventos.
- **Medida invariante / invariant measure**: medida que no cambia al avanzar el sistema.
- **Conjunto invariante / invariant set**: conjunto que el movimiento deja en sí mismo.
- **Ergodicidad / ergodicity**: todo conjunto invariante tiene medida cero o uno.
- **Promedio temporal / time average**: promedio de una función a lo largo de una trayectoria.
- **Promedio de conjunto / ensemble average**: promedio de la función respecto a la medida.
- **Estacionariedad / stationarity**: propiedad de un proceso cuya distribución no cambia al desplazar el tiempo.
- **Distribución estacionaria / stationary distribution**: distribución invariante de una cadena de Markov.

## Al terminar podrás

- Decir qué es una sigma-álgebra, comprobar si una familia de conjuntos lo es y construir la generada por unos conjuntos dados.
- Enunciar la definición de medida y de medida de probabilidad, y deducir de ellas las reglas elementales de la probabilidad.
- Explicar qué es una función medible y por qué una variable aleatoria es una de ellas.
- Describir la integral como un promedio ponderado por una medida y calcularla en casos discretos sencillos.
- Calcular una esperanza condicional dada una partición y comprobar la ley de la esperanza total.
- Escoger entre convergencia monótona, lema de Fatou y convergencia dominada, y reconocer un caso donde el intercambio de límite e integral falla.
- Explicar con palabras qué dicen los teoremas de Fubini y de Radon-Nikodym y dar un ejemplo discreto de cada uno.
- Distinguir una medida absolutamente continua de una singular y explicar qué es un evento nulo.
- Verificar si una medida es invariante bajo una transformación sencilla y decidir si el sistema es ergódico.
- Enunciar el teorema de Birkhoff, interpretar su resultado y decir qué ocurre cuando la ergodicidad falla.
- Distinguir ergodicidad de estacionariedad y reconocer ejemplos no ergódicos.

## El hilo entre las clases

Las clases siguen una historia en tres actos. En el primer acto se construye el escenario: sigma-álgebras, medidas y medida de probabilidad. Es la respuesta a «¿qué cosas se pueden medir y cómo?». En el segundo acto se aprende a calcular sobre ese escenario: funciones medibles, integración, esperanza condicional y teoremas de convergencia. Es la respuesta a «¿cómo se promedia y cuándo se pueden intercambiar los límites?». En el tercer acto se pone el escenario en movimiento: transformaciones, medidas invariantes, ergodicidad y Birkhoff. Es la respuesta a «¿qué se puede aprender del largo plazo?».

La fase de profundización retoma esos tres actos con más detalle. Las clases de medidas exteriores, de Lebesgue y de Borel afinan el primer acto. Las de funciones medibles, integral de Lebesgue, monótona, Fatou, producto y Fubini afinan el segundo. Las de continuidad absoluta, Radon-Nikodym y esperanza condicional formal muestran que la esperanza condicional es, en el fondo, una derivada de una medida respecto a otra. Y las de transformaciones, cadenas, estacionariedad, ejemplos no ergódicos y medidas singulares afinan el tercero.

Hacia atrás, el bloque reescribe lo que vieron B03, B06, B18 y B27. La ley de los grandes números de B27 pasa a ser un caso del teorema de Birkhoff cuando los datos son independientes y de la misma distribución. La noción de variable aleatoria de B18 queda precisada como función medible. Hacia delante, los procesos estocásticos, las martingalas y el análisis de riesgo a largo plazo usan sin explicación todo lo que aquí se fija.

## Debates abiertos y límites

La teoría de la medida resuelve muchos problemas, pero deja preguntas abiertas sobre cómo se usa. La primera es de interpretación: ¿qué quiere decir «probabilidad» en un caso único, como la vida de una sola persona? La ergodicidad responde en parte, pues dice cuándo un promedio sobre muchos casos informa sobre uno. Pero no resuelve la pregunta de fondo, que es filosófica y sigue discutida.

Una segunda discusión es qué sistemas reales son ergódicos. En física se suele suponer que algunos lo son, pero demostrarlo en sistemas concretos es difícil, y muchos casos son problemas abiertos. En economía y en ciencias sociales, la hipótesis ergódica se usa a veces con ligereza y es objeto de críticas serias. Ante una afirmación sobre un sistema real, lo prudente es preguntarse qué evidencia hay de que los promedios temporales y de conjunto coinciden, y no darlo por hecho.

Una tercera cuestión es qué se pierde al elegir la sigma-álgebra. La teoría estándar descarta ciertos conjuntos patológicos para mantener la coherencia, y eso es un compromiso aceptado, no una verdad necesaria. Existen enfoques alternativos con otras axiomatizaciones de la probabilidad, que no se estudian aquí.

Hay también límites prácticos. El teorema de Birkhoff garantiza convergencia, pero no dice con qué rapidez. Un sistema puede ser ergódico y tardar un tiempo astronómico en mostrarlo. En ese caso, la hipótesis es cierta y casi inútil para quien dispone de datos finitos. Tampoco se debe leer ningún resultado de este bloque como una promesa de predicción: la teoría explica cómo se reparten los resultados de un proceso aleatorio, no cuál saldrá en un sorteo genuinamente aleatorio. La inteligencia artificial y la computación cuántica no cambian esto.

Por último, conviene recordar el estado del programa. Las clases de este bloque son fichas por desarrollar, y lo que se resume aquí es un temario revisado, no un tratado completo. Antes de apoyarte en un teorema concreto, contrasta su enunciado exacto con una fuente de referencia.

## Cómo estudiar el bloque

Una buena estrategia es avanzar por actos. Dedica el primero a las sigma-álgebras y las medidas, y no pases al segundo hasta poder construir a mano la sigma-álgebra generada por tres conjuntos de un espacio con seis o siete elementos. Es un ejercicio pequeño y revelador. Dedica el segundo a la integral y a los tres teoremas de intercambio, y cierra con una tabla propia donde anotes, para cada teorema, sus hipótesis, su conclusión y un contraejemplo cuando se omiten las hipótesis.

Para el tercer acto, trabaja siempre con dos ejemplos en paralelo: uno ergódico y otro no. Tras leer cada definición, aplícala a ambos y escribe en una línea qué cambia. Es la manera más rápida de ganar intuición. Simula con código: la fracción de tiempo que una trayectoria pasa en un conjunto, para distintas salidas, enseña más que una página de teoría.

Alterna la teoría con preguntas del tipo «¿y si no se cumple esta hipótesis?». Cada teorema del bloque tiene condiciones, y cada condición tiene un contraejemplo asociado. Si recuerdas el contraejemplo, recuerdas la condición.

Respecto a la dosis, una sesión útil dura una hora. Dedica los primeros quince minutos a repasar la anterior sin mirar, treinta a material nuevo y quince a ejercicios. Cuando algo no encaje, anótalo con una frase y vuelve a él al día siguiente. Y no te saltes los pasos intermedios: la teoría de la medida premia la lentitud y castiga la prisa.

Si usas la guía junto con la autoevaluación del bloque, responde primero por tu cuenta y solo después lee la respuesta. Falla con confianza: un error detectado hoy es un error que no aparecerá después, en un modelo.

## Para dar el bloque por cerrado

El bloque se da por cerrado cuando puedes hacer, sin mirar, las siguientes cosas. Definir sigma-álgebra, medida y medida de probabilidad, y dar un ejemplo de cada una. Construir una sigma-álgebra generada en un caso finito y contar sus elementos. Explicar con tus palabras qué significa «casi seguro» y por qué un evento de probabilidad cero puede ocurrir. Calcular una esperanza condicional dada una partición y comprobar la ley de la esperanza total.

Debes además poder explicar, con un contraejemplo, por qué no siempre se puede intercambiar un límite con una integral, y nombrar el teorema que lo permite en cada caso. Debes poder dar un ejemplo discreto de derivada de Radon-Nikodym y verificarlo. Y debes poder decidir, en un sistema sencillo como un giro del círculo o una cadena de dos estados, si es ergódico, y justificar tu respuesta con un conjunto invariante o con un cálculo.

La prueba final es explicar a otra persona, en cinco minutos y sin fórmulas, la diferencia entre el promedio de una vida y el promedio de una población, y decir cuándo coinciden. Si lo consigues, has entendido lo esencial. El cierre no es una calificación: es una constancia propia. En este programa, nada se declara completo sin la revisión de una persona independiente, y lo mismo vale para esta guía.

## Referencias

- Billingsley, P., *Probability and Measure*: manual clásico que desarrolla la probabilidad desde la teoría de la medida, con tratamiento de la esperanza condicional y de los teoremas ergódicos. Consulta en línea no verificada de la edición.
- Rudin, W., *Real and Complex Analysis*: texto estándar con la construcción de la integral de Lebesgue, los teoremas de convergencia y el teorema de Radon-Nikodym. Consulta en línea no verificada de la edición.
- Durrett, R., *Probability: Theory and Examples*: libro de referencia con capítulos sobre medida, esperanza condicional y teoremas ergódicos. Consulta en línea no verificada de la edición.
- Walters, P., *An Introduction to Ergodic Theory*: introducción a las transformaciones que preservan medida, la ergodicidad y el teorema de Birkhoff. Consulta en línea no verificada de la edición.
- Documentación oficial de Python sobre el módulo de fracciones y el de números aleatorios: referencia de las herramientas usadas en los ejemplos. Consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B28 Caos y dinámica](../B28/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B30 Riesgos extremos →](../B30/README.md)**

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
