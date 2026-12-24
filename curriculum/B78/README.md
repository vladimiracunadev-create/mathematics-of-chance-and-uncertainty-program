<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 78 — IA avanzada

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

**[← B77 Evaluación predictiva](../B77/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B79 Aprendizaje por refuerzo →](../B79/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 78 — IA avanzada](../../assets/diagramas/bloques/B78.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque es el paso de la inteligencia artificial «de manual» a la inteligencia artificial que se usa de verdad. En los dos bloques anteriores aprendiste lo básico: cómo un modelo aprende de datos y cómo se evalúa con honestidad si acierta. Ahora subimos un escalón. Hablamos de redes neuronales, de la arquitectura llamada Transformer, de los embeddings, de las series temporales y de las herramientas que se montan alrededor de todo eso: ensembles, transferencia, AutoML, explicabilidad y control del costo.

Hay una idea que atraviesa el bloque entero y conviene decirla desde el principio. Un modelo más grande, más nuevo o más complicado no es, por eso, mejor. Lo único que cuenta es si, frente a una línea base sencilla y con una evaluación limpia, mejora de verdad lo que importa. Por eso cada clase del bloque llega acompañada de una pregunta incómoda: ¿contra qué lo comparo, con qué datos lo pruebo y cuánto cuesta?

El bloque no pretende formarte como ingeniero de redes profundas en unas semanas. Pretende que entiendas qué hace cada pieza, qué problema resuelve, qué supuestos esconde y cómo se rompe. Quien entiende eso puede leer un artículo técnico, discutir con un equipo o juzgar un anuncio comercial sin dejarse deslumbrar. También puede decidir, con criterio, cuándo un modelo clásico y modesto es la mejor respuesta.

Una advertencia de honestidad que se repite a lo largo del programa. Ninguna técnica de este bloque, ni las redes más profundas ni los modelos más modernos, puede predecir el resultado de un sorteo genuinamente aleatorio. Si los números salen de un mecanismo justo, el pasado no contiene información útil sobre el futuro, y ninguna arquitectura puede inventarla. Lo que sí pueden hacer estos modelos es encontrar regularidades reales allí donde existen: en el lenguaje, en las imágenes, en la demanda de un producto o en el consumo de energía. Aprender a distinguir ambos casos es parte esencial del bloque.

Las técnicas se presentan como herramientas de aprendizaje e investigación. No se ofrece ningún consejo de inversión, de apuestas ni de decisiones personales, y los ejemplos usan datos inventados o simulados. Conviene separar siempre cuatro niveles de afirmación: lo que dice la teoría, lo que muestra una simulación, lo que reporta un experimento medido y lo que promete un folleto comercial. Cada nivel tiene un peso distinto como evidencia, y mezclarlos es una fuente clásica de confusión.

El bloque tiene veintiocho clases. Las diez primeras forman el núcleo conceptual: dan una visión de conjunto de redes, Transformers, embeddings, series temporales, AutoML, ensembles, transferencia, deriva, explicabilidad y costo computacional. Las dieciocho siguientes son la profundización: bajan al detalle de cada pieza, desde el perceptrón hasta la reproducibilidad. Importa decir con claridad el estado del proyecto. Las clases de este bloque son fichas de temario por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Esta guía te cuenta qué vas a estudiar, pero no sustituye a las clases futuras.

## Por qué está en ese lugar de la ruta

Este bloque llega justo después de [B76](../B76/README.md), dedicado al aprendizaje automático, y de [B77](../B77/README.md), dedicado a la evaluación predictiva. Esa secuencia no es casual. En B76 aprendiste el vocabulario: datos de entrenamiento, modelo, parámetros, pérdida, sobreajuste. En B77 aprendiste a medir con honestidad: separar entrenamiento y prueba, elegir métricas, comparar con una línea base, desconfiar de un número que parece demasiado bueno.

La justificación del bloque dentro del currículo es separar arquitecturas, tareas, limitaciones y costo real, y además profundizar en series temporales. Es una buena síntesis. Primero ordenamos las arquitecturas, es decir, las formas de construir un modelo. Después las atamos a tareas concretas, porque cada arquitectura nació para algo. Luego miramos sus límites, que son numerosos. Y por último ponemos precio a todo: tiempo, energía, dinero y esfuerzo de reproducir los resultados.

Si empezaras este bloque sin B77, caerías en la tentación más común. Entrenarías una red enorme, verías una métrica estupenda y creerías que funciona. Con B77 en la mochila sabes que esa métrica puede ser un espejismo si hubo fuga de información, si la prueba se parecía demasiado al entrenamiento o si no había una línea base con la que comparar. Por eso este bloque no vuelve a explicar la evaluación desde cero, pero la usa en cada página.

Hay además una razón de fondo para que las series temporales ocupen un lugar destacado aquí. En una serie temporal el orden importa, y eso rompe una suposición silenciosa de buena parte del aprendizaje automático: que los ejemplos son independientes y que se pueden barajar. En el tiempo, barajar es hacer trampa. Esa lección cambia la forma de validar, y por eso se trata con cuidado.

Mirando hacia delante, este bloque prepara el terreno para [B79](../B79/README.md), que trata el aprendizaje por refuerzo, y para [B80](../B80/README.md), que habla de agentes de investigación. Ambos reutilizan redes, representaciones y ideas de incertidumbre. Quien llega allí sin haber pasado por aquí suele usar herramientas sin entender por qué fallan.

## Antes de empezar

Los prerrequisitos de bloque son [B76](../B76/README.md) y [B77](../B77/README.md). De B76 necesitas tener claras algunas ideas: qué es un conjunto de entrenamiento y uno de prueba, qué significa ajustar parámetros para reducir una pérdida, qué es sobreajustar y qué es regularizar. De B77 necesitas saber leer métricas de error, entender por qué se compara con una línea base y reconocer una fuga de datos.

Conviene también estar cómodo con un poco de álgebra y de cálculo. Vamos a usar sumas, productos, la derivada como pendiente y la idea de que, para bajar una pérdida, se da un paso pequeño en la dirección contraria al gradiente. Si «gradiente» te suena a palabra rara, no te asustes: lo explicamos en la sección de conceptos. Basta con que recuerdes que la derivada dice cuánto cambia una cosa cuando mueves otra un poquito.

Del lado de la probabilidad, ayuda conocer la media, la varianza, la idea de distribución y la diferencia entre un valor puntual y un intervalo. Las clases sobre pronósticos probabilísticos y sobre incertidumbre se apoyan en esas nociones.

No hace falta saber programar para seguir la guía, pero los ejemplos se han comprobado con código en Python, y conviene que sepas leer un fragmento corto. Lo importante es la lógica, no la sintaxis. Y tampoco necesitas una máquina potente: todo lo que se cuenta con números en esta guía se puede reproducir en un ordenador modesto, con operaciones de papel y lápiz.

Por último, una actitud. Este bloque habla de temas rodeados de entusiasmo y de publicidad. Lee con curiosidad, pero también con sospecha amable. Cuando algo suene demasiado bueno, pregunta qué se comparó, con qué datos y cuánto costó obtenerlo. Esa pregunta triple te salvará más veces que cualquier fórmula.

## Mapa del bloque

El bloque se organiza en dos fases. La primera, el núcleo conceptual, reúne diez clases que dibujan el paisaje: qué es una red neuronal, qué es un Transformer, qué es un embedding, cómo se tratan las series temporales y qué papel juegan AutoML, ensembles, transferencia, deriva, explicabilidad y costo. La segunda fase, profundización y transferencia, contiene dieciocho clases que abren cada tema con más detalle y añaden temas nuevos como la incertidumbre y la evaluación fuera de distribución.

El diagrama siguiente muestra cómo se apoyan las ideas. Una flecha se lee como «ayuda a entender a».

```mermaid
flowchart TD
  P[Perceptrón y redes multicapa] --> R[Retropropagación y optimización]
  R --> G[Regularización en redes]
  P --> C[CNN y datos estructurados]
  P --> RN[RNN y LSTM]
  RN --> A[Atención y Transformers]
  A --> E[Embeddings y representación]
  E --> T[Transferencia y adaptación]
  RN --> S[Modelos de series temporales]
  S --> AR[ARIMA y baselines clásicos]
  AR --> ES[Estacionalidad y regímenes]
  ES --> PP[Pronósticos probabilísticos]
  PP --> IN[Incertidumbre epistémica y aleatoria]
  AR --> EN[Ensembles y stacking]
  EN --> AU[AutoML y selección honesta]
  T --> OOD[Evaluación fuera de distribución]
  IN --> X[Explicabilidad local y global]
  OOD --> D[Deriva]
  X --> K[Costo y reproducibilidad]
  AU --> K
```

La primera figura es una red neuronal diminuta, tan pequeña que puedes seguirla con lápiz y papel. Muestra el viaje de una entrada por la red, hacia delante, hasta producir una probabilidad y una pérdida, y el viaje de vuelta del error, hacia atrás. Es la base de todo lo que viene después, porque una red enorme es, en esencia, esta misma figura repetida millones de veces. Volveremos sobre ella al explicar la retropropagación.

![Red neuronal diminuta con pase hacia delante y retropropagación](../../assets/diagrams/B78/01-red-pequena-paso-a-paso.svg)

En la figura, los círculos de la izquierda son las entradas, los dos del centro son las neuronas ocultas y el de la derecha es la salida. Las líneas llevan números: son los pesos, las perillas que el aprendizaje va moviendo. Debajo de cada círculo se anota lo que calcula la neurona. La línea punteada roja recuerda que, una vez medido el error, la información de ese error vuelve hacia atrás para saber a qué pesos conviene mover.

La segunda figura trata del tiempo. Muestra la validación con origen móvil, que es la forma honesta de evaluar un pronóstico. En cada fila, el bloque azul es el pasado que el modelo puede ver y el bloque naranja es el futuro que debe predecir. La fila siguiente avanza el origen y repite el ejercicio. Nunca se mezclan los bloques, porque el futuro no se puede conocer de antemano.

![Validación de series temporales con origen móvil](../../assets/diagrams/B78/02-validacion-origen-movil.svg)

Fíjate en el aviso de la parte baja de la figura: barajar las filas al azar produce una fuga temporal. Es un error tan frecuente como silencioso. Al final del bloque, esta figura debería parecerte obvia.

Una observación sobre la numeración de las clases. Las diez del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que las dieciocho de la profundización avanzan de una en una (C21 a C38). Es un detalle heredado de la forma en que se organizó el temario; no indica que falten clases ni que las impares estén vacías.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B78-C01 — Redes neuronales](B78-C01.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C03 — Transformers](B78-C03.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C05 — Embeddings](B78-C05.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C07 — Series temporales](B78-C07.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C09 — AutoML](B78-C09.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C11 — Ensembles](B78-C11.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C13 — Transferencia](B78-C13.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C15 — Deriva](B78-C15.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C17 — Explicabilidad](B78-C17.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C19 — Costo computacional](B78-C19.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C21 — Perceptrón y redes multicapa](B78-C21.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C22 — Retropropagación y optimización](B78-C22.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C23 — Regularización en redes](B78-C23.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C24 — CNN y datos estructurados](B78-C24.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C25 — RNN y LSTM](B78-C25.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C26 — Atención y Transformers](B78-C26.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C27 — Embeddings y representación](B78-C27.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C28 — Modelos de series temporales](B78-C28.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C29 — ARIMA y baselines clásicos](B78-C29.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C30 — Estacionalidad y cambios de régimen](B78-C30.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C31 — Modelos probabilísticos de pronóstico](B78-C31.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C32 — Ensembles y stacking](B78-C32.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C33 — Transferencia y adaptación](B78-C33.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C34 — AutoML y selección honesta](B78-C34.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C35 — Incertidumbre epistémica y aleatoria](B78-C35.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C36 — Explicabilidad local y global](B78-C36.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C37 — Evaluación fuera de distribución](B78-C37.md) | 📝 ficha (por desarrollar) | B76, B77 |
| [B78-C38 — Consumo computacional y reproducibilidad](B78-C38.md) | 📝 ficha (por desarrollar) | B76, B77 |
<!-- clases:fin -->

