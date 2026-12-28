<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 77 — Evaluación predictiva

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1271 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1271-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B76 Aprendizaje automático](../B76/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B78 IA avanzada →](../B78/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 77 — Evaluación predictiva](../../assets/diagramas/bloques/B77.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Un modelo que predice algo es fácil de construir. Lo difícil es saber si sirve. Este bloque enseña a responder esa segunda pregunta con rigor. Aquí no se aprende a fabricar modelos, eso se hizo en el bloque anterior. Se aprende a medirlos, a compararlos y a desconfiar de ellos con método.

Imagina que alguien te dice: «mi modelo acierta el 95 % de las veces». La frase suena bien, pero casi no dice nada. ¿Acierta sobre qué datos? ¿Los había visto antes? ¿El 95 % es mucho cuando el 94 % de los casos son iguales y basta con adivinar siempre lo mismo? ¿Se midió con datos de ayer para predecir mañana, o se mezclaron los días? Cada una de esas preguntas puede convertir una cifra impresionante en una cifra vacía. Evaluar bien consiste en hacerlas todas antes de creer.

El bloque se divide, de forma natural, en cuatro familias de ideas. La primera trata de las **probabilidades**: cuando un modelo no dice «sí» o «no» sino «hay un 70 % de probabilidad», necesitamos medidas que premien la honestidad de ese número. Ahí viven la puntuación de Brier, la pérdida logarítmica y la calibración. La segunda familia trata del **error y la decisión**: curvas ROC, precisión y recall, error absoluto medio, raíz del error cuadrático medio, intervalos de predicción y evaluación de rankings. La tercera trata del **diseño de la prueba**: cómo partir los datos sin hacer trampa, qué es una fuga de datos, por qué el tiempo y los grupos mandan, y cómo no sobreajustar al elegir los ajustes del modelo. La cuarta trata de la **evidencia**: cuánto nos creemos una diferencia entre dos modelos, cuánta incertidumbre tiene la propia métrica, qué pasa en los subgrupos, qué ocurre fuera del laboratorio y cómo dejar un informe que otra persona pueda repetir.

Hay un hilo común. Toda métrica es un resumen, y todo resumen esconde algo. Toda partición de datos es una apuesta sobre el futuro, y puede salir mal. Todo resultado es una muestra, y como toda muestra, varía. Por eso este bloque combina números con hábitos: comparar siempre con una línea base simple, medir la incertidumbre de lo que se mide y escribir lo que se hizo con tanto detalle que otra persona pueda repetirlo.

Una advertencia que atraviesa el bloque entero. Evaluar bien un modelo no lo convierte en un adivino. Si el fenómeno es genuinamente aleatorio, como el sorteo de una lotería justa, ningún modelo de aprendizaje automático, ninguna red neuronal y ningún ordenador cuántico puede predecirlo mejor que el azar. Aquí lo veremos desde el lado de la evaluación: una buena prueba negativa es precisamente la que muestra que un modelo no gana a una moneda donde no hay nada que aprender. Conviene separar siempre cuatro cosas: lo que dice la teoría, lo que muestra una simulación, lo que se midió en un experimento y lo que afirma un folleto comercial. Son cuatro niveles de evidencia muy distintos.

Sobre el estado del trabajo, con total honestidad. El temario de las veintinueve clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Esta guía describe lo que se estudia en cada clase de B77; no es la clase misma, y ninguna clase se declara completa sin una revisión humana independiente.

## Por qué está en ese lugar de la ruta

B77 tiene dos prerrequisitos. El primero es [B23 — Inferencia frecuentista](../B23/README.md), que aporta la idea de que una cifra calculada con datos es una muestra y no la verdad: tiene error estándar, intervalo de confianza y contraste de hipótesis. Sin esa idea, una exactitud del 83 % parece un hecho; con ella, parece una estimación con margen. El segundo es [B76 — Aprendizaje automático](../B76/README.md), que enseña a entrenar modelos, a separar entrenamiento y prueba y a reconocer el sobreajuste. B77 toma esos modelos como objetos ya construidos y se pregunta cuánto valen.

El orden tiene una lógica clara. Primero se aprende la estadística de lo incierto, después se aprende a construir predictores, y solo entonces se aprende a juzgarlos. Si se invirtiera el orden, la evaluación sería un conjunto de recetas sin comprensión. Con el orden correcto, cada receta tiene una razón: se usa la separación temporal porque entendemos que los datos de una serie no son intercambiables, y se calcula un intervalo para una métrica porque entendemos que la métrica es una variable aleatoria.

La justificación del bloque en el currículo es breve: un modelo útil requiere evaluación adecuada a la pregunta, calibración y prevención de fuga. Cada palabra pesa. «Adecuada a la pregunta» significa que no existe una métrica universal; la mejor métrica depende de qué decisión se toma con el modelo y de cuánto cuesta cada tipo de error. «Calibración» significa que los números que el modelo emite como probabilidades se comportan como probabilidades. «Prevención de fuga» significa que la información que no estaría disponible al predecir no debe haber contaminado la prueba.

Mirando hacia delante, B77 prepara el terreno para los bloques de inteligencia artificial más avanzada. Allí los modelos son más grandes, los resultados más vistosos y las afirmaciones comerciales más ambiciosas. Quien domina este bloque tiene las herramientas para preguntar con serenidad qué se midió, con qué datos, frente a qué línea base y con cuánta incertidumbre.

## Antes de empezar

Necesitas tres cosas. La primera, soltura con probabilidades básicas: saber qué es una probabilidad entre cero y uno, una frecuencia relativa y una esperanza. La segunda, las ideas de B23: media muestral, error estándar, intervalo de confianza y valor p, aunque no recuerdes todas las fórmulas. La tercera, las ideas de B76: qué es un modelo supervisado, qué significan entrenamiento, validación y prueba, y qué es el sobreajuste.

También ayuda saber leer un poco de Python. Los ejemplos de esta guía se comprobaron con código corto que usa solo la biblioteca estándar, así que no hace falta instalar nada. Si programas poco, puedes seguir las cuentas a mano; el código sirve para verificar, no para entender.

Una pregunta de calentamiento para saber si estás listo. Un modelo da probabilidad 0,9 de lluvia durante cien días y llueve en sesenta. ¿Fue un buen modelo? Si tu intuición dice «algo no cuadra: dijo 90 % y ocurrió el 60 %», ya tienes el instinto de calibración que este bloque pule. Si dice «llovió más de la mitad, acertó», volverás sobre esa respuesta a lo largo del bloque.

## Mapa del bloque

El bloque tiene veintinueve clases en dos fases. La primera, el **núcleo conceptual**, reúne diez clases: puntuación de Brier, pérdida logarítmica, calibración, ROC, precisión y recall, MAE, RMSE, backtesting temporal, fuga de datos y pruebas de permutación. La segunda, **profundización y transferencia**, reúne diecinueve más que afinan, amplían y ponen a prueba lo anterior.

El diagrama siguiente muestra cómo se apoyan las ideas. Cada flecha significa «ayuda a entender a». Fíjate en que hay dos grandes raíces: las medidas de qué tan bien predice un modelo, y el diseño de la prueba. Ambas se juntan al final en la comparación de modelos y en el reporte reproducible.

```mermaid
flowchart TD
  BR[Brier score] --> BD[Brier y descomposición]
  LL[Log loss] --> LR[Log loss y reglas propias]
  BR --> CA[Calibración]
  CA --> CC[Curvas de calibración]
  BD --> CC
  ROC[ROC] --> PR[Precisión y recall]
  PR --> PA[PR-AUC y clases raras]
  PR --> MC[Clasificación multiclase]
  ROC --> RK[Evaluación de ranking]
  MAE[MAE] --> RM[RMSE]
  RM --> IP[Intervalos de predicción]
  BT[Backtesting temporal] --> RO[Rolling origin]
  BT --> ST[Separación temporal y por grupos]
  FD[Fuga de datos] --> FE[Fuga de etiquetas]
  ST --> VA[Validación cruzada anidada]
  VA --> OH[Overfitting de hiperparámetros]
  PM[Pruebas de permutación] --> CM[Comparación de modelos]
  CM --> IM[Incertidumbre de métricas]
  IM --> SG[Errores por subgrupos]
  OH --> VE[Validación externa]
  VE --> MD[Monitoreo de deriva]
  PA --> NB[Pruebas negativas y baseline]
  CM --> NB
  NB --> RR[Reporte reproducible]
  MD --> RR
```

La primera figura reúne las veintinueve clases en cuatro familias, una por columna. Cada columna responde a una pregunta distinta sobre el mismo modelo: si sus probabilidades valen, cuánto se equivoca, si la prueba es justa y cuánto nos creemos el resultado. Una clase puede estar en una sola columna aunque toque ideas de otras; la columna indica su centro de gravedad, no sus límites.

![Mapa de las veintinueve clases agrupadas en cuatro familias de ideas](../../assets/diagrams/B77/01-mapa-de-familias.svg)

Esta agrupación es una ayuda para pensar, no el orden de estudio. El orden de estudio es el de la tabla de clases, que sigue la secuencia del programa. La agrupación sirve para otra cosa: cuando evalúes un modelo real, recorre las cuatro columnas como una lista de control. ¿Medí las probabilidades? ¿Medí el error en la unidad del problema? ¿La partición fue honesta? ¿Cuantifiqué la incertidumbre y comparé con una línea base? Si alguna columna queda vacía, el informe cojea.

La segunda figura muestra la idea de diseño más importante del bloque. Arriba aparece el origen móvil, en el que cada pliegue entrena con el pasado y prueba con el momento siguiente. Abajo aparece una mezcla aleatoria, en la que el modelo ve datos posteriores a los que luego debe predecir. En la primera, la métrica estima lo que pasará mañana; en la segunda, estima algo más fácil y engañoso.

![Origen móvil frente a mezcla aleatoria: el tiempo manda](../../assets/diagrams/B77/02-origen-movil-y-fuga.svg)

Los cuadros azules son datos de entrenamiento, los ámbar son los de prueba y los grises son futuro aún sin tocar. En el origen móvil la zona azul crece pliegue a pliegue y la ámbar siempre queda a su derecha. En la mezcla aleatoria los ámbar quedan rodeados de azules: el modelo entrena con t4 y t5 y después «predice» t3 y t6. Volveremos a esta figura al hablar de backtesting, de fuga de datos y de separación por grupos.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B77-C01 — Brier score](B77-C01.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C02 — Log loss](B77-C02.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C03 — Calibración](B77-C03.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C04 — ROC](B77-C04.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C05 — Precisión y recall](B77-C05.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C06 — MAE](B77-C06.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C07 — RMSE](B77-C07.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C08 — Backtesting temporal](B77-C08.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C09 — Fuga de datos](B77-C09.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C10 — Pruebas de permutación](B77-C10.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C11 — Separación temporal y por grupos](B77-C11.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C12 — Validación cruzada anidada](B77-C12.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C13 — Rolling origin](B77-C13.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C14 — Métricas de clasificación multiclase](B77-C14.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C15 — PR-AUC y clases raras](B77-C15.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C16 — Curvas de calibración](B77-C16.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C17 — Brier y descomposición](B77-C17.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C18 — Log loss y reglas propias](B77-C18.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C19 — Intervalos de predicción](B77-C19.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C20 — Evaluación de ranking](B77-C20.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C21 — Errores por subgrupos](B77-C21.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C22 — Comparación estadística de modelos](B77-C22.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C23 — Incertidumbre de métricas](B77-C23.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C24 — Fuga de etiquetas y variables posteriores](B77-C24.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C25 — Overfitting de hiperparámetros](B77-C25.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C26 — Validación externa](B77-C26.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C27 — Monitoreo de deriva](B77-C27.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C28 — Pruebas negativas y baseline](B77-C28.md) | 📝 ficha (por desarrollar) | B23, B76 |
| [B77-C29 — Reporte reproducible de resultados](B77-C29.md) | 📝 ficha (por desarrollar) | B23, B76 |
<!-- clases:fin -->

