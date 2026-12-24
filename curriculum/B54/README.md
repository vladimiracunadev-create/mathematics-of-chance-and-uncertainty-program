<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 54 — Mercados hípicos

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

**[← B53 Modelos hípicos](../B53/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B55 Auditoría hípica →](../B55/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 54 — Mercados hípicos](../../assets/diagramas/bloques/B54.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia un tipo de mercado muy particular: aquel en el que muchas personas ponen dinero en un fondo común y, al terminar la carrera, ese fondo se reparte entre quienes acertaron. Es el modelo que se conoce como parimutuel, una palabra de origen francés que podría traducirse como «apuesta mutua». Nadie apuesta contra una casa. Cada persona apuesta, en la práctica, contra todas las demás.

La idea parece sencilla, pero encierra muchas preguntas interesantes. ¿Cómo se calcula lo que paga un boleto si el pago depende de lo que apuesten otros? ¿Qué cambia entre ver una cifra a las tres de la tarde y verla al cierre? ¿Por qué un fondo pequeño se comporta distinto de uno grande? ¿Qué papel tienen las deducciones, es decir, la parte que se retira antes de repartir? ¿Qué ocurre si un caballo se retira o si una apuesta se anula? ¿Y qué significa que un mercado sea «eficiente»?

Conviene decir desde el principio lo que este bloque es y lo que no es. Es un estudio de estructuras, cálculos y métodos de análisis. Es un ejercicio para entender cómo se forman los números que se publican, cómo se leen y qué límites tienen. No es una guía para apostar, no recomienda jugar, no ofrece sistemas ni pronósticos y no pretende que alguien pueda ganar al mercado. De hecho, buena parte del bloque explica por qué cualquier promesa de ese tipo debe mirarse con mucha desconfianza.

Tampoco es un manual jurídico. Las reglas de los fondos comunes cambian de un país a otro, de una época a otra y hasta de un operador a otro. Cuando en estas páginas aparezca un porcentaje de deducción, una regla de empate o una norma, será un ejemplo ficticio, inventado para poder calcular. Los datos reales de cualquier jurisdicción deben verificarse en la fuente primaria y en su versión vigente. Aprender a hacer esa verificación forma parte de lo que se estudia.

El bloque tiene veintidós clases. Las primeras diez construyen las ideas centrales: el modelo parimutuel, los fondos, la liquidez, la concentración, la información pública, la eficiencia, las comisiones, los riesgos, las reglas comparadas y la integridad deportiva. Las otras doce profundizan y conectan: cómo se liquida un fondo, cómo se leen las deducciones y la normativa, qué pasa con los premios compartidos, cómo se interpreta la información agregada en el tiempo, en qué se distingue de las cuotas fijas, qué efecto tienen los retiros, cómo se mide la concentración, cuándo tiene sentido hablar de eficiencia, cómo se auditan la transparencia y el bienestar, y cómo se comparan mercados históricos.

Una advertencia honesta sobre el estado del trabajo. El temario de las veintidós clases está revisado, pero ninguna clase de este bloque está desarrollada todavía. En todo el programa, solo cinco clases del bloque B01 (C01, C03, C05, C07 y C09) lo están. Lo que lees aquí es una guía de estudio: explica qué se aprenderá, en qué orden y por qué, con ejemplos calculados para que las ideas queden claras. Las clases de B54 son fichas por desarrollar, y nada de este documento debe entenderse como una clase terminada o revisada por una persona independiente.

## Por qué está en ese lugar de la ruta

La ficha del bloque lo resume en una frase: los mercados hípicos de fondos comunes son distintos de los de cuotas fijas. Esa diferencia es la razón de ser de B54. Antes de estudiarla hay que saber qué es una cuota fija, cómo se construye un número que representa una probabilidad y qué papel tiene el margen de quien organiza. De eso se ocupan los dos bloques previos.

El primer prerrequisito es [B51](../B51/README.md), titulado «Hípica: estructura». Allí se estudia cómo se organiza una carrera, qué tipos de prueba existen y qué elementos intervienen, de modo que aquí puedas hablar de caballos, pruebas y resultados sin tener que detenerte a explicar el vocabulario del deporte. B54 toma ese terreno como conocido y se concentra en el dinero que se mueve alrededor.

El segundo prerrequisito es [B61](../B61/README.md), titulado «Matemática de operadores». Allí se aprende cómo una organización que ofrece juegos obtiene su margen, qué significa que una oferta tenga una ventaja integrada y cómo se calculan los retornos esperados. B54 usa esa maquinaria para compararla con un sistema donde el organizador, en principio, no asume el riesgo del resultado, sino que cobra su parte antes de repartir. Ver ambos mundos uno junto a otro aclara los dos.

Hay una razón de método para que este bloque llegue después. El modelo parimutuel enseña algo que en otros bloques queda oculto: un precio puede ser una consecuencia de lo que hace la gente, no una opinión de alguien. Eso lleva a preguntas que solo se pueden plantear con cierta madurez. ¿Contiene el precio información? ¿Puede una persona, al actuar, cambiar el precio que va a recibir? ¿Cómo se distingue una regularidad real de una coincidencia vista en una muestra pequeña?

También es un bloque con una carga ética que conviene tratar con calma. Un mercado de este tipo mueve dinero real de personas reales. Estudiarlo con rigor significa mirar sus números, pero también sus riesgos, sus transparencias y sus efectos sobre el bienestar de quienes participan. Por eso la ruta lo coloca cuando ya has practicado a desconfiar de las cifras y a separar lo que se sabe de lo que se supone.

Por último, el bloque sirve de puente. Las ideas de fondo común, de precio que emerge de la oferta y la demanda, de liquidez y de eficiencia informacional aparecen más adelante en otros mercados y en otros modelos. Entenderlas aquí, en un sistema pequeño y bien delimitado, es una buena manera de tenerlas listas después.

## Antes de empezar

Necesitas manejar bien las fracciones, los porcentajes y las proporciones del bloque B01. Casi todo lo que sigue se reduce a dividir una cantidad entre otra y a interpretar el resultado. Si recuerdas que un porcentaje es una fracción con denominador cien y que multiplicar por 0,85 equivale a quitar un quince por ciento, tienes lo esencial.

Del bloque B51 necesitas saber, a grandes rasgos, qué es una carrera con varios participantes y que existen distintas formas de apostar sobre su resultado. Del bloque B61 necesitas la idea de margen y de retorno esperado. Si alguna de estas ideas está difusa, conviene repasar el bloque correspondiente antes de seguir, porque aquí se dan por conocidas.

Tres hábitos te servirán desde el principio. El primero es hacer una estimación antes de calcular: si el fondo total es de cien y se retira una parte pequeña, el fondo neto debe ser algo menor que cien. El segundo es preguntar siempre «¿con qué información se calculó esto y en qué momento?», porque en un sistema parimutuel casi todo cambia con el tiempo. El tercero es separar tres planos que a menudo se mezclan: lo que dice una regla, lo que dice un dato y lo que dice una interpretación.

Una nota sobre el código. En los ejemplos se usa Python como cuaderno de comprobación. Basta con saber leer una división y una suma. Los cálculos se ejecutaron antes de escribirlos aquí, de modo que las cifras que verás coinciden con lo que da el programa. Los datos son siempre inventados, con nombres de caballos reducidos a letras, para que ninguna cifra pueda confundirse con un hecho del mundo real.

Una nota sobre la notación. En el texto se escribe la coma decimal, como se hace en español, y el punto como separador de miles. Dentro del código se usa el punto decimal, porque es lo que entiende el lenguaje. Cada símbolo se explica la primera vez que aparece y encontrarás los términos con su equivalente en inglés en el glosario, útil para leer fuentes en ese idioma.

Una última nota de actitud. Este es un tema donde circulan muchos mitos, promesas y fórmulas mágicas. Lo sano es leer con la mente abierta pero con el escepticismo encendido. Cuando algo parezca demasiado bueno, pregúntate qué parte del cálculo se está omitiendo, casi siempre la deducción, el tamaño del fondo o el momento en que se mira.

## Mapa del bloque

El bloque se organiza en dos fases. La primera, el núcleo conceptual, construye el vocabulario y las ideas básicas del sistema de fondos comunes. La segunda, profundización y transferencia, entra en detalles de liquidación, normativa, tiempo, comparación con otros sistemas y evaluación ética. El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas se leen como «ayuda a entender a».

```mermaid
flowchart TD
  PM[Parimutuel] --> PO[Pools]
  PO --> LI[Liquidez]
  PO --> CO[Comisiones]
  LI --> CN[Concentración]
  PO --> IP[Información pública]
  IP --> EF[Eficiencia]
  CO --> EF
  LI --> RM[Riesgos de mercado]
  CN --> RM
  EF --> RC[Reglas comparadas]
  RM --> RC
  RC --> IS[Integridad deportiva]
  PO --> LQ[Estructura y liquidación]
  CO --> DN[Deducciones y normativa]
  LQ --> PC[Premios compartidos]
  IP --> TI[Información y temporalidad]
  PM --> CF[Parimutuel y cuotas fijas]
  LQ --> RA[Retiros y anulaciones]
  CN --> RK[Riesgo de concentración]
  EF --> EH[Eficiencia como hipótesis]
  LI --> LE[Liquidez y estimaciones]
  IS --> AT[Auditoría de transparencia]
  AT --> BE[Bienestar y ética]
  RC --> HI[Mercados históricos]
```

La primera figura es el esquema central del bloque. Muestra el recorrido del dinero desde que se hacen las apuestas hasta que se paga a quien acierta. A la izquierda aparecen cinco apuestas inventadas, una por caballo, que suman un fondo de cien mil unidades. En el centro se ve cómo se descuenta la deducción, que en el ejemplo es del quince por ciento, y qué queda como fondo neto. A la derecha se muestra el reparto: si gana el caballo C, el fondo neto se divide entre el dinero que había en C y sale el pago por unidad. Esta figura es el mapa mental al que volverás una y otra vez.

![Esquema del fondo común: apuestas, deducción, fondo neto y reparto entre los ganadores](../../assets/diagrams/B54/01-anatomia-de-un-fondo.svg)

La segunda figura muestra un fenómeno que sorprende a casi todo el mundo la primera vez. Compara el pago por unidad de cada caballo antes y después de que entre dinero tardío a uno de ellos. Al subir el dinero en el caballo E, su pago baja de forma notable, y los demás pagos suben un poco, porque el fondo total creció. La figura invita a pensar que lo que se ve a media tarde no es un hecho sino una fotografía de un proceso que aún no ha terminado.

![Pagos por unidad de cinco caballos ficticios antes y después de dinero tardío en uno de ellos](../../assets/diagrams/B54/02-pagos-antes-y-despues.svg)

Un detalle sobre la numeración. Las clases de la primera fase avanzan de dos en dos, desde C01 hasta C19, y las de la segunda fase avanzan de uno en uno, desde C21 hasta C32. Es una herencia del programa y no indica dificultad. Lo que manda es la secuencia de estudio que sigue el mapa, que va de las ideas centrales a las aplicaciones.

Si quisieras reducir el bloque a una sola línea, sería esta: un fondo común convierte las decisiones de muchas personas en un precio, y estudiarlo es aprender a leer ese precio con sus límites. Todo lo demás son variaciones y refinamientos de esa frase.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B54-C01 — Parimutuel](B54-C01.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C03 — Pools](B54-C03.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C05 — Liquidez](B54-C05.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C07 — Concentración](B54-C07.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C09 — Información pública](B54-C09.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C11 — Eficiencia](B54-C11.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C13 — Comisiones](B54-C13.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C15 — Riesgos de mercado](B54-C15.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C17 — Reglas comparadas](B54-C17.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C19 — Integridad deportiva](B54-C19.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C21 — Estructura de pools y liquidación](B54-C21.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C22 — Deducciones y normativa](B54-C22.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C23 — Premios compartidos en fondos comunes](B54-C23.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C24 — Información agregada y temporalidad](B54-C24.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C25 — Diferencias entre parimutuel y cuotas fijas](B54-C25.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C26 — Impacto de retiros y anulaciones](B54-C26.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C27 — Riesgo de concentración](B54-C27.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C28 — Eficiencia informacional como hipótesis](B54-C28.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C29 — Liquidez y cambios de estimaciones](B54-C29.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C30 — Auditoría de transparencia](B54-C30.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C31 — Bienestar y ética de la industria](B54-C31.md) | 📝 ficha (por desarrollar) | B51, B61 |
| [B54-C32 — Comparación de mercados históricos](B54-C32.md) | 📝 ficha (por desarrollar) | B51, B61 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Las veintidós clases son fichas por desarrollar: el temario está revisado, pero la redacción completa de cada clase está pendiente. Los datos de los ejemplos son siempre ficticios.

