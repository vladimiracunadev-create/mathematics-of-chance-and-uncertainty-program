<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 98 — Ética y metodología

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

**[← B97 Contramedidas y política pública](../B97/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B99 Observatorio científico →](../B99/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 98 — Ética y metodología](../../assets/diagramas/bloques/B98.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta que parece sencilla y no lo es: ¿cómo se investiga bien? No hablamos de cuentas ni de fórmulas, sino de las decisiones que rodean a cualquier cálculo. Qué se pregunta, a quién se le pide permiso, qué datos se guardan, quién firma el trabajo, cómo se cuenta lo que no salió y cómo se evita hacer daño.

Un programa sobre azar e incertidumbre necesita este bloque más que otros. Trabajar con probabilidades invita a ver patrones donde hay ruido, a presentar una cifra como si fuera una certeza y a elegir, sin querer, los datos que dan la razón. La ética y el método son el cinturón de seguridad contra esos tres peligros. No frenan la investigación: la hacen creíble.

El bloque tiene dos mitades que se miran entre sí. La primera mitad, el núcleo conceptual, presenta diez ideas básicas: consentimiento, minimización de datos, licencias, autoría, conflictos de interés, revisión por pares, sesgos, investigación responsable, no daño y transparencia. La segunda mitad, de profundización y transferencia, vuelve sobre esas ideas con herramientas más finas. Primero recorre el camino metodológico, desde la pregunta investigable hasta el prerregistro. Después baja a la práctica de los datos, las licencias y la autoría con inteligencia artificial. Al final trata el destino del trabajo: sesgo de publicación, reproducibilidad, resultados nulos, incertidumbre bien comunicada, poblaciones vulnerables, divulgación y una política de no daño.

Una idea sostiene todo lo demás: investigar es una actividad social. Los datos salen de personas, los resultados llegan a personas y las conclusiones cambian decisiones de personas. Por eso la calidad técnica no basta. Un análisis impecable sobre datos obtenidos sin permiso, o una cifra exacta contada de forma engañosa, sigue siendo un mal trabajo.

Esta guía de estudio explica con calma lo que se estudia en cada clase, cómo se conectan entre sí y qué se espera que domines al final. Puedes leerla de corrido, como un pequeño libro, o volver a una sección cuando una clase se te atragante. Cuando una idea necesite números, usaremos datos sintéticos, es decir, inventados para el ejercicio, y los hemos comprobado con código. Nunca se usan datos de personas reales.

Dos advertencias de honestidad antes de seguir. La primera: este bloque enseña conceptos y métodos de análisis, no ofrece asesoría jurídica. Lo que dice una ley de protección de datos, una licencia o un comité de ética depende del país, de la fecha y del texto vigente, y siempre debe consultarse en la fuente. La segunda: el temario de las veintiséis clases está revisado, pero ninguna de ellas está todavía desarrollada. Son fichas por desarrollar. Esta guía las describe, pero no las sustituye ni las certifica.

## Por qué está en ese lugar de la ruta

El bloque tiene un prerrequisito: [B05](../B05/README.md), Lógica y demostración. A primera vista parece raro que la ética dependa de la lógica, pero la conexión es directa. Una hipótesis falsable es una afirmación que puede resultar falsa; para entenderlo hay que saber qué es una proposición, qué es un contraejemplo y por qué una afirmación que nunca puede refutarse no dice nada. La metodología científica es, en buena parte, lógica aplicada a la evidencia.

La justificación del propio bloque es clara: la metodología y la ética deben formar competencias transversales desde el inicio. «Transversal» significa que no es un tema que se estudia una vez y se archiva. Cada bloque posterior del programa, sea de probabilidad, de estadística o de simulación, necesita las mismas preguntas: ¿de dónde vienen los datos?, ¿quién pudo salir perjudicado?, ¿qué pruebas se hicieron además de las que se muestran?

Piensa en el código de circulación. No se aprende al final de la carrera de conducir, sino antes de ponerse al volante. Aquí ocurre lo mismo. Si la primera simulación que haces ya incluye el hábito de anotar la semilla aleatoria, citar la fuente y decir qué no sabes, esos hábitos se vuelven automáticos. Si los dejas para el final, se vuelven un trámite.

Hay además una razón de coherencia con la identidad del programa. Este proyecto es de estudio e investigación y no un servicio de apuestas, de asesoría financiera ni de predicción de sorteos. Esa frontera es ya una decisión ética: se estudia el azar para entenderlo, no para explotarlo ni para vender falsas certezas. El bloque pone nombre y método a esa frontera.

Por último, el bloque funciona como una brújula de revisión. Más adelante, cuando leas un artículo sobre riesgo o una noticia que cita un porcentaje, podrás volver a este bloque y preguntarte con orden: ¿se declaró el plan antes de ver los datos?, ¿hay conflictos de interés?, ¿se muestran los resultados que no salieron?

## Antes de empezar

No necesitas conocimientos técnicos especiales. Te bastan la lógica básica de B05 y la disposición a hacerte preguntas incómodas sobre tu propio trabajo. Esa disposición es, de hecho, la competencia central del bloque.

Hay tres hábitos que conviene empezar a practicar desde hoy. El primero es escribir tus decisiones: qué querías averiguar, qué datos usaste y por qué, qué descartaste. El segundo es separar lo que sabes de lo que supones, con frases como «los datos muestran» frente a «creo que ocurre porque». El tercero es mostrar la duda con honestidad, sin esconderla ni exagerarla.

Algunos términos aparecen con frecuencia y conviene fijarlos. Una **hipótesis** es una afirmación que se pone a prueba. Un **dato personal** es cualquiera que permite identificar a alguien, directa o indirectamente. Una **variable** es una característica que se mide, como la edad o el tiempo de respuesta. Un **sesgo** es una desviación sistemática, es decir, un error que empuja siempre en la misma dirección y no se compensa con más datos. Cada término nuevo se explicará de nuevo cuando aparezca en su clase, y el glosario del final reúne los más importantes con su equivalente en inglés.

Una nota sobre el código. Los ejemplos numéricos usan Python y datos inventados. No necesitas saber programar: basta con leer el resultado y compararlo con el razonamiento. Todo fragmento sirve solo para comprobar una cifra, y puedes ejecutarlo sin riesgo porque no toca archivos ni redes.

Por último, un acuerdo de lectura. Este bloque habla de regulación, derechos de autor y protección de datos, que son campos donde los detalles importan y cambian. Cuando una frase suene a norma concreta, tómala como un concepto que debes comprobar en la fuente oficial de tu país, no como una cita legal. Cuando un tema roce a personas reales o vulnerables, el criterio será siempre el mismo: ante la duda, más cuidado y más consulta, nunca menos.

## Mapa del bloque

El bloque reúne veintiséis clases en dos fases. La primera fase, núcleo conceptual, tiene diez clases con números impares (C01, C03 y así hasta C19). La segunda, profundización y transferencia, tiene dieciséis clases numeradas de C21 a C36. La numeración heredada del programa no indica dificultad. Lo que manda es la secuencia de estudio.

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas indican «ayuda a entender a». Se ve que el método (pregunta, hipótesis, diseño, prerregistro) y el cuidado de las personas (consentimiento, minimización, no daño) confluyen en la comunicación honesta de los resultados.

```mermaid
flowchart TD
  PI[Pregunta investigable] --> HF[Hipótesis y falsación]
  HF --> DE[Diseño experimental y observacional]
  DE --> PR[Prerregistro]
  CO[Consentimiento] --> CD[Consentimiento y protección de datos]
  MI[Minimización de datos] --> MA[Minimización y anonimización]
  CD --> MA
  LI[Licencias] --> LA[Licencias y atribución]
  AU[Autoría] --> AI[Autoría y uso de IA]
  CF[Conflictos] --> CI[Conflictos de interés]
  RP[Revisión por pares] --> SP[Sesgo de publicación]
  SE[Sesgos] --> SP
  SP --> RN[Resultados nulos]
  PR --> RR[Reproducibilidad y replicabilidad]
  RN --> RR
  IR[Investigación responsable] --> TR[Transparencia]
  ND[No daño] --> PV[Poblaciones vulnerables]
  PV --> DV[Divulgación responsable]
  RR --> CU[Comunicación de incertidumbre]
  CU --> DV
  DV --> PN[Política de no daño]
  ND --> PN
```

La primera figura resume el recorrido de una investigación responsable. Hay seis etapas, de la pregunta a la comunicación, y bajo cada una una «puerta»: algo que se comprueba antes de pasar a la siguiente. La flecha punteada de retorno recuerda que una investigación no termina al publicar. Lo comunicado y lo que no resultó concluyente generan nuevas preguntas, réplicas y correcciones.

![Ciclo de una investigación responsable con una puerta ética o metodológica en cada etapa](../../assets/diagrams/B98/01-ciclo-de-investigacion-responsable.svg)

Mira la puerta de la etapa cuatro, el prerregistro. Es la única que se cruza antes de ver los resultados. Eso la hace especial: protege contra la tentación de ajustar la pregunta a lo que salió. Las otras cinco puertas protegen a las personas, a los datos o a los lectores.

La segunda figura muestra por qué hacen falta esas puertas. Es una simulación con datos sintéticos de dos mil estudios sobre un efecto real pequeño. Si se publicaran todos, el promedio sería casi exacto. Si solo se publica lo estadísticamente significativo, apenas llegan trece de cada cien y su promedio resulta unas tres veces mayor que el efecto verdadero. Las barras lo hacen visible de un vistazo. Volveremos a esta figura al hablar del sesgo de publicación, en los conceptos clave y en los ejemplos guiados.

![Cómo el sesgo de publicación infla un efecto pequeño: promedio de todos los estudios frente a promedio de los publicados](../../assets/diagrams/B98/02-sesgo-de-publicacion.svg)

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B98-C01 — Consentimiento](B98-C01.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C03 — Minimización de datos](B98-C03.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C05 — Licencias](B98-C05.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C07 — Autoría](B98-C07.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C09 — Conflictos](B98-C09.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C11 — Revisión por pares](B98-C11.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C13 — Sesgos](B98-C13.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C15 — Investigación responsable](B98-C15.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C17 — No daño](B98-C17.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C19 — Transparencia](B98-C19.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C21 — Pregunta investigable](B98-C21.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C22 — Hipótesis y falsación](B98-C22.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C23 — Diseño experimental y observacional](B98-C23.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C24 — Prerregistro](B98-C24.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C25 — Consentimiento y protección de datos](B98-C25.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C26 — Minimización y anonimización](B98-C26.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C27 — Licencias y atribución](B98-C27.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C28 — Autoría y uso de IA](B98-C28.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C29 — Conflictos de interés](B98-C29.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C30 — Sesgo de publicación](B98-C30.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C31 — Reproducibilidad y replicabilidad](B98-C31.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C32 — Resultados nulos](B98-C32.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C33 — Comunicación de incertidumbre](B98-C33.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C34 — Investigación de poblaciones vulnerables](B98-C34.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C35 — Divulgación responsable](B98-C35.md) | 📝 ficha (por desarrollar) | B05 |
| [B98-C36 — Política de no daño](B98-C36.md) | 📝 ficha (por desarrollar) | B05 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Ninguna de las veintiséis clases está todavía desarrollada: son temario revisado cuyo desarrollo está pendiente. Lo que sigue es una guía de lo que se estudiará, no la clase terminada.

