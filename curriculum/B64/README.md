<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 64 — Teoría de juegos

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1177 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1177-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B63 Gestión de riesgo institucional](../B63/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B65 Empresas y proveedores →](../B65/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 64 — Teoría de juegos](../../assets/diagramas/bloques/B64.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

La teoría de juegos estudia situaciones en las que varias personas toman decisiones y el resultado de cada una depende también de lo que hagan las demás. Esa es la idea entera. Un conductor que elige ruta, una empresa que fija un precio, dos vecinos que deciden si pagan entre los dos un muro, un equipo que reparte tareas: en todos ellos, lo mejor que puedo hacer depende de lo que espero que hagas tú, y lo mejor que puedes hacer tú depende de lo que esperas que haga yo.

Hasta ahora, en el programa, quien decide estaba casi siempre solo frente al azar. En [B34](../B34/README.md) se aprendió a elegir entre opciones inciertas comparando utilidades esperadas, y en [B17](../B17/README.md) se aprendió a actualizar probabilidades cuando llega información nueva. Aquí cambia una cosa importante: el «azar» ya no es una moneda que no tiene intenciones, sino otra persona que también piensa, también tiene objetivos y también intenta anticiparse. Eso complica el problema de una forma muy interesante.

La palabra «juego» puede confundir. En este bloque un juego no es una diversión ni, desde luego, un juego de apuestas. Es un modelo: una lista de jugadores, una lista de acciones posibles para cada uno, una regla que dice qué se obtiene según lo que todos elijan, y una descripción de lo que cada uno sabe en cada momento. Con esas cuatro piezas se puede hablar con precisión de conflicto, de coordinación, de confianza, de negociación y de diseño de reglas. Este programa es de aprendizaje e investigación; nada de lo que aquí se explica es una recomendación para apostar, ni un método para ganar a nadie en un juego de azar.

El bloque recorre el camino habitual de la materia. Primero se aprende a describir un juego (estrategias, pagos, formas de escribirlo). Luego se estudian las ideas de solución: eliminar lo que nunca conviene (dominancia), buscar situaciones en las que nadie quiere cambiar (equilibrio de Nash), asegurarse lo mejor en el peor caso (minimax). Después se añade el tiempo, con juegos que se repiten y juegos que se juegan por turnos. Más tarde se añade la información: qué pasa cuando no sé quién eres o qué valoras tú (juegos bayesianos, señalización). Finalmente se da la vuelta al problema y se pregunta cómo diseñar las reglas para que la gente, persiguiendo su propio interés, produzca un resultado razonable (mecanismos, subastas). El bloque cierra con dos miradas críticas: los juegos evolutivos, que sustituyen el cálculo por la selección, y los límites de la racionalidad, que preguntan si las personas reales juegan como dice la teoría.

Una advertencia sobre el estado del trabajo. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento es una guía de estudio que explica con calma lo que se estudiará, cómo se conecta y cómo se sabe que se ha aprendido. Los números que aparecen en los ejemplos son sintéticos, inventados para enseñar, y se han comprobado ejecutando código. Ningún fragmento debe leerse como una clase terminada ni revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

La justificación del bloque es breve y exacta: la teoría de juegos requiere matemática de información imperfecta, repetición y mecanismos. Cada una de esas tres palabras necesita algo de lo anterior.

La información imperfecta e incompleta exige razonar con probabilidades condicionadas. Cuando no sé si mi rival es de un tipo o de otro, tengo una creencia sobre ello, y esa creencia se actualiza al ver lo que hace. Eso es la regla de Bayes que se estudió en [B17](../B17/README.md). Sin ella, los juegos bayesianos y la señalización serían una lista de fórmulas sin sentido. Por eso este bloque no puede estar antes.

La elección entre resultados exige una noción de utilidad. Un «pago» en un juego es un número que resume cuánto le importa a un jugador un resultado, y que permite comparar loterías de resultados. Esa idea, con sus ventajas y sus límites, se trabajó en [B34](../B34/README.md). Si no se entiende por qué un jugador maximiza una utilidad esperada, las estrategias mixtas parecerán un truco extraño, y no lo son.

La repetición exige manejar sumas que continúan en el tiempo, con valores que se descuentan. Aunque aquí bastará un cálculo sencillo con series geométricas, es la misma lógica de «valor presente» que aparece cuando se compara un pago hoy con pagos futuros.

Y los mecanismos exigen algo más sutil: pensar al revés. En lugar de preguntar «qué hará la gente dada esta regla», se pregunta «qué regla hace que la gente haga algo deseable». Esa inversión es un hábito mental que se gana después de dominar el análisis directo.

El bloque, además, no es una isla. Quien haya estudiado decisiones sabrá que un decisor aislado puede ser «racional» sin mirar a nadie más. Aquí aprenderá que, cuando hay varios, la racionalidad individual no garantiza un buen resultado colectivo. Esa es la lección moral del dilema del prisionero y atraviesa toda la ruta posterior: los incentivos importan tanto como las intenciones.

Por último, hay una razón de higiene intelectual. La teoría de juegos se cita mucho y se aplica mal con la misma frecuencia. Conviene aprenderla con sus supuestos a la vista, para saber cuándo un modelo ilumina y cuándo solo adorna una opinión. Ese cuidado pertenece a un programa de aprendizaje e investigación, no a una guía de trucos.

## Antes de empezar

Necesitas tres cosas, y ninguna es difícil.

La primera es soltura con probabilidades y valores esperados. Si lanzas una moneda justa y ganas 10 si sale cara y pierdes 4 si sale cruz, deberías poder decir que el valor esperado es 3 sin dudar. Si te falla, repasa [B17](../B17/README.md) y [B34](../B34/README.md).

La segunda es cierta comodidad con tablas y con álgebra de primer curso. Casi todo el bloque se apoya en matrices pequeñas, de dos filas por dos columnas, y en ecuaciones de primer grado con una incógnita. No hace falta nada más avanzado para entender las ideas centrales. Las demostraciones de existencia, que sí usan matemática más fina, se presentan como intuición y se remite a las fuentes.

La tercera es una actitud: disposición a ponerse en la piel del otro jugador. Casi todos los errores de principiante en teoría de juegos vienen de analizar el juego solo desde el punto de vista propio. La pregunta clave, que se repetirá muchas veces, es «¿y si yo fuera él, qué haría?».

Una nota sobre las cifras. Todos los pagos son números inventados para enseñar. No representan dinero real de nadie ni ninguna cifra de ningún mercado. En el código se usa el módulo de fracciones exactas de Python para evitar errores de redondeo, porque en este bloque un resultado como «exactamente un medio» importa más que «0,4999999».

Una nota sobre la notación. Los jugadores se llaman A y B (a veces 1 y 2). Una estrategia es un plan completo de acción. Un perfil de estrategias es la lista de lo que elige cada jugador a la vez. Un pago es el número que recibe un jugador en un perfil. Cada símbolo se explica la primera vez que aparece y el glosario del final recoge los términos con su equivalente en inglés, útil para leer las fuentes originales.

Un último consejo: dibuja. En teoría de juegos casi todo se entiende mejor con una tabla o con un árbol. Si una explicación te parece abstracta, pásala a una matriz con cuatro casillas y verás cómo se aclara.

## Mapa del bloque

El bloque tiene 29 clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que presentan las ideas esenciales: estrategias, pagos, dominancia, Nash, minimax, juegos repetidos, información incompleta, juegos bayesianos, mecanismos y cooperación. La segunda, llamada profundización y transferencia, reúne diecinueve clases que precisan y amplían: formas de representar un juego, estrategias mixtas, juegos de suma cero y su teorema, existencia del equilibrio, ejemplos clásicos, inducción hacia atrás, señalización, subastas, juegos evolutivos, límites de racionalidad y evaluación ética de experimentos.

El diagrama siguiente muestra cómo se apoyan las ideas. Una flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  ES[Estrategias] --> PA[Pagos]
  PA --> DO[Dominancia]
  DO --> NA[Nash]
  PA --> MM[Minimax]
  NA --> MX[Estrategias mixtas]
  MM --> MX
  MX --> EX[Existencia del equilibrio]
  NA --> CO[Coordinación y dilema]
  NA --> RE[Juegos repetidos]
  CO --> RE
  RE --> CP[Cooperación]
  FN[Forma normal y extensiva] --> IA[Inducción hacia atrás]
  IA --> SP[Perfecto en subjuegos]
  SP --> RE
  PA --> IN[Información incompleta]
  IN --> BA[Juegos bayesianos]
  BA --> SE[Señalización]
  BA --> ME[Mecanismos]
  ME --> SU[Subastas]
  NA --> EV[Juegos evolutivos]
  NA --> LR[Límites de racionalidad]
  EV --> LR
  LR --> ET[Experimentos y ética]
```

Léelo de arriba abajo. Del tronco común (estrategias, pagos) salen cuatro ramas. La primera busca soluciones estáticas: dominancia, Nash, minimax y estrategias mixtas. La segunda añade el tiempo: forma extensiva, inducción hacia atrás, juegos repetidos y cooperación. La tercera añade la información: juegos bayesianos, señalización y mecanismos. La cuarta mira el comportamiento: juegos evolutivos, límites de racionalidad y evaluación ética.

La primera figura muestra el juego más famoso de toda la materia, el dilema del prisionero, escrito en forma normal, es decir, como una tabla. Sirve de puerta de entrada porque en una sola imagen caben las estrategias de cada jugador, los pagos, las mejores respuestas y el equilibrio.

![Matriz de pagos del dilema del prisionero con mejores respuestas subrayadas y el equilibrio de Nash resaltado](../../assets/diagrams/B64/01-matriz-dilema-del-prisionero.svg)

En la figura, las filas son las opciones del jugador A y las columnas las del jugador B. En cada casilla el primer número es lo que recibe A y el segundo lo que recibe B. Los números subrayados marcan, en cada columna, cuál es la mejor fila para A, y en cada fila, cuál es la mejor columna para B. La casilla donde ambos números están subrayados es un equilibrio de Nash. Fíjate en la paradoja: esa casilla da 1 a cada uno, mientras que la casilla de arriba a la izquierda daría 3 a cada uno. Volveremos sobre esto con detalle.

La segunda figura explica el teorema minimax en el caso más pequeño posible, un juego de suma cero de dos por dos.

![Dos rectas que cruzan en p igual a 0,6 mostrando la mejor garantía de A y el valor del juego](../../assets/diagrams/B64/02-minimax-suma-cero.svg)

Aquí el eje horizontal es la probabilidad con que A juega su primera fila. Cada recta muestra lo que A esperaría ganar si el rival eligiera fijo una de las dos columnas. Como el rival puede elegir la peor para A, lo único seguro es la recta más baja de las dos. El punto más alto de esa «frontera inferior» es el cruce, y allí se ve el valor del juego. La figura explica en un vistazo por qué en juegos de suma cero aparece la aleatorización: el mejor plan puede ser jugar la fila uno el sesenta por ciento de las veces.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B64-C01 — Estrategias](B64-C01.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C02 — Pagos](B64-C02.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C03 — Dominancia](B64-C03.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C04 — Nash](B64-C04.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C05 — Minimax](B64-C05.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C06 — Juegos repetidos](B64-C06.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C07 — Información incompleta](B64-C07.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C08 — Juegos bayesianos](B64-C08.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C09 — Mecanismos](B64-C09.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C10 — Cooperación](B64-C10.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C11 — Forma normal y extensiva](B64-C11.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C12 — Estrategias puras y mixtas](B64-C12.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C13 — Eliminación de dominadas](B64-C13.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C14 — Juegos de suma cero](B64-C14.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C15 — Teorema minimax](B64-C15.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C16 — Existencia de equilibrio de Nash](B64-C16.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C17 — Juegos de coordinación](B64-C17.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C18 — Dilema del prisionero](B64-C18.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C19 — Equilibrios correlacionados](B64-C19.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C20 — Inducción hacia atrás](B64-C20.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C21 — Equilibrio perfecto en subjuegos](B64-C21.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C22 — Juegos bayesianos y tipos](B64-C22.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C23 — Señalización e información asimétrica](B64-C23.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C24 — Juegos repetidos y cooperación](B64-C24.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C25 — Diseño de mecanismos](B64-C25.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C26 — Subastas y compatibilidad de incentivos](B64-C26.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C27 — Juegos evolutivos](B64-C27.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C28 — Límites de racionalidad](B64-C28.md) | 📝 ficha (por desarrollar) | B17, B34 |
| [B64-C29 — Experimentos sintéticos y evaluación ética](B64-C29.md) | 📝 ficha (por desarrollar) | B17, B34 |
<!-- clases:fin -->

## Clase por clase

Cada descripción responde a la misma lista de preguntas: qué cuestión resuelve la clase, cuál es su idea central, un ejemplo breve, qué suele costar y con qué otras clases se conecta. Recuerda que todas las clases de este bloque son fichas por desarrollar; lo que sigue describe lo que se estudia, no una clase ya escrita. Conviene seguir la secuencia de la tabla y no el número del identificador, porque la numeración heredada del programa avanza de dos en dos en el núcleo y de uno en uno en la profundización.

### B64-C01 — Estrategias

La pregunta es qué significa «elegir» cuando el resultado depende de otros. Una estrategia es un plan completo que dice qué hará un jugador en cada situación en la que pueda encontrarse. En un juego de una sola jugada, una estrategia es simplemente una acción. En un juego de varios turnos, es un manual que no deja ninguna decisión sin cubrir, incluso las que nunca se alcanzarán.

Un ejemplo breve: dos socios deciden por separado si ponen esfuerzo o se relajan. Cada uno tiene dos estrategias, «esforzarse» y «relajarse», y hay cuatro combinaciones posibles. Lo que suele costar es distinguir estrategia de resultado. Una estrategia es lo que yo controlo; un resultado depende de todos. También cuesta aceptar que una estrategia incluye acciones que quizá nunca se ejecuten.

La clase conecta con Pagos, que da valor a cada combinación, y con Forma normal y extensiva, que enseña a escribirlas de dos maneras distintas.

### B64-C02 — Pagos

La pregunta es cómo se mide lo que cada jugador obtiene. Un pago es un número que resume cuánto vale un resultado para un jugador. No tiene por qué ser dinero: puede ser tiempo ahorrado, reputación o satisfacción. Lo esencial es que ordena los resultados según la preferencia del jugador y, si hay azar, permite calcular valores esperados, tal como se estudió en [B34](../B34/README.md).

Un ejemplo: si A prefiere cooperar con B antes que ir solo, y ir solo antes que ser traicionado, basta con asignar 3, 2 y 0 a esos resultados. Cualquier otro trío ordenado igual cuenta la misma historia cuando no hay azar. Lo que suele costar es entender que los pagos de distintos jugadores no son comparables sin cuidado: que A obtenga 3 y B obtenga 5 no significa que B esté «más contento».

Conecta con Estrategias, que forma las casillas de la tabla, y con Dominancia, que compara pagos dentro de una columna o una fila.

### B64-C03 — Dominancia

La pregunta es si hay opciones que nunca conviene elegir. Una estrategia está dominada si existe otra que da un pago mayor en cada caso posible, con independencia de lo que haga el rival. Si una estrategia es mejor sin importar lo que el otro haga, se llama dominante.

Un ejemplo: en el dilema del prisionero de la figura, delatar da más que cooperar tanto si el otro coopera (5 frente a 3) como si delata (1 frente a 0). No hace falta adivinar nada del rival: delatar domina. Lo que suele costar es confundir «dominante» con «lo mejor en promedio». La dominancia pide superioridad caso por caso, no en media.

La clase conecta con Eliminación de dominadas, que la aplica una y otra vez, y con Nash, porque un perfil de estrategias dominantes siempre es un equilibrio.

### B64-C04 — Nash

La pregunta es qué situaciones son estables, en el sentido de que nadie quiere cambiar por su cuenta. Un equilibrio de Nash es un perfil de estrategias en el que cada jugador está dando su mejor respuesta a lo que hacen los demás. Si todos juegan según el perfil, ninguno gana desviándose solo.

Un ejemplo: dos conductores llegan a un cruce y cada uno elige izquierda o derecha. Si ambos eligen la misma convención, nadie se choca y nadie quiere cambiar. Hay dos equilibrios, y eso ya avisa de algo: el equilibrio no dice cuál se jugará. Lo que suele costar es creer que un equilibrio es «lo mejor»; solo es «lo estable». También cuesta ver que depende de desviaciones individuales, no de acuerdos entre varios.

Conecta con Dominancia y Minimax como caminos hacia él, con Estrategias puras y mixtas, que amplía el menú, y con Existencia de equilibrio de Nash.

### B64-C05 — Minimax

La pregunta es qué puedo asegurarme si el otro jugador quisiera hacerme el mayor daño posible. El criterio maximin elige la acción cuyo peor resultado es el mejor de los peores. Es la actitud de quien se protege. Su espejo, el minimax, es lo que haría el rival al intentar limitar mi ganancia.

Un ejemplo: con una tabla de ganancias de A donde la fila uno da 3 o −1 y la fila dos da −2 o 4, el peor resultado de la fila uno es −1 y el de la fila dos es −2. El maximin con acciones puras es −1. Veremos que mezclando se puede asegurar más. Lo que suele costar es pensar que minimax significa pesimismo general; en realidad es exacto cuando el rival tiene intereses totalmente opuestos.

Conecta con Juegos de suma cero y con Teorema minimax, que dice cuándo las dos cantidades coinciden.

### B64-C06 — Juegos repetidos

La pregunta es qué cambia cuando el mismo juego se juega muchas veces. La respuesta sorprendente es que cambia casi todo: la sombra del futuro permite recompensar y castigar. Una estrategia ahora incluye reglas como «coopero mientras tú cooperes».

Un ejemplo: en el dilema del prisionero de una sola jugada, delatar es dominante. Si el juego se repite sin fecha de fin conocida y los jugadores valoran el futuro lo bastante, cooperar puede sostenerse porque romper la cooperación se paga con castigo. Lo que suele costar es el papel del factor de descuento, el número entre cero y uno que mide cuánto pesa el mañana. También cuesta distinguir repetición finita de infinita.

Conecta con Dilema del prisionero, que es su ejemplo estrella, y con Cooperación y con Juegos repetidos y cooperación, que lo profundizan.

### B64-C07 — Información incompleta

La pregunta es qué pasa cuando no conozco algo esencial del juego, como los pagos de mi rival. En un juego de información incompleta, cada jugador tiene un «tipo», una característica privada que afecta a sus pagos, y los demás solo tienen creencias sobre ese tipo.

Un ejemplo: yo vendo un objeto y no sé cuánto vale para ti; tú sabes cuánto lo valoras, y yo solo tengo una distribución de probabilidad sobre eso. Lo que suele costar es separar «no sé qué hizo» (información imperfecta) de «no sé qué quiere» (información incompleta). Son problemas distintos.

Conecta con Juegos bayesianos, que formaliza la idea, con probabilidad condicional de [B17](../B17/README.md), y con Señalización, donde las acciones revelan el tipo.

### B64-C08 — Juegos bayesianos

La pregunta es cómo se razona y se juega cuando hay tipos privados. Un juego bayesiano añade al juego una distribución de probabilidad sobre los tipos y define estrategias que dependen del tipo propio. Un jugador elige qué hacer para cada tipo que podría tener. El equilibrio bayesiano exige que, dadas las creencias, cada tipo juegue su mejor respuesta.

Un ejemplo: dos empresas deciden si invertir y cada una sabe si su coste es alto o bajo, pero solo conoce la probabilidad del coste de la otra. La estrategia de cada una es una regla del tipo «invierto si mi coste es bajo». Lo que suele costar es que una estrategia es una función del tipo, no una acción suelta. Conecta con Información incompleta y con Juegos bayesianos y tipos, que desarrolla la maquinaria.

### B64-C09 — Mecanismos

La pregunta es cómo diseñar reglas de un juego para obtener un resultado deseado cuando los participantes tienen información privada. Se llama diseño de mecanismos y funciona al revés que el análisis: se parte del objetivo y se busca la regla.

Un ejemplo: repartir un bien entre varias personas que lo valoran distinto sin saber cuánto. Una regla bien diseñada hace que decir la verdad sea lo más conveniente. Lo que suele costar es el cambio de punto de vista: el diseñador ya no es un jugador, es quien escribe las reglas. Conecta con Juegos bayesianos, que dan el marco, con Subastas y compatibilidad de incentivos, que es su ejemplo estrella, y con Diseño de mecanismos, que lo trabaja a fondo.

### B64-C10 — Cooperación

La pregunta es cómo puede surgir la colaboración entre agentes que persiguen su propio interés. La teoría ofrece varias respuestas: la repetición, la reputación, los castigos creíbles, los contratos y las normas. Ninguna es mágica; cada una tiene condiciones.

Un ejemplo: dos comerciantes del mismo mercado que se encontrarán a diario cuidan su palabra, porque una mala jugada hoy les cuesta clientes mañana. Lo que suele costar es no asumir que la cooperación es «natural» o «imposible»: depende de la estructura del juego. Conecta con Juegos repetidos, con Dilema del prisionero y con Juegos evolutivos, donde la cooperación aparece sin cálculo racional.

### B64-C11 — Forma normal y extensiva

La pregunta es de qué maneras se puede escribir un juego. La forma normal es una tabla: jugadores, estrategias y pagos para cada combinación. La forma extensiva es un árbol: dice quién mueve cuándo, qué sabe en ese momento y qué ocurre al final de cada rama.

Un ejemplo: un juego en el que A mueve primero y B responde cabe en un árbol de dos niveles. Si se pasa a tabla, las estrategias de B pasan a ser «qué hago si A hace lo uno y qué hago si A hace lo otro», y la tabla crece. Lo que suele costar es ver que la tabla pierde información del orden. Conecta con Inducción hacia atrás, que se hace sobre el árbol, y con Equilibrio perfecto en subjuegos.

### B64-C12 — Estrategias puras y mixtas

La pregunta es qué ocurre cuando conviene ser impredecible. Una estrategia pura es una acción concreta. Una estrategia mixta es una distribución de probabilidad sobre acciones puras: se tira un dado interno y se actúa según el resultado.

Un ejemplo: en un juego de «igualar o desigualar» con dos monedas, no existe una elección fija que no pueda ser explotada. La mezcla de medio y medio hace al rival indiferente. Lo que suele costar es la idea de que mezclar no es dudar sino calcular, y que en equilibrio mixto cada acción usada da el mismo pago esperado. Conecta con Nash, que se extiende a mixtas, con Teorema minimax y con Existencia de equilibrio de Nash.

### B64-C13 — Eliminación de dominadas

La pregunta es cuánto se puede simplificar un juego quitando una y otra vez lo que nadie jugaría. Se elimina una estrategia dominada, el juego se reduce, y en el juego reducido pueden aparecer nuevas estrategias dominadas. Se repite hasta que no quede nada por quitar.

Un ejemplo: en una tabla de tres por tres, tras quitar una fila dominada puede que una columna pase a ser dominada, y luego otra fila. En el ejemplo guiado de abajo, el proceso termina en una sola casilla. Lo que suele costar es el supuesto oculto: eliminar de forma iterada exige que cada jugador crea que el otro es racional, y que el otro crea que él lo es, y así sucesivamente. Conecta con Dominancia y con Nash.

### B64-C14 — Juegos de suma cero

La pregunta es qué ocurre cuando lo que gana uno lo pierde el otro. En un juego de suma cero los pagos de los dos siempre suman cero, de modo que los intereses son estrictamente opuestos y no hay nada que repartir ni nada que cooperar.

Un ejemplo: un duelo de penaltis simplificado en que el portero acierta o no el lado del lanzamiento; lo que uno gana, el otro lo pierde. Lo que suele costar es usar la suma cero fuera de su sitio: muchas situaciones reales, como el comercio, no son de suma cero, porque hay ganancias mutuas. Conecta con Minimax, con Teorema minimax y con Estrategias mixtas.

### B64-C15 — Teorema minimax

La pregunta es si lo que puedo asegurarme y lo que el rival puede limitarme llegan a coincidir. El teorema minimax afirma que, en juegos de suma cero finitos de dos jugadores, permitiendo estrategias mixtas, el mejor peor caso de A coincide con el mejor peor caso de B: existe un valor del juego.

Un ejemplo: en el juego de la segunda figura, el valor es 1; A lo garantiza jugando su fila uno con probabilidad seis décimos y B limita a A a ese valor jugando su columna uno con probabilidad un medio. Lo que suele costar es la demostración, que usa convexidad y separación de conjuntos; aquí se estudia la idea y el cálculo. Conecta con Juegos de suma cero, con Estrategias mixtas y con Existencia de equilibrio de Nash.

### B64-C16 — Existencia de equilibrio de Nash

La pregunta es si siempre hay algún equilibrio. La respuesta es que todo juego finito, con estrategias mixtas permitidas, tiene al menos un equilibrio de Nash. Sin mixtas puede no haberlo: en el juego de igualar y desigualar las acciones puras no bastan.

La idea de la demostración es reducir la existencia a un punto fijo: se define una función que, dado un perfil, devuelve mejores respuestas, y se usa un teorema de punto fijo para garantizar que algún perfil se responde a sí mismo. Un ejemplo accesible: en un juego de moneda, el punto fijo es el medio y el medio. Lo que suele costar es tolerar una prueba no constructiva: asegura que existe, no dice cómo hallarlo. Conecta con Nash, con Estrategias mixtas y con Teorema minimax.

### B64-C17 — Juegos de coordinación

La pregunta es cómo se coordinan jugadores que quieren lo mismo pero deben elegir sin hablar. En un juego de coordinación hay varios equilibrios y a todos les conviene acertar cuál se juega, aunque no coincidan en cuál prefieren.

Un ejemplo: dos amigos quieren encontrarse en una ciudad sin haber quedado, y cada uno elige entre dos plazas. Si coinciden, ganan; si no, pierden. Lo que suele costar es que la teoría no elige entre equilibrios: hace falta un punto focal, una pista cultural o un acuerdo previo. También hay equilibrios mixtos poco atractivos. Conecta con Nash, con Equilibrios correlacionados, que usan una señal común, y con Dilema del prisionero, que es lo opuesto: un solo equilibrio, malo.

### B64-C18 — Dilema del prisionero

La pregunta es por qué agentes racionales terminan en un resultado que todos consideran peor que otro posible. En el dilema, cada uno tiene una estrategia dominante, delatar, y la combinación de ambas da un resultado peor para los dos que cooperar.

Con los pagos sintéticos de la primera figura, cooperar da 3 a cada uno, delatar mutuamente da 1, y ser traicionado da 0 mientras traicionar da 5. Lo que suele costar es comprender que no es un fallo de lógica: es una divergencia entre lo que conviene a cada uno y lo que conviene a ambos. Se aplica a la contaminación, a los recursos comunes y a las carreras de precios. Conecta con Dominancia, con Nash, con Juegos repetidos y con Cooperación.

### B64-C19 — Equilibrios correlacionados

La pregunta es qué se gana cuando los jugadores reciben una recomendación común, como un semáforo. Un equilibrio correlacionado es una distribución de probabilidad sobre perfiles, sugerida por un mediador que cada jugador oye solo en su parte, y tal que nadie quiere desobedecer.

Un ejemplo: en el juego de la gallina con pagos sintéticos, un semáforo que reparte con igual probabilidad tres combinaciones de las cuatro permite un reparto más equilibrado y un promedio superior al de mezclar a ciegas. Los números se comprueban en los ejemplos guiados. Lo que suele costar es entender que el mediador no obliga; solo señala. Conecta con Juegos de coordinación y con Nash.

### B64-C20 — Inducción hacia atrás

La pregunta es cómo se resuelve un juego por turnos de forma sistemática. Se empieza por el último turno, se ve qué haría quien mueve allí, se sustituye esa decisión por su resultado y se retrocede un nivel. Así hasta la raíz.

Un ejemplo: un entrante decide entrar o no en un mercado, y el que ya está decide si pelea o acepta. Como pelear es peor para él una vez que el otro ya entró, la amenaza de pelear no es creíble, y el entrante entra. Lo que suele costar es la credibilidad: una amenaza que no conviene cumplir no disuade. Conecta con Forma normal y extensiva y con Equilibrio perfecto en subjuegos.

### B64-C21 — Equilibrio perfecto en subjuegos

La pregunta es cómo descartar equilibrios apoyados en amenazas vacías. Un equilibrio es perfecto en subjuegos si su estrategia es un equilibrio de Nash en cada parte del árbol que, por sí sola, constituye un juego.

Un ejemplo: en el juego de la entrada hay un equilibrio de Nash en el que el entrante no entra por miedo a la pelea, pero ese equilibrio descansa en una amenaza que no se cumpliría. El perfecto en subjuegos lo elimina. Lo que suele costar es la definición de subjuego, que exige que la parte del árbol se pueda aislar sin cortar información. Conecta con Inducción hacia atrás y con Juegos repetidos, donde también hay amenazas creíbles o no.

### B64-C22 — Juegos bayesianos y tipos

La pregunta es cómo se construye con rigor un juego con información privada. Se fija un conjunto de tipos para cada jugador, una distribución conjunta sobre ellos y pagos que dependen de los tipos. Una estrategia asigna una acción a cada tipo, y el equilibrio bayesiano exige optimalidad tipo por tipo.

Un ejemplo: un vendedor puede ser de tipo «producto bueno» o «producto malo», y el comprador solo sabe que cada tipo tiene cierta probabilidad. Lo que suele costar es el nivel de abstracción: los tipos viven en la cabeza del modelador, no del jugador. Conecta con Juegos bayesianos, con Probabilidad condicional de [B17](../B17/README.md) y con Señalización e información asimétrica.

### B64-C23 — Señalización e información asimétrica

La pregunta es cuándo una acción costosa puede revelar información que no se puede decir sin más. Si un tipo puede tomar una acción a bajo coste y otro tipo solo a alto coste, esa acción separa a los tipos y funciona como señal creíble.

Un ejemplo sintético: un título cuesta 3 de esfuerzo a un candidato diligente y 7 a otro menos diligente, y el empleador paga 10 al titulado y 4 al resto. El diligente gana 7 con título frente a 4 sin él, y el otro gana 3 con título frente a 4 sin él, así que solo el diligente se titula. Lo que suele costar es el supuesto: la señal funciona por el diferencial de costes, no por la utilidad real del título. Conecta con Juegos bayesianos y con Mecanismos.

### B64-C24 — Juegos repetidos y cooperación

La pregunta es bajo qué condiciones exactas se sostiene la cooperación en un juego repetido. Con una estrategia de castigo «gatillo», que coopera mientras el otro coopere y delata para siempre tras una traición, la cooperación es estable si el futuro pesa lo suficiente.

Con los pagos sintéticos de la primera figura, el umbral del factor de descuento es un medio: por debajo, conviene traicionar; en el umbral, es indiferente; por encima, conviene cooperar. Se comprueba abajo. Lo que suele costar es que la cooperación es un equilibrio entre muchos, no el único. Conecta con Juegos repetidos, con Cooperación y con Equilibrio perfecto en subjuegos.

### B64-C25 — Diseño de mecanismos

La pregunta es cómo construir reglas para que la información privada se revele y se alcance un objetivo. Un mecanismo es un conjunto de mensajes posibles y una regla que convierte los mensajes en un resultado y en transferencias. El diseñador exige propiedades como que decir la verdad sea lo mejor, que nadie salga perdiendo por participar y que las cuentas cuadren.

Un ejemplo: decidir si un grupo financia un bien común cuyo valor para cada uno es privado. Lo que suele costar es que no todas las propiedades deseables caben a la vez, y el análisis consiste en ver qué se sacrifica. Conecta con Mecanismos, con Subastas y compatibilidad de incentivos y con Juegos bayesianos.

### B64-C26 — Subastas y compatibilidad de incentivos

La pregunta es qué regla de subasta lleva a decir la verdad. En la subasta de segundo precio con sobre cerrado, gana quien más ofrece pero paga lo que ofreció el segundo. En ella, ofrecer el propio valor es una estrategia dominante. En la de primer precio, quien gana paga lo que ofreció, y conviene ofrecer menos que el propio valor.

Un ejemplo con números sintéticos: si valoro el objeto en 10 y los rivales ofrecen 3, 7, 9, 11 o 13, ofrecer 10 me da 7, 3, 1, 0 y 0, mientras ofrecer 12 me da en un caso −1. Lo que suele costar es distinguir compatibilidad de incentivos de eficiencia o ingresos. Conecta con Diseño de mecanismos y con Juegos bayesianos.

### B64-C27 — Juegos evolutivos

La pregunta es qué ocurre cuando las estrategias no se calculan sino que se heredan o se imitan. En un juego evolutivo hay una población, cada individuo usa una estrategia, y las estrategias con mayor pago se extienden. Una estrategia evolutivamente estable resiste la invasión de mutantes.

Un ejemplo: en el juego del halcón y la paloma, con valor 4 y coste 6 en la pelea, la mezcla estable tiene dos tercios de halcones. Con esa proporción, ambas conductas rinden lo mismo. Lo que suele costar es abandonar la idea de intención: aquí nadie decide, la población cambia. Conecta con Nash, con Cooperación y con Límites de racionalidad.

### B64-C28 — Límites de racionalidad

La pregunta es hasta qué punto las personas juegan como la teoría predice. La evidencia de laboratorio muestra con frecuencia desvíos: se ofrecen y se rechazan repartos que la teoría clásica llama irracionales, se coopera más de lo previsto y se razona un número limitado de pasos. Las explicaciones incluyen preferencias sociales, errores aleatorios y cálculo limitado.

Un ejemplo: en un reparto en que uno propone y otro acepta o rechaza, el equilibrio perfecto dice que se ofrece lo mínimo y se acepta, pero muchas personas rechazan ofertas muy desiguales. Los números concretos de esos experimentos deben verificarse en fuentes primarias. Lo que suele costar es no concluir que la teoría «falla»: cambia qué se llama pago. Conecta con Juegos evolutivos, con Nash y con Experimentos sintéticos.

### B64-C29 — Experimentos sintéticos y evaluación ética

La pregunta es cómo estudiar el comportamiento estratégico sin dañar a nadie ni engañarse. Un experimento sintético usa agentes simulados con reglas conocidas, de modo que se puede explorar un modelo sin personas ni dinero de verdad. La evaluación ética pregunta qué se puede probar, con quién y con qué consentimiento.

Un ejemplo: simular una población de estrategias en un torneo repetido y medir cuáles prosperan. Lo que suele costar es separar lo que muestra la simulación (consecuencia de los supuestos) de lo que afirma sobre el mundo (que exige datos). Conecta con Juegos evolutivos, con Límites de racionalidad y con toda la ruta, que pide honestidad sobre lo que un modelo prueba.

## Conceptos clave paso a paso

Esta sección toma las ideas que sostienen todo el bloque y las explica con calma, una por una, antes de que aparezcan en los ejemplos.

### Un juego tiene cuatro piezas

Para describir un juego hacen falta cuatro cosas. Quiénes juegan. Qué puede hacer cada uno. Qué recibe cada uno según lo que se haga. Y qué sabe cada uno cuando decide. Si falta alguna, el análisis es ambiguo. Por ejemplo, «dos empresas compiten en precios» no es todavía un juego: falta decir si eligen a la vez o una detrás de otra, y si conocen los costes de la otra.

Una analogía útil es la de un tablero de mesa: fichas (jugadores), movimientos permitidos (acciones), reglas de puntuación (pagos) y qué cartas se ven (información). El límite de la analogía es que en un tablero real los objetivos suelen estar fijados desde fuera, mientras que en un modelo hay que decidir qué quiere cada jugador, y esa decisión es la más discutible.

### Mejor respuesta

Una mejor respuesta es la acción que más conviene a un jugador dado lo que hacen los demás. Es un concepto condicional: no existe «la mejor acción» a secas, sino la mejor frente a algo. Si el rival cambia, la mejor respuesta puede cambiar.

El método para hallarla en una tabla es mecánico. Fijas una columna, miras los pagos de la fila de A, y marcas el mayor. Repites con cada columna. Luego haces lo mismo con las filas para B. Eso es lo que se ve subrayado en la primera figura. Los equilibrios de Nash en acciones puras son las casillas donde todos los números marcados coinciden.

### Dominancia

Una estrategia domina a otra si da más en todos los casos. Es una condición fuerte, y por eso es tan útil cuando se cumple: elimina la necesidad de adivinar. Se distingue entre dominancia estricta (mayor en todos los casos) y débil (mayor o igual en todos, y mayor en al menos uno). La débil es más delicada, porque la eliminación de estrategias débilmente dominadas puede depender del orden.

El error de interpretación habitual es creer que si una estrategia domina, el resultado será bueno. La dominancia dice qué conviene a cada uno; no dice nada sobre el conjunto.

### Equilibrio de Nash

Un perfil es un equilibrio de Nash si cada jugador juega una mejor respuesta al perfil de los demás. La formulación en símbolos es breve: el perfil $s^*$ es un equilibrio si para todo jugador $i$ y toda estrategia alternativa $s_i$ se cumple $u_i(s_i^*, s_{-i}^*) \ge u_i(s_i, s_{-i}^*)$. Aquí $u_i$ es la utilidad del jugador $i$, $s_i^*$ su estrategia en el perfil y $s_{-i}^*$ el conjunto de las estrategias de todos los demás. Dicho en palabras: nadie gana cambiando solo.

Hay que repetir tres cosas. Un equilibrio no es necesariamente bueno ni justo. Puede haber varios. Y el concepto supone que cada jugador conoce lo que hacen los demás en equilibrio, lo cual es una idealización: se justifica por aprendizaje, por convención o por razonamiento común, y cada justificación tiene sus límites.

### Estrategia mixta e indiferencia

Cuando se mezcla, cada acción usada debe dar el mismo pago esperado. Si una diera más, convendría usarla siempre. Esta condición de indiferencia es la herramienta de cálculo central. Para encontrar cuánto debe mezclar A, se exige que B quede indiferente entre sus acciones, y viceversa.

Es una idea contraintuitiva: uno elige su mezcla para hacer indiferente al otro, no para sí mismo. En el juego de la moneda, mezclar a medias no es lo que A prefiere, sino lo que impide que B saque provecho.

### Maximin, minimax y valor del juego

En un juego de suma cero, A busca el mayor peor caso y B busca el menor mejor caso de A. Con acciones puras las dos cifras pueden no coincidir; con mixtas, sí. Esa cifra común es el valor del juego. En un juego de dos por dos con matriz de ganancias de A $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ sin equilibrio en acciones puras, el valor es $(ad - bc)/(a + d - b - c)$. Aquí $a, b, c, d$ son los cuatro pagos de A leídos por filas. Esa fórmula se verifica en el segundo ejemplo guiado.

### Forma extensiva e información

Un árbol de juego tiene nodos de decisión, ramas que son acciones y hojas que son pagos. Un conjunto de información agrupa nodos que el jugador no puede distinguir. Si cada conjunto de información tiene un solo nodo, el juego es de información perfecta: todos saben todo lo ocurrido. Si no, es de información imperfecta.

Conviene no confundir tres cosas. Información perfecta significa que veo todos los movimientos pasados. Información completa significa que conozco los pagos de todos. Y certeza significa que no hay azar. Un juego puede tener cualquier combinación.

### Subjuego y credibilidad

Un subjuego es una parte del árbol que empieza en un nodo que se puede aislar y que, por sí sola, es un juego. Un equilibrio perfecto en subjuegos exige que el plan sea óptimo en cada subjuego, incluso en los que no se alcanzan en equilibrio. Eso elimina las amenazas vacías, es decir, las que no convendría cumplir llegado el momento.

La idea, trasladada a la vida diaria, es sencilla: una promesa o amenaza solo vale si quien la hace tiene interés en cumplirla cuando llegue la hora. Si no, es ruido.

### Repetición y factor de descuento

En un juego repetido, el pago total es una suma de pagos futuros. Para que la suma sea finita y refleje impaciencia, se multiplica el pago de cada ronda por una potencia del factor de descuento $\delta$, un número entre 0 y 1. Un pago constante $x$ cada ronda vale $x/(1-\delta)$ en total. Cuanto más cerca de 1, más pesa el futuro. Si $\delta$ se interpreta como la probabilidad de que el juego continúe, la fórmula tiene también lectura probabilística, y por eso se enlaza con lo aprendido en [B17](../B17/README.md).

### Tipos, creencias y equilibrio bayesiano

Un tipo es la información privada de un jugador. Una creencia es la probabilidad que otro asigna a cada tipo. En equilibrio bayesiano, cada tipo juega su mejor respuesta dadas las creencias, y las creencias son coherentes con las estrategias. En juegos con señales, esa coherencia usa la regla de Bayes: si observo una acción, actualizo mi creencia sobre el tipo según qué tipos la habrían tomado.

La dificultad habitual es qué creer cuando se observa algo que no debería ocurrir en equilibrio. La teoría ofrece refinamientos, y distintos refinamientos pueden dar respuestas distintas, lo que invita a la prudencia.

### Compatibilidad de incentivos

Un mecanismo es compatible con incentivos si cada participante, para su propia conveniencia, informa verazmente. Se llama estrategia dominante si decir la verdad es lo mejor sea lo que sea que hagan los demás, y se llama bayesiana si lo es solo en promedio sobre lo que se cree de los demás. El primero es más exigente y más robusto.

La subasta de segundo precio es el ejemplo más limpio: tu oferta solo decide si ganas, nunca cuánto pagas, así que no hay nada que ganar mintiendo.

### Dinámica evolutiva y estabilidad

En un juego evolutivo, el pago se interpreta como éxito reproductivo o de imitación. La dinámica del replicador dice que la proporción de una estrategia crece cuando rinde más que el promedio. Una estrategia es evolutivamente estable cuando, si casi toda la población la usa, un grupo pequeño de mutantes con otra estrategia no puede prosperar.

Todo equilibrio evolutivamente estable es un equilibrio de Nash, pero no al revés. Es una exigencia adicional de robustez frente a pequeñas perturbaciones.

### Un modelo no es el mundo

Todo modelo de juego omite cosas: emociones, normas, cultura, poder desigual, comunicación. Eso no lo invalida; lo hace una herramienta para pensar con claridad. Pero obliga a hacer siempre la misma pregunta: ¿qué supuesto, de entre los que he hecho, está sosteniendo esta conclusión? Si se puede cambiar un supuesto razonable y la conclusión se invierte, la conclusión es frágil.

## Ejemplos guiados

Los números de estos ejemplos son sintéticos y se han comprobado con código. Sigue cada paso con lápiz y papel y compara con el resultado.

### Ejemplo 1: el dilema del prisionero paso a paso

Los pagos, como en la primera figura, son: ambos cooperan, 3 y 3; A coopera y B delata, 0 para A y 5 para B; A delata y B coopera, 5 para A y 0 para B; ambos delatan, 1 y 1.

Paso 1: busca la mejor respuesta de A. Si B coopera, A obtiene 3 cooperando o 5 delatando, así que delata. Si B delata, A obtiene 0 cooperando o 1 delatando, así que delata. Delatar es mejor en los dos casos: es dominante.

Paso 2: por simetría, delatar también es dominante para B.

Paso 3: el único equilibrio de Nash es que ambos delaten, con pagos 1 y 1. Se comprueba que es el único: en las otras tres casillas, al menos un jugador mejora cambiando. En (3, 3) cualquiera pasa de 3 a 5 delatando; en (0, 5) A pasa de 0 a 1.

Paso 4: la paradoja. La casilla (3, 3) es mejor para ambos que (1, 1). Pero no es estable. La suma de pagos aumenta de 2 a 6 al cooperar, y sin embargo la lógica individual lleva al peor resultado conjunto de tres de las cuatro casillas. Al ejecutar el código sobre las cuatro casillas, solo la de delación mutua se marca como equilibrio.

```python
T, R, P, S = 5, 3, 1, 0
A = {('C','C'):(R,R), ('C','D'):(S,T), ('D','C'):(T,S), ('D','D'):(P,P)}
for a in 'CD':
    for b in 'CD':
        mejor_a = all(A[(a,b)][0] >= A[(x,b)][0] for x in 'CD')
        mejor_b = all(A[(a,b)][1] >= A[(a,x)][1] for x in 'CD')
        print(a, b, A[(a,b)], 'Nash' if mejor_a and mejor_b else '')
```

### Ejemplo 2: un juego de suma cero y su valor exacto

La matriz de ganancias de A, con filas y columnas de dos opciones, es: fila uno, 3 y −1; fila dos, −2 y 4. Lo que gana A lo pierde B.

Paso 1: busca equilibrio en acciones puras. El peor caso de la fila uno es −1 y el de la fila dos es −2, así que el maximin puro es −1. El mejor caso para B limita a A en la columna uno a 3 y en la columna dos a 4, así que el minimax puro es 3. No coinciden, de modo que no hay equilibrio puro: −1 es menor que 3.

Paso 2: A juega la fila uno con probabilidad $p$. Si B juega la columna uno, A espera $3p - 2(1-p) = 5p - 2$. Si B juega la columna dos, A espera $-p + 4(1-p) = 4 - 5p$. Estas son las dos rectas de la segunda figura.

Paso 3: A quiere maximizar el mínimo de las dos. Eso ocurre donde se cruzan: $5p - 2 = 4 - 5p$, es decir $10p = 6$ y $p = 3/5$. El valor es $5 \cdot 3/5 - 2 = 1$.

Paso 4: B hace lo mismo. Si B juega la columna uno con probabilidad $q$, A obtiene en la fila uno $3q - (1-q) = 4q - 1$ y en la fila dos $-2q + 4(1-q) = 4 - 6q$. Igualando, $10q = 5$ y $q = 1/2$. El valor vuelve a ser $4 \cdot 1/2 - 1 = 1$.

Paso 5: comprueba con la fórmula general. Con $a=3$, $b=-1$, $c=-2$, $d=4$: $ad - bc = 12 - 2 = 10$ y $a + d - b - c = 3 + 4 + 1 + 2 = 10$, así que el valor es $10/10 = 1$. Con fracciones exactas de Python salen justo $p = 3/5$, $q = 1/2$ y valor $1$. Que las dos cantidades coincidan es el contenido del teorema minimax: el juego tiene un valor, y se obtiene mezclando.

### Ejemplo 3: eliminación iterada de estrategias dominadas

Considera un juego de tres filas (T, M, B) y tres columnas (L, C, R), con pagos sintéticos (A, B) por casilla. Fila T: (3,2), (1,3), (0,1). Fila M: (2,1), (2,2), (1,0). Fila B: (1,0), (0,1), (0,0).

Paso 1: compara las filas de A. M da 2, 2, 1 y B da 1, 0, 0: en cada columna, M supera a B. Se elimina B.

Paso 2: con solo T y M, mira las columnas de B. La columna C da a B 3 y 2, y la columna L da 2 y 1: C supera a L en cada fila que queda. Se elimina L.

Paso 3: con T y M frente a C y R, A compara: T da 1 y 0, M da 2 y 1. M domina a T. Se elimina T.

Paso 4: queda M frente a C y R. B compara C (2) con R (0) frente a M. Se elimina R.

Paso 5: lo que queda es (M, C), con pagos (2, 2). El proceso ha reducido nueve casillas a una sola sin adivinar nada. Es además un equilibrio de Nash. El código reproduce el orden de eliminación: B, L, T, R. La advertencia, ya vista, es que cada paso asume que el otro jugador también eliminó lo que no debía jugar.

### Ejemplo 4: coordinación, indiferencia y equilibrio correlacionado

Primero, un juego de coordinación: ambos eligen A o B. Si coinciden en A, cada uno recibe 2; si coinciden en B, cada uno recibe 1; si no coinciden, 0. Hay dos equilibrios puros, (A, A) y (B, B), y también uno mixto. Para hallarlo: si el otro juega A con probabilidad $p$, jugar A me da $2p$ y jugar B me da $1-p$. Indiferencia: $2p = 1 - p$, así que $p = 1/3$. En ese equilibrio mixto cada uno recibe $2/3$, peor que cualquiera de los dos equilibrios puros. Mezclar aquí es estable pero poco atractivo.

Segundo, el juego de la gallina con pagos sintéticos: ambos ceden, 6 y 6; uno cede y el otro no, 2 para el que cede y 7 para el que no; ninguno cede, 0 y 0. Hay un equilibrio mixto con probabilidad $2/3$ de ceder, cuyo pago esperado es $14/3$, aproximadamente 4,67. Se comprueba: ceder da $6 \cdot 2/3 + 2 \cdot 1/3 = 14/3$ y no ceder da $7 \cdot 2/3 = 14/3$.

Tercero, un semáforo. Un mediador elige con probabilidad un tercio cada una de las combinaciones (ceden ambos), (cede A, no cede B) y (no cede A, cede B), y le dice a cada uno solo su parte. Quien recibe «ceder» sabe que el otro ha recibido «ceder» o «no ceder» con igual probabilidad, así que obedecer le da $6/2 + 2/2 = 4$, mientras que desobedecer le daría $7/2 = 3,5$: obedece. Quien recibe «no ceder» sabe que el otro cede seguro: obedecer le da 7 y desobedecer le daría 6: obedece. El pago esperado del semáforo es $(6 + 2 + 7)/3 = 5$ por jugador, mejor que 4,67 del equilibrio mixto. La señal no obliga, solo coordina.

### Ejemplo 5: repetición y el umbral del factor de descuento

Con los pagos del dilema, $T=5$ por traicionar, $R=3$ por cooperar mutuamente, $P=1$ por delación mutua. Considera la estrategia gatillo: coopero mientras el otro haya cooperado siempre; si el otro traiciona alguna vez, delato para siempre.

Paso 1: si ambos cooperan siempre, el valor es $R/(1-\delta) = 3/(1-\delta)$.

Paso 2: si yo traiciono hoy, gano 5 hoy y, a partir de mañana, ambos delatamos: $5 + \delta \cdot 1/(1-\delta)$.

Paso 3: cooperar conviene si $3/(1-\delta) \ge 5 + \delta/(1-\delta)$. Multiplica por $(1-\delta)$: $3 \ge 5(1-\delta) + \delta = 5 - 4\delta$. Despeja: $4\delta \ge 2$, es decir $\delta \ge 1/2$. La fórmula general es $\delta \ge (T-R)/(T-P) = 2/4$.

Paso 4: comprueba con números. Con $\delta = 0{,}4$, cooperar vale 5 y traicionar 5,67: conviene traicionar. Con $\delta = 0{,}5$ ambos valen 6: indiferencia. Con $\delta = 0{,}6$, cooperar vale 7,5 y traicionar 6,5: conviene cooperar.

Una prueba de torneo corto, diez rondas, con la regla «imito lo que hizo el otro la ronda pasada» (empiezo cooperando): contra sí misma da 30 y 30; contra un jugador que siempre delata da 9 y 14, perdiendo una sola vez; dos que siempre delatan dan 10 y 10; y quien siempre coopera frente a quien siempre delata da 0 y 50. Esto ilustra que reciprocar no es ingenuo: pierde poco frente al traidor y gana mucho entre iguales. Pero cuidado: con una repetición de longitud finita y conocida, la inducción hacia atrás advierte que en la última ronda conviene traicionar, y eso desarma la cooperación hacia atrás. Es una paradoja conocida de la que se discute en las referencias.

### Ejemplo 6: dos subastas

Subasta de segundo precio. Valoro el objeto en 10. Cinco posibles ofertas del mayor rival son 3, 7, 9, 11 y 13. Si ofrezco 10 mi ganancia es, respectivamente, 7, 3, 1, 0 y 0: gano en los tres primeros casos y pago lo que ofreció el rival. Si ofrezco menos, por ejemplo 6, mi ganancia es 7, 0, 0, 0, 0: pierdo oportunidades buenas sin evitar nada. Si ofrezco más, por ejemplo 12, mi ganancia es 7, 3, 1, −1, 0: gano el objeto con el rival en 11 y pago más de lo que vale para mí. Sumando, 10 da 11, 6 da 7 y 12 da 10: ofrecer el valor es lo mejor. No es casualidad, sino un resultado general: mi oferta decide si gano, no cuánto pago.

Subasta de primer precio con un solo rival, bajo una hipótesis simplificada. Supón que el valor del rival es un número equiprobable entre 0 y 1 y que ofrece exactamente su valor, de modo que, si yo ofrezco $b$, gano con probabilidad $b$. Si valoro el objeto en 0,8 y gano, pago mi oferta y me quedo con $0{,}8 - b$. Mi ganancia esperada es entonces $(0{,}8 - b) \cdot b$, que se maximiza en $b = 0{,}4$, con valor esperado $0{,}16$. Es decir, conviene ofrecer la mitad del valor y no el valor completo, porque ofrecer 0,8 aseguraría ganancia cero. Esa necesidad de recortar la oferta es lo que hace que, en la de primer precio, nadie diga la verdad. La hipótesis del rival es solo un caso de laboratorio; en un modelo completo el rival también recorta su oferta y el cálculo cambia.

### Ejemplo 7: inducción hacia atrás en un reparto y en una entrada

Reparto. Hay 10 monedas ficticias. A propone cuántas da a B (un número entero de 0 a 10); B acepta, y se reparte como se propuso, o rechaza, y ambos reciben 0. Se resuelve desde el final: B acepta cualquier oferta de al menos 1, porque 1 es mejor que 0. Sabiendo eso, A ofrece 1 y se queda con 9. Ese es el equilibrio perfecto en subjuegos. Lo notable es que muchas personas, en la práctica, rechazan ofertas muy bajas; esa distancia entre teoría y conducta es el tema de la clase sobre límites de racionalidad, y los números de esos experimentos deben verificarse en las fuentes primarias.

Entrada. El entrante elige entrar o quedarse fuera. Si entra, el establecido elige pelear (−1, −1) o aceptar (2, 2). Si el entrante no entra, recibe 0 y el establecido 4. Desde el final: tras la entrada, aceptar da 2 al establecido frente a −1, así que acepta. Sabiendo eso, el entrante compara 2 con 0 y entra. El resultado es (2, 2). El otro equilibrio de Nash, donde el entrante no entra porque teme la pelea, depende de una amenaza que no convendría cumplir. Por eso no es perfecto en subjuegos.

### Ejemplo 8: halcón y paloma, o por qué hay una mezcla estable

Una población de individuos se disputa un recurso de valor $V = 4$. Un halcón pelea siempre; una paloma exhibe pero se retira ante un halcón. Si dos halcones pelean, cada uno gana en promedio $(V - C)/2$ con $C = 6$ de coste de la pelea: $-1$. Dos palomas se reparten: $V/2 = 2$. Un halcón contra una paloma obtiene $V = 4$ y la paloma 0.

Con una fracción $p$ de halcones, un halcón espera $p \cdot (-1) + (1-p) \cdot 4$ y una paloma espera $(1-p) \cdot 2$. Igualando: $-p + 4 - 4p = 2 - 2p$, luego $2 = 3p$ y $p = 2/3 = V/C$. Con $p = 2/3$ ambas conductas rinden $2/3$. Si se simula la dinámica del replicador, partiendo de 10 % de halcones, la proporción converge hacia 0,6667 tras doscientos pasos. La explicación es la corrección automática: si hay demasiados halcones, pelear cuesta caro y las palomas rinden más; si hay pocos, los halcones lo aprovechan. Es una mezcla poblacional, no de cada individuo, y por eso se habla de evolución y no de cálculo.

### Ejemplo 9: señalización con costes distintos

Un candidato puede estudiar un programa o no. Tiene que decidir si se titula. Para el candidato diligente el esfuerzo cuesta 3 y para el menos diligente cuesta 7. El empleador paga 10 a quien tenga título y 4 a quien no. Para el diligente, titularse da $10 - 3 = 7$ frente a 4 sin título: se titula. Para el otro, $10 - 7 = 3$ frente a 4: no se titula. En ese equilibrio separador el título revela el tipo. Obsérvese que el título no mejora la productividad en este modelo; solo es costoso de forma diferente para cada tipo. Si el coste para el menos diligente fuera 5, ganaría $10 - 5 = 5$, más que 4, y también se titularía: la señal dejaría de separar. El resultado depende del diferencial de costes.

## Errores frecuentes y malentendidos

El primer error es pensar que un equilibrio de Nash es la mejor situación posible. El dilema del prisionero lo desmiente en una sola tabla. Un equilibrio es estable, no deseable. Puede ser pésimo para todos, y puede haber otro perfil que todos prefieran.

El segundo error es creer que el equilibrio de Nash «predice» lo que sucederá. Con varios equilibrios no dice cuál. Con equilibrios mixtos no dice qué acción concreta saldrá. Es una condición de consistencia, no un oráculo.

El tercer error es confundir dominancia con ventaja media. Una estrategia puede dar más en promedio y no dominar. La dominancia exige superioridad en cada escenario posible del rival.

El cuarto error es olvidar que los pagos son utilidades, no dinero. Que A gane más dinero que B no implica que A prefiera el resultado. Además, sumar pagos de personas distintas supone una comparación que no está justificada sin más.

El quinto es creer que mezclar significa dudar o jugar al azar sin criterio. Una estrategia mixta es un plan exacto y calculado. La probabilidad la fija el requisito de dejar al rival indiferente, no la preferencia del que mezcla.

El sexto es calcular el equilibrio mixto con las probabilidades equivocadas: usar las propias en lugar de las del rival. La mezcla de A se obtiene de la condición de indiferencia de B, y al revés. Es un fallo tan común que conviene verificarlo siempre sustituyendo.

El séptimo es creer que en un juego repetido siempre se coopera. La repetición hace posible la cooperación, no inevitable. Además, con un número de rondas finito y conocido, el argumento hacia atrás desmonta la cooperación en teoría, aunque en la práctica la gente suele cooperar mucho más de lo previsto.

El octavo es no distinguir amenazas creíbles de vacías. Un plan que solo funciona si el otro cree algo que no convendría cumplir no es un buen análisis.

El noveno es confundir información imperfecta con incompleta. Si no sé qué hiciste, es imperfecta. Si no sé qué quieres, es incompleta.

El décimo es olvidar que cada modelo depende de supuestos. Cambiar el orden de jugada, quién observa qué o cuántas veces se repite el juego puede alterar la conclusión por completo. Una buena práctica es modificar un supuesto a la vez y observar qué cambia.

El undécimo es usar la teoría de juegos para justificar conductas con la frase «es lo racional». La teoría describe consecuencias de supuestos, no obligaciones morales. Que traicionar sea lo que maximiza el pago no vuelve correcto traicionar.

El duodécimo, ya fuera de la matemática, es tratar el programa como una guía de apuestas. Los juegos de este bloque son modelos de interacción; no hay en él método alguno para ganar a un juego de azar, y la computación no predice sorteos genuinamente aleatorios.

## Glosario bilingüe

- **Juego / game**: modelo de una interacción con jugadores, acciones, pagos e información.
- **Jugador / player**: quien toma decisiones en el juego.
- **Estrategia / strategy**: plan completo de acción para toda situación posible.
- **Perfil de estrategias / strategy profile**: lista con la estrategia de cada jugador.
- **Pago o utilidad / payoff, utility**: número que resume cuánto valora un jugador un resultado.
- **Forma normal / normal form, strategic form**: representación de un juego como tabla de estrategias y pagos.
- **Forma extensiva / extensive form**: representación como árbol con orden de jugadas e información.
- **Mejor respuesta / best response**: la acción óptima frente a lo que hacen los demás.
- **Estrategia dominante / dominant strategy**: la que es mejor que cualquier otra contra todo lo que pueda hacer el rival.
- **Estrategia dominada / dominated strategy**: la que otra supera siempre.
- **Equilibrio de Nash / Nash equilibrium**: perfil donde nadie gana desviándose solo.
- **Estrategia pura / pure strategy**: una acción concreta.
- **Estrategia mixta / mixed strategy**: distribución de probabilidad sobre acciones puras.
- **Suma cero / zero-sum**: juego en que los pagos de todos suman cero.
- **Maximin y minimax / maximin and minimax**: el mejor peor caso propio y el menor mejor caso ajeno.
- **Valor del juego / value of the game**: la cifra común que se obtiene en suma cero.
- **Dilema del prisionero / prisoner's dilemma**: juego con una estrategia dominante cuyo resultado es peor para todos que otro posible.
- **Juego de coordinación / coordination game**: juego con varios equilibrios en que a todos conviene acertar.
- **Equilibrio correlacionado / correlated equilibrium**: distribución sobre perfiles, sugerida por un mediador, que nadie quiere desobedecer.
- **Inducción hacia atrás / backward induction**: resolución del árbol desde el último turno hacia el primero.
- **Subjuego / subgame**: parte del árbol que es por sí sola un juego.
- **Equilibrio perfecto en subjuegos / subgame perfect equilibrium**: equilibrio que lo es en cada subjuego.
- **Amenaza creíble / credible threat**: amenaza que a quien la hace le conviene cumplir.
- **Juego repetido / repeated game**: el mismo juego jugado varias veces.
- **Factor de descuento / discount factor**: número entre 0 y 1 que pondera el futuro.
- **Estrategia gatillo / grim trigger**: cooperar hasta una traición y castigar para siempre.
- **Información completa / complete information**: todos conocen los pagos de todos.
- **Información perfecta / perfect information**: todos ven todas las jugadas anteriores.
- **Tipo / type**: información privada de un jugador que afecta a sus pagos.
- **Juego bayesiano / Bayesian game**: juego con tipos y creencias sobre ellos.
- **Señalización / signaling**: acción costosa que revela información privada.
- **Diseño de mecanismos / mechanism design**: construcción de reglas para lograr un objetivo con información privada.
- **Compatibilidad de incentivos / incentive compatibility**: propiedad de que decir la verdad sea lo mejor.
- **Subasta de segundo precio / second-price auction**: gana el mayor, paga la segunda mayor oferta.
- **Estrategia evolutivamente estable / evolutionarily stable strategy**: la que resiste la invasión de mutantes.
- **Dinámica del replicador / replicator dynamics**: ecuación según la cual crece lo que rinde más que la media.
- **Racionalidad limitada / bounded rationality**: capacidad finita de cálculo y atención.

## Al terminar podrás

- Describir una situación estratégica como juego: jugadores, acciones, pagos e información.
- Escribir un juego como tabla y como árbol, y explicar qué se pierde y qué se gana en cada forma.
- Hallar mejores respuestas, estrategias dominantes y equilibrios de Nash en acciones puras en tablas pequeñas.
- Aplicar la eliminación iterada de estrategias dominadas y saber qué supone.
- Calcular equilibrios mixtos por indiferencia y verificarlos sustituyendo.
- Resolver un juego de suma cero de dos por dos y explicar el valor del juego y el teorema minimax.
- Explicar por qué existe un equilibrio de Nash en juegos finitos, y por qué la prueba no dice cómo hallarlo.
- Distinguir coordinación, dilema y gallina, y entender qué aporta un mediador.
- Resolver juegos por turnos con inducción hacia atrás y distinguir amenazas creíbles de vacías.
- Calcular cuándo la repetición sostiene la cooperación mediante el factor de descuento.
- Modelar información privada con tipos, creencias y señales, y calcular una condición de separación.
- Explicar por qué la subasta de segundo precio induce la verdad y la de primer precio no.
- Interpretar una dinámica evolutiva sencilla y la estabilidad de una mezcla poblacional.
- Contrastar un modelo con la conducta observada sin concluir que «la teoría falla».
- Evaluar con criterio ético y metodológico un experimento sintético.

## El hilo entre las clases

Al leer el bloque entero se ve una sola historia en tres actos. En el primero se aprende el lenguaje: estrategias, pagos y formas de representación. Es un acto de vocabulario, pero sin él nada de lo demás se puede decir con precisión.

En el segundo acto se buscan soluciones para juegos en los que todos deciden a la vez. Primero la solución más suave, la dominancia, que no exige adivinar nada. Luego la más general, el equilibrio de Nash, que exige que cada plan sea una mejor respuesta a los demás. Después el caso de intereses opuestos, donde el minimax da una garantía. La mezcla de estrategias une los tres: sin ella algunos juegos no tienen equilibrio, y con ella el teorema minimax y el teorema de existencia lo garantizan. En esta parte aparecen los grandes ejemplos de la materia, el dilema, la coordinación y la gallina, y se ve que un mismo concepto de solución puede dar resultados muy diferentes en cuanto a lo deseable.

El tercer acto abre el tiempo y la información. Con el árbol aparece el orden de jugada y la credibilidad, que lleva a la inducción hacia atrás y al equilibrio perfecto en subjuegos. Con la repetición reaparece el dilema, pero ahora con salida: la sombra del futuro. Con los tipos y las creencias reaparece la probabilidad condicional de [B17](../B17/README.md), y con ella los juegos bayesianos, la señalización y el diseño de mecanismos. Las subastas son el punto de encuentro: un juego bayesiano diseñado para obtener un buen resultado.

Quedan dos clases que cambian de tono. Los juegos evolutivos quitan el cálculo y dejan la selección, y muestran que el equilibrio puede surgir sin que nadie lo piense. Los límites de racionalidad confrontan el modelo con las personas. Entre ambas, y con la evaluación ética de los experimentos, el bloque devuelve al lector a una pregunta honesta: qué puede decir un modelo y qué no.

Hay, además, varios hilos transversales. Uno es la indiferencia: tanto en las estrategias mixtas como en los precios de señal y en los umbrales de repetición, la solución aparece donde algo queda exactamente equilibrado. Otro es la credibilidad: promesas, amenazas, señales y mecanismos funcionan solo si a quien las sostiene le conviene sostenerlas. Otro es la distancia entre lo individual y lo colectivo: el dilema, los bienes comunes y la cooperación son variaciones de la misma pregunta. Y otro es la prudencia sobre los supuestos: casi cada clase termina con la advertencia de qué supone el resultado.

## Debates abiertos y límites

La teoría de juegos tiene preguntas abiertas y desacuerdos genuinos. Conviene conocerlos para no tratarla como un cuerpo cerrado.

El primero es la selección de equilibrios. Cuando hay varios, ¿cuál se juega? Existen refinamientos, convenciones, puntos focales y argumentos evolutivos, pero ninguno resuelve todos los casos. Distintos criterios dan respuestas distintas.

El segundo es el supuesto de racionalidad común. La eliminación iterada y la inducción hacia atrás suponen que todos saben que todos son racionales, y así sucesivamente. En la práctica, las personas razonan unos pocos pasos. Cómo modelar eso es un campo activo, y las conclusiones sobre cuántos pasos se dan deben verificarse en las fuentes primarias, no darse por cifras universales.

El tercero es la paradoja de la repetición finita. La lógica hacia atrás dice que la cooperación se derrumba, pero la conducta observada suele cooperar bastante más. Se ofrecen explicaciones con pequeñas dosis de incertidumbre sobre el tipo del otro o con preferencias sociales. No hay un consenso único.

El cuarto es la interpretación de las estrategias mixtas. ¿Las personas realmente se aleatorizan? Algunos prefieren verlas como creencias del rival, otros como proporciones poblacionales. Las tres lecturas son compatibles con las mismas matemáticas y distintas en lo filosófico.

El quinto es la validez externa de los experimentos. Los resultados con pagos pequeños, estudiantes o contextos de laboratorio pueden no trasladarse a decisiones reales. Este bloque, por eso, trabaja con experimentos sintéticos y recomienda cautela al generalizar.

El sexto es el alcance de los mecanismos. Un mecanismo bonito en teoría puede ser frágil en el mundo real: por complejidad, por colusión, por manipulación, por reglas legales. Todo diseño real debe auditarse y no basta con el teorema. No se extraen aquí conclusiones jurídicas ni de regulación concreta; cualquier cifra, norma o práctica de mercado que se mencione en una fuente debe verificarse en fuente primaria y con su vigencia.

El séptimo es ético. Modelar a las personas como maximizadoras de pago puede, si se usa sin cuidado, normalizar conductas que perjudican a otros o justificar diseños manipuladores. El análisis es una herramienta; la decisión de usarla, y para qué, no es matemática.

Los límites del bloque son claros. No es una guía de apuestas, no recomienda jugadas en juegos de azar y no sugiere que el cálculo permita predecir sorteos genuinamente aleatorios; ni la inteligencia artificial ni la computación cuántica lo logran. Tampoco ofrece asesoría financiera, jurídica o tributaria. Los datos son sintéticos o ficticios.

## Cómo estudiar el bloque

Sigue la secuencia de la tabla, no los identificadores. Dedica la primera semana al vocabulario y a la forma normal; la segunda a dominancia, Nash y minimax; y así hasta la última fase. No hace falta acelerar: lo que cuesta es el cambio de mirada, no la cantidad de fórmulas.

Cada vez que veas un juego, haz siempre lo mismo. Primero, escribe quiénes juegan, qué pueden hacer, qué obtienen y qué saben. Segundo, dibuja la tabla o el árbol. Tercero, anticipa a ojo el resultado y anota por qué. Cuarto, calcula con método. Quinto, compara con tu anticipación y pregunta si tu intuición estaba ignorando al otro jugador.

Hay tres hábitos que rinden mucho. El primero es sustituir siempre: cuando hayas calculado un equilibrio mixto, vuelve a poner los números en las ecuaciones y verifica que el otro queda indiferente. El segundo es poner nombre a los supuestos: al final de cada ejercicio escribe una línea con los dos o tres supuestos que sostienen la conclusión. El tercero es jugar de verdad: invita a alguien a jugar una versión de papel de un juego pequeño, con fichas, sin dinero, y compara lo que ocurre con lo que decía la teoría.

Usa Python como cuaderno de verificación. El código del bloque es breve y se basa en fracciones exactas, listas y bucles simples. Escribe tu propio programa que recorra una tabla y marque los equilibrios en acciones puras; es un ejercicio pequeño y enseña mucho. Después prueba a cambiar un pago y mira cómo cambia el resultado.

Si te atascas, vuelve atrás. Casi todos los problemas de las clases avanzadas se aclaran releyendo la mejor respuesta o la indiferencia. Y recuerda que no entender una prueba de existencia no te impide usar bien el concepto: se puede comprender qué dice un teorema sin recorrer toda su demostración, siempre que se tenga claro qué supone.

Por último, practica la explicación en voz alta. Si puedes contar el dilema del prisionero a alguien sin matemáticas, y luego contar por qué la repetición cambia el resultado, es que lo has entendido.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando seas capaz de lo siguiente, sin mirar los apuntes.

Dada una descripción verbal de una situación estratégica sencilla, escribir el juego en forma normal o extensiva, indicando jugadores, acciones, pagos e información. Hallar sus mejores respuestas, sus estrategias dominantes si existen y sus equilibrios de Nash en acciones puras. Aplicar eliminación iterada y explicar qué supone.

Calcular el equilibrio mixto de un juego de dos por dos usando indiferencia y comprobarlo sustituyendo. Resolver un juego de suma cero de dos por dos, dar su valor y explicar con palabras por qué el maximin y el minimax coinciden al mezclar.

Resolver por inducción hacia atrás un árbol pequeño, identificar un equilibrio de Nash sustentado por una amenaza vacía y explicar por qué no es perfecto en subjuegos.

Calcular el umbral del factor de descuento que sostiene la cooperación en un dilema repetido, y explicar por qué la repetición con fin conocido plantea una paradoja.

Plantear un juego bayesiano mínimo con dos tipos, calcular los pagos esperados de cada tipo y decidir si una señal separa o no.

Explicar con un ejemplo numérico por qué en una subasta de segundo precio conviene ofrecer el propio valor y por qué en una de primer precio no.

Describir qué es una estrategia evolutivamente estable y calcular la mezcla estable en un juego del halcón y la paloma.

Y, al final, redactar en pocas líneas qué no prueba un modelo de juegos: qué supuestos lo sostienen, cuándo se rompe y qué datos haría falta para aplicarlo a una situación real. Si has completado también la autoevaluación del bloque con al menos ocho de diez respuestas razonadas correctamente, estás listo para pasar al siguiente. Recuerda que este estado es una autocomprobación: no equivale a una revisión humana independiente del programa.

## Referencias

- von Neumann, J. y Morgenstern, O., *Theory of Games and Economic Behavior*: obra fundacional de la teoría de juegos, con los juegos de suma cero y la utilidad esperada. Consulta en línea no verificada de la edición.
- Nash, J., artículos sobre equilibrio en juegos de n personas: origen del concepto de equilibrio de Nash y su existencia. Consulta en línea no verificada de las referencias exactas.
- Osborne, M. J. y Rubinstein, A., *A Course in Game Theory*: texto de posgrado claro sobre equilibrio, juegos extensivos, repetidos y bayesianos. Consulta en línea no verificada de la edición.
- Fudenberg, D. y Tirole, J., *Game Theory*: manual de referencia sobre información incompleta, señalización y refinamientos. Consulta en línea no verificada de la edición.
- Axelrod, R., *The Evolution of Cooperation*: estudio de torneos del dilema repetido. Consulta en línea no verificada de los detalles del torneo.
- Maynard Smith, J., *Evolution and the Theory of Games*: introducción a las estrategias evolutivamente estables. Consulta en línea no verificada de la edición.
- Vickrey, W., artículo sobre subastas y licitaciones cerradas competitivas: origen de la subasta de segundo precio. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B63 Gestión de riesgo institucional](../B63/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B65 Empresas y proveedores →](../B65/README.md)**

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
