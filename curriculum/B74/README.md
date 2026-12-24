<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 74 — Infraestructura

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 138 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-138-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B73 Sistemas transaccionales](../B73/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B75 Interfaces educativas →](../B75/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 74 — Infraestructura](../../assets/diagramas/bloques/B74.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque habla de lo que hay debajo de tu trabajo. Un programa, una simulación o un cuaderno de análisis no flotan en el aire. Se ejecutan en una máquina concreta, con un sistema operativo concreto, con unas versiones de bibliotecas concretas y con una cantidad limitada de memoria y de tiempo. Todo eso es infraestructura.

La palabra suena grande, pero la idea es modesta. Infraestructura es el conjunto de cosas que permiten que tu trabajo se ejecute, se repita, se publique y se recupere cuando algo sale mal. Quien la cuida bien casi no se nota. Quien la descuida lo nota cada semana: «en mi equipo funcionaba», «se me borró la carpeta», «el resultado cambió y no sé por qué».

El bloque recorre ese terreno en dos pasadas. La primera, de diez clases, presenta las piezas básicas: los cuatro entornos de trabajo habituales (Linux, Windows, macOS y Chromebook), los contenedores, la integración continua, la observabilidad, los recursos, las copias de seguridad y el despliegue estático. La segunda, de trece clases, las afina y las conecta: entornos reproducibles con `uv` y `pnpm`, dependencias bloqueadas, perfiles de CPU y memoria, contenedores como opción y no como obligación, automatización multiplataforma, cachés, registros y métricas, restauraciones probadas, secretos, costos, escalado, limpieza y pruebas en equipos modestos.

Hay una idea que atraviesa todo el bloque. La infraestructura no es un fin. Es un medio para que el trabajo sea repetible y verificable. En este programa eso importa de manera especial, porque casi todo lo que se estudia (simulaciones, estimaciones, comparaciones de modelos) solo vale si otra persona, u otra tú dentro de seis meses, puede volver a ejecutarlo y obtener el mismo resultado.

La justificación del bloque dice algo muy preciso: la infraestructura necesita perfiles de ejecución, costos y recuperación, no despliegues obligatorios. Léelo con calma, porque marca el tono. No vamos a exigir que montes servidores ni que contrates servicios. Vamos a aprender a describir cuánto necesita un trabajo, cuánto costaría ejecutarlo y cómo se recuperaría si desapareciera. Lo que se pide es entender y decidir, no desplegar por desplegar.

Una advertencia sobre el estado del trabajo. El temario de las veintitrés clases está revisado, pero las clases de este bloque son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio que explica qué se aprenderá en cada clase y cómo se relacionan. No es una clase terminada ni ha sido revisada por una persona ajena al proyecto.

Una segunda advertencia, más práctica. Esta guía explica conceptos y métodos de análisis. No es un manual de administración de sistemas ni una receta para tu entorno concreto. Las órdenes, las versiones y los precios de cualquier herramienta cambian con el tiempo, así que cuando un dato dependa de una versión o de un proveedor, la guía te dirá que debe verificarse en la documentación oficial vigente. Las cifras de los ejemplos son ficticias y están pensadas para practicar el razonamiento.

## Por qué está en ese lugar de la ruta

El bloque tiene un único prerrequisito: [B71 — Arquitectura de software](../B71/README.md). Tiene sentido. Antes de hablar de dónde y cómo se ejecuta un sistema, conviene saber de qué piezas está hecho, cómo se separan sus responsabilidades y qué decisiones de diseño se toman. La arquitectura responde a la pregunta «¿cómo se organiza lo que construyo?». La infraestructura responde a la siguiente: «¿sobre qué se ejecuta y cómo lo mantengo vivo?».

Piensa en una casa. La arquitectura es el plano: cuántas habitaciones hay, dónde van las puertas, qué pared sostiene qué. La infraestructura es el terreno, el agua, la luz y el desagüe. Un plano precioso sin agua corriente no sirve para vivir. Y un buen suministro sin plano acaba en un laberinto de tuberías. Los dos bloques se necesitan, y por eso el orden es primero el plano y después las conexiones.

También ayuda mirar el entorno de la ruta. El bloque [B72 — Datos e ingeniería](../B72/README.md) trata de cómo se guardan, se limpian y se mueven los datos. El bloque [B73 — Sistemas transaccionales](../B73/README.md) trata de cómo se garantiza que una operación se complete entera o no se haga. Ninguno de los dos aparece como prerrequisito formal de este bloque, pero conviene leerlos como vecinos: las copias de seguridad de esta guía tienen sentido porque hay datos que proteger, y las pruebas de recuperación tienen sentido porque hay operaciones que no deben quedar a medias.

Hay una razón de método para colocar el bloque tan avanzado. Quien llega aquí ya ha construido cosas: ha escrito programas, ha organizado datos y ha diseñado piezas. Ahora le toca preguntarse qué pasa cuando esas cosas salen de su portátil. Es el momento en que las preguntas de infraestructura se vuelven concretas en lugar de abstractas. Es mucho más fácil entender qué es un archivo de bloqueo de dependencias cuando ya te ha ocurrido que un proyecto dejó de funcionar porque una biblioteca cambió.

Por último, hay una razón de honestidad científica. Un programa dedicado a estudiar el azar y la incertidumbre produce resultados que dependen de semillas aleatorias, de versiones de bibliotecas y a veces del hardware. Si el entorno no se describe, el resultado no se puede reproducir ni auditar. Este bloque da las herramientas para describirlo, y por eso aparece donde el estudiante ya tiene resultados que merece la pena proteger.

## Antes de empezar

No necesitas administrar servidores ni haber usado la nube. Necesitas tres cosas. La primera es soltura básica con una terminal: moverte entre carpetas, ejecutar un programa y leer un mensaje de error. La segunda es haber trabajado con un repositorio de control de versiones, aunque sea solo con las operaciones elementales. La tercera es haber leído el bloque [B71](../B71/README.md), porque este bloque supone que sabes qué es un módulo, una dependencia y una interfaz.

Si te falta alguna, no te preocupes. Cada clase empieza por lo esencial y los conceptos nuevos se explican la primera vez que aparecen. Pero conviene que tengas a mano un entorno donde probar. Con cualquier ordenador personal basta. De hecho, uno de los mensajes del bloque es que no hace falta nada especial: se puede estudiar y practicar la infraestructura en un portátil modesto, en un Chromebook o en un equipo antiguo.

Tres hábitos te ayudarán. El primero es escribir lo que haces. Cada vez que instales algo o cambies una configuración, anótalo, porque la infraestructura se rompe justo por lo que nadie recordaba haber tocado. El segundo es medir antes de opinar. Casi nunca merece la pena discutir si algo «va lento» o «consume mucho» sin un número delante. El tercero es probar la recuperación. Una copia que nunca se ha restaurado es una esperanza, no una copia.

Sobre las herramientas. Verás nombres propios como `uv` (un gestor de entornos y paquetes de Python) y `pnpm` (un gestor de paquetes de JavaScript). Se citan porque el temario las nombra, pero lo que importa son las ideas que representan: aislar un entorno, fijar versiones y poder reconstruirlo. Los detalles de cada orden dependen de la versión, y deben consultarse en la documentación oficial. Los fragmentos de código de esta guía son muy cortos y usan solo la biblioteca estándar de Python, de modo que puedes ejecutarlos sin instalar nada.

Una nota de notación. En el texto escribimos los decimales con coma, como en español. Dentro del código se usa el punto, que es lo que entiende el lenguaje. Las unidades se escriben con su nombre o su símbolo habitual: GB para gigabytes, MB para megabytes, min para minutos. Cuando un término aparece por primera vez se explica, y al final tienes un glosario bilingüe, útil porque la documentación técnica casi siempre está en inglés.

Por último, una cuestión de ánimo. La infraestructura tiene fama de ser un mundo de comandos crípticos y de «esto se arregla reinstalando». Aquí el camino es otro. Primero entendemos qué problema resuelve cada pieza, después vemos cómo se resuelve y por último vemos cómo falla. Si algo te parece mágico, es señal de que falta una explicación, no de que te falte talento.

## Mapa del bloque

El bloque tiene veintitrés clases en dos fases. La primera fase, llamada núcleo conceptual, reúne diez clases. Las cuatro primeras describen los entornos donde se trabaja: Linux, Windows, macOS y Chromebook. Las seis siguientes presentan las piezas que se montan encima: contenedores, integración continua, observabilidad, recursos, copias de seguridad y despliegue estático.

La segunda fase, llamada profundización y transferencia, reúne trece clases. Toma cada pieza anterior y la lleva al terreno práctico: cómo se reconstruye un entorno, cómo se fijan las versiones, cómo se mide el consumo, cuándo un contenedor sobra, cómo se automatiza en varias plataformas, cómo se aceleran las construcciones, qué se mira en un sistema en marcha, cómo se prueba una restauración, cómo se guardan los secretos, cuánto cuesta todo, cómo se crece y se decrece según la demanda, cómo se limpia lo que sobra y cómo se prueba en equipos limitados.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas significan «ayuda a entender a».

```mermaid
flowchart TD
  SO[Sistemas operativos] --> ER[Entornos reproducibles]
  ER --> DB[Dependencias bloqueadas]
  DB --> CT[Contenedores]
  CT --> CO[Contenedores opcionales]
  DB --> CI[Integración continua]
  CI --> CM[CI multiplataforma]
  CI --> CA[Cachés y artefactos]
  CI --> DE[Despliegue estático]
  SO --> RE[Recursos]
  RE --> PE[Perfiles CPU y RAM]
  PE --> HL[Pruebas en hardware limitado]
  PE --> ES[Escalado bajo demanda]
  ES --> PC[Presupuesto y costos]
  PC --> LI[Limpieza de recursos]
  DE --> OB[Observabilidad]
  OB --> LM[Logs, métricas y trazas]
  CI --> SE[Gestión de secretos]
  RE --> BA[Backups]
  BA --> CR[Copias y restauración probada]
```

La primera figura es un mapa visual de las veintitrés clases, ordenadas tal como se estudian. Cada fase ocupa una banda de color: el ámbar es el núcleo conceptual y el azul es la profundización. Dentro de cada banda se lee de izquierda a derecha y de arriba abajo. Fíjate en el pequeño código de cada caja: los números del núcleo avanzan de dos en dos (C01, C03 y así hasta C19), mientras que los de la profundización avanzan de uno en uno (C21 a C33). Es un detalle de la numeración heredada del programa. No indica dificultad: lo que manda es el orden de estudio que muestra el mapa.

![Mapa de las veintitrés clases del bloque en dos fases](../../assets/diagrams/B74/01-mapa-de-clases.svg)

La segunda figura es una pila de capas, y funciona como columna vertebral del bloque. Abajo está la máquina con su sistema operativo. Encima, un entorno reproducible con las dependencias bloqueadas. Luego, de forma opcional, un contenedor. Después la integración continua con sus cachés, el despliegue estático, la observabilidad y, arriba del todo, las copias con restauración probada. Cada capa añade una garantía y se apoya en la anterior. La flecha de la derecha recuerda algo que se olvida con facilidad: cada capa consume recursos y cuesta, ya sea dinero, tiempo o atención.

![Pila de capas de infraestructura, de la máquina al servicio recuperable, con una flecha de costo creciente](../../assets/diagrams/B74/02-capas-de-infraestructura.svg)

Observa que la pila no obliga a subir hasta arriba. Puedes detenerte en la capa dos y ya tendrás un proyecto reproducible. Puedes saltarte el contenedor y seguir teniendo integración continua. Lo que la figura enseña es el orden lógico de las garantías, no una lista de compras obligatoria. De ahí sale la frase de la justificación del bloque: perfiles, costos y recuperación, no despliegues obligatorios.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B74-C01 — Linux](B74-C01.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C03 — Windows](B74-C03.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C05 — macOS](B74-C05.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C07 — Chromebook](B74-C07.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C09 — Contenedores](B74-C09.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C11 — CI](B74-C11.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C13 — Observabilidad](B74-C13.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C15 — Recursos](B74-C15.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C17 — Backups](B74-C17.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C19 — Despliegue estático](B74-C19.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C21 — Entornos reproducibles con uv y pnpm](B74-C21.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C22 — Dependencias bloqueadas](B74-C22.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C23 — Perfiles CPU y RAM](B74-C23.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C24 — Contenedores opcionales](B74-C24.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C25 — Automatización CI multiplataforma](B74-C25.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C26 — Cachés y artefactos](B74-C26.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C27 — Logs, métricas y trazas](B74-C27.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C28 — Copias y restauración probada](B74-C28.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C29 — Gestión de secretos](B74-C29.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C30 — Presupuesto y costos cloud](B74-C30.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C31 — Escalado bajo demanda](B74-C31.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C32 — Limpieza de recursos](B74-C32.md) | 📝 ficha (por desarrollar) | B71 |
| [B74-C33 — Pruebas en hardware limitado](B74-C33.md) | 📝 ficha (por desarrollar) | B71 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue un mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar. Lo que se escribe a continuación es el temario revisado, no el texto de unas clases ya terminadas. Todas tienen como prerrequisito el bloque B71.

