<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 24 — Inferencia bayesiana

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 138 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-138-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B23 Inferencia frecuentista](../B23/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B25 Regresión y causalidad →](../B25/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 24 — Inferencia bayesiana](../../assets/diagramas/bloques/B24.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque enseña una manera de aprender de los datos. Empiezas con una idea previa sobre algo que no conoces. Observas datos. Y corriges tu idea de forma ordenada, sin tirarla a la basura ni aferrarte a ella. Eso es la inferencia bayesiana. La regla que hace la corrección se llama teorema de Bayes, y ya la conoces del bloque de probabilidad condicional. Aquí la usas como motor de todo un método.

Piensa en una situación cotidiana y ficticia. Un amigo te dice que lanzó una moneda diez veces y salieron siete caras. ¿Está trucada? Antes de oír el dato, tenías una opinión: casi todas las monedas son bastante justas. Tras oírlo, tu opinión se mueve un poco hacia «quizá favorece la cara», pero no del todo, porque siete de diez es un resultado que una moneda justa produce con frecuencia. La inferencia bayesiana convierte esa intuición en números. Dice cuánto debe moverse tu opinión, con qué incertidumbre queda y qué esperas ver en los próximos lanzamientos.

La palabra clave es **incertidumbre**. En la estadística bayesiana, lo que no conoces se describe con una distribución de probabilidad. Si no sabes la probabilidad de cara de la moneda, no eliges un solo número: describes cuán plausible es cada valor entre 0 y 1. Al principio la descripción es amplia. Con cada dato se estrecha. El resultado final no es «la probabilidad es 0,7», sino una curva completa que dice «probablemente entre 0,4 y 0,86, con lo más plausible hacia el centro».

El bloque tiene dos mitades que se ayudan entre sí. La primera es el **cálculo exacto**, que funciona cuando prior y verosimilitud encajan matemáticamente, como en el modelo beta-binomial. Allí todo se hace con fórmulas sencillas, y se entiende cada pieza. La segunda es el **cálculo aproximado**, imprescindible cuando los modelos son más ricos y las fórmulas no existen. Ahí aparecen las cadenas de Markov, el muestreo, los diagnósticos que dicen si el cálculo es de fiar, y las aproximaciones variacionales.

Hay una tercera parte, menos vistosa y quizá la más importante: la **crítica del modelo**. Un modelo bayesiano siempre responde, aunque esté mal planteado. Siempre devuelve una posterior ordenada y con apariencia seria. Por eso el bloque dedica clases enteras a los chequeos predictivos, a la sensibilidad respecto de la prior, a la comparación de modelos y a la calibración por simulación. Aprender a calcular una posterior es la mitad del oficio. Aprender a desconfiar de ella con método es la otra mitad.

Una advertencia sobre el estado del trabajo. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento es una guía de estudio. Explica qué se estudia, cómo se conecta y cómo se aprende. No equivale a las clases y nada de lo que lees aquí debe tomarse como una clase terminada ni revisada por una persona independiente.

Un último aviso de método. Todos los ejemplos son ficticios y didácticos: monedas, llamadas, grupos de estudiantes y similares. Nada de esto es asesoría para decidir apuestas, inversiones ni diagnósticos. Cuando una cifra de la vida real importe, hay que ir a su fuente primaria.

## Por qué está en ese lugar de la ruta

B24 pide dos bloques previos: [B17](../B17/README.md), «Probabilidad condicional», y [B18](../B18/README.md), «Variables aleatorias». Los dos son literalmente los ingredientes de este bloque.

De la probabilidad condicional viene el teorema de Bayes, que dice cómo pasar de «la probabilidad de los datos dado un supuesto» a «la probabilidad del supuesto dados los datos». Sin esa idea clara, las palabras prior, verosimilitud y posterior son etiquetas vacías. En B17 ese teorema se usaba con sucesos, por ejemplo una prueba médica ficticia con una enfermedad que está o no está. Aquí se usa con parámetros que pueden tomar infinitos valores, y por eso necesitas el segundo bloque.

De las variables aleatorias vienen las distribuciones: la binomial para contar éxitos, la de Poisson para contar eventos, la normal para medidas continuas, la beta para describir proporciones. También viene la idea de densidad, de esperanza y de varianza. La inferencia bayesiana trata a un parámetro desconocido como si fuera una variable aleatoria, y para eso hay que saber moverse con distribuciones.

El bloque también se sitúa justo después de [B23](../B23/README.md), «Inferencia frecuentista», en el orden de la ruta, aunque B23 no sea prerrequisito formal. Esa vecindad es útil. Verás dos filosofías para responder a la misma pregunta: ¿qué puedo decir del mundo a partir de una muestra? La frecuentista razona sobre lo que pasaría si repitiéramos el muestreo muchas veces. La bayesiana razona sobre lo que es plausible dado lo que ya observamos. Cada una tiene fortalezas, y conocer las dos protege de dogmatismos. Con todo, no hace falta haber cerrado B23 para entender B24, porque sus prerrequisitos son solo B17 y B18.

Después de B24 viene [B25](../B25/README.md), «Regresión y causalidad». Allí los modelos tienen predictores, coeficientes y estructuras causales. Casi todo lo que aprendas aquí sobre priors, cálculo y diagnóstico se reutiliza al ajustar regresiones bayesianas. Por eso B24 hace de puente: enseña el método con modelos pequeños y transparentes para que luego pueda aplicarse a modelos grandes sin perder el hilo.

La justificación oficial del bloque es «profundizar construcción, cálculo y crítica de modelos bayesianos». Esas tres palabras ordenan el estudio. Construir es elegir prior y verosimilitud. Calcular es obtener la posterior, de forma exacta o aproximada. Criticar es preguntarse si lo obtenido merece confianza. Si el bloque se estudiara solo hasta el cálculo, quedaría una receta. Con la crítica se convierte en oficio.

## Antes de empezar

Necesitas cuatro cosas. Primero, saber leer el teorema de Bayes: que la probabilidad de A dado B se obtiene a partir de la de B dado A y de las probabilidades de partida. Segundo, conocer la distribución binomial, que cuenta cuántos éxitos hay en un número fijo de intentos independientes. Tercero, entender qué es una función de densidad y que el área bajo ella vale uno. Cuarto, haber visto la esperanza y la varianza de una variable aleatoria. Si alguno de esos puntos está flojo, repasa B17 y B18 antes de seguir.

También ayuda un poco de cálculo, aunque no mucho. Cuando aparezca una integral, la idea siempre será la de «sumar sobre todos los valores posibles», y se explicará con palabras y con una versión por cuadrícula que se puede calcular sin técnicas especiales. No hace falta resolver integrales a mano en este bloque.

Python es el cuaderno de comprobación. Se usan sobre todo `math`, `random` y `fractions`, que vienen con el lenguaje. En una práctica real se emplean bibliotecas especializadas, pero aquí interesa que veas cada paso, así que el código es corto y legible. Basta con ejecutar el fragmento y comparar el resultado con el que obtuviste a mano.

Una nota sobre notación. Se escribe θ (la letra griega theta) para el parámetro desconocido: por ejemplo, la probabilidad real de cara de una moneda. Se escribe y para los datos observados. Se escribe p(θ) para la prior, p(y | θ) para la verosimilitud y p(θ | y) para la posterior. La barra vertical se lee «dado que». Estos símbolos se explican otra vez al aparecer. En el texto la coma separa decimales, como en 0,643, y en el código se usa el punto.

Una nota de ánimo. La estadística bayesiana tiene fama de difícil, en parte por la notación y en parte por viejas discusiones filosóficas. La idea de fondo, sin embargo, es muy humana: aprender actualizando. Si una explicación te parece abstracta, vuelve a la moneda de diez lanzamientos. Casi toda la teoría del bloque cabe en ese ejemplo.

## Mapa del bloque

El bloque tiene veintiocho clases en dos fases. La primera, el **núcleo conceptual**, reúne diez clases: prior, verosimilitud, posterior, conjugación, modelo beta-binomial, predictiva, intervalos creíbles, MCMC, sensibilidad y comparación de modelos. Dan el esqueleto completo de un análisis. La segunda, **profundización y transferencia**, reúne dieciocho clases que ahondan en cada pieza: tipos de prior, otros modelos conjugados, modelos jerárquicos, chequeos predictivos, algoritmos de muestreo concretos, diagnósticos, métodos aproximados, factores de Bayes, validación cruzada y calibración.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas se leen «lleva a».

```mermaid
flowchart TD
  PR[Prior] --> PO[Posterior]
  VE[Verosimilitud] --> PO
  PO --> CO[Conjugación]
  CO --> BB[Beta-binomial]
  CO --> NN[Normal-normal]
  CO --> GP[Gamma-Poisson]
  PO --> IC[Intervalos creíbles]
  PO --> PP[Predictiva]
  PR --> PRI[Priors débiles e informativas]
  PRI --> IMP[Priors impropias]
  PR --> CPP[Chequeo previo]
  PO --> INT[Integración numérica]
  INT --> MC[MCMC]
  MC --> MH[Metropolis-Hastings]
  MC --> GI[Gibbs]
  MC --> HMC[Hamiltonian MC]
  MC --> DG[R-hat y ESS]
  MC --> VI[Inferencia variacional]
  PP --> CPO[Chequeo posterior]
  PO --> SE[Sensibilidad a priors]
  PO --> CM[Comparación de modelos]
  CM --> BF[Factores de Bayes]
  CM --> LO[LOO y WAIC]
  BB --> JE[Modelos jerárquicos]
  CPO --> CAL[Calibración por simulación]
```

La primera figura es la imagen que resume todo el bloque. Dibuja, sobre un mismo eje, tres curvas del ejemplo de la moneda con siete caras en diez lanzamientos. La curva azul es la prior, una creencia modesta centrada en 0,5. La curva roja punteada es la verosimilitud, que dice qué valores del parámetro hacen más probable lo observado, con máximo en 0,7. La curva verde es la posterior, que queda entre las dos y es más estrecha. La banda verde bajo el eje marca el intervalo creíble del 95 %, que va de 0,386 a 0,861. Mírala con calma: casi todas las clases del bloque son variaciones de esa figura.

![Prior, verosimilitud y posterior en el ejemplo beta-binomial](../../assets/diagrams/B24/01-prior-verosimilitud-posterior.svg)

Fíjate en dos detalles de la figura. El primero es que la posterior no coincide con ninguna de las otras dos: se coloca en un punto intermedio, más cerca de los datos que de la prior porque hay diez observaciones y la prior es modesta. El segundo es que la posterior es más estrecha que la prior. Más información significa menos incertidumbre. Ese estrechamiento es el aprendizaje, hecho visible.

La segunda figura no muestra números sino un proceso. Es el ciclo de trabajo bayesiano, con seis pasos: plantear el modelo, comprobar la prior con simulaciones, calcular la posterior, diagnosticar el cálculo, criticar el modelo y comparar o probar sensibilidad. Una flecha vuelve al principio, porque casi nunca el primer modelo es el definitivo. La primera mitad del bloque cubre sobre todo los pasos 1 y 3 en su versión exacta. La segunda mitad pone el foco en los pasos 2, 4, 5 y 6, que son los que más a menudo se omiten y los que más separan un análisis serio de uno ingenuo.

![Ciclo de trabajo bayesiano en seis pasos](../../assets/diagrams/B24/02-ciclo-de-trabajo-bayesiano.svg)

Observa que esta segunda figura es independiente de cualquier modelo concreto. Sirve para el modelo de la moneda y sirve para uno con cientos de parámetros. Por eso conviene tenerla a la vista durante todo el estudio: cuando una clase nueva te parezca un tema aparte, búscala en el ciclo y verás a qué paso del trabajo pertenece.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B24-C01 — Prior](B24-C01.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C03 — Verosimilitud](B24-C03.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C05 — Posterior](B24-C05.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C07 — Conjugación](B24-C07.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C09 — Beta-binomial](B24-C09.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C11 — Predictiva](B24-C11.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C13 — Intervalos creíbles](B24-C13.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C15 — MCMC](B24-C15.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C17 — Sensibilidad](B24-C17.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C19 — Comparación de modelos](B24-C19.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C21 — Priors informativas y débiles](B24-C21.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C22 — Priors impropias y posterior propia](B24-C22.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C23 — Modelo normal-normal](B24-C23.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C24 — Modelo Gamma-Poisson](B24-C24.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C25 — Modelos jerárquicos y pooling parcial](B24-C25.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C26 — Posterior predictiva](B24-C26.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C27 — Chequeos predictivos previos](B24-C27.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C28 — Chequeos predictivos posteriores](B24-C28.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C29 — Integración numérica](B24-C29.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C30 — Metropolis-Hastings](B24-C30.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C31 — Gibbs sampling](B24-C31.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C32 — Hamiltonian Monte Carlo](B24-C32.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C33 — Diagnósticos R-hat y ESS](B24-C33.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C34 — Inferencia variacional](B24-C34.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C35 — Factores de Bayes y límites](B24-C35.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C36 — LOO y WAIC](B24-C36.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C37 — Calibración por simulación](B24-C37.md) | 📝 ficha (por desarrollar) | B17, B18 |
| [B24-C38 — Sensibilidad y robustez a priors](B24-C38.md) | 📝 ficha (por desarrollar) | B17, B18 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Ninguna de las veintiocho clases está desarrollada todavía: son fichas con temario revisado. Lo que sigue explica su contenido previsto, no un texto ya escrito ni revisado por una persona independiente. Los números que aparecen se comprobaron con código.

