<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 56 — Deportes: datos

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

**[← B55 Auditoría hípica](../B55/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B57 Modelos deportivos →](../B57/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 56 — Deportes: datos](../../assets/diagramas/bloques/B56.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

El deporte genera datos de todo tipo. Hay marcadores, tiempos, distancias, posiciones, lesiones, fichajes y millones de pequeñas anotaciones sobre quién hizo qué y en qué momento. Este bloque enseña a leer esos datos con cuidado. No enseña a ganar nada ni a pronosticar resultados para apostar. Enseña a entender qué dice realmente una cifra deportiva, qué esconde y qué se puede comparar con otra.

La idea que recorre todo el bloque cabe en una frase: cada deporte tiene reglas, unidades y estructura de datos propias. Un partido de fútbol es una sucesión de eventos en el tiempo. Un partido de tenis es una pirámide de puntos, juegos y sets. Una etapa ciclista se mide en horas, minutos y segundos acumulados. Una prueba de atletismo se resume en una sola marca, y esa marca puede ser un tiempo o una distancia. Si tratas todos esos datos como «números en una hoja de cálculo», acabarás comparando cosas que no son comparables.

Por eso el bloque empieza preguntándose cómo se modela un deporte. La primera decisión es si guardamos solo el resultado final o también la secuencia de eventos que lo produjo. De esa decisión depende casi todo lo demás: qué preguntas podrás contestar, qué errores podrás detectar y cuánta información perderás por el camino. Después recorremos los grandes deportes de equipo y de raqueta, los de carrera y los de combate, siempre con la misma mirada: unidad de medida, estructura temporal y trampas habituales.

La segunda mitad se vuelve más general. Habla de la cobertura desigual del deporte femenino, de los datos de lesiones, que son datos de salud y exigen un trato especial, de las fuentes oficiales y sus licencias, y de cómo poner en común cifras que vienen de temporadas o torneos distintos. Son preguntas de método más que de cálculo, y son las que separan un análisis serio de una tabla bonita.

El bloque encaja en el programa porque casi cualquier asunto de azar e incertidumbre se ilustra bien con ejemplos deportivos. Una temporada es una muestra. Un penalti marcado es un ensayo con dos resultados. Una racha es una pregunta clásica sobre si hay patrón o solo casualidad. Pero antes de modelar nada hay que saber qué es un dato deportivo, de dónde sale y qué significa. De eso trata B56.

Esta guía es un texto de estudio. Explica con calma lo que se estudia en cada clase, cómo se conectan las ideas y qué se espera que domines al final. Los ejemplos numéricos son ficticios o artificiales, y sus cuentas se comprobaron con código antes de escribirse. Cuando mencionemos una regla concreta de un deporte, nos limitaremos a lo que es ampliamente conocido; los reglamentos cambian, y el detalle vigente debe consultarse siempre en la fuente oficial de la competición.

Una advertencia sobre el estado del trabajo. El temario de las diecinueve clases está revisado, pero todavía son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Nada de lo que verás aquí debe leerse como una clase terminada, ni como un contenido que haya pasado una revisión humana independiente.

## Por qué está en ese lugar de la ruta

B56 tiene dos prerrequisitos: [B21](../B21/README.md), que trata la estadística descriptiva, y [B72](../B72/README.md), que trata los datos y su ingeniería. Cada uno aporta una mitad de lo que necesitas.

De la estadística descriptiva traes las herramientas para resumir: media, mediana, dispersión, proporciones y comparaciones razonables. Con ellas puedes decir cuántos puntos por partido anota un jugador o qué tan variable es un equipo. Sin ellas, los datos deportivos son una lista interminable de números sin forma.

De los datos y su ingeniería traes la disciplina para guardarlos, limpiarlos y combinarlos. En deporte esto importa mucho. Los nombres de un mismo jugador se escriben de varias maneras, los equipos cambian de nombre, los partidos se suspenden y se reanudan, y las fuentes se contradicen. Quien no sepa de claves, de tipos de datos y de valores ausentes se pierde enseguida.

Piensa en un cocinero. La estadística descriptiva es saber qué hace cada técnica con un ingrediente. La ingeniería de datos es tener la despensa ordenada. Este bloque es la primera cocina real: ingredientes variados, cada uno con su manera de tratarse y todos con sus defectos.

Hay otra razón de orden. El bloque siguiente, [B57](../B57/README.md), trata los modelos deportivos. Para modelar hace falta primero entender el dato, y de ahí que B56 vaya antes. Un modelo sofisticado montado sobre una variable mal definida es peor que no tener modelo, porque da apariencia de rigor a algo que no la tiene.

Por último, el bloque ocupa un lugar prudente dentro de la zona de deportes y apuestas del programa. Antes de hablar de cualquier modelo aplicado, conviene dejar claro que los datos deportivos tienen límites, sesgos y asuntos éticos. Aprender eso primero protege contra el error más común del analista novato: confiar en una cifra porque tiene muchos decimales.

## Antes de empezar

No necesitas saber de deportes. Si no conoces el béisbol o el cricket, mejor: tendrás que fijarte en la estructura de los datos y no en tus ideas previas sobre el juego. Lo que sí necesitas es lo siguiente.

Primero, soltura con medias, proporciones y gráficos sencillos, que es lo que da B21. Segundo, la idea de que un dato tiene una definición, una fuente y una fecha, que es lo que da B72. Tercero, ganas de preguntarte «¿qué cuenta exactamente esta cifra?» cada vez que veas una.

Tres hábitos te ayudarán durante el bloque. El primero es separar lo que ocurrió de lo que se registró. Un gol ocurre; que se anote en el minuto 43 o en el 44 depende de quien registra. El segundo es apuntar siempre la unidad: segundos, metros, puntos, posesiones, minutos jugados. El tercero es mirar el tamaño de la muestra antes de fiarte de una tasa. Tres aciertos de cuatro intentos y treinta de cuarenta dan la misma proporción, pero no inspiran la misma confianza.

Algunas notas de notación. En el texto usamos la coma decimal. En el código de ejemplo se usa el punto. Cuando aparezca un símbolo, como p para una probabilidad o n para un tamaño de muestra, se explica la primera vez. Los tiempos se escriben en horas, minutos y segundos, y a veces se pasan a segundos para poder sumarlos sin errores.

Por último, una precisión sobre el tono. Los ejemplos deportivos de esta guía son educativos y sus cifras son inventadas para practicar. No son pronósticos, no son recomendaciones de apuesta y no describen a ninguna persona real. Si un día quieres usar datos reales de un torneo, acude a la fuente oficial y lee sus condiciones de uso.

## Mapa del bloque

El bloque tiene diecinueve clases, repartidas en dos fases. La primera, llamada núcleo conceptual, tiene una sola clase: la que describe el conjunto de los deportes olímpicos como gran paisaje de modalidades. La segunda, de profundización y transferencia, reúne las dieciocho restantes. Allí está el modelo de eventos, un recorrido por deportes concretos, los asuntos de cobertura, salud y licencias, y el cierre con la normalización.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  OL[Deportes olímpicos] --> EV[Eventos frente a resultados]
  EV --> FU[Fútbol]
  EV --> BA[Baloncesto]
  EV --> TE[Tenis]
  EV --> BE[Béisbol]
  EV --> HO[Hockey]
  EV --> RU[Rugby]
  EV --> VO[Voleibol]
  EV --> CR[Cricket]
  EV --> AU[Automovilismo]
  EV --> CI[Ciclismo]
  EV --> AT[Atletismo]
  AT --> NA[Natación]
  EV --> CO[Combates]
  FU --> FE[Cobertura femenina]
  CO --> LE[Lesiones y datos sensibles]
  FE --> FO[Fuentes y licencias]
  LE --> FO
  FO --> NO[Normalización]
  BA --> NO
  AT --> NO
```

La primera figura es un mapa visual del bloque. Las clases se agrupan en cuatro familias, que son el panorama y el modelo de datos, los deportes por turnos y por puntos, los deportes de marca y de carrera, y las cuestiones transversales de cobertura, salud y fuentes. Todas confluyen al final en la normalización entre temporadas y torneos, que es la herramienta con la que se ponen en común datos de procedencia distinta.

![Mapa del bloque en cuatro familias de clases que confluyen en la normalización](../../assets/diagrams/B56/01-mapa-del-bloque.svg)

Fíjate en un detalle de la numeración. La primera clase es la C19 y las siguientes van de la C21 a la C38. Es una herencia de la numeración del programa, que se fue reorganizando. No indica dificultad: lo que manda es el orden de estudio que muestra el mapa y la tabla de clases.

La segunda figura es una escalera de niveles de dato. Sirve de columna vertebral del bloque porque responde a una pregunta que se repite en todos los deportes: ¿a qué nivel de detalle estamos guardando lo ocurrido? En el nivel más bajo está el resultado final. Encima, el resumen por periodos. Más arriba, la lista de eventos. En lo más alto, el seguimiento de posiciones en el tiempo. Cada escalón responde preguntas que el anterior no puede.

![Escalera de niveles de dato deportivo, del resultado final al seguimiento continuo](../../assets/diagrams/B56/02-niveles-de-dato.svg)

La escalera te enseña dos cosas. De un nivel alto siempre se puede bajar a uno bajo: con la lista de eventos puedes reconstruir el marcador final. Pero no al revés: con el marcador final no puedes recuperar cuándo se marcó cada gol. Perder un nivel es perder información de forma irreversible. Y, al mismo tiempo, cuanto más arriba subes, más cuesta guardar, validar y entender los datos. Elegir el nivel es una decisión de análisis, no un detalle técnico.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B56-C19 — Deportes olímpicos](B56-C19.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C21 — Modelo de eventos frente a resultados finales](B56-C21.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C22 — Fútbol: estructura temporal y reglas](B56-C22.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C23 — Baloncesto: posesiones y ritmo](B56-C23.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C24 — Tenis: puntos, juegos y sets](B56-C24.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C25 — Béisbol: entradas y estados](B56-C25.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C26 — Hockey y prórrogas](B56-C26.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C27 — Rugby y anotación](B56-C27.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C28 — Voleibol y rotaciones](B56-C28.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C29 — Cricket y formatos](B56-C29.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C30 — Automovilismo y abandonos](B56-C30.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C31 — Ciclismo y etapas](B56-C31.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C32 — Atletismo y marcas](B56-C32.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C33 — Natación y tiempos](B56-C33.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C34 — Combates y categorías](B56-C34.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C35 — Competiciones femeninas y sesgos de cobertura](B56-C35.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C36 — Lesiones y datos sensibles](B56-C36.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C37 — Fuentes oficiales y licencias](B56-C37.md) | 📝 ficha (por desarrollar) | B21, B72 |
| [B56-C38 — Normalización entre temporadas y torneos](B56-C38.md) | 📝 ficha (por desarrollar) | B21, B72 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar. Lo que lees es el temario revisado, no una clase terminada.

### B56-C19 — Deportes olímpicos

La pregunta de esta clase es qué tienen en común, y en qué se diferencian, las cientos de pruebas que reúne un gran evento multideportivo. La idea central es que los deportes olímpicos se agrupan por la forma de medir el éxito. Unos se miden con un cronómetro, otros con una distancia o una altura, otros con un marcador y otros con jueces que puntúan. Esa clasificación decide qué tipo de dato produce cada deporte y qué análisis tiene sentido.

Un ejemplo breve: una prueba de velocidad en pista produce un tiempo, y gana el menor. Un salto produce una distancia, y gana la mayor. Una prueba con jurado produce una nota, que es una opinión organizada y no una medida física. Comparar un tiempo con una nota carece de sentido. Lo que más cuesta es resistir la tentación de poner todas las pruebas en un mismo ranking. El programa de pruebas cambia de una edición a otra, de modo que cualquier lista concreta debe verificarse con la fuente oficial vigente. La clase abre el bloque y se conecta con casi todas las demás.

### B56-C21 — Modelo de eventos frente a resultados finales

Esta clase responde a cómo guardamos un partido: solo con su marcador final o con la lista de todo lo que pasó. La idea central es la escalera de niveles que muestra la segunda figura. Un registro de eventos tiene filas del tipo «minuto, equipo, jugador, tipo de acción», y de él se deduce el resultado. Del resultado no se deduce el registro.

Un ejemplo breve: un partido que acaba 2 a 1 pudo decidirse en el minuto 90 o en el minuto 5, y el marcador no lo dice. Con eventos puedes preguntar cuánto tiempo estuvo cada equipo por delante. Lo que suele costar es la ambigüedad de los eventos: un gol en propia puerta, un gol anulado o un partido suspendido. Hay que decidir de antemano cómo se registra cada caso. La clase prepara el terreno para todas las siguientes, que aplican el modelo a deportes concretos.

### B56-C22 — Fútbol: estructura temporal y reglas

La pregunta es cómo se organiza en el tiempo un partido de fútbol y qué consecuencias tiene para los datos. Un partido tiene dos tiempos y, en muchas competiciones, una prolongación y una tanda de penaltis cuando hace falta un vencedor. La idea central es que el reloj no es continuo: se añade tiempo, y por eso el minuto de un evento puede ser el 45 más dos o el 90 más cuatro.

Un ejemplo breve: un gol en el tiempo añadido del primer tiempo se registra como minuto 45 más algo, y si se guarda como un número entero se confunde con otros goles. Una tanda de penaltis no suma al marcador del partido, aunque decida el avance. Lo que cuesta es separar «resultado del partido» de «resultado de la eliminatoria». La clase se apoya en el modelo de eventos y conecta con la de hockey y prórrogas, que plantea un problema parecido.

### B56-C23 — Baloncesto: posesiones y ritmo

Aquí se responde a por qué en baloncesto se cuentan posesiones y no solo puntos. Un equipo puede anotar más porque juega más rápido, no porque juegue mejor. La idea central es normalizar por posesión: dividir los puntos entre el número de veces que el equipo tuvo el balón. Así se compara la eficiencia con independencia del ritmo.

Un ejemplo breve: dos equipos anotan cien puntos, pero uno los consigue en ochenta posesiones y otro en cien. El primero es más eficiente, aunque el marcador sea igual. Como las posesiones no se observan directamente, se estiman con una fórmula aproximada que usa tiros, rebotes ofensivos, pérdidas y tiros libres. Lo que cuesta es recordar que es una estimación con una convención, no una medida exacta. La clase conecta con la normalización final y con la clase de tenis, donde también se estudia cómo la unidad de juego cambia las comparaciones.

### B56-C24 — Tenis: puntos, juegos y sets

La pregunta es cómo una ventaja pequeña en cada punto se convierte en una ventaja mayor en el partido. El tenis tiene una estructura anidada: los puntos forman juegos, los juegos forman sets y los sets forman el partido. La idea central es que cada nivel amplifica la diferencia de habilidad, y de ahí que el mejor jugador gane casi siempre aunque gane poco más de la mitad de los puntos.

Un ejemplo breve: si quien saca gana el sesenta por ciento de sus puntos, gana alrededor del setenta y cuatro por ciento de sus juegos. Se calcula con una fórmula exacta y lo verás resuelto en los ejemplos guiados. Lo que suele costar es entender por qué los puntos no son independientes y ni siquiera tienen la misma probabilidad en todos los momentos. La clase conecta con probabilidad condicional y con la de voleibol, que también tiene estructura de puntos y sets.

### B56-C25 — Béisbol: entradas y estados

Responde a cómo se describe una situación de béisbol en un instante dado. El juego se divide en entradas, y en cada una hay un número limitado de eliminados y corredores en base. La idea central es el estado: la combinación de corredores y eliminados que resume la situación. Hay ocho configuraciones de bases y tres cifras posibles de eliminados, así que hay veinticuatro estados.

Un ejemplo breve: «un corredor en tercera y un eliminado» es un estado. Se puede preguntar cuántas carreras se anotan, de media, desde cada estado hasta el final de la entrada. Con eso se ve cuánto vale una jugada. Lo que cuesta es pensar en estados y no en jugadas sueltas. La clase conecta con el modelo de eventos, porque cada evento cambia el estado, y con B57, donde los estados se usan en modelos más formales.

### B56-C26 — Hockey y prórrogas

La pregunta es qué hacer con los partidos que no terminan en el tiempo reglamentario. En el hockey, igual que en otros deportes, hay competiciones en las que el empate se rompe con una prolongación y, si hace falta, con otro método. La idea central es que el formato de desempate cambia el significado de «ganar» y de «puntuar», y que varía de una competición a otra.

Un ejemplo breve: un partido que acaba empatado en el tiempo reglamentario y se decide después. Si cuentas goles a favor y en contra, ¿incluyes los de la prolongación? ¿Cuentas la victoria como completa? No hay una respuesta universal: depende de las reglas de la competición, y hay que mirar la normativa vigente. Lo que cuesta es no mezclar competiciones con reglas distintas en una misma tabla. Se conecta con fútbol, donde ocurre algo parecido, y con la clase de normalización.

### B56-C27 — Rugby y anotación

Aquí se estudia cómo un deporte con varias formas de anotar obliga a distinguir tipos de evento. En el rugby se puede anotar con un ensayo, con una transformación posterior, con un golpe de castigo y con otros métodos, y cada uno vale una cantidad distinta de puntos. La idea central es que el marcador es una suma ponderada de eventos de tipos distintos.

Un ejemplo breve: tres ensayos, tres transformaciones y dos golpes de castigo suman veintisiete puntos con los valores habituales del rugby de quince jugadores. Dos equipos pueden tener el mismo marcador con composiciones muy distintas. Además, existen variantes del deporte con valores y reglas diferentes, y hay que verificar cuál se analiza. Lo que cuesta es guardar el tipo de evento y no solo los puntos. La clase conecta con el modelo de eventos y con la de cricket, donde también se mezclan varios modos de sumar.

### B56-C28 — Voleibol y rotaciones

La pregunta es cómo se registra un deporte en el que los jugadores cambian de posición según una regla fija. En el voleibol los jugadores rotan en el campo cada vez que su equipo recupera el saque. La idea central es que la posición de un jugador en un momento es parte del dato, y que los puntos se ganan en cada jugada, con independencia de quién sacaba.

Un ejemplo breve: las estadísticas de un jugador en la zona de ataque no significan lo mismo que las que consigue desde la zona de defensa. Si no se guarda la rotación, se pierde esa distinción. Lo que cuesta es llevar la cuenta de la rotación sin errores. Los sets se ganan al llegar a una cantidad de puntos con una ventaja mínima, y los detalles cambian con la categoría y el reglamento, así que se consultan en la fuente oficial. La clase se conecta con tenis, por la estructura de puntos y sets.

### B56-C29 — Cricket y formatos

Responde a cómo se comparan resultados cuando el mismo deporte se juega en formatos muy distintos. El cricket tiene partidos de varios días, de un día y de pocas horas, y la estructura de los datos cambia con cada formato. La idea central es que una estadística solo tiene sentido dentro de su formato, porque el ritmo y los incentivos son diferentes.

Un ejemplo breve: un promedio de bateo en partidos largos no es comparable con uno de partidos cortos, porque en los segundos el bateador asume más riesgos para anotar rápido. La unidad básica, el lanzamiento, se agrupa en series de seis llamadas overs. Lo que cuesta es la cantidad de vocabulario propio. La clase conecta con rugby, por la variedad de modos de anotar, y con béisbol, por la estructura de turnos.

### B56-C30 — Automovilismo y abandonos

La pregunta es qué hacer con los datos de quienes no terminan. En automovilismo es habitual que un piloto abandone por avería o accidente, y entonces su tiempo final no existe. La idea central es que ese dato ausente no es cero ni se puede ignorar: es un dato censurado, porque sabemos que habría llegado más lejos pero no cuánto.

Un ejemplo breve: si calculas el tiempo medio por vuelta solo con los que terminan, retratas a los que no tuvieron problemas y no a toda la parrilla. Se introduce la idea de estado final, que puede ser «terminó», «abandonó» o «descalificado». Lo que cuesta es resistir la tentación de borrar las filas incompletas. La clase conecta con ciclismo, que tiene abandonos de etapa, y con la de lesiones, porque algunos abandonos son médicos y entonces el dato se vuelve sensible.

### B56-C31 — Ciclismo y etapas

Aquí se estudia cómo se acumulan los resultados de varias jornadas. En una carrera por etapas, la clasificación general suma los tiempos de cada etapa, y quien tiene el menor total va primero. La idea central es que hay dos objetos distintos: el resultado de cada etapa y la clasificación acumulada. Confundirlos produce errores.

Un ejemplo breve: tres etapas de cuatro horas doce minutos treinta segundos, tres horas cincuenta y ocho minutos cuarenta y un segundos y cinco horas dos minutos nueve segundos suman trece horas, trece minutos y veinte segundos. Al sumar tiempos conviene pasarlos a segundos. Existen bonificaciones y penalizaciones que alteran la suma y varían según la carrera. Lo que cuesta es el manejo de formatos de hora y la gestión de quienes abandonan. La clase conecta con atletismo, por el cronómetro, y con automovilismo, por los abandonos.

### B56-C32 — Atletismo y marcas

La pregunta es cómo se guarda y se compara una marca individual. Una marca puede ser un tiempo, donde menos es mejor, o una distancia o altura, donde más es mejor. La idea central es que el sentido de la mejora cambia según la prueba, y que cada marca viene con condiciones: viento, altitud, tipo de cronometraje y si es homologable.

Un ejemplo breve: una marca lograda con viento muy a favor en una prueba de velocidad puede no ser válida como récord, aunque sea el tiempo más rápido que se haya visto. Los datos deben incluir esa condición. Lo que cuesta es tratar tiempos y distancias en la misma tabla sin invertir el criterio de orden. La clase conecta con natación, que también es de cronómetro, y con la normalización de marcas entre épocas.

### B56-C33 — Natación y tiempos

Responde a cómo se interpretan tiempos que difieren en centésimas. La natación se mide con una precisión muy fina, y las diferencias entre primero y segundo pueden ser mínimas. La idea central es que la precisión del instrumento marca cuánto significan esas diferencias, y que redondear o no redondear puede cambiar un empate.

Un ejemplo breve: un tiempo de cincuenta segundos en cien metros equivale a una velocidad media de dos metros por segundo, y uno de cuarenta y siete segundos con cincuenta y ocho centésimas es algo más de dos coma cien. La diferencia es de dos segundos con cuarenta y dos centésimas. Lo que cuesta es mantener el mismo número de decimales al comparar. También se estudian las especialidades, las distancias y el tipo de piscina, que cambian el dato. La clase conecta con atletismo y con el redondeo que se vio en B01.

### B56-C34 — Combates y categorías

La pregunta es cómo se estructuran los datos en deportes de combate. Aquí hay dos asuntos propios. El primero son las categorías de peso, que definen contra quién se compite. El segundo es la forma de decidir un combate, que puede ser por puntuación de jueces, por una finalización o por una decisión arbitral. La idea central es que el método de victoria es un dato tan importante como el ganador.

Un ejemplo breve: dos deportistas con el mismo récord de victorias pueden haber ganado de formas muy distintas. Los combates se enfrentan además a una cuestión de muestra: cada deportista pelea pocas veces al año, de modo que sus estadísticas se apoyan en pocos datos. Lo que cuesta es no comparar entre categorías distintas. La clase conecta con la de competiciones femeninas, porque la cobertura de datos varía, y con la de lesiones.

### B56-C35 — Competiciones femeninas y sesgos de cobertura

Esta clase responde a por qué hay menos datos de algunas competiciones y qué efecto tiene. Muchas competiciones femeninas han tenido menos cobertura, menos seguimiento y menos historial publicado. La idea central es que la ausencia de datos no es neutra: condiciona qué se puede analizar y puede llevar a conclusiones erróneas si se interpreta como ausencia de fenómeno.

Un ejemplo breve: si un deporte tiene registros detallados de eventos para una competición y solo resultados finales para otra, no se pueden hacer los mismos análisis en ambas, y comparar sus estadísticas sin decirlo es engañoso. Se estudia cómo documentar la cobertura y cómo evitar extraer conclusiones sobre grupos a partir de datos desiguales. Lo que cuesta es la tentación de ignorar la diferencia. La clase conecta con fuentes oficiales y con normalización.

### B56-C36 — Lesiones y datos sensibles

La pregunta es cómo se trata la información sobre la salud de personas concretas. Un dato de lesión es un dato de salud y, en muchas jurisdicciones, recibe una protección especial. La idea central es que no todo dato que se puede obtener se puede usar, y que el análisis debe tener un propósito legítimo y respetar la privacidad.

Un ejemplo breve: un análisis agregado de cuántas lesiones hay por cada mil horas de juego es útil y poco invasivo. Una tabla que vincula nombres con diagnósticos es otra cosa. Se estudian la anonimización, la agregación y los riesgos de reidentificar a alguien en un grupo pequeño. Las normas concretas dependen de la jurisdicción y de la fecha, y deben consultarse en su texto vigente. Lo que cuesta es el equilibrio entre utilidad y privacidad. La clase conecta con combates y automovilismo, donde las lesiones son un tema frecuente.

### B56-C37 — Fuentes oficiales y licencias

Responde a dónde se obtienen datos deportivos y bajo qué condiciones se pueden usar. Las federaciones, las ligas y los organismos organizadores publican resultados, pero cada uno fija sus términos. La idea central es que tener acceso a un dato no equivale a tener permiso para reutilizarlo o redistribuirlo, y que la fuente oficial manda cuando hay contradicción.

Un ejemplo breve: dos portales ofrecen resultados distintos del mismo partido. Se prefiere la fuente primaria y se anota la fecha de consulta. Se estudia cómo leer una licencia, qué es una cita razonable y cómo registrar la procedencia de cada dato. En este programa se trabaja con datos sintéticos o públicos autorizados. Lo que cuesta es leer los términos con atención. La clase conecta con todas las demás, porque todo análisis parte de una fuente, y con ingeniería de datos de B72.

### B56-C38 — Normalización entre temporadas y torneos

La pregunta es cómo comparar cifras que vienen de contextos distintos. Un jugador que anota mucho en una época de juego muy ofensivo no es necesariamente mejor que otro que anota menos en una época defensiva. La idea central es expresar cada cifra relativa a su contexto, por ejemplo con tasas por unidad de juego o con puntuaciones tipificadas, que miden cuántas desviaciones típicas se aleja un valor de la media de su grupo.

Un ejemplo breve: veinticinco puntos por partido en una temporada con media de veinte y desviación de cuatro equivalen a una puntuación tipificada de uno coma veinticinco. Veintidós puntos en otra con media de quince y desviación de tres equivalen a dos coma treinta y tres. Lo que cuesta es entender qué supuestos esconde la comparación. La clase cierra el bloque y reúne las ideas de todas las anteriores.

## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las diecinueve clases. Conviene entenderlas bien porque, una vez que las tienes, cada deporte nuevo es una variación sobre ellas.

### El nivel de detalle del dato

Todo dato deportivo vive en algún escalón de la escalera de la segunda figura. El escalón más bajo es el resultado final: «2 a 1». Encima está el resumen por periodos, como los parciales de cada set. Más arriba está el registro de eventos, con una fila por cada gol, falta, punto o cambio. Y en lo más alto está el seguimiento continuo, donde se guarda la posición de cada jugador muchas veces por segundo.

La regla práctica es sencilla: puedes bajar de escalón, pero no subir. Con los eventos reconstruyes el marcador. Con el marcador no reconstruyes los eventos. Esa asimetría es la razón de que los equipos que quieren analizar a fondo guarden lo más detallado que puedan pagar.

Una analogía útil es la de una película y su sinopsis. La sinopsis cabe en dos líneas, y la película entera cabe en dos horas. De la película puedes escribir la sinopsis, pero de la sinopsis no puedes reconstruir la película. El límite de la analogía es que, en los datos deportivos, cada escalón intermedio tiene además su propia calidad: un registro de eventos puede estar incompleto o mal anotado, y entonces ya no basta para bajar al marcador sin errores.

### La unidad de juego

Cada deporte tiene una unidad natural en la que se cuentan las cosas. En baloncesto es la posesión, en béisbol es el turno de bateo, en tenis es el punto, en cricket es el lanzamiento y en atletismo es la prueba. Dos cifras solo se comparan bien si están referidas a la misma unidad.

Por eso se habla de tasas. «Puntos por partido» depende de cuántas posesiones tiene un partido. «Puntos por posesión» no. Elegir bien el denominador es la mitad del análisis. Dividir siempre por el partido es cómodo, pero puede esconder diferencias de ritmo, de minutos jugados o de oportunidades.

Una buena pregunta de control es esta: si el equipo jugara el doble de rápido, ¿cambiaría mi cifra aunque jugara igual de bien? Si la respuesta es sí, tu cifra mezcla calidad con ritmo y conviene reexpresarla por unidad de juego.

### El dato que falta

En los datos deportivos faltan cosas, y casi nunca faltan al azar. Quien abandona una carrera no deja un hueco aleatorio: deja un hueco que dice algo. Un partido suspendido no se puede tratar como un partido de cero minutos. Una competición sin cobertura detallada no es una competición sin fenómenos.

Hay tres preguntas que conviene hacerse ante un valor ausente. La primera es por qué falta. La segunda es si la razón se relaciona con lo que quieres medir. La tercera es qué pasa con tu conclusión si lo ignoras. Si quitas a los pilotos que abandonaron, tu tiempo medio por vuelta describe a los pilotos sin problemas, y eso no es la parrilla completa.

Este fenómeno se llama datos censurados cuando sabemos que el valor existiría, pero no lo observamos. No se resuelve con un truco único. Se resuelve declarando qué se hizo con los ausentes, de modo que quien lea tu análisis pueda juzgar si le convence.

### El tamaño de muestra

Una tasa sin su tamaño de muestra es una frase a medias. Tres aciertos de cuatro intentos son una proporción de 0,75, igual que treinta de cuarenta. Pero con cuatro intentos, un solo fallo más o menos mueve la cifra veinticinco puntos. Con cuarenta, la mueve poco más de dos.

Una medida sencilla de esa incertidumbre es el error estándar de una proporción. Se calcula con la raíz cuadrada de p por uno menos p, dividido entre n. Aquí p es la proporción observada y n el número de intentos. Con p igual a 0,75, el resultado es unos 0,22 si n es 4, y unos 0,07 si n es 40. Es una aproximación y falla cuando n es muy pequeño, pero sirve para desconfiar a tiempo.

El peligro típico es el de los listados de «mejores». Si ordenas jugadores por porcentaje de acierto sin exigir un mínimo de intentos, los primeros puestos los ocupan quienes tuvieron pocas oportunidades y fueron perfectos. Exigir un mínimo es una decisión de método que debe declararse.

### La normalización

Normalizar es expresar una cifra relativa a su contexto para que pueda compararse con otra. Hay tres herramientas básicas. La primera es la tasa por unidad, como puntos por posesión o goles por noventa minutos. La segunda es el porcentaje respecto a la media del grupo. La tercera es la puntuación tipificada, que se calcula restando la media del grupo y dividiendo entre su desviación típica.

La puntuación tipificada, que a veces se llama z, responde a la pregunta «¿cuántas desviaciones típicas por encima o por debajo de la media está este valor?». Un valor de cero es exactamente la media, uno es una desviación por encima y menos uno una por debajo. Es una cifra sin unidades, y por eso permite comparar cosas de escalas distintas.

Hay un límite que conviene recordar siempre. Normalizar no demuestra que dos cosas sean equivalentes. Solo las coloca en una escala común. Si los grupos de referencia son muy diferentes en tamaño o en forma de la distribución, la comparación sigue siendo discutible, y hay que decirlo.

### La procedencia y la licencia

Todo dato tiene un origen y unas condiciones de uso. Anotar de dónde sale, cuándo se consultó y con qué licencia se publica es parte del dato, no un adorno administrativo. Cuando dos fuentes se contradicen, la regla razonable es preferir la fuente primaria, la que organiza la competición, y registrar la discrepancia.

La licencia decide qué puedes hacer con el dato. Algunos se publican para consulta y no para redistribución. Otros permiten reutilización con atribución. Un dato que es técnicamente fácil de descargar no es por ello libre de uso. En este programa se trabaja con datos sintéticos o públicos autorizados, y esa es una buena costumbre general.

### Lo que ocurre frente a lo que se registra

Un gol ocurre en un instante, pero alguien lo anota con un minuto, un autor y una categoría. Entre el hecho y el registro hay una persona, un criterio y a veces un reglamento. Por eso dos fuentes pueden anotar el mismo partido de forma diferente sin que ninguna mienta. Un gol en el que el balón rebota en un defensor puede asignarse al atacante o al defensor según el criterio.

Esta distinción te protege de un error ingenuo: tratar el registro como si fuera la realidad. Cuando analices, pregunta quién anotó, con qué criterio y con qué margen de error. Un buen analista no deja de usar los datos por ello; los usa sabiendo cuánto pesan.

## Ejemplos guiados

Las cifras de estos ejemplos son ficticias y sus cuentas se comprobaron con código antes de escribirlas. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: reconstruir un marcador desde los eventos

Un partido ficticio entre Rojo y Azul tiene este registro de eventos. La columna «equipo» indica el equipo del jugador que realiza la acción.

| Minuto | Equipo | Evento |
|---|---|---|
| 12 | Rojo | gol |
| 38 | Azul | gol |
| 47 | Rojo | gol anulado |
| 61 | Rojo | gol en propia puerta |
| 88 | Rojo | gol |

Queremos el marcador y el tiempo que cada equipo estuvo por delante. Primero hay que decidir qué cuenta. El gol anulado no cuenta. El gol en propia puerta lo marca un jugador de Rojo, pero suma al rival, es decir, a Azul. Con esa regla, Rojo suma los goles de los minutos 12 y 88, que son dos. Azul suma el del minuto 38 y el de propia puerta del 61, que son otros dos. El marcador final es 2 a 2.

Ahora el tiempo, suponiendo que el partido dura 90 minutos y sin tiempo añadido. De 0 a 12 el marcador es 0 a 0, que son 12 minutos de empate. De 12 a 38 va por delante Rojo, 26 minutos. De 38 a 61 hay empate a 1, otros 23 minutos. De 61 a 88 va por delante Azul, 27 minutos. De 88 a 90 hay empate a 2, dos minutos más. El empate dura en total 12 más 23 más 2, que son 37 minutos. Comprobamos: 26 más 37 más 27 suman 90.

Nota lo que acabamos de lograr: dos equipos con el mismo marcador 2 a 2 pasaron un tiempo muy distinto por delante, algo que el resultado final no revela. Esa es la ventaja del nivel de eventos. Y fíjate también en la trampa: si el registro guardara solo el equipo del jugador y no distinguiera la propia puerta, el marcador saldría 3 a 1 a favor de Rojo, un error serio.

```python
ev=[(12,'Rojo','gol'),(38,'Azul','gol'),(47,'Rojo','gol anulado'),(61,'Rojo','propia puerta'),(88,'Rojo','gol')]
s={'Rojo':0,'Azul':0}
for m,eq,tp in ev:
    if tp=='gol': s[eq]+=1
    elif tp=='propia puerta': s['Azul' if eq=='Rojo' else 'Rojo']+=1
print(s)  # {'Rojo': 2, 'Azul': 2}
```

### Ejemplo 2: posesiones y eficiencia en baloncesto

Un equipo ficticio lanza 88 tiros de campo, captura 10 rebotes ofensivos, pierde el balón 13 veces y lanza 22 tiros libres. Anota 104 puntos. Una fórmula de uso extendido para estimar las posesiones es esta: tiros de campo menos rebotes ofensivos más pérdidas más 0,44 por los tiros libres. El número 0,44 es una convención que tiene en cuenta que no todos los tiros libres cierran una posesión. Es una estimación, no una medida.

Paso 1: 88 menos 10 da 78. Paso 2: 78 más 13 da 91. Paso 3: 0,44 por 22 es 9,68. Paso 4: 91 más 9,68 da 100,68 posesiones estimadas. Paso 5: la eficiencia por cien posesiones es 104 dividido entre 100,68, por cien, es decir, unos 103,3 puntos.

¿Qué aprendemos? Que el equipo anotó algo más de un punto por posesión. Si otro equipo anotó los mismos 104 puntos en solo 90 posesiones, su eficiencia sería de unos 115,6, claramente mayor, aunque el marcador sea idéntico. Esa diferencia solo se ve al normalizar por posesión.

```python
fga,oreb,tov,fta,pts=88,10,13,22,104
poss=fga-oreb+tov+0.44*fta
print(round(poss,2), round(100*pts/poss,1))  # 100.68 103.3
```

### Ejemplo 3: de ganar puntos a ganar juegos en tenis

Supón que quien saca gana cada punto con probabilidad p igual a 0,6, y que los puntos son independientes entre sí. Es una simplificación fuerte, pero permite ver el mecanismo. Para ganar un juego hay que llegar a cuatro puntos con al menos dos de ventaja. Sea q igual a uno menos p, la probabilidad de perder el punto.

Hay dos formas de ganar. La primera es ganar el juego sin pasar por la igualdad a 40. Eso ocurre si se ganan cuatro puntos y el rival gana cero, uno o dos. La probabilidad es p a la cuarta, por la suma de uno, cuatro q y diez q al cuadrado. La segunda forma pasa por la igualdad, que sucede cuando ambos llegan a tres puntos. Esa probabilidad es veinte por p al cubo por q al cubo. Desde la igualdad, ganar el juego equivale a ganar dos puntos seguidos antes que el rival, y eso tiene probabilidad p al cuadrado dividido entre la suma de p al cuadrado y q al cuadrado.

Con p igual a 0,6 y q igual a 0,4, la primera parte es 0,1296 por la suma de uno, 1,6 y 1,6, es decir, 0,1296 por 4,2, que da 0,54432. La probabilidad de llegar a la igualdad es veinte por 0,216 por 0,064, que es 0,27648. Y desde la igualdad se gana con probabilidad 0,36 dividido entre 0,52, es decir, 0,6923. El producto es 0,1914. Sumando 0,5443 y 0,1914 se obtiene 0,7357.

El resultado es que quien gana el 60 % de los puntos gana alrededor del 73,6 % de los juegos. Para otros valores, una tabla rápida: con p igual a 0,5 sale 0,5; con 0,55, 0,623; con 0,65, 0,830. Una ventaja moderada en cada punto se amplifica porque ganar un juego exige ganar varias veces seguidas. El modelo ignora la fatiga, el viento y la presión, que rompen la independencia, y por eso es un ejercicio para entender el mecanismo, no un pronóstico.

```python
def juego(p):
    q=1-p
    return p**4*(1+4*q+10*q**2)+20*p**3*q**3*p**2/(p**2+q**2)
print([round(juego(p),4) for p in (0.5,0.55,0.6,0.65)])  # [0.5, 0.6231, 0.7357, 0.8296]
```

### Ejemplo 4: sumar etapas de una carrera

Un corredor ficticio completa tres etapas con estos tiempos: 4 h 12 min 30 s, 3 h 58 min 41 s y 5 h 2 min 9 s. Queremos su tiempo total en la clasificación general, sin bonificaciones.

Lo más seguro es pasar todo a segundos. La primera etapa son 4 por 3.600 más 12 por 60 más 30, que da 15.150 segundos. La segunda son 3 por 3.600 más 58 por 60 más 41, es decir, 14.321 segundos. La tercera son 5 por 3.600 más 2 por 60 más 9, es decir, 18.129 segundos. La suma es 47.600 segundos.

Para volver al formato de reloj, dividimos entre 3.600: caben 13 horas y sobran 800 segundos. Esos 800 son 13 minutos y 20 segundos. El total es 13 h 13 min 20 s. Si se hubiera sumado columna a columna, sería fácil olvidar que 60 segundos hacen un minuto y 60 minutos una hora, y equivocarse en una unidad.

Un detalle de método: en una carrera real habría que considerar las bonificaciones y las penalizaciones que fije el reglamento, y cómo se tratan los tiempos de los grupos que llegan juntos. Todo eso se verifica en las normas de la carrera concreta.

```python
t=[4*3600+12*60+30, 3*3600+58*60+41, 5*3600+2*60+9]
tot=sum(t); print(tot, tot//3600, (tot%3600)//60, tot%60)  # 47600 13 13 20
```

### Ejemplo 5: comparar dos temporadas con una puntuación tipificada

Un jugador A anota 25 puntos por partido en una temporada en la que la media de la liga es 20 con desviación típica 4. Un jugador B anota 22 en otra temporada con media 15 y desviación 3. ¿Quién destaca más respecto a su época?

Para A: 25 menos 20 son 5, y 5 dividido entre 4 da 1,25. Para B: 22 menos 15 son 7, y 7 dividido entre 3 da 2,33. En términos relativos, B se aleja más de la media de su época. Con cifras brutas A parece mejor, y con cifras normalizadas parece lo contrario.

Antes de celebrar, las objeciones. Las medias de cada temporada dependen de quién entra en el cálculo: ¿todos los jugadores, o solo los que jugaron un mínimo de partidos? Las dos distribuciones pueden tener formas distintas. Y la puntuación tipificada no mide el valor del jugador, solo su posición dentro de su grupo. Por eso, la conclusión honesta es que B destaca más por esta vara de medir, y no que B sea mejor jugador.

### Ejemplo 6: dos tasas iguales, dos confianzas distintas

Una jugadora ficticia acierta 3 de 4 lanzamientos, y otra acierta 30 de 40. Ambas tienen una proporción de 0,75. Pero ¿merecen la misma confianza?

Calculamos el error estándar aproximado de cada proporción: la raíz cuadrada de 0,75 por 0,25 dividido entre n. Para n igual a 4, el valor es 0,2165. Para n igual a 40, es 0,0685. La primera es más de tres veces mayor. Con el margen aproximado de dos errores estándar, la primera tendría una proporción real compatible con valores entre 0,32 y más de uno, que no tiene sentido, lo cual avisa de que la aproximación falla con muestras tan pequeñas. La segunda queda aproximadamente entre 0,61 y 0,89.

La conclusión práctica es modesta pero valiosa: no ordenes jugadoras por porcentaje sin mirar cuántos intentos hay detrás, y no uses esta aproximación cuando n es muy pequeño. Mejor exigir un mínimo de intentos y declararlo.

```python
import math
for n in (4,40): print(n, round(math.sqrt(0.75*0.25/n),4))  # 4 0.2165 / 40 0.0685
```

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten al trabajar con datos deportivos. Conocerlos de antemano ahorra muchas horas de depuración.

**Comparar sin la misma unidad.** Es el error más común. Comparar puntos por partido de dos equipos con ritmos muy distintos, o goles totales de jugadores con minutos muy distintos, mezcla rendimiento con oportunidad. Antes de comparar, pregunta por la unidad de juego y, si no coincide, normaliza.

**Creer que el resultado final lo dice todo.** Dos partidos con el mismo marcador pueden haber sido muy diferentes. Un resultado ajustado puede esconder un dominio claro, y uno amplio puede deberse a un par de jugadas. El resultado es un resumen, y como todo resumen pierde información.

**Ordenar por una tasa sin mirar la muestra.** Quien lanza una sola vez y acierta tiene un cien por cien. Si el listado no exige un mínimo de intentos, los primeros puestos serán de quienes casi no jugaron. Declara siempre el mínimo que usas.

**Borrar a quienes no terminan.** Los abandonos, las descalificaciones y los partidos suspendidos no son ruido. Quitar esas filas sin decirlo cambia la población que describes. Si decides excluirlas, dilo y explica qué cambia en la conclusión.

**Sumar tiempos columna a columna.** Con horas, minutos y segundos es fácil equivocarse al acarrear. Pasar a segundos, sumar y volver al formato de reloj es más seguro y se puede comprobar con código.

**Invertir el criterio de orden.** En las pruebas de cronómetro gana el menor valor, y en las de distancia, el mayor. Un orden automático en una hoja de cálculo mezcla ambos criterios si no se piensa. Anota siempre el sentido de la mejora de cada variable.

**Tratar una convención como una medida.** Las posesiones en baloncesto se estiman con una fórmula. Un gol dudoso se asigna con un criterio. Una distancia se redondea a la unidad que fije el reglamento. Son decisiones razonables, pero no son hechos de la naturaleza, y otro analista podría decidir distinto.

**Dar por universal una regla.** La duración de un periodo, la forma de desempatar, el valor de un tipo de anotación o el programa de pruebas de una edición cambian según el deporte, la categoría, la competición y la fecha. No des por válida una regla porque la recuerdas de otra competición. Consulta el reglamento vigente.

**Pensar que más datos significan mejores conclusiones.** Un seguimiento continuo de posiciones no arregla un mal planteamiento de la pregunta. Los datos abundantes con una variable mal definida solo producen errores más precisos.

**Interpretar la ausencia de datos como ausencia de fenómeno.** Si una competición tiene menos cobertura, no se puede concluir que pase menos en ella. Se puede concluir que se sabe menos. Esa diferencia importa mucho al comparar competiciones masculinas y femeninas.

**Publicar datos de salud sin pensar en las personas.** Una tabla con nombres y lesiones puede dañar a alguien. Agrega, anonimiza y comprueba que un grupo pequeño no permite reconocer a un individuo. Y recuerda que las normas aplicables dependen de la jurisdicción y de la fecha.

**Usar un dato solo porque se puede descargar.** Que un portal permita bajar una tabla no significa que su licencia autorice reutilizarla o redistribuirla. Lee las condiciones y registra la procedencia.

**Confundir una puntuación tipificada con valor.** Que alguien esté a dos desviaciones típicas de la media de su grupo habla de su posición en ese grupo, no de su calidad absoluta ni de su futuro. Es una comparación relativa con supuestos.

**Esperar patrones donde hay azar.** Las rachas, buenas o malas, aparecen también en secuencias puramente aleatorias, y los humanos tendemos a ver intención donde no la hay. Antes de explicar una racha, pregunta cuánta variación habría esperable solo por casualidad.

## Glosario bilingüe

- **Evento / event**: acción registrada en un instante concreto de un partido, como un gol o una falta.
- **Resultado final / final result**: marcador o clasificación con que termina una competición o un partido.
- **Posesión / possession**: periodo en que un equipo controla el balón hasta que lo cede o anota.
- **Ritmo de juego / pace**: número de posesiones o de acciones por unidad de tiempo.
- **Eficiencia / efficiency**: puntos obtenidos por unidad de juego, por ejemplo por cien posesiones.
- **Estado / state**: combinación de condiciones que resume una situación, como corredores y eliminados en béisbol.
- **Tiempo añadido / stoppage time**: minutos extra que se juegan por las interrupciones.
- **Prórroga / extra time**: periodo adicional para desempatar, según las reglas de la competición.
- **Desempate / tiebreaker**: método para decidir un vencedor cuando hay igualdad.
- **Dato censurado / censored data**: valor que existe pero no se observa, como el tiempo de quien abandona.
- **Abandono / did not finish**: situación de quien no completa la prueba.
- **Clasificación general / general classification**: orden acumulado a lo largo de varias etapas.
- **Marca / mark or performance**: resultado individual en una prueba, de tiempo o de distancia.
- **Categoría / category or class**: división por peso, edad o sexo que decide contra quién se compite.
- **Cobertura / coverage**: grado en que una competición está registrada y publicada.
- **Dato sensible / sensitive data**: información personal, como la de salud, que exige una protección especial.
- **Anonimización / anonymization**: tratamiento que impide identificar a una persona en los datos.
- **Licencia / licence**: condiciones bajo las que se puede usar un dato o una obra.
- **Fuente primaria / primary source**: origen oficial del dato, como el organizador de la competición.
- **Procedencia / provenance**: origen y recorrido de un dato antes de llegar a ti.
- **Normalización / normalization**: expresión de una cifra relativa a su contexto para poder compararla.
- **Puntuación tipificada / z-score**: distancia de un valor a la media, medida en desviaciones típicas.
- **Tasa por unidad / rate per unit**: cantidad dividida entre una unidad de juego o de tiempo.
- **Error estándar / standard error**: medida aproximada de la incertidumbre de una cifra calculada con una muestra.
- **Tamaño de muestra / sample size**: número de observaciones detrás de una cifra.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás describir un deporte como una estructura de datos: cuál es su unidad de juego, cómo se divide en el tiempo y qué eventos lo componen. Podrás elegir el nivel de detalle con que conviene guardarlo y explicar qué se pierde al bajar de escalón.

Podrás reconstruir un marcador a partir de una lista de eventos, incluyendo los casos incómodos como el gol anulado, el gol en propia puerta o el partido que se decide en una prolongación. Podrás calcular tasas por unidad de juego, como puntos por cien posesiones o goles por noventa minutos, y explicar por qué son más comparables que las cifras brutas.

Podrás sumar tiempos de varias etapas sin errores, interpretar diferencias de centésimas con criterio y manejar marcas de tiempo y de distancia sin invertir el sentido de la mejora. Podrás explicar cómo una pequeña ventaja por punto se transforma en una ventaja mayor por juego y calcularla en un modelo sencillo.

Podrás reconocer datos ausentes y censurados, justificar qué se hace con ellos y avisar de lo que cambia en la conclusión. Podrás desconfiar de una tasa con poca muestra y exigir un mínimo de intentos.

Podrás hablar con prudencia de cobertura desigual, de datos de salud y de licencias. Y, por encima de todo, podrás comparar cifras de épocas y torneos distintos con una normalización explícita, diciendo con honestidad qué supone y qué no prueba.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con el panorama de los deportes olímpicos, que enseña la primera clasificación útil: no todos los deportes se miden igual. Unos producen un tiempo, otros una distancia, otros un marcador y otros una nota de jurado.

De ahí nace la pregunta del modelo de eventos. Si cada deporte produce cosas distintas, ¿cómo se guarda lo ocurrido? La escalera de niveles responde que hay varias respuestas, cada una con su coste y su alcance. Todo lo que sigue aplica esa idea a un deporte concreto.

En el fútbol y el hockey aparece el reloj y sus prolongaciones. En el baloncesto aparece la posesión como unidad de juego. En el tenis, el voleibol y el cricket aparece la estructura anidada y la variedad de formatos. En el béisbol aparecen los estados, y en el rugby, los tipos de anotación. Son seis maneras de ver que la unidad de juego manda.

Los deportes de marca y de carrera, que son el automovilismo, el ciclismo, el atletismo y la natación, añaden otras tres preocupaciones: la acumulación de resultados por etapas, el cronómetro con su precisión y los abandonos como dato censurado. Los combates añaden categorías y método de victoria.

Después el bloque cambia de registro y se vuelve más general. La cobertura desigual enseña que los datos no caen del cielo. Los datos de lesiones enseñan que algunos datos tienen personas detrás. Las fuentes y licencias enseñan que cada dato tiene dueño y condiciones.

La última clase reúne todo. Normalizar entre temporadas y torneos exige tener claras las unidades, la muestra, los ausentes, la procedencia y los supuestos. Es el examen final disfrazado de clase. Si has entendido el hilo, verás que cada clase anterior aportó una pieza de esa comparación honesta.

## Debates abiertos y límites

El análisis de datos deportivos parece cerrado, pero tiene zonas donde no hay una sola respuesta correcta. Conviene saberlo para no convertir una convención en un dogma.

Un primer asunto es cuánto confiar en las estadísticas avanzadas. Muchas dependen de definiciones y de fórmulas que han elegido sus autores. Dos fuentes pueden llamar con el mismo nombre a cosas distintas. Lo sensato es leer la definición antes de usar el número.

Un segundo asunto es la independencia. Los modelos sencillos suponen que cada punto, cada tiro o cada jugada es independiente de la anterior. En la realidad hay fatiga, confianza, tácticas y presión. Hay un debate sano, y de largo recorrido, sobre cuánto importan esas dependencias y sobre si lo que parece una racha es una señal o solo azar.

Un tercer asunto es el equilibrio entre utilidad y privacidad. El seguimiento de las personas que compiten da información valiosa para el entrenamiento y para la prevención de lesiones, pero también es información personal. No hay una frontera única, y las normas aplicables dependen de la jurisdicción, de la fecha y del texto vigente, de modo que deben consultarse en su fuente primaria.

Un cuarto asunto es la comparabilidad histórica. Los materiales, los reglamentos, la preparación y el programa de pruebas cambian con el tiempo. Comparar épocas con una puntuación tipificada es una herramienta útil, pero no resuelve la pregunta de fondo sobre qué significa ser mejor en contextos distintos.

Hay también un límite que no depende de opiniones. Este bloque no enseña a predecir resultados ni a ganar apuestas, y ningún modelo de los que verás convierte datos deportivos en una ventaja garantizada. Los ejemplos con cifras son ficticios y educativos. Si alguna vez usas datos reales, comprueba la fuente, la fecha y la licencia, y recuerda que cualquier regla concreta de un deporte debe contrastarse con el reglamento vigente.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes las clases iniciales aunque te suenen conocidas. Las que tratan deportes concretos dan por sabido el modelo de eventos y la escalera de niveles, y las últimas dan por sabido todo lo anterior. Una buena rutina por clase tiene cinco pasos.

Primero, lee qué se estudia y pregúntate qué sabes ya del deporte. Segundo, escribe en una hoja cuál es su unidad de juego, cómo se divide el tiempo y qué eventos tiene, antes de mirar ningún dato. Tercero, resuelve a mano los ejemplos antes de ver la solución. Cuarto, comprueba con el código incluido y fíjate en las diferencias. Quinto, haz la autoevaluación y vuelve al texto solo para lo que fallaste.

Reparte el esfuerzo con sentido. Las primeras clases merecen más tiempo de comprensión, porque fijan el vocabulario y el modelo de datos. Las clases de deportes concretos son variaciones, así que se estudian mejor comparando: toma dos deportes y haz una tabla con su unidad de juego, su estructura temporal y su forma de desempatar.

Si no conoces un deporte, no lo fuerces. Lee su descripción, dibuja el esquema de su estructura y pasa a los datos. La claridad sobre el esquema vale más que saber jugar. Y si conoces muy bien uno, desconfía un poco de tu intuición: la familiaridad te hace dar por obvias reglas que son particulares de ese deporte.

Usa la técnica de explicarlo en voz alta a alguien que no sepa nada. Si no puedes explicar por qué conviene dividir por posesiones y no por partidos, falta entender algo. Mantén un cuaderno de errores donde anotes cada fallo, su causa y la forma de detectarlo. Ese cuaderno vale más que cualquier hoja de fórmulas.

Y recuerda la regla de tres hábitos del programa: estima antes, escribe los pasos y comprueba después. Practicar un poco cada día rinde más que una sesión larga el fin de semana. Con datos deportivos, además, ayuda variar los ejemplos para no atarse a un solo deporte.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las diecinueve clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento y justificar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Reconstruye un marcador desde una lista de eventos con un gol anulado y uno en propia puerta. Calcula las posesiones estimadas y la eficiencia de un equipo. Suma tres tiempos de etapa pasando a segundos. Explica por qué dos proporciones iguales pueden merecer confianzas distintas. Compara dos cifras de épocas distintas con una puntuación tipificada y enumera dos objeciones a esa comparación. Y señala qué harías con los abandonos en un análisis de una carrera. Si lo logras con calma y con comprobación, estás listo para el bloque siguiente.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las diecinueve de B56 son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Documentación oficial de Python sobre el módulo de matemáticas, las fracciones y el formato de números: consulta en línea no verificada de la versión usada.
- Reglamentos oficiales de cada federación o competición deportiva: son la fuente primaria de duraciones, valores de anotación y desempates, y cambian con el tiempo. Consulta en línea no verificada de la edición vigente.
- Lewis, M., *Moneyball*, libro divulgativo sobre el uso de datos en el béisbol profesional. Consulta en línea no verificada de la edición.
- Wickham, H., «Tidy Data», artículo sobre cómo organizar tablas de datos para su análisis. Consulta en línea no verificada.
- Textos legales de protección de datos personales de la jurisdicción aplicable: determinan el tratamiento de los datos de salud. Consulta en línea no verificada de su versión vigente.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B55 Auditoría hípica](../B55/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B57 Modelos deportivos →](../B57/README.md)**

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