### B98-C01 — Consentimiento

La pregunta de esta clase es cuándo tenemos permiso para usar a alguien como fuente de datos. La idea central es que el consentimiento válido es informado, libre y específico. Informado significa que la persona entiende qué se hará con sus datos. Libre significa que puede negarse sin castigo. Específico significa que el permiso vale para un fin concreto y no para cualquier uso futuro.

Un ejemplo breve: una encuesta escolar que obliga a responder para poder salir al recreo no obtiene consentimiento libre, aunque todos firmen. La clase estudia también que consentir no es un acto único: se puede retirar, y quien investiga debe tener previsto qué ocurre entonces. Lo que más cuesta es distinguir un permiso real de una casilla marcada por inercia. Conecta con la clase C25, que lo conecta con la protección de datos, y con C34, donde el consentimiento se vuelve más delicado.

### B98-C03 — Minimización de datos

La pregunta es cuántos datos hace falta recoger. La respuesta corta es: los mínimos necesarios para la pregunta. La idea central es que cada dato guardado es una responsabilidad. Un dato que no se recoge no puede filtrarse, perderse ni usarse mal.

Un ejemplo breve: para estudiar cuánto tardan las personas en resolver un problema de lógica, el tiempo y la respuesta bastan. El nombre, el correo y la fecha de nacimiento exacta sobran. La clase enseña a hacer un inventario de variables y a justificar cada una frente a la pregunta. Cuesta porque la tentación habitual es recoger todo por si acaso. Esa actitud es cómoda hoy y peligrosa mañana. Prepara el terreno para C26, donde se estudia cómo anonimizar lo que sí se guarda, y se apoya en C01.

### B98-C05 — Licencias

La pregunta es qué se puede hacer con una obra ajena y qué se puede permitir hacer con la propia. Una licencia es el permiso, con condiciones, que su autora o autor concede sobre una obra. La idea central es que sin licencia el valor por defecto suele ser «todos los derechos reservados», y que cada licencia abierta añade permisos concretos.

Un ejemplo breve: una licencia que permite copiar y adaptar a cambio de citar a quien la creó e impide el uso comercial dice algo muy distinto de otra que lo permite todo. En este programa el código es MIT y el contenido original es CC BY-NC-SA 4.0. Lo que más cuesta es entender que «gratis» y «de uso libre» no son sinónimos. La clase se completa con C27, que añade la atribución, y se relaciona con C07.

### B98-C07 — Autoría

La pregunta es quién firma un trabajo y por qué. La autoría no es un premio de cortesía: implica haber contribuido de forma sustancial y asumir la responsabilidad por lo escrito. La idea central es que firmar es responder. Quien aparece como autor responde de los errores, no solo de los méritos.

Un ejemplo breve: quien consiguió la financiación pero no participó en el análisis ni en la redacción no cumple por sí solo el criterio, y se reconoce mejor como agradecimiento. La clase estudia tipos de contribución, el orden de firmas y el problema de las autorías de regalo o de las omitidas. Cuesta porque las normas varían entre disciplinas. Se conecta con C28, donde aparece el uso de IA, y con C09, porque quien firma debe declarar conflictos.

### B98-C09 — Conflictos

La pregunta es qué hacer cuando un interés personal puede inclinar el juicio. Un conflicto de interés es una situación en la que algo, como dinero, amistad o prestigio, podría influir en cómo se investiga o se informa. La idea central es que el conflicto existe aunque nadie haya actuado mal. Por eso la respuesta no es negarlo, sino declararlo.

Un ejemplo breve: quien evalúa un método de simulación y es socia de la empresa que lo vende debe decirlo, y el lector decidirá cuánto pesa. La clase estudia la diferencia entre conflicto real, aparente y potencial. Lo que más cuesta es aceptar que declarar un conflicto no es una confesión. Se continúa en C29 y se relaciona con C07 y con C11.

### B98-C11 — Revisión por pares

