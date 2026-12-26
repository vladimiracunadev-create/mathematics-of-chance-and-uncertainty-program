<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 36 — Orígenes históricos

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 254 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-254-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B35 Información y problemas inversos](../B35/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B37 Matemáticos de loterías →](../B37/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 36 — Orígenes históricos](../../assets/diagramas/bloques/B36.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque cuenta cómo nació y cómo se formalizó la idea de probabilidad. Pero no es un bloque de biografías. Es un bloque de preguntas. Cada nombre que aparece (Pascal, Fermat, Huygens, los Bernoulli, De Moivre, Bayes, Laplace, Markov, Borel, Kolmogórov) está aquí porque su trabajo responde a una pregunta concreta, y esa pregunta sigue viva en el resto del programa.

Piensa en cómo aprendes un idioma. Puedes memorizar la gramática, o puedes saber de dónde vienen las palabras. Lo segundo no te hace hablar mejor al día siguiente. Pero sí te explica por qué una regla es como es, y por qué a veces tiene excepciones. Con la probabilidad pasa lo mismo. Saber que el cálculo de esperanzas nació de repartir apuestas interrumpidas explica por qué la esperanza se parece tanto a un «reparto justo». Saber que la ley de los grandes números se demostró mucho antes de que existiera una definición moderna de probabilidad explica por qué hubo que volver atrás a ordenar los cimientos.

El bloque recorre cuatro grandes saltos de idea. El primero es **repartir con justicia** cuando un juego se interrumpe: de ahí salen el problema de los puntos, la correspondencia entre Pascal y Fermat y el tratado de Huygens. El segundo es **demostrar que la frecuencia se estabiliza**: es el territorio de Jacob Bernoulli y de su *Ars Conjectandi*, y también el de Daniel Bernoulli, que se preguntó si valorar una apuesta por su esperanza es siempre razonable. El tercero es **aproximar e invertir**: De Moivre y la curva normal, Bayes y Laplace con la llamada probabilidad inversa. El cuarto es **dar cimientos firmes**: Markov con la dependencia, Borel con la medida y Kolmogórov con los axiomas.

Entre esos saltos se cuelan cuatro temas de método. Uno es la historia de la evidencia, es decir, cómo se fue aceptando que se puede razonar con datos inciertos. Otro es el nacimiento de la estadística moderna. Otro es la historia del cálculo actuarial, que une probabilidad con seguros y pensiones. El último, y quizá el más importante para una persona que estudia con honestidad, es cómo se leen las fuentes: qué dicen los textos de época, qué añaden los relatos modernos y a quién se ha omitido en esas historias.

Una advertencia que se repetirá varias veces. Aquí no se afirman fechas, cifras ni atribuciones finas salvo las que son del todo conocidas, y aun esas se presentan como orden aproximado. Cualquier dato concreto que quieras citar en un trabajo debe verificarse con la fuente primaria y con una edición fiable. El programa prefiere decirte «esto hay que comprobarlo» a darte una anécdota bonita pero falsa.

Este documento es una guía de estudio. Explica con calma lo que se estudia, cómo se conecta y cómo se aprende. Los cálculos de los ejemplos se han comprobado con código, y los casos son ficticios o clásicos y aparecen siempre sin recomendaciones de apuesta. El bloque forma parte de un programa de aprendizaje e investigación, no de un servicio de juego.

Sobre el estado del trabajo: el temario de las veintidós clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí describe lo que se estudiará; no es una clase terminada ni ha tenido revisión humana independiente.

## Por qué está en ese lugar de la ruta

B36 depende de dos bloques: [B05](../B05/README.md), que trata de lógica y demostración, y [B16](../B16/README.md), que trata de probabilidad clásica. La razón de cada dependencia es clara.

De B05 necesitas la costumbre de distinguir entre lo que se **demuestra** y lo que se **acuerda** o se **cuenta como anécdota**. La historia está llena de afirmaciones que suenan a teorema y no lo son. Una frase como «Fermat resolvió el problema con combinatoria» es una afirmación sobre el pasado, no sobre las matemáticas. Para tratarla bien hay que saber qué evidencia la sostiene. Esa mirada crítica es la que se entrena en lógica.

De B16 necesitas el vocabulario técnico mínimo: espacio muestral, suceso, casos favorables entre casos posibles, esperanza, independencia. Sin eso, el problema de los puntos o la ley de los grandes números se quedan en cuentos. Con eso, se vuelven problemas que puedes resolver tú mismo y comparar con la solución histórica.

Hay otra razón de colocación. La historia aparece **después** de que ya sabes algo de probabilidad, y no antes, a propósito. Si empiezas por la historia, cada nombre es una etiqueta vacía. Si llegas con las herramientas, cada episodio te muestra por qué una herramienta que hoy parece obvia costó siglos. Verás, por ejemplo, que la noción de «probabilidad como número entre cero y uno» es mucho más reciente de lo que parece. Verás también que muchas objeciones que haces hoy sobre el azar ya se hicieron entonces.

Por último, el bloque sirve de mapa para lo que viene. La justificación del programa para este bloque es que la historia necesita contexto, fuentes y transición conceptual, no biografías duplicadas. Esa frase es una promesa de método: cada clase te dará el problema que se quería resolver, la herramienta que se inventó y las preguntas que quedaron abiertas. Así, cuando más adelante encuentres la inferencia bayesiana, las cadenas de Markov o la teoría de la medida, ya sabrás de qué problema salieron.

## Antes de empezar

No hace falta ser historiador ni matemático avanzado. Si has estudiado B05 y B16, tienes lo necesario. Aun así, conviene llevar al bloque tres hábitos.

El primero es **leer con dos lápices de colores**, uno para lo que es matemática comprobable y otro para lo que es relato. Cuando leas «Pascal descubrió», pregúntate: ¿qué texto de Pascal lo dice?, ¿quién lo cuenta?, ¿cuándo se escribió esa versión? A veces la respuesta es sencilla. A veces te hará dudar, y esa duda es parte del aprendizaje.

El segundo hábito es **resolver el problema antes de leer la solución histórica**. Cada clase plantea una situación concreta. Inténtala tú. Si llegas a un resultado distinto del clásico, no te desanimes: casi siempre es porque asumiste algo (por ejemplo, que las partidas son equiprobables) que ellos hicieron explícito de otra manera. Ese choque es la mejor lección del bloque.

El tercer hábito es **comprobar con Python**. Se usa como cuaderno de verificación, con fragmentos muy cortos. Aparecerán la clase `Fraction` para trabajar con fracciones exactas, la función `comb` para contar combinaciones y un generador de números pseudoaleatorios con semilla fija para que cualquiera pueda repetir la simulación y obtener lo mismo. No hace falta saber programar: basta con leer el resultado y compararlo con el tuyo.

También ayuda tener a mano una línea de tiempo en blanco y rellenarla poco a poco, solo con lo que verifiques. Una cronología con tres entradas bien comprobadas vale más que una con treinta de memoria. Dejar casillas vacías con la nota «pendiente de fuente primaria» es una forma honesta de estudiar historia.

Una última precisión sobre el tono. Hablaremos de juegos de azar porque son el origen histórico de la teoría, pero siempre como material de análisis. Nada de lo que verás es una estrategia para apostar. De hecho, una de las conclusiones más sólidas del bloque es la contraria: las matemáticas del azar explican por qué ninguna regla de apuesta convierte un juego desfavorable en favorable.

## Mapa del bloque

El bloque tiene veintidós clases en dos fases. La primera fase, de núcleo conceptual, presenta diez figuras o ideas centrales en orden aproximado de aparición: Pascal, Fermat, Huygens, Jacob Bernoulli, Daniel Bernoulli, Bayes, Laplace, De Moivre, Kolmogórov y la historia de la evidencia. La segunda fase, de profundización y transferencia, vuelve sobre problemas y transiciones: el problema de los puntos, la correspondencia entre Pascal y Fermat, el *Ars Conjectandi*, la aproximación normal, la probabilidad inversa, Markov, Borel, la estadística moderna, el cálculo actuarial, las voces omitidas, las fuentes de época y la cronología final.

El siguiente diagrama muestra cómo se encadenan las ideas. No es una línea de tiempo estricta, sino una cadena de dependencias conceptuales: qué idea necesita a cuál.

```mermaid
flowchart TD
  PU[Problema de los puntos] --> PF[Pascal y Fermat]
  PF --> HU[Huygens y la esperanza]
  HU --> JB[Jacob Bernoulli y los grandes números]
  HU --> DB[Daniel Bernoulli y la utilidad]
  JB --> DM[De Moivre y la normal]
  JB --> BA[Bayes y probabilidad inversa]
  BA --> LA[Laplace]
  DM --> LA
  LA --> ES[Estadística moderna]
  ES --> AC[Cálculo actuarial]
  JB --> MK[Markov y dependencia]
  LA --> BO[Borel y medida]
  MK --> KO[Kolmogórov y axiomas]
  BO --> KO
  FU[Fuentes y voces omitidas] -.-> PF
  FU -.-> KO
```

Lee el diagrama de arriba abajo. Del problema de los puntos nace la esperanza. De la esperanza nacen dos líneas: la de las frecuencias, con Jacob Bernoulli, y la de la utilidad, con Daniel Bernoulli. De las frecuencias salen la aproximación normal y la inferencia inversa, que confluyen en Laplace y de ahí en la estadística y el cálculo actuarial. La otra gran rama termina en Kolmogórov, que recoge la dependencia de Markov y la medida de Borel. Las líneas punteadas con «Fuentes y voces omitidas» indican que el trabajo crítico con las fuentes atraviesa todo el bloque.

La primera figura resume lo mismo en cuatro saltos de idea. Cada recuadro lleva la pregunta que lo impulsa. Los siglos están dados solo como orden aproximado, y la nota inferior recuerda que una cronología es una hipótesis de trabajo.

![Cuatro saltos de idea: de repartir una apuesta a medir el azar](../../assets/diagrams/B36/01-linea-de-hitos.svg)

Fíjate en que los recuadros se solapan. Nadie dejó de pensar en el reparto justo cuando alguien demostró un teorema sobre frecuencias. La historia de las ideas no avanza por escalones limpios; avanza por capas que conviven. Por eso el bloque usa fases y dependencias, no un calendario.

La segunda figura baja a un caso concreto: el problema de los puntos con una partida ficticia en la que a un jugador le faltan dos victorias y a otro, tres. Es un caso pequeño, pero contiene la idea de fondo del bloque: para repartir con justicia hay que contar los futuros posibles, no mirar solo el pasado.

![El problema de los puntos: once de dieciséis secuencias favorecen a A](../../assets/diagrams/B36/02-problema-de-los-puntos.svg)

Las barras cuentan cuántas de las dieciséis secuencias de cuatro partidas dan a A cero, una, dos, tres o cuatro victorias. Las tres barras verdes (dos, tres y cuatro victorias) suman once. Las otras dos, grises, suman cinco. Por eso la parte que corresponde a A es once dieciseisavos. Volveremos a este cálculo, paso a paso, en el primer ejemplo guiado.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B36-C01 — Pascal](B36-C01.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C03 — Fermat](B36-C03.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C05 — Huygens](B36-C05.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C07 — Jacob Bernoulli](B36-C07.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C09 — Daniel Bernoulli](B36-C09.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C11 — Bayes](B36-C11.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C13 — Laplace](B36-C13.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C15 — De Moivre](B36-C15.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C17 — Kolmogórov](B36-C17.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C19 — Historia de la evidencia](B36-C19.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C21 — El problema de los puntos](B36-C21.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C22 — Correspondencia Pascal-Fermat y contexto](B36-C22.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C23 — Ars Conjectandi y límites históricos](B36-C23.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C24 — De Moivre y aproximación normal](B36-C24.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C25 — Laplace y probabilidad inversa](B36-C25.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C26 — Markov y dependencia](B36-C26.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C27 — Borel y teoría de la medida](B36-C27.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C28 — Nacimiento de estadística moderna](B36-C28.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C29 — Historia del cálculo actuarial](B36-C29.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C30 — Mujeres e investigadores omitidos en historiografías](B36-C30.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C31 — Fuentes de época frente a relatos modernos](B36-C31.md) | 📝 ficha (por desarrollar) | B05, B16 |
| [B36-C32 — Cronología de formalización del azar](B36-C32.md) | 📝 ficha (por desarrollar) | B05, B16 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue un guion fijo: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases conecta. Las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

