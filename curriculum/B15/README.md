<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 15 — Pruebas combinatorias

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

**[← B14 Condensación combinatoria](../B14/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B16 Probabilidad clásica →](../B16/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 15 — Pruebas combinatorias](../../assets/diagramas/bloques/B15.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Cuando un programa tiene muchas opciones, probarlo todo es imposible. Piensa en una aplicación que se puede abrir en tres sistemas operativos, con tres navegadores y tres tipos de conexión. Son 27 formas distintas de usarla. Con tres opciones más, ya son 81. Con diez opciones de tres valores cada una, son 59.049. Cada opción nueva multiplica el total. A este crecimiento se le llama explosión combinatoria.

Este bloque enseña a probar bien sin probarlo todo. La pregunta central es esta: ¿qué subconjunto pequeño de casos de prueba nos da la mayor confianza posible? La respuesta usa la matemática del bloque anterior, la cobertura combinatoria. Allí aprendiste que un conjunto de filas puede «cubrir» todas las parejas, o todos los tríos, de valores de unas columnas. Aquí esa idea se convierte en una herramienta de ingeniería: cada fila es un caso de prueba, cada columna es un factor de configuración y cada valor es un nivel.

La intuición viene de la experiencia. Cuando un programa falla por la configuración, casi nunca falla porque se juntaron diez opciones raras a la vez. Suele fallar porque dos de ellas chocan, o a veces tres. Si eso es cierto, basta con asegurarse de que cada pareja de opciones, y quizá cada trío, se haya probado junta al menos una vez. Esa es la idea del pairwise y, más en general, de las pruebas t-way. Veremos qué hay de verdad en ella, qué evidencia la respalda y dónde deja de valer.

El bloque tiene dos mitades. La primera, de diez clases, construye las herramientas: arreglos de cobertura, pairwise, interacciones t-way, restricciones, particiones de equivalencia, casos límite, medición de la cobertura, regresión, fallos múltiples y métricas de calidad. La segunda, de catorce clases, las amplía y las conecta con la práctica: cómo se modela el sistema, qué pasa con factores de tamaños distintos, cómo se generan los casos de forma incremental, cómo se mezclan con pruebas basadas en propiedades y con mutación de software, y cuánto cuesta todo esto en una integración continua real.

Dos aclaraciones sobre el enfoque. Primero, esto es matemática aplicada a la verificación de software, no una receta para apostar. Los ejemplos hablan de configuraciones, formularios y servicios, y los datos son inventados. Segundo, las pruebas nunca demuestran que un programa esté libre de errores. Solo reducen la incertidumbre. Este bloque se mueve en el mundo de la incertidumbre medida: queremos saber cuánta confianza compra cada caso de prueba.

Una advertencia sobre el estado del trabajo. El temario de las 24 clases está revisado, pero ninguna de ellas está desarrollada todavía. Son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento es una guía de estudio del bloque: explica qué se estudia y cómo se conecta, pero no sustituye a las clases ni debe leerse como si estuvieran terminadas y revisadas por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

B15 depende de [B13](../B13/README.md), el bloque de cobertura combinatoria. Allí se estudia, en abstracto, qué significa que un conjunto de filas cubra todas las combinaciones de valores de t columnas. B15 toma esa definición y la usa para decidir qué probar. La justificación del bloque en el programa lo dice en una frase: transferir la matemática de cobertura a pruebas de software y configuraciones reales.

La palabra importante es «transferir». En B13 las columnas eran símbolos y las filas eran palabras. En B15 las columnas son parámetros de un sistema y las filas son pruebas que alguien tiene que ejecutar, pagar y mantener. Eso cambia las preguntas. Ya no basta con saber que existe un arreglo con pocas filas. Hay que preguntarse qué ocurre cuando ciertas combinaciones son imposibles, cuando los factores tienen distinto número de niveles, cuando el programa cambia cada semana y los casos viejos hay que revisarlos, o cuando una prueba tarda diez minutos en una máquina que cobra por minuto.

Hay otra razón de orden. Más adelante, el programa estudia probabilidad clásica, muestreo, estimación y simulación. Las pruebas combinatorias son un buen puente hacia ellas, porque son un caso donde lo determinista y lo aleatorio compiten de forma muy clara. Un arreglo de cobertura garantiza algo sin azar: cada pareja aparece. Una selección aleatoria de casos solo lo garantiza con cierta probabilidad. Comparar las dos cosas con números, como haremos en un ejemplo guiado, prepara la cabeza para el razonamiento estadístico sin necesidad de fórmulas pesadas.

Por último, B15 es un bloque de oficio. Entrena hábitos que sirven en cualquier proyecto técnico: modelar antes de probar, medir lo que se cubre, reportar un fallo de manera que otra persona lo reproduzca y decir con honestidad qué no se ha probado. Esos hábitos tienen valor aunque nunca generes un arreglo de cobertura a mano.

## Antes de empezar

Necesitas tres cosas de bloques anteriores. De conteo básico y avanzado, saber calcular cuántas combinaciones hay: multiplicar el número de niveles de cada factor, y contar parejas con la fórmula de combinaciones. De cobertura combinatoria (B13), la idea de arreglo que cubre todas las t-tuplas de valores. Y de lógica, saber leer una condición del tipo «si A entonces no B», porque las restricciones de configuración se escriben así.

No hace falta programar bien. Los fragmentos de Python del bloque son cortos. Usan el módulo `itertools` para recorrer combinaciones y un poco de aritmética. Si no los entiendes, léelos como pseudocódigo y compara el resultado con el que obtuviste a mano. Los números de los ejemplos guiados se obtuvieron ejecutando ese código, y así debes tratar los tuyos: calcula primero y comprueba después.

Conviene fijar el vocabulario desde ya, porque lo usaremos todo el bloque. Un **factor** es una opción o parámetro que puede variar, como el navegador. Un **nivel** es uno de los valores que puede tomar ese factor, como Firefox. Una **configuración** o **caso de prueba** es una elección de un nivel para cada factor. Un **arreglo de cobertura** es una tabla cuyas filas son casos de prueba y cuyas columnas son factores. Decimos que tiene **fuerza t** si, para cualquier grupo de t columnas, cada combinación posible de niveles aparece en alguna fila. Con t igual a 2 hablamos de cobertura de pares, o pairwise. Cada término se retoma en el glosario del final, con su equivalente en inglés, porque casi toda la bibliografía está en ese idioma.

Una nota de actitud. Este bloque tiene fama de «técnico», y es verdad que tiene tablas y conteos. Pero la mayor parte es razonar con cuidado sobre qué evidencia da una prueba. Si te pierdes en un conteo, vuelve a la pregunta de fondo: ¿qué falla podría esconderse aquí y cómo lo vería esta prueba?

## Mapa del bloque

El bloque tiene 24 clases en dos fases. La primera, de núcleo conceptual, tiene diez clases. La segunda, de profundización y transferencia, tiene catorce. El diagrama siguiente muestra cómo se apoyan los temas entre sí. Una flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  FN[Factores y niveles] --> CA[Covering arrays]
  CA --> PW[Pairwise]
  PW --> TW[Interacciones t-way]
  FN --> PE[Particiones de equivalencia]
  PE --> CL[Casos límite]
  FN --> RE[Restricciones]
  RE --> RL[Restricciones lógicas]
  TW --> CM[Cobertura medible]
  CM --> MQ[Métricas de calidad]
  TW --> FM[Fallos múltiples]
  CA --> MX[Arrays mixtos]
  TW --> FV[Fuerza variable]
  CA --> GI[Generación incremental]
  GI --> RG[Regresión]
  CL --> NI[Casos negativos]
  PE --> PP[Pruebas por propiedades]
  MQ --> MU[Mutación]
  CM --> RT[Requisitos y trazabilidad]
  PW --> DE[Diseño de experimentos]
  FM --> RD[Reporte de defectos]
  RG --> CI[Costes de CI]
  CM --> NA[Auditoría NIST ACTS]
```

La primera figura es un mapa de las 24 clases en el orden de estudio. La fila de arriba, en ámbar, es el núcleo conceptual. Las filas de abajo, en azul, son la profundización. La flecha punteada indica el paso de una fase a la otra. Fíjate en que las clases del núcleo llevan identificadores impares (C01, C03 y así hasta C19), mientras que las de profundización van de C21 a C34, con algunos saltos. Es una herencia de la numeración del programa. No indica dificultad: manda la secuencia que muestra el mapa y la tabla de clases.

![Mapa de las 24 clases del bloque en dos fases](../../assets/diagrams/B15/01-mapa-de-clases.svg)

La segunda figura resume la idea más importante de todo el bloque en un solo dibujo. Muestra nueve pruebas para tres factores de tres niveles cada uno. A la izquierda está la tabla de pruebas. A la derecha hay tres cuadrículas de tres por tres, una por cada pareja de factores. En cada cuadrícula, cada celda lleva el número de la prueba que cubre esa pareja de niveles. Ninguna celda queda vacía. Eso es lo que significa cobertura de pares: con 9 pruebas en lugar de 27 combinaciones completas, todos los pares de niveles aparecen alguna vez.

![Nueve pruebas que cubren los 27 pares de tres factores](../../assets/diagrams/B15/02-nueve-pruebas-cubren-27-pares.svg)

Observa también lo que el dibujo no muestra. Hay 27 tríos posibles de niveles y las nueve pruebas solo cubren nueve de ellos. Si un fallo necesitara los tres factores a la vez, este conjunto podría no verlo. Esa tensión entre pocas pruebas y mucha cobertura recorre todo el bloque.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B15-C01 — Covering arrays](B15-C01.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C03 — Pairwise](B15-C03.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C05 — Interacciones t-way](B15-C05.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C07 — Restricciones](B15-C07.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C09 — Particiones de equivalencia](B15-C09.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C11 — Casos límite](B15-C11.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C13 — Cobertura medible](B15-C13.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C15 — Regresión](B15-C15.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C17 — Fallos múltiples](B15-C17.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C19 — Métricas de calidad](B15-C19.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C21 — Modelo de factores y niveles](B15-C21.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C22 — Cobertura de pares frente a cobertura exhaustiva](B15-C22.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C23 — Covering arrays mixtos](B15-C23.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C24 — Restricciones lógicas de configuraciones](B15-C24.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C25 — Generación incremental de casos](B15-C25.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C26 — Interacciones de fuerza variable](B15-C26.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C27 — Casos negativos e inválidos](B15-C27.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C28 — Combinación con pruebas basadas en propiedades](B15-C28.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C29 — Mutación de software](B15-C29.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C30 — Cobertura de requisitos y trazabilidad](B15-C30.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C31 — Diseño de experimentos frente a testing](B15-C31.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C32 — Reporte de defectos y reproducibilidad](B15-C32.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C33 — Costes de CI](B15-C33.md) | 📝 ficha (por desarrollar) | B13 |
| [B15-C34 — Auditoría de cobertura NIST ACTS](B15-C34.md) | 📝 ficha (por desarrollar) | B13 |
<!-- clases:fin -->

## Clase por clase

Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Ninguna de estas 24 clases está desarrollada todavía: son fichas por desarrollar, y lo que sigue describe lo que se va a estudiar, no un texto ya escrito.

### B15-C01 — Covering arrays

La pregunta es cuál es la tabla más pequeña de pruebas que cubre todas las combinaciones de valores de cualquier grupo de t factores. Un covering array, o arreglo de cobertura, es esa tabla. Sus filas son casos de prueba, sus columnas son factores y la fuerza t dice cuán grandes son los grupos que se cubren por completo.

Un ejemplo breve: tres factores de tres niveles caben en nueve filas que cubren todos los pares, frente a las 27 combinaciones completas. La clase define el arreglo, cuenta cuántas combinaciones hay que cubrir y explica por qué hay una cota inferior para las filas. Lo que más cuesta es distinguir un arreglo ortogonal, donde cada combinación aparece exactamente el mismo número de veces, de un arreglo de cobertura, donde basta con que aparezca una vez. Conecta con B13, de donde viene la definición, y con Pairwise, su caso más usado.

### B15-C03 — Pairwise

Aquí se responde cuántas pruebas hacen falta si solo exigimos que cada pareja de niveles de dos factores distintos se pruebe junta al menos una vez. Es el covering array de fuerza dos. La idea central es una apuesta de ingeniería: muchos fallos de configuración dependen de uno o dos factores, así que cubrir todos los pares atrapa una parte grande de ellos con muy pocas pruebas.

Un ejemplo: con 13 factores de tres niveles hay 1.594.323 combinaciones completas, pero hay solo 702 pares que cubrir y unas pocas decenas de pruebas bastan para lograrlo. La clase enseña a contar los pares, a generar un conjunto con un algoritmo voraz y a comprobar la cobertura. Cuesta aceptar que «todos los pares» no es «todo». Conecta con Interacciones t-way, que generaliza la idea, y con Cobertura de pares frente a cobertura exhaustiva, que la pone a prueba.

### B15-C05 — Interacciones t-way

La pregunta es qué pasa cuando el fallo necesita tres, cuatro o más factores a la vez. Una interacción t-way es una combinación de valores de t factores. La idea central es que el número de interacciones crece rápido con t, y el número de pruebas también, aunque mucho más despacio que la tabla completa.

Un ejemplo: con 10 factores binarios hay 180 pares de valores por cubrir, 960 tríos y 3.360 cuartetos. La clase compara esos conteos con los tamaños de arreglo que se obtienen en la práctica y discute hasta qué fuerza compensa subir. Lo que cuesta es el cálculo de las cantidades, que mezcla combinaciones y potencias. Conecta con Pairwise, su caso particular, con Fallos múltiples, donde se discute cuántos factores intervienen de verdad en un defecto, y con Interacciones de fuerza variable.

### B15-C07 — Restricciones

Esta clase responde qué hacer cuando algunas combinaciones no pueden existir. No se puede probar un navegador de escritorio en un teléfono, ni un pago con tarjeta caducada que a la vez esté vigente. Una restricción es una regla que prohíbe ciertas combinaciones de niveles.

La idea central es que los arreglos clásicos suponen libertad total, y la realidad no la ofrece. Si se genera el arreglo sin mirar las reglas, salen pruebas imposibles. Un ejemplo breve: con sistema, navegador, dispositivo y red, si un sistema concreto solo funciona en móvil, se pierde un par que nunca podrá cubrirse, y el objetivo cambia a «cubrir todos los pares que sí son posibles». Cuesta porque una restricción mal escrita puede dejar la tabla sin solución. Conecta con Restricciones lógicas de configuraciones y con Generación incremental de casos.

### B15-C09 — Particiones de equivalencia

La pregunta es cómo elegir los niveles de un factor cuando el factor tiene muchísimos valores posibles, como una edad, un importe o un texto. Una partición de equivalencia agrupa los valores que el programa trata igual. Si dos valores caen en el mismo grupo, se espera que se comporten igual, y basta con probar uno de cada grupo.

Un ejemplo: para una edad de alta entre 18 y 65 años hay tres grupos, menores de 18, entre 18 y 65, y mayores de 65. Con tres pruebas bien elegidas se cubren las tres conductas, en lugar de las decenas de edades. Lo que cuesta es decidir los grupos, porque dependen de lo que el programa realmente haga y no solo de lo que diga la especificación. Conecta con Casos límite, que refina la elección, y con Modelo de factores y niveles, donde las particiones se vuelven los niveles de un factor.

### B15-C11 — Casos límite

Esta clase pregunta dónde se esconden los errores dentro de una partición. La respuesta práctica es en los bordes. Un caso límite es un valor situado justo en la frontera entre dos particiones, o justo a su lado. Los errores de «uno de más» y de comparaciones con menor o con menor-o-igual son tan comunes que merecen una técnica propia.

Un ejemplo: para una edad válida entre 18 y 65 se prueban 17, 18, 65 y 66. Hay 48 edades válidas, de 18 a 65 ambas incluidas, y esos cuatro valores revelan si la frontera está bien puesta. Lo que cuesta es identificar las fronteras en entradas que no son números, como fechas o textos. Conecta con Particiones de equivalencia, que le da los bordes, y con Casos negativos e inválidos, porque los valores fuera de rango son casos límite del lado inválido.

### B15-C13 — Cobertura medible

Aquí se responde cómo saber cuánto se ha probado. La cobertura medible convierte «creo que probamos bastante» en una cifra: la proporción de combinaciones requeridas que las pruebas realmente contienen. Si hay 27 pares por cubrir y las pruebas cubren 21, la cobertura de pares es 21/27, alrededor de 78 por ciento.

La idea central es que medir exige primero definir qué se cuenta. No es lo mismo cobertura de pares de configuración que cobertura de líneas de código, y una cifra alta en una no dice nada de la otra. Lo que cuesta es resistir la tentación de perseguir el número en sí. Conecta con Métricas de calidad, que discute qué cifras importan, y con Auditoría de cobertura NIST ACTS, donde se usa una herramienta para calcular estas proporciones.

### B15-C15 — Regresión

La pregunta es qué hacer con las pruebas cuando el programa cambia. Una prueba de regresión comprueba que lo que antes funcionaba sigue funcionando después de una modificación. El peligro es que el conjunto de pruebas crezca hasta tardar horas, y entonces nadie lo ejecuta con frecuencia.

La idea central es seleccionar y ordenar: ejecutar primero las pruebas que más probablemente detecten un problema de este cambio. Un ejemplo breve: si el cambio toca solo el módulo de pagos, tiene sentido volver a cubrir todos los pares de los factores de ese módulo y ejecutar una muestra del resto. Lo que cuesta es justificar lo que se omite. Conecta con Generación incremental de casos, que añade pruebas sin rehacer todo, y con Costes de CI, donde se mide lo que cuesta cada ejecución.

### B15-C17 — Fallos múltiples

Esta clase responde si un defecto basta con un factor, con dos o con muchos. Un fallo múltiple es el que solo se manifiesta cuando varios factores toman valores concretos a la vez. La clase estudia la idea de que la mayor parte de los defectos observados dependen de pocos factores, y discute con cuidado la evidencia y sus límites.

Un ejemplo: un fallo que aparece solo con el sistema A, el navegador B y la red C es un fallo de tres factores. Un arreglo de fuerza dos podría no contener nunca ese trío. Lo que cuesta es que no se conoce de antemano qué fuerza hace falta. Conecta con Interacciones t-way, con Interacciones de fuerza variable y con Reporte de defectos y reproducibilidad, porque localizar qué combinación causó el fallo es parte del trabajo.

### B15-C19 — Métricas de calidad

La pregunta es cómo juzgar si un conjunto de pruebas es bueno. Una métrica de calidad es una cifra que resume alguna propiedad útil: tamaño del conjunto, proporción de combinaciones cubiertas, redundancia, tiempo de ejecución o defectos detectados por prueba. La idea central es que cada métrica responde una pregunta distinta y ninguna basta sola.

Un ejemplo breve: dos conjuntos con la misma cobertura de pares, uno de 20 pruebas y otro de 26, no son equivalentes si cada prueba tarda lo mismo. Lo que cuesta es no confundir una buena métrica con una buena prueba, porque el número se puede inflar sin mejorar nada. Conecta con Cobertura medible, que es su base, con Mutación de software, que ofrece una medida de capacidad de detección, y con Costes de CI.

### B15-C21 — Modelo de factores y niveles

Esta clase responde cómo traducir un sistema real a una tabla de factores y niveles. Es el paso que casi nadie ve y casi todo depende de él. Un buen modelo decide qué parámetros importan, cuántos niveles se toman de cada uno y cómo se agrupan los valores.

Un ejemplo: un formulario con tipo de usuario, idioma, método de pago y tamaño de pantalla se modela con cuatro factores, y cada uno con sus niveles representativos. Si se olvida un factor, ninguna técnica de generación lo rescatará. Lo que cuesta es la tentación de poner demasiados niveles o de mezclar factores distintos en uno. Conecta con Particiones de equivalencia, que alimenta los niveles, y con Covering arrays mixtos, que recoge el hecho de que cada factor tiene su propio número de niveles.

### B15-C22 — Cobertura de pares frente a cobertura exhaustiva

La pregunta es cuánto se pierde y cuánto se ahorra al pasar de probar todo a probar pares. La clase compara los dos extremos con números. Cobertura exhaustiva es probar todas las combinaciones. Cobertura de pares es la que ya conocemos.

Un ejemplo: en 4 factores de dos y tres niveles (3, 3, 2 y 2) hay 36 combinaciones completas y 37 pares que cubrir, y un generador voraz los cubre con unas 9 pruebas. La clase calcula el ahorro y también lo que se deja sin ver, por ejemplo cuántos tríos quedan sin cubrir. Lo que cuesta es hablar con honestidad de lo que no se prueba. Conecta con Pairwise, con Fallos múltiples y con Métricas de calidad.

### B15-C23 — Covering arrays mixtos

Esta clase responde qué hacer cuando los factores no tienen el mismo número de niveles. Un arreglo mixto admite columnas con tamaños distintos: por ejemplo, un factor de tres niveles junto a otros de dos. La mayoría de los sistemas reales son así.

La idea central es que el tamaño del arreglo lo dominan los dos factores con más niveles, porque el producto de sus niveles es una cota inferior para las filas. Un ejemplo: si dos factores tienen cinco y cuatro niveles, hacen falta al menos 20 filas para cubrir su par. Lo que cuesta es que las construcciones algebraicas elegantes suelen exigir niveles iguales, y en el caso mixto se recurre a algoritmos voraces o a búsqueda. Conecta con Covering arrays y con Modelo de factores y niveles.

### B15-C24 — Restricciones lógicas de configuraciones

La pregunta es cómo escribir de forma precisa las reglas que prohíben combinaciones. Una restricción lógica es una fórmula sobre los factores, como «si el dispositivo es móvil, entonces el navegador no es de escritorio». Se combina con y, o, no e implicación.

La idea central es que una buena restricción separa lo imposible de lo meramente raro. Si se declara imposible algo que sí puede ocurrir, se deja de probar una combinación que existe en el mundo real. Un ejemplo breve: una regla mal escrita puede eliminar todas las configuraciones con un nivel, y ese nivel queda sin probar. Lo que cuesta es detectar eso. Conecta con Restricciones, su versión introductoria, y con Casos negativos e inválidos, que tratan justamente las combinaciones que el sistema debe rechazar.

### B15-C25 — Generación incremental de casos

Esta clase responde cómo ir construyendo el conjunto de pruebas poco a poco. En lugar de calcular un arreglo óptimo de una sola vez, un generador voraz añade en cada paso la prueba que cubre más combinaciones aún no cubiertas, y se detiene cuando ya no queda ninguna.

La idea central es que el método es sencillo y suele dar resultados razonables, aunque no garantiza el mínimo. Un ejemplo: para cinco factores de tres niveles hay 90 pares por cubrir, y un generador voraz los cubre con alrededor de 13 pruebas. Lo que cuesta es entender por qué dos ejecuciones con semillas distintas dan tamaños distintos. Conecta con Regresión, porque permite añadir pruebas sin rehacer el conjunto, y con Costes de CI.

### B15-C26 — Interacciones de fuerza variable

La pregunta es si de verdad hace falta la misma fuerza para todos los factores. A veces unos pocos factores críticos merecen cobertura de tríos y el resto basta con pares. Un arreglo de fuerza variable mezcla ambos niveles de exigencia en la misma tabla.

La idea central es gastar pruebas donde el riesgo es mayor. Un ejemplo: en un sistema de pagos, moneda, método de pago e importe se cubren de tres en tres, y los demás de dos en dos. Lo que cuesta es justificar qué factores se consideran críticos y no hacerlo por intuición. Conecta con Interacciones t-way, de donde parte, con Fallos múltiples, que informa del riesgo, y con Métricas de calidad.

### B15-C27 — Casos negativos e inválidos

Esta clase responde qué pasa si el sistema recibe entradas que no debería aceptar. Un caso negativo comprueba que el programa rechaza o gestiona bien una entrada inválida, como un importe negativo, un campo vacío o un texto demasiado largo.

La idea central es que cada entrada inválida debe probarse de forma aislada. Si se combinan dos valores inválidos en una misma prueba, el primer error puede enmascarar al segundo, y no se sabe si el sistema controla ambos. Un ejemplo breve: probar a la vez una edad negativa y un correo sin arroba solo revela uno de los dos rechazos. Lo que cuesta es renunciar a combinar valores inválidos. Conecta con Casos límite y con Restricciones lógicas.

### B15-C28 — Combinación con pruebas basadas en propiedades

La pregunta es cómo unir un conjunto de configuraciones bien elegidas con una forma distinta de probar. Una prueba basada en propiedades no fija el resultado esperado de una entrada. Declara una propiedad general, por ejemplo «al ordenar una lista, el resultado tiene la misma longitud», y la comprueba con muchas entradas generadas al azar.

La idea central es dividir el trabajo: el arreglo de cobertura decide las configuraciones y las propiedades deciden qué debe cumplirse en cada una. Un ejemplo: para cada fila de la tabla de configuraciones se comprueba que el resultado del programa es el mismo con dos implementaciones distintas. Lo que cuesta es formular buenas propiedades. Conecta con Particiones de equivalencia y con Mutación de software.

### B15-C29 — Mutación de software

Esta clase responde si nuestras pruebas son capaces de detectar errores. La mutación introduce a propósito pequeñas alteraciones en el código, llamadas mutantes, y comprueba si las pruebas fallan. Un mutante «muerto» es el que alguna prueba detecta. Un mutante «vivo» pasa inadvertido.

La idea central es medir la calidad de las pruebas por su capacidad de matar mutantes. Un ejemplo con cifras inventadas: si se generan 24 mutantes y las pruebas matan 18, la puntuación de mutación es 18/24, es decir 75 por ciento. Lo que cuesta es que algunos mutantes son equivalentes al programa original y nunca pueden matarse. Conecta con Métricas de calidad y con Combinación con pruebas basadas en propiedades.

### B15-C30 — Cobertura de requisitos y trazabilidad

La pregunta es si cada cosa que el sistema debe hacer tiene alguna prueba que la compruebe. La cobertura de requisitos mide la proporción de requisitos con al menos una prueba asociada. La trazabilidad es el registro que enlaza cada requisito con sus pruebas y viceversa.

La idea central es que cubrir combinaciones no sustituye a cubrir requisitos. Un conjunto puede cubrir todos los pares y dejar sin probar una función entera, porque ningún factor la representaba. Un ejemplo breve: una tabla con 12 requisitos donde 10 tienen prueba muestra una cobertura de requisitos de 10/12. Lo que cuesta es mantener los enlaces actualizados. Conecta con Cobertura medible y con Reporte de defectos y reproducibilidad.

### B15-C31 — Diseño de experimentos frente a testing

Esta clase responde en qué se parece y en qué se diferencia un experimento científico de una prueba de software. Los arreglos ortogonales nacieron en el diseño de experimentos, donde se estudia el efecto de varios factores sobre una respuesta medida con ruido. En software, la respuesta suele ser determinista: pasa o falla.

La idea central es que comparten estructura matemática, pero no objetivo. El experimento estima efectos y trabaja con variabilidad. La prueba busca fallos y suele ser repetible. Un ejemplo: un test que falla una vez de cada diez ejecuciones es una prueba inestable y se parece más a un experimento. Lo que cuesta es no mezclar los vocabularios. Conecta con Pairwise y con Covering arrays.

### B15-C32 — Reporte de defectos y reproducibilidad

La pregunta es cómo comunicar un fallo para que otra persona lo reproduzca. Un buen reporte indica la configuración exacta, los pasos, el resultado observado, el resultado esperado y la versión. La reproducibilidad es la capacidad de repetir el fallo con los mismos datos.

La idea central es que el arreglo de cobertura ayuda a localizar la causa. Si falla la fila 7, se buscan los pares y tríos de esa fila que no aparecen en filas que pasan, y así se reduce el conjunto de sospechosos. Un ejemplo breve: si la fila 7 falla y el par de niveles X, Y solo aparece en esa fila, ese par es el primer sospechoso. Lo que cuesta es registrar los datos de entorno. Conecta con Fallos múltiples y con Cobertura de requisitos y trazabilidad.

### B15-C33 — Costes de CI

Esta clase responde cuánto cuesta ejecutar las pruebas y cómo decidir qué ejecutar. La integración continua, o CI, lanza las pruebas de forma automática ante cada cambio. Cada ejecución consume tiempo de máquina y espera de personas.

La idea central es tratar el coste como parte del diseño. Un ejemplo con cifras inventadas: si la tabla completa tiene 1.000 pruebas de 30 segundos y la tabla de pares tiene 25, el tiempo pasa de unas 8 horas y 20 minutos a unos 12 minutos y medio. Lo que cuesta es decidir cuánto riesgo se acepta a cambio de ese ahorro. Conecta con Regresión y con Generación incremental de casos, y con Métricas de calidad.

### B15-C34 — Auditoría de cobertura NIST ACTS

La pregunta final es cómo revisar de forma independiente un conjunto de pruebas existente. ACTS es una herramienta publicada por el NIST, el instituto de metrología de Estados Unidos, para generar arreglos de cobertura y comprobar la cobertura de un conjunto dado. La auditoría consiste en leer un conjunto de pruebas, calcular qué fracción de combinaciones t-way cubre y señalar las que faltan.

La idea central es que medir con una herramienta externa evita confiar en el propio generador. Un ejemplo: se ofrece un conjunto inventado de 12 pruebas y la auditoría concluye que cubre 33 de 36 pares requeridos, con tres pares faltantes que se listan. Lo que cuesta es describir bien el modelo de entrada. Cualquier detalle concreto de la herramienta debe verificarse en su documentación oficial. Conecta con Cobertura medible, con Restricciones lógicas y con Métricas de calidad.

## Conceptos clave paso a paso

Unas pocas ideas atraviesan las 24 clases. Si las tienes firmes, cada clase nueva es una variación sobre ellas.

### Factores, niveles y modelo

Todo empieza por describir el sistema como una tabla de opciones. Un factor es lo que puede cambiar, y un nivel es cada valor que puede tomar. El tamaño de la tabla completa se obtiene multiplicando los niveles de todos los factores. Con cuatro factores de 3, 3, 2 y 2 niveles hay 3·3·2·2 = 36 configuraciones.

Piensa en pedir un menú: primer plato, segundo plato, postre y bebida. Cada elección es un factor y cada plato es un nivel. El modelo de menú sirve para ver el tamaño del problema, pero tiene un límite: en un restaurante nadie prueba todos los menús, mientras que en software sí podría ser necesario probar muchos. Además, un buen modelo es una decisión humana. Dos personas pueden describir el mismo programa con factores distintos, y ninguna descripción es la única correcta. Por eso la calidad de las pruebas depende de cuánto se cuida este paso inicial.

### Qué es cubrir una combinación

Decimos que una prueba cubre una combinación cuando contiene esos niveles a la vez. Si el factor A vale a1 y el factor B vale b1 en una prueba, esa prueba cubre el par (a1, b1). Una sola prueba con k factores cubre a la vez k(k−1)/2 pares, porque hay tantos pares de columnas como formas de elegir dos de las k. Con tres factores son tres pares por prueba. Con trece, son 78.

Esta es la clave del ahorro. Una prueba no comprueba una cosa: comprueba muchas combinaciones parciales de golpe. Un buen conjunto de pruebas reparte esas combinaciones parciales para que casi ninguna se repita sin necesidad.

### Fuerza t y arreglo de cobertura

La fuerza t indica de cuántos factores a la vez se cubren todas las combinaciones. Con t igual a 1, cada nivel aparece al menos una vez. Con t igual a 2, cada pareja de niveles de dos factores distintos aparece. Con t igual a 3, cada trío. Con t igual al número de factores, el arreglo es la tabla completa.

El número de combinaciones que hay que cubrir con fuerza t es la suma, sobre todos los grupos de t factores, del producto de sus niveles. Si todos los factores tienen v niveles y hay k factores, son C(k, t)·v^t combinaciones, donde C(k, t) es el número de maneras de elegir t factores entre k. Un arreglo de fuerza t es un conjunto de filas que cubre todas ellas. El tamaño mínimo posible se llama a veces número de arreglo de cobertura. Para conjuntos grandes, los mínimos exactos no se conocen y se usan valores que producen las construcciones y los algoritmos.

### Cota inferior: por qué no se puede bajar de cierto tamaño

Hay un argumento sencillo que da un mínimo. Para cubrir todos los pares de dos factores con v1 y v2 niveles hacen falta v1·v2 filas, porque cada fila cubre exactamente un par de esos dos factores. Así, en un arreglo de fuerza dos nunca hay menos filas que el producto de los dos mayores números de niveles. Con tres factores de tres niveles el mínimo es 9, y el arreglo de la segunda figura lo alcanza. Que se alcance la cota no es lo habitual: en general las tablas reales están por encima.

### Ortogonal frente a cobertura

Un arreglo ortogonal cumple algo más fuerte. Cada combinación de niveles de t columnas aparece exactamente el mismo número de veces. Eso da propiedades estadísticas valiosas en el diseño de experimentos, pero exige que el número de filas sea múltiplo de las combinaciones y suele existir solo para ciertos tamaños. Un arreglo de cobertura relaja la condición: basta con que cada combinación aparezca al menos una vez. A cambio se puede usar con cualquier mezcla de niveles y suele necesitar menos filas.

### Restricciones y combinaciones posibles

Una restricción elimina de la lista de combinaciones por cubrir las que no pueden ocurrir. Si un nivel de un factor es incompatible con un nivel de otro, ese par desaparece del objetivo y las filas que lo contenían quedan prohibidas. Una restricción no debe confundirse con un caso inválido que sí queremos probar: el sistema puede rechazar una entrada, y probar ese rechazo es un caso negativo, no una restricción.

### Cobertura, riesgo y evidencia

Cubrir todos los pares no es una garantía de que no haya fallos. Es una forma de repartir esfuerzo bajo una suposición: que los defectos dependen de pocos factores. Esa suposición tiene apoyo empírico en estudios de fallos reales, que conviene consultar en la fuente original y no dar por universal. En un sistema concreto puede fallar, y la mejor protección es combinar la cobertura de pares con conocimiento del dominio, con casos límite y con otras técnicas.

### Determinismo frente a azar

Un arreglo de cobertura es determinista: garantiza cobertura. Una selección aleatoria es probabilística: la da con cierta probabilidad. La diferencia se puede cuantificar. Esa comparación, que haremos en un ejemplo, es una pequeña introducción a la idea de usar probabilidad para razonar sobre la confianza.

## Ejemplos guiados

Todos los números de estos ejemplos se obtuvieron ejecutando código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Los sistemas descritos son ficticios.

### Ejemplo 1: nueve pruebas para tres factores de tres niveles

Un servicio ficticio se prueba con tres factores: sistema (Linux, Windows, Mac), navegador (Firefox, Chrome, Safari) y red (wifi, 4G, cable). Llamemos a los niveles 0, 1 y 2.

Paso 1: la tabla completa tiene 3·3·3 = 27 configuraciones. Paso 2: hay tres parejas de factores, y cada una tiene 3·3 = 9 combinaciones de niveles, es decir 27 pares por cubrir. Paso 3: cada prueba cubre exactamente 3 pares, uno por pareja de factores. Entonces hacen falta al menos 27/3 = 9 pruebas, y esa misma cota sale de la regla de los dos factores mayores, 3·3 = 9.

Paso 4: construimos las nueve pruebas con una regla muy simple. Los dos primeros factores recorren todas las parejas (a, b) y el tercero vale (a + b) módulo 3, es decir, el resto de dividir a + b entre 3. Esa es la tabla de la segunda figura. Paso 5: comprobamos. Para cada pareja de factores, las nueve filas dan nueve combinaciones distintas, así que se cubren las 9. Resultado: 9 pruebas cubren los 27 pares, frente a 27 pruebas completas.

```python
from itertools import combinations
filas = [(a, b, (a + b) % 3) for a in range(3) for b in range(3)]
pares = {(i, x, j, y) for i, j in combinations(range(3), 2)
         for x in range(3) for y in range(3)}
vistos = {(i, f[i], j, f[j]) for f in filas for i, j in combinations(range(3), 2)}
print(len(filas), len(pares), len(vistos & pares))
```

La salida es `9 27 27`: nueve filas, 27 pares requeridos y 27 cubiertos. Observa lo que se pierde. Las nueve filas contienen solo 9 de los 27 tríos posibles. Si un defecto exigiera Linux, Chrome y 4G a la vez y ese trío no está entre las nueve filas, esta tabla no lo vería.

### Ejemplo 2: cómo crece el trabajo al subir la fuerza

Tenemos 10 factores binarios, por ejemplo diez opciones de configuración que se activan o no. La tabla completa tiene 2^10 = 1.024 configuraciones. Ahora contamos las combinaciones por cubrir con cada fuerza.

Con t = 2, hay C(10, 2) = 45 parejas de factores y cada una tiene 2² = 4 combinaciones, así que 180. Con t = 3, hay C(10, 3) = 120 grupos y 2³ = 8 combinaciones por grupo, así que 960. Con t = 4, hay C(10, 4) = 210 grupos y 16 combinaciones, así que 3.360.

Un generador voraz sencillo, que en cada paso elige la fila que cubre más combinaciones aún pendientes, obtuvo 8 pruebas para t = 2 y 17 para t = 3. Son resultados de esa implementación, con la semilla usada, y no se afirman como mínimos: otros métodos pueden dar tablas más pequeñas. Lo que importa es el orden de magnitud. Pasar de pares a tríos multiplica por más de cinco las combinaciones por cubrir, pero solo duplica aproximadamente las pruebas. Y en ambos casos estamos a años luz de 1.024.

### Ejemplo 3: una restricción cambia el objetivo

Cuatro factores: sistema con tres niveles (S0, S1, S2), navegador con tres, dispositivo con dos (escritorio y móvil) y red con dos. La tabla completa tiene 3·3·2·2 = 36 configuraciones. Los pares por cubrir son 3·3 + 3·2 + 3·2 + 3·2 + 3·2 + 2·2 = 37.

Ahora añadimos una regla: el sistema S2 no puede funcionar en un móvil. Esa regla prohíbe un par, (S2, móvil), y con él todas las configuraciones que lo contienen: 1·3·1·2 = 6. Quedan 36 − 6 = 30 configuraciones posibles y 36 pares cubribles.

Un generador voraz que respeta la regla cubrió los 36 pares posibles con 9 pruebas, y 9 es también la cota inferior, porque dos factores tienen 3 niveles y 3·3 = 9. La lección es doble. Primero, el objetivo de cobertura debe redefinirse: ya no es «los 37 pares» sino «los 36 pares que pueden ocurrir». Segundo, si no se declarara la regla, el generador podría producir una fila con S2 y móvil, una prueba imposible, y se perdería tiempo intentando ejecutarla.

### Ejemplo 4: aleatorio frente a determinista

Volvamos a los tres factores de tres niveles. Elegimos una pareja de niveles concreta, digamos Linux y Chrome, como la combinación que esconde un fallo. Una prueba aleatoria, con los tres factores elegidos al azar de manera uniforme, contiene esa pareja con probabilidad 1/9, porque el par tiene 9 resultados igualmente probables.

Con n pruebas independientes, la probabilidad de que al menos una contenga el par es 1 − (8/9)^n. Con n = 9, es 1 − (8/9)^9, que vale aproximadamente 0,654. Es decir, con 9 pruebas aleatorias hay un 65 por ciento de probabilidad de ver ese defecto, mientras que con las 9 pruebas del arreglo hay un 100 por ciento, porque cubren todos los pares.

¿Cuántas pruebas aleatorias hacen falta para llegar a 95 por ciento? Hay que resolver (8/9)^n ≤ 0,05. Con n = 25 queda 0,0526, que todavía supera 0,05, y con n = 26 queda 0,0468. Hacen falta 26 pruebas aleatorias, casi el triple. Esto no significa que el azar sea malo. Significa que, cuando el supuesto de pocos factores es cierto, la cobertura sistemática aprovecha mejor cada prueba. Recuerda además que el cálculo vale para un solo par concreto y para pruebas independientes.

### Ejemplo 5: particiones y bordes en una edad

Un formulario ficticio acepta edades de 18 a 65 años, ambas incluidas. Las particiones de equivalencia son tres: menores de 18 (inválidas), de 18 a 65 (válidas) y mayores de 65 (inválidas). En lugar de probar muchas edades, se elige una de cada grupo, por ejemplo 10, 40 y 80.

Ahora los bordes. Las fronteras son 18 y 65, así que se prueban los valores justo en el borde y justo fuera: 17, 18, 65 y 66. Hay 48 edades válidas, porque 65 − 18 + 1 = 48. Si un programador escribió «mayor que 18» en lugar de «mayor o igual que 18», solo la prueba con 18 lo detecta, y las edades 40 o 50 jamás lo harían. Siete pruebas, tres representantes y cuatro bordes, dan buena confianza sobre este campo. Cuando este factor entra en un arreglo de cobertura, sus niveles son estas particiones o estos valores.

### Ejemplo 6: puntuación de mutación y coste de ejecución

Primero, mutación, con cifras inventadas. Se generan 24 mutantes de un programa. El conjunto de pruebas mata 18 y deja 6 vivos. La puntuación de mutación es 18/24 = 0,75, o 75 por ciento. Antes de concluir que las pruebas son débiles, hay que revisar los 6 vivos: algunos pueden ser equivalentes al original, es decir, no cambian el comportamiento, y por tanto es imposible matarlos.

Segundo, coste, también con cifras inventadas. Si la tabla completa tuviera 1.000 pruebas de 30 segundos cada una, ejecutar todo tardaría 30.000 segundos, unas 8 horas y 20 minutos. Un arreglo de 25 pruebas del mismo tipo tardaría 750 segundos, 12 minutos y medio. El ahorro es real, pero no hay que olvidar su precio: se renuncia a la cobertura de los tríos y de las combinaciones superiores. Decidir si ese precio es aceptable es una decisión de riesgo, no de aritmética.

## Errores frecuentes y malentendidos

El primer error es creer que cubrir todos los pares es probar todo. No lo es. Con pares se cubre una fracción diminuta de las configuraciones completas, y los fallos que dependen de tres o más factores pueden escapar. Hay que decir siempre qué fuerza se usa y qué queda sin cubrir.

El segundo error es tratar el número de pruebas como si fuera una medida de calidad. Un conjunto de 8 pruebas bien elegido puede ser mejor que uno de 80 pruebas repetitivas. Y a la inversa, un conjunto pequeño con un modelo pobre da una confianza falsa.

El tercero es modelar mal. Si falta un factor, o si un factor mezcla dos cosas distintas, el arreglo cubre bien un modelo equivocado. Es el error más caro porque es invisible: la tabla parece perfecta.

El cuarto es olvidar las restricciones, o escribirlas de forma demasiado amplia. Lo primero produce pruebas imposibles. Lo segundo elimina combinaciones reales y deja zonas sin probar sin que nadie lo note.

El quinto es combinar varios valores inválidos en una misma prueba. El primer rechazo puede ocultar al segundo. Cada valor inválido se prueba solo, con el resto de valores válidos.

El sexto es confundir cobertura de combinaciones con cobertura de código. Son medidas distintas. Una puede ser del 100 por ciento y la otra baja, y a la inversa. Tampoco una cobertura alta de código garantiza que las pruebas verifiquen algo: una prueba sin comprobaciones recorre líneas sin detectar errores.

El séptimo es creer que el generador siempre da el mínimo. Los algoritmos voraces dan resultados razonables, no óptimos, y dos ejecuciones con semillas distintas pueden dar tamaños distintos. Si importa el tamaño, se prueban varias semillas o varios métodos.

El octavo es olvidar el oráculo. Un arreglo dice con qué configuraciones probar, pero no dice cuál es el resultado correcto en cada una. Para cada fila hace falta una forma de saber si el comportamiento es el esperado.

El noveno es pensar que, porque un resultado aparezca en un estudio, valga para todos los sistemas. La proporción de defectos explicados por pocos factores varía según el tipo de software y el contexto. Se debe consultar la fuente original y tratar el dato como evidencia, no como ley.

El décimo es descuidar la reproducibilidad. Si no se guarda la semilla, la versión del generador y la configuración exacta, no se puede repetir el conjunto de pruebas ni explicar un fallo.

## Glosario bilingüe

- **Factor / factor o parameter**: opción del sistema que puede variar, como el navegador.
- **Nivel / level o value**: cada valor que puede tomar un factor.
- **Configuración o caso de prueba / test case**: elección de un nivel para cada factor.
- **Arreglo de cobertura / covering array**: tabla de pruebas que cubre todas las combinaciones de t columnas.
- **Arreglo ortogonal / orthogonal array**: arreglo donde cada combinación aparece el mismo número de veces.
- **Fuerza / strength**: número t de factores cuyas combinaciones se cubren por completo.
- **Pairwise o de pares / pairwise testing**: cobertura con fuerza dos.
- **Interacción t-way / t-way interaction**: combinación de valores de t factores.
- **Arreglo mixto / mixed-level covering array**: arreglo cuyos factores tienen distinto número de niveles.
- **Restricción / constraint**: regla que prohíbe ciertas combinaciones.
- **Partición de equivalencia / equivalence partitioning**: agrupación de valores que el programa trata igual.
- **Análisis de valores límite / boundary value analysis**: pruebas en los bordes de cada partición.
- **Cobertura / coverage**: proporción de elementos requeridos que las pruebas contienen.
- **Prueba de regresión / regression testing**: comprobación de que un cambio no rompe lo que funcionaba.
- **Prueba basada en propiedades / property-based testing**: prueba que verifica una propiedad general con entradas generadas.
- **Mutante / mutant**: copia del programa con una alteración deliberada.
- **Puntuación de mutación / mutation score**: proporción de mutantes que las pruebas detectan.
- **Oráculo / oracle**: mecanismo que decide si el resultado de una prueba es correcto.
- **Integración continua / continuous integration (CI)**: ejecución automática de pruebas ante cada cambio.
- **Trazabilidad / traceability**: enlace verificable entre requisitos y pruebas.
- **Generador voraz / greedy generator**: algoritmo que añade en cada paso la fila más útil.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás describir un sistema como factores y niveles y calcular cuántas configuraciones completas tiene. Podrás contar las combinaciones que exige una cobertura de pares, de tríos o de cualquier fuerza, y explicar por qué el número de pruebas crece mucho más despacio que el de combinaciones.

Podrás construir a mano un arreglo pequeño, comprobar con un programa corto que cubre lo que dice cubrir, y distinguir un arreglo ortogonal de uno de cobertura. Podrás explicar qué cota inferior corresponde a unos factores dados y por qué un generador voraz no siempre la alcanza.

Podrás declarar restricciones, redefinir el objetivo de cobertura cuando existen y detectar una restricción mal escrita. Podrás elegir niveles con particiones de equivalencia y valores límite, y probar los casos inválidos uno por uno.

Podrás medir la cobertura, decir con claridad qué mide y qué no, y elegir métricas de calidad sin caer en la trampa de perseguir un número. Podrás razonar sobre fallos que dependen de varios factores y decidir cuándo subir la fuerza o usar fuerza variable.

Por último, podrás unir todo esto con prácticas del oficio: pruebas basadas en propiedades, mutación para evaluar las pruebas, trazabilidad de requisitos, reportes de defectos reproducibles, costes de integración continua y una auditoría independiente de cobertura. Y lo más importante, podrás decir con honestidad qué ha quedado sin probar.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con una pregunta de ingeniería: cómo probar un sistema con demasiadas configuraciones. La respuesta matemática llega con los arreglos de cobertura, que son la herramienta central, y con su caso más usado, el pairwise. De ahí se pasa a la fuerza t y a las interacciones de más factores, para ver qué se gana y qué cuesta subir el listón.

Pero para aplicar un arreglo hay que haber decidido qué factores y qué niveles entran. Ahí aparecen las particiones de equivalencia y los casos límite, que sirven para elegir niveles con sentido. Aparecen también las restricciones, porque el mundo real prohíbe combinaciones. Con esto, el primer tramo ya permite construir un conjunto de pruebas razonable.

El tramo siguiente se pregunta cuánto vale lo que hemos construido. La cobertura medible da una proporción. Las métricas de calidad ponen en perspectiva esa cifra. La regresión pregunta qué hacer cuando el programa cambia. Y los fallos múltiples vuelven sobre el supuesto de fondo: ¿de cuántos factores depende realmente un defecto?

La segunda fase recorre el mismo terreno con más profundidad. Modela mejor, con factores y niveles explícitos. Compara con honestidad pares y exhaustivo. Generaliza a factores de tamaños distintos, a restricciones lógicas, a generación incremental y a fuerza variable. Incorpora los casos negativos, que el arreglo no resuelve por sí solo. Y abre la puerta a otras técnicas que dialogan con la combinatoria: las pruebas por propiedades y la mutación.

Los últimos temas son de ecosistema. La trazabilidad enlaza pruebas con requisitos. El contraste con el diseño de experimentos aclara de dónde viene la teoría. El reporte de defectos y la reproducibilidad cierran el ciclo de un fallo. Los costes de CI recuerdan que todo tiene un precio. Y la auditoría con una herramienta externa devuelve el círculo al principio: medir de manera independiente si lo que creemos haber cubierto está de verdad cubierto.

## Debates abiertos y límites

Hay preguntas legítimas sin una respuesta única. La primera es cuánta fuerza es suficiente. Para algunos sistemas, la cobertura de pares atrapa casi todo lo que se observa. Para otros hacen falta tríos o más. Los estudios existentes ofrecen orientación, pero no sustituyen el conocimiento del propio sistema, y cualquier cifra concreta debe consultarse en la fuente primaria.

La segunda es la discusión sobre si la cobertura de combinaciones predice la detección de defectos. Hay evidencia a favor y también reservas: mucho depende de cómo se escogen los factores, de la calidad del oráculo y de la naturaleza de los fallos. Una cifra de cobertura alta es una condición razonable de partida, no una prueba de calidad.

La tercera es el equilibrio entre sistematicidad y azar. Las pruebas basadas en propiedades y la generación aleatoria exploran zonas que un modelo explícito no imaginó. Los arreglos garantizan un tipo de cobertura. Muchos equipos combinan ambas cosas, y cuál es la mejor mezcla depende del contexto.

La cuarta es la dificultad de modelar. Elegir factores y niveles es un acto de juicio, y no hay un algoritmo que lo haga por ti. Se discute cuánto de ese modelado puede automatizarse, por ejemplo extrayéndolo de la especificación o del código, y con qué riesgos.

Hay también límites que no son materia de opinión. Una prueba solo puede mostrar la presencia de errores, nunca su ausencia. Los resultados de generadores voraces son aproximados. Y todas las cifras del bloque con costes y tiempos son ejemplos inventados: en un proyecto real dependen de la infraestructura, del tamaño del sistema y de los precios del momento, que deben medirse. Por último, ninguna técnica de este bloque predice sorteos o procesos genuinamente aleatorios, y nada aquí es una recomendación de apuesta ni una asesoría de ninguna clase.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes clases aunque el título te suene. La segunda fase da por sabida la primera. Una rutina por clase de cinco pasos funciona bien.

Primero, lee la ficha de la clase y anota qué te suena y qué no. Segundo, haz a mano un ejemplo mínimo con dos o tres factores. Hacerlo a mano enseña más que cualquier lectura, porque obliga a contar pares y a notar cuáles faltan. Tercero, escribe o ejecuta el código corto y compara los números con los tuyos. Cuarto, busca el error típico de la clase y provócalo a propósito, por ejemplo omitiendo una restricción. Quinto, contesta la autoevaluación y vuelve a la explicación solo para lo que fallaste.

Reparte el esfuerzo con sentido. La primera fase merece más tiempo de comprensión, porque cada idea sostiene las siguientes. La segunda merece más práctica con casos, sobre todo los de modelado, y es útil aplicarla a un programa pequeño que tú mismo conozcas, como una calculadora o un formulario.

Un hábito que ayuda mucho: antes de generar nada, escribe en una línea qué falla esperas encontrar. Si no puedes decirlo, el modelo aún no está claro. Mantén también un cuaderno de errores donde anotes cada fallo de razonamiento y cómo lo detectaste. Y recuerda que es mejor practicar poco cada día que mucho un fin de semana: los conteos se afianzan con repetición espaciada y con ejemplos variados.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las 24 clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Dado un sistema de cuatro factores con distinto número de niveles, calcula cuántas configuraciones completas tiene, cuántos pares hay que cubrir y cuál es la cota inferior de filas. Añade una restricción y redefine el objetivo. Elige los niveles de un campo numérico con particiones y valores límite. Y escribe un párrafo, sin exagerar, que diga qué cubre tu conjunto de pruebas y qué deja sin cubrir. Si lo logras con calma y con comprobación, estás listo para seguir.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas. Ninguna de las 24 clases de B15 está desarrollada todavía, y ninguna clase del programa se considera completa sin una revisión humana independiente.

## Referencias

- Myers, G. J. *The Art of Software Testing*. Obra clásica sobre diseño de casos de prueba, que incluye particiones de equivalencia y análisis de valores límite. Consulta en línea no verificada: edición y datos de publicación.
- Kuhn, D. R., Kacker, R. N. y Lei, Y. *Introduction to Combinatorial Testing*. Texto sobre pruebas combinatorias escrito por autores vinculados al NIST. Consulta en línea no verificada: editorial, año y capítulos.
- Cohen, D. M., Dalal, S. R., Fredman, M. L. y Patton, G. C. Artículo sobre el sistema AETG de generación de pruebas combinatorias, publicado en la revista IEEE Transactions on Software Engineering. Consulta en línea no verificada: año y paginación.
- Grindal, M., Offutt, J. y Andler, S. F. Estudio comparativo de estrategias de combinación de pruebas. Consulta en línea no verificada: revista, año y paginación.
- Documentación oficial de la herramienta ACTS del NIST. Consulta en línea no verificada: versión y dirección vigentes.
- Jia, Y. y Harman, M. Revisión de la literatura sobre pruebas de mutación. Consulta en línea no verificada: revista, año y paginación.
- Claessen, K. y Hughes, J. Artículo que presenta QuickCheck, origen de las pruebas basadas en propiedades. Consulta en línea no verificada: congreso y año.
- Bloque anterior del programa: [B13](../B13/README.md), con la teoría de cobertura combinatoria.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B14 Condensación combinatoria](../B14/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B16 Probabilidad clásica →](../B16/README.md)**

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