### B24-C01 — Prior

La pregunta es qué sabes sobre algo desconocido antes de mirar los datos y cómo se escribe eso con una distribución. La prior es una distribución de probabilidad sobre el parámetro. Si el parámetro es la probabilidad de cara de una moneda, la prior reparte plausibilidad entre 0 y 1. La beta de parámetros 1 y 1 es plana: todos los valores valen lo mismo. La beta de parámetros 2 y 2 forma una campana suave centrada en 0,5, con desviación típica 0,224.

El ejemplo breve: con la beta 2 y 2, esperas que la moneda sea más o menos justa, pero no te sorprenderías con 0,3 ni con 0,7. La clase estudia cómo traducir conocimiento vago en una forma matemática, y distingue entre una prior que expresa información y una que solo evita imponerla.

Cuesta aceptar que escribir una prior es una decisión visible y discutible. Pero toda inferencia parte de supuestos, y la prior es la forma honesta de mostrarlos. Conecta con Verosimilitud y Posterior, que completan el trío, y con las clases de priors informativas, impropias y de sensibilidad.

### B24-C03 — Verosimilitud

Responde a qué valor del parámetro hace más esperables los datos que ves. La verosimilitud toma los datos como fijos y deja variar el parámetro. Es la misma fórmula que la probabilidad de los datos, pero leída al revés. Con siete caras en diez lanzamientos y un parámetro θ, la verosimilitud es proporcional a θ elevado a 7 por (1 − θ) elevado a 3.

El ejemplo breve: esa expresión alcanza su máximo en θ = 0,7. Con θ = 0,5 vale menos, y con θ = 0,1 vale casi nada. No es una probabilidad sobre θ: sus valores no suman uno cuando se recorre θ. Esa es la confusión más frecuente de la clase, y se aclara con el área bajo la curva.

También se estudia por qué la verosimilitud es el vínculo entre el modelo y el mundo: aquí se decide cómo se generan los datos, por ejemplo binomial para conteos de éxitos. Conecta con la binomial y la Poisson de B18, con Prior y Posterior, y con la comparación de modelos, donde se promedia la verosimilitud sobre la prior.

### B24-C05 — Posterior

La pregunta central de todo el bloque: ¿qué sé del parámetro después de ver los datos? La posterior es proporcional a la prior multiplicada por la verosimilitud. Es el teorema de Bayes escrito para un parámetro continuo. El «proporcional» importa: falta una constante que hace que el área sume uno, y calcularla es la parte difícil de casi todo el bloque.

El ejemplo breve: con prior beta 2 y 2 y siete caras en diez lanzamientos, la posterior es una beta 9 y 5. Su media es 9/14, es decir, 0,643, y la probabilidad de que θ supere 0,5 es de alrededor de 0,867. Esas dos cifras responden en lenguaje natural lo que quería saber quien preguntó por la moneda.

Cuesta ver la posterior como un compromiso: ni la prior ni los datos mandan solos. Lo que decide el reparto es cuánta información aporta cada uno. Conecta con Conjugación, que da fórmulas exactas, con Intervalos creíbles y Predictiva, que resumen la posterior, y con MCMC, que la aproxima cuando no hay fórmula.

### B24-C07 — Conjugación

Responde a cuándo la posterior pertenece a la misma familia que la prior, de modo que actualizar es solo cambiar dos números. Una prior es conjugada de una verosimilitud si, al multiplicarlas, el resultado vuelve a tener la forma de la prior. Es un regalo matemático: evita integrales y deja la actualización como una suma.

El ejemplo breve: con la beta y la binomial, sumas los éxitos al primer parámetro y los fracasos al segundo. De la beta 2 y 2 pasas a la beta 9 y 5 sin integrar nada. Los parámetros de la prior se leen como «datos imaginarios» previos, lo que da una intuición excelente.

Cuesta recordar que la conjugación es una comodidad, no una verdad sobre el mundo. A veces la prior conjugada no representa lo que de verdad sabes. Conecta con Beta-binomial, Normal-normal y Gamma-Poisson, que son tres casos concretos, y con MCMC, que aparece cuando ya no hay conjugación.

### B24-C09 — Beta-binomial

Responde al problema más básico de la inferencia: estimar una proporción a partir de éxitos y fracasos. El modelo beta-binomial une una prior beta con una verosimilitud binomial. Es el modelo de laboratorio del bloque, pequeño pero completo.

El ejemplo breve: lanzas una moneda diez veces y salen siete caras. Con prior uniforme (beta 1 y 1), la posterior es la beta 8 y 4, con media 0,667. Con la beta 2 y 2, es la beta 9 y 5, con media 0,643. Con una prior fuerte, como la beta 20 y 20, la media sube solo hasta 0,54, porque la creencia previa pesa como cuarenta lanzamientos imaginarios frente a diez reales.

Cuesta captar que el peso de la prior se mide en tamaño muestral equivalente. La clase pide interpretar los parámetros como éxitos y fracasos previos. Conecta con Prior, Conjugación, Predictiva y Sensibilidad, y se retoma al llegar a los modelos jerárquicos, donde muchas proporciones se estiman a la vez.

### B24-C11 — Predictiva

