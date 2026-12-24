<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 08 — Grafos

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

**[← B07 Teoría de números](../B07/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B09 Recurrencias →](../B09/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 08 — Grafos](../../assets/diagramas/bloques/B08.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Un grafo es una forma muy sencilla de dibujar una red. Tiene puntos, que se llaman vértices, y líneas que unen algunos pares de puntos, que se llaman aristas. Nada más. Con esos dos ingredientes se puede describir una red de carreteras, un grupo de amistades, las páginas de una web, las asignaturas de una carrera o los equipos que se enfrentan en un torneo.

Lo valioso no es el dibujo, sino lo que se puede preguntar sobre él. ¿Se puede llegar de un punto a otro? ¿Cuál es el camino más corto? ¿Qué pasa si se corta una conexión? ¿Cuántos colores hacen falta para que dos vértices vecinos nunca coincidan? ¿Cuánta carga puede circular por una red con capacidades limitadas? Cada pregunta tiene un nombre, una definición precisa y, muy a menudo, un algoritmo que la responde y que podemos comprobar con un ordenador.

Este bloque recorre ese territorio en veinticuatro clases. Empieza por el vocabulario básico: vértices, aristas, caminos, conectividad y árboles. Sigue con tres familias de problemas muy famosas: el coloreo, los flujos y el emparejamiento. Después añade las variantes que aparecen en la práctica, como los grafos dirigidos y ponderados, las matrices que los representan y los dos recorridos básicos, BFS y DFS. La parte final reúne resultados más profundos: caminos mínimos, árboles generadores, orden topológico, ciclos de Euler, componentes fuertemente conexas, cortes, el teorema que iguala flujo máximo y corte mínimo, el teorema de Hall, los grafos aleatorios y la dificultad computacional del coloreo.

La justificación del bloque dentro del programa es breve: modelar relaciones, redes y restricciones con algoritmos verificables. La palabra «verificables» es importante. En este bloque casi todo lo que se afirma se puede comprobar contando, dibujando o ejecutando unas pocas líneas de código. Eso lo convierte en un buen terreno para aprender a demostrar y a calcular al mismo tiempo.

Un grafo también es la forma más cómoda de hablar de probabilidad sin números. Un torneo, una cadena de decisiones o un sistema de dependencias entre eventos se ven mejor dibujados. Cuando el programa llegue al conteo y a la probabilidad, los grafos aparecerán como mapas de posibilidades, y los grafos aleatorios mostrarán cómo el azar entra en las propias redes.

Una advertencia sobre el estado del trabajo. El temario de las veinticuatro clases está revisado, pero ninguna está todavía desarrollada: son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Todo lo que lees aquí es una guía de estudio del bloque: explica lo que se estudiará y cómo se conecta, pero no equivale a una clase terminada ni revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

El único prerrequisito de bloque es [B06](../B06/README.md), dedicado a conjuntos y relaciones. La conexión es muy directa. Un grafo simple es, en el fondo, un conjunto de vértices junto con una relación entre ellos: la relación «están unidos». Si ya sabes qué es un conjunto, un par ordenado, una relación simétrica y una relación de orden, el vocabulario de grafos te resultará familiar. Un grafo no dirigido corresponde a una relación simétrica. Un grafo dirigido corresponde a una relación cualquiera. Un orden parcial se dibuja como un grafo sin ciclos.

Sin B06, los grafos se estudian como dibujos y se pierde la mitad de la idea. Con B06, se ve que un mismo objeto puede mirarse de tres maneras: como conjunto de pares, como dibujo y como matriz. Esa triple mirada es el hilo del bloque.

El bloque también prepara lo que viene después. Los árboles y los recorridos son la base de los algoritmos de búsqueda y de conteo. Los grafos de dependencias reaparecen cuando se habla de recurrencias, de complejidad discreta y de conteo. Los grafos aleatorios enlazan con la probabilidad y con la simulación. Y la idea de que algunos problemas de grafos son fáciles y otros muy difíciles introduce, con ejemplos concretos, la pregunta que domina la complejidad computacional.

Hay una razón pedagógica más. Los grafos obligan a pasar de la intuición visual al argumento exacto. Es fácil «ver» que un dibujo está conectado y difícil justificar que un algoritmo lo detecta siempre. Aprender a dar ese segundo paso es un entrenamiento excelente para el resto del programa.

Por último, conviene saber que el orden de las clases del bloque es una secuencia de estudio, no un orden de dificultad. Los identificadores heredados avanzan de dos en dos hasta C19 y de uno en uno desde C21. No te fíes del número: sigue el orden de la tabla de clases, que es el que se estudia.

## Antes de empezar

Necesitas lo siguiente. Saber qué es un conjunto y cómo se escribe un par ordenado. Reconocer una relación simétrica. Manejar sumas sencillas y la idea de «contar de dos maneras». Y poder leer unas pocas líneas de Python: listas, diccionarios y bucles. No hace falta nada más. Si algo de esto está flojo, repasa B06 antes de seguir.

Tres hábitos harán el estudio más llevadero. El primero es dibujar siempre. Cada definición de este bloque se entiende mejor con un grafo de cinco o seis vértices en una hoja, y casi todos los errores se detectan al dibujar un contraejemplo pequeño. El segundo es probar los algoritmos a mano antes de escribirlos: ejecuta el recorrido sobre un grafo diminuto y anota qué se va guardando. El tercero es comprobar con código, porque un ordenador no se equivoca de vértice a las once de la noche.

El código del bloque es corto y usa solo la biblioteca estándar de Python. Verás diccionarios para guardar vecinos, colas para recorrer por niveles y una pila, o recursión, para recorrer en profundidad. No hace falta saber programar de antemano: basta con leer el resultado y compararlo con el que obtuviste en papel.

Sobre la notación. Un grafo se escribe $G = (V, E)$, donde $V$ es el conjunto de vértices y $E$ el de aristas. El número de vértices suele llamarse $n$ y el de aristas $m$. El grado de un vértice $v$ se escribe $\deg(v)$ y es el número de aristas que tocan a $v$. Cada símbolo nuevo se explica en el momento en que aparece, y en el glosario final tienes los términos con su equivalente en inglés, útil para leer textos en ese idioma.

Una nota de ánimo. Los grafos tienen fama de difíciles por culpa de los nombres, que son muchos. Pero cada nombre describe algo que ya hemos visto en la vida: un camino, un círculo, un árbol, un cuello de botella. Si pierdes el hilo de un nombre, vuelve a la imagen: casi siempre basta.

## Mapa del bloque

El bloque tiene veinticuatro clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases: vértices, aristas, caminos, conectividad, árboles, grafos bipartitos, coloreo, flujos, emparejamiento e hipergrafos. La segunda, llamada profundización y transferencia, reúne catorce más: grafos dirigidos y ponderados, matrices, BFS y DFS, distancias, árboles generadores, orden topológico, ciclos eulerianos y hamiltonianos, componentes fuertemente conexas, cortes, el teorema de flujo máximo y corte mínimo, el teorema de Hall, grafos aleatorios, redes de dependencias y complejidad del coloreo.

El diagrama siguiente muestra de qué ideas depende cada una. Una flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  V[Vértices] --> A[Aristas]
  A --> C[Caminos]
  C --> CO[Conectividad]
  CO --> AR[Árboles]
  A --> BI[Bipartitos]
  BI --> EM[Emparejamiento]
  A --> CL[Coloreo]
  CO --> FL[Flujos]
  FL --> EM
  A --> HI[Hipergrafos]
  A --> DI[Dirigidos y ponderados]
  DI --> MA[Matrices]
  C --> BF[BFS y DFS]
  BF --> DM[Distancias y caminos mínimos]
  AR --> AG[Árboles generadores]
  DI --> DAG[DAG y orden topológico]
  BF --> SCC[Componentes fuertes]
  CO --> CT[Cortes]
  FL --> MF[Flujo máximo = corte mínimo]
  CT --> MF
  EM --> HA[Teorema de Hall]
  MF --> HA
  A --> GA[Grafos aleatorios]
  DAG --> RD[Redes de dependencias]
  CL --> CC[Complejidad de coloreo]
```

La primera figura es un mapa visual de las veinticuatro clases en el orden de estudio. La fila superior contiene la primera fase y se lee de izquierda a derecha. La flecha punteada indica que se baja a las dos filas de la segunda fase. El ámbar marca el núcleo conceptual y el azul, la profundización.

![Mapa de las veinticuatro clases del bloque en dos fases](../../assets/diagrams/B08/01-mapa-de-clases.svg)

Fíjate en la secuencia. Las diez primeras clases construyen el vocabulario y presentan las tres grandes familias de problemas sin entrar a fondo en los algoritmos. Las catorce siguientes vuelven sobre esas familias con más precisión: algoritmos concretos, representaciones y teoremas. Por eso los flujos aparecen dos veces: primero como idea, en la clase de Flujos, y después con su teorema central, en la clase de flujo máximo y corte mínimo.

La segunda figura muestra una red de flujo diminuta, con una fuente $s$, un destino $t$ y dos vértices intermedios. Cada arco indica cuánto flujo lleva sobre cuánto puede llevar. La línea discontinua marca un corte que separa $s$ del resto. Volveremos sobre ella en el ejemplo guiado de flujos, porque resume el resultado más elegante del bloque: lo máximo que se puede enviar es igual a lo mínimo que hay que cortar.

![Red de flujo pequeña con flujo total quince y corte mínimo de capacidad quince](../../assets/diagrams/B08/02-red-de-flujo-y-corte.svg)

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B08-C01 — Vértices](B08-C01.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C03 — Aristas](B08-C03.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C05 — Caminos](B08-C05.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C07 — Conectividad](B08-C07.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C09 — Árboles](B08-C09.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C11 — Grafos bipartitos](B08-C11.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C13 — Coloreo](B08-C13.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C15 — Flujos](B08-C15.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C17 — Emparejamiento](B08-C17.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C19 — Hipergrafos](B08-C19.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C21 — Grafos dirigidos y ponderados](B08-C21.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C22 — Matrices de adyacencia e incidencia](B08-C22.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C23 — BFS y DFS](B08-C23.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C24 — Distancias y caminos mínimos](B08-C24.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C25 — Árboles generadores](B08-C25.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C26 — DAG y orden topológico](B08-C26.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C27 — Ciclos eulerianos y hamiltonianos](B08-C27.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C28 — Componentes fuertemente conexas](B08-C28.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C29 — Cortes y conectividad](B08-C29.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C30 — Teorema flujo máximo corte mínimo](B08-C30.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C31 — Teorema de Hall](B08-C31.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C32 — Grafos aleatorios](B08-C32.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C33 — Redes de dependencias curriculares](B08-C33.md) | 📝 ficha (por desarrollar) | B06 |
| [B08-C34 — Complejidad de coloreo](B08-C34.md) | 📝 ficha (por desarrollar) | B06 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe lo que se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Ninguna clase de este bloque está desarrollada todavía; son fichas de temario revisado cuyo desarrollo está pendiente, y la tabla anterior lo refleja.

### B08-C01 — Vértices

La pregunta de esta clase es qué cosas de un problema conviene tratar como puntos de una red. Un vértice representa un objeto que nos interesa: una persona, una ciudad, una tarea, un estado. La idea central es que elegir los vértices es ya modelar. Dos personas que se conocen pueden ser dos vértices; también podrían serlo sus teléfonos, y el modelo cambiaría.

Un ejemplo breve: en un grupo de cinco amigos, cada uno es un vértice. El grado de un vértice es el número de aristas que lo tocan. La clase presenta el grado, los vértices aislados y el lema del apretón de manos, según el cual la suma de todos los grados es el doble del número de aristas. Lo que suele costar es aceptar que el dibujo no importa: lo único que cuenta es quién está unido con quién. Conecta con Aristas, que completa la definición, y con Matrices, donde los vértices pasan a ser filas y columnas.

### B08-C03 — Aristas

Aquí se responde a cómo se representa que dos cosas están relacionadas. Una arista une un par de vértices. La idea central es distinguir los tipos: arista simple, bucle que une un vértice consigo mismo, aristas paralelas que repiten el mismo par y aristas con dirección o con peso, que se retoman más adelante. En el grafo simple no hay bucles ni paralelas, y por eso todo se reduce a un conjunto de pares.

Un ejemplo breve: con cuatro vértices, el máximo de aristas posible en un grafo simple es seis, porque hay seis pares distintos. En general con $n$ vértices hay $n(n-1)/2$ pares. Cuesta distinguir entre «grafo con pocas aristas», que se llama disperso, y «grafo con muchas», que se llama denso, porque la frontera depende del uso. Esta clase conecta con Vértices, con Caminos, que son sucesiones de aristas, y con la relación simétrica estudiada en B06.

### B08-C05 — Caminos

La pregunta es cómo se viaja por una red. Un camino es una sucesión de vértices en la que cada par consecutivo está unido por una arista. La idea central es separar tres nociones parecidas: el recorrido, que puede repetir todo; el camino propiamente dicho, que no repite vértices; y el ciclo, que vuelve al punto de partida. La longitud de un camino es el número de aristas que usa.

Un ejemplo breve: en un grafo con vértices A, B, C y D unidos en fila, el camino de A a D tiene longitud tres. Si además se añade la arista entre A y D, aparece un ciclo de longitud cuatro. Lo que suele costar es la terminología, porque distintos textos usan «camino», «paseo» y «recorrido» con significados cambiados. Conviene fijar la definición al empezar. Conecta con Conectividad, que pregunta si siempre existe un camino, y con Distancias, que busca el más corto.

### B08-C07 — Conectividad

Esta clase responde a si todos los vértices de una red pueden alcanzarse entre sí. Un grafo es conexo si entre cualquier par de vértices hay un camino. Si no lo es, se parte en componentes conexas, que son los trozos máximos que sí están conectados. La idea central es que cada grafo se descompone de forma única en componentes.

Un ejemplo breve: una red de ocho ciudades puede estar en realidad formada por dos islas de cuatro, sin ninguna ruta entre ellas. Contar componentes es el primer diagnóstico que se hace a una red. La clase presenta también los puentes, aristas cuya eliminación rompe la conexión, y los vértices de corte. Lo que cuesta es pasar de «lo veo en el dibujo» a «lo demuestro»: aquí aparece la necesidad de un recorrido sistemático. Conecta con BFS y DFS, que calculan las componentes, y con Cortes y conectividad.

### B08-C09 — Árboles

La pregunta es cuál es la red conexa más económica. Un árbol es un grafo conexo sin ciclos. La idea central es que esas dos condiciones se refuerzan: un árbol con $n$ vértices tiene exactamente $n-1$ aristas, entre dos vértices cualesquiera hay un único camino, y quitar cualquier arista lo desconecta. Hay varias formas equivalentes de decir lo mismo y la clase enseña a pasar de una a otra.

Un ejemplo breve: unir cinco pueblos con el menor número de carreteras exige cuatro carreteras y ningún circuito. Cuesta reconocer que «sin ciclos» y «conexo» no se pueden relajar a la vez. Un grafo sin ciclos pero desconectado se llama bosque. Los árboles son la base de muchas estructuras de datos y de la jerarquía de carpetas de un ordenador. Conectan con Árboles generadores, con DFS y con la numeración de árboles etiquetados que se verá en el conteo.

### B08-C11 — Grafos bipartitos

Esta clase responde a cuándo se pueden repartir los vértices en dos equipos de modo que toda arista una un equipo con el otro. Un grafo así se llama bipartito. La idea central es que modela relaciones entre dos clases distintas de objetos: alumnos y asignaturas, trabajadores y tareas, compradores y vendedores. Nadie se une con alguien de su propio equipo.

Un ejemplo breve: el grafo de un tablero de ajedrez, donde dos casillas contiguas se unen, es bipartito porque se pueden separar en blancas y negras. Hay un criterio muy limpio: un grafo es bipartito exactamente cuando no tiene ciclos de longitud impar. Lo que suele costar es la dirección «no tiene ciclos impares, luego es bipartito», que se demuestra coloreando con dos colores durante un recorrido. Conecta con Coloreo, pues un bipartito es un grafo de dos colores, y con Emparejamiento y el teorema de Hall.

### B08-C13 — Coloreo

La pregunta es cuántos colores hacen falta para pintar los vértices de un grafo sin que dos vecinos tengan el mismo color. El menor número posible se llama número cromático. La idea central es que el coloreo sirve para representar conflictos: cada color es un horario, una frecuencia o una sala, y cada arista dice «estos dos no pueden coincidir».

Un ejemplo breve: un ciclo de cinco vértices necesita tres colores, y un grafo completo de cuatro vértices necesita cuatro, porque todos son vecinos de todos. La clase presenta el método voraz, que pinta cada vértice con el primer color libre, y muestra que el resultado depende del orden en que se visiten los vértices. Lo que cuesta es entender que un coloreo bueno no se encuentra siempre con una receta simple. Conecta con Grafos bipartitos, con Complejidad de coloreo y con las redes de horarios.

### B08-C15 — Flujos

Esta clase responde a cuánto se puede enviar por una red cuando cada conexión tiene una capacidad limitada. Una red de flujo tiene una fuente, un sumidero y arcos con capacidad. Un flujo asigna a cada arco una cantidad que no supera su capacidad y que se conserva en los vértices intermedios: lo que entra es igual a lo que sale.

Un ejemplo breve: en una red de tuberías con cuatro tramos, el cuello de botella limita el caudal total aunque otros tramos sean muy anchos. La idea central es el camino de aumento, que es un camino por el que todavía se puede empujar algo más. Lo que suele costar es la regla de conservación, que se olvida con facilidad, y el uso de arcos inversos para deshacer un envío. Conecta con Cortes, con el teorema de flujo máximo y corte mínimo y con Emparejamiento, que se resuelve como un flujo.

### B08-C17 — Emparejamiento

La pregunta es cómo formar parejas, sin repetir a nadie, usando solo las relaciones permitidas. Un emparejamiento es un conjunto de aristas que no comparten vértices. La idea central es buscar uno de tamaño máximo, y en el caso de un grafo bipartito, uno que cubra a todo un lado: por ejemplo, que a cada trabajador le toque una tarea distinta.

Un ejemplo breve: tres personas y tres tareas, donde cada persona acepta solo algunas tareas. Hay que decidir si existe un reparto completo. La clase introduce los caminos alternantes, que sirven para mejorar un emparejamiento paso a paso. Lo que cuesta es distinguir un emparejamiento «que no se puede ampliar» de uno «de tamaño máximo», porque no son lo mismo. Conecta con Grafos bipartitos, con Flujos y con el teorema de Hall, que da la condición exacta.

### B08-C19 — Hipergrafos

Esta clase responde a qué hacer cuando una relación une a más de dos objetos a la vez. Un hipergrafo tiene vértices e hiperaristas, y cada hiperarista es un subconjunto de vértices de cualquier tamaño. La idea central es que el grafo ordinario es el caso en que todas las hiperaristas tienen tamaño dos.

Un ejemplo breve: un comité formado por tres personas es una sola hiperarista de tamaño tres. Si se dibujara como un triángulo de aristas ordinarias, se perdería la información de que los tres actúan juntos. Los hipergrafos sirven para modelar equipos, reacciones químicas con varios reactivos y bases de datos con relaciones de varios campos. Lo que suele costar es el dibujo, que se vuelve confuso, y que muchas definiciones del grafo ordinario necesitan reescribirse. Conecta con Aristas, con Matrices de incidencia y con la teoría de conjuntos de B06.

### B08-C21 — Grafos dirigidos y ponderados

La pregunta es qué cambia cuando las conexiones tienen sentido o tienen coste. En un grafo dirigido cada arista, llamada arco, va de un vértice a otro y no al revés. En uno ponderado cada arista lleva un número, el peso, que puede ser una distancia, un tiempo o una capacidad. La idea central es que los dos añadidos son independientes y pueden combinarse.

Un ejemplo breve: una calle de un solo sentido es un arco; si además se anota que mide ochocientos metros, el arco es ponderado. En un grafo dirigido hay que separar el grado de entrada del de salida. Lo que cuesta es que casi todas las definiciones anteriores se bifurcan: ya no hay un solo concepto de conexo. Conecta con Caminos mínimos, con DAG, con Componentes fuertemente conexas y con Flujos.

### B08-C22 — Matrices de adyacencia e incidencia

Aquí se estudia cómo guardar un grafo en forma de tabla de números. La matriz de adyacencia tiene una fila y una columna por vértice y un uno donde hay arista. La matriz de incidencia tiene una fila por vértice y una columna por arista. La idea central es que el álgebra de matrices responde preguntas de grafos: la potencia $k$ de la matriz de adyacencia cuenta los recorridos de longitud $k$ entre cada par de vértices.

Un ejemplo breve: la entrada de la matriz al cuadrado entre dos vértices dice por cuántos vecinos comunes se puede pasar. Lo que suele costar es decidir entre matriz y lista de vecinos: la matriz es cómoda pero gasta memoria cuando hay pocas aristas. La clase compara ambas representaciones. Conecta con el álgebra lineal de B04, con Hipergrafos y con BFS y DFS, que se programan sobre una lista de vecinos.

### B08-C23 — BFS y DFS

La pregunta es cómo visitar todos los vértices alcanzables de forma ordenada. El recorrido en anchura, BFS, explora por capas: primero los vecinos del origen, luego los vecinos de esos vecinos. Se implementa con una cola. El recorrido en profundidad, DFS, se aventura todo lo que puede por un camino y retrocede al quedarse sin salida. Se implementa con una pila o con recursión.

Un ejemplo breve: en BFS desde un vértice, la capa a la que llega cada vértice es su distancia en número de aristas. En DFS, el orden de entrada y salida de cada vértice revela ciclos y estructura. Lo que suele costar es recordar por qué una cola da capas y una pila da profundidad, y no mezclarlas. Conecta con Conectividad, Distancias, DAG y Componentes fuertemente conexas, que se apoyan en uno u otro.

### B08-C24 — Distancias y caminos mínimos

La pregunta es cuál es el camino más barato entre dos vértices. Con aristas sin peso basta BFS. Con pesos no negativos se usa el algoritmo de Dijkstra, que va fijando los vértices por orden de cercanía. Con pesos negativos aparece Bellman-Ford, más lento pero más general. La idea central es la propiedad de optimalidad: un trozo de un camino mínimo es también un camino mínimo.

Un ejemplo breve: ir de una casa a una escuela por la ruta más corta no siempre es la de menos manzanas si algunas calles tienen más tráfico. Lo que cuesta es entender por qué Dijkstra falla con pesos negativos, pues su razonamiento supone que añadir una arista nunca acorta el trayecto. Conecta con BFS y DFS, con Grafos dirigidos y ponderados y con Árboles generadores, con los que se confunde a menudo.

### B08-C25 — Árboles generadores

Esta clase responde a cómo conectar todos los vértices con el menor coste total. Un árbol generador de un grafo conexo es un subgrafo que contiene todos los vértices, es conexo y no tiene ciclos. Si el grafo es ponderado, interesa el de peso mínimo. Los algoritmos de Kruskal y de Prim lo construyen de forma voraz, y la propiedad del corte explica por qué funcionan.

Un ejemplo breve: unir seis pueblos con cables de coste distinto exige cinco tramos, y elegirlos bien ahorra dinero. Lo que suele costar es confundirlo con el camino mínimo. El árbol generador mínimo minimiza el coste de toda la red, mientras que el camino mínimo minimiza el trayecto entre dos vértices concretos, y los resultados pueden diferir. Conecta con Árboles, con Distancias y con Cortes.

### B08-C26 — DAG y orden topológico

La pregunta es cómo ordenar tareas que dependen unas de otras. Un DAG es un grafo dirigido sin ciclos. Un orden topológico lista los vértices de modo que cada arco apunte hacia delante. La idea central es que existe tal orden si y solo si no hay ciclos: si A espera a B y B espera a A, ninguna tarea puede empezar.

Un ejemplo breve: para hacer un pastel hay que mezclar antes de hornear y hornear antes de decorar, y el orden es único; si dos pasos son independientes, hay varios órdenes válidos. El algoritmo de Kahn quita repetidamente vértices sin entradas. Lo que cuesta es aceptar que el orden no es único. Conecta con DFS, con Redes de dependencias curriculares y con los órdenes parciales de B06.

### B08-C27 — Ciclos eulerianos y hamiltonianos

Esta clase responde a si se puede recorrer una red pasando una sola vez por cada arista o una sola vez por cada vértice. Un ciclo euleriano usa cada arista exactamente una vez. Un ciclo hamiltoniano visita cada vértice exactamente una vez. La idea central es que el primero tiene una caracterización limpia y el segundo no.

Un ejemplo breve: un grafo conexo tiene ciclo euleriano si y solo si todos sus vértices tienen grado par. Eso se comprueba contando, sin buscar nada. Para el hamiltoniano no se conoce un criterio simple y el problema es difícil. La historia de los puentes de Königsberg es el punto de partida clásico. Lo que cuesta es no confundir ambos conceptos, porque sus nombres suenan parecido. Conecta con Caminos, con Conectividad y con Complejidad de coloreo, por la dificultad computacional.

### B08-C28 — Componentes fuertemente conexas

La pregunta es qué partes de una red dirigida son mutuamente alcanzables. Dos vértices están en la misma componente fuertemente conexa si hay camino de uno al otro y también al revés. La idea central es que, si se contrae cada componente a un solo punto, el resultado es un DAG. Así, cualquier red dirigida es un DAG de bloques cíclicos.

Un ejemplo breve: en un conjunto de páginas web con enlaces, las que se enlazan en círculo forman una componente, y entre componentes el recorrido va en un solo sentido. Los algoritmos de Kosaraju y de Tarjan la calculan con dos recorridos DFS o con uno ingenioso. Lo que cuesta es la lógica de los tiempos de salida del DFS. Conecta con DAG, con BFS y DFS y con Conectividad en el caso no dirigido.

### B08-C29 — Cortes y conectividad

Esta clase responde a cuánto cuesta romper una red. Un corte es un conjunto de aristas o de vértices cuya eliminación desconecta el grafo. La conectividad es el menor número de elementos que hay que quitar para lograrlo. La idea central es medir la robustez: una red con conectividad dos soporta la caída de una conexión.

Un ejemplo breve: en un anillo de seis nodos hay que quitar dos aristas para dividirlo; con una sola, sigue conexo. En un árbol, cualquier arista es un puente. Lo que cuesta es distinguir corte de aristas y corte de vértices, pues no coinciden. Conecta con Conectividad, con Flujos y con el teorema de flujo máximo y corte mínimo, que mide cortes con capacidades. También conecta con el teorema de Menger, que cuenta caminos disjuntos.

### B08-C30 — Teorema flujo máximo corte mínimo

La pregunta es cómo saber que un flujo ya no se puede mejorar. El teorema dice que el valor del flujo máximo es igual a la capacidad del corte mínimo. La idea central es una dualidad: un lado construye un flujo, el otro un corte, y cuando coinciden, ambos son óptimos y cada uno sirve de certificado del otro.

Un ejemplo breve: en la red del diagrama del bloque, se logran quince unidades de flujo y existe un corte de capacidad quince; por tanto no hay nada mejor. El método de Ford-Fulkerson busca caminos de aumento hasta que no quedan, y el corte aparece al final como el conjunto de vértices alcanzables desde la fuente. Lo que cuesta es la noción de arco residual. Conecta con Flujos, Cortes y el teorema de Hall, que se deduce de él.

### B08-C31 — Teorema de Hall

Esta clase responde a cuándo todos los elementos de un lado de un grafo bipartito pueden emparejarse. El teorema de Hall dice que es posible exactamente cuando todo subconjunto de ese lado tiene al menos tantos vecinos como elementos. Es una condición necesaria que resulta ser también suficiente.

Un ejemplo breve: si tres personas solo aceptan dos tareas entre todas, ese trío tiene dos vecinos y no puede emparejarse por completo. Para refutar basta señalar un subconjunto que viole la condición, y eso es un certificado de imposibilidad. Lo que cuesta es la demostración de la suficiencia, que usa inducción o caminos alternantes. Conecta con Emparejamiento, con Grafos bipartitos y con Flujos, porque admite una prueba por flujo máximo y corte mínimo.

### B08-C32 — Grafos aleatorios

La pregunta es cómo es un grafo típico cuando las aristas aparecen por azar. En el modelo clásico de Erdős y Rényi, con $n$ vértices, cada una de las $n(n-1)/2$ aristas posibles se incluye con probabilidad $p$, de forma independiente. La idea central es que propiedades globales, como estar conectado, cambian de manera brusca al subir $p$.

Un ejemplo breve: con diez vértices y $p = 0{,}3$, el número esperado de aristas es 13,5 y el grado esperado de cada vértice es 2,7. La clase une grafos con probabilidad y con simulación. Lo que cuesta es distinguir «esperado» de «típico» y no suponer que cada muestra se parece a la media. Conecta con Conectividad, con Caminos y con la probabilidad de B16 y las distribuciones que vendrán después.

### B08-C33 — Redes de dependencias curriculares

Esta clase responde a cómo usar un grafo para organizar un plan de estudios. Cada asignatura es un vértice y cada prerrequisito, un arco que va del requisito a la asignatura que lo necesita. La idea central es que un currículo coherente es un DAG: si hubiera un ciclo, nadie podría empezar.

Un ejemplo breve: este mismo programa tiene bloques con prerrequisitos, y B08 depende de B06. Un orden topológico de la red da un recorrido posible; la longitud del camino más largo indica cuántos periodos mínimos hacen falta. La clase propone detectar ciclos, calcular rutas críticas y encontrar bloques que desbloquean muchos otros. Lo que cuesta es tratar un caso real con honestidad: la red solo describe lo que está declarado. Conecta con DAG, BFS y DFS y Caminos mínimos.

### B08-C34 — Complejidad de coloreo

La pregunta final es por qué colorear es difícil y qué se hace entonces. Decidir si un grafo se puede colorear con dos colores es fácil, porque equivale a ser bipartito. Con tres colores o más, el problema es NP-completo: no se conoce un algoritmo rápido para todos los grafos y, si existiera, resolvería muchos otros problemas difíciles a la vez.

Un ejemplo breve: el método voraz puede usar muchos más colores que el óptimo si se elige mal el orden de los vértices, pero siempre usa como mucho el grado máximo más uno. El teorema de los cuatro colores afirma que todo mapa plano se colorea con cuatro, y su primera demostración requirió ayuda de ordenador. Lo que cuesta es entender qué significa «difícil» sin confundirlo con «imposible». Conecta con Coloreo, con Ciclos hamiltonianos y con la complejidad discreta de B10.

## Conceptos clave paso a paso

Esta sección reúne las ideas que sostienen todo el bloque. Se explican con calma, de la intuición a la definición, y cada una se apoya en la anterior.

### Un grafo es una relación dibujada

Empieza por una imagen. Pon puntos en una hoja y une con una línea cada pareja de puntos que tengan algo que ver. Eso es un grafo. Ahora quítale el dibujo y quédate con la lista: «A con B, A con C, B con D». Esa lista de pares es lo único que importa. Dos dibujos muy distintos pueden representar el mismo grafo si tienen la misma lista de pares.

La definición formal sigue a la intuición. Un grafo $G$ es un par $(V, E)$: $V$ es un conjunto finito de vértices y $E$ es un conjunto de aristas, cada una un par de vértices. Si el par es no ordenado, el grafo es no dirigido. Si es ordenado, es dirigido. Esta es la razón de que B06 sea prerrequisito: una relación simétrica sobre $V$ es un grafo no dirigido, y una relación cualquiera es un grafo dirigido.

La analogía de la red social ayuda, pero tiene un límite. En una red social real, la amistad puede ser desigual, cambiar con el tiempo y tener grados. El grafo simple lo reduce todo a «sí o no» y a un instante. Los grafos ponderados y dirigidos existen precisamente para recuperar parte de esa riqueza.

### El grado y el lema del apretón de manos

El grado de un vértice es el número de aristas que lo tocan. Si sumas los grados de todos los vértices, cada arista se cuenta dos veces, una por cada extremo. Por eso la suma de grados es el doble del número de aristas. Se llama lema del apretón de manos porque, en una fiesta, la suma de los apretones que ha dado cada persona es el doble del número de apretones.

Una consecuencia inmediata es que la cantidad de vértices con grado impar es siempre par. Si no fuera así, la suma de grados sería impar y no podría ser el doble de nada. Esta clase de razonamiento, contar lo mismo de dos maneras, es una herramienta que reaparece en todo el bloque y en el conteo posterior.

### Caminos, ciclos y conexión

Un camino es un viaje por aristas. Un ciclo es un viaje que vuelve al comienzo sin repetir vértices. Un grafo es conexo si, desde cualquier vértice, puedes llegar a cualquier otro. Una forma útil de pensar la conexión es la de «alcanzabilidad»: decir que dos vértices están en la misma componente es decir que se alcanzan entre sí, y la alcanzabilidad es una relación de equivalencia, exactamente el tipo de objeto que se estudió en B06.

Un error de lectura frecuente es creer que conexo significa «tiene muchas aristas». No es así. Un árbol es conexo con el mínimo posible de aristas, y un grafo con muchísimas aristas puede estar partido en dos islas. La conexión es una propiedad de la forma, no de la cantidad.

### Árboles: la red mínima

Un árbol es un grafo conexo sin ciclos. De esa sola frase se deduce casi todo. Si hay $n$ vértices, hay $n-1$ aristas. Entre dos vértices hay un único camino. Quitar una arista desconecta el grafo y añadir una crea justo un ciclo. Cada afirmación es la versión de las otras desde un ángulo distinto.

Puedes ver por qué sobran aristas con un argumento de conteo. Empieza con $n$ vértices sueltos, que son $n$ componentes. Cada arista que añades puede unir dos componentes y reducir el total en uno. Para llegar a una sola componente hacen falta al menos $n-1$ aristas. Si usas más, alguna arista cierra un ciclo. El árbol es el caso en que ninguna arista se desperdicia.

### BFS y DFS: dos maneras de explorar

Imagina que sueltas tinta en un vértice y la dejas expandirse. El BFS es la tinta que avanza por capas: primero ocupa los vecinos, luego los vecinos de los vecinos. Su herramienta es una cola, donde sale el que entró antes. El DFS es un explorador que se mete en un pasillo hasta el final y retrocede solo cuando no puede avanzar. Su herramienta es una pila, donde sale el último que entró.

El BFS tiene una propiedad especial: la capa en que aparece un vértice es su distancia al origen, medida en número de aristas. El DFS no da distancias, pero revela la estructura: qué aristas cierran ciclos, en qué orden se terminan de visitar los vértices y cuáles son las componentes. Casi todos los algoritmos del bloque son una variante de uno de los dos.

### Pesos, caminos mínimos y árboles generadores

Cuando las aristas tienen coste, aparecen dos preguntas que se parecen y no son iguales. La primera es el camino mínimo: ir de un punto a otro gastando lo menos posible. La segunda es el árbol generador mínimo: conectar todos los puntos gastando lo menos posible en total.

Dijkstra resuelve la primera con una idea simple. Mantiene una lista de distancias provisionales y, en cada paso, fija definitivamente el vértice más cercano que todavía no estaba fijado. Funciona porque, con pesos no negativos, nada que quede por visitar puede acortar un trayecto ya fijado. Kruskal resuelve la segunda ordenando las aristas de menor a mayor y aceptando cada una salvo que cierre un ciclo. Funciona por la propiedad del corte: la arista más barata que cruza cualquier división de los vértices puede formar parte de una solución óptima.

### Coloreo: restricciones convertidas en dibujo

Colorear un grafo es asignar a cada vértice una etiqueta, el color, de modo que los vecinos tengan etiquetas distintas. El número cromático es el menor número de colores que lo consigue. Hay una cota inferior natural: si hay un grupo de vértices todos unidos entre sí, cada uno necesita un color propio. Y hay una cota superior natural: el método voraz nunca necesita más colores que el grado máximo más uno, porque un vértice tiene como mucho ese número de vecinos y siempre le queda un color libre.

La parte difícil es la distancia entre ambas cotas. Hay grafos en que el número cromático es mucho mayor que el tamaño del mayor grupo de vértices mutuamente unidos. Que no exista una fórmula sencilla para el número cromático es el primer indicio de que el problema es difícil.

### Flujos, cortes y la idea de dualidad

Piensa en agua que circula por tuberías desde una fuente hasta un sumidero. Cada tubería tiene un caudal máximo. El flujo máximo es la mayor cantidad que puede llegar al sumidero. Un corte es una forma de separar la fuente del sumidero: elige un conjunto de vértices que contenga a la fuente y no al sumidero, y suma las capacidades de los arcos que salen de ese conjunto.

Todo flujo es menor o igual que cualquier corte, porque lo que atraviesa la frontera nunca supera la capacidad de la frontera. El teorema afirma algo más fuerte: existe un flujo y un corte con exactamente el mismo valor. Cuando ves esa coincidencia, sabes que ninguno puede mejorarse. Es un ejemplo de dualidad, una situación en que dos problemas distintos, uno de maximizar y otro de minimizar, acaban en la misma cifra.

### Emparejamiento y la condición de Hall

Tienes un grupo de personas y un grupo de tareas, con una lista de qué tarea acepta cada persona. ¿Se puede dar a cada persona una tarea distinta? Es el problema de emparejamiento en un grafo bipartito. La condición de Hall dice que la respuesta es sí exactamente cuando cualquier subconjunto de personas, tomado por separado, tiene al menos tantas tareas aceptables como miembros.

La mitad fácil es obvia: si tres personas solo aceptan dos tareas entre todas, nunca habrá tres tareas distintas para ellas. La mitad profunda es que ninguna otra obstrucción es posible. Si no hay un grupo así de «apretado», existe un reparto completo. Es una condición que permite demostrar tanto que algo se puede como que no se puede.

### Orden, dependencias y ausencia de ciclos

Cuando los arcos significan «esto debe ir antes que aquello», un ciclo es una contradicción lógica. El orden topológico es la lectura en línea recta de un DAG: una fila en la que cada tarea aparece después de todas las que necesita. Existe exactamente cuando no hay ciclos, y el algoritmo de Kahn lo construye retirando, una y otra vez, las tareas que no esperan a nadie.

Esta es la idea que sostiene el planificador de un programa de estudio, de un sistema de compilación o de una receta. También es la razón por la que el programa declara los prerrequisitos de cada bloque: si se pudieran enlazar en círculo, no habría por dónde empezar.

### Azar, redes y grandes números

En un grafo aleatorio cada arista posible se incluye con probabilidad $p$, de forma independiente. Aquí el significado de $p$ es sencillo: es la fracción de aristas que esperamos ver. El número esperado de aristas es $p$ por el número de pares, y el grado esperado de un vértice es $p(n-1)$.

Lo sorprendente es que propiedades enteras del grafo, como la conexión, cambian de manera casi abrupta cuando $p$ cruza ciertos valores. Este bloque solo enseña a mirar el fenómeno con simulaciones pequeñas y con cálculos exactos para $n$ muy pequeño; los resultados asintóticos se tratarán cuando haya probabilidad detrás.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado ejecutando código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: grados, BFS y matrices en un grafo de seis vértices

Considera seis vértices, A, B, C, D, E y F, y siete aristas: A-B, A-C, B-D, C-D, D-E, E-F y C-F.

Paso 1, los grados. A tiene vecinos B y C, así que grado dos. B tiene A y D: dos. C tiene A, D y F: tres. D tiene B, C y E: tres. E tiene D y F: dos. F tiene E y C: dos. La suma es 2+2+3+3+2+2 = 14, que es el doble de las siete aristas. El lema del apretón de manos se cumple, y los vértices de grado impar, C y D, son dos, un número par, como debe ser.

Paso 2, el BFS desde A. La capa cero es A. La capa uno son sus vecinos, B y C. De B y C se llega a D y a F, que forman la capa dos. De D y F se llega a E, que forma la capa tres. Las distancias desde A son entonces: B uno, C uno, D dos, F dos, E tres.

Paso 3, la matriz de adyacencia. Tiene un uno en la fila $u$ y la columna $v$ cuando hay arista entre $u$ y $v$. Al elevarla al cuadrado, la entrada de A a D da dos: hay dos recorridos de longitud dos, A-B-D y A-C-D. La entrada de A a A da dos, que es el grado de A. La entrada de la matriz al cubo entre A y F es cero, y la traza del cubo es cero, lo que indica que no hay triángulos. De hecho, este grafo es bipartito: A, D y F forman un equipo y B, C y E el otro. Todas las aristas cruzan de un equipo al otro.

```python
from collections import deque
aristas = [("A","B"),("A","C"),("B","D"),("C","D"),("D","E"),("E","F"),("C","F")]
vec = {}
for u, v in aristas:
    vec.setdefault(u, []).append(v)
    vec.setdefault(v, []).append(u)
print({k: len(x) for k, x in vec.items()}, sum(len(x) for x in vec.values()))
dist, cola = {"A": 0}, deque("A")
while cola:
    u = cola.popleft()
    for w in sorted(vec[u]):
        if w not in dist:
            dist[w] = dist[u] + 1
            cola.append(w)
print(dist)
```

### Ejemplo 2: camino mínimo y árbol generador mínimo en el mismo grafo

Ahora pon pesos a esas aristas: A-B vale 7, A-C vale 2, B-D vale 1, C-D vale 5, D-E vale 3, E-F vale 1 y C-F vale 10. La suma de todos los pesos es 29.

Paso 1, Dijkstra desde A. Fija A con distancia cero. Sus vecinos reciben distancias provisionales: B siete y C dos. El más cercano sin fijar es C, con dos. Desde C se mejora D a 2+5 = 7 y F a 2+10 = 12. Ahora el más cercano es B, con siete, y desde B se podría llegar a D con 7+1 = 8, que no mejora el siete. Se fija D con siete. Desde D, E recibe 7+3 = 10. Se fija E con diez. Desde E, F recibe 10+1 = 11, que mejora el doce. Resultado: C dos, B siete, D siete, E diez, F once. El camino mínimo a F es A-C-D-E-F, con coste once, y no el directo por C-F.

Paso 2, Kruskal. Ordena las aristas por peso: B-D uno, E-F uno, A-C dos, D-E tres, C-D cinco, A-B siete, C-F diez. Acepta B-D, E-F, A-C y D-E. Al llegar a C-D, une los grupos {A, C} y {B, D, E, F} sin cerrar ciclo, así que se acepta. Con eso hay cinco aristas, que son las necesarias para seis vértices, y el resto se rechaza porque cerraría un ciclo. El peso total es 1+1+2+3+5 = 12, frente a los 29 de la red entera.

Observa algo útil: el árbol de Kruskal incluye C-D, pero el camino mínimo a F pasa por A-C, C-D, D-E y E-F, que son también todas aristas del árbol. En este grafo coinciden, pero es una coincidencia: en general el árbol generador mínimo no contiene los caminos mínimos desde un origen.

### Ejemplo 3: flujo máximo igual a corte mínimo

Considera una red con cuatro vértices: la fuente $s$, dos intermedios $a$ y $b$, y el sumidero $t$. Los arcos y sus capacidades son: $s \to a$ con 10, $s \to b$ con 5, $a \to b$ con 15, $a \to t$ con 5 y $b \to t$ con 10. Es la red de la segunda figura del bloque.

Paso 1, busca caminos de aumento. El camino $s, a, t$ admite 5, porque el último arco solo tiene capacidad cinco. Envía 5. El camino $s, b, t$ admite 5, porque $s \to b$ solo tiene cinco. Envía 5. El camino $s, a, b, t$ admite 5, porque $s \to a$ ya tiene usados cinco de diez y le quedan cinco, y $b \to t$ tiene 10 con cinco usados. Envía 5. El flujo total es 15.

Paso 2, comprueba que no se puede mejorar. Los dos arcos que salen de $s$ tienen capacidades 10 y 5. El corte que deja solo $s$ de un lado cruza exactamente esos dos arcos y su capacidad es 15. Como ningún flujo puede superar a ningún corte, y tenemos un flujo de 15 y un corte de 15, ambos son óptimos.

Paso 3, mira los otros cortes para convencerte. El corte con $s$ y $a$ de un lado cruza $s \to b$, $a \to b$ y $a \to t$, con capacidad 5+15+5 = 25. El corte con $s$ y $b$ cruza $s \to a$, $b \to t$, con 10+10 = 20. El que deja $s$, $a$ y $b$ cruza $a \to t$ y $b \to t$, con 5+10 = 15. Los valores 15, 20, 25 y 15 confirman que el mínimo es quince.

### Ejemplo 4: orden topológico y la condición de Hall

Primera parte. Imagina cuatro bloques inventados, X1, X2, X3 y X4, con estas dependencias: X1 antes que X2; X2 antes que X3 y X4; X3 antes que X4. Es una red inventada para practicar, no el programa real. Aplica Kahn: solo X1 no espera a nadie, así que sale primero. Al quitarlo, X2 queda libre y sale. Ahora X3 queda libre, y finalmente X4. El orden X1, X2, X3, X4 es el único posible, porque la red es una cadena. Si se añadiera un quinto bloque independiente, habría varias posiciones válidas para él.

Segunda parte. Tres personas, Ana, Beto y Cris, y dos tareas, T1 y T2. Ana acepta T1 y T2, Beto solo T1, y Cris T1 y T2. Comprueba la condición de Hall mirando todos los subconjuntos: cada persona sola tiene una o dos tareas aceptables, cada pareja tiene dos, pero el trío completo tiene solo dos tareas para tres personas. La condición falla, así que no hay reparto completo. De hecho no hace falta enumerar nada: tres personas y solo dos tareas ya lo impiden, y el trío es el certificado de la imposibilidad.

Tercera parte, el coloreo voraz. En un ciclo de cinco vértices numerados de cero a cuatro, el método voraz en ese orden pinta el cero con el color cero, el uno con el uno, el dos con el cero, el tres con el uno y el cuatro, que toca al tres y al cero, con el dos. Hacen falta tres colores. Con dos no se podría, porque un ciclo de longitud impar no es bipartito.

### Ejemplo 5: un grafo aleatorio pequeño

Con diez vértices hay 45 pares. Si cada arista aparece con probabilidad 0,3, el número esperado de aristas es 45 por 0,3, es decir, 13,5. El grado esperado de cada vértice es nueve por 0,3, es decir, 2,7. Un grafo concreto puede tener más o menos aristas y la media solo describe lo que pasa a la larga.

Para ver un caso exacto, toma $n = 4$ y $p = 1/2$. Hay seis pares posibles y, por tanto, $2^6 = 64$ grafos distintos con los vértices etiquetados, todos igual de probables. Se pueden enumerar y contar los conexos: son 38. La probabilidad de que el grafo aleatorio sea conexo es entonces 38/64, que vale 0,59375. Es un buen recordatorio de que, incluso con cuatro vértices y una moneda, casi cuatro de cada diez grafos quedan partidos.

Una comprobación más: el número de árboles distintos con cinco vértices etiquetados es $5^3 = 125$, por la fórmula de Cayley, que se verá al contar. Eso permite estimar qué tan raro es un árbol entre todos los grafos de cinco vértices.

## Errores frecuentes y malentendidos

Estos son los tropiezos más repetidos al estudiar grafos. Reconocerlos de antemano ahorra horas.

Confundir el dibujo con el grafo. Dos dibujos con las aristas cruzadas de forma distinta pueden representar el mismo grafo. Lo que cuenta es la lista de pares. Cuando dudes, escribe las aristas.

Mezclar camino, recorrido y ciclo. Cada texto usa los términos a su manera. Fija una definición al empezar, y anota si permite repetir vértices o aristas. Muchas «contradicciones» entre dos fuentes son solo diferencias de vocabulario.

Creer que más aristas significa más conexión. Un grafo con muchísimas aristas puede estar partido en dos bloques sin ninguna arista entre ellos. La conexión depende de cómo se reparten las aristas, no de cuántas hay.

Aplicar Dijkstra con pesos negativos. El algoritmo supone que fijar un vértice es definitivo, y con pesos negativos un camino posterior podría acortarlo. Para ese caso existe otro algoritmo, más lento.

Confundir camino mínimo con árbol generador mínimo. Uno minimiza un trayecto entre dos vértices; el otro, el coste de conectar todo. Pueden coincidir en un ejemplo pequeño y diferir en el siguiente.

Pensar que el coloreo voraz es óptimo. El método voraz siempre da un coloreo válido, pero el número de colores depende del orden en que se visiten los vértices. Que haya funcionado una vez no prueba que sea el mejor posible.

Confundir ciclo euleriano con ciclo hamiltoniano. El primero recorre cada arista una vez y se decide mirando los grados. El segundo visita cada vértice una vez y es mucho más difícil. Una confusión común es aplicar el criterio de los grados pares al hamiltoniano.

Creer que un emparejamiento maximal es máximo. Si no se puede añadir ninguna arista más, el emparejamiento es maximal. Pero puede haber otro más grande, al que se llega con un camino alternante. Son dos palabras con significados distintos.

Dar por hecho que el orden topológico es único. Solo lo es cuando la red es una cadena. En general hay muchos órdenes válidos, y cualquier algoritmo correcto devuelve uno de ellos.

Tomar la media de un grafo aleatorio por lo que ocurre en cada muestra. El número esperado de aristas es 13,5 en el ejemplo del bloque, pero ninguna muestra puede tener 13,5 aristas. Lo esperado es un promedio, no un valor que haya que ver.

Olvidar la conservación del flujo. En los vértices intermedios, lo que entra debe ser igual a lo que sale. Un flujo que «pierde» agua por el camino no es un flujo.

Tratar «difícil» como «imposible». Que el coloreo sea NP-completo no significa que no se pueda resolver para un grafo concreto: significa que no se conoce un método que sea rápido para todos. En la práctica se usan heurísticas, cotas y resolutores que funcionan bien en muchos casos.

## Glosario bilingüe

- Grafo (graph): conjunto de vértices junto con aristas que unen pares de ellos.
- Vértice o nodo (vertex, node): cada punto del grafo.
- Arista (edge): conexión entre dos vértices.
- Arco (arc, directed edge): arista con sentido.
- Grado (degree): número de aristas que tocan a un vértice; en dirigidos, grado de entrada y de salida (in-degree, out-degree).
- Camino (path): sucesión de vértices consecutivos unidos por aristas, sin repetir vértices.
- Ciclo (cycle): camino cerrado que vuelve a su punto de partida.
- Conexo (connected): grafo en que entre cualquier par de vértices hay un camino.
- Componente conexa (connected component): trozo máximo conexo de un grafo.
- Fuertemente conexa (strongly connected): componente dirigida en que cada par de vértices se alcanza en ambos sentidos.
- Árbol (tree): grafo conexo sin ciclos.
- Bosque (forest): grafo sin ciclos, conexo o no.
- Bipartito (bipartite): grafo cuyos vértices se reparten en dos grupos sin aristas dentro de cada grupo.
- Coloreo (coloring): asignación de colores a los vértices de modo que vecinos tengan colores distintos.
- Número cromático (chromatic number): menor número de colores de un coloreo válido.
- Flujo (flow): asignación de cantidades a los arcos que respeta capacidades y conservación.
- Corte (cut): conjunto de aristas o vértices cuya retirada separa el grafo.
- Emparejamiento (matching): conjunto de aristas sin vértices en común.
- Hipergrafo (hypergraph): estructura cuyas hiperaristas son subconjuntos de vértices de cualquier tamaño.
- Matriz de adyacencia (adjacency matrix): tabla que indica qué pares de vértices están unidos.
- Matriz de incidencia (incidence matrix): tabla que indica qué vértice toca a qué arista.
- Recorrido en anchura (breadth-first search, BFS): exploración por capas con una cola.
- Recorrido en profundidad (depth-first search, DFS): exploración que avanza hasta el fondo y retrocede.
- Camino mínimo (shortest path): camino de menor longitud o peso total.
- Árbol generador (spanning tree): árbol que contiene todos los vértices de un grafo.
- Grafo acíclico dirigido (directed acyclic graph, DAG): grafo dirigido sin ciclos.
- Orden topológico (topological order): lista de vértices en que cada arco apunta hacia delante.
- Ciclo euleriano (Eulerian cycle): ciclo que usa cada arista exactamente una vez.
- Ciclo hamiltoniano (Hamiltonian cycle): ciclo que visita cada vértice exactamente una vez.
- Grafo aleatorio (random graph): grafo en que cada arista aparece con cierta probabilidad.
- NP-completo (NP-complete): clase de problemas para los que no se conoce algoritmo rápido general.

## Al terminar podrás

Al cerrar el bloque deberías ser capaz de lo siguiente.

- Modelar una situación real como grafo, eligiendo con criterio qué es un vértice y qué es una arista.
- Calcular grados, comprobar el lema del apretón de manos y usarlo para descartar dibujos imposibles.
- Distinguir camino, recorrido y ciclo, y decidir si un grafo es conexo y cuántas componentes tiene.
- Reconocer un árbol y justificar que tiene una arista menos que vértices.
- Decidir si un grafo es bipartito y, si no lo es, señalar un ciclo impar.
- Colorear un grafo pequeño con el método voraz y acotar su número cromático.
- Seguir a mano un BFS y un DFS y explicar cuándo conviene cada uno.
- Representar un grafo con lista de vecinos y con matriz, y elegir según el caso.
- Calcular un camino mínimo con Dijkstra y un árbol generador mínimo con Kruskal.
- Obtener un orden topológico y detectar un ciclo en una red de dependencias.
- Aplicar el criterio de los grados para decidir si existe un ciclo euleriano.
- Calcular un flujo máximo, exhibir un corte de igual valor y explicar por qué prueba la optimalidad.
- Usar la condición de Hall para decidir si un emparejamiento completo existe.
- Describir un grafo aleatorio, calcular el número esperado de aristas y simular uno pequeño.
- Explicar con palabras propias qué significa que el coloreo sea un problema difícil.

## El hilo entre las clases

Las veinticuatro clases forman una historia con tres grandes hilos que se cruzan.

El primer hilo es el del vocabulario y la conexión. Vértices y aristas dan las piezas. Los caminos permiten moverse. La conectividad pregunta si se llega a todas partes. Los árboles responden con la red conexa más económica. De aquí salen los algoritmos de exploración, BFS y DFS, que son la herramienta de trabajo de casi todo lo demás: calculan componentes, distancias, ciclos y órdenes.

El segundo hilo es el de las restricciones. El coloreo convierte conflictos en una pintura. Los grafos bipartitos son el caso de dos colores y alimentan el emparejamiento. El teorema de Hall pone una condición exacta, y la complejidad del coloreo explica por qué, a partir de tres colores, ya no hay una receta rápida para todos los casos. Los ciclos hamiltonianos comparten con el coloreo esa dificultad, mientras que los eulerianos muestran que dos problemas de apariencia parecida pueden tener dificultades muy distintas.

El tercer hilo es el de las redes con capacidad y sentido. Los grafos dirigidos y ponderados añaden dirección y coste. De ahí vienen los caminos mínimos, el orden topológico, las componentes fuertemente conexas y las redes de dependencias. Los flujos, los cortes y el teorema que los iguala cierran el hilo con una de las dualidades más bellas de las matemáticas discretas, y el teorema de Hall se revela como un caso particular de esa dualidad.

Dos clases miran hacia fuera. Las matrices de adyacencia e incidencia conectan los grafos con el álgebra lineal. Los grafos aleatorios los conectan con la probabilidad. Ambas anticipan bloques posteriores del programa: la primera, la representación y el cálculo con matrices; la segunda, el azar aplicado a estructuras. Los hipergrafos, por su parte, recuerdan que la noción de arista puede generalizarse.

Conviene estudiar el bloque con una pregunta guía en la cabeza: ¿qué relación estoy modelando y qué pregunta le hago? Casi todas las clases son una respuesta distinta a esa misma pregunta.

## Debates abiertos y límites

El primer límite es el del modelo. Un grafo describe una relación, pero decide por nosotros qué detalles se pierden. Una red social modelada como grafo simple ignora la intensidad, la dirección y el tiempo. Es lícito simplificar, pero hay que decir qué se simplifica. Cuando un resultado «del grafo» se usa para tomar decisiones sobre personas o servicios, la fidelidad del modelo importa más que la elegancia del algoritmo.

El segundo límite es el de la eficiencia. Para muchos problemas de este bloque hay algoritmos rápidos, como los recorridos, los caminos mínimos o el flujo. Para otros, como el coloreo, el ciclo hamiltoniano o los problemas de partición óptima, no se conoce ninguno. Si existe o no un algoritmo rápido para todos ellos es la gran pregunta abierta de la complejidad computacional, y este bloque solo la roza con ejemplos.

El tercer límite es el de los datos reales. Las redes reales son grandes, ruidosas y a veces incompletas. Calcular una distancia exacta en una red con millones de vértices puede ser costoso, y por eso se usan aproximaciones y muestreos. Los resultados sobre grafos aleatorios describen redes idealizadas; las redes reales suelen diferir de ellas de maneras interesantes y no siempre bien entendidas.

Hay además un debate de enseñanza. Algunos defienden empezar por los algoritmos y las aplicaciones, porque motivan. Otros prefieren las demostraciones, porque fijan el significado. Este bloque intenta mantener las dos cosas a la vez: cada algoritmo va acompañado de la razón por la que funciona.

Por último, un límite de honestidad. Las clases de este bloque son fichas por desarrollar. Los ejemplos de esta guía son pequeños, inventados y comprobados, y no pretenden ser un tratamiento completo. Cualquier dato histórico o resultado que quieras citar debe verificarse en una fuente primaria. Los casos con personas, páginas web o carreras son ficticios o ilustrativos, y no sustituyen a una auditoría de datos reales.

## Cómo estudiar el bloque

Sigue el orden de la tabla de clases, no el de los números. Empieza por las diez del núcleo conceptual y no pases a la segunda fase hasta que puedas explicar, sin mirar, qué es un árbol, qué es una componente y qué es un coloreo.

Dibuja siempre. Para cada definición, haz un ejemplo con cinco o seis vértices y un contraejemplo. La mayoría de las demostraciones de este bloque nacen de mirar un dibujo pequeño con atención.

Alterna lectura y práctica. Tras cada clase, resuelve a mano un ejercicio y luego repítelo con código. Si el código y la mano no coinciden, ese desacuerdo es la parte más instructiva del estudio. Anota cuál de los dos se equivocó y por qué.

Aprende los algoritmos como historias, no como listas de pasos. BFS es tinta que se expande. DFS es un explorador que retrocede. Dijkstra es fijar al más cercano. Kruskal es aceptar lo barato si no cierra un ciclo. Kahn es retirar lo que nadie espera. Ford-Fulkerson es seguir empujando mientras haya sitio. Si recuerdas la historia, la receta se reconstruye sola.

Practica las demostraciones cortas. Prueba con las más sencillas: el lema del apretón de manos, que un árbol tiene $n-1$ aristas, que un grafo bipartito no tiene ciclos impares. Cuando te salgan con fluidez, intenta el teorema de Hall.

Reserva una sesión para revisar errores. Con la lista de errores frecuentes de esta guía, repasa tus propios ejercicios y marca cuáles caíste. Es más eficaz que releer teoría.

Y no te desanimes con los nombres. Haz una tarjeta con cada término, su definición en una frase y un dibujo. En una semana, el vocabulario deja de ser un obstáculo.

## Para dar el bloque por cerrado

Da el bloque por cerrado cuando puedas responder que sí a todo lo siguiente, sin consultar apuntes.

- Explicas con tus palabras qué es un grafo y cómo se relaciona con una relación simétrica de B06.
- Calculas grados y compruebas el lema del apretón de manos en un grafo de seis o siete vértices.
- Ejecutas a mano un BFS y un DFS y obtienes distancias, componentes y un ciclo cuando existe.
- Decides si un grafo es un árbol, un bosque o ninguna de las dos cosas, y justificas la respuesta.
- Ejecutas Dijkstra y Kruskal sobre un grafo ponderado pequeño y explicas por qué son distintos.
- Produces un orden topológico y detectas un ciclo en una red de dependencias.
- Decides si existe un ciclo euleriano sin buscarlo, y explicas por qué no se puede hacer lo mismo con el hamiltoniano.
- Calculas un flujo máximo y un corte mínimo de igual valor y los usas como certificados de optimalidad.
- Aplicas la condición de Hall y señalas el subconjunto que la viola cuando falla.
- Calculas el número esperado de aristas de un grafo aleatorio y distingues lo esperado de lo típico.
- Resuelves las preguntas de la [autoevaluación](AUTOEVALUACION.md) y entiendes cada respuesta.

Recuerda que esta es una guía de estudio. Que tú la domines no convierte las clases en «completas»: ninguna de las veinticuatro está desarrollada y ninguna ha pasado una revisión humana independiente.

## Referencias

- Diestel, R., *Graph Theory*, texto clásico y de acceso abierto en su sitio oficial: cubre conectividad, árboles, coloreo, flujos, emparejamiento y grafos aleatorios. Consulta en línea no verificada de la edición.
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. y Stein, C., *Introduction to Algorithms*: capítulos sobre recorridos, caminos mínimos, árboles generadores y flujo máximo. Consulta en línea no verificada de la edición.
- Bondy, J. A. y Murty, U. S. R., *Graph Theory*: tratamiento amplio con demostraciones detalladas. Consulta en línea no verificada de la edición.
- West, D. B., *Introduction to Graph Theory*: texto introductorio con muchos ejercicios. Consulta en línea no verificada de la edición.
- Documentación oficial de Python sobre `collections.deque` y `heapq`, usadas en los ejemplos. Consulta en línea no verificada de la versión empleada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B07 Teoría de números](../B07/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B09 Recurrencias →](../B09/README.md)**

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
