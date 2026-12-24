<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 93 — Auditoría de aleatoriedad

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 231 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-231-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B92 Criptografía](../B92/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B94 Integridad y antifraude →](../B94/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 93 — Auditoría de aleatoriedad](../../assets/diagramas/bloques/B93.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Imagina que alguien te entrega una larga lista de ceros y unos y te dice: «Esto salió de un generador de números aleatorios. ¿Puedes decirme si es de fiar?». Este bloque enseña a responder esa pregunta con método, con honestidad y con humildad. Es una **auditoría de aleatoriedad**: un examen estadístico y técnico de una fuente de datos que dice ser aleatoria.

La palabra clave es «examen». Un examen no demuestra que alguien sabe todo. Solo muestra que, ante las preguntas que se hicieron, respondió bien o mal. Con los generadores pasa lo mismo. Podemos hacerles muchas preguntas estadísticas: ¿salen tantos unos como ceros?, ¿se repiten demasiado los valores?, ¿un valor ayuda a adivinar el siguiente? Si el generador falla alguna de ellas con claridad, tenemos una pista seria de que algo anda mal. Si las pasa todas, solo sabemos que no encontramos defectos con esas preguntas y con esa cantidad de datos.

Esa asimetría es la idea central del bloque. **Suspender una prueba da información fuerte; aprobarla da información débil.** Todo lo demás se construye alrededor de esa frase: las pruebas de frecuencias, de rachas, de autocorrelación y de chi cuadrado; la corrección cuando se hacen muchas pruebas a la vez; la entropía como medida de incertidumbre; la reproducibilidad de los experimentos; la diferencia entre un generador estadístico y uno criptográfico; el papel de las certificaciones; y los límites de lo que se puede inferir.

El bloque tiene un enfoque **defensivo y educativo**. Se estudia cómo revisar sistemas propios o que se tiene autorización para evaluar: un simulador de un curso, una herramienta de sorteos escolares, una fuente de números dentro de una aplicación que tú mismo construyes. No se enseña a atacar sistemas ajenos, a eludir controles ni a predecir generadores que no son tuyos. Tampoco se pretende adivinar sorteos reales: un sorteo genuinamente aleatorio no se puede predecir ni con estadística, ni con inteligencia artificial, ni con computación cuántica. Lo que sí se puede hacer es comprobar que un generador propio no tiene defectos evidentes y explicar con claridad qué se ha comprobado y qué no.

Todos los datos del bloque son sintéticos: secuencias que generamos nosotros con semillas conocidas, con defectos que introducimos a propósito para ver si las pruebas los detectan. No hay datos de personas, ni cuentas, ni conexiones con operadores o bancos.

Una advertencia de estado, para ser honestos desde el principio. Este bloque tiene veintisiete clases previstas, y todas son **fichas por desarrollar**: el temario está revisado, pero el texto detallado de cada clase aún no está escrito. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Esta guía sí es completa en su función: te explica qué se estudiará, cómo encajan las piezas y cómo comprobar que has entendido, aunque las clases individuales lleguen más tarde.

## Por qué está en ese lugar de la ruta

La justificación del bloque cabe en una frase: la auditoría de azar exige modelos nulos, potencia estadística y límites de certificación. Cada una de esas tres expresiones viene de un bloque anterior, y por eso este bloque tiene tres prerrequisitos.

Un **modelo nulo** es la descripción del mundo «sin nada raro». En una auditoría, es la hipótesis de que la secuencia sale de una fuente ideal: cada símbolo con probabilidad conocida e independiente de los demás. Para comparar los datos con ese modelo hace falta el lenguaje de la contrastación de hipótesis, los valores p y los errores de tipo uno y dos. Eso se estudia en [B23](../B23/README.md), dedicado a la inferencia frecuentista. Sin ese bloque, un valor p parece un número mágico; con él, es una pregunta precisa con una respuesta limitada.

La **potencia estadística** es la capacidad de una prueba para detectar un defecto cuando existe. Se enseña también en inferencia frecuentista, pero aquí se vuelve protagonista, porque auditar es buscar defectos y una búsqueda sin potencia es una búsqueda ciega.

La **entropía**, la medida de cuánta incertidumbre contiene una fuente, viene de [B35](../B35/README.md), el bloque de información y problemas inversos. Allí se aprende que la incertidumbre se puede medir en bits y que hay varias maneras de medirla. En una auditoría esa distinción es crucial: no es lo mismo la entropía de Shannon, que habla del promedio, que la entropía mínima, que habla del peor caso razonable.

Por último, el bloque de [B92](../B92/README.md), criptografía, aporta el contexto de seguridad: por qué un generador que «parece aleatorio» puede ser inútil si alguien puede adivinar su estado interno, y por qué existen generadores diseñados específicamente para resistir a un adversario. No necesitas dominar la criptografía; basta con saber que la seguridad se define frente a un atacante y no frente a una tabla de estadísticas.

Colocar este bloque después de esos tres tiene sentido pedagógico. Primero se aprende a contrastar hipótesis, luego a medir información y luego a pensar en adversarios. Solo entonces se puede auditar con criterio. Si lo estudiaras antes, tendrías una lista de recetas sin entender por qué funcionan ni cuándo engañan.

Mirando hacia delante, el siguiente bloque de la ruta es [B94](../B94/README.md), sobre integridad y antifraude. Allí las ideas de este bloque se aplican a un problema vecino: cómo notar que unos datos o un proceso no se comportan como deberían. La idea común es que lo «anómalo» solo se define respecto a un modelo de lo normal.

## Antes de empezar

Necesitas tres cosas. La primera es manejar con soltura las ideas básicas de probabilidad: una moneda justa, la independencia entre lanzamientos y el promedio esperado. La segunda es recordar, a nivel intuitivo, qué es un contraste de hipótesis: se parte de una hipótesis nula, se calcula qué tan sorprendentes son los datos si esa hipótesis fuera cierta y se mide esa sorpresa con un valor p. La tercera es perderle el miedo a leer fragmentos cortos de Python.

Python se usa en este bloque como cuaderno de comprobación. Todos los números de los ejemplos guiados se calcularon ejecutando código con la biblioteca estándar, sin paquetes externos. Usaremos sobre todo el módulo `math` para raíces y la función de error, el módulo `random` con semilla fija para generar secuencias sintéticas reproducibles y `collections.Counter` para contar. No hace falta programar de antemano: basta con leer el resultado y compararlo con el tuyo.

Algunos acuerdos de notación. Escribimos los números con coma decimal en el texto y con punto dentro del código. La letra $n$ será el tamaño de la muestra, es decir, cuántos símbolos tenemos. La letra $p$ minúscula, sola, será una probabilidad, mientras que «valor p» será el número que sale de una prueba. El símbolo $\alpha$ (alfa) será el nivel de significación: la probabilidad de falsa alarma que aceptamos. Cada símbolo nuevo se explicará la primera vez que aparezca.

Un hábito que conviene adoptar desde ahora: **escribe la hipótesis nula con palabras antes de calcular nada.** Por ejemplo, «los bits son independientes y cada uno vale uno con probabilidad un medio». Si no puedes enunciarla, no sabes qué estás contrastando.

Otro hábito es **registrar todo**: semilla, versión del programa, número de pruebas realizadas y nivel de significación elegido antes de mirar los datos. Esto parece burocracia, pero es lo que separa una auditoría de una pesca de resultados.

Y un último punto de ánimo. Muchas personas creen que auditar azar exige matemática muy avanzada. No es así. Las pruebas básicas se reducen a contar, comparar con lo esperado y medir la sorpresa. Lo difícil no es el cálculo, sino interpretar bien el resultado, y a eso dedica el bloque la mayor parte de su esfuerzo.

## Mapa del bloque

El bloque tiene veintisiete clases en dos fases. La primera, de **núcleo conceptual**, reúne diez clases que presentan las herramientas esenciales: frecuencias, rachas, autocorrelación, chi cuadrado, pruebas múltiples, entropía, reproducibilidad, la diferencia entre generadores comunes y criptográficos, la certificación y los límites de inferencia. La segunda, de **profundización y transferencia**, reúne diecisiete clases que afinan lo anterior: distinguen uniformidad de independencia, formalizan la hipótesis nula de las secuencias, detallan cada familia de pruebas, estudian la potencia, la entropía mínima, las fuentes físicas, los estándares, las suites de pruebas, las muestras defectuosas, las semillas, la brecha entre aprobar pruebas y ser impredecible, y el informe final.

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas significan «ayuda a entender a».

```mermaid
flowchart TD
  H[Hipótesis nula de secuencias] --> F[Frecuencias]
  H --> R[Rachas]
  H --> A[Autocorrelación]
  F --> X[Chi cuadrado]
  F --> U[Uniformidad frente a independencia]
  R --> U
  A --> U
  X --> M[Pruebas múltiples y FDR]
  R --> M
  A --> M
  M --> P[Potencia ante sesgos]
  P --> L[Límites de inferencia]
  E[Entropía] --> EM[Entropía mínima]
  EM --> FS[Fuentes físicas y salud]
  FS --> N[NIST SP 800-90]
  S[Reproducibilidad y semillas] --> SY[Muestras sintéticas]
  SY --> P
  C[RNG frente a CSPRNG] --> D[Aprobar pruebas no es ser impredecible]
  N --> D
  L --> I[Informe con incertidumbre]
  D --> I
  N --> CE[Certificación]
  CE --> I
```

La primera figura es un mapa de las veintisiete clases en el orden en que se estudian. Las diez clases del núcleo conceptual aparecen en ámbar, en dos filas. Las diecisiete de la profundización están en azul, en tres filas. Se lee de izquierda a derecha y de arriba abajo.

![Mapa de las veintisiete clases del bloque en dos fases](../../assets/diagrams/B93/01-mapa-de-clases.svg)

Fíjate en un detalle de numeración. Los identificadores del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que los de la profundización van de C21 a C37, de uno en uno. Es una herencia del programa y no indica dificultad. Lo que manda es la secuencia de estudio, que es la del mapa.

La segunda figura trata de la idea más importante de la auditoría, la **potencia**. Es un gráfico de barras con datos sintéticos. Muestra la probabilidad de detectar un sesgo muy pequeño, una frecuencia de unos de 0,51 en lugar de 0,50, con una muestra de mil, de diez mil y de cien mil bits. Con mil bits la prueba detecta el defecto una de cada diez veces, aproximadamente. Con diez mil, la mitad de las veces. Con cien mil, casi siempre. La línea punteada roja marca el nivel de significación de 0,05, que es la probabilidad de falsa alarma cuando el generador es perfecto.

![Potencia de una prueba de frecuencia según el tamaño de la muestra](../../assets/diagrams/B93/02-potencia-segun-tamano.svg)

La lección del gráfico es que un generador defectuoso puede aprobar si la muestra es pequeña. Por eso un informe de auditoría serio dice siempre cuántos datos se examinaron y qué defectos habría sido capaz de detectar. Volveremos a esto al hablar de potencia y de límites de inferencia, y lo calcularemos con números en uno de los ejemplos guiados.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B93-C01 — Frecuencias](B93-C01.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C03 — Rachas](B93-C03.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C05 — Autocorrelación](B93-C05.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C07 — Chi cuadrado](B93-C07.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C09 — Pruebas múltiples](B93-C09.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C11 — Entropía](B93-C11.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C13 — Reproducibilidad](B93-C13.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C15 — RNG frente a CSPRNG](B93-C15.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C17 — Certificación](B93-C17.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C19 — Límites de inferencia](B93-C19.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C21 — Uniformidad frente a independencia](B93-C21.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C22 — Hipótesis nula de secuencias](B93-C22.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C23 — Pruebas de frecuencia](B93-C23.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C24 — Pruebas de rachas](B93-C24.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C25 — Autocorrelación y espectro](B93-C25.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C26 — Pruebas de bloques](B93-C26.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C27 — Test chi cuadrado y tamaño esperado](B93-C27.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C28 — Pruebas múltiples y FDR](B93-C28.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C29 — Potencia ante sesgos conocidos](B93-C29.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C30 — Estimación de entropía mínima](B93-C30.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C31 — Fuentes físicas y pruebas de salud](B93-C31.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C32 — NIST SP 800-90 y alcance](B93-C32.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C33 — Suites estadísticas y límites](B93-C33.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C34 — Muestras sintéticas con defectos](B93-C34.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C35 — Reproducibilidad y semillas](B93-C35.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C36 — Diferencia entre aprobar pruebas y ser impredecible](B93-C36.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
| [B93-C37 — Informe de auditoría con incertidumbre](B93-C37.md) | 📝 ficha (por desarrollar) | B23, B35, B92 |
<!-- clases:fin -->

## Clase por clase

Cada ficha siguiente describe qué se estudia en la clase. Recuerda que todas son fichas por desarrollar: el temario está revisado y el texto detallado está pendiente.

### B93-C01 — Frecuencias

La pregunta de esta clase es la más simple de toda la auditoría: ¿aparece cada símbolo tantas veces como esperaríamos? Si el generador produce bits, esperamos más o menos la mitad de unos. Si produce dígitos del cero al nueve, esperamos más o menos un diez por ciento de cada uno. La idea central es que «más o menos» tiene un tamaño medible: con diez mil bits, ver 5.100 unos en lugar de 5.000 corresponde a dos desviaciones típicas, algo poco frecuente pero no imposible.

La clase enseña a contar, a calcular la frecuencia relativa y a medir cuánto se aleja de lo esperado en unidades de desviación típica. Lo que más cuesta es aceptar que una frecuencia perfecta, exactamente la mitad, también es sospechosa, porque el azar genuino fluctúa. La clase conecta con Chi cuadrado, que resume muchas frecuencias en un solo número, y con Pruebas de frecuencia, que la retoma con más detalle.

### B93-C03 — Rachas

Una **racha** es un tramo de símbolos iguales seguidos. La pregunta es si las rachas son demasiado largas, demasiado cortas o demasiado numerosas. Una moneda que alterna cara y cruz sin parar tiene frecuencias perfectas, pero casi ningún azar real se comporta así. Una secuencia que casi nunca cambia de símbolo tiene pocas rachas y también es sospechosa.

La idea central es que el número de rachas de una secuencia aleatoria tiene un valor esperado y una dispersión que se pueden calcular. En una secuencia de cien bits con 42 unos y 58 ceros, se esperan unas 49,7 rachas. La clase enseña a contarlas y a comparar con ese valor. Lo difícil es la intuición humana: tendemos a creer que el azar «alterna más» de lo que realmente alterna. Conecta con Autocorrelación, que mide una dependencia parecida de otra manera, y con Pruebas de rachas.

### B93-C05 — Autocorrelación

La pregunta es si un valor ayuda a adivinar el siguiente. La **autocorrelación** mide la relación entre una serie y ella misma desplazada cierto número de posiciones, llamado retardo. Si el retardo es uno, compara cada valor con el inmediatamente anterior. Un coeficiente cercano a cero indica que no hay relación lineal; uno cercano a uno indica que los valores consecutivos se parecen mucho.

Un ejemplo breve: en una serie sintética de mil números uniformes, la autocorrelación con retardo uno fue de 0,007, muy por debajo del umbral aproximado de 0,062. En otra serie, donde cada valor repetía el anterior con probabilidad 0,3, salió 0,30. La clase explica de dónde sale ese umbral y por qué un solo retardo no basta. Lo que más cuesta es entender que la autocorrelación solo ve relaciones lineales. Conecta con Uniformidad frente a independencia y con Autocorrelación y espectro.

### B93-C07 — Chi cuadrado

El estadístico **chi cuadrado** resume en un solo número cuánto se alejan varias frecuencias observadas de las esperadas. Para cada categoría se calcula la diferencia entre lo observado y lo esperado, se eleva al cuadrado, se divide entre lo esperado y se suma todo. Si el resultado es grande, las frecuencias se separan demasiado de lo previsto.

Con un dado de seis caras tirado 600 veces, y conteos observados 88, 109, 107, 94, 105 y 97, el estadístico vale 3,44. Con cinco grados de libertad, el valor crítico al nivel 0,05 es 11,07, así que no hay motivo de sospecha. La clase enseña qué son los grados de libertad y cómo leer el valor p. Cuesta recordar que chi cuadrado solo mira conteos y no el orden. Conecta con Frecuencias y con Test chi cuadrado y tamaño esperado.

### B93-C09 — Pruebas múltiples

Si haces una prueba con nivel 0,05 a un generador perfecto, tienes un cinco por ciento de probabilidad de una falsa alarma. Si haces diez pruebas independientes, la probabilidad de al menos una falsa alarma sube a cerca del 40 por ciento. Esa es la idea central de la clase: **cuantas más preguntas haces, más probable es que alguna salga rara por puro azar.**

La clase presenta las dos grandes respuestas. Una es controlar la probabilidad de cualquier error, con la corrección de Bonferroni. La otra es controlar la proporción esperada de falsos descubrimientos entre lo que se declara hallazgo. Lo difícil es resistir la tentación de mirar solo la prueba que «salió mal» y olvidar las demás. Conecta con Pruebas múltiples y FDR y con Suites estadísticas y límites.

### B93-C11 — Entropía

La **entropía** mide cuánta incertidumbre hay en una fuente. Se expresa en bits. Una moneda justa tiene un bit de entropía por lanzamiento. Una moneda que cae cara el 90 por ciento de las veces tiene unos 0,47 bits, porque casi siempre sabemos qué va a salir.

La clase retoma la entropía de Shannon, ya vista en el bloque de información, y la lleva al terreno de la auditoría: ¿cuánta incertidumbre real aporta esta fuente por cada símbolo que entrega? La idea central es que la entropía es una propiedad de la fuente y no de una secuencia concreta. Eso cuesta, porque una secuencia aislada no «tiene» entropía. Conecta con Estimación de entropía mínima y con Fuentes físicas y pruebas de salud.

### B93-C13 — Reproducibilidad

Una auditoría que nadie puede repetir vale muy poco. La pregunta de esta clase es cómo dejar todo anotado para que otra persona obtenga exactamente los mismos números. La idea central es que los generadores de ordenador son determinísticos: dada la misma semilla, producen la misma secuencia. Con semilla 2024, el generador estándar de Python entrega los dados 4, 2, 6, 5, 3 al arrancar, y los entrega siempre.

Eso es una virtud para el laboratorio, porque permite repetir experimentos, y un peligro para la seguridad, porque una semilla conocida revela todo. La clase enseña a registrar semilla, versión, parámetros y orden de las pruebas. Cuesta distinguir reproducibilidad de predictibilidad. Conecta con Reproducibilidad y semillas y con RNG frente a CSPRNG.

### B93-C15 — RNG frente a CSPRNG

Un **RNG** común, llamado a veces generador pseudoaleatorio, está pensado para simulaciones: es rápido y reparte bien los valores. Un **CSPRNG**, generador pseudoaleatorio criptográficamente seguro, está pensado además para resistir a un adversario que conoce el algoritmo y ve parte de la salida. La pregunta es qué exigimos en cada caso.

La idea central es que para una simulación basta con buena estadística, pero para proteger una clave hace falta además que sea imposible, en la práctica, deducir el estado interno. Un generador pequeño con módulo 64, por ejemplo, repite todo su ciclo cada 64 valores: pasa pruebas simples y es inútil para seguridad. Cuesta separar «parece aleatorio» de «es impredecible». Conecta con Diferencia entre aprobar pruebas y ser impredecible y con el bloque de criptografía.

### B93-C17 — Certificación

Certificar significa que un tercero independiente verifica que un producto cumple una norma. La pregunta de la clase es qué dice y qué no dice un certificado sobre un generador de números aleatorios. La idea central es que una certificación acredita un **alcance concreto**: cierta versión, cierta configuración y ciertos requisitos, evaluados en cierta fecha.

No garantiza que el producto sea seguro en cualquier uso, ni que siga siéndolo tras una actualización. La clase enseña a leer el alcance de un certificado y a preguntarse qué quedó fuera. Lo difícil es resistir la tentación de tratar un sello como una garantía total. Los detalles de cada esquema de certificación dependen de la jurisdicción y de la fecha, y deben verificarse en la fuente oficial. Conecta con NIST SP 800-90 y alcance y con el Informe de auditoría.

### B93-C19 — Límites de inferencia

La pregunta es qué se puede concluir y qué no a partir de una muestra finita. La idea central es que una muestra pequeña no permite detectar defectos pequeños, y que ninguna cantidad de datos permite demostrar que una secuencia es «verdaderamente aleatoria». Solo se puede decir que no se detectaron desviaciones de cierto tamaño con cierta potencia.

La clase junta varios límites: el tamaño de la muestra, el número de pruebas, la elección previa de las pruebas y el hecho de que el defecto real puede estar donde nadie miró. Cuesta aceptar la frase «no encontré nada» como resultado legítimo y a la vez acotado. Conecta con Potencia ante sesgos conocidos y con Informe de auditoría con incertidumbre.

### B93-C21 — Uniformidad frente a independencia

Dos propiedades distintas se confunden a menudo. **Uniformidad** significa que todos los valores posibles aparecen con la misma frecuencia. **Independencia** significa que lo que salió antes no cambia las probabilidades de lo que sale después. Una secuencia puede tener una sin la otra.

Ejemplo: la lista 0, 1, 2, 3, …, 9 repetida una y otra vez es perfectamente uniforme, pero cada valor está totalmente determinado por el anterior. Al revés, una secuencia independiente puede ser no uniforme, como una moneda cargada. La clase enseña qué pruebas miran cada propiedad. Lo difícil es recordar que aprobar una no dice nada de la otra. Conecta con Frecuencias, Rachas y Autocorrelación.

### B93-C22 — Hipótesis nula de secuencias

Toda prueba necesita una hipótesis nula. En auditoría de azar, la hipótesis nula suele ser que los símbolos son independientes y están repartidos de forma uniforme. La pregunta es cómo escribirla con precisión, porque de ella depende el cálculo de cada valor p.

La clase explica por qué la nula es un modelo ideal y no una afirmación sobre la realidad: un generador de ordenador nunca es exactamente aleatorio, porque es determinístico. Entonces, ¿qué contrastamos? Contrastamos si su salida se parece, en las propiedades examinadas, a la que daría la fuente ideal. Cuesta recordar que rechazar la nula no dice qué defecto concreto existe. Conecta con todas las pruebas del bloque y con el bloque de inferencia frecuentista.

### B93-C23 — Pruebas de frecuencia

Esta clase desarrolla la prueba de frecuencia con rigor. Se suman los bits convirtiendo los ceros en menos uno y los unos en más uno. Si la fuente es ideal, la suma tiene media cero y desviación típica igual a la raíz de $n$. Se divide el valor absoluto de la suma entre esa raíz y se obtiene un número comparable con la distribución normal.

Con diez mil bits y 5.100 unos, la suma es 200, el estadístico vale 2,0 y el valor p es 0,0455. Con 5.025 unos, el estadístico es 0,5 y el valor p, 0,617. La clase discute qué tamaño de muestra se necesita y por qué esta prueba no ve nada de lo que ocurre en el orden. Conecta con Frecuencias y con Pruebas de bloques.

### B93-C24 — Pruebas de rachas

La clase formaliza la prueba de rachas. Se cuenta el número total de rachas y se compara con su valor esperado, que depende de cuántos unos y ceros hay. La fórmula de la media usa $n_1$, el número de unos, y $n_0$, el de ceros: $\mu = 2 n_1 n_0 / n + 1$.

Con $n=100$, $n_1=42$ y $n_0=58$, la media es 49,72. Si se observan 52 rachas, la diferencia es pequeña frente a la dispersión y no hay motivo de alarma. La clase revisa también la variante que mide la racha más larga. Lo que cuesta es comprender que esta prueba tiene sentido solo si antes se comprobó que las frecuencias son razonables. Conecta con Rachas y con Hipótesis nula de secuencias.

### B93-C25 — Autocorrelación y espectro

El **espectro** descompone una serie en ritmos de distinta frecuencia, igual que un prisma descompone la luz. Un generador con un patrón periódico escondido muestra un pico fuerte en el espectro, aunque sus frecuencias de unos y ceros sean perfectas. La pregunta de la clase es si hay periodicidades que la autocorrelación de un solo retardo no ve.

La idea central es que autocorrelación y espectro cuentan la misma historia desde dos puntos de vista: una en el tiempo y otra en las frecuencias. Cuesta porque exige pensar en ondas. La clase se queda en lo conceptual y en la lectura de un gráfico, sin entrar en demostraciones largas. Conecta con Autocorrelación y con Muestras sintéticas con defectos.

### B93-C26 — Pruebas de bloques

En lugar de mirar la secuencia entera, se corta en bloques y se miran las frecuencias dentro de cada bloque. Una secuencia puede tener la mitad de unos en total y, aun así, tener bloques enteros casi sin unos y otros llenos. La pregunta es si el reparto es parejo a escala local.

La idea central es que algunos defectos solo se ven a cierta escala. Con bloques de cien bits, cada bloque debería tener unos cincuenta unos, con una dispersión de cinco. Si muchos bloques se alejan, la secuencia tiene «rachas de comportamiento». Cuesta elegir el tamaño del bloque, porque no hay uno universal. Conecta con Pruebas de frecuencia y con Chi cuadrado.

### B93-C27 — Test chi cuadrado y tamaño esperado

La prueba chi cuadrado funciona bien solo si cada categoría tiene un conteo esperado suficiente. Una regla práctica muy usada es que cada conteo esperado sea al menos cinco. Con diez dígitos y mil datos, cada categoría espera cien, y no hay problema. Con 256 valores posibles de un byte y solo mil datos, cada categoría espera unos 3,9: la aproximación no es fiable.

La clase explica por qué la regla existe, cómo agrupar categorías y cuántos datos hacen falta para que la prueba tenga sentido. Para 256 categorías, la regla pide al menos 1.280 datos. Cuesta aceptar que una prueba correcta en teoría puede ser engañosa en la práctica. Conecta con Chi cuadrado y con Límites de inferencia.

### B93-C28 — Pruebas múltiples y FDR

La clase profundiza en cómo corregir la multiplicidad. Con diez valores p, la corrección de Bonferroni usa el umbral 0,05 dividido entre diez, es decir 0,005. El método de Holm es algo más potente y mantiene la misma garantía. El procedimiento de Benjamini y Hochberg controla la **tasa de falsos descubrimientos**, llamada FDR por sus siglas en inglés.

Con los diez valores p del ejemplo guiado, Bonferroni declara un hallazgo y Benjamini-Hochberg declara cuatro. Ninguno es «el correcto»: responden preguntas distintas. Cuesta elegir antes de mirar los datos. Conecta con Pruebas múltiples y con Informe de auditoría con incertidumbre.

### B93-C29 — Potencia ante sesgos conocidos

La estrategia consiste en fabricar a propósito un generador con un defecto conocido y medir con qué frecuencia lo detecta la prueba. Si el sesgo es de un uno por ciento en la frecuencia de unos, la prueba de frecuencia con diez mil bits lo detecta alrededor de la mitad de las veces. Con mil bits, menos de una de cada diez. Con cien mil, casi siempre.

La idea central es que la potencia convierte el «no encontré nada» en una afirmación útil: «habría encontrado defectos de este tamaño». Cuesta porque requiere simular. Conecta con Muestras sintéticas con defectos y con Límites de inferencia.

### B93-C30 — Estimación de entropía mínima

La **entropía mínima** mide la incertidumbre del peor caso: se calcula con la probabilidad del símbolo más probable, como menos el logaritmo en base dos de esa probabilidad. Es la medida relevante cuando un adversario puede intentar adivinar el valor más probable.

Con cuatro símbolos de probabilidades 0,4, 0,3, 0,2 y 0,1, la entropía de Shannon es 1,846 bits y la mínima es 1,322. Con una moneda con probabilidad 0,6 de cara, son 0,971 y 0,737. La clase explica cómo estimar la probabilidad máxima a partir de datos y por qué hay que ser conservador. Cuesta aceptar que estimar entropía es más difícil que estimar una media. Conecta con Entropía y con Fuentes físicas.

### B93-C31 — Fuentes físicas y pruebas de salud

Una fuente física de aleatoriedad aprovecha un fenómeno del mundo real, como el ruido eléctrico, para producir símbolos. La pregunta es cómo saber que sigue funcionando bien con el tiempo. Los componentes se desgastan, se averían o se ven afectados por el entorno.

Las **pruebas de salud** son comprobaciones sencillas y continuas que vigilan la fuente mientras opera, por ejemplo detectando si se queda «pegada» en un valor o si su frecuencia se desvía. La clase estudia su lógica general, sin entrar en diseños de hardware. Cuesta distinguir prueba de salud, que vigila, de prueba de aleatoriedad, que evalúa. Conecta con Estimación de entropía mínima y con NIST SP 800-90.

### B93-C32 — NIST SP 800-90 y alcance

La serie de publicaciones NIST SP 800-90 trata de la generación de bits aleatorios para uso criptográfico. En términos generales, una parte cubre los generadores deterministas, otra las fuentes de entropía y otra la forma de combinarlos. La clase es una lectura guiada: qué problema resuelve cada parte, qué vocabulario introduce y cuál es su alcance.

La idea central es que estas publicaciones definen **requisitos de diseño y evaluación**, no pruebas estadísticas mágicas. Cuesta leerlas sin perderse en la terminología. Los detalles concretos de versión y contenido deben consultarse en la fuente oficial, porque no se reproducen aquí. Conecta con Certificación y con Fuentes físicas y pruebas de salud.

### B93-C33 — Suites estadísticas y límites

Una **suite** es un paquete de muchas pruebas que se aplican juntas. Existen suites conocidas, entre ellas la publicada por NIST con quince pruebas y otras de uso académico. La pregunta es qué da y qué no da usarlas.

Dan comodidad y comparabilidad. No dan una prueba de impredecibilidad, y su uso masivo reintroduce el problema de las pruebas múltiples: con quince pruebas al nivel 0,01, la probabilidad de al menos una falsa alarma ronda el 14 por ciento. La clase enseña a leer el resultado agregado con cuidado. Cuesta no tratar «aprobó la suite» como «es seguro». Conecta con Pruebas múltiples y con Diferencia entre aprobar pruebas y ser impredecible.

### B93-C34 — Muestras sintéticas con defectos

Esta clase es el taller de la auditoría. Se fabrican secuencias con defectos conocidos: un dígito que sale más de lo debido, un valor que se repite con cierta probabilidad, un ciclo corto. Luego se pasan las pruebas para ver cuáles detectan qué.

Por ejemplo, en mil dígitos sintéticos donde el siete tiene un peso 1,5 veces mayor, el chi cuadrado salió 27,64 con valor p cercano a 0,001. En otra muestra sin defecto, salió 5,32 con valor p de 0,81. La idea central es que probar las pruebas es parte de auditar. Cuesta resistir el impulso de crear defectos tan obvios que cualquier prueba los vea. Conecta con Potencia y con Reproducibilidad y semillas.

### B93-C35 — Reproducibilidad y semillas

La clase profundiza en cómo se usan las semillas en una auditoría. Para generar datos de práctica conviene fijar una semilla y anotarla. Para evaluar un generador de seguridad, la semilla real nunca debe fijarse ni publicarse. La pregunta es cómo conciliar ambos usos.

La respuesta es separar los entornos: semillas fijas en el laboratorio con datos sintéticos, y procedimientos de siembra seguros fuera de él. La clase discute qué anotar en el informe y qué nunca poner en un repositorio. Cuesta recordar que reproducir un experimento no es lo mismo que predecir un sistema real. Conecta con Reproducibilidad y con RNG frente a CSPRNG.

### B93-C36 — Diferencia entre aprobar pruebas y ser impredecible

Esta es la clase que cierra el argumento filosófico del bloque. Un generador puede aprobar todas las pruebas estadísticas y ser trivialmente predecible para quien conoce su algoritmo y su estado. El generador pequeño de módulo 64 recorre cada valor exactamente una vez por ciclo: su chi cuadrado es perfecto, y su impredecibilidad, nula.

La idea central es que las pruebas estadísticas miden **parecido** con el azar ideal y la seguridad exige **resistencia** frente a un adversario. Son preguntas de naturaleza distinta. Cuesta porque nuestra intuición equipara «se ve aleatorio» con «es seguro». Conecta con RNG frente a CSPRNG y con Certificación.

### B93-C37 — Informe de auditoría con incertidumbre

La clase final reúne todo en un documento. Un buen informe dice qué se auditó, con qué datos, con qué pruebas elegidas de antemano, con qué corrección por pruebas múltiples, qué resultados salieron, qué defectos habrían sido detectables y qué queda sin cubrir.

La idea central es que el informe debe comunicar la incertidumbre, no ocultarla. Una frase honesta es: «No se detectaron desviaciones en 100.000 bits con las pruebas indicadas; sesgos de frecuencia de un uno por ciento habrían sido detectados casi siempre». Cuesta evitar frases absolutas como «el generador es aleatorio». Conecta con todo el bloque, en especial con Límites de inferencia y Potencia.

## Conceptos clave paso a paso

### La hipótesis nula de una secuencia

Empecemos por lo que se contrasta. La hipótesis nula de una auditoría dice que cada símbolo de la secuencia sale de una fuente ideal: los símbolos son independientes entre sí y cada valor posible tiene la probabilidad que le corresponde. Para bits justos, cada bit vale uno con probabilidad un medio y la historia anterior no cambia nada.

Esta hipótesis es un **modelo de referencia**, no una creencia sobre el generador. Sirve para calcular cuánta sorpresa causan los datos. Si la secuencia real se parece mucho a lo que produciría el modelo, no tenemos queja. Si se parece poco, tenemos una señal. La clave pedagógica es que nunca contrastamos «es aleatorio», una idea demasiado vaga, sino una propiedad concreta de la secuencia bajo ese modelo.

### Estadístico, valor p y nivel de significación

Un **estadístico** es un número calculado con los datos que resume una propiedad: la suma de bits, el número de rachas, el chi cuadrado. Bajo la hipótesis nula, ese número tiene una distribución conocida, que nos dice qué valores son comunes y cuáles raros.

El **valor p** es la probabilidad, calculada suponiendo que la nula es cierta, de obtener un resultado tan extremo como el observado o más. Un valor p de 0,0455 significa: si el generador fuera ideal, resultados tan alejados aparecerían alrededor del 4,6 por ciento de las veces. No significa que haya un 4,6 por ciento de probabilidad de que el generador sea bueno. Esa lectura equivocada es de las más comunes, y la repasaremos en los errores frecuentes.

El **nivel de significación**, que escribimos $\alpha$, es el umbral de sorpresa que fijamos de antemano para actuar. Si el valor p queda por debajo de $\alpha$, rechazamos la nula. Con $\alpha = 0{,}01$, una fuente ideal fallará el uno por ciento de las pruebas por puro azar. Eso no es un defecto de la prueba: es el precio de decidir con datos finitos.

### Frecuencia: contar y medir la sorpresa

La prueba más básica cuenta unos. Se transforma cada bit en más uno o menos uno y se suma. Llamemos $S$ a esa suma. Bajo la nula, $S$ tiene media cero y desviación típica $\sqrt{n}$, donde $n$ es el número de bits. El estadístico $z = |S| / \sqrt{n}$ dice cuántas desviaciones típicas se aleja la suma del cero, y el valor p es $\operatorname{erfc}(z/\sqrt{2})$, donde erfc es la función de error complementaria que ofrece la biblioteca estándar.

El valor $z=2$ es una frontera cómoda de recordar: da un valor p de 0,0455. Quien lo ve por primera vez suele sorprenderse de que una desviación de apenas el uno por ciento en la proporción de unos, 5.100 frente a 5.000 en diez mil bits, ya sea «significativa». Se debe a que la desviación típica crece solo como la raíz de $n$, y por tanto con muchos datos los pequeños sesgos se vuelven visibles.

### Rachas: ¿cuánto cambia la secuencia?

Una racha es un tramo ininterrumpido de símbolos iguales. En una secuencia con $n_1$ unos y $n_0$ ceros, el número esperado de rachas es $2 n_1 n_0 / n + 1$. Si hay muchas menos, la secuencia «se pega»: tiende a repetir. Si hay muchas más, «se alterna» demasiado. Ambos casos son un exceso de orden.

Lo importante es la intuición: el azar no es ni muy ordenado ni muy desordenado. Las personas que inventan secuencias «al azar» a mano suelen alternar demasiado, porque creen que repetir es poco aleatorio. En un azar genuino, tiradas de cinco o seis iguales seguidas aparecen con naturalidad en secuencias largas.

### Autocorrelación: ¿ayuda el pasado a adivinar el futuro?

La autocorrelación con retardo $k$ compara cada valor con el que está $k$ posiciones después. Se calcula restando la media, multiplicando parejas y normalizando, de modo que el resultado queda entre menos uno y uno. Un valor cercano a cero indica que conocer un dato no ayuda, linealmente, a predecir el que viene $k$ pasos después.

Para $n$ datos independientes, los coeficientes fluctúan alrededor de cero con una dispersión de aproximadamente $1/\sqrt{n}$. Un umbral habitual es $1{,}96/\sqrt{n}$. Con mil datos son 0,062. Esta aproximación sirve para orientarse, no es una prueba exacta, y la clase correspondiente la trata con esa cautela. La limitación mayor es que la autocorrelación solo detecta relaciones lineales: puedes tener dependencia fuerte y autocorrelación nula.

### Chi cuadrado: muchas frecuencias a la vez

Cuando hay más de dos categorías, el estadístico chi cuadrado, que se escribe $\chi^2$, suma $(O-E)^2/E$ sobre las categorías, donde $O$ es lo observado y $E$ lo esperado. Dividir entre $E$ evita que las categorías grandes dominen la suma. Si hay $k$ categorías, los **grados de libertad** son $k-1$, porque conocido el total, la última frecuencia queda determinada por las demás.

La condición de uso es el **tamaño esperado**: cada $E$ debería ser al menos cinco, según una regla práctica muy extendida. Si no, la distribución del estadístico se aparta de la teórica y los valores p dejan de ser fiables. Hay un detalle delicado: un $\chi^2$ extraordinariamente pequeño también es raro. Una secuencia con frecuencias exactamente iguales a las esperadas no es «perfecta», es sospechosa, como un estudiante cuyas respuestas coinciden demasiado bien con las de la clave.

### Pruebas múltiples: el problema de mirar demasiadas veces

Si aplicas $m$ pruebas independientes al nivel $\alpha$, la probabilidad de que al menos una dé falsa alarma en un generador ideal es $1-(1-\alpha)^m$. Con $\alpha=0{,}05$ y diez pruebas, es del 40 por ciento. Con cien pruebas, es del 99,4 por ciento: casi seguro que alguna saldrá «mal».

Hay dos filosofías de corrección. La primera controla la probabilidad de cometer **cualquier** error, y su método más simple, Bonferroni, exige que cada prueba pase un umbral de $\alpha/m$. La segunda controla la **proporción esperada de falsos descubrimientos** entre los que declaramos hallazgo. Es menos estricta y detecta más. Elegir entre ambas depende de qué cuesta más: una falsa alarma o un defecto sin detectar. Esa decisión se toma antes de mirar los datos.

### Potencia: la capacidad de ver

La **potencia** de una prueba es la probabilidad de rechazar la nula cuando existe un defecto concreto. Depende de tres cosas: el tamaño del defecto, el tamaño de la muestra y el nivel $\alpha$. Es el concepto más infravalorado de toda la auditoría.

Sin potencia, aprobar no significa nada. Una prueba con potencia del diez por ciento deja pasar el noventa por ciento de los defectos que busca. Un informe que dice «aprobó las pruebas» sin decir su potencia es como un detector de humo sin pilas: no suena, pero eso no prueba que no haya fuego.

### Entropía: Shannon frente a mínima

La entropía de Shannon, $H = -\sum p_i \log_2 p_i$, mide la incertidumbre promedio, donde $p_i$ es la probabilidad del símbolo $i$. La **entropía mínima**, $H_{\min} = -\log_2 p_{\max}$, mide la del peor caso, con $p_{\max}$ la probabilidad del símbolo más probable. Siempre se cumple que $H_{\min} \le H$.

Para una moneda con probabilidad 0,6 de cara, $H$ vale 0,971 bits y $H_{\min}$ vale 0,737. La diferencia importa en seguridad: quien intenta adivinar siempre apuesta por lo más probable, de modo que la entropía mínima es la que mide su dificultad. Por eso las normas de evaluación de fuentes de entropía usan estimadores de entropía mínima.

### Reproducibilidad frente a impredecibilidad

Reproducible significa que otra persona, con los mismos datos y el mismo método, obtiene el mismo resultado. Impredecible significa que nadie sin la clave puede anticipar el siguiente valor. Un generador determinista de ordenador es reproducible por construcción: misma semilla, misma secuencia. Esa propiedad es una bendición para los experimentos y una condena para la seguridad si la semilla se conoce.

Distinguir ambas ideas evita un error clásico: creer que, porque un experimento es reproducible, el generador es «malo», o que, porque un generador es seguro, los experimentos con él no se pueden repetir. Son planos distintos. En el laboratorio de datos sintéticos fijamos la semilla y la anotamos. En un sistema real de seguridad, la semilla jamás se fija ni se publica.

### Aprobar pruebas no es ser impredecible

Pensemos en un generador diminuto que recorre los números del 0 al 63 en un orden fijo y luego vuelve a empezar. En un ciclo completo, cada valor aparece una vez: la frecuencia es perfecta. Pero quien vea dos valores consecutivos ya puede escribir todo lo que viene. Pasa la prueba de frecuencia, y fracasa en lo único que importa para la seguridad.

Las pruebas estadísticas son un **filtro negativo**: pueden descartar generadores malos, pero no pueden certificar generadores buenos. La impredecibilidad se argumenta con el diseño del algoritmo, con el análisis criptográfico y con la evaluación de la fuente de entropía, no con una tabla de valores p.

## Ejemplos guiados

Todos los números siguientes se calcularon con Python y la biblioteca estándar. Los datos son sintéticos.

### Ejemplo 1: la prueba de frecuencia con diez mil bits

Un generador entregó 10.000 bits, de los cuales 5.100 fueron unos. La hipótesis nula es que cada bit vale uno con probabilidad un medio e independientemente.

Paso 1: convertir en más y menos uno. Hay 5.100 unos (cada uno suma +1) y 4.900 ceros (cada uno suma −1). La suma es $S = 5100 - 4900 = 200$.

Paso 2: calcular el estadístico. La desviación típica bajo la nula es $\sqrt{10000}=100$, así que $z = 200/100 = 2{,}0$.

Paso 3: el valor p. Es $\operatorname{erfc}(2/\sqrt{2}) = 0{,}0455$. Al nivel 0,05 se rechazaría la nula, pero al nivel 0,01 no. El resultado es «dudoso», no «concluyente». Si otro generador hubiera dado 5.025 unos, $S=50$, $z=0{,}5$ y el valor p habría sido 0,617: nada que comentar.

```python
import math
n, unos = 10000, 5100
S = 2 * unos - n
z = abs(S) / math.sqrt(n)
print(S, z, math.erfc(z / math.sqrt(2)))   # 200 2.0 0.0455...
```

Lectura honesta: un valor p de 0,0455 en una sola prueba es una invitación a mirar con más datos, no un veredicto. Con otros cien mil bits del mismo generador, la duda se resolvería en un sentido o en otro.

### Ejemplo 2: contar rachas en cien bits

Se tiene una secuencia de 100 bits con 42 unos y 58 ceros. Se cuentan 52 rachas.

Paso 1: la media esperada de rachas. $\mu = 2 \cdot 42 \cdot 58 / 100 + 1 = 48{,}72 + 1 = 49{,}72$.

Paso 2: la varianza. Con la fórmula $(\mu-1)(\mu-2)/(n-1)$ sale 23,484, y la desviación típica, unas 4,85.

Paso 3: el estadístico. $z = (52 - 49{,}72)/4{,}85 = 0{,}47$, con un valor p de 0,638. Las 52 rachas son totalmente compatibles con la nula.

```python
import math
n, n1 = 100, 42
n0 = n - n1
mu = 2 * n1 * n0 / n + 1
var = (mu - 1) * (mu - 2) / (n - 1)
z = (52 - mu) / math.sqrt(var)
print(mu, var, z, math.erfc(abs(z) / math.sqrt(2)))  # 49.72 23.48 0.47 0.638
```

Para entender qué detecta esta prueba, imagina la secuencia 0101…01 de cien bits. Tiene 50 unos, 50 ceros y 100 rachas: la frecuencia es perfecta, el número de rachas es el máximo posible. Aquí la prueba de frecuencia no ve nada y la de rachas lo ve todo.

### Ejemplo 3: chi cuadrado con un dado y con dígitos defectuosos

Primero, un dado tirado 600 veces. Esperamos 100 de cada cara. Se observan 88, 109, 107, 94, 105 y 97.

El estadístico suma $(O-E)^2/E$ para cada cara: 1,44 + 0,81 + 0,49 + 0,36 + 0,25 + 0,09. El total es 3,44, con 5 grados de libertad y un valor p de 0,632. El valor crítico al nivel 0,05 es 11,07; estamos muy por debajo.

Segundo, mil dígitos sintéticos con semilla 11. En la muestra sin defecto, los conteos van de 88 a 112 y el chi cuadrado es 5,32, con 9 grados de libertad, valor p de 0,806 y valor crítico de 16,92. En una segunda muestra, con el siete con peso 1,5 frente a 1 de los demás, el siete aparece 146 veces en lugar de unas 100 y el chi cuadrado sube a 27,64, con valor p de 0,0011. El defecto, un siete con probabilidad cercana al 14 por ciento en lugar del 10, queda a la vista.

```python
import random
from collections import Counter
r = random.Random(11)
w = [1] * 10; w[7] = 1.5
d = r.choices(range(10), weights=w, k=1000)
c = Counter(d)
chi = sum((c[k] - 100) ** 2 / 100 for k in range(10))
print(c[7], chi)   # 146 27.64
```

Observa lo que aprendimos: con solo mil datos, un defecto marcado se detecta bien. Un defecto más suave, por ejemplo un peso de 1,05, probablemente pasaría inadvertido. La potencia vuelve a asomar.

### Ejemplo 4: diez pruebas, un hallazgo o cuatro

Una auditoría aplica diez pruebas y obtiene estos valores p, ordenados: 0,001; 0,006; 0,009; 0,012; 0,035; 0,045; 0,21; 0,38; 0,57; 0,86.

Primero, sin corrección. Con $\alpha=0{,}05$, seis valores p quedan por debajo: parece que seis pruebas fallan. Pero con diez pruebas independientes sobre un generador ideal, la probabilidad de al menos una falsa alarma es $1-0{,}95^{10}=0{,}401$, y se esperaría medio fallo por azar.

Segundo, Bonferroni. El umbral es $0{,}05/10=0{,}005$. Solo 0,001 lo cumple: un hallazgo. Con Holm el resultado es el mismo: el segundo valor, 0,006, no supera su umbral de $0{,}05/9=0{,}00556$.

Tercero, Benjamini-Hochberg. Se compara el valor p en la posición $i$ con $0{,}05\,i/10$. Los umbrales son 0,005; 0,010; 0,015; 0,020; 0,025; 0,030… El cuarto valor, 0,012, es menor o igual que 0,020: cumple. El quinto, 0,035, no supera 0,025. La mayor posición que cumple es la cuarta, y se declaran **cuatro** hallazgos.

```python
p = [0.001, 0.006, 0.009, 0.012, 0.035, 0.045, 0.21, 0.38, 0.57, 0.86]
m = len(p)
print([x for x in p if x <= 0.05 / m])                       # Bonferroni: 1
k = max(i for i, x in enumerate(p, 1) if x <= 0.05 * i / m)  # BH
print(k)                                                     # 4
```

Moraleja: la misma lista de valores p da uno o cuatro hallazgos según la pregunta que se haga. Lo correcto es elegir el criterio antes de ver los datos y declararlo en el informe.

### Ejemplo 5: autocorrelación de una serie limpia y de una defectuosa

Se generan mil números uniformes con semilla 93. La autocorrelación con retardo uno es 0,0065. El umbral aproximado es $1{,}96/\sqrt{1000}=0{,}062$. Muy por debajo: sin señal.

Ahora una serie defectuosa de mil valores donde cada uno repite el anterior con probabilidad 0,3 y, si no, es uniforme nuevo. La autocorrelación con retardo uno sube a 0,305, unas cinco veces el umbral. La interpretación es clara y alineada con el diseño: la probabilidad de copia introduce dependencia, y el coeficiente la ve.

```python
import random
def ac(x, k):
    m = sum(x) / len(x)
    num = sum((x[i] - m) * (x[i + k] - m) for i in range(len(x) - k))
    den = sum((v - m) ** 2 for v in x)
    return num / den
random.seed(93)
x = [random.random() for _ in range(1000)]
print(ac(x, 1))   # 0.0065...
```

El valor exacto de la serie defectuosa depende de la semilla usada para fabricarla, que fue 7. Por eso, cuando reproduzcas el experimento, guarda siempre las semillas: esa es la lección de la clase de reproducibilidad.

### Ejemplo 6: la potencia de la prueba de frecuencia

Un generador defectuoso entrega unos con probabilidad 0,51. La suma $S$ de bits en más y menos uno tiene entonces media $n(2\cdot0{,}51-1)=0{,}02\,n$ y desviación típica $\sqrt{n(1-0{,}02^2)}$. La prueba al nivel 0,05 rechaza si $|S|>1{,}96\sqrt{n}$.

Con $n=1000$, la media es 20 y el umbral es 62, así que se rechaza solo cuando $S$ se aleja mucho de su media: potencia de 0,097. Con $n=10000$, media 200 y umbral 196: potencia de 0,516. Con $n=100000$, media 2000 y umbral 620: potencia prácticamente 1. Es exactamente lo que muestra la segunda figura del bloque.

```python
import math
def norm_sf(z): return 0.5 * math.erfc(z / math.sqrt(2))
def potencia(n, sesgo=0.02):
    umbral = 1.96 * math.sqrt(n)
    media, sd = n * sesgo, math.sqrt(n * (1 - sesgo ** 2))
    return norm_sf((umbral - media) / sd) + norm_sf((umbral + media) / sd)
print([round(potencia(n), 3) for n in (1000, 10000, 100000)])  # [0.097, 0.516, 1.0]
```

Esto cambia la manera de redactar el resultado. Con mil bits y sin rechazo, la conclusión honesta es: «no puedo descartar un sesgo del uno por ciento; mi prueba lo detectaría solo una vez de cada diez». Con cien mil bits, en cambio, el mismo sesgo se habría visto casi siempre.

### Ejemplo 7: entropía de Shannon y entropía mínima

Una fuente produce cuatro símbolos con probabilidades 0,4, 0,3, 0,2 y 0,1.

La de Shannon es $-(0{,}4\log_2 0{,}4+0{,}3\log_2 0{,}3+0{,}2\log_2 0{,}2+0{,}1\log_2 0{,}1)=1{,}846$ bits. Una fuente ideal de cuatro símbolos daría 2 bits. La mínima es $-\log_2 0{,}4=1{,}322$ bits. Hay unos 0,68 bits de diferencia que Shannon «regala» a la fuente y que un adversario que siempre apuesta por el símbolo más probable no tiene en cuenta.

```python
import math
pr = [0.4, 0.3, 0.2, 0.1]
H = -sum(x * math.log2(x) for x in pr)
Hmin = -math.log2(max(pr))
print(round(H, 3), round(Hmin, 3))   # 1.846 1.322
```

Con una moneda de probabilidad 0,6, los valores son 0,971 y 0,737; con 0,9, son 0,469 y 0,152. Cuanto más desigual es la fuente, más se separan las dos medidas. Para sacar claves, la entropía mínima es la cifra prudente.

### Ejemplo 8: un generador diminuto que aprueba y no sirve

Sea el generador $x \to (5x+3) \bmod 64$ con semilla 1. Produce 8, 43, 26, 5, 28, 15, 14, 9, 48, 51, 2, 13… y tras 64 pasos vuelve a empezar. Dentro de un ciclo, los 64 valores aparecen exactamente una vez.

Si agrupamos en 8 intervalos de ocho valores, cada uno tiene exactamente 8 apariciones, y el chi cuadrado es 0. Es perfecto, y precisamente por eso es raro: ni el azar genuino ni un buen generador producen conteos tan clavados. Una auditoría atenta distingue el extremo inferior del extremo superior de la distribución del estadístico. Más importante todavía: el generador se puede reconstruir con unos pocos valores consecutivos. Pasa la frecuencia y fracasa como fuente de claves.

```python
s, out = 1, []
for _ in range(64):
    s = (5 * s + 3) % 64
    out.append(s)
print(out[:12], len(set(out)))   # [8, 43, 26, 5, 28, 15, 14, 9, 48, 51, 2, 13] 64
```

Este ejemplo es inofensivo y didáctico: es un generador de juguete propio, con parámetros públicos. No enseña a atacar nada; enseña que el vocabulario estadístico no basta para hablar de seguridad.

## Errores frecuentes y malentendidos

**«Si pasa todas las pruebas, es aleatorio.»** Falso. Las pruebas pueden descartar, no confirmar. Un generador de juguete puede pasar la frecuencia y ser totalmente predecible. Lo correcto es decir: «no se detectaron desviaciones de cierto tamaño en cierta muestra».

**«El valor p es la probabilidad de que el generador sea malo.»** Falso. El valor p se calcula suponiendo que la nula es cierta. Dice qué tan raros son los datos si el generador fuera ideal, y no la probabilidad de que lo sea.

**«Un valor p de 0,06 pasa y uno de 0,04 falla.»** El umbral es una convención. Un 0,04 y un 0,06 aportan casi la misma información. Tratar la frontera como un precipicio es cómodo y engañoso. Mejor es describir el valor p y decidir con criterios fijados antes.

**«Hice diez pruebas y una falló, así que hay un defecto.»** Con diez pruebas al nivel 0,05 es normal que una falle en un generador ideal, porque la probabilidad de al menos una falsa alarma ronda el 40 por ciento. Hay que corregir por multiplicidad y repetir con datos nuevos.

**«Repetir la prueba hasta que salga bien.»** Es una trampa. Si se repite sin límite, cualquier generador acaba aprobando alguna vez. Hay que decidir antes cuántas veces se repite y declararlas todas.

**«Una frecuencia perfecta es buena señal.»** No necesariamente. Una frecuencia exactamente igual a la esperada, o un chi cuadrado casi cero, es tan sospechoso como uno enorme. El azar fluctúa.

**«Mi muestra es suficientemente grande.»** Depende del defecto que busques. Para un sesgo del uno por ciento, mil bits son claramente pocos. «Grande» no es una propiedad absoluta, solo se define frente a un efecto que se quiere detectar.

**«Reproducible quiere decir malo.»** Un generador determinista con semilla fija es reproducible, y eso es una ventaja para los experimentos. Lo grave sería usar una semilla pública en un sistema de seguridad.

**«Una suite famosa vale más que pensar.»** Una suite es una herramienta, no una garantía. Aplica muchas pruebas, con lo que reaparece el problema de la multiplicidad, y no mide impredecibilidad.

**«La entropía de una secuencia concreta.»** La entropía describe la fuente y no una secuencia aislada. Para estimarla hacen falta muchas muestras y supuestos sobre el modelo, que hay que declarar.

**«Una certificación es una garantía universal.»** Una certificación cubre un alcance concreto de producto, versión y condiciones. Fuera de ese alcance no dice nada. Y lo que dice cada esquema debe verificarse en su fuente oficial.

**«La inteligencia artificial puede predecir un sorteo.»** Un sorteo genuinamente aleatorio no es predecible con ninguna técnica, ni con aprendizaje automático ni con computación cuántica. Cuando un modelo «acierta», lo normal es que el generador tuviera un defecto o que se haya analizado mal la evaluación.

## Glosario bilingüe

- **Auditoría de aleatoriedad / randomness audit**: examen estadístico y técnico de una fuente que dice ser aleatoria, con informe de lo hallado y de sus límites.
- **Hipótesis nula / null hypothesis**: modelo de referencia que se contrasta; aquí, una fuente ideal con símbolos independientes y de probabilidades conocidas.
- **Valor p / p-value**: probabilidad, bajo la nula, de un resultado tan extremo como el observado o más.
- **Nivel de significación / significance level**: umbral de sorpresa fijado de antemano para rechazar la nula.
- **Falso positivo y falso negativo / false positive and false negative**: rechazar la nula siendo cierta, o no rechazarla siendo falsa.
- **Potencia / power**: probabilidad de rechazar la nula cuando existe un defecto concreto.
- **Prueba de frecuencia / frequency test**: contraste de que la proporción de unos es la esperada.
- **Racha / run**: tramo ininterrumpido de símbolos iguales.
- **Autocorrelación / autocorrelation**: relación lineal de una serie consigo misma desplazada un retardo.
- **Retardo / lag**: número de posiciones de desplazamiento.
- **Espectro / spectrum**: descomposición de una serie en componentes de distinta frecuencia.
- **Chi cuadrado / chi-squared**: estadístico que suma las discrepancias cuadráticas relativas entre lo observado y lo esperado.
- **Grados de libertad / degrees of freedom**: número de frecuencias libres tras imponer el total.
- **Pruebas múltiples / multiple testing**: aplicar muchas pruebas a la vez, lo que infla las falsas alarmas.
- **Bonferroni y Holm / Bonferroni and Holm**: correcciones que controlan la probabilidad de cometer algún error.
- **Tasa de falsos descubrimientos (FDR) / false discovery rate**: proporción esperada de falsos hallazgos entre los declarados.
- **Entropía de Shannon / Shannon entropy**: incertidumbre promedio de una fuente, en bits.
- **Entropía mínima / min-entropy**: incertidumbre del peor caso, basada en el símbolo más probable.
- **Semilla / seed**: valor inicial que fija la secuencia de un generador determinista.
- **Generador pseudoaleatorio / pseudorandom number generator (PRNG, RNG)**: algoritmo determinista que produce secuencias de aspecto aleatorio.
- **Generador criptográficamente seguro / cryptographically secure PRNG (CSPRNG)**: generador diseñado para resistir a un adversario.
- **Fuente de entropía / entropy source**: componente, a menudo físico, que aporta incertidumbre real.
- **Prueba de salud / health test**: comprobación continua de que una fuente sigue funcionando.
- **Suite de pruebas / test suite**: conjunto de pruebas que se aplican juntas.
- **Certificación / certification**: verificación por un tercero de que un producto cumple una norma en cierto alcance.
- **Muestra sintética / synthetic sample**: datos fabricados por nosotros con propiedades conocidas.
- **Reproducibilidad / reproducibility**: capacidad de que otra persona obtenga los mismos resultados con los mismos datos y método.
- **Impredecibilidad / unpredictability**: imposibilidad práctica de anticipar el siguiente valor sin conocer el secreto.

## Al terminar podrás

- Enunciar con palabras la hipótesis nula de una secuencia antes de calcular nada.
- Aplicar a mano, y comprobar con Python, las pruebas de frecuencia, de rachas y de chi cuadrado, y leer sus valores p sin caer en las lecturas equivocadas más comunes.
- Calcular e interpretar una autocorrelación con su umbral aproximado y explicar su límite.
- Explicar por qué muchas pruebas inflan las falsas alarmas y elegir entre Bonferroni, Holm y Benjamini-Hochberg justificando el criterio.
- Estimar la potencia de una prueba ante un sesgo conocido y decidir cuántos datos hacen falta.
- Distinguir entropía de Shannon y entropía mínima y calcular ambas en un ejemplo sencillo.
- Distinguir un generador de simulación de uno criptográfico y decir qué exige cada uno.
- Explicar por qué aprobar pruebas estadísticas no equivale a ser impredecible.
- Leer el alcance de una certificación y los objetivos de las publicaciones NIST SP 800-90 sin sobreinterpretarlos.
- Redactar un informe de auditoría que declare datos, pruebas, correcciones, potencia y límites, sin frases absolutas.

## El hilo entre las clases

El bloque se puede leer como una única historia en cinco actos. En el primero, aprendemos a plantear la pregunta: hay una hipótesis nula, una fuente ideal con la que comparar. En el segundo, afilamos las herramientas: la frecuencia, las rachas, la autocorrelación y el chi cuadrado miran propiedades distintas de la misma secuencia, y cada una ve defectos que las otras no ven.

En el tercer acto aparece la humildad: una sola prueba es poco, muchas pruebas inflan las falsas alarmas, y las correcciones por multiplicidad son la manera de seguir adelante sin engañarnos. En ese mismo acto entra la potencia, que da sentido a la frase «no encontré nada».

El cuarto acto cambia de plano. Pasamos de la estadística a la información y a la seguridad: la entropía, la entropía mínima, las fuentes físicas, las pruebas de salud y los estándares. Aquí la pregunta ya no es «¿se parece al azar?», sino «¿cuánta incertidumbre real hay y quién puede adivinarla?».

El quinto acto reúne todo en el informe. Un informe de auditoría con incertidumbre es la prueba de que se ha entendido el bloque: dice qué se midió, con qué potencia, qué queda fuera y qué se puede afirmar con honestidad. Entre actos, la reproducibilidad y las muestras sintéticas son el taller donde se prueban las pruebas.

Tres hilos conectores atraviesan todas las clases. El primero es la **asimetría**: rechazar informa más que no rechazar. El segundo es el **modelo**: toda prueba compara con un ideal explícito y solo vale en la medida en que ese ideal sea relevante. El tercero es la **declaración previa**: lo que se va a medir, con qué umbral y con qué corrección se decide antes de ver los datos.

## Debates abiertos y límites

Hay varias discusiones legítimas, y conviene conocerlas sin pretender zanjarlas.

**¿Cuántas pruebas son suficientes?** No hay una respuesta única. Más pruebas cubren más tipos de defectos, pero encarecen la corrección por multiplicidad y reducen la potencia de cada una. La elección depende del uso previsto del generador y debe justificarse.

**¿Valores p o intervalos y tamaños de efecto?** Muchos estadísticos prefieren informar cuánto se desvía una secuencia y con qué incertidumbre, en vez de resumirlo en un «pasa o no pasa». En una auditoría, eso se traduce en frases como «el sesgo de frecuencia, si existe, es menor que tal valor con tal confianza».

**¿Qué significa «aleatorio» en un ordenador?** Un programa determinista nunca es aleatorio en sentido estricto. Hablamos de pseudoaleatoriedad, y la definición rigurosa depende de qué adversario se imagina y cuántos recursos tiene. Es un terreno donde la matemática, la complejidad computacional y la ingeniería se mezclan.

**¿Hasta dónde llegan las suites estadísticas?** Son útiles para detectar defectos groseros y comparar generadores, pero no sustituyen al análisis del diseño. Cuál es su papel exacto en la práctica de la evaluación es objeto de debate técnico, y las recomendaciones oficiales cambian con el tiempo.

**¿Qué papel tienen las certificaciones?** Aportan confianza organizada, pero tienen alcance limitado y fecha. Cómo se comparan esquemas de distintas jurisdicciones es una pregunta que debe resolverse con las fuentes oficiales vigentes y que este bloque no responde.

**Límites de este bloque.** No se enseñan técnicas para atacar o predecir generadores ajenos. No se trata de sorteos reales. No se afirma que ninguna prueba garantice seguridad. Los datos son sintéticos. Y las afirmaciones sobre estándares se limitan a su propósito general; los números de versión, requisitos precisos y fechas deben consultarse en la fuente oficial. El estado del temario es «revisado», y la redacción de las clases está pendiente.

## Cómo estudiar el bloque

**Antes de cada clase**, escribe en una frase la pregunta que crees que responde y, si es una prueba, la hipótesis nula con palabras. Esta costumbre de cinco minutos evita el error más habitual: calcular sin saber qué se contrasta.

**Durante la clase**, calcula siempre dos veces: a mano con números pequeños y con Python con números grandes. Lo primero te da intuición; lo segundo, confianza. Cuando salga un valor p, escríbelo junto a una frase que lo traduzca: «si el generador fuera ideal, esto pasaría una de cada tantas veces».

**Después de cada clase**, inventa un defecto. Fabrica una secuencia sintética con una semilla anotada y un defecto que conozcas, y mira qué prueba lo detecta. Cambia el tamaño de la muestra y observa cuándo deja de verse. Así se interioriza la potencia.

**Cada semana**, haz un mini informe de un párrafo: qué probaste, con cuántos datos, con qué corrección y qué no pudiste concluir. Escribir las limitaciones es un músculo que se entrena.

**Repasa con espaciado.** La asimetría entre rechazar y no rechazar, la multiplicidad y la distinción entre estadística y seguridad son las tres ideas que más se olvidan. Dedícales una pregunta en cada repaso.

**Trabaja en pareja si puedes.** Una persona fabrica una muestra con o sin defecto y anota el secreto; la otra audita y escribe el informe. Luego se compara. La idea es parecerse a una auditoría real: quien examina no sabe la respuesta.

**Ritmo sugerido.** Con veintisiete clases, un ritmo cómodo es de dos o tres por semana. Las diez del núcleo conceptual forman una primera vuelta completa. Las diecisiete de profundización conviene abordarlas en bloques de cuatro o cinco, cerrando cada bloque con una auditoría sintética completa.

**Autoevaluación.** Resuelve las preguntas de [la autoevaluación del bloque](AUTOEVALUACION.md) por tu cuenta antes de leer las respuestas.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando seas capaz de lo siguiente sin mirar apuntes:

1. Dada una secuencia sintética de bits y una semilla, enunciar la hipótesis nula, aplicar frecuencia, rachas y autocorrelación, y escribir los valores p con su interpretación correcta.
2. Explicar con tus palabras por qué aprobar no es probar, y dar un ejemplo de un generador que aprueba una prueba y es inútil como fuente de claves.
3. Dada una lista de valores p, aplicar Bonferroni, Holm y Benjamini-Hochberg, y explicar por qué difieren.
4. Calcular la potencia aproximada de la prueba de frecuencia ante un sesgo dado y decidir qué tamaño de muestra se necesita.
5. Calcular la entropía de Shannon y la mínima de una fuente pequeña y justificar cuál usarías en cada caso.
6. Redactar un informe de auditoría de una página con datos, pruebas, correcciones, potencia y límites.
7. Haber resuelto, al menos con un 80 por ciento de aciertos, la [autoevaluación del bloque](AUTOEVALUACION.md).

Este criterio es un aviso para ti, no una certificación. Nada de este bloque pasa a «completo» sin revisión humana independiente. Además, recuerda el estado real: las veintisiete clases del bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

## Referencias

- Knuth, D. E., *The Art of Computer Programming*, volumen 2, *Seminumerical Algorithms*: tratamiento clásico de los generadores pseudoaleatorios y de las pruebas estadísticas de secuencias. Consulta en línea no verificada de la edición.
- NIST, publicación especial 800-22, *A Statistical Test Suite for Random and Pseudorandom Number Generators for Cryptographic Applications*: la suite de pruebas estadísticas de NIST. Consulta en línea no verificada de la revisión vigente.
- NIST, serie de publicaciones especiales 800-90 sobre generación de bits aleatorios, en sus partes sobre generadores deterministas, fuentes de entropía y construcción: consulta en línea no verificada de las versiones vigentes.
- L'Ecuyer, P. y Simard, R., «TestU01: A C library for empirical testing of random number generators», *ACM Transactions on Mathematical Software*: biblioteca y artículo de referencia sobre baterías de pruebas. Consulta en línea no verificada.
- Benjamini, Y. y Hochberg, Y., «Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing», *Journal of the Royal Statistical Society, Series B*, 1995: origen del control de la tasa de falsos descubrimientos. Consulta en línea no verificada.
- Shannon, C. E., «A Mathematical Theory of Communication», *Bell System Technical Journal*, 1948: origen de la entropía como medida de información. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos `random`, `math` y `collections`: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B92 Criptografía](../B92/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B94 Integridad y antifraude →](../B94/README.md)**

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