La pregunta es cómo se controla la calidad de un trabajo antes y después de publicarlo. En la revisión por pares, otras personas expertas leen el trabajo con ojo crítico y recomiendan aceptarlo, corregirlo o rechazarlo. La idea central es que es un filtro útil pero imperfecto: detecta muchos errores y deja pasar otros.

Un ejemplo breve: un revisor puede señalar que una conclusión no se sigue de los datos mostrados y pedir un análisis adicional. La clase estudia qué hace una buena reseña, qué se espera de quien recibe críticas y cuáles son los límites del sistema, como el trabajo no remunerado o los sesgos de quienes revisan. Cuesta aceptar la crítica sin sentirla como ataque. Conecta con C13, C30 y C31.

### B98-C13 — Sesgos

La pregunta es de qué maneras sistemáticas nos equivocamos al investigar. Un sesgo es una desviación que empuja los resultados en una dirección y no desaparece al repetir. La idea central es que conviene distinguir los sesgos del azar: el azar se promedia con más datos, el sesgo no.

Un ejemplo breve: preguntar por la satisfacción con un curso solo a quienes lo terminaron deja fuera a quienes lo abandonaron, y el resultado sale demasiado optimista. La clase repasa sesgos de selección, de confirmación, de medición y de supervivencia. Lo que más cuesta es verlos en el propio trabajo. Prepara C30 y C31 y se apoya en lo que se vio en C11.

### B98-C15 — Investigación responsable

La pregunta es qué significa investigar con integridad. La idea central es un conjunto de compromisos: honestidad en los datos, rigor en los métodos, respeto por las personas y rendición de cuentas. Frente a estos compromisos están las malas prácticas, como inventar datos, falsificarlos o copiar sin citar.

Un ejemplo breve: borrar discretamente los tres valores que estropean un gráfico es una forma de falsificación, aunque se haga con buena intención. La clase explica también las prácticas dudosas que no llegan a fraude, como probar muchos análisis y mostrar solo el que sale. Cuesta porque la frontera no siempre es nítida. Es la clase paraguas que ordena C01 a C19, y se explica mejor junto a C19.

### B98-C17 — No daño

La pregunta es cómo evitar que una investigación perjudique a alguien. La idea central es el principio de no maleficencia: antes de buscar un beneficio, hay que descartar un daño evitable. El daño puede ser físico, pero también emocional, económico, reputacional o social.

Un ejemplo breve: un estudio con datos sintéticos sobre hábitos de juego puede dañar si se presenta como una manera de ganar. La clase enseña a preguntarse a quién afecta cada decisión, quién carga con los riesgos y quién se lleva los beneficios, y a pesarlo antes de empezar. Lo que más cuesta es anticipar daños indirectos. Conecta con C34, C35 y C36, que lo desarrollan.

### B98-C19 — Transparencia

La pregunta es cuánto de su trabajo debe mostrar quien investiga. La idea central es que un resultado se puede evaluar solo si se conocen los datos, los métodos y las decisiones que lo produjeron. Transparencia no es publicar todo sin criterio, sino mostrar lo que otra persona necesita para juzgar y repetir el trabajo.

Un ejemplo breve: decir «se simularon diez mil lanzamientos» es poco; decir además qué semilla aleatoria se usó, qué versión del programa y qué se hizo con los casos extraños permite repetirlo. Cuesta porque la transparencia da trabajo y expone los errores propios. Cierra el núcleo conceptual y alimenta C24, C31 y C32.

### B98-C21 — Pregunta investigable

La pregunta de esta clase es qué convierte una curiosidad en algo que se puede investigar. Una pregunta investigable es concreta, acotada y respondible con datos que se pueden obtener. La idea central es pasar de «¿el azar es justo?» a algo como «¿cuál es la frecuencia de cada resultado en diez mil lanzamientos simulados de un dado?».

Un ejemplo breve: «¿es peligroso el juego?» es demasiado vaga; «¿cómo cambia el saldo esperado de un jugador ficticio a lo largo de cien rondas?» ya se puede simular. La clase enseña a delimitar población, variable y periodo. Lo que más cuesta es renunciar a preguntas grandes para empezar con una pequeña. Abre la secuencia metodológica y conecta con C22.

### B98-C22 — Hipótesis y falsación

La pregunta es cómo se pone a prueba una idea. Una hipótesis es una afirmación que puede ser falsa; falsación es la posibilidad de refutarla con una observación. La idea central es que una afirmación vale científicamente si dice qué resultado la contradiría.

Un ejemplo breve: «esta moneda está equilibrada» se refuta si en mil lanzamientos sale cara novecientas veces; «las cosas pasan por algo» no se refuta nunca y por eso no se puede investigar. La clase distingue hipótesis nula y alternativa y explica por qué no confirmar no es lo mismo que demostrar. Cuesta porque es contraintuitivo buscar el fallo de lo que creemos. Se basa en la lógica de B05 y sigue en C23.

### B98-C23 — Diseño experimental y observacional

La pregunta es qué estructura debe tener un estudio para poder sacar conclusiones. En un experimento, quien investiga asigna una condición, por ejemplo al azar. En un estudio observacional, observa lo que ya ocurre. La idea central es que solo la asignación aleatoria permite atribuir con fuerza una diferencia a la intervención.

Un ejemplo breve: comparar a quienes eligen estudiar con música frente a quienes no mezcla el efecto de la música con las diferencias entre las personas; asignar la música al azar corta esa mezcla. La clase estudia grupos de control, asignación al azar y confusores. Cuesta porque muchas preguntas éticas impiden experimentar. Sigue a C22 y prepara C24.

### B98-C24 — Prerregistro

La pregunta es cómo evitar cambiar la pregunta después de ver las respuestas. Prerregistrar es dejar por escrito y con fecha, antes de analizar los datos, la hipótesis, el diseño y el plan de análisis. La idea central es que separa el análisis confirmatorio, planificado, del exploratorio, que busca patrones y debe presentarse como tal.

Un ejemplo breve: si se planea comparar dos grupos con una sola prueba y después se ensayan veinte comparaciones, el prerregistro permite ver que diecinueve no estaban previstas. La clase explica qué incluir y por qué no impide explorar, solo obliga a decirlo. Cuesta porque exige decidir antes de saber. Se conecta con C19 y con C31.

### B98-C25 — Consentimiento y protección de datos

La pregunta es cómo se combinan el permiso de las personas y el cuidado de sus datos. La idea central es que consentir no basta: además hay que proteger lo recogido con medidas como el acceso limitado, el almacenamiento seguro y la eliminación a tiempo. Los marcos legales de protección de datos varían según el país y la fecha, y deben consultarse en su texto vigente.

Un ejemplo breve: aun con permiso, guardar una lista de nombres junto a las respuestas en una carpeta compartida abierta es un descuido grave. La clase estudia finalidad, plazo de conservación y derechos de acceso o retirada. Cuesta porque lo técnico y lo legal se mezclan. Retoma C01 y C03 y desemboca en C26.

### B98-C26 — Minimización y anonimización

La pregunta es cómo reducir y disfrazar los datos para que nadie pueda reconocer a una persona. Anonimizar es transformar los datos de modo que no se pueda identificar a nadie; seudonimizar es sustituir identificadores por códigos, pero con una clave que permitiría revertirlo. La idea central es que quitar el nombre no basta: la combinación de edad, código postal y sexo puede identificar a alguien.

Un ejemplo breve: en una tabla pequeña, una sola mujer de cierta edad en un barrio la señala aunque no figure su nombre. La clase presenta ideas como el k-anonimato, que pide que cada combinación aparezca al menos k veces, y la generalización de valores. Cuesta porque anonimizar bien siempre pierde algo de información. Se apoya en C03 y C25.

### B98-C27 — Licencias y atribución

