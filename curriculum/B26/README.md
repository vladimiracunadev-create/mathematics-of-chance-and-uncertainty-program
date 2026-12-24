<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 26 — Procesos estocásticos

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

**[← B25 Regresión y causalidad](../B25/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B27 Teoremas límite →](../B27/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 26 — Procesos estocásticos](../../assets/diagramas/bloques/B26.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Hasta aquí el programa ha trabajado con una pregunta de fotografía: «¿qué probabilidad tiene este suceso?» o «¿cómo se reparte esta variable aleatoria?». Este bloque cambia la pregunta por una de película. Ya no hay una sola cantidad incierta, hay una cantidad incierta que **evoluciona**. El saldo de una caja día a día, el número de llamadas que llegan a un teléfono, el estado del tiempo mañana, la posición de una partícula que se agita en un líquido. Cada una de esas historias es una sucesión de azares encadenados, y su estudio se llama teoría de los procesos estocásticos.

La palabra «estocástico» significa, simplemente, «con azar». Un proceso estocástico es una colección de variables aleatorias, una por cada instante que nos interese. Si miramos los instantes uno por uno, tenemos una variable aleatoria corriente. Si los miramos todos a la vez, tenemos una trayectoria entera, y lo interesante pasa entre un instante y el siguiente: cómo se parecen, cómo se influyen, qué se olvida y qué se recuerda.

El bloque recorre tres grandes familias. La primera es la de los procesos de tiempo discreto, donde el reloj avanza a saltos: la caminata aleatoria y las cadenas de Markov. La segunda es la de los procesos de tiempo continuo con saltos, como el proceso de Poisson, que cuenta llegadas, y los de renovación o de nacimiento y muerte. La tercera es la de los procesos continuos y rugosos, como el movimiento browniano y sus derivados, que sirven para modelar fenómenos que se agitan sin descanso. Un hilo transversal une las tres: las martingalas, que formalizan la idea de «juego justo», y las filtraciones, que formalizan la idea de «lo que se sabe hasta ahora».

No hace falta que sientas vértigo ante tanta palabra nueva. Casi todo el bloque nace de dos intuiciones muy sencillas. La primera dice que el futuro depende del presente y no de cómo se llegó a él, y de ahí sale Markov. La segunda dice que los cambios en intervalos separados no se estorban entre sí, y de ahí sale la independencia de incrementos que comparten la caminata, Poisson y Brown. Si retienes esas dos frases, el resto del bloque son variaciones.

Una advertencia de honestidad antes de seguir. Este documento es una guía de estudio y no una clase terminada. El temario de las 29 clases está revisado, pero ninguna de las clases de este bloque está desarrollada todavía: son fichas por desarrollar. Solo cinco clases de todo el programa (B01-C01, C03, C05, C07 y C09) lo están. Por eso aquí verás explicaciones, ejemplos comprobados con código y ejercicios de orientación, pero nunca una afirmación de que una clase del bloque esté completa o revisada por una persona ajena al proyecto.

También conviene dejar claro el espíritu. Los procesos estocásticos se usan para entender colas, inventarios, poblaciones, señales, sistemas de fiabilidad y muchas otras cosas. Aquí los ejemplos de dinero, juegos o precios son ejercicios ficticios de análisis. No son consejos de apuesta ni de inversión, y ningún modelo de este bloque predice un sorteo genuinamente aleatorio.

## Por qué está en ese lugar de la ruta

B26 tiene dos prerrequisitos de bloque: [B18](../B18/README.md), de variables aleatorias, y [B17](../B17/README.md), de probabilidad condicional. No son un adorno. Cada uno aporta una pieza sin la cual nada de lo que sigue se sostiene.

De B18 llegan las variables aleatorias, sus distribuciones, la esperanza, la varianza y la covarianza. Un proceso estocástico es, al fin y al cabo, una familia de variables aleatorias. Cuando preguntemos cuánto vale en promedio el proceso en el instante diez, estaremos calculando una esperanza. Cuando preguntemos cómo se relaciona lo que pasa hoy con lo que pasa mañana, estaremos calculando una covarianza. Sin esos conceptos, el vocabulario del bloque no tendría con qué traducirse.

De B17 llega la probabilidad condicional. La propiedad de Markov se enuncia con una condicional: la probabilidad del futuro dado el presente y el pasado es igual a la probabilidad del futuro dado solo el presente. La martingala también se define con una esperanza condicional: la mejor predicción de mañana, sabiendo todo lo de hoy, es el valor de hoy. Los árboles, el teorema de la probabilidad total y la noción de independencia condicional se reutilizan a cada paso.

Hay una razón de método para este orden. La justificación del bloque dice que los procesos dependientes exigen separar dinámicas discretas, continuas y filtraciones. Esa frase es una advertencia: si mezclamos sin cuidado un proceso que avanza a saltos con otro que avanza de forma continua, o si olvidamos qué información está disponible en cada momento, llegamos a conclusiones que parecen razonables y son falsas. El bloque está construido para que aprendas a distinguir esas tres cosas antes de combinarlas.

Una última razón: B26 prepara terreno. Los bloques que vienen después hablan de teoremas límite y de convergencia, y de inferencia sobre datos que llegan en el tiempo. Los teoremas límite se entienden mejor cuando ya has visto que la suma de pasos independientes forma una caminata, y que una caminata, vista desde lejos, se parece a un movimiento browniano. Las martingalas reaparecen en las desigualdades de concentración. Y la idea de distribución estacionaria sostiene los métodos de simulación que usan cadenas de Markov. Quien llega a esos temas con B26 digerido avanza más rápido.

## Antes de empezar

Para leer este bloque con provecho necesitas tres cosas. La primera es manejar con soltura la esperanza y la varianza de una variable aleatoria, sobre todo su comportamiento al sumar variables independientes. La segunda es manejar la probabilidad condicional y la regla de la probabilidad total. La tercera es un poco de álgebra con matrices pequeñas: saber multiplicar dos matrices de dos por dos o de tres por tres, sin miedo.

No hace falta cálculo avanzado ni teoría de la medida. Cuando una clase necesite una idea técnica, como una integral o un límite, la presentaremos con intuición primero. En las clases de tiempo continuo aparecerán exponenciales y densidades. Si recuerdas que la densidad de una variable continua se integra para hallar probabilidades, bastará.

Los ejemplos numéricos de este documento se comprobaron con código corto de Python. Usamos sobre todo el módulo de fracciones exactas, porque en las cadenas de Markov los resultados suelen ser fracciones simples como dos tercios, y ver la fracción aclara más que un decimal. También usamos números aleatorios para simular trayectorias. Cuando un número viene de una simulación, lo diremos, porque una simulación da una estimación y no un valor exacto.

Una nota de notación. Escribiremos un proceso como una familia $X_t$, donde la letra $t$ es el instante, el «tiempo». Si $t$ toma valores enteros (0, 1, 2, …), hablamos de tiempo discreto. Si toma cualquier valor real no negativo, hablamos de tiempo continuo. La letra $X$ guarda el valor del proceso en ese instante, y a veces lo llamaremos el estado. El conjunto de todos los valores posibles se llama espacio de estados. Cada símbolo se explica la primera vez que aparece, y el glosario del final trae el equivalente en inglés de cada término.

Un consejo de actitud. Los procesos estocásticos tienen fama de difíciles, y en parte la merecen, pero la dificultad suele venir de la notación, no de las ideas. Si una fórmula te agobia, tradúcela a una frase: «lo que pasa mañana solo depende de hoy», «los cambios en tramos distintos son independientes», «en promedio, no ganas ni pierdes». Con esas frases en la cabeza, cada fórmula del bloque se vuelve una forma precisa de decir algo que ya entiendes.

## Mapa del bloque

El bloque tiene 29 clases en dos fases. La primera, el núcleo conceptual, reúne diez clases que presentan los personajes principales: procesos indexados, estacionariedad, incrementos, caminata aleatoria, Markov, Poisson temporal, browniano, martingalas, tiempo de parada y filtraciones. La segunda, profundización y transferencia, reúne diecinueve clases que abren cada tema por separado: distribuciones finito-dimensionales, toda la teoría de cadenas de Markov, procesos de llegadas y de nacimiento y muerte, procesos gaussianos, movimiento browniano geométrico, variación cuadrática, teoría de martingalas, simulación, modelos ocultos, series de tiempo y una primera mirada a las ecuaciones estocásticas.

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas se leen «ayuda a entender a».

```mermaid
flowchart TD
  PI[Procesos indexados] --> ES[Estacionariedad]
  PI --> IN[Incrementos]
  IN --> CA[Caminata aleatoria]
  CA --> MK[Markov]
  CA --> BR[Browniano]
  IN --> PO[Poisson temporal]
  MK --> CM[Cadenas y matrices de transición]
  CM --> RT[Recurrentes y transitorios]
  RT --> CC[Clases comunicantes]
  CC --> DE[Distribución estacionaria]
  CM --> AB[Cadenas absorbentes]
  PO --> TL[Tiempos de llegada]
  TL --> RE[Renovación]
  PO --> NM[Nacimiento y muerte]
  PO --> NH[Poisson no homogéneo]
  PI --> FI[Filtraciones]
  FI --> MA[Martingalas]
  MA --> TP[Tiempo de parada]
  TP --> PA[Parada opcional]
  BR --> GB[Browniano geométrico]
  BR --> VC[Variación cuadrática]
  VC --> EE[Ecuaciones estocásticas]
  GB --> EE
  PI --> GA[Procesos gaussianos]
  ES --> TS[Series de tiempo]
  MK --> HM[Modelos ocultos]
  CA --> SI[Simulación de trayectorias]
```

La primera figura es un mapa visual de las 29 clases, ordenadas como se estudian. Las diez tarjetas de color ámbar de la parte superior forman el núcleo conceptual y las diecinueve azules de la parte inferior, la profundización. Los números dentro de cada círculo indican la secuencia de estudio, que es la que importa. Los identificadores de clase heredados del programa (por ejemplo C01, C03, C05) avanzan de dos en dos en la primera fase y de uno en uno en la segunda, pero eso no mide dificultad: manda el orden del mapa.

![Mapa de las 29 clases del bloque en dos fases](../../assets/diagrams/B26/01-mapa-de-clases.svg)

La segunda figura resume el ejemplo más importante del bloque: una cadena de Markov de dos estados. A la izquierda se ve el grafo, con los estados «Seco» y «Lluvioso» y las probabilidades de pasar de uno a otro (0,8 y 0,2 desde Seco; 0,4 y 0,6 desde Lluvioso). A la derecha, unas barras muestran qué ocurre si hoy está seco: la probabilidad de que lo esté en un día cualquiera lejano baja de 1 a 0,8, luego a 0,72, a 0,688 y, con los días, se acerca a dos tercios. Ese número, dos tercios, es la distribución estacionaria. Volveremos sobre esta figura al hablar de cadenas de Markov y de distribución estacionaria.

![Cadena de Markov de dos estados y convergencia a la distribución estacionaria](../../assets/diagrams/B26/02-cadena-de-markov-y-estacionaria.svg)

Si lees ambos dibujos juntos aparece la forma del bloque. El primero te dice por dónde caminar y el segundo te enseña el paisaje típico al que se llega: un sistema que evoluciona al azar, olvida de dónde partió y se asienta en un reparto estable.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B26-C01 — Procesos indexados](B26-C01.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C03 — Estacionariedad](B26-C03.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C05 — Incrementos](B26-C05.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C07 — Caminata aleatoria](B26-C07.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C09 — Markov](B26-C09.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C11 — Poisson temporal](B26-C11.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C13 — Browniano](B26-C13.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C15 — Martingalas](B26-C15.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C17 — Tiempo de parada](B26-C17.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C19 — Filtraciones](B26-C19.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C21 — Distribuciones finito-dimensionales](B26-C21.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C22 — Cadenas de Markov y matrices de transición](B26-C22.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C23 — Estados recurrentes y transitorios](B26-C23.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C24 — Clases comunicantes](B26-C24.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C25 — Distribución estacionaria](B26-C25.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C26 — Cadenas absorbentes](B26-C26.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C27 — Tiempos de llegada](B26-C27.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C28 — Procesos de renovación](B26-C28.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C29 — Procesos de nacimiento y muerte](B26-C29.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C30 — Procesos de Poisson no homogéneos](B26-C30.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C31 — Procesos gaussianos](B26-C31.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C32 — Movimiento browniano geométrico](B26-C32.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C33 — Variación cuadrática](B26-C33.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C34 — Martingalas y submartingalas](B26-C34.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C35 — Teorema de parada opcional e hipótesis](B26-C35.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C36 — Simulación de trayectorias](B26-C36.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C37 — Modelos ocultos de Markov](B26-C37.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C38 — Series de tiempo y autocovarianza](B26-C38.md) | 📝 ficha (por desarrollar) | B18, B17 |
| [B26-C39 — Ecuaciones estocásticas introductorias](B26-C39.md) | 📝 ficha (por desarrollar) | B18, B17 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción responde a una pregunta, dice cuál es la idea central, da un ejemplo breve, avisa de lo que suele costar y señala con qué otras clases se conecta. Las 29 clases del bloque son fichas por desarrollar: lo que lees es temario revisado y no una clase terminada. Las cifras de los ejemplos se comprobaron con código.

