<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 59 — eSports y virtuales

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

**[← B58 Eventos en vivo](../B58/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B60 Mercados de predicción →](../B60/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 59 — eSports y virtuales](../../assets/diagramas/bloques/B59.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia un territorio que parece nuevo, pero que se apoya en ideas muy viejas. Un videojuego competitivo es un deporte con reglas escritas en código. Un partido de fútbol virtual es una simulación que reparte resultados con un programa. Una máquina de juego en línea es otro programa distinto, que debería sacar números al azar de una manera verificable. Los tres mundos se parecen en la pantalla. Por dentro funcionan de maneras muy diferentes, y esa diferencia es el corazón del bloque.

La pregunta que lo ordena es sencilla de decir y difícil de contestar: ¿de dónde sale el resultado? En una competición entre personas sale de la habilidad, la estrategia, el cansancio, la suerte de un momento y las reglas del juego. En una simulación de deporte virtual sale de un modelo con números aleatorios y parámetros fijados por quien lo programó. En un sistema de azar certificado sale de un generador de números aleatorios que se somete a pruebas y a auditorías. Saber distinguir esos tres orígenes evita confusiones muy comunes y a veces costosas.

El bloque no es una guía de apuestas. No contiene recomendaciones de jugar ni de no jugar, ni pronósticos de ningún torneo. Tampoco enseña a vencer a nadie. Es un bloque de análisis: cómo se lee la normativa de una competición, qué dice y qué no dice un porcentaje de retorno publicado, cómo se separan los hechos de las interpretaciones, y qué preguntas hay que hacerle a un conjunto de datos antes de fiarse de él.

Los contenidos se agrupan en cuatro familias. La primera mira la competición como sistema: reglas, mapas, equipos, parches, formatos de torneo. La segunda mira los datos: telemetría, datos sintéticos, comparabilidad entre versiones, sesgos de representación. La tercera mira la simulación y el azar virtual: cómo se modela un partido, qué diferencia hay entre una física simulada y un generador aleatorio, cómo se comprueba una distribución de resultados. La cuarta mira el entorno humano y legal: integridad, antitrampas defensivo, privacidad, protección de menores, licencias y auditoría.

Verás pocas fórmulas nuevas. Casi todas las herramientas matemáticas vienen de bloques anteriores, y aquí se usan en un terreno concreto. Lo nuevo es la manera de preguntar. Cuando alguien afirma que «este personaje está roto» o que «este simulador es justo», la tarea es transformar la frase en algo que se pueda medir, y después medirlo con honestidad.

Una advertencia sobre el estado del trabajo. El temario de las veinticuatro clases está revisado, pero ninguna de ellas está desarrollada todavía. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio que describe cada clase como una ficha por desarrollar. No es una clase terminada ni revisada por una persona ajena al proyecto.

Un último aviso sobre los datos. Todos los números de esta guía son sintéticos o salen de cálculos que puedes repetir. Cuando mencionamos normas, mercados, cifras de industria o ejemplos de juegos concretos, lo hacemos de forma general. Cualquier dato real, como una fecha, un porcentaje oficial o el texto de una ley, debe verificarse en su fuente primaria y en su versión vigente.

## Por qué está en ese lugar de la ruta

B59 tiene dos prerrequisitos de bloque: [B48](../B48/README.md), dedicado a máquinas y juegos electrónicos, y [B56](../B56/README.md), dedicado a datos deportivos. Cada uno aporta una mitad de lo que aquí se necesita.

Del primero llega la idea de que un dispositivo electrónico de juego es un sistema con reglas, un generador de números y una certificación posible. Ya sabes que «aleatorio» no significa «caótico», que un programa puede tener un porcentaje de retorno diseñado y que una máquina puede ser auditada. Esa base permite hablar aquí de un RNG virtual sin empezar de cero.

Del segundo llega el oficio de tratar datos de competiciones: qué es una muestra, por qué importa cuántos partidos hay detrás de un porcentaje, cómo se compara un equipo con otro y por qué una racha no es una prueba. Un eSport es, en términos de datos, un deporte con registros mucho más finos. Los partidos dejan eventos cada fracción de segundo, y eso es una ventaja enorme y una trampa al mismo tiempo.

Piensa en dos ríos que se juntan. Uno trae el azar fabricado, con su aritmética y su certificación. El otro trae la estadística deportiva, con sus muestras y sus sesgos. El río que sigue es el de los mundos virtuales, donde las dos corrientes se mezclan y es fácil confundir qué agua viene de dónde.

La justificación del bloque en el currículo lo dice de forma directa: diferenciar competiciones humanas, simulaciones virtuales y aleatoriedad certificada. Esa distinción es una habilidad de lectura crítica. Se usa cuando alguien presenta una simulación como si fuera un partido real, o un sorteo programado como si fuera un deporte, o un parche del juego como si no cambiara nada en las estadísticas.

Hay también una razón de orden. Este bloque cierra una serie que va de las máquinas al deporte y a lo virtual. Los bloques posteriores sobre mercados, regulación y conducta se apoyan en saber qué tipo de objeto se está mirando. Si no distingues una competición de una simulación, no podrás discutir con rigor ninguna de las dos cuestiones siguientes: qué se puede inferir de los datos y qué protecciones necesitan las personas.

## Antes de empezar

Necesitas tener a mano tres cosas de los bloques previos. La primera es la noción de probabilidad como fracción de casos favorables y la de frecuencia observada. La segunda es la idea de muestra y de error de muestreo: un porcentaje calculado con pocas partidas se mueve mucho. La tercera es una idea clara de qué es un generador pseudoaleatorio, es decir, un programa que produce una secuencia que parece aleatoria pero se puede reproducir si se conoce su punto de partida, llamado semilla.

No hace falta jugar a ningún videojuego. Si lo has hecho, mejor, porque tendrás ejemplos propios. Pero todas las situaciones de esta guía se describen en abstracto: «un juego de disparos por equipos», «un juego de estrategia con héroes», «un simulador de fútbol». No necesitas conocer títulos concretos y no los usaremos como autoridad.

Tres hábitos te ayudarán durante todo el bloque. El primero es preguntarte siempre qué unidad se está contando: ¿partidas, rondas, mapas, eventos, jugadores? El segundo es preguntarte de qué versión del juego proceden los datos, porque los números de una versión pueden no valer para otra. El tercero es separar tres planos: lo que ocurrió, lo que se mide y lo que se concluye. Un error común es saltar del primero al tercero sin pasar por el segundo.

Si quieres reproducir los cálculos, basta con Python y su biblioteca estándar. Los ejemplos usan solo `random`, `math` y operaciones básicas, y todos los números se comprobaron con código. No se usan datos reales de jugadores ni conexiones a ningún servicio.

Una última precaución. Lo que sigue trata de competiciones, de juegos y de sistemas de azar. En muchos países hay normas sobre quién puede participar, a qué edad y bajo qué condiciones. Esta guía no es asesoría legal ni de apuestas. Cuando hablamos de normas, hablamos de cómo leerlas, no de lo que dicen en tu jurisdicción.

## Mapa del bloque

El bloque tiene veinticuatro clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que construyen el vocabulario y las ideas centrales: reglas, mapas, equipos, parche de juego, datos sintéticos, simulación, RNG virtual, sesgos, integridad competitiva y comparación de dominios. La segunda, llamada profundización y transferencia, reúne catorce clases que bajan al detalle y lo conectan con la práctica: tipos de eSports, deriva por parches, selección de mapas, telemetría, antitrampas defensivo, privacidad, deportes virtuales, física simulada frente a RNG, pruebas de distribución, comparabilidad, protección de menores, licencias, representación y auditoría.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  R[Reglas competitivas] --> M[Mapas]
  R --> E[Equipos]
  M --> P[Parche de juego]
  E --> P
  P --> D[Cambios de parches y deriva]
  D --> CV[Comparabilidad entre versiones]
  P --> DS[Datos sintéticos]
  DS --> SI[Simulación]
  SI --> RN[RNG virtual]
  RN --> FS[Física simulada frente a RNG]
  RN --> PD[Pruebas de distribución]
  SI --> SV[Simulaciones de deportes virtuales]
  DS --> TE[Datos de eventos y telemetría]
  TE --> PR[Privacidad de jugadores]
  TE --> SE[Sesgos]
  SE --> SR[Sesgos de representación]
  R --> IC[Integridad competitiva]
  IC --> AT[Antitrampas defensivo]
  IC --> AU[Auditoría de competiciones]
  PD --> AU
  CV --> CD[Comparación de dominios]
  FS --> CD
  PR --> PM[Protección de menores]
  PM --> LI[Licencias y propiedad intelectual]
```

La primera figura es un mapa visual de las veinticuatro clases, ordenadas tal como se estudian. La fila superior reúne las diez clases del núcleo conceptual, en ámbar. Las filas inferiores reúnen las catorce de la profundización, en azul. La flecha que baja entre las dos fases recuerda que lo segundo se apoya en lo primero.

![Mapa de las veinticuatro clases del bloque en dos fases](../../assets/diagrams/B59/01-mapa-de-clases.svg)

Fíjate en un detalle de la numeración. Los números de las clases del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que los de la profundización avanzan de uno en uno (C21 a C34). Es una herencia del programa y no indica dificultad. Lo que manda es la secuencia de estudio, que es la del mapa y la de la tabla de clases.

La segunda figura es una comparación de los tres orígenes del resultado. Es la figura central del bloque, y conviene mirarla con calma antes de seguir leyendo. Muestra tres columnas: la competición entre personas, la simulación con modelo y la aleatoriedad certificada. Debajo de cada una aparece de dónde sale el resultado, qué parte es habilidad, qué parte es azar y qué se puede auditar.

![Tres orígenes del resultado: competición humana, simulación con modelo y RNG certificado](../../assets/diagrams/B59/02-tres-origenes-del-resultado.svg)

La lectura de la figura es esta. En la competición humana el resultado nace de decisiones y de ejecución, con una parte de azar que depende del juego. En la simulación el resultado nace de un modelo que alguien escribió, con parámetros que podrían estar bien o mal elegidos. En el RNG certificado el resultado nace de una fuente de números que pasa pruebas estadísticas y revisiones externas. Ninguna de las tres columnas es mejor que las otras. Lo que cambia es qué preguntas tienen sentido en cada una.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B59-C01 — Reglas competitivas](B59-C01.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C03 — Mapas](B59-C03.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C05 — Equipos](B59-C05.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C07 — Parche de juego](B59-C07.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C09 — Datos sintéticos](B59-C09.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C11 — Simulación](B59-C11.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C13 — RNG virtual](B59-C13.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C15 — Sesgos](B59-C15.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C17 — Integridad competitiva](B59-C17.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C19 — Comparación de dominios](B59-C19.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C21 — Tipos de eSports y reglas](B59-C21.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C22 — Cambios de parches y deriva](B59-C22.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C23 — Mapas y selección de equipos](B59-C23.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C24 — Datos de eventos y telemetría](B59-C24.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C25 — Integridad competitiva y antitrampas defensiva](B59-C25.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C26 — Privacidad de jugadores](B59-C26.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C27 — Simulaciones de deportes virtuales](B59-C27.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C28 — Diferencia entre física simulada y RNG](B59-C28.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C29 — Pruebas de distribución de resultados](B59-C29.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C30 — Comparabilidad entre versiones](B59-C30.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C31 — Protección de menores](B59-C31.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C32 — Licencias de datos y propiedad intelectual](B59-C32.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C33 — Sesgos de representación](B59-C33.md) | 📝 ficha (por desarrollar) | B48, B56 |
| [B59-C34 — Auditoría de competiciones](B59-C34.md) | 📝 ficha (por desarrollar) | B48, B56 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

### B59-C01 — Reglas competitivas

La pregunta de esta clase es qué convierte un juego en una competición. La respuesta es el reglamento. Un reglamento fija quién puede jugar, cómo se puntúa, cuándo termina una partida, cómo se desempata y qué conductas se sancionan. Sin esas reglas, dos partidas del mismo juego no son comparables, porque cada una podría estar midiendo cosas distintas.

La idea central es que las reglas de una competición son un modelo de lo que se quiere medir. Si el objetivo es premiar la mejor coordinación de equipo, el reglamento debe hacer que la coordinación pese más que la suerte. Un ejemplo breve: en un formato de mejor de tres mapas, ganar dos mapas basta. Eso significa que un equipo ligeramente superior puede perder una serie, y la clase enseña a calcular con qué frecuencia.

Lo que suele costar es distinguir las reglas del juego de las reglas del torneo. Las primeras describen cómo funciona la partida. Las segundas describen cómo se organiza la serie, el calendario, el desempate y las sanciones. Esta clase conecta con Mapas y Equipos, que son las dos entradas principales del reglamento, y con Tipos de eSports y reglas, que la retoma con más variedad.

### B59-C03 — Mapas

La pregunta es si todos los escenarios de un juego son equivalentes. Casi nunca lo son. Un mapa es el espacio en el que ocurre la partida, con su geometría, sus objetivos y sus rutas. Esa geometría favorece algunos estilos de juego sobre otros, y por eso el mapa es una variable que hay que tener en cuenta al comparar resultados.

La idea central es que un porcentaje de victorias sin el mapa al lado es una cifra incompleta. Un equipo puede ganar el sesenta por ciento de sus partidas en un escenario y el cuarenta en otro, y su promedio global esconde esas dos realidades. Por ejemplo, si un equipo juega mucho más en sus mapas fuertes, su promedio sube sin que mejore su nivel.

Lo que cuesta es pensar en estratos: separar los datos por mapa antes de promediar. Esta clase conecta con Mapas y selección de equipos, que estudia el proceso por el cual se eligen o se vetan escenarios, y con Sesgos, porque promediar sin estratificar es una fuente clásica de conclusiones engañosas.

### B59-C05 — Equipos

La pregunta es qué significa que un equipo sea «mejor» que otro. En un deporte de equipo hay jugadores individuales, roles, sinergias y cambios de alineación. Un equipo no es la suma de sus miembros: dos jugadores buenos pueden rendir peor juntos que separados, y un suplente puede alterar un patrón de juego completo.

La idea central es que una valoración de equipo es una estimación con incertidumbre, y que ese número cambia cuando cambia la alineación. Un ejemplo breve: el sistema de puntuación llamado Elo asigna a cada equipo un número, y la diferencia entre dos números se traduce en una probabilidad esperada de victoria. Con una diferencia de cien puntos, el favorito tiene aproximadamente un sesenta y cuatro por ciento de victoria esperada. La clase enseña qué supone ese número y qué no.

Lo que más cuesta es aceptar que una valoración es un resumen y no una verdad. Conecta con Reglas competitivas, porque el formato de la serie modifica cuánto se nota la diferencia de nivel, y con Datos sintéticos, donde se aprende a probar un sistema de valoración sin depender de datos reales.

### B59-C07 — Parche de juego

La pregunta es qué ocurre con los datos cuando el juego cambia. Un parche es una actualización que modifica reglas, equilibrio de personajes, mapas o sistemas. A diferencia de un deporte tradicional, donde las reglas casi no varían de una temporada a otra, un videojuego puede cambiar de forma notable en pocas semanas.

La idea central es que los datos pertenecen a una versión. Una estadística calculada con la versión anterior responde a un juego que ya no existe del todo. Un ejemplo breve: si un personaje tenía una tasa de victoria del cincuenta y dos por ciento y tras un ajuste baja al cuarenta y ocho, hay que preguntar si el cambio es real, si es ruido o si cambió la población que lo juega.

Lo que cuesta es resistir la tentación de mezclar versiones para tener más datos. Más datos de un juego distinto no son más datos del mismo juego. Esta clase conecta con Cambios de parches y deriva y con Comparabilidad entre versiones, que son su continuación natural en la fase de profundización.

### B59-C09 — Datos sintéticos

La pregunta es cómo practicar el análisis sin datos reales. Un dato sintético es un dato generado por un programa con propiedades que tú controlas. Sirve para ensayar métodos, comprobar que una prueba detecta lo que debe detectar y evitar al mismo tiempo cualquier problema de privacidad.

La idea central es que un método sólo se puede evaluar bien cuando se conoce la respuesta correcta, y con datos sintéticos la conoces porque la fijaste tú. Si generas partidas donde un equipo gana el cincuenta y cinco por ciento de las veces, puedes comprobar si tu análisis lo recupera. Un ejemplo breve: generar seiscientas tiradas de un dado equilibrado y ver cuánto se alejan los recuentos de lo esperado.

Lo que cuesta es no confundir lo sintético con lo real. Un resultado obtenido con datos inventados demuestra que un método funciona, no que el mundo se comporte así. Esta clase conecta con Simulación, que da el marco para generar datos, y con Privacidad de jugadores, porque los datos sintéticos son una alternativa a compartir registros personales.

### B59-C11 — Simulación

La pregunta es cómo se reproduce un proceso incierto en un programa. Simular es repetir muchas veces un experimento imaginario con números aleatorios y observar qué distribución de resultados aparece. Es la herramienta que se usa cuando el cálculo exacto es difícil o cuando se quiere ver el proceso en movimiento.

La idea central es que una simulación es un modelo, y un modelo es una simplificación con supuestos. Si el modelo dice que los goles de un equipo siguen una distribución de Poisson con media 1,6, los resultados que salgan dependen de que esa suposición sea razonable. Un ejemplo breve: simular cien mil partidos con medias de 1,6 y 1,1 goles da victoria local en torno al 49 por ciento, y eso coincide con el cálculo exacto.

Lo que cuesta es recordar que la simulación no descubre nada que no esté en sus supuestos. Esta clase conecta con Datos sintéticos, con RNG virtual, que es su motor, y con Simulaciones de deportes virtuales, que la aplica a un caso concreto.

### B59-C13 — RNG virtual

La pregunta es de dónde salen los números aleatorios dentro de un programa. Un RNG, por las siglas inglesas de generador de números aleatorios, es un componente que produce valores que se comportan como aleatorios. En un entorno virtual casi siempre es pseudoaleatorio: un algoritmo determinista parte de una semilla y produce una secuencia larga que pasa pruebas estadísticas.

La idea central es que «pseudoaleatorio» no es «falso». Es una manera práctica y reproducible de obtener azar útil. Si conoces la semilla y el algoritmo, puedes repetir exactamente la misma secuencia, y eso es una ventaja para depurar y auditar. Un ejemplo breve: dos ejecuciones con la misma semilla dan los mismos seiscientos lanzamientos.

Lo que cuesta es entender qué se le pide a un RNG en un entorno serio: que sea imprevisible para quien no conozca el estado interno, que no tenga sesgos medibles y que esté protegido frente a manipulación. Esta clase conecta con Simulación, con Física simulada frente a RNG y con Pruebas de distribución de resultados.

### B59-C15 — Sesgos

La pregunta es qué hace que un análisis nos engañe sin que haya error de cálculo. Un sesgo es una desviación sistemática: no es ruido que se compensa al repetir, sino un empuje en una misma dirección. En el mundo de los videojuegos competitivos hay muchos, desde la selección de datos hasta el modo en que se recogen.

La idea central es que el sesgo viene de cómo se mira y no sólo de qué se mira. Un ejemplo breve: si solo se publican las estadísticas de los jugadores de nivel alto, cualquier conclusión sobre «el juego» vale solo para ese nivel. Otro caso típico es el sesgo de supervivencia, donde sólo se observan los equipos que siguen compitiendo.

Lo que cuesta es detectar el sesgo cuando los números salen limpios. Esta clase conecta con Mapas, con Datos de eventos y telemetría y con Sesgos de representación, que lleva la idea a quién aparece y quién no en los datos.

### B59-C17 — Integridad competitiva

La pregunta es qué hace que una competición sea digna de confianza. Integridad significa que el resultado refleja el rendimiento y no una manipulación. Las amenazas son varias: trampas técnicas, acuerdos para perder, uso de información privilegiada y manipulación de partidas por parte de quienes tienen intereses externos.

La idea central es que la integridad se protege con normas, con detección y con transparencia, y que ninguna de las tres basta sola. Una norma sin detección no se cumple, y una detección sin consecuencias no disuade. Un ejemplo breve: un patrón de resultados que se aparta mucho de lo esperado puede ser una señal que merece revisión, pero nunca es una prueba por sí misma.

Lo que cuesta es mantener la presunción de inocencia mientras se analizan señales. Esta clase conecta con Antitrampas defensivo, que se centra en la protección, y con Auditoría de competiciones, que sistematiza la revisión.

### B59-C19 — Comparación de dominios

La pregunta es qué se parece y qué no entre el mundo de las competiciones humanas, el de las simulaciones y el del azar certificado. Es la clase que ata los tres mundos. Compara de dónde sale el resultado, cuánta habilidad interviene, qué se puede auditar y qué riesgos aparecen en cada uno.

La idea central es que cada dominio permite hacer unas preguntas y prohíbe otras. En una competición humana tiene sentido preguntar quién rinde mejor. En una simulación tiene sentido preguntar si el modelo es razonable. En un sistema de azar certificado tiene sentido preguntar si la distribución observada coincide con la declarada.

Lo que cuesta es no trasladar de manera automática una pregunta de un dominio a otro. Esta clase conecta con casi todas las anteriores y sirve de cierre de la fase conceptual. La retoman las clases de Comparabilidad entre versiones y de Física simulada frente a RNG.

### B59-C21 — Tipos de eSports y reglas

La pregunta es cuántas formas hay de competir en un videojuego y cómo cambian los datos con cada una. Hay juegos de equipos contra equipos, juegos uno contra uno, juegos de carreras, de cartas, de lucha y de estrategia. Cada género define qué se puntúa, cuánto dura una partida y cuánta aleatoriedad incorpora.

La idea central es que el género condiciona la cantidad de azar que hay en el resultado. Un juego de cartas con robo aleatorio tiene más azar estructural que un juego de lucha donde ambos jugadores controlan todo. Un ejemplo breve: en un juego sin azar interno, la variabilidad del resultado procede casi solo de la ejecución humana.

Lo que cuesta es no tratar todos los géneros como si fueran intercambiables. Esta clase conecta con Reglas competitivas, de las que es una versión ampliada, y con Comparación de dominios, a la que aporta variedad de casos.

### B59-C22 — Cambios de parches y deriva

La pregunta es cómo se detecta que un juego ha cambiado de manera gradual. La deriva es un cambio lento y acumulado en la distribución de los datos. Un parche abrupto es fácil de ver, porque tiene fecha. La deriva, no: aparece cuando los jugadores aprenden nuevas estrategias, cuando cambia la población o cuando se corrigen errores pequeños.

La idea central es comparar ventanas de tiempo con cuidado, anotando qué versión había y cuántos datos tiene cada ventana. Un ejemplo breve: una diferencia de cuatro puntos porcentuales entre dos periodos puede ser real con mil partidas por periodo y puro ruido con cien.

Lo que cuesta es decidir si un cambio observado es un efecto del parche o un efecto del tiempo. Esta clase conecta con Parche de juego, de la que es la versión estadística, y con Comparabilidad entre versiones.

### B59-C23 — Mapas y selección de equipos

La pregunta es cómo influye el proceso de elegir mapas y de armar equipos en los resultados. En muchos formatos hay vetos, elecciones alternas y reglas de composición. Esas decisiones son parte de la competición, y producen una selección no aleatoria de los datos.

La idea central es que quien elige no lo hace al azar, y por eso un análisis ingenuo se equivoca. Un equipo elige el mapa donde se siente más fuerte, así que su porcentaje en ese mapa está inflado respecto a su nivel general. Un ejemplo breve: con tres mapas donde un equipo gana el 70, el 50 y el 40 por ciento, la probabilidad de ganar una serie de tres mapas es de 0,55, algo distinta del 0,5499 que se obtendría usando el promedio.

Lo que cuesta es ver la elección como parte del dato. Esta clase conecta con Mapas, con Equipos y con Sesgos.

### B59-C24 — Datos de eventos y telemetría

La pregunta es qué se registra de una partida y cómo se usa. La telemetría es el flujo de eventos que el juego emite: posiciones, acciones, daños, compras, muertes. Un juego puede actualizar su estado decenas de veces por segundo, de modo que una partida genera cantidades enormes de registros.

La idea central es que más registros no significan más información independiente. Un ejemplo breve: a sesenta y cuatro actualizaciones por segundo, una partida de cuarenta minutos tiene 153.600 instantes, pero eso no equivale a 153.600 observaciones independientes, porque cada instante depende del anterior.

Lo que cuesta es pasar del evento a la pregunta: qué se quiere medir, a qué escala y con qué unidad de análisis. Esta clase conecta con Datos sintéticos, con Privacidad de jugadores y con Sesgos.

### B59-C25 — Integridad competitiva y antitrampas defensiva

La pregunta es cómo se protege una competición sin entrar en el terreno de la ofensiva. Esta clase adopta un enfoque estrictamente defensivo: qué se puede monitorizar, qué señales merecen revisión, cómo se documenta una investigación y cómo se respetan los derechos de quien es investigado. No se enseña a engañar ni a evadir controles.

La idea central es que detectar anomalías es un problema estadístico con costes asimétricos. Acusar a un inocente es un error grave, y no detectar a un tramposo también lo es. Un ejemplo breve: un umbral estricto reduce las falsas alarmas, pero deja pasar más casos reales.

Lo que cuesta es combinar la estadística con el procedimiento justo. Esta clase conecta con Integridad competitiva y con Auditoría de competiciones, y también con Privacidad de jugadores, porque monitorizar tiene un coste para las personas.

### B59-C26 — Privacidad de jugadores

La pregunta es qué se puede hacer con los datos de las personas que juegan. Un jugador deja rastros: identificador, horarios, contactos, rendimiento, a veces voz o imagen. Esos datos describen a una persona, y su uso tiene límites éticos y, según la jurisdicción, legales.

La idea central es minimizar: recoger solo lo necesario, separar la identidad del análisis y proteger lo que se guarda. Un ejemplo breve: sustituir el nombre del jugador por un código es seudonimización, pero no garantiza el anonimato, porque combinar varios datos puede volver a identificar a alguien.

Lo que cuesta es entender que «datos públicos» no significa «datos sin consecuencias». Esta clase conecta con Datos de eventos y telemetría, con Datos sintéticos y con Protección de menores.

### B59-C27 — Simulaciones de deportes virtuales

La pregunta es cómo se construye un partido virtual que parezca creíble. Un simulador de deporte virtual toma parámetros de equipos ficticios, aplica un modelo de generación de eventos y produce un marcador. A veces se presenta como una retransmisión, con animación incluida.

La idea central es que el resultado procede del modelo y no de una competición real. Un ejemplo breve: si el modelo da 1,6 goles esperados al local y 1,1 al visitante, un cálculo exacto da victoria local con probabilidad cercana al 49 por ciento, empate cerca del 25 y victoria visitante cerca del 26.

Lo que cuesta es no tomar la animación por un hecho deportivo. Esta clase conecta con Simulación, con RNG virtual y con Pruebas de distribución de resultados.

### B59-C28 — Diferencia entre física simulada y RNG

La pregunta es si un resultado sale de reglas físicas simuladas o de un sorteo. En una física simulada, el resultado de una acción depende de posiciones, velocidades y colisiones calculadas por un motor. En un RNG, el resultado se decide sorteando un número y comparándolo con una tabla. Desde fuera pueden parecer iguales.

La idea central es que cambia lo que se puede predecir. Con una física determinista y las mismas condiciones iniciales, el resultado se repite. Con un RNG, se repite solo si se repite la semilla. Un ejemplo breve: una carrera virtual donde el orden final se sortea con una tabla de probabilidades se parece solo en apariencia a una donde cada vehículo avanza según su velocidad simulada.

Lo que cuesta es reconocer cuál de los dos mecanismos está en juego cuando la documentación es escasa. Esta clase conecta con RNG virtual, con Simulaciones de deportes virtuales y con Comparación de dominios.

### B59-C29 — Pruebas de distribución de resultados

La pregunta es cómo se comprueba que un generador reparte los resultados como dice. Una prueba de distribución compara las frecuencias observadas con las esperadas y mide si la diferencia es compatible con el azar. La más conocida para recuentos es la prueba de ji cuadrado.

La idea central es que una desviación pequeña es normal, y que lo que importa es si es mayor de lo que el azar suele producir. Un ejemplo breve: con seiscientas tiradas de un dado de seis caras, se espera cien de cada cara; recuentos de 98, 107, 94, 100, 105 y 96 dan un estadístico de 1,3, muy por debajo del valor crítico de unos 11,07 para cinco grados de libertad al cinco por ciento.

Lo que cuesta es interpretar bien un resultado «no significativo»: no prueba que el generador sea perfecto. Esta clase conecta con RNG virtual y con Auditoría de competiciones.

### B59-C30 — Comparabilidad entre versiones

La pregunta es cuándo se pueden comparar datos de dos versiones de un juego. La comparabilidad exige que lo medido signifique lo mismo en ambos momentos. Si una versión cambia la duración de las partidas o el sistema de puntuación, una columna con el mismo nombre ya no es la misma magnitud.

La idea central es documentar el cambio y decidir si se puede corregir, ajustar o si hay que tratar los datos por separado. Un ejemplo breve: comparar «puntos por partida» entre dos versiones donde se modificó cuántos puntos da un objetivo equivale a comparar dos monedas distintas.

Lo que cuesta es aceptar que a veces no se puede comparar y que la respuesta honesta es decirlo. Esta clase conecta con Parche de juego, con Cambios de parches y deriva y con Comparación de dominios.

### B59-C31 — Protección de menores

La pregunta es qué cuidados exige que haya menores entre los jugadores y los espectadores. Una parte importante del público de los videojuegos es joven, y eso obliga a pensar en privacidad reforzada, en límites de contenido y en separación de cualquier actividad de azar con dinero.

La idea central es que la protección de menores es una exigencia de diseño y no un añadido. Las edades mínimas, los consentimientos y las restricciones varían según el país y la época, por lo que deben verificarse en la norma vigente y no darse por sabidos. Un ejemplo breve: un sistema que recoge datos de rendimiento debe preguntar si alguno de esos datos pertenece a menores y qué tratamiento especial requiere.

Lo que cuesta es evitar dos extremos: ignorar el problema o resolverlo con una casilla de verificación. Esta clase conecta con Privacidad de jugadores, con Licencias de datos y con Auditoría de competiciones.

### B59-C32 — Licencias de datos y propiedad intelectual

La pregunta es qué se puede hacer legalmente con los datos y con el contenido de un juego. Los juegos tienen autores y titulares de derechos. Los datos de partidas pueden estar sujetos a términos de uso, a licencias o a restricciones que impiden redistribuirlos o usarlos con ciertos fines.

La idea central es leer la licencia antes de usar un conjunto de datos y registrar de dónde viene. Un ejemplo breve: un conjunto de datos publicado con una licencia abierta puede permitir su reutilización con atribución, mientras que otro obtenido de un servicio puede prohibir copiarlo de forma masiva.

Lo que cuesta es que «accesible» no equivale a «reutilizable». Esta clase no da asesoría jurídica: enseña a leer las condiciones y a registrar lo que se encuentra. Conecta con Datos sintéticos, que evitan el problema, y con Protección de menores y Auditoría.

### B59-C33 — Sesgos de representación

La pregunta es quién aparece en los datos y quién queda fuera. Los registros de una competición representan a quienes participan, y esa población puede no reflejar a quienes juegan en general. Si ciertos grupos tienen menos acceso, menos visibilidad o menos oportunidades, sus experiencias quedan infrarrepresentadas.

La idea central es que un conjunto de datos describe a su población de origen y no a todo el mundo. Un ejemplo breve: un modelo que predice «talento» con datos de jugadores de un solo tipo de torneo no puede aplicarse sin cautela a otros contextos.

Lo que cuesta es hacer visible la ausencia, porque lo que falta no deja rastro en la tabla. Esta clase conecta con Sesgos, con Datos de eventos y telemetría y con Auditoría de competiciones.

### B59-C34 — Auditoría de competiciones

La pregunta es cómo se revisa de forma ordenada que una competición cumple lo que dice. Una auditoría reúne la normativa, los registros, las pruebas estadísticas y los procedimientos, y comprueba si encajan. Puede ser interna o externa, puntual o continua.

La idea central es que una auditoría produce evidencias, no veredictos mágicos. Hay que definir qué se revisa, con qué criterios, con qué datos y con qué margen de error. Un ejemplo breve: auditar una serie de sorteos virtuales incluye comprobar la distribución, la reproducibilidad con semilla y el control de cambios del software.

Lo que cuesta es documentar de manera que otra persona pueda repetir el trabajo. Esta clase cierra el bloque y conecta con Integridad competitiva, con Pruebas de distribución de resultados, con Protección de menores y con Licencias.

## Conceptos clave paso a paso

Antes de pasar a los ejemplos conviene fijar seis ideas que atraviesan todo el bloque. Cada una se presenta primero con una imagen intuitiva, luego con su definición y por último con su límite.

### Tres orígenes del resultado

Imagina tres máquinas de producir marcadores. La primera tiene dentro a dos equipos de personas. La segunda tiene un programa con un modelo de partido. La tercera tiene un generador de números que decide solo. Desde fuera, las tres muestran un marcador.

La diferencia está en qué puede explicarse. En la primera hay causas: decisiones, entrenamiento, reglas. En la segunda hay un modelo con supuestos escritos. En la tercera hay una distribución declarada y comprobable. La segunda figura del bloque resume esto. El límite de la analogía es que la frontera no siempre es nítida: un videojuego competitivo puede incluir azar interno, como golpes críticos, y una simulación puede usar datos de partidos reales para fijar sus parámetros.

### Azar estructural y azar de ejecución

En cualquier juego hay dos fuentes de variabilidad. El azar estructural es el que el diseño introduce a propósito: un sorteo de cartas, un golpe crítico, un objeto que aparece. El azar de ejecución es el que viene de las personas: un error de puntería, un momento de duda.

Para el análisis importa saber cuál domina. Si domina el estructural, el resultado de una partida dice poco sobre el nivel de quien juega. Si domina el de ejecución, el resultado dice más. Una medida práctica es mirar cuánto cambia el resultado al repetir la misma situación. El límite es que ambos tipos se mezclan y no siempre se pueden separar con los datos disponibles.

### Una serie amplifica la diferencia

Cuando una serie se decide al mejor de varias partidas, la ventaja del equipo más fuerte se hace más visible. Con una probabilidad de ganar cada mapa de 0,55, la probabilidad de ganar una serie al mejor de tres sube a 0,5748 y al mejor de cinco a 0,5931. Cuantas más partidas, menos pesa la suerte de una sola.

Esto no significa que el formato largo sea siempre mejor. Cuesta tiempo, cansancio y dinero de organización. Significa que el formato es una decisión de diseño con consecuencias medibles. El límite del cálculo es que supone partidas independientes con la misma probabilidad, y en la práctica el ánimo o la información acumulada pueden romper esa independencia.

### Deriva y versión

Un videojuego cambia. Cada versión es, en sentido estricto, un experimento distinto. Cuando los datos mezclan versiones, el análisis está mezclando poblaciones diferentes.

La práctica correcta es etiquetar cada registro con su versión, analizar por versión y comparar con cuidado. A veces los cambios son pequeños y se pueden ignorar. A veces son grandes y exigen separar. Cómo decidirlo es una pregunta de método: se compara la distribución antes y después, y se considera el contexto de lo que se modificó. El límite es que algunos cambios no quedan documentados y solo se perciben por sus efectos.

### Pseudoaleatorio, reproducible y auditable

Un generador pseudoaleatorio es una receta determinista. Con la misma semilla produce la misma secuencia. Esa propiedad parece contradecir la idea de azar, pero en realidad es muy útil. Permite repetir un experimento, comprobar un resultado y reconstruir lo ocurrido.

Para que un generador sirva en un entorno serio, además de pasar pruebas estadísticas, su semilla y su estado deben estar protegidos. Si alguien puede adivinar el estado, puede predecir los resultados. Por eso hay generadores pensados para usos criptográficos y otros pensados solo para simulaciones. El límite de las pruebas estadísticas es que detectan ciertos defectos pero nunca demuestran perfección.

### Qué prueba una prueba

Una prueba de hipótesis no responde «¿es justo este sistema?». Responde algo más modesto: «si el sistema fuera exactamente como se declara, ¿qué tan raro sería lo que hemos observado?». Si es muy raro, hay motivo para sospechar. Si no lo es, no hay motivo para concluir que todo está bien, solo que no se ha encontrado evidencia de lo contrario.

Esto conduce a una disciplina: fijar de antemano qué se va a comprobar, con cuántos datos y con qué umbral. Mirar los datos primero y elegir la prueba después facilita encontrar «hallazgos» que son ruido. El límite es que ninguna prueba sustituye a la revisión del procedimiento completo.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Todos los datos son sintéticos o hipotéticos.

### Ejemplo 1: cuánto pesa la suerte en una serie

Un equipo A tiene una probabilidad de 0,55 de ganar cada mapa frente a un equipo B, y se supone que los mapas son independientes. ¿Con qué probabilidad gana una serie al mejor de tres?

Para ganar al mejor de tres hay que sumar dos victorias antes de que el rival las sume. Hay dos maneras: ganar los dos primeros mapas, o ganar dos de los tres perdiendo uno. La probabilidad de ganar dos seguidos es 0,55 por 0,55, que da 0,3025. La de ganar dos de tres con una derrota intermedia es 2 por 0,55 por 0,55 por 0,45, porque la derrota puede ser el primero o el segundo mapa, y eso da 0,27225. La suma es 0,57475, que se redondea a 0,5748.

Para el mejor de cinco, la cuenta es la misma idea con más casos y da 0,5931. Con probabilidad 0,6 por mapa, los resultados son 0,648 al mejor de tres y 0,6826 al mejor de cinco. Con 0,5 la serie queda siempre en 0,5: un formato más largo no puede crear ventaja donde no la hay.

```python
from math import comb
def serie(n, p):
    k = n // 2 + 1
    return sum(comb(k - 1 + j, j) * p**k * (1 - p)**j for j in range(k))
print(round(serie(3, 0.55), 4), round(serie(5, 0.55), 4), round(serie(3, 0.6), 4))
```

### Ejemplo 2: comprobar un dado virtual con ji cuadrado

Un generador virtual debe producir una cara de un dado de seis con la misma probabilidad. Se generan seiscientas tiradas con semilla 59 y se obtienen los recuentos 98, 107, 94, 100, 105 y 96. Lo esperado es cien por cara.

El estadístico de ji cuadrado suma, para cada cara, el cuadrado de la diferencia entre lo observado y lo esperado, dividido entre lo esperado. Las diferencias son menos dos, siete, menos seis, cero, cinco y menos cuatro. Sus cuadrados son 4, 49, 36, 0, 25 y 16, que suman 130. Dividido entre cien, el estadístico vale 1,3.

Con seis caras hay cinco grados de libertad, y el valor crítico al cinco por ciento es aproximadamente 11,07. Como 1,3 es mucho menor, no hay evidencia contra la uniformidad. Contraste: con recuentos 120, 95, 100, 85, 100 y 100 el estadístico es 6,5. Sigue por debajo del crítico, porque con solo seiscientas tiradas una desviación de esa magnitud es compatible con el azar. La prueba tiene poca potencia con pocos datos.

```python
import random
r = random.Random(59)
c = [0]*6
for _ in range(600):
    c[r.randrange(6)] += 1
print(c, sum((x-100)**2/100 for x in c))
```

### Ejemplo 3: ¿cambió realmente la tasa de victoria tras un parche?

Un personaje ganaba el 52 por ciento de las partidas antes de un parche y el 48 por ciento después. Supón mil partidas en cada periodo. La diferencia es de cuatro puntos porcentuales. ¿Es real?

El error típico de la diferencia combina la variabilidad de cada periodo: la raíz de 0,52 por 0,48 entre mil, más 0,48 por 0,52 entre mil, que da aproximadamente 0,0223. Un intervalo aproximado del 95 por ciento para la diferencia es de 0,04 más o menos 1,96 por 0,0223, es decir, de menos 0,004 a 0,084. El intervalo incluye el cero, así que con estos datos no se puede descartar que no haya cambio.

Con la prueba de dos proporciones, el estadístico z vale unos 1,79, por debajo de 1,96. Si en cada periodo hubiera solo cien partidas, z bajaría a 0,57. La lección es que la misma diferencia de cuatro puntos es compatible con el ruido en ambos casos. Para detectar con fiabilidad una diferencia pequeña hacen falta muchas partidas, y además hay que preguntarse si la población que juega el personaje cambió.

```python
from math import sqrt
p1, p2, n = 0.52, 0.48, 1000
se = sqrt(p1*(1-p1)/n + p2*(1-p2)/n)
print(round(se, 4), round((p1-p2)-1.96*se, 3), round((p1-p2)+1.96*se, 3))
```

### Ejemplo 4: un partido virtual con un modelo de goles

Un simulador de fútbol virtual asigna al equipo local una media de 1,6 goles y al visitante una de 1,1. Supone que cada marcador sigue una distribución de Poisson, que describe recuentos de sucesos raros e independientes. ¿Qué distribución de resultados produce?

La probabilidad de que un equipo marque k goles con media m es e elevado a menos m, por m elevado a k, dividido entre k factorial. Se calculan los marcadores posibles y se suman: las celdas donde el local marca más, las del empate y las del visitante. El cálculo exacto da 0,4896 de victoria local, 0,2489 de empate y 0,2615 de victoria visitante, que suman uno.

Una simulación de cien mil partidos con semilla 59 da 0,4914, 0,2492 y 0,2594. Las diferencias de unas pocas milésimas son error de simulación. Este ejemplo muestra que la simulación y el cálculo exacto coinciden cuando el modelo es el mismo. No dice nada sobre si el modelo se parece a un fútbol real: eso es una pregunta aparte, sobre los supuestos.

```python
from math import exp, factorial
pm = lambda m, k: exp(-m) * m**k / factorial(k)
loc = sum(pm(1.6, i) * pm(1.1, j) for i in range(30) for j in range(30) if i > j)
print(round(loc, 4))
```

### Ejemplo 5: de una diferencia de nivel a una probabilidad

El sistema Elo convierte una diferencia de puntuación en una probabilidad esperada. La fórmula es uno dividido entre uno más diez elevado a menos d entre 400, donde d es la diferencia de puntos del favorito sobre el rival. Con ratings de 1600 y 1500, d vale 100. Entonces el exponente es menos 0,25, diez elevado a ese número es 0,5623, y la probabilidad es 1 entre 1,5623, es decir, 0,64.

Con una diferencia de doscientos puntos, la probabilidad pasa a 0,7597. El favorito con cien puntos de ventaja pierde todavía una de cada tres partidas, aproximadamente. Si se combina con el Ejemplo 1, un favorito con 0,64 por mapa gana una serie al mejor de tres con probabilidad algo mayor: 0,64 cuadrado más 2 por 0,64 cuadrado por 0,36, que da 0,4096 más 0,2949, es decir, 0,7045.

Conviene recordar qué es este cálculo: un modelo de valoración con supuestos. Que dos equipos tengan ratings distintos no garantiza que la fórmula describa bien sus partidas, y los números dependen de cómo se haya construido la escala.

```python
p = lambda d: 1 / (1 + 10 ** (-d / 400))
print(round(p(100), 4), round(p(200), 4), round(p(100)**2 * (1 + 2*(1-p(100))), 4))
```

### Ejemplo 6: cuántas partidas hacen falta para una tasa de victoria

Se quiere estimar la tasa de victoria de una estrategia con un margen de error de dos puntos porcentuales al 95 por ciento de confianza. Sin saber la tasa real, se usa el caso más desfavorable, 0,5, que maximiza la variabilidad. El tamaño de muestra es 1,96 al cuadrado, por 0,5 por 0,5, dividido entre 0,02 al cuadrado.

El numerador es 3,8416 por 0,25, que da 0,9604. Dividido entre 0,0004, resulta 2401 partidas. Si el margen aceptado fuera de cinco puntos, bastarían unas 385. La cantidad de datos crece rápido cuando se exige más precisión: reducir el margen a la mitad exige cuatro veces más partidas.

Este cálculo supone partidas independientes y una población fija. Con cambios de parche entre medias, las 2401 partidas deben proceder de la misma versión, o el resultado deja de medir lo que se pretendía.

```python
import math
print(math.ceil(1.96**2 * 0.25 / 0.02**2), math.ceil(1.96**2 * 0.25 / 0.05**2))
```

## Errores frecuentes y malentendidos

El primer malentendido es creer que un porcentaje alto de victorias demuestra superioridad. Sin saber cuántas partidas hay detrás, contra quién y en qué versión, el porcentaje solo es una cifra. Un diez de diez es un cien por cien, pero con diez partidas apenas dice nada.

El segundo es mezclar versiones del juego para ganar tamaño de muestra. Más filas no compensan que sean filas de un juego distinto. Si los datos pertenecen a versiones con cambios relevantes, analízalos por separado o documenta por qué se pueden juntar.

El tercero es promediar sin estratificar. Un promedio global entre mapas, niveles o formatos puede ocultar que el equipo es muy bueno en unos contextos y flojo en otros. Separar antes de promediar es una costumbre sana.

El cuarto es confundir una simulación con una predicción. Un simulador produce lo que su modelo implica. Si el modelo es una caricatura, el resultado lo es también, por muchas repeticiones que se hagan.

El quinto es creer que un resultado no significativo prueba que todo está bien. Una prueba que no detecta diferencia puede carecer de potencia por falta de datos. Ausencia de evidencia no es evidencia de ausencia.

El sexto es pensar que pseudoaleatorio significa manipulable de cualquier manera, o al contrario, que significa seguro. Depende del algoritmo, de cómo se inicializa y de cómo se protege su estado. No hay una respuesta única.

El séptimo es tratar los datos públicos como libres de consecuencias. Que algo sea accesible no significa que se pueda reutilizar con cualquier fin ni que no afecte a las personas que aparecen en ellos.

El octavo es tomar una señal estadística de trampa como una prueba. Un patrón anómalo es motivo de revisión, no de condena. La presunción de inocencia y un procedimiento justo siguen valiendo.

El noveno es olvidar que la elección de mapas y equipos no es aleatoria. Si los participantes eligen donde se sienten fuertes, los datos reflejan esa elección, y compararlos como si fueran un experimento controlado lleva a error.

El décimo es creer que la animación de un partido virtual es un hecho deportivo. Un partido virtual puede mostrar jugadores, comentaristas y repeticiones, y aun así ser solo la visualización de un número generado.

## Glosario bilingüe

- **eSport / esports**: competición organizada de videojuegos con reglas y formato definidos.
- **Reglamento / ruleset**: conjunto de normas que definen cómo se juega y se puntúa una competición.
- **Mapa / map**: escenario de la partida, con geometría y objetivos propios.
- **Parche / patch**: actualización del juego que modifica reglas, equilibrio o contenido.
- **Deriva / drift**: cambio gradual en la distribución de los datos a lo largo del tiempo.
- **Telemetría / telemetry**: registro automático de eventos y mediciones durante una partida.
- **Datos sintéticos / synthetic data**: datos generados por un programa con propiedades controladas.
- **Simulación / simulation**: repetición de un proceso incierto en un programa para estudiar sus resultados.
- **RNG (generador de números aleatorios) / random number generator**: componente que produce valores con apariencia aleatoria.
- **Pseudoaleatorio / pseudorandom**: producido por un algoritmo determinista a partir de una semilla.
- **Semilla / seed**: valor inicial que fija la secuencia de un generador pseudoaleatorio.
- **Ji cuadrado / chi-square**: estadístico que compara frecuencias observadas con esperadas.
- **Grados de libertad / degrees of freedom**: número de valores que pueden variar libremente en un cálculo.
- **Retorno al jugador (RTP) / return to player**: porcentaje teórico de lo apostado que un sistema de azar devuelve a largo plazo; su valor y su publicación dependen del sistema y de la normativa aplicable.
- **Deporte virtual / virtual sport**: partido o carrera generado por un programa y presentado como retransmisión.
- **Integridad competitiva / competitive integrity**: garantía de que el resultado refleja el rendimiento y no una manipulación.
- **Antitrampas / anti-cheat**: conjunto de medidas técnicas y de procedimiento para proteger una competición.
- **Seudonimización / pseudonymization**: sustitución de identificadores directos por códigos, sin garantizar anonimato.
- **Sesgo de representación / representation bias**: distorsión que aparece cuando ciertos grupos están infrarrepresentados en los datos.
- **Auditoría / audit**: revisión sistemática de evidencias frente a criterios declarados.
- **Elo / Elo rating**: sistema de valoración que traduce diferencias de puntuación en probabilidades esperadas.
- **Comparabilidad / comparability**: condición por la que dos medidas significan lo mismo y pueden contrastarse.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás explicar con claridad las diferencias entre una competición humana, una simulación con modelo y un sistema de azar certificado, y decir qué preguntas tienen sentido en cada una. Podrás leer el reglamento de una competición y distinguir las reglas del juego de las del torneo.

Podrás calcular la probabilidad de ganar una serie a partir de la probabilidad de ganar cada partida, y explicar por qué un formato más largo amplifica la ventaja sin crearla. Podrás traducir una diferencia de valoración tipo Elo en una probabilidad y decir qué supuestos lleva.

Podrás decidir cuándo los datos de dos versiones de un juego se pueden comparar y cuándo no, y cuántas partidas hacen falta para estimar una tasa con un margen dado. Podrás plantear una prueba de distribución de resultados, calcularla y explicar qué significa y qué no significa un resultado no significativo.

Podrás construir una pequeña simulación con semilla, explicar por qué es reproducible y señalar sus supuestos. Podrás identificar sesgos de selección, de supervivencia y de representación en un conjunto de datos. Y, sobre todo, podrás formular preguntas sobre integridad, privacidad, protección de menores, licencias y auditoría con una actitud defensiva y respetuosa con las personas.

## El hilo entre las clases

Las veinticuatro clases forman una historia con una sola columna vertebral: pasar de «lo que se ve» a «lo que se puede afirmar». Empieza con el reglamento, que define qué se está midiendo. Los mapas y los equipos añaden las variables que modifican el resultado. El parche recuerda que todo eso vive en una versión concreta.

A partir de ahí el bloque pivota hacia la producción de datos. Los datos sintéticos permiten ensayar sin riesgo. La simulación da el marco para generar partidas imaginarias, y el RNG virtual es su motor. Los sesgos y la integridad vuelven a poner los pies en el suelo, porque obligan a preguntar quién mira, quién elige y quién podría manipular.

La comparación de dominios cierra la primera fase con una síntesis: tres mundos que se parecen en la pantalla y funcionan distinto. La segunda fase recorre cada tema con más profundidad. Los tipos de eSports, los parches y la deriva y la selección de mapas amplían la competición. La telemetría, la privacidad y los menores amplían la mirada sobre las personas. Los deportes virtuales, la física frente al RNG y las pruebas de distribución amplían la simulación. La comparabilidad, las licencias, la representación y la auditoría amplían la mirada crítica.

Hay un hilo más fino. En casi todas las clases aparece la misma pregunta bajo distintos disfraces: ¿qué unidad estamos contando y de qué población procede? Cuando la respuesta es clara, el análisis se vuelve sencillo. Cuando no lo es, conviene detenerse antes de calcular.

## Debates abiertos y límites

Este bloque toca asuntos donde no hay respuestas definitivas, y es honesto dejarlo dicho.

El primero es qué cuenta como deporte. Se discute si una competición de videojuegos es un deporte, y la respuesta depende de qué definición se adopte: esfuerzo físico, habilidad, reglas institucionalizadas, reconocimiento oficial. Para el análisis de datos, la discusión importa menos que las propiedades del juego, pero conviene saber que existe.

El segundo es cuánto azar es aceptable en una competición. Algunos diseños incorporan mucha aleatoriedad para que las partidas sean variadas, y otros la minimizan para premiar la ejecución. No hay un punto correcto: depende de qué se quiera premiar y de qué público se busque.

El tercero es el equilibrio entre vigilancia y privacidad. Detectar trampas con eficacia suele exigir recoger más datos de los jugadores. Cuánto es proporcionado y bajo qué garantías es una discusión ética y legal abierta, cuya respuesta varía entre jurisdicciones.

El cuarto es la frontera entre juego y azar con dinero. Algunos sistemas de videojuegos incluyen elementos de probabilidad con compra, y se debate si deben regularse como juegos de azar. El tratamiento jurídico cambia según el lugar y la fecha, y debe verificarse en fuentes primarias vigentes. Esta guía no toma posición y no ofrece asesoría.

El quinto es hasta dónde llega una auditoría. Ninguna auditoría garantiza la ausencia de manipulación. Reduce la probabilidad de errores no detectados y deja evidencias, pero depende de lo que se le permite ver y del tiempo que se le dedica.

El sexto es el papel de la inteligencia artificial. Los modelos pueden ayudar a detectar anomalías o a generar datos sintéticos, pero ni la inteligencia artificial ni la computación cuántica pueden predecir sorteos genuinamente aleatorios, y sus detecciones de trampas tienen errores que deben medirse y revisarse con personas.

Como límite general, recuerda que los ejemplos de este documento usan modelos simplificados: partidas independientes, probabilidades constantes, goles de Poisson. La realidad rompe esos supuestos con frecuencia. Los modelos sirven para entender y para ensayar métodos, no para dar por cierto lo que pasaría en una competición concreta.

## Cómo estudiar el bloque

Conviene estudiar el bloque en el orden de la tabla de clases, porque cada una se apoya en la anterior. Dedica a cada clase una sesión corta y concentrada, y reserva una sesión final para releer el mapa y la figura de los tres orígenes del resultado.

Un método que funciona bien consta de cuatro pasos. Primero, antes de leer una clase, escribe en una línea qué crees que significa su título. Segundo, estudia la clase y subraya las tres ideas centrales. Tercero, resuelve a mano un ejercicio pequeño. Cuarto, comprueba con un fragmento corto de Python y compara.

Practica con datos sintéticos desde el principio. Genera partidas inventadas con una probabilidad conocida y comprueba que tus métodos la recuperan. Cuando un método falla con datos que tú controlas, sabes que el fallo está en el método. Cuando funciona, ganas confianza para usarlo con datos de procedencia incierta.

Cuando leas una afirmación sobre un juego o un simulador, practica la pregunta triple: de dónde sale el resultado, qué unidad se cuenta y de qué versión y población proceden los datos. Anota las respuestas, aunque sean «no lo sé». Saber qué no sabes es una parte del aprendizaje.

Haz la autoevaluación después de estudiar, nunca antes, y contesta primero por tu cuenta. Si una respuesta te cuesta, vuelve a la clase correspondiente en lugar de leer directamente la solución. Si trabajas en grupo, intercambia preguntas con otra persona y discutan las diferencias de interpretación.

Por último, cuida el ritmo. El bloque mezcla probabilidad, estadística, ética y lectura de normas. No es necesario dominar todo a la vez. Es normal que unas clases fluyan y otras pidan volver tres veces. Lo importante es avanzar con comprensión y no con prisa.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veinticuatro clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Calcula la probabilidad de ganar una serie al mejor de tres con una probabilidad dada por mapa. Calcula un estadístico de ji cuadrado para unos recuentos y decide qué significa. Explica por qué la diferencia de cuatro puntos tras un parche puede ser ruido. Describe en tres frases la diferencia entre física simulada y RNG. Y enumera las preguntas que harías antes de usar un conjunto de datos de jugadores: procedencia, licencia, versión, privacidad y representación.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas. Todas las clases de B59 son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Elo, A., *The Rating of Chessplayers, Past and Present*: obra clásica en la que se expone el sistema de valoración que lleva su apellido. Consulta en línea no verificada de la edición concreta.
- Knuth, D., *The Art of Computer Programming*, volumen 2, «Seminumerical Algorithms»: tratamiento clásico de los generadores de números pseudoaleatorios y de las pruebas estadísticas para ellos. Consulta en línea no verificada de la edición usada.
- Documentación oficial de Python sobre el módulo `random` y sobre el módulo `math`: referencia de los generadores y funciones usados en los ejemplos. Consulta en línea no verificada de la versión empleada.
- Reglamento general de protección de datos de la Unión Europea y normativas equivalentes de otras jurisdicciones: marco de referencia sobre datos personales; el texto vigente y su aplicación deben verificarse en la fuente primaria. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B58 Eventos en vivo](../B58/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B60 Mercados de predicción →](../B60/README.md)**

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