### B54-C01 — Parimutuel

La pregunta de esta clase es cómo puede haber un mercado en el que nadie fija el precio de antemano. La idea central es que todo el dinero apostado se junta, se retira una parte acordada y el resto se reparte entre quienes acertaron. El organizador no apuesta contra los participantes: administra el fondo y cobra su deducción.

Un ejemplo breve. Si en un fondo de cien unidades se retiran quince y el caballo ganador concentraba veinte unidades de apuestas, cada unidad apostada a ese caballo recibe ochenta y cinco entre veinte, es decir, cuatro coma veinticinco. Lo que más cuesta es aceptar que el pago no se conoce hasta que el mercado cierra. Conecta con Pools, que describe el fondo con detalle, y con Diferencias entre parimutuel y cuotas fijas, que lo contrasta con otro sistema.

### B54-C03 — Pools

Aquí se responde a qué es exactamente un pool y qué tipos hay. Un pool es un fondo separado: cada tipo de apuesta tiene el suyo, y el dinero de uno no se mezcla con el de otro. La apuesta a ganador, la de colocado o las que exigen acertar varios resultados son fondos distintos, con reglas de reparto propias.

Un ejemplo: si hay cuatro caballos y la apuesta pide acertar los dos primeros en orden, hay doce combinaciones posibles, porque el primero se elige entre cuatro y el segundo entre tres. Cuantas más combinaciones, más se reparte el dinero en trozos pequeños y más difícil es que alguna combinación concentre mucha gente. La clase enseña a distinguir fondos, a leer sus nombres y a no mezclar cifras de fondos distintos. Cuesta tender a pensar que «el fondo» es uno solo. Se conecta con Liquidez y con Estructura de pools y liquidación.

### B54-C05 — Liquidez

La pregunta es cuánto dinero hay en el fondo y por qué eso importa. La liquidez, en este contexto, es la profundidad del fondo: con mucho dinero, una apuesta nueva apenas mueve los pagos; con poco, los mueve mucho. Es una propiedad del mercado, no de un caballo.