### B26-C01 — Procesos indexados

La pregunta de partida es qué significa tener «una variable aleatoria que cambia con el tiempo». La respuesta es una familia de variables aleatorias, una por cada valor de un índice. El índice suele ser el tiempo, pero también puede ser una posición en el espacio. Si el índice es discreto, hablamos de una sucesión; si es continuo, de una curva aleatoria.

Un ejemplo breve: lanzar una moneda cada minuto y anotar cuántas caras van. En el minuto 1 hay una variable, en el minuto 2 otra, y juntas forman el proceso. Una realización completa, por ejemplo 0, 1, 1, 2, 3, se llama trayectoria. Cuesta distinguir el proceso (la regla que genera todas las trayectorias posibles) de una trayectoria concreta (una sola historia ya ocurrida). Esta clase fija el vocabulario: espacio de estados, índice, trayectoria. Todo el bloque se apoya en ella y prepara a Estacionariedad e Incrementos.

### B26-C03 — Estacionariedad

Responde a cuándo las reglas de un proceso no cambian con el tiempo. Un proceso es estacionario en sentido estricto si mirar la película desplazada en el tiempo no altera su distribución. Hay una versión más suave, la estacionariedad débil: la media es constante y la covarianza entre dos instantes depende solo de cuánto los separa, no de dónde estén.

Un ejemplo breve: el ruido de fondo de un micrófono en una sala silenciosa suele comportarse igual a las tres y a las cuatro de la tarde. En cambio, el saldo acumulado de una caminata aleatoria se aleja del origen y su varianza crece, así que no es estacionario. Cuesta confundir «estacionario» con «quieto»: un proceso estacionario se mueve mucho, lo que no cambia son sus reglas. Se conecta con Series de tiempo y autocovarianza y con Distribución estacionaria, que usa el mismo adjetivo con otro sentido.

### B26-C05 — Incrementos

La pregunta es qué ocurre entre dos instantes: cuánto cambia el proceso. Un incremento es la diferencia entre el valor final y el inicial de un tramo. Dos propiedades organizan casi todo el bloque. Los incrementos independientes dicen que los cambios en tramos que no se solapan no se influyen. Los incrementos estacionarios dicen que la distribución del cambio solo depende de la longitud del tramo.

Un ejemplo breve: si cuentas las llamadas recibidas de nueve a diez y de diez a once, y las llamadas de la segunda hora no dependen de las de la primera, tienes incrementos independientes. Lo que cuesta es ver que independencia de incrementos no significa independencia de valores: el valor en el instante dos depende del valor en el uno, porque contiene el mismo trozo. Esta clase prepara Caminata aleatoria, Poisson temporal y Browniano.

### B26-C07 — Caminata aleatoria

Responde a qué pasa cuando se suman pasos aleatorios independientes. En la caminata simple, en cada instante se da un paso de +1 o de −1 con igual probabilidad, y la posición es la suma de los pasos. La idea central es que la posición tiene esperanza cero pero una varianza que crece con el número de pasos, de modo que la dispersión crece como la raíz de ese número.

