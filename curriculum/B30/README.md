<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 30 — Riesgos extremos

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

**[← B29 Medida y ergodicidad](../B29/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B31 Optimización clásica →](../B31/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 30 — Riesgos extremos](../../assets/diagramas/bloques/B30.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia lo que casi nunca pasa pero, cuando pasa, lo cambia todo. Un terremoto enorme, una crecida que rompe todos los registros, una caída brusca de un mercado, un fallo en cadena de una red eléctrica. Son sucesos raros y, a la vez, enormes. La estadística de los bloques anteriores sabe describir muy bien lo habitual. Aquí aprendemos a describir lo excepcional, que obedece a otras reglas.

La idea de fondo es sencilla. La media y la desviación típica hablan del centro de los datos. Pero el riesgo serio vive en los bordes, en lo que llamamos las colas de la distribución. Una cola es la parte del gráfico donde las probabilidades son pequeñas y los valores son muy grandes. Si te equivocas con el centro, fallas por poco. Si te equivocas con la cola, puedes fallar por un factor de cien o de mil.

El bloque recorre cuatro grandes preguntas. La primera es qué forma tiene una cola y qué quiere decir que sea «pesada». La segunda es cómo se comportan los máximos: si miras el mayor valor de cada año, ¿qué distribución sigue? La tercera es cómo se estudia lo que supera un umbral alto, que es la otra gran manera de mirar los extremos. La cuarta es cómo se traduce todo esto a decisiones: niveles de retorno, medidas de riesgo, escenarios adversos, pruebas de estrés y comunicación honesta de la incertidumbre.

Hay una dificultad que atraviesa todo el bloque y conviene decirla desde ya. Los eventos extremos son, por definición, escasos en los datos. Tienes pocas observaciones justo donde más las necesitas. Por eso casi todo el trabajo consiste en **extrapolar**: usar lo que se ve en la zona alcanzable de los datos para decir algo sobre una zona que apenas se ha visitado. La teoría de valores extremos da una forma disciplinada de hacerlo. Pero extrapolar siempre arrastra incertidumbre, y gran parte del bloque se dedica a medirla y a no esconderla.

También conviene aclarar el tono. Este programa es de estudio e investigación. Todo caso es ficticio o de ejemplo, no se dan recomendaciones de inversión ni de seguros, y no se predice ningún suceso concreto. Los métodos que verás sirven para razonar con cuidado sobre magnitudes y probabilidades, no para anunciar cuándo ocurrirá nada.

Por último, una nota honesta sobre el estado del trabajo. El temario de las veintisiete clases está revisado, pero ninguna de las clases de este bloque está desarrollada todavía. Lo que lees aquí es una guía de estudio que explica qué se aprenderá, en qué orden y por qué. Las clases individuales son fichas por desarrollar, y ninguna debe considerarse completa sin revisión humana independiente. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

## Por qué está en ese lugar de la ruta

B30 depende de tres bloques anteriores: [B20](../B20/README.md), que trata las distribuciones continuas; [B23](../B23/README.md), que trata la inferencia frecuentista; y [B26](../B26/README.md), que trata los procesos estocásticos. Cada uno aporta una pieza que aquí se usa a diario.

De las distribuciones continuas viene el lenguaje básico: densidad, función de distribución, cuantiles, la normal, la exponencial y la idea de que dos distribuciones pueden parecerse mucho en el centro y diferir enormemente en los bordes. Sin esa base, hablar de «colas» sería hablar en el vacío.

De la inferencia frecuentista vienen la estimación de parámetros, la verosimilitud, los intervalos de confianza y la idea de que un estimador tiene su propia variabilidad. En extremos esa variabilidad es enorme, porque se estima con muy pocos datos. Por eso el bloque insiste tanto en intervalos y en incertidumbre de parámetros: son la herramienta que lleva de «mi mejor estimación es esta» a «y esto es lo que no sé».

De los procesos estocásticos vienen la noción de serie temporal, la dependencia entre observaciones sucesivas y la idea de que el tiempo importa. Los extremos casi nunca llegan aislados: una tormenta dura varios días, una crisis se contagia de un día a otro. Sin pensar en procesos, se tiende a tratar cada dato como independiente, y eso subestima el riesgo.

La justificación del bloque lo resume bien: el riesgo de cola y los extremos requieren modelos, diagnóstico e incertidumbre de extrapolación. Tres palabras, tres exigencias. **Modelos**, porque sin una forma funcional no se puede extrapolar. **Diagnóstico**, porque hay que comprobar que el modelo se parece a los datos. **Incertidumbre**, porque la extrapolación siempre cuesta.

Por todo esto el bloque va tarde en la ruta. No es difícil por ser abstracto. Es difícil porque combina muchas ideas ya conocidas en una situación donde los errores salen caros. Quien llega aquí con las distribuciones continuas, la estimación y los procesos bien asentados aprovecha el bloque. Quien llega con esas piezas flojas siente que todo se mueve.

## Antes de empezar

Conviene traer algunas cosas sabidas. Necesitas manejar la función de distribución acumulada, que da la probabilidad de que un valor sea menor o igual que uno dado, y su complemento, la **función de supervivencia**, que da la probabilidad de superarlo. En este bloque la supervivencia es la protagonista, porque pregunta justo lo que interesa: ¿qué tan probable es pasarse?

Necesitas también el logaritmo y la exponencial como pareja inversa. Aparecen por todas partes, sobre todo en las escalas logarítmicas que usan los gráficos del bloque. Si recuerdas que el logaritmo convierte multiplicaciones en sumas y potencias en productos, irás bien servido.

Del bloque de inferencia necesitas la idea de máxima verosimilitud: elegir los parámetros que hacen más probable lo observado. No hace falta que la sepas derivar, pero sí que la entiendas como criterio. Y necesitas la idea de remuestreo, el *bootstrap*, que consiste en volver a extraer muestras de tus propios datos para ver cuánto cambia una estimación.

Del bloque de procesos necesitas saber qué es una serie temporal, qué significa que dos valores consecutivos estén correlacionados y qué es la estacionariedad: que las reglas del juego no cambian con el tiempo. Esa palabra será clave cuando lleguemos a los modelos no estacionarios.

En cuanto a programación, Python se usa como cuaderno de comprobación. Los fragmentos son cortos y se apoyan en la biblioteca estándar: funciones matemáticas, números aleatorios con semilla fija y poco más. No necesitas instalar nada especial para repetir los cálculos del bloque. Las cifras de los ejemplos se obtuvieron ejecutando ese código.

Una nota sobre la notación. En el texto escribimos la coma decimal, como en español. En el código se usa el punto. Cada símbolo se explica la primera vez que aparece. Los más frecuentes serán $\xi$ (la letra griega xi), que mide cuán pesada es una cola; $\sigma$ (sigma), que mide la escala o el tamaño típico; $\mu$ (mu), que fija la posición; y $u$, el umbral a partir del cual miramos los valores altos.

Y una cuestión de actitud. Este bloque premia la humildad. Habrá fórmulas limpias y resultados que parecen muy precisos. Cada vez que veas uno, pregúntate: ¿con cuántos datos reales se apoya, y cuán lejos de ellos estoy extrapolando? Esa pregunta vale más que cualquier fórmula del bloque.

## Mapa del bloque

El bloque tiene veintisiete clases en dos fases. La primera, el núcleo conceptual, reúne diez clases: colas pesadas, máximos, GEV, GPD, excedencias, cuantiles extremos, dependencia de cola, escenarios adversos, eventos raros e incertidumbre de parámetros. La segunda, profundización y transferencia, reúne diecisiete clases que afinan la teoría, explican los métodos de estimación y llevan todo al terreno de las decisiones.

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas significan «ayuda a entender a». Hay dos ramas que nacen de la idea de cola y se reúnen en los niveles de retorno y en las medidas de riesgo.

```mermaid
flowchart TD
  CP[Colas pesadas] --> MX[Máximos]
  CP --> EX[Excedencias]
  MX --> GEV[GEV]
  EX --> GPD[GPD]
  GEV --> BM[Block maxima]
  GPD --> POT[Peaks over threshold]
  POT --> SU[Selección de umbral]
  BM --> ES[Estimación de parámetros]
  SU --> ES
  ES --> NR[Niveles de retorno]
  ES --> CQ[Cuantiles extremos]
  CQ --> IC[Intervalos y incertidumbre]
  NR --> IC
  CP --> SE[Subexponenciales y variación regular]
  SE --> IND[Índice de cola]
  CP --> DC[Dependencia de cola]
  DC --> COP[Cópulas]
  COP --> RA[Riesgo agregado]
  CQ --> EXS[Expected shortfall]
  RA --> EXS
  IC --> EST[Estrés y escenarios adversos]
  EXS --> EST
  EST --> CC[Eventos compuestos]
  IC --> NE[No estacionariedad]
  NE --> BT[Backtesting]
  BT --> COM[Comunicación de incertidumbre]
```

La primera figura es una comparación de colas. Dibuja, en escala logarítmica, la probabilidad de superar un valor para tres distribuciones: una normal, una exponencial y una Pareto con índice 2. En esa escala, cada línea horizontal es diez veces menos probable que la de arriba. La normal se hunde enseguida. La exponencial baja en línea recta. La Pareto apenas se inclina y sigue dando probabilidades apreciables a valores lejanísimos. Eso es lo que significa «cola pesada».

![Probabilidad de superar un valor para una normal, una exponencial y una Pareto, en escala logarítmica](../../assets/diagrams/B30/01-colas-ligeras-y-pesadas.svg)

Fíjate en el punto rojo del gráfico. En x igual a 10, la normal da una probabilidad de superación que ni se ve en el dibujo, la exponencial da unas cuatro cienmilésimas y la Pareto aún da un uno por ciento. La diferencia entre modelos es de miles de veces. Ningún promedio la delata. Solo la cola la muestra.

La segunda figura enseña las dos grandes maneras de quedarse con los datos extremos. Es una serie sintética de ciento veinte observaciones, dividida en doce bloques de diez. Los círculos azules son los máximos de cada bloque. Los puntos rojos son los valores que superan el umbral. Con los primeros se ajusta la distribución GEV. Con los segundos, la distribución GPD. Son dos filosofías distintas y se comparan una y otra vez a lo largo del bloque.

![Serie sintética con máximos por bloque en azul y excedencias sobre un umbral en rojo](../../assets/diagrams/B30/02-maximos-por-bloque-y-excedencias.svg)

En esa serie hay seis puntos sobre el umbral y doce máximos de bloque. Observa que a veces un bloque tiene su máximo por debajo del umbral, y que otras veces un solo bloque aporta dos excedencias. Cada método tira la información de una manera distinta. Los máximos por bloque descartan todo salvo un valor por bloque. Las excedencias descartan todo lo que no pasa del umbral, pero aprovechan todos los valores grandes, vengan del bloque que vengan.

Un último detalle del mapa. Como en otros bloques, la numeración heredada del programa avanza de dos en dos en el núcleo (C01, C03 y así hasta C19) y de uno en uno en la profundización (C21 a C37). No es un orden de dificultad. Manda la secuencia de estudio, que es la que sigue el diagrama y la tabla de clases.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B30-C01 — Colas pesadas](B30-C01.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C03 — Máximos](B30-C03.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C05 — GEV](B30-C05.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C07 — GPD](B30-C07.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C09 — Excedencias](B30-C09.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C11 — Cuantiles extremos](B30-C11.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C13 — Dependencia de cola](B30-C13.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C15 — Escenarios adversos](B30-C15.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C17 — Eventos raros](B30-C17.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C19 — Incertidumbre de parámetros](B30-C19.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C21 — Colas subexponenciales](B30-C21.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C22 — Regular variation](B30-C22.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C23 — Índice de cola](B30-C23.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C24 — Block maxima](B30-C24.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C25 — Peaks over threshold](B30-C25.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C26 — Selección de umbral](B30-C26.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C27 — Estimación de parámetros extremos](B30-C27.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C28 — Niveles de retorno](B30-C28.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C29 — Intervalos para cuantiles extremos](B30-C29.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C30 — Cópulas y dependencia extrema](B30-C30.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C31 — Riesgo agregado de cola](B30-C31.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C32 — Expected shortfall y limitaciones](B30-C32.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C33 — Estrés inverso](B30-C33.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C34 — Eventos compuestos](B30-C34.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C35 — Modelos no estacionarios](B30-C35.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C36 — Backtesting de extremos](B30-C36.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
| [B30-C37 — Comunicación de incertidumbre de catástrofes](B30-C37.md) | 📝 ficha (por desarrollar) | B20, B23, B26 |
<!-- clases:fin -->

## Clase por clase

Cada subsección describe lo que se estudia en la clase: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas estas clases son fichas por desarrollar; la tabla de clases mostrará su estado real, y este texto no afirma que ninguna esté ya escrita.

### B30-C01 — Colas pesadas

La pregunta es qué significa que una distribución tenga «cola pesada» y por qué importa. La idea central es que la cola es la parte de la distribución que describe los valores muy grandes, y que su caída puede ser rápida o lenta. En una cola ligera, como la de la normal, los valores muy alejados son prácticamente imposibles. En una cola pesada, como la de una Pareto, son raros pero perfectamente posibles.

Un ejemplo breve: con una normal estándar, superar el valor 5 tiene una probabilidad de unas tres en diez millones. Con una Pareto de índice 2, superar 10 tiene probabilidad de un uno por ciento. Lo que más cuesta es aceptar que el promedio puede ser razonable mientras la cola es peligrosa. La clase conecta con Máximos, porque las colas pesadas gobiernan el tamaño de los máximos, y con Colas subexponenciales, que ofrece una definición más precisa.

### B30-C03 — Máximos

Aquí se pregunta cómo se comporta el mayor valor de una muestra cuando la muestra crece. Es una pregunta natural: el máximo es el dato más peligroso. La idea central es que el máximo de n observaciones crece con n, pero de una manera muy ordenada que depende de la cola. Con colas ligeras crece despacio, y con colas pesadas crece mucho más deprisa.

Un ejemplo breve: el máximo de mil observaciones exponenciales con tasa uno ronda el valor 7,5, que es el logaritmo natural de mil más una constante pequeña. La clase explica por qué el máximo, a diferencia de la media, no se estabiliza en un número sino en una distribución. Cuesta aceptar que el mayor dato no se comporte como un promedio. Prepara el camino a la GEV y se conecta con Block maxima.

### B30-C05 — GEV

La pregunta es qué distribución sigue el máximo de un bloque grande de datos. La respuesta, conocida como teorema de Fisher–Tippett–Gnedenko, es que bajo condiciones muy generales solo hay una familia posible: la distribución generalizada de valores extremos, abreviada GEV por sus siglas en inglés. Tiene tres parámetros: posición, escala y forma.

El parámetro de forma, que se escribe con la letra griega xi, es el más importante. Si es positivo la cola es pesada, si es cero es ligera de tipo exponencial y si es negativo hay un tope máximo. Un ejemplo breve: con posición 50, escala 10 y forma cero, el nivel superado una vez cada cien bloques es cerca de 96. Lo difícil es entender que una sola familia reúne tres comportamientos muy distintos. Conecta con Block maxima, Niveles de retorno e Índice de cola.

### B30-C07 — GPD

La pregunta es qué forma tienen los valores que superan un umbral alto. El teorema de Pickands, Balkema y de Haan responde que, para umbrales suficientemente altos y bajo condiciones generales, las excedencias siguen una distribución de Pareto generalizada, la GPD. Es la pareja natural de la GEV.

La GPD tiene dos parámetros: una escala y una forma. La forma es la misma xi de la GEV, lo que une ambas teorías. Un ejemplo breve: si las excedencias de un umbral 100 siguen una GPD con escala 20 y forma 0,2, entonces la excedencia promedio es 25. Cuesta recordar que la GPD solo vale como aproximación para umbrales altos, no para cualquier dato. Conecta con Excedencias, Peaks over threshold y Selección de umbral.

### B30-C09 — Excedencias

La pregunta es cómo se trabaja en la práctica con lo que sobrepasa un umbral. Una excedencia es la distancia entre un dato y el umbral, contada solo cuando el dato lo supera. La idea central es que, además de la cuantía de cada excedencia, hay que modelar con qué frecuencia ocurren.

Un ejemplo breve: si de mil días solo cincuenta superan el umbral, la tasa de excedencia es del cinco por ciento, y esa cifra entra en todos los cálculos posteriores de cuantiles. La clase insiste en separar dos preguntas: cuántas veces se supera y por cuánto. Lo que suele costar es olvidar la primera parte. Conecta con GPD, con Cuantiles extremos y con Peaks over threshold.

### B30-C11 — Cuantiles extremos

La pregunta es cómo se calcula un valor que se supera con probabilidad muy pequeña, por ejemplo una vez cada mil observaciones. Un cuantil es el valor bajo el cual queda una proporción dada de la distribución. Un cuantil extremo es uno cuya proporción está muy cerca de uno.

La idea central es que se combina la tasa de excedencia con la GPD para extrapolar más allá del dato máximo observado. Un ejemplo breve: con umbral 100, tasa del cinco por ciento, escala 20 y forma 0,2, el cuantil del 99,9 por ciento es cercano a 219. Cuesta aceptar que el resultado cambia mucho si la forma cambia un poco. Conecta con Niveles de retorno, Intervalos para cuantiles extremos y Expected shortfall.

### B30-C13 — Dependencia de cola

La pregunta es si los extremos de dos variables tienden a llegar juntos. Dos variables pueden tener una correlación moderada en el centro y, aun así, desplomarse a la vez en los extremos. La dependencia de cola mide esa tendencia: la probabilidad de que una variable sea extrema sabiendo que la otra lo es.

Un ejemplo breve: con una normal bivariante de correlación 0,7, la probabilidad condicional de superar el cuantil del 99 por ciento sabiendo que la otra lo superó es de alrededor de 0,27 en una simulación. Con un modelo t de tres grados de libertad y la misma correlación sube a cerca de 0,48. Lo que cuesta es que la correlación no basta para describir esto. Conecta con Cópulas y dependencia extrema y con Eventos compuestos.

### B30-C15 — Escenarios adversos

La pregunta es cómo imaginar de forma ordenada situaciones malas pero plausibles. Un escenario adverso es una combinación concreta de condiciones desfavorables, descrita con detalle suficiente para calcular su efecto. A diferencia de un cuantil, no sale de una distribución sino de una historia razonada.

La idea central es que los escenarios complementan a los modelos: sirven donde los datos no alcanzan. Un ejemplo breve: en lugar de decir «el nivel del río superado una vez cada cien años», se describe una crecida con una duración, un caudal y un fallo simultáneo de una defensa, y se calcula el daño. Cuesta equilibrar la imaginación con el rigor. Conecta con Estrés inverso, Eventos compuestos y Comunicación de incertidumbre.

### B30-C17 — Eventos raros

La pregunta es cómo estudiar sucesos de probabilidad muy pequeña sin caer en la ingenuidad. La idea central es que un suceso raro en un periodo corto puede dejar de ser raro en un periodo largo. Una probabilidad de uno por ciento por año es un suceso del que cabe esperar uno por siglo en promedio, pero no uno exacto por siglo.

Un ejemplo breve: la probabilidad de que ocurra al menos una vez en cien años un suceso con un uno por ciento anual es de aproximadamente 63 por ciento, no de cien por cien. Lo que suele costar es el pensamiento intuitivo de «ya tocaba» o «no volverá a pasar». La clase conecta con Niveles de retorno y con Modelos no estacionarios, que cuestionan que la probabilidad anual sea fija.

### B30-C19 — Incertidumbre de parámetros

La pregunta es cuánto se puede fiar uno de los parámetros estimados de una cola. Con pocos datos extremos, el parámetro de forma es muy impreciso, y como los cuantiles extremos dependen de él con fuerza, la imprecisión se amplifica.

La idea central es que toda estimación extrema debe llevar su intervalo. Un ejemplo breve: con posición 50 y escala 10, el nivel de retorno a cien años pasa de 96 con forma cero a unos 125 con forma 0,2. Una diferencia pequeña en el parámetro se convierte en una diferencia grande en el resultado. Lo que cuesta es reportar un solo número con falsa seguridad. La clase conecta con Intervalos para cuantiles extremos y con Estimación de parámetros extremos.

### B30-C21 — Colas subexponenciales

La pregunta es cómo definir con precisión la idea de cola pesada. Una distribución es subexponencial cuando la probabilidad de que la suma de varios valores supere un nivel alto es casi igual a la probabilidad de que uno solo de ellos lo supere. Dicho de forma coloquial: cuando ocurre algo enorme, suele deberse a un único gran salto y no a muchos pequeños.

Un ejemplo breve: en una cola ligera, un total muy alto suele nacer de muchas contribuciones algo altas; en una subexponencial, nace de una contribución gigante. Cuesta aceptar que sumar muchos datos no diluya el riesgo. La clase conecta con Colas pesadas, Regular variation y Riesgo agregado de cola.

### B30-C22 — Regular variation

La pregunta es qué familia concreta de colas pesadas es la más útil. La variación regular describe distribuciones cuya cola decae como una potencia, es decir, como uno dividido entre x elevado a un número positivo. La idea central es que, al multiplicar el umbral por un factor, la probabilidad de superarlo queda multiplicada por una cantidad que solo depende del factor.

Un ejemplo breve: en una Pareto de índice 2, duplicar el umbral divide la probabilidad de superarlo por cuatro, sea cual sea el umbral de partida. Esa regularidad es lo que permite extrapolar. Lo que cuesta es el lenguaje técnico, que esconde una idea sencilla de escala. Conecta con Índice de cola y con Colas subexponenciales.

### B30-C23 — Índice de cola

La pregunta es cómo medir con un solo número lo pesada que es una cola. En la variación regular ese número es el índice de cola, que se suele escribir con la letra griega alfa. Cuanto menor es alfa, más pesada es la cola. Se relaciona con la forma de la GEV mediante alfa igual a uno dividido entre xi.

Un ejemplo breve: en una simulación de veinte mil datos de una Pareto de índice 2, el estimador de Hill obtiene valores de forma cercanos a 0,5, que corresponden a un índice de cola cercano a 2. La clase explica también cuándo ese estimador engaña. Cuesta elegir cuántos datos altos usar. Conecta con Regular variation y Selección de umbral.

### B30-C24 — Block maxima

La pregunta es cómo se aplica la teoría de la GEV a datos reales. El método de máximos por bloques divide la serie en bloques de igual tamaño, por ejemplo años, se queda con el máximo de cada uno y ajusta una GEV a esos máximos.

La idea central es que el tamaño del bloque equilibra dos riesgos: bloques pequeños acercan poco a la teoría, bloques grandes dejan muy pocos máximos. Un ejemplo breve: con treinta años de datos diarios hay solo treinta máximos anuales, una muestra pequeña para estimar tres parámetros. Cuesta aceptar que se descarte tanto dato. Conecta con GEV, Niveles de retorno y Peaks over threshold.

### B30-C25 — Peaks over threshold

La pregunta es cómo se aplica la teoría de la GPD a datos reales. El método de excedencias sobre un umbral conserva todos los valores que lo superan, ajusta una GPD a las excedencias y modela aparte la frecuencia con que ocurren.

La idea central es que aprovecha más información que los máximos por bloque, porque no pierde valores grandes que comparten bloque. Un ejemplo breve: en la serie del mapa, los bloques de las posiciones seis y siete aportan dos excedencias y una, y los de la figura quedarían reducidos a un solo máximo cada uno. El coste es que hay que elegir el umbral y que las excedencias agrupadas no son independientes. Conecta con Selección de umbral y con Estimación de parámetros.

### B30-C26 — Selección de umbral

La pregunta es a partir de qué valor se puede considerar que la teoría ya funciona. Es un compromiso entre sesgo y varianza. Un umbral demasiado bajo mete datos que no son realmente extremos y el modelo queda sesgado. Un umbral demasiado alto deja muy pocos datos y la estimación se vuelve inestable.

La idea central es mirar cómo cambian las estimaciones al variar el umbral y buscar una zona estable. Un ejemplo breve: en la simulación de Pareto, usar los cien, quinientos o dos mil valores más altos dio estimaciones de forma de 0,50, 0,49 y 0,50. Cuesta que no hay una regla única. Conecta con Excedencias, Índice de cola y Estimación de parámetros extremos.

### B30-C27 — Estimación de parámetros extremos

La pregunta es cómo se obtienen los parámetros de la GEV y de la GPD a partir de los datos. Se presentan los métodos de máxima verosimilitud, de momentos ponderados y los estimadores específicos de la cola, como el de Hill.

La idea central es que ningún método es el mejor en todos los casos: con pocos datos y formas negativas la máxima verosimilitud puede ser inestable. Un ejemplo breve es ajustar una GEV a treinta máximos anuales y comprobar con diagnósticos gráficos si el ajuste es razonable. Cuesta interpretar esos diagnósticos con honestidad. Conecta con Incertidumbre de parámetros, Selección de umbral y Backtesting.

### B30-C28 — Niveles de retorno

La pregunta es cómo expresar un cuantil extremo en un lenguaje que entienda quien decide. El nivel de retorno de T años es el valor que se supera, en promedio, una vez cada T años. Equivale al cuantil de probabilidad uno menos uno dividido entre T.

Un ejemplo breve: con posición 50, escala 10 y forma cero, los niveles de retorno a 10, 50, 100 y 1000 años son aproximadamente 72,5, 89,0, 96,0 y 119,1. Lo más difícil de la clase es la interpretación: «una vez cada cien años» no significa «cada cien años». Conecta con GEV, Eventos raros y Comunicación de incertidumbre.

### B30-C29 — Intervalos para cuantiles extremos

La pregunta es cómo poner un margen de error honesto a un cuantil extremo. Se estudian los intervalos por verosimilitud perfil, por método delta y por remuestreo.

La idea central es que estos intervalos son asimétricos: el margen hacia arriba es mucho mayor que hacia abajo, porque el parámetro de forma puede ser algo mayor de lo estimado. Un ejemplo breve: a cien años, el nivel de retorno de 96 con forma cero sube a más de 108 con una forma de solo 0,1. Cuesta aceptar que un intervalo muy ancho sea el resultado correcto. Conecta con Incertidumbre de parámetros y con Comunicación de incertidumbre.

### B30-C30 — Cópulas y dependencia extrema

La pregunta es cómo modelar la dependencia entre varias variables separándola de sus distribuciones individuales. Una cópula es una función que une distribuciones marginales en una distribución conjunta. Distintas cópulas dan distinta dependencia en las colas, aunque tengan la misma correlación.

Un ejemplo breve: la cópula gaussiana no tiene dependencia de cola asintótica, mientras que la cópula t sí la tiene, y por eso en la simulación la segunda dio una probabilidad conjunta de extremos casi el doble. Cuesta ver que la elección de la cópula es una hipótesis sobre lo que no se observa. Conecta con Dependencia de cola y Riesgo agregado de cola.

### B30-C31 — Riesgo agregado de cola

La pregunta es cómo se combina el riesgo de varias fuentes en un total. La idea central es que la cola de una suma depende de las colas de cada sumando y de su dependencia. Con colas pesadas, el total lo domina el mayor de los sumandos.

Un ejemplo breve: si dos pérdidas tienen cola de Pareto del mismo índice, la probabilidad de que la suma pase un nivel alto es aproximadamente la suma de las probabilidades individuales. Cuesta aceptar que diversificar ayude menos con colas pesadas. Conecta con Colas subexponenciales, Cópulas y Expected shortfall.

### B30-C32 — Expected shortfall y limitaciones

La pregunta es qué medida resume el riesgo de cola mejor que un solo cuantil. El valor en riesgo es un cuantil: dice dónde empieza la cola, pero no cuánto cuesta estar dentro. El expected shortfall es la pérdida media condicionada a pasar ese cuantil, y por eso dice algo sobre la profundidad de la cola.

Un ejemplo breve: en una Pareto de índice 3, el cuantil del 99 por ciento es 4,64 y el expected shortfall es 6,96, exactamente una vez y media el cuantil. Las limitaciones también importan: es muy sensible a la cola estimada y es difícil de comprobar con datos. Conecta con Cuantiles extremos y Backtesting.

### B30-C33 — Estrés inverso

La pregunta se da vuelta: en lugar de preguntar qué pasa si ocurre un escenario, se pregunta qué escenarios producirían un resultado inaceptable. El estrés inverso fija un daño límite y busca las condiciones que lo causan.

La idea central es que revela vulnerabilidades que ningún escenario previsto habría examinado. Un ejemplo breve: en lugar de simular una caída del veinte por ciento, se pregunta qué combinación de caída, retraso y fallo agotaría una reserva dada. Cuesta fijar un criterio claro de «inaceptable». Conecta con Escenarios adversos y con Eventos compuestos.

### B30-C34 — Eventos compuestos

La pregunta es qué ocurre cuando varios factores, cada uno no extremo, se combinan en un resultado extremo. Una marea alta moderada y una lluvia moderada pueden producir una inundación grave si coinciden. Ese es un evento compuesto.

La idea central es que el riesgo depende de la distribución conjunta y no de las marginales por separado. Un ejemplo breve: si dos factores son independientes y cada uno ocurre con probabilidad del uno por ciento, que coincidan tiene probabilidad de una entre diez mil; si están ligados, puede ser cientos de veces mayor. Cuesta modelar la dependencia con pocos datos. Conecta con Dependencia de cola y Cópulas.

### B30-C35 — Modelos no estacionarios

La pregunta es qué hacer cuando las reglas cambian con el tiempo. Un modelo estacionario supone parámetros fijos. Un modelo no estacionario deja que la posición, la escala o la forma dependan del tiempo o de otra variable, como una tendencia o un ciclo.

La idea central es que el nivel de retorno deja de ser un único número y pasa a depender del año. Un ejemplo breve: si la posición sube cada año, un suceso que era de uno en cien puede pasar a ser de uno en cincuenta. Cuesta distinguir una tendencia real de una fluctuación. Conecta con Niveles de retorno y Backtesting.

### B30-C36 — Backtesting de extremos

La pregunta es cómo comprobar si un modelo de riesgo extremo ha funcionado. El backtesting compara las predicciones con lo que realmente ocurrió: se cuenta cuántas veces las pérdidas superaron el cuantil anunciado y se compara con lo esperado.

La idea central es que con sucesos raros la prueba tiene poca potencia. Un ejemplo breve: con un cuantil del 99 por ciento y 250 días, se esperan 2,5 superaciones; ver seis ocurre con probabilidad de un cuatro por ciento si el modelo es correcto. Cuesta aceptar que pocos datos no permitan veredictos firmes. Conecta con Expected shortfall y Estimación de parámetros.

### B30-C37 — Comunicación de incertidumbre de catástrofes

La pregunta es cómo explicar un riesgo extremo sin exagerar ni tranquilizar en falso. La idea central es que cada cifra debe ir acompañada de su incertidumbre, de sus supuestos y de una forma de leerla que no se preste a malentendidos.

Un ejemplo breve: decir «crecida centenaria» sugiere que ocurre una vez por siglo; decir «un uno por ciento de probabilidad cada año, con una incertidumbre grande» es más honesto. Cuesta resumir sin simplificar de más. Esta clase cierra el bloque y conecta con casi todas las anteriores, en especial con Niveles de retorno, Intervalos y Escenarios adversos.

## Conceptos clave paso a paso

Esta sección toma las ideas más importantes del bloque y las explica con calma, una por una, de lo intuitivo a lo formal.

### La cola, la supervivencia y por qué se mira en escala logarítmica

Imagina que lanzas una moneda muchas veces y apuntas cuántas caras seguidas salen. Las rachas largas existen, pero son cada vez más raras. Esa rareza creciente es la cola. En términos matemáticos, la cola de una variable X se describe con la función de supervivencia, que es la probabilidad de que X sea mayor que x. Se escribe $S(x) = P(X > x)$, y se lee «la probabilidad de que X supere a x».

Mirar esa función en escala normal es poco útil, porque todas las colas se pegan al eje y no se distinguen. La solución es usar escala logarítmica en el eje vertical. Entonces una probabilidad de uno por ciento y una de una entre un millón quedan a distancias razonables, y se ve con claridad cuál cae rápido y cuál cae despacio. Es lo que hace la primera figura del bloque.

El límite de esta analogía es que la cola no es solo una curva bonita. Es la parte de la distribución que menos datos tiene. Por eso, antes de fiarte de una cola, pregúntate cuántos valores reales la sostienen.

### Cola ligera, cola exponencial y cola pesada

Hay tres familias de comportamiento que conviene reconocer. En la cola ligera, como la de la normal, la probabilidad cae más deprisa que cualquier exponencial. Los valores muy lejanos son casi imposibles. En la cola exponencial, la probabilidad se multiplica por el mismo factor cada vez que el valor aumenta en una unidad fija. En la cola pesada, la probabilidad cae más despacio que cualquier exponencial. Un caso típico es la Pareto, cuya supervivencia es una potencia: $S(x) = (x_m/x)^{\alpha}$ para x mayor o igual que $x_m$. Aquí $x_m$ es el valor mínimo y alfa es el índice de cola. Cuanto menor es alfa, más pesada es la cola.

Un efecto curioso de las colas pesadas es que algunos momentos dejan de existir. Con alfa igual a 2, la media existe pero la varianza es infinita. Con alfa igual a 1 ni la media existe. No significa que los datos reales tengan varianza infinita. Significa que, con esa cola, la varianza muestral nunca se estabiliza, y lo que calculas depende de cuál fue el mayor dato que tocó observar.

### Qué pasa con el máximo de una muestra

Piensa en el mayor caudal de un río cada año. Cada año tiene muchos días, y el máximo es el mayor de todos. Si tuvieras que adivinar la distribución de ese máximo, podrías pensar que depende de todos los detalles de los días individuales. La sorpresa de la teoría es que no es así. Cuando el bloque es grande, el máximo, una vez reescalado, converge a una familia muy pequeña de distribuciones.

Es un paralelo del teorema central del límite. Allí, la suma de muchos datos tiende a una normal sin importar los detalles. Aquí, el máximo de muchos datos tiende a una GEV sin importar los detalles. La analogía tiene un límite importante: la normal es una sola, mientras que la GEV tiene tres comportamientos según el signo del parámetro de forma.

### La GEV y su parámetro de forma

La distribución generalizada de valores extremos tiene tres parámetros. El de posición, $\mu$, desplaza la distribución. El de escala, $\sigma$, la ensancha. El de forma, $\xi$, decide la naturaleza de la cola. Si $\xi$ es mayor que cero, la cola es pesada y los máximos pueden ser enormes. Si $\xi$ es cero, la cola es de tipo exponencial y el caso se llama Gumbel. Si $\xi$ es menor que cero, existe un valor máximo posible que nunca se supera.

Para el caso de Gumbel hay una fórmula limpia del nivel de retorno de T bloques: $\mu - \sigma \ln(-\ln(1 - 1/T))$. Aquí ln es el logaritmo natural. Para $\xi$ distinto de cero se usa $\mu + (\sigma/\xi)\left[(-\ln(1-1/T))^{-\xi} - 1\right]$. No hace falta memorizarlas. Lo importante es ver que $\xi$ entra como un exponente, y por eso pequeños cambios en él producen grandes cambios lejos en la cola.

### Excedencias y la GPD

El otro camino es mirar solo lo que supera un umbral u. Se resta u a cada dato que lo supera y se estudian esas diferencias. La GPD tiene escala $\sigma$ y forma $\xi$. Lo hermoso es que la forma $\xi$ es la misma que en la GEV, de modo que las dos teorías hablan de lo mismo desde dos ángulos.

Para convertir esto en un cuantil de los datos originales se necesita un tercer ingrediente: la probabilidad $\zeta_u$ de que un dato supere el umbral. Con ella, el cuantil de probabilidad p se calcula como $u + (\sigma/\xi)\left[((1-p)/\zeta_u)^{-\xi} - 1\right]$. Dicho en palabras: se mide cuánto más rara es la probabilidad pedida que la del umbral, y se estira ese cociente con la forma $\xi$.

### El umbral: sesgo frente a varianza

Elegir u es el problema práctico central. Si u es bajo, hay muchos datos y la estimación es estable, pero la aproximación GPD es mala y el resultado queda sesgado. Si u es alto, la aproximación es buena, pero quedan pocos datos y el resultado es muy variable. Es el mismo conflicto que hay al elegir cuántos vecinos mirar en cualquier método de ajuste local.

La práctica habitual es repetir el ajuste con varios umbrales y buscar una zona donde las estimaciones sean estables. Si no la hay, es una señal de alerta: quizá los datos no tienen suficiente información sobre la cola, y lo honesto es decirlo.

### Nivel de retorno y probabilidad de ocurrencia

Un nivel de retorno de T años es el valor que, en promedio, se supera una vez cada T años. Corresponde a una probabilidad anual de uno dividido entre T. Para T igual a cien, la probabilidad anual es del uno por ciento.

Es un error frecuente creer que «una vez cada cien años» significa «exactamente cada cien años». No es así. Cada año es un intento independiente, con un uno por ciento de probabilidad. La probabilidad de al menos una superación en n años es $1 - (1 - 1/T)^n$. Con T igual a cien y n igual a cien, sale cerca del 63 por ciento. Con n igual a treinta, cerca del 26 por ciento. Un suceso «centenario» tiene una probabilidad bastante alta de ocurrir durante la vida de una hipoteca de treinta años.

### Valor en riesgo, expected shortfall y su diferencia

El valor en riesgo a nivel p es un cuantil: el valor que la pérdida supera con probabilidad uno menos p. Es una frontera. Dice dónde empieza la zona mala, pero nada sobre lo que hay dentro. El expected shortfall a nivel p promedia las pérdidas que superan esa frontera. Responde a la pregunta «si estoy en la zona mala, ¿cuánto pierdo en promedio?».

Dos distribuciones pueden tener el mismo valor en riesgo y expected shortfalls muy distintos. Lo que más separa a ambas medidas es la cola más allá del cuantil. Por eso el expected shortfall es más informativo, pero también más difícil de estimar, ya que depende de la parte de la cola con menos datos.

### Dependencia en los extremos

La correlación es un resumen del comportamiento conjunto de todo el rango de datos. Pero el riesgo conjunto depende de lo que pasa cuando ambas variables son altas a la vez. La dependencia de cola superior se define como el límite de la probabilidad de que una variable supere su cuantil q sabiendo que la otra lo hizo, cuando q se acerca a uno. Si ese límite es cero, los extremos son asintóticamente independientes. Si es positivo, hay una tendencia a extremos simultáneos.

Una cópula permite separar esa estructura. La idea es describir las variables por sus distribuciones individuales y luego pegarlas con una función que solo contiene la dependencia. El gran mérito de las cópulas es dar nombre al problema. Su gran peligro es que elegir una forma concreta es una hipótesis difícil de comprobar justo donde hay menos datos.

### No estacionariedad y comprobación

Si el clima cambia, si un mercado cambia de régimen o si una población crece, el pasado deja de ser una buena muestra del futuro. Los modelos no estacionarios hacen que los parámetros dependan de una covariable, por ejemplo el tiempo. Eso aumenta la flexibilidad, pero también el riesgo de ajustar ruido como si fuera tendencia.

Para saber si un modelo funciona se usa el backtesting: se compara lo previsto con lo ocurrido. Con sucesos raros, la comprobación es débil, porque hay pocos casos. Por eso el backtesting de extremos es tanto un ejercicio técnico como un ejercicio de humildad: a veces solo puede decir «no hay evidencia suficiente para rechazar el modelo», lo cual no equivale a «el modelo es correcto».

## Ejemplos guiados

Todas las cifras de esta sección se calcularon ejecutando código en Python antes de escribirlas. Sigue cada paso con lápiz y comprueba al final. Los datos son ficticios o simulados con semilla fija.

### Ejemplo 1: comparar tres colas en el mismo punto

Queremos saber qué tan probable es superar el valor 10 con tres modelos: exponencial de tasa uno, Pareto de índice 2 con mínimo 1 y normal estándar (esta última, en el valor 5, que ya es muy grande para ella).

Paso 1. Para la exponencial, la supervivencia es $e^{-x}$. En x igual a 10 sale $e^{-10}$, que es aproximadamente 0,0000454, o sea unas 4,5 en cien mil.

Paso 2. Para la Pareto, la supervivencia es $x^{-2}$. En x igual a 10 sale uno entre cien, es decir, 0,01.

Paso 3. Para la normal, la probabilidad de superar 5 es aproximadamente 2,87 por diez a la menos siete, unas tres en diez millones. Ya con 6 baja a casi uno por mil millones.

Comparación: la Pareto da en 10 una probabilidad unas 220 veces mayor que la exponencial (0,01 dividido entre 0,0000454). Y frente a la normal en 5, la Pareto en 10 es decenas de miles de veces más probable. La lección es que el modelo de cola cambia la respuesta en órdenes de magnitud.

```python
from math import exp, erfc, sqrt
print(exp(-10), 10**-2, 0.5*erfc(5/sqrt(2)))
```

### Ejemplo 2: niveles de retorno con una Gumbel

Supón máximos anuales de un fenómeno ficticio con distribución Gumbel de posición 50 y escala 10. Calculamos el nivel de retorno con la fórmula $\mu - \sigma\ln(-\ln(1-1/T))$.

Para T igual a 10: 1 menos 0,1 es 0,9; el logaritmo de 0,9 es aproximadamente menos 0,10536; cambiado de signo, 0,10536; su logaritmo natural es aproximadamente menos 2,2504. El nivel es 50 más 10 por 2,2504, es decir, 72,5.

Con el mismo procedimiento: T igual a 50 da 89,0; T igual a 100 da 96,0; y T igual a 1000 da 119,1. Observa que pasar de cien a mil años solo añade unos 23 puntos, porque la cola Gumbel crece como un logaritmo.

Ahora la probabilidad de ver al menos una vez el nivel de cien años en un horizonte: en 30 años es 1 menos 0,99 elevado a 30, que da 0,260. En 50 años da 0,395. En 100 años, 0,634. La comprobación con código coincide con estas cifras.

```python
from math import log
mu, s = 50, 10
print([round(mu - s*log(-log(1-1/T)), 1) for T in (10, 50, 100, 1000)])
print([round(1-0.99**n, 3) for n in (30, 50, 100)])
```

### Ejemplo 3: lo que cambia la forma xi

Mantengamos posición 50 y escala 10, pero dejemos que la forma varíe. Para el nivel de retorno a cien años con la fórmula de la GEV: con forma cero sale 96,0; con 0,1 sale 108,4; con 0,2 sale 125,5; y con 0,3 sale 149,2. A mil años las cifras son 119,1, 149,5, 199,0 y 281,4.

Mira el último número: con forma 0,3, el nivel de mil años es más del doble que con forma cero. Y entre las formas 0,1 y 0,3, que bien podrían ser indistinguibles con treinta máximos anuales, la diferencia a mil años es de 132 unidades. Esa es la razón por la que los intervalos para cuantiles extremos son tan anchos y por la que un solo número sin margen de error es engañoso. Con forma negativa, menos 0,2, el nivel de cien años baja a 80,1: hay un techo.

```python
from math import log
def gev(T, mu, s, xi):
    y = -log(1-1/T)
    return mu + s/xi*(y**(-xi) - 1)
print([round(gev(100, 50, 10, xi), 1) for xi in (0.1, 0.2, 0.3)])
```

### Ejemplo 4: un cuantil extremo con la GPD y su expected shortfall

Datos ficticios de pérdidas. Umbral u igual a 100. La probabilidad de superarlo es $\zeta_u = 0{,}05$. Las excedencias siguen una GPD con escala 20 y forma 0,2. Queremos el cuantil del 99,9 por ciento.

Paso 1. La probabilidad que queremos superar es 0,001. Su cociente con la del umbral es 0,001 dividido entre 0,05, o sea 0,02.

Paso 2. Elevamos 0,02 a la menos 0,2. Es el inverso de 0,02 elevado a 0,2, que da aproximadamente 2,1870.

Paso 3. Restamos uno: 1,1870. Multiplicamos por escala sobre forma, 20 dividido entre 0,2, es decir, 100: 118,7.

Paso 4. Sumamos el umbral: 100 más 118,7 es 218,7. Ese es el cuantil del 99,9 por ciento.

Para otros niveles: el cuantil del 99 por ciento da 138,0; el del 99,5 por ciento, 158,5; y el del 99,99 por ciento, 346,6.

El expected shortfall al mismo nivel se calcula como el cuantil más la escala menos forma por umbral, todo dividido entre uno menos la forma. Con las cifras: (218,7 más 20 menos 0,2 por 100) dividido entre 0,8, que da 273,3. La pérdida media dentro de la zona mala es unas 25 por ciento mayor que el cuantil.

Y la sensibilidad: con forma 0,1 el cuantil del 99,9 por ciento baja a 195,8; con forma 0,3 sube a 248,9. De nuevo, la forma manda.

```python
u, sg, xi, z = 100, 20, 0.2, 0.05
q = lambda p: u + sg/xi*(((1-p)/z)**(-xi) - 1)
v = q(0.999); es = (v + sg - xi*u)/(1-xi)
print(round(q(0.99),1), round(v,1), round(es,1))
```

### Ejemplo 5: valor en riesgo y expected shortfall en una Pareto

Tomemos una Pareto con mínimo 1 e índice 3. El cuantil del 99 por ciento resuelve $x^{-3} = 0{,}01$, de modo que x es 0,01 elevado a menos un tercio, aproximadamente 4,64. Para una Pareto, el expected shortfall al mismo nivel es el cuantil multiplicado por alfa dividido entre alfa menos uno. Con alfa igual a 3, el factor es 1,5, y sale 6,96.

Si el índice bajara a 1,5, el factor sería 3 y el expected shortfall sería tres veces el cuantil. Si bajara a 1, el expected shortfall no existiría, porque la media es infinita. La lección es que la distancia entre las dos medidas es una medida de lo pesada que es la cola.

```python
a = 3
v = 0.01**(-1/a)
print(round(v, 2), round(v*a/(a-1), 2))
```

### Ejemplo 6: el máximo de mil exponenciales

Simulamos 5.000 veces el máximo de 1.000 variables exponenciales de tasa uno, con semilla fija. El promedio de esos 5.000 máximos sale 7,49. La teoría dice que el máximo de n exponenciales tiene una media que se acerca a $\ln n + \gamma$, donde $\gamma \approx 0{,}5772$ es la constante de Euler–Mascheroni. Con n igual a mil, ese valor es 6,908 más 0,577, o sea 7,485. Coinciden.

También, la proporción de máximos que supera $\ln n + 3$ es 0,0466 en la simulación, y la teoría de Gumbel da $1 - \exp(-e^{-3}) = 0{,}0486$. Con 5.000 repeticiones esa diferencia entra en el error de simulación. Fíjate en que ni el máximo ni su dispersión dependen de los detalles de las exponenciales individuales, solo de que sean mil.

```python
import random
from math import log
random.seed(1)
m = [max(random.expovariate(1) for _ in range(1000)) for _ in range(5000)]
print(sum(m)/5000, log(1000) + 0.5772156649)
```

### Ejemplo 7: estimar el índice de cola con Hill

Generamos veinte mil datos de una Pareto de índice 2 con semilla fija. El estimador de Hill con los k mayores datos calcula el promedio de los logaritmos de cada dato dividido por el k-ésimo mayor. Ese promedio estima uno dividido entre alfa. Con k igual a 100, 500 y 2.000 se obtienen 0,501, 0,489 y 0,499. Los índices correspondientes son 1,998, 2,046 y 2,005, todos cercanos al valor verdadero, 2.

Esto funciona porque la muestra es una Pareto exacta. Con datos reales, cuyo comportamiento solo se parece a una Pareto a partir de cierto punto, el valor de k importa mucho, y de ahí la clase de Selección de umbral.

```python
import random
from math import log
random.seed(5)
x = sorted(((1-random.random())**(-1/2) for _ in range(20000)), reverse=True)
for k in (100, 500, 2000):
    h = sum(log(x[i]/x[k]) for i in range(k))/k
    print(k, round(h, 3), round(1/h, 3))
```

### Ejemplo 8: dependencia de cola con dos cópulas

Simulamos pares con correlación 0,7 de dos maneras: una normal bivariante y una t con tres grados de libertad. En cada una miramos, entre los casos en que la primera variable supera su cuantil del 99 por ciento, qué fracción de veces la segunda también lo supera. En la simulación con la normal salió alrededor de 0,27, y con la t, alrededor de 0,48.

Con unas 4.000 observaciones condicionadas, el margen de error de cada fracción ronda dos centésimas, de modo que lo sólido es la diferencia: la t casi duplica la probabilidad de extremos simultáneos. La correlación era idéntica. Lo que cambió es la cola. Para la normal, además, esa fracción tiende a cero al subir el cuantil, y para la t no.

### Ejemplo 9: cuántas superaciones son demasiadas

Un modelo anuncia un cuantil del 99 por ciento diario. En 250 días se esperan 2,5 superaciones. Si el modelo es correcto, el número de superaciones sigue una binomial de 250 pruebas y probabilidad 0,01. La probabilidad de ver dos o más es 0,714. De ver cinco o más, 0,108. De ver seis o más, 0,041. De ver ocho o más, 0,004.

Interpretación: ver cinco superaciones no basta para sospechar del modelo, pues pasaría más de una vez de cada diez con un modelo correcto. Ver ocho ya es muy raro. Pero entre cinco y ocho hay una zona gris, y con tan pocos casos la prueba no puede distinguir bien un modelo bueno de uno ligeramente optimista. Esa es la debilidad estructural del backtesting de extremos.

```python
from math import comb
n, p = 250, 0.01
print([round(sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1)),3) for k in (2,5,6,8)])
```

## Errores frecuentes y malentendidos

**Creer que «una vez cada cien años» significa «cada cien años».** Cada año es un intento nuevo. La probabilidad de al menos una superación en cien años es de aproximadamente 63 por ciento, no del cien por cien, y el suceso puede ocurrir en años consecutivos.

**Extrapolar sin preguntar cuántos datos hay.** Una fórmula entrega una cifra para el nivel de mil años aunque los datos cubran treinta. La cifra será matemáticamente correcta dentro del modelo y puede ser muy frágil fuera de él.

**Asumir que la normal basta.** La normal subestima las colas de muchos fenómenos. Si los datos tienen cola pesada, ajustar una normal puede hacer que se declare «imposible» algo que ocurre con regularidad.

**Confundir cola pesada con valores grandes.** Una distribución puede tener valores medios grandes y cola ligera, o valores medios pequeños y cola pesada. Lo pesado es la velocidad a la que cae la probabilidad, no la magnitud típica.

**Elegir el umbral por comodidad.** Escoger un umbral que deje justo muchos datos, sin mirar la estabilidad, produce estimaciones aparentemente precisas pero sesgadas.

**Ignorar el agrupamiento.** Las excedencias suelen llegar en rachas, porque un temporal dura días y una crisis dura semanas. Tratar cada día de la racha como independiente exagera la información disponible y estrecha artificialmente los intervalos.

**Creer que diversificar siempre reduce el riesgo de cola.** Con colas pesadas y dependencia de cola, combinar fuentes ayuda menos de lo esperado, porque los extremos tienden a llegar juntos.

**Reportar un número sin intervalo.** Un nivel de retorno sin intervalo transmite precisión que no existe. En extremos, el intervalo suele ser tan informativo como la estimación puntual.

**Interpretar un backtesting que «pasa» como prueba de corrección.** No rechazar un modelo con pocos datos no lo confirma. Solo dice que los datos no bastan para descartarlo.

**Confundir el valor en riesgo con la peor pérdida.** El valor en riesgo es un cuantil. Una pérdida mayor no es imposible: es una de las que quedan en la cola, con la probabilidad restante.

**Creer que la correlación describe la dependencia en los extremos.** Dos modelos con la misma correlación pueden tener probabilidades de extremos conjuntos muy diferentes, como mostró el ejemplo de las dos cópulas.

**Suponer que el pasado es estacionario.** Si hay tendencia o cambios de régimen, un nivel de retorno calculado con todo el historial mezcla situaciones distintas.

**Pensar que los métodos predicen cuándo ocurrirá.** La teoría de extremos habla de frecuencias a largo plazo y de magnitudes. No anuncia fechas. Tampoco la inteligencia artificial ni la computación cuántica pueden predecir un suceso genuinamente aleatorio.

## Glosario bilingüe

- **Cola / tail**: parte de la distribución que describe los valores muy grandes (o muy pequeños).
- **Función de supervivencia / survival function**: probabilidad de superar un valor dado.
- **Cola pesada / heavy tail**: cola cuya probabilidad cae más despacio que una exponencial.
- **Cola subexponencial / subexponential tail**: cola donde un total muy alto se explica por un único valor muy grande.
- **Variación regular / regular variation**: cola que decae como una potencia del valor.
- **Índice de cola / tail index**: exponente de la potencia que gobierna una cola regularmente variable.
- **Máximo por bloque / block maximum**: mayor valor de cada bloque de datos, por ejemplo cada año.
- **GEV / generalized extreme value**: distribución límite de los máximos por bloque.
- **GPD / generalized Pareto distribution**: distribución límite de las excedencias sobre un umbral alto.
- **Parámetro de forma / shape parameter**: parámetro, escrito xi, que decide la pesadez de la cola.
- **Gumbel**: caso de la GEV con forma cero.
- **Umbral / threshold**: valor a partir del cual se consideran los datos extremos.
- **Excedencia / exceedance**: cuánto supera un dato al umbral.
- **Nivel de retorno / return level**: valor que se supera en promedio una vez cada cierto número de periodos.
- **Periodo de retorno / return period**: tiempo medio entre superaciones de un nivel.
- **Cuantil / quantile**: valor bajo el cual queda una proporción dada de la distribución.
- **Valor en riesgo / value at risk**: cuantil alto de la distribución de pérdidas.
- **Expected shortfall / expected shortfall (ES)**: pérdida media condicionada a superar el valor en riesgo.
- **Dependencia de cola / tail dependence**: tendencia de dos variables a ser extremas a la vez.
- **Cópula / copula**: función que une distribuciones individuales en una conjunta.
- **Estimador de Hill / Hill estimator**: estimador del índice de cola basado en los mayores datos.
- **Estrés inverso / reverse stress testing**: búsqueda de los escenarios que producen un daño inaceptable.
- **Evento compuesto / compound event**: resultado extremo producido por la combinación de factores.
- **No estacionariedad / nonstationarity**: parámetros que cambian con el tiempo.
- **Backtesting / backtesting**: comparación de las predicciones de riesgo con lo ocurrido.
- **Verosimilitud perfil / profile likelihood**: método de intervalo que recorre un parámetro y reajusta los demás.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con los ejercicios y con la autoevaluación.

Podrás distinguir una cola ligera, una exponencial y una pesada, explicar por qué la escala logarítmica ayuda a verlas y calcular probabilidades de superación con fórmulas sencillas. Podrás explicar qué es el máximo de un bloque, por qué su distribución converge a la GEV y qué significa cada uno de sus tres parámetros.

Podrás elegir entre máximos por bloque y excedencias sobre un umbral, justificar el tamaño del bloque o el umbral, y ajustar una GEV o una GPD con una herramienta de cálculo. Sabrás calcular niveles de retorno y cuantiles extremos, e interpretarlos sin caer en la trampa de «una vez cada cien años». Podrás calcular el valor en riesgo y el expected shortfall en casos sencillos y explicar sus diferencias y sus límites.

También podrás explicar por qué la correlación no describe la dependencia en los extremos, qué hace una cópula y por qué la elección de una cópula es una hipótesis. Podrás diseñar un escenario adverso y un estrés inverso, razonar sobre eventos compuestos y señalar cuándo una serie no es estacionaria. Y, sobre todo, podrás poner un intervalo a un cuantil extremo y comunicarlo con claridad a una persona que no es especialista, sin exagerar ni tranquilizar de más.

## El hilo entre las clases

Las veintisiete clases cuentan una sola historia en cinco actos.

El primer acto trata de qué es una cola. Colas pesadas, Colas subexponenciales, Regular variation e Índice de cola construyen el vocabulario: ligera, exponencial, pesada y la medida alfa. Sin este acto, el resto no tiene cimiento, porque todo lo demás depende de la forma de la cola.

El segundo acto trata del máximo. Máximos, GEV y Block maxima muestran que el mayor valor de un bloque tiene un comportamiento ordenado y que la familia de distribuciones posibles es muy pequeña. Es el acto del teorema central de los extremos.

El tercer acto es el espejo del segundo. Excedencias, GPD, Peaks over threshold y Selección de umbral cuentan la misma historia mirando lo que pasa del umbral. La conexión entre los actos segundo y tercero es el parámetro de forma, que es el mismo en ambos.

El cuarto acto es el de las cifras que se entregan. Estimación de parámetros extremos, Cuantiles extremos, Niveles de retorno, Incertidumbre de parámetros e Intervalos para cuantiles extremos convierten la teoría en números con margen de error. Aquí se aprende que cuanto más lejos extrapolas, más ancho es el intervalo.

El quinto acto es el de las decisiones. Dependencia de cola, Cópulas, Riesgo agregado de cola, Expected shortfall, Escenarios adversos, Estrés inverso, Eventos compuestos y Eventos raros llevan los extremos al terreno de varios factores y varias fuentes. Modelos no estacionarios, Backtesting y Comunicación de incertidumbre cierran con las preguntas finales: ¿el modelo sigue valiendo?, ¿ha funcionado?, ¿cómo lo explico?

Hay un hilo que cose los cinco actos: la tensión entre lo que los datos dicen y lo que se les pide. Los datos cubren la zona central. Las decisiones importan en la cola. La teoría de valores extremos tiende un puente entre ambas zonas, pero el puente tiene un peaje, la incertidumbre, y el bloque enseña a pagarlo con honestidad.

## Debates abiertos y límites

Este bloque toca asuntos en los que la comunidad no está de acuerdo, y conviene presentarlos como tales.

El primero es qué tan lejos se puede extrapolar. La teoría justifica el paso del máximo observado a niveles algo más altos. Pero pedir el nivel de diez mil años con treinta años de datos es otra cosa. Hay quien defiende que esa cifra, con su intervalo, sigue siendo útil, y quien sostiene que es una ficción con apariencia técnica. Cada postura tiene argumentos, y la prudencia aconseja combinar el modelo con juicio de expertos y con escenarios.

El segundo es la elección del umbral. No existe un método universalmente aceptado. Hay herramientas gráficas, criterios automáticos y enfoques bayesianos, y a menudo no coinciden. La decisión sigue teniendo un componente de criterio personal que conviene documentar.

El tercero es el valor en riesgo frente al expected shortfall. Se debate cuál es mejor como medida y cuál es más fácil de comprobar con datos. El expected shortfall tiene propiedades matemáticas deseables, pero es más difícil de evaluar con pocos casos. Qué medida usa una institución concreta depende de su regulación vigente, que debe consultarse en la fuente primaria y no se presume universal.

El cuarto es la no estacionariedad. Si el entorno cambia, ¿cuántos datos antiguos siguen siendo informativos? Descartarlos pierde información y conservarlos mezcla regímenes. No hay respuesta única, y los modelos con covariables ayudan solo si la covariable está bien elegida.

El quinto es el papel de los modelos de dependencia. Las cópulas son una herramienta popular, pero distintas elecciones dan distintos riesgos conjuntos con los mismos datos. Es un límite real: la dependencia en la cola se infiere de muy pocos casos.

Y un límite general. Ningún método de este bloque anticipa una catástrofe concreta ni sustituye al conocimiento físico, institucional o económico del fenómeno. Un modelo estadístico describe frecuencias bajo supuestos. Cuando los supuestos fallan, también falla el modelo. Por eso se insiste en el diagnóstico, en los escenarios y en la comunicación honesta de lo que no se sabe.

## Cómo estudiar el bloque

Sigue la secuencia de las clases y no te saltes la primera fase. El núcleo conceptual da el vocabulario y las intuiciones. La segunda fase las afina y las lleva a decisiones. Si vas con prisa, lee primero las tres secciones de conceptos sobre la cola, el máximo y las excedencias, porque casi todo lo demás es consecuencia de ellas.

Practica con simulaciones. Con una biblioteca estándar basta para generar datos de una Pareto, de una exponencial y de una normal, y para ver con tus ojos cómo cambian los máximos. Fija siempre una semilla para repetir los resultados. Repite cada simulación con tamaños distintos y comprueba qué se estabiliza y qué no.

Haz las cuentas a mano al menos una vez. Calcula un nivel de retorno de Gumbel con la fórmula y comprueba el resultado con código. Después cambia la forma y observa cómo se mueve el resultado. Es la forma más rápida de interiorizar por qué la forma manda.

Cuando termines cada clase, escribe en dos líneas qué pregunta responde. Si no puedes, vuelve a leerla. Es un buen test de comprensión.

Acostúmbrate a hacer tres preguntas ante cualquier cifra extrema. La primera: ¿cuántos datos la sostienen? La segunda: ¿cuál es su intervalo? La tercera: ¿qué supuesto la haría falsa? Si no sabes responder alguna, la cifra todavía no está lista para usarse.

Estudia en sesiones cortas y repasa con la autoevaluación. Intenta responder cada pregunta antes de leer la respuesta. Y recuerda que parte de la dificultad es real: este es un tema donde los expertos discrepan, y sentir incomodidad ante la incertidumbre es una señal de que lo estás entendiendo.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan todas estas condiciones. Has estudiado las veintisiete clases en su secuencia, con ejercicios hechos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los nueve ejemplos guiados y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Dibuja a mano la comparación de tres colas en escala logarítmica y explica qué ves. Calcula un nivel de retorno de Gumbel y la probabilidad de que se supere al menos una vez en treinta años. Explica con tus palabras por qué la forma de la GEV domina los cuantiles lejanos. Calcula un cuantil con la GPD y su expected shortfall. Diseña un backtesting sencillo y explica por qué es débil. Y redacta tres frases para comunicar un riesgo extremo con su incertidumbre.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas. Ninguna de las clases de B30 está desarrollada todavía, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Coles, S., *An Introduction to Statistical Modeling of Extreme Values*, Springer: introducción aplicada a la GEV, la GPD y los niveles de retorno. Consulta en línea no verificada de la edición concreta.
- Embrechts, P., Klüppelberg, C. y Mikosch, T., *Modelling Extremal Events for Insurance and Finance*, Springer: tratado sobre colas pesadas, variación regular y extremos. Consulta en línea no verificada de la edición concreta.
- McNeil, A., Frey, R. y Embrechts, P., *Quantitative Risk Management*, Princeton University Press: valor en riesgo, expected shortfall, cópulas y teoría de extremos aplicada al riesgo. Consulta en línea no verificada de la edición vigente.
- de Haan, L. y Ferreira, A., *Extreme Value Theory: An Introduction*, Springer: tratamiento teórico de la teoría de valores extremos. Consulta en línea no verificada.
- Artzner, P., Delbaen, F., Eber, J.-M. y Heath, D., «Coherent Measures of Risk», *Mathematical Finance*: artículo clásico sobre propiedades deseables de las medidas de riesgo. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B29 Medida y ergodicidad](../B29/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B31 Optimización clásica →](../B31/README.md)**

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
