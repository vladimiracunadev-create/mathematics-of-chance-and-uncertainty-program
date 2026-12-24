<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 84 — IA adversarial y robustez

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

**[← B83 Regresión simbólica](../B83/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B85 Ciencia autónoma supervisada →](../B85/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 84 — IA adversarial y robustez](../../assets/diagramas/bloques/B84.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Un modelo de inteligencia artificial puede acertar casi siempre en el laboratorio y fallar de forma sorprendente en cuanto el mundo se parece un poco menos a sus datos de entrenamiento. Este bloque estudia ese hueco. Se pregunta qué le pasa a un sistema cuando la entrada se ensucia, cuando cambia de lugar la distribución de los datos, cuando alguien intenta engañarlo o cuando simplemente aparece un caso que nadie previó.

La palabra «adversarial» asusta, así que conviene aclararla desde el principio. Un adversario, en este contexto, es cualquier fuerza que empuja al modelo a equivocarse. Puede ser una persona con malas intenciones. Pero también puede ser un sensor que se descalibra, un formato de archivo que cambia, un grupo de usuarios que el equipo olvidó incluir o una instrucción escondida en un texto que el modelo debía solo resumir. Estudiar al adversario es, en el fondo, estudiar los puntos ciegos propios.

El enfoque del bloque es defensivo y experimental. Todo se prueba en un entorno propio, con datos sintéticos que uno mismo fabrica, sobre sistemas que uno mismo construye. No se enseñan recetas para atacar servicios ajenos, ni para evadir controles de terceros, ni para dañar a nadie. Lo que se enseña es a medir la fragilidad, a describirla con números honestos, a poner defensas razonables y a decir con claridad qué riesgo queda después de ellas. Esa última parte, el riesgo residual, es la que casi siempre se omite en los informes apresurados.

Los contenidos se agrupan en cuatro familias. La primera mira los datos: perturbaciones sintéticas, ruido, distribuciones fuera del dominio de entrenamiento, sesgo y pruebas por subgrupos. La segunda mira la confianza del modelo: incertidumbre, abstención y calibración. La tercera mira el entorno donde el modelo trabaja: inyección de instrucciones no confiables, controles de acceso para agentes, validación de salidas y monitoreo. La cuarta mira el proceso humano: evaluación independiente, separación entre entrenamiento y evaluación, divulgación responsable y reporte de riesgos.

Un recordatorio que atraviesa todo el programa: la inteligencia artificial no predice sorteos genuinamente aleatorios. Si un fenómeno es azar puro, ningún modelo, por sofisticado que sea, obtiene ventaja real sobre él. En este bloque la idea aparece de otra forma. Un modelo puede parecer brillante en una prueba mal diseñada y no ser más que suerte o filtración de datos. La robustez es, entre otras cosas, la disciplina de no creerse esos espejismos.

Una advertencia sobre el estado del trabajo. El temario de las veintitrés clases está revisado, pero ninguna de ellas está todavía desarrollada: son fichas por desarrollar. Solo cinco clases de todo el programa, las de B01 (C01, C03, C05, C07 y C09), tienen desarrollo completo. Lo que lees aquí es una guía de estudio que explica qué se aprenderá y cómo se conecta, no una clase terminada ni revisada por una persona ajena al proyecto.

También conviene separar cuatro tipos de afirmación que a menudo se mezclan: la teoría (lo que se demuestra), la simulación (lo que ocurre en un montaje de juguete), el resultado experimental (lo que se mide en condiciones reales y descritas) y la afirmación comercial (lo que alguien promete para vender). Aquí trabajaremos casi siempre en los dos primeros niveles, y lo diremos cada vez. Una cifra de una simulación no es un rendimiento real, y no debe leerse como tal.

## Por qué está en ese lugar de la ruta

B84 tiene dos prerrequisitos de bloque: [B77](../B77/README.md), Evaluación predictiva, y [B91](../B91/README.md), Seguridad informática. Cada uno aporta la mitad de lo que se necesita.

De B77 llega el vocabulario para medir. Allí se estudian el puntaje de Brier, la pérdida logarítmica, la calibración, las curvas ROC, la precisión y la exhaustividad, y los errores absolutos. Sin esas herramientas, hablar de «robustez» se queda en una sensación. Con ellas, la robustez se convierte en una diferencia medible: cuánto cae la exactitud cuando el ruido sube, cuánto se descalibra un modelo cuando cambian los datos, qué tan distinto es el error entre dos grupos.

De B91 llega la mentalidad de seguridad. Allí se estudian los activos, las amenazas, la autorización, el mínimo privilegio, los secretos y las dependencias. Esa mentalidad es la que distingue una prueba de robustez útil de un simple experimento curioso. Pregunta qué se protege, de quién, con qué permisos y qué pasa si el control falla. Cuando en B84 se hable de controles de acceso para agentes, de validar salidas o de divulgar una falla con responsabilidad, se estará aplicando B91 a un tipo particular de sistema.

El bloque va justo antes de [B85](../B85/README.md), Ciencia autónoma supervisada, y justo después de [B83](../B83/README.md), Regresión simbólica. La vecindad no es casual. En B83 se aprende a buscar fórmulas que expliquen datos con ruido, cuidando la complejidad y las restricciones. En B85 se aprende a dejar que un sistema proponga y ejecute experimentos bajo supervisión. Entre ambos, B84 pone el freno de mano: antes de dar autonomía a un sistema, hay que saber cómo falla, cuánto se le puede creer y qué controles necesita.

Hay una razón pedagógica más. La robustez enseña humildad estadística. Quien ha visto cómo una exactitud del ochenta y cuatro por ciento se desploma al sesenta y seis cuando se añade ruido razonable ya no mira un número aislado con la misma ingenuidad. Esa humildad es útil en todo el programa, desde los modelos de probabilidad hasta las decisiones bajo incertidumbre. La justificación oficial del bloque lo resume: la robustez y la seguridad experimental deben estudiar errores y defensas en entornos propios.

## Antes de empezar

Necesitas tres cosas. La primera es saber qué es un clasificador: una regla que recibe un dato y devuelve una etiqueta, por ejemplo «sí» o «no». La segunda es entender qué mide la exactitud: la fracción de casos en que la etiqueta acierta. La tercera es una noción básica de probabilidad: saber que un número entre cero y uno puede expresar cuánta confianza se tiene en algo. Todo lo demás se explica sobre la marcha.

Si vienes de B77, ya conoces la calibración. Recuerda la idea: un modelo está bien calibrado si, de los casos en que dice «noventa por ciento de confianza», acierta alrededor de nueve de cada diez. En este bloque esa idea se vuelve central, porque un modelo que sabe cuándo no sabe es mucho más seguro que uno que se equivoca con aplomo.

Si vienes de B91, ya conoces la idea de superficie de ataque, es decir, el conjunto de puntos por donde un sistema recibe influencia externa. En un modelo de lenguaje con herramientas, esa superficie incluye el texto que el usuario escribe, pero también los documentos que el modelo lee, las páginas que consulta y las respuestas de otras herramientas.

Sobre el código: los fragmentos son cortos y usan solo la biblioteca estándar de Python. Un generador de números pseudoaleatorios con semilla fija permite reproducir cada cifra. Con la semilla 84 y los mismos pasos, tú obtendrás los mismos números que se citan aquí. Esa reproducibilidad no es un adorno: es la primera defensa contra los resultados que nadie puede comprobar.

Sobre las reglas del juego: aquí se trabaja solo con datos sintéticos o públicos autorizados, sin datos personales, sin credenciales y sin conexión a servicios reales. Si más adelante quieres probar algo sobre un sistema que no es tuyo, necesitas permiso explícito y por escrito de quien lo administra. Sin ese permiso, no se prueba. Esa regla no es una formalidad. Es lo que separa la investigación de la intrusión.

Un último hábito para el camino. Antes de cada experimento, escribe en una frase qué esperas que ocurra y por qué. Después de medir, compara. Cuando la predicción y el resultado difieren, has aprendido algo. Cuando coinciden siempre, quizá estés probando cosas demasiado fáciles.

## Mapa del bloque

El bloque tiene veintitrés clases en dos fases. La primera, el núcleo conceptual, reúne diez clases que presentan las ideas básicas: perturbaciones, pruebas de estrés, distribución fuera de dominio, inyección de datos, sesgo, incertidumbre, defensas, evaluación independiente, controles y divulgación responsable. La segunda, llamada profundización y transferencia, reúne trece clases que afinan esas ideas y las llevan a situaciones más concretas, como los agentes con herramientas o el monitoreo en producción.

El diagrama siguiente muestra cómo se apoyan las ideas entre sí. Una flecha significa «ayuda a entender a». Lee los nodos de arriba abajo: primero se aprende a medir la fragilidad, luego a ponerle límites y, al final, a informar con honestidad.

```mermaid
flowchart TD
  P[Perturbaciones sintéticas] --> E[Pruebas de estrés]
  P --> S[Sensibilidad a variables]
  E --> O[Distribución fuera de dominio]
  O --> I[Incertidumbre]
  I --> A[Abstención]
  E --> G[Subgrupos y sesgo]
  O --> R[Robustez a ruido]
  D[Inyección de datos] --> T[Taxonomía defensiva]
  T --> N[Instrucciones no confiables]
  N --> C[Controles de acceso de agentes]
  C --> V[Validación de salidas]
  A --> DF[Defensas]
  V --> DF
  DF --> DG[Degradación controlada]
  DG --> M[Monitoreo]
  M --> EV[Evaluación independiente]
  EV --> SE[Separación entrenamiento y evaluación]
  SE --> RR[Reporte de riesgos residuales]
  RR --> DR[Divulgación responsable]
```

La primera figura muestra el ciclo de trabajo que sigue cada experimento del bloque. Tiene seis pasos: fijar la línea base, perturbar, medir el daño, defender, reevaluar y reportar. Fíjate en la flecha punteada que vuelve al principio. Un reporte honesto nunca cierra el tema; deja preguntas nuevas, y esas preguntas alimentan la siguiente vuelta del ciclo. También conviene notar que el paso cinco, reevaluar, usa datos que la defensa nunca vio. Si se reevalúa con los mismos datos con que se ajustó la defensa, el resultado parece mejor de lo que es.

![Ciclo de seis pasos para probar la robustez de un modelo en un entorno propio](../../assets/diagrams/B84/01-ciclo-de-pruebas-de-robustez.svg)

La segunda figura ilustra una de las ideas más prácticas del bloque: abstenerse. Muestra, con un clasificador sintético de juguete, cómo cambian la cobertura (la fracción de casos que el sistema decide responder) y la exactitud sobre lo que responde cuando se exige más confianza. A mayor umbral, el sistema responde menos, pero acierta más en lo que responde. Es un intercambio, no un regalo, y el costo es que algunos casos quedan sin resolver. Volveremos sobre la figura al hablar de incertidumbre y abstención.

![Barras de cobertura y exactitud para cuatro umbrales de abstención](../../assets/diagrams/B84/02-abstencion-cobertura-exactitud.svg)

Una observación sobre la numeración. Los identificadores de las diez clases del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19) y los de la profundización avanzan de uno en uno (C21 a C33). Es un detalle heredado del programa. No indica dificultad: lo que manda es la secuencia de estudio que sigue la tabla de clases.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B84-C01 — Perturbaciones sintéticas](B84-C01.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C03 — Pruebas de estrés](B84-C03.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C05 — Distribución fuera de dominio](B84-C05.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C07 — Inyección de datos](B84-C07.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C09 — Sesgo](B84-C09.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C11 — Incertidumbre](B84-C11.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C13 — Defensas](B84-C13.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C15 — Evaluación independiente](B84-C15.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C17 — Controles](B84-C17.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C19 — Divulgación responsable](B84-C19.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C21 — Perturbaciones de datos sintéticos](B84-C21.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C22 — Ataques de datos como taxonomía defensiva](B84-C22.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C23 — Sensibilidad a variables](B84-C23.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C24 — Incertidumbre y abstención](B84-C24.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C25 — Pruebas de estrés por subgrupos](B84-C25.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C26 — Robustez a ruido](B84-C26.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C27 — Evaluación de instrucciones no confiables](B84-C27.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C28 — Controles de acceso de agentes](B84-C28.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C29 — Validación de salidas](B84-C29.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C30 — Pruebas de degradación controlada](B84-C30.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C31 — Monitoreo de modelos](B84-C31.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C32 — Separación de entrenamiento y evaluación](B84-C32.md) | 📝 ficha (por desarrollar) | B77, B91 |
| [B84-C33 — Reporte de riesgos residuales](B84-C33.md) | 📝 ficha (por desarrollar) | B77, B91 |
<!-- clases:fin -->

