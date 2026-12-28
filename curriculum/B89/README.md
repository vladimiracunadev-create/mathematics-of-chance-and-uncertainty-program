<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 89 — IA cuántica

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1151 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1151-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B88 Optimización cuántica](../B88/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B90 Aleatoriedad y futuro cuántico →](../B90/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 89 — IA cuántica](../../assets/diagramas/bloques/B89.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque hace una pregunta sencilla y muy difícil a la vez: ¿puede un ordenador cuántico ayudar a que una máquina aprenda de datos? La respuesta honesta es «a veces se puede intentar, casi nunca se ha demostrado una ventaja práctica y siempre hay que comprobarlo con cuidado». El bloque enseña a intentarlo, a medir y a no dejarse engañar.

Llamamos «IA cuántica» a un conjunto de ideas que mezclan dos mundos. Del aprendizaje automático toma la tarea: clasificar, predecir, agrupar. De la computación cuántica toma una pieza de cálculo: un circuito de qubits cuyo resultado se mide. El resultado de esa medición se usa como parte de un modelo, igual que en una red neuronal se usa la salida de una capa.

Conviene decir enseguida lo que este bloque no es. No es una promesa de que lo cuántico vuelva más inteligente a una máquina. Tampoco es un curso de física cuántica, porque eso se vio en B86, ni de optimización cuántica en general, que se vio en B88. Y no es un manual para predecir sorteos: ni la inteligencia artificial ni la computación cuántica pueden adivinar un sorteo genuinamente aleatorio. Un sorteo bien hecho no tiene patrón que aprender, y un modelo más sofisticado no inventa un patrón que no existe.

Lo que sí es: un entrenamiento de pensamiento crítico aplicado a un campo con mucho ruido, en los dos sentidos de la palabra. Hay ruido físico en los dispositivos cuánticos pequeños y hay ruido comercial en los titulares. Aprenderás a separar cuatro cosas que suelen mezclarse: lo que dice la teoría, lo que muestra una simulación, lo que se midió en un experimento real y lo que afirma un anuncio comercial. Cada una merece un nivel distinto de confianza.

El recorrido tiene una lógica natural. Primero se ve cómo entra un dato clásico en un circuito, lo que se llama codificación o *feature map*. Luego se ve cómo se construye un modelo con parámetros ajustables, el circuito variacional, y cómo se entrena en bucle con un ordenador clásico. Después aparecen los problemas: gradientes que se apagan, ruido que borra la señal, datos escasos. Por último llega lo más importante, que es el método: comparar con líneas base clásicas, plantear hipótesis falsables y aceptar un resultado nulo sin dramatismo.

Este documento es una guía de estudio. Explica con calma lo que se estudia en las clases y cómo se conectan entre sí. Una advertencia sobre el estado real del trabajo: el temario de las veintiuna clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que leas aquí es una guía, no una clase terminada ni revisada por alguien ajeno al proyecto.

Los números de los ejemplos se calcularon con código antes de escribirse. Los ejemplos son pedagógicos y usan datos sintéticos, sin conexión a ningún proveedor de hardware cuántico y sin ningún dato personal.

## Por qué está en ese lugar de la ruta

La justificación del bloque cabe en una frase: la IA cuántica requiere comparación justa, costo de codificación y validación en dispositivos pequeños. Cada una de esas tres exigencias ordena una parte del bloque, y cada una depende de lo aprendido antes.

El bloque tiene tres prerrequisitos. El primero es [B76 — Aprendizaje automático](../B76/README.md). Sin él no se entiende qué es un conjunto de entrenamiento y otro de prueba, qué es un kernel, qué significa sobreajustar ni por qué se comparan modelos con una métrica. Todo eso se da aquí por sabido y se usa sin pedir permiso.

El segundo es [B86 — Fundamentos cuánticos](../B86/README.md). De allí vienen el qubit, la superposición, las puertas, la medición como proceso probabilístico y el estado de varios qubits. Si te suenan lejanas, repásalas antes de seguir. Aquí no se vuelven a explicar desde cero, aunque se recuerdan en una frase cuando hace falta.

El tercero es [B88 — Optimización cuántica](../B88/README.md). Allí se estudió el patrón de un circuito con parámetros que un optimizador clásico va ajustando. La IA cuántica reutiliza ese patrón casi tal cual: cambia el objetivo, que ahora es una pérdida sobre datos, y aparece un problema nuevo, que es la generalización.

Hay una razón de fondo para el orden. En los bloques anteriores se aprende cada herramienta por separado. En este bloque se juntan, y juntar es donde aparecen los errores de método. Un modelo cuántico puede parecer prometedor solo porque se comparó con un modelo clásico mal ajustado. Por eso este bloque insiste tanto en las líneas base, y por eso viene después de haber visto el aprendizaje clásico con cierto detalle.

El bloque siguiente de la ruta es [B90 — Aleatoriedad y futuro cuántico](../B90/README.md). Allí se reflexiona sobre qué ofrece la mecánica cuántica a la generación de números aleatorios y a qué futuro apunta el campo. Lo que aprendas aquí sobre afirmaciones y evidencia te servirá para leer esas discusiones con calma.

## Antes de empezar

Necesitas tres cosas, y ninguna es exótica. La primera es soltura con un flujo básico de aprendizaje automático: separar datos en entrenamiento y prueba, entrenar, medir. La segunda es una idea clara de qué es un qubit y de que medirlo da un resultado aleatorio con probabilidades que dependen del estado. La tercera es un poco de álgebra con senos y cosenos, porque las rotaciones de un qubit se describen con ángulos.

Los fragmentos de código del bloque son cortos y están escritos en Python estándar. No hace falta ninguna biblioteca cuántica ni ninguna tarjeta gráfica. Con un qubit o dos, la simulación es cuestión de unas líneas, y eso es una ventaja pedagógica: puedes ver todos los números.

Una nota de notación. Escribiremos el estado de un qubit con la letra griega psi, y el ángulo de una rotación con la letra theta. Cuando aparezca un símbolo nuevo se explica la primera vez. La notación de Dirac, con barras y ángulos, es solo una manera de nombrar un vector y su producto interno; apenas la usaremos, salvo para entender la palabra «fidelidad», que se define en su momento.

Dos hábitos te ayudarán mucho. El primero es escribir, antes de ver un resultado, qué esperabas y qué te haría cambiar de opinión. Ese es el corazón de una hipótesis falsable. El segundo es no creer una cifra hasta saber con cuántos datos, con cuántos disparos de medición y con qué línea base se obtuvo.

Una última cuestión de ánimo. Es normal sentir que este campo es demasiado nuevo o demasiado abstracto. No lo es. Casi todo lo que usa se reduce a cosenos, promedios y comparaciones justas. La parte difícil no es la matemática, sino mantener la disciplina cuando un resultado «bonito» te invita a creer.

## Mapa del bloque

El bloque tiene veintiuna clases en dos fases. La primera, llamada núcleo conceptual, tiene diez clases: feature maps, circuitos variacionales, quantum kernels, entrenamiento híbrido, barren plateaus, ruido, métricas, datos pequeños, baselines e hipótesis falsables. La segunda, de profundización y transferencia, tiene once: codificaciones de amplitud y ángulo, medición y pérdidas, gradientes por parameter shift, optimizadores híbridos, ruido y estimación de métricas, datos sintéticos, comparación con kernels clásicos, comparación con redes pequeñas, generalización, costo de entrenamiento y experimentos falsables con resultados nulos.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas significan «ayuda a entender a».

```mermaid
flowchart TD
  FM[Feature maps] --> CV[Circuitos variacionales]
  FM --> QK[Quantum kernels]
  CV --> EH[Entrenamiento híbrido]
  EH --> BP[Barren plateaus]
  EH --> RU[Ruido]
  RU --> ME[Métricas]
  ME --> DP[Datos pequeños]
  DP --> BA[Baselines]
  QK --> BA
  BA --> HF[Hipótesis falsables]
  FM --> CA[Codificación de amplitud y ángulo]
  CV --> MP[Medición y pérdidas]
  MP --> PS[Parameter shift]
  PS --> OH[Optimizadores híbridos]
  RU --> RM[Ruido y estimación de métricas]
  DP --> DS[Datos sintéticos]
  QK --> CK[Comparación con kernels clásicos]
  BA --> CR[Comparación con redes pequeñas]
  DP --> GM[Generalización y muestra]
  EH --> CT[Costo de entrenamiento]
  HF --> EN[Experimentos nulos]
```

La primera figura es el bucle del entrenamiento híbrido. Léela de izquierda a derecha. Un dato clásico entra por la caja de la izquierda y se transforma en la operación de codificación. El circuito con parámetros actúa sobre él, y al final se mide muchas veces. Esa medición alimenta una pérdida, que se calcula en un ordenador clásico, y un optimizador propone nuevos parámetros que vuelven al circuito. La franja verde de abajo recuerda la regla de oro del bloque: hay una línea base clásica evaluada aparte, con los mismos datos y el mismo presupuesto.

![Bucle híbrido: dato, codificación, circuito, medición, pérdida y optimizador, con una línea base clásica aparte](../../assets/diagrams/B89/01-bucle-hibrido.svg)

Fíjate en cuánto del dibujo es clásico. La parte cuántica es una sola fila. Todo lo demás, incluido el optimizador, es cómputo de siempre. Esa proporción no es un detalle estético: dice dónde pueden esconderse los errores. Si el modelo funciona, puede deberse a la fila cuántica, pero también al preprocesado, al optimizador o simplemente a la suerte de una partición favorable.

La segunda figura trata del problema más famoso del bloque, el de las mesetas estériles o *barren plateaus*. Es un gráfico de barras en escala logarítmica con la varianza del gradiente de un modelo de juguete cuando aumenta el número de qubits. Cada barra es un tamaño distinto de sistema y cada una es mucho más baja que la anterior.

![Varianza del gradiente en un modelo de juguete al aumentar el número de qubits, en escala logarítmica](../../assets/diagrams/B89/02-gradiente-que-se-apaga.svg)

Lo importante es la forma de la caída y no los valores exactos. Con un qubit, la varianza es 0,125. Con ocho, es 0,00013. Con dieciséis, ya es del orden de una cienmillonésima. Un optimizador que necesita saber hacia dónde bajar se queda sin brújula. Más adelante, en el ejemplo tres, se explica de dónde salen esos números y por qué el modelo es solo una ilustración y no un teorema general.

La fase del núcleo conceptual construye las piezas y presenta los problemas. La fase de profundización las afina: cómo se codifica con más detalle, cómo se mide, cómo se calcula un gradiente sin diferenciar a mano, cómo se estima una métrica con ruido y cómo se diseña un experimento que pueda salir mal. Si tienes poco tiempo, el camino mínimo sensato es feature maps, circuitos variacionales, entrenamiento híbrido, ruido, baselines e hipótesis falsables.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B89-C01 — Feature maps](B89-C01.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C02 — Circuitos variacionales](B89-C02.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C03 — Quantum kernels](B89-C03.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C04 — Entrenamiento híbrido](B89-C04.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C05 — Barren plateaus](B89-C05.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C06 — Ruido](B89-C06.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C07 — Métricas](B89-C07.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C08 — Datos pequeños](B89-C08.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C09 — Baselines](B89-C09.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C10 — Hipótesis falsables](B89-C10.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C11 — Codificación de amplitud y ángulo](B89-C11.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C12 — Medición y funciones de pérdida](B89-C12.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C13 — Gradientes por parameter shift](B89-C13.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C14 — Optimizadores híbridos](B89-C14.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C15 — Ruido y estimación de métricas](B89-C15.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C16 — Datos sintéticos de tamaño controlado](B89-C16.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C17 — Comparación con kernels clásicos](B89-C17.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C18 — Comparación con redes pequeñas](B89-C18.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C19 — Generalización y tamaño de muestra](B89-C19.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C20 — Costo de entrenamiento](B89-C20.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
| [B89-C21 — Experimentos falsables y resultados nulos](B89-C21.md) | 📝 ficha (por desarrollar) | B76, B86, B88 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Recuerda que las clases de este bloque son fichas por desarrollar; esta sección describe lo que se estudiará, no afirma que cada clase esté escrita.

### B89-C01 — Feature maps

La pregunta de esta clase es cómo se mete un dato clásico, como una lista de números, dentro de un sistema cuántico. Un *feature map* es la receta que convierte un dato x en un estado cuántico. La idea central es que el estado resultante pasa a ser la «representación» del dato, igual que una capa de una red neuronal produce una representación intermedia.

Un ejemplo mínimo: con un solo qubit y un dato de un número, se aplica una rotación cuyo ángulo es ese número. Con x igual a 0,5, la probabilidad de medir uno es el seno al cuadrado de 0,25, que ronda 0,061. El dato cambió de forma y quedó guardado en probabilidades.

Cuesta aceptar que la elección del mapa no es neutra. Dos mapas distintos dan modelos distintos con los mismos datos, y un mapa muy expresivo puede ser inútil en la práctica. Esta clase se apoya en B86 y prepara a las de circuitos variacionales, quantum kernels y codificación de amplitud y ángulo, que la detallan.

### B89-C02 — Circuitos variacionales

La pregunta es cómo se construye la parte «aprendible» de un modelo cuántico. Un circuito variacional es una secuencia de puertas cuyos ángulos son parámetros que se ajustan, de manera parecida a como se ajustan los pesos de una red. Se le llama también ansatz, que en alemán quiere decir «planteamiento» y aquí designa la forma elegida del circuito.

Piensa en un circuito con una rotación de ángulo theta sobre un qubit. Variar theta cambia la probabilidad de medir cero o uno, y entrenar consiste en elegir el theta que mejor encaje con las etiquetas. En la práctica hay muchas puertas y muchos ángulos, con capas que se repiten.

Lo que más cuesta es decidir la profundidad. Pocas capas limitan lo que el modelo puede representar, y muchas capas lo vuelven difícil de entrenar y más sensible al ruido. Esta clase se conecta hacia atrás con B88 y hacia adelante con entrenamiento híbrido, barren plateaus y gradientes por parameter shift.

### B89-C03 — Quantum kernels

La pregunta es qué pasa si usamos el estado cuántico solo para medir parecidos entre datos. Un *kernel* es una función que da un número alto cuando dos datos se parecen y bajo cuando no. Un quantum kernel lo calcula como el solapamiento entre los dos estados que producen los datos al pasar por el feature map. Después se entrega esa matriz de parecidos a un método clásico, como una máquina de vectores soporte.

Un ejemplo: con un qubit y el mapa de rotación, el kernel entre x igual a 0,5 y x' igual a 1,7 es el coseno al cuadrado de la mitad de la diferencia, que da 0,681. Es un número entre cero y uno, igual que cualquier parecido bien definido.

Lo que cuesta es la tentación de pensar que el kernel cuántico es mejor por ser cuántico. Con pocos qubits o con mapas sencillos, un kernel clásico lo reproduce a muy bajo costo. La clase se conecta con comparación con kernels clásicos y con la idea de concentración de valores que aparece en el ejemplo cuatro.

### B89-C04 — Entrenamiento híbrido

La pregunta es cómo se entrena un modelo cuando una parte vive en un dispositivo cuántico y otra en un ordenador normal. La respuesta es un bucle: el ordenador clásico elige parámetros, el circuito cuántico los usa y devuelve una estimación obtenida midiendo muchas veces, el ordenador calcula la pérdida y propone parámetros nuevos. Es el dibujo de la primera figura.

Un ejemplo corto: para ajustar un solo ángulo, el optimizador prueba theta, mide el circuito mil veces, anota una estimación con un pequeño error aleatorio y se mueve un poco en la dirección que baja la pérdida. Repite hasta que deja de mejorar.

Lo difícil es que cada evaluación cuesta tiempo de dispositivo o de simulación, y que la señal llega con ruido. Eso cambia qué optimizadores sirven. La clase es el centro del bloque: se conecta con circuitos variacionales, con barren plateaus, con optimizadores híbridos y con costo de entrenamiento.

### B89-C05 — Barren plateaus

La pregunta es por qué un modelo cuántico a veces simplemente no aprende, aunque esté bien planteado. Una meseta estéril, o *barren plateau*, es una región enorme del espacio de parámetros donde el gradiente es casi cero en todas partes. El optimizador no encuentra pendiente y vaga sin avanzar.

La idea central es que, en ciertos circuitos aleatorios y con ciertas pérdidas, la varianza del gradiente cae de forma exponencial con el número de qubits. En un modelo de juguete con rotaciones independientes se puede calcular a mano: cada qubit multiplica la varianza por 0,375. Con ocho qubits ya hay un factor de casi mil respecto de uno solo.

Cuesta separar el fenómeno general de sus remedios parciales, como pérdidas locales, inicializaciones cuidadosas o circuitos menos aleatorios. Esta clase se conecta con circuitos variacionales y con ruido, porque este último también aplana el paisaje.

### B89-C06 — Ruido

La pregunta es qué le hace el entorno real a un cálculo que en el papel es perfecto. Los dispositivos cuánticos actuales son pequeños y cometen errores en cada puerta y en cada medición. A esa etapa se la llama a veces NISQ, siglas en inglés de «cuántica ruidosa de escala intermedia», término propuesto por John Preskill; su artículo está en las referencias.

El efecto más simple de entender es la atenuación. Si cada puerta conserva solo una fracción de la señal, tras muchas puertas queda poca. Como modelo de juguete, con 50 puertas que conservan el 99 % cada una, queda el 60,5 % de la señal. Si conservaran el 98 %, quedaría el 36,4 %.

Lo difícil es distinguir ruido sistemático, que se puede caracterizar y mitigar, del ruido aleatorio, que solo se puede promediar con más repeticiones. La clase se conecta con barren plateaus, con métricas y con ruido y estimación de métricas.

### B89-C07 — Métricas

La pregunta es cómo se mide si un modelo funciona. Una métrica es una cifra que resume el rendimiento: exactitud, error cuadrático, área bajo una curva, entre otras. Cada una responde una pregunta distinta, y elegir mal la métrica puede esconder el problema real.

Un ejemplo: en un conjunto con 90 % de casos de una clase, un modelo que siempre responde esa clase tiene exactitud 0,90 y no sabe nada. Por eso se mira también la precisión por clase, el balance entre falsos positivos y falsos negativos o el error en cada grupo.

Esta clase repasa lo visto en B76 y añade lo propio de lo cuántico: la métrica se estima con un número finito de disparos, así que tiene su propia incertidumbre. Se conecta con datos pequeños, con ruido y estimación de métricas y con las comparaciones con baselines.

### B89-C08 — Datos pequeños

La pregunta es qué se puede concluir cuando hay pocos datos. Los experimentos cuánticos suelen usar decenas o pocos cientos de ejemplos, porque simular o ejecutar cada uno es caro. Con tan pocos datos, la incertidumbre de la métrica es grande.

Un ejemplo con números: un modelo acierta 32 de 40 casos de prueba, o sea 0,80. El error estándar es 0,063 y un intervalo de confianza del 95 % de tipo Wilson va de 0,65 a 0,90. Con 400 casos y la misma exactitud, el error estándar bajaría a 0,02.

Lo que cuesta es resistir la tentación de llamar «mejora» a una diferencia de uno o dos aciertos. Esta clase se conecta con métricas, con baselines y con generalización y tamaño de muestra, donde se profundiza en cuántos datos se necesitan.

### B89-C09 — Baselines

La pregunta es contra qué se compara un modelo cuántico para saber si vale la pena. Una línea base, o *baseline*, es un método sencillo y bien ajustado que sirve de referencia: un modelo que siempre predice lo más frecuente, una regresión logística, un kernel clásico, una red pequeña.

La regla es que la línea base debe tener los mismos datos, la misma partición, un presupuesto comparable de ajuste y la misma métrica. Una comparación justa es la que el modelo clásico podría ganar con honestidad.

Cuesta aceptarlo, porque el resultado más habitual es que la línea base sencilla iguale o supere al modelo cuántico en problemas pequeños. Eso no es un fracaso, es información. La clase se conecta con comparación con kernels clásicos, comparación con redes pequeñas y con hipótesis falsables.

### B89-C10 — Hipótesis falsables

La pregunta es cómo se plantea una afirmación para que un experimento pueda desmentirla. Una hipótesis falsable dice de antemano qué resultado la contradiría. Decir «el modelo cuántico es mejor» no sirve; decir «con estos 200 datos sintéticos, el kernel cuántico supera a un kernel gaussiano en exactitud por más de dos puntos en al menos ocho de diez particiones» sí sirve.

Esa precisión obliga a decidir antes de mirar los datos qué métrica, qué umbral, qué comparación y qué número de repeticiones se usan. Así se evita ajustar el criterio a lo que salió.

Lo difícil es aceptar el resultado nulo, es decir, que no se observe diferencia. Esta clase conecta con todas las anteriores y desemboca en la clase final sobre experimentos falsables y resultados nulos.

### B89-C11 — Codificación de amplitud y ángulo

La pregunta es cómo se guardan los números de un dato en un estado cuántico y qué cuesta hacerlo. En la codificación por ángulo, cada número se convierte en el ángulo de una rotación sobre un qubit; con n números se usan n qubits. En la codificación por amplitud, los números se convierten en las amplitudes del estado, de modo que n qubits guardan 2 elevado a n números, es decir 8 con tres qubits y 1.024 con diez.

Parece una ganancia enorme, pero hay una letra pequeña. En general, preparar un estado cualquiera con esas amplitudes exige un número de operaciones que también crece como 2 elevado a n, salvo estructuras especiales. Además, las amplitudes deben normalizarse, y se pierde la escala original.

Esta clase detalla los feature maps y se conecta con costo de entrenamiento: el costo de cargar el dato puede anular cualquier ventaja posterior.

### B89-C12 — Medición y funciones de pérdida

La pregunta es qué se mide al final de un circuito y cómo esa medición se convierte en una pérdida. Medir un observable, por ejemplo el valor esperado del operador Z, da un número entre menos uno y uno que sirve de salida del modelo. Una pérdida, como el error cuadrático, compara esa salida con la etiqueta.

Hay un matiz importante: el valor esperado no se obtiene de una sola medición, sino promediando muchas. Con 1.000 disparos y un valor esperado verdadero de 0,697, la desviación típica de la estimación es 0,023. El modelo nunca ve el valor exacto.

Cuesta distinguir pérdidas globales, que miran todos los qubits a la vez, de pérdidas locales, que miran pocos. Las globales tienden a empeorar los barren plateaus. Esta clase se conecta con circuitos variacionales y con gradientes por parameter shift.

### B89-C13 — Gradientes por parameter shift

La pregunta es cómo se calcula la pendiente de la pérdida respecto de un ángulo cuando solo podemos ejecutar el circuito. La regla del desplazamiento de parámetro, o *parameter shift*, dice que, para cierto tipo de puertas, la derivada se obtiene evaluando el circuito en dos ángulos desplazados y restando.

Con un qubit y una rotación, la salida es el coseno de theta. La regla da la derivada como la mitad de la diferencia entre la salida en theta más pi medios y en theta menos pi medios. Con theta igual a 0,8 resulta menos 0,7174, que coincide con menos seno de 0,8. Es una derivada exacta, no una aproximación por diferencias pequeñas.

Lo que cuesta es el costo: cada parámetro necesita dos ejecuciones por gradiente, y cada ejecución es ruidosa. Esta clase se conecta con optimizadores híbridos y con costo de entrenamiento.

### B89-C14 — Optimizadores híbridos

La pregunta es qué algoritmo de optimización conviene cuando cada evaluación es cara y ruidosa. Hay optimizadores que usan gradientes, como el descenso de gradiente y sus variantes, y optimizadores que no los usan, como la búsqueda directa o los métodos que aproximan la pérdida con un modelo.

La idea central es que el ruido de disparos engaña a los métodos que confían en diferencias finas, y que el paso de aprendizaje debe elegirse con cuidado. Un ejemplo: si el gradiente verdadero vale 0,01 y la estimación tiene un error típico de 0,016, la dirección elegida es casi un volado.

La clase cuesta porque no hay un ganador universal; depende del problema, del ruido y del presupuesto. Conecta con gradientes por parameter shift, con ruido y estimación de métricas y con costo de entrenamiento.

### B89-C15 — Ruido y estimación de métricas

La pregunta es cuánto error mete el ruido, tanto el de disparos como el del dispositivo, en las cifras que reportamos. Hay dos fuentes distintas. El ruido de disparos es estadístico y baja con la raíz del número de repeticiones. El ruido del dispositivo es un sesgo que no desaparece por repetir más.

Un ejemplo de simulación con 200 repeticiones: con 100 disparos, la desviación de la estimación es 0,073; con 1.000 baja a 0,023, y con 10.000 a 0,007. Cada multiplicar por diez los disparos divide el error por algo más de tres.

Lo difícil es no confundir ambos ruidos. Esta clase se conecta con ruido, con métricas y con datos pequeños, porque los intervalos de una métrica deben incluir toda la incertidumbre.

### B89-C16 — Datos sintéticos de tamaño controlado

La pregunta es cómo generar datos artificiales para probar un modelo con condiciones conocidas. Un conjunto sintético se fabrica con una regla que nosotros decidimos, de modo que sabemos cuál es la respuesta correcta y cuánto ruido hay.

La ventaja es el control: podemos variar el tamaño, la dificultad y la dimensión una sola cosa a la vez. El peligro es que los datos sintéticos pueden favorecer sin querer a un modelo, por ejemplo si la regla se fabrica con la misma estructura que el feature map. Es un riesgo que la literatura sobre ventajas cuánticas discute con frecuencia.

Esta clase se conecta con datos pequeños, con generalización y con hipótesis falsables, porque un experimento sintético bien diseñado es un banco de pruebas honesto.

### B89-C17 — Comparación con kernels clásicos

La pregunta es si el quantum kernel hace algo que un kernel clásico no puede. La comparación se hace con los mismos datos, ajustando por igual los hiperparámetros de ambos, como el ancho en un kernel gaussiano.

Hay un fenómeno que ilustra el riesgo. Con un mapa de rotaciones independientes, el kernel entre dos datos al azar vale en promedio 0,70 elevado al número de variables. Con 16 variables ronda 0,004 y con 32 queda en torno de una cienmilésima. La matriz de parecidos se parece a la identidad: todo es «distinto» de todo, y el modelo solo memoriza.

Esta clase conecta con quantum kernels y con baselines, y obliga a probar un kernel clásico bien ajustado antes de declarar nada.

### B89-C18 — Comparación con redes pequeñas

La pregunta es cómo se compara un circuito variacional con una red neuronal de tamaño parecido. «Tamaño parecido» puede significar mismo número de parámetros, mismo tiempo de cómputo o mismo número de evaluaciones, y cada criterio cuenta una historia distinta.

Un ejemplo: un circuito con 24 parámetros contra una red con 24 pesos. Si la red se entrena con un optimizador moderno y el circuito con un método ruidoso, la comparación ya no es justa por el solo hecho de la herramienta de entrenamiento.

Esta clase cuesta porque hay que reportar varias versiones de la comparación. Se conecta con baselines, con costo de entrenamiento y con experimentos falsables.

### B89-C19 — Generalización y tamaño de muestra

La pregunta es si lo aprendido con los datos de entrenamiento sirve con datos nuevos. Un modelo con muchos parámetros y pocos datos tiende a memorizar. La brecha entre el error de entrenamiento y el de prueba es la señal más directa de ese problema.

Un ejemplo: con 40 casos de prueba, una exactitud de 0,80 tiene un error estándar de 0,063. Un solo acierto de diferencia mueve la cifra 0,025, o sea menos de la mitad de su error. No se puede declarar un ganador con esa evidencia.

La clase conecta con datos pequeños, con métricas y con datos sintéticos de tamaño controlado, donde se ve cómo crece la confianza con la muestra.

### B89-C20 — Costo de entrenamiento

La pregunta es cuánto cuesta, de verdad, entrenar un modelo cuántico, y no solo cuánto tarda el circuito. Hay que sumar el costo de cargar los datos, el número de parámetros por dos ejecuciones del parameter shift, el número de disparos, las iteraciones del optimizador y las repeticiones para promediar el ruido.

Un cálculo de ejemplo: con 20 parámetros, 2 ejecuciones por parámetro, 1.000 disparos y 100 iteraciones, resultan 4 millones de disparos por dato. Y eso sin contar la cola de espera ni la mitigación de errores.

Cuesta porque el costo real se expresa en varias monedas: tiempo, energía, dinero y esfuerzo humano. La clase se conecta con entrenamiento híbrido, optimizadores híbridos y codificación de amplitud.

### B89-C21 — Experimentos falsables y resultados nulos

La pregunta final es cómo se cierra el método. Un experimento falsable se diseña para poder fallar, se registra antes de ejecutarlo y se informa completo, incluso si el resultado es que no hay diferencia. Un resultado nulo no es un error: es la respuesta que con más frecuencia da un buen experimento en este campo.

Un ejemplo de informe sano: «con 200 datos sintéticos y diez particiones, el kernel cuántico no superó al gaussiano por más de dos puntos; la diferencia media fue de 0,4 puntos con intervalo que incluye el cero». Se puede escribir eso sin vergüenza.

Esta clase reúne todo el bloque y cierra el ciclo con las hipótesis falsables y las líneas base. Se conecta, hacia el futuro, con B90.

## Conceptos clave paso a paso

### De un dato a un estado

Todo empieza por una pregunta práctica: tenemos una tabla de números y un dispositivo que solo entiende puertas y mediciones. El feature map es el puente. Con un qubit, la rotación de ángulo x sobre el estado inicial cero produce un estado cuya probabilidad de dar uno al medir es el seno al cuadrado de x medios. Con x pequeño, esa probabilidad es casi cero; con x igual a pi, es uno.

Con varios datos se usan varios qubits, uno por variable en la codificación por ángulo. Dos cosas importan. La primera es que el ángulo es periódico: x y x más dos pi producen el mismo estado, así que conviene escalar los datos a un rango que no se repita, por ejemplo entre cero y pi. La segunda es que el mapa fija desde el principio qué parecidos puede ver el modelo. Si el mapa trata igual a dos datos distintos, ningún entrenamiento los separará.

### De un estado a una predicción

Después del mapa viene el circuito con parámetros. Cada puerta con ángulo theta es una perilla. Al final se mide un observable, por ejemplo Z, cuyo valor esperado es un número entre menos uno y uno. Ese número es la salida del modelo, y se puede interpretar como una puntuación: positiva para una clase, negativa para la otra.

Ese valor esperado no se obtiene de golpe. Cada disparo da un resultado de cero o uno, y el valor esperado se estima promediando. Por eso la salida del modelo es una variable aleatoria con una dispersión que depende del número de disparos. Lo veremos en el ejemplo dos.

### Del parecido a la clasificación

Un camino alternativo al circuito variacional es el kernel. En lugar de entrenar los parámetros del circuito, se fija el feature map y se usa el solapamiento entre estados como medida de parecido. Con la matriz de parecidos entre todos los pares de datos de entrenamiento, un método clásico, como una máquina de vectores soporte, encuentra la frontera.

La ventaja práctica es que el único trabajo cuántico es calcular parecidos, y que el entrenamiento es un problema clásico convexo, sin mesetas estériles de optimización. El costo es que hay que calcular una cantidad de parecidos que crece con el cuadrado del número de datos, y cada uno se estima con disparos.

### El bucle y sus peajes

En el entrenamiento híbrido hay peajes en cada vuelta. Se paga la codificación, se paga cada ejecución del circuito, se paga la estimación con disparos y se paga el cálculo clásico. Además, el paisaje de la pérdida puede ser plano, ruidoso o lleno de mínimos locales.

La regla del desplazamiento permite obtener gradientes exactos en puertas de rotación sin diferenciar a mano, pero a razón de dos ejecuciones por parámetro. Con muchos parámetros el bucle se vuelve caro. De ahí que se hable tanto de circuitos poco profundos y de pérdidas locales.

### Por qué el gradiente se apaga

Un estado cuántico de n qubits vive en un espacio de 2 elevado a n dimensiones. Si el circuito es lo bastante aleatorio, casi todos los estados que produce se parecen a «un estado típico», y las medidas locales de un estado típico dan casi siempre lo mismo. Cambiar un parámetro mueve el resultado muy poco, y el gradiente es diminuto en casi todos los puntos.

Esa intuición está formalizada en un resultado conocido de McClean y colaboradores, citado en las referencias, para circuitos que se parecen a unitarias aleatorias. Para un modelo de juguete, el ejemplo tres calcula una caída exponencial a mano. Lo importante para el estudio es retener qué la causa: la combinación de muchos qubits, mucha aleatoriedad en el circuito y una pérdida que mira todo el sistema a la vez.

### Ruido de disparos y ruido del dispositivo

Hay que separar dos tipos de error. El ruido de disparos aparece incluso en un dispositivo perfecto, porque una medición cuántica es aleatoria y estimamos probabilidades con un número finito de repeticiones. Se controla con más repeticiones.

El ruido del dispositivo, en cambio, viene de imperfecciones en puertas, de interacción con el entorno y de errores de lectura. Su efecto es un sesgo: el valor esperado verdadero cambia. Repetir más veces no lo arregla, solo lo estima con más precisión. Se mitiga con técnicas de caracterización y de mitigación de errores, que tienen su propio costo.

### Qué es una comparación justa

Una comparación justa tiene cinco condiciones. Mismos datos, con la misma partición entre entrenamiento y prueba. Misma métrica, definida de antemano. Presupuesto de ajuste comparable, es decir, el mismo esfuerzo en buscar hiperparámetros para ambos modelos. Varias repeticiones con semillas distintas, y un intervalo de incertidumbre en lugar de una sola cifra. Y una línea base sencilla que cierre la puerta a explicaciones triviales.

Si una de las cinco falta, la conclusión debe escribirse con una cautela proporcional. Eso no es pedantería. Es lo que permite que otra persona repita el experimento y llegue a lo mismo.

### Cuatro niveles de afirmación

Cuando leas un texto sobre IA cuántica, pregúntate a qué nivel se está hablando. Una afirmación teórica dice qué es posible en principio, bajo supuestos. Una afirmación por simulación dice qué ocurre en un ordenador clásico que imita al cuántico, normalmente con pocos qubits. Una afirmación experimental dice qué se midió en un dispositivo real, con su ruido. Una afirmación comercial dice que algo es útil, rápido o rentable.

Esos niveles no se heredan. Una ventaja teórica no implica una ventaja experimental, y una experimental sobre un problema artificial no implica una comercial. Un buen lector pide, para cada salto, la evidencia correspondiente.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirse. Son datos sintéticos y modelos de juguete: sirven para entender el mecanismo, no para opinar sobre dispositivos reales. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: un feature map de un qubit y su kernel

Tenemos un solo dato numérico. El feature map aplica una rotación de ángulo x al estado cero. La probabilidad de medir uno es el seno al cuadrado de x medios.

Paso uno: con x igual a 0,5, esa probabilidad es el seno al cuadrado de 0,25, que vale 0,0612. Paso dos: el kernel entre dos datos x y x' es el solapamiento al cuadrado entre sus estados. Para este mapa se simplifica al coseno al cuadrado de la mitad de la diferencia. Paso tres: con x igual a 0,5 y x' igual a 1,7, la diferencia es 1,2, su mitad es 0,6, el coseno de 0,6 es 0,8253 y su cuadrado es 0,6812.

Lectura: los datos 0,5 y 1,7 se parecen en un 68 %, según este mapa. Si x fuera igual a x', el kernel valdría exactamente uno. Si la diferencia fuera pi, valdría cero. Se comprueba con Python.

```python
import math
x, xp = 0.5, 1.7
print(math.sin(x/2)**2, math.cos((x-xp)/2)**2)  # 0.0612..., 0.6811...
```

### Ejemplo 2: gradiente por parameter shift y ruido de disparos

El circuito aplica una rotación de ángulo theta y mide Z. La salida exacta es el coseno de theta. Con theta igual a 0,8 vale 0,6967.

Paso uno: la regla del desplazamiento dice que la derivada es la mitad de la diferencia entre la salida en theta más pi medios y en theta menos pi medios. Esas salidas son menos 0,7174 y 0,7174. Paso dos: la mitad de la diferencia es menos 0,7174. Paso tres: la derivada exacta del coseno es menos el seno de 0,8, que también es menos 0,7174. Coinciden.

Ahora el ruido. Cada medición da cero o uno; la salida Z se estima como uno menos dos veces la fracción de unos. Con N disparos, la desviación típica es la raíz de uno menos la salida al cuadrado, dividido entre N. Con N igual a 1.000 es 0,0227. En una simulación con 200 repeticiones se obtuvo 0,0728 con 100 disparos, 0,0234 con 1.000 y 0,0072 con 10.000, muy cerca de la fórmula (0,0717, 0,0227 y 0,0072).

Para el gradiente se usan dos evaluaciones independientes, cada una con varianza (1 − 0,7174²)/N, es decir 0,4854/N. La desviación típica del gradiente estimado es entonces la raíz de 2 por 0,4854 entre N, dividida entre 2: con N igual a 1.000, 0,0156. Es pequeña frente a 0,717. Pero si el gradiente verdadero fuera diez mil veces menor, ese mismo ruido lo taparía por completo. Esa es la conexión directa con las mesetas estériles.

```python
import math
t = 0.8
f = math.cos
ps = (f(t + math.pi/2) - f(t - math.pi/2)) / 2
print(ps, -math.sin(t))                 # -0.7173..., -0.7173...
print(math.sqrt((1 - f(t)**2) / 1000))  # 0.0226...
```

### Ejemplo 3: una meseta estéril de juguete

Imagina n qubits, cada uno con su propia rotación independiente de ángulo theta con índice i. La pérdida global es uno menos la probabilidad de medir todos los qubits en cero. Esa probabilidad es el producto de n factores, cada uno el coseno al cuadrado de theta medios.

Paso uno: el gradiente respecto del primer ángulo es medio seno de ese ángulo, multiplicado por los factores de los demás qubits. Paso dos: si los ángulos se sortean al azar entre cero y dos pi, la media del gradiente es cero. Paso tres: su varianza es la media de seno al cuadrado dividida entre cuatro, que es 1/8, multiplicada por la media del cuarto de coseno de medio ángulo elevada a n menos uno, que es 3/8.

Resultado: la varianza vale 1/8 multiplicado por 0,375 elevado a n menos uno. Con 1 qubit, 0,125. Con 2, 0,0469. Con 4, 0,0066. Con 8, 0,00013. Con 12, 2,6 por diez a la menos seis. Con 16, 5,1 por diez a la menos ocho. Entre uno y ocho qubits, la varianza se divide por casi mil (958,9). La simulación con 20.000 sorteos coincide hasta ocho qubits; con 12 y 16 el estimador ya es ruidoso, que es justo el problema que se ilustra.

Limitación honesta: este modelo es de juguete. No tiene entrelazamiento ni capas profundas. Sirve para ver el mecanismo, no para describir un dispositivo real ni para sacar cifras sobre ellos.

```python
for n in (1, 2, 4, 8, 12, 16):
    print(n, 0.125 * (3/8) ** (n - 1))
```

### Ejemplo 4: un kernel que se aplana

Tomamos el kernel de rotaciones independientes con n variables. Para dos datos al azar con cada variable entre cero y pi, cada factor tiene media (1 + (2/pi)²)/2, que es 0,7026. Como los factores son independientes, la media del kernel es 0,7026 elevado a n.

Los valores teóricos son 0,70 con una variable, 0,24 con cuatro, 0,059 con ocho, 0,0035 con dieciséis y 1,2 por diez a la menos cinco con treinta y dos. Una simulación de 5.000 pares dio 0,700, 0,251, 0,059, 0,00375 y 2,0 por diez a la menos cinco.

Lectura: con muchas variables todos los datos parecen casi ortogonales. La matriz de kernel se acerca a la matriz identidad, y un clasificador con esa matriz solo puede memorizar los puntos de entrenamiento. La salida práctica es reducir las variables, escalar los datos con un factor que acerque el kernel a un régimen útil, o usar un kernel clásico mejor adaptado. Aquí no hay ventaja cuántica alguna: un kernel clásico con la misma fórmula lo calcula en una línea.

### Ejemplo 5: cuántos datos de prueba hacen falta

Un modelo acierta 32 de 40 casos de prueba: exactitud 0,80. Su error estándar es la raíz de 0,8 por 0,2 entre 40, es decir 0,0632. Un intervalo de Wilson del 95 % va de 0,652 a 0,895. Otro modelo acierta 31: 0,775. Los dos intervalos se solapan casi por completo.

Una diferencia de un acierto equivale a 0,025, menos de la mitad del error estándar. Con 400 casos de prueba y la misma exactitud, el error estándar baja a 0,02, y una diferencia de 0,025 sigue sin ser concluyente, pero ya se puede discutir. La conclusión de método es clara: con 40 casos solo se detectan diferencias grandes.

### Ejemplo 6: atenuación por ruido en un modelo de juguete

Supón que cada puerta conserva una fracción fija de la señal. Es un modelo simplificado, no una medida de un dispositivo real. Con 50 puertas que conservan el 99 %, la señal se multiplica por 0,99 elevado a 50, que es 0,605. La salida ideal de 0,6967 pasa a 0,4215.

Con puertas que conservan el 98 %, el factor es 0,364 y la salida cae a 0,2537. Una mejora aparentemente pequeña por puerta, de dos a un punto porcentual, cambia mucho el resultado al final de una cadena larga. Por eso la profundidad del circuito importa tanto, y por eso los circuitos poco profundos son un tema recurrente del bloque.

### Ejemplo 7: costo de una sola época de entrenamiento

Un circuito de 20 parámetros se entrena con el desplazamiento de parámetro. Cada gradiente necesita 2 ejecuciones por parámetro: 40 ejecuciones. Con 1.000 disparos cada una son 40.000 disparos por dato. Con 100 iteraciones del optimizador son 4.000.000 de disparos por dato.

Con 200 datos de entrenamiento, aun usando un solo dato por iteración, hay que sumar varias pasadas completas. La suma sube a cifras de millones sin esfuerzo. Compárese con una red neuronal clásica de 20 pesos, cuyo gradiente se obtiene con una sola pasada hacia atrás. No se afirma aquí que lo cuántico sea siempre más caro; se afirma que el costo debe contarse completo y comparado.

### Ejemplo 8: un caso de análisis, un titular

Un titular ficticio dice: «El algoritmo cuántico clasifica con 92 % de exactitud». Antes de reaccionar, se le hacen preguntas. ¿Cuántos casos de prueba? Con 25, el error estándar rondaría 0,054. ¿Frente a qué línea base? Si una regresión logística obtiene 91 %, la diferencia no dice nada. ¿Se ejecutó en un dispositivo o se simuló? ¿Con cuántos qubits y con qué datos? ¿Quién eligió la métrica y cuándo?

Este caso no usa cifras reales: se construyó para practicar la lectura. Muchos titulares de este tipo pierden fuerza con tres preguntas, pero eso es una impresión pedagógica, no una estadística. El método es lo que importa.

## Errores frecuentes y malentendidos

El primer malentendido es creer que «cuántico» significa «más potente». Un computador cuántico no es un computador clásico más rápido en todo. Solo en problemas con cierta estructura puede haber una ventaja, y para el aprendizaje automático con datos reales casi no hay ventajas demostradas en la práctica.

El segundo error es comparar contra una línea base débil. Si el modelo clásico se entrena con valores por defecto y el cuántico con muchas horas de ajuste, el resultado habla del esfuerzo, no de la tecnología. La solución es dar a ambos el mismo presupuesto y reportarlo.

El tercero es ignorar el costo de la codificación. Cargar 1.024 números en 10 qubits mediante la codificación de amplitud suena eficiente, pero en general preparar ese estado cuesta del orden de 1.024 operaciones. Si ese costo se omite en la cuenta, una supuesta aceleración desaparece.

El cuarto es confundir el ruido de disparos con el ruido del dispositivo. El primero baja si se repite más, el segundo no. Una barra de error que solo incluye el primero es demasiado optimista.

El quinto es leer una diferencia mínima con pocos datos como una victoria. Con 40 casos de prueba, un acierto de diferencia no significa nada. Hay que mirar el intervalo, no el punto.

El sexto es probar solo con datos sintéticos hechos a la medida del modelo. Si los datos se fabrican con la misma estructura que el mapa de rotaciones, el modelo gana porque se le regaló el problema. Los datos sintéticos son útiles cuando se declara cómo se generaron y se prueban contra más de un modelo.

El séptimo es pensar que un modelo, cuántico o no, puede predecir un sorteo genuinamente aleatorio. No hay patrón que aprender. Cualquier «acierto» en datos pasados de un sorteo bien hecho es sobreajuste o coincidencia, y se desvanece con datos nuevos.

El octavo es olvidar el resultado nulo. No haber visto diferencia es un resultado legítimo. Ocultarlo, o repetir el experimento con cambios hasta que salga algo, es una forma de autoengaño que deja cifras bonitas y conclusiones falsas.

El noveno es tomar un modelo de juguete como retrato de la realidad. Los ejemplos de este bloque con un qubit o con rotaciones independientes sirven para ver cómo funciona un mecanismo. No dicen cuánto tardaría o rendiría un dispositivo concreto.

El décimo es mezclar los niveles de afirmación. Una prueba teórica bajo supuestos ideales, una simulación pequeña y una demostración en hardware son tres cosas distintas, y una nota de prensa que las junta es una cuarta, con otro objetivo.

## Glosario bilingüe

- **Qubit / qubit**: unidad básica de información cuántica; su medición da cero o uno con ciertas probabilidades.
- **Feature map / feature map**: receta que convierte un dato clásico en un estado cuántico.
- **Codificación por ángulo / angle encoding**: cada número del dato se vuelve el ángulo de una rotación.
- **Codificación por amplitud / amplitude encoding**: los números del dato se vuelven amplitudes de un estado.
- **Circuito variacional / variational circuit**: circuito con puertas parametrizadas que se ajustan para minimizar una pérdida.
- **Ansatz / ansatz**: forma elegida para el circuito variacional.
- **Kernel cuántico / quantum kernel**: parecido entre dos datos medido como solapamiento de sus estados.
- **Entrenamiento híbrido / hybrid training**: bucle entre un circuito cuántico y un optimizador clásico.
- **Meseta estéril / barren plateau**: región donde el gradiente es casi nulo en todas partes.
- **Disparo / shot**: una repetición de la ejecución y la medición de un circuito.
- **Observable / observable**: magnitud medible, como el operador Z.
- **Valor esperado / expectation value**: promedio de los resultados de medir un observable.
- **Desplazamiento de parámetro / parameter shift**: regla que da gradientes evaluando el circuito en dos ángulos desplazados.
- **NISQ / NISQ**: era de dispositivos pequeños y ruidosos, sin corrección completa de errores.
- **Ruido de disparos / shot noise**: error estadístico por medir un número finito de veces.
- **Mitigación de errores / error mitigation**: técnicas para reducir el efecto del ruido sin corregirlo del todo.
- **Línea base / baseline**: método sencillo de referencia contra el que se compara.
- **Hipótesis falsable / falsifiable hypothesis**: afirmación que un resultado posible podría contradecir.
- **Resultado nulo / null result**: experimento que no muestra la diferencia buscada.
- **Generalización / generalization**: rendimiento con datos que el modelo no vio al entrenar.
- **Sobreajuste / overfitting**: memorizar los datos de entrenamiento en lugar de aprender su regla.
- **Intervalo de confianza / confidence interval**: rango que expresa la incertidumbre de una estimación.
- **Fidelidad / fidelity**: medida de parecido entre dos estados cuánticos, entre cero y uno.
- **Pérdida global y local / global and local cost**: pérdida que mira todos los qubits o solo unos pocos.

## Al terminar podrás

- Explicar con tus palabras cómo entra un dato clásico en un circuito, y comparar la codificación por ángulo con la de amplitud, incluido su costo.
- Describir un circuito variacional y el bucle de entrenamiento híbrido, nombrando qué parte es clásica y cuál es cuántica.
- Calcular a mano el kernel de un qubit y un gradiente por desplazamiento de parámetro, y comprobar ambos con código.
- Distinguir el ruido de disparos del ruido del dispositivo y estimar cuántos disparos necesitas para una precisión dada.
- Explicar qué es una meseta estéril, de dónde viene la intuición y qué remedios parciales se discuten.
- Reconocer cuándo un conjunto de datos es demasiado pequeño para sostener una comparación.
- Diseñar una comparación justa contra una línea base clásica y un kernel clásico bien ajustado.
- Formular una hipótesis falsable, con métrica, umbral y número de repeticiones fijados de antemano.
- Leer un titular sobre IA cuántica y clasificar sus afirmaciones como teóricas, simuladas, experimentales o comerciales.
- Redactar un informe honesto que incluya un resultado nulo sin dramatismo.

## El hilo entre las clases

El hilo conductor es una pregunta repetida a distintas escalas: ¿de dónde viene la señal y cuánto se puede fiar uno de ella? En feature maps, la señal es el dato codificado, y cuesta saber si el mapa conserva lo importante. En circuitos variacionales y entrenamiento híbrido, la señal es el gradiente que guía al optimizador. En barren plateaus y ruido, la señal se debilita hasta confundirse con el azar. En métricas y datos pequeños, la señal es la diferencia entre dos modelos, y hay que ver si supera su incertidumbre.

Las clases se ordenan en tres tramos. El primero, de feature maps a quantum kernels, construye el modelo y ofrece dos caminos: entrenar un circuito o calcular parecidos. El segundo, de entrenamiento híbrido a ruido, enseña cómo se entrena y qué lo dificulta. El tercero, de métricas a hipótesis falsables, enseña cómo se evalúa y cómo se evita engañarse.

La fase de profundización retoma cada tramo con más detalle. La codificación de amplitud y ángulo detalla los feature maps. La medición, el parameter shift y los optimizadores detallan el entrenamiento. El ruido y la estimación de métricas detallan la evaluación. Los datos sintéticos, la generalización y el costo conectan con las comparaciones con kernels y redes pequeñas. La última clase cierra con la disciplina de los resultados nulos.

Hay también un hilo con el resto del programa. De B76 viene la idea de generalizar y evaluar. De B86 vienen los estados y las mediciones. De B88 viene el patrón variacional. Hacia adelante, B90 retoma la aleatoriedad cuántica con la cautela que aquí se entrena: una cosa es que la física cuántica produzca resultados impredecibles, y otra que una máquina pueda aprovechar esa impredecibilidad para adivinar sorteos, que no puede.

## Debates abiertos y límites

Este es un campo joven y varios asuntos siguen abiertos. Aquí se presentan como preguntas, no como veredictos.

¿Existe una ventaja práctica del aprendizaje automático cuántico? Hay resultados teóricos que muestran separaciones para problemas construidos con estructuras especiales, y hay trabajos que discuten que muchas supuestas aceleraciones dependen de supuestos de carga de datos. También hay algoritmos clásicos «inspirados en lo cuántico» que igualaron algunas propuestas; el trabajo de Ewin Tang en 2019 sobre sistemas de recomendación es un ejemplo citado con frecuencia, que conviene leer en la fuente. La respuesta general sigue sin consenso, y cualquier afirmación debe hacerse para un problema y un modelo concretos.

¿Se pueden evitar las mesetas estériles? Hay remedios parciales: pérdidas locales, circuitos poco profundos, inicializaciones cuidadosas, estructuras que respetan simetrías del problema. Pero también se discute si los circuitos que evitan las mesetas son tan simples que un ordenador clásico podría simularlos. Es un debate real sobre qué se gana al evitar el problema.

¿Qué papel juegan los datos? Un trabajo muy citado sobre «el poder de los datos» argumenta que tener datos del problema cambia la comparación entre modelos cuánticos y clásicos. Lo prudente es entender que la ventaja o su ausencia depende del conjunto de datos, no solo del modelo.

¿Cuándo los dispositivos serán lo bastante grandes? No lo sabemos con certeza. Cualquier fecha o cifra de qubits que se oiga debe verificarse con una fuente primaria y su fecha, porque cambian rápido y se prestan al marketing.

Límites del bloque. Es un temario revisado de fichas por desarrollar, no un curso terminado. Usa modelos de juguete y datos sintéticos. No trata hardware real, ni cuentas en la nube de ningún proveedor, ni dinero. No ofrece recomendaciones de inversión, ni sobre empresas del sector, ni sobre apuestas. Y repetimos lo esencial: ni la IA ni la computación cuántica pueden predecir un sorteo genuinamente aleatorio.

## Cómo estudiar el bloque

Empieza por el mapa y por las dos figuras. Antes de leer una clase, mira de nuevo el bucle híbrido y pregúntate en qué paso se situaría lo que vas a estudiar. Eso da un lugar a cada idea.

Haz las cuentas pequeñas a mano. El kernel de un qubit, el parameter shift y la varianza del juguete son tres cálculos de cinco minutos que fijan el mecanismo mejor que cualquier explicación. Después compáralos con el código y busca de dónde sale cualquier diferencia.

Escribe tus predicciones antes de ejecutar. «Con 8 qubits esperaría una varianza unas mil veces menor que con uno.» Si no coincide, no pasa nada: el desajuste es lo más instructivo.

Usa siempre una línea base. Cada vez que veas un resultado de un modelo cuántico, pregúntate cuánto da un modelo clásico sencillo. Haz de esa pregunta un reflejo.

Lleva un cuaderno de afirmaciones. Para cada texto que leas, apunta qué se afirma, de qué nivel es y qué evidencia lo respalda. Con el tiempo notarás patrones.

Un plan razonable de estudio: una primera vuelta lenta por las diez clases del núcleo, con los ejemplos 1 a 4; una pausa para repasar con el ejemplo 5 y 6 cuando llegues a datos pequeños y ruido; y una segunda vuelta por la profundización, centrada en el costo y en el diseño de experimentos. Dedica a la clase final el tiempo que sea necesario, porque es la que convierte lo aprendido en método.

Si algo se te atraganta, no insistas en la misma explicación. Cambia de ángulo: pasa del cálculo a la simulación, de la simulación al dibujo, del dibujo a explicárselo a alguien. Cada cambio muestra un aspecto distinto del mismo concepto.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas estas condiciones, y solo entonces. Todas son comprobables.

1. Resuelves sin ayuda las preguntas de [la autoevaluación](AUTOEVALUACION.md) y sabes explicar por qué cada respuesta es correcta.
2. Calculas a mano el kernel de un qubit para dos datos cualesquiera y obtienes el mismo valor que el código.
3. Calculas un gradiente por desplazamiento de parámetro y lo comparas con la derivada exacta.
4. Explicas con un ejemplo por qué el gradiente puede apagarse al crecer el número de qubits y cuál es el límite de ese ejemplo.
5. Estimas cuántos casos de prueba necesitas para distinguir dos exactitudes, y justificas tu cifra con un error estándar.
6. Diseñas por escrito una comparación entre un modelo cuántico y una línea base clásica con las cinco condiciones de una comparación justa.
7. Formulas una hipótesis falsable con métrica, umbral y número de repeticiones, y dices qué resultado la refutaría.
8. Clasificas cinco frases de ejemplo como afirmaciones teóricas, simuladas, experimentales o comerciales.
9. Redactas un párrafo de informe que reporte un resultado nulo con claridad.

Una advertencia de honestidad. Este criterio es un autocontrol. Dar el bloque por completo requiere además la revisión de una persona ajena al proyecto, y las clases de este bloque siguen siendo fichas por desarrollar. Hasta entonces, el estado correcto es «guía de estudio redactada, clases por desarrollar».

## Referencias

- Preskill, J., «Quantum Computing in the NISQ era and beyond», *Quantum*, 2018: introduce el término NISQ y discute qué se puede esperar de dispositivos pequeños y ruidosos. Consulta en línea no verificada.
- McClean, J. R. et al., «Barren plateaus in quantum neural network training landscapes», *Nature Communications*, 2018: resultado clásico sobre la caída exponencial del gradiente en circuitos aleatorios. Consulta en línea no verificada.
- Havlíček, V. et al., «Supervised learning with quantum-enhanced feature spaces», *Nature*, 2019: propone clasificadores con feature maps y kernels cuánticos. Consulta en línea no verificada.
- Schuld, M. y Petruccione, F., *Machine Learning with Quantum Computers*, Springer: libro de texto sobre el campo. Consulta en línea no verificada de la edición.
- Mitarai, K. et al., «Quantum circuit learning», *Physical Review A*, 2018, y Schuld, M. et al., «Evaluating analytic gradients on quantum hardware», *Physical Review A*, 2019: fuentes habituales de la regla del desplazamiento de parámetro. Consulta en línea no verificada.
- Cerezo, M. et al., «Variational quantum algorithms», *Nature Reviews Physics*, 2021: revisión de algoritmos variacionales, incluidos sus retos de entrenamiento. Consulta en línea no verificada.
- Tang, E., «A quantum-inspired classical algorithm for recommendation systems», 2019: ejemplo de algoritmo clásico que igualó una propuesta cuántica. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B88 Optimización cuántica](../B88/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B90 Aleatoriedad y futuro cuántico →](../B90/README.md)**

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
