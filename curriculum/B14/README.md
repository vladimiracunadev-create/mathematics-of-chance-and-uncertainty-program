<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 14 — Condensación combinatoria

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

**[← B13 Cobertura combinatoria](../B13/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B15 Pruebas combinatorias →](../B15/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 14 — Condensación combinatoria](../../assets/diagramas/bloques/B14.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Imagina que alguien te propone un reto. Tienes un conjunto de números y quieres elegir unas cuantas combinaciones de modo que, pase lo que pase, una de ellas se parezca mucho a un resultado futuro. No pides acertar. Pides una garantía de parecido. Este bloque estudia cuándo existe esa garantía, cuánto cuesta en número de combinaciones y, sobre todo, qué dice y qué no dice.

La idea tiene un nombre técnico: condensación combinatoria. «Condensar» significa reducir. Se parte de un universo grande de posibilidades y se busca un conjunto pequeño de combinaciones que lo represente en un sentido preciso. Ese sentido es la cobertura: cada grupo pequeño de números queda contenido en al menos una de las combinaciones elegidas. Es la misma noción que se estudió en el bloque anterior, [B13](../B13/README.md), pero aquí se aplica a una historia concreta y a una pregunta incómoda.

La historia es la de un método que circuló bajo el nombre de «método rumano» y que se asocia a compras masivas de boletos de lotería. Hay una reconstrucción matemática de ese método atribuida a Stömmer y hay una cronología de hechos vinculada al nombre de Mandel. Este bloque no da por buena ninguna versión. Las trata como hipótesis que se pueden contrastar, y separa con cuidado tres cosas que en la conversación popular se mezclan: el método de cobertura, la compra exhaustiva de todas las combinaciones y la supuesta capacidad de predecir un sorteo.

Conviene decir desde ya lo más importante. Un sorteo genuinamente aleatorio no se predice, ni con diseños de cobertura, ni con inteligencia artificial, ni con computación cuántica. Cubrir no es acertar. Un diseño de cobertura ofrece una garantía condicional: si el resultado cae dentro de cierto universo reducido, entonces alguna combinación del diseño comparte al menos cierto número de elementos con él. Si el resultado no cae ahí, la garantía no dice nada. Entender esa frase en profundidad es el objetivo central del bloque.

Hay otro objetivo, de método. Cuando una historia llega hasta nosotros por fuentes de distinta calidad, hay que aprender a pesar la evidencia. Por eso el bloque dedica clases enteras a distinguir fuentes primarias y secundarias, a medir la incertidumbre histórica y a revisar si un cambio de reglas explica un cambio de resultados. La matemática aquí sirve de instrumento para hacer preguntas más precisas, no para adornar una leyenda.

Todo se trabaja con instancias pequeñas y con datos ficticios. Las cuentas se pueden hacer a mano y comprobar con un programa corto. No hay apuestas reales, no hay conexión con operadores y no se estudia ningún premio en particular. Si un dato concreto de la historia no es universalmente conocido y seguro, aquí se dice que debe verificarse con fuente primaria, y no se inventa para rellenar el hueco.

Una advertencia sobre el estado del trabajo. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio que explica lo que se estudiará, y no una colección de clases terminadas ni revisadas por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

El bloque tiene dos prerrequisitos: [B13](../B13/README.md), que enseña cobertura combinatoria, y [B16](../B16/README.md), que enseña probabilidad clásica. Cada uno aporta una mitad de la pregunta. B13 da el vocabulario: bloques, cobertura de grupos de tamaño t, cotas inferiores como la de Schönheim, incidencia y verificación exhaustiva. B16 da la herramienta para interpretar: espacio muestral, eventos, equiprobabilidad, complemento, unión e intersección.

Sin B13 no sabrías qué es un diseño de cobertura ni por qué existe un mínimo de bloques. Sin B16 no sabrías calcular la probabilidad de que se cumpla la condición de la garantía, que es justo lo que separa un resultado matemático hermoso de un resultado útil. Un diseño puede ser perfecto y la condición que lo activa, rarísima. Este bloque junta ambas piezas y obliga a mirarlas a la vez.

La justificación del bloque en el currículo es clara: reconstruir el método histórico como hipótesis contrastable, sin confundirlo con predicción o garantía económica. La palabra «contrastable» es la clave. Una hipótesis es contrastable si se puede decir qué observación la refutaría. Aquí se aprende a formular la hipótesis de cobertura de modo que un resultado en contra la desmienta, y a no refugiarse en frases vagas que nada pueden desmentir.

Hay además una razón de higiene intelectual. Los temas de lotería atraen mitos: sistemas «infalibles», números «calientes», historias de fortunas sin fuente. Colocar este bloque después de la teoría de cobertura y de la probabilidad clásica permite abordar el mito con herramientas, no con opiniones. Primero se aprende a contar y a calcular, y solo entonces se lee la historia.

Por último, el bloque funciona como ejercicio de honestidad. Es el lugar de la ruta donde se practica decir «esto no lo sé» y «esto depende de la fuente». Esa disciplina sirve para todo lo que viene después, en especial cuando se estudian rentabilidades, regulación y conducta, donde un dato inventado hace mucho daño.

## Antes de empezar

Necesitas tres cosas de bloques anteriores. De B13, la idea de bloque y de cobertura t, y haber visto al menos una cota inferior. De B16, saber contar casos favorables entre casos posibles y manejar el complemento. De la aritmética básica, soltura con fracciones y con porcentajes. Si alguna de las tres te falla, repasa antes el bloque correspondiente.

También conviene manejar el coeficiente binomial. Se escribe C(n, k) y se lee «n sobre k». Cuenta de cuántas maneras se pueden elegir k elementos de un conjunto de n, sin importar el orden. Por ejemplo, C(5, 2) vale diez, porque en un grupo de cinco personas hay diez parejas posibles. En este bloque aparece por todas partes: cuenta los grupos pequeños que hay que cubrir y los grupos grandes con los que se cubren.

Una nota sobre la notación. Un diseño de cobertura se escribe C(v, k, t). La letra v es el tamaño del universo, es decir, cuántos números hay para elegir. La letra k es el tamaño de cada bloque, o sea, cuántos números lleva cada combinación. La letra t es el tamaño de los grupos que se quieren cubrir. El número mínimo de bloques que hacen falta se llama número de cobertura. Aviso para evitar una confusión muy común: el símbolo C(15, 6, 5) con tres números es un diseño, y C(15, 6) con dos números es un coeficiente binomial. Se escriben parecido pero no son lo mismo.

Sobre las herramientas, Python se usa como cuaderno de comprobación. Basta con tres piezas: el generador de combinaciones de la biblioteca estándar, la función que calcula coeficientes binomiales y el módulo de fracciones exactas. No hace falta saber programar de antemano. Leerás un fragmento corto, mirarás el resultado y lo compararás con tu cuenta a mano.

Un último consejo de ánimo. El tema suena a «trucos de lotería», y quizá eso te trajo aquí. Déjalo en la puerta. Lo que vas a estudiar es un capítulo serio de combinatoria con una aplicación histórica discutible, y justo por eso es un buen terreno para practicar el pensamiento crítico. Si al final del bloque has perdido las ganas de buscar sistemas milagrosos y has ganado la capacidad de explicar por qué no existen, el bloque ha cumplido.

## Mapa del bloque

El bloque tiene veintiséis clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases: del problema histórico a la incertidumbre histórica, pasando por la cobertura, el universo reducido, las garantías condicionales, la cota de conteo, el modelo de incidencia, las instancias pequeñas y la validación exacta. La segunda, llamada profundización y transferencia, reúne dieciséis clases que revisan la cronología, separan métodos, leen críticamente la reconstrucción, interpretan un diseño concreto y cierran con la reproducción científica sin apuestas reales.

Una nota sobre la numeración, que es herencia del programa. En el núcleo los números avanzan de dos en dos (C01, C03, hasta C19), y en la profundización avanzan de uno en uno (C21 a C36). No indica dificultad. Lo que manda es la secuencia de estudio que sigue el diagrama y la tabla de clases.

```mermaid
flowchart TD
  H[Problema histórico] --> S[Reconstrucción de Stömmer]
  S --> CP[Cobertura y predicción]
  CP --> UR[Universo reducido]
  UR --> GC[Garantías condicionales]
  GC --> CC[Cota de conteo]
  CC --> MI[Modelo de incidencia]
  MI --> IP[Instancias pequeñas]
  IP --> VE[Validación exacta]
  VE --> IH[Incertidumbre histórica]
  IH --> CR[Cronología de Mandel]
  CR --> SM[Método rumano y compras exhaustivas]
  SM --> LC[Lectura crítica de Stömmer]
  LC --> I1[Interpretar C 15,6,5]
  I1 --> HI[Inclusión de subconjuntos]
  HI --> CI[Cobertura condicional e incondicional]
  CI --> PU[Probabilidad de pertenecer al universo]
  PU --> GP[Aciertos parciales y límites]
  GP --> CA[Cubrir frente a acertar]
  CA --> CL[Diseños clásicos]
  CL --> CE[Certificados pequeños]
  CE --> CO[Costo abstracto]
  CO --> RI[Resultados incompatibles]
  RI --> EV[Evidencia primaria y secundaria]
  EV --> RC[Reglas y causalidad]
  RC --> RE[Reproducción sin apuestas]
```

La primera figura resume la idea más importante del bloque. Muestra tres capas: un universo grande, un universo reducido elegido antes del sorteo y el sorteo mismo. La garantía de un diseño solo se activa cuando el sorteo cae lo bastante dentro del universo reducido. El recuadro verde dice qué ocurre en ese caso favorable, el rojo dice qué ocurre en el resto, y el recuadro morado recoge la probabilidad de que la condición se dé en el ejemplo ficticio del bloque. Vuelve a esta imagen cada vez que una clase parezca prometer demasiado.

![Esquema de tres capas: universo completo, universo reducido y sorteo, con la garantía condicional](../../assets/diagrams/B14/01-cubrir-no-es-predecir.svg)

La segunda figura es una matriz de incidencia, la forma más sencilla de ver un diseño. Cada fila es un bloque, cada columna es un número, y una casilla marcada dice que ese número está en ese bloque. En el ejemplo hay siete números y siete bloques de tres. Las sumas por filas y por columnas se pueden comprobar con un vistazo, y la cuenta de abajo muestra por qué no sobra ningún bloque. Esta matriz será tu herramienta de verificación en las clases sobre incidencia, instancias pequeñas y certificados.

![Matriz de incidencia de siete números y siete bloques de tres, con las sumas por columna](../../assets/diagrams/B14/02-matriz-de-incidencia.svg)

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B14-C01 — Problema histórico](B14-C01.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C03 — Reconstrucción de Stömmer](B14-C03.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C05 — Diferencia entre cobertura y predicción](B14-C05.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C07 — Universo reducido](B14-C07.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C09 — Garantías condicionales](B14-C09.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C11 — Cota de conteo](B14-C11.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C13 — Modelo de incidencia](B14-C13.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C15 — Instancias pequeñas](B14-C15.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C17 — Validación exacta](B14-C17.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C19 — Incertidumbre histórica](B14-C19.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C21 — Cronología documentada de Mandel](B14-C21.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C22 — Separación del método rumano y las compras exhaustivas](B14-C22.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C23 — Lectura crítica de la reconstrucción de Stömmer](B14-C23.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C24 — Interpretación de C(15,6,5)](B14-C24.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C25 — Hipótesis de inclusión de subconjuntos](B14-C25.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C26 — Cobertura condicional frente a incondicional](B14-C26.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C27 — Probabilidad de pertenecer a un universo reducido](B14-C27.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C28 — Garantías de aciertos parciales y límites](B14-C28.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C29 — Diferencia entre cubrir y acertar](B14-C29.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C30 — Comparación con diseños de cobertura clásicos](B14-C30.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C31 — Certificados para ejemplos didácticos pequeños](B14-C31.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C32 — Análisis del costo abstracto de cobertura](B14-C32.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C33 — Resultados incompatibles con las hipótesis](B14-C33.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C34 — Evidencia histórica primaria y secundaria](B14-C34.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C35 — Revisión de cambios de reglas y causalidad](B14-C35.md) | 📝 ficha (por desarrollar) | B13, B16 |
| [B14-C36 — Reproducción científica sin apuestas reales](B14-C36.md) | 📝 ficha (por desarrollar) | B13, B16 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Todas son fichas por desarrollar: la tabla de arriba lo refleja y ninguna debe leerse como una clase ya escrita. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta.