Responde a qué esperas ver en datos futuros, no solo qué crees del parámetro. La distribución predictiva promedia las predicciones de todos los valores plausibles de θ, ponderadas por la posterior. Así la incertidumbre del parámetro se traslada a la predicción.

El ejemplo breve: con la posterior beta 9 y 5, quieres predecir cuántas caras saldrán en cinco lanzamientos nuevos. La probabilidad de 0 caras es 0,015, la de 3 es 0,289 y la de 5 es 0,150. Fíjate: con θ fijo en 0,643 la probabilidad de cinco caras sería 0,111, así que la predictiva es más ancha porque no olvida que θ es incierto.

Cuesta distinguir la incertidumbre sobre el parámetro de la variabilidad de los datos. Son dos fuentes distintas y la predictiva suma las dos. Conecta con Posterior, con Posterior predictiva y los chequeos predictivos, y con Gamma-Poisson, donde la predictiva tiene una forma conocida.

### B24-C13 — Intervalos creíbles

Responde a cómo resumir una posterior en un rango. Un intervalo creíble del 95 % es un tramo que contiene al parámetro con probabilidad 0,95, según la posterior. A diferencia del intervalo de confianza frecuentista, se lee de forma directa: hay un 95 % de probabilidad de que θ esté dentro, dados el modelo y los datos.

El ejemplo breve: para la beta 9 y 5, el intervalo central de 95 % va de 0,386 a 0,861. Es ancho, y eso es honesto: diez lanzamientos informan poco. Existe también el intervalo de mayor densidad, que elige los valores más plausibles y puede ser más corto cuando la posterior es asimétrica.

Cuesta no sobreinterpretar: el intervalo depende de la prior y del modelo, no es una propiedad del mundo. Y hay muchos intervalos del mismo nivel, de modo que hay que declarar cuál se usa. Conecta con Posterior, con MCMC, donde se calcula con cuantiles de una muestra, y con Calibración por simulación.

### B24-C15 — MCMC

Responde a qué hacer cuando no hay fórmula para la posterior. MCMC significa Monte Carlo por cadenas de Markov. La idea es construir un paseo aleatorio que visite cada valor de θ con frecuencia proporcional a su plausibilidad posterior. Después de caminar el tiempo suficiente, el historial del paseo funciona como una muestra de la posterior.

El ejemplo breve: aunque la beta 9 y 5 sí tiene fórmula, sirve para comprobar el método. Una cadena de 20.000 pasos, descartando los 2.000 primeros, dio media 0,644 y desviación 0,124, frente a los valores exactos 0,643 y 0,124. El método acierta, y es gratis para modelos sin fórmula.

Cuesta aceptar que la muestra no es independiente: cada paso depende del anterior. Eso obliga a diagnosticar. La clase presenta la idea general; los algoritmos concretos llegan después. Conecta con Integración numérica, con Metropolis-Hastings, Gibbs y Hamiltonian Monte Carlo, y con Diagnósticos R-hat y ESS.

### B24-C17 — Sensibilidad

Responde a cuánto cambian las conclusiones si cambia la prior. La idea es repetir el análisis con varias priors razonables y comparar. Si las conclusiones casi no se mueven, son robustas. Si se mueven mucho, los datos no alcanzan para decidir y hay que decirlo.

El ejemplo breve: con siete caras en diez lanzamientos, la media posterior es 0,682 con la beta 0,5 y 0,5, 0,667 con la plana, 0,643 con la beta 2 y 2, y 0,540 con la beta 20 y 20. Si alguien parte de una prior que cree la moneda casi siempre cruz (beta 1 y 9), obtiene 0,400. Las respuestas dependen de la prior, y eso es información útil en sí misma.

Cuesta porque exige trabajo extra y a veces produce resultados incómodos. Pero un análisis que no muestra su sensibilidad pide confianza ciega. Conecta con Prior, con Priors informativas y débiles, y se profundiza en la última clase del bloque.

### B24-C19 — Comparación de modelos

Responde a cómo elegir entre dos explicaciones de los mismos datos. Cada modelo es una combinación de prior y verosimilitud. Una manera de compararlos es mirar qué probabilidad asigna cada uno a los datos observados, promediando sobre su prior. Eso se llama verosimilitud marginal o evidencia.

El ejemplo breve: un modelo dice que la moneda es exactamente justa (θ = 0,5) y otro que θ es desconocida con prior plana. Con siete caras en diez lanzamientos, la evidencia del primero es 0,117 y la del segundo 0,091. El cociente del segundo entre el primero, el factor de Bayes, es 0,78. Dicho al revés, 1,29 a favor de la moneda justa: una ventaja mínima, los datos no distinguen bien entre ambos.

Cuesta ver que un modelo más flexible no gana por serlo: paga un precio por repartir su prior en muchos valores. Conecta con Verosimilitud, con Factores de Bayes y límites, y con LOO y WAIC, que miden la capacidad predictiva en lugar de la evidencia.

### B24-C21 — Priors informativas y débiles

Responde a cuánta información debe llevar una prior. Una prior informativa expresa conocimiento sustancial, por ejemplo de estudios anteriores o de límites físicos. Una prior débil solo descarta lo absurdo, como proporciones negativas o alturas humanas de diez metros, sin empujar la conclusión.

El ejemplo breve: una beta 20 y 20 afirma que θ está, con probabilidad cercana al 95 %, entre 0,34 y 0,66, y pesa como cuarenta observaciones. Una beta 1 y 1 pesa como dos. La primera exige justificación: ¿de dónde sale ese conocimiento? La segunda es fácil de defender, pero con pocos datos puede dar conclusiones demasiado dispersas.

Cuesta encontrar el equilibrio, y sobre él hay discusión legítima. La clase enseña a documentar de dónde sale cada prior y a probar alternativas. Conecta con Prior y Sensibilidad, con Chequeos predictivos previos, que ayudan a ver qué datos permite cada prior, y con modelos jerárquicos, donde la prior se aprende de los datos.

### B24-C22 — Priors impropias y posterior propia

Responde a qué pasa cuando una prior no suma uno, como la «plana en toda la recta real». Una prior impropia no es una distribución válida porque su área es infinita. A veces, aun así, la posterior resulta propia, es decir, sí es una distribución legítima. A veces no, y entonces el análisis es un espejismo.

El ejemplo breve: en un modelo normal con media desconocida, una prior plana sobre la media da una posterior propia en cuanto hay al menos un dato. En otros modelos, una prior impropia con pocos datos produce una posterior que tampoco suma uno, y cualquier resumen carece de sentido. Es un riesgo peligroso porque un algoritmo de muestreo puede seguir devolviendo números.

Cuesta porque exige comprobar una condición matemática que el ordenador no avisa. Conecta con Priors informativas y débiles, con Normal-normal, y con Diagnósticos, porque una posterior impropia puede aparecer como cadenas que se escapan sin estabilizarse.

### B24-C23 — Modelo normal-normal

Responde a cómo se actualiza una media cuando los datos son normales y la prior sobre la media también. Con la desviación típica de los datos conocida, la posterior vuelve a ser normal. La media posterior es un promedio ponderado entre la media previa y la media muestral, con pesos dados por las precisiones, que son los inversos de las varianzas.

El ejemplo breve, ficticio: una prueba tiene prior normal de media 100 y desviación 15, y se observan nueve resultados con media 108 y desviación conocida 12. La posterior tiene media 107,47 y desviación 3,86. Los datos pesan un 93 % y la prior un 7 %. El intervalo creíble del 95 % va de 99,89 a 115,04.

Cuesta tomar la precisión como idea natural: más precisión significa más peso. Conecta con Conjugación, con Priors, con Modelos jerárquicos, donde este promedio ponderado se llama contracción, y con Posterior predictiva, que en este modelo suma la incertidumbre de la media y la del dato.

### B24-C24 — Modelo Gamma-Poisson

Responde a cómo se estiman tasas de conteos: llamadas por hora, fallos por semana, partículas por segundo. La verosimilitud es Poisson, que cuenta eventos, y la prior sobre la tasa es Gamma, que vive en los positivos. Es otro caso conjugado: la posterior vuelve a ser Gamma.

El ejemplo breve y ficticio: prior Gamma de forma 3 y tasa 1, con media 3. Se observan cuatro intervalos con 2, 5, 3 y 6 eventos, que suman 16. La posterior es una Gamma de forma 19 y tasa 5, con media 3,8 y desviación 0,87. La media muestral sola daría 4. La prior tira un poco hacia abajo.

Cuesta recordar qué es «forma» y qué es «tasa», y que a veces las bibliotecas usan escala, que es el inverso. La clase insiste en mirar siempre la convención. Conecta con Conjugación, con Predictiva, cuya forma exacta es la binomial negativa, y con modelos jerárquicos de conteos.

### B24-C25 — Modelos jerárquicos y pooling parcial

Responde a cómo estimar muchos grupos parecidos a la vez, sin tratarlos como idénticos ni como totalmente independientes. En un modelo jerárquico, cada grupo tiene su parámetro, y esos parámetros comparten una prior cuyos propios parámetros se aprenden de los datos. El resultado es el pooling parcial: cada estimación se acerca a la media general en proporción a su incertidumbre.

El ejemplo breve y ficticio: un grupo con 4 estudiantes y media 60, y otro con 100 estudiantes y media 60, parten de una media general de 50. Con los números de la clase, el primero se ve arrastrado hasta 55 y el segundo hasta 59,6. Los grupos pequeños se contraen más porque saben menos.