## Clase por clase

Cada ficha siguiente describe qué pregunta responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Recuerda que estas clases son fichas por desarrollar: aquí se explica lo que se estudiará, no se afirma que ya estén escritas.

### B78-C01 — Redes neuronales

La pregunta de esta clase es sencilla: ¿cómo puede un montón de operaciones muy simples aprender una tarea complicada? La idea central es que una red neuronal es una cadena de capas. Cada capa toma números, los multiplica por pesos, los suma y pasa el resultado por una función no lineal. Una sola neurona hace poca cosa, pero muchas neuronas organizadas en capas pueden aproximar relaciones muy variadas entre entradas y salidas.

Un ejemplo breve: para decidir si un correo ficticio es spam, la entrada puede ser una lista de números que cuentan palabras. La red las combina capa a capa y devuelve un número entre cero y uno, que se lee como probabilidad de spam. Lo que suele costar es la intuición de por qué hace falta la no linealidad. Sin ella, apilar capas equivale a una sola capa y no se gana expresividad. Otra dificultad es aceptar que la red es solo una función con muchos parámetros, no un cerebro. La clase conecta con B76, donde se entrenaban modelos más simples, y abre la puerta a C21, C22 y C23, que desmenuzan cómo se construye, se entrena y se frena una red.

### B78-C03 — Transformers

¿Cómo se procesa una secuencia, como una frase, sin leerla palabra por palabra en orden? Los Transformers responden con la atención: cada elemento de la secuencia mira a todos los demás y decide cuánto peso darle a cada uno. En lugar de arrastrar una memoria paso a paso, el modelo compara directamente todos los pares de posiciones.

Piensa en la frase «el perro que vimos ayer ladraba». Para entender «ladraba», el modelo debe mirar «perro», aunque estén separadas por varias palabras. La atención reparte pesos que suman uno y mezcla la información según esos pesos. Lo que suele costar es el vocabulario: consultas, claves y valores suenan abstractos hasta que se ve un cálculo pequeño. También cuesta entender que la atención compara todos los pares y que su costo crece rápido con la longitud de la secuencia. La clase se conecta con C25 (RNN y LSTM, a quienes los Transformers sustituyeron en muchos usos), con C26 (la versión detallada) y con C19, donde se pone precio a ese cómputo.

### B78-C05 — Embeddings

¿Cómo se convierte algo que no es un número, como una palabra, un producto o un usuario, en números que un modelo pueda usar? Un embedding es la respuesta: un vector, es decir, una lista corta de números, que representa a ese objeto de modo que los objetos parecidos queden cerca entre sí.

Imagina tres palabras con vectores de tres números: «rey», «reina» y «mesa». Si «rey» y «reina» tienen vectores parecidos y «mesa» uno distinto, medir el ángulo entre vectores revela esa cercanía. Lo que suele costar es entender que las dimensiones no tienen un significado legible y que la cercanía depende del modelo y de los datos con que se entrenó. Además, un embedding puede heredar los sesgos del texto del que aprendió. La clase se conecta con C03, porque los Transformers trabajan sobre embeddings, con C13 (la transferencia reutiliza representaciones) y con C27, que profundiza en cómo se aprenden y se usan.

### B78-C07 — Series temporales

