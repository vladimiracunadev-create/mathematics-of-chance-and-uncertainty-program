<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 81 — Descubrimiento algorítmico

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 138 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-138-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B80 Agentes de investigación](../B80/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B82 Razonamiento matemático →](../B82/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 81 — Descubrimiento algorítmico](../../assets/diagramas/bloques/B81.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Un algoritmo es una receta precisa para resolver un problema. Durante siglos las recetas nuevas las inventaban personas, con papel, lápiz y mucha paciencia. Este bloque estudia una idea más reciente: dejar que una máquina busque recetas por nosotros. La máquina propone candidatos, los prueba, se queda con los mejores y repite. Eso es, en pocas palabras, el descubrimiento algorítmico.

La idea suena a ciencia ficción, pero tiene una base muy concreta. Cuando un problema tiene una forma clara de decir «esto funciona» y «esto no», una búsqueda automática puede explorar muchas más posibilidades de las que una persona revisaría en toda su vida. Hay casos publicados en los que sistemas de este tipo encontraron formas de multiplicar matrices con menos multiplicaciones, o fragmentos de código más rápidos que los conocidos. Este bloque cuenta qué hay detrás de esos casos, sin exagerarlos y sin despreciarlos.

La palabra clave es «búsqueda». Imagina un laberinto enorme cuyas salidas son algoritmos buenos. Nadie puede recorrerlo entero. Los métodos del bloque son formas de caminar por él con cierta inteligencia: copiar y variar lo que ya funciona, medir cada paso con un examen automático y descartar sin lástima lo que falla. Los nombres técnicos que verás son búsqueda de programas, algoritmos genéticos, optimización evolutiva, mutación, fitness y búsqueda asistida por un modelo de lenguaje.

La segunda palabra clave es «evidencia». Que una máquina afirme haber encontrado algo no basta. Hay que preguntar: ¿se probó con casos suficientes?, ¿se comparó con un buen algoritmo clásico?, ¿cuánto costó encontrarlo?, ¿lo puede repetir alguien más?, ¿qué pasa con los casos raros? La justificación del bloque lo resume en una frase: la IA puede descubrir algoritmos, pero cada resultado exige prueba, benchmark y contraejemplos. Un benchmark es una colección de problemas de prueba con una medida fija. Un contraejemplo es un caso concreto que demuestra que una afirmación general es falsa.

El tono del bloque es el de un laboratorio honesto. Distinguimos con cuidado cuatro cosas que en las noticias suelen mezclarse. La teoría es lo que se puede demostrar. La simulación es lo que se observa en un programa de ordenador. El resultado experimental es lo que se midió en condiciones declaradas. La afirmación comercial es lo que alguien dice para vender o impresionar. Aprender a separarlas es la habilidad más útil que te llevarás.

También conviene dejar claro lo que este bloque no es. No es un curso de apuestas ni promete predecir sorteos. Un sorteo genuinamente aleatorio no se puede adivinar con ninguna técnica, sea una red neuronal, una búsqueda evolutiva o una máquina cuántica. Lo que sí se puede hacer es descubrir mejores métodos de cálculo, y eso es muy distinto. Tampoco hablamos de computación cuántica como si fuera una herramienta mágica: cuando se menciona, es para recordar que hay que distinguir teoría de experimento y comparar siempre con una línea base clásica.

Este documento es una guía de estudio. Explica con calma qué se aprende en cada clase, cómo se conectan entre sí y cómo saber que lo has entendido. Hay ejemplos con números reales, comprobados ejecutando código. Y hay una advertencia sobre el estado del proyecto: el temario de las veintisiete clases está revisado, pero las clases de este bloque son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

## Por qué está en ese lugar de la ruta

El bloque 81 llega tarde en la ruta, y es a propósito. Para entender un descubrimiento algorítmico hace falta saber cuatro cosas que se estudian antes. Por eso tiene cuatro prerrequisitos de bloque.

El primero es [B10 Complejidad discreta](../B10/README.md). Allí aprendes a medir cuánto cuesta un algoritmo cuando el problema crece. Sin esa idea, la frase «este método es más rápido» no significa nada concreto. Con ella sabes preguntar «¿más rápido en qué sentido, y para qué tamaños?». Cuando veamos la multiplicación de matrices, el número de multiplicaciones que hace un método será la medida de coste, y la complejidad discreta te dirá por qué esa medida importa.

El segundo es [B32 Optimización discreta](../B32/README.md). Buscar un algoritmo es un problema de optimización: hay un espacio enorme de candidatos, una función que los puntúa y un objetivo que queremos maximizar o minimizar. Allí conociste ideas como espacio de búsqueda, mínimo local y compromiso entre exploración y explotación. Este bloque las aplica a un espacio especial, donde cada punto no es un número sino un programa.

El tercero es [B76 Aprendizaje automático](../B76/README.md). Varios sistemas del bloque usan redes neuronales o modelos de lenguaje como generadores de propuestas. Necesitas saber, al menos a grandes rasgos, qué es entrenar un modelo, qué es sobreajustar y por qué un modelo puede sonar seguro y estar equivocado. Esa desconfianza sana es la que aplicaremos a las propuestas de la máquina.

El cuarto es [B108 Cálculo científico y reproducibilidad numérica](../B108/README.md), que en el orden de la ruta funciona como una base transversal de rigor. Enseña que un resultado numérico solo vale si se puede repetir, que el redondeo de los ordenadores puede engañar y que hay que fijar semillas, versiones y entornos. Todo eso será imprescindible cuando preguntemos si un descubrimiento se puede reproducir.

Hay otra razón de lugar. Este bloque está rodeado de temas de inteligencia artificial y razonamiento automático. Justo antes, en B80, se estudian agentes de investigación, y justo después, en B82, el razonamiento matemático con máquinas. Entre ambos, el descubrimiento algorítmico es el caso más limpio para practicar la verificación: se puede ejecutar el resultado y comprobarlo. En otras áreas, comprobar es mucho más difícil. Aquí tenemos un laboratorio en el que la pregunta «¿funciona de verdad?» tiene respuesta medible.

## Antes de empezar

No hace falta ser experto en inteligencia artificial. Sí conviene traer tres cosas.

La primera es lectura básica de programas. Los ejemplos de código son cortos y están en Python. No tienes que escribirlos desde cero; basta con entender qué hace cada línea y comparar el resultado con el tuyo. Si ya sabes leer un bucle, una función y una lista, estás listo.

La segunda es una idea intuitiva de probabilidad, la que se usa a lo largo de todo el programa. Las búsquedas evolutivas usan azar de manera deliberada: una mutación elige al azar qué cambiar. Un experimento serio con azar no se hace una sola vez, sino muchas veces con semillas distintas, y se resume con medias y rangos. Una semilla es el número que inicia un generador de números pseudoaleatorios; con la misma semilla, el programa repite exactamente la misma secuencia.

La tercera es un hábito mental: sospechar de los números sin contexto. Cuando alguien diga «el método mejoró un veinte por ciento», pregunta respecto de qué, medido cómo y en cuántos problemas. Ese reflejo vale más que cualquier fórmula.

Hay también una advertencia de honestidad sobre los casos publicados. Cuando el texto menciona sistemas concretos, como AlphaTensor o AlphaEvolve, describe de forma general y cauta lo que dicen sus autores. Las cifras exactas, las fechas y los detalles de cada resultado deben verificarse en la fuente primaria, es decir, en el artículo o informe original. Las referencias del final están marcadas como consulta en línea no verificada precisamente porque no se han podido comprobar en esta redacción. Los ejemplos numéricos con los que sí trabajaremos son pequeños, propios y calculados aquí mismo, de modo que cualquiera puede repetirlos.

Una nota sobre notación. Los números decimales llevan coma en el texto y punto en el código. Cada símbolo se explica la primera vez que aparece, y el glosario bilingüe te da el término en inglés, necesario para leer los artículos originales.

## Mapa del bloque

El bloque tiene veintisiete clases en dos fases. La primera fase, el núcleo conceptual, reúne diez clases: AlphaTensor, AlphaEvolve, búsqueda de programas, algoritmos genéticos, optimización evolutiva, mutaciones, fitness, baselines, costos y reproducibilidad. La segunda fase, profundización y transferencia, tiene diecisiete clases que repiten esos temas desde ángulos más exigentes: representación de algoritmos, evaluación automática, recombinación, optimización multiobjetivo, pruebas de propiedades, contraejemplos, corrección frente a rapidez, comparación con algoritmos clásicos, costos de escalamiento, sesgo de selección de benchmarks, reproducción independiente y límites de los descubrimientos empíricos.

El siguiente diagrama muestra cómo se apoyan unas ideas en otras. Las flechas significan «ayuda a entender a».

```mermaid
flowchart TD
  PP[Búsqueda de programas] --> REP[Representación de algoritmos]
  REP --> GA[Algoritmos genéticos]
  GA --> MUT[Mutación y recombinación]
  GA --> EVO[Optimización evolutiva]
  PP --> FIT[Fitness y evaluación automática]
  FIT --> MO[Optimización multiobjetivo]
  MUT --> LLM[Búsqueda asistida por LLM]
  FIT --> PROP[Pruebas de propiedades]
  PROP --> CEX[Contraejemplos automáticos]
  CEX --> COR[Corrección frente a rapidez]
  MO --> COR
  COR --> BASE[Comparación con baselines clásicos]
  BASE --> COST[Costos y escalamiento]
  BASE --> BIAS[Sesgo de selección de benchmarks]
  COST --> REPRO[Reproducción independiente]
  BIAS --> REPRO
  REPRO --> LIM[Límites de los descubrimientos empíricos]
  LLM --> AE[AlphaEvolve y evaluación de código]
  EVO --> AT[AlphaTensor y evidencia publicada]
  AT --> BASE
  AE --> BASE
```

La primera figura es el bucle de descubrimiento, el corazón del bloque. Tiene cuatro cajas en ciclo: una población de candidatos, una variación que los modifica, una evaluación automática que los puntúa y una selección que conserva a los mejores. Debajo, separada en rojo, hay una banda de controles que no dependen del propio buscador: pruebas ocultas, contraejemplos, comparación con una línea base clásica y reproducción independiente. La idea importante es que el ciclo de arriba puede dar resultados espectaculares, pero solo la banda de abajo permite creerlos.

![Bucle de descubrimiento: población, variación, evaluación y selección, con controles externos](../../assets/diagrams/B81/01-bucle-de-descubrimiento.svg)

La segunda figura es un frente de Pareto. Muestra seis candidatos ficticios a los que se mide en dos ejes a la vez: cuántas pruebas superan y cuánto tardan. Tres de ellos, marcados en verde, forman el frente: ninguno es mejor que otro en los dos ejes a la vez. Los otros tres, en rojo, están dominados, porque existe un candidato que supera a cada uno en corrección, en tiempo o en ambos. Es la imagen de la corrección frente a la rapidez, un tema que atraviesa toda la segunda fase.

![Frente de Pareto: seis candidatos ficticios medidos en corrección y tiempo](../../assets/diagrams/B81/02-frente-de-pareto.svg)

Dos observaciones sobre el mapa. Primero, en la numeración de las clases las del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19) y las de profundización de uno en uno (C21 a C37). Es un detalle heredado del programa; lo que manda es el orden de estudio de la tabla. Segundo, el mapa no es una jerarquía de dificultad. Las clases de la segunda fase no son «más difíciles» sino «más finas»: preguntan por los casos raros, los costos y la honestidad de la evidencia.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B81-C01 — AlphaTensor](B81-C01.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C03 — AlphaEvolve](B81-C03.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C05 — Búsqueda de programas](B81-C05.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C07 — Algoritmos genéticos](B81-C07.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C09 — Optimización evolutiva](B81-C09.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C11 — Mutaciones](B81-C11.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C13 — Fitness](B81-C13.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C15 — Baselines](B81-C15.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C17 — Costos](B81-C17.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C19 — Reproducibilidad](B81-C19.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C21 — Búsqueda de programas y espacio de hipótesis](B81-C21.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C22 — Representación de algoritmos](B81-C22.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C23 — Evaluación automática y fitness](B81-C23.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C24 — Algoritmos evolutivos](B81-C24.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C25 — Mutación y recombinación](B81-C25.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C26 — Optimización multiobjetivo](B81-C26.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C27 — AlphaTensor y evidencia publicada](B81-C27.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C28 — AlphaEvolve y evaluación de código](B81-C28.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C29 — Búsqueda asistida por LLM](B81-C29.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C30 — Pruebas de propiedades](B81-C30.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C31 — Contraejemplos automáticos](B81-C31.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C32 — Corrección frente a rapidez](B81-C32.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C33 — Comparación con algoritmos clásicos](B81-C33.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C34 — Costos de búsqueda y escalamiento](B81-C34.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C35 — Sesgo de selección de benchmarks](B81-C35.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C36 — Reproducción independiente de resultados](B81-C36.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
| [B81-C37 — Límites de descubrimientos empíricos](B81-C37.md) | 📝 ficha (por desarrollar) | B10, B32, B76, B108 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción responde a una pregunta, da la idea central, pone un ejemplo breve, avisa de lo que suele costar y señala con qué otras clases se conecta. Una advertencia de estado: en este bloque las veintisiete clases son fichas por desarrollar. El temario está revisado, pero el desarrollo completo de cada clase está pendiente, y lo que se lee a continuación describe qué se estudiará, no una clase ya escrita.

### B81-C01 — AlphaTensor

La pregunta de esta clase es cómo se puede convertir el hallazgo de un algoritmo en un juego que una máquina aprende a jugar. AlphaTensor es el nombre de un sistema publicado por DeepMind que trató la multiplicación de matrices como un juego de un solo jugador: cada jugada descompone un poco más cierto objeto matemático, llamado tensor, y el objetivo es terminar con la menor cantidad de pasos posible. Cada paso corresponde a una multiplicación.

La idea central es que descubrir un algoritmo y ganar un juego pueden ser la misma cosa si las reglas están bien definidas. El ejemplo de referencia es el de Strassen: en 1969 se mostró que dos matrices de dos por dos se multiplican con siete multiplicaciones en lugar de ocho. La clase usa ese caso, que podrás comprobar con código, para entender qué significa «mejorar» en este terreno.

Lo que suele costar es la noción de tensor y la de «rango». No hace falta dominarlas del todo: basta con entender que menos términos en la descomposición son menos multiplicaciones. También cuesta separar lo que el sistema encontró de lo que se contó en la prensa. Esta clase se conecta con B81-C27, que estudia la evidencia publicada con lupa, y con Complejidad discreta (B10) por la idea de coste.

### B81-C03 — AlphaEvolve

La pregunta es cómo se combina un modelo de lenguaje con una búsqueda evolutiva para mejorar programas reales. AlphaEvolve es un sistema presentado por Google DeepMind en el que un modelo de lenguaje propone cambios al código y un evaluador automático mide qué tan buenos son. Los mejores se conservan y se vuelven a modificar.

La idea central es la división de tareas. El modelo de lenguaje es creativo pero poco fiable: sugiere mucho y se equivoca a menudo. El evaluador es rígido pero confiable: ejecuta el código y da un número. Juntos forman un buscador que aprovecha lo mejor de cada parte. Es como un estudiante imaginativo que presenta borradores y un profesor estricto que los corrige con una rúbrica fija.

Un ejemplo breve y ficticio: se parte de una función que ordena una lista, se pide al modelo variantes, se ejecutan todas contra mil listas aleatorias y se conserva la que aprueba todas y tarda menos. Lo que cuesta es entender que el evaluador es la parte más importante: si está mal diseñado, el sistema aprende a engañarlo. Se conecta con B81-C28, que profundiza en la evaluación de código, y con B81-C29, sobre la búsqueda asistida por modelos de lenguaje.

### B81-C05 — Búsqueda de programas

La pregunta es qué significa «buscar» cuando lo que se busca es un programa. La respuesta es que los programas posibles forman un espacio enorme, y que se trata de recorrerlo con una estrategia. Cada programa es un punto del espacio; dos programas son vecinos si se diferencian en un cambio pequeño, como una constante distinta o una instrucción cambiada.

La idea central es que casi todo el diseño está en dos decisiones: cómo se describen los programas y cómo se puntúan. Si el espacio es demasiado grande, la búsqueda se pierde. Si es demasiado pequeño, la solución buena ni siquiera está dentro. Un ejemplo sencillo: buscar una fórmula que ajuste cinco datos entre todas las combinaciones de suma, resta y producto con dos variables. El espacio es pequeño y se puede explorar entero; con más operaciones, la cuenta explota.

Cuesta aceptar que el tamaño del espacio crece de forma exponencial con la longitud del programa. Conviene recordar B32 y su idea de explosión combinatoria. Esta clase se conecta con B81-C21 (espacio de hipótesis), con la representación de algoritmos y con los algoritmos genéticos, que son una forma de caminar por ese espacio.

### B81-C07 — Algoritmos genéticos

La pregunta es cómo imitar, de manera muy simplificada, la evolución para resolver problemas. Un algoritmo genético mantiene una población de candidatos, cada uno descrito por una cadena de datos que hace de «genoma». En cada generación se elige a los mejores, se combinan sus genomas, se les introducen pequeños cambios al azar y se obtiene la población siguiente.

La idea central es que no hace falta entender el problema por dentro. Basta con poder puntuar candidatos. Un ejemplo: buscar una cadena de veinte ceros y unos con todos los unos posibles. Una población pequeña, con mutaciones suaves, la encuentra en pocas decenas de generaciones. Verás cifras concretas en los ejemplos guiados.

Lo que suele costar es la analogía biológica, que ayuda pero engaña: aquí no hay organismos, solo datos, y la «supervivencia» es una regla que fija quien programa. Otro error es creer que el método siempre funciona; puede quedarse atascado en soluciones mediocres. Se conecta con mutaciones (B81-C11), fitness (B81-C13) y optimización evolutiva (B81-C09).

### B81-C09 — Optimización evolutiva

La pregunta es cómo usar las ideas evolutivas como método general de optimización, más allá de los algoritmos genéticos clásicos. La optimización evolutiva abarca una familia de técnicas que comparten el bucle de variar, evaluar y seleccionar, pero difieren en el modo de representar candidatos y de elegir a los sobrevivientes.

La idea central es el equilibrio entre explorar y explotar. Explorar es probar zonas nuevas del espacio; explotar es refinar lo que ya parece bueno. Un método muy explorador es lento; uno muy explotador se estanca. Un ejemplo: con una población de un solo individuo que muta y se queda con el mejor entre padre e hijo, el método explota mucho. Con una población grande y selección suave, explora más.

Cuesta entender que estos métodos no ofrecen garantías generales de hallar el óptimo, a diferencia de otros algoritmos de optimización. Solo ofrecen buenas heurísticas, que funcionan bien a menudo. Se conecta con B32, que ya presentó el equilibrio entre explorar y explotar, y con B81-C24, que lo retoma con más detalle.

### B81-C11 — Mutaciones

La pregunta es qué cambios pequeños conviene hacer a un candidato para encontrar uno mejor. Una mutación es una modificación aleatoria y local de un candidato. Si el candidato es una cadena de bits, puede invertir un bit. Si es un programa, puede cambiar una constante, borrar una línea o intercambiar dos instrucciones.

La idea central es que el tamaño de la mutación importa. Si es muy pequeña, la búsqueda avanza despacio. Si es muy grande, destruye lo que ya funcionaba y equivale a empezar de cero. Una regla muy usada para cadenas de bits es invertir cada bit con probabilidad uno entre la longitud de la cadena, de modo que en promedio cambia un solo bit por vez.

Cuesta aceptar que casi todas las mutaciones empeoran al candidato y que el progreso viene de las pocas que mejoran. Por eso se necesitan muchas evaluaciones, lo que enlaza con los costos. En programas, una mutación puede dejar un programa que ni siquiera se ejecuta, y el sistema debe descartarlo. Se conecta con recombinación (B81-C25) y con la búsqueda asistida por modelos de lenguaje, donde el modelo propone mutaciones más inteligentes que las ciegas.

### B81-C13 — Fitness

La pregunta es cómo se le dice a la máquina qué es un buen candidato. El fitness, o aptitud, es el número que puntúa a cada candidato. En un algoritmo genético de bits puede ser la cantidad de unos. En un caso de programas, puede ser la fracción de pruebas superadas, o una combinación de corrección y velocidad.

La idea central es que el fitness es la definición operativa del problema. La máquina optimiza lo que se mide, no lo que se quiere. Si el fitness premia solo la velocidad, aparecerán programas muy rápidos que dan respuestas incorrectas. Es una versión de la ley de Goodhart, que dice que cuando una medida se convierte en objetivo deja de ser una buena medida.

Un ejemplo breve: un candidato que devuelve siempre una lista vacía supera una prueba que solo comprueba que la salida esté ordenada, pues la lista vacía está trivialmente ordenada. Cuesta imaginar las trampas antes de que ocurran. Se conecta con pruebas de propiedades (B81-C30), que ayudan a cerrar esas trampas, y con evaluación automática (B81-C23).

### B81-C15 — Baselines

La pregunta es «¿mejor que qué?». Un baseline, o línea base, es el método de referencia contra el que se compara un resultado. Sin baseline, una mejora no significa nada. Con uno mal elegido, significa algo falso.

La idea central es que el baseline debe ser fuerte y justo: un buen algoritmo clásico, con el mismo presupuesto de cómputo, medido en los mismos problemas. Un ejemplo: si una búsqueda evolutiva halla una solución tras cien mil evaluaciones, hay que preguntar cuánto habría logrado una búsqueda al azar con esas mismas cien mil evaluaciones. A veces la diferencia es enorme; a veces es escasa.

Suele costar admitir que el mejor baseline es el que más podría desmentirnos, y que hay que dedicarle tanto cuidado como al método nuevo. Un baseline descuidado fabrica victorias fáciles. Se conecta con B81-C33, que compara con algoritmos clásicos, y con el sesgo de selección de benchmarks, que explica por qué se tiende a elegir comparaciones favorables.

### B81-C17 — Costos

La pregunta es cuánto cuesta encontrar un algoritmo y quién lo paga. El costo tiene varias caras: número de evaluaciones, tiempo de cómputo, energía, dinero y también tiempo humano para diseñar el evaluador y revisar resultados.

La idea central es que un descubrimiento no se mide solo por su resultado, sino por resultado y costo juntos. Un ejemplo con números ficticios: cien mil evaluaciones de medio segundo cada una suman cincuenta mil segundos, casi catorce horas de una sola máquina. Si el método clásico logra algo similar en un minuto, la comparación cambia.

Lo que cuesta es registrar todo el gasto, incluidos los intentos fallidos y las búsquedas previas de ajuste. Es fácil informar solo de la mejor corrida. Se conecta con costos de búsqueda y escalamiento (B81-C34), con complejidad discreta (B10) y con reproducibilidad, porque un resultado que solo cabe en un centro de datos es difícil de repetir.

### B81-C19 — Reproducibilidad

La pregunta es si otra persona, en otra máquina, puede obtener lo mismo. Reproducir es repetir el procedimiento descrito y obtener resultados consistentes. En búsquedas con azar, «lo mismo» no significa el mismo número exacto, sino el mismo comportamiento estadístico.

La idea central es documentar lo que hace falta para repetir: versión del código, semillas, parámetros, datos de prueba y entorno. Un ejemplo: la búsqueda del ejemplo guiado se ejecutó con treinta semillas fijas, de modo que cualquiera obtiene la misma media de evaluaciones. Sin semillas fijas, cada ejecución daría una cifra algo distinta.

Cuesta aceptar que algunas partes escapan al control, como los modelos de lenguaje alojados por terceros que cambian con el tiempo. Se conecta con Cálculo científico y reproducibilidad numérica (B108) y con la reproducción independiente (B81-C36), que va un paso más allá: no solo repetir el mismo código, sino comprobar con otros medios.

### B81-C21 — Búsqueda de programas y espacio de hipótesis

La pregunta es qué relación hay entre un espacio de programas y un espacio de hipótesis. Una hipótesis es una explicación o regla candidata, y un programa puede ser una forma de escribirla. Buscar programas es, en cierto sentido, buscar hipótesis ejecutables.

La idea central es que cada diseño de espacio es una apuesta sobre qué clase de soluciones merecen ser consideradas. Un espacio restringido, con pocas operaciones, es más fácil de explorar y más fácil de interpretar. Uno amplio puede contener hallazgos inesperados, pero también muchas soluciones que no generalizan. Un ejemplo breve: ajustar una curva con un polinomio de grado dos o con un programa libre que memoriza los puntos; el segundo encaja perfecto y no predice nada.

Cuesta ver que el exceso de libertad produce sobreajuste. Se conecta con B76, donde ya viste ese fenómeno en modelos, con B81-C05 y con B81-C22, sobre cómo representar los algoritmos.

### B81-C22 — Representación de algoritmos

La pregunta es cómo se escribe un algoritmo para que una máquina pueda modificarlo. Las opciones van de lo más rígido a lo más libre: un vector de números, un árbol de operaciones, una lista de instrucciones o código fuente en un lenguaje real.

La idea central es que la representación decide qué cambios son fáciles. En un vector de parámetros, mutar es sumar un poco de ruido. En un árbol de operaciones, mutar es sustituir una rama. En código fuente, una mutación al azar casi siempre produce un error de sintaxis, por lo que se prefiere que sea un modelo de lenguaje quien proponga las modificaciones.

Cuesta encontrar el punto medio: demasiado rígida, la representación impide hallazgos; demasiado libre, genera casi todo basura. Un ejemplo claro: para evolucionar una expresión aritmética se usa un árbol, y los cambios válidos son cambiar un nodo o intercambiar subárboles. Se conecta con mutación y recombinación (B81-C25) y con búsqueda de programas.

### B81-C23 — Evaluación automática y fitness

La pregunta es cómo diseñar un evaluador que sea rápido, barato y difícil de engañar. Evaluar automáticamente significa ejecutar el candidato sobre un conjunto de casos y resumir el resultado en uno o varios números.

La idea central es que el evaluador es el verdadero jefe del sistema. Todo lo que no mida, el sistema lo ignorará, y todo lo que mida mal, lo explotará. Hay un compromiso entre fidelidad y velocidad: un evaluador muy fiel es lento, y uno veloz deja pasar errores. Una práctica común es usar una evaluación barata para filtrar y una cara y exhaustiva solo para los finalistas.

Un ejemplo: el candidato debe ordenar listas; el evaluador comprueba que la salida esté ordenada y que contenga los mismos elementos, no solo lo primero. Lo que cuesta es pensar adversarialmente, imaginando cómo se podría hacer trampa. Se conecta con fitness (B81-C13), con pruebas de propiedades y con contraejemplos automáticos.

### B81-C24 — Algoritmos evolutivos

La pregunta es cómo se organizan, en conjunto, las piezas de una búsqueda evolutiva completa. Un algoritmo evolutivo define una población, una forma de elegir padres, operadores de variación, un criterio de reemplazo y una condición de parada.

La idea central es que cada pieza es una perilla que se puede ajustar, y que no hay una configuración universalmente mejor. Un ejemplo clásico es el algoritmo de un padre y un hijo: se parte de un candidato, se muta, se evalúa el hijo y se conserva el mejor de los dos. Es sencillo y, para problemas fáciles, sorprendentemente eficaz.

Cuesta aceptar que ajustar las perillas es en sí mismo una búsqueda costosa, y que un buen ajuste para un problema puede ser malo para otro. Hay un resultado teórico conocido como teorema del almuerzo gratis, el no free lunch theorem, que dice que ningún algoritmo de búsqueda es mejor que otro cuando se promedia sobre todos los problemas posibles. Su lectura práctica es que hay que explotar la estructura del problema concreto. Se conecta con optimización evolutiva (B81-C09) y con optimización multiobjetivo.

### B81-C25 — Mutación y recombinación

La pregunta es cuándo conviene mezclar dos candidatos y cuándo basta con modificar uno. La recombinación, o cruce, combina partes de dos padres para formar un hijo. La mutación modifica un solo candidato. Son dos operadores distintos con ideas distintas detrás.

La idea central es que la recombinación solo ayuda si las partes de un candidato tienen sentido por separado. Si un programa es un bloque indivisible, cortar y pegar rompe el funcionamiento. Un ejemplo: si un genoma tiene tres bloques independientes que resuelven tres subproblemas, el cruce puede unir los mejores bloques de dos padres distintos y superar a ambos.

Lo que cuesta es decidir qué partes son separables. En programas, mezclar funciones de dos candidatos rara vez produce algo útil sin cuidado. Los modelos de lenguaje actúan en la práctica como un operador de recombinación aprendido, que mezcla ideas con más criterio que el azar. Se conecta con mutaciones (B81-C11), con representación (B81-C22) y con la búsqueda asistida por LLM.

### B81-C26 — Optimización multiobjetivo

La pregunta es qué hacer cuando queremos varias cosas a la vez: que el programa sea correcto, rápido y corto. Cuando los objetivos chocan, no existe un único mejor, sino un conjunto de compromisos.

La idea central es el frente de Pareto. Un candidato domina a otro si es al menos igual de bueno en todos los objetivos y estrictamente mejor en alguno. El frente es el conjunto de los que nadie domina. Un ejemplo con seis candidatos ficticios, que veremos en detalle, deja tres en el frente y tres dominados. La figura segunda del bloque lo dibuja.

Cuesta aceptar que el frente no dice cuál elegir; eso depende de lo que se valore, y es una decisión humana. También cuesta que, con muchos objetivos, casi todo candidato acaba en el frente y el concepto pierde fuerza. Se conecta con corrección frente a rapidez (B81-C32) y con fitness.

### B81-C27 — AlphaTensor y evidencia publicada

La pregunta es cómo se lee con ojo crítico un resultado científico espectacular. Esta clase vuelve sobre AlphaTensor, pero con la mirada de quien evalúa la evidencia, no de quien se maravilla.

La idea central es separar las afirmaciones por tipo. Hay afirmaciones demostradas, como que un esquema concreto de multiplicación es correcto, lo que se puede verificar con álgebra. Hay medidas experimentales, como el tiempo que tarda en ciertas máquinas. Y hay interpretaciones, como cuánto importa el hallazgo. Según lo que los autores describen, algunos resultados valen para cierto tipo de aritmética, como la aritmética módulo dos, y no necesariamente para números reales; esos matices deben comprobarse en la fuente original.

Cuesta recordar que un esquema correcto sobre el papel puede no ser más rápido en una máquina real, porque influyen la memoria, la estabilidad numérica y las constantes ocultas. Se conecta con C01, con comparación con algoritmos clásicos y con reproducción independiente.

### B81-C28 — AlphaEvolve y evaluación de código

La pregunta es qué hace falta para que un evaluador de código sea de fiar. Aquí profundizamos en la parte menos vistosa de un sistema como AlphaEvolve: el evaluador, que ejecuta código propuesto, lo mide y lo puntúa.

La idea central es que ejecutar código ajeno exige cuidados. Hay que aislarlo en un entorno controlado, poner límites de tiempo y de memoria, y comprobar tanto la corrección como el rendimiento. Un ejemplo ficticio: un candidato que para pasar la prueba de velocidad devuelve un resultado guardado de antemano. Un evaluador ingenuo lo premia; uno cuidadoso lo detecta variando los datos de prueba.

Cuesta aceptar que los candidatos pueden, sin mala intención, aprovechar fallos del evaluador, porque la búsqueda es implacable. Se conecta con evaluación automática (B81-C23), con pruebas de propiedades y con contraejemplos automáticos.

### B81-C29 — Búsqueda asistida por LLM

La pregunta es qué aporta un modelo de lenguaje a una búsqueda de programas y qué riesgos trae. Un modelo de lenguaje, o LLM por sus siglas en inglés, genera texto, y también código, a partir de ejemplos que ha visto. Usado como operador de mutación, propone cambios con sentido, que una mutación ciega tardaría muchísimo en encontrar.

La idea central es que el modelo no verifica, solo propone. Cada propuesta pasa por el evaluador. Hay sistemas publicados, como FunSearch, que siguen este esquema. El valor está en la combinación: ideas del modelo y filtro del evaluador. Un ejemplo: dado un programa que casi resuelve un problema, el modelo sugiere reordenar un bucle; el evaluador mide si mejora.

Cuesta recordar que el modelo puede repetir sesgos de sus datos de entrenamiento y que su comportamiento cambia entre versiones, lo que complica la reproducibilidad. Se conecta con AlphaEvolve (B81-C03), con mutaciones y con aprendizaje automático (B76).

### B81-C30 — Pruebas de propiedades

La pregunta es cómo comprobar un programa sin escribir a mano cada caso de prueba. Una prueba de propiedades enuncia una regla general que el programa debe cumplir siempre, y una herramienta genera muchos casos aleatorios para intentar romperla. Por ejemplo, la propiedad de un ordenador de listas es que la salida está ordenada y tiene los mismos elementos que la entrada.

La idea central es que probar con muchos casos aleatorios es más potente que probar con unos pocos elegidos a mano, pero solo si los casos son variados. Un ejemplo que verás con cifras: un ordenador defectuoso que elimina duplicados falla casi siempre con listas de valores del cero al nueve, pero solo en una de cada cien listas de valores del cero al novecientos noventa y nueve. La calidad del generador importa tanto como la cantidad.

Cuesta elegir buenas propiedades; una propiedad demasiado débil deja pasar errores. Herramientas como QuickCheck popularizaron este estilo. Se conecta con contraejemplos automáticos (B81-C31) y con la evaluación automática.

### B81-C31 — Contraejemplos automáticos

La pregunta es cómo se encuentra, sin intervención humana, un caso que demuestra que un candidato falla. Un contraejemplo es un caso concreto donde la afirmación general es falsa. Basta uno para refutar «siempre funciona».

La idea central es la asimetría: ningún número de aciertos prueba una afirmación universal, pero un solo fallo la destruye. Por eso la búsqueda de contraejemplos es la mejor aliada de la desconfianza. Una técnica útil es la reducción: cuando se halla un caso que falla, se simplifica hasta dejar el más pequeño posible, que es más fácil de entender.

Un ejemplo: un candidato que calcula el punto medio de dos enteros como la suma dividida entre dos funciona con números pequeños, pero con enteros de tamaño fijo cercanos al máximo la suma desborda. Cuesta imaginar los casos extremos, como listas vacías, números cero o valores repetidos. Se conecta con pruebas de propiedades y con corrección frente a rapidez.

### B81-C32 — Corrección frente a rapidez

La pregunta es qué se pierde cuando se gana velocidad. Muchas optimizaciones cambian el comportamiento en casos límite, y una búsqueda que solo premia la rapidez tiende a sacrificar corrección sin que nadie lo note.

La idea central es tratar corrección y rapidez como objetivos distintos, con prioridad clara: primero la corrección, medida con una batería amplia de pruebas, y después la rapidez entre los candidatos que la superan. Un ejemplo: un candidato que aprueba noventa y nueve de cada cien pruebas y es diez veces más rápido es útil para ciertos usos y peligroso para otros; el frente de Pareto lo hace visible.

Cuesta aceptar que, en ciertos problemas, una respuesta aproximada es legítima, y en otros es inaceptable. Hay que declarar de antemano qué tolerancia se acepta. Se conecta con optimización multiobjetivo y con contraejemplos.

### B81-C33 — Comparación con algoritmos clásicos

La pregunta es cómo comparar un algoritmo descubierto con uno de toda la vida de manera justa. Un algoritmo clásico, como el de ordenación por mezcla o el producto de matrices por filas y columnas, tiene décadas de ajuste, análisis y librerías muy optimizadas.

La idea central es comparar en igualdad de condiciones: mismos datos, mismo hardware, misma medida, y presupuesto de cálculo equivalente. También hay que comparar con la versión mejor ajustada del clásico, no con una implementación simple. Un ejemplo: un esquema con menos multiplicaciones puede ser más lento en la práctica si exige más sumas y más memoria.

Cuesta resistir la tentación de comparar solo en lo que favorece al método nuevo. Se conecta con baselines (B81-C15), con AlphaTensor y evidencia publicada, y con el sesgo de selección de benchmarks.

### B81-C34 — Costos de búsqueda y escalamiento

La pregunta es qué pasa con el costo cuando el problema crece. Una búsqueda que funciona para matrices pequeñas puede ser inviable para matrices grandes, porque el espacio de candidatos y el costo de cada evaluación crecen deprisa.

La idea central es medir cómo crece el esfuerzo con el tamaño. Si el espacio se duplica con cada elemento extra, treinta elementos ya son más de mil millones de casos. Un ejemplo: el espacio de cadenas de veinte bits tiene 1.048.576 elementos, y el de treinta bits tiene más de mil millones. Una búsqueda guiada puede evitar recorrerlos todos, pero no siempre.

Cuesta separar el costo de descubrir el algoritmo del costo de usarlo: descubrirlo puede ser carísimo y usarlo, barato, y la comparación honesta debe mostrar ambos. Se conecta con costos (B81-C17), con complejidad discreta (B10) y con reproducibilidad.

### B81-C35 — Sesgo de selección de benchmarks

La pregunta es cómo se puede engañar uno, sin querer, al elegir los problemas de prueba. El sesgo de selección ocurre cuando se escogen, o se destacan, solo las pruebas en que el método brilla.

La idea central es que si pruebas muchas variantes y te quedas con la mejor, la mejor parecerá buena aunque todas sean iguales. Es el efecto de elegir el máximo de muchos valores con ruido. Con cifras: el máximo esperado de diez valores normales estándar ronda uno coma cinco, el de cien ronda dos coma cinco y el de mil ronda tres coma dos, aunque la verdad subyacente sea cero.

Cuesta ver el propio sesgo porque casi nunca es deliberado. Las defensas son fijar el benchmark antes de mirar los resultados, usar conjuntos de prueba ocultos y declarar cuántas variantes se probaron. Se conecta con baselines, con reproducción independiente y con la ley de Goodhart.

### B81-C36 — Reproducción independiente de resultados

La pregunta es cuándo se puede decir que un hallazgo es sólido. La respuesta es: cuando otro grupo, con sus propios medios, llega a lo mismo. La reproducción independiente no es copiar y pegar el código original, sino reimplementar o verificar por otro camino.

La idea central es distinguir tres niveles: repetir la ejecución, reproducir con el mismo código en otra máquina y replicar con una implementación distinta. Para un algoritmo, hay una vía especialmente buena: verificar el resultado por separado. Si un sistema afirma haber encontrado un esquema de multiplicación con menos pasos, cualquiera puede comprobar con álgebra que es correcto, sin repetir la búsqueda.

Cuesta aceptar que reproducir lo que costó una enorme cantidad de cómputo puede ser inviable para la mayoría. Por eso importa publicar el artefacto, no solo el anuncio. Se conecta con reproducibilidad (B81-C19) y con límites de los descubrimientos empíricos.

### B81-C37 — Límites de descubrimientos empíricos

La pregunta final es qué no podemos afirmar a partir de una búsqueda exitosa. Un descubrimiento empírico, aunque esté verificado, es un hallazgo sobre casos concretos: tamaños concretos, tipos de número concretos, máquinas concretas.

La idea central es separar lo que se demostró de lo que se observó. Un esquema correcto para matrices de cuatro por cuatro no dice nada, por sí solo, sobre matrices de mil por mil. Una mejora medida en ciertos benchmarks no garantiza una mejora en otros. Además, la búsqueda no explica por qué funciona, y a veces el esquema hallado es difícil de interpretar.

Cuesta equilibrar el entusiasmo con la prudencia: ni descartar los resultados por venir de una máquina, ni aceptarlos como si fueran teoremas. Esta clase cierra el bloque y conecta con todas las anteriores, en particular con la reproducción independiente, los baselines y el sesgo de selección.

## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las veintisiete clases. Si las entiendes bien, cada clase nueva es una variación sobre ellas.

### Descubrir es buscar

Un algoritmo es un punto en un espacio de posibilidades. Descubrir uno nuevo es encontrar un punto bueno en un espacio demasiado grande para recorrerlo entero. Un método de descubrimiento es, por tanto, una estrategia de búsqueda. Lo que distingue a los sistemas del bloque no es la magia, sino que combinan una forma de proponer candidatos con una forma de puntuarlos.

La analogía es la de un buscador de setas en un bosque grande. No pisa todos los metros cuadrados: va a los lugares donde antes encontró algo y examina los alrededores. El límite de la analogía es que en el bosque las setas están donde están, mientras que en el espacio de programas el «bosque» cambia según cómo lo describamos.

### El fitness define el problema

La máquina no sabe qué queremos. Sabe qué medimos. El fitness traduce el objetivo humano a un número, y esa traducción nunca es perfecta. Cada vez que un sistema encuentra una solución sorprendente, conviene preguntar si es sorprendente porque es ingeniosa o porque aprovecha un hueco en la medida.

Por eso la mitad del trabajo de un descubrimiento no está en la búsqueda sino en el evaluador. Un evaluador fuerte comprueba muchas cosas, con datos variados, incluidos casos extremos y casos ocultos que el buscador no puede ver. Un evaluador débil produce campeones que se desmoronan al salir a la calle.

### Variación y selección

Hay dos fuerzas que se alternan. La variación crea diferencias: mutaciones, cruces, propuestas de un modelo de lenguaje. La selección elige entre ellas con el fitness. Ninguna sola basta. Sin variación no hay novedad; sin selección no hay progreso.

Un detalle importante: la variación suele ser ciega respecto al problema. Casi todos los cambios empeoran. El progreso viene de repetir muchas veces y conservar los pocos aciertos. Eso explica por qué el costo, medido en evaluaciones, es una cantidad central. Los modelos de lenguaje mejoran la proporción de cambios útiles, pero no eliminan la necesidad de evaluar.

### Exploración y explotación

Explorar es probar cosas nuevas; explotar es mejorar lo que ya funciona. Una búsqueda que solo explota se atasca en el primer buen candidato que encuentra, aunque exista otro mucho mejor en otra zona. Una que solo explora nunca consolida avances.

Los algoritmos evolutivos manejan este equilibrio con perillas: el tamaño de la población, la fuerza de la mutación y la dureza de la selección. No existe un ajuste perfecto. Lo razonable es probar varios ajustes y reportar todos, no solo el mejor.

### Corrección, rapidez y compromisos

Cuando hay más de un objetivo, deja de existir «el mejor». Aparece el frente de Pareto: el conjunto de candidatos que no pueden mejorar en un objetivo sin empeorar en otro. Elegir un punto del frente es una decisión sobre valores, no sobre cálculo.

Un detalle práctico para código: la corrección suele ser una condición, no un objetivo más. Un programa incorrecto no es «un poco peor»; es inservible para quien necesita respuestas exactas. Por eso conviene filtrar primero por corrección y optimizar la rapidez solo entre los candidatos que pasan.

### Evidencia: demostrar, medir, simular, anunciar

Cuatro tipos de afirmación aparecen mezclados. Demostrar es probar que algo vale siempre, con un argumento lógico. Medir es observar el resultado de un experimento declarado. Simular es calcular en un modelo, que puede no coincidir con la realidad. Anunciar es comunicar, a menudo con fines de difusión, y puede omitir matices.

Ante cada afirmación, pregunta a qué tipo pertenece. Un esquema de multiplicación correcto se demuestra con álgebra. Su rapidez se mide. Su utilidad general es una interpretación. Y la frase «la IA superó a los humanos» es, casi siempre, un anuncio que hay que descomponer.

### Baseline, costo y reproducción

Tres preguntas cierran cualquier resultado: ¿contra qué se compara?, ¿cuánto costó?, ¿lo puede repetir alguien más? Un resultado que no responde a las tres no está terminado. Un baseline débil infla la mejora. Un costo oculto cambia la conclusión. Una reproducción imposible deja el resultado en el terreno de la anécdota.

En computación cuántica, cuando aparece en la conversación, se aplica el mismo molde: separar la teoría, la simulación en un ordenador clásico, el experimento real y el anuncio, y comparar siempre con la mejor línea base clásica. Nada de esto autoriza a decir que una técnica, cuántica o no, puede predecir un sorteo genuinamente aleatorio: no puede.

## Ejemplos guiados

Los números de estos ejemplos se calcularon ejecutando código antes de escribirlos. Sigue cada paso con papel y compara al final. Los datos son ficticios o sintéticos.

### Ejemplo 1: ocho multiplicaciones contra siete

Queremos multiplicar dos matrices de dos por dos. El método de filas y columnas calcula cada una de las cuatro entradas del resultado con dos productos, y hace en total ocho multiplicaciones. En 1969, Volker Strassen mostró un esquema con siete. Lo que cambia es que se calculan siete productos auxiliares, cada uno con una combinación de entradas, y después se combinan con sumas y restas.

Tomemos las matrices con filas (1, 2) y (3, 4), por una parte, y (5, 6) y (7, 8), por otra. El producto de siempre da filas (19, 22) y (43, 50). Por ejemplo, la primera entrada es uno por cinco más dos por siete, es decir, cinco más catorce, que es diecinueve. El esquema de siete productos llega a las mismas cuatro entradas. Lo comprobamos con código sobre mil pares de matrices con enteros aleatorios entre menos nueve y nueve: el esquema acierta en todos.

```python
import random
def strassen(A,B):
    (a,b),(c,d)=A; (e,f),(g,h)=B
    m1=(a+d)*(e+h); m2=(c+d)*e; m3=a*(f-h); m4=d*(g-e)
    m5=(a+b)*h; m6=(c-a)*(e+f); m7=(b-d)*(g+h)
    return [[m1+m4-m5+m7, m3+m5],[m2+m4, m1-m2+m3+m6]]
print(strassen([[1,2],[3,4]],[[5,6],[7,8]]))  # [[19, 22], [43, 50]]
```

¿Por qué importa ahorrar una multiplicación de ocho? Porque el esquema se aplica de forma recursiva, partiendo matrices grandes en bloques. Con el método clásico, una matriz de cuatro por cuatro necesita 8 por 8, es decir, 64 multiplicaciones de números. Con el esquema de siete aplicado dos veces, necesita 7 por 7, es decir, 49. Para ocho por ocho, 512 contra 343. El ahorro se acumula con cada nivel, y el exponente del crecimiento baja de 3 a aproximadamente 2,807, que es el logaritmo en base dos de siete. Una advertencia honesta: contar multiplicaciones no es lo mismo que medir tiempo real. En una máquina concreta influyen las sumas, la memoria y la estabilidad numérica.

### Ejemplo 2: una búsqueda evolutiva frente al azar

Busquemos una cadena de veinte bits con todos unos. El fitness es la cantidad de unos. El método es el más simple: se parte de una cadena aleatoria, se muta invirtiendo cada bit con probabilidad uno entre veinte, y se conserva el hijo si no es peor que el padre.

Ejecutamos la búsqueda con treinta semillas fijas, del cero al veintinueve. Medimos cuántas evaluaciones hizo falta para llegar a los veinte unos. Resultado: la media es de unas 121 evaluaciones, la mediana es 93,5, el mejor caso necesitó 54 y el peor, 535. Fíjate en la dispersión: la media no cuenta toda la historia, porque algunas corridas tardan casi cinco veces más que otras.

¿Y el azar puro? Hay una sola cadena objetivo entre 2 elevado a 20, es decir, 1.048.576 posibilidades. Una búsqueda al azar necesitaría en promedio del orden de un millón de intentos. La búsqueda guiada gana por un factor de casi nueve mil. Comprobamos la idea a menor escala, con doce bits: el espacio tiene 4.096 cadenas, el azar con treinta semillas gastó una media de 3.923,5 evaluaciones, coherente con las 4.096 esperadas, mientras que el método evolutivo gastó una media de 57,8. Una advertencia necesaria: este problema es muy fácil, porque cada bit se puede mejorar por separado. En problemas con trampas, el método puede estancarse, y la comparación sería otra.

```python
import random
def ea(n,seed):
    r=random.Random(seed); x=[r.randint(0,1) for _ in range(n)]; ev=1
    while sum(x)<n:
        y=[1-b if r.random()<1/n else b for b in x]; ev+=1
        if sum(y)>=sum(x): x=y
    return ev
print(sum(ea(20,s) for s in range(30))/30)
```

### Ejemplo 3: un contraejemplo y un generador pobre

Un candidato propone ordenar listas así: tomar los valores distintos y ordenarlos. Es rápido y parece correcto. Su propiedad esperada es que la salida coincida con la lista ordenada de verdad. Falla cuando hay valores repetidos, porque los elimina. Por ejemplo, con la lista (3, 1, 3) devuelve (1, 3) en lugar de (1, 3, 3). Ese es un contraejemplo: un solo caso refuta la afirmación «siempre ordena bien».

Ahora la pregunta importante: ¿lo detectaría un evaluador con casos aleatorios? Depende del generador. Con listas de cinco valores elegidos entre cero y nueve, la probabilidad de que los cinco sean distintos es 10 por 9 por 8 por 7 por 6 entre 10 elevado a 5, que es 30.240 entre 100.000, es decir, 0,3024. Entonces el candidato falla con probabilidad de aproximadamente 0,70. En dos mil listas de prueba generadas, falló el 71,8 %, y el primer fallo apareció enseguida.

Con valores entre cero y novecientos noventa y nueve, en cambio, que los cinco sean distintos es casi seguro. La probabilidad de al menos una repetición es de alrededor de 0,0100, es decir, un uno por ciento. En dos mil listas, falló el 1,1 %. La lección es clara: el mismo candidato defectuoso puede pasar desapercibido si el generador de casos casi nunca produce repetidos. Por eso las pruebas de propiedades incluyen casos de borde a propósito, como listas vacías, listas con un elemento, listas con repetidos y listas ya ordenadas.

### Ejemplo 4: el frente de Pareto de seis candidatos

Seis candidatos ficticios a un algoritmo se miden en dos ejes: porcentaje de pruebas superadas y tiempo en segundos. A: 100 % y 9,0 s. B: 100 % y 5,0 s. C: 98 % y 3,0 s. D: 95 % y 3,5 s. E: 90 % y 1,0 s. F: 100 % y 6,0 s.

Para ver quién está dominado, comparamos de a pares. A es peor que B: mismo porcentaje, más tiempo. F también es peor que B por la misma razón. D es peor que C: C pasa más pruebas, 98 contra 95, y además tarda menos, 3,0 contra 3,5. Nadie domina a B, a C ni a E. B es el más correcto con tiempo moderado; E es el más rápido pero falla el 10 %; C está en un punto intermedio. El frente es entonces {B, C, E}, lo que confirmamos con código.

Observa lo que el frente no hace: no decide. Si el uso exige respuestas siempre correctas, se elige B. Si se admite un margen de error y la rapidez es crucial, E podría servir. Si se quiere un equilibrio, C. Esa elección expresa valores del usuario. Además, un hallazgo típico de una búsqueda sin control es E: muy rápido y con una corrección «casi buena». Si el fitness solo midiera tiempo, E ganaría y nadie vería el costo escondido.

### Ejemplo 5: elegir al mejor de muchos tiende a engañar

Supongamos que probamos k variantes de un algoritmo que en realidad son todas equivalentes. En cada benchmark, cada variante recibe un puntaje que es solo ruido, con media cero y desviación uno. Elegimos la variante con mayor puntaje y la anunciamos. ¿Qué mejora aparente veremos?

Simulamos dos mil repeticiones por cada valor de k. Con una sola variante el máximo promedia cero, como debe ser. Con diez variantes promedia unos 1,5. Con cien, unos 2,5. Con mil, unos 3,2. Es decir, solo por haber probado muchas variantes y quedarnos con la mejor, aparece una «mejora» de más de tres desviaciones, sin que exista mejora alguna. Estas cifras, redondeadas, dependen de la simulación, pero la tendencia es estable.

La consecuencia práctica es que la evidencia debe distinguir entre la búsqueda y la validación. Si el candidato ganador se eligió mirando un benchmark, hay que volver a medirlo en otro conjunto que no se haya usado para elegir. Si el efecto era ruido, desaparecerá; si era real, se mantendrá. Es la misma lógica de los conjuntos de entrenamiento y de prueba de B76.

### Ejemplo 6: cuánto cuesta una búsqueda

Una búsqueda evalúa 100.000 candidatos y cada evaluación tarda medio segundo en una sola máquina. Son 50.000 segundos, es decir, unas 13,9 horas. Si se reparte entre diez máquinas iguales, serían unas 1,4 horas de reloj, aunque el cómputo total, y por tanto el gasto, es el mismo.

Ahora añadimos lo que suele olvidarse. Antes de la corrida buena hubo, digamos, veinte corridas de ajuste, cada una con la décima parte de evaluaciones. Eso suma otras dos corridas completas equivalentes, es decir, unas 27,8 horas. El costo total pasa de 13,9 a 41,7 horas, el triple. Todos estos números son ficticios, pero la aritmética es la que importa: informar solo de la mejor corrida subestima el costo real por un factor que aquí es tres. Por último, si un método clásico logra resultados parecidos en un minuto, la comparación honesta debe poner ambas cifras una al lado de la otra.

## Errores frecuentes y malentendidos

**«Si la máquina lo encontró, es correcto.»** No. Encontrar un candidato que supera las pruebas no prueba que sea correcto en todos los casos. Superar pruebas es evidencia, no demostración. La corrección general se establece con una demostración o con una verificación exhaustiva en el dominio finito que corresponda.

**«El fitness es el objetivo.»** El fitness es una aproximación del objetivo, y el sistema optimizará la aproximación hasta sus últimas consecuencias. Quien diseña el fitness debe imaginar cómo se podría cumplir la letra sin el espíritu. La ley de Goodhart advierte justamente de eso.

**«Más generaciones siempre mejoran.»** Muchas búsquedas se estancan en un óptimo local, es decir, un punto mejor que sus vecinos pero peor que otro lejano. Seguir más tiempo puede no cambiar nada. A veces ayuda reiniciar, aumentar la mutación o cambiar la representación.

**«Una sola ejecución basta.»** Con azar, una ejecución es una muestra. En el ejemplo guiado, las corridas variaron entre 54 y 535 evaluaciones. Informar solo la mejor corrida es una forma de sesgo. Lo honesto es informar muchas corridas con media, mediana y rango.

**«El baseline es un trámite.»** Un baseline flojo fabrica victorias. Compara siempre con el mejor método clásico razonable, bien ajustado, y con un presupuesto equivalente de cómputo. Incluye la búsqueda al azar como mínimo, porque a veces rinde mejor de lo esperado.

**«Menos multiplicaciones significa más rápido.»** No necesariamente. Un esquema con menos multiplicaciones puede requerir más sumas, más memoria o peor estabilidad numérica. El tiempo real se mide en máquinas concretas con tamaños concretos.

**«Probar con muchos casos aleatorios equivale a demostrar.»** No. Las pruebas aleatorias encuentran fallos, pero no garantizan su ausencia. Y si el generador no produce ciertos casos, como repetidos o valores extremos, el fallo puede esconderse, como vimos en el ejemplo tres.

**«El método es general porque funcionó en un problema.»** Un éxito en un tamaño o en un tipo de número no se traslada automáticamente a otros. Un resultado para aritmética módulo dos no es un resultado para números reales.

**«La IA puede predecir sorteos si se entrena con suficientes datos.»** No. Un sorteo genuinamente aleatorio no tiene patrón que aprender. Ni el aprendizaje automático, ni la evolución artificial, ni la computación cuántica cambian eso. Lo que puede mejorar la IA es un cálculo, no el azar.

**«Un resultado de laboratorio es un producto listo.»** Entre un resultado en un entorno controlado y un uso fiable hay mucho trabajo: pruebas más amplias, integración, mantenimiento. Y las afirmaciones comerciales suelen omitir esas etapas.

**«Reproducir es ejecutar otra vez el mismo código.»** Es un primer nivel, útil pero débil. La reproducción más fuerte verifica por otro camino. En el caso de un algoritmo, comprobar su corrección con una herramienta independiente vale más que repetir la búsqueda.

**«Si no entiendo por qué funciona, no sirve.»** Tampoco es así. Un esquema opaco pero verificado es válido. Lo que cambia es el tipo de confianza: confías en la verificación, no en la comprensión, y por eso la verificación debe ser sólida.

## Glosario bilingüe

- **Algoritmo** (algorithm): receta precisa y finita para resolver un problema.
- **Descubrimiento algorítmico** (algorithm discovery): hallazgo de algoritmos nuevos mediante búsqueda, con ayuda de una máquina.
- **Espacio de búsqueda** (search space): conjunto de todos los candidatos posibles.
- **Búsqueda de programas** (program search, program synthesis): exploración del espacio de programas para hallar uno que cumpla una meta.
- **Hipótesis** (hypothesis): regla o explicación candidata que se somete a prueba.
- **Tensor** (tensor): objeto matemático que generaliza vectores y matrices; en AlphaTensor representa la multiplicación de matrices.
- **Algoritmo genético** (genetic algorithm): método que mantiene una población de candidatos y los mejora por selección, cruce y mutación.
- **Optimización evolutiva** (evolutionary optimization): familia de métodos inspirados en la evolución para optimizar.
- **Población** (population): conjunto de candidatos vivos en una generación.
- **Generación** (generation): una vuelta completa del ciclo de variar, evaluar y seleccionar.
- **Mutación** (mutation): cambio pequeño y aleatorio en un candidato.
- **Recombinación o cruce** (recombination, crossover): mezcla de partes de dos candidatos.
- **Fitness o aptitud** (fitness): número que puntúa qué tan bueno es un candidato.
- **Selección** (selection): elección de los candidatos que pasan a la siguiente generación.
- **Óptimo local** (local optimum): candidato mejor que sus vecinos pero no el mejor global.
- **Exploración y explotación** (exploration and exploitation): probar zonas nuevas frente a refinar las conocidas.
- **Baseline o línea base** (baseline): método de referencia con el que se compara.
- **Benchmark** (benchmark): conjunto de problemas de prueba con una medida fija.
- **Frente de Pareto** (Pareto front): conjunto de candidatos que ningún otro domina.
- **Dominancia** (dominance): un candidato domina a otro si es al menos igual en todo y mejor en algo.
- **Prueba de propiedades** (property-based testing): prueba que verifica una regla general con muchos casos generados al azar.
- **Contraejemplo** (counterexample): caso concreto que refuta una afirmación general.
- **Reducción de casos** (shrinking): simplificación automática de un contraejemplo hasta su forma mínima.
- **Costo de evaluación** (evaluation cost): tiempo o recursos que consume puntuar un candidato.
- **Semilla** (seed): número que fija la secuencia de un generador pseudoaleatorio.
- **Reproducibilidad** (reproducibility): capacidad de repetir un resultado con el mismo procedimiento.
- **Replicación independiente** (independent replication): confirmación del resultado por otro grupo con medios propios.
- **Sesgo de selección** (selection bias): distorsión por elegir solo lo favorable.
- **Ley de Goodhart** (Goodhart's law): cuando una medida se vuelve objetivo, deja de ser buena medida.
- **Modelo de lenguaje** (large language model, LLM): modelo que genera texto o código a partir de patrones aprendidos.
- **Teorema del almuerzo gratis** (no free lunch theorem): ningún algoritmo de búsqueda domina a otro sobre todos los problemas posibles.
- **Línea base cuántica y clásica** (quantum and classical baseline): en cualquier comparación con técnicas cuánticas, la referencia debe ser el mejor método clásico.

## Al terminar podrás

- Explicar con tus palabras qué es descubrir un algoritmo por búsqueda y por qué se parece a un juego o a una evolución.
- Describir las cuatro piezas del bucle de descubrimiento: población, variación, evaluación y selección, y decir qué falla si falta alguna.
- Distinguir mutación de recombinación y decidir cuándo cada una tiene sentido según la representación.
- Diseñar un fitness sencillo para un problema pequeño y señalar al menos una trampa por la que podría ser explotado.
- Calcular el frente de Pareto de un conjunto de candidatos y explicar por qué elegir dentro de él es una decisión de valores.
- Escribir una propiedad de un programa, razonar si un generador de casos la pondría a prueba y buscar un contraejemplo.
- Comparar un resultado nuevo con una línea base justa, con presupuesto equivalente, y reportar costos completos.
- Explicar por qué elegir el mejor de muchos candidatos produce mejoras aparentes y cómo evitarlo con conjuntos de validación ocultos.
- Leer una noticia sobre un descubrimiento de IA y separar lo demostrado, lo medido, lo simulado y lo anunciado.
- Decir con claridad qué no puede hacer la IA, ni la cuántica: predecir un sorteo genuinamente aleatorio.

## El hilo entre las clases

Las veintisiete clases cuentan una sola historia, que se puede resumir en un recorrido de cinco paradas.

La primera parada presenta los casos que motivan el bloque. AlphaTensor y AlphaEvolve muestran, cada uno a su modo, que una búsqueda automática con evaluación fiable puede hallar algoritmos que a las personas no se les habían ocurrido. Son la pregunta con la que arranca todo: ¿cómo es posible y qué hay que creer?

La segunda parada abre la caja y muestra la maquinaria. La búsqueda de programas explica el espacio, los algoritmos genéticos y la optimización evolutiva dan la estrategia, y las mutaciones y la recombinación dan los pasos. El fitness aporta la brújula. Estas cinco ideas forman el motor, y lo que sigue es cómo manejarlo con responsabilidad.

La tercera parada es la del control de calidad. Las pruebas de propiedades y los contraejemplos automáticos no son un accesorio: son la forma de convertir una propuesta en una afirmación fiable. La corrección frente a la rapidez recuerda que mejorar en un eje puede costar en otro, y la optimización multiobjetivo da el lenguaje para hablar de ello.

La cuarta parada es la de la comparación honesta. Los baselines, la comparación con algoritmos clásicos, los costos de búsqueda y el sesgo de selección de benchmarks responden a una pregunta incómoda: ¿realmente se mejoró algo, y a qué precio? Ese es el territorio donde se pierde más a menudo la rigurosidad.

La quinta parada cierra el círculo con la reproducibilidad, la reproducción independiente y los límites. Un descubrimiento empírico no termina cuando la máquina lo anuncia, sino cuando otros lo verifican y se entiende hasta dónde llega. Con ello se vuelve a la primera parada, pero con otra mirada: ya no se pregunta cómo se hizo, sino cuánto se puede creer.

El hilo conductor, en una frase, es que proponer es barato y verificar es la parte seria. La máquina destaca en lo primero. Las personas y los procedimientos de prueba deben ocuparse de lo segundo. Si en algún momento te pierdes en una clase concreta, vuelve a esta frase y pregúntate de qué lado del hilo estás.

## Debates abiertos y límites

El descubrimiento algorítmico asistido por máquinas es un campo joven, y varias preguntas siguen abiertas. Presentamos las principales sin dar por cerrada ninguna.

**¿Qué cuenta como descubrimiento?** Algunos sostienen que si una máquina encuentra un esquema correcto que nadie conocía, es un descubrimiento aunque no lo entienda. Otros piden que además haya comprensión: una explicación de por qué funciona y de qué principios generales se deducen. Ambas posturas son razonables, y la respuesta depende de qué se busque, un resultado útil o una comprensión.

**¿Cuánto vale una mejora pequeña?** Un ahorro modesto en el número de operaciones puede ser teóricamente interesante y prácticamente irrelevante, o al revés. Una mejora de unas décimas en una rutina que se ejecuta miles de millones de veces puede importar mucho. El valor depende del contexto de uso, que debe declararse.

**¿Cómo separar mérito de costo?** Si un resultado se obtuvo con una cantidad enorme de cómputo, ¿cuenta igual que uno obtenido con poco? Es un debate legítimo sobre eficiencia, acceso y energía. Mientras no se informe el costo completo, la comparación no puede hacerse con justicia.

**¿Qué papel tienen los modelos de lenguaje?** Pueden proponer ideas valiosas, pero su comportamiento cambia con las versiones y no siempre se puede fijar. Eso tensiona la reproducibilidad. Una salida posible es publicar el artefacto final, el algoritmo hallado, de modo que se verifique sin repetir la búsqueda.

**¿Hasta dónde llegan los resultados empíricos?** Un hallazgo verificado para tamaños pequeños no se extiende automáticamente. La teoría de la complejidad pone límites, y hay resultados negativos que indican qué no se puede esperar. Aun así, lo experimental abre rutas que la teoría después puede explicar o descartar.

**Computación cuántica, IA y anuncios.** Cuando el discurso mezcla estas palabras, conviene aplicar la regla de las cuatro categorías: teoría, simulación, experimento y afirmación comercial. Y comparar siempre con la mejor línea base clásica. Una ventaja cuántica demostrada en teoría para un problema no es una ventaja práctica para otro. Nada de esto afecta a los sorteos genuinamente aleatorios: ninguna técnica, clásica o cuántica, los predice.

**Límites propios de este bloque.** Los ejemplos son pequeños y sintéticos. No sustituyen la lectura de los artículos originales, y los detalles de sistemas concretos deben verificarse en la fuente primaria. No hay aquí recomendaciones de inversión, de apuesta ni asesoría de ninguna clase. Y el estado del material es el que es: las veintisiete clases son fichas por desarrollar, sin revisión humana independiente.

## Cómo estudiar el bloque

Sigue el orden del mapa. Las clases de la primera fase construyen el vocabulario; las de la segunda lo afinan. Saltarte alguna de la primera hace que la segunda parezca más difícil de lo que es.

Una rutina que funciona tiene cinco pasos por cada clase. Primero, lee la descripción de la clase en esta guía y anota qué pregunta responde. Segundo, intenta explicarla en voz alta con tus palabras, sin mirar. Tercero, ejecuta el código del ejemplo asociado, cambia un parámetro y predice el resultado antes de correrlo. Cuarto, busca el caso en que la idea falla: ¿cuándo no funcionaría una mutación? ¿cuándo engañaría este fitness? Quinto, responde la autoevaluación y vuelve sobre lo que fallaste.

Dedica más tiempo a los experimentos pequeños que a leer. Un buen ejercicio es repetir el ejemplo dos con otro tamaño de cadena, otras semillas y una mutación más fuerte, y dibujar qué cambia. Otro es escribir tu propio generador de casos para el ordenador defectuoso del ejemplo tres y ver cuántos casos necesita para delatarlo.

Mantén un cuaderno de preguntas del tipo «¿mejor que qué?», «¿cuánto costó?» y «¿cómo lo repito?». Anota ahí cada afirmación espectacular que encuentres y clasifícala como demostrada, medida, simulada o anunciada. Ese ejercicio entrena el criterio más valioso del bloque.

Reparte el esfuerzo con sentido. Las primeras diez clases piden comprensión; las diecisiete siguientes piden práctica con casos y espíritu crítico. Si una clase se te atraganta, no insistas más de una sesión larga: sigue y regresa con la perspectiva de las siguientes. Y recuerda que es preferible estudiar un poco cada día que mucho un solo día. Al leer artículos originales, hazlo por partes: resumen, método, resultados, limitaciones. Lo que más rinde casi siempre es la sección de limitaciones.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan todas estas condiciones a la vez. Has estudiado las veintisiete clases en su secuencia y puedes decir qué pregunta responde cada una. Has resuelto la autoevaluación y sabes justificar cada respuesta, no solo reproducirla. Y puedes rehacer sin ayuda los seis ejemplos guiados, explicando por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Dibuja el bucle de descubrimiento y señala dónde está cada control externo. Calcula el frente de Pareto de un conjunto de cinco candidatos que inventes. Escribe una propiedad para una función sencilla e imagina un generador que la pondría en aprietos. Explica por qué elegir el mejor de cien variantes equivalentes da una mejora aparente. Y redacta, en cuatro líneas, cómo evaluarías una noticia que dice que una IA descubrió un algoritmo mejor que el clásico. Si lo logras con calma, estás listo para el siguiente bloque.

Una nota sobre el estado del proyecto. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Strassen, V., «Gaussian elimination is not optimal», *Numerische Mathematik*, 1969: origen del esquema de siete multiplicaciones para matrices de dos por dos. Consulta en línea no verificada.
- Fawzi, A. y colaboradores, «Discovering faster matrix multiplication algorithms with reinforcement learning», *Nature*, 2022: artículo de AlphaTensor. Consulta en línea no verificada de los resultados concretos.
- Romera-Paredes, B. y colaboradores, «Mathematical discoveries from program search with large language models», *Nature*, 2024: artículo de FunSearch, búsqueda de programas con modelos de lenguaje. Consulta en línea no verificada.
- Informe técnico y anuncio de AlphaEvolve, Google DeepMind, 2025: descripción del sistema de evolución de código con modelos de lenguaje. Consulta en línea no verificada; sus cifras deben contrastarse con la fuente primaria.
- Holland, J. H., *Adaptation in Natural and Artificial Systems*, 1975: obra fundacional de los algoritmos genéticos. Consulta en línea no verificada de la edición.
- Eiben, A. E. y Smith, J. E., *Introduction to Evolutionary Computing*, Springer: manual general de computación evolutiva. Consulta en línea no verificada de la edición.
- Claessen, K. y Hughes, J., «QuickCheck: a lightweight tool for random testing of Haskell programs», 2000: origen de las pruebas de propiedades. Consulta en línea no verificada.
- Documentación oficial de Python sobre el módulo `random` y la reproducibilidad de semillas: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B80 Agentes de investigación](../B80/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B82 Razonamiento matemático →](../B82/README.md)**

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