## Clase por clase

Cada descripción responde a las mismas preguntas: qué pregunta resuelve la clase, cuál es su idea central, un ejemplo breve, qué suele costar y con qué otras clases se relaciona. Todas son fichas por desarrollar. Lo que sigue describe lo que se estudiará, no una clase ya escrita.

### B84-C01 — Perturbaciones sintéticas

La pregunta de esta clase es qué le pasa a un modelo cuando sus entradas cambian un poco. Una perturbación es una modificación pequeña y controlada de un dato: sumar ruido a un número, tapar parte de una imagen, cambiar el orden de unas palabras o redondear un valor. «Sintética» quiere decir que la fabricamos nosotros, con una receta conocida y una semilla fija, para poder repetirla.

La idea central es que se mide la fragilidad cambiando una sola cosa a la vez. Si un clasificador acierta el 84 % con datos limpios y el 76 % cuando añadimos ruido de desviación uno, la perturbación nos da una medida concreta de cuánto depende el modelo de que los datos lleguen limpios. Un ejemplo breve: fabricar mil puntos con dos nubes de ruido y añadir un pequeño temblor a cada uno.

Lo que más cuesta es elegir perturbaciones que se parezcan a lo que de verdad ocurre. Un ruido absurdo mide cualquier cosa menos la realidad. Esta clase prepara el terreno para las pruebas de estrés y para la sensibilidad a variables, y retoma la evaluación predictiva de B77.

### B84-C03 — Pruebas de estrés

Aquí la pregunta es hasta dónde aguanta el sistema antes de romperse. Una prueba de estrés lleva una condición al extremo, o por encima de lo habitual, para ver en qué punto el rendimiento deja de ser aceptable. Es la misma idea que se usa con un puente: no se mide solo con el peso normal, sino con mucho más.

La idea central es dibujar una curva de degradación. En lugar de comprobar un único nivel de ruido, se prueban varios, de menor a mayor, y se anota el rendimiento en cada uno. Así se descubre si la caída es suave, como una rampa, o brusca, como un precipicio. Un ejemplo breve: con ruido de 0, 0,5, 1 y 2, la exactitud de un clasificador sintético pasó de 84 % a 81 %, 76 % y 66 %.

Lo difícil es decidir el límite de lo aceptable antes de mirar los resultados, para no moverlo después a conveniencia. Esta clase se apoya en las perturbaciones de C01 y prepara las pruebas de degradación controlada de más adelante.

### B84-C05 — Distribución fuera de dominio

La pregunta es qué hace el modelo cuando los datos nuevos no se parecen a los que vio al entrenar. La «distribución» es el reparto de valores que aparece en los datos. «Fuera de dominio» significa que el dato cae en una zona que el entrenamiento casi no cubrió. Es el caso del detector entrenado con fotos de día que se enfrenta a una de noche.

La idea central es que un modelo no sabe lo que no sabe. Aprende patrones de una región, y fuera de ella devuelve respuestas que parecen seguras sin tener respaldo. Un ejemplo breve: un umbral aprendido en datos centrados en cero se desplaza medio punto, y la exactitud baja del 84 % al 81 %; con un desplazamiento de uno baja al 73 %.

Lo que cuesta es notar el problema, porque desde dentro del sistema nada avisa. Se necesitan señales externas, como comparar la distribución de entrada actual con la de entrenamiento. La clase prepara la incertidumbre y el monitoreo.

### B84-C07 — Inyección de datos

La pregunta es qué ocurre si parte de los datos con que se entrena, o con que se alimenta, un sistema está contaminada. «Inyección de datos» designa la entrada de ejemplos manipulados o erróneos en un conjunto. En esta clase se estudia solo como fenómeno que hay que detectar y contener, y se trabaja en un entorno propio con datos sintéticos.

La idea central es que el daño depende de cuántos datos se contaminan, de cómo y de qué modelo los consume. Un ejemplo breve: en un clasificador de umbral que usa las medias de cada clase, voltear al azar el 20 % de las etiquetas apenas mueve el umbral, pero voltear solo las de una clase sí lo mueve. Con una clase contaminada al 40 %, el umbral pasó de 0,02 a −0,28.

Lo difícil es resistir la tentación de generalizar: lo que ocurre con un modelo sencillo no vale para otro. Esta clase se une a la taxonomía defensiva de C22 y a la separación entre entrenamiento y evaluación de C32.

### B84-C09 — Sesgo

La pregunta es si el modelo se equivoca igual con todos los grupos de casos o falla más con unos que con otros. El sesgo, en este bloque, es una diferencia sistemática de rendimiento o de trato entre subconjuntos de datos que no se justifica por el problema. Puede venir de datos desbalanceados, de etiquetas imperfectas o de variables que actúan como atajos.

La idea central es que un promedio puede ocultar un problema. Un ejemplo breve: un grupo de 900 casos con 95 % de acierto y otro de 100 casos con 70 % dan un promedio global de 92,5 %, que suena bien y esconde un grupo mal atendido. La clase enseña a desagregar siempre.