### B74-C01 — Linux

La pregunta de esta clase es qué ofrece Linux como lugar de trabajo y por qué buena parte de la infraestructura del mundo funciona sobre él. Linux es un sistema operativo de código abierto. La idea central es que casi todo en él es un archivo o un proceso, y que casi todo se controla desde la terminal con órdenes pequeñas que se combinan entre sí.

Un ejemplo breve: para saber qué consume memoria, no se abre una ventana con gráficos, sino que se pide una lista de procesos ordenada por consumo y se lee la primera línea. Esa costumbre de preguntar al sistema con órdenes cortas es la base de casi toda la automatización posterior. La clase estudia la estructura de carpetas, los permisos de lectura y ejecución, los procesos, el gestor de paquetes de la distribución y la idea de usuario administrador frente a usuario normal.

Lo que más cuesta es la sensación de que hay demasiadas órdenes. La salida es aprender pocas y entenderlas bien, y consultar el manual del propio sistema para el resto. Conecta con Windows, macOS y Chromebook, porque los otros entornos se explican por contraste, y con Recursos, que mide lo que el sistema reparte.

### B74-C03 — Windows

Esta clase responde a cómo se trabaja con infraestructura cuando tu equipo es un Windows, que es el caso de mucha gente. La idea central es que Windows y Linux resuelven los mismos problemas con convenciones distintas: las rutas se escriben con otra barra, los finales de línea de los archivos de texto difieren y los permisos se gestionan de otra manera.

Un ejemplo breve: un guion que funciona sin problemas en Linux puede fallar en Windows solo porque escribe una ruta con barras inclinadas hacia un lado y no hacia el otro, o porque un archivo termina las líneas con un carácter distinto. La clase repasa esas diferencias y presenta las vías habituales para trabajar con herramientas de Linux dentro de Windows, siempre con la advertencia de que los detalles dependen de la versión y deben consultarse en la documentación oficial.