¿Qué cambia cuando los datos vienen ordenados en el tiempo? Todo. Una serie temporal es una lista de valores medidos a intervalos regulares, como la demanda diaria de un producto o el consumo mensual de energía. Su idea central es que el valor de hoy suele depender de los de ayer, y eso obliga a modelar la dependencia en el tiempo y a validar sin mezclar pasado y futuro.

Un ejemplo breve: si las ventas ficticias suben cada diciembre, un modelo que ignore la estacionalidad fallará siempre en esa época. Lo que suele costar es abandonar el hábito de barajar los datos y aceptar que menos datos útiles hay de lo que parece, porque los valores vecinos se parecen demasiado. La clase abre el trabajo de C28 a C31 y se conecta con la figura de validación con origen móvil, con C15 (cuando el mundo cambia, la serie deriva) y con B77, donde se aprendió a evaluar con honestidad.

### B78-C09 — AutoML

¿Puede una máquina elegir el modelo por ti? AutoML es el conjunto de herramientas que automatizan decisiones repetitivas: probar muchos modelos, ajustar sus hiperparámetros y encadenar pasos de preparación. Su idea central es tratar la búsqueda de un buen modelo como un problema de optimización más.

Un ejemplo breve: una herramienta prueba cien combinaciones y se queda con la que mejor puntúa en validación. El peligro está justo ahí. Si pruebas cien veces y eliges la mejor, parte de su buen resultado es suerte, y ese número ya no sirve como estimación honesta. Lo que suele costar es entender que automatizar la búsqueda no automatiza el juicio sobre qué se evalúa ni cómo. La clase se conecta con C11 y C32 (los ensembles suelen ser parte de lo que AutoML produce), con C34, que trata la selección honesta, y con B77, cuya disciplina de evaluación es indispensable aquí.

### B78-C11 — Ensembles

¿Por qué suele ser mejor consultar a varios modelos que a uno solo? Un ensemble combina las predicciones de varios modelos. La idea central es que, si los errores de los modelos no son idénticos, al promediarlos algunos errores se compensan con otros. Es la sabiduría de la multitud aplicada al aprendizaje automático.

Un ejemplo breve: tres modelos predicen el mismo número y cada uno se equivoca en una dirección distinta; su promedio cae más cerca de la verdad que cada uno por separado. Lo que suele costar es captar que la ganancia depende de la diversidad: promediar tres copias del mismo modelo no aporta nada. Además, un ensemble es más caro de entrenar y de explicar. La clase se conecta con C32, que añade el stacking, con C09 y C34 (AutoML) y con C35, porque el desacuerdo entre modelos es una señal de incertidumbre.

### B78-C13 — Transferencia

¿Hace falta empezar desde cero cada vez? La transferencia responde que no. Se parte de un modelo ya entrenado en una tarea amplia y se adapta a una tarea nueva con pocos datos. La idea central es que lo aprendido, por ejemplo cómo reconocer bordes o cómo se estructura el lenguaje, es útil en muchos problemas.

Un ejemplo breve: un modelo que aprendió a leer texto general se ajusta con unos cientos de ejemplos ficticios para clasificar reclamaciones. Lo que suele costar es saber cuándo la transferencia ayuda y cuándo estorba. Si la tarea nueva es muy distinta de la original, lo heredado puede perjudicar, y además se hereda cualquier sesgo del modelo de partida. La clase se conecta con C05 y C27 (representaciones), con C33 (la versión detallada) y con C37, porque comprobar que una transferencia funciona exige evaluar fuera de la distribución original.

### B78-C15 — Deriva

¿Qué pasa cuando el mundo cambia después de entrenar el modelo? La deriva es la pérdida de validez de un modelo porque los datos nuevos ya no se parecen a los de entrenamiento. Su idea central es que un modelo aprende un instante del mundo, y el mundo sigue moviéndose.

Un ejemplo breve: un modelo de demanda entrenado antes de que un competidor abriera tienda empieza a equivocarse después. Existen varios tipos de deriva: puede cambiar la distribución de las entradas, la relación entre entradas y salida o la frecuencia de las clases. Lo que suele costar es detectarla a tiempo, porque la métrica real de acierto suele llegar con retraso. La clase se conecta con C30 (los cambios de régimen en series), con C37 (evaluación fuera de distribución) y con C38, porque vigilar y reentrenar cuesta recursos.

### B78-C17 — Explicabilidad

¿Por qué el modelo dijo lo que dijo? La explicabilidad reúne métodos para entender, aunque sea de forma parcial, qué factores influyen en una predicción. Su idea central es que una explicación es una herramienta con límites, no una verdad absoluta sobre el interior del modelo.

Un ejemplo breve: para un modelo ficticio de riesgo de abandono, se mide cuánto empeora el error al desordenar una variable a la vez; la que más lo empeora es la más usada. Lo que suele costar es distinguir entre explicar el modelo y explicar el mundo: que una variable pese mucho en el modelo no prueba que cause el resultado. La clase se conecta con C36, que distingue lo local de lo global, con C35 (la incertidumbre también debe comunicarse) y con B77, donde se aprendió a no sobreinterpretar métricas.

### B78-C19 — Costo computacional

¿Cuánto cuesta realmente un modelo? Esta clase pone números a algo que a menudo se oculta: el tiempo de entrenamiento, la memoria, la energía, el dinero y el esfuerzo de mantenimiento. Su idea central es que el rendimiento y el costo deben mirarse juntos, porque una mejora minúscula que cuesta cien veces más rara vez compensa.

Un ejemplo breve: un modelo pequeño que acierta casi tanto como uno enorme puede ser la mejor elección si se usa millones de veces al día. Lo que suele costar es estimar bien, porque el costo de entrenar y el de usar el modelo son cosas distintas, y ambos dependen del hardware y de la implementación. La clase se conecta con C03 (la atención es cara), con C09 (AutoML multiplica el cómputo) y con C38, que añade la reproducibilidad.

### B78-C21 — Perceptrón y redes multicapa

¿Cuál es el ladrillo más pequeño de una red? El perceptrón: una neurona que suma sus entradas multiplicadas por pesos, añade un sesgo y decide. Su idea central es que una sola neurona traza una frontera recta, de modo que solo separa bien lo que se puede separar con una línea.

El ejemplo clásico es la función «o exclusivo», que ninguna neurona sola resuelve y que dos capas sí. Apilar capas con no linealidades permite curvar la frontera. Lo que suele costar es ver por qué la no linealidad es imprescindible y cómo se cuentan los parámetros de una red: cada capa suma sus pesos y sus sesgos. La clase retoma C01 con más detalle y prepara C22, donde se explica cómo se ajustan esos pesos.

### B78-C22 — Retropropagación y optimización

¿Cómo se sabe cuánto mover cada peso de una red con millones de ellos? La retropropagación usa la regla de la cadena para calcular, desde el error final hacia atrás, cuánto contribuye cada peso a ese error. La optimización usa esa información para dar pasos pequeños que reduzcan la pérdida.

En la figura de la red diminuta se ve el mecanismo: el error de la salida se reparte entre los pesos y cada peso se corrige un poco. Lo que suele costar es la regla de la cadena y, sobre todo, la elección de la tasa de aprendizaje: si es muy grande, el modelo salta sin converger; si es muy pequeña, tarda una eternidad. La clase sigue a C21 y se conecta con C23, porque conviene frenar el ajuste antes de que memorice.

### B78-C23 — Regularización en redes

¿Cómo se evita que una red memorice en lugar de aprender? Una red con muchos parámetros puede ajustar hasta el ruido del entrenamiento. La regularización agrupa las técnicas que lo impiden: penalizar pesos grandes, apagar neuronas al azar durante el entrenamiento, parar antes de tiempo o ampliar los datos.

