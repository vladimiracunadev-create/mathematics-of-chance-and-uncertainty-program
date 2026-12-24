<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 03 — Funciones y cálculo

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 41 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-41-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B02 Álgebra elemental](../B02/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B04 Álgebra lineal →](../B04/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 03 — Funciones y cálculo](../../assets/diagramas/bloques/B03.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque enseña el lenguaje con el que las matemáticas describen el cambio. Hasta ahora, en [B01](../B01/README.md) y [B02](../B02/README.md), trabajaste con números fijos y con expresiones donde una letra ocupa el lugar de un número. Aquí damos un paso más: una cantidad depende de otra, y nos preguntamos cómo se comporta esa dependencia. Cuánto sube la temperatura a medida que pasan las horas. Cuánto dinero se acumula si cada mes se añade algo. Cuán empinada es una curva en un punto concreto.

La herramienta central es la función. Una función es una regla que a cada valor de entrada le asigna un único valor de salida. Parece poco, pero casi todo lo que se modela en ciencia, economía o computación es una función disfrazada. Una densidad de probabilidad es una función. Una pérdida que un algoritmo quiere minimizar es una función. Un precio que depende del tiempo es una función.

Sobre esa idea se construye el cálculo. El cálculo tiene dos ideas grandes que parecen opuestas y resultan ser la misma moneda. La primera es la derivada: mide con qué rapidez cambia una función en un punto. La segunda es la integral: acumula una cantidad que varía, como el área bajo una curva. El teorema fundamental del cálculo une las dos y explica por qué deshacer una es calcular la otra.

El bloque tiene veintiocho clases. Empieza con las funciones en sí: su dominio, cómo se componen y cuándo se pueden invertir. Sigue con los límites y la continuidad, que son el cimiento riguroso. Después viene la derivada con todas sus reglas y aplicaciones, la integral con sus técnicas, las series y el desarrollo de Taylor, y la optimización de una variable. Cierra con una introducción a las funciones de varias variables: derivadas parciales, gradiente, hessiano, integrales múltiples y cambios de variables.

La justificación del bloque en el programa es concreta: el cálculo requiere una cadena de conceptos y una introducción multivariable que será usada en optimización. Dicho sin rodeos, si más adelante quieres entender cómo una máquina «aprende» ajustando números, o cómo se calcula una esperanza como un área, necesitas estas herramientas.

Una advertencia de honestidad sobre el estado del material. El temario de las veintiocho clases está revisado, pero las clases de este bloque son fichas por desarrollar: todavía no están escritas. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Esta guía, en cambio, sí está redactada completa: explica el contenido de todo el bloque para que sepas qué vas a estudiar y cómo encaja.

## Por qué está en ese lugar de la ruta

B03 tiene un solo prerrequisito de bloque: [B02](../B02/README.md), el álgebra elemental. La razón es práctica. Para trabajar con funciones necesitas manipular expresiones con soltura: despejar una variable, factorizar, operar con potencias y raíces, resolver ecuaciones sencillas. Cada vez que derives o integres, el cálculo en sí será corto y el álgebra a su alrededor será larga. Quien llega con álgebra frágil suele culpar al cálculo de errores que en realidad nacen en un signo o en un paréntesis.

También hay una razón de orden lógico. La probabilidad continua, que aparecerá más adelante, se escribe con integrales: la probabilidad de que una medida caiga en un intervalo es el área bajo una curva. Las series aparecen cuando se suman infinitos casos posibles. Los límites aparecen cuando se pregunta qué ocurre «si repito el experimento muchas veces». Y la optimización de funciones, tanto de una variable como de varias, aparece cuando se ajusta un modelo a datos. Todo eso pide haber pasado antes por este bloque.

Piensa en un mapa de carreteras. B01 y B02 te enseñaron las señales y las reglas de circulación. B03 te da el vehículo: con él puedes llegar a lugares que a pie serían inalcanzables. Pero un vehículo exige aprender a conducirlo, y eso lleva práctica. Por eso este bloque es largo y por eso conviene no saltarse la fase de núcleo conceptual aunque ya hayas visto derivadas en el instituto.

Por último, B03 es donde el programa pasa de lo finito a lo infinito. Hasta aquí casi todo era finito: sumas de pocos términos, ecuaciones con soluciones contables. Aquí se suman infinitos términos y se hacen intervalos infinitamente pequeños. Esa idea es delicada y exige cuidado, y por eso se introduce con calma y con ejemplos que puedas comprobar con código.

## Antes de empezar

Necesitas el álgebra del bloque anterior. En concreto: despejar incógnitas, factorizar polinomios sencillos, trabajar con exponentes y raíces, y resolver ecuaciones de primer y segundo grado. Si dudas de alguna, repasa B02 antes. No hace falta saber programar, aunque los ejemplos usan fragmentos cortos de Python para comprobar números; basta con leer el resultado.

Vienen bien tres hábitos. El primero es dibujar. Casi todo en cálculo tiene una imagen detrás, y un bosquejo rápido evita errores de concepto. El segundo es escribir cada paso, sobre todo al derivar y al integrar, donde un signo perdido arruina el resultado. El tercero es comprobar con un valor concreto: sustituir un número en tu respuesta y ver si tiene sentido.

Sobre la notación. Una función se escribe f(x), que se lee «f de x»: es el valor que la regla f asigna a la entrada x. La derivada de f se escribe f'(x) o df/dx. La integral se escribe con el signo ∫, una «S» alargada que recuerda a «suma». Un límite se escribe lim, con la variable y su destino debajo. Los símbolos nuevos se explican la primera vez que aparecen, y el glosario del final reúne los términos con su equivalente en inglés.

En el texto, los decimales llevan coma, como en español. En el código de ejemplo llevan punto, porque es lo que entiende el lenguaje. Y una nota de ánimo: el cálculo tiene fama de difícil, pero casi siempre por haberse enseñado como una colección de recetas. Aquí vamos a hacer lo contrario. Primero la intuición, luego la definición, después el ejemplo y, por último, el error típico. Si una regla no te convence, pide su razón.

## Mapa del bloque

El bloque tiene veintiocho clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que construyen las ideas básicas: dominio, composición, inversa, límites, continuidad, derivada, integral, series, Taylor y optimización de una variable. La segunda, llamada profundización y transferencia, reúne dieciocho clases que afinan y amplían lo anterior: gráficas, sucesiones, límites laterales, teoremas de existencia, reglas de derivación, técnicas de integración, integrales impropias, series de potencias y el paso a varias variables.

Importa una aclaración sobre el reparto. El número de clases no es igual en cada tema, y no tiene por qué serlo. Los límites y la continuidad ocupan cinco clases porque son delicados. Las derivadas ocupan seis porque tienen muchas reglas y muchas aplicaciones. Las series ocupan solo tres porque se apoyan en los límites ya vistos. La extensión de cada parte refleja cuánto hay que pensar, no cuánto hay que memorizar.

El diagrama siguiente muestra cómo se apoyan unos conceptos en otros. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  FU[Funciones y dominio] --> CO[Composición e inversa]
  FU --> GR[Gráficas y transformaciones]
  CO --> LI[Límites]
  LI --> CT[Continuidad y valor intermedio]
  LI --> SU[Sucesiones y límites infinitos]
  LI --> DE[Derivada]
  DE --> RD[Reglas, cadena e implícita]
  RD --> VM[Valor medio y extremos]
  VM --> OP[Optimización univariada]
  LI --> IN[Integral de Riemann]
  IN --> TF[Teorema fundamental]
  DE --> TF
  TF --> TI[Sustitución, partes e impropias]
  SU --> SE[Series]
  SE --> TA[Taylor y series de potencias]
  DE --> TA
  DE --> MV[Varias variables: gradiente y hessiano]
  OP --> MV
  TI --> IM[Integración múltiple y jacobianos]
  MV --> IM
```

La primera figura agrupa las veintiocho clases por tema, en seis columnas: funciones, límites y continuidad, derivadas, integrales, series y varias variables. Cada columna se lee de arriba abajo. Los colores distinguen los temas, y las flechas del pie muestran de cuál se apoya el siguiente. Es una vista por temas; el orden estricto de estudio es el de la tabla de clases y la secuencia del bloque, que mezcla temas según convenga pedagógicamente.

![Mapa de las veintiocho clases del bloque agrupadas en seis temas](../../assets/diagrams/B03/01-mapa-de-clases.svg)

Fíjate en un detalle del mapa. La clase de optimización univariada, que es del núcleo, aparece en la columna de derivadas porque su herramienta principal es la derivada. Y la clase de Taylor aparece en la de series porque desarrolla una función en una suma infinita. Pero Taylor necesita derivadas, y por eso en el diagrama de flechas recibe una de ellas. Los temas no son compartimentos: se cruzan constantemente.

La segunda figura resume las dos ideas que dan nombre al cálculo, dibujadas sobre una misma curva, la parábola y = x². A la izquierda, la derivada: una recta secante que une dos puntos de la curva gira hasta convertirse en la tangente, y su pendiente es la derivada. A la derecha, la integral: unos rectángulos delgados cubren el área bajo la curva, y su suma se acerca al área exacta a medida que se multiplican.

![Pendiente de la tangente a la izquierda y área bajo la curva a la derecha, sobre la parábola y igual a x al cuadrado](../../assets/diagrams/B03/02-tangente-y-area.svg)

En la parte izquierda, la secante naranja une los puntos de abscisa 0,5 y 1, y tiene pendiente 1,5. La tangente verde toca la curva solo en x = 0,5 y tiene pendiente 1. Es la misma pendiente que da la regla de derivación: la derivada de x² es 2x, y en 0,5 vale 1. A la derecha, los cinco rectángulos tomados por la izquierda suman 0,24, mientras que el área exacta bajo la parábola entre 0 y 1 es un tercio. La diferencia, cerca de 0,09, se encoge al usar más rectángulos. Ambas ideas, la pendiente y el área, son límites; por eso los límites van primero.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B03-C01 — Dominio](B03-C01.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C03 — Composición](B03-C03.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C05 — Inversa](B03-C05.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C07 — Límites](B03-C07.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C09 — Continuidad](B03-C09.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C11 — Derivada](B03-C11.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C13 — Integral](B03-C13.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C15 — Series](B03-C15.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C17 — Taylor](B03-C17.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C19 — Optimización univariada](B03-C19.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C21 — Gráficas y transformaciones](B03-C21.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C22 — Sucesiones y límites de sucesiones](B03-C22.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C23 — Límites laterales e infinitos](B03-C23.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C24 — Teorema del valor intermedio](B03-C24.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C25 — Reglas de derivación y cadena](B03-C25.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C26 — Derivación implícita](B03-C26.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C27 — Teorema del valor medio](B03-C27.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C28 — Extremos y concavidad](B03-C28.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C29 — Integral de Riemann](B03-C29.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C30 — Teorema fundamental del cálculo](B03-C30.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C31 — Integración por sustitución y partes](B03-C31.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C32 — Integrales impropias](B03-C32.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C33 — Series de potencias y radio de convergencia](B03-C33.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C34 — Funciones multivariables](B03-C34.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C35 — Derivadas parciales y gradiente](B03-C35.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C36 — Hessiano y aproximación local](B03-C36.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C37 — Integración múltiple](B03-C37.md) | 📝 ficha (por desarrollar) | B02 |
| [B03-C38 — Jacobianos y cambios de variables](B03-C38.md) | 📝 ficha (por desarrollar) | B02 |
<!-- clases:fin -->

## Clase por clase

Cada ficha describe qué se estudia, no que la clase ya esté escrita. Las veintiocho clases de este bloque son fichas por desarrollar. Se presentan en el orden de la secuencia de estudio, y cada una indica con qué otras se conecta.

### B03-C01 — Dominio

La pregunta de esta clase es: ¿para qué valores de entrada tiene sentido una función? El dominio es el conjunto de entradas permitidas, y el recorrido es el conjunto de salidas que realmente se alcanzan. La idea central es que una función no es solo una fórmula, sino una fórmula acompañada del conjunto donde se usa. La fórmula 1/x no admite x = 0, porque no se puede dividir entre cero. La raíz cuadrada real de x no admite negativos.

Un ejemplo breve: f(x) = raíz de (x − 3) está definida solo cuando x − 3 es mayor o igual que cero, es decir, para x mayor o igual que 3. Su dominio es el intervalo desde 3 hasta el infinito. Esa condición se obtiene resolviendo una desigualdad, algo que conecta con el álgebra de B02.

Lo que más cuesta es recordar que dos fórmulas iguales pueden ser funciones distintas si sus dominios difieren. También cuesta distinguir dominio de recorrido. La clase conecta con Composición, donde el dominio de una función debe cuadrar con el recorrido de la otra, y con Límites, donde importa qué puntos están «cerca» del dominio.

### B03-C03 — Composición

La pregunta es: ¿qué pasa si la salida de una función se usa como entrada de otra? Componer es encadenar. Si f convierte metros en pies y g convierte pies en pasos, la composición convierte metros en pasos. Se escribe (g∘f)(x) = g(f(x)): primero actúa f, después g, y el orden importa.

Un ejemplo concreto: con f(x) = x + 1 y g(x) = x², la composición g(f(x)) da (x + 1)², pero f(g(x)) da x² + 1. Con x = 2, la primera vale 9 y la segunda vale 5. Componer no es conmutativo. Además, el dominio de la composición es el conjunto de x tales que f(x) está en el dominio de g.

Cuesta leer las composiciones de dentro hacia fuera y no confundirlas con el producto de funciones. La clase prepara directamente la regla de la cadena en Reglas de derivación y cadena, y la idea de deshacer una composición en Inversa. Casi todo modelo moderno es una composición larga de funciones sencillas.

### B03-C05 — Inversa

La pregunta es: ¿puedo deshacer lo que hizo una función? La inversa de f es la función que devuelve cada salida a su entrada original. Si f multiplica por 2 y suma 3, su inversa resta 3 y divide entre 2. Se escribe f⁻¹, y no hay que confundir ese «menos uno» con una potencia: no significa 1 sobre f.

Un ejemplo: f(x) = 2x + 3. Para hallar la inversa se despeja x en y = 2x + 3, lo que da x = (y − 3)/2. Con x = 4, f vale 11, y la inversa de 11 devuelve 4. Una función tiene inversa solo si no repite salidas, es decir, si es inyectiva. La parábola x² no la tiene en todo el eje, pero sí si se restringe a x mayor o igual que 0.

Lo que más cuesta es la restricción del dominio y el hecho de que la gráfica de la inversa es el reflejo de la original respecto de la recta y = x. La clase conecta con Composición, porque f⁻¹ compuesta con f da la identidad, y más adelante con la derivada de funciones inversas, como el logaritmo y la raíz.

### B03-C07 — Límites

La pregunta es: ¿hacia qué valor se acerca una función cuando la entrada se acerca a un punto, sin necesidad de llegar a él? Es la idea que sostiene todo el cálculo. El límite de f(x) cuando x tiende a a es el número L al que f(x) se acerca tanto como se quiera, con tal de acercar x lo bastante a a.

Un ejemplo: f(x) = (x² − 4)/(x − 2) no está definida en x = 2, porque da cero entre cero. Pero para cualquier x distinto de 2 se simplifica a x + 2. Al acercarse x a 2, f(x) se acerca a 4. Con x = 2,001 sale 4,001 y con x = 1,999 sale 3,999. El límite es 4 aunque la función no valga nada en 2.

Cuesta aceptar que el límite se calcula con puntos cercanos y no con el punto mismo. También cuesta la definición formal con épsilon y delta, que se introduce despacio. La clase conecta con Continuidad, que exige que el límite coincida con el valor, y con Derivada e Integral, que son límites en esencia.

### B03-C09 — Continuidad

La pregunta es: ¿cuándo una función se puede dibujar sin levantar el lápiz? Una función es continua en un punto si existe su valor allí, existe su límite, y ambos coinciden. Es la condición que garantiza que pequeños cambios en la entrada producen pequeños cambios en la salida.

Un ejemplo: la función que vale 1 si x es menor que 0 y vale 2 si x es mayor o igual que 0 salta en 0. Por la izquierda se acerca a 1 y por la derecha a 2, así que el límite no existe y la función no es continua en ese punto. Los polinomios, en cambio, son continuos en todas partes.

Lo que más cuesta es distinguir los tipos de discontinuidad: evitable, de salto o infinita. La clase conecta con Límites, de los que depende por completo, con Teorema del valor intermedio, que explota la continuidad, y con Derivada, porque una función derivable es siempre continua.

### B03-C11 — Derivada

La pregunta es: ¿con qué rapidez cambia una función en un punto? La derivada es la pendiente de la recta tangente. Se define como el límite del cociente incremental: (f(x + h) − f(x))/h cuando h tiende a cero. Ese cociente es la pendiente de una secante, y al achicar h la secante gira hasta ser la tangente.

Un ejemplo: para f(x) = x² en x = 3, el cociente da (6h + h²)/h = 6 + h, que tiende a 6. La derivada de x² en 3 es 6, y en general es 2x. Interpretada como velocidad, si la posición es x², la velocidad en el instante 3 es 6 unidades por unidad de tiempo.

Cuesta ver la derivada como un número que depende del punto, y a la vez como una nueva función. También cuesta entender que existe aunque no se pueda calcular con una tabla. La clase conecta con Límites, de donde nace, con Reglas de derivación y cadena, que la hacen manejable, y con Optimización, que la usa para hallar máximos.

### B03-C13 — Integral

La pregunta es: ¿cuánto se acumula cuando una cantidad varía? La integral definida mide el área con signo entre una curva y el eje horizontal, y más en general la acumulación total de una tasa. Se escribe con el signo ∫, los límites de integración y el diferencial dx, que recuerda el ancho de cada franja minúscula.

Un ejemplo: si un depósito se llena a 2 litros por minuto durante 5 minutos, se acumulan 10 litros, que es el área de un rectángulo de base 5 y altura 2. Si la tasa cambia, la integral generaliza esa cuenta. El área bajo y = x² entre 0 y 1 es un tercio.

Cuesta entender que la integral cuenta área por encima del eje con signo positivo y por debajo con signo negativo. La clase presenta la idea intuitiva; el rigor llega en Integral de Riemann. Conecta con Teorema fundamental del cálculo, que la une a la derivada, y con la probabilidad continua más adelante en el programa.

### B03-C15 — Series

La pregunta es: ¿tiene sentido sumar infinitos números? A veces sí. Una serie es la suma de los términos de una sucesión, y converge si las sumas parciales se acercan a un valor fijo. La serie 1/2 + 1/4 + 1/8 + … suma 1, porque cada término cubre la mitad de lo que falta.

Un ejemplo: la serie geométrica con primer término a y razón r, con r de valor absoluto menor que 1, suma a/(1 − r). Con a = 1 y r = 1/2 da 2. En cambio, la serie armónica 1 + 1/2 + 1/3 + … no converge, aunque sus términos tiendan a cero: tras mil términos suma cerca de 7,49 y sigue creciendo sin cota.

Lo que más cuesta es aceptar que términos que tienden a cero no garantizan convergencia. La clase conecta con Sucesiones y límites, que es su base, con Taylor y Series de potencias, que son series con una variable, y con la probabilidad discreta, donde se suman infinitos casos.

### B03-C17 — Taylor

La pregunta es: ¿puedo aproximar una función complicada con polinomios? El polinomio de Taylor de una función en un punto usa sus derivadas allí para construir un polinomio que se le parece cada vez más al añadir términos. Es la idea de «sustituir una curva por una recta, luego por una parábola, y así sucesivamente».

Un ejemplo: la exponencial e^x cerca de 0 se aproxima por 1 + x + x²/2 + x³/6 + …, donde el denominador es el factorial del exponente. Con x = 0,5, los términos hasta grado 3 suman 1,6458, y el valor real es 1,6487. El error se mide con un término de resto.

Cuesta saber hasta dónde es fiable la aproximación y qué es el resto. La clase conecta con Derivada, que da los coeficientes, con Series, porque Taylor es una serie, y con Optimización y Hessiano, que usan aproximaciones de segundo orden.

### B03-C19 — Optimización univariada

La pregunta es: ¿qué valor de la entrada hace máxima o mínima la salida? Es el problema más útil del cálculo. Se buscan los puntos donde la derivada vale cero, se clasifican, y se comparan con los extremos del intervalo si lo hay.

Un ejemplo: con una lámina cuadrada de 12 cm de lado, se recortan cuadrados de lado x en las esquinas y se dobla para hacer una caja. El volumen es x·(12 − 2x)². Su derivada se anula en x = 2, y el volumen vale 128 centímetros cúbicos, el mayor posible.

Cuesta traducir un enunciado en palabras a una función con su dominio, y olvidar comprobar los bordes. La clase conecta con Extremos y concavidad, que da criterios de clasificación, y con Hessiano y aproximación local, que extiende la idea a varias variables.

### B03-C21 — Gráficas y transformaciones

La pregunta es: ¿cómo cambia la gráfica si cambio la fórmula de forma controlada? Sumar una constante desplaza hacia arriba o abajo. Cambiar x por x − a desplaza hacia la derecha. Multiplicar por un número estira o comprime, y un signo negativo refleja.

Un ejemplo: la parábola y = x² se transforma en y = (x − 2)² + 1 desplazándola dos unidades a la derecha y una hacia arriba; su vértice pasa de (0, 0) a (2, 1). Reconocer estas transformaciones permite dibujar curvas sin tabular puntos.

Lo costoso es el sentido del desplazamiento horizontal, que parece contraintuitivo: restar 2 dentro mueve a la derecha. La clase se apoya en Dominio y Composición y sirve de apoyo visual a todo lo que sigue, sobre todo a Extremos y concavidad.

### B03-C22 — Sucesiones y límites de sucesiones

La pregunta es: ¿qué ocurre con una lista infinita de números ordenados cuando avanzamos mucho? Una sucesión es una función definida sobre los números naturales. Su límite, si existe, es el valor al que se acercan sus términos.

Un ejemplo: la sucesión 1/n tiende a 0. Con n = 1000 vale 0,001. La sucesión (1 + 1/n)^n también converge, hacia el número e, que vale aproximadamente 2,71828. En cambio, la sucesión de términos 1, −1, 1, −1, … no converge: oscila.

Cuesta pasar de «se acerca» a una definición precisa con épsilon y N. La clase conecta con Límites de funciones, que son su versión continua, con Series, cuyas sumas parciales forman una sucesión, y con el método de Newton para aproximar raíces.

### B03-C23 — Límites laterales e infinitos

La pregunta es: ¿qué hace la función al acercarse a un punto solo por un lado, o cuando la entrada crece sin tope? El límite lateral por la derecha o por la izquierda describe cada lado por separado. Un límite en el infinito describe el comportamiento a la larga.

Un ejemplo: 1/x cuando x tiende a 0 por la derecha crece sin cota, y por la izquierda decrece sin cota; el límite bilateral no existe. En cambio, cuando x tiende a infinito, 1/x tiende a 0, y la gráfica tiene una asíntota horizontal en el eje x.

Cuesta distinguir «el límite es infinito» de «el límite no existe». La clase conecta con Límites y Continuidad, que ahora se afinan, y con Integrales impropias, donde aparece un límite en el infinito.

### B03-C24 — Teorema del valor intermedio

La pregunta es: si una función continua pasa de un valor a otro, ¿debe pasar por todos los valores intermedios? Sí. Si f es continua en un intervalo cerrado y toma los valores A y B en sus extremos, toma también todo valor entre A y B.

Un ejemplo: f(x) = x³ + x − 1 vale −1 en 0 y vale 1 en 1. Por tanto, existe una raíz entre 0 y 1. Dividiendo el intervalo a la mitad una y otra vez se localiza cerca de 0,6823. Ese procedimiento se llama bisección.

Cuesta ver que el teorema asegura que existe una solución, pero no la calcula. La clase conecta con Continuidad, de la que depende, y con Teorema del valor medio y Extremos, que son otros teoremas de existencia.

### B03-C25 — Reglas de derivación y cadena

La pregunta es: ¿cómo derivo funciones complicadas sin volver siempre a la definición? Se usan reglas: la de la suma, la del producto, la del cociente y la de la cadena. La regla de la cadena trata las composiciones: la derivada de f(g(x)) es f'(g(x)) multiplicada por g'(x).

Un ejemplo: la derivada de sen(x²) es cos(x²) por 2x. En x = 1 vale 2·cos(1), que es 1,0806, y se puede verificar con una diferencia finita muy pequeña. La regla del producto da, para x·sen(x), la suma sen(x) + x·cos(x).

Cuesta olvidar el factor interno al derivar una composición. La clase conecta con Composición, que es su base, con Derivación implícita, que la reutiliza, y con la retropropagación de los modelos de aprendizaje automático, que es la regla de la cadena aplicada a gran escala.

### B03-C26 — Derivación implícita

La pregunta es: ¿cómo derivo cuando y no está despejada? A veces una curva se describe con una ecuación que mezcla x e y, como x² + y² = 25. Se deriva ambos lados respecto de x, recordando que y depende de x, y se despeja la derivada de y.

Un ejemplo: en la circunferencia x² + y² = 25, derivar da 2x + 2y·y' = 0, de donde y' = −x/y. En el punto (3, 4), la pendiente es −3/4. Esa recta tangente es perpendicular al radio, algo que la geometría ya anticipaba.

Cuesta recordar el factor y' que aparece cada vez que se deriva una expresión con y. La clase conecta con Reglas de derivación y cadena, de las que es consecuencia, y con Inversa, porque la derivada de la inversa se obtiene de manera implícita.

### B03-C27 — Teorema del valor medio

La pregunta es: si una función suave pasa de un punto a otro, ¿hay algún instante en que su pendiente iguala a la pendiente media? Sí. Si f es continua en [a, b] y derivable en el interior, existe un punto c con f'(c) igual a (f(b) − f(a))/(b − a).

Un ejemplo: si un coche recorre 150 kilómetros en 2 horas, su velocidad media es 75 kilómetros por hora; el teorema asegura que en algún instante marcó exactamente 75. Con x² en [0, 2], la pendiente media es 2 y el punto es c = 1.

Cuesta aceptar que garantiza la existencia, no la ubicación. La clase conecta con Derivada y Continuidad, y sirve de base teórica a Extremos y concavidad y al Teorema fundamental del cálculo.

### B03-C28 — Extremos y concavidad

La pregunta es: ¿cómo sé si un punto crítico es máximo, mínimo o ninguno? Se usa el signo de la primera derivada, que indica si la función sube o baja, y el de la segunda, que indica si la curva se abre hacia arriba o hacia abajo.

Un ejemplo: f(x) = x³ − 6x² + 9x tiene f'(x) = 3(x − 1)(x − 3). En x = 1 la segunda derivada es negativa, así que es un máximo local con valor 4. En x = 3 es positiva, luego es un mínimo local con valor 0. En x = 2 la concavidad cambia: es un punto de inflexión.

Cuesta recordar que el criterio de la segunda derivada no decide cuando vale cero. La clase conecta con Optimización univariada, con Gráficas y transformaciones para dibujar, y con Hessiano, su versión en varias variables.

### B03-C29 — Integral de Riemann

La pregunta es: ¿cómo se define con precisión el área bajo una curva? Se divide el intervalo en franjas, se construyen rectángulos y se suman sus áreas. Si las sumas por exceso y por defecto convergen al mismo valor al refinar la partición, ese valor es la integral.

Un ejemplo: para x² entre 0 y 1, con diez rectángulos tomados por la izquierda la suma es 0,285; por la derecha, 0,385. Con cien rectángulos son 0,32835 y 0,33835. Ambas se aprietan alrededor de un tercio.

Cuesta la notación de sumatorios y entender por qué toda función continua es integrable. La clase conecta con Integral, que adelanta la intuición, con Límites, que dan el rigor, y con Teorema fundamental, que ofrece un atajo.

### B03-C30 — Teorema fundamental del cálculo

La pregunta es: ¿qué relación hay entre derivar e integrar? El teorema dice dos cosas. La primera: si acumulas el área bajo f desde un punto fijo, la función de área resultante tiene a f como derivada. La segunda: para calcular una integral definida basta una antiderivada F y restar, F(b) − F(a).

Un ejemplo: la antiderivada de x² es x³/3, así que la integral entre 0 y 1 es 1/3 − 0 = 1/3, sin sumar ningún rectángulo. Con 3x² entre 1 y 2 se obtiene 8 − 1 = 7.

Cuesta ver por qué es sorprendente: dos ideas nacidas de problemas distintos, la pendiente y el área, resultan ser operaciones inversas. La clase conecta con Derivada, Integral de Riemann y las técnicas de integración que siguen.

### B03-C31 — Integración por sustitución y partes

La pregunta es: ¿cómo hallo antiderivadas de expresiones que no son inmediatas? La sustitución deshace la regla de la cadena: se cambia de variable para simplificar. La integración por partes deshace la regla del producto: ∫u dv = uv − ∫v du.

Un ejemplo: ∫2x·cos(x²) dx se resuelve con u = x², que da sen(x²). Y ∫x·e^x dx se resuelve por partes con u = x, dv = e^x dx, y resulta x·e^x − e^x.

Cuesta elegir qué parte llamar u y cuál dv. La clase conecta con Reglas de derivación y cadena, porque son sus inversas, y con Integrales impropias y Jacobianos, donde el cambio de variables vuelve a aparecer.

### B03-C32 — Integrales impropias

La pregunta es: ¿qué significa integrar hasta el infinito, o una función que se dispara en un extremo? Se define como el límite de integrales sobre intervalos cada vez mayores. Si el límite existe, la integral converge.

Un ejemplo: la integral de e^(−x) desde 0 hasta el infinito vale 1, porque la integral hasta b es 1 − e^(−b), que tiende a 1. En cambio, la integral de 1/x desde 1 hasta el infinito diverge, porque da el logaritmo de b, que crece sin cota.

Cuesta aceptar que un área infinitamente larga puede ser finita. La clase conecta con Límites laterales e infinitos y con Series, porque convergencia de integrales y de series se parecen, y con la probabilidad continua, cuyas densidades se integran sobre toda la recta.

### B03-C33 — Series de potencias y radio de convergencia

La pregunta es: ¿para qué valores de x converge una serie con potencias de x? Una serie de potencias es un polinomio infinito. Su radio de convergencia es la distancia máxima desde el centro dentro de la cual converge.

Un ejemplo: la serie geométrica 1 + x + x² + … converge a 1/(1 − x) cuando x está entre −1 y 1, así que su radio es 1. La de e^x, con términos x^n/n!, converge para todo x, y su radio es infinito.

Cuesta determinar qué ocurre exactamente en los extremos del intervalo. La clase conecta con Series y Taylor, de los que es continuación natural, y con Derivación e integración término a término.

### B03-C34 — Funciones multivariables

La pregunta es: ¿cómo funciona una función que depende de dos o más variables? Una función f(x, y) asigna un número a cada pareja. Su gráfica es una superficie, y sus curvas de nivel son los mapas de contorno que se usan en topografía.

Un ejemplo: f(x, y) = x² + y² tiene curvas de nivel circulares, y su gráfica es un cuenco. Con f(1, 2) = 5, el punto (1, 2) está en la circunferencia de radio raíz de 5.

Cuesta visualizar superficies y recordar que ahora los límites se toman desde infinitas direcciones. La clase conecta con Dominio, con Límites y Continuidad, y con Derivadas parciales, que la siguen.

### B03-C35 — Derivadas parciales y gradiente

La pregunta es: ¿cómo cambia una función de varias variables al mover una sola? La derivada parcial deriva respecto de una variable tratando las demás como constantes. El gradiente reúne todas las parciales en un vector que apunta hacia donde la función crece más deprisa.

Un ejemplo: con f(x, y) = x² + 3xy + y², en (1, 2) la parcial respecto de x es 2x + 3y, que vale 8, y respecto de y es 3x + 2y, que vale 7. El gradiente es (8, 7).

Cuesta recordar que el gradiente es un vector y no un número. La clase conecta con Derivada, de la que generaliza la idea, con Funciones multivariables y con la optimización de modelos, donde se baja por el gradiente para reducir una pérdida.

### B03-C36 — Hessiano y aproximación local

La pregunta es: ¿cómo se curva una función de varias variables alrededor de un punto? El hessiano es la matriz de las segundas derivadas parciales. Con él se construye la aproximación de segundo orden, y sus propiedades clasifican los puntos críticos.

Un ejemplo: con f(x, y) = x² + 3xy + y², el hessiano es la matriz con filas (2, 3) y (3, 2). Su determinante vale 2·2 − 3·3 = −5, negativo, lo que indica un punto de silla y no un mínimo.

Cuesta interpretar la matriz como una curvatura en cada dirección. La clase conecta con Extremos y concavidad, de la que es la versión multivariable, con Taylor, y con álgebra lineal más adelante en el programa.

### B03-C37 — Integración múltiple

La pregunta es: ¿cómo acumulo una cantidad sobre una región plana o sólida? La integral doble mide el volumen bajo una superficie. Se calcula con dos integrales anidadas, una dentro de otra.

Un ejemplo: el volumen bajo f(x, y) = x·y sobre el cuadrado de 0 a 1 en ambas variables es la integral de x entre 0 y 1, que vale 1/2, por la de y, que también vale 1/2: es 1/4. Cuando los límites de una variable dependen de la otra, el orden de integración importa para simplificar.

Cuesta describir bien la región y poner los límites. La clase conecta con Integral de Riemann, que se extiende, con Jacobianos, y con la probabilidad conjunta de varias variables.

### B03-C38 — Jacobianos y cambios de variables

La pregunta es: ¿cómo cambio de coordenadas dentro de una integral múltiple? Al cambiar de variables, el área o el volumen se estira o comprime, y el jacobiano, que es un determinante de derivadas parciales, mide ese factor.

Un ejemplo: al pasar a coordenadas polares, el elemento de área es r·dr·dθ, y el jacobiano es r. Con él, el área del círculo unitario sale 2π por un medio, es decir, π, algo que se comprueba numéricamente con valor 3,14159.

Cuesta recordar el factor extra y los nuevos límites. La clase conecta con Integración por sustitución, que es su caso univariable, con Integración múltiple, y con el cambio de variables en densidades de probabilidad.

## Conceptos clave paso a paso

### Una función es una regla, no una fórmula

Empecemos por lo más básico. Una función toma una entrada y produce una salida, y lo hace de una sola manera: la misma entrada nunca da dos salidas distintas. Una máquina expendedora es un buen modelo. Pulsas un código y sale siempre el mismo producto. Si un día saliera uno y otro día otro, no sería una función.

La analogía tiene un límite. La máquina tiene botones finitos, y una función matemática suele aceptar infinitas entradas. Además, una función no necesita una fórmula: puede darse con una tabla, con una gráfica o con una descripción en palabras. La fórmula es solo una de las formas de escribir la regla. Por eso, cuando decimos «la función f», nos referimos a la regla completa: qué entradas admite, qué salidas produce y cómo las relaciona.

De esa definición salen tres piezas. El dominio es el conjunto de entradas admitidas. El codominio es el conjunto donde caen las salidas en principio. Y el recorrido, o imagen, es el subconjunto de salidas que de verdad se alcanzan. Distinguir los tres evita muchos errores. La función x² puede tener como codominio todos los reales, pero su recorrido son solo los reales no negativos.

### El límite como «lo que se acerca», no «lo que vale»

La noción de límite es la más sutil del bloque y conviene entenderla bien. Imagina que caminas hacia una puerta dando pasos cada vez más cortos: la mitad de lo que falta, luego la mitad de lo que falta de nuevo. Nunca llegas, pero sabes con exactitud dónde terminarías. El límite de una función en un punto es ese destino previsible, y no depende de si realmente se llega.

La definición formal convierte esa intuición en un juego con dos jugadores. Alguien propone una tolerancia épsilon, que es lo cerca que quiere la salida del valor L. Tú debes responder con una distancia delta: si la entrada está a menos de delta del punto, la salida está a menos de épsilon de L. Si puedes responder siempre, por pequeña que sea la tolerancia, el límite es L. Aquí épsilon y delta son números positivos pequeños, y lo importante es el orden: primero se elige la tolerancia, luego se encuentra la distancia.

El límite ignora lo que ocurre exactamente en el punto. La función (x² − 4)/(x − 2) no existe en 2, pero su límite allí es 4. Y una función puede valer algo en un punto y tener un límite distinto: en ese caso es discontinua. De ahí nace la continuidad, que simplemente exige que valor y límite coincidan.

### De la secante a la tangente

La derivada responde a una pregunta física muy natural: ¿con qué rapidez cambia algo en un instante? Una velocidad media se calcula entre dos instantes, dividiendo la distancia recorrida entre el tiempo transcurrido. Pero el velocímetro de un coche marca una velocidad en un instante. ¿Cómo se mide el cambio sin que pase tiempo?

La respuesta es hacer que el intervalo se encoja. Se calcula la pendiente entre dos puntos cercanos de la gráfica, que es el cociente incremental, y se hace tender la separación a cero. Si ese cociente se acerca a un número, ese número es la derivada. Geométricamente, la secante entre los dos puntos gira hasta convertirse en la recta tangente. La figura de la segunda ilustración muestra esa idea en la parábola.

La derivada tiene dos lecturas igual de importantes. Una es geométrica: la pendiente de la tangente. La otra es de tasa: cuántas unidades de salida cambian por cada unidad de entrada. Ambas son la misma cantidad vista desde dos lados. Cuando la derivada es positiva, la función sube. Cuando es negativa, baja. Cuando es cero, la tangente es horizontal, y eso suele señalar un máximo, un mínimo o un punto de paso.

### La cadena como idea unificadora

Casi ninguna función real es simple. Lo habitual es que sea una composición: una función dentro de otra dentro de otra. La regla de la cadena dice cómo se derivan. La idea es que las tasas se multiplican. Si un coche gasta 8 litros cada 100 kilómetros, y recorre 90 kilómetros por hora, gasta 7,2 litros por hora. Se multiplican las dos tasas encadenadas.

Con símbolos: si y depende de u y u depende de x, la derivada de y respecto de x es la derivada de y respecto de u por la de u respecto de x. La notación de Leibniz, con fracciones de diferenciales, hace que parezca que «u se simplifica». Es un recurso mnemotécnico útil, aunque no es una simplificación literal de fracciones.

Esta regla merece atención porque reaparece en muchos lugares. La derivación implícita la usa para curvas que no están despejadas. La integración por sustitución la deshace. Y la retropropagación de errores en una red neuronal es esta misma regla aplicada a cadenas de miles de funciones. Entenderla bien aquí rinde mucho más adelante.

### Acumular es lo contrario de derivar

Una integral responde a la pregunta inversa: conociendo la tasa, ¿cuánto se acumuló? Si conoces la velocidad en cada instante, la distancia total es la acumulación de esas velocidades. La integral se construye sumando contribuciones diminutas: cada franja de ancho dx contribuye con su altura multiplicada por su ancho, y se suman todas.

Un modo de pensarlo es con una factura de agua. Si el caudal varía a lo largo del día, el consumo total es la suma, a lo largo del tiempo, de caudal por intervalo de tiempo. En el límite de intervalos infinitamente cortos, esa suma es una integral. La figura de la derecha de la segunda ilustración muestra los rectángulos que aproximan esa acumulación.

El teorema fundamental del cálculo es la pieza que cierra el círculo. Dice que si defines una función como el área acumulada bajo otra, la derivada de la primera es la segunda. Y también dice que, para calcular un área exacta, no hace falta sumar rectángulos: basta encontrar una función cuya derivada sea la original y restar sus valores en los extremos. Es un atajo extraordinario, y la razón por la que el cálculo funciona como técnica.

### Series y aproximaciones

Una serie suma infinitos términos, lo que choca con la intuición. ¿Cómo puede una suma infinita dar un número finito? Porque lo importante no es cuántos términos hay, sino cómo se achican. Si cada término es la mitad del anterior, las sumas parciales avanzan cada vez menos y se acercan a un valor fijo. Si los términos se achican demasiado despacio, como en la serie armónica, las sumas parciales no se detienen nunca.

El desarrollo de Taylor aprovecha esa idea para aproximar funciones. Se elige un punto y se construye un polinomio que coincide con la función allí en valor, en pendiente, en curvatura y así sucesivamente. Cuantos más términos se añaden, más fiel es la copia cerca del punto. Lejos del punto, la aproximación puede fallar. De ahí la importancia del radio de convergencia, que delimita hasta dónde la serie de potencias es válida.

La aproximación polinómica es una de las ideas más prácticas de todo el bloque. Calculadoras y programas usan variantes de ella para evaluar funciones como el seno, la exponencial o el logaritmo, que no tienen una fórmula finita de operaciones sencillas. Y en optimización se aproxima la función de interés por una parábola local para decidir hacia dónde moverse.

### De una variable a varias

Muchos problemas reales dependen de varias variables a la vez. El precio de una vivienda depende de la superficie, la zona y la antigüedad. El error de un modelo depende de todos sus parámetros. Pasar de una a varias variables no cambia las ideas, pero sí complica la geometría.

La derivada parcial resuelve la complicación con un truco: se mueve una variable y se congelan las otras. Cada parcial es una derivada ordinaria. El gradiente las agrupa en un vector, y ese vector tiene un significado geométrico potente: apunta en la dirección de máximo crecimiento. Si quieres bajar lo más rápido posible, vas en sentido contrario.

El hessiano recoge las segundas derivadas y describe cómo se curva la superficie. Es la herramienta para saber si un punto crítico es un valle, una cima o una silla de montar. Las integrales múltiples acumulan sobre regiones, y el jacobiano corrige el factor de escala cuando se cambia de coordenadas. Todo esto se usará, sin más preámbulo, en los bloques de optimización y de probabilidad conjunta.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: un límite que se acerca por los dos lados

Queremos el límite de (x² − 4)/(x − 2) cuando x tiende a 2. Sustituir directamente da 0/0, que no dice nada. En lugar de eso, observamos lo que ocurre cerca.

Paso 1: factorizamos el numerador. x² − 4 es (x − 2)(x + 2). Paso 2: cancelamos el factor x − 2, válido porque x es distinto de 2 cuando nos acercamos. Queda x + 2. Paso 3: al acercarse x a 2, x + 2 se acerca a 4.

Comprobemos con números. Para x = 2,1 el cociente vale 4,1. Para x = 2,01 vale 4,01. Para x = 2,001 vale 4,001. Por la izquierda, con x = 1,9 vale 3,9; con 1,99, 3,99. Ambos lados confluyen en 4. La conclusión es que el límite es 4, aunque la función no esté definida en 2.

```python
f = lambda x: (x*x - 4)/(x - 2)
print([round(f(2+h), 4) for h in (0.1, 0.01, 0.001)])
print([round(f(2-h), 4) for h in (0.1, 0.01, 0.001)])
```

### Ejemplo 2: la caja de volumen máximo

Se tiene una lámina cuadrada de 12 cm de lado. Se recorta un cuadrado de lado x en cada esquina y se doblan los lados para formar una caja sin tapa. ¿Qué x maximiza el volumen?

Paso 1: la base de la caja mide 12 − 2x de lado y la altura es x, así que V(x) = x·(12 − 2x)². Paso 2: el dominio es 0 < x < 6, porque con x = 6 no queda base. Paso 3: se deriva con la regla del producto y de la cadena: V'(x) = (12 − 2x)² + x·2·(12 − 2x)·(−2) = (12 − 2x)(12 − 6x). Paso 4: se iguala a cero. Las soluciones son x = 6 y x = 2. La primera es el borde, con volumen cero; la segunda es la candidata.

Paso 5: se comprueba. V(2) = 2·8² = 128. Más cerca de los lados, V(1) = 100 y V(3) = 108. En x = 1,5 vale 121,5 y en x = 2,5 vale 122,5. Todos son menores que 128. La caja óptima tiene esquinas de 2 cm y un volumen de 128 centímetros cúbicos.

```python
V = lambda x: x*(12-2*x)**2
print(V(2), V(1), V(3))
```

### Ejemplo 3: el área bajo x² con rectángulos

Queremos el área bajo y = x² entre 0 y 1, primero con rectángulos y luego exacta. Se divide el intervalo en n franjas de ancho 1/n.

Paso 1: con n = 10 y alturas tomadas en el extremo izquierdo, la suma da 0,285. Con alturas en el extremo derecho da 0,385. El área verdadera está entre ambas. Paso 2: con n = 100 las sumas son 0,32835 y 0,33835. La horquilla se estrecha. Paso 3: con el teorema fundamental, una antiderivada de x² es x³/3. Se evalúa: 1/3 − 0 = 1/3, es decir, 0,3333.

Observa dos cosas. La suma por la izquierda siempre queda por debajo porque la función es creciente, y la de la derecha siempre por encima. Y la diferencia entre ambas es exactamente 1/n, que se hace pequeña al aumentar n. Con cinco rectángulos, como en la segunda figura, la suma por la izquierda es 0,24.

```python
n = 100
izq = sum((i/n)**2 for i in range(n))/n
der = sum(((i+1)/n)**2 for i in range(n))/n
print(izq, der, 1/3)
```

### Ejemplo 4: aproximar e^0,5 con Taylor

El desarrollo de e^x en torno a 0 es 1 + x + x²/2 + x³/6 + x⁴/24 + …, donde cada denominador es el factorial del exponente. Evaluemos en x = 0,5.

Paso 1: el término de grado 0 es 1. Paso 2: con grado 1 se añade 0,5 y se acumula 1,5. Paso 3: con grado 2 se añade 0,125 y se acumula 1,625. Paso 4: con grado 3 se añade 0,0208333 y se acumula 1,6458333. Paso 5: con grado 4 se añade 0,0026042 y se acumula 1,6484375. El valor real de e^0,5 es 1,6487213.

El error tras cuatro términos adicionales es de solo unas tres milésimas, y baja rápido. Esta rapidez no es casualidad: los términos se achican porque el factorial crece muy deprisa. Con x grande, en cambio, habría que usar muchos más términos. Es la razón por la que la aproximación es local.

```python
import math
s = 0
for k in range(5):
    s += 0.5**k / math.factorial(k)
    print(k, s)
print(math.exp(0.5))
```

### Ejemplo 5: gradiente de una función de dos variables

Sea f(x, y) = x² + 3xy + y². Queremos su gradiente en el punto (1, 2) y la dirección de mayor crecimiento.

Paso 1: la parcial respecto de x trata y como constante: 2x + 3y. En (1, 2) vale 2 + 6 = 8. Paso 2: la parcial respecto de y trata x como constante: 3x + 2y. En (1, 2) vale 3 + 4 = 7. Paso 3: el gradiente es el vector (8, 7). Su módulo es la raíz de 64 + 49, que es la raíz de 113, aproximadamente 10,63. Esa es la mayor tasa de crecimiento posible en ese punto, y ocurre al avanzar en la dirección del vector.

La comprobación numérica usa diferencias finitas: variar x un poco, ver cuánto cambia f y dividir. Sale 8,0000 para x y 7,0000 para y, con error del orden de una milmillonésima. Si ahora quisieras bajar lo más rápido posible desde (1, 2), te moverías en el sentido contrario, hacia (−8, −7).

```python
f = lambda x, y: x*x + 3*x*y + y*y
h = 1e-6
print((f(1+h,2)-f(1-h,2))/(2*h), (f(1,2+h)-f(1,2-h))/(2*h))
```

### Ejemplo 6: el método de la bisección y el teorema del valor intermedio

Queremos una solución de x³ + x − 1 = 0. Sea f(x) = x³ + x − 1. Paso 1: f(0) = −1 y f(1) = 1. Como f es continua y cambia de signo, el teorema del valor intermedio garantiza una raíz entre 0 y 1.

Paso 2: se prueba el punto medio, 0,5. f(0,5) = 0,125 + 0,5 − 1 = −0,375, negativo, así que la raíz está entre 0,5 y 1. Paso 3: el nuevo medio es 0,75. f(0,75) = 0,421875 + 0,75 − 1 = 0,171875, positivo, luego la raíz está entre 0,5 y 0,75. Cada paso reduce a la mitad el intervalo.

Tras veinte pasos el intervalo es de una millonésima y la raíz queda cerca de 0,6823. Es una aplicación directa de un teorema de existencia, y muestra cómo se convierte «existe» en «aquí está, con tantas cifras».

```python
lo, hi = 0.0, 1.0
for _ in range(20):
    m = (lo + hi)/2
    if m**3 + m - 1 > 0: hi = m
    else: lo = m
print(lo)
```

## Errores frecuentes y malentendidos

Estos son los tropiezos más comunes. Conviene reconocerlos antes de caer en ellos.

**Creer que el límite es el valor.** El límite en un punto describe a dónde se acerca la función, no lo que vale en él. Una función puede valer algo distinto, o no estar definida. Solo en las funciones continuas coinciden.

**Confundir «tiende a cero» con «suma finita».** Que los términos de una serie tiendan a cero es necesario para que converja, pero no suficiente. La serie armónica es el contraejemplo clásico.

**Olvidar el factor interno en la cadena.** Al derivar sen(x²) se escribe cos(x²) y se olvida multiplicar por 2x. Es el error más frecuente en los exámenes, y la defensa es preguntarse siempre: ¿qué hay dentro?

**Pensar que derivada cero implica máximo o mínimo.** La función x³ tiene derivada cero en el origen, y allí no hay extremo: solo un punto de paso. Hay que clasificar el punto con la primera o la segunda derivada.

**Aplicar el teorema fuera de sus hipótesis.** Los teoremas de valor intermedio y valor medio exigen continuidad en un intervalo cerrado. Si la función salta o el intervalo es abierto, la conclusión puede fallar.

**Perder la constante de integración.** Una antiderivada indefinida lleva una constante arbitraria, porque derivar la elimina. En las integrales definidas la constante se cancela al restar, pero en las indefinidas hay que escribirla.

**Intercambiar el orden de composición.** g(f(x)) y f(g(x)) casi nunca coinciden. Con f(x) = x + 1 y g(x) = x², una da (x + 1)² y la otra x² + 1.

**Creer que toda integral impropia diverge.** El área bajo e^(−x) desde cero hasta el infinito es finita e igual a 1. La divergencia depende de la rapidez con que baja la función, no de que el intervalo sea infinito.

**Tratar el gradiente como un número.** Es un vector con una componente por variable. Su dirección es lo que informa del crecimiento, y su módulo es la tasa máxima.

**Confiar en una aproximación fuera de su rango.** El polinomio de Taylor es fiel cerca del centro. A distancia grande puede alejarse mucho de la función, y en algunas funciones nunca converge a ella.

**Confundir un resultado numérico con una demostración.** Comprobar un límite o una integral con un programa da evidencia, no prueba. Es una verificación útil, pero no sustituye el razonamiento.

## Glosario bilingüe

- **Función / function**: regla que asigna a cada entrada admitida una única salida.
- **Dominio / domain**: conjunto de entradas para las que la función está definida.
- **Recorrido o imagen / range or image**: conjunto de salidas que realmente se alcanzan.
- **Composición / composition**: aplicar una función a la salida de otra.
- **Función inversa / inverse function**: función que deshace a otra.
- **Límite / limit**: valor al que se acerca una función cuando la entrada se acerca a un punto.
- **Límite lateral / one-sided limit**: límite considerando solo valores a un lado del punto.
- **Continuidad / continuity**: propiedad de coincidir valor y límite en un punto.
- **Asíntota / asymptote**: recta a la que se acerca indefinidamente una gráfica.
- **Derivada / derivative**: límite del cociente incremental; pendiente de la tangente.
- **Regla de la cadena / chain rule**: fórmula para derivar una composición.
- **Derivación implícita / implicit differentiation**: derivar una ecuación sin despejar la variable.
- **Punto crítico / critical point**: punto donde la derivada es cero o no existe.
- **Concavidad / concavity**: sentido en el que se curva una gráfica.
- **Integral definida / definite integral**: acumulación con signo entre dos extremos.
- **Antiderivada o primitiva / antiderivative**: función cuya derivada es la dada.
- **Suma de Riemann / Riemann sum**: suma de áreas de rectángulos que aproxima una integral.
- **Integral impropia / improper integral**: integral con extremo infinito o integrando no acotado.
- **Sucesión / sequence**: lista infinita de números ordenada por los naturales.
- **Serie / series**: suma de los términos de una sucesión.
- **Convergencia / convergence**: acercamiento a un valor fijo.
- **Serie de Taylor / Taylor series**: serie de potencias construida con las derivadas en un punto.
- **Radio de convergencia / radius of convergence**: distancia al centro dentro de la cual converge la serie.
- **Derivada parcial / partial derivative**: derivada respecto de una variable con las demás fijas.
- **Gradiente / gradient**: vector de las derivadas parciales.
- **Hessiano / Hessian**: matriz de las segundas derivadas parciales.
- **Jacobiano / Jacobian**: determinante de las derivadas de un cambio de variables.

## Al terminar podrás

- Determinar el dominio de una función y componer e invertir funciones sencillas, indicando cuándo es legítimo.
- Calcular límites, incluidos los laterales y los infinitos, y decidir si una función es continua.
- Derivar con las reglas del producto, el cociente y la cadena, y también de manera implícita.
- Interpretar la derivada como pendiente y como tasa de cambio, con unidades.
- Hallar y clasificar máximos y mínimos, y resolver problemas de optimización con una variable.
- Aproximar áreas con sumas de Riemann y calcularlas con el teorema fundamental.
- Integrar por sustitución y por partes, y decidir si una integral impropia converge.
- Estudiar la convergencia de series sencillas y construir polinomios de Taylor con una idea del error.
- Calcular gradientes y hessianos, clasificar puntos críticos y plantear integrales dobles.
- Comprobar cada resultado con una estimación, un valor de prueba o un breve programa.

## El hilo entre las clases

El bloque se puede leer como una sola historia con cuatro capítulos. El primero trata de las funciones como objetos: qué entradas admiten, cómo se encadenan y cuándo se deshacen. Es el vocabulario. Sin él, no se puede ni formular la pregunta del cálculo.

El segundo capítulo es el de los límites y la continuidad. Aquí aparece la idea de «acercarse» y se hace rigurosa. Todo lo que sigue se apoya en esto, aunque no siempre se mencione. Cuando derivas, estás calculando un límite. Cuando integras, también. Cuando sumas una serie, otra vez.

El tercero es el centro de gravedad: derivadas e integrales, unidas por el teorema fundamental. Las derivadas miden el cambio local, las integrales acumulan el cambio global, y las técnicas de derivación e integración son el taller donde se aprende a manejarlas. Dentro de este capítulo, el teorema del valor medio y la clasificación de extremos aportan el rigor y las aplicaciones.

El cuarto capítulo lleva todo lo anterior a escalas mayores. Las series y Taylor llevan la idea de aproximar a infinitos términos. Las funciones de varias variables llevan la derivada al espacio con el gradiente y el hessiano, y la integral al volumen con las integrales múltiples y los jacobianos.

Una forma útil de comprobar que has captado el hilo es hacerte esta pregunta tras cada clase: ¿en qué límite se apoya esto? Si puedes responderla, la clase encaja. Si no, vuelve a Límites antes de seguir.

## Debates abiertos y límites

El cálculo tiene una historia filosófica rica. Durante mucho tiempo se usó con cantidades «infinitamente pequeñas» cuyo estatus lógico era dudoso. El rigor moderno, con límites y épsilon-delta, resolvió el problema hace tiempo. Existen además enfoques alternativos, como el análisis no estándar, que recupera los infinitesimales con base lógica. Cuál de ellos es mejor para enseñar sigue siendo discutido; para este bloque se usa el enfoque clásico de límites, que es el más extendido.

Otro debate es pedagógico: ¿hay que demostrar todo o basta con entender y calcular? Aquí se adopta un término medio. Se justifican las ideas centrales con intuición y con ejemplos comprobados, y se indica cuándo un resultado depende de un teorema más profundo. Quien quiera rigor completo debería acudir a un libro de análisis matemático.

Hay también límites prácticos. Un programa calcula derivadas por diferencias finitas, y el error de redondeo, que se vio en [B01](../B01/README.md), puede arruinar el resultado si el paso es demasiado pequeño. Existe la derivación automática, que evita ese problema, pero su estudio queda fuera de este bloque. Del mismo modo, hay integrales sin antiderivada expresable con funciones elementales, y para ellas se usan métodos numéricos.

Conviene ser honesto también con los modelos. Que una función describa bien unos datos no significa que el mundo siga esa función. Extrapolar una curva fuera del rango observado es arriesgado. Y la optimización encuentra el mejor valor dentro de un modelo, no necesariamente el mejor en la realidad.

Por último, un límite de alcance: este bloque no cubre ecuaciones diferenciales, series de Fourier ni análisis complejo. Son continuaciones naturales, pero requieren más tiempo del que cabe aquí. Y como todo el programa, no ofrece predicciones de sorteos ni asesoría financiera: las funciones y las derivadas describen modelos, no adivinan el azar.

## Cómo estudiar el bloque

Sigue la secuencia de la tabla de clases, sin saltarte la primera fase. Aunque hayas visto derivadas antes, repasar dominio, composición y límites con calma te ahorrará errores después.

Dedica cada sesión a una sola idea. Un buen ritmo es leer la ficha de la clase, resolver a mano dos o tres ejercicios y comprobar con una pequeña comprobación numérica. Si trabajas con Python, usa una función auxiliar que calcule diferencias finitas y compara con tu derivada exacta; si coinciden en cuatro cifras, lo más probable es que estés bien.

Dibuja siempre. Una gráfica aproximada de la función, de su derivada y del área en juego da una comprobación visual inmediata. Si tu derivada es positiva donde la función baja, hay un error.

Estima antes de calcular. Antes de integrar, pregúntate si el área debería ser grande o pequeña. Antes de optimizar, haz una tabla con tres valores. Esa costumbre, que viene de [B01](../B01/README.md), previene resultados absurdos.

Haz la autoevaluación del bloque en [AUTOEVALUACION.md](AUTOEVALUACION.md) al terminar cada fase, no solo al final. Responde primero sin mirar y revisa después. Y repasa los errores frecuentes de este documento antes de cada examen.

Calcula con espaciado. Revisa lo estudiado a los dos días, a la semana y al mes. El cálculo se aprende con práctica distribuida, no con una maratón. Si una clase se resiste, vuelve al límite en que se apoya.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas estas condiciones.

- Explicas con tus palabras qué es una función, un límite, una derivada y una integral, con un ejemplo de cada una.
- Resuelves sin ayuda un problema de optimización, desde el enunciado hasta la comprobación de que el punto es máximo o mínimo.
- Calculas una integral definida con el teorema fundamental y la contrastas con una suma de Riemann.
- Decides si una serie sencilla converge y sabes aproximar una función con un polinomio de Taylor y estimar su error.
- Calculas un gradiente y un hessiano, y clasificas un punto crítico de una función de dos variables.
- Has contestado la autoevaluación con al menos el 80 % de aciertos y entiendes las respuestas que fallaste.

Este criterio es de autoevaluación. El programa no declara una clase «completa» sin una revisión humana independiente, y las fichas del bloque siguen por desarrollar. Dar por cerrado el bloque significa estar listo para continuar, no que el material esté terminado.

## Referencias

- Stewart, J., *Cálculo de una variable* y *Cálculo de varias variables*: manuales universitarios muy extendidos, con muchos ejercicios resueltos. Consulta en línea no verificada de la edición.
- Spivak, M., *Calculus*: tratamiento riguroso y claro del cálculo de una variable, útil para quien quiere demostraciones. Consulta en línea no verificada de la edición.
- Apostol, T., *Calculus*, volúmenes I y II: curso clásico que enlaza el cálculo con el álgebra lineal. Consulta en línea no verificada de la edición.
- Rudin, W., *Principles of Mathematical Analysis*: análisis matemático formal, para profundizar en los límites y la convergencia. Consulta en línea no verificada de la edición.
- Documentación oficial de Python sobre el módulo de matemáticas: funciones y constantes usadas en los ejemplos. Consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B02 Álgebra elemental](../B02/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B04 Álgebra lineal →](../B04/README.md)**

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
