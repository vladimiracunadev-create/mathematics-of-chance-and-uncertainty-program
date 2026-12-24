<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 52 — Datos hípicos

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 117 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-117-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B51 Hípica: estructura](../B51/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B53 Modelos hípicos →](../B53/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 52 — Datos hípicos](../../assets/diagramas/bloques/B52.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque trata de los datos, no de los caballos. Más exactamente, trata de cómo se guardan, se limpian y se interpretan los datos de carreras hípicas antes de hacer con ellos cualquier estudio. Un estudio serio, sea una descripción, un modelo estadístico o una simulación, solo vale lo que valen las tablas sobre las que se apoya. Si las tablas están mal construidas, el análisis más elegante llega a conclusiones equivocadas con mucha seguridad.

Pensemos en lo que parece una tabla sencilla: una fila por caballo y por carrera, con la fecha, la distancia, el tiempo y el puesto. Casi todo en esa tabla es traicionero. El mismo caballo puede aparecer con tres grafías de su nombre. Un caballo puede cambiar de nombre y seguir siendo el mismo animal. Un tiempo puede estar en minutos y segundos en una fuente y en segundos puros en otra. La distancia puede venir en metros, en estadios o en millas. Una carrera puede haberse anulado y revisado después. Y una variable que hoy parece un simple número, como el peso declarado, quizá no se conocía en el momento en que se quería usar.

El bloque recorre todos esos problemas en orden. Empieza por los identificadores y el historial, sigue con las variables temporales, los datos ausentes y los datos censurados, y pasa a la calidad, la deriva y el sesgo de selección. Después habla de licencias y de datasets sintéticos. La segunda mitad profundiza: el modelo relacional que une caballo, carrera y participante, la deduplicación de identidades, los cambios de nombre, las unidades y las superficies, la fecha en que cada variable estaba disponible, los faltantes que no son aleatorios, los resultados anulados, la separación temporal entre entrenamiento y prueba, las variables derivadas sin fuga de información, los contratos de datos, el linaje de las fuentes y los conjuntos sintéticos de referencia.

Conviene aclarar de entrada qué no es este bloque. No es una guía para apostar. No contiene recomendaciones de ningún tipo sobre qué caballo elegir ni sobre cómo ganar dinero. Es un programa de aprendizaje y de investigación. Los datos que usaremos son sintéticos o de ejemplo, inventados para enseñar, y no se conectan con ningún operador, banco ni servicio real. Si un dato concreto, una norma o una cifra del mundo real importara, habría que consultarlo en su fuente primaria y comprobar su vigencia.

La justificación del bloque cabe en una frase: la calidad y la temporalidad del dato hípico son condiciones de cualquier estudio. «Calidad» quiere decir que el dato es completo, coherente y trazable. «Temporalidad» quiere decir que sabemos cuándo existía cada dato, y por tanto qué podía conocerse en cada momento. Las dos ideas sostienen todo lo que sigue.

Esta guía de estudio explica con calma lo que se verá en las clases y cómo se conecta. No sustituye a las clases. Una advertencia sobre el estado del trabajo: el temario de las veinticuatro unidades está revisado, pero todavía son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Ninguna de las clases de B52 está terminada, y nada de lo que lees aquí debe tomarse como una clase ya revisada por una persona independiente.

## Por qué está en ese lugar de la ruta

B52 tiene tres prerrequisitos: [B21](../B21/README.md), que enseña estadística descriptiva; [B51](../B51/README.md), que presenta la estructura de la hípica; y [B72](../B72/README.md), que trata de datos e ingeniería. Cada uno aporta una pieza distinta, y el bloque las junta.

De la estadística descriptiva se toman las herramientas para resumir una columna: la media, la mediana, la dispersión, los valores atípicos. Sin ellas no se puede ni siquiera decir que un dato «se ve raro». De la estructura de la hípica se toma el vocabulario del dominio: qué es una carrera, qué es un participante, qué significa una superficie o una distancia, cómo se ordenan los resultados. Sin ese vocabulario, una tabla es un montón de números sin sentido. De datos e ingeniería se toman los hábitos de trabajo: tablas, claves, formatos, versiones, validaciones. Sin ellos, cada análisis sería artesanal e irrepetible.

Hay una razón más profunda para esta posición. Los bloques que vienen después, los de modelado, evaluación y simulación, dan por buena una tabla de partida. Si esa tabla tiene duplicados, fechas mezcladas o variables que ya contienen el resultado, el modelo parecerá excelente en las pruebas y fallará en la vida real. Es mucho más barato descubrir esos defectos aquí, mirando una tabla pequeña y sintética, que descubrirlos después, dentro de un modelo grande donde no se sabe qué falló.

Piensa en un laboratorio de química. Antes de hacer un experimento, se limpian los tubos y se etiquetan las muestras. Nadie considera que eso sea aburrido: es lo que hace que el resultado signifique algo. Este bloque es esa limpieza y ese etiquetado, aplicados a datos. La analogía tiene un límite, y es que en un laboratorio la muestra no cambia de nombre ni de dueño mientras se estudia, y los datos sí pueden hacerlo.

También hay un motivo ético y legal que justifica situar el bloque pronto. Los datos tienen dueño, licencia y, a veces, información sobre personas. Aprender a preguntar «¿puedo usar esto, y para qué?» antes de construir nada evita problemas graves más adelante. Más abajo veremos qué preguntas conviene hacer, siempre desde el método y sin dar asesoría jurídica.

## Antes de empezar

No necesitas saber nada de caballos para seguir el bloque. Bastan unas ideas muy simples del dominio, que aquí se explican sobre la marcha. Una carrera es un evento con una fecha, un lugar, una distancia y una superficie. En ella participan varios caballos. Cada caballo tiene un historial de carreras anteriores. Al final se registra un orden de llegada y, normalmente, un tiempo. Con eso basta.

Sí conviene traer tres hábitos de pensamiento.

El primero es preguntar siempre «¿cuándo se supo esto?». Un dato no solo tiene un valor; tiene también una fecha de existencia. Preguntar por esa fecha es la mitad del bloque.

El segundo es desconfiar con método. Desconfiar no es dudar de todo, sino comprobar. Cuenta las filas, busca duplicados, mira los extremos, compara con otra fuente. Una tabla que ha pasado esas comprobaciones merece más crédito que una que no.

El tercero es escribir las reglas. Si decides que un nombre se normaliza quitando acentos y pasando a minúsculas, anótalo. Si decides que un tiempo se guarda en segundos, anótalo. Lo que no está escrito no se puede revisar ni repetir.

En cuanto a herramientas, usaremos Python como cuaderno de comprobación. Los fragmentos son muy cortos. Hacen falta cuatro cosas: manejar fechas con el módulo de fechas, calcular medias con el módulo de estadística, contar elementos y comparar cadenas de texto. No hace falta programar bien; basta con leer la salida y contrastarla con lo que habías calculado a mano. Todas las cifras de los ejemplos de esta guía se comprobaron ejecutando código antes de escribirlas.

Por último, una regla del programa que se aplica a todo el bloque: los datos son sintéticos o públicos con autorización, no contienen información personal, no incluyen credenciales ni transacciones, y no hay conexión con operadores ni bancos. Cuando en un ejemplo aparezca un caballo con nombre, es un nombre inventado.

## Mapa del bloque

El bloque tiene veinticuatro clases en dos fases. La primera fase, llamada núcleo conceptual, reúne diez clases: identificadores, historial, variables temporales, ausentes, datos censurados, calidad, deriva, sesgo de selección, licencias y datasets sintéticos. La segunda, llamada profundización y transferencia, reúne catorce más, que llevan esas ideas a la práctica: el modelo relacional, la deduplicación, los cambios de nombre, las unidades, la disponibilidad de variables, los faltantes no aleatorios, las anulaciones, la separación temporal, las variables derivadas, los contratos de datos, el linaje, la protección de datos y los conjuntos de referencia.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  ID[Identificadores] --> HI[Historial]
  ID --> RE[Modelo relacional]
  RE --> DE[Deduplicación]
  DE --> CN[Cambios de nombre y trazabilidad]
  HI --> VT[Variables temporales]
  VT --> DV[Fecha de disponibilidad]
  DV --> ST[Separación temporal]
  ST --> VD[Variables derivadas sin fuga]
  AU[Ausentes] --> FN[Faltantes no aleatorios]
  AU --> CE[Datos censurados]
  CE --> AN[Resultados anulados y revisiones]
  UN[Tiempos y unidades] --> SU[Superficies y distancias]
  CA[Calidad] --> CD[Contratos de datos]
  CA --> DR[Deriva]
  SS[Sesgo de selección] --> ST
  CD --> LI[Linaje y versiones]
  LC[Licencias] --> PD[Licencias y protección de datos]
  SI[Datasets sintéticos] --> CR[Conjuntos sintéticos de referencia]
```

La primera figura es un recorrido de cinco etapas que va del registro bruto a la tabla de análisis. Tres controles acompañan todo el camino: la calidad, el linaje y las licencias. Léela de izquierda a derecha. Las fuentes llegan desordenadas; se les da un identificador estable; se limpian las unidades y los valores imposibles; se organizan en un modelo relacional; y por fin se construyen variables que llevan anotada su fecha de disponibilidad.

![Del registro bruto a la tabla de análisis, con controles de calidad, linaje y licencias](../../assets/diagrams/B52/01-del-registro-a-la-tabla.svg)

Lo más importante de esa figura es la franja de abajo. Los tres recuadros no son etapas: son controles que se aplican en todas. La calidad se vigila en cada paso, no solo al final. El linaje, que es el registro de dónde viene cada dato y qué se le hizo, se va escribiendo mientras se trabaja. Y las licencias se miran antes de empezar, porque condicionan qué se puede usar y qué se puede compartir.

La segunda figura trata del tiempo. Es la imagen de la idea más delicada del bloque: separar el pasado del futuro. Una línea de tiempo tiene una fecha de corte. Antes del corte están los datos de entrenamiento, con los que se explora y se ajusta. Después están los datos de prueba, que solo se miran al final.

![Línea de tiempo con fecha de corte, entrenamiento, prueba y fuga de información](../../assets/diagrams/B52/02-linea-de-tiempo-y-fuga.svg)

La flecha roja de la figura muestra la fuga: información del futuro que se cuela en el pasado. En los dos recuadros de abajo se compara una variable construida bien, con las tres carreras anteriores, y otra construida mal, que incluye la propia carrera. Volveremos a esto con números en los ejemplos guiados. Por ahora quédate con la imagen: el tiempo corre en un solo sentido, y los datos tienen que respetarlo.

Fíjate también en un detalle de numeración. Las clases de la primera fase avanzan de dos en dos en su identificador (C01, C03, C05 y así hasta C19), mientras que las de la segunda avanzan de uno en uno (C21 a C34). Es una herencia de la numeración del programa y no indica dificultad. Lo que manda es la secuencia de estudio, que es la que sigue la tabla de clases.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B52-C01 — Identificadores](B52-C01.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C03 — Historial](B52-C03.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C05 — Variables temporales](B52-C05.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C07 — Ausentes](B52-C07.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C09 — Datos censurados](B52-C09.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C11 — Calidad](B52-C11.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C13 — Deriva](B52-C13.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C15 — Sesgo de selección](B52-C15.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C17 — Licencias](B52-C17.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C19 — Datasets sintéticos](B52-C19.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C21 — Modelo relacional caballo-carrera-participante](B52-C21.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C22 — Deduplicación de identidades](B52-C22.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C23 — Cambios de nombre y trazabilidad](B52-C23.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C24 — Normalización de superficies y distancias](B52-C24.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C25 — Tiempos y unidades](B52-C25.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C26 — Fecha de disponibilidad de cada variable](B52-C26.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C27 — Datos faltantes no aleatorios](B52-C27.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C28 — Resultados anulados y revisiones](B52-C28.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C29 — Separación temporal entrenamiento-prueba](B52-C29.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C30 — Variables derivadas sin fuga](B52-C30.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C31 — Calidad y contratos de datos](B52-C31.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C32 — Linaje de fuentes y versiones](B52-C32.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C33 — Licencias y protección de datos](B52-C33.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
| [B52-C34 — Conjuntos sintéticos de referencia](B52-C34.md) | 📝 ficha (por desarrollar) | B21, B51, B72 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas estas clases son fichas por desarrollar: el temario está revisado, pero su redacción completa está pendiente. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

### B52-C01 — Identificadores

La pregunta de esta clase es cómo sabemos que dos filas hablan del mismo caballo. La idea central es que un nombre no es un identificador. Un nombre puede repetirse entre animales distintos, puede escribirse de varias formas y puede cambiar. Un identificador, en cambio, es una etiqueta estable y única que se asigna una vez y no se reutiliza.

Un ejemplo breve: en una tabla aparecen «Lucero Azul», «LUCERO  AZUL» y «Lucéro Azul». Son tres cadenas de texto distintas, pero casi seguro son el mismo animal. Si el análisis cuenta cadenas distintas, contará tres caballos donde hay uno. La clase estudia las claves, la diferencia entre clave natural y clave artificial, y por qué conviene tener un identificador propio del proyecto.

Lo que más cuesta es aceptar que el nombre, que es lo más visible, es lo menos fiable. Conecta con Deduplicación de identidades y con Cambios de nombre y trazabilidad, que la retoman en profundidad, y con el Modelo relacional, donde los identificadores se convierten en claves que unen tablas.

### B52-C03 — Historial

La pregunta es qué significa el pasado de un caballo en una tabla. Un historial es la lista ordenada de sus carreras anteriores. La idea central es que el historial crece con el tiempo y que, en cada momento, solo contiene lo ocurrido hasta entonces. Quien mira el historial completo de hoy y lo usa para describir una carrera de hace un año está usando datos que no existían entonces.

Un ejemplo breve: un caballo tiene cuatro carreras guardadas. Al describir la tercera, su historial son las dos primeras, no las cuatro. Parece obvio, pero es el error más repetido al construir tablas. La clase enseña a ordenar por fecha, a distinguir «historial a la fecha» de «historial total» y a calcular resúmenes que respeten esa diferencia.

Cuesta porque el historial total está siempre a mano y resulta tentador usarlo. Conecta con Variables temporales, con Fecha de disponibilidad de cada variable y, sobre todo, con Variables derivadas sin fuga.

### B52-C05 — Variables temporales

La pregunta es qué cambia con el tiempo y qué no. Algunas variables son estables: la fecha de nacimiento no cambia. Otras varían de una carrera a otra: el peso, la forma reciente, el número de días desde la última salida. La idea central es que cada valor pertenece a un instante, y que mezclar valores de instantes distintos produce tablas incoherentes.

Un ejemplo breve: «días de descanso» es la diferencia entre la fecha de una carrera y la de la anterior del mismo caballo. Si una carrera fue el 20 de marzo de 2024 y la siguiente el 25 de abril, el descanso es de 36 días. La clase estudia fechas, intervalos, orden temporal y el cuidado con las zonas horarias y los formatos.

Lo que más cuesta es el trato de las fechas: formatos distintos, fechas imposibles, primeras carreras sin carrera previa. Conecta con Historial, con la Fecha de disponibilidad y con la Separación temporal entre entrenamiento y prueba.

### B52-C07 — Ausentes

La pregunta es qué hacemos cuando falta un valor. Un dato ausente es una casilla vacía. La idea central es que la ausencia nunca es un simple vacío: casi siempre significa algo. Puede significar que no se midió, que no aplica, que se perdió o que se ocultó.

Un ejemplo breve: en una tabla de 8 filas, 2 no tienen tiempo. Una puede ser una carrera sin cronometraje y otra, un caballo que no terminó. Rellenar ambas con la media sería tratarlas igual, y no lo son. La clase estudia cómo contar y describir los ausentes, y por qué no hay que rellenar por reflejo.

Cuesta porque los programas ofrecen atajos que ocultan el problema. Conecta con Faltantes no aleatorios, que explica cuándo la ausencia depende del propio valor, y con Datos censurados, que es un caso especial y muy frecuente.

### B52-C09 — Datos censurados

La pregunta es qué hacemos cuando solo sabemos que un valor supera o no alcanza un límite. Un dato censurado es uno que se conoce a medias. La idea central es que ese «a medias» es información, y tirarla o fingir que es exacta sesga el resultado.

Un ejemplo breve: si un cronómetro oficial deja de contar a los 74 segundos, todo caballo más lento figura con 74,0. Ese 74,0 no es un tiempo real: es «74 o más». Con diez caballos sintéticos, la media verdadera es 72,55 segundos y la media con el tope aplicado es 72,25. La diferencia es pequeña aquí, pero crece con más censura.

Cuesta distinguir el valor registrado del valor real. Conecta con Ausentes, con Resultados anulados y revisiones, y con el cuidado general de leer qué significa exactamente cada columna.

### B52-C11 — Calidad

La pregunta es cómo sabemos si una tabla es buena. La calidad de datos no es una nota única; tiene varias dimensiones. Completitud: cuántos valores faltan. Validez: cuántos valores respetan las reglas. Unicidad: cuántas filas se repiten. Coherencia: si las partes concuerdan entre sí. Actualidad: si el dato está al día.

Un ejemplo breve: en una tabla sintética de 8 filas hay un par carrera-caballo repetido, 2 tiempos vacíos, 1 tiempo negativo y 1 fecha que no existe. Contarlos da un perfil de calidad concreto. La clase enseña a medir en lugar de opinar.

Cuesta pasar de «parece bien» a «cumple estas reglas». Conecta con Calidad y contratos de datos, con Deriva y con Linaje.

### B52-C13 — Deriva

La pregunta es qué pasa cuando los datos de hoy ya no se parecen a los de ayer. La deriva es un cambio con el tiempo en la distribución de los datos o en el significado de una columna. La idea central es que un modelo o una conclusión aprendidos en un periodo pueden dejar de valer en otro.

Un ejemplo breve: con tiempos sintéticos de 1.200 metros, la media de un periodo es 71,9 segundos y la del siguiente, 73,0. La diferencia de 1,1 segundos puede deberse a otra pista, a otra forma de medir o a un cambio real. La clase enseña a detectarla y a no confundir causas.

Cuesta porque la deriva no avisa. Conecta con Calidad, con Normalización de superficies y distancias y con Separación temporal.

### B52-C15 — Sesgo de selección

La pregunta es si los datos que tenemos representan a los que no tenemos. Hay sesgo de selección cuando la forma en que entraron los datos favorece a unos casos sobre otros. La idea central es que los datos que no están también cuentan.

Un ejemplo breve: si solo se estudian caballos con al menos tres carreras, quedan fuera los que corrieron poco, quizá porque no rendían. Con datos sintéticos, la posición media de todos es 4,43 y la de los seleccionados, 3,45. La selección embelleció el resultado.

Cuesta porque lo ausente no se ve. Conecta con Ausentes, con Datos faltantes no aleatorios y con Separación temporal.

### B52-C17 — Licencias

La pregunta es qué se puede hacer con un conjunto de datos. Una licencia es el permiso, con condiciones, que da el titular de los derechos. La idea central es que tener acceso a un dato no equivale a tener permiso para usarlo, copiarlo o publicarlo.

Un ejemplo breve: dos conjuntos parecen iguales, pero uno permite uso con atribución y el otro solo uso privado. Se pueden analizar, pero no publicar igual. La clase enseña a leer una licencia y a registrar su origen. No es asesoría jurídica: ante la duda, se consulta el texto original.

Cuesta porque las licencias están escritas con lenguaje técnico. Conecta con Licencias y protección de datos, con Linaje y con Datasets sintéticos.

### B52-C19 — Datasets sintéticos

La pregunta es por qué trabajar con datos inventados. Un dataset sintético se genera con reglas conocidas. La idea central es que, como conocemos la regla que lo produjo, podemos comprobar si nuestro método la recupera.

Un ejemplo breve: se generan carreras con tiempos que siguen una regla fija más un pequeño ruido. Si el método de limpieza altera esa regla, lo sabemos al instante. En datos reales nunca hay respuesta correcta a mano.

Cuesta recordar que lo sintético no demuestra nada sobre el mundo real: solo prueba que el método funciona bajo las reglas que pusimos. Conecta con Conjuntos sintéticos de referencia y con Licencias, porque los sintéticos evitan muchos problemas de derechos y de privacidad.

### B52-C21 — Modelo relacional caballo-carrera-participante

La pregunta de esta clase es cómo se organiza la información para no repetirla ni contradecirla. El modelo relacional separa las cosas distintas en tablas distintas. Una tabla describe caballos, otra describe carreras y una tercera describe la participación de un caballo en una carrera. Esa tercera tabla es el puente: cada fila dice «este caballo corrió esta carrera con este resultado».

Un ejemplo breve: la distancia pertenece a la carrera, no al caballo. Si se copia en cada fila de participante, basta un error de tecleo para que la misma carrera tenga dos distancias. Guardarla una sola vez, en la tabla de carreras, evita el problema. La clase estudia claves primarias, claves foráneas y la cardinalidad de la relación, que es de muchos a muchos.

Lo que cuesta es decidir en qué tabla va cada dato. Conecta con Identificadores, con Deduplicación y con Calidad y contratos de datos.

### B52-C22 — Deduplicación de identidades

La pregunta es cómo detectar que varias filas describen a la misma entidad, y cómo fusionarlas sin destruir información. La idea central es que hay dos tipos de error opuestos. Fusionar de más une animales distintos. Fusionar de menos deja al mismo animal repartido en varias identidades.

Un ejemplo breve: «Lucero Azul» y «Luzero Azul» difieren en una sola letra. Pueden ser el mismo caballo con una errata o dos caballos distintos. Una distancia de edición de 1 es una pista, no una prueba. La clase estudia normalizar texto, medir similitud y exigir evidencia adicional, como la fecha de nacimiento, antes de fusionar.

Cuesta aceptar que no existe regla perfecta y que cada decisión debe quedar registrada. Conecta con Identificadores, con Cambios de nombre y trazabilidad y con Linaje.

### B52-C23 — Cambios de nombre y trazabilidad

La pregunta es cómo seguimos a un caballo cuando su nombre cambia. La idea central es que el identificador permanece y el nombre es un atributo con historia. Se guarda una tabla de nombres con fecha de inicio y de fin, de modo que en cada fecha se sepa cómo se llamaba.

Un ejemplo breve: un caballo sintético corre hasta marzo con un nombre y desde abril con otro. Si el análisis agrupa por nombre, obtiene dos historiales cortos. Si agrupa por identificador y consulta la tabla de nombres, obtiene uno largo y correcto.

Cuesta porque exige pensar el nombre como dato con vigencia. Conecta con Identificadores, con Deduplicación y con Linaje de fuentes y versiones.

### B52-C24 — Normalización de superficies y distancias

La pregunta es cómo hacemos comparables carreras descritas con palabras y medidas distintas. Una misma superficie puede llamarse de varias formas según la fuente, y una misma distancia puede darse en metros o en estadios. La idea central es definir un vocabulario cerrado de categorías y una unidad única.

Un ejemplo breve: un estadio mide 201,168 metros, de modo que 8 estadios son 1.609,344 metros, es decir, una milla estatutaria. Pasar todo a metros permite comparar. Con las superficies se hace una tabla de equivalencias explícita, y los valores que no encajan se marcan en vez de adivinarse.

Cuesta porque las categorías reales son difusas y los estados de la pista cambian. Conecta con Tiempos y unidades, con Deriva y con Calidad.

### B52-C25 — Tiempos y unidades

La pregunta es cómo se representa un tiempo para poder compararlo y operar con él. La idea central es guardar siempre una sola unidad, por ejemplo segundos, y convertir en los bordes. Un formato como 1:12,45 es cómodo para leer y malo para calcular.

Un ejemplo breve: 1:12,45 son 72,45 segundos. Sobre 1.200 metros, la velocidad media es 16,56 metros por segundo, unos 59,6 kilómetros por hora. Otro tiempo de 1:41,30 son 101,3 segundos. La clase estudia conversión, redondeo, precisión y la diferencia entre tiempo y velocidad.

Cuesta mantener el control de unidades en cada paso, y comprobar que el orden de magnitud tiene sentido. Conecta con la Aritmética de B01, con Normalización de distancias y con Calidad.

### B52-C26 — Fecha de disponibilidad de cada variable

La pregunta es desde cuándo se puede usar cada variable. Toda columna tiene dos fechas: la del hecho que describe y la del momento en que se conoció. Pueden diferir mucho. La idea central es que solo se puede usar lo que ya se conocía en el momento de la decisión.

Un ejemplo breve: el resultado de una carrera se conoce al terminar, no antes. Una revisión posterior del puesto se conoce aún más tarde. Si una tabla guarda solo el valor final, no sabremos qué se conocía en cada instante. La clase propone guardar para cada variable una fecha de disponibilidad.

Cuesta porque las fuentes rara vez la incluyen. Conecta con Variables temporales, con Separación temporal y con Variables derivadas sin fuga.

### B52-C27 — Datos faltantes no aleatorios

La pregunta es qué hacer cuando la ausencia depende del propio valor que falta. Hay ausencias al azar, ausencias explicadas por otras variables y ausencias que dependen del valor ausente. Estas últimas son las más dañinas.

Un ejemplo breve: si los tiempos más lentos son los que no se registran, la media de los observados queda por debajo de la real. En diez tiempos sintéticos, la media verdadera es 72,55 y la de los siete observados, 71,5. El error es de 1,05 segundos, y siempre favorece a lo rápido.

Cuesta porque no se detecta mirando solo los datos observados. Conecta con Ausentes, con Datos censurados y con Sesgo de selección.

### B52-C28 — Resultados anulados y revisiones

La pregunta es qué hacemos cuando un resultado se corrige o se anula. Un resultado puede publicarse, revisarse y modificarse. La idea central es no sobrescribir: se conserva cada versión con su fecha, y se marca cuál es la vigente.

Un ejemplo breve: una carrera sintética se publica con un orden de llegada y días después se corrige. Un análisis hecho antes de la corrección usó el primer orden. Si no se guardaron las versiones, no se puede reproducir ese análisis. La clase estudia estados como «provisional», «oficial» y «anulado».

Cuesta aceptar que el dato oficial de hoy no es el que existía ayer. Conecta con Fecha de disponibilidad, con Linaje y con Datos censurados.

### B52-C29 — Separación temporal entrenamiento-prueba

La pregunta es cómo dividir los datos para evaluar de forma honesta. La idea central es que, cuando los datos tienen orden temporal, la división debe respetarlo: el entrenamiento va antes y la prueba va después, separados por una fecha de corte.

Un ejemplo breve: mezclar al azar las carreras de un año en dos grupos hace que la prueba contenga carreras anteriores a algunas del entrenamiento. El modelo «ve el futuro». Con una fecha de corte, todo lo de la prueba es posterior a todo lo del entrenamiento. La clase estudia además la validación por ventanas móviles.

Cuesta porque la división aleatoria es el reflejo habitual y da resultados más bonitos. Conecta con Sesgo de selección, con Deriva y con Variables derivadas sin fuga.

### B52-C30 — Variables derivadas sin fuga

La pregunta es cómo crear nuevas variables sin contaminarlas con el resultado. Una variable derivada se calcula a partir de otras, por ejemplo una media de tiempos anteriores. La fuga ocurre cuando el cálculo usa información posterior al momento que se describe.

Un ejemplo breve: en cinco carreras sintéticas con tiempos 72,4; 71,8; 73,0; 71,2 y 72,0, la media de las tres carreras previas a la cuarta es 72,4. Si se incluye la propia cuarta, sale 72,0, que parece acercarse mejor al valor real 71,2, pero solo porque lo contiene. La clase enseña a construir con desplazamientos y a comprobar por fechas.

Cuesta porque la fuga es silenciosa y mejora las métricas. Conecta con Historial, con Fecha de disponibilidad y con Separación temporal.

### B52-C31 — Calidad y contratos de datos

La pregunta es cómo convertimos las expectativas sobre una tabla en reglas comprobables. Un contrato de datos es un acuerdo escrito sobre qué columnas existen, qué tipo tienen, qué rangos son válidos y qué claves son únicas. La idea central es que la validación sea automática y falle con un mensaje claro.

Un ejemplo breve: «el tiempo es positivo» y «el par carrera-caballo no se repite» son dos reglas. Aplicadas a una tabla sintética de 8 filas, la segunda detecta un duplicado y la primera detecta un valor negativo. La clase estudia reglas, umbrales de tolerancia y qué hacer cuando una regla falla.

Cuesta decidir el umbral razonable de cada regla. Conecta con Calidad, con Linaje y con Deriva.

### B52-C32 — Linaje de fuentes y versiones

La pregunta es cómo sabemos de dónde viene cada dato y qué se le hizo. El linaje es el registro del origen y de las transformaciones. La idea central es que un resultado sin linaje no se puede reproducir ni auditar.

Un ejemplo breve: una columna de tiempos se obtuvo de una fuente, se convirtió a segundos y se redondeó a dos decimales. Cada paso queda anotado con fecha y versión de la fuente. Si la fuente se actualiza, se sabe qué análisis quedan afectados. La clase estudia versiones, sumas de verificación y bitácoras de transformación.

Cuesta mantener la disciplina cuando el trabajo apremia. Conecta con Resultados anulados, con Contratos de datos y con Licencias.

### B52-C33 — Licencias y protección de datos

La pregunta es qué obligaciones acompañan a un dato más allá de lo técnico. Hay dos asuntos distintos: los derechos sobre el conjunto de datos y la protección de la información sobre personas. La idea central es que ambos se revisan antes de usar y de compartir, y que dependen de la jurisdicción y de la fecha.

Un ejemplo breve: una tabla de participantes puede incluir nombres de personas, como propietarios o jinetes. Aunque el dato sea público, su uso puede tener condiciones. En este programa se trabaja sin información personal. La clase enseña a anonimizar, a minimizar y a documentar el origen. No ofrece asesoría jurídica.

Cuesta porque las normas varían y cambian. Conecta con Licencias, con Linaje y con Conjuntos sintéticos de referencia.

### B52-C34 — Conjuntos sintéticos de referencia

La pregunta es cómo construimos un conjunto sintético que sirva de patrón para probar todo lo anterior. Un conjunto de referencia incluye defectos conocidos y puestos a propósito: duplicados, ausentes, unidades mezcladas, fugas posibles. Como sabemos exactamente qué defectos hay, podemos medir si el método los encuentra.

Un ejemplo breve: se genera una tabla con 3 duplicados, 2 fechas imposibles y un tiempo negativo. Una validación que informe de 6 problemas funciona; una que informe de 4 se deja algo. La clase estudia semillas fijas, documentación del generador y versionado.

Cuesta equilibrar realismo y control. Conecta con Datasets sintéticos y con Calidad y contratos de datos.

## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las veinticuatro clases. Si las entiendes bien, cada clase nueva es una variación sobre ellas.

### Entidad, atributo y evento

Una **entidad** es una cosa de la que hablamos y que podemos distinguir de otras: un caballo, una carrera. Un **atributo** es una característica de esa entidad: el sexo del caballo, la distancia de la carrera. Un **evento** es algo que ocurre en un momento: el caballo corre una carrera y termina en cierto puesto.

Esta distinción parece teórica, pero decide cómo se diseña una tabla. Los atributos estables van junto a la entidad. Los eventos van en su propia tabla, con fecha. Si mezclas un evento dentro de una entidad, por ejemplo guardando «último puesto» en la ficha del caballo, esa casilla cambia con cada carrera y pierde su historia.

Una analogía útil es una agenda. Los contactos son entidades. Las llamadas son eventos. Nadie guardaría en la ficha de un contacto «la última llamada» y borraría las anteriores, porque se perdería el historial. El límite de la analogía es que una llamada tiene dos personas, mientras que una carrera tiene muchos participantes a la vez.

### Clave: la etiqueta que no miente

Una **clave primaria** es una columna, o un grupo de columnas, que identifica cada fila de forma única. Una **clave foránea** es una columna que apunta a la clave primaria de otra tabla. Con ellas se construye el modelo relacional.

Para que una clave sirva debe cumplir tres condiciones. Debe ser única, porque dos filas no pueden compartirla. Debe ser estable, porque no cambia con el tiempo. Y debe estar siempre presente, porque una fila sin clave no se puede ubicar. El nombre de un caballo falla en las tres: se repite, cambia y a veces falta. Por eso se crea un identificador propio, un número o un código sin significado, que no depende de nada externo.

Piensa en un documento de identidad. Dos personas pueden llamarse igual, y por eso el número es lo que las separa. El límite de la analogía es que un documento lo emite una autoridad; un identificador de proyecto lo crea quien construye la tabla y debe documentar cómo.

### Un dato tiene dos fechas

Este es el concepto central del bloque. Todo dato tiene un **tiempo del hecho**, es decir, cuándo ocurrió lo que describe, y un **tiempo de conocimiento**, es decir, cuándo pasó a estar disponible. Para una carrera, el hecho es la llegada a la meta y el conocimiento es la publicación del resultado. Entre ambos puede haber minutos o días.

Si un análisis se hace «como si estuviéramos» en una fecha determinada, solo puede usar datos cuyo tiempo de conocimiento sea anterior o igual a esa fecha. Es una regla simple y se incumple continuamente, porque las tablas suelen guardar únicamente el valor final y no la fecha en que se supo.

Imagina que reconstruyes qué sabía un periodista el lunes. No puedes usar un artículo del miércoles aunque cuente algo que ocurrió el domingo. Lo que importa es cuándo se publicó. El límite de la analogía es que en datos hay correcciones: la misma casilla puede tener varios valores conocidos en momentos distintos.

### Tres tipos de ausencia

No toda ausencia es igual. La literatura estadística distingue tres casos y conviene conocerlos con sus nombres en español y en inglés.

La ausencia **completamente al azar** (MCAR, *missing completely at random*) no depende de nada: una fila perdida por una falla de copia. La ausencia **al azar condicionada** (MAR, *missing at random*) depende de otras variables que sí observamos: por ejemplo, ciertas pistas no cronometran. La ausencia **no aleatoria** (MNAR, *missing not at random*) depende del propio valor ausente: los tiempos muy lentos no se registran.

La primera es la más benigna: quitar esas filas apenas sesga. La segunda se puede corregir si se tiene en cuenta la variable que la explica. La tercera es la peligrosa, porque lo que falta es justo lo que haría falta para ver el sesgo. Por eso la primera pregunta ante un vacío es «¿por qué falta?», y no «¿con qué lo relleno?».

### Censura: saber a medias

Un dato está **censurado** cuando solo sabemos que su valor está por encima o por debajo de un límite. Si el cronómetro se detiene a los 74 segundos, el valor registrado 74,0 significa «74 o más». Eso es censura por la derecha. También existe la censura por la izquierda, cuando solo sabemos que el valor es menor que un umbral.

La censura se parece a una ausencia, pero guarda más información. Sabemos algo: que el valor es grande. Tratarlo como un valor exacto lo subestima; tratarlo como ausente tira la parte informativa. Por eso la técnica correcta es marcar la fila con un indicador de censura y usar métodos que lo respeten, cuyos detalles pertenecen a otros bloques.

### Fuga de información

Hay **fuga** cuando la información que se usa para describir o predecir algo contiene, de forma directa o indirecta, la respuesta o datos posteriores a ella. Es la gran enemiga de la evaluación honesta, porque produce métricas excelentes que desaparecen al usar el modelo en el mundo real.

Las fugas más comunes son tres. La primera es temporal: usar datos posteriores. La segunda es de construcción: calcular una media o una normalización con todos los datos, incluidos los de prueba. La tercera es de identidad: que el mismo caballo aparezca en entrenamiento y prueba bajo identidades distintas, o que filas casi idénticas se repartan entre ambos conjuntos.

Una analogía es el examen con las respuestas visibles: sacarás buena nota, pero no habrás aprendido nada. El límite es que en datos la fuga suele ser involuntaria y sutil, y nadie ha puesto las respuestas a la vista a propósito.

### Contrato de datos

Un **contrato de datos** es la lista de promesas que una tabla hace a quien la usa: qué columnas tiene, de qué tipo, con qué rangos, qué claves son únicas, con qué frecuencia se actualiza. Se escribe en forma de reglas que un programa puede comprobar solo.

La ventaja es doble. Quien produce la tabla sabe qué debe cumplir. Quien la consume sabe en qué puede confiar. Cuando una regla falla, el error aparece pronto y con un mensaje claro, no tres bloques después como un resultado extraño. Un contrato no garantiza que el dato sea verdadero; garantiza que cumple lo prometido. Un tiempo puede ser positivo y estar equivocado.

### Linaje y reproducibilidad

El **linaje** responde a la pregunta «¿de dónde salió esto y qué le hicieron?». Es la cadena que va desde la fuente original hasta la columna final, con cada transformación anotada. La **reproducibilidad** es la capacidad de repetir el análisis y obtener lo mismo. Sin linaje no hay reproducibilidad, porque no se sabe qué repetir.

Basta una disciplina modesta: guardar la versión y la fecha de cada fuente, anotar cada transformación en un registro, conservar el código y fijar las semillas de todo proceso aleatorio. Hacerlo desde el primer día cuesta poco. Reconstruirlo cuando hace falta casi nunca es posible.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Los datos son sintéticos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: normalizar nombres y contar identidades

Una tabla sintética tiene seis registros con estos nombres: «Lucero Azul», «LUCERO  AZUL» (con dos espacios), «Lucéro Azul», «Lucero-Azul», «Luzero Azul» y «Trueno Gris». ¿Cuántos caballos hay?

Si contamos cadenas distintas, salen seis. Pero las cinco primeras se parecen mucho. Aplicamos una normalización con cuatro reglas: quitar acentos, pasar a minúsculas, sustituir cualquier signo que no sea letra o número por un espacio y colapsar los espacios repetidos. Las cuatro primeras variantes quedan en «lucero azul». «Luzero Azul» queda en «luzero azul» y «Trueno Gris» en «trueno gris». Tras normalizar hay tres cadenas distintas.

Falta decidir si «luzero azul» es una errata. Se mide la distancia de edición, que cuenta cuántas inserciones, borrados o cambios de letra separan dos textos. Entre «lucero azul» y «luzero azul» la distancia es 1 y entre «lucero azul» y «trueno gris» es 8. Una distancia de 1 es una pista fuerte, pero no una prueba: hay que mirar otra evidencia, por ejemplo la fecha de nacimiento o el criador en una tabla de caballos. Si coinciden, se fusionan; si no, se mantienen separados.

```python
import unicodedata, re
def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return ' '.join(re.sub(r'[^a-z0-9]+', ' ', s).split())
def lev(a, b):
    d = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        p = d[:]; d[0] = i
        for j, cb in enumerate(b, 1):
            d[j] = min(p[j] + 1, d[j-1] + 1, p[j-1] + (ca != cb))
    return d[-1]
print(lev(norm("Lucero Azul"), norm("Luzero Azul")), lev("lucero azul", "trueno gris"))
```

La salida es `1 8`. La lección es que la normalización resuelve las diferencias de forma y la distancia solo sugiere errores de fondo; la decisión de fusionar queda para la evidencia adicional.

### Ejemplo 2: convertir un tiempo y una distancia

Un tiempo viene escrito como 1:12,45 sobre una carrera de 1.200 metros. Queremos guardarlo en segundos y calcular la velocidad media.

Primero se separan minutos y segundos: 1 minuto son 60 segundos, y 60 más 12,45 da 72,45 segundos. Luego, la velocidad media es la distancia entre el tiempo: 1.200 entre 72,45 da 16,56 metros por segundo. Para pasar a kilómetros por hora se multiplica por 3,6, porque una hora tiene 3.600 segundos y un kilómetro tiene 1.000 metros. El resultado es 59,63 kilómetros por hora, que se redondea a 59,6.

Comprobamos la plausibilidad. Una velocidad de decenas de kilómetros por hora para un animal al galope es un orden de magnitud razonable, no un error de diez veces (si salieran 5 o 500, sospecharíamos de la unidad). Con otro tiempo, 1:41,30, el total es 101,3 segundos; sobre 1.800 metros resultan 17,77 metros por segundo, algo mayor que antes, lo cual se comparará más adelante con cuidado, porque distancias distintas no son directamente comparables.

Para las distancias en estadios, un estadio mide 201,168 metros. Ocho estadios son 8 por 201,168, que da 1.609,344 metros, una milla estatutaria. La conversión inversa, 1.609,344 entre 201,168, devuelve exactamente 8. La regla práctica es guardar una sola unidad, convertir al entrar los datos y anotar la conversión en el linaje.

```python
t = 1*60 + 12.45
print(t, 1200/t, 1200/t*3.6, 8*201.168)
```

### Ejemplo 3: una variable derivada con y sin fuga

Un caballo sintético tiene cinco carreras, con estos tiempos en segundos y fechas: 72,4 (10 de enero), 71,8 (14 de febrero), 73,0 (20 de marzo), 71,2 (25 de abril) y 72,0 (30 de mayo). Queremos una variable «media de los tiempos de las tres carreras anteriores» para describir la carrera del 25 de abril.

Las tres carreras anteriores a esa fecha son las de enero, febrero y marzo. Su media es (72,4 más 71,8 más 73,0) entre 3, que da 72,4. Esa es la variable correcta, y solo usa lo que se sabía el 25 de abril.

Ahora el error típico: una ventana de tres carreras centrada en el último dato incluye la propia carrera del 25 de abril, además de febrero y marzo. Esa media es (71,8 más 73,0 más 71,2) entre 3, que da 72,0. Observa que 72,0 queda más cerca del tiempo real de esa carrera, 71,2, que 72,4: la diferencia con el real pasa de 1,2 a 0,8. La variable con fuga «mejora» solo porque contiene la respuesta.

Hay un detalle de calendario que conviene mirar. Entre el 20 de marzo y el 25 de abril pasaron 36 días de descanso. Si la variable fuera «días desde la última carrera», se calcularía solo con fechas anteriores, y daría 36 para esa carrera. Una forma práctica de evitar la fuga es desplazar la columna una fila antes de calcular, y comprobar con una prueba automática que ninguna fecha usada sea posterior a la fecha de la fila.

```python
import statistics as st
t = [72.4, 71.8, 73.0, 71.2, 72.0]
print(st.mean(t[0:3]), st.mean(t[1:4]))
```

La salida muestra 72,4 y 72,0, que son los dos valores del texto.

### Ejemplo 4: ausencias no aleatorias y censura

Diez tiempos sintéticos, en segundos, son 70,0; 70,5; 71,0; 71,5; 72,0; 72,5; 73,0; 74,0; 75,0 y 76,0. La media verdadera es 72,55.

Primer caso, ausencia no aleatoria: los tres tiempos más lentos no se registran. Quedan siete valores cuya media es 71,5. El error es 72,55 menos 71,5, que da 1,05 segundos. Fíjate en que el error tiene siempre el mismo signo: se subestima el tiempo medio, porque lo que falta es sistemáticamente lo lento. Si se rellenara con esa media de 71,5, el error se perpetuaría. La corrección exige un modelo del mecanismo de ausencia, o al menos declarar el sesgo.

Segundo caso, censura: el cronómetro marca como máximo 74,0. Los tres tiempos de 74,0 o más se guardan como 74,0. La media con tope es 72,25. El error es 0,30 segundos, menor que antes porque aquí al menos conservamos que esos tres caballos fueron lentos. Dos datos de contraste: la censura sesga menos que la ausencia no aleatoria, y la mejor práctica es guardar el valor registrado junto con un indicador de «censurado».

Una prueba sencilla de honestidad es presentar los tres números juntos: 72,55, 71,5 y 72,25. Quien ve la tabla comprende de inmediato cuánto pesa cada decisión sobre los datos.

```python
import statistics as st
x = [70.0, 70.5, 71.0, 71.5, 72.0, 72.5, 73.0, 74.0, 75.0, 76.0]
print(st.mean(x), st.mean(x[:7]), st.mean([min(v, 74.0) for v in x]))
```

### Ejemplo 5: sesgo de selección por filtrar

Cinco caballos sintéticos tienen estos puestos de llegada: A, 1, 2, 1 y 3; B, 8 y 7; C, 2, 3 y 2; D, 9; E, 6, 5, 7 y 6. En total son 14 resultados y la suma de los puestos es 62, así que el puesto medio es 62 entre 14, que da 4,43.

Alguien decide estudiar solo caballos con al menos tres carreras «para tener historial suficiente». Quedan A, C y E, con 11 resultados cuya suma es 38. El puesto medio ahora es 38 entre 11, que da 3,45. Parece que los caballos son mejores de lo que eran, pero lo que ocurrió es que se filtraron B y D, cuyos puestos eran malos y cuya carrera se detuvo pronto.

La moraleja no es «no filtrar nunca». A veces hay razones legítimas. La moraleja es que el filtro cambia la población, y las conclusiones valen para la población filtrada, no para la original. Hay que decirlo y, si se puede, cuantificar cuánto cambia el resultado con y sin filtro. Aquí cambia en casi un puesto completo.

```python
h = {"A":[1,2,1,3], "B":[8,7], "C":[2,3,2], "D":[9], "E":[6,5,7,6]}
todos = [p for v in h.values() for p in v]
sel = [p for v in h.values() if len(v) >= 3 for p in v]
print(sum(todos)/len(todos), sum(sel)/len(sel))
```

### Ejemplo 6: un contrato de datos aplicado a una tabla pequeña

Una tabla sintética tiene 8 filas con carrera, caballo, puesto, tiempo, distancia y fecha. Se definen cuatro reglas: el par carrera-caballo es único; el tiempo no está vacío; el tiempo es positivo; la fecha existe en el calendario.

Se aplican las reglas. El par R1-H3 aparece dos veces, así que la regla de unicidad detecta 1 duplicado. Hay 2 tiempos vacíos, uno de ellos justo en una de las filas duplicadas y otro en un participante sin puesto. Hay 1 tiempo negativo, de menos 5,0 segundos, imposible. Y una fecha, el 30 de febrero, no existe en el calendario. En total hay 5 incidencias en 8 filas.

Con esas cuentas se calcula el perfil. La completitud del tiempo es 6 de 8, es decir, 0,75. La proporción de tiempos válidos, no vacíos y positivos, es 5 de 8, es decir, 0,625. Un contrato razonable podría exigir una completitud mínima y cero violaciones de unicidad, y detener el proceso si no se cumple. Lo valioso es que todo está escrito y se puede repetir.

Fíjate en que arreglar la tabla no es automático. El duplicado R1-H3 tiene un tiempo vacío en una copia y 72,4 en la otra, y la fusión razonable conserva la fila completa. Pero esa decisión debe quedar anotada en el linaje, con su motivo.

```python
from collections import Counter
filas = [("R1","H1",71.2),("R1","H2",71.9),("R1","H3",None),("R1","H3",72.4),
         ("R2","H1",101.5),("R2","H4",-5.0),("R2","H5",None),("R3","H2",70.9)]
dup = [k for k, v in Counter((r[0], r[1]) for r in filas).items() if v > 1]
vacios = sum(r[2] is None for r in filas)
negativos = sum(r[2] is not None and r[2] <= 0 for r in filas)
print(dup, vacios, negativos)
```

## Errores frecuentes y malentendidos

**Pensar que el nombre identifica.** Es el error más común y el más caro. Los nombres se repiten, cambian y se escriben de muchas formas. Se usa un identificador propio y el nombre se guarda como atributo con fechas.

**Usar el historial completo para describir el pasado.** Basta con haberlo hecho una vez para ver el efecto: las métricas suben y la realidad no. Cada variable debe calcularse con lo que se conocía en la fecha de la fila.

**Dividir al azar datos que tienen orden temporal.** Es cómodo, está en todos los tutoriales y casi siempre es incorrecto aquí. La prueba debe ser posterior al entrenamiento.

**Rellenar los vacíos con la media sin preguntar por qué faltan.** Si la ausencia depende del valor, rellenar con la media oculta el problema y encoge la variabilidad. A veces es mejor dejar el vacío, marcado y contado.

**Tomar un valor censurado por un valor exacto.** El 74,0 del cronómetro con tope no es un tiempo, es una cota. Guarda un indicador junto al valor.

**Mezclar unidades sin verlo.** Un tiempo en minutos con otro en segundos produce valores absurdos que, mal revisados, pasan por atípicos legítimos. Se comprueba el orden de magnitud y se guarda una sola unidad.

**Sobrescribir las correcciones.** Si el resultado oficial se actualiza y el valor viejo se pierde, no se podrá reproducir ningún análisis anterior. Se guardan versiones con fecha y se marca la vigente.

**Fusionar identidades por parecido de texto.** Dos nombres casi iguales pueden ser dos animales. La similitud sugiere; la evidencia decide.

**Filtrar sin decir que se filtra.** Quitar filas con pocos datos cambia la población. Se declara el filtro y se compara el resultado con y sin él.

**Creer que un dato sintético prueba algo del mundo real.** Un conjunto inventado sirve para comprobar métodos, no para afirmar hechos sobre carreras reales.

**Dar por libre lo que está publicado.** Que un dato esté a la vista no significa que pueda copiarse, redistribuirse o combinarse sin condiciones. Se lee la licencia y se anota.

**Confundir un contrato cumplido con un dato verdadero.** El contrato asegura forma y rangos, no veracidad. Un tiempo de 80 segundos en 1.200 metros puede ser válido y falso a la vez.

## Glosario bilingüe

- **Entidad / entity**: cosa distinguible de la que se guardan datos, como un caballo o una carrera.
- **Clave primaria / primary key**: columna que identifica cada fila de forma única y estable.
- **Clave foránea / foreign key**: columna que apunta a la clave primaria de otra tabla.
- **Modelo relacional / relational model**: forma de organizar datos en tablas unidas por claves.
- **Deduplicación / deduplication**: detectar y fusionar filas que describen la misma entidad.
- **Distancia de edición / edit distance**: número mínimo de cambios de letra que separan dos textos.
- **Trazabilidad / traceability**: posibilidad de seguir un dato o una entidad a lo largo del tiempo.
- **Historial / history**: lista ordenada de las carreras anteriores de un caballo.
- **Variable temporal / time-dependent variable**: variable cuyo valor cambia con el tiempo.
- **Dato ausente / missing data**: casilla sin valor.
- **Ausencia no aleatoria / missing not at random (MNAR)**: ausencia que depende del propio valor que falta.
- **Censura / censoring**: situación en que solo se sabe que un valor supera o no alcanza un límite.
- **Sesgo de selección / selection bias**: distorsión que produce la forma en que los datos llegaron a la muestra.
- **Deriva / drift**: cambio en el tiempo de la distribución o del significado de los datos.
- **Fuga de información / data leakage**: uso de información que no estaba disponible en el momento descrito.
- **Fecha de corte / cutoff date**: instante que separa entrenamiento y prueba.
- **Variable derivada / derived feature**: variable calculada a partir de otras.
- **Contrato de datos / data contract**: conjunto de reglas verificables que una tabla promete cumplir.
- **Linaje / data lineage**: registro del origen y de las transformaciones de un dato.
- **Licencia / license**: permiso con condiciones para usar un recurso.
- **Dato sintético / synthetic data**: dato generado con reglas conocidas, no observado en la realidad.
- **Normalización / normalization**: llevar valores a una forma común, como una misma unidad o escritura.
- **Reproducibilidad / reproducibility**: capacidad de repetir un análisis y obtener el mismo resultado.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás diseñar un modelo relacional sencillo con tablas de caballos, carreras y participantes, elegir claves estables y explicar por qué un nombre no sirve como identificador. Podrás normalizar texto, medir similitud y decidir con criterio cuándo fusionar identidades y cuándo no, anotando cada decisión.

Podrás convertir tiempos y distancias a una unidad única, comprobar que el orden de magnitud es razonable y mantener un vocabulario cerrado de superficies. Podrás describir una columna con su perfil de calidad: completitud, validez, unicidad y coherencia.

Podrás distinguir los tres tipos de ausencia, reconocer una censura y explicar por qué rellenar con la media puede ser un error. Podrás medir el efecto de un filtro y reconocer un sesgo de selección.

Podrás poner cada variable en su línea de tiempo, anotar su fecha de disponibilidad, dividir los datos con una fecha de corte y construir variables derivadas sin fuga, comprobándolo con una prueba automática.

Y, por encima de cuanto antes, podrás documentar: escribir un contrato de datos, registrar el linaje de una columna, leer una licencia con espíritu crítico y construir un conjunto sintético de referencia con defectos conocidos para probar tus propios métodos.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con una pregunta de identidad: ¿de qué caballo hablamos? Los identificadores responden a eso, y el modelo relacional, la deduplicación y los cambios de nombre lo refinan hasta que cada animal tiene una sola identidad que lo acompaña a lo largo del tiempo.

Con las identidades resueltas aparece el tiempo. El historial ordena las carreras de cada caballo, las variables temporales dicen qué cambia y qué no, y la fecha de disponibilidad añade la pregunta decisiva: ¿cuándo se supo esto? De ahí salen dos clases de aplicación directa, la separación temporal entre entrenamiento y prueba y las variables derivadas sin fuga.

Una segunda línea trata de lo que falta o llega a medias. Los ausentes, los datos censurados y los faltantes no aleatorios explican qué significa un vacío. Los resultados anulados y las revisiones añaden que a veces el dato existe pero cambia. El sesgo de selección completa el cuadro: lo que no entró en la tabla también influye en lo que vemos.

Una tercera línea es la de la medición. Los tiempos, las unidades, las distancias y las superficies aseguran que los números significan lo mismo en todas las filas. La calidad y los contratos de datos convierten esas expectativas en reglas comprobables, y la deriva avisa de cuándo dejan de cumplirse con el paso de los años.

La última línea es la de la responsabilidad. El linaje permite saber de dónde viene todo, las licencias y la protección de datos dicen qué se puede hacer, y los datasets sintéticos y los conjuntos de referencia ofrecen un terreno seguro para ensayar sin riesgos. Si miras el mapa del principio, verás que casi cada clase de la segunda fase tiene una raíz en la primera. Eso es deliberado: cada idea vuelve dos veces, la primera para entenderla y la segunda para aplicarla con rigor.

## Debates abiertos y límites

El trabajo con datos parece técnico y cerrado, pero tiene zonas donde no hay una única respuesta correcta. Conviene saberlo para no convertir una convención en dogma.

Un primer debate es cuándo fusionar identidades. Fusionar de más y fusionar de menos son errores de signo opuesto, y cada proyecto elige un equilibrio distinto según el coste de cada uno. Lo importante es declarar el criterio y poder revertirlo.

Un segundo debate es cómo tratar los ausentes. Hay quien prefiere eliminar filas, quien imputa y quien modela la ausencia. Ninguna opción es universalmente mejor; depende del mecanismo de ausencia, que casi nunca se conoce con certeza y se supone con argumentos.

Un tercer debate es la granularidad del tiempo. ¿La fecha de disponibilidad se mide en días, en horas o en instantes? Cuanto más fina, más trabajo; cuanto más gruesa, más riesgo de fuga. También se discute cuánto vale una división temporal sencilla frente a validaciones por ventanas móviles, que son más exigentes pero más costosas.

Un cuarto debate es el equilibrio entre apertura y protección. Los datos abiertos favorecen la ciencia reproducible, y la protección de personas limita lo que se puede publicar. Lo que cada jurisdicción permite varía y cambia, de modo que ninguna norma, plazo o cobertura se presume universal: debe verificarse con la fuente primaria y su vigencia.

Hay además límites que no dependen de opiniones. Un dato sintético no demuestra nada sobre el mundo real. Un contrato de datos no garantiza verdad. Una buena limpieza no corrige un dato que nació mal medido. Y ningún método de este bloque sirve para predecir con certeza el resultado de una carrera, porque lo que enseña es a preparar los datos con honestidad, no a obtener ventaja.

Por último, una advertencia general. Este bloque es un programa de estudio. No ofrece recomendaciones de apuesta, ni asesoría financiera, tributaria o jurídica, ni instrucciones para eludir controles. Los casos son ficticios y las cifras son de ejemplo. La IA y la computación cuántica tampoco predicen resultados de procesos genuinamente aleatorios.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes clases aunque el título te suene conocido. Las clases de la segunda fase dan por sabidas las de la primera. Una buena rutina por clase tiene cinco pasos.

Primero, lee la pregunta de la clase y anota qué te suena y qué no. Segundo, lee la explicación con calma, sin prisa, apuntando dudas. Tercero, resuelve a mano los ejemplos antes de mirar la solución. Cuarto, repite el cálculo con el código y compara las diferencias. Quinto, haz la autoevaluación y vuelve a la explicación solo para lo que fallaste.

Reparte el esfuerzo con sentido. Las diez primeras clases construyen el vocabulario y merecen tiempo de comprensión. Las catorce siguientes son de aplicación y piden práctica con tablas pequeñas. Una buena práctica es construir tu propia tabla sintética de veinte filas y estropearla a propósito: añade duplicados, mezcla unidades, borra valores, cambia una fecha. Después escribe las reglas que detectarían cada defecto. Es la mejor forma de aprender cómo se rompen los datos.

Mantén un cuaderno de incidencias. Cada vez que encuentres un problema, anota qué era, cómo lo detectaste y qué regla lo evitaría. Con el tiempo ese cuaderno se parece mucho a un contrato de datos, y habrás aprendido el contenido del bloque haciéndolo.

Practica además la pregunta de las dos fechas. Ante cualquier columna, pregúntate cuándo ocurrió lo que describe y cuándo se pudo saber. Si no sabes responder, ya has encontrado el primer riesgo de fuga. Y practica explicar en voz alta: si puedes contarle a alguien por qué una división al azar es un error, lo has entendido de verdad.

Por último, no pretendas memorizar listas de reglas. Lo que perdura es el criterio: preguntarte siempre por el origen, el tiempo y el significado de cada dato. Es mejor dedicar poco tiempo cada día que hacer maratones, porque este tipo de cuidado se aprende con ejemplos variados y repetidos.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veinticuatro clases en su secuencia y has hecho a mano los ejercicios. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento y justificar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Diseña las tres tablas del modelo relacional y señala sus claves. Normaliza una lista de nombres y explica qué evidencia adicional pedirías antes de fusionar dos. Convierte un tiempo escrito en minutos y segundos a segundos y calcula una velocidad media. Construye una variable con las tres carreras anteriores y demuestra, con fechas, que no hay fuga. Muestra con un ejemplo cómo una ausencia no aleatoria sesga una media. Y escribe cuatro reglas de un contrato de datos con sus umbrales.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Codd, E. F., «A Relational Model of Data for Large Shared Data Banks», *Communications of the ACM*, 1970: artículo fundacional del modelo relacional. Consulta en línea no verificada.
- Rubin, D. B., «Inference and Missing Data», *Biometrika*, 1976: origen de la clasificación de los mecanismos de ausencia (MCAR, MAR y MNAR). Consulta en línea no verificada.
- Little, R. J. A. y Rubin, D. B., *Statistical Analysis with Missing Data*: obra de referencia sobre datos faltantes. Consulta en línea no verificada de la edición.
- Gebru, T. et al., «Datasheets for Datasets»: propuesta de documentar el origen y el uso de los conjuntos de datos. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos de fechas y de estadística: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B51 Hípica: estructura](../B51/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B53 Modelos hípicos →](../B53/README.md)**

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