Piensa en una piscina. Si echas un cubo de agua en una piscina olímpica, el nivel no cambia; si lo echas en una bañera, se desborda. En un fondo pequeño, una sola apuesta puede transformar el pago que ella misma recibiría. La analogía tiene un límite: el agua no tiene opiniones, y el dinero de un fondo sí refleja decisiones de personas. Cuesta separar liquidez de popularidad. Se conecta con Concentración y con Liquidez y cambios de estimaciones.

### B54-C07 — Concentración

Esta clase pregunta cómo se reparte el dinero entre las opciones y qué consecuencias tiene que se junte en pocas. Concentración significa que unas pocas opciones, o unas pocas personas, acaparan una parte grande del fondo. Se puede medir con índices sencillos, por ejemplo sumando los cuadrados de las proporciones de cada opción.

Con cinco caballos ficticios que reciben el treinta, veinticinco, veinte, quince y diez por ciento del dinero, esa suma de cuadrados vale cero coma doscientos veinticinco. Si todo el dinero estuviera en un solo caballo valdría uno; si estuviera repartido por igual entre cinco valdría cero coma dos. La clase explica qué dice y qué no dice ese número. Cuesta confundir concentración de dinero con probabilidad de ganar. Conecta con Riesgos de mercado y con Riesgo de concentración.

### B54-C09 — Información pública

La pregunta es qué datos se publican durante el mercado y cómo leerlos. En un sistema de fondos comunes suele mostrarse, mientras se apuesta, una estimación del pago. Esa cifra es información pública: cualquiera la ve y puede reaccionar a ella, y al reaccionar la cambia.

La idea central es que esa cifra es una fotografía parcial. Resume lo que se ha apostado hasta ese instante y no lo que se apostará después. Un ejemplo: una estimación que baja de ocho a cuatro puede significar que entró mucho dinero o que el fondo creció en otra parte. La clase enseña a preguntar quién publica, cada cuánto y con qué retraso. Cuesta tratar una estimación como un resultado. Se conecta con Eficiencia y con Información agregada y temporalidad.

### B54-C11 — Eficiencia

Aquí se responde a qué quiere decir que un mercado sea eficiente. La idea intuitiva es que los precios ya incorporan la información disponible, de modo que nadie puede obtener ventaja sistemática solo con esos datos. Es una idea que se propuso para los mercados financieros y que se discute mucho.

Un ejemplo de razonamiento: si el dinero apostado en cada caballo reflejara fielmente su probabilidad real de ganar, cualquier caballo devolvería lo mismo en promedio, y esa devolución sería lo que queda tras la deducción, no más. La clase estudia qué habría que observar para sostener o refutar eso y por qué es tan difícil de comprobar. Cuesta distinguir «eficiente» de «justo» o de «rentable». Conecta con Eficiencia informacional como hipótesis y con Comisiones.

### B54-C13 — Comisiones

La pregunta es cuánto se queda el sistema antes de repartir y cómo afecta eso a los participantes. La comisión, o deducción, es la parte del fondo que se retira. Es la diferencia entre lo que entra y lo que se reparte, y es el motivo por el que, en conjunto, los participantes reciben menos de lo que ponen.

Con una deducción ficticia del quince por ciento, el conjunto de apostantes recupera como máximo el ochenta y cinco por ciento de lo apostado, y eso antes de cualquier otro efecto. Si el dinero se reinvierte dos veces en fondos con esa misma deducción, el factor es cero coma ochenta y cinco al cuadrado, es decir, cerca del setenta y dos por ciento. La clase calcula, compara y evita afirmar tasas reales sin fuente. Cuesta ver cómo se acumula. Conecta con Deducciones y normativa.

### B54-C15 — Riesgos de mercado

Esta clase pregunta qué puede salir mal, y para quién, en un mercado de fondos comunes. Hay riesgos para el participante, como pagos que bajan antes del cierre, fondos tan pequeños que se mueven con cualquier apuesta o errores de interpretación. Hay riesgos para el sistema, como la falta de transparencia o los conflictos de interés.

La idea central es clasificar los riesgos antes de medirlos: de información, de liquidez, de operación, de integridad y de conducta. Un ejemplo: un participante que decide mirando una estimación temprana asume un riesgo de información, porque esa cifra cambiará. Cuesta mezclar riesgo con incertidumbre en el sentido vulgar. Conecta con Liquidez, con Concentración y con Integridad deportiva.

### B54-C17 — Reglas comparadas

La pregunta es en qué se parecen y en qué se diferencian las reglas de distintos mercados. Las reglas definen cuánto se deduce, cómo se redondean los pagos, qué ocurre en un empate, qué se hace con un caballo retirado y cuándo cierra el mercado. Dos fondos que parecen iguales pueden dar pagos distintos por reglas distintas.

La clase enseña un método: construir una tabla de reglas con una fila por regla y una columna por mercado, y rellenarla solo con lo que consta en la fuente primaria. Las celdas que no se pudieron verificar se rotulan como tales. Cuesta resistir la tentación de rellenar con lo que «seguro es así». Conecta con Deducciones y normativa y con Comparación de mercados históricos.

### B54-C19 — Integridad deportiva

Aquí se pregunta qué ocurre cuando el resultado de una carrera no es limpio y cómo se protege un mercado de eso. La integridad deportiva abarca la honestidad de las competiciones y de los datos que las rodean. Un mercado que paga según el resultado depende por completo de que el resultado sea legítimo.

La clase estudia conceptos, no casos: qué indicios podrían sugerir irregularidades, qué mecanismos de control existen en general y por qué un movimiento extraño de dinero no prueba nada por sí solo. Un ejemplo de método: separar el hecho observado, la hipótesis que lo explicaría y las explicaciones alternativas inocentes. Cuesta acusar sin pruebas. Conecta con Riesgos de mercado y con Auditoría de transparencia.

### B54-C21 — Estructura de pools y liquidación

La pregunta es cómo se pasa de las apuestas al pago concreto, paso a paso. La liquidación es el cálculo final: se cierra el fondo, se resta la deducción, se identifican los boletos ganadores, se divide y se redondea según la regla del mercado. Cada paso puede producir diferencias pequeñas.

Un ejemplo: si el cálculo da cuatro coma veinticinco por unidad y la regla paga siempre en múltiplos de cero coma diez hacia abajo, se paga cuatro coma dos, y la diferencia se queda en el sistema o se acumula según lo que diga la norma. La clase enseña a seguir el flujo completo y a detectar dónde se pierden centavos. Cuesta ignorar el redondeo. Conecta con Pools y con Impacto de retiros y anulaciones.

### B54-C22 — Deducciones y normativa

Esta clase pregunta cómo se lee una norma que fija deducciones y qué destino tiene el dinero deducido. La deducción puede estar compuesta de varias partes, y cada una tiene un destino distinto, según el texto vigente. Leer bien una norma es una habilidad en sí misma.

La idea central es un método: identificar el texto, su fecha, su ámbito, lo que dice literalmente y lo que se interpreta. Un ejemplo: dos reglas que hablan de «deducción» pueden referirse una al fondo total y otra solo a la parte ganadora, lo que cambia el cálculo. Las cifras reales no se afirman aquí; deben consultarse en fuente primaria y vigente. Cuesta trabajar con lenguaje legal. Conecta con Comisiones.

### B54-C23 — Premios compartidos en fondos comunes