## Clase por clase

Cada ficha siguiente describe lo que se estudia en la clase: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué se conecta. Recuerda que son fichas de temario; las clases como tal están por desarrollar.

### B77-C01 — Brier score

La pregunta es qué tan cerca están las probabilidades de un modelo de lo que ocurrió de verdad. La puntuación de Brier toma, para cada caso, la diferencia entre la probabilidad dada y el resultado (uno si ocurrió, cero si no), la eleva al cuadrado y promedia. Cuanto más baja, mejor. Un ejemplo: si el modelo dijo 0,9 y el hecho ocurrió, el error de ese caso es 0,01; si dijo 0,9 y no ocurrió, es 0,81. Lo que suele costar es interpretar el número, porque no tiene un valor «bueno» universal: depende de qué tan difícil es el problema. Por eso se compara con una referencia, como predecir siempre la frecuencia base. Se conecta con la descomposición de Brier (C17) y con la calibración (C03).

### B77-C02 — Log loss

La pregunta es cuánto «sorprende» el resultado real a un modelo que dio probabilidades. La pérdida logarítmica asigna a cada caso el menos logaritmo de la probabilidad que el modelo dio a lo que finalmente ocurrió. Si dio 0,9 a lo que pasó, la pérdida es pequeña; si dio 0,01, es enorme. Ejemplo: dar 0,01 a un hecho que ocurre cuesta 4,6, mientras que dar 0,3 cuesta 1,2. Lo difícil es aceptar que castiga con dureza la seguridad equivocada, y que un solo error rotundo puede dominar todo el promedio. Se conecta con la teoría de la información de bloques anteriores, con la verosimilitud que se maximiza al entrenar y con las reglas de puntuación propias (C18).

### B77-C03 — Calibración

La pregunta es si, entre los casos en que el modelo dice «70 %», de verdad ocurre más o menos el 70 %. Un modelo calibrado dice la verdad sobre su propia incertidumbre. La idea central es agrupar las predicciones por nivel de probabilidad y comparar lo dicho con lo observado en cada grupo. Ejemplo: si de cien días con pronóstico de 90 % llueve en sesenta, el modelo está sobreconfiado. Cuesta distinguir calibración de acierto: un modelo puede ordenar muy bien los casos y aun así dar números mal escalados. Se conecta con Brier (C01), con las curvas de calibración (C16) y con los intervalos de predicción (C19).

### B77-C04 — ROC

