<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 47 — Juegos de cartas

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

**[← B46 Casinos y ruleta](../B46/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B48 Máquinas y juegos electrónicos →](../B48/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 47 — Juegos de cartas](../../assets/diagramas/bloques/B47.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Una baraja es uno de los laboratorios más antiguos y más limpios para estudiar el azar. Tiene cincuenta y dos cartas, trece rangos, cuatro palos y una regla que lo cambia todo: cuando una carta sale, no vuelve. Ese detalle, que parece menor, es el corazón de este bloque. Los dados y las monedas olvidan lo que pasó antes. Las cartas, no. Cada carta que se reparte cambia lo que queda en el mazo.

Este bloque estudia los juegos de cartas como objetos matemáticos. No enseña a ganar, no recomienda ninguna jugada con dinero y no es una guía de mesa. Estudia preguntas más profundas. ¿Cuántas manos distintas existen? ¿Qué significa que un reparto sea «justo»? ¿Cómo se comprueba que un mazo está bien mezclado? ¿Qué cambia cuando un jugador ve cartas que el otro no ve? ¿Por qué una simulación nunca reemplaza a una cuenta exacta, y cuándo conviene usar cada una?

La razón de fondo está en la justificación del propio bloque: los juegos de cartas difieren por información, reglas y dependencia, y hay que ampliar sin uniformar. Esa frase marca el tono. Tres juegos de cartas pueden usar la misma baraja y, aun así, plantear problemas matemáticos muy distintos. En uno, las cartas se reparten a la vista y el problema es de conteo. En otro, hay reglas fijas que deciden quién roba una tercera carta y el problema es de procesos finitos. En el tercero, cada jugador esconde información y el problema es de decisiones con incertidumbre. Meter los tres en el mismo saco sería un error. Este bloque enseña a distinguirlos.

El recorrido tiene veinticinco clases. Empieza con la baraja misma y con el muestreo sin reemplazo. Sigue con tres juegos famosos tratados como modelos abstractos: el blackjack, el baccarat y el póker. Después estudia lo que hay detrás: la información imperfecta, los equilibrios, las reglas de mesa, la auditoría de barajas y la simulación educativa. La segunda mitad profundiza: la distribución de las manos de cinco cartas, las barajas múltiples, la dependencia entre extracciones, la probabilidad condicional, la equidad, la mezcla, las pruebas de integridad, la auditoría de pagos, las decisiones sin dinero real, los sesgos cognitivos y los límites al generalizar.

Una aclaración importante sobre el enfoque. Las cartas aparecen aquí como material de estudio, igual que aparecen en un libro de combinatoria o en una clase de probabilidad. Todas las fichas, ejemplos y ejercicios usan fichas ficticias, puntos sin valor o simples recuentos. No hay dinero real, no hay operadores, no hay recomendaciones de apuesta y no hay promesas de ventaja. Si alguna vez una cuenta de este bloque parece una receta para ganar, es que se ha leído mal.

Un aviso sobre el estado del trabajo. El temario de las veinticinco clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio del bloque, no una colección de clases terminadas ni revisadas por una persona ajena al proyecto. Cuando una clase se desarrolle, aparecerá marcada como tal en la tabla de «Las clases».

Por último, una promesa sobre los números. Todas las cifras de los ejemplos de esta guía se comprobaron ejecutando código antes de escribirlas. Donde una cifra dependa de reglas concretas de una mesa o de una jurisdicción, no se afirma: se explica cómo se averigua, con la fuente primaria y su fecha de vigencia delante.

## Por qué está en ese lugar de la ruta

B47 tiene tres prerrequisitos: [B17](../B17/README.md), dedicado a la probabilidad condicional; [B19](../B19/README.md), dedicado a las distribuciones discretas; y [B64](../B64/README.md), dedicado a la teoría de juegos. Cada uno aporta una herramienta distinta, y cada una se usa de forma constante.

De B17 viene la idea de actualizar lo que sabes cuando aparece información nueva. Sacar una carta es el ejemplo más natural de condicionamiento que existe. Antes de mirar, la probabilidad de que la siguiente carta sea un as es cuatro entre cincuenta y dos. Después de ver un as sobre la mesa, es tres entre cincuenta y uno. Todo el bloque descansa sobre esa idea de que las probabilidades son un estado de conocimiento que cambia con lo que se observa.

De B19 vienen las distribuciones discretas. Una mano de cinco cartas es un resultado discreto; el número de ases que contiene es una variable aleatoria; su reparto de probabilidades es una distribución, y esa distribución no es la binomial, porque las extracciones no son independientes. La distribución hipergeométrica, que aparece al contar sin reemplazo, es la herramienta natural, y B19 prepara el terreno para entenderla.

De B64 viene el vocabulario de los juegos: jugadores, estrategias, información, equilibrios. Los juegos de cartas son el ejemplo preferido de la teoría de juegos con información imperfecta, porque cada jugador conoce sus cartas y desconoce las del rival. Sin ese lenguaje, el póker se reduciría a una lista de anécdotas. Con él, se convierte en un problema bien planteado.

La posición del bloque en la ruta tiene también una lógica de contraste. Justo antes se estudian los casinos y la ruleta (B46), donde cada giro es independiente del anterior, y justo después las máquinas y los juegos electrónicos (B48), donde la aleatoriedad la fabrica un programa. Las cartas ocupan un lugar intermedio muy instructivo: aquí hay memoria. El azar existe, pero el mazo recuerda. Aprender a razonar con memoria, sin caer en la falacia de pensar que «ya le toca», es una de las lecciones centrales.

Hay una segunda razón de método. Este bloque reúne muchas ideas dispersas del programa y las obliga a convivir en un solo escenario. Aparecen la combinatoria, la probabilidad condicional, las distribuciones, los procesos finitos, la simulación y la auditoría. Es un buen sitio para comprobar si de verdad dominas lo anterior, o si solo lo reconocías cuando venía aislado.

## Antes de empezar

Necesitas tres cosas, y ninguna es complicada.

La primera es saber contar con combinaciones. Si no recuerdas qué significa «cincuenta y dos sobre cinco», repasa antes la combinatoria básica del programa. El símbolo $\binom{n}{k}$ se lee «n sobre k» y cuenta de cuántas formas se pueden elegir $k$ objetos de entre $n$ cuando el orden no importa. Para una mano de cinco cartas de una baraja de cincuenta y dos, $\binom{52}{5}$ vale 2.598.960. Ese número aparecerá una y otra vez.

La segunda es manejar la probabilidad condicional. Escribimos $P(A \mid B)$ para «la probabilidad de $A$ sabiendo que ocurrió $B$». Se calcula como $P(A \cap B)$ dividido entre $P(B)$, siempre que $P(B)$ no sea cero. El símbolo $\cap$ significa «y a la vez». Si esa fórmula te resulta extraña, B17 la explica con calma y conviene releerlo.

La tercera es una actitud: desconfiar de la intuición cuando hay cartas. La intuición humana es muy mala con las barajas. Tendemos a creer que un reparto «con pinta de azar» es más probable que uno ordenado, a pensar que una racha se tiene que compensar y a subestimar lo grande que es el número de ordenaciones posibles. Todo el bloque entrena esa desconfianza.

Sobre las herramientas: usaremos Python como cuaderno de comprobación. Los fragmentos son cortos. Usan el módulo `math` para las combinaciones, el módulo `fractions` para trabajar con fracciones exactas y el módulo `random` para simular. No necesitas saber programar de antemano. Basta con leer el resultado y compararlo con tu cuenta.

Sobre el material: no hace falta una baraja física, pero es útil tener una. Repartir cinco cartas cien veces con las manos enseña cosas que ninguna fórmula enseña, sobre todo lo raro que es ver una mano «interesante». Si no tienes baraja, un programa de unas pocas líneas hace lo mismo.

Y una regla de higiene para todo el bloque. Cuando un ejemplo mencione fichas, puntos o ganancias, son cantidades ficticias para razonar. Si te sorprendes pensando «¿y si lo usara de verdad?», recuerda que este programa es de estudio e investigación y no es un servicio de apuestas ni de asesoría.

## Mapa del bloque

El bloque tiene veinticinco clases en dos fases. La primera, el núcleo conceptual, reúne diez clases: baraja, muestreo sin reemplazo, blackjack, baccarat, póker, información imperfecta, equilibrios, reglas de mesa, auditoría de barajas y simulación educativa. La segunda, profundización y transferencia, reúne quince clases que afinan y conectan: manos de cinco cartas, barajas múltiples, dependencia, probabilidad condicional, blackjack abstracto, baccarat con variantes, póker de información imperfecta, equidad, mezcla, pruebas de integridad, pagos, decisiones, sesgos, comparación de simulación y cálculo, y límites de generalización.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  BA[Barajas] --> MU[Muestreo sin reemplazo]
  MU --> DE[Dependencia entre extracciones]
  DE --> PC[Probabilidad condicional y estados]
  BA --> M5[Manos de cinco cartas]
  BA --> MB[Barajas múltiples]
  PC --> BJ[Blackjack como proceso finito]
  MB --> BJ
  PC --> BC[Baccarat y variantes]
  M5 --> PO[Poker]
  PC --> II[Información imperfecta]
  II --> PO
  PO --> EQ[Equilibrios]
  BJ --> RM[Reglas de mesa]
  BC --> RM
  RM --> AP[Auditoría de pagos]
  BA --> MZ[Mezcla y uniformidad]
  MZ --> PI[Pruebas de integridad]
  PI --> AB[Auditoría de barajas]
  M5 --> SI[Simulación y cálculo exacto]
  SI --> LG[Límites de generalización]
  EQ --> TD[Decisiones sin dinero real]
  TD --> SE[Sesgos cognitivos]
  AP --> LG
  SE --> LG
```

La primera figura es un mapa visual de las veinticinco clases, ordenadas tal como se estudian. Están agrupadas en cinco etapas de cinco clases cada una, y cada etapa tiene su color. La primera etapa presenta el objeto y las reglas básicas. La segunda trata la información, el equilibrio y el control. La tercera se ocupa de las manos, los mazos y la dependencia. La cuarta baja a los juegos concretos y a la equidad. La quinta cierra con auditoría, decisión y límites.

![Mapa de las veinticinco clases del bloque en cinco etapas](../../assets/diagrams/B47/01-mapa-de-clases.svg)

Una advertencia sobre la numeración. Los identificadores del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que los de la profundización van de uno en uno (C21 a C35). Es un detalle heredado de la numeración del programa y no indica dificultad. Lo que manda es la secuencia de estudio, la misma que sigue el mapa.

La segunda figura es un gráfico de barras. Reparte las 2.598.960 manos posibles de cinco cartas según su patrón de rangos: cinco rangos distintos, una pareja, doble pareja, trío, full y póker.

![Número de manos de cinco cartas por patrón de rangos, en escala logarítmica](../../assets/diagrams/B47/02-patrones-de-rangos.svg)

Para leerla hay que fijarse en la escala. Es logarítmica: cada marca vale diez veces la anterior. Sin esa escala, la barra del póker, con 624 manos, sería invisible junto a las más de un millón de manos de las otras categorías. La figura enseña dos cosas a la vez. Primero, que las categorías «raras» lo son de verdad: el póker aparece en menos de una de cada cuatro mil manos. Segundo, que el patrón más común, cinco rangos distintos, ocupa aproximadamente la mitad del total. Volveremos sobre estas cifras en los ejemplos guiados, donde se calculan paso a paso.

Antes de seguir, conviene fijar un vocabulario mínimo que usaremos sin parar. Una baraja francesa o inglesa tiene cuatro palos y trece rangos: del as al diez, y tres figuras. Cada combinación de rango y palo aparece una sola vez. Un mazo es el conjunto de cartas disponibles para repartir, y puede tener una baraja o varias. Una mano es el conjunto de cartas que recibe un jugador. Mezclar es reordenar el mazo. Repartir es tomar cartas de arriba. Estas palabras parecen obvias, pero las confusiones entre ellas causan muchos errores de planteamiento.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B47-C01 — Barajas](B47-C01.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C03 — Muestreo sin reemplazo](B47-C03.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C05 — Blackjack](B47-C05.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C07 — Baccarat](B47-C07.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C09 — Póker](B47-C09.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C11 — Información imperfecta](B47-C11.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C13 — Equilibrios](B47-C13.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C15 — Reglas de mesa](B47-C15.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C17 — Auditoría de barajas](B47-C17.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C19 — Simulación educativa](B47-C19.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C21 — Distribución de manos de cinco cartas](B47-C21.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C22 — Combinatoria de barajas múltiples](B47-C22.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C23 — Dependencia entre extracciones](B47-C23.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C24 — Probabilidad condicional y actualización de estados](B47-C24.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C25 — Blackjack como proceso finito abstracto](B47-C25.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C26 — Baccarat y variantes reglamentarias](B47-C26.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C27 — Póker como juego de información imperfecta](B47-C27.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C28 — Equidad y distribución de resultados](B47-C28.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C29 — Mezcla de barajas y uniformidad](B47-C29.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C30 — Pruebas de integridad de mezclado](B47-C30.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C31 — Auditoría de reglas de pagos](B47-C31.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C32 — Teoría de decisiones sin dinero real](B47-C32.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C33 — Sesgos cognitivos en cartas](B47-C33.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C34 — Comparación de simulaciones y cálculo exacto](B47-C34.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
| [B47-C35 — Límites de generalización entre reglas](B47-C35.md) | 📝 ficha (por desarrollar) | B17, B19, B64 |
<!-- clases:fin -->

## Clase por clase

Cada ficha describe lo que se estudia en la clase: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases conecta. Recuerda que estas clases son fichas por desarrollar; ninguna de B47 está todavía desarrollada ni revisada por una persona independiente.

### B47-C01 — Barajas

La pregunta es qué es exactamente una baraja y cuántos órdenes distintos admite. Una baraja francesa tiene cincuenta y dos cartas, todas distintas, y se puede ordenar de $52!$ maneras. El símbolo $52!$ se lee «cincuenta y dos factorial» y es el producto $52 \times 51 \times \dots \times 1$. Vale aproximadamente $8{,}07 \times 10^{67}$, una cifra con sesenta y ocho dígitos. Es tan grande que, en la práctica, cada mezcla bien hecha produce un orden que nunca había existido antes en la historia. La clase enseña a describir una carta por su rango y su palo, a tratar el mazo como una lista ordenada y a distinguir «mano» de «orden». Lo que suele costar es aceptar que dos mazos pueden tener las mismas cartas y ser objetos distintos. Conecta con el muestreo sin reemplazo (C03) y, mucho más tarde, con la mezcla y la uniformidad (C29).

### B47-C03 — Muestreo sin reemplazo

La pregunta es qué pasa con las probabilidades cuando una carta que sale no vuelve al mazo. Tomar cartas sin devolverlas se llama muestreo sin reemplazo. La probabilidad de sacar dos ases seguidos no es $(4/52)^2$, sino $\frac{4}{52}\cdot\frac{3}{51}$, que es $1/221$. Fíjate en que el segundo factor cambió: ya no hay cuatro ases entre cincuenta y dos cartas, sino tres entre cincuenta y una. La clase compara este caso con el muestreo con reemplazo, donde la carta se devuelve y todo se simplifica. Lo que cuesta es la tentación de multiplicar siempre las mismas fracciones. Conecta con la dependencia entre extracciones (C23) y, a través de B17, con la probabilidad condicional.

### B47-C05 — Blackjack

La pregunta es cómo se describe un juego de cartas con reglas fijas de valores y de decisión. En el blackjack, cada carta numérica vale su número, las figuras valen diez y el as vale uno u once según convenga. El objetivo abstracto es acercarse a veintiuno sin pasarse. La clase presenta el juego como un modelo: estados (la suma y si hay un as flexible), acciones (pedir otra carta o plantarse) y resultados. Un ejemplo básico es la probabilidad de que las dos primeras cartas sean un as y una carta de valor diez, que con una baraja vale $32/663$, casi un 4,83 %. Lo que cuesta es separar el cálculo del modelo de cualquier idea de «jugada ganadora». Conecta con C25 y con las barajas múltiples (C22).

### B47-C07 — Baccarat

La pregunta es cómo funciona un juego cuyos valores se reducen módulo diez. En el baccarat, las cartas del diez al rey cuentan cero, el as cuenta uno, y el total de una mano es el resto de dividir la suma entre diez. La clase estudia cómo se reparten esos totales. Con una baraja y dos cartas, el total nueve aparece con probabilidad $256/2652$, algo más de un 9,6 %. Las reglas para pedir una tercera carta existen y varían según la mesa; esta clase solo explica su estructura, sin fijar una versión como universal. Lo que cuesta es entender la aritmética módulo diez. Conecta con C26, sobre variantes reglamentarias, y con las reglas de mesa (C15).

### B47-C09 — Póker

La pregunta es cómo se clasifican y se cuentan las manos en un juego donde importan las combinaciones. Se estudian las categorías clásicas: carta alta, pareja, doble pareja, trío, escalera, color, full, póker y escalera de color. El ejemplo central es contar cuántas de las 2.598.960 manos de cinco cartas son un póker: 624. Se calcula eligiendo el rango de las cuatro cartas iguales (13 formas) y la quinta carta (48 formas). La clase insiste en que contar es un método, no un truco. Lo que cuesta es no contar dos veces una misma mano. Conecta con C21, la distribución completa, y con la información imperfecta (C11).

### B47-C11 — Información imperfecta

La pregunta es qué cambia cuando los jugadores no ven las mismas cartas. Un juego de información perfecta, como el ajedrez, muestra todo a todos. En un juego de cartas, cada jugador conoce las suyas y desconoce las ajenas. La clase presenta la idea de información privada y de conjunto de información: todas las situaciones que, desde tu punto de vista, no se distinguen entre sí. Un ejemplo ficticio: ves cinco cartas de una baraja de cincuenta y dos; quedan cuarenta y siete desconocidas, y de ellas nueve completan un cierto color. La probabilidad de que la siguiente carta sea una de esas nueve es $9/47$, cerca del 19,1 %. Lo que cuesta es distinguir lo que sabes de lo que sabe el otro. Conecta con B64, con C13 y con C27.

### B47-C13 — Equilibrios

La pregunta es qué significa «jugar bien» cuando el otro también decide. Un equilibrio es un par de estrategias, una por jugador, tales que nadie gana cambiando solo la suya. La clase usa juegos pequeños y ficticios de dos jugadores con una carta alta y una baja, y fichas sin valor. Enseña a ver por qué a veces conviene mezclar las acciones al azar: si tu comportamiento fuera previsible, el rival lo aprovecharía. Lo que cuesta es entender que una estrategia mixta no es indecisión, sino protección. Conecta con el equilibrio de B64 y con el póker de información imperfecta (C27).

### B47-C15 — Reglas de mesa

La pregunta es por qué dos mesas con la misma baraja pueden ser juegos distintos. Cambiar el número de mazos, la regla de la tercera carta o la forma de pagar altera todo el análisis. La clase enseña a leer un reglamento como se lee un enunciado de problema: qué está fijado, qué es opcional, qué queda a decisión del jugador. Un ejemplo es comparar la probabilidad de un par de ases en un mazo y en ocho, que pasa de $1/221$ a $31/5395$, como muestran los ejemplos guiados. Lo que cuesta es no dar por válida una regla recordada. Conecta con C22, C26 y C31.

### B47-C17 — Auditoría de barajas

La pregunta es cómo se comprueba que un mazo es el que dice ser. La clase enseña tareas prácticas y sencillas: verificar que están las cincuenta y dos cartas, que no hay repetidas y que la composición coincide con lo anunciado. Es una auditoría de contenido, no de orden. Un ejemplo ficticio: si en un mazo faltan dos ases, las probabilidades de todo cambian, aunque el reparto parezca normal. Lo que cuesta es pensar en el proceso de revisión como algo reproducible y documentado. Conecta con las pruebas de integridad de mezclado (C30) y con la auditoría de pagos (C31).

### B47-C19 — Simulación educativa

La pregunta es qué enseña simular un reparto y qué no. Simular es repetir muchas veces un experimento aleatorio en el ordenador y contar cuántas veces ocurre un suceso. La frecuencia observada se aproxima a la probabilidad, con un error que baja lento al aumentar las repeticiones. En los ejemplos guiados, doscientas mil manos simuladas dan una pareja en un 42,2 % de los casos, frente al valor exacto 42,26 %. Lo que cuesta es interpretar la diferencia sin ver magia ni fallo. La clase insiste en fijar una semilla para reproducir el resultado. Conecta con C34, que compara simulación y cálculo exacto, y con B01 por la exactitud numérica.

### B47-C21 — Distribución de manos de cinco cartas

La pregunta es cómo se reparten las 2.598.960 manos de cinco cartas entre las categorías. La clase obtiene la distribución completa contando con combinaciones y comprueba que los recuentos suman el total. Por ejemplo, una pareja ocupa 1.098.240 manos, un 42,26 %, y una doble pareja 123.552, un 4,75 %. Se aprende a organizar el conteo en tres pasos: elegir los rangos, elegir los palos y elegir las cartas sueltas. Lo que cuesta es la disciplina para no repetir casos. Conecta con el póker (C09), con C28 sobre equidad y con la simulación (C19).

### B47-C22 — Combinatoria de barajas múltiples

La pregunta es qué cambia al usar varias barajas mezcladas en un mismo mazo. Con ocho barajas hay cuatrocientas dieciséis cartas, cada una repetida ocho veces, y dejan de existir manos imposibles, como cinco ases. La clase compara los recuentos y las probabilidades con los de una baraja. Un ejemplo claro: la probabilidad de recibir un as y una carta de valor diez pasa de $32/663$ a $256/5395$, aproximadamente un 4,83 % y un 4,75 %. Lo que cuesta es notar que más barajas acercan el modelo al de reemplazo, sin llegar a serlo. Conecta con C03, con C05 y con las reglas de mesa (C15).

### B47-C23 — Dependencia entre extracciones

La pregunta es cuándo dos cartas del mismo mazo son independientes y cuándo no. Dos sucesos son independientes si saber uno no cambia la probabilidad del otro. Aquí no lo son: la probabilidad de que la segunda carta sea un as es $4/52$ si no sabes nada de la primera, pero $3/51$ si la primera fue un as y $4/51$ si no lo fue. La clase muestra el sorprendente efecto de simetría: sin información, la segunda carta se comporta igual que la primera. Lo que cuesta es distinguir «dependiente» de «predecible». Conecta con B17 y con C24.

### B47-C24 — Probabilidad condicional y actualización de estados

La pregunta es cómo se recalculan las probabilidades a medida que se ven cartas. Se define un estado como lo que sabes sobre el mazo en un momento dado, y cada carta vista lo actualiza. La clase usa la regla $P(A \mid B) = P(A \cap B)/P(B)$ y el árbol de probabilidades. Ejemplo: tras ver los cuatro ases, la probabilidad de que la siguiente carta sea un as es cero. Lo que cuesta es mantener limpio el registro de lo que ya salió. Conecta con B17, con el blackjack abstracto (C25) y con el póker (C27).

### B47-C25 — Blackjack como proceso finito abstracto

La pregunta es cómo se convierte un juego de reglas en un modelo matemático completo. Un proceso finito tiene un conjunto limitado de estados, reglas de transición y estados finales. En el blackjack, el estado puede ser la suma actual y si hay un as que cuenta once; las transiciones dependen de la carta que sale. La clase estudia cómo calcular, para una regla fija como «pedir hasta llegar a diecisiete», la distribución de las sumas finales. No se busca ninguna jugada rentable, sino entender el modelo. Lo que cuesta es la contabilidad del as. Conecta con C05, C22 y C24.

### B47-C26 — Baccarat y variantes reglamentarias

La pregunta es cómo se compara un mismo juego bajo reglas ligeramente distintas. El baccarat existe en versiones que difieren en comisiones, en la regla de la tercera carta y en el número de mazos. La clase enseña un método: escribir cada variante como una tabla de reglas, calcular la misma magnitud en cada una y comparar. No se afirma qué variante se usa en qué lugar; eso debe verificarse con el reglamento vigente de cada mesa. Lo que cuesta es resistir la tentación de generalizar una cifra de una variante a otra. Conecta con C07, C15 y C35.

### B47-C27 — Póker como juego de información imperfecta

La pregunta es cómo se modela un juego donde la información es privada y las apuestas, en fichas ficticias, revelan algo. Se introduce la idea de rango: el conjunto de manos que un jugador podría tener según cómo se comportó. La clase usa casos pequeños, con dos jugadores y pocas cartas, para calcular probabilidades condicionales dados los datos observados. Con las cartas visibles se calcula, por ejemplo, la probabilidad de completar un color en una o dos cartas: 19,1 % en una y 35,0 % en dos. Lo que cuesta es no confundir estimar con adivinar. Conecta con C11, C13 y C32.

### B47-C28 — Equidad y distribución de resultados

La pregunta es cuándo se puede decir que un reparto es justo. Un reparto es equitativo si, antes de ver nada, todos los jugadores tienen la misma distribución de resultados posibles. No significa que todos ganen lo mismo en una partida; significa que nadie parte con ventaja por la posición o por el mazo. La clase distingue equidad de simetría y de igualdad de resultados. Ejemplo: en un reparto de cinco cartas, la probabilidad de recibir una pareja es la misma para el primer y para el último jugador de la mesa. Lo que cuesta es separar la equidad del proceso de la del resultado. Conecta con C21, C29 y C31.

### B47-C29 — Mezcla de barajas y uniformidad

La pregunta es qué es una mezcla buena. Una mezcla es uniforme si cada uno de los $52!$ órdenes es igualmente probable. La clase estudia mezclas imperfectas, como cortar o entrelazar, y algoritmos de mezcla informáticos. Ejemplo ilustrativo con tres cartas: un algoritmo defectuoso intercambia cada posición con otra elegida al azar entre las tres, y produce 27 caminos para solo 6 órdenes, de modo que no pueden repartirse por igual. Lo que cuesta es entender que «parecer aleatorio» no es «ser uniforme». Conecta con C01, C30 y B64 de modo indirecto.

### B47-C30 — Pruebas de integridad de mezclado

La pregunta es cómo se detecta una mezcla defectuosa a partir de sus resultados. Se usan pruebas estadísticas sencillas: contar dónde cae una carta marcada, medir cuántas cartas permanecen en su posición o comparar frecuencias con las esperadas mediante la prueba de ji cuadrado, una medida de lo lejos que están las frecuencias observadas de las esperadas. La clase advierte que una prueba solo detecta ciertos defectos y que aprobar no demuestra uniformidad. Lo que cuesta es interpretar un valor de la prueba sin convertirlo en una sentencia. Conecta con C17, C29 y con la inferencia estadística de bloques anteriores.

### B47-C31 — Auditoría de reglas de pagos

La pregunta es cómo se examina una tabla de pagos como objeto matemático. Una tabla de pagos asigna un premio a cada resultado; combinada con las probabilidades, produce un valor esperado, que es el promedio a largo plazo. La clase enseña a calcularlo en juegos ficticios con fichas sin valor y a leer la regla de pago como un contrato: qué suceso exacto se paga y con qué condiciones. No se afirma ninguna cifra real de pagos; esas cifras dependen de cada jurisdicción y deben verificarse con fuente primaria. Lo que cuesta es detectar ambigüedades del texto. Conecta con C15, C26 y C32.

### B47-C32 — Teoría de decisiones sin dinero real

La pregunta es cómo se razona cuando decides con incertidumbre, pero sin dinero en juego. Se usan puntos o fichas ficticias para comparar decisiones por su valor esperado y por su dispersión. La clase introduce la utilidad como medida subjetiva de lo que valen los resultados y explica por qué dos personas razonables pueden elegir distinto ante el mismo reparto. Ejemplo: elegir entre un punto seguro y una carta que da cero o dos con la misma probabilidad. Lo que cuesta es aceptar que maximizar el promedio no es la única forma racional de decidir. Conecta con B64, C13 y C33.

### B47-C33 — Sesgos cognitivos en cartas

La pregunta es qué errores de razonamiento provocan las cartas en las personas. Destacan la falacia del jugador, que cree que tras una racha el resultado contrario es más probable; la ilusión de control, que atribuye al propio gesto lo que decidió el azar; y la sensibilidad a la narrativa, que hace ver patrones en repartos aleatorios. La clase propone experimentos con simulación para comprobar cuán a menudo aparecen rachas largas por puro azar. Lo que cuesta es reconocer el propio sesgo. Conecta con C32 y con los bloques de psicología de la decisión.

### B47-C34 — Comparación de simulaciones y cálculo exacto

La pregunta es cuándo fiarse de una simulación y cuándo exigir una fórmula. El cálculo exacto da el valor sin error, pero a veces es inabordable. La simulación siempre se puede hacer, pero lleva un error de muestreo, que baja con la raíz cuadrada del número de repeticiones. Con $n$ repeticiones y probabilidad $p$, el error típico es $\sqrt{p(1-p)/n}$. En el ejemplo de la pareja, con 200.000 manos, ese error es de unos 0,11 puntos porcentuales. La clase enseña a contrastar ambos métodos. Lo que cuesta es entender qué significa «coincidir». Conecta con C19 y con B01.

### B47-C35 — Límites de generalización entre reglas

La pregunta es hasta dónde vale lo que descubrimos en un juego cuando cambian las reglas. Un resultado exacto es válido solo bajo los supuestos con que se obtuvo. Cambiar el número de mazos, la información disponible o el criterio de pago puede invalidar una conclusión. La clase propone un método de cierre: para cada resultado del bloque, escribir los supuestos de los que depende y comprobar, con un ejemplo, qué pasa cuando se altera uno. Lo que cuesta es la humildad de decir «aquí no sé». Conecta con todas las clases anteriores, sobre todo con C15, C26 y C34.

## Conceptos clave paso a paso

### La baraja como lista y como conjunto

Una baraja se puede mirar de dos maneras. Como conjunto, es la colección de cincuenta y dos cartas distintas, sin orden. Como lista, es una ordenación concreta de esas cartas, de arriba abajo. La diferencia importa porque la pregunta decide la herramienta. Si preguntas «¿qué cartas recibo?», el orden en que llegan da igual y cuentas combinaciones. Si preguntas «¿en qué orden salen?», el orden sí importa y cuentas permutaciones.

El número de permutaciones de $n$ objetos distintos es $n!$, que se lee «n factorial» y es el producto $n \times (n-1) \times \dots \times 1$. Con $n = 52$ da un número gigantesco. En cambio, el número de manos de cinco cartas, sin importar el orden, es $\binom{52}{5} = 2.598.960$. Cinco cartas tienen $5! = 120$ órdenes posibles, y por eso $\binom{52}{5}$ es igual al número de listas ordenadas de cinco cartas dividido entre 120. Comprobar esa relación es un buen ejercicio de coherencia: si no cuadra, algo se contó de más o de menos.

### Extraer con y sin reemplazo

Sacar con reemplazo significa devolver la carta al mazo y volver a mezclar antes de la siguiente extracción. Cada extracción se parece entonces a la anterior, y las probabilidades se multiplican sin cambios. Sacar sin reemplazo significa quedarse con la carta. La composición del mazo cambia, y también cambian las probabilidades que vienen después.

La diferencia numérica es pequeña pero real. Con reemplazo, la probabilidad de sacar dos ases seguidos es $(4/52)^2 = 1/169$, o sea 0,59 %. Sin reemplazo es $1/221$, o sea 0,45 %. Es menor porque, una vez sacado el primer as, quedan menos ases por sacar. Cuando el mazo es muy grande frente al número de cartas que se extraen, las dos probabilidades se acercan. Ese es el motivo por el que con muchas barajas el análisis se parece al de reemplazo, aunque nunca llega a ser idéntico.

### Dependencia no es predicción

Dos extracciones sin reemplazo son dependientes, pero eso no permite adivinar la siguiente carta. La dependencia dice cómo cambia la probabilidad cuando se conoce lo ocurrido. No dice qué carta saldrá.

Hay un resultado que sorprende al principio. Si no sabes nada de la primera carta, la segunda carta tiene exactamente la misma distribución que la primera. La probabilidad de que sea un as es $4/52 = 1/13$ en ambos casos. Se comprueba con la fórmula de la probabilidad total: $\frac{4}{52}\cdot\frac{3}{51} + \frac{48}{52}\cdot\frac{4}{51} = \frac{1}{13}$. La razón intuitiva es la simetría: nada distingue la posición uno de la posición dos si no has mirado. La dependencia aparece solo cuando miras. Comprender esto evita un malentendido muy común: pensar que «lo que salió antes influye en lo que sale ahora» de forma misteriosa. Lo que cambia es tu información, no la carta.

### Estado de conocimiento

Un estado de conocimiento es todo lo que sabes del mazo en un momento: qué cartas se han visto y cuántas quedan de cada tipo. Cada nueva carta visible actualiza el estado. La probabilidad de lo que viene depende solo de ese estado, no del camino por el que llegaste a él.

Esta idea tiene un nombre técnico, propiedad de Markov, y es la clave para modelar el blackjack como un proceso finito. Si el estado incluye la suma actual de tu mano y si tienes un as que puede valer once, y el mazo se trata como infinito o muy grande, basta con eso para describir lo que puede ocurrir después. Con un mazo pequeño, hay que añadir al estado la composición de las cartas restantes, y el cálculo crece mucho.

### Información perfecta e imperfecta

En un juego de información perfecta, todos los jugadores conocen toda la historia y el estado completo. En uno de información imperfecta, algo permanece oculto. En las cartas, lo oculto suele ser la mano de cada jugador o el orden del mazo.

La información imperfecta obliga a pensar en distribuciones. Si no sé qué cartas tiene el rival, imagino todas las que podría tener, ponderadas por su probabilidad, y razono sobre ese conjunto. Un jugador que decide bien en esas condiciones no «adivina»: compara escenarios posibles, cada uno con su peso.

### Equilibrio y mezcla de acciones

Un equilibrio de Nash es un conjunto de estrategias, una por jugador, en el que ninguno puede mejorar cambiando solo la suya. Con información imperfecta suele ocurrir que el equilibrio exige aleatorizar. Por ejemplo, en un juego muy simplificado donde un jugador tiene una carta alta o una baja, puede ser razonable que a veces haga lo mismo con ambas, para que el rival no deduzca nada de su comportamiento. La aleatorización no es capricho: es una forma de no revelar información.

Un equilibrio no es una garantía de ganar. Es una forma de no ser explotable. Esa diferencia, entre «no perder por previsibilidad» y «ganar», es una de las ideas que más cuesta fijar.

### Esperanza matemática y pagos

El valor esperado de una cantidad aleatoria es el promedio de sus valores, cada uno multiplicado por su probabilidad. Se escribe $E[X] = \sum x_i \, p_i$, donde $x_i$ son los valores posibles, $p_i$ sus probabilidades y el símbolo $\sum$ indica que se suman todos los términos.

En un juego ficticio donde un resultado paga cinco puntos con probabilidad $0{,}1$ y cero con probabilidad $0{,}9$, el valor esperado es $0{,}5$ puntos. No significa que en una partida se obtengan medio punto: significa que, a la larga, el promedio por partida se acerca a ese número. Con tablas de pagos reales hace falta leer con extremo cuidado qué se paga exactamente, y esa lectura es el objeto de la auditoría de pagos.

### Uniformidad de una mezcla

Una mezcla es uniforme si cada orden posible tiene la misma probabilidad, $1/52!$. Es una propiedad exigente. Una mezcla que parece buena a simple vista puede estar muy lejos de ser uniforme, igual que un dado cargado puede parecer normal.

Hay algoritmos informáticos que sí garantizan uniformidad, como el de Fisher y Yates, descrito en la literatura clásica de algoritmos: recorre las posiciones de la última a la primera e intercambia cada una con otra elegida al azar entre las que quedan por fijar. Su corrección se demuestra contando caminos: genera exactamente $n!$ caminos, uno para cada orden. En cambio, la versión «ingenua», que intercambia cada posición con otra elegida entre todas, genera $n^n$ caminos, que no son divisibles por $n!$ en general, y por eso no puede ser uniforme. El ejemplo guiado con tres cartas lo hace visible.

### Simulación y error de muestreo

Simular es repetir un experimento aleatorio con el ordenador. La frecuencia observada de un suceso se acerca a su probabilidad al crecer el número de repeticiones. El error típico de esa aproximación es $\sqrt{p(1-p)/n}$, donde $p$ es la probabilidad verdadera y $n$ el número de repeticiones. El símbolo $\sqrt{\ }$ es la raíz cuadrada.

Una consecuencia práctica es que para dividir el error entre dos hay que multiplicar las repeticiones por cuatro. Mejorar la precisión sale caro. Por eso, cuando existe una fórmula exacta, conviene usarla, y la simulación sirve para comprobarla o para casos donde la fórmula no existe o es inabordable.

### Supuestos y generalización

Cada resultado de este bloque vive dentro de un contexto: el número de cartas, el número de mazos, la información disponible, la regla de pago. El método que cierra el bloque consiste en escribir esos supuestos junto a cada resultado y en preguntarse qué pasaría al cambiar uno. Es un hábito de investigación, no solo una cautela escolar.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Todos los pagos, si aparecen, son puntos ficticios.

### Ejemplo 1: cuántas manos de cinco cartas son póker, full y pareja

Queremos contar las manos de cinco cartas de una baraja de cincuenta y dos según su patrón de rangos. El total es $\binom{52}{5} = 2.598.960$.

Póker, es decir, cuatro cartas del mismo rango. Se elige el rango de las cuatro cartas, que se puede hacer de 13 maneras. Esas cuatro cartas ya están determinadas, una por palo. La quinta carta puede ser cualquiera de las 48 restantes. Total: $13 \times 48 = 624$ manos, que son $624/2.598.960 \approx 0{,}024\ \%$, aproximadamente una de cada 4.165 manos.

Full, es decir, tres cartas de un rango y dos de otro. Se elige el rango del trío (13 formas), se eligen sus tres palos entre cuatro ($\binom{4}{3} = 4$ formas), se elige el rango de la pareja entre los 12 restantes (12 formas) y sus dos palos entre cuatro ($\binom{4}{2} = 6$ formas). Total: $13 \times 4 \times 12 \times 6 = 3.744$ manos.

Una pareja exacta, es decir, dos cartas del mismo rango y las otras tres de rangos distintos entre sí y distintos del de la pareja. Se elige el rango de la pareja (13) y sus dos palos (6). Se eligen los tres rangos sueltos entre los 12 restantes ($\binom{12}{3} = 220$) y para cada uno el palo (4 opciones cada uno, $4^3 = 64$). Total: $13 \times 6 \times 220 \times 64 = 1.098.240$ manos, es decir, un 42,26 %.

La comprobación final: los rangos «todos distintos» suman $\binom{13}{5} \times 4^5 = 1.287 \times 1.024 = 1.317.888$ manos. Sumando los seis patrones (1.317.888 + 1.098.240 + 123.552 + 54.912 + 3.744 + 624) obtenemos 2.598.960. Cuadra con el total, lo que confirma que no se contó dos veces ninguna mano. Es lo que muestra la segunda figura.

```python
from math import comb
print(comb(52,5), 13*48, 13*4*12*6, 13*6*comb(12,3)*4**3)
print(comb(13,5)*4**5 + 1098240 + 123552 + 54912 + 3744 + 624)
```

### Ejemplo 2: dos ases seguidos y la simetría de la segunda carta

Primero, sin reemplazo. La probabilidad de que la primera carta sea un as es $4/52$. Dado eso, quedan tres ases entre cincuenta y una cartas, así que la segunda es as con probabilidad $3/51$. Multiplicamos: $\frac{4}{52}\cdot\frac{3}{51} = \frac{12}{2652} = \frac{1}{221}$, aproximadamente 0,4525 %.

Con reemplazo, serían $(1/13)^2 = 1/169$, aproximadamente 0,5917 %. La diferencia es pequeña, pero real y sistemática.

Ahora, la segunda carta sin saber nada de la primera. La probabilidad total de que sea as es la suma de dos caminos: primera as y segunda as, más primera no as y segunda as. Resulta $\frac{4}{52}\cdot\frac{3}{51}+\frac{48}{52}\cdot\frac{4}{51} = \frac{12 + 192}{2652} = \frac{204}{2652} = \frac{1}{13}$. Es exactamente la misma probabilidad de que lo sea la primera. Python con fracciones exactas devuelve `1/13`.

```python
from fractions import Fraction as F
print(F(4,52)*F(3,51), F(4,52)*F(3,51)+F(48,52)*F(4,51))
```

### Ejemplo 3: una baraja frente a ocho en el blackjack

Una mano inicial de blackjack con un as y una carta de valor diez (diez, jota, reina o rey) se llama natural. En una baraja hay 4 ases y 16 cartas de valor diez. Las dos cartas pueden llegar en dos órdenes: as primero o diez primero. Así que la probabilidad es $\frac{2 \times 4 \times 16}{52 \times 51} = \frac{128}{2652} = \frac{32}{663} \approx 0{,}0483$, un 4,83 %.

Con ocho barajas, hay 32 ases, 128 cartas de valor diez y 416 cartas en total. Entonces la probabilidad es $\frac{2 \times 32 \times 128}{416 \times 415} = \frac{8192}{172640} = \frac{256}{5395} \approx 0{,}0475$, un 4,75 %.

Lo que enseña el ejemplo es doble. Primero, la diferencia es pequeña pero no nula, y es consecuencia directa de la dependencia. Segundo, el hecho de que el modelo cambie un poco no significa que conclusiones más complejas cambien poco: eso hay que comprobarlo caso por caso. Este ejemplo es solo un cálculo de probabilidades de reparto; no es una recomendación sobre ninguna jugada.

### Ejemplo 4: el total módulo diez en el baccarat

En el baccarat, cada carta de valor diez o figura cuenta cero, y las demás cuentan su número, con el as valiendo uno. El total de dos cartas es el resto de dividir su suma entre diez. En una baraja hay 16 cartas de valor cero y 4 cartas de cada valor del 1 al 9.

Contamos las parejas ordenadas de cartas distintas: $52 \times 51 = 2.652$. De ellas, las que suman un total de nueve son 256, así que la probabilidad es $256/2652 \approx 0{,}0965$. Las que suman ocho son 248, o sea 0,0935. El total cero, con 380 casos, es el más frecuente: $380/2652 \approx 0{,}1433$. Los totales impares del uno al nueve aparecen 256 veces cada uno, y los pares del dos al ocho, 248 veces cada uno.

La comprobación es que 380 + 5 × 256 + 4 × 248 = 380 + 1.280 + 992 = 2.652, el total. Se ve que el total cero es el más común porque hay muchas cartas de valor cero y porque también se llega a cero sumando, por ejemplo, un cinco y un cinco. Las reglas de la tercera carta cambian este reparto, y varían según la mesa. El ejemplo solo describe las dos primeras cartas.

### Ejemplo 5: completar un color con cartas por venir

Supón un juego ficticio donde ves cinco cartas de una baraja de cincuenta y dos, y cuatro de ellas son del mismo palo. Faltan nueve cartas de ese palo entre las 47 que no ves. Un color se completa si aparece una de esas nueve.

Con una carta por venir, la probabilidad es $9/47 \approx 0{,}1915$. Con dos cartas por venir, es más fácil calcular lo contrario: que no salga ninguna de las nueve. Entre 47 cartas, hay 38 que no sirven. Las parejas de cartas posibles son $\binom{47}{2} = 1.081$, y las que no sirven son $\binom{38}{2} = 703$. La probabilidad de completar es $1 - 703/1081 = 378/1081 \approx 0{,}3497$, un 35,0 %.

Observa que 35,0 % no es el doble de 19,1 %. No se suman las probabilidades, porque los dos intentos no son independientes y porque el suceso «sale en la primera» y «sale en la segunda» se solapan. Éste es un error muy habitual. El ejemplo describe una probabilidad condicionada a lo que ves; no sugiere qué hacer con ella.

### Ejemplo 6: una mezcla defectuosa con tres cartas

El algoritmo defectuoso recorre las posiciones 1, 2 y 3. En cada una, intercambia la carta con la de una posición elegida al azar entre las tres. Hay $3 \times 3 \times 3 = 27$ caminos igualmente probables. Pero solo existen $3! = 6$ órdenes finales. Si la mezcla fuera uniforme, cada orden recibiría $27/6 = 4{,}5$ caminos, algo imposible porque los caminos son enteros.

Al enumerarlos con un programa, tres órdenes reciben 5 caminos y los otros tres reciben 4. Concretamente, el orden original (0, 1, 2) recibe 4, y los órdenes (1, 2, 0), (1, 0, 2) y (0, 2, 1) reciben 5 cada uno. Es decir, algunos órdenes son un 25 % más probables que otros. La desviación es pequeña, pero es exacta y constante. Con 52 cartas existen $52^{52}$ caminos y $52!$ órdenes, y el sesgo sigue ahí, aunque cueste verlo.

El algoritmo correcto de Fisher y Yates usa $3 \times 2 \times 1 = 6$ caminos para 6 órdenes: uno para cada uno, sin sesgo. Es una demostración sencilla y completa de que «parecer aleatorio» no basta. Se detecta con un recuento exacto, sin necesidad de ninguna prueba estadística.

### Ejemplo 7: simulación frente a cálculo exacto

Con la fórmula exacta, la probabilidad de una pareja exacta es $1.098.240/2.598.960 \approx 0{,}42257$. Para ver cómo se comporta una simulación, se repartieron 200.000 manos de cinco cartas con la semilla 47 y se contó en cuántas aparecía exactamente un rango repetido dos veces y tres rangos sueltos. La frecuencia observada fue de 0,4220.

La diferencia con el valor exacto es de unos 0,0005. El error típico esperado es $\sqrt{0{,}4226 \times 0{,}5774/200.000} \approx 0{,}0011$. La diferencia observada es menor que ese error típico, de modo que el resultado es perfectamente compatible con el valor exacto. Lo contrario habría sido sospechoso: si la diferencia hubiera sido de cuatro o cinco errores típicos, habría que buscar un fallo en el código.

```python
import random
from collections import Counter
random.seed(47)
hits = 0
for _ in range(200_000):
    mano = random.sample(range(52), 5)
    c = Counter(x % 13 for x in mano)
    hits += sorted(c.values()) == [1, 1, 1, 2]
print(hits / 200_000)
```

La lección es doble. Una simulación es un instrumento de comprobación, no una prueba. Y el valor exacto nos dice cuánto esperar: sin él, no sabríamos si 0,4220 es bueno o malo.

## Errores frecuentes y malentendidos

**Multiplicar siempre las mismas fracciones.** Es el error clásico del muestreo sin reemplazo: usar $4/52$ en cada extracción. Corrección: actualiza el numerador y el denominador después de cada carta, o cuenta con combinaciones.

**Creer que «ya le toca».** Si el mazo no ha dado ases en diez cartas, no hay una fuerza que los reclame. Lo que sí ocurre es algo distinto: quedan los mismos ases en menos cartas, así que la probabilidad condicional de un as en la siguiente carta ha subido. La diferencia entre «el mazo tiene memoria» y «el azar compensa» es crucial. En un mazo, la composición cambia de verdad. En una moneda, no cambia nada. Quien confunde ambos casos termina creyendo en rachas que se corrigen solas.

**Confundir mano y orden.** Contar cuántas manos de cinco cartas hay es una pregunta; contar cuántas formas hay de recibirlas en orden es otra. Una se resuelve con $\binom{52}{5}$ y la otra con $52 \times 51 \times 50 \times 49 \times 48$. Mezclarlas infla por 120 o reduce entre 120.

**Sumar probabilidades de sucesos que se solapan.** En el ejemplo del color, sumar 19,1 % más 19,1 % da 38,3 %, cuando el valor correcto es 35,0 %. Sumar solo vale para sucesos que no pueden ocurrir a la vez.

**Contar dos veces una mano.** En el póker, un full contiene un trío y también una pareja. Si cuentas «tríos» y luego «parejas» sin excluir, sumas de más. Corrección: define categorías que no se solapen, como hace el reparto por patrón de rangos.

**Creer que más barajas son lo mismo que reemplazo.** Con ocho barajas las probabilidades se acercan a las de reemplazo, pero siguen siendo distintas. Y cuando el mazo se vacía, el efecto de la dependencia vuelve a crecer.

**Pensar que una mezcla «con aspecto desordenado» es uniforme.** El desorden visible no mide la uniformidad. Una mezcla que deja ciertas cartas siempre cerca de su sitio puede parecer caótica a ojo y no serlo estadísticamente.

**Interpretar una prueba aprobada como prueba de corrección.** Una prueba de integridad puede no detectar un defecto. Aprobar significa «no encontré problema con este método», nunca «no hay problema».

**Dar por universal una regla de mesa.** Las reglas de la tercera carta, el número de mazos, las comisiones y las tablas de pago varían. Una cifra obtenida para una regla no se traslada a otra sin recalcular. Y las cifras reales de pagos deben verificarse con la fuente primaria y su fecha de vigencia.

**Tomar el valor esperado por lo que pasa en una partida.** El valor esperado es un promedio de largo plazo. En una sola partida puede pasar casi cualquier cosa. Por eso se estudia también la dispersión de los resultados.

**Creer que un equilibrio garantiza ganar.** Un equilibrio solo asegura que nadie mejora cambiando su estrategia por separado. Puede dar un resultado neutro o incluso desfavorable para un jugador según las reglas.

**Confundir estimar con adivinar.** Con información imperfecta se razona con distribuciones: se pondera lo posible. Adivinar es elegir una opción sin ponderar. Estimar bien exige registrar lo visto y actualizar.

**Fiarse de una simulación sin semilla ni tamaño.** Un resultado de simulación sin el número de repeticiones y sin la semilla no se puede reproducir ni juzgar. Siempre hay que anotar ambos.

**Pensar que la inteligencia artificial o la computación cuántica predicen el orden de un mazo bien mezclado.** No pueden. Si el mazo está mezclado de forma uniforme, ningún método puede decir qué carta saldrá con más acierto que el que da el simple conteo de lo que queda. Lo único que se puede explotar son defectos de la mezcla, no su azar genuino.

## Glosario bilingüe

- **Baraja / deck**: conjunto de 52 cartas distintas, con 13 rangos y 4 palos.
- **Mazo / shoe, stock**: conjunto de cartas disponibles para repartir; puede contener varias barajas.
- **Rango / rank**: valor nominal de una carta, del as al rey.
- **Palo / suit**: cada una de las cuatro familias de cartas.
- **Mano / hand**: conjunto de cartas que recibe un jugador.
- **Permutación / permutation**: ordenación de objetos distintos; $n$ objetos admiten $n!$.
- **Combinación / combination**: elección sin orden; se escribe $\binom{n}{k}$.
- **Muestreo sin reemplazo / sampling without replacement**: extraer sin devolver lo extraído.
- **Hipergeométrica / hypergeometric**: distribución del número de éxitos al extraer sin reemplazo.
- **Independencia / independence**: relación entre sucesos donde saber uno no cambia la probabilidad del otro.
- **Probabilidad condicional / conditional probability**: probabilidad de un suceso sabiendo otro.
- **Estado / state**: descripción de lo que se sabe en un momento del juego.
- **Proceso finito / finite process**: sistema con un número limitado de estados y reglas de transición.
- **Información perfecta / perfect information**: todos los jugadores conocen toda la historia y el estado.
- **Información imperfecta / imperfect information**: parte del estado queda oculta a algún jugador.
- **Equilibrio de Nash / Nash equilibrium**: estrategias tales que nadie mejora cambiando solo la suya.
- **Estrategia mixta / mixed strategy**: aleatorización entre acciones con probabilidades fijas.
- **Valor esperado / expected value**: promedio ponderado de los resultados posibles.
- **Tabla de pagos / payout table**: asignación de un premio a cada resultado.
- **Mezcla uniforme / uniform shuffle**: mezcla donde cada orden tiene probabilidad $1/n!$.
- **Auditoría / audit**: revisión reproducible de reglas, composición o procedimientos.
- **Simulación / simulation**: repetición de un experimento aleatorio con un programa.
- **Error de muestreo / sampling error**: diferencia aleatoria entre la frecuencia observada y la probabilidad.
- **Semilla / seed**: valor inicial que hace reproducible una secuencia pseudoaleatoria.
- **Utilidad / utility**: medida subjetiva del valor de un resultado.
- **Falacia del jugador / gambler's fallacy**: creencia errónea de que una racha obliga a una corrección.
- **Prueba de ji cuadrado / chi-square test**: medida de la distancia entre frecuencias observadas y esperadas.

## Al terminar podrás

- Contar manos y órdenes de cartas con combinaciones y permutaciones, y comprobar que los recuentos suman el total.
- Calcular probabilidades de extracciones sin reemplazo, y explicar por qué el resultado difiere del caso con reemplazo.
- Distinguir dependencia de predicción y explicar la simetría de la segunda carta.
- Actualizar probabilidades con cada carta vista y registrar el estado de conocimiento.
- Describir el blackjack y el baccarat como modelos abstractos con estados, transiciones y totales.
- Clasificar las manos de póker y explicar la distribución de las 2.598.960 manos de cinco cartas.
- Explicar qué cambia entre información perfecta e imperfecta, y qué significa un equilibrio.
- Leer una regla de mesa o una tabla de pagos como un enunciado y detectar ambigüedades.
- Distinguir una mezcla uniforme de una que solo lo parece, y explicar por qué una prueba aprobada no es una demostración.
- Diseñar una simulación reproducible, estimar su error y contrastarla con el cálculo exacto.
- Reconocer sesgos cognitivos típicos ante las cartas y proponer un experimento para comprobarlos.
- Escribir los supuestos de cada resultado y decir hasta dónde se puede generalizar.

## El hilo entre las clases

El bloque se puede leer como una historia en cinco actos. En el primero, la baraja se define y se aprende a contar sus órdenes y sus manos. En el segundo, se estudia qué pasa al extraer sin devolver, y aparece la dependencia, que es la idea que más trabaja el resto del bloque.

El tercer acto lleva esa dependencia a tres juegos. El blackjack la usa para actualizar un estado. El baccarat la usa en un reparto de totales módulo diez. El póker la usa para contar manos y, más adelante, para hablar de información oculta. En los tres, las mismas herramientas dan resultados distintos porque las reglas son distintas. Es el sentido de «ampliar sin uniformar».

El cuarto acto cambia de pregunta. Ya no se trata de calcular probabilidades dentro de un juego, sino de cuestionar el juego mismo: ¿es justa la mezcla?, ¿qué dice la tabla de pagos?, ¿cómo se comprueba que el mazo es el anunciado? Aquí entran la auditoría, la uniformidad y las pruebas de integridad.

El quinto acto pone a las personas en escena. Las decisiones sin dinero real, los sesgos y los límites de generalización recuerdan que los modelos son simplificaciones y que las personas razonamos con atajos. La simulación y el cálculo exacto, que se estudian en la primera mitad, vuelven en la segunda para ser contrastados.

Un hilo adicional recorre todo: el lenguaje de los supuestos. Cada vez que se obtiene un resultado, se pregunta de qué depende. Este hábito, que se consolida en la última clase, es lo que convierte un conjunto de cálculos en un método de investigación.

## Debates abiertos y límites

**¿Cuánta mezcla es suficiente?** Mezclar a mano un número razonable de veces acerca el orden a uno uniforme, pero «razonable» depende del método de mezcla y del criterio de cercanía que se elija. Hay resultados matemáticos famosos sobre el número de mezclas necesarias para acercarse a la uniformidad, pero dependen de la definición de distancia y del método concreto, así que cualquier cifra debe leerse en la fuente primaria y no recordarse de memoria. Consulta en línea no verificada.

**¿Se puede resolver por completo un juego de información imperfecta?** Para variantes pequeñas y simplificadas se conocen soluciones. Para versiones grandes, el cálculo exacto es inabordable y se recurre a aproximaciones. Cuánto de lo que se sabe de las versiones reducidas se traslada a las completas es una pregunta abierta y activa. Debe verificarse con la literatura actual y su fecha.

**¿Qué es jugar «racionalmente»?** La teoría clásica propone maximizar la utilidad esperada. La psicología de la decisión muestra que las personas se desvían sistemáticamente. Quién tiene razón depende de si se pretende describir o prescribir, y ambas cosas son legítimas. No hay un consenso único.

**¿Hasta dónde llega una simulación?** Una simulación no demuestra nada, pero puede dar pistas muy valiosas, sobre todo cuando no hay fórmula. El debate está en cuántas repeticiones y qué controles hacen falta para fiarse. El criterio sensato es combinar siempre que se pueda: cálculo exacto en casos pequeños, simulación en grandes, y comprobación cruzada.

**¿Qué papel tienen las reglas y la regulación?** Las reglas de mesa, los criterios de auditoría y los límites legales dependen de jurisdicción y de fecha. Este bloque enseña a leer reglas y a separar hechos de interpretaciones, pero no afirma qué norma está vigente en ningún sitio. Para eso hay que acudir al texto oficial actualizado.

**Límites del propio bloque.** Se trabaja con barajas ideales y mezclas matemáticas. Las barajas reales se desgastan, se doblan y se mezclan con sesgos físicos. La aleatoriedad de una mezcla informática depende de un generador de números pseudoaleatorios cuya calidad hay que evaluar. Ningún modelo de este bloque predice ni aconseja jugadas con dinero, y ninguna técnica descrita sirve para evadir controles.

## Cómo estudiar el bloque

**Haz que la baraja trabaje.** Reparte cinco cartas veinte veces y apunta el patrón de rangos de cada mano. Comprueba qué fracción de las manos tiene una pareja y compárala con el 42,26 % esperado. Con tan pocas repeticiones, verás oscilaciones grandes, y eso ya es una lección sobre el error de muestreo.

**Calcula antes de simular.** Para cada pregunta del bloque, intenta primero la cuenta exacta con combinaciones o con probabilidades condicionales. Después simula y compara. Si no coinciden dentro del error esperado, uno de los dos tiene un fallo, y encontrarlo es el mejor aprendizaje.

**Escribe el estado.** En cada problema con extracciones sucesivas, anota qué cartas han salido y cuántas quedan de cada tipo. Un cuaderno con esa tabla evita casi todos los errores de dependencia.

**Etiqueta los supuestos.** Debajo de cada resultado, escribe en una línea los supuestos: número de mazos, información disponible, regla aplicada. Revisa esa línea antes de reutilizar el resultado.

**Alterna la lectura de reglas con el cálculo.** Elige un reglamento ficticio de tres líneas y conviértelo en un modelo: estados, acciones, resultados. Cámbiale una regla y observa qué cifras se mueven.

**Usa un ritmo constante.** El bloque tiene muchas clases cortas. Cuatro o cinco clases por semana, con un repaso de la autoevaluación al final de cada etapa, es un ritmo realista. No intentes estudiar los juegos concretos antes de dominar el muestreo sin reemplazo.

**Cuida el tono.** Cuando un ejemplo hable de puntos o fichas, recuerda que son ficticios. Si notas que estás buscando una «jugada ganadora», vuelve a la pregunta matemática: ¿qué se cuenta, qué se supone, qué se concluye?

**Haz la autoevaluación.** El archivo [AUTOEVALUACION.md](AUTOEVALUACION.md) tiene preguntas con respuesta explicada. Responde por tu cuenta, a mano, y lee la solución después.

## Para dar el bloque por cerrado

Puedes considerar cerrado el bloque cuando cumplas, sin mirar, lo siguiente.

Sabes decir cuántas manos de cinco cartas hay y cuántas de ellas son póker, full o pareja exacta, y comprobar que los patrones suman el total.

Sabes calcular la probabilidad de dos ases seguidos con y sin reemplazo, y explicar por qué la segunda carta, sin información, tiene la misma distribución que la primera.

Sabes describir un juego de cartas como modelo, con estados, reglas y resultados, y distinguir qué parte depende de la baraja y qué parte de las reglas de mesa.

Sabes explicar, con un ejemplo, por qué una mezcla puede parecer aleatoria y no ser uniforme, y qué pruebas detectan qué defectos.

Sabes comparar una simulación con un cálculo exacto, estimar su error y decidir si coinciden.

Sabes enumerar los supuestos de cada resultado y decir cuáles cambian si se altera la regla.

Y sabes reconocer, en ti mismo, al menos dos sesgos típicos ante las cartas y proponer un modo de comprobarlos con datos.

El cierre en este programa tiene además una condición administrativa. Las clases de B47 son fichas por desarrollar; una clase solo pasa a «desarrollada» cuando su código se ejecuta sin errores en la comprobación del programa, y nunca se declara «completa» sin revisión humana independiente.

## Referencias

- Feller, W., *An Introduction to Probability Theory and Its Applications*, vol. 1; manual clásico con tratamiento del muestreo sin reemplazo y de los problemas de conteo. Consulta en línea no verificada.
- Diaconis, P., y otros; trabajos sobre mezcla de barajas y distancia a la uniformidad (por ejemplo, el artículo con Bayer sobre mezclas por entrelazado). Consulta en línea no verificada.
- Knuth, D. E., *The Art of Computer Programming*, vol. 2, *Seminumerical Algorithms*; descripción del algoritmo de mezcla de Fisher y Yates y de los generadores pseudoaleatorios. Consulta en línea no verificada.
- Osborne, M. J., y Rubinstein, A., *A Course in Game Theory*; texto de teoría de juegos con información imperfecta y equilibrios. Consulta en línea no verificada.
- Kahneman, D., *Thinking, Fast and Slow*; síntesis divulgativa sobre sesgos de juicio y decisión. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B46 Casinos y ruleta](../B46/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B48 Máquinas y juegos electrónicos →](../B48/README.md)**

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
