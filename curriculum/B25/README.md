<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 25 — Regresión y causalidad

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 162 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-162-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B24 Inferencia bayesiana](../B24/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B26 Procesos estocásticos →](../B26/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 25 — Regresión y causalidad](../../assets/diagramas/bloques/B25.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta que parece sencilla y no lo es: ¿qué relación hay entre unas variables y otra, y qué podemos hacer con esa relación? Con una regresión se dibuja una recta, o una curva, que resume cómo cambia una cantidad cuando cambian otras. Con la causalidad se pregunta algo más exigente: qué pasaría si interviniéramos sobre una variable y la cambiáramos a propósito.

Entre esas dos preguntas hay un abismo, y el bloque trata, sobre todo, de cruzarlo con cuidado. Una regresión puede predecir muy bien y, aun así, no decir nada sobre qué ocurriría al actuar. Los helados se venden más cuando hay más ahogamientos en las piscinas. Una recta lo captaría sin esfuerzo, pero prohibir los helados no salvaría a nadie. Lo que une las dos cifras es el calor del verano. Distinguir esa clase de situaciones es la habilidad central del bloque.

El bloque tiene dos grandes mitades que se entrelazan. La primera es la caja de herramientas de la regresión. Empieza con la recta de mínimos cuadrados, pasa a la regresión logística, que sirve para respuestas de tipo sí o no, y a la de Poisson, que sirve para conteos. Después enseña a controlar el exceso de flexibilidad con la regularización, a leer los residuos para saber si el modelo se comporta y a probar el modelo en datos nuevos. Más adelante amplía todo con la idea de modelo lineal generalizado, que unifica los casos anteriores.

La segunda mitad es el lenguaje de la causalidad. Aparecen los confusores, que son causas comunes que fabrican relaciones falsas, y los diagramas causales, que son dibujos de flechas donde se anotan las hipótesis. Se introduce la idea de resultado contrafactual, es decir, lo que habría pasado en el mundo que no ocurrió. Se estudia por qué un experimento aleatorizado es tan potente y qué hacer cuando no se puede hacer uno. Para ese segundo caso hay métodos con nombre propio: experimentos naturales, diferencias en diferencias, variables instrumentales, regresión discontinua y puntuaciones de propensión.

La palabra que organiza todo el bloque es identificación. Identificar un efecto causal significa mostrar, con argumentos explícitos, que la cantidad que buscamos puede calcularse a partir de los datos que tenemos. No se logra con más datos ni con un modelo más grande. Se logra con supuestos, y esos supuestos hay que escribirlos, defenderlos y someterlos a prueba hasta donde se pueda. Por eso la justificación del bloque dice que la regresión debe distinguir predicción, explicación y causalidad, e introducir la identificación de forma explícita.

Una advertencia sobre el estado del trabajo. El temario de las treinta clases está revisado, pero todas son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento describe lo que se estudiará, no lo da por escrito ni por revisado por una persona ajena al proyecto. Los datos que aparecen son ficticios o simulados, y las cifras se comprobaron ejecutando código.

## Por qué está en ese lugar de la ruta

B25 exige tres bloques previos: [B04](../B04/README.md), [B21](../B21/README.md) y [B23](../B23/README.md). Cada uno aporta una pieza distinta, y conviene ver cuál.

De [B04](../B04/README.md), Álgebra lineal, llega el lenguaje de vectores y matrices. La regresión múltiple se escribe con una matriz de datos, y la solución de mínimos cuadrados tiene una lectura geométrica muy limpia: es una proyección. Si ya has visto qué es un producto escalar, un subespacio o un sistema de ecuaciones, esa lectura te parecerá natural en lugar de misteriosa.

De [B21](../B21/README.md), Estadística descriptiva, llegan la media, la varianza, la covarianza y la correlación. La pendiente de una regresión simple es, en esencia, una covarianza dividida por una varianza. También llega el hábito de mirar los datos antes de modelar: gráficos, valores extremos, resúmenes.

De [B23](../B23/README.md), Inferencia frecuentista, llegan los estimadores, el sesgo, los intervalos de confianza y los valores p. Cada coeficiente de una regresión es un estimador con su incertidumbre, y se interpreta con esas mismas herramientas. Sin ellas, un coeficiente sería un número suelto sin margen de error.

Hay una razón más profunda para que este bloque llegue tarde. La causalidad es el punto donde la estadística deja de describir y empieza a comprometerse con afirmaciones sobre el mundo. Para hacerlo con honestidad hace falta saber qué es un estimador, qué es un sesgo y qué significa que un resultado sea incierto. Quien se salta esa base tiende a leer un coeficiente como si fuera una ley natural.

El bloque también mira hacia delante. La regresión y los modelos lineales generalizados son la puerta de entrada a casi todo el aprendizaje automático supervisado. La idea de validar en datos nuevos es la base de cualquier evaluación honesta de un modelo. Y el lenguaje causal será imprescindible cuando más adelante se hable de decisiones, de riesgo y de evaluación de intervenciones. Aquí se planta la costumbre de preguntar, antes de interpretar cualquier coeficiente, para qué se quiere ese número.

## Antes de empezar

Necesitas tres cosas, todas de los bloques previos. Primero, saber calcular e interpretar una media, una varianza y una correlación. Segundo, manejar un producto de matrices y entender qué significa resolver un sistema. Tercero, saber qué es un estimador y qué dice un intervalo de confianza. Si alguno de los tres se ha vuelto borroso, repásalo antes de seguir: te ahorrará frustración.

Python se usa como cuaderno de comprobación. Casi todos los ejemplos de este documento caben en unas pocas líneas con la biblioteca estándar, y en el bloque se usarán además herramientas de ajuste habituales. No hace falta programar bien; basta con leer el resultado y compararlo con el tuyo. Las simulaciones usan una semilla fija para que cualquiera pueda reproducirlas.

Un consejo sobre cómo leer. Cada vez que aparezca una regresión, hazte tres preguntas en este orden. ¿Qué intenta responder el modelo: predecir, describir o explicar una causa? ¿Qué supone para que su respuesta sea válida? ¿Cómo podría comprobar alguno de esos supuestos? Esa tríada vale más que cualquier fórmula, porque te dice qué clase de afirmación te está permitido hacer.

Una nota sobre notación. Usaremos X para la variable que se cambia o se mira, Y para la respuesta y Z, cuando haga falta, para una tercera variable. Una flecha de X a Y significa «X influye directamente en Y». La letra con sombrero, como ŷ, es una predicción del modelo. La letra griega beta designa un coeficiente. Cada símbolo nuevo se explica la primera vez que aparece, y el glosario del final trae los términos con su equivalente en inglés, que es útil para leer fuentes en ese idioma.

Por último, un acuerdo sobre honestidad. Los ejemplos de este bloque son ejercicios ficticios o simulados. No son consejos médicos, financieros ni de apuestas, y no predicen resultados de sorteos. Cuando un dato concreto dependa de una jurisdicción, de una fecha o de un estudio real, se dirá que debe verificarse en su fuente primaria.

## Mapa del bloque

El bloque tiene treinta clases en dos fases. La primera, de núcleo conceptual, reúne diez clases: regresión lineal, logística, Poisson, regularización, residuos, confusores, diagramas causales, contrafactuales, experimentos y validación externa. La segunda, de profundización y transferencia, reúne veinte más. Unas amplían la regresión: mínimos cuadrados y proyecciones, supuestos, heterocedasticidad, multicolinealidad, interacciones, modelos lineales generalizados, conteos, sobredispersión y validación cruzada. Otras amplían la causalidad: variables omitidas, criterio de la puerta trasera, colisionadores, experimentos aleatorizados y naturales, diferencias en diferencias, variables instrumentales, regresión discontinua, puntuaciones de propensión, análisis de sensibilidad y la distinción final entre estimandos causales y predicción.

El diagrama siguiente resume cómo se apoyan las grandes ideas. Las flechas se leen como «ayuda a entender a».

```mermaid
flowchart TD
  MC[Mínimos cuadrados] --> RES[Residuos y supuestos]
  MC --> GLM[Logística, Poisson y GLM]
  RES --> REG[Regularización y validación cruzada]
  GLM --> REG
  REG --> VE[Validación externa]
  MC --> CONF[Confusores y variables omitidas]
  CONF --> DAG[DAG causales y puerta trasera]
  DAG --> CF[Contrafactuales]
  CF --> EXP[Experimentos aleatorizados]
  DAG --> COL[Colisionadores y selección]
  EXP --> NAT[Experimentos naturales]
  NAT --> DID[Diferencias en diferencias]
  NAT --> IV[Variables instrumentales]
  NAT --> RD[Regresión discontinua]
  DAG --> PS[Propensity scores]
  PS --> SEN[Análisis de sensibilidad]
  IV --> EST[Estimandos frente a predicción]
  VE --> EST
  SEN --> EST
```

La columna de la izquierda es el camino de la predicción. Allí se aprende a ajustar, a revisar y a validar. La columna de la derecha es el camino de la explicación causal. Allí se aprende a dibujar hipótesis, a decidir qué ajustar y a buscar variaciones que sean casi como un experimento. Los dos caminos se encuentran al final, en la clase que contrasta lo que se quiere predecir con lo que se quiere estimar como efecto.

La primera figura muestra la regresión lineal más pequeña posible: cinco puntos, una recta y los segmentos que miden lo que la recta no consigue explicar. Es el objeto con el que empieza todo el bloque.

![Recta de mínimos cuadrados con cinco puntos y los residuos marcados como segmentos verticales](../../assets/diagrams/B25/02-minimos-cuadrados-residuos.svg)

En la figura, los puntos naranjas son datos y la recta azul es la predicción. Cada segmento rojo es un residuo, la diferencia entre lo observado y lo predicho. Mínimos cuadrados elige la recta que hace mínima la suma de esos residuos elevados al cuadrado. Observa que unos residuos son positivos y otros negativos, y que se compensan: su suma es exactamente cero.

La segunda figura es el mapa de las tres estructuras causales básicas. Son los ladrillos con los que se construye cualquier diagrama más complicado.

![Tres diagramas causales: confusor, mediador y colisionador, con la regla de qué ajustar en cada uno](../../assets/diagrams/B25/01-tres-estructuras-causales.svg)

En el primer panel, una causa común Z abre un camino falso entre X e Y, y ajustar por Z lo cierra. En el segundo, una variable intermedia M transmite el efecto, y ajustar por ella tapa parte de lo que queremos medir. En el tercero, un efecto común C recibe flechas de X y de Y, y condicionar por él crea una asociación que no existía. Lo contraintuitivo es que las reglas son opuestas: en un caso se ajusta, en otro no. Aprender a decidir cuál es cuál es el corazón de la segunda mitad del bloque.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B25-C01 — Regresión lineal](B25-C01.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C03 — Logística](B25-C03.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C05 — Poisson](B25-C05.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C07 — Regularización](B25-C07.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C09 — Residuos](B25-C09.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C11 — Confusores](B25-C11.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C13 — DAG causales](B25-C13.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C15 — Contrafactuales](B25-C15.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C17 — Experimentos](B25-C17.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C19 — Validación externa](B25-C19.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C21 — Mínimos cuadrados y proyecciones](B25-C21.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C22 — Supuestos de regresión lineal](B25-C22.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C23 — Heterocedasticidad y errores robustos](B25-C23.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C24 — Multicolinealidad](B25-C24.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C25 — Interacciones y no linealidad](B25-C25.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C26 — GLM y funciones de enlace](B25-C26.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C27 — Modelos binomiales y de conteo](B25-C27.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C28 — Sobredispersión](B25-C28.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C29 — Validación cruzada](B25-C29.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C30 — Variables omitidas](B25-C30.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C31 — Criterio backdoor](B25-C31.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C32 — Selección y colisionadores](B25-C32.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C33 — Experimentos aleatorizados](B25-C33.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C34 — Experimentos naturales](B25-C34.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C35 — Diferencias en diferencias](B25-C35.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C36 — Variables instrumentales](B25-C36.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C37 — Regresión discontinua](B25-C37.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C38 — Propensity scores y límites](B25-C38.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C39 — Análisis de sensibilidad a confusión](B25-C39.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
| [B25-C40 — Estimandos causales frente a predicción](B25-C40.md) | 📝 ficha (por desarrollar) | B04, B21, B23 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Todas las clases de este bloque son fichas por desarrollar: el temario está revisado, pero la redacción de cada clase está pendiente, y ninguna se considera completa sin una revisión humana independiente. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta.

### B25-C01 — Regresión lineal

La pregunta es cómo resumir con una recta la relación entre una variable explicativa y una respuesta. La idea central es que, entre todas las rectas posibles, se elige la que deja los errores de predicción más pequeños en conjunto, medidos como suma de cuadrados. La recta tiene dos números: una ordenada, que es la predicción cuando X vale cero, y una pendiente, que dice cuánto cambia la predicción por cada unidad más de X.

Un ejemplo breve: con las horas de estudio X = 1, 2, 3, 4, 5 y las notas Y = 2, 4, 5, 4, 5, de juguete, la recta resultante es ŷ = 2,2 + 0,6 x. Cada hora extra se asocia con 0,6 puntos más de nota, en esta muestra. La palabra «asocia» es deliberada: la recta describe, no explica.

Lo que más cuesta es resistirse a leer la pendiente como una causa. También cuesta recordar que la recta solo vale dentro del rango de los datos. Esta clase abre el bloque y conecta con Mínimos cuadrados y proyecciones, que la mira con álgebra lineal, y con Residuos, que revisa si la recta se comporta bien.

### B25-C03 — Logística

Responde a cómo modelar una respuesta que solo puede ser sí o no, como «se recuperó» o «no se recuperó». Una recta no sirve, porque podría predecir probabilidades menores que cero o mayores que uno. La regresión logística modela el logaritmo de las razones de probabilidades, llamado logit, como una función lineal de X. Después se deshace el logaritmo para volver a una probabilidad entre cero y uno.

Un ejemplo breve: si una probabilidad es 0,3, sus razones de probabilidades son 0,3 entre 0,7, o sea unos 0,43. Si la probabilidad pasa a 0,5, esas razones valen 1. El coeficiente de la regresión es el cambio en el logaritmo de esas razones, y su exponencial es la razón de razones, llamada odds ratio.

Cuesta porque el coeficiente no vive en la escala de la probabilidad. Una misma subida del logit produce cambios distintos en la probabilidad según el punto de partida. Conecta con Poisson y con GLM y funciones de enlace, que generalizan la idea, y con Modelos binomiales y de conteo.

### B25-C05 — Poisson

La pregunta es cómo modelar un conteo: número de llamadas por hora, de accidentes por mes, de casos por población. La distribución de Poisson describe conteos de eventos que ocurren de forma independiente a una tasa media. La regresión de Poisson hace que esa tasa dependa de las variables explicativas, y lo hace a través del logaritmo, para que la tasa siempre sea positiva.

Un ejemplo breve: si hay 45 eventos en 1.500 personas-año en un grupo y 30 en 2.000 personas-año en otro, las tasas son 0,03 y 0,015, y la razón de tasas es 2. Con la regresión de Poisson, ese 2 aparece como el exponencial de un coeficiente, y el tiempo de exposición entra como un desplazamiento fijo.

Lo difícil es aceptar que el modelo supone que la media y la varianza son iguales, algo que en datos reales rara vez se cumple del todo. Esa tensión se retoma en Sobredispersión. Se apoya en la distribución de Poisson de bloques anteriores y conecta con GLM y funciones de enlace.

### B25-C07 — Regularización

La pregunta es qué hacer cuando un modelo tiene tantas piezas que se aprende hasta el ruido de los datos de entrenamiento. La regularización añade un precio por tener coeficientes grandes. Con la penalización de la suma de cuadrados, llamada de cresta o ridge, los coeficientes se encogen hacia cero. Con la penalización de valores absolutos, llamada lasso, algunos coeficientes llegan a valer exactamente cero y el modelo se simplifica solo.

Un ejemplo breve: con los cinco datos de la primera clase, la pendiente de mínimos cuadrados es 0,6. Con una penalización de cresta de tamaño 2, la pendiente baja a 0,5, y con una de tamaño 10 baja a 0,3. Se acepta algo de sesgo a cambio de menos variabilidad.

Cuesta entender que un estimador a propósito sesgado pueda predecir mejor, y elegir la fuerza de la penalización. Esa elección se hace con validación cruzada. Conecta con Validación cruzada, con Multicolinealidad y con Validación externa. Un recordatorio importante: un coeficiente encogido sirve para predecir, pero no es una estimación honesta de un efecto causal.

### B25-C09 — Residuos

Responde a cómo saber si un modelo se está comportando bien mirando lo que no consigue explicar. El residuo es la diferencia entre el valor observado y el predicho. La idea central es que, si el modelo es adecuado, los residuos no deberían mostrar ninguna estructura: ni curvas, ni abanicos, ni tendencias, ni valores extremos aislados.

Un ejemplo breve: en la recta de las cinco horas de estudio los residuos son −0,8, 0,6, 1,0, −0,6 y −0,2. Suman cero, y su suma de cuadrados es 2,4. Con tan pocos puntos poco se puede concluir, pero el hábito importa: antes de interpretar un coeficiente se dibujan los residuos frente a las predicciones.

Cuesta porque la gráfica se interpreta con juicio, no con una regla fija. Conecta con Supuestos de regresión lineal, con Heterocedasticidad y errores robustos y con Interacciones y no linealidad, que explican qué significan los patrones que aparecen.

### B25-C11 — Confusores

La pregunta es por qué dos variables pueden parecer relacionadas sin que una cause la otra. Un confusor es una variable que influye a la vez en la «causa» y en el «efecto», de modo que mezcla sus asociaciones. La idea central es que comparar grupos que difieren en el confusor compara cosas distintas.

Un ejemplo breve, con datos ficticios: un tratamiento se da más a los pacientes graves. Entre 100 tratados se recuperan 58 y entre 100 no tratados se recuperan 70, así que el tratamiento parece perjudicial. Pero dentro de cada nivel de gravedad, el tratado se recupera más. La gravedad confunde, y la tarea es separarla.

Lo que cuesta es notar al confusor cuando no está medido. Conecta con Variables omitidas, con DAG causales y con Criterio backdoor, que dan reglas precisas para decidir qué ajustar.

### B25-C13 — DAG causales

Responde a cómo dibujar las hipótesis causales de forma que se puedan discutir, criticar y usar. Un diagrama causal dirigido y sin ciclos, llamado DAG por sus siglas en inglés, es un conjunto de nodos que son variables y de flechas que significan «influye directamente en». La idea central es que el dibujo obliga a declarar qué se supone, incluidas las flechas que se suponen ausentes.

Un ejemplo breve: el riesgo de enfermar depende de la edad, y la edad también influye en si alguien toma cierto medicamento. El dibujo con edad hacia medicamento y edad hacia enfermedad muestra de inmediato por qué comparar tomadores con no tomadores es engañoso.

Cuesta aceptar que el diagrama no sale de los datos: lo aporta quien conoce el problema. Conecta con Confusores, con Criterio backdoor y con Selección y colisionadores. Es la herramienta que da nombre a las tres estructuras de la segunda figura de este documento.

### B25-C15 — Contrafactuales

La pregunta es qué significa exactamente «el efecto de un tratamiento sobre una persona». La respuesta es una comparación entre dos mundos: el resultado que tendría la persona si recibe el tratamiento y el que tendría si no lo recibe. Se llaman resultados potenciales, y a los que no ocurrieron, contrafactuales.

Un ejemplo breve: para una persona concreta solo vemos uno de los dos resultados. Si tomó el medicamento, no sabemos qué le habría pasado sin él. A eso se le llama problema fundamental de la inferencia causal. No se resuelve con más datos de esa persona, sino con supuestos o con diseños que comparen grupos.

Cuesta porque obliga a pensar en lo que no se observa. Conecta con Experimentos, que lo resuelve mediante el azar, y con Estimandos causales frente a predicción, donde se precisan efectos como el medio sobre una población o sobre los tratados.

### B25-C17 — Experimentos

Responde a por qué un experimento bien hecho es el mejor camino hacia una causa. La idea central es que, si el tratamiento se asigna por azar, los grupos tratado y no tratado son comparables en todo lo demás, medido o no, salvo por el propio azar. La asignación aleatoria rompe las flechas que llegan al tratamiento.

Un ejemplo breve: en una simulación con 4.000 unidades y un efecto verdadero de 1,0, la diferencia de medias entre los dos grupos aleatorizados sale cerca de 0,96. Cuando la asignación depende de una característica oculta, la misma diferencia se infla hasta 3,46.

Cuesta recordar que aleatorizar no es una varita mágica: hay incumplimiento, abandono y límites éticos. Esta clase da el panorama general, y Experimentos aleatorizados la profundiza. Conecta con Contrafactuales y con Experimentos naturales.

### B25-C19 — Validación externa

La pregunta es si un modelo seguirá funcionando fuera de los datos con que se construyó. Validar de forma interna significa reservar parte de los datos para probar. Validar de forma externa significa probar en otro lugar, otro periodo u otra población. La idea central es que un buen ajuste en los datos de entrenamiento no garantiza nada fuera de ellos.

Un ejemplo breve: un modelo que predice la demanda de un servicio con datos de una ciudad puede fallar en otra con hábitos distintos. Además de la métrica de error, importa si la relación aprendida es estable en el nuevo contexto.

Cuesta porque exige datos que a menudo no existen. Conecta con Validación cruzada, que es su versión interna, con Regularización y con Estimandos causales frente a predicción: una relación causal estable suele transportarse mejor que una asociación circunstancial.

### B25-C21 — Mínimos cuadrados y proyecciones

Responde a de dónde sale la fórmula de mínimos cuadrados y por qué es una proyección. Si la respuesta es un vector y las variables explicativas generan un subespacio, la predicción es el punto de ese subespacio más cercano a la respuesta. El residuo queda perpendicular al subespacio, y de esa perpendicularidad salen las llamadas ecuaciones normales.

Un ejemplo breve: con los cinco datos de la clase de regresión lineal, la perpendicularidad significa que la suma de los residuos es cero y que los residuos no están correlacionados con X. Los dos hechos se comprueban con las cifras de la figura.

Cuesta ver la geometría si el álgebra lineal está oxidada. Conecta con Regresión lineal, con Multicolinealidad, porque una matriz casi singular hace inestable la solución, y con Validación cruzada, donde la proyección permite atajos de cálculo. Retoma la clase de proyecciones de Álgebra lineal.

### B25-C22 — Supuestos de regresión lineal

La pregunta es qué hay que creer para que una regresión lineal dé resultados fiables. Los supuestos se agrupan según para qué se necesitan. Para que los coeficientes no tengan sesgo se necesita, sobre todo, que lo omitido no esté relacionado con las variables incluidas. Para que los errores estándar sean correctos se necesita que los errores tengan la misma varianza y sean independientes entre sí.

Un ejemplo breve: si las observaciones son mediciones repetidas de las mismas personas, no son independientes, y el error estándar de un modelo ingenuo resulta demasiado optimista. Hay que modelar esa dependencia o ajustar el cálculo.

Cuesta distinguir qué supuesto sostiene qué resultado, y creer que «normalidad» es el más importante cuando casi siempre lo es menos. Conecta con Residuos, para revisarlos, y con Heterocedasticidad y errores robustos y con Variables omitidas.

### B25-C23 — Heterocedasticidad y errores robustos

Responde a qué pasa cuando la dispersión de los errores no es la misma en todos los niveles de X. Heterocedasticidad es esa varianza cambiante. La idea central es que los coeficientes pueden seguir siendo razonables, pero los errores estándar habituales dejan de serlo, y con ellos los intervalos y los valores p.

Un ejemplo breve: al explicar el gasto con el ingreso, los hogares de ingresos altos suelen variar mucho más que los de ingresos bajos. Los residuos dibujan un abanico. Una salida habitual son los errores estándar robustos, que se calculan sin suponer varianza constante.

Cuesta recordar que lo robusto arregla la incertidumbre, no un sesgo. Conecta con Residuos, con Supuestos de regresión lineal y con Inferencia frecuentista de B23, donde se definió el error estándar.

### B25-C24 — Multicolinealidad

La pregunta es qué ocurre cuando dos variables explicativas se parecen tanto que el modelo no puede separar sus efectos. La idea central es que la predicción global puede seguir siendo buena mientras cada coeficiente individual se vuelve inestable y con intervalos enormes. El modelo sabe que el par ayuda, pero no a quién atribuirlo.

Un ejemplo breve: al explicar el peso con la talla medida en centímetros y también en pulgadas, la información es la misma, y la matriz de datos pierde rango. Con variables casi iguales, no del todo, aparecen coeficientes enormes y de signo opuesto que se compensan entre sí.

Cuesta distinguir un problema de precisión de un problema de sesgo: la multicolinealidad no sesga, ensancha. Conecta con Regularización, que la amortigua, con Mínimos cuadrados y proyecciones y con el rango de matrices de Álgebra lineal.

### B25-C25 — Interacciones y no linealidad

Responde a qué hacer cuando el efecto de una variable depende de otra, o cuando la relación no es una recta. Una interacción es un término que multiplica dos variables y permite que la pendiente de una cambie según el valor de la otra. La no linealidad se captura con potencias, con tramos o con transformaciones como el logaritmo.

Un ejemplo breve: el efecto de una dosis puede ser mayor en un grupo que en otro. Sin el término de interacción, el modelo promedia los dos efectos y no describe a ninguno. Un modelo sigue siendo «lineal» si lo es en los coeficientes, aunque incluya un cuadrado de X.

Cuesta interpretar los coeficientes cuando hay interacción, porque el coeficiente principal ya no es «el efecto» sino el efecto cuando la otra variable vale cero. Conecta con Residuos, donde se detectan las curvas, y con GLM y funciones de enlace.

### B25-C26 — GLM y funciones de enlace

La pregunta es cómo reunir en un solo marco la regresión lineal, la logística y la de Poisson. Un modelo lineal generalizado tiene tres piezas. La primera es una distribución para la respuesta, como la normal, la binomial o la de Poisson. La segunda es un predictor lineal, es decir, una combinación de las variables. La tercera es una función de enlace, que conecta el predictor lineal con la media de la respuesta.

Un ejemplo breve: en la logística el enlace es el logit, y en la de Poisson es el logaritmo. En la regresión lineal, el enlace es la identidad, o sea que no hace nada. Cambiar de problema es cambiar de distribución y de enlace, no de filosofía.

Cuesta porque el coeficiente vive en la escala del enlace, no en la de la respuesta. Retoma Logística y Poisson y abre Modelos binomiales y de conteo y Sobredispersión.

### B25-C27 — Modelos binomiales y de conteo

Responde a cómo modelar respuestas que son aciertos de un total conocido, o conteos sin tope claro. Una respuesta binomial cuenta éxitos en un número fijo de intentos, como curados entre pacientes tratados. Un conteo de Poisson no tiene tope, como llamadas en una hora. Si hay exposición distinta, como más personas-año en un grupo, se incluye en el modelo.

Un ejemplo breve: dos hospitales registran 12 y 30 casos, pero atienden a poblaciones de tamaño distinto. Comparar los conteos crudos engaña, y la comparación honesta es por tasa. Con el logaritmo de la población como desplazamiento, el modelo compara tasas.

Cuesta elegir entre la binomial y la de Poisson cuando los casos son raros. Conecta con Logística, Poisson y GLM, y con las distribuciones de bloques de probabilidad previos.

### B25-C28 — Sobredispersión

La pregunta es qué pasa cuando los conteos varían más de lo que permite el modelo de Poisson. La distribución de Poisson impone que la varianza iguale a la media. En datos reales, la varianza suele ser mayor, y a ese exceso se le llama sobredispersión. Si se ignora, los errores estándar quedan demasiado pequeños y se declaran significativos efectos que no lo son.

Un ejemplo breve: si el promedio de visitas por paciente es 2 y la varianza observada es 6, el modelo de Poisson subestima la incertidumbre. Dos salidas conocidas son el modelo binomial negativo y el uso de errores estándar robustos.

Cuesta detectarla sin un diagnóstico explícito. Conecta con Poisson, con Modelos binomiales y de conteo y con Heterocedasticidad y errores robustos.

### B25-C29 — Validación cruzada

Responde a cómo estimar el error de un modelo en datos nuevos usando solo los datos que se tienen. La idea es repartir los datos en k partes, ajustar con k menos una, probar en la restante y repetir rotando. El promedio de los errores de prueba es una estimación más honesta que el error en los datos de entrenamiento.

Un ejemplo breve: con los cinco datos de la primera clase, dejando fuera cada punto por turno, el error cuadrático medio de la recta resulta 1,46, y el del modelo que solo predice la media resulta 1,88. La recta gana, aunque con cinco puntos la ventaja es débil.

Cuesta recordar que todo el preprocesado debe hacerse dentro de cada partición, o se filtra información del conjunto de prueba. Conecta con Regularización, para elegir la penalización, y con Validación externa.

### B25-C30 — Variables omitidas

La pregunta es cuánto se equivoca un coeficiente cuando falta en el modelo una variable que importa. Si la variable omitida influye en la respuesta y está relacionada con la explicativa, el coeficiente de esta recoge parte del efecto de la que falta. A ese error se le llama sesgo por variable omitida.

Un ejemplo breve, simulado: la causa común Z tiene efecto 3 sobre Y, el efecto verdadero de X es 2, y X depende de Z. Sin Z en el modelo, la pendiente sale 3,39. Con Z, sale 2,00 para X y 2,99 para Z. La teoría predice 3,38, y la simulación acierta.

Cuesta porque la variable omitida, por definición, no se ve. Conecta con Confusores, con Criterio backdoor y con Análisis de sensibilidad a confusión.

### B25-C31 — Criterio backdoor

Responde a cómo decidir, mirando un diagrama, qué conjunto de variables hay que ajustar para identificar un efecto. Un camino por la puerta trasera es un camino que va de X a Y empezando con una flecha que entra en X. El criterio dice que un conjunto de variables basta si bloquea todos esos caminos y no incluye descendientes de X.

Un ejemplo breve: en el diagrama de confusor, el camino de X a Y por Z entra por la espalda de X, y ajustar por Z lo bloquea. Si el diagrama tiene además un mediador, no se ajusta por él, porque pertenece al camino causal que se quiere medir.

Cuesta aplicar la regla en diagramas grandes, y recordar que solo sirve si el diagrama es correcto. Conecta con DAG causales, Confusores y Selección y colisionadores.

### B25-C32 — Selección y colisionadores

La pregunta es cómo un ajuste mal pensado puede fabricar relaciones donde no las había. Un colisionador es una variable que recibe flechas de dos o más causas. Condicionar por él, o seleccionar la muestra según su valor, crea una asociación entre las causas aunque fueran independientes.

Un ejemplo breve, simulado: X e Y son independientes, y C es su suma más ruido. Sin tocar C, la pendiente de Y sobre X es 0,01. Al incluir C, la pendiente de X pasa a −0,50. Y quedándose solo con los casos en que C supera 1, la pendiente sale −0,32.

Cuesta porque la intuición dice que más variables siempre es mejor. Conecta con DAG causales, Criterio backdoor y Experimentos naturales, donde la selección también acecha.

### B25-C33 — Experimentos aleatorizados

Responde a cómo se diseña y se analiza un experimento con asignación al azar. Se define quién puede recibir el tratamiento, se asigna por azar, se mide el desenlace y se compara. Se estudian el tamaño de muestra, la estratificación, el incumplimiento y la diferencia entre analizar según lo asignado o según lo recibido.

Un ejemplo breve: si a la mitad de los usuarios de una aplicación se les enseña una función nueva elegida al azar, la diferencia de medias estima el efecto promedio. Su incertidumbre se cuantifica con los intervalos de B23.

Cuesta aceptar que analizar según lo asignado puede subestimar el efecto del tratamiento recibido. Conecta con Experimentos, con Variables instrumentales, que usa la asignación como instrumento, y con Estimandos causales frente a predicción.

### B25-C34 — Experimentos naturales

La pregunta es qué hacer cuando no se puede aleatorizar pero el mundo hizo algo parecido. Un experimento natural es una situación en que una regla, un accidente o una política asigna la exposición de un modo que se parece al azar. La idea central es que hay que argumentar por qué esa asignación es casi aleatoria, y cuándo no lo es.

Un ejemplo breve de método: si una norma se aplica a una región y no a la vecina por razones ajenas al desenlace, comparar ambas se parece a comparar grupos de un experimento. Un caso clásico es el estudio de John Snow sobre el cólera en Londres, cuyos detalles deben verificarse en fuente primaria.

Cuesta porque el argumento de casi-aleatoriedad es de contexto, no matemático. Conecta con Diferencias en diferencias, Variables instrumentales y Regresión discontinua, que son tres maneras de explotar esa variación.

### B25-C35 — Diferencias en diferencias

Responde a cómo estimar el efecto de una intervención comparando el cambio de un grupo tratado con el cambio de uno no tratado. La idea central es restar dos veces. Primero se resta el antes del después en cada grupo, y luego se restan esos dos cambios. Así se elimina la diferencia fija entre grupos y la tendencia común del tiempo.

Un ejemplo breve: el grupo tratado pasa de 10 a 14 y el de control de 9 a 11. El cambio del tratado es 4, el del control es 2, y la diferencia en diferencias es 2. Ese 2 se atribuye a la intervención si, sin ella, ambos grupos habrían evolucionado en paralelo.

Cuesta porque el supuesto de tendencias paralelas no se puede probar, solo defender con datos de periodos previos. Conecta con Experimentos naturales y con Variables omitidas.

### B25-C36 — Variables instrumentales

La pregunta es cómo estimar un efecto cuando hay un confusor que no se mide. Un instrumento es una variable que empuja a X, no influye en Y salvo a través de X y no comparte causas ocultas con Y. Con él se usa solo la parte de la variación de X que viene del instrumento, que está libre de confusión.

Un ejemplo breve, simulado: con un confusor oculto, la pendiente ingenua de Y sobre X sale 1,76, cuando el efecto verdadero es 1,0. El estimador con instrumento, cociente entre la covarianza del instrumento con Y y con X, sale 0,99.

Cuesta porque las condiciones del instrumento no se verifican por completo con los datos y un instrumento débil da resultados muy inestables. Conecta con Experimentos aleatorizados, con Experimentos naturales y con Análisis de sensibilidad.

### B25-C37 — Regresión discontinua

Responde a cómo aprovechar un umbral que decide quién recibe un tratamiento. Si una beca se da a quien saca al menos cierta nota, quienes quedan justo por encima y justo por debajo del corte son muy parecidos entre sí. La diferencia entre ambos lados del umbral se atribuye al tratamiento.

Un ejemplo breve: se ajusta una recta a cada lado del corte y se mide el salto en el punto del umbral. El método da un efecto local, válido para quienes están cerca del corte, no para toda la población. El método se atribuye a Thistlethwaite y Campbell, 1960, con detalle por verificar en fuente primaria.

Cuesta elegir la ventana alrededor del corte, y detectar si las personas manipulan su nota para cruzarlo. Conecta con Experimentos naturales, Diferencias en diferencias y Estimandos causales frente a predicción.

### B25-C38 — Propensity scores y límites

La pregunta es cómo comparar tratados y no tratados cuando se parecen en muchas características a la vez. La puntuación de propensión es la probabilidad de recibir el tratamiento dados los rasgos de cada persona. Se comparan personas con puntuaciones parecidas, ya sea emparejando, estratificando o ponderando.

Un ejemplo breve: si dos personas tienen la misma probabilidad estimada de recibir el tratamiento y una lo recibió y la otra no, se parecen en lo medido, y su diferencia se usa como comparación. Lo importante son los límites: solo equilibra lo que se mide, y no arregla un confusor oculto.

Cuesta aceptar que una técnica sofisticada no resuelve un problema de identificación. Conecta con Confusores, con Criterio backdoor y con Análisis de sensibilidad a confusión.

### B25-C39 — Análisis de sensibilidad a confusión

Responde a cuánto tendría que pesar un confusor no medido para borrar o invertir un resultado. En vez de afirmar que no existe, se pregunta qué fuerza necesitaría. La idea central es convertir un supuesto indemostrable en una cifra discutible.

Un ejemplo breve: si un estudio observacional muestra un riesgo relativo de 2, se puede preguntar qué asociación mínima debería tener un confusor oculto con el tratamiento y con el desenlace para explicar todo ese 2. Cuanto más grande deba ser, más robusto es el hallazgo.

Cuesta porque no da una respuesta de sí o no, sino una escala de plausibilidad. Conecta con Variables omitidas, Propensity scores y Estimandos causales frente a predicción.

### B25-C40 — Estimandos causales frente a predicción

La pregunta final es qué quiere saber realmente quien hace la pregunta. Un estimando es la cantidad que se desea conocer, definida antes de elegir el método. Puede ser una predicción, como «¿cuál será el desenlace de esta persona?», o un efecto causal, como «¿cuánto cambiaría el desenlace si interviniéramos?». Cada uno pide un diseño distinto.

Un ejemplo breve: un modelo que predice quién abandonará un servicio puede usar casi cualquier señal correlacionada. Un modelo para decidir a quién ofrecerle un incentivo necesita saber a quién cambia el incentivo, y eso es causal. Mezclar las dos preguntas lleva a decisiones equivocadas aunque el ajuste sea excelente.

Cuesta separar las dos lecturas del mismo coeficiente. Cierra el bloque y conecta con Contrafactuales, Validación externa y con todos los métodos de identificación vistos.
## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las treinta clases. Conviene entenderlas bien, porque una vez que las tienes cada clase nueva es una variación sobre ellas.

### Tres preguntas distintas con la misma recta

Un modelo de regresión puede responder tres clases de preguntas, y casi todos los malentendidos nacen de mezclarlas. La primera es predictiva: dado lo que sé de una persona, ¿qué valor esperaría de Y? La segunda es descriptiva: ¿cómo se relacionan X e Y en esta población? La tercera es causal: si cambiara X, ¿cuánto cambiaría Y?

Las tres pueden usar exactamente la misma recta y dar la misma pendiente. Lo que cambia es lo que hace falta creer. Para predecir basta con que el futuro se parezca al pasado en el aspecto que importa. Para describir basta con medir bien. Para afirmar una causa hace falta, además, un argumento sobre por qué la comparación entre quienes tienen distinto X es justa.

Piensa en un termómetro y un termostato. El termómetro predice y describe: dice qué temperatura hay. El termostato interviene: cambia la temperatura. Saber que dos variables van juntas es útil como termómetro, pero no autoriza a girar la perilla. El límite de la analogía es que en estadística rara vez conocemos de antemano cuál es la perilla; descubrirla es el trabajo.

### Qué mide la pendiente

La pendiente de una regresión simple es la covarianza entre X e Y dividida por la varianza de X. En palabras, cuánto se mueven juntas las dos variables, medido en unidades de X. Si X se mide en horas y Y en puntos de nota, la pendiente se mide en puntos por hora.

En una regresión múltiple, cada coeficiente se lee «manteniendo las demás variables del modelo constantes». Esa frase es un arma de doble filo. Matemáticamente es exacta: el coeficiente compara observaciones que coinciden en las otras variables incluidas. Pero no garantiza que en el mundo real se pueda cambiar una variable sin que se muevan las demás. Un coeficiente describe una comparación estadística, no una intervención.

Un detalle de unidades que ayuda: si multiplicas X por mil, la pendiente se divide entre mil, y el ajuste no cambia. Por eso comparar coeficientes de variables con unidades distintas exige cuidado. Estandarizar, es decir, restar la media y dividir por la desviación, da pendientes en «desviaciones de Y por desviación de X», que sí se pueden comparar con cierta prudencia.

### Residuos: lo que el modelo no explica

El residuo de cada observación es lo observado menos lo predicho. Es la parte de los datos que el modelo deja sin explicar, y por eso es el mejor lugar para encontrar sus fallos. Si el modelo captó toda la estructura, lo que queda parece ruido sin forma.

Cada patrón visible tiene un significado. Una curva al graficar residuos frente a predicciones sugiere una relación no lineal que el modelo no recogió. Un abanico, con la dispersión creciendo, sugiere varianza no constante. Un residuo enorme y aislado sugiere un dato atípico o un error de captura, y obliga a decidir qué hacer con él sin esconderlo.

Un consejo práctico: nunca elimines un dato atípico solo porque empeora el ajuste. Primero averigua por qué es atípico. Puede ser un error de medición, y entonces se corrige o se documenta. Puede ser un caso real e importante, y entonces es información sobre los límites del modelo.

### Sesgo y varianza: el precio de la flexibilidad

Un modelo muy rígido, como una recta para algo curvo, se equivoca siempre del mismo modo: tiene sesgo. Un modelo muy flexible, con muchísimos coeficientes, se pega a los datos de entrenamiento y cambia mucho si cambian un poco los datos: tiene varianza. Entre ambos extremos hay un punto intermedio que predice mejor en datos nuevos.

La regularización mueve ese punto de forma controlada. La penalización de cresta suma al criterio un término proporcional a la suma de los cuadrados de los coeficientes. En el caso más simple, con una sola variable centrada, la pendiente penalizada es la covarianza dividida por la varianza más el parámetro de penalización, así que crece el denominador y la pendiente se encoge. Con una penalización mayor se encoge más.

La analogía es afinar un instrumento: si aprietas demasiado, pierdes riqueza; si aflojas demasiado, desafina. El límite es que en estadística no hay una afinación universal. La fuerza adecuada depende de los datos y se elige con validación cruzada, nunca con los mismos datos que sirvieron para ajustar.

### Logit, enlace y escala

Las probabilidades viven entre cero y uno, y una recta no lo respeta. La solución es modelar una transformación que sí abarque toda la recta real. Las razones de probabilidades, o odds, son p entre uno menos p. Su logaritmo, el logit, puede tomar cualquier valor. El modelo logístico supone que ese logit es una función lineal de las variables explicativas.

Esto tiene una consecuencia que desconcierta a quien llega de la regresión lineal. Un coeficiente no es un cambio en la probabilidad. Es un cambio en el logit. Su exponencial es una razón de razones de probabilidades, llamada odds ratio. Y el cambio en la probabilidad que produce depende de dónde se parte. Con logit −2, la probabilidad es 0,12; con logit 0, es 0,50; con logit 1, es 0,73; con logit 2, es 0,88. Un mismo paso de una unidad de logit mueve la probabilidad poco en los extremos y mucho en el centro.

Lo mismo ocurre en Poisson con el logaritmo de la tasa: el exponencial de un coeficiente es una razón de tasas. Todos estos modelos son casos del mismo esquema: una distribución para la respuesta, un predictor lineal y un enlace que los conecta.

### Confusores, mediadores y colisionadores

Una relación entre X e Y puede viajar por varios caminos en un diagrama. Hay que distinguir tres tipos de nodos por los que pasa un camino, que son los de la primera figura del bloque.

El confusor es una causa común: Z hacia X y Z hacia Y. Deja abierto un camino que no es causal. Se cierra ajustando por Z, es decir, comparando personas con el mismo valor de Z. El mediador es un paso intermedio: X hacia M hacia Y. Es parte del efecto que se quiere medir, y ajustar por él lo quita. El colisionador es un efecto común: X hacia C y Y hacia C. Deja cerrado un camino, y condicionar por C lo abre.

Una forma de recordarlo con una imagen: piensa en caminos con una compuerta. En el confusor y el mediador la compuerta está abierta por defecto, y ajustar la cierra. En el colisionador la compuerta está cerrada por defecto, y ajustar la abre. Esta regla explica por qué «controlar por todo lo que se pueda» es una mala receta. Hay variables que conviene dejar fuera.

### Resultados potenciales y el problema fundamental

Para una persona imaginamos dos números: el resultado si recibe el tratamiento y el resultado si no lo recibe. El efecto individual es la diferencia entre ambos. El problema es que solo uno de los dos ocurre. El otro es un contrafactual, y no se observa nunca.

Por eso el efecto individual no se puede conocer directamente. Lo que sí se puede estimar, bajo supuestos, es un promedio de efectos sobre un grupo. La comparación de promedios entre tratados y no tratados estima ese efecto solo si los grupos se parecían de antemano. En un experimento aleatorizado, el azar garantiza ese parecido en promedio. En datos observacionales hay que argumentarlo.

La idea de «intercambiabilidad» resume lo anterior: los grupos serían intercambiables si, habiendo recibido el mismo tratamiento, tendrían los mismos resultados. Cuando no lo son, la diferencia de medias mezcla el efecto con la diferencia previa entre los grupos. Descomponer esa mezcla es, en el fondo, el trabajo de todos los métodos de la segunda mitad del bloque.

### Identificación frente a estimación

La estimación pregunta cuánto vale un número y con qué precisión. La identificación pregunta algo previo: si, con datos infinitos y sin ruido, ese número quedaría determinado por lo que observamos. Un efecto no identificado no se recupera ni con un millón de datos, porque el problema no es de cantidad sino de estructura.

Un ejemplo sencillo: con un confusor oculto, la pendiente ingenua converge a un valor equivocado. Más datos solo hacen que ese valor equivocado se estime con más precisión, lo cual es peor: da una falsa sensación de certeza. Para identificar hace falta algo más, que puede ser aleatorización, un conjunto de ajuste suficiente, un instrumento, un umbral o un cambio de política con grupo de comparación.

Cada método responde a la misma pregunta con una promesa distinta. La aleatorización promete que los grupos son comparables. El ajuste por puerta trasera promete que no queda ningún confusor sin medir. Las variables instrumentales prometen que el instrumento no tiene otra vía hacia Y. La diferencia en diferencias promete tendencias paralelas. La regresión discontinua promete que cerca del corte la asignación es casi azarosa. Ninguna promesa se puede verificar del todo, y ahí entra el análisis de sensibilidad.

### Predecir bien no es explicar

Un modelo predictivo se juzga por su error en datos nuevos. Un modelo causal se juzga por la plausibilidad de sus supuestos de identificación. Son criterios distintos, y un modelo puede sobresalir en uno y fracasar en el otro.

Un ejemplo ilustra la brecha. Para predecir si un paciente ingresará en un hospital, sirve cualquier señal correlacionada, incluso una consecuencia de la enfermedad. Para decidir si un tratamiento reduce los ingresos, esa misma señal sería una variable intermedia o un colisionador, y ajustarla dañaría la estimación. Un mismo conjunto de variables es una bendición para una pregunta y una trampa para la otra.

Por eso, antes de elegir variables, hay que decidir el estimando. Si no sabes qué número quieres, ningún algoritmo te dirá qué ajustar.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Los datos son ficticios o simulados con semilla fija, y sirven para ilustrar métodos, no para sacar conclusiones sobre el mundo real. Sigue cada paso con lápiz y papel cuando se pueda y compara al final.

### Ejemplo 1: la recta de mínimos cuadrados a mano

Tenemos cinco estudiantes ficticios. Las horas de estudio son X = 1, 2, 3, 4, 5 y las notas son Y = 2, 4, 5, 4, 5. Queremos la recta que mejor resume la relación.

Paso 1: las medias. La media de X es 3 y la media de Y es 4. Paso 2: los productos de desviaciones. Sumando (x menos 3) por (y menos 4) para los cinco puntos se obtiene 6. Paso 3: la suma de cuadrados de las desviaciones de X es 10. Paso 4: la pendiente es 6 entre 10, o sea 0,6. Paso 5: la ordenada es la media de Y menos la pendiente por la media de X, es decir 4 menos 1,8, que da 2,2.

La recta es ŷ = 2,2 + 0,6 x. Las predicciones son 2,8, 3,4, 4,0, 4,6 y 5,2, y los residuos son −0,8, 0,6, 1,0, −0,6 y −0,2. Suman cero, como debe ocurrir, y la suma de sus cuadrados es 2,4. La suma de cuadrados total de Y respecto a su media es 6, así que el coeficiente de determinación R² es 1 menos 2,4 entre 6, es decir 0,6. Dicho en lenguaje llano: la recta explica el sesenta por ciento de la variación de las notas en esta muestra.

```python
x = [1, 2, 3, 4, 5]; y = [2, 4, 5, 4, 5]
mx, my = sum(x)/5, sum(y)/5
b = sum((a-mx)*(c-my) for a, c in zip(x, y)) / sum((a-mx)**2 for a in x)
a = my - b*mx
res = [c-(a+b*d) for d, c in zip(x, y)]
print(round(b, 2), round(a, 2), round(sum(r*r for r in res), 2))  # 0.6 2.2 2.4
```

Una advertencia honesta: con cinco datos, la incertidumbre de esa pendiente es enorme. El ejemplo sirve para ver el método, no para afirmar que una hora más de estudio sube 0,6 puntos la nota de nadie.

### Ejemplo 2: una paradoja de Simpson con confusor

Un tratamiento ficticio se da más a los pacientes graves. Entre los 100 tratados, 20 eran leves y 80 graves. Entre los 100 no tratados, 80 eran leves y 20 graves. Se recuperaron 18 de los 20 tratados leves, 40 de los 80 tratados graves, 64 de los 80 no tratados leves y 6 de los 20 no tratados graves.

Mirando solo los totales, se recuperaron 58 de 100 tratados y 70 de 100 no tratados. El tratamiento parece perjudicial: 58 por ciento frente a 70 por ciento. Pero dentro de cada grupo de gravedad la imagen se invierte. Entre los leves, el 90 por ciento de los tratados se recupera y el 80 por ciento de los no tratados. Entre los graves, el 50 por ciento frente al 30 por ciento.

¿Qué pasó? La gravedad es un confusor: influye en recibir tratamiento y en recuperarse. Los tratados eran, en su mayoría, graves, y los graves se recuperan menos. Para comparar justamente, se estandariza: se calcula qué pasaría si ambos grupos tuvieran la misma mezcla de gravedad, por ejemplo mitad leves y mitad graves. Con ella, la recuperación esperada con tratamiento es 0,5 por 0,9 más 0,5 por 0,5, que da 0,70. Sin tratamiento es 0,5 por 0,8 más 0,5 por 0,3, que da 0,55. La diferencia es de quince puntos porcentuales a favor del tratamiento.

Lo importante es la lógica: la conclusión correcta exige saber que la gravedad precede al tratamiento y no es consecuencia de él. Si fuera un efecto del tratamiento, ajustar por ella sería un error. El diagrama causal lo decide, no los números.

### Ejemplo 3: sesgo por variable omitida, con simulación

Simulamos 20.000 observaciones con semilla fija. La variable Z sigue una distribución normal estándar. X se genera como 1,5 veces Z más un ruido normal estándar. Y se genera como 2 veces X más 3 veces Z más ruido. El efecto causal verdadero de X sobre Y es 2, por construcción.

Si ignoramos Z y regresamos Y sobre X, la pendiente sale 3,39. Lo esperaba la teoría: el sesgo por variable omitida es el efecto de Z sobre Y, que es 3, multiplicado por la pendiente de Z sobre X dentro de lo que explica X. Aquí la covarianza entre X y Z es 1,5 y la varianza de X es 2,25 más 1 igual a 3,25, de modo que el cociente es 1,5 entre 3,25. La pendiente esperada es 2 más 3 por 1,5 entre 3,25, que da 3,38. La simulación dio 3,39: coincide.

Si incluimos Z en la regresión, los coeficientes son 2,00 para X y 2,99 para Z. Se recupera el efecto verdadero. Moraleja: el ajuste funciona cuando se mide el confusor y se incluye. Y la mala noticia: si Z no se hubiera medido, no habría forma de saber, con estos datos, que 3,39 era una cifra inflada.

### Ejemplo 4: un colisionador que fabrica una relación

Ahora X e Y son independientes por construcción: dos normales estándar sin relación. Definimos C como X más Y más ruido normal estándar. Es decir, C es un efecto común.

Regresando Y sobre X solo, la pendiente sale 0,01, esencialmente cero, que es lo correcto. Pero si incluimos C como variable de control, la pendiente de X pasa a −0,50, y la de C sale 0,50. El modelo «encuentra» una relación negativa que no existe. La razón intuitiva: si C es alto y X es bajo, entonces Y tuvo que ser alto para compensar, y así aparece una dependencia.

El mismo efecto aparece al seleccionar la muestra. Quedándonos solo con los casos en que C supera 1, que son 5.744 de 20.000, la pendiente de Y sobre X sale −0,32. Quien analiza solo a los «admitidos», a los «ingresados» o a los «publicados» corre este riesgo: el filtro es un colisionador. Se le conoce a veces como paradoja de Berkson, y su historia y su formulación original deben verificarse en fuente primaria.

### Ejemplo 5: un instrumento frente a un confusor oculto

Simulamos 40.000 observaciones. U es un confusor no medido. Z es el instrumento, independiente de U. X se genera como 0,8 veces Z más U más ruido. Y se genera como 1 por X más 2 por U más ruido. El efecto causal verdadero de X sobre Y es 1, por construcción.

La regresión ingenua de Y sobre X sale 1,76, muy lejos de 1. La teoría lo explica: 1 más 2 por la varianza de U entre la varianza de X, que es 0,64 más 1 más 1, igual a 2,64. Da 1,76 de nuevo. Con el instrumento se calcula la covarianza entre Z e Y dividida por la covarianza entre Z y X. El resultado es 0,99, muy cerca del verdadero 1.

La idea intuitiva es que Z mueve a X, pero Z no está relacionada con U ni afecta a Y por otra vía. Entonces la parte de la variación de X que viene de Z está limpia de confusión. Cuesta caro: si Z mueve poco a X, el cociente tiene un denominador diminuto y el resultado se vuelve inestable.

### Ejemplo 6: diferencias en diferencias con cuatro números

Una ciudad ficticia introduce una política en un barrio, que es el tratado, y no en otro, que es el control. Antes de la política, el promedio del desenlace es 10 en el tratado y 9 en el control. Después, es 14 en el tratado y 11 en el control.

El cambio en el tratado es 14 menos 10, o sea 4. El cambio en el control es 11 menos 9, o sea 2. La diferencia en diferencias es 4 menos 2, es decir 2. Esos 2 se atribuyen a la política si, sin ella, el tratado habría subido igual que el control. Lo que se elimina con la doble resta es la diferencia fija entre barrios, que era 1 al inicio, y la tendencia común del tiempo, que fue 2 en el control.

El resultado es válido solo con tendencias paralelas, un supuesto que no se prueba pero sí se contrasta con periodos anteriores: si los dos barrios se movían en paralelo antes, la hipótesis gana credibilidad. Si en el periodo previo ya divergían, el 2 mezcla política y tendencia propia.

### Ejemplo 7: razón de tasas y odds ratio sin confundirlas

Dos grupos ficticios. El grupo expuesto tiene 45 eventos en 1.500 personas-año y el no expuesto 30 en 2.000 personas-año. Las tasas son 0,030 y 0,015 por persona-año. La razón de tasas es 2, y su logaritmo natural es 0,693: ese sería el coeficiente de una regresión de Poisson con la exposición como única variable.

Ahora un caso binario. En un grupo expuesto, la probabilidad del evento es 0,3, y en uno no expuesto, 0,1. Las razones de probabilidades son 0,43 y 0,11. El odds ratio es 3,86, mientras que el riesgo relativo, 0,3 entre 0,1, es 3. El logaritmo del odds ratio, que sería el coeficiente de la logística, es 1,35.

Fíjate en que 3,86 y 3 no son lo mismo. Cuando el evento es raro, los dos se parecen, pero cuando es frecuente se separan. Leer un odds ratio como si fuera un riesgo relativo es un error muy común y exagera el efecto aparente.

### Ejemplo 8: validación cruzada con cinco datos

Retomamos los cinco datos del primer ejemplo. Se dejan fuera los puntos de uno en uno: se ajusta la recta con los otros cuatro y se mide el error cuadrático al predecir el punto excluido. Se compara con un modelo que predice siempre la media de los cuatro puntos restantes.

El error cuadrático medio de la recta resulta 1,46, y el del modelo de la media resulta 1,88. La recta gana por poco. Con cinco puntos la diferencia puede deberse al azar, así que es un ejercicio de método. Lo que sí queda claro es la lógica: el error de entrenamiento, que fue 2,4 entre 5, es decir 0,48, resulta mucho más optimista que el error de prueba, 1,46. Ajustar y evaluar con los mismos datos engaña.

### Ejemplo 9: experimento aleatorizado frente a datos observacionales

Simulamos 4.000 unidades con un efecto verdadero del tratamiento de 1,0 sobre la respuesta. Hay una característica U no medida que afecta mucho a la respuesta, con un peso de 2.

Caso aleatorizado: el tratamiento se asigna lanzando una moneda. La diferencia de medias entre tratados y no tratados sale 0,96, cerca de 1, con la variación esperada por el azar. Caso observacional: el tratamiento se asigna con más probabilidad a quienes tienen U alta. La diferencia de medias sale 3,46, muy inflada. Si además se pudiera ajustar por U, la regresión da 1,02, pero eso exige haber medido U, algo que en la práctica no se logra con las características ocultas.

La conclusión no es que los datos observacionales no sirvan. Es que su validez descansa en supuestos que hay que decir en voz alta, mientras que en el experimento el azar los cumple por diseño.

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten. Reconocerlos con antelación es la mejor vacuna.

El primero es leer un coeficiente como causa. Una pendiente de 0,6 dice que, en estos datos, quienes tienen una unidad más de X tienen en promedio 0,6 más de Y. No dice que dar una unidad más de X a alguien produzca ese cambio. Para esa afirmación hacen falta supuestos adicionales de identificación.

El segundo es creer que un R² alto prueba que el modelo es bueno. Un R² alto es compatible con un modelo mal especificado, con residuos patológicos y con una relación espuria. Y un R² bajo es compatible con un efecto causal real y pequeño pero importante. El R² mide cuánta variación se explica, no cuánta verdad contiene el modelo.

El tercero es controlar por todo lo que se tenga. Al añadir variables sin pensar en el diagrama se corre el riesgo de ajustar por un mediador, que tapa el efecto, o por un colisionador, que fabrica asociaciones falsas, como se vio en el ejemplo cuatro. Qué ajustar es una decisión causal, no estadística.

El cuarto es confundir el odds ratio con el riesgo relativo. Se parecen cuando el evento es raro y se separan cuando no lo es. El ejemplo siete muestra 3,86 frente a 3 con las mismas probabilidades.

El quinto es extrapolar. Una recta ajustada con horas de estudio entre 1 y 5 no dice nada fiable sobre 20 horas. Fuera del rango observado, ni la forma de la relación ni su estabilidad están respaldadas por los datos.

El sexto es pasar por alto la dependencia entre observaciones. Si las filas son mediciones repetidas de las mismas personas, o de unidades que comparten un entorno, los errores estándar ingenuos son demasiado pequeños. El modelo parece más seguro de lo que debería.

El séptimo es creer que un valor p pequeño significa efecto grande o importante. Un efecto minúsculo se declara significativo con una muestra enorme. Hay que mirar el tamaño del coeficiente y su intervalo, no solo si cruza o no el cero.

El octavo es afinar el modelo con los mismos datos con los que se evalúa. Probar muchas especificaciones y quedarse con la que mejor sale es una forma de sobreajuste que no se ve en ninguna cifra. La validación cruzada y los datos reservados existen para evitarlo.

El noveno es creer que la técnica sofisticada sustituye al diseño. Las puntuaciones de propensión, los modelos con muchas variables o los algoritmos de aprendizaje automático no resuelven un confusor no medido. Mejoran la estimación dado un conjunto de supuestos; no los reemplazan.

El décimo es tratar la aleatorización como garantía absoluta. Los experimentos reales tienen incumplimiento, abandono, contaminación entre grupos y poblaciones especiales. Siguen siendo el mejor diseño, pero requieren análisis cuidadoso y no se interpretan de forma automática.

El undécimo es pensar que la inteligencia artificial resuelve la causalidad. Un modelo muy potente aprende asociaciones. Sin supuestos causales explícitos o intervenciones, no distingue entre causa, confusión y selección. Tampoco predice sorteos genuinamente aleatorios.

Y un último malentendido, más general: creer que la causalidad es un asunto filosófico ajeno a los datos. Es lo contrario. Pasa por supuestos precisos, escritos y discutibles, que se pueden criticar punto por punto. Esa transparencia es, justamente, lo que la hace científica.

## Glosario bilingüe

- **Regresión lineal / linear regression**: modelo que resume la relación entre una respuesta y variables explicativas con una función lineal en los coeficientes.
- **Mínimos cuadrados / least squares**: criterio que elige los coeficientes que minimizan la suma de los residuos al cuadrado.
- **Residuo / residual**: diferencia entre el valor observado y el predicho.
- **Coeficiente de determinación (R²) / R-squared**: proporción de la variación de la respuesta que explica el modelo en la muestra.
- **Homocedasticidad y heterocedasticidad / homoscedasticity and heteroscedasticity**: varianza de los errores constante o cambiante.
- **Error estándar robusto / robust standard error**: error estándar calculado sin suponer varianza constante.
- **Multicolinealidad / multicollinearity**: alta correlación entre variables explicativas que hace inestables sus coeficientes.
- **Interacción / interaction**: término que permite que el efecto de una variable dependa de otra.
- **Regresión logística / logistic regression**: modelo para respuestas binarias que ajusta el logit de la probabilidad.
- **Razón de probabilidades / odds**: probabilidad del evento dividida entre la probabilidad de que no ocurra.
- **Odds ratio / odds ratio**: cociente entre las razones de probabilidades de dos grupos.
- **Regresión de Poisson / Poisson regression**: modelo para conteos cuyo logaritmo de la media es lineal en las variables.
- **Sobredispersión / overdispersion**: varianza de los conteos mayor que la que implica el modelo de Poisson.
- **Modelo lineal generalizado (GLM) / generalized linear model**: marco con una distribución, un predictor lineal y una función de enlace.
- **Función de enlace / link function**: función que conecta la media de la respuesta con el predictor lineal.
- **Regularización / regularization**: penalización que encoge coeficientes para reducir la variabilidad.
- **Cresta y lasso / ridge and lasso**: regularizaciones con penalización cuadrática y de valor absoluto.
- **Validación cruzada / cross-validation**: estimación del error en datos nuevos rotando partes de los datos.
- **Validación externa / external validation**: prueba del modelo en otra población, lugar o periodo.
- **Confusor / confounder**: causa común de la exposición y del desenlace.
- **Variable omitida / omitted variable**: variable relevante que falta en el modelo.
- **Mediador / mediator**: variable intermedia en el camino causal de X a Y.
- **Colisionador / collider**: variable que recibe flechas de dos o más causas.
- **Grafo acíclico dirigido (DAG) / directed acyclic graph**: dibujo de variables y flechas causales sin ciclos.
- **Criterio de la puerta trasera / backdoor criterion**: regla para elegir qué ajustar leyendo un DAG.
- **Resultado potencial / potential outcome**: resultado que tendría una unidad bajo cada tratamiento posible.
- **Contrafactual / counterfactual**: resultado que no ocurrió y no se observa.
- **Intercambiabilidad / exchangeability**: condición de que los grupos comparados serían equivalentes sin tratamiento.
- **Identificación / identification**: posibilidad de calcular un efecto causal a partir de datos observables y supuestos.
- **Estimando / estimand**: cantidad que se quiere conocer, definida antes de elegir el método.
- **Aleatorización / randomization**: asignación del tratamiento por azar.
- **Experimento natural / natural experiment**: situación en que el mundo asigna la exposición de modo casi aleatorio.
- **Diferencias en diferencias / difference-in-differences**: comparación del cambio de un grupo tratado con el de uno de control.
- **Variable instrumental / instrumental variable**: variable que mueve a X sin afectar a Y por otra vía.
- **Regresión discontinua / regression discontinuity**: diseño que aprovecha un umbral de asignación.
- **Puntuación de propensión / propensity score**: probabilidad de recibir el tratamiento dados los rasgos observados.
- **Análisis de sensibilidad / sensitivity analysis**: estudio de cuánta confusión no medida cambiaría la conclusión.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás ajustar una regresión lineal por mínimos cuadrados, calcular a mano pendiente, ordenada, residuos y R² en un caso pequeño, y explicar la solución como una proyección. Podrás revisar los residuos de un modelo y reconocer una curva, un abanico, una dependencia y un dato influyente, y decidir qué hacer en cada caso.

Podrás elegir entre una regresión lineal, una logística y una de Poisson según la naturaleza de la respuesta. Sabrás leer un coeficiente en su escala: diferencia, odds ratio o razón de tasas. Reconocerás la sobredispersión y sabrás qué alternativas existen. Entenderás por qué una penalización de cresta o lasso mejora la predicción a costa de sesgo, y sabrás elegir su fuerza con validación cruzada.

En el terreno causal, podrás dibujar un diagrama causal para un problema, nombrar los confusores, los mediadores y los colisionadores, y aplicar el criterio de la puerta trasera para decidir qué ajustar. Sabrás explicar un efecto con resultados potenciales y por qué la aleatorización resuelve el problema fundamental en promedio.

Cuando no haya experimento, sabrás describir la promesa y el límite de cada método: experimentos naturales, diferencias en diferencias, variables instrumentales, regresión discontinua y puntuaciones de propensión. Sabrás plantear un análisis de sensibilidad a un confusor no medido.

Y, sobre todo, podrás decir antes de empezar si tu pregunta es predictiva, descriptiva o causal, y escribir qué tendrías que creer para que tu respuesta sea válida. Esa capacidad de nombrar los supuestos es lo que se llevan los bloques siguientes.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con la recta de mínimos cuadrados, que resume una nube de puntos con dos números. Los residuos dicen si ese resumen es honesto. Los supuestos dicen cuándo creer en los errores estándar. La heterocedasticidad y la multicolinealidad son dos maneras de que la incertidumbre se mida mal, y las interacciones y la no linealidad son dos maneras de que la forma se describa mal.

Cuando la respuesta no es una cantidad continua, aparecen la logística y Poisson. Al comparar los tres modelos se descubre un patrón común, que es el modelo lineal generalizado. Los conteos con exceso de variabilidad piden salirse de Poisson, y por eso llega la sobredispersión. Hasta aquí todo es predicción y descripción.

Entonces ocurre un giro. Se pregunta si un coeficiente puede leerse como efecto, y la respuesta es: depende. Los confusores y las variables omitidas explican por qué la regresión ingenua se equivoca. Los diagramas causales ponen en un dibujo los supuestos, el criterio de la puerta trasera dice qué ajustar, y los colisionadores avisan de lo que no se debe ajustar. Los contrafactuales dan el lenguaje y los experimentos dan la solución limpia.

Cuando el experimento no es posible, se buscan variaciones que se le parezcan. Un experimento natural es la idea general, y diferencias en diferencias, variables instrumentales y regresión discontinua son tres maneras de explotarla. Las puntuaciones de propensión mejoran el ajuste por lo observado, y el análisis de sensibilidad mide cuánto aguantaría un resultado frente a lo que no se observa.

La validación externa y la validación cruzada atraviesan ambas mitades. En la parte predictiva, miden si el modelo generaliza. En la causal, recuerdan que un efecto estimado en un contexto no siempre se traslada a otro. La última clase junta los dos hilos al preguntar, antes que nada, qué número se quiere conocer.

Si miras el mapa del principio, verás que las dos columnas, la predictiva y la causal, parten del mismo tronco de mínimos cuadrados y se juntan en el final. Es deliberado: se trata de que el estudiante vea que es el mismo instrumento usado con distintas intenciones, y que cada intención exige una disciplina distinta.

## Debates abiertos y límites

La regresión y la causalidad tienen zonas donde no hay una única respuesta correcta. Conviene saberlo para no convertir una postura en un dogma.

Un primer debate es cuánto vale la identificación por diseño frente a la modelización flexible. Hay quien sostiene que sin una fuente creíble de variación aleatoria o casi aleatoria no se debería hablar de efectos causales. Otros defienden que, con diagramas bien razonados y datos ricos, se pueden hacer inferencias útiles y revisables. Ambas posturas tienen casos a favor y casos en contra, y este programa las presenta como lo que son, enfoques con costes y garantías distintos.

Un segundo debate es la lectura de los valores p y de la significación estadística. Muchos textos recomiendan dar más peso a los tamaños del efecto y a los intervalos que a un umbral fijo. Otros mantienen que el umbral cumple una función de control del error. La postura de este bloque es práctica: informar siempre el tamaño estimado y su incertidumbre, y no usar un valor p como veredicto.

Un tercer tema es el papel del aprendizaje automático. Los métodos flexibles predicen muy bien, pero un coeficiente o una importancia de variable de un modelo flexible no es, por sí solo, un efecto causal. Hay líneas de trabajo que combinan ambos mundos, y su desarrollo es todavía activo. Conviene tratarlas con la prudencia de lo que se está construyendo.

Un cuarto asunto es la generalización. Un efecto estimado en un lugar, un periodo o una población concreta no es automáticamente válido en otra. La validez externa suele ser la parte más débil de los estudios causales. Un efecto local, como el de la regresión discontinua, vale cerca del corte, y no para todos.

Hay también límites que no dependen de opiniones. Los supuestos de identificación no se pueden verificar por completo con los datos que se usan para estimar. Los modelos describen asociaciones y, con supuestos, efectos; no leen intenciones ni predicen eventos genuinamente aleatorios. Ni la inteligencia artificial ni la computación cuántica cambian eso.

Por último, una advertencia general. Los ejemplos de tratamientos, políticas, pacientes o servicios de este bloque son ejercicios ficticios o simulados. No son consejos médicos, financieros ni jurídicos. Cualquier norma, estudio o dato real citado debe consultarse en su fuente primaria, y su validez depende de la jurisdicción, de la fecha y del texto vigente.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes clases, aunque el título te suene conocido. Las clases de la segunda fase dan por sabidas las de la primera. Una buena rutina por clase tiene cinco pasos.

Primero, lee la pregunta de la clase y escribe con tus palabras qué crees que responde. Segundo, lee la explicación sin código y sin prisa, anotando las dudas. Tercero, resuelve a mano los ejemplos pequeños antes de mirar la solución. Cuarto, reproduce las simulaciones con la semilla indicada y cambia un parámetro para ver qué pasa. Quinto, haz la autoevaluación y vuelve a la explicación solo para lo que fallaste.

Hay un ejercicio que rinde mucho en este bloque: antes de ajustar cualquier modelo, dibuja el diagrama causal que supones. Escribe cuál es tu estimando, qué variables son confusores y cuáles son mediadores o colisionadores. Luego ajusta, y compara con lo que habrías obtenido sin pensar. Verás la diferencia en tus propios resultados.

Otro ejercicio útil es simular. Inventa un mundo donde conoces el efecto verdadero, genera datos, aplica un método y mira si lo recupera. Como en los ejemplos tres a cinco, la simulación te dice cuándo un método funciona y cuándo falla, algo que los datos reales nunca revelan. Usa siempre una semilla fija y anótala.

Reparte el esfuerzo con sentido. Las diez primeras clases merecen tiempo de comprensión. Las veinte siguientes merecen tiempo de práctica con casos: cada método causal se aprende mejor aplicándolo a un ejemplo y discutiendo su supuesto central. Si una clase se te resiste, no insistas más de una sesión larga: avanza y regresa con la perspectiva de la clase siguiente.

Mantén un cuaderno de errores donde anotes cada fallo, su causa y la forma de detectarlo. Y recuerda la regla de tres hábitos: nombrar el estimando, escribir los supuestos y comprobar con otro camino. Si haces solo eso, ya estás estudiando bien. Para no obstinarse, es mejor practicar un poco cada día que mucho el fin de semana.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las treinta clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los ejemplos guiados de este documento y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Calcula la recta de mínimos cuadrados de cinco puntos y sus residuos. Explica por qué una logística devuelve probabilidades y no valores fuera de cero y uno. Dibuja un diagrama con un confusor, un mediador y un colisionador y di qué ajustarías. Explica con cuatro números una diferencia en diferencias. Y justifica por qué un experimento aleatorizado identifica un efecto que los datos observacionales no identifican sin supuestos adicionales. Si lo logras con calma y con comprobación, estás listo para pasar al siguiente bloque.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las treinta de B25 son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Hernán, M. A. y Robins, J. M., *Causal Inference: What If*: texto de inferencia causal con resultados potenciales y diagramas. Consulta en línea no verificada de la edición vigente.
- Gelman, A., Hill, J. y Vehtari, A., *Regression and Other Stories*: regresión aplicada con énfasis en interpretación. Consulta en línea no verificada.
- Pearl, J., *Causality: Models, Reasoning, and Inference*: obra fundacional sobre diagramas causales y el criterio de la puerta trasera. Consulta en línea no verificada de la edición.
- James, G., Witten, D., Hastie, T. y Tibshirani, R., *An Introduction to Statistical Learning*: regresión, regularización y validación cruzada. Consulta en línea no verificada.
- Angrist, J. D. y Pischke, J.-S., *Mostly Harmless Econometrics*: variables instrumentales, diferencias en diferencias y regresión discontinua. Consulta en línea no verificada.
- Rosenbaum, P. R. y Rubin, D. B., artículo de 1983 sobre la puntuación de propensión. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B24 Inferencia bayesiana](../B24/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B26 Procesos estocásticos →](../B26/README.md)**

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