### B36-C01 — Pascal

La pregunta de esta clase es qué aportó Pascal al nacimiento del cálculo de probabilidades y cómo separamos su aporte del mito. La idea central es que Pascal, a través de su intercambio de cartas con Fermat, ayudó a fijar una manera de razonar: no se reparte según lo ocurrido, sino según lo que podría ocurrir a partir de ahí. Esa manera de pensar es el germen de la esperanza matemática.

Un ejemplo breve: dos jugadores ficticios dejan una partida a medias, uno con ventaja. Quien razona «cada uno se lleva lo que ya ganó» mira solo el pasado. Quien razona como Pascal pregunta cuántos desenlaces posibles quedan y cuántos favorecen a cada uno. La clase estudia además el famoso triángulo de números que lleva su nombre, que ya existía en otras culturas, y plantea cómo se atribuyen los descubrimientos.

Lo que más cuesta es no convertir a Pascal en un héroe solitario. Su papel es real, pero se entiende mejor dentro de una conversación con otros. Conecta con Fermat, que es su interlocutor natural, y con El problema de los puntos, donde se aplica el método.

### B36-C03 — Fermat

La pregunta aquí es cómo resolvía Fermat los problemas de azar y en qué se parecía o se diferenciaba su método del de Pascal. La idea central es la **enumeración de casos igualmente posibles**: se listan todos los resultados que podrían darse, se cuentan los favorables y se toma el cociente. Es la probabilidad clásica, la que ya conoces de B16, vista en su momento de nacimiento.

Un ejemplo breve: para saber qué parte de un bote se lleva un jugador al quedarse corta la partida, se imaginan todas las partidas restantes posibles, aunque algunas no se jugarían de verdad, y se cuentan. Ese truco de completar casos ficticios para contar mejor es muy fértil y reaparece en muchos problemas.

Lo que suele costar es entender por qué se permite «jugar partidas que no se jugarían». La respuesta es que se trata de un recurso para contar con casos igual de probables, no de una predicción de lo que ocurriría. La clase conecta con Pascal, con la combinatoria de B16 y, más adelante, con la distribución binomial que usa De Moivre.

### B36-C05 — Huygens

La pregunta de la clase es cómo se convirtió el razonamiento por casos en un pequeño tratado ordenado. La idea central es el **valor de una expectativa**: lo que vale hoy una situación incierta es una suerte de promedio ponderado de lo que podría pasar. Huygens organizó esos razonamientos en un texto que se difundió ampliamente y sirvió de manual durante mucho tiempo.

Un ejemplo breve: una situación en la que con probabilidad un medio se recibe 3 y con probabilidad un medio se recibe 7 vale 5 en promedio, porque un medio por 3 más un medio por 7 da 5. Ese cinco es el «valor justo» en el sentido de reparto, no una garantía de lo que ocurrirá en una sola vez.

Lo que cuesta es distinguir «valor esperado» de «lo que espero que ocurra». Puede que el valor esperado no sea un resultado posible: el promedio de un dado es tres y medio y nadie lo obtiene en una tirada. Conecta con Pascal y Fermat, con Jacob Bernoulli, que examina qué pasa al repetir, y con Daniel Bernoulli, que cuestiona si el promedio basta.

### B36-C07 — Jacob Bernoulli

La pregunta es por qué la frecuencia de un suceso se acerca a su probabilidad y con qué garantía. La idea central es la **ley de los grandes números**, en su forma más antigua: al repetir muchas veces un experimento con probabilidad fija, la frecuencia relativa queda cerca de la probabilidad con una certeza que crece con el número de repeticiones. Aparece en el *Ars Conjectandi*, obra publicada después de la muerte del autor.