### B14-C01 — Problema histórico

La pregunta de esta clase es qué problema quería resolver el método y por qué mereció una historia. El problema se puede enunciar sin lotería alguna: dado un universo de números, ¿se puede elegir un conjunto pequeño de combinaciones tal que cualquier resultado posible quede «cerca» de alguna de ellas? La idea central es que la historia es un caso de estudio para una pregunta combinatoria, y que hay que separar la anécdota del enunciado matemático.

Un ejemplo breve: con siete números y combinaciones de tres, siete bloques bastan para que cada pareja de números aparezca junta en algún bloque. Ese es el tipo de promesa que importa, no una promesa de acertar. La clase enseña a escribir la pregunta de forma que se pueda comprobar y a anotar qué datos históricos no se conocen con seguridad.

Lo que cuesta es resistir el relato heroico, donde un método brillante vence al azar. Se resuelve volviendo siempre al enunciado. Conecta con Reconstrucción de Stömmer, que formaliza el método, y con Incertidumbre histórica, que pregunta qué sabemos de verdad.

### B14-C03 — Reconstrucción de Stömmer

Responde a cómo se puede reconstruir, con matemática actual, un método del que solo llegan descripciones indirectas. Una reconstrucción es una hipótesis: dice «el método pudo funcionar así» y propone un modelo. La idea central es que reconstruir no es lo mismo que probar que así ocurrió. Se atribuye a Stömmer una reconstrucción de este tipo, y la clase la trata como un objeto de estudio que debe leerse con las fuentes delante.

Un ejemplo breve: si un modelo dice que se usó un universo reducido y un diseño de cobertura, se pueden calcular de antemano el número de bloques y la condición que activa la garantía. Si esas cuentas no cuadran con lo que cuenta la historia, la reconstrucción queda debilitada. La clase enseña a extraer de una reconstrucción sus supuestos explícitos y a listarlos uno por uno.

Cuesta separar lo que dice la fuente de lo que añade quien la interpreta. Conecta con Problema histórico, antes, y con Lectura crítica de la reconstrucción de Stömmer, que vuelve sobre ella con más herramientas.

### B14-C05 — Diferencia entre cobertura y predicción

La pregunta es qué afirma un diseño de cobertura y qué no afirma. Cobertura es un hecho sobre conjuntos: cada grupo de tamaño t está dentro de algún bloque. Predicción sería un hecho sobre el futuro: tal resultado saldrá. La idea central es que la primera es verificable con una tabla y la segunda es imposible en un sorteo aleatorio, de modo que confundirlas es el error más caro de todo el tema.

Un ejemplo breve: el diseño de siete bloques sobre siete números cubre las veintiuna parejas posibles. Si el sorteo extrae tres números, alguna pareja del sorteo está en un bloque. Eso no dice cuál sorteo saldrá, ni lo hace más probable. La clase usa ese contraste una y otra vez.

