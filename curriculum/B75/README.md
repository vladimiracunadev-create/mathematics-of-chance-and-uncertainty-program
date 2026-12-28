<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 75 — Interfaces educativas

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1151 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1151-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B74 Infraestructura](../B74/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B76 Aprendizaje automático →](../B76/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 75 — Interfaces educativas](../../assets/diagramas/bloques/B75.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Un programa de estudio puede tener las mejores explicaciones del mundo y aun así fallar en el último metro. Ese último metro es la pantalla: el sitio donde la persona abre la página, busca una clase, lee una fórmula, mira un gráfico y decide si sigue o lo deja. Este bloque estudia ese último metro. Se llama «interfaces educativas» y su pregunta central es sencilla: ¿cómo se construye una página web que enseñe bien y que pueda usar cualquier persona?

La respuesta tiene muchas piezas. Está la parte técnica: HTML para la estructura, CSS para la apariencia y JavaScript para el comportamiento. Está la parte humana: la accesibilidad, el idioma, la usabilidad y la forma de organizar la información para que nadie se pierda. Y está la parte de honestidad, que en un programa de aprendizaje pesa mucho: un indicador de progreso no puede prometer más de lo que hay, y un enlace no puede dejar de funcionar el mes que viene.

Verás que casi todo el bloque gira alrededor de una idea: **la interfaz es parte de la pedagogía**. No es un envoltorio. Si el contraste del texto es pobre, hay quien no lo lee. Si la búsqueda no encuentra nada, hay quien no llega a la clase. Si la fórmula es una imagen sin descripción, hay quien no la entiende. Cada decisión de diseño deja entrar a unas personas o las deja fuera.

El bloque tiene veintitrés clases. Las diez primeras recorren los fundamentos: HTML, CSS, JavaScript, accesibilidad, diseño responsive, búsqueda, funcionamiento sin conexión, visualizaciones, internacionalización y evaluación de usabilidad. Las trece siguientes profundizan: arquitectura de información, navegación entre clases y prerrequisitos, búsqueda local con índices, Markdown y fórmulas accesibles, SVG con textos alternativos, contraste y modo oscuro, diseño mobile-first, teclado y lectores de pantalla, impresión y PDF, caché sin conexión opcional, enlaces estables, indicadores de progreso veraces y pruebas de usabilidad y accesibilidad.

La justificación del bloque en el currículo lo resume así: el portal debe convertir la investigación en una experiencia pedagógica accesible. Dicho con más calma, todo lo que se investiga y se escribe en los otros bloques llega a una persona real a través de esta capa. Si esta capa falla, el resto no cuenta.

Una advertencia sobre el estado del trabajo. El temario de las veintitrés clases está revisado, pero **todas están pendientes de desarrollo**: son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Por eso este documento explica qué se estudia y cómo se conecta, pero no debe leerse como una clase terminada ni revisada por una persona ajena al proyecto.

Otra advertencia, esta de método. Aquí no se promete que una interfaz «sea accesible» por seguir una lista. La accesibilidad real se comprueba con personas y con herramientas, y siempre queda algo por mejorar. Verás que el bloque insiste en pruebas, en medir y en reconocer límites.

## Por qué está en ese lugar de la ruta

El bloque B75 tiene un prerrequisito: [B71](../B71/README.md), Arquitectura de software. Tiene sentido. Una interfaz es una pieza de software, y antes de construirla conviene saber cómo se separan las responsabilidades, cómo se organiza un sistema en partes y qué significa que una parte dependa de otra. B71 da ese vocabulario; B75 lo aplica a la pantalla.

Piensa en una cocina de restaurante y en su comedor. La arquitectura de software es el diseño de la cocina: dónde se prepara cada cosa, cómo circulan los pedidos. La interfaz es el comedor: lo que ve y toca el cliente. Una cocina excelente con un comedor incómodo pierde clientes. Un comedor precioso con una cocina caótica también. El bloque B75 se ocupa del comedor, pero parte de entender la cocina.

Hay otra razón para el lugar que ocupa. Los bloques de investigación producen material: explicaciones, datos, gráficos, fórmulas, referencias. Todo eso solo sirve si se puede encontrar, leer y comprobar. B75 es el puente entre «tengo material» y «alguien puede aprender con él». Por eso viene después de haber pensado la arquitectura y antes de cualquier publicación definitiva.

También pesa una razón ética. Este programa se declara de aprendizaje e investigación, abierto a personas con distintos dispositivos, conexiones y capacidades. Si la interfaz exige una pantalla grande, una conexión rápida o un ratón, deja fuera a mucha gente. Estudiar accesibilidad y diseño adaptable aquí no es un lujo, es coherencia con lo que el programa dice ser.

Por último, la ubicación permite cerrar un círculo. Muchas ideas de este bloque se pueden aplicar al propio portal del programa: la navegación entre bloques, el índice de clases, los indicadores de estado, los diagramas con texto alternativo. El bloque no es un tema ajeno: es la mirada crítica sobre la vitrina donde vive todo lo demás.

## Antes de empezar

Para seguir este bloque necesitas dos cosas. La primera es haber entendido, a grandes rasgos, lo que se estudia en [B71](../B71/README.md): qué es una arquitectura, por qué se separan las partes y qué cuesta un cambio mal planificado. La segunda es la curiosidad de mirar una página web como lo que es, un conjunto de piezas con función propia.

No hace falta saber programar con soltura. Los fragmentos de código que aparecen son muy cortos y están pensados para leerse como una receta. Si alguna vez escribiste una línea de HTML o cambiaste un color en una hoja de estilos, vas bien. Si nunca lo hiciste, tampoco pasa nada: cada término técnico se explica la primera vez que aparece.

Te ayudarán tres hábitos. El primero es probar con el teclado: ponte a navegar por cualquier página usando solo la tecla de tabulación y observa qué pasa. El segundo es cambiar el tamaño de la ventana y ver cómo reacciona el contenido. El tercero es leer una página con la pantalla en alto contraste o con una lupa. Cinco minutos de eso enseñan más que una hora de teoría.

Una nota sobre las palabras. En este bloque aparecen siglas del mundo web. HTML es el lenguaje que marca la estructura de una página. CSS es el lenguaje que describe su aspecto. JavaScript es el lenguaje que añade comportamiento. SVG es un formato de imagen basado en texto. PDF es un formato de documento pensado para imprimir y compartir. Verás que se repiten, y el glosario del final reúne todas con su equivalente en inglés.

Una nota sobre las cifras. Cuando aparezcan números, como una razón de contraste o el resultado de una búsqueda, están comprobados con código. Los ejemplos usan documentos y casos ficticios; no hay datos de personas reales ni de servicios reales.

Y una nota de ánimo. La accesibilidad suele presentarse como una montaña de reglas. Aquí se presenta al revés: como una forma de **ser claro con más personas**. Casi todo lo que la mejora, como títulos bien puestos, buen contraste o textos breves, mejora también la experiencia de quien no tiene ninguna dificultad.

## Mapa del bloque

El bloque se organiza en dos fases. La primera, llamada núcleo conceptual, reúne diez clases: HTML, CSS, JavaScript, accesibilidad, diseño responsive, búsqueda, offline, visualizaciones, internacionalización y evaluación de usabilidad. La segunda, llamada profundización y transferencia, reúne trece clases que afinan y aplican lo anterior a casos concretos del portal.

El siguiente diagrama muestra cómo se apoyan unas ideas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  H[HTML] --> C[CSS]
  C --> J[JavaScript]
  H --> A[Accesibilidad]
  C --> R[Responsive]
  J --> B[Búsqueda]
  J --> O[Offline]
  J --> V[Visualizaciones]
  H --> I[Internacionalización]
  A --> U[Evaluación de usabilidad]
  H --> AI[Arquitectura de información]
  AI --> N[Navegación curricular]
  B --> BL[Búsqueda local e índices]
  H --> M[Markdown y fórmulas accesibles]
  V --> S[SVG con textos alternativos]
  C --> CM[Contraste y modo oscuro]
  R --> MF[Mobile-first]
  A --> T[Teclado y lectores de pantalla]
  C --> P[Impresión y PDF]
  O --> CO[Caché offline opcional]
  N --> E[Enlaces estables]
  N --> IP[Indicadores de progreso veraces]
  U --> PU[Pruebas de usabilidad y accesibilidad]
  T --> PU
```

La primera figura es un modelo mental que usaremos en todo el bloque: la interfaz como una pila de capas. En la base está el contenido con su estructura; encima, la presentación; encima, el comportamiento opcional; y, arriba, la resiliencia, es decir, la capacidad de seguir funcionando cuando algo falla. A la derecha aparece una banda vertical que atraviesa todas las capas: la accesibilidad. No es una capa más. Es una propiedad que cada capa debe respetar.

![Pila de capas de una interfaz educativa con la accesibilidad como banda transversal](../../assets/diagrams/B75/01-capas-de-la-interfaz.svg)

Mira el sentido de las flechas pequeñas: cada capa se apoya en la de abajo. Eso significa que si quitas JavaScript, la página debería seguir siendo legible, porque el contenido y la presentación siguen ahí. Esta idea, llamada mejora progresiva, se explica en detalle más adelante. Por ahora quédate con la imagen: primero el contenido, luego las mejoras.

La segunda figura muestra cómo funciona una búsqueda sin servidor, el tema de las clases sobre búsqueda local. A la izquierda hay documentos ficticios con sus palabras. En el centro está el índice invertido: una lista que, para cada palabra, guarda en qué documentos aparece. A la derecha se ven dos consultas y su resultado.

![Esquema de un índice invertido con dos consultas de ejemplo](../../assets/diagrams/B75/02-indice-de-busqueda-local.svg)

Fíjate en que el índice se prepara una vez, antes de que nadie busque. Después, cada consulta solo mira el índice y combina listas, sin releer todos los documentos. Esa es la clave de que una búsqueda pueda ser rápida incluso en una página estática. Volveremos sobre ello en los ejemplos guiados, con cifras comprobadas.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B75-C01 — HTML](B75-C01.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C02 — CSS](B75-C02.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C03 — JavaScript](B75-C03.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C04 — Accesibilidad](B75-C04.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C05 — Diseño responsive](B75-C05.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C06 — Búsqueda](B75-C06.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C07 — Offline](B75-C07.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C08 — Visualizaciones](B75-C08.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C09 — Internacionalización](B75-C09.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C10 — Evaluación de usabilidad](B75-C10.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C11 — Arquitectura de información](B75-C11.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C12 — Navegación curricular y prerrequisitos](B75-C12.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C13 — Búsqueda local e índices](B75-C13.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C14 — Markdown y fórmulas accesibles](B75-C14.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C15 — SVG con textos alternativos](B75-C15.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C16 — Contraste y modo oscuro](B75-C16.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C17 — Diseño mobile-first](B75-C17.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C18 — Teclado y lectores de pantalla](B75-C18.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C19 — Impresión y PDF](B75-C19.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C20 — Caché offline opcional](B75-C20.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C21 — Enlaces estables](B75-C21.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C22 — Indicadores de progreso veraces](B75-C22.md) | 📝 ficha (por desarrollar) | B71 |
| [B75-C23 — Pruebas de usabilidad y accesibilidad](B75-C23.md) | 📝 ficha (por desarrollar) | B71 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción responde a la pregunta que plantea la clase, explica su idea central, da un ejemplo breve, señala lo que suele costar y dice con qué otras clases conecta. Todas las clases de este bloque son temario revisado con desarrollo pendiente; no hay ninguna clase terminada.

### B75-C01 — HTML

La pregunta es qué significa «estructurar» una página. HTML es el lenguaje que le dice al navegador qué es cada trozo del contenido: esto es un título, esto es una lista, esto es un enlace, esto es una tabla. La idea central es que las etiquetas expresan **significado**, no solo aspecto. Una etiqueta de título de segundo nivel dice «aquí empieza una sección», y eso lo entienden el navegador, los buscadores y los lectores de pantalla.

Un ejemplo breve: una persona que usa un lector de pantalla puede saltar de título en título para ver el esquema de una página, igual que tú recorres un índice con la vista. Si todos los títulos son texto grande sin etiqueta de título, ese salto no existe.

Lo que más cuesta es resistir la tentación de elegir etiquetas por cómo se ven. El aspecto es tarea de CSS; el HTML responde a «qué es esto». La clase conecta con CSS, que viste esa estructura, con accesibilidad, que se apoya en el significado de las etiquetas, y con arquitectura de información, que decide cómo se agrupa el contenido.

### B75-C02 — CSS

La pregunta es cómo se controla el aspecto sin tocar el contenido. CSS son las reglas que dicen qué tipo de letra, qué colores, qué márgenes y qué disposición tiene cada elemento. La idea central es la separación: el contenido vive en HTML y la apariencia en una hoja de estilos aparte. Así se puede cambiar el diseño entero sin reescribir un solo texto.

Un ejemplo: con una sola regla se puede subir el tamaño de letra de todo el portal o cambiar el color de los enlaces. Sin esa separación habría que editar cada página a mano.

Lo que cuesta es entender la cascada, es decir, qué regla gana cuando dos se contradicen, y el modelo de caja, que explica cómo se suman contenido, relleno, borde y margen. Se conecta con responsive, que usa CSS para adaptar la disposición, con contraste y modo oscuro, y con impresión, porque una hoja de estilos puede cambiar el aspecto al imprimir.

### B75-C03 — JavaScript

La pregunta es qué se gana cuando la página puede reaccionar a lo que haces. JavaScript es el lenguaje que permite que algo ocurra al pulsar un botón, escribir en un cuadro o desplazarse por el texto. La idea central es que debe ser una **mejora**, no un requisito para leer. Una página de estudio que se queda en blanco si el script falla es frágil.

Un ejemplo: un cuadro de búsqueda que filtra la lista de clases mientras escribes. Si el script no carga, la lista completa sigue ahí y se puede recorrer a mano.

Cuesta distinguir qué merece un script y qué se resuelve mejor con HTML o CSS puros. Muchas cosas que se hacían con código, como desplegar un detalle, ya tienen una etiqueta nativa más accesible. La clase conecta con búsqueda, con offline, con visualizaciones y con el teclado, porque cada componente interactivo debe poder manejarse sin ratón.

### B75-C04 — Accesibilidad

La pregunta es quién queda fuera de tu página y por qué. La accesibilidad es la cualidad de que personas con distintas capacidades puedan percibir, entender, navegar e interactuar con el contenido. La idea central son cuatro principios que aparecen en las pautas del W3C: que el contenido sea perceptible, operable, comprensible y robusto.

Un ejemplo: una imagen sin descripción es invisible para quien no la ve, y un vídeo sin subtítulos es inaudible para quien no oye. Añadir un texto alternativo o subtítulos resuelve el problema en una línea de trabajo.

Lo que cuesta es que la accesibilidad no se «añade al final»: se diseña desde el principio. También cuesta aceptar que cumplir una lista no garantiza que la experiencia sea buena. Conecta con casi todas las demás clases del bloque, porque es la banda transversal de la primera figura.

### B75-C05 — Diseño responsive

La pregunta es cómo hacer que una misma página sirva en un móvil, una tableta y un ordenador. Diseño responsive significa que la disposición se adapta al ancho disponible en lugar de fijar un tamaño único. La idea central es la flexibilidad: columnas que se apilan, imágenes que se reducen, texto que respeta un ancho de lectura cómodo.

Un ejemplo: una tabla de tres columnas puede mostrarse completa en una pantalla ancha y convertirse en tarjetas apiladas en una estrecha, sin cambiar los datos.

Cuesta renunciar a controlar cada píxel y confiar en medidas relativas. Se conecta con mobile-first, que invierte el orden de diseño, con CSS, que es la herramienta, y con impresión, que es otro «tamaño de pantalla» más.

### B75-C06 — Búsqueda

La pregunta es cómo ayuda una interfaz a encontrar una clase entre cientos. Una búsqueda convierte lo que la persona escribe en una lista de resultados útiles. La idea central es que buscar no es solo «encontrar la palabra»: importan el orden de los resultados, el tratamiento de acentos y mayúsculas y qué se muestra cuando no hay nada.

Un ejemplo: quien escribe «fraccion» sin tilde espera encontrar «fracción». Una búsqueda que lo ignora parece rota aunque técnicamente funcione.

Cuesta imaginar las formas en que la gente escribe, con faltas, con sinónimos o con términos que el autor nunca usó. Conecta con búsqueda local e índices, que explica el mecanismo, con arquitectura de información y con internacionalización, porque cada idioma trata los acentos de forma distinta.

### B75-C07 — Offline

La pregunta es qué ocurre cuando se corta la conexión. Offline significa que parte del contenido se puede leer sin red, porque el navegador lo guardó antes. La idea central es que estudiar no debería depender de tener buena señal en cada momento: en un tren o en una zona con cobertura débil, una página guardada sigue siendo útil.

Un ejemplo: tras visitar una clase, el navegador guarda su texto y sus figuras. Al volver sin conexión, se abre desde esa copia.

Cuesta porque guardar copias plantea otro problema: que la copia quede desactualizada. Hay que decidir cuándo se renueva y cómo se avisa. Se conecta con la clase de caché offline opcional, que desarrolla la técnica, y con enlaces estables, porque una copia guardada necesita direcciones que no cambien.

### B75-C08 — Visualizaciones

La pregunta es cuándo un gráfico explica y cuándo confunde. Una visualización convierte datos o relaciones en una imagen que se puede leer de un vistazo. La idea central es que el gráfico debe responder a una pregunta concreta y que cada decisión, como el eje, el color o la escala, cambia lo que la persona entiende.

Un ejemplo: un gráfico de barras con el eje vertical cortado exagera las diferencias, y la misma cifra parece muy distinta según dónde empiece el eje.

Cuesta acordarse de que el gráfico también debe ser accesible: no depender solo del color y acompañarse de una descripción en texto. Conecta con SVG con textos alternativos, con contraste y modo oscuro y con indicadores de progreso veraces, que son una visualización especialmente sensible a la honestidad.

### B75-C09 — Internacionalización

La pregunta es qué hay que preparar para que la interfaz funcione en otros idiomas y costumbres. Internacionalización es diseñar de modo que adaptar la página no obligue a rehacerla. La idea central es separar el texto del código, declarar el idioma de cada página y no suponer nada sobre formatos de fecha, número o dirección de lectura.

Un ejemplo: en español la coma separa los decimales y en inglés lo hace el punto. Un mismo número se escribe distinto, y una interfaz que ignora eso confunde a una parte de su público.

Cuesta porque los textos cambian de longitud: lo que cabe en un botón en un idioma puede desbordar en otro. Se conecta con HTML, por la declaración del idioma, con búsqueda, por el trato de acentos, y con Markdown y fórmulas accesibles, donde la notación matemática también tiene variantes.

### B75-C10 — Evaluación de usabilidad

La pregunta es cómo saber si la interfaz funciona de verdad, y no solo si a su autor le gusta. Evaluar usabilidad es observar a personas haciendo tareas reales y medir si lo logran, cuánto tardan y dónde se atascan. La idea central es que las opiniones del diseñador valen menos que la observación de uso.

Un ejemplo: pedir a alguien que encuentre una clase concreta y anotar cuántos intentos necesita. Si cinco personas se pierden en el mismo punto, ese punto es el problema.

Cuesta la humildad de ver a alguien fallar con algo que uno creía claro, y resistir la tentación de explicarle cómo se usa. Conecta con pruebas de usabilidad y accesibilidad, que lo lleva a la práctica, y con arquitectura de información, cuyos fallos suelen aparecer ahí.

### B75-C11 — Arquitectura de información

La pregunta es cómo se organiza el contenido para que cada cosa esté donde se espera. Arquitectura de información es el diseño de las categorías, las etiquetas, las jerarquías y las rutas por las que alguien llega a lo que busca. La idea central es que organizar bien es decidir **qué agrupar, cómo llamarlo y en qué orden mostrarlo**.

Un ejemplo: un programa con cientos de clases puede agruparse en bloques, estos en fases y estas en rutas. Cada nivel es un lugar donde alguien puede orientarse.

Cuesta porque la gente piensa de forma distinta y los nombres que parecen obvios para quien escribe no lo son para quien llega. Se conecta con navegación curricular, que la aplica al currículo, con búsqueda, que es la otra vía de acceso, y con HTML, que expresa la jerarquía.

### B75-C12 — Navegación curricular y prerrequisitos

La pregunta es cómo ayudar a alguien a saber por dónde seguir. En un currículo con dependencias, la navegación debe mostrar qué viene antes, qué viene después y qué se necesita saber. La idea central es que una clase nunca debe aparecer como un callejón sin salida: siempre hay un «anterior», un «siguiente» y un camino de vuelta al índice.

Un ejemplo: este bloque pide como prerrequisito [B71](../B71/README.md). Un enlace claro permite ir a repasarlo sin perder el sitio.

Cuesta equilibrar orientación y libertad: demasiadas restricciones frustran a quien ya sabe, y ninguna desorienta a quien empieza. Conecta con arquitectura de información, con enlaces estables y con indicadores de progreso veraces.

### B75-C13 — Búsqueda local e índices

La pregunta es cómo buscar bien en una página que no tiene servidor. Una búsqueda local se ejecuta en el navegador de la persona, sobre un archivo de índice que viaja con la página. La idea central es el índice invertido: para cada palabra se guarda la lista de documentos donde aparece, de modo que una consulta se reduce a combinar listas.

Un ejemplo: con cuatro documentos ficticios, la palabra «formulario» apunta a los documentos uno y tres. Buscar «formulario» y «etiquetas» es intersectar dos listas cortas.

Cuesta el compromiso de tamaño: un índice más rico pesa más y tarda más en descargarse. También cuesta normalizar el texto, con minúsculas y sin tildes, igual en el índice y en la consulta. Conecta con búsqueda, con offline, porque el índice puede guardarse, y con internacionalización.

### B75-C14 — Markdown y fórmulas accesibles

La pregunta es cómo escribir contenido sencillo y mantenible sin perder accesibilidad. Markdown es una forma de escribir texto con marcas ligeras que luego se convierte en HTML. La idea central es que su sencillez es una ventaja, siempre que se use la estructura con sentido: títulos en orden, listas reales y tablas con encabezados.

Un ejemplo: una fórmula escrita como imagen no se puede leer en voz alta ni ampliar sin pérdida. Una fórmula escrita como texto estructurado, o acompañada de una descripción en palabras, sí.

Cuesta que las fórmulas son una de las zonas más difíciles de la accesibilidad. No existe una solución perfecta para todos los casos, y conviene combinar la notación con una explicación verbal. Conecta con HTML, con SVG con textos alternativos y con internacionalización.

### B75-C15 — SVG con textos alternativos

La pregunta es cómo hacer que una imagen vectorial diga lo que muestra a quien no la ve. SVG es un formato de imagen escrito como texto, que se escala sin perder nitidez. La idea central es que puede llevar dentro un título y una descripción, y que además se acompaña de un texto alternativo en la página.

Un ejemplo: este bloque incluye dos figuras con título y descripción internos, y cada una se explica además en el texto del documento, para que su contenido llegue por más de un canal.

Cuesta escribir una descripción que aporte lo esencial sin repetir cada detalle. Una buena descripción responde a «¿qué quería enseñar esta figura?». Conecta con visualizaciones, con accesibilidad y con contraste.

### B75-C16 — Contraste y modo oscuro

La pregunta es cuándo un texto es lo bastante legible sobre su fondo. El contraste se mide con una razón entre las luminosidades relativas de dos colores. La idea central es que existen umbrales objetivos: las pautas del W3C piden, para texto normal, una razón de al menos 4,5 a 1 en su nivel AA. El modo oscuro es otra paleta que debe cumplir lo mismo.

Un ejemplo: gris medio sobre blanco puede parecer elegante y, sin embargo, quedarse justo en el límite. En los ejemplos guiados se calcula un caso con cifras.

Cuesta porque el modo oscuro no es «invertir colores»: los colores intensos vibran sobre fondos negros y el blanco puro puede cansar. Conecta con CSS, con visualizaciones y con pruebas de accesibilidad.

### B75-C17 — Diseño mobile-first

La pregunta es por dónde empezar a diseñar. Mobile-first significa diseñar primero para la pantalla más pequeña y ampliar después. La idea central es que el móvil obliga a decidir qué es esencial: si cabe en una pantalla estrecha, cabrá en una grande.

Un ejemplo: en el móvil, un menú largo se reduce a lo imprescindible y el resto se agrupa. Al crecer la pantalla se añaden columnas, no al revés.

Cuesta porque muchos equipos diseñan en una pantalla grande y «encogen» después, y entonces el móvil queda como un pariente pobre. También hay que pensar en toques con el dedo, que son menos precisos que un puntero. Conecta con responsive, con teclado y con caché offline, porque en móvil la conexión es menos fiable.

### B75-C18 — Teclado y lectores de pantalla

La pregunta es cómo se usa la página sin ratón o sin ver la pantalla. Mucha gente navega solo con el teclado, y quien usa un lector de pantalla escucha la página en voz sintética. La idea central es que todo lo que se puede hacer con un clic debe poder hacerse con el teclado, con un orden de foco lógico y con un indicador visible de dónde se está.

Un ejemplo: al pulsar la tecla de tabulación, el foco debe pasar por enlaces y botones en el orden en que se leen, sin saltos raros ni trampas.

Cuesta porque los componentes inventados a mano, como un menú desplegable casero, suelen olvidar el teclado. Las etiquetas nativas ya lo traen resuelto. Conecta con HTML, JavaScript y pruebas de accesibilidad.

### B75-C19 — Impresión y PDF

La pregunta es qué pasa cuando alguien quiere llevarse la clase en papel. Imprimir o guardar como PDF es una forma legítima de estudiar. La idea central es que una hoja de estilos para impresión puede ocultar menús, mostrar las direcciones de los enlaces y evitar cortes feos en mitad de una figura.

Un ejemplo: al imprimir, no tiene sentido gastar tinta en barras de navegación. Una regla de impresión las oculta y deja el texto con márgenes cómodos.

Cuesta que el PDF puede perder accesibilidad si no conserva su estructura. Un documento etiquetado es lectura posible; una foto del texto no. Conecta con CSS, con SVG y con accesibilidad.

### B75-C20 — Caché offline opcional

La pregunta es cómo guardar contenido para leerlo sin conexión sin imponerlo a nadie. Un service worker es un pequeño script que el navegador ejecuta aparte y que puede interceptar peticiones y servir copias guardadas. La idea central es la palabra «opcional»: la persona decide si activa el guardado, y la página funciona igual sin él.

Un ejemplo: una lista de seis archivos que pesan, en total, ciento ochenta kilobytes se guarda en una sola operación. Se calcula en los ejemplos guiados.

Cuesta definir una estrategia de renovación. Si guardas todo para siempre, la persona lee versiones viejas. Si no guardas nada, no hay ventaja. Conecta con offline, con enlaces estables y con indicadores de progreso.

### B75-C21 — Enlaces estables

La pregunta es cómo evitar que un enlace deje de funcionar. Un enlace estable es una dirección que sigue apuntando a lo mismo con el paso del tiempo. La idea central es que las direcciones son una promesa: si alguien guarda o cita una clase, debe poder volver a ella.

Un ejemplo: si una clase cambia de nombre pero conserva su identificador, el enlace basado en el identificador sigue vivo, y el basado en el título se rompe.

Cuesta resistirse a reorganizar cuando una estructura mejor aparece. Hay que sopesar el valor de la mejora frente al coste de romper citas. Conecta con navegación curricular, con arquitectura de información y con caché offline.

### B75-C22 — Indicadores de progreso veraces

La pregunta es qué significa un porcentaje de avance y cuándo engaña. Un indicador de progreso resume cuánto se ha hecho. La idea central es la veracidad: debe medir lo que dice medir y no inflarse con cosas que no cuentan. Un programa donde ninguna clase está desarrollada no puede mostrar un «cien por cien» porque la página «se vea completa».

Un ejemplo: este bloque tiene veintitrés clases, ninguna desarrollada. Un indicador veraz diría cero de veintitrés desarrolladas, aunque el temario esté revisado.

Cuesta porque un número bonito motiva, y la tentación de redondear hacia arriba es constante. Cuesta además separar «temario revisado» de «clase desarrollada» y de «revisión humana independiente». Conecta con visualizaciones, por las barras de avance, y con navegación curricular.

### B75-C23 — Pruebas de usabilidad y accesibilidad

La pregunta es cómo comprobar, de manera ordenada, que la interfaz funciona para personas distintas. Estas pruebas combinan herramientas automáticas, que detectan fallos mecánicos como un contraste insuficiente o una imagen sin texto alternativo, con revisión manual y con sesiones con usuarios. La idea central es que ninguna de las tres basta por sí sola.

Un ejemplo: una herramienta puede decirte que una imagen tiene texto alternativo, pero no si ese texto es útil. Eso solo lo juzga una persona.

Cuesta aceptar que las herramientas automáticas cubren solo una parte de los problemas. Conecta con evaluación de usabilidad, con teclado y lectores de pantalla y con contraste, y es la clase donde todo el bloque se pone a prueba.

## Conceptos clave paso a paso

### Estructura, presentación y comportamiento

Una página web hace tres cosas a la vez. Dice qué hay, dice cómo se ve y dice qué hace. Si mezclas las tres, cualquier cambio rompe algo. Si las separas, cada una se puede mejorar por su lado.

Piensa en un libro. El texto es el contenido; la tipografía y los márgenes son la presentación; las pestañas de colores para marcar capítulos son un comportamiento añadido. Puedes leer el libro sin las pestañas. Puedes cambiar la tipografía sin tocar las palabras. Esa independencia es lo que se busca.

La analogía tiene un límite: en un libro impreso nada reacciona a lo que haces, y en la web sí. Por eso conviene tener clara la tercera capa, que es la que más puede salir mal.

### Mejora progresiva

La mejora progresiva es una estrategia: construir primero una versión que funcione con lo mínimo y añadir después las mejoras para quien pueda aprovecharlas. Lo mínimo es HTML bien escrito. Encima va CSS. Encima, JavaScript.

El efecto es una página resistente. Si el script no carga, el contenido se lee. Si la hoja de estilos falla, el texto sigue ordenado por su estructura. Es como una casa con buenos cimientos: aunque se estropee el adorno del tejado, no se cae.

El error contrario es construir todo con scripts y dejar el HTML casi vacío. Entonces cualquier fallo deja la pantalla en blanco, y las herramientas de apoyo no tienen nada que leer.

### Accesibilidad como propiedad, no como adorno

Las pautas de accesibilidad web del W3C organizan sus criterios en torno a cuatro ideas: perceptible, operable, comprensible y robusto. Perceptible significa que la información llega por algún sentido. Operable significa que se puede manejar con distintos medios. Comprensible significa que el contenido y el funcionamiento se entienden. Robusto significa que funciona con tecnologías distintas, incluidas las de apoyo.

Hay niveles de cumplimiento, que en las pautas se llaman A, AA y AAA. Cada criterio pertenece a un nivel, y el objetivo habitual de muchos proyectos es el AA. Los detalles exactos de cada criterio y de la versión vigente deben consultarse en el texto oficial, porque cambian con el tiempo.

Conviene recordar quién se beneficia. Las personas con discapacidad, claro. Pero también quien usa el móvil bajo el sol, quien se rompió el brazo y no puede usar el ratón, quien lee en un idioma que no domina o quien tiene sesenta años y menos vista. La accesibilidad amplía el público, no lo reduce.

### El contraste como número

El contraste se puede medir. Primero se calcula la luminosidad relativa de cada color, un número entre cero, negro, y uno, blanco, que refleja cuánto brilla para el ojo humano. Luego se calcula la razón entre ambas.

La fórmula es: razón igual a la luminosidad del color más claro más 0,05, dividida entre la luminosidad del más oscuro más 0,05. El 0,05 evita dividir entre cero y modela algo de luz ambiental. El resultado va de uno, sin contraste, a veintiuno, negro sobre blanco.

Las pautas piden al menos 4,5 para texto normal y 3 para texto grande, en el nivel AA. Es un umbral objetivo. Sin embargo, pasarlo no garantiza que se lea bien: el tipo de letra, el tamaño y la persona también cuentan. Se usa como mínimo y no como meta.

### Diseño adaptable y medidas relativas

Un diseño adaptable renuncia a medir en píxeles fijos. Usa medidas que dependen del contexto: porcentajes del ancho, unidades que siguen al tamaño de letra y reglas que se activan según el ancho de la pantalla.

La razón de fondo es que no controlas el dispositivo de quien lee. Puede ser un móvil estrecho, una tableta, un monitor enorme o una ventana a medias. Y la persona puede haber aumentado la letra por comodidad. Un diseño que respeta esa elección es un diseño amable.

Una regla práctica es cuidar el ancho de línea. Un renglón demasiado largo cansa porque el ojo se pierde al volver al inicio. Una columna de texto de ancho moderado se lee mejor. No hay un número mágico, pero sí un criterio: si te cuesta seguir la línea, es larga.

### Índice invertido

Un índice invertido es la estructura típica de un buscador. En un libro, el índice alfabético del final te dice en qué páginas aparece cada término. El índice invertido hace exactamente eso con una colección de documentos.

El proceso tiene tres pasos. Primero se parte cada documento en palabras y se normalizan, por ejemplo pasando a minúsculas y quitando tildes. Luego, para cada palabra, se anota la lista de documentos donde aparece. Finalmente, una consulta con varias palabras se resuelve combinando esas listas: la intersección para «esto Y aquello», la unión para «esto O aquello».

Lo importante es lo que no hace: no relee los documentos cada vez. Por eso es rápido. El precio es que hay que construir y descargar el índice, y mantenerlo al día cuando el contenido cambia.

### Honestidad en los indicadores

Un indicador de progreso es una afirmación. Dice «has avanzado tanto». Como toda afirmación, puede ser cierta o falsa. Una barra que se llena al abrir una página, sin que nada se haya aprendido, afirma algo que no es verdad.

Los indicadores veraces separan estados que suelen mezclarse: temario revisado, clase desarrollada, clase revisada por una persona independiente. Cada estado es una promesa distinta. Contarlos juntos infla el número y confunde a quien estudia.

También conviene decir qué **no** mide el indicador. Marcar una clase como vista no significa haberla entendido. Un buen portal lo dice con claridad y no presume de lo que no sabe.

### Pruebas con personas

Las pruebas de usabilidad consisten en pedir a personas reales que hagan tareas concretas mientras observas. No les preguntas si les gusta; miras si pueden. Anotas dónde dudan, dónde se equivocan y qué esperaban encontrar.

Un resultado muy citado en este campo afirma que con unas pocas personas ya aparece la mayor parte de los problemas frecuentes. En los ejemplos guiados se explica la cuenta que hay detrás, con sus supuestos, y por qué no debe tomarse como una ley. Es un modelo aproximado, útil para planificar, no una garantía.

La lección práctica es hacer pruebas pequeñas y repetidas en lugar de una grande al final. Se prueba, se corrige y se vuelve a probar. Así cada ronda encuentra problemas nuevos, porque los anteriores ya no estorban.

## Ejemplos guiados

Los números de los tres primeros ejemplos se han comprobado con código antes de escribirlos. El cuarto es un caso de análisis razonado. Sigue cada paso y compara con tu propio cálculo.

### Ejemplo 1: calcular un contraste

Queremos saber si el gris medio de código `#767676` es suficiente sobre fondo blanco. Primero hay que pasar cada canal de color, rojo, verde y azul, a una escala lineal. Cada canal va de 0 a 255; se divide entre 255 y se corrige con una fórmula que aclara los valores bajos y curva los altos. Después se pondera: el verde pesa mucho más que el azul porque el ojo es más sensible a él. Los pesos son 0,2126 para el rojo, 0,7152 para el verde y 0,0722 para el azul.

Para `#767676`, los tres canales valen lo mismo, y el resultado es una luminosidad relativa de 0,1812. El blanco vale 1. La razón es (1 + 0,05) dividido entre (0,1812 + 0,05), que da 4,54. Supera por poco el umbral de 4,5.

Ahora un gris apenas más claro, `#777777`. Su luminosidad es 0,1845 y la razón baja a 4,48. No llega a 4,5. Una diferencia que el ojo casi no nota separa el cumplimiento del incumplimiento. Eso enseña dos cosas: que el umbral es estricto y que conviene dejar margen en lugar de rozarlo.

Como referencia, el texto `#2b2b2b` sobre el fondo crema `#f7f4ec` que usan las figuras de este programa da 12,88, muy por encima. Y negro sobre blanco da 21, el máximo.

```python
def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
def lum(h):
    r, g, b = (int(h[i:i+2], 16) for i in (1, 3, 5))
    return 0.2126*lin(r) + 0.7152*lin(g) + 0.0722*lin(b)
def razon(a, b):
    x, y = sorted([lum(a), lum(b)], reverse=True)
    return (x + 0.05) / (y + 0.05)
print(round(razon('#767676', '#ffffff'), 2))  # 4.54
```

Un matiz honesto: esta fórmula sigue las pautas del W3C tal como las conocemos, y la versión exacta de la constante de corrección debe verificarse en el texto oficial vigente. El método es el importante.

### Ejemplo 2: una búsqueda con índice invertido

Tomamos cuatro documentos ficticios de seis palabras cada uno. El primero dice «el formulario accesible usa etiquetas claras». El segundo, «el contraste del texto debe ser suficiente». El tercero, «el formulario del portal tiene etiquetas». El cuarto, «la búsqueda local usa un índice».

Construimos el índice. La palabra «formulario» aparece en los documentos 1 y 3. «Etiquetas», también en el 1 y el 3. «Contraste», solo en el 2. «Índice», solo en el 4. «El», en el 1, el 2 y el 3. Al contar, el índice tiene 19 palabras distintas y 25 anotaciones en total, es decir, pares de palabra y documento.

Consulta A: «formulario» y «etiquetas». Se intersectan las listas {1, 3} y {1, 3} y el resultado es {1, 3}. Consulta B: «formulario» o «contraste». Se unen {1, 3} y {2} y sale {1, 2, 3}. Ambos resultados coinciden con la segunda figura.

Observa algo útil. La palabra «el» aparece en tres de cuatro documentos y no ayuda a distinguir nada. Los buscadores suelen tratarla con menos peso o descartarla. Esa es una decisión de diseño con consecuencias: si descartas palabras vacías, ahorras espacio, pero una búsqueda por una frase exacta se vuelve más difícil.

```python
from collections import defaultdict
docs = {1: "el formulario accesible usa etiquetas claras",
        2: "el contraste del texto debe ser suficiente",
        3: "el formulario del portal tiene etiquetas",
        4: "la búsqueda local usa un índice"}
idx = defaultdict(set)
for k, t in docs.items():
    for w in t.split():
        idx[w].add(k)
print(sorted(idx["formulario"] & idx["etiquetas"]))  # [1, 3]
print(sorted(idx["formulario"] | idx["contraste"]))  # [1, 2, 3]
```

### Ejemplo 3: cuántas personas probar

Un resultado muy difundido supone que cada persona que prueba la interfaz encuentra un problema dado con probabilidad p, y que las personas son independientes. Entonces la probabilidad de que al menos una de n personas lo encuentre es uno menos (uno menos p) elevado a n. Con p igual a 0,31, valor que se atribuye a ciertos estudios de Nielsen y Landauer y que debe verificarse en la fuente original, salen estas cifras.

Con una persona, 0,31. Con tres, 0,671. Con cinco, 0,844. Con diez, 0,976. Con quince, 0,996. Fíjate en la forma: al principio cada persona aporta mucho, y después aporta cada vez menos. Pasar de cinco a diez personas mejora mucho menos que pasar de una a cinco.

La lectura útil es que repetir rondas pequeñas rinde más que una ronda enorme. Pero hay límites que no hay que olvidar. Primero, no todos los problemas tienen la misma probabilidad: los raros necesitan más gente. Segundo, la independencia es un supuesto cómodo y no siempre cierto. Tercero, si el grupo no representa a quien usará el portal, la cuenta no sirve de nada. Por eso se presenta como un modelo para planificar, no como una ley.

```python
for n in (1, 3, 5, 10, 15):
    print(n, round(1 - (1 - 0.31) ** n, 3))
```

### Ejemplo 4: un indicador de progreso honesto

Caso de análisis. Un portal muestra una barra con el avance del programa. El bloque B01 tiene veinte clases previstas, de las cuales cinco están desarrolladas. Alguien propone que la barra del bloque marque 25 por ciento, que es cinco entre veinte. Es correcto como proporción de clases desarrolladas, y la cifra es veraz si la etiqueta dice exactamente eso.

Ahora este bloque, B75: veintitrés clases previstas y cero desarrolladas. Alguien propone mostrar 100 por ciento porque «el temario está revisado». Eso mezcla dos estados. El temario revisado es un hecho, pero no es una clase desarrollada. La barra debería decir cero de veintitrés desarrolladas, y puede mostrar aparte, en otro indicador, que las veintitrés fichas están revisadas.

Otra tentación es promediar todo en un solo número. Un 21,7 por ciento global, que saldría de cinco entre veintitrés si se mezclaran bloques, no significaría nada claro, porque el denominador cambia según lo que se cuente. Un indicador veraz fija qué cuenta en el numerador, qué cuenta en el denominador y lo escribe junto al número. Si no puede explicarse en una frase, no está listo.

La verificación aquí es aritmética sencilla: cinco entre veinte es 0,25 y cero entre veintitrés es cero. Lo importante no es la cuenta sino la disciplina de nombrar lo que se mide.

## Errores frecuentes y malentendidos

- **«La accesibilidad es para una minoría».** Beneficia a mucha más gente de la que parece: a quien lee al sol, a quien tiene una lesión temporal, a quien envejece. Además, mejora la experiencia de todos.
- **«Si pasa la herramienta automática, es accesible».** Las herramientas detectan una parte de los fallos y no juzgan si un texto alternativo es útil o si el orden de lectura es lógico. Hacen falta revisión manual y personas.
- **«El texto alternativo debe describir todo».** Debe transmitir lo esencial para el propósito de la imagen. Una descripción interminable cansa tanto como una vacía.
- **«El modo oscuro es invertir los colores».** Es otra paleta, con sus propios contrastes y sus propios problemas, como los colores vibrantes sobre negro puro.
- **«Cumplir el umbral de contraste basta».** El umbral es un mínimo. El tamaño, el tipo de letra y la persona también influyen.
- **«JavaScript lo resuelve todo».** Muchas funciones tienen versión nativa, más ligera y más accesible. El script es una mejora, no el cimiento.
- **«Diseñar para móvil es encoger la web de escritorio».** Es decidir qué importa primero. El resultado de encoger suele ser un móvil incómodo.
- **«Más funciones, mejor interfaz».** Cada función añadida es una cosa más que aprender y que mantener. A menudo, quitar es mejorar.
- **«La búsqueda es solo encontrar la palabra».** Importan los acentos, los sinónimos, el orden de resultados y qué se muestra cuando no hay ninguno.
- **«Un enlace es solo una dirección».** Es una promesa de continuidad. Romperlo castiga a quien citó o guardó la página.
- **«El caché offline siempre es bueno».** Puede dar versiones viejas sin que nadie lo note. Necesita una política de renovación y un aviso claro.
- **«Un indicador de progreso lleno motiva».** Motiva hasta que se descubre que mentía. Entonces cuesta mucho recuperar la confianza.
- **«Con cinco usuarios ya está todo probado».** Es una aproximación basada en supuestos. No cubre problemas raros ni grupos que no estaban en la muestra.
- **«La traducción es la internacionalización».** Traducir es una parte. La internacionalización prepara la interfaz para que traducir y adaptar sea posible sin rehacerla.
- **«Un PDF siempre es accesible».** Solo lo es si conserva estructura, orden de lectura y textos alternativos. Un PDF que es una foto del texto no sirve a un lector de pantalla.
- **«El color basta para comunicar».** Quien no distingue ciertos colores pierde esa información. Hay que apoyarla con texto, forma o etiqueta.

## Glosario bilingüe

- **Accesibilidad / accessibility**: cualidad de poder ser usado por personas con distintas capacidades y en distintos contextos.
- **Arquitectura de información / information architecture**: diseño de la organización, las etiquetas y la navegación de un contenido.
- **Caché / cache**: copia guardada de un recurso para reutilizarla sin pedirlo de nuevo.
- **Contraste / contrast**: diferencia de luminosidad entre un texto y su fondo, medida como razón.
- **CSS / CSS (cascading style sheets)**: lenguaje que describe el aspecto de una página.
- **Diseño responsive / responsive design**: diseño que se adapta al tamaño de la pantalla.
- **Enlace estable / permalink**: dirección que sigue apuntando a lo mismo con el tiempo.
- **Foco / focus**: elemento que recibe la entrada del teclado en un momento dado.
- **HTML / HTML (hypertext markup language)**: lenguaje que marca la estructura de una página.
- **Índice invertido / inverted index**: estructura que asocia cada palabra con los documentos donde aparece.
- **Internacionalización / internationalization**: preparar una interfaz para funcionar en varios idiomas y costumbres.
- **JavaScript / JavaScript**: lenguaje que añade comportamiento a una página.
- **Lector de pantalla / screen reader**: programa que lee en voz alta o en braille el contenido de la pantalla.
- **Luminosidad relativa / relative luminance**: medida del brillo percibido de un color, de cero a uno.
- **Mejora progresiva / progressive enhancement**: estrategia que parte de lo mínimo funcional y añade mejoras.
- **Mobile-first / mobile-first**: diseñar primero para pantallas pequeñas y ampliar después.
- **Modo oscuro / dark mode**: paleta de colores con fondo oscuro y texto claro.
- **Offline / offline**: funcionamiento sin conexión a la red.
- **Service worker / service worker**: script que el navegador ejecuta aparte y que puede servir copias guardadas.
- **SVG / SVG (scalable vector graphics)**: formato de imagen vectorial escrito como texto.
- **Texto alternativo / alternative text**: descripción en texto de una imagen para quien no la ve.
- **Usabilidad / usability**: facilidad con que una persona logra sus objetivos con una interfaz.
- **Viewport / viewport**: área visible de la página en el dispositivo.
- **WCAG / WCAG (web content accessibility guidelines)**: pautas del W3C sobre accesibilidad del contenido web.

## Al terminar podrás

- Explicar por qué estructura, presentación y comportamiento se separan, y qué ventajas tiene esa separación.
- Escribir una estructura HTML con títulos ordenados, listas y tablas con significado.
- Describir cómo una hoja de estilos controla el aspecto y qué problemas evita la cascada bien usada.
- Decidir cuándo un comportamiento merece un script y cuándo basta una etiqueta nativa.
- Enumerar los cuatro principios de accesibilidad de las pautas del W3C y aplicar cada uno a un caso.
- Calcular la razón de contraste de dos colores y compararla con el umbral de 4,5.
- Explicar la diferencia entre un diseño adaptable y uno de ancho fijo, y por qué conviene empezar por la pantalla pequeña.
- Describir cómo funciona un índice invertido y resolver consultas con intersección y unión.
- Decidir qué guardar para uso sin conexión y cómo avisar de que la copia puede estar desactualizada.
- Escribir un texto alternativo útil para una figura y distinguirlo de una descripción excesiva.
- Declarar el idioma de una página y anticipar problemas de formatos y longitudes de texto.
- Proponer una organización de contenido con categorías y etiquetas claras y justificarla.
- Diseñar una navegación con anterior, siguiente y vuelta al índice, y enlaces que no se rompan.
- Formular un indicador de progreso que diga exactamente lo que mide.
- Planificar una ronda de pruebas con personas y combinarla con herramientas automáticas.

## El hilo entre las clases

Hay una línea que atraviesa el bloque: **respetar a quien lee**. Cada clase la expresa a su manera. HTML respeta con una estructura que se entiende. CSS respeta con legibilidad. JavaScript respeta cuando no impide leer si falla. La accesibilidad pone nombre a ese respeto. El diseño responsive lo extiende a cualquier pantalla.

El segundo hilo es la idea de **capas que se sostienen**. Contenido, presentación, comportamiento y resiliencia se apilan, y cada una puede fallar sin que caiga la de abajo. Búsqueda, offline y visualizaciones son mejoras que se apoyan en esa pila y que deben poder desaparecer sin que el estudio se detenga.

El tercer hilo es la **orientación**. Arquitectura de información, navegación curricular, enlaces estables y búsqueda responden a la misma necesidad: que nadie se pierda. La arquitectura decide cómo se organiza; la navegación muestra el camino; la búsqueda ofrece un atajo; los enlaces estables garantizan que el camino siga existiendo.

El cuarto hilo es la **honestidad**. Se ve en los indicadores veraces, en la advertencia de que una caché puede estar vieja, en no presentar una cifra de pruebas como ley y en decir que una herramienta automática no lo ve todo. La interfaz de un programa que enseña a dudar con inteligencia debe dar ejemplo de ello.

Por último, el hilo de la **verificación**. Contrastes que se calculan, índices que se consultan, tareas que se observan. Nada de «a mí me parece». La clase de pruebas cierra el bloque porque recoge todo lo anterior y pregunta: ¿funciona para personas reales? Si la respuesta es no, volvemos a una de las clases anteriores con una pista concreta de dónde mirar.

Estos hilos conectan también con el resto del programa. Lo que los bloques de matemáticas producen, como fórmulas, tablas y gráficos, necesita la interfaz para llegar a alguien. Y lo que la interfaz hace mal, como ocultar la incertidumbre de una cifra, puede deshacer lo que el contenido explicó con tanto cuidado.

## Debates abiertos y límites

**¿Hasta dónde llega la accesibilidad automática?** Las herramientas mejoran, pero no sustituyen la revisión humana. Nadie sabe con exactitud qué proporción de problemas detectan, y las cifras que circulan dependen de cómo se cuente. Conviene no fiarse de ninguna sin ver su método.

**Fórmulas matemáticas accesibles.** No hay una solución universal. Hay varias maneras de escribir y leer notación matemática en la web, y su soporte varía entre navegadores y lectores de pantalla. Lo prudente es combinar la notación con una explicación en palabras y probar con herramientas reales.

**Modo oscuro: ¿preferencia o necesidad?** Para algunas personas es comodidad; para otras, una necesidad de salud visual. Las pruebas sobre sus efectos son variadas y no apuntan a una respuesta única. Ofrecerlo y respetar la preferencia del sistema es sensato; afirmar que «es mejor para todos» no.

**¿Cuántas personas hay que probar?** El modelo de las cinco personas es útil para planificar, pero se ha discutido mucho. Los supuestos de independencia y de igual probabilidad no siempre se cumplen. Cada proyecto debe razonar su propia muestra.

**Caché frente a frescura.** Guardar copias da velocidad y uso sin conexión, y a cambio arriesga versiones obsoletas. No hay una política perfecta; hay compromisos que dependen de con qué frecuencia cambia el contenido.

**Reorganizar frente a no romper.** Una mejor estructura puede obligar a mover páginas. Algunas comunidades priorizan la estabilidad de los enlaces; otras, la claridad actual. Puede ser razonable mantener redirecciones, pero eso tiene un coste de mantenimiento.

**Medir el progreso del estudio.** ¿Qué cuenta como «haber aprendido»? Un portal puede registrar clases vistas, pero eso no es comprensión. Cualquier indicador debe decir qué no mide. Aquí el debate es más pedagógico que técnico.

**Límites del bloque.** No es un curso completo de diseño gráfico, ni de desarrollo web, ni de derecho de la accesibilidad. No hay aquí asesoría jurídica sobre el cumplimiento de normas, que varían según la jurisdicción, la fecha y el texto vigente. Tampoco se incluyen datos de personas reales: los casos son ficticios. Y recuerda el estado real: todas las clases de este bloque son fichas por desarrollar.

## Cómo estudiar el bloque

Un orden razonable sigue las dos fases. Empieza por HTML, CSS y JavaScript, en ese orden, porque cada una se apoya en la anterior. Sigue con accesibilidad pronto, no al final: te dará un criterio con el que juzgar todo lo demás. Luego estudia responsive, búsqueda, offline, visualizaciones e internacionalización. Cierra la primera fase con la evaluación de usabilidad.

En la segunda fase, agrupa por afinidad. Arquitectura de información, navegación curricular y enlaces estables forman un trío sobre orientación. Búsqueda local, Markdown y fórmulas, SVG y contraste forman un grupo sobre contenido accesible. Mobile-first, teclado, impresión y caché sobre entornos de uso. Indicadores de progreso y pruebas cierran el bloque.

Tres actividades dan mucho de sí. La primera es la **auditoría de cinco minutos**: elige una página, navega solo con el teclado, aumenta la letra al doble y mira qué se rompe. La segunda es **calcular contrastes** de los colores de una página que uses y comparar con el umbral. La tercera es **observar a alguien** buscando una información en una página y anotar, sin ayudar, dónde duda.

Cuida tu ritmo. Hay mucho vocabulario nuevo. Usa el glosario como un juego de tarjetas: cubre la definición e intenta decirla. Y aplica cada clase a una página real, aunque sea una tuya sencilla. Lo que no se toca se olvida.

Una señal de que vas bien es que empiezas a notar fallos en páginas ajenas: un botón sin etiqueta, un texto gris pálido, un enlace que dice «aquí». Una señal de que debes frenar es acumular reglas sin entender para qué sirven. Si una regla no te convence, busca a quién protege.

Lleva un cuaderno de hallazgos. Cada vez que algo te cueste de usar, apúntalo y piensa qué principio del bloque lo explica. Con el tiempo tendrás una colección de casos reales que vale más que cualquier lista.

## Para dar el bloque por cerrado

Puedes considerar el bloque cerrado cuando cumplas los puntos siguientes. Son criterios de autocomprobación; no sustituyen la revisión por una persona independiente.

- Sabes explicar, sin leer, la separación entre estructura, presentación y comportamiento, con un ejemplo propio.
- Has calculado a mano o con código al menos tres razones de contraste y sabes si cada una pasa el umbral para texto normal.
- Has probado una página real solo con teclado y has anotado al menos tres hallazgos.
- Sabes construir un índice invertido pequeño y resolver una consulta con «Y» y con «O».
- Puedes escribir un texto alternativo para una figura de este bloque y justificar qué dejaste fuera.
- Has propuesto, para un contenido con al menos veinte páginas, una organización con categorías y etiquetas, y has comprobado con alguien si la entiende.
- Sabes decir qué aporta y qué riesgo tiene guardar contenido para leerlo sin conexión.
- Puedes formular un indicador de progreso e indicar qué mide, qué cuenta en el numerador y qué no mide.
- Has planificado una prueba de usabilidad con tareas, participantes y qué observarías, y reconoces sus límites.
- Has resuelto la [autoevaluación del bloque](AUTOEVALUACION.md) y comprendes cada respuesta, no solo la tuya.

Si fallas en alguno, vuelve a la clase correspondiente. Y recuerda que el estado real de este bloque es temario revisado con desarrollo pendiente: cuando las clases estén escritas, este criterio se podrá ampliar con ejercicios propios de cada una.

## Referencias

- W3C, *Web Content Accessibility Guidelines (WCAG)*: pautas de accesibilidad del contenido web, con criterios y niveles de cumplimiento. Consulta en línea no verificada de la versión vigente.
- Mozilla, *MDN Web Docs*: documentación de referencia sobre HTML, CSS, JavaScript, SVG y service workers. Consulta en línea no verificada.
- Krug, S., *Don't Make Me Think*: introducción clásica y muy legible a la usabilidad web. Consulta en línea no verificada de la edición.
- Rosenfeld, L. y Morville, P., *Information Architecture for the World Wide Web*: obra de referencia sobre arquitectura de información. Consulta en línea no verificada de la edición.
- Nielsen, J., *Usability Engineering*: texto clásico sobre evaluación de usabilidad. Consulta en línea no verificada de la edición.
- Tufte, E., *The Visual Display of Quantitative Information*: libro clásico sobre diseño de gráficos estadísticos. Consulta en línea no verificada de la edición.
- Manning, C., Raghavan, P. y Schütze, H., *Introduction to Information Retrieval*: manual sobre índices invertidos y recuperación de información. Consulta en línea no verificada de la edición.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B74 Infraestructura](../B74/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B76 Aprendizaje automático →](../B76/README.md)**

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