Un ejemplo breve: lanzar una moneda justa diez veces da una frecuencia de caras que puede alejarse mucho de un medio. Con mil lanzamientos, es casi seguro que la frecuencia esté a menos de cinco centésimas de un medio. La clase estudia qué significa «casi seguro» y qué no dice el teorema.

Lo que más cuesta es evitar la versión popular: no dice que las caras «se compensen» después de una racha. Dice que la proporción se estabiliza, no que la suma de diferencias se corrija. Conecta con el *Ars Conjectandi* de la clase 23, con De Moivre, que mejora la precisión, y con los grandes números de bloques posteriores.

### B36-C09 — Daniel Bernoulli

La pregunta de esta clase es si el valor esperado es un buen criterio para decidir cuánto vale una apuesta. La idea central es que el **valor subjetivo** de una ganancia no crece linealmente con la cantidad: cien unidades más importan mucho a quien tiene poco y poco a quien tiene mucho. Daniel Bernoulli propuso medir ese valor con una función que crece cada vez más despacio, a menudo ilustrada con el logaritmo.

Un ejemplo breve: alguien con una riqueza de 100 acepta o rechaza una apuesta justa de ganar o perder 50 con igual probabilidad. El valor esperado en dinero es cero, pero con una utilidad logarítmica el resultado esperado baja, y la apuesta resulta poco atractiva. Es la raíz de la aversión al riesgo en economía.

Lo que cuesta es no confundir «es matemáticamente correcto» con «es la única manera de decidir». El logaritmo es una elección de modelo, no un hecho de la naturaleza. Conecta con Huygens, con el cálculo actuarial y con bloques posteriores de decisión bajo incertidumbre.

### B36-C11 — Bayes

La pregunta de la clase es cómo cambiar una creencia cuando llegan datos nuevos. La idea central es la **probabilidad inversa**: conociendo con qué frecuencia una causa produce un efecto, queremos saber qué probabilidad tiene la causa dado el efecto observado. La fórmula que hoy lleva su nombre ordena ese cálculo.

Un ejemplo breve y ficticio: una prueba detecta una condición rara con ciertas tasas de acierto y de falsa alarma. La probabilidad de tener la condición tras un resultado positivo es mucho menor de lo que sugiere la sensibilidad de la prueba, porque la condición es poco frecuente. La clase muestra el cálculo exacto con fracciones.

Lo que más cuesta es confundir «la probabilidad del resultado dada la causa» con «la probabilidad de la causa dado el resultado». Parecen lo mismo y no lo son. Conecta con Laplace, que generalizó y usó el método, con la historia de la evidencia y con los bloques de inferencia bayesiana.

### B36-C13 — Laplace

La pregunta es cómo usar la probabilidad para aprender del mundo, no solo para analizar juegos. La idea central es que Laplace dio al razonamiento inverso una formulación general y lo aplicó a problemas de ciencia y de población. Entre sus resultados se recuerda la llamada regla de sucesión: si en diez ensayos hubo siete éxitos, una estimación sencilla del siguiente es ocho doceavos, o sea dos tercios.

Un ejemplo breve: tras cinco ensayos sin ningún éxito, la regla da una probabilidad de un séptimo para el siguiente, no cero. La idea es que la ausencia de éxitos en pocos ensayos no demuestra imposibilidad. La clase discute los supuestos de esa regla, que a veces se aplican sin cuidado.

Lo que cuesta es notar cuánto dependen estos resultados del punto de partida elegido. Conecta con Bayes, con De Moivre, con la estadística moderna y con el debate entre escuelas de inferencia que se estudia más adelante.

### B36-C15 — De Moivre

La pregunta de la clase es cómo calcular probabilidades de muchos lanzamientos sin sumar cientos de términos. La idea central es una **aproximación**: la distribución binomial, cuando el número de ensayos es grande, se parece mucho a una curva en forma de campana, la normal. Esa aproximación es uno de los primeros resultados del tipo «teorema central del límite».

Un ejemplo breve: la probabilidad de que en cien lanzamientos de una moneda justa el número de caras esté entre cuarenta y cinco y cincuenta y cinco es 0,7287 de forma exacta. La aproximación normal con la corrección adecuada da 0,7287 también. Sin la corrección da 0,6827, bastante peor.

Lo que más cuesta es entender qué se aproxima a qué y por qué la corrección de continuidad importa. Conecta con Jacob Bernoulli, porque mejora su cota, con Laplace y con los bloques de distribuciones y límite central.

### B36-C17 — Kolmogórov

La pregunta es sobre qué reglas básicas descansa toda la teoría de probabilidad. La idea central es que Kolmogórov, en el siglo veinte, propuso una **axiomatización**: la probabilidad es una medida sobre un espacio de sucesos, no negativa, aditiva y de total uno. Con eso se unificaron enfoques que antes convivían sin acuerdo.

Un ejemplo breve: en un dado equilibrado, las probabilidades de las seis caras suman uno y la de «salir par» es la suma de las de las tres caras pares. Eso es aditividad. La clase muestra que, con solo esas reglas, se deducen las demás propiedades conocidas.

Lo que cuesta es ver que los axiomas no dicen **qué significa** la probabilidad, solo cómo se calcula con ella. La interpretación (frecuencia, creencia) queda fuera. Conecta con Borel y la medida, con Markov y con todos los bloques formales posteriores.

### B36-C19 — Historia de la evidencia

La pregunta aquí es cómo llegamos a aceptar que se puede razonar con rigor sobre lo incierto. La idea central es que la noción de evidencia, de peso de una prueba o de grado de confianza, existía mucho antes del cálculo de probabilidades, en el derecho, la medicina y la vida cotidiana. La clase sigue cómo esos usos se fueron cruzando con las matemáticas.

Un ejemplo breve: en un caso ficticio hay tres testimonios, de fiabilidad distinta, que coinciden. La pregunta no es solo cuántos son, sino si son independientes. Dos testigos que se copiaron valen casi como uno. La clase usa casos así para distinguir cantidad de evidencia y calidad de evidencia.

Lo que cuesta es no proyectar al pasado conceptos actuales. Los antiguos tenían categorías propias de «probable» que no equivalen a un número entre cero y uno. Conecta con Bayes, con Laplace y con la lectura de fuentes de época.

### B36-C21 — El problema de los puntos

La pregunta es cómo repartir una apuesta cuando el juego se interrumpe antes de acabar. La idea central es dividir el bote según la **probabilidad que cada jugador tenía de ganar** en ese momento, calculada sobre las partidas restantes. Es el problema fundacional del bloque.

Un ejemplo breve: a un jugador le faltan dos victorias y a otro tres, con partidas equiprobables. Como mucho harán falta cuatro partidas más. De las dieciséis secuencias posibles, once dan la meta al primero y cinco al segundo. Con un bote ficticio de 64, el reparto es 44 y 20.

Lo que cuesta es que el reparto «proporcional a lo ganado» parece justo y no lo es. La clase compara varias soluciones propuestas en distintas épocas y las evalúa con un criterio explícito. Conecta con Pascal, Fermat y con la correspondencia de la clase siguiente.

### B36-C22 — Correspondencia Pascal-Fermat y contexto

La pregunta es qué dicen realmente las cartas y qué se suele contar sobre ellas. La idea central es separar el **texto de época** de los **relatos posteriores**. Las cartas muestran dos métodos distintos que llegan a resultados compatibles: uno por enumeración de casos y otro por razonamiento recursivo desde los estados finales.

Un ejemplo breve: el reparto del ejemplo anterior se obtiene con ambos métodos. Con el recursivo se va de atrás hacia delante: si a uno le falta una partida y al otro dos, el primero tiene tres cuartos; con eso se calcula el estado anterior. El resultado, once dieciseisavos, coincide con el de contar secuencias.

Lo que cuesta es leer los textos sin imponerles notación moderna. La clase enseña a anotar qué es del autor y qué es tu traducción. Conecta con Pascal, con Fermat y con las clases de fuentes de época.

### B36-C23 — Ars Conjectandi y límites históricos

La pregunta es qué demuestra exactamente el teorema de Jacob Bernoulli y qué no. La idea central es que su resultado asegura que, para cualquier margen de error y cualquier nivel de certeza, existe un número de ensayos suficiente. Pero la cota que obtuvo es muy pesimista: pide muchos más ensayos de los que hacen falta en la práctica.