Un ejemplo breve: tras 4 pasos, la probabilidad de volver al origen es 6/16 = 0,375, porque hay 6 secuencias con dos pasos hacia arriba y dos hacia abajo entre 16 posibles. Tras 10 pasos baja a 252/1024, casi 0,246. Cuesta aceptar que «equilibrado» no implique «vuelve pronto». La clase trata también la ruina del jugador, con datos ficticios. Conecta con Incrementos, Markov y Browniano, que es su límite continuo.

### B26-C09 — Markov

La pregunta es cuánta memoria necesita un proceso para predecir su futuro. La propiedad de Markov dice que, dado el presente, el pasado no aporta nada más. La probabilidad de lo que viene depende solo del estado actual. Es una simplificación enorme y a la vez razonable en muchos sistemas.

Un ejemplo breve: en un juego de mesa con dado y casillas, la posición siguiente depende de la actual y del dado, no del camino recorrido. Cuesta ver que la propiedad depende de qué llamamos «estado»: si el estado olvida información relevante, el proceso deja de ser markoviano, pero a veces basta ampliar el estado para recuperarla. La clase introduce la idea en general y sirve de puerta a Cadenas de Markov y matrices de transición. Se conecta con Caminata aleatoria, que es su primer ejemplo.

### B26-C11 — Poisson temporal

Responde a cómo se modelan eventos que llegan al azar y por separado: clientes, llamadas, fallos. En el proceso de Poisson de tasa λ (la letra griega lambda, el número medio de eventos por unidad de tiempo), el número de eventos en un intervalo de duración t sigue una distribución de Poisson de media λt, y los tiempos entre eventos son exponenciales.

Un ejemplo breve: si llegan 3 clientes por hora en promedio, la probabilidad de que en media hora no llegue ninguno es e elevado a −1,5, aproximadamente 0,223. La probabilidad de que lleguen dos o más es de unos 0,442. Cuesta distinguir los dos relojes: el que cuenta eventos (Poisson) y el que mide esperas (exponencial). Se conecta con Incrementos, con Tiempos de llegada y con los procesos de Poisson no homogéneos.

### B26-C13 — Browniano

La pregunta es cómo modelar un movimiento que se agita sin parar, sin saltos y sin dirección. El movimiento browniano estándar parte de cero, tiene incrementos independientes y normales, con varianza igual a la duración del tramo, y trayectorias continuas. Es el equivalente continuo de la caminata aleatoria.

Un ejemplo breve: tomemos una caminata de 100 pasos de ±1; su desviación típica es 10. Con un browniano, la desviación en un tiempo t es la raíz de t. Lo que cuesta es la rareza de sus trayectorias: son continuas pero tan quebradas que no tienen una pendiente definida en ningún punto. La clase se apoya en Caminata aleatoria e Incrementos, y abre Browniano geométrico, Variación cuadrática y Ecuaciones estocásticas.

### B26-C15 — Martingalas

Responde a la pregunta de qué es un «juego justo» en lenguaje matemático. Una martingala es un proceso cuya mejor predicción del futuro, sabiendo todo lo ocurrido, es el valor presente. En promedio, no se gana ni se pierde. Se formaliza con la esperanza condicional, que viene de B17 y B18.

Un ejemplo breve: el saldo de un jugador que apuesta una unidad a cara o cruz con una moneda justa es una martingala, porque su esperanza condicional mañana es el saldo de hoy. Cuesta creer que una martingala no se pueda «batir» con una estrategia ingeniosa, y la clase siguiente matiza esa idea. Se conecta con Filtraciones, que dicen qué información se tiene, y con Martingalas y submartingalas, que la generaliza.

### B26-C17 — Tiempo de parada

La pregunta es cuándo tiene sentido decir «paro cuando ocurra tal cosa». Un tiempo de parada es una regla para detenerse que solo puede mirar el pasado y el presente, nunca el futuro. «Paro la primera vez que mi saldo llega a 10» es una regla legítima. «Paro justo antes de la mayor caída» no lo es, porque exige adivinar.

Un ejemplo breve: en la caminata simple, el primer instante en que se alcanza +5 es un tiempo de parada, y puede ser infinito si nunca se alcanza. Cuesta sentir por qué importa no ver el futuro: por esa razón una estrategia de parada no puede convertir un juego justo en favorable bajo condiciones razonables. Se conecta con Filtraciones y con Teorema de parada opcional e hipótesis.

### B26-C19 — Filtraciones

Responde a cómo se describe, de forma matemática, la información disponible en cada instante. Una filtración es una sucesión creciente de colecciones de sucesos: la del instante t contiene todo lo que ya se puede saber en t. Crece porque con el tiempo se aprende y no se olvida.

Un ejemplo breve: en tres lanzamientos de moneda, al principio solo se conocen sucesos triviales, después de uno se sabe cómo salió el primero, y así hasta saber las tres caras o cruces. Se dice que un proceso está adaptado si su valor en t se conoce con la información de t. Cuesta porque es muy abstracta; la analogía de una libreta en la que solo se añaden notas ayuda. Cierra el núcleo y sostiene Martingalas, Tiempo de parada y el resto del bloque.

### B26-C21 — Distribuciones finito-dimensionales

La pregunta es qué datos bastan para describir un proceso entero. La respuesta son las distribuciones conjuntas de sus valores en cualquier lista finita de instantes. Si sabemos cómo se reparten juntos (X en t1, X en t2, …, X en tk) para todos los k y todas las listas, el proceso queda determinado en su sentido probabilístico.

Un ejemplo breve: para un browniano, basta saber que cualquier lista de valores es un vector normal con ciertas medias y covarianzas. Cuesta ver que dos procesos distintos como objetos pueden tener las mismas distribuciones finito-dimensionales, de modo que la descripción deja fuera detalles como la continuidad. Se conecta con Procesos gaussianos, donde estas distribuciones son normales, y con Estacionariedad.

### B26-C22 — Cadenas de Markov y matrices de transición

Responde a cómo se calculan probabilidades de futuro en un sistema markoviano con un número finito de estados. Todo se guarda en una matriz de transición: la fila i contiene las probabilidades de pasar del estado i a cada estado, y cada fila suma 1. Multiplicar matrices equivale a avanzar varios pasos.

Un ejemplo breve: con estados Seco y Lluvioso y matriz de filas (0,8; 0,2) y (0,4; 0,6), la probabilidad de estar seco dentro de dos días, partiendo de seco, es 18/25 = 0,72. Dentro de tres días es 0,688. Cuesta recordar si se multiplica por la izquierda o por la derecha y confundir filas con columnas. Es la clase central de la segunda fase. Conecta con Markov y desemboca en Recurrentes, Comunicantes, Estacionaria y Absorbentes.

### B26-C23 — Estados recurrentes y transitorios

La pregunta es si un sistema que sale de un estado volverá a él. Un estado es recurrente si, partiendo de él, se regresa con probabilidad 1. Es transitorio si existe una probabilidad positiva de no volver jamás. En un estado transitorio, el sistema acaba abandonándolo para siempre.

Un ejemplo breve: en una cadena con un estado «absorbente» al que se puede llegar pero del que no se sale, los demás estados que lo alcanzan son transitorios. Cuesta la diferencia entre «volver con probabilidad 1» y «volver pronto»: un estado puede ser recurrente y tardar, en promedio, muchísimo en volver. La clase usa los tiempos de retorno. Se conecta con Cadenas de Markov y con Clases comunicantes, donde se verá que la recurrencia es una propiedad de la clase entera.

### B26-C24 — Clases comunicantes

Responde a cómo se divide el espacio de estados en bloques que se alcanzan unos a otros. Dos estados se comunican si desde cada uno se puede llegar al otro. Esa relación parte los estados en clases. Una cadena con una sola clase se llama irreducible: desde cualquier estado se puede llegar a cualquier otro.

Un ejemplo breve: en un mapa de metro con una línea cerrada, todas las estaciones se comunican. En un juego donde cada ronda avanza una casilla sin retroceso, ningún estado se comunica con los anteriores. Cuesta distinguir «alcanzar» de «comunicar», porque el primero va en un sentido y el segundo en dos. Se apoya en Recurrentes y Transitorios, y prepara la Distribución estacionaria, que es única en las cadenas irreducibles de la clase adecuada.

### B26-C25 — Distribución estacionaria