La pregunta es qué tan bien separa un modelo los casos positivos de los negativos, sin fijar todavía un umbral de decisión. La curva ROC dibuja, para cada umbral posible, la tasa de verdaderos positivos contra la tasa de falsos positivos. El área bajo la curva, llamada AUC, tiene una lectura sencilla: es la probabilidad de que un positivo al azar reciba una puntuación mayor que un negativo al azar. Ejemplo: un AUC de 0,5 equivale a lanzar una moneda. Cuesta recordar que el AUC no mide calibración ni el costo de los errores. Se conecta con precisión y recall (C05) y con PR-AUC (C15).

### B77-C05 — Precisión y recall

La pregunta es qué hacer cuando importa más una clase que otra, o cuando los casos positivos son raros. La precisión dice qué fracción de lo que el modelo marcó como positivo lo era de verdad. El recall dice qué fracción de los positivos reales logró encontrar. Ejemplo: un detector que marca cuarenta y dos casos, de los cuales doce son reales entre veinte existentes, tiene precisión de 0,29 y recall de 0,60. Lo difícil es aceptar que ambas medidas compiten: subir una suele bajar la otra. Se conecta con ROC (C04), con clases raras (C15) y con las matrices de confusión multiclase (C14).

### B77-C06 — MAE

La pregunta es, en problemas de predecir una cantidad, cuánto se equivoca el modelo en promedio. El error absoluto medio toma la distancia entre predicción y valor real, ignora el signo y promedia. Su gran ventaja es que se expresa en la misma unidad que lo predicho: un MAE de dos grados es dos grados. Ejemplo: errores de uno, menos dos, cero, uno y menos uno dan un MAE de uno. Cuesta decidir si ese número es grande o pequeño sin una línea base, como predecir siempre la mediana. Se conecta con RMSE (C07), con los valores atípicos y con los intervalos (C19).

### B77-C07 — RMSE

La pregunta es qué pasa si los errores grandes duelen mucho más que los pequeños. La raíz del error cuadrático medio eleva cada error al cuadrado, promedia y saca la raíz para volver a la unidad original. Como el cuadrado agranda lo grande, un solo error enorme puede dominar. Ejemplo: con errores de uno, menos dos, cero, uno, menos uno y diez, el MAE es 2,5 y el RMSE es 4,2. Cuesta entender por qué dos métricas del mismo error difieren tanto, y cuál conviene. Se conecta con MAE (C06), con la varianza de B23 y con la incertidumbre de métricas (C23).

### B77-C08 — Backtesting temporal

La pregunta es cómo probar un modelo que predecirá el futuro usando solo datos del pasado. El backtesting reproduce la situación real: se entrena con lo que había hasta un momento, se predice lo que vino después y se compara con lo que ocurrió. La regla de oro es que nunca se entrena con datos posteriores a los que se predicen. Ejemplo: para evaluar un pronóstico mensual, se entrena con enero a junio y se prueba en julio. Cuesta resistir la tentación de mezclar los datos al azar, que es más cómodo y da cifras mejores pero falsas. Se conecta con rolling origin (C13), con fuga de datos (C09) y con deriva (C27).

### B77-C09 — Fuga de datos

La pregunta es cómo se cuela, sin querer, información del futuro o de la respuesta en el entrenamiento. La fuga ocurre cuando el modelo usa algo que no tendría disponible al predecir de verdad. Puede ser una columna que contiene la respuesta disfrazada, una normalización calculada con todos los datos o duplicados repartidos entre entrenamiento y prueba. Ejemplo: normalizar con la media de todo el conjunto antes de separar ya deja pistas de la prueba en el entrenamiento. Cuesta detectarla porque da resultados excelentes, y lo excelente se celebra antes de sospecharse. Se conecta con fuga de etiquetas (C24) y con el reporte reproducible (C29).

### B77-C10 — Pruebas de permutación

La pregunta es si una diferencia observada podría haber salido solo por casualidad. La prueba de permutación baraja las etiquetas o los grupos muchas veces, recalcula la métrica en cada barajado y mira qué tan rara fue la diferencia real. No exige suponer una distribución teórica, y por eso es muy versátil. Ejemplo: con doce valores repartidos en dos grupos de seis, existen 924 formas de repartir; solo dieciocho dan una diferencia tan grande como la observada, así que el valor p es 0,019. Cuesta entender qué se baraja y por qué eso representa «no hay efecto». Se conecta con B23 y con la comparación de modelos (C22).

### B77-C11 — Separación temporal y por grupos

La pregunta es cuándo una partición aleatoria de filas es una trampa. Si varias filas pertenecen a la misma persona, al mismo hospital o al mismo día, repartirlas entre entrenamiento y prueba deja al modelo «reconocer» al grupo en lugar de generalizar. La solución es separar por bloques enteros: por periodo, por individuo o por lugar. Ejemplo: si un paciente aparece diez veces, las diez filas deben ir al mismo lado. Cuesta decidir cuál es la unidad correcta de separación, que depende de dónde se usará el modelo. Se conecta con backtesting (C08), con validación externa (C26) y con fuga de datos (C09).

### B77-C12 — Validación cruzada anidada

La pregunta es cómo elegir ajustes del modelo y estimar su rendimiento sin engañarse. En la validación cruzada simple, usar los mismos pliegues para elegir hiperparámetros y para informar el resultado produce una cifra optimista. La versión anidada usa un bucle interno para elegir y un bucle externo, con datos que el interno nunca tocó, para evaluar. Ejemplo: cinco pliegues externos, y dentro de cada uno tres internos que deciden el ajuste. Cuesta su coste de cálculo y entender por qué hacen falta dos bucles. Se conecta con overfitting de hiperparámetros (C25) y con incertidumbre de métricas (C23).

### B77-C13 — Rolling origin

La pregunta es cómo repetir el backtesting varias veces para tener más de una estimación. El origen móvil avanza el punto de corte paso a paso: entrena con los primeros seis, predice el séptimo; entrena con siete, predice el octavo; y así sucesivamente. Se promedian los errores de todas las predicciones. Con doce observaciones y un entrenamiento inicial de seis, se obtienen seis pruebas. Cuesta decidir si la ventana de entrenamiento crece o se desliza, y qué horizonte se predice. Se conecta con backtesting (C08), con separación temporal (C11) y con deriva (C27). La segunda figura de esta guía lo dibuja.

### B77-C14 — Métricas de clasificación multiclase

La pregunta es cómo medir un clasificador con más de dos categorías. La matriz de confusión se agranda y aparecen opciones: promediar las métricas por clase dando igual peso a cada clase (macro), ponderar por frecuencia, o juntar todos los aciertos (micro). Ejemplo: en un problema con tres clases donde una es muy rara, la exactitud global puede ser alta mientras la clase rara casi nunca se detecta; el promedio macro lo delata. Cuesta elegir el promedio, porque cada uno responde una pregunta distinta. Se conecta con precisión y recall (C05) y con errores por subgrupos (C21).

### B77-C15 — PR-AUC y clases raras

La pregunta es por qué el AUC de la curva ROC puede parecer excelente cuando los positivos son muy escasos. La curva de precisión contra recall y su área, llamada PR-AUC, se centran en la clase rara y en la calidad de lo que el modelo marca. Ejemplo: con una prevalencia del 2 %, una tasa de falsos positivos aparentemente pequeña puede producir muchas más alarmas falsas que verdaderas. Cuesta aceptar que la referencia de PR-AUC no es 0,5 sino la prevalencia. Se conecta con ROC (C04), con precisión y recall (C05) y con pruebas negativas y baseline (C28).