La pregunta es cómo reutilizar con respeto el trabajo ajeno. La atribución es reconocer a la autoría original según lo que pida la licencia, normalmente indicando quién, qué obra, qué licencia y si hubo cambios. La idea central es que citar y licenciar son cosas distintas: se cita para dar crédito académico, se atribuye para cumplir una condición de uso.

Un ejemplo breve: usar un conjunto de datos público exige leer qué permite su licencia antes de combinarlo con otro y volver a publicarlo. La clase estudia la compatibilidad entre licencias, que no siempre es posible, y las obras de dominio público. Cuesta porque los detalles legales cambian por jurisdicción. Retoma C05 y se asocia con C28.

### B98-C28 — Autoría y uso de IA

La pregunta es qué papel puede tener una herramienta de inteligencia artificial en un trabajo firmado. La idea central es que una herramienta no puede responder de lo que produce, así que la responsabilidad queda en quien la usa. Por eso se declara su uso, se revisa cada afirmación y se verifica cada referencia.

Un ejemplo breve: un asistente puede proponer una bibliografía con títulos plausibles pero inexistentes; quien firma debe comprobar que cada obra exista. La clase repasa qué declarar y qué no delegar, como las conclusiones o el juicio ético. Cuesta porque las normas de revistas e instituciones cambian con rapidez y deben consultarse. Retoma C07 y C19.

### B98-C29 — Conflictos de interés

La pregunta es cómo gestionar los conflictos de forma sistemática, más allá de reconocerlos. La idea central es una secuencia: identificar, declarar, valorar y, si hace falta, apartarse. Hay conflictos financieros y no financieros, como la rivalidad académica o las convicciones personales.

Un ejemplo breve: si una persona dirige un estudio y a la vez su familiar cobra por el producto evaluado, debe declararlo y valorar si otra persona debe hacer el análisis. La clase estudia la declaración formal y las medidas de mitigación, como el análisis por ciegas, es decir, sin saber a qué grupo pertenece cada dato. Cuesta porque el conflicto rara vez se percibe en uno mismo. Profundiza C09.

### B98-C30 — Sesgo de publicación

La pregunta es qué ocurre cuando solo se publica una parte de lo investigado. El sesgo de publicación aparece cuando los resultados llamativos o significativos se publican más que los demás. La idea central es que la literatura publicada entonces sobreestima los efectos, como muestra la segunda figura de esta guía.

Un ejemplo breve: si veinte equipos prueban una idea inútil, por azar alguno obtendrá un resultado significativo y solo ese se publicará. La clase repasa el efecto cajón, los diagramas de embudo como herramienta de detección y los remedios, como los informes registrados. Cuesta porque lo que falta es invisible. Se basa en C11 y C13 y desemboca en C32.

### B98-C31 — Reproducibilidad y replicabilidad

La pregunta es si un resultado se puede repetir. Reproducir es obtener el mismo resultado con los mismos datos y el mismo código; replicar es obtenerlo en un estudio nuevo, con datos nuevos. La idea central es que ambas verificaciones responden a preguntas distintas: la primera comprueba el procesamiento, la segunda comprueba la generalidad.

Un ejemplo breve: una simulación que no registra la semilla aleatoria no se puede reproducir ni siquiera por quien la hizo. La clase estudia el control de versiones, los entornos y los datos abiertos, y por qué una réplica fallida no prueba fraude. Cuesta por el trabajo de documentar. Retoma C19, C24 y C30.

### B98-C32 — Resultados nulos

La pregunta es qué valor tiene un estudio que no encontró nada. Un resultado nulo es aquel en el que no se detecta el efecto buscado. La idea central es que «no encontrar» es información cuando el estudio estaba bien diseñado, y que un nulo no prueba que no haya efecto.

Un ejemplo breve: un estudio pequeño sin efecto detectable puede ser compatible tanto con ausencia de efecto como con uno modesto, y decirlo bien lo evita malinterpretar. La clase enseña a informar nulos con sus intervalos de incertidumbre y a distinguir potencia insuficiente de ausencia real. Cuesta porque culturalmente se premia lo positivo. Corrige lo visto en C30 y se enlaza con C33.

### B98-C33 — Comunicación de incertidumbre

La pregunta es cómo contar lo que no se sabe sin confundir a nadie. La idea central es que una cifra sin su margen de error es solo media verdad. Hay que decidir si se expresa con intervalos, con frecuencias naturales o con escalas verbales, y comprobar que el público entiende lo que se quiso decir.

Un ejemplo breve: decir «el efecto es de 58 %» suena firme; decir «entre 53 % y 63 %, con el método usado» muestra la precisión real. La clase estudia gráficos honestos y los riesgos de exagerar o de minimizar. Cuesta porque la gente tiende a pedir certezas. Aprovecha C32 y prepara C35.

### B98-C34 — Investigación de poblaciones vulnerables

La pregunta es qué cuidado adicional merecen las personas que pueden ser presionadas, explotadas o dañadas con más facilidad. Poblaciones vulnerables son, por ejemplo, la infancia, las personas con dificultades de decisión o quienes dependen de quien investiga. La idea central es que el consentimiento y el no daño se vuelven más exigentes.

Un ejemplo breve: pedir a una persona en situación de adicción que participe a cambio de dinero puede restar libertad a su decisión. La clase estudia el permiso de representantes junto con el asentimiento de la persona, la revisión por un comité independiente y la inclusión justa, para no excluir ni explotar. Cuesta porque proteger no debe volverse silenciar. Retoma C01 y C17.

### B98-C35 — Divulgación responsable

La pregunta es cómo contar un hallazgo al público sin hacer daño. Divulgar es traducir un resultado a quien no es especialista. La idea central es que el titular debe aguantar un examen: ¿lo que dice el titular dice lo mismo que los datos?

Un ejemplo breve: una frase como «las rachas se pueden predecir» desinforma si el estudio solo mostró que ciertos patrones aparecen por casualidad. La clase estudia cómo no exagerar, cómo evitar facilitar usos dañinos y cuándo conviene retrasar o limitar la difusión de un detalle. Cuesta equilibrar claridad y exactitud. Retoma C33 y alimenta C36.

### B98-C36 — Política de no daño

La pregunta de cierre es cómo se convierte el no daño en un compromiso escrito y aplicable. Una política de no daño es un documento breve que define qué usos no se aceptan, qué cuidados se exigen y qué se hace ante un incidente. La idea central es que los buenos principios necesitan reglas concretas, responsables y un procedimiento de revisión.

Un ejemplo breve: este programa declara que no es una plataforma de apuestas, que usa solo datos sintéticos y que no tiene conexión con operadores o bancos. La clase pide redactar una política propia para un proyecto imaginario. Cuesta la concreción: pasar de «seremos responsables» a reglas comprobables. Reúne C17, C34 y C35 y cierra el bloque.

## Conceptos clave paso a paso

Unas pocas ideas atraviesan las veintiséis clases. Si las entiendes bien, cada clase nueva es una variación sobre ellas.

### Persona antes que dato

Detrás de cada dato hay una persona, un animal, una institución o un hecho que le importa a alguien. La primera idea del bloque es no olvidarlo. Una tabla de números parece neutra, pero alguien respondió, alguien midió y alguien puede verse afectado por lo que se concluya.

Piensa en una biblioteca que presta libros. Los libros son valiosos, pero la biblioteca existe por quienes los leen. Si trata mal a sus socios, los libros dejan de servir. Con los datos ocurre algo parecido: si se obtienen sin respeto, el trabajo pierde legitimidad, aunque los números sean correctos. El límite de la analogía es que un libro puede devolverse y un dato filtrado no se puede volver a guardar. Esa irreversibilidad es la razón de ser del consentimiento y de la minimización.

### Los cuatro compromisos de una investigación

