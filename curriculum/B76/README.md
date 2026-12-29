<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 76 — Aprendizaje automático

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1508 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1508-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B75 Interfaces educativas](../B75/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B77 Evaluación predictiva →](../B77/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 76 — Aprendizaje automático](../../assets/diagramas/bloques/B76.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque enseña a construir y a evaluar modelos que aprenden de datos. La idea es sencilla de decir y difícil de hacer bien. En lugar de escribir a mano las reglas de un programa, mostramos al ordenador muchos ejemplos y dejamos que ajuste una regla por su cuenta. Después comprobamos si esa regla sirve con ejemplos que no ha visto.

Lo que el bloque busca es una introducción rigurosa. Eso significa modelos simples, evaluación honesta y reproducibilidad, todo ello antes de pasar a las redes neuronales. Empezamos por lo más sobrio: una tabla de datos, una pregunta y una línea base contra la que comparar. Solo después aparecen los modelos con más piezas, como los árboles, los vecinos cercanos, los bosques aleatorios y el refuerzo de gradiente.

Casi todo el aprendizaje automático cabe en una frase: se busca una función que transforme características en una predicción, y se mide su error en datos nuevos. Cada palabra de esa frase tiene su propia clase. Las características son las variables de entrada. La predicción puede ser un número, y entonces hablamos de regresión, o una categoría, y entonces hablamos de clasificación. El error en datos nuevos es la generalización, y es lo único que de verdad importa.

Hay una segunda mitad del bloque, tan importante como la primera. Es la que enseña a desconfiar con método. Un modelo puede brillar con los datos que ya conoce y fracasar con los demás. Puede parecer buenísimo porque la pregunta era trivial. Puede esconder una fuga de información que nadie notó. Puede dar un resultado que no se repite al día siguiente. Esa mirada crítica es el hilo que atraviesa los veintinueve temas.

Una advertencia que conviene hacer desde ya, porque este es un programa de estudio sobre azar e incertidumbre. El aprendizaje automático no puede predecir un sorteo genuinamente aleatorio. Si los resultados de un sorteo no dependen de nada que podamos observar, ningún modelo, por sofisticado que sea, encontrará una regla útil. Lo máximo que logrará es ajustarse al ruido de los sorteos pasados y fallar con los siguientes. La computación cuántica no cambia esto. Y cuando alguien presente una cifra espectacular, hay que preguntar si es teoría, simulación, resultado experimental o afirmación comercial, y con qué línea base clásica se comparó.

Este documento es una guía de estudio. No sustituye a las clases, pero explica con calma qué se estudia en cada una, cómo se enlazan y qué se espera que domines al final. Los números de los ejemplos se calcularon con código en Python y puedes repetirlos. El bloque tiene veintinueve clases, y todas ellas son fichas de temario revisado que están por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

## Por qué está en ese lugar de la ruta

El bloque tiene tres prerrequisitos: [B04](../B04/README.md), que es Álgebra lineal, [B21](../B21/README.md), que es Estadística descriptiva, y [B25](../B25/README.md), que es Regresión y causalidad. Cada uno aporta algo distinto, y los tres son necesarios.

Del álgebra lineal viene el lenguaje de los datos. Una tabla de números es una matriz, cada fila de ejemplos es un vector, y casi todos los modelos de este bloque se escriben como productos de vectores y matrices. También viene la geometría: distancias entre puntos, proyecciones y direcciones de máxima variación. Sin esas ideas, los vecinos cercanos, las máquinas de vectores soporte y la reducción dimensional parecen recetas sin sentido.

De la estadística descriptiva vienen los hábitos de mirar antes de modelar. Resumir una variable con su media y su dispersión, dibujar un histograma, detectar valores raros y entender qué es una distribución son pasos previos a cualquier modelo. La preparación de datos de este bloque es, en buena parte, esa estadística descriptiva puesta al servicio de una predicción.

De la regresión y la causalidad viene el primer modelo serio y una advertencia importante. La regresión lineal es el modelo de referencia de todo el bloque. La advertencia es que predecir no es explicar. Un modelo puede predecir bien porque una variable acompaña a otra, sin que una cause a la otra. Ese matiz, aprendido en B25, evita sacar conclusiones causales de un modelo que solo fue entrenado para predecir.

Mirando hacia delante, el bloque está justo antes de [B77](../B77/README.md), que es Evaluación predictiva. Allí se estudian con más profundidad las métricas, la calibración de probabilidades y la comparación de modelos. B76 plantea lo esencial de la evaluación, porque no se puede entrenar sin evaluar, pero deja el estudio fino para el bloque siguiente. Todo esto ocurre antes de las redes neuronales, y esa es la razón de la justificación del bloque: primero modelos simples, evaluación y reproducibilidad. Una red profunda sin esos cimientos es una caja que da números que nadie sabe comprobar.

Hay además una razón de método. Los modelos simples se entienden por dentro. Con una regresión lineal puedes leer cada coeficiente. Con un árbol de decisión puedes dibujar la regla. Con vecinos cercanos puedes señalar los casos parecidos que justifican una predicción. Esa transparencia es la mejor escuela para aprender qué puede salir mal, y por eso el bloque la conserva hasta el final.

## Antes de empezar

Conviene traer tres cosas. La primera es soltura con vectores y matrices a nivel básico: saber qué es un producto escalar y qué es una distancia entre dos puntos. La segunda es soltura con la media, la desviación típica y la idea de distribución. La tercera es haber visto una regresión lineal simple, con su pendiente y su ordenada, y haber entendido qué es un residuo.

No hace falta saber programar a fondo. Los fragmentos de código son cortos y usan solo la biblioteca estándar de Python, de modo que no tienes que instalar nada para repetirlos. Los programas profesionales de aprendizaje automático usan bibliotecas especializadas, y se mencionan para que sepas que existen, pero lo que importa aquí es entender el cálculo. Si sabes leer un resultado y compararlo con el tuyo, es suficiente.

Tres hábitos te ayudarán desde la primera clase. El primero es escribir antes la pregunta que quieres responder y qué significaría acertar. El segundo es calcular una línea base antes de entrenar nada. El tercero es guardar un tramo de datos que no tocarás hasta el final. Con esos tres hábitos se evitan casi todos los errores clásicos del bloque.

Una nota sobre la notación. La letra x, en minúscula y a veces en negrita, designa las características de un ejemplo. La letra y designa lo que queremos predecir, que se llama etiqueta u objetivo. El símbolo con acento circunflejo sobre la y significa la predicción del modelo, y la diferencia entre ambas es el error. La letra n es el número de ejemplos. Cada símbolo nuevo se explica la primera vez que aparece, y el glosario del final reúne los términos con su equivalente en inglés, útil para leer documentación y artículos.

Y una cuestión de ánimo. El aprendizaje automático tiene fama de ser misterioso. Aquí el camino es el contrario: primero la intuición, luego la definición, después el ejemplo y, por último, el error típico. Casi todo lo que hace un modelo se puede describir como «buscar la regla que menos se equivoque con los datos que tengo, sin pasarme de lista». Esa última cláusula es la que da trabajo.

## Mapa del bloque

El bloque tiene veintinueve clases repartidas en dos fases. La primera, el núcleo conceptual, reúne diez clases que construyen el vocabulario y las ideas de evaluación: características, etiquetas, entrenamiento, validación, prueba, línea base, regresión, clasificación, regularización y generalización. La segunda, de profundización y transferencia, reúne diecinueve clases. Allí se prepara el dato, se estudian los modelos concretos, se explora el aprendizaje sin etiquetas y se cierra con el rigor de un proyecto: tuberías, validación cruzada, ajuste de hiperparámetros, desbalance, interpretación de errores y reproducibilidad.

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas indican «ayuda a entender a». Fíjate en que la evaluación (validación, prueba, línea base) está en el centro, porque todos los modelos dependen de ella.

```mermaid
flowchart TD
  F[Características y etiquetas] --> E[Entrenamiento]
  E --> V[Validación y prueba]
  V --> B[Línea base]
  B --> R[Regresión]
  B --> C[Clasificación]
  R --> RG[Regularización]
  C --> RG
  RG --> G[Generalización]
  F --> P[Preparación, variables, codificación, escalado]
  P --> M[Modelos: lineal, logístico, árboles, vecinos, SVM]
  G --> M
  M --> EN[Bosques y refuerzo de gradiente]
  P --> NS[Sin etiquetas: agrupamiento y reducción]
  M --> T[Tuberías, validación cruzada, hiperparámetros]
  T --> D[Desbalance e interpretación de errores]
  D --> RP[Reproducibilidad y costos]
```

La primera figura es el reparto de los datos. Es quizá la imagen más importante de todo el bloque. Muestra una barra dividida en tres tramos y para qué sirve cada uno. El tramo de entrenamiento es donde el modelo ajusta sus parámetros. El de validación es donde tú eliges entre modelos y entre configuraciones. El de prueba es la nota final, que se mira una sola vez. Los porcentajes de la figura son un ejemplo. Lo esencial es la regla de oro que aparece al pie: lo que decide no puede ser lo que evalúa.

![Reparto de los datos en entrenamiento, validación y prueba, con el papel de cada tramo](../../assets/diagrams/B76/01-ciclo-de-datos.svg)

La segunda figura es un gráfico esquemático de la relación entre la complejidad de un modelo y su error. La curva de entrenamiento siempre baja a medida que el modelo se vuelve más flexible. La curva de validación baja al principio, toca fondo y luego sube. A la izquierda del mínimo está el subajuste, donde el modelo es tan simple que no capta lo que hay. A la derecha está el sobreajuste, donde el modelo memoriza hasta el ruido. Es una ilustración cualitativa y no usa datos reales, pero la forma es la que verás una y otra vez, y gran parte del bloque consiste en aprender a movernos por ese gráfico.

![Curvas esquemáticas de error de entrenamiento y de validación según la complejidad del modelo](../../assets/diagrams/B76/02-complejidad-y-error.svg)

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B76-C01 — Features](B76-C01.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C02 — Etiquetas](B76-C02.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C03 — Entrenamiento](B76-C03.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C04 — Validación](B76-C04.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C05 — Prueba](B76-C05.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C06 — Baseline](B76-C06.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C07 — Regresión](B76-C07.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C08 — Clasificación](B76-C08.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C09 — Regularización](B76-C09.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C10 — Generalización](B76-C10.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C11 — Preparación y separación de datos](B76-C11.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C12 — Ingeniería de variables](B76-C12.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C13 — Codificación categórica](B76-C13.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C14 — Escalado e imputación](B76-C14.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C15 — Regresión lineal como baseline](B76-C15.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C16 — Regresión logística](B76-C16.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C17 — Árboles de decisión](B76-C17.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C18 — Vecinos cercanos](B76-C18.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C19 — Máquinas de vectores soporte](B76-C19.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C20 — Random forests](B76-C20.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C21 — Gradient boosting](B76-C21.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C22 — Aprendizaje no supervisado](B76-C22.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C23 — Clustering](B76-C23.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C24 — Reducción dimensional](B76-C24.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C25 — Pipelines y validación cruzada](B76-C25.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C26 — Selección de hiperparámetros](B76-C26.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C27 — Desbalance de clases](B76-C27.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C28 — Interpretación de errores](B76-C28.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
| [B76-C29 — Reproducibilidad y costos](B76-C29.md) | 📝 ficha (por desarrollar) | B04, B21, B25 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue un guion: la pregunta que responde, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas de temario revisado cuyo desarrollo está pendiente; la tabla de arriba muestra el estado real de cada una.

### B76-C01 — Features

La pregunta es qué información le damos al modelo para que pueda decidir. Una característica, o feature, es una columna de la tabla de datos: una cantidad medida o registrada para cada ejemplo. La idea central es que el modelo solo ve lo que le damos. Si la característica útil no está en la tabla, ningún algoritmo podrá inventarla.

Un ejemplo breve: para estimar el precio de un piso ficticio, las características pueden ser la superficie, el número de habitaciones y el barrio. Cada piso es una fila, y la fila entera, vista como una lista de números, es un vector. Aquí entra el álgebra lineal de B04: cuántas características hay es la dimensión del espacio donde viven los ejemplos.

Lo que más cuesta es decidir qué incluir. Más características no siempre ayudan, porque algunas aportan ruido y otras repiten lo que ya dicen las demás. También cuesta aceptar que una característica puede estar disponible hoy y no estarlo cuando el modelo se use de verdad. Conecta con Etiquetas, porque ambas forman el par entrada-salida, y con Ingeniería de variables, que las transforma.

### B76-C02 — Etiquetas

Esta clase responde a qué queremos predecir y de dónde sale la respuesta correcta con la que se entrena. La etiqueta, u objetivo, es la columna que el modelo debe aprender a anticipar. Puede ser un número, como el precio, o una categoría, como «aprobó» o «no aprobó». La idea central es que una etiqueta es una decisión humana de medición, y puede tener errores o sesgos igual que cualquier otro dato.

Un ejemplo breve: si queremos predecir qué correos son basura, alguien tuvo que marcar muchos correos como basura o no basura. Si esas personas se equivocaron o discreparon, el modelo hereda esa confusión. La etiqueta de entrenamiento no es la verdad del mundo, es la verdad registrada.

Cuesta distinguir entre la etiqueta que queremos y la que tenemos. A veces el objetivo real es difícil de medir y se usa un sustituto, y el modelo aprende a predecir el sustituto. También cuesta ver cuándo la etiqueta se conoce demasiado tarde para ser útil. Conecta con Features y con Clasificación y Regresión, que se definen según el tipo de etiqueta.

### B76-C03 — Entrenamiento

La pregunta es cómo aprende un modelo. Entrenar significa buscar los valores de los parámetros que hagan mínimo el error sobre los datos de entrenamiento. Los parámetros son los números internos del modelo, como la pendiente y la ordenada de una recta. La idea central es la función de pérdida: una fórmula que resume cuánto se equivoca el modelo, y que el entrenamiento intenta reducir.

Un ejemplo breve: una recta que predice y a partir de x tiene dos parámetros. La pérdida habitual es el error cuadrático medio, que es el promedio de las diferencias al cuadrado entre lo real y lo predicho. En la regresión lineal hay una fórmula cerrada para el mínimo. En otros modelos se avanza paso a paso en la dirección en que la pérdida baja, un procedimiento llamado descenso de gradiente.

Lo que cuesta es entender la diferencia entre parámetros, que el modelo aprende, e hiperparámetros, que tú fijas antes de entrenar. También cuesta aceptar que reducir la pérdida de entrenamiento no es el objetivo final. Conecta con Validación, que comprueba si lo aprendido sirve, y con Regularización, que modifica la pérdida.

### B76-C04 — Validación

La pregunta es cómo elegir entre varias opciones sin engañarnos. El conjunto de validación es un tramo de datos que el modelo no usó para ajustar sus parámetros y que sirve para comparar modelos y configuraciones. La idea central es que el error medido sobre los mismos datos con que se entrenó es un optimista incurable. El de validación es una estimación más honesta.

Un ejemplo breve: probamos un modelo sencillo y otro más complejo. El complejo gana en entrenamiento, pero pierde en validación. Eso nos dice que está memorizando. Elegimos el sencillo. Sin el tramo de validación habríamos elegido el equivocado.

Cuesta sobre todo la disciplina. Cada vez que decides algo mirando la validación, le cuentas un poco de su contenido al modelo, y a fuerza de decidir mucho se vuelve también optimista. Por eso existe el tramo de prueba. Conecta con Prueba, con Generalización y, más adelante, con Pipelines y validación cruzada, que usa los datos con más eficiencia.

### B76-C05 — Prueba

Responde a la pregunta de cuánto puedes esperar de tu modelo en el futuro. El conjunto de prueba es un tramo apartado desde el principio, que no se usa ni para entrenar ni para elegir. Se mira una vez, al final, y su resultado es la estimación honesta del rendimiento. La idea central es que la prueba solo es útil mientras siga sin tocar.

Un ejemplo breve: tras elegir modelo con la validación, se calcula el error en la prueba y se informa. Si el resultado decepciona, la tentación es volver a ajustar mirando la prueba. Pero eso la convierte en validación, y ya no queda ninguna medida neutral. Lo honesto es declarar el resultado, o conseguir datos nuevos.

Lo que cuesta es resistir la tentación. También cuesta ver que la prueba solo vale si se parece al uso real. Si los datos futuros son de otra época o de otra población, la nota de la prueba no se traslada. Conecta con Validación, con Generalización y con Reproducibilidad, porque la separación debe poder repetirse.

### B76-C06 — Baseline

La pregunta es contra qué nos comparamos. Una línea base es un modelo muy simple que sirve de punto de referencia: predecir siempre la media, siempre la clase más frecuente o una regla trivial. La idea central es que un resultado solo significa algo frente a una comparación. Un error de 4 no es bueno ni malo hasta que sabes que la línea base tenía un error de 60.

Un ejemplo breve: si el ochenta por ciento de los casos es de una clase, un modelo que siempre responde esa clase acierta el ochenta por ciento sin aprender nada. Un modelo sofisticado con un setenta y cinco de acierto es peor que no hacer nada. Esta clase enseña a calcular la línea base antes de entrenar. En un bloque que insiste en comparar con una línea clásica, es la clase que lo hace explícito.

Cuesta porque comparar con algo tan simple parece poco ambicioso. Es lo contrario: protege del autoengaño. Conecta con Regresión lineal como baseline, con Desbalance de clases y con todo el bloque, pues cada modelo posterior se juzga frente a una línea base.

### B76-C07 — Regresión

La pregunta es cómo predecir una cantidad continua. La regresión es la familia de problemas en que la etiqueta es un número: un precio, una temperatura, un tiempo. La idea central es que el modelo devuelve un valor y se mide cuánto se aleja del real. Las medidas típicas son el error cuadrático medio, su raíz y el error absoluto medio.

Un ejemplo breve: si el modelo predice 12 y el valor real es 15, el error es 3 y el error cuadrático de ese caso es 9. Elevar al cuadrado castiga mucho más los errores grandes que los pequeños. El error absoluto, en cambio, trata todos por igual. La elección de medida es una decisión sobre qué errores duelen más.

Cuesta interpretar las unidades: el error cuadrático medio está en unidades al cuadrado, y su raíz vuelve a las unidades originales. También cuesta recordar que predecir bien no es explicar causas. Conecta con Regresión y causalidad de B25, con Regresión lineal como baseline y con Regularización.

### B76-C08 — Clasificación

La pregunta es cómo predecir una categoría. En la clasificación la etiqueta es una clase: spam o no spam, enfermo o sano en un ejemplo ficticio, una de varias especies. La idea central es que el modelo suele producir una puntuación o una probabilidad, y luego un umbral la convierte en una decisión. Mover el umbral cambia los tipos de error que se cometen.

Un ejemplo breve: con una matriz de confusión se cuentan cuatro casos. Los verdaderos positivos y los verdaderos negativos son aciertos. Los falsos positivos son alarmas falsas y los falsos negativos son casos que se escaparon. De ahí salen la precisión, que responde a «de lo que marqué como positivo, ¿cuánto lo era?», y la exhaustividad, o recall, que responde a «de lo que era positivo, ¿cuánto encontré?».

Lo que cuesta es que la exactitud global engaña cuando las clases están desiguales, como veremos en un ejemplo. Conecta con Regresión logística, con Desbalance de clases y con Interpretación de errores, y retoma las probabilidades de los bloques anteriores.

### B76-C09 — Regularización

La pregunta es cómo evitar que un modelo se pase de listo. La regularización añade a la pérdida un castigo por la complejidad, por ejemplo por tener coeficientes grandes. La idea central es aceptar un pequeño aumento del error de entrenamiento a cambio de un modelo más estable con datos nuevos.

Un ejemplo breve: en la regresión de cresta se suma a la pérdida un término proporcional a la suma de los cuadrados de los coeficientes, controlado por un número que llamamos lambda. Con lambda cero no hay castigo. Con lambda muy grande los coeficientes se encogen hacia cero y el modelo se vuelve casi una constante. Entre medio hay un punto bueno. Veremos con cifras que, cuando el modelo ya es simple, regularizar más no ayuda.

Cuesta saber cuánto regularizar, porque lambda es un hiperparámetro que se elige con validación. También cuesta recordar que las variables deben estar en escalas comparables para que el castigo sea justo. Conecta con Generalización, con Escalado e imputación y con Selección de hiperparámetros.

### B76-C10 — Generalización

La pregunta central de todo el aprendizaje automático: ¿funcionará con datos que no he visto? Generalizar es rendir bien más allá de los ejemplos de entrenamiento. La idea central es la tensión entre subajuste y sobreajuste, que la segunda figura de este documento resume. Un modelo demasiado simple no capta la señal. Uno demasiado flexible capta también el ruido.

Un ejemplo breve: un modelo de vecinos cercanos con un solo vecino acierta siempre con sus datos de entrenamiento, porque cada punto es su propio vecino. Con datos nuevos acierta bastante menos. Esa distancia entre el error de entrenamiento y el de validación es una medida práctica del sobreajuste.

Cuesta aceptar que generalizar depende también de que los datos futuros se parezcan a los pasados. Si el mundo cambia, el modelo envejece. Conecta con Validación, Prueba y Regularización, y cierra la fase conceptual. Es la idea que reaparece en todas las clases siguientes.

### B76-C11 — Preparación y separación de datos

La pregunta es cómo dejar los datos listos sin contaminarlos. Preparar es limpiar, revisar valores ausentes, corregir tipos y, sobre todo, separar en entrenamiento, validación y prueba antes de aprender nada de ellos. La idea central es que toda transformación que aprende algo de los datos, como una media, debe aprenderse solo del entrenamiento.

Un ejemplo breve: si calculas la media de una variable con todo el conjunto y luego separas, la información de la prueba ya se coló en el entrenamiento. Es una fuga de datos. En los datos del ejemplo de este bloque, la media de todos y la media del entrenamiento difieren, y esa diferencia, aunque pequeña, es la huella de la fuga. Cuando los datos son temporales, la separación debe respetar el orden del tiempo y no mezclar pasado con futuro.

Cuesta ver las fugas sutiles: una variable que se registra después del hecho que se predice, filas duplicadas repartidas entre tramos o varios registros de la misma persona en tramos distintos. Conecta con Escalado e imputación, con Pipelines y con Reproducibilidad.

### B76-C12 — Ingeniería de variables

La pregunta es cómo ayudar al modelo creando mejores características. La ingeniería de variables transforma o combina columnas para que la señal sea más fácil de captar. La idea central es que un modelo simple con buenas variables suele superar a uno complejo con variables pobres.

Un ejemplo breve: de una fecha se pueden sacar el día de la semana y el mes, que quizá importan más que la fecha cruda. De dos columnas, superficie y habitaciones, puede crearse la superficie por habitación. Una transformación logarítmica convierte una variable muy asimétrica en una más manejable. Cada variable nueva es una hipótesis sobre qué importa.

Cuesta la tentación de inventar demasiadas variables y encontrar una que, por casualidad, funcione bien en validación. Eso es sobreajustar a la validación. Conecta con Features, con Codificación categórica y con Reducción dimensional, que hace lo contrario: resumir muchas variables en pocas.

### B76-C13 — Codificación categórica

La pregunta es cómo hablar con un modelo numérico de cosas que no son números. Una variable categórica toma valores como «norte», «sur» y «este», que no tienen orden ni distancia. La codificación las convierte en números de modo que el modelo no invente relaciones falsas. La idea central es que numerar las categorías como 1, 2 y 3 sugiere un orden y una cercanía que no existen.

Un ejemplo breve: la codificación de una columna por indicadores crea una columna nueva por categoría, con un uno donde corresponde y ceros en el resto. Así «sur» no es «el doble de norte». Cuando una variable sí tiene orden, como «bajo, medio, alto», se puede codificar con números ordenados.

Cuesta cuando hay muchísimas categorías, porque las columnas se multiplican, y cuando aparecen categorías nuevas en los datos de uso que el modelo nunca vio. Conecta con Preparación de datos y con Ingeniería de variables, y condiciona qué modelos se pueden usar, pues los árboles y las regresiones las tratan de modos distintos.

### B76-C14 — Escalado e imputación

La pregunta es qué hacer cuando las variables tienen escalas muy distintas o faltan valores. Escalar es poner las variables en rangos comparables, por ejemplo restando la media y dividiendo por la desviación típica. Imputar es rellenar los valores ausentes con una estimación razonable, como la mediana. La idea central es que ambas operaciones aprenden números de los datos y por eso deben calcularse solo con el entrenamiento.

Un ejemplo breve: si una variable mide metros cuadrados, con valores de cientos, y otra mide habitaciones, con valores de unos pocos, los vecinos cercanos darán casi todo el peso a la primera, porque sus diferencias son mucho mayores. Escalar reparte el peso de forma justa.

Cuesta recordar que no todos los modelos lo necesitan: los árboles no se ven afectados por el escalado. Y cuesta ver que imputar oculta información, pues a veces el hecho de que falte un dato ya es informativo. Conecta con Regularización, con Vecinos cercanos y con Pipelines, que garantizan que estos pasos no se contaminen.

### B76-C15 — Regresión lineal como baseline

La pregunta es por qué el primer modelo serio casi siempre es una recta. La regresión lineal predice una combinación ponderada de las características más una constante. La idea central es que es rápida, interpretable y sorprendentemente difícil de superar en muchos problemas, de modo que sirve de línea base para todo lo demás.

Un ejemplo breve: en el ejemplo guiado de este bloque, una recta ajustada con treinta datos reduce el error de la predicción por la media de casi sesenta a poco más de cuatro. Si un modelo complicado no mejora a una recta, no merece la complejidad. Cada coeficiente se lee como cuánto cambia la predicción al subir una unidad esa variable, manteniendo las otras fijas.

Cuesta interpretar los coeficientes cuando las variables están correlacionadas entre sí, y no confundir lectura predictiva con lectura causal. Conecta con Regresión y causalidad de B25, con Regularización y con Baseline.

### B76-C16 — Regresión logística

La pregunta es cómo predecir una probabilidad cuando la etiqueta es de dos clases. A pesar de su nombre, la regresión logística es un modelo de clasificación. Calcula una combinación lineal de las características y la pasa por la función logística, que convierte cualquier número en un valor entre cero y uno. La idea central es que el resultado se lee como probabilidad.

Un ejemplo breve: si la combinación lineal vale cero, la probabilidad es 0,5. Si vale 1,5, es 0,8176. Si vale menos dos, es 0,1192. El exponencial del coeficiente indica cuánto se multiplican las odds, o razones de probabilidad, al subir una unidad esa variable. Las odds son la probabilidad dividida por su complemento.

Cuesta distinguir la probabilidad del modelo de la probabilidad real: un modelo mal calibrado puede decir 0,9 y acertar mucho menos. Conecta con Clasificación, con Regresión lineal como baseline y con Evaluación predictiva de B77.

### B76-C17 — Árboles de decisión

La pregunta es cómo predecir con una cadena de preguntas de sí o no. Un árbol divide los datos con reglas del tipo «¿la variable es mayor que tal valor?» y repite el proceso en cada rama, hasta llegar a una hoja con una predicción. La idea central es elegir, en cada paso, la pregunta que deja los grupos más puros.

Un ejemplo breve: una forma de medir la pureza es la impureza de Gini. Un grupo mitad y mitad tiene impureza 0,5. Si una pregunta lo reparte en dos grupos, uno con 45 positivos y 5 negativos y otro con 5 positivos y 45 negativos, cada uno tiene impureza 0,18, y la mezcla ponderada baja a 0,18. La mejora es de 0,32. Esa pregunta es muy buena.

Cuesta porque un árbol sin límite memoriza los datos: crece hasta una hoja por ejemplo. Se controla limitando la profundidad. Conecta con Random forests y Gradient boosting, que combinan muchos árboles, y con Interpretación de errores, porque un árbol pequeño se puede leer.

### B76-C18 — Vecinos cercanos

La pregunta es si se puede predecir mirando a los casos más parecidos. En el método de los k vecinos más cercanos, para predecir un ejemplo nuevo se buscan los k ejemplos de entrenamiento más próximos y se vota o se promedia. La idea central es que no hay fase de entrenamiento en sentido estricto: el modelo es los propios datos.

Un ejemplo breve: en un conjunto sintético de doscientos puntos, con k igual a 1 el acierto sobre los propios datos de entrenamiento es perfecto, y en datos nuevos es de 0,781. Con k igual a 15 es de 0,801 y con 51, de 0,814. El valor de k es un hiperparámetro que controla la flexibilidad.

Cuesta porque depende por completo de la noción de distancia, y por eso del escalado. Se vuelve lento con muchos datos y funciona peor con muchísimas variables. Conecta con Escalado, con Álgebra lineal de B04 y con Generalización.

### B76-C19 — Máquinas de vectores soporte

La pregunta es cómo trazar la frontera más segura entre dos clases. Una máquina de vectores soporte busca la línea, o el plano, que separa las clases con el mayor margen posible, es decir, lo más lejos posible de los puntos de ambos lados. La idea central es que solo importan los puntos cercanos a la frontera, los llamados vectores soporte.

Un ejemplo breve: con dos nubes de puntos bien separadas, muchas rectas las dividen. La máquina elige la que deja el pasillo más ancho. Cuando las clases se solapan se permite cierto error, y un parámetro controla cuánto. Con un truco llamado núcleo se logran fronteras curvas sin construir las variables a mano.

Cuesta la intuición geométrica del núcleo y la elección de sus parámetros. Es más difícil de interpretar que un árbol. Conecta con Álgebra lineal, con Regularización, porque el parámetro de tolerancia es una forma de ella, y con Selección de hiperparámetros.

### B76-C20 — Random forests

La pregunta es cómo conseguir un modelo estable a partir de muchos árboles inestables. Un bosque aleatorio entrena muchos árboles, cada uno con una muestra distinta de los datos y con un subconjunto aleatorio de variables en cada división, y promedia sus respuestas. La idea central es que los errores de los árboles individuales se compensan entre sí.

Un ejemplo breve: un solo árbol cambia mucho si cambian unos pocos datos. Cien árboles que votan cambian mucho menos. Eso reduce la varianza sin aumentar mucho el sesgo. Además, los datos que quedan fuera de la muestra de cada árbol sirven para estimar el error sin separar un tramo extra.

Cuesta que se pierde la lectura sencilla de un árbol único. Se recupera algo con la importancia de las variables, que hay que leer con cuidado porque puede favorecer variables con muchos valores distintos. Conecta con Árboles de decisión, con Gradient boosting y con Reproducibilidad, pues el azar interno exige fijar una semilla.

### B76-C21 — Gradient boosting

La pregunta es cómo corregir los errores de un modelo con otro modelo. En el refuerzo de gradiente se construyen árboles pequeños uno detrás de otro, y cada uno intenta predecir los errores que dejaron los anteriores. La idea central es sumar muchas correcciones pequeñas, controladas por una tasa de aprendizaje.

Un ejemplo breve: el primer árbol predice y deja un residuo. El segundo se entrena para predecir ese residuo. La suma de ambos se equivoca menos. Tras muchas rondas el modelo es muy preciso, pero también capaz de memorizar el ruido si se deja correr sin freno, por lo que se vigila con validación y se detiene a tiempo.

Cuesta porque tiene muchos hiperparámetros que interactúan: número de árboles, profundidad y tasa de aprendizaje. Y cuesta no creer que es siempre el ganador. En datos tabulares suele rendir muy bien, pero hay que compararlo con la línea base. Conecta con Random forests, con Selección de hiperparámetros y con Costos computacionales.

### B76-C22 — Aprendizaje no supervisado

La pregunta es qué se puede aprender cuando no hay etiquetas. En el aprendizaje no supervisado solo hay características, sin respuesta correcta que imitar. Se busca estructura: grupos, patrones, direcciones principales de variación. La idea central es que sin una respuesta correcta, es más difícil saber si el resultado es bueno.

Un ejemplo breve: una tienda ficticia tiene los datos de compra de sus clientes, pero ninguna etiqueta. Podría agruparlos por similitud. Pero ¿cuántos grupos hay? ¿Son reales o los inventa el algoritmo? No hay una nota oficial, y la utilidad se juzga por si el resultado ayuda a algo concreto.

Cuesta aceptar que el resultado depende de decisiones del analista, como la distancia o el número de grupos. Y que hallar estructura no demuestra que exista. Conecta con Clustering y Reducción dimensional, que son sus dos grandes familias, y con Estadística descriptiva de B21.

### B76-C23 — Clustering

La pregunta es cómo agrupar ejemplos parecidos sin etiquetas. El agrupamiento, o clustering, reparte los datos en grupos de modo que los de un mismo grupo se parezcan más entre sí que a los de otros. El método más conocido es k-medias: se eligen k centros, cada punto se asigna al centro más cercano, los centros se recalculan como promedio de sus puntos y se repite hasta que nada cambia.

Un ejemplo breve: con los valores 1, 2, 3, 10, 11, 12 y 30 y dos centros iniciales en 1 y 12, el algoritmo termina con un grupo de media 2 y otro de media 15,75. Fíjate en el valor 30: arrastra la media del segundo grupo y la aleja del bloque 10, 11, 12. Es un caso de sensibilidad a los valores extremos.

Cuesta elegir k, y los resultados pueden cambiar según los centros iniciales. Conecta con Aprendizaje no supervisado, con Escalado, porque las distancias dependen de la escala, y con Reproducibilidad.

### B76-C24 — Reducción dimensional

La pregunta es cómo resumir muchas variables en pocas sin perder lo esencial. La reducción dimensional busca una representación de menos dimensiones que conserve la mayor parte de la información. La técnica clásica es el análisis de componentes principales, que halla las direcciones en que los datos más varían.

Un ejemplo breve: si dos variables están muy correlacionadas, casi toda la información cabe en una dirección que combine ambas. Proyectar los datos sobre esa dirección reduce de dos dimensiones a una con poca pérdida. Aquí vuelven los valores y vectores propios del álgebra lineal de B04.

Cuesta que los componentes ya no son variables con significado directo, y que la reducción debe ajustarse solo con el entrenamiento. Conecta con Ingeniería de variables, con Clustering y con Álgebra lineal, y ayuda a dibujar datos de muchas dimensiones en un plano.

### B76-C25 — Pipelines y validación cruzada

La pregunta es cómo encadenar todos los pasos sin filtraciones y cómo usar mejor los datos para evaluar. Una tubería, o pipeline, junta la preparación y el modelo en un solo objeto, de modo que cada paso se ajusta únicamente con los datos de entrenamiento. La validación cruzada divide los datos en k partes, entrena con k menos una y evalúa en la restante, y repite rotando.

Un ejemplo breve: con cuarenta datos y cinco partes de ocho, el error cuadrático medio de una recta en cada parte fue 4,98, 3,95, 2,90, 2,48 y 4,97. El promedio es 3,856 y la desviación típica de las cinco es 1,152. Esa variación muestra algo que una sola separación escondería: la nota depende de qué datos tocaron en la prueba.

Cuesta recordar que la validación cruzada estima el rendimiento de un procedimiento y que, si los datos tienen orden temporal o grupos, hay que cortar respetándolos. Conecta con Preparación de datos, con Selección de hiperparámetros y con Reproducibilidad.

### B76-C26 — Selección de hiperparámetros

La pregunta es cómo elegir los ajustes que el modelo no aprende solo. Los hiperparámetros son configuraciones fijadas antes de entrenar: el k de los vecinos, la profundidad de un árbol, la lambda de la regularización. La idea central es buscar la combinación con mejor resultado de validación, probando una rejilla o una muestra aleatoria de valores.

Un ejemplo breve: probar cinco valores de k y tres de profundidad son quince combinaciones. Cada una se evalúa con validación cruzada. Pero cuantas más combinaciones se prueban, más probable es que alguna gane por casualidad. Por eso la puntuación ganadora es optimista, y la nota honesta es la de la prueba.

Cuesta equilibrar el esfuerzo de búsqueda con el beneficio, y no gastar la prueba durante la búsqueda. Conecta con Pipelines y validación cruzada, con Regularización y con Costos computacionales.

### B76-C27 — Desbalance de clases

La pregunta es qué pasa cuando una clase es mucho más rara que la otra. En muchos problemas reales, como detectar fraudes o enfermedades raras en datos ficticios, la clase de interés es una pequeña fracción. La idea central es que la exactitud global deja de ser una buena medida, porque un modelo que nunca detecta nada ya acierta casi siempre.

Un ejemplo breve: de mil casos, veinte son positivos. Un modelo que predice siempre «negativo» tiene exactitud 0,98 y exhaustividad cero. Otro modelo acierta 12 positivos, se le escapan 8 y da 30 falsas alarmas, con exactitud 0,962, precisión de 0,2857 y exhaustividad de 0,6. Parece peor por exactitud, pero es el único que detecta algo.

Cuesta decidir qué error pesa más, y eso es una decisión de contexto, no matemática. Entre las herramientas están ponderar las clases, cambiar el umbral o remuestrear, siempre solo en el entrenamiento. Conecta con Clasificación, con Baseline y con Interpretación de errores.

### B76-C28 — Interpretación de errores

La pregunta es dónde, cuándo y por qué se equivoca el modelo. Interpretar errores es mirar los casos fallidos en lugar de quedarse con un único número. Se examinan los residuos en regresión y la matriz de confusión en clasificación, por subgrupos y por situaciones. La idea central es que un promedio puede esconder zonas donde el modelo falla mucho.

Un ejemplo breve: un modelo con buen error global puede fallar sistemáticamente con los valores más altos de la variable, o con un subgrupo pequeño de la población. Detectarlo exige separar los errores por grupos y leerlos. A veces el origen es una etiqueta mal registrada, no el modelo.

Cuesta porque exige mirar casos uno a uno y formular hipótesis sin dejarse llevar por una anécdota. También cuesta distinguir importancia predictiva de explicación causal. Conecta con Clasificación, Desbalance de clases y Evaluación predictiva de B77.

### B76-C29 — Reproducibilidad y costos

La pregunta es si otra persona, o tú mismo dentro de seis meses, podrá obtener el mismo resultado, y cuánto cuesta lograrlo. Reproducir exige fijar las semillas del azar, guardar las versiones de las bibliotecas, registrar los datos y la separación usada, y escribir el procedimiento completo. La idea central es que un resultado que no se puede repetir es una anécdota.

Un ejemplo breve: dos ejecuciones del mismo bosque aleatorio con semillas distintas darán notas ligeramente diferentes. Informar un único número oculta esa variación. Conviene informar varias repeticiones o la validación cruzada completa. Los costos incluyen tiempo de cálculo, memoria, energía y trabajo humano de mantenimiento.

Cuesta porque exige un orden que no luce, y porque la mejora de un uno por ciento a veces cuesta diez veces más cómputo. Conecta con todo el bloque, con Pipelines, con Selección de hiperparámetros y con el cuidado de datos y licencias de bloques previos.

## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las veintinueve clases. Una vez que las tienes, cada clase nueva es una variación sobre ellas.

### Aprender es ajustar una función a ejemplos

Un modelo es una función con perillas. Las perillas son los parámetros. Entrenar es girarlas hasta que la función se equivoque poco con los ejemplos que tenemos. Eso es todo, y de ahí sale casi cualquier modelo del bloque, desde una recta hasta un bosque.

Una analogía: es como afinar una radio. Giras el botón hasta que se oye bien la emisora. Pero la analogía tiene un límite. Con la radio sabes cuándo suena bien. Con un modelo, «suena bien» sobre los ejemplos que usaste para afinar no garantiza que suene bien con otra emisora, y esa diferencia es la generalización.

### Parámetros frente a hiperparámetros

Los parámetros los aprende el modelo, como la pendiente de una recta. Los hiperparámetros los fijas tú antes de entrenar, como el número de vecinos. Un buen criterio es preguntarse: ¿esto lo calcula el algoritmo a partir de los datos o lo decido yo? Si lo decido yo, es un hiperparámetro y debo elegirlo con validación, no con el entrenamiento.

### Sesgo y varianza

Un modelo se equivoca por dos motivos. El primero es el sesgo: es tan simple que no puede reproducir lo que hay, como ajustar una recta a una curva. El segundo es la varianza: es tan flexible que cambia mucho cuando cambian unos pocos datos. Un modelo demasiado simple tiene sesgo alto y varianza baja. Uno demasiado flexible tiene el caso contrario. La segunda figura de este documento dibuja esa tensión.

Lo útil de pensar así es que da una receta para diagnosticar. Si el error es alto en entrenamiento y en validación, hay subajuste: conviene un modelo más flexible o mejores variables. Si el error es bajo en entrenamiento y alto en validación, hay sobreajuste: conviene más datos, un modelo más simple o más regularización.

### Fuga de información

Una fuga ocurre cuando el modelo tiene acceso, durante el entrenamiento, a información que no tendrá cuando se use de verdad. Puede ser una variable que se calcula con el resultado, una estadística calculada antes de separar los datos o un registro repetido entre tramos. La fuga produce resultados fabulosos que se desinflan al desplegar el modelo. Es el error más caro y más fácil de pasar por alto, y por eso las tuberías existen.

### Comparar siempre con una línea base

Ningún resultado se interpreta solo. Un acierto del 90 por ciento puede ser extraordinario o ridículo según lo que lograría la regla más tonta. Antes de entrenar cualquier cosa se calcula la línea base y después se pregunta cuánto mejora el modelo y si esa mejora compensa su complejidad. En un tema donde hay mucha publicidad, esa pregunta es el mejor filtro contra las afirmaciones comerciales exageradas.

### Medir con la métrica adecuada

La métrica es la pregunta que le haces al modelo. El error cuadrático medio pregunta por el tamaño típico de los errores. La exactitud pregunta por la proporción de aciertos. La precisión y la exhaustividad preguntan cosas diferentes y a menudo tiran en direcciones opuestas. No existe una métrica universal: se elige según qué error cuesta más en el problema concreto. Elegirla después de ver los resultados es una forma sutil de hacer trampa.

### El azar dentro del propio método

Muchos procedimientos usan números aleatorios: la separación de los datos, la inicialización de k-medias, las muestras de un bosque. Eso significa que repetir el experimento da resultados algo distintos. Es una fuente de incertidumbre propia del método, distinta de la incertidumbre de los datos. Se maneja fijando semillas para poder repetir y repitiendo con semillas distintas para ver cuánto varía.

### Predecir no es explicar ni causar

Un modelo predictivo responde «¿qué valor esperaría aquí?», no «¿qué pasaría si cambio esto?». Dos variables pueden predecirse mutuamente por una causa común oculta. Si se interviene sobre una de ellas, la predicción deja de valer. Esta distinción, que se vio en B25, protege de leer los coeficientes o las importancias de variables como si fueran palancas.

### Lo aleatorio genuino no se predice

Si un fenómeno es puramente aleatorio, como un sorteo justo, no hay estructura que aprender. Un modelo entrenado con sorteos pasados puede hallar patrones espurios, como que cierto número «sale mucho», pero esos patrones no se sostienen en sorteos nuevos. Comparado con la línea base de elegir al azar, su rendimiento será el mismo salvo por la casualidad. Es un buen ejercicio de honestidad: el aprendizaje automático encuentra regularidades cuando existen, y no las crea.

## Ejemplos guiados

Los números de estos ejemplos se obtuvieron ejecutando código en Python con semillas fijas y sin bibliotecas externas. Repítelos y compara.

### Ejemplo 1: una línea base frente a una recta

Generamos cuarenta puntos con la regla y igual a 3 más 2 por x, más un ruido aleatorio de desviación 2, con la semilla 76. Usamos treinta para entrenar y diez para probar.

La línea base predice siempre la media de y en el entrenamiento, que vale 12,369. Su error cuadrático medio en la prueba es 59,699. Ajustamos después una recta con las fórmulas de B25: la pendiente es el cociente entre la suma de productos de desviaciones y la suma de desviaciones al cuadrado de x. Resulta una pendiente de 1,832 y una ordenada de 3,482, cercanas a los valores reales 2 y 3 con los que se generaron los datos. El error cuadrático medio de la recta en la prueba es 4,238.

El cociente 4,238 entre 59,699 es 0,071. La recta reduce el error a una catorceava parte del de la línea base. Esa es una mejora clara, y por eso el modelo se justifica. Nota que sin la línea base, el número 4,238 no te dice nada. Es la comparación lo que le da sentido.

```python
import random
random.seed(76)
xs=[random.uniform(0,10) for _ in range(40)]
ys=[3+2*x+random.gauss(0,2) for x in xs]
xt,yt,xe,ye=xs[:30],ys[:30],xs[30:],ys[30:]
mx=sum(xt)/30; my=sum(yt)/30
b=sum((x-mx)*(y-my) for x,y in zip(xt,yt))/sum((x-mx)**2 for x in xt)
a=my-b*mx
mse=lambda p,y: sum((u-v)**2 for u,v in zip(p,y))/len(y)
print(round(mse([my]*10,ye),3), round(mse([a+b*x for x in xe],ye),3))
```

### Ejemplo 2: la exactitud engaña con clases desiguales

Un problema ficticio tiene mil casos, de los cuales veinte son positivos. Un primer modelo predice siempre negativo. Acierta los 980 negativos, así que su exactitud es 0,98. Pero no detecta ningún positivo: su exhaustividad es cero.

Un segundo modelo da esta matriz: 12 verdaderos positivos, 8 falsos negativos, 30 falsos positivos y 950 verdaderos negativos. Su exactitud es 962 entre 1000, o sea 0,962. Parece peor que el primero. Pero su precisión es 12 entre 42, que son 0,2857, y su exhaustividad es 12 entre 20, que son 0,6. Detecta seis de cada diez positivos, a costa de muchas falsas alarmas. Su medida F1, que combina precisión y exhaustividad, es 0,387.

Un tercer modelo, con 15 verdaderos positivos, 5 falsos negativos, 60 falsos positivos y 920 verdaderos negativos, tiene precisión 0,2 y exhaustividad 0,75. Encuentra más casos, pero genera el doble de alarmas falsas. Cuál es preferible no lo dice la matemática: depende de cuánto cuesta una alarma falsa frente a un caso perdido, y esa es una decisión del problema.

### Ejemplo 3: vecinos cercanos y el espejismo del entrenamiento

Creamos doscientos puntos de entrenamiento y mil de prueba en el plano. Cada punto tiene dos coordenadas entre menos tres y tres, y su clase se sortea con una probabilidad que crece con 1,5 veces la primera coordenada más la segunda. Hay por tanto ruido de verdad: ningún modelo puede acertar siempre. La línea base, que siempre responde la clase más frecuente, acierta 0,529 en la prueba.

Probamos el método de los k vecinos con cuatro valores. Con k igual a 1, el acierto con los propios datos de entrenamiento es 1,0 (cada punto es su propio vecino), pero en la prueba es 0,781. Con k igual a 5 es 0,79, con 15 es 0,801 y con 51 es 0,814. La distancia entre un 1,0 en entrenamiento y un 0,781 en prueba es la huella del sobreajuste de k igual a 1.

Dos lecciones salen de aquí. La primera es que el acierto sobre los datos de entrenamiento no sirve para elegir: siempre prefiere k igual a 1. La segunda es que, con este ruido, los modelos sencillos rinden mejor, y los cuatro superan con holgura la línea base de 0,529. Una nota honesta: con otra semilla, el orden entre 15 y 51 podría cambiar, porque las diferencias son de uno o dos puntos y hay azar en los datos.

### Ejemplo 4: elegir una pregunta con la impureza de Gini

Un nodo tiene cien casos, cincuenta positivos y cincuenta negativos. Su impureza de Gini es uno menos la proporción de positivos al cuadrado menos la de negativos al cuadrado: 1 menos 0,25 menos 0,25, que es 0,5. Es el máximo posible para dos clases.

Una primera pregunta reparte los casos en dos grupos de cincuenta: uno con 45 positivos y 5 negativos, otro con 5 positivos y 45 negativos. La impureza de cada grupo es 1 menos 0,81 menos 0,01, que es 0,18. La impureza ponderada es 0,18, así que la mejora es 0,5 menos 0,18, o sea 0,32.

Una segunda pregunta, mala, deja dos grupos que siguen siendo mitad y mitad. Su impureza ponderada es 0,5 y la mejora es cero. El árbol elige siempre la pregunta de mayor mejora. Con esto puedes dibujar un árbol de una pregunta a mano y entender cómo crece uno grande.

### Ejemplo 5: validación cruzada con cinco partes

Con los mismos cuarenta datos del primer ejemplo, los dividimos en cinco partes de ocho. Cada vez entrenamos la recta con treinta y dos datos y la evaluamos en los ocho restantes. Los cinco errores cuadráticos medios son 4,98, 3,95, 2,90, 2,48 y 4,97.

El promedio es 3,856 y la desviación típica entre partes es 1,152. Compáralo con la sola separación del primer ejemplo, que dio 4,238. Ninguno de los dos números es «el correcto»: son estimaciones, y una parte concreta puede ser fácil o difícil. Lo valioso es el rango, que va de 2,48 a 4,98. Informar solo uno de los extremos sería engañoso.

La enseñanza es práctica. Con pocos datos, una única separación da una nota muy dependiente de la suerte. La validación cruzada cuesta cinco entrenamientos en lugar de uno, y a cambio muestra la variación. Ese costo extra de cómputo es el que aparece en la clase de reproducibilidad y costos.

### Ejemplo 6: regularizar no siempre ayuda

Con los treinta datos de entrenamiento del primer ejemplo, ajustamos una recta con regularización de cresta, que reduce la pendiente según un valor lambda. La pendiente sin regularizar es 1,832. Con lambda igual a 10 baja a 1,755. Con 100 baja a 1,276 y con 1000 a 0,342.

El error de prueba acompaña: 4,238 sin regularizar, 4,884 con lambda 10, 12,242 con 100 y 42,997 con 1000. Es decir, empeora al regularizar más. El motivo es que este modelo ya es muy simple, con una sola variable y treinta datos suficientes para estimar bien una pendiente. No hay sobreajuste que corregir, y el castigo solo añade sesgo.

La lección es que la regularización es una herramienta para modelos con exceso de flexibilidad, no un aditivo universal. Cuándo ayuda se decide con validación, nunca por costumbre. Si aquí hubiéramos tenido veinte variables y treinta datos, el resultado habría sido distinto.

### Ejemplo 7: agrupar con k-medias a mano

Los valores son 1, 2, 3, 10, 11, 12 y 30, y partimos con dos centros en 1 y 12. Primera ronda: los puntos 1, 2 y 3 están más cerca del primer centro, y 10, 11, 12 y 30 más cerca del segundo. Recalculamos: el primer grupo tiene media 2 y el segundo, la suma 63 entre 4 puntos, que es 15,75.

Segunda ronda: con centros en 2 y 15,75, las asignaciones no cambian, así que el algoritmo termina. Observa que el 30 distorsiona el segundo grupo: la media, 15,75, ni siquiera es cercana a ninguno de los valores 10, 11 o 12 que forman el bloque natural. Un valor extremo pesa mucho en una media. Con tres centros el valor 30 quedaría aislado en un grupo propio.

El ejemplo muestra dos cosas. Una, que el método converge a algo estable, aunque no necesariamente lo mejor. Dos, que el resultado depende de decisiones del analista, como el número de grupos y la presencia de valores atípicos.

### Ejemplo 8: caso de análisis, el modelo que «predice» sorteos

Alguien afirma que su modelo acierta el cincuenta y uno por ciento de los resultados de un juego de cara o cruz con una moneda justa, tras entrenarse con diez mil lanzamientos. ¿Es un resultado notable?

Primero, la línea base: predecir siempre la cara, o siempre la cruz, o tirar otra moneda, acierta el cincuenta por ciento en promedio. En una simulación con la semilla 3 de diez mil lanzamientos, la clase mayoritaria acertó 0,5089. Es decir, sin aprender nada, ya se supera el cincuenta por ciento por simple casualidad. Un 51 por ciento está dentro de lo que el azar produce por sí solo.

Segundo, la pregunta clave: ¿se midió en datos nuevos o en los de entrenamiento? Un modelo flexible puede memorizar una secuencia pasada y obtener un acierto alto sobre ella. Con lanzamientos nuevos, volvería al cincuenta. Tercero, ¿cuántas variantes de modelo se probaron antes de presentar esta? Si fueron cientos, la mejor de ellas gana por azar.

La conclusión es metodológica. Sin separación honesta, sin línea base y sin contar los intentos, una cifra así no demuestra nada. Y si el proceso es genuinamente aleatorio, ni el aprendizaje automático ni la computación cuántica pueden extraer de él una regla que no existe.

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten. Reconocerlos con antelación es la mejor vacuna.

El primero es evaluar con los datos de entrenamiento. El resultado luce siempre bien y no dice nada de datos nuevos. El ejemplo de los vecinos cercanos lo mostró: un acierto de 1,0 frente a 0,781.

El segundo es la fuga de datos. Escalar, imputar o seleccionar variables con todo el conjunto antes de separar contamina la prueba. La defensa es ajustar cada paso solo con el entrenamiento, y las tuberías automatizan esa disciplina.

El tercero es mirar el conjunto de prueba muchas veces. Cada mirada que influye en una decisión lo convierte, poco a poco, en validación. Si ya lo usaste para elegir, la nota final es optimista.

El cuarto es no tener línea base. Un acierto del noventa y cinco por ciento puede ser pobre si la clase mayoritaria ya es el noventa y cinco. Siempre se calcula primero la regla más tonta.

El quinto es confiar en la exactitud con clases desbalanceadas. Un modelo inútil puede exhibir 0,98 de exactitud. Se miran la matriz de confusión, la precisión y la exhaustividad.

El sexto es creer que un modelo más complejo siempre es mejor. En el ejemplo de la regularización, añadir castigo empeoró un modelo ya simple. Y en el de vecinos, el modelo más flexible fue el peor en prueba. La complejidad se justifica con la validación.

El séptimo es confundir predicción con causa. Que una variable tenga un coeficiente grande o una importancia alta no significa que cambiarla cambie el resultado. Los modelos de este bloque están entrenados para predecir, no para explicar intervenciones.

El octavo es olvidar la escala. Los vecinos cercanos, las máquinas de vectores soporte, k-medias y la regularización dependen de distancias o tamaños de coeficientes, y una variable con valores enormes domina a las demás.

El noveno es elegir demasiadas cosas con los mismos datos. Probar cientos de configuraciones y quedarse con la mejor produce una nota optimista por pura selección. Hace falta una medida final sobre datos que no participaron.

El décimo es reportar un único número sin su variación. Los procedimientos con azar interno, como los bosques o la separación aleatoria, dan resultados algo distintos en cada ejecución. Conviene informar el rango, como mostró la validación cruzada.

El undécimo es tomar la probabilidad de un modelo como probabilidad real. Un modelo puede decir 0,9 y acertar mucho menos. La calibración, que se retoma en B77, comprueba si las probabilidades dicen la verdad.

El duodécimo es creer que encontrar grupos prueba que los grupos existen. Los algoritmos de agrupamiento siempre devuelven grupos, incluso en datos sin estructura. Su utilidad se juzga por lo que permiten hacer.

Y un último malentendido, más general: pensar que más datos o más cómputo lo arreglan todo. Ayudan, pero no corrigen una etiqueta mal definida, una fuga o una población distinta de la de uso. Tampoco convierten en predecible lo que es genuinamente aleatorio.

## Glosario bilingüe

- **Aprendizaje automático / machine learning**: construir modelos que se ajustan a partir de datos en lugar de reglas escritas a mano.
- **Característica o variable / feature**: columna de entrada que describe cada ejemplo.
- **Etiqueta u objetivo / label or target**: lo que se quiere predecir.
- **Aprendizaje supervisado / supervised learning**: aprendizaje con ejemplos que traen su etiqueta.
- **Aprendizaje no supervisado / unsupervised learning**: búsqueda de estructura en datos sin etiquetas.
- **Entrenamiento / training**: ajuste de los parámetros del modelo con los datos.
- **Parámetro / parameter**: valor interno que el modelo aprende.
- **Hiperparámetro / hyperparameter**: configuración fijada antes de entrenar.
- **Función de pérdida / loss function**: fórmula que mide cuánto se equivoca el modelo.
- **Conjunto de entrenamiento / training set**: datos con los que se ajusta el modelo.
- **Conjunto de validación / validation set**: datos para comparar modelos y ajustes.
- **Conjunto de prueba / test set**: datos apartados para la nota final.
- **Línea base / baseline**: modelo muy simple de referencia.
- **Regresión / regression**: predicción de una cantidad continua.
- **Clasificación / classification**: predicción de una categoría.
- **Subajuste / underfitting**: modelo demasiado simple para captar la señal.
- **Sobreajuste / overfitting**: modelo que memoriza el ruido y falla con datos nuevos.
- **Generalización / generalization**: rendimiento con datos no vistos.
- **Regularización / regularization**: castigo a la complejidad para mejorar la generalización.
- **Fuga de datos / data leakage**: filtración de información que no estaría disponible al usar el modelo.
- **Validación cruzada / cross-validation**: evaluación rotando qué parte de los datos se reserva.
- **Matriz de confusión / confusion matrix**: tabla de aciertos y errores por clase.
- **Precisión / precision**: proporción de aciertos entre lo marcado como positivo.
- **Exhaustividad / recall**: proporción de positivos reales que se encontraron.
- **Árbol de decisión / decision tree**: modelo de preguntas encadenadas.
- **Bosque aleatorio / random forest**: promedio de muchos árboles con aleatoriedad.
- **Refuerzo de gradiente / gradient boosting**: árboles encadenados que corrigen los errores previos.
- **Vecinos más cercanos / k-nearest neighbors**: predicción a partir de los ejemplos más próximos.
- **Agrupamiento / clustering**: reparto de datos en grupos de ejemplos parecidos.
- **Componentes principales / principal components**: direcciones de máxima variación de los datos.
- **Tubería / pipeline**: cadena de pasos de preparación y modelo ajustada sin filtraciones.
- **Semilla / seed**: valor que fija la secuencia de números aleatorios para poder repetir.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás describir un problema como una tabla de características y una etiqueta, decidir si es de regresión o de clasificación y escribir antes de entrenar qué significaría acertar. Podrás separar los datos en entrenamiento, validación y prueba sin filtraciones y explicar para qué sirve cada tramo.

Podrás calcular una línea base apropiada, ajustar una regresión lineal y una regresión logística, y leer sus resultados con cautela. Podrás construir a mano la idea de un árbol de decisión usando una medida de pureza, y entender cómo los bosques y el refuerzo de gradiente la combinan.

Podrás reconocer el subajuste y el sobreajuste mirando los errores de entrenamiento y de validación, y aplicar regularización, escalado e imputación en el lugar correcto. Podrás evaluar clasificadores con la matriz de confusión, y no solo con la exactitud, y razonar sobre el desbalance de clases.

Podrás agrupar datos sin etiquetas y reducir dimensiones, sabiendo que esos resultados dependen de decisiones tuyas. Podrás montar una tubería con validación cruzada, elegir hiperparámetros sin gastar la prueba, e informar un resultado con su variación.

Y, por encima de todo, podrás desconfiar con método: preguntar contra qué línea base se compara, con qué datos se midió, cuántos intentos se probaron y si el fenómeno admite predicción alguna. Esa capacidad es lo que se llevan los bloques siguientes, empezando por la evaluación predictiva de B77.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con el planteamiento: unas características describen cada ejemplo y una etiqueta dice qué queremos predecir. El entrenamiento ajusta una función a esos ejemplos, y de inmediato aparece el problema que gobierna todo lo demás, que es que ajustar bien no es lo mismo que generalizar bien.

Para atacar ese problema nacen las tres porciones de datos. La validación sirve para elegir y la prueba para dar la nota final. La línea base da la vara con que medir. Con esas piezas se definen las dos grandes tareas, regresión y clasificación, cada una con sus medidas de error. La regularización aparece como primer remedio contra el sobreajuste, y la generalización reúne todo en la tensión entre subajuste y sobreajuste.

La segunda fase vuelve sobre el mismo material con más detalle y más modelos. Se prepara el dato con cuidado, porque la fuga de información es el enemigo silencioso. Se transforman y codifican las variables y se escalan o imputan sin contaminar. Con el dato listo llegan los modelos, de menos a más flexibles: la recta como línea base, la regresión logística, los árboles, los vecinos, las máquinas de vectores soporte y, al final, los bosques y el refuerzo de gradiente, que combinan árboles.

Después se mira lo que ocurre sin etiquetas, con el agrupamiento y la reducción dimensional. Y se cierra con el oficio: las tuberías y la validación cruzada que usan los datos con eficiencia, la selección de hiperparámetros que cuida de no agotar la prueba, el manejo de clases desiguales, la lectura atenta de los errores y la reproducibilidad con sus costos.

Si miras el mapa del principio, verás que la evaluación está en el centro y que casi cada clase de la segunda fase retoma una idea de la primera para usarla con más rigor. Eso es deliberado. Cada idea vuelve dos veces: una para entenderla y otra para usarla donde un error de método cambia la conclusión.

## Debates abiertos y límites

El aprendizaje automático parece una disciplina de recetas, pero tiene zonas donde no hay una única respuesta correcta. Conviene saberlo para no convertir una convención en un dogma.

Un primer asunto es cuánto se debe confiar en la validación cruzada y en las separaciones. Hay discusión sobre cómo estimar bien la incertidumbre de un resultado de rendimiento, porque las partes no son independientes entre sí. Una cifra de validación cruzada es una estimación con su propia incertidumbre, no una verdad.

Un segundo asunto es la interpretabilidad. Hay quien defiende que, para decisiones que afectan a personas, conviene usar modelos que se puedan leer por dentro. Otros sostienen que un modelo más complejo y opaco, bien validado, puede ser preferible si rinde mucho mejor. Es un debate sobre valores y contexto, y este bloque no lo cierra: ofrece los modelos simples precisamente para que se pueda practicar la comparación.

Un tercer asunto es el sesgo en datos y etiquetas. Un modelo aprende lo que hay en los datos, incluidas las desigualdades o errores de registro que contengan. Medir y mitigar esos efectos es un campo activo y no tiene receta única. Aquí solo se plantea la pregunta, y se invita a examinar los errores por subgrupos.

Hay también límites que no dependen de opiniones. Un modelo solo vale para datos parecidos a los de entrenamiento. Si el mundo cambia, deja de valer. Ningún método extrae de un proceso genuinamente aleatorio una regla que no existe, y la computación cuántica no altera esta conclusión: lo que prometan las publicaciones comerciales debe contrastarse con una línea base clásica y con resultados verificados en fuentes primarias. Conviene distinguir siempre teoría, simulación, resultado experimental y afirmación comercial.

Por último, los ejemplos de este bloque usan datos sintéticos o ficticios. Los casos de salud, de fraude o de dinero son ejercicios de análisis. No son asesoría médica, financiera ni jurídica, y cualquier norma o práctica concreta depende de la jurisdicción y del texto vigente, que debe consultarse en su fuente primaria cuando importe.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes las clases del núcleo conceptual, aunque los títulos te suenen conocidos. Allí se fija el vocabulario de evaluación que todo lo demás supone. Una buena rutina por clase tiene cinco pasos.

Primero, escribe con tus palabras qué pregunta responde la clase y qué significaría acertar. Segundo, lee la explicación sin prisa y anota las dudas. Tercero, calcula a mano los ejemplos pequeños antes de mirar la solución. Cuarto, repite los fragmentos de código y cambia un detalle, como la semilla o el valor de k, para ver qué se mueve. Quinto, haz la autoevaluación y vuelve a la explicación solo para lo que fallaste.

Reparte el esfuerzo con sentido. Las diez primeras clases merecen tiempo de comprensión, porque son la base de la evaluación honesta. Las diecinueve siguientes merecen tiempo de práctica: ejecuta cada modelo sobre un conjunto pequeño, compáralo con la línea base y anota qué te dice cada métrica.

Adopta tres reglas de proyecto desde el primer ejercicio. Separa los datos antes de mirar nada. Calcula la línea base antes de entrenar. Anota en un cuaderno cada decisión y cada resultado, con su semilla. Ese cuaderno vale más que cualquier hoja de fórmulas, y es el germen de la reproducibilidad.

Usa la técnica de explicarlo en voz alta. Si puedes contar por qué un modelo sobreajusta sin usar la palabra sobreajuste, lo has entendido. Y practica poco cada día en lugar de mucho el fin de semana: estas ideas se afianzan con repetición espaciada y con ejemplos variados.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintinueve clases en su secuencia, con los ejercicios hechos. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes rehacer sin ayuda los ejemplos guiados de este documento y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Dado un problema ficticio, escribe la pregunta, las características y la etiqueta. Separa los datos y justifica el reparto. Calcula una línea base. Ajusta un modelo simple y compáralo con ella en validación. Explica una señal de sobreajuste con cifras. Calcula precisión y exhaustividad a partir de una matriz de confusión. Y razona por qué un modelo no puede predecir los resultados de un sorteo justo.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas. Las veintinueve clases de B76 son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Hastie, T., Tibshirani, R. y Friedman, J., *The Elements of Statistical Learning*: manual de referencia de estadística y aprendizaje automático. Consulta en línea no verificada de la edición.
- James, G., Witten, D., Hastie, T. y Tibshirani, R., *An Introduction to Statistical Learning*: introducción más accesible a los mismos temas. Consulta en línea no verificada de la edición.
- Breiman, L., «Random Forests», artículo de la revista *Machine Learning*, 2001: presenta los bosques aleatorios. Consulta en línea no verificada.
- Friedman, J. H., «Greedy Function Approximation: A Gradient Boosting Machine», *Annals of Statistics*, 2001: origen del refuerzo de gradiente. Consulta en línea no verificada.
- Pedregosa, F. et al., «Scikit-learn: Machine Learning in Python», *Journal of Machine Learning Research*, 2011: describe una biblioteca de uso muy extendido. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos de estadística y de números aleatorios: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B75 Interfaces educativas](../B75/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B77 Evaluación predictiva →](../B77/README.md)**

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