Cuesta porque el lenguaje cotidiano mezcla ambas ideas: «cubrir las posibilidades» suena a «tener la respuesta». Conecta con todo lo posterior. Es la brújula del bloque y reaparece en Diferencia entre cubrir y acertar.

### B14-C07 — Universo reducido

Responde a por qué se trabaja con un subconjunto de números en lugar de con todos. Un universo reducido es un subconjunto del universo completo que se fija antes del sorteo. La idea central es que reducir el universo abarata la cobertura, porque hay menos grupos que cubrir, pero a cambio la garantía solo vale si el sorteo cae en gran parte dentro de ese subconjunto.

Un ejemplo breve: en un universo de cuarenta y nueve números hay casi catorce millones de combinaciones de seis. Si se escogen quince números, hay cinco mil cinco combinaciones de seis dentro de ese subconjunto. La reducción es enorme, pero la probabilidad de que un sorteo caiga entero dentro es minúscula. La clase mide ambas cosas a la vez.

Lo que cuesta es entender que reducir no es gratis: se paga en probabilidad. Conecta con Garantías condicionales, que precisa la condición, y con Probabilidad de pertenecer a un universo reducido, que la calcula.

### B14-C09 — Garantías condicionales

La pregunta es cómo se enuncia correctamente lo que promete un diseño. Una garantía condicional tiene forma de implicación: si ocurre A, entonces ocurre B. Aquí A es «al menos t números del sorteo están en el universo reducido» y B es «algún bloque comparte al menos t números con el sorteo». La idea central es que la implicación es un teorema y la condición A es un suceso con su probabilidad.

Un ejemplo breve: tres bloques de cuatro números sobre un universo de seis cubren todas las parejas. Si el sorteo toma cuatro números de esos seis, alguna pareja del sorteo está en un bloque, así que hay al menos dos coincidencias. Comprobando los quince sorteos posibles se ve que en realidad siempre hay al menos tres. La garantía es una cota inferior, no el valor real.

Cuesta leer «si» como «porque». Cuando A no se cumple, la garantía queda en silencio y no hay contradicción. Conecta con Universo reducido y con Cobertura condicional frente a incondicional.

### B14-C11 — Cota de conteo

Responde a cuántos bloques hacen falta como mínimo, sin construir nada. La cota de conteo sale de dividir: hay C(v, t) grupos que cubrir y cada bloque de tamaño k cubre C(k, t) grupos, así que hacen falta al menos C(v, t) entre C(k, t) bloques, redondeado hacia arriba. La idea central es que contar da una cota inferior antes de intentar un diseño.

Un ejemplo breve: para v igual a quince, k igual a seis y t igual a cinco hay tres mil tres grupos de cinco y cada bloque cubre seis, de modo que hacen falta al menos quinientos uno. La cota de Schönheim, vista en el bloque anterior, mejora esa cifra a quinientos cuarenta y ocho. La clase compara ambas y muestra cuándo coinciden.

Cuesta recordar que una cota inferior no es una construcción: que no se pueda hacer con menos no significa que se pueda hacer con tantos. Conecta con Modelo de incidencia y con Análisis del costo abstracto de cobertura.

### B14-C13 — Modelo de incidencia

La pregunta es cómo se representa un diseño para poder verificarlo con una máquina. Una matriz de incidencia tiene una fila por bloque y una columna por número, con un uno donde el número pertenece al bloque. La idea central es que un diseño es un objeto finito y comprobable, y que la cobertura se convierte en una condición sobre filas.

Un ejemplo breve: en la matriz de siete columnas y siete filas de la segunda figura, cada fila suma tres y cada columna suma tres. Para ver si una pareja de números está cubierta, se busca una fila con unos en ambas columnas. La clase enseña a leer esas condiciones y a escribirlas como un programa de pocas líneas.

Cuesta pasar del dibujo al código sin errores de índice. Conecta con Cota de conteo, antes, y con Instancias pequeñas y Validación exacta, después.

### B14-C15 — Instancias pequeñas

Responde a por qué conviene empezar por casos que caben en una hoja. Una instancia pequeña es un diseño con pocos números, de modo que se puede comprobar a mano o con una búsqueda completa. La idea central es que los casos chicos enseñan el mecanismo sin la distracción del tamaño, y que sirven de banco de pruebas para cualquier afirmación general.

Un ejemplo breve: para seis números, bloques de cuatro y parejas por cubrir, dos bloques no alcanzan y tres sí, y se comprueba revisando todas las opciones. Para siete números, bloques de tres y parejas, seis bloques no alcanzan, y siete sí. Ambos resultados son demostrables por búsqueda exhaustiva.

Lo que cuesta es no generalizar a la ligera: un patrón que funciona con siete números puede no existir con ocho. Conecta con Modelo de incidencia y con Validación exacta.

### B14-C17 — Validación exacta

La pregunta es cómo se asegura uno de que un diseño cubre de verdad. Validar de forma exacta es recorrer todos los grupos de tamaño t y comprobar que cada uno está en algún bloque, sin muestreos ni aproximaciones. La idea central es que la cobertura es una propiedad de todo o nada, y una validación parcial no prueba nada.

Un ejemplo breve: para el diseño de quince números, bloques de seis y grupos de cinco, hay tres mil tres grupos que revisar, una cifra pequeña para un ordenador. La clase escribe el verificador, lo prueba con un diseño correcto y con uno al que se le quita un bloque, y comprueba que el verificador detecta el fallo.

Cuesta aceptar que un verificador también puede tener errores, por lo que se prueba con casos que deben fallar. Conecta con Instancias pequeñas y con Certificados para ejemplos didácticos pequeños.

### B14-C19 — Incertidumbre histórica

Responde a cuánto sabemos de verdad sobre lo ocurrido. La incertidumbre histórica es la distancia entre lo que se afirma y lo que está documentado. La idea central es que cada afirmación se clasifica como documentada, plausible o desconocida, y que una conclusión no puede ser más firme que su eslabón más débil.

Un ejemplo breve: «se compraron muchos boletos» es una afirmación vaga; «se compró tal cantidad en tal fecha» exige una fuente concreta. Si no hay fuente, la cifra no se usa. La clase construye una tabla con tres columnas: afirmación, fuente y grado de confianza.

Cuesta dejar un hueco vacío en vez de rellenarlo con algo verosímil. Cierra el núcleo conceptual y abre Cronología documentada de Mandel, donde se aplica esa tabla a una cronología real.

### B14-C21 — Cronología documentada de Mandel

La pregunta es qué se puede afirmar con respaldo sobre una secuencia de hechos asociados a Mandel. Una cronología documentada ordena sucesos y cita, para cada uno, la fuente que lo apoya. La idea central es que el orden de los hechos importa porque la causalidad solo puede ir del pasado al futuro, y que una fecha sin fuente es un rumor.

Un ejemplo breve de método: se escribe cada hecho en una fila, se anota si la fuente es primaria o secundaria y se marca lo no verificado. Los datos concretos de esa cronología, como fechas, lugares o cantidades, no se reproducen aquí y deben consultarse en las fuentes primarias. La clase enseña a comparar versiones que se contradicen.

Cuesta tolerar la incertidumbre, sobre todo cuando una versión es más atractiva. Conecta con Incertidumbre histórica y con Evidencia histórica primaria y secundaria.

### B14-C22 — Separación del método rumano y las compras exhaustivas

Responde a por qué no son lo mismo un método de cobertura y una compra de todas las combinaciones. La compra exhaustiva cubre todos los casos posibles, y por eso garantiza el acierto total, con un costo igual al número de combinaciones. Un diseño de cobertura cubre solo grupos pequeños, con muchos menos bloques, y por eso garantiza menos. La idea central es que son dos puntos distintos de un compromiso entre costo y garantía.