Cuesta aceptar que «funciona en mi máquina» no es una prueba. La clase insiste en escribir programas y guiones que no dependan de las costumbres de un solo sistema. Conecta con Linux, por el contraste, y con Automatización CI multiplataforma, donde esa disciplina se pone a prueba de forma sistemática.

### B74-C05 — macOS

Aquí se estudia macOS como entorno de trabajo y sus parecidos y diferencias con Linux. La idea central es que macOS comparte con Linux una herencia de terminal y de órdenes parecidas, pero tiene su propio ecosistema de instalación, sus propias reglas de seguridad y, en los equipos más recientes, una arquitectura de procesador distinta de la de la mayoría de los portátiles.

Un ejemplo breve: un programa descargado como paquete ya compilado puede existir en una versión para un tipo de procesador y no para otro, y un proyecto que dependa de ese paquete funcionará en un equipo y no en el otro. Ese problema, de apariencia técnica, explica por qué los entornos reproducibles importan. La clase repasa cómo se instalan herramientas, cómo se aíslan los entornos y qué avisos de seguridad del sistema conviene entender en lugar de desactivar.

Lo que cuesta es distinguir lo que es propio del sistema de lo que es propio de la herramienta. Conecta con Linux y Windows, y con Entornos reproducibles y Dependencias bloqueadas, porque ambas clases resuelven justo el problema de que cada máquina sea un poco distinta.

### B74-C07 — Chromebook

Esta clase trata un caso que parece raro y es muy instructivo: trabajar en un Chromebook. La pregunta es qué se puede hacer cuando el equipo tiene poca memoria, poco almacenamiento y un sistema pensado sobre todo para navegar. La idea central es que muchos de estos equipos ofrecen un entorno Linux en un compartimento aislado, de modo que se puede programar y estudiar con herramientas estándar, con la condición de respetar sus límites.

Un ejemplo breve: una simulación que en un portátil potente tarda segundos, en un equipo modesto puede agotar la memoria y cerrarse sin avisar. La solución rara vez es comprar otro equipo. Suele ser trabajar con muestras más pequeñas, procesar por trozos o medir antes de lanzar. La clase enseña a conocer los límites del equipo y a trabajar dentro de ellos, y es una excelente puerta de entrada a la clase de pruebas en hardware limitado.

Lo que cuesta es renunciar a la idea de que más potencia resuelve todo. Conecta con Linux, con Recursos y con Perfiles CPU y RAM. Para ver a qué se parece trabajar con límites, es la clase que más ayuda a ponerse en la piel de quien no tiene un equipo caro.

### B74-C09 — Contenedores

La pregunta de la clase es cómo se empaqueta un programa junto con todo lo que necesita para que funcione igual en cualquier sitio. Un contenedor es un entorno aislado y ligero que comparte el núcleo del sistema anfitrión pero tiene sus propios archivos, procesos y red. La idea central es la diferencia entre una imagen, que es la plantilla inmutable, y un contenedor, que es una ejecución concreta de esa plantilla.

Un ejemplo breve: en lugar de entregar un documento de veinte pasos para preparar el entorno, se entrega una imagen. Quien la recibe la ejecuta y obtiene exactamente el mismo entorno. La clase explica por qué no es una máquina virtual completa, qué se gana (repetibilidad, aislamiento) y qué se paga (espacio, complejidad, una capa más que entender).

Lo que cuesta es pensar en el contenedor como algo desechable. Lo que se guarda es la imagen y los datos fuera del contenedor, no los cambios hechos dentro a mano. Conecta con Entornos reproducibles, con Contenedores opcionales, que matiza cuándo no hacen falta, y con Limpieza de recursos, porque las imágenes antiguas ocupan sitio.

### B74-C11 — CI

Responde a cómo se evita que un cambio rompa algo sin que nadie se entere. CI son las siglas inglesas de integración continua: un sistema que, cada vez que alguien propone un cambio, ejecuta de forma automática las pruebas y las comprobaciones acordadas. La idea central es que la comprobación no depende de la memoria ni de la buena voluntad de nadie, sino de un guion que se ejecuta siempre igual.

Un ejemplo breve: alguien cambia una función y olvida que otra la usaba. Sin integración continua, el fallo aparece semanas después, en otro sitio. Con ella, aparece en minutos, con el nombre del cambio que lo causó. La clase estudia qué se ejecuta, en qué orden, qué significa un resultado verde o rojo y por qué un fallo intermitente es peor que un fallo constante.

Lo que cuesta es decidir qué comprobar. Demasiado poco no protege; demasiado lo vuelve lento y la gente deja de hacerle caso. Conecta con Dependencias bloqueadas, porque sin versiones fijas los resultados cambian solos, con Cachés y artefactos y con Automatización CI multiplataforma.

### B74-C13 — Observabilidad

La pregunta es cómo sabes qué está pasando dentro de un sistema que no puedes abrir. Observabilidad es la capacidad de entender el estado interno de un sistema a partir de lo que emite hacia fuera. La idea central es que se apoya en tres tipos de señales que se complementan: los registros (qué ocurrió), las métricas (cuánto y con qué frecuencia) y las trazas (por dónde pasó una petición).

Un ejemplo breve: un servicio responde lento. Las métricas dicen que el tiempo medio subió. Los registros muestran errores de conexión a las nueve de la mañana. La traza señala que la espera está en una pieza concreta. Con una sola señal habría adivinado; con las tres, localiza. La clase explica cada una a nivel conceptual y por qué mirar solo promedios esconde problemas.

Lo que cuesta es no registrar de más ni de menos, y no meter datos personales en los registros. Conecta con Despliegue estático, con Recursos y con la clase posterior de Logs, métricas y trazas, que baja al detalle de cada señal.

### B74-C15 — Recursos

Responde a qué se consume cuando algo se ejecuta y cómo se mide. Los recursos básicos son el procesador (CPU), la memoria (RAM), el almacenamiento y la red. La idea central es que cada trabajo tiene un perfil: un patrón de cuánto usa de cada recurso y durante cuánto tiempo, y que casi siempre uno de ellos es el cuello de botella.

Un ejemplo breve: una simulación que lee un archivo enorme y apenas calcula está limitada por el almacenamiento, y comprar un procesador más rápido no la acelera. Otra que calcula sin parar y casi no lee está limitada por el procesador. Saber cuál es cuál evita gastar donde no hace falta. La clase enseña a observar el consumo con las herramientas del propio sistema y a leer un porcentaje de uso con sentido.

Lo que cuesta es confundir «el equipo está al cien por cien» con «hay un problema». A veces es justo lo contrario: es que se está aprovechando. Conecta con los cuatro entornos, con Perfiles CPU y RAM y con Presupuesto y costos cloud.

### B74-C17 — Backups

La pregunta es cómo se protege lo que no se puede volver a crear. Una copia de seguridad es una réplica de los datos en un lugar distinto del original, de modo que un fallo del original no la arrastre. La idea central es que una copia se define por dos números: cuánto tiempo de trabajo puedes permitirte perder y cuánto tiempo puedes tardar en recuperarte.

Un ejemplo breve: si copias una carpeta cada noche, en el peor caso pierdes un día de trabajo. Si copias cada hora, pierdes como mucho una hora, pero ocupas más espacio y más tiempo de copia. La clase estudia la regla de tener varias copias, en soportes distintos y al menos una fuera del lugar principal, y la diferencia entre una copia completa y una incremental.

Lo que cuesta es creer que sincronizar es lo mismo que copiar. Si borras un archivo por error en una carpeta sincronizada, el borrado se propaga. Conecta con Recursos, por el espacio que ocupan, con Copias y restauración probada y con Gestión de secretos, porque una copia no debe filtrar lo que protege.

### B74-C19 — Despliegue estático