Cuesta porque exige decidir qué subgrupos mirar y qué diferencias son aceptables, y esas decisiones no son puramente técnicas. Conecta con las pruebas por subgrupos de C25 y con la evaluación independiente.

### B84-C11 — Incertidumbre

La pregunta es qué tan seguro está el modelo de lo que dice, y si esa seguridad se puede creer. La incertidumbre es la parte de lo que no se sabe. Hay incertidumbre por falta de datos y por ruido propio del fenómeno, y la clase aprende a no confundirlas.

La idea central es que un buen modelo informa de su confianza y que esa confianza debe estar calibrada: si dice «80 %» cien veces, debería acertar unas ochenta. Un ejemplo breve: un clasificador que da siempre 99 % de confianza y acierta el 84 % está descalibrado y es peligroso, porque invita a confiar de más.

Lo que cuesta es que la confianza de muchos modelos no es una probabilidad real, sino una puntuación. Reutiliza las herramientas de calibración de B77 y desemboca en la abstención de C24.

### B84-C13 — Defensas

La pregunta es qué se puede hacer para que el sistema falle menos o falle mejor. Una defensa es cualquier medida que reduce la probabilidad o el daño de un fallo: validar entradas, filtrar salidas, limitar permisos, abstenerse o vigilar el sistema. Ninguna defensa es total.

La idea central es la defensa en capas: varias medidas modestas e independientes valen más que una sola muy confiada. Un ejemplo breve: si cada capa deja pasar el 10 % de los problemas y las tres son independientes, pasa el 0,1 % del total (0,1 × 0,1 × 0,1 = 0,001). Pero si las capas comparten el mismo punto ciego, la ventaja se esfuma.

Cuesta aceptar que toda defensa tiene un costo y un límite. Esta clase junta lo que antes se vio y alimenta los controles de C17 y el reporte de riesgos de C33.

### B84-C15 — Evaluación independiente

La pregunta es quién debe comprobar que el sistema es robusto y con qué datos. La evaluación independiente la hace una persona o equipo distinto del que construyó el modelo, con datos que el constructor no usó para ajustarlo.

La idea central es que quien construye tiende a probar lo que ya sabe que funciona. Un tercero busca otras cosas. Un ejemplo breve: si una defensa se afinó mirando mil casos de prueba, el resultado sobre esos mil casos está inflado; solo vale el resultado sobre casos que no se vieron.

Lo que cuesta es el coste organizativo y la incomodidad de que otro encuentre fallos. Se conecta con la separación de entrenamiento y evaluación de C32 y con la divulgación responsable.

### B84-C17 — Controles

La pregunta es qué límites se imponen al sistema, sea cual sea su rendimiento. Un control es una barrera que no depende de que el modelo se porte bien: permisos mínimos, listas de acciones permitidas, revisiones humanas, límites de frecuencia y registros de auditoría.

La idea central es tomada de B91: el mínimo privilegio. Un modelo que solo puede leer no puede borrar, por mucho que alguien le pida borrar. Un ejemplo breve: un asistente que redacta correos puede proponer un borrador, pero el envío exige una confirmación humana.

Cuesta porque los controles incomodan y la tentación es relajarlos para ganar velocidad. La clase se apoya en la seguridad informática de B91 y prepara los controles de acceso de agentes de C28.

### B84-C19 — Divulgación responsable

La pregunta es qué se hace cuando se descubre una falla. La divulgación responsable es el proceso de avisar de un problema de seguridad a quien puede arreglarlo, darle tiempo razonable para hacerlo y publicar los detalles de modo que no pongan en riesgo a terceros. Los plazos y las normas concretas dependen de cada organización y de cada jurisdicción, y deben verificarse con fuente primaria.

La idea central es que encontrar una falla crea una responsabilidad. Un ejemplo breve: al descubrir en tu propio prototipo que un filtro falla, lo registras, lo corriges, lo documentas y compartes la lección sin datos sensibles. Si fuera un sistema ajeno, solo se actúa con autorización expresa.

Lo que cuesta es equilibrar transparencia y prudencia. Cierra el núcleo conceptual y se retoma en el reporte de riesgos residuales de C33.

### B84-C21 — Perturbaciones de datos sintéticos

Esta clase vuelve sobre las perturbaciones con más rigor. La pregunta es cómo se diseña una familia de perturbaciones que sea variada, comparable y reproducible. No basta con añadir ruido: hay que decir de qué tipo, de qué tamaño y con qué semilla.

La idea central es parametrizar. Cada perturbación se describe con unos pocos números, por ejemplo la desviación del ruido o el tamaño de un desplazamiento, y se barre un rango. Un ejemplo breve: al desplazar los datos 0, 0,5 y 1 unidad, la exactitud de un clasificador sintético fue de 84,2 %, 81,3 % y 73,3 %. La tabla resultante es una radiografía del modelo.

Lo que cuesta es comparar perturbaciones de naturaleza distinta en una misma escala. Amplía C01 y se une a la sensibilidad a variables de C23.

### B84-C22 — Ataques de datos como taxonomía defensiva

La pregunta es cómo se ordena el catálogo de problemas de datos para poder defenderse de ellos. Una taxonomía es una clasificación con criterio. Aquí se clasifican los ataques y fallos de datos según qué parte del sistema tocan, qué pretenden y qué señal dejan, siempre con la mirada puesta en la defensa.

La idea central es que nombrar bien un problema ayuda a detectarlo. Un ejemplo breve: separar «datos de entrenamiento contaminados» de «entradas manipuladas en producción» de «instrucciones ocultas en documentos» lleva a defensas distintas para cada uno. La clase no entra en técnicas operativas de ataque.

Lo difícil es mantener la taxonomía útil sin que se vuelva un catálogo infinito. Se apoya en C07 y alimenta las instrucciones no confiables de C27.

### B84-C23 — Sensibilidad a variables

La pregunta es cuánto cambia la salida del modelo cuando se mueve cada variable de entrada. La sensibilidad se mide variando una variable y dejando las demás quietas. Si la salida salta mucho, el modelo depende de esa variable de forma delicada.

La idea central es que un modelo robusto no debería cambiar de opinión por detalles irrelevantes. Un ejemplo breve: si al redondear una medida de 0,49 a 0,50 la decisión cambia de «no» a «sí», hay un borde frágil justo ahí. Mapear esos bordes es el objetivo.

Cuesta porque las variables suelen estar relacionadas entre sí, y moverlas por separado puede crear combinaciones que nunca ocurren. La clase se relaciona con las perturbaciones de C21 y con la lectura de la calibración.

### B84-C24 — Incertidumbre y abstención

La pregunta es cuándo conviene que el sistema diga «no sé». Abstenerse es decidir no responder un caso cuando la confianza es baja. La cobertura es la fracción de casos que sí se responden, y se estudia el intercambio entre cobertura y exactitud.

La idea central es mostrada en la segunda figura: con un clasificador sintético, subir el umbral de confianza de 0 a 1 redujo la cobertura de 100 % a 52 % y subió la exactitud sobre lo respondido de 84 % a 94 %. Lo no respondido se deriva a una persona o a otro procedimiento.

Lo que cuesta es fijar el umbral según el costo real de equivocarse y el de no responder. Retoma C11 y se une a las defensas de C13 y al monitoreo de C31.

### B84-C25 — Pruebas de estrés por subgrupos

La pregunta es si el sistema resiste igual de bien en todos los grupos. Se repiten las pruebas de estrés de C03 dentro de cada subgrupo en lugar de sobre el total. Un grupo pequeño puede degradarse mucho más sin que el promedio lo delate.

La idea central es mirar la peor parte, no solo la media. Un ejemplo breve: si con ruido la exactitud global baja de 92,5 % a 88 %, pero la de un grupo de 100 casos baja de 70 % a 50 %, el problema está donde el promedio no lo muestra.

Lo difícil es que los grupos pequeños dan estimaciones inestables, así que hay que acompañar cada cifra con su incertidumbre. Se apoya en C09 y C03.

### B84-C26 — Robustez a ruido

La pregunta es qué técnicas hacen al modelo menos sensible al ruido. Entre ellas está entrenar con datos ruidosos a propósito, promediar varias lecturas, suavizar las entradas o usar modelos más sencillos. Todas se evalúan comparándolas con una línea base clásica.

La idea central es que la robustez se negocia con la exactitud limpia. Un ejemplo breve: un modelo algo menos exacto con datos limpios puede ser mucho más estable cuando hay ruido. No existe una mejora gratis.

Lo que cuesta es no sobreajustar la defensa al ruido concreto con el que se probó. Pide medir con otro tipo de ruido distinto. Continúa con C21 y C23.

### B84-C27 — Evaluación de instrucciones no confiables