Un ejemplo breve: en una lotería de seis números elegidos entre cuarenta y nueve hay trece millones novecientas ochenta y tres mil ochocientas dieciséis combinaciones. Cubrirlas todas es exhaustivo. Un diseño de quinientos cuarenta y ocho bloques, en cambio, cubre otra cosa: grupos de cinco dentro de un universo de quince.

Cuesta porque las historias populares funden ambos conceptos en uno. Conecta con Cronología de Mandel y con Costo abstracto de cobertura. El costo se mide en bloques, no en dinero.

### B14-C23 — Lectura crítica de la reconstrucción de Stömmer

La pregunta es cómo se examina una reconstrucción como si fuera un artículo que hay que revisar. Una lectura crítica identifica supuestos, comprueba cuentas y busca resultados que contradirían el modelo. La idea central es una lista de verificación: ¿qué se supone?, ¿qué se calcula?, ¿qué se concluye?, ¿y qué no se puede concluir?

Un ejemplo breve: si una reconstrucción afirma que cierto diseño garantiza un resultado, se comprueba con el verificador de la clase de validación exacta. Si el diseño falla en un solo grupo, la afirmación cae. Si se sostiene, aún queda preguntar con qué probabilidad se activa la condición.

Cuesta no tomar una crítica como un ataque a la persona. Se critica el argumento, no al autor. Retoma Reconstrucción de Stömmer y prepara Interpretación de C(15,6,5).

### B14-C24 — Interpretación de C(15,6,5)

Responde a qué significa y qué implica concretamente ese diseño. C(15, 6, 5) es el número mínimo de combinaciones de seis números, tomadas entre quince, tales que cada grupo de cinco quede dentro de alguna. La idea central es leer sus tres parámetros: quince números, bloques de seis y grupos de cinco que se cubren.

Un ejemplo breve: hay tres mil tres grupos de cinco, cada bloque cubre seis, así que se necesitan al menos quinientos uno bloques por conteo y al menos quinientos cuarenta y ocho por la cota de Schönheim. Una construcción voraz hecha para este bloque produce setecientos veintiséis. El valor exacto del mínimo debe consultarse en un repositorio de tablas de cobertura; aquí no se afirma.

Cuesta recordar que entre la cota inferior y una construcción hay un intervalo de incertidumbre. Conecta con Cota de conteo y con Hipótesis de inclusión de subconjuntos.

### B14-C25 — Hipótesis de inclusión de subconjuntos

La pregunta es qué supuesto permite pasar de «cubro los grupos de cinco» a «acierto cinco números». La hipótesis es que el grupo de números acertados está contenido en el universo reducido. La idea central es que la inclusión de subconjuntos es el puente lógico: si el grupo de aciertos es un subconjunto de un bloque, hay al menos esa cantidad de coincidencias.

Un ejemplo breve: si el sorteo tiene seis números y cinco de ellos están en el universo reducido, esos cinco forman un grupo cubierto, así que algún bloque los contiene. Si solo cuatro están dentro, el grupo de cinco no existe dentro del universo y la hipótesis falla.

Cuesta ver que la condición es sobre el sorteo, algo que nadie controla. Conecta con Garantías condicionales y con Cobertura condicional frente a incondicional.

### B14-C26 — Cobertura condicional frente a incondicional

Responde a la diferencia entre una cobertura que vale solo bajo una hipótesis y una que vale siempre. Una cobertura incondicional es la de un diseño sobre todo el universo: ningún sorteo posible queda fuera. Una condicional solo vale si el sorteo cumple una condición, como caer dentro del universo reducido. La idea central es que ambas son promesas legítimas, pero con alcances muy distintos.

Un ejemplo breve: el diseño de siete bloques sobre siete números cubre sin condición cualquier sorteo de tres números, porque el universo es todo. En cambio, el diseño de quince números dentro de cuarenta y nueve solo cubre bajo condición. La clase compara costos y alcances.

Cuesta aceptar que la incondicional sale cara y la condicional sale barata por una razón: la segunda deja sin cubrir muchos casos. Conecta con Universo reducido y con Probabilidad de pertenecer a un universo reducido.

### B14-C27 — Probabilidad de pertenecer a un universo reducido

La pregunta es qué tan probable es que se cumpla la condición. Es un problema de B16 aplicado: se cuentan los sorteos con exactamente j números dentro del universo y se divide entre el total. La idea central es que el cálculo usa la distribución hipergeométrica, que cuenta elecciones sin reemplazo.

Un ejemplo breve con cifras comprobadas: elegir seis números entre cuarenta y nueve y tener todos dentro de un universo fijo de quince ocurre con probabilidad 65 entre 181.608, cerca de 0,036 %. Tener al menos cinco dentro es 1.391 entre 181.608, cerca de 0,77 %, es decir, aproximadamente uno de cada 130,6 sorteos.

Cuesta intuir lo pequeña que es esa probabilidad. Conecta con Garantías de aciertos parciales y límites, donde se combina con el diseño, y con Diferencia entre cubrir y acertar.

### B14-C28 — Garantías de aciertos parciales y límites

Responde a qué se garantiza cuando no se acierta todo. Un diseño con t menor que k garantiza al menos t coincidencias bajo su condición, y nada más. La idea central es que hay un compromiso: bajar t abarata mucho el diseño, pero también debilita la promesa.

Un ejemplo breve con quince números y bloques de seis: cubrir grupos de cinco exige al menos quinientos uno bloques; de cuatro, noventa y uno; de tres, veintitrés; de dos, siete, según la cota de conteo. Cada paso hacia abajo reduce el costo a una fracción, pero la promesa pasa de «cinco coincidencias» a «dos».

Cuesta leer «al menos t» como «exactamente t»: en la práctica puede haber más. Conecta con Cota de conteo y con Análisis del costo abstracto de cobertura.

### B14-C29 — Diferencia entre cubrir y acertar

La pregunta es por qué un diseño perfecto no mejora la probabilidad de acertar el sorteo. Acertar es un suceso sobre el azar; cubrir es una propiedad del conjunto de bloques. La idea central es que cada combinación tiene la misma probabilidad de salir, así que el número de combinaciones elegidas multiplica las opciones de forma lineal y no cambia la probabilidad por combinación.

Un ejemplo breve: con trece millones novecientos ochenta y tres mil ochocientas dieciséis combinaciones posibles, jugar quinientas cuarenta y ocho combinaciones da una probabilidad de acertar el premio mayor de 548 entre esa cifra, y lo mismo daría cualquier otra elección de 548. El diseño no mejora ese número.

Cuesta aceptar que la estructura no añade probabilidad. Conecta con Diferencia entre cobertura y predicción, la primera versión de esta idea, y con Reproducción científica sin apuestas reales.

### B14-C30 — Comparación con diseños de cobertura clásicos

Responde a cómo se sitúan estas construcciones respecto de los diseños que la combinatoria ya conoce. Hay diseños en los que cada grupo de tamaño t aparece exactamente una vez; son casos extremos de cobertura sin desperdicio. La idea central es que un diseño de cobertura generaliza esa idea permitiendo repeticiones.

Un ejemplo breve: el diseño de siete bloques de tres sobre siete números cubre cada pareja exactamente una vez. Es un diseño sin desperdicio. Para otros parámetros no existe algo tan ordenado y hay que aceptar repeticiones, lo que explica por qué la cota de conteo puede quedar por debajo del mínimo real, como pasa con nueve números, bloques de cuatro y grupos de tres: conteo, veintiuno; Schönheim, veinticinco.

Cuesta recordar que existir un diseño perfecto es una excepción. Conecta con Modelo de incidencia y con Certificados para ejemplos didácticos pequeños.