Casi todo el bloque se resume en cuatro compromisos. El primero es el respeto: consentimiento, protección de datos y cuidado de las poblaciones vulnerables. El segundo es la honestidad: no inventar ni falsificar, declarar conflictos y atribuir bien. El tercero es el rigor: preguntas claras, hipótesis falsables, diseños adecuados y análisis planificados. El cuarto es la rendición de cuentas: transparencia, reproducibilidad y comunicación fiel de la incertidumbre.

Estos compromisos no se pisan, se refuerzan. Un estudio riguroso pero deshonesto engaña. Uno honesto pero descuidado equivoca. Uno honesto y riguroso pero irrespetuoso daña. Las clases del bloque se pueden leer como cuatro formas de cumplir los mismos compromisos.

### Azar frente a sesgo

Esta distinción es la más útil de todo el bloque. El azar es un error que cambia de signo: unas veces se queda corto y otras se pasa, y con más datos tiende a compensarse. El sesgo es un error con dirección fija: siempre empuja hacia el mismo lado y más datos no lo arreglan, solo lo hacen parecer más sólido.

Imagina una balanza que marca dos gramos de más. Pesar mil veces no la corrige; solo te da una medida muy precisa de un valor equivocado. Un buen diseño intenta eliminar el sesgo antes de recoger datos, porque después casi nunca se puede arreglar. La analogía tiene un límite: en una balanza el sesgo se descubre comparando con otra, mientras que en una encuesta a veces no existe esa segunda balanza.

### Falsable no significa falso

Una hipótesis falsable es la que podría resultar falsa si los datos fueran de cierto modo. Esa es su virtud. «Esta moneda está equilibrada» es falsable: mil lanzamientos con novecientas caras la contradicen. «Hay un patrón oculto que solo ven los iniciados» no lo es, porque cualquier resultado se interpreta a su favor.

Conviene entender la asimetría. Un resultado compatible con la hipótesis no la demuestra; un resultado incompatible la pone seriamente en duda. Por eso la ciencia avanza más por intentos de refutación que por acumulación de confirmaciones. Esa idea está asociada a la tradición del filósofo Karl Popper, cuya obra aparece en las referencias.

### Confirmar frente a explorar

Hay dos modos de trabajar con datos. En el modo confirmatorio se parte de una hipótesis y de un plan fijados antes de mirar; el resultado responde a esa pregunta. En el modo exploratorio se mira primero y se buscan patrones; los hallazgos son pistas que deben confirmarse con datos nuevos.

Ambos son legítimos. El problema aparece cuando se presenta un hallazgo exploratorio como si hubiera sido planeado. El número de pruebas hechas importa: si se prueban veinte comparaciones con un umbral del cinco por ciento, es muy probable que alguna salga «significativa» por simple azar, como se calcula en el primer ejemplo guiado. El prerregistro sirve precisamente para marcar esa frontera.

### Qué significa «significativo»

Un resultado «estadísticamente significativo» quiere decir que, si no hubiera ningún efecto, sería poco frecuente ver datos tan extremos como los observados. No quiere decir que el efecto sea grande, ni importante, ni cierto. Tampoco dice la probabilidad de que la hipótesis sea verdadera.

Esta confusión es una de las más repetidas, y por eso asociaciones profesionales han publicado advertencias sobre el uso del valor p, como la que aparece en las referencias. En el bloque la usamos con cautela: la significación es una herramienta de filtrado, no un sello de verdad. Y cuando solo se publican los resultados que la cumplen, aparece el sesgo de publicación.

### El filtro que deforma

Veamos el sesgo de publicación con una imagen. Dos mil equipos estudian el mismo efecto real, que es pequeño. Por azar, unos obtienen una estimación mayor que la real y otros menor. Si se publicaran todos, el promedio caería cerca de la verdad. Pero la revista solo acepta los resultados significativos, y con un efecto pequeño y pocos datos, un resultado solo es significativo si resultó por casualidad bastante mayor que el real.

Así, el promedio de lo publicado es mucho mayor que el efecto verdadero. La figura 2 lo muestra con una simulación sintética. Este mecanismo explica por qué muchos hallazgos publicados parecen más fuertes que sus réplicas. No requiere que nadie haga trampa: basta con que el filtro exista.

### Datos personales, identificables y anonimizados

No todo dato personal es un nombre. Un dato personal es cualquiera que permita reconocer a alguien, directamente o combinado con otros. El código postal, la fecha de nacimiento y el sexo, juntos, pueden bastar para señalar a una persona en una tabla pequeña. A estos se les llama cuasi-identificadores.

La seudonimización sustituye los identificadores directos por códigos, pero conserva la posibilidad de volver atrás con una clave. La anonimización verdadera impide reidentificar a nadie con medios razonables. La diferencia es de grado y se evalúa caso por caso. En el cuarto ejemplo guiado verás cómo se mide con k-anonimato, una idea formulada por Latanya Sweeney, que aparece en las referencias.

### Licencia, cita y atribución

Tres palabras que se confunden. La licencia es el permiso con condiciones que se concede sobre una obra. La cita es el reconocimiento académico de que una idea o un dato proviene de otra fuente. La atribución es el cumplimiento de la condición de una licencia que pide mencionar a quien creó la obra.

Un mismo gesto, como escribir el nombre de quien hizo una figura, puede cumplir las tres cosas o solo una. Lo importante es saber qué exige cada obra concreta, porque dos licencias abiertas pueden tener condiciones incompatibles entre sí. Lo que no está licenciado de forma explícita no debe asumirse libre.

### La incertidumbre es parte del resultado

Un resultado científico no es un número, es un número con su margen. Un intervalo de confianza, por ejemplo, resume los valores del parámetro que son razonablemente compatibles con los datos y el método. Comunicarlo bien significa dar el intervalo, decir qué supone el método y no cambiarlo por una frase más cómoda.

Hay dos errores simétricos. Uno es exagerar la certeza, que da titulares seguros pero falsos. El otro es esconderse tras la duda, hasta que el mensaje no sirve para decidir nada. La competencia que enseña el bloque es el término medio: decir lo que se sabe, lo que no y cuánto cuesta equivocarse.

### Tres formas de equivocarse con honestidad y tres sin ella

Conviene distinguir el error honesto de la mala práctica. Un error honesto es un fallo de cálculo, una mala interpretación o un dato mal etiquetado; se corrige y se avisa. La mala práctica es seleccionar lo que conviene, ocultar pruebas que no salieron o cambiar la pregunta tras ver los datos. El fraude es inventar o falsificar.

La diferencia no está en el resultado sino en la actitud ante el error. Quien lo descubre y lo comunica protege a quienes lo leen. Quien lo descubre y lo esconde, no. Por eso las revistas tienen mecanismos de corrección, y por eso corregir públicamente es una señal de calidad, no de debilidad.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos y usan datos sintéticos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: cuántas comparaciones hacen falta para «encontrar algo»

Un equipo prueba una idea que en realidad no tiene ningún efecto. Compara dos grupos con un umbral del cinco por ciento, que es lo habitual. La probabilidad de que una sola comparación salga significativa por azar es 0,05.

Paso 1: la probabilidad de que una comparación no salga significativa es 1 menos 0,05, es decir, 0,95. Paso 2: con cinco comparaciones independientes, la probabilidad de que ninguna salga significativa es 0,95 elevado a 5, que es 0,774. Por tanto, la probabilidad de que al menos una salga es 1 menos 0,774, aproximadamente 0,226. Paso 3: con veinte comparaciones, 0,95 elevado a 20 es 0,358, y la probabilidad de al menos un falso hallazgo es 0,6415.

