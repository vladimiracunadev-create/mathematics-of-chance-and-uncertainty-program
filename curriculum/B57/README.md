<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 57 — Modelos deportivos

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1069 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1069-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B56 Deportes: datos](../B56/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B58 Eventos en vivo →](../B58/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 57 — Modelos deportivos](../../assets/diagramas/bloques/B57.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Un partido de fútbol, de baloncesto o de tenis termina con un resultado. Antes de que termine, lo único que existe es incertidumbre. Este bloque enseña a poner números a esa incertidumbre de forma honesta: a decir «este equipo tiene un 46 % de ganar» y, sobre todo, a comprobar después si ese 46 % significaba algo.

Conviene aclarar de entrada lo que este bloque no es. No es una guía para apostar ni una promesa de ganar dinero. Es un estudio de modelos de pronóstico, que es una de las aplicaciones más claras de la probabilidad y la estadística. El deporte es un laboratorio estupendo porque produce muchos resultados, se registran con cuidado y el futuro llega pronto para contrastar lo que dijimos. Todos los datos de los ejemplos son ficticios o están construidos para enseñar.

La idea que recorre las veintisiete clases es sencilla de enunciar: un modelo deportivo es una máquina que convierte datos del pasado en una distribución de probabilidad sobre el futuro. Eso obliga a separar tres tareas que mucha gente mezcla. La primera es la distribución: ¿qué forma tiene la incertidumbre? Aquí aparecen los goles como conteos, la distribución de Poisson y sus variantes. La segunda es la fuerza: ¿cuánto vale cada equipo y cómo cambia con el tiempo? Aquí entran los ratings de tipo Elo y Glicko, la regresión y los modelos jerárquicos. La tercera es la evaluación: ¿cómo sabemos que el modelo es bueno? Aquí viven la calibración, las reglas de puntuación y la validación fuera de muestra.

La justificación oficial del bloque lo resume bien: los modelos deportivos necesitan separar distribución, evaluación y calibración fuera de muestra. Dicho en cristiano, no basta con que un modelo «acierte mucho». Hay que saber qué probabilidades dio, si esas probabilidades eran sensatas y si el método de comprobación no hizo trampa.

El bloque cubre dos grandes bandos. En el núcleo conceptual (diez clases) se presentan los modelos clásicos: Poisson, Dixon-Coles, Elo, Glicko, la regresión, los modelos jerárquicos, las series temporales, las lesiones como fuente de incertidumbre, la calibración y el pronóstico fuera de muestra. En la profundización (diecisiete clases) se afina y se generaliza: modelos de conteo independientes, Poisson bivariante, goles esperados, ventaja local dinámica, ligas con jerarquía, estados del partido, cambios de régimen, clasificación ordinal, duración y eventos, alineaciones, comparación entre deportes, calibración multiclase, rolling origin, baselines, datos limitados y, para terminar, resultados negativos y reproducibilidad.

Esta es una guía de estudio. No sustituye a las clases, pero explica con calma lo que se estudia en ellas, cómo encajan y qué se espera al final. Verás cifras concretas en los ejemplos guiados; todas se calcularon con código antes de escribirlas.

Una advertencia honesta sobre el estado del trabajo. El temario de las veintisiete clases está revisado, pero las clases de este bloque son fichas por desarrollar: ninguna de ellas está terminada todavía. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es la guía del bloque, no una clase revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

B57 se apoya en cuatro bloques anteriores y cada uno aporta una pieza distinta.

El primero es [B24 — Inferencia bayesiana](../B24/README.md). Allí se aprende a actualizar una creencia con datos nuevos. Eso es exactamente lo que hace un rating deportivo: parte de una idea previa sobre la fuerza de un equipo y la corrige tras cada partido. También es la base de los modelos jerárquicos, donde la información de unos equipos ayuda a estimar a otros.

El segundo es [B25 — Regresión y causalidad](../B25/README.md). La regresión es el idioma natural para relacionar un resultado con variables como la localía, el descanso o la calidad del rival. La parte de causalidad avisa de algo que en deporte es tentador olvidar: que dos cosas aparezcan juntas no significa que una cause la otra.

El tercero es [B56 — Deportes: datos](../B56/README.md). Antes de modelar hay que saber qué datos existen, cómo se recogen, qué errores traen y qué se puede decir de ellos. B57 asume que ya sabes mirar una tabla de resultados con ojo crítico y se dedica a lo siguiente: modelarla.

El cuarto es [B77 — Evaluación predictiva](../B77/README.md). Allí se estudian las reglas de puntuación, la calibración y la validación. B57 las usa constantemente, así que conviene llegar con esas herramientas ya afiladas. En este bloque se aplican al caso deportivo, con sus manías propias: pocos partidos por equipo, series ordenadas en el tiempo y empates que complican la clasificación.

Hay un detalle de método que explica por qué B57 va después de esos cuatro. Un modelo deportivo es muy fácil de construir y muy difícil de evaluar bien. Quien no ha aprendido a separar el entrenamiento de la prueba puede creerse un adivino con una hoja de cálculo. La ruta pone primero la inferencia, la regresión, los datos y la evaluación precisamente para que, cuando llegue el momento de ajustar un modelo, ya exista el reflejo de preguntarse «¿y esto se habría sabido antes del partido?».

Este bloque es además un puente. Con él se pasa de ejemplos generales de probabilidad a un dominio concreto con datos reales. El bloque siguiente, [B58 — Eventos en vivo](../B58/README.md), continúa con los pronósticos durante el partido; lo que aquí se aprende sobre distribuciones, ratings y calibración se reutiliza allí.

## Antes de empezar

Necesitas manejar los conceptos básicos de probabilidad: eventos, probabilidad condicionada, independencia, esperanza y varianza. Necesitas haber visto una regresión lineal y saber, a grandes rasgos, qué es una verosimilitud. Y necesitas la idea de B77: una probabilidad pronosticada se juzga con reglas de puntuación y con calibración.

No hace falta saber programar, pero el bloque usa Python como cuaderno de comprobación. Los fragmentos son cortos y se apoyan en la biblioteca estándar: la exponencial, el factorial y el logaritmo. Si prefieres una calculadora, también sirve; solo tarda más.

Conviene fijar cuatro hábitos desde el principio.

El primero es pensar en distribuciones, no en un único número. Cuando alguien dice «el equipo A ganará», hay una probabilidad detrás, y casi siempre es mucho menor que uno. El segundo es separar siempre los datos de entrenamiento de los de prueba. El tercero es comparar cualquier modelo con un baseline sencillo, porque un modelo complejo que no mejora a uno trivial no ha aprendido nada. El cuarto es apuntar los supuestos: independencia, estabilidad en el tiempo, igualdad de condiciones. Cada supuesto es una puerta por la que se cuela el error.

Una nota de notación. En español la coma separa los decimales y así lo escribimos en el texto: 1,5 goles. En el código se usa el punto. La letra griega lambda (λ) representa la media de goles esperada de un equipo en un partido. La letra griega rho (ρ) mide una pequeña dependencia entre los goles de los dos equipos. «Rating» es el número que resume la fuerza de un equipo. «Fuera de muestra» significa «con datos que el modelo no vio al ajustarse». Cada símbolo nuevo se explica al aparecer y el glosario final reúne los términos con su equivalente en inglés, útil para leer fuentes en ese idioma.

Un último consejo de ánimo. Los modelos de este bloque son simples a propósito. El deporte tiene tanto azar y tan poca información por partido que un modelo sencillo bien calibrado suele ganar a uno sofisticado mal evaluado. Si una fórmula parece demasiado modesta para ser útil, es una buena señal de que estás empezando a entender el problema.

## Mapa del bloque

El bloque tiene veintisiete clases en dos fases. El núcleo conceptual reúne diez clases que presentan los modelos clásicos y la evaluación básica. La profundización y transferencia reúne diecisiete clases que amplían cada idea, la conectan con otras y la ponen a prueba.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  PO[Poisson] --> DC[Dixon-Coles]
  PO --> CI[Conteo independiente]
  CI --> BP[Poisson bivariante]
  DC --> CD[Corrección y supuestos]
  PO --> XG[Goles esperados]
  EL[Elo] --> GL[Glicko]
  EL --> RD[Ratings dinámicos y localía]
  GL --> RD
  RG[Regresión] --> JE[Jerárquicos]
  JE --> JL[Jerárquicos por liga]
  RG --> CO[Estados y covariables]
  RG --> OR[Clasificación ordinal]
  ST[Series temporales] --> CR[Cambios de régimen]
  LE[Lesiones] --> AL[Alineaciones]
  CA[Calibración] --> CM[Calibración multiclase]
  CA --> FM[Fuera de muestra]
  FM --> RO[Rolling origin]
  RO --> BA[Baseline histórico]
  JE --> DL[Datos limitados]
  RO --> NR[Resultados negativos]
  CO --> DU[Duración y eventos]
  RD --> CE[Comparación entre deportes]
```

La primera figura es un recorrido completo de lo que ocurre entre los datos y un pronóstico evaluado. Tiene cuatro etapas, de izquierda a derecha: datos, familias de modelos, pronóstico y evaluación. Debajo se dibuja la validación rolling origin: cada fila entrena con las jornadas ya jugadas, en verde, y pronostica la siguiente, en ámbar. Nunca se usa un partido futuro para pronosticar uno pasado. Es la imagen que conviene recordar cuando un resultado parezca demasiado bueno.

![Flujo del dato al pronóstico evaluado, con la validación rolling origin](../../assets/diagrams/B57/01-del-dato-al-pronostico.svg)

La segunda figura baja a un caso concreto. A la izquierda se ven las probabilidades de que un equipo marque 0, 1, 2, 3, 4 o 5 goles cuando su media es 1,5 (el local, en azul) o 1,1 (el visitante, en naranja). Son valores de la distribución de Poisson. Debajo, una barra apilada suma todos los marcadores posibles y los agrupa en tres resultados: gana el local con un 46,4 %, empate con un 25,8 % y gana el visitante con un 27,8 %. Fíjate en que el local es favorito sin ser dominante, y en que el empate es bastante más probable de lo que la intuición suele conceder. Verás el cálculo paso a paso en el primer ejemplo guiado.

![Barras de Poisson para dos medias de goles y barra apilada del resultado 1X2](../../assets/diagrams/B57/02-poisson-a-1x2.svg)

Las dos figuras comparten un mensaje: primero se describe la incertidumbre con una distribución, luego se agrega a lo que importa y por último se evalúa contra la realidad.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B57-C01 — Poisson](B57-C01.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C02 — Dixon-Coles](B57-C02.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C03 — Elo](B57-C03.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C04 — Glicko](B57-C04.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C05 — Regresión](B57-C05.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C06 — Modelos jerárquicos](B57-C06.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C07 — Series temporales](B57-C07.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C08 — Lesiones como incertidumbre](B57-C08.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C09 — Calibración](B57-C09.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C10 — Pronóstico fuera de muestra](B57-C10.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C11 — Modelos de conteo independientes](B57-C11.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C12 — Poisson bivariante](B57-C12.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C13 — Corrección Dixon-Coles y supuestos](B57-C13.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C14 — Modelos de goles esperados](B57-C14.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C15 — Ratings dinámicos y ventaja local](B57-C15.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C16 — Modelos jerárquicos por liga](B57-C16.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C17 — Estados de partido y covariables](B57-C17.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C18 — Series temporales con cambios de régimen](B57-C18.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C19 — Modelos de clasificación ordinal](B57-C19.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C20 — Modelos de duración y eventos](B57-C20.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C21 — Incertidumbre por alineaciones](B57-C21.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C22 — Comparación entre deportes](B57-C22.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C23 — Calibración de probabilidades multiclase](B57-C23.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C24 — Validación rolling origin](B57-C24.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C25 — Comparación con baseline histórico](B57-C25.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C26 — Incertidumbre por datos limitados](B57-C26.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
| [B57-C27 — Resultados negativos y reproducibilidad](B57-C27.md) | 📝 ficha (por desarrollar) | B24, B25, B56, B77 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue un guion parecido: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar; el temario está revisado, pero no hay clases terminadas ni revisadas por una persona ajena al proyecto.

### B57-C01 — Poisson

La pregunta es cómo describir cuántos goles se marcan en un partido. Los goles son raros y llegan de uno en uno, de modo que se tratan como un conteo. La distribución de Poisson da la probabilidad de cada conteo usando un solo parámetro, λ, la media de goles esperada. Con λ = 1,5, la probabilidad de cero goles es 0,2231 y la de un gol es 0,3347.

Un ejemplo breve: si dos equipos tienen medias 1,5 y 1,1 y se supone que sus goles son independientes, se multiplican las probabilidades de cada marcador y se suman para obtener victoria, empate y derrota. Lo que más cuesta es aceptar que un modelo tan simple sea útil, y a la vez no olvidar que la media y la varianza de Poisson coinciden, algo que los datos reales no siempre respetan. Conecta con Dixon-Coles, que corrige marcadores bajos, y con Modelos de conteo independientes, que generaliza la idea.

### B57-C02 — Dixon-Coles

La pregunta es qué falla en el modelo de Poisson independiente y cómo se arregla un poco. La observación es que los marcadores muy bajos, como 0-0 y 1-1, no se comportan exactamente como predice la independencia. Dixon y Coles propusieron multiplicar la probabilidad de esos cuatro marcadores por un factor τ que depende de un parámetro ρ y deja intactos los demás.

Con ρ = −0,1 y medias 1,5 y 1,1, el 0-0 pasa de 7,4 % a 8,7 % y el 1-1 de 12,3 % a 13,5 %. La clase estudia también que las probabilidades siguen sumando uno y que el modelo pondera más los partidos recientes. Cuesta entender que ρ no mide una «correlación» general, sino un ajuste local en cuatro casillas. Conecta con Poisson, del que parte, y con Corrección Dixon-Coles y supuestos, donde se discute cuándo conviene usarla.

### B57-C03 — Elo

La pregunta es cómo resumir la fuerza de un equipo con un solo número que se actualice tras cada partido. El sistema Elo, creado para el ajedrez, compara el resultado real con el esperado. La probabilidad esperada de ganar depende de la diferencia de rating, en una escala logística. Después, el rating sube o baja en proporción a la sorpresa, con una constante K que fija la velocidad.

Un ejemplo: con 1500 contra 1400, el esperado es 0,64. Si el favorito gana y K es 20, sube 7,2 puntos; si pierde, baja 12,8. Cuesta entender por qué ganar a un rival débil casi no premia, y cómo elegir K sin copiar un valor ajeno. Conecta con Glicko, que añade incertidumbre al rating, y con Ratings dinámicos y ventaja local.

### B57-C04 — Glicko

La pregunta es qué pasa cuando no sabemos cuánta confianza merece un rating. Un equipo con tres partidos y uno con trescientos pueden tener el mismo número, pero no la misma certeza. Glicko añade a cada rating una desviación, que mide esa duda. Cuanto menos se ha jugado, mayor es la desviación y más se mueve el rating con cada resultado.

Un ejemplo sin fórmulas: un equipo recién llegado con rating 1500 y desviación grande debe cambiar rápido con sus primeros resultados, mientras que uno veterano apenas se inmuta. La desviación también crece si pasa mucho tiempo sin jugar. Lo que más cuesta es interpretar la desviación como incertidumbre y no como inconsistencia del equipo. Conecta con Elo, de quien hereda la escala, y con Incertidumbre por datos limitados.

### B57-C05 — Regresión

La pregunta es cómo relacionar el resultado de un partido con variables que lo explican. La regresión permite expresar la media de goles como función de la fuerza ofensiva del equipo, la defensiva del rival y la localía. En el caso de los goles se usa la regresión de Poisson, donde el logaritmo de la media es una suma de efectos.

Un ejemplo: si el logaritmo de la media local es el efecto de ataque más el efecto de defensa rival más la ventaja de casa, cada efecto se multiplica sobre la media. Lo que cuesta es interpretar coeficientes en escala logarítmica y no confundir asociación con causa. Conecta con B25, con Modelos jerárquicos, que estabilizan los coeficientes, y con Estados de partido y covariables.

### B57-C06 — Modelos jerárquicos

La pregunta es cómo estimar la fuerza de cada equipo cuando hay pocos partidos. La idea es que los equipos de una misma liga se parecen, así que la fuerza de cada uno se modela como una variación alrededor de un promedio común. Esto se llama contracción o «partial pooling»: las estimaciones extremas, basadas en pocos datos, se acercan al promedio.

Un ejemplo: un equipo que promedia 2,33 goles en tres partidos no merece una media estimada de 2,33. Con un peso de 3 sobre 3 + 3, la estimación se queda en 1,84. Cuesta ver que acercarse al promedio no es un error, sino prudencia razonada. Conecta con B24, con Modelos jerárquicos por liga y con Incertidumbre por datos limitados.

### B57-C07 — Series temporales

La pregunta es cómo cambia la fuerza de un equipo a lo largo del tiempo. Una temporada es una serie ordenada y sus datos no son intercambiables: lo que pasó ayer informa más que lo de hace dos años. La clase presenta tendencias, suavizado exponencial y la idea de que los partidos recientes pesan más.

Un ejemplo: si el peso se reduce a la mitad cada 30 días, un partido de hace 60 días pesa 0,25. Lo que más cuesta es decidir la velocidad del olvido: demasiado lento arrastra el pasado, demasiado rápido se deja llevar por el ruido. Conecta con Elo, que es una forma de suavizado, con Series temporales con cambios de régimen y con Pronóstico fuera de muestra.

### B57-C08 — Lesiones como incertidumbre

La pregunta es cómo tratar que no sepamos quién jugará. Una lesión cambia la fuerza del equipo, pero casi nunca se conoce con exactitud ni su alcance ni la fecha de regreso. La clase propone tratar la ausencia como una variable aleatoria: con cierta probabilidad juega y con otra no, y el pronóstico es una mezcla de ambos escenarios.

Un ejemplo con números inventados: si con el jugador la probabilidad de ganar es 0,55, sin él 0,40, y la probabilidad de que juegue es 0,7, el pronóstico es 0,7 × 0,55 + 0,3 × 0,40 = 0,505. Cuesta resistir la tentación de «adivinar» la alineación. Conecta con Incertidumbre por alineaciones y con Estados de partido y covariables.

### B57-C09 — Calibración

La pregunta es si las probabilidades dichas coinciden con las frecuencias observadas. Un modelo está calibrado si, entre todos los partidos en que dijo 70 %, ganó el equipo en torno a siete de cada diez. La clase enseña a dibujar la curva de calibración, agrupando pronósticos por tramos, y a distinguirla de la capacidad de discriminar.

Un ejemplo: diez pronósticos entre 0,2 y 0,9 con sus resultados dan una puntuación de Brier de 0,1465, frente a 0,24 del baseline de la frecuencia global. Cuesta comprender que con pocos partidos la curva sale ruidosa. Conecta con B77, con Pronóstico fuera de muestra y con Calibración de probabilidades multiclase.

### B57-C10 — Pronóstico fuera de muestra

La pregunta es cómo comprobar un modelo sin engañarse. Un modelo evaluado con los mismos datos con que se ajustó parece mejor de lo que es. Fuera de muestra significa probar con partidos que el modelo nunca vio, y en deporte eso implica respetar el orden del tiempo: se entrena con el pasado y se pronostica el futuro.

Un ejemplo: ajustar con las jornadas 1 a 20 y puntuar la 21 es honesto; barajar todos los partidos al azar y separar un 20 % filtra información del futuro. Lo más difícil es resistirse a retocar el modelo tras ver los resultados de prueba. Conecta con Validación rolling origin y con Comparación con baseline histórico.

### B57-C11 — Modelos de conteo independientes

La pregunta es cuándo basta modelar cada equipo por separado. Si los goles de local y visitante se tratan como conteos independientes, el modelo se descompone en dos piezas sencillas. La clase repasa los supuestos que lo permiten, sus límites y alternativas como la binomial negativa, que admite más dispersión que Poisson.

Un ejemplo: con medias 1,5 y 1,1 el modelo da una probabilidad de más de 2,5 goles totales de 0,4816. Se estudia cómo detectar sobredispersión comparando media y varianza. Cuesta ver que independencia no significa que los equipos no se influyan, sino que, dadas las medias, el azar de cada uno es separado. Conecta con Poisson y con Poisson bivariante.

### B57-C12 — Poisson bivariante

La pregunta es cómo permitir que los goles de los dos equipos dependan uno del otro. En la versión bivariante, cada equipo tiene un componente propio y ambos comparten un componente común. Si ese componente es positivo, los marcadores altos ocurren juntos, como en partidos abiertos.

Un ejemplo: dos equipos con medias propias 1,2 y 0,8 y un componente compartido 0,3 tienen medias totales 1,5 y 1,1, pero una correlación positiva entre goles. Lo que cuesta es entender qué parte de la media es propia y cuál compartida. Conecta con Modelos de conteo independientes, de los que es una generalización, y con Corrección Dixon-Coles y supuestos.

### B57-C13 — Corrección Dixon-Coles y supuestos

La pregunta es cuándo la corrección de Dixon-Coles ayuda y cuándo es un parche. Esta clase vuelve sobre ρ con ojo crítico: qué supone el modelo, cómo se estima ρ, cuántos datos exige y qué ocurre si la corrección mejora el ajuste pero no el pronóstico fuera de muestra.

Un ejemplo: con ρ = −0,1 el factor para el 0-0 es 1,165 y para el 1-0 es 0,89. El empate sube de 25,8 % a 28,2 %. Cuesta aceptar que un parámetro que mejora el ajuste no siempre mejora la predicción. Conecta con Dixon-Coles, con Validación rolling origin y con Resultados negativos y reproducibilidad.

### B57-C14 — Modelos de goles esperados

La pregunta es si los goles son la mejor señal de la calidad de un equipo. Los goles son escasos y muy ruidosos. Los modelos de goles esperados asignan a cada ocasión una probabilidad de convertirse y suman esas probabilidades. Así se obtiene una medida más estable de lo que «debió» ocurrir.

Un ejemplo con números ficticios: tres ocasiones con probabilidades 0,10, 0,30 y 0,05 suman 0,45 goles esperados, aunque la probabilidad de marcar al menos uno es 0,4015. Cuesta distinguir esperados de probables. Conecta con Poisson, con Estados de partido y covariables y con Calibración.

### B57-C15 — Ratings dinámicos y ventaja local

La pregunta es cómo incorporar al rating el efecto de jugar en casa y la evolución del equipo. La ventaja local se suma a la diferencia de rating antes de calcular la probabilidad. Con una ventaja de 60 puntos, el esperado del favorito pasa de 0,64 a 0,7153 en nuestro ejemplo.

Se estudia que la ventaja no es igual en todos los deportes, ligas ni épocas, y que debe estimarse, no suponerse. Cuesta separar ventaja local de calidad del equipo local. Conecta con Elo, con Glicko y con Comparación entre deportes.

### B57-C16 — Modelos jerárquicos por liga

La pregunta es cómo compartir información entre equipos, ligas y temporadas. Se organizan los datos en niveles: partido dentro de equipo, equipo dentro de liga. Cada nivel tiene su variación, y los niveles se informan entre sí.

Un ejemplo: un equipo ascendido, sin historia en la liga, hereda al principio el promedio de equipos ascendidos y se aleja de él a medida que juega. Cuesta decidir qué nivel agrupar y no mezclar ligas con estilos muy distintos. Conecta con Modelos jerárquicos, con Incertidumbre por datos limitados y con Comparación entre deportes.

### B57-C17 — Estados de partido y covariables

La pregunta es cómo cambia el juego según el marcador, el minuto o la situación. Un equipo que va ganando juega distinto de uno que va perdiendo. La clase añade covariables, como el marcador parcial, el descanso, los viajes o el clima, y estudia el riesgo de usar información que no estaba disponible antes del partido.

Un ejemplo: una variable como «posesión» se mide durante el partido, así que no sirve para pronosticarlo desde antes. Cuesta distinguir variables previas de variables concurrentes. Conecta con Regresión, con Modelos de duración y eventos y con Lesiones como incertidumbre.

### B57-C18 — Series temporales con cambios de régimen

La pregunta es qué hacer cuando el comportamiento de un equipo cambia de golpe. Un cambio de entrenador, de sistema o de plantilla puede alterar la serie. Un modelo con regímenes supone que existen dos o más estados y que el sistema salta de uno a otro con cierta probabilidad.

Un ejemplo: tras un cambio de entrenador, ¿es el nuevo régimen real o solo ruido de pocos partidos? Cuesta no ver cambios donde solo hay mala suerte. Conecta con Series temporales, con Ratings dinámicos y con Resultados negativos y reproducibilidad.

### B57-C19 — Modelos de clasificación ordinal

La pregunta es cómo modelar directamente el resultado como victoria, empate o derrota. Estas tres categorías tienen un orden natural: la victoria del visitante, el empate y la victoria del local. Un modelo ordinal usa un único índice de fuerza y dos umbrales que separan las categorías.

Un ejemplo: si la diferencia de fuerza sube, la probabilidad de victoria local aumenta y la de victoria visitante baja, mientras el empate se mantiene en el centro. Cuesta entender que el empate se modela como un tramo intermedio. Conecta con Regresión, con Calibración multiclase y con Elo.

### B57-C20 — Modelos de duración y eventos

La pregunta es cuándo ocurre algo, no solo cuántas veces. Los modelos de duración estudian el tiempo hasta un evento, como el primer gol. Si los goles llegan con una tasa constante por minuto, el tiempo hasta el primero sigue una distribución exponencial; si la tasa cambia, el modelo se complica.

Un ejemplo: con una tasa de 2,6 goles por 90 minutos, la probabilidad de que no haya goles en los primeros 30 minutos es la exponencial de menos 2,6 por un tercio. Cuesta pasar de conteos a tiempos. Conecta con Poisson, con Estados de partido y con B58.

### B57-C21 — Incertidumbre por alineaciones

La pregunta es cómo pronosticar cuando la alineación se conoce tarde o cambia. La alineación afecta al resultado, pero se publica poco antes del partido. La clase estudia cómo combinar escenarios con sus probabilidades y cómo actualizar el pronóstico cuando se conoce la alineación.

Un ejemplo: un pronóstico hecho dos días antes es una mezcla; el hecho una hora antes ya es más preciso. Cuesta cuantificar la influencia de un jugador sin sobreajustar. Conecta con Lesiones como incertidumbre y con Modelos jerárquicos.

### B57-C22 — Comparación entre deportes

La pregunta es si las mismas herramientas valen en otros deportes. Cambian el número de puntos, el empate, la ventaja local y la cantidad de partidos. En deportes con muchos puntos, el mejor equipo gana con más frecuencia; en los de pocos goles, el azar pesa más.

Un ejemplo: con medias de 110 y 105 puntos en un deporte y de 1,5 y 1,1 en otro, la misma diferencia relativa tiene efectos muy distintos sobre la probabilidad. Cuesta no extrapolar parámetros de un deporte a otro. Conecta con Ratings dinámicos, con Poisson y con Modelos jerárquicos.

### B57-C23 — Calibración de probabilidades multiclase

La pregunta es cómo calibrar un pronóstico con tres o más resultados. Hay que evaluar las tres probabilidades a la vez. La puntuación de Brier multiclase suma los cuadrados de las diferencias; la puntuación de probabilidad ordenada (RPS) tiene en cuenta que los resultados están ordenados.

Un ejemplo: con pronóstico (0,50; 0,27; 0,23), el Brier multiclase es 0,3758 si gana el local, 0,8358 si empatan y 0,9158 si gana el visitante. Cuesta interpretar estas cifras sin una referencia. Conecta con Calibración y con Clasificación ordinal.

### B57-C24 — Validación rolling origin

La pregunta es cómo evaluar un modelo cuando los datos están ordenados en el tiempo. En rolling origin, el origen de entrenamiento avanza: se entrena hasta la jornada 10 y se pronostica la 11; luego hasta la 11 y se pronostica la 12, y así sucesivamente. La puntuación final es el promedio de todos esos pronósticos.

Un ejemplo: una temporada de 38 jornadas permite muchos orígenes, pero los primeros pronósticos son más ruidosos por tener poco historial. Cuesta decidir el tamaño mínimo del entrenamiento y cada cuánto reajustar. Conecta con Pronóstico fuera de muestra y con Comparación con baseline histórico.

### B57-C25 — Comparación con baseline histórico

La pregunta es contra qué comparar un modelo. Un baseline es un pronóstico trivial: por ejemplo, la frecuencia histórica de victoria local, empate y visitante. Un modelo solo aporta valor si lo supera de forma consistente y fuera de muestra.

Un ejemplo: con una frecuencia local de 0,6 en el conjunto de prueba, el Brier del baseline es 0,24, mientras que el modelo del ejemplo obtiene 0,1465. Cuesta aceptar que, a veces, el baseline es muy difícil de batir. Conecta con Validación rolling origin y con Resultados negativos.

### B57-C26 — Incertidumbre por datos limitados

La pregunta es cómo reconocer que no sabemos. Con pocos partidos, las estimaciones tienen intervalos amplios. La clase muestra cómo propagar esa incertidumbre al pronóstico, ya sea con intervalos o con distribuciones a posteriori, y cómo comunicar un rango en lugar de un número exacto.

Un ejemplo: una media estimada de 1,5 goles con un intervalo amplio produce probabilidades de victoria que también varían dentro de un rango. Cuesta no confundir confianza con precisión. Conecta con Glicko, con Modelos jerárquicos y con B24.

### B57-C27 — Resultados negativos y reproducibilidad

La pregunta es qué hacer cuando el modelo no funciona y cómo asegurarse de que lo hecho se pueda repetir. Un resultado negativo, como «el modelo complejo no mejora al baseline», es información valiosa. La clase estudia registrar versiones de datos y de código, fijar semillas y documentar todos los intentos, no solo el que salió bien.

Un ejemplo: probar veinte variantes de un modelo y publicar solo la mejor engaña, porque la mejor de veinte puede serlo por azar. Cuesta cerrar un trabajo aceptando que no hay mejora. Conecta con Validación rolling origin y con Comparación con baseline.

## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las veintisiete clases. Si las entiendes bien, cada clase nueva es una variación sobre ellas.

### Pronosticar es dar una distribución, no una sentencia

Decir «gana el local» es una sentencia. Decir «el local gana con probabilidad 0,46, empata con 0,26 y pierde con 0,28» es un pronóstico probabilístico. La segunda frase se puede comprobar aunque el resultado sea uno solo: si diez mil partidos con ese pronóstico acaban repartidos más o menos así, el pronóstico era bueno. Si el local pierde en un partido concreto, eso no refuta nada, porque perder tenía un 28 % de probabilidad.

Una analogía: el parte meteorológico que dice «70 % de lluvia». Si un día no llueve, el parte no se equivocó; se habría equivocado si, en los días con ese 70 %, lloviera casi nunca o casi siempre. El límite de la analogía es que en el deporte los datos son menos abundantes que en meteorología, así que se tarda mucho más en saber si un modelo está calibrado.

### Del conteo de goles a las probabilidades de resultado

Un gol es un suceso raro dentro de un partido largo. Si suponemos que los goles llegan al azar, a un ritmo medio constante y sin memoria, el número de goles sigue una distribución de Poisson. Su fórmula es P(k) = e^(−λ) · λ^k / k!, donde k es el número de goles, λ es la media y k! es el factorial de k, es decir, el producto 1 · 2 · … · k (con 0! = 1). El número e vale aproximadamente 2,718.

Con λ para cada equipo se obtiene la probabilidad de cada marcador multiplicando, si se acepta la independencia. Después se suman los marcadores donde el local marca más, donde marcan lo mismo y donde marca más el visitante. Así se pasa de dos medias a un pronóstico de tres resultados. Es el esquema de la segunda figura del bloque.

Lo valioso de este camino es que cada paso se puede discutir por separado. ¿Es razonable la media? ¿Es razonable la independencia? ¿Es razonable la forma de Poisson? Cuando un pronóstico falla, ese desglose indica dónde buscar.

### Ratings: fuerza como número que se actualiza

Un rating resume la fuerza de un equipo en un número. La idea de Elo es elegante. Primero se calcula cuánto «debería» ganar cada equipo según la diferencia de ratings. Después se compara con lo que ocurrió. Si el equipo hizo mejor de lo esperado, su rating sube; si hizo peor, baja. La cantidad del cambio es la sorpresa multiplicada por una constante K.

Fíjate en que esta regla es una forma de aprender de los errores. El rating es una memoria compacta de todos los partidos anteriores, con más peso en los recientes. Glicko añade una segunda cifra, la desviación del rating, que indica cuánto nos fiamos de él. Es la versión numérica de «este equipo ha jugado poco».

El límite de la idea es que un solo número no distingue entre un equipo que ataca mucho y defiende mal y otro equilibrado. Por eso los modelos de conteo separan ataque y defensa, y por eso conviven los dos enfoques en el bloque.

### Estructura, contracción y partial pooling

En una liga hay pocos partidos por equipo y muchas parejas posibles. Estimar cada equipo por separado da cifras muy ruidosas; estimar a todos igual ignora diferencias reales. Los modelos jerárquicos toman un camino intermedio: cada equipo se aleja del promedio solo en la medida en que sus datos lo justifican.

Pensemos en una nota media de tres exámenes frente a una media de treinta. Con tres, un diez perfecto no basta para creer que alguien es excepcional; con treinta, sí. La contracción formaliza esa prudencia. La analogía falla en que los exámenes no tienen rival, pero la lógica de pesar los datos según su cantidad es la misma.

### Tiempo, orden y fuga de información

Una regla de oro de los pronósticos: solo se usa información disponible antes del evento. Parece obvio, pero es la fuente de más errores. Si una variable se calcula con datos posteriores al partido, el modelo parecerá excelente y no servirá para nada. Eso se llama fuga de información (data leakage).

Esta idea explica la validación rolling origin, la separación entre variables previas y concurrentes, y el cuidado con los resultados de temporadas pasadas que ya incluyen los efectos de cambios posteriores. El hábito que se entrena es preguntarse, ante cada columna de datos: «¿lo habría sabido el día antes?».

### Evaluar: puntuación, calibración y baseline

Para juzgar un pronóstico se usan reglas de puntuación propias, que premian decir la verdad. La puntuación de Brier para un suceso es (p − o)², donde p es la probabilidad dicha y o vale 1 si ocurrió y 0 si no. La pérdida logarítmica es −ln(p) si ocurrió. Ambas castigan más cuanto más lejos del resultado queda la probabilidad dada, y la logarítmica castiga con mucha dureza las seguridades equivocadas.

La calibración es una propiedad distinta: entre los pronósticos de 0,7, ¿ocurrió aproximadamente el 70 %? Un modelo puede estar calibrado y ser inútil, por ejemplo si siempre dice la frecuencia global. Por eso se necesita también discriminar, es decir, separar los casos fáciles de los difíciles. Y por eso todo se compara con un baseline: la referencia trivial que cualquier modelo serio debe superar.

### Los límites del azar deportivo

El deporte mezcla habilidad y suerte, y la proporción cambia según la disciplina. Cuando hay pocos puntos por partido, la suerte pesa mucho, y un equipo claramente superior puede perder con frecuencia. Esto pone un techo a lo que cualquier modelo puede hacer. Si un modelo parece acertar mucho más de lo razonable, la primera hipótesis debe ser un error de evaluación, no un genio matemático.

También hay un límite humano. Los modelos describen medias y regularidades; no explican por qué un jugador concreto falla un penalti. Aceptar ese límite no es una derrota. Es lo que permite comunicar los pronósticos con la humildad que merecen.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Todos los datos son ficticios. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: de dos medias de goles a un pronóstico 1X2

Supongamos que el modelo da al local una media de 1,5 goles y al visitante de 1,1. Primero calculamos, para cada equipo, la probabilidad de marcar 0, 1, 2, … goles con la fórmula de Poisson.

Para el local: 0 goles, 0,2231; 1 gol, 0,3347; 2 goles, 0,2510; 3 goles, 0,1255. Para el visitante: 0 goles, 0,3329; 1 gol, 0,3662; 2 goles, 0,2014; 3 goles, 0,0738. Son los valores de las barras de la segunda figura.

Con independencia, la probabilidad de un marcador es el producto. El 0-0 vale 0,2231 · 0,3329 = 0,0743. El 1-1 vale 0,3347 · 0,3662 = 0,1226. El 1-0 vale 0,3347 · 0,3329 = 0,1114, y el 0-1 vale 0,2231 · 0,3662 = 0,0817.

Ahora se suman todos los marcadores con el local por delante, los empates y los marcadores con el visitante por delante. El resultado es 0,4642 de victoria local, 0,2577 de empate y 0,2781 de victoria visitante, que suman uno. Para saber qué tan abierto será el partido, se suma también la probabilidad de más de 2,5 goles totales: 0,4816.

Una lectura sensata: el local es favorito, pero con un 46 % de probabilidad hay más de un 53 % de que no gane. Por eso el pronóstico no es una sentencia.

```python
from math import exp, factorial
def pois(k, lam): return exp(-lam) * lam**k / factorial(k)
lh, la, N = 1.5, 1.1, 15
M = [[pois(i, lh) * pois(j, la) for j in range(N)] for i in range(N)]
gana_local = sum(M[i][j] for i in range(N) for j in range(N) if i > j)
empate = sum(M[i][i] for i in range(N))
print(round(gana_local, 4), round(empate, 4), round(1 - gana_local - empate, 4))
```

### Ejemplo 2: la corrección de Dixon-Coles con ρ = −0,1

Partimos de las mismas medias y de un ρ de −0,1. Dixon-Coles multiplica solo cuatro marcadores por un factor τ. Para el 0-0 el factor es 1 − λ_local · λ_visitante · ρ, es decir, 1 − 1,5 · 1,1 · (−0,1) = 1,165. Para el 0-1 es 1 + λ_local · ρ = 0,85. Para el 1-0 es 1 + λ_visitante · ρ = 0,89. Para el 1-1 es 1 − ρ = 1,1. Los demás marcadores conservan su probabilidad.

Aplicando los factores: el 0-0 pasa de 0,0743 a 0,0865, el 1-1 de 0,1226 a 0,1348, el 1-0 de 0,1114 a 0,0992 y el 0-1 de 0,0817 a 0,0694. Los marcadores con empate suben y los de un solo gol de diferencia bajan.

Lo notable es que la suma total sigue siendo uno: lo que sube el 0-0 y el 1-1 lo bajan el 1-0 y el 0-1, con exactitud. Las probabilidades de resultado cambian así: victoria local 0,4520, empate 0,2822 y victoria visitante 0,2658. El empate ganó unos 2,5 puntos porcentuales.

La pregunta que queda es si ese cambio mejora los pronósticos reales. Eso no se decide con la fórmula, sino con datos fuera de muestra, tema de las clases de validación. Un ρ negativo pequeño es un parámetro que se estima, y estimarlo mal puede empeorar el pronóstico.

```python
rho = -0.1
tau = {(0,0): 1 - lh*la*rho, (0,1): 1 + lh*rho, (1,0): 1 + la*rho, (1,1): 1 - rho}
print({k: round(v, 4) for k, v in tau.items()})
```

### Ejemplo 3: actualizar un rating Elo

Dos equipos tienen ratings 1500 y 1400. La probabilidad esperada de que gane el de 1500 es 1 / (1 + 10^((1400 − 1500)/400)) = 0,6401. Usamos K = 20.

Si el favorito gana, el resultado real es 1 y el cambio es 20 · (1 − 0,6401) = 7,2, así que pasa a 1507,2. El rival baja a 1392,8. Si el favorito pierde, el cambio es 20 · (0 − 0,6401) = −12,8: pasa a 1487,2 y el rival sube a 1412,8. Si empatan, el resultado real es 0,5 y el cambio es 20 · (0,5 − 0,6401) = −2,8: el favorito pasa a 1497,2.

Fíjate en la asimetría: ganar al esperado premia poco, perder castiga mucho. Eso es lo que significa que el rating aprende de la sorpresa. Fíjate también en que la suma de ratings no cambia: lo que uno gana lo pierde el otro.

Si añadimos una ventaja local de 60 puntos al equipo de 1500, la diferencia efectiva es 160 y la probabilidad esperada sube a 0,7153. La ventaja local actúa como si el equipo fuera más fuerte solo ese día. Se estima con datos y no es igual en todos los deportes.

```python
def E(ra, rb): return 1 / (1 + 10 ** ((rb - ra) / 400))
e = E(1500, 1400)
print(round(e, 4), round(1500 + 20 * (1 - e), 1), round(1500 + 20 * (0 - e), 1), round(E(1560, 1400), 4))
```

### Ejemplo 4: contracción de un equipo con pocos partidos

Un equipo ha marcado 7 goles en 3 partidos, 2,33 por partido. La media de la liga es 1,35. ¿Qué media le asignamos? Un modelo jerárquico simplificado pondera: peso del equipo n / (n + k) y peso del promedio k / (n + k), donde n = 3 son los partidos del equipo y k mide cuánta fe tenemos en que los equipos se parecen.

Con k = 3, el peso del equipo es 0,5 y la estimación es 0,5 · 2,33 + 0,5 · 1,35 = 1,84. Con k = 10, el peso es 0,231 y la estimación es 1,576. Cuanto más creemos en la homogeneidad de la liga, más se acerca al promedio.

Con treinta partidos, el peso sería n / (n + k) = 30 / 33 con k = 3, es decir, 0,91: ya casi manda el equipo. Así se ve que la contracción desaparece a medida que hay datos. En una liga real, k se estima con los propios datos; aquí lo fijamos para ilustrar.

### Ejemplo 5: puntuar diez pronósticos y compararlos con un baseline

Tenemos diez pronósticos ficticios de victoria local y su resultado: (0,6; sí), (0,7; sí), (0,5; no), (0,8; sí), (0,3; no), (0,4; sí), (0,9; sí), (0,2; no), (0,55; no), (0,65; sí). Seis de diez ocurrieron.

La puntuación de Brier es el promedio de (p − o)². Los términos son 0,16; 0,09; 0,25; 0,04; 0,09; 0,36; 0,01; 0,04; 0,3025 y 0,1225, que suman 1,4650, así que el Brier es 0,1465. El baseline que siempre dice 0,6 tiene un Brier de 0,24, porque para seis aciertos da 0,16 y para cuatro fallos da 0,36, y su promedio es 0,24. La pérdida logarítmica del modelo es 0,4615.

El modelo mejora al baseline, pero con solo diez partidos esa mejora puede deberse al azar. Con tan pocos datos, la curva de calibración sale irregular y no debe interpretarse. Se necesita mucho más volumen y, sobre todo, partidos que el modelo no haya visto.

### Ejemplo 6: puntuar un pronóstico de tres resultados

Un pronóstico da 0,50 al local, 0,27 al empate y 0,23 al visitante. El Brier multiclase suma los cuadrados de las diferencias con el resultado real, escrito como (1, 0, 0), (0, 1, 0) o (0, 0, 1).

Si gana el local, el Brier es (0,5 − 1)² + 0,27² + 0,23² = 0,3758. Si empatan, es 0,5² + (0,27 − 1)² + 0,23² = 0,8358. Si gana el visitante, es 0,9158. Un pronóstico uniforme (un tercio para cada resultado) obtiene 0,6667 sea cual sea el resultado, y sirve como referencia mínima.

La puntuación de probabilidad ordenada (RPS) mira las probabilidades acumuladas. Para el mismo pronóstico vale 0,1515 si gana el local, 0,1515 si empatan y 0,4214 si gana el visitante. Es lógica: equivocarse con el resultado más lejano duele más que equivocarse con el vecino.

```python
pf = [0.5, 0.27, 0.23]
for o in ([1,0,0], [0,1,0], [0,0,1]):
    print(round(sum((p - q) ** 2 for p, q in zip(pf, o)), 4))
```

### Ejemplo 7: pesos que olvidan, goles esperados y una alineación incierta

Tres pequeños casos cortos reúnen ideas de las últimas clases. Primero, el olvido exponencial: si el peso de un partido se reduce a la mitad cada 30 días, un partido de hoy pesa 1, uno de hace 30 días pesa 0,5, uno de hace 60 pesa 0,25 y uno de hace 90 pesa 0,125. La velocidad del olvido es un parámetro que se elige o se estima.

Segundo, los goles esperados: tres ocasiones con probabilidad de gol 0,10, 0,30 y 0,05 suman 0,45 goles esperados. Pero la probabilidad de marcar al menos uno es 1 − 0,9 · 0,7 · 0,95 = 0,4015, menor que la suma, porque las ocasiones no se excluyen entre sí.

Tercero, una alineación incierta: si con el jugador clave la probabilidad de ganar es 0,55, sin él 0,40, y juega con probabilidad 0,7, el pronóstico mezclado es 0,7 · 0,55 + 0,3 · 0,40 = 0,505. Cuando se confirme la alineación, el número bajará a 0,55 o a 0,40; ese cambio no es una corrección del modelo, es información nueva.

## Errores frecuentes y malentendidos

Estos son los fallos que más aparecen cuando se empieza con modelos deportivos. Conviene reconocerlos antes de cometerlos.

**Confundir acertar con estar bien calibrado.** Contar cuántas veces «ganó el favorito» mide solo un aspecto. Un modelo puede acertar el 55 % de los partidos y estar mal calibrado, o acertar menos y dar probabilidades honestas. Lo que se evalúa son las probabilidades.

**Evaluar con los mismos datos del ajuste.** Es el error clásico. El modelo ya vio esos partidos y parecerá mejor de lo que es. La prueba debe hacerse con partidos posteriores.

**Mezclar el orden temporal.** Separar entrenamiento y prueba al azar, sin respetar las fechas, filtra el futuro hacia el pasado. En deporte, el orden importa porque los equipos cambian.

**Creer que independiente significa que no se influyen.** En los modelos de Poisson, independencia significa que, conocidas las medias, el conteo de un equipo no aporta información sobre el del otro. No dice que ambos equipos jueguen aislados.

**Usar ρ como remedio universal.** El parámetro de Dixon-Coles corrige cuatro marcadores. No arregla una fuerza mal estimada ni una ventaja local mal medida.

**Sobreinterpretar un rating con pocos partidos.** Un 1600 de un equipo con tres partidos no vale lo mismo que un 1600 con cien. Sin una medida de incertidumbre, el número engaña.

**Elegir K por costumbre.** La constante de Elo cambia la velocidad del aprendizaje. Copiar un valor de otro deporte sin comprobarlo es una forma de no entender el modelo.

**Usar variables que no estaban disponibles antes del partido.** Estadísticas del propio partido, la clasificación final o la alineación definitiva conocida tarde producen modelos estupendos en el papel e inútiles en la práctica.

**Retocar el modelo hasta que gane.** Probar muchas versiones y quedarse con la mejor contra los mismos datos de prueba convierte la prueba en parte del entrenamiento. Hay que anotar cuántas versiones se probaron.

**Interpretar un solo resultado como prueba.** Si un modelo da 70 % y el equipo pierde, eso no demuestra nada. Con probabilidades, solo los conjuntos grandes de pronósticos dicen algo.

**Olvidar el baseline.** Un modelo con un Brier de 0,22 suena bien hasta que se sabe que el baseline daba 0,21. La mejora siempre se mide contra una referencia.

**Tomar el pronóstico como consejo.** Un modelo describe probabilidades. No indica qué decisión tomar ni si conviene arriesgar dinero. Este programa no ofrece recomendaciones de apuesta ni de inversión.

## Glosario bilingüe

- **Pronóstico probabilístico / probabilistic forecast**: una predicción expresada como distribución de probabilidad, no como un único resultado.
- **Distribución de Poisson / Poisson distribution**: modelo de conteo con un parámetro λ, la media, y sucesos independientes y poco frecuentes.
- **Media de goles esperada (λ) / expected goals rate**: parámetro del modelo de conteo para un equipo en un partido.
- **Dixon-Coles / Dixon-Coles model**: modelo de goles que corrige las probabilidades de los marcadores bajos con un parámetro ρ.
- **Sobredispersión / overdispersion**: situación en que la varianza de los datos supera a la media, algo que Poisson no admite.
- **Poisson bivariante / bivariate Poisson**: modelo en que ambos equipos comparten un componente aleatorio y por tanto sus goles se correlacionan.
- **Goles esperados / expected goals (xG)**: suma de las probabilidades de convertirse de las ocasiones de un equipo.
- **Rating / rating**: número que resume la fuerza de un equipo y se actualiza con los resultados.
- **Elo / Elo rating**: sistema de ratings que sube o baja según la sorpresa del resultado.
- **Glicko / Glicko rating**: sistema de ratings que añade una desviación para medir la incertidumbre de cada rating.
- **Ventaja local / home advantage**: efecto medio de jugar en casa, que debe estimarse.
- **Regresión / regression**: método para relacionar una variable con otras que la explican.
- **Modelo jerárquico / hierarchical model**: modelo con niveles, como partidos dentro de equipos y equipos dentro de ligas.
- **Contracción / shrinkage (partial pooling)**: acercar una estimación ruidosa al promedio del grupo.
- **Serie temporal / time series**: datos ordenados en el tiempo.
- **Cambio de régimen / regime change**: salto en el comportamiento de una serie.
- **Covariable / covariate**: variable que acompaña al resultado y puede explicarlo.
- **Clasificación ordinal / ordinal classification**: modelo para categorías con orden natural, como derrota, empate y victoria.
- **Modelo de duración / duration model**: modelo del tiempo hasta un evento.
- **Calibración / calibration**: coincidencia entre probabilidades dichas y frecuencias observadas.
- **Regla de puntuación propia / proper scoring rule**: puntuación que se optimiza diciendo la probabilidad verdadera.
- **Puntuación de Brier / Brier score**: promedio del cuadrado de la diferencia entre probabilidad y resultado.
- **Pérdida logarítmica / log loss**: puntuación basada en el logaritmo de la probabilidad asignada a lo ocurrido.
- **RPS / ranked probability score**: puntuación para resultados ordenados que usa probabilidades acumuladas.
- **Fuera de muestra / out of sample**: evaluación con datos no usados para ajustar.
- **Rolling origin / rolling-origin evaluation**: validación en la que el punto de corte entre pasado y futuro avanza.
- **Baseline / baseline**: pronóstico de referencia sencillo contra el que se compara.
- **Fuga de información / data leakage**: uso involuntario de información posterior al evento a predecir.
- **Reproducibilidad / reproducibility**: capacidad de repetir un resultado con los mismos datos y código.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás calcular la distribución de goles de un equipo con Poisson, construir la tabla de marcadores de un partido y agregarla en probabilidades de victoria, empate y derrota. Podrás aplicar la corrección de Dixon-Coles, explicar qué cambia y decidir si merece la pena con datos de prueba.

Podrás actualizar ratings Elo, entender el papel de K y de la ventaja local, y explicar qué añade Glicko con su desviación. Podrás plantear una regresión para goles o resultados, interpretar sus coeficientes con prudencia y reconocer cuándo un modelo jerárquico estabiliza las estimaciones de equipos con pocos partidos.

Podrás tratar series de resultados con pesos que olvidan, detectar la posibilidad de un cambio de régimen y distinguirlo del ruido. Podrás representar lesiones y alineaciones como escenarios con probabilidades en lugar de adivinar.

Y, sobre todo, podrás evaluar: puntuar pronósticos con Brier, log loss y RPS, juzgar la calibración, montar una validación rolling origin sin fuga de información, compararte con un baseline y reconocer cuándo un resultado es negativo. Esa disciplina es lo que se lleva el resto del programa.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con una pregunta pequeña: ¿cuántos goles habrá? Poisson responde con una distribución. Dixon-Coles la retoca en los marcadores bajos. Los modelos de conteo independientes y el Poisson bivariante discuten si los goles de ambos equipos son independientes o no.

Pero Poisson necesita medias, y las medias dependen de la fuerza de los equipos. Aquí entran dos caminos. Uno es el de los ratings, Elo y Glicko, que aprenden de cada resultado. Otro es el de la regresión y los modelos jerárquicos, que estiman ataque y defensa con todos los datos a la vez y estabilizan a los equipos con pocos partidos. Los ratings dinámicos y la ventaja local unen ambos mundos.

La fuerza cambia con el tiempo, y por eso aparecen las series temporales, los cambios de régimen, las lesiones y las alineaciones. Cada una añade una fuente de incertidumbre que el pronóstico debe reconocer. Los goles esperados, los estados de partido y los modelos de duración enriquecen la información con lo que ocurre dentro del partido.

Todo lo anterior produce probabilidades, y la segunda mitad del hilo es evaluarlas. La calibración, primero para un suceso y luego para varios resultados, dice si las probabilidades son creíbles. El pronóstico fuera de muestra y el rolling origin garantizan que la prueba sea limpia. El baseline histórico pone la vara de medir. Los datos limitados recuerdan que a veces no hay base para afirmar nada. Y la última clase cierra el círculo: aceptar y documentar los resultados negativos, para que otras personas puedan repetir el trabajo y no repetir los errores.

La comparación entre deportes mira la película entera desde fuera: qué se conserva y qué cambia cuando pasamos del fútbol a otras disciplinas.

## Debates abiertos y límites

El estudio de los modelos deportivos tiene preguntas sin cerrar. Aquí se plantean, no para resolverlas, sino para mostrar hasta dónde llega el conocimiento.

**¿Cuánta complejidad merece un modelo?** En muchos problemas de pronóstico, los modelos simples compiten muy bien con los complejos. Qué ganancia compensa añadir parámetros es una pregunta empírica que depende de los datos y del deporte.

**¿Independencia o dependencia entre goles?** Dixon-Coles y Poisson bivariante proponen formas distintas de dependencia. Qué forma es mejor depende de la liga y del periodo, y no hay una respuesta universal.

**¿Goles esperados o goles reales?** Los goles esperados reducen ruido, pero dependen de cómo se miden las ocasiones, y esas mediciones las hacen proveedores con métodos propios que no siempre son públicos. Cualquier cifra concreta debe verificarse con la fuente.

**¿Cuánto vale la ventaja local y cómo cambia?** Ni su tamaño ni su evolución se pueden dar por universales. Hay que estimarlos para cada liga y época, con fecha y fuente.

**¿Cómo se comunica la incertidumbre?** Un intervalo es honesto, pero a menudo se lee como falta de seriedad. Encontrar formas claras de decir «no lo sabemos con precisión» es un reto de comunicación tanto como de estadística.

**Límites generales.** Los modelos de este bloque no predicen resultados con certeza y no deben usarse para tomar decisiones de dinero. La inteligencia artificial y la computación cuántica no predicen sorteos genuinamente aleatorios, y en deporte la parte de azar es tan real como la de habilidad. Ninguna tasa, norma o regulación que afecte al uso de estos modelos se presume universal: depende de la jurisdicción, de la fecha y del texto vigente, y debe verificarse con fuente primaria. Los datos usados en el programa son sintéticos o públicos y autorizados, sin datos personales ni conexiones con operadores.

## Cómo estudiar el bloque

Un orden razonable es seguir la secuencia de clases. Aun así, estas sugerencias ayudan.

**Empieza por el ejemplo, no por la fórmula.** Antes de leer una fórmula, calcula a mano un caso pequeño. Con la tabla de Poisson delante, la fórmula de Dixon-Coles ya no parece magia.

**Reproduce cada cifra.** Los fragmentos de código están para que los ejecutes. Cambia las medias, el ρ o el K y observa qué se mueve. Entender un modelo es saber qué ocurre cuando lo tocas.

**Escribe tus supuestos.** Para cada modelo, apunta en una línea qué supones: independencia, estabilidad, igualdad entre ligas. Al terminar la clase, mira cuáles sostendrías con datos reales.

**Practica la evaluación desde el primer día.** Cada vez que construyas un pronóstico, guárdalo con su fecha y evalúalo después. La costumbre de puntuar tus propias predicciones enseña más que cualquier teoría.

**Compara siempre con un baseline.** Antes de celebrar una mejora, calcula el resultado del pronóstico trivial. Si el modelo no lo supera, el resultado negativo es informativo.

**Explica en voz alta.** Intenta contar a otra persona, sin fórmulas, por qué un equipo recién ascendido se estima con cautela. Si te atascas, has encontrado lo que falta por repasar.

**Reparte el esfuerzo.** Dedica una sesión a cada tramo: conteos, ratings, estructura, tiempo e incertidumbre, evaluación. Cierra cada tramo con las preguntas de la autoevaluación.

**Cuida el ritmo.** Veintisiete clases son mucho. Una por semana, con una repetición espaciada de las anteriores, es un ritmo realista. Si una clase se atasca, vuelve a los bloques anteriores que cita; muchas dudas de B57 son dudas de B24, B25 o B77.

## Para dar el bloque por cerrado

Considera el bloque cerrado cuando puedas hacer, sin mirar apuntes, lo siguiente.

Dadas dos medias de goles, construir la tabla de marcadores con Poisson y obtener las tres probabilidades de resultado, comprobando que suman uno. Explicar qué cambia con la corrección de Dixon-Coles y por qué no altera la suma total.

Actualizar un rating Elo tras una victoria, un empate y una derrota, con una K dada, y explicar qué papel juegan la ventaja local y la incertidumbre del rating.

Estimar con contracción la media de un equipo con pocos partidos y justificar por qué la estimación se acerca al promedio.

Calcular la puntuación de Brier de un conjunto de pronósticos, compararla con la de un baseline y decidir, con cautela, si la diferencia es creíble por el tamaño de la muestra.

Describir una validación rolling origin y señalar, en un diseño de evaluación dado, dónde hay fuga de información.

Redactar un breve informe de un resultado negativo: qué se probó, contra qué se comparó, qué datos y versión de código se usaron y por qué no hubo mejora.

La autoevaluación del bloque, [AUTOEVALUACION.md](AUTOEVALUACION.md), reúne preguntas de práctica con respuesta explicada. Conviene contestarlas antes de mirar la respuesta. Recuerda que la declaración de «completa» para una clase exige además una revisión humana independiente que este documento no sustituye.

## Referencias

- Maher, M. J., «Modelling association football scores», *Statistica Neerlandica*, 1982: artículo clásico que propone modelar los goles con distribuciones de Poisson independientes. Consulta en línea no verificada.
- Dixon, M. J. y Coles, S. G., «Modelling association football scores and inefficiencies in the football betting market», *Journal of the Royal Statistical Society, Series C*, 1997: origen de la corrección para marcadores bajos y de la ponderación temporal. Consulta en línea no verificada.
- Elo, A. E., *The Rating of Chessplayers, Past and Present*, 1978: libro donde se expone el sistema de ratings que lleva su nombre. Consulta en línea no verificada de la edición.
- Glickman, M. E., «Parameter estimation in large dynamic paired comparison experiments», *Journal of the Royal Statistical Society, Series C*, 1999: introduce la desviación del rating. Consulta en línea no verificada.
- Brier, G. W., «Verification of forecasts expressed in terms of probability», *Monthly Weather Review*, 1950: origen de la puntuación que lleva su nombre. Consulta en línea no verificada.
- Gneiting, T. y Raftery, A. E., «Strictly proper scoring rules, prediction, and estimation», *Journal of the American Statistical Association*, 2007: marco general de las reglas de puntuación propias. Consulta en línea no verificada.
- Hyndman, R. J. y Athanasopoulos, G., *Forecasting: Principles and Practice*: texto abierto sobre pronóstico y validación con origen móvil. Consulta en línea no verificada de la edición vigente.
- Gelman, A. et al., *Bayesian Data Analysis*: referencia estándar sobre modelos jerárquicos y contracción. Consulta en línea no verificada de la edición.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B56 Deportes: datos](../B56/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B58 Eventos en vivo →](../B58/README.md)**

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