Cuesta aceptar que una estimación se aleje de su propio promedio muestral y que eso sea una virtud. Conecta con Normal-normal, con Beta-binomial, con MCMC, porque estos modelos casi nunca tienen fórmula exacta, y con Chequeos posteriores.

### B24-C26 — Posterior predictiva

Responde a qué datos produciría el modelo ya ajustado. Es la distribución predictiva de la clase anterior aplicada a la práctica: se extrae un valor de θ de la posterior y luego se simula un dato con ese valor, y se repite muchas veces. La nube de datos simulados dice qué considera normal el modelo.

El ejemplo breve: con la posterior beta 9 y 5, la media de las caras esperadas en cinco lanzamientos es 3,21. Si en la práctica se obtuvieran cinco caras seguidas, la clase enseña a decidir si eso es raro para el modelo o dentro de lo previsto. La probabilidad de las cinco caras es 0,150, bastante alta, no una rareza.

Cuesta ver que la predictiva sirve para dos cosas: predecir y criticar. Son usos distintos. Conecta con Predictiva, con Chequeos predictivos previos y posteriores, y con MCMC, ya que la simulación se hace sobre las muestras de la cadena.

### B24-C27 — Chequeos predictivos previos

Responde a si la prior, antes de ver datos, genera datos razonables. Se simula un parámetro desde la prior, luego un conjunto de datos desde la verosimilitud, y se mira si lo simulado es plausible. Es un control de cordura previo al análisis.

El ejemplo breve: con la prior beta 2 y 2 y diez lanzamientos, la probabilidad previa de 0 caras es 0,039, la de 5 es 0,126 y la de 10 es 0,039. Es una predictiva suave y sensata. En cambio, una prior que concentrara toda su masa en 0,99 diría que casi seguro verás diez caras; si eso no encaja con lo que sabes, la prior está mal.

Cuesta porque obliga a pensar en datos, no en parámetros, y los parámetros suelen ser abstractos. Conecta con Priors informativas y débiles, con Priors impropias, con Posterior predictiva y con Calibración por simulación.

### B24-C28 — Chequeos predictivos posteriores

Responde a si el modelo ajustado puede reproducir rasgos importantes de los datos reales. Se simulan muchos conjuntos de datos desde la posterior predictiva y se comparan con el observado mediante un estadístico elegido: máximo, número de rachas, proporción de ceros. Si el dato real queda en el extremo, el modelo falla en ese aspecto.

El ejemplo breve: si se ajusta un modelo de conteos Poisson y los datos reales tienen mucha más dispersión que la que el modelo genera, el chequeo lo revela aunque la media esté bien estimada. Entonces conviene un modelo con más variabilidad, como el binomial negativo.

Cuesta elegir el estadístico: debe medir algo que te importe y que el modelo no haya ajustado directamente. También cuesta no interpretar un único valor extremo como prueba de nada. Conecta con Posterior predictiva, Comparación de modelos y Calibración, y cierra el paso 5 del ciclo de trabajo.

### B24-C29 — Integración numérica

Responde a cómo calcular la constante que falta para que la posterior sume uno. Esa constante es una integral sobre todos los valores del parámetro, la evidencia. En el ejemplo de la moneda es fácil. Con varios parámetros, deja de serlo, y la integral explota en dificultad.

El ejemplo breve: para el kernel θ⁸(1 − θ)⁴ de la beta 9 y 5, una cuadrícula de mil puntos da una integral de 0,000155400, cuyo inverso, 6.435, coincide con el valor exacto. Una sola dimensión se resuelve con cuadrícula. Con diez parámetros, la cuadrícula necesitaría una cantidad de puntos astronómica.

Cuesta ver por qué fallan las cuadrículas en dimensiones altas: es lo que se llama la maldición de la dimensionalidad. Conecta con Posterior, con MCMC, que es la salida a ese callejón, y con Factores de Bayes, donde esas integrales son el objeto de interés.

### B24-C30 — Metropolis-Hastings

Responde a cómo construir concretamente una cadena que muestree una posterior. En cada paso se propone un valor nuevo cerca del actual. Si la posterior allí es mayor, se acepta. Si es menor, se acepta con una probabilidad igual al cociente de ambas. La constante desconocida se cancela, y por eso funciona sin saber normalizar.

El ejemplo breve: para la beta 9 y 5 con saltos normales de desviación 0,15, la tasa de aceptación fue de 0,665 y la cadena recuperó media y dispersión correctas. Si el salto es muy pequeño, casi todo se acepta pero la cadena apenas se mueve. Si es muy grande, casi todo se rechaza. La clase enseña a afinar ese tamaño.

Cuesta la lógica de aceptar movimientos «peores». Es necesaria para no quedar atrapado en un máximo. Conecta con MCMC, con Gibbs y Hamiltonian Monte Carlo, que mejoran las propuestas, y con Diagnósticos R-hat y ESS.

### B24-C31 — Gibbs sampling

Responde a cómo muestrear varios parámetros cuando cada uno es fácil de muestrear dado el resto. En el muestreo de Gibbs se actualiza un parámetro cada vez, extrayéndolo de su distribución condicional. Es un caso especial de Metropolis-Hastings en el que toda propuesta se acepta.

El ejemplo breve: en un modelo normal con media y varianza desconocidas, dado el valor de la varianza, la media tiene una distribución normal; dado el valor de la media, la varianza tiene una distribución conocida. Alternar entre las dos produce una muestra conjunta. No requiere ajustar tamaños de salto, lo que lo hace cómodo.

Cuesta cuando los parámetros están muy correlacionados: la cadena avanza a pasitos y hace falta mucho tiempo. Conecta con Metropolis-Hastings, con Modelos jerárquicos, donde se usa con frecuencia, y con Diagnósticos y ESS.

### B24-C32 — Hamiltonian Monte Carlo

Responde a cómo explorar posteriores complicadas con pasos largos y pocos rechazos. La idea es tratar el parámetro como una partícula que rueda por el paisaje de la log-posterior, con una velocidad aleatoria. Usa el gradiente, es decir, la pendiente, para saber hacia dónde ir. Es la base de varias herramientas modernas.

El ejemplo breve: en una posterior con forma de valle estrecho y largo, un salto aleatorio ciego casi siempre cae fuera del valle, mientras que la partícula con inercia lo recorre. Existe una variante con ajuste automático de la longitud de la trayectoria, conocida como NUTS, descrita por Hoffman y Gelman, que se cita en las referencias.

Cuesta porque la física es una metáfora y requiere calcular gradientes y ajustar parámetros internos. Además no maneja bien parámetros discretos. Conecta con Metropolis-Hastings, Gibbs y Diagnósticos, y con Inferencia variacional, que también usa gradientes pero con otra filosofía.

### B24-C33 — Diagnósticos R-hat y ESS

Responde a cuándo puedes confiar en una muestra obtenida con MCMC. Se corren varias cadenas desde puntos de partida distintos. R-hat compara la variación entre cadenas con la variación dentro de cada una. Si todas exploran la misma región, vale casi uno. ESS es el tamaño de muestra efectivo: cuántas muestras independientes equivalen a la cadena correlacionada.

El ejemplo breve: cuatro cadenas largas para la beta 9 y 5, con 1.500 pasos útiles cada una, dieron R-hat de 1,001. Dos cadenas cortas de 300 pasos con salto minúsculo, que partían de 0,05 y 0,95, dieron R-hat de 5,45: no se habían encontrado. En una cadena, la autocorrelación al primer retardo fue 0,70 y el ESS aproximado, unas 206 muestras de las 1.500.

Cuesta aceptar que un buen R-hat no prueba que el modelo sea correcto; solo que el cálculo convergió. Conecta con MCMC y los tres algoritmos, y con Calibración por simulación.

### B24-C34 — Inferencia variacional

Responde a cómo aproximar la posterior de forma más rápida que con muestreo, aunque menos exacta. En lugar de muestrear, se elige una familia sencilla, por ejemplo normales independientes, y se busca dentro de ella la distribución más parecida a la posterior, midiendo el parecido con una divergencia. Convierte la integración en optimización.

El ejemplo breve: para un modelo con millones de datos, MCMC puede tardar demasiado, y la variacional da una respuesta en una fracción del tiempo. A cambio, suele subestimar la incertidumbre, sobre todo cuando los parámetros están correlacionados, porque la familia sencilla no puede representar esa estructura.

Cuesta saber cuándo confiar en la aproximación. La clase recomienda comparar con MCMC en un caso pequeño antes de usarla en uno grande. Conecta con MCMC, con Hamiltonian Monte Carlo y con Diagnósticos, ya que estos no se aplican igual a un método determinista.

### B24-C35 — Factores de Bayes y límites

Responde a cómo cuantificar la evidencia a favor de un modelo frente a otro con un solo número. El factor de Bayes es el cociente de las evidencias de ambos modelos. Un valor mayor que uno favorece al primero. Es elegante, pero muy sensible a la prior.

El ejemplo breve: con setenta caras en cien lanzamientos y prior plana, el factor de Bayes a favor de θ desconocida frente a la moneda justa es 427. Con siete en diez era 0,78. Y con la beta 2 y 2 en lugar de la plana, el factor para siete en diez pasa de 0,78 a 0,95 en la comparación contra la moneda justa. Un cambio de prior que parece inocente mueve la cifra.