### B14-C31 — Certificados para ejemplos didácticos pequeños

La pregunta es qué evidencia basta para afirmar «este diseño cubre» o «no hay diseño con menos bloques». Un certificado es una prueba comprobable: una lista de bloques más un verificador para el primer caso, y una búsqueda exhaustiva documentada para el segundo. La idea central es que la afirmación negativa, «no existe», exige recorrer todas las posibilidades.

Un ejemplo breve: para el diseño de seis números con bloques de cuatro, la lista (1,2,3,4), (1,2,5,6), (3,4,5,6) es el certificado de que tres bloques sirven, y la revisión de las ciento cinco parejas posibles de bloques es el certificado de que dos no alcanzan. Ambos se comprueban en milisegundos.

Cuesta distinguir un certificado de una demostración informal. Conecta con Validación exacta y con Reproducción científica sin apuestas reales.

### B14-C32 — Análisis del costo abstracto de cobertura

Responde a cómo se mide cuánto cuesta cubrir sin hablar de dinero. El costo abstracto es el número de bloques del diseño. La idea central es comparar diseños por ese número, junto con la promesa que ofrecen, para ver la relación entre costo y garantía como una curva y no como un precio.

Un ejemplo breve: en el universo de quince números, la cota de conteo es 501 para t igual a cinco, 91 para cuatro, 23 para tres y 7 para dos. La curva baja rápido, y cada punto trae su garantía. La clase pide dibujar esa curva y razonar sobre ella sin asignar ninguna cifra monetaria.

Cuesta no traducir bloques en euros: el programa no maneja precios ni premios. Conecta con Cota de conteo y con Garantías de aciertos parciales y límites.

### B14-C33 — Resultados incompatibles con las hipótesis

La pregunta es qué hacer cuando lo observado contradice el modelo. Un resultado es incompatible con una hipótesis si, de ser cierta, habría sido imposible o muy improbable. La idea central es que un modelo serio dice de antemano qué lo refutaría, y que aceptar la refutación es parte del método.

Un ejemplo breve: si la hipótesis dice que bajo cierta condición hay al menos cinco coincidencias y se observa un caso que cumple la condición con solo tres, la hipótesis o su aplicación están mal. En cambio, un caso que no cumple la condición y tiene tres no contradice nada. La clase entrena a distinguir ambos casos.

Cuesta no rescatar el modelo con excusas añadidas. Conecta con Garantías condicionales y con Lectura crítica de la reconstrucción de Stömmer.

### B14-C34 — Evidencia histórica primaria y secundaria

Responde a cómo se pesa una fuente. Una fuente primaria es un testimonio o documento de la época y de primera mano; una secundaria interpreta o resume fuentes primarias. La idea central es que ninguna es infalible: la primaria puede ser parcial y la secundaria puede copiar errores.

Un ejemplo breve: una nota periodística que cita a un participante es secundaria; el documento oficial que ese participante firmó es primaria. Si dos notas coinciden pero ambas copian la misma fuente, valen como una sola. La clase enseña a rastrear el origen de una cifra hasta su fuente más cercana.

Cuesta aceptar que la repetición no es confirmación. Conecta con Cronología de Mandel y con Incertidumbre histórica.

### B14-C35 — Revisión de cambios de reglas y causalidad

La pregunta es si un cambio de resultados se debe a un método o a un cambio de reglas. Las reglas de un juego pueden modificarse y con ellas cambia el espacio muestral. La idea central es que una correlación en el tiempo no demuestra causa: hace falta descartar explicaciones alternativas.

Un ejemplo breve: si el número de combinaciones posibles aumenta, la probabilidad de cada premio baja, aunque nada haya cambiado en el método de cobertura. Atribuir cualquier cambio posterior a un método sin revisar las reglas es un error de causalidad. La clase propone una lista de explicaciones rivales.

Cuesta porque la narración cronológica sugiere causa. Conecta con Cronología de Mandel y con Evidencia histórica primaria y secundaria.

### B14-C36 — Reproducción científica sin apuestas reales

Responde a cómo se reproduce un resultado de este tema con integridad y sin riesgo. Reproducir significa que otra persona, con tus datos y tu código, obtiene el mismo resultado. La idea central es que todo se hace con instancias pequeñas, datos ficticios y simulaciones, sin transacciones ni conexión con operadores.

Un ejemplo breve: se fija una semilla aleatoria, se simulan miles de sorteos sintéticos, se cuenta en cuántos se activa la condición y se compara con la probabilidad teórica de 1.391 entre 181.608. Si coinciden dentro del margen esperable, el modelo y el programa se refuerzan mutuamente.

Cuesta documentar bien: versión del programa, semilla, parámetros. Cierra el bloque y reúne casi todo lo anterior.

## Conceptos clave paso a paso

Hay unas pocas ideas que sostienen las veintiséis clases. Si las entiendes bien, cada clase nueva es una variación sobre ellas.

### Universo, bloque y grupo

Empecemos por el vocabulario, que es sencillo. El universo es el conjunto de números disponibles. Un bloque es una combinación concreta de k números tomados de ese universo. Un grupo es un conjunto más pequeño, de t números, que queremos ver contenido en algún bloque.

Una analogía: piensa en un universo de siete amigos y en grupos de tres que se reúnen a cenar. Cada cena es un bloque. Un grupo pequeño, por ejemplo una pareja, queda «cubierto» si en alguna cena coincidieron las dos personas. El objetivo es organizar pocas cenas de modo que cada pareja haya coincidido al menos una vez. La analogía funciona hasta cierto punto: en una cena real importa quién se sienta al lado de quién, y aquí solo importa quién está en el bloque, no el orden.

### Cobertura t

Una colección de bloques cubre con parámetro t si cada grupo de t números está contenido en al menos un bloque. Es una propiedad de todo o nada. Basta un grupo sin cubrir para que la colección no sea un diseño de cobertura con ese t.

El número t manda sobre la dificultad. Cubrir parejas es barato; cubrir grupos de cinco es caro, porque hay muchos más grupos y cada bloque cubre pocos. Más adelante verás con cifras cuánto cambia el costo al subir t de dos a cinco en un mismo universo.

### La cota de conteo

Para saber cuántos bloques hacen falta como mínimo, se cuenta. Hay C(v, t) grupos por cubrir. Un bloque de tamaño k contiene C(k, t) grupos. Si cada bloque cubriera grupos distintos, sin repetir nunca, haría falta dividir un número por el otro. Como en la práctica hay repeticiones, la división da un mínimo, no el valor exacto. Y como no se pueden usar medios bloques, se redondea hacia arriba.

La cota de Schönheim afina esa idea con un redondeo en cada nivel. En el universo de quince números con bloques de seis y grupos de cinco, la cota de conteo da quinientos uno y la de Schönheim da quinientos cuarenta y ocho. Las dos son cotas inferiores, y ninguna es una construcción.

### Matriz de incidencia

Es la forma de convertir un diseño en una tabla. Cada fila es un bloque, cada columna un número, y un uno marca la pertenencia. Con esa tabla, «cubrir una pareja» se vuelve «encontrar una fila con unos en dos columnas dadas». Es una condición que se programa en pocas líneas y que se comprueba sin ambigüedad. La segunda figura de este documento es una matriz de este tipo.

### Garantía condicional

Una garantía condicional dice: si el sorteo cumple A, entonces ocurre B. Es un teorema, y como todo teorema, solo habla de los casos donde sus hipótesis se cumplen. Fuera de ellos no afirma ni niega nada.

Piensa en un paraguas que solo protege si llueve en vertical. Si el viento sopla de lado, no se puede decir que el paraguas «falló»: simplemente no estaba en la situación para la cual se garantizaba la protección. El límite de la analogía es que la lluvia se observa mientras ocurre, y el sorteo se fija después de haber elegido el diseño. Por eso la probabilidad de que se dé la condición es parte esencial del análisis.

