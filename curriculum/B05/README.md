<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 05 — Lógica y demostración

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 95 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-95-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B04 Álgebra lineal](../B04/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B06 Conjuntos y relaciones →](../B06/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 05 — Lógica y demostración](../../assets/diagramas/bloques/B05.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta aparentemente simple: ¿cómo sabemos que algo es cierto en matemáticas? En la vida diaria nos basta con probar varias veces. Si el interruptor enciende la luz diez veces seguidas, damos por hecho que lo hará la undécima. En matemáticas esa costumbre no alcanza. Un resultado se acepta cuando existe un argumento que obliga a cualquiera, siguiendo reglas claras, a reconocer que no puede ser de otra manera. Ese argumento se llama demostración, y aprender a leerlo, escribirlo y criticarlo es el objetivo del bloque.

Para llegar ahí hace falta primero un lenguaje preciso. Por eso las primeras clases estudian las proposiciones, que son frases que solo pueden ser verdaderas o falsas, y los conectores que las unen: «y», «o», «no» y «si… entonces». Después aparecen los cuantificadores, que son las expresiones «para todo» y «existe». Con ellos se pueden escribir afirmaciones sobre infinitos objetos sin tener que enumerarlos. Una vez que el idioma está claro, se estudian las técnicas: la demostración directa, la contraposición, la contradicción, la inducción, la prueba por casos, la construcción de ejemplos y la búsqueda de contraejemplos.

La segunda mitad del bloque pule y amplía esas técnicas. Se revisan las tablas de verdad como herramienta de cálculo, las leyes de De Morgan para negar con seguridad, la negación de cuantificadores, la inducción sobre estructuras que no son números, el principio del buen orden y la diferencia entre existir y ser único. También se dedica tiempo a lo que sale mal: los errores lógicos, la circularidad, la confusión entre una conjetura y un teorema. El bloque termina mirando el papel de los ordenadores en las pruebas y practicando la lectura crítica de una demostración ajena.

Hay una idea que recorre todo el texto y conviene decirla desde ya. La evidencia empírica y la certeza lógica son dos cosas distintas. Mil comprobaciones numéricas son evidencia, y a veces muy buena, pero no son una prueba. Una demostración, en cambio, no depende de cuántos casos hayamos mirado. Esa distinción es la justificación misma del bloque: debe separar lo que se observa de lo que se deduce antes de que el programa pase a verificar algoritmos y a razonar sobre incertidumbre.

Esa distinción importa mucho en un programa sobre azar. La probabilidad trabaja con lo que es incierto, pero sus teoremas no son inciertos. Que la media de muchos lanzamientos se acerque a un valor es un teorema, no una tendencia observada. Si no sabes qué distingue un teorema de una simulación convincente, es fácil creer que una gráfica bonita prueba algo. Aquí aprenderás a no caer en esa trampa y, a la vez, a valorar la simulación por lo que sí hace: sugerir, explorar y detectar errores.

Este documento es una guía de estudio. No sustituye a las clases, pero explica con calma lo que se estudia en ellas, cómo se conectan y qué se espera que domines al final. Puedes leerlo de principio a fin o consultar una sección cuando una clase se te atragante. Los números que aparecen en los ejemplos se han comprobado con código, y cuando un ejemplo no es numérico se resuelve como un pequeño caso de análisis.

Una advertencia sobre el estado del trabajo. El temario del bloque está revisado, pero las veintidós clases son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Aquí describimos lo que se estudia, y nada de lo que leas debe entenderse como una clase terminada ni revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

El prerrequisito de este bloque es [B02](../B02/README.md), el de álgebra elemental. La razón es práctica. Casi todos los ejemplos de demostración que se usan para aprender trabajan con enteros, desigualdades y expresiones algebraicas: probar que la suma de dos pares es par, que un cuadrado deja ciertos restos o que una fórmula vale para todo número natural. Si manipular una expresión con letras te da miedo, el esfuerzo se te irá en el álgebra y no en la lógica. Con el álgebra elemental ya firme, la atención puede ir al razonamiento.

También se apoya, de manera más discreta, en [B01](../B01/README.md), el de aritmética. Allí se introdujo la idea de que un resultado se comprueba por un segundo camino y que una cifra debe revisarse con sentido común. Aquí esa actitud se vuelve formal. Comprobar un caso no basta; hay que explicar por qué el caso general funciona.

La justificación del bloque dentro de la ruta es doble. Primero, la demostración distingue evidencia empírica y certeza lógica, y esa diferencia es una herramienta de higiene mental para todo lo que viene. Segundo, el bloque llega antes de verificar algoritmos. Para comprobar que un procedimiento siempre termina, o que siempre devuelve un resultado correcto, se usan justo las técnicas de este bloque: invariantes, inducción y buen orden. Un algoritmo no se prueba corriéndolo unas cuantas veces. Se prueba razonando sobre lo que ocurre en cada paso.

Hay una tercera razón, más humana. Los bloques posteriores presentan resultados como teoremas y a menudo omiten su prueba por brevedad. Quien ha pasado por este bloque sabe qué clase de cosa está aceptando cuando lee «se demuestra que…». Puede reconocer si el enunciado es una implicación, si hay cuantificadores escondidos y si el resultado se apoya en una hipótesis que no se cumple en su caso. Esa lectura atenta es lo que protege de aplicar una fórmula fuera de sus condiciones.

Por último, este es un buen lugar para aprender a equivocarse. Los errores de lógica son sutiles, y las demostraciones falsas suelen parecer verosímiles. Conviene tropezar con ellos aquí, en ejemplos pequeños y sin consecuencias, y no más adelante, dentro de un modelo grande donde un paso mal justificado pasa inadvertido.

## Antes de empezar

Necesitas manejar el álgebra elemental: despejar una incógnita, factorizar casos sencillos, trabajar con desigualdades y entender que una letra representa un número cualquiera. Conviene también saber qué es un número par, un impar, un múltiplo y un primo. Todo eso está en los bloques anteriores. No se requiere ningún conocimiento previo de lógica formal.

Tampoco hace falta programar, aunque se usa Python como cuaderno de comprobación. Los fragmentos son muy cortos. Sirven para dos cosas: construir tablas de verdad que listan todas las combinaciones posibles y buscar contraejemplos recorriendo muchos casos. Verás que el código es una linterna, no una prueba. Cuando un programa dice que algo se cumple en mil casos, eso es evidencia; cuando encuentra un caso que falla, eso es una refutación definitiva. Esa asimetría, por cierto, es una de las lecciones centrales.

Tres hábitos ayudan desde el primer día. El primero es escribir cada afirmación con todas sus palabras, indicando de qué objetos habla («para todo número entero n…») antes de intentar probarla. El segundo es probar con ejemplos pequeños para entender qué está pasando, sabiendo que eso es exploración y no demostración. El tercero es, al terminar, releer la prueba como si la hubiera escrito otra persona e intentar encontrarle un hueco.

Una nota sobre el vocabulario. En el lenguaje cotidiano, «o» a veces excluye («té o café») y a veces incluye («se aceptan pagos con tarjeta o efectivo»). En lógica, «o» incluye por defecto. Del mismo modo, «si… entonces» no significa causa y efecto, sino algo más modesto que se aclara en la clase de implicación. Cada término técnico se explica la primera vez que aparece, y el glosario bilingüe del final reúne los términos con su equivalente en inglés para leer fuentes en ese idioma.

Por último, una cuestión de ánimo. Muchas personas creen que demostrar es un don reservado a unos pocos. No lo es. Es un oficio con técnicas que se aprenden, como cualquier otro. Se aprende viendo muchos ejemplos, imitando estructuras y, sobre todo, escribiendo las pruebas con tus propias palabras. Si una prueba te parece mágica, es buena señal: significa que todavía no has encontrado la razón por la cual funciona, y buscarla es justo el trabajo.

## Mapa del bloque

El bloque tiene veintidós clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que construyen el lenguaje y las técnicas principales: proposiciones, cuantificadores, implicación, contraposición, contradicción, inducción, contraejemplos, invariantes, axiomas y demostraciones constructivas. La segunda, llamada profundización y transferencia, reúne doce clases que afinan y conectan: tablas de verdad, equivalencias y leyes de De Morgan, cuantificadores negados, demostración directa, existencia y unicidad, inducción estructural, demostración por casos, principio del buen orden, errores lógicos y circularidad, conjetura frente a teorema, demostraciones asistidas por computador, y lectura y crítica de una prueba.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  PR[Proposiciones] --> TV[Tablas de verdad]
  PR --> CU[Cuantificadores]
  TV --> EQ[Equivalencias y De Morgan]
  CU --> CN[Cuantificadores negados]
  EQ --> IM[Implicación]
  IM --> CP[Contraposición]
  IM --> DI[Demostración directa]
  CP --> CT[Contradicción]
  CN --> CE[Contraejemplos]
  DI --> CA[Por casos]
  DI --> CO[Constructivas]
  CO --> EU[Existencia y unicidad]
  DI --> IN[Inducción]
  IN --> BO[Buen orden]
  IN --> IE[Inducción estructural]
  IN --> IV[Invariantes]
  AX[Axiomas] --> DI
  CE --> ER[Errores y circularidad]
  CT --> ER
  ER --> CJ[Conjetura y teorema]
  CJ --> AS[Asistidas por computador]
  AS --> LC[Lectura y crítica]
```

La primera figura es un mapa visual de las veintidós clases, ordenadas tal como se estudian. La fila superior de cada fase se lee de izquierda a derecha, y la flecha punteada indica que se baja a la fila siguiente. Los colores distinguen las fases: el verde es el núcleo conceptual y el violeta es la profundización.

![Mapa de las veintidós clases del bloque en dos fases](../../assets/diagrams/B05/01-mapa-de-clases.svg)

Fíjate en un detalle del mapa. Los identificadores del núcleo avanzan de dos en dos (C01, C03 y así hasta C19), mientras que los de la profundización avanzan de uno en uno (C21 a C32). Es un rasgo de la numeración heredada del programa y no indica dificultad. Lo que manda es la secuencia de estudio, que es la que sigue el mapa y la tabla de clases. Verás, además, que algunas clases del núcleo, como la de contraposición, usan sin avisar ideas que la fase de profundización formaliza después, por ejemplo las equivalencias. No es un descuido: primero se practica con intuición y luego se pone nombre y método a lo que ya se hacía.

La segunda figura es el esquema de una implicación y sus tres parientes: la contrapositiva, la recíproca y la inversa. Es la imagen que más conviene tener en la cabeza, porque resume el error de razonamiento más extendido y la técnica de prueba más útil del bloque.

![Una implicación con su contrapositiva, su recíproca y su inversa](../../assets/diagrams/B05/02-implicacion-y-sus-parientes.svg)

El esquema toma la frase «si n es múltiplo de 4, entonces n es par». En la fila de arriba están la original y su contrapositiva, que dicen exactamente lo mismo con otras palabras: si n no es par, entonces no es múltiplo de 4. En la fila de abajo están la recíproca y la inversa, que son falsas: el número 6 es par y no es múltiplo de 4. Quien confunde la original con su recíproca cree haber probado algo que en realidad no ha probado. Volveremos sobre esto al hablar de la implicación y de los errores frecuentes.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B05-C01 — Proposiciones](B05-C01.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C03 — Cuantificadores](B05-C03.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C05 — Implicación](B05-C05.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C07 — Contraposición](B05-C07.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C09 — Contradicción](B05-C09.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C11 — Inducción](B05-C11.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C13 — Contraejemplos](B05-C13.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C15 — Invariantes](B05-C15.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C17 — Axiomas](B05-C17.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C19 — Demostraciones constructivas](B05-C19.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C21 — Tablas de verdad](B05-C21.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C22 — Equivalencias y leyes de De Morgan](B05-C22.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C23 — Cuantificadores negados](B05-C23.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C24 — Demostración directa](B05-C24.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C25 — Existencia y unicidad](B05-C25.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C26 — Inducción estructural](B05-C26.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C27 — Demostración por casos](B05-C27.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C28 — Principio del buen orden](B05-C28.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C29 — Errores lógicos y circularidad](B05-C29.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C30 — Conjetura frente a teorema](B05-C30.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C31 — Demostraciones asistidas por computador](B05-C31.md) | 📝 ficha (por desarrollar) | B02 |
| [B05-C32 — Lectura y crítica de una prueba](B05-C32.md) | 📝 ficha (por desarrollar) | B02 |
<!-- clases:fin -->

## Clase por clase

Cada ficha describe lo que se estudia en la clase. Recuerda que todas son fichas por desarrollar: el texto de abajo es una guía de lo que vas a encontrar, no una clase terminada.

### B05-C01 — Proposiciones

La pregunta de esta clase es de qué cosas se puede hablar con rigor. Una proposición es una afirmación que es verdadera o es falsa, pero no ambas cosas a la vez. «Siete es primo» es una proposición verdadera. «Nueve es primo» es una proposición falsa. «Cierra la puerta» no lo es, porque una orden no se puede calificar de verdadera. Tampoco lo es «x es mayor que cinco», mientras no sepamos qué es x. Esa frase queda a medias, y la clase de cuantificadores explica cómo completarla.

La clase presenta los conectores básicos. La negación cambia el valor de verdad. La conjunción, con «y», es verdadera solo cuando ambas partes lo son. La disyunción, con «o», es verdadera cuando al menos una parte lo es. Con ellos se construyen proposiciones compuestas y se estudia cuándo son verdaderas, dependiendo solo de las partes. Un ejemplo breve: «ocho es par y ocho es mayor que diez» es falsa, porque la segunda parte lo es.

Lo que suele costar es dejar el lenguaje cotidiano. «O» inclusivo contra exclusivo, o frases con ambigüedad, confunden al principio. Conecta con Tablas de verdad, que sistematizan el cálculo, y con Implicación, que añade el conector más delicado.

### B05-C03 — Cuantificadores

Aquí se estudia cómo hablar de muchos objetos a la vez. Los dos cuantificadores son «para todo» y «existe». El primero afirma que una propiedad vale para cada elemento de un conjunto. El segundo afirma que hay al menos uno que la cumple. La frase «x es mayor que cinco» no era proposición, pero «existe un entero x mayor que cinco» sí lo es, y es verdadera. Y «para todo entero x, x es mayor que cinco» también lo es, pero es falsa.

Un ejemplo para sentir la diferencia: «todos los números primos son impares» es falsa, porque el dos es primo y es par. «Existe un primo par» es verdadera, y el dos es el testigo. Fíjate en que un solo ejemplo basta para confirmar un «existe» y para refutar un «para todo», pero no basta para confirmar un «para todo».

Lo que cuesta es el orden de los cuantificadores. «Para todo número hay otro mayor» no dice lo mismo que «hay un número mayor que todos». Con tres letras y dos cuantificadores se puede cambiar el sentido por completo. Conecta con Cuantificadores negados y con Contraejemplos.

### B05-C05 — Implicación

La implicación es el conector «si P, entonces Q», y es el más usado y el más malentendido. En lógica, afirma solo esto: no ocurre que P sea verdadera y Q falsa. Eso significa que cuando P es falsa la implicación se considera verdadera, sin decir nada sobre Q. A este comportamiento se le llama verdad por vacuidad, y parece raro hasta que se entiende que la implicación no habla de causas, solo de no tener ejemplos en contra.

Un ejemplo: «si n es múltiplo de 4, entonces n es par». Para n igual a 6, P es falsa, y la implicación no se rompe. Solo se rompería con un múltiplo de 4 que fuera impar, y ese número no existe. La clase presenta además los parientes de la implicación (recíproca, inversa y contrapositiva) y las lecturas del lenguaje: «solo si», «es condición suficiente», «es condición necesaria».

Cuesta mucho aceptar que una promesa con premisa falsa no se incumple. Conecta con Contraposición y Demostración directa, que son las dos primeras formas de probar una implicación.

### B05-C07 — Contraposición

La pregunta de la clase es cómo probar una implicación cuando el camino directo es incómodo. La contrapositiva de «si P entonces Q» es «si no Q entonces no P», y es lógicamente equivalente: son verdaderas o falsas al mismo tiempo. Por eso, para probar la original, basta probar la contrapositiva. Es una estrategia de cambio de perspectiva, como entrar en una casa por la puerta trasera cuando la delantera está cerrada.

Un ejemplo clásico: demostrar que si el cuadrado de un entero es par, el entero es par. Directamente cuesta, porque partimos de un cuadrado y debemos recuperar la raíz. Por contraposición se supone que el entero es impar, se escribe como 2k más 1, y se ve que su cuadrado es impar. Con eso, la contrapositiva queda probada y la original también.

El error típico es probar la recíproca creyendo que se probó la original. Otro, más sutil, es negar mal la conclusión. Conecta con Equivalencias y leyes de De Morgan, que explican cómo negar con seguridad, y con Contradicción, que usa una idea parecida.

### B05-C09 — Contradicción

La demostración por contradicción, o por reducción al absurdo, hace algo audaz: supone que lo que queremos probar es falso y deduce de ahí algo imposible. Como una premisa razonable no puede llevar a un absurdo, la suposición inicial era errónea, y la afirmación es verdadera. El motor es el principio de que una proposición y su negación no pueden valer a la vez.

El ejemplo emblemático es la irracionalidad de la raíz de dos. Se supone que es una fracción irreducible a sobre b, se eleva al cuadrado, y se concluye que a y b serían ambos pares, lo que contradice que la fracción fuera irreducible. Otro ejemplo famoso, atribuido a Euclides, prueba que hay infinitos números primos.

Lo que cuesta es saber qué suponer y cuándo se ha llegado de verdad a una contradicción, no solo a algo incómodo. A veces una prueba por contradicción esconde una directa. Conecta con Contraposición, con Existencia y unicidad y con Errores lógicos.

### B05-C11 — Inducción

La inducción matemática responde a una pregunta muy concreta: cómo probar algo para infinitos números naturales con un número finito de pasos. Funciona como una fila de fichas de dominó. Si la primera cae (caso base) y cada ficha que cae derriba a la siguiente (paso inductivo), caen todas. No se comprueba cada caso; se prueba el mecanismo que los encadena.

Un ejemplo: la suma de los primeros n números enteros positivos es n por n más uno, dividido entre dos. Para n igual a uno vale. Si vale para n, al sumar el siguiente término, n más uno, resulta la fórmula con n más uno en lugar de n. Con eso queda probada para todos.

Lo que suele costar es comprender por qué el paso inductivo no es circular: no se supone lo que se quiere probar, sino que se supone el caso n para deducir el n más uno. Otro error es olvidar el caso base. Conecta con Principio del buen orden, con Inducción estructural y con Invariantes.

### B05-C13 — Contraejemplos

Un contraejemplo es un caso concreto que refuta una afirmación universal. Su valor es enorme porque basta uno solo. Para derribar «para todo x se cumple P», hay que encontrar un x donde no se cumpla. La clase enseña a buscarlos con método: probar casos pequeños, casos extremos, casos con el cero o el uno, casos que rompen la simetría.

El ejemplo clásico es el polinomio n al cuadrado más n más cuarenta y uno. Da un número primo para todos los valores de n desde cero hasta treinta y nueve, lo que invita a creer que siempre lo hace. Pero para n igual a cuarenta da 1681, que es cuarenta y uno por cuarenta y uno. Cuarenta casos favorables no probaron nada, y un caso en contra lo derribó.

Lo que cuesta es resistirse a la idea de que muchos casos favorables equivalen a una prueba. Conecta con Cuantificadores negados, que explican por qué refutar un «para todo» es encontrar un «existe», y con Conjetura frente a teorema.

### B05-C15 — Invariantes

Un invariante es una cantidad o propiedad que no cambia mientras un proceso avanza. Es una de las herramientas más elegantes para demostrar que algo es imposible o que un algoritmo es correcto. Si el invariante vale al inicio y cada paso lo conserva, vale siempre. Y si el objetivo exigiría romperlo, el objetivo es inalcanzable.

El ejemplo típico es el tablero de ajedrez al que se le quitan dos esquinas opuestas. Quedan 62 casillas; se quiere cubrirlas con fichas de dominó que cubren dos casillas contiguas. Cada ficha cubre una casilla de cada color. Pero las esquinas opuestas tienen el mismo color, así que quedan 30 de un color y 32 del otro. La igualdad entre colores es lo que cualquier cubrimiento exigiría, y no se cumple.

Lo difícil es descubrir cuál es el invariante, porque no viene dado. Conecta con Inducción, de la que es un primo cercano, y más adelante con la verificación de algoritmos, donde se llama invariante de bucle.

### B05-C17 — Axiomas

Una demostración parte de algo, y ese algo no puede probarse con la misma demostración. Los axiomas son los puntos de partida que se aceptan sin prueba dentro de una teoría. La clase pregunta qué es un axioma, de dónde sale, qué hace falta pedirle y qué se puede hacer con él. También presenta las definiciones como acuerdos de lenguaje, distintos de los axiomas, que fijan el significado de los términos.

Un ejemplo histórico es el quinto postulado de Euclides, sobre rectas paralelas. Durante siglos se intentó deducirlo de los demás, hasta que se entendió que se puede negar y obtener geometrías coherentes distintas. La lección es que un axioma no es una verdad grabada en el universo, sino una elección del marco de trabajo.

Lo que cuesta es aceptar que lo probado depende de lo aceptado. Conecta con Demostración directa, que arranca de axiomas y definiciones, y con Conjetura frente a teorema.

### B05-C19 — Demostraciones constructivas

Una prueba constructiva demuestra que algo existe construyéndolo, es decir, mostrando cómo obtenerlo. En contraste, una prueba no constructiva puede garantizar que existe sin decir cómo encontrarlo. La clase estudia la diferencia y por qué importa tanto en informática: un algoritmo es una construcción, y probar que existe una solución sin dar un método deja el problema práctico sin resolver.

Un ejemplo: probar que entre dos números racionales distintos hay otro racional. Basta dar el promedio de ambos. No solo se afirma que existe; se da la fórmula para calcularlo. Otro ejemplo es la división euclídea, que dado un entero y un divisor positivo da el cociente y el resto con un procedimiento concreto.

Lo que cuesta es notar que no toda demostración de existencia ofrece un método. Conecta con Existencia y unicidad, con Contradicción, que suele producir pruebas no constructivas, y con Demostraciones asistidas por computador.

### B05-C21 — Tablas de verdad

Una tabla de verdad lista todas las combinaciones de valores de las proposiciones simples y calcula el valor de la proposición compuesta en cada una. Para dos proposiciones hay cuatro filas, para tres hay ocho y para n hay dos elevado a n. Es un método mecánico y completo: si dos expresiones dan la misma columna final, son equivalentes, y si una da siempre verdadero, es una tautología.

Un ejemplo breve: la tabla de «si P entonces Q» da verdadero, falso, verdadero, verdadero para las combinaciones en que P y Q valen respectivamente verdadero y verdadero, verdadero y falso, falso y verdadero, falso y falso. La única fila falsa es la que tiene premisa verdadera y conclusión falsa.

Lo que cuesta es la explosión de filas cuando hay muchas letras y la tentación de llenar la tabla sin entender. Conecta con Proposiciones, que le da la materia, con Equivalencias y De Morgan, que la usa como juez, y con la clase de demostraciones asistidas por computador, donde el cálculo exhaustivo se automatiza.

### B05-C22 — Equivalencias y leyes de De Morgan

Dos proposiciones son equivalentes cuando tienen siempre el mismo valor de verdad. Las leyes de De Morgan son las equivalencias más útiles para negar. Dicen que negar una conjunción equivale a la disyunción de las negaciones, y que negar una disyunción equivale a la conjunción de las negaciones. En palabras: la negación de «A y B» es «no A o no B».

Un ejemplo cotidiano: «no es cierto que sea rico y famoso» significa «o no es rico o no es famoso». Basta con que falle una de las dos. Con números, la negación de «x es mayor que dos y menor que cinco» es «x es menor o igual que dos, o mayor o igual que cinco».

Lo que cuesta es aplicar la ley con la mano y no con el instinto: el error común es negar cada parte pero dejar el conector. Conecta con Tablas de verdad, que la verifican, y con Cuantificadores negados, donde la misma idea cruza los cuantificadores.

### B05-C23 — Cuantificadores negados

Aquí se aprende a negar frases con «para todo» y «existe». La regla es simétrica y fácil de decir. La negación de «para todo x, P» es «existe x tal que no P». La negación de «existe x tal que P» es «para todo x, no P». Cada cuantificador se voltea, y la negación pasa a la propiedad interior.

Un ejemplo: la negación de «todos los estudiantes aprobaron» es «existe al menos un estudiante que no aprobó», y no «ningún estudiante aprobó». Con dos cuantificadores se voltea cada uno, y se niega lo de dentro. La negación de «para todo número hay otro mayor» es «existe un número tal que ninguno es mayor».

Lo que cuesta es la tentación de negar con el opuesto exagerado, es decir, sustituir «todos» por «ninguno». Conecta con Contraejemplos, que son testigos de la negación de un universal, y con Errores lógicos, donde estos descuidos abundan.

### B05-C24 — Demostración directa

La demostración directa es el camino más natural: se parte de las hipótesis y de lo ya sabido, y se encadenan pasos justificados hasta llegar a la conclusión. Cada paso debe apoyarse en una definición, un axioma, un resultado anterior o una regla de razonamiento. La clase enseña a escribir pruebas con una estructura limpia: qué se supone, qué se quiere probar y por qué cada línea sigue de la anterior.

Un ejemplo: probar que la suma de dos enteros pares es par. Se escriben como 2a y 2b, su suma es 2a más 2b, que es 2 por a más b. Eso es el doble de un entero, así que es par. Cada igualdad tiene una razón, y el paso clave fue usar la definición de número par.

Lo que cuesta es empezar: saber qué definiciones desplegar. Un buen consejo es traducir cada término a su definición antes de buscar una idea brillante. Conecta con Axiomas, con Implicación y con Demostración por casos.

### B05-C25 — Existencia y unicidad

Muchos resultados dicen que hay una única solución. Eso son dos afirmaciones distintas y se prueban por separado. La existencia dice que al menos un objeto cumple la propiedad. La unicidad dice que a lo sumo uno la cumple. Un símbolo habitual para «existe un único» junta ambas ideas. La estrategia típica para la unicidad es suponer que hay dos objetos y demostrar que son iguales.

Un ejemplo: la ecuación 2x más 3 igual a 11 tiene una solución, x igual a 4, y es única porque si dos valores la resolvieran, restando las ecuaciones saldría que son iguales. Otro caso: el inverso de un número no nulo en los racionales existe y es único.

Lo que cuesta es probar solo una de las dos mitades y creer que se probaron ambas. Conecta con Demostraciones constructivas, que dan la existencia con un método, y con Contradicción, que a veces se usa para la unicidad.

### B05-C26 — Inducción estructural

La inducción estructural extiende la idea de la inducción a objetos definidos por construcción: listas, árboles, expresiones, fórmulas lógicas. Si un objeto se define con casos base y reglas que combinan objetos más pequeños, una propiedad se prueba para todos verificando los casos base y comprobando que cada regla de construcción la conserva.

Un ejemplo: las expresiones con paréntesis bien formadas se definen así: la cadena vacía es válida, y si A y B lo son, también lo son «(A)» y «AB». Se prueba por inducción estructural que toda expresión válida tiene tantos paréntesis de apertura como de cierre. Los casos base y las reglas conservan esa igualdad.

Lo que cuesta es identificar bien la definición recursiva y no olvidar ninguna de sus reglas. Conecta con Inducción, de la que parte, y con la verificación de programas que manipulan estructuras de datos.

### B05-C27 — Demostración por casos

A veces una afirmación se parte de manera natural en situaciones distintas. Se demuestra cada una por separado y se comprueba que no falta ninguna. La clase explica cómo elegir una partición exhaustiva y cuándo conviene: paridad, signo, resto al dividir entre un número, orden entre dos cantidades.

Un ejemplo con resultado comprobado: todo cuadrado deja resto cero o uno al dividirlo entre cuatro. Si n es par, es 2k y su cuadrado es 4k al cuadrado, resto cero. Si es impar, es 2k más 1 y su cuadrado es 4 por k al cuadrado más k, más uno, resto uno. Con dos casos que cubren todo, queda probado.

Lo que cuesta es asegurar que los casos son completos. Olvidar uno invalida la prueba. Conecta con Demostración directa y con Tablas de verdad, que son una prueba por casos mecánica sobre combinaciones de valores.

### B05-C28 — Principio del buen orden

El principio del buen orden afirma que todo conjunto no vacío de números naturales tiene un elemento mínimo. Parece una obviedad, y a la vez es muy potente. Es equivalente a la inducción, y a menudo da pruebas más cómodas. Se usa en el argumento del mínimo contraejemplo: si una propiedad fallara para algún natural, habría un menor que falla, y se busca una contradicción con él.

Un ejemplo: probar que el algoritmo de Euclides termina. Los restos sucesivos forman una secuencia de naturales estrictamente decreciente. Si no terminara, el conjunto de restos no tendría mínimo, lo cual contradice el principio. Además, cuando se llega a cero, el último resto no nulo es el máximo común divisor.

Lo que cuesta es notar que el principio no vale para los reales positivos, donde no hay mínimo en un intervalo abierto. Conecta con Inducción, con Contradicción y con los algoritmos.

### B05-C29 — Errores lógicos y circularidad

Esta clase es un catálogo de maneras de equivocarse. Entre ellas están la afirmación del consecuente, que confunde la implicación con su recíproca; la negación del antecedente; la petición de principio, que supone lo que se quiere probar; la generalización apresurada; la división por cero escondida en una cuenta; y las pruebas por ejemplo que fingen ser generales.

Un ejemplo de circularidad: «este método es fiable porque siempre da buenos resultados, y sabemos que son buenos porque el método los da». El argumento da vueltas sin apoyarse en nada exterior. Otro, de álgebra: una prueba que parte de a igual a b y divide por a menos b llega a que uno es igual a dos, escondiendo una división por cero.

Lo que cuesta es detectarlo cuando el error está disfrazado de pasos plausibles. Conecta con Implicación, con Contraejemplos y con Lectura y crítica de una prueba.

### B05-C30 — Conjetura frente a teorema

Una conjetura es una afirmación que se cree cierta, pero no está demostrada. Un teorema es una afirmación demostrada. La clase se dedica a mantener esa frontera limpia. Una conjetura puede tener muchísimos casos a favor y seguir siendo conjetura, y puede ser falsa. Un teorema, aunque sea poco intuitivo, no es opinable mientras su prueba sea correcta.

Dos ejemplos conocidos de conjeturas abiertas: la de Goldbach, que dice que todo par mayor que dos es suma de dos primos, y la de Collatz, sobre una secuencia que se reduce a uno. Ambas se han comprobado con ordenadores para rangos enormes, y no por eso son teoremas. El rango exacto verificado debe consultarse en fuente primaria.

Lo que cuesta es resistir el deseo de que lo muy probable se dé por demostrado. Conecta con Contraejemplos, con Errores lógicos y con Demostraciones asistidas por computador.

### B05-C31 — Demostraciones asistidas por computador

La computación se mete en las demostraciones de dos maneras. En una, el ordenador comprueba un número enorme de casos que una persona no podría revisar. En otra, un asistente de pruebas verifica que cada paso de una demostración formal sigue las reglas. Son cosas distintas: la primera plantea la pregunta de si confiamos en el programa, y la segunda baja esa confianza a un núcleo pequeño y revisable.

Un ejemplo conocido es el teorema de los cuatro colores, cuya prueba histórica se apoyó en una revisión por ordenador de muchos casos. Para tener el detalle concreto hay que acudir a fuentes primarias. Otra idea útil es la verificación de pequeños casos con código, como los que se usan en este bloque.

Lo que cuesta es entender que correr un programa no es probar nada si no se justifica que el programa es correcto. Conecta con Conjetura frente a teorema y con Lectura y crítica de una prueba.

### B05-C32 — Lectura y crítica de una prueba

La clase final entrena la lectura activa. Leer una prueba no es seguirla con la vista; es comprobar cada paso, anotar qué se supone y qué se concluye, identificar la técnica y buscar los huecos. La pregunta guía es: ¿qué obligaría a esta prueba a fallar? Para responderla se cambian hipótesis, se prueban casos extremos y se intenta reescribir el argumento con otras palabras.

Un ejemplo de ejercicio: dada una prueba de que toda cantidad n cumple una propiedad, se pide identificar dónde se usa cada hipótesis. Una prueba que nunca usa una hipótesis necesaria es sospechosa: o la hipótesis sobra o la prueba se salta algo.

Lo que cuesta es pasar de «me convence» a «está justificado línea a línea». Conecta con todas las clases anteriores, porque aplica el catálogo de técnicas y de errores, y sirve de entrada a los bloques donde los resultados se citan con prueba.

## Conceptos clave paso a paso

### Evidencia frente a certeza

Imagina que quieres saber si todas las cajas de un almacén contienen tornillos. Abres diez y todas los tienen. Eso es evidencia. Si abres las cinco mil, es certeza, porque has examinado el total. En matemáticas, el universo suele ser infinito, así que no podemos abrirlas todas. La demostración sustituye ese examen imposible por un argumento general, que explica por qué cualquier caja tendría que contener tornillos.

La analogía tiene un límite. En el almacén, la certeza se obtiene mirando todo. En matemáticas, la certeza viene de razonar con reglas, no de contar. Por eso, un programa que verifica un millón de casos no sustituye a la prueba, aunque es útil para encontrar contraejemplos y para ganar confianza antes de intentar demostrar.

### Proposición, predicado y cuantificador

Una proposición tiene un valor de verdad fijo. Un predicado es una frase con una variable, como «x es par», que se vuelve proposición cuando se da valor a x o se cuantifica. Esa es la maquinaria: los predicados describen propiedades, los cuantificadores dicen para cuántos objetos se afirman.

Piensa en un predicado como un molde que acepta objetos. Si metes el seis en el molde de «x es par», sale una proposición verdadera. Si metes el siete, falsa. Y si dices «para todo x en los enteros», estás probando el molde con todos los objetos a la vez.

### Qué significa realmente «si… entonces»

La implicación no habla de causas. Habla de garantías. «Si llueve, el suelo se moja» promete que no ocurrirá que llueva y el suelo quede seco. No promete nada cuando no llueve: el suelo puede estar mojado por otra razón o seco. Por eso una implicación con premisa falsa no es falsa. No se ha roto ninguna promesa, porque la condición para que rigiera nunca se dio.

Tradúcela siempre a su única forma de fallar: premisa verdadera y conclusión falsa. Con ese criterio se resuelven casi todas las dudas. También se entiende por qué «P implica Q» y «Q implica P» son afirmaciones distintas: cada una falla en una situación diferente.

### Negar con cuidado

Negar bien es una habilidad más sutil de lo que parece. Para negar una conjunción basta con que falle una de las partes. Para negar una disyunción deben fallar las dos. Para negar un «para todo», basta un caso que falle. Para negar un «existe», todos los casos deben fallar. Con estas reglas de bolsillo se evitan los errores más comunes.

Un truco práctico: antes de escribir la negación, pregúntate cuál sería un ejemplo que haga falsa la frase original. Esa respuesta describe el tipo de caso que la negación debe afirmar que existe.

### El esqueleto de una inducción

Toda inducción tiene tres partes visibles. El caso base prueba la propiedad para el primer valor. La hipótesis de inducción supone que la propiedad vale para un valor cualquiera, llamado n. El paso inductivo demuestra, usando esa hipótesis, que vale para n más uno. Como cada paso alcanza al siguiente, se cubre toda la fila infinita.

Hay dos errores de esqueleto muy comunes. Uno es no probar el caso base, y entonces no hay primera ficha. El otro es que el paso inductivo funcione solo para algunos valores de n, y entonces la cadena se corta. La inducción fuerte, que supone la propiedad para todos los valores menores o iguales que n, es la versión útil cuando el siguiente depende de varios anteriores.

### Contradicción frente a contraposición

Las dos técnicas se parecen, y conviene separarlas. En la contraposición, para probar «si P entonces Q», se prueba «si no Q entonces no P». El objetivo es una implicación de la misma familia. En la contradicción, se supone la negación de la conclusión y se deriva una contradicción cualquiera, no necesariamente con la hipótesis.

La contraposición es más ordenada, porque se sabe adónde se llega. La contradicción es más flexible, porque cualquier absurdo sirve. Una regla de oro: si tu prueba por contradicción termina contradiciendo precisamente la hipótesis, probablemente era una contraposición disfrazada y puedes reescribirla de forma más limpia.

### Invariantes y monovariantes

Un invariante es algo que no cambia. Un monovariante es algo que cambia siempre en el mismo sentido, por ejemplo una cantidad entera positiva que solo disminuye. Los dos sirven para razonar sobre procesos. El invariante prueba que un estado es inalcanzable. El monovariante, junto con el buen orden, prueba que el proceso termina, porque un entero positivo que disminuye siempre no puede hacerlo indefinidamente.

### Definiciones, axiomas y teoremas

Una definición fija el significado de una palabra: un número es primo si tiene exactamente dos divisores positivos. Un axioma se acepta como punto de partida de una teoría. Un teorema se deduce de ellos. Y un lema es un teorema auxiliar que se prueba para usarlo en otro mayor. Entender el papel de cada pieza hace que leer un libro de matemáticas deje de ser una selva.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: la tabla de verdad de una implicación y de su contrapositiva

Queremos comprobar que «si P entonces Q» y «si no Q entonces no P» dicen lo mismo. Con dos proposiciones hay cuatro combinaciones, y se calculan una por una. Escribimos verdadero como 1 y falso como 0.

Si P vale 1 y Q vale 1, la original es verdadera, y la contrapositiva también, porque su premisa, no Q, es falsa. Si P vale 1 y Q vale 0, la original es falsa. La contrapositiva tiene premisa verdadera y conclusión, no P, falsa, así que también es falsa. Si P vale 0 y Q vale 1, la original es verdadera, y la contrapositiva también, porque su conclusión es verdadera. Si ambas valen 0, la original es verdadera, y la contrapositiva, con premisa verdadera y conclusión verdadera, también.

Las dos columnas coinciden en las cuatro filas, y eso es lo que significa ser equivalentes. De paso, la ley de De Morgan para negar una conjunción se comprueba con la misma técnica y también coincide en las cuatro filas.

```python
from itertools import product
imp = lambda p, q: (not p) or q
print(all(imp(p, q) == imp(not q, not p) for p, q in product([True, False], repeat=2)))
print(all((not (p and q)) == ((not p) or (not q)) for p, q in product([True, False], repeat=2)))
```

Las dos líneas imprimen verdadero. Fíjate en que el programa hizo exactamente lo mismo que una tabla de verdad: recorrer todas las combinaciones. Eso es una prueba, y no solo evidencia, porque las combinaciones posibles son solo cuatro y se han examinado todas.

### Ejemplo 2: inducción sobre una suma

Queremos demostrar que la suma de los primeros n enteros positivos es n por n más uno, dividido entre dos. El caso base, con n igual a uno, da una suma de uno, y la fórmula da uno por dos entre dos, que es uno. Vale.

Para el paso inductivo suponemos que vale para n. Sumamos el término siguiente, n más uno, a ambos lados. A la izquierda tenemos la suma hasta n más uno. A la derecha, n por n más uno entre dos, más n más uno. Sacando factor común n más uno, queda n más uno por n más dos, entre dos. Esa es la fórmula con n más uno en lugar de n, y el paso está probado.

Como comprobación numérica, para n igual a cien la fórmula da 100 por 101 entre 2, que son 5050, y sumar los cien términos con el ordenador da también 5050. Esa coincidencia es evidencia, y la inducción es lo que la convierte en certeza para todos los n.

```python
print(sum(range(1, 101)), 100 * 101 // 2)
print(sum(2*k - 1 for k in range(1, 11)))   # los diez primeros impares suman 100
```

La segunda línea ilustra un resultado hermano: la suma de los primeros n impares es n al cuadrado, y para n igual a diez da 100. Se prueba con el mismo esqueleto: el caso base es uno, y pasar de n a n más uno suma el impar 2n más 1, que completa el cuadrado.

### Ejemplo 3: un contraejemplo que derriba cuarenta casos

Consideremos la afirmación «para todo entero n mayor o igual que cero, n al cuadrado más n más 41 es primo». Probamos con n igual a 0, 1, 2 y así sucesivamente. Todos los valores hasta n igual a 39 dan números primos. Es una racha larga, y tentadora.

Pero con n igual a 40 el resultado es 40 al cuadrado más 40 más 41, es decir, 1600 más 40 más 41, que son 1681. Y 1681 es 41 por 41, que no es primo. Un solo contraejemplo basta para refutar la afirmación universal, a pesar de los cuarenta casos favorables.

```python
def es_primo(n): return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))
print(all(es_primo(n*n + n + 41) for n in range(40)))   # True
print(40*40 + 40 + 41, 41*41, es_primo(40*40 + 40 + 41))  # 1681 1681 False
```

La moraleja es doble. Por un lado, la evidencia favorable no sustituye a la prueba. Por otro, el ordenador es excelente para buscar el caso que falla. Un detalle más: la afirmación «2 elevado a n es mayor que n al cuadrado» falla para n igual a 2, 3 y 4, pero vale desde n igual a 5. Una propiedad puede cumplirse a partir de cierto punto, y el caso base de una inducción debe elegirse en consecuencia.

### Ejemplo 4: una prueba por casos con resto

Probemos que ningún cuadrado perfecto termina con resto 2 o 3 al dividir entre cuatro. Dividimos en dos casos exhaustivos según la paridad de n. Si n es par, n es 2k, y su cuadrado es 4k al cuadrado, resto cero. Si n es impar, n es 2k más 1, y su cuadrado es 4 por k al cuadrado más k, más uno, resto uno. No hay un tercer caso, y por tanto los únicos restos posibles son cero y uno.

Una consecuencia útil: el número 4003 deja resto 3 al dividirlo entre cuatro, y por tanto no puede ser un cuadrado perfecto. La comprobación numérica sobre los primeros mil enteros da, en efecto, solo los restos cero y uno.

```python
print({n*n % 4 for n in range(1000)}, 4003 % 4)   # {0, 1} 3
```

Presta atención a la diferencia de estatus. El conjunto de mil restos es evidencia. La prueba por casos explica por qué no puede ser otro para ningún n. Ese contraste entre ver y entender es el corazón del bloque.

### Ejemplo 5: un invariante que prohíbe un cubrimiento

Quitamos dos esquinas opuestas a un tablero de ajedrez de 8 por 8. Quedan 62 casillas. ¿Se pueden cubrir con 31 fichas de dominó, cada una sobre dos casillas contiguas? Cada ficha cubre una casilla clara y una oscura, así que el número de casillas claras cubiertas siempre es igual al de oscuras. Ese es el invariante.

Las dos esquinas opuestas tienen el mismo color, porque la suma de fila y columna tiene la misma paridad en ellas. Al quitarlas, el tablero queda con 30 casillas de un color y 32 del otro. El invariante exigiría 31 y 31, y por eso el cubrimiento es imposible, sin necesidad de probar ninguna de las enormes cantidades de colocaciones.

```python
celdas = [(r, c) for r in range(8) for c in range(8) if (r, c) not in [(0, 0), (7, 7)]]
claras = sum((r + c) % 2 == 0 for r, c in celdas)
print(len(celdas), claras, len(celdas) - claras)   # 62 30 32
```

El código solo cuenta casillas, y lo que prueba la imposibilidad es el razonamiento sobre el invariante. Esta es una buena forma de ver qué aporta cada herramienta.

### Ejemplo 6: conjeturas que resisten y números que sorprenden

Los números de Fermat son 2 elevado a 2 elevado a n, más uno. Para n de 0 a 4 dan 3, 5, 17, 257 y 65537, y todos son primos. Con cinco casos favorables y un patrón tan bonito, Fermat conjeturó que todos lo eran. Pero para n igual a 5 el número es 4294967297, que es 641 por 6700417. La conjetura era falsa.

Compáralo con la conjetura de Goldbach: todo par mayor que dos es suma de dos primos. Al comprobarla con código para todos los pares de 4 a 10000, no aparece ningún fallo. Eso es evidencia, no prueba, y por eso sigue siendo conjetura. Un caso similar es la secuencia de Collatz: partiendo de 27 se llega a 1 tras 111 pasos, y para todos los inicios hasta cien mil, el máximo de pasos es 350. Nadie ha demostrado que ocurra siempre.

```python
print([2**2**n + 1 for n in range(5)], 641 * 6700417 == 2**32 + 1)
print(all(any(es_primo(p) and es_primo(n - p) for p in range(2, n//2 + 1)) for n in range(4, 10001, 2)))
```

Sirve como regla de bolsillo: si un patrón tiene pocos casos, el contraejemplo puede estar a la vuelta de la esquina, como con Fermat. Y si tiene muchísimos casos, sigue sin ser teorema. Las cotas hasta las que se han verificado conjeturas famosas deben consultarse en fuentes primarias, y aquí solo se muestran los rangos pequeños que hemos calculado.

## Errores frecuentes y malentendidos

El primer error es creer que muchos ejemplos prueban una afirmación general. Ya vimos el polinomio de los cuarenta casos y los números de Fermat. Un ejemplo ilustra, y un contraejemplo refuta, pero ningún conjunto finito de ejemplos demuestra una afirmación sobre infinitos objetos.

El segundo es confundir una implicación con su recíproca. «Si es un cuadrado, deja resto cero o uno al dividir entre cuatro» es verdadera. «Si deja resto cero o uno al dividir entre cuatro, es un cuadrado» es falsa, porque el 5 deja resto uno y no es cuadrado. El esquema de la segunda figura resume este error: la recíproca y la inversa no son equivalentes a la original.

El tercero es negar mal. La negación de «todos» no es «ninguno», sino «alguno no». La negación de «y» no es «y no», sino «o no». Casi todas las confusiones se resuelven aplicando con calma De Morgan y la negación de cuantificadores, y no al oído.

El cuarto es el orden de los cuantificadores. «Para todo número existe otro mayor» es verdadera para los enteros. «Existe un número mayor que todos» es falsa. Mover un cuantificador de sitio cambia el significado, y por eso hay que leerlos de izquierda a derecha, uno a uno.

El quinto es la circularidad: usar, a lo largo de la prueba, justo lo que se quería demostrar, a veces envuelto en otras palabras. Se detecta preguntando de dónde salió cada afirmación. Si la respuesta es «de la conclusión», la prueba se muerde la cola.

El sexto es olvidar el caso base de una inducción, o hacer un paso inductivo que solo funciona desde cierto n. Un ejemplo famoso de argumento falso supone que todos los caballos de un grupo tienen el mismo color. El paso inductivo falla al pasar de uno a dos caballos, y todo el edificio se cae. Siempre hay que preguntarse si el paso vale para todos los valores permitidos de n.

El séptimo es creer que probar por contradicción es menos rigurosa. Es tan válida como la directa. Lo que sí conviene es evitar contradicciones innecesarias, que enredan una prueba más simple.

El octavo es dividir por algo que puede ser cero, o simplificar un factor sin comprobar que no se anula. Las pruebas falsas de que uno es igual a dos suelen esconder esa trampa en un paso de álgebra.

El noveno es asumir que un teorema se aplica fuera de sus hipótesis. Un teorema es una implicación, y si la premisa no se cumple, no dice nada de la conclusión. Muchos errores de modelado nacen de aplicar un resultado cuando no se cumplían las condiciones.

El décimo es creer que una verificación por ordenador es una demostración. Lo es solo si el cálculo es exhaustivo sobre un conjunto finito y el programa es correcto. En los demás casos es evidencia, valiosa pero no concluyente.

El undécimo es confundir axioma con verdad absoluta, o definición con teorema. Las definiciones se acuerdan, no se prueban; los axiomas se eligen, no se descubren. Decir «demuestra que un triángulo tiene tres lados» no tiene sentido, porque eso es parte de la definición de triángulo.

El duodécimo es creer que una prueba larga es más sólida que una corta. La solidez la da que cada paso esté justificado. Una prueba breve con un hueco vale menos que una larga sin ninguno.

## Glosario bilingüe

- **Proposición / proposition**: afirmación que es verdadera o falsa, pero no ambas.
- **Predicado / predicate**: frase con una variable que se vuelve proposición al dar valor a la variable o cuantificarla.
- **Conectivo lógico / logical connective**: operador que une proposiciones, como negación, conjunción, disyunción e implicación.
- **Negación / negation**: operación que invierte el valor de verdad de una proposición.
- **Conjunción / conjunction**: «y»; verdadera solo si ambas partes lo son.
- **Disyunción / disjunction**: «o» inclusivo; verdadera si al menos una parte lo es.
- **Implicación / implication**: «si P entonces Q»; falsa solo cuando P es verdadera y Q falsa.
- **Recíproca / converse**: la implicación con antecedente y consecuente intercambiados.
- **Inversa / inverse**: la implicación con ambos términos negados.
- **Contrapositiva / contrapositive**: «si no Q entonces no P»; equivalente a la original.
- **Equivalencia lógica / logical equivalence**: relación entre dos proposiciones que siempre tienen el mismo valor de verdad.
- **Tautología / tautology**: proposición que es verdadera en todas las filas de su tabla de verdad.
- **Contradicción lógica / contradiction**: proposición que es falsa en todas las filas.
- **Cuantificador universal / universal quantifier**: «para todo».
- **Cuantificador existencial / existential quantifier**: «existe al menos uno».
- **Contraejemplo / counterexample**: caso concreto que refuta una afirmación universal.
- **Demostración directa / direct proof**: encadenamiento de pasos desde las hipótesis hasta la conclusión.
- **Reducción al absurdo / proof by contradiction**: prueba que supone la negación de la tesis y llega a una contradicción.
- **Inducción matemática / mathematical induction**: método para probar una propiedad de todos los naturales con caso base y paso inductivo.
- **Caso base / base case**: primer valor para el que se comprueba la propiedad.
- **Hipótesis de inducción / induction hypothesis**: suposición de que la propiedad vale para un n cualquiera.
- **Principio del buen orden / well-ordering principle**: todo conjunto no vacío de naturales tiene un mínimo.
- **Invariante / invariant**: propiedad que se conserva a lo largo de un proceso.
- **Axioma / axiom**: afirmación aceptada sin prueba como punto de partida de una teoría.
- **Teorema / theorem**: afirmación demostrada a partir de axiomas y resultados previos.
- **Lema / lemma**: resultado auxiliar que se usa para probar un teorema.
- **Conjetura / conjecture**: afirmación que se cree cierta pero aún no está demostrada.
- **Prueba constructiva / constructive proof**: prueba de existencia que muestra cómo obtener el objeto.
- **Petición de principio / begging the question**: error que supone lo que se quiere demostrar.
- **Asistente de pruebas / proof assistant**: programa que verifica la corrección de cada paso de una demostración formal.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás decidir si una frase es una proposición y escribir con conectores y cuantificadores una afirmación en lenguaje natural, cuidando el orden de los cuantificadores. Podrás construir una tabla de verdad, usarla para decidir si dos expresiones son equivalentes y aplicar las leyes de De Morgan para negar conjunciones y disyunciones.

Podrás negar sin error frases con «para todo» y «existe», reconocer el contraejemplo que refuta una afirmación universal y buscarlo con método, a mano o con ayuda de código. Podrás distinguir una implicación de su recíproca, su inversa y su contrapositiva, y saber cuáles son equivalentes.

Podrás elegir una técnica adecuada para probar un enunciado: directa, contraposición, contradicción, casos, inducción o construcción. Podrás escribir una inducción completa, con caso base, hipótesis y paso, y reconocer cuándo hace falta inducción fuerte o estructural. Podrás usar el principio del buen orden y buscar un invariante para probar que algo es imposible o que un proceso termina.

Podrás explicar qué es un axioma, una definición, un lema y un teorema, y por qué una conjetura, aunque esté muy comprobada, no es un teorema. Por último, podrás leer una prueba ajena de forma crítica, señalando los pasos que dependen de hipótesis y los huecos posibles, y decidir qué papel puede tener el ordenador sin confundir verificación con demostración.

## El hilo entre las clases

Si el bloque se resume en una frase, es esta: aprender qué cuenta como razón suficiente. Todas las clases son maneras de afinar esa idea. Las proposiciones y las tablas de verdad dan el idioma y la prueba mecánica sobre casos finitos. Los cuantificadores dan el idioma para hablar de infinitos objetos, y sus negaciones enseñan que un «para todo» se derriba con un solo caso. Ese es el puente hacia los contraejemplos.

La implicación es la bisagra del bloque. Casi todo teorema tiene forma de implicación, y casi toda técnica de prueba es una manera de atacarla. Directamente, se parte de la premisa y se llega a la conclusión. Por contraposición, se parte de la negación de la conclusión. Por contradicción, se supone la premisa y la negación de la conclusión a la vez. Por casos, se parte la premisa en trozos. Con la imagen de la segunda figura en la cabeza, se ve que estas técnicas son variaciones de una misma idea.

La inducción añade algo nuevo: el infinito numerable se domina con un mecanismo finito. Su prima, el principio del buen orden, lo hace con un argumento de mínimo. La inducción estructural lleva el mismo truco a listas, árboles y fórmulas, y los invariantes lo llevan a procesos que evolucionan paso a paso. Los tres comparten el espíritu de «algo se conserva y eso lo explica todo».

Los axiomas y las demostraciones constructivas ponen el marco: qué se acepta de partida y qué tipo de existencia se prueba. Existencia y unicidad separa dos preguntas que el lenguaje común mezcla. Las clases finales miran hacia fuera: errores lógicos y circularidad enseñan a desconfiar con método, conjetura frente a teorema pone la frontera honesta del conocimiento, las pruebas asistidas por computador discuten el papel de la máquina, y la lectura crítica integra todo en una habilidad práctica.

Con el resto del programa el hilo es nítido. Los bloques de conjuntos y de teoría de números usan estas técnicas de continuo. Los de recurrencias, complejidad y algoritmos dependen de la inducción y los invariantes. Los de probabilidad y estadística exigen distinguir entre lo que se demuestra, lo que se estima y lo que se simula. Y los bloques de auditoría y de ética recuperan la lectura crítica para evaluar afirmaciones de terceros.

## Debates abiertos y límites

El primer debate es filosófico: ¿qué es exactamente una demostración aceptable? Las matemáticas se escriben en lenguaje natural con apoyo de símbolos, y una prueba se acepta cuando la comunidad cree que podría formalizarse en detalle. Existe una brecha entre la prueba que se publica y la prueba formal completa, y los asistentes de pruebas intentan cerrarla. No hay consenso total sobre cuánto detalle es suficiente en cada contexto.

El segundo debate es la aceptación de pruebas muy largas o hechas con ordenador. Algunos matemáticos valoran que una prueba aporte comprensión, y no solo verificación. Una prueba que nadie puede revisar a mano plantea la pregunta de en qué se basa nuestra confianza: en el programa, en el compilador, en el equipo. Este es un tema abierto y vale la pena leerlo en fuentes especializadas.

El tercero es el estatus de la prueba constructiva frente a la no constructiva. La lógica clásica acepta que, si algo no puede no existir, existe. La corriente constructivista exige mostrar el objeto. Ambas posturas tienen consecuencias técnicas y es razonable estudiar las dos, aunque este bloque usa la lógica clásica por defecto.

El cuarto es el de los límites de la propia lógica formal. Existen resultados célebres, asociados a Gödel, que muestran que ciertos sistemas formales lo bastante potentes no pueden probar todas las verdades que expresan. Entenderlos bien requiere un estudio específico, y aquí solo se señalan como recordatorio de que «demostrable» y «verdadero» no son idénticos. Para los detalles precisos hay que acudir a fuentes primarias.

El quinto límite es de este programa. Que una afirmación se pueda probar no significa que sea útil para decidir en la vida real. Un teorema es verdadero dentro de su marco, bajo sus hipótesis. Aplicarlo a un fenómeno concreto exige comprobar que el modelo encaja, y eso es un juicio empírico, no una demostración. Del mismo modo, ningún razonamiento lógico, ni la inteligencia artificial, ni la computación cuántica permiten predecir el resultado de un sorteo genuinamente aleatorio: lo que las matemáticas ofrecen son leyes sobre el comportamiento conjunto, no profecías sobre el caso individual.

El último matiz es sobre el estado de este material. Las clases del bloque son fichas por desarrollar, y los ejemplos de esta guía son ilustraciones, no sustitutos de las clases. Mientras no haya revisión humana independiente, el contenido debe leerse como borrador de estudio.

## Cómo estudiar el bloque

Sigue la secuencia que muestra el mapa, que no coincide con el orden de los identificadores. Dedica más tiempo al núcleo que a la profundización, porque en el núcleo se forma el hábito. Unas dos o tres semanas bien repartidas son un ritmo razonable, aunque cada persona tiene el suyo.

En cada clase aplica un ciclo corto. Primero, lee el enunciado e intenta explicarlo con tus palabras. Segundo, prueba con ejemplos pequeños, sabiendo que es exploración. Tercero, intenta demostrarlo sin mirar la prueba. Cuarto, compara con la prueba y marca qué idea te faltó. Quinto, escribe de nuevo la demostración desde cero. Ese último paso es el que más enseña, y el que más se salta.

Lleva un cuaderno de técnicas. Para cada una anota cuándo conviene, cuál es su esqueleto y un ejemplo resuelto. Cuando te enfrentes a un enunciado nuevo, repasa el cuaderno y pregúntate qué técnica encaja. Con el tiempo, el reconocimiento se vuelve casi automático, igual que reconocer una jugada en ajedrez.

Usa el código con criterio. Para buscar contraejemplos es una herramienta magnífica: recorre un millón de casos en un instante. Para ganar confianza antes de probar, también. Pero nunca anotes «comprobado con código» como si fuera una prueba. Escribe «evidencia» y, si procede, «prueba pendiente».

Aprende a negar con papel y lápiz. Escribe cada afirmación, escribe su negación y busca un ejemplo concreto para cada una. Con diez ejercicios al día durante una semana se gana una soltura que ninguna lectura da por sí sola.

Trabaja con otras personas cuando puedas. Explicar una prueba a alguien, o criticar la de un compañero, enseña más que leerla. Si estudias solo, imagina a un lector escéptico que pregunta «¿por qué?» después de cada línea, y responde por escrito.

Después de cada clase, haz las preguntas de la [autoevaluación](AUTOEVALUACION.md) correspondientes, sin mirar las respuestas. Si fallas, no avances: vuelve a la sección del glosario o a la ficha de la clase. Una laguna de lógica se amplifica en los bloques siguientes.

## Para dar el bloque por cerrado

Puedes considerar el bloque cerrado cuando cumplas, sin ayuda, estos puntos. Dada una frase del lenguaje común, la escribes con conectores y cuantificadores, y escribes correctamente su negación. Dadas dos expresiones lógicas, decides si son equivalentes con una tabla de verdad o con las leyes de De Morgan.

Dada una implicación, escribes su recíproca, su inversa y su contrapositiva, y sabes decir cuáles equivalen a la original. Dado un enunciado sobre enteros, eliges una técnica y la ejecutas completa, con las justificaciones de cada paso. Escribes una inducción con caso base, hipótesis y paso inductivo sin saltarte nada, y explicas por qué no es circular.

Dada una afirmación universal que sospechas falsa, buscas un contraejemplo con método. Dado un proceso que cambia paso a paso, propones un invariante o un monovariante útil. Distingues con claridad una definición, un axioma, un lema, un teorema y una conjetura, y no llamas «demostrado» a lo que solo está comprobado en muchos casos.

Por último, lees una demostración corta, marcas qué usa en cada paso, y detectas un error deliberado si lo hay. Si superas con comodidad las preguntas de la autoevaluación, y entiendes las respuestas y no solo las memorizas, estás listo para seguir. Ningún bloque debe darse por completo sin revisión humana independiente, y este tampoco.

## Referencias

- Euclides, *Elementos*: fuente clásica de la geometría axiomática, de la prueba de la infinitud de los primos y de la reducción al absurdo. Consulta en línea no verificada de la edición concreta.
- Polya, G., *Cómo plantear y resolver problemas* (*How to Solve It*): clásico sobre estrategias de resolución y de prueba. Consulta en línea no verificada de la edición.
- Velleman, D., *How to Prove It: A Structured Approach*: introducción a la lógica y a las técnicas de demostración. Consulta en línea no verificada de la edición.
- Hammack, R., *Book of Proof*: texto introductorio sobre lógica y métodos de prueba. Consulta en línea no verificada de la edición y de las condiciones de uso.
- Documentación oficial del lenguaje Python sobre `itertools`, `all` y `any`, usados en los ejemplos de código. Consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B04 Álgebra lineal](../B04/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B06 Conjuntos y relaciones →](../B06/README.md)**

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