### B77-C16 — Curvas de calibración

La pregunta es cómo ver la calibración de un golpe de vista. Se agrupan las predicciones en tramos de probabilidad, por ejemplo de cero a 0,1, de 0,1 a 0,2 y así hasta uno, y para cada tramo se dibuja la frecuencia observada contra la probabilidad media predicha. Un modelo perfecto cae sobre la diagonal. Ejemplo: si en el tramo de 0,9 solo ocurre el 70 %, el punto queda por debajo de la diagonal, señal de sobreconfianza. Cuesta que, con pocos datos por tramo, la curva sea ruidosa y engañe. Se conecta con calibración (C03) y con Brier y descomposición (C17).

### B77-C17 — Brier y descomposición

La pregunta es por qué una puntuación de Brier es buena o mala. La descomposición la parte en tres piezas: la fiabilidad, que mide cuánto se desvía lo dicho de lo ocurrido; la resolución, que mide cuánto separa el modelo casos distintos; y la incertidumbre, que es la dificultad propia del problema. La puntuación es fiabilidad menos resolución más incertidumbre. Ejemplo: en un caso con dos tramos, la fiabilidad es 0,010, la resolución 0,090 y la incertidumbre 0,240, y el total es 0,160. Cuesta distinguir qué pieza se puede mejorar. Se conecta con Brier (C01) y con las curvas (C16).

### B77-C18 — Log loss y reglas propias

La pregunta es qué hace que una regla de puntuación sea honesta. Una regla es propia cuando el modelo obtiene la mejor puntuación esperada diciendo lo que de verdad cree. Brier y la pérdida logarítmica son propias; la exactitud con umbral, no. Ejemplo: con una regla impropia podría convenir exagerar la confianza para ganar puntos, y el modelo aprendería a mentir. Cuesta ver por qué esto importa en la práctica y no solo en teoría. Se conecta con la pérdida logarítmica (C02), con Brier (C01) y con la calibración (C03).

### B77-C19 — Intervalos de predicción

La pregunta es cómo decir no solo «mañana habrá veinte grados» sino «entre dieciocho y veintidós con cierta cobertura». Un intervalo de predicción da un rango donde se espera que caiga una observación futura. Para evaluarlo se miran la cobertura, es decir, la proporción de veces que el valor real cae dentro, y la anchura media. Ejemplo: un intervalo nominal del 90 % que cubre solo el 75 % de los casos es demasiado estrecho. Cuesta no confundirlo con el intervalo de confianza, que habla de un parámetro y no de una observación futura. Se conecta con calibración (C03) y con MAE (C06).

### B77-C20 — Evaluación de ranking

La pregunta es cómo medir un modelo cuando lo que importa es el orden de una lista, como los resultados de una búsqueda. Se usan medidas como la precisión en los primeros puestos y la ganancia acumulada descontada normalizada, que premia poner lo más relevante arriba. Ejemplo: con relevancias tres, dos, cero y uno en ese orden, la medida normalizada vale 0,99, porque casi coincide con el orden ideal. Cuesta que la elección del puesto de corte cambie la historia. Se conecta con ROC (C04) y con errores por subgrupos (C21).

### B77-C21 — Errores por subgrupos

La pregunta es si un buen promedio esconde un mal desempeño en una parte de la población. Se calcula la métrica por separado en cada subgrupo definido de antemano y se comparan. Ejemplo: un modelo con error medio bajo puede fallar mucho en una región con pocos datos, y el promedio lo tapa. Cuesta que, al abrir muchos subgrupos, algunos parezcan malos solo por azar, así que hay que cuidar el tamaño muestral y las comparaciones múltiples. Se conecta con incertidumbre de métricas (C23), con multiclase (C14) y con validación externa (C26).

### B77-C22 — Comparación estadística de modelos

La pregunta es cuándo un modelo es de verdad mejor que otro y no solo ha tenido suerte con la prueba. Se comparan los modelos sobre los mismos casos, mirando las diferencias caso a caso y usando pruebas pareadas, remuestreo o permutación. Ejemplo: un modelo gana por un punto de exactitud, pero la diferencia queda dentro del ruido. Cuesta resistir el impulso de declarar ganador por una décima. Se conecta con permutación (C10), con incertidumbre de métricas (C23) y con el reporte reproducible (C29).

### B77-C23 — Incertidumbre de métricas

La pregunta es cuánto puede variar una métrica si repitiéramos el experimento con otra muestra. Una exactitud del 83 % sobre cien casos tiene un error estándar cercano a 3,8 puntos, así que un intervalo razonable va de 76 % a 90 %. Se estiman márgenes con fórmulas sencillas o con remuestreo. Cuesta aceptar que una cifra con dos decimales puede ser mucho más imprecisa de lo que sugiere. Se conecta con B23, con RMSE (C07) y con comparación de modelos (C22).

### B77-C24 — Fuga de etiquetas y variables posteriores

La pregunta es qué variables jamás deberían entrar al modelo aunque estén en la tabla. Una variable posterior es la que se registra después del hecho que se quiere predecir; por ejemplo, un estado de «tratamiento aplicado» para predecir un diagnóstico. Ejemplo: un modelo que predice si un trámite se aprueba y usa la fecha de aprobación. Cuesta porque las columnas sospechosas suelen mejorar mucho el resultado. Se conecta con fuga de datos (C09) y con validación externa (C26).

### B77-C25 — Overfitting de hiperparámetros

La pregunta es cómo se sobreajusta no el modelo sino el proceso de ajustarlo. Cada vez que se prueba una configuración contra el mismo conjunto de validación y se elige la mejor, se filtra un poco de ese conjunto en la decisión. Con cientos de pruebas, la mejor cifra es en parte suerte. Ejemplo: probar doscientas configuraciones y reportar la mejor sobre la misma validación. Cuesta aceptar que hay que reservar datos que nadie toque hasta el final. Se conecta con la validación anidada (C12) y con la comparación de modelos (C22).

### B77-C26 — Validación externa

La pregunta es si el modelo funciona en un lugar, momento o población distintos de los que lo vieron nacer. La validación externa prueba con datos de otra fuente, independientes de todo el desarrollo. Ejemplo: un modelo entrenado con datos de un centro y probado en otro. Normalmente el rendimiento baja, y esa bajada es información valiosa. Cuesta conseguir datos independientes y aceptar que el resultado sea peor. Se conecta con separación por grupos (C11), con deriva (C27) y con subgrupos (C21).

### B77-C27 — Monitoreo de deriva

La pregunta es qué ocurre cuando el mundo cambia después de desplegar el modelo. La deriva puede afectar a las entradas, a la relación entre entradas y salida, o a la frecuencia de las etiquetas. El monitoreo compara de forma continua la distribución reciente con la de referencia y vigila la métrica cuando llegan las etiquetas reales. Ejemplo: un modelo cuya calibración se desvía poco a poco. Cuesta que las etiquetas lleguen tarde. Se conecta con backtesting (C08), con rolling origin (C13) y con validación externa (C26).

### B77-C28 — Pruebas negativas y baseline