Cuesta usar las etiquetas verbales «débil» o «fuerte» sin convertirlas en dogma. La clase insiste en los límites: dependencia de la prior, imposibilidad con priors impropias y dificultad de cálculo. Conecta con Comparación de modelos, Integración numérica y LOO y WAIC.

### B24-C36 — LOO y WAIC

Responde a qué modelo predice mejor datos nuevos, sin necesidad de guardar datos aparte. LOO es validación cruzada dejando uno fuera: se evalúa cada observación con un modelo ajustado sin ella. WAIC es una aproximación analítica de lo mismo. Ambos suman la capacidad predictiva punto a punto y penalizan modelos que se ajustan de más.

El ejemplo breve: dos modelos de conteos, uno Poisson y otro binomial negativo. Si el segundo obtiene mejor puntuación y la diferencia es varias veces mayor que su error típico, se prefiere. Si la diferencia es del tamaño del error, no hay razón para decidir.

Cuesta leer los avisos: algunos puntos pueden ser muy influyentes y hacer poco fiable la aproximación. Conecta con Comparación de modelos, con Factores de Bayes, con Posterior predictiva y con Calibración, porque cada una responde a una pregunta distinta.

### B24-C37 — Calibración por simulación

Responde a si el método de inferencia hace lo que dice. El procedimiento es simular un parámetro desde la prior, simular datos con él, hacer la inferencia y ver si el verdadero valor cae dentro del intervalo creíble tantas veces como se prometió. Si el método es correcto, la cobertura coincide con el nivel nominal.

El ejemplo breve: con prior beta 2 y 2, diez lanzamientos y un intervalo creíble central del 90 %, la cobertura medida en 5.000 simulaciones fue 0,894. Muy cerca. Si los parámetros verdaderos se generan con una prior distinta, beta 5 y 1, la cobertura cae a 0,720. La calibración se cumple en promedio solo si el mundo se parece a la prior.

Cuesta distinguir entre detectar errores de código y detectar un mal modelo del mundo. La clase aborda la primera, y deja claro que la segunda exige chequeos con datos reales. Conecta con Intervalos creíbles, con Diagnósticos y con Chequeos predictivos.

### B24-C38 — Sensibilidad y robustez a priors

Responde a cómo comunicar una conclusión que depende de la prior. Cierra el bloque ampliando la sensibilidad del núcleo: se define un conjunto de priors razonables, se calcula la conclusión bajo cada una y se informa del rango. También se estudian priors más resistentes a datos extremos, de colas más pesadas.

El ejemplo breve: la probabilidad posterior de que θ supere 0,5 bajo la beta 2 y 2 es 0,867. Con la beta 20 y 20 baja a 0,716 y con la plana sube a 0,887. Un informe honrado diría «entre tales y cuales valores, según la prior», no una cifra única.

Cuesta aceptar que la conclusión honrada a veces es «depende». Pero esa respuesta, con su rango, vale más que una falsa seguridad. Conecta con Sensibilidad, Priors, Comparación de modelos y Calibración. Es la clase donde todo el bloque se pone a prueba a la vez.

## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las veintiocho clases. Si las entiendes bien, cada clase nueva es una variación sobre ellas. Las presentamos en el orden en que conviene aprenderlas.

### El teorema de Bayes para un parámetro

Empecemos por lo ya conocido. Del bloque de probabilidad condicional sabes que la probabilidad de A dado B se calcula a partir de la de B dado A. Ahora cambia las letras. Sea θ el parámetro desconocido, por ejemplo la probabilidad de cara de una moneda, y sea y el dato observado, por ejemplo siete caras en diez lanzamientos. El teorema dice que p(θ | y) es proporcional a p(y | θ) multiplicado por p(θ).

En palabras: la posterior es proporcional a la verosimilitud por la prior. Cada símbolo tiene un papel. p(θ) es lo que creías antes. p(y | θ) es lo que el modelo dice de los datos si θ fuera cierto. p(θ | y) es lo que crees después. El «proporcional» esconde una constante, la probabilidad total de los datos, que solo sirve para que el área final valga uno.

Una analogía: es como repartir una herencia. La prior reparte puntos de partida, la verosimilitud multiplica el reparto de cada heredero según lo bien que encaja con lo observado, y al final se reescala para que todo sume cien. El límite de la analogía es que aquí hay infinitos herederos, uno por cada valor posible de θ, y el reparto es una curva, no una lista.

### Probabilidad como grado de creencia

La inferencia bayesiana usa la probabilidad en un sentido más amplio que el de la frecuencia. Dice «hay un 87 % de probabilidad de que la moneda favorezca la cara» aunque la moneda sea una sola y no pueda repetirse ese universo. La probabilidad aquí mide cuánta plausibilidad se asigna a una afirmación, dada la información disponible.

Esto no hace que la probabilidad sea caprichosa. Las reglas de cálculo son exactamente las mismas del bloque de probabilidad. Lo que cambia es a qué cosas se permite asignar probabilidades: también a parámetros, a hipótesis y a datos todavía no vistos. Hay quien prefiere reservar la palabra «probabilidad» para frecuencias a largo plazo. Es una discusión de interpretación, y el bloque la trata como tal, no como una disputa que haya que ganar.

### La prior como información, no como capricho

Escribir una prior suele despertar la sospecha de subjetividad. Conviene responder con calma. Primero, toda inferencia usa supuestos: la elección de un modelo normal, de independencia entre observaciones o de un cierto estimador ya son decisiones. La prior solo hace visible una de ellas. Segundo, una prior se puede probar: se simulan datos desde ella y se mira si son plausibles. Tercero, se puede variar y comprobar cuánto cambia la conclusión.

Una buena práctica es describir la prior con palabras y con un argumento. Por ejemplo: «una proporción entre 0 y 1, sin preferencia fuerte por ningún valor, porque no hay información previa». O: «una media centrada en el valor de un estudio anterior, con una dispersión que refleja que las poblaciones difieren». Si no puedes explicar una prior en una frase, probablemente no la entiendes todavía.

### La verosimilitud: datos fijos, parámetro variable

La verosimilitud confunde porque usa la misma fórmula que la probabilidad de los datos. La diferencia está en qué se considera fijo. En la probabilidad, el parámetro está fijo y se pregunta por los datos posibles. En la verosimilitud, los datos están fijos, ya ocurrieron, y se pregunta qué valores del parámetro los hacen más esperables.

Un ejemplo con siete caras en diez lanzamientos. Si θ = 0,7, la probabilidad exacta de obtener siete caras es 0,267. Si θ = 0,5, es 0,117. Si θ = 0,2, es 0,001. Esos tres números no forman una distribución de θ, porque no suman uno. Solo dicen que, entre esos tres candidatos, 0,7 explica mejor lo observado. Para obtener una distribución sobre θ hace falta multiplicar por la prior y normalizar.

### Conjugación: el atajo exacto

Cuando prior y verosimilitud son conjugadas, la actualización es aritmética de colegio. En el caso beta-binomial, la prior beta de parámetros a y b se convierte en beta de a + k y b + n − k, donde n es el número de intentos y k el de éxitos. Los parámetros a y b se leen como éxitos y fracasos «imaginarios» previos. Así, la beta 2 y 2 es como haber visto ya dos éxitos y dos fracasos.

En el caso gamma-Poisson, una prior gamma con forma a y tasa r pasa a forma a más la suma de los conteos y tasa r más el número de intervalos. En el caso normal-normal con varianza conocida, se suman precisiones. En los tres, la idea es la misma: la prior aporta una cantidad de información, los datos aportan otra, y la posterior es la suma. Cuando esa suma ya no es posible, entra el cálculo aproximado.

### Integrales, cuadrículas y por qué hace falta MCMC

Normalizar la posterior exige una integral sobre todos los valores del parámetro. Con un parámetro se resuelve con una cuadrícula fina. Con dos, con una cuadrícula en dos dimensiones, mucho mayor. Con diez parámetros, una cuadrícula de cien puntos por eje tendría diez elevado a veinte puntos, un número fuera de toda posibilidad práctica. A esto se le llama la maldición de la dimensionalidad.

MCMC elude el problema porque nunca calcula la integral. En lugar de eso, camina por la región donde la posterior es alta, y visita cada zona en proporción a su plausibilidad. El truco clave de Metropolis-Hastings es que solo usa cocientes de la posterior entre dos puntos, y en un cociente la constante desconocida desaparece. Por eso funciona con la posterior sin normalizar, es decir, con prior por verosimilitud.

### Resumir la posterior: media, intervalos y probabilidades

Una posterior es una curva, y las curvas hay que resumirlas. Se usa una medida de centro, como la media o la mediana. Se usa un intervalo creíble para la incertidumbre. Y se usan probabilidades de afirmaciones concretas, como «θ es mayor que 0,5». Esta última forma es la más directa y la más útil para decidir cosas.

Un intervalo creíble central deja la misma probabilidad en cada cola, 2,5 % a cada lado para el del 95 %. Uno de mayor densidad reúne los valores más plausibles y es el más corto posible. En posteriores simétricas coinciden. En asimétricas, no. Sea cual sea el que uses, di cuál es y a qué nivel, y no lo leas como si fuera una propiedad del mundo.

### Predecir: la posterior predictiva

El objetivo final de muchos análisis no es el parámetro, sino lo que vendrá. La posterior predictiva responde a eso: promedia las predicciones sobre todos los valores plausibles de θ. Es más ancha que la predicción con un θ fijo, porque incluye la incertidumbre del parámetro además de la variabilidad natural de los datos.