Un ejemplo breve: con una moneda justa y un margen de cinco centésimas, con cien lanzamientos la probabilidad de estar dentro es 0,7287, y con mil es 0,9986. Las cotas históricas exigían números mucho mayores. La clase compara cómo se fue afinando la precisión con herramientas posteriores.

Lo que cuesta es entender que «existe un número suficiente» no dice cuál es. Y que el uso del teorema para inferir probabilidades desconocidas a partir de frecuencias es una lectura distinta, y más delicada, que la de calcular frecuencias a partir de probabilidades conocidas. Conecta con Jacob Bernoulli, De Moivre y Laplace.

### B36-C24 — De Moivre y aproximación normal

La pregunta es cómo se aproximan las probabilidades binomiales y con qué error. La idea central es que la aproximación mejora cuando crece el número de ensayos y cuando la probabilidad de éxito no es extrema. Además, usar un medio de ajuste, la corrección de continuidad, reduce el error de manera apreciable.

Un ejemplo breve: la probabilidad exacta de sesenta o más caras en cien lanzamientos es 0,0284. La aproximación normal con corrección da 0,0287; la diferencia es de unas pocas milésimas. La clase muestra cómo se estima el error y cuándo la aproximación falla, por ejemplo con probabilidades muy pequeñas.

Lo que cuesta es recordar qué se estandariza y con qué desviación. Conecta con De Moivre, con Jacob Bernoulli y con el teorema central del límite de bloques posteriores.

### B36-C25 — Laplace y probabilidad inversa

La pregunta es qué supuestos esconde el razonamiento inverso. La idea central es que, para pasar de datos a causas, hace falta una **probabilidad inicial** sobre las causas. Laplace la tomaba uniforme cuando no sabía nada, lo cual es una elección y no un hecho. La clase muestra cómo cambia la respuesta al cambiar esa elección.

Un ejemplo breve: con siete éxitos en diez ensayos y partida uniforme, la estimación sencilla del siguiente es dos tercios. Con otra partida más cargada hacia valores bajos sería menor. Y con muchos más datos, ambas estimaciones se acercan, porque los datos terminan pesando más que la partida.

Lo que cuesta es aceptar que «no saber nada» no tiene una única traducción matemática. Conecta con Bayes, Laplace y los bloques de inferencia bayesiana y frecuentista.

### B36-C26 — Markov y dependencia

La pregunta es qué ocurre cuando los sucesos no son independientes. La idea central es la **propiedad de Markov**: el futuro depende del presente, pero no de cómo se llegó a él. Con esa sola restricción se pueden modelar secuencias de estados con probabilidades de transición.

Un ejemplo breve y ficticio: el tiempo tiene dos estados, seco y lluvioso. Si hoy está seco, mañana lo estará con probabilidad 0,9; si hoy llueve, mañana estará seco con probabilidad 0,5. A largo plazo, el sistema pasa seco cinco de cada seis días, sin importar el punto de partida.

Lo que cuesta es distinguir dependencia de dependencia completa del pasado: la propiedad de Markov es una simplificación. Conecta con Jacob Bernoulli, porque la ley de los grandes números se extiende a estos casos, y con bloques de procesos estocásticos.

### B36-C27 — Borel y teoría de la medida

La pregunta es cómo dar sentido a probabilidades en espacios infinitos. La idea central es que la teoría de la medida ofrece un lenguaje para asignar «tamaño» a conjuntos complicados. Con ella, la probabilidad de un suceso es la medida del conjunto de resultados que lo componen.

Un ejemplo breve: la suma de un medio, un cuarto, un octavo y así hasta veinte términos da 1048575 sobre 1048576, tan cerca de uno como se quiera si se añaden términos. Ese tipo de sumas infinitas es el que hace falta para hablar de infinitas tiradas.

Lo que cuesta es la abstracción: hay conjuntos a los que no se puede asignar medida de manera coherente, y por eso se restringe la familia de sucesos. Conecta con Kolmogórov y con los bloques de análisis y de probabilidad avanzada.

### B36-C28 — Nacimiento de estadística moderna

La pregunta es cómo pasó el razonamiento sobre azar de los juegos a los datos reales de poblaciones, cosechas y mediciones. La idea central es que la estadística moderna junta tres cosas: recoger datos de forma ordenada, resumirlos con medidas y gráficos, y razonar con modelos de probabilidad sobre lo que no se observó.

Un ejemplo breve: dos mediciones de la misma cantidad rara vez coinciden. Aceptar que las diferencias son un error aleatorio y promediar es una decisión de modelo con consecuencias. La clase estudia cómo se llegó a esa práctica y qué problemas resolvió.

Lo que cuesta es no reducir el nacimiento de la estadística a un solo nombre o a una sola fecha. Conecta con Laplace, con el cálculo actuarial y con los bloques de inferencia.

### B36-C29 — Historia del cálculo actuarial

La pregunta es cómo se usó la probabilidad para valorar seguros, rentas y pensiones. La idea central es que el cálculo actuarial combina **tablas de supervivencia** con **valor del dinero en el tiempo**. Con ellas se calcula cuánto debe costar, en promedio, cubrir un riesgo.

Un ejemplo breve y ficticio: de 800 personas vivas a los cuarenta, quedan 500 a los sesenta; la probabilidad de sobrevivir en ese tramo es 0,625. Si una póliza de un año paga 1000 con probabilidad 0,02, su prima pura es 20, o unos 19,05 si se descuenta a un cinco por ciento. Los datos son inventados con fines didácticos.

Lo que cuesta es no confundir la prima pura con el precio final, que incluye costes y márgenes. Conecta con Daniel Bernoulli, con la estadística moderna y con los bloques de seguros y finanzas.

### B36-C30 — Mujeres e investigadores omitidos en historiografías

La pregunta es quién falta en los relatos habituales y por qué. La idea central es que muchas historias de la ciencia se escribieron con criterios que dejaron fuera a mujeres, a calculadores y calculadoras, a observadores locales y a tradiciones no europeas. Detectar esas ausencias es parte del rigor.

Un ejemplo breve de método, no de dato: ante un relato que menciona solo tres nombres, puedes preguntar quién recogió los datos, quién hizo los cálculos y quién los difundió. Si no aparecen, no concluyas que no existieron; concluye que las fuentes consultadas no los registran. Alguien como Florence Nightingale, conocida por el uso de gráficos estadísticos, ilustra cómo la contribución a la estadística puede venir de fuera del círculo académico, aunque cada detalle de su obra debe verificarse en fuente primaria.

Lo que cuesta es corregir sin inventar. La clase enseña a señalar lagunas sin atribuir hallazgos sin evidencia. Conecta con las fuentes de época y con la historia de la evidencia.

### B36-C31 — Fuentes de época frente a relatos modernos

La pregunta es cómo distinguir lo que dice un texto antiguo de lo que dicen quienes lo resumen. La idea central es una jerarquía de fuentes: primaria (el texto original o su edición crítica), secundaria (estudios de especialistas) y terciaria (manuales y divulgación). Cada nivel añade interpretación.

Un ejemplo breve: una frase célebre atribuida a un autor puede no estar en ninguna obra suya. La clase propone un protocolo: buscar la cita en la edición, anotar versión y traducción, y rotular como «consulta en línea no verificada» lo que no hayas podido contrastar.

Lo que cuesta es resistir las anécdotas redondas. Conecta con todas las clases anteriores y con la cronología final.

### B36-C32 — Cronología de formalización del azar

La pregunta es en qué orden y con qué dependencias se fueron fijando las ideas del azar. La idea central es construir una cronología **con grados de certeza**: cada entrada lleva su fuente y una nota de confianza. Así queda claro qué es sólido y qué es hipótesis.

Un ejemplo breve: en lugar de escribir «en tal año se inventó la probabilidad», se escriben entradas como «el problema de los puntos se discute en el siglo diecisiete (fuente primaria: cartas; verificación pendiente)». La cronología final integra esas entradas con las dependencias del mapa.