La pregunta es cómo saber que un resultado no es un espejismo. Una línea base es un modelo muy simple, como predecir siempre la clase más frecuente o el valor anterior, contra el que hay que ganar con claridad. Una prueba negativa es un experimento donde se sabe que no hay nada que aprender, por ejemplo etiquetas barajadas, y el modelo debe rendir como el azar. Ejemplo: si con etiquetas aleatorias el modelo sigue «acertando», hay fuga. Cuesta porque da menos gloria que mostrar un número alto. Se conecta con PR-AUC (C15) y con el reporte (C29).

### B77-C29 — Reporte reproducible de resultados

La pregunta es cómo dejar escrito un resultado de modo que otra persona lo repita y lo critique. Un buen reporte incluye los datos y su versión, la partición y su justificación, las métricas con su incertidumbre, la línea base, las semillas aleatorias, las versiones del software y las limitaciones. Ejemplo: una tabla de resultados que indique el rango de cada métrica y no solo un número. Cuesta la disciplina de registrar todo mientras se trabaja. Se conecta con todas las demás clases, porque es donde se juntan.

## Conceptos clave paso a paso

### Un modelo no es una cifra: es una promesa que se puede auditar

Cuando un modelo entrega una probabilidad, está haciendo una promesa. Dice: «de cada cien casos como este, unos setenta ocurrirán». Evaluar es auditar esa promesa. La auditoría tiene tres partes. Primero se mira si la promesa se cumple en promedio, que es la calibración. Después se mira si el modelo distingue casos fáciles de difíciles, que es la resolución o la capacidad de separar. Por último se mira si la prueba misma fue limpia, que es el diseño. Un modelo puede cumplir bien una parte y fallar otra. Uno que siempre dice «la frecuencia base» está perfectamente calibrado y no sirve para nada, porque no separa. Otro que ordena de maravilla pero con números exagerados separa bien y está mal calibrado.

### Reglas de puntuación: premiar la honestidad

Una regla de puntuación es una fórmula que convierte una probabilidad dicha y un resultado ocurrido en un número. Si la regla es propia, la mejor estrategia esperada es decir lo que de verdad se cree. Brier y la pérdida logarítmica son propias. La diferencia está en el carácter. Brier mide el error al cuadrado de la probabilidad, así que un error grande cuesta como mucho uno. La pérdida logarítmica puede crecer sin límite cuando se asigna probabilidad cercana a cero a algo que ocurre, así que castiga con mucha más saña la seguridad equivocada. Ninguna es «la correcta»: Brier es más suave y fácil de descomponer; la logarítmica es la que aprovecha mejor cada dato y la que maximiza la verosimilitud.

### Umbral: donde la probabilidad se vuelve decisión

Una probabilidad no es una decisión. Para decidir hace falta un umbral: «actúa si la probabilidad supera 0,3». Elegir el umbral no es una cuestión técnica sino de costes. Si dejar pasar un caso real cuesta diez veces más que una falsa alarma, conviene un umbral bajo. Si las falsas alarmas saturan a un equipo humano, conviene uno alto. La curva ROC y la de precisión y recall muestran qué ocurre en todos los umbrales a la vez. La métrica elegida debe corresponder a la decisión: un AUC alto no dice nada sobre si el umbral concreto de 0,3 es bueno.

### Prevalencia: el gran escondido

La prevalencia es la proporción de casos positivos. Cuando es muy baja, la exactitud engaña y muchas intuiciones fallan. Con un 2 % de positivos, un modelo que siempre dice «negativo» tiene un 98 % de exactitud. Y aunque un modelo detecte la mayoría de los positivos con pocos falsos positivos relativos, las falsas alarmas pueden superar a los aciertos simplemente porque hay muchísimos más negativos. Este es el mismo razonamiento del teorema de Bayes de bloques anteriores, aplicado a la evaluación: la precisión depende de la prevalencia, mientras que el recall no.

### Error absoluto frente a error cuadrático

El MAE y el RMSE miden lo mismo con filosofías opuestas. El MAE trata cada unidad de error por igual: un error de diez cuenta diez veces un error de uno. El RMSE eleva al cuadrado, y entonces un error de diez cuenta cien veces un error de uno. Por eso el RMSE nunca es menor que el MAE, y su distancia revela si hay errores grandes aislados. Si los dos se parecen, los errores son parejos; si el RMSE es mucho mayor, hay valores atípicos. Elegir uno es decidir cuánto duele fallar por mucho.

### El tiempo no es intercambiable

La mayoría de las pruebas estadísticas clásicas suponen que las observaciones son intercambiables: da igual su orden. Con series de tiempo eso es falso. Hoy se parece a ayer, y mañana se parecerá a hoy. Si se mezclan al azar, el modelo entrena con vecinos temporales de lo que luego predice, y eso le da una ventaja que no tendrá en la vida real. De ahí nace el backtesting y su versión repetida, el origen móvil. La regla es simple de enunciar y exigente de cumplir: lo que se usa para entrenar debe ser anterior a lo que se predice, incluyendo cualquier transformación, normalización o selección de variables.

### Fuga: cuando la prueba ya conoce la respuesta

Hay fuga siempre que la información de la prueba, o de la respuesta, influye en el entrenamiento o en las variables. Las formas son muchas. Una es el preprocesamiento calculado sobre todo el conjunto antes de separar. Otra son los duplicados o casi duplicados repartidos entre entrenamiento y prueba. Otra, las variables que solo existen después del hecho. Otra, la separación por filas cuando las filas de un mismo individuo comparten rasgos. El síntoma clásico es un rendimiento demasiado bueno para ser verdad. La defensa es disciplina: dividir primero, transformar después y solo con datos de entrenamiento, y preguntarse en cada columna «¿tendría yo este dato en el momento de predecir?».

### Dos bucles para no engañarse a uno mismo

Elegir un modelo es una forma de aprender, y cualquier aprendizaje sobreajusta si se mide con los mismos datos. Por eso hay tres papeles distintos para los datos. Los de entrenamiento ajustan los parámetros. Los de validación sirven para elegir hiperparámetros y arquitectura. Los de prueba se tocan una sola vez, al final, para informar. La validación cruzada anidada hace esto de forma repetida y eficiente cuando hay pocos datos: un bucle externo reserva los de prueba y uno interno elige. Si se mira la prueba para tomar decisiones, deja de ser prueba.

### Una métrica es una variable aleatoria

Calculada con otra muestra, la métrica daría otro valor. Por eso una cifra sola no basta. Hay que acompañarla de su incertidumbre: un error estándar, un intervalo de confianza o un intervalo obtenido por remuestreo. Y al comparar dos modelos hay que medir la incertidumbre de la diferencia, no de cada cifra por separado, porque los dos se evalúan sobre los mismos casos y sus errores están correlacionados. Un modelo «gana por un punto» es una frase sin sentido hasta que se sabe cuánto ruido tiene ese punto.

### La línea base: el interlocutor imprescindible

Una línea base es una propuesta tan simple que casi nadie la tomaría en serio, pero contra la que hay que ganar. Para clasificación, predecir la clase más común. Para probabilidades, la frecuencia histórica. Para series, repetir el último valor o el del mismo día de la semana pasada. Si un modelo sofisticado no supera con claridad a una línea base, no hay razón para usarlo. Y si la gana por poco, la comparación estadística dirá si es real. La línea base también protege del autoengaño: da un suelo contra el que todo número cobra sentido.