Un ejemplo breve: si la pérdida de entrenamiento baja sin parar mientras la de validación empieza a subir, el modelo ha comenzado a memorizar y conviene detenerse. Lo que suele costar es interpretar bien esas dos curvas y aceptar que un poco menos de ajuste en el entrenamiento suele dar más acierto fuera de él. La clase se conecta con C22, con B77 (la lógica de validar) y con C35, porque regularizar también cambia la incertidumbre del modelo.

### B78-C24 — CNN y datos estructurados

¿Cómo aprovecha una red la estructura espacial de los datos, como los píxeles de una imagen? Una red convolucional desliza un filtro pequeño por toda la entrada y reutiliza los mismos pesos en cada posición. La idea central es que un patrón útil, como un borde, lo es en cualquier lugar de la imagen.

Reutilizar pesos ahorra muchísimos parámetros. Un filtro de tres por tres sobre una imagen en gris, con ocho filtros, necesita solo ochenta parámetros, mientras que conectar cada píxel con cada salida de la misma forma exigiría millones. Lo que suele costar es visualizar qué hace un filtro y recordar que la idea sirve también para datos estructurados, como una rejilla de sensores. La clase se conecta con C21 y con C27, porque las capas convolucionales producen representaciones.

### B78-C25 — RNN y LSTM

¿Cómo recuerda una red lo que vio antes? Una red recurrente procesa una secuencia paso a paso y arrastra un estado interno que resume lo leído hasta ahora. La LSTM añade compuertas que deciden qué conservar, qué olvidar y qué mostrar, para evitar que la memoria se desvanezca en secuencias largas.

Un ejemplo breve: al predecir la siguiente palabra, la red mantiene un resumen de la frase hasta ese punto. Lo que suele costar es comprender el problema del gradiente que se desvanece, que dificulta aprender dependencias lejanas, y por qué las compuertas ayudan. La clase se conecta con C22, porque ahí se explica ese gradiente, con C26, donde la atención ofrece otra solución, y con C28, que aplica estas ideas a series.

### B78-C26 — Atención y Transformers

¿Cómo se calcula exactamente la atención? Esta clase detalla el mecanismo con un ejemplo numérico. Cada posición produce una consulta, una clave y un valor. Se comparan consultas con claves mediante un producto escalar, se divide por la raíz de la dimensión, se pasa por softmax para obtener pesos que suman uno y se mezclan los valores con esos pesos.

La figura mental es la de una búsqueda: la consulta pregunta, las claves responden «yo trato de esto» y los valores aportan el contenido. Un Transformer apila muchas capas de atención y añade información de posición, porque la atención por sí sola no sabe en qué orden aparecen las palabras. Lo que suele costar es el álgebra de matrices y la idea de varias cabezas de atención que miran cosas distintas. La clase profundiza en C03, usa las representaciones de C27 y cobra su peso en C19 por el costo cuadrático.

### B78-C27 — Embeddings y representación

¿Qué hace buena a una representación? Esta clase estudia cómo se aprenden los embeddings, cómo se mide la similitud entre ellos con el coseno y cómo se usan para buscar, agrupar o clasificar. La idea central es que una buena representación hace fácil la tarea que viene después.

Un ejemplo breve: con vectores de tres números, «rey» y «reina» pueden tener un coseno cercano a uno y «rey» y «mesa» uno bajo. Lo que suele costar es resistir la tentación de leer significados en cada dimensión y recordar que las distancias dependen de cómo se entrenó el modelo. También es importante detectar sesgos que la representación hereda de los datos. La clase profundiza en C05 y alimenta a C33, porque la transferencia reutiliza representaciones.

### B78-C28 — Modelos de series temporales

¿Qué familias de modelos existen para pronosticar? Esta clase ordena el panorama: modelos clásicos basados en la dependencia con el pasado, modelos de aprendizaje automático con variables de rezagos y modelos profundos como las redes recurrentes y los Transformers. La idea central es que ningún enfoque gana siempre y que la comparación honesta empieza por una línea base.

Un ejemplo breve: pronosticar la demanda de mañana con el valor de ayer o con el de hace una semana. Lo que suele costar es construir las variables de rezago sin filtrar información del futuro y elegir un horizonte de pronóstico razonable. La clase se conecta con C07, con C29 (los modelos clásicos que sirven de referencia) y con C25, que aporta las redes recurrentes.

### B78-C29 — ARIMA y baselines clásicos

¿Contra qué se compara un modelo de series temporales? Contra líneas base clásicas. Entre ellas están el pronóstico ingenuo, que repite el último valor, y el estacional ingenuo, que repite el valor del mismo momento del ciclo anterior. ARIMA es una familia de modelos que combina la dependencia con valores pasados, la diferenciación para quitar tendencias y la dependencia con errores pasados.

Un ejemplo breve: si una serie con ciclo de cuatro pasos repite 10, 12, 14, 11, el pronóstico estacional ingenuo acierta casi perfectamente y gana a modelos sofisticados. Lo que suele costar es la notación de los órdenes y la idea de diferenciar. La clase se conecta con C28, con C30 y con C32, porque los baselines también entran en los ensembles.

### B78-C30 — Estacionalidad y cambios de régimen

¿Qué hacer cuando la serie tiene ciclos y, de pronto, cambia de comportamiento? La estacionalidad es un patrón que se repite con período fijo, como la semana o el año. Un cambio de régimen es un salto estructural tras el cual la serie sigue otras reglas. La idea central es separar lo que se repite de lo que cambió para siempre.

Un ejemplo breve: unas ventas ficticias que suben cada diciembre muestran estacionalidad; si además un cambio de precios las desplaza a un nivel nuevo, hay un cambio de régimen. Lo que suele costar es distinguir un atípico aislado de un cambio duradero. La clase se conecta con C15 (la deriva general), con C29 y con C31, porque la incertidumbre del pronóstico se agranda tras un cambio.

### B78-C31 — Modelos probabilísticos de pronóstico

¿Cómo se expresa que un pronóstico es incierto? En vez de dar un solo número, un pronóstico probabilístico da una distribución, o al menos intervalos y cuantiles. Se evalúa con medidas como la pérdida de cuantil y la cobertura de los intervalos, que dicen si los intervalos del noventa por ciento contienen de verdad al noventa por ciento de los casos.

Un ejemplo breve: si un intervalo del ochenta por ciento contiene la realidad solo cinco veces de diez, está demasiado estrecho y es engañoso. Lo que suele costar es entender qué significa estar calibrado y por qué un solo número oculta información valiosa. La clase se conecta con C28 y C30, con C35, que distingue tipos de incertidumbre, y con C37, porque los intervalos suelen romperse fuera de la distribución.

### B78-C32 — Ensembles y stacking

¿Cómo se combinan modelos de forma más inteligente que un simple promedio? Esta clase trata el bagging, que promedia modelos entrenados con muestras distintas, el boosting, que entrena modelos en secuencia corrigiendo errores, y el stacking, donde un modelo final aprende a combinar las salidas de otros.

Un ejemplo breve: dos modelos que se equivocan en direcciones opuestas dan, al promediarse, un error menor que cualquiera de los dos. El riesgo del stacking es la fuga: si el modelo final se entrena con predicciones que los modelos base hicieron sobre sus propios datos de entrenamiento, el resultado es optimista. Por eso se usan predicciones fuera de muestra. La clase profundiza en C11 y se conecta con C34 y con C38, porque un ensemble cuesta más de reproducir.

### B78-C33 — Transferencia y adaptación

¿Cómo se adapta con cuidado un modelo preentrenado? Esta clase estudia el ajuste fino, que reentrena parte o todo el modelo con datos de la tarea nueva, y alternativas más ligeras que congelan casi todo y entrenan solo una cabeza pequeña. También trata la adaptación de dominio, cuando la tarea es la misma pero los datos cambian.