### Probabilidad de la condición

Una garantía sin probabilidad de activarse es solo media historia. Si el universo reducido tiene u números, el universo completo tiene N y el sorteo toma n números, la probabilidad de que exactamente j caigan dentro del universo reducido se calcula con combinaciones: se eligen j números entre los u del subconjunto, los n menos j restantes entre los N menos u de afuera, y se divide entre todas las maneras de elegir n entre N. Esa es la distribución hipergeométrica.

No hace falta recordar su nombre. Basta con entender que cuenta casos favorables entre casos posibles, como cualquier probabilidad clásica de B16. Lo que sorprende es el tamaño del resultado: en el ejemplo del bloque, la condición se da en menos del uno por ciento de los sorteos.

### Cubrir no es acertar

Este es el nudo del bloque. Acertar un sorteo es un suceso aleatorio, y cada combinación tiene la misma probabilidad de salir. Cubrir es una propiedad estructural de un conjunto de combinaciones. Elegir quinientas combinaciones con una estructura muy ordenada tiene exactamente la misma probabilidad de contener el resultado que elegir quinientas al azar. La estructura no cambia ese número.

Lo que la estructura sí cambia es la distribución de los aciertos parciales: cómo se reparten las coincidencias entre las combinaciones elegidas. Pero aun eso es un asunto de reparto, no de aumento de la probabilidad total de acertar. Entender esta diferencia es el mejor antídoto contra los «sistemas» que prometen lo contrario.

### Hipótesis, modelo y reconstrucción

Una reconstrucción histórica es un modelo: una descripción simplificada que explica lo que se sabe. Un modelo es útil si hace afirmaciones que pueden fallar. Si el modelo de Stömmer dice que se usó cierto diseño con cierta condición, entonces se pueden calcular cosas: cuántos bloques, qué probabilidad de activación, qué resultados serían imposibles. Si algo de eso choca con los hechos documentados, el modelo se corrige o se descarta.

### Fuentes y grados de confianza

Para cada afirmación histórica conviene preguntarse tres cosas. ¿Quién lo dice? ¿En qué se basa? ¿Hay otra fuente independiente? Una fuente primaria es la más cercana al hecho. Una secundaria lo interpreta. Dos fuentes que repiten la misma noticia no son independientes. El grado de confianza se anota como documentado, plausible o desconocido, y las conclusiones se limitan al grado más bajo de la cadena.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: siete bloques que cubren todas las parejas

Queremos cubrir con bloques de tres todas las parejas de un universo de siete números, del uno al siete. Primero contamos. Hay C(7, 2) igual a veintiuna parejas. Cada bloque de tres contiene C(3, 2) igual a tres parejas. La cota de conteo dice que hacen falta al menos veintiuno entre tres, es decir, siete bloques.

Ahora la construcción. Los bloques son (1,2,4), (2,3,5), (3,4,6), (4,5,7), (1,5,6), (2,6,7) y (1,3,7). Como siete bloques por tres parejas dan veintiuna y la cota era siete, ninguna pareja puede repetirse: cada una aparece exactamente una vez. Es el caso sin desperdicio.

Para demostrar que seis bloques no bastan, se revisan todas las maneras de elegir seis entre las treinta y cinco combinaciones de tres posibles, que son 1.623.160. Ninguna cubre las parejas. La conclusión es que el número de cobertura es siete.

```python
from itertools import combinations
bloques = [(1,2,4),(2,3,5),(3,4,6),(4,5,7),(1,5,6),(2,6,7),(1,3,7)]
parejas = set(combinations(range(1,8), 2))
cubiertas = {p for b in bloques for p in combinations(b, 2)}
print(len(parejas), len(cubiertas), parejas == cubiertas)
```

La salida es 21, 21 y verdadero. Si se cambia cualquier bloque por otro, alguna pareja deja de estar cubierta, y el verificador lo detecta.

### Ejemplo 2: tres bloques, una garantía y la realidad

Tomemos el universo del uno al seis, bloques de cuatro y grupos de dos. La cota de conteo es C(6, 2) entre C(4, 2), es decir, quince entre seis, que redondeado hacia arriba es tres. Una colección de tres bloques que lo logra es (1,2,3,4), (1,2,5,6) y (3,4,5,6). Se comprueba que dos bloques no bastan revisando las ciento cinco parejas posibles de bloques entre los quince de cuatro números.

Ahora la garantía. Si el sorteo toma cuatro números de esos seis, tiene seis parejas y cada una está en algún bloque. Entonces algún bloque comparte al menos dos números con el sorteo. Es la garantía teórica. Si se revisan los quince sorteos posibles, se ve que doce comparten tres números con su mejor bloque y tres comparten cuatro. El mínimo real es tres, más alto que la garantía.

La lección es doble. La garantía es una cota inferior y no el valor típico. Y aun así, no dice nada sobre cuál de los quince sorteos ocurrirá, todos igual de probables.

```python
from itertools import combinations
from collections import Counter
b = [(1,2,3,4),(1,2,5,6),(3,4,5,6)]
c = Counter(max(len(set(s) & set(x)) for x in b) for s in combinations(range(1,7), 4))
print(c)
```

### Ejemplo 3: cuánto cuesta subir la exigencia

Fijemos un universo de quince números y bloques de seis. Para cada t calculamos la cota de conteo, que es C(15, t) entre C(6, t) redondeado hacia arriba. Con t igual a dos, hay 105 parejas y cada bloque cubre 15, así que 105 entre 15 da siete. Con t igual a tres, 455 entre 20 da 22,75, es decir, veintitrés. Con t igual a cuatro, 1.365 entre 15 da 91. Con t igual a cinco, 3.003 entre 6 da 500,5, es decir, 501.

La cota de Schönheim, más fina, da 8, 30, 93 y 548 en los mismos casos. Y con t igual a cinco, una construcción voraz hecha para este bloque, que en cada paso elige el bloque que cubre más grupos aún sin cubrir, produce 726 bloques. El mínimo real está entre 548 y 726, y su valor exacto debe consultarse en un repositorio de tablas de cobertura, cuya consulta en línea no está verificada aquí.

La tabla muestra el mensaje principal: cada grado más de exigencia multiplica el costo por un factor de entre tres y seis. Prometer más sale mucho más caro, y esa curva es el objeto de estudio de la clase de costo abstracto.

```python
from math import comb, ceil
for t in (2, 3, 4, 5):
    print(t, comb(15, t), comb(6, t), ceil(comb(15, t) / comb(6, t)))
```

### Ejemplo 4: la probabilidad de que la garantía se active

Consideremos un sorteo ficticio de seis números elegidos entre cuarenta y nueve, y un universo reducido de quince. El total de sorteos es C(49, 6), que vale 13.983.816. Los sorteos con los seis números dentro del universo son C(15, 6), es decir, 5.005. La probabilidad es 5.005 entre 13.983.816, que simplificada es 65 entre 181.608, cerca de 0,036 %.

Para la garantía de cobertura de grupos de cinco, basta con que al menos cinco de los seis números caigan dentro. Sumamos dos casos. Exactamente cinco dentro: C(15, 5) por C(34, 1), que es 3.003 por 34, o sea 102.102 sorteos. Exactamente seis dentro: 5.005. Total: 107.107 sorteos favorables. La probabilidad es 107.107 entre 13.983.816, que simplificada es 1.391 entre 181.608, cerca de 0,766 %, aproximadamente uno de cada 130,6.

Es decir, incluso con un diseño de cobertura perfecto, la garantía solo se activa en menos de uno de cada cien sorteos. En los demás, el diseño no dice nada. El resultado no es una recomendación de juego: es una medida de lo restrictiva que resulta la condición.

