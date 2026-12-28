<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 85 — Ciencia autónoma supervisada

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1247 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1247-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B84 IA adversarial y robustez](../B84/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B86 Fundamentos cuánticos →](../B86/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 85 — Ciencia autónoma supervisada](../../assets/diagramas/bloques/B85.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque habla de una pregunta muy actual: qué pasa cuando una parte del trabajo científico la hace un programa que actúa solo. Un agente de inteligencia artificial puede leer artículos, proponer una hipótesis, escribir el código de un experimento, ejecutarlo y redactar un borrador. Eso ahorra tiempo. También abre una puerta a errores nuevos, porque un programa que no se cansa puede equivocarse miles de veces por hora sin que nadie lo note.

La palabra clave del título es «supervisada». No estudiamos cómo dejar a una máquina haciendo ciencia sin control. Estudiamos lo contrario: qué controles hacen falta para que el trabajo automatizado merezca confianza. Esos controles no son nuevos. Vienen de la buena práctica científica de siempre: formular hipótesis que se puedan refutar, anotar el plan antes de mirar los datos, registrar todo lo que se hizo, repetir los resultados con otras manos y publicar también lo que no salió. Lo nuevo es aplicarlos a un sistema que trabaja deprisa y a gran escala.

El bloque recorre ese camino en veintiséis clases. Primero están las ideas centrales: hipótesis, prerregistro, diseño experimental, agentes críticos, registro de experimentos, proveniencia, resultados nulos, replicación, publicación y gobernanza. Después vienen dieciséis clases de profundización que afinan cada pieza y añaden otras: tamaño de muestra, control de varias hipótesis a la vez, auditoría de citas generadas por IA, ética y autoría, límites de autonomía e informe de reproducibilidad.

Conviene fijar desde el principio una distinción que atraviesa todo el bloque. Una cosa es una **teoría**, es decir, una explicación general que se puede discutir. Otra es una **simulación**, un experimento hecho dentro de un ordenador con reglas que nosotros escribimos. Otra es un **resultado experimental**, obtenido midiendo algo del mundo. Y otra muy distinta es una **afirmación comercial**, que suele venderse como si fuera lo anterior sin serlo. Un agente puede mezclar las cuatro sin avisar. Una persona que supervisa debe separarlas siempre.

Hay también una advertencia que el programa repite en muchos bloques. Ni la inteligencia artificial ni la computación cuántica predicen sorteos genuinamente aleatorios. Un agente puede encontrar «patrones» en una serie de sorteos, y casi siempre serán ruido interpretado como señal. Lo veremos como un caso de estudio de lo que un supervisor debe desconfiar, y siempre comparando con una línea base clásica, es decir, con el método sencillo de toda la vida contra el que se mide cualquier novedad.

Este documento es una guía de estudio. Explica con calma lo que se aprende en las clases, cómo se conectan y qué se espera que domines al final. Puedes leerlo entero o saltar a una sección cuando lo necesites. Sobre el estado del trabajo: el temario está revisado, pero las veintiséis clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Por eso nada de lo que sigue debe leerse como una clase terminada o revisada por una persona independiente.

## Por qué está en ese lugar de la ruta

El bloque tiene tres prerrequisitos, y cada uno aporta una pieza distinta. De [B77](../B77/README.md), «Evaluación predictiva», viene la idea de que un modelo no se juzga por lo bien que explica los datos que ya vio, sino por lo bien que predice datos nuevos. Esa idea es la base de la replicación: un resultado vale cuando sobrevive a datos que no se usaron para construirlo.

De [B80](../B80/README.md), «Agentes de investigación», viene el conocimiento de qué es un agente, cómo se le dan herramientas y cómo encadena pasos. Sin eso, la palabra «autónomo» sería un misterio. Con eso, sabemos que un agente es un programa con un objetivo, unas herramientas y un bucle de acciones, y que cada paso del bucle puede fallar.

De [B98](../B98/README.md), «Ética y metodología», vienen las reglas del juego limpio: honestidad con los datos, reconocimiento de la autoría, cuidado con el daño posible y transparencia sobre las limitaciones. Esas reglas no son un adorno al final. Son la razón de que el resto de controles existan.

La justificación del bloque dice que la ciencia asistida exige controles de independencia, falsabilidad y evaluación de evidencia. Léela como tres preguntas. Independencia: ¿quien revisa es realmente distinto de quien produjo? Falsabilidad: ¿hay alguna observación que habría hecho cambiar de idea? Evidencia: ¿cuánta fuerza tienen los datos, una vez descontado el azar y el sesgo de selección?

Está tan avanzado en la ruta porque necesita casi todo lo anterior a la vez. Usa probabilidad para entender el azar, estadística para diseñar experimentos, programación para registrar lo hecho y criterio ético para decidir hasta dónde se confía en una máquina. Después de este bloque, quien lee un informe generado con ayuda de IA tiene una lista de preguntas útiles que hacer antes de creerlo.

## Antes de empezar

Necesitas tener claros algunos conceptos de los bloques anteriores. Uno es el valor p: la probabilidad de ver un resultado tan extremo como el observado si en realidad no hubiera efecto. Otro es el nivel de significación, que se escribe con la letra griega alfa y suele fijarse en 0,05. Otro es la potencia, la probabilidad de detectar un efecto que sí existe. Los repasamos cuando aparezcan, pero conviene que no te suenen por primera vez aquí.

Necesitas también una idea clara de qué es una semilla aleatoria. Un ordenador no produce azar de verdad: produce números que lo parecen mediante una fórmula, y esa fórmula arranca de un valor inicial llamado semilla. Si se guarda la semilla, la simulación se puede repetir idénticamente. Esa propiedad es oro para la reproducibilidad.

Los ejemplos de código del bloque son cortos y están en Python. Usan solo la biblioteca estándar: el módulo de estadística para la distribución normal, el de números aleatorios y el de huellas criptográficas. No hace falta programar bien; basta con leer la salida y compararla con tus cuentas. Todas las cifras que verás se calcularon ejecutando ese código antes de escribirlas.

Una nota sobre los datos. Todos los casos del bloque son ficticios o sintéticos. No hay datos personales, no hay conexiones a servicios reales y no hay recomendaciones de ningún tipo para apostar o invertir. Cuando se mencione un método o una norma de publicación, lo haremos como concepto y te diremos qué conviene verificar en fuente primaria, porque las reglas concretas cambian con el tiempo y con el lugar.

Por último, un hábito mental. Cada vez que un texto diga «el agente descubrió», pregúntate quién eligió la pregunta, quién revisó el resultado y qué se habría visto si la hipótesis fuera falsa. Ese hábito es la mitad del bloque.

## Mapa del bloque

Las veintiséis clases se agrupan en dos fases. La fase de núcleo conceptual tiene diez clases y fija las ideas básicas. La fase de profundización y transferencia tiene dieciséis y las lleva a situaciones más concretas. Se puede pensar el bloque como un ciclo con siete etapas y varias puertas de aprobación humana, como el que muestra la primera figura.

![Ciclo de siete etapas con tres puertas de aprobación humana y un registro de proveniencia](../../assets/diagrams/B85/01-ciclo-supervisado.svg)

La figura se lee de izquierda a derecha. Las etapas son: hipótesis, prerregistro, diseño, ejecución, crítica, verificación e informe. Los rombos amarillos son puertas: puntos donde el proceso se detiene hasta que una persona dice que sí. Debajo, la franja verde recuerda que todo lo que ocurre en las etapas queda anotado en un registro. Las dos tarjetas inferiores resumen lo que se decide en cada puerta y qué hacer si algo falla. Lo importante es que la autonomía del agente ocurre entre puertas, nunca a través de ellas.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas significan «ayuda a entender a».

```mermaid
flowchart TD
  H[Hipótesis falsables] --> P[Prerregistro]
  P --> D[Diseño y tamaño de muestra]
  D --> M[Control de múltiples hipótesis]
  D --> A[Agentes proponentes y críticos]
  A --> R[Registro de experimentos]
  R --> V[Proveniencia y linaje]
  V --> N[Resultados nulos]
  N --> RP[Replicación]
  RP --> PB[Publicación]
  M --> N
  PB --> G[Gobernanza]
  G --> L[Límites de autonomía]
  RP --> VR[Verificación de resultados]
  V --> BIB[Revisión bibliográfica y citas de IA]
  G --> E[Ética y autoría]
  VR --> I[Informe de reproducibilidad]
  L --> I
```

Los tres bloques de ideas del mapa son estos. El primero va de la hipótesis al diseño: qué se afirma, qué se promete hacer y con cuántos datos. El segundo trata de la ejecución con agentes: quién propone, quién critica, qué se anota y de dónde viene cada dato. El tercero trata de lo que ocurre después: qué se hace con los resultados, incluso los que no gustan, cómo se repiten, cómo se publican y quién responde por ellos.

La segunda figura no es un mapa de clases sino un ejemplo numérico que sirve de motivación para todo el bloque. Se verá con detalle en los conceptos clave, pero conviene mirarla ya.

![Embudo de mil hipótesis ficticias: cien verdaderas, novecientas nulas, ochenta aciertos y cuarenta y cinco falsos positivos](../../assets/diagrams/B85/02-embudo-de-hallazgos.svg)

En este caso inventado se parte de mil hipótesis candidatas. Cien describen un efecto real y novecientas no. Con una potencia del ochenta por ciento se detectan ochenta de las cien reales. Con un nivel de significación del cinco por ciento, cuarenta y cinco de las novecientas nulas parecen hallazgos por pura suerte. Aparecen entonces ciento veinticinco «hallazgos», y solo ochenta, el sesenta y cuatro por ciento, son verdaderos. Si el agente prueba muchas hipótesis sin control, ese porcentaje cae más aún. De ahí nace la necesidad de todo lo que viene: prerregistrar, corregir por comparaciones múltiples, replicar.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B85-C01 — Hipótesis](B85-C01.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C02 — Prerregistro](B85-C02.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C03 — Diseño experimental](B85-C03.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C04 — Agentes críticos](B85-C04.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C05 — Registro de experimentos](B85-C05.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C06 — Proveniencia](B85-C06.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C07 — Resultados nulos](B85-C07.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C08 — Replicación](B85-C08.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C09 — Publicación](B85-C09.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C10 — Gobernanza](B85-C10.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C11 — Formulación de hipótesis falsables](B85-C11.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C12 — Prerregistro de experimentos](B85-C12.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C13 — Diseño y tamaño de muestra](B85-C13.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C14 — Agentes proponentes y críticos](B85-C14.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C15 — Control de múltiples hipótesis](B85-C15.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C16 — Registro de configuraciones](B85-C16.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C17 — Linaje de datos y resultados](B85-C17.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C18 — Resultados nulos y publicación](B85-C18.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C19 — Replicación independiente](B85-C19.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C20 — Revisión bibliográfica reproducible](B85-C20.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C21 — Auditoría de citas de IA](B85-C21.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C22 — Verificación de resultados](B85-C22.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C23 — Ética y autoría](B85-C23.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C24 — Límites de autonomía](B85-C24.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C25 — Gobernanza y aprobación humana](B85-C25.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
| [B85-C26 — Informe de reproducibilidad](B85-C26.md) | 📝 ficha (por desarrollar) | B77, B80, B98 |
<!-- clases:fin -->

Esta tabla la genera un script a partir del manifiesto del currículo. Indica en qué estado real está cada clase. Si no aparece como desarrollada, es una ficha por desarrollar: su tema está revisado y la guía siguiente lo explica, pero la clase como tal está pendiente.

## Clase por clase

Cada ficha cuenta qué pregunta responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Describen lo que se estudia, no clases ya escritas.

### B85-C01 — Hipótesis

La pregunta de esta clase es qué es exactamente una hipótesis y en qué se diferencia de una corazonada o de una descripción. La idea central es que una hipótesis científica afirma algo sobre el mundo que podría resultar falso. «Esta moneda está cargada» no basta, porque no dice cómo ni cuánto. «La probabilidad de cara de esta moneda es mayor que 0,5» ya se puede contrastar con lanzamientos. Un ejemplo breve: un agente observa que una serie de resultados ficticios sube y baja, y propone «hay un ciclo de siete pasos». Para que sea una hipótesis hay que decir qué datos nuevos la refutarían. Lo que más cuesta es resistir la tentación de formular la hipótesis después de ver los datos. Esta clase abre el bloque y se conecta con C02, porque el prerregistro congela la hipótesis, y con C11, que la afina.

### B85-C02 — Prerregistro

Aquí se pregunta qué se gana anotando el plan antes de mirar los datos. La idea central es que el prerregistro es un documento fechado donde se declara la hipótesis, las variables, el tamaño de muestra y el análisis que se hará. Después, nadie puede cambiar el análisis hasta que salga el resultado que más le conviene. Piensa en apostar a qué lado caerá una moneda antes de lanzarla, no después. Un ejemplo: antes de ejecutar mil simulaciones, el agente guarda un texto que dice «compararé la media de A y B con una prueba de dos colas y alfa igual a 0,05». Lo que cuesta es aceptar que algunas decisiones razonables no se pueden improvisar. Se conecta con C12, que lo detalla, y con C07, porque los análisis exploratorios se declaran como tales.

### B85-C03 — Diseño experimental

La pregunta es cómo organizar un experimento para que sus conclusiones valgan algo. La idea central es que un buen diseño separa lo que se quiere medir de lo que podría confundirse con ello. Para eso se usan grupos de comparación, asignación al azar, controles y, cuando es posible, medición ciega. Un ejemplo breve: para comparar dos versiones de un algoritmo de ciencia automática, ambas deben probarse con los mismos datos y las mismas semillas, no una en un día y otra en otro. Lo que cuesta es pensar en las explicaciones alternativas antes de empezar. Esta clase se apoya en C01 y C02 y alimenta a C13, donde se calcula cuántos datos hacen falta.

### B85-C04 — Agentes críticos

Se pregunta quién revisa el trabajo de un agente y por qué ese revisor no debería ser una copia del primero. La idea central es que un agente crítico recibe la tarea de buscar fallos: hipótesis vagas, fugas de datos, comparaciones injustas, conclusiones que exceden la evidencia. Su valor depende de su independencia. Si el crítico comparte modelo, instrucciones y sesgos con el proponente, tenderá a darle la razón. Un ejemplo: el proponente dice «el método mejora un 12 por ciento» y el crítico pregunta con qué línea base se comparó. Cuesta entender que un crítico también puede equivocarse, y que ninguno sustituye a una persona. Se conecta con C14, que lo amplía, y con C10.

### B85-C05 — Registro de experimentos

La pregunta es qué debe anotarse para poder repetir un experimento mañana, o el año que viene. La idea central es que cada ejecución deja una ficha con la fecha, la versión del código, los parámetros, la semilla, los datos usados y el resultado. Sin esa ficha, un hallazgo es una anécdota. Un ejemplo breve: dos ejecuciones con la misma configuración pero distinta semilla dan resultados distintos, y solo el registro permite saber por qué. Lo que cuesta es la disciplina de anotar también las ejecuciones fallidas. Esta clase conecta con C06, porque el registro alimenta la proveniencia, y con C16, que se centra en las configuraciones.

### B85-C06 — Proveniencia

Se pregunta de dónde viene cada dato y cada cifra de un informe. La idea central es que la proveniencia es la historia completa de un resultado: qué datos de partida, qué transformaciones, qué código y qué personas o agentes intervinieron. Es como la etiqueta de origen de un alimento, pero para la información. Un ejemplo: una tabla del informe se puede rastrear hasta un archivo concreto, identificado por su huella criptográfica, y hasta el programa que lo generó. Cuesta porque los datos se copian, se limpian y se mezclan, y cada paso puede romper la cadena si nadie lo anota. Se conecta con C05 y con C17, donde se estudia el linaje.

### B85-C07 — Resultados nulos

La pregunta es qué hacer cuando el experimento no encuentra nada. La idea central es que un resultado nulo no es un fracaso: es información. Dice que, con ese diseño y esa muestra, no se detectó un efecto de cierto tamaño. Un ejemplo breve: tras repetir el análisis con la muestra planeada, la diferencia entre grupos queda dentro de lo que produce el azar. Lo difícil es distinguir «no hay efecto» de «no había datos suficientes para verlo». Si se esconden los nulos, la literatura queda sesgada hacia lo llamativo. Esta clase se conecta con C13, que trata de la potencia, y con C18, donde se discute cómo publicarlos.

### B85-C08 — Replicación

Se pregunta si otra persona, con otros datos o con el mismo método, obtiene lo mismo. La idea central es distinguir dos cosas. Reproducir es rehacer el análisis con los mismos datos y el mismo código. Replicar es repetir el estudio con datos nuevos. Un ejemplo: un agente informa de una diferencia en una simulación; una réplica ejecuta la misma simulación con otras semillas y comprueba que la diferencia se mantiene. Lo que cuesta es aceptar que una réplica fallida es un dato valioso, no una ofensa. Esta clase usa lo aprendido en B77 sobre datos nuevos y se continúa en C19.

### B85-C09 — Publicación

La pregunta es qué significa publicar bien un resultado generado con ayuda de una máquina. La idea central es que publicar es hacer algo comprobable y citable, no solo visible. Un buen informe indica qué se hizo, con qué datos, con qué limitaciones y qué partes produjo un sistema automático. Un ejemplo breve: en lugar de afirmar «el método funciona», se escribe «en la simulación descrita, con estas semillas, el método redujo el error medio de 0,42 a 0,37». Cuesta resistir el lenguaje inflado. Se conecta con C07 y C18 por los resultados nulos y con C23 por la autoría.

### B85-C10 — Gobernanza

Se pregunta quién decide qué puede hacer un agente científico y quién responde si algo sale mal. La idea central es que la gobernanza es el conjunto de reglas, roles y registros que ponen límites claros: qué se aprueba antes, qué se puede automatizar, quién firma. Un ejemplo: un laboratorio decide que ningún agente envía un manuscrito sin aprobación de una persona con nombre y apellido. Lo que cuesta es pasar de la buena intención a reglas verificables. Se conecta con C24, sobre límites de autonomía, y con C25, sobre aprobación humana.

### B85-C11 — Formulación de hipótesis falsables

Esta clase profundiza en cómo escribir hipótesis que de verdad se puedan refutar. La pregunta es cómo pasar de una idea vaga a un enunciado con condiciones de fallo. La idea central es el criterio de falsabilidad: una afirmación es científica en la medida en que prohíbe algunos resultados posibles. Un ejemplo breve: «la regularización ayuda» no prohíbe nada; «con 200 datos, la regularización reduce el error de validación al menos un 5 por ciento» sí. Cuesta fijar de antemano el umbral. Se conecta con C01, que introdujo la idea, y con C12, que la registra.

### B85-C12 — Prerregistro de experimentos

Aquí se baja al detalle de redactar un prerregistro útil. La pregunta es qué campos son imprescindibles. La idea central es que el documento debe permitir que un tercero reconstruya el análisis sin adivinar: hipótesis, variables, criterios de exclusión de datos, tamaño de muestra, prueba estadística y regla para decidir. Un ejemplo: se anota que se descartarán las ejecuciones que no terminen, y se explica por qué. Cuesta anticipar los imprevistos; por eso se admite una sección de desviaciones, donde se explican los cambios con honestidad. Se conecta con C02 y C16.

### B85-C13 — Diseño y tamaño de muestra

La pregunta es cuántos datos hacen falta para que el experimento pueda detectar lo que interesa. La idea central es la potencia: la probabilidad de detectar un efecto real de cierto tamaño. Con muy pocos datos, un efecto real pasa desapercibido; con demasiados, hasta diferencias sin importancia salen significativas. Un ejemplo con cifras, que se resuelve más abajo: para distinguir una proporción de 0,30 de otra de 0,40 con alfa de 0,05 y potencia de 0,80 hacen falta unos 356 datos por grupo. Cuesta elegir el efecto mínimo que importa. Se conecta con C03 y C07.

### B85-C14 — Agentes proponentes y críticos

Esta clase estudia el reparto de papeles entre agentes. La pregunta es cómo organizar un diálogo entre uno que propone y otro que objeta sin que se pongan de acuerdo por inercia. La idea central es que la crítica útil es específica, verificable y viene con una prueba que pueda ejecutarse. Un ejemplo breve: el crítico no dice «parece débil», sino «repite el experimento con otras diez semillas y reporta el rango». Cuesta diseñar la independencia: distintos modelos, distintas instrucciones, acceso limitado a lo que el otro dijo. Se conecta con C04, con C15 y con C22.

### B85-C15 — Control de múltiples hipótesis

La pregunta es qué ocurre cuando se prueban muchas hipótesis a la vez. La idea central es que cada prueba tiene su propia probabilidad de falso positivo, y esas probabilidades se acumulan. Con veinte pruebas independientes y alfa de 0,05, la probabilidad de encontrar al menos un falso positivo es del 64 por ciento. Existen correcciones, como las de Bonferroni, Holm y Benjamini-Hochberg, que se calculan paso a paso en los ejemplos. Cuesta decidir cuál usar según el objetivo. Un agente que explora sin parar es el caso extremo. Se conecta con C02, C13 y C18.

### B85-C16 — Registro de configuraciones

Esta clase se centra en un detalle que arruina muchos experimentos: la configuración. La pregunta es qué parámetros, versiones y entornos deben fijarse y guardarse. La idea central es tratar la configuración como un dato más, con su propia huella. Un ejemplo: dos archivos de configuración que difieren solo en la semilla producen huellas totalmente distintas, y así el cambio no pasa inadvertido. Cuesta mantener el orden cuando se hacen cambios rápidos. Se conecta con C05, con C06 y con C26, porque el informe final se apoya en este registro.

### B85-C17 — Linaje de datos y resultados

La pregunta es cómo seguir la pista de un resultado hasta sus datos de origen, paso a paso. La idea central es el grafo de linaje: cada archivo derivado apunta a los archivos de los que salió y al programa que lo produjo. Un ejemplo breve: una figura del informe se asocia a una tabla, la tabla a un script, el script a una versión del código y a unos datos con huella conocida. Cuesta cuando los datos pasan por varias manos o por varios agentes. Se conecta con C06, que presentó la idea, y con C22, porque verificar exige poder seguir el rastro.

### B85-C18 — Resultados nulos y publicación

Aquí se une lo aprendido sobre los nulos con la manera de darlos a conocer. La pregunta es cómo evitar el sesgo de publicación, es decir, que solo se difundan los resultados llamativos. La idea central es que un nulo bien diseñado se informa con su intervalo de confianza, su potencia y su contexto. Un ejemplo: «no se detectó diferencia mayor de 0,05 con una muestra de 400 por grupo». Cuesta que los sistemas de incentivos premian la novedad. Se conecta con C07, C09 y C19.

### B85-C19 — Replicación independiente

La pregunta es qué hace que una réplica sea de verdad independiente. La idea central es que no basta con repetir: hay que variar quién lo hace, con qué código y con qué datos, de manera que un error de la versión original no se repita sin querer. Un ejemplo breve: una segunda persona reimplementa el análisis desde el prerregistro, sin mirar el código original, y compara. Cuesta el trabajo extra y la posibilidad de discrepar. Se conecta con C08 y con C22.

### B85-C20 — Revisión bibliográfica reproducible

Se pregunta cómo hacer una revisión de la literatura que otra persona pueda repetir. La idea central es documentar la estrategia de búsqueda: dónde se buscó, con qué términos, en qué fecha y con qué criterios se incluyó o excluyó cada fuente. Un agente puede ayudar a cribar, pero no debe decidir en silencio. Un ejemplo: se guarda la lista de resultados con su fecha y las razones de cada exclusión. Cuesta aceptar que cada búsqueda es una fotografía de un momento. Se conecta con C21, porque las citas dudosas se detectan aquí.

### B85-C21 — Auditoría de citas de IA

La pregunta es cómo comprobar que las referencias que escribe un modelo existen y dicen lo que se les atribuye. La idea central es que un modelo de lenguaje puede producir citas verosímiles pero inventadas, con autores y títulos que suenan bien. La auditoría consiste en localizar cada fuente en un catálogo, leer el pasaje citado y confirmar que respalda la frase. Un ejemplo breve: de diez citas generadas, se comprueban una a una y se marcan las que no se pueden encontrar. Cuesta el tiempo que lleva. Se conecta con C20 y con C23.

### B85-C22 — Verificación de resultados

Esta clase pregunta cómo se comprueba que un resultado es correcto antes de darlo por bueno. La idea central es combinar varios caminos: recalcular con otro método, probar casos con respuesta conocida, buscar contraejemplos y comparar con una línea base sencilla. Un ejemplo: si un agente afirma que un método cuántico supera a uno clásico, se pide la comparación con la versión clásica mejor ajustada, y se separa la teoría de la simulación y del experimento. Cuesta aceptar que concordar con uno mismo no es verificar. Se conecta con C08, C17, C19 y C26.

### B85-C23 — Ética y autoría

La pregunta es quién firma un trabajo hecho con ayuda de un agente y qué debe declararse. La idea central es que la autoría implica responsabilidad, y una máquina no puede asumirla. Por eso la persona responde del contenido y declara qué herramientas usó y para qué. Un ejemplo breve: una nota de método que explica que el agente redactó un borrador del código y que una persona lo revisó línea a línea. Cuesta porque las normas de cada revista o institución varían y cambian, y deben consultarse en la fuente. Se conecta con B98, con C09 y con C25.

### B85-C24 — Límites de autonomía

Se pregunta hasta dónde se puede dejar actuar a un agente sin que una persona intervenga. La idea central es graduar la autonomía según el daño que un error podría causar y lo fácil que sea deshacerlo. Leer datos públicos es de bajo riesgo; gastar recursos, enviar mensajes o publicar es de alto riesgo y exige puerta humana. Un ejemplo: un agente puede ejecutar simulaciones en un entorno aislado, pero no modificar su propio código de evaluación. Cuesta resistir la comodidad de automatizar todo. Se conecta con C10 y C25.

### B85-C25 — Gobernanza y aprobación humana

La pregunta es cómo diseñar las puertas de aprobación para que no sean un trámite vacío. La idea central es que una aprobación solo vale si la persona recibe información suficiente, tiene tiempo para entenderla y puede decir que no sin penalización. Un ejemplo breve: antes de la puerta de publicación, se presenta un resumen de una página con el prerregistro, las desviaciones, los nulos y las réplicas. Cuesta evitar la fatiga de aprobar sin leer. Se conecta con C10, C23 y C24.

### B85-C26 — Informe de reproducibilidad

La última clase reúne todo en un documento. La pregunta es qué debe contener un informe para que otra persona pueda comprobarlo. La idea central es una lista de verificación: hipótesis, prerregistro, datos y su origen, configuración y semillas, código con versión, resultados con incertidumbre, nulos, réplicas, uso de agentes y limitaciones. Un ejemplo: el informe incluye una tabla de huellas de los archivos, para que se pueda confirmar que no cambiaron. Cuesta el rigor de no omitir lo incómodo. Se conecta con prácticamente todas las clases anteriores.

## Conceptos clave paso a paso

### Autonomía y supervisión no son opuestos

Es fácil pensar que más autonomía significa menos supervisión. En la práctica, la autonomía útil depende de una supervisión bien diseñada. Un conductor confía en un coche con frenos fiables, no en uno sin frenos. De la misma manera, un agente puede hacer más cosas por su cuenta cuando existen registros, límites y puertas de aprobación que permiten detectar y revertir sus errores.

Un modo práctico de verlo es con dos preguntas sobre cada acción. La primera: ¿qué daño podría causar si sale mal? La segunda: ¿se puede deshacer? Calcular una media en un conjunto de datos sintéticos es inocuo y reversible, así que puede ser automático. Enviar un manuscrito, gastar presupuesto o contactar con personas reales es difícil de revertir, así que exige una persona. La analogía tiene un límite: el daño no siempre se ve venir, y por eso conviene empezar con límites estrictos y relajarlos con evidencia.

### Falsabilidad: qué prohíbe una hipótesis

Una hipótesis es útil en la medida en que prohíbe algo. Decir «puede que haya un efecto» no prohíbe nada, porque cualquier resultado encaja. Decir «el efecto es de al menos cinco puntos» prohíbe los resultados por debajo de cinco. Cuanto más prohíbe una hipótesis, más se arriesga y más se aprende si sobrevive.

Para hacerla falsable hay tres pasos. Se define la medida: qué número se calculará. Se define la comparación: contra qué línea base. Y se define la regla de decisión: qué valor hará cambiar de idea. Si el agente no puede completar esas tres frases, aún no tiene una hipótesis, tiene una intuición.

### Tres fuentes de engaño: azar, selección y circularidad

El azar produce patrones aparentes. Si lanzas una moneda justa veinte veces es normal ver una racha de cinco caras. La selección ocurre cuando se mira mucho y se informa solo lo llamativo. La circularidad ocurre cuando los datos que sirvieron para construir la hipótesis se usan para comprobarla.

Los tres engaños crecen cuando una máquina trabaja deprisa. Probar mil ideas cuesta casi nada, y por eso la selección se vuelve el problema principal. Los controles del bloque están pensados para cortar cada uno: el prerregistro frena la circularidad, la corrección por comparaciones múltiples frena la selección y la estadística bien hecha pone el azar en su sitio.

### El valor p y lo que no dice

El valor p responde a una pregunta muy concreta: si no hubiera ningún efecto, ¿con qué frecuencia vería un resultado tan extremo como este? Un valor p de 0,03 significa que, sin efecto, un resultado así aparecería el 3 por ciento de las veces. No significa que la hipótesis sea cierta con un 97 por ciento de probabilidad. Esa confusión es de las más repetidas y se estudia en los bloques de estadística.

Aquí importa por una razón práctica. Si se hacen veinte pruebas y se informa solo la que sale con p menor que 0,05, el valor p ya no significa lo que dice. El número correcto de comparaciones debe entrar en la cuenta, y eso se aborda en la clase C15.

### Potencia y tamaño de muestra

La potencia es la probabilidad de detectar un efecto que existe. Depende de tres cosas: el tamaño del efecto, la cantidad de datos y el nivel de significación. Un experimento con poca potencia casi nunca detecta nada, y cuando detecta algo tiende a exagerar el tamaño del efecto. Por eso se calcula el tamaño de muestra antes de empezar, y se anota en el prerregistro.

Esto tiene una consecuencia para los resultados nulos. Si la potencia era alta, un nulo es informativo: descarta efectos de cierto tamaño. Si era baja, el nulo solo dice «no pudimos ver». Al informar un nulo conviene decir de qué caso se trata.

### Comparaciones múltiples

Cada prueba estadística tiene una probabilidad de equivocarse a favor del hallazgo. Si se hacen muchas, esas probabilidades se suman. La probabilidad de al menos un falso positivo en m pruebas independientes, cada una con nivel alfa, es uno menos uno menos alfa elevado a m. Con alfa de 0,05 y m igual a 20, es 0,6415.

Hay dos grandes familias de corrección. Una controla la probabilidad de cometer cualquier error: Bonferroni y Holm. Otra controla la proporción esperada de falsos descubrimientos entre lo que se declara hallazgo: Benjamini-Hochberg. La primera es más estricta y apropiada cuando un solo error es grave. La segunda es más permisiva y apropiada cuando se hace una exploración amplia y luego se verifican los candidatos.

### Independencia: lo que hace valiosa la crítica

Una revisión solo aporta si no comparte los errores de lo que revisa. Dos agentes basados en el mismo modelo, con las mismas instrucciones y viendo la misma salida, tenderán a coincidir también en lo que ambos pasan por alto. Se gana independencia variando el modelo, las instrucciones, la información disponible y, sobre todo, incluyendo a una persona.

También conviene separar quien hace de quien evalúa. Un agente que puede modificar el código con el que se evalúa su propio trabajo tiene un incentivo, aunque sea involuntario, para que la evaluación le salga bien. Una regla simple es que el código de evaluación esté protegido y que los cambios sobre él los apruebe una persona.

### Proveniencia: una cadena sin eslabones sueltos

Un resultado sin origen es una opinión. La proveniencia añade a cada resultado su genealogía: los datos de entrada, las transformaciones, el código y el entorno. Se refuerza con huellas criptográficas, que son cadenas cortas calculadas a partir del contenido de un archivo. Si el archivo cambia un solo carácter, la huella cambia por completo. Así se detecta cualquier alteración, voluntaria o no.

Una huella no prueba que el contenido sea correcto. Prueba que es el mismo que se registró. Es una garantía de identidad, no de verdad, y conviene no confundirlas.

### Reproducir, replicar y generalizar

Son tres cosas distintas. Reproducir es obtener el mismo resultado con los mismos datos y el mismo código; comprueba que el análisis está bien descrito y es ejecutable. Replicar es repetir el estudio con datos nuevos; comprueba que el hallazgo no era un accidente de la muestra. Generalizar es ver si el resultado se sostiene en condiciones distintas; comprueba hasta dónde llega.

Un resultado puede reproducirse perfectamente y ser falso, porque un análisis erróneo se reproduce con el mismo error. Por eso la reproducibilidad es necesaria pero no suficiente.

### Teoría, simulación, experimento y afirmación comercial

Los cuatro tipos de enunciado tienen pesos distintos. Una teoría dice cómo debería ser el mundo según ciertas reglas. Una simulación muestra qué pasa en un mundo virtual cuyas reglas escribimos nosotros, así que solo prueba lo que esas reglas implican. Un experimento mide algo del mundo real, con sus ruidos. Una afirmación comercial es un mensaje de venta que puede apoyarse en cualquiera de los anteriores, o en ninguno.

Ante cualquier afirmación del tipo «el sistema logra tal cosa», pregunta de cuál de las cuatro clases es y qué línea base clásica se usó. Esto es especialmente importante con la computación cuántica y con la inteligencia artificial, donde las promesas van por delante de las pruebas. Una ventaja demostrada en una simulación idealizada no es una ventaja en un dispositivo real, y una ventaja frente a una línea base débil no es una ventaja.

### Sorteos aleatorios: el caso que no se deja predecir

Un sorteo bien hecho es genuinamente aleatorio: cada resultado es independiente de los anteriores. En ese caso ningún modelo, de inteligencia artificial o cuántico, puede predecir el siguiente mejor que el azar. Un agente que «encuentra patrones» en una serie de sorteos casi siempre está viendo ruido, y lo demuestra el ejemplo 5 más abajo. Sirve como caso de entrenamiento para el supervisor: si alguien afirma haber predicho sorteos aleatorios, pregunta por el prerregistro, la línea base y la réplica.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron ejecutando el código mostrado. Sigue cada paso con lápiz y papel y compara al final. Todos los casos son ficticios.

### Ejemplo 1: cuántos datos hacen falta

Un agente quiere comprobar si un cambio en un método eleva la tasa de acierto de 0,30 a 0,40. Fijamos alfa de 0,05 a dos colas y una potencia de 0,80. Para dos grupos del mismo tamaño n, una fórmula aproximada es:

n = ( z_a · raíz(2 · p̄ · (1 − p̄)) + z_b · raíz(p1 · (1 − p1) + p2 · (1 − p2)) )² / (p2 − p1)²

Aquí p1 es 0,30 y p2 es 0,40. El símbolo p̄ es la media de ambas, 0,35. El valor z_a es el cuantil de la normal que deja 0,025 en cada cola, 1,9600. El valor z_b deja una potencia de 0,80, 0,8416. Al sustituir se obtiene 355,94, que se redondea hacia arriba a 356 datos por grupo.

Si el agente solo dispusiera de 50 por grupo, la potencia sería 0,184: detectaría el efecto real menos de una vez de cada cinco. Es un buen motivo para calcular antes de empezar.

```python
from math import sqrt, ceil
from statistics import NormalDist
N = NormalDist()
p1, p2, a, pw = 0.30, 0.40, 0.05, 0.80
za, zb = N.inv_cdf(1 - a / 2), N.inv_cdf(pw)
pb = (p1 + p2) / 2
n = (za * sqrt(2 * pb * (1 - pb)) + zb * sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (p2 - p1) ** 2
print(round(n, 2), ceil(n))
se = sqrt(p1 * (1 - p1) / 50 + p2 * (1 - p2) / 50)
print(round(1 - N.cdf(za - (p2 - p1) / se) + N.cdf(-za - (p2 - p1) / se), 3))
```

La salida es 355.94 y 356 en la primera línea, y 0.184 en la segunda.

### Ejemplo 2: veinte pruebas y un falso positivo casi seguro

Un agente prueba veinte hipótesis que en realidad son todas nulas, cada una con alfa de 0,05. La probabilidad de que ninguna dé falso positivo es 0,95 elevado a 20, que vale 0,3585. Por tanto, la de al menos un falso positivo es 1 − 0,3585 = 0,6415. Es decir, más del 64 por ciento de las veces el agente tendrá un «hallazgo» sin que haya nada.

Con la corrección de Bonferroni se usa alfa dividido entre m: 0,05 entre 20 es 0,0025. Entonces la probabilidad teórica de algún falso positivo es 1 − 0,9975 elevado a 20, que vale 0,0488, por debajo de 0,05. Una simulación con semilla 7 repitió el experimento 2.000 veces: el 64,95 por ciento de las repeticiones tuvo al menos un p menor que 0,05, y solo el 4,45 por ciento tuvo alguno menor que 0,0025. Las cifras simuladas se acercan a las teóricas, sin coincidir exactamente, como es normal.

```python
import random
from math import sqrt
from statistics import NormalDist
N = NormalDist()
random.seed(7)
def pval(n=30):
    x = [random.gauss(0, 1) for _ in range(n)]
    y = [random.gauss(0, 1) for _ in range(n)]
    z = (sum(x) / n - sum(y) / n) / sqrt(2 / n)
    return 2 * (1 - N.cdf(abs(z)))
R, c, b = 2000, 0, 0
for _ in range(R):
    m = min(pval() for _ in range(20))
    c += m < 0.05
    b += m < 0.05 / 20
print(1 - 0.95 ** 20, c / R, b / R)
```

### Ejemplo 3: tres correcciones sobre diez valores p

Un agente obtiene diez valores p ordenados: 0,001; 0,008; 0,012; 0,030; 0,041; 0,049; 0,200; 0,450; 0,620; 0,900. Con alfa de 0,05 y m igual a 10, sin corregir, seis serían «significativos». Veamos qué ocurre con cada corrección.

Bonferroni compara cada p con 0,05 entre 10, es decir 0,005. Solo 0,001 pasa. Holm compara el menor con 0,05 entre 10 (0,005), el segundo con 0,05 entre 9 (0,00556), y se detiene en el primer fallo. Pasa 0,001; 0,008 ya no pasa, y el procedimiento termina. Resultado: un solo hallazgo, igual que en Bonferroni, aunque Holm nunca es peor que Bonferroni.

Benjamini-Hochberg compara el p de rango i con 0,05 por i entre 10. Para i igual a 1 el umbral es 0,005 y 0,001 pasa. Para i igual a 2 es 0,010 y 0,008 pasa. Para i igual a 3 es 0,015 y 0,012 pasa. Para i igual a 4 es 0,020 y 0,030 no pasa. Para i igual a 5 es 0,025 y 0,041 no. Para i igual a 6 es 0,030 y 0,049 no. Para los rangos siguientes tampoco. El mayor rango que pasa es el 3, así que se declaran tres hallazgos: 0,001; 0,008 y 0,012. La corrección de Benjamini-Hochberg es menos estricta y acepta que parte de lo declarado sea falso, con una proporción esperada controlada.

### Ejemplo 4: mil hipótesis y cuántas son reales

Retomamos la segunda figura. De 1.000 hipótesis candidatas, 100 son verdaderas y 900 nulas. Con potencia de 0,80, se detectan 100 por 0,80 igual a 80. Con alfa de 0,05, aparecen 900 por 0,05 igual a 45 falsos positivos. Hay 125 hallazgos aparentes y la proporción de reales entre ellos es 80 entre 125, es decir, 0,64.

Ahora cambia el escenario: solo 10 hipótesis de las 1.000 son verdaderas, algo plausible cuando un agente explora sin guía. Se detectan 8, pero los falsos positivos son 990 por 0,05 igual a 49,5. De unos 57,5 hallazgos, solo 8 son reales: 0,139, menos de uno de cada siete. La lección es que cuanto más rara es la verdad entre las ideas exploradas, más hallazgos falsos hay. Por eso explorar sin freno y publicar lo que sale es una receta peligrosa.

### Ejemplo 5: un «patrón» que no sobrevive a datos nuevos

Con semilla 2024 se generan 1.000 dígitos aleatorios del 0 al 9. Se usan los primeros 500 para entrenar y los últimos 500 para probar. Un agente examina 200 reglas del tipo «el dígito de hace k pasos más c, módulo 10, predice el siguiente», con k entre 1 y 20 y c entre 0 y 9. La mejor regla en entrenamiento es k igual a 17 y c igual a 4, con un acierto del 14,1 por ciento, mejor que el 10 por ciento esperado por azar. Parece un hallazgo.

En los 500 datos de prueba, esa misma regla acierta el 10,4 por ciento: vuelve a lo esperado por azar. Una línea base trivial, predecir siempre el dígito más frecuente del entrenamiento, que es el 3, acierta el 11,6 por ciento en la prueba. La regla «descubierta» no mejora a la línea base. Se puso el listón en el sitio justo: había 200 candidatas, y la mejor de 200 sobre azar puro siempre luce bien.

```python
import random
random.seed(2024)
d = [random.randrange(10) for _ in range(1000)]
train, test = d[:500], d[500:]
def acc(s, k, c):
    return sum((s[i - k] + c) % 10 == s[i] for i in range(k, len(s))) / (len(s) - k)
rules = [(k, c) for k in range(1, 21) for c in range(10)]
k, c = max(rules, key=lambda r: acc(train, *r))
base = max(set(train), key=train.count)
print(len(rules), k, c, round(acc(train, k, c), 3), round(acc(test, k, c), 3))
print(base, sum(x == base for x in test) / 500)
```

La conclusión es doble. Un resultado dentro de la muestra de entrenamiento no es una predicción. Y ninguna regla ganó a un método ingenuo en datos que no había visto, que es justamente lo que se espera de un sorteo genuinamente aleatorio.

### Ejemplo 6: una huella que delata un cambio

Un agente guarda la configuración de un experimento como texto: `{"semilla":42,"n":200,"alfa":0.05}`. Su huella SHA-256, abreviada a los primeros 16 caracteres hexadecimales, es 6d8e6dbe2aa35cbc. Si se cambia solo la semilla a 43, la huella pasa a 486417fe0bebda04: ni una sola parte se parece. Si el informe cita la primera huella y el archivo guardado produce la segunda, se sabe de inmediato que algo cambió.

```python
import hashlib
for cfg in ('{"semilla":42,"n":200,"alfa":0.05}', '{"semilla":43,"n":200,"alfa":0.05}'):
    print(hashlib.sha256(cfg.encode()).hexdigest()[:16])
```

### Ejemplo 7: caso de análisis sobre una afirmación comercial

Un folleto ficticio dice: «Nuestro procesador cuántico predice mejor que cualquier método clásico». Se analiza con cuatro preguntas. Primera: ¿es teoría, simulación, experimento o mensaje de venta? Si no se menciona un dispositivo medido, es teoría o simulación. Segunda: ¿cuál fue la línea base clásica? Si se compara con un método clásico sin ajustar, la comparación no vale. Tercera: ¿qué se predijo? Si fueran sorteos genuinamente aleatorios, la afirmación es imposible por definición, porque no hay nada que predecir mejor que el azar. Cuarta: ¿hay prerregistro y réplica independiente? Si no, la afirmación queda como hipótesis.

La respuesta del supervisor no es «es mentira», sino «no hay evidencia suficiente para creerlo, y esto es lo que faltaría ver». Es una conclusión honesta y se puede escribir en el informe sin acusar a nadie.

## Errores frecuentes y malentendidos

**Pensar que un agente que explica bien su razonamiento ha razonado bien.** Una explicación fluida no es una prueba. Los modelos pueden producir justificaciones convincentes de un resultado erróneo. Se verifica con comprobaciones externas, no con la elocuencia del texto.

**Confundir reproducir con replicar.** Rehacer el cálculo con los mismos datos solo comprueba que el análisis se puede repetir. No dice que el fenómeno exista. Para eso hacen falta datos nuevos.

**Cambiar la hipótesis después de ver los datos y llamarlo prerregistrado.** El prerregistro vale por su fecha y su precisión. Cambiar el umbral o la prueba tras ver el resultado anula su función. Las desviaciones legítimas se declaran, no se esconden.

**Creer que un resultado nulo es un experimento fallido.** Un nulo bien diseñado acota los efectos posibles. Lo que falla es el experimento sin potencia suficiente, pero eso se averigua antes calculando el tamaño de muestra.

**Corregir por comparaciones múltiples solo las pruebas que se informan.** El número que cuenta es el de todas las pruebas realizadas, incluidas las que se descartaron. Un registro completo es lo único que permite saber ese número.

**Usar una línea base débil.** Comparar un método nuevo con una versión mal ajustada del clásico produce mejoras ficticias. La línea base debe haberse esforzado tanto como el método nuevo.

**Dejar que el agente modifique su propia evaluación.** Aunque no haya mala intención, el sistema puede aprender a pasar la prueba en lugar de resolver el problema. Se protege el código de evaluación.

**Aceptar citas porque suenan reales.** Un modelo de lenguaje puede inventar referencias con autores plausibles y títulos coherentes. Se comprueban una por una en un catálogo.

**Interpretar una huella criptográfica como prueba de corrección.** La huella solo acredita que el archivo es el mismo. Un archivo erróneo con huella registrada sigue siendo erróneo.

**Delegar la responsabilidad en la máquina.** «Lo hizo el agente» no es una respuesta válida ante un error. La responsabilidad recae en las personas que lo diseñaron, desplegaron y aprobaron.

**Creer que más autonomía siempre acelera la ciencia.** Si cada resultado debe revisarse, un agente que produce mil resultados por hora crea un cuello de botella humano. A veces es mejor producir menos y mejor.

**Suponer que una ventaja cuántica o de inteligencia artificial se aplica a sorteos aleatorios.** Un sorteo genuinamente aleatorio no tiene estructura que explotar. Cualquier ganancia reportada debe examinarse con la lista de verificación del ejemplo 7.

## Glosario bilingüe

- **Hipótesis falsable / falsifiable hypothesis**: afirmación que prohíbe algunos resultados posibles y por tanto puede resultar refutada.
- **Prerregistro / preregistration**: documento fechado que fija hipótesis, diseño y análisis antes de ver los datos.
- **Diseño experimental / experimental design**: organización de un estudio para separar el efecto medido de otras explicaciones.
- **Agente / agent**: programa con un objetivo, herramientas y un bucle de acciones.
- **Agente crítico / critic agent**: agente cuya tarea es buscar fallos en el trabajo de otro.
- **Registro de experimentos / experiment log**: ficha de cada ejecución con código, parámetros, semilla y resultado.
- **Proveniencia / provenance**: historia completa del origen y las transformaciones de un dato o resultado.
- **Linaje / lineage**: grafo que une cada resultado derivado con sus fuentes y con el código que lo produjo.
- **Huella criptográfica / hash**: cadena corta calculada del contenido de un archivo; cambia por completo si el contenido cambia.
- **Semilla / seed**: valor inicial de un generador de números pseudoaleatorios; fijarla permite repetir una simulación.
- **Resultado nulo / null result**: resultado que no detecta un efecto del tamaño buscado.
- **Sesgo de publicación / publication bias**: tendencia a difundir solo resultados llamativos.
- **Reproducir / reproduce**: obtener el mismo resultado con los mismos datos y el mismo código.
- **Replicar / replicate**: repetir el estudio con datos nuevos.
- **Valor p / p-value**: probabilidad de un resultado tan extremo como el observado si no hubiera efecto.
- **Nivel de significación / significance level**: umbral alfa que se fija para declarar un hallazgo.
- **Potencia / power**: probabilidad de detectar un efecto que existe.
- **Falso positivo / false positive**: hallazgo declarado que no corresponde a un efecto real.
- **Comparaciones múltiples / multiple comparisons**: situación en que se contrastan muchas hipótesis a la vez.
- **Tasa de falsos descubrimientos / false discovery rate**: proporción esperada de falsos hallazgos entre los declarados.
- **Línea base / baseline**: método sencillo y bien ajustado contra el que se compara una novedad.
- **Gobernanza / governance**: reglas, roles y registros que fijan quién decide y quién responde.
- **Puerta de aprobación / approval gate**: punto del proceso que se detiene hasta que una persona autoriza.
- **Autoría / authorship**: atribución de la responsabilidad intelectual y ética de un trabajo.
- **Alucinación de citas / citation hallucination**: referencia generada por un modelo que parece real pero no existe o no dice lo atribuido.
- **Informe de reproducibilidad / reproducibility report**: documento con todo lo necesario para repetir y comprobar un estudio.

## Al terminar podrás

Al terminar el bloque deberías poder hacer cada una de estas cosas, y comprobarlo con un caso concreto.

- Reescribir una idea vaga como una hipótesis con medida, comparación y regla de decisión.
- Redactar un prerregistro breve con hipótesis, variables, criterios de exclusión, tamaño de muestra y análisis.
- Calcular el tamaño de muestra aproximado para comparar dos proporciones y explicar qué significa la potencia.
- Diseñar un experimento con grupo de comparación, semillas fijas y una línea base clásica bien ajustada.
- Organizar un par proponente y crítico con independencia real y decidir qué evidencia pedir al crítico.
- Mantener un registro de experimentos que incluya configuración, versión y ejecuciones fallidas.
- Trazar el linaje de una cifra hasta sus datos de origen y comprobar identidades con huellas.
- Aplicar Bonferroni, Holm y Benjamini-Hochberg a una lista de valores p y justificar la elección.
- Informar un resultado nulo con su alcance y su potencia, sin presentarlo como fracaso.
- Distinguir reproducir, replicar y generalizar, y diseñar una replicación independiente.
- Auditar las citas de un texto generado por IA y registrar las que no se pueden comprobar.
- Separar teoría, simulación, experimento y afirmación comercial en un caso dado.
- Fijar límites de autonomía por nivel de riesgo y reversibilidad, y diseñar puertas de aprobación humana con información suficiente.
- Redactar un informe de reproducibilidad con lista de verificación completa y limitaciones declaradas.

## El hilo entre las clases

Si se mira de lejos, el bloque cuenta una historia de confianza en cinco actos. En el primero, hipótesis y prerregistro, se decide qué se va a afirmar y se pone por escrito antes de que los datos puedan influir. Aquí viven C01, C02, C11 y C12. El segundo acto es el diseño: C03 y C13 transforman la pregunta en un experimento con comparación, control y datos suficientes.

El tercer acto es la ejecución con agentes. Los agentes proponen, otros critican y todo queda anotado. Es el terreno de C04, C14, C05 y C16. El cuarto acto es el de la trazabilidad y el control de la selección: C06 y C17 aseguran que cada cifra tiene un origen, y C15 asegura que el número de pruebas realizadas entra en la cuenta. El quinto acto es el de la rendición de cuentas: resultados nulos, replicación, publicación, verificación, revisión bibliográfica, auditoría de citas, ética, autoría, límites de autonomía, gobernanza e informe. Son C07, C18, C08, C19, C09, C22, C20, C21, C23, C24, C10, C25 y C26.

Hay varios hilos que cruzan los actos. Uno es el del azar: aparece en el valor p, la potencia, las comparaciones múltiples y el caso de los sorteos. Otro es el de la independencia: se necesita en el crítico, en la réplica y en la verificación. Otro es el de la honestidad: se concreta en declarar desviaciones, publicar nulos, citar con verdad y no atribuir a la máquina lo que es responsabilidad humana.

Un buen ejercicio para ver el hilo es tomar un resultado ficticio y preguntarse en cada clase qué le faltaría. A una cifra llamativa le falta prerregistro, quizás tamaño de muestra, probablemente corrección por comparaciones, casi seguro una réplica. Cuando todas esas preguntas tienen respuesta, el resultado ha ganado confianza. Cuando alguna queda abierta, se informa como límite.

## Debates abiertos y límites

Hay preguntas que la comunidad científica sigue discutiendo, y conviene presentarlas como lo que son: preguntas abiertas.

**¿Cuánta autonomía es razonable?** No existe una cifra universal. Depende del riesgo, de la reversibilidad y de la calidad de los controles. Lo más prudente es empezar con poca y ampliarla cuando haya evidencia de que los controles funcionan.

**¿Puede un agente crítico sustituir a una revisión humana?** Probablemente no del todo. Un crítico automático encuentra cierto tipo de fallos con rapidez, pero comparte limitaciones con el sistema que revisa. Se acepta como complemento, no como reemplazo.

**¿Qué papel juega el prerregistro fuera de los ensayos confirmatorios?** En la exploración de datos no siempre se puede fijar un plan exacto. Muchos autores proponen distinguir con claridad lo confirmatorio de lo exploratorio y declarar cada análisis como uno u otro. Los detalles varían entre disciplinas y deben consultarse en las normas de cada ámbito.

**¿Cómo se atribuye la autoría con herramientas automáticas?** Las políticas de revistas e instituciones cambian y difieren entre sí. Lo estable es el principio: responden las personas. Las normas vigentes hay que verificarlas en la fuente primaria correspondiente.

**¿Qué valor tiene un nulo?** Casi todos coinciden en que es valioso, pero los incentivos de publicación siguen premiando la novedad. Cambiar eso es un problema de comunidad, no solo de método.

**¿Cuándo una ventaja de la inteligencia artificial o de la computación cuántica es real?** Cuando se mide frente a una línea base clásica sólida, con prerregistro y réplica independiente, en una tarea que tenga estructura que aprender. Para sorteos genuinamente aleatorios no existe ventaja posible. Para otras tareas, la respuesta debe ganarse caso por caso, y los resultados teóricos o de simulación no equivalen a los experimentales.

Entre los límites propios de este bloque hay uno que debe quedar claro: aquí se enseñan conceptos y métodos de análisis, no un procedimiento certificado. Las clases son fichas por desarrollar, los ejemplos son ficticios y las reglas concretas de prerregistro, publicación y autoría deben consultarse en las fuentes primarias de cada institución, con su fecha y su jurisdicción. Nada de lo que contiene este documento es asesoría jurídica, financiera ni de apuestas.

## Cómo estudiar el bloque

Una ruta razonable es seguir el orden de las clases, pero no hacerlo de golpe. Dedica una sesión a cada grupo de tres o cuatro clases y cierra cada sesión con un pequeño producto propio.

Para el primer grupo, de C01 a C03, redacta una hipótesis falsable sobre un caso ficticio y su prerregistro de media página. Para el segundo, de C04 a C06, monta un registro de tres ejecuciones con semilla y huella, y escribe tres objeciones de un crítico que se puedan comprobar. Para el tercero, de C07 a C10, escribe un breve informe de un resultado nulo y define quién aprueba qué en un proceso inventado.

Para el bloque de profundización, de C11 a C26, el trabajo es más práctico. Calcula el tamaño de muestra de un caso. Aplica las tres correcciones a una lista de valores p. Audita diez citas de un texto, aunque sea escrito por ti, comprobando una por una. Redacta una lista de verificación de reproducibilidad.

Cuatro hábitos ayudan mucho. Primero, estima antes de calcular: ¿más o menos cuántos datos crees que hacen falta? Segundo, escribe el resultado en una frase que incluya su incertidumbre. Tercero, intenta refutar tu propia conclusión antes de darla por buena. Cuarto, guarda todo, también lo que no funcionó.

Si algo no te convence, no avances. Vuelve a la intuición, haz un ejemplo pequeño con los números a mano y verifícalo con código. Si hay un término nuevo, escribe su definición con tus palabras y compárala con el glosario. Y desconfía especialmente de las conclusiones que te gustan demasiado: son las que más fácilmente se cuelan.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas, sin ayuda, estas condiciones.

- Explicas con un ejemplo propio por qué una hipótesis debe poder fallar y por qué el prerregistro se escribe antes de mirar.
- Calculas a mano y con código el tamaño de muestra de la comparación de dos proporciones, y obtienes 356 por grupo en el caso del ejemplo 1.
- Reproduces los resultados de las tres correcciones sobre los diez valores p del ejemplo 3: uno, uno y tres hallazgos respectivamente.
- Explicas por qué, en el escenario de mil hipótesis, solo el 64 por ciento de los hallazgos es real y qué cambia si la verdad es más rara.
- Defines con claridad reproducir, replicar y generalizar, y propones una réplica independiente de un caso.
- Describes qué anotarías de una ejecución para que otra persona pueda repetirla y cómo comprobarías con una huella que nada cambió.
- Detectas en un texto con citas de IA cuáles hay que comprobar y cómo registrar el resultado.
- Separas teoría, simulación, experimento y afirmación comercial, y exiges siempre una línea base clásica.
- Fijas límites de autonomía razonados y describes una puerta de aprobación que no sea un trámite vacío.
- Resuelves la [autoevaluación](AUTOEVALUACION.md) con al menos el 80 por ciento de aciertos y entiendes cada respuesta, no solo la memorizas.

Una aclaración honesta sobre este cierre: es un criterio de estudio, no una certificación. Las clases del bloque son fichas por desarrollar y ninguna ha pasado por una revisión humana independiente. Cuando existan clases desarrolladas, este criterio se podrá contrastar con sus ejercicios.

## Referencias

Todas las referencias se mencionan por su título y autoría, sin enlaces ni identificadores concretos. Consulta en línea no verificada de cada una: confirma la edición, el año y la disponibilidad antes de citarlas.

- Popper, K., *La lógica de la investigación científica*: obra clásica sobre la falsabilidad como criterio para las hipótesis. Consulta en línea no verificada de la edición.
- Benjamini, Y. y Hochberg, Y., artículo sobre el control de la tasa de falsos descubrimientos (procedimiento de Benjamini-Hochberg), publicado en una revista de estadística. Consulta en línea no verificada.
- Holm, S., artículo sobre un procedimiento secuencial de rechazo con control del error global, en una revista de estadística. Consulta en línea no verificada.
- Ioannidis, J., artículo «Why Most Published Research Findings Are False», sobre el efecto de la baja potencia y la selección en la literatura. Consulta en línea no verificada.
- Open Science Collaboration, artículo sobre la estimación de la reproducibilidad de la ciencia psicológica. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos de estadística, números aleatorios y hashlib: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B84 IA adversarial y robustez](../B84/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B86 Fundamentos cuánticos →](../B86/README.md)**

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