Es decir, con veinte pruebas hay casi dos posibilidades entre tres de «descubrir» algo que no existe. Una corrección sencilla es dividir el umbral entre el número de pruebas: 0,05 entre 20 es 0,0025, y con ese umbral cada comparación es mucho más exigente. Lo importante, sin embargo, es registrar cuántas pruebas se hicieron, y por eso existe el prerregistro.

```python
for k in (1, 5, 20):
    print(k, round(1 - 0.95**k, 4))   # 0.05, 0.2262, 0.6415
print(0.05 / 20)                       # 0.0025
```

### Ejemplo 2: cuántos hallazgos significativos son verdaderos

Supongamos un campo donde, entre las hipótesis que se prueban, solo una de cada diez es verdadera. Los estudios tienen una potencia del 80 %, es decir, detectan el efecto real el 80 % de las veces, y el umbral es el 5 %. Preguntamos: de los resultados significativos, ¿qué proporción corresponde a efectos reales?

Imagina mil hipótesis. Cien son verdaderas y novecientas falsas. De las cien verdaderas, el 80 % da significativo: ochenta. De las novecientas falsas, el 5 % da significativo por azar: cuarenta y cinco. En total hay 125 resultados significativos, de los cuales 80 son reales. La proporción es 80 entre 125, es decir, 0,64.

Solo el 64 % de los hallazgos significativos son verdaderos, aunque cada prueba individual parecía fiable. Si la mitad de las hipótesis fueran verdaderas, la proporción subiría a 0,9412. La lección es que el valor de un resultado depende de lo plausible que fuera de antemano y de cuántas pruebas se intentaron, no solo de su significación.

```python
p, pot, a = 0.10, 0.80, 0.05
print(round(p*pot / (p*pot + (1-p)*a), 4))   # 0.64
```

### Ejemplo 3: simular el sesgo de publicación

Simulamos dos mil estudios. En cada uno hay dos grupos de treinta personas sintéticas y el efecto real es 0,2 desviaciones típicas, es decir, una diferencia pequeña. Cada estudio estima la diferencia de medias y su estadístico z, que es la diferencia dividida entre su error estándar. Se considera significativo si z supera 1,96.

El resultado de la simulación, con semilla 98, es el siguiente. El promedio de las dos mil estimaciones es 0,205, casi igual al efecto real. Pero solo 260 estudios, el 13 %, resultan significativos, y su promedio es 0,611. Si la literatura solo contiene esos 260, quien la lea concluirá que el efecto ronda 0,6, tres veces el verdadero.

Obsérvese que nadie falsificó nada: cada estudio fue honesto. El sesgo nace del filtro. Remedios posibles son publicar todos los resultados, prerregistrar o resumir todos los estudios hechos, no solo los publicados. La semilla fija permite que otra persona repita exactamente estas cifras, lo cual es reproducibilidad en miniatura.

```python
import random, math, statistics as st
random.seed(98)
def estudio(n, d):
    a = [random.gauss(0, 1) for _ in range(n)]
    b = [random.gauss(d, 1) for _ in range(n)]
    dif = st.mean(b) - st.mean(a)
    se = math.sqrt(st.variance(a)/n + st.variance(b)/n)
    return dif, dif/se
res = [estudio(30, 0.2) for _ in range(2000)]
pub = [r[0] for r in res if r[1] > 1.96]
print(round(st.mean(r[0] for r in res), 3), len(pub), round(st.mean(pub), 3))
```

### Ejemplo 4: medir el riesgo de reidentificación con k-anonimato

Una tabla sintética tiene diez filas con tres columnas: franja de edad, código postal y sexo, además de una respuesta que no mostramos. Las combinaciones son estas: 30-39, 8001, mujer, dos filas; 30-39, 8001, hombre, dos; 40-49, 8002, hombre, tres; 40-49, 8002, mujer, una; 50-59, 8003, mujer, una; 50-59, 8003, hombre, una.

El k de una tabla es el tamaño del grupo más pequeño que comparte la misma combinación. Aquí hay grupos de uno: la mujer de 40-49 en 8002 está sola, y también quienes tienen 50-59. Por tanto k vale 1: esas personas quedan expuestas, porque quien conozca su edad, barrio y sexo las señala.

Primera mejora: quitar la columna sexo. Ahora las combinaciones son 30-39 con 4 filas, 40-49 con 4 y 50-59 con 2, y el mínimo es 2. Hemos pasado de k = 1 a k = 2 perdiendo una variable. Se puede seguir: agrupar las edades en una sola banda mayor daría k = 10. Cada paso gana protección y pierde detalle; elegir el punto intermedio es una decisión que se justifica frente a la pregunta de investigación.

```python
from collections import Counter
filas = [("30-39","8001","F")]*2 + [("30-39","8001","M")]*2 + [("40-49","8002","M")]*3 \
      + [("40-49","8002","F")] + [("50-59","8003","F")] + [("50-59","8003","M")]
print(min(Counter(filas).values()))                      # 1
print(min(Counter((e, c) for e, c, s in filas).values()))  # 2
```

### Ejemplo 5: comunicar una proporción con su incertidumbre

Una encuesta sintética a 400 personas encuentra que 232 prefieren una opción. La proporción observada es 232 entre 400, es decir, 0,58. El error estándar aproximado de una proporción es la raíz de p por (1 menos p) entre n. Con p = 0,58 y n = 400, sale la raíz de 0,2436 entre 400, que es 0,0247.

Un intervalo aproximado del 95 % se obtiene sumando y restando 1,96 veces ese error: 0,58 menos 0,0484 y más 0,0484. Da de 0,532 a 0,628, es decir, de 53,2 % a 62,8 %. Comunicación honesta: «alrededor del 58 %, con valores compatibles entre el 53 % y el 63 % en esta muestra». Decir «el 58 % prefiere la opción» omite la parte esencial.

Un límite que hay que declarar: el intervalo supone una muestra aleatoria sencilla y sin sesgo de selección. Si la encuesta se hizo solo entre quienes contestaron voluntariamente, el intervalo describe bien el azar del muestreo, pero no corrige el sesgo. Por eso la incertidumbre estadística y la incertidumbre del diseño se comunican por separado.

```python
import math
n, x = 400, 232
p = x / n; se = math.sqrt(p*(1-p)/n)
print(p, round(se, 4), round(p-1.96*se, 3), round(p+1.96*se, 3))   # 0.58 0.0247 0.532 0.628
```

### Ejemplo 6: un caso de análisis ético sin números

Una estudiante quiere estudiar cómo varían las rachas de resultados en juegos de azar y propone pedir a un grupo de jugadores reales que le envíen sus historiales de apuestas. Analicemos el plan con las puertas de la primera figura.

Pregunta: es investigable si se acota, por ejemplo, a «cómo se distribuye la longitud de las rachas en una secuencia aleatoria», cosa que se puede simular sin personas. Hipótesis: «las rachas largas son tan frecuentes como predice un modelo de moneda justa», que es falsable. Diseño: con datos reales de apuestas habría consentimiento, riesgo de identificar a personas vulnerables y posible daño económico si se divulgan; con datos simulados, ninguno. Minimización: ¿hacen falta nombres, importes o ubicación? No. Conflicto de interés: ¿recibe algo de un operador? Si fuera así, debe declararlo.

La conclusión del análisis no es «prohibido», sino «cambiar el diseño»: los datos sintéticos responden a la misma pregunta sin exponer a nadie. Esta es la mentalidad del programa, que usa solo datos sintéticos o públicos autorizados y que no se conecta con operadores ni bancos. Fíjate en que el resultado de una reflexión ética puede ser un diseño mejor, no un freno.

## Errores frecuentes y malentendidos

**«Si firmaron, hubo consentimiento».** Una firma no basta. Si la persona no entendió, no pudo negarse o el permiso era genérico, el consentimiento no es válido. Lo que importa es la comprensión y la libertad, no el papel.

