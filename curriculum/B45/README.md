<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 45 — Loterías de Asia y Oceanía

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

**[← B44 Loterías de Europa](../B44/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B46 Casinos y ruleta →](../B46/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 45 — Loterías de Asia y Oceanía](../../assets/diagramas/bloques/B45.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque es un ejercicio de lectura cuidadosa. Tomamos una región enorme, con países muy distintos entre sí, y aprendemos a preguntar de la misma manera por sus loterías: quién las organiza, qué norma las rige, qué controles tienen y qué pruebas hay de que funcionan como dicen. No vamos a memorizar una lista de leyes. Vamos a construir un método que sirva hoy y que siga sirviendo cuando las normas cambien.

La región abarca desde Australia y Nueva Zelanda hasta Japón y Corea del Sur, pasando por Singapur, Hong Kong, India, Filipinas, China continental, Taiwán, Tailandia, Vietnam, Indonesia y las islas del Pacífico. Cada nombre de esa lista es una jurisdicción: un territorio con sus propias reglas. Algunas son países enteros. Otras son estados dentro de una federación. Otras son regiones administrativas con un régimen propio. Saber distinguirlas es la primera habilidad que ejercitamos, y la justificación del bloque lo dice sin rodeos: hay que separar Asia y Oceanía de África y distinguir países de regiones administrativas.

El bloque no es una guía para jugar ni una comparación de «dónde conviene». Es un programa de aprendizaje e investigación. No se recomienda apostar en ningún lugar, no se evalúan operadores y no se hacen predicciones de sorteos. Lo que se estudia es cómo se organiza un juego de azar de titularidad pública o con licencia, cómo se lee su regulación, cómo se calcula cuánto del dinero jugado vuelve en premios y cómo se separan los hechos comprobados de las interpretaciones.

Hay una advertencia que conviene hacer desde el principio. En esta guía no encontrarás fechas de leyes, nombres de reguladores, cifras de ventas ni importes de premios de ningún país. No es una omisión descuidada: es una decisión de honestidad. Esos datos cambian, se publican en fuentes oficiales y deben consultarse allí, con su fecha de vigencia. Lo que sí encontrarás es la manera de buscarlos, de leerlos y de desconfiar de ellos con criterio. Los números de los ejemplos son ficticios y se han comprobado con código; no describen ningún país real.

El estado del trabajo también merece claridad. El temario de las dieciséis clases está revisado, pero ninguna está todavía desarrollada: son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Esta guía explica lo que se estudiará en cada clase de B45, y su redacción completa queda pendiente de una revisión humana independiente.

Una última idea para situarte. En este bloque el «cálculo» es sencillo, casi siempre fracciones, porcentajes y repartos. La dificultad está en otra parte: en no afirmar más de lo que sabes. Si al terminar sabes decir «esto está comprobado, esto es una interpretación y esto lo tengo que verificar», has aprendido lo más importante.

## Por qué está en ese lugar de la ruta

B45 tiene dos prerrequisitos de bloque. El primero es [B41](../B41/README.md), «Loterías: diseño», que enseña cómo se construye un juego de lotería: qué es un espacio de resultados, cómo se calcula una probabilidad de premio, qué significa que una parte de lo jugado vuelva a los jugadores. El segundo es [B96](../B96/README.md), «Derecho comparado», que enseña a comparar sistemas jurídicos sin confundir una palabra con otra y sin suponer que una figura legal significa lo mismo en todas partes.

Cada prerrequisito aporta una mitad del trabajo. Con B41 sabes qué pregunta matemática hay detrás de un juego. Con B96 sabes qué pregunta jurídica hay detrás de una norma. Este bloque pone las dos mitades a trabajar sobre una región concreta. Sin B41 no sabrías qué es una tasa de retorno al jugador. Sin B96 caerías con facilidad en el error de creer que «licencia», «monopolio» o «autorización» quieren decir lo mismo en Singapur que en Australia.

El bloque también tiene un lugar en la organización geográfica del programa. Hay un bloque sobre las loterías de Europa, [B44](../B44/README.md), y otro sobre las de África y Oriente Medio, [B107](../B107/README.md). Asia y Oceanía va aparte por una razón práctica: es una región demasiado grande y heterogénea para tratarla como una nota al pie de otra. La última clase de B45 es, de hecho, un puente documental hacia B107, para que la frontera entre regiones no sea una línea arbitraria sino una decisión explicada.

Hay además una razón de método. Después de B45 el programa sigue con casinos, apuestas y otros juegos, donde la regulación pesa todavía más. Practicar aquí la disciplina de separar hechos, normas e interpretaciones es una inversión. Es más barato aprender a leer una norma sobre loterías que equivocarse luego con un tema más delicado.

Por último, la región obliga a un ejercicio de humildad intelectual. En algunos territorios abundan los informes oficiales publicados y revisados por terceros. En otros hay poca información accesible, o está en idiomas que no leemos, o es antigua. Aprender a decir «aquí no hay evidencia suficiente» sin rellenar el hueco con suposiciones es una destreza científica, y B45 la entrena de forma explícita.

## Antes de empezar

No necesitas conocimientos de derecho ni de economía. Necesitas tres cosas pequeñas. La primera es manejar fracciones y porcentajes, que se estudian en [B01](../B01/README.md). La segunda es entender qué es una probabilidad como cociente entre casos favorables y casos posibles, que verás en B41. La tercera es la disposición a leer despacio y a anotar de dónde sale cada afirmación.

Para este bloque conviene llevar un cuaderno con tres columnas. En la primera escribes la afirmación que lees o que se te ocurre. En la segunda, de dónde procede: un texto legal, un informe de un regulador, un artículo, una nota de prensa, tu propia deducción. En la tercera, su estado: comprobada, interpretada o por verificar. Ese cuaderno es la herramienta central. Al cabo de unas semanas verás que la columna de «por verificar» se llena más rápido que las otras, y eso no es un fallo: es el reflejo de lo poco que se sabe con certeza cuando se mira de cerca.

También ayuda saber qué vocabulario vamos a usar. «Jurisdicción» es el territorio dentro del cual una autoridad puede dictar y hacer cumplir normas. «Regulación» es el conjunto de reglas y de controles sobre una actividad. «Operador» es quien ofrece el juego. «Fondo de premios» es la parte del dinero jugado que se reserva para pagar premios. «Tasa de retorno al jugador», que en inglés se abrevia RTP por return to player, es la fracción del dinero jugado que, en promedio y a largo plazo, vuelve a los jugadores en forma de premios. Todos estos términos se retoman en el glosario del final, con su equivalente en inglés.

Sobre el código. Los ejemplos usan Python como cuaderno de comprobación, con funciones muy sencillas: combinaciones, sumas y divisiones. No hace falta programar; basta con leer el resultado y compararlo con el cálculo a mano. Dentro del texto escribimos los decimales con coma; dentro del código, con punto.

Una última precaución. Mientras estudies este bloque verás nombres de países y regiones. No son una invitación a nada. Un nombre en una lista de clases significa solo que ese territorio es objeto de estudio documental. Cualquier decisión personal sobre juego, dinero o legalidad debe tomarse con información oficial vigente y, si hace falta, con asesoría profesional, no con una guía de aprendizaje.

## Mapa del bloque

El bloque tiene dieciséis clases, todas dentro de una única fase llamada profundización y transferencia, porque aplican lo aprendido en B41 y B96 a un contexto nuevo. Se agrupan de forma natural en cinco tramos. El primero reúne a las dos economías de Oceanía con reglas muy desarrolladas, Australia y Nueva Zelanda. El segundo reúne a tres jurisdicciones de Asia oriental y del sudeste con estructuras que invitan a comparar operadores públicos y licencias: Japón, Corea del Sur y Singapur. El tercero trata a Hong Kong, India y Filipinas, donde el mapa administrativo es esencial. El cuarto reúne a China continental, Taiwán, Tailandia, Vietnam e Indonesia, y a las islas del Pacífico, donde la disponibilidad de fuentes condiciona el estudio. El quinto es transversal y cierra el bloque: controles digitales, reformas y puente hacia África y Oriente Medio.

El diagrama siguiente muestra esos tramos y cómo se apoyan unos en otros. Las flechas indican «ayuda a entender a». Obsérvalo con calma: no es una jerarquía de importancia, sino un orden de lectura.

```mermaid
flowchart TD
  B41[B41 Diseño de loterías] --> M[Método de lectura de una jurisdicción]
  B96[B96 Derecho comparado] --> M
  M --> AU[Australia: estados]
  M --> NZ[Nueva Zelanda]
  M --> JP[Japón]
  M --> KR[Corea del Sur]
  M --> SG[Singapur]
  AU --> FED[Federación: varios niveles]
  FED --> IN[India: estados]
  M --> HK[Hong Kong: región administrativa]
  HK --> CN[China continental]
  CN --> TW[Taiwán]
  M --> SEA[Tailandia y Vietnam]
  SEA --> ID[Indonesia]
  M --> PI[Pacífico insular: fuentes escasas]
  M --> PH[Filipinas]
  SG --> DIG[Controles digitales]
  KR --> DIG
  DIG --> REF[Evidencia de reformas]
  REF --> B107[Puente hacia B107]
  PI --> REF
```

La primera figura propone el método que se repite en todo el bloque: cuatro preguntas que se aplican a cualquier territorio, con tres niveles de confianza para las fuentes. La primera pregunta es quién decide, es decir, qué nivel de gobierno y qué autoridad u operador intervienen. La segunda es qué texto rige, con su versión y la fecha en que lo consultaste. La tercera es qué controles hay, desde la edad mínima hasta la auditoría y el canal digital. La cuarta es qué prueba lo anterior, es decir, qué informes o datos permiten comprobarlo.

![Cuatro preguntas para leer una jurisdicción y tres niveles de confianza de las fuentes](../../assets/diagrams/B45/01-cuatro-preguntas-para-leer-una-jurisdiccion.svg)

En la parte baja de la figura aparecen tres tarjetas. La fuente primaria es el texto oficial o la cifra publicada por quien la produce. La secundaria es un análisis hecho por otra persona sobre aquella fuente. La débil es la que no permite reconstruir su origen. La regla del bloque es sencilla: una afirmación importante necesita al menos una fuente primaria o una secundaria contrastada con ella, y una fuente débil, sola, no basta nunca.

La segunda figura se dedica a la parte numérica. Muestra, con un reparto ficticio, qué ocurre con cada cien unidades jugadas: una parte va al fondo de premios y otra a destinos que, en un caso real, hay que verificar. Después enseña cómo el fondo de premios se divide entre el nivel superior y los demás, y cómo el premio del nivel superior depende de cuántas personas lo acierten.

![Reparto ficticio de cada cien unidades jugadas y del premio del nivel superior](../../assets/diagrams/B45/02-del-dinero-jugado-al-premio.svg)

Fíjate en que la figura no afirma que un país reparta así. Es un molde. Cada vez que estudies una lotería real, lo que harás es buscar los porcentajes verdaderos, con su fuente y su fecha, y colocarlos en un molde parecido. Esa es la manera de que la comparación entre jurisdicciones sea justa: usar el mismo molde para todas y rellenarlo solo con datos que puedas respaldar.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B45-C01 — Australia: diferencias estatales](B45-C01.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C02 — Nueva Zelanda y regulación](B45-C02.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C03 — Japón: estructuras de lotería](B45-C03.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C04 — Corea del Sur: operadores y marco público](B45-C04.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C05 — Singapur y licencias](B45-C05.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C06 — Hong Kong como región administrativa](B45-C06.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C07 — India y diversidad estatal](B45-C07.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C08 — Filipinas y loterías públicas](B45-C08.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C09 — China continental y loterías autorizadas](B45-C09.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C10 — Taiwán y particularidades regulatorias](B45-C10.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C11 — Tailandia y Vietnam](B45-C11.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C12 — Indonesia y restricciones](B45-C12.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C13 — Pacífico insular y disponibilidad de fuentes](B45-C13.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C14 — Comparación de controles digitales](B45-C14.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C15 — Evidencia de reformas por jurisdicción](B45-C15.md) | 📝 ficha (por desarrollar) | B41, B96 |
| [B45-C16 — Puente documental hacia África y Oriente Medio en B107](B45-C16.md) | 📝 ficha (por desarrollar) | B41, B96 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Todas siguen el mismo guion: la pregunta que responde, su idea central, un ejemplo breve y ficticio, lo que suele costar y con qué otras clases conecta. Ninguna de las dieciséis está desarrollada todavía: son fichas con el temario revisado. Lo que sigue es el mapa de lo que se estudiará, no una clase terminada. Los ejemplos de esta sección son inventados para aprender; no describen ningún país.

