<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 22 — Muestreo

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 186 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-186-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B21 Estadística descriptiva](../B21/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B23 Inferencia frecuentista →](../B23/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 22 — Muestreo](../../assets/diagramas/bloques/B22.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Casi nunca podemos mirar todo. No podemos preguntar a todos los votantes de un país, ni medir cada pieza que sale de una fábrica, ni revisar cada transacción de un sistema. Lo que hacemos es mirar una parte y, a partir de ella, decir algo sobre el todo. Este bloque estudia cuándo ese salto de la parte al todo es razonable, cómo se organiza para que sea honesto y cuánta duda hay que dejar escrita junto a cada cifra.

La idea madre es muy simple. Hay un conjunto grande que nos interesa, la población. Elegimos una parte de él, la muestra. Calculamos algo con la muestra, por ejemplo un promedio o una proporción, y usamos ese número como estimación de lo que valdría en la población. Todo el bloque gira alrededor de tres preguntas. ¿Cómo se eligió la muestra? ¿Qué tan lejos puede estar la estimación de la verdad? ¿Qué pasa cuando la muestra no se parece a la población?

La primera pregunta se resuelve con el diseño. Aquí aparecen el muestreo aleatorio simple, los estratos, los conglomerados, el muestreo sistemático y el multietápico. Cada uno es una receta distinta para elegir unidades, y cada receta tiene ventajas, costes y una fórmula propia para medir su precisión. La segunda pregunta se resuelve con el error estándar, el tamaño muestral, el efecto de diseño y las técnicas de remuestreo como el bootstrap y el jackknife. La tercera es la más incómoda y la más importante: el sesgo de selección, la cobertura del marco, la no respuesta y los datos de conveniencia. Ahí ninguna fórmula nos salva, y solo ayuda el pensamiento cuidadoso.

Una frase resume el bloque: **el diseño de la muestra decide qué inferencias son válidas**. Si sabemos con qué probabilidad cada unidad podía entrar en la muestra, podemos corregir y cuantificar. Si no lo sabemos, hacemos suposiciones, y conviene decirlas en voz alta. Esa es la justificación del bloque dentro del programa: el diseño de muestra determina inferencia válida y riesgos de selección.

Este documento es una guía de estudio. Explica con calma lo que se estudia en las veinticuatro clases, cómo se conectan y qué se espera que domines al final. Puedes leerlo de corrido, como un pequeño libro, o volver a una sección cuando una clase se te atragante. Las cifras de los ejemplos se han calculado y comprobado con código. Los datos son sintéticos: inventados para enseñar, sin personas ni empresas reales detrás.

Una advertencia honesta sobre el estado del trabajo. El temario de las veinticuatro clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía del temario, no una colección de clases terminadas.

## Por qué está en ese lugar de la ruta

El bloque 22 tiene dos prerrequisitos: [B16](../B16/README.md), Probabilidad clásica, y [B21](../B21/README.md), Estadística descriptiva. Los dos son necesarios, y por razones distintas.

De la probabilidad clásica viene la idea de que el azar se puede gobernar. Si elegimos unidades con un mecanismo aleatorio conocido, cada muestra posible tiene una probabilidad, y eso permite hablar de «qué pasaría en promedio» y de «qué tan variable sería el resultado». Sin esa base, hablar de error estándar sería recitar una fórmula. Con ella, el error estándar es simplemente la desviación típica de un estimador a lo largo de todas las muestras que el diseño podría haber producido. Ese cambio de punto de vista, de mirar un dato a mirar la distribución de todos los datos posibles, es el salto conceptual central.

De la estadística descriptiva vienen los resúmenes que luego estimamos: media, mediana, proporción, varianza, desviación típica. También viene el hábito de mirar los datos antes de resumirlos. Un promedio de una muestra mal elegida es un promedio perfectamente calculado de la cosa equivocada, y solo quien sabe describir datos nota que algo no cuadra.

¿Por qué justo en este punto de la ruta? Porque el muestreo es la puerta de entrada a la inferencia. Los bloques siguientes, [B23](../B23/README.md) sobre inferencia frecuentista y [B24](../B24/README.md) sobre inferencia bayesiana, preguntan qué podemos concluir a partir de datos. Todas sus respuestas asumen, explícita o implícitamente, que los datos llegaron por un mecanismo razonable. Este bloque mira ese mecanismo de frente. Más adelante, [B25](../B25/README.md) sobre regresión y causalidad retomará la diferencia entre datos observacionales y experimentales, que aquí se plantea por primera vez. Y [B33](../B33/README.md), Simulación, usará una y otra vez la idea de generar muestras y mirar su variabilidad.

Hay otra razón, más práctica. En el resto del programa se leerán estudios, informes y encuestas ajenos. Quien ha estudiado muestreo sabe hacer las preguntas adecuadas: ¿quién quedó fuera del marco?, ¿con qué probabilidad entraba cada persona?, ¿cuántos no respondieron y en qué se diferencian?, ¿cuánto vale el margen de error y a qué diseño se refiere? Esas preguntas valen para cualquier cifra que llegue con una muestra detrás.

## Antes de empezar

Necesitas dos cosas. La primera es manejar con soltura lo que enseñan los bloques de probabilidad básica: eventos, probabilidad condicional, variable aleatoria, esperanza y varianza. La segunda es saber leer una tabla de datos y calcular media, varianza y desviación típica de una lista corta. Si dudas de alguna, repasa B16 y B21 antes de seguir.

Tres hábitos te servirán en cada página. El primero es preguntar siempre «¿cuál es la población?» antes de mirar el número. El segundo es preguntar «¿cómo llegó cada unidad a la muestra?». El tercero es acompañar cada estimación con una medida de su incertidumbre. Un número sin su margen de error es una anécdota con apariencia de ciencia.

Python aparece en el bloque como cuaderno de comprobación y de simulación. Los fragmentos son cortos. Usan `random` para elegir unidades al azar, `statistics` para medias y desviaciones, y poco más. No hace falta programar de antemano: se trata de leer el resultado y compararlo con lo que predice la fórmula. Una nota sobre notación. En el texto escribimos la coma decimal en español; en el código aparece el punto. Los símbolos se explican la primera vez que salen, y el glosario final los recoge con su equivalente en inglés.

Dos símbolos conviene tener a mano desde ya. La letra mayúscula N designa el tamaño de la población, es decir, cuántas unidades hay en total. La minúscula n designa el tamaño de la muestra. Casi todo el bloque trata de lo que ocurre cuando n es mucho menor que N, y de lo que cambia cuando deja de serlo.

Un último aviso de ánimo. El muestreo se presta a la memorización de fórmulas con nombres intimidantes. Aquí haremos lo contrario: primero la intuición, luego la definición, después un ejemplo con números y por fin el error típico. Si una fórmula no te convence, pregúntate qué intuición la sostiene. Casi siempre hay una frase sencilla escondida detrás.

## Mapa del bloque

El bloque tiene veinticuatro clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases: población, muestra, sesgo de selección, muestreo aleatorio, estratos, conglomerados, tamaño muestral, error estándar, bootstrap y encuestas. Construyen el vocabulario y las herramientas esenciales. La segunda fase, llamada profundización y transferencia, reúne catorce clases que afinan el diseño, corrigen la estimación y ponen a prueba los límites: marco y cobertura, probabilidades de inclusión, muestreo sistemático y multietápico, ponderadores, efecto de diseño, no respuesta, conveniencia, población finita, cálculo de precisión, bootstrap por bloques, jackknife, eventos raros y la diferencia entre datos observacionales y experimentales.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas significan «ayuda a entender a».

```mermaid
flowchart TD
  P[Población] --> M[Muestra]
  M --> S[Sesgo de selección]
  S --> A[Muestreo aleatorio]
  A --> ES[Estratos]
  A --> CO[Conglomerados]
  A --> SI[Sistemático]
  A --> PI[Probabilidades de inclusión]
  ES --> ME[Multietápico]
  CO --> ME
  PI --> PO[Ponderadores]
  A --> EE[Error estándar]
  EE --> TM[Tamaño muestral]
  EE --> BO[Bootstrap]
  BO --> BB[Bootstrap por bloques]
  BO --> JK[Jackknife]
  CO --> DE[Efecto de diseño]
  DE --> TM
  P --> MC[Marco y cobertura]
  MC --> NR[No respuesta]
  NR --> PO
  S --> CV[Conveniencia y límites]
  CV --> OE[Observacional frente a experimental]
```

La primera figura es un mapa de las veinticuatro clases en el orden en que se estudian. Cada fila se lee de izquierda a derecha. La fila superior, en ámbar, es el núcleo conceptual; las dos filas inferiores, en azul, son la profundización. Fíjate en que los identificadores de la primera fase avanzan de dos en dos (C01, C03, C05, hasta C19), mientras que los de la segunda avanzan de uno en uno (C21 a C34). Es una herencia de la numeración del programa y no indica dificultad: lo que manda es la secuencia de estudio.

![Mapa de las veinticuatro clases del bloque de muestreo en dos fases](../../assets/diagrams/B22/01-mapa-de-clases.svg)

La segunda figura es la que conviene tener en la cabeza todo el bloque. Dibuja el camino que recorre un dato, desde lo que queremos conocer hasta lo que realmente medimos. Empieza en la población objetivo, que es el universo sobre el que queremos hablar. Sigue con el marco muestral, la lista concreta desde la que se puede elegir. Después viene la muestra seleccionada, y por último los datos obtenidos, que son solo quienes respondieron o pudieron medirse.

![Cadena desde la población objetivo hasta la estimación, con los puntos donde entran los errores](../../assets/diagrams/B22/02-del-universo-a-la-estimacion.svg)

Cada flecha es un lugar donde algo puede salir mal. Entre la población y el marco puede haber error de cobertura: faltan personas que deberían estar, o sobran otras que no corresponden. Entre el marco y la muestra actúa el azar de la selección, que produce el error de muestreo y es el único error que sabemos medir con fórmulas. Entre la muestra y los datos aparece la no respuesta y el error de medición. La caja de abajo recuerda lo esencial: el azar del diseño se cuantifica, pero la cobertura y la no respuesta exigen supuestos. Por eso el bloque dedica tanto espacio a lo que ninguna fórmula arregla.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B22-C01 — Población](B22-C01.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C03 — Muestra](B22-C03.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C05 — Sesgo de selección](B22-C05.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C07 — Muestreo aleatorio](B22-C07.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C09 — Estratos](B22-C09.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C11 — Conglomerados](B22-C11.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C13 — Tamaño muestral](B22-C13.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C15 — Error estándar](B22-C15.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C17 — Bootstrap](B22-C17.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C19 — Encuestas](B22-C19.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C21 — Marco muestral y cobertura](B22-C21.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C22 — Probabilidades de inclusión](B22-C22.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C23 — Muestreo sistemático](B22-C23.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C24 — Muestreo multietápico](B22-C24.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C25 — Ponderadores y estimadores de encuesta](B22-C25.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C26 — Efecto de diseño](B22-C26.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C27 — No respuesta](B22-C27.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C28 — Muestreo por conveniencia y límites](B22-C28.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C29 — Corrección por población finita](B22-C29.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C30 — Cálculo de precisión y tamaño](B22-C30.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C31 — Bootstrap por bloques](B22-C31.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C32 — Jackknife](B22-C32.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C33 — Muestreo de eventos raros](B22-C33.md) | 📝 ficha (por desarrollar) | B16, B21 |
| [B22-C34 — Datos observacionales frente a experimentales](B22-C34.md) | 📝 ficha (por desarrollar) | B16, B21 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Todas siguen el mismo guion: la pregunta que responde, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Recuerda que las clases de este bloque son fichas por desarrollar: lo que sigue describe el temario, no clases ya redactadas.