Un ejemplo breve: congelar las capas que detectan bordes y reentrenar solo la capa final con pocas imágenes ficticias. Lo que suele costar es decidir cuánto reentrenar sin olvidar lo aprendido y comprobar con datos separados que el cambio realmente ayudó. La clase profundiza en C13, usa las ideas de C27 y se conecta con C37, que evalúa la robustez tras adaptar.

### B78-C34 — AutoML y selección honesta

¿Cómo se usa AutoML sin engañarse? La clase se centra en la disciplina de evaluación. Si se prueban muchas configuraciones, el mejor resultado de validación está inflado por el azar de la selección. La idea central es reservar datos que nadie toque durante la búsqueda y mirarlos una sola vez, al final, o usar validación anidada.

Un ejemplo breve: entre cien modelos que en realidad valen lo mismo, el que quedó primero parece bueno solo porque tuvo suerte en la validación. Lo que suele costar es aceptar que la propia búsqueda es una fuente de sobreajuste y registrar cuántas configuraciones se probaron. La clase profundiza en C09, usa lo aprendido en B77 y se conecta con C38, porque probar muchas veces cuesta cómputo.

### B78-C35 — Incertidumbre epistémica y aleatoria

¿De dónde viene la duda de un modelo? Hay dos fuentes. La incertidumbre aleatoria es el ruido inherente del fenómeno: aunque supieras todo del modelo, el resultado seguiría variando, como en el lanzamiento de un dado justo. La incertidumbre epistémica es la que nace de saber poco: pocos datos o un modelo mal especificado. Esta última se puede reducir con más información; la primera, no.

Un ejemplo breve: pronosticar el siguiente número de un sorteo justo tiene incertidumbre aleatoria irreducible, y ningún modelo, por grande que sea, la elimina. Lo que suele costar es que, en la práctica, ambas se mezclan y no siempre se pueden separar con limpieza. La clase se conecta con C31, con C23 y con C37, porque fuera de la distribución la duda epistémica debería crecer.

### B78-C36 — Explicabilidad local y global

¿Se explica una predicción o el modelo entero? Una explicación local intenta decir por qué el modelo dio esta respuesta para este caso. Una explicación global resume qué variables importan en general y cómo influyen. Entre las herramientas están la importancia por permutación, los gráficos de dependencia parcial y las atribuciones por variable.

Un ejemplo breve: una variable puede ser decisiva en un caso individual y casi irrelevante en promedio. Lo que suele costar es la tentación de leer causas donde solo hay correlaciones, y el hecho de que variables muy correlacionadas se reparten la importancia de forma engañosa. La clase profundiza en C17 y se conecta con C35 y con C37.

### B78-C37 — Evaluación fuera de distribución

¿Qué pasa cuando el modelo ve algo distinto de lo que vio al entrenar? La evaluación fuera de distribución prueba el modelo con datos que difieren a propósito de los de entrenamiento: otra época, otra región, otro tipo de sensor. La idea central es que el acierto en datos parecidos no garantiza el acierto en datos distintos.

Un ejemplo breve: un modelo entrenado con datos de verano se prueba con datos de invierno. Lo que suele costar es construir una prueba que sea distinta de verdad, sin ser absurda, y resistir la tentación de reportar solo la métrica favorable. La clase se conecta con C15, con C33 y con C31, porque los intervalos y la calibración se degradan en estas condiciones.

### B78-C38 — Consumo computacional y reproducibilidad

¿Se puede repetir lo que se hizo, y a qué precio? Esta clase cierra el bloque con el lado práctico. Medir el consumo de tiempo, de memoria y de energía, fijar semillas aleatorias, registrar versiones de librerías y datos, y documentar cada decisión son hábitos que permiten que otra persona obtenga el mismo resultado.

Un ejemplo breve: dos ejecuciones con semillas distintas dan métricas algo diferentes; informar la media y la dispersión de varias ejecuciones es más honesto que reportar la mejor. Lo que suele costar es la disciplina, porque la reproducibilidad exacta puede depender del hardware. La clase cierra el círculo con C19, con C34 y con C32, y es el puente hacia B79 y B80.

## Conceptos clave paso a paso

### Una neurona, una capa, una red

Empecemos por lo más pequeño. Una neurona artificial recibe varios números. Multiplica cada uno por un peso, suma los resultados y añade un número llamado sesgo. Con ese total, que llamaremos z, aplica una función de activación. La salida es el resultado de esa función.

Los pesos y el sesgo son los parámetros: lo que el aprendizaje ajusta. Una capa es un grupo de neuronas que miran la misma entrada. Una red es una sucesión de capas, donde la salida de una es la entrada de la siguiente. Contar parámetros es sencillo: cada neurona tiene tantos pesos como entradas, más un sesgo.

### Por qué hace falta la no linealidad

Si la activación fuera la identidad, cada capa sería una operación lineal, y encadenar operaciones lineales da otra operación lineal. La red entera sería equivalente a una sola capa y solo podría trazar fronteras rectas. La función ReLU, que deja pasar los positivos y convierte los negativos en cero, es la activación más usada porque es barata y funciona bien. La sigmoide, que aplasta cualquier número a un valor entre cero y uno, sirve para leer la salida como una probabilidad.

### Pérdida, gradiente y descenso

La pérdida mide cuánto se equivoca el modelo en un ejemplo. Para clasificar con probabilidades se usa a menudo el logaritmo negativo de la probabilidad que el modelo dio a la clase correcta. Si el modelo dio 0,343 a la clase que era cierta, la pérdida es el logaritmo negativo de 0,343, que vale 1,070. Si hubiera dado 0,95, la pérdida sería pequeña.

El gradiente es la lista de derivadas de la pérdida respecto de cada parámetro. Cada derivada responde a una pregunta: si muevo este peso un poquito, ¿cuánto sube o baja la pérdida? El descenso del gradiente mueve cada peso un paso pequeño en la dirección que baja la pérdida. El tamaño del paso lo fija la tasa de aprendizaje.

### La regla de la cadena y la retropropagación

Una red es una composición de funciones. Para saber cómo afecta un peso de la primera capa a la pérdida final, hay que ir pasando por todas las capas intermedias. La regla de la cadena dice que la derivada de una composición es el producto de las derivadas de cada eslabón. La retropropagación es solo la forma ordenada y eficiente de aplicar esa regla: se empieza por el final, donde la derivada es simple, y se va hacia atrás reutilizando lo ya calculado.

### Sobreajuste y regularización

Una red con muchos parámetros puede aprender de memoria los ejemplos de entrenamiento, incluido su ruido. La señal de alarma es una pérdida de entrenamiento que baja mientras la de validación sube. Los remedios son varios: penalizar los pesos grandes, apagar neuronas al azar en cada paso, detener el entrenamiento a tiempo o conseguir más datos. Todos buscan lo mismo: que el modelo aprenda lo general y no lo particular.

### Atención: preguntar, comparar y mezclar

En la atención, cada posición produce tres vectores: consulta, clave y valor. La consulta de una posición se compara con las claves de todas las demás mediante un producto escalar, que mide cuánto se alinean dos vectores. Los resultados se dividen por la raíz de la dimensión para que no crezcan demasiado y se pasan por softmax, una función que los convierte en pesos positivos que suman uno. Con esos pesos se mezcla el contenido de los valores. El resultado es un resumen de la secuencia hecho a la medida de cada posición.

### Embeddings y similitud

Un embedding es un vector asociado a un objeto. Para medir qué tan parecidos son dos objetos se usa a menudo el coseno del ángulo entre sus vectores. Un coseno cercano a uno significa que apuntan casi en la misma dirección. Un coseno cercano a cero significa que son casi independientes. La idea no es que cada dimensión signifique algo, sino que la geometría del conjunto refleje parecidos útiles.

### El tiempo como estructura

