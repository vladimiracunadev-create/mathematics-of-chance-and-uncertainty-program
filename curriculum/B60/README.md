<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 60 — Mercados de predicción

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

**[← B59 eSports y virtuales](../B59/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B61 Matemática de operadores →](../B61/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 60 — Mercados de predicción](../../assets/diagramas/bloques/B60.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Un mercado de predicción es un lugar donde la gente compra y vende contratos cuyo valor depende de si algo ocurre o no. Imagina un contrato ficticio que paga una unidad si «mañana llueve en la ciudad X» y no paga nada si no llueve. Si ese contrato se compra y se vende a 0,62, mucha gente lee ese número como «el mercado cree que hay un 62 % de probabilidad de lluvia». Este bloque estudia cuándo esa lectura es razonable, cuándo es engañosa y qué hace falta para que el número valga algo.

La idea es sencilla de contar y difícil de hacer bien. Por eso el bloque se divide en tres grandes preguntas. La primera es de diseño: qué es exactamente lo que se negocia, cómo se escribe un contrato para que no admita dos interpretaciones y quién decide, al final, si el evento ocurrió. La segunda es de mecánica: cómo se forman los precios, qué es un libro de órdenes, por qué existe una distancia entre lo que se ofrece pagar y lo que se pide cobrar, qué papel cumplen quienes se dedican a poner precios a ambos lados. La tercera es de calidad: si el precio realmente concentra información, si los participantes se equivocan siempre del mismo modo, si alguien puede torcerlo a propósito y cómo se compara todo esto con una encuesta o con un grupo de personas expertas.

Es un tema que mezcla probabilidad, economía y diseño de reglas. De la probabilidad toma la idea de que un precio puede leerse como creencia. De la economía toma la información, los incentivos y la liquidez. Del diseño toma la insistencia en que un contrato mal escrito produce discusiones aunque los números sean correctos. Verás las tres miradas entrelazadas en todo el bloque.

Conviene dejar clara la postura del programa desde el principio. Esto es un curso de análisis, no una invitación a participar en ningún mercado. No hay recomendaciones de compra ni de venta, no hay instrucciones para operar y no se conecta con ninguna plataforma real. Todos los libros de órdenes, precios y resultados de la guía son sintéticos, inventados para poder calcular y comprobar. Cuando se habla de regulación, el bloque enseña a leer una norma y a distinguir jurisdicciones, no a afirmar qué está permitido en un lugar concreto.

También conviene decir con honestidad en qué estado está el trabajo. El temario de las veinticinco clases está revisado, pero cada una de ellas es todavía una ficha por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio que explica lo que se verá, cómo se conecta y cómo se aprende, no una clase terminada ni revisada por una persona independiente.

Una última aclaración antes de seguir. Nada de lo que se explica convierte a nadie en alguien capaz de «ganarle» a un mercado. Si los precios de un mercado incorporan bien la información, ganar sistemáticamente es difícil; si no la incorporan, hay que saber por qué y a qué coste. Entender esa tensión es justo el objetivo del bloque.

## Por qué está en ese lugar de la ruta

El bloque exige tres prerrequisitos: [B17 — Probabilidad condicional](../B17/README.md), [B34 — Decisiones y utilidad](../B34/README.md) y [B64 — Teoría de juegos](../B64/README.md). Cada uno aporta una pieza distinta, y conviene saber por qué hace falta.

De la probabilidad condicional viene la forma de actualizar una creencia cuando llega información nueva. Un precio que sube después de una noticia es, en el fondo, una actualización colectiva. Sin la idea de «probabilidad dado lo que sé», el movimiento del precio parece magia. Con ella, se vuelve algo que se puede describir y discutir.

De las decisiones y la utilidad viene la idea de que una persona compara resultados inciertos según lo que le importa, y no solo según su promedio. Esto explica por qué alguien puede aceptar comprar un contrato a un precio que no coincide con su creencia: puede querer cubrirse de un riesgo, puede tener prisa o puede valorar de otro modo la pérdida y la ganancia. Una parte de la distancia entre «precio» y «probabilidad» se explica así.

De la teoría de juegos viene el hecho de que cada participante actúa pensando en lo que harán los demás. Un libro de órdenes es un juego repetido: quien pone un precio sabe que otros lo verán y reaccionarán. La manipulación, la selección adversa y los incentivos de quien pone precios a ambos lados solo se entienden bien con esa mirada.

Hay una observación honesta sobre la numeración. B64 tiene un número mayor que B60, pero el programa lo declara como requisito, de modo que en la ruta de estudio debe verse antes. El número del bloque no siempre coincide con el orden de lectura; manda la lista de prerrequisitos que aparece en el currículo. Si al abrir B64 notas que te falta algo, retrocede a los bloques de los que depende y vuelve después.

La justificación que el currículo da para este bloque es investigar la agregación de creencias y el diseño de mercados, separando legalidad y calidad informativa. Esa última frase marca el tono. Que algo sea legal o ilegal en un lugar es una pregunta jurídica y depende de la jurisdicción. Que un precio sea informativo o no es una pregunta estadística y depende de los datos. Son dos preguntas distintas, y el bloque insiste en no mezclarlas: un mercado puede ser muy informativo y estar prohibido en un sitio, y puede estar permitido y producir números pobres.

Por último, este bloque funciona como un ejercicio de integración. Reúne probabilidad, decisión y juego en un solo objeto de estudio. Si lo terminas, habrás visto cómo se combinan ideas que hasta ahora estaban separadas.

## Antes de empezar

Necesitas tres cosas básicas. La primera es manejar probabilidades entre 0 y 1 y sus equivalentes en porcentaje, incluida la regla de Bayes en su forma intuitiva. La segunda es entender el valor esperado como promedio ponderado de resultados posibles. La tercera es saber leer una tabla de pagos simple, de las que aparecen en teoría de juegos. Si dudas de alguna, vuelve a los bloques prerrequisito antes de seguir.

Un contrato binario es el protagonista casi absoluto del bloque. Se llama binario porque tiene dos desenlaces: paga 1 si el evento ocurre y 0 si no ocurre. Todos los números de la guía usan esa convención. El precio de un contrato así vive entre 0 y 1, y por eso se presta tan bien a leerse como probabilidad. Los contratos que pagan otras cantidades, o que dependen de un número en lugar de un sí o un no, aparecerán más adelante.

Ten a mano un cuaderno y un intérprete de Python. El código de la guía es corto y sirve para comprobar cuentas, no para operar. Las herramientas son las funciones matemáticas básicas, listas y un poco de aritmética. No se usa ninguna conexión a internet ni datos reales de personas.

Hay tres hábitos que ayudan mucho. El primero es leer cada contrato como lo leería un juez: sin dar nada por entendido, fijándose en la fecha, la fuente que decide y los casos raros. El segundo es separar siempre tres cosas: lo que ocurrió en el mundo, lo que el mercado dijo que ocurriría y lo que el contrato decidió que contaba como ocurrido. El tercero es desconfiar de la comodidad de un solo número. Un precio de 0,62 sin saber cuánto se negoció ni cuánta distancia hay entre compra y venta dice mucho menos de lo que parece.

Una nota sobre el lenguaje. En español se escribe la coma decimal, y así aparecerá en el texto; en el código se usa el punto. Los términos técnicos en inglés, como order book, spread o market maker, se usan tal cual porque son los que verás en cualquier fuente, y en el glosario del final se explican con su equivalente. Cada símbolo y cada palabra técnica se define la primera vez que aparece.

## Mapa del bloque

El bloque tiene veinticinco clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que presentan las piezas básicas: qué es un contrato de eventos, qué es una probabilidad implícita, cómo es un libro de órdenes, qué es la liquidez y el spread, quién es un market maker, cómo se agrega información, por qué la manipulación es un riesgo, cómo se resuelve un evento y qué dice la regulación. La segunda fase, de profundización y transferencia, reúne quince clases que repiten esos temas con más rigor y los llevan a otros terrenos: contratos como modelo económico, límites de la probabilidad implícita, libros sintéticos que se pueden simular, reglas de puntuación, automatización de precios, selección adversa, sesgos, mercados incompletos, calibración, integridad, disputas, jurisdicción y comparación con encuestas.

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas significan «ayuda a entender a».

```mermaid
flowchart TD
  CE[Contratos de eventos] --> PI[Probabilidades implícitas]
  CE --> RE[Resolución de eventos]
  PI --> OB[Order book]
  OB --> LI[Liquidez]
  OB --> SP[Spread]
  LI --> MM[Market makers]
  SP --> MM
  MM --> AG[Agregación de información]
  AG --> MA[Manipulación como riesgo]
  RE --> RG[Regulación]
  MA --> RG
  PI --> LM[Límites de la probabilidad implícita]
  OB --> LB[Libro de órdenes sintético]
  MM --> MA2[Market makers automatizados]
  MA2 --> SA[Selección adversa]
  AG --> CA[Calibración y precisión colectiva]
  LM --> PU[Mecanismos de puntuación]
  PU --> CA
  SA --> SE[Sesgos de participantes]
  RE --> RD[Resolución disputada]
  RG --> JU[Jurisdicción y consumidor]
  CA --> CO[Comparación con encuestas y expertos]
```

La primera figura es el mapa de las veinticinco clases, en el orden en que se estudian. Cada caja lleva el identificador de la clase y un título corto. El ámbar marca el núcleo conceptual, que ocupa las dos primeras filas, y el azul marca la profundización, que ocupa las tres siguientes. Léela por filas, de izquierda a derecha.

![Mapa de las veinticinco clases del bloque en dos fases](../../assets/diagrams/B60/01-mapa-de-clases.svg)

Mira un detalle de la numeración. En el núcleo, los identificadores avanzan de dos en dos (C01, C03, C05 y así hasta C19), y en la profundización avanzan de uno en uno, de C21 a C35. Es una herencia de cómo se numeró el programa antes de reorganizarlo, y no indica dificultad. Lo que manda es la secuencia de estudio, que es la del mapa y la de la tabla de clases.

La segunda figura es un libro de órdenes sintético, el objeto central de la mecánica del bloque. Las barras verdes son compras pendientes, las rojas son ventas pendientes, y la altura indica cuántos contratos hay a cada precio. La distancia entre la mejor compra y la mejor venta es el spread, y el punto medio es lo que mucha gente lee como probabilidad.

![Libro de órdenes sintético con compras, ventas, spread y precio medio](../../assets/diagrams/B60/02-libro-de-ordenes.svg)

En la figura, la mejor compra es 0,60 y la mejor venta es 0,64. Entre ambas hay un hueco de 0,04 donde nadie quiere cruzarse. El precio medio, 0,62, está justo en el centro. Volverás a esta figura en las clases de libro, liquidez y spread, y cuando hablemos de cómo un comprador grande «recorre» el libro y paga más que el mejor precio anunciado.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B60-C01 — Contratos de eventos](B60-C01.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C03 — Probabilidades implícitas](B60-C03.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C05 — Order book](B60-C05.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C07 — Liquidez](B60-C07.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C09 — Spread](B60-C09.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C11 — Market makers](B60-C11.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C13 — Agregación de información](B60-C13.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C15 — Manipulación como riesgo](B60-C15.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C17 — Resolución de eventos](B60-C17.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C19 — Regulación](B60-C19.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C21 — Eventos verificables y resolución](B60-C21.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C22 — Contratos contingentes como modelo económico](B60-C22.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C23 — Probabilidad implícita y límites](B60-C23.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C24 — Libro de órdenes sintético](B60-C24.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C25 — Spreads y liquidez](B60-C25.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C26 — Mecanismos de puntuación](B60-C26.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C27 — Market makers automatizados en simulación](B60-C27.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C28 — Selección adversa e información desigual](B60-C28.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C29 — Sesgos de participantes](B60-C29.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C30 — Mercados incompletos](B60-C30.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C31 — Calibración y precisión colectiva](B60-C31.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C32 — Manipulación como riesgo de integridad](B60-C32.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C33 — Resolución disputada](B60-C33.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C34 — Jurisdicción y protección del consumidor](B60-C34.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
| [B60-C35 — Comparación con encuestas y pronósticos expertos](B60-C35.md) | 📝 ficha (por desarrollar) | B17, B34, B64 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Recuerda que todas las clases de este bloque son fichas por desarrollar. Lo que sigue explica el temario, no certifica que las clases estén escritas ni revisadas.

### B60-C01 — Contratos de eventos

La pregunta es qué se compra exactamente cuando se compra una apuesta sobre el futuro que se escribe como contrato. Un contrato de evento es un acuerdo cuyo valor final depende de si algo ocurre. En su forma binaria paga 1 si el evento ocurre y 0 si no. Lo central es la redacción: qué cuenta como «ocurrir», hasta cuándo y según qué fuente.

Un ejemplo breve. El contrato «la temperatura máxima de la ciudad ficticia X supera 30 grados el día 15, según la estación oficial Y» tiene tres decisiones escondidas: la medida, el día y la fuente. Cambiar cualquiera cambia el contrato. Lo que más cuesta es aceptar que la ambigüedad no es un detalle menor, sino la mayor fuente de problemas. Esta clase conecta con Resolución de eventos y con Eventos verificables, donde se refina la redacción, y con Probabilidades implícitas, que lee el precio del contrato.

### B60-C03 — Probabilidades implícitas

La pregunta es cómo pasar de un precio a una probabilidad. Si un contrato que paga 1 se negocia a 0,62, la lectura más simple dice que la probabilidad implícita es 0,62, es decir, 62 %. La idea es que, si una persona neutral al riesgo creyera una probabilidad p, pagaría hasta p por ese contrato, porque su valor esperado es p veces 1 más (1 − p) veces 0, que vale p.

Un ejemplo: si compras a 0,62 y tu creencia es 0,75, tu ganancia esperada por contrato es 0,75 − 0,62 = 0,13 en promedio. Lo que cuesta es recordar que esa lectura depende de supuestos: neutralidad al riesgo, ausencia de comisiones y precio sin distorsiones. Conecta con Decisiones y utilidad (B34) y con Probabilidad implícita y límites, donde se corrige la lectura ingenua.

### B60-C05 — Order book

La pregunta es dónde nace el precio. Un order book, o libro de órdenes, es la lista de compras y ventas pendientes. Cada compra pone un precio máximo y una cantidad; cada venta pone un precio mínimo y una cantidad. Cuando una compra alcanza a una venta se produce un cruce y el precio queda registrado.

Un ejemplo: si el libro tiene compras a 0,60 y ventas a 0,64, nadie opera hasta que alguien acepte moverse. Si llega una compra a 0,64, se cruza con la venta. Lo que cuesta es entender las prioridades: normalmente se atiende primero el mejor precio y, a igual precio, quien llegó antes. Esta clase conecta con Liquidez y Spread, que describen qué tan lleno está el libro y qué tan ancho es el hueco, y con Libro de órdenes sintético, donde lo simularás.

### B60-C07 — Liquidez

La pregunta es qué tan fácil es comprar o vender sin mover el precio. La liquidez es la facilidad para negociar una cantidad sin que el precio cambie mucho. Un mercado líquido tiene muchas órdenes cercanas al precio central; uno ilíquido tiene pocas y muy separadas.

Piensa en vender un coche usado frente a vender dinero en una ventanilla: el segundo se hace al instante y sin negociar, el primero exige tiempo y concesiones. Un ejemplo con números ficticios: si el libro ofrece 100 contratos a 0,64 y 80 a 0,65, comprar 180 cuesta 64 + 52 = 116 en total, un promedio de 0,6444, ligeramente por encima del mejor precio. Lo que cuesta es que la liquidez no es un número único, sino varias medidas. Conecta con Spread, Market makers y Spreads y liquidez.

### B60-C09 — Spread

La pregunta es qué significa la distancia entre lo que se paga y lo que se cobra. El spread es la diferencia entre la mejor venta y la mejor compra. En el libro de la segunda figura es 0,64 − 0,60 = 0,04. Es el costo de entrar y salir de inmediato: quien compra a 0,64 y vende de vuelta a 0,60 pierde 0,04 por contrato sin que el mundo haya cambiado.

El spread no es un robo, es el pago por la inmediatez y por el riesgo que asume quien pone precios. Lo que cuesta es distinguir entre el spread cotizado, que se ve en el libro, y el costo efectivo, que depende de la cantidad que se negocia. Conecta con Liquidez, con Market makers, que lo fijan, y con Selección adversa, que explica por qué no puede ser cero.

### B60-C11 — Market makers

La pregunta es quién pone precios a ambos lados para que haya mercado. Un market maker es un participante, o un programa, que ofrece comprar y vender al mismo tiempo, y gana el spread cuando ambos lados se cruzan. Hace de puente entre quien llega a comprar y quien llega a vender en momentos distintos.

Un ejemplo ficticio: ofrece comprar a 0,48 y vender a 0,52. Si le compran y le venden una cantidad parecida, gana 0,04 por par. Su riesgo es quedarse con muchos contratos de un solo lado justo antes de que el precio se mueva. Lo que cuesta es entender que no apuesta al resultado, sino al flujo. Conecta con Liquidez, Spread, Market makers automatizados y Selección adversa.

### B60-C13 — Agregación de información

La pregunta es por qué un precio podría saber más que cada participante. La idea es que cada persona sabe un trozo distinto y, al negociar, deja ese trozo reflejado en el precio. Quien cree que la probabilidad es más alta compra y empuja el precio hacia arriba; quien cree que es más baja vende y lo empuja hacia abajo.

Un ejemplo: tres personas creen 0,55, 0,70 y 0,60. El promedio simple es 0,6167 y la mediana es 0,60. Un mercado no promedia así, pero puede aproximarse. Lo que cuesta es no dar por hecho que siempre funciona: exige participantes diversos, incentivos y poca influencia de unos pocos. Conecta con Calibración, Sesgos y Comparación con encuestas, que prueban si la agregación realmente ayuda.

### B60-C15 — Manipulación como riesgo

La pregunta es si alguien puede mover el precio no porque sepa algo, sino porque le conviene que se vea de cierta forma. Manipular es operar para distorsionar el precio o la percepción, con un fin distinto de expresar una creencia. El riesgo existe porque el precio puede influir en decisiones externas: noticias, ánimo, apuestas paralelas.

Un ejemplo en un mercado muy poco líquido: unas pocas compras grandes bastan para llevar el precio de 0,40 a 0,60 sin que cambie ninguna información real. Lo que cuesta es separar manipulación de operación legítima de convicción alta. Conecta con Liquidez, porque un mercado delgado es más fácil de empujar, con Regulación y con Manipulación como riesgo de integridad, que la trata como problema de diseño.

### B60-C17 — Resolución de eventos

La pregunta es quién decide, y cómo, si el evento ocurrió. La resolución es el procedimiento que fija el pago final del contrato. Un buen diseño define de antemano la fuente, la fecha y el tratamiento de los casos raros: empates, retrasos, información que cambia después.

Un ejemplo: «el equipo A gana el partido». ¿Qué pasa si se suspende, si se anula el resultado por una sanción posterior o si hay prórroga? Cada respuesta cambia el pago. Lo que cuesta es imaginar los casos difíciles antes de que ocurran. Conecta con Contratos de eventos, con Eventos verificables y resolución, con Resolución disputada y con Regulación, que fija quién puede operar mercados de este tipo.

### B60-C19 — Regulación

La pregunta es cómo saber qué marco legal se aplica a un mercado de este tipo. La regulación son las normas que dicen quién puede ofrecer, quién puede participar y con qué protecciones. Lo importante es que cambia entre jurisdicciones y con el tiempo, y que un mismo contrato puede tratarse como juego, como producto financiero o como algo distinto según el lugar.

Esta clase no afirma qué está permitido en ningún sitio. Enseña un método: identificar la jurisdicción, buscar el texto vigente, leer las definiciones y separar lo que la norma dice de lo que se comenta sobre ella. Lo que cuesta es resistir las respuestas rápidas. Conecta con Jurisdicción y protección del consumidor, y con Manipulación como riesgo.

### B60-C21 — Eventos verificables y resolución

La pregunta es qué hace que un evento sea apto para un contrato. Un evento verificable es uno cuyo desenlace puede comprobarse con una fuente pública, estable y aceptada. «Subirá la temperatura» no lo es; «la estación Y registrará más de 30 grados el día 15» sí.

La clase profundiza en cómo se redactan criterios, cómo se escoge una fuente y cómo se prevén correcciones posteriores. Un ejercicio típico toma una frase vaga y la convierte en un contrato sin ambigüedad. Lo que cuesta es aceptar que un contrato claro suele sonar menos elegante. Conecta con Contratos de eventos y Resolución de eventos, de donde nace, y con Resolución disputada, donde se ve qué pasa cuando falla.

### B60-C22 — Contratos contingentes como modelo económico

La pregunta es cómo encajan estos contratos en una teoría más amplia. Un contrato contingente paga según el estado del mundo que ocurra. En economía se usan para representar cómo la gente reparte riesgo: se compra más protección en los estados que duelen más. Un contrato binario es el ladrillo más simple.

Un ejemplo: si pago 0,30 por un contrato que paga 1 en caso de sequía, estoy comprando 1 unidad en el estado «sequía» por 0,30 hoy. Lo que cuesta es el salto de abstracción desde el contrato concreto a la idea de estados del mundo. Conecta con Decisiones y utilidad, con Mercados incompletos y con Probabilidad implícita y límites.

### B60-C23 — Probabilidad implícita y límites

La pregunta es cuándo no se puede leer el precio como probabilidad. Los límites son varios: aversión al riesgo, comisiones, el valor del dinero en el tiempo, el spread, el sesgo hacia ciertos resultados y la poca liquidez. Cada uno desplaza el precio respecto de la creencia verdadera.

Un ejemplo con spread: si la compra es 0,60 y la venta 0,64, el precio medio es 0,62, pero la probabilidad implícita solo puede situarse en un rango, no en un punto. Lo que cuesta es pasar de «el precio es la probabilidad» a «el precio es una pista, con margen de error». Conecta con Probabilidades implícitas, de donde parte, y con Calibración, que mide qué tan buena es esa pista.

### B60-C24 — Libro de órdenes sintético

La pregunta es cómo construir un libro de órdenes de laboratorio para estudiarlo. Se parte de órdenes inventadas, con precio y cantidad, y se programa la regla de cruce: la mejor compra se junta con la mejor venta mientras los precios lo permitan. Es un ejercicio de simulación, sin ningún mercado real.

Un ejemplo con cifras ficticias: ventas de 100 a 0,64, 80 a 0,65, 120 a 0,67 y 200 a 0,70. Una compra de 250 recorre el libro: 100 a 0,64, 80 a 0,65 y 70 a 0,67, y cuesta 162,9 en total, un promedio de 0,6516. Lo que cuesta es respetar las prioridades y no dejar errores de redondeo. Conecta con Order book y con Spreads y liquidez.

### B60-C25 — Spreads y liquidez

La pregunta es cómo medir juntos el costo de operar y la profundidad del libro. Se estudian medidas como el spread cotizado, el spread efectivo y el costo de ejecutar una cantidad dada. Se ve que un libro con spread pequeño pero poca profundidad puede ser más caro de lo que parece cuando la orden es grande.

Un ejemplo: con el libro del ejemplo anterior, comprar 250 cuesta 2,9 más que si todo se hubiera ejecutado al mejor precio, que sería 160. Esa diferencia se llama deslizamiento. Lo que cuesta es pensar en cantidades y no solo en precios. Conecta con Liquidez, Spread y Market makers automatizados.

### B60-C26 — Mecanismos de puntuación

La pregunta es cómo premiar a quien pronostica bien. Una regla de puntuación asigna una nota a cada pronóstico probabilístico una vez que se conoce el resultado. La más conocida, la puntuación de Brier, es el promedio de los cuadrados de la diferencia entre la probabilidad dada y el resultado, que vale 1 o 0. Una regla es propia cuando decir la verdad sobre tu creencia es la mejor estrategia.

Un ejemplo: pronósticos 0,9, 0,6, 0,2 y 0,7 con resultados 1, 1, 0 y 0 dan un Brier de 0,175, mejor que el 0,25 de decir siempre 0,5. Lo que cuesta es entender por qué una regla impropia incentiva mentir. Conecta con Calibración y con Agregación de información.

### B60-C27 — Market makers automatizados en simulación

La pregunta es cómo un programa puede fijar precios sin necesidad de contrapartes. Un creador de mercado automático usa una fórmula que ofrece siempre un precio y lo mueve según lo que se compra. Una familia conocida usa una función de costo logarítmica con un parámetro de liquidez b: cuanto mayor es b, más cuesta mover el precio y más pierde el creador en el peor caso.

Con b igual a 100 y dos resultados, el precio inicial es 0,5, la pérdida máxima es b por el logaritmo natural de 2, unos 69,31, y comprar 50 contratos del primer resultado cuesta 28,09 y lleva el precio a 0,6225. Lo que cuesta es leer la fórmula sin perder la intuición. Conecta con Market makers, Liquidez y Selección adversa.

### B60-C28 — Selección adversa e información desigual

La pregunta es qué le pasa a quien pone precios cuando algunos clientes saben más que él. La selección adversa aparece cuando las contrapartes que más quieren operar son justamente las mejor informadas. Quien cotiza lo nota porque pierde dinero con ellas y gana poco con las demás.

Un ejemplo ficticio: un creador cotiza compra 0,48 y venta 0,52 en un evento que cree de 50 %. Si una fracción π de clientes conoce el desenlace, su ganancia esperada por operación es (1 − π) por 0,02 menos π por 0,48. Con π igual a 0,10 queda negativa. Para no perder, debe ampliar el spread. Lo que cuesta es notar que el spread cubre información, no solo trabajo. Conecta con Spread y Teoría de juegos (B64).

### B60-C29 — Sesgos de participantes

La pregunta es en qué se equivoca la gente de forma sistemática. Entre los sesgos que se estudian están la tendencia a sobrevalorar eventos poco probables, a subvalorar los muy probables, a creer lo que se desea y a seguir a la multitud. La literatura los discute y no todos aparecen con la misma fuerza en todos los mercados.

Un ejemplo: si un evento con frecuencia real de 2 % se negocia con regularidad a 0,06, ese desfase puede deberse a un sesgo o a costos de operar; separar ambos requiere datos. Lo que cuesta es no explicar cualquier diferencia con «sesgo». Conecta con Decisiones y utilidad, con Calibración y con Agregación de información.

### B60-C30 — Mercados incompletos

La pregunta es qué ocurre cuando no existen contratos para todos los resultados que importan. Un mercado es incompleto si no es posible comprar protección en todos los estados del mundo. Sin contratos suficientes, la gente no puede expresar ni cubrir todas sus creencias y riesgos.

Un ejemplo: existe un contrato sobre «lluvia el sábado» pero ninguno sobre «lluvia el sábado y suspensión del evento». Quien tiene ese riesgo concreto no puede cubrirlo exactamente. Lo que cuesta es ver que más contratos no siempre mejoran el mercado, porque dividen la liquidez. Conecta con Contratos contingentes como modelo económico y con Liquidez.

### B60-C31 — Calibración y precisión colectiva

La pregunta es cómo saber si las probabilidades de un mercado merecen confianza. Un pronosticador está calibrado si, entre los eventos a los que asigna 80 %, ocurren cerca del 80 %. La precisión colectiva compara el desempeño del mercado con alternativas, usando reglas de puntuación y tablas por tramos.

Un ejemplo ficticio: de 40 eventos con precio cercano a 0,15 ocurren 6, o 15 %; de 30 con 0,50 ocurren 15, o 50 %; de 20 con 0,85 ocurren 16, o 80 %. El mercado parece bien calibrado en el centro y algo optimista arriba. Lo que cuesta es interpretar pocas observaciones. Conecta con Mecanismos de puntuación y con Comparación con encuestas.

### B60-C32 — Manipulación como riesgo de integridad

La pregunta es cómo proteger el mercado cuando alguien quiere torcerlo. Ya no se mira el caso aislado, sino el diseño: límites de posición, reglas sobre información privilegiada, vigilancia de patrones raros y transparencia de las órdenes. La integridad es la confianza en que el precio refleja creencias y no maniobras.

Un ejemplo: si quien puede influir en el desenlace también puede apostar sobre él, nace un conflicto de interés evidente. El diseño debe prever esos casos. Lo que cuesta es equilibrar protección y libertad de participación. Conecta con Manipulación como riesgo, Regulación y Resolución disputada.

### B60-C33 — Resolución disputada

La pregunta es qué hacer cuando dos personas leen el mismo hecho y discrepan sobre cómo pagar. Una disputa surge de redacciones ambiguas, fuentes que se contradicen o eventos que no encajan en el texto. Los diseños distinguen instancias: una resolución inicial, una posibilidad de objetar y una decisión final.

Un ejemplo: el contrato dice «anuncio oficial» y el anuncio llega con un día de retraso. La clase estudia el texto, no ofrece veredictos. Lo que cuesta es aceptar que a veces no hay una respuesta única y que el costo de disputar también importa. Conecta con Resolución de eventos y con Eventos verificables.

### B60-C34 — Jurisdicción y protección del consumidor

La pregunta es a quién se aplica qué norma y cómo se protege a quien participa. La jurisdicción es el territorio y la autoridad cuyas normas rigen una actividad. La protección del consumidor reúne reglas sobre información clara, edad mínima, límites y vías de reclamo. Lo que existe varía mucho de un lugar a otro.

El método consiste en identificar dónde está quien ofrece, dónde está quien participa y qué texto vigente aplica, citando la fuente primaria. Lo que cuesta es no generalizar. Esta clase no da asesoría jurídica de ningún tipo. Conecta con Regulación y con Manipulación como riesgo de integridad.

### B60-C35 — Comparación con encuestas y pronósticos expertos

La pregunta es si un mercado predice mejor que otras formas de saber. Se compara con encuestas y con paneles de expertos usando las mismas reglas de puntuación sobre los mismos eventos. Cada método tiene fortalezas: la encuesta mide opinión declarada, el panel aporta criterio, el mercado incentiva a corregirse.

Un ejemplo: si los tres pronósticos de una fecha son 0,55, 0,70 y 0,60, el promedio en escala de log-odds es 0,6188, apenas distinto del promedio simple 0,6167. Lo que cuesta es comparar con honestidad: mismo horizonte, mismo evento, sin elegir los casos favorables. Conecta con Agregación, Calibración y Mecanismos de puntuación.

## Conceptos clave paso a paso

Antes de pasar a los ejemplos conviene fijar seis ideas que sostienen todo el bloque. Cada una se presenta con su intuición, luego con su definición y al final con su límite.

### El contrato como una promesa de pago

La intuición es un boleto con condición. Pagas hoy un precio y recibes mañana un pago que depende de lo que pase. En el caso binario, el boleto vale 1 si el evento ocurre y 0 si no. Eso es todo. La definición formal usa un símbolo: si llamamos E al evento, el pago es 1 cuando E ocurre y 0 cuando no. Quien compra el contrato a precio p gana 1 − p si E ocurre y pierde p si no ocurre.

Hay un detalle que se olvida con facilidad. Comprar el contrato «sí» y comprar el contrato «no» son dos caras de la misma moneda. Si existe un contrato que paga 1 cuando el evento no ocurre, sus precios y los del «sí» deberían sumar, en un mercado sin fricciones, aproximadamente 1. Si suman más o menos, hay costos, huecos o desacuerdos que explicar. Esta suma de control es una de las comprobaciones más útiles del bloque.

El límite está en la palabra «ocurre». Un contrato solo es tan claro como el texto que lo define. Dos personas pueden estar de acuerdo en el precio y discrepar por completo sobre qué significa el evento. Por eso las clases de resolución pesan tanto como las de precios.

### El precio como señal, no como verdad

La intuición es la de una votación con dinero. Cada persona que compra está diciendo «creo que es más probable de lo que el precio indica» y cada que vende dice lo contrario. El precio es el punto donde las dos fuerzas se equilibran por el momento.

La definición operativa de probabilidad implícita es sencilla. Si el precio de un contrato que paga 1 es p, la probabilidad implícita es p. Esto vale, en rigor, para alguien neutral al riesgo, sin comisiones y sin diferencia entre comprar y vender. La palabra «implícita» avisa de que nadie escribió esa probabilidad: se deduce del precio con ciertos supuestos.

El límite es doble. Por un lado, el precio mezcla creencias con preferencias: alguien que teme mucho una pérdida paga por protegerse, y eso empuja el precio sin que cambie su creencia. Por otro, el precio es un número entre dos filos, el de compra y el de venta, y la probabilidad queda en un rango. Tratar un precio como un oráculo es el error más repetido del tema.

### Libro de órdenes, liquidez y spread

La intuición es la de una subasta permanente. En un lado hay gente dispuesta a comprar hasta cierto precio y en el otro, gente dispuesta a vender desde cierto precio. Mientras los precios no se cruzan, no pasa nada. Cuando se cruzan, hay operación.

Tres palabras describen esa escena. El bid es el mejor precio de compra, el ask es el mejor precio de venta y el spread es la diferencia ask menos bid. La profundidad es cuántos contratos hay disponibles a cada precio. La liquidez, en sentido práctico, es la combinación de un spread pequeño y una profundidad grande.

Un comprador impaciente paga el ask y un vendedor impaciente cobra el bid. Un comprador paciente deja una orden límite, que es una orden con precio fijado, y espera. Esa diferencia entre pagar por inmediatez y esperar por mejor precio explica casi todo el comportamiento del libro. El límite del modelo es que supone que las órdenes se ven y se respetan; en mercados con fallos o con trucos, la imagen se complica.

### Quién pone los precios: market makers y selección adversa

La intuición es la de una casa de cambio. Alguien está siempre dispuesto a comprar y a vender, y a cambio se queda con una pequeña diferencia. Ese es el market maker. Sin él, un mercado con pocas personas pasaría largos ratos sin precio.

Su negocio tiene un riesgo particular. Si quienes le compran saben algo que él no sabe, perderá dinero con ellos. Eso se llama selección adversa: las operaciones que le llegan no son una muestra al azar, sino una muestra sesgada hacia quienes están mejor informados. Para protegerse, abre el spread. Cuanto mayor es la probabilidad de toparse con alguien informado, más ancho debe ser.

El mismo problema se estudia en versión automática. Un creador de mercado programado ofrece un precio que depende de lo ya comprado, y acepta una pérdida máxima conocida a cambio de garantizar que siempre habrá precio. El límite es que esa pérdida máxima no se «elimina», solo se acota: es el costo de mantener el mercado vivo.

### Medir qué tan bien se pronostica

La intuición es la de un examen. Cuando se conoce el resultado, cada pronóstico recibe una nota. Una buena nota exige haber acertado y, además, haber sido honesto con el grado de confianza.

La puntuación de Brier toma, para cada evento, la diferencia entre la probabilidad dada y el resultado (1 si ocurrió, 0 si no), la eleva al cuadrado y promedia. Es 0 para un pronóstico perfecto y 0,25 para quien siempre dice 0,5. La puntuación logarítmica castiga con más dureza las seguridades equivocadas: dar 0,01 a algo que ocurre cuesta mucho. Ambas son propias, es decir, premian que declares tu creencia real.

La calibración es otra cosa. Mide si, entre los eventos a los que se asignó cierta probabilidad, la frecuencia observada coincide. Se puede estar calibrado y ser poco informativo, como quien siempre dice la frecuencia media del mundo. Por eso se miran las dos cosas, calibración y discriminación.

### Integridad, resolución y marco legal

La intuición es la de las reglas de un juego de mesa. Un buen juego tiene reglas claras, árbitro conocido y un procedimiento para las dudas. Si falta alguna de las tres, nace la discusión.

La integridad reúne las defensas contra la manipulación y los conflictos de interés. La resolución define cómo se decide el pago y quién lo hace. El marco legal decide quién puede ofrecer qué, a quién y bajo qué protecciones. Los tres temas se parecen en algo importante: no se resuelven con matemáticas, se resuelven con diseño y con lectura cuidadosa de textos.

El límite es la honestidad sobre lo que se sabe. El derecho cambia, depende del lugar y se interpreta. Por eso el bloque enseña cómo se lee una norma y cómo se separan hechos de interpretaciones, y evita afirmar qué está permitido en cada sitio.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Todos los mercados, precios y participantes son sintéticos.

### Ejemplo 1: del precio a un rango de probabilidad

Un contrato ficticio paga 1 si el evento ocurre. El libro muestra compra a 0,60 y venta a 0,64. El precio medio es (0,60 + 0,64) / 2 = 0,62, y el spread es 0,64 − 0,60 = 0,04. La lectura ingenua dice «62 %».

Una lectura más cuidadosa dice que quien compra paga 0,64 y quien vende cobra 0,60. Para que comprar tenga valor esperado positivo, la creencia debe superar 0,64. Para que vender lo tenga, la creencia debe ser inferior a 0,60. Entre 0,60 y 0,64 nadie tiene incentivo a operar, y por eso la probabilidad implícita queda en un rango de 4 puntos porcentuales, no en un punto.

Ahora la comprobación con el contrato opuesto. Supón que el contrato «no» se vende a 0,40. La suma de ventas es 0,64 + 0,40 = 1,04, es decir, 0,04 por encima de 1. Ese 0,04 es el costo conjunto de comprar ambos lados: pagarías 1,04 por algo que siempre devuelve exactamente 1. Si se normaliza dividiendo cada precio entre 1,04, se obtienen 0,6154 y 0,3846, que sí suman 1. Esa normalización es una convención útil, no una verdad; reparte el costo de modo proporcional, y otro reparto sería igual de defendible.

```python
bid, ask = 0.60, 0.64
print((bid + ask) / 2, round(ask - bid, 2))
yes, no = 0.64, 0.40
print(round(yes + no, 2), round(yes / (yes + no), 4), round(no / (yes + no), 4))
```

### Ejemplo 2: recorrer el libro al comprar una cantidad grande

Un libro sintético tiene estas ventas: 100 contratos a 0,64, 80 a 0,65, 120 a 0,67 y 200 a 0,70. Alguien quiere comprar 250 de inmediato.

Paso 1: se toman los 100 más baratos, a 0,64, y cuestan 64. Paso 2: faltan 150, y se toman los 80 de 0,65, que cuestan 52. Paso 3: faltan 70, y se toman 70 de los 120 a 0,67, que cuestan 46,9. El total es 64 + 52 + 46,9 = 162,9. El precio medio pagado es 162,9 / 250 = 0,6516.

Si todo se hubiera podido comprar al mejor precio, habría costado 250 por 0,64 = 160. La diferencia, 2,9, es el deslizamiento. Se lee así: el precio anunciado era 0,64, pero la cantidad grande obligó a pagar 0,6516 de promedio. En un mercado delgado ese efecto puede ser mayor que el spread mismo, y por eso se dice que el spread cotizado subestima el costo de las operaciones grandes.

```python
asks = [(0.64, 100), (0.65, 80), (0.67, 120), (0.70, 200)]
need, cost = 250, 0.0
for p, q in asks:
    t = min(q, need); cost += p * t; need -= t
    if need == 0: break
print(round(cost, 2), round(cost / 250, 4), round(cost - 0.64 * 250, 2))
```

### Ejemplo 3: puntuar pronósticos con Brier y logaritmo

Cuatro pronósticos ficticios dan 0,9, 0,6, 0,2 y 0,7. Los resultados fueron 1, 1, 0 y 0. Para cada evento se calcula el cuadrado de la diferencia: (0,9 − 1)² = 0,01; (0,6 − 1)² = 0,16; (0,2 − 0)² = 0,04; (0,7 − 0)² = 0,49. El promedio es (0,01 + 0,16 + 0,04 + 0,49) / 4 = 0,175. Quien dijera siempre 0,5 obtendría 0,25, así que estos pronósticos son mejores que la ignorancia total.

Con la puntuación logarítmica, el castigo de cada evento es menos el logaritmo natural de la probabilidad que se dio al resultado que ocurrió. Salen 0,1054, 0,5108, 0,2231 y 1,2040, con promedio 0,5108. La referencia de decir siempre 0,5 es 0,6931, y de nuevo se queda por encima.

Observa dónde está el daño. El último pronóstico, 0,7 para algo que no ocurrió, aporta el 70 % de la suma del Brier y cerca del 60 % de la logarítmica. Una sola confianza fallida pesa mucho, y esa es la gracia de la regla. Cuatro datos son muy pocos para sacar conclusiones, así que el ejemplo ilustra el cálculo, no la calidad de nadie.

```python
from math import log
f, o = [0.9, 0.6, 0.2, 0.7], [1, 1, 0, 0]
print(sum((a - b) ** 2 for a, b in zip(f, o)) / 4)
print(sum(-log(a if b else 1 - a) for a, b in zip(f, o)) / 4)
```

### Ejemplo 4: un creador de mercado automático con pérdida acotada

Una regla muy estudiada para creadores automáticos usa una función de costo C(q1, q2) = b por el logaritmo natural de (e elevado a q1/b más e elevado a q2/b), donde q1 y q2 son las cantidades vendidas de cada resultado y b es un parámetro de liquidez. El precio del primer resultado es e elevado a q1/b dividido por esa misma suma. Quien compra paga la diferencia de costo antes y después.

Con b = 100 y sin ventas, C vale 100 por ln 2, es decir, 69,31, y el precio inicial es 0,5. Alguien compra 50 contratos del primer resultado. El costo nuevo es 97,41, así que paga 97,41 − 69,31 = 28,09, un promedio de 0,5619 por contrato. El precio pasa a 0,6225. Si después alguien compra otros 100, paga 72,73 y el precio sube a 0,8176. Cada compra encarece la siguiente, y esa subida es lo que sustituye a un libro de órdenes.

La pérdida máxima del creador es b por ln 2, unos 69,31. Es el precio de garantizar que siempre habrá cotización. Con un b mayor, el mercado mueve menos el precio ante una compra, y el creador arriesga más. Con un b menor, el precio salta fácilmente, y el creador arriesga menos. Es un ejemplo claro de la relación entre liquidez, costo y riesgo.

```python
from math import log, exp
b = 100
C = lambda q1, q2: b * log(exp(q1 / b) + exp(q2 / b))
p = lambda q1, q2: exp(q1 / b) / (exp(q1 / b) + exp(q2 / b))
print(round(C(0, 0), 2), round(C(50, 0) - C(0, 0), 2), round(p(50, 0), 4))
print(round(C(150, 0) - C(50, 0), 2), round(p(150, 0), 4))
```

### Ejemplo 5: por qué el spread cubre información

Un creador cotiza compra a 0,48 y venta a 0,52 en un evento que cree de 50 %. La mitad del spread es 0,02. Supón que una fracción π = 0,10 de quienes llegan ya conoce el desenlace.

Con un cliente sin información, el creador espera ganar 0,02 por operación: si le compran a 0,52 un contrato que vale 0,5 de media, gana 0,02, y si le venden a 0,48 también. Con un cliente informado, el creador pierde 0,48: si el evento va a ocurrir, el informado compra a 0,52 algo que vale 1, y el creador pierde 0,48; si no va a ocurrir, el informado vende a 0,48 algo que vale 0, y la pérdida es la misma. La ganancia esperada por operación es 0,9 por 0,02 menos 0,1 por 0,48 = 0,018 − 0,048 = −0,030. El creador pierde en promedio.

Para estar en equilibrio, la mitad del spread s debe cumplir (1 − π) por s = π por (0,5 − s), de donde s = 0,5 por π. Con π = 0,10 sale s = 0,05, es decir, cotizar 0,45 y 0,55. Con π = 0,04 bastaría 0,02. El mensaje es que el spread no es un adorno: crece con la proporción de información privada. El ejemplo supone que los clientes informados son una fracción fija y que el creador conoce π; en la vida real ninguna de las dos cosas está garantizada.

```python
pi, s = 0.10, 0.02
print(round((1 - pi) * s - pi * (0.5 - s), 3))
print(0.5 * pi, round((1 - pi) * 0.05 - pi * (0.5 - 0.05), 3))
```

## Errores frecuentes y malentendidos

El primer malentendido es creer que el precio es la probabilidad, sin matices. Ya se vio que es una lectura que exige supuestos y que, con spread, la probabilidad queda en un rango. Quien la ignora tiende a leer un 0,62 como una certeza sobre 62 %, cuando la verdad es más modesta.

El segundo error es olvidar la liquidez. Un precio que sale de tres operaciones en una semana no tiene el mismo valor informativo que uno que sale de miles. Antes de interpretar un número conviene preguntar cuánto se negoció, entre cuántas personas y con qué distancia entre compra y venta.

El tercero es confundir una decisión de diseño con un hecho del mundo. Que un contrato se resuelva como «sí» significa que se cumplió el texto, no necesariamente que ocurrió lo que la gente imaginaba. Dos personas pueden discrepar legítimamente sobre si un evento «contó» y tener razón ambas desde su lectura.

El cuarto error es pensar que un mercado siempre agrega bien. Funciona mejor con participantes diversos, incentivos para corregirse y poca capacidad de influir en el resultado. Si todos leen las mismas noticias y comparten el mismo sesgo, el mercado repite el sesgo con más seguridad aparente.

El quinto es ver manipulación en cualquier movimiento brusco. Un salto del precio puede ser información verdadera. Para hablar de manipulación hace falta mostrar una intención o un patrón, y descartar explicaciones inocentes. Lo contrario, negar toda posibilidad de manipulación, es igual de ingenuo.

El sexto es mezclar legalidad con calidad informativa. Que algo esté permitido o prohibido en un lugar no dice nada sobre si sus precios son buenos pronósticos. Y que sus precios sean buenos no dice nada sobre si está permitido. Son preguntas distintas con herramientas distintas.

El séptimo es evaluar un pronóstico por un solo resultado. Decir 0,8 y que no ocurra no prueba que el pronóstico fuera malo, porque lo esperable es que ocurra el 80 % de las veces. Se evalúa con muchos casos, y con reglas de puntuación, no con anécdotas.

El octavo es olvidar los costos. Comisiones, spread y el valor del dinero en el tiempo desplazan el precio respecto de la creencia. Quien calcula una «ganancia esperada» sin descontarlos se engaña con números exactos pero irreales.

El noveno es creer que la inteligencia artificial o la computación resuelven el azar. Ninguna técnica predice sorteos genuinamente aleatorios. En un mercado de eventos reales sí puede haber información que ayude a pronosticar, pero eso es distinto de adivinar un resultado puramente aleatorio, que ningún sistema puede anticipar.

El décimo es tomar este bloque como una guía para operar. No lo es. Es un conjunto de herramientas para analizar mercados como objetos de estudio, con datos sintéticos, y no contiene recomendaciones de compra, venta ni apuesta.

## Glosario bilingüe

- **Contrato de evento** (*event contract*): acuerdo cuyo pago depende de si un evento ocurre.
- **Contrato binario** (*binary contract*): contrato que paga 1 si el evento ocurre y 0 si no.
- **Probabilidad implícita** (*implied probability*): probabilidad que se deduce del precio, bajo ciertos supuestos.
- **Libro de órdenes** (*order book*): lista de compras y ventas pendientes con sus precios y cantidades.
- **Orden límite** (*limit order*): orden que fija el precio máximo de compra o mínimo de venta.
- **Mejor compra** (*best bid*) y **mejor venta** (*best ask*): el precio de compra más alto y el de venta más bajo del libro.
- **Spread** (*bid-ask spread*): diferencia entre la mejor venta y la mejor compra.
- **Liquidez** (*liquidity*): facilidad para operar una cantidad sin mover mucho el precio.
- **Profundidad** (*depth*): cantidad disponible en el libro a precios cercanos al central.
- **Deslizamiento** (*slippage*): diferencia entre el precio esperado y el realmente pagado al ejecutar una orden.
- **Creador de mercado** (*market maker*): participante que cotiza compra y venta a la vez.
- **Selección adversa** (*adverse selection*): sesgo hacia contrapartes mejor informadas que el que cotiza.
- **Información privada** (*private information*): lo que sabe una persona y no está reflejado aún en el precio.
- **Agregación de información** (*information aggregation*): proceso por el que muchas creencias se resumen en un precio.
- **Regla de puntuación** (*scoring rule*): fórmula que califica un pronóstico probabilístico al conocerse el resultado.
- **Puntuación de Brier** (*Brier score*): promedio de las diferencias al cuadrado entre pronóstico y resultado.
- **Calibración** (*calibration*): coincidencia entre probabilidades dadas y frecuencias observadas.
- **Resolución** (*resolution*): procedimiento que decide el pago final de un contrato.
- **Mercado incompleto** (*incomplete market*): mercado sin contratos para todos los estados relevantes del mundo.
- **Manipulación** (*manipulation*): operar para distorsionar el precio con un fin distinto de expresar una creencia.
- **Jurisdicción** (*jurisdiction*): territorio y autoridad cuyas normas se aplican a una actividad.

## Al terminar podrás

Al cerrar el bloque deberías poder explicar con tus palabras qué es un contrato binario y qué lo hace claro o ambiguo. Podrás reescribir una frase vaga como un criterio verificable, con fuente, fecha y tratamiento de los casos raros.

Sabrás pasar de un precio a una probabilidad implícita y, sobre todo, sabrás decir cuándo esa lectura es débil: con spread ancho, poca liquidez, comisiones o aversión al riesgo. Podrás calcular un precio medio, un spread y un deslizamiento sobre un libro sintético.

Podrás programar un libro de órdenes sencillo, simular un creador automático con pérdida acotada y observar cómo cambia el precio al comprar. Podrás calcular puntuaciones de Brier y logarítmicas y leer una tabla de calibración por tramos.

Podrás razonar sobre selección adversa con un ejemplo numérico y explicar por qué el spread crece con la información privada. Podrás distinguir, ante un caso concreto, manipulación de información legítima y proponer defensas de diseño.

Por último, podrás leer con método una norma sobre estos mercados, separando lo que dice el texto de lo que se comenta sobre él, y declarar con honestidad que la vigencia y la jurisdicción deben verificarse en fuente primaria.

## El hilo entre las clases

Las veinticinco clases cuentan una sola historia, que avanza en cinco movimientos.

El primer movimiento es el objeto: contratos de eventos y su resolución. Sin saber qué se compra, nada de lo demás tiene sentido. Aquí se aprende que un contrato es un texto, y que la claridad del texto determina cuántas disputas habrá.

El segundo movimiento es el precio: probabilidades implícitas, libro de órdenes, liquidez y spread. Aquí el contrato se pone en un mercado y empieza a tener un número. Se aprende a leerlo y a desconfiar de él con criterio.

El tercer movimiento es quien pone los precios: creadores de mercado, versión automática y selección adversa. Aquí se entiende por qué existe el spread y qué riesgos corre quien lo cobra. Es el movimiento donde entra con más fuerza la teoría de juegos del bloque B64.

El cuarto movimiento es la calidad: agregación, sesgos, calibración, reglas de puntuación y comparación con encuestas y expertos. Aquí la pregunta cambia de «cómo se forma el precio» a «cuánto vale el precio como pronóstico». Es la parte más estadística del bloque.

El quinto movimiento es el entorno: manipulación, integridad, resolución disputada, regulación, jurisdicción y mercados incompletos. Aquí el mercado deja de ser un objeto aislado y se coloca en un mundo con intereses, reglas y límites.

Los movimientos se apoyan entre sí. La claridad del contrato afecta a la liquidez, porque nadie quiere negociar algo ambiguo. La liquidez afecta a la manipulación, porque un mercado delgado se empuja con poco. La manipulación afecta a la calidad, porque un precio torcido no agrega nada. Y la regulación afecta a quién participa, lo cual cambia la información disponible. Entender esa cadena es más valioso que memorizar cada definición.

## Debates abiertos y límites

El primer debate es si los mercados de predicción superan a otros métodos. La respuesta honesta es que depende del tipo de evento, del número de participantes y de cómo se mida. Hay contextos donde el mercado se muestra competitivo y otros donde no aporta ventaja. Afirmar una superioridad general sería más de lo que el estado del conocimiento permite, y las comparaciones concretas deben consultarse en fuentes primarias.

El segundo es si el precio refleja creencias o preferencias. Quien se cubre de un riesgo paga por protección, no por apostar a un resultado. Separar ambos efectos es difícil, y por eso muchas lecturas de «probabilidad» son aproximaciones.

El tercero es el problema de la influencia. Si el precio puede cambiar decisiones reales, como qué se publica o cómo se actúa, entonces el mercado deja de ser un observador y pasa a ser parte del sistema que quiere predecir. Eso complica la interpretación y abre preguntas éticas sobre qué eventos deben admitirse.

El cuarto es el límite ético y legal sobre qué eventos son aceptables. Hay eventos cuyo contrato crearía incentivos perversos, como los que premian dañar a una persona. Dónde está la frontera es una discusión social y jurídica, y varía entre sociedades. Esta guía no toma partido sobre listas concretas; enseña a formular la pregunta.

El quinto es el de los datos. Casi todo lo que se sabe sobre calibración viene de mercados concretos con participantes concretos. Extrapolar a otros contextos es arriesgado. Cualquier cifra que oigas sobre «el acierto de los mercados» merece la pregunta: ¿qué eventos, qué periodo, qué métrica y quién la calculó?

Por último, un límite del propio bloque. Los ejemplos son sintéticos y las clases están por desarrollar. Un mercado real tiene fricciones, comportamientos y sorpresas que ningún libro de laboratorio recoge. Lo que aprendes aquí es un conjunto de preguntas y de herramientas, no un manual de funcionamiento de ninguna plataforma.

## Cómo estudiar el bloque

Empieza por los contratos, no por las fórmulas. Toma cinco frases cualesquiera sobre el futuro y conviértelas en criterios verificables. Notarás que la mitad cuesta mucho, y esa dificultad es parte del aprendizaje.

Después trabaja el libro de órdenes con papel. Dibuja una columna de compras y otra de ventas, inventa cantidades y ejecuta a mano una compra grande. Cuando lo tengas claro, escríbelo en unas diez líneas de código y comprueba que coinciden las cifras.

Estudia el spread y la selección adversa juntos. Repite el ejemplo del creador con otros valores de la fracción informada y observa cómo se mueve el spread de equilibrio. Una tabla de cinco filas basta para ver el patrón.

Para la parte de calidad, inventa series pequeñas de pronósticos y resultados, y calcula Brier y logaritmo. Luego agrúpalas por tramos y arma una tabla de calibración. Si los resultados te parecen sorprendentes, comprueba antes de concluir que con pocos datos casi cualquier cosa puede pasar.

Para la parte jurídica, practica el método, no el dato. Elige una norma de cualquier lugar, localiza el texto, subraya las definiciones y escribe en dos columnas qué dice el texto y qué se comenta de él. No saques conclusiones sobre vigencia sin consultar la fuente actual.

Deja un día de descanso entre fases. Repasa los errores frecuentes de este documento antes de cada autoevaluación, y explica en voz alta un concepto por día, como si se lo contaras a una persona que no sabe nada del tema. Si no puedes, todavía no lo entiendes del todo, y eso es información útil, no un fracaso.

## Para dar el bloque por cerrado

Puedes darlo por cerrado cuando cumplas, con honestidad, estos puntos. Sabes redactar un contrato binario verificable y detectar la ambigüedad en uno ajeno. Sabes leer un libro de órdenes y calcular spread, precio medio y deslizamiento. Sabes explicar por qué la probabilidad implícita es un rango y cuándo es una mala aproximación.

Sabes calcular una regla de puntuación y una tabla de calibración con datos sintéticos. Sabes explicar, con un ejemplo numérico, por qué un creador de mercado necesita un spread y cómo crece con la información privada. Sabes describir un caso de manipulación y proponer una defensa de diseño.

Sabes leer una norma con método y marcar qué debe verificarse en fuente primaria. Has completado la autoevaluación del bloque sin consultar las respuestas, y has corregido los fallos explicando su causa. Y, por último, sabes decir con claridad qué no sabes: qué clases siguen pendientes y qué conclusiones del bloque no se sostienen sin datos reales y revisión externa.

Esta lista es una guía personal. El bloque no queda declarado «completo» por un cierre propio: la revisión humana independiente sigue pendiente, y las clases son fichas por desarrollar.

## Referencias

- Wolfers, J. y Zitzewitz, E., «Prediction Markets», artículo de divulgación académica sobre mercados de predicción, publicado en *Journal of Economic Perspectives*. Consulta en línea no verificada de los detalles de edición.
- Hanson, R., trabajos sobre la regla de puntuación logarítmica de mercado como mecanismo de creación automática de mercados. Consulta en línea no verificada de la referencia exacta.
- Brier, G. W., artículo original sobre la verificación de pronósticos expresados en probabilidades, en *Monthly Weather Review*. Consulta en línea no verificada del año y las páginas.
- Akerlof, G., «The Market for Lemons», artículo clásico sobre información asimétrica y calidad. Consulta en línea no verificada de los datos de edición.
- Tetlock, P. y Gardner, D., *Superforecasting*, libro divulgativo sobre pronóstico probabilístico. Consulta en línea no verificada de la edición.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B59 eSports y virtuales](../B59/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B61 Matemática de operadores →](../B61/README.md)**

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