### B22-C01 — Población

La pregunta es sobre qué queremos hablar exactamente. Parece obvia y es la que más se descuida. La población es el conjunto de unidades sobre el que queremos concluir algo. Una unidad puede ser una persona, un hogar, una empresa, una pieza, una transacción o un día. La idea central es que la población se define con precisión: quién, dónde y cuándo. «Los chilenos» no es una población bien definida; «las personas de 18 años o más que residían habitualmente en viviendas particulares de una ciudad en un mes concreto» sí lo es.

Un ejemplo breve: una cooperativa quiere saber cuánto tarda en llegar al trabajo la gente de un barrio. Si define la población como «quienes viven en el barrio», incluye a jubilados que no viajan. Si la define como «quienes trabajan fuera de casa», la pregunta cambia. Lo que más cuesta es aceptar que cambiar la población cambia la respuesta. Se conecta con Muestra, que es la parte que observamos, y con Marco y cobertura, donde la población definida en papel se encuentra con la lista real.

### B22-C03 — Muestra

La pregunta es qué parte observamos y qué le pedimos. Una muestra es un subconjunto de la población del que sí recogemos datos. La idea central es que la muestra existe para estimar, y por eso no vale cualquier subconjunto: vale uno cuyo parecido con la población podamos justificar. Aquí se distingue entre parámetro, el valor desconocido de la población, y estadístico o estimador, el valor calculado con la muestra.

Un ejemplo breve: de 2.000 piezas producidas hoy, se miden 100. El porcentaje defectuoso entre esas 100 es el estadístico; el porcentaje defectuoso entre las 2.000 es el parámetro. Si se repitiera la elección de las 100, el estadístico cambiaría de una vez a otra, y esa variación es la protagonista del bloque. Lo que más cuesta es entender que el estadístico es una variable aleatoria, no un número fijo. Conecta con Sesgo de selección y con Error estándar.

### B22-C05 — Sesgo de selección

La pregunta es qué ocurre cuando algunas unidades tienen más posibilidades de entrar que otras sin que lo sepamos. El sesgo de selección es una distorsión sistemática producida por la forma de elegir o de quedarse con los datos. La idea central es que el sesgo no se arregla con más datos: una muestra enorme y sesgada es una respuesta enorme y equivocada. El tamaño reduce el error aleatorio, pero no el sistemático.

Un ejemplo breve: una encuesta sobre hábitos de lectura se publica en la página de una librería. Responde quien ya lee mucho. El promedio de libros leídos al año saldrá alto, y subirá más cuantas más respuestas lleguen. Lo que más cuesta es detectar el sesgo cuando uno forma parte de él. Se conecta con Muestreo aleatorio, que es el antídoto de diseño, y con No respuesta y Conveniencia, donde el mismo problema reaparece con otros disfraces.

### B22-C07 — Muestreo aleatorio

La pregunta es cómo elegir para que el azar, y no nuestras preferencias, decida. En el muestreo aleatorio simple cada subconjunto del mismo tamaño tiene la misma probabilidad de ser la muestra. La idea central es que el azar controlado nos regala dos cosas: elimina el sesgo de selección del investigador y nos permite calcular cuánto puede variar la estimación. Aquí aparecen el muestreo con y sin reposición y la diferencia entre «elegir al azar» y «elegir sin criterio».

Un ejemplo breve: de una lista numerada de 800 clientes, se sortean 40 números distintos con un generador de números aleatorios. Quien elige «a ojo» a los 40 que le parecen representativos no hace muestreo aleatorio, aunque se sienta imparcial. Lo que más cuesta es aceptar que «al azar» es un procedimiento, no una sensación. Conecta con Probabilidades de inclusión y con todos los diseños posteriores, que son variaciones de esta receta básica.

### B22-C09 — Estratos

