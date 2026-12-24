<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 33 — Simulación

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

**[← B32 Optimización discreta](../B32/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B34 Decisiones y utilidad →](../B34/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 33 — Simulación](../../assets/diagramas/bloques/B33.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Simular es preguntarle a un modelo qué pasaría si lo dejáramos correr muchas veces. En vez de resolver una fórmula, repetimos un experimento con ayuda del ordenador: lanzamos dados virtuales, sorteamos llegadas de clientes, perturbamos los datos de entrada de un cálculo. Al final miramos qué salió y sacamos una conclusión. Este bloque enseña a hacerlo bien.

La palabra clave es «bien». Cualquiera puede escribir un bucle que genere números al azar y promedie el resultado. Lo difícil es saber cuánto se puede creer ese promedio. Un resultado simulado siempre trae un error escondido, porque se basa en un número finito de repeticiones. La justificación del bloque lo dice sin rodeos: la simulación no sustituye una prueba. Enseña error, reproducibilidad y eficiencia, y esas tres palabras organizan todo lo que sigue.

El error responde a la pregunta «¿cuánto me puedo equivocar?». La reproducibilidad responde a «¿otra persona, o yo mismo dentro de un año, obtendrá lo mismo?». La eficiencia responde a «¿puedo conseguir la misma precisión con menos cálculo?». Un buen simulador sabe contestar las tres antes de enseñar un solo número.

El bloque recorre un camino bastante natural. Empieza con la idea de Monte Carlo, que es estimar una cantidad promediando muestras aleatorias. Sigue con los ingredientes técnicos: generadores de números pseudoaleatorios, semillas, y los métodos para producir muestras de la distribución que necesitamos, como el muestreo inverso y el rechazo. Después viene el arsenal para ganar precisión sin gastar más: variables antitéticas, estratificación, variables de control, hipercubo latino, importance sampling y secuencias cuasi aleatorias. Más adelante aparecen las preguntas de confianza: intervalos, replicaciones independientes, validación y verificación contra soluciones exactas. El final se dedica a usos más ambiciosos, como los eventos discretos, las distribuciones multivariadas, los eventos raros, el diseño de escenarios y la sensibilidad global, y a cuestiones prácticas como los flujos paralelos y el presupuesto computacional.

Todo el material es didáctico. Trabajamos con dados, monedas, colas imaginarias y distribuciones de libro de texto. No se simula ningún sistema real de apuestas, no se usan datos personales ni conexiones con operadores, y nada de lo que aparece debe leerse como consejo para jugar o invertir. El objetivo es comprender una herramienta de cálculo.

Una advertencia sobre el estado del trabajo. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Las clases de este bloque son fichas por desarrollar. Este documento las describe y las conecta, pero no equivale a la clase terminada ni a una revisión independiente. Cuando aquí aparezcan números, son números reales calculados con pequeños programas de Python que se muestran o se describen.

## Por qué está en ese lugar de la ruta

El bloque tiene cuatro prerrequisitos y cada uno aporta algo distinto. De [B19](../B19/README.md) llegan las distribuciones discretas: la binomial, la geométrica y compañía. Son las que simularás primero y con las que comprobarás tus resultados. De [B20](../B20/README.md) llegan las distribuciones continuas, como la uniforme, la exponencial y la normal. Sin ellas el muestreo inverso y el rechazo serían trucos sin sentido. De [B27](../B27/README.md) llegan los teoremas límite, es decir, la ley de los grandes números y el teorema central del límite. Son la razón por la que una simulación funciona y la fórmula que mide su error. Y de [B108](../B108/README.md) llega el cálculo científico y la reproducibilidad numérica: errores de redondeo, comparación de resultados y buenas prácticas para que un cálculo pueda repetirse.

Es una buena imagen pensar la simulación como un laboratorio. Las distribuciones son los materiales, los teoremas límite son las leyes físicas que explican por qué las medidas se estabilizan, y la reproducibilidad numérica es el cuaderno de laboratorio. El bloque pone los tres a trabajar juntos.

Tiene sentido colocarlo después de ellos y no antes. Se puede simular una moneda sin saber probabilidad, claro. Pero no se puede interpretar el resultado, ni medir el error, ni elegir el método eficiente, sin las distribuciones y los teoremas límite. Quien salta directamente a simular suele caer en el vicio más común: creer el número porque el ordenador lo escupió con muchos decimales.

También hay una razón de orden hacia delante. Los bloques que usan simulación para hacer inferencia, optimizar o decidir bajo incertidumbre dan por sabido lo que aquí se aprende. Un ejemplo cercano es [B32](../B32/README.md), dedicado a la optimización discreta, y otro es [B34](../B34/README.md), sobre decisiones y utilidad. En ambos, evaluar muchas alternativas con ruido exige saber cuánto ruido hay y cuánto cuesta reducirlo. Por eso la simulación se enseña como herramienta con sus límites, no como magia.

Una última razón es de honestidad intelectual. Una prueba matemática establece una verdad para todos los casos. Una simulación explora algunos casos y estima una cantidad. Si el programa dice que la probabilidad vale 0,167, no ha probado que sea un sexto. Ha observado que en esta ejecución y con estas semillas salió algo cercano. Distinguir ambas cosas es lo que da nombre al bloque.

## Antes de empezar

Necesitas saber qué es una variable aleatoria, qué es un valor esperado y qué es una varianza. Si has estudiado los bloques previos, ya los tienes. Conviene además haber visto la desviación típica como una medida de dispersión y recordar que la media de muchas medidas independientes se concentra alrededor del valor verdadero.

Tampoco hace falta ser programador. En el bloque se usa Python como cuaderno de pruebas, con ayuda de su generador de números aleatorios estándar, el módulo de matemáticas y el módulo de estadística. Los fragmentos son cortos. Si prefieres otro lenguaje, la lógica es la misma. Una nota práctica: los resultados numéricos que se citan salen de ejecuciones con semilla fija, de modo que si repites el código con la misma semilla y la misma versión de Python deberías ver las mismas cifras. Con otra semilla verás cifras distintas pero parecidas, y esa diferencia es precisamente el tema del bloque.

Tres hábitos te servirán desde la primera clase. El primero es anotar la semilla de cada experimento, igual que un químico anota la temperatura. El segundo es acompañar siempre el estimador con su error: un número sin error es una afirmación sin respaldo. El tercero es comparar con algo conocido siempre que se pueda, por ejemplo con una fórmula exacta o con un caso límite.

Sobre la notación. Escribimos la coma decimal en el texto y el punto dentro del código. La letra n es el número de repeticiones. La letra griega sigma minúscula es la desviación típica de una sola observación. La letra griega mu es el valor que queremos estimar. La letra U es un número uniforme entre cero y uno. Cada símbolo se explica de nuevo al aparecer, y en el glosario encontrarás los términos con su equivalente en inglés, útil porque casi toda la bibliografía de simulación está en ese idioma.

Un consejo de ánimo. Simular tiene fama de ser «cosa de programadores» y la estadística de simulación tiene fama de ser densa. Aquí iremos paso a paso: primero la idea con una analogía, después la definición, luego un ejemplo con números y, para terminar, el error típico. Si una técnica te parece un truco de magia, pídele al texto la razón. Casi siempre es una idea muy simple con una consecuencia muy potente.

## Mapa del bloque

El bloque tiene veintiséis clases repartidas en dos fases. La primera, llamada núcleo conceptual, reúne diez clases: Monte Carlo, semillas, muestreo inverso, rechazo, variables antitéticas, estratificación, importance sampling, Quasi Monte Carlo, intervalos y validación. Fíjate en que el núcleo ya contiene un ciclo completo: producir muestras, mejorarlas, medir el error y validar. La segunda fase, de profundización y transferencia, reúne dieciséis clases que amplían cada eslabón y lo conectan con problemas más grandes.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  MC[Monte Carlo] --> SE[Semillas y PRNG]
  MC --> ER[Error Monte Carlo e intervalos]
  SE --> IV[Muestreo inverso]
  SE --> RE[Rechazo]
  IV --> MV[Distribuciones multivariadas]
  RE --> MV
  ER --> VR[Reducción de varianza]
  VR --> AN[Antitéticas]
  VR --> ES[Estratificación y hipercubo latino]
  VR --> VC[Variables de control]
  VR --> IS[Importance sampling]
  IS --> RA[Eventos raros y pesos degenerados]
  ER --> QM[Quasi Monte Carlo]
  ER --> RI[Replicaciones independientes]
  SE --> FP[Flujos paralelos]
  ER --> VA[Validación y soluciones exactas]
  MV --> EV[Eventos discretos y escenarios]
  VA --> SG[Sensibilidad global]
  RI --> CI[Comparar implementaciones y presupuesto]
```

La primera figura es el ciclo de una simulación honesta. Se lee en zigzag: arriba de izquierda a derecha, abajo de derecha a izquierda. Primero se plantea la pregunta y el modelo, después se fijan la semilla y el generador, luego se producen las muestras. Con ellas se calcula el estimador, se mide la incertidumbre y se valida contra casos conocidos. Si algo falla, la flecha punteada vuelve al diseño. Esa flecha es la más importante del dibujo, porque la simulación casi nunca sale bien a la primera.

![Ciclo de una simulación honesta en seis pasos con retorno al diseño](../../assets/diagrams/B33/01-ciclo-de-una-simulacion.svg)

La segunda figura muestra la regla más famosa del bloque: el error de Monte Carlo baja con la raíz del número de repeticiones. Los tres puntos rojos son errores estándar reales, calculados al estimar la probabilidad de que dos dados sumen siete, con cien, diez mil y un millón de lanzamientos. La línea azul es la fórmula teórica. Las dos escalas son logarítmicas, así que una potencia aparece como una recta. La pendiente de esa recta, menos un medio, resume por qué simular con más precisión es caro.

![Error estándar frente al número de repeticiones en escala logarítmica](../../assets/diagrams/B33/02-error-raiz-de-n.svg)

Mira el gráfico con calma. Entre el primer punto y el segundo hay un factor cien en repeticiones, y el error pasa de unos treinta y ocho milésimos a unos cuatro milésimos. Es cerca de diez veces menos, no cien. Esa es la raíz cuadrada en acción. Casi todas las técnicas de las clases intermedias son maneras de esquivar esa dureza: conseguir menos error sin pagar cien veces más.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B33-C01 — Monte Carlo](B33-C01.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C03 — Semillas](B33-C03.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C05 — Muestreo inverso](B33-C05.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C07 — Rechazo](B33-C07.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C09 — Variables antitéticas](B33-C09.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C11 — Estratificación](B33-C11.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C13 — Importance sampling](B33-C13.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C15 — Quasi Monte Carlo](B33-C15.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C17 — Intervalos](B33-C17.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C19 — Validación](B33-C19.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C21 — PRNG para simulación y seguridad](B33-C21.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C22 — Replicaciones independientes](B33-C22.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C23 — Error Monte Carlo](B33-C23.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C24 — Control de varianza por variables de control](B33-C24.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C25 — Muestreo por hipercubo latino](B33-C25.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C26 — Simulación de eventos discretos](B33-C26.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C27 — Muestreo de distribuciones multivariadas](B33-C27.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C28 — Estimación de eventos raros](B33-C28.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C29 — Importance sampling y pesos degenerados](B33-C29.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C30 — Intervalos de confianza de simulación](B33-C30.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C31 — Diseño de escenarios](B33-C31.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C32 — Verificación contra soluciones exactas](B33-C32.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C33 — Semillas y flujos paralelos](B33-C33.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C34 — Sensibilidad global](B33-C34.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C35 — Comparación de implementaciones](B33-C35.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
| [B33-C36 — Presupuesto computacional](B33-C36.md) | 📝 ficha (por desarrollar) | B19, B20, B27, B108 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción plantea la pregunta que la clase responde, su idea central, un ejemplo breve, lo que suele costar y sus conexiones. Todas las clases de este bloque son fichas por desarrollar: el temario está revisado, pero ninguna está escrita todavía por completo, y ninguna se considera completa sin revisión humana independiente.

### B33-C01 — Monte Carlo

La pregunta es cómo estimar una cantidad difícil de calcular repitiendo un experimento aleatorio. La idea central es que un valor esperado se aproxima con el promedio de muchas muestras: si puedes simular la variable, puedes estimar su media. El ejemplo clásico es lanzar dos dados virtuales muchas veces y contar la fracción de veces que suman siete. Con un millón de lanzamientos una ejecución dio 0,1669, muy cerca de un sexto. Lo que suele costar es aceptar que el resultado cambia de una ejecución a otra y que eso no es un fallo. Esta clase abre la puerta a todas las demás: de ella dependen el error, los intervalos y cada técnica de mejora.

### B33-C03 — Semillas

La pregunta es cómo repetir exactamente un experimento aleatorio. Un generador de números pseudoaleatorios no es azar auténtico: es una fórmula que, desde un punto de partida llamado semilla, produce una secuencia de apariencia aleatoria pero totalmente determinada. Con la misma semilla sale la misma secuencia. Por eso un resultado simulado es reproducible. El ejemplo cotidiano es una lista de reproducción en orden «aleatorio» que siempre suena igual si recuerdas la configuración inicial. Cuesta entender que fijar la semilla no resta rigor, sino que lo añade, siempre que no se escoja la semilla que mejor sale. Conecta con los PRNG de C21 y con los flujos paralelos de C33.

### B33-C05 — Muestreo inverso

La pregunta es cómo convertir números uniformes entre cero y uno en muestras de cualquier distribución. La idea es invertir la función de distribución acumulada: si F(x) es la probabilidad de quedar por debajo de x y U es uniforme, entonces F⁻¹(U) tiene la distribución deseada. Para la exponencial con tasa lambda, la inversa es menos el logaritmo de uno menos U, dividido entre lambda. Una media de cien mil muestras con lambda 0,5 dio 1,994, muy cerca del valor teórico 2. Cuesta recordar que no todas las distribuciones tienen inversa sencilla. Conecta con el rechazo de la clase siguiente, que cubre esos casos.

### B33-C07 — Rechazo

La pregunta es cómo muestrear una distribución cuando no sabemos invertir su función acumulada. La idea es proponer puntos con una distribución fácil y descartar los que caen fuera de la forma deseada, como lanzar dardos a un rectángulo y quedarse con los que caen bajo una curva. En un ejemplo guiado más abajo se muestrea la densidad 6x(1−x) con una envolvente de altura 1,5, y se acepta cerca del 67 % de los intentos. Lo que cuesta es elegir una envolvente ajustada: si es demasiado alta se desperdicia casi todo. Conecta con muestreo inverso, con importance sampling y con las distribuciones multivariadas.

### B33-C09 — Variables antitéticas

La pregunta es si se puede reducir el error sin aumentar el número de evaluaciones. La idea es emparejar cada muestra con su «espejo»: si usas U, usa también 1−U. Si la función es monótona, ambos extremos se compensan y el promedio fluctúa menos. Para estimar la media de e elevado a U, una ejecución con diez mil parejas bajó el error estándar de 0,0035 a 0,0006 frente a veinte mil muestras independientes. Cuesta ver cuándo no ayuda: con funciones que suben y bajan puede empeorar. Conecta con estratificación y con variables de control.

### B33-C11 — Estratificación

La pregunta es cómo evitar que el azar deje huecos o apelotone puntos. La idea es dividir el rango de la entrada en tramos, llamados estratos, y tomar muestras en cada uno. Es como encuestar a cada barrio en proporción a su tamaño en lugar de confiar en que el sorteo los cubra a todos. Con diez estratos de cien muestras, estimar la media de e elevado a U dio un error de 0,0012, frente a 0,018 con mil muestras sin estratos en la misma comparación. Cuesta elegir los estratos y repartir el esfuerzo. Conecta con el hipercubo latino y con la validación.

### B33-C13 — Importance sampling

La pregunta es cómo estimar bien probabilidades pequeñas o zonas poco visitadas. La idea es muestrear donde ocurre lo interesante y corregir con pesos, que son cocientes entre la densidad real y la de muestreo. Es como entrevistar con más frecuencia a un grupo poco numeroso y luego dar a cada respuesta el peso que le corresponde. Para la cola de una normal más allá de 4, el método simple casi no ve ningún caso. Lo que cuesta es escoger una buena distribución de muestreo y vigilar los pesos. Conecta con eventos raros y con pesos degenerados.

### B33-C15 — Quasi Monte Carlo

La pregunta es si usar puntos que no son aleatorios puede estimar mejor que los aleatorios. La idea es sustituir el azar por secuencias deterministas, llamadas de baja discrepancia, que reparten los puntos de manera pareja en el espacio. Para estimar pi con la secuencia de Van der Corput en bases 2 y 3, con 100.000 puntos el error fue de 0,0005, y con la misma cantidad de puntos aleatorios fue de 0,003 en una ejecución. Cuesta que el error ya no se estima con la fórmula habitual. Conecta con estratificación y con las dimensiones altas.

### B33-C17 — Intervalos

La pregunta es cómo expresar la incertidumbre de una estimación en forma de rango. La idea es construir un intervalo alrededor del estimador, usando el error estándar y el teorema central del límite: aproximadamente, estimador más o menos 1,96 errores estándar da un intervalo del 95 %. Con 10.000 lanzamientos de dados salió 0,1676 y un intervalo de 0,1603 a 0,1749, que contiene al valor exacto 0,1667. Cuesta interpretarlo bien: no dice que el valor verdadero esté dentro con 95 % de probabilidad en esta ejecución. Conecta con replicaciones y con el error de Monte Carlo.

### B33-C19 — Validación

La pregunta es cómo saber si el programa simula lo que creemos que simula. La idea es contrastar con casos donde la respuesta se conoce, con límites extremos y con propiedades que deben cumplirse siempre. Un simulador de dos dados que no da casi un sexto para la suma siete tiene un error de código, no de azar. Es la versión de «probar el termómetro en agua con hielo». Cuesta tomarse el tiempo de hacerlo cuando el resultado parece razonable. Conecta con la verificación frente a soluciones exactas de C32 y con la comparación de implementaciones de C35.

### B33-C21 — PRNG para simulación y seguridad

La pregunta es si cualquier generador de números aleatorios sirve para todo. La respuesta es no: hay generadores buenos para simular y otros diseñados para ser impredecibles ante un adversario. El estándar de Python para simulación es una elección razonable para muestreo, pero no para generar claves o fichas secretas, que requieren un módulo pensado para seguridad. La idea central es que se pide cosas distintas: uniformidad y rapidez en un caso, impredecibilidad en el otro. Cuesta recordar que reproducibilidad y secreto chocan. Conecta con semillas y con flujos paralelos.

### B33-C22 — Replicaciones independientes

La pregunta es cómo obtener un error fiable cuando las salidas de una simulación están correlacionadas. La idea es ejecutar la simulación completa varias veces con semillas distintas e independientes, y tratar cada resultado global como una observación. En el ejemplo, diez replicaciones de mil lanzamientos dieron medias entre 0,145 y 0,183, con media 0,1674 y error estándar de 0,0042. Cuesta decidir cuántas replicaciones y cuánta longitud de cada una. Conecta con intervalos, con eventos discretos y con la comparación de alternativas.

### B33-C23 — Error Monte Carlo

La pregunta es qué tamaño tiene el error y de qué depende. La idea central es que el error típico de un promedio es sigma entre raíz de n, donde sigma es la desviación típica de una muestra y n el número de repeticiones. Por eso, cien veces más muestras dan solo diez veces menos error. Para estimar 1/6 con medio milésimo de semiancho de intervalo hacen falta unas 533.000 repeticiones. Cuesta aceptar que el coste crece tanto. Conecta con todas las técnicas de reducción de varianza y con el presupuesto computacional.

### B33-C24 — Control de varianza por variables de control

La pregunta es cómo aprovechar una cantidad cuyo valor exacto conocemos para corregir una estimación. La idea es restar a nuestro estimador la desviación que observamos en esa cantidad conocida y que está correlacionada con él. Si estimas el tiempo de un proceso complejo y conoces la media exacta de uno simplificado, la diferencia entre lo observado y lo sabido te dice cuánto te has desviado. Cuesta elegir una variable de control muy correlacionada. Conecta con antitéticas y con regresión.

### B33-C25 — Muestreo por hipercubo latino

La pregunta es cómo repartir pocos puntos de manera pareja en muchas dimensiones. La idea es dividir cada variable en tramos iguales y colocar exactamente un punto en cada tramo de cada variable, mezclando los emparejamientos al azar. Es como llenar un tablero de ajedrez con torres que no se atacan. Es muy útil cuando evaluar el modelo es caro. Cuesta que no garantiza buena cobertura conjunta, solo en cada eje. Conecta con estratificación, con sensibilidad global y con diseño de escenarios.

### B33-C26 — Simulación de eventos discretos

La pregunta es cómo simular sistemas donde las cosas pasan en instantes sueltos: llegadas, servicios, averías. La idea es mantener un reloj y una lista de eventos futuros, y saltar de evento en evento en lugar de avanzar en pasos fijos. Piensa en la cola de una ventanilla: llega alguien, empieza el servicio, termina, llega otro. Cuesta organizar bien la lista de eventos y las colas. Conecta con muestreo de distribuciones, con replicaciones y con diseño de escenarios.

### B33-C27 — Muestreo de distribuciones multivariadas

La pregunta es cómo generar varias variables que no son independientes entre sí. La idea es construir la dependencia paso a paso, por ejemplo muestreando una variable y luego la otra dada la primera, o transformando variables independientes con una matriz que imponga la correlación. Dos alturas de hermanos no se simulan como dos sorteos separados. Cuesta ver que la correlación no lo dice todo sobre la dependencia. Conecta con muestreo inverso, rechazo y eventos discretos.

### B33-C28 — Estimación de eventos raros

La pregunta es cómo estimar probabilidades muy pequeñas sin gastar millones de simulaciones. La idea es que, si el evento ocurre una vez cada cien mil intentos, la simulación simple casi nunca lo ve, y su error relativo es enorme. Para la cola de una normal más allá de 4, con valor exacto 0,0000317, cien mil muestras simples dieron 0,00002, con error relativo teórico cercano al 56 %. Cuesta aceptar que «no vi ninguno» no significa «imposible». Conecta con importance sampling y con pesos degenerados.

### B33-C29 — Importance sampling y pesos degenerados

La pregunta es qué pasa cuando unos pocos pesos dominan la suma y el estimador se vuelve inestable. La idea es que una mala distribución de muestreo produce algunos pesos gigantes y muchos casi nulos, de modo que la estimación depende de unas pocas muestras. Se vigila con el tamaño efectivo de muestra y con la varianza de los pesos. Cuesta detectarlo porque el promedio puede parecer razonable. Conecta con eventos raros y con intervalos.

### B33-C30 — Intervalos de confianza de simulación

La pregunta es cómo construir intervalos fiables cuando el estimador no es un simple promedio de observaciones independientes. La idea es usar replicaciones, lotes de observaciones o remuestreo para estimar la variabilidad real. Cuando las salidas están correlacionadas, el error estándar ingenuo es demasiado optimista. Cuesta formar lotes largos sin perder demasiada información. Conecta con replicaciones, con intervalos de C17 y con el error de Monte Carlo.

### B33-C31 — Diseño de escenarios

La pregunta es qué casos conviene simular y cómo organizarlos. La idea es decidir qué entradas varían, en qué rangos y con qué combinación, en lugar de probar cualquier cosa al azar. Un escenario es un conjunto coherente de supuestos, como «demanda alta y servicio lento». Cuesta evitar el sesgo de elegir solo los escenarios cómodos. Conecta con hipercubo latino, sensibilidad global y presupuesto computacional.

### B33-C32 — Verificación contra soluciones exactas

La pregunta es cómo comprobar que un método funciona cuando existe una respuesta cerrada. La idea es probar el simulador en problemas pequeños cuya solución exacta conoces y verificar que la diferencia es compatible con el error estimado. Es como calibrar una balanza con una pesa certificada. En el bloque se contrasta, por ejemplo, la suma siete de dos dados con el valor exacto 1/6. Cuesta recordar que una coincidencia en un caso fácil no garantiza lo mismo en uno difícil. Conecta con validación y con comparación de implementaciones.

### B33-C33 — Semillas y flujos paralelos

La pregunta es cómo repartir una simulación entre varios procesos sin que repitan o correlacionen sus números. La idea es dar a cada proceso un flujo independiente, derivado de una semilla maestra de manera controlada, en lugar de «semilla 1, semilla 2, semilla 3», que puede producir secuencias relacionadas. Cuesta entender que el resultado debe ser el mismo con uno o con ocho procesos. Conecta con semillas, PRNG y presupuesto computacional.

### B33-C34 — Sensibilidad global

La pregunta es qué entradas del modelo influyen más en el resultado. La idea es variar todas las entradas a la vez en sus rangos completos, no una por una alrededor de un punto, y medir cuánta varianza de la salida explica cada una. Cuesta distinguir interacciones de efectos aislados. Conecta con hipercubo latino, diseño de escenarios y variables de control.

### B33-C35 — Comparación de implementaciones

La pregunta es cómo saber si dos programas distintos simulan lo mismo. La idea es compararlos con las mismas semillas cuando se puede, con replicaciones independientes cuando no, y con tolerancias que reconozcan el error estadístico. Un cambio de lenguaje o de biblioteca no debe cambiar las conclusiones. Cuesta separar diferencias reales de ruido. Conecta con validación, con verificación y con reproducibilidad numérica de B108.

### B33-C36 — Presupuesto computacional

La pregunta es cuánto cálculo gastar y cómo repartirlo. La idea es que el error depende del tiempo disponible: con un presupuesto fijo, una técnica que reduce la varianza a la mitad vale lo mismo que duplicar las muestras, siempre que no cueste el doble de tiempo. Cuesta medir el coste real, no solo el número de muestras. Conecta con error de Monte Carlo, reducción de varianza y flujos paralelos.

## Conceptos clave paso a paso

### Una simulación es un experimento sobre un modelo

Antes de escribir una línea de código conviene distinguir tres cosas. Está el sistema real, que no controlamos. Está el modelo, que es una descripción simplificada de ese sistema con reglas y probabilidades. Y está la simulación, que es la ejecución repetida del modelo. Una simulación solo responde preguntas sobre el modelo. Si el modelo es pobre, el resultado será preciso y falso a la vez. Por eso el bloque insiste tanto en la validación: de nada sirve estimar con tres cifras exactas una cantidad que el modelo describe mal.

La analogía es un túnel de viento. Se prueba una maqueta, no el avión. Los datos son fiables sobre la maqueta, y valen para el avión en la medida en que la maqueta se le parezca. El límite de la analogía está en que, en un túnel, la maqueta es física y sus defectos se ven. En una simulación los defectos del modelo viven en el código y son invisibles si no se buscan.

### La idea de Monte Carlo: promediar para estimar

Supón que quieres conocer el valor esperado de una variable aleatoria X, que llamamos mu. Si sabes generar muchas copias independientes de X, digamos X₁, X₂ hasta Xₙ, el promedio de esas copias es un buen candidato. Ese promedio se llama estimador de Monte Carlo. La ley de los grandes números, que viste en B27, asegura que el promedio se acerca a mu cuando n crece. No dice a qué velocidad. Esa velocidad la da el teorema central del límite.

Una probabilidad es un caso particular. Si A es un suceso, la probabilidad de A es el valor esperado de una variable que vale uno cuando ocurre A y cero cuando no. Promediar esa variable es lo mismo que contar la fracción de veces que ocurre A. Así, estimar la probabilidad de que dos dados sumen siete es contar sietes y dividir entre el total de lanzamientos. También sirve para áreas: el área de una figura dentro de un cuadrado es la fracción de puntos aleatorios que caen dentro, multiplicada por el área del cuadrado. Esa es la famosa estimación de pi con puntos dentro de un cuarto de círculo.

### Cuánto error hay: la raíz de n

El error típico de un promedio de n observaciones independientes con desviación típica sigma es sigma dividido entre la raíz cuadrada de n. A esa cantidad se la llama error estándar. No es el error máximo: es el tamaño típico de la desviación. Con una probabilidad de aproximadamente 95 %, el estimador queda a menos de 1,96 errores estándar del valor verdadero.

Para una probabilidad p estimada por frecuencia, sigma es la raíz de p por uno menos p. Si p vale un sexto, sigma es unos 0,373. Con cien lanzamientos el error estándar es unos 0,037; con diez mil, unos 0,0037; con un millón, unos 0,00037. Es lo que muestra la segunda figura. Cada vez que se multiplica n por cien, el error se divide entre diez.

La consecuencia práctica es incómoda. Para ganar una cifra decimal hay que gastar cien veces más. Todas las técnicas de reducción de varianza que verás intentan cambiar esa situación, no reduciendo n, sino reduciendo sigma. Si sigma baja a la mitad, el error baja a la mitad sin gastar una repetición más. Reducir la varianza a la mitad equivale a duplicar el número de muestras.

### El generador y la semilla

Los ordenadores no tienen dados. Tienen algoritmos que, a partir de un estado interno, calculan el número siguiente. La secuencia parece aleatoria, pasa pruebas estadísticas de uniformidad e independencia, pero está completamente determinada por el estado inicial. Ese estado inicial se llama semilla. Por eso se habla de números pseudoaleatorios.

La semilla es una bendición para la ciencia. Permite repetir un experimento, depurar un error que aparece solo a veces y comparar dos métodos con las mismas muestras. Pero trae dos trampas. La primera es probar muchas semillas y quedarse con la que da el resultado deseado. Eso es manipular el experimento sin decirlo. La segunda es usar semillas «consecutivas» sin pensar, que en ciertos generadores producen flujos poco independientes. Para eso existen las técnicas de la clase de flujos paralelos.

Hay otra distinción que la clase de PRNG para simulación y seguridad subraya. Un generador pensado para simular se juzga por su uniformidad, su largo periodo y su velocidad. Un generador pensado para seguridad se juzga por su impredecibilidad ante quien quiera adivinar el siguiente valor. Reproducir la secuencia de un simulador es una virtud. Reproducir la de una clave secreta es un desastre. No se mezclan.

### Cómo se produce una muestra de una distribución

Los generadores entregan números uniformes entre cero y uno. De ahí hay que llegar a una exponencial, una normal o cualquier otra distribución. Hay tres caminos principales.

El primero es el muestreo inverso. Si F es la función de distribución acumulada, que da la probabilidad de quedar por debajo de cada valor, entonces tomar un uniforme U y calcular la inversa de F en U da una variable con distribución F. La intuición: U es un percentil elegido al azar, y la inversa traduce ese percentil al valor correspondiente. Funciona muy bien cuando la inversa tiene fórmula.

El segundo es el rechazo. Se propone un valor con una distribución sencilla y se acepta o se descarta con una probabilidad calculada para que los aceptados sigan la forma buscada. No necesita inversa, solo poder evaluar la densidad y encontrar una envolvente. El precio es el desperdicio: la fracción de aceptados es uno entre la altura de la envolvente, cuando la densidad está normalizada.

El tercero es construir la distribución a partir de otras. Una binomial es una suma de ensayos de Bernoulli, una suma de uniformes sirve para aproximar otras formas, y una multivariada se arma por pasos. Lo veremos en la clase de distribuciones multivariadas.

### Reducir la varianza: la gran familia de trucos

Si el coste del error es sigma sobre raíz de n, hay dos palancas: aumentar n o reducir sigma. Las técnicas de reducción de varianza actúan sobre sigma. Todas comparten una idea: introducir información sobre el problema para que las muestras sean más informativas que las puramente aleatorias.

Las variables antitéticas usan parejas de muestras negativamente correlacionadas. La estratificación obliga a que cada tramo del espacio reciba muestras. El hipercubo latino hace lo mismo en varias dimensiones. Las variables de control restan una desviación conocida. El importance sampling concentra las muestras donde importa y corrige con pesos. Las secuencias cuasi aleatorias sustituyen el azar por reparto uniforme determinista.

Un principio ordena esta familia: no hay truco gratis. Cada técnica ayuda en cierta clase de problemas y puede no ayudar, o incluso perjudicar, en otra. Además, cada una tiene un coste de programación y de ejecución. Una técnica que reduce la varianza al 30 % pero cuesta cuatro veces más tiempo por muestra es una mala inversión. Por eso la clase de presupuesto computacional mide el error por unidad de tiempo, no por muestra.

### Eventos raros: cuando el azar no basta

Supón que el suceso que te interesa ocurre una vez cada cien mil intentos. Con mil simulaciones casi seguro que no verás ninguno, y concluirías erróneamente que la probabilidad es cero. Con un millón verías unos diez, y tu estimación tendría un error relativo grande. El error relativo, que es el error entre el valor estimado, crece cuando la probabilidad baja.

El remedio es cambiar la forma de muestrear para que el suceso raro ocurra a menudo, y compensar el cambio con pesos. Eso es el importance sampling aplicado a eventos raros. El riesgo es que los pesos se vuelvan muy desiguales. Cuando unos pocos concentran casi toda la suma, el estimador es frágil. Se llama degeneración de pesos, y se detecta con el tamaño efectivo de muestra.

### Confianza y validación: dos preguntas distintas

El intervalo de confianza contesta a «¿cuánto ruido estadístico hay en este número?». La validación contesta a «¿estoy simulando lo correcto?». Son preguntas diferentes y una no sustituye a la otra. Un intervalo estrechísimo alrededor de un valor equivocado es perfectamente posible si el programa tiene un error. La verificación contra soluciones exactas, la comparación entre implementaciones y las comprobaciones de casos extremos atacan la segunda pregunta. Los intervalos y las replicaciones atacan la primera.

Hay un caso de confusión común: creer que, al repetir la simulación con otras semillas y obtener resultados parecidos, ya está validada. Eso solo muestra estabilidad, no corrección. Un código con un error sistemático da con todas las semillas el mismo resultado equivocado.

### Dependencia, escenarios y sensibilidad

Los problemas reales tienen varias entradas que se relacionan. Simular bien exige respetar esa dependencia, y eso es el muestreo multivariado. Cuando el sistema evoluciona en el tiempo con sucesos puntuales, se usa la simulación de eventos discretos. Cuando hay muchas entradas inciertas, se diseñan escenarios y se mide con la sensibilidad global cuáles importan más. Estas tres ideas convierten la técnica de Monte Carlo en una herramienta de análisis de modelos.

La sensibilidad global merece una explicación aparte porque cambia la manera de preguntar. En lugar de mover una entrada cada vez y dejar las demás quietas, se mueven todas a la vez dentro de sus rangos plausibles y se mira qué parte de la variabilidad del resultado se debe a cada una. La diferencia importa cuando hay interacciones: dos entradas que solo influyen juntas parecen irrelevantes por separado.

## Ejemplos guiados

Todos los números de esta sección se obtuvieron ejecutando el código que se muestra. Si usas la misma versión de Python y las mismas semillas, deberías ver las mismas cifras.

### Ejemplo 1: estimar la probabilidad de sacar siete y su error

Queremos estimar la probabilidad de que dos dados sumen siete. Sabemos que el valor exacto es 6/36, es decir 1/6 o 0,16667, y lo usaremos para comprobar. El plan: lanzar n parejas de dados, contar cuántas suman siete, dividir. Después calcular el error estándar con la raíz de p por uno menos p entre n, donde p es la frecuencia observada, y el intervalo de 1,96 errores estándar a cada lado.

```python
import random, math
r = random.Random(2024)
for n in (100, 10000, 1000000):
    k = sum(1 for _ in range(n) if r.randint(1,6) + r.randint(1,6) == 7)
    p = k / n
    se = math.sqrt(p * (1 - p) / n)
    print(n, k, p, se, p - 1.96*se, p + 1.96*se)
```

Resultados: con n igual a 100 salieron 18 sietes, p igual a 0,18, error estándar 0,0384 e intervalo de 0,105 a 0,255. Con 10.000 salieron 1.676, p igual a 0,1676, error estándar 0,00374 e intervalo de 0,1603 a 0,1749. Con un millón salieron 166.895, p igual a 0,166895, error estándar 0,000373 e intervalo de 0,16616 a 0,16763.

Mira lo que ocurre. Los tres intervalos contienen el valor exacto 0,16667. El primero es tan ancho que apenas informa: va de un diez por ciento a un veinticinco. El segundo ya acota a una centésima. El tercero fija la tercera cifra decimal. Y el error se redujo de 0,038 a 0,00037 al multiplicar n por diez mil, es decir, cien veces menos error con diez mil veces más trabajo, porque la raíz de diez mil es cien. Esa es la ley de la raíz cuadrada en una tabla de tres filas.

### Ejemplo 2: muestreo inverso de una exponencial

Una exponencial con tasa lambda igual a 0,5 modela, por ejemplo, tiempos de espera con media dos unidades. Su función acumulada es F(x) igual a uno menos e elevado a menos lambda por x. Despejando x en la ecuación u igual a F(x) se obtiene x igual a menos el logaritmo de uno menos u, dividido entre lambda. Esa fórmula transforma cada uniforme en una muestra.

```python
import random, math
r = random.Random(11)
lam = 0.5
xs = [-math.log(1 - r.random()) / lam for _ in range(100000)]
print(sum(xs)/len(xs), sum(x > 3 for x in xs)/len(xs), math.exp(-1.5))
```

Con cien mil muestras la media fue 1,994, cerca del valor teórico 1 entre lambda, que es 2. La fracción de muestras por encima de 3 fue 0,2224, y el valor exacto es e elevado a menos 1,5, es decir 0,2231. La diferencia, de unos siete diezmilésimos, es compatible con el error estándar esperado, que ronda 0,0013. Observa que usamos uno menos u en lugar de u: ambos funcionan porque si u es uniforme también lo es uno menos u, pero el primero evita calcular el logaritmo de cero en el caso extremo en que u valga cero.

### Ejemplo 3: rechazo con una densidad concreta

Queremos muestras de la densidad f(x) igual a 6 por x por uno menos x, en el intervalo de cero a uno. Su máximo es 1,5 en x igual a 0,5. La envolvente más simple es un rectángulo de altura M igual a 1,5. El procedimiento: se sortea x uniforme, se sortea u uniforme, y se acepta x si u por 1,5 es menor o igual que f(x). Si no, se descarta y se repite.

```python
import random, statistics as st
r = random.Random(5); acc = []; tot = 0
while len(acc) < 50000:
    x = r.random(); u = r.random(); tot += 1
    if u * 1.5 <= 6 * x * (1 - x):
        acc.append(x)
print(len(acc)/tot, st.mean(acc), st.pvariance(acc))
```

Se aceptó el 66,9 % de los intentos, cerca del valor teórico 1 entre 1,5, que es 66,7 %. La media fue 0,5003, esperada 0,5. La varianza fue 0,05036, y el valor exacto es 0,05. La lectura pedagógica es doble. Primero, el método funciona sin invertir nada. Segundo, el coste se ve en la tasa de aceptación: con una envolvente de altura 3 se habría aceptado solo un tercio de los intentos, gastando el doble de intentos sin ganar exactitud.

### Ejemplo 4: variables antitéticas

Queremos estimar la media de e elevado a U, con U uniforme entre cero y uno. El valor exacto es e menos uno, es decir 1,71828. Compararemos dos estrategias con el mismo número de evaluaciones de la función: 20.000 muestras independientes frente a 10.000 parejas formadas por U y uno menos U, promediando los dos valores de cada pareja.

```python
import random, math, statistics as st
n = 10000
r = random.Random(3)
us = [r.random() for _ in range(2*n)]
plain = [math.exp(u) for u in us]
anti = [(math.exp(u) + math.exp(1-u))/2 for u in us[:n]]
print(st.mean(plain), st.stdev(plain)/math.sqrt(2*n))
print(st.mean(anti), st.stdev(anti)/math.sqrt(n))
```

El método simple dio 1,7191 con error estándar 0,00348. El método antitético dio 1,7181 con error estándar 0,00063. Con el mismo coste, el error se redujo unas 5,5 veces. La razón es que e elevado a u es una función creciente: cuando U es pequeña, uno menos U es grande, y los valores de la función se compensan dentro de cada pareja. La varianza de cada término bajó de 0,2416 a 0,0039. Ese ejemplo es favorable. Con una función que sube y baja, como un seno completo, la compensación no existiría y el truco no ayudaría.

### Ejemplo 5: importance sampling en una cola

Queremos la probabilidad de que una variable normal estándar supere 4. El valor exacto, calculado con la función de error complementaria, es 0,0000316712, es decir, unas treinta y dos millonésimas. El método simple con cien mil muestras da 0,00002, porque solo dos de cien mil cayeron por encima de 4. El error relativo teórico del método simple con ese n es de 56 %.

Con importance sampling se muestrea de una normal centrada en 4 en lugar de en 0. Cada muestra y se pondera con el cociente entre la densidad original y la nueva, que para estas dos normales vale e elevado a menos 4y más 8, y solo cuentan las muestras mayores que 4.

```python
import random, math, statistics as st
r = random.Random(9); n = 100000
w = []
for _ in range(n):
    y = r.gauss(4, 1)
    w.append(math.exp(-4*y + 8) if y > 4 else 0.0)
print(st.mean(w), st.stdev(w)/math.sqrt(n))
```

El resultado fue 0,0000315744 con error estándar de 0,00000021, es decir, un error relativo de unos 0,7 %. Con las mismas cien mil muestras, el error pasó de casi 56 % a menos del 1 %. La lección no es que el método sea siempre mejor, sino que es decisivo cuando el evento es raro y se elige una distribución de muestreo razonable. Si se hubiera centrado en 8 en lugar de 4, los pesos habrían sido muy desiguales y el estimador, inestable.

### Ejemplo 6: estratificar y puntos cuasi aleatorios

Para la misma media de e elevado a U se dividió el intervalo cero-uno en 10 estratos de 100 muestras cada uno. En cada estrato se tomaron valores uniformes dentro del tramo. El promedio ponderado dio una desviación respecto al valor exacto de 0,0012 con una semilla, frente a 0,0177 con mil muestras simples y la misma semilla. Es un solo experimento, no una garantía, pero ilustra por qué asegurar la cobertura ayuda.

Para pi, con el cuarto de círculo en el cuadrado unidad, las secuencias de Van der Corput en bases 2 y 3 con 100, 1.000, 10.000 y 100.000 puntos dieron errores de 0,098, 0,0064, 0,0032 y 0,00049. Con puntos pseudoaleatorios y una semilla, los errores fueron 0,058, 0,0136, 0,0040 y 0,0030. Con pocos puntos no hay ganador claro; con muchos, la secuencia ordenada tiende a ganar. Una advertencia: el error de la secuencia determinista no se mide con la fórmula de la raíz de n, y comparar una sola ejecución del método aleatorio con una secuencia fija es solo ilustración.

### Ejemplo 7: cuántas muestras hacen falta

Quieres estimar el sietes de dos dados con un intervalo de semiancho 0,001. El semiancho es 1,96 por la raíz de p por uno menos p entre n. Despejando, n es 1,96 al cuadrado por p por uno menos p, entre 0,001 al cuadrado. Con p igual a 1/6 sale unas 533.556 repeticiones. Si quisieras 0,0001, necesitarías cien veces más: más de 53 millones. Calcular n antes de simular evita dos errores opuestos: quedarse corto y publicar un intervalo tan ancho que no dice nada, o pasarse y gastar tiempo en precisión que nadie necesita.

## Errores frecuentes y malentendidos

El primer error es creer que más muestras siempre arreglan todo. Más muestras reducen el ruido estadístico, pero no corrigen un modelo equivocado ni un código con fallos. Un sesgo no se diluye con más repeticiones: se vuelve más seguro de sí mismo.

El segundo es dar un resultado sin error. Decir «la probabilidad es 0,167» no informa. Decir «0,167 con error estándar 0,004» sí. Siempre que presentes un estimador, presenta su incertidumbre y el número de muestras.

El tercero es confundir una semilla con una solución. Fijar la semilla da reproducibilidad, no corrección. Y es un error serio probar semillas hasta que salga lo que se quería ver.

El cuarto es olvidar que el intervalo del 95 % es una propiedad del procedimiento. Si repitieras el procedimiento muchas veces, alrededor del 95 % de los intervalos contendrían el valor verdadero. No es una afirmación sobre la probabilidad de este intervalo concreto.

El quinto es tratar observaciones dependientes como independientes. En simulaciones de colas, por ejemplo, el tiempo de espera del cliente siguiente depende del anterior. Calcular el error estándar como si fueran independientes lo subestima. Las replicaciones independientes y los lotes existen para eso.

El sexto es usar el generador equivocado para el propósito. Un generador de simulación no sirve para claves secretas, y un generador criptográfico no se usa para reproducir experimentos.

El séptimo es aplicar una reducción de varianza sin medirla. Una técnica que debería ayudar puede empeorar si el supuesto no se cumple. Mide siempre la varianza antes y después, con el mismo coste.

El octavo es tomar el valor cero por imposibilidad. Si en cien mil simulaciones no apareció un suceso, la estimación puntual es cero, pero el intervalo razonable no excluye una probabilidad pequeña. Con eventos raros hay que estimar de otra manera.

El noveno es dejar que unos pocos pesos dominen. En importance sampling, un resultado que depende de unas pocas muestras es frágil aunque el promedio parezca razonable. Inspecciona los pesos máximos y el tamaño efectivo de muestra.

El décimo es creer que la simulación prueba. Una simulación puede refutar una conjetura si encuentra un contraejemplo, pero no demuestra una afirmación general. Que mil millones de casos cumplan una propiedad no es una demostración.

El undécimo es olvidar el coste. Medir solo el número de muestras oculta que una técnica puede tardar mucho más por muestra. Compara siempre a igualdad de tiempo de cálculo.

El duodécimo es mezclar el eje del tiempo del modelo con el tiempo de cálculo. En eventos discretos, el reloj simulado no avanza a la par que el reloj del ordenador. Confundirlos produce informes absurdos sobre «cuánto tarda» el sistema.

## Glosario bilingüe

- **Simulación / simulation**: ejecución repetida de un modelo con entradas aleatorias para estudiar su comportamiento.
- **Monte Carlo / Monte Carlo method**: familia de métodos que estiman cantidades promediando muestras aleatorias.
- **Estimador / estimator**: fórmula o procedimiento que produce una estimación a partir de datos o muestras.
- **Error estándar / standard error**: desviación típica de un estimador; mide su variabilidad de una ejecución a otra.
- **Intervalo de confianza / confidence interval**: rango construido con un procedimiento que cubre el valor verdadero con una frecuencia dada.
- **Semilla / seed**: valor inicial que determina la secuencia de un generador pseudoaleatorio.
- **Generador pseudoaleatorio / pseudorandom number generator (PRNG)**: algoritmo que produce secuencias de apariencia aleatoria de forma determinista.
- **Muestreo inverso / inverse transform sampling**: método que transforma uniformes aplicando la inversa de la función acumulada.
- **Muestreo por rechazo / rejection sampling**: método que acepta o descarta propuestas para obtener una distribución objetivo.
- **Variables antitéticas / antithetic variates**: parejas de muestras negativamente correlacionadas que reducen la varianza.
- **Estratificación / stratified sampling**: reparto de las muestras entre tramos del espacio de entrada.
- **Importance sampling / importance sampling**: muestreo desde otra distribución, corrigiendo con pesos.
- **Peso de importancia / importance weight**: cociente entre la densidad objetivo y la de muestreo.
- **Tamaño efectivo de muestra / effective sample size**: número de muestras independientes equivalentes tras ponderar.
- **Cuasi Monte Carlo / quasi-Monte Carlo**: uso de secuencias deterministas de baja discrepancia en lugar de aleatorias.
- **Discrepancia / discrepancy**: medida de lo desigual que es el reparto de un conjunto de puntos.
- **Variable de control / control variate**: cantidad con media conocida usada para corregir un estimador.
- **Hipercubo latino / Latin hypercube sampling**: muestreo con un punto por tramo de cada variable.
- **Replicación / replication**: ejecución completa e independiente de la simulación.
- **Evento discreto / discrete event**: suceso que ocurre en un instante concreto y cambia el estado del sistema.
- **Evento raro / rare event**: suceso de probabilidad muy pequeña.
- **Escenario / scenario**: conjunto coherente de supuestos de entrada.
- **Sensibilidad global / global sensitivity analysis**: estudio de cuánta variabilidad de la salida se debe a cada entrada.
- **Validación / validation**: comprobación de que el modelo representa lo que se quiere estudiar.
- **Verificación / verification**: comprobación de que el programa implementa correctamente el modelo.
- **Reproducibilidad / reproducibility**: capacidad de repetir un resultado con los mismos datos, código y semilla.
- **Flujo aleatorio / random stream**: secuencia independiente de números derivada de una semilla maestra.

## Al terminar podrás

Al terminar el bloque deberías ser capaz de estimar una probabilidad o un valor esperado con Monte Carlo y de presentar siempre el error estándar y un intervalo. Deberías poder fijar y anotar semillas, y explicar con tus palabras la diferencia entre un generador para simular y uno para seguridad.

Podrás generar muestras de una distribución con muestreo inverso cuando exista inversa, con rechazo cuando no, y decidir cuál usar. Sabrás calcular cuántas repeticiones necesitas para una precisión dada, y reconocer qué técnica de reducción de varianza encaja con cada problema, desde las antitéticas hasta el importance sampling.

También podrás distinguir validar de verificar, contrastar un simulador con soluciones exactas, comparar dos implementaciones con tolerancias razonables, y repartir una simulación entre procesos sin romper la independencia. Y, quizá lo más valioso, podrás leer una conclusión basada en simulación con ojo crítico: preguntarás cuántas muestras hubo, qué semilla, qué error y con qué se comparó.

## El hilo entre las clases

Si hubiera que resumir el bloque en una sola idea, sería esta: una simulación es una medida, y toda medida lleva su incertidumbre. De esa frase salen casi todas las clases.

Empieza con Monte Carlo, que enseña a medir promediando. Las semillas y los generadores aseguran que la medida se pueda repetir. El muestreo inverso y el rechazo permiten medir cualquier distribución. El error de Monte Carlo y los intervalos dicen cuánta confianza merece la medida. A partir de ahí, el bloque se bifurca en dos preguntas.

La primera es cómo medir mejor con el mismo esfuerzo. Aquí entran las antitéticas, la estratificación, las variables de control, el hipercubo latino, el cuasi Monte Carlo y el importance sampling, con su versión para eventos raros y sus pesos degenerados. Todas atacan la misma fórmula de error, cada una por un flanco.

La segunda es cómo saber que la medida es correcta. Aquí entran la validación, la verificación contra soluciones exactas, la comparación de implementaciones, las replicaciones independientes y los intervalos más cuidadosos. Todas atacan el riesgo de que el número, aunque preciso, sea falso.

Cuando ambas preguntas están controladas, el bloque amplía el alcance. Los eventos discretos y las distribuciones multivariadas permiten modelar sistemas más realistas. El diseño de escenarios y la sensibilidad global organizan el estudio de muchas entradas. Los flujos paralelos y el presupuesto computacional resuelven la parte práctica de ejecutar todo con recursos limitados.

Hacia atrás, el hilo conecta con B19 y B20 por las distribuciones, con B27 por los teoremas límite y con B108 por la reproducibilidad numérica. Hacia delante, sirve de base a los bloques que evalúan alternativas en presencia de ruido, como B32 y B34. Cuando en esos bloques aparezca una estimación por simulación, el lector de este bloque sabrá qué preguntarle.

## Debates abiertos y límites

La simulación tiene límites que conviene reconocer con serenidad. El primero es que no demuestra. Un resultado simulado es evidencia numérica sobre un modelo. Hay problemas en los que una prueba matemática es lo único que da certeza, y la simulación puede, como mucho, orientar la búsqueda de contraejemplos.

El segundo límite es la fe en el modelo. Un simulador impecable de un modelo irreal produce conclusiones impecablemente irreales. Cuánto detalle poner en un modelo es un debate permanente: más detalle suele significar más parámetros inciertos, y a veces un modelo simple y transparente informa mejor que uno complejo y opaco.

Un tercer debate es el de los generadores. Existen muchos algoritmos con distintas propiedades, y la comunidad discute cuáles son más recomendables, cuánto importa el periodo largo y cómo probar la calidad estadística. Ningún conjunto de pruebas demuestra que un generador sea perfecto; solo detecta defectos. Tampoco hay que obsesionarse: para casi todos los usos didácticos, un generador moderno de una biblioteca estándar es más que suficiente.

El cuarto es el equilibrio entre aleatorio y determinista. El cuasi Monte Carlo puede ganar en problemas suaves y de pocas dimensiones efectivas, pero pierde ventaja en otros, y su error no se mide de la misma forma. Se discute cuándo conviene y cómo estimar su incertidumbre, por ejemplo con versiones aleatorizadas. La respuesta depende del problema.

El quinto tiene que ver con la inteligencia artificial y el cálculo cuántico. Ninguno puede predecir el resultado de un sorteo genuinamente aleatorio, y una simulación tampoco. Una simulación de un sorteo describe la distribución de resultados posibles, no el próximo resultado. Quien prometa lo contrario vende algo que no existe.

El sexto es ético y práctico: el uso responsable. Las simulaciones se usan para tomar decisiones que afectan a personas. Documentar supuestos, semillas, versiones y limitaciones no es burocracia, es la parte que permite a otros revisar y corregir. Esta es una guía didáctica con datos ficticios; en un uso real habría que consultar fuentes primarias, normas aplicables y asesoramiento especializado en cada caso.

Por último, quedan preguntas abiertas legítimas sobre cuánto se debe simular. Siempre se puede añadir otra replicación. Cuándo parar es una decisión que combina precisión requerida, coste y consecuencias del error, y no tiene respuesta universal.

## Cómo estudiar el bloque

Recorre las clases en el orden de la secuencia, no en el de los números. El orden propuesto va de la idea al error, y de ahí a las técnicas de mejora. Leer las técnicas sin haber interiorizado el error de Monte Carlo es como comprar una linterna sin saber que está oscuro.

Una buena rutina por clase tiene cuatro pasos. Primero, lee la descripción y predice con tus palabras qué pasaría. Segundo, escribe el código más corto que ilustre la idea. Tercero, ejecútalo con tres semillas distintas y anota cuánto cambia el resultado. Cuarto, compara con un valor exacto o con una estimación independiente. Ese tercer paso es el más instructivo: ver por ti mismo que la variación entre semillas coincide con el error estándar fija la idea mejor que cualquier explicación.

Lleva un cuaderno de experimentos. Para cada simulación anota qué quieres estimar, la semilla, el número de muestras, el resultado, el error y la comparación. Dentro de un mes agradecerás haberlo hecho.

Cuando una técnica te parezca mágica, prueba a romperla. Usa las antitéticas con una función que sube y baja y comprueba que no ayudan. Usa el importance sampling con una distribución mal elegida y mira cómo se disparan los pesos. Entender dónde falla una técnica es la mejor manera de entender por qué funciona donde funciona.

Repasa con espaciado. Tras las dos primeras clases, vuelve a la fórmula del error. Tras las técnicas de reducción, vuelve a comparar sus errores con el mismo presupuesto. Y antes de dar el bloque por cerrado, haz la autoevaluación sin mirar, contesta por escrito y compara después.

Por último, comparte lo que simulas. Explicar a otra persona por qué un resultado es creíble, o por qué no lo es, es la prueba más exigente. Si no puedes decir cuántas muestras usaste, con qué semilla y qué error tiene, aún no has terminado el experimento.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintiséis clases en su secuencia y has escrito, a mano o en código, al menos un experimento por cada una. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes rehacer sin ayuda los siete ejemplos guiados de este documento, cambiando la semilla y comprobando que los resultados cambian dentro del error esperado.

Como prueba final, intenta lo siguiente. Estima una probabilidad con Monte Carlo y presenta el intervalo. Calcula cuántas repeticiones necesitas para reducir ese intervalo a la mitad. Genera una exponencial con muestreo inverso y otra densidad con rechazo. Aplica una técnica de reducción de varianza y demuestra con números que ayudó. Valida el código contra una solución exacta. Y explica por qué una simulación no sustituye una prueba.

Una nota sobre el estado del proyecto. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

## Referencias

- Knuth, D. E., *The Art of Computer Programming*, volumen 2, «Seminumerical Algorithms»: tratamiento clásico de los números aleatorios y de su generación. Consulta en línea no verificada de la edición.
- Devroye, L., *Non-Uniform Random Variate Generation*: referencia clásica sobre muestreo inverso, rechazo y otros métodos. Consulta en línea no verificada de la edición y disponibilidad.
- Glasserman, P., *Monte Carlo Methods in Financial Engineering*: texto de métodos de Monte Carlo y reducción de varianza; se cita solo por su exposición de técnicas generales. Consulta en línea no verificada.
- Owen, A. B., *Monte Carlo theory, methods and examples*: texto abierto de teoría y práctica de Monte Carlo. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos de números aleatorios, de matemáticas y de estadística: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B32 Optimización discreta](../B32/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B34 Decisiones y utilidad →](../B34/README.md)**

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
