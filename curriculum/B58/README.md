<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 58 — Eventos en vivo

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

**[← B57 Modelos deportivos](../B57/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B59 eSports y virtuales →](../B59/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 58 — Eventos en vivo](../../assets/diagramas/bloques/B58.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia un problema muy concreto: cómo se comportan los datos que llegan mientras el mundo todavía está ocurriendo. Piensa en un partido de fútbol que se está jugando. Cada pase, cada falta y cada gol genera un pequeño mensaje. Esos mensajes viajan por cables, pasan por servidores, se guardan y alguien los lee. Entre el momento en que algo sucede y el momento en que lo vemos en una pantalla hay un camino, y en ese camino pasan cosas.

Lo primero que descubrirás es que «ahora» no es una palabra tan simple como parece. El gol ocurrió a las 20:34:10 según el reloj del estadio. El mensaje llegó a nuestro sistema a las 20:34:13. Y nuestro sistema lo procesó a las 20:34:14. Son tres instantes distintos para un solo hecho. Casi todo el bloque nace de aceptar esa diferencia y de aprender a razonar con ella sin confundirse.

El tema se llama «eventos en vivo», pero conviene decir desde el principio qué es y qué no es. Es un estudio de **ingeniería temporal y de auditoría**. Trata de cómo se ordenan los datos, cómo se detectan los que faltan, cómo se corrigen los que llegaron mal y cómo se comprueba que un análisis no hizo trampa mirando el futuro. No trata de ejecutar operaciones comerciales ni de reaccionar a una cuota. Nada de lo que verás aquí te dice qué decisión tomar en un mercado de apuestas. Los casos son ficticios y las cifras de los ejemplos salen de pequeños programas que puedes ejecutar tú mismo.

La idea central se puede decir en una frase: **un dato en vivo es una afirmación hecha en un momento, sobre otro momento, por una fuente que puede equivocarse**. Todo lo demás son consecuencias. Si la afirmación llega tarde, hay que saber qué hacer. Si llega dos veces, hay que saber qué hacer. Si llega corregida, si no llega, si llega desordenada, hay que saber qué hacer. Y, sobre todo, hay que saber contar honestamente qué sabía el sistema en cada instante, porque ahí se esconde el error más frecuente y más caro de todo el análisis temporal: usar sin querer información que todavía no existía.

El bloque tiene veinticuatro clases. Las diez primeras construyen el vocabulario: flujos, latencia, orden, datos tardíos, estado del partido, ventanas, deriva, observabilidad, integridad y validación sin futuro. Las catorce siguientes profundizan: relojes, marcas de agua, duplicados, correcciones, contratos, simulación, pérdidas, consistencia, lotes frente a flujo, evaluación honesta, alertas y protección de datos.

Una aclaración de honestidad sobre el estado del material. Las clases de este bloque son fichas por desarrollar: el temario está revisado, pero las clases todavía no están escritas. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Esta guía sí es un texto completo y autónomo, y por eso explica con detalle lo que cada clase tratará de enseñar.

## Por qué está en ese lugar de la ruta

La justificación del bloque dice que los eventos en vivo son un problema de ingeniería temporal y auditoría, no de ejecución comercial. Esa frase explica su lugar en la ruta. Para estudiar este bloque hacen falta tres piezas previas, y cada una aporta algo distinto.

La primera es [B26](../B26/README.md), dedicado a los procesos estocásticos. Un flujo de eventos en vivo es, matemáticamente, una sucesión de sucesos aleatorios ordenados en el tiempo. Los goles de un partido, las llegadas de mensajes o las caídas de una conexión se modelan como procesos que evolucionan. Sin esa mirada, un flujo es solo una lista; con ella, es un objeto con propiedades que se pueden estudiar, como la frecuencia media o la variabilidad de los tiempos entre sucesos.

La segunda es [B56](../B56/README.md), sobre datos deportivos. Allí se aprende qué se registra de un partido, quién lo registra y qué significan los campos. Este bloque toma esos datos y les añade la dimensión del tiempo real: ya no se trata de un archivo cerrado de un partido terminado, sino de un partido que todavía se está jugando y cuyos datos cambian mientras los miras.

La tercera es [B72](../B72/README.md), sobre datos e ingeniería. Ahí se aprenden las herramientas de trabajo con datos: formatos, esquemas, calidad, almacenamiento y buenas prácticas. Este bloque las usa a diario. Cuando hablemos de contratos de un feed, de idempotencia o de observabilidad, estaremos aplicando ideas de ingeniería de datos a un caso donde el tiempo importa mucho.

Hay otra razón por la que este bloque llega después de esos tres y no antes. Los errores temporales son difíciles de ver. Un modelo que usa información del futuro puede dar resultados espectaculares en pruebas y fracasar en cuanto se usa de verdad. Para detectar eso hace falta saber primero qué es un modelo, qué es una evaluación y qué es un conjunto de datos limpio. Por eso el estudio del tiempo se deja para cuando ya se domina lo anterior.

Finalmente, este bloque conecta con el que viene después en la ruta general, pero su mensaje de fondo es transversal. Aprender a separar «lo que ocurrió» de «lo que supimos y cuándo lo supimos» es útil en cualquier campo donde los datos llegan con retraso: registros médicos, sensores industriales, transacciones, redes sociales o astronomía. El deporte es solo el ejemplo con el que lo practicamos, porque es fácil de imaginar y tiene un reloj evidente: el del partido.

## Antes de empezar

Necesitas poco. Basta con tener claro qué es un promedio, qué es un porcentaje y qué es un percentil, que es el valor por debajo del cual queda cierto porcentaje de los datos. Si has pasado por los tres bloques previos, ya tienes lo necesario. No hace falta saber programar, pero los ejemplos usan Python como cuaderno de comprobación y conviene poder leer unas pocas líneas.

Dos hábitos te ayudarán desde la primera clase. El primero es **escribir siempre dos tiempos** cuando anotes un evento: cuándo ocurrió y cuándo lo recibiste. Es un hábito que parece pedante y que evita casi todos los errores del bloque. El segundo es **desconfiar de la palabra «ahora»**. Cada vez que aparezca, pregúntate: ¿ahora según quién? ¿Según el reloj de la fuente, el de la red o el de mi programa?

Una nota sobre vocabulario. En el mundo de la ingeniería de datos se habla mucho en inglés, y muchos términos se usan sin traducir. Aquí usamos el español y damos el término inglés entre paréntesis la primera vez, y además en el glosario final. Así podrás leer documentación y artículos sin perderte. Hablaremos, por ejemplo, de marcas de agua (*watermarks*), de ventanas (*windows*) y de idempotencia (*idempotency*).

Sobre los datos y la ética de trabajo. Todos los casos de este bloque son ficticios o sintéticos. No se usan datos personales reales, no se conectan sistemas con operadores y no se manejan credenciales. Cuando se mencionen normas, plazos o estándares de la industria, se explicará el método para consultarlos en la fuente vigente, no se afirmarán cifras concretas. Esa disciplina forma parte del contenido: en un tema donde los datos cambian, la fuente y la fecha de consulta son tan importantes como el dato.

Por último, una cuestión de ánimo. Este tema suena técnico, y lo es, pero las ideas son cotidianas. Cualquiera que haya esperado una videollamada que se corta, o que haya recibido dos veces el mismo mensaje, o que haya visto un marcador cambiar «hacia atrás» en una aplicación, ya ha vivido los problemas de este bloque. Lo que haremos es ponerles nombre, medirlos y aprender a diseñar con ellos.

## Mapa del bloque

El bloque se organiza en dos fases. La primera, el núcleo conceptual, reúne diez clases que presentan los problemas básicos de un flujo en vivo. La segunda, profundización y transferencia, reúne catorce clases que toman cada problema y lo estudian con más rigor, además de añadir temas nuevos como relojes, correcciones, contratos y protección de datos.

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas se leen «ayuda a entender a».

```mermaid
flowchart TD
  FL[Flujos de eventos] --> LA[Latencia]
  FL --> OR[Orden temporal]
  LA --> TA[Datos tardíos]
  OR --> TA
  OR --> TE[Tiempo de evento y de procesamiento]
  TE --> RE[Orden causal y relojes]
  TE --> WM[Watermarks]
  WM --> TA
  FL --> VE[Ventanas]
  VE --> VT[Ventanas temporales]
  WM --> VT
  FL --> DU[Duplicados e idempotencia]
  DU --> CO[Correcciones y retractaciones]
  CO --> ES[Estado del partido]
  ES --> CS[Consistencia de estado]
  FL --> IN[Integridad de feed]
  IN --> CF[Contratos de feeds]
  IN --> PE[Pérdida y recuperación]
  PE --> CS
  LA --> SI[Simulación de latencia]
  FL --> LB[Lotes frente a streaming]
  TA --> VF[Validación sin futuro]
  VF --> EF[Evaluación sin información futura]
  FL --> OB[Observabilidad]
  OB --> AL[Observabilidad y alertas]
  OB --> DE[Deriva]
  CF --> PD[Protección de datos]
```

La primera figura recoge lo que ocupa buena parte de la primera mitad del bloque: la diferencia entre el momento en que ocurre un evento y el momento en que llega al sistema. Arriba está el reloj del mundo, abajo el del sistema, y cada flecha es el retraso de un evento. Fíjate en que la mayoría de las flechas son casi verticales: llegan casi al instante. Pero una de ellas, la del evento número 4, es larga y cruza la línea punteada de la ventana de 60 segundos. Ese cruce es el origen de muchos problemas: por su hora real pertenece a una ventana, y por su hora de llegada pertenece a otra.

![Dos líneas de tiempo, evento y procesamiento, con el evento 4 llegando tarde](../../assets/diagrams/B58/01-dos-relojes.svg)

La segunda figura muestra el recorrido completo de un evento como una tubería de seis etapas. Bajo cada etapa aparece qué puede fallar y qué conviene medir. Es la mejor forma de ver el bloque de un vistazo: cada clase se puede ubicar en una etapa de la tubería, y cada fallo tiene su métrica de vigilancia.

![Tubería de seis etapas de un feed, con fallos típicos y métricas](../../assets/diagrams/B58/02-tuberia-del-feed.svg)

Léela de izquierda a derecha. En la fuente, el partido emite eventos y a veces los corrige. En el transporte, la red los retrasa, los pierde o los desordena. En la validación se descartan los duplicados y los mensajes mal formados. En el orden se decide qué hacer con lo que llegó fuera de turno. En las ventanas y el estado se acumulan los eventos para construir el estado del partido. Y en el consumo alguien usa ese estado, ya sea un panel, un modelo o un archivo de análisis. Las clases del bloque recorren esas seis etapas.

Un último comentario sobre el mapa. Los números de las clases no son consecutivos: la primera fase usa números impares (C01, C03 y así hasta C19) y la segunda usa C21 a C34. Es un detalle de la numeración heredada del programa. Lo que manda es la secuencia de estudio que aparece en la tabla de clases, no el número del identificador.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B58-C01 — Flujos de eventos](B58-C01.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C03 — Latencia](B58-C03.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C05 — Orden temporal](B58-C05.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C07 — Datos tardíos](B58-C07.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C09 — Estado del partido](B58-C09.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C11 — Ventanas](B58-C11.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C13 — Deriva](B58-C13.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C15 — Observabilidad](B58-C15.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C17 — Integridad de feed](B58-C17.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C19 — Validación sin futuro](B58-C19.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C21 — Tiempo de evento y tiempo de procesamiento](B58-C21.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C22 — Orden causal y relojes](B58-C22.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C23 — Watermarks](B58-C23.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C24 — Ventanas temporales](B58-C24.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C25 — Eventos duplicados e idempotencia](B58-C25.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C26 — Correcciones y retractaciones](B58-C26.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C27 — Contratos de feeds](B58-C27.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C28 — Simulación de latencia](B58-C28.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C29 — Pérdida de eventos y recuperación](B58-C29.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C30 — Consistencia de estado](B58-C30.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C31 — Procesamiento por lotes frente a streaming](B58-C31.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C32 — Evaluación sin información futura](B58-C32.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C33 — Observabilidad y alertas](B58-C33.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
| [B58-C34 — Protección de datos de participantes](B58-C34.md) | 📝 ficha (por desarrollar) | B26, B56, B72 |
<!-- clases:fin -->

## Clase por clase

Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar; aquí se describe lo que se estudia, no un texto ya escrito.

### B58-C01 — Flujos de eventos

La pregunta es qué es exactamente un flujo de eventos y en qué se diferencia de una tabla de datos. Un flujo es una sucesión de registros que no termina: siempre puede llegar uno más. Cada registro describe algo que pasó, como «minuto 34, gol del equipo local». La idea central es que un flujo no se lee de principio a fin como un libro, sino que se atiende a medida que llega, y que nunca sabes si ya llegó todo.

Un ejemplo breve: el marcador de un partido se puede ver como el resultado de sumar todos los eventos de gol recibidos hasta ahora. Lo que suele costar es abandonar la costumbre de pensar en datos «completos». Aquí lo completo no existe hasta que el partido termina, y a veces ni siquiera entonces. La clase conecta con casi todas las demás, porque define el objeto de estudio, y con B26 por la idea de proceso que evoluciona.

### B58-C03 — Latencia

La pregunta es cuánto tarda un evento en llegar desde que ocurre hasta que lo puedes usar. La latencia es ese retraso. La idea central es que no es un número fijo, sino una distribución: unos eventos llegan muy rápido y otros mucho más tarde, y lo que importa suele ser la cola, es decir, los casos lentos.

Un ejemplo: si el retraso típico es de 80 milisegundos pero uno de cada cien eventos tarda más de 300, el promedio engaña. Cuesta aceptar que el promedio no describe la experiencia real y que hay que mirar percentiles. La clase se conecta con la simulación de latencia, con los datos tardíos y con la observabilidad, porque medir la latencia es lo primero que se hace para vigilar un feed.

### B58-C05 — Orden temporal

La pregunta es en qué orden ocurrieron las cosas y en qué orden las vamos viendo. No siempre coinciden. La red puede entregar un evento posterior antes que uno anterior. La idea central es que el orden de llegada y el orden de ocurrencia son dos órdenes distintos, y que para analizar hay que decidir cuál se usa.

Ejemplo: llega primero «gol, minuto 61» y después «tiro a puerta, minuto 60». Si se procesan en orden de llegada, parece que el gol fue antes. Lo difícil es que a simple vista todo parece correcto. La clase prepara el terreno para el tiempo de evento, los relojes y las marcas de agua, y se apoya en la clase de flujos.

### B58-C07 — Datos tardíos

La pregunta es qué hacemos con un evento que llega después de que ya cerramos la cuenta de su periodo. Es un dato tardío: ocurrió a su hora, pero se retrasó. La idea central es que no existe una respuesta universal; hay que decidir hasta cuándo se espera y qué se hace con lo que llega después.

Ejemplo: contamos las faltas del minuto 58 a las 59 y a las 60 ya publicamos el total, pero a las 75 llega una falta del minuto 58. ¿Se actualiza el total, se descarta o se guarda aparte? Lo que cuesta es que cada opción tiene un precio: esperar más da datos más completos pero más lentos. La clase conecta con latencia, con marcas de agua y con correcciones.

### B58-C09 — Estado del partido

La pregunta es cómo se resume en cada instante lo que sabemos del partido. El estado es la foto actual: marcador, minuto, tarjetas, quién tiene el balón. La idea central es que el estado se construye aplicando los eventos uno a uno, y por tanto depende del orden y de que no falte ninguno.

Ejemplo: si se pierde el evento «expulsión», el estado dirá que hay once jugadores donde hay diez, y todo lo que se calcule después estará sesgado. Lo que cuesta es entender que un error pequeño al principio se arrastra hasta el final. La clase se relaciona con duplicados, con pérdidas de eventos y con consistencia de estado.

### B58-C11 — Ventanas

La pregunta es cómo se resumen los eventos de un flujo infinito. Como no se puede esperar al final, se cortan en trozos de tiempo llamados ventanas. La idea central es que una ventana agrupa los eventos de un intervalo, por ejemplo cada minuto, y de cada grupo se calcula una cifra: un conteo, un promedio.

Ejemplo: «remates por minuto» agrupa los remates en ventanas de un minuto. Lo que cuesta es decidir qué pasa en los bordes y qué reloj define a qué ventana pertenece un evento. La clase abre el camino a la clase de ventanas temporales y a la de marcas de agua.

### B58-C13 — Deriva

La pregunta es qué pasa cuando el comportamiento del flujo cambia con el tiempo. La deriva es ese cambio gradual o brusco: la forma de los datos, su frecuencia o su significado ya no son los de antes. La idea central es que algo que funcionaba puede dejar de funcionar sin que nada se rompa de forma visible.

Ejemplo: el proveedor empieza a enviar el minuto en otro formato, o la frecuencia de eventos baja a la mitad porque cambió la cobertura. Cuesta porque el sistema sigue «funcionando» y los resultados se degradan en silencio. La clase se conecta con observabilidad y con contratos de feeds.

### B58-C15 — Observabilidad

La pregunta es cómo saber, desde fuera, qué está pasando dentro de un sistema que procesa eventos. Observabilidad es la capacidad de responder preguntas sobre el estado interno a partir de lo que el sistema deja ver: métricas, registros y trazas. La idea central es que hay que decidir de antemano qué se mide, porque después ya no se puede recuperar.

Ejemplo: medir cuántos eventos entran por minuto, cuántos se rechazan y cuánto tardan. Cuesta distinguir entre «no hay datos porque no pasa nada» y «no hay datos porque algo falló». La clase conecta con deriva, con alertas y con integridad de feed.

### B58-C17 — Integridad de feed

La pregunta es cómo comprobar que lo que recibimos es completo, coherente y no fue alterado. Un feed es el canal por el que llegan los eventos. La idea central es que se puede verificar con reglas simples: números de secuencia sin huecos, campos obligatorios presentes, valores dentro de rangos posibles.

Ejemplo: si los números de secuencia llegan 1, 2, 3, 5, falta el 4. Lo que cuesta es decidir qué hacer ante una anomalía: esperar, pedir reenvío o seguir marcando el dato como dudoso. La clase conecta con contratos, con pérdidas de eventos y con consistencia.

### B58-C19 — Validación sin futuro

La pregunta es cómo evaluar un método sin hacer trampa con información que, en el momento real, aún no existía. La idea central es que en cada instante de la prueba solo se puede usar lo que ya había llegado, no lo que ocurrió después.

Ejemplo: un modelo parece acertar mucho porque, sin darse cuenta, usó el resultado final del partido para decidir en el minuto 20. Cuesta porque la fuga de información es silenciosa: el código corre sin errores y el resultado es demasiado bueno para ser cierto. La clase conecta con evaluación sin información futura y con tiempo de evento frente a tiempo de procesamiento.

### B58-C21 — Tiempo de evento y tiempo de procesamiento

La pregunta es cuál de los dos relojes debe mandar. El tiempo de evento es cuándo ocurrió el hecho. El tiempo de procesamiento es cuándo nuestro sistema lo trata. La idea central es que casi siempre el análisis serio se hace por tiempo de evento, porque es el que no depende de nuestra red ni de nuestras averías.

Ejemplo: seis eventos que ocurrieron en el mismo minuto llegan repartidos en tres minutos distintos; por tiempo de procesamiento parecen tres periodos, por tiempo de evento son uno. Cuesta aceptar que el sistema no sabe cuándo está completo un periodo. La clase conecta con orden temporal, ventanas y marcas de agua.

### B58-C22 — Orden causal y relojes

La pregunta es cómo ordenar eventos de fuentes distintas cuando sus relojes no coinciden. Dos relojes rara vez marcan exactamente lo mismo. La idea central es que a veces importa más el orden causal, quién pudo influir en quién, que la hora exacta.

Ejemplo: el sensor de la portería y la cámara dicen cosas con tres segundos de diferencia de reloj; no podemos concluir quién fue primero solo por la hora. Cuesta porque la intuición dice que «la hora manda». La clase se apoya en tiempo de evento y se relaciona con integridad y consistencia.

### B58-C23 — Watermarks

La pregunta es cómo decidir que ya esperamos suficiente por los eventos retrasados. Una marca de agua es una estimación de hasta qué instante del tiempo de evento ya deberíamos haber recibido todo. La idea central es que se calcula como el mayor tiempo de evento visto menos una tolerancia.

Ejemplo: con tolerancia de 10 segundos y el evento más reciente en el segundo 70, la marca está en el 60; lo que llegue con tiempo anterior a 60 se considera tardío. Cuesta elegir la tolerancia: poca produce muchos descartes, mucha produce lentitud. La clase conecta con datos tardíos y ventanas temporales.

### B58-C24 — Ventanas temporales

La pregunta es qué tipos de ventana existen y cuál conviene. Hay ventanas fijas que no se solapan, ventanas deslizantes que se solapan y ventanas de sesión que se cierran tras un periodo de silencio. La idea central es que la forma de la ventana cambia la respuesta.

Ejemplo: «remates en los últimos cinco minutos», recalculado cada minuto, es una ventana deslizante. Cuesta elegir el tamaño y el paso, y entender cuándo una ventana se considera cerrada. La clase profundiza en ventanas y se apoya en las marcas de agua.

### B58-C25 — Eventos duplicados e idempotencia

La pregunta es qué pasa si el mismo evento llega dos veces. La idempotencia es la propiedad de una operación que, aplicada varias veces, deja el mismo resultado que aplicada una sola. La idea central es identificar cada evento con una clave única y diseñar el procesamiento para que repetir no cambie nada.

Ejemplo: con tres mensajes de gol iguales, un contador ingenuo suma tres y uno idempotente suma uno. Cuesta porque los duplicados son normales cuando hay reintentos. La clase conecta con pérdidas y recuperación, y con correcciones.

### B58-C26 — Correcciones y retractaciones

La pregunta es cómo se trata un evento que la fuente reconoce como erróneo. Una corrección reemplaza un dato; una retractación lo anula. La idea central es que el historial no se borra: se registran las versiones, para poder reconstruir qué se sabía en cada momento.

Ejemplo: un gol adjudicado se anula tras una revisión; hay que quitarlo del marcador sin perder la huella de que existió. Cuesta distinguir entre «el dato cambió» y «el hecho cambió». La clase conecta con estado del partido, validación sin futuro y consistencia.

### B58-C27 — Contratos de feeds

La pregunta es qué se acuerda con quien envía los datos. Un contrato de feed es la descripción escrita de qué campos hay, qué significan, en qué unidades vienen y qué garantías se ofrecen. La idea central es que sin contrato cada cambio es una sorpresa.

Ejemplo: el contrato dice que el campo del minuto es un entero entre 0 y 130; si llega «45+2», se rechaza o se gestiona de forma explícita. Cuesta mantener el contrato al día. La clase conecta con integridad, deriva y protección de datos.

### B58-C28 — Simulación de latencia

La pregunta es cómo probar un sistema sin esperar a que ocurran los problemas reales. Se simulan retrasos con una distribución elegida y se observa qué le pasa al sistema. La idea central es que la simulación permite repetir, comparar y llegar a casos extremos que rara vez ocurren.

Ejemplo: generar diez mil retrasos con una distribución de cola larga y contar cuántos superan 200 milisegundos. Cuesta que una simulación mal elegida da una falsa tranquilidad. La clase se apoya en latencia y conecta con B26 por el uso de distribuciones.

### B58-C29 — Pérdida de eventos y recuperación

La pregunta es qué hacer cuando se pierden eventos o cae una conexión. La idea central es detectar el hueco, pedir de nuevo lo que falta y reconstruir el estado sin duplicar ni saltarse nada.

Ejemplo: tras una caída de treinta segundos, se reconecta y se pide lo que va desde el último número de secuencia recibido. Cuesta saber qué se perdió cuando no hay secuencia. La clase conecta con integridad de feed, con idempotencia y con consistencia de estado.

### B58-C30 — Consistencia de estado

La pregunta es cómo asegurar que dos copias del estado del partido digan lo mismo. La idea central es que, si se aplican los mismos eventos en el mismo orden con reglas deterministas, se obtiene el mismo estado, y que cuando eso falla hay que detectarlo.

Ejemplo: dos servidores calculan el marcador y uno de ellos tiene un evento de menos; el marcador difiere hasta que se reconcilia. Cuesta porque la diferencia puede ser transitoria o permanente. La clase conecta con estado del partido, correcciones y recuperación.

### B58-C31 — Procesamiento por lotes frente a streaming

La pregunta es cuándo conviene procesar los datos de una vez al final y cuándo hacerlo a medida que llegan. El lote es más simple y suele ser más completo; el streaming es más rápido pero convive con la incertidumbre. La idea central es que son compromisos, no opuestos.

Ejemplo: un informe posterior al partido se hace por lotes; un panel que se actualiza cada segundo requiere streaming. Cuesta porque las dos vías pueden dar cifras distintas para lo mismo. La clase conecta con datos tardíos y con evaluación.

### B58-C32 — Evaluación sin información futura

La pregunta es cómo diseñar una prueba que reproduzca fielmente lo que sabía el sistema en cada momento. La idea central es reconstruir el pasado «como se vio», con sus retrasos y correcciones, y no «como quedó», ya limpio.

Ejemplo: si el dato del minuto 30 se corrigió en el minuto 50, en la prueba del minuto 40 hay que usar la versión sin corregir. Cuesta porque exige guardar versiones y tiempos de llegada. La clase profundiza en validación sin futuro y se apoya en correcciones.

### B58-C33 — Observabilidad y alertas

La pregunta es cuándo y cómo avisar de que algo va mal. Una alerta es un aviso automático cuando una métrica pasa un umbral. La idea central es que una buena alerta es útil, rara y accionable.

Ejemplo: avisar si la latencia p95 supera el doble de lo habitual durante cinco minutos seguidos. Cuesta equilibrar: pocas alertas dejan problemas ocultos y demasiadas generan cansancio. La clase profundiza en observabilidad y conecta con deriva.

### B58-C34 — Protección de datos de participantes

La pregunta es cómo proteger a las personas cuyos datos viajan en el flujo. Jugadores, árbitros o espectadores pueden aparecer en los datos. La idea central es minimizar: recoger y conservar solo lo necesario, y tratar con cuidado lo que identifica.

Ejemplo: un feed que incluye datos biométricos de jugadores exige decidir quién accede y por cuánto tiempo. Cuesta porque las reglas dependen de la jurisdicción y de la fecha, y deben consultarse en el texto vigente. La clase conecta con contratos de feeds y con observabilidad, pues los registros también pueden contener datos personales.

## Conceptos clave paso a paso

### Un evento, tres instantes

Empecemos por lo más básico. Un evento es un registro de que algo ocurrió. Pero ese registro vive en tres momentos distintos. El primero es el **tiempo de evento**: cuándo ocurrió de verdad el hecho. El segundo es el **tiempo de emisión**: cuándo la fuente generó el mensaje. El tercero es el **tiempo de procesamiento**: cuándo nuestro sistema lo atiende.

Una analogía: una carta. La escribes un lunes, la echas al buzón el martes y la lees el viernes. Los tres días son verdaderos y ninguno es «el día de la carta». Según lo que quieras saber, te interesa uno u otro. Si quieres saber qué pensaba quien escribió, importa el lunes. Si quieres saber cuándo pudiste reaccionar, importa el viernes.

La analogía tiene un límite: una carta llega una vez y en un orden razonable, mientras que los eventos digitales pueden llegar duplicados, desordenados o no llegar. Pero la idea de los tres instantes es exactamente la misma. Para el análisis serio, casi siempre se usa el tiempo de evento. Para vigilar la salud del sistema, se usa la diferencia entre ambos.

### La latencia es una distribución

La latencia es el tiempo que pasa entre el evento y su disponibilidad. Con lo que sabes de estadística, la pregunta natural es: ¿cuánto vale en promedio? Pero el promedio es una mala descripción cuando hay valores extremos ocasionales. Una conexión que casi siempre es rápida y de vez en cuando se atasca tiene un promedio razonable y una experiencia mala.

Por eso se usan percentiles. El percentil 50, o mediana, es el valor que deja a la mitad de los eventos por debajo. El percentil 95 deja por debajo al noventa y cinco por ciento: nos dice «solo uno de cada veinte tarda más que esto». El percentil 99 mira el uno por ciento más lento. En sistemas en vivo, los percentiles altos son los que revelan los problemas.

La razón por la que los retrasos tienen cola larga es intuitiva. Muchas cosas pueden retrasar un mensaje a la vez: una cola de espera, una retransmisión, una pausa del servidor. Cuando varias se suman, el retraso crece de golpe. Por eso se modelan a menudo con distribuciones asimétricas, con una cola larga a la derecha. Más adelante simularemos una y mediremos sus percentiles.

### Orden de llegada frente a orden de ocurrencia

En un flujo bien portado, el orden de llegada coincide con el de ocurrencia. En la realidad, no siempre. Dos mensajes enviados por caminos distintos pueden cruzarse. Un reintento puede entregar un mensaje viejo después de uno nuevo. Por eso un evento lleva dos cosas: su tiempo de evento y, si hay suerte, un número de secuencia que da un orden total dentro de una fuente.

El número de secuencia es un contador que la fuente incrementa en cada mensaje. Sirve para dos cosas. Una, ordenar. Dos, detectar huecos: si ves el 5 y el 7, falta el 6. Pero solo funciona por fuente; entre fuentes distintas hay que recurrir a los tiempos, con sus errores de reloj.

### Cuánto esperar: la marca de agua

Si los eventos pueden llegar tarde, ¿cuándo podemos decir «este minuto ya está completo»? Nunca con certeza. Lo que se hace es una apuesta razonable: la **marca de agua** (*watermark*). Es una estimación del instante del tiempo de evento hasta el cual creemos haber recibido todo.

Se calcula de forma sencilla: el mayor tiempo de evento visto hasta ahora, menos una tolerancia. La tolerancia expresa cuánto retraso aceptamos. Si la marca está en el segundo 60, entendemos que lo anterior al 60 ya está cerrado. Un evento que llega con tiempo anterior a la marca se llama tardío: lo podemos descartar, guardar aparte o usar para corregir un resultado ya publicado.

La tolerancia es un compromiso. Si es corta, publicamos pronto pero dejamos fuera eventos legítimos. Si es larga, casi no perdemos datos pero todo llega con retraso. No hay valor correcto universal; se elige mirando la distribución de latencias que se ha medido.

### Ventanas: trocear lo infinito

Un flujo no termina, así que para resumirlo lo troceamos. Una ventana es un intervalo de tiempo y, para cada ventana, calculamos algo: cuántos eventos hubo, cuál fue el máximo, cuál el promedio. Hay tres formas habituales. Las ventanas **fijas** (*tumbling*) dividen el tiempo en trozos iguales que no se tocan. Las **deslizantes** (*sliding*) se solapan: cada una avanza un paso menor que su tamaño. Las de **sesión** se abren con un evento y se cierran tras un periodo de silencio.

Un ejemplo cotidiano: contar los pasos que das cada hora es una ventana fija; contar los de las últimas tres horas cada vez que miras el reloj es una ventana deslizante; contar los de un paseo, desde que sales hasta que paras un rato, es una ventana de sesión.

La pregunta delicada es qué reloj asigna un evento a una ventana. Si usamos el tiempo de procesamiento, la ventana se cierra sola, sin esperar, pero el resultado depende de cuándo llegó cada cosa. Si usamos el tiempo de evento, el resultado refleja la realidad, pero necesitamos la marca de agua para saber cuándo cerrar.

### Idempotencia: repetir sin estropear

En sistemas distribuidos, enviar un mensaje «al menos una vez» es mucho más fácil que enviarlo «exactamente una vez». Así que los duplicados son normales. La solución habitual no es evitarlos del todo, sino hacer que no importen.

Una operación es **idempotente** cuando aplicarla una vez o diez veces da lo mismo. «Poner el marcador en 2-1» es idempotente. «Sumar uno al marcador» no lo es. Para hacer idempotente un procesamiento se da a cada evento un identificador único y se recuerda cuáles ya se aplicaron. Si llega uno ya visto, se ignora.

Hay un coste: recordar identificadores ocupa memoria y hay que decidir durante cuánto tiempo conservarlos. Y hay un límite: la idempotencia funciona si el identificador es verdaderamente único y estable. Si la fuente reenvía el mismo hecho con otro identificador, la protección falla.

### El estado como resultado de aplicar eventos

El estado del partido no es un dato más: es lo que resulta de aplicar los eventos en orden. Si los eventos son «gol local», «tarjeta amarilla», «cambio», el estado es el marcador, las tarjetas y la alineación. Esta idea tiene una consecuencia potente: si guardas todos los eventos, puedes reconstruir el estado en cualquier momento, simplemente repitiendo la aplicación.

También tiene una consecuencia incómoda: cualquier error en los eventos se propaga al estado. Un evento perdido, duplicado o fuera de orden da un estado distinto. Por eso la consistencia de estado es un tema propio: comprobar que dos copias coinciden, o que el estado reconstruido a partir del registro coincide con el estado en vivo.

### Corregir sin borrar

A veces la fuente se equivoca y después lo reconoce. Hay dos tipos de cambio. Una **corrección** sustituye un dato por otro: «el gol fue del dorsal 9, no del 7». Una **retractación** anula: «el gol no cuenta». Lo importante es que el historial se conserva. No se borra el dato antiguo; se añade una nueva versión que lo reemplaza, con su propio tiempo de llegada.

¿Por qué conservar lo equivocado? Porque para auditar necesitamos saber qué mostraba el sistema en un instante dado, aunque después resultara incorrecto. Es la diferencia entre «qué pasó» y «qué sabíamos». Los dos son útiles, pero hay que mantenerlos separados.

### Mirar el futuro sin querer

La fuga de información hacia el pasado es el error estrella del análisis temporal. Ocurre cuando, para decidir en un instante, se usa algo que solo se conoció después. Casi nunca es deliberado. Suele colarse por una ordenación equivocada, por usar el dato corregido en lugar del original o por calcular un promedio con todo el partido en lugar de con lo visto hasta entonces.

El remedio es una regla: en cada instante de la prueba, solo entra lo que había llegado, por tiempo de llegada, hasta ese instante. Es una regla fácil de enunciar y exigente de cumplir, porque obliga a guardar cuándo llegó cada cosa y en qué versión.

### Medir para poder vigilar

Un sistema en vivo que no se mide es un sistema que falla en silencio. Las métricas básicas son pocas: cuántos eventos entran por segundo, cuántos se rechazan, cuántos se descartan por tardíos, qué latencia tienen en percentiles, cuántos huecos de secuencia hay y qué antigüedad tiene el último dato servido. Con ellas se construyen paneles y alertas.

La observabilidad también protege contra un peligro sutil: el sistema puede estar «verde», sin errores, mientras sirve datos viejos. Por eso se mide siempre la **antigüedad del dato**, no solo si el servicio responde. Un marcador que lleva diez minutos sin actualizarse es un marcador roto aunque el servidor funcione.

## Ejemplos guiados

Las cifras de estos ejemplos se comprobaron ejecutando código antes de escribirlas. Los datos son ficticios. Sigue cada paso con lápiz y papel y compara con el resultado final.

### Ejemplo 1: dos relojes, dos respuestas

Tenemos ocho eventos con su tiempo de evento y su tiempo de llegada, ambos en segundos desde el inicio del registro. Los pares (evento, llegada) son: (5, 7), (20, 21), (50, 52), (58, 75), (64, 65), (61, 90), (119, 121) y (70, 72). Queremos contar eventos en ventanas fijas de 60 segundos: la ventana 0 va de 0 a 59, la ventana 1 de 60 a 119 y la ventana 2 de 120 a 179.

Primer método, por tiempo de evento. Los tiempos 5, 20, 50 y 58 caen en la ventana 0, y los tiempos 64, 61, 119 y 70 caen en la ventana 1. Resultado: 4 y 4.

Segundo método, por tiempo de llegada. Las llegadas 7, 21 y 52 caen en la ventana 0. Las llegadas 75, 65, 90 y 72 caen en la ventana 1. La llegada 121 cae en la ventana 2. Resultado: 3, 4 y 1.

Las dos respuestas difieren. Por llegada, la ventana 0 tiene 3 eventos y existe una ventana 2 con uno. Por ocurrencia, ambas ventanas tienen 4 y no existe ventana 2. La causa son dos eventos: el que ocurrió en el segundo 58 y llegó en el 75, y el que ocurrió en el 119 y llegó en el 121, que cruzó la frontera. La verificación en Python con una división entera entre 60 da exactamente esos conteos.

```python
from collections import Counter
ev = [(5,7),(20,21),(50,52),(58,75),(64,65),(61,90),(119,121),(70,72)]
print(sorted(Counter(e // 60 for e, a in ev).items()))
print(sorted(Counter(a // 60 for e, a in ev).items()))
```

### Ejemplo 2: la marca de agua decide qué es tardío

Con los mismos eventos, procesamos en orden de llegada y usamos una tolerancia de 10 segundos. La marca de agua antes de cada evento es el mayor tiempo de evento visto hasta entonces, menos 10. Al principio no hay nada visto y la marca es menos 10, así que el primer evento es válido.

El orden de llegada es: 5, 20, 50, 64, 70, 58, 61 y 119 (por tiempo de evento, ordenados por la hora de llegada 7, 21, 52, 65, 72, 75, 90, 121). Cuando llega el evento de tiempo 58, el mayor visto era 70, así que la marca vale 60. Como 58 es menor que 60, ese evento es tardío. Cuando llega el de tiempo 61, la marca sigue en 60 y 61 no es menor, así que es válido. El de 119 también lo es.

Resultado: de ocho eventos, uno es tardío, el de tiempo 58. La lección es doble. Primero, con otra tolerancia el resultado cambia: con una tolerancia de 15, la marca habría sido 55 y el evento de 58 habría entrado. Segundo, que el evento sea tardío no significa que sea falso; significa que llegó después de que decidimos cerrar. Si lo descartamos, perdemos un dato real, y esa pérdida hay que contarla y vigilarla.

### Ejemplo 3: duplicados y corrección idempotente

Un feed envía mensajes con identificador, tipo y minuto. Llegan seis: (101, gol, 34), (102, tarjeta, 40), (101, gol, 34), (103, gol, 70), (102, tarjeta, 40) y otra vez (101, gol, 34).

Un contador ingenuo cuenta cada mensaje de tipo gol: los mensajes 101, 101, 103 y 101 son cuatro goles. Eso no es posible si solo hubo dos hechos distintos. Un procesador idempotente guarda los identificadores ya vistos. El primer 101 se aplica. El 102 se aplica pero no suma gol. El segundo 101 ya está visto y se ignora. El 103 se aplica. El segundo 102 se ignora. El tercer 101 se ignora. Resultado: dos goles.

El ejemplo muestra dos cosas. Una, que la protección es simple y eficaz. Otra, que depende de que el identificador sea fiable: si el reenvío del 101 hubiera llegado con otro identificador, habría contado como un gol nuevo. Por eso un contrato de feed debe decir cómo se asignan los identificadores y si son estables entre reintentos.

### Ejemplo 4: la latencia que el promedio esconde

Simulamos diez mil retrasos, en milisegundos, con una distribución asimétrica de mediana cercana a 80, con una semilla fija para poder repetirlo. El resultado es: media 96,3; mediana 80,2; percentil 95 de 217,5; percentil 99 de 322,6; máximo 703,4. Además, el 6,58 % de los eventos supera los 200 milisegundos.

Fíjate en lo que ocurre. La media, 96,3, es mayor que la mediana, 80,2, porque los casos lentos la arrastran hacia arriba. Un panel que muestre solo la media sugiere que casi todo ocurre alrededor de 96 milisegundos. Pero uno de cada veinte eventos tarda más de 217 y uno de cada cien más de 322. Si una función necesita datos en menos de 200 milisegundos, falla en alrededor de uno de cada quince eventos, un dato que la media no deja ver.

La verificación es sencilla: se ordenan los valores y se toma el que está en la posición 95 % para el percentil 95. Con otra semilla las cifras cambian ligeramente, y eso también es una lección: percentiles altos estimados con pocas muestras son inestables, por eso conviene simular muchas veces y usar muchas observaciones.

```python
import random, math
random.seed(58)
lat = sorted(random.lognormvariate(math.log(80), 0.6) for _ in range(10000))
print(round(lat[4999], 1), round(lat[9499], 1), round(lat[9899], 1))
```

### Ejemplo 5: detectar huecos con números de secuencia

Un feed numera sus mensajes. Los números recibidos son 1, 2, 3, 5, 6, 9 y 10. El rango esperado va del primero al último, es decir, del 1 al 10, o sea, diez mensajes. Los que faltan son el 4, el 7 y el 8: tres. La fracción perdida es 3 sobre 10, es decir, el 30 %.

Sabemos exactamente qué falta, así que podemos pedir un reenvío de esos tres. Pero hay un matiz: si el feed hubiera enviado un 11 que no llegó, no lo sabríamos, porque el último visto es el 10. Los huecos al final son invisibles hasta que llega algo posterior. Por eso se complementa con un latido (*heartbeat*): un mensaje periódico que dice «sigo vivo y el último número es tal». Con él se detecta también el silencio.

### Ejemplo 6: evaluar sin mirar el futuro

Queremos saber cuántos remates conocía el sistema en el segundo 100. Los remates, con su par (tiempo de evento, tiempo de llegada), son: (10, 12), (40, 41), (80, 83), (95, 108) y (99, 101).

Si filtramos por tiempo de evento menor o igual que 100, contamos los cinco. Pero eso es hacer trampa: dos de ellos, el de 95 y el de 99, ocurrieron antes del segundo 100 pero llegaron después (108 y 101). En el segundo 100 el sistema no los conocía. Si filtramos por tiempo de llegada menor o igual que 100, contamos tres: el de 10, el de 40 y el de 80.

La respuesta honesta es tres. La diferencia entre cinco y tres es el tamaño de la fuga de información. Si un modelo usa el cinco para decidir en el segundo 100, en una prueba parecerá mejor de lo que sería en tiempo real. La regla para evitarlo: reconstruir el pasado con el tiempo de llegada y las versiones tal como las vio el sistema.

### Ejemplo 7: un caso de análisis sin cifras

Un proveedor anuncia que «el feed tiene una latencia media de menos de un segundo». Analicemos la frase como se haría en una auditoría. Primero preguntamos: ¿media de qué? Si es la media, no nos dice nada sobre la cola. Pedimos percentiles. Segundo: ¿medida entre qué dos puntos? Puede ser desde que el hecho ocurre o desde que sale del servidor del proveedor. Son cosas muy distintas. Tercero: ¿medida cuándo y con qué volumen? Un promedio de un día tranquilo no describe una final.

Cuarto: ¿qué garantías hay sobre duplicados, orden y pérdidas? Una latencia baja con pérdidas ocasionales puede ser peor que una latencia algo mayor sin pérdidas. Quinto: ¿cómo se compara con nuestra propia medición? La confianza se apoya en medir uno mismo. El resultado del análisis no es «el proveedor miente», sino «la frase, sola, no permite decidir»: faltan definiciones, percentiles y un periodo de medición. Este método se transfiere a cualquier afirmación técnica de un proveedor.

## Errores frecuentes y malentendidos

**«La hora de llegada es la hora del evento.»** Es el error más extendido. Funciona mientras todo va bien y falla justo cuando importa. Corrígelo guardando siempre las dos horas y decidiendo explícitamente cuál se usa.

**«El promedio describe el retraso.»** Ya vimos que la cola larga lo desmiente. Mira siempre percentiles altos y, si puedes, el histograma completo.

**«Si no hay errores, los datos están bien.»** Un sistema puede no lanzar ningún error y servir datos viejos, incompletos o duplicados. La salud técnica no equivale a la calidad del dato. Mide la antigüedad y la completitud.

**«Un duplicado es un dato nuevo.»** Si el identificador se repite, es el mismo hecho. Pero cuidado con el error contrario: dos hechos distintos pueden parecerse mucho, como dos faltas en el mismo minuto, y no deben fusionarse solo por parecerse.

**«Los eventos tardíos son basura.»** No lo son: son datos reales que llegaron fuera de plazo. Descartarlos sin contarlos esconde la pérdida. Lo prudente es registrarlos, medirlos y decidir con conocimiento qué hacer.

**«Corregir es borrar.»** Para auditar, el historial de versiones debe conservarse. Sobrescribir sin guardar la versión anterior impide reconstruir lo que se sabía.

**«Los relojes de dos máquinas coinciden.»** Rara vez lo hacen del todo. Hay desfases pequeños que, sumados, producen órdenes imposibles. No compares horas de fuentes distintas sin pensar en el error de reloj.

**«La prueba salió muy bien, luego el modelo es bueno.»** Si la prueba usó datos limpios en lugar de datos tal como llegaron, el resultado se infla. Sospecha de los resultados demasiado buenos y busca la fuga.

**«Más alertas, más seguridad.»** Demasiadas alertas crean fatiga y se ignoran. Una alerta debe ser rara, clara y accionable.

**«La IA o un método sofisticado puede adivinar lo que viene en un sorteo.»** Este bloque no trata de eso, pero conviene decirlo: ni la inteligencia artificial ni la computación cuántica predicen sorteos genuinamente aleatorios. Cuidar la calidad temporal de los datos no convierte el azar en previsible.

**«Estas técnicas sirven para sacar ventaja comercial.»** El bloque es de ingeniería y auditoría. No ofrece recomendaciones de apuesta ni instrucciones para operar, y los casos son ficticios.

## Glosario bilingüe

- **Evento / event**: registro de que algo ocurrió en un momento dado.
- **Flujo de eventos / event stream**: sucesión potencialmente interminable de eventos.
- **Feed / feed**: canal por el que llegan los eventos de una fuente.
- **Tiempo de evento / event time**: instante en que ocurrió el hecho.
- **Tiempo de procesamiento / processing time**: instante en que el sistema atiende el evento.
- **Latencia / latency**: tiempo entre que ocurre un evento y está disponible.
- **Percentil / percentile**: valor bajo el cual queda un porcentaje dado de las observaciones.
- **Cola larga / long tail**: presencia de valores extremos poco frecuentes pero muy grandes.
- **Orden total / total order**: ordenación en la que cualquier par de eventos se puede comparar.
- **Número de secuencia / sequence number**: contador que una fuente incrementa en cada mensaje.
- **Marca de agua / watermark**: estimación del instante hasta el cual se ha recibido todo.
- **Dato tardío / late data**: evento que llega después de la marca de agua.
- **Ventana fija / tumbling window**: intervalo de tiempo que no se solapa con los demás.
- **Ventana deslizante / sliding window**: intervalo que avanza en pasos menores que su tamaño.
- **Ventana de sesión / session window**: intervalo que se cierra tras un periodo de inactividad.
- **Idempotencia / idempotency**: propiedad de una operación que repetida no cambia el resultado.
- **Duplicado / duplicate**: el mismo evento recibido más de una vez.
- **Corrección / correction**: nueva versión que sustituye un dato anterior.
- **Retractación / retraction**: anulación de un dato previamente emitido.
- **Estado / state**: resumen actual obtenido al aplicar los eventos.
- **Contrato de feed / feed contract**: descripción acordada de campos, unidades y garantías.
- **Deriva / drift**: cambio con el tiempo en el comportamiento o el significado de los datos.
- **Observabilidad / observability**: capacidad de conocer el estado interno a partir de lo que el sistema expone.
- **Latido / heartbeat**: mensaje periódico que indica que la fuente sigue activa.
- **Fuga de información / data leakage**: uso, al evaluar, de datos que no existían aún en ese instante.
- **Lote / batch**: procesamiento de un conjunto de datos ya completo.
- **Streaming / stream processing**: procesamiento a medida que llegan los datos.
- **Desfase de reloj / clock skew**: diferencia entre los relojes de dos máquinas.

## Al terminar podrás

- Explicar con tus palabras la diferencia entre tiempo de evento, de emisión y de procesamiento, y decir cuándo usar cada uno.
- Describir la latencia como una distribución y justificar por qué se miran percentiles y no solo el promedio.
- Calcular una marca de agua con una tolerancia dada y decidir qué eventos son tardíos.
- Elegir entre ventanas fijas, deslizantes y de sesión según la pregunta que quieras responder.
- Diseñar un procesamiento idempotente con identificadores únicos y explicar sus límites.
- Detectar huecos con números de secuencia y explicar por qué hace falta un latido.
- Distinguir una corrección de una retractación y conservar el historial de versiones.
- Reconstruir lo que sabía un sistema en un instante, sin fuga de información del futuro.
- Proponer métricas y alertas razonables para vigilar un feed.
- Aplicar principios de minimización de datos a un flujo que contiene información de personas.
- Analizar con método una afirmación técnica de un proveedor, sin aceptarla ni rechazarla a ciegas.

## El hilo entre las clases

Si miras el bloque de lejos, verás una sola historia contada en tres actos. En el primer acto, **el mundo ocurre y nosotros lo vemos con retraso**. Aquí viven los flujos, la latencia, el orden temporal y los datos tardíos. La enseñanza de este acto es que lo que vemos no es lo que pasó, sino lo que nos llegó.

En el segundo acto, **construimos una imagen del mundo con lo que nos llega**. Aquí viven el estado del partido, las ventanas, las marcas de agua, los duplicados y las correcciones. La enseñanza es que esa imagen se construye con reglas, y que cada regla es una decisión con un coste: esperar más o menos, descartar o corregir, fusionar o no.

En el tercer acto, **comprobamos que la imagen es honesta**. Aquí viven la integridad, los contratos, la pérdida y recuperación, la consistencia, la observabilidad, la validación sin futuro y la protección de datos. La enseñanza es que no basta con construir: hay que verificar, vigilar y poder demostrar después qué se sabía en cada momento.

Los tres actos se enlazan por una pregunta que se repite en todas las clases: **¿qué sabíamos, y desde cuándo?** Esa pregunta es el hilo. La latencia dice cuándo pudimos saberlo. El orden dice en qué secuencia. La marca de agua dice cuánto esperamos. La idempotencia dice que repetir no cambia lo que sabemos. Las correcciones dicen que lo que sabíamos pudo estar mal. La validación sin futuro exige no usar lo que aún no sabíamos. Y la observabilidad nos avisa cuando dejamos de saber con la calidad de siempre.

Hay también un hilo con los bloques previos. De B26 viene la idea de proceso que evoluciona y de distribución de los tiempos. De B56 viene el significado de los datos deportivos. De B72 viene la disciplina de calidad, esquemas y almacenamiento. Aquí se juntan en un problema donde el tiempo es la variable principal.

## Debates abiertos y límites

Este bloque tiene límites honestos que conviene reconocer. El primero es que **no existe una tolerancia correcta** para las marcas de agua. Cada elección es un compromiso entre rapidez y completitud, y depende de lo que cuesta equivocarse en cada dirección. Los ingenieros discuten, con razón, cuál es el punto de equilibrio en cada caso.

El segundo es el debate entre **procesar por lotes o en flujo**. Hay quien defiende que casi todo se puede hacer por lotes con buena planificación, y quien sostiene que la inmediatez es esencial. La realidad suele ser híbrida: un resultado rápido y provisional por flujo, y uno definitivo después por lotes. Cuando los dos difieren, hay que decidir cuál manda y comunicarlo.

El tercero es la dificultad de **garantizar «exactamente una vez»**. Muchos sistemas ofrecen «al menos una vez» y delegan en la idempotencia. Qué garantías se pueden prometer realmente depende del diseño y de la vigencia de la tecnología concreta, que debe consultarse en su documentación oficial.

El cuarto es la **tensión entre transparencia y privacidad**. Para auditar conviene conservar todo; para proteger a las personas conviene conservar lo mínimo. Dónde está el equilibrio depende de la jurisdicción y de la norma vigente, y debe verificarse con la fuente primaria, no darse por supuesto.

El quinto es un límite del propio método: **nada de lo que se aprende aquí hace predecible un sorteo aleatorio**. Mejorar la calidad temporal de los datos mejora la honestidad del análisis, no la capacidad de adivinar. Y el sexto, un límite de alcance: las normas sobre datos en directo, sobre integridad de competiciones y sobre uso de datos deportivos varían según el país y cambian con el tiempo. Este bloque enseña a leerlas, no las resume.

## Cómo estudiar el bloque

Lee primero esta guía entera, sin prisa, para tener el panorama. Luego sigue las clases en el orden de la tabla, no en el de los identificadores. En cada una, repite el mismo ritual de cuatro pasos.

Primero, **predice**. Antes de leer un ejemplo, escribe qué crees que saldrá. Segundo, **calcula a mano** un caso pequeño, con cinco o diez eventos, como los de los ejemplos. Tercero, **comprueba con código**: reproduce el cálculo en Python y compara. Cuarto, **rompe el caso**: cambia la tolerancia, duplica un mensaje, retrasa otro, y observa qué se estropea.

Un truco muy útil es llevar un cuaderno de tres columnas para cada evento: qué pasó, cuándo ocurrió y cuándo lo supiste. Al cabo de unos días verás el tiempo de otra manera. Otro truco es inventar tus propios incidentes: «¿qué pasa si el feed se cae treinta segundos?», «¿y si el reloj de la fuente se adelanta cinco?». Responderlas con tus palabras vale más que releer.

Para repasar, usa la autoevaluación del bloque. Contesta primero sin mirar, y solo después lee la respuesta. Si fallas una pregunta, no te limites a copiar la solución: explica por qué tu razonamiento no funcionaba. Dedica al menos una sesión entera a las ideas de la segunda fase, porque son las que más cuestan. Y, siempre que puedas, explícaselas a otra persona: si no logras explicar una marca de agua con una analogía, todavía no la dominas.

Respecto al ritmo, un reparto razonable es una o dos clases por sesión en la primera fase y una por sesión en la segunda. No hace falta correr: el valor está en que las ideas se asienten, porque cada una se apoya en las anteriores. Y recuerda que las clases del bloque son fichas por desarrollar: mientras tanto, esta guía y los ejemplos son tu material principal.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones a la vez. Has recorrido las veinticuatro clases en su secuencia, con los ejercicios hechos. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los problemas siguientes.

Dado un pequeño registro de eventos con su tiempo de evento y de llegada, cuentas por ventana con cada reloj y explicas la diferencia. Dada una tolerancia, calculas la marca de agua y señalas los eventos tardíos. Con un conjunto de mensajes repetidos, produces un resultado idempotente. Con números de secuencia, localizas los huecos y propones cómo recuperarlos. Con un registro de eventos y de versiones, reconstruyes lo que sabía el sistema en un instante dado y justificas por qué la respuesta honesta difiere de la «limpia». Y ante una afirmación de un proveedor sobre latencia o fiabilidad, enumeras las preguntas que habría que hacer.

Una nota sobre el estado del proyecto. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Akidau, T., Chernyak, S. y Lax, R., *Streaming Systems*, libro sobre procesamiento de flujos que trata, entre otros temas, el tiempo de evento, las marcas de agua y las ventanas. Consulta en línea no verificada de la edición concreta.
- Kleppmann, M., *Designing Data-Intensive Applications*, obra de referencia sobre sistemas de datos, flujos, orden y consistencia. Consulta en línea no verificada de la edición concreta.
- Lamport, L., «Time, Clocks, and the Ordering of Events in a Distributed System», artículo clásico sobre el orden causal y los relojes en sistemas distribuidos. Consulta en línea no verificada.
- Documentación oficial de los sistemas de procesamiento de flujos que uses (por ejemplo, Apache Flink o Apache Kafka) sobre tiempo de evento, marcas de agua y garantías de entrega. Consulta en línea no verificada de la versión vigente.
- Textos legales y reglamentarios sobre protección de datos personales de tu jurisdicción: deben consultarse en la fuente primaria y en su versión vigente. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B57 Modelos deportivos](../B57/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B59 eSports y virtuales →](../B59/README.md)**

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