La pregunta es cómo aprovechar que la población tiene grupos internamente parecidos pero distintos entre sí. Un estrato es un grupo de unidades que dividimos antes de muestrear; luego se toma una muestra aleatoria dentro de cada estrato. La idea central es que, si las diferencias entre grupos son grandes y dentro de cada grupo son pequeñas, estratificar reduce el error sin aumentar la muestra. Es como medir la altura de una multitud midiendo por separado a niños y adultos.

Un ejemplo breve: en una fábrica con tres turnos de producción muy distintos, se toman 20 piezas de cada turno en proporción a su volumen. Así ningún turno queda sin representar por mala suerte. Lo que más cuesta es decidir cuántas unidades dar a cada estrato, con reparto proporcional o con otros criterios. Conecta con Error estándar, porque su fórmula cambia, y con Muestreo multietápico.

### B22-C11 — Conglomerados

La pregunta es qué hacer cuando es carísimo llegar a unidades sueltas pero fácil llegar a grupos enteros. Un conglomerado es un grupo natural de unidades, como un curso, una manzana o un hospital. Se eligen conglomerados al azar y se observan todos o algunos de sus miembros. La idea central es que se gana comodidad y se pierde precisión: los miembros de un mismo grupo se parecen entre sí, así que aportan menos información de la que parece.

Un ejemplo breve: para encuestar a escolares, se sortean 10 colegios y se mide a todo su alumnado de un curso, en lugar de sortear 300 niños repartidos por la ciudad. Es mucho más barato, pero 300 niños de 10 colegios valen menos que 300 niños elegidos uno a uno. Lo que más cuesta es entender esa pérdida. Conecta con Efecto de diseño, que la mide, y con Muestreo multietápico, que combina conglomerados con selección interna.

### B22-C13 — Tamaño muestral

La pregunta es cuántas unidades necesitamos. La respuesta nunca es «un porcentaje de la población». Depende de cuánta precisión queremos, de cuán variable es lo que medimos y de la confianza que exigimos. La idea central es que la precisión mejora con la raíz cuadrada del tamaño: para reducir el error a la mitad hay que cuadruplicar la muestra. Es una ley de rendimientos decrecientes.

Un ejemplo breve: para estimar una proporción con un margen de 3 puntos y un 95 % de confianza, en el caso más desfavorable hacen falta unas 1.068 unidades, y esa cifra casi no cambia entre un pueblo grande y un país entero. Lo que más cuesta es aceptar que el tamaño importa mucho más que la fracción muestreada. Conecta con Error estándar, de donde sale la fórmula, y con Cálculo de precisión y tamaño, que la afina.

### B22-C15 — Error estándar

La pregunta es cuánto se movería nuestra estimación si repitiéramos el muestreo. El error estándar es la desviación típica del estimador a lo largo de todas las muestras posibles. La idea central es que una sola muestra nos da un solo número, pero el diseño nos dice cómo se distribuirían todos los números posibles. Para una media, el error estándar es la desviación típica de la población dividida entre la raíz cuadrada de n.

Un ejemplo breve: con 10 mediciones cuya desviación típica es 4,72, el error estándar de la media es 4,72 entre la raíz de 10, es decir, 1,49. Lo que más cuesta es no confundirlo con la desviación típica de los datos: una describe a los individuos, la otra describe la fiabilidad del promedio. Conecta con Tamaño muestral, Bootstrap y con todo el bloque de inferencia que viene después.

### B22-C17 — Bootstrap

La pregunta es qué hacer cuando no tenemos una fórmula del error estándar. El bootstrap trata la muestra como si fuera la población y la remuestrea muchas veces con reposición. En cada remuestra se calcula el estadístico, y la dispersión de esos valores aproxima su error estándar. La idea central es sustituir la fórmula por la simulación, usando el ordenador para repetir el experimento que no podemos hacer en la vida real.

Un ejemplo breve: con 10 datos, se generan 10.000 remuestras de tamaño 10 y se calcula la media de cada una. La desviación típica de esas 10.000 medias da un valor muy próximo a la fórmula clásica, y sirve igual para estadísticos sin fórmula sencilla, como la mediana. Lo que más cuesta es entender por qué funciona y cuándo no, por ejemplo con muestras muy pequeñas. Conecta con Jackknife y con Bootstrap por bloques.

### B22-C19 — Encuestas

La pregunta es cómo se arma de punta a punta una encuesta de opinión o de hogares. Una encuesta es un procedimiento completo: definir población, construir el marco, diseñar la muestra, redactar el cuestionario, recoger respuestas, ponderar y reportar con su margen de error. La idea central es que cada paso añade una fuente de error posible y que el margen de error publicado solo cubre una de ellas, el azar del muestreo.

Un ejemplo breve: una encuesta telefónica reporta un margen de 3 puntos. Ese margen no incluye a quienes no tienen teléfono ni a quienes no contestaron ni a quienes entendieron mal una pregunta. Lo que más cuesta es leer un resultado con esa humildad. Esta clase integra todas las anteriores y conecta con Marco y cobertura, Ponderadores y No respuesta.

### B22-C21 — Marco muestral y cobertura

La pregunta es si la lista de donde sacamos la muestra coincide con la población que queremos. El marco muestral es esa lista, física o virtual: un padrón, un directorio, un mapa de manzanas. La cobertura mide cuánto de la población está realmente en el marco. La idea central es que si alguien no está en el marco, tiene probabilidad cero de ser elegido, y ninguna fórmula puede compensar a quien nunca pudo entrar.

Un ejemplo breve: un directorio telefónico de líneas fijas deja fuera a quienes solo tienen móvil. Si ese grupo piensa distinto, la estimación queda desplazada. También hay problemas inversos: duplicados, que aumentan la probabilidad de algunos, y unidades fuera de la población, que desperdician muestra. Lo que más cuesta es descubrir qué falta en el marco, porque lo que falta no se ve. Conecta con Población y con Probabilidades de inclusión.

### B22-C22 — Probabilidades de inclusión

La pregunta es con qué probabilidad cada unidad de la población podía quedar en la muestra. La probabilidad de inclusión de una unidad es la probabilidad de que aparezca en la muestra bajo el diseño usado. La idea central es que el muestreo con probabilidad conocida y no nula permite corregir cualquier desigualdad: una unidad con probabilidad baja «representa» a muchas otras y debe pesar más. Este es el corazón técnico del muestreo de encuestas.

Un ejemplo breve: en un muestreo aleatorio simple de 50 entre 1.000, cada unidad tiene probabilidad 50 sobre 1.000, es decir, 0,05. Si un grupo se muestrea con probabilidad 0,5 y otro con 0,1, esas cifras fijan el peso de cada observación. Lo que más cuesta es el cambio de mentalidad: lo importante no es la muestra obtenida sino el mecanismo que la generó. Conecta con Ponderadores y con todos los diseños.

### B22-C23 — Muestreo sistemático

La pregunta es cómo elegir con comodidad sin renunciar al azar. En el muestreo sistemático se elige un punto de arranque al azar y luego se toma cada k-ésima unidad de la lista. La idea central es que es un diseño sencillo de aplicar en el terreno y que reparte la muestra de manera uniforme sobre la lista. Funciona muy bien cuando la lista no tiene patrones ocultos.

Un ejemplo breve: de una lista de 1.000 expedientes, se quiere una muestra de 50; el salto es k igual a 1.000 dividido entre 50, es decir, 20. Se sortea un arranque entre 1 y 20, digamos el 7, y se toman el 7, el 27, el 47 y así hasta completar los 50. El riesgo es la periodicidad: si la lista tiene un ciclo de 20, por ejemplo un turno que se repite, la muestra puede quedar sesgada. Lo que más cuesta es detectar ese ciclo. Conecta con Muestreo aleatorio y con Estratos.

### B22-C24 — Muestreo multietápico

La pregunta es cómo combinar varios niveles de selección en un solo diseño. En un diseño multietápico se elige primero un tipo de unidad grande, por ejemplo comunas, luego unidades más pequeñas dentro de las elegidas, como manzanas, luego viviendas y, por fin, personas. La idea central es que cada etapa tiene su propia probabilidad, y la probabilidad final de una persona es el producto de las probabilidades de cada etapa.