Responde a cómo se publica algo sin mantener un programa en marcha. Un sitio estático es un conjunto de archivos ya construidos (páginas, imágenes, estilos) que un servidor se limita a entregar tal cual. La idea central es que, al no haber código que se ejecute en el servidor, hay menos que mantener, menos que vigilar y menos que atacar.

Un ejemplo breve: una guía de estudio como esta puede construirse a partir de documentos de texto y publicarse como páginas fijas. Nadie tiene que arrancar ni reiniciar nada, y el costo de alojarla es mínimo. La clase estudia qué se construye, dónde se publica el resultado y qué no puede hacer un sitio estático, como guardar datos de visitantes por su cuenta.

Lo que cuesta es distinguir lo estático de lo dinámico y saber cuándo basta con lo primero, que es más a menudo de lo que se cree. Conecta con CI, que construye y publica, con Cachés y artefactos y con Observabilidad.

### B74-C21 — Entornos reproducibles con uv y pnpm

La pregunta es cómo conseguir que otra persona, o tú misma más adelante, recree exactamente el entorno donde se obtuvo un resultado. Un entorno reproducible es aquel que se puede reconstruir desde una descripción escrita. Aquí se presentan dos gestores concretos: `uv`, para proyectos de Python, y `pnpm`, para proyectos de JavaScript. La idea central no es la herramienta, sino el principio: el entorno se declara, no se acumula a mano.

Un ejemplo breve: instalar paquetes uno a uno según se necesitan deja un entorno que nadie sabría reconstruir. Declararlos en un archivo y crear el entorno desde ese archivo permite borrarlo y recrearlo en un minuto. La clase muestra la idea de entorno aislado por proyecto, para que dos proyectos no se pisen las versiones.

Lo que cuesta es abandonar la costumbre de instalar «globalmente» lo que haga falta. Los comandos exactos y las opciones cambian con la versión y deben consultarse en la documentación oficial vigente. Conecta con los cuatro entornos del núcleo y prepara Dependencias bloqueadas.

### B74-C22 — Dependencias bloqueadas

Responde a por qué un proyecto que funcionaba ayer puede fallar hoy sin que nadie lo haya tocado. Casi siempre, porque una dependencia publicó una versión nueva. Bloquear dependencias es registrar la versión exacta de cada paquete, incluidos los que se instalan de rebote, en un archivo de bloqueo. La idea central es distinguir entre lo que pides («una versión compatible») y lo que realmente se instaló («esta versión exacta»).

Un ejemplo breve: un proyecto pide una biblioteca «versión dos o superior». Un día aparece la versión tres con un cambio incompatible y el proyecto se rompe. Con un archivo de bloqueo, cada instalación obtiene la misma versión, y la actualización se hace a propósito, con pruebas, y no por sorpresa. Muchos gestores también guardan una huella (hash) de cada paquete para comprobar que no ha cambiado.

Lo que cuesta es el equilibrio: bloquear para siempre deja el proyecto con fallos de seguridad sin corregir. Hay que actualizar de forma planificada. Conecta con Entornos reproducibles, con CI, que detecta si una actualización rompe algo, y con Gestión de secretos, por la importancia de la cadena de suministro.

### B74-C23 — Perfiles CPU y RAM

La pregunta es cuánto necesita realmente un trabajo, y cómo se averigua. Un perfil de ejecución describe cuánto procesador y memoria usa un programa, en promedio y en el peor momento. La idea central es que el promedio engaña: lo que decide si el programa cabe en una máquina es el pico, sobre todo en memoria, porque quedarse sin ella suele terminar en un cierre brusco.

Un ejemplo breve: un análisis usa 1,5 GB de memoria casi todo el tiempo, pero en un paso de unión de tablas sube a 5 GB un par de segundos. En un equipo de 4 GB, falla justo ahí. Medir el pico, no la media, lo habría anticipado. La clase enseña a medir, a repetir la medición varias veces porque el sistema tiene ruido, y a anotar el resultado como un perfil con su entorno.

Lo que cuesta es medir sin alterar lo medido y no sacar conclusiones de una sola ejecución. Conecta con Recursos, con Pruebas en hardware limitado y con Escalado bajo demanda, porque el perfil es el dato de partida de cualquier decisión de capacidad.

### B74-C24 — Contenedores opcionales

Esta clase responde a una pregunta que se hace poco: ¿de verdad necesito un contenedor? La idea central es que los contenedores resuelven un problema real, el de entornos distintos, pero añaden una capa que hay que aprender, mantener y limpiar. La justificación del bloque lo dice con claridad: nada de despliegues obligatorios. Un contenedor debe ser una opción que se elige con razones.

Un ejemplo breve: un proyecto pequeño de Python con un archivo de bloqueo y un gestor de entornos ya es reproducible. Meterlo en un contenedor aporta poco y complica el trabajo a quien no tiene esa herramienta instalada. En cambio, un proyecto con bibliotecas del sistema difíciles de instalar sí gana mucho. La clase enseña a comparar costos y beneficios y a dejar el contenedor como complemento, nunca como único camino.

Lo que cuesta es resistir la moda de contenedorizarlo todo. Conecta con Contenedores, con Entornos reproducibles y con Pruebas en hardware limitado, donde la capa extra puede ser un lujo que el equipo no se permite.

### B74-C25 — Automatización CI multiplataforma

La pregunta es cómo se comprueba que algo funciona en más de un sistema operativo sin probarlo a mano en cada uno. La idea central es la matriz de pruebas: se describe una vez el conjunto de comprobaciones y se ejecuta sobre varias combinaciones, por ejemplo tres sistemas y dos versiones del lenguaje, lo que da seis ejecuciones.

Un ejemplo breve: una función que construye rutas de archivos puede pasar todas las pruebas en Linux y fallar en Windows por el separador. Sin una matriz, el fallo lo descubre un usuario. Con ella, se detecta en el primer cambio. La clase estudia cómo elegir las combinaciones que merecen la pena, porque la matriz crece rápido: cuatro sistemas por cuatro versiones son dieciséis ejecuciones.

Lo que cuesta es encontrar el equilibrio entre cobertura y tiempo. Conecta con Windows, macOS y Linux, con CI y con Cachés y artefactos, que ayudan a que tantas ejecuciones no resulten lentas ni caras.

### B74-C26 — Cachés y artefactos

Responde a cómo evitar repetir trabajo que ya se hizo. Una caché guarda el resultado de un paso costoso para reutilizarlo cuando las entradas no han cambiado. Un artefacto es un producto de una construcción que se conserva para usarlo después, como un paquete listo o un informe de pruebas. La idea central es la clave de caché: si la clave cambia, la caché no vale.

Un ejemplo breve: instalar dependencias tarda minutos. Si el archivo de bloqueo no ha cambiado desde la última vez, se puede reutilizar lo ya instalado, con la huella del propio archivo como clave. Si cambia una sola línea, la clave cambia y se instala de nuevo. Así la caché nunca sirve algo obsoleto.

Lo que cuesta es la invalidación: una caché mal pensada devuelve resultados viejos y produce fallos que desaparecen al borrarla. Conecta con CI, con Dependencias bloqueadas, porque el archivo de bloqueo es la clave natural, y con Limpieza de recursos, ya que las cachés crecen sin parar.

### B74-C27 — Logs, métricas y trazas

La pregunta es qué se anota de un sistema y cómo se anota para que sirva después. Esta clase baja al detalle de las tres señales presentadas en Observabilidad. Un registro es un mensaje con un instante y un nivel de gravedad. Una métrica es un número que se mide a lo largo del tiempo. Una traza sigue una petición a través de varias piezas. La idea central es que cada señal responde a una pregunta distinta y ninguna sustituye a las otras.