La pregunta es hacia dónde se asienta un sistema tras mucho tiempo. Una distribución estacionaria es un reparto de probabilidades entre estados que, tras aplicar un paso de la cadena, queda igual. Se halla resolviendo un pequeño sistema de ecuaciones. Bajo condiciones razonables, la cadena la alcanza sin importar el estado inicial.

Un ejemplo breve: para la cadena Seco/Lluvioso, la distribución estacionaria es (2/3, 1/3): a la larga, dos de cada tres días son secos, y partir de seco o de lluvioso da lo mismo. Cuesta saber cuándo existe y es única, y cuándo la cadena oscila sin asentarse. Conecta con Clases comunicantes, con Cadenas absorbentes (donde no hay una estacionaria única) y con las simulaciones de cadenas.

### B26-C26 — Cadenas absorbentes

Responde a qué pasa cuando hay estados de los que ya no se sale. En una cadena absorbente, hay estados absorbentes y el sistema termina atrapado en alguno. Dos preguntas guían la clase: cuántos pasos se tardará, en promedio, en quedar atrapado, y en cuál de los estados absorbentes se acabará.

Un ejemplo breve: un jugador ficticio con 1, 2 o 3 unidades que apuesta una unidad a la vez con una moneda justa, y se retira con 0 o con 4. La matriz fundamental da esperas medias de 3, 4 y 3 pasos, y probabilidades de llegar a 4 de 1/4, 1/2 y 3/4. Cuesta construir bien la matriz fundamental, una inversa de matriz. Conecta con Cadenas de Markov, Recurrentes y Transitorios y con la ruina del jugador de la caminata aleatoria.

### B26-C27 — Tiempos de llegada

La pregunta es cuándo ocurre el n-ésimo evento de un proceso de conteo. Si el conteo es de Poisson, los tiempos entre llegadas son exponenciales independientes, y el tiempo hasta la n-ésima llegada es la suma de n exponenciales. Hay una dualidad entre «contar» y «esperar».

Un ejemplo breve: con 3 llegadas por hora, la probabilidad de esperar más de 20 minutos hasta la siguiente es e elevado a −1, cerca de 0,368. Cuesta aceptar la falta de memoria de la exponencial: si ya esperaste 20 minutos, la espera restante tiene la misma distribución que al principio. Se apoya en Poisson temporal, abre Procesos de renovación y se relaciona con Nacimiento y muerte.

### B26-C28 — Procesos de renovación

Responde a qué pasa si las esperas entre eventos son independientes e idénticas pero no exponenciales. Un proceso de renovación cuenta eventos cuyos tiempos entre llegadas son independientes y tienen la misma distribución, la que sea. El de Poisson es el caso particular exponencial.

Un ejemplo breve: una bombilla se cambia al fundirse; el tiempo de vida es la espera, y cada cambio «renueva» el sistema. Si la vida media es de 2 años, a la larga se hacen unos 0,5 cambios por año. Cuesta la paradoja de la inspección: al llegar en un momento cualquiera, el intervalo que nos toca tiende a ser más largo que el típico. Se apoya en Tiempos de llegada y se relaciona con la fiabilidad y las colas.

### B26-C29 — Procesos de nacimiento y muerte

La pregunta es cómo modelar una población o una cola que crece o decrece de uno en uno. En un proceso de nacimiento y muerte, el estado es un entero y solo puede subir o bajar una unidad. Las tasas de subida y de bajada pueden depender del estado, y de ahí salen las colas, las poblaciones y los inventarios.

Un ejemplo breve: en una caja con llegadas a tasa 2 por minuto y servicios a tasa 3, la fracción de tiempo con la caja vacía es 1/3 y el número medio de clientes en el sistema es 2. Cuesta ver que la fórmula solo vale si la tasa de servicio supera a la de llegadas. Conecta con Poisson temporal, con Cadenas de Markov y con la Distribución estacionaria, que aquí se calcula con un balance entre subidas y bajadas.

### B26-C30 — Procesos de Poisson no homogéneos

Responde a qué pasa cuando la tasa de llegadas cambia con el tiempo. Un proceso de Poisson no homogéneo tiene una función de intensidad que varía, por ejemplo con la hora del día. El número esperado de eventos en un tramo es la integral de la intensidad, y cuando es constante recuperamos el caso homogéneo.

Un ejemplo breve: si la tasa es 2 por hora en la primera hora y 6 en la segunda, el número esperado de eventos en las dos horas es 8, y el conteo sigue una Poisson de media 8. Cuesta recordar que los incrementos siguen siendo independientes pero ya no son estacionarios. Se apoya en Poisson temporal y Tiempos de llegada, y es un modelo habitual de demanda con picos.

### B26-C31 — Procesos gaussianos

La pregunta es cómo describir un proceso cuya distribución completa se fija con una media y una función de covarianza. Un proceso es gaussiano si cualquier lista finita de sus valores es un vector normal multivariante. Las dos funciones, media y covarianza, determinan todo.

Un ejemplo breve: el movimiento browniano es gaussiano con media cero y covarianza igual al menor de los dos tiempos. Cuesta elegir una covarianza válida, porque la función debe ser «semidefinida positiva», una condición técnica que garantiza varianzas no negativas. Se apoya en Distribuciones finito-dimensionales y Browniano, y se relaciona con Series de tiempo, donde se estudian procesos gaussianos estacionarios.

### B26-C32 — Movimiento browniano geométrico

Responde a cómo modelar una cantidad positiva cuyo cambio relativo es aleatorio. El browniano geométrico se obtiene al exponenciar un browniano con deriva, de modo que nunca baja de cero y los cambios son multiplicativos. Se usa como modelo de variables positivas ficticias, como precios en ejercicios.

Un ejemplo breve: con valor inicial 100, deriva 0,05 y volatilidad 0,2 al cabo de un año, la media es 100 por e elevado a 0,05, unos 105,13, pero la mediana es unos 103,05, porque la distribución es asimétrica. Cuesta entender por qué la media y la mediana difieren. Se apoya en Browniano y Variación cuadrática, y anticipa las ecuaciones estocásticas. Es un modelo matemático, no una recomendación de inversión.

### B26-C33 — Variación cuadrática

La pregunta es qué mide la «agitación» de una trayectoria. La variación cuadrática suma los cuadrados de los incrementos a lo largo de una partición cada vez más fina. Para el browniano en un tramo de duración t, el resultado es t, aunque sea un proceso aleatorio. Mientras tanto, la variación total (suma de valores absolutos) crece sin límite.

Un ejemplo breve: en una simulación con 1000 pasos de varianza 1/1000, la suma de cuadrados dio 1,0066, muy cerca de 1, y la suma de valores absolutos dio unos 25,4. Cuesta aceptar que una cantidad aleatoria converja a una constante. Explica por qué el cálculo ordinario no sirve para el browniano. Se apoya en Browniano y alimenta Ecuaciones estocásticas.

### B26-C34 — Martingalas y submartingalas

Responde a cómo se describen juegos favorables o desfavorables y no solo justos. Una submartingala tiende a subir en promedio (su esperanza condicional futura es mayor o igual que el valor actual) y una supermartingala tiende a bajar. La martingala es el caso intermedio.

Un ejemplo breve: el cuadrado de una martingala suele ser una submartingala, porque elevar al cuadrado favorece valores extremos y la desigualdad de Jensen de B18 lo garantiza. Cuesta distinguir las tres definiciones y no confundir el sentido de las desigualdades. Se apoya en Martingalas y Filtraciones y conduce al Teorema de parada opcional.

### B26-C35 — Teorema de parada opcional e hipótesis

La pregunta es cuándo se puede decir que parar un juego justo en un tiempo de parada deja la esperanza intacta. El teorema de parada opcional afirma que, bajo ciertas hipótesis, la esperanza del proceso en el instante de parada coincide con la inicial. Las hipótesis importan: sin ellas, la conclusión puede fallar.

Un ejemplo breve: en la caminata simple desde 3, deteniéndose al llegar a 0 o a 10, la esperanza final es 3, y por tanto la probabilidad de llegar a 10 es 3/10, comprobada por simulación en 0,299. Cuesta recordar las condiciones, como que el tiempo de parada sea acotado o el proceso esté acotado hasta parar. Se apoya en Tiempo de parada y Martingalas y resuelve la ruina del jugador con elegancia.

### B26-C36 — Simulación de trayectorias