Una serie temporal tiene componentes que conviene reconocer. La tendencia es el movimiento lento de fondo. La estacionalidad es el patrón que se repite con un período. El ruido es lo que queda. Un modelo clásico como ARIMA trabaja sobre la idea de que, tras diferenciar para quitar la tendencia, el presente depende de valores y errores pasados. Un modelo autorregresivo de primer orden con coeficiente 0,8 hace, por ejemplo, que una perturbación de 10 se reduzca a 8, 6,4, 5,12 y 4,096 en los pasos siguientes.

### Medir un pronóstico con honestidad

El error absoluto medio promedia cuánto se equivoca el modelo en unidades de la serie. Para comparar series distintas se usa una versión escalada, que divide por el error que cometería el pronóstico ingenuo en los datos de entrenamiento. Un valor menor que uno significa que el modelo supera a esa línea base. Esta comparación es el corazón de la evaluación predictiva y está tratada con más detalle en B77.

### Incertidumbre: dos orígenes

Distinguimos la incertidumbre aleatoria, que nace del ruido del propio fenómeno, de la epistémica, que nace de nuestro conocimiento limitado. La primera no desaparece con más datos. La segunda, sí en principio. Esta diferencia ayuda a decidir si vale la pena conseguir más información o si ya se tocó el techo de lo predecible.

### Deriva y fuera de distribución

Un modelo asume, sin decirlo, que el futuro se parecerá al pasado en lo esencial. La deriva ocurre cuando eso deja de ser cierto. Para vigilarla se comparan las distribuciones de los datos de entrenamiento y los recientes. Una medida habitual es el índice de estabilidad poblacional, que suma, por tramos, la diferencia de proporciones multiplicada por el logaritmo de su cociente.

### Explicar sin engañarse

Una explicación es un resumen del comportamiento del modelo. La importancia por permutación, por ejemplo, mide cuánto empeora el error al desordenar una variable. Dice qué usa el modelo, no qué causa el fenómeno. Recuerda siempre esa diferencia.

### Costo y reproducibilidad

El costo de un modelo tiene al menos tres partes: entrenarlo, ajustarlo y usarlo. A menudo domina la tercera si se usa mucho. La reproducibilidad pide fijar semillas, versiones y datos, y repetir con varias semillas para ver la dispersión. Un resultado que solo sale una vez es una anécdota.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: un paso completo en una red diminuta

Tomamos la red de la primera figura. La entrada es (1, 2) y la etiqueta verdadera es 1. Los pesos de la primera capa son: la neurona oculta 1 usa 0,5 y −1,0 con sesgo 0; la neurona oculta 2 usa 1,5 y 0,5 con sesgo −1. La salida usa pesos 1,0 y −0,5 con sesgo 0,1.

Paso 1, pase hacia delante. La suma de la neurona 1 es 0,5 por 1 más −1,0 por 2, que da −1,5. Con ReLU queda 0. La suma de la neurona 2 es 1,5 por 1 más 0,5 por 2 menos 1, que da 1,5, y con ReLU sigue en 1,5. La suma de salida es 1,0 por 0 más −0,5 por 1,5 más 0,1, que da −0,65. La sigmoide de −0,65 es 0,343. La pérdida es −ln(0,343) = 1,070.

Paso 2, retropropagación. Para la sigmoide con esta pérdida, la derivada respecto de la suma de salida es p menos y, o sea 0,343 − 1 = −0,657. El peso que une la neurona 2 con la salida recibe −0,657 por 1,5, que es −0,9855. La neurona 1 estaba apagada por la ReLU, así que no recibe ninguna corrección. La neurona 2 recibe −0,657 por −0,5 = 0,3285, y sus pesos de entrada reciben 0,3285 por 1 y 0,3285 por 2, es decir 0,3285 y 0,657.

Paso 3, actualización con tasa 0,5. Cada parámetro resta la tasa por su gradiente. Con los nuevos pesos, la probabilidad sube a 0,605 y la pérdida baja a 0,503. Un solo paso ya mejoró mucho. Observa una lección útil: una neurona apagada por ReLU no aprende en ese ejemplo.

```python
import math
x=[1.0,2.0]; W1=[[0.5,-1.0],[1.5,0.5]]; b1=[0.0,-1.0]; w2=[1.0,-0.5]; b2=0.1
z=[sum(W1[j][i]*x[i] for i in range(2))+b1[j] for j in range(2)]
h=[max(0,v) for v in z]
o=sum(w2[j]*h[j] for j in range(2))+b2
p=1/(1+math.exp(-o))
print(z, h, round(o,2), round(p,3), round(-math.log(p),3))
```

### Ejemplo 2: atención con tres posiciones

Una consulta es (1, 0). Hay tres claves: (1, 0), (0, 1) y (1, 1). Los valores son (10, 0), (0, 10) y (5, 5). Paso 1: los productos escalares con la consulta valen 1, 0 y 1. Paso 2: se dividen por la raíz de 2, que es 1,414, y quedan 0,707, 0 y 0,707. Paso 3: se aplica softmax. Las exponenciales son 2,028, 1 y 2,028, que suman 5,056. Los pesos son 0,401, 0,198 y 0,401, que suman uno.

Paso 4: se mezclan los valores. La primera coordenada es 0,401 por 10 más 0,198 por 0 más 0,401 por 5, que da 6,017. La segunda es 0,401 por 0 más 0,198 por 10 más 0,401 por 5, que da 3,983. La salida es (6,017, 3,983). La posición recoge sobre todo la información de las dos posiciones cuyas claves se parecen a su consulta.

### Ejemplo 3: embeddings y coseno

Con vectores ficticios de tres números, «rey» es (0,9; 0,1; 0,4), «reina» es (0,8; 0,2; 0,5) y «mesa» es (0,1; 0,9; 0,2). El coseno entre dos vectores es su producto escalar dividido por el producto de sus longitudes. Para rey y reina el resultado es 0,985. Para rey y mesa es 0,283. La lectura es clara: en este espacio inventado, rey y reina están muy cerca y mesa queda lejos. No olvides que estos números son una ilustración y no salen de ningún modelo real.

### Ejemplo 4: pronóstico ingenuo, estacional y escalado

Una serie ficticia con ciclo de cuatro pasos repite 10, 12, 14, 11 durante tres ciclos (doce valores de entrenamiento). Los cuatro valores siguientes de prueba son 10, 12, 14, 13. El pronóstico ingenuo repite el último valor, 11, cuatro veces. Sus errores absolutos son 1, 1, 3 y 2, y el promedio es 1,75. El pronóstico estacional ingenuo repite el ciclo: 10, 12, 14, 11. Sus errores son 0, 0, 0 y 2, y el promedio es 0,5. El pronóstico de la media, que vale 11,75, da errores 1,75, 0,25, 2,25 y 1,25, con promedio 1,375.

Para escalar, se calcula el error del pronóstico ingenuo dentro de los datos de entrenamiento. Las diferencias entre valores consecutivos son 2, 2, 3, 1, 2, 2, 3, 1, 2, 2, 3, que suman 23 en once pasos, es decir 2,091. El error escalado del ingenuo es 1,75 entre 2,091, que da 0,837. El del estacional es 0,5 entre 2,091, que da 0,239. Ambos son menores que uno respecto de esa referencia interna, pero el estacional es claramente mejor. Una línea base bien elegida sería difícil de batir para una red profunda con pocos datos.

### Ejemplo 5: por qué ayuda un ensemble

Tres modelos predicen tres valores reales: 10, 20 y 30. El modelo A da 12, 18 y 33; su error absoluto medio es 2,33. El modelo B da 8, 23 y 28; su error medio también es 2,33. El modelo C da 11, 19 y 31; su error medio es 1. Si promediamos A y B, obtenemos 10, 20,5 y 30,5, con error medio 0,33. El promedio de los tres da 10,33, 20 y 30,67, también con error 0,33. La ganancia aparece porque A y B se equivocan en direcciones opuestas. Si los dos se hubieran equivocado en la misma dirección, el promedio no habría mejorado nada.