Un ejemplo breve: «el uno por ciento de las peticiones falla» es una métrica. «A las 09:14 falló la conexión a la base de datos» es un registro. «La petición pasó 40 milisegundos en la pieza A y 900 en la B» es una traza. Se estudia además por qué los percentiles describen mejor la espera que el promedio, y por qué se debe evitar registrar datos personales o secretos.

Lo que cuesta es el volumen: registrar todo es caro y entierra lo importante. Conecta con Observabilidad, con Gestión de secretos y con Presupuesto y costos cloud, porque almacenar señales cuesta dinero.

### B74-C28 — Copias y restauración probada

La pregunta es cómo sabes que tu copia sirve. La idea central cabe en una frase: una copia que nunca se ha restaurado no está comprobada. La clase estudia dos números que se fijan de antemano. El primero es el punto de recuperación: cuánto trabajo se acepta perder, que depende de cada cuánto se copia. El segundo es el tiempo de recuperación: cuánto se tarda en volver a funcionar, que depende del tamaño de los datos y de la velocidad de lectura.

Un ejemplo breve: una copia de 240 GB que se lee a 100 MB por segundo tarda unos 40 minutos en restaurarse. Si la lectura baja a 25 MB por segundo, tarda más de dos horas y media. Quien no lo ha probado descubre esa diferencia en mitad de la emergencia. La clase propone ensayos periódicos: restaurar en un lugar aparte y comprobar que los archivos abren y coinciden.

Lo que cuesta es sacar tiempo para probar algo que «no hace falta». Conecta con Backups, con Gestión de secretos, porque las claves de las copias también hay que guardarlas, y con Limpieza de recursos.

### B74-C29 — Gestión de secretos

Responde a cómo se manejan contraseñas, claves y tokens sin que acaben donde no deben. Un secreto es cualquier dato que da acceso a algo. La idea central es que los secretos no se escriben en el código ni en el repositorio, ni se pegan en un mensaje, sino que viven en un almacén aparte y se entregan al programa solo en el momento de ejecutarse.

Un ejemplo breve: una clave escrita por descuido en un archivo del repositorio queda en el historial aunque se borre después. Por eso, el remedio no es borrarla del archivo, sino revocarla y crear otra. La clase estudia variables de entorno, almacenes de secretos, el principio de dar a cada pieza solo el acceso mínimo y la rotación periódica.

Lo que cuesta es asumir que un secreto expuesto está comprometido aunque nadie lo haya usado todavía. En este programa, además, nunca se usan credenciales reales ni conexiones a operadores o bancos; los ejemplos usan valores ficticios. Conecta con CI, donde los secretos se inyectan, con Backups y con Logs, métricas y trazas.

### B74-C30 — Presupuesto y costos cloud

La pregunta es cuánto cuesta ejecutar algo y cómo se decide con ese dato. La nube cobra, en general, por uso: horas de cómputo, espacio guardado y datos transferidos. La idea central es que un costo se estima multiplicando una tarifa por una cantidad de uso, y que el uso depende de decisiones tuyas, como apagar lo que no se usa.

Un ejemplo breve, con una tarifa ficticia de 0,05 por hora: una máquina encendida todo el mes, 24 horas por 30 días, cuesta 36; la misma encendida solo 8 horas en 22 días laborables cuesta 8,80. La diferencia viene de un hábito, no de una tecnología. Las tarifas reales dependen del proveedor, de la región y de la fecha, y deben consultarse en su documentación oficial.

Lo que cuesta es predecir el uso y acordarse de los costos que no se ven, como el almacenamiento olvidado. La clase recomienda fijar un tope de gasto y una alerta. Conecta con Recursos, con Escalado bajo demanda y con Limpieza de recursos.

### B74-C31 — Escalado bajo demanda

Responde a cómo se adapta la capacidad a una demanda que cambia. Escalar es ajustar los recursos a la carga: añadir piezas cuando hay más trabajo y quitarlas cuando hay menos. La idea central es que la capacidad necesaria se puede estimar con una relación simple: el número de peticiones simultáneas es la tasa de llegada por el tiempo que tarda cada una.

Un ejemplo breve: si llegan 120 peticiones por segundo y cada una tarda 0,25 segundos, hay en promedio 30 en curso a la vez. Si cada instancia atiende 4 a la vez, hacen falta 7,5, es decir, 8. Dejando un margen para no trabajar al límite, con un uso objetivo del 70 por ciento, hacen falta 11. La clase presenta esta aritmética y sus límites: la demanda real tiene picos y las estimaciones son un punto de partida.

Lo que cuesta es que escalar no arregla un cuello de botella que no se escala, como una base de datos única. Conecta con Perfiles CPU y RAM, con Presupuesto y costos cloud y con Observabilidad, que dice cuándo hay que escalar.

### B74-C32 — Limpieza de recursos

La pregunta es qué se hace con lo que ya no se usa. Todo lo que se crea (máquinas, imágenes, volúmenes, cachés, copias antiguas) ocupa espacio y casi siempre cuesta, aunque nadie lo mire. La idea central es que los recursos tienen ciclo de vida, y que cada uno debe nacer con una etiqueta que diga para qué sirve, quién lo creó y cuándo caduca.

Un ejemplo breve: tras un mes de pruebas quedan veinte imágenes de contenedor, cada una de 800 MB, que suman unos 16 GB sin que nadie las use. Con una política de caducidad se borran de forma automática las que superan cierta antigüedad. La clase insiste en una precaución: antes de borrar, comprobar qué se borra, y preferir lo reversible a lo definitivo.

Lo que cuesta es borrar con seguridad. Una limpieza demasiado ambiciosa se lleva por delante algo que sí se usaba. Conecta con Contenedores, Cachés y artefactos, Copias y restauración probada y Presupuesto y costos cloud, que suele ser el motivo económico de limpiar.

### B74-C33 — Pruebas en hardware limitado

La pregunta final del bloque es cómo comprobar que tu trabajo funciona en un equipo modesto. La idea central es que quien desarrolla en una máquina potente suele no darse cuenta de que su solución deja fuera a quien tiene menos. Probar en condiciones limitadas, con poca memoria, poco espacio y un procesador lento, revela problemas que de otro modo pasan inadvertidos.

Un ejemplo breve: un cuaderno carga un conjunto de datos de 2 GB completo en memoria. En un equipo con 4 GB, de los que el sistema ya usa buena parte, falla. Leerlo por trozos lo arregla. La clase propone fijar de antemano un perfil mínimo de referencia, probar contra él en la integración continua o con un contenedor al que se limitan los recursos, y documentar lo que se necesita.

Lo que cuesta es renunciar a la comodidad de lo grande. Pero a cambio el trabajo se vuelve accesible, y eso es un valor educativo. Cierra el bloque porque reúne Perfiles CPU y RAM, Chromebook, Contenedores opcionales y Recursos, y los somete a una prueba honesta.

## Conceptos clave paso a paso

### Reproducible no es lo mismo que repetido

Repetir es volver a ejecutar. Reproducir es obtener lo mismo en condiciones que has descrito. La diferencia importa. Si ejecutas dos veces un programa en tu máquina y sale igual, lo has repetido. Si otra persona, en otra máquina y otro día, lo ejecuta siguiendo tu descripción y obtiene lo mismo, lo has reproducido.

Para reproducir hay que describir cuatro cosas: el sistema operativo, las versiones de las dependencias, los datos de entrada y la semilla de cualquier número aleatorio. Si falta una, el resultado puede cambiar sin que nadie haya hecho nada mal. Por eso un archivo de bloqueo y una semilla escrita valen tanto como el propio código.