Se puede obtener de dos maneras. En modelos conjugados hay fórmula exacta, como la beta-binomial para los lanzamientos futuros. En general se simula: se extrae un θ de la posterior, se genera un dato con él, y se repite. Esa simulación es también la herramienta de los chequeos del modelo, de modo que merece entenderse bien una vez.

### Criticar el modelo antes de creerlo

Un modelo bayesiano nunca avisa de que está mal. Siempre produce una posterior. La protección es una serie de chequeos. El previo pregunta si la prior genera datos creíbles. El posterior pregunta si el modelo ajustado reproduce rasgos importantes de los datos reales. La calibración por simulación pregunta si el método de inferencia cumple lo que promete. La sensibilidad pregunta cuánto cambia la conclusión si cambian los supuestos razonables.

Ninguno de estos chequeos prueba que el modelo sea verdadero. Todos pueden hallar que es inadecuado. Es la misma lógica de un detector de humo: no demuestra que no haya fuego, pero cuando suena, importa. Aprender a diseñar chequeos útiles y a leerlos sin exagerar es uno de los objetivos del bloque.

### Comparar modelos: evidencia y predicción

Hay dos filosofías para comparar modelos. La primera mira la evidencia, es decir, la probabilidad que cada modelo asigna a los datos observados al promediar sobre su prior. De ahí salen los factores de Bayes. La segunda mira la capacidad predictiva sobre datos nuevos, estimada con LOO o con WAIC. Las dos preguntas son distintas y pueden dar respuestas distintas.

La evidencia es muy sensible a la prior, y eso es parte de su significado: premia a los modelos cuyas priors apuntaron bien. La capacidad predictiva es más estable frente a priors vagas, y por eso se usa más en modelos grandes. Conviene conocer las dos, saber cuál responde a qué y no declarar ganador a un modelo por una diferencia pequeña respecto de su incertidumbre.

## Ejemplos guiados

Los números de estos ejemplos se calcularon con código antes de escribirlos. Sigue cada paso con lápiz y papel, y compara después con el resultado. Todos los datos son ficticios.

### Ejemplo 1: la moneda con prior beta 2 y 2

Un amigo lanza una moneda diez veces y obtiene siete caras. Quieres estimar θ, la probabilidad de cara. Eliges una prior beta de parámetros 2 y 2: una campana suave centrada en 0,5, con media 0,5 y desviación típica 0,224.

Paso 1. La verosimilitud es proporcional a θ⁷(1 − θ)³. Paso 2. La prior es proporcional a θ¹(1 − θ)¹. Paso 3. El producto es proporcional a θ⁸(1 − θ)⁴, que reconoces como el núcleo de una beta 9 y 5. Por la regla de la conjugación, 2 + 7 = 9 y 2 + 3 = 5.

La media posterior es 9/14 = 0,6429. La desviación típica es 0,1237. El intervalo creíble central del 95 % va de 0,386 a 0,861. Y la probabilidad de que θ supere 0,5 es de 0,867. Con prior plana, la posterior es una beta 8 y 4, con media 0,667 e intervalo de 0,390 a 0,891. Las dos priors dan conclusiones parecidas, y eso es buena señal.

```python
import math
def lb(a, b):
    return math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
def pdf(x, a, b):
    return math.exp((a-1)*math.log(x) + (b-1)*math.log(1-x) - lb(a, b))
n = 200000
cdf, out = 0.0, {}
for i in range(n):
    x = (i + 0.5) / n
    cdf += pdf(x, 9, 5) / n
    for p in (0.025, 0.975):
        if p not in out and cdf >= p:
            out[p] = x
print(9/14, out)
```

### Ejemplo 2: predecir cinco lanzamientos más

Con la posterior beta 9 y 5 del ejemplo anterior, ¿qué esperas de cinco lanzamientos nuevos? La probabilidad de obtener k caras es la combinatoria de cinco sobre k, multiplicada por B(9 + k, 5 + 5 − k) y dividida por B(9, 5), donde B es la función beta, que mide el área de las curvas beta sin normalizar.

Los resultados, de 0 a 5 caras, son 0,015, 0,074, 0,184, 0,289, 0,289 y 0,150. Suman uno. La media esperada es 3,21 caras. La probabilidad de cinco caras, 0,150, se obtiene también como una fracción exacta: 143 entre 952.

Compara con una predicción ingenua que fija θ en 0,643. Daría 0,643 elevado a cinco, es decir, 0,111 de probabilidad de cinco caras. La predictiva bayesiana da más peso a los extremos porque reconoce que θ podría ser mayor o menor. Ese ensanchamiento es la forma de incorporar honestamente lo que no se sabe.

```python
import math
from fractions import Fraction
def lb(a, b):
    return math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
pred = [math.comb(5, k) * math.exp(lb(9+k, 10-k) - lb(9, 5)) for k in range(6)]
print([round(p, 3) for p in pred], round(sum(pred), 6))
print(Fraction(9*10*11*12*13, 14*15*16*17*18))
```

### Ejemplo 3: llamadas por intervalo, con gamma-Poisson

Un servicio ficticio cuenta las llamadas recibidas en cuatro intervalos iguales: 2, 5, 3 y 6. Quieres estimar la tasa media λ de llamadas por intervalo. Eliges una prior gamma de forma 3 y tasa 1, cuya media es 3.

La regla de conjugación suma los conteos a la forma y el número de intervalos a la tasa. La forma queda en 3 + 16 = 19 y la tasa en 1 + 4 = 5. La posterior es una gamma 19 y 5, con media 19/5 = 3,8 y desviación típica √19/5 = 0,872. La media muestral sola sería 4. La prior, con peso de un intervalo imaginario, tira un poco hacia abajo.

Predicción: la probabilidad de no recibir llamadas en un intervalo futuro es 0,031, la de recibir exactamente 3 es 0,193, y la de recibir 10 o más es 0,012. Esa predictiva es una binomial negativa, más ancha que una Poisson con λ fijo en 3,8, porque incluye la incertidumbre de λ.

```python
import math
a, r = 19, 5
p = [math.comb(k + a - 1, k) * (r/(r+1))**a * (1/(r+1))**k for k in range(60)]
print(a/r, math.sqrt(a)/r, round(p[0], 4), round(p[3], 4), round(1 - sum(p[:10]), 4))
```

### Ejemplo 4: una media con prior normal

Una prueba ficticia tiene una prior normal para la media poblacional, con media 100 y desviación típica 15. Se miden nueve personas, con media muestral 108 y desviación típica conocida de los datos 12. Quieres la posterior de la media.

La precisión es el inverso de la varianza. La precisión de la prior es 1/225 = 0,00444. La de los datos es nueve entre 144, es decir, 0,0625. La suma, 0,06694, es la precisión posterior, y la raíz de su inverso da una desviación típica posterior de 3,865. La media posterior es el promedio ponderado: (100 × 0,00444 + 108 × 0,0625) / 0,06694 = 107,47.

Los datos aportan el 93,4 % del peso y la prior el 6,6 %. El intervalo creíble del 95 % va de 99,89 a 115,04. Para un dato individual nuevo, la desviación típica predictiva no es 12, sino √(3,865² + 12²) = 12,61, porque se suman las dos incertidumbres.

```python
import math
m0, t0, s, n, xb = 100, 15, 12, 9, 108
prec = 1/t0**2 + n/s**2
mu = (m0/t0**2 + n*xb/s**2) / prec
sd = prec**-0.5
print(round(mu, 2), round(sd, 3), round(mu-1.96*sd, 2), round(mu+1.96*sd, 2))
print(round(math.sqrt(sd**2 + s**2), 2))
```

### Ejemplo 5: un paseo de Metropolis para la misma moneda

Para ver cómo funciona MCMC, usamos la posterior beta 9 y 5, que sí conocemos. Así comprobamos que el método acierta. Se parte de θ = 0,5. En cada paso se propone un valor nuevo sumando un número normal de desviación 0,15. Si el valor cae fuera de 0 y 1, se rechaza. Si no, se compara el núcleo θ⁸(1 − θ)⁴ en el valor nuevo y en el actual. Se acepta siempre si el nuevo es mayor, y con probabilidad igual al cociente si es menor.

Con 20.000 pasos, semilla 1 y 2.000 descartados como calentamiento, la tasa de aceptación fue de 0,665. La media de la muestra fue 0,644 y la desviación 0,124, frente a los valores exactos 0,643 y 0,124. El intervalo por cuantiles dio 0,380 a 0,859, frente al exacto de 0,386 a 0,861. Pequeñas diferencias que se reducen al alargar la cadena.

Ahora los diagnósticos. Con cuatro cadenas desde puntos de partida muy distintos (0,05, 0,95, 0,5 y 0,2), 2.000 pasos cada una y 500 de calentamiento, el R-hat fue 1,001. Con dos cadenas cortas de 300 pasos, salto de 0,01 y puntos de partida 0,05 y 0,95, el R-hat fue 5,45 y las medias, 0,28 y 0,85. Ahí la señal de alarma es clara.

```python
import math, random
def logpost(t):
    return -1e18 if t <= 0 or t >= 1 else 8*math.log(t) + 4*math.log(1-t)
random.seed(1)
t, acc, ch = 0.5, 0, []
for i in range(20000):
    p = t + random.gauss(0, 0.15)
    if math.log(random.random()) < logpost(p) - logpost(t):
        t, acc = p, acc + 1
    ch.append(t)
c = ch[2000:]
m = sum(c) / len(c)
sd = math.sqrt(sum((x-m)**2 for x in c) / len(c))
print(acc/20000, round(m, 3), round(sd, 3))
```