### Ejemplo 6: índice de estabilidad poblacional

En entrenamiento, una variable ficticia caía en tres tramos con proporciones 0,5, 0,3 y 0,2. En datos recientes, las proporciones son 0,3, 0,3 y 0,4. El índice suma, por tramo, la diferencia de proporciones por el logaritmo del cociente. Tramo 1: (0,3 − 0,5) por ln(0,3/0,5). Tramo 2: cero. Tramo 3: (0,4 − 0,2) por ln(0,4/0,2). El total es 0,241. Como regla práctica y no universal, valores por encima de 0,2 suelen tomarse como señal de un cambio importante que merece revisión; el umbral concreto depende del contexto y no es una ley.

### Ejemplo 7: pérdida de cuantil y cobertura

Para el cuantil 0,9, la pérdida es 0,9 por el error si el valor real supera al pronóstico y 0,1 por el error en el otro caso. Si la realidad es 100 y el pronóstico del cuantil 0,9 es 90, la pérdida es 0,9 por 10, o sea 9. Si el pronóstico es 110, la pérdida es 0,1 por 10, o sea 1. La asimetría empuja al modelo a no quedarse corto. Para la cobertura, tomemos diez valores observados y un intervalo fijo de 95 a 108. Siete de los diez caen dentro, así que la cobertura es del setenta por ciento. Si el intervalo se anunciaba como del noventa por ciento, está mal calibrado.

### Ejemplo 8: contar parámetros y comparar costos

Una red con 784 entradas, una capa oculta de 128 neuronas y 10 salidas tiene 784 por 128 más 128 pesos en la primera capa y 128 por 10 más 10 en la segunda, lo que da 101.770 parámetros. Si añadimos una capa de 256 y otra de 128 antes de la salida, el total sube a 235.146. En una convolución con un filtro de 3 por 3 sobre una imagen de un canal y ocho filtros, bastan 80 parámetros. Una capa totalmente conectada que produjera la misma salida, con 26 por 26 posiciones y ocho canales sobre una imagen de 28 por 28, necesitaría más de cuatro millones de pesos. Una celda LSTM con entrada de tamaño 8 y estado de tamaño 32 tiene 5.248 parámetros. Estos conteos permiten estimar memoria y cómputo sin ejecutar nada.

## Errores frecuentes y malentendidos

- **Creer que más grande es siempre mejor.** Un modelo enorme puede rendir igual que uno pequeño en una tarea sencilla. Compáralo siempre con una línea base y mira el costo.
- **Barajar series temporales.** Mezclar al azar permite que el entrenamiento vea el futuro. Usa validación con origen móvil, como en la segunda figura.
- **Olvidar la línea base.** Un número de acierto sin referencia no dice nada. El pronóstico ingenuo o estacional es un rival honesto y a veces difícil de batir.
- **Tomar la mejor configuración de AutoML como estimación real.** Elegir el máximo de muchos intentos infla el resultado. Reserva datos intactos para una sola evaluación final.
- **Creer que una explicación revela causas.** La importancia que el modelo da a una variable describe el modelo, no el mundo.
- **Interpretar cada dimensión de un embedding.** Las dimensiones no tienen significado propio legible. Lo útil es la geometría conjunta.
- **Ignorar la deriva.** Un modelo que funcionó ayer puede fallar mañana. Vigila entradas y errores con el tiempo.
- **Confundir los dos tipos de incertidumbre.** Más datos reducen la epistémica, pero no el ruido propio del fenómeno.
- **Creer que una red predice sorteos justos.** Si el mecanismo es genuinamente aleatorio, no hay patrón que aprender y cualquier acierto aparente es azar o fuga de información.
- **Mezclar teoría, simulación, experimento y publicidad.** Un anuncio no es un experimento medido, y una simulación no es una medición del mundo real.
- **No registrar semillas ni versiones.** Sin ellas, otra persona no puede repetir tu resultado, y tú tampoco dentro de seis meses.
- **Usar el mismo conjunto para elegir y para evaluar.** Es la forma más común de sobreestimar un modelo.

## Glosario bilingüe

- **Red neuronal / neural network**: modelo formado por capas de neuronas que combinan entradas con pesos.
- **Perceptrón / perceptron**: neurona simple que suma entradas ponderadas y decide.
- **Peso y sesgo / weight and bias**: parámetros que se ajustan durante el aprendizaje.
- **Función de activación / activation function**: transformación no lineal aplicada a la suma de una neurona.
- **ReLU / rectified linear unit**: activación que deja pasar los positivos y anula los negativos.
- **Sigmoide / sigmoid**: activación que lleva cualquier número a un valor entre cero y uno.
- **Pérdida / loss**: medida de cuánto se equivoca el modelo.
- **Gradiente / gradient**: lista de derivadas de la pérdida respecto de los parámetros.
- **Retropropagación / backpropagation**: cálculo ordenado del gradiente con la regla de la cadena.
- **Tasa de aprendizaje / learning rate**: tamaño del paso en el descenso del gradiente.
- **Regularización / regularization**: técnicas para evitar que el modelo memorice.
- **Sobreajuste / overfitting**: ajuste excesivo al ruido del entrenamiento.
- **Convolución / convolution**: operación que desliza un filtro por la entrada reutilizando pesos.
- **Red recurrente / recurrent neural network**: red que procesa secuencias con un estado interno.
- **LSTM / long short-term memory**: red recurrente con compuertas que controlan la memoria.
- **Atención / attention**: mecanismo que pondera la importancia de cada posición.
- **Transformer / transformer**: arquitectura basada en capas de atención.
- **Embedding / embedding**: vector que representa a un objeto de forma útil.
- **Similitud del coseno / cosine similarity**: medida del parecido entre dos vectores por su ángulo.
- **Serie temporal / time series**: valores ordenados en el tiempo.
- **Estacionalidad / seasonality**: patrón que se repite con período fijo.
- **Cambio de régimen / regime change**: salto tras el cual la serie sigue otras reglas.
- **ARIMA / autoregressive integrated moving average**: familia clásica de modelos de series.
- **Línea base / baseline**: modelo sencillo contra el que se compara.
- **Origen móvil / rolling origin**: validación que avanza en el tiempo sin mezclar pasado y futuro.
- **Fuga de información / data leakage**: uso, durante el entrenamiento, de datos que no estarían disponibles al predecir.
- **Cuantil / quantile**: valor por debajo del cual queda una proporción dada de los casos.
- **Cobertura / coverage**: proporción de veces que un intervalo contiene el valor real.
- **Calibración / calibration**: coincidencia entre la confianza anunciada y la frecuencia real de acierto.
- **Ensemble / ensemble**: combinación de varios modelos.
- **Apilamiento / stacking**: modelo final que aprende a combinar las salidas de otros.
- **Transferencia / transfer learning**: reutilizar un modelo preentrenado en una tarea nueva.
- **Ajuste fino / fine-tuning**: reentrenar un modelo preentrenado con datos de la tarea nueva.
- **AutoML / automated machine learning**: automatización de la búsqueda de modelos e hiperparámetros.
- **Hiperparámetro / hyperparameter**: ajuste que se fija antes de entrenar.
- **Deriva / drift**: cambio de los datos que degrada al modelo.
- **Fuera de distribución / out of distribution**: datos distintos de los de entrenamiento.
- **Incertidumbre epistémica / epistemic uncertainty**: duda por falta de conocimiento.
- **Incertidumbre aleatoria / aleatoric uncertainty**: duda por el ruido propio del fenómeno.
- **Explicabilidad / explainability**: métodos para entender qué influye en una predicción.
- **Reproducibilidad / reproducibility**: capacidad de repetir un resultado.

## Al terminar podrás