La pregunta es qué pasa cuando hay más de un ganador o cuando nadie acierta. Un premio compartido aparece cuando varios boletos tienen derecho al mismo reparto: se divide el fondo entre todos. Si nadie acierta, la regla puede devolver el fondo, acumularlo o repartirlo de otra forma.

Con un empate en la primera posición entre dos caballos ficticios, la regla puede repartir el fondo neto en dos mitades, una por caballo. Con el fondo de ochenta y cinco mil, cada mitad es cuarenta y dos mil quinientos, y el pago por unidad depende del dinero que había en cada uno: uno coma cuarenta y dos para uno y uno coma setenta para el otro, en el ejemplo. La clase enseña a preguntar siempre qué dice la regla. Cuesta suponer una regla universal. Conecta con Estructura de pools y liquidación.

### B54-C24 — Información agregada y temporalidad

Esta clase pregunta cómo cambia lo que se ve a lo largo del tiempo y qué se puede concluir de una serie de fotografías. La información agregada es la suma de lo que hacen todos, no lo que sabe cada uno. La temporalidad recuerda que lo agregado cambia hasta el cierre.

Un ejemplo: tres fotografías de la estimación de un mismo caballo, a una hora, media hora y al cierre, pueden mostrar una caída que se detiene, un salto brusco o una trayectoria suave. Interpretarlas exige saber cuándo se publicaron y qué incluían. La clase propone registrar siempre hora y fondo asociado. Cuesta atribuir intención a un cambio. Conecta con Información pública y con Liquidez y cambios de estimaciones.

### B54-C25 — Diferencias entre parimutuel y cuotas fijas

La pregunta es qué distingue, en lo esencial, un fondo común de una oferta de cuotas fijas. En el primero, el pago final depende de lo que apueste el conjunto y el organizador cobra una deducción. En el segundo, el pago se acuerda al apostar y el organizador asume el riesgo del resultado, con un margen incorporado en las cuotas.

Un ejemplo numérico: si las cuotas decimales de cinco caballos fueran 2,5, 3,2, 4,0, 5,5 y 8,0, la suma de sus inversos, es decir, de las probabilidades implícitas, sería cerca de 1,27. El exceso sobre uno es el margen. En el fondo común, la deducción hace un papel análogo, pero el pago no está garantizado. Cuesta no confundir ambos. Conecta con Parimutuel y con Reglas comparadas.

### B54-C26 — Impacto de retiros y anulaciones

Aquí se pregunta qué pasa con el fondo cuando un caballo se retira o una apuesta se anula. Un retiro puede provocar la devolución del dinero apostado a ese caballo y el recálculo del fondo restante. Una anulación elimina boletos y cambia los totales.

Con el ejemplo de cinco caballos, si se retira el caballo D y se devuelven sus quince mil, el fondo baja a ochenta y cinco mil, el neto a setenta y dos mil doscientos cincuenta y el pago del caballo E pasa de ocho coma cinco a siete coma veinticinco. La clase estudia cómo se recalculan los pagos y por qué el orden de los hechos importa. Cuesta aceptar que un hecho previo a la carrera cambie los números. Conecta con Estructura de pools y liquidación y con Reglas comparadas.

### B54-C27 — Riesgo de concentración

La pregunta es cuándo la concentración se convierte en un problema. Un fondo con mucho dinero en una sola opción es más sensible a que ese resultado ocurra o no, y un fondo donde una persona aporta una parte muy grande depende de esa persona. La clase distingue concentración por opción, por participante y por canal.

Un ejemplo: si en un fondo de mil unidades un solo participante pone cuatrocientas en un caballo, su apuesta mueve el pago que él mismo recibirá. La clase propone indicadores simples, como la parte del mayor aportante, y explica sus límites. Cuesta pasar de describir a juzgar. Conecta con Concentración, con Liquidez y con Riesgos de mercado.

### B54-C28 — Eficiencia informacional como hipótesis

Esta clase pregunta si se puede probar que un mercado es eficiente y qué pruebas serían convincentes. La eficiencia informacional es una hipótesis: una afirmación que se puede contrastar con datos, no un hecho garantizado. Contrastarla exige muchas carreras, buena calidad de datos y cuidado con los sesgos.

La idea central es que una regularidad vista en pocos datos puede ser azar. Un ejemplo: si en veinte carreras un tipo de caballo pagó más de lo esperado, eso es compatible con la casualidad, y la clase muestra cómo cuantificar esa compatibilidad. Cuesta aceptar que no haber encontrado ventaja no demuestra eficiencia. Conecta con Eficiencia y con Información agregada y temporalidad.

### B54-C29 — Liquidez y cambios de estimaciones

La pregunta es cuánto se mueven las estimaciones de pago según la profundidad del fondo. Con un fondo grande, una apuesta mediana cambia poco el pago; con un fondo pequeño, lo cambia mucho. Eso se puede cuantificar con un cálculo directo del pago antes y después.

Con un fondo de mil unidades, quince por ciento de deducción y trescientas unidades en un caballo, el pago es dos coma ochenta y tres. Si se añaden doscientas a ese mismo caballo, el fondo pasa a mil doscientas, el caballo a quinientas y el pago cae a dos coma cero cuatro. La clase relaciona tamaño de apuesta, tamaño de fondo y variación del pago. Cuesta ver el efecto propio. Conecta con Liquidez y con Información pública.

### B54-C30 — Auditoría de transparencia

La pregunta es cómo comprobar que un mercado informa lo que dice informar. Auditar la transparencia es revisar qué datos se publican, con qué frecuencia, con qué detalle y si permiten reconstruir el cálculo del pago. Un mercado es más transparente cuanto más se puede verificar desde fuera.

La clase propone una lista de comprobación: ¿se publican los totales por fondo?, ¿se explica la deducción?, ¿se documentan los cambios de regla?, ¿se pueden reproducir los pagos? Un ejemplo: con los totales y la deducción publicados, cualquiera puede recalcular un pago y comprobarlo. Cuesta separar «publica mucho» de «publica lo relevante». Conecta con Integridad deportiva y con Bienestar y ética.

### B54-C31 — Bienestar y ética de la industria

Aquí se pregunta qué responsabilidades tiene la industria y cómo se mide el efecto sobre las personas. Bienestar significa mirar el daño posible: pérdidas que superan lo razonable, conductas de juego problemático y publicidad que exagera. La ética obliga a hablar de ello con franqueza.

La clase no ofrece consejos personalizados ni de apuesta. Estudia conceptos como juego responsable, límites, información clara y protección de personas vulnerables, y enseña a distinguir lo que una norma exige de lo que una empresa decide hacer por voluntad propia. Cuesta evitar el tono moralista y también el tono complaciente. Conecta con Auditoría de transparencia y con Riesgos de mercado.

### B54-C32 — Comparación de mercados históricos

La última clase pregunta cómo comparar mercados de épocas o lugares distintos sin caer en anacronismos. Comparar exige definir qué se compara, con qué datos y bajo qué reglas. Un mercado de hace décadas operaba con otra tecnología, otras reglas y otra información disponible.

El método es el mismo que en Reglas comparadas, pero con una cautela añadida: las fuentes históricas pueden ser incompletas o interpretadas. Un ejemplo de buen proceder es anotar, para cada dato, de qué documento sale y qué certeza tiene. Nada se afirma aquí sobre fechas o cifras concretas; deben verificarse en fuente primaria. Cuesta comparar cosas que no son comparables. Conecta con Reglas comparadas y con Eficiencia informacional como hipótesis.