### Ejemplo 6: contracción de grupos y sensibilidad a la prior

Primero la contracción. Supón que la media general de un conjunto de grupos es 50, que la dispersión entre grupos es 5 y que dentro de cada grupo los datos tienen desviación 10. Tres grupos tienen todos media muestral 60, pero con 4, 25 y 100 personas. El peso que recibe cada media muestral es la precisión de los datos entre la suma de precisiones, y la estimación contraída es 50 más ese peso por la diferencia.

Con 4 personas el peso es 0,5 y la estimación contraída es 55. Con 25, el peso es 0,862 y queda en 58,62. Con 100, el peso es 0,962 y queda en 59,62. Los grupos con menos datos se acercan más a la media general. Esto es el pooling parcial: una forma de «tomar prestada fuerza» de los demás grupos sin ignorar los datos propios.

Ahora la sensibilidad con la moneda de siete caras en diez lanzamientos. Con la beta 0,5 y 0,5, la media posterior es 0,682. Con la plana, 0,667. Con la beta 2 y 2, 0,643. Con la beta 20 y 20, 0,540. Con la beta 1 y 9, 0,400. Cuanto más fuerte y alejada es la prior, más se aleja la posterior de lo que dicen los datos solos. Una conclusión que dependa tanto de la prior merece decirse con su rango.

Por último, la comparación de modelos. Si un modelo dice que θ es exactamente 0,5 y otro que es desconocida con prior plana, la evidencia con siete caras en diez lanzamientos es 0,117 y 0,091, y el factor de Bayes del segundo frente al primero es 0,78. Con setenta caras en cien lanzamientos pasa a ser 427, y con prior beta 2 y 2 el de siete en diez sube a 0,95. Una prior distinta, un factor distinto.

```python
shrink = lambda n, x, mu=50, sig=10, tau=5: (lambda w: (round(w, 3), round(mu + w*(x-mu), 2)))((n/sig**2) / (n/sig**2 + 1/tau**2))
print([shrink(n, 60) for n in (4, 25, 100)])
import math
m0 = math.comb(10, 7) * 0.5**10
m1 = 1 / 11
print(round(m0, 4), round(m1, 4), round(m1/m0, 3))
```

### Ejemplo 7: ¿es fiable mi intervalo? Calibración por simulación

Quieres saber si el método beta-binomial con prior beta 2 y 2 produce intervalos creíbles del 90 % que realmente funcionan. El procedimiento tiene cuatro pasos. Primero, simula θ desde la beta 2 y 2. Segundo, simula diez lanzamientos con ese θ. Tercero, calcula el intervalo creíble central del 90 % de la posterior. Cuarto, anota si el θ verdadero cayó dentro.

Con 5.000 repeticiones, el θ verdadero quedó dentro en el 89,4 % de los casos, muy cerca del 90 % prometido. Eso confirma que el cálculo está bien hecho. Ahora cambia una sola cosa: genera θ desde una beta 5 y 1, que favorece valores altos, pero sigue usando la prior beta 2 y 2 al analizar. La cobertura baja al 72,0 %.

La lección tiene dos mitades. La primera: la calibración detecta errores de implementación y confirma que el método es coherente en su propio mundo. La segunda: si el mundo real no se parece a la prior, las garantías en promedio se pierden. Por eso la calibración se complementa con chequeos predictivos con datos reales.

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten. Reconocerlos con antelación es la mejor vacuna.

El primero es leer la verosimilitud como una probabilidad del parámetro. No lo es: sus valores, recorriendo θ, no suman uno. Solo al multiplicar por la prior y normalizar aparece una distribución sobre θ.

El segundo es creer que una prior plana es «sin información» y por tanto neutral. Una distribución plana sobre θ no es plana sobre el cuadrado de θ ni sobre su logaritmo. Toda prior dice algo, y la plana también. Lo honesto es describir lo que afirma.

El tercero es leer un intervalo creíble como si fuera un intervalo de confianza, o al revés. El creíble dice «con 95 % de probabilidad, dado el modelo y los datos, θ está aquí». El de confianza habla de lo que pasaría al repetir el muestreo. Responden preguntas distintas y no son intercambiables en la lectura.

El cuarto es olvidar la dependencia de la prior cuando hay pocos datos. Con diez lanzamientos, la prior cuenta mucho. Con diez mil, casi nada. Quien presenta una conclusión con pocos datos sin mostrar sensibilidad está pidiendo una confianza que no ha ganado.

El quinto es declarar convergido un MCMC por mirar una sola cadena. Una cadena puede parecer estable mientras explora solo una parte de la posterior. Hay que correr varias, desde puntos distintos, y mirar R-hat y ESS.

El sexto es creer que un R-hat cercano a uno prueba que el modelo es bueno. Solo prueba que el cálculo convergió al resultado del modelo. Un modelo malo converge igual de bien a una posterior inútil.

El séptimo es olvidar el calentamiento. Los primeros pasos de la cadena dependen del punto de partida y no representan la posterior. Se descartan, y el criterio para decidir cuánto se descarta debe ser razonable y explicado.

El octavo es usar una prior impropia sin comprobar que la posterior es propia. El algoritmo seguirá devolviendo números aunque no haya distribución detrás. Es un fallo silencioso.

El noveno es confundir la predictiva con la posterior. La posterior habla del parámetro. La predictiva habla de datos futuros e incluye dos fuentes de incertidumbre. Predecir con el parámetro fijo en su media subestima el rango de lo posible.

El décimo es creer que el factor de Bayes es un juez objetivo. Depende de la prior y, con priors impropias, ni siquiera está definido. Las etiquetas verbales son convenciones, no leyes.

El undécimo es comparar modelos por una diferencia de LOO o WAIC menor que su propio error típico. Si la diferencia es del tamaño de su incertidumbre, no hay razón para preferir uno.

El duodécimo es usar los mismos datos para elegir la prior, ajustar y evaluar sin avisarlo. Cuenta como información dos veces. Si la prior se ajusta mirando los datos, hay que decirlo y entenderlo como una aproximación a un modelo jerárquico.

Y un malentendido general: pensar que ser bayesiano consiste en poner priors subjetivas y ya. En la práctica, lo difícil es el oficio completo: plantear, comprobar, calcular, diagnosticar, criticar y comunicar. La prior es solo una de las seis cajas del ciclo.

## Glosario bilingüe

- **Prior / prior distribution**: distribución que describe lo que se sabe del parámetro antes de ver los datos.
- **Verosimilitud / likelihood**: función del parámetro que dice cuán esperables son los datos observados para cada valor.
- **Posterior / posterior distribution**: distribución del parámetro después de ver los datos.
- **Teorema de Bayes / Bayes' theorem**: regla que obtiene la posterior a partir de la prior y la verosimilitud.
- **Constante de normalización / normalizing constant**: número que hace que el área de la posterior valga uno.
- **Conjugación / conjugacy**: propiedad por la cual la posterior pertenece a la misma familia que la prior.
- **Distribución beta / beta distribution**: familia de distribuciones sobre el intervalo entre 0 y 1, usada para proporciones.
- **Beta-binomial / beta-binomial model**: modelo que combina una prior beta con datos binomiales.
- **Gamma-Poisson / gamma-Poisson model**: modelo que combina una prior gamma con conteos de Poisson.
- **Predictiva / predictive distribution**: distribución de datos futuros que incorpora la incertidumbre del parámetro.
- **Intervalo creíble / credible interval**: rango con una probabilidad dada de contener al parámetro según la posterior.
- **Intervalo de mayor densidad / highest density interval**: el intervalo más corto que reúne una probabilidad dada.
- **MCMC / Markov chain Monte Carlo**: familia de métodos que muestrean la posterior con una cadena de Markov.
- **Metropolis-Hastings / Metropolis-Hastings algorithm**: algoritmo de propuesta y aceptación que muestrea una posterior.
- **Muestreo de Gibbs / Gibbs sampling**: algoritmo que actualiza cada parámetro desde su distribución condicional.
- **Monte Carlo hamiltoniano / Hamiltonian Monte Carlo**: algoritmo que usa el gradiente de la log-posterior para dar pasos largos.
- **Calentamiento / burn-in or warm-up**: tramo inicial de la cadena que se descarta.
- **R-hat / R-hat**: diagnóstico que compara la variación entre cadenas con la de dentro de cada una.
- **Tamaño de muestra efectivo / effective sample size (ESS)**: número de muestras independientes equivalentes a una cadena correlacionada.
- **Inferencia variacional / variational inference**: aproximación de la posterior optimizando dentro de una familia sencilla.
- **Factor de Bayes / Bayes factor**: cociente de las evidencias de dos modelos.
- **Evidencia / marginal likelihood**: probabilidad de los datos bajo un modelo, promediada sobre su prior.
- **LOO / leave-one-out cross-validation**: validación cruzada dejando una observación fuera cada vez.
- **WAIC / widely applicable information criterion**: criterio de información que aproxima la capacidad predictiva.
- **Pooling parcial / partial pooling**: compromiso entre estimar cada grupo por separado y juntarlos todos.
- **Modelo jerárquico / hierarchical model**: modelo en el que los parámetros de los grupos comparten una prior aprendida de los datos.
- **Contracción / shrinkage**: acercamiento de una estimación a la media general.
- **Chequeo predictivo / predictive check**: comparación de datos simulados por el modelo con datos reales o razonables.
- **Cobertura / coverage**: proporción de veces que un intervalo contiene al valor verdadero.
- **Prior impropia / improper prior**: «distribución» cuya área total no es finita.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás plantear un problema de inferencia como un modelo con prior y verosimilitud, explicar con palabras qué dice cada pieza y justificar la elección de una prior con un argumento y con una simulación previa. Podrás calcular a mano la posterior de un modelo beta-binomial, gamma-Poisson o normal-normal, y comprobar el resultado con un programa corto.