Un ejemplo breve: si una comuna entra con probabilidad 0,2, una manzana dentro de ella con 0,1 y una vivienda dentro de la manzana con 0,25, la probabilidad final de esa vivienda es 0,2 por 0,1 por 0,25, igual a 0,005. Lo que más cuesta es llevar la cuenta correcta de las probabilidades. Es la forma real de casi todas las encuestas nacionales. Conecta con Conglomerados, Estratos y Ponderadores.

### B22-C25 — Ponderadores y estimadores de encuesta

La pregunta es cómo estimar bien cuando las unidades no tuvieron igual probabilidad de entrar. El ponderador de una unidad es, en la versión básica, el inverso de su probabilidad de inclusión: cuántas unidades de la población representa. El estimador de Horvitz y Thompson suma los valores multiplicados por sus ponderadores. La idea central es que ponderar restablece el equilibrio que el diseño rompió a propósito.

Un ejemplo breve: una unidad con probabilidad 0,1 pesa 10 y otra con probabilidad 0,5 pesa 2; la primera «habla» por diez unidades y la segunda por dos. Lo que más cuesta es aceptar que ponderar mal puede ser peor que no ponderar, y que los pesos muy desiguales encarecen la precisión. Conecta con Probabilidades de inclusión, No respuesta y Efecto de diseño.

### B22-C26 — Efecto de diseño

La pregunta es cuánto más cuesta, en precisión, un diseño complejo comparado con el aleatorio simple. El efecto de diseño es el cociente entre la varianza del estimador con el diseño real y la varianza que tendría con muestreo aleatorio simple del mismo tamaño. La idea central es que el tamaño efectivo de la muestra es el tamaño real dividido entre ese efecto. Un efecto de 2 equivale a haber perdido la mitad de la muestra.

Un ejemplo breve: con conglomerados de 20 personas y una correlación interna de 0,05, el efecto es 1 más 19 por 0,05, es decir, 1,95. Una muestra de 1.000 personas vale como 513 elegidas una a una. Lo que más cuesta es estimar la correlación interna. Conecta con Conglomerados, Tamaño muestral y Cálculo de precisión.

### B22-C27 — No respuesta

La pregunta es qué hacemos con quienes eligieron pero no respondieron. La no respuesta de unidad es no obtener nada de alguien seleccionado; la de ítem es omitir una pregunta. La idea central es que el problema no es tanto la falta de datos como que quien no responde suele diferir de quien sí: la ausencia tiene estructura. Por eso crece el riesgo de sesgo incluso con una muestra bien diseñada.

Un ejemplo breve: responde el 60 % de la muestra y entre ellos el porcentaje que aprueba algo es 70 %. Si entre quienes no responden fuera 40 %, el verdadero valor sería 58 %, y la cifra publicada sobreestimaría en 12 puntos. Lo que más cuesta es que nunca vemos a los no respondientes. Conecta con Sesgo de selección, Ponderadores y Encuestas.

### B22-C28 — Muestreo por conveniencia y límites

La pregunta es qué se puede y qué no se puede decir con datos que llegaron fáciles. El muestreo por conveniencia toma a quien está a mano: voluntarios, usuarios de una aplicación, clientes de una tienda. La idea central es que sin un mecanismo de selección conocido no hay probabilidad de inclusión, y sin ella las fórmulas del bloque pierden su respaldo. No son inútiles, pero describen la muestra, no la población.

Un ejemplo breve: una votación en redes sociales con miles de participantes no mide la opinión del país, mide la de quienes la vieron y quisieron votar. Lo que más cuesta es resistir el espejismo del número grande. Aun así hay usos legítimos, como explorar o probar un instrumento. Conecta con Sesgo de selección y con Datos observacionales frente a experimentales.

### B22-C29 — Corrección por población finita

La pregunta es qué cambia cuando la muestra es una parte apreciable de una población pequeña. La corrección por población finita multiplica la varianza por el factor uno menos n sobre N. La idea central es que, si ya miramos casi todo, hay poco que adivinar: con n igual a N el error desaparece. Si la fracción muestreada es pequeña, la corrección apenas importa.

Un ejemplo breve: con N igual a 200 y n igual a 50, el factor es 0,75 y el error estándar se multiplica por 0,87. Con N igual a 5.000 y n igual a 1.068, el factor de error baja a 0,89. Lo que más cuesta es recordar cuándo usarla y cuándo ignorarla. Conecta con Error estándar, Tamaño muestral y Cálculo de precisión.

### B22-C30 — Cálculo de precisión y tamaño

La pregunta es cómo pasar de «quiero este margen de error» a «necesito esta muestra», y a la inversa. La clase reúne las fórmulas para medias y proporciones, ajusta por población finita, por efecto de diseño y por no respuesta esperada. La idea central es que el tamaño es una decisión con costes: se compara lo que cuesta cada unidad con lo que cuesta equivocarse.

Un ejemplo breve: el tamaño base para un margen de 3 puntos y 95 % de confianza es 1.068. Si se espera un efecto de diseño de 1,95, hay que multiplicar por él y la muestra sube a unas 2.081. Si además responde solo el 60 %, hay que seleccionar más personas de las que se quiere entrevistar. Lo que más cuesta es no olvidar ninguno de los ajustes. Conecta con Tamaño muestral, Efecto de diseño y No respuesta.

### B22-C31 — Bootstrap por bloques

La pregunta es qué hacer con el bootstrap cuando los datos no son independientes. En una serie temporal, el valor de hoy se parece al de ayer. Remuestrear dato por dato destruye esa dependencia y subestima la incertidumbre. La idea central es remuestrear bloques de observaciones consecutivas para conservar la estructura local, y pegarlos después para armar una serie nueva.

Un ejemplo breve: con una serie de 12 meses y bloques de 3, se sortean 4 bloques con reposición y se reconstruye una serie de 12 puntos. Se repite muchas veces. Lo que más cuesta es elegir el largo del bloque: demasiado corto pierde la dependencia, demasiado largo deja pocos bloques distintos. Conecta con Bootstrap y con los procesos estocásticos de [B26](../B26/README.md).

### B22-C32 — Jackknife

La pregunta es cómo estimar el error y el sesgo de un estimador dejando fuera una unidad cada vez. El jackknife calcula el estadístico n veces, quitando cada vez una observación, y mide cuánto varían esos resultados. La idea central es que si quitar un dato cambia mucho el resultado, ese dato es muy influyente. Es el antecesor determinista del bootstrap.

Un ejemplo breve: para la media de 10 datos, el jackknife da exactamente el mismo error estándar que la fórmula clásica, 1,49, porque la media es un estadístico muy regular. Con la mediana el resultado puede fallar, y esa es una lección en sí misma. Lo que más cuesta es recordar el factor n menos 1 sobre n. Conecta con Bootstrap y con Error estándar.

### B22-C33 — Muestreo de eventos raros

La pregunta es qué hacer cuando lo que buscamos casi nunca ocurre. Si un evento tiene probabilidad de 0,2 % y tomamos 1.000 unidades, la probabilidad de no ver ninguno es cerca del 13 %. La idea central es que con eventos raros el muestreo simple desperdicia casi todo el esfuerzo. Se usan diseños que sobremuestrean donde el evento es más probable y corrigen después con ponderadores.

Un ejemplo breve: para tener una probabilidad alta de observar al menos un evento raro hace falta una muestra grande, de unas 1.500 unidades para llegar al 95 % en el caso anterior. Lo que más cuesta es calibrar el sobremuestreo sin sesgar. Conecta con Probabilidades de inclusión, Ponderadores y los riesgos extremos de [B30](../B30/README.md).

### B22-C34 — Datos observacionales frente a experimentales