## Conceptos clave paso a paso

### Un fondo común, de la intuición a la fórmula

Imagina que cien personas ponen cada una una moneda en una caja antes de una carrera de cinco caballos. Cada persona dice a qué caballo le pone su moneda. Al terminar la carrera, la caja se abre y las monedas se reparten entre quienes eligieron al caballo ganador. Nadie ha fijado de antemano cuánto recibirá cada ganador. Depende de cuántas monedas había en la caja y de cuántas personas acertaron.

Eso es un fondo parimutuel. Ahora lo escribimos con símbolos. Llamemos T al total apostado en el fondo. Llamemos d a la deducción, expresada como fracción: un quince por ciento es d igual a 0,15. Llamemos W al dinero apostado al caballo que ganó. El fondo neto es T multiplicado por uno menos d. El pago bruto por unidad apostada al ganador es ese fondo neto dividido entre W.

La fórmula es corta: pago por unidad = T × (1 − d) / W. Cada letra tiene un significado cotidiano. T es todo lo que entró. (1 − d) es la fracción que sobrevive a la deducción. W es el dinero que acertó. Dividir reparte el neto en partes iguales entre las unidades ganadoras. Si lo quieres expresado como ganancia por unidad, se resta uno al pago bruto, porque el pago bruto incluye la devolución de la unidad apostada.

Mira la primera figura. Con T igual a 100.000, d igual a 0,15 y W igual a 20.000, el pago bruto es 85.000 entre 20.000, que da 4,25. Observa algo importante: ninguno de los datos de la fórmula depende de una opinión. Son cantidades de dinero y una regla. La «opinión» de la multitud está escondida en cómo se repartió T entre los caballos.

### El precio sale de la multitud, no de un experto

En muchos mercados hay alguien que propone un precio: una casa que fija una cuota, un vendedor que pone una etiqueta. En el fondo común, el precio emerge. Nadie lo decide; resulta de sumar decisiones. Si mucha gente prefiere un caballo, ese caballo concentra mucho dinero y, por tanto, paga poco por unidad. Si pocos lo prefieren, paga más.

Esa relación inversa es la clave para leer un fondo. El pago por unidad de un caballo es, aproximadamente, el inverso de la fracción del fondo que lo respalda, corregido por la deducción. En el ejemplo, el caballo A reúne el treinta por ciento del dinero y paga 2,83; el caballo E reúne el diez por ciento y paga 8,5. A menos dinero, más pago por unidad.

La analogía con una subasta ayuda a veces, pero tiene un límite claro. En una subasta, el que más ofrece se lleva el objeto. En un fondo común, el dinero no compite por un objeto, sino que reparte un premio fijo según cómo se distribuya. Por eso la lógica es más parecida a la de dividir una tarta: cuantos más comensales eligen el mismo trozo, más pequeña es la porción de cada uno.

### La deducción: por qué los participantes, en conjunto, no pueden ganar

La deducción es la parte del fondo que se retira antes de repartir. Puede incluir impuestos, costes de operación y margen del operador, según lo disponga cada norma. Lo importante para el análisis es una consecuencia aritmética sencilla: si el fondo neto es el ochenta y cinco por ciento del total, el conjunto de los participantes no puede recibir más del ochenta y cinco por ciento de lo que puso.

Esto no significa que cada persona pierda. Algunas reciben más de lo que pusieron y otras reciben menos o nada. Significa que, tomados todos juntos, el balance es negativo por la cuantía de la deducción. Es el mismo razonamiento que explica por qué una rifa en la que el organizador se queda una parte nunca devuelve en premios todo lo recaudado.

Un modo útil de verlo es mediante el «retorno esperado». Si una persona estimara que su caballo tiene un treinta y cinco por ciento de probabilidad y el dinero en ese caballo fuera el treinta por ciento del fondo, el retorno esperado de su unidad sería 0,35 por 2,83, es decir, unos 0,99. Aun con una estimación generosa, el retorno quedó por debajo de uno. Y esa estimación es un supuesto del ejemplo, no un dato: nadie conoce la probabilidad verdadera de antemano. Las deducciones reales dependen de la jurisdicción y de la fecha, y cualquier cifra debe verificarse en fuente primaria.

### Qué es un pool y por qué hay varios

Un pool es un fondo con sus reglas. Un mismo evento puede tener varios pools en paralelo: uno por tipo de apuesta. En cada uno el cálculo es independiente. Un participante puede aparecer en varios pools a la vez, pero ningún euro está en dos fondos.

Esta separación tiene una consecuencia práctica para el análisis. Cuando alguien cita una cifra de «pago», hay que preguntar de qué pool habla. Las cifras de un pool simple, con pocas opciones y mucho dinero, no se pueden comparar sin más con las de un pool complejo, donde hay muchas combinaciones y el dinero se reparte en trozos mínimos. La combinatoria hace que los pools complejos sean más delgados por opción, y eso los vuelve más sensibles a las apuestas individuales.

### Liquidez: la profundidad del fondo

La liquidez mide cuánto cuesta mover el precio. En un fondo profundo hace falta mucho dinero para cambiar el pago de un caballo de forma visible. En un fondo delgado, basta poco. Es un concepto relativo: lo que importa es el tamaño de la apuesta comparado con el tamaño del fondo.

Un cálculo lo deja claro. Con un fondo de mil unidades y trescientas en un caballo, el pago bruto es 850 entre 300, es decir, 2,83. Si se añaden doscientas unidades a ese caballo, el fondo pasa a mil doscientas, el neto a mil veinte, el caballo a quinientas y el pago a 2,04. La apuesta de doscientas ha reducido en casi un tercio su propio pago. En un fondo cien veces mayor, la misma apuesta apenas lo movería. La liquidez, entonces, no es un detalle técnico, sino lo que determina si el modelo de «tomo el precio que veo» tiene sentido.

### La información pública es una fotografía

Durante la ventana de apuestas, el sistema suele mostrar un pago estimado. Ese pago se calcula con la misma fórmula, usando lo apostado hasta ese momento. Cada vez que entra una apuesta, la cifra se recalcula. Por eso la cifra que ves no es el pago que recibirás: es el pago que recibirías si el mercado cerrara ahora.

Aquí aparece la temporalidad. La estimación tiene una hora, un fondo asociado y un retraso de publicación. Si no se registran, la cifra pierde casi todo su sentido. Dos personas que miran «la misma» estimación con unos minutos de diferencia están viendo cosas distintas. Un buen hábito es anotar siempre el instante y el total del fondo junto a cada dato.

También hay un efecto de retroalimentación. Al ver una estimación alta, algunos participantes se sienten atraídos por ese caballo; al entrar su dinero, la estimación baja. La información pública no es neutral: modifica el comportamiento de quienes la leen, y ese comportamiento modifica la información. Es un lazo, y entenderlo evita muchas conclusiones precipitadas.

### Concentración: dónde está el dinero

La concentración responde a una pregunta simple: ¿hay mucho dinero en pocos sitios? Una medida clásica consiste en sumar los cuadrados de las proporciones de cada opción. Si el dinero se reparte en partes iguales entre n opciones, la suma vale uno dividido entre n. Si todo está en una, vale uno. Elevar al cuadrado hace que las opciones grandes pesen más, y por eso la medida es sensible a que haya favoritos muy marcados.