Responde a cómo se generan por computador historias posibles de un proceso para estudiarlo. Se usan números pseudoaleatorios y las reglas del proceso: transiciones para una cadena, exponenciales para Poisson, normales para un browniano discretizado. Cada simulación es una muestra, y promediar muchas da estimaciones.

Un ejemplo breve: simular 100.000 caminatas desde 3 con barreras en 0 y 10 y contar cuántas llegan a 10 da una frecuencia cercana a 0,3. Cuesta recordar que una simulación aproxima, tiene error de muestreo y depende de la semilla. Se apoya en todo el bloque, en especial en Caminata, Markov y Browniano, y conecta con los métodos de Monte Carlo de bloques posteriores.

### B26-C37 — Modelos ocultos de Markov

La pregunta es qué se puede decir de un sistema cuyo estado no se observa directamente. En un modelo oculto, una cadena de Markov invisible emite observaciones. Se plantea cómo calcular la probabilidad de lo observado, cuál fue la secuencia oculta más probable y cómo aprender los parámetros.

Un ejemplo breve: con dos estados ocultos, matrices de transición y de emisión dadas y partida 50/50, la probabilidad de observar la secuencia 0, 1, 0 es unos 0,0994. Cuesta distinguir lo oculto de lo observado y entender el cálculo recursivo «hacia adelante» que evita sumar todas las secuencias. Se apoya en Cadenas de Markov y Distribuciones finito-dimensionales.

### B26-C38 — Series de tiempo y autocovarianza

Responde a cómo se estudian datos ordenados en el tiempo como realizaciones de un proceso. La autocovarianza mide cómo se relacionan los valores separados por un retardo dado. Para procesos débilmente estacionarios depende solo del retardo, y se resume en la autocorrelación.

Un ejemplo breve: un proceso autorregresivo de orden 1 con coeficiente 0,6 tiene autocorrelación 0,6 a un paso, 0,36 a dos, y su varianza es 1/(1−0,36) = 1,5625 veces la del ruido. Cuesta pasar de la teoría, que usa esperanzas, a los datos, donde se usan estimaciones y hay error. Se apoya en Estacionariedad y Procesos gaussianos.

### B26-C39 — Ecuaciones estocásticas introductorias

La pregunta es cómo escribir la dinámica de un sistema donde, además de una tendencia, entra un ruido continuo. Una ecuación diferencial estocástica dice que el cambio en un instante es una tendencia por el tiempo más una volatilidad por un incremento browniano. Se presenta como una receta de simulación y como una forma compacta de describir modelos.

Un ejemplo breve: el browniano geométrico es la solución de una de estas ecuaciones muy sencillas. Cuesta aceptar que la regla de la cadena clásica deba corregirse, y esa corrección sale de la variación cuadrática. Es una introducción: no se desarrolla la integral estocástica completa. Cierra el bloque y se apoya en Browniano, Browniano geométrico y Variación cuadrática.

## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las 29 clases. Si las entiendes bien, cada clase nueva es una variación sobre ellas.

### Proceso, trayectoria y espacio de estados

Imagina una moneda que lanzas cada segundo. Antes de lanzar, nada está decidido, y todo lo que puede pasar forma un enorme conjunto de historias posibles. Ese conjunto, junto con la regla que reparte la probabilidad entre las historias, es el proceso. Una historia concreta ya ocurrida es una trayectoria. Los valores que puede tomar el proceso en un instante forman el espacio de estados.

La analogía útil es la de un álbum de fotos frente a una película. Una variable aleatoria es una foto borrosa de lo que puede pasar en un instante. Un proceso es la película completa, con todos los fotogramas relacionados entre sí. La analogía tiene un límite: en una película hay un solo guion, mientras que en un proceso hay muchos guiones posibles y solo uno se hace realidad.

### Tiempo discreto y tiempo continuo

En tiempo discreto, el reloj marca 0, 1, 2, 3… Cada paso es un evento: un lanzamiento, un día, una jugada. En tiempo continuo, el reloj es una línea sin saltos y puede ocurrir algo en cualquier instante real. Casi todas las ideas existen en ambos mundos con versiones paralelas. La caminata aleatoria es la cadena discreta; el browniano es su cara continua. La cadena de Markov tiene una versión en tiempo continuo en los procesos de nacimiento y muerte.

El gran cuidado está en no mezclar. Una propiedad que vale para pasos enteros puede fallar para tiempos reales, y al revés. Por eso el bloque insiste en declarar siempre en qué tiempo se trabaja y qué conjunto de estados se usa. La justificación del bloque lo dice sin rodeos: hay que separar las dinámicas discretas, las continuas y las filtraciones.

### Incrementos independientes y estacionarios

Un incremento es el cambio de un proceso entre dos instantes. Si los incrementos de tramos disjuntos son independientes, saber qué pasó en un tramo no ayuda a predecir lo que pasará en el siguiente. Si además la distribución del incremento solo depende de la longitud del tramo, no de dónde empieza, los incrementos son estacionarios. La caminata simple, el proceso de Poisson homogéneo y el browniano comparten ambas propiedades, y eso explica que se parezcan tanto.

Hay una consecuencia práctica: con incrementos independientes y estacionarios, la media y la varianza del proceso crecen en línea recta con el tiempo. En la caminata de pasos ±1, la media es cero y la varianza tras n pasos es n. En un proceso de Poisson de tasa λ, la media y la varianza valen λt, ambas. En el browniano estándar, la varianza es t. Una varianza que crece proporcional al tiempo es la huella de los incrementos independientes.

### La propiedad de Markov: olvidar sin perder nada

Decir que un proceso es de Markov equivale a decir que el estado actual lo resume todo. Para pronosticar el futuro, da igual si el pasado fue largo y agitado o corto y tranquilo. Es una propiedad de «memoria de un paso» y se expresa con una probabilidad condicional: la probabilidad de que mañana ocurra algo, dado todo lo de hoy y de antes, es la misma que dado solo lo de hoy.

Conviene desmontar un malentendido. Markov no dice que el pasado sea irrelevante. Dice que el pasado ya está contenido en el presente. Si el estado incluye lo necesario, el pasado ya se tiene en cuenta. Por eso muchos procesos con memoria se vuelven markovianos al ampliar el estado: en lugar de «hoy llueve», se usa «hoy llueve y ayer llovió».

### Matrices de transición: avanzar es multiplicar

En una cadena finita, las probabilidades de pasar de un estado a otro se ordenan en una tabla cuadrada. La fila i da el reparto de probabilidad del estado siguiente cuando el actual es i, y por eso cada fila suma 1. Para saber la probabilidad de estar en el estado j dentro de dos pasos, se suman todos los caminos de dos pasos: desde i pasar a algún estado k y de allí a j. Esa suma es justo el producto de matrices. Avanzar n pasos es multiplicar la matriz por sí misma n veces.

Esta idea convierte un problema de probabilidad en uno de álgebra. Su costo está en la notación: filas, columnas, orden de factores. La regla de oro es leer las filas como «desde» y las columnas como «hacia». Con esa lectura, el producto de dos matrices cuenta caminos que parten de la fila y llegan a la columna.

### Distribución estacionaria: el reparto que no se mueve

Imagina repartir 300 personas entre dos ciudades de modo que, tras un día de viajes al azar con probabilidades fijas, haya otra vez el mismo número en cada una. Ese reparto es la distribución estacionaria. Es un punto de equilibrio estadístico: individualmente la gente se mueve, pero el reparto global no cambia.

La pregunta interesante es si la cadena llega a ese equilibrio desde cualquier inicio. Eso exige que la cadena no esté dividida en bloques aislados, que no oscile con un ritmo exacto y que no se escape hacia infinito. El bloque estudia las condiciones, y conviene recordar que son condiciones, no un hecho universal. Una cadena puede tener varias distribuciones estacionarias o ninguna.

### Martingalas: juego justo y esperanza condicional

Una martingala es el modelo matemático de un juego en el que, sabiendo todo lo que ha pasado, tu ganancia esperada futura es cero. Dicho con precisión: la esperanza condicional del valor de mañana, dada la información de hoy, es el valor de hoy. Esa frase usa la esperanza condicional de B18, que es el mejor pronóstico posible con la información disponible.

