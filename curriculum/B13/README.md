<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 13 — Cobertura combinatoria

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 254 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-254-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B12 Conteo avanzado](../B12/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B14 Condensación combinatoria →](../B14/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 13 — Cobertura combinatoria](../../assets/diagramas/bloques/B13.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Imagina que tienes siete amigos y quieres organizar cenas de tres personas. Pides una sola condición: que cada pareja de amigos coincida en alguna cena. ¿Cuál es el menor número de cenas que necesitas? Esa pregunta, tan doméstica, es el corazón de este bloque. La respuesta existe, es exacta y tiene una estructura preciosa detrás. Con siete amigos bastan siete cenas, y no hay forma de hacerlo con seis.

La cobertura combinatoria estudia problemas de esa familia. Tenemos un conjunto de elementos, que llamaremos puntos. Elegimos subconjuntos de un tamaño fijo, que llamaremos bloques. Y exigimos que todo grupo pequeño de puntos, de un tamaño también fijo, quede dentro de algún bloque. Lo que se busca es el menor número de bloques que lo consiga. A cada una de estas elecciones se le llama diseño de cobertura, y al número mínimo se le escribe con una notación compacta que aprenderás enseguida.

Este bloque no trata de azar en sentido estricto. Tampoco trata de adivinar nada. Trata de un tipo de certeza distinto: la que viene de contar bien y demostrar bien. Cuando afirmamos que unos bloques cubren todos los grupos posibles, no hablamos de probabilidades ni de esperanzas. Afirmamos una propiedad que se puede comprobar, y que se cumple siempre o se incumple. Por eso este bloque pertenece a un programa sobre azar e incertidumbre: sirve para separar con claridad lo que es una garantía de lo que es una probabilidad.

El camino es el siguiente. Primero definimos con cuidado qué es un bloque, qué es cubrir y cómo se escribe el problema. Después aprendemos a acotar la respuesta por debajo, con argumentos de conteo y con la famosa cota de Schönheim. Luego miramos las estructuras que alcanzan esas cotas, los diseños de Steiner y los diseños de bloques incompletos balanceados. Más adelante pasamos a lo práctico: cómo se verifica una cobertura, cómo se busca con un ordenador, cómo se reducen las simetrías, qué es un certificado y qué es un contraejemplo. Cerramos con métricas, costes, resiliencia ante fallos y aplicaciones a pruebas de software y a diseño experimental.

Una advertencia sobre el estado del trabajo, para que no haya malentendidos. El temario de las treinta clases está revisado, pero las clases individuales de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento es la guía que explica el bloque entero con calma. Los números de los ejemplos se han comprobado ejecutando código, y lo que no se pudo comprobar se dice con claridad.

También conviene decir qué no encontrarás aquí. No hay recomendaciones de juego, ni sistemas que prometan ganar, ni consejos financieros. Cuando aparezca una lotería, será como ejemplo de estructura de conjuntos, con una advertencia explícita: ninguna cobertura cambia la probabilidad de un sorteo genuinamente aleatorio. La inteligencia artificial y la computación cuántica tampoco predicen sorteos de ese tipo. Lo único que una cobertura ofrece es una garantía condicional, y entender exactamente qué garantiza y qué no es parte del aprendizaje.

## Por qué está en ese lugar de la ruta

B13 tiene dos prerrequisitos: [B08](../B08/README.md), que trata de grafos, y [B11](../B11/README.md), que trata de conteo básico. Los dos son necesarios por razones distintas, y conviene entender cada una.

Del conteo básico necesitamos el número de combinaciones. Casi todo lo que haremos consiste en contar subconjuntos: cuántos grupos de dos hay entre siete puntos, cuántos grupos de tres caben dentro de un bloque de cuatro, cuántos bloques posibles existen. Si el coeficiente binomial no te resulta familiar, las cotas de este bloque parecerán fórmulas caídas del cielo. Con él, son sencillas: se reducen a dividir el número de cosas que hay que cubrir entre el número de cosas que cubre cada bloque.

De los grafos necesitamos un lenguaje. Un grafo ordinario conecta puntos de dos en dos. Un bloque de cobertura conecta puntos de tres en tres, de cuatro en cuatro o de los que sea. Es, en el fondo, una arista generosa que une a muchos vértices a la vez. Cuando cubrimos todos los pares con bloques, estamos pidiendo algo muy parecido a que un grafo completo se descomponga en piezas. Además, la tabla de incidencia, que dice qué punto está en qué bloque, es la misma idea que la matriz de adyacencia de B08, solo que entre dos tipos de objetos distintos. La dualidad que veremos hacia el final del bloque se entiende mucho mejor si ya has manejado grafos bipartitos.

La justificación del bloque en el currículo dice que es el núcleo de cobertura: enseñar definiciones, cotas, construcciones y certificados en profundidad. Esa frase resume el reparto. Las primeras clases fijan las definiciones. Las siguientes enseñan las cotas. Después vienen las construcciones y, por último, los certificados que permiten comprobar que algo está cubierto sin fiarse de nadie.

Hay otra razón de orden. Los bloques posteriores del programa que hablen de sistemas de boletos, de pruebas combinatorias o de diseño experimental usarán estas ideas sin volver a explicarlas. Y los que hablen de simulación necesitan saber distinguir un resultado probable de un resultado garantizado. Aprender esa distinción aquí, con objetos pequeños que caben en una hoja, es más fácil que aprenderla más tarde con modelos grandes.

Por último, B13 es un buen lugar para practicar una virtud poco frecuente: separar lo que se demuestra de lo que se verifica de lo que se conjetura. En cobertura hay resultados demostrados para todas las instancias, resultados comprobados por ordenador para instancias concretas y valores que nadie conoce todavía. Saber en cuál de las tres situaciones estás es parte esencial del oficio.

## Antes de empezar

Necesitas tres cosas, todas modestas. La primera es saber contar subconjuntos con el coeficiente binomial. La notación es C(n, k), que se lee «n sobre k» y cuenta de cuántas maneras se eligen k elementos entre n sin importar el orden. Por ejemplo, entre siete puntos hay veintiún pares y treinta y cinco ternas. La segunda es manejar la idea de conjunto y de subconjunto: un conjunto es una colección sin orden y sin repeticiones, y un subconjunto es una parte de él. La tercera es perder el miedo a las tablas de unos y ceros, porque las usaremos para anotar qué punto está en qué bloque.

Una nota sobre símbolos. Escribiremos el número mínimo de bloques como C(v, k, t), con tres letras que significan cosas distintas. La letra v es el número total de puntos. La letra k es el tamaño de cada bloque. La letra t es el tamaño de los grupos que queremos cubrir, y se llama fuerza. Aprender a no confundir las tres es el primer reto del bloque, y por eso una clase entera se dedica a la notación. Dejamos aquí una regla mnemotécnica: v de «vértices» o de «variedad», k de «tamaño del bloque», t de «tamaño del grupo a cubrir».

Hay otro símbolo que aparecerá mucho: el techo. Se escribe con corchetes angulares en forma de esquina, pero aquí lo escribiremos como «techo de x», y significa el menor entero que es mayor o igual que x. El techo de 2,3 es 3, y el techo de 3 es 3. Se usa porque el número de bloques tiene que ser entero. Nadie puede organizar dos bloques y medio.

Un comentario sobre el código. Los ejemplos de este bloque usan Python como cuaderno de comprobación. Los fragmentos son cortos y emplean principalmente la función que enumera combinaciones, los conjuntos de Python y, en las clases finales, números enteros usados como máscaras de bits. No hace falta ser programador. Basta con leer la salida y compararla con tu cálculo a mano. Cuando un número se dé por comprobado, lo habremos obtenido con ese tipo de código; cuando no, lo diremos.

Finalmente, un hábito de estudio. Con los diseños de cobertura conviene hacer dibujos. Un plano con siete puntos y siete rectas explica más que una página de definiciones. Dibuja cada ejemplo, tacha lo que va quedando cubierto y lleva la cuenta de lo que falta. Esa costumbre de «tachar lo cubierto» es exactamente el algoritmo codicioso que estudiaremos más adelante, solo que hecho a mano.

## Mapa del bloque

El bloque tiene treinta clases en dos fases. La primera fase, el núcleo conceptual, reúne diez clases que fijan el lenguaje y las primeras ideas: diseños de cobertura, bloques, cobertura de fuerza t, cotas inferiores, cota de Schönheim, diseños balanceados, incidencia, verificación exhaustiva, cobertura condicional y contraejemplos. La segunda fase, profundización y transferencia, reúne veinte clases que afinan la notación, refinan las cotas, presentan las construcciones clásicas, introducen los algoritmos y terminan en las aplicaciones.

El diagrama siguiente muestra las dependencias entre las ideas principales. Una flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  D[Diseños de cobertura] --> B[Bloques y fuerza t]
  B --> N[Notación C v k t]
  B --> CI[Cotas inferiores]
  CI --> SCH[Cota y recurrencia de Schönheim]
  SCH --> ST[Diseños de Steiner]
  ST --> BI[Bloques incompletos balanceados]
  B --> IN[Incidencia]
  IN --> DU[Complementos y dualidad]
  B --> VE[Verificación y contraejemplos]
  VE --> CE[Certificados]
  CE --> BS[Verificación con bitset]
  B --> SC[Reducción a set cover]
  SC --> CO[Construcción codiciosa]
  SC --> EX[Búsqueda exacta]
  EX --> SI[Eliminación de simetrías]
  CO --> PA[Cobertura parcial y métricas]
  SCH --> CS[Cotas superiores constructivas]
  PA --> AP[Aplicaciones y tablas publicadas]
  BS --> AP
```

La primera figura es un mapa de las treinta clases en cinco etapas. Se lee de arriba abajo, y dentro de cada franja de izquierda a derecha. La primera etapa fija las definiciones, las primeras cotas y los diseños balanceados. La segunda afina el lenguaje y la verificación. La tercera presenta las cotas finas y los diseños clásicos. La cuarta pasa a los algoritmos y a los certificados. La quinta cierra con métricas, costes y aplicaciones. Los códigos de cada casilla son los identificadores reales de las clases, y por eso los números no son consecutivos en la primera parte: el programa heredó una numeración de dos en dos que no indica dificultad, solo identidad.

![Mapa de las treinta clases del bloque en cinco etapas](../../assets/diagrams/B13/01-mapa-de-clases.svg)

La segunda figura es el plano de Fano, el ejemplo más pequeño y más hermoso de una cobertura perfecta. Tiene siete puntos, numerados del cero al seis, y siete bloques de tres puntos cada uno. Seis de los bloques se dibujan como rectas y el séptimo como la circunferencia interior. Mira cualquier pareja de puntos: pertenece a un solo bloque. Por eso los siete bloques cubren los veintiún pares sin repetir ninguno. A la derecha del dibujo se resume el cálculo de la cota inferior, que veremos con detalle en las clases de cotas.

![Plano de Fano: siete puntos y siete bloques que cubren cada par exactamente una vez](../../assets/diagrams/B13/02-plano-de-fano.svg)

Conviene aclarar qué muestra el dibujo y qué no. Es un esquema: la circunferencia no es una recta, y el centro no es especial. Lo único que importa es la lista de bloques, que son subconjuntos de puntos. El plano de Fano es un objeto de teoría de conjuntos, no de geometría con regla y compás. Volveremos sobre él una y otra vez, porque cada idea del bloque se puede probar primero en este ejemplo diminuto: la cota, la verificación, la simetría, el complemento y la dualidad.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B13-C01 — Diseños de cobertura](B13-C01.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C03 — Bloques](B13-C03.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C05 — Cobertura t](B13-C05.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C07 — Cotas inferiores](B13-C07.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C09 — Cota de Schönheim](B13-C09.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C11 — Diseños balanceados](B13-C11.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C13 — Incidencia](B13-C13.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C15 — Verificación exhaustiva](B13-C15.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C17 — Cobertura condicional](B13-C17.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C19 — Contraejemplos](B13-C19.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C21 — Notación C(v,k,t) y cuantificadores](B13-C21.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C22 — Diferencia entre packing y covering](B13-C22.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C23 — Cotas de conteo y redondeo](B13-C23.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C24 — Recurrencia de Schönheim y ejemplos](B13-C24.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C25 — Cotas superiores constructivas](B13-C25.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C26 — Diseños de Steiner](B13-C26.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C27 — Diseños de bloques incompletos balanceados](B13-C27.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C28 — Complementos y dualidad de incidencia](B13-C28.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C29 — Cobertura de fuerza variable](B13-C29.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C30 — Reducción a set cover](B13-C30.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C31 — Construcción codiciosa sobre instancias sintéticas](B13-C31.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C32 — Búsqueda exacta para instancias pequeñas](B13-C32.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C33 — Eliminación de simetrías](B13-C33.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C34 — Certificado de cobertura y contraejemplo](B13-C34.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C35 — Verificación bitset](B13-C35.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C36 — Cobertura parcial y métricas](B13-C36.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C37 — Coste de almacenamiento y generación](B13-C37.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C38 — Diseños resilientes a fallos](B13-C38.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C39 — Comparación con tablas de cobertura publicadas](B13-C39.md) | 📝 ficha (por desarrollar) | B08, B11 |
| [B13-C40 — Aplicación a pruebas de software y diseño experimental](B13-C40.md) | 📝 ficha (por desarrollar) | B08, B11 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Todas las fichas siguen el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Describen lo que se estudia, no afirman que la clase ya esté escrita: el estado real de cada clase es el que muestra la tabla anterior.

### B13-C01 — Diseños de cobertura

La pregunta es qué significa, con precisión, que una colección de subconjuntos «cubra» un conjunto de grupos. Un diseño de cobertura tiene tres ingredientes: un conjunto de v puntos, una lista de bloques de k puntos y una exigencia sobre grupos de t puntos. La idea central es que el diseño es correcto si cada grupo de t puntos aparece completo dentro de al menos un bloque.

Un ejemplo breve: con cuatro puntos, los bloques {1,2,3} y {1,2,4} no cubren todos los pares, porque el par {3,4} nunca aparece junto. Con tres bloques bien elegidos sí se consigue. Lo que suele costar es el matiz de «completo»: que dos puntos de un grupo estén en bloques distintos no cuenta. La clase abre la puerta al resto del bloque y conecta de inmediato con Bloques, que fija el vocabulario, y con Cobertura t, que generaliza el tamaño del grupo.

### B13-C03 — Bloques

Esta clase responde a qué es un bloque y qué propiedades tiene. Un bloque es un subconjunto de tamaño fijo. En el caso más sencillo todos los bloques miden lo mismo, pero también se verán familias de bloques con tamaños distintos. La idea central es separar el bloque como objeto de la lista de bloques, que puede tener repeticiones.

Un ejemplo breve: en el plano de Fano el bloque {0,1,3} cubre tres pares, que son {0,1}, {0,3} y {1,3}. Un bloque de tamaño k cubre siempre el coeficiente binomial C(k, t) grupos de fuerza t, y ese número será la moneda con la que se hagan todas las cuentas del bloque. Cuesta un poco distinguir entre bloque repetido y bloque redundante. Se apoya en Diseños de cobertura y prepara el terreno para las cotas de conteo.

### B13-C05 — Cobertura t

La pregunta es cómo cambia el problema cuando se aumenta el tamaño del grupo que hay que cubrir. Cubrir pares es la fuerza dos. Cubrir ternas es la fuerza tres. Y así sucesivamente. La idea central es que subir la fuerza exige muchos más bloques, porque la cantidad de grupos crece muy rápido.

Un ejemplo breve: entre siete puntos hay veintiún pares pero treinta y cinco ternas, y los bloques de tres puntos cubren un solo grupo de fuerza tres cada uno. Se necesitan, por tanto, al menos treinta y cinco bloques para cubrir todas las ternas con bloques de tamaño tres, es decir, todas las ternas posibles como bloques. Lo que más cuesta es no confundir la fuerza con el tamaño del bloque. Se conecta con Notación y con Cotas inferiores, y aclara por qué el caso t igual a dos es el más estudiado.

### B13-C07 — Cotas inferiores

Aquí se responde a una pregunta de sentido común: antes de buscar una cobertura, ¿cuántos bloques necesito como mínimo? Una cota inferior es una garantía de que ninguna cobertura puede tener menos bloques. La idea central es contar: si hay N grupos que cubrir y cada bloque cubre como máximo M, hacen falta al menos N dividido entre M bloques, redondeado hacia arriba.

Un ejemplo breve: para cubrir los treinta y seis pares entre nueve puntos con bloques de cuatro, cada bloque cubre seis pares, así que hacen falta al menos seis bloques. La clase estudia por qué esa cota es débil, porque ignora que los bloques deben solaparse. Cuesta aceptar que una cota correcta pueda no ser alcanzable. Conecta con la cota de Schönheim, que la mejora, y con Contraejemplos, que muestran cuándo un valor no es posible.

### B13-C09 — Cota de Schönheim

La pregunta es cómo mejorar la cota de conteo mirando a cada punto por separado. La idea central es un argumento por puntos: un punto cualquiera debe estar emparejado con todos los demás, y eso obliga a que esté en un número mínimo de bloques. Sumando esa exigencia sobre todos los puntos se obtiene una cota más fina.

Un ejemplo breve: para cubrir pares entre siete puntos con bloques de tres, cada punto debe encontrarse con otros seis, y un bloque le da dos compañeros, de modo que debe aparecer en al menos tres bloques. Con siete puntos que aparecen tres veces cada uno, y bloques de tamaño tres, resultan al menos siete bloques. La dificultad está en redondear en el lugar correcto, dos veces. Se prolonga en Recurrencia de Schönheim y ejemplos, y explica por qué el plano de Fano es óptimo.

### B13-C11 — Diseños balanceados

Esta clase pregunta qué pasa cuando exigimos más que cobertura: que cada grupo aparezca el mismo número de veces. Un diseño balanceado reparte la cobertura de forma pareja, sin que unos grupos queden muy cubiertos y otros apenas. La idea central es que el equilibrio simplifica el análisis y permite fórmulas exactas.

Un ejemplo breve: en el plano de Fano cada par aparece en exactamente un bloque, y cada punto está en exactamente tres bloques. Esa uniformidad es lo que lo hace tan manejable. Lo que suele costar es entender que balancear y cubrir son metas distintas: se puede cubrir sin equilibrio y equilibrar sin cubrir con el mínimo. La clase conecta con Diseños de Steiner y con Diseños de bloques incompletos balanceados, que son sus versiones formales.

### B13-C13 — Incidencia

La pregunta es cómo se representa en una tabla qué punto está en qué bloque. La incidencia es esa relación de pertenencia. La idea central es que una matriz de unos y ceros, con una fila por punto y una columna por bloque, contiene toda la información del diseño y permite razonar con sumas de filas y columnas.

Un ejemplo breve: en la matriz del plano de Fano cada fila tiene tres unos, porque cada punto está en tres bloques, y cada columna tiene tres unos, porque cada bloque tiene tres puntos. Contar de dos maneras el total de unos da la misma cifra, veintiuno, y esa doble cuenta es una herramienta constante. Cuesta ver que la tabla se puede leer por filas o por columnas. Se conecta con Complementos y dualidad, y con los grafos bipartitos de B08.

### B13-C15 — Verificación exhaustiva

Esta clase responde a cómo se comprueba que una lista de bloques realmente cubre. La verificación exhaustiva enumera todos los grupos de fuerza t y comprueba, uno por uno, que alguno de los bloques los contiene. La idea central es que la comprobación es mucho más fácil que la búsqueda: encontrar una cobertura es difícil, pero verificar una dada es un recorrido ordenado.

Un ejemplo breve: para los siete bloques de Fano se enumeran los veintiún pares y se comprueba que cada uno está en algún bloque. Lo que cuesta es hacerlo con criterio, sin olvidar ningún grupo ni contar uno dos veces. La clase prepara los certificados y la verificación con bitset, y se conecta con Cobertura condicional, donde la comprobación se hace sobre un subconjunto de situaciones.

### B13-C17 — Cobertura condicional

La pregunta es qué garantiza una cobertura cuando solo nos interesan ciertos casos. Una cobertura condicional dice: si ocurre cierta situación, entonces algún bloque la contiene. La idea central es la implicación. No se promete nada fuera de la condición.

Un ejemplo breve: con los siete bloques de Fano, si dos de tus siete puntos resultan «elegidos», entonces algún bloque contiene a ambos. Esa frase es cierta siempre. Pero no dice nada sobre si los dos puntos serán elegidos, ni con qué probabilidad. Lo que más cuesta es no convertir una garantía condicional en una promesa de resultado. La clase conecta con Contraejemplos, porque negar la condición muestra el límite, y con las aplicaciones a pruebas de software.

### B13-C19 — Contraejemplos

Aquí se estudia cómo se refuta una afirmación de cobertura. Un contraejemplo es un grupo concreto que ningún bloque contiene. La idea central es que basta uno para demostrar que la cobertura falla, mientras que demostrar que funciona exige revisar todos.

Un ejemplo breve: si a los siete bloques de Fano les quitas uno, aparecen exactamente tres pares sin cubrir, los tres pares del bloque eliminado, y cualquiera de ellos es un contraejemplo. La clase enseña a encontrarlos de forma sistemática y a leerlos como información útil, no como fracaso. Cuesta aceptar que la falta de un contraejemplo hallado a mano no prueba la cobertura. Se apoya en Verificación exhaustiva y desemboca en Certificado de cobertura y contraejemplo.

### B13-C21 — Notación C(v,k,t) y cuantificadores

La pregunta es cómo se escribe, sin ambigüedad, la frase «para todo grupo de t puntos existe un bloque que lo contiene». La notación C(v, k, t) es el número mínimo de bloques, y los cuantificadores son los símbolos lógicos «para todo» y «existe». La idea central es que el orden de los cuantificadores cambia el significado.

Un ejemplo breve: «para todo par existe un bloque que lo contiene» es la cobertura. «Existe un bloque que contiene a todo par» sería una frase falsa, porque ningún bloque de tres puntos contiene los veintiún pares. Cuesta mucho el intercambio de cuantificadores, que es un error muy común. La clase fija el lenguaje que usarán las demás y se conecta con Diferencia entre packing y covering.

### B13-C22 — Diferencia entre packing y covering

Esta clase pregunta qué pasa si invertimos la exigencia. En una cobertura, cada grupo debe aparecer al menos una vez. En un empaquetamiento, o packing, cada grupo debe aparecer como máximo una vez. La idea central es que uno minimiza bloques con una condición de «al menos» y el otro maximiza bloques con una condición de «a lo sumo».

Un ejemplo breve: con seis puntos y bloques de tres, un empaquetamiento de pares admite como mucho cuatro bloques sin repetir pares, comprobado por búsqueda exhaustiva. En cambio, cubrir los pares necesita seis. Cuando coinciden, el diseño es perfecto, como en Fano. Lo que cuesta es recordar cuál es cuál. La clase se conecta con Cotas superiores y con Diseños de Steiner, que son a la vez cobertura y empaquetamiento.

### B13-C23 — Cotas de conteo y redondeo

La pregunta es cómo se redondea correctamente al contar. Las cotas de conteo producen fracciones, y el número de bloques es entero. La idea central es que el redondeo hacia arriba es obligatorio en las cotas inferiores, y que se puede aplicar en varias etapas para afinar el resultado.

Un ejemplo breve: nueve puntos, bloques de tres, cubrir pares. Cada punto necesita ocho compañeros y cada bloque le da dos, así que aparece en cuatro bloques. Hacen falta nueve por cuatro, dividido entre tres, que da doce bloques. Cuesta decidir cuándo conviene redondear antes y cuándo después. La clase es un taller práctico de las cotas de las clases anteriores y prepara la recurrencia.

### B13-C24 — Recurrencia de Schönheim y ejemplos

Esta clase generaliza la cota de Schönheim a cualquier fuerza. Se define L(v, k, t) como el techo de v dividido entre k, multiplicado por L(v−1, k−1, t−1), y se empieza por L(v, k, 0) igual a uno. La idea central es que fijar un punto reduce el problema a uno más pequeño: los bloques que contienen al punto, sin el punto, cubren los grupos de fuerza t−1 de los demás.

Un ejemplo breve: para v igual a ocho, k igual a cuatro y t igual a tres, la recurrencia da el techo de ocho cuartos por L(7, 3, 2), que es siete, y resulta catorce. Cuesta desplegar la recurrencia sin perder un redondeo. Se conecta con Cotas superiores constructivas, porque una cota inferior solo es útil cuando se compara con una construcción.

### B13-C25 — Cotas superiores constructivas

La pregunta es cómo demostrar que cierto número de bloques es suficiente. Una cota superior se obtiene construyendo una cobertura explícita. La idea central es que construir es la otra mitad de determinar C(v, k, t): la cota inferior dice que no se puede con menos, y la construcción dice que con tantos sí se puede.

Un ejemplo breve: los catorce planos del espacio afín de tres dimensiones sobre dos elementos cubren todas las ternas entre ocho puntos con bloques de cuatro, y catorce coincide con la cota de Schönheim, así que C(8, 4, 3) vale catorce. Lo difícil es que, en la mayoría de los casos, cota inferior y construcción no coinciden. Se conecta con Diseños de Steiner y con Construcción codiciosa.

### B13-C26 — Diseños de Steiner

Esta clase pregunta cuándo una cobertura es tan buena que cada grupo queda cubierto exactamente una vez. Un diseño de Steiner de parámetros S(t, k, v) es una colección de bloques de tamaño k en v puntos tal que cada grupo de t puntos está en exactamente un bloque. La idea central es que son, a la vez, cobertura y empaquetamiento perfectos.

Un ejemplo breve: el plano de Fano es un S(2, 3, 7) y el conjunto de planos del espacio de ocho puntos es un S(3, 4, 8). Cuesta comprender que no existen para todos los parámetros; hay condiciones de divisibilidad. Se conecta con Diseños de bloques incompletos balanceados, que relajan la exactitud, y con Cobertura de fuerza variable.

### B13-C27 — Diseños de bloques incompletos balanceados

La pregunta es qué ocurre si en vez de «exactamente una vez» pedimos «exactamente λ veces». Un diseño de bloques incompletos balanceado, que se abrevia BIBD, tiene v puntos, bloques de tamaño k, y cada par de puntos aparece en λ bloques. La idea central es que cinco números v, b, r, k y λ están ligados por dos igualdades de conteo.

Un ejemplo breve: con v igual a nueve, k igual a tres y λ igual a uno hay doce bloques y cada punto está en cuatro; las igualdades se comprueban porque cuatro por dos es ocho, que es uno por ocho, y doce por tres es nueve por cuatro. Cuesta ver de dónde salen esas igualdades. Se conecta con Incidencia y con la historia de su uso en diseño experimental.

### B13-C28 — Complementos y dualidad de incidencia

Esta clase muestra dos maneras de transformar un diseño en otro. El complemento sustituye cada bloque por los puntos que no están en él. La dualidad intercambia el papel de puntos y bloques en la tabla de incidencia. La idea central es que una propiedad de un diseño se traduce en otra propiedad de su transformado.

Un ejemplo breve: los complementos de los siete bloques del plano de Fano son siete bloques de cuatro puntos en los que cada par aparece exactamente dos veces. Eso da un diseño nuevo sin construir nada. Lo que cuesta es seguir la pista de los parámetros. Se conecta con Incidencia y con Diseños resilientes a fallos, porque ese diseño de cobertura doble tolera la pérdida de un bloque.

### B13-C29 — Cobertura de fuerza variable

La pregunta es qué hacer cuando no todos los grupos importan igual. Una cobertura de fuerza variable exige fuerza alta para ciertos subconjuntos de puntos y fuerza baja para el resto. La idea central es que se invierte más bloques donde el riesgo o el interés son mayores.

Un ejemplo breve: si entre diez factores de un sistema, tres son críticos, se puede pedir cobertura de ternas entre esos tres y de pares entre los demás, en lugar de pares para todo, o ternas para todo, que sería carísimo. Cuesta definir con claridad qué subconjuntos reciben qué fuerza. La clase conecta con Cobertura parcial y con Aplicación a pruebas de software.

### B13-C30 — Reducción a set cover

Esta clase muestra que buscar una cobertura es un caso de un problema clásico: el recubrimiento de conjuntos, o set cover. Dado un universo de elementos y una colección de subconjuntos, se pide la menor colección que cubra todo el universo. La idea central es traducir: el universo son los grupos de t puntos, y cada bloque candidato es el subconjunto de grupos que contiene.

Un ejemplo breve: para pares entre seis puntos con bloques de tres, el universo tiene quince elementos y hay veinte bloques candidatos, cada uno cubriendo tres elementos. Cuesta aceptar que, aunque el problema general es difícil en sentido computacional, las instancias pequeñas se resuelven bien. La clase abre el bloque algorítmico y alimenta tanto Construcción codiciosa como Búsqueda exacta.

### B13-C31 — Construcción codiciosa sobre instancias sintéticas

La pregunta es cómo obtener rápido una cobertura aceptable sin garantizar que sea mínima. El algoritmo codicioso elige en cada paso el bloque que cubre más grupos aún no cubiertos, y repite hasta terminar. La idea central es que ofrece resultados razonables con poco esfuerzo, y que nunca debe confundirse con un óptimo.

Un ejemplo breve: para v igual a seis, k igual a tres y t igual a dos, nuestro programa codicioso obtiene siete bloques, mientras que el óptimo es seis. Cuesta admitir que el resultado depende del orden de desempate. Los datos son sintéticos, sin información real. La clase se conecta con Búsqueda exacta, que sirve de punto de comparación.

### B13-C32 — Búsqueda exacta para instancias pequeñas

Esta clase responde a cómo se prueba que no existe una cobertura con menos bloques. La búsqueda exacta recorre el espacio de posibilidades con retroceso: elige un grupo sin cubrir, prueba cada bloque que lo contiene y descarta ramas que ya no pueden llegar a la cantidad objetivo. La idea central es que la poda, es decir, abandonar ramas inútiles, hace posible lo que parecía imposible.

Un ejemplo breve: nuestro código probó que con nueve puntos, bloques de cuatro y pares, siete bloques no alcanzan, tras visitar 26.694.004 nodos de búsqueda, y encontró una solución con ocho. Cuesta anticipar cuánto tarda una búsqueda. La clase se conecta con Eliminación de simetrías, que reduce el trabajo, y con Certificado de cobertura.

### B13-C33 — Eliminación de simetrías

La pregunta es cómo evitar repetir trabajo cuando muchas soluciones son la misma con puntos renombrados. Una simetría es un cambio de nombres de los puntos que deja intacto el problema. La idea central es explorar solo un representante por cada familia de soluciones equivalentes.

Un ejemplo breve: el plano de Fano admite 168 cambios de nombre que lo dejan igual, y como hay 5.040 maneras de reordenar siete puntos, existen 30 versiones distintas del mismo plano sobre los mismos siete nombres, comprobado por código. Cuesta distinguir lo que es una simetría de lo que es solo una coincidencia. Se conecta con Búsqueda exacta y con Comparación con tablas publicadas, donde importa saber cuándo dos soluciones son esencialmente la misma.

### B13-C34 — Certificado de cobertura y contraejemplo

Esta clase pregunta qué documento permite a otra persona creer una afirmación sin repetir toda la búsqueda. Un certificado de cobertura es la lista de bloques junto con una comprobación que cualquiera puede ejecutar. Un certificado de imposibilidad es una prueba de que no existe cobertura con cierto número de bloques. La idea central es que la verificación debe ser mucho más barata que el descubrimiento.

Un ejemplo breve: la lista de siete bloques del plano de Fano es un certificado completo de C(7, 3, 2) menor o igual que siete, y la cota de Schönheim certifica que no puede ser menor. Cuesta redactar el certificado de modo que sea comprobable por terceros. Se conecta con Verificación bitset y con Contraejemplos.

### B13-C35 — Verificación bitset

La pregunta es cómo comprobar coberturas grandes con rapidez. Un bitset representa un conjunto de grupos como un número entero cuyos bits son unos o ceros. La idea central es que unir conjuntos equivale a la operación lógica «o» sobre enteros, que es muy rápida.

Un ejemplo breve: los veintiún pares de siete puntos se numeran del cero al veinte, cada bloque produce una máscara con tres bits encendidos, y la unión de las siete máscaras debe ser 2.097.151, que es dos elevado a veintiuno menos uno. Cuesta pasar de la idea de conjunto a la de máscara. Se conecta con Certificados y con Coste de almacenamiento y generación.

### B13-C36 — Cobertura parcial y métricas

Esta clase pregunta qué hacer cuando no se puede cubrir todo. La cobertura parcial mide qué fracción de los grupos queda cubierta. La idea central es definir métricas honestas: porcentaje de grupos cubiertos, grupos sin cubrir, multiplicidad media y exceso respecto al mínimo.

Un ejemplo breve: con cinco de los siete bloques de Fano se cubren quince de los veintiún pares, que es el 71,43 por ciento, y cada bloque añadido suma tres pares nuevos. Cuesta interpretar un porcentaje alto: cubrir el 99 por ciento no es lo mismo que cubrir todo. Se conecta con Construcción codiciosa y con Aplicación a pruebas de software.

### B13-C37 — Coste de almacenamiento y generación

La pregunta es cuánto cuesta, en memoria y en tiempo, producir y guardar una cobertura. La idea central es que el número de grupos crece muy rápido con v y con t, de modo que el coste de listar el universo puede superar al de construir los bloques.

Un ejemplo breve: entre 49 puntos hay 18.424 ternas, que caben en unos 2.304 bytes si cada una ocupa un bit, y hay 13.983.816 bloques candidatos de tamaño seis. La clase compara representaciones y estrategias de generación. Cuesta resistir la tentación de enumerarlo todo. Se conecta con Verificación bitset y con Comparación con tablas publicadas.

### B13-C38 — Diseños resilientes a fallos

Esta clase pregunta qué sucede si algunos bloques fallan o se pierden. Un diseño resiliente cubre cada grupo al menos dos veces, o más, de modo que la pérdida de un bloque no deja huecos. La idea central es pagar con bloques extra una garantía de robustez.

Un ejemplo breve: las siete cenas de Fano, si una se cancela, dejan tres parejas sin cenar juntas. En cambio, los siete complementos, con cuatro personas cada uno, cubren cada pareja dos veces, y cancelar una cena no deja a nadie sin cubrir. Cuesta calcular cuánto cuesta ese seguro. Se conecta con Complementos y dualidad y con Diseños de bloques incompletos balanceados.

### B13-C39 — Comparación con tablas de cobertura publicadas

La pregunta es cómo comparar un resultado propio con los mejores conocidos. Existen tablas públicas de coberturas que recogen los menores tamaños conocidos y, cuando se sabe, las cotas inferiores. La idea central es leer esas tablas con cuidado: un valor puede ser óptimo demostrado o simplemente la mejor construcción conocida hasta la fecha.

Un ejemplo breve: si tu algoritmo codicioso obtiene diecinueve bloques y la tabla indica un valor menor, la diferencia mide lo que perdiste por usar un método rápido. Los valores concretos de las tablas deben consultarse en la fuente primaria y no se reproducen aquí. Cuesta distinguir entre óptimo y mejor conocido. Se conecta con Eliminación de simetrías y con Búsqueda exacta.

### B13-C40 — Aplicación a pruebas de software y diseño experimental

La última clase pregunta para qué sirve todo esto fuera de las matemáticas. En pruebas de software, cada configuración se elige entre varios parámetros, y se busca que cada combinación de pocos parámetros aparezca en alguna prueba. En diseño experimental, los diseños balanceados organizan ensayos con pocos recursos. La idea central es que ejecutar todas las combinaciones es inviable, y cubrir las de pocos factores suele bastar para hallar muchos fallos.

Un ejemplo breve: con tres parámetros que toman dos valores cada uno hay ocho configuraciones, pero cuatro bien elegidas ya muestran todas las parejas de valores. Cuesta recordar que esas tablas, llamadas matrices de cobertura, son un objeto emparentado pero distinto de los diseños de cobertura. La clase cierra el bloque y conecta con casi todas las anteriores.

## Conceptos clave paso a paso

Unas pocas ideas atraviesan las treinta clases. Si las dominas, cada clase nueva será una variación sobre ellas.

### Cubrir es una condición de «para todo» y «existe»

Una cobertura afirma dos cosas encadenadas. Primero, para cada grupo de t puntos que se elija. Después, existe algún bloque que lo contiene. El orden importa. Si lo cambiaras, dirías algo muy distinto: que existe un bloque que contiene a todos los grupos a la vez, lo cual casi nunca es cierto.

Piensa en una biblioteca con varios carritos de libros. «Para cada libro existe un carrito que lo lleva» es una frase razonable. «Existe un carrito que lleva todos los libros» es otra cosa, mucho más fuerte. La analogía tiene un límite: en una biblioteca un libro va en un solo carrito, pero en una cobertura un grupo puede estar en varios bloques a la vez, y eso se llama multiplicidad.

### Contar de dos maneras

Casi todas las cotas del bloque nacen de contar el mismo conjunto de dos formas distintas. Se cuenta, por ejemplo, el total de incidencias entre puntos y bloques sumando por filas y sumando por columnas. Como ambas sumas dan el mismo número, se obtiene una igualdad o una desigualdad útil.

Es el mismo truco que usas cuando cuentas las sillas de un salón: por filas o por columnas, siempre el mismo total. Lo importante es elegir qué contar. Si cuentas pares cubiertos, obtienes la cota de conteo. Si cuentas bloques por punto, obtienes la cota de Schönheim. El límite de la idea es que contar bien no garantiza que el valor se pueda alcanzar: solo prohíbe valores menores.

### Cota inferior y construcción: las dos mitades

Para conocer el valor exacto de C(v, k, t) hacen falta dos cosas. Una cota inferior, que prohíbe tener menos bloques. Y una construcción, que demuestra que con cierto número sí se puede. Cuando ambas coinciden, el valor está resuelto. Cuando no coinciden, queda un intervalo de incertidumbre, y una parte importante de la investigación consiste en estrecharlo.

Piensa en medir la altura de una puerta con dos cuerdas: una te dice que mide al menos tanto y otra que mide como mucho tanto. Si las dos marcas coinciden, ya sabes la altura. Si no, solo sabes entre qué valores está. Esa es la situación real para muchos parámetros de cobertura, y reconocerlo es parte de la honestidad científica del bloque.

### El techo y el redondeo

Las cotas dan fracciones, y los bloques son enteros. Por eso se redondea hacia arriba. Pero hay una sutileza: se puede redondear en cada paso de la recurrencia, y eso da cotas más fuertes que redondear solo al final. Este es el origen de la diferencia entre la cota de conteo simple y la de Schönheim.

Veamos la intuición. Si un punto necesita aparecer 2,5 veces, en realidad aparecerá tres, porque no hay medio bloque. Con esa corrección aplicada a cada punto, la suma total sube. Esa es la ganancia de redondear pronto. El límite está en que esta ganancia no siempre basta: en el caso de nueve puntos, bloques de cuatro y pares, la cota de Schönheim da siete y el valor real es ocho.

### Perfecto, óptimo y mejor conocido

Hay tres adjetivos que no deben mezclarse. Un diseño es perfecto cuando cada grupo queda cubierto exactamente una vez. Es óptimo cuando no existe otro con menos bloques. Y es el mejor conocido cuando nadie ha encontrado uno más pequeño, sin que se haya demostrado que no exista. Todo diseño perfecto es óptimo en cobertura, pero la inversa es falsa.

Un ejemplo claro es el de seis puntos con bloques de tres y pares: el óptimo son seis bloques, y no es perfecto, porque tres pares quedan cubiertos dos veces. Por eso en las tablas publicadas hay que leer con atención si un valor es una cota demostrada o una construcción.

### Garantía frente a probabilidad

Esta es la idea más importante para el programa entero. Una cobertura garantiza una propiedad lógica: si un grupo de t puntos está elegido, entonces algún bloque lo contiene. No dice nada sobre la probabilidad de que ese grupo se elija. En un sorteo genuinamente aleatorio, cada resultado tiene su probabilidad, y colocar los bloques de una u otra forma no la altera.

La analogía del paraguas ayuda. Llevar paraguas garantiza que, si llueve, no te mojarás. No hace que llueva más ni menos. Y el límite de la analogía es que el paraguas tiene un coste, y la cobertura también: cuantos más bloques, más coste. Decidir si compensa es una pregunta de decisión, no de combinatoria.

### Verificar es barato y buscar es caro

Comprobar que una lista de bloques cubre se hace en un recorrido por los grupos. Encontrar la lista más corta es, en general, muy difícil. Esa asimetría es la razón de los certificados: puedes entregar una cobertura a un tercero y él la verifica en poco tiempo, aunque a ti te costara muchísimo hallarla.

La asimetría se parece a la de un sudoku: rellenarlo puede ser largo, pero comprobar que está bien rellenado es rápido. El límite es que, para coberturas, probar que no existe una más corta puede ser tan difícil como buscarla, y los certificados de imposibilidad son mucho más pesados que los de existencia.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara el resultado al final. Para mantener un lenguaje común, el plano de Fano que usaremos tiene los siete puntos 0, 1, 2, 3, 4, 5 y 6, y los bloques {0,1,3}, {1,2,4}, {0,2,5}, {0,4,6}, {1,5,6}, {2,3,6} y {3,4,5}.

### Ejemplo 1: el plano de Fano cubre todos los pares

Queremos comprobar que los siete bloques cubren los veintiún pares de siete puntos. Primero contamos los pares: entre siete puntos hay siete por seis entre dos, es decir, veintiuno. Cada bloque de tres puntos contiene tres pares. Siete bloques dan siete por tres, que son veintiuno. Si algún par se repitiera, otro faltaría, así que basta comprobar que no hay repeticiones.

Tomemos el bloque {0,1,3}. Sus pares son {0,1}, {0,3} y {1,3}. El bloque {1,2,4} aporta {1,2}, {1,4} y {2,4}. Ninguno de esos pares se repite con los anteriores. Continuando así con los siete bloques, se obtienen veintiún pares distintos. El código lo confirma: la cuenta de pares distintos es 21 y cada par aparece exactamente una vez.

```python
from itertools import combinations
from collections import Counter
b = [(0,1,3),(1,2,4),(0,2,5),(0,4,6),(1,5,6),(2,3,6),(3,4,5)]
c = Counter(p for x in b for p in combinations(sorted(x), 2))
print(len(c), set(c.values()))   # 21 {1}
```

La salida «21 {1}» significa que hay veintiún pares distintos y que todos aparecen una sola vez. Es un diseño perfecto. Obsérvese además que cada punto está en tres bloques: el punto 0 aparece en {0,1,3}, {0,2,5} y {0,4,6}.

### Ejemplo 2: la cota de Schönheim para siete puntos y para ocho

Calculamos la cota inferior de C(7, 3, 2). Un punto cualquiera debe encontrarse con otros seis. Cada bloque donde aparezca le da dos compañeros, porque el bloque tiene tres puntos y uno es él mismo. Hacen falta al menos seis dividido entre dos, es decir, tres bloques por punto. Con siete puntos, la suma de apariciones es siete por tres, que son veintiuno. Cada bloque contiene tres puntos, así que el número de bloques es al menos veintiuno entre tres, que son siete. La cota es siete, y el plano de Fano la alcanza. Por tanto, C(7, 3, 2) vale exactamente siete.

Ahora C(8, 4, 3). Se fija un punto. Los bloques que lo contienen, sin el punto, son bloques de tamaño tres que deben cubrir todos los pares entre los otros siete puntos. Eso es exactamente C(7, 3, 2), que ya sabemos que vale siete. Así que cada punto está en al menos siete bloques. Con ocho puntos hay ocho por siete, que son 56 incidencias, y cada bloque tiene cuatro puntos: 56 entre 4 da 14. La cota de Schönheim es catorce.

¿Se alcanza? Sí. Los puntos son los números del cero al siete, que se escriben con tres cifras binarias. Los catorce bloques son los conjuntos de puntos que cumplen una ecuación lineal: para cada una de las siete combinaciones no nulas de las tres cifras y cada uno de los dos valores posibles de su paridad, se toman los cuatro puntos que cumplen esa paridad. El código comprueba que son catorce bloques distintos de tamaño cuatro y que cada una de las 56 ternas aparece exactamente una vez.

```python
from itertools import combinations
from math import comb
planes = {frozenset(x for x in range(8) if bin(a & x).count("1") % 2 == c)
          for a in range(1, 8) for c in (0, 1)}
cnt = {}
for p in planes:
    for s in combinations(sorted(p), 3):
        cnt[s] = cnt.get(s, 0) + 1
print(len(planes), len(cnt), comb(8, 3), set(cnt.values()))  # 14 56 56 {1}
```

La salida confirma catorce bloques, cincuenta y seis ternas cubiertas, igual al total de ternas, y todas con multiplicidad uno. Es un diseño de Steiner S(3, 4, 8), y C(8, 4, 3) vale exactamente catorce.

### Ejemplo 3: cuando la cota no se alcanza

Estudiamos C(9, 4, 2): nueve puntos, bloques de cuatro, cubrir pares. Hay treinta y seis pares y cada bloque cubre seis. La cota de conteo da 36 entre 6, que es seis. La de Schönheim es mejor: cada punto debe encontrarse con ocho, y cada bloque le da tres compañeros, así que aparece en al menos el techo de ocho tercios, que es tres bloques. Nueve puntos por tres apariciones son 27 y, entre cuatro puntos por bloque, resulta el techo de 6,75, que es siete.

La cota dice siete. Pero el valor real es otro. Nuestro programa de búsqueda exacta recorrió 26.694.004 nodos de búsqueda con límite de siete bloques y no encontró ninguna solución. Con límite de ocho, sí encontró una: {0,1,2,3}, {0,4,5,6}, {0,1,7,8}, {1,2,4,5}, {1,2,6,7}, {2,3,4,8}, {3,4,5,7} y {3,5,6,8}. Comprobamos a mano un par al azar, el {6,8}: aparece en el último bloque. Y el {7,8}, en el tercero. Concluimos que, para estos parámetros y según nuestra búsqueda, C(9, 4, 2) vale ocho, un bloque más que la cota. Como el resultado se apoya en el código, un lector escéptico debería revisarlo o compararlo con tablas publicadas, que es justo lo que enseña la clase de comparación.

### Ejemplo 4: el algoritmo codicioso frente al óptimo

El procedimiento codicioso elige siempre el bloque que cubre más grupos aún sin cubrir. Lo probamos con desempate por orden lexicográfico, es decir, el primero que aparece en la lista ordenada. Estos son los tamaños obtenidos por nuestro código para varias instancias, junto con la cota de Schönheim:

| Parámetros (v, k, t) | Codicioso | Cota de Schönheim |
|---|---|---|
| (6, 3, 2) | 7 | 6 |
| (7, 3, 2) | 7 | 7 |
| (8, 4, 3) | 14 | 14 |
| (9, 4, 2) | 8 | 7 |
| (9, 3, 2) | 14 | 12 |
| (10, 4, 3) | 38 | 30 |
| (10, 5, 3) | 19 | 14 |

La tabla enseña tres cosas. En algunos casos, como (7, 3, 2) y (8, 4, 3), el algoritmo codicioso encuentra el óptimo. En otros, como (6, 3, 2), pierde un bloque: el óptimo exacto es seis y el codicioso da siete. Y en otros, como (10, 4, 3), la diferencia con la cota es grande, treinta y ocho frente a treinta, aunque la cota de treinta, según la literatura, se alcanza con un diseño de Steiner S(3, 4, 10) que aquí no construimos. Conclusión práctica: el codicioso es una herramienta rápida y útil, no un juez del óptimo.

### Ejemplo 5: empaquetar frente a cubrir, y cobertura parcial

Con seis puntos y bloques de tres, buscamos el mayor número de bloques sin repetir ningún par. Cada punto debe aparecer con compañeros distintos: tiene cinco posibles compañeros y cada bloque usa dos, así que aparece en dos bloques como máximo. Con seis puntos por dos apariciones y tres puntos por bloque salen cuatro bloques. La búsqueda exhaustiva confirma que cuatro es el máximo posible. En cambio, cubrir los mismos pares exige seis bloques. La diferencia entre cuatro y seis resume la distancia entre empaquetar y cubrir cuando no existe un diseño perfecto.

Para la cobertura parcial, tomamos los bloques de Fano en el orden dado y vamos sumando. Con un bloque se cubren 3 pares, el 14,29 por ciento. Con dos, 6 pares, el 28,57. Con tres, 9, el 42,86. Con cuatro, 12, el 57,14. Con cinco, 15, el 71,43. Con seis, 18, el 85,71. Con siete, 21, el 100. Cada bloque aporta tres pares nuevos porque ninguno se solapa. Es una situación excepcional, propia de un diseño perfecto. En un diseño cualquiera, los bloques finales aportan menos.

### Ejemplo 6: verificación con bitset y diseño tolerante a un fallo

Numeramos los pares de siete puntos del 0 al 20 y representamos cada bloque con un entero de 21 bits en el que valen uno las posiciones de sus tres pares. La unión de los siete enteros, con la operación lógica «o», debe dar 21 unos, que equivale a 2.097.151. El código lo comprueba y confirma además que cada máscara tiene exactamente tres bits encendidos.

```python
from itertools import combinations
b = [(0,1,3),(1,2,4),(0,2,5),(0,4,6),(1,5,6),(2,3,6),(3,4,5)]
pairs = list(combinations(range(7), 2))
idx = {p: i for i, p in enumerate(pairs)}
masks = [sum(1 << idx[p] for p in combinations(x, 2)) for x in b]
total = 0
for m in masks:
    total |= m
print(total == (1 << 21) - 1, [bin(m).count("1") for m in masks])
```

La salida es «True» seguida de siete treses. Si descartas la máscara de un bloque, la unión pierde exactamente los tres bits de sus pares, así que cada bloque es imprescindible: el diseño es frágil. Para remediarlo, pasamos a los complementos. Cada complemento tiene cuatro puntos, por ejemplo {0,1,3} se convierte en {2,4,5,6}. Los siete complementos cubren los veintiún pares y cada par aparece dos veces, porque siete bloques de seis pares dan 42 incidencias, que dividido entre 21 da dos. Si falla un bloque, cada par que cubría sigue presente en otro. El precio es real: pasamos de bloques de tres a bloques de cuatro, y no todo se mantiene. Comprobamos que estos complementos solo cubren 28 de las 35 ternas, de modo que no sirven como cobertura de ternas.

### Ejemplo 7: pruebas de software con tres parámetros

Un sistema tiene tres parámetros con dos valores cada uno, que codificamos con ceros y unos. Probar todas las configuraciones exige ocho pruebas. Queremos que cada pareja de parámetros muestre las cuatro combinaciones de valores. Cuatro pruebas bastan: 000, 011, 101 y 110. Comprobamos las tres parejas de columnas: en la primera y la segunda columna aparecen 00, 01, 10 y 11; en la primera y la tercera aparecen 00, 01, 10 y 11; y lo mismo en la segunda y la tercera. El código lo confirma.

Esto reduce las pruebas a la mitad, pero hay que saber qué garantiza: que cualquier fallo causado por la combinación de dos parámetros se manifestará en alguna prueba. No garantiza nada sobre fallos que requieran tres parámetros a la vez. Esa cautela, que se enuncia con la fuerza t igual a dos, es la lección central de la última clase. Los datos son sintéticos y no hay sistema real implicado.

## Errores frecuentes y malentendidos

**Confundir v, k y t.** Es el error más común al empezar. La letra v es el total de puntos, la k es el tamaño del bloque y la t es el tamaño del grupo que se debe cubrir. Quien las intercambia calcula con números correctos para un problema que no es el suyo. Remedio: escribe siempre los tres valores con su nombre antes de empezar.

**Creer que cubrir es lo mismo que repartir.** En un reparto cada elemento va a una sola parte. En una cobertura, un grupo puede estar en varios bloques, y está permitido. Lo que no se permite es dejar un grupo fuera. Si un diseño tiene cada grupo exactamente una vez, es un caso especial y perfecto, no la norma.

**Tomar la cota inferior por el valor exacto.** Una cota dice que no se puede con menos. No dice que se pueda con tantos. El caso de nueve puntos con bloques de cuatro es el ejemplo clásico: la cota de Schönheim da siete y el valor, según nuestra búsqueda exacta, es ocho. Cada vez que veas una cota, pregúntate si hay una construcción que la alcance.

**Olvidar el techo.** Las cotas dan fracciones y los bloques son enteros. Un cociente de 6,75 obliga a siete. Quien redondea hacia abajo, o no redondea, publica una cota falsa, porque pretende que con seis bloques basta.

**Redondear solo al final.** Es un error de eficacia, no de corrección. La cota resultante es válida, pero más débil que la de Schönheim. Redondear en cada nivel de la recurrencia aprovecha que los bloques por punto son un número entero.

**Intercambiar los cuantificadores.** «Para cada grupo existe un bloque» es muy distinto de «existe un bloque para cada grupo» si se interpreta como un único bloque para todos. En lenguaje corriente es fácil mezclarlos. En una definición matemática, el orden decide el significado.

**Pensar que una cobertura aumenta las probabilidades de un sorteo.** Es un error serio. Una cobertura no modifica la probabilidad de ningún resultado. Cada combinación de un sorteo genuinamente aleatorio tiene la probabilidad que tiene, y repartir los números en bloques diferentes no la cambia. Lo único que la cobertura garantiza es una propiedad condicional: si el resultado contiene cierto número de tus elementos, algún bloque contiene ese grupo. Nada más. Además, ni la inteligencia artificial ni la computación cuántica predicen sorteos de este tipo.

**Confundir un algoritmo codicioso con un óptimo.** El codicioso es rápido y a menudo bueno, pero en el ejemplo de seis puntos pierde un bloque. Un tamaño obtenido con un heurístico solo prueba que una cobertura de ese tamaño existe, nunca que no exista una menor.

**Contar un grupo cubierto solo porque sus puntos aparecen.** Que los puntos de un par estén en bloques distintos no cubre el par. Los puntos deben aparecer juntos, en el mismo bloque. Es el error más típico al hacer verificaciones a mano.

**Dar por probado lo que solo se encontró por búsqueda.** Un resultado de búsqueda exacta depende de que el código sea correcto. Por eso se recomienda comparar con tablas publicadas y, cuando sea posible, contrastar con una segunda implementación. El proyecto exige además revisión humana independiente antes de declarar algo completo.

**Creer que los diseños perfectos existen siempre.** Los diseños de Steiner requieren condiciones de divisibilidad que muchas veces no se cumplen. Por ejemplo, un diseño S(2, 3, v) necesita ciertas condiciones sobre v, y para otros valores no hay ninguno. Cuando no existe, se usa la mejor cobertura posible, que no es perfecta.

**Olvidar que las matrices de cobertura de pruebas son otro objeto.** Se parecen mucho a los diseños de cobertura y comparten ideas, pero tienen columnas que son parámetros con varios valores, no subconjuntos de un conjunto. Importar cotas de un contexto a otro sin comprobar las hipótesis lleva a conclusiones falsas.

## Glosario bilingüe

- **Cobertura / covering design**: colección de bloques tal que todo grupo de t puntos está contenido en algún bloque.
- **Empaquetamiento / packing design**: colección de bloques tal que todo grupo de t puntos está contenido en como máximo un bloque.
- **Punto / point**: elemento del conjunto de base, del que hay v.
- **Bloque / block**: subconjunto de k puntos de la colección.
- **Fuerza / strength**: tamaño t de los grupos que se exige cubrir.
- **Incidencia / incidence**: relación de pertenencia entre un punto y un bloque.
- **Matriz de incidencia / incidence matrix**: tabla de unos y ceros con una fila por punto y una columna por bloque.
- **Cota inferior / lower bound**: valor por debajo del cual no puede estar el número de bloques.
- **Cota superior / upper bound**: valor que se alcanza mediante una construcción explícita.
- **Cota de Schönheim / Schönheim bound**: cota inferior obtenida por la recurrencia de techos.
- **Diseño de Steiner / Steiner system**: diseño en que cada grupo de t puntos aparece en exactamente un bloque.
- **Diseño de bloques incompletos balanceado / balanced incomplete block design (BIBD)**: diseño en que cada par de puntos aparece en el mismo número de bloques.
- **Multiplicidad / multiplicity**: número de bloques que contienen un grupo dado.
- **Complemento / complement**: bloque formado por los puntos que no están en el original.
- **Dual / dual design**: diseño que se obtiene intercambiando puntos y bloques.
- **Recubrimiento de conjuntos / set cover**: problema de hallar la menor colección de subconjuntos que cubra un universo.
- **Algoritmo codicioso / greedy algorithm**: método que toma en cada paso la mejor opción local.
- **Retroceso / backtracking**: búsqueda que prueba opciones y deshace las que fallan.
- **Poda / pruning**: descarte de ramas de búsqueda que no pueden mejorar.
- **Simetría / symmetry**: cambio de nombres de los puntos que deja el problema igual.
- **Certificado / certificate**: dato que permite comprobar una afirmación sin repetir la búsqueda.
- **Contraejemplo / counterexample**: grupo concreto que ningún bloque contiene.
- **Bitset / bitset**: entero o vector de bits que representa un conjunto.
- **Cobertura parcial / partial coverage**: fracción de grupos cubierta cuando no se cubre todo.
- **Matriz de cobertura / covering array**: tabla de pruebas en que cada combinación de t columnas muestra todas las combinaciones de valores.
- **Techo / ceiling**: menor entero mayor o igual que un número dado.
- **Fano / Fano plane**: diseño de siete puntos y siete bloques de tres puntos, S(2, 3, 7).

## Al terminar podrás

- Explicar con tus palabras qué significa que unos bloques cubran todos los grupos de t puntos.
- Escribir C(v, k, t) sin confundir sus tres letras y leerla en voz alta.
- Calcular el número de grupos de fuerza t y el número que cubre cada bloque con coeficientes binomiales.
- Obtener la cota de conteo y la cota de Schönheim, aplicando el techo en el lugar correcto.
- Decir cuándo una cota es solo una cota y cuándo se alcanza, con ejemplos de ambos casos.
- Reconocer un diseño de Steiner y un diseño de bloques incompletos balanceado, y comprobar sus igualdades de parámetros.
- Construir la tabla de incidencia de un diseño, obtener su complemento y leer su dual.
- Reducir una cobertura a un problema de recubrimiento de conjuntos y escribir un algoritmo codicioso sencillo.
- Describir una búsqueda exacta con retroceso y explicar por qué la poda y la eliminación de simetrías la hacen viable.
- Redactar un certificado de cobertura y un contraejemplo de modo que otra persona pueda comprobarlos.
- Verificar una cobertura con máscaras de bits y estimar el coste de almacenarla.
- Medir una cobertura parcial con métricas claras y decidir si es aceptable para un propósito dado.
- Distinguir una garantía condicional de una probabilidad, y explicar por qué una cobertura no mejora las probabilidades de un sorteo aleatorio.
- Aplicar la idea a un caso pequeño de pruebas de software o de diseño experimental, indicando qué fallos cubre y cuáles no.

## El hilo entre las clases

El bloque cuenta una sola historia en tres actos. En el primero aprendemos a nombrar. Las primeras clases definen diseños, bloques y fuerza, y la clase de notación fija el lenguaje de cuantificadores. Sin ese acto, todo lo demás es ruido: no se puede discutir un valor de C(v, k, t) si no se sabe qué es cada letra.

En el segundo acto aprendemos a acotar y a construir. Las cotas de conteo y de Schönheim dicen qué es imposible. Las construcciones, desde los diseños de Steiner hasta los bloques incompletos balanceados, dicen qué es posible. Cada vez que una cota y una construcción se encuentran, el problema queda resuelto. Cada vez que se separan, hay un intervalo de duda, y las clases de comparación con tablas publicadas enseñan a leerlo.

En el tercer acto aprendemos a calcular y a comprobar. La reducción a recubrimiento de conjuntos conecta con algoritmos conocidos. El codicioso da soluciones rápidas, la búsqueda exacta da certezas en lo pequeño, la eliminación de simetrías hace manejable lo mediano y los bitsets aceleran las verificaciones. Los certificados cierran el círculo: permiten a un tercero creer sin repetir el trabajo.

Hay hilos transversales. La incidencia reaparece en las cotas, en los complementos, en la dualidad y en la verificación con máscaras. La idea de contar de dos maneras aparece en la cota de conteo, en la de Schönheim y en las igualdades de los diseños balanceados. La distinción entre garantía y probabilidad atraviesa la cobertura condicional, la cobertura parcial y las aplicaciones. Y la distinción entre óptimo, perfecto y mejor conocido recorre las tablas y las construcciones.

El bloque se apoya en los dos anteriores de los que depende: del conteo de B11 toma los coeficientes binomiales y las dobles cuentas, y de los grafos de B08 toma el lenguaje de vértices, aristas y grafos bipartitos. Y deja preparadas las bases para los bloques que traten sistemas de boletos, pruebas combinatorias y diseño experimental, donde la cobertura se usa como herramienta ya conocida.

## Debates abiertos y límites

Lo primero que debe decirse es que muchos valores de C(v, k, t) se desconocen. Para parámetros pequeños hay resultados exactos, obtenidos con teoría o con búsquedas por ordenador. Para parámetros mayores, solo se conoce un intervalo entre una cota inferior y la mejor construcción hallada. Cerrar esos intervalos es investigación abierta, y no hay una receta general. Las tablas públicas se actualizan con el tiempo, y por eso cualquier valor concreto debe consultarse en su fuente primaria.

Un segundo límite es computacional. Buscar la cobertura mínima es, en general, un problema difícil, y los métodos exactos escalan mal. Por eso se usan heurísticos, que dan buenas soluciones sin pruebas de optimalidad. Hay resultados clásicos sobre la dificultad del recubrimiento de conjuntos y sobre garantías de aproximación de los algoritmos codiciosos. Las cifras exactas de esas garantías deben consultarse en la literatura, y aquí no se enuncian.

Un tercer debate es el de la utilidad real en pruebas de software. Hay estudios que sostienen que muchos fallos dependen de pocos parámetros, lo que justifica cubrir pares o ternas. Otros recuerdan que ciertos fallos exigen combinaciones más largas y que ninguna estrategia de cobertura sustituye al juicio de quien prueba. Este bloque no zanja esa discusión: da las herramientas para formular la pregunta con precisión y para medir qué se cubre y qué no. Si un estudio concreto afirma un porcentaje de fallos, debe verificarse en la fuente primaria.

Un cuarto límite es el de las aplicaciones a sorteos. Las coberturas sobre conjuntos de números se presentan a veces en la cultura popular como sistemas con ventaja. Desde el punto de vista matemático, una cobertura es una garantía condicional y no cambia la probabilidad de ningún resultado de un sorteo genuinamente aleatorio. Conviene además no confundir la frecuencia con la que un grupo aparece cubierto con la probabilidad de que ese grupo salga elegido. Este programa es de estudio e investigación: no ofrece recomendaciones de juego, y la normativa de cada jurisdicción debe consultarse en su texto vigente.

Un quinto asunto es la fragilidad de la verificación por código. Un programa de búsqueda puede tener errores, y un resultado de imposibilidad depende de que la poda sea correcta. Por eso el programa insiste en dos prácticas. La primera es contrastar con una segunda implementación y con tablas publicadas. La segunda es no declarar completo nada que no haya pasado una revisión humana independiente. Los resultados de este documento que provienen de búsquedas por ordenador están rotulados como tales.

Por último, hay una pregunta abierta de enseñanza. ¿Conviene presentar primero los diseños perfectos, por su belleza, o las coberturas generales, por su utilidad? Este bloque elige empezar por lo general y reservar la belleza de Fano y de Steiner para el momento en que las cotas la expliquen. Es una decisión pedagógica discutible, y no hay consenso sobre cuál es mejor.

## Cómo estudiar el bloque

Conviene seguir la secuencia de estudio y no el orden de los identificadores, porque la numeración heredada avanza de dos en dos en la primera parte. Dedica una sesión a cada grupo de tres o cuatro clases. Con treinta clases, un ritmo razonable es de seis a ocho sesiones, con tiempo extra para las clases algorítmicas.

En cada clase, empieza por la pregunta. Escríbela con tus palabras antes de leer nada. Después intenta resolver a mano un caso diminuto: siete puntos, bloques de tres, pares. Si no logras el caso pequeño, no pases al grande. Es mucho más fácil aprender con un ejemplo que cabe en una hoja que con uno que requiere un ordenador.

Dibuja siempre. Para cada diseño que encuentres, dibuja el plano o la tabla de incidencia, y tacha cada grupo a medida que lo cubres. Es el algoritmo codicioso hecho a mano, y te dará la intuición de por qué el orden importa y por qué los últimos bloques cuestan más que los primeros.

Escribe las cotas con papel y lápiz antes de programarlas. Una cota que no sabes deducir a mano es una cota que no entiendes. Usa el código para comprobar, no para descubrir. Cuando el código y tu cálculo no coincidan, no asumas que el código tiene razón: busca el error, que muchas veces está en un redondeo o en una confusión de v, k y t.

Alterna dos modos de estudio. En el modo de lectura, consulta el documento y las clases. En el modo de producción, cierra todo y reconstruye de memoria una cota, una verificación o un ejemplo. El segundo modo es incómodo y es el que enseña. Si no recuerdas algo, ábrelo, léelo de nuevo y vuelve a intentarlo al día siguiente.

Usa la autoevaluación del bloque como diagnóstico y no como examen. Responde a mano, sin mirar, y solo después lee la respuesta. Las respuestas que fallas te señalan las clases que conviene repasar. Si algo no te cuadra, anota la duda y busca un caso más pequeño en que la duda se vea: casi siempre existe.

Por último, cuida el vocabulario. Haz tu propia lista de términos con su traducción, y revisa de vez en cuando que usas bien las palabras que confunden: cubrir y empaquetar, óptimo y perfecto, cota y valor, garantía y probabilidad. Quien usa bien el vocabulario ya ha entendido la mitad del bloque.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las treinta clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los siete ejemplos guiados de este documento y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Comprueba que siete bloques de tres puntos cubren los pares de siete puntos y dibuja el plano de Fano. Calcula la cota de Schönheim de C(7, 3, 2) y de C(8, 4, 3) paso a paso. Explica por qué la cota de siete para C(9, 4, 2) no se alcanza, o al menos qué evidencia hay de ello y de qué depende. Describe en palabras un algoritmo codicioso y da un caso en que no halla el óptimo. Escribe un certificado de cobertura y un contraejemplo. Y explica con claridad por qué una cobertura no modifica la probabilidad de un sorteo aleatorio. Si lo logras con calma y con comprobación, estás listo para el siguiente bloque.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las treinta clases de B13 son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Gordon, D. M., Kuperberg, G. y Patashnik, O., «New constructions for covering designs», *Journal of Combinatorial Designs*, 1995: artículo sobre construcciones y tablas de coberturas. Consulta en línea no verificada de los detalles de edición.
- Gordon, D. M., repositorio en línea de coberturas combinatorias (La Jolla Covering Repository): colección pública de coberturas y cotas conocidas. Consulta en línea no verificada del estado actual de las tablas.
- Colbourn, C. J. y Dinitz, J. H. (eds.), *Handbook of Combinatorial Designs*: obra de referencia sobre diseños, Steiner, bloques incompletos y coberturas. Consulta en línea no verificada de la edición vigente.
- Stinson, D. R., *Combinatorial Designs: Constructions and Analysis*, Springer: texto de introducción a los diseños combinatorios. Consulta en línea no verificada de la edición.
- Karp, R. M., «Reducibility among combinatorial problems», 1972: trabajo clásico que incluye el recubrimiento de conjuntos entre los problemas difíciles. Consulta en línea no verificada.
- Chvátal, V., «A greedy heuristic for the set-covering problem», *Mathematics of Operations Research*, 1979: análisis clásico del algoritmo codicioso. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B12 Conteo avanzado](../B12/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B14 Condensación combinatoria →](../B14/README.md)**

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
