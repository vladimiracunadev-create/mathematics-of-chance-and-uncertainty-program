<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 50 — Economía de casinos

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

**[← B49 Casinos digitales](../B49/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B51 Hípica: estructura →](../B51/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 50 — Economía de casinos](../../assets/diagramas/bloques/B50.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia el negocio de un casino como un problema de números, riesgo y responsabilidad. No enseña a ganar dinero jugando ni a montar un operador. Enseña a leer unas cuentas: de dónde sale el dinero, adónde va y qué tan estable es lo que queda.

La idea de partida es sencilla. Un juego de azar con reglas fijas devuelve, a la larga, una fracción conocida de lo apostado. El resto se queda en la casa. Esa fracción es la ventaja matemática que ya conoces de bloques anteriores. La economía añade una pregunta nueva: qué pasa con esa ventaja cuando hay impuestos, costos, premios pendientes de pago, clientes que no son todos iguales y meses buenos y malos.

Verás pronto que casi todos los malentendidos nacen de mezclar palabras que suenan parecido. «Margen», «hold», «ingresos brutos» y «beneficio» no son sinónimos. Cada uno responde a una pregunta distinta y se calcula sobre una base distinta. Una parte importante del bloque consiste en ponerles nombre, base y unidad, y en no dejar que se confundan.

La segunda mitad del bloque pasa de lo esperado a lo incierto. El resultado de un mes no es el promedio teórico: es una sola extracción de una distribución con dispersión. Aparecen entonces la volatilidad, los premios que se acumulan como deudas (los jackpots), la liquidez para pagar a tiempo, la concentración de riesgos y las pruebas de estrés, que preguntan qué ocurre si las cosas salen mal.

Una advertencia de enfoque. Este es un programa de estudio e investigación. No es una plataforma de apuestas, no recomienda jugar y no ofrece asesoría financiera, tributaria ni jurídica. Todos los casos son ficticios y las cifras son de práctica. Cuando una norma, una tasa o una definición contable dependa de un país y de una fecha, el texto te dirá que hay que verificarla con la fuente primaria vigente, y no la afirmará por ti.

Un último punto de honestidad sobre el estado del trabajo. El temario de las veintidós clases está revisado, pero ninguna de ellas está desarrollada todavía: son fichas por desarrollar. Solo cinco clases de todo el programa, las de Aritmética (B01-C01, C03, C05, C07 y C09), están terminadas. Este documento es una guía de estudio que explica lo que se verá, no una clase cerrada ni revisada por una persona ajena al proyecto.

La justificación del bloque, tal como la fijó la revisión del temario, es que la economía debe explicar ingresos, pasivos y costos sin confundir margen y beneficio. Esa frase es el hilo de todo lo que sigue. Si al terminar sabes decir, ante una cifra, «¿sobre qué base está calculada, antes o después de qué, y con qué incertidumbre?», el bloque habrá cumplido su objetivo.

## Por qué está en ese lugar de la ruta

B50 tiene dos prerrequisitos de bloque: [B18](../B18/README.md), que trata las variables aleatorias, y [B41](../B41/README.md), que trata el diseño de loterías. Entre los dos suman las dos mitades de lo que hace falta aquí.

De B18 llega el lenguaje del resultado incierto. Un resultado de un juego es una variable aleatoria: tiene un valor esperado (lo que ocurre «en promedio») y una varianza (cuánto se aleja de ese promedio). Sin esas dos ideas no se puede distinguir entre lo que una casa espera ganar y lo que realmente gana en un mes. Toda la parte de volatilidad y de estrés se apoya en ellas.

De B41 llega la mecánica de los premios. Allí se estudia cómo un fondo de premios se reparte en niveles, cómo funcionan los pozos acumulados y qué significa el retorno al jugador. Aquí lo retomamos desde el otro lado del mostrador: ya no preguntamos cuánto recibe quien acierta, sino qué obligación contrae quien organiza el juego y cómo la registra.

Hay también una razón de orden pedagógico. La economía de un casino es un buen lugar para practicar una disciplina que atraviesa el programa: no confundir un promedio con un resultado. Quien llega aquí ya ha visto la ley de los grandes números. Ahora la ve aplicada a un negocio real, donde el «largo plazo» de la teoría convive con un mes concreto y con facturas que vencen.

Finalmente, el bloque está en esta posición porque conecta lo técnico con lo social. Un modelo financiero que ignora los costos que el juego causa a otras personas está incompleto. Por eso las últimas clases tratan la protección del consumidor y las externalidades. Es mejor llegar a ellas con las herramientas matemáticas ya firmes, para poder discutirlas con datos y no solo con opiniones.

## Antes de empezar

Necesitas tener a mano cuatro ideas. La primera es el valor esperado: el promedio ponderado de los resultados posibles de una variable aleatoria. La segunda es la varianza y su raíz, la desviación típica, que miden cuánto suelen alejarse los resultados del promedio. La tercera es el retorno al jugador (RTP, por *return to player*): la fracción de lo apostado que se devuelve en premios a largo plazo. La cuarta es la aritmética de porcentajes, incluida la diferencia entre un cambio relativo y un cambio en puntos porcentuales.

Si alguna de esas ideas está floja, repasa B18 y B41 antes de seguir. No hace falta ser experto en contabilidad. Cada término contable se explica la primera vez que aparece, con una analogía y con su límite.

Los ejemplos usan Python como cuaderno de comprobación. Los fragmentos son cortos y se apoyan en la biblioteca estándar: promedio y desviación con el módulo `statistics`, distribución normal con `NormalDist` y sorteos con `random`. No hace falta programar de antemano; basta con leer el resultado y compararlo con tu cálculo a mano.

Una nota sobre cifras y notación. En el texto escribimos los números con punto como separador de miles y coma como separador decimal, como se hace en español. Dentro del código se usa el punto decimal, porque es lo que entiende el lenguaje. Todo el dinero del bloque es ficticio y se expresa en una unidad genérica, sin moneda concreta.

Dos hábitos te ayudarán desde la primera clase. El primero es escribir siempre la base de cualquier porcentaje: «4 % de las apuestas», «25 % de los ingresos brutos». Un porcentaje sin base no significa nada. El segundo es separar, en cada cifra, lo que es un dato, lo que es un supuesto y lo que es una interpretación. Una tasa de impuesto que aparece en un ejemplo es un supuesto de práctica, no un dato del mundo.

Por último, una regla de seguridad intelectual del programa. Aquí no se usan datos de personas, ni credenciales, ni conexiones a operadores o bancos. Todo se hace con números sintéticos. Si en algún momento quieres contrastar un caso con la realidad, la ruta correcta es la fuente primaria de la jurisdicción y de la fecha que te interesen, y no la memoria ni un resumen de segunda mano.

## Mapa del bloque

El bloque tiene veintidós clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que fijan el vocabulario y las ideas básicas: margen, hold, ingresos brutos, costos, impuestos, riesgo agregado, reservas, concentración, pruebas de estrés y protección del consumidor. La segunda, llamada profundización y transferencia, reúne doce clases que bajan al detalle: definiciones contables de los ingresos brutos de juego, premios devengados y pagados, pasivos por jackpots, flujos de caja, costos tecnológicos, tributos por jurisdicción, riesgo de contraparte, correlación de premios, volatilidad de ingresos, escenarios de estrés, externalidades y auditoría.

El diagrama siguiente muestra cómo se apoyan las ideas unas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  M[Margen] --> H[Hold]
  H --> G[Ingresos brutos]
  G --> C[Costos]
  G --> I[Impuestos]
  C --> N[Resultado neto]
  I --> N
  H --> RA[Riesgo agregado]
  RA --> RE[Reservas]
  RA --> CO[Concentración]
  RE --> PE[Pruebas de estrés]
  CO --> PE
  PE --> PC[Protección del consumidor]
  G --> DC[Definiciones contables]
  DC --> PD[Premios devengados y pagados]
  PD --> PJ[Pasivos por jackpots]
  PJ --> FC[Flujos de caja y liquidez]
  CO --> CP[Correlación de premios]
  RA --> VI[Volatilidad de ingresos]
  VI --> ES[Escenarios de estrés]
  PC --> EX[Externalidades]
  ES --> AU[Auditoría y límites del modelo]
  EX --> AU
```

La primera figura es una cascada contable de un caso ficticio. Parte del dinero apostado, descuenta los premios pagados para llegar a los ingresos brutos de juego, y de ahí resta el impuesto, los costos operativos y el mercadeo hasta el resultado neto. Al pie muestra tres porcentajes distintos sobre el mismo mes: 4,5 % de retención sobre apuestas, 25 % de resultado neto sobre los ingresos brutos y 1,125 % de resultado neto sobre las apuestas. Es la imagen que más conviene recordar: una sola cifra de dinero admite varias bases, y cada base cuenta una historia distinta.

![Cascada contable de un caso ficticio: de las apuestas al resultado neto, con tres porcentajes sobre bases distintas](../../assets/diagrams/B50/01-de-apuestas-a-resultado.svg)

La segunda figura es una campana: la distribución aproximada del resultado mensual de un juego ficticio. La línea verde marca el promedio, la roja un escenario de estrés a dos desviaciones por debajo, y la zona sombreada a la izquierda del cero es la región de pérdida. Resume la segunda mitad del bloque: lo esperado es una cosa y lo que ocurre en un mes concreto es otra. Además, la nota al pie anticipa una lección importante, que la campana es una aproximación y que en juegos con premios muy altos la cola real es más gruesa.

![Campana del resultado mensual de un juego ficticio, con media, escenario de estrés y zona de pérdida](../../assets/diagrams/B50/02-esperado-volatilidad-estres.svg)

Fíjate en que los números de las clases del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que los de la profundización avanzan de uno en uno (C21 a C32). Es un detalle de la numeración heredada. No indica dificultad: lo que manda es la secuencia de estudio de la tabla de clases.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B50-C01 — Margen](B50-C01.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C03 — Hold](B50-C03.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C05 — Ingresos brutos](B50-C05.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C07 — Costos](B50-C07.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C09 — Impuestos](B50-C09.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C11 — Riesgo agregado](B50-C11.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C13 — Reservas](B50-C13.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C15 — Concentración](B50-C15.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C17 — Pruebas de estrés](B50-C17.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C19 — Protección del consumidor](B50-C19.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C21 — Ingresos brutos de juego y definiciones contables](B50-C21.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C22 — Premios devengados y pagados](B50-C22.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C23 — Pasivos por jackpots](B50-C23.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C24 — Flujos de caja y liquidez](B50-C24.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C25 — Costos tecnológicos y operativos](B50-C25.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C26 — Tributos por jurisdicción](B50-C26.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C27 — Riesgo de contraparte](B50-C27.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C28 — Concentración y correlación de premios](B50-C28.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C29 — Estimación de volatilidad de ingresos](B50-C29.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C30 — Escenarios de estrés](B50-C30.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C31 — Externalidades y costos sociales](B50-C31.md) | 📝 ficha (por desarrollar) | B18, B41 |
| [B50-C32 — Auditoría financiera y límites del modelo](B50-C32.md) | 📝 ficha (por desarrollar) | B18, B41 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y las conexiones con otras clases. Todas las clases de este bloque son fichas por desarrollar: el temario está revisado, pero ninguna está escrita todavía.

### B50-C01 — Margen

La pregunta de esta clase es cuánto de cada unidad que entra se queda en la casa. El margen es una razón: una ganancia dividida entre una base. La idea central es que sin decir la base la cifra no se entiende. Un margen sobre apuestas, uno sobre ingresos brutos y uno sobre ingresos totales son números distintos para el mismo mes.

Un ejemplo breve: si de 50 millones apostados la casa retiene 2,25 millones, su margen sobre apuestas es 4,5 %. Si después de impuestos y costos le quedan 562.500, su margen neto sobre apuestas es 1,125 %, y sobre los ingresos brutos es 25 %. Los tres son correctos y ninguno sustituye a los otros.

Lo que más cuesta es resistir la tentación de comparar márgenes con bases distintas. Conecta con Hold, que es el margen observado, y con Costos e Impuestos, que explican por qué el margen bruto no es el beneficio.

### B50-C03 — Hold

Responde a cuánto retuvo la casa en un periodo real, frente a cuánto esperaba retener la teoría. El hold es la fracción de lo apostado que se queda en la casa en un lapso concreto. La idea central es que el hold observado es una variable aleatoria, mientras que la ventaja teórica es un parámetro fijo del juego.

Un ejemplo breve: con una ventaja teórica de 4 % y 100.000 apuestas de una unidad, el esperado es 4.000. Si se observan 3.100, el hold es 3,1 %. La diferencia de 0,9 puntos porcentuales puede ser puro azar. La clase enseña a medir con la desviación típica si una diferencia es llamativa o normal.

Cuesta aceptar que un hold bajo en un mes no prueba que algo falle. Conecta con Margen, con Estimación de volatilidad de ingresos y con Auditoría, donde se decide cuándo una desviación merece investigarse.

### B50-C05 — Ingresos brutos

La pregunta es qué se cuenta exactamente como ingreso de un juego. Los ingresos brutos de juego, llamados a menudo GGR por *gross gaming revenue*, son en esencia las apuestas menos los premios pagados. La idea central es que son un resultado antes de impuestos, costos y otros ajustes, y que por eso no son el beneficio.

Un ejemplo breve: 50 millones apostados y 47,75 millones devueltos dejan 2,25 millones de ingresos brutos. Sobre esa cifra se aplican después los demás conceptos. La clase aclara que las apuestas no son ingresos: lo apostado vuelve en gran parte a los jugadores.

Lo que cuesta es distinguir apuestas, ingresos brutos e ingresos netos, tres cifras muy distintas. Conecta con Margen y Hold, y se afina en la clase de definiciones contables, donde se ve que cada jurisdicción puede definir la base de forma algo diferente.

### B50-C07 — Costos

Responde a qué hay que pagar para que el juego exista. Los costos son los recursos que consume el negocio: personal, tecnología, instalaciones, licencias, mercadeo y cumplimiento. La idea central es separar los costos fijos, que existen aunque no se juegue nada, de los variables, que crecen con la actividad.

Un ejemplo breve: si el costo operativo del mes es 900.000 y el de mercadeo es 450.000, suman 1,35 millones. Con ingresos brutos de 2,25 millones, antes de impuestos quedan 900.000. Y si el volumen cayera a la mitad, los fijos seguirían ahí y el margen se estrecharía mucho más que la mitad.

Cuesta ver que un costo fijo convierte un buen margen unitario en un resultado frágil. Conecta con Ingresos brutos y con Impuestos, y se amplía en Costos tecnológicos y operativos.

### B50-C09 — Impuestos

La pregunta es cuánto de lo que gana la casa pertenece, por norma, a otra parte. Los impuestos y gravámenes del juego pueden calcularse sobre distintas bases, por ejemplo sobre los ingresos brutos o sobre lo apostado, y las tasas dependen de cada jurisdicción y de cada fecha. La idea central es que la base importa tanto como la tasa.

Un ejemplo breve y puramente ficticio: un gravamen del 15 % sobre 2,25 millones de ingresos brutos son 337.500. El mismo 15 % aplicado sobre las apuestas sería una carga enorme, de 7,5 millones, mayor que todos los ingresos brutos. Ese contraste muestra por qué una norma se lee con la base en la mano.

Lo que cuesta es no asumir tasas universales: ninguna lo es. La clase enseña el método de lectura, no cifras. Conecta con Ingresos brutos y se desarrolla en Tributos por jurisdicción.

### B50-C11 — Riesgo agregado

Responde a qué pasa cuando se suman muchos juegos, mesas y jugadores. El riesgo agregado es la variabilidad del resultado total. La idea central es que la dispersión de una suma de resultados independientes crece más despacio que la suma misma: con n apuestas independientes, la desviación crece como la raíz de n, mientras que el esperado crece como n.

Un ejemplo breve: con 1.000 apuestas de un juego ficticio el esperado es 40 y la desviación 172; con 1.000.000 el esperado es 40.000 y la desviación 5.448. La razón entre desviación y esperado baja de 4,3 a 0,14. Por eso la escala estabiliza el resultado.

Cuesta recordar que ese efecto exige independencia, y que si los resultados se mueven juntos el ahorro de riesgo se pierde. Conecta con Hold, con Concentración y con Correlación de premios.

### B50-C13 — Reservas

La pregunta es cuánto dinero conviene tener apartado para cubrir lo que pueda salir mal. Una reserva es un colchón de recursos disponibles para absorber pérdidas o pagar obligaciones. La idea central es que su tamaño se elige a partir de un nivel de confianza y de una medida de dispersión, no a ojo.

Un ejemplo breve: si el resultado semanal tiene media 40.000 y desviación 5.448, un colchón que cubra hasta dos desviaciones por debajo de la media cubre la mayoría de los casos con holgura. Pero si el juego tiene premios altos, esa regla puede quedarse corta, y la clase explica por qué.

Cuesta aceptar que cubrir «casi siempre» no es cubrir «siempre». Conecta con Riesgo agregado, con Pruebas de estrés y con Flujos de caja y liquidez.

### B50-C15 — Concentración

Responde a cuánto depende el negocio de pocas piezas. La concentración mide si los ingresos o los riesgos se reparten entre muchos elementos o se amontonan en unos pocos. La idea central es que una cifra resumen, como el índice de Herfindahl-Hirschman (suma de los cuadrados de las cuotas), permite comparar situaciones distintas con un solo número.

Un ejemplo breve: con cinco juegos que aportan el 40, 25, 15, 10 y 10 % de los ingresos, el índice vale 2.650 sobre un máximo de 10.000. Con cinco juegos iguales valdría 2.000. Equivale a tener unos 3,8 juegos «efectivos» en vez de cinco.

Lo que cuesta es entender que el número de productos no es la diversificación real. Conecta con Riesgo agregado y con Concentración y correlación de premios.

### B50-C17 — Pruebas de estrés

La pregunta es qué ocurre si sucede algo malo y plausible. Una prueba de estrés es un ejercicio de simulación o de cálculo en el que se fuerzan condiciones adversas para ver si el negocio aguanta. La idea central es que no predice el futuro: explora la fragilidad.

Un ejemplo breve: en un juego ficticio se espera acumular 26.000 en premios altos por mes y se pregunta qué ocurre si el número de premios altos supera al esperado en tres desviaciones. El pago asciende a unos 30.800, casi 4.800 más de lo previsto. Una reserva diseñada solo con el promedio no lo habría visto.

Cuesta elegir escenarios que no sean ni inofensivos ni absurdos. Conecta con Reservas, con Concentración y con Escenarios de estrés.

### B50-C19 — Protección del consumidor

Responde a qué obligaciones tiene el negocio hacia quienes juegan. La protección del consumidor reúne las reglas y prácticas que reducen daños: información clara, límites, autoexclusión, tratamiento honesto de los premios y reclamaciones. La idea central es que un negocio puede ser rentable y, a la vez, causar costos a otras personas, y que ambas cosas deben mirarse juntas.

Un ejemplo breve de análisis: si una medida reduce el gasto de un grupo reducido que concentra gran parte de los ingresos, el efecto en las cuentas puede ser notable. La clase enseña a plantear esa tensión con datos ficticios y sin esconderla, y a no tratar el daño como un detalle.

Cuesta no caer en una visión puramente comercial ni puramente moral: se pide describir. Conecta con Externalidades y costos sociales y con Auditoría.

### B50-C21 — Ingresos brutos de juego y definiciones contables

La pregunta es por qué dos informes pueden dar cifras diferentes de ingresos para el mismo mes. La respuesta está en las definiciones: qué se resta, qué se difiere, cuándo se reconoce un ingreso y cómo se tratan bonos, jackpots y comisiones. La idea central es que cada cifra viene con una definición, y que sin ella no puede compararse.

Un ejemplo breve: si un bono de 100.000 se otorga a los jugadores, una definición lo trata como menor ingreso y otra como costo de mercadeo. El GGR cambia, aunque el dinero real sea el mismo. La clase enseña a preguntar siempre «¿según qué definición?».

Lo que cuesta es aceptar que no existe una definición universal. Hay que leer la norma contable o regulatoria aplicable y su fecha. Conecta con Ingresos brutos y con Premios devengados y pagados.

### B50-C22 — Premios devengados y pagados

Responde a la diferencia entre deber un premio y haberlo pagado. Un premio devengado es el que ya se ganó y se reconoce como obligación; el pagado es el que salió de caja. La idea central es que el momento del reconocimiento y el momento del pago pueden separarse, sobre todo en premios grandes o pagados en cuotas.

Un ejemplo breve: un premio ficticio de un millón, pagadero en veinte cuotas iguales, se devenga completo el día que se gana, pero solo sale de caja 50.000 por periodo. Si se mira solo la caja, el mes del premio parece muy bueno y el siguiente también, y se oculta una deuda.

Cuesta separar «contabilidad» de «caja». Conecta con Ingresos brutos de juego y definiciones contables, con Pasivos por jackpots y con Flujos de caja y liquidez.

### B50-C23 — Pasivos por jackpots

La pregunta es qué debe la casa cuando hay un premio progresivo en marcha. Un jackpot progresivo crece con una parte de cada apuesta. Ese dinero ya no es de la casa: es una obligación futura. La idea central es que la contribución a un jackpot se registra como pasivo, no como ganancia.

Un ejemplo breve: si el saldo inicial es 400.000, las contribuciones del mes son 200.000 y se paga un premio de 150.000, el saldo final es 450.000. Ese saldo es una deuda con cualquier jugador futuro, aunque aún no tenga rostro.

Lo que cuesta es no tratar el pozo como un ingreso. Conecta con Premios devengados y pagados, con Reservas y con Flujos de caja y liquidez.

### B50-C24 — Flujos de caja y liquidez

Responde a si hay dinero disponible cuando hay que pagar. Un negocio puede tener ganancias en el papel y quedarse sin caja, y ese es precisamente el riesgo de liquidez. La idea central es distinguir el resultado contable del flujo de efectivo y mirar cuándo entra y cuándo sale cada importe.

Un ejemplo breve: un premio mayor que debe pagarse en cinco días, con caja libre para tres, es un problema de liquidez aunque la empresa sea muy rentable. La clase enseña a armar un calendario de entradas y salidas y a medir la brecha.

Cuesta recordar que los premios pueden llegar de golpe. Conecta con Reservas, Pasivos por jackpots y Riesgo de contraparte.

### B50-C25 — Costos tecnológicos y operativos

La pregunta es qué cuestan la plataforma, la seguridad y la operación. Incluye servidores, licencias de software, auditorías técnicas, atención al cliente y cumplimiento. La idea central es que son costos en buena parte fijos, y que el volumen necesario para cubrirlos se calcula con un punto de equilibrio.

Un ejemplo breve: si el costo operativo mensual es 900.000 y el margen bruto es 4,5 % sobre las apuestas, hacen falta 20 millones de apuestas solo para cubrir ese costo, antes de impuestos y mercadeo. Es una cuenta que se hace de cabeza y que sorprende.

Cuesta pensar en el costo por apuesta en vez del costo total. Conecta con Costos y con Estimación de volatilidad de ingresos.

### B50-C26 — Tributos por jurisdicción

Responde a cómo cambia el resultado según dónde se opere. Las bases, las tasas, las exenciones y las obligaciones de informar difieren entre países, regiones y fechas. La idea central es que la comparación entre jurisdicciones exige llevar todo a una misma base antes de hablar de cuál «cobra más».

Un ejemplo breve de método: dos regímenes ficticios, uno del 10 % sobre apuestas y otro del 20 % sobre ingresos brutos. Con un hold del 4 %, el primero equivale a 10 / 4, es decir, 250 % de los ingresos brutos, y el segundo a 20 %. A simple vista el 10 % parecía menor.

Cuesta resistirse a comparar tasas sin bases. La clase no entrega cifras reales: enseña a leer la fuente primaria. Conecta con Impuestos y con Definiciones contables.

### B50-C27 — Riesgo de contraparte

La pregunta es qué pasa si quien debe pagarte, o a quien debes pagar, no cumple. Riesgo de contraparte es la posibilidad de que la otra parte de un contrato incumpla. En este contexto incluye proveedores de plataforma, procesadores de pago y quienes mantienen fondos de jugadores.

Un ejemplo breve: si un procesador retiene 300.000 de fondos pendientes y quiebra, esa cifra puede perderse o demorarse. La clase enseña a medir la exposición, es decir, cuánto dinero depende de una sola contraparte.

Lo que cuesta es notar riesgos que no aparecen en el juego, sino en la cañería que lo rodea. Conecta con Concentración y con Flujos de caja y liquidez.

### B50-C28 — Concentración y correlación de premios

Responde a si los premios grandes pueden llegar juntos. Dos juegos pueden tener premios independientes o pueden depender de un mismo evento. La idea central es que la dispersión de una suma depende de la correlación, que es una medida de cuánto se mueven dos cantidades a la vez.

Un ejemplo breve: dos juegos con desviación 1.000 cada uno. Si son independientes, la desviación de la suma es 1.414. Si están correlacionados en 0,5 sube a 1.732. Si se mueven por completo juntos llega a 2.000, sin ahorro alguno.

Cuesta ver la correlación escondida, por ejemplo un jackpot compartido entre varios locales. Conecta con Riesgo agregado, Concentración y Pruebas de estrés.

### B50-C29 — Estimación de volatilidad de ingresos

La pregunta es cuánto varían los ingresos de un mes a otro y cómo medirlo con pocos datos. La volatilidad se resume con la desviación típica y con el coeficiente de variación, que es la desviación dividida entre la media. La idea central es que con pocos periodos la estimación misma es incierta.

Un ejemplo breve: seis meses ficticios con ingresos brutos de 2,10, 2,35, 1,90, 2,60, 2,20 y 2,45 millones dan media 2,267 y desviación 0,252, un coeficiente de 11,1 %. Con solo seis datos, ese 11 % es un orden de magnitud, no una verdad precisa.

Cuesta aceptar que la volatilidad histórica no garantiza la futura. Conecta con Hold, Riesgo agregado y Escenarios de estrés.

### B50-C30 — Escenarios de estrés

Responde a cómo diseñar casos adversos con método. Un escenario de estrés combina supuestos coherentes, por ejemplo una racha de premios altos junto con una caída de volumen y un aumento de costos. La idea central es que los escenarios deben ser plausibles, trazables y comparables.

Un ejemplo breve: partiendo de un resultado esperado de 4.000, un escenario a dos desviaciones deja unos 555. Otro, con una racha de premios altos a tres desviaciones, puede dejarlo en pérdidas. Se pregunta qué reserva cubre cada uno.

Cuesta no diseñar escenarios para «aprobar». Conecta con Pruebas de estrés, Reservas y Auditoría.

### B50-C31 — Externalidades y costos sociales

La pregunta es qué costos del juego no pagan quienes lo organizan. Una externalidad es un efecto sobre terceros que no queda reflejado en el precio. En el juego pueden incluir costos sanitarios, familiares o laborales. La idea central es que medirlos es difícil y que los estudios disponibles discrepan.

Un ejemplo breve de análisis: se compara la recaudación ficticia de un gravamen con una estimación hipotética de costos sociales y se discuten qué supuestos la hacen inclinarse a un lado u otro. No se afirma un resultado: se muestra el método.

Cuesta separar lo medible de lo opinable. Conecta con Protección del consumidor y Auditoría.

### B50-C32 — Auditoría financiera y límites del modelo

Responde a cómo se verifica que las cuentas dicen lo que dicen y hasta dónde llegan los modelos. Una auditoría contrasta registros con evidencia, y un modelo siempre simplifica. La idea central es que toda cifra del bloque debe llevar sus supuestos, su base y su margen de error.

Un ejemplo breve: un hold del 3,1 % frente a un 4 % teórico, con 100.000 apuestas, queda a medio desvío típico del esperado. No hay motivo de alarma. Con diez millones de apuestas, la misma diferencia sería alarmante. La clase enseña esa diferencia.

Cuesta aceptar que un modelo correcto puede dar una conclusión equivocada si sus supuestos fallan. Cierra el bloque y conecta con casi todas las clases anteriores.

## Conceptos clave paso a paso

### Paso 1: el dinero que entra no es el dinero que queda

Empieza por una imagen cotidiana. Imagina una tienda que cambia fichas por dinero y devuelve casi todo en premios. La caja ve pasar muchísimo dinero, pero casi todo vuelve a salir. Lo que se queda es una parte pequeña. Esa parte pequeña es la que sostiene el negocio.

Por eso hay que distinguir al menos tres cantidades. La primera son las apuestas: todo lo que los jugadores ponen en juego. La segunda son los premios: lo que se devuelve. La tercera es la diferencia entre ambas, los ingresos brutos de juego. La analogía de la tienda tiene un límite: en un casino real hay además bonos, comisiones, jackpots y devoluciones que complican la resta. Las veremos en las clases de definiciones contables.

La lección práctica es que el tamaño de las apuestas impresiona, pero no dice nada sobre el negocio. Un casino puede mover cifras enormes y tener un resultado modesto. Lo que importa es la fracción que se retiene y cuánto cuesta producirla.

### Paso 2: margen y hold, una razón y su espejo

Un margen es una razón: una ganancia dividida entre una base. Si la ganancia son 2,25 millones y la base son 50 millones de apuestas, el margen es 0,045, o sea 4,5 %. El símbolo «%» significa «por cada cien». Es solo otra forma de escribir una fracción con denominador cien.

El hold es el margen observado en un periodo real. Se llama así porque mide cuánto «sostuvo» la casa de lo apostado. Junto a él está la ventaja teórica, que es el margen esperado según las reglas del juego. Es la misma idea que el retorno al jugador, pero vista desde la casa: si el RTP es 96 %, la ventaja teórica es 4 %. Un valor es el complemento del otro.

Conviene fijarse en un matiz. La ventaja teórica es un número fijo, determinado por el diseño del juego. El hold es un número que cambia cada mes, porque depende de lo que realmente ocurrió. Comparar uno con otro es como comparar la probabilidad de cara de una moneda con la proporción de caras en diez lanzamientos.

### Paso 3: del bruto al neto, sin saltarse etapas

Entre los ingresos brutos y el resultado neto hay varias etapas. Se restan los impuestos y gravámenes, que dependen de la norma de cada lugar. Se restan los costos operativos, que incluyen personal, tecnología y cumplimiento. Se restan los costos de captar y retener clientes. Lo que queda es un resultado antes de otras partidas que aquí no tratamos, como intereses o amortizaciones.

La imagen mental útil es una cascada: el agua cae por escalones y en cada uno se pierde una parte. La primera figura del bloque dibuja justo eso. El límite de la imagen es que algunos escalones no son proporcionales. Un costo fijo no baja cuando baja el volumen, de modo que la cascada no es una simple multiplicación por factores.

Aquí aparece el error más grave del tema: llamar «beneficio» a los ingresos brutos. Con las cifras del caso ficticio, los ingresos brutos son 2,25 millones y el resultado neto es 562.500. Quien confunda ambas cifras sobrestima el resultado en casi cuatro veces.

### Paso 4: el valor esperado y la desviación de un mes

Cada apuesta es una variable aleatoria: un número cuyo valor depende del azar. Su valor esperado es el promedio ponderado de los resultados posibles, donde cada resultado pesa según su probabilidad. Su desviación típica, que es la raíz cuadrada de la varianza, mide el alejamiento típico respecto al promedio.

Cuando se suman n apuestas independientes, ocurren dos cosas. El valor esperado total es n veces el de una apuesta. La desviación típica total es la raíz de n veces la de una apuesta. La palabra «independientes» quiere decir que el resultado de una apuesta no cambia las probabilidades de otra. Esa condición es esencial y la discutiremos al hablar de correlación.

De ahí sale una regla de oro. Con pocas apuestas, la desviación es grande respecto al esperado, y el resultado se parece poco al promedio. Con muchas, la desviación relativa baja como uno entre la raíz de n. La casa gana «a la larga» porque tiene muchísimas apuestas. En un mes concreto, de un juego con premios altos, puede perder.

### Paso 5: devengar frente a pagar

Aquí entra una idea contable que cuesta al principio. Devengar significa reconocer una obligación o un ingreso en el momento en que nace, aunque el dinero se mueva después. Pagar significa que el dinero sale de caja. Son dos fechas distintas.

Imagina que una persona gana un premio que se pagará en cuotas durante años. En el momento del premio la casa ya debe todo el importe. Si solo mirara la caja, vería una salida pequeña ese mes y pensaría que va bien. Mirando el devengo, ve la deuda completa. La analogía de una compra a plazos sirve: quien compra un coche a veinte cuotas ya debe todo el coche el primer día.

El límite de la analogía es que los premios pueden tener reglas propias de reconocimiento según la norma. Por eso la clase insiste en leer la definición aplicable y no suponerla.

### Paso 6: el jackpot como deuda

Un jackpot progresivo crece con una porción de cada apuesta, y se paga a quien lo gane. Mientras nadie lo gana, el dinero se acumula. ¿De quién es? De nadie en concreto, pero la casa se ha comprometido a pagarlo. Por eso se trata como pasivo: una obligación futura.

El saldo se mueve con una cuenta muy sencilla. Saldo final igual a saldo inicial más contribuciones menos premios pagados. Con cifras ficticias, 400.000 más 200.000 menos 150.000 deja 450.000. Una casa que contara esas contribuciones como ganancia estaría gastando un dinero que ya prometió.

Una observación importante: el pasivo existe aunque el premio tarde años en caer, y el momento en que cae es aleatorio. Esa aleatoriedad es la que hace delicado el pasivo, y la que motiva las reservas.

### Paso 7: liquidez, cuando el problema es el calendario

La liquidez es la facilidad para disponer de dinero cuando hace falta. Una empresa puede ser rentable y, aun así, fallar en pagar a tiempo si el dinero está inmovilizado. Es el viejo problema de tener patrimonio pero no efectivo.

Para estudiarla se arma un calendario de flujos: qué entra y qué sale cada día o semana. La brecha entre ambos, acumulada, muestra cuánto efectivo se necesita en el peor momento. Los premios grandes pueden crear un pico de salida, y la clase de liquidez enseña a anticiparlo.

La analogía de la cuenta corriente del hogar sirve y también falla. Se parece en que un gasto grande de un día puede dejar a cero la cuenta. Falla en que la casa tiene miles de pagos pequeños y pocos grandes, y los grandes son los que importan.

### Paso 8: concentración y correlación, o por qué sumar no siempre ayuda

La diversificación reduce el riesgo solo si las piezas no se mueven juntas. La concentración mide cuánto pesa cada pieza en el total. El índice de Herfindahl-Hirschman (HHI) suma los cuadrados de las cuotas expresadas en porcentaje. Va de casi cero, con muchísimas piezas pequeñas, a 10.000, con una sola pieza.

La correlación mide cuánto se mueven dos cantidades a la vez, en una escala de menos uno a uno. Con correlación cero, la desviación de una suma de dos piezas iguales es raíz de dos veces la de una. Con correlación uno, es el doble. Cuanto mayor la correlación, menos ahorro de riesgo.

Un caso típico de correlación oculta es el premio compartido entre varias salas: parecen juegos distintos, pero un solo suceso aleatorio les afecta a todos. Eso es lo que la clase de concentración y correlación de premios enseña a detectar.

### Paso 9: estrés, o preguntar «¿y si sale mal?»

El promedio y la desviación describen lo normal. El estrés explora lo raro. Se escoge un escenario adverso, se calcula su efecto y se compara con los recursos disponibles. Esa comparación responde a si la casa aguantaría.

La campana de la segunda figura ayuda a pensar, pero engaña en un punto. Es simétrica y delgada en las colas, y los juegos con premios muy altos tienen resultados asimétricos con colas gruesas. En la simulación del ejemplo 2, la normal predice un 1 % de meses en pérdida, y la simulación da 2,5 %. Por eso el estrés se hace con simulación o con casos extremos explícitos, y no solo con una fórmula.

Un escenario de estrés no es una predicción ni una promesa. Es una pregunta bien formulada. Su valor está en lo que revela de las debilidades, no en la probabilidad de que ocurra.

### Paso 10: lo que el modelo no ve

Toda esta maquinaria supone que las probabilidades del juego son las que dice el diseño y que los jugadores no cambian el juego. En la práctica hay fallos de software, errores humanos, fraude, cambios de normas y comportamientos que el modelo no recoge. A eso se le llama riesgo de modelo.

También hay un límite ético. Un modelo que solo cuenta dinero puede ignorar daños reales. Por eso las clases finales tratan la protección del consumidor y los costos sociales. No se trata de moralizar, sino de completar el cuadro: una cuenta que omite costos que alguien paga es una cuenta incompleta.

Por último, la auditoría es el contrapeso. Un auditor no confía en la cifra: la contrasta con evidencia. Quien aprende a pensar como auditor aprende a preguntar de dónde sale cada número, y esa es la mejor defensa frente a una cifra bonita pero engañosa.

## Ejemplos guiados

Todos los casos son ficticios y las cifras se comprobaron ejecutando código. El programa completo está al principio del primer ejemplo y se reutiliza.

### Ejemplo 1: de las apuestas al resultado neto

Un casino ficticio recibe 50.000.000 en apuestas en un mes y devuelve en premios el 95,5 %. Se supone, solo para practicar, un gravamen del 15 % sobre los ingresos brutos, costos operativos de 900.000 y mercadeo de 450.000. ¿Cuánto es cada cifra y qué porcentajes salen?

Paso 1: los premios son 50.000.000 por 0,955, es decir, 47.750.000. Paso 2: los ingresos brutos son la diferencia, 2.250.000, que es el 4,5 % de las apuestas. Paso 3: el gravamen es el 15 % de 2.250.000, o sea 337.500. Paso 4: los costos suman 1.350.000. Paso 5: el resultado neto es 2.250.000 menos 337.500 menos 1.350.000, que da 562.500.

Los tres porcentajes son: 4,5 % de retención sobre apuestas, 25 % de neto sobre ingresos brutos y 1,125 % de neto sobre apuestas. Mismo mes, tres cifras correctas. La primera figura del bloque lo muestra.

```python
apuestas = 50_000_000
ggr = apuestas * (1 - 0.955)
neto = ggr - 0.15 * ggr - 900_000 - 450_000
print(ggr, neto, ggr / apuestas, neto / ggr, neto / apuestas)
```

La salida es 2250000.0, 562500.0, 0.045, 0.25 y 0.01125. Observa que el resultado neto es menos de la cuarta parte de lo que se habría llamado «ganancia» al leer solo los ingresos brutos.

### Ejemplo 2: ¿es normal un hold bajo?

Un juego ficticio paga, por cada unidad apostada, 0 con probabilidad 0,8074, 2 con 0,15, 10 con 0,04 y 100 con 0,0026. Su retorno es 0,96 y la ventaja teórica es 4 %. Con 100.000 apuestas de una unidad, el esperado de ingresos brutos es 4.000.

La desviación de un pago individual es 5,448, así que la de 100.000 apuestas es 5,448 por la raíz de 100.000, es decir, 1.722,7. Si se observan 3.100, el hold es 3,1 %. La diferencia con lo esperado es 900, que equivale a 0,52 desviaciones. Es una diferencia común: no hay nada que investigar.

En una simulación con semilla 7 de 200 «meses», el promedio de ingresos brutos fue 4.016,6, el peor mes fue −1.236, el mejor 7.958, y cinco meses salieron en pérdida, es decir, el 2,5 %. La normal habría dicho 1,01 %. La lección es doble: lo esperado se cumple en promedio, y la aproximación normal subestima las pérdidas cuando hay premios altos.

```python
import math, random
pagos = {0: 0.8074, 2: 0.15, 10: 0.04, 100: 0.0026}
media = sum(k * p for k, p in pagos.items())
sd = math.sqrt(sum(p * (k - media) ** 2 for k, p in pagos.items()))
print(media, sd, sd * math.sqrt(100_000))
```

### Ejemplo 3: el pasivo de un jackpot

Un jackpot progresivo ficticio recibe el 1 % de cada apuesta. En un mes hay 20.000.000 de apuestas y, por tanto, 200.000 de contribuciones. El saldo inicial es 400.000 y se paga un premio de 150.000. El saldo final es 400.000 más 200.000 menos 150.000, o sea 450.000.

Segundo caso: otro premio ficticio de 1.000.000 se paga en veinte cuotas iguales. Cada cuota es 50.000. En el mes del premio, la caja ve salir 50.000. El devengo, en cambio, reconoce 1.000.000 de obligación. Si se mira solo la caja, la deuda inicial parece veinte veces más pequeña.

Observa que ninguna de las dos cuentas necesita probabilidades: son aritmética pura. Lo difícil no es calcular, sino recordar que son deudas y no ganancias.

### Ejemplo 4: concentración y correlación

Cinco juegos aportan 40, 25, 15, 10 y 10 % de los ingresos brutos. El HHI es 40² más 25² más 15² más 10² más 10², es decir, 1.600 más 625 más 225 más 100 más 100, que da 2.650. Con cinco juegos iguales de 20 % sería 5 por 400, o sea 2.000. Dividir 10.000 entre 2.650 da 3,77: es como tener casi cuatro juegos iguales, no cinco.

Ahora la correlación. Dos juegos con desviación 1.000 cada uno, independientes, dan una suma con desviación raíz de 2.000.000, que es 1.414,2. Con correlación 0,5 se tiene raíz de 3.000.000, es decir, 1.732,1. Con correlación 1 se tiene 2.000. El ahorro de riesgo desaparece a medida que la correlación sube.

```python
import math
for r in (0, 0.5, 1):
    print(r, math.sqrt(1000**2 + 1000**2 + 2 * r * 1000 * 1000))
```

### Ejemplo 5: volatilidad y estrés

Seis meses ficticios de ingresos brutos, en millones, son 2,10; 2,35; 1,90; 2,60; 2,20 y 2,45. La media es 2,267. La desviación muestral es 0,252, y el coeficiente de variación es 0,252 entre 2,267, que da 0,111, es decir, 11,1 %. Con solo seis datos, esa cifra es orientativa.

Para el estrés, en el juego del ejemplo 2 se esperan 260 premios de 100 en 100.000 apuestas, es decir, 26.000 pagados por ese concepto. La desviación del número de premios es 16,1. Con tres desviaciones más, hay unos 308 premios y 30.800 pagados. Son unos 4.800 más de lo previsto, una cifra mayor que los ingresos brutos esperados de todo el mes (4.000).

Un escenario de dos desviaciones por debajo de la media de ingresos brutos deja 4.000 menos 2 por 1.722,7, es decir, unos 554,5. Sigue siendo positivo. El de tres desviaciones en premios altos lo lleva a pérdidas. Moraleja: la ventaja teórica no es un seguro.

```python
import math
n = 100_000
mu = n * 0.0026
sd = math.sqrt(n * 0.0026 * 0.9974)
print(mu * 100, sd, (mu + 3 * sd) * 100)
```

## Errores frecuentes y malentendidos

El primer error es llamar «beneficio» a los ingresos brutos. Los ingresos brutos son un resultado antes de impuestos y costos. El beneficio es lo que queda después. Para no confundirlos, pregúntate siempre «¿antes o después de qué?».

El segundo error es comparar márgenes con bases distintas. Un 4,5 % sobre apuestas no es comparable con un 25 % sobre ingresos brutos. Antes de comparar, escribe la base de cada uno.

El tercero es creer que el hold de un mes debe igualar la ventaja teórica. No tiene por qué. Es una variable aleatoria. Una diferencia pequeña respecto a su desviación típica es normal. La respuesta correcta es medir la diferencia en desviaciones.

El cuarto es creer que el «largo plazo» llega rápido. La ley de los grandes números dice que el promedio converge, no que lo haga en un mes. Con premios altos, muchos meses pueden alejarse del promedio y algunos terminar en pérdida.

El quinto es tratar el pozo de un jackpot como ganancia. Es un pasivo. Gastarlo es gastar dinero prometido.

El sexto es confundir caja y devengo. Un premio pagado en cuotas es una deuda completa desde el primer día. Mirar solo la caja da una imagen demasiado optimista.

El séptimo es creer que tener más juegos es diversificar. Si los juegos comparten un premio, un proveedor o un tipo de cliente, se mueven juntos. La diversificación real exige poca correlación y no solo muchos nombres.

El octavo es suponer tasas universales. Ninguna tasa tributaria ni definición contable vale para todos los lugares ni fechas. Hay que verificar la fuente primaria vigente.

El noveno es usar la campana para todo. Para sumas de muchísimas apuestas pequeñas funciona bien. Para juegos con premios muy altos y poco frecuentes, subestima las pérdidas. Se comprueba con simulación.

El décimo es olvidar a las personas. Un modelo de ingresos que ignora los costos que el juego provoca a terceros es incompleto, y una conclusión que dependa solo de él es frágil.

El undécimo es leer una prueba de estrés como un pronóstico. Un escenario es una pregunta, no una probabilidad. Que un escenario «no pase» no prueba que fuera inútil.

El duodécimo es tomar un resultado de simulación como un hecho del mundo. La simulación depende de supuestos. Si los supuestos están mal, la simulación es una ficción ordenada.

## Glosario bilingüe

- Margen (margin): razón entre una ganancia y una base declarada.
- Hold (hold): fracción de lo apostado que la casa retiene en un periodo observado.
- Ventaja de la casa (house edge): fracción esperada que la casa retiene a largo plazo; complemento del RTP.
- Retorno al jugador (return to player, RTP): fracción de lo apostado que se devuelve en premios en promedio.
- Apuestas totales (handle, turnover, coin-in): suma de todo lo apostado en un periodo.
- Ingresos brutos de juego (gross gaming revenue, GGR): apuestas menos premios, antes de impuestos y costos, según la definición aplicable.
- Resultado neto (net result, net income): lo que queda tras restar impuestos, costos y otras partidas.
- Costo fijo (fixed cost) y costo variable (variable cost): el primero no depende del volumen; el segundo sí.
- Punto de equilibrio (break-even point): volumen con el que los ingresos cubren exactamente los costos.
- Devengo (accrual): reconocimiento de una obligación o ingreso cuando nace, no cuando se mueve el dinero.
- Flujo de caja (cash flow): entradas y salidas reales de efectivo.
- Pasivo (liability): obligación de pagar en el futuro.
- Jackpot progresivo (progressive jackpot): premio que crece con una porción de cada apuesta.
- Liquidez (liquidity): capacidad de disponer de efectivo cuando se necesita.
- Reserva (reserve): recursos apartados para absorber pérdidas o pagar obligaciones.
- Volatilidad (volatility): dispersión de los resultados, medida por ejemplo con la desviación típica.
- Coeficiente de variación (coefficient of variation): desviación típica dividida entre la media.
- Concentración (concentration): grado en que el total depende de pocas piezas.
- Índice de Herfindahl-Hirschman (Herfindahl-Hirschman index, HHI): suma de los cuadrados de las cuotas en porcentaje.
- Correlación (correlation): medida de cuánto se mueven juntas dos cantidades.
- Riesgo de contraparte (counterparty risk): posibilidad de que la otra parte de un acuerdo incumpla.
- Prueba de estrés (stress test): ejercicio que fuerza condiciones adversas para ver si el negocio resiste.
- Externalidad (externality): efecto sobre terceros no reflejado en el precio.
- Auditoría (audit): contraste de registros con evidencia.
- Riesgo de modelo (model risk): riesgo de decidir mal por supuestos o errores del modelo.
- Punto porcentual (percentage point): diferencia aritmética entre dos porcentajes.

## Al terminar podrás

Al terminar el bloque deberías poder hacer cosas concretas, no solo recitar ideas.

Podrás pasar de las apuestas al resultado neto de un caso ficticio, nombrando la base de cada porcentaje y sin confundir ingresos brutos con beneficio. Podrás explicar con tus palabras la diferencia entre margen, hold y ventaja teórica, y decir cuál de ellos es un parámetro fijo y cuál una variable aleatoria.

Podrás calcular el valor esperado y la desviación de un juego sencillo y la de un mes de muchas apuestas independientes. Podrás medir cuántas desviaciones separan un hold observado del esperado, y juzgar si merece atención.

Podrás distinguir un premio devengado de uno pagado, y registrar el saldo de un jackpot como pasivo con una cuenta simple. Podrás armar un calendario sencillo de flujos para ver si hay liquidez, y explicar por qué un negocio rentable puede quedarse sin caja.

Podrás calcular un índice de concentración, interpretar el número efectivo de piezas y mostrar con cifras cómo la correlación reduce el ahorro de riesgo. Podrás diseñar un escenario de estrés con supuestos explícitos y compararlo con una reserva, aclarando que no es un pronóstico.

Podrás leer una norma tributaria con método: identificar base, tasa, exenciones y fecha, y rechazar comparaciones que no lleven las bases a un mismo terreno. Y podrás hablar de protección del consumidor y de costos sociales con datos y sin eslóganes, reconociendo qué se mide bien y qué no.

Por último, podrás decir qué no sabe tu modelo. Esa es la señal más clara de haber entendido el tema.

## El hilo entre las clases

El bloque cuenta una historia en cuatro actos. El primero es el vocabulario: margen, hold, ingresos brutos, costos e impuestos. Es la parte que evita confundir cifras parecidas. El segundo es la incertidumbre: riesgo agregado, reservas, concentración y pruebas de estrés. Es la parte que recuerda que un mes no es un promedio.

El tercer acto baja al detalle contable y financiero. Las definiciones contables, los premios devengados y pagados, los pasivos por jackpots y los flujos de caja convierten las ideas anteriores en cuentas concretas. Aquí se aprende que la contabilidad no es un trámite: define lo que cuenta como ganancia.

El cuarto acto es el de los límites. La volatilidad y los escenarios de estrés miden lo incierto. El riesgo de contraparte recuerda que hay otras partes involucradas. Las externalidades y la protección del consumidor recuerdan que hay personas. La auditoría recuerda que todo número debe poder justificarse.

Un ejemplo del hilo: el hold de la clase C03 se convierte en el ingreso bruto de C05, que alimenta la volatilidad de C29, que se estresa en C30 y se audita en C32. Es la misma cifra vista en cinco momentos distintos.

## Debates abiertos y límites

El primer debate es la definición del ingreso. No hay una definición universal de ingresos brutos de juego, y cada norma decide cómo tratar bonos, jackpots y comisiones. Dos cifras distintas pueden ser ambas correctas bajo reglas distintas. Este debate no se resuelve con matemáticas, sino leyendo las normas.

El segundo es el equilibrio entre rentabilidad y protección. Una parte considerable de los ingresos puede provenir de un grupo pequeño de clientes, y no todos juegan de forma saludable. Hasta qué punto debe un negocio depender de ellos es una pregunta ética y regulatoria, y los estudios sobre el tema discrepan entre sí. Aquí solo se enseña a plantearla con datos.

El tercero es la medición de los costos sociales. Los costos de salud, familiares o laborales son difíciles de atribuir y los métodos varían. Cualquier cifra concreta debe verificarse con fuente primaria, y conviene desconfiar de las muy redondas.

El cuarto es el valor de los modelos. Un modelo es útil porque simplifica, y es peligroso por la misma razón. La aproximación normal es cómoda y puede subestimar el riesgo. La simulación es flexible y depende de supuestos. No hay un modelo «correcto», hay modelos adecuados para una pregunta.

Los límites del bloque son claros. No enseña a operar un casino, no ofrece recomendaciones de apuesta, no da asesoría tributaria o jurídica, y no usa datos reales de personas ni de operadores. Tampoco predice sorteos genuinamente aleatorios: ni la inteligencia artificial ni la computación cuántica pueden hacerlo. Y no se afirman tasas, leyes ni cifras de premios reales: lo que dependa de una jurisdicción debe verificarse con la fuente primaria y su vigencia.

## Cómo estudiar el bloque

Empieza por el vocabulario. Haz una ficha para cada término, con su definición, su base y un ejemplo numérico propio. Si no puedes decir sobre qué base se calcula un porcentaje, aún no lo has entendido.

Reproduce los ejemplos con tus manos. Escribe tú los programas cortos, cambia las cifras y mira qué cambia. Prueba a modificar el RTP, el número de apuestas o la correlación, y escribe antes tu predicción. La diferencia entre predicción y resultado es donde más se aprende.

Alterna ciclos de lectura y de práctica. Una buena rutina es leer una clase, resolver dos ejercicios ficticios y explicar el tema en voz alta como si se lo contaras a alguien que no sabe nada. Si te atascas, vuelve a la imagen: la cascada del primer SVG y la campana del segundo son buenos anclajes.

Lleva un cuaderno de dudas con una columna de «dato», otra de «supuesto» y otra de «interpretación». Cuando leas una cifra en cualquier parte, clasifícala. Con el tiempo notarás cuántas afirmaciones mezclan las tres.

Haz la autoevaluación solo después de estudiar, a mano y sin mirar las respuestas. Anota qué preguntas fallaste y vuelve a la clase correspondiente. Repite pasados unos días: el olvido es parte del aprendizaje, y repasar justo cuando empieza a olvidarse fija mejor.

Por último, cuida el ánimo. Es un tema donde es fácil sentirse tentado a pensar en «cómo se gana». Recuerda el propósito: entender, medir y dudar. Si algún ejemplo te lleva a querer apostar, vuelve a la sección de límites. Y si el juego deja de ser un tema de estudio en tu vida, busca ayuda profesional en tu entorno.

## Para dar el bloque por cerrado

Considera el bloque cerrado cuando puedas cumplir, sin mirar las notas, la siguiente lista. Primero, partiendo de un caso ficticio de apuestas, premios, gravámenes y costos, calcular ingresos brutos, resultado neto y los tres porcentajes con sus bases. Segundo, calcular valor esperado y desviación de un juego sencillo y juzgar un hold observado en desviaciones.

Tercero, registrar un jackpot y un premio en cuotas distinguiendo devengo y caja. Cuarto, calcular un HHI y el efecto de una correlación sobre una suma de riesgos. Quinto, plantear un escenario de estrés con sus supuestos y compararlo con una reserva.

Sexto, explicar con tus palabras al menos tres errores frecuentes del tema y cómo evitarlos. Séptimo, leer un fragmento normativo ficticio identificando base y tasa. Octavo, resolver la autoevaluación del bloque con al menos ocho aciertos y explicar los fallos.

Recuerda el estado real del trabajo: las clases del bloque son fichas por desarrollar y este documento no equivale a ellas. Cerrar el bloque, en este momento, significa dominar su contenido, no haber aprobado una revisión humana independiente.

## Referencias

Obras de referencia general para los fundamentos de probabilidad y de finanzas. Todas figuran como consulta en línea no verificada: confirma edición, año y disponibilidad antes de citarlas.

- William Feller, *An Introduction to Probability Theory and Its Applications*, volumen 1: tratado clásico de probabilidad discreta, útil para valor esperado, varianza y ley de los grandes números. Consulta en línea no verificada.
- Sheldon Ross, *A First Course in Probability*: texto introductorio con variables aleatorias, esperanza y varianza. Consulta en línea no verificada.
- Philippe Jorion, *Value at Risk*: libro sobre medición de riesgo financiero y pruebas de estrés. Consulta en línea no verificada.
- Normas contables, tributarias y reglamentos de juego vigentes de la jurisdicción que se estudie: son la fuente primaria para cualquier definición de ingresos brutos, tasa, base o plazo, y deben citarse con su fecha. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B49 Casinos digitales](../B49/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B51 Hípica: estructura →](../B51/README.md)**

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