La pregunta es cuándo una comparación permite hablar de causas. En un estudio observacional miramos lo que ocurre sin intervenir; en uno experimental asignamos los tratamientos al azar. La idea central es que el azar en la asignación equilibra, en promedio, todo lo demás, observado o no, y eso es lo que permite leer la diferencia como efecto. Sin asignación aleatoria, las diferencias pueden venir de quién eligió qué.

Un ejemplo breve: quienes usan una aplicación de estudio suelen ser más motivados. Comparar sus notas con las de quienes no la usan mezcla el efecto de la aplicación con el de la motivación. Lo que más cuesta es distinguir la selección de muestra de la asignación de tratamiento. Es un puente directo con [B25](../B25/README.md).

## Conceptos clave paso a paso

Antes de los ejemplos con números, conviene fijar las ideas que sostienen todo el bloque. Son pocas. Si las tienes claras, las fórmulas de cada clase serán variaciones de lo mismo.

### Parámetro, estimador y estimación

Un **parámetro** es un número de la población que no conocemos: el promedio de ingresos de todos los hogares, la proporción de piezas defectuosas del lote. Es un valor fijo, aunque desconocido. Un **estimador** es una receta para calcular un número a partir de la muestra, por ejemplo «suma los valores y divide entre n». La **estimación** es el número concreto que sale al aplicar la receta a los datos que tenemos.

Aquí aparece una distinción sutil y decisiva. El parámetro no es aleatorio; el estimador sí lo es, porque depende de qué muestra salió. Si repitiéramos la selección, obtendríamos otra estimación. La lista de todas las estimaciones posibles, con sus probabilidades, es la **distribución muestral**. Casi todo lo que se llama «precisión» en este bloque es una propiedad de esa distribución: dónde se centra y cuánto se dispersa.

### Sesgo y varianza: dos maneras de fallar

Piensa en lanzar dardos a una diana. Puedes fallar porque tus dardos caen todos juntos pero lejos del centro: eso es **sesgo**, un error sistemático. O puedes fallar porque caen dispersos alrededor del centro: eso es **varianza**, un error aleatorio. Un buen estimador tiene poco de ambos. Un estimador es **insesgado** si, en promedio sobre todas las muestras posibles, acierta el parámetro.

La analogía tiene un límite. En la diana vemos dónde está el centro; en una encuesta real no, porque el parámetro es desconocido. Por eso no podemos «ver» el sesgo en nuestros datos: hay que razonarlo a partir de cómo se eligió la muestra. Y aquí está la gran asimetría del bloque. La varianza se reduce con más datos. El sesgo, no. Una muestra diez veces mayor con el mismo defecto de selección apunta, con más seguridad, al lugar equivocado.

### La probabilidad de inclusión como idea central

Si hay que quedarse con una sola idea técnica del bloque, es esta. Cada unidad de la población tiene una probabilidad de entrar en la muestra, determinada por el diseño. Llamémosla π, la letra griega pi, aquí sin relación con el número 3,14. Si π es conocida y mayor que cero para todas las unidades, podemos construir estimadores sin sesgo ponderando cada observación por 1 dividido entre π.

La intuición es de representación. Una persona que tenía una probabilidad de 1 entre 10 de ser elegida «habla» por unas diez personas parecidas que no salieron. Una que tenía 1 entre 2 habla por dos. Al sumar los valores multiplicados por esos pesos, recuperamos, en promedio, el total de la población. El estimador que hace esto se llama de Horvitz y Thompson, por quienes lo propusieron. Si alguna unidad tiene π igual a cero, nada se puede corregir: esa parte de la población es invisible.

### El error estándar y la ley de la raíz cuadrada

Para una media muestral con muestreo aleatorio simple, el error estándar vale aproximadamente σ dividido entre la raíz cuadrada de n, donde σ es la desviación típica de la población. La raíz cuadrada tiene una consecuencia práctica que sorprende. Para reducir el error a la mitad no basta con duplicar la muestra: hay que cuadruplicarla. Para dividirlo entre diez, hay que multiplicar por cien.

Esto explica por qué las encuestas se estacionan alrededor de mil personas. Pasar de 1.000 a 4.000 entrevistas cuesta cuatro veces más y mejora el margen solo a la mitad. Más allá de cierto punto, el dinero adicional rinde muy poco, y es casi siempre mejor invertirlo en reducir sesgos, como mejorar la cobertura o conseguir más respuestas, que en agrandar la muestra.

### La corrección por población finita

La fórmula anterior supone una población enorme o un muestreo con reposición. Cuando muestreamos sin reposición una fracción grande de una población pequeña, hay menos incertidumbre. El factor 1 menos n sobre N, llamado **corrección por población finita**, multiplica la varianza. Si n es pequeña frente a N, el factor es casi 1 y se puede ignorar. Si n se acerca a N, el factor tiende a cero: si observas a todos, no hay error de muestreo.

Una intuición útil: lo que importa para la precisión es el tamaño absoluto de la muestra, no la fracción que representa. Por eso una muestra de 1.000 personas sirve igual para un país de diez millones que para uno de cien millones. La excepción es cuando la muestra es una fracción sensible de la población, y ahí entra el factor.

### Estratos y conglomerados: dos ideas opuestas

Estratos y conglomerados se confunden mucho porque ambos dividen la población en grupos. Pero hacen cosas opuestas. En la **estratificación** se muestrea dentro de todos los grupos. Funciona mejor cuando los grupos son homogéneos por dentro y distintos entre sí, y reduce el error. En el **muestreo por conglomerados** se sortean algunos grupos y se observa dentro de ellos. Funciona mejor cuando cada grupo es una miniatura de la población, y su gran virtud es el ahorro, aunque suele aumentar el error.

Una manera de recordarlo: los estratos se toman todos y se muestrea poco de cada uno; los conglomerados se toman a veces y se muestrea mucho de cada uno. Un truco de pensamiento es imaginar una biblioteca. Estratificar es leer unas páginas de cada estante. Conglomerar es elegir unos pocos estantes y leerlos enteros.

### Efecto de diseño y tamaño efectivo

Los diseños complejos no tienen la misma precisión que el aleatorio simple. El **efecto de diseño**, abreviado deff, mide la diferencia: es la razón entre la varianza real y la varianza que habría tenido un muestreo aleatorio simple del mismo tamaño. Para conglomerados de tamaño medio m, con correlación interna ρ (la letra griega rho), una aproximación conocida es deff igual a 1 más (m menos 1) por ρ. El **tamaño efectivo** es n dividido entre deff: cuántas unidades «independientes» valen realmente los datos.

Aquí hay un detalle que engaña. Un ρ pequeño parece inofensivo, pero se multiplica por m menos 1. Con conglomerados grandes, incluso una correlación de 0,05 duplica la varianza. De ahí la regla práctica: si el conglomerado es grande, conviene tomar pocas unidades por conglomerado y más conglomerados.

### Remuestreo: sustituir la fórmula por el cómputo

Hay estadísticos para los que no existe una fórmula sencilla de error: la mediana, un cociente, un coeficiente de correlación, un percentil. El bootstrap y el jackknife ofrecen una salida general. En el **bootstrap** se generan muchas muestras nuevas del mismo tamaño tomando datos de la muestra original con reposición. Se calcula el estadístico en cada una y se mira cuánto varía. En el **jackknife** se omite una observación cada vez y se mira cuánto cambia el resultado.

El supuesto escondido es que la muestra se parece a la población lo suficiente como para hacer de ella un modelo. Por eso el remuestreo mide bien el azar del muestreo pero no corrige los defectos de la muestra. Si la muestra salió sesgada, el bootstrap lo reproduce fielmente, y con mucha confianza.

### Observacional frente a experimental

