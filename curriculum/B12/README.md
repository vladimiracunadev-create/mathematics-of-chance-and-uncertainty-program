<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 12 — Conteo avanzado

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

**[← B11 Conteo básico](../B11/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B13 Cobertura combinatoria →](../B13/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 12 — Conteo avanzado](../../assets/diagramas/bloques/B12.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Contar parece lo más fácil del mundo. Se señala un objeto, luego otro, y se dice uno, dos, tres. Sin embargo, cuando los objetos son colocaciones, repartos, caminos o colores de un collar, contar bien se vuelve un arte. Este bloque es la continuación natural del conteo básico: ahora las listas son demasiado grandes para escribirlas y las repeticiones se disfrazan de casos distintos.

La pregunta que recorre todo el bloque es sencilla de enunciar y difícil de responder: ¿cuántos objetos hay de cierto tipo, sin contar ninguno dos veces ni dejar ninguno fuera? Con el conteo básico ya sabes ordenar, elegir y repartir. Aquí aprendes a contar cuando una condición lo complica todo, por ejemplo «nadie se queda en su sitio» o «dos colocaciones que se parecen cuentan como una».

El bloque se organiza en torno a seis familias de ideas. La primera es excluir y encajar: la inclusión-exclusión, el principio del palomar y los desordenamientos. La segunda es repartir y agrupar: particiones de números, números de Stirling, números de Bell y permutaciones según sus ciclos. La tercera son los caminos y los números de Catalan. La cuarta es la simetría: grupos, órbitas, el lema de Burnside y el índice de ciclos de Pólya. La quinta son las funciones generadoras, que convierten una sucesión de resultados en una sola expresión algebraica. La sexta mira desde fuera: el doble conteo, las aproximaciones y el método probabilístico.

Al final de la ruta de este bloque sabrás decidir qué herramienta usar ante un problema de conteo. A veces es sumar con signos alternados. A veces es dividir por una simetría. A veces es una recurrencia, y a veces es una fórmula aproximada que basta para saber el orden de magnitud. Elegir bien es la mitad del trabajo.

Una advertencia de honestidad. Este documento es una guía de estudio. El temario de las veinticuatro clases está revisado, pero ninguna de ellas está todavía desarrollada: son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Todo lo que lees aquí describe lo que se estudiará y no sustituye a una clase terminada ni revisada por una persona ajena al proyecto. Los números de los ejemplos sí se han comprobado ejecutando código.

Dos aclaraciones sobre el espíritu del programa. Esto es matemática de conteo, no una guía de apuestas: los juegos de azar aparecen solo como lugar donde la combinatoria nació y como fuente de ejemplos limpios, sin ninguna recomendación de juego. Y los casos son siempre ficticios o abstractos, sin datos personales.

## Por qué está en ese lugar de la ruta

El bloque tiene dos prerrequisitos: [B09](../B09/README.md), que trata de recurrencias, y [B11](../B11/README.md), que trata de conteo básico. La razón es doble. Del conteo básico se hereda el vocabulario: factoriales, permutaciones, combinaciones, coeficientes binomiales, estrellas y barras, y la regla de contar por complemento. Sin ese vocabulario, las primeras páginas de este bloque se leen en un idioma desconocido.

De las recurrencias se hereda una forma de pensar. Muchos de los objetos de este bloque no tienen una fórmula directa sencilla, pero sí una regla que relaciona el caso de tamaño n con casos más pequeños. Los números de Stirling, los de Bell, los de Catalan y las particiones se calculan así. Además, las funciones generadoras que ya asomaron en la tabla de temas de recurrencias reaparecen aquí como herramienta principal.

La justificación del bloque en el currículo es ampliar los métodos de conteo con simetrías, recurrencias y análisis de casos. Esa frase resume el tránsito: del conteo «de una sola pasada» al conteo con estructura.

¿Y por qué antes de la probabilidad más seria? Porque en un espacio de resultados igualmente probables, calcular una probabilidad es contar casos favorables y casos posibles. Si no sabes contar bien, la probabilidad hereda el error. Cuando más adelante aparezca la probabilidad de que un reparto no deje a nadie en su sitio, o la de que dos personas compartan cumpleaños, el trabajo ya estará hecho aquí.

Hay también un motivo de método. En este bloque se aprende a verificar un conteo con un programa pequeño que enumera todos los casos de un tamaño reducido. Ese hábito, comprobar con casos pequeños, será útil en todo el resto del programa, incluso en bloques donde la enumeración completa ya no sea posible.

## Antes de empezar

Necesitas tener claras estas ideas del conteo básico. La regla de la suma: si hay a maneras de hacer algo o b maneras de hacer otra cosa, y ambas son excluyentes, hay a más b en total. La regla del producto: si hay a maneras de hacer un paso y, para cada una, b maneras de hacer el siguiente, hay a por b. El factorial de n, que se escribe n!, es el producto de los números de 1 a n y cuenta las maneras de ordenar n objetos distintos. El coeficiente binomial C(n,k), que se lee «n sobre k», cuenta las maneras de elegir k objetos entre n sin importar el orden.

También conviene recordar el triángulo de Pascal, la regla C(n,k) = C(n-1,k-1) + C(n-1,k) y la técnica de estrellas y barras, que cuenta repartos de objetos idénticos en cajas distintas. Si alguna de estas ideas está oxidada, repasa [B11](../B11/README.md) antes de seguir.

De las recurrencias necesitas la capacidad de leer una definición del tipo «el término n depende de los anteriores» y de calcular los primeros términos a mano. No hace falta resolver ecuaciones características; basta con calcular paso a paso.

En cuanto a herramientas, se usa Python como cuaderno de comprobación. Los fragmentos son cortos y emplean sobre todo `math.comb`, `math.factorial`, `math.gcd`, `itertools` y la memoización con `functools.lru_cache`. Lo importante no es programar bien, sino leer un resultado y compararlo con el tuyo.

Tres hábitos te servirán todo el bloque. El primero es probar siempre con n pequeño, por ejemplo n igual a 3 o a 4, y enumerar a mano. El segundo es preguntarse «¿qué estoy contando exactamente?» antes de escribir una fórmula. El tercero es sospechar de los resultados que no son enteros: un conteo siempre da un número entero no negativo, y si tu fórmula da una fracción, hay un error en algún sitio. Más adelante verás que el lema de Burnside divide entre un número y aun así produce un entero, y que eso no es casualidad sino una verificación gratuita.

Una nota sobre palabras. Algunos términos vienen del inglés y se usan tal cual en la literatura: derangement para el desordenamiento total, y la palabra «cycle index» para el índice de ciclos. Aquí daremos el término español y el inglés la primera vez, y los reunimos en el glosario bilingüe del final.

## Mapa del bloque

El bloque tiene veinticuatro clases en dos fases. La primera fase, el núcleo conceptual, reúne diez clases: inclusión-exclusión, palomar, derangements, particiones, Stirling, Catalan, Pólya, Burnside, órbitas y funciones generadoras. La segunda fase, profundización y transferencia, reúne catorce clases que generalizan, conectan y ponen a prueba lo anterior.

El diagrama siguiente muestra cómo se apoyan las ideas. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  B11[Conteo básico B11] --> IE[Inclusión-exclusión]
  B11 --> PA[Palomar]
  IE --> DE[Derangements]
  IE --> IG[Inclusión-exclusión generalizada]
  B11 --> PT[Particiones]
  PT --> ST[Números de Stirling]
  ST --> BE[Números de Bell]
  ST --> PC[Permutaciones con ciclos]
  PT --> PR[Particiones restringidas]
  B09[Recurrencias B09] --> CA[Catalan]
  CA --> DY[Caminos de Dyck]
  B09 --> FG[Funciones generadoras]
  FG --> FE[Generadoras exponenciales]
  FG --> PR
  PC --> IC[Índice de ciclos]
  GR[Acciones de grupos] --> OR[Órbitas]
  OR --> BU[Burnside]
  BU --> PO[Pólya]
  PO --> IC
  IC --> CE[Configuraciones equivalentes]
  DY --> AS[Conteo asintótico]
  FG --> AS
  AS --> EX[Exacto frente a aproximado]
  IE --> MP[Método probabilístico]
```

La primera figura agrupa las veinticuatro clases en seis familias. Cada columna reúne las clases que comparten una herramienta, y los colores distinguen las familias. Sirve para ver de un vistazo que el bloque no es una lista de trucos sueltos, sino seis maneras de resolver el mismo problema: no contar dos veces lo mismo.

![Las veinticuatro clases agrupadas en seis familias de ideas](../../assets/diagrams/B12/01-familias-de-clases.svg)

La segunda figura resume un ejemplo que usaremos más de una vez: contar los collares de cuatro cuentas con dos colores. Hay dieciséis coloraciones, pero muchas son el mismo collar girado. La tabla de la figura muestra cuántas coloraciones deja fijas cada giro: dieciséis, dos, cuatro y dos. La media de esos cuatro números es seis, y seis es el número de collares distintos. Esa es la idea de Burnside en una sola imagen, y la clase correspondiente la explica con calma.

![Cuatro giros de un collar y la media que da seis collares distintos](../../assets/diagrams/B12/02-burnside-collar.svg)

Fíjate en un detalle de la numeración. Los números de las clases del núcleo avanzan de dos en dos (C01, C03 y así hasta C19), mientras que los de la profundización avanzan de uno en uno (C21 a C34). Es una herencia del programa y no indica dificultad. Lo que manda es la secuencia de estudio de la tabla de clases.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B12-C01 — Inclusión-exclusión](B12-C01.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C03 — Principio del palomar](B12-C03.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C05 — Derangements](B12-C05.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C07 — Particiones](B12-C07.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C09 — Números de Stirling](B12-C09.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C11 — Catalan](B12-C11.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C13 — Polya](B12-C13.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C15 — Burnside](B12-C15.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C17 — Conteo de órbitas](B12-C17.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C19 — Funciones generadoras](B12-C19.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C21 — Inclusión-exclusión generalizada](B12-C21.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C22 — Identidades por doble conteo](B12-C22.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C23 — Funciones generadoras exponenciales](B12-C23.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C24 — Particiones restringidas](B12-C24.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C25 — Números de Bell](B12-C25.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C26 — Permutaciones con ciclos](B12-C26.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C27 — Caminos de Dyck](B12-C27.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C28 — Acciones de grupos](B12-C28.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C29 — Lema de Burnside con ejemplos](B12-C29.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C30 — Índice de ciclos](B12-C30.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C31 — Conteo de configuraciones equivalentes](B12-C31.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C32 — Conteo asintótico](B12-C32.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C33 — Método probabilístico introductorio](B12-C33.md) | 📝 ficha (por desarrollar) | B09, B11 |
| [B12-C34 — Conteo exacto versus aproximado](B12-C34.md) | 📝 ficha (por desarrollar) | B09, B11 |
<!-- clases:fin -->

## Clase por clase

Cada descripción sigue el mismo guion: la pregunta que responde la clase, la idea central, un ejemplo breve, lo que suele costar y con qué clases conecta. Recuerda que las veinticuatro son fichas por desarrollar: aquí se explica lo que se estudia, y la redacción completa de cada clase está pendiente.

### B12-C01 — Inclusión-exclusión

La pregunta es cuántos elementos pertenecen a la unión de varios conjuntos que se solapan. Si sumas los tamaños de los conjuntos, los elementos comunes se cuentan de más. La idea central es corregir: sumas los tamaños, restas las intersecciones de a dos, vuelves a sumar las de a tres, y así con signos alternados hasta agotar los conjuntos.

Un ejemplo breve: en una clase de treinta personas, dieciocho practican natación y quince ajedrez, y seis hacen ambas cosas. Quienes hacen alguna de las dos son dieciocho más quince menos seis, es decir, veintisiete. Tres personas no hacen ninguna.

Lo que suele costar es ver qué conjuntos conviene elegir y calcular bien las intersecciones. También cuesta recordar que los signos alternan. Se conecta con la regla de la suma y el conteo por complemento de [B11](../B11/README.md), y prepara a Derangements, a la versión generalizada de la clase C21 y al método probabilístico de la clase C33.

### B12-C03 — Principio del palomar

La pregunta es qué se puede asegurar sin calcular nada. El principio dice que si repartes más objetos que cajas, alguna caja recibe al menos dos. Parece trivial, pero permite demostrar que algo existe sin construirlo y sin contar nada.

Un ejemplo breve: entre trece personas, al menos dos nacieron el mismo mes, porque hay doce meses. No sabemos cuáles ni qué mes, solo que existe una coincidencia. La versión general dice que, con n objetos en m cajas, alguna caja recibe al menos el techo de n dividido entre m.

Lo difícil no es el enunciado, sino decidir quiénes son las cajas y quiénes los objetos. Casi todo el trabajo está en esa elección. Se conecta con el conteo básico y con la clase de método probabilístico, donde también se asegura que algo existe sin exhibirlo. Es la clase más corta del núcleo, pero entrena una forma de pensar que se repite.

### B12-C05 — Derangements

Un derangement, o desordenamiento total, es una permutación en la que nadie queda en su sitio original. La pregunta es cuántas hay entre las n! permutaciones de n elementos. Un caso clásico: n personas dejan su sombrero a la entrada y los recogen al azar; ¿de cuántas maneras nadie recupera el suyo?

La idea central es aplicar la inclusión-exclusión a la propiedad «el elemento i queda fijo». El resultado es una suma alternada que da 0, 1, 2, 9, 44, 265 para n de 1 a 6. Sorprende que la proporción de derangements entre todas las permutaciones se acerque enseguida a 0,3679, que es uno dividido entre el número e.

Cuesta aceptar que esa proporción casi no dependa de n. Se conecta con la clase C01, de la que es la primera aplicación seria, con las recurrencias de B09, porque los derangements cumplen una, y con el conteo de permutaciones según sus ciclos de la clase C26.

### B12-C07 — Particiones

Una partición de un entero n es una manera de escribirlo como suma de enteros positivos sin importar el orden. La pregunta es cuántas hay. Las particiones de 4 son cinco: 4, 3+1, 2+2, 2+1+1 y 1+1+1+1. El número de particiones de n se escribe p(n) y crece rápido: p(10) vale 42.

La idea central es que aquí, a diferencia de las composiciones, el orden de los sumandos no importa. Eso rompe las fórmulas directas y obliga a usar recurrencias o a ordenar los sumandos de mayor a menor. Se estudia el diagrama de Ferrers, que dibuja una partición como filas de puntos, y la partición conjugada, que se obtiene girando el diagrama.

Lo que cuesta es distinguir particiones de un entero (sumandos indistinguibles) de particiones de un conjunto (objetos distintos), que son cosas diferentes y se confunden a menudo. La segunda aparece en la clase siguiente. Se conecta con las funciones generadoras de C19 y con las particiones restringidas de C24.

### B12-C09 — Números de Stirling

Los números de Stirling de segunda clase, S(n,k), cuentan de cuántas maneras se puede repartir un conjunto de n objetos distintos en k grupos no vacíos, sin importar el orden de los grupos. La pregunta es cómo calcularlos sin enumerar todos los repartos.

La idea central es una recurrencia: el objeto nuevo o forma un grupo propio, o se une a uno de los k grupos ya existentes. Eso da S(n,k) igual a k por S(n-1,k) más S(n-1,k-1). Un ejemplo breve: S(4,2) vale 7, porque hay siete maneras de partir cuatro objetos en dos grupos no vacíos.

Cuesta distinguir estos números de los coeficientes binomiales y recordar que los grupos no están etiquetados. También hay números de Stirling de primera clase, que cuentan permutaciones por ciclos y se ven en la clase C26. Se conecta con las funciones sobreyectivas, con la inclusión-exclusión y con los números de Bell de C25.

### B12-C11 — Catalan

Los números de Catalan, 1, 1, 2, 5, 14, 42, 132, aparecen en problemas de apariencia muy distinta: paréntesis bien emparejados, árboles binarios, formas de triangular un polígono, caminos que no cruzan una diagonal. La pregunta es qué tienen en común y cómo se calculan.

La idea central es que todos esos problemas obedecen la misma recurrencia: el número de tamaño n+1 se obtiene sumando productos de números de tamaños complementarios. Además existe una fórmula cerrada, el coeficiente binomial C(2n,n) dividido entre n+1.

Un ejemplo breve: con tres pares de paréntesis hay cinco expresiones válidas, entre ellas «((()))» y «()()()». Lo que cuesta es reconocer un problema de Catalan disfrazado. El truco es preguntarse si hay una estructura que se parte en dos partes del mismo tipo. Se conecta con las recurrencias de B09 y con los caminos de Dyck de C27.

### B12-C13 — Polya

La pregunta es cuántos objetos distintos hay cuando dos objetos que se obtienen uno del otro por una simetría se consideran el mismo. Colorear los vértices de un cuadrado es un ejemplo: si lo giras, la coloración cambia de lugar, pero el dibujo es esencialmente el mismo.

La idea central de la teoría de Pólya es contar los objetos «salvo simetría» con una fórmula que sale de las propiedades del grupo de simetrías. Antes de llegar a las fórmulas, la clase presenta el problema con calma: qué significa «el mismo», qué simetrías se permiten y por qué el conteo ingenuo, que da dieciséis coloraciones, cuenta de más.

Cuesta aceptar que dos cosas distintas en el papel cuenten como una. También cuesta decidir si las reflexiones se permiten o solo los giros. Esta clase es la puerta de entrada de la cadena de simetría: sigue Burnside en C15, las órbitas en C17 y las acciones de grupos en C28.

### B12-C15 — Burnside

El lema de Burnside, también llamado lema de Cauchy-Frobenius, responde a la pregunta de la clase anterior con una fórmula: el número de objetos distintos salvo simetría es la media, sobre todas las simetrías, del número de objetos que cada simetría deja fijos. No hace falta enumerar los objetos distintos; basta contar fijos.

Un ejemplo breve: collares de cuatro cuentas con dos colores. Las cuatro rotaciones dejan fijas dieciséis, dos, cuatro y dos coloraciones. La media es veinticuatro entre cuatro, es decir, seis. Es justo el ejemplo de la segunda figura.

Lo difícil es calcular cuántas coloraciones deja fijas cada simetría. Se resuelve mirando los ciclos en que la simetría parte las posiciones: cada ciclo debe tener un solo color. Se conecta con las órbitas de C17 y con el índice de ciclos de C30.

### B12-C17 — Conteo de órbitas

Una órbita es el conjunto de objetos que se obtienen unos de otros aplicando las simetrías. La pregunta es cómo contar órbitas en lugar de objetos. Contar órbitas es contar «cosas distintas salvo simetría», que es lo que se estudió en las clases anteriores desde otro ángulo.

La idea central es que el conjunto de todos los objetos se parte en órbitas, igual que una clase se parte en equipos. Cada objeto pertenece a una sola órbita. Un ejemplo breve: bajo las rotaciones del cuadrado, las coloraciones de los cuatro vértices con un vértice negro y tres blancos forman una sola órbita de tamaño cuatro.

Cuesta ver que el tamaño de una órbita depende de cuántas simetrías dejan quieto al objeto. Esa relación, órbita por estabilizador, es la base de la prueba del lema. Se conecta con Burnside de C15, con las acciones de grupos de C28 y con el lema con ejemplos de C29.

### B12-C19 — Funciones generadoras

Una función generadora guarda una sucesión de números como los coeficientes de una expresión algebraica. La pregunta es cómo usar esa expresión para contar. La idea central es que multiplicar expresiones equivale a combinar opciones: cada factor describe lo que puede aportar un tipo de pieza, y el producto cuenta todas las combinaciones.

Un ejemplo breve: para pagar diez unidades con monedas de 1, 2 y 5 se multiplica el desarrollo de cada moneda y se mira el coeficiente de x elevado a 10. Da diez maneras. Nadie necesita enumerarlas: el álgebra las cuenta.

Lo que cuesta es entender que x no es un número que se evalúe, sino una marca de posición. Se conecta con las recurrencias de B09, con las particiones de C07 y C24, con Catalan y con las funciones generadoras exponenciales de C23.

### B12-C21 — Inclusión-exclusión generalizada

La clase retoma la inclusión-exclusión y pregunta algo más fino: no cuántos elementos tienen al menos una propiedad, sino cuántos tienen exactamente k de ellas. La idea central es que se puede dar una fórmula con coeficientes binomiales que corrige los conteos de cada nivel.

Un ejemplo breve: de las cien personas de una encuesta ficticia, ¿cuántas leen exactamente dos de tres periódicos? Se necesitan los tamaños de las intersecciones de a dos y de a tres, y una combinación con coeficientes que no son siempre uno.

Cuesta porque los signos y los coeficientes se enredan. Una buena manera de no perderse es comprobar la fórmula con tres conjuntos dibujados. Se conecta con C01 y con la inversión de Möbius, que aparece solo de forma introductoria. También prepara el conteo de funciones sobreyectivas de la clase C09.

### B12-C22 — Identidades por doble conteo

La pregunta es cómo demostrar que dos expresiones son iguales sin hacer álgebra. La idea central es contar el mismo conjunto de dos maneras distintas: si ambos conteos son correctos, sus resultados coinciden. Es un argumento combinatorio.

Un ejemplo breve: la suma de k por C(n,k) para k de 0 a n es igual a n por 2 elevado a n-1. Se cuenta de dos maneras los pares formados por un comité y un presidente elegido en él. Para n igual a 6 ambos lados valen 192.

Cuesta inventar la historia que hace evidente la identidad. Se aprende por práctica y por imitación de ejemplos. Se conecta con las identidades de Pascal y Vandermonde de [B11](../B11/README.md), con Catalan y con las identidades de Stirling.

### B12-C23 — Funciones generadoras exponenciales

La pregunta es qué hacer cuando los objetos son distintos y el orden importa. Las funciones generadoras ordinarias cuentan bien objetos indistinguibles, pero para objetos etiquetados conviene dividir cada término entre un factorial. La idea central es que el producto de dos de estas funciones cuenta maneras de partir un conjunto etiquetado en dos partes.

Un ejemplo breve: el número de palabras de longitud n con letras distintas posibles, o el de permutaciones con restricciones sobre cuántas veces aparece cada tipo. La función exponencial de los derangements es la exponencial de menos x dividida entre uno menos x.

Cuesta recordar cuándo usar la ordinaria y cuándo la exponencial. La regla práctica: si importa quién es cada objeto, exponencial. Se conecta con C19, con Stirling, Bell y las permutaciones con ciclos.

### B12-C24 — Particiones restringidas

La pregunta es cuántas particiones de n existen cuando se impone una condición: sumandos distintos, sumandos impares, a lo sumo k sumandos o sumandos de tamaño acotado. La idea central es que ciertas condiciones, que parecen distintas, dan el mismo número.

Un ejemplo breve: las particiones de 10 con todos los sumandos distintos son diez, y las que usan solo sumandos impares también son diez. No es casualidad: es un resultado clásico de Euler, y se puede demostrar con funciones generadoras o con una biyección.

Cuesta ver la biyección y encontrar la función generadora correcta. Se conecta con C07, C19 y con los diagramas de Ferrers.

### B12-C25 — Números de Bell

El número de Bell B(n) cuenta todas las maneras de partir un conjunto de n objetos en grupos no vacíos, sin fijar cuántos grupos. La pregunta es cómo calcularlo. La idea central es sumar los números de Stirling de segunda clase para todos los valores posibles de k.

Los primeros valores son 1, 1, 2, 5, 15, 52, 203. Un ejemplo breve: con tres objetos hay cinco particiones, todos juntos, cada uno solo, y las tres maneras de dejar uno aparte y juntar los otros dos.

Cuesta distinguirlos de las particiones de enteros. También existe un triángulo, parecido al de Pascal, que permite calcularlos con sumas sencillas. Se conecta con C09 y con las funciones generadoras exponenciales de C23.

### B12-C26 — Permutaciones con ciclos

Toda permutación se puede descomponer en ciclos: se parte de un elemento, se sigue adonde va, y así hasta volver al inicio. La pregunta es cuántas permutaciones de n elementos tienen exactamente k ciclos. La respuesta son los números de Stirling de primera clase.

Un ejemplo breve: de las veinticuatro permutaciones de cuatro elementos, seis tienen un solo ciclo, once tienen dos, seis tienen tres y una tiene cuatro. La identidad es la que tiene cuatro ciclos, todos de longitud uno.

Cuesta pasar de la notación de dos filas a la de ciclos y no confundir longitud de ciclo con número de ciclos. Se conecta con Derangements, que son las permutaciones sin ciclos de longitud uno, con C09 y con el índice de ciclos de C30.

### B12-C27 — Caminos de Dyck

Un camino de Dyck de longitud 2n va de izquierda a derecha con pasos hacia arriba y hacia abajo, empieza y termina al nivel cero y nunca baja de él. La pregunta es cuántos hay. La respuesta es el número de Catalan de n: cinco para n igual a 3 y catorce para n igual a 4.

La idea central es el argumento de reflexión: los caminos que sí cruzan el nivel cero se pueden emparejar con caminos de otro tipo más fáciles de contar, y se restan del total. Es una forma elegante de contar por complemento.

Cuesta ver el emparejamiento. Se conecta con C11, con los paréntesis balanceados y con paseos aleatorios de bloques posteriores de probabilidad.

### B12-C28 — Acciones de grupos

La pregunta es qué es exactamente una «simetría» y cómo se describe con precisión. Un grupo es un conjunto de transformaciones que se pueden componer, deshacer y que incluyen la que no cambia nada. Una acción es la manera en que cada transformación mueve los objetos.

Un ejemplo breve: el grupo de las cuatro rotaciones de un cuadrado actúa sobre las coloraciones de sus vértices. Se estudian el estabilizador, que son las transformaciones que dejan quieto un objeto, y la órbita.

Cuesta porque es abstracto. El truco es mantener a mano un ejemplo concreto, el cuadrado o el triángulo, y traducir cada definición a él. Se conecta con C13, C15, C17 y C29.

### B12-C29 — Lema de Burnside con ejemplos

Esta clase es práctica: aplica el lema a una galería de casos. Collares con rotaciones y con reflexiones, caras de un cubo coloreadas, tableros pequeños con giros. La pregunta es cómo organizar el cálculo para no equivocarse.

La idea central es hacer una tabla con una fila por simetría, anotar su estructura de ciclos y calcular cuántas coloraciones deja fijas. Un ejemplo breve: collares de seis cuentas con tres colores bajo rotaciones. El resultado es ciento treinta.

Cuesta olvidar alguna simetría o confundir giros con reflexiones. Se resuelve contando el tamaño del grupo antes de empezar. Se conecta con C15 y C30.

### B12-C30 — Índice de ciclos

El índice de ciclos es un polinomio que resume, para un grupo de simetrías, cómo parte cada una las posiciones en ciclos. La pregunta es cómo contar coloraciones con cualquier número de colores de una sola vez. La idea central es sustituir cada variable por el número de colores o por una variable de color.

Un ejemplo breve: el índice del grupo de rotaciones de un collar de cuatro cuentas, usando las variables según la longitud de los ciclos, sustituye con 2 colores y da 6, con 3 colores y da 24.

Cuesta construir el polinomio sin olvidar términos. Es la versión organizada del lema de Burnside. Se conecta con C13, C26 y C31.

### B12-C31 — Conteo de configuraciones equivalentes

La clase junta todo lo de simetría y la lleva a casos variados: pulseras, caras de un dado con numeraciones distintas, grafos pequeños que se consideran iguales si uno es el otro con los vértices renombrados. La pregunta es cómo plantear cada caso: qué se cuenta, cuál es el grupo y cuál es la igualdad.

Un ejemplo breve: ¿cuántas maneras hay de numerar las caras de un cubo con los números de 1 a 6, sin que dos numeraciones que se obtienen girando el cubo cuenten como distintas? Hay treinta, porque hay setecientas veinte numeraciones y veinticuatro giros.

Cuesta decidir el grupo correcto. Se conecta con C15, C29 y C30, y es el punto de aplicación del bloque.

### B12-C32 — Conteo asintótico

La pregunta es cómo se comporta un conteo cuando n es grande. A veces importa más saber que algo crece como cuatro elevado a n que conocer el valor exacto. La idea central es comparar con una fórmula sencilla y decir que el cociente se acerca a uno.

Un ejemplo breve: n! se aproxima con la fórmula de Stirling, raíz de dos pi n por (n/e) elevado a n. Para n igual a 20 el error relativo es de menos de medio por ciento. Los números de Catalan crecen como cuatro elevado a n entre n elevado a tres medios.

Cuesta la notación de órdenes de magnitud y entender qué promete y qué no una aproximación. Se conecta con C11, con las funciones generadoras y con C34.

### B12-C33 — Método probabilístico introductorio

La pregunta es cómo demostrar que existe un objeto con cierta propiedad sin construirlo. La idea central es elegir un objeto al azar: si la probabilidad de que cumpla la propiedad es mayor que cero, entonces existe alguno.

Un ejemplo breve: en una colección de conjuntos ficticios, si el valor esperado de cierta cantidad es tres, algún objeto tiene al menos tres. Se calcula la media y se concluye por promedios. Es el principio del palomar en versión probabilística.

Cuesta aceptar que una demostración con azar dé una certeza. Es solo un argumento de conteo: la probabilidad aquí es una proporción. Se conecta con C03, C01 y con los bloques de probabilidad.

### B12-C34 — Conteo exacto versus aproximado

La clase cierra el bloque con una pregunta de ingeniería: ¿cuándo basta una aproximación y cuándo se necesita el valor exacto? La idea central es que lo exacto es indispensable en demostraciones y en verificaciones, y lo aproximado sirve para decidir si un cálculo es posible o cuánto tamaño tendrá.

Un ejemplo breve: el número exacto de particiones de 100 se calcula con una recurrencia en milisegundos, pero listarlas todas es imposible. Y para saber cuántos dígitos tiene un factorial no hace falta calcularlo.

Cuesta saber cuánto error se tolera. Se conecta con C32, con las recurrencias de B09 y con la ciencia de datos de bloques posteriores.

## Conceptos clave paso a paso

### Contar sin repetir

Casi todo el bloque es una variante de un solo problema: el mismo objeto aparece con varios disfraces y lo contamos varias veces. Las seis familias del primer diagrama son seis maneras de evitarlo. Inclusión-exclusión corrige los solapamientos. Las particiones ordenan los sumandos para que no haya dos escrituras del mismo número. Los números de Stirling no distinguen el orden de los grupos. La simetría declara iguales los objetos que se obtienen unos de otros.

Antes de calcular, escribe con una frase qué cuenta tu fórmula. Si no puedes decir exactamente qué objeto cuenta cada término, aún no has terminado de pensar el problema.

### Inclusión-exclusión paso a paso

Imagina tres conjuntos A, B y C. Quieres el tamaño de su unión. Primero sumas los tamaños de A, de B y de C. Los elementos que están en dos conjuntos se han contado dos veces, así que restas los tamaños de las tres intersecciones de a dos. Los que están en los tres se contaron tres veces al sumar y se restaron tres veces al corregir: han quedado en cero, así que se vuelven a sumar una vez, con la intersección de los tres.

El patrón es siempre el mismo: suma de tamaños, menos intersecciones de a dos, más intersecciones de a tres, y así. Con n conjuntos hay 2 elevado a n menos 1 términos, y por eso la fórmula se usa de manera práctica cuando los conjuntos tienen mucha simetría y los términos del mismo nivel valen lo mismo.

La versión de «ninguna propiedad» es la más útil. Si quieres los objetos que no cumplen ninguna de las propiedades, restas del total el tamaño de la unión. Es la forma en que se cuentan los derangements y las funciones sobreyectivas.

### Derangements como inclusión-exclusión

Sea S_i el conjunto de permutaciones donde el elemento i queda fijo. Queremos las permutaciones fuera de todos los S_i. Si fijas k elementos concretos, el resto se ordena de (n-k)! maneras. Hay C(n,k) maneras de elegir cuáles fijas. Por tanto el número de derangements es la suma, para k de 0 a n, de menos uno elevado a k, por C(n,k), por (n-k)!. Simplificando, equivale a n! por la suma de menos uno elevado a k dividido entre k!.

Esa suma es una aproximación de la serie de la exponencial de menos uno, que vale uno dividido entre e. Por eso la proporción se acerca a 0,3679. Un detalle útil: el número de derangements es el entero más cercano a n! dividido entre e.

### Palomar: cajas y objetos

El principio del palomar es un argumento de existencia. Su receta es: decide qué son los objetos, decide qué son las cajas, comprueba que hay más objetos que cajas y concluye. El truco está en definir las cajas con ingenio. Por ejemplo, entre cinco números enteros cualesquiera, dos tienen el mismo resto al dividir entre cuatro, porque hay solo cuatro restos posibles. Las cajas son los restos.

La versión generalizada afirma que, si repartes n objetos en m cajas, alguna caja tiene al menos el techo de n/m objetos. Con diecisiete objetos en cuatro cajas, alguna caja tiene al menos cinco.

### Particiones frente a composiciones

Una composición de n es una suma en la que el orden importa: 3+1 y 1+3 son composiciones distintas. Una partición es una composición donde el orden se ignora, y se escribe con los sumandos de mayor a menor. Hay 2 elevado a n-1 composiciones de n, una fórmula limpia. Para particiones no existe una fórmula tan simple, y de ahí viene toda la dificultad.

El diagrama de Ferrers dibuja una partición como filas de puntos, cada fila con tantos puntos como el sumando. Girar el diagrama intercambia filas por columnas y da la partición conjugada. Muchos teoremas se demuestran viendo que un diagrama y su conjugado cuentan lo mismo.

### Stirling de segunda clase y recurrencia

Para repartir n objetos distintos en k grupos no vacíos, miras al último objeto. O está solo en un grupo, y el resto se reparte en k-1 grupos, con S(n-1,k-1) maneras. O se une a un grupo ya existente, y hay k grupos donde elegir, con k por S(n-1,k) maneras. Se suman las dos opciones.

Para k igual a n y para k igual a 1 el valor es 1. Con esas condiciones iniciales se construye toda una tabla parecida al triángulo de Pascal. Los grupos no tienen nombre: si los numeras, el conteo se multiplica por k factorial.

### Catalan y la estructura recursiva

Un paréntesis bien emparejado empieza con un paréntesis que se abre y se cierra más adelante. Entre ellos hay una expresión bien emparejada y, después, otra. Si la primera tiene k pares, la segunda tiene n-1-k. Sumando sobre todos los k posibles aparece la recurrencia de Catalan: C(n) es la suma de C(k) por C(n-1-k).

Este patrón, «un objeto grande se parte en dos objetos más chicos del mismo tipo», es la señal para sospechar que el problema es de Catalan. Árboles binarios con n nodos, triangulaciones de un polígono de n+2 lados y caminos de Dyck de longitud 2n responden al mismo patrón.

### Simetría, órbitas y Burnside

Un grupo de simetrías actúa sobre un conjunto de objetos. Cada objeto tiene su órbita, el conjunto de objetos a los que se llega aplicando simetrías. Dos objetos son «el mismo» si están en la misma órbita. Contar objetos salvo simetría es contar órbitas.

El lema de Burnside dice que el número de órbitas es la media del número de puntos fijos de cada simetría. En fórmula, sea G el grupo, y para cada g sea Fix(g) el número de objetos que g deja quietos: el número de órbitas es la suma de Fix(g) dividida entre el tamaño de G.

La idea intuitiva es un reparto justo. Un objeto con muchas simetrías que lo dejan quieto aparece muchas veces como punto fijo, pero su órbita es pequeña. Un objeto con pocas simetrías aparece pocas veces, pero su órbita es grande. Las dos tendencias se compensan, y el promedio cuenta cada órbita exactamente una vez.

### Índice de ciclos

Cada simetría reordena las posiciones. Si descompones esa reordenación en ciclos, una coloración queda fija si y solo si cada ciclo es monocolor. Con c ciclos y k colores hay k elevado a c coloraciones fijas. El índice de ciclos junta esa información en un polinomio, y permite cambiar k o repartir colores con pesos sin rehacer todo el cálculo.

### Funciones generadoras: el álgebra que cuenta

Si una pieza puede aportar 0, 1, 2 o más unidades, su aporte se escribe como una suma de potencias de x. Multiplicar los aportes de varias piezas y mirar el coeficiente de x elevado a n da el número de maneras de aportar n en total. Es una máquina que mecaniza el conteo por casos.

El caso exponencial divide cada coeficiente entre un factorial. Esa división evita contar dos veces cuando los objetos tienen identidad propia. Dos preguntas guían la elección: ¿los objetos son idénticos o etiquetados? ¿Importa el orden?

### Aproximación y orden de magnitud

Cuando n es grande, la fórmula exacta puede ser inútil. La aproximación de Stirling afirma que n! se comporta como raíz de dos pi n por (n/e) elevado a n. El número de Catalan y el coeficiente binomial central tienen aproximaciones similares. La idea central es que el cociente entre el valor exacto y la aproximación tiende a uno cuando n crece. No se afirma que la diferencia absoluta sea pequeña, solo que la relativa lo es.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: números sin factores comunes con 30

¿Cuántos enteros del 1 al 100 no son divisibles por 2, por 3 ni por 5? Sean A los múltiplos de 2, B los de 3 y C los de 5. Hay 50 múltiplos de 2, 33 de 3 y 20 de 5. Los de 6 son 16, los de 10 son 10 y los de 15 son 6. Los de 30 son 3.

La unión tiene 50 más 33 más 20, menos 16, menos 10, menos 6, más 3, o sea 74. Quedan 100 menos 74, es decir, 26 números. Una comprobación por enumeración directa también da 26.

```python
print(sum(1 for i in range(1, 101) if all(i % p for p in (2, 3, 5))))
print(100 - 50 - 33 - 20 + 16 + 10 + 6 - 3)
```

Una pista de plausibilidad: la fracción esperada es un medio por dos tercios por cuatro quintos, que da cuatro quinceavos. Cien por cuatro quinceavos son unos 27, muy cerca de 26. Estimar antes de calcular detecta errores groseros.

### Ejemplo 2: sombreros y derangements

Cinco personas dejan el sombrero y los recogen al azar. ¿De cuántas maneras nadie recupera el suyo? Aplicamos la fórmula con n igual a 5. Los términos son 120 menos 120 más 60 menos 20 más 5 menos 1, que suman 44. Los primeros valores para n de 1 a 6 son 0, 1, 2, 9, 44 y 265.

La probabilidad de que nadie acierte es 44 entre 120, o sea 0,3667. Para n igual a 10, hay 1.334.961 derangements entre 3.628.800 permutaciones, y la proporción es 0,36788, casi igual a uno dividido entre e, que vale 0,36788 también. Aumentar el número de personas apenas cambia la probabilidad. Es un resultado contraintuitivo que conviene comprobar con código.

```python
from math import factorial
D = lambda n: sum((-1)**k * factorial(n) // factorial(k) for k in range(n + 1))
print(D(5), D(5) / 120, D(10), D(10) / factorial(10))
```

### Ejemplo 3: collares de seis cuentas con tres colores

Contamos collares de seis cuentas con tres colores, donde dos collares son iguales si uno es una rotación del otro. El grupo tiene seis rotaciones. Una rotación de i posiciones parte las cuentas en máximo común divisor de i y 6 ciclos, y deja fijas 3 elevado a ese número de coloraciones.

Los valores son: giro 0, seis ciclos, 729 fijas. Giro 1, un ciclo, 3. Giro 2, dos ciclos, 9. Giro 3, tres ciclos, 27. Giro 4, dos ciclos, 9. Giro 5, un ciclo, 3. La suma es 780 y, dividida entre 6, da 130 collares distintos. Una enumeración por fuerza bruta de las 729 coloraciones, agrupando las que son rotaciones una de otra, también da 130.

```python
from math import gcd
print(sum(3 ** gcd(i, 6) for i in range(6)) // 6)
```

### Ejemplo 4: paréntesis y caminos de Dyck

Con tres pares de paréntesis hay cinco expresiones válidas, que corresponden a los cinco caminos de Dyck de longitud 6. Con cuatro pares hay 14, y con cinco pares hay 42. La fórmula del coeficiente binomial C(2n,n) dividido entre n+1 da, para n igual a 5, C(10,5) igual a 252 dividido entre 6, es decir, 42. Una enumeración exhaustiva de las secuencias de pasos para n igual a 4 y a 5 devuelve 14 y 42.

Una pista de la fórmula: de las C(2n,n) secuencias con n pasos hacia arriba y n hacia abajo, solo una fracción de uno entre n+1 nunca baja del nivel cero. Con n igual a 3 se tienen 20 secuencias y solo 5 son caminos válidos.

### Ejemplo 5: Stirling y Bell con cinco objetos

Para repartir cinco objetos en tres grupos no vacíos, S(5,3) es 3 por S(4,3) más S(4,2). Los valores previos son S(4,3) igual a 6 y S(4,2) igual a 7. Entonces S(5,3) es 3 por 6 más 7, o sea 25. El número de Bell B(5) es la suma de S(5,k) para k de 1 a 5, es decir, 1, 15, 25, 10 y 1, que da 52.

Un buen control: el número de funciones de un conjunto de cinco elementos sobre otro de tres que son sobreyectivas es S(5,3) por 3 factorial, que da 150. La fórmula de inclusión-exclusión da 3 elevado a 5 menos 3 por 2 elevado a 5 más 3, es decir, 243 menos 96 más 3, que vale 150. Las dos rutas coinciden, y eso valida ambas.

### Ejemplo 6: dar cambio con funciones generadoras

¿De cuántas maneras se pueden reunir diez unidades con monedas de 1, 2 y 5, sin importar el orden? Se multiplica una serie por cada moneda: la de 1 aporta todas las potencias de x, la de 2 las potencias pares y la de 5 los múltiplos de 5. El coeficiente de x elevado a 10 del producto da 10. Calculado de forma incremental, los coeficientes de 0 a 10 son 1, 1, 2, 2, 3, 4, 5, 6, 7, 8 y 10.

```python
w = [1] + [0] * 10
for c in (1, 2, 5):
    for i in range(c, 11):
        w[i] += w[i - c]
print(w)
```

### Ejemplo 7: particiones y el teorema de Euler

El número 10 tiene 42 particiones. Entre ellas, 10 tienen todos los sumandos distintos y 10 tienen todos los sumandos impares. La coincidencia se cumple para todo n, y se puede probar con funciones generadoras. La enumeración de las 42 particiones confirma los tres números.

### Ejemplo 8: aproximar un factorial y un binomial

El factorial de 20 vale 2.432.902.008.176.640.000. La aproximación de Stirling da aproximadamente 2,4228 por 10 elevado a 18, con un cociente de 0,9958 respecto del valor exacto. Para el binomial central, C(40,20) es 137.846.528.820 y la aproximación 4 elevado a n entre la raíz de pi por n da 138.710.677.319, con un cociente de 1,0063. En ambos casos el error relativo es menor del uno por ciento, pese a que la diferencia absoluta es enorme. Eso es lo que promete una aproximación asintótica y nada más.

## Errores frecuentes y malentendidos

El primer error es olvidar el paso de corrección en la inclusión-exclusión. Quien suma los tamaños y resta las intersecciones de a dos, y se detiene, subcuenta cuando hay tres o más conjuntos. La regla es continuar hasta la intersección de todos.

El segundo error es confundir los desordenamientos con las permutaciones que mueven al menos un elemento. Un derangement mueve a todos. Una permutación que mueve al menos un elemento solo exige que no sea la identidad, y por tanto hay n! menos 1 de ellas.

El tercer error es confundir particiones de un entero con particiones de un conjunto. En las primeras, los objetos son unidades idénticas y se cuentan con p(n). En las segundas, los objetos son distintos y se cuentan con números de Stirling y de Bell. Con n igual a 4, p(4) es 5 y B(4) es 15, así que no son lo mismo.

El cuarto error es usar el principio del palomar para decir cuáles son los elementos que coinciden. Solo asegura que existe una coincidencia. No localiza ni cuenta cuántas hay.

El quinto error es aplicar el lema de Burnside sin contar la identidad entre las simetrías. La identidad deja fijos todos los objetos y es el término más grande de la suma. Olvidarla suele dar un número que no es entero, y esa es una señal de alarma.

El sexto error es contar solo giros cuando el problema permite reflexiones, o al revés. El grupo de simetrías es parte del enunciado. Un collar que se puede dar vuelta tiene más simetrías que uno que no.

El séptimo error es creer que una aproximación asintótica da una cota absoluta. Que el cociente tienda a uno no dice nada de la diferencia, que puede ser enorme.

El octavo error es olvidarse de que el valor de x en una función generadora no es un número que se evalúa. Es un marcador de posición. Se usa el álgebra de las series formales sin preocuparse de la convergencia, salvo en el análisis asintótico.

El noveno error es dar por buena una fórmula sin comprobarla con n pequeño. Con n igual a 3 o 4, la enumeración es corta, y evita la mayoría de los fallos.

Un malentendido final: pensar que el conteo avanzado es un catálogo de trucos que hay que memorizar. Lo que se memoriza son unas pocas ideas, y cada truco es una de ellas aplicada con cuidado.

## Glosario bilingüe

- **Inclusión-exclusión / inclusion–exclusion**: fórmula que cuenta una unión de conjuntos corrigiendo los solapamientos con signos alternados.
- **Principio del palomar / pigeonhole principle**: si hay más objetos que cajas, alguna caja recibe al menos dos.
- **Derangement / derangement**: permutación sin puntos fijos, es decir, un desordenamiento total.
- **Partición de un entero / integer partition**: manera de escribir un entero como suma de enteros positivos sin importar el orden.
- **Composición / composition**: suma de enteros positivos donde el orden sí importa.
- **Diagrama de Ferrers / Ferrers diagram**: dibujo de una partición como filas de puntos.
- **Número de Stirling de segunda clase / Stirling number of the second kind**: cantidad de maneras de repartir un conjunto en k grupos no vacíos.
- **Número de Stirling de primera clase / Stirling number of the first kind**: cantidad de permutaciones con k ciclos.
- **Número de Bell / Bell number**: cantidad de particiones de un conjunto de n elementos.
- **Número de Catalan / Catalan number**: sucesión 1, 1, 2, 5, 14, 42, que cuenta paréntesis bien emparejados, entre otras estructuras.
- **Camino de Dyck / Dyck path**: camino con pasos arriba y abajo que empieza y termina en cero y nunca baja de él.
- **Grupo / group**: conjunto de transformaciones que se pueden componer y deshacer.
- **Acción de un grupo / group action**: manera en que un grupo mueve los elementos de un conjunto.
- **Órbita / orbit**: conjunto de objetos que se alcanzan unos desde otros por las simetrías.
- **Estabilizador / stabilizer**: simetrías que dejan quieto un objeto dado.
- **Punto fijo / fixed point**: objeto que una simetría deja sin cambios.
- **Lema de Burnside / Burnside's lemma**: el número de órbitas es la media de los puntos fijos.
- **Índice de ciclos / cycle index**: polinomio que resume la estructura de ciclos de un grupo de simetrías.
- **Función generadora / generating function**: expresión cuyos coeficientes son los términos de una sucesión.
- **Función generadora exponencial / exponential generating function**: la que divide cada término entre un factorial, adecuada para objetos etiquetados.
- **Doble conteo / double counting**: contar un mismo conjunto de dos maneras para probar una igualdad.
- **Conteo asintótico / asymptotic counting**: estudio de cómo crece un conteo cuando n es muy grande.
- **Método probabilístico / probabilistic method**: demostrar que algo existe mostrando que un objeto al azar lo cumple con probabilidad positiva.

## Al terminar podrás

- Contar la unión de varios conjuntos con inclusión-exclusión y explicar por qué alternan los signos.
- Usar el principio del palomar eligiendo cajas con ingenio.
- Calcular derangements con la fórmula y con la recurrencia, y explicar por qué su proporción se acerca a uno dividido entre e.
- Distinguir particiones de un entero y de un conjunto, y calcular p(n), S(n,k) y B(n) para tamaños pequeños.
- Reconocer un problema de Catalan y resolverlo con la recurrencia, la fórmula cerrada o un camino de Dyck.
- Decidir cuándo dos objetos se consideran el mismo, definir el grupo de simetrías y contar órbitas con Burnside.
- Construir un índice de ciclos para un caso sencillo.
- Plantear una función generadora ordinaria o exponencial y leer el coeficiente buscado.
- Demostrar identidades por doble conteo.
- Aproximar un conteo grande y juzgar qué precisión promete la aproximación.
- Verificar cualquier fórmula de conteo enumerando con un programa los casos pequeños.

## El hilo entre las clases

Las clases no son piezas aisladas. La primera cadena va de la inclusión-exclusión a los derangements y de ahí a las funciones sobreyectivas y a la versión generalizada: es la cadena del «corregir lo que se contó de más». La segunda cadena parte de las particiones, pasa por Stirling y Bell y llega a las permutaciones con ciclos: es la cadena de los repartos en grupos.

La tercera cadena es la de Catalan y los caminos, y se apoya en la recurrencia de [B09](../B09/README.md). La cuarta es la de la simetría: Pólya plantea el problema, las acciones de grupos y las órbitas dan el lenguaje, Burnside da la fórmula, el índice de ciclos la organiza y las configuraciones equivalentes la aplican. Es la cadena más larga del bloque y la que más se beneficia de repetir un mismo ejemplo con herramientas cada vez más finas.

Las funciones generadoras atraviesan todas las cadenas. Cuentan particiones, producen la fórmula de los derangements, resuelven la recurrencia de Catalan y expresan el índice de ciclos. Conviene volver a ellas en cada clase y preguntarse qué expresión generaría esa sucesión.

Por último, el doble conteo, el conteo asintótico y el método probabilístico son miradas desde fuera. Sirven para demostrar, para aproximar y para asegurar existencia. Aparecen en las últimas clases, pero conviene preparar el terreno desde el principio con la costumbre de comprobar con casos pequeños y de preguntar por el orden de magnitud.

Una última conexión con el resto del programa: casi todo lo que se cuenta aquí reaparece como el denominador o el numerador de una probabilidad en los bloques siguientes. Un conteo exacto bien hecho es un cálculo de probabilidad ya medio resuelto.

## Debates abiertos y límites

Primer límite: no todo se puede contar con fórmula. Para muchos problemas, como el número exacto de grafos con un número dado de vértices salvo isomorfismo, no se conocen fórmulas cerradas sencillas y se recurre a cálculo por ordenador. Saber que una fórmula cerrada no existe, o no se conoce, también es una respuesta honesta.

Segundo límite: el lema de Burnside cuenta, pero no construye. Dice cuántas órbitas hay y no entrega un representante de cada una. Para listar los objetos distintos hacen falta otros métodos.

Tercer límite: las aproximaciones asintóticas prometen poco a tamaños pequeños. Un resultado que vale «cuando n tiende a infinito» puede fallar mucho para n igual a 5.

Una discusión de enseñanza: ¿conviene aprender primero la fórmula o el argumento? Muchas personas opinan que el argumento combinatorio, la historia que explica por qué una identidad es verdadera, da una comprensión más duradera que la prueba algebraica. Otras prefieren la fuerza mecánica de las funciones generadoras. Este bloque intenta ambas y deja que cada persona decida cuál le funciona mejor.

Una discusión sobre pruebas de existencia: el principio del palomar y el método probabilístico demuestran que existe algo sin exhibirlo. Algunas personas consideran esto menos satisfactorio que una construcción explícita, y la búsqueda de construcciones explícitas es un campo de investigación activo. No hay que dar por cerrado este debate.

Límite del programa: aquí se estudian conteos y no se afirma nada sobre juegos de azar reales. Contar combinaciones de un sorteo no permite predecir un sorteo genuinamente aleatorio, y ninguna técnica de este bloque, ni la inteligencia artificial ni la computación cuántica, cambia eso.

## Cómo estudiar el bloque

Sigue la secuencia de la tabla de clases, no el orden de los identificadores. Dedica a cada clase una sesión de lectura y otra de práctica. En la lectura, reproduce a mano un ejemplo con n pequeño. En la práctica, resuelve problemas nuevos y comprueba cada uno con un programa corto.

Lleva un cuaderno de «qué estoy contando». Para cada problema anota con una frase el objeto contado, la condición que lo restringe y la herramienta que elegiste. Al cabo de unas semanas verás los patrones.

Haz siempre la prueba con casos pequeños. Con n igual a 3, 4 o 5 puedes enumerar a mano o con itertools. Si tu fórmula no coincide, el error está en la fórmula, no en la enumeración.

Alterna estudio y descanso. Los conceptos de simetría llevan tiempo en asentarse. No te desanimes si las acciones de grupos parecen abstractas: vuelve al cuadrado o al collar y traduce.

Autoevalúate con las preguntas de [AUTOEVALUACION.md](AUTOEVALUACION.md), primero sin mirar las respuestas. Si fallas una, no copies la respuesta: reescribe el razonamiento con tus palabras y vuelve a intentar un problema parecido unos días después.

Si estudias en grupo, explícate los problemas en voz alta. Cuando alguien intenta explicar por qué se divide entre el tamaño del grupo, se descubren los huecos de comprensión enseguida.

## Para dar el bloque por cerrado

Considera el bloque cerrado cuando puedas hacer, sin ayuda, estas cosas. Resolver por inclusión-exclusión un problema con tres propiedades y verificarlo por enumeración. Calcular derangements hasta n igual a 8 y explicar la proporción. Calcular S(n,k) y B(n) con la recurrencia hasta n igual a 6. Reconocer y resolver un problema de Catalan. Contar collares o coloraciones de un cuadrado con Burnside, indicando el grupo y los puntos fijos de cada simetría. Escribir una función generadora para un problema de cambio de monedas y leer el coeficiente.

Debes además poder explicar con tus palabras, sin fórmulas, por qué el lema de Burnside funciona, y qué diferencia hay entre una partición de un entero y una de un conjunto. Y poder decir qué promete y qué no promete una aproximación asintótica.

Hay un criterio de honestidad que forma parte del cierre: debes saber qué parte de tu comprensión se apoya en haberlo comprobado y cuál en haberlo creído. Como el temario de las veinticuatro clases está revisado pero las clases siguen por desarrollar, el cierre real de este bloque exige además una revisión humana independiente que todavía no se ha realizado. Este documento no la sustituye.

## Referencias

- Graham, R. L., Knuth, D. E. y Patashnik, O., *Concrete Mathematics*: tratamiento clásico de sumas, recurrencias, funciones generadoras y números especiales. Consulta en línea no verificada de la edición concreta.
- Stanley, R. P., *Enumerative Combinatorics*, volúmenes 1 y 2: referencia avanzada sobre conteo, particiones, Catalan y funciones generadoras. Consulta en línea no verificada de la edición.
- Brualdi, R. A., *Introductory Combinatorics*: texto introductorio con inclusión-exclusión, palomar y teoría de Pólya. Consulta en línea no verificada de la edición.
- van Lint, J. H. y Wilson, R. M., *A Course in Combinatorics*: texto de curso con muchas técnicas de conteo. Consulta en línea no verificada de la edición.
- Flajolet, P. y Sedgewick, R., *Analytic Combinatorics*: método de funciones generadoras y asintótica. Consulta en línea no verificada de la edición.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B11 Conteo básico](../B11/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B13 Cobertura combinatoria →](../B13/README.md)**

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