La martingala no describe un proceso que no se mueva. Describe uno cuyo movimiento no tiene tendencia predecible. Un precio ficticio que oscile mucho y cuya mejor predicción sea siempre su valor actual es una martingala. La idea es potente porque permite calcular probabilidades de manera indirecta, como en la ruina del jugador: si el saldo es martingala, la esperanza final es igual a la inicial, y de ahí sale la probabilidad buscada.

### Filtración y tiempo de parada: qué se sabe y cuándo se actúa

La filtración formaliza la información acumulada. Con el tiempo, se aprende más y no se olvida nada, así que la familia de sucesos «conocidos» solo crece. Un proceso adaptado es uno que, en cada instante, se puede leer con lo que ya se sabe en ese instante. Un tiempo de parada es una regla para detenerse que decide con esa información y no con el futuro.

La ventaja de este lenguaje es que evita trampas. Sin él, es fácil «demostrar» que se puede ganar a un juego justo eligiendo con astucia el momento de retirarse. Con él, se exige que la decisión sea legítima y se pregunta bajo qué hipótesis el teorema de parada opcional garantiza que parar no cambia la esperanza. Esas hipótesis no son un adorno: sin ellas aparecen contraejemplos.

### De la caminata al browniano

Sea una caminata de n pasos ±1. Su desviación típica es la raíz de n. Si se encoge el paso y se acelera el reloj de manera coordinada, de modo que la varianza por unidad de tiempo se mantenga, la trayectoria escalada se parece cada vez más a una curva continua y quebrada: el movimiento browniano. Es la versión de proceso del teorema central del límite, que se verá en el bloque siguiente de teoremas límite.

Aquí aparece una rareza que merece atención. Las trayectorias brownianas son continuas, pero no se pueden derivar en ningún punto, y su longitud total en un tramo es infinita, aunque la suma de los cuadrados de sus incrementos converge a la duración del tramo. Esa constante es la variación cuadrática, y de ella se deriva que el cálculo para curvas aleatorias necesita una regla de la cadena corregida.

### Simular para entender

Simular una trayectoria es dejar que un programa lance los dados por ti según las reglas del proceso. Es una herramienta excelente para comprobar una fórmula y para explorar casos que no tienen fórmula. También es una trampa si se olvida que cada simulación es una muestra y que el resultado tiene error. La regla práctica es repetir muchas veces, mirar la dispersión de las estimaciones y comparar con un resultado exacto cuando se puede.

En el bloque simularemos caminatas, cadenas, llegadas de Poisson y trayectorias brownianas discretizadas. La discretización introduce un error propio, porque se sustituye un tiempo continuo por pasos pequeños. Una buena costumbre es repetir con un paso más fino y ver si el resultado se estabiliza.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Todos los datos son ficticios.

### Ejemplo 1: dos pasos de una cadena de Markov

Estados: Seco (S) y Lluvioso (L). Si hoy es S, mañana es S con probabilidad 0,8 y L con 0,2. Si hoy es L, mañana es S con 0,4 y L con 0,6. La matriz de transición tiene por filas (0,8; 0,2) y (0,4; 0,6).

Queremos la probabilidad de que, partiendo de seco, dentro de dos días esté seco. Hay dos caminos: S→S→S con probabilidad 0,8·0,8 = 0,64, y S→L→S con probabilidad 0,2·0,4 = 0,08. La suma es 0,72, es decir 18/25. Para la fila de L: L→S→S da 0,4·0,8 = 0,32 y L→L→S da 0,6·0,4 = 0,24, y la suma es 0,56 = 14/25. Verificación: multiplicar la matriz por sí misma con fracciones exactas devuelve las filas (18/25, 7/25) y (14/25, 11/25), y a tres pasos la primera entrada es 0,688.

```python
from fractions import Fraction as F
P = [[F(8,10), F(2,10)], [F(4,10), F(6,10)]]
mm = lambda A, B: [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
P2 = mm(P, P)
print(P2)
print(float(mm(P2, P)[0][0]))
```

### Ejemplo 2: la distribución estacionaria

Buscamos un reparto (a, b) con a + b = 1 que no cambie tras un paso. Para el estado S, la probabilidad después del paso es 0,8a + 0,4b, y debe ser igual a a. De ahí, 0,4b = 0,2a, es decir, a = 2b. Con a + b = 1 resulta b = 1/3 y a = 2/3.

Interpretación: a la larga, dos de cada tres días son secos. Comprobación numérica: elevar la matriz a la potencia 60 con fracciones exactas da en ambas filas aproximadamente (0,6667; 0,3333). Es la figura de las barras: 1, 0,8, 0,72, 0,688 y así hasta 2/3. Observa que el punto de partida se olvida: si hoy estuviera lluvioso, las filas de la potencia 60 serían las mismas. Un detalle de honestidad: un modelo tan simple no pretende ser meteorología real; es una cadena de ejemplo.

### Ejemplo 3: la caminata aleatoria

En una caminata simple de 4 pasos, ¿cuál es la probabilidad de estar en 0? Para terminar en 0 se necesitan 2 pasos hacia arriba y 2 hacia abajo. Hay 6 formas de elegir cuáles dos de los cuatro pasos suben, de un total de 16 secuencias equiprobables. La probabilidad es 6/16 = 0,375. Con 10 pasos son 252 formas entre 1024, es decir 0,2461.

Luego medimos la dispersión. Con 100 pasos, la varianza es 100 y la desviación es 10. La probabilidad de que la posición final esté entre −10 y 10 (es decir, con entre 45 y 55 pasos hacia arriba) se calcula sumando las probabilidades binomiales y vale 0,7287. Es algo mayor que el 68 % típico de «una desviación» porque la caminata toma valores discretos y se incluye el extremo. Verificación con `math.comb`.

### Ejemplo 4: ruina del jugador y parada opcional

Un jugador ficticio parte de 3 unidades y apuesta una cada vez con una moneda justa, hasta llegar a 0 o a 10. Su saldo es una martingala, y el momento en que toca 0 o 10 es un tiempo de parada acotado en la práctica (el saldo está siempre entre 0 y 10). Por el teorema de parada opcional, la esperanza final es 3. Si p es la probabilidad de llegar a 10, entonces 10·p + 0·(1 − p) = 3, y p = 0,3.

La simulación con 100.000 trayectorias dio 0,29896, coherente con 0,3 dentro del error de muestreo. Con una moneda sesgada, con probabilidad 0,45 de ganar cada vuelta, la fórmula clásica de la ruina da una probabilidad de llegar a 10 de 0,128 y de arruinarse de 0,872. La lección es doble: con un juego justo el resultado es 3/10; con una pequeña desventaja, la probabilidad de éxito se desploma. No es un consejo de apuesta, sino una ilustración de cómo se acumulan pequeñas ventajas o desventajas.

```python
import random
random.seed(1)
M, ok = 100000, 0
for _ in range(M):
    x = 3
    while 0 < x < 10:
        x += 1 if random.random() < 0.5 else -1
    ok += (x == 10)
print(ok / M)
```

### Ejemplo 5: llegadas de Poisson

Llegan en promedio 3 clientes por hora, con llegadas de Poisson. En media hora, el número medio de llegadas es λt = 3·0,5 = 1,5. La probabilidad de que no llegue nadie es e elevado a −1,5, que vale 0,2231. La de que llegue exactamente uno es 1,5 por e elevado a −1,5, que vale 0,3347. Por complemento, la de que lleguen dos o más es 1 − 0,2231 − 0,3347 = 0,4422.

Veamos ahora las esperas. El tiempo hasta la siguiente llegada es exponencial con tasa 3 por hora. La probabilidad de esperar más de 20 minutos, es decir, de 1/3 de hora, es e elevado a −3·(1/3) = e elevado a −1 = 0,3679. Las dos preguntas tratan del mismo fenómeno desde dos relojes: uno cuenta y otro mide. Si el modelo fuera no homogéneo, con tasa 2 en la primera hora y 6 en la segunda, la media en las dos horas sería 2 + 6 = 8.

### Ejemplo 6: cadena absorbente

Un caminante ficticio parte de 1, 2 o 3 en una línea con puntos de absorción 0 y 4, y en cada paso sube o baja una unidad con probabilidad 1/2. La matriz Q recoge las transiciones entre estados no absorbentes: de 1 a 2, de 2 a 1 y a 3, y de 3 a 2, todas con 1/2. La matriz fundamental N es la inversa de I − Q, y con fracciones exactas resulta que tiene filas (3/2, 1, 1/2), (1, 2, 1) y (1/2, 1, 3/2).