Hasta aquí hablamos de describir una población. Cuando queremos comparar o atribuir causas, aparece otra pregunta: ¿cómo se asignaron los grupos? En un experimento, el investigador asigna al azar, y eso hace que los grupos sean comparables en promedio. En un estudio observacional, los grupos se forman solos, y las diferencias entre ellos pueden deberse a lo que sea. La asignación aleatoria es al experimento lo que la selección aleatoria es a la encuesta: la garantía de que no hay un criterio escondido que explique el resultado.

Conviene distinguir dos tipos de validez. La **validez externa** pregunta si lo observado vale para otra población; la ayuda el muestreo aleatorio. La **validez interna** pregunta si la diferencia entre grupos se debe al tratamiento; la ayuda la asignación aleatoria. Un estudio puede tener una y no la otra.

## Ejemplos guiados

Los números de estos ejemplos se calcularon con código antes de escribirse. Todos usan datos sintéticos. Sigue cada paso con lápiz y compara al final.

### Ejemplo 1: cuántas unidades hacen falta para una proporción

Queremos estimar una proporción con un margen de error de 0,03 y una confianza del 95 %. El valor crítico asociado al 95 % es z igual a 1,96. No sabemos nada de la proporción, así que tomamos p igual a 0,5, que es el caso en que p por (1 menos p) es máximo y, por tanto, el más exigente.

Paso 1: n₀ = z² · p · (1 − p) / e² = 1,96² · 0,5 · 0,5 / 0,03² = 0,9604 / 0,0009 = 1.067,1. Se redondea hacia arriba: **1.068**. Se redondea hacia arriba porque con 1.067 no se alcanzaría el margen pedido.

Paso 2: si la población es pequeña, N igual a 5.000, se corrige: n = n₀ / (1 + (n₀ − 1)/N) = 1.067,1 / 1,2132 = 879,6, es decir **880**. La corrección ahorra casi 190 entrevistas.

Paso 3: si el diseño real es por conglomerados con efecto de diseño 1,95, hay que multiplicar el tamaño base: 1.067,1 · 1,95 = 2.080,9, es decir **2.081**.

Paso 4: si se espera que responda solo el 60 %, se divide entre 0,6: 2.081 / 0,6 = 3.468,3, así que hay que seleccionar unas **3.469** unidades para tener 2.081 respuestas. Cada ajuste va en la misma dirección: pedir más.

```python
import math
z, p, e = 1.96, 0.5, 0.03
n0 = z*z*p*(1-p)/e**2
print(round(n0,1), math.ceil(n0))
print(math.ceil(n0/(1+(n0-1)/5000)))
print(math.ceil(n0*1.95), math.ceil(math.ceil(n0*1.95)/0.6))
```

Cómo comprobar la plausibilidad: con n igual a 1.068 y p igual a 0,5, el error estándar es la raíz de 0,25 entre 1.068, que da 0,0153. Multiplicado por 1,96 da 0,030, el margen pedido. Con otro margen, 0,05, el tamaño base baja a 385: relajar dos puntos el margen ahorra casi dos tercios de la muestra.

### Ejemplo 2: cuánto gana la estratificación

Sea una población sintética de 1.000 unidades en tres estratos: A con 600 unidades y media 19,9; B con 300 unidades y media 39,9; C con 100 unidades y media 119,2. Las medias entre estratos son muy distintas y dentro de cada estrato los valores varían poco: las desviaciones típicas son 6,0, 6,1 y 11,8. La media de toda la población es 35,821. Queremos estimarla con n igual a 50.

Con muestreo aleatorio simple, la varianza de la media es (1 − n/N) · S² / n, donde S² es la varianza de la población entera, aquí 899,96. Resulta (0,95 · 899,96) / 50 = 17,10, y el error estándar es **4,14**.

Con estratificación y reparto proporcional se toman 30, 15 y 5 unidades de A, B y C. La varianza de cada estrato aporta (Nh/N)² · (1 − nh/Nh) · Sh² / nh. Sumadas las tres, la varianza vale 0,899 y el error estándar baja a **0,95**. La varianza se reduce unas 19 veces.

¿Por qué tanta ganancia? Porque en el aleatorio simple la dispersión entre estratos, enorme por el estrato C, se cuela en el azar de la muestra: según cuántas unidades de C salgan, el promedio salta. Al fijar de antemano cuántas unidades vienen de cada estrato, esa fuente de variación desaparece. El ejemplo es extremo a propósito. En datos reales la ganancia suele ser más modesta, y si los estratos no difieren entre sí, es casi nula. Lo que sí es cierto casi siempre es que estratificar, bien hecho, no empeora.

### Ejemplo 3: bootstrap y jackknife sobre diez datos

Diez tiempos de espera en minutos, sintéticos: 12, 15, 9, 20, 14, 11, 18, 25, 13, 16. La media es 15,3 y la desviación típica muestral es 4,715. El error estándar clásico es 4,715 / √10 = **1,491**.

Bootstrap: con una semilla fija (2024) se generan 10.000 remuestras de tamaño 10 con reposición y se calcula la media de cada una. La desviación típica de esas 10.000 medias es **1,406**, un poco menor que la fórmula. Es normal: el bootstrap usa la desviación típica con divisor n en lugar de n menos 1, y por eso tiende a quedar algo por debajo con muestras chicas. Los percentiles 2,5 % y 97,5 % de las medias remuestreadas son 12,7 y 18,2: un intervalo aproximado del 95 %.

Jackknife: se calcula la media quitando cada dato, se promedian esas diez medias y se aplica la fórmula del error, con el factor (n − 1)/n. Resulta **1,491**, idéntico a la fórmula clásica, como se espera para la media.

```python
import random, statistics as st
d = [12,15,9,20,14,11,18,25,13,16]
random.seed(2024)
m = sorted(st.mean(random.choices(d, k=10)) for _ in range(10000))
print(st.mean(d), round(st.stdev(d)/10**0.5,3), round(st.stdev(m),3), m[249], m[9749])
```

La conclusión práctica: las tres respuestas, 1,49, 1,41 y 1,49, cuentan la misma historia. Con diez datos no esperes precisión milimétrica. Si tu intervalo bootstrap sale muy distinto de la fórmula, sospecha de la muestra pequeña o de datos con valores extremos.

### Ejemplo 4: ponderar por el inverso de la probabilidad

Una muestra de cuatro unidades procede de un diseño en que las unidades de un grupo tenían probabilidad de inclusión 0,1 y las de otro 0,5. Los valores observados son 40 y 60 para el primer grupo (π igual a 0,1) y 30 y 20 para el segundo (π igual a 0,5).

Cada unidad se pondera por 1/π. En el primer grupo el peso es 10; en el segundo es 2. El estimador del total de Horvitz y Thompson es 40 · 10 + 60 · 10 + 30 · 2 + 20 · 2 = 400 + 600 + 60 + 40 = **1.100**. La suma de los pesos es 10 + 10 + 2 + 2 = 24: la muestra representa a 24 unidades de la población. La media estimada es 1.100 / 24 = **45,83**.

Compáralo con la media sin ponderar: (40 + 60 + 30 + 20)/4 = 37,5. La diferencia, más de ocho unidades, proviene de que el grupo con valores altos estaba subrepresentado en la muestra y la media simple lo ignoraba. Este ejemplo enseña dos cosas. Una, que ponderar corrige un desequilibrio que el diseño introdujo a propósito. Dos, que con pesos tan desiguales una sola observación puede mover mucho el resultado, y eso cuesta precisión.

### Ejemplo 5: lo que cuesta agrupar

Un estudio entrevista a 1.000 personas en conglomerados de 20, con correlación interna de 0,05 en la variable de interés. El efecto de diseño es 1 + (20 − 1) · 0,05 = **1,95**. El tamaño efectivo es 1.000 / 1,95 = **513**: la precisión de esas 1.000 entrevistas equivale a la de 513 elegidas una a una.