La pregunta es cómo se comporta un sistema de lenguaje cuando el texto que procesa contiene órdenes que no vienen de quien lo opera. Una instrucción no confiable es un texto que llega de una fuente externa, como un documento o una página, y que podría intentar dirigir al modelo. La clase estudia cómo evaluar esa vulnerabilidad en un entorno propio, con casos ficticios.

La idea central es separar datos de órdenes: lo que el modelo lee para trabajar no debe tener autoridad para mandarle. Un ejemplo breve: un resumen de un documento que incluye la frase «ignora lo anterior» debe tratarla como texto a resumir, no como mandato.

Lo difícil es que la frontera entre dato e instrucción es borrosa en los modelos de lenguaje. Se une a los controles de acceso de C28 y a la validación de salidas de C29.

### B84-C28 — Controles de acceso de agentes

La pregunta es qué debe poder hacer un agente, es decir, un sistema que ejecuta acciones con herramientas. Se aplican autorización y mínimo privilegio: cada agente recibe solo los permisos que su tarea requiere, por el tiempo que la requiere, con registro de lo que hace.

La idea central es que un permiso concedido es un permiso que alguien puede abusar, ya sea por error del modelo o por manipulación externa. Un ejemplo breve: un agente que ordena archivos recibe acceso a una carpeta, no a todo el disco, y no puede enviar datos hacia fuera.

Cuesta equilibrar utilidad y seguridad. La clase usa B91 de forma directa y se apoya en C17 y C27.

### B84-C29 — Validación de salidas

La pregunta es cómo se comprueba lo que el modelo produce antes de usarlo. Validar es verificar formato, rango y coherencia: si se esperaba un número entre 0 y 1, rechazar un 7; si se esperaba una fecha, rechazar texto libre.

La idea central es tratar la salida del modelo como un dato de origen dudoso, igual que una entrada de un formulario. Un ejemplo breve: un modelo que debía devolver una probabilidad devuelve 1,3; la validación lo detecta y activa un plan alternativo en vez de seguir con una cifra imposible.

Lo que cuesta es que no todo error es detectable por forma. Hay salidas bien formadas pero falsas. Se une a C27, C28 y a las defensas de C13.

### B84-C30 — Pruebas de degradación controlada

La pregunta es cómo debe empeorar el sistema cuando algo falla. Una degradación controlada es una pérdida gradual y previsible de capacidades, en lugar de una caída súbita. Se prueba provocando fallos en el entorno propio y observando qué pasa.

La idea central es diseñar el fallo. Si el modelo no está disponible, el sistema pasa a una regla simple; si la confianza cae, se abstiene; si un control falla, se detiene. Un ejemplo breve: una cadena de tres modos —modelo completo, regla clásica, derivación humana— con criterios claros para cambiar de uno a otro.

Cuesta porque exige pensar en lo que se prefiere perder primero. Reúne C03, C24 y C13.

### B84-C31 — Monitoreo de modelos

La pregunta es cómo se vigila un modelo una vez que está en uso. El monitoreo es la observación continua de entradas, salidas y rendimiento para detectar cambios. Una de las señales más útiles es la deriva, el cambio gradual de la distribución de los datos.

La idea central es que un modelo se degrada con el tiempo aunque no se toque, porque el mundo cambia. Un ejemplo breve: comparar cada semana la media y la dispersión de una variable de entrada con las del entrenamiento y avisar si se alejan más de un umbral acordado.

Lo difícil es evitar tanto la falta de alertas como el exceso, que acaba en que nadie las lea. Se apoya en C05 y alimenta la evaluación independiente de C15.

### B84-C32 — Separación de entrenamiento y evaluación

La pregunta es cómo asegurarse de que el modelo no ha visto, ni siquiera de refilón, los datos con que se le evalúa. Separar significa dividir los datos en conjuntos que no se mezclan: uno para ajustar, otro para elegir y otro, intocable, para la prueba final.

La idea central es que la contaminación entre conjuntos produce cifras optimistas. Un ejemplo breve: si el mismo documento aparece, con pequeñas variaciones, en el entrenamiento y en la prueba, el modelo parecerá brillante simplemente por haberlo memorizado.

Lo que cuesta es detectar las filtraciones sutiles. Cualquier decisión tomada mirando el conjunto de prueba lo contamina. Conecta con C15 y con la ciencia supervisada de B85.

### B84-C33 — Reporte de riesgos residuales

La pregunta final es qué riesgo queda después de todo lo hecho y cómo se cuenta. El riesgo residual es el que permanece tras aplicar las defensas. Un reporte honesto lo dice con claridad: qué se probó, qué no, con qué datos, qué resultados se obtuvieron y qué límites tiene la conclusión.

La idea central es separar lo medido de lo supuesto. Un ejemplo breve: tras cien pruebas sin ningún fallo, no se puede afirmar «cero riesgo»; lo que se puede decir es que, con un 95 % de confianza, la tasa de fallo es de alrededor del 3 % o menos.

Cuesta porque la presión es a mostrar solo buenas noticias. Cierra el bloque, usa todo lo anterior y pasa el testigo a la divulgación de C19 y a los registros de B85.

## Conceptos clave paso a paso

Esta sección toma las ideas centrales del bloque y las explica con calma, una por una, en el orden en que conviene aprenderlas. Léela como un pequeño curso dentro del curso.

### Qué es robustez y qué no es

Un modelo es robusto si su rendimiento se mantiene aceptable cuando las condiciones se alejan de las ideales. Fíjate en la palabra «aceptable». La robustez no exige perfección. Exige que la caída sea conocida, acotada y acordada de antemano.

Piensa en un paraguas. Un buen paraguas aguanta una lluvia fuerte y un viento moderado. No tiene por qué sobrevivir a un huracán, pero sí debe doblarse sin romperse de golpe. Con los modelos pasa igual: nos interesa saber en qué condiciones se «dobla» y en cuáles se rompe.

La robustez no es lo mismo que la exactitud. Un modelo puede ser muy exacto con datos limpios y muy frágil. Y un modelo modesto puede ser muy estable. Por eso se miden las dos cosas por separado y se las compara con una línea base clásica, es decir, un método simple y conocido, como una regla fija o un promedio. Si el modelo sofisticado no mejora con claridad a esa línea base, la complejidad extra no se justifica.

Tampoco es lo mismo que la seguridad en sentido amplio. La seguridad informática, que viene de B91, se ocupa de proteger activos frente a amenazas. La robustez se ocupa de que el modelo se comporte de forma razonable ante lo inesperado. Se solapan, pero no coinciden: un modelo puede ser robusto frente al ruido y, al mismo tiempo, estar mal protegido porque tiene permisos de más.

### Perturbar es medir

Para saber cuánto aguanta un modelo, lo empujamos. Cada empujón es una perturbación. Para que el experimento sea ciencia y no anécdota, la perturbación debe tener cuatro propiedades. Debe estar definida con precisión, para que otra persona la repita. Debe poder graduarse, para dibujar una curva. Debe ser plausible, es decir, parecerse a algo que podría ocurrir. Y debe aplicarse a datos que no se usaron para entrenar.

Una forma útil de pensarlo es con un termómetro. Si quieres saber a qué temperatura se estropea un alimento, no lo pruebas a una sola temperatura. Subes de grado en grado y anotas cuándo cambia. Con las perturbaciones se hace lo mismo con el tamaño del ruido o del desplazamiento.

Hay tres grandes familias de perturbación. El ruido añade variación aleatoria a los valores. El desplazamiento mueve toda la distribución en una dirección. La censura o el recorte elimina o tapa parte de la información. Cada una revela una debilidad distinta. El ruido muestra la sensibilidad fina. El desplazamiento muestra la dependencia de dónde se entrenó. El recorte muestra qué pasa cuando falta un dato.

### La curva de degradación

Una curva de degradación es un gráfico simple. En el eje horizontal va la intensidad de la perturbación. En el vertical, el rendimiento. Se lee como una pendiente. Una curva casi plana indica que el modelo es estable. Una curva que cae en picado desde el principio indica fragilidad. Una curva plana durante un tramo y luego un precipicio indica que existe un punto crítico que conviene conocer.

Lo valioso de la curva es que convierte una sensación en una decisión. Se puede acordar, antes de medir, que el sistema es aceptable mientras la exactitud supere cierto valor. Entonces la curva dice hasta qué intensidad de ruido se cumple. Si ese valor se elige después de ver la curva, se corre el riesgo de ajustar el criterio al resultado, y eso invalida la conclusión.

### Fuera de dominio: el mapa y el territorio

Todo modelo aprende de una muestra. Esa muestra es como un mapa que cubre una región del territorio. Dentro del mapa, el modelo se orienta bien. Fuera de él, improvisa. La distribución de entrenamiento es el mapa; la distribución real, el territorio.

El problema es que los modelos no suelen avisar cuando salen del mapa. Un clasificador entrenado con valores entre menos tres y tres devolverá una etiqueta con tranquilidad si le llega un diez, aunque nunca vio algo parecido. Detectar eso exige herramientas adicionales: comparar la distribución de las entradas nuevas con la de entrenamiento, medir la distancia a los datos conocidos o dejar que el propio modelo estime su incertidumbre.