**«Anonimizar es borrar el nombre».** Quitar el nombre solo elimina el identificador directo. En tablas pequeñas, la combinación de edad, lugar y sexo puede señalar a alguien. Por eso se mide el riesgo con ideas como el k-anonimato.

**«Si un dato es público, puedo usarlo como quiera».** Que algo sea accesible no significa que sea libre. Los datos públicos tienen condiciones de uso, y combinarlos puede crear un riesgo que cada uno por separado no tenía.

**«Declarar un conflicto de interés es admitir que hice trampa».** Es lo contrario. Declararlo permite al lector valorar el trabajo con información completa. El conflicto no declarado es el problema.

**«La autoría premia a quien más ayudó con recursos».** La autoría se basa en la contribución intelectual sustancial y en la responsabilidad. Conseguir fondos o ceder un laboratorio se agradece, pero por sí solo no suele cumplir el criterio.

**«Una herramienta de IA puede figurar como autora».** Una herramienta no puede asumir responsabilidad. Quien la usa responde del texto, de las citas y de los datos. Se declara el uso y se verifica todo lo que produce.

**«Un resultado significativo es un resultado importante».** Significativo solo dice que sería raro ver ese dato si no hubiera efecto. Un efecto diminuto puede ser significativo con muestras enormes, y un efecto grande puede no serlo con muestras pequeñas.

**«Un resultado nulo demuestra que no hay efecto».** No. Puede ser compatible con ausencia de efecto o con uno pequeño que el estudio no pudo detectar. Hay que mirar el intervalo y la potencia.

**«Prerregistrar impide explorar».** No impide nada. Pide separar lo planeado de lo explorado y decirlo. La exploración es valiosa, siempre que se presente como tal.

**«Reproducible y replicable son lo mismo».** Reproducir es repetir el análisis con los mismos datos; replicar es repetir el estudio con datos nuevos. Una cosa no sustituye a la otra.

**«Una réplica fallida demuestra fraude».** Casi nunca. Puede deberse al azar, a diferencias en la población o a un efecto menor del publicado, que es justo lo que predice el sesgo de publicación.

**«Proteger a las poblaciones vulnerables es excluirlas».** Excluir sin razón también es injusto, porque priva a esas personas de los beneficios de la investigación. La solución es incluir con salvaguardas adicionales.

**«Divulgar es simplificar sin límite».** Simplificar sí; falsear no. Un titular puede ser breve y fiel a la vez. Si la frase sencilla dice otra cosa que los datos, ya no es divulgación sino un error.

**«La ética es un trámite que se hace al final».** Las decisiones éticas se toman al formular la pregunta, al diseñar y al recoger datos. Cuando se dejan para el final, a menudo ya es tarde para corregirlas.

## Glosario bilingüe

- **Consentimiento informado / informed consent**: permiso libre y específico de una persona, dado tras entender qué se hará con sus datos.
- **Minimización de datos / data minimization**: recoger y guardar solo lo necesario para la pregunta.
- **Dato personal / personal data**: información que permite identificar a alguien, directa o indirectamente.
- **Cuasi-identificador / quasi-identifier**: dato que, combinado con otros, puede señalar a una persona.
- **Seudonimización / pseudonymization**: sustituir identificadores por códigos conservando una clave de reversión.
- **Anonimización / anonymization**: transformar los datos para que no se pueda identificar a nadie.
- **K-anonimato / k-anonymity**: propiedad por la que cada combinación de cuasi-identificadores aparece al menos k veces.
- **Licencia / license**: permiso con condiciones sobre el uso de una obra.
- **Atribución / attribution**: reconocimiento de la autoría original según una licencia.
- **Dominio público / public domain**: obras sin derechos de explotación vigentes.
- **Autoría / authorship**: responsabilidad y reconocimiento por una contribución sustancial.
- **Conflicto de interés / conflict of interest**: situación en la que un interés personal puede influir en el juicio.
- **Revisión por pares / peer review**: evaluación de un trabajo por personas expertas ajenas a él.
- **Sesgo / bias**: error sistemático con dirección fija.
- **Sesgo de selección / selection bias**: sesgo por quién entra o queda fuera de la muestra.
- **Sesgo de confirmación / confirmation bias**: tendencia a favorecer lo que confirma lo que ya creemos.
- **Integridad científica / research integrity**: conjunto de compromisos de honestidad y rigor al investigar.
- **Fabricación y falsificación / fabrication and falsification**: inventar o alterar datos o resultados.
- **No maleficencia / non-maleficence**: principio de evitar causar daño.
- **Transparencia / transparency**: mostrar datos, métodos y decisiones para que otros puedan evaluar el trabajo.
- **Pregunta investigable / researchable question**: pregunta concreta que puede responderse con datos obtenibles.
- **Hipótesis / hypothesis**: afirmación que se pone a prueba.
- **Falsación / falsification**: posibilidad de refutar una hipótesis con una observación.
- **Hipótesis nula / null hypothesis**: hipótesis de ausencia de efecto que se contrasta.
- **Diseño experimental / experimental design**: estudio en que quien investiga asigna la condición.
- **Estudio observacional / observational study**: estudio que observa sin asignar condiciones.
- **Confusor / confounder**: variable que mezcla su efecto con el que se estudia.
- **Asignación aleatoria / random assignment**: reparto al azar de las personas entre condiciones.
- **Prerregistro / preregistration**: plan fechado antes de analizar los datos.
- **Análisis exploratorio / exploratory analysis**: búsqueda de patrones sin hipótesis previa.
- **Valor p / p-value**: probabilidad de ver datos al menos tan extremos si no hubiera efecto.
- **Potencia estadística / statistical power**: probabilidad de detectar un efecto que existe.
- **Intervalo de confianza / confidence interval**: rango de valores compatibles con los datos y el método.
- **Sesgo de publicación / publication bias**: tendencia a publicar más los resultados llamativos.
- **Efecto cajón / file-drawer effect**: resultados guardados sin publicar.
- **Reproducibilidad / reproducibility**: obtener lo mismo con los mismos datos y código.
- **Replicabilidad / replicability**: obtener lo mismo con datos nuevos.
- **Resultado nulo / null result**: estudio sin efecto detectable.
- **Población vulnerable / vulnerable population**: grupo con mayor riesgo de presión o daño.
- **Divulgación / science communication**: traducción de un resultado para un público no especialista.
- **Política de no daño / do-no-harm policy**: reglas escritas para evitar perjuicios.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente. Cada punto se comprueba con los ejemplos guiados y con la autoevaluación.

Podrás explicar qué hace válido un consentimiento y detectar uno que no lo es. Podrás decidir qué datos recoger y cuáles no, y evaluar con k-anonimato si una tabla protege a las personas. Podrás leer una licencia con atención, distinguir cita de atribución y dar crédito correcto a datos, código y figuras ajenos.

Podrás justificar quién merece figurar como autor, declarar un conflicto de interés y describir cómo se usa una herramienta de inteligencia artificial sin ocultarlo. Podrás explicar qué hace y qué no hace la revisión por pares, y nombrar sesgos típicos con un ejemplo de cada uno.

Podrás convertir una curiosidad en una pregunta investigable, formular una hipótesis falsable y elegir entre un diseño experimental y uno observacional con sus límites. Podrás redactar un plan de prerregistro sencillo y separar lo confirmatorio de lo exploratorio.

Podrás calcular cuántos falsos hallazgos esperar al probar muchas hipótesis, explicar el sesgo de publicación con una simulación y distinguir reproducir de replicar. Podrás informar un resultado nulo sin exagerarlo y comunicar una cifra con su intervalo.