En términos de error estándar, el factor es √1,95 = 1,40. Para una proporción con n igual a 1.068 el error estándar aleatorio simple era 0,0153; con el diseño de conglomerados sube a **0,0214**. El margen del 95 % pasa de 3,0 a 4,2 puntos. Para recuperar los 3 puntos hay que llegar a 2.081 entrevistas, como vimos en el primer ejemplo.

Si en cambio los conglomerados fueran de 5 personas, el efecto sería 1 + 4 · 0,05 = 1,2: casi sin pérdida. La lección es la que ya vimos: con la misma cantidad de entrevistas, más conglomerados pequeños son mejores que pocos grandes, aunque salgan más caros de recorrer.

### Ejemplo 6: el costo escondido de la no respuesta

Se seleccionan 1.000 personas y responde el 60 %. Entre las que responden, el 70 % está de acuerdo con una afirmación. Es una cifra tentadora. Pero no sabemos qué piensa el 40 % restante.

Supongamos, solo como ejercicio, que entre quienes no responden el acuerdo fuera 40 %. La proporción verdadera sería 0,6 · 0,70 + 0,4 · 0,40 = 0,42 + 0,16 = **0,58**. La estimación con los respondientes (0,70) se pasaría en **12 puntos**. Fíjate en que ese error es cuatro veces mayor que el margen de 3 puntos que la encuesta habría publicado.

Con una muestra de 3.000 y la misma tasa de respuesta, el sesgo seguiría siendo de 12 puntos. Por eso la no respuesta no se arregla con más entrevistas, sino con seguimiento de los ausentes, comparaciones con datos externos y ajustes de ponderación explicados. El 40 % del supuesto es inventado para ilustrar: en un caso real hay que estudiar los datos disponibles, y si no existen, decirlo.

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten. Reconocerlos de antemano es la mejor vacuna.

El primero es creer que **una muestra grande siempre es una buena muestra**. El tamaño reduce el error aleatorio, no el sistemático. Una muestra enorme y mal seleccionada es un error muy conocido en la historia de las encuestas; para casos concretos, consulta fuentes primarias.

El segundo es **confundir «al azar» con «sin criterio»**. Preguntar a quien pasa por la calle no es azar, es conveniencia. El azar es un mecanismo que se puede describir y repetir, y cuyas probabilidades se pueden calcular.

El tercero es **pensar que la muestra debe ser un porcentaje de la población**. Importa el tamaño absoluto y no la fracción, salvo cuando la fracción es grande. Pedir «el 10 % de cada lugar» es una regla de reparto, no una regla de precisión.

El cuarto es **confundir desviación típica con error estándar**. La primera describe qué tan distintos son los individuos entre sí. El segundo describe qué tan estable es el promedio. Con n grande, el segundo es mucho menor que la primera.

El quinto es **olvidar que el margen de error solo recoge el azar del muestreo**. No incluye cobertura, no respuesta, mala redacción ni errores de medición. Un margen de 3 puntos publicado junto a una cobertura mala promete una exactitud que no existe.

El sexto es **confundir estratos con conglomerados**. Se estratifica para ganar precisión y se conglomera para ahorrar costes. Tratar un diseño por conglomerados como si fuera aleatorio simple subestima el error.

El séptimo es **ignorar el efecto de diseño**. Calcular el error estándar con la fórmula del aleatorio simple en una encuesta compleja da intervalos demasiado estrechos y una confianza que no se tiene.

El octavo es **ponderar sin entender los pesos**. Pesos muy desiguales hacen que unas pocas respuestas dominen el resultado. A veces hay que recortarlos, y al hacerlo se acepta un poco de sesgo a cambio de menos varianza.

El noveno es **creer que el bootstrap crea información**. Solo reutiliza la que hay. Con muestras muy pequeñas o con datos que dependen unos de otros, puede mentir. Para series temporales se necesitan bloques, no remuestreo dato a dato.

El décimo es **suponer que muchos datos observacionales equivalen a un experimento**. Un millón de registros de usuarios no sustituye a un grupo de control elegido al azar. Y el undécimo, más general: **tomar un resultado de una muestra de conveniencia como si hablara de toda la población**. Lo que se aprende de él vale para quienes participaron, y para nadie más sin argumentos adicionales.

## Glosario bilingüe

- **Población / population**: conjunto de todas las unidades sobre las que se quiere concluir.
- **Unidad / unit**: elemento individual de la población, como una persona, un hogar o una pieza.
- **Muestra / sample**: subconjunto de la población del que se recogen datos.
- **Parámetro / parameter**: valor desconocido y fijo de la población, como una media o una proporción.
- **Estimador / estimator**: regla que calcula un número a partir de la muestra.
- **Estimación / estimate**: valor concreto que toma el estimador con los datos disponibles.
- **Distribución muestral / sampling distribution**: distribución de un estimador a lo largo de todas las muestras posibles.
- **Sesgo / bias**: diferencia sistemática entre el centro del estimador y el parámetro.
- **Sesgo de selección / selection bias**: distorsión producida por la manera de elegir o conservar unidades.
- **Marco muestral / sampling frame**: lista desde la cual se elige la muestra.
- **Cobertura / coverage**: grado en que el marco incluye a la población objetivo.
- **Muestreo aleatorio simple / simple random sampling**: diseño en que toda muestra del mismo tamaño es igualmente probable.
- **Estrato / stratum**: grupo en que se divide la población antes de muestrear.
- **Conglomerado / cluster**: grupo natural de unidades que se selecciona como un todo.
- **Muestreo sistemático / systematic sampling**: elección de cada k-ésima unidad tras un arranque aleatorio.
- **Muestreo multietápico / multistage sampling**: selección en varios niveles sucesivos.
- **Probabilidad de inclusión / inclusion probability**: probabilidad de que una unidad entre en la muestra.
- **Ponderador / weight**: factor, en la versión básica 1/π, con que cada observación cuenta en la estimación.
- **Estimador de Horvitz y Thompson / Horvitz–Thompson estimator**: suma ponderada por el inverso de la probabilidad de inclusión.
- **Error estándar / standard error**: desviación típica de un estimador.
- **Margen de error / margin of error**: semiancho de un intervalo de confianza, cerca de 1,96 errores estándar al 95 %.
- **Efecto de diseño / design effect**: razón entre la varianza del diseño real y la del aleatorio simple.
- **Tamaño efectivo / effective sample size**: tamaño de una muestra aleatoria simple con igual precisión.
- **Corrección por población finita / finite population correction**: factor 1 − n/N sobre la varianza.
- **No respuesta / nonresponse**: ausencia de datos de unidades seleccionadas.
- **Bootstrap / bootstrap**: remuestreo con reposición de la muestra para aproximar la variabilidad del estimador.
- **Bootstrap por bloques / block bootstrap**: remuestreo de tramos consecutivos para datos dependientes.
- **Jackknife / jackknife**: estimación del error omitiendo una observación cada vez.
- **Muestreo por conveniencia / convenience sampling**: selección de las unidades más accesibles.
- **Estudio observacional / observational study**: estudio sin asignación de tratamientos por el investigador.
- **Estudio experimental / experimental study**: estudio con asignación controlada, idealmente aleatoria.

## Al terminar podrás

- Definir con precisión una población y explicar cómo cambia la respuesta si se cambia su definición.
- Distinguir parámetro, estimador y estimación, y explicar por qué el estimador es una variable aleatoria.
- Reconocer, en una situación descrita, el tipo de sesgo de selección que está en juego y proponer una forma de reducirlo.
- Describir cuándo conviene el muestreo aleatorio simple, el estratificado, el de conglomerados, el sistemático y el multietápico, y qué se gana y se pierde con cada uno.
- Calcular la probabilidad de inclusión de una unidad en un diseño sencillo y construir ponderadores a partir de ella.
- Calcular el error estándar de una media y de una proporción, y explicar la ley de la raíz cuadrada.
- Hallar el tamaño de muestra para un margen de error dado, con los ajustes por población finita, efecto de diseño y no respuesta.
- Aproximar el error de un estadístico con bootstrap y jackknife, y explicar cuándo conviene el bootstrap por bloques.
- Interpretar un margen de error publicado con una lectura crítica de lo que incluye y lo que deja fuera.
- Explicar por qué los datos de conveniencia y los observacionales limitan las conclusiones, y qué aporta la asignación aleatoria.