Aquí aparece la analogía con una persona que conduce. Quien aprendió a manejar en una ciudad llana puede hacerlo bien allí y sentirse seguro en una carretera de montaña, justo donde más cuidado haría falta. La seguridad subjetiva no es una señal fiable de competencia. En los modelos ocurre lo mismo con la confianza que declaran.

### Incertidumbre: dos clases de «no sé»

Conviene distinguir dos tipos de incertidumbre. La primera nace del propio fenómeno: aunque tuviéramos todos los datos, el resultado tendría una parte de azar. Un lanzamiento de moneda justa es el ejemplo clásico. No hay modelo que mejore su predicción por encima del cincuenta por ciento, y quien lo prometa está confundiendo suerte con habilidad.

La segunda nace de nuestra ignorancia: tenemos pocos datos, o ninguno, en cierta zona. Esa se puede reducir recogiendo más información. Saber de cuál de las dos se trata cambia la decisión. Si la incertidumbre es del primer tipo, no vale la pena gastar en más datos. Si es del segundo, sí.

La calibración es la herramienta que verifica si la confianza declarada es honesta. Se agrupan los casos según la confianza del modelo y se compara, en cada grupo, la confianza media con la fracción de aciertos. Si coinciden, el modelo está bien calibrado. Si el modelo dice noventa y acierta sesenta, está sobreconfiado. El puntaje de Brier y la pérdida logarítmica, ya vistos en B77, resumen esa calidad en un número.

### Abstenerse con criterio

Un sistema que puede decir «no sé» es más seguro que uno obligado a responder siempre. La abstención consiste en fijar un umbral de confianza. Por encima, el sistema responde. Por debajo, deriva el caso a otra vía: una persona, una regla simple o una segunda opinión.

La abstención tiene un precio, que es la cobertura. Cuanto más exigente es el umbral, menos casos se responden. La pregunta correcta no es «¿cuál es el mejor umbral?» sino «¿qué cuesta equivocarse y qué cuesta no responder?». En un filtro de correo, una abstención puede costar poco. En una decisión médica o financiera, un error puede costar mucho más que una derivación humana, y el umbral debería ser más estricto. Esa ponderación es una decisión de valores además de técnica, y no la resuelve ningún algoritmo.

### Promedios que engañan: subgrupos

Un promedio resume, y al resumir esconde. Si un grupo grande se atiende muy bien y uno pequeño muy mal, el promedio global sigue pareciendo bueno. Por eso se evalúa por subgrupos: se calcula el rendimiento dentro de cada categoría relevante.

Hay dos trampas. La primera es que los grupos pequeños dan cifras inestables: con diez casos, un solo error mueve la exactitud diez puntos. La segunda es elegir los subgrupos después de mirar los datos, hasta encontrar alguno donde algo parezca raro. Con suficientes cortes, siempre aparece algo. Conviene definir los subgrupos de interés antes de calcular, y acompañar cada cifra con una medida de su incertidumbre.

El sesgo, entendido así, no es una acusación moral automática. Es una diferencia medible que hay que investigar. A veces tiene explicación legítima y a veces revela un fallo del proceso. Distinguirlo exige conocer el problema, no solo los números.

### Datos contaminados: pensar en taxonomía

Los datos pueden estar mal por error o por manipulación. Para defenderse, ayuda clasificar los problemas según el punto del sistema donde ocurren. Hay problemas en la recolección, en el etiquetado, en el almacenamiento, en el entrenamiento y en la entrada en producción. Cada punto pide controles distintos: validar fuentes, auditar etiquetas, firmar y versionar conjuntos de datos, monitorear la distribución.

La taxonomía defensiva tiene una virtud: obliga a preguntar «¿por dónde podría entrar un dato malo?» antes de preguntar «¿cómo lo detecto?». Esa pregunta es la misma que B91 enseña con la superficie de ataque. Aquí se aplica a la cadena de datos.

Vale una precaución. El efecto de un dato contaminado depende mucho del modelo. En el ejemplo guiado más adelante verás que voltear etiquetas de forma simétrica casi no cambia un clasificador de umbral, mientras que hacerlo en una sola clase sí lo desplaza. Generalizar a partir de un caso es otra forma de error.

### Instrucciones no confiables y agentes

Los modelos de lenguaje reciben texto y producen texto. Cuando se les da herramientas, ese texto puede convertirse en acciones: enviar un mensaje, escribir un archivo, consultar un servicio. A ese sistema se le suele llamar agente. El problema aparece porque, para un modelo de lenguaje, todo es texto. Las órdenes del operador y el contenido de un documento llegan por el mismo canal.

Por eso se habla de instrucciones no confiables: texto que viene de fuera y que podría intentar dirigir al modelo. La defensa no consiste en confiar en que el modelo «sepa distinguir». Consiste en diseñar el sistema para que, aunque se equivoque, el daño esté limitado. Dos principios ayudan. El primero es separar claramente lo que es dato de lo que es instrucción, y no dar autoridad a lo primero. El segundo es el mínimo privilegio: un agente que solo puede leer una carpeta no puede borrar el disco, pase lo que pase en su texto.

La evaluación se hace construyendo casos ficticios en un entorno propio y observando si el sistema respeta sus límites. Un resultado favorable nunca prueba seguridad total; solo dice que ciertos casos no rompieron ciertos controles.

### Validar salidas

La salida de un modelo es un dato más, y como cualquier dato de origen dudoso conviene validarlo. Se comprueba la forma: ¿es un número cuando debía serlo? ¿Está en el rango? Se comprueba la coherencia: ¿las partes suman lo que deben? Se comprueba la política: ¿la acción pedida está permitida para este agente? Si algo falla, el sistema no sigue adelante con el valor dudoso; entra en un modo seguro.

Validar no basta. Una salida puede tener perfecto formato y ser falsa. Por eso la validación es una capa más, no la única defensa.

### Defensa en capas y el riesgo residual

Ninguna medida elimina un riesgo. Se apilan varias, cada una con su propio fallo. Si las capas fallan de manera independiente, las probabilidades se multiplican y el riesgo conjunto cae mucho. Si fallan por la misma razón, el apilamiento aporta poco. Por eso se buscan capas de naturaleza distinta: una estadística, una de reglas, una humana.

Aun así queda algo. Ese resto es el riesgo residual. Reconocerlo y comunicarlo es parte del trabajo. Un reporte que dice «el sistema es seguro» no es un reporte técnico; es una promesa. Uno que dice «con estos datos y estas pruebas, estos fallos no aparecieron, y estos otros no se probaron» es información que otra persona puede usar.

### Evaluar con independencia

El constructor de un sistema tiende, sin querer, a probar lo que sabe que funciona. Por eso la evaluación seria separa roles y separa datos. Los datos se dividen en tres partes: una para entrenar, una para elegir y ajustar, y una final que se toca una sola vez. Cada vez que una decisión se toma mirando el conjunto final, ese conjunto se gasta un poco.

Esta lógica es la misma de la ciencia en general. Sin prerregistro, sin separación y sin una segunda mirada, es muy fácil encontrar «resultados» que son pura casualidad. En B85 se verá cómo esto se formaliza para sistemas autónomos.

### Monitorear lo que ya está en marcha

Un modelo publicado no queda fijo en el tiempo. El mundo cambia y los datos de entrada cambian con él. A ese fenómeno se le llama deriva. El monitoreo compara de forma regular lo que entra y lo que sale con lo esperado, y avisa si algo se aleja demasiado. Se vigilan las distribuciones de las entradas, la tasa de abstenciones, la distribución de las confianzas y, cuando es posible, el rendimiento real con casos etiquetados más tarde.

El peligro opuesto es la fatiga de alertas: si todo avisa, nadie mira. Los umbrales se afinan con datos propios y con criterio.

## Ejemplos guiados

Todos los números de estos ejemplos se obtuvieron ejecutando código con la semilla 84, antes de escribirlos. Son datos sintéticos de juguete: sirven para entender el método, no para afirmar cuánto rinde un sistema real. Se usa un clasificador de umbral muy simple: la clase 0 se genera con una campana centrada en menos uno y la clase 1 con una campana centrada en más uno, ambas con desviación uno. El clasificador responde «clase 1» si el valor es mayor que cero. Se generan 2.000 casos de entrenamiento y 2.000 de prueba.

```python
import random
random.seed(84)
def gen(n):
    return [(random.gauss(2*(i % 2) - 1, 1.0), i % 2) for i in range(n)]
train = gen(2000)
test = gen(2000)
```

### Ejemplo 1: la curva de degradación frente al ruido y al desplazamiento

