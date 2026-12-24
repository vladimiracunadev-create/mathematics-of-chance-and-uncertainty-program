<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 23 — Inferencia frecuentista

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

**[← B22 Muestreo](../B22/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B24 Inferencia bayesiana →](../B24/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 23 — Inferencia frecuentista](../../assets/diagramas/bloques/B23.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta que aparece en casi cualquier trabajo con datos: ¿qué puedo afirmar sobre el mundo a partir de una muestra pequeña? Tienes unas cuantas mediciones, encuestas o resultados. Quieres hablar de algo mucho más grande que ellos. Quizá de todos los lotes que saldrán mañana de una fábrica, o de todas las personas de un país, o de todas las veces que se repetiría un experimento. Pasar de lo que vimos a lo que no vimos tiene un nombre: inferir.

La inferencia frecuentista es una de las dos grandes escuelas para hacerlo con rigor. Su idea central cabe en una frase. Los parámetros del mundo, como la probabilidad real de que una moneda caiga cara, son números fijos y desconocidos. Lo que cambia de una repetición a otra es la muestra. Por eso la probabilidad se usa para describir cómo se comportaría un procedimiento si lo repitiéramos muchas veces. Cuando decimos «este método acierta el 95 % de las veces», hablamos de la larga serie de repeticiones, no de una verdad particular.

El bloque tiene dos grandes mitades que conviene separar desde el principio. La primera es la estimación: dar un número, o un rango de números, para un parámetro. Aquí viven los estimadores, el sesgo, la consistencia, los intervalos de confianza, la máxima verosimilitud y la información de Fisher. La segunda es la decisión: contrastar una hipótesis y concluir si los datos son compatibles con ella. Aquí viven la hipótesis nula, el valor p, los errores de tipo I y II, la potencia y las pruebas más usadas.

Sobre esas dos mitades se apoya una tercera capa, la más moderna y quizá la más importante en la práctica: la que vigila la calidad de las conclusiones. ¿Qué pasa si hago muchas pruebas a la vez? ¿Qué significa de verdad un valor p pequeño? ¿Por qué tantos resultados publicados no se repiten al volver a medirlos? ¿Qué tan sensible es mi conclusión a que mi modelo no sea exactamente cierto? Las últimas clases del bloque existen para que no te quedes con la mecánica de las fórmulas y sepas, además, cuándo desconfiar de ellas.

Un aviso sobre el tono y los datos. Todos los ejemplos de esta guía son ficticios o sintéticos. No hay recomendaciones de apuesta, de inversión ni consejos médicos o jurídicos. Las cifras que verás se calcularon con código antes de escribirse, y en cada caso se indica cómo comprobarlas. Esta guía explica los conceptos y los métodos de análisis; no sustituye a un curso con ejercicios ni a la revisión de una persona experta en estadística.

Una nota honesta sobre el estado del trabajo. El temario de las 28 clases de este bloque está revisado, pero las clases son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Todo lo que lees aquí es la guía general del bloque, escrita para que sepas qué se estudiará y por qué. Nada de esto debe leerse como una clase terminada ni revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

B23 exige tres bloques previos: [B18](../B18/README.md) (Variables aleatorias), [B22](../B22/README.md) (Muestreo) y [B27](../B27/README.md) (Teoremas límite). La justificación del propio bloque dice que hay que separar estimación, contrastes, decisiones y replicación. Veamos por qué cada requisito es necesario.

De B18 llega el lenguaje básico. Un estimador es una función de variables aleatorias, así que también es una variable aleatoria. Tiene esperanza, varianza y distribución. Sin esa idea, la frase «el estimador es insesgado» no significa nada. Si todavía te cuesta ver que la media de una muestra es una variable aleatoria, vuelve a B18 antes de seguir: es la puerta de entrada a todo el bloque.

De B22 llega la forma de obtener los datos. La inferencia frecuentista supone que la muestra se obtuvo de un modo que conocemos, típicamente al azar y de manera independiente. Si la muestra está sesgada por cómo se recogió, ninguna fórmula lo arregla después. El bloque de muestreo te enseña a reconocer ese riesgo y a distinguir entre error aleatorio, que la inferencia sabe medir, y error sistemático, que no puede medir por sí sola.

De B27 llegan los teoremas límite: la ley de los grandes números y el teorema central del límite. Son el motor oculto del bloque. La consistencia de un estimador es, en el fondo, una ley de los grandes números. Los intervalos aproximados y las pruebas z funcionan porque, para muestras grandes, la media se comporta casi como una normal. Cuando llegues a las clases sobre intervalos asintóticos, verás una y otra vez la huella de B27.

¿Por qué no antes? Porque estas ideas se apoyan en la anterior. ¿Por qué no después? Porque los bloques siguientes las necesitan. Entre los bloques cercanos de la ruta están [B24](../B24/README.md) (Inferencia bayesiana), que ofrece una respuesta alternativa a las mismas preguntas, y [B25](../B25/README.md) (Regresión y causalidad), que aplica estimación y contrastes a modelos con varias variables. Conviene haber visto primero la versión frecuentista para poder compararla con la bayesiana con criterio.

Hay también una razón de método. Este programa insiste en separar lo que un cálculo dice de lo que alguien quiere que diga. La inferencia frecuentista es el lugar donde esa distinción se pone a prueba cada día, porque sus resultados se citan, se publican y se malinterpretan constantemente. Aprenderla con cuidado es una forma de proteger tus propias conclusiones y de leer con ojo crítico las de los demás.

## Antes de empezar

Para seguir este bloque con comodidad necesitas tener a mano cuatro ideas. Si alguna te suena lejana, repásala en el bloque indicado.

La primera es la esperanza y la varianza de una variable aleatoria ([B18](../B18/README.md)). La esperanza, o valor esperado, es el promedio que se obtendría en una repetición infinita. La varianza mide cuánto se dispersan los valores alrededor de ese promedio. La desviación típica es su raíz cuadrada y tiene las mismas unidades que los datos.

La segunda es la idea de muestra aleatoria simple ([B22](../B22/README.md)): n observaciones independientes y obtenidas del mismo modo. Escribiremos n para el tamaño de la muestra. Las observaciones se nombran X₁, X₂, …, Xₙ cuando todavía no las hemos visto, y x₁, x₂, …, xₙ cuando ya tenemos los números concretos. Esa diferencia entre mayúscula y minúscula es sutil y clave: la mayúscula es azar, la minúscula es un dato fijo.

La tercera es el teorema central del límite ([B27](../B27/README.md)): para muestras grandes, la media muestral se distribuye aproximadamente como una normal, con error estándar igual a la desviación típica dividida entre la raíz de n. El error estándar es simplemente la desviación típica de un estimador. Es el número que nos dice cuánto baila la media de una muestra a otra.

La cuarta es la distribución normal y cómo leer sus áreas. Trabajaremos con valores como 1,645 y 1,96, que dejan un 5 % y un 2,5 % de área en la cola derecha. Si recuerdas que el 95 % central de una normal estándar está entre menos 1,96 y 1,96, ya tienes lo imprescindible.

No necesitas cálculo avanzado para entender las ideas, aunque las clases de máxima verosimilitud, información de Fisher y cota de Cramér-Rao usan derivadas con más protagonismo. Si las derivadas no te son cómodas, esas clases pueden estudiarse con lápiz y calma después de las demás, y el bloque seguirá teniendo sentido.

En cuanto a herramientas, usaremos Python estándar para comprobar cifras. Cuando haga falta un valor de una distribución, lo indicaremos. Una nota sobre la notación: en español escribimos la coma decimal en el texto, como 0,05, y el punto dentro del código, como 0.05, porque es lo que entiende el lenguaje. Cada símbolo nuevo se explica la primera vez que aparece y el glosario final recoge los términos con su equivalente en inglés, útil para leer fuentes de esa lengua.

Por último, un consejo de actitud. Esta materia tiene fama de difícil y de aburrida, y las dos cosas suelen deberse a que se enseña como una colección de recetas. Aquí vamos a hacer lo contrario. Cada prueba y cada intervalo salen de la misma pregunta: si repitiera el estudio muchas veces, ¿qué tanto cambiaría el resultado? Cuando tengas esa pregunta en la cabeza, las fórmulas dejan de ser caprichosas.

## Mapa del bloque

El bloque tiene 28 clases en dos fases. La fase de núcleo conceptual reúne diez clases: estimadores, sesgo, consistencia, intervalos, hipótesis nula, valor p, potencia, errores I y II, comparaciones múltiples y tamaño de efecto. Con ellas tienes el vocabulario completo de la estimación y de los contrastes. La fase de profundización y transferencia reúne dieciocho clases más. Allí se explican los métodos de construcción de estimadores, las pruebas concretas, las correcciones para muchas pruebas y las cuestiones de calidad y replicación.

El diagrama siguiente muestra cómo se apoyan los temas unos en otros. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  M[Muestra y estimador] --> S[Sesgo y varianza]
  S --> C[Consistencia]
  M --> V[Máxima verosimilitud y momentos]
  V --> F[Información de Fisher]
  F --> CR[Cota de Cramér-Rao]
  C --> I[Intervalos de confianza]
  I --> H[Hipótesis nula y valor p]
  H --> E[Errores I y II y potencia]
  E --> T[Pruebas z, t, chi-cuadrado, no paramétricas, permutación]
  T --> MM[Comparaciones múltiples: FWER y FDR]
  E --> N[Tamaño de efecto y análisis de potencia]
  MM --> Q[P-hacking, replicación y preregistro]
  N --> Q
  Q --> R[Robustez y especificación errónea]
```

La primera figura resume el recorrido completo. Empieza por la población, con un parámetro fijo pero desconocido. De ella sale una muestra aleatoria, y de la muestra un estimador, que es una regla para convertir datos en un número. Ese estimador tiene una distribución muestral, que describe cuánto variaría si repitiéramos todo. A partir de ahí la figura se bifurca en dos usos de la misma idea: estimar y decidir. Debajo de ambos hay una franja de control de calidad, con las clases que vigilan que la conclusión final no se desbarate.

![Del dato a la decisión: población, muestra, estimador, distribución muestral, y las dos salidas de estimar y decidir](../../assets/diagrams/B23/01-del-dato-a-la-decision.svg)

Mira la figura con calma y fíjate en una cosa: ambas ramas salen de la distribución muestral. No son dos teorías distintas, sino dos preguntas hechas a la misma distribución. «¿Dónde probablemente está el parámetro?» da un intervalo. «¿Es creíble que el parámetro valga tal cosa?» da un contraste.

La segunda figura se centra en el corazón de los contrastes. Muestra dos mundos posibles, uno en que la hipótesis nula es cierta y otro en que lo es la alternativa, y un umbral de decisión que los separa.

![Errores de tipo I y II y potencia: dos curvas normales, un umbral y las áreas de alfa, beta y potencia](../../assets/diagrams/B23/02-errores-y-potencia.svg)

La curva oscura de la izquierda es el mundo en el que no pasa nada. La curva verde de la derecha es el mundo en el que sí hay un efecto, aquí de 2,8 errores estándar. La línea roja discontinua es el umbral de 1,645: si el estadístico lo supera, rechazamos la hipótesis nula. El área roja bajo la curva oscura es alfa, la probabilidad de rechazar por error cuando no hay efecto, 5 %. El área amarilla bajo la curva verde, a la izquierda del umbral, es beta, la probabilidad de no detectar un efecto que sí existe, 12,4 %. El área verde a la derecha del umbral es la potencia, 87,6 %. Fíjate en que si mueves el umbral a la derecha, alfa baja, pero beta sube. Esa tensión se estudiará con detalle en las clases de errores y de potencia.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B23-C01 — Estimadores](B23-C01.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C03 — Sesgo](B23-C03.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C05 — Consistencia](B23-C05.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C07 — Intervalos](B23-C07.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C09 — Hipótesis nula](B23-C09.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C11 — Valor p](B23-C11.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C13 — Potencia](B23-C13.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C15 — Errores I y II](B23-C15.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C17 — Comparaciones múltiples](B23-C17.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C19 — Tamaño de efecto](B23-C19.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C21 — Máxima verosimilitud](B23-C21.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C22 — Método de momentos](B23-C22.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C23 — Información de Fisher](B23-C23.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C24 — Cota de Cramér-Rao](B23-C24.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C25 — Propiedades de estimadores](B23-C25.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C26 — Intervalos exactos y asintóticos](B23-C26.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C27 — Pruebas z y t](B23-C27.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C28 — Pruebas chi-cuadrado](B23-C28.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C29 — Pruebas no paramétricas](B23-C29.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C30 — Pruebas de permutación](B23-C30.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C31 — Control FWER y FDR](B23-C31.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C32 — Equivalencia y no inferioridad](B23-C32.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C33 — Análisis de potencia previo](B23-C33.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C34 — Intervalos de predicción](B23-C34.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C35 — Interpretación incorrecta del valor p](B23-C35.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C36 — P-hacking y análisis multiverso](B23-C36.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C37 — Replicación y preregistro](B23-C37.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
| [B23-C38 — Robustez a especificación errónea](B23-C38.md) | 📝 ficha (por desarrollar) | B18, B22, B27 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase del bloque. Todas son fichas por desarrollar: el temario está revisado, pero ninguna de estas 28 clases está desarrollada todavía. Cada descripción plantea la pregunta de la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta.

### B23-C01 — Estimadores

La pregunta es cómo convertir una muestra en un número que represente a un parámetro desconocido. Un estimador es una regla, una función de los datos. La media muestral es el ejemplo más sencillo: sumas y divides entre n. Lo importante es que, antes de ver los datos, el estimador es una variable aleatoria, y por eso tiene una distribución. Si tiras un dado diez veces y calculas el promedio, otra tanda de diez tiradas dará otro promedio. Lo que cuesta es separar el estimador, que es la regla, de la estimación, que es el número concreto que sale con unos datos dados. Esta clase abre el bloque y se apoya en las variables aleatorias de B18. Sin ella no se entiende ninguna de las siguientes.

### B23-C03 — Sesgo

¿Acierta en promedio el estimador? El sesgo es la diferencia entre la esperanza del estimador y el valor verdadero del parámetro. Si es cero, decimos que el estimador es insesgado. La imagen típica es la de un tirador: un estimador sesgado agrupa los disparos lejos de la diana, aunque estén juntos. El ejemplo clásico es la varianza: dividir la suma de cuadrados entre n da un estimador con sesgo, y dividir entre n menos 1 lo corrige. Cuesta aceptar que un estimador con algo de sesgo puede ser mejor que uno insesgado si su dispersión es mucho menor. Se conecta con la clase siguiente, que mira qué ocurre al crecer la muestra.

### B23-C05 — Consistencia

La consistencia pregunta qué pasa cuando tienes cada vez más datos. Un estimador es consistente si se acerca al valor verdadero al aumentar n. Es la versión, aplicada a estimadores, de la ley de los grandes números de B27. Un ejemplo útil es la frecuencia relativa de caras: con 10 tiradas puede estar lejos de la mitad, con 10.000 casi seguro está cerca. Lo que suele costar es distinguir consistencia de insesgadez, porque un estimador puede ser sesgado en muestras pequeñas y consistente, o insesgado y no consistente. Esta clase da sentido a las aproximaciones para muestras grandes que aparecerán en intervalos y pruebas.

### B23-C07 — Intervalos

Un número solo no dice cuánto debemos fiarnos de él. Un intervalo de confianza añade una banda de incertidumbre. Un intervalo del 95 % se construye con un procedimiento que, repetido muchas veces, captura el parámetro en el 95 % de las ocasiones. Un ejemplo: la altura media de una muestra más o menos dos errores estándar. Lo difícil es la interpretación: el 95 % es una propiedad del método, no una probabilidad de que el parámetro esté dentro de este intervalo concreto. Es la clase donde la mentalidad frecuentista se nota más. Conecta con la consistencia, porque a más datos el intervalo se estrecha, y con los contrastes, que pueden leerse como intervalos.

### B23-C09 — Hipótesis nula

Un contraste de hipótesis empieza por fijar una afirmación que se pone a prueba, la hipótesis nula, que suele significar «no hay efecto» o «no hay diferencia». Frente a ella se plantea la hipótesis alternativa. La lógica recuerda a un juicio: se mantiene la inocencia salvo que la evidencia sea suficientemente fuerte. Un ejemplo: la moneda es justa frente a que no lo es. Lo que más cuesta es entender que no rechazar la nula no la prueba cierta; solo indica que los datos no bastan para descartarla. Esta clase prepara el valor p y los errores de decisión, y supone los estimadores y su variabilidad.

### B23-C11 — Valor p

El valor p responde a una pregunta muy precisa: si la hipótesis nula fuera cierta, ¿qué probabilidad habría de obtener un resultado al menos tan extremo como el observado? Es un número entre cero y uno. Un ejemplo: 224 caras en 400 tiradas de una moneda supuestamente justa da un valor p cercano a 0,016. Lo difícil es no leerlo como la probabilidad de que la hipótesis nula sea cierta; no es eso. Se calcula bajo el supuesto de que la nula es verdadera. Esta clase es la más malinterpretada del bloque y por eso se revisita en la clase de interpretaciones incorrectas. Conecta con las pruebas z y t, que son las que producen estos valores.

### B23-C13 — Potencia

La potencia es la probabilidad de detectar un efecto cuando de verdad existe. Si una prueba tiene potencia del 80 %, de cada cien estudios con un efecto real, unos ochenta lo detectarían. Depende de tres cosas: el tamaño del efecto, el tamaño de la muestra y el nivel alfa elegido. Un ejemplo: con 400 tiradas, distinguir una moneda que cae cara el 55 % de las veces de una justa solo se logra cerca del 52 % de las veces. Cuesta aceptar que un resultado «no significativo» con potencia baja dice poco. Conecta con la clase de errores y con el análisis de potencia previo.

### B23-C15 — Errores I y II

Todo contraste puede equivocarse de dos maneras. El error de tipo I es rechazar una hipótesis nula que era cierta, una falsa alarma; su probabilidad se llama alfa. El error de tipo II es no rechazar una nula que era falsa, un efecto que se escapa; su probabilidad se llama beta. La potencia es uno menos beta. Piensa en una alarma de incendios: si es muy sensible, suena sin fuego; si es poco sensible, calla ante un incendio. Los dos errores compiten, y solo más datos reducen ambos a la vez. Esta clase es el centro de la segunda figura y conecta con potencia y comparaciones múltiples.

### B23-C17 — Comparaciones múltiples

Si haces una prueba con alfa del 5 %, el riesgo de una falsa alarma es del 5 %. Si haces veinte pruebas independientes sobre efectos que no existen, la probabilidad de al menos una falsa alarma sube a cerca del 64 %. Esa inflación es el problema de las comparaciones múltiples. La clase presenta la idea de corregir los umbrales, de forma sencilla con el método de Bonferroni, que divide alfa entre el número de pruebas. Lo que cuesta es decidir cuántas pruebas «cuentan» realmente. Prepara la clase posterior sobre FWER y FDR y la de p-hacking.

### B23-C19 — Tamaño de efecto

Un valor p pequeño dice que algo es improbable bajo la nula, pero no dice si el efecto importa. El tamaño de efecto mide cuánto se diferencian los grupos, en unidades comprensibles. Una medida frecuente es la diferencia de medias dividida entre la desviación típica. Un ejemplo: una diferencia de 0,02 puntos puede ser «significativa» con una muestra enorme y, aun así, irrelevante en la práctica. Lo que cuesta es fijar qué es «grande» sin recetas mecánicas, porque depende del contexto. Esta clase conecta con la potencia, que depende del efecto, y con la replicación, donde los efectos tienden a encogerse.

### B23-C21 — Máxima verosimilitud

¿Qué valor del parámetro hace más probables los datos que realmente vimos? Esa es la idea de máxima verosimilitud. Se define una función, la verosimilitud, que mide cuán plausible es cada valor del parámetro dado lo observado, y se elige el valor que la maximiza. Un ejemplo: si en 10 tiradas salen 7 caras, la verosimilitud es máxima en 0,7. Cuesta recordar que la verosimilitud no es una probabilidad del parámetro. El método da estimadores con muy buenas propiedades para muestras grandes. Se conecta con la información de Fisher, que mide cuánta curvatura tiene esa función.

### B23-C22 — Método de momentos

Es la receta más antigua y directa para construir estimadores: igualar los momentos teóricos con los de la muestra. El primer momento es la media; el segundo, relacionado con la varianza. Un ejemplo: si los datos siguen una exponencial, cuya media teórica es uno entre la tasa, igualas la media de los datos a esa expresión y despejas la tasa. Es sencillo, pero a veces menos eficiente que la máxima verosimilitud. Lo que cuesta es ver cuántos momentos hacen falta: tantos como parámetros. Conecta con la clase anterior como método alternativo y con las propiedades de estimadores.

### B23-C23 — Información de Fisher

La información de Fisher mide cuánta información sobre el parámetro lleva una observación. Intuitivamente, si la función de verosimilitud es muy puntiaguda alrededor de su máximo, los datos «señalan» con precisión el parámetro; si es plana, no. Un ejemplo: en una exponencial con tasa lambda, la información de una muestra de n datos es n entre lambda al cuadrado. Cuesta ver por qué una cantidad definida con derivadas tiene un significado tan concreto: determina cuánto puede bajar la varianza. Esta clase prepara de forma directa la cota de Cramér-Rao.

### B23-C24 — Cota de Cramér-Rao

Existe un límite inferior para la varianza de cualquier estimador insesgado: no puedes ser más preciso que el inverso de la información de Fisher. Eso es la cota de Cramér-Rao. Sirve para decir si un estimador es «el mejor posible» o si queda margen. Un ejemplo: en la exponencial, la varianza mínima de un estimador insesgado de la tasa es lambda al cuadrado entre n. Lo difícil es recordar las condiciones de regularidad que la cota exige y que no siempre se cumplen. Cierra el arco que empieza con máxima verosimilitud y fisher, y conecta con las propiedades de estimadores.

### B23-C25 — Propiedades de estimadores

Esta clase reúne los criterios para comparar estimadores: sesgo, varianza, error cuadrático medio, consistencia, eficiencia y suficiencia. El error cuadrático medio suma la varianza y el sesgo al cuadrado, y resume la calidad con un solo número. Un ejemplo: un estimador que «encoge» la media hacia cero puede tener sesgo y, aun así, un error cuadrático menor. Lo que cuesta es aceptar que no existe un criterio único: qué estimador es mejor depende de qué pérdida te importa. Se apoya en sesgo, consistencia y Cramér-Rao, y sirve de puente hacia la robustez.

### B23-C26 — Intervalos exactos y asintóticos

Un intervalo exacto tiene la cobertura prometida para cualquier n, pero solo si se cumplen los supuestos del modelo, por ejemplo datos normales. Uno asintótico solo promete la cobertura cuando n es grande. Un ejemplo: para la media de datos normales, el intervalo con la distribución t de Student es exacto; con la normal estándar y una muestra de 10 se queda corto, cubriendo cerca del 91,6 % en lugar del 95 %. Lo que cuesta es saber cuándo «n grande» es suficiente. Se apoya en la clase de intervalos y en el teorema central del límite de B27.

### B23-C27 — Pruebas z y t

Son las pruebas más usadas para comparar medias. La prueba z se usa cuando la desviación típica es conocida o la muestra es grande; la t, cuando hay que estimarla con pocos datos, y su distribución tiene colas más pesadas. Un ejemplo: contrastar si una media de 12,23 difiere de 12 con diez datos. Lo difícil es decidir entre una y dos colas y recordar los supuestos de independencia y normalidad aproximada. Conecta con el valor p, con los intervalos exactos y con las pruebas no paramétricas, que se usan cuando esos supuestos no se sostienen.

### B23-C28 — Pruebas chi-cuadrado

Sirven para datos de conteos: ¿encajan los conteos observados con los esperados? Se calcula la suma, sobre las casillas, de la diferencia al cuadrado entre lo observado y lo esperado, dividida entre lo esperado. Un ejemplo: en una tabla de dos por dos con 200 personas ficticias, se compara si dos grupos eligen de forma distinta entre dos opciones. Cuesta recordar que se necesitan conteos esperados no muy pequeños y que la prueba señala asociación, no causa. Conecta con las pruebas z, porque la chi-cuadrado con un grado de libertad es el cuadrado de una z.

### B23-C29 — Pruebas no paramétricas

¿Qué hacer cuando no quieres suponer una forma concreta para los datos? Las pruebas no paramétricas usan rangos, es decir, el orden de los datos, en lugar de sus valores. Son más robustas ante datos atípicos o muy asimétricos. Un ejemplo: ordenar todos los datos de dos grupos y comparar las sumas de rangos. Lo que cuesta es entender qué hipótesis exactamente se contrasta, porque a menudo no es la igualdad de medias. Se conecta con las pruebas z y t como alternativa y con las pruebas de permutación, que comparten el espíritu de «pocos supuestos».

### B23-C30 — Pruebas de permutación

La idea es muy intuitiva: si la hipótesis nula dice que los grupos no se diferencian, las etiquetas de grupo son intercambiables. Entonces se barajan las etiquetas de todas las formas posibles y se mira qué tan extraordinaria es la diferencia observada. Un ejemplo: con dos grupos de cinco datos hay 252 maneras de repartirlos, y se cuenta en cuántas la diferencia es tan grande como la observada. Cuesta pensar en términos de «todas las reparticiones» en vez de fórmulas. Conecta con el valor p, que aquí se calcula contando, y con las no paramétricas.

### B23-C31 — Control FWER y FDR

Dos filosofías para controlar errores cuando hay muchas pruebas. El FWER, tasa de error por familia, es la probabilidad de cometer al menos una falsa alarma; se controla con Bonferroni o con Holm, que son estrictos. El FDR, tasa de falsos descubrimientos, es la proporción esperada de falsos entre los rechazados; se controla con el procedimiento de Benjamini y Hochberg, que es menos estricto y gana potencia. Un ejemplo: con diez valores p, un método rechaza uno y el otro tres. Cuesta elegir según el objetivo: confirmar o explorar. Continúa la clase de comparaciones múltiples.

### B23-C32 — Equivalencia y no inferioridad

A veces la pregunta no es «¿hay diferencia?» sino «¿son prácticamente iguales?» o «¿el nuevo método no es peor que el actual por más de un margen aceptable?». Fallar en rechazar la nula no prueba equivalencia. Hace falta cambiar el planteamiento: se fija un margen y se contrasta que la diferencia queda dentro de él, por ejemplo con dos pruebas unilaterales o con un intervalo que cae por completo dentro del margen. Cuesta justificar el margen, que es una decisión del dominio, no de la estadística. Conecta con intervalos y tamaño de efecto.

### B23-C33 — Análisis de potencia previo

Antes de recoger los datos conviene calcular cuántos hacen falta. El análisis de potencia previo parte del efecto que quieres detectar, el alfa y la potencia deseada, y despeja n. Un ejemplo: para distinguir una proporción de 0,50 de otra de 0,55 con potencia del 80 %, hacen falta cerca de 783 observaciones. Cuesta fijar un efecto realista, porque efectos pequeños exigen muestras enormes. Un estudio con potencia baja desperdicia recursos y produce resultados poco fiables. Retoma la clase de potencia y la de tamaño de efecto.

### B23-C34 — Intervalos de predicción

Un intervalo de confianza habla de un parámetro; un intervalo de predicción habla de una observación futura. Son distintos y el segundo es siempre más ancho, porque suma dos fuentes de incertidumbre: la del parámetro estimado y la variabilidad propia de un dato nuevo. Un ejemplo: con muchos datos la media se conoce casi exacta, pero una observación individual sigue siendo muy variable. Se confunden con frecuencia. Se apoya en la clase de intervalos y anticipa los modelos de regresión de B25.

### B23-C35 — Interpretación incorrecta del valor p

Esta clase recopila los errores típicos. El valor p no es la probabilidad de que la nula sea cierta, ni la probabilidad de que el resultado se deba al azar, ni mide la importancia del efecto. Un valor p de 0,04 y uno de 0,06 no son tan distintos como sugiere el umbral. Se estudia por qué estas lecturas son tentadoras y cómo reformular las conclusiones. Cuesta porque el lenguaje cotidiano empuja hacia la lectura equivocada. Conecta con el valor p y con la replicación, y es una clase de las más prácticas del bloque.

### B23-C36 — P-hacking y análisis multiverso

El p-hacking consiste en probar caminos hasta que aparece un valor p pequeño: cambiar la variable, quitar datos, redefinir grupos. Aunque cada paso parezca razonable, el conjunto equivale a muchas pruebas sin corregir. Un ejemplo: con veinte contrastes sobre efectos nulos, cerca del 64 % de las veces alguno sale significativo. El análisis multiverso propone lo contrario: mostrar todos los análisis razonables y ver cuánto cambian las conclusiones. Cuesta reconocer los grados de libertad del analista. Conecta con comparaciones múltiples y prepara el preregistro.

### B23-C37 — Replicación y preregistro

Un resultado es más creíble si otra persona, con otros datos, lo repite. La replicación evalúa justo eso. El preregistro es una práctica que consiste en dejar por escrito, antes de ver los datos, la hipótesis, el tamaño de la muestra y el plan de análisis. Así se separa lo confirmatorio de lo exploratorio. Un ejemplo: anunciar con antelación una única prueba principal. Cuesta aceptar que explorar no es malo, siempre que se diga que es exploración. Conecta con el p-hacking y con la potencia previa.

### B23-C38 — Robustez a especificación errónea

Todo modelo es una simplificación. ¿Qué pasa con mis conclusiones si los datos no son normales, si hay dependencia o si la varianza no es constante? La robustez estudia cuán sensible es un procedimiento a que sus supuestos fallen un poco. Un ejemplo: el intervalo para la media suele aguantar bien moderadas desviaciones de la normalidad con muestras grandes, pero no la dependencia entre observaciones. Cuesta no confiar ciegamente en una fórmula. Cierra el bloque y conecta con casi todas las clases, y también con los modelos de B25.

## Conceptos clave paso a paso

Antes de los ejemplos, cinco ideas que sostienen todo el bloque. Léelas despacio. Si las tienes claras, cada clase será una variación de ellas.

### Un número que cambia: la distribución muestral

Imagina que repites un estudio mil veces. Cada vez recoges una muestra nueva y calculas la media. Obtendrás mil medias distintas, parecidas pero no iguales. Si las dibujas en un histograma, verás una campana. Esa campana es la distribución muestral de la media.

Es la idea más importante del bloque porque convierte la incertidumbre en algo medible. El centro de la campana te dice si el estimador acierta en promedio. Su anchura te dice cuánto confiar en una sola muestra. La anchura, medida como desviación típica, se llama error estándar. Para la media de n datos con desviación típica σ (la letra griega sigma, que mide la dispersión de los datos), el error estándar es σ dividida entre la raíz de n. Fíjate en la consecuencia: para reducir el error a la mitad no basta con duplicar los datos; hay que cuadruplicarlos.

El límite de la analogía es que, en la vida real, solo tienes una muestra. La distribución muestral es un objeto teórico, que se aproxima con matemática, con simulación o con remuestreo. Todo el aparato frecuentista consiste en razonar sobre esa campana que nunca llegas a ver entera.

### Sesgo, varianza y error cuadrático

Un estimador puede fallar de dos maneras distintas. Puede tener sesgo, que es un error sistemático: en promedio cae a un lado del valor verdadero. O puede tener varianza alta, que es un error de dispersión: cada muestra da un valor muy distinto. La imagen del tirador al blanco ayuda. Un tirador sesgado agrupa todos los disparos lejos del centro. Uno con varianza alta los reparte por todas partes aunque, en promedio, apunte bien.

El error cuadrático medio junta ambas cosas: es la varianza más el sesgo elevado al cuadrado. Es útil porque permite comparar. Un estimador un poco sesgado pero muy estable puede ganar a uno insesgado y muy variable. La consistencia añade otra pregunta, ya no sobre una muestra fija sino sobre qué ocurre cuando n crece. Un estimador consistente acaba acertando si le das suficientes datos, aunque con pocos tenga sesgo.

### Verosimilitud: mirar los datos desde el parámetro

Normalmente razonamos así: dado un parámetro, ¿qué datos son probables? La verosimilitud invierte la mirada. Dados los datos, ¿qué valores del parámetro los hacen más probables? Si en diez tiradas salen siete caras, la probabilidad de ese resultado es mayor cuando suponemos que la moneda cae cara el 70 % de las veces que cuando suponemos el 50 %. Elegir el valor que maximiza esa probabilidad es el método de máxima verosimilitud.

Hay un malentendido muy frecuente: la verosimilitud no es la probabilidad de que el parámetro valga tal cosa. En el enfoque frecuentista, el parámetro es fijo y no tiene probabilidad. Lo que varía es la plausibilidad relativa de cada valor a la luz de los datos. Dar probabilidades a los parámetros es justamente lo que hace el enfoque bayesiano de B24.

### La lógica del contraste: un argumento por contradicción probabilística

Un contraste de hipótesis es un argumento parecido a la reducción al absurdo, pero con probabilidades. Se supone que la hipótesis nula es cierta. Se calcula qué tan sorprendentes serían los datos bajo esa suposición. Si resultan muy sorprendentes, se duda de la suposición. La medida de sorpresa es el valor p.

Dos puntos delicados. El primero: «muy sorprendente» se fija de antemano con un nivel alfa, a menudo 0,05, que es una convención y no una ley natural. El segundo: un contraste no confirma la nula cuando no la rechaza. Es como un juicio, que declara «no culpable» sin declarar «inocente». Si quieres probar que algo es prácticamente igual a otra cosa, necesitas diseñar una prueba de equivalencia.

### Poder detectar: potencia y tamaño de efecto

La potencia responde a la pregunta complementaria al valor p: si el efecto fuera real, ¿lo detectaría mi estudio? Depende de cuatro piezas conectadas: el tamaño del efecto, el tamaño de la muestra, el nivel alfa y la variabilidad de los datos. Si fijas tres, la cuarta queda determinada. Por eso se puede calcular, antes de recoger los datos, cuántos hacen falta.

El tamaño de efecto, por su parte, evita confundir «detectable» con «importante». Con una muestra gigantesca, cualquier diferencia diminuta se vuelve estadísticamente significativa. Con una muestra pequeña, una diferencia enorme puede pasar inadvertida. Por eso un buen informe da siempre tres cosas: la estimación del efecto, su intervalo y, si procede, el valor p.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Todos los datos son ficticios. Solo se usa la biblioteca estándar de Python; cuando hace falta el valor crítico de la distribución t de Student, se escribe a mano el valor de tablas.

### Ejemplo 1: intervalo de confianza para una media con pocos datos

Una máquina ficticia llena frascos y se miden diez de ellos, en centilitros: 12,1; 11,4; 13,0; 12,6; 11,8; 12,9; 12,3; 11,7; 12,5; 12,0. Queremos un intervalo del 95 % para el llenado medio.

Paso 1: la media muestral es 12,23. Paso 2: la desviación típica muestral, que divide entre n menos 1, es 0,5250. Paso 3: el error estándar es 0,5250 dividido entre la raíz de 10, o sea 0,1660. Paso 4: como solo hay diez datos y la desviación típica se estima, usamos la distribución t con 9 grados de libertad; su valor crítico bilateral al 95 % es 2,2622 (un dato de tablas, consulta en línea no verificada si deseas contrastarlo). Paso 5: el margen de error es 2,2622 por 0,1660, que da 0,3756. El intervalo es de 11,854 a 12,606.

Observa que el intervalo no dice «el 95 % de los frascos mide entre 11,85 y 12,61», ni «hay un 95 % de probabilidad de que la media esté dentro». Dice que el procedimiento, repetido muchas veces, captura la media verdadera en el 95 % de las repeticiones.

```python
from math import sqrt
import statistics as st
x = [12.1, 11.4, 13.0, 12.6, 11.8, 12.9, 12.3, 11.7, 12.5, 12.0]
n = len(x); m = st.mean(x); s = st.stdev(x)
se = s / sqrt(n); t = 2.2622          # valor crítico t(9), 95 % bilateral
print(round(m, 3), round(s, 4), round(se, 4), round(t * se, 4))
print(round(m - t * se, 3), round(m + t * se, 3))
```

### Ejemplo 2: prueba z para una proporción y su potencia

Una moneda ficticia se lanza 400 veces y salen 224 caras. ¿Es compatible con una moneda justa?

Paso 1: la proporción observada es 224/400 = 0,56. Paso 2: bajo la hipótesis nula de que p vale 0,5, el error estándar es la raíz de (0,5 por 0,5 entre 400), que es 0,025. Paso 3: el estadístico z es (0,56 menos 0,5) entre 0,025, es decir, 2,4. Paso 4: el valor p bilateral, la probabilidad de un valor tan lejano en cualquiera de las dos direcciones, es 0,0164. Con alfa de 0,05 se rechaza la nula.

Ahora la potencia. Si la moneda cayera cara el 55 % de las veces, ¿qué probabilidad había de que este mismo plan lo detectara? El cálculo da 0,516. Es decir, solo un poco más de la mitad de las veces. Y si fuera 0,56 la potencia subiría a 0,671. Para lograr una potencia de 0,80 al detectar 0,55 frente a 0,50 harían falta unas 783 tiradas. Moraleja: un plan con 400 observaciones es poco potente para efectos pequeños.

```python
from math import sqrt, erf
Phi = lambda z: 0.5 * (1 + erf(z / sqrt(2)))
n, k, p0 = 400, 224, 0.5
se0 = sqrt(p0 * (1 - p0) / n); z = (k / n - p0) / se0
print(round(z, 3), round(2 * (1 - Phi(abs(z))), 4))
pt = 0.55; sea = sqrt(pt * (1 - pt) / n)
pot = 1 - Phi((1.96 * se0 - (pt - p0)) / sea) + Phi((-1.96 * se0 - (pt - p0)) / sea)
print(round(pot, 3))
n_nec = ((1.959964 * 0.5 + 0.841621 * sqrt(0.55 * 0.45)) / 0.05) ** 2
print(round(n_nec, 1))
```

### Ejemplo 3: diez pruebas a la vez

Un equipo ficticio hace diez pruebas y obtiene, ordenados, estos valores p: 0,001; 0,008; 0,012; 0,021; 0,035; 0,041; 0,049; 0,120; 0,320; 0,760. Sin corregir, siete son menores que 0,05.

Con Bonferroni, el umbral por prueba es 0,05 entre 10, o sea 0,005. Solo la primera lo cumple: se rechaza una. Con Holm se compara el menor con 0,05/10, el siguiente con 0,05/9 (0,00556), y así hasta el primer fallo. El segundo, 0,008, ya no cumple, de modo que también se rechaza solo una. Con Benjamini y Hochberg, que controla la tasa de falsos descubrimientos, los umbrales crecen: 0,005; 0,010; 0,015; 0,020; y así. El tercer valor, 0,012, cumple 0,015; el cuarto, 0,021, no cumple 0,020. Se rechazan las tres primeras.

La diferencia entre siete, uno y tres es enorme y ilustra por qué hay que decidir el método antes de mirar los resultados. Además, el riesgo de al menos una falsa alarma en veinte pruebas independientes sin corregir es 1 menos 0,95 elevado a 20, que da 0,6415.

```python
ps = [0.001, 0.008, 0.012, 0.021, 0.035, 0.041, 0.049, 0.120, 0.320, 0.760]
m = len(ps)
print(sum(p < 0.05 for p in ps), sum(p < 0.05 / m for p in ps))
holm = 0
for i, p in enumerate(ps):
    if p <= 0.05 / (m - i): holm += 1
    else: break
bh = max([i for i, p in enumerate(ps, 1) if p <= 0.05 * i / m] or [0])
print(holm, bh, round(1 - 0.95 ** 20, 4))
```

### Ejemplo 4: máxima verosimilitud en una exponencial

Diez tiempos de espera ficticios, en minutos: 2,1; 0,4; 1,3; 0,7; 3,5; 0,9; 1,8; 0,2; 1,1; 2,0. Suponemos que siguen una exponencial con tasa lambda, la cantidad media de eventos por minuto.

Paso 1: la suma es 14,0 y la media 1,4. Paso 2: el estimador de máxima verosimilitud de lambda es uno dividido entre la media, o sea 0,7143. Paso 3: la información de Fisher de la muestra es n entre lambda al cuadrado, que da 19,6. Paso 4: el error estándar aproximado es uno entre la raíz de 19,6, o sea 0,2259, y la varianza correspondiente 0,0510 coincide con la cota de Cramér-Rao, lambda al cuadrado entre n. Paso 5: un intervalo asintótico del 95 % es 0,7143 más o menos 1,96 por 0,2259, de 0,272 a 1,157.

Con solo diez datos ese intervalo asintótico es aproximado; en muestras pequeñas el estimador 1/media tiene sesgo, y por eso existe la versión corregida (n menos 1) entre la suma, que da 0,6429. Es un buen caso para recordar que «asintótico» significa «cuando n crece».

```python
from math import sqrt
d = [2.1, 0.4, 1.3, 0.7, 3.5, 0.9, 1.8, 0.2, 1.1, 2.0]
n = len(d); lam = n / sum(d); info = n / lam ** 2
print(round(lam, 4), round(info, 2), round(1 / sqrt(info), 4))
print(round(lam - 1.96 / sqrt(info), 3), round(lam + 1.96 / sqrt(info), 3))
print(round((n - 1) / sum(d), 4), round(lam ** 2 / n, 4))
```

### Ejemplo 5: prueba de permutación exacta

Dos grupos ficticios de cinco puntuaciones: A = 14, 17, 19, 22, 25 y B = 10, 12, 15, 16, 18. La media de A es 19,4 y la de B es 14,2: la diferencia observada es 5,2.

Si los grupos no tuvieran efecto, cualquier reparto de las diez puntuaciones en dos grupos de cinco sería igual de plausible. Hay 252 repartos posibles. Se calcula la diferencia de medias en cada uno y se cuenta en cuántos el valor absoluto es al menos 5,2. Resultan 20. El valor p exacto bilateral es 20/252, que da 0,0794. No cruza el 0,05, aunque el tamaño de efecto (diferencia dividida entre la desviación típica combinada) es de 1,38, un efecto grande. Es un buen recordatorio: con diez datos, incluso un efecto grande puede no alcanzar la significación, porque la potencia es baja.

```python
import itertools, statistics as st
A = [14, 17, 19, 22, 25]; B = [10, 12, 15, 16, 18]
obs = st.mean(A) - st.mean(B); v = A + B; cnt = tot = 0
for c in itertools.combinations(range(10), 5):
    ga = [v[i] for i in c]; gb = [v[i] for i in range(10) if i not in c]
    tot += 1; cnt += abs(st.mean(ga) - st.mean(gb)) >= abs(obs) - 1e-12
print(round(obs, 1), cnt, tot, round(cnt / tot, 4))
```

### Ejemplo 6: chi-cuadrado en una tabla de dos por dos

Doscientas personas ficticias se reparten en dos grupos de cien. En el grupo 1, 30 eligen la opción X y 70 la opción Y. En el grupo 2, 45 eligen X y 55 eligen Y. Hay 75 elecciones de X en total y 125 de Y.

Si los grupos no se diferenciaran, esperaríamos que cada uno tuviera 37,5 de X y 62,5 de Y. El estadístico es la suma de (observado menos esperado) al cuadrado entre esperado: (30 − 37,5)²/37,5 más (70 − 62,5)²/62,5 más los dos términos del otro grupo. Da 4,8. Con un grado de libertad, el valor p es 0,0285. Se rechaza al 5 %. Un detalle útil: este estadístico es el cuadrado del z de la comparación de dos proporciones (0,30 frente a 0,45 con proporción combinada 0,375), de modo que ambas pruebas son la misma en este caso.

```python
from math import erfc, sqrt
obs = [[30, 70], [45, 55]]; rows = [100, 100]; cols = [75, 125]; N = 200
chi = sum((obs[i][j] - rows[i] * cols[j] / N) ** 2 / (rows[i] * cols[j] / N)
          for i in range(2) for j in range(2))
print(round(chi, 2), round(erfc(sqrt(chi / 2)), 4))   # p con 1 grado de libertad
```

### Ejemplo 7: lo que promete un intervalo, comprobado por simulación

Simulamos 20.000 muestras de tamaño 10 de una normal con media 50 y desviación típica 8, y en cada una construimos un intervalo de la media. Con el valor crítico t (2,2622), el 94,985 % de los intervalos contiene el 50, casi exactamente el 95 % prometido. Con el valor 1,96 de la normal, que ignora que la desviación típica se estimó, la cobertura baja a 91,605 %. Es la diferencia entre un método exacto y uno asintótico usado fuera de su territorio.

En una segunda simulación, con 100.000 muestras de tamaño 5 de una normal estándar, el estimador de la varianza que divide entre n da en promedio 0,803, cercano al valor teórico de 0,8 (que es (n menos 1) entre n), mientras que el que divide entre n menos 1 da 1,004, cercano al verdadero 1. Así se ve el sesgo con los propios ojos. Los valores exactos dependen de la semilla del generador aleatorio, que aquí es 23 para la varianza y 7 para la cobertura, y pueden variar en el último decimal en otras ejecuciones.

```python
import random, statistics as st
from math import sqrt
random.seed(7); R = 20000; n = 10; cov = 0
for _ in range(R):
    y = [random.gauss(50, 8) for _ in range(n)]
    h = 2.2622 * st.stdev(y) / sqrt(n); cov += abs(st.mean(y) - 50) <= h
print(cov / R)
random.seed(23); N = 100000; a = b = 0
for _ in range(N):
    y = [random.gauss(0, 1) for _ in range(5)]; mu = sum(y) / 5
    ss = sum((v - mu) ** 2 for v in y); a += ss / 5; b += ss / 4
print(round(a / N, 3), round(b / N, 3))
```

## Errores frecuentes y malentendidos

Los errores de este bloque son famosos porque el lenguaje cotidiano los invita. Conviene conocerlos de antemano.

El primero es leer el valor p como la probabilidad de que la hipótesis nula sea cierta. Un valor p de 0,03 no dice que haya un 3 % de probabilidad de que no haya efecto. Dice que, si no lo hubiera, datos así de extremos aparecerían un 3 % de las veces. La probabilidad de la nula dados los datos es otra cosa, y para calcularla se necesita el enfoque bayesiano de B24, con una probabilidad previa.

El segundo es creer que «no significativo» significa «sin efecto». Un estudio con poca potencia no encuentra efectos aunque existan. La ausencia de evidencia no es evidencia de ausencia. Para sostener que algo es irrelevante, hay que diseñar una prueba de equivalencia o, al menos, mostrar un intervalo estrecho alrededor de cero.

El tercero es interpretar el intervalo de confianza como una probabilidad sobre el parámetro. El parámetro es fijo; lo aleatorio es el intervalo. El 95 % describe la fiabilidad del método a largo plazo. Una vez calculado el intervalo con unos datos concretos, o contiene el parámetro o no lo contiene, y nosotros no sabemos cuál de los dos casos es.

El cuarto es confundir significancia estadística con importancia práctica. Con muestras enormes, diferencias minúsculas dan valores p diminutos. Siempre hay que mirar el tamaño del efecto y preguntarse si es relevante en el contexto.

El quinto es hacer muchas pruebas y presentar solo las significativas. Es el corazón del p-hacking, a menudo sin mala intención. Si pruebas veinte hipótesis nulas ciertas, lo esperable es que una salga significativa por azar. Decidir cuántas pruebas harás y cómo, antes de ver los datos, es la mejor protección.

El sexto es tratar 0,05 como un interruptor. Un valor p de 0,049 y uno de 0,051 llevan prácticamente la misma información, pero reciben conclusiones opuestas si se usa el umbral de forma mecánica. El umbral es una convención útil para decidir, no una frontera natural entre lo real y lo irreal.

El séptimo es olvidar los supuestos. Las pruebas z y t suponen independencia. Si los datos son medidas repetidas de las mismas personas, contarlas como independientes infla la información aparente y hace que todo parezca más significativo de lo que es. Ninguna fórmula arregla un diseño defectuoso.

El octavo es creer que un estimador insesgado es siempre el mejor. A veces un estimador algo sesgado pero mucho más estable tiene menor error cuadrático medio. El sesgo es una propiedad útil, no un fin en sí.

El noveno, más sutil, es interpretar un intervalo que incluye cero como «prueba de que el efecto es cero». Un intervalo ancho que incluye cero también incluye efectos enormes. Dice que los datos no distinguen entre ellos, nada más.

## Glosario bilingüe

- **Estimador / estimator**: regla que convierte los datos en una estimación de un parámetro; es una variable aleatoria.
- **Estimación / estimate**: el número concreto que produce un estimador con unos datos dados.
- **Parámetro / parameter**: cantidad fija y desconocida de la población que se quiere conocer.
- **Sesgo / bias**: diferencia entre la esperanza del estimador y el valor verdadero.
- **Consistencia / consistency**: propiedad de acercarse al valor verdadero al crecer la muestra.
- **Error estándar / standard error**: desviación típica de un estimador.
- **Intervalo de confianza / confidence interval**: rango construido con un método que captura el parámetro con frecuencia a largo plazo prefijada.
- **Hipótesis nula / null hypothesis**: afirmación que se pone a prueba, habitualmente «sin efecto».
- **Hipótesis alternativa / alternative hypothesis**: lo que se acepta si se rechaza la nula.
- **Valor p / p-value**: probabilidad, bajo la nula, de un resultado al menos tan extremo como el observado.
- **Nivel de significación (alfa) / significance level**: probabilidad máxima aceptada de error de tipo I.
- **Error de tipo I / type I error**: rechazar una nula verdadera, una falsa alarma.
- **Error de tipo II / type II error**: no rechazar una nula falsa, un efecto perdido.
- **Potencia / power**: probabilidad de rechazar la nula cuando es falsa; uno menos beta.
- **Tamaño de efecto / effect size**: magnitud de una diferencia, en unidades interpretables.
- **Verosimilitud / likelihood**: función del parámetro que mide la plausibilidad de los datos observados.
- **Máxima verosimilitud / maximum likelihood**: método que elige el valor del parámetro que maximiza esa función.
- **Método de momentos / method of moments**: método que iguala momentos teóricos y muestrales.
- **Información de Fisher / Fisher information**: medida de cuánta información sobre el parámetro contienen los datos.
- **Cota de Cramér-Rao / Cramér-Rao bound**: límite inferior de la varianza de un estimador insesgado.
- **FWER (tasa de error por familia) / family-wise error rate**: probabilidad de cometer al menos un error de tipo I.
- **FDR (tasa de falsos descubrimientos) / false discovery rate**: proporción esperada de falsos entre los rechazos.
- **Prueba de permutación / permutation test**: contraste que reparte las etiquetas de los grupos de todas las formas posibles.
- **Preregistro / preregistration**: registro del plan de análisis antes de ver los datos.
- **P-hacking**: búsqueda de análisis hasta obtener un valor p pequeño.
- **Robustez / robustness**: poca sensibilidad de una conclusión al incumplimiento moderado de los supuestos.

## Al terminar podrás

Al cerrar el bloque deberías ser capaz de hacer estas cosas, y de explicarlas con tus propias palabras.

Distinguir un estimador de una estimación, y decir si un estimador concreto es insesgado, consistente o ambas cosas. Calcular la media, el error estándar y un intervalo de confianza para una muestra pequeña y una grande, eligiendo bien entre la distribución t y la normal. Explicar sin errores qué significa el 95 % de un intervalo.

Plantear una hipótesis nula y una alternativa para una pregunta concreta. Calcular e interpretar un valor p en una prueba z, t, de chi-cuadrado, no paramétrica o de permutación. Decir cuándo conviene cada una y qué supone. Explicar, con un dibujo parecido al de la segunda figura, qué son los errores de tipo I y II y la potencia.

Estimar un parámetro por máxima verosimilitud y por momentos en un caso sencillo. Calcular la información de Fisher y la cota de Cramér-Rao para un modelo básico y decidir si un estimador alcanza esa cota. Calcular cuántos datos hacen falta para detectar un efecto dado con la potencia elegida.

Aplicar correcciones de Bonferroni, Holm y Benjamini-Hochberg a una lista de valores p y justificar cuál usar según el objetivo. Diseñar una prueba de equivalencia o de no inferioridad con un margen razonado. Distinguir un intervalo de confianza de uno de predicción.

Por último, reconocer las trampas: las lecturas incorrectas del valor p, el p-hacking, los análisis no preregistrados y la fragilidad ante supuestos falsos. Formular una conclusión honesta que incluya el tamaño del efecto, su incertidumbre y las limitaciones del diseño.

## El hilo entre las clases

Las 28 clases se dejan leer como una sola historia con tres actos.

El primer acto es la estimación. Comienza con los estimadores como reglas aleatorias y sigue con sus defectos y virtudes: el sesgo mide el error sistemático y la consistencia mide qué pasa con más datos. Se completa con los intervalos, que ponen una banda de incertidumbre alrededor de la estimación. Aquí pertenecen, también, los métodos para construir estimadores, la máxima verosimilitud y el método de momentos, y las herramientas para saber cuán buenos pueden llegar a ser, la información de Fisher y la cota de Cramér-Rao. Al final de este acto sabes qué número dar y cuánto fiarte de él.

El segundo acto es la decisión. La hipótesis nula y el valor p dan una lógica para dudar de una afirmación. Los errores de tipo I y II y la potencia describen cómo puede equivocarse esa lógica y cuánto cuesta cada equivocación. Las pruebas concretas, z, t, chi-cuadrado, no paramétricas y de permutación, son aplicaciones de esa misma lógica a distintos tipos de datos. La equivalencia y la no inferioridad invierten la pregunta. Y el análisis de potencia previo mira hacia delante, al diseño.

El tercer acto es la calidad. Las comparaciones múltiples y sus controles, FWER y FDR, advierten que muchas pruebas inflan el azar. La interpretación correcta del valor p y el p-hacking muestran cómo se tuerce el uso en la práctica. La replicación y el preregistro ofrecen remedios de procedimiento. La robustez recuerda que todo se apoya en supuestos. Y el tamaño de efecto, que atraviesa todo el bloque, evita que el valor p se coma toda la atención.

Entre un acto y otro hay puentes. Los intervalos y los contrastes son, en el fondo, dos caras de la misma moneda: un valor está dentro de un intervalo del 95 % precisamente cuando una prueba de nivel 5 % no lo rechazaría. La potencia une los contrastes con la estimación, porque depende del error estándar de los estimadores. Y la normal asintótica de B27 sostiene el trabajo de casi todas las clases.

## Debates abiertos y límites

La estadística frecuentista no es un cuerpo cerrado. Varias discusiones siguen abiertas y conviene conocerlas con honestidad.

La primera es el papel del umbral de significación. Hay quien defiende rebajarlo para reducir falsos positivos; otros proponen eliminarlo y reportar los valores p como un número continuo, junto con intervalos. No existe un consenso universal. Lo razonable para estudiar es saber qué hace cada propuesta y por qué.

La segunda es la frontera entre el enfoque frecuentista y el bayesiano. Cada uno responde a preguntas ligeramente distintas. El frecuentista habla de la fiabilidad de procedimientos a largo plazo; el bayesiano da probabilidades a las hipótesis y necesita una distribución previa. En la práctica, muchos analistas usan ambos según el problema. B24 desarrolla la visión bayesiana.

La tercera es la crisis de replicación. Se ha documentado, en distintas disciplinas, que parte de los resultados publicados no se reproducen al repetirse. Las causas son varias: potencia baja, análisis flexibles, publicación selectiva. Las cifras concretas de cada campo deben consultarse en fuentes primarias, y esta guía no cita ninguna que no pueda verificar. Lo que sí es seguro es que el preregistro y la replicación son herramientas razonables para mejorar la situación.

La cuarta es la elección de la corrección para pruebas múltiples. Controlar el FWER es conservador y apropiado cuando una sola falsa alarma es costosa. Controlar el FDR es más permisivo y apropiado en la exploración, donde se aceptan algunas falsas pistas. La elección es una decisión de propósito, no una cuestión puramente matemática.

Un límite que conviene tener siempre presente: nada de lo que se estudia aquí garantiza causalidad. Una prueba de hipótesis puede mostrar que dos grupos difieren, pero no por qué. Para hablar de causas hacen falta un diseño adecuado, como la asignación aleatoria, y las herramientas de B25. Y otro límite, esta vez sobre sorteos y juegos de azar: la inferencia puede comprobar si un generador de números parece sesgado, pero ni ella ni la inteligencia artificial ni la computación cuántica pueden predecir un sorteo genuinamente aleatorio.

## Cómo estudiar el bloque

Las clases iniciales conviene hacerlas en orden. La secuencia de estudio importa más que los identificadores: sigue la tabla de clases de este documento y no los números de las fichas.

Empieza por simular. Antes de leer cualquier fórmula, escribe un programa corto que repita un estudio mil veces y dibuje lo que pasa con el estimador. Ver que el promedio de muchas medias cae sobre el valor verdadero, o que el 95 % de los intervalos lo contiene, convence más que cualquier demostración. Los ejemplos de esta guía pueden servir de plantilla.

Estudia cada concepto con el ciclo intuición, definición, ejemplo, error típico. Cuando leas una definición, intenta primero dibujarla. Cuando veas una fórmula, explica con palabras qué hace cada símbolo. Si no puedes, vuelve atrás: probablemente falte una idea previa.

Dedica una sesión entera al valor p. Escribe sus tres lecturas incorrectas más tentadoras y tu propia explicación de por qué fallan. Esa misma explicación te sirve después para las clases de p-hacking y replicación.

Reserva las clases de máxima verosimilitud, Fisher y Cramér-Rao para un momento tranquilo. Usan derivadas y conviene hacer los cálculos a mano al menos una vez con la exponencial o con la moneda. Después compáralos con una simulación.

Practica siempre con datos ficticios, pero con preguntas realistas. Para cada ejercicio, escribe antes la hipótesis, el nivel alfa y el análisis que harás, igual que en un preregistro. Después ejecútalo. Esa disciplina vale más que cualquier truco de cálculo.

Haz un cuaderno de errores. Cada vez que te equivoques en una interpretación, anota qué creías y qué era correcto. Revísalo antes de las pruebas del bloque. Y no tengas miedo de pedir una segunda lectura a alguien con más experiencia: el programa exige revisión humana independiente antes de dar nada por completo.

## Para dar el bloque por cerrado

Considera el bloque cerrado cuando puedas cumplir todos estos puntos sin mirar apuntes.

Explicas con un ejemplo propio la diferencia entre estimador y estimación, y entre sesgo y varianza. Das el significado correcto de un intervalo de confianza al 95 % y de un valor p, y nombras al menos tres lecturas incorrectas de cada uno. Resuelves, a mano y con código, un contraste z, uno t y uno de chi-cuadrado, y confirmas el resultado con una simulación o una permutación.

Dibujas la figura de los dos mundos con alfa, beta y potencia, y explicas qué ocurre al mover el umbral o al aumentar la muestra. Calculas el tamaño de muestra para un efecto dado. Aplicas Bonferroni, Holm y Benjamini-Hochberg a una lista de valores p y justificas tu elección.

Calculas un estimador de máxima verosimilitud sencillo, su información de Fisher y la cota de Cramér-Rao, y dices si el estimador la alcanza. Diseñas una prueba de equivalencia con un margen razonado. Redactas un párrafo de conclusiones que combine estimación, incertidumbre, tamaño de efecto y limitaciones.

Contestas con acierto la autoevaluación del bloque, que está en [AUTOEVALUACION.md](AUTOEVALUACION.md), y puedes enseñarle a otra persona lo esencial en diez minutos. Recuerda además que, según las reglas del programa, una clase solo se declara completa tras revisión humana independiente; este cierre es una guía de autoevaluación personal, no una certificación.

## Referencias

- Casella, G. y Berger, R. L., *Statistical Inference*: texto clásico de inferencia que cubre estimación, máxima verosimilitud, información de Fisher, cota de Cramér-Rao, intervalos y contrastes. Consulta en línea no verificada de la edición.
- Wasserman, L., *All of Statistics*: panorama conciso de la estadística con pruebas, intervalos y comparaciones múltiples. Consulta en línea no verificada de la edición.
- Benjamini, Y. y Hochberg, Y., artículo de 1995 sobre el control de la tasa de falsos descubrimientos, origen del procedimiento que lleva sus nombres. Consulta en línea no verificada de los datos de publicación.
- Wasserstein, R. L. y Lazar, N. A., declaración de la Asociación Americana de Estadística sobre el valor p (2016). Consulta en línea no verificada del texto.
- Efron, B. y Hastie, T., *Computer Age Statistical Inference*: relación entre inferencia clásica y métodos computacionales. Consulta en línea no verificada de la edición.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B22 Muestreo](../B22/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B24 Inferencia bayesiana →](../B24/README.md)**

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
