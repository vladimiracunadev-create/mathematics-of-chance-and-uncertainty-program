<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 49 — Casinos digitales

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1126 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1126-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B48 Máquinas y juegos electrónicos](../B48/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B50 Economía de casinos →](../B50/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 49 — Casinos digitales](../../assets/diagramas/bloques/B49.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia cómo se construye, se vigila y se comprueba un sistema digital de juegos de azar. Lo hace desde la ingeniería, no desde el negocio. Aquí no hay operadores reales, ni dinero real, ni conexión con bancos. Todo lo que verás se aplica a un laboratorio con datos ficticios, pensado para aprender. Este programa de estudio no es una plataforma de apuestas, y este bloque tampoco da consejos para apostar.

La pregunta central es sencilla de decir y difícil de resolver. Si alguien nos enseña un juego en pantalla, ¿cómo podemos saber que el sistema que hay detrás hace lo que dice que hace? Un juego digital es software. Y el software cambia, se rompe, se copia, se ataca y se configura mal. Por eso un casino digital serio no se apoya en la confianza. Se apoya en controles que otra persona puede revisar.

Piensa en un banco, un hospital o una aerolínea. Todos son sistemas donde un fallo pequeño tiene consecuencias grandes, y todos tienen registros, auditorías y procedimientos de incidentes. Un sistema de juego digital comparte esa familia de problemas. Tiene identidades de personas, sesiones que empiezan y terminan, movimientos de saldo, resultados aleatorios y reglas que dependen del lugar donde se juega. Cada una de esas piezas puede fallar de una forma propia, y el bloque las recorre una por una.

El temario tiene veintiséis clases. Empiezan por los conceptos básicos: licencias, identidad, geolocalización, transacciones, sesiones, registro de eventos, criptografía, versionado de juegos, controles de acceso y auditoría. Después profundizan en asuntos más finos: verificación de identidad, separación de servicios, libros contables y conciliación, idempotencia, integridad de resultados, cambios de configuración, proveedores, privacidad, pruebas de carga, incidentes, autoexclusión, accesibilidad, certificación y resiliencia.

Hay una idea que atraviesa todo. Lo importante no es que el sistema «parezca» honesto, sino que pueda demostrarlo con pruebas que se conservan, que no se pueden alterar sin dejar rastro y que un tercero puede verificar. En el programa esto se resume en una frase de la justificación del bloque: arquitectura digital con seguridad y controles verificables, sin conexión a operadores comerciales.

Una advertencia de honestidad sobre el estado del trabajo. El temario de las veintiséis clases está revisado, pero todas ellas son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio que explica el contenido previsto. No debe leerse como una clase terminada ni revisada por una persona independiente.

Otra advertencia, esta vez sobre los datos. Este bloque toca temas jurídicos, regulatorios y de industria. No afirmaremos leyes concretas, fechas, requisitos numéricos ni nombres de organismos como si fueran universales. Lo que sí haremos es enseñar los métodos: cómo se lee una norma, cómo se separa un hecho de una interpretación, qué preguntas conviene hacer a un documento y cómo se comprueba que algo sigue vigente. Cuando un dato concreto importe, la guía te dirá que debes verificarlo con la fuente primaria y con su fecha de vigencia.

## Por qué está en ese lugar de la ruta

B49 tiene tres prerrequisitos de bloque: [B48](../B48/README.md), [B71](../B71/README.md) y [B91](../B91/README.md). Cada uno aporta una pieza distinta, y entre los tres forman la base de lo que se estudia aquí.

De [B48](../B48/README.md), «Máquinas y juegos electrónicos», llega la comprensión de cómo funciona un juego automático: un generador de resultados, una tabla de pagos, un porcentaje de retorno al jugador y una máquina que ejecuta todo eso de forma repetible. En B49 esa máquina deja de ser un aparato cerrado y pasa a ser un conjunto de servicios conectados por red.

De [B71](../B71/README.md), «Arquitectura de software», llegan las ideas de módulos, interfaces, separación de responsabilidades, dependencias y fallos parciales. Sin ese vocabulario es difícil entender por qué conviene que el servicio de identidad no sea el mismo que el del libro contable, o por qué una operación debe poder repetirse sin efectos dobles.

De [B91](../B91/README.md), «Seguridad informática», llegan las nociones de amenaza, autenticación, autorización, cifrado, huellas y principio de mínimo privilegio. B49 las aplica a un caso concreto donde hay un incentivo evidente para el fraude y, a la vez, personas vulnerables a las que proteger.

Ese lugar de la ruta tiene sentido por una razón pedagógica. Es un bloque de integración. No introduce muchas matemáticas nuevas, sino que junta conocimientos de tres áreas y los pone a trabajar sobre un problema que exige las tres a la vez. Estudiarlo antes de tener esos prerrequisitos obliga a aprender tres cosas a la vez, y eso suele salir mal.

Hay también una razón de método. Después de varios bloques sobre probabilidad, aleatoriedad y juegos, conviene preguntarse cómo se garantiza en la práctica que un resultado aleatorio es el que se registró, que no se cambió después y que se pagó correctamente. La probabilidad dice cómo debería comportarse el juego. La ingeniería dice cómo se prueba que se comportó así. B49 es el puente entre ambas orillas.

Por último, el bloque cierra una idea ética del programa. Un sistema que maneja riesgo para las personas tiene que ser verificable y también protector. Por eso la autoexclusión, la accesibilidad y la privacidad no son anexos al final. Son parte del diseño desde el principio.

## Antes de empezar

No necesitas saber programar a nivel profesional, pero sí conviene que te resulten familiares algunas ideas. Ten claro qué es un servidor y un cliente, qué es una base de datos, qué significa que algo sea «cifrado» y qué es una contraseña frente a una clave. Si alguna de estas ideas te suena borrosa, repasa los bloques prerrequisito antes de seguir.

Dos hábitos te servirán. El primero es leer cada mecanismo preguntándote «¿cómo lo atacaría alguien con malas intenciones y cómo lo detectaría yo?». No para atacar nada, sino porque un control solo se entiende cuando se ve qué intenta impedir. El segundo es distinguir siempre entre tres cosas que se confunden con facilidad: lo que el sistema promete, lo que el sistema hace y lo que se puede comprobar desde fuera.

También conviene una actitud sobre las normas. Una licencia, un reglamento o una norma técnica son textos que se leen con método. Se identifica quién lo emite, a quién obliga, desde qué fecha, qué verbos usa («debe», «puede», «se recomienda») y qué prueba exige. Una cifra o una obligación recordada de memoria o encontrada en un foro no sirve como referencia. Se vuelve al texto vigente.

En este bloque, el código de ejemplo es corto y se usa solo como cuaderno de comprobación. Emplea cuatro herramientas de la biblioteca estándar de Python: la función de huella SHA-256 del módulo `hashlib`, las fracciones exactas del módulo `fractions`, diccionarios para llevar claves y un par de cuentas sencillas. Todo lo que ejecutes trabaja con datos inventados. No hay credenciales, no hay nombres de personas y no hay conexiones a ningún servicio.

Una nota sobre el vocabulario. Cuando decimos «casino digital» nos referimos a un sistema informático que ofrece juegos de azar a través de una red. No damos por supuesto que exista, que sea legal en un lugar concreto ni que sea recomendable. Hablamos de él como objeto de estudio de ingeniería y de gobernanza, igual que se estudia un sistema de pagos o una red eléctrica.

Por último, una nota sobre el ánimo. Este bloque tiene muchas siglas y muchos conceptos nuevos juntos. No hace falta memorizarlos. Lo útil es entender la lógica que los une, y esa lógica es siempre la misma: dejar huella fiable, separar poderes, limitar lo que cada parte puede hacer y comprobar desde fuera. Si captas ese hilo, las siglas se ordenan solas.

## Mapa del bloque

El bloque tiene veintiséis clases repartidas en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que presentan las piezas básicas del sistema: licencias, identidad, geolocalización, transacciones, sesiones, registro de eventos, criptografía, versionado de juegos, controles de acceso y auditoría. La segunda, llamada profundización y transferencia, reúne dieciséis clases que toman cada pieza y la llevan más lejos, o que añaden asuntos transversales como proveedores, privacidad, pruebas de carga, incidentes, autoexclusión, accesibilidad, certificación y resiliencia.

El siguiente diagrama muestra cómo se apoyan unas ideas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  LIC[Licencias] --> JUR[Controles de jurisdicción]
  GEO[Geolocalización] --> JUR
  ID[Identidad] --> REG[Registro y verificación]
  REG --> AUTOEX[Autoexclusión]
  ID --> SES[Sesiones]
  SES --> GSES[Gestión de sesiones]
  TRX[Transacciones] --> IDEM[Idempotencia]
  TRX --> LED[Ledger y conciliación]
  LOG[Registro de eventos] --> LED
  LOG --> AUD[Auditoría]
  CRI[Criptografía] --> LOG
  CRI --> INT[Integridad de resultados]
  VER[Versionado de juegos] --> INT
  VER --> CFG[Auditoría de configuración]
  ACC[Controles de acceso] --> DOM[Separación de dominios]
  DOM --> PROV[Seguridad de proveedores]
  AUD --> CERT[Certificación previa y posterior]
  INT --> CERT
  LED --> INC[Gestión de incidentes]
  DOM --> RES[Resiliencia de red]
  RES --> CARGA[Pruebas de carga]
  ID --> PRIV[Privacidad y retención]
```

La primera figura muestra la plataforma como un conjunto de servicios separados. Arriba está el cliente, que es lo único que ve la persona. Debajo hay una puerta de entrada que aplica controles de acceso y de jurisdicción. Más abajo aparecen los servicios con una responsabilidad cada uno: identidad, sesiones, billetera ficticia con libro mayor, juego y proveedores externos. Al final hay un registro de eventos que solo admite añadir, y una auditoría que lo lee sin poder modificarlo.

![Dominios y servicios de una plataforma de juego digital de laboratorio](../../assets/diagrams/B49/01-dominios-y-servicios.svg)

Fíjate en las flechas discontinuas de la parte baja. Significan que los servicios escriben en el registro y que la auditoría lee de él, pero que nadie en el camino puede editar lo ya escrito. Esa asimetría es una de las ideas más importantes del bloque. Cada vez que veas una clase sobre un servicio concreto, pregúntate qué deja anotado en ese registro y quién podría leerlo después.

La segunda figura baja a un detalle técnico que explica por qué un registro puede ser a prueba de manipulaciones. Cada evento guarda la huella del evento anterior, de modo que los eventos forman una cadena. Si alguien cambia un dato del segundo evento, su huella cambia, y con ella cambian las de todos los eventos siguientes. La fila superior es el registro íntegro. La fila inferior muestra el registro manipulado, con los eventos alterados en rojo.

![Cadena de registro con huellas y detección de manipulación](../../assets/diagrams/B49/02-cadena-de-registro.svg)

Los valores que ves en la figura no son decorativos: se calcularon con la función SHA-256 de Python sobre cuatro eventos ficticios, y los volveremos a calcular en un ejemplo guiado. El detalle práctico es que la huella final de la cadena íntegra y la de la manipulada son distintas. Basta guardar la huella final en un sitio aparte para detectar que algo cambió en cualquier punto anterior.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B49-C01 — Licencias](B49-C01.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C02 — Identidad](B49-C02.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C03 — Geolocalización](B49-C03.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C04 — Transacciones](B49-C04.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C05 — Sesiones](B49-C05.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C06 — Registro de eventos](B49-C06.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C07 — Criptografía](B49-C07.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C08 — Versionado de juegos](B49-C08.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C09 — Controles de acceso](B49-C09.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C10 — Auditoría](B49-C10.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C11 — Flujos de registro y verificación de identidad](B49-C11.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C12 — Separación de dominios y servicios](B49-C12.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C13 — Gestión de sesiones](B49-C13.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C14 — Controles de jurisdicción](B49-C14.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C15 — Ledger de pruebas y conciliación](B49-C15.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C16 — Idempotencia de transacciones](B49-C16.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C17 — Integridad de resultados y versiones](B49-C17.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C18 — Auditoría de cambios de configuración](B49-C18.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C19 — Seguridad de proveedores](B49-C19.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C20 — Privacidad y retención de datos](B49-C20.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C21 — Pruebas de carga](B49-C21.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C22 — Gestión de incidentes](B49-C22.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C23 — Autoexclusión y protección efectiva](B49-C23.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C24 — Requisitos de accesibilidad](B49-C24.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C25 — Certificación previa y posterior](B49-C25.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
| [B49-C26 — Resiliencia frente a fallos de red](B49-C26.md) | 📝 ficha (por desarrollar) | B48, B71, B91 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Todas las clases de este bloque son fichas por desarrollar: el temario está revisado, pero la redacción completa de cada una está pendiente. Lo que sigue explica la pregunta que responde cada clase, su idea central, un ejemplo breve, lo que suele costar y cómo se conecta con las demás. Se trata de un resumen de lo que se estudiará, no de una clase ya escrita.

### B49-C01 — Licencias

La pregunta es qué significa que un servicio de juego «tenga licencia» y qué se puede comprobar de eso. La idea central es que una licencia es un permiso condicionado: una autoridad concreta autoriza a una entidad concreta a hacer ciertas actividades en cierto territorio, durante cierto tiempo y bajo ciertas obligaciones. Cada palabra de esa frase es una pregunta de lectura.

Un ejemplo de método: ante un documento de licencia ficticio, se anotan quién emite, quién recibe, qué actividades cubre, qué territorios, qué fecha de inicio y de fin, y qué condiciones impone. Si falta una de esas piezas, la licencia no responde a la pregunta que parecía responder.

Lo que suele costar es abandonar la idea de que «licenciado» es un sello universal de calidad. No lo es: depende de la jurisdicción y del texto vigente. Esta clase conecta con Controles de jurisdicción (C14), con Certificación previa y posterior (C25) y con Auditoría (C10).

### B49-C02 — Identidad

Esta clase responde a una duda básica: ¿quién está al otro lado de la pantalla? En un sistema digital no vemos a nadie, solo recibimos datos. La identidad es la relación entre una persona real y una cuenta en el sistema, y se construye con pruebas.

La idea central distingue tres cosas que se mezclan. Identificar es afirmar quién eres. Autenticar es demostrarlo, por ejemplo con algo que sabes, algo que tienes o algo que eres. Autorizar es decidir qué puedes hacer una vez demostrado. Un ejemplo breve: tener una contraseña correcta autentica, pero no autoriza a ver el libro contable de otra cuenta.

Cuesta aceptar que ninguna prueba es perfecta, y que cada una tiene un coste y una tasa de fallos. La clase se conecta con Flujos de registro y verificación (C11), Controles de acceso (C09), Autoexclusión (C23) y Privacidad y retención (C20).

### B49-C03 — Geolocalización

La pregunta es cómo sabe un sistema desde dónde se conecta una persona y por qué eso importa. Importa porque muchas reglas dependen del lugar: lo que se permite en un territorio puede estar prohibido en otro. La idea central es que la ubicación digital es una estimación, no un hecho.

Un ejemplo breve: la dirección de red de un cliente sugiere una región, pero puede estar tras una red privada virtual o un intermediario. Otras señales, como la zona horaria del dispositivo o los datos de la red móvil, añaden evidencia pero también se pueden falsear. Por eso se habla de combinar señales y de medir confianza, no de certeza.

Lo más difícil es aceptar un resultado probabilístico donde uno querría un sí o un no. La clase se enlaza con Licencias (C01), Controles de jurisdicción (C14) y Privacidad y retención (C20), porque ubicar a alguien también es tratar un dato personal.

### B49-C04 — Transacciones

Aquí se estudia cómo se mueve el saldo ficticio de forma fiable. Una transacción es un conjunto de cambios que deben ocurrir completos o no ocurrir. La idea central procede de las bases de datos: atomicidad, consistencia, aislamiento y durabilidad. En palabras simples, o se hace todo, o no se hace nada, y lo hecho queda guardado aunque se caiga el sistema.

Un ejemplo breve: apostar una cantidad ficticia implica restar saldo, registrar el giro y, si hay premio, sumarlo. Si el sistema se cae entre el primer y el último paso, el saldo quedaría mal. Una transacción evita ese estado intermedio.

Lo que más cuesta es imaginar los fallos a medias, porque en pruebas simples casi nunca ocurren. La clase prepara el terreno de Idempotencia (C16), Ledger y conciliación (C15) y Resiliencia frente a fallos de red (C26).

### B49-C05 — Sesiones

La pregunta es cómo recuerda el sistema que eres tú entre un clic y el siguiente. Una sesión es un periodo de actividad ligado a una identidad, con un comienzo, un final y un identificador que viaja con cada petición. La idea central es que ese identificador funciona como una llave temporal: quien lo posee actúa como si fuera la persona.

Un ejemplo breve: tras iniciar sesión, el servidor entrega una ficha larga y aleatoria. Si alguien la roba, puede hacerse pasar por el titular hasta que caduque. Por eso las sesiones caducan, se cierran en servidor y se renuevan.

Lo difícil es el equilibrio entre comodidad y seguridad: una sesión larguísima es cómoda y peligrosa. La clase se enlaza con Gestión de sesiones (C13), Identidad (C02) y Autoexclusión (C23), porque un límite de tiempo también protege a quien juega.

### B49-C06 — Registro de eventos

Esta clase responde a qué hay que anotar para poder reconstruir lo ocurrido. Un registro de eventos es una lista ordenada de hechos con fecha, actor, acción y resultado. La idea central es que un registro útil se escribe en el momento, solo se amplía y se puede revisar más tarde sin depender de la memoria de nadie.

Un ejemplo breve: «sesión abierta», «depósito ficticio de 50», «giro con la versión 1.2», «sesión cerrada». Con esas cuatro líneas ya se puede reconstruir una jornada y detectar si falta alguna pieza. Sin ellas, cualquier disputa se resuelve por palabra contra palabra.

Cuesta decidir qué anotar: demasiado poco impide investigar y demasiado choca con la privacidad. La clase conecta con Criptografía (C07), con Auditoría (C10), con Ledger y conciliación (C15) y con Privacidad y retención (C20).

### B49-C07 — Criptografía

La pregunta es qué herramientas matemáticas permiten proteger datos y detectar alteraciones. La criptografía ofrece, entre otras, cifrado para ocultar contenido, huellas para detectar cambios y firmas para atribuir autoría. La idea central es separar con cuidado lo que cada herramienta consigue: ocultar no es lo mismo que garantizar que no se alteró.

Un ejemplo breve: una huella SHA-256 transforma cualquier texto en una cadena de longitud fija, de modo que un cambio mínimo en el texto produce una huella totalmente distinta. No sirve para esconder el texto, sino para comprobar que sigue igual.

Lo más difícil es resistir la tentación de inventar mecanismos propios. La regla de oro es usar piezas estándar bien revisadas. La clase se apoya en B91 y alimenta Registro de eventos (C06), Integridad de resultados (C17) y Seguridad de proveedores (C19).

### B49-C08 — Versionado de juegos

La pregunta es cómo se sabe exactamente qué versión de un juego produjo un resultado. Un juego digital se compone de código, tablas de pagos y parámetros. La idea central es que cada combinación publicada debe tener un identificador y una huella, de forma que se pueda demostrar qué estaba en marcha en cada momento.

Un ejemplo breve: si un juego pasa de la versión 1.1 a la 1.2 y la tabla de pagos cambia, cada resultado registrado debe indicar con cuál se calculó. Si no, es imposible auditar un pago pasado.

Cuesta mantener la disciplina de no tocar nada «rápido» en producción. La clase conecta con Integridad de resultados y versiones (C17), Auditoría de cambios de configuración (C18) y Certificación previa y posterior (C25).

### B49-C09 — Controles de acceso

Esta clase estudia quién puede hacer qué dentro del sistema, incluido el personal interno. La idea central es el mínimo privilegio: cada persona o servicio recibe solo los permisos que necesita para su trabajo, y ninguno más. Un modelo habitual asigna permisos a funciones y funciones a personas.

Un ejemplo breve: quien atiende consultas de clientes puede ver un resumen de una cuenta, pero no modificar el saldo. Quien despliega código no puede aprobar su propio cambio. Esa separación obliga a que un fraude necesite la colaboración de varias personas.

Lo que más cuesta es mantener los permisos limpios con el tiempo, porque tienden a acumularse. La clase conecta con Identidad (C02), con Separación de dominios (C12) y con Auditoría de cambios de configuración (C18).

### B49-C10 — Auditoría

La pregunta es cómo comprueba un tercero, con independencia, que el sistema cumple lo que declara. Auditar es contrastar evidencia con un criterio. La idea central es que una auditoría no confía en el relato del auditado, sino en pruebas que puede examinar: registros, configuraciones, muestras y reproducciones.

Un ejemplo breve: el auditor toma una muestra de cien giros registrados, recalcula cada pago con la tabla de la versión indicada y compara con lo abonado. Si todo coincide, hay evidencia a favor. Si hay discrepancias, empieza la investigación.

Cuesta aceptar que una auditoría solo cubre lo que se mira, y que su conclusión tiene alcance y fecha. La clase conecta con Registro de eventos (C06), con Ledger y conciliación (C15) y con Certificación previa y posterior (C25).

### B49-C11 — Flujos de registro y verificación de identidad

Aquí se baja al detalle de cómo alguien se da de alta y cómo se comprueba que es quien dice ser. El flujo tiene pasos: recopilar datos, verificar documentos, comprobar listas de exclusión y activar la cuenta. La idea central es que cada paso añade seguridad y fricción, y hay que equilibrarlos.

Un ejemplo breve: pedir demasiados datos disuade a personas legítimas y acumula información sensible que luego hay que proteger. Pedir demasiado pocos facilita fraudes y cuentas duplicadas. Un buen diseño pide lo mínimo necesario y lo guarda el tiempo mínimo.

Lo difícil es tratar los casos límite sin discriminar. Se conecta con Identidad (C02), Autoexclusión (C23) y Privacidad y retención (C20).

### B49-C12 — Separación de dominios y servicios

La pregunta es por qué conviene dividir el sistema en partes con responsabilidades distintas. La idea central es limitar el daño: si un servicio falla o es comprometido, los demás siguen protegidos. Es el mismo principio que los compartimentos estancos de un barco.

Un ejemplo breve: el servicio que genera resultados no necesita saber el nombre de nadie, y el que guarda datos personales no necesita conocer la lógica del juego. Cada uno solo ve lo que le toca, y se comunican por interfaces estrechas y vigiladas.

Cuesta porque dividir añade complejidad y puntos de comunicación que también pueden fallar. La clase se apoya en B71 y se conecta con Controles de acceso (C09), Seguridad de proveedores (C19) y Resiliencia (C26).

### B49-C13 — Gestión de sesiones

Es la continuación práctica de la clase de Sesiones. Se estudia cómo se emite, se renueva, se revoca y se invalida un identificador de sesión. La idea central es que el servidor, y no el cliente, debe tener la última palabra sobre si una sesión sigue viva.

Un ejemplo breve: si una persona cierra sesión en un dispositivo, el servidor debe invalidar la ficha, no limitarse a borrarla del navegador. Si se detecta un uso extraño, como dos ubicaciones muy distantes en pocos minutos, el sistema puede exigir autenticar de nuevo.

Lo difícil es manejar casos de varios dispositivos y de redes inestables sin expulsar a quien no corresponde. Se conecta con Sesiones (C05), Identidad (C02) y Resiliencia (C26).

### B49-C14 — Controles de jurisdicción

Esta clase responde a cómo se aplica en el sistema una regla que depende del territorio. La idea central es traducir un texto normativo en una decisión técnica verificable: dada una señal de ubicación y una regla vigente, el sistema permite, restringe o bloquea, y deja constancia del motivo.

Un ejemplo de método: se construye una tabla ficticia con territorios, estados permitidos y fecha de entrada en vigor, y el servicio la consulta en cada acceso. Cada decisión se registra con la versión de la tabla usada. Así, si la regla cambia, se sabe qué versión aplicaba en cada momento.

Cuesta porque las normas cambian y se interpretan, y el código no debe adelantarse ni quedarse atrás. Se conecta con Licencias (C01), Geolocalización (C03) y Auditoría de cambios de configuración (C18).

### B49-C15 — Ledger de pruebas y conciliación

La pregunta es cómo se llevan las cuentas de forma que se pueda demostrar que cuadran. Un libro mayor, o ledger, es un registro de apuntes donde cada movimiento se anota con su contrapartida y no se borra: se corrige con un apunte nuevo. La conciliación compara dos fuentes independientes y busca diferencias.

Un ejemplo breve: el libro interno suma 90 y el informe de un proveedor externo suma 115. La diferencia de 25 no se «arregla» tocando una cifra, sino investigando de qué apunte procede. Puede ser un pago que no llegó o un duplicado.

Lo difícil es resistirse a editar para que cuadre. Se conecta con Transacciones (C04), Idempotencia (C16) y Gestión de incidentes (C22).

### B49-C16 — Idempotencia de transacciones

Esta clase responde a qué pasa si la misma orden llega dos veces. En redes reales los mensajes se repiten: un cliente reintenta porque no recibió respuesta, aunque el servidor ya hubiera actuado. Una operación es idempotente si repetirla produce el mismo efecto que hacerla una vez.

Un ejemplo breve: un depósito ficticio de 50 sobre un saldo de 100 debe dejar 150, aunque la orden llegue dos veces. Para lograrlo, cada orden lleva una clave única y el servidor recuerda las que ya procesó.

Cuesta porque exige pensar en el tiempo, el orden y la duración de las claves. Se conecta con Transacciones (C04), Ledger y conciliación (C15) y Resiliencia frente a fallos de red (C26).

### B49-C17 — Integridad de resultados y versiones

La pregunta es cómo se garantiza que un resultado no fue alterado y que corresponde a la versión correcta. La idea central es ligar cada resultado a su contexto con una huella: el resultado, la versión del juego, el momento y la huella del registro anterior van juntos.

Un ejemplo breve: si el resultado de un giro se guarda con la huella de la versión y la huella del evento previo, cambiarlo después obliga a recalcular toda la cadena, y eso se nota. La integridad no impide el cambio, pero lo hace detectable.

Lo difícil es distinguir integridad de equidad. Que un resultado no se alteró no demuestra que el generador fuera aleatorio. Se conecta con Criptografía (C07), Versionado (C08) y Certificación (C25).

### B49-C18 — Auditoría de cambios de configuración

Esta clase estudia cómo se controla lo que cambia en el sistema sin tocar el código: parámetros, tablas, límites y reglas de territorio. La idea central es que una configuración es tan importante como el código, porque puede cambiar el comportamiento sin que nadie lo note.

Un ejemplo breve: alguien modifica un límite de sesión de una hora a una semana. Si el cambio no queda registrado con autor, fecha, motivo y aprobación, será invisible hasta que algo falle. Un buen proceso exige revisión por otra persona y anotación automática.

Cuesta porque los cambios de configuración parecen menores. Se conecta con Versionado de juegos (C08), Controles de acceso (C09) y Controles de jurisdicción (C14).

### B49-C19 — Seguridad de proveedores

La pregunta es cómo se protege un sistema cuando parte de su funcionamiento depende de terceros: pagos, verificación de identidad, generadores, nube. La idea central es que la confianza en un proveedor se acota: se le da acceso solo a lo necesario y se vigila lo que devuelve.

Un ejemplo breve: un servicio externo de verificación recibe solo los datos imprescindibles y su respuesta se valida antes de usarla. Si falla o miente, el sistema debe degradarse de forma segura, no abrirse de par en par.

Cuesta porque no controlamos el interior del proveedor. Hay que apoyarse en contratos, pruebas y evidencia. Se conecta con Separación de dominios (C12), Criptografía (C07) y Gestión de incidentes (C22).

### B49-C20 — Privacidad y retención de datos

Esta clase responde a qué datos personales se guardan, por qué, durante cuánto tiempo y quién puede verlos. La idea central es la minimización: se recoge lo necesario y se conserva el tiempo necesario. Un dato que no existe no puede filtrarse.

Un ejemplo breve: el registro de eventos puede identificar a la persona con un código interno en lugar de su nombre, y la tabla que enlaza el código con la persona se guarda aparte, con acceso restringido. Así los auditores ven los eventos sin ver quién es cada quien.

Lo difícil es el choque entre conservar para auditar y borrar para proteger. Los plazos concretos dependen de la ley vigente y deben verificarse. Se conecta con Identidad (C02), Registro de eventos (C06) y Geolocalización (C03).

### B49-C21 — Pruebas de carga

La pregunta es cuánto tráfico aguanta el sistema antes de degradarse y qué ocurre cuando se supera. Una prueba de carga simula muchos usuarios ficticios a la vez y mide tiempos de respuesta y errores. La idea central es que el comportamiento bajo estrés es distinto del habitual.

Un ejemplo breve: si llegan 40 peticiones por segundo y cada una tarda 0,25 segundos, hay en promedio 10 peticiones en curso a la vez. Este cálculo, la ley de Little, ayuda a dimensionar recursos antes de medir.

Cuesta porque las pruebas deben parecerse a la realidad sin tocar datos reales. Se conecta con Resiliencia (C26), Gestión de incidentes (C22) y Transacciones (C04).

### B49-C22 — Gestión de incidentes

Esta clase estudia qué se hace cuando algo sale mal: un fallo, una filtración, un pago duplicado. La idea central es que un incidente se gestiona con un proceso ensayado: detectar, contener, corregir, comunicar y aprender. La improvisación en medio de la crisis suele empeorar las cosas.

Un ejemplo breve: se detecta que un lote de depósitos ficticios se aplicó dos veces. Se detiene el proceso, se identifican las cuentas afectadas con ayuda del libro mayor, se corrige con apuntes compensatorios y se escribe un informe de lo ocurrido sin buscar culpables.

Cuesta porque exige honestidad sobre errores propios. Se conecta con Ledger y conciliación (C15), Registro de eventos (C06) y Seguridad de proveedores (C19).

### B49-C23 — Autoexclusión y protección efectiva

La pregunta es cómo se diseña un sistema para que las medidas de protección funcionen de verdad y no solo existan en un menú. La autoexclusión permite a una persona pedir que se le impida el acceso durante un periodo. La idea central es que la protección se mide por su efectividad: que no se pueda eludir con facilidad, que se respete en todos los canales y que se mantenga hasta que termine el periodo.

Un ejemplo de análisis: si una persona se autoexcluye y puede abrir otra cuenta con otro correo en minutos, la medida es débil. Si el sistema cruza identidad verificada con la lista de exclusión, es más sólida. Esto no es consejo personal, sino criterio de diseño.

Cuesta equilibrar eficacia y privacidad. Se conecta con Identidad (C02), Flujos de registro (C11) y Sesiones (C05).

### B49-C24 — Requisitos de accesibilidad

Esta clase responde a cómo se garantiza que el sistema pueda usarlo cualquier persona, incluidas las que tienen discapacidades visuales, motoras, auditivas o cognitivas. La idea central es que la accesibilidad es una cualidad de diseño, no un adorno, y que se comprueba con criterios y pruebas.

Un ejemplo breve: un aviso importante que solo se distingue por el color rojo no lo percibe quien no distingue colores. Hay que añadir texto, forma o sonido. Las pautas de accesibilidad web publicadas por el consorcio W3C son una referencia conocida; su versión vigente debe consultarse en la fuente.

Cuesta porque se suele pensar tarde. Aquí importa especialmente: un mensaje de protección que alguien no puede leer no protege. Se conecta con Autoexclusión (C23) y Flujos de registro (C11).

### B49-C25 — Certificación previa y posterior

La pregunta es qué significa que un juego o un sistema esté «certificado» y en qué momento se comprueba. La certificación previa examina el sistema antes de salir al público. La posterior vigila que siga siendo el mismo mientras funciona. La idea central es que una certificación es una fotografía con fecha y alcance, y hay que mantenerla viva.

Un ejemplo breve: un laboratorio examina la versión 1.2 de un juego. Si después se publica la 1.3 con cambios, el certificado de la 1.2 no cubre la nueva. La comprobación posterior consiste en verificar, con huellas, que lo que corre coincide con lo examinado.

Cuesta porque se tiende a ver el certificado como un trofeo permanente. Se conecta con Versionado (C08), Integridad (C17) y Auditoría (C10).

### B49-C26 — Resiliencia frente a fallos de red

Esta clase responde a cómo sigue funcionando un sistema, o falla de forma segura, cuando la red se corta o se retrasa. La idea central es asumir que los fallos ocurrirán y diseñar para ellos: reintentos con espera creciente, tiempos máximos, copias y modos degradados.

Un ejemplo breve: si un cliente reintenta tres veces con esperas de 1, 2 y 4 segundos, tarda 7 segundos en rendirse y evita saturar el servidor. Combinado con claves de idempotencia, los reintentos no duplican operaciones.

Cuesta porque los fallos parciales son difíciles de imaginar y de reproducir. Se conecta con Idempotencia (C16), Pruebas de carga (C21) y Separación de dominios (C12).

## Conceptos clave paso a paso

Antes de pasar a los ejemplos conviene fijar cinco ideas que sostienen todo el bloque. Se explican en orden, de la intuición a la definición.

### Confiar frente a comprobar

En la vida cotidiana confiamos por costumbre. Compramos en una tienda sin pedir sus cuentas. En un sistema que maneja riesgo y dinero, eso no basta, porque hay incentivos para engañar y porque los errores honestos también ocurren. Comprobar significa dejar pruebas que un tercero puede examinar sin depender de la palabra del sistema.

La definición práctica es esta: un control es verificable cuando existe una evidencia que se produce en el momento, que no puede modificarse en silencio y que alguien ajeno puede leer. Una promesa en una página web no es evidencia. Una cadena de registros con huellas sí lo es.

Un límite de la idea: comprobar cuesta recursos y no cubre todo. Siempre se decide qué se comprueba, con qué frecuencia y con qué alcance.

### Separación de poderes dentro del sistema

Imagina una empresa donde la misma persona pide una compra, la aprueba, la paga y la contabiliza. Cualquier error o fraude pasaría sin que nadie lo viera. Por eso se reparten los papeles. En un sistema digital pasa lo mismo: el servicio que genera resultados no debe ser el que reparte premios, y quien despliega código no debe ser quien aprueba el despliegue.

La separación tiene un precio: más piezas, más comunicación y más lugares donde algo puede fallar. La clave es que cada pieza tenga una responsabilidad clara y que las comunicaciones entre ellas estén vigiladas. La analogía de los compartimentos de un barco es útil, pero tiene un límite: en un barco la estanqueidad es física, y en software es una decisión de diseño que hay que mantener.

### Huella, cadena y evidencia

Una huella criptográfica es un resumen corto de un dato. Si el dato cambia en lo más mínimo, el resumen cambia por completo. Se parece a un sello de lacre: no esconde la carta, pero si alguien la abre, se nota.

Una cadena de registros añade una idea: cada nuevo registro incluye la huella del anterior. Alterar uno obliga a rehacer todos los siguientes, y si la huella final está guardada en otro sitio, el cambio se descubre. En símbolos, si el evento número n tiene contenido `e_n` y el anterior tiene huella `h_{n-1}`, la huella del evento es `h_n = H(h_{n-1} | e_n)`, donde `H` es la función de huella y la barra vertical indica «unido a». Esta cadena no impide la manipulación, solo la hace visible.

### Idempotencia y reintentos

En una red, enviar un mensaje no garantiza que llegue ni que su respuesta vuelva. Ante la duda, el cliente reintenta. Si el servidor trata cada mensaje como nuevo, una orden de depósito repetida duplica el efecto. La idempotencia resuelve el problema: cada orden lleva una clave única, y si el servidor ya vio esa clave, devuelve el resultado anterior sin repetir la acción.

Es como un cajero que, ante dos papeles con el mismo número de ticket, solo atiende el primero. Un límite: el servidor debe recordar las claves durante un tiempo suficiente, y ese tiempo hay que elegirlo con cuidado.

### Alcance, fecha y vigencia

Casi todo lo que se afirma en gobernanza tiene alcance y fecha. Un informe de auditoría dice «a esta fecha, sobre esta muestra, con estos criterios». Una certificación cubre una versión concreta. Una norma rige para un territorio y un periodo. Olvidar el alcance lleva a conclusiones exageradas: «está auditado» suena a «es seguro siempre», y no significa eso.

El método sano es leer cada afirmación con cuatro preguntas. Qué se afirma, sobre qué objeto, con qué evidencia y hasta cuándo. Con ese hábito se desactivan muchos titulares engañosos.

### Equidad, integridad y seguridad no son lo mismo

Son tres cualidades distintas y se confunden a menudo. La equidad del juego pregunta si los resultados siguen la distribución anunciada, y eso lo estudian los bloques de probabilidad. La integridad pregunta si lo registrado coincide con lo ocurrido y no se alteró. La seguridad pregunta si personas no autorizadas pueden acceder o modificar algo. Un sistema puede ser íntegro y no equitativo, o seguro y no equitativo. Para decir que algo es de fiar hace falta mirar las tres.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Los datos son ficticios. Sigue cada paso y compara al final con tu propio resultado.

### Ejemplo 1: una cadena de huellas que delata un cambio

Tomamos cuatro eventos de una sesión de laboratorio: «apertura sesion», «deposito ficticio 50», «giro v1.2 resultado 0» y «cierre sesion». Partimos de una huella inicial de ocho ceros. Para cada evento calculamos la huella SHA-256 del texto formado por la huella previa, una barra vertical y el evento, y conservamos solo los ocho primeros caracteres para que sea legible.

El primer evento da la huella a9d10719. El segundo, que usa esa como previa, da dcb0d73e. El tercero da 89eaf80b y el cuarto 8414076c. Esa última huella resume toda la cadena: si la guardamos en otro lugar, podemos verificar después que nada anterior cambió.

Ahora alguien cambia el segundo evento a «deposito ficticio 500». Recalculamos. La huella del evento 1 sigue igual, pero la del 2 pasa a 79c22a34, la del 3 a 37ef359c y la del 4 a fa12e008. La huella final ya no coincide con la guardada: 8414076c frente a fa12e008. Detectamos la manipulación sin saber dónde ocurrió, y para localizarla basta comparar eslabón por eslabón.

```python
import hashlib
def h(s): return hashlib.sha256(s.encode()).hexdigest()[:8]
prev = "0"*8
for ev in ["apertura sesion", "deposito ficticio 50", "giro v1.2 resultado 0", "cierre sesion"]:
    prev = h(prev + "|" + ev)
    print(prev)
```

La lección: la cadena no prohíbe editar, hace que editar deje huella. Eso es lo que significa «a prueba de manipulaciones» en este contexto.

### Ejemplo 2: la misma orden llega dos veces

Una cuenta ficticia tiene saldo 100. Llega la orden «depósito de 50 con clave k1», y la respuesta se pierde en la red. El cliente reintenta y envía de nuevo la misma orden con la misma clave.

Un servidor ingenuo suma 50 dos veces y deja el saldo en 200. Es un error: el depósito debía ocurrir una vez. Un servidor idempotente guarda en un diccionario las claves vistas junto con su resultado. La primera vez suma y deja 150. La segunda ve que k1 ya existe y devuelve 150 sin tocar nada. Después llega una orden distinta, «depósito de 30 con clave k2», y el saldo pasa a 180.

El resultado correcto es 180 y el del servidor ingenuo habría sido 230. La diferencia de 50 es justo la orden duplicada. Comprobado con código: el servidor idempotente devolvió 150, 150, 180, y el ingenuo con dos sumas llegó a 200 en el primer caso.

```python
saldo, vistas = 100, {}
def deposito(clave, monto):
    global saldo
    if clave in vistas:
        return vistas[clave]
    saldo += monto
    vistas[clave] = saldo
    return saldo
print(deposito("k1", 50), deposito("k1", 50), deposito("k2", 30))
```

Un detalle que suele olvidarse: la clave debe generarla quien envía la orden, antes de enviarla, para que el reintento lleve la misma. Si cada intento generara una clave nueva, la protección no serviría.

### Ejemplo 3: conciliar dos fuentes que no cuadran

El libro interno del laboratorio tiene cinco apuntes: 50, 30, menos 20, 40 y menos 10. Suman 90. Un informe externo, también ficticio, lista seis apuntes: esos mismos cinco más uno de 25. Suma 115. La diferencia es 25.

Paso 1: se comprueba que la diferencia coincide con un único apunte. Aquí sí: 115 menos 90 es 25, y el informe externo contiene un apunte de 25 que el libro no tiene. Paso 2: se busca ese apunte en el registro de eventos para saber si ocurrió. Paso 3: según lo que se encuentre, la corrección es un apunte nuevo en el libro, con su motivo, nunca borrar o editar un apunte antiguo.

La lección es de método. Una discrepancia no se «tapa»: se explica. Si no se encuentra explicación, se abre un incidente. La conciliación funciona porque las dos fuentes son independientes. Si el informe externo se copiara del libro, coincidirían siempre y no detectarían nada.

### Ejemplo 4: dimensionar con la ley de Little

Queremos estimar cuántas peticiones estarán en curso a la vez. Supongamos que llegan 40 peticiones por segundo y que cada una tarda en promedio 0,25 segundos en completarse. La ley de Little dice que el número medio de elementos dentro del sistema es la tasa de llegada multiplicada por el tiempo medio de permanencia. Aquí, 40 por 0,25 son 10 peticiones en curso.

Si cada servidor aguanta bien 4 peticiones simultáneas, harían falta 10 entre 4, es decir 2,5, y como no existen medios servidores, se redondea hacia arriba a 3. Se suele añadir margen, porque el promedio no cubre los picos.

Los números son de un caso inventado, no de un sistema real. La utilidad es que, antes de medir nada, ya tenemos un orden de magnitud para comparar con la prueba de carga. Si la prueba mostrara 100 peticiones en curso, algo no cuadra con el modelo y toca investigar.

### Ejemplo 5: leer el retorno de un juego de juguete

Un juego ficticio de laboratorio tiene tres premios. Con probabilidad 1 sobre 20 paga 10 unidades, con probabilidad 3 sobre 20 paga 2 y con probabilidad 1 sobre 10 paga 1. En el resto no paga nada. Cada intento cuesta 1 unidad.

El retorno esperado por intento es la suma de probabilidad por premio: 10/20 más 6/20 más 1/10. En fracciones exactas, 1/2 más 3/10 más 1/10 da 9/10. El retorno al jugador de este juego de juguete es del 90 %, es decir, 0,9 unidades por cada unidad jugada, y la ventaja del sistema es del 10 %.

Este cálculo no es una predicción de lo que pasará en una sesión concreta, sino un promedio a largo plazo. Para el bloque, lo importante es otra cosa. Esa tabla de premios y probabilidades forma parte de la versión del juego. Si alguien la cambia, el retorno cambia. Por eso hay que versionarla, registrar qué versión se usó en cada giro y poder recalcular el retorno desde el registro.

```python
from fractions import Fraction as F
rtp = F(1,20)*10 + F(3,20)*2 + F(1,10)*1
print(rtp, float(rtp))
```

### Ejemplo 6: reintentos con espera creciente

Un cliente ficticio envía una petición y cada intento falla con probabilidad 0,05, de forma independiente. Con un solo intento, la probabilidad de éxito es 0,95. Con dos, es uno menos la probabilidad de que ambos fallen: 1 menos 0,05 al cuadrado, que da 0,9975. Con tres, 1 menos 0,05 al cubo, que da 0,999875.

Si las esperas entre intentos son de 1, 2 y 4 segundos, el cliente invierte en total 7 segundos antes de rendirse. La espera creciente evita saturar a un servidor que quizá ya está en dificultades.

La lección doble: los reintentos suben mucho la fiabilidad, pero solo son seguros si la operación es idempotente. Sin claves de idempotencia, los reintentos del ejemplo 2 habrían duplicado depósitos. Un límite honesto del cálculo: supone que los fallos son independientes, y en una caída de red real no lo son, porque todos los intentos fallan juntos. Para eso están los límites de tiempo y los modos degradados.

### Ejemplo 7: leer una cláusula con método

Este es un caso de análisis, no numérico. Supón la frase ficticia: «El titular podrá ofrecer sus juegos en el territorio X, salvo en áreas donde se determine lo contrario». Se descompone. Quién: el titular. Qué: ofrecer juegos. Dónde: territorio X. Excepción: áreas que alguien determine. Falta saber quién determina y con qué procedimiento.

Con esas preguntas se ve que la cláusula no basta para programar un control técnico. Habría que consultar el texto que define las áreas excluidas, su fecha y su autoridad. Un ingeniero que implementara «todo el territorio X» estaría suponiendo algo que el texto no dice.

La lección es el método: separar los hechos que el texto afirma de las interpretaciones que uno añade, anotar lo que falta y verificar con la fuente primaria y su vigencia antes de codificar nada.

## Errores frecuentes y malentendidos

El primer error es creer que «cifrado» significa «seguro». El cifrado oculta contenido, pero no dice nada sobre quién puede pedir los datos, si el registro se alteró o si la clave está bien guardada. Un sistema puede cifrar todo y aun así tener un permiso mal puesto que lo expone.

El segundo es confundir integridad con equidad. Probar que un resultado no se modificó no prueba que el generador fuera aleatorio ni que las probabilidades fueran las anunciadas. Son preguntas distintas, con herramientas distintas.

El tercero es pensar que un registro «no se puede cambiar» solo porque es una base de datos. Un administrador con permisos puede editarla. La inmutabilidad se logra con diseño: solo añadir, huellas encadenadas, copias en otro lugar y separación de quién escribe y quién lee.

El cuarto es creer que la geolocalización es un dato exacto. Es una estimación con error, y las señales se pueden falsear. Tratarla como certeza lleva a bloqueos injustos o a controles fáciles de eludir.

El quinto es confiar en un certificado antiguo. Una certificación cubre una versión, una fecha y un alcance. Si el sistema cambió, el certificado ya no lo describe.

El sexto es resolver una discrepancia contable editando el apunte que molesta. Lo correcto es explicar y corregir con un apunte nuevo, dejando rastro. Borrar para que cuadre destruye la evidencia que podría revelar un problema mayor.

El séptimo es olvidar que los reintentos duplican efectos. Un cliente que reintenta sin claves de idempotencia puede cobrar dos veces o abonar dos veces. La fiabilidad de la red y la corrección contable se resuelven juntas.

El octavo es acumular permisos «por si acaso». Cada permiso de más es una superficie de ataque. La revisión periódica y el mínimo privilegio no son burocracia, son higiene.

El noveno es tratar la privacidad como un problema de después. Si el diseño recoge datos de más, la protección posterior nunca será completa. Un dato no recogido no se puede filtrar.

El décimo es dar por buena una protección que existe en el menú pero se elude con facilidad. Una medida de autoexclusión que se salta abriendo otra cuenta no protege. Se evalúa por su efecto, no por su existencia.

El undécimo es creer que accesibilidad es un asunto de una minoría. Mensajes ilegibles, formularios que no se pueden usar con teclado o avisos que dependen del color dejan sin protección precisamente a quien más puede necesitarla.

El duodécimo es afirmar normas o cifras de memoria. Este bloque se apoya en métodos de lectura precisamente porque las normas cambian. Citar un plazo, un porcentaje o una obligación sin verificar la fuente primaria y su fecha es un error de método, aunque el dato resultara cierto.

## Glosario bilingüe

| Término | English | Idea en una frase |
|---|---|---|
| Licencia | License | Permiso condicionado de una autoridad para una actividad, un territorio y un periodo |
| Identidad | Identity | Vínculo comprobado entre una persona y una cuenta |
| Autenticación | Authentication | Demostrar que eres quien dices ser |
| Autorización | Authorization | Decidir qué puede hacer una identidad ya autenticada |
| Geolocalización | Geolocation | Estimación del lugar desde donde se conecta un cliente |
| Transacción | Transaction | Conjunto de cambios que ocurren completos o no ocurren |
| Atomicidad | Atomicity | Propiedad de «todo o nada» de una transacción |
| Sesión | Session | Periodo de actividad ligado a una identidad |
| Registro de eventos | Event log | Lista ordenada y que solo se amplía de hechos ocurridos |
| Huella criptográfica | Cryptographic hash | Resumen corto que cambia por completo si el dato cambia |
| Firma digital | Digital signature | Prueba de autoría e integridad de un dato |
| Libro mayor | Ledger | Registro de apuntes que no se borran, solo se corrigen con otros |
| Conciliación | Reconciliation | Comparación de dos fuentes independientes para hallar diferencias |
| Idempotencia | Idempotence | Repetir una operación produce el mismo efecto que hacerla una vez |
| Clave de idempotencia | Idempotency key | Identificador único de una orden para detectar repeticiones |
| Mínimo privilegio | Least privilege | Dar solo los permisos estrictamente necesarios |
| Separación de funciones | Segregation of duties | Repartir tareas para que nadie controle todo un proceso |
| Auditoría | Audit | Contraste independiente de evidencia con un criterio |
| Certificación | Certification | Evaluación de una versión concreta, en una fecha y con un alcance |
| Retorno al jugador | Return to player (RTP) | Fracción de lo jugado que un juego devuelve en promedio a largo plazo |
| Autoexclusión | Self-exclusion | Medida por la que una persona pide que se le impida el acceso |
| Accesibilidad | Accessibility | Posibilidad de uso por personas con distintas capacidades |
| Resiliencia | Resilience | Capacidad de seguir funcionando o fallar de forma segura |
| Ley de Little | Little's law | Elementos en el sistema igual a tasa de llegada por tiempo de permanencia |
| Minimización de datos | Data minimization | Recoger y conservar solo lo necesario |
| Incidente | Incident | Evento que perjudica o amenaza el funcionamiento o la seguridad |

## Al terminar podrás

Al terminar el bloque podrás explicar, con tus palabras y sin jerga innecesaria, qué es y qué no es una licencia, y cómo se lee un texto normativo separando hechos de interpretaciones. Sabrás qué preguntas hacer ante cualquier afirmación del tipo «está regulado» o «está certificado».

Podrás distinguir identificar, autenticar y autorizar, y señalar en qué paso de un flujo de registro se añade cada protección y a qué coste. Sabrás por qué la geolocalización es una estimación y cómo se combina con otras señales sin pretender certeza.

Podrás describir una transacción atómica, una operación idempotente y un libro mayor que solo admite apuntes nuevos, y explicar con un ejemplo por qué cada una evita un tipo de error. Podrás construir y verificar con Python una cadena de huellas, y explicar qué detecta y qué no.

Sabrás por qué el versionado de juegos y la auditoría de configuración son la base de cualquier certificación, y por qué un certificado tiene alcance y fecha. Podrás diferenciar equidad, integridad y seguridad, y decir cuál de ellas se está comprobando en cada caso.

También podrás razonar sobre diseño responsable: por qué la autoexclusión se evalúa por su efectividad, por qué la accesibilidad es parte de la protección, y cómo se equilibran privacidad y capacidad de auditar. Podrás estimar cargas con la ley de Little y justificar reintentos con espera creciente.

Por último, tendrás el hábito de decir «esto debe verificarse con la fuente primaria y su vigencia» cuando un dato concreto no sea seguro, en vez de afirmarlo por costumbre.

## El hilo entre las clases

Las veintiséis clases parecen una lista de temas sueltos, pero siguen un hilo. Empieza con la pregunta de quién y dónde: licencias, identidad y geolocalización definen quién puede operar, quién juega y desde qué lugar. Sin esas respuestas, el resto no tiene dueño ni territorio.

Sigue con la pregunta de qué ocurre y cómo se anota. Transacciones y sesiones definen las unidades de actividad. El registro de eventos las deja por escrito, y la criptografía hace que lo escrito resista alteraciones. Ese tramo forma el esqueleto técnico del bloque.

El tercer tramo trata de qué versión y quién la toca. El versionado de juegos, los controles de acceso y la auditoría convierten el sistema en algo que se puede examinar. Aquí se pasa de construir a poder demostrar.

La fase de profundización retoma cada pieza para endurecerla. Los flujos de verificación afinan la identidad. La separación de servicios y la gestión de sesiones afinan la arquitectura. El libro mayor, la idempotencia y la integridad de resultados afinan el dinero ficticio y los resultados. La auditoría de configuración y la seguridad de proveedores afinan el control de lo que cambia y de lo que viene de fuera.

El último tramo mira al conjunto con cuatro lentes. La privacidad pregunta qué se guarda. Las pruebas de carga y la resiliencia preguntan qué pasa bajo estrés y bajo fallo. La gestión de incidentes pregunta qué se hace cuando algo se rompe. La autoexclusión, la accesibilidad y la certificación preguntan si el sistema protege de verdad y si alguien independiente lo ha comprobado.

Un ejemplo de cómo se encadenan. Una persona ficticia abre cuenta, y el flujo de identidad deja un evento. Inicia sesión, y la sesión deja otro. Hace un depósito con clave de idempotencia, y la transacción deja un apunte en el libro mayor. Juega, y el giro queda ligado a la versión del juego. Al final, un auditor cuadra el libro con el registro y con el informe de un proveedor. Cada clase aporta un eslabón de esa historia.

Este hilo también muestra dónde conectan con otros bloques. La probabilidad y los juegos dicen cómo debe comportarse el azar. La seguridad dice cómo se protege el sistema. La arquitectura dice cómo se divide. B49 los une en un único problema.

## Debates abiertos y límites

El primer debate es cuánto registrar. Más registro facilita auditar e investigar, pero acumula datos personales que pueden filtrarse o usarse mal. No existe una respuesta universal. Depende de la finalidad, de la ley vigente y del diseño: por ejemplo, separar identificadores de la identidad real permite auditar sin exponer a nadie.

El segundo es la eficacia real de las medidas de protección. Se discute qué indicadores muestran que una herramienta protege de verdad y no solo existe. La literatura y los organismos de cada lugar no coinciden en todo, y los resultados dependen del contexto. Este bloque enseña a formular la pregunta y a leer la evidencia con cautela, no a decretar una respuesta.

El tercero es el valor de las certificaciones. Algunas voces las ven como garantía fuerte. Otras señalan que son fotografías limitadas, que dependen de quién paga y de qué se examina. Una postura equilibrada reconoce su utilidad y sus límites de alcance y de fecha.

El cuarto es la geolocalización frente a la privacidad. Cuanto mejor se localiza a una persona, mejor se cumplen las reglas territoriales, pero más datos sensibles se tratan. Cada diseño elige un punto de equilibrio y debería justificarlo.

El quinto es la inmutabilidad frente al derecho a borrar. Un registro encadenado resiste las alteraciones, pero eso choca con la idea de eliminar datos personales tras un plazo. Hay soluciones de diseño, como guardar en la cadena solo huellas o identificadores y no datos personales, pero cada una tiene sus costes.

Los límites de este bloque son estos. No enseña a operar un servicio real ni a sortear controles. No da asesoría jurídica, tributaria ni financiera. No afirma que exista ningún marco regulatorio concreto como válido. No predice resultados de juegos: la inteligencia artificial y la computación cuántica no predicen sorteos genuinamente aleatorios. Y no sustituye a una revisión humana independiente, que el programa exige antes de dar por completo cualquier contenido.

## Cómo estudiar el bloque

Una ruta razonable es avanzar por la secuencia de la tabla de clases, pero con dos pasadas. En la primera, lee la guía y la ficha de cada clase para formarte el mapa. En la segunda, cuando las clases estén desarrolladas, profundiza una a una.

Un buen método es dibujar. Toma la primera figura de la guía y, de memoria, redibuja la arquitectura con tus palabras. Después marca en rojo qué servicio escribe en el registro y quién lo lee. Si no puedes, vuelve a la sección del mapa.

Practica con ejemplos propios y ficticios. Inventa una cadena de cinco eventos, calcula sus huellas con Python y cambia un carácter. Observa qué huellas cambian. Invéntate una orden duplicada y escribe, sin mirar, el diccionario de claves. Esas pruebas pequeñas fijan las ideas mejor que releer.

Cada vez que leas una afirmación normativa, aplícale las cuatro preguntas: qué se afirma, sobre qué objeto, con qué evidencia y hasta cuándo. Apunta lo que no sabes y márcalo como «verificar con fuente primaria».

Estudia en bloques cortos y alterna conceptos con casos. Tras cada clase, escribe en dos frases qué control introduce y qué fallo previene. Si no puedes decirlo, no lo has entendido todavía.

Un consejo sobre el ritmo: no intentes memorizar todas las siglas de golpe. Concéntrate en el hilo, que se repite: dejar huella, separar poderes, limitar permisos y comprobar desde fuera. Las siglas son etiquetas de esas ideas.

Por último, usa la autoevaluación del bloque. Responde primero por tu cuenta y solo después lee la respuesta. Si fallas, no es una nota: es una señal de qué sección volver a leer.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas, de forma honesta, estos criterios. Sabes explicar con tus palabras la diferencia entre identificar, autenticar y autorizar. Sabes por qué una licencia tiene alcance, territorio y fecha, y cómo la leerías con método. Sabes por qué la geolocalización es una estimación.

Has construido tú mismo una cadena de huellas, has visto cómo se rompe al alterar un evento y puedes explicar qué detecta y qué no. Has escrito una función idempotente sencilla y puedes explicar por qué la clave debe generarla el emisor. Has cuadrado un libro con una fuente externa ficticia sin editar apuntes antiguos.

Distingues equidad, integridad y seguridad y sabes decir cuál comprueba cada herramienta. Puedes explicar por qué un certificado no se hereda entre versiones. Puedes justificar por qué la autoexclusión se evalúa por su efectividad y por qué la accesibilidad es parte de la protección.

Has estimado una carga con la ley de Little y has razonado sobre reintentos con espera creciente. Has leído una cláusula ficticia separando hechos de interpretaciones y anotando lo que habría que verificar.

Has respondido la autoevaluación del bloque con al menos el ochenta por ciento de aciertos razonados, o has releído las secciones donde fallaste y repetido la prueba.

Una aclaración de honestidad: este cierre mide tu comprensión de la guía. No convierte las veintiséis clases en clases desarrolladas, que siguen siendo fichas por desarrollar hasta que se redacten, se ejecuten sus códigos y pasen revisión humana independiente. Tampoco te capacita para operar, auditar ni certificar un sistema real.

## Referencias

- Ross Anderson, *Security Engineering*, obra de referencia sobre diseño de sistemas seguros, amenazas, controles y fallos reales. Consulta en línea no verificada de la edición vigente.
- Martin Kleppmann, *Designing Data-Intensive Applications*, sobre transacciones, replicación, fallos parciales y consistencia en sistemas distribuidos. Consulta en línea no verificada de la edición vigente.
- Instituto Nacional de Estándares y Tecnología de Estados Unidos (NIST), norma FIPS 180-4, que especifica la familia de funciones de huella SHA, incluida SHA-256. Consulta en línea no verificada de la versión vigente.
- Proyecto abierto OWASP, estándar de verificación de seguridad de aplicaciones (ASVS), lista de controles para revisar aplicaciones. Consulta en línea no verificada de la versión vigente.
- Consorcio W3C, pautas de accesibilidad para el contenido web (WCAG). Consulta en línea no verificada de la versión vigente.
- Documentación oficial de Python sobre los módulos `hashlib` y `fractions`. Consulta en línea no verificada de la versión usada.
- J. D. C. Little, artículo clásico sobre la relación entre longitud de cola, tasa de llegada y tiempo de espera, conocida como ley de Little. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B48 Máquinas y juegos electrónicos](../B48/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B50 Economía de casinos →](../B50/README.md)**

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