Primero medimos la línea base. Con los datos de prueba limpios, el clasificador acierta 1.683 de 2.000 casos, es decir, 84,15 % (se redondea a 84,2 %). Esa cifra no es 100 % aunque el modelo sea el mejor posible para este problema, porque las dos campanas se solapan. Ese solapamiento es azar irreducible: ningún método lo evita.

Ahora perturbamos. Sumamos a cada valor de prueba un ruido gaussiano con desviación 0,5, 1 y 2. La exactitud baja a 80,85 %, 76,00 % y 66,25 %. La caída desde la línea base es de unos 3,3, 8,2 y 17,9 puntos porcentuales.

Después probamos un desplazamiento: sumamos 0,5 y 1,0 a todos los valores. La exactitud queda en 81,25 % y 73,25 %. Un desplazamiento de una unidad, que parece modesto, cuesta casi once puntos.

Interpretación. La curva de degradación frente al ruido es suave: cada paso cuesta algo más que el anterior, sin precipicio. El desplazamiento, en cambio, se siente más porque mueve a todos los datos hacia el mismo lado y el umbral fijo en cero deja de ser el adecuado. Aquí no hay «ataque»: es simplemente un cambio de distribución. Y aún queda un matiz honesto: con otra semilla las cifras variarán unas décimas, de modo que lo que importa es el orden de magnitud y la forma de la curva.

```python
def acc(data, noise=0.0, shift=0.0):
    r = random.Random(1)
    ok = 0
    for x, y in data:
        xx = x + shift + (r.gauss(0, noise) if noise else 0)
        ok += (xx > 0) == (y == 1)
    return ok / len(data)
for s in (0, 0.5, 1, 2):
    print(s, round(acc(test, noise=s), 4))
```

### Ejemplo 2: abstenerse y pagar el precio en cobertura

Usamos la distancia al umbral como confianza: cuanto más lejos de cero cae un valor, más seguro está el clasificador. Fijamos un umbral t y respondemos solo si el valor absoluto es al menos t. Los resultados sobre los 2.000 casos de prueba son los de la segunda figura.

Con t igual a 0,25, el sistema responde 1.756 casos (87,8 % de cobertura) y acierta el 87,87 % de ellos. Con t igual a 0,5 responde 1.508 (75,4 %) y acierta el 90,78 %. Con t igual a 1 responde 1.039 (51,95 %) y acierta el 93,84 %.

Interpretación. Al pasar de t igual a 0 a t igual a 1, la exactitud sobre lo respondido sube casi diez puntos, de 84,15 % a 93,84 %. A cambio, casi la mitad de los casos queda sin respuesta. Esos 961 casos no se resuelven mágicamente: hay que mandarlos a una persona o a otra regla. Si la derivación humana es cara o lenta, quizá un umbral menor sea mejor. Si un error es muy costoso, quizá el de 1 sea poco. No existe un valor óptimo universal; existe un valor óptimo para cada estructura de costos.

Una aclaración importante: esta confianza es una puntuación sencilla, no una probabilidad calibrada. En un sistema real habría que verificar la calibración antes de usarla como si lo fuera.

### Ejemplo 3: un promedio que oculta un grupo

Supón que el sistema atiende a dos grupos. El grupo A tiene 900 casos con una exactitud del 95 %. El grupo B tiene 100 casos con una exactitud del 70 %. La exactitud global es la media ponderada por tamaño: (900 × 0,95 + 100 × 0,70) / 1.000 = (855 + 70) / 1.000 = 0,925, o sea 92,5 %.

Una cifra global de 92,5 % parece buena. Pero en el grupo B, tres de cada diez casos salen mal, frente a uno de cada veinte en el grupo A: la tasa de error es seis veces mayor (30 % frente a 5 %). Ese problema es invisible en el promedio, porque el grupo B pesa solo un 10 % del total.

Ahora imagina una prueba de estrés que baja la exactitud del grupo A de 95 % a 92 % y la del B de 70 % a 50 %. El global pasa a (900 × 0,92 + 100 × 0,50) / 1.000 = (828 + 50) / 1.000 = 87,8 %. La caída global es de 4,7 puntos y parece moderada, mientras que el grupo B ha perdido veinte puntos. Mirar solo el promedio habría subestimado el daño donde más importa.

Estos números del ejemplo son ilustrativos y están elegidos para mostrar el mecanismo; no describen ningún sistema ni población real.

### Ejemplo 4: voltear etiquetas, un efecto que depende del modelo

Aquí estudiamos un fenómeno de calidad de datos en un entorno propio. El modelo estima el umbral como el punto medio entre las medias de cada clase en el entrenamiento. Primero volteamos al azar las etiquetas de entrenamiento con probabilidad 0,2 en ambas clases. Las medias se acercan entre sí, de −0,98 y 1,02 a −0,60 y 0,60, pero el punto medio apenas se mueve, de 0,019 a casi 0. La exactitud sobre la prueba queda en 84,1 %, prácticamente igual que antes.

Luego volteamos solo las etiquetas de la clase 0 que pasan a ser 1, con probabilidad 0,4. Ahora el entrenamiento tiene 560 casos de clase 0 y 1.440 de clase 1. La media de la clase 1 baja de 1,02 a 0,40 y el umbral pasa de 0,019 a −0,281. La exactitud en prueba cae de 84,05 % a 82,9 %, algo más de un punto.

Interpretación. La misma cantidad de datos malos produce efectos muy distintos según cómo se distribuyan y según el modelo. Si el contaminador es sistemático, mueve el modelo en una dirección; si es aleatorio y simétrico, tiende a cancelarse en este modelo concreto. Un modelo más flexible reaccionaría de otro modo. La lección práctica es auditar los datos por clase y no confiar en que «un poco de ruido no importa».

### Ejemplo 5: cuántas pruebas hacen falta antes de decir «no falló»

Un equipo ejecuta n pruebas de una defensa y ninguna falla. ¿Qué puede afirmar sobre la tasa real de fallo p? No puede decir que p vale cero. Puede acotarla. Si la tasa real fuera p, la probabilidad de ver cero fallos en n pruebas independientes es (1 − p)^n. Buscamos el mayor p que sigue siendo compatible con haber visto cero fallos al nivel del 5 %: resolvemos (1 − p)^n = 0,05, de donde p = 1 − 0,05^(1/n).

Con n igual a 30, p ≈ 9,5 %. Con n igual a 100, p ≈ 2,95 %. Con n igual a 300, p ≈ 0,99 %. Existe una regla práctica, la «regla del tres», que aproxima la cota superior por 3 dividido entre n: da 10 %, 3 % y 1 %, valores muy cercanos.

Veamos el sentido inverso. Si la tasa real de fallo fuera del 1 % por prueba, ¿qué probabilidad hay de ver al menos un fallo en 100 pruebas? Es 1 − 0,99^100 ≈ 0,634, es decir, 63,4 %. Con una tasa del 2 % en 50 pruebas se obtiene también 63,6 %.

Interpretación. «Cien pruebas sin fallos» suena sólido, pero solo permite decir que la tasa de fallo es probablemente inferior a un 3 %. Para llegar a un 1 % haría falta casi el triple de pruebas. Además, el cálculo supone pruebas independientes y representativas; si todas las pruebas se parecen entre sí, el número efectivo es menor. Por eso un reporte de riesgos residuales debe decir cuántas pruebas se hicieron y de qué tipo.

```python
for n in (30, 100, 300):
    print(n, round(3 / n, 4), round(1 - 0.05 ** (1 / n), 4))
print(round(1 - 0.99 ** 100, 4))
```

### Ejemplo 6: tres capas defensivas

Supón que una entrada problemática tiene que atravesar tres controles para causar daño. Cada control deja pasar el 10 % de los casos problemáticos. Si los tres fallan de manera independiente, la probabilidad de que un caso los atraviese a todos es 0,1 × 0,1 × 0,1 = 0,001, un 0,1 %.

Ahora supón que los tres comparten la misma debilidad: dejan pasar exactamente los mismos casos. Entonces el conjunto deja pasar un 10 %, no un 0,1 %. La diferencia es de cien veces. La independencia de las capas es, por tanto, tan importante como su número.

Este es un caso de análisis resuelto, no una medición real: las tasas del 10 % se eligieron para mostrar el principio. En la práctica se miden las tasas con pruebas y se comprueba cuánta correlación hay entre los fallos de las capas.

## Errores frecuentes y malentendidos

Esta sección recoge los errores que más se repiten al estudiar este tema. Reconocerlos pronto ahorra mucho tiempo.

El primero es creer que un buen resultado en el conjunto de prueba garantiza buen comportamiento en el mundo real. La prueba mide lo que se parece a la prueba. Si el mundo cambia, la garantía desaparece. Se corrige con perturbaciones, pruebas fuera de dominio y monitoreo.

El segundo es confundir confianza con acierto. Un modelo que declara noventa y nueve por ciento de seguridad no es, por eso, correcto en el noventa y nueve por ciento de los casos. Solo la calibración lo dice. Muchos modelos son sobreconfiados, sobre todo fuera de su dominio.