```python
from math import comb
from fractions import Fraction
total = comb(49, 6)
p6 = Fraction(comb(15, 6), total)
p5o6 = Fraction(comb(15, 5) * comb(34, 1) + comb(15, 6), total)
print(p6, float(p6), p5o6, float(p5o6), float(1 / p5o6))
```

### Ejemplo 5: un caso de análisis histórico

Imagina que lees esta afirmación en un artículo: «un equipo ganó el premio mayor gracias a un método de cobertura». No inventaremos datos; trabajemos el método de análisis con una afirmación ficticia.

Paso uno: separar las partes. Hay un hecho, el equipo ganó. Hay una explicación, fue por el método. Paso dos: preguntar por la fuente de cada una. El hecho puede tener un registro oficial; la explicación suele ser una interpretación. Paso tres: buscar una explicación rival. Si el equipo compró todas las combinaciones, ganó por compra exhaustiva y no por cobertura, porque cubrir todo garantiza el premio mayor y no necesita ningún diseño. Paso cuatro: comprobar la coherencia con las cuentas. Si el diseño usado solo cubre grupos de cinco bajo una condición, el premio mayor no se explica con él salvo que se cumpla además el caso favorable.

La conclusión de un buen análisis no es «es verdad» ni «es falso», sino una frase del tipo: «con la información dada no se puede atribuir el resultado al método; haría falta la fuente primaria y el detalle de lo comprado». Esa honestidad es el resultado del ejercicio.

### Ejemplo 6: ¿qué pasa en un sorteo más pequeño?

Para ver la idea en pequeño, supón un sorteo ficticio de cuatro números entre doce, y un universo reducido de nueve. El total de sorteos es C(12, 4), que vale 495. Los que caen enteros en el universo son C(9, 4), 126, es decir, 14 entre 55, cerca del 25,5 %. Los que tienen al menos tres dentro suman 126 más C(9, 3) por 3, o sea 84 por 3, 252, para un total de 378 sorteos, que son 42 entre 55, cerca del 76,4 %.

Aquí la condición es mucho menos restrictiva porque el universo reducido es casi todo el universo. Y el diseño necesario para cubrir grupos de tres dentro de nueve números con bloques de cuatro tiene un mínimo de veinticinco bloques, un número que ya se comprobó con cota y construcción. La comparación con el ejemplo anterior muestra la tensión: cuanto más pequeño el universo reducido, más barato el diseño y más rara la condición.

```python
from math import comb
from fractions import Fraction
total = comb(12, 4)
print(Fraction(comb(9, 4), total), Fraction(comb(9, 4) + comb(9, 3) * 3, total))
```

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten en este tema. Reconocerlos con antelación es la mejor vacuna.

El primero es creer que cubrir es lo mismo que predecir. Un diseño de cobertura describe una propiedad del conjunto de combinaciones elegidas, no del sorteo. Se detecta preguntando: ¿qué dice este diseño sobre un sorteo concreto que aún no se ha hecho? La respuesta honesta es nada.

El segundo es olvidar la condición. Se oye «este diseño garantiza cinco aciertos» sin el «si al menos cinco números caen en el universo reducido». Quitar la condición convierte un teorema en una promesa falsa. Para detectarlo, reescribe toda garantía con la forma «si… entonces…».

El tercero es creer que más bloques significa mayor probabilidad de acertar, más allá de la proporción obvia. Jugar quinientas combinaciones multiplica por quinientos la probabilidad de un solo boleto. No la multiplica por más por estar «bien repartidas».

El cuarto es confundir una cota inferior con una construcción. Que la cota diga quinientos uno no significa que exista un diseño de quinientos uno. Solo dice que con menos es imposible. Entre la cota y lo construido hay un intervalo que se cierra con trabajo, y el valor exacto debe consultarse en tablas fiables.

El quinto es redondear mal en la cota de conteo. Quinientos coma cinco bloques no existen: se redondea hacia arriba, a quinientos uno. Redondear hacia abajo daría una cota falsa.

El sexto es confundir los dos símbolos parecidos. C(15, 6) con dos números cuenta combinaciones y vale 5.005. C(15, 6, 5) con tres números es un mínimo de bloques de un diseño. Son objetos distintos y los valores no se parecen.

El séptimo es validar con una muestra. Comprobar diez grupos al azar y ver que están cubiertos no prueba que lo estén todos. La validación exacta recorre todos. Un solo grupo sin cubrir ya invalida el diseño.

El octavo es generalizar desde una instancia pequeña. El diseño de siete bloques sin desperdicio no implica que exista uno igual de ordenado para ocho o nueve números. Los patrones perfectos son excepcionales.

El noveno es tomar una reconstrucción como un hecho. Una reconstrucción es una hipótesis que explica los datos; pudo haber otras. Se evita preguntando qué datos independientes la apoyan y qué resultado la refutaría.

El décimo es contar dos veces la misma fuente. Si tres artículos repiten la misma cifra y todos la toman de un mismo original, hay una sola fuente y no tres. Conviene rastrear siempre el origen de la cifra.

El undécimo es atribuir causa por simple sucesión en el tiempo. Que un cambio de resultados llegue después de un método no prueba que el método lo causara; puede haber cambiado una regla, el tamaño del universo o la participación. Se revisan las explicaciones rivales una por una.

El duodécimo es mezclar el método de cobertura con la compra exhaustiva. Comprar todas las combinaciones garantiza el acierto total sin ningún diseño y su costo es el número total de combinaciones. Si una historia no distingue ambas cosas, no se puede analizar.

El último malentendido es general: pensar que este bloque enseña a ganar. No lo hace. Enseña a contar, a calcular una probabilidad y a leer con cuidado una historia. Cualquier uso como sistema de juego real queda fuera del propósito del programa.

## Glosario bilingüe

- **Diseño de cobertura / covering design**: colección de bloques tal que cada grupo de tamaño t está contenido en algún bloque.
- **Universo / ground set**: conjunto de números disponibles.
- **Bloque / block**: combinación de k números del universo.
- **Cobertura t / t-covering**: condición de que todos los grupos de t números estén cubiertos.
- **Número de cobertura / covering number**: mínimo de bloques de un diseño de cobertura.
- **Cota inferior / lower bound**: valor por debajo del cual el mínimo no puede estar.
- **Cota de Schönheim / Schönheim bound**: cota inferior que redondea hacia arriba en cada nivel del cálculo.
- **Matriz de incidencia / incidence matrix**: tabla de unos y ceros que marca qué números están en qué bloques.
- **Universo reducido / reduced universe**: subconjunto de números elegido antes del sorteo.
- **Garantía condicional / conditional guarantee**: implicación que solo vale cuando se cumple su hipótesis.
- **Coeficiente binomial / binomial coefficient**: número de maneras de elegir k elementos de n sin orden.
- **Distribución hipergeométrica / hypergeometric distribution**: probabilidades de elegir sin reemplazo de una población con dos tipos.
- **Certificado / certificate**: evidencia comprobable de una afirmación sobre un diseño.
- **Validación exacta / exact verification**: comprobación de todos los grupos, sin muestreo.
- **Compra exhaustiva / exhaustive purchase**: elegir todas las combinaciones posibles.
- **Fuente primaria / primary source**: documento o testimonio de la época y de primera mano.
- **Fuente secundaria / secondary source**: texto que interpreta o resume fuentes primarias.
- **Reconstrucción / reconstruction**: modelo propuesto para explicar un método conocido de forma indirecta.
- **Hipótesis contrastable / falsifiable hypothesis**: afirmación que una observación posible podría refutar.
- **Reproducibilidad / reproducibility**: capacidad de obtener el mismo resultado con los mismos datos y código.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás explicar con tus palabras qué es un diseño de cobertura C(v, k, t), distinguirlo de un coeficiente binomial y calcular su cota de conteo y su cota de Schönheim. Podrás representar un diseño pequeño como matriz de incidencia y escribir un verificador que compruebe, grupo por grupo, si cubre o no.