### Qué predice y qué no predice un modelo

Este bloque insiste en un límite honesto. Un modelo aprende regularidades reales de los datos. Si en los datos no hay regularidad, como en los sorteos de azar genuino, no hay nada que aprender, y cualquier ganancia aparente sobre el azar es, casi seguro, sobreajuste, fuga o mala suerte de la muestra. Esto vale para un modelo lineal, para una red neuronal enorme y para cualquier método cuántico anunciado: una afirmación comercial no es un resultado experimental, y un resultado de simulación no es una demostración en el mundo real. La respuesta correcta a «¿puede la inteligencia artificial predecir el próximo número?» no es un sí ni un no vagos, sino una prueba bien hecha que lo muestre.

## Ejemplos guiados

Todos los números de estos ejemplos se comprobaron con código corto de Python que usa solo `math` e `itertools`. Puedes repetir las cuentas a mano; el código sirve de verificación.

### Ejemplo 1: Brier, pérdida logarítmica y una línea base

Un modelo da estas probabilidades de que ocurra un evento en ocho casos: 0,9; 0,8; 0,3; 0,6; 0,1; 0,7; 0,2 y 0,4. Los resultados reales, con uno si ocurrió, son: 1, 1, 0, 0, 0, 1, 1 y 0.

Paso uno, el Brier. Para cada caso se calcula el cuadrado de la diferencia entre probabilidad y resultado y se promedia entre los ocho. El resultado es 0,175. Paso dos, la pérdida logarítmica: para cada caso se toma menos el logaritmo natural de la probabilidad que el modelo dio a lo que ocurrió y se promedia. El resultado es 0,523. Paso tres, la línea base: siempre decir 0,5 porque la mitad de los casos son positivos. Su Brier es 0,25 y su pérdida logarítmica es el logaritmo natural de dos, es decir 0,693. Paso cuatro, la comparación. La mejora de Brier relativa a la base se llama habilidad: uno menos 0,175 entre 0,25, que da 0,30. El modelo reduce el error de la base en un 30 %. Es un ejemplo con ocho casos, así que ese 30 % es muy incierto, y eso se estudia en la clase de incertidumbre de métricas.

```python
import math
p=[.9,.8,.3,.6,.1,.7,.2,.4]; y=[1,1,0,0,0,1,1,0]
brier=sum((a-b)**2 for a,b in zip(p,y))/8        # 0.175
logloss=-sum(b*math.log(a)+(1-b)*math.log(1-a) for a,b in zip(p,y))/8   # 0.523
```

### Ejemplo 2: la exactitud engaña con clases raras

En mil casos, veinte son positivos reales, una prevalencia del 2 %. Un detector marca como positivos cuarenta y dos casos: doce son aciertos verdaderos y treinta son falsas alarmas. Se le escapan ocho positivos. Los verdaderos negativos son 950.

La exactitud es (12 + 950) entre 1000, es decir 0,962. Suena excelente. Pero una línea base que siempre dice «negativo» alcanza 0,98, mejor todavía. La precisión es 12 entre 42, es decir 0,286: menos de tres de cada diez alarmas son reales. El recall es 12 entre 20, es decir 0,60: se encuentra el 60 % de los positivos. El F1, que resume las dos, es 0,387. La lección es que, con clases raras, la exactitud no informa, y que decidir si el detector sirve depende de cuánto cuesta cada falsa alarma frente a cada caso perdido. Si cada alarma implica una revisión humana cara, la precisión de 0,29 puede ser inaceptable; si perder un caso es grave, quizá valga la pena.

### Ejemplo 3: MAE y RMSE ante un error atípico

Un modelo comete seis errores: 1, menos 2, 0, 1, menos 1 y 10. El MAE es la media de los valores absolutos: (1 + 2 + 0 + 1 + 1 + 10) entre 6, que da 2,5. El RMSE eleva al cuadrado, promedia y saca la raíz: (1 + 4 + 0 + 1 + 1 + 100) entre 6 es 17,83, y su raíz es 4,22. Sin el error de diez, el MAE baja a 1,0 y el RMSE a 1,18, casi iguales. La enseñanza es que la distancia entre las dos medidas delata la presencia de un error grande. Si ese error de diez es un fallo grave que no se puede tolerar, el RMSE hace bien en alarmar. Si es un dato mal registrado, conviene investigarlo antes de elegir métrica.

### Ejemplo 4: una prueba de permutación completa

Se comparan dos grupos de seis resultados cada uno, por ejemplo la exactitud de dos configuraciones en seis pliegues. El grupo A tiene 0,62; 0,58; 0,65; 0,70; 0,60 y 0,66. El grupo B tiene 0,55; 0,57; 0,59; 0,61; 0,54 y 0,58. La diferencia de medias es 0,0617.

La pregunta es: si las etiquetas A y B no importaran, ¿qué tan raro sería ver una diferencia así? Se juntan los doce valores y se reparten de todas las formas posibles en dos grupos de seis. Hay 924 repartos. Para cada uno se calcula la diferencia de medias. Solo en 18 repartos la diferencia absoluta es igual o mayor que 0,0617. El valor p es 18 entre 924, aproximadamente 0,019. Hay evidencia razonable de que A supera a B, con la salvedad de que seis pliegues dan un cálculo pequeño y de que, si se prueban muchas configuraciones, ese valor p habría que corregirlo por comparaciones múltiples. Los pliegues además no son independientes del todo, porque comparten datos de entrenamiento, así que este valor p es optimista.

### Ejemplo 5: la descomposición de Brier en dos tramos

Cien predicciones se reparten en dos grupos de cincuenta. En el primero el modelo dijo 0,2 y ocurrió el 10 %. En el segundo dijo 0,8 y ocurrió el 70 %. La frecuencia global de eventos es 0,4.

La fiabilidad es el promedio ponderado de la diferencia al cuadrado entre lo dicho y lo ocurrido: 0,5 por 0,01 más 0,5 por 0,01, es decir 0,010. La resolución es el promedio de la diferencia al cuadrado entre la frecuencia de cada grupo y la global: 0,5 por 0,09 más 0,5 por 0,09, es decir 0,090. La incertidumbre es 0,4 por 0,6, es decir 0,240. Brier es fiabilidad menos resolución más incertidumbre: 0,010 menos 0,090 más 0,240, que da 0,160. Se lee así: el modelo está algo descalibrado (0,010 es poco), separa bastante bien los casos (resolución alta) y el problema es intrínsecamente difícil (incertidumbre de 0,240, casi el máximo posible, que es 0,25). Mejorar la calibración ya cambiaría poco; el margen está en la resolución.

### Ejemplo 6: cuántas pruebas permite un origen móvil

Se tienen doce observaciones mensuales y se exige entrenar al menos con seis. Con origen móvil y horizonte de un mes, el primer pliegue entrena con los meses uno a seis y prueba en el siete; el siguiente entrena con uno a siete y prueba en el ocho; y así hasta entrenar con uno a once y probar en el doce. Son seis pruebas. El mismo conjunto con una sola partición fija daría una única prueba. Contar así sirve para saber cuánta evidencia hay. Aun con seis pruebas, la estimación del error es ruidosa, porque cada prueba es un solo mes, y por eso conviene reportarla con su dispersión y no solo con su media.