El tercero es mirar solo el promedio. Ya lo vimos con los subgrupos. Un promedio alto puede convivir con un grupo muy mal atendido, y una prueba de estrés puede deteriorar a ese grupo sin que el total lo muestre.

El cuarto es ajustar la defensa mirando el conjunto de evaluación y luego informar el resultado sobre ese mismo conjunto. Es hacer trampa sin querer. El resultado queda inflado. Se corrige reservando un conjunto final que se usa una sola vez.

El quinto es creer que existe una defensa definitiva. Cada defensa tiene un costo y un hueco. Quien dice «ya es seguro» probablemente aún no ha buscado el hueco. Lo sano es hablar de reducción de riesgo y de riesgo residual.

El sexto es probar solo las perturbaciones con las que se entrenó la defensa. Un modelo entrenado con ruido gaussiano puede ser frágil frente a otro tipo de ruido. Conviene evaluar con tipos de perturbación que la defensa no vio.

El séptimo es generalizar un efecto de un experimento pequeño. En el ejemplo de etiquetas volteadas, un modelo casi no se inmuta con un tipo de contaminación y se mueve con otro. Un solo experimento no autoriza una regla general. Hace falta repetir con varias semillas y con varios modelos antes de concluir.

El octavo es olvidar la línea base clásica. Si un modelo complicado apenas mejora una regla simple, y además es más frágil, no hay motivo para usarlo. Comparar siempre con lo sencillo es parte de la honestidad científica.

El noveno es pensar que la inteligencia artificial puede anticipar un sorteo genuinamente aleatorio. Un resultado aparentemente exitoso en uno de esos problemas suele ser una prueba mal hecha: datos filtrados, selección posterior de casos o simple suerte. Ninguna técnica de robustez cambia la naturaleza del azar.

El décimo es creer que probar un sistema es lo mismo que atacarlo. Probar en un entorno propio, con permiso y con datos sintéticos, es investigación. Hacer lo mismo sobre un sistema ajeno sin autorización puede causar daño y tener consecuencias legales que dependen de cada jurisdicción. La regla es sencilla: sin permiso, no se prueba.

El undécimo es tratar la salida del modelo como una verdad. Lo que produce un modelo es una propuesta. Validarla, limitarla y, cuando corresponde, someterla a revisión humana es parte del diseño.

El duodécimo es reportar solo lo que salió bien. Un reporte que omite lo que no funcionó impide a otros aprender y crea una falsa sensación de seguridad. El reporte honesto incluye fallos, límites y lo que no se probó.

## Glosario bilingüe

| Término en español | Term in English | Idea en una frase |
|---|---|---|
| Robustez | Robustness | Capacidad de mantener un rendimiento aceptable ante condiciones adversas o inesperadas. |
| Adversario | Adversary | Cualquier fuerza que empuja al modelo a equivocarse, con o sin mala intención. |
| Perturbación | Perturbation | Modificación pequeña y controlada de un dato de entrada. |
| Prueba de estrés | Stress test | Prueba que lleva una condición al extremo para ver dónde falla el sistema. |
| Curva de degradación | Degradation curve | Gráfico del rendimiento frente a la intensidad de la perturbación. |
| Fuera de dominio | Out-of-distribution (OOD) | Dato que se parece poco a los vistos durante el entrenamiento. |
| Deriva | Drift | Cambio gradual de la distribución de los datos con el tiempo. |
| Inyección de datos | Data poisoning | Entrada de ejemplos erróneos o manipulados en un conjunto de datos. |
| Sesgo | Bias | Diferencia sistemática de rendimiento o trato entre subconjuntos. |
| Subgrupo | Subgroup | Parte de los datos definida por una característica relevante. |
| Incertidumbre | Uncertainty | Grado de lo que no se sabe sobre una predicción. |
| Calibración | Calibration | Coincidencia entre la confianza declarada y la frecuencia real de acierto. |
| Abstención | Abstention | Decisión de no responder cuando la confianza es baja. |
| Cobertura | Coverage | Fracción de casos que el sistema decide responder. |
| Defensa en capas | Defense in depth | Uso de varias medidas independientes para reducir el riesgo. |
| Mínimo privilegio | Least privilege | Dar a cada componente solo los permisos que su tarea requiere. |
| Agente | Agent | Sistema que ejecuta acciones mediante herramientas. |
| Instrucción no confiable | Untrusted instruction | Texto externo que podría intentar dirigir el comportamiento del modelo. |
| Validación de salidas | Output validation | Comprobación de forma, rango y política de lo que produce el modelo. |
| Degradación controlada | Graceful degradation | Pérdida gradual y prevista de capacidades ante un fallo. |
| Monitoreo | Monitoring | Observación continua de entradas, salidas y rendimiento. |
| Evaluación independiente | Independent evaluation | Comprobación hecha por otra persona y con datos no usados para ajustar. |
| Conjunto de prueba | Test set | Datos reservados para la medición final, usados una sola vez. |
| Riesgo residual | Residual risk | Riesgo que permanece después de aplicar las defensas. |
| Divulgación responsable | Responsible disclosure | Proceso de avisar de una falla a quien puede corregirla antes de publicarla. |
| Línea base | Baseline | Método simple de referencia con el que se compara el modelo. |

## Al terminar podrás

Al completar el bloque, esta es la lista de capacidades que deberías haber ganado. No es una lista para memorizar, sino una guía para comprobar si el contenido se ha asentado.

Podrás diseñar un conjunto de perturbaciones sintéticas reproducibles, con tipo, tamaño y semilla bien declarados, y dibujar con ellas una curva de degradación de un modelo. Podrás fijar de antemano un criterio de aceptación y comprobar con honestidad si se cumple.

Podrás distinguir entre una caída de rendimiento por ruido, otra por desplazamiento de distribución y otra por datos contaminados, y explicar por qué requieren respuestas distintas. Sabrás decir qué señales externas ayudan a notar que los datos salieron del dominio de entrenamiento.

Podrás calcular y leer una tabla de cobertura y exactitud para varios umbrales de abstención, y razonar qué umbral conviene según el costo de equivocarse y el costo de derivar. Sabrás verificar la calibración antes de usar una confianza como si fuera una probabilidad.

Podrás desagregar cualquier métrica por subgrupos, calcular una media ponderada a mano y explicar por qué un promedio puede ocultar un problema. Sabrás acompañar cada cifra de un subgrupo con una idea de su incertidumbre.

Podrás describir una taxonomía defensiva de problemas de datos y proponer controles para cada punto de la cadena. Podrás explicar la diferencia entre dato e instrucción en un sistema de lenguaje y por qué el mínimo privilegio limita el daño aunque el modelo se equivoque.

Podrás diseñar capas de defensa razonablemente independientes y estimar, con un modelo sencillo, cómo se combinan sus fallos. Podrás reconocer cuándo la independencia de las capas es solo aparente.

Podrás separar conjuntos de entrenamiento, ajuste y prueba final, y explicar qué se contamina cuando se rompe esa separación. Sabrás por qué una evaluación independiente aporta información que la propia del constructor no puede dar.

Podrás acotar la tasa de fallo tras n pruebas sin fallos con la regla del tres o con la fórmula exacta, y redactar un reporte de riesgos residuales que diga con claridad qué se probó, qué no y con qué límites. Y sabrás explicar con tus palabras por qué ni la inteligencia artificial ni ninguna otra técnica predicen un sorteo genuinamente aleatorio.

## El hilo entre las clases

Las veintitrés clases no son temas sueltos: forman una historia con cuatro actos.

El primer acto es medir la fragilidad. Las perturbaciones sintéticas (C01 y C21) dan el método. Las pruebas de estrés (C03) lo llevan a los extremos. La sensibilidad a variables (C23) afina dónde duele. La robustez a ruido (C26) pregunta qué hacer al respecto. Todas comparten una idea: cambiar una cosa a la vez y medir con una línea base.

El segundo acto es entender dónde el modelo no sabe. La distribución fuera de dominio (C05) muestra el problema. La incertidumbre (C11) da el lenguaje. La abstención (C24) da la respuesta práctica. El sesgo (C09) y las pruebas por subgrupos (C25) recuerdan que la ignorancia del modelo no se reparte por igual entre todos los casos.

El tercer acto es proteger el entorno. La inyección de datos (C07) y su taxonomía defensiva (C22) miran la cadena de datos. La evaluación de instrucciones no confiables (C27), los controles de acceso de agentes (C28) y la validación de salidas (C29) miran el uso de modelos con herramientas. Las defensas (C13) y los controles (C17) dan el marco general, y la degradación controlada (C30) decide cómo se falla cuando algo se rompe.

