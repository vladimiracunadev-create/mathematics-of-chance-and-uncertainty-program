<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 38 — Matemáticos de casinos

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

**[← B37 Matemáticos de loterías](../B37/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B39 Investigadores de deportes e hípica →](../B39/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 38 — Matemáticos de casinos](../../assets/diagramas/bloques/B38.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque cuenta una historia de ideas, no una historia de apuestas. Los casinos han sido, durante casi un siglo, un laboratorio involuntario para las matemáticas. Allí había reglas fijas, resultados que se repetían miles de veces y dinero en juego para exigir cuentas exactas. Por eso atrajeron a personas que querían probar sus herramientas: matemáticos, ingenieros, físicos, economistas y programadores.

Lo que aquí se estudia son esas ideas y las preguntas que las acompañan. ¿Cómo se calcula la ventaja de un juego? ¿Qué significa que un método «funcione»? ¿Qué diferencia hay entre una intuición brillante y una demostración? ¿Cómo se separa lo que un autor probó de lo que otros contaron después? ¿Y por qué hay investigaciones serias que terminaron concluyendo que no había nada que explotar?

El bloque se organiza en torno a cuatro familias de preguntas. La primera trata de personas y teorías: Thorp, Shannon, Von Neumann, Morgenstern, Kelly, Shackleford y Jacobson. La segunda trata de cartas y póker: la teoría del blackjack, la historia de su matemática, las simulaciones de Julian Braun y el análisis del póker. La tercera trata de máquinas y ruleta: los computadores históricos, su uso por Thorp, la física de la ruleta según Shannon y los límites de los dispositivos. La cuarta trata de industria, ley y método: cómo reaccionaron los operadores, cómo se diseñan pagos y volatilidad, qué hacen los laboratorios de ensayo, qué restricciones jurídicas existen, qué investigaciones no demostraron ventajas, cómo se revisan las fuentes y cómo la teoría de juegos saltó a la ciencia y a la economía.

Un aviso importante desde el principio. Este programa no es una plataforma de apuestas ni enseña a ganar dinero en un casino. No hay aquí recomendaciones de apuesta, ni instrucciones para eludir controles, ni consejos financieros. Cuando se habla de un método histórico, se explica la idea matemática y sus límites, no cómo aplicarlo. Y cuando se habla de personas, normas o cifras concretas, se actúa con prudencia: lo que no es universalmente conocido y seguro se marca como algo que hay que comprobar en una fuente primaria y con vigencia.

Otro aviso, sobre el estado del trabajo. El temario de las veintidós clases de este bloque está revisado, pero ninguna de ellas está desarrollada todavía. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Las demás son fichas por desarrollar: están descritas en esta guía, y su redacción completa, con fuentes verificadas y revisión humana independiente, está pendiente. Esta guía no sustituye a las clases; explica con calma qué se estudiará en ellas y cómo se conectan.

Un último matiz sobre el nombre del bloque. «Matemáticos de casinos» no significa que todas las personas citadas trabajaran para un casino, ni que todas jugaran. Algunas diseñaron teoría que luego se usó en otros terrenos. Otras construyeron herramientas de cálculo. Otras publicaron análisis y los pusieron a disposición de cualquiera. El hilo común es que partieron de un juego con reglas claras y llegaron a ideas que valen mucho más allá del juego.

## Por qué está en ese lugar de la ruta

B38 tiene tres prerrequisitos: [B16](../B16/README.md), [B36](../B36/README.md) y [B64](../B64/README.md). Son los bloques de Probabilidad clásica, Orígenes históricos y Teoría de juegos. Cada uno aporta una pieza distinta y las tres hacen falta.

De Probabilidad clásica llega el cálculo de casos favorables entre casos posibles, la esperanza matemática y la idea de que un juego tiene una ventaja que se puede medir. Sin eso, no se entiende por qué una ruleta con un cero adicional cambia el resultado a largo plazo, ni qué quiere decir «ventaja de la casa». De Orígenes históricos llega el hábito de leer el pasado con método: separar qué se hizo, qué se escribió y qué se contó después. De Teoría de juegos llegan el lenguaje de las estrategias, las matrices de pagos y el equilibrio, que dan sentido a las clases sobre Von Neumann, Morgenstern y la transferencia a la economía.

Esto explica por qué el bloque aparece tarde en la ruta. Contar la historia de los matemáticos de casinos sin esas bases lleva a una de dos caricaturas. La primera es la leyenda heroica, donde un genio «vence al casino» sin que se sepa muy bien cómo. La segunda es el desprecio, donde todo se reduce a «la casa siempre gana» sin explicar por qué ni cuándo. Ninguna de las dos enseña nada. Con las bases de probabilidad, historia y juegos, el estudio puede ser preciso y a la vez honesto.

Hay también una razón de método. Este bloque es un ejercicio de lectura crítica. Las historias sobre casinos están llenas de anécdotas atractivas, cifras que cambian de una fuente a otra y relatos repetidos sin comprobar. Aprender aquí a pedir la fuente, a distinguir una publicación original de una crónica posterior y a desconfiar de las cifras redondas es un hábito que sirve en cualquier otro campo.

Por último, el bloque tiene una función de puente. Muestra cómo una idea nace en un terreno concreto, se formaliza, se generaliza y termina en otro lugar. La teoría de juegos nació pensando en juegos de salón y acabó explicando mercados. El criterio de Kelly nació en teoría de la información y acabó en finanzas. Entender ese viaje prepara para los bloques posteriores, donde las mismas herramientas aparecerán sin disfraz de casino.

## Antes de empezar

Necesitas tener a mano cuatro ideas de los bloques previos. La primera es la probabilidad como fracción: casos favorables entre casos posibles. La segunda es la esperanza matemática, que es el promedio de lo que se obtiene si el juego se repite muchas veces. La tercera es la varianza y su raíz, la desviación típica, que miden cuánto se dispersan los resultados alrededor del promedio. La cuarta es la matriz de pagos de un juego de dos jugadores, que es una tabla donde cada fila es una estrategia de uno y cada columna una del otro.

Tres hábitos te ayudarán desde la primera clase. El primero es separar siempre tres capas: el hecho, la fuente y la interpretación. Un hecho es algo que ocurrió. Una fuente es el documento que lo dice. Una interpretación es lo que alguien concluye a partir de él. El segundo hábito es calcular antes de creer: si una historia da una cifra, intenta reproducirla con las reglas del juego. El tercero es anotar la fecha y la jurisdicción de cualquier norma que leas, porque una regla puede cambiar con el tiempo y valer solo en un lugar.

En este bloque se usa Python como cuaderno de comprobación. Los fragmentos son cortos y usan fracciones exactas, logaritmos y generadores de números pseudoaleatorios con semilla fija, para que el resultado se pueda repetir. No hace falta ser programador. Basta con leer la salida y compararla con la cuenta a mano.

Una nota sobre la notación. Usaremos la coma como separador decimal en el texto y el punto dentro del código. El símbolo E[X] significa esperanza de una variable X. El símbolo ln es el logaritmo natural, el que usa la base e, que vale aproximadamente 2,71828. El símbolo log₂ es el logaritmo en base dos, que cuenta bits. Cada símbolo se explica de nuevo la primera vez que aparece en una sección.

Una advertencia sobre las fuentes. Muchos nombres y títulos que aparecen en esta guía son obras conocidas, pero en este programa no se afirma ninguna fecha, cifra o cita literal que no sea ampliamente conocida y segura. Allí donde un dato concreto importe, se te pedirá comprobarlo en la fuente primaria. Es parte del aprendizaje y no un descuido.

Y una nota de ánimo. Aquí no se premia memorizar anécdotas. Se premia entender por qué una idea funciona, hasta dónde llega y qué la hace frágil. Si al terminar una clase puedes explicar a otra persona, con tus palabras, qué problema resolvía un método y qué problema no resolvía, has aprendido lo importante.

## Mapa del bloque

El bloque tiene veintidós clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases: siete dedicadas a personas y a sus ideas (Thorp, Shannon, Von Neumann, Morgenstern, Kelly, Shackleford y Jacobson) y tres sobre el blackjack, los computadores históricos y la reacción de los operadores. La segunda fase, llamada profundización y transferencia, reúne doce clases que amplían la historia, ponen límites a los métodos y llevan las ideas a otros campos.

El diagrama siguiente muestra cómo se apoyan las ideas. La flecha se lee como «ayuda a entender a».

```mermaid
flowchart TD
  PB[Probabilidad y esperanza] --> TB[Teoría del blackjack]
  PB --> KE[Kelly y crecimiento]
  JG[Teoría de juegos] --> VN[Von Neumann y Morgenstern]
  VN --> PK[Análisis del póker]
  VN --> TR[Transferencia a economía y ciencia]
  TB --> TH[Thorp]
  TB --> BR[Braun y simulaciones]
  TH --> CH[Computadores históricos]
  SH[Shannon] --> RU[Física de la ruleta]
  SH --> KE
  CH --> LD[Límites de dispositivos]
  RU --> LD
  LD --> LJ[Restricciones jurídicas]
  PB --> PV[Pagos y volatilidad]
  PV --> LB[Laboratorios de ensayo]
  TH --> RO[Reacción de operadores]
  RO --> LJ
  LB --> NV[Investigaciones sin ventaja]
  NV --> FB[Revisión de fuentes]
  KE --> TR
```

La primera figura agrupa las veintidós clases en las cuatro familias de preguntas que acabamos de describir. Cada columna tiene un color. Sirve para ver de un vistazo que el bloque no es una sola historia, sino cuatro maneras de mirar el mismo fenómeno: las personas y sus teorías, el juego de cartas, las máquinas y la ruleta, y el mundo de la industria, la ley y el método.

![Mapa de las veintidós clases agrupadas en cuatro familias de preguntas](../../assets/diagrams/B38/01-mapa-de-familias.svg)

Fíjate en que la familia de industria, ley y método es la más numerosa. No es casual. Una vez entendida la matemática, lo que más cuesta es saber qué se puede afirmar con seguridad, qué cambia según la jurisdicción y cómo se comprueba una afirmación. Esas clases son las que más entrenan el criterio. También conviene notar que la numeración de las clases del núcleo avanza de dos en dos y la de la profundización de uno en uno. Es un detalle heredado del programa; lo que manda es la secuencia de estudio de la tabla.

La segunda figura es una curva matemática. Muestra el crecimiento logarítmico esperado en un juego ficticio, según qué fracción del capital se arriesgue en cada ronda. Es la imagen central de la clase sobre Kelly, y sirve de ejemplo de cómo una idea abstracta puede resumirse en un dibujo.

![Curva del crecimiento logarítmico esperado según la fracción arriesgada, con un máximo y una zona negativa](../../assets/diagrams/B38/02-crecimiento-kelly.svg)

Léela así. El eje horizontal indica qué fracción del capital se arriesga en cada ronda, de cero a cuarenta y cinco por ciento. El eje vertical indica cuánto crece el capital por ronda en un sentido promedio especial, el logarítmico. La curva sube, alcanza un máximo y baja. Pasado cierto punto, arriesgar más empeora el crecimiento y acaba por hacerlo negativo. En el dibujo el juego es ficticio y favorable por construcción, justamente para estudiar la forma de la curva. No es una invitación a apostar: es una ilustración de por qué «más» no siempre es «mejor» en matemáticas.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B38-C01 — Thorp](B38-C01.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C03 — Shannon](B38-C03.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C05 — Von Neumann](B38-C05.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C07 — Morgenstern](B38-C07.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C09 — Kelly](B38-C09.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C11 — Shackleford](B38-C11.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C13 — Jacobson](B38-C13.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C15 — Teoría del blackjack](B38-C15.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C17 — Computadores históricos](B38-C17.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C19 — Reacción de operadores](B38-C19.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C21 — Historia de la matemática del blackjack](B38-C21.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C22 — Thorp y el uso histórico de computadores](B38-C22.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C23 — Shannon y la física de la ruleta](B38-C23.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C24 — Limitaciones de dispositivos históricos](B38-C24.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C25 — Julian Braun y simulaciones de cartas](B38-C25.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C26 — Historia del análisis matemático de póker](B38-C26.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C27 — Diseñadores de pagos y volatilidad](B38-C27.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C28 — Laboratorios de ensayo de casinos](B38-C28.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C29 — Restricciones jurídicas de dispositivos](B38-C29.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C30 — Investigaciones que no demostraron ventajas](B38-C30.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C31 — Revisión de fuentes biográficas y publicaciones](B38-C31.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
| [B38-C32 — Transferencia de teoría de juegos a ciencia y economía](B38-C32.md) | 📝 ficha (por desarrollar) | B16, B36, B64 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Todas siguen el mismo guion: la pregunta que responde, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Recuerda que ninguna de estas veintidós clases está desarrollada todavía: son fichas con temario revisado, y su desarrollo con fuentes verificadas está pendiente. Donde aparecen nombres, títulos u obras, se citan solo los que son ampliamente conocidos, y cualquier detalle concreto debe comprobarse en la fuente primaria.

### B38-C01 — Thorp

La pregunta de esta clase es qué aportó Edward O. Thorp a la relación entre las matemáticas y los juegos de cartas, y por qué su nombre aparece una y otra vez en este tema. Thorp es conocido por haber publicado un libro sobre el blackjack, titulado *Beat the Dealer*, y por haber llevado al análisis del juego herramientas de probabilidad y de cálculo por computador. La idea central de la clase es distinguir lo que se sabe con seguridad de lo que se cuenta con adornos. Lo seguro es que una persona con formación matemática analizó un juego, publicó sus resultados y abrió un debate. Lo que requiere cuidado son las anécdotas sobre ganancias y sobre reacciones.

Un ejemplo breve de cómo se lee una afirmación sobre este tema. Alguien dice que «un método venció al casino». La pregunta de método es: ¿qué mide exactamente «vencer»? ¿Una sesión, mil sesiones, una esperanza positiva por mano? Son afirmaciones muy distintas. Una esperanza positiva por mano es una propiedad matemática del juego con ciertas reglas; una ganancia en una noche es un resultado aleatorio que puede darse incluso con esperanza negativa.

Lo que suele costar es resistir la biografía épica y quedarse con lo comprobable. Esta clase conecta con la teoría del blackjack, porque el libro se entiende mejor con ella; con computadores históricos y con Thorp y el uso histórico de computadores, que amplían el marco técnico; y con la revisión de fuentes biográficas, que enseña a leer relatos sobre personas reales.

### B38-C03 — Shannon

Aquí la pregunta es qué tiene que ver Claude Shannon, el creador de la teoría de la información, con los juegos de azar. Shannon es conocido por haber formalizado la noción de información medida en bits y por su trabajo sobre comunicaciones. La idea central de la clase es que la información sirve para entender el azar: cuanto más impredecible es un resultado, más información aporta saber cuál ha ocurrido. Una moneda justa aporta un bit; un resultado entre treinta y siete casillas equiprobables aporta algo más de cinco bits.

Un ejemplo breve: el logaritmo en base dos de 37 vale aproximadamente 5,209. Eso significa que, para describir qué casilla de una ruleta europea salió, hacen falta en promedio un poco más de cinco preguntas de sí o no bien elegidas. La clase usa esa idea para introducir la entropía como medida de incertidumbre.

Lo que suele costar es entender que la información no es lo mismo que el significado. Un resultado muy sorprendente no es necesariamente importante, solo poco probable. La clase conecta con Kelly, cuyo criterio nace de la teoría de la información; con Shannon y la física de la ruleta, que mira otra cara de su interés por el azar; y con computadores históricos, porque su manera de pensar los dispositivos influyó en la ingeniería.

### B38-C05 — Von Neumann

La pregunta es cómo se formaliza una situación en la que dos personas deciden y los intereses chocan. John von Neumann es conocido por su teorema minimax, una pieza fundacional de la teoría de juegos, y por sus aportes a la computación y a la física. La idea central es el juego de suma cero: lo que gana uno lo pierde el otro. En ese caso existe una estrategia, posiblemente aleatoria, que garantiza a cada jugador un valor mínimo, y los dos valores coinciden.

Un ejemplo breve. Considera una matriz de pagos en la que el jugador de las filas obtiene 3 o −1 con su primera fila, y −2 o 1 con la segunda. Si elige la primera fila con probabilidad 3/7, el valor esperado es el mismo, un séptimo, sea cual sea la columna del rival. Ese número se llama valor del juego. Se verifica con código en la sección de ejemplos.

Lo que suele costar es aceptar que aleatorizar puede ser racional: no por capricho, sino para no ser predecible. La clase conecta con Morgenstern, con quien escribió el libro fundacional; con el análisis del póker, donde el farol aparece como una estrategia mixta; y con la transferencia a economía y ciencia.

### B38-C07 — Morgenstern

La pregunta es qué aportó Oskar Morgenstern y por qué su nombre va unido al de Von Neumann. Morgenstern era economista, y el libro conjunto *Theory of Games and Economic Behavior* llevó la teoría de juegos al terreno de la economía. La idea central es la utilidad esperada: cuando una persona decide con incertidumbre, sus preferencias coherentes pueden representarse con una función que se promedia según las probabilidades.

Un ejemplo breve. Se te ofrece cien con seguridad o una moneda al aire por doscientos o nada. La esperanza es la misma, pero mucha gente prefiere lo seguro. La teoría de la utilidad esperada no dice que esté mal: dice que valoras cada cantidad con una función propia, y que el promedio se hace sobre esa valoración y no sobre el dinero.

Lo que suele costar es distinguir utilidad de dinero y esperanza de utilidad esperada. Conecta con Von Neumann, con Kelly, que usa una utilidad logarítmica, y con la transferencia a economía. También ayuda a leer la historia con método: un libro con dos autores exige preguntarse qué puso cada uno.

### B38-C09 — Kelly

La pregunta es cuánto de un capital conviene arriesgar en cada ronda de un juego favorable si lo que se quiere es que el capital crezca lo más rápido posible a largo plazo. John L. Kelly Jr. publicó en 1956 un artículo, titulado «A New Interpretation of Information Rate», que ligaba la teoría de la información con la apuesta repetida. La idea central es maximizar el crecimiento logarítmico esperado, que equivale a maximizar la tasa típica de crecimiento del capital.

Un ejemplo breve y totalmente ficticio: una moneda trucada gana con probabilidad 0,55 y paga uno a uno. La fracción que maximiza el crecimiento logarítmico es dos veces la probabilidad menos uno, es decir, 0,10. Con una fracción de 0,20 el crecimiento es prácticamente nulo y con 0,40 el capital se encoge. Es el contenido de la segunda figura.

Lo que suele costar es entender que el criterio presupone un juego favorable, probabilidades conocidas y repetición, condiciones casi nunca reales. Y que aun ahí la trayectoria es muy irregular. La clase conecta con Shannon, con Morgenstern y con la transferencia a finanzas y ciencia.

### B38-C11 — Shackleford

Esta clase pregunta qué cambia cuando el análisis matemático de los juegos de casino deja de ser un secreto de especialistas y pasa a estar publicado y comparado en la red. Michael Shackleford es conocido por haber divulgado en un sitio web el cálculo de ventajas de la casa en muchos juegos. La idea central es el análisis exhaustivo: para un juego con reglas bien definidas, se enumeran los casos y se calcula la esperanza exacta de cada apuesta, de modo que dos personas distintas obtienen el mismo número.

Un ejemplo breve: en la ruleta europea, una apuesta a un solo número paga 35 por 1 y tiene probabilidad 1/37; la esperanza por unidad apostada es menos 1/37, aproximadamente menos 2,70 por ciento. En la ruleta con doble cero es menos 2/38, cerca de menos 5,26 por ciento. Tabular esas cifras y explicar de dónde salen es el estilo de este tipo de análisis.

Lo que cuesta es distinguir un cálculo exacto de una estimación por simulación y comprobar la versión de las reglas, porque una variante cambia la cifra. Conecta con laboratorios de ensayo, con diseñadores de pagos y con la revisión de fuentes publicadas.

### B38-C13 — Jacobson

Esta clase tiene una particularidad honesta: el nombre «Jacobson» figura en el temario revisado, pero esta guía no afirma a qué persona concreta ni a qué obra se refiere. La pregunta de la clase es, entonces, también una pregunta de método: ¿cómo se identifica con certeza a un autor citado solo por su apellido? La respuesta es buscar la obra primaria, comprobar el nombre completo, la fecha y el tema, y no asumir nada por parecido de apellidos.

Un ejemplo breve. Hay muchísimas personas con el mismo apellido en la literatura matemática y en la historia del juego. Si un texto dice «según Jacobson», un lector cuidadoso pregunta: ¿qué Jacobson?, ¿en qué publicación?, ¿es una fuente primaria o una cita de segunda mano? Esa disciplina evita atribuir a una persona lo que dijo otra.

La clase se desarrollará una vez verificada la fuente concreta, y hasta entonces el programa no le atribuye ninguna idea. Lo que suele costar es tolerar la incertidumbre: a veces la respuesta correcta es «aún no se sabe». Conecta con la revisión de fuentes biográficas y con Shackleford, porque ambas tratan sobre cómo se documenta y se cita una autoría.

### B38-C15 — Teoría del blackjack

La pregunta es cómo se calcula la esperanza de un juego en el que las probabilidades cambian a medida que salen las cartas. En el blackjack no hay independencia: si ya han salido ciertas cartas, las que quedan son distintas. La idea central es la probabilidad condicional sobre un mazo que se va consumiendo, y la distinción entre la estrategia que no mira las cartas ya salidas y la que sí lo hace.

Un ejemplo breve y comprobable. Con un mazo de cincuenta y dos cartas, la probabilidad de que las dos primeras sean un as y una carta de valor diez es 32/663, aproximadamente 4,83 por ciento. Con seis mazos baja a unos 4,75 por ciento. Que varíe con el número de mazos ya muestra que la composición importa.

Lo que más cuesta es la condicionalidad: la gente tiende a pensar que cada reparto es independiente del anterior, y no lo es cuando las cartas no se barajan de nuevo. Conecta con Thorp, con la historia matemática del blackjack, con Braun y sus simulaciones y con las investigaciones que no demostraron ventaja. Esta clase solo explica el concepto matemático, no cómo explotarlo.

### B38-C17 — Computadores históricos

La pregunta es qué podían hacer las primeras máquinas de cálculo y qué papel tuvieron en el análisis de los juegos. La idea central es que un computador cambia lo que es posible calcular: lo que a mano exigía años puede hacerse en horas, y lo que no se podía enumerar se puede simular. Pero también tiene límites de memoria, de velocidad y de fiabilidad que condicionan qué preguntas se pueden responder.

Un ejemplo breve de por qué importa la capacidad. Enumerar todas las manos posibles de un juego de cartas con un mazo completo implica un número astronómico de ordenaciones; en cambio, simular un millón de manos es abordable y da una estimación con un error que se reduce como uno entre la raíz del número de repeticiones. La diferencia entre enumerar y simular es el corazón de la clase.

Lo que suele costar es no proyectar al pasado la potencia actual: un teléfono de hoy supera por mucho a las máquinas de entonces, y juzgar sus resultados con ese rasero lleva a error. Conecta con Thorp y el uso histórico de computadores, con Braun y con los límites de los dispositivos.

### B38-C19 — Reacción de operadores

La pregunta es cómo respondieron los casinos a la publicación de análisis matemáticos de sus juegos. La idea central es que un operador es una organización con incentivos propios: cuida su margen, su reputación y el cumplimiento de la ley, y modifica reglas, barajas o procedimientos cuando considera que un riesgo ha dejado de ser aceptable. La clase estudia esa reacción como un caso de adaptación entre quien analiza y quien diseña.

Un ejemplo breve de análisis, sin datos concretos: si una variante de reglas cambia la ventaja del casino en una fracción de punto, el operador puede compensarlo cambiando el número de mazos o el pago de cierta combinación. Qué cambios se hicieron, cuándo y dónde son datos que deben comprobarse con fuente primaria, no con anécdotas.

Lo que cuesta es separar las reacciones documentadas de las leyendas. Conecta con Thorp, con los diseñadores de pagos, con las restricciones jurídicas y con la revisión de fuentes.

### B38-C21 — Historia de la matemática del blackjack

La pregunta es cómo fue evolucionando el análisis matemático del blackjack y quién construyó sobre quién. La idea central es una línea de ideas más que una lista de nombres: primero se calcularon estrategias aproximadas con probabilidad, luego se refinaron con cálculo mecánico, después con computadores y finalmente con simulaciones masivas. Entre los trabajos conocidos está un artículo de 1956 de cuatro autores sobre la estrategia óptima del blackjack, publicado en una revista de estadística.

Un ejemplo breve de método: reconstruir una línea temporal con tres columnas, «qué se publicó», «qué método usó» y «qué resultado afirmó». Si una afirmación de resultado no encaja con el método (por ejemplo, un resultado exacto obtenido con una simulación pequeña), salta una alarma.

Lo que suele costar es la tentación de atribuirlo todo a una sola persona. Conecta con la teoría del blackjack, con Thorp, con Braun y con la revisión de fuentes.

### B38-C22 — Thorp y el uso histórico de computadores

La pregunta es cómo se combinaron el análisis de Thorp y los recursos de cómputo disponibles en su época. La idea central es que el cálculo con máquina permitió comprobar y refinar tablas de decisión que la teoría sugería. La clase estudia qué preguntas pidió Thorp a las máquinas, cómo las formuló y qué verificaciones hizo.

Un ejemplo breve de método: cuando una tabla de decisión viene de un programa, hay que preguntarse qué reglas del juego supuso, cuántas manos simuló y con qué error. Dos tablas que difieren pueden venir de reglas distintas y no de errores.

Lo que cuesta es distinguir entre un cálculo exacto y uno aproximado. Los detalles de equipos, fechas y centros de cálculo no se afirman aquí y deben verificarse en las publicaciones del autor. Conecta con Computadores históricos, con Braun y con la teoría del blackjack.

### B38-C23 — Shannon y la física de la ruleta

La pregunta es si el resultado de una ruleta es predecible en principio, si se conoce la física. La idea central es que la ruleta es un sistema mecánico: una bola y un rotor siguen leyes de movimiento. Si las condiciones iniciales se midieran con precisión absoluta, la trayectoria sería calculable. En la práctica, pequeñas diferencias iniciales se amplifican y los errores de medición, el desgaste y la irregularidad de la superficie limitan cualquier predicción.

Un ejemplo breve de ese límite. Supón que un modelo reduce la incertidumbre sobre la casilla final de 37 posibilidades a unas pocas. Aun así, solo un cambio en la distribución de probabilidades justifica hablar de ventaja, y esa diferencia debe medirse con muchas observaciones. Se atribuye a Shannon y a Thorp un dispositivo de este tipo; sus detalles y resultados deben leerse en las fuentes primarias y no en relatos posteriores.

Lo que cuesta es confundir «determinista» con «predecible». Conecta con Shannon, con límites de dispositivos y con restricciones jurídicas.

### B38-C24 — Limitaciones de dispositivos históricos

La pregunta es por qué los dispositivos de ayuda al cálculo, tan prometedores en teoría, tuvieron tantos problemas en la práctica. La idea central es que un dispositivo es una cadena de eslabones: medir, calcular, comunicar y actuar. La fiabilidad de la cadena es el producto de la de cada eslabón, así que basta uno débil para arruinarla.

Un ejemplo breve con números ficticios: cuatro eslabones con fiabilidad de 0,95 cada uno dan 0,95 elevado a cuatro, aproximadamente 0,81. Con diez eslabones del mismo valor baja a cerca de 0,60. La fiabilidad total cae más rápido de lo que la intuición sugiere.

Lo que cuesta es pensar en sistemas completos y no en componentes aislados. Conecta con computadores históricos, con la física de la ruleta y con las restricciones jurídicas. La clase habla de límites técnicos, no de cómo superarlos.

### B38-C25 — Julian Braun y simulaciones de cartas

La pregunta es qué aportaron las simulaciones masivas al análisis de los juegos de cartas. Julian Braun es conocido como un matemático que trabajó con computadores en el análisis del blackjack y cuyas tablas se difundieron en la literatura del tema; cualquier detalle de su biografía debe comprobarse en fuente primaria. La idea central es la simulación de Monte Carlo: repetir el juego muchas veces con un generador de números pseudoaleatorios y promediar.

Un ejemplo breve: con una semilla fija, simular cien mil giros de una ruleta europea apostando a un número con la semilla 1 arroja una media por giro de unos menos 0,032, frente al valor teórico de menos 0,027. La diferencia es ruido de muestreo, y la clase enseña a medirlo.

Lo que cuesta es entender que una simulación no prueba, estima. Conecta con computadores históricos, con la teoría del blackjack y con las investigaciones sin ventaja.

### B38-C26 — Historia del análisis matemático de póker

La pregunta es cómo se analizó el póker, un juego donde hay información oculta y otros jugadores que se adaptan. La idea central es que el póker no es solo probabilidad de cartas: es también teoría de juegos. El propio Von Neumann propuso modelos simplificados de póker en los que el farol aparece como parte de la estrategia óptima.

Un ejemplo breve de método: en un modelo con dos jugadores, una carta cada uno y una sola ronda de apuesta, se puede calcular la estrategia que no puede ser explotada. Resulta que conviene, a veces, apostar con una mano débil. No es temeridad: es aleatorizar para que el rival no pueda leerte.

Lo que cuesta es pasar del modelo simplificado al juego real, mucho más grande. Conecta con Von Neumann, Morgenstern y la transferencia a economía.

### B38-C27 — Diseñadores de pagos y volatilidad

La pregunta es cómo se diseña un juego de modo que tenga cierto retorno y cierta variabilidad. La idea central es separar dos números: el retorno al jugador, llamado RTP por sus siglas en inglés, que es el promedio a largo plazo de lo que se devuelve por unidad apostada, y la volatilidad, que mide cuánto oscilan los resultados alrededor de ese promedio. Dos juegos pueden tener el mismo retorno y sensaciones muy distintas.

Un ejemplo breve y ficticio. Una máquina A devuelve 0,96 con pagos frecuentes y pequeños; una máquina B devuelve también 0,96 pero con un premio grande y raro. La desviación típica por tirada es de unos 2,97 para A y de unos 9,75 para B. Se calcula paso a paso en los ejemplos.

Lo que cuesta es entender que un retorno alto no garantiza resultados estables a corto plazo. Conecta con Shackleford, laboratorios de ensayo y reacción de operadores. No se afirma aquí ningún retorno de un producto real.

### B38-C28 — Laboratorios de ensayo de casinos

La pregunta es cómo se comprueba, con una entidad independiente, que un juego hace lo que dice. La idea central es la certificación: un tercero con competencia técnica examina el generador de números aleatorios, las tablas de pago y el software, y emite un dictamen según una norma. Existen laboratorios acreditados dedicados a esa tarea; qué normas aplican en cada lugar y qué laboratorio es reconocido por cada regulador debe verificarse con la fuente oficial vigente.

Un ejemplo breve de prueba estadística. Si un generador debe producir las treinta y siete casillas con igual probabilidad, un laboratorio puede contar frecuencias en millones de giros y aplicar un contraste de bondad de ajuste. Un resultado fuera de lo esperado pide revisar, no condena por sí solo.

Lo que cuesta es entender que «certificado» no significa «ganable» ni «seguro», sino «conforme a una especificación». Conecta con diseñadores de pagos, restricciones jurídicas y la revisión de fuentes.

### B38-C29 — Restricciones jurídicas de dispositivos

La pregunta es cómo se lee una norma que limita el uso de dispositivos de ayuda en los juegos. La idea central es que el derecho depende de la jurisdicción, de la fecha y del texto exacto. En varias jurisdicciones existen restricciones sobre dispositivos que asisten el cálculo durante el juego, pero qué se prohíbe, con qué sanción y desde cuándo debe consultarse en la norma vigente de cada lugar. Este programa no ofrece asesoría jurídica.

Un ejemplo breve de método de lectura: ante una norma, identificar quién la dicta, a quién se dirige, qué conducta describe, qué excepciones tiene y si sigue vigente. Después, separar el texto de los comentarios sobre el texto.

Lo que cuesta es generalizar: lo que vale en un lugar no vale en otro. Conecta con límites de dispositivos, reacción de operadores y revisión de fuentes. La clase no enseña a eludir controles.

### B38-C30 — Investigaciones que no demostraron ventajas

La pregunta es qué se aprende de los análisis que concluyeron que no había ventaja explotable. La idea central es que un resultado nulo es un resultado: si alguien prueba con cuidado una idea y no encuentra efecto, eso informa. El sesgo de publicación hace que se oiga más de los éxitos que de los intentos fallidos, y eso distorsiona la imagen.

Un ejemplo breve: si cien personas prueban cada una un método que en realidad no funciona, con un umbral del cinco por ciento unas cinco obtendrán un resultado «significativo» por azar. Contar solo esas cinco historias hace parecer que el método funciona. Es el problema de las comparaciones múltiples.

Lo que cuesta es aceptar que el azar fabrica rachas convincentes. Conecta con la revisión de fuentes, con los límites de los dispositivos y con la simulación. También con el bloque de pruebas de hipótesis, que se verá más adelante.

### B38-C31 — Revisión de fuentes biográficas y publicaciones

La pregunta es cómo se comprueba lo que se dice de una persona o de un libro. La idea central es la jerarquía de fuentes: primero el documento original del autor, luego su edición crítica o comentada, después las crónicas y entrevistas, y al final las repeticiones sin cita. Cada nivel tiene su fiabilidad y su riesgo.

Un ejemplo breve de ejercicio: tomar una afirmación biográfica y anotar para ella tres cosas, dónde se dijo por primera vez, quién la repite y si alguien aporta un documento. Si todas las menciones remiten a una sola crónica, hay una fuente, no cinco.

Lo que cuesta es resistir las historias redondas. Conecta con todas las clases de personas, en especial Thorp, Shannon y Jacobson, y con las restricciones jurídicas, donde la vigencia importa.

### B38-C32 — Transferencia de teoría de juegos a ciencia y economía

La pregunta es cómo ideas nacidas en juegos de salón llegaron a la economía, la biología y la informática. La idea central es la transferencia: se conserva la estructura y se cambia el contenido. Un juego de dos jugadores y suma cero se convierte en un modelo de competencia; el equilibrio, introducido por John Nash en 1950, se vuelve una herramienta para analizar mercados, subastas y conflictos.

Un ejemplo breve de transferencia: dos empresas eligen entre precio alto y bajo. La tabla de pagos tiene la misma forma que la de un juego de cartas, y el análisis es el mismo, aunque el contenido sea otro. La clase estudia cuándo la analogía vale y cuándo no.

Lo que cuesta es aplicar un modelo sin comprobar si sus supuestos de racionalidad, información y reglas fijas se cumplen. Conecta con Von Neumann, Morgenstern, Kelly y el análisis del póker, y cierra el bloque.

## Conceptos clave paso a paso

Esta sección recorre, en orden, las ideas que sostienen todo el bloque. Cada una sigue el mismo camino: primero la intuición, luego la definición, después un ejemplo y, por último, el error típico.

### 1. Esperanza y ventaja de la casa

Imagina que repites un juego muchísimas veces y calculas cuánto ganas o pierdes en promedio por cada unidad apostada. Ese promedio a largo plazo es la esperanza matemática. Si es negativa para el jugador, el juego favorece a la casa; si es cero, es justo; si es positiva, favorece al jugador.

La definición formal es una suma. Se multiplica cada resultado posible por su probabilidad y se suma todo. En símbolos, E[X] = Σ x·p(x). La letra X es el resultado de una jugada, x cada valor que puede tomar y p(x) la probabilidad de ese valor. El signo Σ significa «suma de todos los términos».

Ejemplo: en una ruleta europea hay 37 casillas, del 0 al 36. Apostar una unidad a un número paga 35 unidades de ganancia si sale, y se pierde la unidad en los otros 36 casos. La esperanza es 35·(1/37) + (−1)·(36/37) = −1/37, cerca de menos 2,70 por ciento. El error típico es creer que, como se «puede ganar mucho», el promedio es favorable. El pago grande se compensa con una probabilidad pequeña.

La ventaja de la casa es el opuesto de esa esperanza, expresada como porcentaje de lo apostado. Es una propiedad del juego y de sus reglas, no de una sesión concreta. Por eso cambia cuando cambian las reglas: la ruleta con un doble cero tiene una esperanza de menos 2/38, aproximadamente menos 5,26 por ciento.

### 2. Retorno al jugador (RTP) y volatilidad

El retorno al jugador, RTP por sus siglas en inglés, es el complemento de la ventaja de la casa. Si la esperanza por unidad es menos 1/37, el retorno es 36/37, cerca de 97,3 por ciento. Se lee así: por cada cien unidades apostadas, el juego devuelve en promedio unas 97,3.

La volatilidad responde a otra pregunta: ¿cuánto se alejan los resultados reales del promedio? Se mide con la varianza, que es el promedio de los cuadrados de las desviaciones respecto de la media, y con su raíz cuadrada, la desviación típica. Dos juegos con el mismo RTP pueden tener volatilidades muy distintas. El de alta volatilidad da pocos premios, pero grandes; el de baja volatilidad da muchos, pero pequeños.

El error típico es olvidar que el RTP es un promedio a largo plazo. En pocas jugadas, el azar domina, y es perfectamente normal estar muy por encima o por debajo del promedio. La clase de diseñadores de pagos desarrolla esta distinción.

### 3. Ley de los grandes números y error de muestreo

La ley de los grandes números dice que el promedio de muchas repeticiones se acerca a la esperanza. Pero no dice cuán rápido ni elimina la dispersión en el corto plazo. La velocidad típica es de uno entre la raíz del número de repeticiones: para dividir el error entre diez hay que repetir cien veces más.

Ejemplo: si la desviación típica de una jugada es 3 y repites 10.000 veces, el error típico del promedio es 3/√10.000 = 0,03. Con un millón de repeticiones baja a 0,003. Esto sirve para entender qué se puede afirmar con una simulación y qué no. El error típico es creer que «si salió mal diez veces, ahora toca que salga bien». Eso se llama falacia del jugador: las jugadas independientes no tienen memoria.

### 4. Probabilidad condicional y mazos que se consumen

En los juegos de cartas sin reposición, cada carta que sale cambia la composición de lo que queda. La probabilidad condicional de un suceso A dado otro B se escribe P(A|B) y se lee «probabilidad de A sabiendo B». Se calcula como P(A y B) dividido entre P(B).

Ejemplo: con 52 cartas, la probabilidad de recibir primero un as es 4/52. Si ha salido, la de que la segunda sea una carta de valor diez es 16/51, porque quedan 51 cartas y 16 de ellas valen diez. Multiplicando y duplicando por el orden posible, la probabilidad de un as y un diez en las dos primeras cartas es 32/663, aproximadamente 4,83 por ciento.

El error típico es tratar cada reparto como si empezara de cero cuando el mazo no se ha vuelto a mezclar. La idea de que la composición del mazo restante cambia las probabilidades es la base matemática de los análisis de blackjack, y explicarla es todo lo que se hace aquí.

### 5. Juegos de suma cero, minimax y estrategias mixtas

Un juego de suma cero es aquel en que lo que gana un jugador lo pierde el otro. La matriz de pagos tiene una fila por cada estrategia de uno y una columna por cada estrategia del otro, y cada casilla indica cuánto gana el jugador de las filas.

El teorema minimax de Von Neumann dice que, si se permite elegir estrategias al azar con ciertas probabilidades, existe un valor del juego tal que cada jugador puede garantizarse al menos ese valor, y no más, porque el rival también puede garantizarse lo suyo. Aleatorizar no es un capricho: es la forma de que el rival no pueda anticipar lo que harás.

El error típico es pensar que la estrategia mixta significa elegir «un poco de cada» cada vez. Significa elegir una acción distinta según un sorteo, de manera que el rival no pueda explotar un patrón.

### 6. Utilidad esperada

Una cantidad de dinero no vale lo mismo para todas las personas ni en todas las situaciones. La teoría de la utilidad esperada de Von Neumann y Morgenstern establece que, si las preferencias de una persona cumplen ciertos axiomas de coherencia, se pueden representar con una función de utilidad, y que ante incertidumbre esa persona se comporta como si maximizara la esperanza de esa utilidad.

La consecuencia pedagógica es que «esperanza del dinero» y «utilidad esperada» son cosas distintas. Un juego puede tener esperanza monetaria positiva y no ser deseable para alguien que valora mucho la seguridad. El error típico es llamar «irracional» a quien rechaza una apuesta de esperanza positiva sin preguntarse cuál es su función de utilidad.

### 7. Entropía e información

La información de un suceso de probabilidad p se mide en bits como menos el logaritmo en base dos de p. Un suceso muy probable da poca información; uno raro, mucha. La entropía es el promedio de esa información sobre todos los resultados posibles, y mide la incertidumbre de un experimento.

Para una moneda justa la entropía es un bit. Para una ruleta europea con casillas equiprobables es log₂(37), unos 5,209 bits. Se interpreta como el número medio de preguntas de sí o no que hacen falta para identificar el resultado. El error típico es confundir información con importancia o con significado; es solo una medida de sorpresa.

### 8. Crecimiento logarítmico y criterio de Kelly

Cuando se repite un juego y se reinvierte el capital, el resultado final es un producto de factores, no una suma. Si ganas, el capital se multiplica por 1 más la fracción arriesgada; si pierdes, por 1 menos esa fracción. Para estudiar productos conviene pasar a logaritmos, que convierten productos en sumas.

El crecimiento logarítmico esperado por ronda es g(f) = p·ln(1+f) + q·ln(1−f), donde p es la probabilidad de ganar, q = 1 − p la de perder, f la fracción del capital arriesgada y ln el logaritmo natural. Kelly mostró que existe una fracción que maximiza g. En un juego de pago uno a uno es f = 2p − 1.

El error típico es creer que más fracción da más crecimiento. La curva sube, llega al máximo y vuelve a bajar; más allá de cierto punto, el crecimiento típico se vuelve negativo. Otro error es olvidar los supuestos: el criterio exige conocer p, que el juego sea favorable y que se repita. Cuando p se estima mal, el resultado puede ser desastroso.

### 9. Simulación de Monte Carlo

Cuando el cálculo exacto es difícil, se repite el juego en el ordenador con un generador de números pseudoaleatorios y se promedian los resultados. Una semilla fija hace que la secuencia sea repetible, lo que permite que otra persona reproduzca el experimento. El error de la estimación baja con la raíz del número de repeticiones.

Una simulación estima, no demuestra. Si el resultado simulado y el teórico difieren en menos de un error típico, son compatibles. El error común es tomar un promedio simulado como una verdad exacta o simular con tan pocas repeticiones que el ruido supere el efecto que se busca.

### 10. Certificación de generadores y pruebas estadísticas

Un generador de números aleatorios de un juego debe producir cada resultado con la probabilidad prevista. Para comprobarlo se acumulan muchos resultados y se aplican contrastes de bondad de ajuste, como la prueba de chi cuadrado, que mide si las frecuencias observadas se alejan más de lo razonable de las esperadas.

Un resultado extraño no prueba una falla: con muchas pruebas, alguna saldrá rara por azar. Por eso se fijan criterios antes de mirar los datos y se interpreta con cuidado. Es el mismo problema de las comparaciones múltiples que aparece en las investigaciones sin ventaja.

### 11. Comparaciones múltiples y sesgo de publicación

Si pruebas cien métodos inútiles con un umbral del cinco por ciento, la probabilidad de que al menos uno parezca funcionar es 1 − 0,95 elevado a 100, cerca de 99,4 por ciento. No es magia: es la aritmética de repetir pruebas. Si además solo se cuentan los casos que «funcionaron», la imagen publicada es engañosa.

La defensa es doble. Antes de probar, se fija qué se va a medir y cómo. Después, se informa de todo lo que se probó, incluidos los fracasos. En este bloque, esa disciplina se aplica a la lectura de historias de casinos: de cada triunfo contado, pregunta cuántos intentos no se contaron.

### 12. Fuentes primarias, secundarias y vigencia

Una fuente primaria es el documento original: el libro o artículo del autor, la norma publicada por la autoridad. Una fuente secundaria comenta o resume. La terciaria resume resúmenes. Cuanto más lejos del original, más fácil que se cuelen errores.

La vigencia importa sobre todo en derecho y en industria. Una norma puede haber sido reformada o derogada. Un laboratorio puede haber cambiado sus procedimientos. Por eso, cada vez que se cita una norma o un dato técnico, conviene anotar su fecha y su ámbito. El error común es dar por válida hoy una afirmación que era cierta hace años.

### 13. Transferencia entre campos

Una idea se transfiere cuando conserva su estructura al cambiar de contenido. La matriz de pagos de un juego de cartas y la de una competencia entre empresas tienen la misma forma. El análisis puede reutilizarse, siempre que se comprueben los supuestos: ¿los agentes eligen racionalmente?, ¿conocen las reglas?, ¿la interacción se repite?

El error típico es creer que un modelo bonito describe el mundo por el solo hecho de ser elegante. La transferencia exige volver a preguntar qué se cumple y qué no en el nuevo terreno.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Todos los juegos y máquinas son ficticios o de reglas publicadas, y sirven para entender métodos de análisis, no para decidir apuestas.

### Ejemplo 1: la ventaja de la casa en dos ruletas

Queremos la esperanza de apostar una unidad a un solo número en una ruleta europea y en una ruleta con doble cero. El pago es de 35 unidades de ganancia más la apuesta devuelta.

Paso 1: en la europea hay 37 casillas, así que la probabilidad de acertar es 1/37 y la de fallar es 36/37. Paso 2: la esperanza es 35·(1/37) + (−1)·(36/37) = (35 − 36)/37 = −1/37, que vale −0,02703. Paso 3: en la ruleta con doble cero son 38 casillas, y la esperanza es (35 − 37)/38 = −2/38, que vale −0,05263. Paso 4: se interpreta. En la primera, el retorno promedio es 36/37, cerca de 97,3 por ciento; en la segunda, 36/38, cerca de 94,7 por ciento.

La lección es que una casilla más duplica casi la ventaja de la casa. Comprobación:

```python
from fractions import Fraction as F
print(F(35*1 - 36, 37), float(F(-1, 37)), float(F(-2, 38)))
```

### Ejemplo 2: el valor de un juego de suma cero

Una matriz de pagos tiene dos filas y dos columnas. Con la fila 1, el jugador obtiene 3 si el rival elige la columna 1 y −1 si elige la 2. Con la fila 2, obtiene −2 y 1.

Paso 1: supón que el jugador elige la fila 1 con probabilidad p. Si el rival elige la columna 1, el pago esperado es 3p − 2(1 − p) = 5p − 2. Paso 2: si elige la columna 2, el pago esperado es −p + (1 − p) = 1 − 2p. Paso 3: para que el rival no gane nada eligiendo una u otra columna, se igualan: 5p − 2 = 1 − 2p, de donde 7p = 3 y p = 3/7. Paso 4: el valor es 5·(3/7) − 2 = 1/7, aproximadamente 0,143.

Con esa mezcla el jugador se garantiza un valor esperado de 1/7 por partida, sea cual sea la columna del rival. Comprobación con fracciones exactas:

```python
from fractions import Fraction as F
p = F(3, 7)
print(p*3 + (1-p)*(-2), p*(-1) + (1-p)*1)
```

### Ejemplo 3: mismo retorno, distinta volatilidad

Dos máquinas ficticias devuelven el mismo promedio, 0,96 por unidad apostada, pero reparten distinto. La máquina A paga 0 con probabilidad 0,748, paga 2 con 0,180, paga 5 con 0,060 y paga 25 con 0,012. La máquina B paga 0 con 0,9904 y paga 100 con 0,0096.

Paso 1: el retorno de A es 2·0,180 + 5·0,060 + 25·0,012 = 0,36 + 0,30 + 0,30 = 0,96. Paso 2: el de B es 100·0,0096 = 0,96. Paso 3: la varianza de A, calculada como el promedio de los cuadrados de las desviaciones, es 8,7984; su desviación típica es unos 2,97. Paso 4: la de B es 95,0784; su desviación típica es unos 9,75.

Las dos devuelven lo mismo a largo plazo, pero B es mucho más volátil: la probabilidad de no ganar nada en diez tiradas es unos 0,9904 elevado a 10, es decir, cerca de 91 por ciento, frente a 0,748 elevado a 10, cerca de 5,5 por ciento para A. Comprobación:

```python
import math
from fractions import Fraction as F
for pay in ([(0,F(748,1000)),(2,F(180,1000)),(5,F(60,1000)),(25,F(12,1000))],
            [(0,F(9904,10000)),(100,F(96,10000))]):
    r = sum(x*p for x,p in pay)
    v = sum(p*(x-r)**2 for x,p in pay)
    print(float(r), float(v), math.sqrt(v))
print(0.9904**10, 0.748**10)
```

### Ejemplo 4: la curva de Kelly en un juego ficticio

Un juego ficticio gana con probabilidad 0,55 y paga uno a uno. Queremos ver qué fracción del capital maximiza el crecimiento logarítmico.

Paso 1: la fórmula es g(f) = 0,55·ln(1+f) + 0,45·ln(1−f). Paso 2: el máximo está en f = 2·0,55 − 1 = 0,10. Paso 3: se evalúa g en tres puntos. En f = 0,10 vale 0,00501; en f = 0,20 vale −0,00014; en f = 0,40 vale −0,04481. Paso 4: se traduce a lo que ocurre tras 200 rondas con el capital «típico» (la mediana), que es e elevado a 200·g: unas 2,72 veces el capital inicial con f = 0,10, unas 0,97 veces con f = 0,20 y casi cero con f = 0,40.

Con una fracción cuatro veces mayor que la óptima, el capital típico prácticamente se desvanece, aunque el juego sea favorable. Esa es la lección de la segunda figura. Comprobación:

```python
import math
p, q = 0.55, 0.45
g = lambda f: p*math.log(1+f) + q*math.log(1-f)
for f in (0.1, 0.2, 0.4):
    print(f, round(g(f), 5), round(math.exp(200*g(f)), 4))
```

### Ejemplo 5: cuánto ruido hay en una simulación

Simulemos cien mil giros de una ruleta europea apostando una unidad al número 17, con la semilla 1. Cada giro da +35 con probabilidad 1/37 y −1 en el resto.

Paso 1: el valor teórico por giro es −1/37 = −0,02703. Paso 2: la desviación típica de un giro es de unos 5,84, así que el error típico del promedio con cien mil giros es 5,84/√100000, es decir, unos 0,018. Paso 3: la simulación con la semilla 1 da una media de −0,0323. Paso 4: la diferencia con el valor teórico es unos 0,005, bastante menos que un error típico, así que ambos son compatibles.

Moraleja: con cien mil giros, el ruido ya es del mismo orden que la propia ventaja de la casa. Para distinguir bien una ventaja del 2,7 por ciento de una del 0 por ciento hacen falta muchas más repeticiones. Comprobación:

```python
import random, math
random.seed(1)
n = 100000
t = 0
for _ in range(n):
    t += 35 if random.randrange(37) == 17 else -1
print(t/n, -1/37)
```

### Ejemplo 6: la composición del mazo

Calculemos la probabilidad de que las dos primeras cartas de un mazo sean un as y una carta de valor diez, en cualquier orden, con un mazo de 52 cartas y con seis mazos.

Paso 1: con un mazo hay 4 ases y 16 cartas de valor diez (10, J, Q y K de cuatro palos). Paso 2: la probabilidad de as y luego diez es (4/52)·(16/51). Paso 3: el orden contrario tiene la misma probabilidad, así que se multiplica por dos: 2·4·16/(52·51) = 128/2652 = 32/663, unos 0,04827. Paso 4: con seis mazos son 312 cartas, 24 ases y 96 cartas de valor diez; el cálculo da unos 0,04749.

El número baja un poco al aumentar los mazos porque cada carta que sale cambia menos la composición. Es la idea matemática de por qué el número de mazos importa, y nada más. Comprobación:

```python
from fractions import Fraction as F
print(F(2*4*16, 52*51), float(F(2*4*16, 52*51)), float(F(2*24*96, 312*311)))
```

### Ejemplo 7: el engaño de las comparaciones múltiples

Cien personas prueban, cada una, un método sin ningún efecto real. Cada una usa un umbral del cinco por ciento para declarar que «funciona».

Paso 1: la probabilidad de que una persona no vea efecto es 0,95. Paso 2: la de que ninguna de las cien lo vea es 0,95 elevado a 100, es decir, 0,0059. Paso 3: por tanto, la de que al menos una lo vea es 1 − 0,0059 = 0,9941, cerca de 99,4 por ciento. Paso 4: el número esperado de «éxitos» es 100·0,05 = 5.

Si solo se cuentan esas cinco historias, parece que el método sirve. Se llama sesgo de supervivencia, y es una razón para pedir siempre «¿cuántos lo intentaron?». Comprobación:

```python
print(1 - 0.95**100, 100*0.05, 0.95**100)
```

### Ejemplo 8: un caso de análisis de fuentes

Este caso no es numérico. Un texto dice: «Un matemático construyó un aparato que le dio ventaja sobre la ruleta». Hay que decidir cuánto se puede afirmar.

Paso 1: separar los tres elementos. El hecho presunto es que el aparato existió; la fuente podría ser una publicación del autor o una crónica; la interpretación es que «dio ventaja». Paso 2: preguntar por la fuente. Si es el propio autor, se lee su texto y se anotan fecha y condiciones. Si es una crónica, se busca de dónde sacó la información. Paso 3: preguntar por la medida de «ventaja». ¿Qué frecuencia de aciertos, en cuántos intentos, con qué error? Sin esos números, la frase es una afirmación y no un resultado. Paso 4: preguntar por la vigencia y la jurisdicción si se habla de legalidad.

Conclusión posible, honesta y útil: «existe una referencia a un aparato; no consta, en este texto, cuánto ni bajo qué condiciones; se necesita la fuente primaria». Esa respuesta, aunque parezca modesta, es la que sostiene un análisis serio.

## Errores frecuentes y malentendidos

Estos son los tropiezos más comunes en el estudio de este bloque. Cada uno se explica con la razón por la que tienta y la forma de evitarlo.

**«La casa siempre gana».** Es cierto en promedio y falso en una jugada. La ventaja de la casa es una esperanza, y una esperanza no dice nada de un resultado individual. Mucha gente gana en una noche. Lo que el análisis dice es que, en un volumen grande de jugadas, el promedio se aproxima al valor teórico. Confundir ambos niveles conduce tanto al fatalismo como a la ilusión.

**«Un genio venció al casino».** Es una frase de titular. Para interpretarla hay que preguntar qué se midió, durante cuánto tiempo y qué se sabe de los intentos que no se contaron. Un análisis matemático puede mostrar que, bajo ciertas reglas, una esperanza es positiva. Eso es distinto de afirmar que alguien obtuvo una ganancia concreta, y más distinto aún de que el método pueda repetirse en cualquier lugar.

**Confundir determinismo con predictibilidad.** Que una ruleta obedezca leyes físicas no significa que se pueda predecir. Los errores de medición, la sensibilidad a las condiciones iniciales y el desgaste ponen límites. La clase de Shannon y la física de la ruleta trata justamente de medir cuánto se puede reducir la incertidumbre y de si esa reducción compensa el coste.

**Creer que las jugadas tienen memoria.** Si en un juego de azar independiente salió rojo seis veces, la próxima vez la probabilidad no cambia. Esto es la falacia del jugador. Pero en un mazo sin reposición, las cartas sí tienen «memoria» porque cambian la composición de lo que queda. Hay que distinguir con cuidado ambos casos.

**Usar el criterio de Kelly como receta.** Es un resultado matemático con supuestos fuertes: probabilidades conocidas, juego favorable y repetición. Aplicarlo con una probabilidad mal estimada puede acercar el capital a cero, como muestra la curva de la segunda figura. Aquí se estudia como pieza de teoría, no como consejo.

**Confundir RTP con garantía.** Un retorno de 96 por ciento no significa que por cada cien apostados se recuperen noventa y seis en una sesión. Significa que, a muy largo plazo y en promedio, el retorno se aproxima a ese número. La volatilidad determina cuánto se alejan los resultados reales.

**Tomar una simulación por una demostración.** Una simulación da un número con un error. Si el efecto buscado es menor que el error, no se puede concluir nada. Hay que informar siempre de cuántas repeticiones se hicieron y de qué semilla se usó.

**Citar de segunda mano sin saberlo.** Muchas «citas» repiten otra cita. Si no puedes llegar al original, di que no lo has comprobado. En este programa, lo no consultado se rotula como consulta en línea no verificada.

**Dar por universal una norma.** Lo que es legal o ilegal depende del lugar, de la fecha y del texto vigente. Una norma citada sin jurisdicción ni fecha es un dato incompleto. Y este programa no da asesoría jurídica.

**Creer que «certificado» significa «ganable».** Un laboratorio comprueba que un juego cumple su especificación. No certifica que sea beneficioso para quien juega. Un juego certificado puede tener una ventaja de la casa elevada y seguir siendo conforme.

**Olvidar que un resultado nulo también es un resultado.** Cuando una investigación cuidadosa no encuentra ventaja, aprende algo. Ignorarlas distorsiona la imagen global. En este bloque, esas investigaciones tienen su propia clase.

**Pensar que la teoría de juegos solo trata de juegos.** Sus herramientas describen cualquier situación de decisión interdependiente. Al revés, creer que describe todo el comportamiento humano es otro exceso: los supuestos de racionalidad y de información no siempre se cumplen.

## Glosario bilingüe

- **Esperanza matemática / expected value**: promedio de los resultados de un juego ponderado por sus probabilidades.
- **Ventaja de la casa / house edge**: esperanza negativa del jugador por unidad apostada, expresada como porcentaje.
- **Retorno al jugador / return to player (RTP)**: porcentaje de lo apostado que un juego devuelve en promedio a largo plazo.
- **Volatilidad / volatility**: medida de cuánto se dispersan los resultados alrededor del promedio.
- **Varianza y desviación típica / variance and standard deviation**: medidas de dispersión; la segunda es la raíz de la primera.
- **Ley de los grandes números / law of large numbers**: el promedio de muchas repeticiones se acerca a la esperanza.
- **Falacia del jugador / gambler's fallacy**: creer que los resultados pasados cambian la probabilidad de sucesos independientes.
- **Probabilidad condicional / conditional probability**: probabilidad de un suceso sabiendo que otro ocurrió.
- **Juego de suma cero / zero-sum game**: juego donde lo que gana uno lo pierde el otro.
- **Matriz de pagos / payoff matrix**: tabla con los resultados de cada combinación de estrategias.
- **Minimax / minimax**: criterio que busca el mejor resultado garantizado frente al peor caso del rival.
- **Estrategia mixta / mixed strategy**: elección aleatoria entre acciones con probabilidades fijadas.
- **Equilibrio de Nash / Nash equilibrium**: combinación de estrategias en la que nadie gana cambiando solo la suya.
- **Utilidad esperada / expected utility**: promedio de la valoración subjetiva de los resultados.
- **Entropía / entropy**: medida de la incertidumbre de un experimento, en bits.
- **Bit / bit**: unidad de información equivalente a una pregunta de sí o no.
- **Criterio de Kelly / Kelly criterion**: regla que elige la fracción del capital que maximiza el crecimiento logarítmico esperado.
- **Crecimiento logarítmico / log growth**: promedio del logaritmo del factor de crecimiento del capital por ronda.
- **Simulación de Monte Carlo / Monte Carlo simulation**: estimación de una cantidad repitiendo un experimento aleatorio muchas veces.
- **Semilla / seed**: valor inicial que hace repetible una secuencia pseudoaleatoria.
- **Generador de números aleatorios / random number generator (RNG)**: mecanismo que produce los resultados aleatorios de un juego.
- **Prueba de bondad de ajuste / goodness-of-fit test**: contraste que compara frecuencias observadas con esperadas.
- **Comparaciones múltiples / multiple comparisons**: problema de repetir pruebas hasta que alguna salga significativa por azar.
- **Sesgo de publicación / publication bias**: tendencia a difundir solo los resultados positivos.
- **Fuente primaria / primary source**: documento original de un autor o de una autoridad.
- **Vigencia / validity in force**: condición de una norma que sigue aplicándose en una fecha dada.
- **Jurisdicción / jurisdiction**: territorio y autoridad en que una norma es aplicable.

## Al terminar podrás

Al terminar el bloque estarás en condiciones de hacer lo siguiente.

- Calcular la esperanza y la ventaja de la casa de un juego sencillo con reglas publicadas, y explicar cada paso.
- Distinguir el retorno al jugador de la volatilidad, y explicar por qué dos juegos con el mismo retorno se sienten distintos.
- Calcular probabilidades condicionales en un mazo que se consume y explicar por qué el número de mazos importa.
- Resolver un juego de suma cero de dos por dos con estrategias mixtas y calcular su valor.
- Explicar con palabras propias qué dice el criterio de Kelly, qué supone y por qué no es una receta.
- Medir la información de un experimento en bits y relacionarla con la incertidumbre de una ruleta.
- Estimar por simulación una esperanza y acompañarla de su error típico.
- Explicar las limitaciones físicas y técnicas de los dispositivos históricos de ayuda al cálculo.
- Leer una norma indicando jurisdicción, fecha, texto y vigencia, sin generalizar.
- Separar hecho, fuente e interpretación en una afirmación biográfica o histórica.
- Reconocer el sesgo de publicación y el problema de las comparaciones múltiples.
- Explicar cómo una idea de teoría de juegos se transfiere a la economía y dónde deja de valer.

## El hilo entre las clases

Una buena manera de ver el bloque es seguir un único hilo: cómo se pasa de una pregunta sobre un juego a una idea general. Empieza con las personas. Thorp muestra cómo un análisis matemático se convierte en una publicación que cambia una conversación. Shannon aporta la idea de información. Von Neumann y Morgenstern aportan el lenguaje de las estrategias y de la utilidad. Kelly conecta información con crecimiento. Shackleford y Jacobson plantean la pregunta de cómo se divulga y se documenta el análisis.

Sobre esa base, la teoría del blackjack es el laboratorio de la probabilidad condicional, y los computadores históricos son el laboratorio del cálculo. Las clases de Thorp y los computadores, y de Braun y las simulaciones, enseñan que cada herramienta de cálculo cambia qué preguntas se pueden responder y con qué error.

Después viene el giro hacia los límites. La física de la ruleta y las limitaciones de los dispositivos recuerdan que una idea brillante en el papel tiene que pasar por la medición, el ruido y la fiabilidad. La reacción de los operadores y las restricciones jurídicas muestran que quien diseña un juego también responde: cambia reglas, controla riesgos y está sometido a normas.

El tercer bloque de clases es el de diseño y verificación. Los diseñadores de pagos separan retorno y volatilidad. Los laboratorios de ensayo comprueban que lo diseñado se cumple. Las investigaciones sin ventaja demuestran que el resultado nulo es parte del conocimiento. La revisión de fuentes da el método para no perderse entre anécdotas.

El cierre es la transferencia. La teoría de juegos sale del casino y llega a la economía y a la ciencia, y el análisis del póker es el puente natural. El criterio de Kelly sale hacia las finanzas. Y la conclusión es que las ideas valen por su estructura y no por el escenario donde nacieron.

Si buscas una frase que resuma el hilo, sería esta: de la pregunta concreta a la estructura general, y de la estructura general a la pregunta de cuánto de ella se puede afirmar con seguridad.

## Debates abiertos y límites

Este bloque contiene varios temas en los que la discusión sigue abierta o en los que los datos son escasos. Conviene conocerlos para no estudiar con una falsa seguridad.

El primero es la medida de una «ventaja». Una esperanza positiva en un modelo es una cosa; una ganancia sostenida en la práctica es otra, porque el modelo puede ignorar costes, restricciones, errores de ejecución y reacciones del entorno. Los analistas discuten cuánto de la teoría sobrevive al contacto con la práctica.

El segundo es la fiabilidad de las biografías. Muchas historias sobre personajes de este campo se han contado y recontado, con variaciones. Algunas proceden de memorias, otras de entrevistas, otras de periodistas. No siempre se pueden contrastar con documentos. Aquí, lo que no se pueda verificar se marca como tal.

El tercero es la relación entre el criterio de Kelly y la aversión al riesgo. El criterio maximiza el crecimiento a largo plazo, pero produce trayectorias con caídas fuertes. Hay quien propone usar fracciones menores por prudencia. Qué fracción es adecuada depende de las preferencias y del grado de incertidumbre sobre las probabilidades, y por eso este programa no da cifras de aplicación.

El cuarto es el alcance de la teoría de juegos. Hay debate sobre cuánto del comportamiento real se ajusta a los modelos de agentes racionales, y sobre la distancia entre un equilibrio teórico y lo que hacen las personas. La economía del comportamiento es una respuesta a esa distancia.

El quinto es el límite de la predicción. Ni la inteligencia artificial ni la computación cuántica pueden predecir un sorteo genuinamente aleatorio. Pueden, en cambio, analizar sistemas con estructura, como un generador mal diseñado o un proceso físico con fallos. Distinguir ambos casos es parte de la formación que busca este bloque.

El sexto es el marco ético y legal. Este programa es educativo y no ofrece guía para evadir controles ni para apostar. La regulación cambia entre países y épocas, y lo que hoy es una norma puede cambiar mañana. El criterio es siempre consultar el texto vigente y, si hace falta asesoría, acudir a profesionales cualificados.

Por último, un límite del propio bloque. Las clases están sin desarrollar, y la guía se apoya en conocimiento general. Cuando se desarrollen, deberán sumarse fuentes primarias consultadas, ejemplos adicionales y revisión humana independiente. Hasta entonces, nada de lo aquí escrito debe leerse como definitivo.

## Cómo estudiar el bloque

Un plan razonable consta de cuatro etapas. En la primera, dedicada a los fundamentos, repasa esperanza, varianza, probabilidad condicional y matriz de pagos, y rehace a mano los ejemplos 1, 2 y 6. En la segunda, estudia las ideas teóricas: minimax, utilidad esperada, entropía y Kelly, con los ejemplos 2 y 4 y la segunda figura. En la tercera, entra en la práctica del análisis: simulación, volatilidad, certificación y comparaciones múltiples, con los ejemplos 3, 5 y 7. En la cuarta, trabaja las fuentes, la ley y la transferencia, con el ejemplo 8 y con textos propios.

Una buena rutina por clase tiene cinco pasos. Primero, lee la ficha de esta guía y escribe en dos líneas la pregunta que responde. Segundo, busca una fuente primaria y anota qué dice exactamente. Tercero, reproduce un cálculo con lápiz y papel. Cuarto, compáralo con el resultado de Python. Quinto, escribe un error típico y cómo lo evitarías.

Para recordar, usa tres tarjetas por clase. Una de definición, con la idea en una frase. Una de ejemplo, con un número comprobado. Una de error, con el tropiezo habitual. Revísalas con un calendario de repaso espaciado.

Si te atascas, haz esto en orden. Reformula el problema con números pequeños. Dibuja la matriz de pagos o el árbol de casos. Estima qué orden de magnitud debería tener la respuesta antes de calcularla. Y pregúntate qué supuesto estás usando sin decirlo.

Hay también reglas de higiene para el estudio de este bloque. No uses el programa para decidir apuestas reales. Cuando una clase afirme un hecho histórico o legal, anota la fuente que lo respalda y su fecha. Si no hay fuente, escribe «no verificado». Y recuerda que el tiempo de estudio rinde más si alternas cálculo y lectura crítica que si lees seguido.

Finalmente, usa la autoevaluación como diagnóstico, no como examen. Responde primero sin mirar, anota lo que dudaste y vuelve a las secciones correspondientes.

## Para dar el bloque por cerrado

Puedes considerar cerrado el bloque cuando cumplas, sin ayuda, todos los puntos de esta lista.

- Calculas la esperanza y la ventaja de la casa de un juego con reglas dadas y detectas qué cambia si se modifica una regla.
- Diferencias retorno y volatilidad con un ejemplo numérico propio.
- Resuelves un juego de suma cero de dos por dos y verificas el valor con fracciones exactas.
- Explicas, sin fórmulas, qué mide la entropía y qué mide el criterio de Kelly, y señalas tres supuestos que este último necesita.
- Estimas una cantidad por simulación con semilla fija y la acompañas de su error típico.
- Ante una afirmación histórica o biográfica, la descompones en hecho, fuente e interpretación, y dices qué falta comprobar.
- Ante una norma, indicas jurisdicción, fecha y vigencia, y evitas generalizar.
- Respondes bien al menos ocho de las diez preguntas de la autoevaluación del bloque.

Hay una última condición, de honestidad. Mientras las clases sigan siendo fichas y no haya revisión humana independiente, este bloque no se declara completo. La guía puede darse por estudiada; el bloque, por desarrollado, solo cuando las clases estén escritas, validadas con su código y revisadas por otra persona.

## Referencias

- von Neumann, J. y Morgenstern, O., *Theory of Games and Economic Behavior*: obra fundacional de la teoría de juegos y de la utilidad esperada. Consulta en línea no verificada de la edición.
- Kelly, J. L., «A New Interpretation of Information Rate», *Bell System Technical Journal*, 1956: origen del criterio que lleva su nombre. Consulta en línea no verificada.
- Thorp, E. O., *Beat the Dealer*: libro clásico sobre el análisis matemático del blackjack, citado aquí solo como hito histórico. Consulta en línea no verificada.
- Shannon, C. E., «A Mathematical Theory of Communication», *Bell System Technical Journal*, 1948: fundamento de la teoría de la información. Consulta en línea no verificada.
- Baldwin, R., Cantey, W., Maisel, H. y McDermott, J., «The Optimum Strategy in Blackjack», *Journal of the American Statistical Association*, 1956. Consulta en línea no verificada.
- Nash, J., trabajos sobre equilibrio en juegos no cooperativos, hacia 1950. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B37 Matemáticos de loterías](../B37/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B39 Investigadores de deportes e hípica →](../B39/README.md)**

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
