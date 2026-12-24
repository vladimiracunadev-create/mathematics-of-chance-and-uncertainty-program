<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 48 — Máquinas y juegos electrónicos

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 206 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-206-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B47 Juegos de cartas](../B47/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B49 Casinos digitales →](../B49/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 48 — Máquinas y juegos electrónicos](../../assets/diagramas/bloques/B48.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia por dentro un tipo de producto que casi todo el mundo ha visto por fuera: una máquina o un juego electrónico cuyo resultado depende del azar. Piensa en una pantalla con rodillos, en una ruleta que gira sola o en una tarjeta digital que se rasca con el dedo. Detrás de la animación hay matemática, código y reglas. El bloque te enseña a leer esas tres capas.

La pregunta de fondo es sencilla: ¿cómo se construye un juego electrónico para que sea justo, medible y verificable? Justo quiere decir que el resultado no se manipula en el momento. Medible quiere decir que se puede calcular cuánto devuelve el juego a largo plazo. Verificable quiere decir que una persona ajena al fabricante puede comprobar que el juego hace lo que dice.

Para responderla, el bloque recorre un camino muy ordenado. Empieza por el generador de números aleatorios, que es la fuente del azar. Sigue con la tabla de premios, que traduce cada número en un pago. Con esas dos piezas se calcula el retorno teórico, que se abrevia RTP, del inglés *return to player*. Después se estudia cuánto se mueven los resultados alrededor de ese promedio, y eso lleva a la volatilidad y a la frecuencia de pago.

La segunda parte del bloque mira lo que rodea al cálculo. ¿Cómo se prueba que el generador no tiene sesgos? ¿Cómo se certifica un juego? ¿Qué se registra de cada partida? ¿Qué pasa cuando se cambia una tabla de premios? ¿Cómo influye el diseño de la pantalla en lo que la persona cree que pasa? Estas preguntas mezclan estadística, ingeniería de software y protección del consumidor.

Hay una advertencia que conviene hacer desde el principio. Este programa es de aprendizaje e investigación. No es una plataforma de apuestas, no recomienda jugar y no ofrece trucos para ganar. Un juego de azar bien construido tiene un retorno teórico por debajo del cien por cien, y ninguna técnica del bloque cambia eso. Lo que sí hace el bloque es darte herramientas para entender, auditar y criticar estos sistemas con rigor.

El enfoque es el de una persona que analiza el producto: una estudiante de matemáticas, un ingeniero de software, una persona que trabaja en cumplimiento normativo o alguien que investiga el diseño de interfaces. Verás cifras, pero siempre sobre juegos ficticios inventados para enseñar. No encontrarás datos de productos reales, ni porcentajes de ningún operador, ni afirmaciones sobre normas concretas. Cuando un dato dependa de una jurisdicción, de una fecha o de un texto vigente, el bloque te dirá que debes consultar la fuente primaria.

Una nota sobre el estado del trabajo. El temario de las veintiséis clases está revisado, pero son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento es la guía de estudio del bloque: explica lo que se aprenderá, no sustituye a las clases futuras y no debe leerse como una clase terminada ni revisada por una persona independiente.

## Por qué está en ese lugar de la ruta

El bloque tiene dos prerrequisitos: [B18](../B18/README.md), sobre variables aleatorias, y [B20](../B20/README.md), sobre distribuciones continuas. Los dos son necesarios porque un juego electrónico es, matemáticamente, una variable aleatoria con unos pocos valores posibles. Esa variable tiene una esperanza, que es el retorno teórico, y una varianza, que es la base de la volatilidad.

De B18 se usan las ideas de distribución discreta, esperanza y varianza. Una tabla de premios es exactamente una distribución discreta: una lista de premios con su probabilidad al lado. De B20 se usan la distribución uniforme y la aproximación normal. La primera describe lo que debería producir un buen generador de números. La segunda permite construir intervalos de confianza para un retorno observado después de muchas partidas.

Hay otra razón para el lugar del bloque: la profundidad aplicada. Antes de llegar aquí se han aprendido herramientas generales. En B48 se ven en un contexto donde cada decisión tiene consecuencias reales para personas reales. Una tabla de premios mal versionada, un generador con sesgo o una pantalla que exagera la cercanía de un premio no son errores abstractos. Por eso el bloque insiste en la verificación, el registro y la transparencia.

Piensa en un laboratorio de pruebas. Un laboratorio no inventa la teoría, pero la aplica con disciplina: define qué se mide, con qué método, con qué margen de error y qué se hace si algo no cuadra. Este bloque es el laboratorio del programa para los juegos electrónicos. Toma la probabilidad ya aprendida y la usa para auditar un sistema completo.

Por último, el bloque prepara para lo que viene. Quien termina B48 sabe distinguir entre lo que se puede calcular, lo que se puede medir y lo que se puede prometer. Esa distinción es útil mucho más allá de los juegos: aparece en cualquier sistema donde un algoritmo con azar interactúa con personas.

## Antes de empezar

Necesitas manejar con soltura unas pocas ideas. Una variable aleatoria discreta es una cantidad que toma valores concretos con ciertas probabilidades. La esperanza es el promedio ponderado de esos valores. La varianza mide cuánto se alejan los valores del promedio, y la desviación típica es su raíz cuadrada. Si alguna de estas ideas está borrosa, repasa B18 antes de seguir.

También conviene recordar la distribución uniforme: todos los valores de un rango son igual de probables. La usaremos para describir un generador ideal. Y conviene recordar, de B20, que la suma de muchos resultados independientes se parece cada vez más a una campana normal. Esa es la razón de que se puedan construir intervalos para el retorno observado.

En cuanto a programación, no hace falta experiencia. Los ejemplos usan Python como cuaderno de comprobación, con fragmentos muy cortos. Verás el módulo de fracciones exactas, el módulo de azar con semilla fija y alguna suma y raíz cuadrada. La semilla fija sirve para que el experimento se repita igual y puedas comparar tu resultado con el del texto.

Tres hábitos te servirán durante todo el bloque. El primero es separar siempre tres cosas: lo que dice el diseño, lo que calcula la matemática y lo que se observa en una muestra. El segundo es no creer ninguna cifra sin saber de dónde sale. El tercero es dudar con método: ante un resultado raro, preguntar primero si es un efecto del azar y solo después si hay un fallo.

Una nota sobre el vocabulario. Los términos de esta industria llegan casi siempre del inglés, así que el glosario del final los da en ambos idiomas. Hablaremos de *RTP*, *hit frequency*, *volatility* y *paytable*. Las siglas se explican la primera vez que aparecen. Y una nota ética: todos los casos del bloque son ficticios, sin datos personales, sin dinero real y sin conexión con ningún operador.

## Mapa del bloque

El bloque reúne veintiséis clases en dos fases. La primera, llamada núcleo conceptual, tiene diez clases: generador de números aleatorios, tablas de premios, retorno, volatilidad, frecuencia de pago, eventos bonus, diseño de interfaces, certificación, pruebas estadísticas y transparencia. La segunda, llamada profundización y transferencia, tiene dieciséis clases que formalizan, miden y ponen a prueba lo anterior.

El diagrama siguiente muestra cómo se apoyan las ideas. Cada flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  RNG[RNG] --> TP[Tablas de premios]
  TP --> RTP[RTP]
  TP --> DD[Distribuciones discretas]
  DD --> RTP
  DD --> VOL[Volatilidad]
  VOL --> FP[Frecuencia de pago]
  RTP --> TO[Teórico frente a observado]
  TO --> IC[Intervalos para el RTP]
  TP --> BON[Eventos bonus]
  BON --> JP[Eventos raros y jackpots]
  JP --> ACU[Premios acumulados]
  RNG --> PE[Pruebas estadísticas]
  PE --> CER[Certificación]
  CER --> CONF[Pruebas de conformidad]
  TP --> VER[Versionado de tablas]
  VER --> VIC[Verificación independiente]
  MAQ[Máquinas de estados] --> LOG[Lógica y presentación]
  LOG --> INT[Interfaces]
  INT --> CA[Casi acierto]
  CA --> BIEN[Impacto sobre bienestar]
  INT --> MEN[Accesibilidad y menores]
  MAQ --> AUD[Auditoría de registros]
  AUD --> TRA[Transparencia]
```

La primera figura es una vista por capas de un juego electrónico ficticio. Se lee de izquierda a derecha en la fila superior: el generador entrega un número, la lógica de juego lo interpreta, la tabla de premios lo convierte en un pago y el resultado queda decidido. La presentación (rodillos, luces y sonido) aparece aparte, abajo a la izquierda, porque solo muestra algo que ya está decidido. El registro de eventos y la verificación independiente rodean todo el flujo.

![Esquema en capas de un juego electrónico ficticio, del generador de números a la pantalla](../../assets/diagrams/B48/01-del-azar-a-la-pantalla.svg)

Si recuerdas una sola cosa de esta figura, que sea esta: el resultado se decide antes de que empiece la animación. La animación es un envoltorio. Esa separación es la que permite auditar el juego, porque se puede probar el núcleo sin mirar la pantalla.

La segunda figura es un gráfico de barras de un juego ficticio con siete resultados posibles. Cada barra muestra cuánto aporta un premio al retorno teórico, que en este juego vale 0,92. Volveremos sobre él al estudiar las tablas de premios, el retorno y la volatilidad.

![Barras con el aporte de cada premio al retorno teórico de un juego ficticio](../../assets/diagrams/B48/02-premios-y-retorno.svg)

Fíjate en el contraste. El premio de 1 aparece en una de cada cuatro partidas y aporta 0,25 al retorno. El premio de 500 aparece en una de cada diez mil y aporta 0,05. Los premios altos casi no se ven, pero pesan en el promedio y, sobre todo, dominan la variabilidad. Esa idea recorre el bloque entero.

Un detalle sobre la numeración. Las clases del núcleo avanzan de dos en dos (C01, C03, hasta C19) y las de la profundización de uno en uno (C21 a C36). Es una herencia de la numeración del programa. No indica dificultad: lo que manda es la secuencia de estudio de la tabla siguiente.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B48-C01 — RNG](B48-C01.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C03 — Tablas de premios](B48-C03.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C05 — RTP](B48-C05.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C07 — Volatilidad](B48-C07.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C09 — Frecuencia de pago](B48-C09.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C11 — Eventos bonus](B48-C11.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C13 — Diseño de interfaces](B48-C13.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C15 — Certificación](B48-C15.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C17 — Pruebas estadísticas](B48-C17.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C19 — Transparencia](B48-C19.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C21 — Máquinas de estados y resultados](B48-C21.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C22 — Distribuciones de premios discretas](B48-C22.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C23 — Volatilidad y frecuencia de resultados](B48-C23.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C24 — Retorno teórico versus observado](B48-C24.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C25 — Intervalos para RTP observado](B48-C25.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C26 — Eventos raros y jackpots](B48-C26.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C27 — Premios acumulados y obligaciones](B48-C27.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C28 — Separación de lógica de juego y presentación](B48-C28.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C29 — RNG físico y criptográfico](B48-C29.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C30 — Versionado de tablas de premios](B48-C30.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C31 — Pruebas de conformidad](B48-C31.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C32 — Auditoría de eventos y registros](B48-C32.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C33 — Interfaces y percepción de casi acierto](B48-C33.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C34 — Accesibilidad y protección de menores](B48-C34.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C35 — Verificación independiente de cambios](B48-C35.md) | 📝 ficha (por desarrollar) | B18, B20 |
| [B48-C36 — Impacto de diseño sobre bienestar](B48-C36.md) | 📝 ficha (por desarrollar) | B18, B20 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción responde a cinco cosas: la pregunta que contesta la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Recuerda que las veintiséis clases son fichas por desarrollar: es temario revisado, no clases escritas. Los números de los ejemplos son ficticios.

### B48-C01 — RNG

La pregunta es de dónde sale el azar dentro de una máquina. Un generador de números aleatorios, o RNG por sus siglas en inglés, es un programa o un dispositivo que entrega números que parecen impredecibles. La idea central es que casi siempre es determinista: a partir de un estado interno calcula el número siguiente con una fórmula. Por eso se llama pseudoaleatorio.

Un ejemplo breve: si el generador entrega números de 0 a 9999 y el juego toma uno por partida, cada valor debe salir con la misma probabilidad, una entre diez mil. Lo que más cuesta es aceptar que «parecer aleatorio» es una propiedad que se mide con pruebas, no con la vista. Conecta con Pruebas estadísticas, que las diseña, con RNG físico y criptográfico, que amplía el origen del azar, y con Tablas de premios, que es lo primero que consume esos números.

### B48-C03 — Tablas de premios

La pregunta es cómo se convierte un número aleatorio en un pago. Una tabla de premios, o *paytable*, lista los resultados posibles, la probabilidad de cada uno y lo que paga. La idea central es que esa tabla es la definición completa del juego desde el punto de vista matemático. Con ella se calcula todo lo demás.

Un ejemplo: en un juego ficticio, el 65 % de las partidas no paga nada, el 25 % devuelve la apuesta y el resto paga entre 2 y 500 veces. La suma de las probabilidades debe dar exactamente uno. Lo que cuesta es distinguir entre la probabilidad de un símbolo en un rodillo y la probabilidad del premio final, que combina varios rodillos. Conecta con RTP, que se calcula a partir de la tabla, con Distribuciones de premios discretas, que la formaliza, y con Versionado de tablas de premios.

### B48-C05 — RTP

La pregunta es cuánto devuelve un juego a largo plazo. El RTP, o retorno al jugador, es el promedio de lo que se paga dividido entre lo que se apuesta. Matemáticamente es la esperanza del premio por unidad apostada. La idea central es que describe un promedio teórico sobre un número enorme de partidas, no lo que ocurrirá en una sesión.

Un ejemplo: si el RTP es 0,92, por cada unidad apostada se devuelven en promedio 0,92 y 0,08 se queda en la casa. Esa diferencia es la ventaja de la casa. Lo que más cuesta es no leerlo como una garantía individual. Un RTP del 92 % no significa que cada persona recupere 92 de cada 100. Conecta con Tablas de premios, con Retorno teórico versus observado y con Intervalos para RTP observado.

### B48-C07 — Volatilidad

La pregunta es cuánto se mueven los resultados alrededor del promedio. Dos juegos pueden tener el mismo RTP y comportarse de manera muy distinta. La volatilidad, también llamada varianza del juego, mide esa dispersión. La idea central es que un juego muy volátil paga poco a menudo y mucho muy de vez en cuando, mientras que uno poco volátil paga cantidades pequeñas con frecuencia.

Un ejemplo: en el juego ficticio del bloque, la desviación típica de un premio por partida es de unas 6,9 unidades, aunque el retorno medio sea 0,92. Lo que cuesta es entender que la volatilidad no cambia el promedio, pero sí cambia el camino. Conecta con Frecuencia de pago, con Volatilidad y frecuencia de resultados y con Eventos raros y jackpots.

### B48-C09 — Frecuencia de pago

La pregunta es cada cuántas partidas se recibe algún premio. La frecuencia de pago, o *hit frequency*, es la probabilidad de que una partida pague algo distinto de cero. La idea central es que se calcula sumando las probabilidades de todos los resultados con premio.

Un ejemplo: en la tabla ficticia, 25 % + 6 % + 3 % + 0,8 % + 0,19 % + 0,01 % da 35 %. Más o menos una de cada tres partidas paga algo. Lo que cuesta es confundirla con el RTP: una frecuencia alta puede convivir con un retorno bajo si los premios son pequeños, incluso menores que la apuesta. Conecta con Volatilidad, con Tablas de premios y con Interfaces, porque la frecuencia condiciona lo que la persona percibe.

### B48-C11 — Eventos bonus

La pregunta es cómo encajan en el cálculo las rondas especiales: tiradas gratis, minijuegos o multiplicadores. Un evento bonus es una fase del juego que se activa con cierta probabilidad y que tiene su propia tabla de resultados. La idea central es que se calcula en dos etapas: la probabilidad de activarlo y el valor esperado de lo que paga una vez activo.

Un ejemplo: si un bonus se activa una vez cada 200 partidas y su valor esperado es 20 veces la apuesta, aporta 0,1 al retorno por partida. Lo que cuesta es no olvidar el bonus al sumar el retorno total. Conecta con Máquinas de estados, que modelan el paso al bonus, con Eventos raros y con Premios acumulados.

### B48-C13 — Diseño de interfaces

La pregunta es qué hace la pantalla por encima de lo que dicen las matemáticas. La interfaz es todo lo que la persona ve y oye: colores, animaciones, sonidos, mensajes y botones. La idea central es que la interfaz no cambia las probabilidades, pero sí cambia lo que se percibe y lo que se recuerda.

Un ejemplo: celebrar con luces y sonido un premio que devuelve menos de lo apostado puede hacer que parezca una victoria. Lo que cuesta es separar la responsabilidad del diseño de la del cálculo. Conecta con Separación de lógica de juego y presentación, con Interfaces y percepción de casi acierto y con Accesibilidad y protección de menores.

### B48-C15 — Certificación

La pregunta es quién comprueba que un juego hace lo que dice. La certificación es el proceso por el cual un laboratorio independiente prueba el generador, las tablas y el software, y emite un informe. La idea central es que la confianza no se declara, se construye con pruebas repetibles y con un tercero.

Un ejemplo: el laboratorio recibe el código, la tabla de premios y la documentación, simula millones de partidas y comprueba que el retorno coincide con el declarado dentro de un margen. Lo que cuesta es saber que cada jurisdicción tiene sus propios requisitos y que deben verificarse en la fuente vigente. Conecta con Pruebas estadísticas, con Pruebas de conformidad y con Verificación independiente de cambios.

### B48-C17 — Pruebas estadísticas

La pregunta es cómo se decide que un generador es bueno. Una prueba estadística toma una muestra de números y calcula una medida que, si el generador es ideal, debería caer en cierto rango. La idea central es que ninguna prueba demuestra que un generador es perfecto: solo puede no encontrar defectos.

Un ejemplo: se genera una muestra de 600 tiradas de un dado ficticio, se cuentan las caras y se calcula la medida de ji cuadrada. Si el valor es pequeño, no hay evidencia de sesgo. Lo que cuesta es interpretar bien el valor p y recordar que, con muchas pruebas, alguna fallará por puro azar. Conecta con RNG, con Certificación y con Pruebas de conformidad.

### B48-C19 — Transparencia

La pregunta es qué debe poder saber la persona que usa el juego. La transparencia es la información pública sobre cómo funciona el producto: el retorno teórico, las reglas y los límites. La idea central es que informar bien no es lo mismo que informar mucho. Un dato correcto pero enterrado en letra pequeña transparenta poco.

Un ejemplo: mostrar el retorno teórico y la frecuencia de pago en un lugar visible y en lenguaje claro. Lo que cuesta es equilibrar la información técnica con la comprensión de una persona sin formación. Conecta con Diseño de interfaces, con Auditoría de eventos y registros y con Impacto de diseño sobre bienestar.

### B48-C21 — Máquinas de estados y resultados

La pregunta es cómo se organiza el desarrollo de una partida. Una máquina de estados describe el juego como una lista de situaciones y de pasos permitidos entre ellas: esperando apuesta, girando, evaluando, pagando, en bonus. La idea central es que en cada estado solo ciertas acciones son válidas, y eso evita errores y trampas.

Un ejemplo: no se puede pasar de «apuesta aceptada» a «premio pagado» sin haber pasado por «resultado decidido». Lo que cuesta es modelar los casos límite, como un corte de energía a mitad de una partida. Conecta con Auditoría de eventos y registros, con Eventos bonus y con Separación de lógica de juego y presentación.

### B48-C22 — Distribuciones de premios discretas

La pregunta es cómo se describe matemáticamente el premio de una partida. El premio es una variable aleatoria discreta: toma un número finito de valores, cada uno con su probabilidad. La idea central es que, con la tabla, se calculan la esperanza, la varianza, la moda y los cuantiles.

Un ejemplo: en el juego ficticio, el premio más probable es 0, con 65 %, pero la media es 0,92. La media no es un valor que se pueda recibir en una partida. Lo que cuesta es aceptar que el promedio y el resultado típico son cosas distintas. Conecta con RTP, con Volatilidad y con Retorno teórico versus observado.

### B48-C23 — Volatilidad y frecuencia de resultados

La pregunta es cómo se combinan la dispersión y la frecuencia para describir el carácter de un juego. Esta clase pone juntas dos medidas y muestra cómo se parecen y cómo se distinguen. La idea central es que la frecuencia dice cuánto se cobra y la volatilidad dice cuánto se mueve el resultado.

Un ejemplo: dos juegos con el mismo RTP, uno que paga siempre la mitad de las veces premios pequeños y otro que paga rara vez premios grandes, tienen volatilidades muy distintas. Se estudian también las rachas, es decir, cuántas partidas seguidas sin premio son normales. Lo que cuesta es la intuición sobre rachas: son más largas de lo que se espera. Conecta con Frecuencia de pago y con Eventos raros.

### B48-C24 — Retorno teórico versus observado

La pregunta es por qué el retorno medido nunca coincide exactamente con el calculado. El retorno teórico sale de la tabla. El observado sale de una muestra de partidas reales o simuladas. La idea central es que la diferencia entre ambos es esperable y depende del tamaño de la muestra.

Un ejemplo: tras 100.000 partidas simuladas del juego ficticio, el retorno observado fue 0,9225 frente al teórico 0,92. La diferencia es pequeña, pero con 1.000 partidas habría sido normal una diferencia mucho mayor. Lo que cuesta es no ver señales donde solo hay ruido. Conecta con Intervalos para RTP observado y con Pruebas de conformidad.

### B48-C25 — Intervalos para RTP observado

La pregunta es cuánto puede alejarse el retorno observado del teórico solo por azar. Un intervalo de confianza da un rango razonable para ese retorno. La idea central es que el ancho del rango depende de la desviación típica del premio y del tamaño de la muestra: disminuye con la raíz del número de partidas.

Un ejemplo: con una desviación típica de 6,9 y 100.000 partidas, el margen al 95 % es de unos 0,043. Lo que cuesta es entender por qué se necesitan muchísimas partidas para afinar la medida cuando hay premios raros y altos. Conecta con Retorno teórico versus observado, con Pruebas de conformidad y con la aproximación normal de B20.

### B48-C26 — Eventos raros y jackpots

La pregunta es cómo pensar en sucesos muy poco probables. Un jackpot es un premio máximo con probabilidad muy pequeña. La idea central es que «muy raro» no significa «imposible» ni «le toca a alguien»: depende de cuántas partidas se jueguen en total.

Un ejemplo: con probabilidad 1 entre 10.000 por partida, la probabilidad de verlo al menos una vez en 10.000 partidas es 63 %, no 100 %. Lo que cuesta es la ilusión de que, tras muchas partidas sin él, el premio «está por salir». Conecta con Volatilidad, con Premios acumulados y con Retorno teórico versus observado.

### B48-C27 — Premios acumulados y obligaciones

La pregunta es cómo se financia y se comporta un premio que crece. Un premio acumulado, o progresivo, se alimenta con una pequeña parte de cada apuesta hasta que alguien lo gana. La idea central es que esa parte forma una obligación: dinero que ya no pertenece al operador y debe pagarse.

Un ejemplo: si cada apuesta aporta un 1 % al fondo, el retorno total de un juego con base 0,95 sube a 0,96 al contar el fondo. Lo que cuesta es modelar el retorno cuando el premio varía con el tiempo. Conecta con Eventos raros y jackpots, con Auditoría de eventos y registros y con Transparencia.

### B48-C28 — Separación de lógica de juego y presentación

La pregunta es por qué se separa el cerebro del juego de su pantalla. La lógica decide el resultado y la presentación lo muestra. La idea central es que, si están separadas, se puede probar y certificar la lógica sin depender de animaciones, y se puede cambiar la apariencia sin tocar las probabilidades.

Un ejemplo: cambiar los dibujos de los símbolos no debería obligar a repetir las pruebas del retorno. Lo que cuesta es mantener la separación en un producto real, donde la tentación de «ajustar» lo que se ve es constante. Conecta con Diseño de interfaces, con Máquinas de estados y con Verificación independiente de cambios.

### B48-C29 — RNG físico y criptográfico

La pregunta es qué tipos de fuente de azar existen y cuándo conviene cada una. Un generador físico toma ruido de un fenómeno del mundo real. Un generador criptográfico es un algoritmo diseñado para que sea inviable predecir su siguiente salida. La idea central es que el azar de calidad depende de la entropía, la cantidad de incertidumbre real que alimenta al generador.

Un ejemplo: un generador que arranca siempre con la misma semilla produce siempre la misma secuencia, y eso es un defecto grave en producción, aunque sea útil en una prueba. Lo que cuesta es distinguir entre «estadísticamente bueno» y «impredecible para un adversario». Conecta con RNG, con Pruebas estadísticas y con Certificación.

### B48-C30 — Versionado de tablas de premios

La pregunta es cómo se controlan los cambios en la definición del juego. Versionar una tabla es darle un identificador y una huella, de modo que cada partida quede asociada a la versión exacta con que se jugó. La idea central es que un cambio de tabla es un cambio de producto y debe tratarse como tal.

Un ejemplo: pasar un premio de 20 a 25 veces la apuesta altera el retorno y exige repetir cálculos y pruebas. Lo que cuesta es la disciplina de no editar tablas «a mano». Conecta con Tablas de premios, con Verificación independiente de cambios y con Auditoría de eventos y registros.

### B48-C31 — Pruebas de conformidad

La pregunta es cómo se comprueba que el juego instalado coincide con el juego aprobado. Una prueba de conformidad compara el comportamiento real con la especificación. La idea central es que se verifica tanto el cálculo, por ejemplo el retorno, como las reglas, por ejemplo que no se pague dos veces el mismo premio.

Un ejemplo: se ejecutan millones de partidas simuladas y se comprueba que el retorno cae dentro del intervalo esperado. Lo que cuesta es decidir qué margen se considera aceptable. Conecta con Certificación, con Intervalos para RTP observado y con Pruebas estadísticas.

### B48-C32 — Auditoría de eventos y registros

La pregunta es qué debe anotar el sistema para poder reconstruir lo ocurrido. Un registro de eventos guarda cada apuesta, cada resultado y cada cambio de estado con sello de tiempo. La idea central es que un buen registro permite responder a una disputa sin depender de la memoria de nadie.

Un ejemplo: si una persona reclama un premio, el registro debe mostrar el número generado, la versión de la tabla y el pago. Lo que cuesta es equilibrar el detalle con la privacidad, porque el registro no debe guardar datos personales innecesarios. Conecta con Máquinas de estados, con Transparencia y con Versionado de tablas.

### B48-C33 — Interfaces y percepción de casi acierto

La pregunta es por qué ciertos resultados parecen «casi premios». Un casi acierto es un resultado perdedor que se muestra visualmente cerca de uno ganador. La idea central es que la mente lo interpreta como una señal de que se estuvo cerca, aunque matemáticamente sea una pérdida como cualquier otra.

Un ejemplo: con tres rodillos de diez posiciones y un símbolo máximo por rodillo, ver exactamente dos de tres es 27 veces más frecuente que ver los tres. Lo que cuesta es separar la medida matemática de la percepción. Conecta con Diseño de interfaces, con Impacto de diseño sobre bienestar y con Transparencia.

### B48-C34 — Accesibilidad y protección de menores

La pregunta es cómo se diseña para que el producto sea usable por todas las personas y no esté al alcance de quienes no deben usarlo. La accesibilidad es la capacidad de usar el producto con distintas capacidades visuales, auditivas, motoras y cognitivas. La protección de menores son los controles que impiden el acceso a quien no tiene edad.

Un ejemplo: ofrecer contraste suficiente, texto legible y avisos que no dependan solo del color. Lo que cuesta es que los requisitos concretos varían según la jurisdicción y deben verificarse en la norma vigente. Conecta con Diseño de interfaces, con Transparencia y con Impacto de diseño sobre bienestar.

### B48-C35 — Verificación independiente de cambios

La pregunta es cómo se asegura que una modificación no altera lo aprobado. Cada cambio de código, de tabla o de configuración debe ser revisado por alguien que no lo hizo. La idea central es que la independencia reduce los errores y los conflictos de interés.

Un ejemplo: un cambio que solo toca colores debe poder demostrarse que no toca la lógica, por ejemplo comparando la huella del módulo de cálculo antes y después. Lo que cuesta es saber qué cambios son menores y cuáles exigen volver a certificar. Conecta con Separación de lógica y presentación, con Versionado de tablas y con Certificación.

### B48-C36 — Impacto de diseño sobre bienestar

La pregunta es qué efectos tiene el diseño de un juego sobre la salud y las finanzas de las personas. El bienestar se estudia con evidencia, no con intuiciones. La idea central es que decisiones de diseño aparentemente neutrales, como la velocidad de juego, los sonidos de celebración o la ausencia de pausas, pueden influir en cuánto tiempo y dinero se gasta.

Un ejemplo: comparar dos versiones de una interfaz con la misma tabla de premios pero con ritmos distintos, y analizar con datos sintéticos qué cambia. Lo que cuesta es separar la correlación de la causalidad y evitar conclusiones sin evidencia. Conecta con Interfaces y percepción de casi acierto, con Accesibilidad y protección de menores y con Transparencia.

## Conceptos clave paso a paso

Esta sección recorre las ideas centrales del bloque en el orden en que conviene aprenderlas. Cada una sigue el mismo camino: primero la intuición, luego la definición, después un ejemplo corto y, por último, el error típico. Todas las cifras pertenecen a un juego ficticio que se describe más abajo.

### El azar de una máquina es azar fabricado

Cuando lanzas una moneda, el resultado depende de muchos detalles físicos que no controlas. Una máquina no tiene ese lujo: es un programa. Para obtener azar debe fabricarlo. La solución habitual es un generador pseudoaleatorio, que parte de un número inicial llamado semilla y aplica una fórmula una y otra vez. Cada aplicación produce el número siguiente.

La consecuencia es incómoda y útil a la vez. Si conoces la fórmula y la semilla, puedes reproducir toda la secuencia. Eso es un problema si alguien externo puede adivinar el estado interno, y es una ventaja para auditar, porque permite repetir un experimento. Por eso se distingue entre un generador pensado para simulaciones, donde interesa repetir, y uno pensado para entornos adversarios, donde interesa que sea imposible de predecir.

La analogía de la baraja ayuda, con un límite. Un generador es como una baraja gigantesca ya mezclada de antemano, de la que se va sacando una carta por vez. El límite es que esa «baraja» es tan larga que no se acaba en la práctica, y que su orden depende de la semilla. Si alguien conoce la semilla, conoce la baraja.

### Uniformidad: que todos los valores pesen lo mismo

Un buen generador entrega números que, en el largo plazo, caen en cada valor con la misma frecuencia. Eso se llama uniformidad. La definición formal es la distribución uniforme discreta: si hay M valores posibles, cada uno tiene probabilidad uno entre M.

Un error silencioso aparece al convertir el número del generador en un rango más pequeño. Imagina un generador que entrega bytes, es decir, números del 0 al 255. Si necesitas un dígito del 0 al 9 y tomas el resto de dividir entre 10, los dígitos 0 a 5 salen 26 veces entre 256 y los dígitos 6 a 9 salen 25 veces. La diferencia es pequeña, pero es un sesgo. La solución es el rechazo: se descartan los valores 250 a 255 y se vuelve a sortear, y así cada dígito sale exactamente 25 veces entre 250.

### La tabla de premios es una distribución

Una tabla de premios enumera los resultados posibles y, junto a cada uno, su probabilidad y su pago. Es una distribución de probabilidad discreta, igual que las de B18. Hay dos condiciones. Las probabilidades deben ser no negativas y deben sumar uno. Y los pagos se expresan en múltiplos de la apuesta, para poder comparar juegos de distinto tamaño.

En este bloque usaremos un juego ficticio, que llamaremos el juego de referencia. Tiene siete resultados. Con probabilidad 65 % no paga nada. Con 25 % devuelve 1 vez la apuesta. Con 6 % paga 2, con 3 % paga 5, con 0,8 % paga 20, con 0,19 % paga 100 y con 0,01 % paga 500. Las probabilidades suman 100 %. No existe ningún producto real con estas cifras: se inventaron para que las cuentas sean limpias.

Una distinción importante: un resultado de la tabla es el pago final, no la combinación de símbolos. En una máquina real muchas combinaciones distintas dan el mismo pago, y la probabilidad del pago es la suma de las de todas esas combinaciones. La tabla de pagos es el resumen; la tabla de combinaciones es el detalle.

### El retorno teórico como esperanza

El retorno teórico, o RTP, es la esperanza del pago por unidad apostada. La esperanza, que ya conoces de B18, es la suma de cada pago multiplicado por su probabilidad. Escrito con símbolos: RTP = Σ x·p(x), donde x es el pago de un resultado, p(x) su probabilidad y Σ significa «suma sobre todos los resultados».

Cada resultado aporta un trozo al total. En el juego de referencia el pago 1 aporta 0,25, el pago 2 aporta 0,12, el pago 5 aporta 0,15, el pago 20 aporta 0,16, el pago 100 aporta 0,19 y el pago 500 aporta 0,05. La suma es 0,92. La segunda figura del bloque dibuja estos aportes como barras, y se ve que ningún premio domina por sí solo el retorno.

Lo que el RTP no dice es lo que pasará en una sesión. Es un promedio sobre un número enorme de partidas. El complemento, uno menos el RTP, es la ventaja de la casa: en el juego de referencia, 0,08 por unidad apostada. Esa ventaja es lo que, en promedio y a largo plazo, queda en manos del operador, y es la razón por la cual ninguna estrategia de apuesta puede vencer a un juego con RTP menor que uno.

### Varianza y volatilidad: el recorrido importa

Dos juegos pueden compartir el RTP y ser muy distintos. Para medir la diferencia se usa la varianza del pago: el promedio de los cuadrados de las distancias al promedio. Su raíz cuadrada es la desviación típica, que se mide en las mismas unidades que el pago. En el juego de referencia la varianza es 47,5936 y la desviación típica ronda 6,9.

Una desviación de 6,9 con un promedio de 0,92 indica que los resultados se dispersan muchísimo respecto al promedio. La razón es la cola de premios altos. Si calculas cuánto aporta cada resultado al promedio de los cuadrados, los premios de 100 y de 500 suman cerca del 91 % del total. La volatilidad de un juego viene de sus premios raros y altos.

La volatilidad se usa en la industria como etiqueta cualitativa: baja, media, alta. Aquí la tratamos como una cantidad medible. Conviene evitar las etiquetas sin número, porque dos productos «de volatilidad alta» pueden ser muy distintos.

### Frecuencia de pago: con qué regularidad cae algo

La frecuencia de pago es la probabilidad de que una partida pague más que cero. Se calcula sumando las probabilidades de todos los resultados con pago. En el juego de referencia es 35 %. Y es una medida distinta del RTP: el pago 1 solo devuelve la apuesta, de modo que cuenta como «pago» en la frecuencia, pero no deja ganancia neta.

Esta distinción importa mucho para la percepción. Un juego que devuelve la apuesta con frecuencia hace que muchas partidas «paguen» y, aun así, dejen a la persona exactamente donde estaba. Algunos diseños celebran esos pagos como si fueran ganancias. La matemática lo desmiente: lo que importa es el pago neto, es decir, el pago menos la apuesta.

### Ley de los grandes números y error estándar

Cuanto más se juega, más se acerca el promedio observado al promedio teórico. Eso es la ley de los grandes números. Pero «se acerca» necesita una medida. Esa medida es el error estándar: la desviación típica del pago dividida por la raíz del número de partidas. Con símbolos: EE = σ / √n, donde σ es la desviación típica y n el número de partidas.

Con σ = 6,9 y n = 100.000, el error estándar es 0,0218. Con n = 1.000 es 0,218, diez veces mayor. Para dividir el error entre diez hay que multiplicar las partidas por cien. Esta regla de la raíz cuadrada explica por qué es tan difícil medir con precisión un retorno cuando hay premios raros.

Un intervalo aproximado al 95 % para el retorno verdadero a partir de lo observado es: observado ± 1,96 · EE. El número 1,96 sale de la distribución normal estándar, que ya viste en B20. Funciona bien cuando n es grande, pero con premios muy raros puede ser engañoso si la muestra no los incluyó.

### Eventos raros: ni inminentes ni imposibles

Un evento de probabilidad p por partida tiene probabilidad 1 − (1 − p)^n de ocurrir al menos una vez en n partidas. Con p = 1/10.000 y n = 10.000, el resultado es 63 %. Con n = 30.000 sube a 95 %. Pero nunca llega a 100 %. Y, sobre todo, el pasado no cambia el futuro: tras 9.999 partidas sin premio, la siguiente sigue teniendo probabilidad 1/10.000.

La falacia del jugador es creer que el premio «ya toca». Cada partida es independiente. Un generador sin memoria no «compensa» lo ocurrido. Si un sistema real hiciera lo contrario, sería un sistema distinto, con otra tabla, y eso debería declararse.

### Máquinas de estados: la partida como un recorrido permitido

Una partida no es un solo paso. Pasa por etapas: espera, apuesta aceptada, resultado decidido, animación, pago, y a veces bonus. Una máquina de estados formaliza esas etapas y las transiciones permitidas. Si una transición no está en el diagrama, no puede ocurrir.

La ventaja es doble. Para el desarrollo, evita estados imposibles, como pagar un premio sin apuesta. Para la auditoría, permite comprobar que el registro de eventos sigue siempre un camino válido. Si en el registro aparece un salto prohibido, hay un error o una manipulación.

### Lógica separada de presentación

La lógica decide el resultado. La presentación lo muestra. Si están mezcladas, un cambio de animación puede alterar sin querer una probabilidad. Si están separadas, la lógica se puede probar a fondo con millones de partidas simuladas, sin pantalla, y la presentación puede evolucionar sin repetir esas pruebas.

El principio práctico es que el resultado queda fijado antes de que empiece la animación. La animación nunca decide: solo cuenta lo decidido. Una animación que «reaccionara» al azar y pudiera cambiar el resultado sería un defecto grave, porque haría imposible auditar el juego a partir de sus registros.

### Versionado, registro y auditoría

Una tabla de premios es el contrato matemático del juego. Si cambia, cambia el juego. Por eso cada versión tiene un identificador y una huella: un resumen numérico de su contenido que cambia si se altera una sola cifra. Cada partida registrada anota la versión con la que se jugó.

El registro de eventos permite reconstruir qué ocurrió. Un registro útil guarda lo necesario y nada más: identificador de partida, versión de la tabla, resultado decidido, pago, sello de tiempo. No guarda datos personales sin necesidad. Y un registro útil es difícil de alterar sin dejar rastro, por ejemplo encadenando cada entrada con la huella de la anterior.

### Casi acierto: cuando la percepción se separa de la probabilidad

Un casi acierto es un resultado perdedor que parece estar a un paso de ganar. Matemáticamente es una pérdida igual a cualquier otra. Psicológicamente, muchas personas lo viven como una señal de acercarse al premio. El diseño de la interfaz puede aumentar ese efecto, por ejemplo haciendo que el rodillo se detenga justo después del símbolo ganador.

Hay un punto técnico que conviene separar. Una cosa es que, por azar, aparezcan combinaciones que parecen cercanas. Otra distinta es que el sistema las genere con más frecuencia que la que implica la tabla declarada. La primera es inevitable y la segunda sería un problema de transparencia. Una auditoría debe poder distinguirlas comparando frecuencias observadas con las declaradas.

### Pruebas estadísticas: buscar defectos, no demostrar perfección

Una prueba estadística toma una muestra y calcula un número. Si el generador es ideal, ese número sigue una distribución conocida, y se mira si cae en una zona plausible. La prueba de ji cuadrada, por ejemplo, compara las frecuencias observadas de cada valor con las esperadas. Con símbolos: χ² = Σ (O − E)² / E, donde O es la frecuencia observada y E la esperada.

Dos advertencias. La primera: pasar una prueba no demuestra que el generador sea bueno, solo que esa prueba no encontró un defecto. Se usan baterías de muchas pruebas. La segunda: si haces muchas pruebas, alguna fallará por pura casualidad, así que un fallo aislado debe repetirse con otra muestra antes de sacar conclusiones.

### Bienestar: lo que no cabe en una fórmula

Todo lo anterior se puede calcular. El impacto del diseño sobre las personas es más difícil de medir. Se estudia con investigación empírica, con datos de uso y con criterios de salud pública. Aquí el bloque adopta una postura de prudencia: la matemática puede decir cuánto devuelve un juego, pero no basta para decir si es «inocuo».

Por eso el bloque trata la accesibilidad, la protección de menores y la transparencia como parte del análisis, no como un añadido. Un juego matemáticamente correcto puede estar mal diseñado para el bienestar de quienes lo usan. Reconocer esa diferencia es una forma de rigor.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron ejecutando código. El juego de referencia tiene siete resultados, con una apuesta de 1 unidad: pagos 0, 1, 2, 5, 20, 100 y 500, con probabilidades 65 %, 25 %, 6 %, 3 %, 0,8 %, 0,19 % y 0,01 %. Es un juego inventado. Sigue cada paso con lápiz y compara al final.

### Ejemplo 1: retorno, frecuencia y desviación del juego de referencia

Conviene trabajar con recuentos sobre 10.000 partidas imaginarias: 6.500 sin premio, 2.500 con pago 1, 600 con 2, 300 con 5, 80 con 20, 19 con 100 y 1 con 500. Así las probabilidades son recuentos entre 10.000.

Paso 1, el retorno. Sumamos pago por recuento: 2.500·1 = 2.500; 600·2 = 1.200; 300·5 = 1.500; 80·20 = 1.600; 19·100 = 1.900; 1·500 = 500. El total es 9.200. Dividido entre 10.000 da 0,92. El retorno teórico es 92 %.

Paso 2, la frecuencia de pago. Las partidas con premio son 2.500 + 600 + 300 + 80 + 19 + 1 = 3.500. Eso es 35 %.

Paso 3, la varianza. Primero el promedio de los cuadrados de los pagos: (2.500·1 + 600·4 + 300·25 + 80·400 + 19·10.000 + 1·250.000) / 10.000 = 484.400 / 10.000 = 48,44. Luego se resta el cuadrado del promedio: 48,44 − 0,92² = 48,44 − 0,8464 = 47,5936. La desviación típica es la raíz de ese valor, 6,899.

```python
from fractions import Fraction as F
from math import sqrt
tabla = {0: 6500, 1: 2500, 2: 600, 5: 300, 20: 80, 100: 19, 500: 1}
N = sum(tabla.values())
rtp = F(sum(k * v for k, v in tabla.items()), N)
var = F(sum(k * k * v for k, v in tabla.items()), N) - rtp**2
print(rtp, float(var), round(sqrt(var), 3))
```

La salida es 23/25 (que es 0,92), 47,5936 y 6,899. Una lectura honesta: aunque el juego paga algo una de cada tres partidas, la desviación de casi 7 unidades por partida, frente a un promedio de 0,92, revela que casi toda la variabilidad viene de los premios altos.

### Ejemplo 2: ¿qué tan cerca debe quedar el retorno observado?

Se simularon 100.000 partidas del juego de referencia con Python, con semilla 48. El retorno observado fue 0,92251. ¿Es una discrepancia preocupante respecto a 0,92?

Paso 1, el error estándar: σ / √n = 6,899 / √100.000 = 6,899 / 316,23 = 0,0218. Paso 2, el margen al 95 %: 1,96 · 0,0218 = 0,0428. Paso 3, el intervalo alrededor de lo observado: de 0,880 a 0,965. El valor teórico 0,92 cae dentro, así que la discrepancia es perfectamente compatible con el azar. La diferencia observada de 0,0025 es apenas una décima del error estándar.

```python
import random
from math import sqrt
random.seed(48)
n = 100_000
res = random.choices(list(tabla), weights=list(tabla.values()), k=n)
obs = sum(res) / n
ee = sqrt(float(var) / n)
print(round(obs, 5), round(ee, 4), round(1.96 * ee, 4))
```

Sale 0,92251, 0,0218 y 0,0428. Dos lecciones. La primera: incluso con 100.000 partidas, el margen es de unos cuatro puntos de retorno. La segunda: ese margen es mayor que la diferencia entre algunos juegos reales, de modo que medir un retorno con precisión requiere muestras gigantescas o, mejor, calcularlo desde la tabla. En esta simulación el premio de 500 apareció 10 veces, justo lo esperado, pero con otra semilla podría haber aparecido 5 o 15 veces y el retorno habría cambiado bastante.

### Ejemplo 3: un premio de una entre diez mil

El premio de 500 tiene probabilidad p = 1/10.000 por partida. ¿Qué probabilidad hay de verlo al menos una vez en n partidas? Se calcula como uno menos la probabilidad de no verlo nunca: 1 − (1 − p)^n.

Con n = 1.000, el resultado es 0,0952, es decir, 9,5 %. Con n = 10.000, es 0,6321, un 63 %. Con n = 30.000, es 0,9502, un 95 %. La mediana, es decir, el n para el que la probabilidad es 50 %, es ln(0,5) / ln(1 − p), que da unas 6.931 partidas.

```python
p = 1 / 10_000
for k in (1000, 10_000, 30_000):
    print(k, round(1 - (1 - p) ** k, 4))
```

Sale 0,0952, 0,6321 y 0,9502. Observa dos cosas. A 10.000 partidas, que es «lo esperado» (una entre diez mil), la probabilidad de ver el premio no es 100 %, sino 63 %. Y hay un 37 % de que no aparezca. Ambas ideas corrigen la intuición de que un evento de una entre diez mil «debe» ocurrir una vez cada diez mil intentos.

### Ejemplo 4: el sesgo escondido de usar el resto

Un generador entrega bytes uniformes del 0 al 255, 256 valores posibles. Queremos un dígito del 0 al 9. Tomamos el resto de dividir entre 10. ¿Quedan todos los dígitos igual de probables?

Paso 1: 256 = 25·10 + 6. Hay 25 grupos completos de diez valores y un grupo incompleto de 6. Paso 2: los dígitos 0 a 5 aparecen en el grupo incompleto, así que salen 26 veces. Los dígitos 6 a 9 salen 25 veces. Paso 3: las probabilidades son 26/256 = 0,1016 y 25/256 = 0,0977 en lugar de 0,1. El sesgo es de unas 0,0016 en términos absolutos, una desviación relativa del 1,6 %.

La corrección por rechazo: se descartan los valores 250 a 255. Quedan 250 valores y cada dígito aparece exactamente 25 veces. A cambio, el generador se invoca de nuevo en un 2,3 % de los casos. Comprobación con código:

```python
conteo = [0] * 10
for x in range(256):
    conteo[x % 10] += 1
print(conteo)   # [26, 26, 26, 26, 26, 26, 25, 25, 25, 25]
```

Con un generador de 32 bits el sesgo sería minúsculo, pero no cero. En un entorno donde importa la exactitud, «minúsculo» no es suficiente argumento: se corrige igualmente, porque corregirlo es barato.

### Ejemplo 5: el casi acierto no es raro

Una máquina ficticia tiene tres rodillos independientes. En cada rodillo, el símbolo máximo aparece con probabilidad 1/10. Ganar el premio máximo exige los tres símbolos máximos. Probabilidad: (1/10)³ = 0,001.

Un «casi acierto» podría definirse como ver exactamente dos símbolos máximos y que el tercero falle. Hay tres posiciones posibles para el que falla. Probabilidad: 3 · (1/10)² · (9/10) = 0,027. Es 27 veces más probable que el premio mismo.

Eso tiene dos lecturas. La primera, matemática: los casi aciertos son inevitables y frecuentes, sin ninguna trampa. La segunda, de diseño: como son mucho más comunes que el premio, mostrarlos con énfasis crea una impresión de cercanía que la probabilidad no respalda. Estar «a un rodillo» del premio no significa estar cerca de ganar. Significa haber visto algo que ocurre más o menos una de cada treinta y siete partidas.

### Ejemplo 6: ¿es justo este dado? La ji cuadrada

Se lanza 600 veces un dado ficticio y se obtienen estas frecuencias para las caras 1 a 6: 90, 110, 95, 105, 98 y 102. Si el dado es justo se espera 100 de cada cara. ¿Hay evidencia de sesgo?

Paso 1: las diferencias O − E son −10, +10, −5, +5, −2 y +2. Paso 2: se elevan al cuadrado y se divide entre 100: 1; 1; 0,25; 0,25; 0,04; 0,04. Paso 3: la suma da χ² = 2,58. Con 5 grados de libertad (seis categorías menos una), el valor crítico al 95 % es 11,07. Como 2,58 es mucho menor, no hay evidencia de sesgo.

```python
obs = [90, 110, 95, 105, 98, 102]
print(sum((o - 100) ** 2 / 100 for o in obs))   # 2.58
```

Una advertencia importante. Este resultado no demuestra que el dado sea perfecto, solo que 600 tiradas no encontraron defecto. Un sesgo pequeño, de un par de puntos porcentuales, requeriría muchas más tiradas para detectarse. Y los generadores de una máquina real pasan por baterías de pruebas con muestras de millones de valores, justamente por eso.

### Ejemplo 7: cuánto se mueve una sesión corta

Una persona imaginaria juega 200 partidas de 1 unidad en el juego de referencia. ¿Cuánto es de esperar que pierda, y cuánto puede desviarse?

Paso 1, el resultado neto esperado: 200 · (0,92 − 1) = −16 unidades. Paso 2, la desviación típica de la suma de 200 partidas independientes: 6,899 · √200 = 97,6 unidades. Es decir, la desviación es más de seis veces la pérdida esperada. Paso 3, una simulación de 20.000 sesiones de 200 partidas dio un neto medio de −15,5, una desviación de 98,4 y una proporción de sesiones con neto positivo de 0,32.

Esta cifra es instructiva y a la vez delicada. Matemáticamente, en una de cada tres sesiones de 200 partidas el neto sale positivo. Eso es fruto de la alta volatilidad, no de que el juego sea favorable. A mayor número de partidas, esa proporción baja, porque la pérdida esperada crece como n mientras que la desviación crece solo como √n. El ejemplo no es una invitación a jugar: ilustra por qué los resultados cortos engañan y por qué las muestras de auditoría deben ser enormes.

### Ejemplo 8: un premio acumulado y el retorno total

Un juego ficticio tiene un retorno base de 0,95, calculado sin contar el premio acumulado. Además, cada apuesta destina un 1 % a un fondo que se paga entero a quien lo gana. ¿Cuál es el retorno total?

Si el fondo se paga siempre completo, en el largo plazo todo lo que entra al fondo sale como premio. Así que el retorno total es 0,95 + 0,01 = 0,96. La parte del retorno base se calcula con la tabla; la parte del fondo es una obligación que se calcula con el porcentaje de contribución.

Dos matices. Primero, el retorno que percibe una persona concreta depende de cuánto crezca el fondo cuando juega, y no es constante. Segundo, el fondo es dinero ya comprometido: no es ganancia del operador y debe aparecer en el registro como una obligación. Un fallo contable o un reinicio indebido del fondo sería un incumplimiento, no un detalle técnico.

## Errores frecuentes y malentendidos

Estos errores aparecen una y otra vez, incluso entre personas con buena formación. Reconocerlos pronto ahorra mucho tiempo.

**Pensar que el RTP es lo que recupera cada persona.** Es un promedio sobre un número enorme de partidas. En una sesión corta el resultado puede ser muy distinto, en cualquier dirección. El Ejemplo 7 muestra que, con el juego de referencia, una de cada tres sesiones de 200 partidas termina en positivo aunque el retorno sea 92 %.

**Confundir frecuencia de pago con retorno.** Una frecuencia alta no implica un retorno alto. Si muchos pagos son iguales o menores que la apuesta, la persona «cobra» a menudo y pierde igual. El pago de 1 en el juego de referencia cuenta como acierto pero deja el neto en cero.

**Creer que el generador «compensa».** Un generador sin memoria no se equilibra. Tras una racha de pérdidas, la siguiente partida tiene la misma probabilidad que antes. Pensar lo contrario es la falacia del jugador. La confusión nace de la ley de los grandes números, que habla de promedios y no de compensaciones.

**Interpretar un valor p como la probabilidad de que el generador esté bien.** El valor p dice qué tan raro sería lo observado si el generador fuera ideal. No dice cuánto de probable es que lo sea. Además, un valor p alto no prueba nada: solo que no se detectó un defecto.

**Olvidar los eventos bonus al calcular el retorno.** El retorno total suma la parte del juego base y la de las rondas especiales. Si falta una, el cálculo no cuadra con el declarado. Esta clase de omisión aparece sobre todo al heredar una documentación incompleta.

**Medir un retorno con muy pocas partidas.** El error estándar baja con la raíz del tamaño de la muestra. Con premios raros y altos, hacen falta cantidades enormes. Una muestra pequeña puede estar muy lejos del retorno teórico sin que haya ningún defecto.

**Usar el resto de la división para acotar un número aleatorio.** Es cómodo, pero introduce un sesgo cuando el rango del generador no es múltiplo del que se necesita. El Ejemplo 4 lo muestra con bytes. La solución es el rechazo o una técnica equivalente.

**Creer que el casi acierto es una señal.** Es un resultado perdedor, y los casi aciertos son mucho más frecuentes que el premio. Tratarlos como indicio de que «viene» el premio confunde percepción con probabilidad.

**Mezclar la lógica con la presentación.** Si la animación puede alterar el resultado, el juego deja de ser auditable. La separación estricta no es un lujo de ingeniería: es lo que permite probar el juego.

**Editar una tabla de premios sin versionar.** Un cambio sin identificador ni huella hace imposible saber con qué versión se jugó una partida. Cualquier ajuste debe quedar registrado y verificado.

**Dar por válida una norma sin comprobar su vigencia.** Los requisitos técnicos y legales dependen de la jurisdicción y cambian con el tiempo. Una afirmación del tipo «la norma exige X» debe apoyarse en el texto vigente, con su fecha. Aquí no se afirma ninguna.

**Creer que la IA o la computación cuántica predicen el resultado.** Si el generador es de calidad, ninguna técnica de aprendizaje automático predice sus salidas mejor que el azar. Los casos en que se «predice» un generador son siempre casos en que ese generador era defectuoso o su estado era conocido.

**Concluir sobre bienestar con una sola cifra.** Un RTP alto no hace que un juego sea inocuo. El efecto del diseño sobre las personas se estudia con evidencia y con métodos propios, no con una fórmula.

## Glosario bilingüe

- **Generador de números aleatorios (RNG) / random number generator**: programa o dispositivo que entrega números impredecibles en la práctica.
- **Pseudoaleatorio / pseudorandom**: generado con una fórmula determinista a partir de una semilla.
- **Semilla / seed**: valor inicial que determina toda la secuencia de un generador pseudoaleatorio.
- **Entropía / entropy**: medida de la incertidumbre real que alimenta a un generador.
- **Uniformidad / uniformity**: propiedad de que todos los valores posibles sean igual de probables.
- **Sesgo / bias**: desviación sistemática respecto a la distribución ideal.
- **Tabla de premios / paytable**: lista de resultados con su probabilidad y su pago.
- **Retorno teórico (RTP) / return to player**: esperanza del pago por unidad apostada.
- **Ventaja de la casa / house edge**: uno menos el retorno teórico.
- **Volatilidad / volatility**: dispersión de los resultados alrededor del promedio.
- **Varianza y desviación típica / variance and standard deviation**: medidas de dispersión.
- **Frecuencia de pago / hit frequency**: probabilidad de que una partida pague más que cero.
- **Evento bonus / bonus feature**: ronda especial con su propia tabla de resultados.
- **Jackpot / jackpot**: premio máximo de probabilidad muy pequeña.
- **Premio acumulado (progresivo) / progressive jackpot**: premio que crece con una parte de cada apuesta.
- **Error estándar / standard error**: desviación típica de un promedio, igual a σ dividido por la raíz de n.
- **Intervalo de confianza / confidence interval**: rango plausible para un valor desconocido.
- **Ji cuadrada / chi-square**: medida que compara frecuencias observadas con esperadas.
- **Valor p / p-value**: probabilidad de ver algo tan extremo si la hipótesis ideal fuera cierta.
- **Máquina de estados / state machine**: modelo de una partida como situaciones y transiciones permitidas.
- **Huella (resumen criptográfico) / hash**: resumen numérico que cambia si cambia el contenido.
- **Registro de eventos / event log**: anotación ordenada de lo ocurrido en el sistema.
- **Certificación / certification**: comprobación independiente de que el producto cumple lo declarado.
- **Prueba de conformidad / conformance test**: comparación del comportamiento real con la especificación.
- **Casi acierto / near miss**: resultado perdedor que parece cercano a uno ganador.
- **Falacia del jugador / gambler's fallacy**: creer que un resultado aleatorio se compensa con el pasado.

## Al terminar podrás

- Explicar cómo un generador pseudoaleatorio produce números y por qué la semilla importa.
- Detectar un sesgo de resto y corregirlo con rechazo.
- Leer una tabla de premios como una distribución discreta y comprobar que suma uno.
- Calcular el retorno teórico, la ventaja de la casa, la frecuencia de pago y la desviación típica de un juego sencillo.
- Distinguir entre el retorno teórico, el observado y el que percibe una persona en una sesión.
- Construir un intervalo aproximado para un retorno observado y decir si una diferencia es compatible con el azar.
- Calcular la probabilidad de ver un evento raro al menos una vez en n partidas.
- Describir una partida como máquina de estados y justificar la separación entre lógica y presentación.
- Explicar por qué una tabla se versiona, qué guarda un registro de auditoría y qué hace una certificación.
- Interpretar una prueba de ji cuadrada con sus límites.
- Analizar con criterio una afirmación sobre un juego electrónico, separando hecho, cálculo, norma e interpretación.
- Reconocer los efectos del diseño de la interfaz sobre la percepción y plantear preguntas serias sobre el bienestar.

## El hilo entre las clases

Las veintiséis clases forman una historia de cuatro actos.

El primer acto es el origen del azar y su traducción. Va del generador a la tabla de premios. Aquí se aprende que todo parte de números uniformes y que una tabla los convierte en pagos. Si el generador tiene un sesgo, la tabla ya no representa lo que dice.

El segundo acto es la medición. De la tabla salen el retorno, la volatilidad y la frecuencia. Son tres miradas a la misma distribución. El retorno mira el centro, la volatilidad mira la dispersión y la frecuencia mira la fracción de partidas con pago. Después se añaden los eventos bonus y los premios raros, que complican el cálculo sin cambiar su lógica.

El tercer acto es la comprobación. Las clases sobre pruebas estadísticas, certificación, intervalos y conformidad enseñan a pasar del cálculo a la evidencia. Aquí aparece el error estándar y la idea de que una muestra nunca coincide exactamente con la teoría. La verificación independiente y el versionado aseguran que lo aprobado es lo que se ejecuta.

El cuarto acto es el contexto humano. Las clases de interfaces, casi acierto, accesibilidad, menores y bienestar recuerdan que el producto lo usan personas. La matemática de los actos anteriores es necesaria, pero no suficiente: un juego perfectamente calculado puede estar diseñado de manera que perjudique a quien lo usa.

Los hilos transversales son tres. El primero es la separación entre lo decidido y lo mostrado, que une a las máquinas de estados, la presentación y la auditoría. El segundo es la trazabilidad: versión de la tabla, registro de eventos y huellas. El tercero es la honestidad estadística: no vender como certeza lo que es una estimación.

Una forma de repasar el hilo es hacerte una pregunta por acto. ¿Qué número se decide y con qué fórmula? ¿Qué se calcula a partir de la tabla? ¿Cómo sé que lo ejecutado coincide con lo calculado? ¿Qué le pasa a la persona que usa el producto? Si puedes responder a las cuatro, has entendido el bloque.

## Debates abiertos y límites

Este bloque toca temas donde no todo está resuelto. Conviene decirlo con claridad.

**La medición del bienestar.** No hay una única forma aceptada de medir el daño o el beneficio de un diseño. Los estudios disponibles tienen limitaciones: muestras sesgadas, datos observacionales, dificultad para aislar causas. Se pueden formular preguntas serias, pero no siempre cerrar respuestas. Cualquier cifra concreta debe contrastarse con la fuente original.

**La frontera entre diseño legítimo y diseño engañoso.** Una animación atractiva no es engañosa por sí misma. Pero ¿cuándo una celebración de pagos menores que la apuesta, un casi acierto exagerado o una pantalla que oculta el neto cruzan la línea? Las respuestas varían según la cultura, la norma y la ética de cada equipo.

**Cuánta transparencia es suficiente.** Publicar el retorno teórico es un paso. Pero ¿basta, sin la frecuencia de pago, la volatilidad o la distribución completa? ¿Qué nivel de detalle entiende una persona sin formación? Hay un equilibrio difícil entre información completa y comprensible.

**La calidad del azar y sus límites.** Ninguna batería de pruebas demuestra que un generador sea perfecto. Un generador puede pasar todas las pruebas conocidas y tener, aun así, una debilidad no descubierta. La certificación reduce el riesgo, no lo elimina.

**La IA y la computación cuántica.** Se discute a veces si podrían «predecir» un generador. Un generador de calidad, con entropía suficiente, no es predecible por esas vías. Los ataques reales explotan debilidades de implementación: semillas conocidas, estados filtrados o generadores mediocres. Las afirmaciones espectaculares deben ponerse en duda.

**Los límites de este bloque.** Todos los juegos y cifras son ficticios. El bloque no describe ningún producto real, no resume ninguna norma, no cita porcentajes de operadores y no ofrece asesoría jurídica, financiera ni de apuestas. Lo que dependa de una jurisdicción, de una fecha o de un texto vigente debe verificarse con fuente primaria. Y las veintiséis clases siguen siendo fichas por desarrollar, sin revisión humana independiente.

## Cómo estudiar el bloque

Sigue el orden de la secuencia. Las clases del núcleo dan el vocabulario y las del segundo bloque lo ponen a prueba. Saltar a las clases de bienestar sin haber visto el retorno y la volatilidad lleva a opiniones sin base.

Trabaja con un juego propio. Inventa una tabla de cinco o seis resultados, con probabilidades que sumen uno. Calcula su retorno, su frecuencia de pago y su desviación típica. Cámbiale un premio y observa qué se mueve. Este ejercicio, repetido tres o cuatro veces, vale más que releer la teoría.

Simula siempre. Escribe un pequeño programa que sortee partidas con semilla fija. Compara el retorno observado con el teórico para 100, 1.000 y 100.000 partidas. Ver cómo la diferencia se encoge, pero no desaparece, es la mejor manera de interiorizar el error estándar.

Estima antes de calcular. Antes de ejecutar nada, di en voz alta qué esperas: «debería salir algo cerca de 0,92» o «el margen debería ser de unos pocos centésimos». Si el resultado difiere mucho, busca el error en tu cálculo antes de culpar al azar.

Pregunta siempre por la fuente. Cuando alguien dé un porcentaje de retorno, una norma o una cifra, pregúntate si es una definición, un cálculo, una medición o una opinión. Y si es un dato regulatorio, ¿de qué fecha y de qué texto?

Usa la autoevaluación del bloque. Respóndela por tu cuenta antes de leer las soluciones. Anota los errores y relaciónalos con la sección «Errores frecuentes». Repite las preguntas falladas pasados unos días.

Trabaja con otras personas. Explica a alguien el retorno y la volatilidad sin usar fórmulas. Si lo logras, lo entiendes. Si alguien te discute un punto, mejor: la discusión revela lo que falta.

Respeta tu ritmo y cuida el tono. Este tema puede afectar a personas que lo viven de cerca. Si en algún momento sientes que el juego deja de ser un objeto de estudio y empieza a ser un problema personal, busca ayuda profesional o servicios de apoyo de tu zona. Estudiar el tema no requiere jugar.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas lo siguiente. No hace falta recordar fórmulas de memoria; hace falta usarlas con criterio.

- Dada una tabla de premios, calculas sin ayuda su retorno, su frecuencia de pago, su varianza y su desviación típica, y verificas el resultado con código.
- Explicas en palabras simples la diferencia entre retorno teórico, retorno observado y resultado de una sesión.
- Construyes un intervalo aproximado para un retorno observado y dices si una discrepancia es compatible con el azar.
- Calculas la probabilidad de ver un evento raro al menos una vez en n partidas y explicas por qué no «toca».
- Detectas un sesgo de resto en una conversión de rango y propones una corrección.
- Interpretas una prueba de ji cuadrada con sus límites.
- Describes una partida como máquina de estados y justificas la separación entre lógica y presentación.
- Explicas qué debe contener un registro de auditoría y por qué se versionan las tablas.
- Analizas un caso de diseño, como un casi acierto o una celebración de pagos pequeños, separando lo matemático de lo perceptivo.
- Respondes bien al menos ocho de las diez preguntas de la autoevaluación sin mirar las soluciones.

Una condición final y honesta: este bloque está en estado de temario revisado, con las clases por desarrollar. Ninguna declaración de «completo» es válida sin una revisión humana independiente, y este documento no la sustituye.

## Referencias

- Knuth, D. E., *The Art of Computer Programming*, volumen 2, «Seminumerical Algorithms»: tratamiento clásico de los generadores de números pseudoaleatorios y de sus pruebas estadísticas. Consulta en línea no verificada de la edición.
- L'Ecuyer, P. y Simard, R., «TestU01: A C library for empirical testing of random number generators», *ACM Transactions on Mathematical Software*: batería de pruebas para generadores. Consulta en línea no verificada.
- NIST, publicación especial 800-22, batería de pruebas estadísticas para generadores de números aleatorios y pseudoaleatorios en aplicaciones criptográficas. Consulta en línea no verificada de la revisión vigente.
- NIST, serie 800-90, recomendaciones sobre generadores de bits aleatorios y fuentes de entropía. Consulta en línea no verificada de la versión vigente.
- Schüll, N. D., *Addiction by Design: Machine Gambling in Las Vegas*: estudio etnográfico sobre diseño de máquinas y experiencia de uso. Consulta en línea no verificada.
- UK Gambling Commission, normas técnicas para juego remoto y software, y GLI, estándares de certificación: son ejemplos de documentos técnicos de referencia; sus versiones y vigencia deben consultarse en la fuente primaria. Consulta en línea no verificada.
- Feller, W., *An Introduction to Probability Theory and Its Applications*, volumen 1: base teórica de distribuciones discretas, esperanza y ley de los grandes números. Consulta en línea no verificada de la edición.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B47 Juegos de cartas](../B47/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B49 Casinos digitales →](../B49/README.md)**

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
