<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 88 — Optimización cuántica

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

**[← B87 Algoritmos cuánticos](../B87/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B89 IA cuántica →](../B89/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 88 — Optimización cuántica](../../assets/diagramas/bloques/B88.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta muy concreta: ¿puede una máquina cuántica ayudarnos a elegir la mejor opción entre muchísimas posibles? Elegir la mejor opción es optimizar. Repartir turnos, escoger qué proyectos financiar con un presupuesto limitado, colorear un mapa o trazar una ruta son problemas de ese tipo. En todos hay un objetivo que queremos hacer lo más grande o lo más pequeño posible, y unas reglas que no podemos romper.

La parte difícil no suele ser entender el objetivo. La parte difícil es que el número de opciones crece a una velocidad enorme. Con 50 decisiones de sí o no, hay más de un billón de combinaciones, y con 100 decisiones el número tiene treinta y una cifras. Probarlas todas es imposible. Por eso existen los métodos inteligentes, y por eso se pregunta si la física cuántica ofrece un camino nuevo.

El bloque enseña tres cosas a la vez. La primera es el lenguaje: cómo escribir un problema de decisión como una función de variables binarias, que es lo que entienden QUBO e Ising. La segunda son los métodos: QAOA, el recocido cuántico o annealing, el VQE y los optimizadores híbridos, que reparten el trabajo entre un procesador cuántico y uno clásico. La tercera, y la más importante, es la honestidad: cómo comparar con un solver clásico, cómo medir la calidad de una solución y cómo evitar prometer una ventaja que nadie ha demostrado.

Conviene fijar desde ya cuatro palabras que usaremos con cuidado. **Teoría** es lo que se demuestra con matemáticas. **Simulación** es lo que se calcula en un ordenador corriente imitando un dispositivo cuántico. **Resultado experimental** es lo que se midió en un aparato real, con su ruido. **Afirmación comercial** es lo que dice un folleto. Son cuatro cosas distintas, y mezclarlas es el error más común del campo.

Una advertencia que se repite en todo el programa: ni la inteligencia artificial ni la computación cuántica predicen sorteos genuinamente aleatorios. Un sorteo bien hecho no tiene patrón que descubrir. Optimizar una decisión con reglas conocidas es otra cosa: ahí sí hay estructura que explotar, y de eso trata este bloque. Los ejemplos son siempre ficticios y sin datos personales.

Por último, el estado del trabajo. El temario de las 27 clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento es una guía de estudio que explica qué se aprende, cómo se conecta y cómo se comprueba. No debe leerse como una clase terminada ni como un contenido revisado por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

B88 pide tres bloques previos: [B31](../B31/README.md) (Optimización clásica), [B32](../B32/README.md) (Optimización discreta) y [B86](../B86/README.md) (Fundamentos cuánticos). Cada uno aporta una pieza distinta.

De B31 viene la idea de función objetivo, de mínimo y de óptimo local. Sabrás qué significa «bajar por una ladera» y por qué una ladera puede llevarte a un valle que no es el más profundo. De B32 vienen las variables enteras y binarias, las restricciones y los solvers exactos como CP-SAT. Sin eso no podrías formular un problema ni compararlo después con un método serio. De B86 vienen los cúbits, la superposición, la medición y los operadores, que son el material con el que se construyen QAOA, annealing y VQE.

La justificación del bloque lo dice así: la optimización cuántica exige formular problemas, medir calidad y comparar con solvers clásicos. Lo importante es el orden de las tres acciones. Primero formular, después medir, y solo entonces comparar. Si saltas a comparar sin haber formulado bien, la comparación no vale nada.

Piensa en una carrera entre dos corredores. Para que el resultado signifique algo, ambos deben recorrer el mismo circuito, con el mismo reloj y con las mismas reglas. Aquí el circuito es el problema, el reloj es el tiempo total de ejecución y las reglas son las restricciones. Este bloque te enseña a organizar esa carrera con justicia.

Después de B88 viene [B89](../B89/README.md) (IA cuántica), que mezcla aprendizaje automático con circuitos cuánticos. Allí reaparecen los circuitos con parámetros y el bucle de optimización clásica que aquí aprenderás con QAOA y VQE. Antes, en [B87](../B87/README.md) (Algoritmos cuánticos), se estudian los algoritmos con ventaja demostrada en otros terrenos, y eso sirve de contraste: no todo algoritmo cuántico es un optimizador, y no todo optimizador cuántico tiene ventaja probada.

## Antes de empezar

Necesitas tres cosas. La primera es soltura con álgebra básica: sumar términos, desarrollar un cuadrado y sustituir una variable por una expresión. La segunda es la noción de cúbit y de medición que ya viste en B86, es decir, que un cúbit mide 0 o 1 con cierta probabilidad. La tercera es haber visto en B32 qué es un problema con restricciones y qué hace un solver exacto.

No hace falta saber física avanzada. Cuando aparezca un hamiltoniano, lo presentaremos como lo que es para nuestro propósito: una función que asigna una energía a cada configuración, igual que el objetivo asigna un valor a cada decisión. Encontrar la energía más baja y encontrar el mínimo del objetivo son la misma tarea escrita en dos idiomas.

Los fragmentos de código son de Python puro y muy cortos. Sirven para comprobar números a mano, no para programar un ordenador cuántico real. Los ejemplos del bloque se verificaron con una simulación en un ordenador corriente, porque ejecutar en hardware cuántico real queda fuera del alcance de una guía de estudio. Lo recordaremos cada vez que importe.

Tres hábitos te ayudarán. El primero es escribir siempre el problema con palabras antes de usar símbolos: qué decido, qué quiero lograr y qué no puedo hacer. El segundo es calcular a mano casos de dos o tres variables, donde puedes listar todas las posibilidades. El tercero es preguntar en cada método: ¿contra qué lo comparo?

Una nota de notación. Las variables binarias se escriben con $x_i$ y valen 0 o 1. Las variables de espín, que aparecerán con Ising, se escriben con $s_i$ y valen $-1$ o $+1$. Cada símbolo nuevo se explica la primera vez. Los números decimales llevan coma en el texto y punto en el código.

## Mapa del bloque

El bloque tiene 27 clases en dos fases. La primera, el **núcleo conceptual**, tiene diez clases con los nombres de las grandes ideas: QUBO, Ising, QAOA, annealing, VQE, optimizadores híbridos, restricciones, comparación clásica, escalabilidad y ventaja cuántica. La segunda, **profundización y transferencia**, tiene diecisiete clases que bajan al detalle: cómo transformar problemas binarios en QUBO, cómo escribir hamiltonianos, cómo manejar penalizaciones, cómo pasar a hardware con embedding, cómo medir la brecha de optimalidad y cómo no prometer lo que no se ha probado.

El diagrama muestra cómo se apoyan las ideas. Las flechas significan «hace falta para entender a».

```mermaid
flowchart TD
  F[Formular el problema] --> Q[QUBO]
  Q --> I[Ising]
  Q --> R[Restricciones y penalizaciones]
  I --> QA[QAOA]
  I --> AN[Annealing]
  I --> V[VQE]
  R --> Q
  QA --> H[Optimizadores híbridos]
  V --> H
  AN --> EM[Embedding y conectividad]
  H --> RU[Ruido y muestreo]
  EM --> RU
  RU --> BR[Brecha de optimalidad]
  BR --> CC[Comparación con CP-SAT y heurísticas]
  CC --> CT[Costo total y benchmarks]
  CT --> VA[Ventaja cuántica con evidencia]
```

La primera figura es el mapa visual de las 27 clases, en el orden de estudio. La fila de arriba es el núcleo conceptual, en violeta, y las filas de abajo son la profundización, en azul. Cada tarjeta muestra el número de la clase y su nombre. Al mirarla notarás que la numeración de los identificadores salta (C01, C03, C05…) en la primera fase y avanza de uno en uno en la segunda. Es un detalle heredado del programa. No indica dificultad: manda la secuencia de estudio, que es el número «n.º» de cada tarjeta.

![Mapa de las 27 clases del bloque en dos fases](../../assets/diagrams/B88/01-mapa-de-clases.svg)

La segunda figura resume el método de trabajo de todo el bloque en seis pasos. Primero se formula el problema. Después se traduce a QUBO o a Ising. Luego se resuelve con un método cuántico o híbrido y se muestrean muchas soluciones. A continuación se validan, y por último se comparan. Fíjate en la vía verde de abajo: el solver clásico corre en paralelo, sobre el mismo problema, con la misma métrica y con el mismo tiempo. Sin esa vía, la conclusión no está permitida.

![Del problema a la evidencia: seis pasos y una línea base clásica en paralelo](../../assets/diagrams/B88/02-del-problema-a-la-evidencia.svg)

El mensaje de la figura es una regla de higiene. La conclusión que puedas escribir al final está limitada por lo que mostraron los pasos 5 y 6. Si el paso 5 no comprobó la factibilidad, no sabes si la solución es válida. Si el paso 6 no tuvo línea base, no sabes si es buena. Esa disciplina es el verdadero hilo del bloque.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B88-C01 — QUBO](B88-C01.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C03 — Ising](B88-C03.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C05 — QAOA](B88-C05.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C07 — Annealing](B88-C07.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C09 — VQE](B88-C09.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C11 — Optimizadores híbridos](B88-C11.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C13 — Restricciones](B88-C13.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C15 — Comparación clásica](B88-C15.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C17 — Escalabilidad](B88-C17.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C19 — Ventaja cuántica](B88-C19.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C21 — Transformación de problemas binarios a QUBO](B88-C21.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C22 — Hamiltonianos Ising](B88-C22.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C23 — Penalizaciones y factibilidad](B88-C23.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C24 — Mapeo de restricciones](B88-C24.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C25 — QAOA y circuitos alternantes](B88-C25.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C26 — Parámetros y optimización clásica](B88-C26.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C27 — Annealing cuántico y modelos físicos](B88-C27.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C28 — VQE y principio variacional](B88-C28.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C29 — Embedding y conectividad](B88-C29.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C30 — Ruido y muestreo de soluciones](B88-C30.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C31 — Brecha de optimalidad](B88-C31.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C32 — Comparación con CP-SAT](B88-C32.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C33 — Comparación con heurísticas clásicas](B88-C33.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C34 — Costo total de ejecución](B88-C34.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C35 — Benchmarks escalables](B88-C35.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C36 — Validación de soluciones](B88-C36.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
| [B88-C37 — No prometer ventaja cuántica sin evidencia](B88-C37.md) | 📝 ficha (por desarrollar) | B31, B32, B86 |
<!-- clases:fin -->

## Clase por clase

Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar. Lo que sigue describe lo que se estudia, no afirma que la clase esté escrita ni revisada.

### B88-C01 — QUBO

La pregunta es cómo escribir un problema de decisión de forma que una máquina distinta de un ordenador convencional pueda abordarlo. QUBO significa *Quadratic Unconstrained Binary Optimization*, es decir, optimización binaria cuadrática sin restricciones. La idea central es sencilla: tienes variables $x_i$ que valen 0 o 1, y un objetivo que es una suma de términos con una sola variable y términos con productos de dos variables. Se busca la combinación que da el valor mínimo.

Un ejemplo breve: en un grafo, cortar una arista cuesta $-1$ si sus extremos quedan en lados distintos. Eso se escribe con términos $-x_i - x_j + 2x_ix_j$. Lo que suele costar es aceptar que «sin restricciones» no significa que no haya reglas, sino que las reglas se meten dentro del objetivo como castigos. Conecta con Ising, que es su gemelo físico, con Restricciones y con la transformación de problemas binarios a QUBO.

### B88-C03 — Ising

La pregunta es qué es el modelo de Ising y por qué aparece en optimización. Viene de la física de los imanes: cada partícula tiene un espín que apunta arriba o abajo, y cada pareja de espines tiene una energía que depende de si coinciden. La idea central es que ese modelo es el mismo problema que QUBO con otro cambio de variables, $s_i = 2x_i - 1$, que convierte los 0 y 1 en $-1$ y $+1$.

El ejemplo breve: un sistema de tres espines con energías de pareja se parece a elegir lados de un grafo. Lo que cuesta es el vaivén entre las dos escrituras, porque las constantes y los coeficientes cambian de forma sutil. Conecta con QUBO, con los hamiltonianos Ising de la profundización y con el annealing, que es una máquina pensada para encontrar la energía mínima de un modelo así.

### B88-C05 — QAOA

La pregunta es cómo usar un circuito cuántico corto para buscar buenas soluciones. QAOA, *Quantum Approximate Optimization Algorithm*, prepara una superposición de todas las configuraciones y la modifica con dos operaciones que se alternan: una que mira el objetivo y otra que mezcla las configuraciones. Cada operación tiene un parámetro, que se ajusta desde un ordenador clásico.

El ejemplo breve: con una sola capa y un grafo de cuatro nodos, hay solo dos parámetros que afinar. Lo que cuesta es aceptar que no hay garantía de llegar al óptimo, sino una mejora sobre el azar. Conecta con Ising, con la clase de circuitos alternantes y con los optimizadores híbridos, porque el ajuste de parámetros es un bucle clásico.

### B88-C07 — Annealing

La pregunta es cómo encontrar el estado de energía mínima dejando que un sistema «se enfríe». El annealing, o recocido, imita lo que hace un metal al enfriarse despacio: sus átomos se acomodan en una configuración estable. La idea central es empezar con un sistema fácil de preparar y cambiarlo con lentitud hacia el que codifica nuestro problema.

El ejemplo breve: si el cambio es suficientemente lento, el sistema permanece en su estado de menor energía; si no lo es, puede quedarse atrapado en un valle poco profundo. Lo que cuesta es distinguir el recocido simulado, que es un algoritmo clásico, del recocido cuántico, que es un dispositivo físico. Conecta con Ising, con el embedding y con la comparación con heurísticas clásicas.

### B88-C09 — VQE

La pregunta es cómo estimar la energía más baja de un sistema con un circuito de parámetros ajustables. VQE, *Variational Quantum Eigensolver*, prepara un estado con un circuito, mide su energía media y cambia los parámetros para bajarla. La idea central es el principio variacional: la energía de cualquier estado de prueba nunca queda por debajo de la energía mínima real.

El ejemplo breve: con un solo cúbit y un ángulo se puede ver cómo la energía sube y baja al girar el parámetro y cómo su mínimo se acerca al valor exacto. Lo que cuesta es entender que el principio da una cota, no una garantía de acierto. Conecta con QAOA, que comparte el bucle de ajuste, y con la clase sobre VQE y principio variacional.

### B88-C11 — Optimizadores híbridos

La pregunta es cómo repartir el trabajo entre un procesador cuántico y uno clásico. Un optimizador híbrido usa el dispositivo cuántico para una parte pequeña, por ejemplo evaluar un circuito, y el ordenador corriente para el resto: elegir parámetros, dividir el problema o corregir la solución. La idea central es que casi toda aplicación actual es híbrida por necesidad.

El ejemplo breve: un problema grande se parte en trozos pequeños, cada trozo se resuelve con un método y el ordenador clásico recompone el resultado. Lo que cuesta es decidir qué parte del mérito corresponde a cada componente. Conecta con QAOA, VQE, la clase de parámetros y la de costo total de ejecución.

### B88-C13 — Restricciones

La pregunta es qué hacer cuando una solución no solo debe ser buena, sino también permitida. Una restricción es una regla que toda solución válida debe cumplir, como «elige exactamente dos» o «no superes el presupuesto». La idea central es que en QUBO las reglas se convierten en penalizaciones: términos que suman una cantidad positiva cuando se rompe la regla.

El ejemplo breve: para exigir que se elijan dos de cuatro elementos se añade $A(\sum x_i - 2)^2$, que vale cero solo si la cuenta es exacta. Lo que cuesta es elegir $A$: demasiado pequeño y se permiten soluciones prohibidas, demasiado grande y se aplana el objetivo. Conecta con penalizaciones y factibilidad, mapeo de restricciones y validación.

### B88-C15 — Comparación clásica

La pregunta es contra qué debemos medir a un método cuántico. La respuesta es: contra los mejores métodos clásicos razonables, ejecutados con el mismo esfuerzo. La idea central es la línea base. Sin ella, cualquier número parece un logro.

El ejemplo breve: si un método cuántico obtiene un corte de 3 en un grafo donde el máximo es 4, lo primero es preguntar cuánto obtiene una búsqueda local en menos de un segundo. Lo que cuesta es comparar con rivales débiles por comodidad. Conecta con CP-SAT, con las heurísticas clásicas, con el costo total y con la brecha de optimalidad.

### B88-C17 — Escalabilidad

La pregunta es qué pasa cuando el problema crece. Un método puede funcionar de maravilla con 10 variables y fallar con 1.000. La idea central es mirar cómo cambian el tiempo, la calidad y los recursos al aumentar el tamaño, y no quedarse con un solo punto.

El ejemplo breve: el número de configuraciones de $n$ variables binarias es $2^n$; con 20 variables son algo más de un millón y con 50 superan el billón. Lo que cuesta es separar el crecimiento del problema del crecimiento del dispositivo, que tiene un número limitado de cúbits y de conexiones. Conecta con embedding, ruido, benchmarks escalables y ventaja cuántica.

### B88-C19 — Ventaja cuántica

La pregunta es cuándo podemos decir que una máquina cuántica es realmente mejor que una clásica. La idea central es que «ventaja» exige una tarea definida, una métrica, un rival clásico fuerte y una medición honesta del costo total. Un resultado en un problema hecho a medida para el dispositivo no demuestra ventaja general.

El ejemplo breve: distinguir una ventaja teórica en el peor caso, una ventaja observada en un caso concreto y un anuncio comercial. Lo que cuesta es resistir las frases llamativas. Conecta con Comparación clásica, con No prometer ventaja sin evidencia y con el cierre del bloque.

### B88-C21 — Transformación de problemas binarios a QUBO

La pregunta es cómo convertir un problema de decisión corriente en un QUBO paso a paso. La idea central es una receta: definir las variables binarias, escribir el objetivo, traducir cada regla a una penalización cuadrática y sumar todo en una única expresión. Después se ordenan los coeficientes en una matriz.

El ejemplo breve: el corte máximo de un grafo de cuatro nodos y cinco aristas da una matriz con coeficientes $-3$, $-2$, $-3$, $-2$ en la diagonal y $+2$ en las cinco aristas. Lo que cuesta es no perder términos al desarrollar los cuadrados. Conecta con QUBO, Restricciones y Penalizaciones, y con Validación de soluciones.

### B88-C22 — Hamiltonianos Ising

La pregunta es cómo escribir el objetivo como un operador que mide energía. Un hamiltoniano es una función que da la energía de cada configuración. En Ising tiene la forma de una suma de campos sobre cada espín y de acoplamientos entre parejas. La idea central es que cada configuración tiene un valor y el problema es hallar el más bajo.

El ejemplo breve: el corte del grafo anterior corresponde a la suma de productos $s_is_j$ sobre sus aristas; con cinco aristas y un corte de cuatro la energía es $-3$. Lo que cuesta es no confundir la energía con el objetivo original, porque difieren por un factor y una constante. Conecta con Ising, QAOA y annealing.

### B88-C23 — Penalizaciones y factibilidad

La pregunta es cuánto castigar a las soluciones prohibidas. La idea central es que el peso de la penalización debe ser lo bastante grande para que romper la regla nunca compense, y lo bastante pequeño para no tapar el objetivo. Una solución es factible si cumple todas las reglas.

El ejemplo breve: con cuatro elementos de valor 5, 4, 3 y 1 y la regla «elige exactamente dos», un peso de 2 elige tres elementos y viola la regla, mientras que un peso de 4 elige los dos mejores. Lo que cuesta es que el peso adecuado depende de la escala del objetivo. Conecta con Restricciones, Mapeo de restricciones y Validación.

### B88-C24 — Mapeo de restricciones

La pregunta es cómo se traduce cada tipo de regla. Hay reglas de igualdad, de «como máximo» y de exclusión, y cada una tiene su plantilla. La idea central es que las desigualdades piden variables auxiliares, que añaden tamaño al problema.

El ejemplo breve: «no elegir a la vez A y B» se castiga con $A_{pen}\,x_Ax_B$, un solo término. En cambio, «gastar a lo sumo un presupuesto» necesita variables extra que absorben la holgura. Lo que cuesta es el aumento del número de variables. Conecta con Penalizaciones y factibilidad, Embedding y Escalabilidad.

### B88-C25 — QAOA y circuitos alternantes

La pregunta es cómo es por dentro el circuito de QAOA y qué cambia al añadir capas. Cada capa aplica primero una fase que depende del objetivo, controlada por un ángulo $\gamma$, y luego una mezcla, controlada por un ángulo $\beta$. La idea central es que más capas dan más libertad, pero también más parámetros y más ruido.

El ejemplo breve: en el grafo de cuatro nodos, con una capa, los mejores ángulos hallados por rejilla dan una probabilidad de 0,318 de medir un corte óptimo, frente a 0,125 del azar. Lo que cuesta es que más capas no garantizan mejores resultados en un dispositivo ruidoso. Conecta con QAOA, Parámetros y Ruido.

### B88-C26 — Parámetros y optimización clásica

La pregunta es cómo se eligen los ángulos del circuito. Se usa un optimizador clásico que prueba valores, mide el resultado y ajusta. La idea central es que el paisaje de valores tiene valles falsos y zonas planas, y que cada evaluación cuesta muchas repeticiones del circuito.

El ejemplo breve: recorrer una rejilla de ángulos con 60 valores por parámetro exige 3.600 evaluaciones, y eso ya es costoso en un dispositivo real. Lo que cuesta es aceptar que el optimizador forma parte del método y debe contarse en el costo. Conecta con QAOA, VQE y Costo total.

### B88-C27 — Annealing cuántico y modelos físicos

La pregunta es cómo funciona físicamente el recocido cuántico. Se parte de un sistema con un campo que mantiene todas las configuraciones en superposición y se reduce ese campo mientras crece el término que codifica el problema. La idea central es el teorema adiabático: si el cambio es lo bastante lento respecto a la separación mínima de energías, el sistema sigue en su estado fundamental.

El ejemplo breve: una separación pequeña obliga a un recorrido largo. Lo que cuesta es que los dispositivos reales no son ideales y operan con ruido y a temperatura finita. Conecta con Annealing, Ising y Embedding.

### B88-C28 — VQE y principio variacional

La pregunta es por qué el VQE siempre da una cota superior de la energía mínima. Porque cualquier estado de prueba es una mezcla de los estados propios, y esa mezcla no puede tener menos energía que el más bajo. La idea central es que el error del VQE es siempre por exceso.

El ejemplo breve: con la energía $E(\theta)=\cos\theta+0{,}5\sin\theta$ de un cúbit, el mejor ángulo da $-1{,}1180$, igual al valor exacto $-\sqrt{1{,}25}$. Lo que cuesta es que un circuito demasiado simple no puede alcanzar el mínimo. Conecta con VQE, Parámetros y Ruido.

### B88-C29 — Embedding y conectividad

La pregunta es cómo encajar un problema en un chip cuyos cúbits no están todos conectados con todos. Embedding significa asignar cada variable del problema a uno o varios cúbits físicos, de modo que cada interacción necesaria tenga un camino. La idea central es que una variable puede ocupar una cadena de cúbits que se obligan a coincidir.

El ejemplo breve: un problema con conexiones entre todas las parejas puede necesitar muchos más cúbits que variables. Lo que cuesta es que las cadenas se rompen y añaden error. Conecta con Annealing cuántico, Escalabilidad y Ruido.

### B88-C30 — Ruido y muestreo de soluciones

La pregunta es qué hacemos con un resultado que sale distinto cada vez. Un dispositivo cuántico no devuelve una respuesta, sino una muestra de configuraciones. La idea central es repetir muchas veces y quedarse con la mejor, y estimar cuántas repeticiones hacen falta.

El ejemplo breve: si la probabilidad de obtener un óptimo en una ejecución es 0,318, con 5 repeticiones la probabilidad de verlo al menos una vez sube a 0,852. Lo que cuesta es que el ruido cambia esas probabilidades en el dispositivo real. Conecta con QAOA, Embedding y Brecha de optimalidad.

### B88-C31 — Brecha de optimalidad

La pregunta es qué tan lejos queda una solución del óptimo. La brecha se mide como la diferencia relativa entre el valor obtenido y el mejor valor conocido o la mejor cota. La idea central es que sin una cota fiable la brecha solo es una estimación.

El ejemplo breve: con un corte hallado de 3 y un máximo de 4, la brecha es $(4-3)/4 = 0{,}25$, o sea 25 %. Lo que cuesta es conseguir el óptimo para comparar en problemas grandes. Conecta con Comparación con CP-SAT, Validación y Benchmarks.

### B88-C32 — Comparación con CP-SAT

La pregunta es cómo medirse con un solver exacto moderno. CP-SAT es un solver de programación con restricciones que combina búsqueda y razonamiento lógico. La idea central es que, a menudo, resuelve y demuestra el óptimo en problemas pequeños y medianos, y entrega una cota en los grandes.

El ejemplo breve: se formula el mismo problema para ambos y se compara el valor, la cota y el tiempo. Lo que cuesta es darle al solver clásico el mismo esfuerzo de ajuste que al cuántico. Conecta con Comparación clásica, Brecha y Costo total.

### B88-C33 — Comparación con heurísticas clásicas

La pregunta es qué pasa frente a métodos rápidos que no garantizan el óptimo. Entre ellos están la búsqueda local, el recocido simulado y los algoritmos voraces. La idea central es que a menudo son muy competitivos y muy baratos.

El ejemplo breve: una búsqueda local que cambia un nodo de lado si mejora el corte suele alcanzar buenas soluciones en milisegundos. Lo que cuesta es elegir heurísticas fuertes y no caricaturas. Conecta con Annealing, Comparación con CP-SAT y Benchmarks.

### B88-C34 — Costo total de ejecución

La pregunta es qué hay que contar para saber cuánto cuesta una solución. No solo el tiempo del circuito, sino la preparación, la traducción, el embedding, las repeticiones, la espera en cola, el ajuste de parámetros y la validación. La idea central es el tiempo de punta a punta.

El ejemplo breve: un circuito que dura microsegundos puede necesitar miles de repeticiones y horas de ajuste. Lo que cuesta es incluir costos que un folleto omite. Conecta con Parámetros, Híbridos y Ventaja cuántica.

### B88-C35 — Benchmarks escalables

La pregunta es cómo diseñar pruebas justas. Un benchmark es un conjunto de problemas con tamaño creciente, semillas fijas y reglas claras. La idea central es medir una familia de instancias, no una sola, y repetir con semillas distintas.

El ejemplo breve: generar grafos de 10, 20, 40 y 80 nodos con semillas fijas y medir la brecha media de cada método. Lo que cuesta es evitar instancias hechas a medida. Conecta con Escalabilidad, Brecha y Ventaja cuántica.

### B88-C36 — Validación de soluciones

La pregunta es cómo sabemos que una solución es buena y válida. Se comprueba, con código sencillo e independiente, que cumple todas las restricciones y que su valor objetivo es el que se afirma. La idea central es no fiarse de la energía del modelo, sino recalcular en el problema original.

El ejemplo breve: una cadena de bits con energía muy baja puede violar una regla si la penalización era débil. Lo que cuesta es hacerlo siempre. Conecta con Penalizaciones, Brecha y Comparación con CP-SAT.

### B88-C37 — No prometer ventaja cuántica sin evidencia

La pregunta es cómo comunicar resultados sin exagerar. La idea central es separar con claridad teoría, simulación, experimento y publicidad, y declarar qué se comparó, con qué rival y con qué costo. Una conclusión debe ser tan fuerte como la evidencia, y no más.

El ejemplo breve: «el dispositivo halló la solución más rápido» no dice nada si no se indica contra qué solver, en qué instancias y con qué ajuste. Lo que cuesta es resistir la presión de las frases llamativas. Conecta con toda la fase de comparación y con el cierre del bloque.

## Conceptos clave paso a paso

### De una decisión a una cadena de bits

Todo empieza por convertir decisiones en ceros y unos. Si hay que elegir qué proyectos se financian, cada proyecto recibe una variable $x_i$: vale 1 si se financia y 0 si no. Una solución completa es entonces una cadena de bits, por ejemplo 1010 para cuatro proyectos. Con $n$ proyectos hay $2^n$ cadenas posibles.

Esta traducción parece trivial, pero es la puerta de entrada a todo el bloque. Un problema con variables que no son binarias, como una cantidad entre 0 y 7, se escribe con tres bits. Un problema de asignar tareas a personas se escribe con una variable por cada pareja posible. Cuanto mejor sea la traducción, más corto y más limpio será lo que venga después.

### Qué significa «cuadrática» en QUBO

Un objetivo es cuadrático cuando como máximo multiplica dos variables entre sí. Se escribe

$$f(x)=\sum_i a_i x_i+\sum_{i<j} b_{ij}x_ix_j$$

donde $a_i$ es el coste de activar la variable $i$ y $b_{ij}$ es el efecto conjunto de activar a la vez $i$ y $j$. Si $b_{ij}$ es positivo, juntar las dos variables sale caro. Si es negativo, sale barato. Como $x_i$ vale 0 o 1, se cumple $x_i^2 = x_i$, así que los términos lineales pueden esconderse en la diagonal de una matriz. Por eso se habla de «la matriz Q».

La limitación es clara: no todo problema es cuadrático. Cuando aparece un producto de tres variables, hay que bajarlo con variables auxiliares. Eso agranda el problema y es una de las razones por las que el tamaño nominal engaña.

### De QUBO a Ising

El modelo de Ising usa espines $s_i$ que valen $-1$ o $+1$. La conversión es $x_i=(1+s_i)/2$. Basta sustituir y ordenar. El resultado tiene un término de interacción $J_{ij}s_is_j$, un término de campo $h_is_i$ y una constante que no cambia cuál es la mejor solución, solo el valor de referencia.

Piensa en dos escalas de la misma regla: una en centímetros y otra en pulgadas. Cambia el número, no la longitud. QUBO e Ising miden lo mismo con unidades distintas. Se usa uno u otro según el aparato: los dispositivos de recocido y los circuitos cuánticos hablan en espines.

### El hamiltoniano como tabla de energías

Un hamiltoniano, en este contexto, es una forma de dar una energía a cada configuración. Para $n$ espines hay $2^n$ configuraciones y, por tanto, $2^n$ energías. Resolver el problema es encontrar la configuración de energía mínima, llamada estado fundamental.

La diferencia con un objetivo clásico es que en el mundo cuántico el hamiltoniano es un operador que actúa sobre estados en superposición. Para nuestro uso, basta saber que el operador de optimización es diagonal: su valor en cada configuración es justo el valor del objetivo. Por eso medir el estado da configuraciones con probabilidades que dependen de cuán bien está preparado el estado.

### QAOA: alternar «mirar» y «mezclar»

QAOA parte de una superposición uniforme, en la que todas las configuraciones tienen la misma probabilidad. Después repite dos pasos. El primero, la **fase**, da a cada configuración un giro que depende de su valor objetivo, con un ángulo $\gamma$. El segundo, la **mezcla**, hace que las configuraciones intercambien amplitud entre sí, con un ángulo $\beta$. Al final se mide.

Una imagen útil, con sus límites: es como remover un líquido con densidades distintas. La fase marca qué es bueno y qué es malo, y la mezcla evita que el sistema se quede quieto. La analogía falla en un punto: aquí no hay una física real de fluidos, sino interferencia de amplitudes, y esa interferencia puede ayudar o perjudicar según los ángulos.

### Annealing: bajar la energía cambiando el sistema despacio

En el annealing cuántico se parte de un hamiltoniano sencillo, cuyo estado de mínima energía es fácil de preparar, y se cambia gradualmente hacia el hamiltoniano del problema. Si el cambio es lo bastante lento, el sistema acaba en el estado de mínima energía del problema. Si es demasiado rápido, termina en un estado excitado, es decir, en una solución peor.

Hay que distinguir tres cosas que suelen mezclarse. El recocido simulado es un algoritmo clásico que imita el enfriamiento con números aleatorios. El recocido cuántico ideal es el modelo teórico. El recocido en hardware real es un aparato con ruido, temperatura finita y conectividad limitada. Los tres tienen nombres parecidos y propiedades diferentes.

### VQE y el principio variacional

El VQE prepara un estado con un circuito que depende de ángulos, mide su energía y cambia los ángulos. Su garantía es una cota: la energía que mide nunca es menor que la energía mínima real. Por eso el error siempre es por arriba. Bajar la energía medida acerca el resultado al valor exacto, pero no asegura llegar.

La forma del circuito, llamada ansatz, limita lo que se puede alcanzar. Un circuito pequeño es fácil de ajustar y de ejecutar, pero puede no contener el estado óptimo. Uno grande contiene más estados, pero es más difícil de ajustar y más sensible al ruido. Es un equilibrio, no una receta.

### El bucle híbrido

Tanto QAOA como VQE usan un bucle: el procesador cuántico evalúa un circuito con ciertos ángulos, el ordenador clásico mira el resultado y propone ángulos nuevos. El bucle se repite hasta que mejora poco. Cada evaluación exige repetir el circuito muchas veces para estimar una media, porque cada medición da solo un resultado puntual.

Aquí aparece un hecho incómodo: el tiempo de un bucle híbrido depende de cuántas evaluaciones se hacen, cuántas repeticiones cuesta cada una y cuánto tardan las comunicaciones. Un circuito muy rápido puede estar rodeado de mucho tiempo de espera.

### Penalizaciones y factibilidad

Como QUBO no admite reglas aparte, las reglas se incorporan como castigos. Para «elige exactamente $k$ elementos» se añade $A\left(\sum_i x_i-k\right)^2$. Ese término vale 0 si la cuenta es correcta y crece cuando no lo es. $A$ es el peso de la penalización.

La regla práctica es que $A$ debe ser mayor que la mayor ganancia que se obtendría rompiendo la regla en una unidad. Un $A$ enorme parece seguro, pero aplasta las diferencias reales del objetivo y vuelve el problema difícil de resolver para un dispositivo con precisión limitada. Además, una solución con baja energía no es necesariamente factible; por eso la validación posterior es obligatoria.

### Embedding: del problema al chip

Un dispositivo real tiene un número limitado de cúbits y cada uno se conecta solo con algunos vecinos. Si el problema pide una interacción entre dos variables que no están conectadas, se construye una cadena de cúbits que representan la misma variable y se les obliga a tomar el mismo valor. A esa tarea se le llama embedding.

El resultado práctico es que un problema de $n$ variables puede ocupar bastantes más de $n$ cúbits. Y las cadenas pueden «romperse» si sus cúbits dan valores distintos, lo que obliga a repararlas con una regla de decisión. Todo esto es costo y es error que un anuncio con «miles de cúbits» no menciona.

### Brecha de optimalidad y línea base

La brecha mide cuánto falta para el mejor valor. Si $f^\*$ es el mejor valor conocido o la mejor cota y $f$ es el valor obtenido, en un problema de maximizar la brecha relativa es $(f^\*-f)/f^\*$. Una brecha del 0 % significa que se alcanzó el mejor valor conocido.

La línea base es el rival contra el que se mide. Debe ser un método clásico razonable, con el mismo problema, el mismo tiempo y el mismo cuidado en el ajuste. Una buena práctica es incluir siempre tres referencias: una solución aleatoria, una heurística sencilla y un solver exacto cuando sea posible. Con ellas se puede ubicar el resultado cuántico en una escala real.

## Ejemplos guiados

Los números de estos ejemplos se calcularon ejecutando código antes de escribirlos. Son simulaciones en un ordenador corriente: no se usó ningún dispositivo cuántico real. Sigue cada paso a mano y compara al final.

### Ejemplo 1: corte máximo, de grafo a QUBO y a Ising

Tomamos un grafo ficticio de cuatro nodos, numerados de 0 a 3, con cinco aristas: 0-1, 1-2, 2-3, 3-0 y 0-2. Un corte reparte los nodos en dos grupos, y su valor es el número de aristas cuyos extremos quedan en grupos distintos. Queremos el corte máximo.

Paso 1: cada nodo tiene una variable $x_i$ que vale 0 si va al grupo A y 1 si va al grupo B. Una arista $(i,j)$ queda cortada cuando $x_i\ne x_j$, y eso se expresa con $x_i+x_j-2x_ix_j$, que vale 1 si difieren y 0 si coinciden.

Paso 2: como QUBO minimiza, se cambia el signo. El objetivo es la suma sobre aristas de $-x_i-x_j+2x_ix_j$. Al sumar, cada nodo acumula $-1$ por cada arista que lo toca. Los nodos 0 y 2 tocan tres aristas, y los nodos 1 y 3 tocan dos. Entonces la diagonal es $-3$, $-2$, $-3$, $-2$ y cada arista aporta $+2$ fuera de la diagonal.

Paso 3: se revisan las 16 cadenas de bits. El mejor corte es 4, y solo lo logran las cadenas 0101 y 1010. El valor mínimo del QUBO es $-4$, igual al corte con signo cambiado, y eso coincide en las 16 cadenas.

Paso 4: con $s_i=2x_i-1$ cada arista aporta $s_is_j$ a la energía, y el corte vale $(5-H)/2$, donde $H$ es la suma de $s_is_j$ sobre las aristas y 5 es el número de aristas. Con corte 4, $H=-3$, que es el mínimo. Un corte aleatorio tiene valor medio 2,5, porque cada arista se corta con probabilidad un medio; el óptimo, 4, está bastante por encima.

```python
import itertools
E=[(0,1),(1,2),(2,3),(3,0),(0,2)]
cut=lambda x:sum(x[i]!=x[j] for i,j in E)
vals={x:cut(x) for x in itertools.product([0,1],repeat=4)}
print(max(vals.values()), sum(vals.values())/16)  # 4 2.5
```

### Ejemplo 2: el peso de la penalización decide si la solución es válida

Hay cuatro elementos con valores 5, 4, 3 y 1. Se quiere elegir exactamente dos para maximizar el valor total. En forma de minimización, el objetivo es $-\sum v_ix_i + A(\sum x_i-2)^2$.

Paso 1: sin penalización, el óptimo elegiría los cuatro elementos, con valor 13, porque todos suman y no hay límite. Eso viola la regla de elegir dos.

Paso 2: pasar de dos a tres elementos añade el elemento de valor 3 y cuesta $A\cdot 1^2=A$. Conviene romper la regla mientras $3 > A$. Por tanto el umbral es $A=3$.

Paso 3: se comprueba con la enumeración completa. Con $A=2$ el mínimo se alcanza en 1110, que elige tres elementos y no es factible. Con $A=3$ hay empate entre elegir dos y elegir tres, ambos con valor $-9$. Con $A=4$ y con $A=6$ el mínimo es 1100: se eligen los dos mejores, con valor 9, y se cumple la regla.

Lección: el peso mínimo es el que supera la ganancia de romper la regla, y en este caso no es una casualidad numérica sino una cuenta directa. Y la solución de $A=2$ habría parecido «excelente» si solo se mirara la energía.

```python
import itertools
v=[5,4,3,1]
for A in (2,3,4):
    f=lambda x:-sum(a*b for a,b in zip(v,x))+A*(sum(x)-2)**2
    print(A,min(itertools.product([0,1],repeat=4),key=f))
```

### Ejemplo 3: QAOA con una capa sobre el mismo grafo, simulado

Se simuló, en Python puro, un circuito QAOA de una capa para el grafo del ejemplo 1. Se parte de la superposición uniforme de las 16 cadenas. La fase multiplica cada cadena por $e^{-i\gamma C}$, donde $C$ es el valor del corte. La mezcla aplica a cada cúbit un giro $e^{-i\beta X}$ con la compuerta $X$ que invierte un bit.

Paso 1: se recorre una rejilla de 60 por 60 valores de $\gamma$ entre 0 y $2\pi$ y de $\beta$ entre 0 y $\pi$. Eso son 3.600 evaluaciones, y cada una sale de calcular las probabilidades y promediar el corte.

Paso 2: la mejor pareja de la rejilla fue $\gamma\approx0{,}52$ y $\beta\approx1{,}88$. Con ella, el corte esperado es 3,23, frente a 2,5 del azar y 4 del óptimo. Esa razón de aproximación es $3{,}23/4\approx0{,}81$.

Paso 3: la probabilidad de medir una de las dos cadenas óptimas es 0,318, frente a $2/16=0{,}125$ del azar. Es una mejora, y es una cantidad que se puede medir.

Paso 4: como cada ejecución da una cadena distinta, se repite. La probabilidad de ver el óptimo al menos una vez en $k$ ejecuciones es $1-(1-0{,}318)^k$. Con $k=1$ es 0,318; con $k=5$, 0,852; con $k=10$, 0,978; con $k=20$, 0,9995.

Paso 5, y el más importante: este grafo tiene 16 configuraciones. Una enumeración completa tarda una fracción de milisegundo. La simulación demuestra que el método funciona en una versión ideal y sin ruido, y no dice nada sobre ventaja. Es teoría y simulación, no experimento ni evidencia de rendimiento.

### Ejemplo 4: el principio variacional con un cúbit

Se toma el hamiltoniano ficticio $H=Z+0{,}5X$, donde $Z$ y $X$ son las operaciones básicas de un cúbit, y un estado de prueba que depende de un ángulo $\theta$. La energía media del estado resulta ser $E(\theta)=\cos\theta+0{,}5\sin\theta$.

Paso 1: se calcula la energía mínima exacta. Es $-\sqrt{1+0{,}5^2}=-\sqrt{1{,}25}\approx-1{,}1180$.

Paso 2: se prueba $\theta=0$ y la energía vale 1. Con $\theta=\pi/2$ vale 0,5; con $\theta=\pi$ vale $-1$; con $\theta=3\pi/2$ vale $-0{,}5$. Todas quedan por encima de $-1{,}1180$, como exige el principio.

Paso 3: se barre el ángulo en 3.600 pasos. El mínimo observado es $-1{,}1180$ en $\theta\approx3{,}61$ radianes. En este caso el circuito de un solo ángulo contiene el estado óptimo, así que el VQE llega al valor exacto.

Lección: el principio variacional da una cota, y llegar al mínimo depende de que el circuito sea lo bastante rico. Con un hamiltoniano más complejo, el mismo circuito podría quedarse arriba.

### Ejemplo 5: brecha y comparación con una base clásica

Supón que un método devuelve un corte de 3 en el grafo del ejemplo 1, cuyo óptimo es 4.

Paso 1: la brecha es $(4-3)/4=0{,}25$, es decir, 25 %. Un corte aleatorio medio es 2,5, con brecha de 37,5 %. Entonces el método mejora el azar, y todavía se queda lejos.

Paso 2: se pregunta qué haría una búsqueda local. Partiendo de una asignación cualquiera, cambia un nodo de lado si el corte sube. En un grafo así de pequeño esto llega al óptimo casi siempre en pocos pasos.

Paso 3: se pregunta qué haría un solver exacto, y la respuesta es que prueba el óptimo en un tiempo imperceptible.

Conclusión honesta: en este tamaño, ningún método cuántico puede mostrar ventaja, porque el rival clásico es instantáneo y exacto. La pregunta interesante empieza en tamaños donde el rival clásico se fatiga, y ahí hay que medir con cuidado, con instancias variadas y con todo el costo contado.

### Ejemplo 6: cuántas configuraciones hay y por qué importa

El número de configuraciones de $n$ variables binarias es $2^n$. Con $n=20$ son 1.048.576. Con $n=50$ son 1.125.899.906.842.624. Con $n=100$ son 1.267.650.600.228.229.401.496.703.205.376.

Estos números explican por qué la enumeración deja de servir, pero no explican nada sobre ventaja cuántica. Muchos problemas con millones de variables se resuelven bien con solvers clásicos que no enumeran: usan cotas, poda y estructura. Por eso «hay muchísimas combinaciones» no es un argumento a favor de ningún método. Lo que cuenta es qué tan bien se comporta cada método en las instancias reales.

## Errores frecuentes y malentendidos

**«QUBO es un problema sin reglas».** No: «sin restricciones» significa que las reglas están dentro del objetivo como penalizaciones. Olvidarlo lleva a creer que una energía baja es una solución válida.

**«Una energía baja es una buena solución».** Solo lo es si la penalización es suficiente. Siempre hay que recalcular el valor y revisar las reglas en el problema original, como en el ejemplo 2.

**«Con más capas, QAOA siempre mejora».** En teoría ideal, más capas permiten más. En un dispositivo con ruido, cada capa añade error. La mejora no es automática.

**«El recocido cuántico y el recocido simulado son lo mismo».** Se parecen en la idea, pero uno es un algoritmo clásico y el otro, un proceso físico. Comparar con el segundo es una obligación, no un adorno.

**«El VQE encuentra siempre la energía mínima».** Da una cota superior, y llega al mínimo solo si el circuito puede representarlo y el optimizador no se atasca.

**«Un solo resultado demuestra algo».** Un método con un ajuste favorable en una sola instancia no dice nada general. Hacen falta familias de instancias, semillas variadas y repeticiones.

**«El tiempo del circuito es el tiempo de la solución».** El costo total incluye traducción, embedding, repeticiones, ajuste, espera y validación.

**«Comparar con un solver clásico sin ajustar es comparar».** Si el rival clásico corre con parámetros por defecto y el cuántico se ajustó durante días, la comparación no es justa.

**«Más cúbits significa más potencia».** El número de cúbits importa menos que su calidad, su conectividad y el ruido. Un chip con muchos cúbits poco conectados puede resolver problemas más pequeños que uno con menos cúbits mejor conectados.

**«La IA o un ordenador cuántico pueden predecir un sorteo».** No pueden. Un sorteo genuinamente aleatorio no tiene un patrón que explotar. Optimizar con reglas conocidas es un problema distinto y legítimo.

## Glosario bilingüe

- **Optimización / optimization**: elegir la mejor opción según un objetivo y unas reglas.
- **Función objetivo / objective function**: la cantidad que se quiere minimizar o maximizar.
- **Restricción / constraint**: regla que toda solución válida debe cumplir.
- **Solución factible / feasible solution**: solución que cumple todas las restricciones.
- **QUBO / quadratic unconstrained binary optimization**: optimización binaria cuadrática sin restricciones explícitas.
- **Modelo de Ising / Ising model**: modelo de espines con energía de pares y de campo.
- **Espín / spin**: variable que toma el valor $-1$ o $+1$.
- **Hamiltoniano / Hamiltonian**: operador que asigna una energía a cada configuración.
- **Estado fundamental / ground state**: configuración de energía mínima.
- **QAOA / quantum approximate optimization algorithm**: algoritmo de circuitos con fases y mezclas alternadas.
- **Recocido cuántico / quantum annealing**: método que cambia lentamente un sistema físico para llegar al estado fundamental del problema.
- **Recocido simulado / simulated annealing**: algoritmo clásico inspirado en el enfriamiento de un metal.
- **VQE / variational quantum eigensolver**: método que ajusta un circuito para bajar una energía medida.
- **Principio variacional / variational principle**: la energía de un estado de prueba nunca queda por debajo del mínimo real.
- **Ansatz**: forma elegida del circuito de prueba.
- **Optimizador híbrido / hybrid optimizer**: método que reparte el trabajo entre procesador cuántico y clásico.
- **Penalización / penalty**: término que castiga las soluciones que rompen una regla.
- **Embedding / minor embedding**: asignación de variables del problema a cúbits del chip.
- **Cadena / chain**: grupo de cúbits físicos que representan una misma variable.
- **Brecha de optimalidad / optimality gap**: diferencia relativa entre la solución y el mejor valor o cota.
- **Línea base / baseline**: método de referencia contra el que se compara.
- **CP-SAT**: solver clásico de programación con restricciones y satisfacibilidad.
- **Heurística / heuristic**: método rápido que no garantiza el óptimo.
- **Ventaja cuántica / quantum advantage**: superioridad demostrada de un método cuántico sobre los mejores clásicos en una tarea definida.
- **Benchmark / benchmark**: conjunto de problemas y reglas para comparar métodos.
- **Muestreo / sampling**: obtención de muchas configuraciones repetidas del mismo dispositivo.

## Al terminar podrás

- Traducir un problema de decisión con variables de sí o no a un objetivo cuadrático y escribir su matriz.
- Pasar de QUBO a Ising y viceversa, y explicar qué cambia y qué no.
- Describir con tus palabras cómo funcionan QAOA, el recocido cuántico y el VQE, y qué limita a cada uno.
- Incorporar restricciones como penalizaciones, elegir un peso razonable y comprobar la factibilidad de la solución.
- Explicar por qué el embedding y el ruido aumentan el costo y reducen la calidad.
- Calcular una brecha de optimalidad y estimar cuántas repeticiones hacen falta para ver una buena solución.
- Diseñar una comparación justa con CP-SAT y con heurísticas clásicas, contando el costo total.
- Distinguir teoría, simulación, experimento y afirmación comercial, y redactar una conclusión que no exceda la evidencia.

## El hilo entre las clases

El bloque tiene una columna vertebral: formular, traducir, resolver, validar, comparar. Las primeras clases enseñan a traducir: QUBO, Ising, restricciones. Las intermedias enseñan a resolver con tres familias de método: QAOA y VQE, que usan circuitos, y el annealing, que usa un sistema físico. Las finales enseñan a juzgar: brecha, solvers y heurísticas clásicas, costo y benchmarks.

El hilo se ve con claridad en un ejemplo. Un problema de asignación se formula, se escribe como QUBO (clases de QUBO y de transformación), se le añaden penalizaciones (restricciones y mapeo), se pasa a Ising (hamiltonianos) y se resuelve con QAOA o con annealing, que necesita embedding. De la ejecución salen muestras con ruido, que se validan en el problema original. La brecha se mide contra CP-SAT y contra una búsqueda local, y se suma el costo total de punta a punta. Solo entonces se escribe una conclusión.

Otra conexión es con bloques vecinos. Las ideas de óptimo local de B31 explican por qué el recocido puede atascarse. Las restricciones y los solvers de B32 son la base de la línea base. Los cúbits y mediciones de B86 sostienen QAOA y VQE. Y los circuitos con parámetros anticipan lo que se verá en B89.

## Debates abiertos y límites

El campo tiene preguntas realmente abiertas. Una es si existe una ventaja cuántica práctica para problemas de optimización combinatoria útiles. Hay argumentos teóricos para algunos casos y resultados experimentales en problemas elegidos para el dispositivo, pero la cuestión general sigue sin resolverse. Cualquier cifra concreta debe consultarse en la fuente primaria; aquí no se afirma ninguna.

Otra pregunta es cómo comparar de forma justa. Los solvers clásicos mejoran todo el tiempo, y el «mejor clásico» es un blanco móvil. Un resultado que parecía ventaja puede desaparecer cuando alguien mejora el método clásico. Por eso se insiste en publicar el código, las instancias y los ajustes.

Una tercera pregunta es el papel del ruido. Los dispositivos actuales introducen errores que limitan la profundidad de los circuitos. No se sabe con certeza hasta qué punto las técnicas de mitigación permiten resultados útiles sin corrección completa de errores.

Los límites de esta guía también importan. Las simulaciones de los ejemplos son de tamaño pequeño y sin ruido. No son experimentos reales y no sostienen ninguna afirmación de rendimiento. Los ejemplos son ficticios, sin datos personales ni transacciones, y nada de lo aquí escrito es una recomendación de decisión financiera, jurídica o de apuestas.

Por último, un recordatorio de fondo: optimizar no es predecir. Que un método sepa elegir bien entre opciones con reglas conocidas no significa que adivine un resultado aleatorio. Un sorteo genuinamente aleatorio no se deja predecir por ningún algoritmo, clásico ni cuántico.

## Cómo estudiar el bloque

Sigue el orden del mapa y no te saltes la fase de núcleo. Dedica las primeras sesiones a QUBO e Ising con ejemplos de dos o tres variables, donde puedes listar todas las configuraciones en una tabla. Cuando la tabla coincida con tu fórmula, pasa al siguiente paso.

Para cada método, escribe tres cosas en una ficha: qué hace, qué garantiza y qué no garantiza. Por ejemplo, el VQE garantiza una cota superior y no garantiza el mínimo. El annealing promete el estado fundamental en el caso ideal lento, y no en un aparato real con ruido.

Haz siempre la comparación. Para cada problema que resuelvas, calcula la solución por enumeración si es pequeño, una solución aleatoria y una búsqueda local sencilla. Anota la brecha. Si no tienes una línea base, no tienes resultado.

Practica el cuaderno de verificación. Antes de aceptar una solución, recalcula su valor y sus reglas con una función independiente del modelo. Es un hábito barato y evita la mayor parte de los errores graves.

Usa el ciclo habitual: estudiar, hacer, comprobar, explicar. Después de cada clase, explica el contenido en voz alta como si se lo contaras a una persona que no sabe física. Y haz la [autoevaluación](AUTOEVALUACION.md) del bloque con lápiz y papel antes de leer las respuestas.

Si trabajas con simulaciones, mantén los tamaños pequeños y reproducibles: semillas fijas, instancias guardadas y resultados anotados. Si un día pruebas un servicio real de computación cuántica, revisa antes sus condiciones de uso, no envíes datos personales y trata el resultado como un experimento con ruido, no como una verdad.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas estas condiciones.

1. Sabes escribir la matriz QUBO de un problema de cuatro variables y comprobarla con las 16 configuraciones.
2. Puedes convertir ese QUBO a Ising y mostrar que el óptimo es el mismo.
3. Sabes elegir el peso de una penalización y mostrar con una enumeración que, por encima del umbral, la mejor solución es factible.
4. Puedes explicar con tus palabras QAOA, annealing y VQE, y decir qué garantiza cada uno.
5. Sabes calcular una brecha y el número de repeticiones necesarias para ver una solución buena con cierta probabilidad.
6. Puedes diseñar una comparación justa contra una línea base clásica, con costo total contado.
7. Eres capaz de leer una afirmación de ventaja cuántica y decir qué parte es teoría, qué parte es simulación, qué parte es experimento y qué parte es publicidad.
8. Has completado la autoevaluación y entiendes cada respuesta, no solo el resultado.

Recuerda que el programa no declara «completa» ninguna clase sin revisión humana independiente. Y las clases de este bloque son fichas por desarrollar: este cierre se refiere a haber comprendido lo que la guía explica, no a haber terminado material ya redactado.

## Referencias

- Kadowaki, T. y Nishimori, H., artículo sobre el recocido cuántico en el modelo de Ising transverso (1998). Consulta en línea no verificada de los datos de la publicación.
- Farhi, E., Goldstone, J. y Gutmann, S., «A Quantum Approximate Optimization Algorithm» (2014): propuesta original de QAOA. Consulta en línea no verificada.
- Peruzzo, A. y otros, artículo de 2014 donde se presenta el eigensolver variacional con circuitos fotónicos. Consulta en línea no verificada.
- Lucas, A., «Ising formulations of many NP problems» (2014): catálogo de formulaciones tipo Ising de problemas clásicos. Consulta en línea no verificada.
- Nielsen, M. y Chuang, I., *Quantum Computation and Quantum Information*: texto clásico de referencia para los fundamentos cuánticos. Consulta en línea no verificada de la edición.
- Documentación oficial de OR-Tools sobre CP-SAT: referencia del solver clásico de comparación. Consulta en línea no verificada de la versión vigente.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B87 Algoritmos cuánticos](../B87/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B89 IA cuántica →](../B89/README.md)**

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