### Ejemplo 7: incertidumbre de una exactitud

Un modelo acierta 83 de 100 casos nuevos. La exactitud estimada es 0,83. Su error estándar aproximado es la raíz de 0,83 por 0,17 entre cien, es decir 0,0376. Un intervalo aproximado del 95 % va de 0,83 menos 1,96 por 0,0376 a 0,83 más 1,96 por 0,0376: de 0,756 a 0,904. Es decir, con cien casos, un 83 % es compatible con algo entre el 76 % y el 90 %. Si otro modelo obtuvo 85 % sobre los mismos casos, la diferencia de dos puntos se pierde por completo en ese margen. La aproximación normal es burda con pocos casos o proporciones extremas, y por eso se complementa con remuestreo.

## Errores frecuentes y malentendidos

**«Una exactitud alta significa un buen modelo.»** Solo si se compara con una línea base y si las clases están equilibradas. Con una prevalencia pequeña, no decir nada ya da una exactitud altísima.

**«El AUC mide cuán bien calibrado está el modelo.»** No. El AUC mide el orden: si un positivo recibe más puntuación que un negativo. Un modelo puede tener AUC perfecto y probabilidades absurdas, por ejemplo dar 0,51 a todos los positivos y 0,49 a todos los negativos.

**«Mezclar los datos al azar siempre es lo correcto.»** Es lo correcto cuando las observaciones son intercambiables. En series temporales y en datos con grupos, mezclar filtra información y produce resultados optimistas.

**«Si la métrica sale muy buena, hay que celebrar.»** Un resultado demasiado bueno es primero un motivo de sospecha: busca fuga, duplicados, variables posteriores y errores en la partición antes de contárselo a nadie.

**«El valor p me dice la probabilidad de que el modelo A sea mejor que B.»** No. El valor p dice cuán rara sería la diferencia observada si no hubiera diferencia real. Es otra pregunta, y confundirlas es un clásico.

**«Probé doscientas configuraciones y la mejor tiene 0,91, ese es mi rendimiento.»** El máximo de muchos intentos está inflado por azar. Hay que evaluarlo en datos que no participaron en la elección.

**«La pérdida logarítmica y Brier siempre ordenan los modelos igual.»** No necesariamente. Penalizan distinto los errores extremos, y dos modelos pueden intercambiar posiciones según la métrica.

**«Una curva de calibración con pocos puntos es suficiente.»** Con pocos datos por tramo, la curva es ruido. Hay que mirar cuántos casos hay en cada tramo y, si se puede, añadir bandas de incertidumbre.

**«Un promedio bueno implica que funciona para todos.»** Un promedio puede esconder que el modelo falla en un subgrupo pequeño pero importante. Hay que desglosar de antemano y con cuidado.

**«Si el modelo funcionó el año pasado, funcionará este año.»** La deriva puede cambiar la relación entre entradas y salida. Un modelo se vigila, no se instala y se olvida.

**«Con un modelo suficientemente potente, o cuántico, se puede predecir un sorteo.»** No existe evidencia de eso para sorteos genuinamente aleatorios. Un resultado así en una prueba casi siempre indica fuga o sobreajuste. La forma sana de comprobarlo es una prueba negativa con una línea base honesta.

**«Mi informe tiene todos los números, así que es reproducible.»** Reproducible significa que otra persona puede repetirlo: datos con versión, partición, semillas, código y software. Un número suelto no se puede repetir.

## Glosario bilingüe

- **Evaluación predictiva / predictive evaluation**: conjunto de métodos para medir cuán bien predice un modelo y con cuánta fiabilidad.
- **Puntuación de Brier / Brier score**: promedio del cuadrado de la diferencia entre la probabilidad predicha y el resultado.
- **Pérdida logarítmica / log loss**: promedio del menos logaritmo de la probabilidad asignada a lo que ocurrió.
- **Regla de puntuación propia / proper scoring rule**: regla que se optimiza diciendo la probabilidad que de verdad se cree.
- **Calibración / calibration**: concordancia entre las probabilidades dichas y las frecuencias observadas.
- **Resolución / resolution**: capacidad de un modelo de separar casos con frecuencias distintas.
- **Curva ROC / ROC curve**: curva de tasa de verdaderos positivos contra tasa de falsos positivos al variar el umbral.
- **AUC / area under the curve**: área bajo la ROC; probabilidad de que un positivo reciba más puntuación que un negativo.
- **Precisión / precision**: fracción de los marcados como positivos que lo son de verdad.
- **Exhaustividad o recall / recall**: fracción de los positivos reales que el modelo encuentra.
- **PR-AUC / precision–recall AUC**: área bajo la curva de precisión contra recall; útil con clases raras.
- **Prevalencia / prevalence**: proporción de casos positivos en la población.
- **Error absoluto medio / mean absolute error (MAE)**: promedio de los errores en valor absoluto.
- **Raíz del error cuadrático medio / root mean squared error (RMSE)**: raíz del promedio de los errores al cuadrado.
- **Backtesting / backtesting**: prueba que simula el uso real entrenando con el pasado y prediciendo lo que sigue.
- **Origen móvil / rolling origin**: backtesting repetido que avanza el punto de corte paso a paso.
- **Fuga de datos / data leakage**: información que no estaría disponible al predecir y que contamina el entrenamiento o la prueba.
- **Prueba de permutación / permutation test**: prueba que baraja etiquetas para ver si un resultado pudo ocurrir por azar.
- **Validación cruzada anidada / nested cross-validation**: validación con un bucle interno para elegir ajustes y uno externo para evaluar.
- **Hiperparámetro / hyperparameter**: ajuste del modelo que no se aprende de los datos, sino que se fija de antemano.
- **Intervalo de predicción / prediction interval**: rango donde se espera que caiga una observación futura.
- **Cobertura / coverage**: proporción de veces que el valor real cae dentro del intervalo.
- **Deriva / drift**: cambio en el tiempo de los datos o de su relación con la respuesta.
- **Línea base / baseline**: modelo muy simple contra el que se compara cualquier propuesta.
- **Validación externa / external validation**: prueba con datos independientes de todo el desarrollo.
- **Reproducibilidad / reproducibility**: capacidad de que otra persona repita el resultado con los mismos datos y el mismo método.

## Al terminar podrás

- Calcular e interpretar la puntuación de Brier y la pérdida logarítmica, y compararlas con una línea base.
- Explicar qué es calibrar, dibujar una curva de calibración y leer fiabilidad y resolución.
- Elegir entre exactitud, precisión, recall, ROC y PR-AUC según la prevalencia y el coste de los errores.
- Elegir entre MAE y RMSE con una razón, y reconocer cuándo un error atípico domina.
- Diseñar una partición honesta por tiempo o por grupo y explicar por qué la mezcla aleatoria puede engañar.
- Detectar al menos cinco formas de fuga de datos y proponer una defensa para cada una.
- Usar validación cruzada anidada y reservar datos de prueba sin tocarlos.
- Hacer e interpretar una prueba de permutación, y dar la incertidumbre de una métrica.
- Comparar modelos con pruebas pareadas y no por una décima de diferencia.
- Revisar errores por subgrupos, validación externa y deriva.
- Escribir un reporte reproducible que incluya datos, partición, semillas, línea base, métricas con su incertidumbre y límites.
- Explicar por qué la inteligencia artificial y la computación cuántica no predicen sorteos genuinamente aleatorios y cómo demostrarlo con una prueba negativa.