Podrás enunciar una garantía condicional con su «si… entonces…», calcular la probabilidad de que la condición se cumpla con combinaciones y explicar por qué esa probabilidad es el dato decisivo. Podrás decir, sin titubeos, por qué cubrir no es predecir y por qué la estructura de un conjunto de combinaciones no aumenta la probabilidad de acertar.

Podrás separar la compra exhaustiva del método de cobertura, comparar sus costos abstractos y razonar sobre el compromiso entre costo y garantía a medida que sube t. Podrás leer una reconstrucción histórica con ojo crítico: listar sus supuestos, comprobar sus cuentas y decir qué observación la refutaría.

Por último, podrás clasificar fuentes primarias y secundarias, construir una tabla de afirmaciones con su grado de confianza, reconocer cuándo un cambio de reglas ofrece una explicación rival y diseñar una reproducción con datos ficticios y semilla fija, sin apuestas reales.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con un problema histórico y con la reconstrucción matemática que se propone para él. Antes de seguir, la clase de cobertura y predicción pone el primer límite: lo que se estudia es una propiedad de conjuntos, no un poder sobre el azar.

Después el bloque construye el aparato. El universo reducido explica cómo se abarata la cobertura. Las garantías condicionales precisan qué se promete. La cota de conteo dice cuánto cuesta como mínimo. El modelo de incidencia permite escribir el diseño como una tabla. Las instancias pequeñas dan casos que caben en una hoja, y la validación exacta da el método para comprobarlos. Con la incertidumbre histórica, el núcleo conceptual cierra mirando hacia fuera: ahora toca preguntar qué sabemos de verdad.

La segunda fase usa ese aparato como lupa. La cronología y la separación entre método y compra exhaustiva ordenan los hechos. La lectura crítica revisa la reconstrucción con las herramientas del núcleo. La interpretación de C(15,6,5) pone cifras a un diseño concreto. La inclusión de subconjuntos, la cobertura condicional y la probabilidad de pertenecer al universo reducido reconstruyen la garantía pieza a pieza y la miden. Los aciertos parciales y la diferencia entre cubrir y acertar traducen todo a lo que un lector necesita saber.

Las últimas clases miran hacia el método científico. Los diseños clásicos dan contexto. Los certificados y el costo abstracto formalizan la evidencia y el precio sin cifras monetarias. Los resultados incompatibles enseñan a aceptar una refutación. La evidencia primaria y secundaria y los cambios de reglas aportan la disciplina histórica. La reproducción sin apuestas reales cierra el círculo: lo que no se puede reproducir no se da por establecido.

Si miras el mapa del principio, verás que el bloque va de lo matemático a lo histórico y vuelve a lo matemático con otra mirada. Esa ida y vuelta es deliberada: cada idea aparece primero para entenderla y después para usarla donde la evidencia es incierta.

## Debates abiertos y límites

Esta parte del programa tiene zonas donde no hay una única respuesta, y conviene saberlo para no convertir una opinión en un dogma.

Un primer asunto es histórico. Lo que se sabe de los hechos asociados a este método llega por fuentes de calidad desigual, y hay versiones que se contradicen. Mientras no se consulte la fuente primaria, cualquier fecha, cifra o nombre debe tratarse como no verificado. Un segundo asunto es la reconstrucción: puede haber varias que expliquen los mismos datos, y elegir entre ellas es un juicio que depende de supuestos. Un tercero es el valor exacto de muchos números de cobertura, que en parámetros medianos y grandes solo se conocen entre una cota inferior y una construcción; los repositorios de tablas se actualizan y deben consultarse en su versión vigente.

Hay también un debate de enfoque. ¿Debe un programa de estudio dedicar tiempo a un método asociado a loterías? Este programa defiende que sí, siempre que sirva para enseñar combinatoria, probabilidad y lectura crítica, y no para promover el juego. Es una postura, no una verdad indiscutible.

Cabe un límite que no depende de opiniones. Un sorteo genuinamente aleatorio no se predice con diseños, con inteligencia artificial ni con computación cuántica. Cualquier afirmación de lo contrario carga con la obligación de presentar evidencia independiente y reproducible, y hasta entonces se trata como una hipótesis sin respaldo.

Por último, una advertencia general. Los casos y las cifras de este bloque son ejercicios ficticios de combinatoria. No son consejos de juego, financieros, tributarios ni jurídicos. Las reglas de cada lotería, sus tasas y su regulación dependen de la jurisdicción, de la fecha y del texto vigente, y deben consultarse en su fuente primaria cuando importe.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes clases aunque el título te suene conocido. Las clases de la segunda fase dan por sabidas las del núcleo. Una buena rutina por clase tiene cinco pasos.

Primero, lee la pregunta de la clase y escribe con tus palabras qué crees que responde. Segundo, lee la explicación sin prisa, anotando cada símbolo que no reconozcas. Tercero, resuelve a mano los ejemplos pequeños antes de mirar la solución. Cuarto, comprueba con el código y fíjate en las diferencias con tu cuenta. Quinto, haz la autoevaluación y vuelve a la explicación solo para lo que fallaste.

Reparte el esfuerzo con sentido. Las diez primeras clases piden comprensión y práctica de cálculo. Las dieciséis siguientes piden sobre todo lectura crítica: dedícales tiempo de escritura, porque redactar un análisis te obliga a precisar lo que crees saber. Si una clase se te resiste, no insistas más de una sesión larga: avanza y regresa con la perspectiva que da la siguiente.

Lleva un cuaderno con dos columnas. En la primera, cada afirmación del bloque, ya sea matemática o histórica. En la segunda, de dónde sale: un cálculo tuyo, un teorema, una fuente primaria o una fuente secundaria. Si una afirmación queda con la segunda columna vacía, no la uses en ninguna conclusión.

Usa la técnica de explicarlo en voz alta a alguien que no sabe nada. Si no puedes decir con sencillez por qué cubrir no es predecir, aún falta entender algo. Y practica un poco cada día en lugar de mucho el fin de semana: la combinatoria se afianza con repetición espaciada y con ejemplos variados.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintiséis clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento y justificar cada paso.

Como prueba final, intenta lo siguiente sin mirar. Calcula la cota de conteo de un diseño con parámetros nuevos y redondea bien. Escribe una matriz de incidencia pequeña y comprueba a mano que cubre. Enuncia una garantía condicional y calcula la probabilidad de su condición con combinaciones. Explica en un párrafo por qué un diseño perfecto no mejora la probabilidad de acertar. Y analiza una afirmación histórica ficticia separando hecho, explicación, fuente y explicación rival.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las veintiséis son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Gordon, D. M., y colaboradores, repositorio en línea de tablas de diseños de cobertura (La Jolla Covering Repository): recopilación de cotas y construcciones para números de cobertura. Consulta en línea no verificada de su contenido y versión vigente.
- Schönheim, J., trabajo sobre cotas inferiores de recubrimientos, origen de la cota que lleva su nombre. Consulta en línea no verificada de la edición concreta.
- Feller, W., *An Introduction to Probability Theory and Its Applications*, volumen I: referencia clásica de probabilidad discreta y de muestreo sin reemplazo. Consulta en línea no verificada de la edición.
- Documentación oficial de Python sobre `itertools.combinations`, `math.comb` y el módulo `fractions`: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B13 Cobertura combinatoria](../B13/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B15 Pruebas combinatorias →](../B15/README.md)**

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