- Describir una red neuronal como capas de pesos y activaciones y calcular a mano su pase hacia delante.
- Explicar con tus palabras qué hace la retropropagación y por qué importa la tasa de aprendizaje.
- Reconocer señales de sobreajuste y nombrar técnicas de regularización.
- Calcular una atención pequeña y explicar para qué sirven consultas, claves y valores.
- Medir la similitud entre embeddings con el coseno y señalar los límites de esa lectura.
- Validar un pronóstico con origen móvil y compararlo con líneas base ingenuas y estacionales.
- Distinguir tendencia, estacionalidad, ruido y cambio de régimen en una serie.
- Interpretar un intervalo de pronóstico y comprobar su cobertura.
- Explicar por qué un ensemble ayuda y cuándo no.
- Usar AutoML sin inflar la estimación del rendimiento.
- Detectar deriva con un indicador sencillo y decidir cuándo revisar un modelo.
- Separar incertidumbre epistémica de aleatoria.
- Leer una explicación local o global sin atribuirle causalidad.
- Estimar el costo de un modelo y documentar lo necesario para reproducirlo.

## El hilo entre las clases

Todo el bloque gira alrededor de una secuencia de preguntas que se repiten. Primero, ¿qué hace el modelo? Las clases sobre redes, Transformers y embeddings responden con arquitecturas. Segundo, ¿para qué tarea sirve? Las series temporales muestran una tarea donde el orden manda y donde las líneas base clásicas son rivales duros. Tercero, ¿cómo lo mejoramos? Ensembles, transferencia y AutoML son tres respuestas distintas, cada una con su riesgo de engañarnos.

Cuarto, ¿cuánto podemos fiarnos? Aquí entran la deriva, la incertidumbre, la evaluación fuera de distribución y la explicabilidad. Estas clases no añaden potencia: añaden prudencia. Y quinto, ¿cuánto cuesta y se puede repetir? El costo computacional y la reproducibilidad cierran el círculo y conectan con la práctica real.

Hay hilos más finos. La retropropagación de C22 es lo que permite entrenar las redes de C21, C24 y C25. La atención de C26 reemplaza a la memoria recurrente de C25 y produce las representaciones de C27, que la transferencia de C33 reutiliza. Los baselines de C29 son el rival que cualquier modelo de C28 debe batir y los ingredientes más naturales de un ensemble de C32. La calibración de C31 se apoya en la distinción de C35 y se pone a prueba en C37. Por último, la selección honesta de C34 es la versión, aplicada a la automatización, de la disciplina que enseñó B77.

Si tuvieras que resumir el hilo en una sola frase, sería esta: cada técnica poderosa necesita una comparación honesta, una medida de su incertidumbre y una cuenta de su costo.

## Debates abiertos y límites

Este bloque toca temas en los que la comunidad no está de acuerdo, y conviene presentarlos como tales. Uno es si los modelos profundos superan de forma consistente a los clásicos en series temporales. En algunos conjuntos de datos sí, en otros no, y la respuesta depende de la cantidad de datos, del horizonte y de la calidad de la comparación. No hay una respuesta única; hay que comprobarlo caso por caso.

Otro debate es hasta qué punto las explicaciones de modelos complejos son fiables. Algunas herramientas dan explicaciones inestables: pequeños cambios en los datos o en el método producen atribuciones distintas. Muchos investigadores recomiendan preferir modelos intrínsecamente sencillos cuando las decisiones son delicadas, y tratar las explicaciones posteriores como pistas, no como pruebas.

También se discute cómo evaluar modelos preentrenados enormes cuyos datos de entrenamiento no se conocen del todo. Si parte de la prueba estuvo, sin que nadie lo supiera, en el entrenamiento, los resultados quedan contaminados. Es una limitación real que obliga a tomar con cautela ciertos reportes.

Sobre el costo, se debate cuánto pesan la energía y el impacto ambiental frente al beneficio, y cómo medirlos de modo comparable. Las cifras que circulan dependen del hardware, del método de medición y de qué se incluya en la cuenta, así que debes buscar la fuente primaria antes de repetir una cifra.

Otro límite que merece atención es el de las afirmaciones comerciales. Hay productos que prometen «predecir» fenómenos con IA, y a veces la promesa es razonable y a veces no. La regla de este programa es sencilla: exige una línea base, una evaluación fuera de muestra y una descripción honesta de las condiciones. Y recuerda, una vez más, que ninguna técnica, clásica o moderna, ni la computación cuántica, predice un sorteo genuinamente aleatorio.

Por último, un límite de esta guía: describe el temario, no lo reemplaza. Los datos y casos son ficticios, y no constituyen recomendación de ningún tipo. Para cualquier decisión real, consulta fuentes primarias y personas cualificadas.

## Cómo estudiar el bloque

Una buena ruta tiene cuatro movimientos. Primero, lee el núcleo conceptual de corrido, las diez primeras clases, para formar el mapa mental sin detenerte en detalles. Segundo, vuelve a las clases de profundización en el orden del diagrama, siguiendo las flechas. Tercero, haz cada ejemplo a mano antes de mirar la solución. Cuarto, al final de cada clase, escribe en tus palabras una pregunta que el modelo no puede responder.

Para las redes, dibuja la red diminuta de la primera figura en una hoja y repite el cálculo con otros números. Para la atención, cambia la consulta y observa cómo se mueven los pesos. Para las series, genera una serie inventada con un ciclo, calcula los tres pronósticos simples y compara errores. Para AutoML, simula cien modelos que valen lo mismo y mira cuánto «gana» el mejor solo por suerte.

Reserva siempre un cuaderno de dudas. Cuando una clase use un término que no entiendes, anótalo y busca en el glosario. Si tras dos intentos no queda claro, déjalo marcado y sigue; muchas ideas se aclaran al verlas aplicadas.

Cuida el ritmo. Unas pocas sesiones cortas y frecuentes rinden más que una sesión larguísima. Y recuerda la regla de oro del bloque: ante cualquier resultado impresionante, pregúntate contra qué se comparó, con qué datos se probó y cuánto costó.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintiocho clases en su secuencia. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta. Has rehecho a mano los ejemplos guiados y obtienes los mismos números.

Como prueba final, intenta lo siguiente sin mirar. Calcula el pase hacia delante de una red de dos capas con tres números. Calcula una atención con tres posiciones. Evalúa tres pronósticos simples sobre una serie con ciclo y compáralos con una referencia escalada. Explica por qué un ensemble de modelos idénticos no ayuda. Describe un caso donde la deriva degradaría un modelo y qué indicador usarías para detectarla. Y redacta, en un párrafo, qué información te daría una explicación local y qué no.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Las veintiocho clases de B78 son fichas de temario por desarrollar.

## Referencias

- Goodfellow, I., Bengio, Y. y Courville, A., *Deep Learning*, MIT Press: texto de referencia sobre redes neuronales, retropropagación y regularización. Consulta en línea no verificada de la edición.
- Vaswani, A. y otros, «Attention Is All You Need», artículo que presentó la arquitectura Transformer. Consulta en línea no verificada.
- Hyndman, R. J. y Athanasopoulos, G., *Forecasting: Principles and Practice*: libro sobre pronóstico de series temporales, con líneas base, ARIMA y evaluación. Consulta en línea no verificada de la edición vigente.
- Box, G. E. P. y Jenkins, G. M., *Time Series Analysis: Forecasting and Control*: obra clásica sobre modelos ARIMA. Consulta en línea no verificada de la edición.
- Molnar, C., *Interpretable Machine Learning*: libro sobre explicabilidad de modelos. Consulta en línea no verificada.
- Breiman, L., «Random Forests», artículo clásico sobre ensembles de árboles. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B77 Evaluación predictiva](../B77/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B79 Aprendizaje por refuerzo →](../B79/README.md)**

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
