<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 32 — Optimización discreta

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

**[← B31 Optimización clásica](../B31/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B33 Simulación →](../B33/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 32 — Optimización discreta](../../assets/diagramas/bloques/B32.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Muchas decisiones de la vida real se reducen a elegir entre un número enorme de combinaciones. Qué paquetes meter en una mochila, qué grupos de sensores instalar para vigilar un territorio, qué tarea asignar a qué persona, qué horario de turnos respeta todas las reglas. En todos esos casos no puedes elegir «un poco» de algo: o instalas el sensor o no lo instalas, o asignas la tarea o no la asignas. A eso se le llama decidir de forma **discreta**, y a buscar la mejor decisión posible se le llama **optimización discreta**.

La palabra «mejor» necesita un criterio. Ese criterio es la **función objetivo**: una cuenta que mide cuánto vale cada decisión, ya sea un coste que queremos minimizar o un beneficio que queremos maximizar. Y las decisiones deben cumplir **restricciones**: límites de presupuesto, de peso, de tiempo o de compatibilidad. Optimizar es, entonces, escoger la combinación que cumple todas las restricciones y deja la función objetivo en su mejor valor.

La dificultad llega enseguida. Con 27 decisiones de sí o no, hay 2 elevado a 27 combinaciones, es decir, 134.217.728. Con 50 decisiones hay 2 elevado a 50, que es 1.125.899.906.842.624, un número que ya no se puede recorrer entero en un tiempo razonable. Mirar todas las combinaciones, lo que llamaremos fuerza bruta, deja de ser una opción muy pronto. Todo este bloque trata de cómo escapar de esa trampa sin engañarse.

Hay tres grandes caminos. El primero es **resolver de forma exacta**, con métodos inteligentes que descartan grandes zonas del espacio sin mirarlas, como el *branch and bound*. El segundo es **aproximar con garantía**, es decir, encontrar soluciones que no son perfectas pero de las que se puede demostrar que no se alejan más de cierto margen del óptimo. El tercero es **usar heurísticas**, que son recetas rápidas y sensatas que suelen dar buenas soluciones sin ninguna garantía formal. Conviene tener claro desde el principio que estos tres caminos no son equivalentes, y que mezclarlos es una de las fuentes de error más frecuentes.

La razón de fondo está en la justificación del propio bloque: distinguir algoritmos exactos, aproximados y heurísticos mediante evidencia. La palabra clave es «evidencia». No basta con decir «mi método es bueno»; hay que poder mostrar cuánto vale la solución, cuán lejos puede estar del óptimo y con qué experimento reproducible se comprobó. Por eso aparecen en el bloque las cotas, los certificados, la brecha de optimalidad y los *benchmarks*.

Este documento es una guía de estudio. Explica con calma lo que se estudia en las 27 clases del bloque, cómo se conectan y qué se espera que domines al terminar. No hace falta recorrerlo de una sola vez. Puedes leerlo como un pequeño libro, o volver a una sección concreta cuando una clase se te atragante.

Una advertencia honesta sobre el estado del trabajo. El temario de las 27 clases está revisado, pero todavía ninguna de ellas está desarrollada: son fichas por escribir. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es la guía que explica el terreno; nada de esto debe tomarse como una clase terminada ni como revisada por una persona ajena al proyecto.

Un detalle de ética del tema. Los problemas de este bloque son abstractos: mochilas, coberturas, horarios, redes de reparto. Todos los datos que verás son inventados y pequeños, pensados para que puedas comprobarlos a mano. Nada aquí es una recomendación de inversión, de apuesta ni de decisión personal; son herramientas de modelado y de razonamiento sobre algoritmos.

## Por qué está en ese lugar de la ruta

B32 depende de tres bloques anteriores, y cada uno aporta una pieza que aquí se usa constantemente.

El primero es [B10](../B10/README.md), «Complejidad discreta». De allí viene la idea de que algunos problemas son tan difíciles que no se conoce ningún algoritmo rápido que los resuelva siempre, y de que contar operaciones permite distinguir lo que escala de lo que no. En B32 esa idea se vuelve práctica: sabrás por qué una mochila con 50 objetos es difícil en general y, sin embargo, a veces se resuelve en un instante.

El segundo es [B13](../B13/README.md), «Cobertura combinatoria». De allí vienen los problemas de cubrir un conjunto con subconjuntos, que en este bloque se reformulan como programas enteros y se aproximan con algoritmos voraces. Quien ya ha pensado en cuántas piezas hacen falta para cubrir todo llega a la clase de *set cover* con ventaja.

El tercero es [B31](../B31/README.md), «Optimización clásica». De allí viene la optimización continua: funciones, restricciones, la idea de óptimo local y global y, sobre todo, la programación lineal. Es una pieza central, porque la técnica más poderosa de B32 consiste en **olvidar por un momento que las decisiones son de sí o no**, resolver el problema suavizado con herramientas continuas y usar esa respuesta como cota. Sin B31, la parte de relajaciones, planos de corte y *branch and cut* se queda sin cimientos.

Piensa en una cadena de montaje. B10 te dice cuánto cuesta mirar todas las posibilidades. B13 te enseña a ver estructuras de cobertura. B31 te da las herramientas continuas. B32 las junta para atacar problemas donde las decisiones son enteras, y añade una disciplina nueva: separar lo que se **sabe** del resultado (una cota demostrada) de lo que solo se **espera** (una buena solución encontrada).

Hay también una razón de método. Más adelante en el programa aparecerán simulaciones, modelos de riesgo e inteligencia artificial. En todos ellos es muy tentador quedarse con la primera solución que parece razonable. Este bloque entrena el hábito contrario: preguntar siempre «¿cuánto de lejos del mejor resultado posible puede estar esto?». Esa pregunta, la **brecha de optimalidad**, es probablemente la herramienta de pensamiento más valiosa que te llevarás.

## Antes de empezar

Necesitas tres cosas, todas con nivel básico. La primera es manejar desigualdades y sumas con símbolos: saber que «la suma de pesos no supera 10» se escribe con un signo menor o igual y una suma. La segunda es una noción de lógica: «y», «o», «no» y «si... entonces». La tercera es leer pequeños fragmentos de Python, que se usan solo como cuaderno de comprobación para verificar a mano lo que se explica.

Si vienes de los bloques anteriores, ya tienes las ideas. Si te falta algo, estos tres recordatorios bastan.

Primero, una **variable binaria** es un número que solo puede valer 0 o 1. Sirve para representar una decisión: 1 significa «lo hago» y 0 significa «no lo hago». Si x es la variable del objeto 3, entonces x vale 1 cuando lo metes en la mochila.

Segundo, una **restricción lineal** es una desigualdad donde las variables solo se multiplican por números fijos y se suman. Por ejemplo, 5x₁ + 4x₂ + 6x₃ ≤ 10 dice que el peso total, con pesos 5, 4 y 6, no supera 10. El símbolo ≤ se lee «menor o igual». Los subíndices solo numeran los objetos.

Tercero, un **óptimo** es la mejor solución que cumple todas las restricciones. Un **óptimo local** es una solución que no se puede mejorar con un cambio pequeño, aunque quizá exista otra mejor lejos de ella. La diferencia entre óptimo local y global reaparecerá una y otra vez.

Hay tres hábitos que ayudan a lo largo del bloque. Escribe siempre el modelo completo antes de resolver: variables, restricciones y objetivo, en ese orden. Resuelve primero instancias tan pequeñas que puedas comprobar el resultado enumerando. Y no confíes en una solución sin pedirle su certificado, es decir, la prueba corta de que cumple lo que dice cumplir.

## Mapa del bloque

El bloque tiene 27 clases en dos fases. La primera, **núcleo conceptual**, reúne diez clases: programación entera, *set cover*, *knapsack*, *branch and bound*, SAT, MaxSAT, CP-SAT, heurísticas, cotas y certificados. La segunda, **profundización y transferencia**, reúne diecisiete clases que afinan el modelado, explican cómo trabajan por dentro los resolutores profesionales, añaden más familias de problemas y cierran con la cuestión de cómo medir y comparar métodos con honestidad.

Para no perderse, conviene agrupar las 27 clases en cuatro familias. La familia **modelar** enseña a traducir un problema real a variables, restricciones y objetivo. La familia **resolver de forma exacta** explica los métodos que encuentran el óptimo y lo demuestran. La familia **lógica y restricciones** presenta una forma distinta de modelar, basada en fórmulas verdaderas o falsas y en reglas de compatibilidad. La familia **aproximar y evidenciar** cubre las heurísticas, las garantías de aproximación y todo lo necesario para comparar métodos sin hacerse trampas.

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  PE[Programación entera] --> MB[Modelado binario y mixto]
  MB --> RL[Restricciones lógicas]
  PE --> SC[Set cover]
  PE --> KN[Knapsack]
  SC --> CE[Cobertura y empaquetamiento]
  KN --> DP[Programación dinámica combinatoria]
  PE --> RLI[Relajaciones lineales]
  RLI --> BB[Branch and bound]
  BB --> PC[Planos de corte]
  PC --> BC[Branch and cut]
  RL --> SAT[SAT]
  SAT --> CNF[Satisfacibilidad y CNF]
  SAT --> MS[MaxSAT]
  CNF --> CSP[Satisfacción de restricciones]
  MS --> CPS[CP-SAT]
  CSP --> SIM[Simetrías]
  SC --> AP[Aproximación de set cover]
  KN --> HE[Heurísticas]
  HE --> BL[Búsqueda local]
  BL --> MH[Metaheurísticas y límites]
  BB --> CO[Cotas]
  CO --> CERT[Certificados]
  CO --> OB[Optimalidad y brecha]
  MH --> BE[Benchmarks reproducibles]
  OB --> BE
  PE --> AS[Asignación y transporte]
  BE --> RO[Modelos robustos y escenarios]
```

La primera figura es un mapa de las 27 clases agrupadas en esas cuatro familias. Cada columna es una familia, con un color propio, y cada casilla lleva el código de la clase y su título. Las flechas inferiores recuerdan el orden de trabajo: se modela primero, se resuelve después y se cierra con la evidencia.

![Las veintisiete clases del bloque agrupadas en cuatro familias](../../assets/diagrams/B32/01-familias-de-clases.svg)

Hay un detalle de numeración que conviene saber. Los identificadores del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que los de la profundización avanzan de uno en uno (C21 a C37). Es un rastro de la numeración heredada del programa. No indica dificultad: lo que manda es la secuencia de estudio de la tabla de clases, no el número.

La segunda figura resume la idea más importante del bloque: la **idea del sándwich**. En un problema de maximizar, cualquier solución que cumpla las restricciones da una cota inferior del óptimo, porque el óptimo es al menos tan bueno como ella. Y cualquier versión relajada del problema da una cota superior, porque al quitar restricciones solo se pueden obtener resultados iguales o mejores. El óptimo queda atrapado entre las dos.

![Un valor óptimo atrapado entre una cota inferior y una cota superior](../../assets/diagrams/B32/02-sandwich-de-cotas.svg)

En la figura, un método voraz encuentra una mochila de valor 110, el óptimo exacto es 120 y la versión suavizada del problema promete 121,67. La zona sombreada, entre 110 y 121,67, es la **brecha**: lo que todavía no sabemos. Si solo tuvieras la solución de 110, no podrías afirmar nada sobre su calidad. Con la cota superior de 121,67, en cambio, puedes decir: «como mucho me falta un 10,6 % respecto a lo que tengo, y probablemente menos». Volveremos a este ejemplo con todos los números en los ejemplos guiados.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B32-C01 — Programación entera](B32-C01.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C03 — Set cover](B32-C03.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C05 — Knapsack](B32-C05.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C07 — Branch and bound](B32-C07.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C09 — SAT](B32-C09.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C11 — MaxSAT](B32-C11.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C13 — CP-SAT](B32-C13.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C15 — Heurísticas](B32-C15.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C17 — Cotas](B32-C17.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C19 — Certificados](B32-C19.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C21 — Modelado binario y entero mixto](B32-C21.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C22 — Relajaciones lineales](B32-C22.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C23 — Planos de corte](B32-C23.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C24 — Branch and cut](B32-C24.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C25 — Problemas de cobertura y empaquetamiento](B32-C25.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C26 — Asignación y transporte](B32-C26.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C27 — Restricciones lógicas](B32-C27.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C28 — Satisfacibilidad y CNF](B32-C28.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C29 — Satisfacción de restricciones](B32-C29.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C30 — Simetrías en problemas discretos](B32-C30.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C31 — Programación dinámica combinatoria](B32-C31.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C32 — Aproximación de set cover](B32-C32.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C33 — Búsqueda local](B32-C33.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C34 — Metaheurísticas y límites](B32-C34.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C35 — Optimalidad y brecha](B32-C35.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C36 — Benchmarks reproducibles](B32-C36.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
| [B32-C37 — Modelos robustos y escenarios](B32-C37.md) | 📝 ficha (por desarrollar) | B10, B13, B31 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción responde a la misma lista de preguntas: qué pregunta resuelve la clase, cuál es su idea central, un ejemplo breve, qué suele costar y con qué otras clases se conecta. Ninguna de las 27 está desarrollada todavía: son temario revisado, y su redacción completa está pendiente.

### B32-C01 — Programación entera

La pregunta de la clase es cómo escribir en lenguaje matemático un problema donde las decisiones son números enteros. Un **programa entero** tiene variables que solo pueden tomar valores enteros, una función objetivo lineal y restricciones lineales. Si todas las variables son 0 o 1, se habla de programación binaria; si unas son enteras y otras continuas, de programación mixta. La idea central es que esta forma, tan rígida en apariencia, sirve para describir una cantidad enorme de problemas distintos.

Un ejemplo breve: tienes tres proyectos con costes 4, 3 y 5 y beneficios 7, 4 y 8, y un presupuesto de 8. Con x₁, x₂ y x₃ binarias, el objetivo es maximizar 7x₁ + 4x₂ + 8x₃ sujeto a 4x₁ + 3x₂ + 5x₃ ≤ 8. La clase estudia también por qué este tipo de problemas es mucho más difícil que su versión continua, y qué significa que un programa sea «factible» o «infactible».

Lo que más cuesta es el salto mental de «hacer cuentas» a «declarar un modelo». Primero se dice qué es cada variable, luego qué debe cumplirse y al final qué se quiere lograr. Conecta con Modelado binario y entero mixto, que lleva el lenguaje más lejos, y con Relajaciones lineales, que explica el truco de suavizar el problema.

### B32-C03 — Set cover

La pregunta es cuántos conjuntos hacen falta, como mínimo, para cubrir todos los elementos de un universo. Cada subconjunto tiene un coste, y se busca la colección más barata cuya unión contenga todo. Es la versión de optimización de lo que ya viste en cobertura combinatoria: la idea central es que muchos problemas de ubicación y de vigilancia son, en el fondo, este mismo problema con otros nombres.

Un ejemplo breve: ocho zonas de una ciudad y tres antenas posibles. La antena X cubre las zonas 1 a 4, la antena Y las zonas 5 a 8, y la antena G cubre cinco zonas repartidas entre ambas mitades. ¿Cuántas antenas bastan? La respuesta óptima es dos, X e Y, aunque la más tentadora a primera vista es G porque cubre más. Ese contraste es la gran lección de la clase.

Lo que suele costar es aceptar que «escoger lo que más cubre» no es lo mismo que «escoger lo mejor». La clase se enlaza con Aproximación de set cover, que mide cuánto se puede perder con la estrategia voraz, y con Cobertura y empaquetamiento, que lo generaliza.

### B32-C05 — Knapsack

La pregunta es qué objetos meter en una mochila de capacidad limitada para llevarte el mayor valor posible. Cada objeto tiene un peso y un valor, y solo puedes llevarlo entero o dejarlo. La idea central es que es un problema muy sencillo de enunciar pero que contiene toda la dificultad de la optimización discreta en miniatura.

Un ejemplo breve: cinco objetos con valores 60, 50, 70, 30 y 20 y pesos 5, 4, 6, 3 y 2, con capacidad 10. La mejor mochila lleva los objetos de valor 50 y 70, con peso total 10 y valor 120. Un método que elige primero lo más rentable por kilo llega a 110, es decir, se queda corto. La clase estudia por qué ocurre esto y cómo se resuelve con programación dinámica en tiempo razonable cuando los pesos son números enteros pequeños.

Lo que más cuesta es distinguir un problema difícil en teoría de uno difícil en la práctica. Esta clase prepara el terreno de Programación dinámica combinatoria y de Branch and bound, y es el laboratorio favorito del resto del bloque.

### B32-C07 — Branch and bound

La pregunta es cómo encontrar el óptimo exacto sin mirar todas las combinaciones. *Branch and bound*, que en español se suele traducir como «ramificación y acotación», organiza la búsqueda como un árbol. En cada nodo se fija una decisión: «meto este objeto» o «no lo meto». Esto es **ramificar**. Antes de seguir por una rama se calcula una cota optimista de lo mejor que podría lograrse allí. Si esa cota ya no supera la mejor solución conocida, la rama se **poda** y no se recorre. Esa poda es la **acotación**.

Un ejemplo breve: con la mochila anterior, un árbol completo de cinco decisiones tiene 63 nodos, pero con buenas cotas el algoritmo visita solo 10 y demuestra que 120 es el óptimo. Lo que más cuesta es ver que la calidad de la cota decide todo: una cota floja no poda nada y el método degenera en fuerza bruta. Conecta con Relajaciones lineales, que fabrica cotas, y con Branch and cut, su versión profesional.

### B32-C09 — SAT

La pregunta es si existe una asignación de valores verdadero o falso a unas variables que haga cierta una fórmula lógica. Es el problema de **satisfacibilidad**, abreviado SAT. La idea central es doble: por un lado, SAT fue el primer problema del que se demostró que es «tan difícil como cualquier otro» de cierta gran familia; por otro, los resolutores modernos de SAT son sorprendentemente eficaces en problemas reales enormes.

Un ejemplo breve: con tres variables x₁, x₂ y x₃, la fórmula «(x₁ o x₂) y (no x₁ o x₃) y (no x₂ o no x₃) y (x₁ o no x₃)» tiene exactamente dos asignaciones que la hacen cierta. Para comprobarlo basta una tabla de ocho filas. La clase muestra que, a diferencia de la optimización, aquí solo preguntamos «¿sí o no?».

Lo que suele costar es entender que una respuesta «sí» viene con una prueba muy corta, la propia asignación, mientras que una respuesta «no» es mucho más difícil de justificar. Conecta con Satisfacibilidad y CNF y con MaxSAT.

### B32-C11 — MaxSAT

La pregunta es qué hacer cuando no todas las condiciones pueden cumplirse a la vez. **MaxSAT** pide una asignación que haga ciertas tantas cláusulas como sea posible. La idea central es pasar de una pregunta de sí o no a una pregunta de cuánto: ya no hay «fórmula insatisfacible», hay «solución con n cláusulas incumplidas».

Un ejemplo breve: a las cuatro cláusulas del ejemplo de SAT se añaden tres exigencias absolutas contradictorias entre sí: x₁ falso, x₂ cierto y x₃ cierto. Entre las siete cláusulas, la mejor asignación logra cumplir seis y solo falla una. Es una forma muy natural de describir preferencias que entran en conflicto.

Lo que más cuesta es distinguir las cláusulas **duras**, que no se pueden romper, de las **blandas**, que se prefieren pero se pueden sacrificar. Conecta con SAT, que es el caso especial en que todo es duro, y con Restricciones lógicas.

### B32-C13 — CP-SAT

La pregunta es cómo combinar lo mejor de la programación entera, de las restricciones lógicas y de los resolutores SAT en una sola herramienta. CP-SAT es el nombre de una familia de resolutores que modelan con variables enteras y restricciones expresivas, y que por dentro traducen y resuelven con técnicas de SAT. La idea central es que la herramienta importa tanto como el modelo: el mismo problema puede ser fácil o imposible según cómo se escriba.

Un ejemplo breve: repartir cinco turnos entre tres personas de modo que nadie haga dos seguidos. Con restricciones del tipo «todos distintos» o «como mucho uno de estos», el modelo es corto y legible. La clase insiste en declarar el problema, no el algoritmo.

Lo que suele costar es resistir la tentación de pensar en «cómo se resuelve» en lugar de «qué se pide». Esta clase usa una herramienta concreta como ejemplo, pero su contenido se aplica a la familia. Conecta con Satisfacción de restricciones, Simetrías y Benchmarks reproducibles.

### B32-C15 — Heurísticas

La pregunta es cómo conseguir soluciones buenas rápido cuando no se puede esperar a una solución perfecta. Una **heurística** es una regla práctica que da una solución aceptable sin garantía de ser la mejor. La idea central es que una heurística útil siempre se acompaña de una forma de medir qué tan buena es.

Un ejemplo breve: en la mochila, «ordena por valor entre peso y llena hasta que no quepa» es una heurística. En el caso de los cinco objetos da 110 frente a un óptimo de 120. Es rápida, intuitiva y no siempre acierta. La clase estudia varias recetas típicas: voraces, de construcción y de mejora.

Lo que más cuesta es no confundir «funciona en mis ejemplos» con «funciona». Conecta con Búsqueda local, Metaheurísticas y límites y Aproximación de set cover, donde una heurística recibe por fin una garantía.

### B32-C17 — Cotas

La pregunta es cuánto de bueno puede ser el óptimo, sin haberlo encontrado. Una **cota** es un número que el óptimo no puede superar (cota superior, en un problema de maximizar) o que no puede bajar de él (cota inferior). La idea central es la del sándwich: dos cotas que se acercan atrapan el óptimo aunque nunca lo veas.

Un ejemplo breve: en la mochila de 120, la versión suavizada, que permite llevar fracciones de objeto, da 121,67. Ningún método, exacto o no, puede superar 121,67. Como los valores son enteros, tampoco puede pasar de 121. Una cota así sirve para podar en *branch and bound* y para decir cuánto se puede estar perdiendo.

Lo que cuesta es entender que una cota floja no equivale a una mala solución, sino a ignorancia sobre ella. Conecta con Relajaciones lineales, Optimalidad y brecha y Certificados.

### B32-C19 — Certificados

La pregunta es cómo convencer a otra persona de que tu respuesta es correcta sin que tenga que repetir todo tu trabajo. Un **certificado** es una prueba corta y comprobable. Si dices «esta asignación satisface la fórmula», el certificado es la asignación misma. Si dices «el óptimo es al menos 120», el certificado es la mochila de valor 120. La idea central es que comprobar suele ser mucho más fácil que encontrar.

Un ejemplo breve: te entregan una cobertura de ocho zonas con dos antenas. Verificar que cubre todo cuesta dos uniones de conjuntos. Pero demostrar que no existe una cobertura de una sola antena exige descartar cada antena, y para problemas grandes eso se vuelve difícil. La clase estudia certificados de factibilidad y también certificados de optimalidad, más escasos y más valiosos.

Lo que suele costar es la asimetría: un certificado de «sí» es corto, uno de «no» no siempre. Conecta con SAT, con Cotas y con Benchmarks reproducibles.

### B32-C21 — Modelado binario y entero mixto

La pregunta es cómo traducir reglas del mundo real a variables y desigualdades. La idea central es que casi toda regla se puede expresar con unas pocas plantillas: «como mucho uno», «si elijo A entonces elijo B», «o una cosa o la otra», «activa este coste solo si lo uso». Una variable binaria se convierte en un interruptor que enciende o apaga partes del modelo.

Un ejemplo breve: «si instalo la antena G, no puedo instalar la antena X» se escribe con una sola desigualdad, x_G + x_X ≤ 1. Una regla de coste fijo, como «pagar la licencia solo si uso la antena», se enlaza con una variable binaria y un número grande que marca la capacidad máxima.

Lo que más cuesta es elegir números grandes ajustados, porque uno demasiado holgado produce modelos débiles y lentos. Conecta con Programación entera, con Restricciones lógicas y con Relajaciones lineales.

### B32-C22 — Relajaciones lineales

La pregunta es qué pasa si, por un momento, permitimos que las variables binarias tomen valores fraccionarios entre 0 y 1. Esa versión suavizada es la **relajación lineal**. La idea central es que es mucho más fácil de resolver y que su resultado es una cota superior (si se maximiza) del problema original, porque se han quitado exigencias.

Un ejemplo breve: en la mochila de capacidad 10, la relajación lleva enteros los objetos de mejor razón y una fracción del siguiente, y da 121,67. Un caso pedagógico clásico es el triángulo con tres vértices y tres aristas: cubrir todas las aristas exige 2 vértices, pero la relajación se conforma con 1,5 al poner medio en cada uno. La diferencia entre 2 y 1,5 es la **brecha de integralidad**.

Lo que cuesta es interpretar una solución fraccionaria: no es una decisión, es información. Conecta con Cotas, Branch and bound y Planos de corte.

### B32-C23 — Planos de corte

La pregunta es cómo apretar una relajación para que se parezca más al problema entero. Un **plano de corte** es una desigualdad nueva que elimina la solución fraccionaria actual sin eliminar ninguna solución entera válida. La idea central es que cada corte recorta un trozo de la zona factible que no contenía soluciones reales.

Un ejemplo breve: en el triángulo, la desigualdad «la suma de los tres vértices es al menos 2» corta la solución de medio en cada uno y deja intactos todos los recubrimientos válidos. Esa desigualdad no estaba en el modelo y se descubre al razonar sobre la estructura.

Lo que suele costar es que hay infinitos cortes posibles y que los buenos se encuentran con ideas del problema concreto. Conecta con Relajaciones lineales, que da la solución que se corta, y con Branch and cut, que mezcla cortes con ramificación.

### B32-C24 — Branch and cut

La pregunta es cómo se combinan los dos grandes métodos exactos. *Branch and cut* ejecuta *branch and bound* y, en cada nodo del árbol, añade cortes que mejoran la cota. La idea central es que cotas más firmes podan antes, y podar antes reduce el árbol de forma radical. Es la estructura que usan los resolutores profesionales.

Un ejemplo breve: en un nodo se obtiene una relajación con valor 121,67. Se añade un corte, la cota baja a 120,5 y el nodo deja de ser prometedor porque ya existe una solución de 120. Esa poda ahorra explorar todo el subárbol.

Lo que más cuesta es el equilibrio: demasiados cortes ralentizan cada nodo, pocos dejan un árbol enorme. Conecta con Branch and bound, Planos de corte y Optimalidad y brecha.

### B32-C25 — Problemas de cobertura y empaquetamiento

La pregunta es qué relación hay entre cubrir todo con pocos conjuntos y colocar muchos conjuntos sin que se solapen. **Cobertura** exige que cada elemento esté al menos en un conjunto elegido; **empaquetamiento** exige que esté como mucho en uno. La idea central es que son problemas «gemelos» y que sus relajaciones lineales se miran en espejo.

Un ejemplo breve: elegir qué reuniones caben en una sala. Cada reunión ocupa unas horas, y dos reuniones que se solapan no pueden estar juntas. Eso es un empaquetamiento. Si en cambio quieres que cada hora tenga al menos una persona de guardia, es una cobertura.

Lo que cuesta es distinguir la desigualdad que corresponde a cada caso, mayor o igual en una y menor o igual en otra. Conecta con Set cover, Asignación y transporte y Modelado binario.

### B32-C26 — Asignación y transporte

La pregunta es cómo repartir recursos entre destinos al menor coste. En la **asignación**, cada persona hace exactamente una tarea y cada tarea se hace una vez. En el **transporte**, varias unidades salen de unos orígenes hacia unos destinos con coste por unidad. La idea central es que estos problemas, aunque piden soluciones enteras, tienen una estructura tan ordenada que su relajación lineal ya da respuestas enteras.

Un ejemplo breve: tres personas y tres tareas con costes 9, 2 y 7 para la primera, 6, 4 y 3 para la segunda, y 5, 8 y 1 para la tercera. De las seis asignaciones posibles, la más barata cuesta 9: la primera hace la segunda tarea, la segunda hace la primera y la tercera hace la tercera. Es una de las pocas «buenas noticias» de la optimización discreta.

Lo que suele costar es convencerse de que ese comportamiento no es general. Conecta con Relajaciones lineales y Problemas de cobertura.

### B32-C27 — Restricciones lógicas

La pregunta es cómo expresar con desigualdades las conexiones «y», «o», «no» y «si... entonces». La idea central es que cada conector tiene una traducción lineal sobre variables binarias. «A o B» se vuelve x_A + x_B ≥ 1. «No ambos» se vuelve x_A + x_B ≤ 1. «Si A entonces B» se vuelve x_A ≤ x_B.

Un ejemplo breve: «si contrato a Marta, debo contratar también a Luis, pero no a Iván» da dos desigualdades, x_M ≤ x_L y x_M + x_I ≤ 1. Cada una es fácil de leer y de comprobar caso por caso.

Lo que más cuesta es no olvidar un caso, y traducir con cuidado una implicación en sentido correcto. Conecta con Modelado binario, SAT y CP-SAT.

### B32-C28 — Satisfacibilidad y CNF

La pregunta es en qué formato conviene escribir una fórmula lógica para que un resolutor la entienda. La **forma normal conjuntiva**, CNF, es una conjunción de cláusulas, y cada cláusula es una disyunción de **literales** (una variable o su negación). La idea central es que cualquier fórmula se puede reescribir en este formato sin cambiar su satisfacibilidad, aunque a veces añadiendo variables auxiliares.

Un ejemplo breve: la regla «x₁ implica x₃» equivale a la cláusula «no x₁ o x₃». Una vez en CNF, un resolutor puede aplicar la **propagación unitaria**: si una cláusula queda con un solo literal sin asignar, ese literal debe ser cierto.

Lo que suele costar es la traducción de fórmulas largas sin que explote el tamaño. Conecta con SAT, MaxSAT y Satisfacción de restricciones.

### B32-C29 — Satisfacción de restricciones

La pregunta es cómo resolver problemas donde solo importa cumplir reglas, sin función objetivo. Un problema de **satisfacción de restricciones** tiene variables, dominios (los valores que cada una puede tomar) y restricciones entre ellas. La idea central es la **propagación**: cada restricción reduce los dominios de las demás variables antes de probar nada.

Un ejemplo breve: colorear tres regiones vecinas con tres colores de forma que dos vecinas no compartan color. Si fijas el color de una, la propagación elimina ese color de las otras dos y deja el problema casi resuelto.

Lo que más cuesta es elegir en qué orden probar las variables. Conecta con CP-SAT, Simetrías y Satisfacibilidad.

### B32-C30 — Simetrías en problemas discretos

La pregunta es qué hacer cuando muchas soluciones son, en el fondo, la misma con otro nombre. Una **simetría** es un cambio que transforma una solución válida en otra equivalente. La idea central es que el resolutor pierde enorme cantidad de tiempo explorando copias idénticas, y que añadir restricciones que las rompan acelera la búsqueda.

Un ejemplo breve: repartir seis tareas entre tres máquinas idénticas. Intercambiar los nombres de las máquinas da seis versiones de cada reparto, todas con el mismo coste. Exigir que la máquina 1 tenga la tarea de menor número elimina buena parte de la repetición.

Lo que suele costar es romper simetrías sin eliminar soluciones esenciales. Conecta con Satisfacción de restricciones, Branch and bound y Benchmarks reproducibles.

### B32-C31 — Programación dinámica combinatoria

La pregunta es cómo resolver un problema grande guardando las respuestas de problemas más pequeños para no repetirlas. La idea central es que si el problema tiene **subestructura óptima**, la solución buena contiene soluciones buenas de piezas menores, y si las piezas se repiten, conviene recordarlas.

Un ejemplo breve: contar de cuántas formas se suma exactamente 10 con las cantidades 2, 3, 5 y 7, usando cada una como mucho una vez. Una tabla de once casillas lo resuelve y da 2: la suma 3 + 7 y la suma 2 + 3 + 5. Para la mochila, la misma tabla da 120 de forma exacta en un tiempo que crece con la capacidad.

Lo que más cuesta es ver que «tiempo razonable» depende del tamaño de los números, no solo de su cantidad. Conecta con Knapsack y con Complejidad discreta.

### B32-C32 — Aproximación de set cover

La pregunta es cuánto se aleja de lo mejor posible un método rápido y sencillo. En *set cover*, el método voraz elige en cada paso el conjunto que cubre más elementos aún sin cubrir. La idea central es que existe una **garantía demostrada**: el coste voraz no supera al óptimo multiplicado por un factor que crece de forma lenta, con el logaritmo del número de elementos.

Un ejemplo breve: con las antenas del ejemplo anterior, el voraz elige G, luego Y y luego X, es decir tres antenas frente a dos del óptimo. No alcanza el óptimo, pero está dentro de la garantía. La clase explica que garantizar es distinto de acertar.

Lo que suele costar es leer bien una garantía: es un peor caso, no lo que ocurre de ordinario. Conecta con Set cover, Heurísticas y Optimalidad y brecha.

### B32-C33 — Búsqueda local

La pregunta es cómo mejorar una solución haciendo cambios pequeños. Parte de una solución cualquiera, mira su **vecindario**, que es el conjunto de soluciones que se obtienen con un cambio mínimo, y se mueve a una vecina mejor mientras exista. La idea central es que termina en un **óptimo local**: ninguna vecina es mejor, aunque pueda haber otra mucho mejor más lejos.

Un ejemplo breve: separar los cinco vértices de un pentágono en dos grupos para maximizar las aristas que cruzan. Empezando con todos juntos, cada cambio de un vértice mejora el corte hasta llegar a 4, y 4 es el óptimo porque un ciclo de longitud impar nunca puede cortarse entero.

Lo que más cuesta es elegir qué cuenta como «cambio pequeño». Conecta con Heurísticas, Metaheurísticas y límites y Optimalidad y brecha.

### B32-C34 — Metaheurísticas y límites

La pregunta es qué hacer para escapar de los óptimos locales y qué se puede afirmar de los métodos que lo intentan. Una **metaheurística** es un marco general, como el recocido simulado o los algoritmos genéticos, que combina exploración y mejora. La idea central es que sirven pero no prometen. Sin garantía, su valor depende de la evidencia experimental.

Un ejemplo breve: un método con aleatoriedad que, en 30 ejecuciones, da resultados distintos. La clase enseña a informar la distribución de resultados y no solo el mejor, porque contar solo el mejor sobrevalora el método.

Lo que suele costar es resistir las metáforas atractivas de la naturaleza, que no demuestran nada. Conecta con Búsqueda local, Heurísticas y Benchmarks reproducibles.

### B32-C35 — Optimalidad y brecha

La pregunta es cuánto de lejos del óptimo puede estar una solución. La **brecha de optimalidad** compara la mejor solución conocida con la mejor cota. En un problema de maximizar, es la diferencia entre la cota superior y la solución, expresada a veces en tanto por ciento. La idea central es que una brecha pequeña es evidencia y una brecha cero es una prueba.

Un ejemplo breve: con una solución de 110 y una cota de 121,67, la brecha es del 10,6 % respecto a la solución. Con una solución de 120, sería del 1,4 %. Como los valores son enteros, la cota se redondea a 121 y el óptimo está entre 120 y 121.

Lo que más cuesta es decidir con qué número se divide, y decirlo siempre. Conecta con Cotas, Certificados y Branch and cut.

### B32-C36 — Benchmarks reproducibles

La pregunta es cómo comparar métodos sin engañarse ni engañar. Un ***benchmark*** es un conjunto de instancias de prueba con reglas fijas de medición. Es **reproducible** si otra persona puede repetirlo y obtener lo mismo. La idea central es que sin semillas aleatorias fijas, versiones registradas, límites de tiempo declarados y hardware descrito, una comparación no vale nada.

Un ejemplo breve: dos métodos se prueban en 20 instancias. Uno gana en 12 y el otro en 8. Sin reportar la dispersión ni el tiempo, esa diferencia podría ser casualidad. La clase insiste en publicar datos, código y entorno.

Lo que suele costar es elegir instancias que no favorezcan a quien las escogió. Conecta con Metaheurísticas y límites, Optimalidad y brecha y CP-SAT.

### B32-C37 — Modelos robustos y escenarios

La pregunta es qué pasa cuando los datos del problema no son seguros. En un **modelo por escenarios** se listan varias versiones posibles del futuro, cada una con sus números. En un **modelo robusto** se busca una decisión que funcione razonablemente bien en todas. La idea central es que la mejor decisión para un caso promedio puede ser pésima si ocurre otro caso.

Un ejemplo breve: elegir una de tres rutas con tiempos en dos escenarios. La ruta que gana en el escenario normal puede perder mucho en el adverso. Se pueden comparar criterios: mejor caso medio, mejor peor caso o menor arrepentimiento.

Lo que más cuesta es aceptar que no existe una decisión «objetivamente mejor» sin declarar qué riesgo se tolera. Conecta con Modelado binario, Optimalidad y brecha y con los bloques de decisión bajo incertidumbre del programa.

## Conceptos clave paso a paso

### Decidir, restringir, medir

Todo problema de este bloque se puede contar con tres piezas. Primero, las **variables**: las decisiones que puedes tomar. Segundo, las **restricciones**: lo que las decisiones deben cumplir. Tercero, el **objetivo**: el número que quieres mejorar. Cuando las tres están escritas, el problema está *modelado*. Todavía no está resuelto, pero ya es una pregunta precisa.

Fíjate en que modelar y resolver son tareas distintas. Un mismo modelo puede resolverse con un método exacto, con uno aproximado o con una heurística. Y un mismo problema real puede modelarse de varias formas, unas más cómodas para el resolutor que otras. Gran parte del oficio consiste en elegir bien el modelo antes de preocuparse por el algoritmo.

### Por qué «entero» lo cambia todo

Si en la mochila se permitieran fracciones de objeto, el problema sería fácil: se ordena por valor entre peso y se llena hasta que se acaba la capacidad. Es un resultado de programación lineal que ya conoces de B31. Al exigir objetos enteros, desaparece la continuidad. Las soluciones forman un conjunto de puntos aislados, no una región lisa, y no hay forma sencilla de «deslizarse» hacia el óptimo.

Una analogía útil: buscar el punto más bajo de una colina suave es fácil, porque basta con bajar. Buscar la mejor casilla de un tablero lleno de pozos aislados es mucho más difícil, porque desde un pozo no se ve el siguiente. La analogía tiene un límite: en un tablero real puedes ver todas las casillas, mientras que en un problema discreto grande no puedes ni siquiera listarlas.

### Exacto, aproximado, heurístico

Esta es la distinción central del bloque, y conviene decirla con palabras muy claras.

Un algoritmo **exacto** garantiza dos cosas: que la solución cumple las restricciones y que es la mejor posible. Puede tardar mucho.

Un algoritmo **aproximado** garantiza que la solución cumple las restricciones y que su valor está dentro de un factor demostrado del óptimo. Por ejemplo, «nunca cuesta más del doble». La garantía se demuestra para el peor caso posible.

Una **heurística** garantiza, como mucho, que la solución cumple las restricciones. No ofrece ninguna promesa sobre su calidad. A veces es excelente y a veces es mala, y solo la evidencia experimental permite saber con qué frecuencia.

La confusión entre estas tres categorías es el origen de muchas afirmaciones exageradas. Decir «mi algoritmo es óptimo» solo es cierto si hay una prueba. Decir «es casi óptimo» solo es cierto si hay una cota o una garantía. Cualquier otra cosa es «bueno en mis pruebas».

### Relajar para acotar

Una **relajación** consiste en quitar o suavizar restricciones para obtener un problema más fácil. La más famosa es la relajación lineal: permitir que las variables binarias tomen cualquier valor entre 0 y 1. Si se maximiza, el problema relajado nunca puede ser peor que el original, porque tiene más soluciones disponibles. Por eso su valor es una cota superior.

Lo valioso es el razonamiento, no la técnica. Cuando quitas restricciones, el conjunto de soluciones crece, y el mejor valor de un conjunto más grande no puede ser peor. Por tanto, el valor del problema relajado es un techo para el original. En un problema de minimizar, el mismo razonamiento da un suelo.

### Ramificar y podar

Imagina un árbol. La raíz es el problema completo. Cada rama fija una decisión: «este objeto entra» o «este objeto no entra». Al llegar a una hoja, todas las decisiones están tomadas y tienes una solución completa.

Recorrer todo el árbol de cinco objetos supone visitar 63 nodos. Pero en cada nodo puedes calcular la cota optimista de todo lo que cuelga de él. Si esa cota no supera a la mejor solución que ya tienes, ese subárbol entero se descarta. Es como renunciar a explorar una calle porque el mapa dice que, en el mejor de los casos, no te llevaría a un sitio mejor del que ya conoces.

### Lógica como lenguaje de decisión

La programación entera usa números, pero la lógica ofrece otra forma de pensar. Una variable lógica es verdadera o falsa. Una cláusula es una frase como «o bien A, o bien no B». Una fórmula es una lista de cláusulas que deben cumplirse todas a la vez. SAT pregunta si es posible lograrlo.

Lo sorprendente es que los resolutores de SAT, que parecen toscos, resuelven en la práctica problemas con millones de cláusulas. Su secreto no es probar combinaciones al azar, sino aprender de los fallos: cuando una línea de decisiones lleva a una contradicción, el resolutor guarda una cláusula nueva que le impide repetir el mismo error. Es una forma de memoria.

### Evidencia, no entusiasmo

El último concepto clave es de método. Una afirmación sobre un algoritmo vale lo que valga la evidencia que la acompaña. Evidencia fuerte es una prueba matemática, una cota demostrada o un certificado comprobable. Evidencia débil es un experimento con una sola semilla aleatoria. Evidencia nula es «a mí me funciona».

Un buen informe de optimización dice cuatro cosas: qué problema, con qué datos, con qué método y con qué resultado, incluyendo la mejor cota conocida y el tiempo. Si falta alguna, la comparación pierde fuerza.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron ejecutando código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: la mochila por tres caminos

Hay cinco objetos con valores 60, 50, 70, 30 y 20, y pesos 5, 4, 6, 3 y 2. La capacidad es 10.

Camino 1, fuerza bruta. Hay 2⁵ = 32 combinaciones. Se descartan las que pesan más de 10 y, de las restantes, se elige la de mayor valor. La mejor es llevar los objetos 2 y 3 (valores 50 y 70), con peso 4 + 6 = 10 y valor 120.

Camino 2, voraz por razón. Las razones valor entre peso son 12, 12,5, 11,67, 10 y 10. Se ordena de mayor a menor: el objeto 2 (12,5), el 1 (12), el 3 (11,67) y los demás. Se llena: entra el objeto 2 con peso 4, entra el objeto 1 con peso 5 (total 9), y el objeto 3 ya no cabe porque pesa 6. Entran los objetos 4 o 5 solo si caben; el peso libre es 1 y ninguno cabe. Valor final: 50 + 60 = 110.

Camino 3, programación dinámica. Se construye una tabla donde la casilla c guarda el mejor valor con capacidad c. Tras procesar los cinco objetos, la tabla de capacidades 0 a 10 queda 0, 0, 20, 30, 50, 60, 70, 80, 90, 110, 120. La casilla de capacidad 10 dice 120.

Conclusión: la receta voraz se queda a 10 unidades del óptimo. La comprobación en Python reproduce los tres valores.

```python
from itertools import product
items = [(60, 5), (50, 4), (70, 6), (30, 3), (20, 2)]
W = 10
best = max(sum(b * v for b, (v, w) in zip(bits, items))
           for bits in product([0, 1], repeat=5)
           if sum(b * w for b, (v, w) in zip(bits, items)) <= W)
dp = [0] * (W + 1)
for v, w in items:
    for c in range(W, w - 1, -1):
        dp[c] = max(dp[c], dp[c - w] + v)
print(best, dp[W])   # 120 120
```

### Ejemplo 2: la cota y la brecha de la misma mochila

Seguimos con los mismos datos. Para acotar, relajamos: permitimos llevar fracciones de objeto. Con el orden por razón, entran enteros el objeto 2 (peso 4) y el objeto 1 (peso 5), que suman 9. Queda un hueco de 1. El siguiente objeto, el 3, pesa 6 y vale 70, así que se lleva 1/6 de él, que aporta 70 × 1/6 = 11,67. La cota superior es 50 + 60 + 11,67 = 121,67.

Como todos los valores son enteros, el óptimo entero no puede pasar de 121. Ya sabemos que el óptimo está entre 110 (voraz) y 121, y después sabremos que es 120.

La brecha relativa, dividiendo por la solución, es (121,67 − 110) / 110 = 10,6 % para el voraz. Para la solución de 120 es (121,67 − 120) / 120 = 1,4 %. Esos dos números se leen así: «tengo una solución de 120 y estoy seguro de que no existe ninguna mejor que 121,67, de modo que como mucho me pierdo un 1,4 %».

Un matiz. Si dividieras por la cota en lugar de por la solución, el porcentaje cambiaría ligeramente. Por eso es importante decir siempre respecto a qué se mide la brecha.

### Ejemplo 3: *branch and bound* con poda

Sobre la misma mochila, ordenamos por razón: objeto 2, objeto 1, objeto 3, objeto 4 y objeto 5. En cada nodo se decide primero «meterlo» y después «dejarlo», y se calcula la cota fraccional de lo que queda.

Se baja metiendo el objeto 2 (peso 4, valor 50) y el 1 (peso 9, valor 110). El objeto 3 no cabe. Se prueban los dos últimos: no caben por el hueco de 1. Se obtiene un primer valor de 110, que pasa a ser la mejor solución conocida.

Al volver atrás aparece la rama «meter el objeto 2, dejar el objeto 1, meter el objeto 3», con peso 10 y valor 120. Es mejor que 110 y se guarda. A partir de aquí, cualquier nodo cuya cota no supere 120 se poda. Por ejemplo, la rama «meter 2, dejar 1, dejar 3» tiene una cota de 100, que no supera 120, y se descarta. Y la rama inicial «dejar el objeto 2» tiene una cota de 118,33, tampoco suficiente, y se descarta.

El árbol completo tendría 63 nodos. Con estas podas, el algoritmo visita 10 y demuestra que 120 es el óptimo. La prueba de optimalidad es que todas las ramas restantes tienen una cota que no supera 120. Eso es un certificado: cualquiera puede revisarlo nodo por nodo.

### Ejemplo 4: *set cover* y el voraz que no acierta

Hay ocho zonas, numeradas del 1 al 8, y tres antenas posibles. X cubre las zonas 1, 2, 3 y 4. Y cubre 5, 6, 7 y 8. G cubre 1, 2, 3, 5 y 6. Queremos cubrir todas las zonas con el menor número de antenas.

El voraz elige en cada paso la antena que cubre más zonas aún sin cubrir. En el primer paso, G cubre 5, X cubre 4 e Y cubre 4, así que elige G. Quedan sin cubrir las zonas 4, 7 y 8. Ahora Y cubre dos (7 y 8) y X cubre una (4), de modo que elige Y. Queda la zona 4, que cubre X. Resultado: tres antenas, G, Y y X.

El óptimo son dos antenas, X e Y, que ya cubren todo. Se comprueba mirando las parejas posibles: ninguna antena sola cubre las ocho zonas, y la pareja X, Y sí.

Lección: el voraz perdió una antena. El caso no contradice su garantía, que es un factor acotado por el logaritmo del número de elementos. Para ocho elementos, ese factor es 1 más el logaritmo natural de 8, aproximadamente 3,08. Tres antenas son 1,5 veces el óptimo, dentro de lo permitido, pero no es lo mejor.

### Ejemplo 5: SAT y MaxSAT con tres variables

Tomemos la fórmula con cuatro cláusulas: «x₁ o x₂», «no x₁ o x₃», «no x₂ o no x₃» y «x₁ o no x₃». Probamos las ocho asignaciones posibles. Solo dos cumplen las cuatro cláusulas: la que pone x₁ falso, x₂ cierto y x₃ falso, y la que pone x₁ cierto, x₂ falso y x₃ cierto. Por tanto, la fórmula es satisfacible, y esas dos asignaciones son sus certificados.

Ahora añadimos tres cláusulas unitarias: «no x₁», «x₂» y «x₃». En total hay siete cláusulas. La fórmula deja de ser satisfacible, porque «x₂ y x₃ ciertos» choca con la tercera cláusula. En MaxSAT se busca la asignación que cumple más. Recorriendo las ocho, el máximo es seis cláusulas cumplidas, y se logra con una sola asignación: x₁ falso, x₂ cierto y x₃ falso. Falla únicamente la cláusula «x₃».

Lo que muestra este ejemplo es que la insatisfacibilidad no es el final: MaxSAT mide cuánto de insatisfacible es el sistema y dice dónde está el conflicto.

### Ejemplo 6: asignación de tres personas a tres tareas

Los costes son: la primera persona cuesta 9, 2 y 7 en las tareas 1, 2 y 3; la segunda persona cuesta 6, 4 y 3; la tercera cuesta 5, 8 y 1. Hay seis asignaciones posibles, una por cada permutación de las tareas. Sus costes totales son 14, 20, 9, 10, 21 y 16.

La más barata, con coste 9, asigna la tarea 2 a la primera persona (coste 2), la tarea 1 a la segunda (coste 6) y la tarea 3 a la tercera (coste 1). La suma es 2 + 6 + 1 = 9.

Para dar un certificado de optimalidad, basta la lista de los seis totales. Con tres personas es trivial; con veinte, serían más de 2 × 10¹⁸ asignaciones y habría que recurrir a un método que explote la estructura. Aun así, el caso enseña que el problema de asignación admite relajación lineal con solución entera.

### Ejemplo 7: búsqueda local en un pentágono

Se tienen cinco vértices unidos en ciclo: 0 con 1, 1 con 2, 2 con 3, 3 con 4 y 4 con 0. Se divide el conjunto en dos grupos y se cuenta cuántas aristas cruzan de un grupo al otro. Queremos el máximo.

Partimos con todos los vértices en el mismo grupo: cero aristas cruzan. Cambiamos el vértice 0 de grupo: ahora cruzan las aristas con sus dos vecinos, así que el corte es 2. Cambiamos el vértice 2: cruzan sus dos aristas, y el corte pasa a 4. Cualquier otro cambio empeora, así que la búsqueda se detiene.

¿Es 4 el óptimo? Un ciclo de longitud impar no puede cortarse del todo, porque exigiría alternar grupos a lo largo de un ciclo cerrado de cinco pasos. La enumeración de las 32 divisiones confirma que el máximo es 4. En este caso concreto, el óptimo local coincide con el global, pero no hay ninguna garantía general de que ocurra.

### Ejemplo 8: contar caminos con programación dinámica

¿De cuántas formas se obtiene exactamente 10 sumando algunas de las cantidades 2, 3, 5 y 7, sin repetir ninguna? Se construye una tabla con la casilla n que cuenta las formas de sumar n. Se inicia con 1 en la casilla 0. Se procesa cada cantidad de mayor a menor casilla, sumando a cada casilla n lo que había en la casilla n − cantidad.

Tras procesar 2, 3, 5 y 7, la tabla para n de 0 a 10 queda 1, 0, 1, 1, 0, 2, 0, 2, 1, 1, 2. La última casilla dice 2: las formas son 3 + 7 y 2 + 3 + 5. Para comprobarlo a mano basta con probar las sumas posibles. Lo valioso es que la tabla tiene solo 11 casillas, mientras que la enumeración de subconjuntos crece como 2 elevado al número de cantidades.

## Errores frecuentes y malentendidos

**«Si el voraz da algo razonable, es casi óptimo.»** No. En la mochila del ejemplo, el voraz quedó a 10 unidades del óptimo con solo cinco objetos. Que una solución parezca razonable no es una cota.

**«Redondear la solución relajada da la solución entera.»** Casi nunca. Redondear puede violar restricciones o dar un valor lejos del óptimo. La solución fraccionaria es información sobre el problema, no una decisión.

**«Una cota superior de 121,67 significa que el óptimo es 121,67.»** No. Significa que el óptimo no es mayor. Como los valores del ejemplo son enteros, ni siquiera es posible el valor fraccionario.

**«Cuanto más rápido, mejor.»** Depende de lo que prometa. Una heurística rápida sin cota puede ser peor que un método exacto que tarde un poco más pero demuestre el óptimo.

**«Si mi método encontró la mejor solución, ya no hay nada que demostrar.»** Encontrar y demostrar son tareas distintas. Sin cota, nadie sabe que no existía algo mejor. Muchas ejecuciones largas gastan casi todo el tiempo en demostrar lo que ya habían encontrado.

**«Mi método ganó en 3 de 5 instancias, luego es mejor.»** Con muestras tan pequeñas, el azar domina. Hay que reportar todas las instancias, no solo las favorables, y repetir con distintas semillas.

**«Reportar el mejor resultado de 30 ejecuciones aleatorias es honesto.»** No lo es si no se informan las otras 29. Se debe mostrar la distribución: media, mediana, peor y mejor.

**«Un modelo con un número grande cualquiera funciona.»** Funciona, pero puede ser terriblemente lento. Un número demasiado grande en una restricción de activación debilita la relajación lineal y produce cotas inútiles.

**«Las simetrías no importan, solo son soluciones repetidas.»** Importan mucho: el resolutor puede gastar la mayor parte del tiempo en explorar copias de lo mismo.

**«SAT es un problema de lógica, no de optimización.»** Es de decisión, pero muchos problemas de optimización se resuelven preguntando una y otra vez «¿existe una solución mejor que esta?». Esa idea une las dos familias.

**«Una brecha del 1 % es una brecha pequeña, siempre.»** Depende de a qué se refiera y de lo que se juegue. Un 1 % de un coste enorme es mucho dinero, y un 1 % de un valor irrelevante es ruido. Además, la brecha se mide respecto a una cota concreta, y cotas distintas dan brechas distintas.

**«Los problemas difíciles en teoría son imposibles en la práctica.»** Tampoco. Que no exista un algoritmo rápido para el peor caso no impide que los casos reales se resuelvan bien. La dificultad teórica y la práctica son cosas separadas.

## Glosario bilingüe

- **Optimización discreta / discrete optimization**: búsqueda de la mejor decisión cuando las variables toman valores enteros o de sí o no.
- **Función objetivo / objective function**: la cuenta que mide cuánto vale cada decisión.
- **Restricción / constraint**: condición que toda decisión válida debe cumplir.
- **Solución factible / feasible solution**: decisión que cumple todas las restricciones.
- **Óptimo / optimum**: la mejor solución factible según el objetivo.
- **Variable binaria / binary variable**: variable que solo toma los valores 0 o 1.
- **Programa entero / integer program**: modelo con variables enteras y relaciones lineales.
- **Entero mixto / mixed integer**: modelo con variables enteras y continuas a la vez.
- **Mochila / knapsack**: elegir objetos con peso y valor bajo un límite de capacidad.
- **Cobertura de conjuntos / set cover**: escoger los subconjuntos más baratos cuya unión contenga todo.
- **Empaquetamiento / packing**: escoger subconjuntos que no se solapen.
- **Relajación / relaxation**: versión del problema con restricciones suavizadas o eliminadas.
- **Relajación lineal / linear relaxation**: la relajación que permite fracciones en las variables enteras.
- **Cota / bound**: número que el óptimo no puede superar o no puede bajar de él.
- **Brecha de integralidad / integrality gap**: diferencia entre el óptimo entero y el de su relajación lineal.
- **Brecha de optimalidad / optimality gap**: diferencia entre la mejor solución conocida y la mejor cota.
- **Ramificar y acotar / branch and bound**: búsqueda en árbol con poda por cotas.
- **Plano de corte / cutting plane**: desigualdad que elimina una solución fraccionaria sin perder soluciones enteras.
- **Ramificar y cortar / branch and cut**: *branch and bound* con cortes añadidos en los nodos.
- **Satisfacibilidad / satisfiability (SAT)**: pregunta de si una fórmula lógica puede hacerse cierta.
- **Cláusula / clause**: disyunción de literales.
- **Literal / literal**: una variable lógica o su negación.
- **Forma normal conjuntiva / conjunctive normal form (CNF)**: fórmula escrita como conjunción de cláusulas.
- **MaxSAT**: variante que busca cumplir el mayor número posible de cláusulas.
- **Cláusula dura y blanda / hard and soft clause**: obligatoria frente a preferida.
- **Satisfacción de restricciones / constraint satisfaction**: encontrar valores que cumplan reglas, sin objetivo.
- **Propagación / propagation**: reducción de dominios por la acción de las restricciones.
- **Simetría / symmetry**: cambio que transforma una solución en otra equivalente.
- **Heurística / heuristic**: regla práctica sin garantía de calidad.
- **Metaheurística / metaheuristic**: marco general de búsqueda que guía a otras heurísticas.
- **Algoritmo de aproximación / approximation algorithm**: método con una garantía demostrada de calidad.
- **Vecindario / neighborhood**: soluciones que se obtienen con un cambio pequeño.
- **Óptimo local / local optimum**: solución sin mejora en su vecindario.
- **Certificado / certificate**: prueba corta y comprobable de una afirmación.
- **Benchmark / benchmark**: conjunto de instancias y reglas para comparar métodos.
- **Escenario / scenario**: una versión posible de los datos inciertos.
- **Robusto / robust**: que rinde de forma aceptable en todos los escenarios considerados.

## Al terminar podrás

- Escribir un problema de decisión como modelo: variables, restricciones y objetivo, y reconocer si es binario, entero o mixto.
- Traducir reglas como «como mucho uno», «si A entonces B» o «A o B» en desigualdades sobre variables binarias.
- Explicar con tus palabras por qué un problema entero es más difícil que su versión continua.
- Calcular una relajación lineal sencilla y usarla como cota de la solución entera.
- Distinguir sin ambigüedad un algoritmo exacto, uno aproximado y una heurística, y decir qué promete cada uno.
- Seguir paso a paso un *branch and bound* en una instancia pequeña y justificar cada poda.
- Escribir una fórmula como cláusulas y comprobar si es satisfacible, y decir qué cambia al pasar a MaxSAT.
- Leer una garantía de aproximación como un peor caso y no como un resultado típico.
- Aplicar una búsqueda local sencilla y reconocer cuándo se ha quedado en un óptimo local.
- Calcular una brecha de optimalidad y decir respecto a qué la mides.
- Diseñar una comparación de métodos que otra persona pueda repetir.
- Plantear una decisión con datos inciertos como un conjunto de escenarios y comparar criterios.

## El hilo entre las clases

El bloque cuenta una sola historia en cuatro actos.

En el primer acto se aprende a **hablar el idioma**. La programación entera, el modelado binario y las restricciones lógicas permiten traducir problemas del mundo a variables y desigualdades. *Set cover*, *knapsack* y los problemas de cobertura, empaquetamiento y asignación son los casos de estudio que se repiten una y otra vez, porque son pequeños, claros y representativos.

En el segundo acto se **busca la certeza**. Las relajaciones lineales dan cotas, *branch and bound* las usa para podar, los planos de corte las aprietan y *branch and cut* junta todo. La programación dinámica ofrece otro camino exacto cuando la estructura lo permite. Aquí aparece la idea de que resolver bien es construir una prueba de que no hay nada mejor.

En el tercer acto se **cambia de lenguaje**. SAT, CNF, MaxSAT, la satisfacción de restricciones, las simetrías y CP-SAT presentan otra forma de modelar y otra familia de herramientas. Lo que se pierde en comodidad numérica se gana en capacidad de aprender de los fallos.

En el cuarto acto se **admite la realidad**. A veces no se puede esperar al óptimo, y entonces entran las heurísticas, la aproximación con garantía, la búsqueda local y las metaheurísticas. Pero con ellas llega la obligación de medir: cotas, certificados, brecha, *benchmarks* reproducibles y modelos robustos ante datos inciertos.

Si tuvieras que quedarte con una sola frase, sería esta: cada solución debe llegar acompañada de una prueba de lo que se sabe de ella. La cota inferior sale de una solución, la superior de una relajación, y la distancia entre las dos es la medida honesta de tu ignorancia.

## Debates abiertos y límites

**Teoría y práctica.** Los resultados de dificultad en el peor caso dicen que, salvo que ocurra algo inesperado en la teoría de la complejidad, no existe un método rápido para todos los problemas del bloque. Sin embargo, los resolutores modernos manejan instancias gigantescas. Por qué funcionan tan bien en la práctica es una cuestión que sigue estudiándose; la explicación suele combinar estructura real de los datos, buenos algoritmos de búsqueda y mucha ingeniería.

**Qué cuenta como evidencia.** No hay acuerdo universal sobre cuántas instancias, qué tipo de instancias y qué medidas bastan para afirmar que un método es mejor que otro. Lo que sí hay es consenso en lo mínimo: publicar datos, código, semillas, versiones y límites de tiempo.

**Metaheurísticas y metáforas.** Se han propuesto muchos métodos inspirados en la naturaleza, y una parte de la comunidad cuestiona que algunos aporten algo nuevo más allá de la metáfora. Aquí se mantiene una postura prudente: un método vale por lo que demuestran sus experimentos, no por su historia.

**Robustez frente a optimalidad.** Una decisión óptima para un escenario puede ser frágil. Una decisión robusta renuncia a parte del rendimiento para ganar estabilidad. Cuánto sacrificar es una pregunta de valores, no solo de matemáticas, y depende del contexto.

**Límites del modelo.** Todo modelo simplifica. Un horario óptimo según tus restricciones puede ser pésimo si olvidaste una regla importante. La optimización es tan buena como el modelo, y modelar bien exige conocer el problema real y conversar con quien lo vive.

**Límites del bloque.** Este bloque no cubre la optimización continua no lineal, la programación estocástica en profundidad ni los métodos de aprendizaje automático aplicados a optimización. Tampoco cubre decisiones personales, financieras o jurídicas. Los problemas son abstractos y los datos son ficticios.

## Cómo estudiar el bloque

Sigue la secuencia de la tabla, no los números de las clases. Dedica la primera semana al núcleo conceptual y deja la profundización para una segunda vuelta, porque en ella reaparecen las mismas ideas con más detalle.

Para cada clase, usa este ritmo. Lee la descripción de esta guía. Resuelve a mano el ejemplo más pequeño que se te ocurra, con tres o cuatro objetos o variables. Escribe el modelo en papel antes de tocar el ordenador. Después, si quieres, comprueba con unas pocas líneas de Python, como las de los ejemplos. Si el resultado no coincide con el tuyo, no lo corrijas: busca primero dónde discrepan.

Hay cuatro ejercicios de entrenamiento que conviene repetir a lo largo del bloque. El primero, **enumerar para creer**: cada vez que aprendas un método, aplícalo a una instancia tan pequeña que puedas enumerar todas las soluciones y comprueba que coinciden. El segundo, **buscar el contraejemplo**: para cada heurística, intenta construir una instancia donde falle. El tercero, **dibujar el árbol**: para *branch and bound*, dibuja las ramas y anota la cota de cada nodo. El cuarto, **calcular la brecha**: en cada ejercicio, anota la mejor solución, la mejor cota y su diferencia.

Algunos consejos finales. Si algo no sale, reduce el problema: menos objetos, menos variables. Escribe siempre las unidades y qué mide cada variable. Anota qué esperas antes de calcular, porque eso te ayuda a descubrir errores de modelado. Y no te desanimes ante las ramas largas: seguir un árbol de nodos a mano es aburrido, pero es la mejor manera de entender por qué las cotas valen tanto.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las 27 clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los ocho ejemplos guiados de este documento y justificar cada paso.

Como prueba final, intenta lo siguiente sin mirar. Modela una mochila pequeña con variables binarias. Calcula su cota por relajación lineal. Haz un *branch and bound* con poda y di cuántos nodos te ahorraste. Escribe una fórmula en cláusulas y encuentra una asignación o demuestra que no existe. Construye un caso donde el voraz de cobertura use más conjuntos que el óptimo. Y calcula una brecha diciendo respecto a qué número la mides. Si lo logras con calma y con comprobación, estás listo para pasar al siguiente bloque.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las 27 de B32 son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Garey, M. R. y Johnson, D. S., *Computers and Intractability: A Guide to the Theory of NP-Completeness*: obra clásica sobre problemas difíciles, entre ellos mochila, cobertura y satisfacibilidad. Consulta en línea no verificada de la edición.
- Wolsey, L. A., *Integer Programming*: texto de referencia sobre programación entera, relajaciones, planos de corte y *branch and bound*. Consulta en línea no verificada de la edición.
- Vazirani, V. V., *Approximation Algorithms*: introducción a los algoritmos de aproximación, incluida la cobertura de conjuntos. Consulta en línea no verificada.
- Biere, A., Heule, M., van Maaren, H. y Walsh, T. (eds.), *Handbook of Satisfiability*: compendio sobre SAT y sus resolutores. Consulta en línea no verificada de la edición.
- Documentación oficial de OR-Tools sobre CP-SAT: descripción de la herramienta y de su modelado. Consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B31 Optimización clásica](../B31/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B33 Simulación →](../B33/README.md)**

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