Un límite honesto: reproducir exactamente un cálculo con números decimales puede fallar en el último dígito si cambia el procesador o la biblioteca. Por eso, al comparar resultados, se fija una tolerancia en lugar de exigir igualdad exacta.

### El perfil de ejecución

Un perfil de ejecución es la ficha técnica de un trabajo. Dice cuánta memoria necesita en el peor momento, cuánto procesador usa, cuánto espacio ocupa y cuánto tarda. Se parece a la etiqueta de un electrodoméstico, que dice cuánta potencia consume para que puedas saber si tu instalación lo aguanta.

La regla de oro es medir el pico y no solo la media. Un programa que usa 1 GB de media y 5 GB durante dos segundos necesita 5 GB, porque con 4 se cierra justo en ese instante. La segunda regla es medir varias veces, porque el sistema tiene otras tareas y las mediciones fluctúan. Se anota la mediana y el peor caso.

Con el perfil se decide qué equipo sirve, cuánto cuesta y qué escalado hace falta. Sin perfil, todas esas decisiones son conjeturas.

### Disponibilidad y tiempo de caída permitido

La disponibilidad se expresa como el porcentaje del tiempo en que un servicio funciona. Parece que 99 por ciento es casi perfecto. No lo es. En un mes de 30 días hay 43.200 minutos. El uno por ciento restante son 432 minutos, más de siete horas sin servicio.

Cada nueve añadido divide el margen entre diez. Con 99,9 por ciento quedan 43,2 minutos de caída al mes. Con 99,99 por ciento, unos 4,3. Por eso cada nueve extra cuesta mucho más que el anterior: exige redundancia, vigilancia y práctica. La pregunta sensata no es «¿cuánta disponibilidad quiero?», sino «¿cuánto me cuesta una hora caída y cuánto cuesta evitarla?».

Para una guía de estudio publicada como sitio estático, un par de horas de caída no es una tragedia. Para un sistema que cobra pagos, sí. El perfil de necesidad decide.

### Punto y tiempo de recuperación

Cuando algo se pierde, dos preguntas definen el daño. La primera: ¿hasta qué momento puedo volver? Es el punto de recuperación. Si copias una vez al día, puedes volver al último respaldo y pierdes hasta un día de cambios. La segunda: ¿cuánto tardo en volver? Es el tiempo de recuperación.

Los dos se pueden calcular con aritmética sencilla. El primero depende de la frecuencia de copia. El segundo, del tamaño de los datos dividido entre la velocidad a la que se leen, más el tiempo de preparar el destino. Si no has medido la velocidad real, el tiempo es una suposición. Por eso se ensaya.

### Cachés: claves, aciertos y fallos

Una caché es una memoria de resultados. Antes de hacer un trabajo costoso, se mira si ya existe el resultado para esas mismas entradas. Si existe, es un acierto y se ahorra el trabajo. Si no, es un fallo y se hace el trabajo y se guarda.

La proporción de aciertos decide cuánto ahorra. Si un paso tarda 12 minutos sin caché y 2 minutos con ella, y la caché acierta el 80 por ciento de las veces, el tiempo medio es 0,8 por 2 más 0,2 por 12, es decir 4 minutos. La clave de caché debe incluir todo lo que cambia el resultado. Si olvidas algo, la caché sirve resultados falsos, y esos son los fallos más difíciles de encontrar.

### Capacidad: llegadas por tiempo de servicio

Hay una relación muy útil para dimensionar cualquier sistema. El número medio de trabajos en curso es la tasa de llegada multiplicada por el tiempo que tarda cada uno. Si llegan 120 por segundo y cada uno tarda 0,25 segundos, hay 30 en curso a la vez. La relación es general y no depende de cómo estén organizados los trabajos.

Con ella se estima cuántas instancias hacen falta. Se divide la concurrencia entre lo que aguanta cada instancia y se deja un margen. El margen existe porque la demanda real no llega a un ritmo constante y un sistema al cien por cien se vuelve lento de golpe.

### Mínimo privilegio y secretos

El principio de mínimo privilegio dice que cada pieza recibe solo el acceso que necesita, y solo mientras lo necesita. Una tarea que publica una página no necesita poder borrar copias de seguridad. Si esa tarea se compromete, el daño queda acotado.

Aplicado a los secretos, significa tres hábitos. No se escriben en el código. No se muestran en los registros. Se rotan con una cadencia razonable y se revocan en cuanto hay sospecha. Los secretos se separan del código porque el código se comparte y los secretos no.

### Costo: tarifa por uso

El costo de un recurso en la nube se estima con una multiplicación: tarifa por cantidad. Lo difícil no es multiplicar, sino saber la cantidad. Una máquina que se enciende «solo para probar» y se olvida encendida multiplica el gasto por treinta. Por eso son tan eficaces los topes, las alertas y la costumbre de apagar. Los precios reales cambian con el proveedor y la fecha, y se consultan en su documentación oficial.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Todas las cifras de dinero y de capacidad son ficticias y sirven para practicar el razonamiento. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: cuánto es «tres nueves»

Un mes de 30 días tiene 30 por 24 por 60, es decir, 43.200 minutos. Si un servicio promete 99 por ciento, la parte caída es el 1 por ciento: 432 minutos. Con 99,9 por ciento es el 0,1 por ciento: 43,2 minutos. Con 99,99 por ciento, 4,32 minutos.

Fíjate en que cada paso divide entre diez. Eso explica por qué prometer una cifra más cuesta tanto: el tiempo disponible para fallar se vuelve diez veces menor.

```python
minutos = 30 * 24 * 60
for d in (0.99, 0.999, 0.9999):
    print(d, round(minutos * (1 - d), 2))
```

La salida es 432,0, 43,2 y 4,32. Comprobación mental: el uno por ciento de 43.200 es 432, y los siguientes se obtienen dividiendo entre diez.

### Ejemplo 2: el valor de una caché de CI

Una construcción tarda 12 minutos sin caché y 2 con caché acertada. Queremos el tiempo medio con una tasa de acierto del 80 por ciento, y el total de 40 ejecuciones.

Paso 1: tiempo medio es 0,8 por 2 más 0,2 por 12. Paso 2: 1,6 más 2,4 es 4 minutos. Paso 3: 40 ejecuciones por 4 son 160 minutos, frente a 40 por 12, que son 480 sin caché. El ahorro es de 320 minutos, algo más de cinco horas.

```python
for h in (0, 0.5, 0.8, 0.9):
    print(h, h*2 + (1-h)*12)
print(40*(0.8*2 + 0.2*12), 40*12)
```

Los resultados son 12, 7, 4 y 3 minutos de media, y 160 frente a 480 en total. Observa que pasar de 80 a 90 por ciento solo ahorra un minuto más. Los últimos puntos de acierto rinden poco, y esa es la limitación del modelo: supone que un acierto siempre cuesta lo mismo.

### Ejemplo 3: cuánto tarda una restauración

Una copia pesa 240 GB. Con 1 GB igual a 1000 MB, son 240.000 MB. Si el disco de destino se lee a 100 MB por segundo, se tarda 2.400 segundos, es decir, 40 minutos. Si la velocidad real es de 25 MB por segundo, se tarda 9.600 segundos, que son 160 minutos o unas 2,67 horas.

```python
mb = 240 * 1000
for v in (100, 25):
    print(v, mb / v / 60, mb / v / 3600)
```

La salida confirma 40 y 160 minutos. La lección es que la velocidad es un dato que se mide, y que una diferencia de cuatro veces en ella lo es también en el tiempo de recuperación. La prueba periódica de restauración sirve justo para conocer ese número antes de necesitarlo. Una advertencia: el modelo ignora el tiempo de preparar el destino y de verificar el resultado, que suelen añadir minutos.

