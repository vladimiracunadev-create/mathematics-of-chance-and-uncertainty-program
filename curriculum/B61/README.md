<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 61 — Matemática de operadores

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

**[← B60 Mercados de predicción](../B60/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B62 Economía de plataformas →](../B62/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 61 — Matemática de operadores](../../assets/diagramas/bloques/B61.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque mira un juego de azar desde el otro lado de la mesa. Hasta ahora, en el programa, el protagonista ha sido quien participa: calcula probabilidades, compara premios, estudia riesgos. Aquí cambiamos de silla y nos sentamos en la de quien organiza el juego. Esa persona o empresa se llama operador. Puede ser el organizador de una lotería, una casa que ofrece cuotas sobre resultados o una entidad que reparte un fondo común entre ganadores. El operador no apuesta por intuición: necesita saber cuánto devuelve, cuánto retiene y cuánto dinero debe tener a mano por si el azar se pone de mal humor.

Lo importante es lo que este bloque no es. No es una guía para montar un negocio de juego, ni una forma de ganar a nadie, ni una recomendación de apostar. Es una guía para entender, con matemáticas sencillas, qué dicen las cifras que los operadores publican o que los reguladores piden. Quien comprende esas cifras puede leer una ficha técnica con ojo crítico, detectar cuándo dos porcentajes no se pueden comparar y explicar a otra persona qué significa «devuelve el noventa y seis por ciento». Todos los casos de este documento son ficticios y todas las cifras se han construido para enseñar.

El bloque gira en torno a una familia de palabras que suenan parecidas y significan cosas distintas: overround, RTP, house edge, hold y takeout. Las cinco hablan del mismo fenómeno, la parte del dinero que se queda el operador, pero lo miran con lentes diferentes. Una lente es teórica: parte de las reglas y de las probabilidades. Otra es observada: parte de lo que realmente ocurrió en una muestra de jugadas. Una tercera es contable: parte de los libros de un periodo, con costos y reservas incluidos. Confundir las tres lentes es la fuente de la mayoría de los malentendidos de este tema.

Después de esas cinco ideas vienen las que miran el riesgo del operador: el valor esperado, los pasivos, las reservas, la exposición y los escenarios. Aquí el verbo importante deja de ser «promediar» y pasa a ser «aguantar». Un negocio puede ser rentable en promedio y, aun así, quebrar un mal día si no tiene colchón suficiente. Por eso el bloque dedica tantas clases a la distribución de los pasivos, a las reservas, a la correlación entre resultados y a las pruebas de estrés.

El cierre del bloque vuelve a la persona consumidora. Se estudia qué significa que un operador sea transparente con sus probabilidades, cómo se evalúa un escenario de protección y cómo se lee con prudencia la evidencia de un modelo propietario, es decir, un modelo cuya fórmula la empresa no publica. La justificación oficial del bloque lo resume bien: distinguir métricas teóricas de juego, observadas y contables, y mostrar el impacto de las reglas sobre los consumidores.

Una advertencia sobre el estado del trabajo. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que aquí lees es una guía que explica qué se estudia en cada clase y cómo se conectan. No es una clase terminada ni ha pasado por revisión humana independiente. Nada de lo que sigue debe leerse como asesoría financiera, jurídica o fiscal, ni como invitación a jugar.

## Por qué está en ese lugar de la ruta

El bloque tiene tres prerrequisitos y cada uno aporta una herramienta que se usa en casi todas las clases. El primero es [B18](../B18/README.md), Variables aleatorias. Una variable aleatoria es una regla que asigna un número a cada resultado del azar: lo que pagas, lo que recibes, lo que gana el operador en una jugada. Sin esa idea no se puede hablar de valor esperado ni de variabilidad, y estas dos palabras son el esqueleto de todo lo que viene.

El segundo es [B19](../B19/README.md), Distribuciones discretas. Muchos juegos reparten premios de un conjunto finito de valores: nada, una vez la apuesta, cinco veces la apuesta, y así. Una distribución discreta es la tabla que dice con qué probabilidad ocurre cada valor. Cuando más adelante hablemos de la distribución de los pasivos, estaremos hablando de una tabla de este tipo, solo que mirada desde el lado del operador.

El tercero es [B41](../B41/README.md), Loterías: diseño. Allí se estudia cómo se construye un sorteo, cómo se reparten los premios y qué fracción de la recaudación vuelve a quienes participan. Es el terreno natural del takeout y de los premios compartidos. Sin esa base, hablar de fondos comunes sonaría abstracto.

Hay además una razón de método. Los bloques anteriores enseñan a calcular cosas sobre un juego. Este enseña a leer cosas que otros calculan sobre un juego: informes, fichas, porcentajes en un folleto. Es un cambio de actitud. Se pasa de «¿cuánto da esto?» a «¿esta cifra de qué lente viene y qué se le puede pedir que demuestre?». Ese cambio es el que permitirá, en bloques posteriores sobre regulación y sobre conducta, hablar con precisión de quien juega y de quien organiza.

Por último, esta posición en la ruta es prudente. Aquí se unen probabilidad, estadística elemental y finanzas básicas. Si llegaras sin una idea clara del valor esperado, cada clase te parecería un truco nuevo; llegando con ella, todas parecen variaciones de una misma pregunta. Esa economía de ideas es la mejor razón para dejar este bloque a estas alturas y no antes.

## Antes de empezar

Necesitas manejar con soltura tres cosas. La primera es el valor esperado de una variable discreta: multiplicar cada resultado por su probabilidad y sumar. La segunda es la varianza y la desviación típica, que miden cuánto se aleja un resultado de su promedio. La tercera es el cálculo con fracciones, decimales y porcentajes, incluida la diferencia entre un cambio relativo y una diferencia en puntos porcentuales. Si alguna te falla, repasa los bloques de los que depende este.

También conviene tener una disciplina de lectura. En este tema los números parecen más precisos de lo que son. Un «noventa y seis por ciento» puede ser un valor teórico exacto, un promedio de muchos meses o una cifra de marketing sin base. Antes de usar un número, pregúntate siempre tres cosas: de qué lente viene, qué denominador tiene y qué periodo o muestra cubre. Escríbelo junto al número, como se escriben las unidades en física.

En el código de ejemplo se usa Python con operaciones muy simples: sumas, productos, una raíz cuadrada y la clase de fracciones exactas. No hace falta que programes nada; basta con leer el resultado y compararlo con tu cálculo. Las cifras de los ejemplos se obtuvieron ejecutando ese código, y los pequeños programas de simulación usan una semilla fija para que el resultado se pueda repetir.

Una nota de notación. Escribiremos la coma decimal en el texto y el signo de porcentaje separado por un espacio fino cuando haga falta. Una cuota decimal es el número por el que se multiplica la apuesta para saber cuánto se cobra en total si se acierta, incluida la apuesta devuelta. Una cuota de dos coma diez significa que cada unidad apostada se convierte en dos coma diez unidades si el resultado sale. Cada símbolo y término nuevo se explica la primera vez que aparece, y el glosario final los recoge con su equivalente en inglés.

Una última cuestión de actitud. Este bloque puede despertar curiosidad sobre cómo «vencer» a un operador. La respuesta honesta de las matemáticas es que, cuando las reglas son las que se publican y el generador es honesto, no hay sistema que cambie la expectativa de un juego con ventaja. Lo que sí se puede aprender es a entender qué se está pagando por el entretenimiento, que es muy distinto de buscar una ganancia segura.

## Mapa del bloque

El bloque tiene veinticinco clases en dos fases. La primera, el núcleo conceptual, reúne diez clases que fijan el vocabulario y las primeras herramientas: overround, RTP, house edge, hold, takeout, valor esperado, pasivos, reservas, exposición y escenarios. La segunda, profundización y transferencia, reúne quince clases que matizan, comparan y ponen a prueba lo anterior, desde la normalización de probabilidades hasta la revisión de modelos propietarios.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  OV[Overround] --> PI[Probabilidad implícita y normalización]
  PI --> OL[Límites de interpretación]
  RT[RTP] --> RC[RTP de categorías]
  RT --> HE[House edge]
  HE --> VA[Ventaja y supuestos]
  VA --> HO[Hold]
  HO --> HX[Hold observado frente al esperado]
  TA[Takeout] --> TF[Fondos comunes]
  TF --> PC[Premios compartidos]
  EV[Valor esperado] --> RT
  EV --> PA[Pasivos]
  PA --> DP[Distribución de pasivos]
  PA --> RE[Reservas]
  RE --> RL[Reservas y liquidez]
  PA --> EX[Exposición]
  EX --> ES[Escenarios]
  ES --> CO[Correlación de resultados]
  CO --> PE[Pruebas de estrés]
  HX --> CN[Costos y beneficio neto]
  PE --> TR[Transparencia]
  TR --> EP[Escenarios de protección]
  EP --> MP[Modelos propietarios]
```

La primera figura es un esquema de las tres lecturas que atraviesan todo el bloque. En la columna de la izquierda está la lectura teórica, que sale de las reglas y no necesita jugar ni una vez. En el centro está la lectura observada, que sale de una muestra de jugadas y por eso cambia de una muestra a otra. A la derecha está la lectura contable, que sale de los libros de un periodo e incluye costos. Las flechas muestran el orden natural de estudio. La banda inferior recuerda la regla de oro del bloque: solo se comparan cifras que vengan de la misma lente.

![Tres lecturas de una misma cifra: teórica, observada y contable](../../assets/diagrams/B61/01-tres-lecturas-de-una-cifra.svg)

La segunda figura se centra en el overround. Dibuja dos barras con las mismas tres probabilidades. En la barra de arriba están las probabilidades implícitas, que se obtienen dividiendo uno entre cada cuota; juntas llegan a ciento cuatro coma ochenta y uno por ciento y sobrepasan la línea del cien. En la barra de abajo, esas probabilidades se han normalizado, es decir, se han dividido entre su suma para que sumen exactamente cien. Lo que la figura enseña, más allá de la cuenta, es una limitación: el exceso se puede repartir de muchas maneras y la normalización proporcional es solo una de ellas.

![Barras que comparan probabilidades implícitas y normalizadas con el overround](../../assets/diagrams/B61/02-overround-barras.svg)

Fíjate en la numeración de las clases. En el núcleo avanzan de dos en dos, de C01 a C19, y en la profundización de uno en uno, de C21 a C35. Es un detalle heredado de la forma en que se construyó el temario. No indica dificultad: lo que manda es la secuencia de la tabla.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B61-C01 — Overround](B61-C01.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C03 — RTP](B61-C03.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C05 — House edge](B61-C05.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C07 — Hold](B61-C07.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C09 — Takeout](B61-C09.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C11 — Valor esperado](B61-C11.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C13 — Pasivos](B61-C13.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C15 — Reservas](B61-C15.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C17 — Exposición](B61-C17.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C19 — Escenarios](B61-C19.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C21 — Probabilidad implícita y normalización](B61-C21.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C22 — Overround y límites de interpretación](B61-C22.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C23 — RTP teórico de categorías](B61-C23.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C24 — Ventaja matemática y supuestos](B61-C24.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C25 — Hold observado frente al esperado](B61-C25.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C26 — Takeout y fondos comunes](B61-C26.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C27 — Premios compartidos y riesgo agregado](B61-C27.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C28 — Distribución de pasivos](B61-C28.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C29 — Reservas y liquidez](B61-C29.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C30 — Correlación de resultados](B61-C30.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C31 — Costos de operación y beneficio neto](B61-C31.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C32 — Pruebas de estrés](B61-C32.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C33 — Transparencia de probabilidades](B61-C33.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C34 — Evaluación de escenarios de protección](B61-C34.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
| [B61-C35 — Revisión de evidencia de modelos propietarios](B61-C35.md) | 📝 ficha (por desarrollar) | B18, B19, B41 |
<!-- clases:fin -->

## Clase por clase

Cada descripción responde a cinco preguntas: qué plantea la clase, cuál es su idea central, un ejemplo breve, qué suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas del temario revisado; su desarrollo está pendiente. Las descripciones de abajo son la guía de lectura, no el contenido final de las clases.

### B61-C01 — Overround

La pregunta es cómo se ve el margen de un operador cuando solo se conocen sus cuotas. La idea central es sencilla: si conviertes cada cuota en una probabilidad implícita dividiendo uno entre ella, y los resultados son exclusivos y exhaustivos, esas probabilidades deberían sumar uno. Cuando suman más, el exceso es el overround. Es una forma de leer el margen sin conocer las cuentas internas.

Un caso de estudio: tres resultados con cuotas 2,10, 3,40 y 3,60. Las probabilidades implícitas son 0,4762, 0,2941 y 0,2778, que suman 1,0481. El exceso es 4,81 puntos porcentuales sobre el cien por cien. Lo que suele costar es entender que esa suma no es una probabilidad de nada, sino un indicador de precio. La clase conecta con la siguiente, RTP, porque el inverso de la suma, cerca de 0,9541, es el reparto medio si el dinero se repartiera de forma proporcional.

### B61-C03 — RTP

RTP son las siglas inglesas de «return to player», retorno al jugador. Responde a una pregunta directa: de cada unidad apostada, ¿cuántas vuelven a quienes juegan en promedio? Es un cociente entre lo que se devuelve y lo que se apuesta, y se calcula como el valor esperado del pago dividido entre la apuesta. Un RTP de 0,96 significa que, en promedio y a muy largo plazo, regresan 96 unidades por cada 100 apostadas.

El detalle que la clase enfatiza es la palabra «promedio»: no promete nada sobre una sesión corta. El tropiezo habitual es creer que un RTP alto garantiza no perder. Un juego con 0,96 puede dar sesiones con pérdida total y otras con ganancia. Conecta con Valor esperado, que es la herramienta de cálculo, y con House edge, que es su complemento.

### B61-C05 — House edge

La ventaja de la casa es la otra cara del RTP. Si el RTP mide lo que vuelve, la ventaja mide lo que se queda, también en promedio y por unidad apostada. Se calcula como uno menos el RTP, o como el valor esperado negativo de la apuesta cambiado de signo. La clase insiste en que la ventaja depende de la unidad elegida: puede referirse a lo apostado, a lo arriesgado en una jugada o a la pérdida inicial.

El ejemplo clásico y seguro es la ruleta europea, con treinta y siete casillas. Si apuestas una unidad a un número y se te paga treinta y cinco a uno, ganas treinta y cinco con probabilidad uno entre treinta y siete y pierdes uno el resto. La esperanza es menos uno entre treinta y siete, unos 2,70 por ciento. Cuesta separar «ventaja» de «probabilidad de perder». Se relaciona con RTP y con Ventaja matemática y supuestos.

### B61-C07 — Hold

El hold es la parte del dinero apostado que el operador retiene en un periodo real. A diferencia de la ventaja, que es teórica, el hold se mide sobre jugadas que ya ocurrieron: se resta lo pagado a lo apostado y se divide entre lo apostado. Responde a la pregunta «¿cuánto se quedó realmente?» y siempre debe ir acompañado de su periodo y su base.

Por ejemplo, si en un periodo se apostaron diez mil unidades y se pagaron nueve mil trescientas, el hold fue del siete por ciento. Eso no dice aún si el juego se comporta como se esperaba. Lo que cuesta es resistir la tentación de llamar «ventaja» a lo que es solo un resultado. La clase prepara la comparación entre hold observado y esperado y se apoya en la distinción entre muestra y población.

### B61-C09 — Takeout

El takeout es la fracción que se detrae de un fondo común antes de repartir lo restante entre quienes ganan. Aparece en sistemas de reparto, como los pari-mutuel y algunas loterías, donde quien organiza no fija cuotas sino que reparte lo recaudado. La pregunta es cuánto se descuenta y qué queda para premios.

Un ejemplo ficticio: un fondo de cien mil unidades con un descuento del dieciséis por ciento deja ochenta y cuatro mil para repartir. Si los ganadores apostaron veinte mil, cada unidad apostada a ellos recibe 4,2. Lo que suele costar es ver que aquí el operador casi no asume riesgo: se queda con su porcentaje pase lo que pase. Conecta con Loterías: diseño (B41) y con el siguiente bloque de la secuencia, Valor esperado.

### B61-C11 — Valor esperado

Es la herramienta de cálculo de todo el bloque. El valor esperado de una variable aleatoria es el promedio al que tienden los resultados si repites el experimento muchas veces. Se obtiene multiplicando cada valor por su probabilidad y sumando. La clase lo aplica a pagos de juegos, de modo que RTP, ventaja y hold se entiendan como casos particulares.

Un caso concreto: un juego paga cero con probabilidad 0,52, una unidad con 0,30, dos con 0,13, cinco con 0,04 y veinte con 0,01. El valor esperado del pago por unidad apostada es 0,30 más 0,26 más 0,20 más 0,20, que es 0,96. Cuesta recordar que el valor esperado puede no ser un resultado posible. Conecta con B18 y prepara Pasivos, donde se pasa del promedio a la distribución completa.

### B61-C13 — Pasivos

Un pasivo es una obligación de pago. Para un operador, cada apuesta aceptada crea un posible pago futuro que depende del resultado. La clase se pregunta cuánto podría deber el operador en total y con qué probabilidad. No basta con el valor esperado: hay que mirar la forma completa de lo que podría deberse.

Imagina un libro con tres resultados donde se aceptan mil, mil quinientas y quinientas unidades, a cuotas 2,10, 3,40 y 3,60. Si gana el primer resultado el operador debe 2.100, si gana el segundo 5.100 y si gana el tercero 1.800, y en todos los casos ha recibido 3.000. Lo que cuesta es pensar en el pasivo como una cantidad que depende de un suceso. Conecta con Reservas y con Exposición.

### B61-C15 — Reservas

Las reservas son el dinero apartado para poder pagar obligaciones aunque el azar sea desfavorable. La pregunta es cuánto hace falta apartar para que la probabilidad de no poder pagar sea pequeña. La respuesta depende de la variabilidad de los pagos y del nivel de seguridad que se exija, y no solo del promedio.

Con el juego de pagos descrito en la clase de valor esperado, la desviación típica por jugada es unos 2,21 unidades. En diez mil jugadas de una unidad, la desviación típica del resultado total es unas 221 unidades y la ganancia esperada del operador es 400. Un colchón de unas 115 unidades cubre el noventa y nueve por ciento de los casos bajo una aproximación normal. Lo difícil es no confundir reserva con beneficio. Conecta con Reservas y liquidez.

### B61-C17 — Exposición

La exposición es la pérdida máxima o muy probable que el operador asume en un escenario dado. Responde a «¿cuánto podría perder si todo sale mal en este punto?». Se distingue del pasivo en que descuenta lo ya recibido: la exposición mira el resultado neto.

En el libro de tres resultados del ejemplo anterior, el operador recibe 3.000. Si gana el segundo resultado, paga 5.100 y pierde 2.100. Esa es su exposición en ese escenario. Si gana el primero, gana 900, y si gana el tercero, gana 1.200. Cuesta aceptar que una cuota con aparente margen puede dejar una exposición negativa en un resultado concreto. Conecta con Escenarios, la clase siguiente.

### B61-C19 — Escenarios

Un escenario es un resultado posible, o un conjunto de supuestos, con sus consecuencias económicas. La clase enseña a construir tablas de escenarios: qué ocurre si sale cada resultado, cuál es la probabilidad y cuál el efecto en las cuentas. De ahí se pasa a ver que el promedio ponderado de esa tabla es el valor esperado.

Con el libro de las clases anteriores, las probabilidades de cada resultado se estiman y, con ellas, se calcula la ganancia esperada del operador. La dificultad es que esas probabilidades son supuestos del modelo, no hechos. Por eso un escenario siempre se escribe junto a sus supuestos. Cierra el núcleo conceptual y conecta con Pruebas de estrés y con Correlación de resultados.

### B61-C21 — Probabilidad implícita y normalización

Esta clase vuelve sobre el overround con más cuidado. La probabilidad implícita es el inverso de la cuota. La normalización consiste en dividir cada una entre la suma para que todas sumen uno. La pregunta es qué se pierde y qué se gana al hacerlo.

En el ejemplo, las probabilidades normalizadas son 0,4543, 0,2806 y 0,2650. Pero hay otras formas de repartir el exceso, por ejemplo restar una cantidad igual a cada una, y dan resultados distintos. Lo que cuesta aceptar es que ninguna de ellas es «la» verdadera. Sirven para comparar, no para descubrir la probabilidad real de un suceso. Conecta con Overround y con la clase siguiente.

### B61-C22 — Overround y límites de interpretación

Si la clase anterior enseña a calcular, esta enseña a desconfiar con método. El overround resume un margen, pero no distingue cuánto es margen, cuánto es ajuste por riesgo y cuánto es sesgo del mercado. Tampoco dice nada cuando los resultados no son exclusivos o la lista no está completa.

Un caso de análisis: dos operadores publican overrounds de 4,81 por ciento y 6,10 por ciento. ¿El primero es más barato para quien juega? Depende de qué resultados se comparen, de si las cuotas se cobran con límites de apuesta y de si hay costos adicionales. La clase entrena a formular esas objeciones. Conecta con Transparencia de probabilidades.

### B61-C23 — RTP teórico de categorías

Muchos juegos tienen varias categorías de premio, cada una con su probabilidad y su pago. El RTP total se descompone entonces en una suma de aportes por categoría. La clase pregunta cuánto aporta cada una y por qué eso importa para la experiencia de quien juega.

En el juego de ejemplo, la categoría de pago uno aporta 0,30 al RTP, la de pago dos aporta 0,26, la de cinco aporta 0,20 y la de veinte aporta 0,20. Dos categorías con el mismo aporte no se sienten igual: la de veinte ocurre una vez entre cien. Esa diferencia es la que se estudia después como variabilidad. Conecta con Distribuciones discretas y con Distribución de pasivos.

### B61-C24 — Ventaja matemática y supuestos

Una ventaja matemática es siempre una afirmación condicionada: «si las probabilidades son estas y el generador es honesto, entonces la esperanza es esta». La clase enumera los supuestos escondidos: independencia entre jugadas, ausencia de errores, reglas que no cambian a mitad de partida.

Por ejemplo, la ventaja de la ruleta europea de 1/37 supone que cada casilla tiene la misma probabilidad. Si una rueda tuviera un defecto, la ventaja real sería otra. Lo que cuesta es notar que una cifra exacta puede descansar en supuestos inexactos. Conecta con House edge y prepara Hold observado frente al esperado, donde se contrastan datos con modelo.

### B61-C25 — Hold observado frente al esperado

Es una de las clases centrales del bloque. Responde a cuánto puede separarse el hold observado del esperado solo por azar. La idea es que el hold de una muestra tiene su propia desviación típica, que se reduce al aumentar el número de jugadas, aproximadamente con la raíz cuadrada de ese número.

Con el juego de ejemplo, de ventaja esperada del cuatro por ciento, la desviación típica del hold en diez mil jugadas es de unos 2,2 puntos porcentuales. Un hold observado del siete por ciento queda a 1,36 desviaciones del esperado: nada alarmante. Cuesta no concluir demasiado de una muestra pequeña. Conecta con Pruebas de estrés y con Costos de operación.

### B61-C26 — Takeout y fondos comunes

Vuelve al fondo común, ahora con más cuidado. La pregunta es cómo se compone el descuento: puede incluir premios acumulados para futuros sorteos, impuestos o aportes a fines definidos por una norma. Qué se incluye y qué no depende de la jurisdicción y de la fecha, y debe leerse en el texto oficial vigente.

Un ejemplo: si el dieciséis por ciento de un fondo se descuenta por completo como retención, el reparto es del ochenta y cuatro por ciento. Si parte de ese dieciséis va a otro fondo de premios, la comparación con otro sistema cambia. Lo que cuesta es comparar dos «takeouts» sin ver qué contiene cada uno. Conecta con Loterías: diseño y con Premios compartidos.

### B61-C27 — Premios compartidos y riesgo agregado

En muchos sorteos, un premio se divide entre quienes aciertan. La consecuencia es contraintuitiva: el valor esperado de un tique depende de cuánta gente juega los mismos números. La clase estudia cómo cambia el reparto cuando hay ganadores múltiples y qué riesgo agregado queda para quien organiza.

Con un premio de diez mil unidades y cuatro ganadores, cada uno recibe 2.500. Con un solo ganador recibiría los diez mil enteros. El valor esperado por tique, entonces, no es una constante. Cuesta incorporar que el comportamiento de los demás participa en la cuenta. Conecta con Takeout y con Correlación de resultados.

### B61-C28 — Distribución de pasivos

Aquí se pasa del promedio al reparto completo. La distribución de pasivos es la tabla o curva que dice con qué probabilidad el operador deberá pagar cada cantidad. La pregunta es qué forma tiene: simétrica, con cola larga, con saltos.

Si cada jugada paga en promedio 0,96 con desviación típica 2,21, el total de miles de jugadas se parece a una campana, por el teorema central del límite. Pero con pocas jugadas y un premio grande la distribución tiene una cola larga a la derecha. Lo que cuesta es decidir cuándo vale la aproximación normal. Conecta con Distribuciones discretas y con Reservas y liquidez.

### B61-C29 — Reservas y liquidez

Tener reservas no es lo mismo que tener liquidez. Una reserva puede existir en los libros pero no estar disponible a tiempo para pagar un premio. La clase distingue entre solvencia, que mira el total, y liquidez, que mira el calendario de pagos.

Un caso: un operador tiene suficiente patrimonio, pero un premio alto debe pagarse en tres días y sus fondos están inmovilizados. Puede ser solvente e iliquido a la vez. Cuesta ver que el tiempo es una variable más. Conecta con Reservas y con Pruebas de estrés, que ponen a prueba ambas dimensiones.

### B61-C30 — Correlación de resultados

Si las apuestas fueran independientes, el riesgo total crecería con la raíz cuadrada del número de apuestas. Pero en la práctica muchas dependen del mismo suceso: mil personas apostando al mismo partido no son mil sorteos distintos. La correlación mide cuánto se mueven juntas dos variables.

En un ejemplo con dos apuestas de desviación típica 2,21 cada una, la desviación típica de la suma es 3,13 si son independientes, 3,83 si la correlación es 0,5 y 4,43 si es perfecta. Lo que cuesta es notar que diversificar solo ayuda cuando hay independencia. Conecta con Escenarios y con Pruebas de estrés.

### B61-C31 — Costos de operación y beneficio neto

El hold es un ingreso bruto. Para llegar al beneficio hay que restar costos: personal, tecnología, comisiones, impuestos y otros gastos que dependen de la normativa de cada lugar. La clase trabaja el paso del hold al beneficio neto y la diferencia entre margen bruto y margen neto.

Con un ejemplo ficticio, un operador con un millón de unidades apostadas y un hold del cuatro por ciento tiene un ingreso de 40.000. Si sus costos son de 25.000, el beneficio es de 15.000, y una variación de medio punto en el hold, 5.000 unidades, cambia el resultado en un tercio. Cuesta recordar que un margen pequeño es sensible. Conecta con Hold observado frente al esperado.

### B61-C32 — Pruebas de estrés

Una prueba de estrés lleva el modelo a un caso extremo pero verosímil y pregunta si la organización sobrevive. Puede ser una racha de premios altos, un error en las probabilidades publicadas o un hundimiento en la recaudación. La clase enseña a formularlas con supuestos explícitos.

Con el libro de tres resultados, el estrés es que gane el resultado más caro: la pérdida es de 2.100 sobre 3.000 recaudados. Si un error de configuración subiera el RTP real de 0,96 a 0,98 en un millón de unidades apostadas, el costo adicional sería de 20.000. Cuesta fijar qué es «extremo». Conecta con Escenarios y Reservas.

### B61-C33 — Transparencia de probabilidades

La transparencia pregunta qué información debe estar al alcance de quien juega para decidir con conocimiento: probabilidades, pagos, RTP, reglas de reparto. La clase compara información útil con información decorativa, y estudia cómo se verifica que lo publicado se corresponde con lo que ocurre.

Un caso de análisis: una ficha dice «hasta el noventa y ocho por ciento de retorno». Esa frase no informa del promedio, solo de un máximo posible. La clase enseña a pedir la cifra con su definición, su periodo y su fuente. Lo difícil es separar lo que una norma exige de lo que sería deseable. Conecta con Overround y con Evaluación de escenarios de protección.

### B61-C34 — Evaluación de escenarios de protección

Una medida de protección busca reducir daños: límites, avisos, pausas, información clara. La pregunta es cómo se evalúa si una medida funciona sin atribuirle efectos que no tiene. La clase trabaja con escenarios y supuestos, no con resultados garantizados.

Por ejemplo, un límite de depósito mensual puede acotar la pérdida máxima de una persona. Pero su efecto real depende de quién lo activa, de si se puede eludir y de si la gente lo conoce. Cuesta resistir las conclusiones tajantes con datos escasos. Conecta con Transparencia de probabilidades y con los bloques de conducta del programa.

### B61-C35 — Revisión de evidencia de modelos propietarios

Un modelo propietario es aquel cuyas fórmulas y datos no se publican. La clase enseña a revisarlos sin acceder a ellos: qué documentación se puede pedir, qué comprobaciones externas son posibles, qué señales de alerta existen y cómo se separa la afirmación de la evidencia.

Un caso: un proveedor asegura que su generador es «imparcial». Se puede pedir un informe de pruebas, la descripción del método y el tamaño de la muestra, y comparar frecuencias observadas con las esperadas. Cuesta aceptar que no poder ver un modelo no es motivo para creer ni para descreer. Cierra el bloque y reúne la lógica de todas las anteriores.

## Conceptos clave paso a paso

### De la cuota a la probabilidad implícita

Empecemos por lo más cotidiano. Una cuota decimal dice cuántas unidades se cobran en total por cada unidad apostada si el resultado sale. Si la cuota es 2,00, apostar una unidad y acertar devuelve dos: tu unidad más una ganancia de otra. Piensa ahora en la pregunta inversa: ¿qué probabilidad tendría que tener el resultado para que esa cuota fuera justa? Justa significa que, en promedio, ni tú ni el operador ganáis. Si la cuota es dos y la probabilidad es un medio, la esperanza es cero. Por eso se llama probabilidad implícita a uno dividido entre la cuota.

En símbolos, si la cuota se llama $c$, la probabilidad implícita es $q = 1/c$. Con la cuota 2,10, queda 0,4762. No es una probabilidad que alguien haya medido: es la que haría justa esa cuota. Cuando los resultados son exclusivos y cubren todas las posibilidades, las probabilidades reales suman uno. Si las implícitas suman más, la diferencia es el overround.

### Qué mide el overround y qué no

El overround es la suma de las probabilidades implícitas menos uno. En nuestro ejemplo, 1,0481 menos uno es 0,0481, o 4,81 por ciento. Una imagen útil es la de una balanza de dos platillos con pesas ligeramente trucadas: la suma de lo que parece «justo» supera lo posible, y esa holgura es el precio del servicio. La imagen tiene un límite: el exceso no siempre es solo ganancia. Puede cubrir también la incertidumbre del operador sobre las probabilidades reales y el desequilibrio de las apuestas recibidas.

Hay otra lectura. Si el dinero apostado se repartiera en proporción a las probabilidades implícitas, el operador devolvería en promedio uno dividido entre la suma, es decir, 0,9541. Es una cifra comparable con un RTP, pero solo bajo ese supuesto de reparto. Sin él, es una aproximación.

### El RTP y la ventaja como dos caras de una moneda

Para un juego en el que cada jugada tiene una apuesta fija, el RTP es el pago esperado dividido entre la apuesta. Si el pago esperado por unidad es 0,96, el RTP es 0,96. La ventaja de la casa, o house edge, es uno menos el RTP: 0,04, cuatro por ciento. Son dos formas de decir lo mismo. La ventaja cuenta lo que se queda el organizador y el RTP lo que regresa.

Un matiz importante: «por unidad apostada» no es «por unidad arriesgada» ni «por sesión». Si dos juegos tienen la misma ventaja pero uno se juega diez veces más rápido, quien juega pierde en promedio diez veces más por hora. La ventaja es una tasa por apuesta, no una pérdida por tiempo. Siempre hay que decir cuál es el denominador.

### Hold: lo que realmente se quedó

El hold se define igual que la ventaja, pero con datos reales: hold igual a apostado menos pagado, todo dividido entre apostado. La diferencia está en la naturaleza del número. La ventaja es un parámetro del juego. El hold es un resultado de una muestra. Si lanzas una moneda mil veces, la probabilidad de cara es un medio, pero la proporción observada rara vez será exactamente un medio. Igual ocurre con el hold: oscila en torno a la ventaja.

¿Cuánto oscila? La desviación típica del resultado de una jugada, que llamaremos $\sigma$, mide la dispersión. Con $n$ jugadas independientes, la desviación típica del hold es $\sigma/\sqrt{n}$. La raíz cuadrada importa mucho: para dividir la dispersión por diez hay que multiplicar las jugadas por cien. Esa ley explica por qué una muestra pequeña puede mostrar holds muy alejados de la ventaja sin que nada raro ocurra.

### Takeout: cuando el operador no fija cuotas

En un fondo común, quienes participan aportan a un bote y el operador detrae un porcentaje antes de repartir. Ese porcentaje es el takeout. Lo que sobra se divide entre quienes ganan, y el pago por unidad depende de cuánta gente haya acertado. Por eso nadie puede saber con exactitud el pago antes de cerrar el fondo.

La consecuencia matemática es llamativa. Para el operador, el ingreso es casi determinista: el porcentaje del bote. El riesgo de quien participa, en cambio, es doble: el azar del resultado y la incertidumbre de cuánta gente más habrá acertado. En términos de valor esperado, el RTP medio de un fondo es uno menos el takeout, aunque el RTP de un tique concreto dependa de esas otras personas.

### Valor esperado, varianza y desviación típica

El valor esperado de una variable discreta $X$ es la suma de cada valor por su probabilidad. Si la tabla de pagos es la de nuestro ejemplo, el cálculo es 0·0,52 + 1·0,30 + 2·0,13 + 5·0,04 + 20·0,01 = 0,96. La varianza mide cuánto se alejan los valores de ese promedio. Se calcula como el valor esperado de $X^2$ menos el cuadrado del valor esperado de $X$. En el ejemplo, el valor esperado de $X^2$ es 5,82 y el cuadrado del esperado es 0,9216, de modo que la varianza es 4,8984 y la desviación típica es 2,2132.

Fíjate en que el promedio es menor que uno y la desviación típica supera dos. Esa disparidad explica por qué una sesión corta no se parece a un promedio. Los pagos de veinte unidades, aunque raros, inflan la dispersión.

### De los pagos a los pasivos

Un pasivo es una deuda posible. Para un operador que acepta apuestas, hay dos formas de contar. La bruta es el pago total que haría si ocurriera cada resultado. La neta resta lo ya recaudado. La exposición es la neta del peor escenario o de un escenario elegido. Un libro bien equilibrado no es el que tiene cuotas generosas, sino el que no deja un resultado con una pérdida desproporcionada.

Una analogía: un paraguas compartido. Mientras no llueva, nadie lo usa. El operador necesita saber cuántos paraguas hay prometidos en el día que llueva. La analogía falla en que el operador, a diferencia de un paraguas, puede ajustar sus precios y sus límites según lo que va recibiendo.

### Reservas, liquidez y solvencia

Las reservas se dimensionan para un nivel de seguridad. Si se acepta que la pérdida total en un periodo siga aproximadamente una distribución normal, se puede fijar la reserva como un múltiplo de la desviación típica menos la ganancia esperada. Con una confianza del noventa y nueve por ciento, el múltiplo es de unos 2,33. Es una receta simplificada: las colas reales suelen ser más pesadas, y ahí se rompe la aproximación.

La liquidez añade un reloj. Tener dinero en una cuenta inmovilizada no sirve para pagar mañana. Por eso se estudian por separado la solvencia, que mira el total de activos frente a pasivos, y la liquidez, que mira cuánto puede movilizarse y cuándo.

### Correlación y riesgo agregado

La varianza de una suma de variables no es la suma de las varianzas cuando están correlacionadas. Para dos variables con la misma desviación típica $\sigma$ y correlación $\rho$, la desviación típica de la suma es $\sigma\sqrt{2(1+\rho)}$. Si $\rho=0$, es $\sigma\sqrt{2}$. Si $\rho=1$, es $2\sigma$. La diferencia entre ambas, para $\sigma=2{,}21$, va de 3,13 a 4,43. Es la razón por la que mil apuestas sobre un mismo suceso son más peligrosas que mil apuestas sobre mil sucesos.

### Pruebas de estrés y escenarios

Un escenario ordinario usa probabilidades centrales. Un escenario de estrés usa valores adversos pero posibles. La técnica es la misma: se cambian supuestos y se recalcula. Se buscan tres cosas: qué pérdida resulta, si hay reservas suficientes y qué supuesto mueve más el resultado. Esta última pregunta, la sensibilidad, suele ser la más reveladora. Muchas veces una cifra pequeña, como un error de dos puntos en el RTP, tiene un efecto más grande que un suceso dramático.

### Transparencia, protección y modelos propietarios

Las tres últimas ideas son más de método que de fórmula. La transparencia es la calidad de lo que se comunica: la cifra está definida, tiene fuente y periodo, y puede contrastarse. La protección se evalúa con escenarios y con evidencia, sin prometer más de lo que los datos permiten. Y los modelos propietarios se revisan por sus efectos observables y por su documentación, no por fe. En los tres casos se aplica la misma pregunta: ¿qué dato, si existiera, cambiaría mi opinión?

## Ejemplos guiados

Todos los números de esta sección se calcularon ejecutando código en Python con la biblioteca estándar. Los casos son ficticios.

### Ejemplo 1. Del conjunto de cuotas al overround

**Enunciado.** Un operador ficticio ofrece tres resultados exclusivos y exhaustivos con cuotas decimales 2,10, 3,40 y 3,60. Calcula las probabilidades implícitas, el overround y las probabilidades normalizadas.

**Paso 1.** Se calcula 1/2,10 = 0,47619, 1/3,40 = 0,29412 y 1/3,60 = 0,27778.

**Paso 2.** Se suman: 0,47619 + 0,29412 + 0,27778 = 1,04809. El overround es 0,04809, es decir, 4,81 por ciento.

**Paso 3.** Se normaliza dividiendo cada una entre 1,04809: 0,45434, 0,28062 y 0,26503. Suman uno.

**Paso 4.** Cuotas justas bajo esa normalización: 1/0,45434 = 2,201, 1/0,28062 = 3,564 y 1/0,26503 = 3,773. Quien ofrece 2,10 en lugar de 2,201 cobra implícitamente la diferencia.

**Lectura.** La normalización proporcional es una convención. Otra, por ejemplo restar la misma cantidad a cada probabilidad, daría cifras algo distintas. Sirve para comparar entre operadores, no para afirmar cuál es la probabilidad real.

```python
cuotas = [2.10, 3.40, 3.60]
q = [1 / c for c in cuotas]
s = sum(q)
print([round(x, 5) for x in q], round(s, 5), round(s - 1, 5))
print([round(x / s, 5) for x in q])
print([round(s * c, 4) for c in cuotas])
```

### Ejemplo 2. RTP, ventaja y variabilidad de un juego de pagos por categorías

**Enunciado.** Un juego ficticio, con apuesta de una unidad, paga cero con probabilidad 0,52, uno con 0,30, dos con 0,13, cinco con 0,04 y veinte con 0,01. Calcula el RTP, la ventaja y la desviación típica de cada jugada. Después, para diez mil jugadas, calcula el hold esperado, su desviación típica y la probabilidad de que el operador pierda dinero en el periodo.

**Paso 1.** Las probabilidades suman 0,52 + 0,30 + 0,13 + 0,04 + 0,01 = 1,00. Es una tabla válida.

**Paso 2.** El RTP es 0,30 + 0,26 + 0,20 + 0,20 = 0,96. La ventaja es 0,04.

**Paso 3.** El valor esperado del cuadrado del pago es 0,30 + 0,52 + 1,00 + 4,00 = 5,82. La varianza es 5,82 - 0,9216 = 4,8984 y la desviación típica es 2,2132.

**Paso 4.** En diez mil jugadas, el resultado esperado del operador es 10.000 · 0,04 = 400. La desviación típica del total es 2,2132 · 100 = 221,32, y la del hold es 0,0221, unos 2,2 puntos porcentuales.

**Paso 5.** Con una aproximación normal, la probabilidad de que el operador termine con pérdida es la de que el resultado quede por debajo de cero, es decir, a 400/221,32 = 1,81 desviaciones del promedio: unos 3,5 por ciento. Con cien jugadas es de 43 por ciento, y con un millón es despreciable.

**Lectura.** El mismo juego es una moneda al aire con pocas jugadas y casi una certeza con muchas. La ley de la raíz cuadrada explica la transición. Una simulación de un millón de jugadas con semilla fija dio un hold de 0,0382, a 0,8 desviaciones típicas del valor teórico de 0,04, coherente con el azar.

```python
from fractions import Fraction as F
import math
g = [(F(52,100),0),(F(30,100),1),(F(13,100),2),(F(4,100),5),(F(1,100),20)]
rtp = sum(p*x for p,x in g)
var = sum(p*x*x for p,x in g) - rtp**2
sd = math.sqrt(var)
n = 10000
print(float(rtp), float(var), sd, 1-float(rtp))
print(n*0.04, sd*math.sqrt(n), sd/math.sqrt(n))
z = (n*0.04)/(sd*math.sqrt(n))
print(0.5*math.erfc(z/math.sqrt(2)))
```

### Ejemplo 3. ¿Es sospechoso un hold observado del siete por ciento?

**Enunciado.** Con el mismo juego, en diez mil jugadas se observa un hold del siete por ciento. ¿Es una desviación grande respecto del cuatro por ciento esperado? ¿Y si hubieran sido mil jugadas con un hold del nueve por ciento?

**Paso 1.** En diez mil jugadas la desviación típica del hold es 0,0221. La diferencia observada es 0,07 - 0,04 = 0,03, que son 0,03/0,0221 = 1,36 desviaciones típicas. Un valor así aparece con frecuencia por puro azar.

**Paso 2.** En mil jugadas la desviación típica es 2,2132/√1000 = 0,0700. La diferencia 0,09 - 0,04 = 0,05 son 0,71 desviaciones típicas. Menos sospechoso aún, a pesar de que el porcentaje parezca mayor.

**Paso 3.** Para decir que algo es anómalo se necesitaría una diferencia de, al menos, unas dos desviaciones típicas. En diez mil jugadas, un hold fuera de la banda aproximada de -0,3 a 8,3 por ciento sería anómalo con el criterio habitual de noventa y cinco por ciento.

**Lectura.** Comparar porcentajes sin su tamaño de muestra es engañoso. Un hold del nueve por ciento con mil jugadas es menos raro que uno del siete por ciento con diez mil. Esto no prueba que el juego sea correcto, solo que esas muestras no bastan para decir lo contrario.

```python
sd = 2.2132329
for n, h in ((10000, 0.07), (1000, 0.09)):
    print(n, (h - 0.04) / (sd / n**0.5))
n = 10000
print(0.04 - 1.96*sd/n**0.5, 0.04 + 1.96*sd/n**0.5)
```

### Ejemplo 4. Un fondo común con takeout

**Enunciado.** Un fondo ficticio recauda 100.000 unidades y el takeout es del dieciséis por ciento. Los ganadores han apostado en total 20.000 unidades. ¿Cuánto cobra cada unidad apostada a un ganador? ¿Y si los ganadores hubieran apostado 40.000?

**Paso 1.** Se detrae 100.000 · 0,16 = 16.000. Quedan 84.000 para repartir.

**Paso 2.** Con 20.000 apostadas a los ganadores, el pago por unidad es 84.000/20.000 = 4,2 unidades, incluida la apuesta.

**Paso 3.** Con 40.000, sería 84.000/40.000 = 2,1. Más gente acertando divide el mismo bote entre más.

**Lectura.** El operador cobra 16.000 en ambos casos. Lo que cambia es lo que recibe cada ganador, y esa incertidumbre la soporta quien juega. El RTP medio del fondo es 0,84, pero el de un tique concreto depende de cuántas personas más acierten.

```python
pool, t = 100000, 0.16
for ganadores in (20000, 40000):
    print(ganadores, pool*(1-t)/ganadores)
```

### Ejemplo 5. Pasivos, exposición y correlación

**Enunciado.** Con las cuotas del primer ejemplo se aceptan 1.000 unidades al resultado A, 1.500 al B y 500 al C. Calcula el pasivo y el resultado del operador según cuál salga. Después, calcula cuánto crece la dispersión de dos apuestas iguales según su correlación.

**Paso 1.** Se recaudan 3.000. Si gana A, se pagan 1.000 · 2,10 = 2.100; el operador gana 900. Si gana B, 1.500 · 3,40 = 5.100; el operador pierde 2.100. Si gana C, 500 · 3,60 = 1.800; gana 1.200.

**Paso 2.** La exposición en el peor escenario, el resultado B, es una pérdida de 2.100, el setenta por ciento de lo recaudado. Un libro con cuotas con margen no está automáticamente protegido: depende de cómo se reparte el dinero.

**Paso 3.** Para dos apuestas con desviación típica 2,2132, la desviación típica de la suma es 3,13 si son independientes, 3,83 con correlación 0,5 y 4,43 con correlación 1.

**Lectura.** La exposición mira un escenario, la dispersión mira el conjunto. Ambas deben revisarse. Con apuestas muy concentradas en un resultado, el operador puede perder aun con overround positivo.

```python
st = {"A": (1000, 2.10), "B": (1500, 3.40), "C": (500, 3.60)}
tot = sum(v[0] for v in st.values())
for k, (s, c) in st.items():
    print(k, s*c, tot - s*c)
sd = 2.2132329
for rho in (0, 0.5, 1):
    print(rho, (2*sd**2*(1+rho))**0.5)
```

### Ejemplo 6. Reservas y prueba de estrés

**Enunciado.** Con el juego del segundo ejemplo y diez mil jugadas, ¿qué reserva cubre el noventa y nueve por ciento de los casos? ¿Qué pasaría si el RTP real fuera 0,98 en lugar de 0,96 sobre un millón de unidades apostadas?

**Paso 1.** El múltiplo para el noventa y nueve por ciento unilateral es 2,326. La pérdida cubierta es 2,326 · 221,32 - 400 = 114,8 unidades.

**Paso 2.** Si el RTP real fuera 0,98, la ventaja baja de 0,04 a 0,02. En un millón de unidades apostadas, el ingreso esperado baja de 40.000 a 20.000, una diferencia de 20.000.

**Paso 3.** Si los costos son de 25.000 como en el ejemplo de las clases, un hold de 0,04 deja 15.000 de beneficio y uno de 0,02 deja una pérdida de 5.000.

**Lectura.** Un error pequeño en un parámetro convierte un beneficio en pérdida. Por eso las pruebas de estrés buscan los supuestos más sensibles. Nótese además que la reserva de 114,8 se calcula sobre el ingreso y los pagos, no sobre los costos fijos.

```python
sd = 2.2132329
n = 10000
print(2.326*sd*n**0.5 - n*0.04)
print(1e6*0.04, 1e6*0.02, 1e6*0.04-25000, 1e6*0.02-25000)
```

## Errores frecuentes y malentendidos

El primer error es tratar la suma de probabilidades implícitas como si fuera una probabilidad. Una suma de 1,0481 no significa que haya un 104,81 por ciento de nada. Es un indicador de precio. Quien la lee como probabilidad empieza a razonar con números que no existen.

El segundo es creer que el overround es el beneficio del operador. El overround es una holgura en los precios; el beneficio depende de cuánto se apostó a cada resultado, de cómo salió el azar y de los costos. Un libro con overround positivo puede cerrar con pérdida, como se vio en el ejemplo del resultado B.

El tercero es mezclar las tres lecturas. Si alguien dice «el RTP fue del noventa y cuatro por ciento este mes», la cifra es de la lente observada y no del RTP teórico. Si dice «el hold del trimestre fue del cuatro por ciento», eso no es la ventaja del juego, sino un resultado muestral. Y si se habla de «ganancias», cuidado: puede ser bruto o neto.

El cuarto es olvidar el denominador. Un RTP de 0,96 puede referirse a lo apostado o a lo depositado. Esas bases dan cifras distintas porque quien juega puede reapostar sus ganancias. Siempre hay que escribir junto al porcentaje de qué es.

El quinto es leer un hold observado sin su margen de azar. Un hold del siete por ciento no es «el doble» de uno del cuatro por ciento en un sentido útil si las muestras son pequeñas. La pregunta correcta es cuántas desviaciones típicas hay de diferencia, no cuántos puntos.

El sexto es creer que un RTP alto es una garantía para quien juega. Un RTP de 0,96 es compatible con perderlo todo en una sesión corta. El promedio solo habla de muchas jugadas, y quien juega rara vez vive en el largo plazo.

El séptimo es suponer independencia donde hay correlación. Mil personas apostando al mismo suceso no son mil experimentos separados. Aplicar la raíz cuadrada del número de apuestas a ese caso subestima mucho el riesgo.

El octavo es confundir reserva con beneficio, y solvencia con liquidez. Una reserva no es un dinero disponible para repartir, y un patrimonio grande no paga un premio si está inmovilizado.

El noveno es creer que un modelo opaco es un mal modelo, o que es uno bueno. Un modelo propietario no es ni lo uno ni lo otro por sí mismo: lo que cuenta es la evidencia que lo respalda, y si esa evidencia se puede contrastar.

El décimo es olvidar que todos estos números dependen de jurisdicción, fecha y texto vigente. Un porcentaje de retorno mínimo o un descuento sobre un fondo no es universal. Antes de citarlo, hay que consultar la norma o el documento oficial aplicable.

## Glosario bilingüe

| Término | Inglés | Idea en una frase |
|---|---|---|
| Operador | operator | Quien organiza el juego o el mercado y asume sus obligaciones de pago. |
| Cuota decimal | decimal odds | Número por el que se multiplica la apuesta para saber el cobro total si se acierta. |
| Probabilidad implícita | implied probability | Uno dividido entre la cuota; la probabilidad que haría justa esa cuota. |
| Overround | overround | Exceso sobre uno de la suma de probabilidades implícitas. |
| Normalización | normalisation | Dividir cada probabilidad entre su suma para que den uno. |
| RTP | return to player | Retorno esperado por unidad apostada. |
| Ventaja de la casa | house edge | Uno menos el RTP; lo que se queda el operador por unidad apostada. |
| Hold | hold | Fracción de lo apostado que el operador retuvo en un periodo real. |
| Takeout | takeout | Porcentaje que se detrae de un fondo común antes de repartirlo. |
| Valor esperado | expected value | Promedio de una variable ponderado por sus probabilidades. |
| Pasivo | liability | Obligación de pago, posible o cierta. |
| Reserva | reserve | Dinero apartado para afrontar pagos adversos. |
| Exposición | exposure | Pérdida neta del operador en un escenario. |
| Escenario | scenario | Conjunto de supuestos y resultado económico asociado. |
| Correlación | correlation | Medida de cuánto se mueven juntas dos variables. |
| Prueba de estrés | stress test | Cálculo bajo supuestos adversos pero verosímiles. |
| Liquidez | liquidity | Capacidad de convertir recursos en dinero disponible a tiempo. |
| Modelo propietario | proprietary model | Modelo cuyas fórmulas o datos no se publican. |

## Al terminar podrás

Al terminar el bloque podrás convertir un conjunto de cuotas en probabilidades implícitas, calcular el overround y explicar por qué normalizar es una convención y no un descubrimiento. Sabrás distinguir con claridad el RTP, la ventaja, el hold y el takeout, y decir de cuál de las tres lecturas, teórica, observada o contable, viene una cifra concreta.

Podrás calcular el valor esperado y la desviación típica de un juego con pagos por categorías, y usar la ley de la raíz cuadrada para decidir si un hold observado se aparta del esperado más de lo que el azar permite. Sabrás construir la tabla de pasivos de un libro sencillo, hallar la exposición por escenario y explicar por qué un margen positivo no protege de una concentración de apuestas.

También sabrás dimensionar con una aproximación razonable una reserva para un nivel de seguridad, distinguir solvencia de liquidez, mostrar cómo la correlación aumenta el riesgo agregado y diseñar una prueba de estrés con supuestos explícitos. Por último, podrás hacer preguntas útiles a una ficha informativa o a un modelo opaco, sin dar por cierta ni por falsa una afirmación sin evidencia.

## El hilo entre las clases

Las diez primeras clases forman una cadena. El overround y el RTP son los dos puntos de partida: uno mira desde las cuotas, el otro desde los pagos. La ventaja de la casa los une, porque es el complemento del RTP. El hold toma esa cifra y la lleva a la realidad de una muestra, y el takeout muestra la misma lógica en sistemas donde nadie fija cuotas. El valor esperado es la herramienta que sostiene todo lo anterior, y los pasivos, las reservas, la exposición y los escenarios cambian la pregunta del promedio al riesgo.

Las quince clases siguientes vuelven sobre cada nudo con más cuidado. La probabilidad implícita y sus límites afinan la lectura del overround. El RTP por categorías abre el RTP en sus piezas. La ventaja y sus supuestos preparan el contraste de hold observado frente al esperado. Los fondos comunes se enlazan con premios compartidos, donde el valor esperado depende de las demás personas. La distribución de pasivos, las reservas y la liquidez, junto con la correlación, completan la visión del riesgo, y los costos y el beneficio neto cierran la cuenta.

Las cuatro clases finales cambian de plano: pasan de calcular a evaluar. Las pruebas de estrés, la transparencia, los escenarios de protección y la revisión de modelos propietarios son formas de examinar lo que se afirma. Mirado en conjunto, el hilo es siempre el mismo: toda cifra se acompaña de su definición, su base, su periodo y su margen de incertidumbre.

Este bloque enlaza también hacia atrás y hacia adelante. Hacia atrás, usa las distribuciones de B19 y la lógica del diseño de sorteos de B41. Hacia adelante, sus métricas serán el vocabulario con el que otros bloques de regulación, de conducta y de mercados analicen casos más complejos. Quien salga de aquí sabiendo leer una ficha técnica con las tres lentes podrá seguir esos bloques con mucha más soltura.

## Debates abiertos y límites

El primer límite es que casi todo lo que se calcula aquí supone independencia entre jugadas y probabilidades conocidas. En la realidad, las probabilidades de un mercado de resultados deportivos o de eventos son estimaciones, y los comportamientos de las personas modifican los datos. Por eso las cifras de este bloque son aproximaciones útiles, no verdades.

Un debate abierto es qué hacer con la normalización de probabilidades. Existen varios métodos para repartir el overround entre los resultados, y en la literatura se discute cuál refleja mejor las probabilidades verdaderas. Aquí se usa el más simple porque enseña bien, pero no se afirma que sea el mejor. Consulta fuentes primarias antes de usar otro en un trabajo serio.

Otro debate es cuánta información debe exigirse. Algunas posturas consideran que publicar el RTP basta; otras sostienen que también debe publicarse su dispersión y la frecuencia de premios. La respuesta depende de qué se quiera proteger y de qué evidencia sobre su efecto exista, y no puede darse aquí de manera general.

Hay límites jurídicos y de jurisdicción. Los porcentajes mínimos de retorno, los descuentos permitidos sobre fondos y las obligaciones de reserva dependen de cada país y de cada fecha. Este bloque explica métodos, no cita normas. Si necesitas una norma, debes leer el texto oficial vigente.

Por último, está el límite de los modelos opacos. Revisar un modelo propietario sin acceder a él obliga a trabajar con evidencia indirecta. Eso es útil, pero no equivale a una auditoría completa. La inteligencia artificial y la computación cuántica tampoco permiten predecir sorteos genuinamente aleatorios, aunque alguien lo anuncie. Y nada de esto es una recomendación de apuesta, de inversión ni de asesoría tributaria.

## Cómo estudiar el bloque

Conviene estudiar en tres vueltas. En la primera, lee cada clase buscando solo el vocabulario: qué significa cada palabra y de qué lente viene. En la segunda, rehaz a mano los ejemplos de esta guía, cambiando una cifra cada vez y prediciendo antes el efecto. En la tercera, escribe una ficha de una página con tus propias palabras para cada una de las diez primeras ideas.

Una buena práctica es mantener una tabla personal con cuatro columnas: cifra, definición, base y lente. Cada vez que veas un porcentaje en un texto, anótalo ahí. Con el tiempo notarás que muchas discusiones se resuelven con esa sola tabla.

Usa el código como cuaderno de comprobación. Antes de ejecutar un fragmento, estima el resultado en voz alta. Después, compara. Si la diferencia es grande, no cambies el código a ciegas: busca primero qué supuesto distinto hiciste.

Para las clases de riesgo, practica con tablas pequeñas de tres o cuatro escenarios. Dibuja el pasivo, la exposición y la reserva. Cuando una cifra te sorprenda, cambia un supuesto y observa. Esa sensibilidad es la habilidad central del bloque.

Por último, practica la lectura crítica con textos inventados por ti: una ficha con «retorno de hasta el noventa y ocho por ciento», un titular con «ganancias récord». Escribe tres preguntas que harías a cada uno. Así entrenas el hábito que más se transfiere a otros bloques.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando seas capaz de hacer, sin mirar apuntes, lo siguiente. Dado un conjunto de cuotas, calcular las probabilidades implícitas, el overround y las probabilidades normalizadas. Dada una tabla de pagos, calcular el RTP, la ventaja, la varianza y la desviación típica. Dado un hold observado y un número de jugadas, decir cuántas desviaciones típicas lo separan del esperado y qué conclusión se puede o no se puede sacar.

Además, debes saber explicar con palabras propias la diferencia entre ventaja, hold y beneficio, y entre solvencia y liquidez. Debes poder construir una tabla de pasivos y exposición para un libro de tres resultados y señalar el escenario más costoso. Debes saber mostrar con un cálculo cómo la correlación aumenta el riesgo agregado.

Debes poder diseñar una prueba de estrés sencilla, con supuestos escritos y una conclusión que dependa de ellos. Y debes saber formular al menos cinco preguntas útiles para evaluar una ficha de probabilidades o un modelo propietario. Con la autoevaluación del bloque, apunta a resolver correctamente al menos ocho de las diez preguntas antes de pasar al siguiente. Recuerda que esta guía es temario revisado, y que ninguna clase del bloque está aún desarrollada ni revisada por una persona ajena al proyecto.

## Referencias

- Feller, W., *An Introduction to Probability Theory and Its Applications*, volumen 1. Obra clásica sobre probabilidad discreta, valor esperado y variabilidad; consulta en línea no verificada.
- Ross, S. M., *A First Course in Probability*. Manual de introducción con valor esperado, varianza y teorema central del límite; consulta en línea no verificada.
- Wilmott, P., *Paul Wilmott Introduces Quantitative Finance*. Texto de introducción al riesgo y a las reservas desde las matemáticas financieras; consulta en línea no verificada.
- Texto oficial vigente de la norma aplicable en cada jurisdicción para porcentajes de retorno, fondos y reservas: debe consultarse en la fuente primaria y verificar su vigencia; consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B60 Mercados de predicción](../B60/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B62 Economía de plataformas →](../B62/README.md)**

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