La suma de cada fila es el número medio de pasos antes de quedar absorbido: 3, 4 y 3. Multiplicando N por la matriz R de saltos a los estados absorbentes se obtienen las probabilidades de terminar en 0 o en 4. Desde 1: 3/4 en 0 y 1/4 en 4. Desde 2: 1/2 y 1/2. Desde 3: 1/4 y 3/4. Coinciden con la ruina del jugador del ejemplo anterior: la probabilidad de llegar a 4 desde i es i/4.

### Ejemplo 7: un browniano geométrico y la agitación

Con valor inicial 100, deriva 0,05 y volatilidad 0,2 por año, el valor esperado al cabo de un año es 100 por e elevado a 0,05, igual a 105,13. La mediana, en cambio, es 100 por e elevado a (0,05 − 0,02), igual a 103,05, porque se resta la mitad de la varianza del exponente. Es un ejemplo de por qué la media y la mediana difieren en distribuciones asimétricas.

Para la agitación, se simuló un browniano en [0,1] con 1000 incrementos normales de varianza 1/1000. La suma de los cuadrados fue 1,0066, muy cerca de 1, y la suma de los valores absolutos fue 25,43, que crece como la raíz del número de pasos y no se estabiliza. Con la semilla indicada, otra repetición daría números cercanos pero no iguales. Es un ejercicio matemático y no una recomendación sobre ningún activo.

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten. Reconocerlos con antelación es la mejor vacuna.

El primero es confundir proceso y trayectoria. Una gráfica de una caminata es una sola historia entre muchas. Sacar conclusiones sobre el proceso desde una trayectoria es como juzgar un dado por una sola tirada. Hay que mirar muchas, o razonar con distribuciones.

El segundo es creer que «estacionario» significa «constante». Un proceso estacionario puede agitarse mucho; lo que no cambia es su distribución. Y para colmo la palabra aparece en otro sentido en «distribución estacionaria» de una cadena, que es un reparto de equilibrio. Los dos usos están relacionados pero no son lo mismo.

El tercero es confundir independencia de incrementos con independencia de valores. En una caminata, el valor en el paso 10 depende del valor en el paso 9, porque comparten casi todos los pasos. Lo independiente son los pasos nuevos, no las posiciones acumuladas.

El cuarto es olvidar que la propiedad de Markov depende de la definición del estado. Si el estado omite información que importa, el proceso deja de ser markoviano. La salida habitual es ampliar el estado, no abandonar el modelo.

El quinto es leer mal la matriz de transición: confundir filas con columnas. La fila es el estado de partida. Una forma de comprobarlo es verificar que cada fila suma 1. Si lo que suma 1 son las columnas, estás leyendo la matriz traspuesta.

El sexto es dar por hecho que toda cadena converge a su distribución estacionaria. Una cadena que alterna entre dos estados con certeza tiene estacionaria (1/2, 1/2) pero nunca se asienta si parte de uno de ellos. Y una cadena dividida en dos bloques aislados tiene varias estacionarias. Las condiciones importan.

El séptimo es confundir «recurrente» con «vuelve pronto». Un estado recurrente se visita infinitas veces con probabilidad 1, pero el tiempo medio hasta volver puede ser enorme, incluso infinito en la caminata simétrica de una dimensión. En esa caminata se vuelve al origen con certeza, pero la espera media no es finita.

El octavo es creer que una estrategia ingeniosa vence a un juego justo. Si el saldo es una martingala y la regla de parada no mira el futuro, bajo las hipótesis del teorema, la esperanza no cambia. Los contraejemplos famosos, como doblar la apuesta, necesitan capital infinito o tiempo ilimitado, es decir, violan las hipótesis.

El noveno es olvidar las hipótesis del teorema de parada opcional. Aplicarlo sin comprobarlas puede dar resultados absurdos. Siempre hay que preguntar si el tiempo de parada es acotado, si el proceso se mantiene acotado hasta parar o si se cumple otra condición suficiente.

El décimo es mezclar un proceso de conteo con sus esperas. Si la tasa es 3 por hora, el tiempo medio entre llegadas es 1/3 de hora, no 3. Un truco es revisar las unidades: tasa en «eventos por hora», espera en «horas por evento».

El undécimo es tratar al browniano como una curva ordinaria. No tiene derivada en ningún punto, y por eso las reglas del cálculo cotidiano, como la regla de la cadena, deben corregirse. Quien deriva «a lo bruto» obtiene fórmulas que no corresponden al proceso.

El duodécimo es creer que una simulación demuestra algo. Una simulación estima y tiene error de muestreo. Con una semilla distinta, el resultado cambia. Sirve para comprobar y explorar, no para probar.

Y un último malentendido general: pensar que estos modelos predicen el futuro. Describen estructuras de azar, y quien los usa mal los toma por una bola de cristal. Ningún proceso de este bloque predice un sorteo genuinamente aleatorio, y ni la inteligencia artificial ni la computación cuántica cambian eso.

## Glosario bilingüe

- **Proceso estocástico / stochastic process**: familia de variables aleatorias indexadas por el tiempo u otro índice.
- **Trayectoria / sample path**: una realización completa del proceso.
- **Espacio de estados / state space**: conjunto de valores que puede tomar el proceso.
- **Estacionariedad / stationarity**: invariancia de las leyes del proceso ante desplazamientos en el tiempo.
- **Incremento / increment**: diferencia entre los valores del proceso en dos instantes.
- **Caminata aleatoria / random walk**: suma de pasos aleatorios independientes.
- **Propiedad de Markov / Markov property**: el futuro depende del pasado solo a través del presente.
- **Matriz de transición / transition matrix**: tabla de probabilidades de pasar de un estado a otro en un paso.
- **Estado recurrente / recurrent state**: estado al que se regresa con probabilidad 1.
- **Estado transitorio / transient state**: estado que puede abandonarse para siempre con probabilidad positiva.
- **Clase comunicante / communicating class**: conjunto de estados que se alcanzan mutuamente.
- **Cadena irreducible / irreducible chain**: cadena con una sola clase comunicante.
- **Distribución estacionaria / stationary distribution**: reparto de probabilidad que no cambia tras un paso.
- **Estado absorbente / absorbing state**: estado del que no se sale.
- **Proceso de Poisson / Poisson process**: proceso de conteo de eventos independientes con tasa dada.
- **Tiempo entre llegadas / interarrival time**: espera entre dos eventos consecutivos.
- **Proceso de renovación / renewal process**: proceso de conteo con esperas independientes e idénticas.
- **Nacimiento y muerte / birth-death process**: proceso cuyo estado sube o baja una unidad.
- **Proceso gaussiano / Gaussian process**: proceso cuyos valores conjuntos son normales multivariantes.
- **Movimiento browniano / Brownian motion**: proceso continuo con incrementos independientes y normales.
- **Browniano geométrico / geometric Brownian motion**: exponencial de un browniano con deriva.
- **Variación cuadrática / quadratic variation**: límite de la suma de cuadrados de los incrementos.
- **Martingala / martingale**: proceso cuya mejor predicción futura es su valor actual.
- **Submartingala / submartingale**: proceso que tiende a subir en promedio.
- **Filtración / filtration**: familia creciente de información disponible en el tiempo.
- **Tiempo de parada / stopping time**: regla de detención que no mira el futuro.
- **Modelo oculto de Markov / hidden Markov model**: cadena no observada que emite observaciones.
- **Autocovarianza / autocovariance**: covarianza entre valores separados por un retardo.
- **Ecuación diferencial estocástica / stochastic differential equation**: ecuación que combina tendencia y ruido browniano.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás describir un proceso estocástico con precisión: su índice, su espacio de estados y la diferencia entre el proceso y una trayectoria. Podrás decidir si un proceso tiene incrementos independientes o estacionarios, y explicar qué consecuencias tiene para su media y su varianza. Podrás reconocer cuándo un proceso es estacionario, y distinguir con claridad la estacionariedad del proceso de la distribución estacionaria de una cadena.

