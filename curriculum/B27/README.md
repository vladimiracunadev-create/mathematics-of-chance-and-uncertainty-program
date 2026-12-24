<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 27 — Teoremas límite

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

**[← B26 Procesos estocásticos](../B26/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B28 Caos y dinámica →](../B28/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 27 — Teoremas límite](../../assets/diagramas/bloques/B27.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta que parece sencilla y esconde mucha matemática: ¿qué pasa cuando repetimos un experimento aleatorio muchas veces? Si lanzas una moneda diez veces, puede salir cualquier cosa. Si la lanzas diez mil veces, casi seguro que la proporción de caras queda muy cerca de un medio. Los teoremas límite son las frases matemáticas exactas que dicen cuándo, cuánto y de qué manera ocurre eso.

Hasta aquí el programa te ha enseñado a describir una variable aleatoria: su distribución, su media y su varianza. Ahora damos un paso más. Miramos una sucesión de variables aleatorias, una detrás de otra, y preguntamos adónde van. En el cálculo de siempre una sucesión de números converge si se acerca a un valor. Con variables aleatorias hay un problema: cada variable es incierta, así que «acercarse» puede querer decir varias cosas distintas. Esa es la primera gran idea del bloque. No existe una sola convergencia; existen varios modos, y conviene saber en cuál de ellos estás parado.

El bloque se organiza en tres grandes tareas. La primera es entender las **leyes de los grandes números**, que dicen que el promedio de muchas observaciones se estabiliza en la media teórica. La segunda es el **teorema central del límite**, que dice algo más fino: no solo que el promedio se estabiliza, sino que sus pequeñas fluctuaciones alrededor de la media tienen forma de campana. La tercera es el conjunto de **desigualdades de concentración** (Markov, Chebyshev, Hoeffding, Chernoff), que dan garantías explícitas y válidas con un número finito de datos, sin esperar al infinito.

A esas tres tareas se suman herramientas de apoyo muy útiles en la práctica: el método delta para estudiar funciones de un promedio, el teorema de Slutsky para sustituir cantidades desconocidas por estimaciones, el teorema de mapeo continuo, el lema de Borel-Cantelli y la desigualdad de Jensen. Al final aparecen la cuestión de la rapidez (¿con cuánta velocidad se aplica la aproximación normal?) y los contraejemplos con varianza infinita, que enseñan dónde falla todo esto.

Una advertencia sobre el estado del trabajo. El temario de las veintiséis clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento es una guía de estudio. Explica lo que se estudiará en cada clase y cómo se conectan, pero no debe leerse como una clase terminada ni revisada por una persona independiente. Cuando necesite cifras, las he calculado con código antes de escribirlas.

Un último aviso de honestidad. Todo lo que sigue habla de azar como objeto de estudio. Los teoremas límite describen promedios de muchas repeticiones; no sirven para adivinar el resultado del próximo sorteo, ni para «vencer» a un juego de azar. De hecho, una de las lecciones centrales es justo la contraria: que la próxima moneda no recuerda a las anteriores, y que la estabilidad del promedio no significa que el azar «compense» lo que pasó antes.

## Por qué está en ese lugar de la ruta

B27 tiene un único prerrequisito de bloque: [B18](../B18/README.md), Variables aleatorias. Es lógico. Para hablar de una sucesión de variables aleatorias hay que saber qué es una variable aleatoria, qué son su esperanza y su varianza, y cómo se describe su distribución. Si esas ideas no están firmes, la frase «la media muestral converge a la esperanza» no tiene dónde apoyarse.

Piensa en una escalera. B18 te dejó en el escalón de «una variable, un experimento». B27 te sube al escalón de «infinitas variables, un experimento repetido sin fin». Entre ambos escalones hay un salto conceptual, no solo técnico: pasamos de preguntar «¿cuál es la probabilidad de este suceso?» a preguntar «¿qué ocurre en el límite y con qué velocidad?».

El bloque justifica su sitio con una frase del propio temario: los teoremas límite requieren modos de convergencia, hipótesis y contraejemplos. Es decir, no basta con memorizar «la media se acerca a la esperanza». Hay que saber qué significa «se acerca», bajo qué hipótesis es cierto y qué ejemplos muestran que, sin esas hipótesis, el resultado se rompe. Ese hábito de exigir hipótesis y buscar contraejemplos es una de las competencias más valiosas del programa.

Además, este bloque alimenta a muchos posteriores. Cuando más adelante se estudien estimadores, intervalos de confianza, contrastes de hipótesis, simulación o procesos estocásticos, se usarán de manera constante la ley de los grandes números (para justificar que estimar tiene sentido), el teorema central del límite (para construir intervalos) y las desigualdades de concentración (para dar garantías con pocos datos). Entender B27 ahorra repetir explicaciones en todos ellos.

Hay también una razón de método. Los teoremas límite son el lugar donde la intuición más se equivoca. Mucha gente cree en la «ley de los promedios», según la cual después de una racha de caras toca una cruz. Otras personas creen que la campana aparece siempre, para cualquier dato. Ambas ideas son falsas, y B27 es el lugar donde se aprende por qué, con ejemplos que puedes ejecutar y comprobar.

## Antes de empezar

Necesitas manejar con soltura lo de B18: qué es una variable aleatoria, qué son la esperanza y la varianza, cómo se calcula la esperanza de una suma y por qué la varianza de una suma de variables independientes es la suma de las varianzas. También ayuda recordar la distribución binomial y la distribución normal, aunque aquí las repasaremos cuando haga falta.

Del cálculo necesitas la idea de límite de una sucesión, las series (sobre todo saber que la suma de uno entre n al cuadrado converge y que la de uno entre n no) y la derivada de una función, que reaparecerá en el método delta. No hace falta dominar la teoría de la medida. Cuando una clase la use por detrás, lo avisaremos y daremos la intuición en lenguaje llano.

Tres hábitos te servirán desde el primer día. El primero es **escribir siempre qué hipótesis usas**: independencia, misma distribución, varianza finita, variable acotada. Un teorema límite sin hipótesis es una frase vacía. El segundo es **simular antes de creer**: un pequeño programa que repite mil veces un experimento te enseña más que diez minutos de fórmulas. El tercero es **comparar la cota con el valor exacto**: casi todas las desigualdades de este bloque son válidas pero pesimistas, y conviene saber cuánto.

En cuanto a Python, se usa como cuaderno de comprobación. Basta con el módulo `math` y, en algún caso, con el módulo `random`. Los fragmentos son cortos y no hace falta experiencia previa en programación: se trata de leer el resultado y compararlo con el que obtuviste a mano. Para repasar notación, consulta el [glosario del programa](../../docs/GLOSARIO.md).

## Mapa del bloque

El bloque tiene veintiséis clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases: ley débil, ley fuerte, teorema central del límite, convergencia, Markov, Chebyshev, Hoeffding, concentración, método delta y errores asintóticos. La segunda, llamada profundización y transferencia, reúne dieciséis clases que precisan los modos de convergencia, añaden herramientas (Jensen, Chernoff, Borel-Cantelli, Slutsky, mapeo continuo) y estudian los límites del teorema central del límite: variables no idénticas, corrección de continuidad, tasas y varianza infinita.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  VA[Variables aleatorias B18] --> MK[Markov]
  MK --> CH[Chebyshev]
  CH --> LD[Ley débil]
  VA --> CV[Modos de convergencia]
  CV --> CP[En probabilidad]
  CV --> CS[Casi segura]
  CV --> CD[En distribución]
  CV --> CL[En Lp]
  BC[Borel-Cantelli] --> CS
  CS --> LF[Ley fuerte]
  CP --> LD
  CD --> TCL[Teorema central del límite]
  MK --> CE[Chernoff]
  CE --> HO[Hoeffding]
  HO --> CO[Concentración acotada]
  JE[Jensen] --> CE
  TCL --> SL[Slutsky]
  SL --> MC[Mapeo continuo]
  MC --> DM[Método delta]
  DM --> CEst[Convergencia de estimadores]
  TCL --> CC[Corrección de continuidad]
  TCL --> NI[TCL no idéntico]
  TCL --> BE[Berry-Esseen]
  LD --> VI[Varianza infinita]
  TCL --> VI
```

El primer SVG ordena los cuatro modos de convergencia. Es la figura que conviene tener a la vista durante todo el bloque, porque casi todos los malentendidos nacen de confundir un modo con otro.

![Jerarquía de los modos de convergencia: casi segura y en Lp implican en probabilidad, y esta implica en distribución](../../assets/diagrams/B27/01-jerarquia-de-convergencias.svg)

Léelo de arriba abajo. En lo más alto están la convergencia casi segura y la convergencia en Lp. Ambas implican la convergencia en probabilidad, que es de rango intermedio. Y esta implica la convergencia en distribución, la más débil de las cuatro. Las flechas no se pueden invertir en general. La única excepción útil es que, si el límite es una constante, la convergencia en distribución ya implica la convergencia en probabilidad. Volveremos sobre ello con ejemplos.

El segundo SVG compara las desigualdades de concentración con un valor exacto. Muestra el caso de sacar sesenta o más caras en cien lanzamientos de una moneda justa. La probabilidad exacta es aproximadamente 0,0284. Las cotas de Markov, Chebyshev, Hoeffding y Chernoff valen unos 0,833, 0,25, 0,135 y 0,1335. Todas son correctas, pero muy distintas en ajuste.

![Cotas de Markov, Chebyshev, Hoeffding y Chernoff frente a la probabilidad exacta de sesenta o más caras en cien lanzamientos](../../assets/diagrams/B27/02-cotas-frente-a-exacto.svg)

La lección de esta figura es doble. Primero, una cota que dice «a lo sumo 0,83» no es falsa cuando la verdad es 0,03; simplemente es muy poco informativa. Segundo, cuanta más información usa la desigualdad (la media, luego la varianza, luego que cada lanzamiento está acotado), más se acerca a la realidad. Ese escalón de información es el hilo que recorre las clases de la quinta a la octava.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B27-C01 — Ley débil](B27-C01.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C03 — Ley fuerte](B27-C03.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C05 — Teorema central del límite](B27-C05.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C07 — Convergencia](B27-C07.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C09 — Desigualdad de Markov](B27-C09.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C11 — Chebyshev](B27-C11.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C13 — Hoeffding](B27-C13.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C15 — Concentración](B27-C15.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C17 — Delta method](B27-C17.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C19 — Errores asintóticos](B27-C19.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C21 — Convergencia casi segura](B27-C21.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C22 — Convergencia en probabilidad](B27-C22.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C23 — Convergencia en distribución](B27-C23.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C24 — Convergencia en Lp](B27-C24.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C25 — Desigualdad de Jensen aplicada](B27-C25.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C26 — Desigualdad de Chernoff](B27-C26.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C27 — Borel-Cantelli](B27-C27.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C28 — Ley de grandes números con supuestos](B27-C28.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C29 — TCL y corrección de continuidad](B27-C29.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C30 — TCL para variables no idénticas](B27-C30.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C31 — Teorema de Slutsky](B27-C31.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C32 — Teorema de mapeo continuo](B27-C32.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C33 — Convergencia de estimadores](B27-C33.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C34 — Concentración para variables acotadas](B27-C34.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C35 — Contraejemplos con varianza infinita](B27-C35.md) | 📝 ficha (por desarrollar) | B18 |
| [B27-C36 — Tasas de convergencia y Berry-Esseen](B27-C36.md) | 📝 ficha (por desarrollar) | B18 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción plantea la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y su conexión con otras. Recuerda que las veintiséis clases son fichas por desarrollar. Lo que lees es el plan de estudio, no el texto final de cada clase.

### B27-C01 — Ley débil

La pregunta es qué significa que un promedio «se estabiliza». La ley débil de los grandes números responde así: si tomas el promedio de n observaciones independientes con la misma media, la probabilidad de que ese promedio quede lejos de la media tiende a cero cuando n crece. «Lejos» es cualquier distancia fija, por pequeña que sea. Un ejemplo breve: con un dado justo, el promedio de cien tiradas casi nunca se aleja mucho de 3,5, y el de cien mil se aleja menos todavía. Lo que más cuesta es notar que el enunciado es sobre probabilidades, no sobre una trayectoria concreta: no dice que el promedio se quede cerca para siempre. Conecta con Chebyshev, que da la prueba más sencilla, y con la clase de ley fuerte, que refuerza el resultado.

### B27-C03 — Ley fuerte

Aquí la pregunta cambia de forma: ¿qué ocurre con una sola historia infinita de lanzamientos? La ley fuerte afirma que, con probabilidad uno, el promedio de esa historia termina por converger a la esperanza y ya no se separa. Es una afirmación sobre la trayectoria completa, no sobre cada n por separado. Imagina que anotas, tirada tras tirada, el promedio de un dado: la ley fuerte dice que la curva acaba pegada a 3,5, salvo en un conjunto de historias raras cuya probabilidad total es cero. Cuesta entender esa expresión «casi seguro»: no significa «imposible fallar», sino «el fallo tiene probabilidad cero». Se apoya en Borel-Cantelli y se compara con la ley débil en la clase de convergencia casi segura.

### B27-C05 — Teorema central del límite

La pregunta es cómo se reparten las desviaciones del promedio alrededor de la esperanza. El teorema central del límite dice que, si centras la suma o el promedio y lo divides por su desviación típica, la forma de su distribución se parece cada vez más a la campana normal estándar, sea cual sea la distribución de partida (con varianza finita). Ejemplo: sumar cien lanzamientos de moneda da una variable cuya forma ya es casi una campana con media 50 y desviación 5. Lo difícil es entender que la campana aparece en la suma, no en los datos individuales, y que «parecerse» es un modo de convergencia concreto, el de distribución. Conecta con la clase de convergencia en distribución y con la de Berry-Esseen, que mide la rapidez.

### B27-C07 — Convergencia

Esta clase introduce la idea general antes de separar los modos. La pregunta es cómo se dice, con rigor, que una sucesión de variables aleatorias «tiende» a algo. La idea central es que hay que elegir qué se compara: los valores en cada resultado, las probabilidades de estar lejos, los promedios de los errores o solo las distribuciones. Ejemplo corto: la variable que vale uno con probabilidad uno entre n y cero en caso contrario se acerca a cero en un sentido y quizá no en otro. Lo que cuesta es abandonar la intuición de una sola convergencia. La clase sirve de portal para las clases veintiuno a veinticuatro, que estudian cada modo con detalle, y para casi todo lo que sigue.

### B27-C09 — Desigualdad de Markov

La pregunta es qué se puede afirmar de la cola de una variable positiva si solo se conoce su media. Markov responde: la probabilidad de que supere un valor a es a lo sumo la esperanza dividida por a. Si el ingreso medio de un grupo ficticio es 100 y alguien pregunta cuántas personas ganan 500 o más, como mucho una de cada cinco. La idea es una especie de balanza: la media no puede ser pequeña si mucha masa está lejos. Cuesta aceptar que una cota tan simple sirva para algo, y a veces es muy floja. Pero es el ladrillo de todo lo demás: Chebyshev, Chernoff y Hoeffding son Markov aplicado a transformaciones inteligentes de la variable.

### B27-C11 — Chebyshev

La pregunta es qué se gana cuando, además de la media, conoces la varianza. Chebyshev dice que la probabilidad de alejarse de la media más de k desviaciones típicas es a lo sumo uno entre k al cuadrado. Para k igual a 3, la cota es un noveno, sin suponer nada sobre la forma de la distribución. Se obtiene aplicando Markov a la distancia al cuadrado. Lo que cuesta es que la cota vale para todas las distribuciones y por eso es conservadora: en una normal, alejarse tres desviaciones es mucho más raro que un noveno. Conecta hacia atrás con Markov y hacia delante con la ley débil, cuya demostración más corta usa precisamente esta desigualdad.

### B27-C13 — Hoeffding

La pregunta es qué mejora se obtiene si cada observación está acotada en un intervalo conocido. Hoeffding dice que la probabilidad de que el promedio se aleje t de su esperanza decae como una exponencial en n por t al cuadrado, con una constante que depende del ancho del intervalo. En cien lanzamientos de moneda y una desviación de 0,1, la cota para un solo lado vale e a la menos dos, unos 0,135. Frente al 0,25 de Chebyshev, la mejora es notable, y crece con n. Cuesta recordar las condiciones: independencia y acotación. Sin ellas el resultado no se aplica. Conecta con Chernoff, de donde nace, y con la clase de concentración para variables acotadas.

### B27-C15 — Concentración

La pregunta general es por qué muchas cantidades aleatorias quedan pegadas a su valor típico. «Concentración» es el nombre de ese fenómeno: la probabilidad de alejarse mucho es diminuta. La idea central es que sumar muchas pequeñas contribuciones independientes cancela las desviaciones. Ejemplo: en mil lanzamientos, ver menos de 400 caras con moneda justa es tan raro que casi nunca ocurre. Lo que cuesta es distinguir tipos de cola: algunas decaen como una potencia (colas pesadas) y otras como una exponencial (colas ligeras), y la diferencia lo cambia todo. La clase sintetiza Markov, Chebyshev y Hoeffding en una visión común y enlaza con la de varianza infinita, donde la concentración falla.

### B27-C17 — Delta method

La pregunta es cómo se propaga la incertidumbre cuando aplicas una función al promedio. Si el promedio es aproximadamente normal, la función suave de ese promedio también lo es, con varianza multiplicada por el cuadrado de la derivada. Ejemplo ficticio: observaciones exponenciales de media 2 y n igual a 100; el logaritmo del promedio tiene desviación aproximada 0,1, y una simulación de veinte mil réplicas dio 0,0998. Lo que cuesta es recordar la hipótesis: la derivada debe existir y no ser cero en el punto. Conecta con Slutsky y mapeo continuo, que justifican los pasos, y con la clase de convergencia de estimadores, donde se usa en la práctica.

### B27-C19 — Errores asintóticos

La pregunta es cuánto error comete una aproximación límite cuando n es finito. Un teorema límite dice qué pasa en el infinito; esta clase pregunta qué pasa en n igual a 30 o a 300. La idea central es separar el resultado exacto, la aproximación y su error, y describir este último con una tasa, por ejemplo «del orden de uno entre raíz de n». Ejemplo: con datos muy sesgados, un intervalo del 95 % basado en la normal cubre menos de lo prometido; en una simulación con n igual a 30 cubrió 91,8 %. Cuesta resistir la tentación de creer que «grande» es un número fijo. Prepara las clases de corrección de continuidad y de Berry-Esseen.

### B27-C21 — Convergencia casi segura

La pregunta es cuándo la trayectoria completa de una sucesión converge. Casi segura significa que el conjunto de resultados en los que la sucesión no converge tiene probabilidad cero. Ejemplo: el promedio acumulado de tiradas de un dado, historia por historia, converge a 3,5 salvo en historias que juntas pesan cero. Es el modo más fuerte entre los de probabilidad y el que usa la ley fuerte. Cuesta porque exige pensar en el espacio de resultados completo, no variable por variable, y porque su criterio práctico (sumas de probabilidades finitas) viene de Borel-Cantelli. Implica la convergencia en probabilidad, pero no al revés, y esa diferencia es el centro de la clase.

### B27-C22 — Convergencia en probabilidad

La pregunta es qué quiere decir «estar cerca con alta probabilidad». X_n converge en probabilidad a X si, para cada distancia positiva fija, la probabilidad de que X_n y X estén más lejos que esa distancia tiende a cero. Es el modo de la ley débil y el que define la consistencia de un estimador. Ejemplo: la proporción de caras en n lanzamientos converge en probabilidad a un medio. Cuesta ver por qué es más débil que la casi segura: puede haber sucesiones que de vez en cuando dan «saltos» lejanos, cada vez más espaciados, y aun así cumplen la definición. Conecta con Chebyshev como herramienta de prueba y con Slutsky como herramienta de uso.

### B27-C23 — Convergencia en distribución

La pregunta es cuándo dos variables «se comportan igual» aunque ocurran en lugares distintos del espacio. La convergencia en distribución exige solo que las funciones de distribución se acerquen en cada punto de continuidad del límite. No habla de valores concretos, sino de la forma de las probabilidades. Ejemplo: la suma normalizada de lanzamientos converge en distribución a la normal, pero cada suma sigue siendo discreta. Lo que cuesta es que dos variables pueden converger en distribución sin acercarse en ningún sentido de valores. Es el modo del teorema central del límite y el más débil de los cuatro. Conecta con el teorema de mapeo continuo y con Slutsky.

### B27-C24 — Convergencia en Lp

La pregunta es qué pasa con el error medio, elevado a una potencia. X_n converge a X en Lp si la esperanza de la distancia elevada a p tiende a cero. Con p igual a dos se llama convergencia en media cuadrática y es el lenguaje natural del error cuadrático medio. Ejemplo: el promedio de n variables con varianza sigma al cuadrado converge en media cuadrática a la esperanza, porque el error cuadrático medio vale sigma al cuadrado entre n. Lo que cuesta es entender que no se deduce de la casi segura: hacen falta condiciones de dominación o de integrabilidad uniforme. Implica la convergencia en probabilidad vía Markov, y conecta con la consistencia de estimadores.

### B27-C25 — Desigualdad de Jensen aplicada

La pregunta es qué relación hay entre la esperanza de una función y la función de la esperanza. Para una función convexa, Jensen dice que la esperanza de la función es al menos la función de la esperanza. Ejemplo con un dado: la esperanza del cuadrado vale 91/6, unos 15,17, y el cuadrado de la esperanza es 12,25; la diferencia, 2,92, es exactamente la varianza. Otro ejemplo: la media de uno entre X vale 0,408, mientras que uno entre la media vale 0,286. Lo que cuesta es el sentido de la desigualdad: se invierte si la función es cóncava. Conecta con el sesgo de estimadores no lineales y con Chernoff, donde se aplica a la exponencial.

### B27-C26 — Desigualdad de Chernoff

La pregunta es cómo obtener una cola exponencial sin suponer acotación. Chernoff aplica Markov a la exponencial de un múltiplo de la variable y luego optimiza ese múltiplo. Para sumas de lanzamientos de moneda da una cota con la divergencia de Kullback-Leibler entre las probabilidades. En el ejemplo de sesenta o más caras en cien, la cota es 0,1335, algo mejor que la de Hoeffding (0,1353) y muy por debajo de Chebyshev (0,25). Lo que cuesta es el paso de optimizar el parámetro y reconocer que requiere que la función generadora de momentos exista. Conecta con Jensen, con Markov y con la clase de Hoeffding, que puede verse como una versión simplificada.

### B27-C27 — Borel-Cantelli

La pregunta es cuándo una lista infinita de sucesos ocurre solo un número finito de veces. El primer lema dice que, si la suma de sus probabilidades es finita, entonces con probabilidad uno solo ocurren finitos. El segundo lema, con independencia, dice lo contrario cuando la suma diverge. Ejemplo: si el suceso n tiene probabilidad uno entre n al cuadrado, la suma vale cerca de 1,645 y los sucesos dejan de ocurrir; con uno entre n, la suma diverge y, siendo independientes, ocurren infinitas veces. Lo que cuesta es recordar que el segundo lema exige independencia. Es la herramienta que convierte desigualdades en convergencia casi segura y conecta directamente con la ley fuerte.

### B27-C28 — Ley de grandes números con supuestos

La pregunta es qué hipótesis hacen falta de verdad. Los enunciados sencillos piden independencia y misma distribución; pero hay versiones con menos: variables solo incorrelacionadas, varianzas acotadas, distribuciones distintas. La idea central es separar lo que se necesita (que el promedio de las desviaciones se vaya a cero) de lo que se suele suponer por comodidad. Ejemplo: variables con la misma media y varianza uno que estén ligeramente correlacionadas entre sí pueden seguir cumpliendo la ley. Cuesta distinguir independencia de incorrelación. La clase prepara el terreno para la de varianza infinita, donde la hipótesis de esperanza finita deja de cumplirse, y para la de TCL con variables no idénticas.

### B27-C29 — TCL y corrección de continuidad

La pregunta es cómo aproximar con una campana una variable que toma solo valores enteros. Si aproximas P(X ≤ 17) en una binomial con 40 lanzamientos y probabilidad un medio, la probabilidad exacta es 0,2148; la normal sin corrección da 0,1714 y con corrección, 0,2146. La corrección consiste en usar 17,5 en lugar de 17, porque cada entero ocupa un intervalo de ancho uno. Cuesta decidir en qué lado sumar o restar medio. La corrección mejora la aproximación, pero no cambia el teorema: sigue siendo una aproximación. Conecta con errores asintóticos y con Berry-Esseen, que explica por qué hay un residuo de tamaño uno entre raíz de n.

### B27-C30 — TCL para variables no idénticas

La pregunta es si la campana sobrevive cuando las variables no tienen la misma distribución. Sí, bajo condiciones. La condición de Lindeberg, o la más práctica de Lyapunov, dice que ninguna variable individual domina la suma. Ejemplo: sumar cien contribuciones de tamaños distintos pero todas pequeñas frente al total da una campana; sumar noventa y nueve diminutas y una enorme, no. Cuesta aceptar que «misma distribución» no es necesaria y que lo que importa es que nadie pese demasiado. La clase generaliza el teorema central del límite básico y conecta con los modelos donde las observaciones vienen de fuentes heterogéneas.

### B27-C31 — Teorema de Slutsky

La pregunta es cómo se combinan convergencias de distinto tipo. Slutsky dice que, si una sucesión converge en distribución y otra converge en probabilidad a una constante, su suma, producto y cociente convergen en distribución a lo esperable. Es el teorema que permite cambiar la desviación típica desconocida por la muestral en un estadístico t. Ejemplo: con datos exponenciales de media uno, el intervalo basado en el estadístico t con n igual a 300 cubrió 94,5 % en una simulación, cerca del 95 % nominal. Lo que cuesta es que la segunda sucesión tiene que tender a una constante, no a otra variable aleatoria. Conecta con mapeo continuo y con el método delta.

### B27-C32 — Teorema de mapeo continuo

La pregunta es qué ocurre con una convergencia al aplicar una función. Si X_n converge en distribución, en probabilidad o casi seguro a X, y g es continua, entonces g(X_n) converge a g(X) en el mismo modo. Ejemplo: si el promedio converge en probabilidad a la media, su cuadrado converge al cuadrado de la media. Con eso, el cuadrado de una normal estándar da una variable chi cuadrado de un grado de libertad. Cuesta recordar que la continuidad debe cumplirse en los puntos que el límite puede tomar. Es la base lógica del método delta y de Slutsky, y conecta con la consistencia de estimadores.

### B27-C33 — Convergencia de estimadores

La pregunta es cuándo un estimador «funciona» al crecer la muestra. Un estimador es consistente si converge en probabilidad al parámetro, y asintóticamente normal si, escalado, converge en distribución a una normal. La idea central es que consistencia y normalidad son propiedades distintas. Ejemplo: el promedio de una muestra estima la media; con la ley de los grandes números es consistente, y con el teorema central del límite sus errores son aproximadamente normales. Cuesta distinguir sesgo de consistencia: un estimador puede tener sesgo y ser consistente. Reúne leyes, TCL, Slutsky y método delta y conecta con los bloques posteriores de inferencia.

### B27-C34 — Concentración para variables acotadas

La pregunta es qué desigualdades se usan cuando hay una cota conocida y qué precio tiene ignorarla. Con variables en un intervalo de ancho conocido, Hoeffding da una cola exponencial; con información sobre la varianza, existen refinamientos como las de Bernstein. Ejemplo práctico: para estimar una proporción con error máximo 0,05 y confianza 95 %, Chebyshev exige 2.000 observaciones, Hoeffding 738 y la aproximación normal 385. Cuesta ver que las tres respuestas son correctas, pero con garantías de naturaleza distinta: dos son exactas para cualquier n y una es aproximada. Conecta con la clase de Hoeffding y con los diseños de muestreo.

### B27-C35 — Contraejemplos con varianza infinita

La pregunta es qué se rompe cuando la varianza (o la media) es infinita. La distribución de Cauchy es el ejemplo clásico: su promedio muestral tiene la misma distribución que una sola observación, así que no se estabiliza nunca. En una simulación con cien mil datos, el promedio acumulado fue 0,15 con cien datos, menos 3,63 con mil y menos 1,69 con cien mil: ninguna convergencia. Lo que cuesta es aceptar que más datos no siempre ayudan. La clase enseña a mirar colas antes de aplicar teoremas y conecta con las leyes con supuestos y con el teorema central del límite, que requiere varianza finita.

### B27-C36 — Tasas de convergencia y Berry-Esseen

La pregunta final es cuán rápido se acerca la distribución del promedio a la normal. Berry-Esseen responde con una cota: la máxima diferencia entre la función de distribución exacta y la normal es, como mucho, una constante por el momento absoluto de tercer orden dividido por la desviación típica al cubo y por raíz de n. En el caso de cien lanzamientos de moneda, la distancia máxima real resultó 0,0398, mientras la cota con una constante inferior a 0,5 (valor que debe verificarse en una fuente) da cerca de 0,047. Cuesta pensar que esa cota es pesimista pero útil. Cierra el bloque y conecta con errores asintóticos y con la corrección de continuidad.

## Conceptos clave paso a paso

### Una sucesión de variables aleatorias

Empecemos por lo básico. Una **sucesión de variables aleatorias** es una lista infinita X₁, X₂, X₃, y así sucesivamente, donde cada término es una variable aleatoria. El caso típico es el de las medias muestrales. Sea X₁ el resultado de la primera tirada de un dado, X₂ el de la segunda, y definamos el promedio de las primeras n tiradas como X̄ₙ. Entonces X̄₁, X̄₂, X̄₃… es una sucesión: cada término es una variable aleatoria distinta, porque depende de cuántas tiradas hayas promediado.

La palabra clave es «aleatoria». Una sucesión de números como uno, un medio, un tercio converge a cero y no hay más que hablar. Una sucesión de variables aleatorias no tiene un valor fijo en cada posición. Tiene una distribución. Por eso «converger» tiene que definirse con cuidado, y de ahí nacen los cuatro modos que verás a continuación.

### Cuatro modos de converger

Piensa en cuatro maneras de decir que dos cosas se parecen. Puedes decir que son idénticas casi siempre (casi segura), que rara vez difieren por mucho (en probabilidad), que difieren poco en promedio (en Lp) o que tienen el mismo aspecto estadístico aunque no coincidan en cada caso (en distribución).

La **convergencia casi segura** mira cada historia posible por separado. Si lanzas la moneda sin parar y vas anotando la proporción de caras, obtienes una curva. Convergencia casi segura significa que, salvo un conjunto de curvas de probabilidad total cero, la curva termina por pegarse al límite. La **convergencia en probabilidad** es más modesta: para cada n mira la probabilidad de estar lejos, y pide que esa probabilidad tienda a cero. No dice nada sobre curvas completas. La **convergencia en Lp** mide el error promedio elevado a p. Y la **convergencia en distribución** solo compara funciones de distribución.

La jerarquía del primer SVG sale de ahí. Casi segura implica en probabilidad. En Lp implica en probabilidad. En probabilidad implica en distribución. Ninguna de las flechas se invierte en general, y tener un contraejemplo de cada una es parte del trabajo del bloque.

Un contraejemplo sencillo muestra que en probabilidad no implica casi segura. Divide el intervalo de cero a uno en trozos de longitud un medio, un tercio, un cuarto…, recorriéndolo en bloques sucesivos de modo que el trozo vaya barriendo el intervalo una y otra vez. Sea Xₙ igual a uno si el punto elegido cae en el trozo n y cero si no. La probabilidad de que Xₙ valga uno es la longitud del trozo, que tiende a cero, así que Xₙ converge a cero en probabilidad. Pero para cada punto, el trozo lo cubre infinitas veces, y la sucesión de valores de ese punto no converge. Ahí tienes convergencia en probabilidad sin convergencia casi segura.

### Qué dice cada ley de los grandes números

Las leyes de los grandes números afirman que el promedio de n variables independientes con la misma esperanza μ se acerca a μ. La **ley débil** lo afirma en probabilidad. La **ley fuerte** lo afirma casi seguramente. La diferencia es sutil, pero tiene consecuencias.

Con la ley débil puedes asegurar: «para n grande, es muy probable que el promedio esté cerca de μ». Con la ley fuerte puedes asegurar algo más: «la curva del promedio, vista como historia completa, acaba cerca de μ y se queda ahí». La segunda garantía justifica, por ejemplo, que una simulación larga de una sola trayectoria sea fiable. La primera garantiza que muchas simulaciones cortas lo sean.

Ambas leyes son afirmaciones sobre el **promedio**, no sobre la **suma**. La suma de n tiradas de moneda no se estabiliza: su diferencia con n/2 puede crecer en valor absoluto, aunque crezca más despacio que n. Lo que se estabiliza es la proporción. Confundir las dos cosas es el origen de la falacia del jugador, que veremos en errores frecuentes.

### La escala de las fluctuaciones

Si el promedio se acerca a μ, la siguiente pregunta es natural: ¿con qué rapidez? La desviación típica del promedio de n variables con desviación típica σ vale σ dividido por la raíz de n. Es decir, para reducir el error a la mitad hay que cuadruplicar los datos. Esa raíz cuadrada es la ley de rendimientos decrecientes de la estadística, y es una de las cifras que más conviene tener en la cabeza.

El teorema central del límite refina esa información. Dice que la variable «promedio menos μ, dividido por σ entre raíz de n» tiene una distribución que se parece a la normal estándar. Por eso las fluctuaciones del promedio son de orden uno entre raíz de n y tienen forma de campana. Con un dado, σ vale casi 1,708; con cien tiradas, la desviación típica del promedio es 0,1708. Esa cifra se comprobó con código y es la que usarás en el ejemplo tercero.

### De la media a la cola: Markov y Chebyshev

Las desigualdades de concentración responden la misma pregunta que los teoremas, pero para un n concreto y sin aproximaciones. La más simple es la de Markov: para una variable no negativa X y un número a positivo, la probabilidad de que X sea al menos a es como mucho la esperanza de X dividida por a. La intuición es una balanza. Si la masa de probabilidad se apoyara toda en puntos lejanos de cero, la media sería grande. Como la media es pequeña, no puede haber mucha masa lejos.

Chebyshev se deduce aplicando Markov a la variable «distancia a la media, al cuadrado». Dice que la probabilidad de alejarse de la media μ en al menos t es como mucho σ al cuadrado dividido por t al cuadrado. Observa la estructura: usa solo media y varianza, y funciona para cualquier distribución. Por eso es robusta y a la vez poco precisa. Con ella se demuestra la ley débil en una línea, porque la varianza del promedio es σ al cuadrado entre n y tiende a cero.

### De la potencia a la exponencial: Chernoff y Hoeffding

Markov y Chebyshev dan colas que decaen como una potencia de t. Pero el promedio de muchas variables independientes se concentra mucho más rápido: su cola decae como una exponencial. Chernoff lo obtiene aplicando Markov a e elevado a s por la variable, para un parámetro s positivo, y eligiendo después el s que da la mejor cota. El truco funciona porque la exponencial de una suma de independientes es el producto de las exponenciales, y los productos se manejan bien.

Hoeffding aplica la misma idea a variables acotadas en un intervalo [a, b]. Su resultado no necesita conocer la distribución, solo el ancho b menos a. Para el promedio de n variables, la probabilidad de superar la esperanza en t es como mucho e elevado a menos dos n t al cuadrado dividido por (b − a) al cuadrado. Observa que n y t al cuadrado entran en el exponente: duplicar los datos eleva la cota al cuadrado, y duplicar el margen la eleva a la cuarta.

### Del teorema central al método delta

El método delta responde: si el promedio X̄ₙ es aproximadamente normal alrededor de μ con desviación típica σ entre raíz de n, ¿qué ocurre con g(X̄ₙ), siendo g una función derivable? Se sustituye g por su recta tangente en μ. Esa recta tiene pendiente g′(μ). Una variable normal multiplicada por una pendiente sigue siendo normal, con desviación típica multiplicada por el valor absoluto de la pendiente. Entonces g(X̄ₙ) es aproximadamente normal con media g(μ) y desviación típica |g′(μ)| por σ entre raíz de n.

La justificación formal necesita dos teoremas de apoyo. El de mapeo continuo asegura que si algo converge, una función continua de ese algo también. El de Slutsky permite sustituir un valor desconocido por una estimación consistente sin cambiar el límite. Por eso, en el bloque, estas dos clases van antes de convergencia de estimadores.

### Supuestos: lo que cada teorema necesita

Un teorema límite es un contrato. Si cumples las hipótesis, recibes la conclusión. Si no, no recibes nada. La ley débil clásica necesita independencia, misma distribución y esperanza finita. La ley fuerte clásica pide lo mismo. El teorema central del límite clásico pide además varianza finita. Hoeffding pide independencia y acotación. Chebyshev pide varianza finita y nada más. Markov pide variable no negativa y esperanza finita.

Cuando una de esas condiciones falla, el contraejemplo está a mano. Si la esperanza no existe, como en la distribución de Cauchy, el promedio no converge. Si la varianza es infinita pero la esperanza existe, la ley de los grandes números sigue valiendo, pero el teorema central clásico no. Si las variables están muy correlacionadas, el promedio no tiene por qué concentrarse. Leer un teorema es, en el fondo, mirar su letra pequeña.

### Convergencia de estimadores: consistente y normal

Un estimador es una receta para calcular un número a partir de datos. Decimos que es **consistente** si, al crecer n, converge en probabilidad al valor verdadero. Decimos que es **asintóticamente normal** si, tras centrar y escalar, converge en distribución a una normal. La primera propiedad dice que el estimador acaba acertando. La segunda dice cómo se reparte el error al acertar.

La media muestral cumple ambas bajo condiciones leves: la primera por la ley de los grandes números y la segunda por el teorema central. Con Slutsky se justifican los intervalos de confianza aproximados, y con el método delta se transfieren a funciones del promedio. Es un ejemplo de cómo las piezas del bloque encajan unas en otras: cada teorema ayuda a probar el siguiente.

## Ejemplos guiados

Todas las cifras de estos ejemplos se comprobaron con código antes de escribirlas. Sigue los pasos con lápiz y papel y compara al final. Los datos son ficticios.

### Ejemplo 1: la misma cola con cuatro desigualdades

Lanzamos cien veces una moneda justa. Sea X el número de caras. Queremos acotar la probabilidad de obtener sesenta o más. La esperanza es 50 y la desviación típica es 5, porque la varianza de una binomial vale n por p por (1−p), es decir, 100 por 0,5 por 0,5, o sea 25.

Paso 1, Markov. X no es negativa, así que la probabilidad de que sea al menos 60 es como mucho 50 dividido por 60, que da 0,8333. Es una cota correcta y casi inútil.

Paso 2, Chebyshev. Alejarse 10 o más de la media tiene probabilidad a lo sumo 25 dividido por 100, es decir 0,25. Esa cota es a dos colas (cuenta tanto 60 o más como 40 o menos) y la usamos tal cual como cota de la cola derecha, que es lo seguro. Con simetría podrías rebajarla, pero Chebyshev por sí solo no lo sabe.

Paso 3, Hoeffding. Cada lanzamiento vale cero o uno, un intervalo de ancho uno. El promedio debe exceder 0,5 en t igual a 0,1. La cota es e elevado a menos dos por 100 por 0,01, o sea e elevado a menos dos, que es 0,1353.

Paso 4, Chernoff. Con la divergencia de Kullback-Leibler entre 0,6 y 0,5, que vale 0,0201355, la cota es e elevado a menos 100 por 0,0201355, que da 0,1335.

Paso 5, valor exacto. Sumando las probabilidades binomiales de 60 a 100 se obtiene 0,02844. Lo exacto es casi cinco veces menor que la cota de Chernoff y casi treinta veces menor que la de Markov. Es lo que muestra el segundo SVG. Una comprobación en Python:

```python
from math import comb, exp, log
exacto = sum(comb(100, k) for k in range(60, 101)) / 2**100
kl = 0.6*log(0.6/0.5) + 0.4*log(0.4/0.5)
print(round(50/60, 4), 0.25, round(exp(-2), 4), round(exp(-100*kl), 4), round(exacto, 4))
```

La salida es 0,8333, 0,25, 0,1353, 0,1335 y 0,0284. La lección: toda cota correcta puede ser floja. Cuanto más información se usa, más cerca se queda.

### Ejemplo 2: cuántos datos hacen falta para estimar una proporción

Queremos estimar la proporción de caras de una moneda con error máximo 0,05 y probabilidad de acierto de al menos 95 %. El peor caso es p igual a un medio, con varianza 0,25.

Con Chebyshev, la probabilidad de equivocarse por más de 0,05 es a lo sumo 0,25 dividido por n por 0,0025. Queremos que esa cantidad sea 0,05 o menos, así que n es al menos 0,25 dividido por 0,0025 por 0,05, que da 2.000.

Con Hoeffding a dos colas, la cota es 2 por e elevado a menos dos n por 0,0025. Queremos que sea 0,05 o menos, así que n es al menos el logaritmo natural de 40 dividido por 0,005, que da 737,8; se redondea a 738.

Con la aproximación normal, el margen es 1,96 por 0,5 dividido por raíz de n, e igualarlo a 0,05 da n igual a 384,16; se redondea a 385.

Tres respuestas distintas: 2.000, 738 y 385. Las dos primeras son **garantías exactas** para cualquier n. La tercera es una **aproximación** que será buena si n es grande. Ninguna es mentira; responden a preguntas diferentes. En la práctica, la decisión depende de si quieres seguridad con las manos atadas (Hoeffding) o una estimación razonable (normal).

### Ejemplo 3: un dado y la ley débil, con números

Tomemos un dado justo. La esperanza vale 3,5 y la varianza 35/12, aproximadamente 2,9167. Para el promedio de n tiradas la varianza es 2,9167 dividido por n.

Con n igual a 100, la varianza del promedio es 0,029167 y la desviación típica 0,1708. Chebyshev dice que la probabilidad de que el promedio se aleje 0,5 o más de 3,5 es como mucho 0,029167 dividido por 0,25, es decir 0,1167. Con n igual a 1.000, la cota baja a 0,0117, y con 10.000, a 0,00117.

Esto es la ley débil en acción: para cada margen fijo, la cota tiende a cero. Una simulación con semilla fija dio estos promedios acumulados: 3,10 con 10 tiradas, 3,34 con 100, 3,435 con 1.000, 3,4714 con 10.000 y 3,49743 con 100.000. La curva se acerca a 3,5, aunque no de forma monótona.

```python
import random
random.seed(7)
s = 0
for i in range(1, 100001):
    s += random.randint(1, 6)
    if i in (10, 100, 1000, 10000, 100000):
        print(i, s / i)
```

### Ejemplo 4: el teorema central y la corrección de continuidad

Sea X una binomial con 40 lanzamientos y probabilidad un medio. Queremos la probabilidad de que X sea 17 o menos. Media 20, varianza 10, desviación típica 3,1623.

Valor exacto, sumando las probabilidades binomiales: 0,2148. Aproximación normal sin corrección: estandarizamos 17 y obtenemos z igual a (17−20)/3,1623, que es −0,9487, con probabilidad acumulada 0,1714. Con corrección, usamos 17,5: z igual a −0,7906 y la probabilidad vale 0,2146.

El error sin corrección es 0,0434 y con corrección 0,0002. La razón es geométrica: la binomial reparte la probabilidad del valor 17 sobre el intervalo de 16,5 a 17,5, y la normal continua debe integrarse hasta el borde derecho de ese intervalo. Si te quedas en 17, pierdes media barra del histograma.

### Ejemplo 5: el método delta con una simulación

Sean observaciones exponenciales de media 2, es decir, con desviación típica también 2. Tomamos n igual a 100 y calculamos el logaritmo del promedio. La función es g(x) igual a logaritmo de x, cuya derivada es uno entre x, y vale 0,5 en x igual a 2.

El método delta predice que log(X̄) tiene media aproximada log(2) = 0,6931 y desviación típica 0,5 por 2 entre raíz de 100, o sea 0,1. Una simulación de 20.000 réplicas dio media 0,6882 y desviación típica 0,0998. La media sale un poco más baja que 0,6931: es el sesgo de orden uno entre n que Jensen anticipa, porque el logaritmo es cóncavo y su esperanza queda por debajo del logaritmo de la esperanza. El método delta describe el tamaño principal de la fluctuación; no el sesgo pequeño.

### Ejemplo 6: cuando la ley no se cumple, Cauchy

Sea Xᵢ una variable de Cauchy estándar. Esta distribución no tiene esperanza. Un hecho conocido es que el promedio de n variables de Cauchy independientes tiene la misma distribución que una sola. Así que promediar no ayuda en absoluto.

Una simulación con semilla fija dio estos promedios acumulados: −2,08 con 10 observaciones, 0,15 con 100, −3,63 con 1.000, −0,26 con 10.000 y −1,69 con 100.000. Compara con el dado del ejemplo tercero. Ahí la curva se calmaba; aquí sigue dando saltos grandes a n gigantesco. Lo que falla es una hipótesis, la existencia de la esperanza, y la conclusión se pierde por completo.

### Ejemplo 7: Borel-Cantelli y el criterio de la suma

Sea Aₙ un suceso de probabilidad uno entre n al cuadrado. La suma de todas esas probabilidades converge a π al cuadrado entre 6, que es 1,6449. Como la suma es finita, el primer lema de Borel-Cantelli dice que, con probabilidad uno, solo un número finito de los Aₙ ocurre.

Cambia ahora la probabilidad a uno entre n. La suma de uno entre n diverge (crece sin tope, como el logaritmo de n). Si además los sucesos son independientes, el segundo lema dice que con probabilidad uno ocurren infinitos. La diferencia entre un exponente dos y un exponente uno decide todo. La suma de los primeros cien mil términos con exponente dos es 1,64492, ya prácticamente el valor límite.

### Ejemplo 8: Jensen en un dado

Sea X el resultado de un dado justo. El cuadrado es una función convexa. Entonces la esperanza del cuadrado, que es (1+4+9+16+25+36)/6 = 91/6 = 15,1667, es al menos el cuadrado de la esperanza, 3,5 al cuadrado = 12,25. La diferencia, 2,9167, es justo la varianza.

Con la función uno entre x, también convexa en los positivos, la esperanza de uno entre X es 0,4083 y uno entre la esperanza es 0,2857. Si construyes un estimador aplicando una función no lineal a un promedio, no esperes que sea insesgado. Esa es la conexión práctica entre Jensen y los errores asintóticos.

## Errores frecuentes y malentendidos

**Creer que la ley de los grandes números «compensa» las rachas.** Tras diez caras seguidas, la siguiente tirada sigue teniendo probabilidad un medio. La ley dice que la proporción se estabiliza porque las rachas se **diluyen**, no porque el azar «deba» compensarlas. La suma puede alejarse de n/2; lo que se acerca a un medio es la proporción.

**Confundir la ley débil con la fuerte.** La débil habla de probabilidades para cada n; la fuerte habla de la trayectoria completa. Pasar de una a otra exige el lema de Borel-Cantelli o una hipótesis adicional.

**Pensar que la campana aparece siempre.** El teorema central del límite requiere condiciones. Con varianza infinita no se aplica en su forma clásica, y con variables dominadas por una sola contribución tampoco.

**Decir «n igual a 30 es grande».** No existe un tamaño universal. Con una distribución sesgada, como la exponencial, el intervalo basado en el estadístico t con n igual a 30 cubrió solo el 91,8 % en una simulación, y con n igual a 300 el 94,5 %. Cuanto más asimétrica o de colas pesadas, mayor n se necesita.

**Interpretar la convergencia en distribución como cercanía de valores.** Dos variables con la misma distribución pueden ser independientes y estar lejos en cada resultado. La convergencia en distribución solo compara las probabilidades.

**Olvidar que las desigualdades son cotas, no estimaciones.** Decir «la probabilidad es 0,25» a partir de Chebyshev es un error: lo correcto es «a lo sumo 0,25». Una cota no es una aproximación.

**Aplicar Hoeffding sin acotación o sin independencia.** Es un fallo habitual porque la fórmula es cómoda. Si los datos pueden tomar valores arbitrariamente grandes o están muy correlacionados, la cota no se justifica.

**Pensar que más datos siempre arreglan algo.** Con una muestra sesgada o con la distribución de Cauchy, más datos no reducen el error. Los teoremas hablan de repeticiones del mismo experimento bien definido.

**Creer que estas ideas sirven para predecir sorteos.** Los teoremas límite describen promedios y proporciones en muchas repeticiones; no predicen el resultado del siguiente sorteo de un proceso genuinamente aleatorio. Ni un modelo de inteligencia artificial ni un ordenador cuántico lo cambian.

**Olvidar la corrección de continuidad con variables discretas.** Aproximar una binomial con una normal sin ella puede costar varios puntos de probabilidad, como se vio en el ejemplo cuarto.

## Glosario bilingüe

- **Sucesión de variables aleatorias / sequence of random variables**: lista infinita de variables aleatorias, una por cada n.
- **Ley débil de los grandes números / weak law of large numbers**: el promedio converge en probabilidad a la esperanza.
- **Ley fuerte de los grandes números / strong law of large numbers**: el promedio converge casi seguramente a la esperanza.
- **Teorema central del límite / central limit theorem**: la suma o el promedio estandarizados convergen en distribución a la normal.
- **Convergencia casi segura / almost sure convergence**: la sucesión converge salvo en un conjunto de probabilidad cero.
- **Convergencia en probabilidad / convergence in probability**: la probabilidad de estar lejos del límite tiende a cero.
- **Convergencia en distribución / convergence in distribution**: las funciones de distribución convergen en los puntos de continuidad del límite.
- **Convergencia en Lp / convergence in Lp**: la esperanza de la distancia elevada a p tiende a cero.
- **Desigualdad de Markov / Markov's inequality**: cota de la cola de una variable no negativa usando solo su esperanza.
- **Desigualdad de Chebyshev / Chebyshev's inequality**: cota de la distancia a la media usando la varianza.
- **Desigualdad de Hoeffding / Hoeffding's inequality**: cota exponencial para promedios de variables independientes y acotadas.
- **Desigualdad de Chernoff / Chernoff bound**: cota exponencial que se obtiene aplicando Markov a la exponencial de la variable.
- **Concentración / concentration**: fenómeno por el que una variable queda muy cerca de su valor típico con probabilidad alta.
- **Método delta / delta method**: aproximación normal de una función derivable de un estimador asintóticamente normal.
- **Teorema de Slutsky / Slutsky's theorem**: permite combinar una convergencia en distribución con una convergencia en probabilidad a una constante.
- **Teorema de mapeo continuo / continuous mapping theorem**: una función continua conserva el modo de convergencia.
- **Lema de Borel-Cantelli / Borel-Cantelli lemma**: criterio para decidir si ocurren finitos o infinitos sucesos de una lista.
- **Desigualdad de Jensen / Jensen's inequality**: para una función convexa, la esperanza de la función es al menos la función de la esperanza.
- **Corrección de continuidad / continuity correction**: ajuste de medio punto al aproximar una variable entera por una normal.
- **Estimador consistente / consistent estimator**: estimador que converge en probabilidad al parámetro.
- **Normalidad asintótica / asymptotic normality**: propiedad de un estimador cuyo error escalado converge en distribución a una normal.
- **Tasa de convergencia / rate of convergence**: velocidad a la que un error tiende a cero, por ejemplo uno entre raíz de n.
- **Cota de Berry-Esseen / Berry-Esseen bound**: cota de la distancia máxima entre la distribución del promedio estandarizado y la normal.
- **Cola pesada / heavy tail**: distribución cuyas probabilidades extremas decaen lentamente, como una potencia.
- **Distribución de Cauchy / Cauchy distribution**: ejemplo sin esperanza donde el promedio no converge.
- **Variables independientes e idénticamente distribuidas / independent and identically distributed (i.i.d.)**: independientes y con la misma distribución.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás enunciar con precisión los cuatro modos de convergencia, dibujar de memoria la jerarquía entre ellos y dar un contraejemplo de cada flecha que no se invierte. Podrás distinguir con claridad la ley débil de la ley fuerte y explicar qué garantiza cada una sobre una simulación concreta.

Podrás enunciar el teorema central del límite con sus hipótesis, estandarizar una suma o un promedio, aproximar una probabilidad con la normal, aplicar la corrección de continuidad cuando la variable es entera y valorar el error con la idea de Berry-Esseen.

Podrás demostrar la desigualdad de Chebyshev a partir de la de Markov, deducir la ley débil con ella, y elegir entre Chebyshev, Hoeffding, Chernoff y la aproximación normal según los datos disponibles. Podrás calcular cuántas observaciones hacen falta para estimar una proporción con un margen y una confianza dados, y explicar por qué las respuestas difieren.

Podrás usar el método delta, Slutsky y el mapeo continuo para obtener la distribución aproximada de una función de un promedio, y decidir si un estimador es consistente y asintóticamente normal. Por último, podrás reconocer cuándo un teorema límite no se aplica, por ejemplo con varianza infinita, y explicar por qué.

## El hilo entre las clases

El hilo del bloque es la pregunta «¿qué podemos garantizar sobre un promedio y con qué precio?». Empieza con una garantía débil y barata (Markov) y la va endureciendo a medida que se pagan hipótesis. Con la media sola, Markov. Con la varianza, Chebyshev, que ya demuestra la ley débil. Con la acotación y la independencia, Hoeffding y Chernoff, con colas exponenciales. Con muchos datos, la forma de la campana del teorema central.

En paralelo corre un segundo hilo, el de los modos de convergencia, que enseña en qué idioma está escrita cada garantía. Las leyes débil y fuerte hablan de probabilidad y de casi seguro. El teorema central habla de distribución. Las desigualdades hablan de n finito. Slutsky y el mapeo continuo son los traductores que permiten combinar enunciados de idiomas distintos. El método delta es el traductor aplicado a funciones.

Un tercer hilo es el de las **hipótesis y sus contraejemplos**. Cada teorema aparece con su letra pequeña y con un caso donde la letra pequeña se incumple. Cauchy rompe la ley de los grandes números, un sumando dominante rompe el teorema central, la ausencia de acotación impide aplicar Hoeffding. Esa dinámica de «teorema, hipótesis, contraejemplo» es la que se repite de la primera clase a la última.

Por último, el bloque culmina con la pregunta de la rapidez. Las clases de errores asintóticos, corrección de continuidad y Berry-Esseen ponen cifras al «cuándo es suficiente n». Es el cierre natural: pasamos del «qué ocurre en el infinito» al «qué puedo afirmar con los datos que tengo».

## Debates abiertos y límites

Aunque los resultados clásicos son teoremas firmes, hay discusiones vivas sobre cómo usarlos. Una es la del **tamaño de muestra suficiente**. Las reglas del tipo «con treinta datos basta» son convenciones pedagógicas, no teoremas. La respuesta real depende de la asimetría y las colas de la distribución, y a menudo se decide con simulación.

Otra discusión es la de **qué cota usar**. Las cotas exactas pero pesimistas, como Chebyshev y Hoeffding, dan seguridad y piden más datos. Las aproximaciones, como la normal, piden menos datos y permiten equivocarse. En ámbitos donde un error es caro suele preferirse la garantía; en exploración, la aproximación. No hay una elección universal.

También se debate el papel de las **colas pesadas** en el mundo real. Hay fenómenos en los que los extremos pesan mucho y los promedios convergen despacio o no convergen. Decidir si un conjunto de datos tiene o no varianza finita es difícil con muestras finitas, y la conclusión es sensible a un puñado de observaciones extremas.

Finalmente, los teoremas suponen **independencia** o una dependencia débil. Muchas series reales, como las de mercados o las de clima, tienen dependencia fuerte y cambios de régimen. Extender los teoremas a esos casos es un campo de investigación activo, y aquí solo lo rozamos. Todo lo anterior habla de promedios de repeticiones, no de predicciones individuales, y nada de este bloque es una recomendación de apuesta ni de inversión.

## Cómo estudiar el bloque

Empieza por la clase de convergencia y el primer SVG, y no sigas hasta poder recitar la jerarquía y un contraejemplo. Después avanza en el orden de la secuencia. Las diez clases del núcleo conceptual forman una primera vuelta completa: lee, resuelve a mano los ejemplos y simula.

Para cada teorema, haz una tabla de tres columnas: enunciado, hipótesis y contraejemplo cuando se violan. Es el mejor resumen posible. Escribe el enunciado con tus palabras antes de mirar el libro.

Simula todo lo que puedas. Un pequeño programa de veinte líneas que repita mil veces un experimento y dibuje el promedio te enseña más que una página de teoría. Prueba con el dado, con la moneda, con la exponencial y con la de Cauchy, y observa qué cambia.

Cuando termines un bloque de clases, contesta primero la [autoevaluación](AUTOEVALUACION.md) a mano y solo después lee las respuestas. Si fallas una, vuelve a la clase y rehaz el ejemplo. Y ten paciencia: la primera vez que se estudia convergencia casi segura, casi todo el mundo se pierde. Es normal. Con dos pasadas y un par de contraejemplos propios, se asienta.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones a la vez. Has estudiado las veintiséis clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda una tarea de síntesis.

Como prueba final, intenta lo siguiente sin mirar. Dibuja la jerarquía de convergencias con un contraejemplo por flecha. Acota la probabilidad de sesenta o más caras en cien lanzamientos con Markov, Chebyshev y Hoeffding, y compara con el valor exacto. Calcula cuántos datos hacen falta para estimar una proporción con un margen dado. Aproxima una binomial con y sin corrección de continuidad. Calcula la desviación típica aproximada del logaritmo de un promedio con el método delta. Explica por qué el promedio de variables de Cauchy no converge.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las veintiséis son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Billingsley, P., *Probability and Measure*: texto clásico con la teoría de los modos de convergencia, Borel-Cantelli y los teoremas límite. Consulta en línea no verificada de la edición.
- Feller, W., *An Introduction to Probability Theory and Its Applications*: obra clásica que trata las leyes de los grandes números y el teorema central del límite. Consulta en línea no verificada de la edición.
- Durrett, R., *Probability: Theory and Examples*: texto de referencia sobre leyes de los grandes números, teorema central y convergencia. Consulta en línea no verificada de la edición.
- Boucheron, S., Lugosi, G. y Massart, P., *Concentration Inequalities*: libro dedicado a las desigualdades de concentración. Consulta en línea no verificada.
- Hoeffding, W. (1963), «Probability inequalities for sums of bounded random variables», *Journal of the American Statistical Association*: artículo original de la desigualdad que lleva su nombre. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos `math` y `random`: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B26 Procesos estocásticos](../B26/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B28 Caos y dinámica →](../B28/README.md)**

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
