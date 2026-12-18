<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 01 — Aritmética

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 5 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-5-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**⛔ primer bloque · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B02 Álgebra elemental →](../B02/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 01 — Aritmética](../../assets/diagramas/bloques/B01.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque es el cimiento de la totalidad del programa. Antes de hablar de probabilidades, de dinero que se invierte o de riesgos que se comparan, hace falta moverse con soltura entre números. No se trata de hacer cuentas largas a mano por nostalgia. Se trata de entender qué significa cada número, qué tamaño tiene y cuánto podemos fiarnos de él.

La aritmética de este bloque es la que se aprende en la escuela, pero mirada con más atención. Empezamos por los números enteros, que sirven para contar y para anotar ganancias y pérdidas. Seguimos con las fracciones y los decimales, que sirven para repartir y para medir. Después pasamos a las razones, las proporciones y los porcentajes, que son el lenguaje con el que casi cualquier persona habla de comparaciones. Más adelante vienen las potencias, las raíces y el orden de las operaciones, que nos permiten escribir y leer cálculos sin ambigüedad.

La segunda mitad del bloque se dedica a lo que separa a quien «sabe hacer cuentas» de quien «entiende lo que calcula». Allí aparecen la recta numérica, el valor absoluto, la conversión de unidades, los porcentajes que se encadenan, la notación científica, el redondeo, el cálculo mental y la diferencia entre la aritmética exacta y la que hace un ordenador. Cada una de esas ideas responde a una pregunta muy concreta: ¿cuánto es, de qué tamaño es y cuánto error puede esconder?

La razón de fondo está en la justificación del propio bloque: la aritmética debe enseñar magnitudes y errores antes de modelar dinero y probabilidades. Una probabilidad es, al final, una fracción. Un riesgo suele expresarse como porcentaje. Una frecuencia observada se convierte en una proporción. Si alguno de esos pasos falla, el resto del razonamiento se construye sobre arena.

Este documento es una guía de estudio. No sustituye a las clases, pero explica con calma lo que se estudia en ellas, cómo se conectan entre sí y qué se espera que domines al final. Puedes leerlo de principio a fin como si fuera un pequeño libro, o volver a una sección concreta cuando una clase se te atragante. Cuando una idea necesite un número, usaremos números reales y comprobados con código, nunca cifras decorativas.

Una advertencia sobre el estado del trabajo. El temario de las veinte clases está revisado, pero solo cinco de ellas están desarrolladas por completo: Enteros, Fracciones, Decimales, Razones y Proporciones. Las otras quince están descritas aquí, y su redacción completa está pendiente. Nada de lo que verás en este documento debe leerse como una clase terminada y revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

B01 no tiene prerrequisitos de bloques anteriores. La única condición de entrada es superar el diagnóstico inicial, una prueba breve que sirve para saber desde dónde partes. Por eso es el primer bloque de la ruta, y cuanto viene después lo da por sabido.

Piensa en una casa. Nadie empieza por el tejado ni por las ventanas; se empieza por los cimientos, aunque sean lo menos vistoso. La aritmética cumple ese papel. Los bloques posteriores usan sin avisar las fracciones, los porcentajes, las potencias y la noción de orden de magnitud. Si esas piezas no están firmes, cada bloque nuevo obliga a reparar algo del anterior.

Hay además una razón de método. El programa no solo quiere que sepas calcular; quiere que aprendas a desconfiar con inteligencia de un resultado. En B01 se planta esa semilla: se aprende a estimar antes de calcular, a comprobar después y a saber cuántas cifras merece cada dato. Más adelante, cuando haya simulaciones y modelos, ese hábito será lo que evite que una cifra bonita pero absurda pase por buena.

Por último, B01 es un lugar seguro para equivocarse. Aquí los errores son baratos: una coma mal puesta en un ejercicio no hunde a nadie. Más adelante, un error de magnitud en un modelo de riesgo puede cambiar una conclusión entera. Conviene cometer y corregir los fallos típicos ahora, mientras cuestan poco.

## Antes de empezar

No necesitas nada especial. Basta con saber contar, leer números grandes y sumar y restar con cierta fluidez. Si has superado el diagnóstico de entrada, ya estás en condiciones de empezar.

Tres hábitos te ayudarán desde el primer día. El primero es escribir los pasos intermedios, aunque «te salgan de cabeza». El segundo es estimar antes de calcular: decir en voz alta «debería dar más o menos tanto». El tercero es comprobar al final con otro camino, por ejemplo con una calculadora o con un pequeño programa en Python.

Hablando de Python: en el bloque se usa como cuaderno de comprobación, no como obstáculo. Los fragmentos son muy cortos y emplean principalmente tres herramientas. La primera es el operador de división entera y de resto. La segunda es el módulo de fracciones exactas. La tercera es el módulo de decimales exactos. No hace falta saber programar de antemano; basta con leer el resultado y compararlo con el tuyo.

Una nota sobre la notación. En español la coma separa la parte entera de la decimal, y así la escribiremos en el texto. Dentro del código de ejemplo se usa el punto, porque es lo que entiende el lenguaje. Los signos de las operaciones son los de siempre. Cada símbolo nuevo se explica la primera vez que aparece, y en el glosario del final encontrarás los términos con su equivalente en inglés, útil para leer fuentes en ese idioma.

Por último, una cuestión de ánimo. Mucha gente arrastra mala relación con las matemáticas por una etapa escolar en la que se memorizaban reglas sin entender por qué funcionaban. Aquí el camino es el contrario: primero la intuición, luego la definición, después el ejemplo y, por fin, el error típico. Si una regla no te convence, es una buena señal: significa que estás pidiendo la razón que la sostiene.

## Mapa del bloque

El bloque tiene veinte clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que construyen las ideas básicas: enteros, fracciones, decimales, razones, proporciones, porcentajes, potencias, raíces, orden de operaciones y estimación. La segunda, llamada profundización y transferencia, reúne otras diez que afinan, conectan y ponen a prueba lo anterior.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  E[Enteros] --> F[Fracciones]
  F --> D[Decimales]
  F --> R[Razones]
  R --> P[Proporciones]
  P --> PC[Porcentajes]
  E --> PO[Potencias]
  PO --> RA[Raíces]
  PC --> OO[Orden de operaciones]
  RA --> OO
  OO --> ES[Estimación]
  ES --> RN[Recta y orden]
  RN --> SV[Signos y valor absoluto]
  F --> EQ[Equivalencia y simplificación]
  RN --> CU[Conversión de unidades]
  PC --> PS[Porcentajes sucesivos]
  PO --> NC[Notación científica]
  D --> RD[Redondeo y cifras]
  ES --> CM[Cálculo mental]
  P --> TE[Tasas y escalas]
  RD --> CF[Exacta frente a coma flotante]
```

La primera figura es un mapa visual de las veinte clases, ordenadas tal como se estudian. La fila superior de cada fase se lee de izquierda a derecha y la flecha punteada indica que se baja a la fila siguiente. Los colores distinguen las dos fases: el ámbar es el núcleo conceptual y el azul es la profundización.

![Mapa de las veinte clases del bloque en dos fases](../../assets/diagrams/B01/01-mapa-de-clases.svg)

Fíjate en una cosa que el mapa deja ver. Los números de las clases del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que los de la profundización avanzan de uno en uno (C21 a C30). Es un detalle de la numeración heredada del programa. No indica orden de dificultad: lo que manda es la secuencia de estudio, que es la que sigue el mapa y la tabla de clases.

La segunda figura es una recta numérica. Sirve de columna vertebral conceptual del bloque, porque en ella conviven los enteros, las fracciones y los decimales. Volveremos sobre ella al hablar de la clase de recta y orden y de la de signos y valor absoluto.

![Recta numérica con enteros, fracciones, decimales y valor absoluto](../../assets/diagrams/B01/02-recta-numerica-unica.svg)

En la recta, cada número es un punto. El menos tres medios queda entre el menos dos y el menos uno. El un medio y el tres cuartos quedan entre el cero y el uno, el segundo más a la derecha. La marca del valor absoluto muestra que la distancia del menos dos al cero es dos, aunque el número sea negativo. Que la misma recta sirva para todas las escrituras es la gran idea unificadora del bloque.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B01-C01 — Enteros](B01-C01.md) | ✅ desarrollada | Diagnóstico de entrada |
| [B01-C03 — Fracciones](B01-C03.md) | ✅ desarrollada | Diagnóstico de entrada |
| [B01-C05 — Decimales](B01-C05.md) | ✅ desarrollada | Diagnóstico de entrada |
| [B01-C07 — Razones](B01-C07.md) | ✅ desarrollada | Diagnóstico de entrada |
| [B01-C09 — Proporciones](B01-C09.md) | ✅ desarrollada | Diagnóstico de entrada |
| [B01-C11 — Porcentajes](B01-C11.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C13 — Potencias](B01-C13.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C15 — Raíces](B01-C15.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C17 — Orden de operaciones](B01-C17.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C19 — Estimación](B01-C19.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C21 — Recta numérica y orden](B01-C21.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C22 — Signos y valor absoluto](B01-C22.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C23 — Equivalencia de fracciones y simplificación](B01-C23.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C24 — Conversión de unidades](B01-C24.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C25 — Porcentajes sucesivos y puntos porcentuales](B01-C25.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C26 — Notación científica](B01-C26.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C27 — Redondeo y cifras significativas](B01-C27.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C28 — Cálculo mental y control de plausibilidad](B01-C28.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C29 — Tasas por unidad y escalas](B01-C29.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
| [B01-C30 — Aritmética exacta frente a coma flotante](B01-C30.md) | 📝 ficha (por desarrollar) | Diagnóstico de entrada |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Las clases que figuran como desarrolladas en la tabla anterior son Enteros, Fracciones, Decimales, Razones y Proporciones; el resto es temario revisado cuyo desarrollo está pendiente.

### B01-C01 — Enteros

La pregunta de esta clase es cómo contamos y operamos cuando hay cosas que faltan además de cosas que sobran. Los enteros son los números sin parte fraccionaria: el cero, los positivos y los negativos. La idea central es que el signo negativo no es un adorno, sino una dirección opuesta. Quien debe diez euros y recibe cuatro sigue debiendo seis, y eso es sumar menos diez y más cuatro.

Un ejemplo breve: al dividir menos diecisiete entre cinco, el cociente es menos cuatro y el resto es tres, porque cinco por menos cuatro da menos veinte y a menos veinte hay que sumar tres para llegar a menos diecisiete. Esa es la división euclídea, que exige que el resto sea siempre cero o positivo y menor que el divisor. La clase estudia también la paridad, la divisibilidad y el máximo común divisor con el algoritmo de Euclides.

Lo que más cuesta es la regla de los signos, en especial cuando se memoriza sin entender. Menos por menos da más, pero conviene saber por qué. Esta clase está desarrollada y puedes leerla en [B01-C01](B01-C01.md). Conecta con Fracciones, porque el máximo común divisor permite simplificar, y con Recta numérica y Signos y valor absoluto, que la retoman desde otro ángulo.

### B01-C03 — Fracciones

Aquí se responde a cómo se expresa una parte de algo o el resultado de repartir en partes iguales. Una fracción tiene dos lecturas que conviene tener claras. Puede ser una parte de la unidad, como tres cuartos de una pizza. Y puede ser un cociente, como tres dividido entre cuatro. Ambas lecturas dan el mismo número, y pasar de una a otra con naturalidad es uno de los objetivos.

Un ejemplo breve: tres cuartos más cinco sextos. No se pueden sumar los numeradores sin más, porque los trozos son de distinto tamaño. Se busca un denominador común, doce, y queda nueve doceavos más diez doceavos, es decir, diecinueve doceavos. La clase trabaja la comparación de fracciones, las operaciones con ellas y los números mixtos, y enseña a comprobar los cálculos con el módulo de fracciones exactas de Python.

El tropiezo clásico es sumar numeradores con numeradores y denominadores con denominadores. Se explica por qué falla. La clase está desarrollada y está en [B01-C03](B01-C03.md). Prepara el terreno para Decimales, Razones y Equivalencia de fracciones, y depende del máximo común divisor visto en Enteros.

### B01-C05 — Decimales

La pregunta es cómo se escribe un número cuando no cae justo en un entero y queremos compararlo o calcularlo fácilmente. El sistema decimal da a cada cifra un valor según su lugar: décimas, centésimas, milésimas. La idea central es que 0,25 y la fracción un cuarto son el mismo número escrito de dos formas.

Un ejemplo breve: la fracción un séptimo, al dividirse, da un decimal que nunca termina y repite un grupo de cifras. En cambio un cuarto termina en 0,25. La clase enseña a predecir cuál de los dos casos ocurrirá mirando el denominador, y a pasar de decimal a fracción tanto en el caso finito como en el periódico. También trata la suma, la resta, la multiplicación y la división de decimales.

Lo que cuesta es comparar: 0,9 es mayor que 0,12 aunque tenga menos cifras. Otro tropiezo es colocar mal la coma al multiplicar. La clase está desarrollada: [B01-C05](B01-C05.md). Se apoya en Fracciones y alimenta Porcentajes, Redondeo y Aritmética exacta frente a coma flotante.

### B01-C07 — Razones

Esta clase responde a cómo se comparan dos cantidades. Hay dos formas de hacerlo. La comparación aditiva pregunta cuánto más, y la multiplicativa pregunta cuántas veces. La razón pertenece a la segunda familia y se escribe de tres maneras: con dos puntos, como fracción o con la expresión «por cada».

Un ejemplo breve: en un grupo de quince personas hay nueve que estudian y seis que trabajan. La razón de quienes estudian respecto a quienes trabajan es nueve a seis, que simplificada es tres a dos. Es una razón parte-parte. La razón de quienes estudian respecto al total es nueve a quince, que es tres a cinco, una razón parte-total. Confundir ambos tipos es el error más frecuente.

También se estudia cómo repartir una cantidad según una razón. La clase está desarrollada: [B01-C07](B01-C07.md). Conecta con Fracciones, porque una razón se manipula como fracción, y desemboca en Proporciones, Porcentajes y Tasas por unidad.

### B01-C09 — Proporciones

La pregunta es cuándo dos razones son iguales y qué podemos deducir de ello. Una proporción afirma que dos razones coinciden. La idea central es la proporcionalidad: si una cantidad se duplica y la otra también, la relación es directa; si una se duplica y la otra se reduce a la mitad, es inversa; y hay relaciones que no son proporcionales en absoluto.

Un ejemplo breve: si seis operarios terminan una obra en ocho días, cuatro operarios necesitarán doce días, porque el producto de operarios por días se mantiene en cuarenta y ocho. Es una regla de tres inversa. La clase enseña a distinguir cuándo usar la directa y cuándo la inversa, y a comprobar el resultado por un segundo camino. Termina con un uso que importa mucho en este programa: pasar de una frecuencia observada en una muestra a una cantidad esperada en una población, dejando claro qué se supone.

Lo que cuesta es aplicar una regla de tres sin preguntarse si la relación es realmente proporcional. La clase está desarrollada: [B01-C09](B01-C09.md). Sigue a Razones y abre Porcentajes, Tasas por unidad y escalas, y Conversión de unidades.

### B01-C11 — Porcentajes

Responde a cómo se expresa una parte como si el total valiera cien. Un porcentaje es una fracción con denominador cien, y por eso se pueden usar todas las herramientas de fracciones y decimales. La idea central es que un porcentaje siempre es porcentaje de algo: sin saber de qué cantidad, la cifra no significa nada.

Un ejemplo breve: el quince por ciento de doscientos cuarenta son treinta y seis. Un descuento del quince por ciento deja un precio de doscientos cuatro, y un recargo del quince por ciento lo sube a doscientos setenta y seis. Se estudian el cálculo de la parte, el cálculo del total a partir de la parte y la variación porcentual.

Lo que más cuesta es decidir cuál es la base de la comparación. Dos personas pueden decir cosas distintas con el mismo porcentaje si parten de bases diferentes. Conecta con Proporciones, con Decimales, y es la puerta de entrada a Porcentajes sucesivos y puntos porcentuales.

### B01-C13 — Potencias

La pregunta es cómo escribir de forma corta una multiplicación repetida y qué ocurre al combinarlas. Una potencia como dos elevado a diez significa multiplicar diez veces el número dos, y vale mil veinticuatro. La idea central es que las reglas de las potencias, como sumar exponentes al multiplicar, son consecuencia directa de contar factores.

Un ejemplo breve: dos elevado a menos tres vale un octavo, es decir, 0,125. Los exponentes negativos no producen números negativos, sino inversos. Y cualquier número distinto de cero elevado a cero vale uno, que es una convención que mantiene coherentes las reglas. También se estudia cómo cambia el valor cuando la base es negativa: menos dos al cubo es menos ocho, y menos dos a la cuarta es dieciséis.

Cuesta distinguir el cuadrado de un negativo del negativo de un cuadrado, y creer que el exponente multiplica la base. Conecta con Enteros, abre Raíces y Notación científica y da forma al crecimiento que veremos en bloques posteriores.

### B01-C15 — Raíces

Responde a la operación inversa de la potencia: qué número, elevado a cierto exponente, da el valor que tengo. La raíz cuadrada de cien es diez porque diez al cuadrado es cien. La idea central es que la raíz también puede escribirse como potencia con exponente fraccionario, lo que unifica ambas ideas.

Un ejemplo breve: la raíz cúbica de veintisiete es tres. La raíz cuadrada de dos, en cambio, no es un número que termine ni se repita: vale aproximadamente 1,41421356, y al elevarla al cuadrado un ordenador devuelve algo muy cercano a dos pero no exactamente dos. Ese detalle anticipa la última clase del bloque, donde se explica por qué.

Cuesta aceptar que haya números que no son fracciones y que, aun así, tienen un lugar en la recta. También se trabaja a estimar una raíz entre dos enteros consecutivos. Conecta con Potencias, Estimación y Aritmética exacta frente a coma flotante.

### B01-C17 — Orden de operaciones

La pregunta es cómo ponerse de acuerdo en el significado de una expresión escrita. Sin una convención, la expresión ocho menos dos por tres al cuadrado podría leerse de varias maneras. El acuerdo general es resolver primero los paréntesis, después las potencias y raíces, luego multiplicaciones y divisiones de izquierda a derecha, y por último sumas y restas.

Un ejemplo breve: ocho menos dos por tres al cuadrado da menos diez, porque primero va el cuadrado, que es nueve, luego dos por nueve, que es dieciocho, y por último ocho menos dieciocho. Con paréntesis, seis por nueve da cincuenta y cuatro. Un solo paréntesis cambia el resultado entero.

Lo que cuesta es el criterio de «izquierda a derecha» en las operaciones del mismo nivel y las divisiones seguidas de paréntesis. Una expresión como cuarenta y ocho entre dos por nueve más tres puede leerse mal con facilidad, y la clase insiste en escribirla de forma que no deje dudas. Reúne lo visto en las clases anteriores y es imprescindible para leer fórmulas más adelante.

### B01-C19 — Estimación

Responde a qué hacer antes de calcular para saber si una respuesta es razonable. Estimar no es adivinar: es redondear con criterio para obtener un orden de magnitud. La idea central es que una estimación acota el resultado y detecta errores gruesos, como una coma desplazada.

Un ejemplo breve: para multiplicar 48 por 52 se puede pensar en cincuenta por cincuenta, que da dos mil quinientos, y el resultado exacto, dos mil cuatrocientos noventa y seis, queda muy cerca. Si una cuenta te diera veinticinco mil, sabrías de inmediato que algo falló. La clase presenta varias estrategias: redondear a cifras cómodas, compensar errores y usar cotas por arriba y por abajo.

Cuesta porque da la sensación de ser «hacer trampa» frente al cálculo exacto. Es lo contrario: quien estima sabe qué esperar. Cierra el núcleo conceptual y es el puente hacia Cálculo mental y Redondeo y cifras significativas.

### B01-C21 — Recta numérica y orden

La pregunta es cómo ordenar números de tipos distintos sin convertirlos todos a lo mismo. La recta numérica coloca cada número en un punto, y la regla es sencilla: a la derecha está lo mayor y a la izquierda lo menor. Con ella se comparan enteros, fracciones y decimales en una sola imagen, como la figura del mapa del bloque.

Un ejemplo breve: ¿qué es mayor, siete octavos o cinco sextos? En decimales son 0,875 y 0,8333, así que gana siete octavos. Con productos cruzados se llega a lo mismo: siete por seis son cuarenta y dos, y cinco por ocho son cuarenta. La clase enseña a elegir el método más cómodo según los números, y a dividir un tramo de la recta en partes iguales para situar fracciones.

Lo que cuesta es ordenar negativos: menos cinco es menor que menos dos, aunque «cinco» sea más grande que «dos». Conecta con Enteros, Fracciones y Decimales, y prepara Signos y valor absoluto.

### B01-C22 — Signos y valor absoluto

Responde a la diferencia entre «dónde está» un número y «a qué distancia está del cero». El valor absoluto de un número es esa distancia, así que nunca es negativo. El valor absoluto de menos siete y el de siete son ambos siete. La idea central es que el signo da la dirección y el valor absoluto da el tamaño.

Un ejemplo breve: la diferencia entre las temperaturas de tres y menos diez grados es de trece grados, y se calcula como el valor absoluto de tres menos menos diez. Escribir la distancia con valor absoluto evita preguntarse cuál de los dos números va primero. También se revisa cómo los signos se combinan en sumas y restas largas, para no perder ninguno por el camino.

Cuesta creer que el valor absoluto «quite el signo» sin más: el valor absoluto de una expresión como tres menos diez es siete, no tres menos diez con los signos cambiados. Conecta con Recta numérica y orden y con Enteros, y es la base de la idea de error absoluto, que aparece al estimar y redondear.

### B01-C23 — Equivalencia de fracciones y simplificación

La pregunta es cuándo dos fracciones distintas representan el mismo número y cómo escribirlo de la forma más compacta. Dos fracciones son equivalentes si al multiplicar en cruz dan lo mismo. Simplificar significa dividir numerador y denominador por un mismo factor hasta que no se pueda más, y se hace de golpe dividiendo por el máximo común divisor.

Un ejemplo breve: ciento ochenta y seis entre doscientos cincuenta y dos parece intratable, pero el máximo común divisor es seis y la fracción se reduce a treinta y uno entre cuarenta y dos. Con el algoritmo de Euclides se encuentra ese seis sin factorizar. La clase también muestra por qué la fracción irreducible es única, de modo que sirve como «forma oficial» para comparar.

Lo que cuesta es simplificar términos sueltos de una suma, como tachar un tres en numerador y denominador cuando no es factor común. Retoma el trabajo de Fracciones y el máximo común divisor de Enteros, y es la herramienta que mantiene limpias las probabilidades que se calculen después.

### B01-C24 — Conversión de unidades

Responde a cómo pasar una medida de una unidad a otra sin perder su significado. La idea central es que un factor de conversión es una razón igual a uno: mil metros son un kilómetro, de modo que multiplicar por una cosa o por la otra no cambia la cantidad, solo su ropaje.

Un ejemplo breve: noventa kilómetros por hora equivalen a veinticinco metros por segundo, porque se multiplica por mil metros por kilómetro y se divide entre tres mil seiscientos segundos por hora. Si las unidades se escriben junto a los números y se cancelan como si fueran factores, el cálculo se revisa solo. La clase enseña ese método de «cancelar unidades» y lo usa con longitudes, tiempos, masas y velocidades.

Cuesta saber si hay que multiplicar o dividir, y es habitual invertir el factor. La pista es mirar si el resultado debería ser un número mayor o menor. Depende de Proporciones y de Razones, y lleva directamente a Tasas por unidad y escalas y a Notación científica.

### B01-C25 — Porcentajes sucesivos y puntos porcentuales

La pregunta es qué pasa cuando varios cambios porcentuales se encadenan, y cómo no confundir un cambio relativo con una diferencia entre porcentajes. La idea central es que los porcentajes no se suman: se multiplican los factores. Subir un veinte por ciento equivale a multiplicar por 1,2, y bajar un veinte por ciento equivale a multiplicar por 0,8.

Un ejemplo breve: una cantidad de cien que sube un veinte por ciento y luego baja un veinte por ciento no vuelve a cien, sino que queda en noventa y seis, porque uno coma dos por cero coma ocho da cero coma noventa y seis. Por otro lado, si un indicador pasa del diez al quince por ciento, ha subido cinco puntos porcentuales, pero en términos relativos ha crecido un cincuenta por ciento. Son dos afirmaciones distintas y ambas son correctas.

Lo que cuesta es detectar las frases engañosas que mezclan ambas ideas. Es una clase pensada para leer con ojo crítico titulares y cifras. Parte de Porcentajes y de Decimales, y se encontrará de nuevo cuando se hable de riesgos relativos y absolutos.

### B01-C26 — Notación científica

Responde a cómo escribir números muy grandes o muy pequeños sin perderse entre ceros. Un número en notación científica se escribe como un número entre uno y diez multiplicado por una potencia de diez. Es la aplicación directa de las potencias, y permite ver el orden de magnitud a simple vista.

Un ejemplo breve: 0,000045 se escribe como 4,5 por diez a la menos cinco. Multiplicarlo por veinte millones, es decir, por dos por diez a la siete, da novecientos, porque 4,5 por 2 es 9 y las potencias suman exponentes. La clase enseña a mover la coma contando lugares, a operar con las potencias y a comparar magnitudes mirando solo el exponente.

Cuesta recordar el signo del exponente: mover la coma a la derecha produce exponente negativo. Conecta con Potencias, con Estimación y con Redondeo, porque la parte «entre uno y diez» es la que lleva las cifras significativas. Es útil en especial para entender probabilidades diminutas.

### B01-C27 — Redondeo y cifras significativas

La pregunta es cuántas cifras de un resultado merecen ser creídas y cómo recortar las demás sin engañar. Redondear es sustituir un número por otro cercano con menos cifras. Las cifras significativas son las que aportan información sobre la precisión de la medida. La idea central es que un resultado no puede ser más preciso que los datos con los que se calculó.

Un ejemplo breve: pi vale 3,14159 con cinco decimales, y con dos queda en 3,14. Hay una sutileza notable: en Python, redondear a dos decimales el número 2,675 da 2,67 y no 2,68, porque el ordenador guarda 2,675 como un valor ligeramente menor, 2,67499999999999982. Con el mismo programa, el redondeo de 0,5, 1,5 y 2,5 da cero, dos y dos, porque aplica la regla de redondear al par más cercano cuando hay empate. La clase explica estas convenciones.

Cuesta redondear en pasos intermedios, porque el error se acumula. La regla práctica es redondear solo al final. Se apoya en Decimales y Notación científica, y desemboca en Aritmética exacta frente a coma flotante.

### B01-C28 — Cálculo mental y control de plausibilidad

Responde a cómo hacer cuentas razonables sin papel y, más aún, cómo saber si un resultado tiene sentido. La idea central es que el cálculo mental no es una exhibición de rapidez, sino un conjunto de atajos basados en propiedades: descomponer, compensar, redondear y volver.

Un ejemplo breve: para calcular el quince por ciento de doscientos cuarenta se toma el diez por ciento, que son veinticuatro, y se le añade la mitad de eso, doce, y resulta treinta y seis. Se verifica con la cuenta exacta y coincide. El control de plausibilidad completa la idea: un precio con descuento no puede ser mayor que el original, y una probabilidad no puede superar el cien por cien.

Lo que cuesta es hacerse el hábito de preguntarse «¿tiene sentido?» antes de dar una respuesta por buena. Reúne casi cuanto se vio antes y consolida Estimación. Es el tipo de reflejo que más protege frente a errores de copia, de unidad o de decimal en un modelo.

### B01-C29 — Tasas por unidad y escalas

La pregunta es cómo comparar cosas de distinto tamaño. Una tasa por unidad divide una cantidad entre otra para obtener «cuánto por cada uno»: euros por kilo, kilómetros por litro, casos por cada mil personas. Una escala es una razón fija entre un dibujo y la realidad, como uno a cincuenta mil en un mapa.

Un ejemplo breve: si un envase de cuatro cientos gramos cuesta tres euros con sesenta, el kilo sale a nueve euros, y otro de seiscientos gramos a cinco euros con cuarenta sale exactamente igual. Comparar precios totales habría engañado; comparar tasas por unidad no. En las escalas, un centímetro del mapa a escala uno a cincuenta mil representa cincuenta mil centímetros, es decir, medio kilómetro.

Cuesta elegir la unidad adecuada para la tasa, porque «por mil habitantes» o «por cien mil» cambia la lectura. Se apoya en Razones, Proporciones y Conversión de unidades, y es la antesala de los conceptos de frecuencia y de tasa que aparecerán en estadística.

### B01-C30 — Aritmética exacta frente a coma flotante

Responde a por qué un ordenador puede dar un resultado distinto del que obtienes a mano. Los ordenadores guardan la mayoría de los decimales en binario con un número limitado de cifras, y muchos decimales sencillos, como 0,1, no tienen una representación binaria exacta. La idea central es que la computación es aproximada salvo que se usen herramientas exactas.

Un ejemplo breve: en Python, la suma de 0,1 y 0,2 da 0,30000000000000004, y la comparación con 0,3 resulta falsa. Si se usan fracciones exactas, un décimo más dos décimos da tres décimos, sin sorpresas. Y el módulo de decimales permite trabajar con cifras decimales controladas. La clase enseña cuándo la diferencia importa y cuándo es un detalle irrelevante, y cómo comparar con una tolerancia en vez de con igualdad exacta.

Cuesta aceptar que una máquina «se equivoque». No se equivoca: aproxima con una regla fija. Cierra el bloque y enlaza con Raíces, Decimales, Redondeo y Fracciones. Será esencial cuando se simulen experimentos aleatorios.

## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las veinte clases. Conviene entenderlas bien porque, una vez que las tienes, cada clase nueva es una variación sobre ellas.

### Un número, muchas escrituras

El mismo número puede aparecer como fracción, como decimal, como porcentaje o como razón. Un cuarto, 0,25, el veinticinco por ciento y la razón uno a cuatro respecto del total son cuatro escrituras de una misma cantidad. Casi la totalidad del bloque consiste en aprender a pasar de una a otra y a elegir la más cómoda para cada pregunta.

Piensa en una misma ciudad vista en un mapa, en una foto aérea y en una guía de calles. Es la misma ciudad, pero cada vista sirve para una tarea. Los porcentajes sirven para comparar, las fracciones para calcular exacto y los decimales para medir y usar calculadoras. El límite de la analogía es que, a diferencia de las vistas de una ciudad, las escrituras de un número se pueden convertir entre sí con reglas exactas, aunque a veces con un coste: un tercio es una fracción sencilla pero un decimal que no termina.

### Multiplicativo frente a aditivo

Hay dos formas de comparar. Una resta y la otra divide. Si un grupo tiene doce personas y otro seis, el primero tiene seis más que el segundo, y también tiene el doble. La primera frase es aditiva y la segunda multiplicativa. Las razones, las proporciones, los porcentajes y las tasas pertenecen a la familia multiplicativa.

Saber en qué familia estás evita muchos errores. Un porcentaje de aumento es multiplicativo: sube por un factor. Una diferencia de temperaturas es aditiva: se resta. Cuando se mezclan, aparecen los problemas clásicos, como creer que subir un veinte por ciento y bajar un veinte por ciento deja el precio como estaba. No es así, porque los factores uno coma dos y cero coma ocho se multiplican y el producto es cero coma noventa y seis.

### Factor de conversión como razón igual a uno

Una razón como «mil metros por kilómetro» es un modo de escribir el número uno. Multiplicar por uno no cambia nada, pero cambia las unidades. Con esa idea se convierten unidades, se pasan escalas y se transforman porcentajes en factores. Es una de las ideas más rentables del bloque porque convierte un asunto que parece de memoria en una cuestión de álgebra de unidades.

El método práctico es escribir la razón de modo que la unidad que quieres eliminar quede arriba en un lado y abajo en el otro. Entonces se cancelan y lo que sobra es la unidad buscada. Si no sobra lo que esperabas, hay que dar la vuelta al factor.

### Orden de magnitud

Antes de preguntar cuánto es exactamente, conviene preguntar cuántos ceros tiene. El orden de magnitud es la potencia de diez más cercana al número. Dice si estamos hablando de miles, de millones o de millonésimas. Es lo primero que se mira en la estimación, lo que expresa la notación científica y lo que se pierde cuando una coma se desplaza.

Una analogía: es como saber si un viaje dura minutos, horas o días. La duración exacta importa después, pero equivocarse de escala es un error de otra categoría. El límite está en que dos números del mismo orden de magnitud pueden diferir en más de tres veces, de modo que no sirve para decidir finezas.

### Exactitud y aproximación

Hay cálculos exactos, como trabajar con fracciones, y cálculos aproximados, como la mayor parte de lo que hace una calculadora con decimales. Ninguno es mejor en abstracto. La exactitud tiene un costo en comodidad y en velocidad, y la aproximación tiene un costo en confianza. La habilidad que se entrena es saber cuándo aceptar la aproximación y cuánto error cabe.

Esta idea reaparece al redondear, al usar notación científica, al estimar y al comparar con tolerancia en la clase final. Conviene decir siempre con cuántas cifras se trabaja y por qué. Un resultado de cálculo sin esa información es como una medida sin unidad.

### Convenciones: lo que se acuerda y lo que se demuestra

No cada cosa en matemáticas se deduce. El orden de operaciones, la elección de redondear al par cuando hay empate o escribir el resto de una división siempre no negativo son acuerdos que se toman para que todos lean lo mismo. En cambio, que la suma de fracciones necesite un denominador común, o que el máximo común divisor se encuentre con el algoritmo de Euclides, se demuestra.

Distinguir una cosa de la otra ayuda a estudiar. Los acuerdos se recuerdan y se respetan; las demostraciones se entienden y se reconstruyen. Cuando una regla parece caprichosa, pregunta si es convención o es consecuencia.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: máximo común divisor y combinación entera

Queremos el máximo común divisor de 252 y 198. El algoritmo de Euclides divide y se queda con el resto.

Paso 1: 252 dividido entre 198 da cociente 1 y resto 54. Paso 2: 198 entre 54 da cociente 3 y resto 36. Paso 3: 54 entre 36 da cociente 1 y resto 18. Paso 4: 36 entre 18 da cociente 2 y resto 0. El último resto distinto de cero es 18, que es el máximo común divisor.

Una consecuencia curiosa es que 18 se puede escribir como una combinación de 252 y 198: 4 por 252 menos 5 por 198 es 1008 menos 990, o sea 18. Para simplificar la fracción 198 sobre 252, se divide cada término entre 18 y queda 11 sobre 14. La comprobación en Python con la función de máximo común divisor da 18 y la fracción exacta da 11/14.

```python
from math import gcd
from fractions import Fraction
print(gcd(252, 198), 4*252 - 5*198, Fraction(198, 252))
```

### Ejemplo 2: sumar fracciones y compararlas con decimales

Calculemos tres cuartos más cinco sextos. Los denominadores son 4 y 6. Un múltiplo común es 12. Tres cuartos equivalen a 9 doceavos y cinco sextos a 10 doceavos. La suma es 19 doceavos, que ya es irreducible porque 19 es primo y no divide a 12.

Para ver el tamaño, 19 entre 12 es 1,58333 en decimales, un poco más que uno y medio. Eso concuerda con la estimación: tres cuartos son casi uno, cinco sextos son casi uno, y la suma debía quedar algo por debajo de dos. Salió uno coma cincuenta y ocho, que es coherente, porque ambos sumandos son menores que uno.

Una segunda comprobación: siete doceavos menos un tercio es un cuarto. Se pasa un tercio a cuatro doceavos, se resta y queda tres doceavos, que simplificados dan un cuarto. El módulo de fracciones lo confirma y devuelve exactamente 19/12 para la primera cuenta y 1/4 para la segunda.

### Ejemplo 3: porcentajes encadenados

Una tienda sube el precio de un artículo de cien euros un veinte por ciento y, más tarde, lo rebaja un veinte por ciento. ¿Cuánto cuesta al final?

Primero el factor de la subida: uno más veinte sobre cien, es decir, 1,2. Cien por 1,2 son ciento veinte. Luego el factor de la rebaja: uno menos 0,2, es decir, 0,8. Ciento veinte por 0,8 son noventa y seis. El precio final es noventa y seis euros, cuatro menos que el inicial. El factor total es 1,2 por 0,8, que vale 0,96, y por eso el cambio conjunto es una bajada del cuatro por ciento, no cero.

Si el orden se invierte, rebajar primero y subir después, el resultado es el mismo: la multiplicación es conmutativa. Y si en lugar de subir y bajar un veinte se sube un cincuenta y se baja un cincuenta, el resultado es setenta y cinco, no cien. Cuanto mayores son los porcentajes, mayor es la pérdida. Compruébalo con una subida de un veinticinco por ciento seguida de una bajada de un veinte: cien por 1,25 por 0,8 da exactamente cien, porque 1,25 es el inverso de 0,8.

### Ejemplo 4: una regla de tres inversa

Seis operarios terminan un trabajo en ocho días. ¿Cuántos días tardarán cuatro operarios, si todos trabajan al mismo ritmo?

Primero hay que decidir si la relación es directa o inversa. Con menos operarios se necesitan más días, de modo que es inversa. Lo que se mantiene es el trabajo total, medido en operarios por día: seis por ocho son cuarenta y ocho. Con cuatro operarios, cuarenta y ocho dividido entre cuatro da doce días. Para tres operarios saldrían dieciséis días.

La comprobación por otro camino: si los operarios bajan de seis a cuatro, es decir, a dos tercios, el tiempo debe multiplicarse por tres medios. Ocho por tres medios son doce. Coinciden. Una advertencia honesta: esta regla supone que el ritmo de todos es el mismo y que no se estorban unos a otros, lo cual rara vez es exacto en la vida real.

### Ejemplo 5: lo que hace el ordenador con 0,1 más 0,2

En Python, 0,1 más 0,2 da 0,30000000000000004, y la comparación con 0,3 devuelve falso. Con fracciones, un décimo más dos décimos da tres décimos, y la comparación es verdadera.

```python
from fractions import Fraction as F
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
print(F(1, 10) + F(2, 10), F(1, 10) + F(2, 10) == F(3, 10))
```

La explicación es que 0,1 no tiene representación binaria finita, igual que un tercio no tiene representación decimal finita. El ordenador guarda el valor más cercano posible, y las pequeñas diferencias se acumulan. La diferencia es del orden de diez elevado a menos dieciséis, irrelevante para casi cualquier uso, pero decisiva si se pregunta por igualdad exacta. La salida práctica es comparar con tolerancia o usar aritmética exacta.

### Ejemplo 6: convertir una velocidad

Un coche va a noventa kilómetros por hora. ¿Cuántos metros recorre por segundo? Se escribe la cadena de factores: noventa kilómetros por hora, por mil metros por kilómetro, por una hora entre tres mil seiscientos segundos. Los kilómetros se cancelan, las horas se cancelan y queda metros por segundo. El cálculo es noventa mil entre tres mil seiscientos, que da veinticinco.

Se revisa que el resultado sea plausible: un coche a noventa kilómetros por hora recorre una cuarta parte de un kilómetro cada diez segundos, y veinticinco metros por segundo en diez segundos son doscientos cincuenta metros. Es consistente. Y si se hace el camino inverso, veinticinco metros por segundo por 3,6 dan noventa kilómetros por hora.

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten. Reconocerlos con antelación es la mejor vacuna.

El primero es sumar fracciones sumando numeradores y denominadores por separado, de modo que un medio más un medio daría dos cuartos, que es un medio. La suma de dos mitades debe ser un entero. La forma de detectar el fallo es la estimación: la suma de dos números positivos no puede ser menor que cada sumando.

El segundo es creer que más cifras decimales significa mayor valor. El 0,9 es mayor que el 0,12. Se evita alineando las cifras por lugares o mirando la recta numérica.

El tercero es la regla de los signos aplicada a ciegas. Menos por menos da más, pero menos tres más menos dos es menos cinco, porque ahí se suma y no se multiplica. Cuando tengas dudas, vuelve a la deuda y la ganancia.

El cuarto es sumar porcentajes de bases distintas. Un descuento del diez por ciento y otro del veinte no suman treinta, sino que dan un factor de 0,9 por 0,8, es decir, 0,72, un descuento total del veintiocho por ciento. La clase de porcentajes sucesivos se dedica por completo a esto.

El quinto es confundir un cambio relativo con puntos porcentuales. Pasar del diez al quince por ciento es una subida de cinco puntos porcentuales y de un cincuenta por ciento en términos relativos. Un titular puede decir cualquiera de las dos cosas, y conviene saber cuál.

El sexto es aplicar una regla de tres directa cuando la relación es inversa. Más operarios implican menos días, no más. Ante la duda, pregúntate qué se mantiene constante.

El séptimo es la precedencia de operaciones mal leída. Ocho menos dos por tres es dos, y no dieciocho. Y en cuarenta y ocho entre dos por doce, el orden de izquierda a derecha da 288, y no dos, que es lo que resultaría de dividir entre el producto de dos por doce. Ante la ambigüedad, añade paréntesis.

El octavo es redondear demasiado pronto. Si redondeas en cada paso, los errores se acumulan y el resultado final puede desviarse más de lo esperado. Se guardan todas las cifras y se redondea al final.

El noveno es creer que el ordenador es exacto. Una calculadora o un programa trabaja con aproximaciones binarias de la mayoría de los decimales. La diferencia es pequeña, pero obliga a no comparar con igualdad exacta números calculados.

El décimo es hacer una cuenta sin la menor idea de cuánto debería dar. Sin estimación previa, un error de coma o de unidad pasa inadvertido. Un buen hábito es escribir antes la respuesta aproximada.

Y un último malentendido más general: pensar que la aritmética es un tema «para pasar» y no para entender. Cada una de estas confusiones se arrastra después a probabilidades, donde un fallo de porcentaje o de fracción cambia una conclusión entera.

## Glosario bilingüe

- **Entero / integer**: número sin parte fraccionaria, positivo, negativo o cero.
- **Fracción / fraction**: cociente de dos enteros; también una parte de la unidad.
- **Numerador y denominador / numerator and denominator**: el número de arriba y el de abajo de una fracción.
- **Decimal / decimal**: número escrito con coma según el valor de posición de cada cifra.
- **Decimal periódico / repeating decimal**: decimal cuyas cifras se repiten sin fin.
- **Razón / ratio**: comparación multiplicativa entre dos cantidades.
- **Proporción / proportion**: igualdad entre dos razones.
- **Regla de tres / rule of three**: método para hallar un término de una proporción.
- **Porcentaje / percentage**: fracción con denominador cien.
- **Punto porcentual / percentage point**: diferencia aritmética entre dos porcentajes.
- **Potencia / power**: multiplicación repetida de una base según un exponente.
- **Raíz / root**: operación inversa de la potencia.
- **Máximo común divisor / greatest common divisor**: el mayor entero que divide a dos números.
- **Valor absoluto / absolute value**: distancia de un número al cero.
- **Notación científica / scientific notation**: número entre uno y diez por una potencia de diez.
- **Cifra significativa / significant figure**: cifra que aporta información sobre la precisión.
- **Redondeo / rounding**: sustitución de un número por otro cercano con menos cifras.
- **Orden de magnitud / order of magnitude**: potencia de diez más próxima a un número.
- **Estimación / estimation**: cálculo aproximado para acotar un resultado.
- **Coma flotante / floating point**: representación binaria aproximada de números reales en un ordenador.
- **Tasa por unidad / unit rate**: cantidad por cada unidad de otra magnitud.
- **Escala / scale**: razón fija entre una representación y la realidad.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás operar con enteros sin errores de signo, dividir con resto y calcular un máximo común divisor con el algoritmo de Euclides. Podrás sumar, restar, multiplicar y dividir fracciones y decimales, pasar de unos a otros y decidir cuándo un decimal termina y cuándo se repite.

Podrás distinguir comparaciones aditivas y multiplicativas, escribir razones sin confundir parte con total y resolver reglas de tres directas e inversas con una comprobación por un segundo camino. Podrás calcular un porcentaje, hallar un total a partir de una parte y encadenar varios cambios porcentuales sin sumarlos por error, además de distinguir un cambio relativo de uno en puntos porcentuales.

Podrás manejar potencias y raíces, leer y escribir notación científica, y evaluar una expresión respetando el orden de operaciones. Podrás convertir unidades cancelándolas, calcular tasas por unidad y leer escalas.

Y, por encima de cuanto antes, podrás controlar tus resultados: estimar antes de calcular, redondear con criterio, decidir cuántas cifras merece un dato y explicar por qué el ordenador a veces da un resultado ligeramente distinto del de la mano. Esa capacidad de desconfiar con método es lo que se llevan los bloques siguientes.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con los enteros, que nos dan los números para contar y para deber. De ahí, el máximo común divisor nos entrega la herramienta para simplificar y, con ella, las fracciones. Las fracciones desbordan a los enteros y obligan a inventar el decimal como segunda escritura.

Con fracciones y decimales en la mano, aparece la idea de comparar de forma multiplicativa: las razones. Cuando dos razones se igualan, nacen las proporciones, que a su vez justifican las reglas de tres y los porcentajes. Un porcentaje no es más que una proporción cuyo segundo término es cien.

Por otro camino, los enteros se multiplican consigo mismos y dan las potencias. Las raíces las deshacen. Con potencias, raíces, paréntesis y operaciones, hace falta un orden de lectura, y por eso llega la clase de orden de operaciones. Con esas piezas se llega a la estimación, que cierra el núcleo conceptual: ya sabemos calcular, y toca aprender a prever qué debería salir.

La segunda fase revisa el mismo material con otra mirada. La recta y el valor absoluto dan una imagen geométrica de los números. La equivalencia de fracciones y la conversión de unidades vuelven a la idea de multiplicar por uno. Los porcentajes sucesivos extienden los porcentajes y la notación científica extiende las potencias. El redondeo y el cálculo mental aplican la estimación. Las tasas y escalas aplican las proporciones. Y la última clase junta decimales, raíces y redondeo para explicar por qué las cuentas de un ordenador son aproximadas.

Si miras el mapa del principio, verás que casi cada clase de la segunda fase tiene una raíz en la primera. Eso es deliberado: se trata de que cada idea vuelva dos veces, la primera para entenderla y la segunda para usarla en situaciones donde el tamaño y el error importan.

## Debates abiertos y límites

La aritmética parece cerrada, pero tiene zonas donde no hay una única respuesta correcta. Conviene saberlo para no convertir una convención en un dogma.

Un primer asunto es el redondeo de los empates. Redondear 2,5 hacia arriba, hacia abajo o hacia el par más cercano es una decisión de convención, y distintas herramientas eligen distinto. Lo importante es declarar la regla que se usa. Un segundo asunto es la notación de la coma y el punto decimales, que depende del país y de la herramienta. Un tercero es la notación de la división, porque expresiones escritas en una línea pueden leerse de maneras diferentes si no hay paréntesis.

Hay también discusiones didácticas legítimas. ¿Conviene introducir primero las fracciones o los decimales? ¿Cuánto cálculo a mano es necesario cuando existe una calculadora? Este programa defiende que hay que calcular a mano lo suficiente para entender, y que después la herramienta sirve para comprobar, no para sustituir la comprensión. Es una postura, no una verdad indiscutible.

Cabe un límite que no depende de opiniones: en este bloque se trabaja con números exactos y con aproximaciones controladas. Los resultados que vengan de un ordenador con coma flotante son aproximaciones. Y las reglas de tres y las proporciones solo valen si la relación realmente es proporcional, lo que en situaciones reales rara vez se cumple por completo.

Por último, conviene una advertencia general. Los ejemplos de dinero, descuentos o precios de este bloque son ejercicios ficticios de aritmética. No son consejos financieros ni recomendaciones de ninguna clase, y cualquier norma, tasa o impuesto concreto depende de la jurisdicción, de la fecha y del texto vigente, de modo que debe consultarse en su fuente primaria cuando importe.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes clases aunque el título te suene conocido. Las clases de la segunda fase dan por sabidas las de la primera. Una buena rutina por clase tiene cinco pasos.

Primero, lee los resultados de aprendizaje y mira qué te suena y qué no. Segundo, lee la explicación sin calculadora y sin prisa, anotando las dudas. Tercero, resuelve a mano los ejemplos antes de mirar la solución. Cuarto, comprueba con el código incluido y fíjate en las diferencias. Quinto, haz la autoevaluación y vuelve a la explicación solo para lo que fallaste.

Reparte el esfuerzo con sentido. Las diez primeras clases merecen más tiempo de comprensión; las diez últimas, más tiempo de práctica con casos. Si una clase se te resiste, no insistas más de una sesión larga: avanza y regresa con la perspectiva que da la clase siguiente, porque muchas ideas se aclaran con el uso.

Usa la técnica de explicarlo en voz alta como si se lo contaras a alguien que no sabe nada. Si no puedes, falta entender algo. Mantén un cuaderno de errores donde anotes cada fallo, su causa y la forma de detectarlo. Ese cuaderno vale más que cualquier hoja de fórmulas.

Y recuerda la regla de tres hábitos: estimar antes, escribir los pasos y comprobar después. Si haces solo eso, ya estás estudiando bien. Para no obstinarse, es preferible practicar un poco cada día que mucho el fin de semana. La aritmética se afianza con repetición espaciada y con ejemplos variados, más que con maratones.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has leído o estudiado las veinte clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Calcula un máximo común divisor con Euclides, suma dos fracciones con denominadores distintos, encadena dos porcentajes y justifica el resultado, convierte una velocidad cancelando unidades, escribe un número muy pequeño en notación científica, y explica por qué en Python la suma de 0,1 y 0,2 no da exactamente 0,3. Si lo logras con calma y con comprobación, estás listo para pasar al siguiente bloque.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: solo las cinco marcadas como desarrolladas lo están en contenido, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Euclides, *Elementos*, libro VII: fuente clásica del algoritmo para el máximo común divisor. Consulta en línea no verificada de la edición concreta.
- IEEE, norma 754 sobre aritmética de coma flotante: define la representación binaria aproximada de los números reales en los ordenadores. Consulta en línea no verificada de la edición vigente.
- Documentación oficial de Python sobre los módulos de fracciones, de decimales y sobre la función de redondeo: consulta en línea no verificada de la versión usada.
- Goldberg, D., «What Every Computer Scientist Should Know About Floating-Point Arithmetic», artículo clásico sobre errores de coma flotante. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**⛔ primer bloque · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B02 Álgebra elemental →](../B02/README.md)**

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