Lo que cuesta es renunciar a una línea limpia. Conecta con todo el bloque y sirve de ejercicio de cierre.

## Conceptos clave paso a paso

### Probabilidad como reparto justo

Empecemos por la idea que dio origen a todo. Imagina que dos personas juegan una serie de partidas ficticias y deciden que el primero en ganar cierto número se lleva un bote. Si algo interrumpe el juego, ¿cómo se reparte el bote? Hay respuestas tentadoras. Una es dividir por mitades. Otra es dividir en proporción a lo ganado hasta ese momento. Ambas ignoran algo importante: **lo que falta**.

La respuesta que se impuso razona sobre el futuro. Se pregunta qué probabilidad tenía cada jugador de ganar si el juego hubiera continuado. El bote se reparte en esa proporción. Fíjate en lo que cambia: la justicia deja de depender de un hecho pasado y pasa a depender de un cálculo sobre posibilidades. Ese giro es lo que convierte un problema de reparto en un problema de probabilidad.

La analogía útil es la de dividir una herencia con una cláusula condicional. No se reparte por lo que cada heredero ha cobrado hasta hoy, sino por lo que le correspondería según cómo se resuelvan las condiciones pendientes. El límite de la analogía es que aquí las condiciones se resuelven por azar y el cálculo asume que cada partida es igual de probable para ambos.

### Esperanza: el promedio ponderado

La esperanza, o valor esperado, es el promedio de los resultados posibles ponderado por sus probabilidades. Si un resultado vale tres con probabilidad un medio y siete con probabilidad un medio, el valor esperado es un medio por tres más un medio por siete, es decir cinco. Cada símbolo tiene un sentido simple: se multiplica el valor de cada resultado por su probabilidad y se suman todos los productos.

Hay dos lecturas de la esperanza. La primera es la del **reparto**: es lo que una persona razonable pagaría hoy por entrar en una situación incierta si el juego se repitiera de manera justa. La segunda es la del **largo plazo**: es el promedio al que tiende lo que se obtiene al repetir muchas veces. La conexión entre ambas es precisamente la ley de los grandes números, de la que hablaremos pronto.

El error típico es creer que la esperanza es un resultado posible o el más probable. El promedio de un dado es tres y medio, y no existe una cara con ese valor. La esperanza describe un centro de gravedad, no un desenlace.

### Frecuencia y probabilidad

Una probabilidad es un número que cuantifica la incertidumbre. Una frecuencia relativa es lo que realmente se observa: veces que ocurrió algo dividido por veces que se intentó. ¿Qué relación hay? La ley de los grandes números dice que, si la probabilidad es fija y los ensayos son independientes, la frecuencia se acerca a la probabilidad conforme aumentan los ensayos.

Este resultado es, a la vez, una **garantía** y una **advertencia**. Garantiza que el promedio de muchos ensayos es estable. Advierte de que con pocos ensayos la frecuencia puede alejarse mucho. Con diez lanzamientos de una moneda justa, la probabilidad de que la frecuencia quede a menos de cinco centésimas de un medio, es decir, exactamente cinco caras, es solo 0,2461. Con cien sube a 0,7287 y con mil llega a 0,9986.

El límite conceptual es que el teorema no dice que la naturaleza «corrija» rachas pasadas. No existe memoria. Lo que ocurre es que, al acumular muchos ensayos nuevos, las primeras desviaciones pesan cada vez menos en el promedio. Es un efecto de dilución, no de compensación.

### Utilidad frente a valor esperado

Daniel Bernoulli observó que el valor de una ganancia no es lineal. Cien unidades extra pesan más para quien tiene diez que para quien tiene diez mil. Para modelarlo se usa una función de utilidad que crece cada vez más despacio. Con una utilidad logarítmica, una apuesta justa en dinero deja de ser neutral: pierde atractivo porque la pérdida pesa más que la ganancia equivalente.

Este concepto separa dos preguntas. Una es la **matemática**: ¿cuál es el valor esperado del dinero? La otra es la **de decisión**: ¿cuál es el valor esperado de lo que me importa? Pueden dar respuestas distintas. La historia muestra que muchas «paradojas» se disuelven al distinguirlas.

Un límite honesto: la utilidad logarítmica es un modelo sencillo y elegante, pero no describe a todas las personas ni a todas las situaciones. Es una herramienta, no una ley.

### Probabilidad inversa

La probabilidad directa va de la causa al efecto: si sé que la moneda es justa, ¿qué probabilidad hay de tres caras seguidas? La probabilidad inversa va del efecto a la causa: si observé tres caras seguidas, ¿qué probabilidad hay de que la moneda sea justa? La segunda pregunta es mucho más natural en la vida real, porque casi siempre conocemos los datos y desconocemos las causas.

Para responderla hace falta algo más que la verosimilitud de los datos. Hace falta una probabilidad inicial para cada causa posible. Bayes y Laplace mostraron cómo combinar ambas. La fórmula multiplica la probabilidad inicial por la verosimilitud y normaliza para que todo sume uno.

El gran error de lectura es intercambiar los dos sentidos. «La prueba acierta el noventa por ciento de las veces entre quienes tienen la condición» no es lo mismo que «el noventa por ciento de quienes dan positivo tienen la condición». La diferencia la marca lo frecuente que sea la condición en la población. Lo comprobaremos con números en los ejemplos.

### Aproximación normal

Calcular una probabilidad binomial exacta con cien o mil ensayos exige sumar muchos términos. De Moivre mostró que, para muchos ensayos, esa suma se parece al área bajo una curva con forma de campana. Esa curva depende de dos números: el centro, que es el promedio, y la dispersión, que es la desviación típica.

En el caso de cien lanzamientos de moneda justa, el promedio de caras es cincuenta y la desviación típica es cinco. Estandarizar significa restar el promedio y dividir por la desviación típica, para medir cuántas «desviaciones» se está del centro. Con esa medida basta una sola tabla o función para todos los casos.

El detalle fino es la **corrección de continuidad**. La binomial toma valores enteros y la normal es continua. Para incluir el valor cuarenta y cinco hay que empezar en cuarenta y cuatro y medio. Olvidar ese medio empeora la aproximación, como veremos en un ejemplo.

### Dependencia: la memoria de un paso

Muchos fenómenos no son una sucesión de ensayos independientes. El tiempo de hoy influye en el de mañana. Markov propuso el caso más simple de dependencia: el futuro depende del presente y de nada más del pasado. Se describe con una tabla de probabilidades de pasar de un estado a otro.

Lo interesante es que, aun con dependencia, aparece un comportamiento estable a largo plazo. Si el sistema puede ir de cualquier estado a cualquier otro, la proporción de tiempo en cada estado se acerca a un valor fijo, sin importar de dónde se partió. Eso extiende la intuición de los grandes números a sucesiones dependientes.

El límite: la propiedad de Markov es una hipótesis. Muchos procesos reales tienen memoria más larga, y entonces el modelo simple da respuestas engañosas.

### Medida y axiomas

Para tratar infinitos resultados posibles, como infinitas tiradas, hace falta un lenguaje más sólido que contar casos. La teoría de la medida asigna «tamaño» a conjuntos de manera coherente. Kolmogórov observó que una probabilidad es una medida cuyo total es uno. De ahí salen tres reglas: la probabilidad nunca es negativa, el total es uno y, para sucesos incompatibles, la probabilidad de la unión es la suma de probabilidades.

Esas reglas no dicen qué es la probabilidad en el mundo. Dicen cómo se calcula con ella sin contradecirse. Es una separación valiosa: permite que personas con interpretaciones distintas (frecuencia, creencia) usen las mismas matemáticas.

### Cómo se lee una fuente de época

El último concepto es de método. Una fuente primaria es el texto original o su edición crítica. Una secundaria es el estudio que la analiza. Una terciaria es el manual que resume a ambas. Entre un nivel y otro se acumulan simplificaciones.

