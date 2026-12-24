<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 10 — Complejidad discreta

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

**[← B09 Recurrencias](../B09/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B11 Conteo básico →](../B11/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 10 — Complejidad discreta](../../assets/diagramas/bloques/B10.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Hay problemas que un ordenador resuelve en un parpadeo y otros que, aunque se vean casi iguales, lo dejarían trabajando más tiempo que la edad del universo. Este bloque estudia esa diferencia. La pregunta central es sencilla de decir y difícil de contestar: ¿cuántos recursos necesita un algoritmo para resolver un problema? Los recursos son, sobre todo, tiempo (cuántos pasos da) y espacio (cuánta memoria usa).

Para hablar con precisión de «cuánto cuesta» hace falta un lenguaje. Ese lenguaje es la notación asintótica: la O grande, la omega y la theta. Con ella describimos cómo crece el coste cuando la entrada crece, sin perdernos en detalles de la máquina concreta. Una vez que sabemos medir, podemos clasificar. Los problemas que se resuelven en tiempo polinómico forman la clase P. Los problemas cuya solución, si alguien nos la entrega, se comprueba rápido forman la clase NP. Y dentro de NP hay problemas que son, en cierto sentido exacto, los más difíciles de todos: los NP-completos.

El bloque sigue después hacia los lados. Mira el espacio de memoria, el coste promedio frente al peor caso, el coste repartido en el tiempo que llamamos amortizado, los algoritmos que se conforman con una respuesta aproximada y los que usan azar. Mira también el coste de mover datos y el coste de hacer preguntas a un oráculo. Y termina en el borde de lo posible: hay problemas que ningún algoritmo puede resolver, por muchos recursos que se le den. Eso es la indecidibilidad.

Una idea atraviesa todo el bloque, y la justificación del temario la resume muy bien: la dificultad de cálculo no es igual a la imposibilidad matemática ni predictiva. Que un problema sea difícil de calcular no significa que no tenga respuesta, ni que su respuesta sea impredecible. Tampoco significa que sea azaroso. Un candado con diez mil millones de combinaciones tiene una combinación bien definida; lo que cuesta es encontrarla. Más adelante veremos por qué confundir estas cosas lleva a errores serios al hablar de azar, de criptografía y de lotería.

Este documento es una guía de estudio. Explica con calma qué se aprende en cada clase, cómo se conectan las ideas y qué se espera que domines al final. Los números de los ejemplos se han comprobado ejecutando código. Y una advertencia honesta sobre el estado del trabajo: el temario de las veinticinco clases está revisado, pero todas son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Nada de lo que se describe aquí debe leerse como una clase terminada ni revisada por una persona independiente.

## Por qué está en ese lugar de la ruta

B10 pide dos bloques previos: [B05](../B05/README.md), dedicado a la lógica y la demostración, y [B09](../B09/README.md), dedicado a las recurrencias. Cada uno aporta una herramienta que se usa constantemente aquí.

De la lógica y la demostración viene la forma de razonar. Demostrar que un algoritmo tarda como máximo cierta cantidad de pasos es una demostración como cualquier otra. Se usan la inducción, la contradicción y la cuidadosa lectura de cuantificadores. Hasta la definición de la notación O está escrita con «existen» y «para todo»: existen una constante y un punto de partida tales que, para todo tamaño mayor, el coste queda acotado. Quien no maneja bien esa frase tropieza en la primera clase. Además, la definición de NP habla de «existe un certificado», y la de indecidibilidad se apoya en una demostración por diagonalización, que es una contradicción disfrazada.

De las recurrencias viene el cálculo del coste. Casi todos los algoritmos recursivos, como la búsqueda binaria o la ordenación por mezcla, se analizan escribiendo una ecuación en la que el coste de un problema depende del coste de problemas más pequeños. Resolver esa ecuación es exactamente lo que enseña el bloque de recurrencias. Sin ese paso, la complejidad queda reducida a una lista de fórmulas aprendidas de memoria.

Hay otra razón para el lugar de B10 en la ruta. El programa trata del azar y la incertidumbre, y es fácil mezclar tres ideas distintas: lo que es difícil de calcular, lo que es imposible de saber y lo que es genuinamente aleatorio. Una persona que llega a los bloques de simulación, criptografía y auditoría de aleatoriedad sin haber separado esas tres ideas tiende a cometer los mismos errores una y otra vez. Aquí se separan con cuidado, y por eso este bloque funciona como una vacuna.

Por último, el bloque prepara el terreno para lo que viene. La optimización discreta, la simulación, el aprendizaje automático y los bloques de seguridad hablan de «coste computacional» a cada paso. Con este bloque, esas frases dejan de ser un murmullo técnico y pasan a tener un significado exacto.

## Antes de empezar

No necesitas saber programar a fondo. Sí conviene sentirte cómodo con tres cosas. La primera es leer una definición con cuantificadores y entenderla como una condición que se puede comprobar. La segunda es resolver una recurrencia sencilla o, al menos, desplegarla unos pasos. La tercera es manejar logaritmos y potencias a nivel básico: saber que el logaritmo en base dos de un número es cuántas veces hay que dividirlo a la mitad para llegar a uno.

Algunos hábitos ayudarán desde el primer día. Antes de analizar un algoritmo, pregúntate qué es la «entrada» y cómo se mide su tamaño. Cuenta operaciones concretas con un ejemplo pequeño antes de generalizar. Y desconfía de la frase «es rápido» sin cifras: rápido para qué tamaño y en qué máquina.

Los fragmentos de código de este bloque están en Python y sirven como cuaderno de comprobación. Son cortos, emplean solo la biblioteca estándar y no exigen más que leer el resultado y compararlo con el cálculo a mano. Si prefieres trabajar sin ordenador, los ejemplos se pueden seguir con lápiz y papel; el código está para confirmar, no para obligar.

Una nota sobre las palabras. En este bloque aparecen muchas siglas que vienen del inglés, como P, NP, PSPACE o BPP. Se mantienen tal cual porque así se usan en cualquier libro. En el glosario del final cada una tiene su nombre completo en español y en inglés.

## Mapa del bloque

El bloque tiene veinticinco clases en dos fases. La primera, el núcleo conceptual, reúne diez clases: la notación O, la omega, la theta, las clases P y NP, la NP-completitud, las reducciones, la complejidad espacial, la amortización y los límites de cómputo. La segunda, la profundización y transferencia, reúne quince clases que amplían, afinan y llevan las ideas a otros contextos: modelos de máquina, peor caso y promedio, parametrización, decisión frente a optimización, certificados, reducciones polinómicas, el teorema de Cook-Levin, NP-dureza, PSPACE y BPP, aproximación, costes de entrada y salida, complejidad de consultas, límites inferiores, indecidibilidad y la diferencia entre P versus NP y el azar.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  O["Notación O"] --> OM["Omega"]
  O --> TH["Theta"]
  TH --> P["Clase P"]
  P --> NP["Clase NP"]
  NP --> CE["Certificados verificables"]
  NP --> RE["Reducciones"]
  RE --> RP["Reducciones polinómicas"]
  RP --> CL["Cook-Levin"]
  CL --> NC["NP-completitud"]
  NC --> ND["NP-dureza"]
  ND --> AP["Algoritmos de aproximación"]
  ND --> PA["Complejidad parametrizada"]
  O --> ES["Complejidad espacial"]
  ES --> PS["PSPACE y BPP"]
  O --> AM["Amortización"]
  O --> PC["Peor caso y promedio"]
  TH --> LI["Límites inferiores"]
  LI --> CQ["Complejidad de consultas"]
  P --> MO["Modelos RAM y Turing"]
  MO --> IN["Indecidibilidad"]
  NP --> AZ["P versus NP y azar"]
  PS --> AZ
```

La primera figura es un gráfico de cuatro curvas: lineal, n por logaritmo de n, cuadrática y exponencial. El eje vertical usa escala logarítmica, es decir, cada marca vale diez veces la anterior. Eso permite meter en un mismo dibujo cifras que van de uno a diez mil millones. La línea roja discontinua marca mil millones de pasos, que un equipo actual ejecuta en unos pocos segundos. Mira dónde cruza cada curva esa línea. La lineal y la de n por logaritmo de n ni la rozan en este rango. La cuadrática la cruzaría mucho más a la derecha. La exponencial, en cambio, ya la toca con tamaño treinta.

![Cuatro ritmos de crecimiento del número de pasos según el tamaño de la entrada](../../assets/diagrams/B10/01-ritmos-de-crecimiento.svg)

La segunda figura es un mapa de clases dibujado como óvalos anidados. P está dentro de NP, y NP dentro de PSPACE. Todo eso vive dentro de los problemas decidibles, rodeados a su vez por los indecidibles. En el borde de NP aparece la zona de los NP-completos, con una flecha de reducción que llega desde el resto de NP. Es importante entender qué muestra y qué no. Muestra inclusiones que sí se conocen. No muestra, porque no se sabe, si P es igual a NP: los óvalos podrían coincidir o no.

![Mapa de clases de complejidad: P, NP, NP-completos, PSPACE, decidibles e indecidibles](../../assets/diagrams/B10/02-mapa-de-clases-de-complejidad.svg)

Fíjate en un detalle de la numeración. Los identificadores de la primera fase avanzan de dos en dos (C01, C03 y así hasta C19), mientras que los de la segunda avanzan de uno en uno (C21 a C35). Es herencia de la numeración histórica del programa. No indica dificultad ni orden: manda la secuencia de estudio, que es la del mapa y la de la tabla siguiente.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B10-C01 — Notación O](B10-C01.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C03 — Omega](B10-C03.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C05 — Theta](B10-C05.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C07 — P](B10-C07.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C09 — NP](B10-C09.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C11 — NP-completitud](B10-C11.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C13 — Reducciones](B10-C13.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C15 — Complejidad espacial](B10-C15.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C17 — Amortización](B10-C17.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C19 — Límites de cómputo](B10-C19.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C21 — Modelo RAM y modelo de Turing](B10-C21.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C22 — Complejidad de peor caso y promedio](B10-C22.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C23 — Complejidad parametrizada](B10-C23.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C24 — Problemas de decisión y optimización](B10-C24.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C25 — Certificados verificables](B10-C25.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C26 — Reducciones polinómicas](B10-C26.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C27 — Teorema de Cook-Levin](B10-C27.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C28 — NP-dureza](B10-C28.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C29 — Clases PSPACE y BPP](B10-C29.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C30 — Algoritmos de aproximación](B10-C30.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C31 — Costos de entrada y salida](B10-C31.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C32 — Complejidad de consultas](B10-C32.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C33 — Límites inferiores](B10-C33.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C34 — Decidibilidad e indecidibilidad](B10-C34.md) | 📝 ficha (por desarrollar) | B05, B09 |
| [B10-C35 — Diferencia entre P versus NP y azar](B10-C35.md) | 📝 ficha (por desarrollar) | B05, B09 |
<!-- clases:fin -->

## Clase por clase

Cada descripción responde a las mismas preguntas: qué quiere averiguar la clase, cuál es su idea central, un ejemplo breve, qué suele costar y con qué otras clases se conecta. Todas son fichas por desarrollar. Lo que sigue describe lo que se estudia, no una clase ya escrita.

### B10-C01 — Notación O

La pregunta es cómo comparar dos algoritmos sin depender del ordenador, del lenguaje ni del día. La idea central es mirar solo el crecimiento: decimos que un coste es O de g de n cuando, a partir de cierto tamaño, queda por debajo de una constante multiplicada por g de n. Las constantes y los términos pequeños se ignoran a propósito, porque lo que importa es qué pasa cuando n se hace enorme.

Un ejemplo breve: el coste de tres n al cuadrado más diez n más cinco es O de n al cuadrado. Basta elegir la constante cuatro y el punto de partida once, porque desde n igual a once el coste real nunca supera a cuatro n al cuadrado. La clase estudia esa definición con cuantificadores y las reglas para manejarla.

Lo que más cuesta es entender que O es una cota superior, no una igualdad, y que «O de n al cuadrado» no dice «exactamente n al cuadrado». Conecta con Omega y Theta, que completan el cuadro, y con Peor caso y promedio, que decide qué coste se acota.

### B10-C03 — Omega

Si la notación O responde «cuánto como máximo», la omega responde «cuánto como mínimo». La pregunta es qué cantidad de trabajo no se puede evitar. La idea es simétrica a la anterior: un coste es omega de g de n cuando, desde cierto tamaño, queda por encima de una constante multiplicada por g de n.

Un ejemplo breve: leer los n elementos de una lista para sumarlos cuesta al menos n pasos, porque si te saltas uno, el resultado puede ser falso. Entonces el coste es omega de n, y ningún truco ingenioso lo baja de ahí. La clase explica también por qué una cota inferior es una afirmación sobre todos los algoritmos posibles y no sobre uno solo.

Lo que más cuesta es no mezclar «cota inferior del algoritmo» con «cota inferior del problema». Conecta con Notación O, con Theta y, más adelante, con Límites inferiores, donde se demuestran cotas para problemas enteros.

### B10-C05 — Theta

La pregunta es cuándo podemos decir que conocemos el ritmo de crecimiento exacto de un coste. La idea es que theta de g de n significa a la vez O de g de n y omega de g de n: el coste queda atrapado entre dos múltiplos de la misma función. Es el modo de decir «crece como g de n, ni más rápido ni más despacio».

Un ejemplo breve: la suma de los primeros n números enteros, uno más dos más hasta n, vale n por n más uno entre dos. Eso es un polinomio de segundo grado, así que el coste de hacer esa suma con dos bucles anidados es theta de n al cuadrado. Para n igual a cien, la suma vale cinco mil cincuenta, un número que se comprueba con una línea de código.

Lo que más cuesta es el abuso del lenguaje: mucha gente escribe O cuando quiere decir theta. La clase insiste en usar cada símbolo para lo que dice. Conecta con las dos anteriores y con Peor caso y promedio.

### B10-C07 — P

La pregunta es qué significa que un problema sea «tratable». La idea central es la clase P: los problemas de decisión, es decir, de respuesta sí o no, que un algoritmo resuelve en un número de pasos acotado por un polinomio del tamaño de la entrada. Es una definición pensada para ser robusta: no cambia al pasar de un modelo de máquina razonable a otro.

Un ejemplo breve: decidir si un número entero aparece en una lista ordenada de n elementos se hace en tiempo logarítmico, y decidir si una red de carreteras conecta dos ciudades se hace en tiempo polinómico. La clase explica además una advertencia honesta: un polinomio de grado cincuenta está en P y es inservible en la práctica.

Lo que más cuesta es aceptar que «polinómico» es una idealización útil, no una garantía de rapidez. Conecta con Notación O, con NP, que amplía la definición, y con Modelos RAM y Turing.

### B10-C09 — NP

La pregunta es qué pasa con los problemas cuya solución no sabemos encontrar rápido, pero sí comprobar rápido. La idea central es la clase NP: los problemas de decisión en los que, si la respuesta es sí, existe un certificado que un algoritmo verifica en tiempo polinómico. NP no significa «no polinómico»; viene de «no determinista polinómico».

Un ejemplo breve: dado un conjunto de números y una meta, decidir si algún subconjunto suma la meta. Encontrarlo puede obligar a mirar muchos subconjuntos, pero si alguien te entrega uno, sumarlo es inmediato. Para seis números hay sesenta y cuatro subconjuntos posibles, y para el conjunto tres, treinta y cuatro, cuatro, doce, cinco, dos con meta nueve hay dos que funcionan.

Lo que más cuesta es el nombre, que engaña a casi todo el mundo. Conecta con P, porque P está dentro de NP, y con Certificados verificables.

### B10-C11 — NP-completitud

La pregunta es si, dentro de NP, hay problemas que concentran la dificultad de todos los demás. La respuesta es que sí: un problema es NP-completo si está en NP y todo otro problema de NP se reduce a él en tiempo polinómico. Resolver uno de ellos rápido resolvería todos rápido.

Un ejemplo breve: el problema de satisfacibilidad, que pregunta si una fórmula lógica puede hacerse verdadera, es NP-completo; y también lo son la mochila en su versión de decisión y el ciclo hamiltoniano. Son problemas de aspecto muy distinto con una dificultad esencialmente común.

Lo que más cuesta es la definición doble: pertenecer a NP y ser tan difícil como cualquiera. Falta una de las dos mitades y el problema ya no es NP-completo. Conecta con Reducciones, con Cook-Levin, que dio el primer ejemplo, y con NP-dureza.

### B10-C13 — Reducciones

La pregunta es cómo comparar la dificultad de dos problemas distintos. La idea central es la reducción: transformar cada caso de un problema A en un caso de otro problema B, de modo que la respuesta de B nos dé la de A. Si sabemos resolver B, resolvemos A; si A es difícil, B tiene que serlo.

Un ejemplo breve: en un grafo, un conjunto de vértices sin aristas entre ellos se llama independiente. Un conjunto que toca todas las aristas se llama cobertura de vértices. Los dos conceptos son complementarios: S es independiente si y solo si el resto de los vértices forma una cobertura. Esa observación convierte un problema en el otro.

Lo que más cuesta es la dirección: para probar que B es difícil se reduce un problema difícil conocido a B, no al revés. Conecta con NP-completitud y con Reducciones polinómicas, que añaden el requisito de eficiencia.

### B10-C15 — Complejidad espacial

La pregunta es cuánta memoria usa un algoritmo, además de cuánto tarda. La idea central es contar las celdas de memoria de trabajo que se necesitan, sin incluir la entrada, y expresar ese número con las mismas notaciones asintóticas. Un algoritmo puede ser rápido y glotón, o lento y austero.

Un ejemplo breve: calcular los números de Fibonacci con la recursión ingenua exige muchísimas llamadas, pero la pila nunca es más profunda que n. Guardando solo los dos últimos valores, el espacio baja a una cantidad constante. La clase compara estas versiones y muestra que se puede cambiar tiempo por espacio y viceversa.

Lo que más cuesta es recordar que la pila de llamadas recursivas también es memoria. Conecta con PSPACE, con Amortización, porque los arreglos dinámicos gastan espacio extra, y con Costos de entrada y salida.

### B10-C17 — Amortización

La pregunta es cómo medir el coste de una operación que casi siempre es barata y a veces es muy cara. La idea central es repartir el coste total de una secuencia de operaciones entre todas ellas, y dar un coste medio por operación que vale para cualquier secuencia, sin hablar de probabilidades ni de azar.

Un ejemplo breve: un arreglo dinámico que duplica su capacidad cuando se llena. Al añadir mil elementos desde capacidad uno, se copian en total mil veintitrés elementos, de modo que el coste por inserción ronda dos operaciones de escritura. Una inserción puntual puede ser cara, pero el promedio garantizado es constante.

Lo que más cuesta es no confundir amortizado con promedio. El amortizado es una garantía sobre el peor caso de la secuencia entera. Conecta con Peor caso y promedio y con Complejidad espacial.

### B10-C19 — Límites de cómputo

La pregunta es qué cosas están fuera de alcance práctico aunque tengan algoritmo. La idea central es comparar el número de pasos con la capacidad física de cómputo: un algoritmo exponencial puede ser correcto y, aun así, inútil, porque no termina en un tiempo razonable ni con todos los ordenadores del mundo.

Un ejemplo breve: con un equipo que hace mil millones de pasos por segundo, el coste dos elevado a cincuenta tarda unos trece días, dos elevado a sesenta tarda unos treinta y seis años y dos elevado a cien tarda miles de veces la edad estimada del universo. Pasar de cincuenta a cien en la entrada cambia el tiempo de días a lo impensable.

Lo que más cuesta es la intuición: un ordenador diez veces más rápido casi no ayuda contra un coste exponencial. Conecta con Notación O, con NP-completitud y con Decidibilidad e indecidibilidad.

### B10-C21 — Modelo RAM y modelo de Turing

La pregunta es sobre qué máquina contamos los pasos. La idea central es que hay dos modelos clásicos. La RAM se parece a un ordenador real: tiene memoria con direcciones y hace operaciones básicas en un paso. La máquina de Turing es más austera: una cinta, un cabezal y una tabla de reglas. Lo importante es que ambos se simulan mutuamente con una pérdida solo polinómica.

Un ejemplo breve: sumar dos números de mil cifras cuesta unos pocos miles de pasos en cualquiera de los dos modelos, aunque la RAM lo escriba como una sola instrucción por cifra. Por eso la clase P no depende del modelo elegido.

Lo que más cuesta es entender cuándo la hipótesis «una operación, un paso» es sana y cuándo engaña, por ejemplo con números gigantes. Conecta con P, con Decidibilidad e indecidibilidad y con Costos de entrada y salida.

### B10-C22 — Complejidad de peor caso y promedio

La pregunta es qué coste informar cuando el mismo algoritmo se comporta distinto según la entrada. La idea central es distinguir el peor caso, que acota cualquier entrada, y el caso promedio, que pondera las entradas según una distribución. El primero es una garantía; el segundo, una expectativa, que depende de un supuesto sobre los datos.

Un ejemplo breve: una ordenación rápida con pivote fijo puede tardar del orden de n al cuadrado con una entrada ya ordenada, y del orden de n por logaritmo de n en promedio con entradas mezcladas. Elegir bien el supuesto de aleatoriedad es parte del análisis.

Lo que más cuesta es ver que el promedio sin declarar la distribución no significa nada. Conecta con Notación O, Amortización y, ya en probabilidad, con las clases de variables aleatorias.

### B10-C23 — Complejidad parametrizada

La pregunta es qué hacer con un problema difícil cuando, en la práctica, una parte de la entrada es pequeña. La idea central es separar el tamaño total n de un parámetro k, y buscar algoritmos cuyo coste crezca como una función de k, aunque sea explosiva, multiplicada por un polinomio fijo de n.

Un ejemplo breve: buscar una cobertura de vértices con k vértices puede hacerse en un tiempo que depende exponencialmente de k pero solo polinómicamente de n. Si k vale diez y el grafo tiene miles de vértices, es viable, aunque el problema general sea NP-completo.

Lo que más cuesta es elegir un parámetro natural. Conecta con NP-dureza y con Algoritmos de aproximación, que son otras vías para convivir con lo difícil.

### B10-C24 — Problemas de decisión y optimización

La pregunta es cómo pasar de «encuentra la mejor» a «¿existe una que cumpla?». La idea central es que cada problema de optimización tiene una versión de decisión con una cota: en vez de pedir la ruta más corta, se pregunta si existe una de longitud como mucho k. La teoría de clases se formula para decisión porque es más limpia.

Un ejemplo breve: en una mochila con valores y pesos, la decisión pregunta si se puede alcanzar un valor mínimo dado sin pasarse del peso. Si respondes esa pregunta rápido para varios valores, hallas el óptimo con una búsqueda.

Lo que más cuesta es aceptar que la versión de decisión no pierde la esencia de la dificultad. Conecta con NP, Certificados verificables y Algoritmos de aproximación.

### B10-C25 — Certificados verificables

La pregunta es qué hace que una respuesta se pueda comprobar rápido. La idea central es el certificado, también llamado testigo: una pieza de información corta, de tamaño polinómico, que acompaña a la respuesta «sí» y permite a un verificador eficiente convencerse de que es cierta.

Un ejemplo breve: para el problema de factorizar, el certificado es un divisor; el verificador divide y comprueba el resto. Para un laberinto, el certificado es el camino. Para el problema de color de un mapa, es la asignación de colores.

Lo que más cuesta es entender que el certificado se verifica, no se encuentra, y que no hay certificado sencillo para la respuesta «no» en muchos problemas. Conecta con NP, Reducciones polinómicas y Cook-Levin.

### B10-C26 — Reducciones polinómicas

La pregunta es qué condiciones debe cumplir una reducción para servir en la teoría de NP. La idea central es que la transformación del caso de A en caso de B debe calcularse en tiempo polinómico y conservar la respuesta: el caso de A es sí si y solo si el de B es sí. Así, un algoritmo polinómico para B daría uno para A.

Un ejemplo breve: pasar de conjunto independiente a cobertura de vértices exige solo cambiar la meta de k a n menos k, un cálculo trivial. La clase estudia reducciones algo más ingeniosas, que construyen piezas locales para fórmulas lógicas.

Lo que más cuesta es probar las dos direcciones del «si y solo si». Conecta con Reducciones, NP-completitud y NP-dureza.

### B10-C27 — Teorema de Cook-Levin

La pregunta es cómo se empieza: para demostrar que un problema es NP-completo hace falta ya conocer otro. La idea central es el teorema de Cook-Levin, que establece que el problema de satisfacibilidad booleana, SAT, es NP-completo. Se atribuye a Stephen Cook y, de forma independiente, a Leonid Levin, en la primera mitad de los años setenta del siglo veinte; la fecha y las referencias exactas deben verificarse en las fuentes originales.

La idea de la prueba es codificar el cálculo de una máquina como una fórmula lógica. Cada paso de la ejecución se describe con variables que dicen «en este instante la cinta tiene tal símbolo», y las reglas de la máquina se vuelven cláusulas. Si la máquina acepta, la fórmula es satisfacible.

Lo que más cuesta es seguir la construcción sin perderse en los detalles. Conecta con Modelo de Turing, Certificados y NP-completitud.

### B10-C28 — NP-dureza

La pregunta es cómo llamar a los problemas que son al menos tan difíciles como los NP-completos, pero que quizá ni siquiera estén en NP. La idea central es que un problema es NP-duro si todo problema de NP se reduce a él, sin exigir que él mismo pertenezca a NP. Los NP-completos son los NP-duros que además están en NP.

Un ejemplo breve: la versión de optimización del viajante, que pide la ruta más corta y no solo una ruta de longitud acotada, es NP-dura. Con veinte ciudades, probar todas las rutas supone más de ciento veintiún mil billones de casos, un número de dieciocho cifras.

Lo que más cuesta es distinguir «duro» de «completo». Conecta con NP-completitud, Problemas de decisión y optimización y Algoritmos de aproximación.

### B10-C29 — Clases PSPACE y BPP

La pregunta es qué hay más allá de P y NP al limitar otros recursos. PSPACE agrupa los problemas que se resuelven con memoria polinómica, sin importar cuánto tarden. BPP agrupa los que resuelve en tiempo polinómico un algoritmo con azar, que puede equivocarse con probabilidad pequeña y acotada.

Un ejemplo breve: repetir un algoritmo probabilístico con error de un tercio y quedarse con la respuesta mayoritaria reduce el error exponencialmente rápido. Con veinticinco repeticiones independientes, la probabilidad de error de la mayoría baja a poco más del cuatro por ciento, y sigue bajando al repetir más.

Lo que más cuesta es no imaginar que BPP «usa azar de verdad». Es un modelo de cálculo, no una afirmación sobre el mundo. Conecta con Complejidad espacial, P y la clase final sobre P versus NP y azar.

### B10-C30 — Algoritmos de aproximación

La pregunta es qué hacer cuando un problema es NP-duro y necesitamos una solución. La idea central es aceptar una solución casi óptima con garantía demostrada: un algoritmo de aproximación entrega, en tiempo polinómico, una respuesta cuyo valor está a un factor conocido del óptimo.

Un ejemplo breve: para cobertura de vértices, tomar aristas sin vértices en común y quedarse con ambos extremos de cada una da una cobertura de tamaño como mucho el doble del óptimo. En un grafo de seis vértices, el óptimo es tres y el algoritmo devuelve seis, justo el doble.

Lo que más cuesta es la diferencia entre una garantía del peor caso y el comportamiento típico. Conecta con NP-dureza, Complejidad parametrizada y Reducciones.

### B10-C31 — Costos de entrada y salida

La pregunta es qué pasa cuando mover datos cuesta más que calcular con ellos. La idea central es el modelo de memoria jerárquica: leer del disco o de la memoria lejana tarda mucho más que operar en el procesador, de modo que un buen algoritmo minimiza transferencias de bloques, no solo operaciones.

Un ejemplo breve: recorrer una matriz por filas o por columnas hace el mismo número de operaciones, pero el recorrido que respeta cómo se guardan los datos puede ser muchas veces más rápido porque aprovecha cada bloque leído.

Lo que más cuesta es aceptar que la notación O oculta este factor. Conecta con Modelo RAM, Complejidad espacial y Complejidad de consultas.

### B10-C32 — Complejidad de consultas

La pregunta es cuántas preguntas hay que hacer a los datos para conocer una respuesta. La idea central es contar solo las consultas a la entrada, es decir, las lecturas de un dato, y no el resto del cálculo. Es un modelo limpio que permite demostrar cotas inferiores muy precisas.

Un ejemplo breve: para saber si un valor está en una lista desordenada de n elementos hay que preguntar, en el peor caso, por los n elementos, porque cualquiera sin mirar podría ser el buscado. Si la lista está ordenada, bastan unas veinte preguntas para un millón de elementos.

Lo que más cuesta es ver que el modelo mide información, no tiempo. Conecta con Límites inferiores y con Costos de entrada y salida.

### B10-C33 — Límites inferiores

La pregunta es cuándo podemos afirmar que ningún algoritmo, ni inventado ni por inventar, hace algo mejor. La idea central es demostrar una cota omega para un problema, no para un algoritmo concreto, usando argumentos de información o de contradicción.

Un ejemplo breve: toda ordenación por comparaciones necesita distinguir las n factorial ordenaciones posibles, y cada comparación da como mucho un bit. Para diez elementos hay tres millones seiscientas veintiocho mil ochocientas permutaciones, y el logaritmo en base dos redondeado hacia arriba da veintidós comparaciones como mínimo en el peor caso.

Lo que más cuesta es el salto lógico de «no conozco algo mejor» a «no existe algo mejor». Conecta con Omega, Complejidad de consultas y P versus NP, donde la falta de cotas inferiores fuertes es el corazón del misterio.

### B10-C34 — Decidibilidad e indecidibilidad

La pregunta es si hay problemas que ningún algoritmo puede resolver aunque tenga tiempo y memoria ilimitados. La respuesta es sí. Un problema es decidible si existe un algoritmo que siempre termina y acierta. El problema de la parada, que pregunta si un programa dado termina con una entrada dada, es indecidible, resultado clásico que se atribuye a Alan Turing.

La idea de la prueba es una diagonalización: si existiera un decisor de la parada, se podría construir un programa que le pregunte por sí mismo y haga lo contrario de lo que responde, lo que es contradictorio. Aquí reaparece lo aprendido en lógica y demostración.

Lo que más cuesta es entender que «indecidible» es una afirmación sobre todos los algoritmos y no una falta de ingenio. Conecta con Modelo de Turing, Límites de cómputo y con la frontera final de todo el mapa.

### B10-C35 — Diferencia entre P versus NP y azar

La pregunta es una confusión muy extendida: si un problema es muy difícil de resolver, ¿es azaroso o impredecible? La idea central es que no. La dificultad computacional habla de cuántos recursos cuesta hallar una respuesta que existe y es única; el azar genuino habla de resultados que ningún cálculo previo determina. Son conceptos distintos.

Un ejemplo breve: adivinar una clave criptográfica de muchos bits es difícil por coste de búsqueda, pero la clave está fija. En cambio, el resultado de un sorteo genuinamente aleatorio no se puede calcular de antemano, y por eso la inteligencia artificial, la computación cuántica o un algoritmo polinómico no predicen sorteos genuinamente aleatorios.

Lo que más cuesta es resistir la idea de que «si P fuera igual a NP, se podrían predecir las loterías». No es así. Conecta con PSPACE y BPP, con Cook-Levin y con los bloques posteriores de criptografía y auditoría de aleatoriedad.

## Conceptos clave paso a paso

### Qué es el tamaño de la entrada

Antes de contar pasos hay que decidir qué los hace crecer. El tamaño de la entrada, que llamamos n, es la cantidad de información necesaria para describir un caso del problema. Para ordenar una lista, n es el número de elementos. Para decidir si un número es primo, n suele ser el número de cifras, no el valor del número. Esa diferencia es enorme. Un número con cien cifras vale más que cualquier cantidad contable de objetos, y un algoritmo que lo recorre entero al contar hasta su valor es, en realidad, exponencial en su tamaño.

Por eso conviene fijar la medida desde el principio. Un grafo se mide por su número de vértices y de aristas. Una fórmula lógica se mide por su número de variables y de cláusulas. Un número, por su longitud en dígitos o en bits. Si cambias la medida sin avisar, cambias el análisis.

### Contar pasos en lugar de segundos

Los segundos dependen del ordenador, del lenguaje y hasta de qué otro programa esté corriendo. Los pasos elementales no. Un paso elemental es una operación básica: comparar dos números, sumar, leer o escribir una celda. Contar pasos transforma un problema de física en uno de matemática. Se pierde algo de realismo, pero se gana una medida que dura.

El método es sencillo. Se mira el algoritmo, se identifican los bucles y se multiplica. Un bucle que hace n vueltas con trabajo constante en cada una cuesta del orden de n. Dos bucles anidados que recorren n por n cuestan del orden de n al cuadrado. Una recursión que divide el problema a la mitad en cada paso y hace trabajo constante cuesta del orden del logaritmo de n. Esos tres patrones cubren una gran parte de lo que verás.

### La notación asintótica como lupa

Tres símbolos resumen la idea. O de g de n es una cota superior: el coste crece como mucho al ritmo de g. Omega de g de n es una cota inferior: crece al menos al ritmo de g. Theta de g de n es el ritmo exacto: ambas a la vez. Todas ignoran constantes multiplicativas y términos de orden menor.

Para ver por qué se ignoran, imagina que un algoritmo cuesta tres n al cuadrado más diez n más cinco. Con n igual a diez, el término diez n aporta una fracción visible. Con n igual a mil, tres millones frente a diez mil: el término lineal ya es irrelevante. A medida que n crece, manda el término de mayor grado. La notación formaliza esa observación y la vuelve utilizable en demostraciones.

Una analogía útil, con su límite: es como describir una ciudad por su tamaño general, grande o pequeña, y no por cada calle. Sirve para comparar ciudades; no sirve para encontrar una dirección. La notación asintótica compara algoritmos, pero no predice cuánto tarda cada uno con un tamaño concreto, porque una constante enorme puede esconderse detrás de una O.

### La jerarquía de ritmos

Las funciones que se encuentran con más frecuencia se ordenan de menos a más costosas así: constante, logarítmica, lineal, n por logaritmo de n, cuadrática, cúbica, exponencial, factorial. Entre las polinómicas, el grado manda. Entre las exponenciales, la base manda. Y toda exponencial supera, a partir de cierto punto, a cualquier polinomio.

Mirar la primera figura ayuda a fijarlo. Las curvas de crecimiento lento permanecen casi planas en el dibujo mientras la exponencial se dispara hacia arriba. Esa fractura entre polinómico y exponencial es el eje de la teoría del bloque: se considera «eficiente» lo polinómico y «sospechoso» lo exponencial.

### Decidir frente a verificar

Los problemas de decisión tienen respuesta sí o no. Decidir significa dar esa respuesta. Verificar significa comprobar una respuesta sí con ayuda de una pista, el certificado. La diferencia entre las dos tareas es la clave para entender P y NP.

Piensa en un sudoku. Resolverlo desde cero puede exigir ensayo y error. Comprobar un sudoku ya relleno es mirar filas, columnas y bloques: tarea corta y mecánica. Si resolver fuera siempre tan fácil como comprobar, P sería igual a NP. Nadie sabe si lo es, y esa ignorancia es una de las preguntas abiertas más famosas de la matemática. La analogía tiene un límite: un sudoku de tamaño fijo es un problema finito y trivial en el sentido teórico; la teoría habla de familias de problemas que crecen sin límite.

### Reducir es traducir

Una reducción es una traducción entre problemas. Se toma un caso del problema A y se convierte, con un procedimiento eficiente, en un caso del problema B. La respuesta de B es la respuesta de A. Entonces B es al menos tan difícil como A, porque con un buen resolutor de B se resuelve A.

La consecuencia práctica es una estrategia de demostración. Para probar que un problema nuevo es difícil, se elige un problema conocido como difícil y se reduce a él. Así se construye una cadena de problemas NP-completos, todos equivalentes en dificultad. El primer eslabón de la cadena lo da el teorema de Cook-Levin, y desde ahí cada problema nuevo se incorpora por reducción.

### Resolver bien un problema difícil

Saber que un problema es NP-duro no es una sentencia de muerte, es un mapa. Indica que no se debe esperar un algoritmo general, exacto y rápido, salvo que P sea igual a NP. A partir de ahí se abren cuatro caminos prácticos. Se pueden resolver solo los casos pequeños de manera exacta. Se puede buscar una aproximación con garantía. Se puede explotar un parámetro pequeño. O se pueden usar heurísticas, que funcionan bien en la práctica pero no tienen demostración de calidad.

Elegir el camino depende de lo que se necesita: exactitud, velocidad o ambas cosas. Conocer la clase del problema ahorra meses de buscar un algoritmo que probablemente no existe.

## Ejemplos guiados

Los números de estos ejemplos se han calculado ejecutando código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Los casos son ficticios.

### Ejemplo 1: cuándo manda el término de mayor grado

Queremos demostrar que el coste tres n al cuadrado más diez n más cinco es O de n al cuadrado. Probamos la constante cuatro y buscamos desde qué n se cumple que tres n al cuadrado más diez n más cinco es menor o igual que cuatro n al cuadrado.

Paso 1: pasamos todo a un lado. La condición equivale a n al cuadrado menos diez n menos cinco mayor o igual que cero. Paso 2: probamos valores. Con n igual a diez, el coste real es cuatrocientos cinco y cuatro n al cuadrado es cuatrocientos: todavía no se cumple. Con n igual a once, el coste real es cuatrocientos setenta y ocho y la cota es cuatrocientos ochenta y cuatro: ya se cumple. Paso 3: para n mayor o igual que once la desigualdad sigue cumpliéndose, porque n al cuadrado menos diez n menos cinco crece al aumentar n. Elegimos entonces la constante cuatro y el punto de partida once, y la definición queda satisfecha.

Una lección importante: las constantes no son únicas. Con la constante cinco, el punto de partida es más pequeño; con constantes más holgadas, casi cualquier n sirve. Lo que la definición pide es que exista algún par, no que sea óptimo.

```python
for n in range(9, 14):
    print(n, 3*n*n + 10*n + 5, 4*n*n, 3*n*n + 10*n + 5 <= 4*n*n)
```

### Ejemplo 2: búsqueda lineal frente a binaria

Una lista de un millón de números está ordenada y queremos saber si un valor está. La búsqueda lineal los recorre hasta encontrarlo: en el peor caso, un millón de comparaciones. La búsqueda binaria mira el elemento del medio y descarta la mitad en cada paso.

Paso 1: tras la primera comparación quedan quinientos mil candidatos. Paso 2: tras la segunda, doscientos cincuenta mil. Y así sucesivamente. Paso 3: el número de pasos es cuántas veces se puede dividir el millón por dos antes de llegar a uno, que es el logaritmo en base dos redondeado hacia arriba del millón más uno: veinte comparaciones en el peor caso.

Comprobación: con una lista de mil elementos, el programa cuenta como máximo diez comparaciones, y el logaritmo en base dos de mil uno, redondeado hacia arriba, es diez. Coinciden. La diferencia entre un millón y veinte no es un detalle: es lo que separa recorrer una biblioteca entera de abrir unas pocas veces un diccionario por la mitad.

```python
import math
def bs(a, x):
    lo, hi, c = 0, len(a) - 1, 0
    while lo <= hi:
        m = (lo + hi) // 2
        c += 1
        if a[m] == x: return c
        lo, hi = (m + 1, hi) if a[m] < x else (lo, m - 1)
    return c
a = list(range(1000))
print(max(bs(a, x) for x in range(-1, 1001)), math.ceil(math.log2(1001)))
print(math.ceil(math.log2(1_000_001)))
```

### Ejemplo 3: encontrar frente a verificar en la suma de un subconjunto

Tenemos el conjunto tres, treinta y cuatro, cuatro, doce, cinco y dos, y la meta nueve. ¿Algún subconjunto suma nueve?

Paso 1, buscar: hay dos elevado a seis, es decir, sesenta y cuatro subconjuntos. El programa los recorre todos y encuentra dos que suman nueve: cuatro más cinco, y tres más cuatro más dos. Paso 2, verificar: si alguien entrega el certificado cuatro y cinco, solo hay que sumar dos números y comparar con nueve. Es inmediato.

La diferencia crece con el tamaño. Con diez números hay mil veinticuatro subconjuntos; en un caso construido, con las cifras doscientos sesenta y siete, cuatrocientos noventa y tres, ochocientos sesenta y nueve, novecientos sesenta y uno, mil, mil ciento cincuenta y tres, mil doscientos cuarenta y seis, mil quinientos noventa y ocho, mil setecientos sesenta y seis y mil novecientos veintidós, y la meta cinco mil ochocientos cuarenta y dos, hay exactamente un subconjunto que funciona: ochocientos sesenta y nueve, novecientos sesenta y uno, mil, mil doscientos cuarenta y seis y mil setecientos sesenta y seis. Comprobarlo son cuatro sumas; encontrarlo por fuerza bruta son mil veinticuatro intentos. Con cien números serían más de un millón de billones de billones, y ahí se ve por qué el problema pertenece a NP sin que se sepa si está en P.

Una advertencia honesta: existe un método de programación dinámica que resuelve este problema con un coste proporcional al número de elementos por la meta. Parece polinómico, pero la meta se escribe con pocos dígitos y su valor puede ser exponencial en esa longitud. Es lo que se llama un algoritmo pseudopolinómico.

```python
import itertools
S = [3, 34, 4, 12, 5, 2]; T = 9
print([c for r in range(len(S)+1) for c in itertools.combinations(S, r) if sum(c) == T], 2**len(S))
```

### Ejemplo 4: una reducción entre conjunto independiente y cobertura

Tomemos un grafo de seis vértices numerados de cero a cinco, con aristas entre cero y uno, uno y dos, dos y tres, tres y cuatro, cuatro y cinco, cinco y cero, y una más entre uno y cuatro. Es un ciclo de seis con una cuerda.

Paso 1: buscamos el mayor conjunto independiente, sin aristas entre sus miembros. Una búsqueda exhaustiva da tamaño tres, con los vértices cero, dos y cuatro. Paso 2: tomamos el complemento, que son los vértices uno, tres y cinco. Paso 3: comprobamos que toca cada arista: la arista cero-uno tiene el uno, la uno-dos tiene el uno, la dos-tres el tres, la tres-cuatro el tres, la cuatro-cinco el cinco, la cinco-cero el cinco y la uno-cuatro el uno. Es una cobertura de tamaño tres, y la búsqueda exhaustiva confirma que es mínima.

La relación general es que un conjunto independiente de tamaño k existe si y solo si hay una cobertura de tamaño n menos k. Aquí seis menos tres son tres. La reducción tarda lo que tarda restar. Por eso las dos versiones de decisión tienen la misma dificultad: si una se resolviera en tiempo polinómico, la otra también.

### Ejemplo 5: el coste amortizado de un arreglo dinámico

Un arreglo empieza con capacidad uno. Cada vez que se llena, duplica su capacidad y copia todo lo que había. Añadimos mil elementos.

Paso 1: las copias ocurren cuando el tamaño es uno, dos, cuatro, ocho y así hasta quinientos doce. Paso 2: la suma de esas copias es uno más dos más cuatro hasta quinientos doce, que vale mil veintitrés, una unidad menos que mil veinticuatro. Paso 3: el trabajo total son mil escrituras de los elementos nuevos más mil veintitrés copias, es decir, dos mil veintitrés. Dividido entre mil inserciones da dos coma cero veintitrés escrituras por inserción.

El resultado explica la frase «O de uno amortizado»: una inserción aislada puede costar quinientas doce copias, pero cualquier secuencia de n inserciones cuesta menos de dos n escrituras. Si el arreglo creciera sumando una cantidad fija en lugar de duplicar, el coste total sería cuadrático. La estrategia de crecimiento importa.

### Ejemplo 6: un algoritmo de aproximación para la cobertura

Seguimos con el mismo grafo del ejemplo cuatro. El algoritmo toma una arista cualquiera que no toque lo ya elegido, mete sus dos extremos en la cobertura y repite.

Paso 1: la primera arista es cero-uno, se eligen los vértices cero y uno. Paso 2: la arista uno-dos ya está tocada; la dos-tres es nueva, y se eligen dos y tres. Paso 3: la tres-cuatro está tocada; la cuatro-cinco es nueva, y se eligen cuatro y cinco. Las aristas restantes ya están cubiertas.

El algoritmo devuelve seis vértices y el óptimo es tres. La razón es exactamente dos. La garantía general es que nunca se supera el doble del óptimo, porque las aristas elegidas no comparten vértices y cualquier cobertura debe usar al menos un extremo de cada una. Obtener esa garantía no exige resolver el problema exacto; ese es el valor de un algoritmo de aproximación.

### Ejemplo 7: crecimiento de las llamadas recursivas

La recursión ingenua de Fibonacci calcula el término n llamándose con n menos uno y n menos dos. Para n igual a veinte, el programa realiza veintiún mil ochocientas noventa y una llamadas para obtener el valor seis mil setecientos sesenta y cinco. La razón es que repite subproblemas: calcula la misma cantidad una y otra vez.

Anotando los resultados ya obtenidos, es decir, memorizando, cada valor se calcula una sola vez y el coste pasa de exponencial a lineal. Es el ejemplo clásico de cómo el análisis de complejidad guía una mejora concreta. Mirar la recurrencia que describe el número de llamadas, y que es de la misma forma que la de Fibonacci, es justo lo que se aprende en el bloque anterior de recurrencias.

```python
calls = 0
def f(n):
    global calls
    calls += 1
    return n if n < 2 else f(n-1) + f(n-2)
print(f(20), calls)
```

### Ejemplo 8: cuántos años tarda una fuerza bruta

Supón un equipo que ejecuta mil millones de pasos por segundo. Un algoritmo de dos elevado a n pasos tarda, con n igual a veinte, alrededor de una milésima de segundo. Con n igual a cincuenta tarda unos trece días, con sesenta, unos treinta y siete años; con cien, unos cuarenta billones de años, es decir, miles de veces la edad estimada del universo.

Compara con un coste cuadrático: con n igual a cien mil, son diez mil millones de pasos, unos diez segundos. La moraleja es doble. Primero, el exponencial es inalcanzable para tamaños modestos. Segundo, comprarse un equipo mil veces más veloz solo suma unos diez al tamaño abordable de un algoritmo de dos elevado a n, porque mil es aproximadamente dos elevado a diez. Esa es la razón de que hardware y análisis de complejidad no se sustituyan entre sí.

## Errores frecuentes y malentendidos

Estos tropiezos se repiten en casi todos los cursos. Reconocerlos de antemano es la mejor vacuna.

- **Creer que NP significa «no polinómico».** Significa «polinómico no determinista». Todos los problemas de P están en NP. La pregunta abierta es si hay problemas en NP que no estén en P.
- **Pensar que «difícil» significa «sin solución».** Un problema NP-completo tiene algoritmos exactos que siempre terminan. Solo sabemos que, hasta hoy, no se conoce ninguno polinómico.
- **Usar O como si fuera igualdad.** Decir que un algoritmo es O de n al cuadrado no impide que sea también O de n al cubo, porque la cota superior puede ser holgada. Si se quiere el ritmo exacto, se usa theta.
- **Olvidar el tamaño real de la entrada.** Un algoritmo que cuenta hasta el valor de un número es lineal en el valor, pero exponencial en el número de cifras.
- **Creer que un coste polinómico siempre es práctico.** Un polinomio de grado alto o con constantes gigantes es inutilizable. La clase P es una idealización, no una promesa.
- **Creer que un coste exponencial es siempre inútil.** Para tamaños pequeños, o con parámetros pequeños, puede ser perfectamente aceptable. De ahí nace la complejidad parametrizada.
- **Confundir caso promedio con amortizado.** El promedio depende de una distribución de entradas; el amortizado es una garantía sobre cualquier secuencia de operaciones.
- **Reducir en la dirección equivocada.** Para probar que B es difícil se reduce un problema difícil conocido a B, no B al problema conocido.
- **Pensar que la dificultad computacional equivale a azar.** Un problema difícil tiene respuesta fija y bien definida. Un sorteo genuinamente aleatorio no tiene respuesta calculable de antemano. Resolver P contra NP no cambia esto.
- **Imaginar que un ordenador cuántico resuelve los NP-completos con facilidad.** No se sabe que lo haga. Existen algoritmos cuánticos con ventajas demostradas para problemas concretos, pero no hay un resultado general que los incluya todos.
- **Confundir indecidible con intratable.** Intratable es costoso pero resoluble. Indecidible es irresoluble por cualquier algoritmo, sin importar el tiempo.
- **Medir solo operaciones y olvidar la memoria o el movimiento de datos.** Un algoritmo con pocas operaciones puede ser lento si lee mal los datos o gasta más memoria de la disponible.

## Glosario bilingüe

- **Algoritmo / algorithm**: procedimiento finito y no ambiguo que resuelve un problema.
- **Notación O / big-O notation**: cota superior asintótica del crecimiento de un coste.
- **Omega / big-Omega**: cota inferior asintótica del crecimiento.
- **Theta / big-Theta**: cota ajustada: superior e inferior a la vez.
- **Peor caso / worst case**: coste máximo sobre todas las entradas de un tamaño.
- **Caso promedio / average case**: coste esperado sobre una distribución de entradas.
- **Coste amortizado / amortized cost**: coste medio por operación garantizado sobre una secuencia.
- **Problema de decisión / decision problem**: problema cuya respuesta es sí o no.
- **Problema de optimización / optimization problem**: problema que pide el mejor valor posible.
- **Clase P / class P**: decisión resoluble en tiempo polinómico.
- **Clase NP / class NP**: decisión con certificados verificables en tiempo polinómico.
- **Certificado o testigo / certificate or witness**: pista corta que permite verificar un sí.
- **Verificador / verifier**: algoritmo que comprueba un certificado.
- **Reducción polinómica / polynomial-time reduction**: traducción eficiente entre problemas.
- **NP-completo / NP-complete**: problema de NP al que se reduce todo NP.
- **NP-duro / NP-hard**: al menos tan difícil como todo NP, pertenezca o no a NP.
- **Satisfacibilidad (SAT) / satisfiability**: problema de decidir si una fórmula lógica puede ser verdadera.
- **Teorema de Cook-Levin / Cook-Levin theorem**: SAT es NP-completo.
- **Complejidad espacial / space complexity**: memoria de trabajo necesaria.
- **PSPACE / PSPACE**: problemas resolubles con memoria polinómica.
- **BPP / BPP**: problemas resolubles en tiempo polinómico con azar y error acotado.
- **Algoritmo de aproximación / approximation algorithm**: algoritmo eficiente con garantía respecto al óptimo.
- **Razón de aproximación / approximation ratio**: factor máximo entre la solución obtenida y el óptimo.
- **Complejidad parametrizada / parameterized complexity**: análisis del coste según un parámetro además de n.
- **Cota inferior / lower bound**: mínimo de trabajo inevitable para un problema.
- **Modelo RAM / RAM model**: máquina con memoria direccionable y operaciones básicas en un paso.
- **Máquina de Turing / Turing machine**: modelo de cálculo con cinta, cabezal y reglas.
- **Decidible / decidable**: existe un algoritmo que siempre termina con la respuesta correcta.
- **Indecidible / undecidable**: no existe tal algoritmo.
- **Problema de la parada / halting problem**: decidir si un programa termina; es indecidible.
- **Complejidad de consultas / query complexity**: número de lecturas de la entrada.
- **Memoria jerárquica / memory hierarchy**: niveles de memoria con velocidades y tamaños distintos.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás medir el coste de un algoritmo sencillo contando pasos, expresarlo con O, omega y theta, y justificar la elección de las constantes en la definición. Podrás ordenar de menos a más costosas las funciones habituales y explicar con cifras por qué una exponencial se vuelve inalcanzable.

Podrás definir P, NP y NP-completitud sin confundir sus nombres, explicar qué es un certificado y construir uno para un problema dado. Podrás reducir un problema a otro en tiempo polinómico, justificar las dos direcciones del «si y solo si» y decir qué demuestra y qué no demuestra esa reducción.

Podrás distinguir un problema NP-duro de uno NP-completo, y proponer, ante un problema difícil, cuatro vías de ataque: casos pequeños exactos, aproximación con garantía, parámetro pequeño o heurística. Podrás explicar el coste amortizado de un arreglo dinámico y por qué difiere del promedio.

Podrás explicar qué miden la complejidad espacial, de entrada y salida y de consultas, y qué es un límite inferior. Podrás exponer, con la idea de la diagonalización, por qué el problema de la parada es indecidible.

Y, por encima de todo, podrás separar tres ideas que suelen mezclarse: lo difícil de calcular, lo imposible de decidir y lo genuinamente aleatorio. Esa distinción es la que se lleva el resto del programa.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con una necesidad: comparar algoritmos con un lenguaje que no dependa de la máquina. De ahí nacen la O, la omega y la theta, que se estudian en ese orden y se juntan en una sola idea. Con esa herramienta se pasa de algoritmos a problemas.

La clase P recoge los problemas que se resuelven en tiempo polinómico. La clase NP amplía la mirada a los que se verifican en tiempo polinómico. Surge entonces la pregunta de si ambas coinciden, y para explorarla hace falta una forma de comparar dificultades: las reducciones. Una reducción permite decir que un problema es al menos tan difícil como otro. Cuando un problema de NP es al menos tan difícil como todos los demás, es NP-completo.

Con ese concepto se abre una cadena de preguntas. ¿Cómo se prueba que el primer problema es completo? Con el teorema de Cook-Levin. ¿Y los problemas que son difíciles pero no están en NP? Son los NP-duros. ¿Qué se hace en la práctica con ellos? Se aproximan, se parametrizan o se tratan con heurísticas. La complejidad parametrizada y los algoritmos de aproximación son las respuestas de ingeniería a una teoría que, a primera vista, solo trae malas noticias.

Por otro lado, el coste no es solo tiempo. La complejidad espacial introduce la memoria y desemboca en PSPACE. El azar entra en BPP. La amortización y el análisis de peor caso y promedio afinan qué se mide. Los costes de entrada y salida, y de consultas, miden otras cosas: mover datos y hacer preguntas.

Las últimas clases cierran el arco. Los límites inferiores dicen cuándo no se puede mejorar. La indecidibilidad dice que hay preguntas sin algoritmo alguno. Y la clase final vuelve a la advertencia con la que empezó el bloque: la dificultad de cálculo no es azar ni imposibilidad. Si recorres el mapa del principio, verás que cada clase de la segunda fase es una variación o una consecuencia de algo ya visto en la primera, que es lo que se busca.

## Debates abiertos y límites

La complejidad computacional tiene preguntas centrales que nadie ha resuelto, y conviene saberlo para no presentar como hechos lo que son conjeturas.

La más famosa es si P es igual a NP. La inmensa mayoría de la comunidad cree que no son iguales, pero no existe demostración. Se incluye entre los siete problemas del milenio del Instituto Clay; la descripción oficial debe consultarse en la fuente primaria. La dificultad de demostrar una separación se debe, en parte, a que las técnicas conocidas tienen limitaciones demostradas, y no está claro qué idea nueva haría falta.

Otra pregunta abierta es si el azar ayuda de forma esencial. Se conjetura que BPP es igual a P, es decir, que todo lo que se hace con azar eficiente podría hacerse sin azar con una pérdida solo polinómica, pero no se ha probado. Tampoco se sabe si PSPACE es distinto de P. Lo que sí se conoce son las inclusiones: P dentro de NP, NP dentro de PSPACE y P dentro de BPP.

Hay también límites de la propia teoría. El peor caso puede ser pesimista: algunos problemas NP-completos se resuelven rápido en casi todos los casos reales, y algunos algoritmos con mal peor caso son excelentes en la práctica. La teoría asintótica olvida las constantes. Y la idea de que «polinómico equivale a eficiente» es una convención útil, no una verdad física.

Un límite que conviene subrayar es el vínculo con el azar. Resolver o no P contra NP no cambiaría la imposibilidad de predecir un sorteo genuinamente aleatorio. La IA y la computación cuántica no predicen sorteos genuinamente aleatorios. Lo que sí cambiaría, si P fuera igual a NP de forma práctica, sería la seguridad de muchos sistemas criptográficos, y de ello se ocupan los bloques de criptografía y seguridad.

Por último, una advertencia general. Los ejemplos de este bloque son ejercicios ficticios de complejidad y no recomendaciones de ninguna clase. Cualquier afirmación sobre fechas, nombres o enunciados exactos de teoremas debe contrastarse con las fuentes originales antes de citarse.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes clases aunque el título te suene conocido. Las de la segunda fase dan por sabidas las de la primera, y las dos primeras, sobre O y omega, sostienen todo lo demás. Una buena rutina por clase tiene cinco pasos.

Primero, lee la ficha y escribe en una frase qué pregunta responde. Segundo, lee la explicación sin ordenador y anota lo que no entiendas. Tercero, resuelve a mano los ejemplos antes de mirar la solución. Cuarto, comprueba con código y observa las diferencias. Quinto, haz la autoevaluación y regresa a la explicación solo para lo que fallaste.

Reparte el esfuerzo con sentido. Las clases de notación asintótica piden práctica con muchas funciones distintas: haz diez demostraciones con constantes y puntos de partida. Las de P, NP y reducciones piden paciencia con las definiciones: escríbelas con tus palabras y ponles ejemplos y contraejemplos. Las de indecidibilidad piden volver a leer la prueba de diagonalización hasta poder contarla sin mirar.

Una técnica útil es medir de verdad. Escribe un algoritmo, cuéntale los pasos, ejecútalo con varios tamaños y comprueba que las cuentas coinciden con tu fórmula. Ver cómo una exponencial se escapa en una pantalla enseña más que diez párrafos. Otra técnica es construir tu propio catálogo de problemas: para cada uno, anota su versión de decisión, su certificado, su mejor algoritmo conocido y su clase.

Mantén también un cuaderno de errores donde anotes cada fallo, su causa y cómo detectarlo. Los más comunes de este bloque son confundir la dirección de una reducción, olvidar cómo se mide la entrada y usar O donde debía ir theta. Y recuerda que estudiar poco cada día supera con creces estudiar mucho una vez a la semana.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veinticinco clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los ocho ejemplos guiados de este documento y justificar cada paso.

Como prueba final, intenta lo siguiente sin mirar. Demuestra que un polinomio de segundo grado es O de n al cuadrado, eligiendo constante y punto de partida. Explica por qué la búsqueda binaria necesita unas veinte comparaciones para un millón de elementos. Construye un certificado para un problema de NP y di quién lo verifica y cuánto cuesta. Reduce conjunto independiente a cobertura de vértices e indica las dos direcciones del «si y solo si». Calcula el coste amortizado de duplicar un arreglo. Y cuenta con tus palabras por qué el problema de la parada no tiene solución algorítmica y por qué eso no es lo mismo que decir que es difícil.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las veinticinco son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Cormen, T. H., Leiserson, C. E., Rivest, R. L. y Stein, C., *Introduction to Algorithms*: texto clásico para notación asintótica, amortización y análisis de algoritmos. Consulta en línea no verificada de la edición concreta.
- Sipser, M., *Introduction to the Theory of Computation*: manual estándar sobre máquinas de Turing, clases P y NP, NP-completitud e indecidibilidad. Consulta en línea no verificada de la edición.
- Garey, M. R. y Johnson, D. S., *Computers and Intractability: A Guide to the Theory of NP-Completeness*: catálogo clásico de problemas NP-completos y de técnicas de reducción. Consulta en línea no verificada.
- Arora, S. y Barak, B., *Computational Complexity: A Modern Approach*: referencia moderna sobre clases como PSPACE y BPP y sobre cotas inferiores. Consulta en línea no verificada de la edición.
- Turing, A. M., «On Computable Numbers, with an Application to the Entscheidungsproblem»: artículo fundacional sobre cómputo e indecidibilidad. Consulta en línea no verificada de los datos de publicación.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B09 Recurrencias](../B09/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B11 Conteo básico →](../B11/README.md)**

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