En el ejemplo de cinco caballos con proporciones de 0,30, 0,25, 0,20, 0,15 y 0,10, la suma de cuadrados es 0,09 más 0,0625 más 0,04 más 0,0225 más 0,01, es decir, 0,225. El mínimo posible con cinco opciones es 0,2, de modo que este fondo está poco concentrado. Un número aislado dice poco: lo valioso es compararlo con el mínimo y con el máximo posible, y con otros fondos de la misma estructura.

Hay otra concentración que no es de opciones sino de personas. Si un solo participante aporta una parte grande del fondo, su conducta mueve el mercado entero. Medirla requiere datos que normalmente no son públicos, y por eso la clase correspondiente insiste en declarar qué se puede y qué no se puede saber desde fuera.

### Eficiencia: una hipótesis, no un dogma

Un mercado es eficiente, en el sentido informacional, si los precios reflejan toda la información disponible, de modo que nadie obtiene ventajas sistemáticas con ella. Es una hipótesis que se contrasta con datos. Una forma de contrastarla es preguntar si el dinero apostado a cada tipo de caballo devuelve, a la larga, lo mismo que cualquier otro tipo, una vez descontada la deducción.

Dos advertencias metodológicas. La primera: encontrar una regularidad en una muestra pequeña no prueba nada, porque el azar produce rachas y patrones que parecen reales. La segunda: no encontrar ninguna ventaja no demuestra que el mercado sea eficiente, solo que con esos datos y esos métodos no se vio nada. Entre ambas posiciones hay una zona gris, y la honestidad intelectual consiste en quedarse en ella cuando los datos no alcanzan.

Se discute en la literatura si existen sesgos persistentes, por ejemplo entre favoritos y no favoritos. Aquí no se afirma que existan ni que no existan; se explica cómo se plantearía el contraste y por qué una conclusión firme exige muchos datos limpios, un método claro y una revisión independiente. Y aunque existiera un sesgo, eso no se convierte en una recomendación: los costes, la deducción y la incertidumbre pueden anularlo.

### Parimutuel frente a cuotas fijas

En un sistema de cuotas fijas, la cuota se acuerda al apostar. Si es 4,0 y se gana, se cobra cuatro por unidad, pase lo que pase después con el resto del mercado. El organizador asume el riesgo y lo compensa con un margen escondido en las cuotas: la suma de las probabilidades implícitas, que son los inversos de las cuotas, supera uno.

En el fondo común, el organizador no asume el riesgo del resultado, pero retira una deducción. Si sumas los inversos de los pagos por unidad del ejemplo, obtienes 1,176, que es exactamente uno dividido entre 0,85. En el ejemplo de cuotas fijas con 2,5, 3,2, 4,0, 5,5 y 8,0 la suma da 1,269. En ambos casos, el exceso sobre uno es la huella del margen. La diferencia fundamental es otra: en el fondo común, el pago es incierto hasta el cierre; en las cuotas fijas, ya está acordado.

Esta comparación sirve para entender por qué las dos estructuras generan preguntas distintas. En cuotas fijas, la pregunta natural es si la cuota refleja bien la probabilidad y cuánto margen incorpora. En el fondo común, es cómo se forma el pago, cuánto se mueve y qué parte sobrevive a la deducción.

### Retiros, anulaciones y reglas de reparto

Antes de la carrera pueden ocurrir hechos que cambian el fondo. Un caballo se retira; una apuesta se anula; hay un empate en la meta. Cada hecho tiene una regla que decide qué se hace con el dinero afectado. Las reglas varían de un lugar a otro, y por eso no existe una respuesta universal.

Con el retiro del caballo D en el ejemplo, se devuelven sus quince mil. El fondo restante es de ochenta y cinco mil, el neto de setenta y dos mil doscientos cincuenta y los pagos de los demás cambian: el de E pasa de 8,5 a 7,225 y el de A, de 2,83 a 2,41. Esa observación sorprende: aunque desaparece un competidor, los pagos bajan, porque el dinero devuelto sale del fondo y el neto se encoge. Lo importante no es memorizar el sentido del cambio, sino saber recalcular.

El empate tiene su propia lógica. Si dos caballos terminan juntos en primer lugar y la regla reparte el neto por mitades, cada mitad se divide entre el dinero de su caballo. Con 42.500 para cada mitad, el caballo A paga 1,42 y el B paga 1,70. Otra regla podría ser distinta. El método consiste en no suponer, sino leer.

### Auditar y valorar: transparencia y bienestar

Un mercado de este tipo es más confiable cuanto más se puede reconstruir desde fuera. Si se publican los totales por pool, la deducción aplicada, las reglas de redondeo y los cambios de regla, cualquiera puede recalcular un pago y compararlo con el pagado. Cada pieza que falta es un punto ciego.

Más allá de los números, está la pregunta por las personas. Una industria que ofrece estos productos tiene responsabilidades sobre la información que da y sobre los riesgos que puede generar. Estudiar el bloque con rigor incluye estas preguntas, sin moralismos y sin complacencia. Para quien se sienta en dificultades con el juego, lo adecuado es acudir a servicios de ayuda locales, no a un curso de matemáticas.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Todos los datos son inventados con fines didácticos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: el pago de cada caballo en un fondo ficticio

Cinco caballos, A a E, reciben apuestas por 30.000, 25.000, 20.000, 15.000 y 10.000 unidades. La deducción ficticia es del quince por ciento.

Paso 1: el total es 30.000 más 25.000 más 20.000 más 15.000 más 10.000, es decir, 100.000. Paso 2: el fondo neto es 100.000 por 0,85, que da 85.000. Paso 3: el pago bruto de cada caballo es 85.000 dividido entre el dinero que tiene. Para A, 85.000 entre 30.000 da 2,83. Para B, 3,4. Para C, 4,25. Para D, 5,67. Para E, 8,5.

Una comprobación de sentido común: el caballo con menos dinero paga más y el caballo con más dinero paga menos. Otra comprobación: si multiplicas cada pago por el dinero de su caballo, siempre obtienes 85.000, porque el neto se reparte exactamente entre quienes aciertan.

```python
pools = {'A': 30000, 'B': 25000, 'C': 20000, 'D': 15000, 'E': 10000}
d = 0.15
neto = sum(pools.values()) * (1 - d)
print({k: round(neto / v, 2) for k, v in pools.items()})
```

### Ejemplo 2: dinero tardío en un caballo

Partimos del fondo anterior. Ahora entran 10.000 unidades más al caballo E justo antes del cierre.

Paso 1: el total pasa a 110.000. Paso 2: el neto es 110.000 por 0,85, es decir, 93.500. Paso 3: el caballo E tiene ahora 20.000, así que su pago es 93.500 entre 20.000, que da 4,675. El caballo A tiene aún 30.000, de modo que su pago es 93.500 entre 30.000, es decir, 3,12.

Observa qué pasó. El pago de E bajó de 8,5 a 4,675, casi a la mitad, porque su dinero se duplicó. El pago de A subió de 2,83 a 3,12, aunque nadie apostó nada nuevo a A, porque el fondo total creció. Esa es la lección de la segunda figura: una cifra vista antes del cierre no es el pago definitivo. Quien hubiera decidido con la cifra de 8,5 habría contado con un número que ya no existía al cerrar.

### Ejemplo 3: un retiro y un empate

Volvamos al fondo del primer ejemplo. Supón que el caballo D se retira antes de la carrera y que la regla ficticia devuelve su dinero. Quedan cuatro caballos y el total apostado baja a 85.000, porque se devuelven los 15.000 de D.

