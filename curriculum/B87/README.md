<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 87 — Algoritmos cuánticos

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1702 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1702-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B86 Fundamentos cuánticos](../B86/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B88 Optimización cuántica →](../B88/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 87 — Algoritmos cuánticos](../../assets/diagramas/bloques/B87.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta que suena sencilla y no lo es: ¿en qué problemas un computador cuántico necesita menos pasos que uno clásico, y bajo qué condiciones esa ventaja es real? Viene después de B86, donde se aprendió el lenguaje: qubits, amplitudes, medición, puertas unitarias y circuitos. Ahora se usa ese lenguaje para estudiar algoritmos concretos y, sobre todo, para aprender a leerlos con ojo crítico.

Hay un hilo que recorre todo el bloque y conviene decirlo desde el principio. Un algoritmo cuántico no es «un programa más rápido». Es un procedimiento que prepara amplitudes, las hace interferir y mide al final. Esa interferencia funciona de maravilla en algunos problemas con estructura muy particular y no sirve de nada en otros. Por eso el bloque insiste en tres preguntas: qué se cuenta, quién paga cada paso y contra qué se compara.

Los protagonistas son pocos y se estudian a fondo. El primero es el algoritmo de Grover, que busca un elemento marcado dentro de una colección sin orden. El segundo es la amplificación de amplitud, que generaliza la idea de Grover a cualquier procedimiento que acierta con cierta probabilidad. El tercero es la estimación de amplitud, que usa esa maquinaria para medir una probabilidad con menos repeticiones que el muestreo clásico. El cuarto es la transformada cuántica de Fourier y la estimación de fase que se apoya en ella. A continuación aparecen tres algoritmos históricos, Deutsch-Jozsa, Simon y Shor, que sirven para entender de dónde vienen las ventajas grandes y por qué son tan específicas.

La otra mitad del bloque no trata de algoritmos sino de costos. Un oráculo, la caja negra que marca soluciones, hay que construirlo. Los datos hay que cargarlos. Los circuitos tienen una profundidad y un número de puertas que determinan si caben en una máquina real. Los qubits físicos son ruidosos y hay que agruparlos para formar qubits lógicos. Y todo eso se compara con lo que un computador clásico bien programado, o un simulador, puede hacer hoy.

Una advertencia de honestidad que atraviesa el documento. Distinguiremos cuatro cosas que en las noticias suelen mezclarse: la teoría (un teorema sobre un modelo), la simulación (un programa clásico que imita un circuito cuántico pequeño), el resultado experimental (lo que una máquina concreta hizo en una fecha concreta) y la afirmación comercial (lo que una empresa o un titular dice que hará). Cada una tiene un peso distinto y ninguna debe presentarse como si fuera otra. En este texto no encontrarás cifras de rendimiento de máquinas reales, porque cualquier número de ese tipo cambia con el tiempo y debe verificarse con fuente primaria.

También hay un límite que conviene fijar ya, porque este programa trata de azar. Ni la inteligencia artificial ni la computación cuántica pueden predecir un sorteo genuinamente aleatorio. Si los resultados son independientes y uniformes, no hay patrón que buscar, y ningún algoritmo, por sofisticado que sea, saca información de donde no la hay. Grover acelera la búsqueda de algo que existe y se puede reconocer; no adivina el futuro. La clase final del bloque retoma este punto con calma.

Este documento es una guía de estudio. Explica lo que se estudia en cada clase, cómo se conectan las clases entre sí y qué se espera que domines al final. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Nada de lo que sigue debe leerse como una clase terminada ni como un resultado revisado por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

El bloque tiene dos prerrequisitos: [B10](../B10/README.md), que enseña complejidad discreta, y [B86](../B86/README.md), que presenta los fundamentos cuánticos. Cada uno aporta algo distinto, y sin cualquiera de los dos el bloque se vuelve un catálogo de frases sin sentido.

De B10 llega el vocabulario para comparar costos. Decir que un algoritmo «necesita raíz de N pasos frente a N pasos» es un enunciado de complejidad. Hay que saber qué es una notación asintótica, qué diferencia hay entre el peor caso y el caso promedio, y por qué una constante grande puede borrar una ventaja que parecía enorme. B10 deja además una idea madura: que un problema sea difícil de calcular no significa que sea imposible, ni que sea impredecible. Eso viene bien aquí, porque la computación cuántica se presenta a veces como magia, y B10 vacuna contra ese entusiasmo.

De B86 llega todo lo que se necesita para describir un circuito. Se usa el qubit y la regla de Born, que dice que la probabilidad de un resultado es el cuadrado del módulo de su amplitud. Se usan las matrices unitarias, que son las operaciones reversibles que preservan la normalización. Se usan la superposición, el entrelazamiento y la interferencia. Y se usa la idea de ruido, porque sin ella no se entiende por qué los qubits lógicos son tan costosos. Si algún símbolo de B86 se te ha olvidado, este es el momento de repasarlo; aquí se vuelven a explicar los imprescindibles, pero de forma breve.

Por qué viene antes de B88, que trata de optimización cuántica. Los métodos de B88, como QAOA o el recocido, no tienen garantías tan limpias como Grover o la estimación de fase. Conviene conocer primero los algoritmos con teoremas claros, para tener un patrón de comparación cuando lleguen los métodos heurísticos. Dicho de otro modo, B87 es el bloque donde las promesas cuánticas se pueden enunciar con precisión, y B88 es donde se discute qué pasa cuando la precisión se pierde.

Hay una razón más, de método. Este programa estudia el azar y la incertidumbre. Un algoritmo cuántico es, por construcción, un procedimiento probabilístico: sus resultados son aleatorios y se interpretan estadísticamente. Estudiarlo obliga a repasar probabilidad de éxito, repetición de experimentos y error de estimación, que son conceptos del corazón del programa. Y el programa también enseña a no dejarse llevar por afirmaciones espectaculares, que es justo lo que este tema pone a prueba.

## Antes de empezar

No necesitas conocimientos de física. Necesitas tres cosas: cierta soltura con vectores y matrices pequeñas, comprender qué es una amplitud compleja y cómo se convierte en probabilidad, y estar cómodo con la idea de contar pasos de un algoritmo. Todo lo demás se explica aquí.

Un repaso mínimo de B86 para que el texto sea autosuficiente. Un estado de n qubits se describe con una lista de 2 elevado a n números complejos llamados amplitudes. La regla de Born dice que, al medir, el resultado k aparece con probabilidad igual al cuadrado del módulo de la amplitud número k. Las amplitudes deben cumplir que esas probabilidades sumen uno; eso es la normalización. Una puerta es una matriz unitaria: no cambia la normalización y se puede deshacer. Y la interferencia es el fenómeno por el cual amplitudes del mismo camino se suman o se restan, de modo que ciertos resultados se vuelven más probables y otros casi imposibles.

Verás tres tipos de ejemplos. Los primeros son numéricos y se comprobaron con código antes de escribirlos. Los segundos son pequeños casos que puedes seguir a mano, como buscar entre ocho elementos. Los terceros son casos de análisis, donde no hay un número que calcular sino una afirmación que evaluar: ¿qué se está contando?, ¿qué falta?, ¿contra qué se compara?

Dos hábitos te ayudarán. El primero es escribir siempre, al lado de cualquier cifra, la unidad que se cuenta: consultas al oráculo, puertas, qubits, segundos. Una cifra sin unidad es una trampa. El segundo es preguntarte, ante cada ventaja anunciada, cuál es la línea base clásica. Una ventaja «frente a nada» no es una ventaja.

Una nota de notación. Usaremos N para el tamaño de la colección en la que se busca, n para el número de qubits, de modo que N vale 2 elevado a n cuando los elementos se codifican en binario, y la letra griega theta para un ángulo. El símbolo con raíz cuadrada se lee «raíz de N». Los símbolos nuevos se explican la primera vez que aparecen, y en el glosario del final encontrarás los términos con su equivalente en inglés. Dentro del código, los números usan punto decimal; en el texto usamos la coma.

## Mapa del bloque

El bloque tiene veintisiete clases en dos fases. La primera, de núcleo conceptual, reúne diez clases: Grover, Oráculos, Amplificación de amplitud, Estimación de amplitud, QFT, Estimación de fase, Complejidad de consultas, Costos de datos, Simulación clásica y Límites. La segunda, de profundización y transferencia, reúne diecisiete clases que detallan, conectan y ponen a prueba las anteriores, desde la derivación geométrica de Grover hasta los límites de predicción de eventos independientes.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  O[Oráculos] --> G[Grover]
  G --> AA[Amplificación de amplitud]
  AA --> EA[Estimación de amplitud]
  QF[QFT] --> EF[Estimación de fase]
  EF --> EA
  EF --> SH[Shor]
  QF --> SI[Simon]
  CQ[Complejidad de consultas] --> G
  CQ --> LI[Límites]
  G --> LI
  CD[Costos de datos] --> VP[Ventaja práctica]
  O --> CD
  SC[Simulación clásica] --> VP
  LI --> VP
  VP --> PE[Límites de predicción]
```

Léelo de arriba abajo y de izquierda a derecha. Los oráculos son la entrada de Grover, porque Grover necesita una caja que reconozca la solución. La amplificación de amplitud es Grover visto en general, y la estimación de amplitud la combina con la estimación de fase, que a su vez se apoya en la transformada de Fourier. La complejidad de consultas da el marco para decir «cuántos pasos», y los límites dicen cuántos pasos son imprescindibles. Todo desemboca en la caja de la derecha: la ventaja práctica, que depende de datos, simulación clásica y límites a la vez. Y de ahí se llega al último resultado negativo, el más importante para un programa sobre azar: no se pueden predecir eventos independientes.

La primera figura es una imagen geométrica. Muestra la idea que permite entender Grover sin fórmulas pesadas: el estado vive en un plano, y cada iteración lo gira un ángulo fijo hacia el estado buscado.

![Grover como rotación en un plano, con las posiciones tras cero, una, dos y tres iteraciones para dieciséis elementos](../../assets/diagrams/B87/01-grover-rotacion.svg)

El eje vertical es el estado marcado, la solución. El eje horizontal es la mezcla uniforme de todos los demás. El estado inicial, que reparte las amplitudes por igual entre los dieciséis elementos, queda muy cerca del eje horizontal: forma un ángulo de unos catorce grados y medio, porque la probabilidad de acertar a ciegas es solo uno entre dieciséis. Cada iteración suma al ángulo el doble de ese valor. Tras una iteración el ángulo es de unos cuarenta y tres grados, tras dos de unos setenta y dos, tras tres de unos ciento uno. Fíjate en el detalle: con tres iteraciones el vector ya se pasó de la vertical. La probabilidad de acertar es casi máxima, pero si se sigue girando, baja. En la figura la probabilidad pasa de 0,0625 al principio a 0,4727, 0,9084 y 0,9613. Ese es el gran mensaje geométrico: en Grover hay que parar a tiempo.

La segunda figura trata del otro mensaje del bloque, el de los costos.

![Cadena de cinco etapas de un algoritmo cuántico con los costos que suelen quedar fuera del titular](../../assets/diagrams/B87/02-cadena-de-costos.svg)

Las cinco cajas de arriba son las etapas: cargar los datos, construir el oráculo, aplicar el algoritmo, medir y repetir, y verificar el resultado. Las cajas punteadas de abajo recuerdan el costo de cada una. Muchas presentaciones de un algoritmo cuántico muestran solo la tercera caja, donde ocurre la ganancia teórica, y callan las otras. El resto del bloque se dedica a rellenar esas cajas con rigor.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B87-C01 — Grover](B87-C01.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C02 — Oráculos](B87-C02.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C03 — Amplificación de amplitud](B87-C03.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C04 — Estimación de amplitud](B87-C04.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C05 — QFT](B87-C05.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C06 — Estimación de fase](B87-C06.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C07 — Complejidad de consultas](B87-C07.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C08 — Costos de datos](B87-C08.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C09 — Simulación clásica](B87-C09.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C10 — Límites](B87-C10.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C11 — Oráculos y su costo de construcción](B87-C11.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C12 — Búsqueda no estructurada](B87-C12.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C13 — Derivación geométrica de Grover](B87-C13.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C14 — Probabilidad de éxito y número de iteraciones](B87-C14.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C15 — Estimación de amplitud y error](B87-C15.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C16 — Transformada cuántica de Fourier](B87-C16.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C17 — Algoritmo de Deutsch-Jozsa](B87-C17.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C18 — Algoritmo de Simon](B87-C18.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C19 — Shor como fundamento de riesgo criptográfico](B87-C19.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C20 — Complejidad clásica y cuántica](B87-C20.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C21 — Qubit lógico frente a físico](B87-C21.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C22 — Costo de preparación de datos](B87-C22.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C23 — Profundidad y conteo de puertas](B87-C23.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C24 — Simulación clásica y comparación](B87-C24.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C25 — Corrección de errores introductoria](B87-C25.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C26 — Ventaja teórica frente a práctica](B87-C26.md) | 📝 ficha (por desarrollar) | B10, B86 |
| [B87-C27 — Límites de predicción de eventos independientes](B87-C27.md) | 📝 ficha (por desarrollar) | B10, B86 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar; el temario está revisado, pero su redacción completa está pendiente y ninguna se considera completa sin revisión humana independiente.

### B87-C01 — Grover

La pregunta de esta clase es cuántas veces hay que consultar una colección sin orden para encontrar el elemento que cumple una condición. Clásicamente no hay truco: en promedio hay que mirar la mitad de los elementos, y en el peor caso, todos. El algoritmo de Grover reduce ese número a algo del orden de la raíz de N consultas, gracias a la interferencia.

La idea central es amplificar poco a poco la amplitud del elemento correcto. Se empieza con todas las amplitudes iguales. En cada ronda se invierte el signo de la amplitud de la solución y luego se reflejan todas las amplitudes respecto de su promedio. El resultado neto es que la solución crece y las demás encogen.

Un ejemplo breve: con ocho elementos y uno marcado, dos rondas llevan la probabilidad de acierto a 0,9453, según se comprueba con una simulación sencilla. Lo que más cuesta es entender que más rondas no son mejores: una tercera ronda baja la probabilidad a 0,3301. La clase conecta con Oráculos, que explica la caja que reconoce la solución, y con Derivación geométrica de Grover, que la reinterpreta como un giro.

### B87-C02 — Oráculos

La pregunta es cómo le explicamos al computador cuál es la solución sin decirle dónde está. Un oráculo es un circuito que, al recibir un candidato, devuelve si cumple o no la condición. En Grover, además, lo hace de forma reversible: cambia el signo de la amplitud de los candidatos que sirven.

La idea central es que un oráculo es una caja negra solo en el modelo teórico. En la práctica es un circuito que alguien tiene que diseñar, y ese diseño cuesta puertas, qubits auxiliares y tiempo. Por eso, cuando se dice que Grover usa raíz de N consultas, se está contando el número de veces que se llama a la caja, no lo que cuesta construirla.

Un ejemplo: para buscar una clave que cumpla cierta verificación, el oráculo es el propio verificador convertido en circuito reversible. Si verificar cuesta mil puertas, cada consulta cuesta mil puertas. Lo que suele costar es aceptar que el oráculo es parte del problema y no un regalo. La clase se conecta con Grover, que lo necesita; con Costos de datos, que trata de otras partidas ocultas; y con Oráculos y su costo de construcción, que profundiza la contabilidad.

### B87-C03 — Amplificación de amplitud

Aquí la pregunta es si el truco de Grover sirve para algo más que buscar en una lista. Sí: sirve para mejorar cualquier procedimiento que acierte con cierta probabilidad. La amplificación de amplitud toma un algoritmo que produce una respuesta buena con probabilidad p y lo transforma en uno que acierta con probabilidad cercana a uno, tras un número de repeticiones del orden de uno dividido por la raíz de p.

La idea central es la misma rotación de Grover, pero con un punto de partida arbitrario. En vez de la mezcla uniforme se parte del estado que deja el algoritmo original. Si ese algoritmo acierta con probabilidad p, el ángulo inicial cumple que su seno al cuadrado vale p, y cada ronda lo gira el doble de ese ángulo.

Un ejemplo: un procedimiento que acierta una de cada cien veces necesita, clásicamente, unas cien repeticiones esperadas; con amplificación, del orden de diez rondas. Lo difícil es recordar que cada ronda incluye ejecutar el procedimiento original y su inverso, así que no es gratis. Conecta con Grover como caso particular y con Estimación de amplitud, su hermana.

### B87-C04 — Estimación de amplitud

La pregunta es cuánto vale una probabilidad que el circuito produce, sin tener que ejecutarlo miles de veces. Clásicamente se estima repitiendo y contando, y el error baja como uno sobre la raíz del número de repeticiones. La estimación de amplitud combina la amplificación con la estimación de fase y logra que el error baje como uno sobre el número de aplicaciones del circuito, lo que es una ganancia cuadrática.

La idea central es que el operador de Grover gira con un ángulo que depende de la probabilidad buscada. Medir ese ángulo con estimación de fase equivale a medir la probabilidad. Es una forma ingeniosa de convertir un problema de estadística en un problema de frecuencias.

Un ejemplo: para una probabilidad de 0,3 y doscientas cincuenta y seis aplicaciones del operador, la cota de error es de unos 0,0114; el muestreo clásico necesita unas 1.616 muestras para tener esa desviación típica. Lo que cuesta es la letra pequeña: las constantes, el ruido y la profundidad del circuito. Conecta con Amplificación de amplitud, con Estimación de fase y con Estimación de amplitud y error.

### B87-C05 — QFT

La pregunta es cómo se hace una transformada de Fourier sobre las amplitudes de un estado. La transformada cuántica de Fourier, abreviada QFT por sus siglas en inglés, es la versión cuántica de la transformada discreta de Fourier clásica: cambia de la base de posiciones a la base de frecuencias.

La idea central es que se puede implementar con muy pocas puertas. Para n qubits basta con un número de puertas del orden de n al cuadrado, cuando la lista de amplitudes tiene 2 elevado a n entradas. Eso parece un salto enorme respecto de la versión clásica, pero tiene una trampa: no puedes leer todas las amplitudes resultantes, solo medir una vez.

Un ejemplo: la QFT sobre diez qubits necesita cincuenta y cinco puertas elementales, contando diez Hadamard y cuarenta y cinco de fase controlada, sin los intercambios finales. La clase cuesta porque exige pensar con fases complejas. Conecta con Estimación de fase, que la usa, y con Shor y Simon, que la aprovechan para detectar periodicidades.

### B87-C06 — Estimación de fase

La pregunta es cómo medir el ángulo con el que una operación unitaria gira un estado propio. Toda unitaria tiene estados especiales que solo se multiplican por un número de módulo uno, e^{2πiφ}; el número φ, la fase, es lo que se quiere averiguar.

La idea central es usar un registro de t qubits como regla de medir. Se aplica la unitaria controlada con potencias crecientes, y después la QFT inversa convierte la información de fase en un número binario que se lee al medir. Con t qubits se obtiene φ con una resolución de uno entre 2 elevado a t.

Un ejemplo: si φ vale exactamente 3/8 y se usan tres qubits, la medición devuelve 3 con probabilidad uno. Si φ vale 1/3, que no es una fracción binaria exacta, con tres qubits el resultado más probable es 3, con probabilidad 0,6878, y el vecino 2 aparece con 0,1749. Cuesta entender que la respuesta es una distribución y no un número único. Conecta con QFT, con Estimación de amplitud y con Shor.

### B87-C07 — Complejidad de consultas

La pregunta es cómo comparar algoritmos cuando lo único que se cuenta es cuántas veces se llama a una caja negra. En este modelo, el costo de un algoritmo es el número de consultas al oráculo, y todo lo demás se considera gratis. Es un modelo limpio que permite demostrar cosas con rigor.

La idea central es que, en ese modelo, se pueden probar cotas inferiores: ningún algoritmo, sea cual sea su ingenio, puede hacerlo con menos consultas que cierto número. Para la búsqueda no estructurada, las cotas dicen que raíz de N consultas es lo mejor posible en un computador cuántico, y que N es lo mejor posible en un computador clásico.

Un ejemplo: buscar entre un millón de elementos requiere en promedio unas 500.000 consultas clásicas y unas 785 cuánticas, contando solo consultas. Lo que cuesta es recordar que es un modelo y que el mundo real tiene otros costos. Conecta con la notación asintótica de B10, con Grover y con Límites.

### B87-C08 — Costos de datos

La pregunta es qué pasa con los datos: para que un algoritmo cuántico trabaje sobre ellos hay que cargarlos en amplitudes. Esa carga puede costar tanto como el problema entero. Si preparar el estado inicial requiere leer los N datos, el ahorro de Grover se pierde, porque ya se gastaron N pasos antes de empezar.

La idea central es separar el costo de acceder a los datos del costo de procesarlos. Existen modelos de memoria con acceso cuántico, pero su construcción física plantea problemas de ingeniería que siguen abiertos, y no debe darse por supuesta.

Un ejemplo: buscar un valor entre un millón de números ya guardados en una tabla. Si la tabla vive en memoria clásica, cargarla en un estado cuántico cuesta del orden de un millón de operaciones; las 785 rondas de Grover no mejoran el total. Cuesta mucho no olvidar esta partida. Conecta con Oráculos, con Costo de preparación de datos y con Ventaja teórica frente a práctica.

### B87-C09 — Simulación clásica

La pregunta es si un computador clásico puede imitar un circuito cuántico. La respuesta es sí, con un costo que crece de forma exponencial con el número de qubits en el método directo, que guarda las 2 elevado a n amplitudes.

La idea central es que la simulación clásica sirve a la vez de laboratorio y de vara de medir. Como laboratorio, permite probar algoritmos pequeños sin máquina cuántica. Como vara, marca hasta dónde llega la capacidad clásica: un circuito que se puede simular no demuestra ventaja alguna.

Un ejemplo de memoria: con 30 qubits y 16 bytes por amplitud compleja hacen falta 16 gibibytes; con 40 qubits, 16 tebibytes. Cuesta entender que existen simulaciones más astutas para circuitos con estructura, que no necesitan todas las amplitudes. Conecta con Simulación clásica y comparación, con Límites y con Ventaja teórica frente a práctica.

### B87-C10 — Límites

La pregunta es qué no puede hacer un algoritmo cuántico. Es tan importante como saber qué puede. La clase estudia resultados negativos: para la búsqueda no estructurada, el orden de raíz de N consultas es óptimo; para problemas generales no existe una aceleración exponencial garantizada; y la computación cuántica no resuelve por sí sola los problemas difíciles de la complejidad clásica.

La idea central es que la ventaja cuántica es una excepción que se gana con estructura, y no una propiedad general. Cuando el problema no tiene estructura que explotar, solo se obtiene una ganancia cuadrática, y en muchos casos ni eso.

Un ejemplo: buscar una aguja en un pajar sin pistas ofrece a lo sumo el paso de N a raíz de N. Lo que cuesta es abandonar la idea popular de que lo cuántico «prueba todo a la vez». Conecta con Complejidad de consultas, con Complejidad clásica y cuántica, y con Límites de predicción de eventos independientes.

### B87-C11 — Oráculos y su costo de construcción

La pregunta es cuánto cuesta realmente un oráculo cuando se implementa. Se estudia cómo convertir una comprobación clásica, como «¿esta cadena cumple la condición?», en un circuito reversible, y cuántos qubits auxiliares y puertas exige.

La idea central es que la reversibilidad obliga a conservar información. Un cálculo clásico puede descartar resultados intermedios; uno cuántico debe deshacerlos para que no estropeen la interferencia. Eso se traduce en recomputar al revés, lo que duplica aproximadamente el trabajo.

Un ejemplo: si el verificador clásico usa mil puertas, el oráculo reversible usa del orden de dos mil, y Grover con 785 consultas necesitaría del orden de un millón y medio de puertas. Cuesta aceptar que el oráculo domina el costo total. Conecta con Oráculos, con Profundidad y conteo de puertas y con Costo de preparación de datos.

### B87-C12 — Búsqueda no estructurada

La pregunta es qué significa exactamente «sin estructura». Un problema de búsqueda no estructurada es aquel en que la única forma de saber si un candidato sirve es preguntar por él, sin pistas de orden, vecindad ni jerarquía.

La idea central es que la estructura es lo que ahorra pasos. Una lista ordenada se busca por bisección en un número de pasos del orden del logaritmo de N, mucho menos que la raíz. Grover brilla solo cuando no hay orden que aprovechar.

Un ejemplo: encontrar un nombre en una agenda ordenada alfabéticamente se hace en unas veinte consultas entre un millón de entradas, porque cada consulta descarta la mitad. Buscar el único teléfono que cumple una propiedad arbitraria sin índice exige mirar. Cuesta distinguir los problemas realmente sin estructura de los que parecen serlo. Conecta con Grover, con Límites y con Complejidad clásica y cuántica.

### B87-C13 — Derivación geométrica de Grover

La pregunta es por qué Grover funciona, y la respuesta es una imagen: un plano con dos ejes y un giro. Se agrupan todos los estados en dos montones, el marcado y el resto, y se muestra que el estado queda siempre dentro del plano que generan ambos.

La idea central es que las dos operaciones de cada ronda, el cambio de signo del oráculo y la reflexión respecto del promedio, son dos reflexiones. Y dos reflexiones seguidas componen una rotación de un ángulo igual al doble del ángulo entre los dos ejes de reflexión. Ese ángulo vale el doble de theta, donde el seno de theta es uno sobre la raíz de N.

Un ejemplo con dieciséis elementos: theta vale unos 14,48 grados, y tras tres rondas el ángulo es de unos 101,4 grados. Cuesta el vaivén entre álgebra y dibujo. Conecta con la primera figura del bloque, con Probabilidad de éxito y número de iteraciones y con Amplificación de amplitud.

### B87-C14 — Probabilidad de éxito y número de iteraciones

La pregunta es cuántas rondas conviene hacer y con qué probabilidad se acierta. Tras k rondas, la probabilidad de medir la solución es el seno al cuadrado de (2k más 1) veces theta. Se maximiza cuando (2k más 1) veces theta se acerca a noventa grados, lo que da k cercano a pi cuartos por la raíz de N.

La idea central es que el número de rondas es un parámetro que hay que acertar. Pasarse es tan malo como quedarse corto, y el éxito oscila de forma periódica. Si no se conoce el número de soluciones, existen variantes que prueban con rondas elegidas al azar.

Un ejemplo: para N igual a un millón, k óptimo es 785 y la probabilidad es casi uno; con 1.570 rondas, el doble, la probabilidad cae prácticamente a cero. Con N igual a cuatro, una sola ronda da probabilidad exactamente uno. Cuesta aceptar que más esfuerzo empeora el resultado. Conecta con Derivación geométrica y con Estimación de amplitud y error.

### B87-C15 — Estimación de amplitud y error

La pregunta es cuán precisa es la estimación de amplitud y cómo se relaciona el error con el número de aplicaciones. Con M aplicaciones del operador de Grover, el error de la probabilidad estimada se acota por dos pi veces la raíz de p(1 menos p) dividida entre M, más pi al cuadrado entre M al cuadrado.

La idea central es que el error baja como uno sobre M y no como uno sobre la raíz de M, que es lo que logra el muestreo clásico. A la vez, la probabilidad de que la estimación caiga dentro de esa cota no es uno sino un valor algo mayor que ocho sobre pi al cuadrado, es decir, cerca de 0,81. Se refuerza repitiendo.

Un ejemplo: con p igual a 0,3, M igual a 1.024 da una cota de unos 0,0028, que exigiría unas 26.400 muestras clásicas para igualar la desviación típica. Cuesta recordar que son cotas teóricas con ruido ausente. Conecta con Estimación de amplitud, con Estimación de fase y con Ventaja teórica frente a práctica.

### B87-C16 — Transformada cuántica de Fourier

La pregunta es cómo está construida por dentro la QFT y por qué es tan económica. Se estudia su circuito: una puerta de Hadamard por qubit y puertas de fase controlada cuyo ángulo se divide a la mitad en cada paso, además de unos intercambios finales que invierten el orden de los qubits.

La idea central es que la estructura recursiva de la transformada de Fourier se traduce en un circuito de profundidad del orden de n al cuadrado, mientras que la transformada rápida clásica necesita del orden de N por logaritmo de N operaciones sobre N números.

Un ejemplo: para n igual a 4 hacen falta cuatro puertas Hadamard y seis de fase controlada; para n igual a 20, veinte y 190. Cuesta no confundir eficiencia del circuito con eficiencia del cálculo completo, ya que leer el resultado destruye casi toda la información. Conecta con QFT, con Estimación de fase y con Shor.

### B87-C17 — Algoritmo de Deutsch-Jozsa

La pregunta es si una función dada por oráculo es constante o está equilibrada, es decir, vale cero en la mitad de las entradas y uno en la otra mitad, sabiendo que es una de las dos cosas. Clásicamente, de forma determinista, en el peor caso hay que hacer 2 elevado a (n menos 1) más 1 consultas; para n igual a 10 son 513.

La idea central es que un computador cuántico lo decide con una sola consulta, usando interferencia: si la función es constante, todas las amplitudes se suman en el estado cero; si está equilibrada, se cancelan allí.

Un ejemplo: con diez bits, una consulta frente a 513. Cuesta ver que la comparación es con un algoritmo clásico determinista; si se admite un pequeño error, un algoritmo clásico aleatorio resuelve el problema con unas pocas consultas, y la ventaja se reduce muchísimo. Conecta con Simon, con Complejidad de consultas y con Ventaja teórica frente a práctica.

### B87-C18 — Algoritmo de Simon

La pregunta es cómo encontrar un patrón oculto en una función que cumple una promesa: existe una cadena secreta s tal que la función da el mismo valor en dos entradas exactamente cuando difieren en s. El algoritmo de Simon halla s con un número de consultas que crece de forma lineal en n, mientras que cualquier método clásico necesita un número que crece de forma exponencial, del orden de la raíz de 2 elevado a n.

La idea central es que cada ejecución entrega una ecuación lineal sobre bits que s debe cumplir, y con unas n ecuaciones independientes se resuelve el sistema. Es un problema de promesa, artificial, pero fue históricamente un hito porque exhibió una separación exponencial en el modelo de consultas.

Un ejemplo: para n igual a 10, la raíz de 2 elevado a 10 es 32, un orden de magnitud clásico frente a unas diez ejecuciones cuánticas. Cuesta aceptar que no es un problema práctico. Conecta con QFT, Deutsch-Jozsa y Shor.

### B87-C19 — Shor como fundamento de riesgo criptográfico

La pregunta es por qué se habla tanto de este algoritmo. El algoritmo de Shor factoriza enteros y calcula logaritmos discretos en tiempo polinómico en un computador cuántico, y varios sistemas de cifrado de clave pública descansan en que esos problemas son difíciles para máquinas clásicas.

La idea central es que factorizar se reduce a encontrar el período de una función, y encontrar períodos es lo que la QFT y la estimación de fase hacen bien. Ejemplo pequeño: para factorizar 15 con base 7, las potencias de 7 módulo 15 son 1, 7, 4, 13, 1, así que el período es 4; el máximo común divisor de 7 al cuadrado menos 1 y 15 es 3, y el de 7 al cuadrado más 1 y 15 es 5.

El riesgo es una cuestión de planificación de largo plazo, no de alarma: depende de máquinas con corrección de errores que hoy no existen a la escala necesaria, y las fechas deben verificarse con fuentes oficiales. Se estudia el concepto, no cómo atacar sistema alguno. Conecta con Estimación de fase, con Qubit lógico frente a físico y con Corrección de errores.

### B87-C20 — Complejidad clásica y cuántica

La pregunta es cómo se ubican los problemas cuánticos en el mapa de la complejidad de B10. Se introduce la clase de problemas que un computador cuántico resuelve en tiempo polinómico con error acotado, y se explica su relación probable, pero no demostrada, con las clases clásicas.

La idea central es que se desconoce si los computadores cuánticos resuelven en tiempo polinómico problemas NP-completos, y la opinión extendida es que no. Lo cuántico no equivale a un salto a «lo imposible».

Un ejemplo: Grover sirve para acelerar de forma cuadrática la búsqueda de soluciones en un problema NP, pero un tiempo exponencial dividido por una raíz sigue siendo exponencial. Con 2 elevado a 40 candidatos, Grover necesita del orden de 823.000 consultas en lugar de más de medio billón, una gran mejora práctica que no cambia la clase. Cuesta separar mejoras de constante de mejoras de clase. Conecta con B10, con Límites y con Ventaja teórica frente a práctica.

### B87-C21 — Qubit lógico frente a físico

La pregunta es cuántos qubits reales hacen falta para obtener uno fiable. Un qubit físico es el sistema que realmente se construye y sufre ruido; un qubit lógico es un qubit protegido, codificado en muchos físicos con redundancia.

La idea central es que la tasa de error de las puertas condiciona el tamaño de los algoritmos. Sin corrección de errores, solo caben circuitos cortos. Con ella, cada qubit lógico consume una cantidad de físicos que depende del código y del ruido, y por eso cualquier cifra de «qubits» anunciada debe aclarar de cuál de los dos tipos habla.

Un ejemplo de lectura: un titular que dice «mil qubits» puede referirse a mil físicos, que quizá den solo un puñado de lógicos útiles. Cuesta la costumbre de comparar peras con manzanas. Conecta con Corrección de errores introductoria, con Profundidad y conteo de puertas y con Shor.

### B87-C22 — Costo de preparación de datos

La pregunta es cómo se convierte un vector de números clásicos en un estado cuántico. Se estudian los métodos de codificación por amplitudes, por ángulos y por base, y su costo en puertas.

La idea central es que cargar N números arbitrarios en amplitudes exige, en general, del orden de N operaciones. Hay casos con estructura, como distribuciones conocidas o datos generados por una fórmula, donde la carga es barata; en el caso general, no.

Un ejemplo: preparar una distribución uniforme sobre 2 elevado a n elementos cuesta solo n puertas Hadamard, pero preparar una distribución arbitraria de un millón de valores cuesta del orden de un millón de pasos. Cuesta ver que el truco de la carga barata solo vale para datos con forma conocida. Conecta con Costos de datos, con Oráculos y su costo de construcción y con Ventaja teórica frente a práctica.

### B87-C23 — Profundidad y conteo de puertas

La pregunta es qué tamaño tiene un circuito y por qué eso importa. El conteo de puertas es el número total de operaciones; la profundidad es el número de capas que deben ejecutarse en secuencia, y es lo que limita el tiempo mientras los qubits conservan su estado.

La idea central es que cada puerta tiene una probabilidad de fallo. Si cada una falla con probabilidad p y el circuito tiene G puertas, la probabilidad de que no falle ninguna es (1 − p) elevado a G. Circuitos largos sin corrección de errores acumulan error.

Un ejemplo con números ilustrativos: si cada puerta falla con probabilidad 0,001, un circuito de mil puertas sale bien con probabilidad cercana a 0,37, y uno de diez mil, prácticamente nunca. Cuesta recordar que el conteo depende del conjunto de puertas disponible en el hardware. Conecta con Oráculos y su costo, con Qubit lógico frente a físico y con Corrección de errores.

### B87-C24 — Simulación clásica y comparación

La pregunta es cómo comparar con honestidad un resultado cuántico con su alternativa clásica. Se estudia qué línea base elegir, cómo medir tiempo y energía, y cuándo una simulación demuestra que no hay ventaja.

La idea central es que la comparación justa exige el mejor algoritmo clásico conocido, bien implementado, con los mismos datos y el mismo criterio de calidad. Comparar contra un método ingenuo fabrica ventajas que no existen. Un resultado que luego se simula clásicamente con un método mejor pierde su valor como prueba de ventaja.

Un ejemplo de análisis: se afirma que una máquina resolvió en minutos una tarea que un superordenador tardaría años. Las preguntas serían: ¿con qué algoritmo clásico?, ¿se optimizó?, ¿cuál era el criterio de acierto?, ¿se ha replicado? Cuesta la disciplina de no creer el titular. Conecta con Simulación clásica, con Ventaja teórica frente a práctica y con Límites.

### B87-C25 — Corrección de errores introductoria

La pregunta es cómo se protege la información cuántica del ruido. La idea de partida, tomada de la clásica, es la redundancia: repetir un bit tres veces y votar. En lo cuántico no se puede copiar un estado desconocido, así que se codifica la información en estados entrelazados y se miden síndromes, que revelan el error sin revelar el dato.

La idea central es que existe un umbral: si el ruido por puerta es menor que cierto valor, añadir más redundancia reduce el error lógico; si es mayor, lo empeora. El valor del umbral depende del código y del modelo de ruido, y debe consultarse en fuentes especializadas.

Un ejemplo clásico para entender: con tres copias y error independiente de 0,1 por copia, el voto falla con probabilidad 3 por 0,1 al cuadrado por 0,9 más 0,1 al cubo, es decir, 0,028, mejor que 0,1. Cuesta el cambio de intuición respecto de la copia. Conecta con Qubit lógico frente a físico, con Profundidad y conteo de puertas y con Shor.

### B87-C26 — Ventaja teórica frente a práctica

La pregunta es cuándo una ventaja que existe en el papel se convierte en ventaja en la práctica. Hay tres filtros sucesivos: que exista un teorema sobre un modelo, que sobreviva a los costos de datos, oráculo y ruido, y que supere al mejor método clásico real en un problema que alguien necesite resolver.

La idea central es contabilizar toda la cadena de la segunda figura. Una ganancia cuadrática, por ejemplo, exige que el tiempo de cada paso cuántico no sea mucho mayor que el clásico; con pasos mil veces más lentos, hace falta una colección enorme para compensar.

Un ejemplo: si un paso cuántico tarda mil veces más que uno clásico, Grover solo gana cuando raíz de N es menor que N dividido entre mil, es decir, para N mayores que un millón. Y eso sin contar la carga ni la corrección de errores. Cuesta evitar tanto el escepticismo reflejo como el entusiasmo ingenuo. Conecta con todo el bloque.

### B87-C27 — Límites de predicción de eventos independientes

La pregunta final es si algún algoritmo, cuántico o de inteligencia artificial, puede predecir un sorteo genuinamente aleatorio. La respuesta es no. Si los eventos son independientes y su distribución es uniforme, el historial no contiene información sobre el siguiente, y ninguna transformación de datos inexistentes crea información nueva.

La idea central es separar dos tareas. Buscar una solución que existe y se reconoce, como hace Grover, es una tarea computacional. Anticipar un resultado que aún no está determinado es una tarea de información, y ahí no hay ventaja que valga. Los modelos que parecen acertar en datos de azar lo hacen por sobreajuste a ruido, y se desinflan al evaluarse con datos nuevos.

Un ejemplo: un modelo entrenado con mil sorteos de una moneda justa puede alcanzar un acierto del 55 por ciento en su muestra por pura casualidad, y volver al cincuenta por ciento en datos nuevos. Cuesta aceptar que la ausencia de patrón es un resultado, no un fallo. Conecta con Límites, con Complejidad clásica y cuántica y con los bloques de probabilidad del programa.

## Conceptos clave paso a paso

Esta sección toma seis ideas que sostienen el bloque y las explica con calma, de la intuición a la definición y de ahí al error típico.

### Amplitud, probabilidad e interferencia

Una amplitud es un número, en general complejo, asociado a cada resultado posible de una medición. No es una probabilidad. La probabilidad se obtiene elevando al cuadrado el módulo de la amplitud. Esa diferencia lo cambia todo, porque las amplitudes pueden ser negativas o complejas y, por tanto, pueden cancelarse. Las probabilidades, en cambio, nunca se restan.

Piensa en dos olas en el agua. Si coinciden, se suman y forman una ola mayor; si una sube cuando la otra baja, se anulan. La interferencia cuántica es algo análogo con las amplitudes. Un algoritmo cuántico se diseña para que los caminos que llevan a respuestas incorrectas se cancelen y los que llevan a la correcta se refuercen. La analogía tiene un límite: las olas del agua son reales y se ven; las amplitudes no se pueden observar directamente, solo sus efectos al medir.

El error típico es pensar que el computador cuántico «prueba todas las respuestas a la vez y elige la buena». No es así. Prepara una superposición, sí, pero al medir solo se obtiene un resultado, y sin interferencia bien diseñada ese resultado sería uno cualquiera. Todo el arte del algoritmo está en ordenar la interferencia.

### El oráculo como caja negra

Un oráculo es una subrutina que se consulta sin mirar dentro. Para Grover, es un circuito que cambia el signo de la amplitud de cada candidato que cumple la condición. El resto de candidatos queda igual. Ese cambio de signo es el único dato que el algoritmo extrae de la condición.

El modelo de caja negra tiene una gran ventaja: permite demostrar cotas. Si lo único que se sabe de la condición es lo que responde el oráculo, se pueden contar consultas y probar que no se pueden hacer menos. Pero tiene una desventaja práctica: en la vida real nadie te da la caja, la tienes que construir, y su costo cuenta.

El error típico es olvidar ese costo. Decir «Grover rompe cualquier cifrado simétrico con raíz de N consultas» omite que cada consulta es una evaluación completa del cifrado, convertida a circuito reversible y repetida cientos de miles de veces en secuencia. Es una afirmación de teoría que hay que traducir con cuidado a práctica.

### La rotación de Grover

Imagina que el estado es una flecha en un plano. Un eje es la solución; el otro eje es la mezcla del resto. Al principio la flecha apunta casi al eje del resto, porque la solución es una entre N. El oráculo refleja la flecha respecto de ese segundo eje; la reflexión respecto del promedio la refleja respecto de la flecha inicial. Dos reflexiones forman una rotación.

El ángulo que gira en cada ronda es el doble del ángulo inicial. Por eso hacen falta del orden de pi cuartos por la raíz de N rondas para llegar a la vertical: cada giro es pequeño, de un tamaño proporcional a uno sobre la raíz de N, y hay que llegar a noventa grados. Nada mágico: es geometría.

El error típico es olvidar que la rotación no se detiene sola. Si se pasa de noventa grados, la flecha se aleja de la solución. En la primera figura, con dieciséis elementos, la tercera ronda ya pasa de la vertical y la cuarta bajaría la probabilidad a 0,5817.

### Fase como información

Una fase es un ángulo. Cuando una operación unitaria actúa sobre uno de sus estados propios, solo multiplica el estado por un número de módulo uno, que se escribe como e elevado a 2 pi i por phi. Ese phi es la fase, un número entre cero y uno. Es invisible en una medición directa porque no altera las probabilidades.

La estimación de fase la hace visible. Se usa un registro de t qubits en superposición, se aplica la unitaria controlada con potencias 1, 2, 4, 8 y así hasta 2 elevado a t menos uno, y la fase se acumula como un patrón de signos que la QFT inversa convierte en un número binario. Es como leer una frecuencia a partir de una onda: la QFT hace de analizador de espectro.

El error típico es esperar siempre una respuesta exacta. Solo cuando phi es una fracción con denominador potencia de dos, como 3/8, la medición da un único resultado. En el resto de los casos se obtiene una distribución concentrada alrededor del valor correcto, con una resolución que mejora al añadir qubits.

### Consultas, puertas y tiempo

Contar consultas es contar cuántas veces se llama al oráculo. Contar puertas es contar las operaciones elementales del circuito completo. Contar tiempo es contar cuánto tarda en un hardware concreto. Son tres cantidades distintas y crecen con ritmos distintos.

Una ventaja en consultas puede desaparecer en puertas si el oráculo es caro, y desaparecer en tiempo si cada puerta tarda mucho. Una ventaja en tiempo puede desaparecer en energía o en dinero. Por eso las afirmaciones serias dicen qué cantidad miden.

El error típico es saltar de una a otra sin avisar. Un titular que celebra una ventaja en consultas y concluye que el problema «se resuelve más rápido» mezcla tres cantidades diferentes en una sola frase.

### Teoría, simulación, experimento y afirmación comercial

Un teorema dice que, bajo ciertas hipótesis y en un modelo preciso, algo es verdad. Una simulación ejecuta en un computador clásico un circuito cuántico pequeño para comprobar un cálculo. Un experimento es lo que una máquina real hizo, en unas condiciones, con un ruido y un error medidos. Una afirmación comercial es una promesa sobre lo que se logrará, formulada con intención de venta.

Estas cuatro cosas tienen valores de evidencia muy diferentes. El teorema es sólido dentro de su modelo. La simulación solo prueba que el cálculo es coherente. El experimento es un dato, sujeto a replicación. La promesa comercial no es evidencia de nada: es una hipótesis con interés.

El error típico es citar la cuarta como si fuera la primera. Siempre que leas «la computación cuántica revolucionará…», pregúntate cuál de las cuatro categorías tienes delante, y busca la fuente primaria. Lo que no se ha consultado se rotula, en este programa, «consulta en línea no verificada».

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Las simulaciones son clásicas y pequeñas; no representan el rendimiento de ninguna máquina real.

### Ejemplo 1: Grover con ocho elementos, ronda a ronda

Hay ocho elementos y el cinco es el marcado. Al principio cada amplitud vale uno dividido entre la raíz de 8, es decir, 0,3536 y la probabilidad de acertar es 1/8, igual a 0,125.

Ronda 1: el oráculo cambia el signo de la amplitud del elemento cinco. Después se refleja cada amplitud respecto del promedio. La amplitud del cinco pasa a ser 0,8839 y su probabilidad es el cuadrado, 0,7812. Ronda 2: se repite y la probabilidad sube a 0,9453. Ronda 3: se repite y la probabilidad baja a 0,3301.

La lección es doble. Con dos rondas, que es lo que predice la fórmula del número óptimo, se acierta el 94,5 por ciento de las veces. Y seguir iterando es contraproducente. En cada paso la suma de probabilidades vale uno, como debe ser. La comprobación fue una simulación con listas de números en Python.

```python
from math import sqrt
N, m = 8, 5
s = [1/sqrt(N)]*N
st = s[:]
for k in range(1, 4):
    st[m] *= -1
    d = sum(a*b for a, b in zip(s, st))
    st = [2*x*d - y for x, y in zip(s, st)]
    print(k, round(st[m]**2, 4))
```

### Ejemplo 2: cuántas rondas y qué probabilidad para distintos tamaños

La fórmula es: la probabilidad tras k rondas es el seno al cuadrado de (2k más 1) por theta, con el seno de theta igual a uno sobre la raíz de N. Probemos con tres tamaños.

Para N igual a 16, theta vale 14,48 grados, y las probabilidades por ronda son 0,0625, 0,4727, 0,9084, 0,9613 y 0,5817. El óptimo es la tercera ronda. Para N igual a 1.024, el número óptimo es 25 y la probabilidad es 0,9995; con una más baja a 0,9927. Para N igual a un millón, son 785 rondas y la probabilidad es prácticamente uno.

Compáralo con el costo clásico. Buscar entre un millón de elementos, sin pistas, exige en promedio 500.000,5 consultas, y en el peor caso un millón. Grover usa 785. La razón es de unas 637 a una a favor de Grover en consultas, y esa razón es todo lo que sabemos si no conocemos el costo de cada consulta.

Y un último detalle instructivo: si se hicieran 1.570 rondas, el doble de las óptimas para un millón de elementos, la probabilidad caería a un valor casi nulo. El éxito oscila, no crece sin fin.

### Ejemplo 3: estimación de fase con tres qubits

Una operación unitaria tiene un estado propio con fase phi. Queremos medir phi con un registro de tres qubits, lo que da una resolución de un octavo.

Caso A: phi vale 3/8, igual a 0,375. Es exactamente una fracción binaria con tres bits. Tras la QFT inversa el registro vale 3 con probabilidad 1. Se lee 011 y se divide entre 8: 0,375.

Caso B: phi vale 1/3, que en binario es periódico y no cabe en tres bits. La distribución de lo que se mide para los valores 0 a 7 es 0,0156; 0,0316; 0,1749; 0,6878; 0,0469; 0,0186; 0,0126; 0,0119. El valor más probable es 3, que corresponde a 0,375, con probabilidad 0,6878. La estimación queda a 0,0417 de lo real. Con seis qubits, el valor más probable es 21, es decir, 21/64 igual a 0,328, con probabilidad 0,684, y los valores 20, 21 y 22 suman 0,898.

Moraleja: la estimación de fase devuelve una distribución. Más qubits aumentan la resolución y concentran la probabilidad cerca del valor verdadero. Para aumentar la confianza se repite o se añaden qubits adicionales.

### Ejemplo 4: estimación de amplitud contra muestreo clásico

Queremos estimar una probabilidad cercana a p igual a 0,3. Clásicamente, con n muestras la desviación típica del estimador es la raíz de p(1 menos p) dividido entre n, es decir, raíz de 0,21 entre raíz de n.

La cota de la estimación de amplitud con M aplicaciones del operador es dos pi por la raíz de 0,21 entre M, más pi al cuadrado entre M al cuadrado. Para M igual a 16 vale 0,2185; para 64, 0,0474; para 256, 0,0114; y para 1.024, 0,0028.

Con M igual a 256, el muestreo clásico con la misma desviación típica de 0,0114 necesita unas 1.616 muestras. Con M igual a 1.024, hacen falta unas 26.400 muestras. La proporción crece a favor de lo cuántico, pero hay que leerlo con cautela: las cotas son de peor caso, las aplicaciones del operador son más caras que una muestra clásica y no se ha contado el ruido. Para precisiones modestas, el muestreo clásico, que es trivialmente paralelizable, suele ser competitivo.

### Ejemplo 5: la memoria que cuesta simular qubits

Simular de forma directa un estado de n qubits exige guardar 2 elevado a n amplitudes complejas. Con 16 bytes por amplitud, 20 qubits ocupan 16 mebibytes; 30 qubits, 16 gibibytes; 40 qubits, 16 tebibytes; 50 qubits, 16.384 tebibytes.

Cada qubit adicional duplica la memoria. De 30 a 40 qubits la memoria se multiplica por 1.024. Esto explica por qué la simulación directa se vuelve inviable pronto, y por qué un circuito de unas pocas decenas de qubits es fácil de simular y no demuestra ventaja alguna.

Pero hay un matiz decisivo: existen simuladores que explotan la estructura, como poco entrelazamiento o circuitos con muchas puertas de un tipo especial, y pueden manejar muchos más qubits en esos casos. Por eso un experimento de ventaja debe compararse con los mejores simuladores y no con el de memoria completa.

### Ejemplo 6: Shor con el número 15

Para factorizar 15, se elige una base, por ejemplo 7, con máximo común divisor 1 respecto de 15. Se calculan las potencias de 7 módulo 15: 7 elevado a 0 es 1; elevado a 1 es 7; a 2 es 4; a 3 es 13; a 4 es 1. El período, el primer exponente que devuelve 1, es r igual a 4.

Como r es par, se calcula 7 elevado a r/2, que es 49. Entonces el máximo común divisor de 48 y 15 es 3, y el de 50 y 15 es 5. Resultado: 15 igual a 3 por 5.

La parte clásica de este ejemplo es trivial. Lo único que el computador cuántico aporta en Shor es encontrar el período r cuando el número es enorme, lo que se hace con estimación de fase. Con 15 no hace falta máquina alguna; el ejemplo solo ilustra la reducción de factorizar a hallar un período.

### Ejemplo 7: un caso de análisis, el titular de la ventaja

Un comunicado afirma: «nuestro procesador resolvió en minutos un problema que un supercomputador tardaría diez mil años». Analicemos como se haría en la clase de comparación.

Primero, clasifica la afirmación: ¿es teoría, simulación, experimento o promesa comercial? Aquí es una mezcla de experimento y estimación del tiempo clásico. Segundo, pregunta qué problema se resolvió: si fue elegido porque es fácil para la máquina y difícil de simular, no es un problema que alguien necesite. Tercero, pregunta contra qué línea base: el «diez mil años» es una estimación basada en cierto algoritmo; ¿se ha intentado uno mejor? Cuarto, pregunta por la verificación: ¿se puede comprobar el resultado sin repetir el cálculo? Quinto, pregunta por la replicación.

No se concluye que sea falso. Se concluye que la afirmación, tal como está, no basta. Y se rotula lo que no se consultó: «consulta en línea no verificada».

### Ejemplo 8: un caso de análisis, el modelo que «predice» la lotería

Alguien presenta un modelo, clásico o cuántico, que acierta el 55 por ciento de las predicciones sobre un evento que en realidad es una moneda justa. Analicemos.

Si la moneda es justa e independiente, la probabilidad de acertar es 0,5, haga lo que haga el modelo. Con 1.000 intentos, la desviación típica del número de aciertos es raíz de 1.000 por 0,25, es decir, unos 15,8; el 55 por ciento son 550 aciertos, a 3,16 desviaciones de la media, algo raro para un solo modelo. Pero si se probaron cientos de modelos y se presenta el mejor, aparecer uno así es esperable. Es el problema de las comparaciones múltiples.

La conclusión práctica es doble. Evalúa siempre con datos que el modelo no vio. Y recuerda que, para sucesos genuinamente aleatorios, el techo es el azar: ningún cómputo supera esa barrera.

## Errores frecuentes y malentendidos

El primer malentendido es creer que un computador cuántico prueba todas las posibilidades a la vez y por eso es más rápido en todo. Prepara superposiciones, pero al medir solo obtiene un resultado. Las ventajas existen cuando la interferencia concentra la probabilidad en la respuesta correcta, y eso solo ocurre con algoritmos diseñados para problemas con cierta estructura.

El segundo es confundir ganancia cuadrática con ganancia exponencial. Grover pasa de N a raíz de N, y eso es grande, pero no vuelve fácil un problema exponencial. Con N igual a 2 elevado a 40, pasa de más de un billón de consultas a unas 823.000; con N igual a 2 elevado a 128, de una cifra astronómica a otra astronómica algo menor.

El tercero es olvidar el costo del oráculo. Se dice «raíz de N consultas» y se omite que cada consulta es un circuito complejo. Ligado a este, está el cuarto: olvidar el costo de cargar los datos. Si cargar los datos cuesta N, el ahorro desaparece.

El quinto es pasarse de iteraciones en Grover. Más rondas no son mejores; el éxito oscila. El sexto es esperar una respuesta exacta en estimación de fase o de amplitud, cuando lo que sale es una distribución con cierta confianza.

El séptimo es mezclar qubits físicos con lógicos. Un número alto de qubits físicos no equivale a un número alto de qubits utilizables en un algoritmo largo. El octavo es comparar con una línea base clásica ingenua. Una ventaja frente a un método débil no es una ventaja.

El noveno es citar la ventaja en el modelo de consultas como si fuera una ventaja en tiempo real. El décimo es creer que Deutsch-Jozsa o Simon son útiles en la práctica: son problemas con promesa, de valor histórico y pedagógico, que mostraron separaciones en el modelo de consultas.

El undécimo es pensar que la computación cuántica rompe todo el cifrado. El algoritmo de Shor afecta a esquemas de clave pública basados en factorización y logaritmo discreto; el efecto de Grover sobre el cifrado simétrico es una reducción cuadrática de la dificultad de la búsqueda de claves, que se compensa con claves más largas. Los detalles de qué esquemas se ven afectados y qué alternativas existen deben verificarse en fuentes oficiales actualizadas.

El duodécimo, el más importante para este programa, es creer que la inteligencia artificial o la computación cuántica pueden predecir sorteos aleatorios. No pueden. Si no hay información en los datos pasados sobre el resultado futuro, ningún cálculo la crea. Cualquier supuesto acierto es sobreajuste, azar o fraude.

## Glosario bilingüe

- **Algoritmo cuántico / quantum algorithm**: procedimiento que prepara amplitudes, las hace interferir y mide al final.
- **Amplitud / amplitude**: número complejo asociado a un resultado; su módulo al cuadrado es la probabilidad.
- **Amplificación de amplitud / amplitude amplification**: generalización de Grover que aumenta la probabilidad de éxito de un procedimiento.
- **Estimación de amplitud / amplitude estimation**: técnica que estima una probabilidad con error que baja como uno sobre el número de aplicaciones.
- **Oráculo / oracle**: caja negra que reconoce las soluciones, por ejemplo cambiando su signo.
- **Consulta / query**: una llamada al oráculo.
- **Complejidad de consultas / query complexity**: número de consultas necesarias, sin contar otros costos.
- **Búsqueda no estructurada / unstructured search**: búsqueda sin orden ni pistas que aprovechar.
- **Transformada cuántica de Fourier (QFT) / quantum Fourier transform**: cambio de base de posiciones a frecuencias sobre las amplitudes.
- **Estimación de fase / phase estimation**: medición de la fase de un estado propio de una unitaria.
- **Fase / phase**: ángulo que multiplica una amplitud sin cambiar su módulo.
- **Estado propio / eigenstate**: estado que una operación solo multiplica por un número.
- **Reflexión / reflection**: operación que invierte un componente respecto de un eje; dos reflexiones forman una rotación.
- **Algoritmo de Deutsch-Jozsa / Deutsch-Jozsa algorithm**: decide con una consulta si una función es constante o equilibrada.
- **Algoritmo de Simon / Simon's algorithm**: halla una cadena oculta con pocas consultas.
- **Algoritmo de Shor / Shor's algorithm**: factoriza enteros hallando un período.
- **Período / period**: menor exponente positivo que devuelve el valor uno en una potencia modular.
- **Qubit físico / physical qubit**: sistema real, sujeto a ruido.
- **Qubit lógico / logical qubit**: qubit protegido, codificado en muchos físicos.
- **Corrección de errores / error correction**: técnicas que detectan y corrigen errores usando redundancia.
- **Síndrome / syndrome**: medición que revela un error sin revelar el dato protegido.
- **Profundidad / depth**: número de capas de puertas que deben ejecutarse en secuencia.
- **Conteo de puertas / gate count**: número total de operaciones elementales.
- **Ventaja cuántica / quantum advantage**: superioridad medible frente a la mejor alternativa clásica.
- **Línea base / baseline**: referencia clásica contra la que se compara.
- **Simulación clásica / classical simulation**: imitar un circuito cuántico con un computador clásico.
- **Promesa / promise**: garantía adicional que se supone sobre la entrada de un problema.
- **Sobreajuste / overfitting**: ajuste de un modelo a ruido de los datos, que no se mantiene con datos nuevos.

## Al terminar podrás

Podrás explicar con palabras sencillas qué hace el algoritmo de Grover y por qué solo da una ganancia cuadrática. Podrás calcular, para un tamaño dado, el número de rondas recomendado y la probabilidad de éxito tras cada una, y detectar cuándo se ha pasado de largo.

Podrás describir qué es un oráculo, por qué hay que construirlo y cómo su costo puede dominar el total. Podrás hacer lo mismo con la carga de datos y reconocer cuándo un ahorro en consultas se pierde en la preparación.

Podrás explicar, sin fórmulas pesadas, qué hacen la transformada cuántica de Fourier y la estimación de fase, cuál es su relación, y por qué su resultado es una distribución. Podrás aplicar la cota de error de la estimación de amplitud y compararla con el muestreo clásico.

Podrás exponer el contenido de Deutsch-Jozsa, Simon y Shor, qué tipo de ventaja muestra cada uno y por qué las ventajas grandes son tan específicas. Podrás reducir un caso pequeño de factorización a la búsqueda de un período.

Podrás distinguir qubits físicos de lógicos, razonar sobre profundidad y conteo de puertas, y calcular la probabilidad de que un circuito sin corrección de errores salga bien. Podrás estimar cuánta memoria necesita una simulación directa.

Y, sobre todo, podrás leer un titular sobre computación cuántica y clasificarlo como teoría, simulación, experimento o promesa comercial, preguntando cuál es la línea base clásica y qué costos se omitieron. Sabrás explicar por qué ni la inteligencia artificial ni los computadores cuánticos pueden predecir un sorteo aleatorio.

## El hilo entre las clases

Las clases se pueden leer como una sola historia con cuatro actos. El primer acto es el motor: Oráculos, Grover, Amplificación de amplitud y su derivación geométrica. Aquí se aprende qué es girar un estado hacia la solución y cuántas vueltas son las justas. La clase de Probabilidad de éxito y número de iteraciones cierra el acto con la advertencia de que hay que parar a tiempo.

El segundo acto es la medición precisa. La QFT y la estimación de fase dan la herramienta para leer ángulos, y la estimación de amplitud la usa para leer probabilidades. Es el acto donde aparece la idea de que información sobre un ángulo se puede convertir en un número binario. La clase de Estimación de amplitud y error pone cifras al beneficio.

El tercer acto son los algoritmos históricos: Deutsch-Jozsa, Simon y Shor. Forman una escalera. Deutsch-Jozsa muestra que una consulta puede bastar donde hacen falta muchas; Simon muestra una separación exponencial en un problema con promesa; Shor lleva la idea a un problema con consecuencias criptográficas. En los tres, el protagonista oculto es la transformada de Fourier, que detecta periodicidades.

El cuarto acto es el de los costos y límites, y es el que da sentido al resto. Complejidad de consultas, Complejidad clásica y cuántica y Límites dicen qué es posible en teoría. Costos de datos, Costo de preparación de datos y Oráculos y su costo de construcción dicen qué se ha dejado fuera. Profundidad y conteo de puertas, Qubit lógico frente a físico y Corrección de errores dicen qué exige el hardware. Simulación clásica y Simulación clásica y comparación ofrecen la vara de medir. Ventaja teórica frente a práctica reúne todo, y Límites de predicción de eventos independientes cierra con la lección más importante para un programa sobre azar.

Visto así, el bloque tiene una estructura de preguntas: primero cómo se hace, después cómo se mide, luego qué ventajas existen y por último qué cuesta y qué no se puede. Si en algún momento una clase te parece desconectada, vuelve al mapa y mira qué flecha llega a ella.

## Debates abiertos y límites

La computación cuántica es un campo vivo, y varios debates siguen sin cerrarse. Conviene conocerlos para no tomar por zanjado lo que no lo está.

Un debate trata de cuánta ventaja práctica ofrecen los algoritmos cuadráticos como Grover. Si cada paso cuántico es mucho más lento y caro que uno clásico, la raíz cuadrada puede no compensar hasta tamaños enormes. Con la corrección de errores, el costo por puerta sube aún más. Qué tamaño de problema justifica la ganancia depende de la tecnología y debe estudiarse caso por caso.

Otro debate es sobre el acceso a datos. Los algoritmos que prometen grandes ventajas con datos clásicos suponen a veces una memoria con acceso cuántico, cuya existencia práctica es discutida. Varios resultados de la literatura mostraron que algoritmos clásicos inspirados en esos métodos igualan algunas ventajas anunciadas; los detalles deben consultarse en fuentes primarias, y aquí se rotulan «consulta en línea no verificada».

Un tercer debate concierne a los experimentos de supremacía o ventaja. Su valor científico es real, pero su significado práctico y la solidez de la comparación con métodos clásicos han sido objeto de discusión. No daremos cifras ni fechas, porque no podemos verificarlas aquí.

Un cuarto debate afecta a la criptografía: cuándo existirán máquinas capaces de ejecutar Shor a escala útil. Las estimaciones varían y dependen de supuestos de ruido y de corrección de errores. Lo prudente es planificar con la información de organismos de normalización, que deben consultarse en su versión vigente.

Hay también límites firmes. No se conoce una aceleración cuántica general para problemas NP-completos. La búsqueda no estructurada no puede mejorar el orden de raíz de N. Los datos aleatorios independientes no contienen patrón que ningún algoritmo pueda explotar. Y por supuesto, este programa no es una plataforma de apuestas ni una fuente de asesoría financiera: nada aquí sirve para anticipar sorteos ni para obtener ganancias.

Por último, una cautela metodológica. Muchos textos de divulgación simplifican tanto que acaban siendo incorrectos. Cuando una explicación suene demasiado fácil, contrástala con una fuente especializada.

## Cómo estudiar el bloque

Estudia en el orden de la secuencia, no en el de los identificadores. El bloque está pensado para leerse en dos pasadas. En la primera, recorre las diez clases del núcleo conceptual, que construyen las herramientas. En la segunda, recorre las diecisiete de profundización, que las afinan y las ponen a prueba.

Para cada clase, haz esto. Primero, lee la pregunta que responde y trata de contestarla con tus palabras antes de seguir. Segundo, resuelve a mano un caso pequeño: Grover con cuatro u ocho elementos, una estimación de fase con tres qubits, el período de una potencia modular. Tercero, comprueba con un programa corto de Python. No hace falta ninguna biblioteca especial: con listas y funciones matemáticas básicas se simulan estos casos.

Lleva un cuaderno con tres columnas: «qué se cuenta», «quién paga» y «contra qué se compara». Rellénalas para cada algoritmo. Al cabo de unas semanas tendrás una tabla comparativa propia, y eso vale más que cualquier resumen.

Dibuja. La geometría de Grover se entiende con un lápiz y un plano, y la estimación de fase con un círculo y puntos sobre él. Las dos figuras de este documento son un punto de partida; hazte las tuyas con otros tamaños.

Practica la lectura crítica. Cada vez que veas una noticia sobre computación cuántica, clasifícala en teoría, simulación, experimento o afirmación comercial, y escribe qué pregunta le harías. Esa práctica constante es parte esencial del bloque.

Reparte el esfuerzo. Una idea de este bloque, como la rotación de Grover, se asienta con tres o cuatro sesiones cortas mejor que con una larga. Termina cada sesión con una pregunta que no hayas sabido contestar, y empieza la siguiente por ella.

Y usa la autoevaluación. Respóndela por escrito, sin mirar, y solo después compara. Si fallas una pregunta, no pases de largo: vuelve a la sección correspondiente de este documento y busca el paso donde se torció tu razonamiento.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintisiete clases en su secuencia, con los casos pequeños resueltos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los ejemplos guiados de este documento y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Calcula cuántas rondas de Grover conviene hacer para dieciséis elementos y la probabilidad de éxito. Explica por qué una ronda de más empeora el resultado. Describe qué pasa con la ventaja de Grover si cargar los datos cuesta N. Calcula la memoria de una simulación directa de treinta qubits. Reduce la factorización de 15 con base 7 a la búsqueda de un período. Y redacta, en cinco líneas, cómo evaluarías un titular que anuncia una ventaja cuántica.

Si lo logras con calma y puedes explicarlo a otra persona, el bloque está cerrado para ti y puedes pasar a B88, donde se estudian los métodos de optimización cuántica, que ya no tienen garantías tan limpias.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las veintisiete clases de B87 son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

## Referencias

- Grover, L. K., trabajo original sobre búsqueda en una base de datos no ordenada con computación cuántica, años noventa. Consulta en línea no verificada de los datos de publicación.
- Nielsen, M. A. y Chuang, I. L., *Quantum Computation and Quantum Information*, texto de referencia que cubre Grover, la QFT, la estimación de fase, Shor y la corrección de errores. Consulta en línea no verificada de la edición.
- Shor, P. W., artículo original sobre factorización y logaritmo discreto con computación cuántica, años noventa. Consulta en línea no verificada de los datos de publicación.
- Brassard, G., Høyer, P., Mosca, M. y Tapp, A., trabajo sobre amplificación y estimación de amplitud. Consulta en línea no verificada.
- Preskill, J., «Quantum Computing in the NISQ era and beyond», artículo sobre las limitaciones de las máquinas ruidosas. Consulta en línea no verificada.
- Aaronson, S., «Read the fine print», comentario sobre las letras pequeñas de los algoritmos cuánticos con datos. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B86 Fundamentos cuánticos](../B86/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B88 Optimización cuántica →](../B88/README.md)**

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