Y, por encima de todo, podrás revisar un trabajo ajeno o propio con un orden claro: de dónde vienen los datos, a quién afecta, qué se planificó, qué se probó, qué se oculta y qué se dice. Esa capacidad es la que se llevan los bloques siguientes.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con las personas: el consentimiento nos dice cuándo podemos usar sus datos, y la minimización nos recuerda que no debemos tomar más de la cuenta. De ahí pasamos a las obras y a los créditos, con las licencias y la autoría, y a los intereses que pueden torcer el juicio, con los conflictos.

Con ese suelo firme llega el control de calidad: la revisión por pares y el estudio de los sesgos. La clase de investigación responsable reúne todo en un conjunto de compromisos, la de no daño aporta el criterio central y la de transparencia explica cómo mostrar el trabajo para que otros lo evalúen. Así se cierra el núcleo conceptual.

La segunda fase desmonta la primera pieza a pieza. Primero el método: una pregunta investigable lleva a una hipótesis falsable, que pide un diseño adecuado y un plan fechado antes de mirar los datos. Después las personas y los datos: consentimiento con protección, minimización con anonimización, licencias con atribución, autoría con IA, conflictos con su gestión.

El último tramo sigue el viaje del resultado. Se publica o no, y de ahí el sesgo de publicación. Se repite o no, y de ahí la reproducibilidad. Si no encontró nada, hay que saber contar un resultado nulo. Hay que decir la incertidumbre. Si el estudio toca a poblaciones vulnerables, se exige más cuidado. Al divulgar, se evita exagerar. Y todo termina en una política de no daño, que convierte los principios en reglas.

Hay tres hilos que cruzan las dos fases. El primero es la honestidad: no inventar, no ocultar, no exagerar. El segundo es la anticipación: decidir antes de ver, y proteger antes de recoger. El tercero es la verificabilidad: dejar rastro para que otros puedan comprobar. Cuando una clase te parezca aislada, busca cuál de los tres hilos la sostiene.

## Debates abiertos y límites

El bloque no tiene respuestas cerradas en todo, y conviene decirlo. Uno de los debates abiertos es cuánto pesa cada tipo de evidencia. Algunas comunidades dan mucho valor al prerregistro; otras señalan que puede ser rígido para investigación muy exploratoria. Lo razonable es adaptar el nivel de planificación al tipo de pregunta.

Otro debate trata del valor p y la significación. Hay propuestas de abandonar el umbral fijo, de cambiarlo o de sustituirlo por intervalos y por métodos bayesianos. No existe un consenso absoluto, y por eso el bloque insiste en entender qué mide cada herramienta antes de elegir una.

También se discute cuánta apertura es conveniente. Compartir datos favorece la reproducibilidad, pero puede chocar con la privacidad. Lo ético exige a veces reservar datos y compartir a cambio código, documentación y datos sintéticos equivalentes. La anonimización tiene un límite real: con suficientes datos externos, casi cualquier base puede reidentificarse en alguna medida, y por eso se habla de reducir el riesgo, no de eliminarlo.

El uso de inteligencia artificial en la investigación es un campo que cambia rápido. Las normas sobre qué declarar, cómo citar y qué no delegar varían entre revistas, universidades y países, y pueden quedar desfasadas en poco tiempo. Lo estable es el principio: la responsabilidad no se delega.

Un límite importante es el jurídico. Lo que dicen las leyes de protección de datos, los derechos de autor o las normas de comités de ética depende de la jurisdicción y de la fecha. Este bloque explica conceptos y métodos de análisis, no da asesoría legal ni sustituye a un comité o a un profesional. Ante un caso real, se consultan los textos vigentes y a las personas competentes.

Por último, el límite de la propia ética: seguir una lista no garantiza actuar bien. Hay casos en que dos principios chocan, por ejemplo transparencia y privacidad, o inclusión y protección. En esos casos no hay fórmula; hay deliberación, registro de las razones y disposición a corregir. Una investigación madura no es la que nunca duda, sino la que sabe cómo decidir y cómo rectificar.

## Cómo estudiar el bloque

Empieza leyendo esta guía de punta a punta, sin detenerte. Tras esa primera lectura, vuelve a las secciones que más te interesen. Las clases tienen un orden de estudio, que es el del mapa y la tabla; síguelo en lugar de saltar por los números.

Una buena rutina por clase tiene cuatro pasos. Primero, léela sin prisa y subraya la idea central. Segundo, inventa un caso propio con datos ficticios que la ilustre. Tercero, busca su error típico, que casi siempre está en la sección de errores frecuentes. Cuarto, explica la clase en voz alta como si se la contaras a alguien que no sabe nada del tema.

Aprovecha el código. Los ejemplos de esta guía son cortos: ejecútalos, cambia un número y observa qué cambia. Prueba, por ejemplo, otra semilla en la simulación del sesgo de publicación, o un tamaño de muestra distinto, y mira cómo se mueven el porcentaje de estudios publicados y su promedio. Verás por qué la potencia importa.

Practica el análisis de casos. Toma una noticia con una cifra y pasa por las seis puertas de la primera figura: pregunta, hipótesis, diseño, prerregistro, datos y comunicación. Anota qué sabes y qué no. Si puedes, discútelo con otra persona; la ética se aprende mejor conversando.

Haz la autoevaluación del bloque cuando hayas leído una vez todo el material. Contesta primero por tu cuenta y solo después lee la respuesta. Para cada pregunta fallada, vuelve a la clase correspondiente y reformula la idea con tus palabras.

Un último consejo de ánimo. Este bloque puede sentirse incómodo porque pide cuestionar decisiones propias. Esa incomodidad es la señal de que funciona. No se trata de volverse sospechoso de todo, sino de adquirir el hábito de explicar cada decisión.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintiséis clases en su secuencia y has resuelto sus ejercicios. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento y justificar cada paso.

Como prueba final, intenta lo siguiente sin mirar. Calcula la probabilidad de al menos un falso positivo en veinte pruebas. Explica por qué solo dos de cada tres hallazgos significativos pueden ser verdaderos en un campo con pocas hipótesis ciertas. Describe con tus palabras por qué el promedio de lo publicado exagera el efecto. Mide el k de una tabla pequeña y propón cómo mejorarlo. Redacta, en cinco líneas, una política de no daño para un proyecto de simulación con datos sintéticos.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas. Ninguna de las veintiséis clases está desarrollada todavía, y ninguna se considerará completa sin una revisión humana independiente.

## Referencias

- National Commission for the Protection of Human Subjects, *The Belmont Report* (1979): documento fundacional sobre respeto por las personas, beneficencia y justicia en la investigación con personas. Consulta en línea no verificada de la edición.
- World Medical Association, *Declaración de Helsinki*: principios éticos para la investigación médica con seres humanos, revisada varias veces. Consulta en línea no verificada de la versión vigente.
- Popper, K., *La lógica de la investigación científica*: obra clásica sobre falsabilidad. Consulta en línea no verificada de la edición.
- Ioannidis, J. P. A., «Why Most Published Research Findings Are False», *PLoS Medicine* (2005): ensayo sobre cómo el sesgo y la baja plausibilidad previa afectan a los hallazgos publicados. Consulta en línea no verificada.
- Open Science Collaboration, «Estimating the reproducibility of psychological science», *Science* (2015): proyecto de réplica a gran escala. Consulta en línea no verificada.
- Wasserstein, R. y Lazar, N., «The ASA's Statement on p-Values: Context, Process, and Purpose», *The American Statistician* (2016): advertencias sobre el uso del valor p. Consulta en línea no verificada.
- Sweeney, L., «k-anonymity: a model for protecting privacy», *International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems* (2002). Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B97 Contramedidas y política pública](../B97/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B99 Observatorio científico →](../B99/README.md)**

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
