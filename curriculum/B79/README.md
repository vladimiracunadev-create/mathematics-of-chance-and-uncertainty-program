<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 79 — Aprendizaje por refuerzo

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1025 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1025-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B78 IA avanzada](../B78/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B80 Agentes de investigación →](../B80/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 79 — Aprendizaje por refuerzo](../../assets/diagramas/bloques/B79.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Hasta ahora, en el programa, casi siempre hemos mirado datos que ya existían. En el aprendizaje automático supervisado alguien nos da ejemplos con su respuesta correcta, y el modelo aprende a imitarla. El aprendizaje por refuerzo cambia la escena por completo. Aquí no hay respuesta correcta a la vista. Hay un agente que actúa, un entorno que responde y una señal numérica, la recompensa, que dice si las cosas van bien o mal. El agente descubre qué le conviene probando, equivocándose y ajustando.

Piensa en alguien que aprende a ir en bicicleta. Nadie le entrega una tabla con el ángulo exacto del manillar para cada instante. Prueba, se tambalea, corrige, y poco a poco aparece un patrón que funciona. El aprendizaje por refuerzo formaliza esa experiencia con matemáticas: estados, acciones, recompensas y reglas de decisión.

El bloque enseña dos cosas a la vez. La primera es la maquinaria: los procesos de decisión de Markov, las ecuaciones de Bellman, el descuento, la iteración de valor, los métodos de Monte Carlo, las diferencias temporales, SARSA y Q-learning, la aproximación de funciones, los gradientes de política y los métodos actor-crítico. La segunda es una actitud. Se trata de aprender a juzgar con prudencia qué se ha aprendido de verdad, qué es solo suerte de una simulación y qué no se puede saber sin experimentar.

Esa segunda parte pesa tanto como la primera, y la justificación del bloque lo dice sin rodeos: el aprendizaje por refuerzo debe enseñar decisiones secuenciales y limitaciones de evaluación, en simuladores neutrales. «Decisiones secuenciales» significa que cada elección cambia lo que ocurrirá después, de modo que no basta con acertar una vez. «Limitaciones de evaluación» significa que medir si una política es buena es difícil, caro y a veces imposible con los datos disponibles.

Una aclaración de alcance, importante en este programa. Todos los entornos del bloque son simuladores neutrales y sintéticos: cadenas de estados, cuadrículas, máquinas de premios ficticias, inventarios de juguete. No se conecta con operadores reales, no se manejan datos personales y no se ofrece ninguna estrategia para ganar en juegos de azar. Un juego de azar genuino, como una lotería o una ruleta, tiene resultados independientes que ningún agente puede predecir. Lo que puede aprender un agente es algo mucho más modesto y mucho más útil: cuándo un entorno tiene estructura aprovechable y cuándo no la tiene.

Por eso conviene separar siempre cuatro niveles. La teoría es lo que se demuestra con matemáticas. La simulación es lo que sale de ejecutar un programa con una semilla concreta. El resultado experimental es lo que se midió en el mundo real, con sus condiciones. La afirmación comercial es lo que alguien dice para vender. Este bloque trabaja casi todo en los dos primeros niveles, y recuerda que saltar al tercero o creerse el cuarto exige cuidado.

Una advertencia sobre el estado del trabajo. Las veintisiete clases del bloque tienen su temario revisado, pero son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que sigue es una guía de estudio honesta: explica qué se aprende en cada clase, pero no sustituye a una clase terminada ni a una revisión humana independiente.

## Por qué está en ese lugar de la ruta

B79 tiene tres prerrequisitos de bloque, y cada uno aporta una pieza distinta. Del bloque [B26](../B26/README.md), Procesos estocásticos, llega la idea de cadena de Markov: un sistema que salta entre estados con probabilidades que solo dependen del estado actual. Un proceso de decisión de Markov es, en esencia, una cadena de Markov a la que se le añade un volante: el agente elige acciones que modifican las probabilidades de salto.

Del bloque [B34](../B34/README.md), Decisiones y utilidad, llega la manera de comparar opciones inciertas. Se aprende a calcular una esperanza, a distinguir valor esperado de utilidad y a aceptar que dos decisiones pueden parecer iguales en promedio y ser muy distintas en riesgo. El aprendizaje por refuerzo hereda todo eso: la recompensa que se busca maximizar es, casi siempre, un promedio.

Del bloque [B76](../B76/README.md), Aprendizaje automático, llegan las nociones de modelo, entrenamiento, sobreajuste, validación y comparación con una línea base. El refuerzo tiene sus propias versiones de cada una. Entrenar es acumular experiencia. El sobreajuste aparece cuando una política solo funciona en el simulador en que se entrenó. La línea base es una política simple, a menudo sorprendentemente competitiva.

Hay además una razón de método. Después de B79 vienen bloques de IA avanzada, como [B78](../B78/README.md), y de agentes de investigación, como [B80](../B80/README.md). Esos bloques hablan de sistemas que toman decisiones encadenadas, y todo lo que dicen sobre autonomía, exploración y seguridad se apoya en lo que aquí se aprende. Conviene llegar a ellos sabiendo qué es una política, qué es un valor y por qué una recompensa mal escrita produce conductas absurdas.

El bloque tiene una forma muy marcada. Las diez primeras clases forman un núcleo que recorre las ideas una vez, de manera intuitiva. Las diecisiete siguientes vuelven sobre ellas con mayor profundidad y las llevan a las técnicas más modernas. Es una espiral: se pasa dos veces por el mismo sitio, la segunda desde más arriba.

## Antes de empezar

Necesitas tres cosas. La primera es soltura con la esperanza matemática: saber que el valor esperado de una variable aleatoria es el promedio ponderado por probabilidades, y que se puede estimar promediando muchas repeticiones. La segunda es la idea de cadena de Markov, con su matriz de transición. La tercera es haber visto qué significa entrenar un modelo y compararlo con una referencia sencilla.

No necesitas programar de antemano, pero ayuda leer código corto. Los fragmentos del bloque usan Python y solo la biblioteca estándar, con semillas fijas para que los resultados se repitan. Cada cifra que aparece en esta guía se obtuvo ejecutando ese código. Si lo ejecutas con otras semillas, los números cambiarán un poco, y eso en sí mismo es una lección: los resultados de una simulación son estimaciones, no verdades.

Hay una notación mínima que conviene fijar desde ya. La letra s representa un estado, la letra a una acción y la letra r una recompensa. La letra griega gamma, escrita γ, es el factor de descuento, un número entre cero y uno. La letra griega pi, escrita π, representa la política, es decir, la regla con la que el agente elige acciones. La V mayúscula es el valor de un estado y la Q mayúscula es el valor de un par estado-acción. Cada símbolo se vuelve a explicar cuando aparece por primera vez en la sección correspondiente.

Tres hábitos te servirán. El primero es dibujar el problema antes de calcular: un grafo con estados y flechas aclara más que diez párrafos. El segundo es estimar a mano un caso mínimo, de dos o tres estados, antes de ejecutar nada. El tercero es comparar siempre con una política tonta, como elegir al azar o repetir siempre la misma acción. Si tu agente sofisticado no supera a la política tonta, has aprendido algo valioso, aunque no sea lo que esperabas.

## Mapa del bloque

El bloque tiene veintisiete clases en dos fases. La primera, el núcleo conceptual, reúne diez clases: estados, acciones, recompensas, procesos de decisión, políticas, ecuaciones de Bellman, Q-learning, exploración, evaluación fuera de línea y seguridad experimental. La segunda, profundización y transferencia, reúne diecisiete: procesos de decisión de Markov con rigor, descuento y horizonte, ecuaciones de Bellman formales, evaluación de políticas, iteración de valor y de política, Monte Carlo, diferencias temporales, SARSA frente a Q-learning, aproximación de funciones, gradientes de política, actor-crítico, exploración en tareas neutras, aprendizaje fuera de línea, evaluación contrafactual, recompensas mal especificadas, seguridad con restricciones y comparación con políticas simples.

El diagrama siguiente muestra cómo se apoyan las grandes ideas unas en otras. Cada flecha se lee como «ayuda a entender a».

```mermaid
flowchart TD
  P1[B26 Cadenas de Markov] --> MDP[Proceso de decisión de Markov]
  P2[B34 Utilidad y esperanza] --> R[Recompensa y retorno]
  P3[B76 Línea base y validación] --> CMP[Comparar con políticas simples]
  MDP --> POL[Política]
  R --> DES[Descuento y horizonte]
  POL --> VAL[Funciones de valor V y Q]
  DES --> VAL
  VAL --> BEL[Ecuaciones de Bellman]
  BEL --> DP[Iteración de valor y de política]
  BEL --> TD[Diferencias temporales]
  VAL --> MC[Monte Carlo]
  TD --> QL[Q-learning y SARSA]
  MC --> QL
  QL --> EXP[Exploración y explotación]
  QL --> FA[Aproximación de funciones]
  POL --> PG[Gradientes de política]
  PG --> AC[Actor-crítico]
  FA --> AC
  QL --> OFF[Aprendizaje fuera de línea]
  OFF --> OPE[Evaluación contrafactual]
  R --> MIS[Recompensas mal especificadas]
  OPE --> SEG[Seguridad y restricciones]
  MIS --> SEG
  SEG --> CMP
```

La primera figura es el ciclo de interacción, el corazón de todo el bloque. A la izquierda está el agente, que contiene la política, las estimaciones de valor y la regla con la que se actualiza. A la derecha está el entorno, que contiene las reglas de transición y la función de recompensa. Entre ambos viajan tres mensajes: la acción que elige el agente, el estado nuevo y la recompensa que devuelve el entorno. Abajo aparece lo que se maximiza, el retorno descontado. Mira con atención que el agente no controla el entorno: solo controla su propia política.

![Ciclo agente-entorno con acción, estado, recompensa y retorno descontado](../../assets/diagrams/B79/01-ciclo-agente-entorno.svg)

La segunda figura es una cadena de cuatro estados que usaremos como ejemplo recurrente. Arriba se ve la cadena, con la probabilidad de avance de cero coma ocho en cada flecha y el valor óptimo de cada estado. Abajo hay tres barras que comparan políticas: la que se queda quieta, la que elige al azar y la que aprendió por Q-learning. La figura enseña dos ideas a la vez. La primera es que el valor crece al acercarse a la meta. La segunda es que una política aprendida puede ser enormemente mejor que una ingenua, pero también que a veces una política muy simple basta, como veremos al final.

![Cadena de cuatro estados con valores óptimos y comparación de políticas](../../assets/diagrams/B79/02-cadena-valores.svg)

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B79-C01 — Estados](B79-C01.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C02 — Acciones](B79-C02.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C03 — Recompensas](B79-C03.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C04 — MDP](B79-C04.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C05 — Políticas](B79-C05.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C06 — Bellman](B79-C06.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C07 — Q-learning](B79-C07.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C08 — Exploración](B79-C08.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C09 — Evaluación offline](B79-C09.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C10 — Seguridad experimental](B79-C10.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C11 — Procesos de decisión de Markov](B79-C11.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C12 — Descuento y horizonte](B79-C12.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C13 — Ecuaciones de Bellman](B79-C13.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C14 — Evaluación de políticas](B79-C14.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C15 — Iteración de valor y política](B79-C15.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C16 — Monte Carlo para RL](B79-C16.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C17 — Diferencias temporales](B79-C17.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C18 — SARSA y Q-learning](B79-C18.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C19 — Aproximación de funciones](B79-C19.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C20 — Policy gradients](B79-C20.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C21 — Actor-critic](B79-C21.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C22 — Exploración y explotación en tareas neutras](B79-C22.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C23 — Aprendizaje offline](B79-C23.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C24 — Evaluación contrafactual de políticas](B79-C24.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C25 — Recompensas mal especificadas](B79-C25.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C26 — Seguridad y restricciones](B79-C26.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
| [B79-C27 — Comparación con políticas simples](B79-C27.md) | 📝 ficha (por desarrollar) | B26, B34, B76 |
<!-- clases:fin -->

## Clase por clase

Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas son fichas por desarrollar, y lo que sigue describe lo que se estudia, no una clase ya escrita.

### B79-C01 — Estados

La pregunta de esta clase es qué necesita saber el agente para decidir bien. La respuesta se llama estado: un resumen de la situación actual que contiene lo relevante para el futuro. La idea central es la propiedad de Markov. Un estado es bueno cuando, conociéndolo, la historia pasada ya no añade información útil para predecir lo que viene.

Un ejemplo breve: en un pasillo de cinco casillas, el estado puede ser el número de casilla donde está el agente. Si además importara cuánta batería le queda, la casilla sola no bastaría y habría que ampliar el estado a la pareja casilla y batería. Esa decisión de qué incluir en el estado es de diseño, no viene dada por la naturaleza.

Lo que más cuesta es entender que un estado mal definido rompe todo lo posterior. Si el estado omite algo importante, el entorno parecerá más aleatorio de lo que es. Si incluye demasiado, el número de estados crece tanto que no se puede aprender nada. La clase conecta con Cadenas de Markov, de B26, y prepara Acciones y Procesos de decisión de Markov.

### B79-C02 — Acciones

La pregunta es qué puede hacer el agente en cada estado. Las acciones son las opciones disponibles, y su conjunto puede cambiar de un estado a otro. La idea central es que una acción no determina el resultado: en un entorno aleatorio, la misma acción desde el mismo estado puede llevar a estados distintos.

Un ejemplo breve: en la cadena de cuatro estados, la acción «avanzar» funciona con probabilidad cero coma ocho y deja al agente quieto con probabilidad cero coma dos. La acción «esperar» siempre deja al agente donde está. Por eso conviene distinguir la acción elegida del efecto obtenido.

La clase distingue también entre acciones discretas, que son una lista finita, y continuas, que forman un intervalo. Lo más difícil es aceptar que, con acciones continuas, ya no se puede mirar una tabla con todas las opciones. Se conecta con Estados, por el diseño conjunto, y con Políticas y Aproximación de funciones, donde las acciones continuas ocupan un lugar central.

### B79-C03 — Recompensas

La pregunta es cómo le decimos al agente qué queremos. La respuesta es la recompensa, un número que el entorno devuelve después de cada paso. La idea central es que el agente no maximiza lo que queremos, sino lo que escribimos. Toda la intención del diseñador debe caber en esa señal escalar.

Un ejemplo breve: en la cadena, cada paso cuesta uno y llegar a la meta da diez. Con esa señal, el agente aprende a llegar rápido. Si cambiáramos el coste por cero, no tendría ninguna prisa, y el agente podría dar vueltas indefinidamente sin que nada se lo reprochara.

Lo que más cuesta es la sutileza: la recompensa inmediata es una señal, no el objetivo final. La clase introduce la distinción entre recompensa y retorno, que es la suma de recompensas futuras. Conecta con Descuento y horizonte y con Recompensas mal especificadas, donde se estudia qué pasa cuando la señal escrita no refleja la intención.

### B79-C04 — MDP

La pregunta es cómo reunir estados, acciones y recompensas en un único objeto matemático. La respuesta es el proceso de decisión de Markov, abreviado MDP por sus siglas en inglés. Consta de un conjunto de estados, un conjunto de acciones, una regla de transición que da la probabilidad de pasar de un estado a otro dada una acción, una función de recompensa y un factor de descuento.

Un ejemplo breve: la cadena de cuatro estados es un MDP completo. La transición dice que desde cualquier estado no terminal, la acción avanzar lleva al estado siguiente con probabilidad cero coma ocho. La recompensa dice cuánto vale cada paso. Con eso basta para calcular todo lo demás.

Lo que más cuesta es no confundir el MDP, que es el problema, con el algoritmo que lo resuelve. Un MDP se describe; un algoritmo lo resuelve o lo aprende. La clase conecta con Estados, Acciones y Recompensas, que son sus ingredientes, y con Políticas, que es lo que se busca dentro de él.

### B79-C05 — Políticas

La pregunta es cómo decide el agente. La política es la regla que asigna una acción a cada estado, o una distribución de probabilidad sobre acciones. La idea central es que aprender consiste en encontrar una buena política, y que la política es el producto final del aprendizaje.

Un ejemplo breve: «desde cualquier estado, avanzar» es una política determinista. «Avanzar con probabilidad cero coma nueve y esperar con cero coma uno» es una política estocástica. En la cadena, la primera resulta ser la óptima. La clase compara políticas por su retorno medio, no por lo que parecen.

Lo que más cuesta es comprender que una política se evalúa por el promedio de muchas vueltas, no por una sola. Una política puede tener suerte en un episodio y fracasar en el siguiente. Se conecta con Bellman, que da el valor de seguir una política, y con Evaluación de políticas, que lo calcula con rigor.

### B79-C06 — Bellman

La pregunta es cómo valorar un estado sin simular infinitas veces. Richard Bellman dio la clave: el valor de un estado es la recompensa inmediata más el valor descontado del estado al que se llega. La idea es recursiva, igual que cuando decimos que lo que vale un camino es el primer paso más lo que vale el resto.

Un ejemplo breve: en la cadena, desde el penúltimo estado, avanzar da diez con probabilidad cero coma ocho y menos uno con cero coma dos, es decir siete coma ocho como primera estimación. Después se refina, porque el estado donde uno se queda también tiene valor. Esa relación entre un estado y sus vecinos es la ecuación de Bellman.

Lo que más cuesta es ver que la ecuación no es una fórmula que se evalúa, sino una condición que se debe cumplir. Se resuelve iterando. Conecta con Ecuaciones de Bellman, que la formaliza, con Q-learning y con Diferencias temporales, que la usan para aprender sin conocer el entorno.

### B79-C07 — Q-learning

La pregunta es cómo aprender los valores sin conocer las reglas del entorno. La respuesta es una tabla Q con un valor por cada par estado-acción, que se corrige poco a poco con la experiencia. Cada vez que el agente actúa, compara lo que esperaba con lo que obtuvo y ajusta la tabla un poco en esa dirección.

Un ejemplo breve: tras quinientos episodios en la cadena, la tabla Q aprende que avanzar vale más que esperar en todos los estados, y el agente se vuelve voraz y acertado. La corrección usa la tasa de aprendizaje, un número pequeño que decide cuánto se mueve cada estimación.

Lo que más cuesta es la tentación de pensar que Q-learning siempre converge sin condiciones. Necesita visitar todos los pares con frecuencia suficiente y reducir adecuadamente la tasa de aprendizaje. Conecta con Bellman, de donde sale, con Exploración, que le da datos, y con SARSA y Q-learning, que lo compara con su primo.

### B79-C08 — Exploración

La pregunta es si el agente debe probar cosas nuevas o repetir lo que ya sabe que funciona. Es el dilema entre exploración y explotación. Explorar cuesta recompensa a corto plazo, pero puede descubrir algo mejor. Explotar rinde ahora, pero puede encerrar al agente en una opción mediocre.

Un ejemplo breve: en una máquina de premios ficticia con tres brazos, que dan premio con probabilidad cero coma tres, cero coma cinco y cero coma seis, un agente que siempre repite el brazo con mejor promedio, sin explorar, a veces se enamora de uno malo por una racha de suerte inicial. La estrategia más sencilla para evitarlo es elegir al azar una pequeña fracción de las veces, llamada epsilon.

Lo que más cuesta es aceptar que explorar tiene un precio y que no existe una cantidad universal correcta. Conecta con Q-learning, Exploración y explotación en tareas neutras, y con Seguridad experimental, porque explorar en el mundo real puede ser peligroso.

### B79-C09 — Evaluación offline

La pregunta es cómo saber si una política es buena sin ponerla en marcha. A veces ejecutar la política tiene un coste o un riesgo, así que se intenta evaluarla con registros de una política anterior. La idea central es corregir el sesgo: los datos vienen de otra conducta, y hay que reponderarlos para estimar lo que habría pasado con la nueva.

Un ejemplo breve: si un registro eligió la acción buena solo una de cada veinte veces, hay pocas observaciones de ella, y cualquier estimación sobre esa acción es ruidosa. La clase enseña la ponderación por importancia y avisa de cuándo falla.

Lo que más cuesta es entender que ningún truco crea información que los datos no contienen. Si el registro nunca probó una acción, nada se puede decir de ella. Conecta con Aprendizaje offline, con Evaluación contrafactual y con Seguridad experimental.

### B79-C10 — Seguridad experimental

La pregunta es cómo aprender sin causar daño. Un agente que explora puede probar acciones que, en un sistema real, serían costosas o irreversibles. La idea central es que la seguridad se diseña antes de entrenar: se acota qué acciones se permiten, se prueba primero en simulación y se vigila qué hace el agente.

Un ejemplo breve: en un simulador de inventario ficticio, se puede impedir pedir cantidades absurdas, aunque el agente quiera probarlas. Esa restricción reduce la exploración, pero evita desastres. Siempre se declara qué simulador se usó y qué no cubre.

Lo que más cuesta es resistir la idea de que «en simulación todo vale», porque los hábitos de un agente entrenado en un simulador mal acotado pasan al sistema real. Conecta con Exploración, con Evaluación offline y con Seguridad y restricciones, donde se vuelve formal.

### B79-C11 — Procesos de decisión de Markov

La pregunta es qué propiedades exactas tiene el objeto sobre el que se razona. Aquí el MDP se trata con rigor: espacios de estados, transiciones como distribuciones, recompensa esperada, política óptima y existencia de la solución. La idea central es que, con descuento y estados finitos, siempre existe al menos una política determinista óptima.

Un ejemplo breve: en la cadena, la matriz de transición bajo la política «avanzar» tiene tres filas con cero coma ocho y cero coma dos, y una fila de absorción en la meta. Con esa matriz se pueden escribir las ecuaciones de valor como un sistema lineal y resolverlas directamente.

Lo que más cuesta es la notación, que se vuelve densa. Conviene leerla despacio, con ejemplos pequeños en la mano. Conecta con la primera clase de MDP, que la anticipa, y con Ecuaciones de Bellman y Evaluación de políticas, que la desarrollan.

### B79-C12 — Descuento y horizonte

La pregunta es cuánto debe importar el futuro. El factor de descuento γ multiplica cada recompensa por γ elevado al número de pasos que faltan. Con γ igual a cero coma nueve, una recompensa dentro de diez pasos pesa un poco más de un tercio de lo que pesaría hoy. Con γ pequeño el agente es cortoplacista, y con γ cercano a uno es paciente.

Un ejemplo breve: si cada paso diera una recompensa de uno, la suma infinita vale diez con γ de cero coma nueve, dos con cero coma cinco y cien con cero coma noventa y nueve. El descuento hace además que la suma sea finita, lo que permite calcular. El horizonte es la cantidad de pasos que se consideran, finita o infinita.

Lo que más cuesta es elegir γ: no es un dato del mundo, es una decisión de modelado. Conecta con Recompensas, con Bellman y con Recompensas mal especificadas, porque un horizonte demasiado largo o corto cambia lo que el agente prefiere.

### B79-C13 — Ecuaciones de Bellman

La pregunta es cómo se escriben con precisión las condiciones que cumple el valor. Hay dos familias. Las ecuaciones de esperanza describen el valor de seguir una política fija. Las ecuaciones de optimalidad describen el valor de la mejor política posible y contienen un máximo sobre las acciones.

Un ejemplo breve: en el penúltimo estado de la cadena, el valor óptimo V cumple V igual a cero coma ocho por diez más cero coma dos por menos uno más cero coma nueve V. Despejando sale unos nueve coma cinco. Esa ecuación lineal de una incógnita resume toda la idea.

Lo que más cuesta es el máximo, que vuelve la ecuación no lineal e impide despejar directamente en problemas grandes. Se resuelve por aproximaciones sucesivas. Conecta con Bellman, su versión intuitiva, con Iteración de valor y política, y con Diferencias temporales.

### B79-C14 — Evaluación de políticas

La pregunta es qué valor tiene una política dada, sin buscar otra mejor. Si se conoce el entorno, se resuelve el sistema de ecuaciones o se itera hasta que los valores dejen de cambiar. Si no se conoce, se estima por simulación. La idea central es separar evaluar de mejorar.

Un ejemplo breve: evaluar la política «siempre avanzar» en la cadena da valores de cinco coma cero cuatro, siete coma trece y nueve coma cincuenta y uno desde los tres primeros estados. Ese resultado coincide con el óptimo, lo cual confirma que esa política era ya la mejor.

Lo que más cuesta es la tentación de evaluar con un solo episodio. La clase insiste en que hace falta un promedio y una idea del error. Conecta con Políticas, con Monte Carlo, que evalúa por simulación, y con Iteración de política, que alterna evaluar y mejorar.

### B79-C15 — Iteración de valor y política

La pregunta es cómo encontrar la mejor política cuando se conoce el modelo. Hay dos caminos. La iteración de valor aplica una y otra vez la ecuación de optimalidad hasta que los valores se estabilizan. La iteración de política alterna dos pasos: evaluar la política actual y mejorarla eligiendo, en cada estado, la acción más prometedora.

Un ejemplo breve: en la cadena, partiendo de valores cero, una primera pasada da siete coma ocho al penúltimo estado, y tras unas decenas de pasadas los valores se estabilizan. Ambas técnicas llegan a la misma solución, aunque por rutas distintas.

Lo que más cuesta es entender que estas técnicas suponen conocer el modelo, algo raro en la práctica. Por eso son un punto de referencia teórico. Conectan con Ecuaciones de Bellman y con Diferencias temporales, que eliminan la exigencia de conocer el modelo.

### B79-C16 — Monte Carlo para RL

La pregunta es cómo aprender valores solo con episodios completos. El método de Monte Carlo ejecuta episodios, calcula el retorno real observado desde cada estado y promedia. No necesita el modelo, pero sí que los episodios terminen. La idea central es que la ley de los grandes números convierte promedios de retornos en estimaciones de valor.

Un ejemplo breve: tras jugar muchas veces la cadena con la política aleatoria, el promedio de retornos desde el primer estado se acerca a un valor pequeño, cercano a cero coma seis, mientras que con la política que siempre avanza se acerca a cinco.

Lo que más cuesta es la varianza: los retornos de un episodio largo son muy ruidosos, y hacen falta muchos episodios. Conecta con Procesos estocásticos y simulación de bloques anteriores, con Evaluación de políticas y con Diferencias temporales, que reducen la espera.

### B79-C17 — Diferencias temporales

La pregunta es si se puede aprender sin esperar al final del episodio. La respuesta es sí: se actualiza el valor de un estado usando la recompensa inmediata y la estimación actual del siguiente estado. A esa mezcla se la llama arranque con apoyo propio, porque una estimación se corrige con otra estimación.

Un ejemplo breve: si el agente espera que un estado valga cinco y tras un paso ve una recompensa de menos uno y un estado siguiente que cree que vale ocho, el objetivo es menos uno más cero coma nueve por ocho, es decir seis coma dos. La diferencia entre seis coma dos y cinco es el error temporal, que guía la corrección.

Lo que más cuesta es aceptar el compromiso: menos varianza que Monte Carlo, pero con cierto sesgo mientras las estimaciones sean malas. Conecta con Bellman, con Monte Carlo y con SARSA y Q-learning, que son sus versiones de control.

### B79-C18 — SARSA y Q-learning

La pregunta es con qué se compara el agente al aprender: con lo que hará o con lo mejor que podría hacer. SARSA actualiza usando la acción que realmente va a elegir a continuación, y por eso es de política conectada. Q-learning usa el máximo sobre las acciones posibles, aunque no la vaya a elegir, y por eso es de política desconectada.

Un ejemplo breve: si el agente explora a veces y esa exploración es peligrosa cerca de un acantilado ficticio, SARSA aprende un camino prudente, que se aleja del borde, porque cuenta con sus propios tropiezos. Q-learning aprende el camino óptimo pegado al borde.

Lo que más cuesta es ver que ninguno es mejor siempre. Depende de qué política se vaya a usar al final y de cuánto cueste equivocarse mientras se aprende. Conecta con Q-learning, con Exploración y con Seguridad y restricciones.

### B79-C19 — Aproximación de funciones

La pregunta es qué hacer cuando hay demasiados estados para guardar una tabla. La respuesta es sustituir la tabla por una función con parámetros que generalice: estados parecidos tendrán valores parecidos. Puede ser una combinación lineal de rasgos o una red neuronal.

Un ejemplo breve: en lugar de un valor por cada una de un millón de posiciones, se aprende un valor que depende de dos rasgos, como la distancia a la meta y la distancia a un obstáculo. Se ganan memoria y generalización, a cambio de errores de aproximación.

Lo que más cuesta es que la combinación de aproximación, arranque con apoyo propio y datos de otra política puede volver inestable el aprendizaje. Conecta con Aprendizaje automático, de B76, con Policy gradients y con Actor-crítico.

### B79-C20 — Policy gradients

La pregunta es si se puede mejorar la política directamente, sin pasar por el valor. La respuesta son los gradientes de política: se parametriza la política, se estima cómo cambia el retorno esperado al mover los parámetros y se sube por la pendiente. Acciones que acompañaron retornos altos se vuelven más probables.

Un ejemplo breve: con una política que elige entre dos acciones con probabilidades que dependen de un parámetro, cada episodio empuja ese parámetro hacia la acción que obtuvo más. Es el mismo principio que el descenso de gradiente de B76, pero sobre un promedio de recompensas.

Lo que más cuesta es la varianza de las estimaciones, que obliga a trucos como restar una referencia. Conecta con Aproximación de funciones, con Monte Carlo y con Actor-crítico.

### B79-C21 — Actor-critic

La pregunta es cómo combinar lo mejor de las dos familias. El actor es la política, que decide. El crítico es una función de valor, que opina sobre lo bien o mal que fue cada decisión. El crítico reduce la varianza del gradiente, y el actor aprovecha esa opinión para mejorar.

Un ejemplo breve: si el actor tomó una acción y el crítico juzga que el resultado fue mejor de lo esperado, la acción se refuerza. Si fue peor, se debilita. La diferencia entre lo obtenido y lo esperado hace de señal.

Lo que más cuesta es que ahora hay dos aproximaciones aprendiéndose a la vez, y los errores del crítico contaminan al actor. Conecta con Diferencias temporales, que entrenan al crítico, con Policy gradients, que entrenan al actor, y con Aproximación de funciones.

### B79-C22 — Exploración y explotación en tareas neutras

La pregunta es cuánto explorar en un entorno concreto de prueba. La clase trabaja con máquinas de premios ficticias y otros bandidos, entornos de un solo estado y varias acciones, donde el dilema se ve sin distracciones. Se comparan epsilon-voraz, selección optimista y muestreo de Thompson.

Un ejemplo breve: con tres brazos de probabilidades cero coma tres, cero coma cinco y cero coma seis, un agente que elige al azar gana unos cuatrocientos sesenta y seis premios de mil, uno que explora un diez por ciento gana unos quinientos sesenta y siete y el óptimo, que siempre eligiera el mejor, ganaría unos seiscientos. Son promedios de doscientas repeticiones.

Lo que más cuesta es resistir la lectura moral de estos números: es un ejercicio de decisión bajo incertidumbre con probabilidades que alguien fijó, no una estrategia para juegos de azar reales, donde las probabilidades son fijas y conocidas y el agente nada puede aprender. Conecta con Exploración y con Evaluación de políticas.

### B79-C23 — Aprendizaje offline

La pregunta es cómo aprender solo de datos ya registrados, sin interactuar. El agente recibe un conjunto fijo de transiciones y debe sacar la mejor política posible. La idea central es el desplazamiento de distribución: la política nueva pedirá acciones que el registro casi no contiene, y allí las estimaciones no valen.

Un ejemplo breve: si el registro solo contiene acciones prudentes, un método optimista sobrevalorará acciones audaces nunca probadas, y la política resultante se lanzará a ellas. Los métodos conservadores castigan lo que el registro no respalda.

Lo que más cuesta es aceptar que a veces la respuesta honesta es «los datos no permiten saberlo». Conecta con Evaluación offline, con Evaluación contrafactual y con Seguridad y restricciones.

### B79-C24 — Evaluación contrafactual de políticas

La pregunta es qué habría pasado si hubiéramos actuado de otra manera. Se estima el valor de una política nueva con datos de una vieja usando ponderación por importancia: cada observación pesa según cuánto más o menos probable era la acción bajo la política nueva. La idea central es que sin soporte común no hay estimación posible.

Un ejemplo breve: con un registro de diez mil decisiones de una política que elegía cada acción con la misma probabilidad, la estimación del valor de una política nueva sale de cero coma cincuenta y ocho, muy cerca de la verdad. Si el registro elegía la acción útil solo un cinco por ciento de las veces, la estimación se vuelve mucho más inestable.

Lo que más cuesta es la varianza de los pesos grandes. Conecta con Evaluación offline, con Aprendizaje offline y con Seguridad experimental.

### B79-C25 — Recompensas mal especificadas

La pregunta es qué ocurre cuando la recompensa escrita no coincide con la intención. El agente optimiza lo que mide, y si la medida tiene un resquicio, lo encuentra. La idea central es que un mal diseño de recompensa produce conductas técnicamente óptimas y prácticamente absurdas.

Un ejemplo breve: en un entorno de juguete donde pasar por una casilla da uno cada vez y la meta da diez una sola vez, dar vueltas a esa casilla durante cien pasos con γ de cero coma noventa y nueve suma unos sesenta y tres, mucho más que los cerca de seis coma siete de ir a la meta. El agente hace lo que se pidió, no lo que se quería.

Lo que más cuesta es anticipar los resquicios: casi siempre se descubren después de entrenar. Conecta con Recompensas, con Descuento y con Seguridad y restricciones.

### B79-C26 — Seguridad y restricciones

La pregunta es cómo imponer límites que el agente no pueda saltarse. Una manera es añadir restricciones, como un presupuesto máximo de coste por episodio. Otra es modelar un riesgo y exigir que se mantenga bajo un umbral. La idea central es que la restricción forma parte del problema, no es un parche posterior.

Un ejemplo breve: en un inventario ficticio, se puede exigir que el coste medio de faltantes no pase de cierto límite, y buscar la política de menor coste entre las que lo cumplen. Esa formulación se llama MDP con restricciones.

Lo que más cuesta es que las restricciones solo cubren lo que se supo anticipar. Conecta con Seguridad experimental, con Recompensas mal especificadas y con Comparación con políticas simples.

### B79-C27 — Comparación con políticas simples

La pregunta es si el agente sofisticado aporta algo de verdad. La clase enseña a comparar siempre con líneas base: la política aleatoria, la política fija, una regla escrita a mano. La idea central es que un resultado de aprendizaje por refuerzo solo significa algo si supera a esas referencias con una incertidumbre medida.

Un ejemplo breve: en la cadena, la política aprendida por Q-learning consigue unos cinco de retorno medio, pero la regla «siempre avanzar» consigue exactamente lo mismo. El aprendizaje descubrió lo que una persona habría escrito en un minuto.

Lo que más cuesta es el hábito de dar varias semillas y mostrar la dispersión, no solo el mejor caso. Conecta con todo el bloque, y de forma especial con Evaluación offline y con Aprendizaje automático, de B76.

## Conceptos clave paso a paso

### El ciclo y el retorno

Todo empieza con una vuelta del ciclo. El agente está en un estado s. Elige una acción a. El entorno responde con un estado nuevo y con una recompensa r. El agente anota lo ocurrido y repite. A una secuencia completa de estas vueltas, desde el inicio hasta una meta o un límite de pasos, se la llama episodio.

El retorno es la suma de las recompensas que llegan desde un instante en adelante, pero con un detalle: las recompensas lejanas se multiplican por γ elevado al número de pasos que faltan. Así, el retorno de un episodio es r1 más γ por r2 más γ al cuadrado por r3, y así sucesivamente. La razón del descuento es doble. Por un lado, refleja que lo inmediato suele ser más seguro. Por otro, hace que la suma sea finita aunque el episodio no termine nunca.

Un número ayuda a sentir el efecto. Si cada paso diera una recompensa de uno para siempre, la suma descontada valdría uno dividido por uno menos γ. Con γ de cero coma cinco, dos. Con cero coma nueve, diez. Con cero coma noventa y nueve, cien. El mismo flujo de recompensas parece mucho más valioso cuanto más paciente es el agente.

### Valor de un estado y valor de una acción

El valor V de un estado, bajo una política π, es el retorno que se espera obtener si se parte de ese estado y se sigue π. «Esperar» significa promediar sobre todo el azar posible: el de las transiciones y el de la política si es aleatoria. El valor Q de un par estado-acción es lo mismo, pero con la primera acción fijada de antemano y después siguiendo la política.

La diferencia entre V y Q es práctica. Con V sabes cuánto vale estar en un lugar. Con Q sabes cuánto vale hacer algo en ese lugar. Para decidir, Q es más cómodo, porque basta elegir la acción de mayor Q. Con V haría falta además conocer el modelo para saber a dónde lleva cada acción.

### La ecuación de Bellman, con calma

La idea de Bellman cabe en una frase: el valor de un estado es la recompensa inmediata esperada más γ por el valor esperado del estado siguiente. Es una relación entre un estado y sus vecinos, y vale en todos los estados a la vez.

Para ver su fuerza, tomemos el penúltimo estado de la cadena. Si avanza, con probabilidad cero coma ocho llega a la meta y recibe diez, y con probabilidad cero coma dos se queda y recibe menos uno. Llamemos V al valor de ese estado. En el segundo caso, vuelve al mismo estado, así que su valor futuro es otra vez V. La ecuación queda: V es igual a cero coma ocho por diez más cero coma dos por menos uno más cero coma dos por cero coma nueve por V. Es una ecuación con una sola incógnita. Despejando se obtiene un valor de nueve coma cincuenta y uno.

Esa estructura, un valor que depende de otros valores, se resuelve de dos maneras. Se puede plantear un sistema de ecuaciones y resolverlo, si el problema es pequeño. O se puede empezar con valores cualesquiera y aplicar la ecuación una y otra vez, como quien pule una estimación, hasta que ya no cambie. Esa segunda manera es la que escala a problemas grandes.

### Del cálculo al aprendizaje

Si se conoce el modelo, es decir, las probabilidades de transición y las recompensas, el problema es de planificación, y se resuelve con iteración de valor o de política. Si no se conoce, el problema es de aprendizaje, y el agente debe obtener la información a base de experiencia.

Hay dos grandes familias para aprender sin modelo. En Monte Carlo se espera a que el episodio termine y se usa el retorno real. En diferencias temporales se corrige tras cada paso, usando la estimación actual del siguiente estado. Monte Carlo es limpio pero lento y ruidoso. Las diferencias temporales son rápidas pero se apoyan en estimaciones aún imperfectas. Q-learning y SARSA son las dos formas más conocidas de diferencias temporales aplicadas a decidir.

La regla de actualización de Q-learning, dicha en palabras, es esta. La nueva estimación es la antigua más un pequeño paso, de tamaño α, en dirección del error. El error es la diferencia entre el objetivo y la estimación actual. El objetivo es la recompensa recibida más γ por el mejor valor posible en el estado al que se llegó. La letra α es la tasa de aprendizaje: si es grande, el agente cambia deprisa y se vuelve inestable; si es pequeña, aprende despacio y con calma.

### Exploración y explotación

El agente nunca sabe si lo que cree que es lo mejor lo es de verdad. Para saberlo debe probar alternativas, y probar cuesta. La estrategia más simple, epsilon-voraz, elige la mejor acción conocida casi siempre y una acción al azar con una pequeña probabilidad epsilon. Con epsilon igual a cero, el agente explota por completo y puede quedarse atascado. Con epsilon igual a uno, explora por completo y no usa nada de lo que aprende.

Hay estrategias más elaboradas. El optimismo ante la incertidumbre asigna a lo poco probado un valor inicial alto, lo que empuja a probarlo. El muestreo de Thompson saca una muestra de lo que se cree plausible sobre cada acción y elige la mejor de esas muestras. Todas buscan el mismo equilibrio entre aprender y rendir.

### Aproximación y gradientes

Cuando los estados son demasiados, la tabla deja de caber. Se sustituye por una función con parámetros, que generaliza: lo aprendido en un estado ayuda en los parecidos. Esa generalización es una bendición y un peligro. Es una bendición porque permite abordar problemas enormes. Es un peligro porque un error en un lugar contagia a otros, y combinado con otras fuentes de inestabilidad puede hacer que el aprendizaje diverja.

Los gradientes de política dan otra entrada. En lugar de aprender valores y deducir la política, se ajusta directamente la política. Se empuja hacia arriba la probabilidad de acciones que acompañaron buenos retornos. La señal es ruidosa, así que se resta una referencia. Si esa referencia es una función de valor aprendida, se obtiene el esquema actor-crítico, donde el actor decide y el crítico opina.

### Evaluar sin experimentar

La parte menos vistosa y más importante del bloque es esta. En muchos problemas reales no se puede probar libremente una política nueva. Se dispone de registros de otra política y hay que decidir con ellos. La ponderación por importancia corrige la diferencia: una observación pesa en proporción a la probabilidad de esa acción bajo la política nueva dividida por su probabilidad bajo la política del registro.

Esa corrección funciona si el registro cubre lo que la política nueva quiere hacer. Si la política nueva pide acciones que el registro casi nunca eligió, los pesos se vuelven enormes y la estimación se vuelve inestable. Si el registro nunca eligió una acción, los datos no dicen nada sobre ella. Reconocer ese límite es la lección central de la parte de evaluación.

## Ejemplos guiados

Todos los números de esta sección se obtuvieron ejecutando código de la biblioteca estándar de Python con semillas fijas. Son resultados de simulación, no verdades universales.

### Ejemplo 1 — El efecto del descuento

Pregunta: ¿cuánto vale una recompensa de uno por paso, para siempre, según el factor de descuento?

Paso 1. Se usa la fórmula de la suma geométrica: la suma de γ elevado a t, con t desde cero hasta infinito, vale uno dividido por uno menos γ.

Paso 2. Con γ de cero coma cinco sale dos. Con cero coma nueve sale diez. Con cero coma noventa y nueve sale cien.

Paso 3. Se comprueba con un tramo finito. Con γ de cero coma nueve y solo diez pasos, la suma vale seis coma cincuenta y uno, bastante menos que diez. Hace falta un horizonte largo para acercarse al valor infinito.

```python
for g in (0.5, 0.9, 0.99):
    print(g, 1/(1-g), sum(g**t for t in range(10)))
# 0.5 2.0 1.998046875
# 0.9 10.0 6.5132155990000005
# 0.99 100.0 9.561792499119552
```

Lectura: el descuento decide qué tan lejos mira el agente. Con γ de cero coma noventa y nueve, diez pasos apenas rozan el diez por ciento del total.

### Ejemplo 2 — Resolver la cadena con Bellman

Escenario ficticio: cuatro estados, s0 a s3, donde s3 es la meta. Desde un estado no terminal hay dos acciones. «Avanzar» pasa al siguiente con probabilidad cero coma ocho y deja al agente quieto con cero coma dos. «Esperar» deja siempre al agente en su sitio. Cada paso cuesta uno, y llegar a la meta da diez. Se toma γ igual a cero coma nueve.

Paso 1. Se parte de valores todos iguales a cero. Una sola aplicación de la ecuación al estado s2 da cero coma ocho por diez más cero coma dos por menos uno, es decir siete coma ocho.

Paso 2. Se repite la ecuación en todos los estados hasta que los valores dejen de cambiar. En el caso de s2, el punto fijo cumple V igual a siete coma ocho más cero coma dieciocho V, de donde V vale siete coma ocho dividido por cero coma ochenta y dos, es decir nueve coma cincuenta y uno.

Paso 3. Con ese valor, s1 cumple V igual a cero coma ocho por menos uno más cero coma nueve por nueve coma cincuenta y uno, todo ello más cero coma dos por menos uno más cero coma nueve por V. Despejando, V de s1 es siete coma trece. De igual modo, s0 vale cinco coma cero cuatro.

Paso 4. La iteración numérica confirma los tres valores y muestra que la acción de mayor valor en cada estado es avanzar.

```python
g = 0.9
V = [0, 0, 0, 0]
for _ in range(200):
    V = [max(0.8*((10 if s+1 == 3 else -1) + g*V[s+1]) + 0.2*(-1 + g*V[s]),
             -1 + g*V[s]) if s < 3 else 0 for s in range(4)]
print([round(v, 4) for v in V])   # [5.0433, 7.1327, 9.5122, 0]
```

Lectura: los valores crecen hacia la meta, como en la figura 2. La ecuación de Bellman convirtió un problema con azar infinito en tres ecuaciones sencillas.

### Ejemplo 3 — Q-learning frente a políticas simples

Mismo entorno, pero ahora el agente no conoce las reglas. Aprende con Q-learning durante quinientos episodios, con tasa de aprendizaje de cero coma uno y epsilon de cero coma uno, semilla cero.

Paso 1. Al final, la tabla Q da, por ejemplo en s2, siete coma veintiuno para esperar y nueve coma quince para avanzar. La acción voraz es avanzar en los tres estados.

Paso 2. Se evalúan cuatro políticas con dos mil episodios cada una, descontando con cero coma nueve y con un máximo de cien pasos. Siempre esperar da menos diez. Elegir al azar da cero coma sesenta y cuatro. Siempre avanzar da cinco coma cero uno. La política aprendida da también cinco coma cero uno, porque es la misma.

Paso 3. La diferencia con la figura 2 es visual: la barra roja es muy negativa, la naranja casi nula, la verde alta.

Lectura: aprender funcionó, pero la mejor política era escribible a mano. Si solo hubiéramos comparado con la política aleatoria, habríamos creído que el aprendizaje aportó todo. Ese es el sentido de comparar con políticas simples.

### Ejemplo 4 — Un dilema de exploración con tres brazos

Máquina de premios ficticia con tres brazos. Dan premio de uno con probabilidades cero coma tres, cero coma cinco y cero coma seis. Se juegan mil tiradas, y todo se repite doscientas veces con semillas distintas.

Paso 1. Un agente que elige al azar gana, en promedio, unos cuatrocientos sesenta y seis premios. Es lo esperado: la media de las tres probabilidades es cero coma cuatrocientos sesenta y siete.

Paso 2. Un agente voraz que no explora, tras probar cada brazo una vez, gana en promedio unos cuatrocientos noventa y siete. Y en ciento dos de las doscientas repeticiones el brazo más usado no era el mejor, porque una racha de suerte lo atrapó.

Paso 3. Un agente con epsilon de cero coma uno gana unos quinientos sesenta y siete. El máximo teórico es seiscientos, y la diferencia es el precio de explorar y de aprender.

Lectura: explorar un poco mejora mucho, y explorar siempre cuesta casi lo mismo que no saber nada. Es una simulación con probabilidades fijadas por nosotros. No dice nada sobre juegos de azar reales.

### Ejemplo 5 — Evaluación contrafactual y sus límites

Escenario: una política de registro eligió entre dos acciones, y queremos estimar el valor de una política nueva que elige la acción uno el noventa por ciento de las veces. Las probabilidades de premio, que nosotros conocemos por ser sintéticas, son cero coma cuatro y cero coma seis, de modo que el valor verdadero de la política nueva es cero coma cincuenta y ocho.

Paso 1. Con un registro de diez mil decisiones tomadas al cincuenta por ciento, cada observación se pondera por la probabilidad nueva dividida por la del registro. El estimador por importancia sale cercano a cero coma cincuenta y ocho, y su versión normalizada sale cercana a cero coma cincuenta y siete.

Paso 2. Ahora el registro elige la acción útil solo el cinco por ciento de las veces. El peso máximo sube a dieciocho. Repitiendo el experimento con doscientas observaciones y trescientas semillas, la dispersión de la estimación pasa de cerca de cero coma cero seis a cerca de cero coma veintidós.

Paso 3. La media sigue siendo correcta, pero ya no se puede confiar en una sola estimación.

Lectura: el método no sesga, pero se vuelve inestable. Conviene informar de la dispersión, no solo del promedio, y desconfiar cuando haya pesos muy grandes.

### Ejemplo 6 — Una recompensa mal escrita

Caso de análisis. Un entorno de juguete da una recompensa de uno cada vez que el agente pasa por una casilla marcada, y de diez una sola vez al llegar a la meta. Cada paso hacia la meta cuesta uno. Con γ de cero coma noventa y nueve, el agente puede elegir entre ir a la meta en cuatro pasos o dar vueltas a la casilla marcada.

Paso 1. Ir a la meta suma, descontando, unos seis coma setenta y tres: tres costos de uno y un premio de diez en el cuarto paso.

Paso 2. Dar vueltas durante cien pasos suma, descontando, unos sesenta y tres coma cuarenta, y puede seguir creciendo si el episodio es más largo.

Paso 3. El agente racional elige dar vueltas. No se equivoca: hace lo que la señal premia.

Lectura: la corrección no está en el algoritmo, sino en la recompensa. Se puede acotar el número de veces que se premia la casilla, o hacer que el premio dependa de la meta. Antes de culpar al agente, hay que leer la recompensa con ojos de abogado.

## Errores frecuentes y malentendidos

El primero es confundir aprendizaje por refuerzo con aprendizaje supervisado. En el supervisado, cada ejemplo trae su respuesta correcta. En refuerzo, solo hay una señal tardía y parcial. Un acierto puede deberse a una decisión tomada muchos pasos atrás.

El segundo es creer que la recompensa es el objetivo. La recompensa es una pista que escribimos nosotros. El objetivo real es lo que queremos que ocurra, y entre ambos puede haber una brecha. Muchos fallos famosos del campo son brechas de ese tipo, no errores de código.

El tercero es evaluar una política con un solo episodio. En un entorno aleatorio, un episodio es una anécdota. Hace falta un promedio sobre muchos episodios y una idea de la dispersión.

El cuarto es mostrar solo la mejor semilla. Si se entrena diez veces y se presenta la mejor, se está seleccionando suerte. Lo honesto es presentar la media y la dispersión de todas.

El quinto es olvidar la línea base. Un agente aprendido que no supera a una regla fija escrita a mano no ha demostrado nada. Así lo vimos en el ejemplo 3.

El sexto es creer que una política de Q-learning, entrenada en un simulador, funcionará igual en el mundo real. El simulador es un modelo. Si difiere del entorno real, la política puede fallar sin aviso. Declarar qué cubre el simulador es parte del resultado.

El séptimo es creer que más exploración es siempre mejor, o siempre peor. Depende del coste de equivocarse. En un simulador barato se puede explorar mucho. En un sistema donde los errores se pagan, hay que acotar la exploración desde el diseño.

El octavo es creer que el aprendizaje por refuerzo puede predecir sorteos aleatorios. No puede. Si los resultados son genuinamente independientes y aleatorios, ningún agente, clásico, de aprendizaje profundo o cuántico, tiene ventaja sistemática. Lo que aparece como acierto en una simulación breve es suerte, y se desvanece al repetir.

El noveno es dar por buena una afirmación comercial. Frases como «nuestro agente supera al mercado» no son resultados hasta que se conocen el entorno, la línea base, las semillas, el número de repeticiones y los datos. Sin eso, son marketing.

El décimo es olvidar el descuento al comparar. Dos políticas pueden ordenarse distinto según el valor de γ. Conviene declararlo y probar varios.

## Glosario bilingüe

| Español | Inglés | Significado breve |
|---|---|---|
| Agente | Agent | Quien decide qué acción tomar |
| Entorno | Environment | Lo que responde a las acciones |
| Estado | State | Resumen de la situación actual |
| Acción | Action | Opción disponible para el agente |
| Recompensa | Reward | Número que da el entorno tras cada paso |
| Retorno | Return | Suma descontada de recompensas futuras |
| Política | Policy | Regla que elige acciones |
| Función de valor | Value function | Retorno esperado desde un estado |
| Valor de acción | Action value (Q) | Retorno esperado de un par estado-acción |
| Factor de descuento | Discount factor | Peso decreciente del futuro (γ) |
| Horizonte | Horizon | Número de pasos considerados |
| Episodio | Episode | Secuencia completa de vueltas del ciclo |
| Ecuación de Bellman | Bellman equation | Relación recursiva entre valores |
| Iteración de valor | Value iteration | Repetir la ecuación de optimalidad |
| Iteración de política | Policy iteration | Alternar evaluar y mejorar |
| Diferencia temporal | Temporal difference | Corrección con estimación del paso siguiente |
| Tasa de aprendizaje | Learning rate | Tamaño del paso de corrección (α) |
| Exploración | Exploration | Probar acciones menos conocidas |
| Explotación | Exploitation | Repetir lo que parece mejor |
| Política conectada | On-policy | Aprende de lo que realmente hace |
| Política desconectada | Off-policy | Aprende de lo que podría hacer u otra política |
| Gradiente de política | Policy gradient | Mejora directa de la política |
| Actor-crítico | Actor-critic | Política más función de valor |
| Muestreo por importancia | Importance sampling | Reponderación de datos de otra política |
| Línea base | Baseline | Referencia sencilla para comparar |
| Bandido | Bandit | Entorno de un solo estado |

## Al terminar podrás

- Describir un problema como un proceso de decisión de Markov, nombrando estados, acciones, transiciones, recompensas y descuento.
- Explicar con tus palabras qué es una política y qué es una función de valor, y distinguir V de Q.
- Escribir y resolver la ecuación de Bellman en un caso pequeño, a mano y con código.
- Distinguir iteración de valor, iteración de política, Monte Carlo y diferencias temporales por lo que necesitan y lo que aportan.
- Explicar la diferencia entre SARSA y Q-learning y prever cuándo darán políticas distintas.
- Reconocer el dilema entre exploración y explotación y comparar estrategias sencillas con varias semillas.
- Entender por qué la aproximación de funciones permite escalar y por qué puede desestabilizar.
- Describir la idea de gradiente de política y la función del crítico en actor-crítico.
- Explicar qué puede y qué no puede decirse al evaluar una política con datos de otra.
- Detectar una recompensa mal especificada y proponer una corrección.
- Plantear restricciones de seguridad y declarar los límites de un simulador.
- Comparar siempre un agente aprendido con políticas simples y reportar dispersión, no solo el mejor caso.

## El hilo entre las clases

Las diez primeras clases se pueden leer como una sola historia. Los estados y las acciones dicen qué ve y qué puede hacer el agente. Las recompensas dicen qué se busca. Un MDP junta todo eso. Una política es una manera de jugar, y Bellman da la forma de valorarla. Q-learning es la manera de aprender esa valoración sin conocer las reglas. Pero para aprender hay que explorar, y para no hacerse daño hay que cuidar la seguridad. Y, para no engañarse, hay que saber evaluar sin experimentar siempre.

Las diecisiete siguientes repiten ese recorrido con mayor detalle. El MDP se formaliza, el descuento se estudia en profundidad, las ecuaciones de Bellman se escriben con rigor. De ahí salen dos ramas. La rama que conoce el modelo, con iteración de valor y de política. Y la rama que no lo conoce, con Monte Carlo y diferencias temporales, que culminan en SARSA y Q-learning. Cuando los estados son demasiados, entra la aproximación de funciones, y de ella salen los gradientes de política y el actor-crítico.

Los últimos temas cierran el círculo con una lección de honestidad. Si no se puede interactuar libremente, se aprende offline y se evalúa de manera contrafactual, con los límites del soporte común. Si la recompensa está mal escrita, el agente optimizará lo equivocado. Si hay riesgos, se imponen restricciones. Y al final se compara siempre con una política simple, porque ese es el único modo de saber si todo el esfuerzo valió la pena.

Mirado desde el programa entero, B79 conecta con B26 en las cadenas de Markov, con B34 en las decisiones bajo incertidumbre y con B76 en el aprendizaje de modelos. Hacia adelante, prepara a B78 y B80, donde los agentes toman decisiones encadenadas con mayor autonomía y donde cada lección de exploración, recompensa y seguridad vuelve a importar.

## Debates abiertos y límites

El primer debate es el de la recompensa. Escribir qué se quiere es más difícil de lo que parece, y no hay una receta general. Hay enfoques que aprenden la recompensa a partir de preferencias o demostraciones, pero esos enfoques traen sus propios problemas. Este bloque solo señala la dificultad, no la resuelve.

El segundo es la eficiencia de muestras. Muchos métodos necesitan una cantidad enorme de experiencia en simulación. En el mundo real esa cantidad no está disponible, y de ahí el interés por el aprendizaje offline, con todas sus cautelas.

El tercero es la reproducibilidad. Los resultados de aprendizaje por refuerzo dependen de semillas, de detalles de implementación y de ajustes de hiperparámetros. Dos grupos pueden obtener resultados distintos con el mismo algoritmo. Por eso se insiste en reportar varias semillas y la dispersión.

El cuarto es la generalización. Una política entrenada en un entorno puede fracasar si cambian los detalles. Qué tanto se transfiere lo aprendido sigue siendo un tema de investigación.

El quinto es la seguridad. Aunque hay formulaciones con restricciones, ninguna garantiza que se hayan anticipado todos los riesgos. Cualquier uso fuera de un simulador exige análisis específico, supervisión humana y revisión independiente.

Un límite explícito de este bloque: todo el trabajo es sobre simuladores neutrales y sintéticos. No hay datos personales, ni conexiones con operadores, ni transacciones. Nada de lo aquí enseñado es una recomendación de apuesta, de inversión ni de conducta. En cuanto a la computación cuántica y la inteligencia artificial en general, ni una ni otra predicen sorteos genuinamente aleatorios. Cualquier afirmación en contrario debe tratarse como comercial hasta que se publique un experimento reproducible, con línea base clásica, y se pueda verificar con fuente primaria. Lo que no se ha consultado en línea se rotula como «consulta en línea no verificada».

Por último, el estado del temario. Las veintisiete clases tienen su temario revisado, pero ninguna del bloque está desarrollada, y ninguna se declara completa sin revisión humana independiente.

## Cómo estudiar el bloque

Una manera razonable es avanzar en tres vueltas. En la primera, lee las diez clases del núcleo sin detenerte en los detalles. El objetivo es obtener la imagen general: qué es un agente, qué es un valor, por qué existe el dilema de exploración.

En la segunda vuelta, vuelve a la cadena de cuatro estados y resuélvela tú mismo. Calcula a mano un paso de la ecuación de Bellman. Escribe el código de Q-learning, de unas veinte líneas, y ejecútalo con tres semillas. Anota cuánto cambian los resultados. Esa dispersión te enseñará más que cualquier explicación.

En la tercera vuelta, aborda las clases de profundización. Cuando una técnica nueva aparezca, plantea tres preguntas. ¿Necesita conocer el modelo? ¿Aprende durante el episodio o al final? ¿Qué pasa si los estados son demasiados? Con esas tres preguntas se ordenan casi todos los métodos.

Algunos hábitos ayudan. Trabaja siempre con un simulador pequeño que puedas entender completo. Fija las semillas y anótalas. Compara con una política aleatoria y con una regla escrita a mano. Dibuja el grafo del entorno antes de programar. Y cuando un resultado parezca demasiado bueno, sospecha de la recompensa o del simulador antes de celebrar.

Para repasar, usa la [autoevaluación del bloque](AUTOEVALUACION.md). Respóndela primero sin mirar, y solo después compara con las respuestas. Si fallas una pregunta, vuelve a la sección correspondiente de esta guía y busca la idea que se te escapó.

Un ritmo posible es de cuatro a seis sesiones por semana, de unos cuarenta y cinco minutos, con una clase por sesión. Si una clase se atasca, avanza y regresa después: el espiral del bloque permite volver a las ideas con otros ojos.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas, con honestidad, todo lo siguiente.

- Resuelves a mano la ecuación de Bellman en una cadena de tres o cuatro estados y compruebas el resultado con código.
- Explicas sin mirar qué significan estado, acción, recompensa, retorno, política, V y Q.
- Escribes un Q-learning mínimo, lo ejecutas con varias semillas y reportas media y dispersión.
- Comparas tu agente con una política aleatoria y con una regla fija, y dices con claridad si aporta algo.
- Explicas con un ejemplo por qué la exploración tiene un coste y cómo se controla.
- Describes la diferencia entre SARSA y Q-learning con un caso donde den políticas distintas.
- Explicas cuándo y por qué la evaluación con datos de otra política puede fallar.
- Detectas una recompensa mal escrita en un caso nuevo y propones una corrección.
- Respondes correctamente al menos ocho de las diez preguntas de la autoevaluación sin ayuda.
- Declaras, para cualquier resultado tuyo, si es teoría, simulación, experimento o afirmación comercial, y qué línea base se usó.

Y una última condición, de honestidad. Que el bloque esté cerrado para ti no significa que las clases estén desarrolladas ni revisadas: eso requiere trabajo y revisión humana independiente que el proyecto aún no ha hecho.

## Referencias

Las referencias son obras reales conocidas. No se dan páginas, DOI ni enlaces. Todo detalle bibliográfico debe confirmarse con la fuente: consulta en línea no verificada.

- Sutton, R. S. y Barto, A. G. *Reinforcement Learning: An Introduction*. Manual de referencia del campo; la segunda edición es de MIT Press. Consulta en línea no verificada.
- Puterman, M. L. *Markov Decision Processes: Discrete Stochastic Dynamic Programming*. Tratado riguroso sobre procesos de decisión de Markov. Consulta en línea no verificada.
- Bellman, R. *Dynamic Programming*. Obra clásica donde nace la programación dinámica que da nombre a las ecuaciones de Bellman. Consulta en línea no verificada.
- Watkins, C. J. C. H. y Dayan, P. «Q-learning», artículo de la revista *Machine Learning*. Introduce la convergencia del algoritmo. Consulta en línea no verificada.
- Bertsekas, D. P. y Tsitsiklis, J. N. *Neuro-Dynamic Programming*. Trata la aproximación de funciones en programación dinámica. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B78 IA avanzada](../B78/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B80 Agentes de investigación →](../B80/README.md)**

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