El protocolo de lectura tiene cuatro preguntas. ¿Qué dice exactamente el texto? ¿Qué problema quería resolver el autor? ¿Qué aporta el relato moderno que el texto no dice? ¿Qué evidencia permitiría comprobar la afirmación? Responderlas evita el error más común de la divulgación: atribuir a una persona del pasado ideas formuladas con herramientas que aún no existían.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Los casos son ficticios o clásicos, con fines de análisis. Ninguno es una recomendación de apuesta. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: el problema de los puntos, con dos métodos

Dos jugadores, A y B, apuestan un bote ficticio de 64. Gana quien primero consiga cierto número de victorias. El juego se interrumpe cuando a A le faltan 2 victorias y a B le faltan 3. Cada partida es igual de probable para ambos.

**Método de enumeración.** Como máximo harán falta 2 + 3 − 1 = 4 partidas más. Imaginamos que se juegan las cuatro, aunque a veces no hiciera falta. Hay 2 elevado a 4, o sea 16 secuencias igual de probables. A completa su meta si gana al menos 2 de las 4. Las secuencias con exactamente 2 victorias son 6, con 3 son 4 y con 4 es 1. Suman 11. La probabilidad de A es 11/16 y la de B es 5/16.

**Método recursivo.** Sea P(a, b) la probabilidad de que gane A cuando le faltan a victorias y a B le faltan b. Si a es 0, A ya ganó y vale 1. Si b es 0, vale 0. En otro caso, la próxima partida la gana A o B con probabilidad un medio, así que P(a, b) es la media de P(a − 1, b) y P(a, b − 1). Con eso: P(1, 2) es 3/4, y P(2, 3) sale 11/16. Coincide con el método anterior.

**Reparto.** Un bote de 64 se divide en 64 por 11/16, que es 44, para A, y 20 para B. Frente al reparto «por lo ganado», este tiene en cuenta que A está más cerca de la meta. La comprobación en Python con fracciones exactas da exactamente 11/16 y 44 y 20.

```python
from fractions import Fraction as F
from functools import lru_cache
@lru_cache(None)
def p(a, b):
    if a == 0: return F(1)
    if b == 0: return F(0)
    return (p(a-1, b) + p(a, b-1)) / 2
print(p(2, 3), 64 * p(2, 3), 64 * (1 - p(2, 3)))
```

### Ejemplo 2: la frecuencia se estabiliza, pero con ritmo propio

Queremos la probabilidad de que la frecuencia de caras de una moneda justa quede a no más de 0,05 de un medio, según el número de lanzamientos.

Con n = 10 solo vale exactamente 5 caras, cuya probabilidad es 252 entre 1024, o 0,2461. Con n = 100 valen de 45 a 55 caras, y la suma de probabilidades binomiales da 0,7287. Con n = 1000 valen de 450 a 550 caras y da 0,9986. Con n = 10000 el valor es prácticamente 1.

Una simulación con semilla fija ilustra el efecto, aunque no lo demuestra. En una corrida concreta con semilla 1 se obtuvieron 6 caras en 10 lanzamientos (frecuencia 0,6), 47 en 100 (0,47), 473 en 1000 (0,473) y 5023 en 10000 (0,5023). Nota que en 1000 lanzamientos la diferencia absoluta con lo esperado, 27, es mayor que en 10, que es 1, pero la frecuencia está más cerca. Eso es lo que dice el teorema: se estabiliza la proporción, no la diferencia absoluta.

```python
import random
from math import comb
print(comb(10,5)/2**10, sum(comb(100,k) for k in range(45,56))/2**100)
random.seed(1); c = 0
for n in range(1, 10001):
    c += random.random() < 0.5
    if n in (10, 100, 1000, 10000): print(n, c, c/n)
```

### Ejemplo 3: De Moivre, con y sin corrección de continuidad

Se lanza 100 veces una moneda justa. El número de caras tiene promedio 50 y desviación típica 5 (la raíz de 100 por un medio por un medio es 5). Queremos la probabilidad de obtener entre 45 y 55 caras.

El valor exacto, sumando probabilidades binomiales, es 0,7287. Con la aproximación normal sin corrección se calcula el área entre 45 y 55: los extremos estandarizados son menos uno y uno, y el área entre ellos es 0,6827. Con la corrección se toma de 44,5 a 55,5, que estandarizados son menos 1,1 y 1,1, y el área es 0,7287. El error baja de casi cinco centésimas a menos de una diezmilésima.

Segundo caso: probabilidad de 60 o más caras. El valor exacto es 0,0284. La normal con corrección parte de 59,5, que estandarizado es 1,9, y da 0,0287. Es una buena aproximación. Fíjate en que la cola tiene un valor pequeño, y ahí es donde más importa afinar.

```python
from math import comb, erf, sqrt
Phi = lambda x: 0.5*(1+erf(x/sqrt(2)))
print(sum(comb(100,k) for k in range(45,56))/2**100,
      Phi(1)-Phi(-1), Phi(1.1)-Phi(-1.1))
print(sum(comb(100,k) for k in range(60,101))/2**100, 1-Phi(1.9))
```

### Ejemplo 4: probabilidad inversa con una prueba ficticia

En una población ficticia, 1 de cada 100 personas tiene cierta condición. Una prueba da positivo en el 90 % de quienes la tienen, y en el 5 % de quienes no la tienen. ¿Qué probabilidad hay de tener la condición si se da positivo?

Imagina 10000 personas. Tienen la condición 100, y de ellas dan positivo 90. No la tienen 9900, y de ellas dan positivo 495 (el cinco por ciento). Los positivos son 90 + 495 = 585. De ellos, 90 la tienen. La proporción es 90/585, que simplificada es 2/13, o 0,1538.

La intuición ingenua dice «noventa por ciento» porque confunde sensibilidad con valor predictivo. El peso lo pone la rareza de la condición: hay tantos falsos positivos de la mayoría sana que diluyen a los verdaderos.

Para ligarlo con Laplace: tras 10 ensayos con 7 éxitos, la regla de sucesión da (7 + 1) entre (10 + 2), o sea 2/3. Con 5 ensayos y ningún éxito da 1/7. Ambas cuentas son exactas con fracciones, y ambas dependen del supuesto de partida uniforme.

```python
from fractions import Fraction as F
pr, se, fp = F(1,100), F(9,10), F(5,100)
print(pr*se / (pr*se + (1-pr)*fp), F(7+1,10+2), F(0+1,5+2))
```

### Ejemplo 5: utilidad logarítmica y una apuesta justa

Una persona ficticia tiene una riqueza de 100. Se le ofrece una apuesta justa: con probabilidad un medio gana 50 y con probabilidad un medio pierde 50. El valor esperado en dinero es cero, así que en dinero la apuesta es neutral.

Con utilidad logarítmica, la utilidad de no apostar es el logaritmo natural de 100, que vale 4,6052. La utilidad esperada de apostar es un medio por el logaritmo de 150 más un medio por el logaritmo de 50, que da 4,4613. Es menor. El valor cierto equivalente es el número cuyo logaritmo da esa cifra, que es 86,60. Es decir, esa persona aceptaría perder unos 13,40 con tal de no correr el riesgo.

El resultado no es una ley moral. Es lo que se deduce si se acepta la función logarítmica como modelo. Con otra función, el equivalente cierto cambiaría. Lo útil del ejemplo es ver que «apuesta justa» y «apuesta atractiva» no son lo mismo.

```python
from math import log, exp
print(log(100), 0.5*log(150)+0.5*log(50), exp(0.5*log(150)+0.5*log(50)))
```

### Ejemplo 6: una cadena de Markov con dos estados

Un modelo ficticio del tiempo tiene dos estados: seco y lluvioso. Si hoy está seco, mañana lo estará con probabilidad 0,9. Si hoy llueve, mañana estará seco con probabilidad 0,5. Hoy llueve. ¿Qué probabilidad hay de que esté seco en los próximos días?

Día 1: 0,5. Día 2: 0,9 por 0,5 más 0,5 por 0,5, o sea 0,70. Día 3: 0,78. Día 4: 0,812. Día 5: 0,8248. Las cifras suben hacia 5/6, que es 0,8333. Para verlo, se plantea que en el estado estable la proporción p de días secos cumple p igual a 0,9 por p más 0,5 por (1 − p), que da p igual a 5/6.