Paso 1: el total es 30.000 más 25.000 más 20.000 más 10.000, igual a 85.000. Paso 2: el neto es 85.000 por 0,85, que da 72.250. Paso 3: el pago de E es 72.250 entre 10.000, igual a 7,225; el de A es 72.250 entre 30.000, es decir, 2,41.

Ahora un empate en el primer puesto entre A y B, con una regla ficticia que reparte el neto del primer ejemplo por mitades. Cada mitad es 42.500. El pago de A es 42.500 entre 30.000, es decir, 1,42. El de B es 42.500 entre 25.000, igual a 1,70. Son pagos inferiores a los de ganar en solitario porque el premio se comparte. La moraleja metodológica es que cada regla de retiro y de empate debe leerse en el texto vigente, y que el método de recalcular es siempre el mismo.

### Ejemplo 4: el margen en dos sistemas

Primero el fondo común. Los inversos de los pagos del primer ejemplo suman 1,176. Es la fracción 100.000 entre 85.000, y su exceso sobre uno, 0,176, expresa que el fondo reparte menos de lo que recibe. Ahora un sistema de cuotas fijas inventado, con cuotas decimales de 2,5, 3,2, 4,0, 5,5 y 8,0. Los inversos son 0,4, 0,3125, 0,25, 0,1818 y 0,125, y suman 1,269.

Interpretación: en cuotas fijas, la suma de las probabilidades implícitas supera uno, y ese exceso se interpreta como margen. En el fondo común, el exceso equivalente aparece por la deducción. No se pueden comparar los dos números como «cuál es mejor» sin conocer el contexto: son estructuras distintas, con riesgos distintos, y los datos son inventados. El ejemplo solo muestra cómo calcular la huella del margen en cada caso.

```python
pagos = [85000 / v for v in (30000, 25000, 20000, 15000, 10000)]
print(round(sum(1 / p for p in pagos), 3))
print(round(sum(1 / o for o in (2.5, 3.2, 4.0, 5.5, 8.0)), 3))
```

### Ejemplo 5: un caso de análisis, leer una norma sin inventar

No todo en el bloque es numérico. Imagina que un texto normativo ficticio dice: «La deducción se aplicará sobre el total apostado en cada pool». Se pide decidir qué se puede afirmar.

Paso 1: separar lo que dice la regla. La deducción se aplica por pool, y su base es el total apostado. Paso 2: separar lo que no dice. No dice cuánto vale ni a quién se destina. Paso 3: identificar lo que haría falta para afirmar más: la fecha del texto, su ámbito, su versión vigente y la cifra concreta, todo ello en fuente primaria.

Una respuesta sensata es: «Con este texto solo se puede afirmar que la deducción se calcula sobre cada pool por separado; el porcentaje y el destino no constan y deben verificarse». Una respuesta inadecuada sería rellenar el hueco con una cifra que «seguro es así». El ejemplo muestra el hábito central de este bloque cuando se habla de normas, que es rotular lo desconocido como desconocido.

## Errores frecuentes y malentendidos

**Creer que la cifra que se ve es el pago definitivo.** Es una estimación basada en lo apostado hasta ese instante. El pago real se conoce al cerrar el mercado y puede ser bastante distinto, sobre todo en fondos delgados.

**Olvidar la deducción.** Hay quien razona con el fondo total como si se repartiera entero. Se reparte el neto. Esa diferencia, aparentemente pequeña, explica por qué el conjunto de participantes recibe menos de lo que pone.

**Confundir «pago alto» con «probabilidad alta de acertar».** Un pago alto significa poco dinero en esa opción, no que sea más probable. La relación entre dinero y probabilidad real es justamente lo que se discute al hablar de eficiencia.

**Pensar que un caballo con mucho dinero gana más veces.** El dinero refleja la opinión de los participantes, que puede ser acertada o no. La concentración describe dónde está el dinero, no quién va a ganar.

**Comparar pagos de pools distintos.** Cada pool es un fondo independiente. Las cifras de uno no sirven para interpretar las de otro sin explicar la estructura de cada uno.

**Suponer que las reglas son universales.** Las deducciones, los redondeos, las reglas de empate y las de retiro cambian con el lugar y con la fecha. Una regla leída en una fuente no se extiende a otro mercado sin comprobarlo.

**Tomar una racha por una ley.** En una muestra pequeña, el azar produce patrones llamativos. Un tipo de caballo que rindió más de lo esperado en veinte carreras no es evidencia suficiente de nada.

**Confundir ausencia de prueba con prueba de ausencia.** No encontrar una ventaja sistemática en los datos no demuestra que el mercado sea eficiente. Solo muestra que, con esos datos, no se vio.

**Ignorar el efecto de la propia apuesta.** En fondos pequeños, quien apuesta modifica el pago que va a recibir. Calcular como si la apuesta no cambiara nada es un error típico.

**Creer que la inteligencia artificial puede predecir resultados.** Un modelo puede describir datos pasados, pero no convierte una carrera en algo predecible con certeza. Y un mercado que incorpora a muchos participantes ya contiene mucha información. Ninguna técnica, ni de aprendizaje automático ni de computación cuántica, garantiza acertar resultados.

**Tratar la integridad como algo secundario.** Todo el sistema descansa en que el resultado sea legítimo. Un movimiento de dinero llamativo no prueba una irregularidad, pero ignorar la pregunta tampoco es una opción.

## Glosario bilingüe

- **Parimutuel / pari-mutuel**: sistema de apuestas en el que el dinero se junta en un fondo y se reparte entre quienes aciertan, tras una deducción.
- **Pool / pool**: fondo separado correspondiente a un tipo de apuesta.
- **Deducción / takeout**: parte del fondo que se retira antes de repartir.
- **Fondo neto / net pool**: lo que queda del fondo tras la deducción.
- **Pago por unidad / payout per unit**: lo que recibe cada unidad apostada a un resultado ganador, incluida la devolución de la unidad.
- **Liquidez / liquidity**: profundidad del fondo; cuánto cuesta mover el precio.
- **Concentración / concentration**: grado en que el dinero se acumula en pocas opciones o pocos participantes.
- **Estimación de pago / projected payout**: pago calculado con lo apostado hasta un instante, antes del cierre.
- **Cuota fija / fixed odds**: cuota acordada al apostar, que no cambia con el resto del mercado.
- **Probabilidad implícita / implied probability**: inverso de una cuota decimal, interpretado como probabilidad.
- **Margen / overround o margin**: exceso de la suma de probabilidades implícitas sobre uno.
- **Eficiencia informacional / informational efficiency**: hipótesis de que los precios reflejan la información disponible.
- **Retiro / scratch o withdrawal**: baja de un participante antes de la carrera.
- **Anulación / void o cancellation**: invalidación de una o más apuestas.
- **Empate en la meta / dead heat**: llegada simultánea que obliga a repartir el premio.
- **Redondeo del pago / breakage**: diferencia que resulta de redondear el pago a un múltiplo mínimo.
- **Integridad deportiva / sports integrity**: legitimidad de la competición y de los datos que la rodean.
- **Transparencia / transparency**: capacidad de verificar desde fuera cómo se calculó un pago.
- **Juego responsable / responsible gambling**: conjunto de medidas y prácticas para limitar el daño del juego.

## Al terminar podrás

Podrás explicar con palabras sencillas cómo funciona un fondo común y por qué el pago no se conoce hasta el cierre. Podrás calcular el pago bruto de cada opción a partir de los totales y de la deducción, y comprobar que el neto se reparte exactamente.

