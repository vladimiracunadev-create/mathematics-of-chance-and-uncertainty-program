<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 02 — Álgebra elemental

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 20 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-20-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B01 Aritmética](../B01/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B03 Funciones y cálculo →](../B03/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 02 — Álgebra elemental](../../assets/diagramas/bloques/B02.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

El álgebra es el lenguaje que usamos cuando queremos hablar de números sin saber todavía cuáles son. En aritmética dices «tres más cuatro es siete». En álgebra dices «un número más cuatro es siete» y te preguntas qué número es. Ese pequeño salto, de los números concretos a los números desconocidos o variables, cambia por completo lo que se puede hacer con las matemáticas.

Este bloque recorre el álgebra elemental, la que se enseña en los últimos años de la escuela y los primeros de la universidad. Empieza con las variables y las expresiones, que son las palabras y las frases del idioma. Sigue con las ecuaciones lineales y los sistemas, que son las preguntas más sencillas que se pueden plantear con ese idioma. Continúa con las desigualdades, los polinomios, la factorización y las ecuaciones cuadráticas, que amplían el repertorio de preguntas y de herramientas. Y llega a las funciones y a las gráficas, que permiten ver una relación entera de un vistazo en lugar de comprobarla número a número.

La segunda parte del bloque pule y amplía lo anterior. Se estudian las expresiones equivalentes y sus propiedades, las identidades notables, las ecuaciones con fracciones, los sistemas que no tienen solución o tienen infinitas, los intervalos y el valor absoluto, las inecuaciones racionales y las funciones definidas por tramos. Después aparecen dos ideas de enorme alcance: las exponenciales y los logaritmos, y su uso para describir crecimiento y decrecimiento. El bloque cierra con dos habilidades de oficio: cambiar de variable y despejar fórmulas, y revisar una ecuación mediante el análisis dimensional.

¿Por qué un programa sobre azar e incertidumbre empieza con tanto álgebra? Porque toda la teoría de la probabilidad se escribe con ella. Una probabilidad desconocida se llama $p$. Un sistema de dos ecuaciones sirve para repartir un total entre dos sucesos. Una desigualdad expresa que un riesgo no debe superar un umbral. Una exponencial describe un capital que crece con interés o una población que se reduce. Un logaritmo convierte productos en sumas y hace manejables números enormes o diminutos. Sin soltura algebraica, cada fórmula posterior se vuelve un conjuro que se copia sin entender.

La justificación del bloque en el programa es separar el lenguaje algebraico de los problemas inversos y de la interpretación gráfica. Lo explicamos con calma. El lenguaje consiste en escribir cantidades con letras y combinarlas. Los problemas inversos consisten en pedir qué valor de la letra cumple una condición. La interpretación gráfica consiste en dibujar y leer la relación. Son tres tareas distintas, y mucha dificultad con el álgebra nace de mezclarlas sin darse cuenta.

Este documento es una guía de estudio y no sustituye a las clases. Explica en lenguaje sencillo lo que se estudia en cada una, cómo se enlazan y qué se espera que domines al final. Los números de los ejemplos se han comprobado con código antes de escribirlos.

Una advertencia honesta sobre el estado del trabajo. El temario de las veintiuna clases está revisado, pero todas ellas son por ahora fichas por desarrollar: ninguna clase de este bloque está escrita todavía en su versión completa. Solo cinco clases de todo el programa, las impares del primer tramo de B01 (de B01-C01 a B01-C09), están desarrolladas. Así que lo que lees aquí es una guía honesta del temario, no el sustituto de unas clases terminadas ni una obra revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

El prerrequisito del bloque es [B01](../B01/README.md), la aritmética. Y no es un trámite. El álgebra se apoya en la aritmética de tres maneras muy concretas.

La primera es que las reglas del álgebra son las de la aritmética, solo que escritas con letras. Cuando se afirma que $a(b+c) = ab + ac$, se está generalizando algo que ya viste con números: tres por la suma de dos y cuatro es tres por dos más tres por cuatro. Quien tiene clara la aritmética ve en el álgebra una taquigrafía. Quien no la tiene ve un juego de símbolos sin sentido.

La segunda es que el álgebra usa a cada paso las fracciones, los porcentajes, las potencias, las raíces y el orden de las operaciones. Resolver una ecuación con fracciones exige sumar fracciones. Plantear un crecimiento exige entender el factor multiplicativo de un porcentaje. Leer una fórmula exige respetar la jerarquía de las operaciones. Todo eso se estudió en B01.

La tercera es el hábito de control. En aritmética se aprendió a estimar antes de calcular y a comprobar después. En álgebra ese hábito se vuelve oro: una solución de una ecuación se verifica sustituyéndola, y un resultado se juzga mirando si tiene el tamaño y las unidades que debe.

Hay también razones hacia delante. Los bloques siguientes del programa usan sin avisar la manipulación de expresiones, la resolución de ecuaciones y la lectura de gráficas. Más adelante, al hablar de modelos de probabilidad, aparecerán sumas de muchos términos, desigualdades entre cantidades y funciones que dependen de un parámetro. Si el álgebra no está firme, cada una de esas ideas obliga a detenerse a reparar algo.

Piensa en un taller. B01 es el banco de trabajo con sus herramientas básicas: la regla, la escuadra, la sierra. B02 enseña a construir con ellas piezas más complejas y, sobre todo, a leer planos. Un plano es una expresión algebraica del objeto que se quiere hacer, y entenderlo permite construir cosas que ninguna herramienta suelta construiría por sí sola. La analogía tiene un límite: un plano describe un solo objeto, mientras que una fórmula algebraica describe toda una familia de casos, uno por cada valor de las letras.

## Antes de empezar

Necesitas lo que cubre la aritmética: operar con enteros y fracciones, entender porcentajes, saber qué es una potencia y respetar el orden de las operaciones. Si algo de eso te tambalea, repasa antes las clases de B01 que lo cubren. No hace falta saber nada de álgebra de antemano.

Tres hábitos te acompañarán durante todo el bloque. El primero es escribir cada paso, uno debajo de otro, con el signo igual alineado. El segundo es comprobar siempre la solución sustituyéndola en la ecuación original. El tercero es preguntarte, antes de resolver, qué tipo de resultado esperas: ¿un número?, ¿dos?, ¿un intervalo?, ¿ninguno?

Sobre la notación. Las letras se escriben en cursiva dentro de las fórmulas, por ejemplo $x$, $y$, $a$, $b$. Se acostumbra a usar las últimas del alfabeto ($x$, $y$, $z$) para las incógnitas, es decir, para lo que se busca, y las primeras ($a$, $b$, $c$) para los parámetros, es decir, números que se suponen conocidos aunque no se diga cuáles. Cuando dos letras o un número y una letra van juntos, como en $3x$, se sobreentiende un producto. El signo igual indica que dos expresiones valen lo mismo. El signo de desigualdad, como $<$ o $\le$, indica que una es menor o menor o igual que la otra. En el texto, la coma separa la parte decimal, como en español; en el código, el punto.

Python aparece como cuaderno de comprobación, no como obstáculo. Los fragmentos son muy cortos. Calculan una sustitución, evalúan una fórmula o contrastan una solución. Basta con leer el resultado y compararlo con el tuyo. Si más adelante quieres un salto de nivel, existe una biblioteca de álgebra simbólica que resuelve ecuaciones por ti, pero en este bloque la idea es que lo hagas tú y uses el ordenador solo para verificar.

Un consejo de ánimo. Muchas personas guardan un mal recuerdo del álgebra porque les pidieron memorizar trucos como «lo que está sumando pasa restando» sin decirles por qué funcionan. Aquí el camino es el contrario. Cada regla viene con su razón, y la razón casi siempre es la misma: lo que hagas a un lado de una igualdad, hazlo igual en el otro lado, y la igualdad se conserva. Si una regla te parece un truco, pregunta qué razón la sostiene.

## Mapa del bloque

El bloque tiene veintiuna clases en dos fases. La primera fase, llamada núcleo conceptual, reúne diez clases: Variables, Expresiones, Ecuaciones lineales, Sistemas lineales, Desigualdades, Polinomios, Factorización, Ecuaciones cuadráticas, Funciones y Gráficas. La segunda fase, llamada profundización y transferencia, reúne once: Expresiones equivalentes y propiedades, Identidades notables, Ecuaciones con fracciones, Sistemas incompatibles e indeterminados, Intervalos y valor absoluto, Inecuaciones racionales, Funciones por tramos, Exponenciales y logaritmos, Modelos de crecimiento y decrecimiento, Cambio de variable y despeje de fórmulas, y Análisis dimensional de ecuaciones.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  V[Variables] --> EX[Expresiones]
  EX --> EL[Ecuaciones lineales]
  EL --> SL[Sistemas lineales]
  EL --> DE[Desigualdades]
  EX --> PO[Polinomios]
  PO --> FA[Factorización]
  FA --> EC[Ecuaciones cuadráticas]
  EL --> FU[Funciones]
  FU --> GR[Gráficas]
  EC --> GR
  EX --> EE[Expresiones equivalentes]
  EE --> IN[Identidades notables]
  FA --> IN
  EL --> EF[Ecuaciones con fracciones]
  SL --> SI[Sistemas incompatibles e indeterminados]
  DE --> IV[Intervalos y valor absoluto]
  IV --> IR[Inecuaciones racionales]
  EF --> IR
  GR --> FT[Funciones por tramos]
  IV --> FT
  GR --> EL2[Exponenciales y logaritmos]
  EL2 --> MC[Modelos de crecimiento]
  EE --> CV[Cambio de variable y despeje]
  CV --> AD[Análisis dimensional]
```

La primera figura es el mapa de las veintiuna clases, ordenadas como se estudian. Se lee de izquierda a derecha y de arriba abajo. El ámbar es el núcleo conceptual, de la clase uno a la diez. El azul es la profundización, de la once a la veintiuno. Al pie del mapa verás que son fichas por desarrollar: es un mapa del temario, no una colección de clases terminadas.

![Mapa de las veintiuna clases del bloque en dos fases](../../assets/diagrams/B02/01-mapa-de-clases.svg)

Hay un detalle de numeración que conviene aclarar. Los identificadores del núcleo avanzan de dos en dos (B02-C01, B02-C03, B02-C05 y así hasta B02-C19), mientras que los de la profundización avanzan de uno en uno (de B02-C21 a B02-C31). Es una herencia de cómo se numeró el programa al principio. No indica dificultad ni orden de estudio. Lo que manda es la secuencia, que es la que sigue el mapa y la tabla de clases.

La segunda figura es una gráfica que resume el espíritu del bloque. Muestra la parábola de la expresión $x^2 - 5x + 6$. Los puntos rojos donde la curva toca el eje horizontal son las soluciones de la ecuación $x^2 - 5x + 6 = 0$, que son dos y tres. El punto verde es el vértice, el punto más bajo de la curva. El punto morado es el corte con el eje vertical, que vale seis porque es lo que da la expresión cuando $x$ vale cero.

![Parábola x al cuadrado menos cinco x más seis con sus raíces y su vértice](../../assets/diagrams/B02/02-ecuacion-y-grafica.svg)

Mira cómo lo mismo se dice de dos maneras. En el lenguaje algebraico, la ecuación se factoriza como $(x-2)(x-3) = 0$ y se concluye que $x$ vale dos o tres. En el lenguaje gráfico, esas dos soluciones son los lugares donde la curva atraviesa el eje. Aprender a pasar de un idioma al otro con naturalidad es el hilo que une todo el bloque.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B02-C01 — Variables](B02-C01.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C03 — Expresiones](B02-C03.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C05 — Ecuaciones lineales](B02-C05.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C07 — Sistemas lineales](B02-C07.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C09 — Desigualdades](B02-C09.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C11 — Polinomios](B02-C11.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C13 — Factorización](B02-C13.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C15 — Ecuaciones cuadráticas](B02-C15.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C17 — Funciones](B02-C17.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C19 — Gráficas](B02-C19.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C21 — Expresiones equivalentes y propiedades](B02-C21.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C22 — Identidades notables](B02-C22.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C23 — Ecuaciones con fracciones](B02-C23.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C24 — Sistemas incompatibles e indeterminados](B02-C24.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C25 — Intervalos y valor absoluto](B02-C25.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C26 — Inecuaciones racionales](B02-C26.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C27 — Funciones por tramos](B02-C27.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C28 — Exponenciales y logaritmos](B02-C28.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C29 — Modelos de crecimiento y decrecimiento](B02-C29.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C30 — Cambio de variable y despeje de fórmulas](B02-C30.md) | 📝 ficha (por desarrollar) | B01 |
| [B02-C31 — Análisis dimensional de ecuaciones](B02-C31.md) | 📝 ficha (por desarrollar) | B01 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Todas siguen un mismo guion: la pregunta que responde, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se enlaza. Recuerda el estado real: las veintiuna clases de este bloque son fichas por desarrollar. Lo que sigue describe el temario revisado, no unas clases ya escritas ni revisadas por una persona independiente.

### B02-C01 — Variables

La pregunta de esta clase es cómo se habla de una cantidad que todavía no conocemos o que puede cambiar. Una variable es una letra que representa un número cualquiera dentro de un conjunto de valores permitidos. La idea central es que la letra no es un número misterioso, sino un hueco que se puede rellenar. Según el papel que juegue, recibe nombres distintos: incógnita, si buscamos su valor; variable, si recorre muchos valores; parámetro, si se queda fijo mientras estudiamos otra cosa.

Un ejemplo breve: una entrada de cine cuesta ocho euros. Si compras $n$ entradas, pagas $8n$ euros. La letra $n$ cambia de una compra a otra, pero la regla es siempre la misma. Con cinco entradas son cuarenta euros. Esa regla vale para todas las compras posibles y las resume en cinco símbolos.

Lo que más cuesta es aceptar que una letra puede valer cualquier cosa y que dos letras distintas pueden valer lo mismo. También confunde que la misma letra, en dos lugares de un mismo problema, represente siempre lo mismo. Esta clase prepara a Expresiones y a Funciones, donde la variable pasa de ser un hueco a ser una entrada.

### B02-C03 — Expresiones

Esta clase responde a cómo se combinan números y letras con las operaciones para formar frases matemáticas. Una expresión algebraica es una combinación de números, letras y operaciones, como $3(x+2)+x$. No afirma nada: no es verdadera ni falsa. Solo describe un cálculo que se podrá hacer cuando se conozca el valor de la letra.

Un ejemplo breve: la expresión $3(x+2)+x$ se simplifica repartiendo el tres, lo que da $3x+6+x$, y agrupando los términos semejantes, lo que da $4x+6$. Si $x$ vale cinco, la original da tres por siete más cinco, es decir, veintiséis. La simplificada da cuatro por cinco más seis, también veintiséis. Las dos escrituras valen lo mismo para cualquier valor.

Lo que suele costar es distinguir un término de un factor, y sumar solo lo que se parece: $3x$ y $x$ se suman, pero $3x$ y $3$ no. También cuesta respetar el orden de las operaciones, que se estudió en B01. Esta clase alimenta casi todas las demás, en especial Ecuaciones lineales, Polinomios y Expresiones equivalentes.

### B02-C05 — Ecuaciones lineales

La pregunta es qué valor de la incógnita hace verdadera una igualdad en la que la incógnita aparece solo elevada a la primera potencia. Una ecuación lineal tiene la forma $ax + b = c$, con $a$ distinto de cero. La idea central es la balanza: una igualdad se conserva si haces exactamente lo mismo en los dos platillos. Despejar es deshacer, en orden inverso, lo que la ecuación le hizo a la incógnita.

Un ejemplo breve: $3x + 7 = 25$. Restas siete en los dos lados y queda $3x = 18$. Divides entre tres y queda $x = 6$. Comprobamos sustituyendo: tres por seis más siete es dieciocho más siete, o sea veinticinco. Ese último paso, verificar, no es opcional.

Lo que cuesta es el paso de «trasponer» términos sin entender qué se hace en realidad, y los errores de signo al restar. Conecta hacia atrás con Variables y Expresiones, y hacia delante con Sistemas lineales, Desigualdades y Ecuaciones con fracciones, que son variaciones de la misma idea.

### B02-C07 — Sistemas lineales

Aquí se pregunta qué hacer cuando hay dos incógnitas y dos condiciones a la vez. Un sistema lineal de dos ecuaciones con dos incógnitas pide un par de valores que cumpla las dos ecuaciones simultáneamente. La idea central es que cada ecuación sola deja infinitas posibilidades, pero dos ecuaciones a la vez suelen dejar una sola. Se resuelve por sustitución, por igualación o por reducción.

Un ejemplo breve: $2x + 3y = 12$ y $x - y = 1$. De la segunda, $x = y + 1$. Sustituyes en la primera: $2(y+1) + 3y = 12$, que da $5y + 2 = 12$ y por tanto $y = 2$. Entonces $x = 3$. Compruebas en la primera: seis más seis son doce.

Cuesta elegir el método más cómodo y no perder un signo al restar ecuaciones completas. Geométricamente, cada ecuación es una recta y la solución es el punto donde se cruzan, una idea que enlaza con Gráficas. Y como no siempre se cruzan en un único punto, la clase prepara el terreno para Sistemas incompatibles e indeterminados.

### B02-C09 — Desigualdades

Esta clase responde a qué pasa cuando en lugar de «es igual a» tenemos «es mayor que» o «es menor que». Una desigualdad no tiene una solución, sino un conjunto de ellas. La idea central es que casi todas las reglas de las ecuaciones siguen valiendo, con una excepción importante: si multiplicas o divides los dos lados por un número negativo, el sentido de la desigualdad se invierte.

Un ejemplo breve: $-2x + 3 > 11$. Restas tres y queda $-2x > 8$. Al dividir entre menos dos, el signo cambia: $x < -4$. Si no lo cambiaras, concluirías que $x = -5$ no sirve cuando en realidad sí sirve: menos dos por menos cinco más tres es trece, y trece es mayor que once.

Lo que cuesta es precisamente esa inversión, y entender que la respuesta es una región de la recta numérica y no un valor. Se apoya en la recta de B01 y se prolonga en Intervalos y valor absoluto y en Inecuaciones racionales.

### B02-C11 — Polinomios

La pregunta es qué tipo de expresiones se obtienen al sumar potencias enteras de una variable multiplicadas por números. Un polinomio es una suma de términos de la forma $a x^n$ con $n$ un entero no negativo. Su grado es la mayor potencia que aparece. La idea central es que los polinomios se suman, se restan y se multiplican, y el resultado sigue siendo un polinomio.

Un ejemplo breve: multiplicar $(x+2)$ por $(x^2 - x + 3)$ da $x^3 + x^2 + x + 6$. El grado del producto, tres, es la suma de los grados de los factores, uno y dos. Con $x = 2$ el producto vale cuatro por cinco, es decir, veinte, y el polinomio desarrollado da ocho más cuatro más dos más seis, también veinte.

Lo que cuesta es multiplicar sin olvidar ningún término y ordenar los resultados. Esta clase es la base de Factorización y de Ecuaciones cuadráticas, que son su operación inversa y su caso más importante.

### B02-C13 — Factorización

Esta clase responde a cómo se descompone un polinomio en un producto de factores más sencillos. Es la operación inversa de multiplicar. La idea central es que un producto vale cero solo si algún factor vale cero. Por eso factorizar convierte una ecuación difícil en varias ecuaciones fáciles.

Un ejemplo breve: $x^2 + 7x + 12$. Buscamos dos números que sumen siete y multipliquen doce: son tres y cuatro. Así que se factoriza como $(x+3)(x+4)$. Se comprueba con $x = 1$: uno más siete más doce es veinte, y cuatro por cinco también es veinte. Las raíces de la ecuación asociada son menos tres y menos cuatro.

Lo que cuesta es que no hay un camino único: a veces se extrae un factor común, a veces se reconoce una identidad notable, a veces se busca la pareja de números. Hay polinomios que no se pueden factorizar con números enteros, y eso también es información. Conecta con Identidades notables y es el puente natural hacia Ecuaciones cuadráticas.

### B02-C15 — Ecuaciones cuadráticas

La pregunta es cómo se resuelve una ecuación donde la incógnita aparece al cuadrado. Una ecuación cuadrática tiene la forma $ax^2 + bx + c = 0$ con $a$ distinto de cero. Tiene tres rutas de solución: factorizar, completar el cuadrado o aplicar la fórmula general. La idea central es el discriminante, el número $b^2 - 4ac$, que decide cuántas soluciones reales hay: dos si es positivo, una si es cero, ninguna si es negativo.

Un ejemplo breve: $2x^2 + 3x - 2 = 0$. El discriminante es nueve más dieciséis, es decir, veinticinco, cuya raíz es cinco. Las soluciones son $x = (-3 + 5)/4 = 1/2$ y $x = (-3 - 5)/4 = -2$. Sustituyendo, ambas hacen cero la expresión.

Lo que cuesta es memorizar la fórmula sin entenderla, olvidar que hay dos soluciones o dar por buena una solución que no encaja en un problema real, como una longitud negativa. Se apoya en Factorización y se ve con claridad en Gráficas, donde la parábola corta el eje cero, una o dos veces.

### B02-C17 — Funciones

Esta clase responde a qué es una regla que asigna a cada entrada una única salida. Una función es una relación en la que cada valor de entrada produce exactamente un valor de salida. Se escribe $f(x)$ y se lee «efe de equis». La idea central es la de máquina: metes un número, aplicas la regla, sale otro número. Importan el dominio, que son las entradas permitidas, y el recorrido, que son las salidas posibles.

Un ejemplo breve: $f(x) = 2x + 1$. Si $x$ vale tres, $f(3)$ es siete. Con entradas desde menos dos hasta tres, las salidas son menos tres, menos uno, uno, tres, cinco y siete. Cada entrada tiene una sola salida, y por eso es una función.

Lo que cuesta es la notación $f(x)$, que parece un producto y no lo es, y la idea de que una función es la regla entera y no un solo valor. Parte de Variables y Expresiones, y se completa con Gráficas, Funciones por tramos y Exponenciales y logaritmos.

### B02-C19 — Gráficas

La pregunta es cómo se dibuja una función y qué se puede leer en el dibujo. La gráfica de una función es el conjunto de puntos del plano cuyas coordenadas son una entrada y su salida. La idea central es que el dibujo convierte una regla en una forma que se ve de golpe: dónde sube, dónde baja, dónde corta los ejes y dónde alcanza un extremo.

Un ejemplo breve: la recta $y = 2x + 1$ corta el eje vertical en uno, porque ese es el valor para $x = 0$, y sube dos unidades por cada unidad que avanza hacia la derecha; ese dos se llama pendiente. Corta el eje horizontal donde $2x + 1 = 0$, es decir, en $x = -1/2$.

Lo que cuesta es leer bien las escalas y no confundir la gráfica con la regla: un dibujo es una muestra finita, y la curva real continúa más allá. Se apoya en Funciones y en Ecuaciones cuadráticas, y retoma la figura de este bloque, donde la parábola se cruza con el eje en sus raíces.

### B02-C21 — Expresiones equivalentes y propiedades

Aquí se responde a cuándo dos expresiones distintas dicen lo mismo. Dos expresiones son equivalentes si dan el mismo valor para todos los valores permitidos de sus letras. La idea central es que las propiedades de la suma y del producto (conmutativa, asociativa y distributiva) son las reglas legítimas para pasar de una escritura a otra sin cambiar el valor.

Un ejemplo breve: $2(x+3) - x$ y $x + 6$ son equivalentes. Con $x = 4$, la primera da catorce menos cuatro, o sea diez, y la segunda da diez. Una comprobación con un solo valor no demuestra la equivalencia, pero un valor que falle sí demuestra que no lo son. En cambio $x^2/x$ y $x$ no son equivalentes del todo: en $x = 0$ la primera no está definida.

Lo que cuesta es distinguir «equivalente» de «parecido» y recordar que simplificar puede cambiar el conjunto de valores permitidos. Profundiza en lo visto en Expresiones y sirve de base a Identidades notables y a Cambio de variable y despeje.

### B02-C22 — Identidades notables

La pregunta es qué productos se repiten tanto que merece la pena aprenderlos de memoria con su razón. Una identidad es una igualdad que se cumple para todos los valores de las letras. Las notables son el cuadrado de una suma, el cuadrado de una diferencia y el producto de suma por diferencia. La idea central es que se pueden leer en los dos sentidos: para desarrollar y para factorizar.

Un ejemplo breve: $(a+b)^2 = a^2 + 2ab + b^2$. Con $a = 7$ y $b = 3$, el lado izquierdo es diez al cuadrado, cien, y el derecho es cuarenta y nueve más cuarenta y dos más nueve, que también suma cien. Otro uso: cincuenta y uno por cuarenta y nueve se calcula como cincuenta al cuadrado menos uno, es decir, dos mil cuatrocientos noventa y nueve.

El error típico es olvidar el término central y escribir $(a+b)^2 = a^2 + b^2$. Esta clase une Polinomios con Factorización y deja lista la técnica de completar el cuadrado de Ecuaciones cuadráticas.

### B02-C23 — Ecuaciones con fracciones

Esta clase responde a cómo se resuelve una ecuación cuando la incógnita aparece en un numerador o en un denominador. La idea central es eliminar los denominadores multiplicando todo por un múltiplo común, lo que devuelve una ecuación sin fracciones que ya sabes resolver. Si la incógnita está en el denominador, hay que vigilar que no se anule.

Un ejemplo breve: $x/2 + x/3 = 10$. El múltiplo común de dos y tres es seis. Multiplicando todo por seis queda $3x + 2x = 60$, así que $5x = 60$ y $x = 12$. Comprobamos: seis más cuatro son diez.

Lo que cuesta es multiplicar todos los términos, incluido el que no tiene fracción, y reconocer las soluciones falsas que a veces aparecen cuando se elimina un denominador con incógnita. Se apoya en las fracciones de B01 y en Ecuaciones lineales, y prepara Inecuaciones racionales.

### B02-C24 — Sistemas incompatibles e indeterminados

La pregunta es qué ocurre cuando un sistema no tiene una única solución. Hay tres casos posibles: una solución, ninguna o infinitas. Un sistema sin solución se llama incompatible; uno con infinitas, indeterminado. La idea central es geométrica: dos rectas se cruzan en un punto, son paralelas y no se tocan, o son la misma recta.

Un ejemplo breve: $x + y = 3$ junto con $2x + 2y = 8$. Si la segunda se divide entre dos queda $x + y = 4$, que contradice a la primera: ningún par puede sumar tres y cuatro a la vez. En cambio, $x + y = 3$ junto con $2x + 2y = 6$ dice dos veces lo mismo, y cualquier par que sume tres sirve.

Lo que cuesta es no asumir que todo sistema tiene respuesta única. Aparece también al interpretar un resultado absurdo, como «cero es igual a cuatro», que no es un error de cálculo sino la señal de incompatibilidad. Amplía Sistemas lineales y vuelve a Gráficas.

### B02-C25 — Intervalos y valor absoluto

Esta clase responde a cómo se nombran y se leen los conjuntos de números que forman un tramo de la recta y cómo se mide la distancia entre dos números. Un intervalo describe todos los números entre dos extremos, con corchetes si el extremo se incluye y paréntesis si no. El valor absoluto de un número es su distancia al cero; $|x - 3|$ es la distancia de $x$ a tres.

Un ejemplo breve: $|x - 3| < 2$ significa que $x$ está a menos de dos unidades de tres. Eso es el intervalo $(1, 5)$. El tres está dentro, el uno y el cinco no, y el seis está fuera.

Lo que cuesta es traducir entre la desigualdad, el intervalo y el dibujo en la recta, y recordar que $|x| = a$ puede tener dos soluciones. Retoma el valor absoluto visto en B01, se apoya en Desigualdades y es necesario para Inecuaciones racionales y Funciones por tramos.

### B02-C26 — Inecuaciones racionales

La pregunta es dónde es positivo, negativo o cero un cociente de expresiones. Una inecuación racional compara con cero una fracción cuyo numerador y denominador contienen la incógnita. La idea central es que el signo de la fracción solo puede cambiar en los puntos donde se anula el numerador o el denominador, así que se marcan esos puntos en la recta y se estudia el signo de cada tramo.

Un ejemplo breve: $(x-1)/(x+2) \ge 0$. Los puntos especiales son uno y menos dos. Para $x = -3$ el cociente es cuatro, positivo; para $x = 0$ es menos medio, negativo; para $x = 2$ es un cuarto, positivo. La solución es $x < -2$ o $x \ge 1$. Menos dos queda excluido porque anula el denominador; uno sí entra porque el cociente vale cero.

Lo que cuesta es no multiplicar por el denominador sin conocer su signo y no olvidar los puntos prohibidos. Reúne Ecuaciones con fracciones, Desigualdades e Intervalos.

### B02-C27 — Funciones por tramos

Esta clase responde a qué hacer cuando una regla cambia según en qué zona esté la entrada. Una función por tramos usa una fórmula distinta en cada región de su dominio. La idea central es que hay que decidir primero en qué tramo cae la entrada y solo entonces aplicar la fórmula.

Un ejemplo breve con una tarifa ficticia: cinco euros fijos hasta diez unidades, y a partir de ahí ochenta céntimos por cada unidad extra. Para diez unidades se pagan cinco euros; para quince, cinco más cinco por 0,8, es decir, nueve euros; para treinta, cinco más veinte por 0,8, es decir, veintiún euros. En la gráfica se ve un tramo plano seguido de una recta que sube.

Lo que cuesta es cuidar los extremos, es decir, a qué tramo pertenece el punto de cambio, y comprobar si la gráfica tiene o no un salto. Une Funciones, Gráficas y Valor absoluto, que en el fondo es una función por tramos.

### B02-C28 — Exponenciales y logaritmos

La pregunta es qué ocurre cuando la variable está en el exponente y cómo se deshace esa operación. Una función exponencial tiene la forma $a^x$: la variable está arriba, y el resultado se multiplica por la base cada vez que $x$ sube una unidad. Un logaritmo es la operación inversa: $\log_b(y)$ responde a «¿a qué exponente hay que elevar $b$ para obtener $y$?».

Un ejemplo breve: dos elevado a diez es 1.024, y por tanto el logaritmo en base dos de 1.024 es diez. El logaritmo en base diez de mil es tres, porque diez al cubo es mil. Y el logaritmo en base dos de sesenta y cuatro es seis.

Lo que cuesta es entender que un logaritmo es un exponente, no un tipo de número nuevo, y manejar sus propiedades, que convierten productos en sumas. Retoma las potencias de B01, se apoya en Funciones y Gráficas y alimenta la clase siguiente.

### B02-C29 — Modelos de crecimiento y decrecimiento

Esta clase responde a cómo se describe algo que crece o disminuye en una proporción constante en cada periodo. El modelo es $C(t) = C_0 \cdot r^t$, donde $C_0$ es la cantidad inicial, $r$ es el factor por periodo y $t$ es el número de periodos. Si $r$ es mayor que uno hay crecimiento; si está entre cero y uno, decrecimiento.

Un ejemplo breve: mil euros ficticios al cinco por ciento anual compuesto durante diez años dan $1000 \cdot 1{,}05^{10}$, que son 1.628,89 euros. El tiempo para duplicar se despeja con logaritmos: dividir el logaritmo de dos entre el de 1,05 da unos 14,2 años. Con decrecimiento, una sustancia ficticia de vida media cinco años pasa de ochenta unidades a unas quince tras doce años.

Lo que cuesta es confundir crecimiento lineal con exponencial y el porcentaje con el factor. Une Exponenciales y logaritmos con los porcentajes de B01.

### B02-C30 — Cambio de variable y despeje de fórmulas

La pregunta es cómo se reescribe un problema para que sea más sencillo o para que quede la letra que interesa aislada. Despejar una fórmula es resolver una ecuación literal, es decir, con varias letras, para dejar una sola sola a un lado. Cambiar de variable es sustituir una expresión complicada por una letra nueva para ver una estructura conocida.

Un ejemplo breve: de $C = \frac{5}{9}(F - 32)$ se despeja $F = \frac{9}{5}C + 32$. Con $C = 37$, sale $F = 98{,}6$. Y la ecuación $x^4 - 5x^2 + 4 = 0$ parece difícil, pero con $u = x^2$ queda $u^2 - 5u + 4 = 0$, una cuadrática que ya sabes resolver.

Lo que cuesta es mantener a la vista qué letra se despeja y no olvidar deshacer el cambio al final. Consolida todo lo visto de Ecuaciones y de Expresiones equivalentes, y prepara el análisis dimensional.

### B02-C31 — Análisis dimensional de ecuaciones

Esta clase responde a cómo se detecta un error en una ecuación mirando solo sus unidades. Toda magnitud física o económica tiene dimensiones, y las dos partes de una igualdad deben tener las mismas. Solo se pueden sumar cantidades de la misma clase. La idea central es que las unidades se multiplican y se dividen como si fueran letras.

Un ejemplo breve: una distancia es velocidad por tiempo. Con sesenta kilómetros por hora durante dos horas y media, las horas se cancelan y quedan 150 kilómetros. Si alguien propone «distancia igual a velocidad más tiempo», la ecuación es imposible, porque no se pueden sumar kilómetros por hora con horas.

Lo que cuesta es acordarse de revisar las unidades antes de calcular. No demuestra que un resultado sea correcto, pero descarta resultados imposibles. Cierra el bloque conectando con las conversiones de unidades de B01 y el despeje de fórmulas.

## Conceptos clave paso a paso

Antes de los ejemplos, conviene detenerse en las ideas que sostienen todo el bloque. Son pocas, y cada una reaparece con distinto disfraz en varias clases.

### La igualdad como balanza

Una ecuación es una balanza en equilibrio. Lo que hay en el platillo izquierdo pesa lo mismo que lo que hay en el derecho. Si quitas tres kilos de un lado, debes quitar tres kilos del otro, o la balanza se inclina. Todo el método de resolver ecuaciones es esa regla aplicada con paciencia: haz la misma operación en los dos lados.

De ahí sale la razón de los llamados «trucos». Cuando se dice que un sumando «pasa restando», lo que ocurre es que se resta ese mismo número en los dos lados y el que había a un lado se cancela. Cuando se dice que un factor «pasa dividiendo», se divide todo entre él. La balanza tiene un límite: no puedes multiplicar ni dividir por cero, porque entonces la operación destruye información y la igualdad deja de ser equivalente a la original.

### Equivalencia: cambiar la forma sin cambiar el valor

Dos expresiones o dos ecuaciones son equivalentes si dicen lo mismo con otras palabras. Simplificar, desarrollar, factorizar y despejar son maneras de pasar de una forma a otra equivalente. Que una forma sea mejor que otra depende de lo que quieras hacer. Para evaluar con un número concreto, la forma desarrollada suele ser cómoda. Para resolver una ecuación, la forma factorizada es la mejor, porque deja ver dónde se anula cada factor.

Hay una distinción fina que conviene aprender pronto. Comprobar con algunos valores sirve para descartar una equivalencia, pero no para probarla. Si dos expresiones difieren en un solo valor, no son equivalentes. Si coinciden en muchos, quizá lo sean, pero hace falta un argumento algebraico que lo garantice.

### Operación inversa

Casi todos los problemas del bloque tienen una dirección directa y otra inversa. Multiplicar polinomios es lo directo; factorizar es lo inverso. Elevar al cuadrado es lo directo; extraer la raíz es lo inverso. Elevar un número a un exponente es lo directo; el logaritmo es lo inverso. Calcular el valor de una función es lo directo; resolver una ecuación es buscar qué entrada produce una salida dada.

Las inversas suelen ser más difíciles y a veces tienen varias respuestas o ninguna. Por eso la raíz de un cuadrado tiene dos signos posibles, y por eso un logaritmo solo existe para números positivos. Cuando una operación inversa te sorprenda con dos soluciones o con ninguna, no es un fallo: es la naturaleza del problema.

### Una misma relación, tres lenguajes

Una relación entre cantidades puede decirse con palabras, con una fórmula y con una gráfica. «Cada entrada cuesta ocho euros» es lo mismo que $8n$ y lo mismo que una recta que pasa por el origen. El bloque insiste en que sepas viajar entre los tres. Una fórmula te da precisión. Una gráfica te da intuición, porque ves el comportamiento de golpe. Las palabras te dan el contexto y el significado.

Un buen test de comprensión es este: toma una fórmula y cuéntala con palabras, y toma una gráfica y escribe la fórmula que podría tener. Si puedes hacerlo, entiendes. Si solo manejas uno de los tres lenguajes, tu comprensión es frágil.

### Soluciones: una, ninguna o muchas

Un error muy común es creer que toda pregunta algebraica tiene exactamente una respuesta. Una ecuación lineal con una incógnita tiene normalmente una. Una cuadrática puede tener dos, una o ninguna entre los números reales. Un sistema puede tener una, ninguna o infinitas. Una desigualdad tiene casi siempre infinitas, descritas como un intervalo.

Saber cuántas respuestas esperar es parte de resolver bien. Si esperas una y obtienes dos, quizá una no encaja con el problema real, y debes descartarla con una razón. Si esperas una y obtienes «cero igual a cuatro», no te equivocaste: el problema no tiene solución, y eso también es un resultado.

### Crecimiento lineal y crecimiento exponencial

En el crecimiento lineal se suma lo mismo en cada periodo: cada hora, dos euros más. En el exponencial se multiplica por lo mismo: cada año, un cinco por ciento más del capital. Al principio se parecen, pero la exponencial acaba adelantando a cualquier recta porque cada subida se calcula sobre una cantidad cada vez mayor.

Esta diferencia explica por qué los logaritmos son tan útiles. Una cantidad que se multiplica en cada paso se convierte, al tomar logaritmos, en una cantidad que se suma en cada paso. El logaritmo traduce lo multiplicativo a lo aditivo, y eso permite aplicar de nuevo las herramientas lineales.

### Unidades como parte del significado

Un número sin unidades es casi siempre una frase a medias. «Veinte» no dice si son euros, metros o por ciento. En las ecuaciones, las unidades se comportan como letras: se multiplican, se dividen y se simplifican. Si al terminar una cuenta las unidades no son las que esperabas, el error está en alguna parte del camino. Esta disciplina, heredada de la conversión de unidades de B01, se convierte en una herramienta de control a lo largo del bloque.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel, estima antes de calcular y compara al final.

### Ejemplo 1: una ecuación lineal y su comprobación

Resolvamos $3x + 7 = 25$. Piensa primero qué esperas: si tres veces algo más siete da veinticinco, ese algo debe ser pequeño, de un solo dígito.

Paso 1: restamos siete en los dos lados. Queda $3x = 18$. Paso 2: dividimos los dos lados entre tres. Queda $x = 6$. Paso 3: comprobamos en la ecuación original: tres por seis es dieciocho, y dieciocho más siete es veinticinco. Coincide.

Una variante con fracciones: $x/2 + x/3 = 10$. Se multiplica todo por seis para quitar los denominadores y queda $3x + 2x = 60$, de donde $x = 12$. Comprobamos: doce medios son seis, doce tercios son cuatro, y seis más cuatro son diez.

```python
from fractions import Fraction
x = (25 - 7) / 3
print(x, 3 * x + 7)
y = Fraction(10) / (Fraction(1, 2) + Fraction(1, 3))
print(y, y / 2 + y / 3)
```

El programa devuelve seis y veinticinco para la primera ecuación, y doce y diez para la segunda.

### Ejemplo 2: un sistema de dos ecuaciones

Resolvamos $2x + 3y = 12$ junto con $x - y = 1$. De la segunda, $x = y + 1$. Sustituimos en la primera: $2(y + 1) + 3y = 12$. Desarrollando, $2y + 2 + 3y = 12$, es decir, $5y + 2 = 12$, y por tanto $y = 2$. Entonces $x = 3$.

Comprobación en las dos ecuaciones: dos por tres más tres por dos es seis más seis, doce; y tres menos dos es uno. Ambas se cumplen. Interpretación geométrica: las dos rectas se cruzan exactamente en el punto de coordenadas tres y dos.

Compáralo con dos casos extremos. El sistema $x + y = 3$ y $2x + 2y = 8$ es incompatible, porque la segunda equivale a $x + y = 4$. El sistema $x + y = 3$ y $2x + 2y = 6$ es indeterminado: la segunda es la primera multiplicada por dos, y cualquier pareja que sume tres vale.

```python
x, y = 3, 2
print(2 * x + 3 * y, x - y)
```

### Ejemplo 3: una cuadrática con dos caminos

Resolvamos $2x^2 + 3x - 2 = 0$. Aquí $a = 2$, $b = 3$ y $c = -2$. El discriminante es $b^2 - 4ac = 9 + 16 = 25$, positivo, así que esperamos dos soluciones reales. La raíz de veinticinco es cinco.

Aplicamos la fórmula general: $x = (-b \pm \sqrt{b^2 - 4ac}) / (2a)$. Con los valores, $x = (-3 \pm 5)/4$. Las dos soluciones son $2/4 = 1/2$ y $-8/4 = -2$.

Segundo camino, la factorización: $2x^2 + 3x - 2 = (2x - 1)(x + 2)$. Cada factor se iguala a cero: $2x - 1 = 0$ da $x = 1/2$, y $x + 2 = 0$ da $x = -2$. Los dos caminos coinciden, como debe ser. Una última comprobación sustituyendo $x = 1/2$: dos por un cuarto es un medio, más uno y medio da dos, menos dos da cero.

En la figura del bloque aparece un caso más sencillo, $x^2 - 5x + 6 = 0$, con discriminante $25 - 24 = 1$ y soluciones dos y tres, que son los puntos donde la parábola toca el eje horizontal.

```python
a, b, c = 2, 3, -2
d = b * b - 4 * a * c
print(d, (-b + d ** 0.5) / (2 * a), (-b - d ** 0.5) / (2 * a))
```

### Ejemplo 4: una inecuación y un valor absoluto

Primero la inecuación $-2x + 3 > 11$. Restamos tres: $-2x > 8$. Al dividir entre menos dos, el sentido se invierte y queda $x < -4$. Probamos un valor de la solución, $x = -5$: menos dos por menos cinco es diez, más tres es trece, y trece es mayor que once. Probamos uno que no lo es, $x = 0$: da tres, que no supera once. Todo encaja.

Ahora el valor absoluto: $|x - 3| < 2$. Significa que $x$ está a menos de dos unidades de tres. Es lo mismo que $-2 < x - 3 < 2$. Sumando tres a las tres partes queda $1 < x < 5$, el intervalo abierto $(1, 5)$. Comprobamos con cinco valores: el cero y el uno no sirven, el tres sirve, y el cinco y el seis no sirven.

Y una inecuación racional: $(x - 1)/(x + 2) \ge 0$. Se marcan en la recta los puntos uno y menos dos. Con $x = -3$ el cociente vale cuatro, con $x = -1$ vale menos dos, con $x = 0$ vale menos medio, y con $x = 2$ vale un cuarto. La solución es $x < -2$ o $x \ge 1$.

```python
f = lambda x: (x - 1) / (x + 2)
print([f(t) for t in (-3, -1, 0, 1, 2)])
print([abs(t - 3) < 2 for t in (0, 1, 3, 5, 6)])
```

### Ejemplo 5: identidades que ahorran trabajo

Calculemos cincuenta y uno por cuarenta y nueve sin multiplicar a mano. Se escribe como $(50 + 1)(50 - 1)$, que es una suma por una diferencia y vale $50^2 - 1^2$, es decir, dos mil quinientos menos uno, o sea 2.499.

Con el cuadrado de una suma: $(a + b)^2 = a^2 + 2ab + b^2$. Con $a = 7$ y $b = 3$ el lado izquierdo es $10^2 = 100$. El derecho es cuarenta y nueve más cuarenta y dos más nueve, que da cien. Si olvidaras el término central, obtendrías cuarenta y nueve más nueve, cincuenta y ocho, que es un error grande y fácil de detectar al comparar.

Para factorizar, $x^2 + 7x + 12$ se descompone buscando dos números que sumen siete y multipliquen doce. Son tres y cuatro, así que es $(x + 3)(x + 4)$. Con $x = 1$ ambas formas dan veinte, y con $x = -3$ ambas dan cero.

```python
print(51 * 49, 50**2 - 1)
print(7**2 + 2 * 7 * 3 + 3**2, (7 + 3) ** 2)
print([(t, t * t + 7 * t + 12, (t + 3) * (t + 4)) for t in (1, -3, -4)])
```

### Ejemplo 6: crecimiento, logaritmos y decrecimiento

Un capital ficticio de mil euros crece un cinco por ciento anual compuesto. El factor anual es 1,05. Tras diez años hay $1000 \cdot 1{,}05^{10}$ euros. Antes de calcular, estima: cada año sube un poco, y en diez años se acumula algo más que cincuenta por ciento. El resultado es 1.628,89 euros, coherente con la estimación.

¿Cuánto tarda en duplicarse? Hay que resolver $1{,}05^t = 2$. Aplicando logaritmos, $t = \ln 2 / \ln 1{,}05$, que da unos 14,2 años. Como comprobación, con quince años el capital sería unos 2.078,93 euros, algo por encima del doble, y con catorce algo por debajo.

Para el decrecimiento, supón una sustancia ficticia que pierde la mitad cada cinco años. De ochenta unidades iniciales quedan cuarenta a los cinco años y veinte a los diez. A los doce años, $80 \cdot 0{,}5^{12/5}$, quedan unas 15,16 unidades. Ver que el exponente puede ser fraccionario es parte de la gracia del modelo.

```python
import math
print(1000 * 1.05 ** 10, math.log(2) / math.log(1.05), 1000 * 1.05 ** 15)
print(80 * 0.5 ** (12 / 5), math.log2(64), math.log10(1000))
```

### Ejemplo 7: despejar una fórmula y vigilar las unidades

La fórmula de conversión de grados Celsius a Fahrenheit es $F = \frac{9}{5}C + 32$. Para hacer la conversión inversa, se despeja $C$. Se resta treinta y dos en los dos lados: $F - 32 = \frac{9}{5}C$. Se multiplica por cinco novenos y queda $C = \frac{5}{9}(F - 32)$. Con $C = 37$ sale $F = 98{,}6$, y con $F = 98{,}6$ se vuelve a $C = 37$. Ese viaje de ida y vuelta es una comprobación excelente.

Ahora el control de unidades. Si un coche va a sesenta kilómetros por hora durante dos horas y media, la distancia es velocidad por tiempo: $60 \text{ km/h} \cdot 2{,}5 \text{ h} = 150 \text{ km}$. Las horas del denominador y del segundo factor se cancelan y quedan kilómetros, que es lo que debe salir de una distancia. En cambio, la expresión «velocidad más tiempo» sumaría kilómetros por hora con horas, y las unidades delatan que no tiene sentido.

```python
C = 37
F = 9 * C / 5 + 32
print(F, 5 / 9 * (F - 32), 60 * 2.5)
```

### Ejemplo 8: una función por tramos

Una tarifa ficticia cobra cinco euros fijos hasta diez unidades y, a partir de ahí, ochenta céntimos por cada unidad que exceda diez. La función es $T(q) = 5$ si $q \le 10$, y $T(q) = 5 + 0{,}8(q - 10)$ si $q > 10$. Para $q = 10$ el cobro es cinco. Para $q = 15$ es cinco más cinco por 0,8, es decir, nueve. Para $q = 30$ es cinco más veinte por 0,8, es decir, veintiuno.

Nota cómo se decide primero el tramo y luego se aplica la fórmula. Observa también que en $q = 10$ ambas fórmulas dan cinco, así que la gráfica no tiene un salto: el tramo plano se une con la recta que sube. Si el cobro del tramo siguiente fuese distinto en ese punto, habría un salto, y eso cambia la lectura.

```python
T = lambda q: 5 if q <= 10 else 5 + 0.8 * (q - 10)
print([T(q) for q in (0, 10, 15, 30)])
```

## Errores frecuentes y malentendidos

El primer error es olvidar que una igualdad se conserva solo si haces lo mismo en los dos lados. Quien resta tres en un lado y se olvida del otro obtiene una ecuación distinta y llega a un resultado falso con total tranquilidad.

El segundo es el de los signos, en especial al restar una expresión entera. Restar $(x - 3)$ significa restar $x$ y sumar tres. Escribir $-x - 3$ en lugar de $-x + 3$ es una de las equivocaciones más repetidas.

El tercero es sumar términos que no son semejantes, como $3x + 2$ escrito como $5x$. Solo se suman los términos que llevan la misma letra con el mismo exponente.

El cuarto es escribir $(a + b)^2 = a^2 + b^2$. El cuadrado de una suma tiene un término central, $2ab$. Se detecta con números: diez al cuadrado es cien, no cuarenta y nueve más nueve.

El quinto es olvidar invertir una desigualdad al multiplicar o dividir por un número negativo. Con un valor de prueba se descubre al instante.

El sexto es creer que una ecuación cuadrática siempre tiene dos soluciones. Con discriminante cero tiene una, y con discriminante negativo no tiene ninguna en los números reales. Y cuando tiene dos, en un problema real puede que una no tenga sentido, como una longitud negativa.

El séptimo es dividir entre una expresión que puede valer cero. Simplificar $x^2 / x$ a $x$ pierde de vista que $x = 0$ no estaba permitido en la original. Por eso las ecuaciones con fracciones y las inecuaciones racionales piden vigilar los valores prohibidos.

El octavo es confundir crecimiento lineal con exponencial. Un cinco por ciento anual no suma cincuenta euros cada año, sino cinco por ciento del capital de ese momento. Y a la inversa, confundir el porcentaje con el factor: bajar un veinte por ciento es multiplicar por 0,8, no por 0,2.

El noveno es creer que un logaritmo es un número «raro». Es un exponente. Si te cuesta, tradúcelo: el logaritmo de mil en base diez es tres porque diez elevado a tres es mil.

El décimo es dar por buena una solución sin comprobarla. Sustituir el resultado en la ecuación original lleva diez segundos y atrapa la gran mayoría de los errores, incluidas las soluciones falsas.

Un último malentendido más general: pensar que el álgebra es una colección de trucos que se memorizan. Casi todo en este bloque sale de una sola idea, que lo que se hace a un lado de una igualdad se hace al otro, y de las propiedades de las operaciones que ya conoces de B01.

## Glosario bilingüe

- **Variable / variable**: letra que representa un número que puede tomar varios valores.
- **Incógnita / unknown**: variable cuyo valor se busca en una ecuación.
- **Parámetro / parameter**: letra que se trata como un número fijo mientras se estudia otra.
- **Expresión algebraica / algebraic expression**: combinación de números, letras y operaciones.
- **Término / term**: cada sumando de una expresión.
- **Coeficiente / coefficient**: número que multiplica a una letra en un término.
- **Ecuación / equation**: igualdad que se cumple solo para ciertos valores de la incógnita.
- **Identidad / identity**: igualdad que se cumple para todos los valores permitidos.
- **Ecuación lineal / linear equation**: ecuación en la que la incógnita aparece solo a la primera potencia.
- **Sistema de ecuaciones / system of equations**: conjunto de ecuaciones que deben cumplirse a la vez.
- **Desigualdad / inequality**: relación de orden entre dos expresiones.
- **Polinomio / polynomial**: suma de términos formados por una constante y una potencia entera de la variable.
- **Grado / degree**: mayor exponente de la variable en un polinomio.
- **Factorización / factorization**: escritura de una expresión como producto de factores.
- **Raíz de una ecuación / root**: valor de la incógnita que la hace verdadera.
- **Discriminante / discriminant**: número $b^2 - 4ac$ que indica cuántas soluciones reales tiene una cuadrática.
- **Función / function**: regla que asigna a cada entrada una única salida.
- **Dominio y recorrido / domain and range**: entradas permitidas y salidas posibles.
- **Pendiente / slope**: cuánto sube la recta por cada unidad que avanza en horizontal.
- **Intervalo / interval**: conjunto de números comprendidos entre dos extremos.
- **Valor absoluto / absolute value**: distancia de un número al cero.
- **Función por tramos / piecewise function**: función con una fórmula distinta en cada zona del dominio.
- **Exponencial / exponential**: función en la que la variable está en el exponente.
- **Logaritmo / logarithm**: exponente al que hay que elevar una base para obtener un número.
- **Factor de crecimiento / growth factor**: número por el que se multiplica la cantidad en cada periodo.
- **Despejar / solve for**: aislar una letra en un lado de una igualdad.
- **Cambio de variable / change of variable**: sustitución de una expresión por una letra nueva.
- **Análisis dimensional / dimensional analysis**: control de una ecuación mediante sus unidades.

## Al terminar podrás

Al terminar el bloque deberías ser capaz de las siguientes cosas, todas comprobables por ti mismo.

Escribir una situación sencilla con letras, distinguiendo la incógnita, la variable y el parámetro, y evaluar la expresión resultante con valores concretos. Simplificar y desarrollar expresiones, y justificar que dos formas son equivalentes o que no lo son.

Resolver ecuaciones lineales, con y sin fracciones, y comprobar siempre la solución. Resolver un sistema de dos ecuaciones por el método que resulte cómodo, y decidir, sin resolverlo del todo, si tiene una solución, ninguna o infinitas.

Resolver desigualdades lineales, expresar la solución como un intervalo y dibujarla en la recta. Trabajar con el valor absoluto como distancia. Resolver una inecuación racional estudiando el signo de cada tramo.

Multiplicar y factorizar polinomios sencillos, reconocer las identidades notables y usarlas en los dos sentidos. Resolver una ecuación cuadrática por factorización, por la fórmula o completando el cuadrado, e interpretar el discriminante.

Entender una función como una regla, evaluarla, determinar su dominio y dibujar y leer su gráfica, incluidos los cortes con los ejes. Trabajar con funciones definidas por tramos.

Usar exponenciales y logaritmos para describir crecimiento y decrecimiento, y despejar el tiempo con un logaritmo. Despejar una letra en una fórmula, cambiar de variable cuando simplifique el problema y revisar una ecuación con sus unidades.

## El hilo entre las clases

Si miras el bloque de lejos, verás cuatro ideas encadenadas. La primera es el lenguaje: Variables y Expresiones te dan el vocabulario y la gramática. La segunda es el problema inverso: con Ecuaciones lineales, Sistemas, Desigualdades y Ecuaciones cuadráticas aprendes a preguntar qué valor cumple una condición. La tercera es la estructura: Polinomios, Factorización, Expresiones equivalentes e Identidades notables enseñan a ver la forma de una expresión y a cambiarla a voluntad. Y la cuarta es el dibujo y el cambio: Funciones, Gráficas, Funciones por tramos, Exponenciales, Logaritmos y Modelos de crecimiento convierten las reglas en curvas y en procesos.

Las clases de profundización no son un apéndice. Cada una vuelve sobre una del núcleo y la pule. Ecuaciones con fracciones retoma las lineales. Sistemas incompatibles e indeterminados completa los sistemas. Intervalos y valor absoluto da un lenguaje exacto a las desigualdades. Identidades notables afina la factorización. Y las dos últimas, Cambio de variable y despeje y Análisis dimensional, enseñan a usar todo lo anterior con oficio.

Fíjate también en un patrón que se repite. En varias clases aparece la pareja «hacer y deshacer»: multiplicar y factorizar, elevar al cuadrado y extraer raíz, exponenciar y tomar logaritmos, evaluar una función y resolver una ecuación. Reconocer ese patrón te permite anticipar qué herramienta necesitas.

Hacia atrás, el bloque se apoya en B01: fracciones, porcentajes, potencias, raíces, orden de operaciones, valor absoluto, conversión de unidades y notación científica. Hacia delante, aporta el idioma de los bloques siguientes. Cuando más adelante veas una probabilidad escrita como $p$, un sistema que reparte una probabilidad total entre sucesos, o una desigualdad que acota un riesgo, estarás usando con naturalidad lo que aquí se estudia.

## Debates abiertos y límites

El álgebra elemental parece un terreno cerrado, pero conserva discusiones reales sobre cómo enseñarla y qué significa entenderla. Lo que sigue son preguntas abiertas, no verdades zanjadas.

Una primera discusión es cuánto simbolismo introducir y cuándo. Hay quien defiende empezar con números y patrones, y dejar las letras para más tarde. Otros prefieren introducir pronto la letra como generalización. Este bloque da por hecho que has pasado por la aritmética y que las letras son una forma de escribir lo que ya sabes con números, pero no pretende que esa sea la única manera de aprender.

Una segunda discusión es el papel de las herramientas informáticas. Hoy un programa resuelve una ecuación al instante, y es razonable preguntar por qué practicar a mano. La respuesta de este bloque es que resolver a mano da criterio: sabes qué esperar, detectas un resultado absurdo y entiendes lo que el programa hace. El ordenador se usa para verificar, no para sustituir el razonamiento.

Una tercera es la distinción entre comprender y recordar procedimientos. Un procedimiento aplicado sin comprensión falla en cuanto el problema cambia de forma. Una comprensión sin práctica es lenta. Lo sensato es combinar ambas, pero la proporción adecuada sigue siendo materia de debate pedagógico, y no hay una cifra universal.

También hay límites claros de lo que el bloque cubre. Trabajamos con números reales; no se tratan los números complejos, y por eso decimos que una cuadrática con discriminante negativo no tiene soluciones reales, lo que no equivale a decir que no tenga ninguna en un marco más amplio. Los sistemas son pequeños, de dos incógnitas, y el tratamiento general con matrices pertenece a otros bloques. Y los modelos de crecimiento son idealizaciones: una población o un capital reales no crecen indefinidamente a un ritmo constante, y todo modelo debe contrastarse con datos.

Un límite final, de honestidad. El álgebra describe relaciones, pero no decide si un modelo es adecuado. Elegir un modelo lineal o exponencial para una situación real es una decisión que exige conocer la situación, y ningún cálculo, por exacto que sea, la sustituye. Y ninguna fórmula de este bloque sirve para predecir el resultado de un sorteo genuinamente aleatorio.

## Cómo estudiar el bloque

Sigue las clases en el orden de la secuencia y no por el número de su identificador. Empieza cada una leyendo su descripción en esta guía, intenta anticipar la respuesta de la pregunta central y solo después trabaja el contenido.

Practica con lápiz. Escribe cada paso de una ecuación en una línea y alinea los signos igual. Es una costumbre sencilla que reduce los errores de signo a una fracción.

Estima antes de calcular y comprueba después. Haz de ello un ritual: ¿cuántas soluciones espero?, ¿de qué tamaño?, ¿con qué unidades? Y después, sustituye siempre la solución en la ecuación original.

Cuando aprendas una regla, busca su razón. Si el libro dice que al multiplicar por un negativo se invierte la desigualdad, comprueba con dos números concretos por qué. Inventa ejemplos propios, incluso absurdos, para ver el límite de la regla.

Pasa de un lenguaje a otro. Cada vez que resuelvas una ecuación, dibuja su gráfica aproximada. Cada vez que veas una gráfica, escribe una fórmula posible. Cada vez que veas una fórmula, cuéntala con palabras.

Usa Python como cuaderno de comprobación. Un fragmento de tres líneas que evalúe tu solución te evita horas de dudas. Pero pon primero tu respuesta en papel y compárala después.

Reparte el estudio. Es mejor media hora diaria que cuatro horas un domingo. Revisa los errores en un cuaderno aparte y relee ese cuaderno una semana más tarde: tus errores repetidos son el mejor mapa de lo que aún no has entendido.

Y contesta la [autoevaluación del bloque](AUTOEVALUACION.md) por tu cuenta, a mano y sin mirar la respuesta, antes de leer las soluciones. Si fallas una pregunta, vuelve a la clase correspondiente y explica en voz alta por qué la respuesta correcta lo es.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones a la vez. Has estudiado las veintiuna clases en su secuencia, con los ejercicios hechos a mano. Has respondido la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los ejemplos guiados de este documento, justificando cada paso.

Como prueba final, intenta lo siguiente sin mirar. Resuelve una ecuación lineal y comprueba el resultado. Resuelve un sistema de dos ecuaciones y di si es compatible. Resuelve una desigualdad con un coeficiente negativo y expresa la solución como un intervalo. Factoriza un polinomio de segundo grado y úsalo para hallar sus raíces. Calcula el discriminante de una cuadrática e interpreta lo que dice. Dibuja a grandes rasgos una recta y una parábola y señala sus cortes con los ejes. Plantea un crecimiento con un porcentaje y despeja el tiempo con un logaritmo. Despeja una letra de una fórmula y revisa las unidades del resultado. Si lo logras con calma y con comprobación, estás listo para el siguiente bloque.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las veintiuna de B02 son fichas por desarrollar, y ninguna clase se considera completa sin una revisión humana independiente.

## Referencias

- Euclides, *Elementos*: tratado clásico de geometría y aritmética, de donde procede buena parte del razonamiento deductivo que luego se expresó con símbolos. Consulta en línea no verificada de la edición concreta.
- Al-Juarismi, *Al-kitab al-mujtasar fi hisab al-yabr wa-l-muqabala*: obra medieval cuyo título dio nombre al álgebra. Consulta en línea no verificada de la edición y la traducción.
- Descartes, R., *La Géométrie* (1637): obra donde se consolida el uso de letras y ejes para relacionar álgebra y geometría. Consulta en línea no verificada de la edición.
- Documentación oficial de Python sobre los módulos `math` y `fractions`: referencia de las funciones usadas en los ejemplos de comprobación. Consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B01 Aritmética](../B01/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B03 Funciones y cálculo →](../B03/README.md)**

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