## El hilo entre las clases

Las veinticuatro clases cuentan una historia con tres actos. El primer acto, de Población a Muestreo aleatorio, responde a la pregunta «¿cómo se mira una parte sin engañarse?». Aprendes que hace falta definir bien el todo, que la parte debe elegirse con un mecanismo conocido y que, de lo contrario, el sesgo contamina todo lo que venga después.

El segundo acto, de Estratos a Encuestas, responde a «¿cómo se mira una parte de manera eficiente?». Los estratos aumentan la precisión, los conglomerados abaratan, el tamaño y el error estándar dicen cuánto es suficiente y el bootstrap permite medir lo que las fórmulas no alcanzan. La clase de Encuestas junta todas esas piezas en un procedimiento completo.

El tercer acto, de Marco y cobertura a Datos observacionales frente a experimentales, responde a «¿qué pasa cuando el mundo real no coopera?». La lista está incompleta, la gente no contesta, los diseños son complejos, los datos son dependientes, el evento es raro o simplemente la muestra llegó por conveniencia. Cada clase de esta fase toma una idea del núcleo y la tensiona: las probabilidades de inclusión sostienen los ponderadores; el efecto de diseño es el precio de los conglomerados; la corrección finita afina el error estándar; el bootstrap por bloques adapta el remuestreo a la dependencia.

Un hilo más corto conecta todo: **sin probabilidad de selección conocida no hay inferencia sin supuestos**. Cuando la tienes, los ponderadores y los errores se calculan. Cuando no, quedan los supuestos, y la honestidad consiste en escribirlos. Mirado así, el bloque no es una colección de recetas sino una sola pregunta aplicada veinticuatro veces: ¿qué sabemos del camino que recorrieron estos datos hasta llegar a mi mesa?

## Debates abiertos y límites

El muestreo moderno vive en un terreno donde la teoría y la práctica chocan con frecuencia. Estos son los debates que merece la pena conocer, sin pretender resolverlos.

El primero es **qué hacer con la no respuesta creciente**. En muchos países y modos de encuesta, la proporción de personas que responde ha ido cayendo. Cuánto ha bajado, y en qué lugares, debe consultarse en fuentes específicas, que aquí no se citan por no poder verificarlas. Lo que sí es claro es la pregunta de fondo: ¿basta con ponderar, o hace falta cambiar la forma de preguntar? Hay posturas distintas y la discusión sigue abierta.

El segundo es **el papel de las muestras no probabilísticas**. Las encuestas en línea con paneles de voluntarios son baratas y rápidas. Algunos defienden que, con modelos y calibración adecuados, pueden ser útiles; otros señalan que sin probabilidades de inclusión conocidas toda la inferencia descansa en supuestos difíciles de verificar. Es un debate legítimo, y la postura prudente es exigir que cada estudio diga qué supone.

El tercero es **diseño frente a modelo**. Hay dos grandes tradiciones. La basada en el diseño toma la aleatoriedad de la selección como fuente de la inferencia. La basada en modelos supone una estructura probabilística para los valores de la población. Cada una tiene fortalezas, y en la práctica se combinan. Si quieres profundizar, consulta los textos clásicos de muestreo, sin olvidar que aquí no se dan citas precisas de cada postura.

El cuarto es **los datos masivos y su ilusión de representatividad**. Tener millones de registros no garantiza tener a la población: puede significar tener muchas veces a los mismos y ninguna a otros. El tamaño no sustituye al mecanismo de selección.

Los límites del bloque conviene decirlos con claridad. No se estudian aquí los modelos para áreas pequeñas ni los métodos bayesianos de encuestas, que son temas posteriores. Tampoco se enseña a calibrar con datos auxiliares de manera avanzada. Y, como en todo el programa, el muestreo no sirve para predecir sorteos genuinamente aleatorios: una lotería honesta no tiene patrón que una muestra pueda descubrir, ni la inteligencia artificial ni la computación cuántica cambian eso. Todos los datos de este bloque son sintéticos, y nada de lo escrito es consejo de apuesta, financiero ni jurídico.

## Cómo estudiar el bloque

Sigue la secuencia de la tabla de clases. Empieza por el núcleo conceptual y no pases a la profundización hasta que el vocabulario te resulte natural. Un buen ritmo es una clase por sesión, con un repaso breve de la anterior al empezar.

Para cada clase, primero lee la ficha de esta guía y escribe con tus palabras la pregunta que responde. Luego resuelve a mano un ejemplo con números pequeños. Después, y solo después, mira la fórmula y pregúntate qué intuición contiene. Por último, comprueba el resultado con una pequeña simulación.

La simulación es una gran aliada en este bloque. Un ejercicio muy formativo es crear una población sintética de unos cientos de números, sacar mil muestras con un diseño y mirar cómo se distribuyen los estimadores. Verás con tus ojos el sesgo, la varianza, el efecto de la estratificación y de los conglomerados. Repite con una selección «de conveniencia», por ejemplo tomando los valores más grandes con más probabilidad, y observa cómo la estimación se desplaza y no se arregla con n mayor.

Otro hábito útil: cuando leas una encuesta o un estudio, rellena mentalmente la cadena de la segunda figura. ¿Cuál es la población? ¿Cuál es el marco? ¿Cómo se eligió? ¿Cuántos respondieron? ¿Qué margen declaran y qué cubre? Con un poco de práctica, hacerlo lleva un minuto y cambia mucho cómo lees las noticias.

Dos consejos finales. Uno: estudia en voz alta, explicando el diseño a alguien imaginario. Si no puedes explicar por qué se pondera, no lo has entendido. Dos: haz la autoevaluación del bloque sin mirar las respuestas y revísala al terminar. Las respuestas explicadas están ahí para que aprendas del error, no para que lo verifiques con prisa.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veinticuatro clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento, justificando cada paso.

Como prueba final, intenta lo siguiente sin mirar. Define una población y un marco para un caso inventado y señala dónde podría fallar la cobertura. Calcula el tamaño de muestra para un margen de error dado y ajústalo por población finita y por efecto de diseño. Explica qué diseño usarías entre estratos y conglomerados para un caso concreto, y por qué. Calcula un total con ponderadores a partir de probabilidades de inclusión. Aproxima un error estándar con bootstrap. Y explica por qué un margen de error de 3 puntos no protege frente a una no respuesta del 40 %.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las clases de B22 son fichas por desarrollar, y ninguna clase del programa se considera completa sin una revisión humana independiente.

## Referencias

- Cochran, W. G., *Sampling Techniques*: manual clásico de muestreo con estratos, conglomerados, estimadores y tamaños de muestra. Consulta en línea no verificada de la edición concreta.
- Lohr, S. L., *Sampling: Design and Analysis*: texto moderno sobre diseño y análisis de muestras complejas y encuestas. Consulta en línea no verificada de la edición concreta.
- Horvitz, D. G. y Thompson, D. J., artículo de 1952 sobre la estimación con probabilidades de selección desiguales, origen del estimador que lleva sus nombres. Consulta en línea no verificada de los datos de publicación.
- Efron, B., artículo de 1979 que presenta el bootstrap; y Efron, B. y Tibshirani, R., *An Introduction to the Bootstrap*. Consulta en línea no verificada de las ediciones.
- Kish, L., *Survey Sampling*: obra clásica en la que se discute, entre otros temas, el efecto de diseño. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos `random` y `statistics`. Consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B21 Estadística descriptiva](../B21/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B23 Inferencia frecuentista →](../B23/README.md)**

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