## El hilo entre las clases

El hilo es una pregunta repetida: ¿qué evidencia tengo de que esto funcionará con datos nuevos? Cada clase la responde desde un ángulo.

Las primeras clases enseñan a convertir probabilidades en una puntuación. Brier y pérdida logarítmica miden el ajuste global; la calibración mide si los números cumplen lo que prometen; la ROC y la precisión con recall miden la separación y los errores de decisión. Después, MAE y RMSE llevan la idea a las cantidades continuas. Hasta aquí, el foco es la métrica.

A partir del backtesting, el foco pasa al diseño. Si el tiempo importa, se entrena con el pasado. Si hay fugas, los resultados mienten. Las pruebas de permutación, introducidas en esa misma fase, ofrecen una herramienta general para ver si algo es mérito o azar. La segunda fase profundiza: separación por grupos, validación anidada y origen móvil refinan el diseño; multiclase, PR-AUC y curvas de calibración refinan las métricas; y la descomposición de Brier y las reglas propias dan el porqué teórico de lo que antes eran recetas.

La parte final reúne la honestidad. Los intervalos de predicción dicen cuánto confiar en un valor concreto. Los subgrupos dicen para quién funciona. La comparación estadística y la incertidumbre de métricas dicen cuánto creer una diferencia. La validación externa y la deriva dicen qué pasa fuera del laboratorio. Las pruebas negativas y la línea base establecen el suelo. Y el reporte reproducible junta todo en un documento que otra persona pueda auditar. Quien recorra el bloque en orden verá que cada clase prepara a la siguiente y que ninguna sirve si falta la anterior.

## Debates abiertos y límites

**¿Qué métrica es la mejor?** No hay una. Hay un debate legítimo sobre cuándo preferir Brier o pérdida logarítmica, ROC o PR, MAE o RMSE. La respuesta honesta es que depende de la decisión y de los costes, y que conviene reportar varias, no una sola.

**¿Qué papel tienen los valores p al comparar modelos?** Las pruebas clásicas suponen independencia que la validación cruzada no ofrece, porque los pliegues comparten datos. Existen correcciones y alternativas, y también la crítica de que mirar solo el valor p empobrece la conversación. Aquí se recomienda mirar el tamaño de la diferencia y su incertidumbre.

**¿Cuánta calibración hace falta?** Algunos problemas exigen probabilidades fiables, como las decisiones médicas o de riesgo; en otros basta un buen orden. Además, recalibrar un modelo exige datos extra y puede empeorar otras propiedades.

**Evaluar contra datos que ya cambiaron.** Un backtesting limpio solo vale si el futuro se parece al pasado. Cuando hay deriva o cambios de régimen, ninguna prueba histórica garantiza nada. Es un límite de fondo, no un descuido.

**Subgrupos y justicia.** Medir por subgrupos es necesario, pero no existe una única definición de equidad, y varias son incompatibles entre sí en general. Este bloque da herramientas para medir, no una respuesta sobre qué es lo justo; esa decisión depende del contexto y de las personas afectadas.

**Los resultados comerciales.** Las afirmaciones de empresas sobre rendimientos de inteligencia artificial o de computación cuántica suelen mezclar teoría, simulación y experimento. Una regla práctica de este bloque es exigir qué datos, qué línea base, qué partición y qué incertidumbre. Sin eso, la cifra es publicidad, no evidencia.

**Alcance.** Todo lo que se estudia aquí usa datos sintéticos o públicos autorizados, sin datos personales y sin conexión con operadores, bancos ni plataformas de apuestas. Este programa es de estudio e investigación; no ofrece predicciones de sorteos ni asesoría financiera.

## Cómo estudiar el bloque

Empieza por el hilo, no por las fórmulas. Lee primero «De qué trata» y el mapa, y mira las dos figuras. Después avanza por las clases en el orden de la tabla. En cada una, haz tres cosas: explica la idea con tus palabras sin mirar, resuelve a mano un caso muy pequeño y comprueba el resultado con código.

Una buena rutina semanal es la siguiente. Dedica una sesión a una métrica y calcúlala sobre ocho o diez casos inventados. Dedica otra a una trampa, por ejemplo la fuga, y fabrica a propósito un caso que la contenga para ver cómo se infla el resultado. Dedica otra a leer un informe de un modelo, real o ficticio, con la lista de las cuatro columnas del mapa: probabilidades, error, diseño y evidencia.

Un ejercicio muy formativo es la prueba negativa. Toma un conjunto de datos sintético en el que las etiquetas se generaron al azar, entrena un modelo sencillo y mide. Con una buena partición debes obtener un rendimiento de azar. Si obtienes más, has encontrado una fuga, y aprenderás más de eso que de diez resultados buenos.

Lleva un cuaderno de errores. Cada vez que te equivoques al interpretar una métrica, apunta qué creías y qué era cierto. Al final del bloque, ese cuaderno será tu mejor material de repaso. Y haz la autoevaluación del bloque sin consultar, para detectar qué huecos quedan.

Si algo te frena, vuelve a los prerrequisitos. Para los intervalos y las pruebas, revisa [B23](../B23/README.md); para los modelos y la separación entre entrenamiento y prueba, revisa [B76](../B76/README.md). Y no te obsesiones con memorizar fórmulas: las que importan se entienden desde la idea, y el código ya las calcula.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones a la vez. Has estudiado las veintinueve clases en su secuencia, con ejemplos hechos a mano. Has contestado la [autoevaluación del bloque](AUTOEVALUACION.md) y puedes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los siete ejemplos guiados de esta guía.

Como prueba final, intenta lo siguiente sin mirar. Calcula Brier y pérdida logarítmica sobre una lista corta y compara con una línea base. Explica con un ejemplo por qué la exactitud engaña con una clase rara. Diseña una partición temporal con origen móvil para doce meses. Escribe tres formas de fuga que podrían afectar a un conjunto de datos concreto. Y explica a otra persona por qué un modelo no puede predecir un sorteo de azar genuino, y qué prueba lo mostraría.

Una nota sobre el estado del proyecto. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Brier, G. W., «Verification of forecasts expressed in terms of probability», artículo clásico de 1950 que introdujo la puntuación que lleva su nombre. Consulta en línea no verificada.
- Gneiting, T. y Raftery, A. E., «Strictly Proper Scoring Rules, Prediction, and Estimation», trabajo de referencia sobre reglas de puntuación propias. Consulta en línea no verificada.
- Hastie, T., Tibshirani, R. y Friedman, J., *The Elements of Statistical Learning*, texto estándar con capítulos sobre validación y selección de modelos. Consulta en línea no verificada de la edición.
- Hyndman, R. J. y Athanasopoulos, G., *Forecasting: Principles and Practice*, libro abierto con la evaluación de pronósticos y la validación con origen móvil. Consulta en línea no verificada de la edición vigente.
- Documentación oficial de scikit-learn sobre métricas y validación de modelos: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B76 Aprendizaje automático](../B76/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B78 IA avanzada →](../B78/README.md)**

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
