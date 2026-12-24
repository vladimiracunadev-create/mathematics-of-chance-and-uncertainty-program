<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 18 — Variables aleatorias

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

**[← B17 Probabilidad condicional](../B17/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B19 Distribuciones discretas →](../B19/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 18 — Variables aleatorias](../../assets/diagramas/bloques/B18.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Hasta ahora hemos hablado de sucesos: «sale un seis», «llueve mañana», «la pieza sale defectuosa». Un suceso es una afirmación que puede ser verdadera o falsa. Es un lenguaje útil, pero tiene un límite claro: no sabe de cantidades. Si lanzas dos dados, el suceso «la suma es siete» tiene probabilidad conocida, pero ¿cuánto esperas que valga la suma?, ¿cuánto se aleja normalmente de ese valor?, ¿cómo se comporta la suma de diez lanzamientos? Para responder hace falta convertir los resultados del azar en números y poder operar con ellos. Eso es exactamente lo que hace una variable aleatoria.

La primera sorpresa del bloque es que una variable aleatoria no es «un número que cambia al azar». Esa imagen es cómoda y sirve para empezar, pero es incompleta. Una variable aleatoria es una regla fija: toma cada resultado posible del experimento y le asigna un número. El azar no está en la regla; está en qué resultado ocurre. Dicho con una frase corta, es una función, no un número. Esta distinción parece de matemático quisquilloso, pero explica muchas cosas más adelante: por qué se puede sumar dos variables, por qué se puede aplicar una función a una variable y obtener otra, y por qué dos variables distintas pueden tener la misma distribución sin ser la misma variable.

Con esa idea en la mano, el bloque recorre un camino ordenado. Primero distingue los dos grandes tipos de variables: las discretas, que toman valores separados, como contar aciertos, y las continuas, que llenan un intervalo, como medir un tiempo. Después presenta las tres herramientas con las que se describe cómo se reparte la probabilidad: la función de masa (PMF), la función de densidad (PDF) y la función de distribución acumulada (CDF). Cada una cuenta la misma historia con otro lenguaje.

Sigue un conjunto de resúmenes numéricos. La esperanza dice cuál es el centro de gravedad de la distribución. La varianza dice cuánto se dispersa. La covarianza dice cómo se mueven dos variables juntas. Los momentos generalizan todo lo anterior. Y las transformaciones responden a una pregunta práctica: si conozco la distribución de X, ¿qué distribución tiene una función de X, por ejemplo su cuadrado o su logaritmo?

La segunda mitad del bloque profundiza y mira con lupa. Se estudian los cuantiles y la función inversa, que permiten pasar de probabilidades a valores y simular variables a partir de números uniformes. Se demuestra la linealidad de la esperanza, una de las propiedades más potentes y más fáciles de olvidar. Se prueba la desigualdad de Jensen, que dice qué pasa cuando se aplica una función curva antes o después de promediar. Se pasa a varias variables a la vez, con distribuciones conjuntas, marginales y condicionales, y se aclara de una vez por todas que correlación cero no es lo mismo que independencia.

El final del bloque es deliberadamente incómodo. Allí se estudian la función generadora de momentos, la función característica, la covarianza de vectores y, sobre todo, los casos en que la esperanza es infinita o ni siquiera existe, y los momentos que no existen. No es un adorno exótico. Es la advertencia más importante del bloque: los resúmenes que damos por obvios pueden fallar, y cuando fallan lo hacen justo en los problemas de riesgo con colas pesadas, donde un valor extremo cuenta mucho más de lo que se piensa.

La justificación del bloque, tal como figura en el programa, es esta: las variables aleatorias son objetos matemáticos, no meros números, y hay que conectarlas con la simulación y el riesgo. Cuando termines, podrás leer un enunciado que mezcle azar y cantidades y traducirlo con precisión: qué variable hay, qué valores toma, cómo se distribuye, cuál es su centro y su dispersión, y qué se puede y qué no se puede concluir.

Este documento es una guía de estudio del bloque. Explica con calma lo que se estudia en cada clase, cómo se conectan entre sí y qué se espera que domines al final. Puedes leerlo entero como un pequeño libro o volver a una sección concreta cuando algo se resista. Los números de los ejemplos se han comprobado con código antes de escribirlos.

Una advertencia honesta sobre el estado del trabajo. El bloque tiene veintisiete clases previstas, y todas ellas son por ahora fichas por desarrollar: el temario está revisado, pero ninguna clase de este bloque está desarrollada todavía. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es la guía que explica el contenido; no debe leerse como si las clases ya estuvieran escritas ni revisadas por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

El bloque tiene dos prerrequisitos: [B03](../B03/README.md), que trata de funciones y cálculo, y [B16](../B16/README.md), que trata de probabilidad clásica. Los dos son necesarios por razones distintas, y conviene entenderlas.

De la probabilidad clásica vienen el espacio muestral, los sucesos, la probabilidad de un suceso, la probabilidad condicionada y la independencia. Una variable aleatoria se define sobre un espacio muestral, así que sin esas piezas no hay dónde apoyarla. Cuando en este bloque se pregunte por la probabilidad de que la suma de dos dados sea siete, se está usando la herramienta de contar casos favorables entre casos posibles que se aprende allí.

Del bloque de funciones y cálculo vienen cuatro cosas que se usan sin parar. La primera es la idea de función: una regla que a cada entrada le asigna una salida. La segunda es la gráfica y el comportamiento de una función, con intervalos, crecimiento y continuidad. La tercera son las sumas, que sirven para las variables discretas. La cuarta es la integral, que sirve para las continuas, porque allí las probabilidades son áreas bajo una curva. Quien no se mueva bien con una integral sencilla sufrirá en la clase de densidades, y conviene repasarlo antes.

Piensa en el bloque como un puente entre dos orillas. En una orilla está la probabilidad de sucesos, hecha de contar casos y razonar con lógica. En la otra orilla están las distribuciones con nombre, como la binomial o la normal, que se estudian en los bloques siguientes: [B19](../B19/README.md), distribuciones discretas, y [B20](../B20/README.md), distribuciones continuas. Sin variables aleatorias no hay puente. Una distribución binomial es, antes que nada, una variable aleatoria cuya masa tiene una fórmula concreta; una normal es una variable aleatoria cuya densidad tiene otra.

Hay una segunda razón de orden, más de método. Este bloque enseña el vocabulario preciso que usarán los demás: soporte, distribución, esperanza, varianza, función generadora. Si el vocabulario se aprende después de las distribuciones con nombre, se confunde con la fórmula particular de cada una. Aprenderlo antes, con ejemplos pequeños como un dado o una densidad lineal, permite ver la estructura sin el ruido de las fórmulas complicadas.

Por último, el bloque es el lugar natural para conectar con la simulación y con el riesgo. Una simulación es, en el fondo, un programa que fabrica valores de una variable aleatoria. Y un riesgo suele medirse con la esperanza, la varianza o los cuantiles de una variable que representa una pérdida. Ver aquí que esos tres conceptos son piezas del mismo edificio evita que después se aprendan como recetas sueltas.

## Antes de empezar

Para seguir el bloque con comodidad necesitas tres cosas. La primera es manejar la probabilidad de un suceso como un número entre cero y uno, con las reglas básicas: la probabilidad del suceso contrario es uno menos la del suceso, las probabilidades de sucesos que no pueden coincidir se suman, y la probabilidad condicionada es un cociente. La segunda es saber sumar una lista de términos con el símbolo de suma, que se lee «la suma de todos los términos así». La tercera es saber calcular una integral definida sencilla, como la de x o la de x al cuadrado, y entenderla como un área.

Si alguna de las tres te flaquea, no hace falta empezar de cero. Basta repasar el bloque correspondiente mientras avanzas. Lo único que no conviene hacer es pasar por alto el vocabulario: términos como soporte, función de distribución o independencia aparecen muy pronto y se usan con un sentido exacto.

Hay tres hábitos que ayudan mucho. El primero es preguntarte siempre, ante un enunciado, qué es el espacio muestral y qué número asigna la variable a cada resultado. El segundo es dibujar: casi todo en este bloque mejora con una barra, una curva o una tabla. El tercero es comprobar con un programa pequeño. Aquí Python se usa como cuaderno de comprobación y se emplean tres herramientas: el módulo de fracciones exactas para no arrastrar errores de redondeo, la función de números aleatorios con semilla fija para que las simulaciones se repitan, y las funciones matemáticas básicas. No hace falta saber programar de antemano. Basta con leer el resultado y compararlo con el cálculo a mano.

Una última convención. En todo el bloque escribimos las variables aleatorias con letras mayúsculas, como X o Y, y sus valores concretos con minúsculas, como x o y. Así, «X igual a x» se lee «la variable X toma el valor x». Esa pequeña diferencia entre mayúscula y minúscula es la misma que hay entre la regla y un valor de la regla, y la usaremos de forma consistente.

## Mapa del bloque

El bloque tiene veintisiete clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases: variables discretas, variables continuas, PMF, PDF, CDF, esperanza, varianza, covarianza, momentos y transformaciones. La segunda, llamada profundización y transferencia, reúne diecisiete clases que afinan, conectan y ponen a prueba lo anterior: soporte y distribución, funciones por tramos, cuantiles, esperanza de funciones, linealidad, Jensen, varianza de sumas, distribuciones conjuntas, marginalización, condicionales, correlación frente a independencia, cambio de variables, función generadora, función característica, covarianza de vectores, esperanza infinita y momentos inexistentes.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  D[Variables discretas] --> PM[PMF]
  C[Variables continuas] --> PD[PDF]
  PM --> CD[CDF]
  PD --> CD
  PM --> E[Esperanza]
  PD --> E
  E --> V[Varianza]
  V --> CV[Covarianza]
  E --> M[Momentos]
  CD --> T[Transformaciones]
  CD --> Q[Cuantiles y función inversa]
  T --> CAM[Cambio de variables]
  E --> EF[Esperanza de funciones]
  EF --> L[Linealidad]
  EF --> J[Jensen]
  L --> VS[Varianza de sumas]
  CV --> VS
  CV --> CJ[Distribuciones conjuntas]
  CJ --> MA[Marginalización]
  CJ --> CO[Condicionales]
  CV --> CI[Correlación e independencia]
  CO --> CI
  M --> FG[Función generadora]
  FG --> FC[Función característica]
  CV --> CVV[Covarianza de vectores]
  E --> EI[Esperanza infinita]
  M --> MI[Momentos inexistentes]
  EI --> MI
```

La primera figura reúne en una sola imagen las tres formas de describir una variable. A la izquierda está la función de masa de la suma de dos dados, con barras: cada barra es una probabilidad y todas juntas suman uno. En el centro está la densidad lineal que usaremos mucho como ejemplo continuo, con una zona sombreada que representa una probabilidad como área. A la derecha está la función de distribución acumulada de esa misma densidad. Fíjate en que la curva de la derecha parte de cero, sube y llega a uno sin bajar jamás: eso es lo que pasa siempre con una acumulada.

![Tres retratos de una variable aleatoria: la masa de la suma de dos dados, la densidad lineal y su distribución acumulada](../../assets/diagrams/B18/01-pmf-pdf-cdf.svg)

Lo importante de esa figura es la relación entre los tres paneles. La densidad del centro y la acumulada de la derecha son dos caras de lo mismo: el área sombreada hasta cero coma cinco vale veinticinco centésimas, y ese mismo número aparece como la altura de la acumulada en cero coma cinco. Si sabes pasar de una a otra, ya entiendes la mitad del bloque.

La segunda figura es un esquema del recorrido completo. Arriba se ve la cadena de una sola variable: un experimento con su espacio muestral, la variable que le asigna números, su distribución y los resúmenes que salen de ella. Abajo se ve la cadena de varias variables a la vez: la distribución conjunta, de la que salen las marginales y las condicionales, y de allí la covarianza y la correlación. La flecha punteada entre ambas filas indica que lo de una sola variable se amplía a varias. Al pie hay un recuadro rojo con los avisos del bloque.

![Esquema del recorrido del bloque: del experimento a los resúmenes de una y de varias variables](../../assets/diagrams/B18/02-de-variable-a-resumenes.svg)

Esa segunda figura es una brújula. Cuando una clase te parezca un detalle aislado, vuelve a ella y busca en qué caja cae. Casi todo lo que se estudia es o una forma de describir la distribución, o un número que resume la distribución, o una operación que lleva de unas variables a otras. Y el recuadro final recuerda por qué el bloque termina donde termina: los resúmenes tienen condiciones, y saber cuándo fallan es parte de saber usarlos.

Fíjate también en un detalle de numeración. Las clases del núcleo conceptual llevan números impares de dos en dos (C01, C03 y así hasta C19), y las de profundización avanzan de uno en uno desde C21 hasta C37. Es una huella de la numeración heredada del programa y no indica dificultad. Lo que manda es la secuencia de estudio, que es la del diagrama y la de la tabla de clases.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B18-C01 — Variables discretas](B18-C01.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C03 — Variables continuas](B18-C03.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C05 — PMF](B18-C05.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C07 — PDF](B18-C07.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C09 — CDF](B18-C09.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C11 — Esperanza](B18-C11.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C13 — Varianza](B18-C13.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C15 — Covarianza](B18-C15.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C17 — Momentos](B18-C17.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C19 — Transformaciones](B18-C19.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C21 — Soporte y distribución de una variable](B18-C21.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C22 — Funciones de distribución por tramos](B18-C22.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C23 — Cuantiles y función inversa](B18-C23.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C24 — Esperanza de funciones de variables](B18-C24.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C25 — Linealidad de la esperanza](B18-C25.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C26 — Desigualdad de Jensen](B18-C26.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C27 — Varianza de sumas](B18-C27.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C28 — Distribuciones conjuntas](B18-C28.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C29 — Marginalización](B18-C29.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C30 — Distribuciones condicionales](B18-C30.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C31 — Correlación frente a independencia](B18-C31.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C32 — Cambio de variables discreto y continuo](B18-C32.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C33 — Función generadora de momentos](B18-C33.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C34 — Función característica](B18-C34.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C35 — Covarianza de vectores aleatorios](B18-C35.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C36 — Esperanza infinita y contraejemplos](B18-C36.md) | 📝 ficha (por desarrollar) | B03, B16 |
| [B18-C37 — Momentos inexistentes](B18-C37.md) | 📝 ficha (por desarrollar) | B03, B16 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar: el temario está revisado, pero su redacción completa está pendiente, y por eso los enlaces de la tabla anterior llevan a fichas y no a lecciones terminadas.

### B18-C01 — Variables discretas

La pregunta de esta clase es cómo se convierte un resultado del azar en un número cuando los valores posibles se pueden contar uno a uno. La idea central es que una variable aleatoria es una función que va del espacio muestral a los números reales, y que es discreta cuando toma una cantidad finita de valores, o infinita pero numerable, como los enteros. No es «un número al azar»: es una regla fija cuyo resultado depende de qué suceda.

Un ejemplo breve: lanzas dos monedas y defines X como el número de caras. Los resultados son cara-cara, cara-cruz, cruz-cara y cruz-cruz, y X vale dos, uno, uno y cero respectivamente. Fíjate en que dos resultados distintos dan el mismo número, y eso es lo normal.

Lo que más cuesta es separar el resultado del experimento del número que lo representa, y entender que X no es un valor, sino la regla. Conecta hacia delante con la PMF, que dice cuánta probabilidad tiene cada valor, y hacia atrás con el espacio muestral de B16.

### B18-C03 — Variables continuas

Esta clase responde a una pregunta incómoda: ¿qué pasa cuando los valores posibles llenan un intervalo, como el tiempo de espera en una ventanilla o la altura de una persona? La idea central es que ya no se puede asignar probabilidad a cada valor aislado, porque hay demasiados. Lo que sí tiene probabilidad son los intervalos. De hecho, la probabilidad de que una variable continua tome exactamente un valor concreto es cero.

Un ejemplo breve: si el tiempo de espera es un número cualquiera entre cero y diez minutos, la probabilidad de que sea exactamente tres minutos es cero, pero la de que esté entre dos y cuatro minutos puede ser perfectamente positiva. Que un suceso tenga probabilidad cero no significa que sea imposible, y esa es la idea que más cuesta aceptar.

La clase prepara el terreno para la densidad. Conecta con las integrales de B03 y con la clase anterior, de la que es la versión continua.

### B18-C05 — PMF

La pregunta es cómo describir de forma completa una variable discreta. La respuesta es la función de masa de probabilidad, llamada PMF por sus siglas en inglés: una lista que da, para cada valor posible, su probabilidad. Debe cumplir dos reglas simples. Todas las probabilidades son mayores o iguales que cero, y su suma total es uno. Se escribe p de x, que significa «la probabilidad de que la variable valga x».

Un ejemplo breve: con la suma de dos dados, la masa del siete es seis treinta y seisavos, porque seis de los treinta y seis resultados igualmente probables suman siete; la del dos es un treinta y seisavo. Dibujada, la masa forma un triángulo con el siete en el centro, como en la primera figura.

Lo que suele costar es calcular la masa contando bien los casos, sin olvidar los resultados que dan el mismo valor. Conecta con la CDF, que acumula la masa, y con la esperanza, que la usa como peso.

### B18-C07 — PDF

La pregunta es cómo describir una variable continua si no podemos dar probabilidad a cada punto. La respuesta es la función de densidad de probabilidad, la PDF. Su idea central es que la probabilidad de un intervalo es el área bajo la curva sobre ese intervalo. La densidad en sí no es una probabilidad: puede valer más que uno, y solo se vuelve probabilidad al multiplicarla por una anchura pequeña.

Un ejemplo breve: la densidad f de x igual a dos x en el intervalo de cero a uno tiene área total uno, pues el triángulo mide base uno por altura dos entre dos. La probabilidad de que la variable esté entre cero y un medio es el área de un triángulo más pequeño, un cuarto.

Lo más difícil es resistir la tentación de leer la altura de la curva como una probabilidad. Conecta con las integrales de B03 y con la CDF, que es su área acumulada.

### B18-C09 — CDF

Esta clase introduce la función de distribución acumulada, que responde a una sola pregunta: ¿cuál es la probabilidad de que la variable sea menor o igual que x? Se escribe F de x. Su gran virtud es que sirve para todo tipo de variables, discretas, continuas o mezcladas, y por eso es la descripción más general que existe.

Un ejemplo breve: para la suma de dos dados, F de siete es siete doceavos, que es la probabilidad de sacar siete o menos. En una variable discreta, la acumulada sube a saltos, y el tamaño de cada salto es la masa de ese valor. En una continua sube de forma suave.

Hay cuatro propiedades que se estudian y se memorizan mejor entendiéndolas: nunca decrece, vale cero lejos a la izquierda, vale uno lejos a la derecha y es continua por la derecha. Lo que cuesta es el sentido de la desigualdad, menor o igual, que importa en las variables discretas. Conecta con cuantiles y con la clase de funciones por tramos.

### B18-C11 — Esperanza

La pregunta es cuál es el valor típico de una variable aleatoria si repetimos el experimento muchas veces. La esperanza, o valor esperado, responde con un promedio ponderado: cada valor se multiplica por su probabilidad y se suman los productos. En el caso continuo la suma se convierte en integral. Es el centro de gravedad de la distribución, el punto donde se equilibraría si las probabilidades fueran pesos.

Un ejemplo breve: en un dado justo la esperanza es tres y medio, aunque nunca se pueda sacar ese valor. La esperanza no tiene por qué ser un valor posible. Lo que dice es que, a la larga, el promedio de muchas tiradas se acerca a tres y medio.

Lo que cuesta es no confundirla con «el valor más probable» ni con «el valor que va a salir». Conecta con la varianza, con la linealidad y, al final del bloque, con los casos en que la esperanza es infinita.

### B18-C13 — Varianza

La pregunta es cuánto se aleja una variable de su centro. La varianza mide la dispersión: es el promedio del cuadrado de la distancia entre la variable y su esperanza. Se eleva al cuadrado para que las desviaciones hacia un lado y hacia el otro no se cancelen. La raíz cuadrada de la varianza es la desviación típica, que vuelve a tener las mismas unidades que la variable.

Un ejemplo breve: en un dado justo la varianza es treinta y cinco doceavos, aproximadamente 2,92, y la desviación típica ronda 1,71. Una fórmula muy útil dice que la varianza es el promedio de los cuadrados menos el cuadrado del promedio.

Lo que cuesta es entender por qué cuadrados y no valores absolutos, y recordar que al multiplicar la variable por una constante la varianza se multiplica por la constante al cuadrado. Conecta con la esperanza, con la covarianza y con la varianza de sumas.

### B18-C15 — Covarianza

La pregunta es cómo se mueven dos variables a la vez. La covarianza es el promedio del producto de las desviaciones de cada variable respecto de su esperanza. Si cuando una está por encima de su centro la otra también tiende a estarlo, la covarianza es positiva; si tienden a ir en sentidos opuestos, es negativa; si no hay tendencia lineal, es cercana a cero. Dividida entre las desviaciones típicas da la correlación, un número entre menos uno y uno.

Un ejemplo breve: la estatura y el peso de una persona suelen tener covarianza positiva. Lo que importa es que la covarianza solo detecta tendencias lineales, así que puede ser cero entre variables claramente relacionadas.

Lo que cuesta es interpretar su tamaño, porque depende de las unidades. Conecta con la varianza, que es la covarianza de una variable consigo misma, y con la distribución conjunta.

### B18-C17 — Momentos

La pregunta es qué otros números, además de la esperanza y la varianza, describen la forma de una distribución. Los momentos son esperanzas de potencias de la variable: el primer momento es la esperanza, el segundo es la esperanza del cuadrado, y así sucesivamente. Los momentos centrales se calculan restando antes la esperanza, y el segundo momento central es la varianza.

Un ejemplo breve: el tercer momento central normalizado mide la asimetría de la distribución, es decir, si tiene una cola más larga hacia un lado, y el cuarto mide el peso de las colas. Una distribución simétrica tiene asimetría cero.

Lo que cuesta es ver para qué sirven los momentos de orden alto y recordar que no siempre existen: la clase final del bloque vuelve a ello. Conecta con la función generadora de momentos, que los empaqueta todos.

### B18-C19 — Transformaciones

La pregunta es qué distribución tiene Y igual a g de X cuando se conoce la de X. La idea central es que una transformación no cambia el experimento, solo cambia la regla que asigna números. En el caso discreto se reagrupan las masas: si dos valores de X dan el mismo valor de Y, sus masas se suman. En el continuo se pasa por la acumulada.

Un ejemplo breve: si X vale menos uno, cero o uno con la misma probabilidad y Y es X al cuadrado, entonces Y vale uno con probabilidad dos tercios y cero con un tercio, porque menos uno y uno se reúnen en el mismo valor.

Lo que cuesta es que la transformación puede no ser inyectiva y entonces hay que reunir varios valores. Conecta con el cambio de variables, que da la fórmula general para las densidades.

### B18-C21 — Soporte y distribución de una variable

La pregunta es cuándo dos variables aleatorias son «la misma» a efectos de probabilidad. La clase separa dos ideas: el soporte, que es el conjunto de valores que la variable puede tomar con probabilidad positiva (o, en el caso continuo, donde la densidad no es cero), y la distribución, que es la ley completa de cómo se reparte la probabilidad entre esos valores.

Un ejemplo breve: dos personas lanzan cada una su moneda justa y definen X como 1 si sale cara. Las dos variables son distintas, porque dependen de monedas distintas, pero tienen exactamente la misma distribución. Se dice que están idénticamente distribuidas.

Lo que cuesta es entender que la distribución no determina la variable: la misma ley puede vivir en variables muy diferentes. Conecta con la CDF, que caracteriza la distribución, y con las variables independientes e idénticamente distribuidas de bloques posteriores.

### B18-C22 — Funciones de distribución por tramos

La pregunta es qué hacer cuando una variable no es ni del todo discreta ni del todo continua, o cuando su acumulada se escribe con fórmulas distintas en distintos tramos. La clase enseña a leer y construir acumuladas definidas por partes, con saltos donde hay masa puntual y tramos suaves donde hay densidad.

Un ejemplo breve y ficticio: el tiempo de espera en una ventanilla es cero con probabilidad 0,4, porque a veces no hay cola, y en caso contrario sigue una ley exponencial de media uno. La acumulada vale cero para valores negativos, da un salto de 0,4 en el cero y luego crece de forma continua hasta uno.

Lo que cuesta es fijarse en los saltos y en el sentido de la desigualdad. Conecta con la clase de CDF y con la de cuantiles, donde las acumuladas con saltos y con tramos planos obligan a definir bien la inversa.

### B18-C23 — Cuantiles y función inversa

La pregunta es cómo pasar de una probabilidad a un valor. El cuantil de orden p es el menor valor x tal que la acumulada en x alcanza al menos p. La mediana es el cuantil de orden un medio; los cuartiles y los percentiles son otros casos. Cuando la acumulada es continua y creciente, el cuantil es simplemente su función inversa.

Un ejemplo breve: para la densidad dos x en el intervalo de cero a uno, la acumulada es x al cuadrado, así que la mediana cumple x al cuadrado igual a un medio, es decir, la raíz de un medio, aproximadamente 0,7071. Esa idea, usada al revés, permite simular: si U es uniforme entre cero y uno, el cuantil de U tiene la distribución deseada.

Lo que cuesta es manejar acumuladas con saltos o tramos planos, donde la inversa no existe tal cual. Conecta con CDF, con simulación y con el valor en riesgo de bloques posteriores.

### B18-C24 — Esperanza de funciones de variables

La pregunta es cómo calcular el promedio de g de X sin tener que averiguar antes la distribución completa de Y igual a g de X. La respuesta es una regla muy práctica, a veces llamada «la ley del estadístico inconsciente»: basta promediar los valores de g sobre la distribución original de X, con suma si es discreta y con integral si es continua.

Un ejemplo breve: para un dado, la esperanza de X al cuadrado es la media de uno, cuatro, nueve, dieciséis, veinticinco y treinta y seis, que da noventa y uno sextos, aproximadamente 15,17, sin necesidad de calcular la distribución de los cuadrados.

Lo que cuesta es recordar que, en general, la esperanza de g de X no es g de la esperanza de X; justo eso detalla Jensen. Conecta con la esperanza, con los momentos y con la varianza.

### B18-C25 — Linealidad de la esperanza

La pregunta es qué pasa con el promedio de una suma. La respuesta, sorprendentemente simple y potente, es que la esperanza de una suma es la suma de las esperanzas, y la de una constante por una variable es la constante por la esperanza. Todo eso se cumple siempre, sin exigir independencia entre las variables.

Un ejemplo breve: la esperanza de la suma de dos dados es tres y medio más tres y medio, siete, aunque los dos lanzamientos fueran dependientes. La técnica de descomponer una cantidad complicada en una suma de indicadores sencillos, que valen uno o cero, resuelve problemas de recuento que parecen difíciles.

Lo que cuesta es creer que no hace falta independencia, porque con la varianza sí hace falta. Conecta con la esperanza, con la varianza de sumas y con las leyes de grandes números.

### B18-C26 — Desigualdad de Jensen

La pregunta es qué relación hay entre el promedio de una función y la función del promedio. La desigualdad de Jensen dice que, si g es convexa, es decir, con forma de valle, entonces la esperanza de g de X es mayor o igual que g de la esperanza de X. Si g es cóncava, con forma de colina, la desigualdad se invierte.

Un ejemplo breve: con un dado, la esperanza del cuadrado es 15,17, mayor que el cuadrado de la esperanza, 12,25, porque elevar al cuadrado es convexo. La diferencia entre ambos es exactamente la varianza, 2,92. Con la raíz cuadrada, que es cóncava, ocurre lo contrario.

Lo que cuesta es recordar el sentido y comprobar la convexidad. Conecta con la varianza, que es un caso particular, y con la aversión al riesgo, donde la forma de una función de utilidad cambia las comparaciones.

### B18-C27 — Varianza de sumas

La pregunta es cuánto se dispersa una suma de variables. A diferencia de la esperanza, aquí las relaciones entre variables importan: la varianza de X más Y es la varianza de X, más la de Y, más dos veces la covarianza entre ambas. Si las variables no están correlacionadas, el término cruzado desaparece y las varianzas se suman.

Un ejemplo breve: con dos dados independientes, la varianza de la suma es 35/6, el doble de la de un dado. En cambio, si dos variables están muy correlacionadas, la suma se dispersa más que la suma de las dispersiones, y si lo están de forma negativa, menos. Esa es la lógica de la diversificación.

Lo que cuesta es olvidar el término cruzado. Conecta con la covarianza, con la linealidad y con la desviación típica del promedio de muchas observaciones.

### B18-C28 — Distribuciones conjuntas

La pregunta es cómo describir dos o más variables que viven en el mismo experimento. La distribución conjunta da la probabilidad de cada combinación de valores: en el caso discreto, una tabla; en el continuo, una densidad sobre el plano, de modo que las probabilidades son volúmenes. Contiene toda la información, incluidas las relaciones entre variables.

Un ejemplo breve: dos variables que valen cero o uno pueden describirse con una tabla de cuatro casillas cuyas probabilidades suman uno. Con la tabla se calcula cualquier cosa: una probabilidad, una esperanza, una covarianza.

Lo que cuesta es ver que conocer cada variable por separado no basta para conocer la pareja: dos tablas distintas pueden tener las mismas marginales. Conecta con la covarianza, con las marginales y las condicionales, y con la independencia.

### B18-C29 — Marginalización

La pregunta es cómo recuperar la distribución de una sola variable a partir de la conjunta. Se «marginaliza»: para obtener la distribución de X se suman las probabilidades de la tabla sobre todos los valores de Y, o se integra la densidad conjunta respecto de Y. El nombre viene de que, en una tabla, las sumas se escriben en los márgenes.

Un ejemplo breve: en una tabla de dos por dos, sumar cada fila da la distribución de una variable, y sumar cada columna da la de la otra. Las marginales dicen cómo es cada variable mirada sola, pero ocultan cómo se relacionan.

Lo que cuesta es entender qué información se pierde al marginalizar. Conecta con la distribución conjunta, con la probabilidad total de B16 y con la independencia, que se reconoce comparando conjunta y marginales.

### B18-C30 — Distribuciones condicionales

La pregunta es cómo cambia lo que sabemos de una variable cuando conocemos el valor de otra. La distribución condicional de Y dado que X vale x es la conjunta dividida entre la marginal de X en ese valor: una cantidad de probabilidad de B16 llevada a variables. De ella sale la esperanza condicional, el promedio de Y cuando X vale x.

Un ejemplo breve: en una tabla, se toma la fila correspondiente al valor x de X, se divide cada casilla entre la suma de la fila, y se obtiene una nueva distribución que suma uno. Es la fotografía de Y cuando se sabe lo que vale X.

Lo que cuesta es mantener claro cuál es la variable condicionante y no confundir la condicional con la conjunta. Conecta con la marginalización, con la independencia, que es el caso en que condicionar no cambia nada, y con el teorema de Bayes.

### B18-C31 — Correlación frente a independencia

La pregunta es si dos variables sin correlación son independientes. La respuesta es que no. La independencia exige que la conjunta sea el producto de las marginales, una condición fuerte que implica correlación cero. La correlación cero es solo una condición débil: dice que no hay tendencia lineal, pero puede haber una relación fuerte de otro tipo.

Un ejemplo breve: sea X igual a menos uno, cero o uno con la misma probabilidad e Y igual a X al cuadrado. Entonces Y está totalmente determinada por X, pero la covarianza es cero, porque la tendencia hacia la izquierda se compensa con la de la derecha.

Lo que cuesta es abandonar el atajo mental «sin correlación, sin relación». Conecta con la covarianza, con las condicionales y con los análisis de riesgo donde una correlación baja da falsa tranquilidad.

### B18-C32 — Cambio de variables discreto y continuo

La pregunta es cómo obtener la distribución de una función de variables cuando se quiere una fórmula. En el caso discreto se suman las masas de los valores que dan el mismo resultado. En el continuo y con una función monótona, la nueva densidad es la antigua evaluada en la inversa y multiplicada por el valor absoluto de la derivada de la inversa. Ese factor corrige el hecho de que la transformación estira o comprime el eje.

Un ejemplo breve: si X es uniforme entre cero y uno e Y es X al cuadrado, la densidad de Y es uno entre dos veces la raíz de y, en el intervalo de cero a uno, mayor cerca del cero.

Lo que cuesta es no olvidar el factor de la derivada. Conecta con las transformaciones, con las integrales de B03 y con las distribuciones continuas de B20.

### B18-C33 — Función generadora de momentos

La pregunta es si existe un objeto único que contenga todos los momentos. La función generadora de momentos de X, que llamamos M de t, es la esperanza de e elevado a t por X. Sus derivadas en cero devuelven los momentos: la primera es la esperanza, la segunda es el segundo momento. Además, la generadora de una suma de variables independientes es el producto de las generadoras.

Un ejemplo breve: para una variable que vale uno con probabilidad p y cero con probabilidad uno menos p, la generadora es uno menos p más p por e elevado a t. Derivar en cero devuelve p, la esperanza.

Lo que cuesta es que puede no existir en un entorno del cero y que no siempre determina la distribución. Conecta con los momentos, con la función característica y con las sumas de variables independientes.

### B18-C34 — Función característica

La pregunta es qué hacer cuando la función generadora no existe. La función característica es la esperanza de e elevado a i por t por X, donde i es la unidad imaginaria. Como el módulo de ese exponente complejo siempre vale uno, la esperanza existe para toda variable aleatoria. Eso la hace una herramienta universal.

Un ejemplo breve: la variable de Cauchy no tiene esperanza ni generadora, pero sí tiene función característica, que vale e elevado a menos el valor absoluto de t. Por eso se puede usar para estudiar sumas de variables de ese tipo.

Lo que cuesta es trabajar con números complejos sin perder la intuición. Conecta con la función generadora, con la suma de variables independientes y con los teoremas de convergencia de bloques posteriores. La clase se limita a lo básico: qué es, por qué existe siempre y para qué sirve.

### B18-C35 — Covarianza de vectores aleatorios

La pregunta es cómo resumir de una vez las relaciones entre varias variables. Un vector aleatorio junta variables en una columna. Su vector de esperanzas junta los centros y su matriz de covarianzas ordena en una tabla todas las covarianzas: las varianzas van en la diagonal, y fuera de ella están las covarianzas entre pares.

Un ejemplo breve: con dos variables, la matriz es de dos por dos, simétrica, con las dos varianzas en la diagonal y la covarianza repetida fuera. Si se transforma el vector de forma lineal, la matriz se transforma de manera sencilla.

Lo que cuesta es manejar la notación matricial, no la idea. Conecta con la covarianza, con la varianza de sumas y con el análisis de carteras de bloques posteriores.

### B18-C36 — Esperanza infinita y contraejemplos

La pregunta es si toda variable aleatoria tiene esperanza. No. Hay variables cuya esperanza es infinita, y otras para las que la serie o la integral que la define no converge de forma que dé un resultado único. La clase estudia el ejemplo clásico del juego de San Petersburgo, donde el premio se duplica cada vez que sale cara.

Un ejemplo breve: si el premio es dos elevado a k cuando la primera cara sale en el k-ésimo lanzamiento, cada término de la suma de la esperanza vale uno, y la suma crece sin límite. Un juego así tiene esperanza infinita aunque casi siempre el premio sea pequeño.

Lo que cuesta es aceptar que el promedio de muchas repeticiones no se estabiliza. Conecta con la esperanza, con la ley de los grandes números y con el riesgo, porque la esperanza deja de ser un resumen útil.

### B18-C37 — Momentos inexistentes

La pregunta final es cuándo un momento no existe y qué consecuencias tiene. Una variable tiene momento de orden k solo si la esperanza del valor absoluto de la variable elevado a k es finita. Hay variables con esperanza finita pero varianza infinita, y otras, como la de Cauchy, sin ningún momento. Las colas pesadas son la causa.

Un ejemplo breve: en una simulación de la variable de Cauchy, el promedio de cien mil observaciones sigue dando saltos y no se acerca a ningún valor, porque no hay esperanza a la que acercarse. En cambio, la mediana sí es estable.

Lo que cuesta es detectar que los datos vienen de una distribución así. Conecta con los momentos, con la función característica, con la esperanza infinita y con el riesgo de cola.

## Conceptos clave paso a paso

Antes de los ejemplos, conviene detenerse en las ideas que sostienen todo el bloque. Cada una se presenta primero con una imagen sencilla, después con su definición y al final con su advertencia.

### La variable aleatoria es una función

Imagina que lanzas dos dados y que alguien te pregunta por la suma. El experimento tiene treinta y seis resultados posibles, como el par (3, 5). La suma es una regla que toma ese par y devuelve el número ocho. Esa regla no cambia nunca: el par (3, 5) siempre da ocho. Lo que cambia de una repetición a otra es el par que sale. Ahí está el azar.

Formalmente, si llamamos Ω al conjunto de resultados posibles del experimento, una variable aleatoria X es una función que va de Ω a los números reales. Se escribe X de omega para decir «el número que X asigna al resultado omega». Los sucesos de los que hablaba la probabilidad clásica se traducen sin esfuerzo. El suceso «la suma es siete» es el conjunto de los resultados omega tales que X de omega vale siete, y su probabilidad se escribe P de X igual a siete.

La analogía útil es la de una báscula que pesa lo que salga de una bolsa. La báscula es la regla; lo que hay en la bolsa es el azar. Pero la analogía tiene un límite: una báscula da siempre el mismo peso a un mismo objeto, y una variable aleatoria también, pero una misma bolsa puede tener varias básculas, es decir, varias variables aleatorias definidas sobre el mismo experimento. Con dos dados puedes medir la suma, el máximo, la diferencia o si los dos números coinciden. Son cuatro variables distintas sobre el mismo experimento, y entre ellas hay relaciones que el resto del bloque aprende a describir.

### Discreta, continua y las dos cosas a la vez

Una variable es discreta si sus valores posibles se pueden numerar, como contar clientes que llegan en una hora. Es continua si sus valores llenan un intervalo y la probabilidad de cada valor aislado es cero, como medir un tiempo con precisión infinita. Hay casos intermedios, como la espera que es cero con cierta probabilidad y positiva y continua en caso contrario. La acumulada, que veremos enseguida, trata los tres casos con una sola definición.

El soporte es el conjunto de valores donde la variable puede caer con probabilidad positiva o con densidad positiva. Para el dado es el conjunto de uno a seis. Para la densidad dos x en el intervalo de cero a uno es ese intervalo. Conocer el soporte evita errores tontos, como integrar fuera de donde la densidad existe.

### Tres retratos de la misma distribución

La distribución de una variable es la ley que dice cómo se reparte la probabilidad entre sus valores. Se puede retratar de tres maneras. La función de masa, o PMF, vale para las discretas y da la probabilidad de cada valor. La función de densidad, o PDF, vale para las continuas y da una altura cuya área sobre un intervalo es la probabilidad. La función de distribución acumulada, o CDF, vale para todas y da la probabilidad de quedarse en un valor o por debajo.

La relación entre ellas es de «sumar» y «derivar». La acumulada de una discreta es la suma de las masas hasta ese valor. La acumulada de una continua es la integral de la densidad hasta ese valor, de modo que la densidad es la derivada de la acumulada donde esta se pueda derivar. La primera figura del bloque muestra los tres retratos lado a lado: es la mejor imagen para volver cuando algo se mezcle.

Una regla de lectura evita muchos errores. De la masa se leen probabilidades de puntos. De la densidad se leen probabilidades de intervalos, con áreas. De la acumulada se leen probabilidades de colas, y por resta, de cualquier intervalo: la probabilidad de que la variable esté entre a y b es F de b menos F de a.

### Esperanza: el punto de equilibrio

La esperanza se calcula como un promedio donde cada valor pesa lo que pesa su probabilidad. En símbolos, la esperanza de X es la suma de x por la masa de x, o la integral de x por la densidad. Si imaginas la distribución como una barra con pesos colocados en cada valor, la esperanza es el punto donde la barra se mantiene en equilibrio sobre un dedo.

Hay una definición operativa que da sentido práctico: si repites el experimento muchas veces e imaginas el promedio de los resultados, ese promedio se acercará a la esperanza. Esa afirmación es un teorema, la ley de los grandes números, que se estudia más adelante. Por ahora, tómala como una guía.

La esperanza tiene un límite que conviene grabar desde el principio. No dice nada de la dispersión: dos variables pueden tener el mismo centro y ser una casi constante y otra enormemente variable. Para eso está la varianza. Y para variables con valores extremos, la esperanza puede estar dominada por casos raros o directamente no existir.

### Varianza y desviación típica

La varianza es el promedio del cuadrado de la distancia al centro. Si la esperanza es la letra griega mu, la varianza es la esperanza de X menos mu, elevado al cuadrado. Cuadrar sirve para que los números negativos y positivos no se cancelen y para penalizar más los alejamientos grandes. Como el cuadrado cambia las unidades, se toma la raíz y se obtiene la desviación típica, en las mismas unidades que la variable.

La fórmula de cálculo, más cómoda, dice que la varianza es la esperanza del cuadrado menos el cuadrado de la esperanza. Una propiedad central es que sumar una constante a la variable no cambia la dispersión, mientras que multiplicarla por una constante a multiplica la varianza por a al cuadrado. Si mides el tiempo en minutos y lo pasas a segundos, la varianza se multiplica por tres mil seiscientos.

### Linealidad: lo que siempre se cumple, y lo que no

La esperanza de una suma es la suma de las esperanzas. Es cierto siempre, para cualquier par de variables, sin pedir independencia. Es la propiedad más usada de todo el bloque, y la que permite resolver problemas de recuento sin calcular distribuciones complejas: se escribe lo que se cuenta como una suma de indicadores, y se suma la probabilidad de cada indicador.

La varianza no se comporta igual. La varianza de una suma incluye un término cruzado, el doble de la covarianza. Solo cuando las variables no están correlacionadas la varianza de la suma es la suma de las varianzas. Este contraste, linealidad plena para la esperanza y linealidad con corrección para la varianza, es una de las ideas que más se confunden.

### Conjunta, marginal y condicional

Cuando dos variables viven en el mismo experimento, la información completa está en la distribución conjunta. A partir de ella se obtienen dos tipos de distribuciones derivadas. La marginal se consigue sumando o integrando sobre la otra variable, y retrata una variable mirada sola. La condicional se consigue fijando el valor de una variable y reescalando para que la suma vuelva a ser uno, y retrata una variable sabiendo algo de la otra.

Dos variables son independientes cuando la conjunta es el producto de las marginales para todos los valores, o, dicho de otro modo, cuando saber una no cambia lo que se sabe de la otra. La independencia es una afirmación sobre toda la distribución. La correlación es solo un número, y resume la parte lineal de la relación. Por eso la independencia implica correlación cero, pero no al revés.

### Transformar, invertir y simular

Si Y es una función de X, su distribución sale de la de X. En lo discreto se reagrupan masas. En lo continuo, si la función es creciente, la acumulada de Y en y es la de X en la inversa de la función, y derivando se obtiene la densidad. El factor de la derivada de la inversa aparece porque la transformación estira o comprime el eje, y la densidad debe compensarlo para que el área total siga siendo uno.

Una transformación especialmente útil es la de los cuantiles. Si U es uniforme entre cero y uno, aplicar a U la función cuantil de una distribución dada produce una variable con esa distribución. Es la base de gran parte de la simulación: los ordenadores saben generar números casi uniformes, y con esta regla los convierten en cualquier otra distribución para la cual se conozca la acumulada inversa.

### Momentos, generadoras y el cuidado con las colas

Los momentos extienden la esperanza y la varianza a potencias mayores. La función generadora de momentos es una esperanza de una exponencial que guarda todos los momentos en sus derivadas en cero, y la función característica hace lo mismo con una exponencial compleja, con la ventaja de que siempre existe.

Todo lo anterior descansa en una suposición silenciosa: que las sumas y las integrales convergen. No siempre lo hacen. Una variable con colas muy pesadas puede tener esperanza infinita o no tener esperanza. En ese caso, los promedios de muestras grandes no se estabilizan, la varianza pierde sentido y hay que usar otros resúmenes, como la mediana o los cuantiles. Esa es la gran advertencia del bloque y su cierre natural.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Son datos ficticios de ejercicio, sin ninguna intención de recomendar nada.

### Ejemplo 1: la suma de dos dados, de la masa a la varianza

Sea X la suma de dos dados justos. Hay treinta y seis resultados igualmente probables. El valor siete se obtiene de seis maneras: uno y seis, dos y cinco, tres y cuatro, y sus opuestos. Por eso la masa del siete es seis treinta y seisavos, que simplificada es un sexto. La del dos y la del doce es un treinta y seisavo cada una. La masa crece de uno en uno hasta el siete y luego baja, y la suma de las once masas es uno.

La acumulada se obtiene sumando. Hasta el cinco acumula diez treinta y seisavos, que es cinco dieciochavos. Hasta el seis acumula quince treinta y seisavos, cinco doceavos. Hasta el siete acumula veintiún treinta y seisavos, que es siete doceavos, aproximadamente 0,5833. Así, la probabilidad de sacar siete o menos es algo más que la mitad.

La esperanza es la suma de cada valor por su masa y da exactamente siete, el centro de la distribución triangular. Para la varianza, se calcula la esperanza del cuadrado, que da 329 sextos, aproximadamente 54,83, y se resta el cuadrado de la esperanza, 49. La varianza es 35 sextos, aproximadamente 5,8333, y la desviación típica es 2,415. Obsérvese la coincidencia con la linealidad: cada dado tiene varianza 35 doceavos, y dos dados independientes suman 35 sextos.

```python
from fractions import Fraction as F
import itertools
p = {}
for a, b in itertools.product(range(1, 7), repeat=2):
    p[a + b] = p.get(a + b, 0) + F(1, 36)
E = sum(k * q for k, q in p.items())
V = sum(k * k * q for k, q in p.items()) - E ** 2
print(p[7], E, V, float(V))   # 1/6 7 35/6 5.8333...
```

### Ejemplo 2: una densidad lineal, su acumulada, su esperanza y su mediana

Sea X una variable continua con densidad f de x igual a dos x en el intervalo de cero a uno, y cero fuera. Primero se comprueba que es una densidad: el área bajo la recta es la de un triángulo de base uno y altura dos, que vale uno. Segundo, la acumulada se obtiene integrando: F de x es x al cuadrado en el intervalo, cero a la izquierda y uno a la derecha. Con ella, la probabilidad de que X sea menor o igual que un medio es un cuarto, 0,25, y la de que esté entre un medio y uno es 0,75.

La esperanza es la integral de x por dos x, es decir, dos tercios, aproximadamente 0,6667. Tiene sentido: la densidad crece, así que hay más probabilidad cerca del uno y el centro queda por encima de un medio. Para la varianza, la esperanza de X al cuadrado es la integral de dos x al cubo, un medio, y la varianza es un medio menos cuatro novenos, es decir, un dieciochoavo, aproximadamente 0,0556.

La mediana es el valor x tal que x al cuadrado vale un medio, o sea la raíz de un medio, 0,7071. Se observa que la mediana, 0,7071, supera a la esperanza, 0,6667: la densidad tiene la cola más larga hacia la izquierda. Una simulación de doscientos mil valores, obtenidos como la raíz de números uniformes con semilla fija, da una media de 0,6662, una varianza de 0,0556 y una proporción de valores por debajo de un medio de 0,2501. Coincide con las cuentas exactas, y de paso ilustra la regla de simulación por cuantiles.

```python
import random, math
random.seed(18)
xs = [math.sqrt(random.random()) for _ in range(200000)]
m = sum(xs) / len(xs)
v = sum((x - m) ** 2 for x in xs) / len(xs)
print(round(m, 4), round(v, 4), sum(x <= 0.5 for x in xs) / len(xs))
```

### Ejemplo 3: una tabla conjunta, marginales, condicional y covarianza

Dos variables X e Y valen cero o uno. Su distribución conjunta es la siguiente: la probabilidad de X cero e Y cero es 0,1; de X cero e Y uno, 0,2; de X uno e Y cero, 0,3; y de X uno e Y uno, 0,4. Las cuatro suman uno. Las marginales salen de sumar: la probabilidad de que X valga cero es 0,3 y de que valga uno, 0,7; la de que Y valga cero es 0,4 y de que valga uno, 0,6.

La condicional de Y sabiendo que X vale uno se obtiene dividiendo la fila entre 0,7: la probabilidad de Y igual a uno es 0,4 entre 0,7, aproximadamente 0,5714. Sin saber X, esa probabilidad era 0,6. Saber que X vale uno la baja ligeramente, señal de que las variables no son independientes. Se confirma con el producto de marginales: para el par cero-cero daría 0,3 por 0,4, que es 0,12, y la tabla dice 0,1.

Las esperanzas son 0,7 y 0,6. La esperanza del producto es la probabilidad de que ambas valgan uno, 0,4. La covarianza es 0,4 menos 0,7 por 0,6, es decir, menos 0,02. Las varianzas son 0,21 y 0,24, y la correlación es menos 0,02 dividido entre la raíz de 0,21 por 0,24, aproximadamente menos 0,089. Es pequeña y negativa. Por último, la varianza de la suma es 0,21 más 0,24 menos dos por 0,02, es decir, 0,41; y se comprueba directamente con la distribución de la suma, que vale cero con 0,1, uno con 0,5 y dos con 0,4, con esperanza 1,3 y varianza 0,41.

```python
from fractions import Fraction as F
J = {(0,0):F(1,10),(0,1):F(2,10),(1,0):F(3,10),(1,1):F(4,10)}
EX = sum(x*p for (x,y),p in J.items()); EY = sum(y*p for (x,y),p in J.items())
EXY = sum(x*y*p for (x,y),p in J.items())
print(EX, EY, EXY - EX*EY)   # 7/10 3/5 -1/50
```

### Ejemplo 4: correlación cero sin independencia

Sea X igual a menos uno, cero o uno, con probabilidad un tercio cada uno, e Y igual a X al cuadrado. Entonces Y es cero cuando X es cero, y uno cuando X es menos uno o uno. Está completamente determinada por X.

La esperanza de X es cero. La esperanza del producto X por Y es la de X al cubo, que vale menos un tercio, cero y un tercio, es decir, cero en total. Por tanto, la covarianza es cero menos cero por la esperanza de Y: cero. Y sin embargo no son independientes: la probabilidad de que Y valga cero es un tercio, pero sabiendo que X vale cero esa probabilidad es uno. La conclusión es que la covarianza detecta relaciones lineales, y la que hay aquí es una parábola, simétrica, que se compensa a ambos lados del cero.

### Ejemplo 5: transformar y simular con cuantiles

Primera parte: sea X uniforme en el intervalo de cero a uno e Y igual a X al cuadrado. La acumulada de Y en y es la probabilidad de que X al cuadrado sea menor que y, es decir, de que X sea menor que la raíz de y, que vale la raíz de y. Derivando se obtiene la densidad, uno entre dos veces la raíz de y, en el intervalo de cero a uno. Se verifica con la esperanza: la integral de y por esa densidad es un tercio, igual que la esperanza de X al cuadrado calculada directamente, un tercio.

Segunda parte: se quiere simular una variable con acumulada F de x igual a uno menos e elevado a menos dos x, para x positivo, que es una exponencial de tasa dos. Se despeja la inversa: x igual a menos el logaritmo natural de uno menos u, dividido entre dos. Aplicándola a doscientos mil uniformes con semilla fija se obtiene una media de 0,4992, cercana a la esperanza teórica de 0,5, y una proporción de valores menores o iguales que uno de 0,8649, cercana a uno menos e elevado a menos dos, que es 0,8647.

```python
import random, math
random.seed(18)
ys = [-math.log(1 - random.random()) / 2 for _ in range(200000)]
print(round(sum(ys)/len(ys), 4), sum(y <= 1 for y in ys)/len(ys), 1 - math.exp(-2))
```

### Ejemplo 6: una variable con salto y la acumulada por tramos

Sea el tiempo de espera ficticio X, que vale cero con probabilidad 0,4 y, en caso contrario, sigue una exponencial de media uno. La acumulada es cero para valores negativos y, para x mayor o igual que cero, vale 0,4 más 0,6 por uno menos e elevado a menos x. El salto en cero es de 0,4, la masa puntual. No existe una densidad en el origen, pero sí en el resto.

La esperanza se calcula con el promedio ponderado de los dos casos: 0,4 por cero más 0,6 por uno, es decir, 0,6. Para la mediana se busca x tal que la acumulada valga 0,5. Como en cero ya hay 0,4, falta 0,1 de probabilidad, de modo que 0,6 por uno menos e elevado a menos x debe valer 0,1, de donde uno menos e elevado a menos x es un sexto y x es el logaritmo natural de seis quintos, aproximadamente 0,1823. Es un número sensiblemente menor que la esperanza, 0,6, porque la mitad de la gente espera muy poco y unos pocos esperan mucho.

### Ejemplo 7: Jensen con un dado y la esperanza que no se estabiliza

Con un dado justo, la esperanza vale 3,5. La esperanza del cuadrado es 91 sextos, aproximadamente 15,1667, y el cuadrado de la esperanza es 12,25. Como elevar al cuadrado es una función convexa, el primer número supera al segundo, y la diferencia, 2,9167, es justo la varianza. Con la raíz cuadrada, que es cóncava, se invierte: el promedio de las raíces de uno a seis es 1,8053 y la raíz de 3,5 es 1,8708.

Segunda parte, el reverso de la moneda. En el juego de San Petersburgo se lanza una moneda hasta que salga cara y se paga dos elevado al número de lanzamientos. Cada término de la esperanza vale uno, porque dos elevado a k por uno entre dos elevado a k es uno, y la suma de infinitos unos no converge. Si se cortara el juego tras n lanzamientos, la esperanza valdría n, y crece sin tope. En una simulación con semilla fija, el promedio de los pagos tras cien, mil, diez mil y cien mil partidas fue aproximadamente 10,9, 11,5, 27,2 y 25,9: crece con lentitud y a empujones, sin estabilizarse. Con la variable de Cauchy ocurre algo parecido: los promedios de las primeras cien, mil, diez mil y cien mil observaciones simuladas fueron 0,19, 0,13, menos 0,63 y 16,0, una trayectoria errática.

```python
import random, math
random.seed(18)
c = [math.tan(math.pi * (random.random() - 0.5)) for _ in range(100000)]
for k in (100, 1000, 10000, 100000):
    print(k, sum(c[:k]) / k)
```

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten. Reconocerlos con antelación es la mejor vacuna.

El primero es pensar que una variable aleatoria es un número desconocido. Es una función de los resultados. Se nota cuando alguien trata a X como si fuera una incógnita de una ecuación y trata de despejarla. La cura es preguntar siempre «sobre qué experimento está definida».

El segundo es creer que la altura de la densidad es una probabilidad. Una densidad puede valer más que uno. La densidad uniforme en el intervalo de cero a un cuarto vale cuatro y sigue siendo una densidad válida, porque el área total es uno. Solo las áreas son probabilidades.

El tercero es el cero que no es imposible. Para una variable continua, la probabilidad de cada valor exacto es cero, pero eso no impide que ocurra alguno. El suceso imposible tiene probabilidad cero, pero no todo suceso de probabilidad cero es imposible.

El cuarto es confundir esperanza con valor más probable. En un dado la esperanza es 3,5, que no sale nunca. En una variable con sesgo, la esperanza, la mediana y la moda son tres números distintos, como pasa con la densidad lineal del ejemplo, con esperanza 0,667 y mediana 0,707.

El quinto es aplicar una función antes de promediar y creer que da lo mismo. En general, el promedio de g de X no es g del promedio de X. Jensen dice en qué sentido se desvía cuando g es convexa o cóncava.

El sexto es sumar varianzas sin mirar la covarianza. La varianza de la suma es la suma de las varianzas únicamente si las variables no están correlacionadas. Si están correlacionadas positivamente, la suma se dispersa más; si lo están negativamente, menos.

El séptimo es creer que correlación cero significa independencia. Lo refuta el ejemplo de X y su cuadrado. Lo inverso sí es cierto: si dos variables son independientes y tienen varianza finita, su correlación es cero.

El octavo es olvidar el factor de la derivada al transformar una densidad. Si Y es el cuadrado de una uniforme, la densidad de Y no es la densidad de X evaluada en la raíz: falta dividir entre dos veces la raíz.

El noveno es dar por hecho que toda variable tiene esperanza y varianza. Existen variables sin ninguna de las dos, y usarlas como si existieran lleva a promedios muestrales que nunca se asientan. Antes de interpretar un promedio, conviene preguntarse si la cola de la distribución permite que exista.

El décimo es mezclar el sentido de la desigualdad en la acumulada. La acumulada se define con menor o igual. En una variable discreta, cambiar a estrictamente menor cambia el resultado por la masa del punto, y es una fuente continua de errores de uno en uno.

## Glosario bilingüe

- **Variable aleatoria / random variable**: función que asigna un número real a cada resultado de un experimento aleatorio.
- **Variable discreta / discrete random variable**: variable cuyos valores posibles se pueden numerar.
- **Variable continua / continuous random variable**: variable cuya probabilidad se describe con una densidad y cuyos valores llenan un intervalo.
- **Soporte / support**: conjunto de valores donde la variable tiene probabilidad o densidad positiva.
- **Función de masa de probabilidad (PMF) / probability mass function**: probabilidad de cada valor de una variable discreta.
- **Función de densidad (PDF) / probability density function**: función cuya área sobre un intervalo da la probabilidad de ese intervalo.
- **Función de distribución acumulada (CDF) / cumulative distribution function**: probabilidad de que la variable sea menor o igual que un valor.
- **Cuantil / quantile**: valor que deja a su izquierda una probabilidad dada; la mediana es el cuantil de orden un medio.
- **Esperanza o valor esperado / expectation or expected value**: promedio de la variable ponderado por su probabilidad.
- **Varianza / variance**: promedio del cuadrado de la desviación respecto de la esperanza.
- **Desviación típica / standard deviation**: raíz cuadrada de la varianza.
- **Covarianza / covariance**: promedio del producto de las desviaciones de dos variables respecto de sus esperanzas.
- **Correlación / correlation**: covarianza dividida entre el producto de las desviaciones típicas; está entre menos uno y uno.
- **Momento / moment**: esperanza de una potencia de la variable.
- **Función generadora de momentos / moment generating function**: esperanza de la exponencial de t por X, cuando existe.
- **Función característica / characteristic function**: esperanza de la exponencial compleja de i por t por X, que siempre existe.
- **Distribución conjunta / joint distribution**: ley de probabilidad de varias variables a la vez.
- **Distribución marginal / marginal distribution**: ley de una variable obtenida a partir de la conjunta.
- **Distribución condicional / conditional distribution**: ley de una variable cuando se conoce el valor de otra.
- **Independencia / independence**: la conjunta es el producto de las marginales.
- **Transformación / transformation**: nueva variable obtenida aplicando una función a otra.
- **Desigualdad de Jensen / Jensen's inequality**: relación entre el promedio de una función convexa y la función del promedio.
- **Cola pesada / heavy tail**: distribución cuyas probabilidades extremas decrecen lentamente.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás definir una variable aleatoria sobre un experimento, decir cuál es su soporte y distinguir si es discreta, continua o mixta. Podrás construir su masa, su densidad o su acumulada y pasar de una a otra, calcular probabilidades de intervalos con ellas y leer correctamente cada gráfica.

Podrás calcular la esperanza y la varianza de una variable, con suma o con integral, y usar la fórmula del promedio de una función de la variable sin conocer la distribución de esa función. Podrás aplicar la linealidad de la esperanza para resolver un problema de recuento y la fórmula de la varianza de una suma con su término cruzado. Podrás enunciar la desigualdad de Jensen y decidir, mirando la forma de una función, en qué sentido se cumple.

Podrás trabajar con dos variables: escribir una distribución conjunta, obtener marginales y condicionales, calcular covarianza y correlación y explicar con un contraejemplo por qué correlación cero no es independencia. Podrás obtener la distribución de una función de una variable, discreta o continua, y usar los cuantiles para simular.

Podrás explicar qué son la función generadora de momentos y la función característica, qué las diferencia y para qué sirven. Y, sobre todo, podrás reconocer cuándo la esperanza es infinita o no existe, y qué hacer entonces: no usar promedios como si fueran fiables y recurrir a resúmenes más robustos.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con una pregunta simple: ¿cómo se traduce el azar a números? La respuesta, la variable aleatoria, se presenta en sus dos sabores, el discreto y el continuo, que ocupan las dos primeras clases.

Los números hay que describirlos. Para las discretas aparece la masa; para las continuas, la densidad; y para ambas, la acumulada. Con la descripción en la mano se pueden resumir: la esperanza da el centro, la varianza la dispersión, la covarianza la relación entre dos variables y los momentos la forma. Si ahora quisiéramos fabricar una variable nueva a partir de otra, las transformaciones nos darían su distribución. Con eso se cierra el núcleo conceptual.

La segunda fase vuelve sobre el mismo material con más profundidad. Se separa soporte y distribución, se aprende a leer acumuladas con saltos y se usan los cuantiles para pasar de probabilidades a valores. Las clases de esperanza de funciones, linealidad y Jensen describen cómo se comporta el promedio frente a las operaciones. La varianza de sumas muestra el límite de esa linealidad.

A partir de ahí el bloque da el salto a varias variables. La distribución conjunta contiene la información completa, y de ella salen las marginales y las condicionales. La clase de correlación frente a independencia ordena las ideas y las separa. El cambio de variables extiende las transformaciones a densidades, y las funciones generadora y característica empaquetan los momentos en una sola función. La covarianza de vectores resume en una matriz todas las relaciones de un conjunto de variables.

Y la última pareja de clases, esperanza infinita y momentos inexistentes, funciona como un espejo crítico. Obliga a releer el bloque entero con una pregunta: ¿en qué momento di por supuesto que esta suma o esta integral convergía? Esa pregunta no pertenece solo a este bloque; acompaña al resto del programa y especialmente a las distribuciones concretas de B19 y B20, y a todo lo que modele pérdidas, riesgos y colas.

## Debates abiertos y límites

La teoría de variables aleatorias está bien asentada, pero tiene zonas donde conviene saber que hay decisiones y matices, y no un dogma.

Un primer asunto es el nivel de rigor. Una definición plenamente rigurosa de variable aleatoria pasa por la teoría de la medida: la función debe ser medible, de modo que los sucesos del tipo «X menor o igual que x» tengan probabilidad. Este bloque trabaja con una versión intuitiva y deja ese refinamiento para quien quiera profundizar. Es una elección didáctica legítima, y conviene saber que existe.

Un segundo asunto es la lectura de la esperanza. Para algunos, es un promedio a largo plazo; para otros, el precio justo de un pago incierto. Ambas lecturas son útiles, y el caso de San Petersburgo muestra que la esperanza no siempre coincide con lo que una persona estaría dispuesta a pagar. Las discusiones sobre utilidad y aversión al riesgo nacen justo de ahí, y pertenecen a bloques posteriores.

Un tercer asunto es qué hacer con las colas pesadas en la práctica. Si los datos parecen venir de una distribución sin esperanza o sin varianza finita, no hay consenso universal sobre la mejor herramienta, y la elección entre medianas, cuantiles, recortes o modelos específicos depende del problema. Un cuarto asunto es la interpretación de la correlación: un coeficiente es un resumen lineal, y reducirlo a una cifra oculta casi siempre algo.

Cabe recordar también los límites propios de este documento. Los ejemplos de juegos, esperas o pagos son ejercicios ficticios, no consejos de apuesta, inversión o decisión financiera. La inteligencia artificial y la computación cuántica no predicen sorteos genuinamente aleatorios: una distribución describe lo que se espera a largo plazo, no el resultado de un sorteo concreto. Si en algún momento interviene una norma, una tasa o una cobertura concreta, depende de la jurisdicción, de la fecha y del texto vigente, y debe consultarse en su fuente primaria. Y por último, las simulaciones que aparecen aquí usan semilla fija: con otra semilla, las cifras cambiarán ligeramente, aunque seguirán cerca de los valores exactos.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes clases aunque el título te suene conocido. Las clases de la segunda fase dan por sabidas las de la primera, y las de varias variables dan por sabidas las de una sola. Una buena rutina por clase tiene cinco pasos.

Primero, lee la pregunta que responde la clase y trata de contestarla con tus palabras antes de leer nada más. Segundo, lee la explicación con lápiz y papel, dibujando una barra, una curva o una tabla cada vez que se mencione una distribución. Tercero, resuelve a mano los ejemplos antes de mirar la solución. Cuarto, comprueba con un programa pequeño y fíjate en las diferencias. Quinto, haz la autoevaluación y vuelve a la explicación solo para lo que fallaste.

Reparte el esfuerzo con sentido. Las diez primeras clases merecen más tiempo de comprensión: ahí se juega el resto. Las diecisiete siguientes merecen más tiempo de práctica y de contraejemplos. Cuando una clase se te resista, no insistas más de una sesión larga; avanza y regresa con la perspectiva que da la siguiente, porque muchas ideas se aclaran con el uso.

Un hábito muy rentable es el de las tres preguntas. Ante cualquier variable, pregúntate qué valores toma, cómo se reparte la probabilidad y cuál es su centro y su dispersión. Otro es el de dibujar siempre. Un tercero es el de buscar el contraejemplo: si una afirmación te parece obvia, intenta fabricar un caso pequeño donde falle, como el de X y su cuadrado.

Mantén un cuaderno de errores donde anotes cada fallo, su causa y la forma de detectarlo. Y practica un poco cada día en lugar de mucho el fin de semana: las ideas de este bloque se afianzan con repetición espaciada y con ejemplos variados. Cuando algo parezca demasiado abstracto, vuelve a los dos casos de referencia, el dado y la densidad lineal, y vuelve a calcularlo.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintisiete clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los siete ejemplos guiados de este documento y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Define una variable aleatoria sobre un experimento nuevo e identifica su soporte. Construye su masa o su densidad y su acumulada. Calcula su esperanza y su varianza. Obtén la distribución de una función de ella. Escribe una tabla conjunta de dos variables, calcula sus marginales, una condicional y su covarianza, y razona si son independientes. Y explica con un ejemplo concreto por qué un promedio puede no estabilizarse nunca. Si lo logras con calma y con comprobación, estás listo para pasar a [B19](../B19/README.md) y [B20](../B20/README.md).

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: ninguna de las veintisiete está desarrollada todavía, y ninguna se considerará completa sin una revisión humana independiente.

## Referencias

- Feller, W., *An Introduction to Probability Theory and Its Applications*, volumen I: obra clásica sobre probabilidad discreta, variables aleatorias y esperanza. Consulta en línea no verificada de la edición concreta.
- Ross, S. M., *A First Course in Probability*: manual introductorio con variables aleatorias discretas y continuas, esperanza, varianza y distribuciones conjuntas. Consulta en línea no verificada de la edición vigente.
- Blitzstein, J. y Hwang, J., *Introduction to Probability*: texto de nivel introductorio con un tratamiento claro de la esperanza, la linealidad y las distribuciones conjuntas. Consulta en línea no verificada de la edición vigente.
- Documentación oficial de Python sobre los módulos de fracciones, de números aleatorios y de funciones matemáticas, usados en los ejemplos: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B17 Probabilidad condicional](../B17/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B19 Distribuciones discretas →](../B19/README.md)**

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
