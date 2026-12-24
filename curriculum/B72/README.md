<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 72 — Datos e ingeniería

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 206 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-206-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B71 Arquitectura de software](../B71/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B73 Sistemas transaccionales →](../B73/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 72 — Datos e ingeniería](../../assets/diagramas/bloques/B72.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta que parece aburrida y es decisiva: ¿de dónde salen los números con los que trabajamos y cuánto podemos fiarnos de ellos? Todo el programa usa datos. Las frecuencias de un juego, los precios de un activo, los registros de un experimento. Pero un dato no llega al análisis limpio, ordenado y con garantías. Llega dentro de un archivo, con un formato, con huecos, con duplicados y con una historia que casi siempre se ha perdido.

La ingeniería de datos es el oficio de cuidar ese camino. Se ocupa de leer los datos sin romperlos, de guardarlos de forma que se puedan consultar rápido, de comprobar que cumplen lo prometido y de dejar escrito de dónde vienen. Se ocupa también de algo que suele olvidarse: poder repetir el proceso dentro de seis meses, en otra máquina, y obtener las mismas cifras.

El bloque empieza por lo más concreto. Primero el archivo CSV, que todo el mundo usa y casi nadie entiende del todo. Después el formato columnar Parquet, el lenguaje SQL para preguntar y DuckDB, un motor pequeño que corre en tu propio ordenador. Con esas cuatro piezas ya puedes leer, guardar y consultar datos. Luego llega el proceso completo, que se llama ETL, y las ideas que lo hacen confiable: validación, linaje, versionado y catálogo.

La segunda mitad profundiza. Habla de tipos y esquemas, de normalización relacional, de claves e integridad, de SQL analítico con ventanas, de ingesta por lotes y por incrementos, de particiones, de contratos de datos y de pruebas de calidad. Trata sin rodeos los datos faltantes y duplicados. Y termina con temas de madurez: metadatos, versionado de conjuntos enteros, temporalidad bitemporal, licencias y minimización, bajo consumo de recursos y reproducción local o en Colab.

La justificación del bloque cabe en una frase: la ingeniería de datos debe cubrir calidad, temporalidad, trazabilidad y reproducción. Esas cuatro palabras son el hilo de todo lo que sigue. Calidad es que los datos sean correctos y estén completos. Temporalidad es saber a qué momento se refieren y cuándo los conocimos. Trazabilidad es poder seguir su rastro. Reproducción es poder repetirlo.

Una advertencia de honestidad sobre el estado del trabajo. El temario de las veintisiete clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Todo lo que lees aquí es una guía de estudio y no sustituye a las clases futuras ni ha pasado una revisión humana independiente.

Una segunda advertencia, esta vez sobre los datos. Todo en este bloque trabaja con datos sintéticos o públicos autorizados. No hay datos personales, ni credenciales, ni conexiones a bancos u operadores. Los ejemplos numéricos de esta guía se ejecutaron con Python y su módulo estándar de SQLite, y las cifras que verás son las que salieron de esa ejecución.

## Por qué está en ese lugar de la ruta

B72 tiene dos prerrequisitos: [B21](../B21/README.md), que enseña estadística descriptiva, y [B71](../B71/README.md), que enseña arquitectura de software. Cada uno aporta una mitad de lo que necesitas aquí.

De B21 viene la sensibilidad para mirar un conjunto de datos. Saber qué es una media, una mediana o un valor atípico es lo que permite darse cuenta de que algo huele mal. Un sensor que marca menos novecientos noventa y nueve grados no es una temperatura extrema: es una convención de «no hay dato» que se coló en la media. Sin el ojo estadístico, las pruebas de calidad se vuelven recetas sin sentido.

De B71 viene el pensamiento por piezas. Una tubería de datos es una pequeña arquitectura. Tiene componentes con responsabilidades claras, interfaces entre ellos y decisiones sobre qué se acopla a qué. Ideas como separar etapas, definir contratos y aislar los cambios se aplican aquí casi sin modificar. Si ya viste cómo se divide un sistema en módulos, verás con naturalidad por qué los datos también se organizan en zonas.

Este bloque está donde está porque las simulaciones y los modelos posteriores comen datos. Un modelo de riesgo, una comparación de estrategias o una reproducción de un resultado histórico dependen de que la capa de datos sea honesta. Es mucho más barato asegurar esa capa una vez, con método, que descubrir tarde que todas las conclusiones descansaban en un archivo mal leído.

Hay otra razón, de método. El programa insiste en que todo resultado debe poder repetirse. Un cálculo es reproducible solo si los datos de entrada también lo son: mismo contenido, misma versión, mismo significado. Esa condición no la garantiza el código de análisis. La garantizan las prácticas de este bloque.

Los bloques posteriores usan lo que aquí se aprende sin pedir permiso. Cuando más adelante se hable de series temporales, de bases de datos transaccionales o de auditoría de un sistema, se dará por sabido qué es un esquema, qué es un linaje y por qué un duplicado no es un detalle menor.

## Antes de empezar

No necesitas experiencia previa con bases de datos. Necesitas tres cosas, y todas son modestas.

La primera es soltura básica con una hoja de cálculo o con una tabla: saber qué es una fila, una columna y una celda. Todo el bloque habla de tablas. Si ya sabes ordenar y filtrar en una hoja de cálculo, tienes la intuición de lo que SQL hace con palabras.

La segunda es tener Python instalado y poder ejecutar un script pequeño. Los ejemplos de esta guía usan solo la biblioteca estándar: el módulo `csv`, el módulo `sqlite3` y el módulo `hashlib`. No hay que instalar nada. Cuando una clase use DuckDB o Parquet, hará falta instalar esas bibliotecas, y la clase de reproducción local y Colab explica cómo hacerlo de forma repetible. En la máquina donde se redactó esta guía DuckDB no estaba instalado, por eso los ejemplos numéricos usan SQLite, que habla un SQL muy parecido.

La tercera es una actitud: desconfiar con cariño. Cada vez que abras un archivo de datos, pregúntate qué podría estar mal. Es un hábito que se entrena y que este bloque convierte en procedimiento.

Conviene tener a mano un directorio de trabajo vacío. Allí guardarás archivos de prueba, scripts y resultados. Si usas Git, mejor: varias ideas del bloque, como el versionado y el linaje, se entienden mucho mejor al verlas en un historial real.

Un último consejo antes de empezar. No intentes memorizar la sintaxis de SQL ni los nombres de las opciones de cada herramienta. Eso se consulta. Lo que sí vale la pena grabarse es el porqué: por qué un esquema protege, por qué un duplicado distorsiona, por qué una fecha tiene dos significados. El resto es documentación.

## Mapa del bloque

El bloque tiene veintisiete clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases: CSV, Parquet, SQL, DuckDB, ETL, Validación, Linaje, Versionado, Catálogo y Datos históricos. La segunda, profundización y transferencia, reúne diecisiete clases que afinan y conectan lo anterior, desde los tipos de datos hasta la reproducción en Colab.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  CSV[CSV] --> TIP[Tipos y esquemas]
  CSV --> PQ[Parquet]
  PQ --> COL[Formatos columnares]
  COL --> PART[Particionamiento]
  SQL[SQL] --> DK[DuckDB]
  SQL --> NOR[Normalización]
  NOR --> CLA[Claves e integridad]
  SQL --> VEN[SQL analítico y ventanas]
  DK --> BC[DuckDB y SQLite en bajo consumo]
  CSV --> ETL[ETL]
  ETL --> LOT[Ingesta por lotes]
  LOT --> INC[Ingesta incremental]
  ETL --> VAL[Validación]
  VAL --> CON[Contratos de datos]
  CON --> PRU[Pruebas de calidad]
  PRU --> FAL[Faltantes y duplicados]
  ETL --> LIN[Linaje]
  LIN --> MET[Linaje y metadatos]
  MET --> CAT[Catálogo]
  ETL --> VER[Versionado]
  VER --> VD[Versionado de datasets]
  VER --> HIS[Datos históricos]
  HIS --> BIT[Temporalidad bitemporal]
  CAT --> LIC[Licencias y minimización]
  BC --> REP[Reproducción local y Colab]
  VD --> REP
```

La primera figura es un mapa visual de las veintisiete clases, ordenadas como se estudian. Cada fila se lee de izquierda a derecha y, al terminarla, se baja a la siguiente. El color ámbar marca el núcleo conceptual y el azul la profundización.

![Mapa de las veintisiete clases del bloque en dos fases](../../assets/diagrams/B72/01-mapa-de-clases.svg)

Un detalle de numeración. Las clases del núcleo avanzan de dos en dos (C01, C03, y así hasta C19), mientras que las de profundización van de C21 a C37 con un salto. Es una herencia de la numeración del programa y no indica dificultad. Lo que manda es la secuencia de estudio, que es la que sigue el mapa y la tabla de clases.

La segunda figura resume la idea que organiza todo el bloque: una tubería de datos. A la izquierda está la fuente, por ejemplo un archivo CSV. Los datos pasan por la ingesta, se guardan sin tocar en una zona cruda, se limpian y tipan en una zona curada y llegan a la consulta. Entre cada paso hay una puerta de calidad: una comprobación que detiene el avance si algo falla.

![Tubería de datos con cinco etapas, puertas de calidad y cuatro prácticas transversales](../../assets/diagrams/B72/02-tuberia-con-puertas.svg)

Debajo de la tubería la figura muestra cuatro prácticas que no pertenecen a una etapa concreta, porque acompañan a todas. El contrato dice qué se promete. El linaje cuenta de dónde viene cada cosa. La versión fija qué conjunto exacto se usó. El catálogo dice dónde vive cada conjunto, quién lo cuida y bajo qué licencia se usa. Casi todas las clases del bloque son, en el fondo, una mirada de cerca a una de esas cajas.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B72-C01 — CSV](B72-C01.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C03 — Parquet](B72-C03.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C05 — SQL](B72-C05.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C07 — DuckDB](B72-C07.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C09 — ETL](B72-C09.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C11 — Validación](B72-C11.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C13 — Linaje](B72-C13.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C15 — Versionado](B72-C15.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C17 — Catálogo](B72-C17.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C19 — Datos históricos](B72-C19.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C21 — Tipos y esquemas de datos](B72-C21.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C22 — Normalización relacional](B72-C22.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C23 — Claves e integridad referencial](B72-C23.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C24 — SQL analítico y ventanas](B72-C24.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C25 — Formatos columnares](B72-C25.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C26 — Ingesta por lotes](B72-C26.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C27 — Ingesta incremental](B72-C27.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C28 — Particionamiento y almacenamiento](B72-C28.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C29 — Contratos de datos](B72-C29.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C30 — Pruebas de calidad](B72-C30.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C31 — Datos faltantes y duplicados](B72-C31.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C32 — Linaje y metadatos](B72-C32.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C33 — Versionado de datasets](B72-C33.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C34 — Temporalidad bitemporal](B72-C34.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C35 — Licencias y minimización](B72-C35.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C36 — DuckDB y SQLite en bajo consumo](B72-C36.md) | 📝 ficha (por desarrollar) | B21, B71 |
| [B72-C37 — Reproducción local y Colab](B72-C37.md) | 📝 ficha (por desarrollar) | B21, B71 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Ninguna de las veintisiete clases de este bloque está desarrollada todavía: son fichas con el temario revisado y su redacción completa está pendiente.

### B72-C01 — CSV

La pregunta de esta clase es cómo se guarda una tabla en texto plano y qué puede salir mal al leerla. Un CSV es un archivo donde cada línea es una fila y los valores se separan con un carácter, normalmente una coma o un punto y coma. Su gran virtud es que cualquier programa lo abre. Su gran defecto es que no dice nada sobre sí mismo: ni qué tipo tiene cada columna, ni qué codificación usa, ni qué significa un campo vacío.

Un ejemplo breve: en un CSV con separador punto y coma, el valor `12,50` es un número con coma decimal. Si el lector espera coma como separador de campos, partirá ese valor en dos columnas y desordenará toda la fila. Otro clásico son los campos con comillas que contienen el propio separador.

Lo que más cuesta es aceptar que leer un CSV es interpretar, no solo cargar. Hay que decidir el separador, la codificación, el formato de fechas y qué cuenta como dato ausente. La clase conecta con Tipos y esquemas de datos, que formaliza esas decisiones, y con ETL, que las convierte en un paso repetible.

### B72-C03 — Parquet

Esta clase pregunta por qué existen formatos distintos del CSV y qué se gana con ellos. Parquet es un formato abierto de archivo que guarda los datos por columnas en vez de por filas, con el tipo de cada columna anotado dentro del archivo y con compresión. Es un formato binario: no se abre con un editor de texto, pero a cambio es compacto y rápido.

La idea central se entiende con una biblioteca. Un CSV es como un archivo donde cada ficha de un lector está completa, una detrás de otra. Parquet es como tener los apellidos juntos en un cajón, los años de nacimiento en otro y los teléfonos en un tercero. Si solo quieres contar cuántos lectores nacieron antes de 1990, abres un solo cajón.

Lo que cuesta es el cambio de hábito. Ya no se puede inspeccionar el archivo con un editor ni arreglarlo a mano; hace falta una herramienta que lo lea. A cambio, los tipos viajan con los datos. La clase se apoya en CSV como punto de partida y se prolonga en Formatos columnares, donde se explica con más detalle por qué guardar por columnas acelera ciertas consultas.

### B72-C05 — SQL

La pregunta aquí es cómo se le pide a una tabla lo que uno quiere sin explicarle cómo obtenerlo. SQL es un lenguaje declarativo: describes el resultado deseado y el motor decide el camino. Sus piezas básicas son seleccionar columnas, filtrar filas, agrupar y resumir, y unir tablas.

Un ejemplo: «cuántos pedidos y qué monto total tiene cada cliente» se escribe con una unión de la tabla de clientes con la de pedidos, seguida de una agrupación. Un detalle que sorprende a quien empieza es el tipo de unión. Si quieres que aparezcan también los clientes sin pedidos, necesitas una unión externa; con una unión interna esos clientes desaparecen en silencio.

Lo que más cuesta es pensar en conjuntos de filas y no en bucles. Quien viene de programar tiende a imaginar que recorre fila por fila, y eso lleva a consultas torpes. La clase conecta con DuckDB, donde se practica, y con Normalización relacional y SQL analítico, que la llevan más lejos.

### B72-C07 — DuckDB

Esta clase responde a una duda práctica: ¿hace falta montar un servidor para consultar datos con SQL? La respuesta es que no. DuckDB es un motor de bases de datos analítico que funciona dentro de tu propio programa, sin servidor aparte, y puede consultar directamente archivos CSV y Parquet.

La idea central es que el motor viaja con el análisis. Instalas una biblioteca, escribes una consulta SQL sobre un archivo y obtienes una tabla. Eso reduce muchísimo la distancia entre tener un archivo y hacerle una pregunta. Es una herramienta pensada para análisis: muchas filas, pocas escrituras simultáneas.

Un ejemplo breve: contar las filas de un archivo Parquet con una sola línea de SQL, sin cargarlo antes en memoria entera. Lo que suele costar es distinguir para qué sirve cada motor, porque DuckDB no sustituye a una base de datos que atiende miles de operaciones de escritura por segundo. La clase conecta con SQL, de donde toma el lenguaje, y con DuckDB y SQLite en bajo consumo, donde se comparan ambos.

### B72-C09 — ETL

La pregunta es cómo se convierte un archivo recibido en una tabla confiable de forma repetible. ETL son las siglas de extraer, transformar y cargar. Extraer es leer los datos de su origen. Transformar es limpiarlos, darles tipo y darles forma. Cargar es guardarlos en su destino. A veces se invierte el orden, cargando primero y transformando después, y entonces se habla de ELT.

La idea central es que el proceso debe ser un programa y no una serie de clics. Un programa se puede volver a ejecutar, revisar y probar. Si alguien limpia un archivo a mano en una hoja de cálculo, nadie sabrá después qué cambió.

Ejemplo breve: un archivo diario de ventas se lee, se convierten las fechas al formato estándar, se descartan filas sin identificador y se guarda el resultado. Cada decisión queda escrita en código. Cuesta resistir la tentación del arreglo manual. La clase es el eje del bloque: conecta con Validación, Linaje, Versionado e Ingesta por lotes y por incrementos.

### B72-C11 — Validación

Esta clase pregunta cómo sabemos que los datos están bien antes de usarlos. Validar es comprobar reglas explícitas: que una columna no tenga vacíos, que un porcentaje esté entre cero y cien, que un identificador no se repita, que una fecha no esté en el futuro.

La idea central es que una regla escrita vale más que una sospecha. Mientras la regla viva en la cabeza de alguien, se aplica a veces y a ojo. Cuando se escribe como comprobación, se aplica siempre y deja constancia. Conviene distinguir las reglas que detienen todo, porque violarlas invalida el resultado, de las que solo avisan.

Ejemplo: en una tabla de lecturas de sensores, una regla de rango puede detectar el valor menos novecientos noventa y nueve que codifica «sin dato». Cuesta decidir qué hacer ante una violación: descartar, corregir o detener. La clase conecta con Pruebas de calidad, que sistematiza el enfoque, y con Contratos de datos, que dicen quién debe cumplir cada regla.

### B72-C13 — Linaje

La pregunta es de dónde viene un número y qué le pasó por el camino. El linaje, en inglés lineage, es el registro del origen de un dato y de las transformaciones que sufrió hasta llegar a donde está.

La idea central es poder responder «¿por qué esta cifra vale esto?». Sin linaje, una cifra sospechosa obliga a investigar a ciegas. Con linaje, se sigue la cadena hacia atrás: este informe sale de esta tabla, que sale de este archivo, que se descargó en esta fecha con este procedimiento.

Un ejemplo sencillo y muy humilde: guardar junto a cada archivo derivado el nombre del archivo de origen, la fecha de proceso y la versión del script. Eso ya es linaje. Lo que cuesta es la disciplina de registrarlo desde el principio, porque reconstruirlo después casi nunca es posible. La clase conecta con ETL, que genera los pasos que se registran, y con Linaje y metadatos, que lo amplía.

### B72-C15 — Versionado

Esta clase pregunta cómo evitar que un conjunto de datos cambie sin que nadie se entere. Versionar es dar un nombre o una huella verificable a cada estado de los datos y del código que los produce, de modo que se pueda volver a uno concreto.

La idea central es que «los datos de ayer» y «los datos de hoy» son cosas distintas y deben poder distinguirse. Una forma muy simple de lograrlo es calcular una huella criptográfica del contenido: si cambia un solo carácter, la huella cambia por completo. Otra es guardar cada entrega en una carpeta con su fecha y no sobrescribir nunca.

Ejemplo breve: dos archivos que difieren en un solo número producen huellas totalmente diferentes, y eso permite detectar cambios silenciosos. Cuesta aceptar el espacio extra que ocupan las copias. La clase conecta con Versionado de datasets, que trata conjuntos grandes, y con Datos históricos, donde la versión se cruza con el tiempo.

### B72-C17 — Catálogo

La pregunta es cómo encuentra otra persona, o tú mismo dentro de un año, los datos que existen y entiende qué son. Un catálogo de datos es un inventario descriptivo: para cada conjunto indica qué contiene, dónde está, quién es responsable, con qué licencia se puede usar y cuándo se actualizó.

La idea central es que un dato sin descripción es casi un dato perdido. Un archivo llamado `datos_final_v3.csv` no dice nada. Un catálogo, aunque sea una tabla sencilla en un archivo, responde a las preguntas que siempre se repiten.

Un ejemplo mínimo: una hoja con una fila por conjunto, con columnas de nombre, descripción, responsable, ubicación, licencia y fecha de última revisión. Lo que cuesta es mantenerlo vivo, porque un catálogo desactualizado engaña más que ayuda. La clase conecta con Linaje y metadatos, que alimentan el catálogo, y con Licencias y minimización, porque la licencia es uno de sus campos.

### B72-C19 — Datos históricos

Esta clase pregunta qué pasa cuando los datos cambian con el tiempo y queremos conservar el pasado. Un dato histórico es uno que no se sobrescribe: cuando algo cambia, se añade un registro nuevo y se conserva el anterior.

La idea central es distinguir entre «el valor actual» y «la historia del valor». Piensa en la dirección de un cliente. Si la actualizas pisando la anterior, pierdes la posibilidad de saber dónde vivía cuando hizo cierta compra. Una tabla histórica guarda cada dirección con el periodo en que fue válida.

Un ejemplo: un precio que cambia tres veces en el año se guarda como tres filas con fecha de inicio y de fin. Lo que cuesta es que las consultas se complican, porque hay que elegir qué momento se quiere ver. La clase conecta con Versionado, que es el mismo problema visto desde el contenido, y con Temporalidad bitemporal, que lo refina añadiendo un segundo reloj.

### B72-C21 — Tipos y esquemas de datos

La pregunta es qué significa realmente cada columna y cómo se lo decimos al ordenador. Un tipo de dato indica la naturaleza de un valor: entero, número decimal, texto, fecha, booleano. Un esquema es la descripción completa de una tabla: sus columnas, sus tipos y sus restricciones.

La idea central es que el tipo protege. Si una columna es de tipo fecha, el valor `31/02/2024` se rechaza, y si es de tipo entero, el texto «veinte» también. Sin tipos, todo es texto y los errores aparecen mucho después, lejos de su causa.

Ejemplo: guardar dinero como número decimal binario puede introducir diferencias minúsculas al sumar muchos valores; por eso se suele usar enteros de centavos o tipos decimales exactos. Cuesta decidir el tipo adecuado ante datos desordenados. La clase se apoya en CSV y Parquet, que representan los tipos de forma muy distinta, y prepara a Contratos de datos.

### B72-C22 — Normalización relacional

Esta clase pregunta cómo organizar los datos en varias tablas para no repetir información. Normalizar es dividir una tabla grande en tablas pequeñas, cada una sobre una sola cosa, y relacionarlas mediante identificadores.

La idea central es que cada hecho debe guardarse una sola vez. Imagina una tabla de pedidos donde el nombre y la dirección del cliente se repiten en cada fila. Si el cliente cambia de dirección, hay que corregirla en muchas filas, y es fácil olvidar alguna. Si el cliente vive en su propia tabla y el pedido solo guarda su identificador, el cambio se hace una vez.

Un ejemplo con tres tablas: clientes, pedidos y productos, unidas por identificadores. Lo que cuesta es saber cuándo parar: normalizar en exceso complica las consultas, y en análisis a veces conviene una tabla ancha y repetida a propósito. La clase conecta con Claves e integridad referencial y con SQL, que une las tablas de nuevo.

### B72-C23 — Claves e integridad referencial

La pregunta es cómo garantizar que las relaciones entre tablas no se rompan. Una clave primaria es la columna, o conjunto de columnas, que identifica de forma única cada fila. Una clave foránea es una columna que apunta a la clave primaria de otra tabla. La integridad referencial es la regla que dice que esa flecha siempre debe llegar a algún sitio.

La idea central es que la base de datos puede vigilar por nosotros. Si intentas registrar un pedido para un cliente que no existe, una restricción de clave foránea lo rechaza en el acto. Así se evitan los pedidos huérfanos, que de otro modo contaminan los resúmenes sin que nadie lo note.

Un ejemplo: al insertar un pedido con un cliente inexistente, el motor responde con un error de restricción. Cuesta elegir buenas claves: un identificador artificial es estable, mientras que uno natural, como un correo, puede cambiar. La clase conecta con Normalización relacional, de la que es compañera inseparable, y con Datos faltantes y duplicados.

### B72-C24 — SQL analítico y ventanas

Esta clase pregunta cómo calcular acumulados, comparaciones con la fila anterior o posiciones dentro de un grupo sin perder el detalle de cada fila. Las funciones de ventana calculan un valor para cada fila mirando un conjunto de filas relacionadas, la ventana, pero sin colapsarlas como hace una agrupación.

La idea central es la diferencia entre agrupar y abrir una ventana. Agrupar resume muchas filas en una. Una ventana conserva todas las filas y les añade una columna calculada con vista al entorno. Sirve para totales acumulados, medias móviles, el valor anterior o la posición en un ranking.

Ejemplo: para cada cliente, mostrar cada pedido junto al total acumulado hasta esa fecha y el monto del pedido anterior. Lo difícil es la sintaxis y entender qué filas incluye cada ventana. La clase conecta con SQL, que es su base, y con Datos históricos, donde los acumulados y las comparaciones con el pasado son habituales.

### B72-C25 — Formatos columnares

La pregunta es por qué guardar por columnas acelera tantas consultas analíticas y cuándo no conviene. Un formato columnar guarda juntos todos los valores de una misma columna. Como los valores contiguos se parecen entre sí, se comprimen muy bien, y una consulta que usa pocas columnas lee solo esas.

La idea central es leer menos. Si una tabla tiene diez columnas y tu consulta usa dos, un formato por columnas puede saltarse el ochenta por ciento de los datos. En una tabla de un millón de filas con diez columnas de ocho bytes, eso son ochenta megabytes contra dieciséis, sin contar la compresión.

Lo que cuesta es no generalizar: si necesitas leer filas completas de una en una, como en una aplicación que muestra una ficha, el formato por filas puede ser mejor. La clase profundiza lo visto en Parquet y se prolonga en Particionamiento y almacenamiento.

### B72-C26 — Ingesta por lotes

Esta clase pregunta cómo traer datos periódicamente en bloques completos. La ingesta por lotes carga conjuntos de datos enteros a intervalos: cada noche, cada hora o cada semana. Es la forma más simple y más común de alimentar un sistema.

La idea central es que cada lote debe ser una unidad con identidad propia. Se sabe cuándo llegó, de qué fuente, cuántas filas trajo y si pasó las validaciones. Si algo falla, se repite el lote completo, y eso solo es posible si cargar dos veces el mismo lote no duplica los datos.

Un ejemplo: un archivo diario de lecturas se carga en una tabla y se registra en una tabla de control. Cuesta diseñar el reintento: el error clásico es cargar un lote a medias y repetirlo sin limpiar. La clase conecta con ETL, que es su proceso base, y con Ingesta incremental, que resuelve el caso de volúmenes demasiado grandes para recargar todo.

### B72-C27 — Ingesta incremental

La pregunta es cómo traer solo lo nuevo en vez de volver a copiarlo todo. En una ingesta incremental el sistema recuerda hasta dónde llegó, con una marca de agua, y en la siguiente ejecución trae solo lo posterior a ella. Esa marca puede ser un identificador creciente o una fecha de modificación.

La idea central es ahorrar trabajo sin perder datos. Funciona bien cuando la fuente solo añade registros. Se complica si la fuente modifica o borra filas antiguas, porque la marca de agua ya pasó por ellas y no las verá cambiar.

Ejemplo comprobado: una fuente tiene diez registros. La primera carga trae los seis primeros. La segunda carga trae los tres siguientes, hasta el nueve. Una tercera ejecución sobre la misma fuente no trae nada nuevo. Cuesta el caso de los datos que llegan tarde. La clase conecta con Ingesta por lotes y con Datos históricos.

### B72-C28 — Particionamiento y almacenamiento

Esta clase pregunta cómo repartir los datos en archivos y carpetas para que las consultas lean solo lo necesario. Particionar es dividir un conjunto grande según el valor de una columna, por ejemplo una carpeta por año y mes. Cuando una consulta filtra por esa columna, el motor ignora las demás carpetas.

La idea central es que la organización física afecta al coste. Una partición bien elegida permite leer un mes sin tocar los otros once. Una mal elegida produce miles de archivos diminutos, que son lentos de manejar.

Un ejemplo de cuentas: cinco años de datos diarios son mil ochocientas veinticinco carpetas si se particiona por día, algo excesivo para datos modestos. Por mes serían sesenta. Cuesta encontrar el punto medio. La clase conecta con Formatos columnares, porque ambas técnicas se combinan, y con Versionado de datasets.

### B72-C29 — Contratos de datos

La pregunta es cómo ponemos por escrito lo que quien produce datos promete a quien los consume. Un contrato de datos es un acuerdo explícito sobre las columnas, sus tipos, su significado, su frecuencia de actualización y las reglas de calidad que se garantizan.

La idea central es que los cambios dejan de ser sorpresas. Si el productor decide renombrar una columna, el contrato obliga a avisar y a versionar el cambio. Esto es la aplicación directa de la idea de interfaz que viste en B71: lo que cruza una frontera se documenta y se comprueba.

Ejemplo: un contrato que dice que la columna de monto nunca es nula y siempre está en unidades de la moneda local. Lo difícil no es escribirlo, sino acordarlo entre personas y mantenerlo. La clase conecta con Tipos y esquemas, que forman su núcleo técnico, y con Pruebas de calidad, que lo vigilan automáticamente.

### B72-C30 — Pruebas de calidad

Esta clase pregunta cómo se comprueba la calidad de los datos de forma automática y continua. Una prueba de calidad es una comprobación ejecutable sobre los datos: no hay duplicados en la clave, el porcentaje de nulos no supera un umbral, los totales de dos tablas coinciden.

La idea central es tratar los datos como se trata el código. Así como un programa tiene pruebas que fallan cuando algo se rompe, los datos tienen pruebas que fallan cuando llegan mal. Se ejecutan en cada carga y su resultado se registra.

Un ejemplo: contar filas totales, filas con valor y valores distintos de la clave, y comparar. Si hay seis filas pero solo cinco identificadores distintos, hay un duplicado. Cuesta elegir umbrales sensatos y evitar alertas que nadie lee. La clase conecta con Validación, que es su punto de partida, y con Datos faltantes y duplicados.

### B72-C31 — Datos faltantes y duplicados

La pregunta es qué hacemos con lo que falta y con lo que sobra. Un dato faltante es un valor ausente. Un duplicado es un registro que aparece más de una vez. Ambos distorsionan los resultados, a veces de forma sutil.

La idea central es que cada caso exige una decisión consciente y documentada. Un vacío puede significar «no se midió», «no aplica» o «error de captura», y cada significado pide un tratamiento distinto. Un duplicado puede ser un reenvío accidental o dos eventos reales idénticos.

Ejemplo comprobado: en seis lecturas con un duplicado, un vacío y un valor centinela de menos novecientos noventa y nueve, la media ingenua da un valor absurdo. Quitar el centinela y el vacío la corrige. Cuesta resistir el arreglo automático que esconde el problema. La clase conecta con Claves e integridad referencial y con Pruebas de calidad.

### B72-C32 — Linaje y metadatos

Esta clase pregunta qué información sobre los datos conviene guardar además de los datos mismos. Los metadatos son datos sobre los datos: su origen, su fecha de creación, su esquema, su responsable, el script que los generó.

La idea central es ampliar el linaje de la clase inicial a todo el ciclo de vida. Ya no basta con saber de qué archivo viene una tabla: se quiere saber qué columnas de la salida dependen de qué columnas de la entrada y qué transformación las une.

Un ejemplo: guardar junto a cada resultado un pequeño archivo de texto con la huella de la entrada, la versión del programa y la fecha. Lo que cuesta es hacerlo automático, porque el registro manual se abandona. La clase conecta con Linaje y Catálogo, que consumen estos metadatos, y con Reproducción local y Colab.

### B72-C33 — Versionado de datasets

La pregunta es cómo versionar conjuntos de datos grandes, donde copiar todo cada vez sería inviable. Un dataset versionado tiene identificadores de versión, una lista de qué cambió y la posibilidad de recuperar cualquier estado anterior.

La idea central es separar el contenido de la referencia. En lugar de copiar los datos en cada versión, se guarda un manifiesto que lista los archivos y sus huellas. Dos versiones comparten los archivos que no cambiaron y difieren solo en el manifiesto.

Ejemplo: una versión 1 con tres archivos y una versión 2 que reemplaza solo uno. La segunda versión reutiliza los otros dos. Cuesta decidir cuándo una modificación merece nueva versión. La clase profundiza el Versionado de la fase inicial y conecta con Particionamiento, porque los archivos de una partición son la unidad natural de cambio.

### B72-C34 — Temporalidad bitemporal

Esta clase pregunta algo sutil: ¿a qué fecha nos referimos cuando hablamos de «cuándo»? Hay dos relojes. El tiempo de validez es cuándo el hecho fue cierto en el mundo. El tiempo de registro es cuándo lo supo el sistema. Un modelo bitemporal guarda ambos.

La idea central es poder responder dos preguntas distintas: «¿qué valía el precio el primero de febrero?» y «¿qué creíamos que valía el primero de febrero, según lo sabíamos el primero de abril?». Cuando se corrigen datos con retraso, las dos respuestas difieren, y para reproducir un informe antiguo hace falta la segunda.

Ejemplo comprobado: un precio de 100 registrado en enero se corrige a 90 en marzo, con efecto retroactivo. Consultado con el conocimiento de febrero da 100; con el de abril da 90. Lo difícil es no confundir los dos relojes. La clase conecta con Datos históricos, de los que parte, y con Versionado.

### B72-C35 — Licencias y minimización

La pregunta es qué derecho tenemos a usar un dato y cuánto necesitamos realmente guardar. Una licencia dice qué usos permite un conjunto de datos: copiar, modificar, redistribuir, usar con fines comerciales. La minimización es el principio de recoger y conservar solo lo imprescindible para el propósito.

La idea central es que la utilidad técnica no da permiso. Que un archivo sea fácil de descargar no significa que se pueda redistribuir. Y que un dato personal sea fácil de guardar no significa que deba guardarse. Este programa solo usa datos sintéticos o públicos autorizados, y esta clase explica por qué.

Un ejemplo de análisis: ante un conjunto con una columna de identificación personal que el estudio no necesita, la decisión correcta es no incorporarla. Cuesta que las licencias reales dependen de texto y jurisdicción, así que cada caso debe leerse en la fuente. La clase conecta con Catálogo, que registra la licencia, y con Linaje, que permite demostrar el origen.

### B72-C36 — DuckDB y SQLite en bajo consumo

Esta clase pregunta cómo hacer análisis serio en un ordenador modesto. Tanto DuckDB como SQLite son motores que viven dentro de un programa y no necesitan servidor. SQLite está pensado para muchas escrituras pequeñas y fiables; DuckDB, para consultas analíticas sobre muchas filas.

La idea central es elegir la herramienta por el patrón de uso. Para guardar el estado de una aplicación pequeña, SQLite. Para resumir millones de filas de un archivo, DuckDB. Y para ambos, el consumo de memoria se controla leyendo por partes y consultando directamente los archivos en lugar de cargarlos enteros.

Un ejemplo de reflexión: un archivo de varios gigabytes puede consultarse sin cargarlo todo si el motor lee solo las columnas necesarias. Cuesta no sobredimensionar la solución. La clase conecta con DuckDB, de la fase inicial, y con Reproducción local y Colab.

### B72-C37 — Reproducción local y Colab

La pregunta final del bloque es cómo lograr que otra persona, en otra máquina, obtenga exactamente tus cifras. Reproducir es volver a ejecutar el proceso completo y llegar al mismo resultado. Colab es un entorno de cuadernos en la nube; un ordenador local es el otro extremo. Ambos se pueden usar, pero ninguno garantiza nada por sí solo.

La idea central es fijar todo lo que puede variar: versiones de las bibliotecas, huella de los datos de entrada, semillas aleatorias y orden de ejecución. Un cuaderno que depende del estado en que se ejecutaron sus celdas no es reproducible, aunque funcione en tu pantalla.

Un ejemplo de lista: un archivo de requisitos con versiones exactas, una huella de cada entrada y un script único que ejecuta todo de principio a fin. Cuesta la disciplina de probarlo en un entorno limpio. La clase cierra el bloque y conecta con Versionado de datasets y con Linaje y metadatos, que aportan las huellas y los registros que lo hacen posible.

## Conceptos clave paso a paso

Antes de pasar a los ejemplos conviene detenerse en seis ideas que sostienen todo el bloque. No son clases separadas. Son maneras de pensar que atraviesan las veintisiete.

### Formato, esquema y significado son tres cosas distintas

Cuando recibes un archivo, hay tres niveles de información y casi siempre se mezclan. El formato es la forma física: texto separado por comas, binario columnar, y así. El esquema es la estructura: cuántas columnas hay, cómo se llaman y de qué tipo son. El significado es lo que cada columna quiere decir en el mundo: si «monto» está en pesos o en dólares, con impuestos o sin ellos.

Un CSV da formato y, con suerte, nombres de columna. No da tipos ni significado. Parquet da formato y tipos. Ninguno da significado. Por eso existen los contratos y los catálogos: el significado hay que escribirlo aparte. El error más caro del oficio es creer que, porque el archivo se abrió sin error, los datos se entendieron.

### Datos crudos y datos curados

Una regla de oro dice que nunca se modifica la copia original. Los datos entran a una zona cruda tal como llegaron, sin cambiar un carácter. Desde allí, un programa genera la zona curada, con tipos correctos, nombres consistentes y reglas verificadas.

La razón es simple. Si te equivocas al limpiar, puedes volver a empezar desde la copia fiel. Y si alguien pregunta qué se recibió realmente, tienes la respuesta. Es la misma lógica de un fotógrafo que guarda el negativo y trabaja siempre sobre copias.

### Idempotencia: repetir sin daño

Un proceso es idempotente si ejecutarlo dos veces produce el mismo resultado que ejecutarlo una. Parece un tecnicismo, pero es la propiedad que permite reintentar sin miedo. Si una carga se interrumpe a la mitad y puedes volver a lanzarla sin duplicar nada, tu tubería es robusta.

Se consigue de varias maneras: borrar y reescribir el destino de ese lote, usar claves únicas que rechazan repeticiones, o comprobar en una tabla de control si el lote ya se cargó. La analogía es un interruptor de «encendido» frente a uno de «alternar»: pulsar el primero dos veces no cambia nada, pulsar el segundo sí. El límite de la analogía es que en datos la idempotencia no es automática: hay que diseñarla.

### Los datos tienen tiempo, y el tiempo tiene dos relojes

Casi todo dato se refiere a un momento. Pero hay dos momentos distintos. Uno es cuándo ocurrió el hecho. El otro es cuándo lo registramos. Cuando las correcciones llegan tarde, ambos se separan.

Imagina una libreta de precios. En enero anotas que un producto costaba cien. En marzo descubres que, en realidad, desde enero costaba noventa, y lo corriges. La libreta ahora dice noventa, pero el informe que enviaste en febrero decía cien. Para explicar por qué ese informe decía cien, necesitas saber qué sabías en febrero. Ese es el reloj de registro.

### Calidad es una propiedad medible

«Datos de buena calidad» suena a opinión. En ingeniería se convierte en comprobaciones concretas. Se suelen mirar varias dimensiones: completitud (¿faltan valores?), unicidad (¿hay repetidos?), validez (¿cumplen el formato y el rango?), consistencia (¿coinciden entre tablas?) y actualidad (¿están al día?).

Cada dimensión se traduce en una consulta que devuelve un número. Ese número se compara con un umbral. Así la calidad deja de ser una impresión y pasa a ser un panel con luces verdes y rojas. Lo importante es que el umbral lo decide el uso: un dato puede ser suficiente para una estimación gruesa y no serlo para una auditoría.

### Reproducibilidad como cadena

Un resultado es reproducible si se puede reconstruir toda la cadena que lo produjo. La cadena tiene cuatro eslabones: datos de entrada identificados por huella, código en una versión concreta, entorno con bibliotecas fijadas y orden de ejecución definido. Si falta uno, la cadena se rompe.

Piensa en una receta. Para que otra persona obtenga el mismo plato necesita los mismos ingredientes, las mismas cantidades, el mismo horno y los mismos pasos. Si te falta solo la temperatura del horno, el plato sale distinto. En datos pasa igual, solo que el fallo es menos visible porque el resultado no se ve distinto a simple vista: son las cifras las que cambian en el cuarto decimal.

## Ejemplos guiados

Todos los ejemplos siguientes son sintéticos. Las cifras salen de ejecutar Python 3 con el módulo `sqlite3`, cuya versión del motor en la máquina de redacción era 3.46.1. SQL de ventanas funciona desde versiones relativamente recientes de SQLite, y DuckDB lo admite también.

### Ejemplo 1: leer un CSV con trampas

Partimos de este texto, que simula un CSV con punto y coma, coma decimal, un campo con comillas y un duplicado:

```
id;fecha;monto;nota
1;2024-01-05;"12,50";ok
2;2024-01-06;8,00;"dice ""hola"""
3;2024-01-06;;sin monto
3;2024-01-06;;sin monto
4;06/01/2024;20,00;fecha rara
```

Se lee con `csv.DictReader` indicando `delimiter=';'`. Salen cinco filas de datos, no cuatro: el duplicado cuenta. Observa tres cosas.

Primero, las comillas dobles dentro de un campo entrecomillado se interpretan como una comilla literal: la nota de la fila 2 queda como `dice "hola"`. Segundo, el monto de la fila 3 es una cadena vacía, no un cero. Convertir la cadena vacía a cero sería inventar un dato. Tercero, la fila 4 usa otro formato de fecha, `06/01/2024`. Un lector ingenuo no puede saber si es el seis de enero o el uno de junio.

La conclusión práctica es que ningún lector acierta solo. Hace falta declarar el separador, la coma decimal, el formato de fecha y qué significa un campo vacío. Y hace falta una regla de validación que rechace o señale la fila 4.

### Ejemplo 2: unir, agrupar y abrir una ventana

Creamos dos tablas. Clientes: Ana (1), Beto (2), Carla (3). Pedidos: cinco filas, tres de Ana por 100, 50 y 70, y dos de Beto por 200 y 30. Carla no tiene pedidos.

Para contar pedidos y sumar montos por cliente usamos una unión externa por la izquierda desde clientes y agrupamos. El resultado comprobado es: Ana, 3 pedidos y 220; Beto, 2 pedidos y 230; Carla, 0 pedidos y 0. Si en lugar de la unión externa hubiéramos usado una unión interna, Carla no aparecería. Es el error clásico de perder filas en silencio. El valor cero de Carla se obtuvo reemplazando el vacío de la suma con `coalesce`.

Ahora la ventana. Queremos, para cada pedido, el acumulado del cliente hasta esa fecha y el monto del pedido anterior. Para Ana, ordenados por fecha, los acumulados son 100, 150 y 220, y el pedido anterior es vacío, 100 y 50. Para Beto, 200 y 230, con anterior vacío y 200. Cada fila se conserva; solo se añaden columnas. Fíjate en que la suma acumulada final de cada cliente coincide con el total de la agrupación: 220 y 230. Esa coincidencia es una pequeña prueba de consistencia.

Un último experimento: con las claves foráneas activadas, intentar insertar un pedido de un cliente 99 produce un error de restricción de clave foránea. La base de datos protege la relación sin que escribamos una sola comprobación.

### Ejemplo 3: pruebas de calidad sobre lecturas de sensores

Tenemos una tabla de siete filas de lecturas de dos sensores, A y B. Una fila está duplicada exacta (id 2), una tiene valor ausente (id 3) y otra tiene el valor menos novecientos noventa y nueve (id 4), que en este conjunto significa «sin dato».

Las consultas de calidad dan esto. El total de filas es 7. Las filas con valor son 6, porque una es nula. Los identificadores distintos son 6, así que hay exactamente un duplicado: el id 2 aparece dos veces. Los valores menores que menos cincuenta son 1: el centinela.

Veamos el efecto sobre la media. La media ingenua de la columna, ignorando solo los nulos, es aproximadamente menos 149,23. Es absurda para temperaturas. Si excluimos el centinela, la media pasa a 20,72 con cinco valores. Pero todavía arrastra el duplicado. Eliminando también la fila repetida, la media sobre cuatro valores válidos es 20,65. La diferencia entre 20,72 y 20,65 es pequeña, pero ilustra la idea: cada defecto mueve la cifra, unos de forma escandalosa y otros de forma discreta, y por eso hay que buscarlos todos.

Como práctica, escribe estas consultas como pruebas que devuelvan cero filas cuando todo está bien, y haz que tu tubería se detenga si alguna devuelve algo.

### Ejemplo 4: carga incremental con marca de agua

Una fuente tiene diez registros con identificadores del 1 al 10. La tabla de destino parte vacía y la marca de agua es el mayor identificador ya cargado, cero al principio.

En la primera ejecución la fuente solo expone hasta el seis. La marca es 0, se traen 6 filas y el destino queda con 6. En la segunda ejecución la fuente expone hasta el nueve. La marca es 6, se traen 3 filas (7, 8 y 9) y el destino queda con 9. En una tercera ejecución sobre el mismo estado, la marca es 9 y no hay nada nuevo: la lista de nuevos registros sale vacía. Esa última salida vacía es la prueba de idempotencia en el caso sencillo.

Ahora el límite. Supón que el registro 4 se corrige en la fuente después de la primera carga. La marca de agua ya está en 9 y nunca volverá a mirarlo. La carga incremental por identificador creciente no detecta modificaciones. Si importan, hay que usar una columna de fecha de modificación, o recargar periódicamente por lotes completos para reconciliar.

### Ejemplo 5: dos relojes para un precio

Guardamos una tabla con cuatro fechas por fila: inicio y fin de validez, e inicio y fin de registro. Un producto X tiene dos filas. La primera dice que el precio fue 100 desde el primero de enero de 2024 sin fecha de fin (usamos 9999-12-31 como «hasta nuevo aviso»), registrado el 2 de enero y cerrado el 10 de marzo. La segunda dice que el precio fue 90 desde el primero de enero, registrado el 10 de marzo y vigente hasta nuevo aviso.

Preguntamos por el precio válido el primero de febrero. Si preguntamos conociendo solo lo registrado hasta el primero de febrero, la consulta devuelve 100. Si preguntamos con el conocimiento del primero de abril, devuelve 90. Ambas respuestas son correctas; responden a preguntas diferentes.

La consecuencia práctica es poderosa: con este diseño puedes reconstruir exactamente el informe que enviaste en febrero y, a la vez, mostrar la cifra corregida. Sin el segundo reloj, la corrección habría borrado la prueba de lo que se sabía entonces.

### Ejemplo 6: una huella para detectar cambios silenciosos

Calculamos el resumen SHA-256 de dos contenidos de texto que difieren en un solo carácter: `a,b` seguido de `1,2`, y `a,b` seguido de `1,3`. Las primeras dieciséis cifras hexadecimales de cada huella son `492d5ea496056f1a` y `8baab0330389def9`. No se parecen en nada, aunque los datos difieren en un carácter.

Esa es la propiedad útil: cualquier cambio, por pequeño que sea, altera la huella por completo. Guardar la huella junto a cada versión de un archivo permite comprobar que, al volver a usarlo, es el mismo. Es la base de los manifiestos de versión y una forma barata de linaje.

### Ejemplo 7: cuánto se lee con y sin columnas

Una tabla tiene un millón de filas y diez columnas numéricas de ocho bytes cada una. En total son 80 millones de bytes, es decir, 80 megabytes sin compresión. Una consulta que solo necesita dos columnas debería leer 16 megabytes si el formato permite leer columnas sueltas, es decir, el veinte por ciento. En un formato por filas habría que recorrer los 80, porque los valores de cada fila están mezclados.

Es un cálculo de orden de magnitud, no una medida: los formatos reales añaden compresión, metadatos y bloques, y el tiempo depende de muchos factores. Pero ilustra por qué las clases de Formatos columnares y de DuckDB insisten tanto en consultar solo las columnas necesarias.

## Errores frecuentes y malentendidos

**«Si el archivo se abre, los datos están bien.»** Abrir un archivo solo prueba que el formato es legible. No prueba que los tipos sean los esperados, que no falten valores ni que las cifras tengan el significado que se supone. La validación existe porque abrir no es entender.

**Convertir vacíos en ceros.** Un campo vacío no es un cero. Cero es una medida; vacío es ausencia de medida. Mezclarlos baja las medias y esconde que faltaban datos. Mantén la ausencia como ausencia y decide con criterio qué hacer con ella.

**Olvidar los valores centinela.** Muchos sistemas antiguos codifican «sin dato» con números como menos novecientos noventa y nueve o con fechas ficticias. Si no los reconoces, entran en las estadísticas como si fueran reales. Revisa siempre los mínimos y máximos de cada columna.

**Corregir a mano en la hoja de cálculo.** Una corrección manual no deja rastro ni se puede repetir. Cuando llegue el archivo del mes siguiente habrá que volver a hacerlo, y nadie recordará exactamente cómo. Toda corrección debe vivir en un script.

**Sobrescribir el archivo original.** Si modificas la copia recibida, pierdes la prueba de lo que llegó. Guarda siempre la copia fiel y trabaja sobre derivados.

**Unir tablas sin mirar el número de filas.** Una unión sobre una clave que no es única multiplica filas. Los totales se inflan sin ningún mensaje de error. Compara siempre el número de filas antes y después, y comprueba la unicidad de las claves.

**Perder filas con una unión interna.** Es el otro lado del error anterior. Si quieres conservar todos los elementos de una tabla, usa la unión externa desde esa tabla y revisa los vacíos que aparecen.

**Creer que normalizar siempre es mejor.** Una base muy normalizada protege contra incoherencias, pero obliga a muchas uniones. En análisis, a veces se prefiere una tabla ancha, repetida a propósito, siempre que se genere desde las tablas normalizadas y no se edite a mano.

**Usar números decimales binarios para dinero.** Algunas sumas con decimales binarios producen diferencias diminutas, como las que ya viste en B01. Para importes se usan enteros de la unidad mínima o tipos decimales exactos.

**Confundir cuándo ocurrió con cuándo se supo.** Es el error bitemporal. Si una corrección retroactiva borra el valor anterior, nunca podrás reproducir lo que se informó en su momento.

**Ejecutar cargas sin pensar en el reintento.** Una carga que se interrumpe y se repite sin cuidado duplica datos. Diseña cada paso para que repetirlo sea inocuo.

**Particionar de más.** Dividir en demasiadas carpetas pequeñas es tan malo como no dividir. Elige la granularidad según cómo se consulta.

**Tratar un cuaderno de Colab como si fuera reproducible.** Un cuaderno depende del orden en que se ejecutaron las celdas y de lo que ya estaba cargado en memoria. Para que sea reproducible hay que poder ejecutarlo de arriba abajo en un entorno limpio y obtener lo mismo.

**Pensar que la licencia sigue a la facilidad técnica.** Poder descargar un archivo no da derecho a redistribuirlo. Lee la licencia en la fuente, y si no hay, trata el conjunto como de uso restringido hasta aclararlo.

## Glosario bilingüe

- **Dato / data**: registro de un hecho o una medida, antes de interpretarlo.
- **CSV / comma-separated values**: formato de texto donde cada línea es una fila y los valores se separan con un carácter.
- **Parquet / Parquet**: formato abierto, binario y columnar, con tipos y compresión incluidos.
- **Formato columnar / columnar format**: forma de guardar los valores de cada columna juntos.
- **SQL / structured query language**: lenguaje declarativo para consultar y modificar tablas.
- **DuckDB / DuckDB**: motor analítico embebido que consulta archivos sin servidor.
- **SQLite / SQLite**: motor de bases de datos embebido, orientado a muchas operaciones pequeñas.
- **ETL / extract, transform, load**: extraer, transformar y cargar.
- **Zona cruda / raw zone**: lugar donde se guarda la copia fiel de lo recibido.
- **Zona curada / curated zone**: lugar donde viven los datos limpios, tipados y validados.
- **Esquema / schema**: descripción de las columnas, tipos y restricciones de una tabla.
- **Tipo de dato / data type**: naturaleza de un valor: entero, texto, fecha y otros.
- **Normalización / normalization**: dividir tablas para que cada hecho se guarde una vez.
- **Clave primaria / primary key**: columna que identifica de forma única cada fila.
- **Clave foránea / foreign key**: columna que apunta a la clave primaria de otra tabla.
- **Integridad referencial / referential integrity**: regla que exige que toda clave foránea apunte a una fila existente.
- **Función de ventana / window function**: cálculo por fila sobre un conjunto de filas relacionadas, sin colapsarlas.
- **Ingesta por lotes / batch ingestion**: carga de bloques completos a intervalos.
- **Ingesta incremental / incremental ingestion**: carga solo de lo nuevo desde una marca de agua.
- **Marca de agua / watermark**: valor que recuerda hasta dónde se cargó.
- **Idempotencia / idempotence**: propiedad de un proceso cuya repetición no cambia el resultado.
- **Partición / partition**: división física de un conjunto según el valor de una columna.
- **Contrato de datos / data contract**: acuerdo explícito entre productor y consumidor sobre estructura y calidad.
- **Prueba de calidad / data quality test**: comprobación ejecutable sobre los datos.
- **Valor centinela / sentinel value**: valor especial que codifica «sin dato».
- **Duplicado / duplicate**: registro que aparece más de una vez.
- **Linaje / lineage**: registro del origen y de las transformaciones de un dato.
- **Metadatos / metadata**: datos sobre los datos.
- **Catálogo de datos / data catalog**: inventario descriptivo de los conjuntos disponibles.
- **Versionado / versioning**: asignar identidad verificable a cada estado de los datos.
- **Huella criptográfica / hash**: resumen de longitud fija que cambia si cambia el contenido.
- **Manifiesto / manifest**: lista de archivos de una versión con sus huellas.
- **Tiempo de validez / valid time**: cuándo fue cierto un hecho en el mundo.
- **Tiempo de registro / transaction time**: cuándo lo supo el sistema.
- **Bitemporal / bitemporal**: que guarda tanto el tiempo de validez como el de registro.
- **Minimización / data minimization**: conservar solo los datos imprescindibles para el propósito.
- **Reproducibilidad / reproducibility**: capacidad de repetir un resultado desde sus entradas.

## Al terminar podrás

- Leer un CSV declarando separador, codificación, formato decimal y significado de los vacíos, y detectar sus trampas más comunes.
- Explicar cuándo conviene un formato por columnas como Parquet y cuándo uno por filas.
- Escribir consultas SQL con uniones, agrupaciones y funciones de ventana, y evitar perder o multiplicar filas por error.
- Elegir entre DuckDB y SQLite según el patrón de uso y consultar archivos sin cargarlos enteros.
- Diseñar un proceso ETL repetible, con zona cruda y zona curada, que se pueda reintentar sin duplicar datos.
- Escribir pruebas de calidad que detecten duplicados, nulos, valores centinela y violaciones de claves, y detener la carga cuando fallen.
- Registrar el linaje y los metadatos de un conjunto y mantener un catálogo sencillo con responsable y licencia.
- Versionar datos con huellas y manifiestos, y distinguir los dos relojes de un modelo bitemporal.
- Aplicar contratos de datos entre quien produce y quien consume.
- Decidir con criterio qué hacer con datos faltantes y duplicados, y dejar escrita la decisión.
- Evaluar de forma básica licencia y minimización antes de incorporar un conjunto de datos.
- Preparar un análisis que otra persona pueda reproducir, en local o en Colab, con las mismas cifras.

## El hilo entre las clases

El bloque se puede leer como la historia de un archivo que aprende a ser confiable. Empieza siendo un CSV frágil, que no dice nada de sí mismo. Con los tipos y el esquema gana estructura. Con Parquet y los formatos columnares gana eficiencia. Con SQL y DuckDB gana voz: se le pueden hacer preguntas.

Luego deja de ser un archivo aislado y pasa a ser parte de un proceso. ETL lo pone en una cadena repetible, y la ingesta por lotes e incremental define cómo entran los datos nuevos. La normalización y las claves organizan el interior, y las ventanas permiten analizarlo con riqueza.

Después viene la confianza. La validación y las pruebas de calidad comprueban lo que se promete, el contrato dice quién lo promete, y los faltantes y duplicados enseñan a tratar lo que sale mal. El linaje, los metadatos y el catálogo cuentan la historia del dato, y el versionado la fija.

La última capa es el tiempo. Los datos históricos conservan el pasado, la bitemporalidad distingue qué ocurrió de qué se supo, y la reproducción local y en Colab cierra el círculo: todo lo anterior existe para que otra persona pueda volver a ejecutar el camino y llegar a la misma cifra. Las licencias y la minimización recuerdan que, además de poder, hay que tener derecho.

Si lo miras con calma, cada clase responde a una de las cuatro palabras de la justificación del bloque. CSV, tipos, validación y pruebas atienden la calidad. Históricos, bitemporal y versionado atienden la temporalidad. Linaje, metadatos y catálogo atienden la trazabilidad. Y ETL, ingestas, DuckDB, SQLite y Colab atienden la reproducción.

## Debates abiertos y límites

**¿Cuánta estructura imponer al principio?** Hay quien defiende esquemas estrictos desde la entrada, porque cazan errores pronto. Otros prefieren guardar primero todo tal cual y decidir después, porque la estructura puede perder información. Ninguna postura gana siempre: depende de cuánto se conozca la fuente y de lo costoso que sea un error.

**ETL o ELT.** Transformar antes de cargar da destinos más limpios. Cargar primero y transformar dentro del motor aprovecha su potencia y conserva el detalle. La discusión es de ingeniería, no de principios, y cambia con las herramientas disponibles.

**Normalizar o desnormalizar.** Normalizar protege la coherencia; desnormalizar acelera y simplifica el análisis. La práctica sensata suele combinar ambos: tablas normalizadas como fuente de verdad y tablas anchas generadas para consultar.

**Qué tanta calidad es suficiente.** Perseguir datos perfectos es imposible y caro. La pregunta útil es qué errores importan para la decisión que se va a tomar. Un error que no cambia ninguna conclusión puede tolerarse, pero solo si se sabe que existe.

**El límite de la reproducibilidad.** Reproducir cifras no garantiza que sean verdaderas. Un proceso perfectamente repetible puede repetir un error. La reproducibilidad es condición necesaria de la confianza, no suficiente.

**Los límites de este bloque.** Aquí se trabaja con datos pequeños y sintéticos, en una sola máquina. Los problemas de datos masivos distribuidos, de latencia en tiempo real o de gobierno de datos en grandes organizaciones quedan fuera. Tampoco se ofrece asesoría jurídica: lo que diga una licencia o una norma de protección de datos depende de la jurisdicción, de la fecha y del texto vigente, y debe verificarse con la fuente primaria.

**Herramientas que cambian.** DuckDB, Parquet y otras piezas evolucionan con rapidez. Lo duradero son las ideas de fondo: esquema, validación, linaje, versión y tiempo. Por eso el bloque insiste en ellas y trata las herramientas como ejemplos.

## Cómo estudiar el bloque

Estudia con un proyecto pequeño que crezca contigo. Elige un conjunto de datos sintético o público y autorizado, con unas pocas columnas, y aplícale cada clase a medida que avanzas. Al llegar a CSV, léelo con cuidado. En SQL, hazle preguntas. En ETL, conviértelo en un script. En validación, escribe las primeras pruebas. Al final tendrás una tubería completa construida por ti.

Sigue la secuencia propuesta, porque cada clase asume la anterior. Dedica más tiempo a las primeras diez, que fijan el vocabulario y las herramientas, y vuelve a ellas cuando las segundas lo pidan.

Practica con errores a propósito. Estropea un CSV, duplica una fila, mete un valor centinela y comprueba que tus pruebas lo detectan. Una prueba que nunca ha fallado no se sabe si funciona.

Escribe en un cuaderno de preguntas. Tras cada clase anota qué parte no queda clara. Muchas dudas se resuelven al leer la clase siguiente, y otras señalan un hueco real que merece repaso.

Verifica siempre con números. Cuando una consulta dé un resultado, calcúlalo de otra forma, por ejemplo con un programa corto, y compara. Esa doble comprobación es el hábito central del programa.

Haz la [autoevaluación](AUTOEVALUACION.md) al terminar cada fase, no solo al final, y responde antes de leer las respuestas. Si fallas una pregunta, vuelve a la sección correspondiente de esta guía y busca por qué.

Por último, cuida el tiempo. No hace falta correr: es mejor entender poco y bien que mucho y a medias. Un ritmo de dos o tres sesiones por semana, con una clase por sesión, es razonable para este bloque.

## Para dar el bloque por cerrado

Puedes considerar cerrado el bloque cuando cumplas, sin ayuda, lo siguiente.

Lees un CSV con trampas y declaras separador, formato decimal y tratamiento de vacíos, explicando por qué elegiste cada cosa. Escribes una consulta SQL con unión externa, agrupación y una función de ventana, y compruebas que los totales coinciden por dos caminos.

Construyes un proceso ETL que separa zona cruda y curada, y demuestras que ejecutarlo dos veces no duplica datos. Escribes al menos cinco pruebas de calidad, entre ellas de unicidad, nulos, rango y claves foráneas, y haces que la carga se detenga si una falla.

Registras el linaje de un resultado, con huella de la entrada, versión del programa y fecha, y mantienes una ficha de catálogo con responsable y licencia. Explicas con un ejemplo propio la diferencia entre tiempo de validez y tiempo de registro.

Entregas un paquete que otra persona puede ejecutar en un entorno limpio, local o en Colab, y que reproduce tus cifras. Y respondes con acierto la autoevaluación del bloque, justificando cada respuesta con tus palabras.

Un recordatorio de honestidad: el cierre de este bloque es un criterio de estudio, no una certificación. Mientras las clases sigan siendo fichas por desarrollar, y sin revisión humana independiente, este criterio es una guía y no una acreditación.

## Referencias

- Kleppmann, M., *Designing Data-Intensive Applications*, O'Reilly: libro de referencia sobre almacenamiento, formatos, procesamiento por lotes y consistencia. Consulta en línea no verificada de la edición.
- Documentación oficial del módulo `sqlite3` de Python y de SQLite: sintaxis de SQL, restricciones de clave foránea y funciones de ventana. Consulta en línea no verificada de la versión usada.
- Documentación oficial de DuckDB y del formato Apache Parquet: lectura de CSV y Parquet, tipos y organización columnar. Consulta en línea no verificada de la versión vigente.
- Documentación oficial de Python sobre los módulos `csv` y `hashlib`: lectura de CSV con comillas y funciones de huella. Consulta en línea no verificada.
- Date, C. J., *An Introduction to Database Systems*: texto clásico sobre el modelo relacional, claves y normalización. Consulta en línea no verificada de la edición.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B71 Arquitectura de software](../B71/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B73 Sistemas transaccionales →](../B73/README.md)**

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
