<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 71 — Arquitectura de software

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1360 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1360-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B70 Impacto social y salud](../B70/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B72 Datos e ingeniería →](../B72/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 71 — Arquitectura de software](../../assets/diagramas/bloques/B71.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta que suena sencilla: ¿cómo se organiza un programa para que siga siendo útil cuando crece? Escribir un script de cincuenta líneas no necesita arquitectura. Mantener durante años un sistema que calcula, guarda datos, los muestra y habla con otros sistemas, sí la necesita. La arquitectura de software es el conjunto de decisiones grandes que son caras de cambiar más tarde: qué piezas hay, qué responsabilidad tiene cada una, cómo se hablan y qué promesas se hacen entre sí.

Una buena imagen es la de un plano de casa. El plano no dice de qué color se pinta la cocina. Dice dónde va la cocina, por dónde pasan las tuberías y qué muros sostienen el techo. Mover un enchufe es barato. Mover un muro de carga no lo es. En software ocurre lo mismo: cambiar el nombre de una variable cuesta segundos, y cambiar la forma en que dos módulos se conocen puede costar meses.

El bloque recorre ese terreno en cuatro movimientos. El primero trata de **dividir**: dominios, capas, monolito modular y servicios. El segundo trata de **comunicar**: APIs, contratos, eventos y su versionado. El tercero trata de **sobrevivir**: idempotencia, consistencia, resiliencia y manejo de fallos. El cuarto trata de **decidir y mantener**: requisitos, ADR, trade-offs, deuda técnica, migraciones y seguridad por diseño.

Hay además un hilo propio de este programa. Los sistemas de este curso no son tiendas en línea corrientes. Son simulaciones, análisis de datos y experimentos que deben poder repetirse. Por eso el bloque dedica clases a separar el cálculo de los datos y de la presentación, y a diseñar experimentos reproducibles. Una simulación cuyo resultado cambia sin que sepamos por qué es una mala noticia científica, y la causa suele ser arquitectónica.

Las ideas valen igual para un sistema transaccional, por ejemplo uno que registra operaciones y debe evitar duplicados, que para un laboratorio de simulación. La justificación del bloque lo resume: arquitectura transferible a sistemas científicos y transaccionales, con decisiones justificadas. La palabra importante es la última. Una arquitectura no se juzga por si usa la moda del momento, sino por si cada decisión tiene una razón escrita que alguien pueda discutir.

Este documento es una guía de estudio. Explica lo que se aprende en las veinticuatro clases, cómo se conectan y cómo saber si lo has entendido. Los ejemplos numéricos de más abajo se calcularon con código antes de escribirlos. Nada aquí enseña a construir un servicio de apuestas ni a conectarse a operadores o bancos: todo es didáctico, con datos ficticios.

Una advertencia sobre el estado del trabajo. El temario de las veinticuatro clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es la guía del bloque, no un curso terminado ni revisado por una persona independiente.

## Por qué está en ese lugar de la ruta

B71 pide dos prerrequisitos: [B05](../B05/README.md), que enseña lógica y demostración, y [B08](../B08/README.md), que enseña grafos. Ambos tienen una relación directa con la arquitectura, aunque a primera vista parezca que no.

De la lógica se hereda la costumbre de decir con precisión. Un contrato de API es una proposición del estilo «si me envías esto, te devuelvo aquello». Una precondición, una postcondición y un invariante son enunciados lógicos. Cuando más adelante veas que una operación idempotente cumple «aplicarla dos veces equivale a aplicarla una», estarás usando una igualdad que podrías demostrar. Quien viene de B05 sabe distinguir un «siempre» de un «casi siempre», y esa distinción vale oro al hablar de consistencia.

De los grafos se hereda la forma de pensar en piezas y relaciones. Un sistema es un grafo: los módulos son vértices y las dependencias son aristas dirigidas. Un ciclo entre módulos es literalmente un ciclo del grafo. Ordenar la construcción de piezas es un orden topológico. Medir qué módulo es más central es contar grados de entrada y de salida. Si dibujas la arquitectura como grafo, muchos problemas se vuelven visibles.

Hay una razón más, de método. Hasta aquí el programa ha tratado sobre todo con números, pruebas y estructuras abstractas. Con B71 el objeto de estudio pasa a ser una construcción humana, hecha de decisiones, plazos y compromisos. Eso cambia el tipo de pregunta. Ya no hay una única respuesta correcta, hay respuestas más o menos justificadas para un contexto. Aprender a razonar así es una parte esencial de la formación.

Por último, el bloque abre la puerta a lo que viene después. Los bloques siguientes, como [B72](../B72/README.md) sobre datos e ingeniería, necesitan que sepas qué es un límite entre componentes, qué es un contrato y qué significa tolerar un fallo. Sin ese vocabulario, hablar de tuberías de datos o de plataformas sería hablar en el aire. Para ubicarte en el conjunto, el bloque anterior es [B70](../B70/README.md), centrado en impacto social y salud.

## Antes de empezar

No necesitas experiencia en grandes sistemas. Te basta con haber escrito programas pequeños, saber qué es una función y un módulo, y comprender de forma intuitiva qué es un grafo dirigido. Si recuerdas lo visto en B05 y B08, vas bien equipado.

Conviene llevar tres hábitos. El primero es dibujar. Casi toda decisión de arquitectura se entiende mejor con cajas y flechas, aunque sean de papel. El segundo es preguntar «¿y si falla?» ante cada flecha del dibujo. El tercero es escribir la razón de cada decisión en una frase. Si no puedes justificarla en una frase, probablemente no la has entendido.

Los fragmentos de código del bloque son cortos y usan Python. No hace falta dominar el lenguaje. Se emplean para comprobar cuentas, por ejemplo cuánto tiempo caído al año implica una disponibilidad dada, o qué pasa cuando un cobro se repite por error. Lee el resultado y compáralo con lo que habías previsto.

Una nota sobre palabras. La arquitectura de software está llena de términos en inglés: *trade-off*, *eventual consistency*, *circuit breaker*, *backoff*. Cuando aparezcan, se explicarán en español y se dará el original, y el glosario del final los reúne. Verás que no se traducen todos: algunos se usan tal cual en el trabajo diario, y conviene que los reconozcas.

Una última advertencia de actitud. En este tema abundan las modas y las discusiones apasionadas, por ejemplo entre monolito y microservicios. Aquí se tratan como preguntas de ingeniería con costes y beneficios, no como religiones. Si una regla te parece absoluta, desconfía: casi todas tienen un contexto donde dejan de valer.

## Mapa del bloque

El bloque tiene veinticuatro clases en dos fases. La primera, **núcleo conceptual**, reúne diez clases: dominios, capas, APIs, contratos, monolito modular, servicios, eventos, CQRS, idempotencia y ADR. La segunda, **profundización y transferencia**, reúne catorce clases que afinan y llevan lo aprendido a casos concretos: requisitos, límites de contexto, versionado, separación de cálculo y datos, dependencias, eventos a gran escala, consistencia, resiliencia, pruebas de contrato, fallos, experimentos reproducibles, trade-offs, deuda técnica y seguridad.

El diagrama muestra cómo se apoyan unas ideas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  RQ[Requisitos] --> DO[Dominios]
  DO --> LC[Límites de contexto]
  DO --> CA[Capas]
  CA --> MM[Monolito modular]
  MM --> SE[Servicios]
  CA --> AP[APIs]
  AP --> CT[Contratos]
  CT --> VE[Versionado]
  CT --> PC[Pruebas de contrato]
  SE --> EV[Eventos]
  EV --> CQ[CQRS]
  EV --> ID[Idempotencia]
  EV --> CO[Consistencia eventual]
  ID --> RE[Resiliencia]
  CO --> RE
  RE --> FA[Manejo de fallos]
  RQ --> AD[ADR y trade-offs]
  AD --> DT[Deuda técnica]
  DT --> MI[Migraciones]
  CA --> SC[Cálculo, datos y presentación]
  SC --> RX[Experimentos reproducibles]
  FA --> SG[Seguridad por diseño]
```

La primera figura es un esquema de capas. Muestra cuatro bloques apilados: presentación, aplicación, dominio e infraestructura. Las flechas apuntan hacia el dominio y eso expresa la regla de dependencia: lo que cambia con frecuencia, como las pantallas o la base de datos, debe depender de lo que cambia poco, que son las reglas del problema.

![Capas del sistema con las dependencias apuntando hacia el dominio](../../assets/diagrams/B71/01-capas-y-dependencias.svg)

Al mirar la figura, fíjate en el recuadro de la derecha. Cuando el dominio importa algo de la base de datos, la flecha se invierte y el núcleo del sistema queda atado a un detalle técnico. Este defecto es muy común y se estudia con detalle en las clases de capas, dependencias y separación de cálculo.

La segunda figura sigue el camino de una orden a través de un sistema que separa escritura y lectura. El cliente envía un comando con una clave única. La parte de escritura valida y guarda un evento. Un canal reparte ese evento a varias vistas de lectura, que se actualizan con un pequeño retraso. Si la respuesta se pierde y el cliente repite la orden, la clave evita aplicarla dos veces.

![Flujo de un comando con clave de idempotencia, eventos y vistas de lectura](../../assets/diagrams/B71/02-comandos-eventos-lecturas.svg)

Esta segunda figura reúne cuatro clases: contratos, eventos, CQRS e idempotencia. Verla entera de una vez ayuda a entender por qué se estudian juntas. Un contrato fija qué contiene el comando. El evento es el registro de lo ocurrido. CQRS justifica que existan vistas separadas. La idempotencia protege contra repeticiones.

Una observación sobre la numeración: los números de las clases del núcleo avanzan de dos en dos y los de la profundización de uno en uno. Es un rasgo heredado y no indica dificultad. Manda la secuencia de estudio de la tabla.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B71-C01 — Dominios](B71-C01.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C02 — Capas](B71-C02.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C03 — APIs](B71-C03.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C04 — Contratos](B71-C04.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C05 — Monolito modular](B71-C05.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C06 — Servicios](B71-C06.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C07 — Eventos](B71-C07.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C08 — CQRS](B71-C08.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C09 — Idempotencia](B71-C09.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C10 — ADR](B71-C10.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C11 — Requisitos funcionales y no funcionales](B71-C11.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C12 — Modelado de dominio y límites de contexto](B71-C12.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C13 — Contratos de API y versionado](B71-C13.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C14 — Separación de cálculo, datos y presentación](B71-C14.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C15 — Diseño modular y dependencias](B71-C15.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C16 — Arquitectura orientada a eventos](B71-C16.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C17 — Consistencia y eventual consistency](B71-C17.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C18 — Patrones de resiliencia](B71-C18.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C19 — Pruebas de contrato](B71-C19.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C20 — Manejo de fallos](B71-C20.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C21 — Arquitectura reproducible de experimentos](B71-C21.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C22 — ADR y trade-offs](B71-C22.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C23 — Deuda técnica y migraciones](B71-C23.md) | 📝 ficha (por desarrollar) | B05, B08 |
| [B71-C24 — Evaluación de seguridad por diseño](B71-C24.md) | 📝 ficha (por desarrollar) | B05, B08 |
<!-- clases:fin -->

## Clase por clase

Cada descripción responde a lo mismo: la pregunta que contesta la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Recuerda que estas clases son fichas por desarrollar: describen lo que se estudia, no una lección ya escrita.

### B71-C01 — Dominios

La pregunta de esta clase es: ¿de qué trata realmente el problema que el software resuelve? El dominio es el área de conocimiento sobre la que trabaja el sistema, con su propio vocabulario y sus propias reglas. En un laboratorio de simulación, el dominio incluye palabras como experimento, semilla, réplica y resultado. En un sistema de cobros, incluye cuenta, operación y saldo.

La idea central es que el código debe hablar el idioma del dominio. Si los expertos dicen «réplica» y el programa dice `item2`, cada conversación necesita un traductor, y los traductores se equivocan. Un ejemplo breve: en lugar de una función `procesar(x)`, una función `registrar_replica(experimento, semilla)` cuenta sola qué hace.

Lo que suele costar es separar el dominio de los detalles técnicos. Es tentador mezclar la regla «una réplica necesita una semilla» con el formato del archivo donde se guarda. La clase enseña a identificar términos, reglas e invariantes antes de pensar en tecnología. Se conecta con Modelado de dominio y límites de contexto, que lo lleva más lejos, y con Capas, que decide dónde vive ese conocimiento.

### B71-C02 — Capas

La pregunta es cómo ordenar un programa para que un cambio en una parte no obligue a tocar todas. Una arquitectura en capas reparte responsabilidades en niveles: presentación, aplicación, dominio e infraestructura. Cada capa tiene un trabajo y solo conoce a ciertas vecinas.

La idea central es la dirección de las dependencias. Lo estable, las reglas del problema, no debe depender de lo cambiante, como la pantalla o la base de datos. Un ejemplo breve: si cambias el almacenamiento de archivos de texto a una base de datos, solo debería cambiar la capa de infraestructura, y el cálculo de la simulación debería seguir idéntico.

Cuesta porque en proyectos pequeños las capas parecen burocracia. También cuesta resistir el atajo de llamar directamente a la base de datos desde la pantalla. La clase enseña a notar cuándo las capas aportan valor y cuándo son ceremonia vacía. Conecta con Dominios, que pone contenido en la capa central, y con Diseño modular y dependencias, que formaliza la regla.

### B71-C03 — APIs

La pregunta es cómo ofrece una pieza sus servicios a otra sin enseñar sus entrañas. Una API, interfaz de programación de aplicaciones, es la superficie visible de un componente: qué operaciones ofrece, qué necesita de entrada y qué devuelve. Puede ser un conjunto de funciones de una biblioteca o un servicio al que se llama por red.

La idea central es que una buena API esconde lo que puede cambiar y expone lo que se promete. Un ejemplo breve: una operación `simular(configuración) -> resultado` no revela si por dentro usa un bucle, varios procesos o una tarjeta gráfica. Quien la llama solo depende de la promesa.

Lo que más cuesta es diseñar nombres y formas pensando en quien usa la API y no en quien la escribió, y evitar exponer de más. Cualquier detalle expuesto se convierte en una promesa que luego es difícil retirar. La clase conecta con Contratos, que precisa la promesa, y con Contratos de API y versionado, que trata cómo evoluciona sin romper a nadie.

### B71-C04 — Contratos

La pregunta es qué se comprometen a cumplir exactamente dos piezas que se comunican. Un contrato describe qué debe cumplir quien llama, las precondiciones, y qué garantiza quien responde, las postcondiciones, además de los errores posibles. Es la versión escrita y comprobable de una API.

La idea central es que una conversación entre componentes mejora cuando se pone por escrito, con ejemplos y formatos de datos. Un ejemplo breve: «si envías un número de réplicas entero y positivo, recibes una lista con ese número de resultados; si envías cero o un negativo, recibes un error de validación». Con eso, ambas partes pueden desarrollarse por separado.

Cuesta porque los contratos se quedan cortos en lo implícito: unidades, zonas horarias, qué pasa con valores ausentes. La clase propone hacer explícito lo que casi todos dan por sabido. Conecta con APIs, con Pruebas de contrato, que comprueban que se cumple, y con la lógica de B05, de donde sale la forma precondición-postcondición.

### B71-C05 — Monolito modular

La pregunta es si hace falta repartir un sistema en muchos programas para que esté bien organizado. Un monolito modular es un único programa desplegable cuyo interior está dividido en módulos con límites claros y con contratos internos entre ellos.

La idea central es que la modularidad es una propiedad del diseño, no del despliegue. Puedes tener un monolito caótico y puedes tener un monolito excelente. Un ejemplo breve: un sistema con módulos de experimentos, cálculo e informes que solo se hablan a través de interfaces definidas, y que se instala como una sola unidad.

Lo que cuesta es mantener la disciplina cuando nada obliga a ella, porque en un solo programa es fácil saltarse un límite con una importación. Por eso se usan reglas automáticas que prohíben ciertas dependencias. La clase prepara el terreno para Servicios, porque un módulo bien delimitado es un buen candidato a separarse más adelante.

### B71-C06 — Servicios

La pregunta es cuándo conviene que una parte del sistema sea un programa independiente que se comunica por red. Un servicio es un componente que se despliega, escala y falla por su cuenta, y que ofrece su función mediante una API.

La idea central es que separar en servicios compra independencia y cuesta complejidad. Con servicios, equipos distintos pueden trabajar y publicar sin coordinarse tanto. A cambio, cada llamada pasa por una red que puede tardar o fallar, y los datos viven en lugares distintos. Un ejemplo breve: un servicio de informes que se escala aparte porque pocas veces se consulta, pero cuando se hace, consume mucha memoria.

Cuesta dejar de pensar que «más servicios es más moderno». La clase pide comparar con el monolito modular según el tamaño del equipo, la necesidad de escalar y el coste operativo. Conecta con Monolito modular, con Eventos, que ofrecen otra forma de comunicación, y con Patrones de resiliencia, que ayudan a convivir con la red.

### B71-C07 — Eventos

La pregunta es cómo avisar de que algo ocurrió sin saber quién quiere enterarse. Un evento es un hecho ya sucedido y registrado, como «réplica completada» o «operación aceptada». Quien lo publica no sabe quién lo escucha, y quien lo escucha reacciona a su manera.

La idea central es el desacoplamiento en el tiempo y en el conocimiento mutuo. Un ejemplo breve: al terminar una simulación se publica un evento, y a partir de él un módulo guarda el resultado, otro actualiza un panel y otro envía un aviso, sin que la simulación conozca a ninguno.

Cuesta porque el flujo deja de leerse de arriba abajo. Para entender qué pasa hay que seguir eventos, y los fallos son más difíciles de rastrear. También cuesta distinguir un evento, que es un hecho, de un comando, que es una petición. La clase conecta con CQRS, con Idempotencia, porque los eventos pueden entregarse más de una vez, y con Arquitectura orientada a eventos.

### B71-C08 — CQRS

La pregunta es si tiene sentido usar un modelo distinto para escribir que para leer. CQRS son las siglas en inglés de separación de responsabilidades entre comandos y consultas. Los comandos cambian el estado. Las consultas lo leen sin cambiarlo.

La idea central es que las necesidades de escribir y de leer suelen ser muy diferentes. Escribir exige validar reglas con cuidado. Leer exige rapidez y formas cómodas para pantallas e informes. Un ejemplo breve: las operaciones se registran en un modelo estricto, y una vista aparte guarda ya sumados los totales por día para que los informes sean instantáneos.

Lo que cuesta es aceptar que la vista de lectura puede ir un poco retrasada. Eso obliga a pensar en consistencia eventual. Además, CQRS añade piezas y no es una receta universal: en sistemas sencillos sobra. La clase conecta con Eventos, que alimentan las vistas, y con Consistencia y eventual consistency.

### B71-C09 — Idempotencia

La pregunta es qué pasa si la misma orden llega dos veces. Una operación es idempotente cuando aplicarla varias veces produce el mismo efecto que aplicarla una sola. Poner un interruptor en «encendido» es idempotente. Sumar diez a un saldo no lo es.

La idea central es que en redes y colas los reintentos son normales, y por tanto las repeticiones también. Una forma de lograr idempotencia es adjuntar a cada orden una clave única y recordar las ya procesadas. Un ejemplo con números aparece en los ejemplos guiados: mil cobros con repeticiones acaban en más de mil aplicados si no hay clave, y en exactamente mil si la hay.

Cuesta porque la repetición solo aparece bajo fallos, y en las pruebas simples todo funciona. La clase enseña a diseñar pensando en el fallo. Conecta con Eventos, con Manejo de fallos y con Patrones de resiliencia, donde los reintentos son una herramienta clave.

### B71-C10 — ADR

La pregunta es cómo evitar que se pierda el porqué de las decisiones. Un ADR, registro de decisión de arquitectura, es un documento breve que anota un contexto, la decisión tomada, las alternativas consideradas y las consecuencias aceptadas.

La idea central es que el código muestra qué se hizo, pero no por qué. Dentro de un año, nadie recordará las razones, y alguien deshará una decisión sensata por ignorancia, o la defenderá por inercia cuando ya no vale. Un ejemplo breve: «Decidimos un monolito modular porque el equipo es de tres personas; revisaremos si hay más de cuatro equipos».

Cuesta escribirlos con honestidad, incluyendo lo que se sacrifica. Un ADR que solo elogia no es un ADR. La clase conecta con ADR y trade-offs, que lo profundiza, y con Requisitos, que dan el contexto de la decisión.

### B71-C11 — Requisitos funcionales y no funcionales

La pregunta es qué debe hacer el sistema y con qué calidad. Los requisitos funcionales dicen qué hace: «registrar un experimento». Los no funcionales dicen cómo debe comportarse: cuánto tarda, cuánto aguanta, cuánto puede estar caído, qué seguridad ofrece.

La idea central es que los requisitos no funcionales son los que más moldean la arquitectura. Un ejemplo breve: pedir «disponibilidad del 99,9 %» equivale, como verás, a unas 8,76 horas de caída tolerada al año, y eso condiciona redundancia, despliegues y vigilancia.

Cuesta porque la gente expresa estos requisitos de forma vaga: «que sea rápido». La clase enseña a volverlos medibles. Conecta con ADR, que registra cómo se decide frente a ellos, y con Patrones de resiliencia y Seguridad por diseño, que los satisfacen.

### B71-C12 — Modelado de dominio y límites de contexto

La pregunta es dónde acaba un modelo y empieza otro. Un límite de contexto es una frontera dentro de la cual cada palabra tiene un significado único. La palabra «resultado» puede significar una cosa para quien ejecuta experimentos y otra para quien redacta informes.

La idea central es que intentar un único modelo para todo produce un modelo confuso. Es mejor varios modelos pequeños y coherentes, con traducciones explícitas en las fronteras. Un ejemplo breve: el contexto de ejecución ve un «resultado» como una serie de números, y el de publicación lo ve como una tabla con título y fuente.

Cuesta decidir dónde poner las fronteras, y se suele acertar solo tras equivocarse. La clase conecta con Dominios, con Servicios, porque un límite de contexto es un buen candidato a servicio, y con Contratos, que describen la traducción.

### B71-C13 — Contratos de API y versionado

La pregunta es cómo cambiar una API sin romper a quienes ya la usan. El versionado es la práctica de numerar o etiquetar las versiones de un contrato para que los cambios sean visibles y gestionables.

La idea central es distinguir cambios compatibles de incompatibles. Añadir un campo opcional suele ser compatible. Quitar un campo o cambiar su significado no lo es. Un ejemplo breve: si el campo `semilla` pasa de entero a texto, quien enviaba enteros dejará de funcionar, y eso exige una versión nueva.

Cuesta porque quien cambia rara vez conoce a todos los clientes. La clase enseña políticas de deprecación, avisos y convivencia de versiones. Conecta con APIs, Contratos, Pruebas de contrato y Deuda técnica y migraciones.

### B71-C14 — Separación de cálculo, datos y presentación

La pregunta es cómo conseguir que un cálculo científico se pueda reutilizar, probar y repetir. La idea es separar tres cosas: el cálculo, que transforma datos de entrada en resultados; los datos, que se guardan y se leen; y la presentación, que muestra gráficas y tablas.

La idea central es que el cálculo debe poder ejecutarse sin pantalla y sin base de datos, recibiendo entradas y devolviendo salidas. Un ejemplo breve: una función que simula mil réplicas y devuelve una lista de números, sin imprimir ni guardar nada. Otra pieza se ocupa de guardar, y otra de dibujar.

Cuesta porque los cuadernos y los scripts mezclan todo con naturalidad. La clase enseña a extraer el cálculo sin romper el flujo de trabajo. Conecta con Capas, con Arquitectura reproducible de experimentos y con Diseño modular y dependencias.

### B71-C15 — Diseño modular y dependencias

La pregunta es cómo medir y controlar lo enredados que están los módulos. Dos conceptos ayudan. El acoplamiento mide cuánto depende un módulo de otros. La cohesión mide cuán relacionadas están entre sí las cosas dentro de un módulo.

La idea central es buscar bajo acoplamiento y alta cohesión. Un ejemplo con números: si un módulo tiene una dependencia entrante y tres salientes, su inestabilidad es tres entre cuatro, es decir 0,75, y cambiar sus dependencias lo afectará mucho. Aparece en los ejemplos guiados.

Cuesta porque las dependencias se acumulan sin que nadie las decida. La clase pide dibujar el grafo de dependencias, buscar ciclos y aplicar reglas. Conecta fuertemente con grafos de B08 y con Capas y Monolito modular.

### B71-C16 — Arquitectura orientada a eventos

La pregunta es cómo construir un sistema entero alrededor de eventos y no solo usarlos como aviso. Aquí los eventos son el medio principal de comunicación y, en algunos diseños, la fuente de verdad: el estado se obtiene repasando los eventos pasados.

La idea central es el valor del registro histórico. Si guardas todos los hechos en orden, puedes reconstruir el estado de cualquier momento y crear vistas nuevas más tarde. Un ejemplo breve: para saber el saldo de una cuenta ficticia, sumas todos los movimientos registrados.

Cuesta el diseño de los eventos mismos: cuánta información llevan, cómo evolucionan y en qué orden se entregan. Conecta con Eventos, CQRS, Idempotencia y Consistencia eventual.

### B71-C17 — Consistencia y eventual consistency

La pregunta es qué significa que dos copias de un dato coincidan y cuándo. Consistencia fuerte quiere decir que, tras una escritura, todas las lecturas ven el valor nuevo. Consistencia eventual significa que, si dejan de llegar cambios, todas las copias acabarán coincidiendo, aunque durante un rato pueden diferir.

La idea central es que tener varias copias reparte la carga y mejora la tolerancia a fallos, pero obliga a elegir entre rapidez y coincidencia inmediata. Un ejemplo breve: con tres réplicas, si exiges leer de dos y escribir en dos, cualquier lectura se solapa con la última escritura, porque dos más dos es mayor que tres.

Cuesta aceptar que «a veces ves un dato viejo» sea una decisión legítima de diseño, y saber cuándo no lo es. Conecta con CQRS, Eventos y Patrones de resiliencia.

### B71-C18 — Patrones de resiliencia

La pregunta es cómo hacer que un sistema siga funcionando, aunque sea a medias, cuando una pieza falla. Un patrón de resiliencia es una técnica repetible para limitar el daño de un fallo. Ejemplos son los plazos máximos de espera, los reintentos con espera creciente, el cortacircuitos y los compartimentos estancos.

La idea central es que los fallos son normales y hay que diseñar para ellos. Un ejemplo breve: tras un fallo, reintentar esperando 0,1, 0,2, 0,4, 0,8 y 1,6 segundos suma 3,1 segundos en total, y repartir esas esperas evita que todos los clientes lleguen a la vez.

Cuesta porque los reintentos mal hechos empeoran las caídas, y porque hay que combinarlos con idempotencia. Conecta con Idempotencia, Manejo de fallos y Servicios.

### B71-C19 — Pruebas de contrato

La pregunta es cómo saber que dos piezas siguen entendiéndose sin ejecutarlas juntas. Una prueba de contrato comprueba que un proveedor cumple lo que prometió y que un consumidor solo exige lo que está prometido.

La idea central es poner el contrato como árbitro. El consumidor escribe ejemplos de lo que espera, el proveedor los ejecuta contra su código, y si algo se rompe se detecta antes de publicar. Un ejemplo breve: un ejemplo que dice «para la entrada de tres réplicas, la respuesta contiene una lista de tres números» se convierte en prueba automática.

Cuesta mantener los ejemplos actualizados y decidir cuánto especificar. Demasiado detalle vuelve frágil la prueba. Conecta con Contratos, Contratos de API y versionado y Deuda técnica y migraciones.

### B71-C20 — Manejo de fallos

La pregunta es qué debe hacer el sistema cuando algo sale mal, y cómo enterarse. El manejo de fallos incluye clasificar errores, decidir si se reintenta, se degrada o se aborta, y dejar rastros útiles.

La idea central es distinguir fallos transitorios, que pasan solos, de permanentes, que no. Reintentar un permanente solo gasta recursos. Un ejemplo breve: una conexión caída un instante se reintenta, pero una entrada inválida se rechaza con un mensaje claro.

Cuesta porque el código del camino feliz es fácil y el del camino triste se descuida. Además cuesta registrar sin exponer datos sensibles. Conecta con Patrones de resiliencia, Idempotencia y Seguridad por diseño.

### B71-C21 — Arquitectura reproducible de experimentos

La pregunta es cómo conseguir que otra persona, o tú dentro de un año, obtenga el mismo resultado. Un experimento reproducible fija todo lo que influye: configuración, versión del código, semilla del generador pseudoaleatorio y entorno.

La idea central es tratar el experimento como una función determinista de su configuración. Un ejemplo con números aparece más abajo: con la misma semilla 42, el generador produce los mismos tres números, y una huella de la configuración permite identificar la ejecución.

Cuesta porque hay detalles escondidos, como el orden de procesos paralelos o las versiones de bibliotecas. Conecta con Separación de cálculo, datos y presentación, con ADR y con las clases de simulación de bloques posteriores.

### B71-C22 — ADR y trade-offs

La pregunta es cómo decidir cuando toda opción sacrifica algo. Un trade-off, compromiso o intercambio, es una situación donde mejorar una cualidad empeora otra. Más rapidez puede costar menos consistencia, y más seguridad puede costar comodidad.

La idea central es que no existe la mejor arquitectura, existe la más adecuada para unos requisitos. Un ejemplo breve: elegir lecturas rápidas con consistencia eventual y dejarlo escrito con su coste y la señal que obligaría a revisar la decisión.

Cuesta comparar opciones con criterios explícitos y no con gustos. Conecta con ADR, Requisitos y Consistencia.

### B71-C23 — Deuda técnica y migraciones

La pregunta es qué hacer con las decisiones que ayer eran razonables y hoy estorban. La deuda técnica es el coste futuro de haber elegido una solución rápida. Como una deuda financiera, genera intereses: cada cambio posterior cuesta algo más.

La idea central es que la deuda no es mala por sí misma, puede ser una buena inversión, pero debe ser visible y tener un plan. Las migraciones son los procesos para pasar de un diseño a otro sin parar el sistema, por ejemplo avanzando por etapas pequeñas y reversibles.

Cuesta tener el valor de dedicar tiempo a lo que no se ve. Un ejemplo breve: sustituir un módulo por otro manteniendo ambos un tiempo y comparando resultados. Conecta con ADR, Versionado y Pruebas de contrato.

### B71-C24 — Evaluación de seguridad por diseño

La pregunta es cómo incorporar la seguridad desde el plano y no como un parche final. Seguridad por diseño significa pensar desde el principio qué se protege, de qué amenazas y con qué límites.

La idea central es aplicar principios sencillos: dar a cada pieza solo los permisos que necesita, validar toda entrada en las fronteras, no guardar datos sensibles si no hace falta y registrar lo suficiente para auditar. Un ejemplo breve: un servicio de informes con permiso de solo lectura no puede borrar datos aunque se vea comprometido.

Cuesta porque la seguridad compite con la comodidad y no se nota cuando funciona. En este programa se trabaja con datos sintéticos, sin credenciales ni conexiones a operadores o bancos. Conecta con Requisitos, Manejo de fallos y Contratos.

## Conceptos clave paso a paso

Esta sección retoma las ideas que sostienen todo el bloque y las explica con calma, una por una, de la intuición a la definición y de ahí al error típico.

### Qué es un componente y qué es una frontera

Un componente es una pieza con una responsabilidad clara. Una frontera es la línea que separa lo que está dentro del componente de lo que está fuera. Piensa en la puerta de una tienda: dentro hay mostrador, almacén y caja; fuera, la calle. Quien entra no necesita saber cómo se organiza el almacén. Solo necesita saber qué puede pedir en el mostrador.

En software, la frontera se materializa en una interfaz. Todo lo que cruza la frontera se convierte en promesa. Todo lo que queda dentro puede cambiarse sin avisar. La habilidad central de un arquitecto es decidir qué queda dentro y qué sale fuera. La analogía tiene un límite: una tienda real tiene una sola puerta, y un componente puede tener varias, cada una con su contrato.

### Acoplamiento y cohesión

El acoplamiento es la medida de cuánto necesita un componente saber de otros. La cohesión es la medida de cuánto tienen en común las partes de un mismo componente. Queremos poco acoplamiento y mucha cohesión.

Una analogía: un cajón de cocina bien ordenado tiene cubiertos con cubiertos. Eso es cohesión. Un cajón donde conviven pilas, tornillos y servilletas tiene baja cohesión. Y si para abrir el cajón de los cubiertos hay que mover antes otro, hay un acoplamiento molesto. La analogía no capta que el acoplamiento no siempre es malo: algo de dependencia es inevitable, y lo importante es que sea explícita y dirigida.

Para medirlo se usan recuentos del grafo de dependencias. Si llamamos Ca al número de módulos que dependen del nuestro y Ce al número de módulos de los que dependemos, la inestabilidad se define como I = Ce / (Ca + Ce). Un valor cercano a 0 indica un módulo muy usado y poco dependiente, estable. Un valor cercano a 1 indica un módulo que depende de mucho y casi nadie depende de él, fácil de cambiar. Es una guía, no una ley.

### La regla de dependencia

Si dibujamos capas, las flechas «depende de» deben apuntar hacia lo más estable. En el esquema de la primera figura, el dominio queda en el centro y no apunta a nadie. Para lograrlo se usa una técnica llamada inversión de dependencias: el dominio define una interfaz que dice qué necesita, por ejemplo «guardar un resultado», y la infraestructura la implementa. Así, la flecha de código apunta al dominio aunque en tiempo de ejecución el dominio acabe usando la base de datos.

El error típico es creer que esto es un lujo. En un script de diez líneas lo es. En un sistema que sobrevivirá cinco años, es lo que permite probar el cálculo sin tener una base de datos instalada.

### Síncrono y asíncrono

Una llamada síncrona es como una llamada telefónica: preguntas y esperas la respuesta en línea. Una comunicación asíncrona es como una carta: la envías y sigues con lo tuyo, y la respuesta llega cuando llegue. Lo síncrono es simple de entender y acopla en el tiempo, porque ambos deben estar disponibles a la vez. Lo asíncrono desacopla, pero complica el razonamiento: ya no hay un único hilo de ejecución que seguir.

La analogía falla en algo importante: una carta puede perderse o llegar duplicada, y en los sistemas reales conviene suponer ambas cosas. De ahí nace la necesidad de idempotencia.

### Comandos, eventos y consultas

Son tres tipos de mensaje. Un comando es una petición: «registra este experimento». Puede ser rechazado. Un evento es un hecho: «experimento registrado». Ya ocurrió y no se rechaza. Una consulta es una pregunta: «¿cuántos experimentos hay?». No cambia nada.

Distinguirlos aclara nombres y responsabilidades. Los comandos se nombran en imperativo y los eventos en pasado. Una confusión muy común es publicar como evento algo que en realidad es una orden disfrazada, esperando que alguien la obedezca.

### Disponibilidad y redundancia

La disponibilidad es la fracción de tiempo en que el sistema funciona. Si un sistema tiene disponibilidad a, y depende de dos piezas en serie con esa misma disponibilidad, la disponibilidad conjunta es a por a, porque ambas deben funcionar. Con piezas en paralelo, de las que basta una, la caída conjunta es el producto de las caídas: 1 menos (1 menos a) al cuadrado.

Esta aritmética explica dos hechos contraintuitivos. Encadenar muchas dependencias reduce la disponibilidad total aunque cada una sea buena. Y duplicar una pieza la mejora muchísimo, siempre que los fallos sean independientes, lo cual no siempre se cumple. Los números concretos están en los ejemplos guiados.

### Consistencia: fuerte y eventual

Con una sola copia de los datos no hay problema de coincidencia. Con varias copias aparece la pregunta: tras escribir, ¿qué ve quien lee? La consistencia fuerte promete que todos ven lo último. La eventual promete que acabarán viéndolo, sin decir cuándo.

Una analogía: avisas de un cambio de dirección a tus amistades. Algunas lo saben al instante y otras tardan días. Durante ese tiempo, el sistema «amistades» no es consistente, pero converge. La analogía no recoge los conflictos: ¿qué ocurre si dos personas cambian el mismo dato a la vez? Resolverlo exige reglas explícitas, y es una de las partes difíciles del tema.

### Cuórum

Una forma de ajustar la consistencia con varias copias es el cuórum. Con N copias, se exige escribir en W y leer de R. Si R más W es mayor que N, toda lectura incluye al menos una copia con la última escritura. Con N igual a 3, R igual a 2 y W igual a 2, la condición se cumple. Con R igual a 1 y W igual a 1, no. Elegir esos números es elegir entre rapidez y garantía.

### Resiliencia como conjunto de hábitos

La resiliencia no es una pieza mágica sino una colección de hábitos. Poner un plazo máximo a toda espera evita bloqueos eternos. Reintentar con esperas crecientes da tiempo a que el problema pase. Un cortacircuitos deja de llamar a un servicio que está fallando para no saturarlo. Una alternativa degradada, por ejemplo mostrar datos de hace un minuto, mantiene algo de servicio.

Todos estos hábitos tienen un coste y un riesgo. Reintentar sin idempotencia puede duplicar efectos. Un cortacircuitos mal ajustado puede cortar de más. Por eso se estudian juntos y se prueban inyectando fallos a propósito.

### Reproducibilidad

Un resultado es reproducible si, con los mismos insumos, se obtiene lo mismo. En simulación con números pseudoaleatorios, los insumos incluyen la semilla. Un generador pseudoaleatorio es una fórmula determinista: con la misma semilla produce siempre la misma secuencia. Eso es una ventaja científica, porque permite repetir exactamente un experimento.

La arquitectura contribuye guardando la configuración completa, la versión del código y el entorno, y calculando una huella de todo ello. Así, dos ejecuciones con la misma huella deben dar lo mismo, y si no, hay algo oculto que descubrir.

### Seguridad por diseño

Se apoya en unos pocos principios. El mínimo privilegio da a cada pieza solo lo que necesita. La defensa en profundidad pone varias barreras, de modo que un fallo no abra todo. La validación en fronteras trata toda entrada externa como no fiable. Y la minimización de datos evita guardar lo que no hace falta. Ningún principio sustituye a un análisis de amenazas, que pregunta qué podría salir mal y quién tendría interés en provocarlo.

## Ejemplos guiados

Los números de los ejemplos numéricos se comprobaron ejecutando código. Sigue cada paso con papel y compara.

### Ejemplo 1: disponibilidad en serie y en paralelo

Una pieza tiene disponibilidad de 0,999, es decir, funciona el 99,9 % del tiempo. Un año tiene 365 por 24, o sea 8.760 horas. La caída esperada es 8.760 por 0,001, que da 8,76 horas al año, unos 525,6 minutos.

Si una petición necesita dos piezas así, ambas en serie, la disponibilidad conjunta es 0,999 por 0,999, que vale 0,998001. Con tres piezas queda 0,997003 aproximadamente, y la caída anual esperada sube a unos 1.575 minutos, más de 26 horas. Cada dependencia añadida resta.

Ahora duplicamos una pieza en paralelo, de modo que basta con que una funcione. La probabilidad de que ambas fallen a la vez es 0,001 por 0,001, es decir, 0,000001. La disponibilidad pasa a 0,999999. Esa mejora supone fallos independientes; si ambas copias comparten una misma causa, como el mismo centro de datos, la cuenta es optimista.

```python
a = 0.999
print(a*a, a**3, 1-(1-a)**2)
print(365*24*(1-a), 365*24*60*(1-a))
```

### Ejemplo 2: idempotencia con reintentos

Simulamos mil operaciones ficticias que suman diez unidades cada una. En cada intento, la respuesta se pierde con probabilidad 0,3 y entonces el cliente repite. Usamos una semilla fija, 7, para poder repetir el experimento.

Sin clave de idempotencia, cada repetición se aplica de nuevo. El resultado de la ejecución fue de 1.490 aplicaciones y un total de 14.900 unidades, casi un cincuenta por ciento más de lo debido. Con clave, el sistema recuerda las órdenes ya procesadas y descarta las repetidas: resultaron 1.000 aplicaciones y 10.000 unidades, justo lo esperado.

Una comprobación de sentido común: si cada intento se pierde con probabilidad 0,3, el número medio de intentos por operación es 1 dividido entre 0,7, que es 1,43. Con mil operaciones, unas 1.430 aplicaciones sin protección. La simulación dio 1.490, razonablemente cerca para una muestra de mil. La lección es que el error no es raro ni pequeño.

```python
import random
random.seed(7)
def run(idem, n=1000, p=0.3):
    total, vistos, aplicadas = 0, set(), 0
    for i in range(n):
        clave = f"op{i}"
        while True:
            if not idem or clave not in vistos:
                total += 10; aplicadas += 1
                vistos.add(clave)
            if random.random() > p:
                break
    return total, aplicadas
print(run(False), run(True))
```

### Ejemplo 3: reintentos con espera creciente

Un cliente reintenta cinco veces tras un fallo, doblando la espera cada vez a partir de 0,1 segundos. Las esperas son 0,1, 0,2, 0,4, 0,8 y 1,6 segundos. Su suma es 3,1 segundos. Eso significa que, en el peor caso, el cliente invierte algo más de tres segundos antes de rendirse, y ese dato debe caber en el plazo total que se haya prometido a quien llama.

Para ver el beneficio, imagina que cien clientes fallan a la vez. Con espera fija de 0,1 segundos, los cien vuelven a la vez cada vez. Con espera creciente, cada ronda llega más espaciada. Y si además se añade un poco de aleatoriedad a cada espera, los clientes se reparten en el tiempo y no vuelven a chocar.

### Ejemplo 4: inestabilidad de módulos

Tomamos tres módulos ficticios. El módulo A recibe una dependencia entrante y emite tres: Ca igual a 1 y Ce igual a 3. Su inestabilidad es 3 entre 4, es decir, 0,75. El módulo B recibe tres y emite una: 1 entre 4, igual a 0,25. El módulo C no recibe ninguna y emite cuatro: 4 entre 4, igual a 1.

Leído con criterio, B es el más estable, así que debería contener lo que cambia poco, como las reglas del dominio. C es el más inestable, y conviene que sea algo fácil de reemplazar, como una pantalla. El principio de dependencias estables dice que un módulo debe depender de otros más estables que él. Si B dependiera de C, la flecha iría hacia lo inestable y habría que revisar el diseño.

### Ejemplo 5: reproducir una ejecución

Con la configuración `{"semilla": 42, "n": 1000, "version": "1.2"}` ordenada por claves y convertida en texto, una función de huella SHA-256 produce un valor cuyos primeros doce caracteres son 16ebd0dbe659. Con la semilla 42, el generador estándar de Python entrega 0,6394, 0,025 y 0,275 redondeados a cuatro decimales, y los entrega idénticos si se reinicia la semilla.

La lección es doble. Primero, la reproducibilidad es posible porque el generador es determinista. Segundo, la huella permite etiquetar cada resultado con exactamente lo que lo produjo. Si cambia un solo carácter de la configuración, la huella cambia por completo, y esa diferencia visible es la alarma que buscamos.

### Ejemplo 6: un caso de análisis sobre decisiones

Un equipo de tres personas debe construir un panel que muestre resultados de simulaciones. Opción uno: un monolito modular. Opción dos: tres servicios separados. Analicemos con criterios explícitos. Tamaño del equipo: tres personas difícilmente mantienen tres servicios con sus despliegues. Necesidad de escalar: el cálculo es pesado pero ocasional. Coste operativo: los servicios añaden redes, versiones y fallos parciales.

Una conclusión razonable es empezar con un monolito modular, dejando el cálculo detrás de una interfaz clara. Se anota en un ADR con la señal de revisión: «si el cálculo necesita escalar de forma independiente, extraer ese módulo como servicio». El valor no está en acertar de una vez, sino en que la decisión sea explícita, razonada y reversible.

## Errores frecuentes y malentendidos

**«Más servicios es mejor arquitectura.»** No. Dividir en servicios compra independencia a cambio de red, versiones y fallos parciales. Para equipos pequeños, un monolito modular suele ser más sensato.

**«Una arquitectura se elige una vez y ya.»** No. Evoluciona con los requisitos. Lo sano es decidir con razones escritas y revisar cuando cambian las condiciones.

**«Capas significa tener muchas carpetas.»** Las carpetas no hacen capas. Lo que hace una capa es la dirección de las dependencias. Un proyecto con cuatro carpetas donde todo se importa con todo no tiene capas.

**«La idempotencia es lo mismo que no tener efectos.»** Una operación idempotente sí tiene efecto, pero aplicarla varias veces equivale a aplicarla una. Poner un valor es idempotente. Sumar uno no lo es.

**«Si lo escribo como evento, ya está desacoplado.»** Un evento mal diseñado puede acoplar más que una llamada directa, porque obliga a todos a conocer su estructura interna. El desacoplamiento exige contratos de eventos cuidados.

**«Consistencia eventual es consistencia que falla.»** No. Es una promesa precisa: si cesan los cambios, las copias convergen. Puede ser una elección excelente para ciertas lecturas e inaceptable para otras.

**«Reintentar siempre ayuda.»** Reintentar un fallo permanente solo gasta recursos, y reintentar sin idempotencia puede duplicar efectos. Además, reintentos simultáneos pueden hundir un servicio que ya está débil.

**«Los requisitos no funcionales se añaden al final.»** Son los que más condicionan la estructura. Pedir tiempos, disponibilidad y seguridad tarde obliga a reconstruir.

**«La deuda técnica es siempre un fallo.»** A veces es una decisión consciente y rentable. El problema es la deuda invisible, sin dueño y sin plan.

**«Un ADR es un trámite.»** Un ADR vacío es trámite. Uno útil recoge alternativas descartadas y consecuencias incómodas, que es exactamente lo que se olvida.

**«La seguridad se añade con un producto.»** La seguridad nace de decisiones de diseño: permisos mínimos, validación en fronteras y poca información guardada. Un producto puede ayudar, pero no la sustituye.

**«Reproducible quiere decir que lo puedo ejecutar otra vez.»** Quiere decir que otra persona, con los mismos insumos, obtiene lo mismo. Eso exige fijar semilla, versiones y configuración, y no solo repetir el comando.

## Glosario bilingüe

- **Arquitectura de software** (*software architecture*): conjunto de decisiones estructurales difíciles de cambiar sobre piezas, responsabilidades y comunicación.
- **Dominio** (*domain*): área de conocimiento del problema, con su vocabulario y sus reglas.
- **Capa** (*layer*): nivel con una responsabilidad concreta dentro de la estructura de un programa.
- **API** (*application programming interface*): interfaz de programación; superficie visible y prometida de un componente.
- **Contrato** (*contract*): compromiso escrito sobre entradas, salidas y errores entre dos piezas.
- **Monolito modular** (*modular monolith*): un único programa desplegable con módulos de límites claros.
- **Servicio** (*service*): componente independiente que se despliega y se llama por red.
- **Evento** (*event*): hecho ya ocurrido y registrado.
- **Comando** (*command*): petición de cambio, que puede ser rechazada.
- **Consulta** (*query*): pregunta que no modifica el estado.
- **CQRS** (*command query responsibility segregation*): separación de modelos de escritura y de lectura.
- **Idempotencia** (*idempotence*): propiedad de una operación cuyo efecto no cambia al repetirla.
- **Clave de idempotencia** (*idempotency key*): identificador único que permite reconocer una orden repetida.
- **ADR** (*architecture decision record*): registro breve de una decisión, sus alternativas y consecuencias.
- **Requisito funcional** (*functional requirement*): lo que el sistema debe hacer.
- **Requisito no funcional** (*non-functional requirement*): cualidad exigida, como rendimiento o seguridad.
- **Límite de contexto** (*bounded context*): frontera dentro de la cual un modelo tiene significado único.
- **Versionado** (*versioning*): práctica de etiquetar versiones de un contrato.
- **Acoplamiento** (*coupling*): grado de dependencia entre módulos.
- **Cohesión** (*cohesion*): grado de relación entre las partes de un módulo.
- **Consistencia eventual** (*eventual consistency*): garantía de que las copias coincidirán si cesan los cambios.
- **Cuórum** (*quorum*): número mínimo de copias que deben participar en una lectura o escritura.
- **Resiliencia** (*resilience*): capacidad de seguir funcionando ante fallos.
- **Reintento con espera creciente** (*exponential backoff*): repetir un intento aumentando la espera cada vez.
- **Cortacircuitos** (*circuit breaker*): mecanismo que deja de llamar a algo que está fallando.
- **Prueba de contrato** (*contract test*): prueba que verifica el cumplimiento de un contrato.
- **Deuda técnica** (*technical debt*): coste futuro de una solución rápida.
- **Migración** (*migration*): paso controlado de un diseño o formato a otro.
- **Reproducibilidad** (*reproducibility*): obtener lo mismo con los mismos insumos.
- **Semilla** (*seed*): valor inicial de un generador pseudoaleatorio.
- **Mínimo privilegio** (*least privilege*): dar a cada pieza solo los permisos necesarios.
- **Compromiso** (*trade-off*): mejora de una cualidad a costa de otra.

## Al terminar podrás

- Explicar con tus palabras qué es la arquitectura de software y por qué se decide con razones escritas.
- Identificar el dominio de un problema y nombrar sus términos con el idioma de los expertos.
- Dibujar un sistema en capas y comprobar la dirección de sus dependencias.
- Distinguir una API de un contrato y escribir las precondiciones y postcondiciones de una operación.
- Comparar un monolito modular con una solución de servicios según equipo, escala y coste operativo.
- Diferenciar comando, evento y consulta, y explicar para qué sirve CQRS.
- Diseñar una operación idempotente con una clave y razonar sobre qué ocurre con los reintentos.
- Calcular la disponibilidad de piezas en serie y en paralelo, y la caída anual esperada.
- Explicar la consistencia eventual y usar la condición de cuórum con números pequeños.
- Escribir un ADR honesto, con alternativas y consecuencias.
- Calcular la inestabilidad de un módulo a partir de sus dependencias.
- Diseñar un experimento reproducible con semilla, configuración y huella.
- Aplicar principios de seguridad por diseño y reconocer los límites del enfoque.

## El hilo entre las clases

Las veinticuatro clases forman una historia con cuatro actos. En el primero se aprende a **mirar el problema**: los requisitos dicen qué calidad se pide, el dominio dice de qué trata y los límites de contexto dicen dónde acaba cada modelo. Sin ese acto, todo diseño es adivinación.

En el segundo se aprende a **dividir**. Las capas separan responsabilidades dentro de un programa. El monolito modular lleva esa idea al sistema entero sin repartirlo por la red. Los servicios dan el paso adicional de separar el despliegue. La regla de dependencia y el diseño modular aportan los criterios para decidir bien en cada paso.

En el tercero se aprende a **comunicar**. Las APIs y los contratos fijan qué se promete. El versionado y las pruebas de contrato mantienen la promesa viva cuando todo cambia. Los eventos ofrecen otra forma de comunicar, y CQRS explica por qué a veces conviene separar escribir de leer.

En el cuarto se aprende a **sobrevivir y decidir**. La idempotencia, la consistencia, la resiliencia y el manejo de fallos aceptan que la red falla. Los ADR y los trade-offs enseñan a registrar las decisiones. La deuda técnica y las migraciones enseñan a corregir el rumbo sin parar. La seguridad por diseño y la arquitectura reproducible de experimentos cierran el círculo, porque recuerdan que un sistema debe ser digno de confianza y, en ciencia, repetible.

Hay también conexiones transversales. La idempotencia y los eventos se llaman la una a la otra: como los eventos pueden llegar duplicados, las operaciones deben tolerarlo. CQRS y la consistencia eventual van de la mano: separar lecturas introduce retrasos que hay que aceptar. Los contratos atraviesan todo: de un contrato mal definido nacen casi todos los problemas de integración. Y los ADR recorren el bloque entero, porque casi cada clase culmina en una decisión que merece quedar por escrito.

Un ejercicio útil es elegir un sistema pequeño, por ejemplo un laboratorio de simulación, y recorrer los cuatro actos con él: pedir requisitos, delimitar el dominio, dividir en capas, definir un contrato, preguntar qué falla y anotar tres decisiones. Al terminar tendrás un esbozo completo.

## Debates abiertos y límites

La arquitectura de software es un campo de práctica más que de teoremas. Por eso hay muchas preguntas sin respuesta única.

**Monolito frente a microservicios.** Equipos con gran experiencia defienden posturas opuestas. Lo prudente es entender que la respuesta depende del tamaño del equipo, de la madurez operativa y del ritmo de cambio. Cualquier cifra concreta sobre «cuándo conviene dividir» debe tomarse como regla de bolsillo, no como ley.

**Cuánta arquitectura anticipar.** Diseñar de más cuesta tiempo y rigidez. Diseñar de menos acumula deuda. No hay fórmula; la guía habitual es posponer las decisiones difíciles de revertir hasta tener información, y mantener reversibles las demás.

**Consistencia frente a disponibilidad.** Cuando falla la comunicación entre copias, hay que elegir entre responder con datos posiblemente viejos o negarse a responder. Es un compromiso real descrito en la literatura de sistemas distribuidos, y qué es preferible depende del caso y del coste de equivocarse. Para detalles formales, conviene consultar fuentes primarias.

**Eventos como fuente de verdad.** Guardar todos los hechos da trazabilidad y flexibilidad, pero complica la evolución de los eventos, las consultas y la eliminación de datos cuando una norma lo exige. Cómo se resuelve depende del contexto legal y de las políticas de cada organización, y debe verificarse en cada caso.

**Medir la calidad de una arquitectura.** Existen métricas, como acoplamiento, cohesión o tiempo de recuperación, pero ninguna sustituye al juicio. Una métrica excelente puede esconder un diseño inútil para el negocio, y una arquitectura incómoda puede ser la correcta.

**Límites del enfoque.** Este bloque enseña a razonar y a justificar, no a construir sistemas de producción. Un sistema real incorpora aspectos que aquí solo se rozan: operación, costes de nube, normativa, equipos y cultura. Además, nada de lo explicado sirve para predecir sorteos genuinamente aleatorios ni se refiere a conectar con operadores o bancos. Los datos de los ejemplos son ficticios, y las cifras de cada ejemplo pertenecen a su caso y no deben extrapolarse.

**Inteligencia artificial en el diseño.** Las herramientas generativas pueden proponer estructuras, pero no conocen tu contexto ni asumen responsabilidad. Úsalas como borrador que se discute, no como árbitro, y deja constancia en un ADR de lo que decidas.

## Cómo estudiar el bloque

Lo más eficaz es estudiar con un proyecto pequeño y propio, como un simulador sencillo con datos inventados, y aplicarle cada clase. La arquitectura se aprende más rápido cuando hay algo concreto que mover de sitio.

**Primera semana: mirar y delimitar.** Lee los requisitos y dominios, y escribe una lista de diez palabras del dominio con su significado. Dibuja el sistema como cajas y flechas. Escribe tres requisitos no funcionales con un número cada uno.

**Segunda y tercera semana: dividir y comunicar.** Organiza el proyecto en capas y comprueba que las flechas apuntan hacia el dominio. Define un contrato para una operación con sus precondiciones y postcondiciones. Escribe tres pruebas que lo comprueben.

**Cuarta semana: fallos.** Para cada flecha del dibujo, escribe qué pasa si falla. Añade una clave de idempotencia a una operación y comprueba con una simulación que las repeticiones no duplican efectos. Calcula la disponibilidad de la cadena de dependencias.

**Quinta semana: decidir y mantener.** Redacta dos ADR, uno sobre una decisión que hayas tomado y otro sobre una que descartaste. Anota una deuda técnica con su coste y su plan. Revisa la seguridad con una lista de permisos mínimos.

**Sexta semana: reproducir.** Fija semilla, configuración y versión, y calcula una huella. Pide a otra persona que reproduzca tu resultado. Si no lo logra, buscar la causa será la mejor lección del bloque.

Algunos consejos generales. Dibuja siempre antes de escribir. Explica cada decisión en una frase, y si no puedes, aún no la has entendido. Cuando algo falle, no lo arregles de inmediato: pregúntate qué contrato se rompió. Y revisa tus ADR después de unos meses: ver cuáles han envejecido bien es un aprendizaje valiosísimo.

Para comprobar tu avance, usa la [autoevaluación del bloque](AUTOEVALUACION.md). Contesta primero por tu cuenta y solo después lee las respuestas. Las preguntas numéricas llevan su verificación con código.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando seas capaz de lo siguiente, sin mirar los apuntes.

- Dibujar de memoria el esquema de capas y explicar por qué las flechas apuntan hacia el dominio.
- Diferenciar un comando, un evento y una consulta con un ejemplo propio de cada uno.
- Escribir el contrato de una operación con precondiciones, postcondiciones y errores.
- Explicar por qué una operación de sumar no es idempotente y cómo convertirla en idempotente.
- Calcular la disponibilidad de dos piezas en serie y en paralelo, y traducirla a horas de caída al año.
- Aplicar la condición de cuórum a un caso con cinco copias.
- Calcular la inestabilidad de un módulo con sus dependencias.
- Redactar un ADR con contexto, decisión, alternativas y consecuencias.
- Describir una migración por etapas pequeñas y reversibles.
- Explicar qué hace reproducible a un experimento y qué lo vuelve irreproducible.
- Reconocer al menos tres principios de seguridad por diseño y su límite.
- Obtener una puntuación sólida en la autoevaluación y explicar en voz alta los errores que cometiste.

Un criterio honesto de cierre incluye también una revisión externa. Por las reglas del proyecto, el bloque no se declara completo sin revisión humana independiente, y sus clases siguen siendo fichas por desarrollar. Dar por cerrado el estudio personal no equivale a dar por completo el material.

## Referencias

Las siguientes obras son clásicos reconocidos del tema. Se citan por título y autoría, sin páginas ni enlaces. Consulta en línea no verificada: comprueba edición y disponibilidad en una fuente primaria o en una biblioteca.

- Martin Fowler, *Patterns of Enterprise Application Architecture*. Catálogo de patrones de organización de aplicaciones; consulta en línea no verificada.
- Eric Evans, *Domain-Driven Design: Tackling Complexity in the Heart of Software*. Origen del trabajo con dominios y límites de contexto; consulta en línea no verificada.
- Robert C. Martin, *Clean Architecture*. Presenta la regla de dependencia y la inestabilidad de módulos; consulta en línea no verificada.
- Martin Kleppmann, *Designing Data-Intensive Applications*. Sobre consistencia, replicación, eventos y tolerancia a fallos; consulta en línea no verificada.
- Michael T. Nygard, *Release It!*. Patrones de resiliencia como el cortacircuitos; consulta en línea no verificada.
- Gregor Hohpe y Bobby Woolf, *Enterprise Integration Patterns*. Patrones de mensajería e integración; consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B70 Impacto social y salud](../B70/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B72 Datos e ingeniería →](../B72/README.md)**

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