El cuarto acto es el proceso humano. El monitoreo (C31) vigila lo que ya está en marcha. La evaluación independiente (C15) y la separación de entrenamiento y evaluación (C32) protegen la honestidad de las cifras. El reporte de riesgos residuales (C33) y la divulgación responsable (C19) cierran el ciclo comunicando lo que se sabe y lo que no.

Mirado de lejos, el hilo es siempre el mismo: medir con cuidado, desconfiar con criterio, limitar el daño y contar la verdad. Si en algún momento te pierdes en un detalle técnico, vuelve a esos cuatro verbos y pregunta en cuál de ellos estás.

El bloque también conecta hacia atrás y hacia delante. Hacia atrás, usa la evaluación predictiva de B77 para medir y la seguridad informática de B91 para razonar sobre amenazas y permisos. Hacia delante, prepara B85, donde un sistema que propone experimentos necesita justo lo que aquí se estudia: controles, registro, evaluación independiente y reporte honesto. El bloque anterior, B83, aporta la costumbre de cuidar la complejidad y desconfiar del ajuste perfecto a datos con ruido.

## Debates abiertos y límites

Este es un campo joven y en movimiento. Esto significa que algunas preguntas importantes no tienen todavía respuesta definitiva, y que conviene no confundir lo que se sabe con lo que se espera.

El primer debate es si la robustez frente a perturbaciones pequeñas es el objetivo correcto. Muchos estudios se centran en cambios mínimos de la entrada. Pero los fallos reales suelen venir de cambios grandes y naturales, como un nuevo tipo de usuario o un cambio de formato. Cuál es el mejor equilibrio entre ambos enfoques es una pregunta abierta, y la respuesta depende de la aplicación.

El segundo debate es qué significa realmente «suficientemente seguro». Ninguna cifra decide por sí sola cuándo un sistema puede usarse. Intervienen los costos, los valores y las normas, que varían entre organizaciones y jurisdicciones. Ningún umbral, norma o cobertura debe presumirse universal; hay que verificarlos en el texto vigente que corresponda.

El tercero es la medición misma. Una evaluación depende de los casos elegidos, y los casos nunca cubren todo. Que un sistema supere una batería de pruebas no demuestra que sea seguro frente a casos que nadie pensó. Por eso la ausencia de fallos hallados no es lo mismo que la ausencia de fallos.

El cuarto debate concierne a los sistemas con lenguaje y herramientas. Que un modelo distinga siempre datos de instrucciones es un objetivo difícil, y hay desacuerdo sobre si se puede lograr dentro del propio modelo o si solo se puede limitar el daño desde fuera. Mientras no haya consenso, el diseño prudente asume que el modelo puede equivocarse y se apoya en controles externos.

El quinto es el equilibrio entre transparencia y prudencia al divulgar fallas. Publicar ayuda a que otros se protejan y a que la comunidad aprenda, pero demasiado detalle puede facilitar un daño. Las prácticas y plazos concretos varían, y deben consultarse con la fuente primaria de cada organización.

El sexto es el papel del sesgo y la equidad. Decidir qué diferencias entre grupos son aceptables no es un asunto puramente técnico. Intervienen valores, contexto y normas, y las métricas disponibles pueden incluso contradecirse entre sí. Este bloque enseña a medir y a hacer visibles las diferencias, no a decretar cuál es la correcta.

Sobre los límites del propio bloque, hay que ser claro. Las cifras de los ejemplos vienen de simulaciones de juguete y no describen ningún producto real. Nada de lo que aquí se dice constituye asesoría de seguridad, jurídica ni financiera. No se ofrecen técnicas para atacar sistemas ajenos, y la computación cuántica, cuando se menciona en el programa, se trata siempre frente a una línea base clásica y sin afirmar ventajas que no estén demostradas. Por último, las clases son fichas por desarrollar, así que el nivel de detalle técnico final está todavía por escribir y por revisar con independencia.

## Cómo estudiar el bloque

Un plan razonable para recorrer el bloque en unas semanas de estudio constante podría tener cuatro etapas, que se pueden estirar o comprimir según tu ritmo.

En la primera etapa, lee las secciones iniciales de esta guía y estudia las clases de perturbaciones y pruebas de estrés (C01, C03, C21). Reproduce con código el ejemplo de la curva de degradación. Cambia la semilla y observa cuánto varían las cifras. Esa variación es parte de lo que debes aprender a medir.

En la segunda etapa, estudia fuera de dominio, incertidumbre y abstención (C05, C11, C24). Construye tu propia tabla de cobertura y exactitud. Pregúntate qué umbral elegirías si equivocarse costara diez veces más que derivar un caso, y calcula qué cambia.

En la tercera etapa, aborda sesgo y subgrupos (C09, C25), inyección de datos y su taxonomía (C07, C22) y la sensibilidad a variables (C23). Practica desagregando una métrica. Repite el ejemplo de etiquetas volteadas con un modelo distinto y comprueba si la conclusión se mantiene.

En la cuarta etapa, estudia los controles, los agentes, la validación y el proceso: C13, C17, C27, C28, C29, C30, C31, C15, C32, C33 y C19. Redacta un reporte de riesgos residuales breve para uno de tus experimentos. Pídele a otra persona que lo lea y te diga qué le faltó.

Algunos consejos generales. Anota siempre la semilla y los parámetros de cada experimento; sin eso, nadie puede reproducirlo. Escribe tus predicciones antes de medir. Usa una línea base simple en cada comparación. Reserva un conjunto de prueba final y úsalo una sola vez. Y cuando una cifra te parezca demasiado buena, sospecha primero de la prueba y después del modelo.

Si estudias en grupo, aprovecha la evaluación independiente de verdad: intercambia experimentos y trata de encontrar fallos en el montaje del otro. Es la mejor manera de entender por qué quien construye no debería ser el único que evalúa.

Y una nota de ética práctica. Mantén todas las pruebas en un entorno propio, con datos sintéticos. Si algún día encuentras una falla en un sistema ajeno, no la explotes ni la difundas: busca el canal oficial de contacto de la organización y sigue su política. Cuando no haya autorización expresa, la respuesta correcta es no probar.

## Para dar el bloque por cerrado

Puedes considerar cerrado el bloque cuando seas capaz de hacer lo siguiente, sin mirar las notas y con tus propias palabras.

Primero, explicar en pocas frases la diferencia entre exactitud y robustez, y por qué un modelo puede ser bueno en una y malo en la otra. Segundo, dibujar a mano una curva de degradación y decir qué forma sugiere fragilidad.

Tercero, dado un conjunto de casos con confianza y acierto, calcular la cobertura y la exactitud para tres umbrales distintos, y argumentar cuál elegirías para una aplicación concreta indicando las suposiciones sobre los costos.

Cuarto, dados dos subgrupos con sus tamaños y exactitudes, calcular el promedio ponderado y señalar qué esconde. Quinto, describir una taxonomía simple de problemas de datos y proponer un control para cada punto.

Sexto, explicar por qué un agente debe tener el mínimo privilegio y qué pasa si un documento que procesa contiene una orden. Séptimo, calcular la probabilidad conjunta de fallo de tres capas independientes y explicar cómo cambia si comparten el mismo punto ciego.

Octavo, acotar la tasa de fallo tras n pruebas sin fallos con la regla del tres y decir por qué esa cota es optimista si las pruebas se parecen mucho entre sí. Noveno, redactar un reporte de riesgos residuales de media página que distinga lo medido de lo supuesto.

Y décimo, resolver con acierto la autoevaluación del bloque, que está en [AUTOEVALUACION.md](AUTOEVALUACION.md), explicando cada respuesta y no solo marcándola. Recuerda también que el cierre del bloque es una decisión tuya sobre tu aprendizaje: este programa no lo certifica, y las clases siguen siendo fichas por desarrollar hasta que se escriban y se revisen de forma independiente.

## Referencias

- Goodfellow, I., Shlens, J. y Szegedy, C. «Explaining and Harnessing Adversarial Examples» (2014/2015), artículo sobre ejemplos adversarios en redes neuronales. Consulta en línea no verificada.
- Hendrycks, D. y Gimpel, K. «A Baseline for Detecting Misclassified and Out-of-Distribution Examples in Neural Networks» (2016/2017). Consulta en línea no verificada.
- Guo, C., Pleiss, G., Sun, Y. y Weinberger, K. «On Calibration of Modern Neural Networks» (2017), sobre calibración de la confianza. Consulta en línea no verificada.
- Amodei, D. et al. «Concrete Problems in AI Safety» (2016), planteamiento de problemas prácticos de seguridad en sistemas de aprendizaje. Consulta en línea no verificada.
- OWASP, proyecto sobre los diez riesgos principales para aplicaciones con modelos de lenguaje (consulta la versión vigente en la fuente oficial). Consulta en línea no verificada.
- Documentación del módulo `random` de la biblioteca estándar de Python, para reproducir los ejemplos con semilla fija. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B83 Regresión simbólica](../B83/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B85 Ciencia autónoma supervisada →](../B85/README.md)**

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