La dependencia importa. La probabilidad de dos días lluviosos seguidos es, si hoy llueve con probabilidad estable 1/6 y mañana llueve con 0,5, igual a 1/12, o 0,0833. Si se ignorara la dependencia y se tratara cada día como independiente con probabilidad 1/6, saldría 1/36, o 0,0278, es decir, tres veces menos.

```python
P = {0:{0:0.9,1:0.1}, 1:{0:0.5,1:0.5}}
v = [0, 1.0]
for d in range(1, 6):
    v = [v[0]*0.9 + v[1]*0.5, v[0]*0.1 + v[1]*0.5]
    print(d, [round(x, 4) for x in v])
print(5/6, (1/6)*0.5, (1/6)**2)
```

### Ejemplo 7: una tabla de supervivencia ficticia

Una tabla inventada indica cuántas de 1000 personas siguen vivas a cada edad: 1000 a los 0, 900 a los 20, 800 a los 40, 500 a los 60 y 100 a los 80. La probabilidad de que una persona viva a los 40 llegue a los 60 es 500 entre 800, o 0,625.

Una póliza ficticia de un año paga 1000 si ocurre un evento que tiene probabilidad 0,02. El valor esperado del pago es 1000 por 0,02, o sea 20. Si el pago se hace al final del año y se descuenta con una tasa del 5 %, el valor actual del pago esperado es 20 entre 1,05, que es 19,05. Una renta de 100 al final de cada uno de tres años, descontada al 5 %, vale 272,32 hoy.

Este ejemplo es solo un ejercicio de aritmética. Una prima real incluye gastos, márgenes, regulación y datos de mortalidad vigentes, que dependen de jurisdicción, fecha y fuente. No es asesoría de ningún tipo.

```python
i = 0.05
print(500/800, 1000*0.02, 1000*0.02/(1+i), sum(100/(1+i)**t for t in (1,2,3)))
```

### Ejemplo 8: un caso de análisis de fuentes

Este es un ejercicio sin números. Lees en un blog: «Fulano inventó la probabilidad en una noche resolviendo un problema de dados». Para analizarla aplicas el protocolo.

Primero, ¿qué dice la fuente? No cita ningún texto. Segundo, ¿qué problema se resolvía? El blog no lo dice; el problema de los puntos y el de los dados son distintos. Tercero, ¿qué añade el relato moderno? Una idea de invención repentina y de autor único. Cuarto, ¿qué evidencia permitiría comprobarlo? Cartas, tratados y ediciones críticas, que se consultan fuera del blog.

La conclusión honesta no es «es falso», sino «no está respaldado en lo que veo». El rótulo adecuado en tus notas es «afirmación sin fuente, consulta en línea no verificada». Con este hábito, un solo ejercicio te sirve para cualquier anécdota histórica.

Una extensión: el problema clásico de dados atribuido al caballero de Méré compara obtener al menos un seis en cuatro tiradas con obtener al menos un doble seis en veinticuatro tiradas de dos dados. Los cálculos exactos son 1 menos 5/6 elevado a 4, que es 0,5177, y 1 menos 35/36 elevado a 24, que es 0,4914. El hecho de que ambos valores estén cerca de un medio, pero a lados distintos, es lo que hace instructivo el caso. Cuándo y por quién se planteó exactamente es algo que debe verificarse en fuente primaria.

## Errores frecuentes y malentendidos

**Creer que la probabilidad «nació» en una fecha.** Las ideas de azar, riesgo y verosimilitud existían antes de que hubiera cálculo. Lo que apareció en el siglo diecisiete fue una manera sistemática de medirlas en casos concretos. Y la definición moderna llegó mucho después. Hablar de «el año en que nació» oculta un proceso largo.

**Repartir según lo ganado.** Es la solución intuitiva del problema de los puntos y es incorrecta, porque ignora lo que falta. Un jugador que lleva ventaja de un punto en un juego corto está mucho mejor que uno que lleva el mismo punto en un juego largo.

**Confundir esperanza con resultado típico.** El valor esperado puede ser imposible de observar en un solo ensayo, como el tres y medio de un dado.

**Entender la ley de los grandes números como compensación.** Tras una racha de caras no «toca» una cruz. El teorema habla de la proporción, no de corregir lo pasado. Es el fallo que alimenta la falacia del jugador.

**Usar la aproximación normal sin comprobar condiciones.** Con pocos ensayos o con probabilidades muy cercanas a cero o a uno, la aproximación puede fallar. Y olvidar la corrección de continuidad introduce un error evitable.

**Intercambiar probabilidad directa e inversa.** La probabilidad del resultado dado la causa no es la de la causa dado el resultado. Es el error que hace que una prueba con buena sensibilidad parezca más concluyente de lo que es.

**Tratar la probabilidad inicial como neutral.** «No saber nada» no tiene una única traducción. La partida uniforme es una elección razonable, pero es una elección.

**Suponer independencia por comodidad.** El ejemplo del tiempo mostró que ignorarla puede subestimar una probabilidad conjunta exactamente tres veces.

**Leer los axiomas como una definición del azar.** Los axiomas organizan el cálculo, no explican qué es la probabilidad en el mundo.

**Atribuir una idea a una sola persona.** Muchos resultados se gestaron en diálogo, en cartas o en tradiciones previas. Atribuir en exclusiva es casi siempre una simplificación.

**Tomar lo que no aparece en las fuentes por lo que no existió.** La ausencia en un relato puede reflejar quién escribió la historia, no quién hizo el trabajo.

**Citar una anécdota sin fuente.** Las frases célebres y las escenas dramáticas son las más difíciles de verificar. Si no puedes remontarte a un texto, ponla como «consulta en línea no verificada».

**Pensar que la historia da estrategias de juego.** Entender por qué un juego desfavorable sigue siéndolo es el contrapeso a cualquier mito de sistemas ganadores. La IA y la computación cuántica tampoco predicen sorteos genuinamente aleatorios.

## Glosario bilingüe

- **Problema de los puntos / problem of points**: cómo repartir un bote cuando el juego se interrumpe.
- **Esperanza matemática / expected value**: promedio de los resultados ponderado por sus probabilidades.
- **Probabilidad clásica / classical probability**: casos favorables entre casos igualmente posibles.
- **Frecuencia relativa / relative frequency**: veces que ocurre un suceso dividido por veces que se intenta.
- **Ley de los grandes números / law of large numbers**: la frecuencia se acerca a la probabilidad al aumentar los ensayos.
- **Utilidad / utility**: valor subjetivo asignado a un resultado, no necesariamente proporcional al dinero.
- **Aversión al riesgo / risk aversion**: preferencia por un valor cierto frente a una apuesta de igual esperanza.
- **Probabilidad inversa / inverse probability**: probabilidad de una causa dados los datos observados.
- **Probabilidad inicial / prior**: probabilidad asignada a las causas antes de ver los datos.
- **Verosimilitud / likelihood**: probabilidad de los datos observados dada una causa.
- **Regla de sucesión / rule of succession**: estimación de Laplace del siguiente ensayo a partir de éxitos y ensayos.
- **Distribución binomial / binomial distribution**: número de éxitos en ensayos independientes con probabilidad fija.
- **Distribución normal / normal distribution**: curva en forma de campana definida por promedio y desviación típica.
- **Corrección de continuidad / continuity correction**: ajuste de medio para aproximar una variable entera con una continua.
- **Cadena de Markov / Markov chain**: sucesión de estados donde el futuro depende solo del presente.
- **Teoría de la medida / measure theory**: lenguaje para asignar tamaño a conjuntos, base de la probabilidad moderna.
- **Axiomas de Kolmogórov / Kolmogorov axioms**: no negatividad, total uno y aditividad.
- **Tabla de supervivencia / life table**: cuántas personas de un grupo siguen vivas a cada edad.
- **Prima pura / pure premium**: esperanza del pago de un seguro, sin gastos ni márgenes.
- **Fuente primaria / primary source**: texto original de la época o su edición crítica.
- **Historiografía / historiography**: modo en que se escribe y reescribe la historia de un tema.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con los ejemplos y con la autoevaluación.