### Ejemplo 4: apagar lo que no se usa

Con una tarifa ficticia de 0,05 por hora, una máquina encendida durante todo el mes, 24 horas por 30 días, son 720 horas y cuesta 36. La misma máquina encendida 8 horas diarias durante 22 días laborables son 176 horas y cuesta 8,80. El ahorro es de 27,20, un 76 por ciento.

```python
t = 0.05
print(t*24*30, t*8*22, 1 - (t*8*22)/(t*24*30))
```

La salida es 36,0, 8,8 y aproximadamente 0,756. El ahorro no viene de ninguna técnica sofisticada, sino de un hábito. Y el límite del ejemplo es claro: solo cuenta el cómputo, no el almacenamiento ni la transferencia, que se cobran aunque la máquina esté apagada.

### Ejemplo 5: dimensionar con la relación de capacidad

Llegan 120 peticiones por segundo y cada una tarda 0,25 segundos. Concurrencia media: 120 por 0,25 son 30. Cada instancia atiende 4 a la vez, así que se necesitan 30 entre 4, o sea 7,5, y redondeando hacia arriba, 8 instancias. Pero con 8, cada una trabajaría al 94 por ciento aproximadamente. Si queremos que el uso objetivo sea del 70 por ciento, dividimos 7,5 entre 0,7, que da 10,71, y hacen falta 11 instancias.

Si la demanda sube a 300 por segundo: 300 por 0,25 son 75, entre 4 son 18,75, entre 0,7 son 26,8, es decir, 27 instancias.

```python
import math
for lam in (120, 300):
    c = lam * 0.25 / 4
    print(lam, c, math.ceil(c), math.ceil(c / 0.7))
```

La salida es 7,5 y 8 sin margen, 11 con margen, y 18,75, 19 y 27 para la demanda mayor. Observa que la demanda se multiplica por 2,5 y las instancias también. La relación es lineal porque el modelo supone que todas las peticiones son iguales, cosa que rara vez ocurre.

### Ejemplo 6: dos versiones, dos huellas

Una huella (hash) es un resumen de longitud fija de unos datos. Si cambia un solo carácter, la huella cambia por completo. Los gestores de paquetes la usan para comprobar que un paquete no se ha alterado.

```python
import hashlib
for linea in (b"requests==2.0.0\n", b"requests==2.0.1\n"):
    print(hashlib.sha256(linea).hexdigest()[:12])
```

La salida empieza por eeda3a4258a7 para la primera línea y por 8b161da663f8 para la segunda. Dos líneas que difieren en un solo dígito producen huellas sin ningún parecido. Por eso una huella sirve como clave de caché: si el archivo de bloqueo cambia, aunque sea un carácter, la clave cambia y la caché antigua no se usa. Nota: `requests==2.0.0` es solo un texto de ejemplo para el cálculo, no una afirmación sobre esa biblioteca.

### Ejemplo 7: un caso de análisis sin cifras

Un grupo de estudio comparte un cuaderno de simulación. Una persona lo ejecuta y obtiene un resultado distinto del de su compañera. ¿Dónde mirar?

Primero, la semilla aleatoria: si no está fijada, los resultados difieren de forma natural. Segundo, las versiones de las bibliotecas: si no hay archivo de bloqueo, pueden ser distintas. Tercero, el sistema operativo: algunas rutas y comportamientos cambian. Cuarto, los datos de entrada: ¿son idénticos? La técnica es ir descartando una causa por vez, cambiando solo una cosa entre ejecuciones. Cuando se encuentra la causa, se deja por escrito en el repositorio para que no vuelva a ocurrir.

## Errores frecuentes y malentendidos

**«Funciona en mi máquina, luego está bien».** Solo demuestra que funciona en tu máquina. La integración continua y el entorno declarado existen para sustituir esa frase por una prueba.

**Confundir sincronizar con copiar.** Una carpeta sincronizada replica también los borrados y las corrupciones. Una copia de seguridad conserva versiones anteriores. Son cosas distintas.

**Creer que una copia sin probar es una copia.** Hasta que no se restaura con éxito en un sitio aparte, es una hipótesis. Los fallos típicos son archivos incompletos, claves de cifrado perdidas y procedimientos que nadie recuerda.

**Usar la media de memoria en lugar del pico.** Un programa se queda sin memoria en su momento peor, no en el promedio. Mide el máximo.

**Contenedorizar por reflejo.** Un contenedor resuelve entornos distintos, pero añade una capa. Si el proyecto ya es reproducible con un gestor de entornos y un archivo de bloqueo, quizá no haga falta.

**Bloquear versiones y olvidarse.** Un archivo de bloqueo da repetibilidad, pero un bloqueo eterno acumula vulnerabilidades. Se actualiza con calendario y con pruebas.

**Meter secretos en el repositorio «solo un momento».** El historial lo conserva. Un secreto expuesto se revoca y se sustituye; borrar el archivo no basta.

**Pensar que más recursos siempre arreglan algo lento.** Si el cuello de botella es el disco, un procesador mejor no cambia nada. Primero se perfila.

**Olvidar los costos ocultos.** Almacenamiento olvidado, imágenes antiguas, registros que crecen y transferencias de datos cuestan aunque ninguna máquina esté encendida.

**Registrar datos personales.** Un registro útil dice qué pasó, no quién es la persona. Este programa trabaja solo con datos sintéticos o públicos, y esa costumbre debe extenderse a los registros.

**Fiarse de una sola ejecución.** Una medición aislada puede estar distorsionada por otra tarea del sistema. Se repite y se informa de la mediana y del peor caso.

**Borrar para limpiar sin mirar antes.** Una limpieza automática sin revisión puede eliminar lo que sí se usaba. Se lista primero, se etiqueta y, si es posible, se mueve a una papelera antes de eliminar.

## Glosario bilingüe

- **Infraestructura / infrastructure**: conjunto de máquinas, sistemas, redes y servicios sobre los que se ejecuta un trabajo.
- **Sistema operativo / operating system**: programa que reparte los recursos de la máquina entre las demás aplicaciones.
- **Terminal / terminal, shell**: interfaz de texto para dar órdenes al sistema.
- **Entorno reproducible / reproducible environment**: entorno que se puede reconstruir desde una descripción escrita.
- **Dependencia / dependency**: biblioteca o paquete del que depende un proyecto.
- **Archivo de bloqueo / lockfile**: archivo que registra las versiones exactas instaladas.
- **Huella o hash / hash**: resumen de longitud fija que cambia si cambian los datos.
- **Contenedor / container**: entorno aislado y ligero que comparte el núcleo del sistema anfitrión.
- **Imagen / image**: plantilla inmutable a partir de la cual se crean contenedores.
- **Integración continua (CI) / continuous integration**: ejecución automática de pruebas ante cada cambio.
- **Matriz de pruebas / test matrix**: combinaciones de sistemas y versiones sobre las que se prueba.
- **Caché / cache**: memoria de resultados para evitar repetir trabajo.
- **Artefacto / artifact**: producto de una construcción que se conserva.
- **Observabilidad / observability**: capacidad de entender un sistema a partir de sus señales externas.
- **Registro / log**: mensaje con instante y gravedad que describe un suceso.
- **Métrica / metric**: número medido a lo largo del tiempo.
- **Traza / trace**: recorrido de una petición a través de varias piezas.
- **Percentil / percentile**: valor bajo el cual queda cierto porcentaje de las observaciones.
- **Cuello de botella / bottleneck**: recurso que limita el rendimiento global.
- **Perfil de ejecución / execution profile**: ficha de consumo de CPU, memoria, disco y tiempo.
- **Pico / peak**: valor máximo de un recurso durante la ejecución.
- **Disponibilidad / availability**: porcentaje de tiempo en que un servicio funciona.
- **Copia de seguridad / backup**: réplica de datos en un lugar distinto del original.
- **Punto de recuperación / recovery point objective (RPO)**: cuánto trabajo se acepta perder.
- **Tiempo de recuperación / recovery time objective (RTO)**: cuánto se acepta tardar en volver a funcionar.
- **Secreto / secret**: dato que da acceso a algo, como una clave o un token.
- **Mínimo privilegio / least privilege**: dar a cada pieza solo el acceso necesario.
- **Rotación / rotation**: sustitución periódica de una clave.
- **Escalado / scaling**: ajuste de la capacidad a la demanda.
- **Sitio estático / static site**: conjunto de archivos ya construidos que se sirven tal cual.
- **Costo cloud / cloud cost**: gasto por uso de servicios en la nube.