### B45-C01 — Australia: diferencias estatales

La pregunta de esta clase es qué cambia cuando un mismo país no tiene una sola regulación sino varias. Australia es una federación, es decir, un país formado por estados y territorios con competencias propias, y en materia de juego buena parte de las decisiones se toman en ese nivel. La idea central es que «la ley de Australia» puede no existir como una sola cosa: hay que decir de qué estado o territorio se habla y qué nivel federal interviene, algo que debe verificarse en la fuente.

Un ejemplo ficticio: imagina que dos estados de un país imaginario permiten el mismo juego, pero uno exige que el operador publique un informe anual de pagos y el otro no. Al comparar «el país» sin separar los estados, concluirías algo falso. Lo que suele costar es resistir la tentación de generalizar. Conecta con [B45-C07](#b45-c07--india-y-diversidad-estatal), que plantea el mismo problema en otra federación, y con [B45-C15](#b45-c15--evidencia-de-reformas-por-jurisdicción), que enseña a fechar los cambios.

### B45-C02 — Nueva Zelanda y regulación

Esta clase pregunta cómo se lee una regulación cuando el país es más pequeño y las reglas se concentran en menos niveles. La idea central es contraste: después de Australia, ver un caso con menos capas permite notar qué parte de la complejidad se debía a la estructura federal y qué parte a la naturaleza del juego. Se estudia qué tipo de texto fija las reglas, qué organismo supervisa y cómo se distribuye, en general, el dinero que no vuelve en premios, siempre a comprobar en fuente primaria.

Un ejemplo ficticio: un país imaginario con una sola ley de juego y un solo organismo. Para saber si «el juego es legal», basta consultar un texto, pero hay que mirar su fecha y sus modificaciones. Lo que cuesta es creer que, por ser un caso sencillo, no necesita verificación. Conecta con Australia, de la que es contrapunto, y con [B45-C14](#b45-c14--comparación-de-controles-digitales), porque ambos países se comparan luego en controles de canal digital.

### B45-C03 — Japón: estructuras de lotería

La pregunta aquí es cómo se organizan las loterías cuando su diseño institucional es el centro del análisis. La idea central es separar tres cosas que se confunden con facilidad: quién tiene la competencia de autorizar, quién opera el juego y a quién se destina lo recaudado. Se estudia qué tipos de juego existen, cómo se clasifican y qué parte de ellos se vende como lotería frente a otros formatos de azar, con la advertencia de que cada dato debe confirmarse.

Un ejemplo ficticio: un país imaginario tiene un juego de números y otro de rasca. Ambos pueden depender de operadores distintos y de reglas distintas, aunque el público los llame a los dos «lotería». Lo que cuesta es usar una sola palabra para estructuras diferentes. Conecta con [B45-C04](#b45-c04--corea-del-sur-operadores-y-marco-público), porque las dos clases comparan modelos con fuerte presencia pública, y con B41, de donde procede la clasificación de los juegos.

### B45-C04 — Corea del Sur: operadores y marco público

Esta clase responde a una pregunta de organización: qué significa que un marco sea «público» y cómo se reconoce en los textos. La idea central es que lo público puede referirse a la propiedad del operador, al origen de la autorización, al destino de los fondos o a la supervisión, y que son cuatro cosas distintas. Se estudia cómo desglosar la palabra y qué documento prueba cada parte.

Un ejemplo ficticio: un operador imaginario es de propiedad estatal, pero su dinero va a una cuenta general; otro es privado, pero destina un porcentaje fijo a un fin social. Llamar «público» a ambos sin matizar engaña. Lo que más cuesta es tolerar la ambigüedad de las palabras. La clase conecta con Japón, por la comparación de estructuras, y con [B45-C05](#b45-c05--singapur-y-licencias), donde la licencia es otro modo de combinar lo público con lo privado.

### B45-C05 — Singapur y licencias

La pregunta de esta clase es qué es una licencia y qué cambia entre tener un monopolio, una concesión y una autorización. La idea central es que la licencia no es un sello de calidad: es una condición jurídica que autoriza algo bajo ciertas obligaciones y que puede revocarse. Se estudia cómo identificar quién concede la licencia, a quién, por cuánto tiempo y bajo qué condiciones, y cómo contrastar eso con lo que publica el regulador.

Un ejemplo ficticio: dos operadores imaginarios dicen estar «licenciados», pero uno tiene una licencia nacional para un solo juego y el otro una autorización temporal para un evento. La palabra es la misma, el alcance es otro. Lo que cuesta es fiarse de los avisos comerciales en vez de leer el registro oficial. Conecta con Corea del Sur, por el reparto público-privado, y con [B45-C14](#b45-c14--comparación-de-controles-digitales), donde la licencia exige requisitos digitales.

### B45-C06 — Hong Kong como región administrativa

Esta clase aborda una confusión muy común: tratar a una región administrativa como si fuera un país o como si fuera una provincia más. Hong Kong es una región administrativa especial de China, con un sistema jurídico y administrativo propio dentro de un marco más amplio. La idea central es que, para estudiar su regulación, hay que aceptar tanto la pertenencia como la diferencia, y no resolverlas por intuición.

Un ejemplo ficticio: un territorio imaginario forma parte de un estado mayor pero conserva sus propias leyes de juego. Si un informe habla del estado y omite al territorio, o a la inversa, sus cifras no se pueden comparar. Lo que cuesta es mantener las dos ideas a la vez. La clase conecta con [B45-C09](#b45-c09--china-continental-y-loterías-autorizadas), que estudia el otro lado de la misma frontera, y con [B45-C10](#b45-c10--taiwán-y-particularidades-regulatorias), donde la delimitación documental también importa.

### B45-C07 — India y diversidad estatal

La pregunta es cómo estudiar un país con muchos estados cuando las reglas sobre loterías pueden variar de uno a otro. La idea central es la misma que en Australia, pero con otra escala y otra historia: hay un nivel central, hay niveles estatales, y cada afirmación debe indicar a cuál se refiere. Qué se permite, qué se prohíbe y quién opera puede diferir de un estado a otro, y esto debe verificarse con fuente primaria de cada uno.

Un ejemplo ficticio: un país imaginario con diez estados donde tres tienen lotería propia, dos la prohíben y cinco no tienen una regla clara en las fuentes consultadas. Un titular que diga «el país permite las loterías» sería falso por exceso. Lo que más cuesta es el trabajo paciente de mirar estado por estado. Conecta con [B45-C01](#b45-c01--australia-diferencias-estatales) y con [B45-C15](#b45-c15--evidencia-de-reformas-por-jurisdicción).

### B45-C08 — Filipinas y loterías públicas

Esta clase se pregunta qué significa que una lotería sea pública y cómo se documenta ese carácter en un archipiélago con administración propia. La idea central es mirar el vínculo entre el juego y el interés público: quién lo organiza, cuál es su finalidad declarada y cómo se rinde cuentas. Se estudia a distinguir lo que declara un organismo sobre sí mismo de lo que verifica un tercero, y a no confundir la finalidad anunciada con el resultado medido.

Un ejemplo ficticio: un organismo imaginario afirma que «parte de lo recaudado financia programas sociales». La clase enseña a preguntar qué parte, cuánto en cifras, según qué informe y de qué año. Lo que cuesta es no conformarse con la frase general. Conecta con Corea del Sur, por la noción de marco público, y con [B45-C14](#b45-c14--comparación-de-controles-digitales).

### B45-C09 — China continental y loterías autorizadas

La pregunta de esta clase es qué quiere decir «autorizadas» cuando la actividad está sometida a una fuerte reserva estatal y se publica poca información detallada en idiomas accesibles. La idea central es que autorizar no equivale a liberalizar: puede significar que solo ciertos juegos, bajo ciertas entidades, están permitidos y que el resto no lo está. Se estudia cómo expresarlo con precisión y cómo señalar qué parte de la cuestión no se ha podido comprobar.

Un ejemplo ficticio: en un país imaginario solo dos modalidades están autorizadas y todas las demás se consideran ilegales. Escribir que «se permiten las loterías» sin decir cuáles sería impreciso. Lo que cuesta es la barrera del idioma y de las fuentes. Conecta con [B45-C06](#b45-c06--hong-kong-como-región-administrativa), que marca la diferencia entre el continente y la región, y con [B45-C13](#b45-c13--pacífico-insular-y-disponibilidad-de-fuentes) en lo que toca a límites de evidencia.

### B45-C10 — Taiwán y particularidades regulatorias

Esta clase estudia cómo describir con neutralidad una jurisdicción cuyo estatus se discute en el terreno político, sin tomar posición en ese debate. A efectos de este bloque, que es documental, Taiwán se trata como un ámbito regulatorio propio: se pregunta qué norma rige allí, quién opera y qué se publica. La idea central es separar la descripción de la regulación de cualquier juicio político, y decir expresamente que se hace así por método.

Un ejemplo ficticio: un informe imaginario agrupa varios territorios bajo un nombre y mezcla sus normas de juego. La clase enseña a desagregar y a anotar que la unidad de análisis es la regulación y no la soberanía. Lo que cuesta es mantener el foco sin deslizarse a otros debates. Conecta con las clases de Hong Kong y China continental, y con [B45-C15](#b45-c15--evidencia-de-reformas-por-jurisdicción) por la importancia de fechar los textos.

### B45-C11 — Tailandia y Vietnam

La pregunta es cómo estudiar dos países vecinos que no tienen por qué compartir criterios, sin suponer que se parecen porque están cerca. La idea central es que la proximidad geográfica no implica parentesco regulatorio: cada uno tiene su historia, su régimen y su manera de tratar el juego, y cada afirmación necesita su propia fuente. Se estudia el método de comparación por pares, con una tabla de cuatro columnas y sin rellenar las celdas que no se pueden respaldar.

Un ejemplo ficticio: dos países imaginarios limítrofes, uno con lotería pública permitida y otro con prohibición general salvo ciertas excepciones. Concluir que «en la zona se permite» sería un error. Lo que cuesta es renunciar a las generalizaciones regionales. Conecta con [B45-C12](#b45-c12--indonesia-y-restricciones), porque ambos son estudios por pares, y con [B45-C14](#b45-c14--comparación-de-controles-digitales).

### B45-C12 — Indonesia y restricciones

Esta clase pregunta cómo se estudia una jurisdicción donde el juego tiene restricciones importantes. La idea central es que describir una prohibición es tan riguroso como describir una autorización: hay que decir qué actividad se restringe, qué texto lo establece, qué excepciones existen y cómo se aplica, y todo ello debe consultarse en fuentes oficiales. La clase no enseña a eludir nada; enseña a leer y a describir restricciones sin exagerar ni minimizar.

Un ejemplo ficticio: una norma imaginaria prohíbe «el juego» pero admite ciertas modalidades bajo control estatal. Un resumen que diga solo «prohibido» omitiría la excepción y uno que diga solo «permitido» omitiría la regla. Lo que cuesta es leer la letra pequeña. Conecta con Tailandia y Vietnam, por el trabajo de comparación, y con las clases sobre controles digitales y reformas.

### B45-C13 — Pacífico insular y disponibilidad de fuentes

La pregunta de esta clase no es sobre una ley sino sobre el conocimiento: qué hacemos cuando hay muy poca información accesible sobre un grupo de pequeñas jurisdicciones insulares. La idea central es que la ausencia de fuentes no es una prueba de que no haya regulación, ni de que la haya. Se estudia a clasificar el hueco: no existe, existe pero no está publicado, está publicado pero en un formato o idioma que no se ha consultado.

Un ejemplo ficticio: cinco islas imaginarias, de las que solo para dos hay texto legal accesible. La conclusión honesta es «dos descritas, tres sin evidencia», no «tres sin regulación». Lo que cuesta es tolerar la incertidumbre sin rellenarla. Conecta con [B45-C09](#b45-c09--china-continental-y-loterías-autorizadas), por el límite de evidencia, y con [B45-C16](#b45-c16--puente-documental-hacia-áfrica-y-oriente-medio-en-b107), que traslada el mismo cuidado a otra región.

### B45-C14 — Comparación de controles digitales

Esta clase responde cómo se comparan controles de juego en línea entre jurisdicciones sin inventar equivalencias. La idea central es construir una lista común de controles, como verificación de edad, identificación de la persona, límites de depósito, autoexclusión, auditoría de aleatoriedad y registros, y marcar para cada jurisdicción si existe, no existe o no se ha verificado. La clase se limita a controles protectores y a su lectura; no instruye a evadirlos.

Un ejemplo ficticio: tres jurisdicciones imaginarias y seis controles forman una cuadrícula de dieciocho celdas. Algunas se rellenan con fuente, otras quedan en blanco con la nota «por verificar». Lo que cuesta es aceptar celdas vacías. Conecta con Singapur y con Nueva Zelanda, donde el canal digital se estudia dentro de la licencia, y con la clase de reformas, que fecha los cambios.

### B45-C15 — Evidencia de reformas por jurisdicción

La pregunta es cómo se sabe si una reforma ocurrió, cuándo y con qué efecto. La idea central es distinguir tres niveles: que una reforma fue propuesta, que fue aprobada y que fue aplicada con efectos medibles. Muchos errores nacen de tratar un proyecto como si fuera una norma o una norma como si fuera una práctica. Se estudia a construir una línea del tiempo con fuente en cada hito y a evitar atribuir causas sin evidencia.

Un ejemplo ficticio: tras una reforma imaginaria, las ventas bajan. ¿Fue la reforma? Podría ser también una crisis económica o un cambio de hábitos. Lo que cuesta es renunciar a la historia causal sencilla. Conecta con las clases de federaciones, Australia e India, donde cada estado tiene su ritmo, y con [B45-C16](#b45-c16--puente-documental-hacia-áfrica-y-oriente-medio-en-b107).

### B45-C16 — Puente documental hacia África y Oriente Medio en B107

La última clase pregunta cómo se pasa de una región a otra sin perder el método. La idea central es que el puente es un conjunto de hábitos y no de datos: la lista de las cuatro preguntas, el cuaderno de tres columnas, la separación entre hechos e interpretaciones y la costumbre de anotar «por verificar». Se estudia qué se trae de Asia y Oceanía y qué hay que recalibrar al entrar en otro contexto con otras fuentes.

Un ejemplo ficticio: una pregunta sobre una jurisdicción imaginaria vecina de ambas regiones. Se decide a cuál de los dos bloques pertenece y se anota el criterio, para que otra persona pueda objetarlo. Lo que cuesta es tomar esa decisión de frontera sin pretender que sea natural. Conecta con todas las anteriores y con [B107](../B107/README.md), que continúa el trabajo.

## Conceptos clave paso a paso

### Jurisdicción: el «dónde» de una norma

Una norma no vale en el vacío. Vale dentro de un territorio y de un ámbito de competencia. Piensa en las reglas de una comunidad de vecinos: obligan a quienes viven en el edificio, no a las del edificio de al lado. Con las leyes ocurre algo parecido, y esa es la intuición que necesitamos.

La definición formal es breve. Una jurisdicción es el territorio, o el conjunto de personas y actividades, sobre el que una autoridad puede dictar normas y hacerlas cumplir. Puede coincidir con un país, con un estado de una federación, con una región administrativa o con una isla. La analogía de la comunidad de vecinos tiene un límite: en el mundo real las jurisdicciones se superponen. Un estado puede tener reglas propias y, a la vez, estar sometido a otras del nivel nacional.

El error típico es decir «en tal país» cuando en realidad el dato es de un estado o de una región. La conexión con el resto del bloque es directa: la primera de las cuatro preguntas, quién decide, es precisamente la pregunta por la jurisdicción.

### País, estado y región administrativa

Tres palabras que se mezclan. Un país suele ser un estado soberano. Un estado de una federación es una parte con competencias propias dentro de un país mayor. Una región administrativa es un territorio con un régimen especial dentro de otro estado. Estas tres etiquetas no se reducen una a otra, y por eso la justificación del bloque pide distinguirlas.

La intuición es la de una empresa con sucursales: la sucursal tiene autonomía para ciertas decisiones, pero responde ante la sede. Si alguien te dice «la empresa vende tal producto», debes preguntar qué sucursal. El límite de la analogía es que los territorios tienen historia, y no se pueden reorganizar con un organigrama.

El error típico es comparar un estado con un país como si fueran del mismo tamaño y de la misma naturaleza. Una comparación justa dice siempre qué unidad compara. El bloque lo practica en las clases de Australia, India, Hong Kong y Taiwán.

### Operador, autoridad y beneficiario

En una lotería intervienen tres papeles que a veces los ocupa la misma entidad y a veces entidades distintas. El operador organiza y vende el juego. La autoridad, o regulador, autoriza y vigila. El beneficiario es quien recibe el dinero que no se reparte en premios. Si se confunden, el análisis se enreda.

Una analogía: en un partido hay jugadores, árbitro y club al que van los ingresos. Que el árbitro y un jugador sean la misma persona es una señal de alarma en el deporte, y en los juegos se llama conflicto de funciones. El límite de la analogía es que en algunos modelos públicos el Estado cumple varios papeles a la vez y es legítimo, siempre que existan controles. La pregunta clave es siempre cómo se controlan esos papeles.

El error típico es suponer que «público» significa que los tres papeles son del Estado. Puede serlo el operador y no el beneficiario, o a la inversa. Este esquema se retoma en las clases de Japón, Corea del Sur y Filipinas.

### Monopolio, concesión, licencia y autorización

Son cuatro palabras con matices distintos. Un monopolio es una situación en la que solo una entidad puede ofrecer el juego. Una concesión es el derecho, otorgado por la autoridad, a explotar el juego durante un tiempo. Una licencia es una habilitación con condiciones. Una autorización es un permiso, a veces puntual. Los límites entre ellas dependen de cada ordenamiento, y por eso B96 insiste en que una palabra no se traslada sin comprobar.

La intuición es la de los permisos de la vida cotidiana. No es lo mismo el permiso de conducir, que habilita de forma general, que el permiso para cortar una calle un día. Ambos son «permisos», pero su alcance es distinto. La analogía falla en que los permisos jurídicos tienen consecuencias que van más allá de una persona, porque afectan a miles de jugadores.

El error típico es fiarse del adjetivo «oficial» o «licenciado» de un anuncio. La comprobación correcta es mirar el registro del regulador y la fecha. Lo practicamos con Singapur y, más tarde, con los controles digitales.

### Fondo de premios y tasa de retorno al jugador (RTP)

Aquí entra la parte numérica del bloque. De cada unidad que se juega, una fracción se reserva para pagar premios. Esa fracción es el fondo de premios en un juego de bolsa común, o el retorno esperado en un juego de premios fijos. La tasa de retorno al jugador, RTP, es el cociente entre el dinero que vuelve en premios y el dinero jugado, y se expresa como porcentaje.

Si de cada 100 unidades jugadas vuelven 50, el RTP es 50/100, es decir, 50 %. El símbolo «/» es una división, y el cociente es la fracción de lo jugado que se devuelve. Lo que no vuelve no desaparece: se destina a costes, impuestos o fines que cada normativa fija y que debe verificarse.

Una analogía es una caja común de amigos: aportas dinero, una parte se reparte como premios y otra paga gastos. El límite es que, en una lotería, el reparto no es proporcional a lo aportado sino al azar. El RTP es un promedio a largo plazo, no una promesa para una persona ni para una jornada. El error típico es leerlo como «de cada cien que juego, recupero cincuenta»: eso solo ocurre en promedio sobre muchísimas jugadas, y cada jugador individual puede recuperar más o mucho menos.

### Premio fijo y premio de bolsa común

En un juego de premios fijos, cada nivel de premio tiene un importe establecido de antemano. En un juego de bolsa común, que en inglés se llama pari-mutuel, el premio del nivel se calcula repartiendo una cantidad entre quienes lo aciertan. Si más personas aciertan, cada una recibe menos.

La intuición es la de una tarta: en el primer caso, cada porción tiene un tamaño anunciado; en el segundo, se reparte la tarta entre los comensales que hay. La figura 2 de este bloque ilustra el segundo caso con números ficticios. Un límite de la analogía: en algunos juegos hay topes o fondos acumulados de un sorteo a otro, lo que añade complejidad que se debe leer en las reglas.

El error típico es olvidar que el premio superior de una bolsa común no es una cifra segura. Cuando se anuncia un importe, hay que preguntar si es un premio garantizado o una estimación que depende de las ventas y del número de acertantes.

### Hecho, norma, interpretación y rumor

Cuatro tipos de enunciado conviene no mezclar. Un hecho es algo que sucedió y que se puede comprobar. Una norma es un texto que prescribe una conducta. Una interpretación es una lectura de ese texto o de esos hechos por parte de alguien. Un rumor es una afirmación sin origen identificable.

La intuición viene del periodismo cuidadoso: una cosa es la cita textual, otra el comentario y otra la sospecha. La analogía tiene un límite, porque en derecho la interpretación también es una fuente: los tribunales interpretan y su interpretación pasa a ser parte del sistema. Aun así, quien estudia debe saber en qué casilla pone cada enunciado.

El error típico es citar un artículo de opinión como si fuera la norma. En el cuaderno de tres columnas, esto se corrige con facilidad: la columna «de dónde procede» obliga a decir si se trata de texto legal, de informe oficial o de comentario.

### Vigencia: toda norma tiene fecha

Una norma puede modificarse, derogarse o sustituirse. Decir «la ley dice» sin añadir «según el texto consultado en tal fecha» es incompleto. La vigencia es el periodo durante el cual la norma está en vigor.

La imagen útil es la de una receta que se actualiza: si usas la versión antigua, el plato sale distinto. Las traducciones y los resúmenes envejecen todavía más rápido que los textos originales. El límite de la comparación es que, a diferencia de una receta, una norma puede aplicarse a hechos del pasado según la versión que estaba en vigor entonces, de modo que a veces hace falta saber qué versión regía en qué momento.

El error típico es citar sin fecha. La conexión con la clase de reformas es evidente: sin fecha no hay línea del tiempo.

### Control digital: qué se protege y qué se comprueba

Cuando una lotería se vende por internet o por aplicación, aparecen controles específicos. Se organizan en tres familias. La primera es la identidad y la edad: comprobar que quien participa puede hacerlo. La segunda es la protección: límites de gasto, pausas y autoexclusión voluntaria. La tercera es la integridad: que el sorteo sea aleatorio de verdad, que los registros sean fiables y que alguien independiente los audite.

La intuición es la de un cinturón de seguridad en un coche: no impide todos los accidentes, pero reduce el daño. El límite de la analogía es que un control mal diseñado puede dar falsa seguridad. Importa no solo que exista, sino que funcione y que haya evidencia de ello. Un error típico es contar controles como si fueran puntos sin mirar su calidad.

En este bloque el interés es la comparación y la lectura. No se explican maneras de saltarse los controles, y ningún apartado debe leerse como incitación al juego.

### Evidencia ausente frente a evidencia negativa

Esta distinción es probablemente la más valiosa del bloque. Evidencia negativa es cuando una fuente fiable afirma que algo no existe. Evidencia ausente es cuando no hemos encontrado nada. Son dos situaciones muy diferentes, aunque en ambas «no sabemos si existe».

La analogía es la de buscar unas llaves: no encontrarlas en el cajón no prueba que no estén en casa. Pero si alguien las vio salir contigo esta mañana, eso sí informa. El límite es que, en una investigación, cada búsqueda tiene un coste y a veces conviene detenerse y anotar el límite. El error típico es convertir lo ausente en negativo y escribir «no hay regulación» cuando lo cierto es «no he encontrado regulación». Las clases sobre el Pacífico insular y China continental ejercitan esta frontera.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Todos son ficticios o puramente matemáticos: no describen ninguna lotería real ni ningún país. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: cuántas combinaciones tiene un juego imaginario de 6 números entre 45

Un juego imaginario pide elegir 6 números distintos entre 45, sin importar el orden. Queremos saber cuántas combinaciones posibles hay y cuál es la probabilidad de acertar la combinación ganadora con un único boleto.

Paso 1: el número de combinaciones es el número combinatorio «45 sobre 6», que se escribe C(45, 6). Se calcula como 45·44·43·42·41·40 dividido entre 6·5·4·3·2·1. Paso 2: el numerador da 5.864.443.200 y el denominador 720. Paso 3: la división da 8.145.060. Hay, por tanto, 8.145.060 combinaciones posibles.

La probabilidad de acertar con un boleto es 1 entre 8.145.060, que es aproximadamente 0,000000123, o sea 1,23·10⁻⁷. En esta notación, el exponente negativo indica que hay siete ceros tras la coma antes de las cifras significativas. La comprobación en Python con la función de combinaciones da exactamente 8145060.

```python
from math import comb
n = comb(45, 6)
print(n, 1 / n)
```

La utilidad para el bloque es de método: antes de leer los premios de cualquier lotería real, calcula cuántas combinaciones tiene y cuál es la probabilidad del nivel superior, y compara con lo que el operador declare, que debe verificarse en su fuente.

### Ejemplo 2: ¿hay ganador cuando se venden muchos boletos al azar?

Sigamos con el juego anterior. Supón que se venden T boletos con combinaciones elegidas al azar, de manera independiente. La probabilidad de que un boleto concreto no acierte es 1 − 1/8.145.060. Si los T boletos son independientes, la probabilidad de que ninguno acierte es esa cantidad elevada a T, y la de que haya al menos un acertante es uno menos eso.

Con T = 1.000.000 la probabilidad de que haya al menos un acertante es 0,1155, es decir, 11,55 %. Con T = 8.145.060, tantos boletos como combinaciones, es 0,6321, cerca de 63,21 %. Con T = 20.000.000 sube a 0,9142, es decir, 91,42 %.

Resulta llamativo que con tantos boletos como combinaciones no se llegue al 100 %. La razón es que los boletos al azar se repiten entre sí y dejan combinaciones sin cubrir. El número esperado de acertantes con T = 8.145.060 es exactamente 1, pero la probabilidad de que haya al menos uno es 0,6321. El comprobante es sencillo: 1 − (1 − 1/n)^T, con n = 8.145.060.

```python
n = 8145060
for T in (1_000_000, 8_145_060, 20_000_000):
    print(T, round(1 - (1 - 1/n)**T, 4), round(T/n, 4))
```

Esto conecta con el premio acumulado: en los juegos de bolsa común, cuando nadie acierta, el nivel superior puede acumularse según las reglas de cada juego, un detalle que debe leerse en la norma vigente.

### Ejemplo 3: el RTP de un rasca ficticio

Un rasca imaginario tiene una tirada de 1.000.000 de boletos a 2 unidades cada uno. La tabla de premios es ficticia: 200.000 boletos premian con 2 unidades, 60.000 con 5, 20.000 con 10, 1.000 con 100 y 50 con 1.000.

Paso 1: el dinero jugado es 1.000.000 × 2 = 2.000.000 unidades. Paso 2: el dinero repartido es 200.000·2 + 60.000·5 + 20.000·10 + 1.000·100 + 50·1.000, que son 400.000 + 300.000 + 200.000 + 100.000 + 50.000, es decir, 1.050.000. Paso 3: el RTP es 1.050.000 / 2.000.000 = 0,525, o sea 52,5 %.

Otra cifra útil: el número de boletos premiados es 200.000 + 60.000 + 20.000 + 1.000 + 50 = 281.050, que sobre 1.000.000 da 0,28105, es decir, 28,105 %. Dos lecturas distintas de «probabilidad de ganar algo» y «RTP» no deben confundirse: la primera cuenta boletos con premio; la segunda cuenta dinero devuelto. Un juego puede premiar a muchos boletos con importes pequeños y tener el mismo RTP que otro que premia a pocos con importes grandes.

```python
tabla = [(2, 200000), (5, 60000), (10, 20000), (100, 1000), (1000, 50)]
jugado = 1_000_000 * 2
pagado = sum(p * k for p, k in tabla)
print(pagado, pagado / jugado, sum(k for _, k in tabla) / 1_000_000)
```

El ejercicio de método es este: cuando una fuente oficial publique la distribución de premios de un juego real, harías exactamente estas tres cuentas y compararías el resultado con el RTP que se declare.

### Ejemplo 4: el premio del nivel superior en una bolsa común

Vuelve a la segunda figura. Supón unas ventas de 10.000.000 de unidades y que el 50 % se destina al fondo de premios, es decir, 5.000.000. Del fondo, el 40 % va al nivel superior: 2.000.000.

Con un ganador, cada uno recibe 2.000.000. Con cuatro ganadores, cada uno recibe 2.000.000 / 4 = 500.000. Si las ventas fueran el doble, 20.000.000, y hubiera un ganador, el fondo sería 10.000.000, el nivel superior 4.000.000 y el premio 4.000.000.

La lección es doble. Primero, el premio del nivel superior depende de tres cosas: las ventas, los porcentajes del reparto y el número de acertantes. Segundo, si un medio informativo dice «el premio será de 2.000.000», hay que preguntar si es garantizado o si es una estimación que cambiará según los acertantes. Las cifras son de ejemplo; los porcentajes reales de una jurisdicción, si existen, deben leerse en su norma o en el informe del operador.

```python
for ventas, g in ((10_000_000, 1), (10_000_000, 4), (20_000_000, 1)):
    fondo = ventas * 0.5
    sup = fondo * 0.4
    print(ventas, g, fondo, sup, sup / g)
```

### Ejemplo 5: lo que promedia un boleto y lo que ocurre en una serie

Un boleto ficticio cuesta 1 unidad y su tabla de premios por unidad es: 0 con probabilidad 0,90; 2 con 0,08; 5 con 0,015; 50 con 0,005. La suma de probabilidades es 1, lo que confirma que la tabla es coherente.

El retorno esperado por boleto es 0·0,90 + 2·0,08 + 5·0,015 + 50·0,005 = 0 + 0,16 + 0,075 + 0,25 = 0,485. Es decir, un RTP de 48,5 %. La desviación típica de un boleto, que mide cuánto se aleja cada boleto de ese promedio, es aproximadamente 3,60. Para mil boletos, el retorno esperado total es 485 y la desviación típica de la suma es aproximadamente 3,60 por raíz de 1.000, es decir, unas 113,8 unidades.

Con una simulación de 2.000 series de 1.000 boletos con semilla fija, el promedio de retorno fue de 486,2, muy cerca de 485, pero los resultados individuales fueron desde 210 hasta 957. El promedio informa, y la dispersión recuerda que cada serie concreta puede alejarse mucho. Por eso el RTP no es una promesa para ninguna persona.

```python
import random
pr = [(0, .90), (2, .08), (5, .015), (50, .005)]
ev = sum(a * b for a, b in pr)
var = sum(b * (a - ev) ** 2 for a, b in pr)
print(ev, var ** .5, (var ** .5) * 1000 ** .5)
random.seed(1)
v = [a for a, _ in pr]; w = [b for _, b in pr]
r = [sum(random.choices(v, w, k=1000)) for _ in range(2000)]
print(sum(r) / 2000, min(r), max(r))
```

### Ejemplo 6: comparar jurisdicciones sin engañarse con una puntuación

Imagina tres columnas de análisis para dos jurisdicciones imaginarias, A y B, y cuatro criterios puntuados de 1 a 5 según la evidencia disponible: claridad de la regla, calidad de las fuentes, vigencia comprobada y controles digitales. Los pesos que decide quien analiza son 3, 2, 2 y 3. A obtiene 4, 5, 3 y 2. B obtiene 3, 2, 4 y 5.

Con esos pesos, A suma 3·4 + 2·5 + 2·3 + 3·2 = 34 y B suma 3·3 + 2·2 + 2·4 + 3·5 = 36, sobre un máximo de 50. Parece que B gana. Pero si todos los pesos valen 1, A suma 14 y B suma 14, un empate. El orden depende de los pesos, y los pesos son una decisión subjetiva de quien analiza.

La conclusión es metodológica: una puntuación única oculta decisiones. Es mejor mostrar la cuadrícula completa y decir qué criterios importan para qué pregunta. Además, estas puntuaciones no miden «calidad del juego» ni dicen dónde conviene jugar; solo ordenan la solidez de la evidencia disponible para un estudio documental.

```python
w = {'regla': 3, 'fuente': 2, 'vigencia': 2, 'controles': 3}
A = {'regla': 4, 'fuente': 5, 'vigencia': 3, 'controles': 2}
B = {'regla': 3, 'fuente': 2, 'vigencia': 4, 'controles': 5}
print(sum(w[k]*A[k] for k in w), sum(w[k]*B[k] for k in w), sum(A.values()), sum(B.values()))
```

### Ejemplo 7: caso de análisis, ¿qué se puede afirmar?

Una nota sin autor dice: «el país X prohibió las loterías en línea el año pasado y las ventas cayeron por eso». Veamos qué contiene. Hay tres afirmaciones mezcladas. La primera es un hecho legal, que se comprueba con el texto de la norma y su fecha. La segunda es un hecho estadístico, que se comprueba con una serie de ventas publicada por una fuente primaria. La tercera es una causa, «por eso», y es una interpretación.

Primero se busca el texto legal. Si existe, se anota su fecha y su alcance: ¿prohíbe todas las loterías en línea o solo las de operadores sin licencia local? Después se busca la serie de ventas. Si cae, se compara con el mismo periodo de años anteriores y con otros factores. La causa solo puede sostenerse si hay un análisis que la respalde y que descarte explicaciones alternativas.

Resultado del ejercicio: de tres afirmaciones, quizá una quede comprobada, otra por verificar y la tercera como interpretación sin respaldo. Escribirlo así no es timidez: es la forma honesta de informar.

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten. Reconocerlos con antelación es la mejor vacuna.

El primero es hablar de «Asia» o de «Oceanía» como si fueran un solo lugar con una sola regla. Son regiones con decenas de jurisdicciones y regímenes muy distintos. La forma de detectarlo es la primera pregunta del método: quién decide. Si la respuesta es «la región», algo falla.

El segundo es tratar un estado de una federación como si fuera el país entero. Un titular que diga «en el país se permite» necesita comprobar si es cierto en todos los estados, y si no, decirlo.

El tercero es confundir país, región administrativa y territorio. Cada categoría tiene su propio sistema, y mezclarlas lleva a cifras que no son comparables. Si ves una tabla que mezcla varias, pregunta qué unidad cuenta cada fila.

El cuarto es creer que el adjetivo «público» significa lo mismo en todas partes. Se desmonta preguntando por cada uno de los tres papeles: operador, autoridad y beneficiario.

El quinto es fiarse del adjetivo «licenciado» o «autorizado» de un anuncio. La comprobación correcta es mirar el registro del regulador y la fecha de la consulta.

El sexto es citar una norma sin fecha o desde una traducción sin origen. Las normas cambian y las traducciones envejecen. Anota siempre fecha, versión y si el texto es el original o una traducción.

El séptimo es leer el RTP como una promesa individual. Es un promedio a largo plazo sobre una cantidad enorme de jugadas. El ejemplo 5 muestra que una serie de mil boletos puede quedar muy lejos del promedio.

El octavo es confundir «probabilidad de ganar algo» con RTP. La primera cuenta boletos premiados; la segunda, dinero devuelto. El ejemplo 3 los separa con cifras.

El noveno es creer que el premio superior anunciado es seguro. En un juego de bolsa común depende de ventas y de acertantes. Hay que preguntar si es garantizado o estimado.

El décimo es convertir la ausencia de fuentes en prueba de que no hay regulación. Es el error de confundir evidencia ausente con evidencia negativa. Se evita anotando «no encontrado» y la lista de lugares donde se buscó.

El undécimo es atribuir una causa a una reforma sin análisis. Que algo ocurra después de algo no demuestra que ocurra por ello. Se necesita comparar con un periodo anterior y con otras explicaciones posibles.

El duodécimo es resumir una comparación en una sola puntuación. El ejemplo 6 muestra que el orden puede cambiar con los pesos. La alternativa es presentar la cuadrícula completa.

El decimotercero es creer que la inteligencia artificial o la computación cuántica pueden predecir un sorteo genuinamente aleatorio. No pueden. Un sorteo bien diseñado no tiene un patrón explotable, y ninguna técnica cambia las probabilidades del juego.

El decimocuarto es leer este bloque como una guía para elegir dónde jugar. No lo es. Es un programa de estudio de método y no recomienda ningún juego ni ningún operador.

## Glosario bilingüe

- **Jurisdicción / jurisdiction**: territorio o ámbito sobre el que una autoridad puede dictar y aplicar normas.
- **Federación / federation**: país formado por estados o territorios con competencias propias.
- **Estado federado / constituent state**: parte de una federación con competencias propias.
- **Región administrativa especial / special administrative region**: territorio con régimen propio dentro de un estado mayor.
- **Regulador / regulator**: organismo que autoriza y vigila una actividad.
- **Operador / operator**: entidad que organiza y vende el juego.
- **Beneficiario / beneficiary**: quien recibe lo que no se reparte en premios.
- **Monopolio / monopoly**: situación en la que solo una entidad puede ofrecer el juego.
- **Concesión / concession**: derecho temporal de explotación otorgado por la autoridad.
- **Licencia / licence**: habilitación con condiciones, que puede revocarse.
- **Autorización / authorisation**: permiso de alcance variable, a veces puntual.
- **Lotería / lottery**: juego de azar con sorteo de combinaciones o de números.
- **Rasca / scratch card**: boleto con premio inmediato al descubrir una zona cubierta.
- **Fondo de premios / prize pool**: parte de lo jugado que se reserva para premios.
- **Bolsa común / pari-mutuel**: sistema en que el premio de un nivel se reparte entre quienes lo aciertan.
- **Premio fijo / fixed prize**: importe establecido de antemano para un nivel.
- **Tasa de retorno al jugador, RTP / return to player**: cociente entre el dinero devuelto en premios y el dinero jugado, a largo plazo.
- **Probabilidad / probability**: medida entre 0 y 1 de lo posible que es un suceso.
- **Combinación / combination**: selección sin orden de elementos de un conjunto.
- **Esperanza / expected value**: promedio ponderado por probabilidades de los resultados posibles.
- **Desviación típica / standard deviation**: medida de cuánto se alejan los resultados de su promedio.
- **Vigencia / validity period**: periodo en que una norma está en vigor.
- **Fuente primaria / primary source**: documento original o cifra publicada por quien la produce.
- **Fuente secundaria / secondary source**: análisis hecho sobre una fuente primaria.
- **Autoexclusión / self-exclusion**: mecanismo voluntario para dejar de poder participar.
- **Verificación de edad / age verification**: comprobación de que una persona puede participar.
- **Auditoría / audit**: revisión independiente de procesos y registros.
- **Evidencia ausente / absence of evidence**: no haber encontrado información sobre algo.
- **Evidencia negativa / evidence of absence**: información fiable de que algo no existe.
- **Reforma / reform**: cambio de una norma o de un sistema.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás distinguir un país, un estado de una federación, una región administrativa y un territorio, y explicar por qué esa distinción cambia lo que se puede afirmar. Podrás escribir «el estado X de tal federación» en lugar de «el país» cuando el dato lo exija.

Podrás aplicar las cuatro preguntas a cualquier jurisdicción: quién decide, qué texto rige, qué controles hay y qué prueba hay. Podrás clasificar una fuente como primaria, secundaria o débil, y decidir qué afirmaciones sostiene.

Podrás calcular cuántas combinaciones tiene un juego de elegir k números entre n, la probabilidad del nivel superior y la probabilidad de que haya al menos un acertante con un número dado de boletos al azar. Podrás calcular el RTP de una tabla de premios, distinguirlo de la probabilidad de ganar algo y explicar por qué es un promedio y no una promesa. Podrás repartir un nivel de bolsa común entre varios acertantes.

Podrás construir una cuadrícula de comparación con celdas vacías honestas, sin reducirla a una puntuación engañosa. Podrás separar hechos, normas, interpretaciones y rumores en un texto, y distinguir evidencia ausente de evidencia negativa. Y, por encima de todo, podrás escribir «por verificar» sin sentirlo como un fracaso.

## El hilo entre las clases

Las dieciséis clases se leen como una sola historia con cuatro actos. En el primero, Australia y Nueva Zelanda sientan el método: se compara una federación con un estado unitario y se aprende a decir de qué nivel se habla. El hilo es la pregunta «quién decide».

En el segundo acto, Japón, Corea del Sur y Singapur sirven para desmontar la palabra «público» y la palabra «licencia». El hilo es la distinción entre operador, autoridad y beneficiario, y entre monopolio, concesión y autorización.

En el tercer acto aparecen las jurisdicciones donde el mapa administrativo es decisivo: Hong Kong, India, Filipinas, China continental y Taiwán. El hilo es la diferencia entre país, estado y región. Después, Tailandia, Vietnam e Indonesia obligan a describir con igual rigor las autorizaciones y las restricciones, y el Pacífico insular entrena el reconocimiento de los huecos de evidencia.

En el cuarto acto, las tres últimas clases cierran el círculo. Los controles digitales comparan, las reformas fechan y el puente hacia B107 traslada el método a otra región. El hilo que une los cuatro actos es el cuaderno de tres columnas: afirmación, procedencia y estado. Cada clase añade filas y ninguna borra el hábito de preguntar por la fuente.

## Debates abiertos y límites

Este bloque deja varias cuestiones sin cerrar, y es sano decirlo. La primera es cómo comparar jurisdicciones de tamaño y naturaleza muy distintos. Comparar un estado pequeño con un país grande puede ser engañoso, y no hay una unidad de comparación universal. Lo razonable es comparar solo lo que es comparable y decir qué se excluye.

La segunda es el valor de las puntuaciones. Algunos estudios comparados las usan para resumir; otros las critican porque ocultan decisiones. No hay consenso, y por eso el bloque propone mostrar la cuadrícula completa.

La tercera es cuánto debe pesar el interés público declarado frente al resultado medido. Que una lotería diga destinar fondos a un fin social no prueba que lo logre. Medirlo exige datos y metodologías que no siempre existen.

La cuarta es el equilibrio entre la libertad de elegir y la protección. Hay posiciones razonables en ambos sentidos, y un programa de estudio no debe imponer una. Lo que sí puede hacer es mostrar qué evidencia existe sobre cada medida y cuán sólida es.

Hay también límites del propio bloque. No sustituye a una consulta jurídica ni a una asesoría financiera. No cubre todos los territorios de la región. No usa cifras reales de ventas, premios o ingresos, porque no podemos garantizar su vigencia. Y los resultados de los ejemplos dependen de supuestos ficticios, como que los boletos se eligen al azar de manera independiente. Cuando los supuestos cambian, los resultados cambian.

## Cómo estudiar el bloque

Una forma razonable de recorrerlo es la siguiente. Primero lee esta guía entera sin detenerte, solo para tener el mapa. Después sigue las clases en el orden de la secuencia, empezando por Australia y Nueva Zelanda, que fijan el método.

En cada clase, antes de leer, escribe tu propia respuesta a las cuatro preguntas con lo que ya sabes y marca lo que no sabes. Esa copia inicial es útil porque después verás qué cambió. Mientras lees, rellena el cuaderno de tres columnas. Al terminar, escribe cinco líneas con lo aprendido y dos con lo que sigue por verificar.

Haz a mano los ejemplos numéricos, al menos los tres primeros, y comprueba después con Python. Si tu resultado no coincide, busca la diferencia antes de seguir: casi siempre es un paso intermedio. Cuando entiendas el ejemplo 5, cambia las probabilidades y mira cómo se mueven el RTP y la dispersión.

Una buena práctica es la sesión corta y frecuente. Treinta o cuarenta minutos, tres veces por semana, funcionan mejor que una maratón. Cada tres clases, repasa el cuaderno y reordena las filas por estado: comprobada, interpretada, por verificar. Verás cómo la tercera columna se reduce a medida que consultas fuentes primarias.

Si estudias en grupo, intercambiad cuadernos y tratad de refutar las afirmaciones del otro con una pregunta: «¿de dónde lo sacas?». Es el mejor entrenamiento. Y si algo te resulta aburrido o abstracto, recuerda que detrás hay una pregunta práctica: cómo saber algo con certeza cuando todo el mundo lo da por sabido.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las dieciséis clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los siete ejemplos de este documento y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Elige un territorio imaginario y escribe las cuatro preguntas con su respuesta o con la nota «por verificar». Calcula las combinaciones de un juego de 5 números entre 30 y la probabilidad del nivel superior. Calcula el RTP de una tabla de premios que inventes y explica por qué no es una promesa. Y redacta tres líneas separando un hecho, una norma y una interpretación a partir de un párrafo de prensa ficticio.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: ninguna de las dieciséis de B45 está desarrollada todavía, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Wasserman, L., *All of Statistics*, Springer: manual general de probabilidad y estadística, útil para combinaciones, esperanza y desviación típica. Consulta en línea no verificada de la edición concreta.
- Zweigert, K. y Kötz, H., *Introducción al derecho comparado*: obra clásica sobre el método de comparar sistemas jurídicos, útil como complemento de B96. Consulta en línea no verificada de la edición y traducción.
- Feller, W., *An Introduction to Probability Theory and Its Applications*, volumen I: clásico de probabilidad discreta, con combinaciones y probabilidad de sucesos. Consulta en línea no verificada.
- Documentación oficial de Python sobre las funciones matemáticas, incluida la de combinaciones, y sobre el módulo de números aleatorios: consulta en línea no verificada de la versión usada.
- Textos legales y informes de los reguladores de cada jurisdicción: son la fuente primaria de este bloque y deben consultarse siempre en su versión vigente y con su fecha; no se citan aquí de forma concreta. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B44 Loterías de Europa](../B44/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B46 Casinos y ruleta →](../B46/README.md)**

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