Podrás plantear y resolver el problema de los puntos por enumeración y por recursión, y explicar por qué un reparto proporcional a lo ganado es incorrecto. Podrás calcular una esperanza, interpretarla sin confundirla con un resultado típico y distinguirla de una utilidad.

Podrás enunciar con cuidado la ley de los grandes números y explicar qué dice y qué no. Podrás usar la aproximación normal con corrección de continuidad y compararla con el valor exacto. Podrás aplicar una probabilidad inversa con fracciones exactas y explicar el papel de la probabilidad inicial.

Podrás describir una cadena de Markov sencilla, calcular su comportamiento a largo plazo y comparar con el supuesto de independencia. Podrás explicar con tus palabras qué son los axiomas de Kolmogórov y qué no son.

Y, quizá lo más valioso, podrás leer un relato histórico con ojo crítico: separar texto de época de interpretación, detectar atribuciones sin fuente, notar ausencias y construir una cronología con grados de certeza.

## El hilo entre las clases

El bloque tiene un hilo conductor: cada idea nace de una pregunta que la anterior no podía responder. Repartir apuestas interrumpidas obliga a contar futuros, y de ahí sale la esperanza. La esperanza invita a preguntar qué ocurre al repetir, y de ahí salen los grandes números. Los grandes números piden precisión, y de ahí sale la aproximación normal. La esperanza también invita a preguntar si el dinero es la medida correcta, y de ahí sale la utilidad.

Una segunda línea nace al invertir el razonamiento: si sé cómo se generan los datos a partir de causas, quiero saber qué causas son plausibles dado lo que veo. Esa pregunta lleva a Bayes y Laplace, y de ahí a la estadística moderna y al cálculo actuarial, donde los datos son poblaciones reales.

Una tercera línea trata de los cimientos. Cuando los sucesos dependen unos de otros o los resultados son infinitos, el contar casos no basta. Markov aporta un modelo de dependencia. Borel aporta el lenguaje de la medida. Kolmogórov los junta en tres reglas.

Y una cuarta línea atraviesa todo: la de las fuentes. Cada vez que aparece un nombre, un año o una anécdota, se aplica el mismo protocolo. Cuando llegues a la cronología final, verás que la mejor cronología no es la más larga sino la que dice, entrada por entrada, cuánto sabemos y cómo lo sabemos. El diagrama de la sección «Mapa del bloque» te sirve para revisar estas líneas.

## Debates abiertos y límites

La historia de la probabilidad es un campo vivo, y varias preguntas siguen discutiéndose. Resumimos algunas sin tomar partido por datos que no podemos verificar aquí.

**¿Qué cuenta como «origen»?** Si se entiende como el primer cálculo correcto de una probabilidad, el origen puede situarse antes de lo habitual. Si se entiende como el primer tratamiento sistemático, es posterior. La respuesta depende del criterio, y por eso conviene explicitarlo.

**¿Por qué tardó tanto en formalizarse?** Hay explicaciones de tipo matemático (faltaba combinatoria y álgebra cómoda), de tipo cultural (el azar se asociaba a lo divino o a lo moralmente dudoso) y de tipo práctico (faltaban datos regulares). Probablemente cuentan varias, y el peso de cada una es materia de investigación.

**¿Interpretación frecuentista o subjetiva?** La historia muestra que ambas están presentes desde pronto. Los grandes números empujan hacia la frecuencia, y la probabilidad inversa hacia el grado de creencia. Los axiomas de Kolmogórov evitan zanjar la cuestión.

**¿Quién queda fuera?** Las historiografías clásicas se centraron en un puñado de hombres europeos. Reconocer a calculadores, observadores, mujeres y tradiciones de otras regiones es una tarea abierta que exige fuentes, no solo buena voluntad. Sin evidencia, es mejor señalar la laguna que rellenarla con suposiciones.

**¿Qué límite tienen los modelos históricos?** El de Huygens asume casos igual de probables. El de Bernoulli asume ensayos independientes con probabilidad fija. El de Laplace asume una probabilidad inicial. El de Markov asume memoria de un paso. Cada supuesto es una puerta que puede cerrarse en un caso real.

**¿Puede la tecnología resolver el azar?** No. La IA y la computación cuántica no predicen sorteos genuinamente aleatorios. Pueden simular, estimar y acelerar cálculos, pero no eliminan la incertidumbre de un proceso que es aleatorio por construcción.

Un límite propio de esta guía: aquí no se citan fechas finas, cifras de época ni detalles biográficos que no sean universalmente conocidos. Es una decisión consciente. Si un trabajo tuyo necesita un dato concreto, debe apoyarse en una edición crítica y en un estudio de especialistas, y debe señalar la vigencia de la fuente.

## Cómo estudiar el bloque

Una estrategia razonable es trabajar en cuatro pasadas. En la primera, lee esta guía completa para tener el mapa. En la segunda, avanza por las clases en el orden de la tabla y, antes de leer la solución histórica de cada problema, intenta resolverlo tú. En la tercera, haz los ejemplos guiados desde cero con lápiz y papel, y solo después compara con el código. En la cuarta, contesta la autoevaluación sin mirar las respuestas y luego corrige.

Lleva un cuaderno con tres columnas: «lo que dice el texto», «lo que cuenta el relato moderno» y «lo que me falta verificar». Rellenar la tercera columna con honestidad es un buen indicador de que estás estudiando bien.

Para la parte numérica, reproduce las simulaciones con una semilla fija y cambia los parámetros. Prueba otros márgenes en los grandes números, otras probabilidades de acierto en la prueba del ejemplo bayesiano o otras transiciones en la cadena de Markov. Observa qué cambia y por qué.

Para la parte de fuentes, escoge una anécdota famosa y aplica el protocolo de cuatro preguntas. Anota la respuesta con la etiqueta que corresponda, incluida la de «consulta en línea no verificada». No hace falta resolver la duda: basta con registrarla bien.

Y distribuye el estudio. Es mejor media hora cuatro días que dos horas un solo día. El espaciado ayuda a retener los vínculos entre ideas, que son lo más importante del bloque.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintidós clases en su secuencia. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes rehacer sin ayuda los ejemplos guiados, justificando cada paso.

Como prueba final, intenta lo siguiente sin mirar. Resuelve el problema de los puntos para otras metas, como 1 contra 3, con dos métodos. Explica con un ejemplo por qué la ley de los grandes números no dice que las rachas se compensen. Calcula una probabilidad binomial aproximada con corrección de continuidad y compárala con la exacta. Resuelve una probabilidad inversa con una tabla de casos. Explica qué cambia al pasar de independencia a dependencia de Markov. Y analiza una afirmación histórica con el protocolo de fuentes, distinguiendo texto de relato.

Una nota sobre el estado del proyecto. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Ninguna clase se considera completa sin una revisión humana independiente.

## Referencias

- Jacob Bernoulli, *Ars Conjectandi*, obra publicada póstumamente: texto clásico sobre combinatoria y la ley de los grandes números. Consulta en línea no verificada de la edición y traducción concretas.
- Christiaan Huygens, tratado sobre el cálculo en los juegos de azar, de mediados del siglo diecisiete: primer manual impreso del razonamiento sobre esperanzas. Consulta en línea no verificada de la edición concreta.
- Abraham de Moivre, *The Doctrine of Chances*: libro clásico con la aproximación de la binomial. Consulta en línea no verificada de la edición.
- Pierre-Simon Laplace, *Théorie analytique des probabilités* y su ensayo filosófico sobre las probabilidades: textos de referencia sobre probabilidad inversa. Consulta en línea no verificada de la edición.
- Andrey Kolmogorov, *Grundbegriffe der Wahrscheinlichkeitsrechnung*: planteamiento axiomático de la probabilidad. Consulta en línea no verificada de la edición y traducción.
- Ian Hacking, *The Emergence of Probability*: estudio historiográfico sobre el surgimiento de las ideas de probabilidad. Consulta en línea no verificada.
- Anders Hald, *A History of Probability and Statistics and Their Applications before 1750*: historia técnica de la disciplina. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos `fractions`, `math` y `random`: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B35 Información y problemas inversos](../B35/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B37 Matemáticos de loterías →](../B37/README.md)**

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