## Al terminar podrás

- Explicar qué es la infraestructura y distinguirla de la arquitectura.
- Describir las diferencias prácticas entre Linux, Windows, macOS y un Chromebook al trabajar.
- Declarar un entorno y bloquear sus dependencias para que otra persona lo reconstruya.
- Decidir con argumentos si un contenedor aporta o estorba en un proyecto.
- Diseñar una integración continua razonable, con caché y matriz de pruebas.
- Distinguir registros, métricas y trazas y saber qué pregunta responde cada una.
- Elaborar el perfil de ejecución de un trabajo, midiendo el pico y repitiendo.
- Calcular tiempos de caída, de restauración, de cachés y de capacidad con aritmética sencilla.
- Planificar copias de seguridad con un punto y un tiempo de recuperación y probarlas.
- Tratar secretos sin exponerlos y aplicar el mínimo privilegio.
- Estimar y acotar un costo y limpiar los recursos sobrantes con seguridad.
- Probar un trabajo en condiciones de hardware limitado.

## El hilo entre las clases

Las clases de los cuatro entornos enseñan que el lugar importa. De ahí sale la necesidad de describir el entorno, que es lo que resuelven los entornos reproducibles y las dependencias bloqueadas. Cuando la descripción no basta, los contenedores empaquetan el entorno entero, y la clase de contenedores opcionales recuerda que es una herramienta, no una obligación.

La integración continua toma esa descripción y la ejecuta en cada cambio. Para que no sea lenta, necesita cachés. Para que sea honesta, necesita una matriz de sistemas. Para que sea segura, necesita secretos bien gestionados. Y lo que produce, el artefacto, puede publicarse como sitio estático.

Una vez publicado algo, hay que saber qué le ocurre. Eso es observabilidad, con sus tres señales. Y hay que saber cuánto consume y cuánto cuesta: recursos, perfiles, presupuesto y escalado. El perfil es el dato de partida de la capacidad, y la capacidad es el dato de partida del costo.

Finalmente, todo lo que se crea hay que cuidarlo y poder reponerlo. Los backups y las restauraciones probadas dan la tranquilidad, la limpieza evita que crezca lo inútil y las pruebas en hardware limitado cierran el círculo preguntando si lo construido es accesible. El hilo es una sola pregunta repetida desde ángulos distintos: ¿puedo describirlo, ejecutarlo, vigilarlo, pagarlo y recuperarlo?

## Debates abiertos y límites

**¿Contenedores siempre o solo a veces?** Hay quien los usa como norma y quien los reserva para casos concretos. Los argumentos a favor son la repetibilidad y el aislamiento. En contra, la complejidad añadida y el consumo. Esta guía adopta una postura prudente: opcional y justificado, pero es una opinión de diseño y no una verdad cerrada.

**¿Cuánta disponibilidad es suficiente?** No existe una cifra universal. Depende de lo que cuesta una caída frente a lo que cuesta evitarla, y eso varía de un servicio a otro.

**¿Nube o equipo propio?** La respuesta depende del uso, del tamaño, de la experiencia del equipo y de los precios del momento. Los precios y condiciones deben verificarse con fuente primaria vigente; nada de lo aquí escrito es una recomendación de contratación.

**¿Actualizar rápido o bloquear?** Actualizar pronto reduce vulnerabilidades pero aumenta el riesgo de roturas. Bloquear da estabilidad pero acumula deuda. No hay punto óptimo universal; hay políticas que se justifican.

**Límites del bloque.** Es una introducción conceptual. No sustituye la formación en administración de sistemas, seguridad ni operación de servicios críticos, y no ofrece asesoría legal, tributaria o financiera. Las herramientas nombradas pueden cambiar. Y como ya se dijo, las clases son fichas por desarrollar; nada aquí se declara completo ni revisado por una persona independiente.

## Cómo estudiar el bloque

Una ruta razonable es seguir el orden del mapa. Empieza con la fase del núcleo conceptual, un entorno cada vez, y prueba lo que leas en tu propia máquina. Dedica una sesión a cada pieza: contenedores, CI, observabilidad, recursos, copias y despliegue estático.

En la segunda fase, elige un proyecto pequeño tuyo y aplícale cada clase. Declara su entorno, bloquea sus dependencias, perfílalo, súbelo a una integración continua, añade una caché, mide su consumo y escribe cómo se restauraría. Aprenderás más con un proyecto real y pequeño que con diez ejemplos ajenos.

Tres consejos prácticos. Escribe un cuaderno de bitácora con lo que cambias. Mide antes de afirmar. Y ensaya una restauración al menos una vez, aunque sea con datos de juguete: es la lección que más se recuerda.

Si dispones de poco tiempo, las clases de recursos, perfiles, copias con restauración probada y secretos son las de mayor retorno. Si tu equipo es modesto, empieza por Chromebook y pruebas en hardware limitado y úsalas como filtro para el resto.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando, sin mirar los apuntes, cumplas lo siguiente. Sabes explicar con tus palabras la diferencia entre repetir y reproducir. Eres capaz de partir de un proyecto sin documentar y dejarlo con su entorno declarado y sus dependencias bloqueadas. Has configurado, aunque sea en pequeño, una comprobación automática que se ejecuta en cada cambio.

Has medido el perfil de un trabajo, con su pico de memoria y varias repeticiones. Has calculado con números el tiempo de restauración de una copia y, mejor aún, has hecho una restauración de prueba. Sabes decir dónde viven los secretos de tu proyecto y que no están en el repositorio.

Puedes estimar un costo con una tarifa y un uso, y defender una decisión sobre contenedores con argumentos. Has contestado la [autoevaluación del bloque](AUTOEVALUACION.md) y entiendes cada respuesta, no solo la tuya. Y por último, tienes claro lo que este bloque no hace: no sustituye a la práctica ni a la documentación oficial de cada herramienta.

## Referencias

- Humble, J. y Farley, D., *Continuous Delivery*: libro clásico sobre automatización de construcción, pruebas y entrega. Consulta en línea no verificada de la edición concreta.
- Beyer, B., Jones, C., Petoff, J. y Murphy, N. (eds.), *Site Reliability Engineering*: obra colectiva sobre operación de servicios, disponibilidad y observabilidad. Consulta en línea no verificada.
- Documentación oficial de `uv`, de `pnpm` y de Python sobre entornos y archivos de bloqueo: consulta en línea no verificada de la versión usada.
- Little, J. D. C., artículo sobre la relación entre llegadas, tiempo de servicio y número de elementos en un sistema (conocida como ley de Little). Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B73 Sistemas transaccionales](../B73/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B75 Interfaces educativas →](../B75/README.md)**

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
