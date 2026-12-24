<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 28 — Caos y dinámica

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 117 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-117-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B27 Teoremas límite](../B27/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B29 Medida y ergodicidad →](../B29/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 28 — Caos y dinámica](../../assets/diagramas/bloques/B28.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta que parece una trampa: ¿puede algo ser totalmente determinista y, aun así, imposible de predecir a largo plazo? La respuesta es sí. Y entender por qué cambia la forma de pensar sobre el azar, sobre los modelos y sobre lo que significa «conocer» un sistema.

Un sistema dinámico es cualquier cosa que evoluciona con el tiempo según una regla. Un péndulo, una población de insectos, el saldo de una cuenta que crece con un interés, la atmósfera. Si la regla no contiene ningún dado, ninguna moneda y ningún sorteo, decimos que el sistema es determinista: el estado de hoy fija el estado de mañana. Con la misma entrada, siempre sale lo mismo.

Lo sorprendente es que algunas reglas deterministas, incluso muy sencillas, producen comportamientos que a simple vista se parecen al azar. La serie de números sube y baja sin patrón visible, no se repite nunca y cambia por completo si alteras la condición inicial en la décima cifra decimal. A eso se le llama caos determinista. No hay azar dentro de la regla. Hay otra cosa: una sensibilidad extrema que convierte pequeñas ignorancias en grandes errores.

El bloque recorre ese territorio en dos tramos. El primero trabaja con sistemas de tiempo discreto, es decir, con reglas que se aplican paso a paso, como «el valor de este año depende del valor del año pasado». Allí aparecen los mapas iterados, el famoso mapa logístico, los puntos fijos, las bifurcaciones, el exponente de Lyapunov y los atractores. El segundo tramo pasa al tiempo continuo, con el sistema de Lorenz, y a las herramientas para observar y medir: retratos de fase, secciones de Poincaré, dimensión fractal, reconstrucción del espacio de fases desde una sola serie y los límites de todo ello cuando hay ruido.

Esto no es un bloque de matemática pura aislada. Es un bloque sobre una frontera del programa: la que separa lo impredecible por falta de información de lo impredecible por la propia dinámica. Esa distinción importa cuando más adelante se simulen experimentos, se generen números pseudoaleatorios o se juzgue si una serie «parece» aleatoria. Un generador de números que usa una regla caótica es determinista y reproducible, pero no por eso equivale a un dado. Y una serie que parece azarosa puede ser perfectamente ordenada por dentro.

Dos advertencias de honestidad antes de seguir. La primera: nada de lo que se explica aquí permite predecir sorteos genuinamente aleatorios, ni con ideas de caos, ni con inteligencia artificial, ni con computación cuántica. El caos describe sistemas deterministas, y un sorteo bien hecho no lo es. La segunda: el temario de las veinticinco clases está revisado, pero las clases son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees es una guía de estudio, no una clase terminada ni revisada por una persona independiente.

Cuando un ejemplo necesite números, estos se han comprobado ejecutando código. Los ejemplos son ejercicios ficticios de modelado, no pronósticos reales de nada.

## Por qué está en ese lugar de la ruta

El bloque tiene dos prerrequisitos: [B03](../B03/README.md), Funciones y cálculo, y [B04](../B04/README.md), Álgebra lineal. Cada uno aporta una herramienta concreta.

De las funciones y el cálculo se toma la idea de función como regla que transforma un valor en otro, la composición de funciones (aplicar la regla una y otra vez) y, sobre todo, la derivada. La derivada mide cuánto cambia la salida cuando la entrada se mueve un poquito. Eso es exactamente lo que hace falta para decidir si un punto de equilibrio es estable o inestable, y para definir el exponente de Lyapunov. También se usa la idea de límite al hablar de lo que ocurre «a largo plazo».

Del álgebra lineal se toma la idea de que muchas veces se estudia un sistema complicado cerca de un punto mirando su versión lineal. Aparecen vectores de estado, matrices y valores propios. En el bloque se usan con ligereza, para leer retratos de fase y estabilidad en dos dimensiones. No hace falta dominar toda la teoría; basta con recordar que los valores propios dicen si las direcciones se estiran o se encogen.

Más allá de los prerrequisitos formales, el bloque ocupa un lugar natural en la ruta. Antes de él, el programa ha trabajado con azar genuino: monedas, dados, distribuciones. Aquí se hace la pregunta inversa: qué pasa cuando no hay azar y de todos modos el futuro se escapa. Eso prepara para temas posteriores en los que importa distinguir ruido de determinismo, generar números pseudoaleatorios con criterio y modelar procesos que combinan una parte determinista con una parte aleatoria.

Hay además una razón metodológica. El caos obliga a convivir con la aproximación numérica. Todo ordenador trabaja con un número finito de cifras, y en un sistema caótico esas cifras finitas se pagan caras. Entender esto es una lección de humildad: un resultado de simulación solo vale hasta cierto horizonte. Por eso el bloque insiste en medir, en comprobar con código y en declarar con cuántas cifras y con qué método se calcula.

Por último, el bloque sirve de contrapeso. Después de haber visto que «determinista» no quiere decir «predecible», el programa puede hablar sin ingenuidad de modelos, de predicción y de sus límites.

## Antes de empezar

Conviene traer tres cosas. La primera, soltura con funciones sencillas: saber evaluar una expresión como r por x por uno menos x, y entender qué significa aplicarla varias veces seguidas. La segunda, la idea intuitiva de derivada como pendiente: si la pendiente es mayor que uno en valor absoluto, los errores se amplifican; si es menor, se encogen. La tercera, comodidad con los logaritmos, porque el exponente de Lyapunov es un promedio de logaritmos y porque la dimensión fractal se calcula con un cociente de logaritmos.

No necesitas saber ecuaciones diferenciales de antemano. Cuando lleguemos al sistema de Lorenz, se explicará como una regla que dice cómo cambian tres cantidades en cada instante, y se usará un método numérico sencillo para avanzar paso a paso. Tampoco hace falta teoría avanzada de matrices: con saber qué es un vector y qué hace una matriz al multiplicarlo, basta.

Python es el cuaderno de comprobación. Los fragmentos son cortos y usan solo la biblioteca estándar: bucles, la función logaritmo y poco más. No hace falta programar bien; basta con leer el resultado y compararlo con el tuyo. Un hábito útil es ejecutar siempre el código con dos condiciones iniciales casi iguales y mirar cuándo se separan. Es la mejor manera de «sentir» el caos.

Una nota sobre la notación. En el texto las cifras llevan coma decimal, y en el código aparece el punto. Escribiremos x con un subíndice n para el valor en el paso n, y x con subíndice n más uno para el siguiente. El símbolo r será el parámetro de control del mapa logístico. La letra griega lambda designará el exponente de Lyapunov y la letra griega delta, una distancia pequeña entre dos trayectorias. Cada símbolo se explica la primera vez que aparece y también en el glosario.

Y una cuestión de ánimo. El caos tiene fama de tema para genios, rodeado de imágenes espectaculares. No lo es. Casi todo lo importante se ve con una fórmula de una línea y una calculadora. Lo difícil es cambiar de intuición: aceptar que una regla simple puede producir un resultado complicado, y que un resultado complicado puede venir de una regla simple. Si al principio te chirría, es buena señal: estás poniendo a prueba una idea que merece ponerse a prueba.

## Mapa del bloque

El bloque tiene veinticinco clases en dos fases. La primera, el núcleo conceptual, reúne diez clases: mapas iterados, mapa logístico, puntos fijos, bifurcaciones, Lyapunov, atractores, sensibilidad inicial, Lorenz, fractales y la comparación entre caos y azar. La segunda, profundización y transferencia, reúne quince clases que pasan del ejemplo a las herramientas: sistemas discretos y continuos, estabilidad lineal, retratos de fase, sistemas no lineales, duplicación de periodo, cálculo numérico de Lyapunov, horizonte de predicción, atractores extraños, dimensión fractal, sección de Poincaré, integración numérica, reconstrucción del espacio de fases, ruido de medición, límites para inferir determinismo y la relación entre caos y pseudoaleatoriedad.

El siguiente diagrama muestra cómo se apoyan las ideas unas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  MI[Mapas iterados] --> ML[Mapa logístico]
  ML --> PF[Puntos fijos]
  PF --> EL[Estabilidad lineal]
  PF --> BI[Bifurcaciones]
  BI --> DP[Duplicación de periodo]
  ML --> SI[Sensibilidad inicial]
  SI --> LY[Lyapunov]
  LY --> LN[Lyapunov numérico]
  LY --> HP[Horizonte de predicción]
  ML --> AT[Atractores]
  AT --> AE[Atractores extraños]
  SD[Discretos y continuos] --> LO[Lorenz]
  LO --> AE
  LO --> IN[Integración numérica]
  LO --> RF[Retratos de fase]
  RF --> PO[Sección de Poincaré]
  AE --> FR[Fractales]
  FR --> DF[Dimensión fractal]
  AE --> RE[Reconstrucción de fases]
  RE --> RM[Ruido de medición]
  RM --> LD[Límites para inferir determinismo]
  LD --> CP[Caos y pseudoaleatoriedad]
  SI --> CA[Caos frente a azar]
  CA --> CP
  SN[Sistemas no lineales] --> BI
```

La primera figura es un diagrama de bifurcación del mapa logístico. En el eje horizontal está el parámetro r, que va de 2,5 a 4. En el vertical están los valores que toma la variable x una vez que el sistema ha «olvidado» su arranque. Mientras r es pequeño, todos los puntos caen sobre una sola curva: el sistema se asienta en un valor fijo. Al pasar de 3 aparecen dos ramas, es decir, el sistema alterna entre dos valores. Poco después de 3,449 hay cuatro, luego ocho, y en torno a 3,57 las ramas se multiplican hasta formar una nube. Esa nube es el régimen caótico, con ventanas de orden en medio, como la de periodo tres cerca de 3,83.

![Diagrama de bifurcación del mapa logístico: de un punto fijo a periodo 2, 4 y caos](../../assets/diagrams/B28/01-diagrama-de-bifurcacion.svg)

La segunda figura junta dos ideas de la segunda mitad del bloque. A la izquierda, la proyección del atractor de Lorenz: dos «alas» entre las que la trayectoria salta de forma aparentemente caprichosa sin cortarse nunca a sí misma. A la derecha, la distancia entre dos trayectorias que empezaron separadas por una diezmillonésima. La escala vertical es logarítmica, y un tramo de recta ascendente en esa escala significa crecimiento exponencial. Hasta que la distancia alcanza el tamaño del atractor, y ahí deja de crecer, porque ya no hay más espacio para separarse.

![Atractor de Lorenz a la izquierda y divergencia exponencial de dos trayectorias vecinas a la derecha](../../assets/diagrams/B28/02-lorenz-y-divergencia.svg)

Un detalle de lectura. Los identificadores de las clases del núcleo avanzan de dos en dos (C01, C03, hasta C19), mientras que los de la profundización avanzan de uno en uno (C21 a C35). Es herencia de la numeración del programa y no indica dificultad. Manda la secuencia de estudio, que es la del mapa y la de la tabla de clases.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B28-C01 — Mapas iterados](B28-C01.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C03 — Mapa logístico](B28-C03.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C05 — Puntos fijos](B28-C05.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C07 — Bifurcaciones](B28-C07.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C09 — Lyapunov](B28-C09.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C11 — Atractores](B28-C11.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C13 — Sensibilidad inicial](B28-C13.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C15 — Lorenz](B28-C15.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C17 — Fractales](B28-C17.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C19 — Caos frente a azar](B28-C19.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C21 — Sistemas discretos y continuos](B28-C21.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C22 — Estabilidad lineal](B28-C22.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C23 — Retratos de fase](B28-C23.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C24 — Sistemas no lineales](B28-C24.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C25 — Bifurcación de duplicación de periodo](B28-C25.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C26 — Exponente de Lyapunov numérico](B28-C26.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C27 — Horizonte de predicción](B28-C27.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C28 — Atractores extraños](B28-C28.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C29 — Dimensión fractal](B28-C29.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C30 — Sección de Poincaré](B28-C30.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C31 — Integración numérica y sensibilidad](B28-C31.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C32 — Reconstrucción de espacio de fases](B28-C32.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C33 — Ruido de medición](B28-C33.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C34 — Límites para inferir determinismo desde series](B28-C34.md) | 📝 ficha (por desarrollar) | B03, B04 |
| [B28-C35 — Caos y pseudoaleatoriedad](B28-C35.md) | 📝 ficha (por desarrollar) | B03, B04 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Todas siguen el mismo guion: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Ninguna de las veinticinco está desarrollada todavía: son fichas por desarrollar cuyo temario está revisado. Lo que sigue describe lo que se va a estudiar, no clases ya escritas.

### B28-C01 — Mapas iterados

La pregunta de esta clase es qué pasa cuando aplicas la misma regla una y otra vez, usando cada resultado como la entrada siguiente. Un mapa iterado es una función f que toma un valor x y devuelve otro valor, y se estudia la secuencia x, f de x, f de f de x, y así sucesivamente. A esa secuencia se la llama órbita. Es la forma más simple de sistema dinámico: sin tiempo continuo, solo pasos.

Un ejemplo breve: toma la regla «duplica y quédate con la parte decimal». Si arrancas en 0,3, la órbita es 0,6; 0,2; 0,4; 0,8; 0,6, y a partir de ahí se repite. Con otro arranque, quizá nunca se repita. La clase enseña a calcular órbitas a mano, a dibujarlas como puntos y a ver la diferencia entre una órbita que se estabiliza, una que se repite y una que no hace ninguna de las dos cosas.

Lo que suele costar es cambiar de mirada: pasar de «evaluar una función» a «ver adónde va una función cuando se la repite». También cuesta no confundir los valores de la órbita con los puntos del dibujo de la función. La clase conecta con el mapa logístico, que es el mapa iterado estrella, y con los puntos fijos, que son las órbitas más tranquilas.

### B28-C03 — Mapa logístico

Responde a cómo una regla de una sola línea puede describir una población que crece y se frena. El mapa logístico dice que el valor del año siguiente es r por x por uno menos x. Aquí x es la población como fracción del máximo posible, un número entre cero y uno, y r es un parámetro que mide la fuerza del crecimiento. El factor uno menos x frena el crecimiento cuando la población se acerca al máximo.

Un ejemplo breve: con r igual a 2,5 y x inicial 0,2, el siguiente valor es 0,4 y el siguiente 0,6, y desde ahí se queda en 0,6. Con r igual a 3,2 la población oscila entre 0,5130 y 0,7995 sin parar. Con r igual a 3,9 salta de forma irregular. Una sola fórmula, tres comportamientos distintos según el parámetro.

Lo que cuesta es aceptar que no hay errores ni ruido: todo es la misma fórmula. También cuesta recordar que r solo tiene sentido entre cero y cuatro si queremos que x se quede entre cero y uno. La clase usa el mapa como laboratorio y prepara las bifurcaciones, la sensibilidad y Lyapunov. Es el modelo al que volverán casi todas las clases siguientes.

### B28-C05 — Puntos fijos

La pregunta es dónde puede descansar un sistema. Un punto fijo de un mapa es un valor que no cambia al aplicar la regla: f de x es igual a x. Geométricamente, es donde la gráfica de la función corta la diagonal. La idea central es que no basta con que exista: importa si es estable, es decir, si los valores cercanos se acercan a él, o inestable, si se alejan.

Un ejemplo breve: en el mapa logístico, los puntos fijos son cero y uno menos uno entre r. Con r igual a 2,5 el segundo es 0,6. La pendiente de la regla en ese punto vale menos 0,5, que en valor absoluto es menor que uno, así que cada error se reduce a la mitad con cambio de signo. Con r igual a 3,2 el punto fijo es 0,6875, pero la pendiente vale menos 1,2: cada error se amplifica y el sistema se aleja.

Cuesta el criterio de la derivada, porque mezcla cálculo con intuición geométrica. Conviene dibujar el diagrama de telaraña, que traza visualmente la órbita. Se conecta con la estabilidad lineal, con las bifurcaciones, que ocurren cuando un punto fijo cambia de estabilidad, y con los atractores.

### B28-C07 — Bifurcaciones

Responde a qué ocurre cuando, al mover un parámetro, el comportamiento del sistema cambia de manera cualitativa. Una bifurcación es un valor del parámetro en el que aparecen, desaparecen o cambian de estabilidad los puntos fijos o las órbitas periódicas. Es un cambio de «tipo» de comportamiento, no solo de cantidad.

Un ejemplo breve: en el mapa logístico, para r entre uno y tres hay un punto fijo estable positivo. En r igual a 3 pierde la estabilidad y aparece una órbita de dos valores. En ese punto la pendiente del mapa en el punto fijo es exactamente menos uno. Quien mueve un parámetro sin mirar puede pasar por una bifurcación sin enterarse, y de pronto el comportamiento deja de ser el esperado.

Cuesta distinguir entre un cambio suave y un cambio de régimen. Para eso se usa el diagrama de bifurcación, la figura del mapa de este bloque. Esta clase se apoya en los puntos fijos y prepara la bifurcación de duplicación de periodo, el camino hacia el caos, y la discusión sobre el horizonte de predicción.

### B28-C09 — Lyapunov

La pregunta es cómo medir con un solo número cuánto de sensible es un sistema. El exponente de Lyapunov, que se escribe con la letra griega lambda, es la tasa media de crecimiento exponencial de la separación entre dos trayectorias muy próximas. Si lambda es positivo, las trayectorias vecinas se separan exponencialmente: hay sensibilidad y, con otras condiciones, caos. Si es negativo, se acercan y el sistema es estable. Si es cero, la situación es un borde.

Un ejemplo breve: para un mapa de una variable, lambda es el promedio del logaritmo del valor absoluto de la derivada a lo largo de la órbita. En el mapa logístico con r igual a 4, ese promedio vale logaritmo natural de 2, aproximadamente 0,693. Con r igual a 3,2 resulta negativo, cerca de menos 0,916, porque hay un ciclo estable. El número no es un adorno: dividido entre el logaritmo de 2, dice cuántos bits de información por paso se pierden sobre el estado inicial.

Lo que cuesta es el paso de la idea intuitiva a la fórmula, y recordar que es un promedio a lo largo de una órbita, no un valor en un punto. Conecta con la sensibilidad inicial, con su cálculo numérico, y con el horizonte de predicción, porque lambda fija cuánto tiempo se puede mirar hacia delante.

### B28-C11 — Atractores

Responde a adónde va el sistema después de un tiempo largo, cuando ya olvidó su arranque. Un atractor es el conjunto de estados hacia el que tienden las órbitas que empiezan en una región, la cuenca de atracción. Puede ser un punto, un ciclo de varios puntos o algo más complicado.

Un ejemplo breve: en el mapa logístico con r igual a 3,2, casi cualquier arranque entre cero y uno termina alternando entre 0,5130 y 0,7995. Ese par de valores es el atractor. Con r igual a 2,5, el atractor es el valor único 0,6. Con r igual a 3,9, el atractor es una región con estructura donde la órbita deambula sin repetirse.

Cuesta separar la idea de atractor de la de «equilibrio»: un atractor puede ser dinámico. Y cuesta recordar que lo que se dibuja es lo que queda cuando el transitorio se descarta. Se conecta con los puntos fijos, con los atractores extraños, y con la reconstrucción del espacio de fases, donde se intenta dibujar un atractor a partir de datos.

### B28-C13 — Sensibilidad inicial

La pregunta es cuánto importa una diferencia diminuta en el punto de partida. La sensibilidad a las condiciones iniciales dice que, en ciertos sistemas, dos arranques casi idénticos producen futuros completamente distintos pasado cierto tiempo. No significa que cualquier cambio pequeño tenga efecto grande en cualquier momento. Significa que la separación crece de forma exponencial hasta alcanzar el tamaño del sistema.

Un ejemplo breve: en el mapa logístico con r igual a 4, dos arranques que difieren en una diezmillonésima (0,2 y 0,2000001) dan diferencias de unas cuatro millonésimas tras cinco pasos, de unas nueve cienmilésimas tras diez, y de más de 0,3 en el paso 22. A partir de ahí las dos órbitas no tienen relación aparente.

Lo que cuesta es compaginar «determinista» con «impredecible». La clave está en distinguir entre la regla, que es exacta, y el estado, que siempre conocemos con error. Conecta con Lyapunov, que cuantifica la sensibilidad, con el horizonte de predicción y con la discusión de caos frente a azar.

### B28-C15 — Lorenz

Responde a cómo se ve el caos en tiempo continuo, con un sistema de tres ecuaciones. El sistema de Lorenz describe cómo cambian tres variables a la vez, x, y y z, y proviene de un modelo muy simplificado de convección atmosférica. Con los valores clásicos de los parámetros (diez, veintiocho y ocho tercios) produce una trayectoria que nunca se repite ni se escapa al infinito.

Un ejemplo breve: dos trayectorias que empiezan con una diferencia de una cienmillonésima en x se mantienen indistinguibles durante muchas unidades de tiempo, luego se separan con rapidez y, hacia t igual a 30, la diferencia ya es de una décima. Poco después las dos describen recorridos que no se parecen. La figura del bloque muestra esa divergencia y el atractor con forma de dos alas.

Lo que cuesta es leer una trayectoria en tres dimensiones y entender que dibujarla en el plano pierde información. Conecta con los sistemas discretos y continuos, con los retratos de fase, con los atractores extraños y con la integración numérica. Es una pieza histórica: el trabajo de Edward Lorenz de 1963 es una de las referencias clásicas del tema.

### B28-C17 — Fractales

La pregunta es qué tipo de forma geométrica tiene un atractor caótico y, en general, objetos que se ven parecidos a distintas escalas. Un fractal es un conjunto con estructura en todas las escalas, a menudo con autosemejanza: al ampliar una parte se parece al conjunto entero. El conjunto de Cantor, el triángulo de Sierpinski y la curva de Koch son los ejemplos clásicos.

Un ejemplo breve: el conjunto de Cantor se construye quitando el tercio central de un segmento, y luego el tercio central de cada trozo que queda, sin parar. Tras cada paso quedan el doble de trozos y cada uno mide un tercio del anterior. Ocupa «longitud cero» y, sin embargo, contiene infinitos puntos. La clase presenta estas construcciones y la idea de que una dimensión no tiene por qué ser un número entero.

Cuesta aceptar un objeto cuya dimensión es fraccionaria, y distinguir entre fractales exactos construidos con una regla y fractales naturales, que solo lo son de manera aproximada y dentro de un rango de escalas. Conecta con la dimensión fractal, que mide esa «rugosidad», y con los atractores extraños.

### B28-C19 — Caos frente a azar

Responde a si una serie de números que parece azarosa lo es de verdad. Hay dos fuentes de impredecibilidad muy distintas. La del azar genuino viene de que el siguiente valor no está fijado por el anterior. La del caos viene de que sí lo está, pero la sensibilidad amplifica nuestra ignorancia sobre el estado. En la práctica pueden verse parecidas, y la clase enseña qué pruebas las separan y cuáles no.

Un ejemplo breve: una serie del mapa logístico con r igual a 4 pasa muchas pruebas visuales de «aleatoriedad» a simple vista, y sin embargo cada valor es una función exacta del anterior. Un diagrama que grafique cada valor contra el siguiente revela una parábola limpia. Una serie de lanzamientos de moneda, en cambio, dibujaría una nube sin estructura.

Cuesta porque la intuición confunde «no veo el patrón» con «no hay patrón». Conecta con la sensibilidad inicial, con los límites para inferir determinismo, y con la clase final sobre pseudoaleatoriedad. Es una de las lecciones centrales del bloque.

### B28-C21 — Sistemas discretos y continuos

La pregunta es cuándo conviene modelar el tiempo en pasos y cuándo de forma continua. Un sistema discreto avanza por saltos: el valor de este año depende del anterior. Uno continuo cambia en cada instante, y se describe con una regla para la velocidad de cambio, una ecuación diferencial. Ambos mundos se tocan: muestrear un sistema continuo cada cierto intervalo da un sistema discreto.

Un ejemplo breve: una población que se mide una vez al año se modela bien con un mapa. La temperatura de una habitación que se enfría se modela con una ecuación continua. Una curiosidad útil: un sistema continuo de una sola variable no puede ser caótico, mientras que un mapa de una variable sí. En el continuo hace falta al menos tres variables, como en Lorenz.

Cuesta ver cómo se traducen unas descripciones en otras sin perder el comportamiento. Conecta con Lorenz, con la integración numérica y con la sección de Poincaré, que convierte un flujo continuo en un mapa discreto.

### B28-C22 — Estabilidad lineal

Responde a cómo decidir si un equilibrio es estable mirando solo una versión simplificada del sistema cerca de él. La idea es sustituir la regla, complicada, por su mejor aproximación lineal: una derivada en una variable, una matriz con sus valores propios en varias. Si todos los factores de amplificación tienen valor absoluto menor que uno en el caso discreto, el equilibrio es estable.

Un ejemplo breve: en el mapa logístico, la derivada en el punto fijo positivo es dos menos r. Vale menos 0,5 con r igual a 2,5, y menos 1,2 con r igual a 3,2. El primer equilibrio es estable y el segundo no. En dos dimensiones se estudia la matriz de derivadas parciales y se miran sus valores propios, un puente directo con el álgebra lineal.

Lo que cuesta es recordar que el criterio es local y que cuando el valor propio es justo uno en valor absoluto el análisis lineal no basta. Conecta con puntos fijos, con retratos de fase y con bifurcaciones.

### B28-C23 — Retratos de fase

La pregunta es cómo ver de un vistazo todo lo que puede hacer un sistema. Un retrato de fase dibuja en el espacio de estados, con una variable por eje, las trayectorias del sistema desde muchos arranques. Se ven equilibrios, ciclos, regiones que atraen y regiones que repelen, y las separatrices que dividen cuencas distintas.

Un ejemplo breve: para un péndulo con rozamiento, el retrato de fase dibuja el ángulo contra la velocidad, y las trayectorias son espirales que se cierran sobre el punto de reposo. Sin rozamiento serían curvas cerradas. Con un solo golpe de vista se distingue «se para» de «oscila para siempre».

Cuesta pasar de la imagen al comportamiento temporal, porque en el retrato el tiempo no aparece como eje. Conecta con estabilidad lineal, con sistemas no lineales y con la sección de Poincaré, que corta ese retrato para simplificarlo.

### B28-C24 — Sistemas no lineales

Responde a qué cambia cuando la regla no es proporcional: cuando duplicar la entrada no duplica la salida. En un sistema lineal, la suma de dos soluciones es otra solución, y todo se resuelve con valores propios. En uno no lineal, esa comodidad se pierde, y es justo ahí donde nacen los ciclos límite, las bifurcaciones y el caos.

Un ejemplo breve: el término de frenado uno menos x del mapa logístico es lo que lo hace no lineal. Sin él, el mapa sería r por x, y la población crecería o decaería de forma monótona. Con él, aparecen oscilaciones y desorden. La clase estudia qué técnicas sobreviven y cuáles no: la linealización cerca de equilibrios, el análisis cualitativo y la simulación.

Cuesta renunciar a la fórmula cerrada: en general, un sistema no lineal no se resuelve con una expresión y hay que combinar análisis local con cálculo numérico. Conecta con estabilidad lineal, con bifurcaciones y con atractores extraños.

### B28-C25 — Bifurcación de duplicación de periodo

La pregunta es cómo se llega al caos desde el orden. En una cascada de duplicación de periodo, un ciclo de longitud uno se convierte en uno de longitud dos, luego cuatro, ocho, y así hasta acumularse en un valor del parámetro a partir del cual hay caos. En el mapa logístico, los valores aproximados son 3, 3,4495, 3,5441, 3,5644 y 3,5688, y el límite ronda 3,5699.

Un ejemplo breve: con r igual a 3,5 la órbita repite cuatro valores, aproximadamente 0,5009; 0,8750; 0,3828 y 0,8269. Con r igual a 3,2, repite dos. La distancia entre bifurcaciones sucesivas se encoge siguiendo una razón que tiende a una constante universal cercana a 4,67, descubierta por Feigenbaum. Con los valores de arriba, los cocientes salen 4,75 y 4,66, ya muy cerca.

Cuesta aceptar que una constante así aparezca en sistemas distintos. Conviene advertir que la universalidad se verifica en una familia amplia de mapas con un solo máximo, no en todos. Conecta con bifurcaciones, con el diagrama de la primera figura y con Lyapunov.

### B28-C26 — Exponente de Lyapunov numérico

Responde a cómo se estima lambda en la práctica, cuando no se tiene una fórmula limpia. Para un mapa conocido se promedia el logaritmo del valor absoluto de la derivada a lo largo de una órbita larga, descartando un transitorio. Para un sistema continuo o para datos se siguen dos trayectorias cercanas y se mide su separación, renormalizando cuando se alejan demasiado.

Un ejemplo breve: con doscientas mil iteraciones del mapa logístico con r igual a 4, el promedio sale 0,6931, es decir, el logaritmo natural de 2. Con r igual a 3,9 sale 0,495, positivo: caos. Con r igual a 3,5, sale unos menos 0,87: ciclo estable de periodo cuatro. Cuesta decidir cuánto transitorio quitar y cuánto promedio es suficiente, porque la estimación tiene error y converge despacio.

Conecta con Lyapunov, con la integración numérica, con el ruido de medición y con el horizonte de predicción.

### B28-C27 — Horizonte de predicción

La pregunta es hasta cuándo se puede predecir un sistema caótico. Si el error inicial es delta cero, y lo que se tolera es un error de tamaño D, el tiempo de predicción es aproximadamente el logaritmo de D entre delta cero, dividido por lambda. Es una estimación, no una ley exacta. Lo importante es la forma: el horizonte crece con el logaritmo de la precisión, no de manera proporcional.

Un ejemplo breve: en el mapa logístico con r igual a 4, lambda vale 0,693 por paso. Con un error inicial de una diezmillonésima y tolerancia de uno, el horizonte es de unos 23 pasos. Mejorar la precisión mil millones de veces, hasta diez a la menos dieciséis, apenas lo lleva a unos 53 pasos. Invertir en medir mejor tiene rendimientos muy lentos.

Cuesta aceptar esa conclusión, porque contradice la intuición de que más datos siempre equivalen a mucho más futuro. Conecta con Lyapunov, con la sensibilidad y con los límites para inferir determinismo.

### B28-C28 — Atractores extraños

Responde a qué es un atractor que no es ni un punto ni un ciclo. Un atractor extraño es un conjunto al que tienden las trayectorias, con estructura fractal y con sensibilidad dentro de él: dos puntos cercanos del atractor se separan, pero la trayectoria no sale de él. Es la mezcla de estirar, que produce sensibilidad, y plegar, que mantiene todo acotado.

Un ejemplo breve: el atractor de Lorenz, con sus dos alas, y el atractor de Hénon, un mapa de dos variables con parámetros 1,4 y 0,3 que dibuja una curva doblada con estructura fina. La analogía es la de amasar pan: se estira la masa, se dobla, se vuelve a estirar. Límite de la analogía: en el pan hay mezcla real de partículas, y en el atractor lo que se mezcla son estados posibles.

Cuesta imaginar el estirar-y-plegar sin dibujo. Conecta con Lorenz, con fractales, con dimensión fractal y con la reconstrucción del espacio de fases.

### B28-C29 — Dimensión fractal

La pregunta es cómo medir cuán «llena» está una forma intrincada. La dimensión de autosemejanza se calcula con un cociente: el logaritmo del número de copias dividido por el logaritmo del factor de ampliación. La dimensión por conteo de cajas generaliza esa idea a conjuntos que no son exactamente autosemejantes: se cuenta cuántas cajas de lado pequeño hacen falta para cubrir el conjunto.

Un ejemplo breve: el conjunto de Cantor tiene dos copias reducidas a un tercio, así que su dimensión es el logaritmo de 2 entre el logaritmo de 3, aproximadamente 0,6309. El triángulo de Sierpinski, con tres copias reducidas a la mitad, tiene dimensión 1,5850. La curva de Koch, con cuatro copias a un tercio, 1,2619. Todas son fracciones: más que una línea, menos que un plano.

Cuesta recordar que una estimación con datos reales solo vale en un rango de escalas y que es sensible al ruido. Conecta con fractales, con atractores extraños y con ruido de medición.

### B28-C30 — Sección de Poincaré

Responde a cómo reducir un flujo continuo a un mapa más fácil de mirar. La sección de Poincaré registra el estado cada vez que la trayectoria cruza una superficie elegida, por ejemplo un plano. Se pasa de una curva en tres dimensiones a una nube de puntos en dos, y de un sistema continuo a uno discreto.

Un ejemplo breve: un ciclo que cruza el plano una sola vez por vuelta aparece como un punto fijo; un ciclo que cruza dos veces, como un par de puntos; una trayectoria caótica, como una nube estructurada. La sección convierte las preguntas sobre ciclos en las preguntas sobre puntos fijos que ya se estudiaron.

Cuesta elegir una superficie que la trayectoria cruce de manera transversal y con frecuencia. Conecta con retratos de fase, con Lorenz y con sistemas discretos y continuos.

### B28-C31 — Integración numérica y sensibilidad

La pregunta es cuánto confiar en una simulación de un sistema caótico. Para avanzar un sistema continuo se divide el tiempo en pasos pequeños y se aproxima el cambio en cada uno. El método de Euler usa la pendiente al inicio del paso. Métodos como Runge-Kutta de cuarto orden combinan varias pendientes y son mucho más precisos para el mismo paso.

Un ejemplo breve: si se simula Lorenz con dos pasos de tiempo distintos, las trayectorias coinciden al principio y luego se separan, y no hay forma de decir cuál es «la verdadera» pasado cierto tiempo. Lo que sí puede afirmarse es que ambas se mantienen cerca del mismo atractor. Se confía en las propiedades estadísticas y geométricas, no en el valor puntual a largo plazo.

Cuesta aceptar que un resultado numérico correcto pueda ser, punto por punto, distinto de otro igualmente correcto. Conecta con Lorenz, con el exponente numérico y con los límites para inferir determinismo.

### B28-C32 — Reconstrucción de espacio de fases

Responde a cómo recuperar la forma de un sistema cuando solo se mide una variable. Con una serie de valores, se construyen vectores con retardos: el valor ahora, el de hace un cierto número de pasos, el de hace el doble, y así. Bajo condiciones adecuadas, el conjunto de esos vectores conserva la forma del atractor original, un resultado asociado a Takens.

Un ejemplo breve: de una serie del mapa logístico, el diagrama del valor en el instante n contra el valor en el n más uno recupera la parábola. Con una serie de Lorenz de una sola coordenada, el retardo adecuado reproduce las dos alas. La clase enseña a elegir el retardo y la dimensión de incrustación.

Cuesta porque las condiciones teóricas rara vez se cumplen limpias con datos reales, y porque no hay una receta única de retardo. Conecta con atractores extraños, con ruido de medición y con los límites para inferir determinismo.

### B28-C33 — Ruido de medición

La pregunta es qué pasa cuando los datos reales llegan con errores. Hay dos tipos que conviene separar. El ruido de medición se suma a lo que observamos sin afectar al sistema. El ruido dinámico entra en la propia evolución y se amplifica con ella. Ambos emborronan el atractor, pero de manera diferente.

Un ejemplo breve: si a una serie logística periódica de periodo dos se le suma un ruido pequeño, el diagrama del valor contra el siguiente deja de ser dos puntos y se convierte en dos manchas. Si el ruido es grande, las manchas se funden y la serie parece azarosa. El análisis de Lyapunov o de dimensión sobre datos así puede dar valores engañosos.

Cuesta separar lo que es señal de lo que es ruido sin conocer el modelo. Conecta con reconstrucción de fases, con la dimensión fractal y con los límites para inferir determinismo.

### B28-C34 — Límites para inferir determinismo desde series

Responde a si, a partir de una serie finita y ruidosa, puede afirmarse que hay caos determinista. La respuesta honesta es que casi nunca con seguridad. Una serie corta puede ser compatible con varias explicaciones: caos, ruido, o una mezcla. Los métodos existentes dan evidencia, no demostración, y suelen necesitar series largas y limpias.

Un ejemplo breve: cierto ruido con memoria puede dar una estimación de dimensión baja y aparentar determinismo. Una serie caótica con ruido fuerte puede dar una estimación de dimensión alta y aparentar puro azar. Para protegerse se comparan los resultados con series de control, creadas a propósito sin determinismo pero con propiedades parecidas.

Cuesta resistir la tentación de dar una etiqueta definitiva. Es una clase sobre prudencia estadística y conecta con caos frente a azar, con ruido de medición y con la pseudoaleatoriedad.

### B28-C35 — Caos y pseudoaleatoriedad

La pregunta final es si una regla caótica sirve como fuente de números aleatorios. Un generador pseudoaleatorio es una regla determinista que produce secuencias con buenas propiedades estadísticas. Lo que importa es la calidad de esas propiedades, la longitud antes de repetirse y, en contextos de seguridad, la imposibilidad práctica de adivinar el siguiente valor. El caos aporta sensibilidad, pero no garantiza nada de eso.

Un ejemplo breve: la regla «duplica y quédate con la parte decimal» es caótica sobre el papel, pero en un ordenador con números de doble precisión, a los 55 pasos el valor cae a cero y se queda ahí, porque la máquina solo guarda 52 bits de mantisa y cada duplicación empuja un bit fuera. Un caos teórico, convertido en una regla finita, se degenera. Ese es el motivo por el que los generadores serios no se basan en eso sin más.

Cuesta aceptar que «caótico» y «bueno para generar números» no sean sinónimos. Cierra el bloque y retoma lo aprendido sobre aproximación numérica, sensibilidad y límites de la inferencia.

## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las veinticinco clases. Si las tienes firmes, cada clase nueva es una variación sobre ellas.

### Determinismo no es predicción

Un sistema es determinista si su estado actual fija su futuro. Es predecible en la práctica si, además, podemos conocer el estado con suficiente precisión y la dinámica no amplifica el error demasiado rápido. Son dos propiedades distintas. La primera es de la regla; la segunda depende de la regla, de nuestros instrumentos y del tiempo que queramos mirar hacia delante.

Una analogía: soltar una bola justo en la cima de un cerro con la forma de un lomo. Las leyes de la física dicen con exactitud adónde irá, pero si la sueltas con un error de una micra, puede rodar hacia un lado o hacia el otro. Nada aleatorio pasa en la naturaleza; lo que falla es nuestra capacidad de especificar el punto de partida. El límite de la analogía es que en la cima de un cerro la sensibilidad es local y puntual, mientras que en un sistema caótico está presente en casi todas partes y en todo momento.

### Iterar: la órbita

Iterar es aplicar una regla repetidamente. La sucesión que resulta se llama órbita. Para un mapa f, partimos de un valor inicial x cero, calculamos x uno igual a f de x cero, luego x dos igual a f de x uno, y así. Cada valor se calcula solo con el anterior, así que basta saber un número para conocer toda la historia futura.

Esto da un modo concreto de pensar: no se resuelve el sistema con una fórmula, se hace correr. Muchas veces la mejor manera de entender un mapa es escribir diez líneas de código, mirar la órbita y después buscar el porqué. El hábito de experimentar primero y explicar después es muy rentable en este bloque.

### Punto fijo y estabilidad

Un punto fijo es un valor que la regla deja en su sitio. Se encuentra resolviendo la ecuación f de x igual a x. Pero no todo punto fijo se observa en la práctica. Si es inestable, una perturbación mínima lo aleja y no se verá en una simulación.

El criterio para un mapa de una variable es sencillo. Se calcula la derivada de f en el punto fijo. Si su valor absoluto es menor que uno, un error pequeño se multiplica por un número menor que uno en cada paso y desaparece: estable. Si es mayor que uno, se amplifica: inestable. Si el signo es negativo, el error cambia de lado en cada paso y la aproximación es en zigzag. En el mapa logístico, la derivada en el punto fijo positivo es dos menos r, y esa cuenta explica por qué el equilibrio se pierde cuando r supera tres.

### Bifurcación: cuando el parámetro cambia el tipo de comportamiento

Un parámetro es una cantidad que se mantiene fija durante una simulación pero que podemos variar entre simulaciones. Una bifurcación ocurre en el valor del parámetro donde el comportamiento cualitativo cambia. El mapa logístico ofrece un recorrido completo: equilibrio, ciclo de dos, ciclo de cuatro, y finalmente el desorden. Con el diagrama de bifurcación se ven todos los regímenes a la vez.

Una analogía: calentar agua. Durante un rango de temperatura, el agua sigue siendo líquida y solo cambia de grado. En un valor concreto cambia de tipo. Límite de la analogía: en el cambio de estado del agua hay una mezcla de fases; en la bifurcación de un mapa, el comportamiento a largo plazo se sustituye por completo por otro.

### Exponente de Lyapunov: un número para la sensibilidad

Piensa en dos órbitas que empiezan muy cerca. Llama delta cero a su distancia inicial. Si después de n pasos la distancia es aproximadamente delta cero por e elevado a lambda por n, entonces lambda es el exponente de Lyapunov. Un lambda positivo significa separación exponencial; uno negativo, convergencia. Es como el interés compuesto aplicado a un error: si lambda vale 0,693, el error se duplica en cada paso.

Para un mapa de una variable se calcula con el promedio del logaritmo del valor absoluto de la derivada a lo largo de la órbita. El logaritmo convierte el producto de factores de amplificación en una suma, y la suma se promedia. Una advertencia: un lambda positivo es la señal del caos, pero hace falta además que la órbita sea acotada y no periódica. Y lambda no es una propiedad de un punto, sino de una órbita larga.

### Atractor y cuenca

Después de un tiempo, un sistema disipativo, es decir, uno que pierde «volumen» en el espacio de estados, tiende a asentarse en una parte pequeña de ese espacio. A esa parte se la llama atractor. El conjunto de arranques que terminan en él es su cuenca de atracción. Un sistema puede tener varios atractores, y cuál se alcanza depende del punto de partida.

El atractor puede ser un punto, un ciclo o un conjunto complicado. Cuando es complicado y tiene sensibilidad dentro de él, se habla de atractor extraño. La imagen útil es la de un desagüe: da igual dónde caiga una gota en el lavabo, termina en el mismo sitio. En un atractor extraño, el sitio no es un punto, sino un recorrido que no se repite.

### Estirar y plegar

El mecanismo geométrico del caos tiene dos pasos. Estirar: dos puntos cercanos se separan, y de ahí viene la sensibilidad. Plegar: el conjunto se dobla sobre sí mismo para no escaparse. Si solo estiraras, el sistema se iría al infinito. Si solo plegaras, no habría sensibilidad. Con las dos cosas, las trayectorias quedan atrapadas en una región limitada pero se mezclan sin cesar.

El mapa logístico lo hace en una dimensión: la parábola estira el centro del intervalo y pliega los extremos hacia dentro. La imagen de amasar pan o de estirar caramelo describe bien la idea, con el límite ya señalado de que lo que se mezcla no son partículas, sino posibilidades.

### Dimensión: no tiene por qué ser un entero

Una línea tiene dimensión uno, una superficie dos, un volumen tres. Si ampliamos un objeto por un factor k, su «tamaño» crece en k elevado a la dimensión. Esa relación permite definir la dimensión de un fractal sin que sea un entero. Si un objeto está formado por N copias de sí mismo reducidas por un factor s, su dimensión es el logaritmo de N dividido por el logaritmo de uno entre s.

Con esta definición, el conjunto de Cantor tiene dimensión 0,6309 y el triángulo de Sierpinski 1,5850. Son valores razonables: el primero es «más que puntos sueltos, menos que una línea», el segundo, «más que una línea, menos que una superficie». El límite está en que esta fórmula solo vale para objetos exactamente autosemejantes; para datos se usa el conteo de cajas, con las cautelas ya mencionadas.

### Tiempo discreto y tiempo continuo

En tiempo discreto, una regla da el siguiente estado a partir del actual. En tiempo continuo, una ecuación diferencial da la velocidad de cambio en cada instante. Aprender a pasar de uno a otro es útil. Para simular un sistema continuo se discretiza el tiempo con un método numérico, y para analizarlo se corta con una superficie y se obtiene un mapa, como en la sección de Poincaré.

Este paso entre mundos tiene una consecuencia fuerte. Un mapa de una sola variable puede ser caótico, pero un flujo continuo necesita al menos tres variables, porque en menos dimensiones una trayectoria no tiene espacio para estirarse y plegarse sin cortarse a sí misma.

### Observar no es conocer

Casi nunca observamos el estado completo de un sistema. Observamos una variable, con un instrumento que añade error. De ahí salen tres problemas: no conocer las demás variables, no conocer la regla y no conocer el valor exacto. La reconstrucción del espacio de fases con retardos ayuda con el primero. El análisis del ruido, con el tercero. Y el segundo es tan difícil que da lugar a un campo entero de estudio.

La lección final del bloque es de humildad bien entendida: los métodos dan indicios y la conclusión debe ser proporcional a la evidencia. Con una serie corta y ruidosa, decir «esto es caos» o «esto es azar» sin matices es una afirmación demasiado fuerte.

## Ejemplos guiados

Todas las cifras que siguen se comprobaron ejecutando código en Python antes de escribirlas. Sigue cada paso con lápiz y compara al final.

### Ejemplo 1: el punto fijo del mapa logístico y su estabilidad

El mapa es x de n más uno igual a r por x de n por uno menos x de n. Tomemos r igual a 2,5. Un punto fijo cumple x igual a r por x por uno menos x. Una solución es x igual a cero. La otra sale de dividir entre x y despejar: uno es igual a r por uno menos x, es decir, x igual a uno menos uno entre r. Con r igual a 2,5, x vale 0,6.

Para saber si es estable se calcula la derivada del mapa: r por uno menos dos x. En x igual a 0,6 resulta 2,5 por uno menos 1,2, que es menos 0,5. Su valor absoluto es menor que uno, así que debe ser estable. Compruébalo: con arranque 0,2, el siguiente valor es 2,5 por 0,2 por 0,8, o sea 0,4, y el siguiente es 2,5 por 0,4 por 0,6, o sea 0,6. Llegó de inmediato. Con arranque 0,5 los valores son 0,625; 0,5859; 0,6065; 0,5966; 0,6017. Se aprecia el zigzag alrededor de 0,6 y cómo se encoge: el error inicial de 0,1 pasa a 0,025, luego a unos 0,014, y sigue bajando, porque cada paso lo multiplica por algo cercano a menos 0,5.

```python
r = 2.5
x = 0.5
for _ in range(5):
    x = r * x * (1 - x)
    print(round(x, 4))
```

### Ejemplo 2: un ciclo de periodo dos

Con r igual a 3,2 el punto fijo positivo es uno menos uno entre 3,2, es decir, 0,6875. La derivada ahí vale 3,2 por uno menos 1,375, que es menos 1,2. Su valor absoluto supera uno: el equilibrio es inestable. ¿Adónde va el sistema? Si arrancas en 0,2, obtienes 0,512; 0,7995; 0,5129; 0,7995; 0,5130; 0,7995, y así. Se instala en un ciclo de dos valores, aproximadamente 0,5130 y 0,7995.

Hay una comprobación más fina. Cada uno de esos dos valores es un punto fijo del mapa aplicado dos veces. Su estabilidad se decide con el producto de las derivadas en los dos puntos. Con r igual a 3,2, ese producto vale 0,16. Es menor que uno en valor absoluto, de modo que el ciclo es estable. Con eso se explica por qué la simulación se queda ahí: el punto fijo perdió estabilidad y el ciclo de dos la ganó. El cambio ocurre en r igual a 3, donde la derivada en el punto fijo pasa por menos uno.

### Ejemplo 3: dos arranques casi iguales en el caos

Con r igual a 4 se comparan dos órbitas que arrancan en 0,2 y en 0,2000001. La diferencia inicial es de una diezmillonésima. Tras el primer paso ambas valen 0,64 y su diferencia es de unas 2,4 diezmillonésimas: se multiplicó por 2,4, que es justo la derivada del mapa en 0,2. Tras cinco pasos, la diferencia es de unas 3,9 millonésimas. Tras diez, de unas 9,1 cienmilésimas. Tras quince, de unas 5,3 diezmilésimas. Tras veinte, 0,11. En el paso 22, la diferencia supera 0,3, y en el 23 es de 0,85: ya no hay relación entre las dos.

El crecimiento no es uniforme: entre los pasos 5 y 10 la diferencia se multiplica por unas 23, entre el 10 y el 15 por unas 6 y entre el 15 y el 20 por unas 200. Pero en promedio, del paso 5 al 20 pasa de 3,9e-6 a 0,11, un factor de unos 28.000, que equivale a multiplicar por 2 en cada uno de los quince pasos. Eso encaja con el exponente teórico, logaritmo natural de 2, para r igual a 4. Una enseñanza práctica: una condición inicial conocida con siete cifras decimales ofrece unos veinte pasos de predicción fiable. Una calculadora con más cifras no cambia el fondo del asunto, solo lo retrasa.

```python
a, b = 0.2, 0.2000001
for n in range(1, 24):
    a = 4 * a * (1 - a)
    b = 4 * b * (1 - b)
    if n in (5, 10, 15, 20, 22):
        print(n, abs(a - b))
```

### Ejemplo 4: calcular el exponente de Lyapunov

Para el mapa logístico, la derivada es r por uno menos dos x. El exponente se estima promediando el logaritmo natural de su valor absoluto a lo largo de una órbita larga, tras descartar un transitorio. Con r igual a 2,5, el promedio sale menos 0,693. Es negativo y coincide con el logaritmo de 0,5, el valor absoluto de la derivada en el punto fijo. Con r igual a 3,2 sale menos 0,916: ciclo estable. Con r igual a 3,5 sale menos 0,873: ciclo estable de periodo cuatro. Con r igual a 3,9 sale 0,495: positivo, hay caos. Con r igual a 4 sale 0,6931, que es el logaritmo natural de 2.

Lo que enseña este ejemplo es que el signo del exponente separa los regímenes, y que el valor numérico mide la velocidad. Con r igual a 4 el error se duplica en cada paso. Con r igual a 3,9 crece más despacio, aproximadamente un 64 por ciento por paso, porque e elevado a 0,495 vale cerca de 1,64. Se usaron doscientas mil iteraciones tras mil de transitorio. Con muchas menos iteraciones, el último decimal ya cambia.

```python
import math
r, x, s = 3.9, 0.3, 0.0
for _ in range(1000):
    x = r * x * (1 - x)
for _ in range(200000):
    s += math.log(abs(r * (1 - 2 * x)))
    x = r * x * (1 - x)
print(s / 200000)
```

### Ejemplo 5: horizonte de predicción

El tiempo de predicción es aproximadamente el logaritmo natural de la tolerancia dividida por el error inicial, dividido por lambda. Con r igual a 4, lambda es 0,6931 por paso. Supón un error inicial de 1e-7 y que aceptamos un error de hasta 1. Entonces el horizonte es el logaritmo natural de diez millones, que es 16,12, dividido por 0,6931, es decir, unos 23,3 pasos. En el Ejemplo 3 observamos que la diferencia superó 0,3 en el paso 22: la estimación es consistente.

Ahora mejora la medición mil millones de veces, a 1e-16, que es aproximadamente el límite de la doble precisión. El horizonte pasa a unos 53,2 pasos. Es decir, después de un esfuerzo enorme, se ganan unos treinta pasos. El horizonte crece con el logaritmo de la precisión: cada vez que se multiplica la precisión por diez, se ganan unos 3,3 pasos, que es el logaritmo de diez dividido por lambda. Es una conclusión práctica con una enseñanza política: por eso no es sensato prometer predicciones precisas a largo plazo de sistemas caóticos, por muy buenos que sean los instrumentos. Es una regla de orden de magnitud y no una garantía.

### Ejemplo 6: dimensión de un fractal

El conjunto de Cantor tiene en cada paso 2 trozos, cada uno un tercio del anterior. Por tanto N vale 2 y el factor de reducción es un tercio. La dimensión es el logaritmo de 2 dividido por el logaritmo de 3. Con calculadora: 0,6931 entre 1,0986, que da 0,6309. Es menor que uno, lo que cuadra con la intuición: el conjunto está hecho de polvo, con menos «cuerpo» que un segmento.

El triángulo de Sierpinski tiene 3 copias a la mitad. La dimensión es el logaritmo de 3 dividido por el logaritmo de 2, es decir, 1,0986 entre 0,6931, o sea 1,5850. Es mayor que uno y menor que dos. La curva de Koch tiene 4 copias a un tercio: logaritmo de 4 entre logaritmo de 3, que da 1,2619. Una comprobación de sentido común: la curva de Koch es más «llena» que una línea, pero no llega a rellenar el plano. Y una línea recta, con 3 copias a un tercio, daría logaritmo de 3 entre logaritmo de 3, igual a uno, como debe ser.

```python
import math
print(math.log(2)/math.log(3), math.log(3)/math.log(2), math.log(4)/math.log(3))
```

### Ejemplo 7: el caos de papel se rompe en el ordenador

La regla «duplica y quédate con la parte decimal» se escribe x de n más uno igual a dos x de n módulo uno. Sobre el papel, con un arranque irracional, la órbita no se repite nunca y es sensible: duplicar una diferencia en cada paso. En el ordenador, con el arranque 0,1 y números de doble precisión, el resultado a partir del paso 55 es cero y se queda en cero para siempre.

La razón es que un número de doble precisión guarda unos 52 bits de mantisa, y cada duplicación desplaza todos los bits un lugar a la izquierda y descarta el primero, de modo que se introduce un cero por la derecha. Tras unos 55 pasos, no queda ningún bit distinto de cero. El caos teórico, convertido en una regla con memoria finita, se degenera en un punto fijo. Es una lección de método: cuando un resultado dependa críticamente de infinitas cifras, hay que revisar con qué precisión se calcula. Y es la razón por la que los generadores pseudoaleatorios se diseñan con mucho más cuidado que una simple regla caótica.

```python
x, n = 0.1, 0
while x != 0 and n < 200:
    x = (2 * x) % 1
    n += 1
print(n, x)
```

### Ejemplo 8: Lorenz, dos trayectorias que se separan

Con los parámetros clásicos (diez, veintiocho y ocho tercios) se integra el sistema con un método de Runge-Kutta de cuarto orden y paso 0,001, desde el punto uno, uno, uno y desde el mismo punto con 1e-8 de diferencia en x. La distancia entre ambas, en la unidad del modelo, es de unas 1,6e-7 en t igual a 15,25, de unas 8,7e-6 en t igual a 20,25, de unas 0,015 en t igual a 25,25 y de unas 0,15 en t igual a 30,25. Hacia t igual a 35 ya es del tamaño del atractor.

Se puede estimar la rapidez de la separación. Entre t igual a 15,25 y 25,25, el crecimiento medio es el logaritmo de 0,0146 entre 1,65e-7, dividido por diez, que da unos 1,14 por unidad de tiempo. Entre 20,25 y 30,25 sale unos 0,98. Son valores del orden de 1, razonablemente cercanos al exponente de Lyapunov principal de este sistema, que en la literatura se cita alrededor de 0,9 (consulta en línea no verificada del valor exacto). Los primeros instantes muestran un comportamiento irregular, normal mientras la diferencia se orienta hacia la dirección más inestable. Y conviene recordar que la cifra depende del paso y del método, por lo que los números intermedios no deben tomarse como valores universales.

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten. Reconocerlos con antelación es la mejor vacuna.

El primero es creer que caos significa azar. No lo significa. Un sistema caótico sigue una regla exacta; lo que ocurre es que amplifica los errores. Dos corridas con el mismo arranque exacto dan resultados idénticos. El azar genuino, en cambio, no se reproduce aunque se repita todo.

El segundo es pensar que «sensible a las condiciones iniciales» quiere decir «cualquier cambio pequeño cambia todo de inmediato». La separación crece exponencialmente, pero hace falta tiempo para que sea visible. Durante los primeros pasos, las órbitas vecinas siguen siendo vecinas. Y el crecimiento se detiene cuando la separación alcanza el tamaño del atractor.

El tercero es el llamado efecto mariposa leído de forma literal. La imagen sugiere que un aleteo causa una tormenta. Lo que afirma el resultado matemático es otra cosa: que en ciertos sistemas, predecir con detalle más allá de un horizonte es imposible en la práctica, porque cualquier error mínimo se amplifica. No es una afirmación de causa y efecto sobre un caso concreto.

El cuarto es confundir un punto fijo con un punto que se observa. Un punto fijo inestable existe en las ecuaciones, pero una simulación nunca lo muestra, porque cualquier perturbación lo abandona. Que algo exista matemáticamente no significa que se vea.

El quinto es olvidar el transitorio. Si calculas el exponente de Lyapunov o dibujas un diagrama de bifurcación sin descartar las primeras iteraciones, mezclas el camino hacia el atractor con el atractor mismo. Se descartan cientos o miles de pasos antes de medir.

El sexto es interpretar un exponente positivo como prueba suficiente de caos. Una órbita que se escapa al infinito también tiene separación exponencial, y eso no es caos. Hace falta que el sistema sea acotado y que la órbita no sea periódica.

El séptimo es pensar que más precisión numérica arregla el problema. Mejorar la precisión de una medida mil millones de veces alarga el horizonte de predicción en una cantidad modesta y fija, no lo multiplica. Para sistemas caóticos, la predicción a largo plazo de detalles es inalcanzable en principio, no solo por falta de ordenadores.

El octavo es creer que una simulación caótica con un paso más fino es «la verdadera». Dos simulaciones correctas con pasos distintos se separan igualmente. Lo que se valida es que reproduzcan el mismo atractor y las mismas estadísticas, no la misma trayectoria punto a punto.

El noveno es suponer que una dimensión fractal medida sobre datos es una propiedad exacta. Depende del rango de escalas elegido, del ruido y de la cantidad de datos. Un valor fraccionario obtenido con una serie corta puede ser un artefacto.

El décimo es afirmar con aplomo, a partir de una serie, que «es caótica» o que «es azarosa». Ambas afirmaciones suelen ir más allá de lo que los datos permiten. La conclusión honesta es proporcional a la evidencia y menciona las alternativas.

El undécimo es suponer que un generador basado en una regla caótica es buen generador de números aleatorios. La regla puede degenerar con precisión finita, como se vio con la duplicación, y puede tener correlaciones fuertes aunque su aspecto sea irregular.

Y un malentendido de fondo: pensar que predecir caos o azar con inteligencia artificial o con computación cuántica es una cuestión de más potencia. En un sorteo genuinamente aleatorio no hay estructura que aprender. En un sistema caótico hay estructura, pero el horizonte está limitado por la sensibilidad y por el error de medición, no por la potencia de cálculo.

## Glosario bilingüe

- **Sistema dinámico / dynamical system**: sistema cuyo estado evoluciona con el tiempo según una regla.
- **Determinista / deterministic**: que el estado actual fija por completo los estados futuros.
- **Mapa iterado / iterated map**: función que se aplica una y otra vez, usando cada salida como siguiente entrada.
- **Órbita / orbit**: sucesión de estados que produce un mapa a partir de un arranque.
- **Mapa logístico / logistic map**: mapa x(n+1) = r·x(n)·(1 − x(n)), modelo clásico de una población con freno.
- **Parámetro de control / control parameter**: cantidad fija, como r, que se varía entre simulaciones.
- **Punto fijo / fixed point**: valor que la regla deja sin cambiar.
- **Estabilidad / stability**: capacidad de un equilibrio de atraer a los estados cercanos.
- **Estabilidad lineal / linear stability**: análisis de estabilidad con la aproximación lineal cerca de un equilibrio.
- **Bifurcación / bifurcation**: cambio cualitativo del comportamiento al variar un parámetro.
- **Duplicación de periodo / period doubling**: bifurcación en la que un ciclo se sustituye por otro del doble de longitud.
- **Diagrama de bifurcación / bifurcation diagram**: gráfica de los valores a largo plazo frente al parámetro.
- **Constante de Feigenbaum / Feigenbaum constant**: razón límite, cercana a 4,67, entre intervalos sucesivos de duplicación.
- **Caos determinista / deterministic chaos**: comportamiento acotado, no periódico y sensible, producido por una regla sin azar.
- **Sensibilidad a las condiciones iniciales / sensitive dependence on initial conditions**: separación exponencial de trayectorias vecinas.
- **Exponente de Lyapunov / Lyapunov exponent**: tasa media de crecimiento exponencial de una separación pequeña.
- **Horizonte de predicción / prediction horizon**: tiempo hasta que un error inicial pequeño alcanza una tolerancia dada.
- **Atractor / attractor**: conjunto hacia el que tienden las órbitas de una región.
- **Cuenca de atracción / basin of attraction**: conjunto de arranques que terminan en un atractor.
- **Atractor extraño / strange attractor**: atractor con estructura fractal y sensibilidad interna.
- **Sistema de Lorenz / Lorenz system**: sistema de tres ecuaciones que produce un atractor caótico en tiempo continuo.
- **Retrato de fase / phase portrait**: dibujo de trayectorias en el espacio de estados.
- **Espacio de fases / phase space**: espacio cuyos ejes son las variables de estado.
- **Sección de Poincaré / Poincaré section**: registro del estado en los cruces de una superficie elegida.
- **Fractal / fractal**: conjunto con estructura en todas las escalas, a menudo autosemejante.
- **Dimensión fractal / fractal dimension**: medida de la «rugosidad» de un conjunto, no necesariamente entera.
- **Conteo de cajas / box counting**: método que estima la dimensión contando cajas necesarias para cubrir un conjunto.
- **Integración numérica / numerical integration**: avance paso a paso de un sistema continuo.
- **Reconstrucción por retardos / delay embedding**: construcción de vectores con valores retrasados de una sola serie.
- **Ruido de medición / measurement noise**: error añadido a lo observado sin afectar a la dinámica.
- **Pseudoaleatorio / pseudorandom**: producido por una regla determinista con propiedades estadísticas de azar.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás iterar un mapa a mano y con código, calcular puntos fijos, decidir su estabilidad con la derivada y reconocer, mirando una órbita, si el sistema se asienta, oscila o deambula. Podrás explicar con tus palabras por qué el mapa logístico pasa de un equilibrio a ciclos de dos, cuatro y ocho valores, y finalmente al caos, y leer un diagrama de bifurcación.

Podrás cuantificar la sensibilidad: calcular el exponente de Lyapunov de un mapa, interpretar su signo y estimar un horizonte de predicción con un error inicial y una tolerancia dados. Podrás explicar por qué mejorar la precisión de la medida rinde tan poco en un sistema caótico.

Podrás describir qué es un atractor extraño y cómo el estirar y plegar produce sensibilidad sin perder el acotamiento. Podrás leer un retrato de fase y una sección de Poincaré, simular el sistema de Lorenz con un método numérico de cuarto orden y comprobar la divergencia de dos trayectorias. Podrás calcular la dimensión de un fractal autosemejante.

Podrás distinguir caos determinista de azar genuino y de ruido, saber qué pruebas ayudan y cuáles no, y reconocer que reconstruir un atractor a partir de una sola serie requiere cuidado. Y por encima de todo podrás hablar con prudencia: decir qué afirma un resultado, con qué supuestos y hasta dónde llega, sin vender certezas ni donde no las hay ni donde sí las hay.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con una pregunta simple: qué ocurre al repetir una regla. Los mapas iterados dan el vocabulario, y el mapa logístico, el ejemplo con el que casi todo se ve. En seguida aparece lo más tranquilo que puede hacer un sistema, quedarse quieto, y con él la pregunta de cuándo esa quietud es estable. Los puntos fijos y su criterio de la derivada contestan.

Al mover el parámetro, la quietud se rompe. Las bifurcaciones cuentan cómo un equilibrio pasa a ser un ciclo de dos, luego de cuatro, y cómo esa cascada acumula en el borde del caos. En el caos, la pregunta cambia de forma: ya no se trata de adónde va el sistema, sino de cuánto se separan dos futuros que empezaron juntos. La sensibilidad inicial lo describe y Lyapunov lo mide. De ahí cuelga el horizonte de predicción, que traduce un número abstracto en una consecuencia práctica.

El segundo hilo es geométrico. Los atractores dicen adónde va el sistema, y cuando el atractor tiene estructura fina aparece el atractor extraño. Los fractales y su dimensión son el lenguaje para describir esa estructura. El sistema de Lorenz es el ejemplo en tiempo continuo, y para estudiarlo hacen falta los retratos de fase, la sección de Poincaré y un buen entendimiento de la integración numérica y de la estabilidad lineal en varias variables.

El tercer hilo es epistemológico, de conocimiento. Casi nunca vemos el sistema completo: vemos una serie con ruido. La reconstrucción del espacio de fases propone un método para recuperar la forma; el ruido de medición muestra lo frágil que es ese método, y los límites para inferir determinismo ponen freno a la tentación de concluir demasiado. La comparación entre caos y azar retoma el asunto en clave de qué pruebas pueden distinguirlos, y la clase final lo cierra con la pseudoaleatoriedad: qué sirve y qué no sirve de una regla caótica para fabricar números que parezcan azarosos.

Si miras el mapa del principio, verás que casi cada clase de la segunda fase retoma una idea del núcleo en una situación más realista. La estabilidad lineal vuelve sobre los puntos fijos, la duplicación de periodo sobre las bifurcaciones, el Lyapunov numérico sobre Lyapunov y la dimensión fractal sobre los fractales. Es deliberado: cada idea vuelve dos veces, la primera para entenderla y la segunda para usarla con datos y con ordenador, donde aparecen los límites.

## Debates abiertos y límites

El caos es un campo con definiciones, matices y discusiones vivas. Conviene conocerlas para no convertir una convención en un dogma.

Un primer asunto es la propia definición de caos. Hay varias, y no son equivalentes en todos los casos. Unas piden sensibilidad, acotamiento y no periodicidad. Otras añaden transitividad topológica o densidad de órbitas periódicas. Para los ejemplos del bloque las diferencias no importan, pero para teoremas precisos sí. Por eso, cuando se lea una fuente, conviene fijarse en qué definición usa.

Un segundo asunto es el papel del ruido. En el mundo real, casi todo sistema tiene una parte aleatoria. Un modelo puramente determinista es una idealización útil, y la pregunta de cuánto caos determinista hay realmente en un fenómeno concreto, como el clima, la economía o las poblaciones biológicas, suele tener respuestas matizadas y a veces discutidas. Este bloque no afirma que ningún fenómeno concreto sea caótico; ofrece herramientas para plantear la pregunta con cuidado.

Un tercer asunto es la inferencia desde datos. Las técnicas de dimensión y de Lyapunov a partir de series fueron muy populares, y también muy criticadas, porque pueden dar resultados engañosos con series cortas, con ruido con memoria o con datos filtrados. La práctica moderna insiste en series de control y en prudencia. Es un buen ejemplo de un método cuyo uso crítico importa más que su fórmula.

Un cuarto asunto es el estatus de las simulaciones. Un resultado numérico de un sistema caótico es una trayectoria posible, no la trayectoria. La confianza se deposita en las propiedades que no dependen del detalle: el atractor, las estadísticas, los exponentes. Hay una literatura técnica sobre cuándo una simulación imperfecta «sombrea» una trayectoria verdadera, y sus resultados son parciales. Conviene mencionar que existe y no pretender cerrarla aquí.

También hay un límite que no depende de opiniones. La aritmética de los ordenadores es finita, y todos los resultados numéricos de este bloque son aproximaciones con una precisión declarada. Los valores citados, como 0,693, 0,495 o 1,5850, se comprobaron con código y aparecen redondeados. Las constantes universales y los exponentes de sistemas clásicos que se mencionan sin demostrar, como el cociente de Feigenbaum o el exponente de Lorenz, deben contrastarse con fuente primaria cuando importe.

Por último, una advertencia general. Los ejemplos de poblaciones, de atmósfera o de series son ejercicios ficticios de modelado. No son pronósticos, no son consejos de inversión y no sirven para predecir ningún sorteo. Cuando un modelo se aplique a un caso real, sus parámetros, su validez y su horizonte dependen de datos y de una validación que este bloque no hace.

## Cómo estudiar el bloque

Sigue la secuencia del mapa. La segunda fase da por sabida la primera, y casi cada clase de ella reutiliza el mapa logístico o el sistema de Lorenz con otra pregunta. Una rutina razonable por clase tiene cinco pasos.

Primero, lee la pregunta de la clase y anota qué crees que va a pasar, con una predicción escrita. Segundo, lee la explicación sin prisa y con lápiz. Tercero, reproduce el ejemplo con papel o con una calculadora antes de mirar el resultado. Cuarto, escribe el código, ejecútalo y juega: cambia el parámetro, cambia el arranque, mira qué se rompe. Quinto, haz la autoevaluación y regresa a la explicación solo para lo que fallaste.

Reparte el esfuerzo con sentido. Las diez primeras clases piden tiempo de comprensión y de experimentación; las quince siguientes, tiempo de práctica con casos y de lectura crítica. Si una idea se resiste, no insistas más de una sesión larga: avanza y regresa. Muchas ideas del caos se aclaran cuando se ven en otro contexto.

Un hábito particularmente rentable en este bloque es el de las dos corridas. Cada vez que simules algo, simúlalo dos veces con arranques casi iguales y con pasos distintos, y compara. Verás de primera mano qué parte del resultado es robusta y qué parte es un artefacto. Otro hábito es dibujar: el diagrama de telaraña, el de bifurcación y el retrato de fase enseñan más que una página de fórmulas.

Mantén un cuaderno de errores, con la causa y la forma de detectarlos. Y practica explicar en voz alta, como si hablaras con alguien que no sabe nada, la diferencia entre «determinista» y «predecible». Si puedes hacerlo sin recurrir a la palabra azar para rellenar, has entendido lo esencial. Estudiar un poco cada día rinde más que una maratón semanal.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan todas estas condiciones a la vez. Has estudiado las veinticinco clases en su secuencia, con los ejercicios hechos y el código ejecutado. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los ocho ejemplos guiados de este documento, justificando cada paso.

Como prueba final, intenta lo siguiente sin mirar. Encuentra los puntos fijos del mapa logístico con un r dado y decide su estabilidad. Explica por qué con r igual a 3,2 aparece un ciclo de dos valores. Calcula el exponente de Lyapunov de un mapa con un programa corto y explica qué dice su signo. Estima el horizonte de predicción para un error inicial dado. Calcula la dimensión de un fractal autosemejante. Y explica por qué una regla caótica sobre el papel puede degenerar en un ordenador y por qué una serie de apariencia irregular no prueba que sea azarosa.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: ninguna de las veinticinco está desarrollada, y ninguna se considerará completa sin una revisión humana independiente.

## Referencias

- Lorenz, E. N., «Deterministic Nonperiodic Flow», *Journal of the Atmospheric Sciences*, 1963: artículo clásico del sistema de Lorenz y de la sensibilidad a las condiciones iniciales. Consulta en línea no verificada de volumen y páginas.
- May, R. M., «Simple mathematical models with very complicated dynamics», *Nature*, 1976: divulgación influyente del mapa logístico y de su cascada de bifurcaciones. Consulta en línea no verificada de volumen y páginas.
- Li, T.-Y. y Yorke, J. A., «Period Three Implies Chaos», *American Mathematical Monthly*, 1975: artículo que popularizó el término «caos» en matemáticas. Consulta en línea no verificada de volumen y páginas.
- Strogatz, S. H., *Nonlinear Dynamics and Chaos*: manual de referencia para mapas, bifurcaciones, Lorenz y fractales. Consulta en línea no verificada de la edición.
- Mandelbrot, B. B., *The Fractal Geometry of Nature*: obra clásica sobre geometría fractal. Consulta en línea no verificada de la edición.
- Takens, F., trabajo sobre la detección de atractores extraños en turbulencia (1981), origen del teorema de reconstrucción por retardos. Consulta en línea no verificada de los datos bibliográficos.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B27 Teoremas límite](../B27/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B29 Medida y ergodicidad →](../B29/README.md)**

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