Podrás construir la matriz de transición de una cadena de Markov a partir de una descripción, calcular probabilidades en varios pasos multiplicando matrices y hallar la distribución estacionaria resolviendo un sistema pequeño. Podrás clasificar estados en recurrentes y transitorios, agruparlos en clases comunicantes y, en una cadena absorbente, calcular tiempos medios y probabilidades de absorción con la matriz fundamental.

Podrás manejar el proceso de Poisson, sus esperas exponenciales y su versión no homogénea, y plantear procesos de renovación y de nacimiento y muerte. Podrás explicar qué es un browniano, por qué es el límite de una caminata y por qué su variación cuadrática es la duración del tramo. Podrás plantear un browniano geométrico y una ecuación estocástica sencilla como receta de simulación.

Podrás definir una filtración, una martingala y un tiempo de parada, enunciar el teorema de parada opcional con sus hipótesis y usarlo en la ruina del jugador. Podrás simular trayectorias con un programa corto, interpretar con prudencia sus resultados y tratar un modelo oculto de Markov y una serie de tiempo con su autocovarianza. Y, sobre todo, tendrás el hábito de preguntar en cada modelo qué se supone, qué información se tiene y cuánto error cabe.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con la idea de proceso indexado, que nos da el lenguaje. De ahí nacen dos propiedades que organizan el resto: la estacionariedad, que habla de reglas que no cambian, y los incrementos, que hablan de cambios que no se estorban.

Con incrementos independientes se construye la caminata aleatoria, y la caminata contiene dos semillas. Una es la propiedad de Markov: dado dónde estás, el pasado sobra. La otra es el límite continuo, que dará el browniano. Esa bifurcación define la forma del bloque. Por un lado se desarrolla la teoría de cadenas de Markov, con su matriz, sus estados recurrentes y transitorios, sus clases comunicantes, su distribución estacionaria y sus cadenas absorbentes. Por el otro, el mundo continuo, con Poisson, renovación, nacimiento y muerte, procesos gaussianos y browniano.

Las llegadas de Poisson llevan a los tiempos de llegada y de ahí a la renovación, que generaliza las esperas. También llevan a la variante no homogénea, donde la tasa cambia, y a los procesos de nacimiento y muerte, que son cadenas de Markov en tiempo continuo. El browniano lleva a su versión geométrica, a la variación cuadrática y a las ecuaciones estocásticas, donde todo lo anterior converge.

Atravesando todo, la filtración y las martingalas aportan el lenguaje de la información y del juego justo. Los tiempos de parada y el teorema de parada opcional permiten resolver problemas de ruina y de absorción con una sola idea. La simulación comprueba lo que la teoría afirma. Los modelos ocultos y las series de tiempo aplican las ideas a datos que se observan solo en parte o con ruido.

Si miras el mapa del principio, verás que casi cada clase de la segunda fase tiene una raíz en la primera. Eso es deliberado: se trata de que cada idea vuelva dos veces, la primera para entenderla y la segunda para usarla donde la dependencia en el tiempo importa de verdad.

## Debates abiertos y límites

Los procesos estocásticos son una teoría sólida, pero su uso para describir el mundo está lleno de decisiones que no son neutras. Conviene saberlo para no convertir un modelo en un dogma.

Un primer asunto es la hipótesis de Markov. Casi nunca es exactamente cierta en sistemas reales. Se acepta cuando el estado captura lo esencial, y se discute cuando hay memoria larga. Decidir el estado es una elección de modelado, no un hecho de la naturaleza. Un segundo asunto es la estacionariedad: muchos datos reales cambian de régimen, y asumir que las reglas no cambian puede ser una simplificación peligrosa.

Un tercer asunto es la elección entre tiempo discreto y continuo. Un modelo continuo es elegante y a veces más fácil de analizar, pero los datos siempre llegan en instantes discretos. Pasar de uno a otro exige discretizar con cuidado, y la discretización añade errores. Un cuarto asunto es la normalidad: el browniano supone incrementos normales, y los fenómenos con valores extremos frecuentes se ajustan mal a ese supuesto.

Hay también discusiones didácticas legítimas. ¿Conviene introducir primero las cadenas de Markov, que son más concretas, o las martingalas, que son más generales? ¿Cuánto rigor de teoría de la medida hace falta en un primer curso? Este programa defiende empezar por ejemplos y simulaciones, y dar el rigor cuando la intuición ya está asentada. Es una postura de enseñanza, no una verdad indiscutible.

Cabe un límite que no depende de opiniones. Un modelo estocástico describe una estructura de azar, no predice sucesos individuales. Ninguna técnica del bloque permite anticipar el resultado de un sorteo genuinamente aleatorio, y ni la inteligencia artificial ni la computación cuántica lo cambian. Además, los parámetros de un modelo, como una tasa o una probabilidad de transición, deben estimarse de datos y tienen incertidumbre.

Por último, una advertencia general. Los ejemplos de saldos, apuestas o precios son ejercicios ficticios. No son consejos de apuesta, ni asesoría financiera, tributaria o jurídica de ninguna clase, y cualquier norma, tasa o regulación concreta depende de la jurisdicción, de la fecha y del texto vigente, de modo que debe consultarse en su fuente primaria cuando importe.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes clases aunque el título te suene. Las clases de la segunda fase dan por sabidas las de la primera. Una buena rutina por clase tiene cinco pasos.

Primero, lee la pregunta de la clase y anota qué sabes y qué no. Segundo, lee la explicación sin prisa y sin calculadora, resumiendo cada párrafo en una frase. Tercero, resuelve a mano los ejemplos antes de mirar la solución. Cuarto, comprueba con un código corto y fíjate en las diferencias. Quinto, haz la autoevaluación y vuelve a la explicación solo para lo que fallaste.

Reparte el esfuerzo con sentido. Las diez primeras clases merecen tiempo de comprensión, porque fijan el vocabulario. Las diecinueve restantes piden más práctica: dibuja diagramas de estados, multiplica matrices pequeñas con fracciones y simula. Si una clase se te resiste, no insistas más de una sesión larga: avanza y vuelve, porque muchas ideas se aclaran con el uso.

Dibuja siempre. Un proceso se entiende mejor con una trayectoria dibujada que con una fórmula. Para una cadena, dibuja el grafo de estados con flechas y probabilidades y comprueba que lo que sale de cada nodo suma 1. Para una caminata, dibuja varias trayectorias a mano o con un programa. Para un browniano, grafica una trayectoria y haz zoom: verás que no se suaviza.

Practica la técnica de explicar en voz alta cada concepto como si se lo contaras a alguien que no sabe nada. Si no puedes, falta entender algo. Mantén un cuaderno de errores donde anotes cada fallo, su causa y la forma de detectarlo. Y recuerda los tres hábitos del programa: estimar antes, escribir los pasos y comprobar después, ya sea con fracciones exactas o con una simulación. Es preferible practicar un poco cada día que mucho el fin de semana.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las 29 clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los siete ejemplos guiados de este documento y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Dada una matriz de transición de dos estados, calcula la probabilidad en dos pasos y la distribución estacionaria. Calcula la probabilidad de que un proceso de Poisson de tasa dada no tenga llegadas en un intervalo y la de que la espera supere un valor. Plantea la ruina del jugador con parada opcional y explica por qué hace falta que el tiempo de parada no mire el futuro. Y explica con tus palabras por qué la variación cuadrática de un browniano en un tramo es la duración del tramo. Si lo logras con calma y con comprobación, estás listo para pasar a los teoremas límite y la inferencia.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: ninguna de las 29 clases de B26 está desarrollada aún, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Feller, W., *An Introduction to Probability Theory and Its Applications*, vol. I: obra clásica con caminatas aleatorias, la ruina del jugador y cadenas de Markov. Consulta en línea no verificada de la edición concreta.
- Ross, S. M., *Introduction to Probability Models*: texto introductorio que cubre cadenas de Markov, procesos de Poisson, renovación y nacimiento y muerte. Consulta en línea no verificada de la edición vigente.
- Grimmett, G. y Stirzaker, D., *Probability and Random Processes*: manual de probabilidad con cadenas, martingalas y movimiento browniano. Consulta en línea no verificada de la edición vigente.
- Williams, D., *Probability with Martingales*: introducción a las martingalas y al teorema de parada opcional. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos `fractions`, `random` y `math`: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B25 Regresión y causalidad](../B25/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B27 Teoremas límite →](../B27/README.md)**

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