Sabrás distinguir fondos, estimaciones y pagos definitivos, y anotar siempre el instante y el total asociados a una cifra. Podrás cuantificar el efecto de una apuesta adicional en un fondo grande y en uno pequeño, y explicar por qué la liquidez es lo que lo decide.

Podrás medir la concentración con un índice sencillo y explicar qué dice y qué no dice. Podrás comparar la huella del margen en un fondo común y en un sistema de cuotas fijas sin concluir cuál es «mejor».

Podrás plantear una pregunta de eficiencia como una hipótesis contrastable, reconocer cuándo una muestra es demasiado pequeña y aceptar que algunas preguntas no tienen respuesta con los datos disponibles. Podrás leer una norma sin inventar lo que no dice y rotular lo que debe verificarse en fuente primaria.

Por último, podrás discutir con criterio la integridad, la transparencia y el bienestar, sin dar consejos de apuesta ni juicios apresurados, y sabrás reconocer una promesa de predicción como una señal para desconfiar.

## El hilo entre las clases

Las diez primeras clases forman una cadena. El parimutuel define el sistema; los pools lo estructuran; la liquidez dice cuánto se mueve; la concentración dice dónde está el dinero; la información pública dice qué se ve; la eficiencia pregunta qué significa lo que se ve; las comisiones dicen qué se retira; los riesgos ordenan lo que puede fallar; las reglas comparadas contrastan mercados; la integridad recuerda que todo depende de un resultado legítimo.

Las doce clases siguientes recorren de nuevo esa cadena con más detalle. La liquidación baja al cálculo exacto. Las deducciones y la normativa enseñan a leer textos. Los premios compartidos y los retiros examinan casos particulares. La temporalidad añade el tiempo. La comparación con cuotas fijas vuelve al contraste de partida. La concentración y la liquidez se miden. La eficiencia se discute como hipótesis. La auditoría de transparencia y la ética cierran con preguntas de valor, y los mercados históricos aplican todo a la comparación en el tiempo.

El hilo común es una pregunta que se repite con distintas formas: ¿cómo se formó este número y qué límites tiene? Cuando la respondes en una clase, ya tienes parte de la respuesta para la siguiente.

## Debates abiertos y límites

El primer debate es el de la eficiencia. Hay literatura académica que ha examinado si los precios de estos mercados reflejan bien las probabilidades y si existen sesgos persistentes. Los resultados dependen del mercado, del periodo y del método, y no hay una conclusión única que pueda darse por cerrada. Este bloque presenta el debate como una pregunta abierta.

El segundo debate es el de la información. ¿Es bueno que se publiquen estimaciones durante el mercado? Quienes lo defienden hablan de transparencia; quienes lo critican señalan que la cifra mueve el comportamiento y puede inducir a error si se interpreta como pago definitivo. No hay una respuesta que sirva para todos los contextos.

El tercero es regulatorio. Cuánto debe deducirse, a qué se destina, qué obligaciones de información deben tener los operadores y cómo se protege a las personas son decisiones que cada sociedad toma por su cuenta y que cambian con el tiempo. Aquí no se afirma ninguna cifra ni norma concreta: deben verificarse en la fuente primaria y en su versión vigente.

El cuarto es ético. La misma estructura que permite estudiar la formación de precios mueve dinero de personas reales, y algunas pueden verse perjudicadas. El análisis matemático no resuelve esa tensión, pero sí ayuda a describir con precisión lo que ocurre.

Los límites del bloque son claros. Los datos son inventados o públicos y autorizados. No hay conexión con operadores, ni transacciones, ni credenciales. No se dan recomendaciones de apuesta, ni asesoría financiera, tributaria o jurídica personalizada. Y nada de lo aquí contenido debe entenderse como una afirmación sobre un mercado real concreto.

## Cómo estudiar el bloque

Empieza por la primera figura y reproduce el cálculo con tus propias cifras. Inventa un fondo de cuatro o cinco opciones, elige una deducción ficticia y calcula los pagos. Comprueba que el producto de cada pago por su dinero da siempre el neto.

Después juega con el tiempo. Añade dinero a una opción y observa qué pasa con las demás. Hazlo primero en un fondo grande y luego en uno pequeño. Cuando tengas la sensación de que lo has entendido, intenta explicárselo a alguien sin usar fórmulas.

Estudia cada clase en este orden: lee la ficha, escribe con tus palabras la pregunta que responde, resuelve un ejemplo propio y busca un error típico. Si no puedes inventar un ejemplo, es que algo no está claro. Vuelve a la sección de conceptos clave.

Dedica sesiones cortas y frecuentes. Es mejor una hora al día que cinco seguidas, porque el cerebro consolida lo aprendido entre sesiones. Anota cada duda concreta. Muchas se resuelven al releer una definición.

En los temas normativos, practica el método de tres columnas: lo que dice el texto, lo que no dice y lo que habría que verificar. Rellénalas siempre antes de sacar una conclusión. Y en los temas éticos, escribe tu postura y la mejor objeción que podría hacerte alguien razonable.

Comprueba tus cálculos con un pequeño programa. Cuando tu resultado y el del código no coincidan, no lo tomes como un fracaso: es el mejor momento para aprender, porque estás frente a un error real que puedes localizar.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas estas condiciones. Sabes calcular el pago de cada opción a partir de los totales y la deducción, y comprobar que el neto se reparte. Sabes explicar por qué una estimación previa al cierre no es el pago definitivo.

Sabes cuantificar el efecto de una apuesta adicional según el tamaño del fondo. Sabes calcular un índice de concentración y decir qué mide. Sabes calcular la huella del margen en un fondo común y en cuotas fijas.

Sabes plantear la eficiencia como hipótesis y reconocer las limitaciones de una muestra pequeña. Sabes leer un texto normativo separando lo que dice, lo que no dice y lo que debe verificarse. Sabes tratar integridad, transparencia y bienestar sin moralismo y sin complacencia.

Además, has resuelto la [autoevaluación](AUTOEVALUACION.md) con al menos nueve respuestas correctas de diez, y puedes explicar cada error que cometiste. Una última condición, que no depende de ti: este bloque solo se declarará completo tras una revisión humana independiente. Mientras tanto, las clases son fichas por desarrollar, y este documento es una guía honesta de lo que se estudiará.

## Referencias

- Fama, E. F., «Efficient Capital Markets: A Review of Theory and Empirical Work», *The Journal of Finance*, 1970: texto clásico sobre la hipótesis de eficiencia informacional. Consulta en línea no verificada.
- Thaler, R. H. y Ziemba, W. T., «Anomalies: Parimutuel Betting Markets: Racetracks and Lotteries», *Journal of Economic Perspectives*, 1988: revisión de la literatura sobre fondos comunes. Consulta en línea no verificada.
- Sauer, R. D., «The Economics of Wagering Markets», *Journal of Economic Literature*, 1998: panorama de estudios económicos sobre mercados de apuestas. Consulta en línea no verificada.
- Snowberg, E. y Wolfers, J., «Explaining the Favorite-Long Shot Bias: Is it Risk-Love or Misperceptions?», *Journal of Political Economy*, 2010: discusión de un sesgo observado en estos mercados. Consulta en línea no verificada.
- Textos normativos y reglamentos de cada jurisdicción: son la única fuente válida para deducciones, reglas de empate y retiros; deben consultarse en versión vigente. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B53 Modelos hípicos](../B53/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B55 Auditoría hípica →](../B55/README.md)**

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