Podrás resumir una posterior con una media, un intervalo creíble y la probabilidad de una afirmación concreta, y distinguir un intervalo creíble de uno de confianza. Podrás construir y leer una distribución predictiva, y usarla para predecir y para criticar.

Podrás explicar por qué hace falta MCMC, describir cómo funciona un algoritmo de Metropolis-Hastings, un muestreo de Gibbs y la idea del Monte Carlo hamiltoniano, y leer R-hat y ESS sin sobrevalorarlos. Podrás nombrar las ventajas y los límites de la inferencia variacional.

Podrás comparar modelos con factores de Bayes y con LOO o WAIC, sabiendo qué pregunta responde cada uno y cuáles son sus límites. Y, por encima de todo, podrás poner a prueba un análisis: probar la sensibilidad a la prior, hacer chequeos previos y posteriores y calibrar el método por simulación, para comunicar conclusiones con su rango y sus condiciones.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con tres piezas: la prior, la verosimilitud y la posterior. Las tres juntas forman el teorema de Bayes aplicado a un parámetro. Con ellas se puede ya describir cualquier problema, aunque todavía no resolverlo.

Para resolverlo hay primero un camino cómodo: la conjugación. Los modelos beta-binomial, gamma-Poisson y normal-normal muestran tres veces el mismo patrón y dan la intuición de que la posterior reúne la información previa y la de los datos. De esa posterior se extraen resúmenes: intervalos creíbles y predicciones.

Pero los modelos reales no suelen ser conjugados, y por eso aparece la integración numérica y, de inmediato, MCMC. Metropolis-Hastings enseña la idea, Gibbs la especializa para condicionales sencillas y Hamiltonian Monte Carlo usa pendientes para explorar con eficiencia. Como todo muestreo puede fallar, llegan los diagnósticos R-hat y ESS. Y como a veces el muestreo es demasiado lento, la inferencia variacional ofrece una aproximación rápida a costa de exactitud.

Cuando ya se sabe calcular, el foco pasa a la crítica. Priors informativas, débiles e impropias enseñan a elegir con cuidado. Los chequeos predictivos previos y posteriores confrontan el modelo con los datos. La sensibilidad y la robustez a priors miden cuánto depende de la conclusión de un supuesto. Los factores de Bayes y LOO o WAIC permiten comparar modelos. Y la calibración por simulación comprueba que el método cumple sus promesas.

Los modelos jerárquicos son el punto de encuentro de todo lo anterior: usan priors que se aprenden, pocas veces tienen fórmula exacta, necesitan MCMC y diagnóstico, y requieren chequeos para comprobar que la estructura elegida es sensata. Si miras el mapa del principio, verás que casi cada clase de la segunda fase afina una pieza de la primera. Es deliberado: cada idea vuelve dos veces, la primera para entenderla y la segunda para usarla con rigor.

## Debates abiertos y límites

La inferencia bayesiana tiene zonas donde no hay una única respuesta correcta. Conviene saberlo para no convertir una preferencia en un dogma.

El primer debate es el de la prior. Hay posturas distintas sobre cuánto debe informar. Unas defienden priors débiles que «dejen hablar a los datos». Otras defienden priors con información sustantiva siempre que se pueda justificar. Y otras proponen priors por defecto, probadas en muchas situaciones. No hay ganador universal. Lo que sí hay es una práctica compartida: declarar la prior, comprobar que genera datos razonables y mostrar la sensibilidad.

El segundo debate es el de los factores de Bayes frente a la capacidad predictiva. Los primeros son coherentes con la teoría de la probabilidad pero dependen mucho de la prior. Los segundos evalúan el rendimiento predictivo y son más estables, pero responden a otra pregunta. Los dos tienen defensores competentes, y muchos análisis usan ambos con cautela.

El tercero es la relación con la estadística frecuentista. Hay quien las presenta como rivales y quien las ve como herramientas complementarias. En muchos casos sencillos, con priors débiles, los intervalos creíbles y los de confianza casi coinciden numéricamente, aunque su interpretación sea distinta. Este programa adopta una postura práctica: conocer ambas y elegir según la pregunta.

Hay también límites que no dependen de opiniones. Primero, toda posterior es condicional al modelo: si el modelo es inadecuado, la posterior lo es también, por muy bien calculada que esté. Segundo, el cálculo aproximado puede fallar de forma silenciosa si no se diagnostica. Tercero, los resultados con pocos datos dependen mucho de la prior, y decirlo es parte de comunicar bien.

Por último, una advertencia general. Los ejemplos de monedas, llamadas, pruebas y grupos son ejercicios ficticios de modelado. No son consejos de decisión, de inversión ni diagnósticos de ninguna clase. La inteligencia artificial y la computación cuántica no predicen sorteos genuinamente aleatorios, y ninguna posterior cambia eso: describe incertidumbre, no la elimina. Cualquier norma, cifra o práctica concreta de un campo depende de la jurisdicción, de la fecha y del texto vigente, de modo que debe consultarse en su fuente primaria cuando importe.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes clases aunque el título te suene conocido. Las de la segunda fase dan por sabidas las de la primera. Una buena rutina por clase tiene cinco pasos.

Primero, lee la pregunta de la clase y anota qué crees saber ya. Segundo, lee la explicación sin código, intentando seguir la idea. Tercero, resuelve a mano el ejemplo antes de mirar la solución, aunque sea con números pequeños. Cuarto, ejecuta el código y compara, modificando un número cada vez para ver qué pasa. Quinto, haz la autoevaluación y vuelve a la explicación solo para lo que fallaste.

Un hábito especialmente útil en este bloque es dibujar. Antes de calcular, esboza la prior, la verosimilitud y la posterior en una hoja. Si tu dibujo dice que la posterior debe quedar entre las dos y más estrecha, y el cálculo da otra cosa, hay un error. Dibujar es el equivalente, aquí, de estimar antes de calcular.

Otro hábito es cambiar la prior a propósito. Cada vez que termines un ejemplo, repítelo con otra prior y escribe en una línea qué cambió y qué no. En poco tiempo tendrás una intuición fina sobre cuándo la prior importa y cuándo no.

Reparte el esfuerzo con sentido. Las diez primeras clases merecen tiempo de comprensión: son el vocabulario del resto. De las dieciocho siguientes, las de muestreo conviene estudiarlas con un programa abierto, porque se entienden mejor viéndolas moverse. Si una clase se te resiste, no insistas más de una sesión larga: avanza y regresa con la perspectiva que da la siguiente.

Mantén un cuaderno de errores donde anotes cada fallo, su causa y cómo detectarlo. Y usa la técnica de explicarlo en voz alta: si no puedes contar con tus palabras qué es la posterior de la moneda y por qué es más estrecha que la prior, falta entender algo. Es preferible practicar un poco cada día que mucho el fin de semana.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintiocho clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los ejemplos guiados de este documento y justificar cada paso.

Como prueba final, intenta lo siguiente sin mirar. Plantea la posterior de una moneda con una prior de tu elección y datos inventados, calcula media e intervalo creíble, y describe en una frase qué significa cada uno. Predice los próximos intentos. Cambia la prior y explica la diferencia. Describe cómo comprobarías, con un chequeo predictivo, que el modelo es razonable. Explica con tus palabras por qué se necesita MCMC y qué te diría un R-hat cercano a uno y qué no te diría. Si lo logras con calma y con comprobación, estás listo para pasar a la regresión y la causalidad.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: ninguna de las veintiocho está desarrollada todavía, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A. y Rubin, D. B., *Bayesian Data Analysis*, manual de referencia en inferencia bayesiana aplicada. Consulta en línea no verificada de la edición vigente.
- McElreath, R., *Statistical Rethinking*, introducción pedagógica a la modelación bayesiana. Consulta en línea no verificada de la edición vigente.
- Kruschke, J. K., *Doing Bayesian Data Analysis*, introducción práctica con ejemplos. Consulta en línea no verificada.
- Metropolis, N., Rosenbluth, A., Rosenbluth, M., Teller, A. y Teller, E. (1953), artículo original del algoritmo de Metropolis, y Hastings, W. K. (1970), su generalización. Consulta en línea no verificada.
- Hoffman, M. D. y Gelman, A., «The No-U-Turn Sampler», sobre el muestreo hamiltoniano adaptativo. Consulta en línea no verificada.
- Vehtari, A., Gelman, A. y Gabry, J., «Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC». Consulta en línea no verificada.
- Gelman, A. et al., «Bayesian Workflow», texto sobre el ciclo de trabajo bayesiano. Consulta en línea no verificada.
- Kass, R. E. y Raftery, A. E., «Bayes Factors», artículo clásico sobre factores de Bayes. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B23 Inferencia frecuentista](../B23/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B25 Regresión y causalidad →](../B25/README.md)**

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
