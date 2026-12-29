<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 91 — Seguridad informática

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1753 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1753-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B90 Aleatoriedad y futuro cuántico](../B90/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B92 Criptografía →](../B92/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 91 — Seguridad informática](../../assets/diagramas/bloques/B91.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque enseña a proteger sistemas de información. Lo hace desde un solo lugar: el de quien construye, opera o mantiene un sistema propio, o uno sobre el que tiene autorización expresa. Aquí no se estudia cómo entrar en sistemas ajenos. Se estudia cómo pensar, diseñar, vigilar y reparar para que un sistema aguante mejor los fallos, los errores humanos y los abusos.

La palabra «seguridad» suele despertar imágenes de candados, hackers encapuchados y contraseñas con símbolos raros. La realidad es más sobria. Casi toda la seguridad útil consiste en hacer buenas preguntas y en tomar decisiones pequeñas y consistentes. ¿Qué tengo que valga la pena proteger? ¿Qué podría salir mal? ¿Quién debería poder hacer qué? ¿Cómo me enteraría si algo falla? ¿Qué haría entonces?

El bloque recorre veintisiete temas. Empieza con los cimientos: activos, amenazas, autorización y mínimo privilegio. Sigue con los secretos, las dependencias, la lista de componentes de un programa y la validación de lo que entra. Después trata el registro de eventos y la respuesta a incidentes. La segunda mitad profundiza y conecta: modelado de amenazas, fronteras de confianza, autenticación, segundo factor, gestión de secretos, cadena de suministro, seguridad de interfaces, configuración, copias, continuidad, pruebas autorizadas, privacidad por diseño y divulgación responsable.

Hay una idea que atraviesa todo. La seguridad no es un estado que se alcanza y se guarda. Es una práctica continua que se parece más a la higiene o al mantenimiento de un edificio que a una cerradura. Nunca se llega a «estar seguro del todo». Lo que sí se puede es saber qué riesgos se aceptan, cuáles se reducen y cuáles se vigilan.

Este bloque es defensivo y educativo. No contiene recetas para atacar, para saltarse controles ni para obtener acceso que no te corresponde. Cuando se habla de cómo piensa un atacante, se hace para entender qué proteger, nunca para que el lector ensaye nada fuera de su propio entorno. Todo ejercicio sugerido ocurre sobre datos sintéticos y sistemas tuyos.

Otra aclaración, esta vez sobre azar. Muchas defensas se apoyan en números aleatorios, pero ningún método de IA ni de computación cuántica «adivina» un valor genuinamente aleatorio generado de forma correcta. Cuando aquí se calcula cuánto cuesta adivinar una clave, se hace con aritmética sencilla sobre el tamaño del espacio de posibilidades, no con predicciones sobre generadores ajenos.

## Por qué está en ese lugar de la ruta

El bloque depende de [B71 — Arquitectura de software](../B71/README.md). La razón es práctica. No se puede proteger bien lo que no se entiende. Para razonar sobre fronteras de confianza hay que saber qué son los componentes, las capas, los servicios y las interfaces. Para decidir dónde validar una entrada hay que saber por dónde circulan los datos. Para planificar una recuperación hay que saber qué depende de qué.

Piensa en una casa. Antes de elegir cerraduras conviene saber cuántas puertas tiene, dónde están las ventanas y qué hay en cada habitación. La arquitectura de software es ese plano. La seguridad informática es la decisión de qué puertas llevan cerradura, cuáles tienen alarma y cuáles se tapian.

El bloque también toma ideas de otras partes del programa. De la estadística y la probabilidad viene la manera de pensar el riesgo como una combinación de cuánto puede pasar y cuánto duele. De la aritmética viene la comodidad con órdenes de magnitud, que sirve para comparar el esfuerzo de adivinar una clave corta con el de adivinar una larga. De la teoría de la información vendrá la noción de bits de incertidumbre, que aquí se usa de forma intuitiva.

Hacia delante, este bloque prepara el terreno para [B92 — Criptografía](../B92/README.md). Aquí se aprende cuándo hace falta cifrar, firmar o derivar una clave y qué puede salir mal alrededor de esas herramientas. Allí se estudian las herramientas mismas. Por eso en este bloque no se desarrollan algoritmos: se usan como piezas de un sistema y se hace hincapié en que casi nunca se rompe la matemática, sino la forma de usarla.

También enlaza con [B90 — Aleatoriedad y futuro cuántico](../B90/README.md), que aclara qué significa que un valor sea impredecible. Esa aclaración respalda las advertencias que verás aquí sobre generar claves y códigos con fuentes de azar adecuadas, y no con inventos caseros.

## Antes de empezar

No necesitas ser programador experto ni administrador de sistemas. Sí conviene tener claras cuatro cosas.

La primera es la idea de arquitectura de software de B71: un sistema se divide en partes que se hablan entre sí. Con eso basta para entender las fronteras de confianza y las capas.

La segunda es una comodidad básica con potencias y logaritmos en base dos. Se usan para contar posibilidades. Si una clave tiene ocho caracteres y cada uno puede ser una de sesenta y dos opciones, el número total de claves es sesenta y dos elevado a ocho. No hará falta más.

La tercera es haber visto alguna vez un archivo de configuración, un registro de eventos o una línea de comandos. No hace falta dominarlos; basta con que no te asusten.

La cuarta es una actitud. Practicarás sobre cosas tuyas: una máquina virtual, un repositorio de prueba, una cuenta de laboratorio creada para eso. No uses este material para probar sistemas de terceros. Probar un sistema ajeno sin permiso escrito puede ser ilegal y puede causar daño real, aunque la intención sea buena. La clase sobre pruebas autorizadas lo explica con detalle.

Una nota de honestidad sobre el estado del material. El temario de este bloque está revisado, pero las clases que lo componen son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Esta guía es el mapa completo del terreno, no el terreno recorrido.

## Mapa del bloque

El bloque tiene veintisiete clases en dos fases. La primera, el núcleo conceptual, reúne diez clases y fija el vocabulario y las prácticas básicas. La segunda, de profundización y transferencia, reúne diecisiete clases y vuelve a los mismos temas con más detalle y en contextos nuevos.

```mermaid
flowchart TD
    A[Activos: qué proteger] --> T[Amenazas: qué puede fallar]
    T --> M[Modelado de amenazas y fronteras de confianza]
    M --> I[Identidad: autenticación, MFA, autorización, mínimo privilegio]
    M --> D[Datos y código: secretos, entradas, APIs, dependencias, SBOM]
    I --> O[Operación: configuración, registros, copias]
    D --> O
    O --> R[Respuesta a incidentes y continuidad]
    R --> P[Pruebas autorizadas, privacidad por diseño, divulgación responsable]
    P --> A
```

Léelo de arriba abajo. Primero se decide qué importa y qué lo amenaza. Después se dibuja el sistema y se marcan las fronteras. A partir de ahí hay dos ramas que se trabajan en paralelo: la de las personas y las cuentas, y la de los datos y el código. Ambas desembocan en la operación diaria. Cuando algo falla, entra en juego la respuesta. Y lo aprendido vuelve al principio, porque cambia la lista de lo que hay que proteger.

El diagrama siguiente muestra la misma idea desde otro ángulo: las capas de defensa.

![Defensa en capas alrededor de un activo, de los datos a las personas y procesos](../../assets/diagrams/B91/01-capas-de-defensa.svg)

En el centro está el activo, que es aquello que da valor al sistema: una base de datos de clientes, una clave de firma, la disponibilidad de un servicio. Alrededor hay cinco capas. La de datos incluye el cifrado y el manejo de secretos. La de aplicación incluye la validación de entradas y las dependencias. La de identidad y acceso incluye autenticación, segundo factor y mínimo privilegio. La de infraestructura incluye configuración, parches y copias. La exterior son personas y procesos: formación, revisiones y respuesta a incidentes.

La lección de la figura es que ninguna capa es perfecta. Una validación puede tener un fallo. Una cuenta puede quedar con permisos de más. Pero si hay varias capas, un fallo en una no significa pérdida total. Esta idea se llama defensa en profundidad y vuelve en casi todas las clases.

La segunda figura muestra el ciclo en el tiempo.

![Ciclo de seguridad con cuatro etapas: modelar, operar, responder y aprender](../../assets/diagrams/B91/02-ciclo-de-seguridad.svg)

Las cuatro etapas se encadenan con flechas y forman un círculo. Lo que se aprende al recuperarse de un fallo cambia el siguiente modelado. En el centro, con línea discontinua, aparece la frontera de confianza, porque en cada etapa hay que preguntarse dónde cambia quién tiene el control. Una petición que llega desde internet cruza una frontera. Un dato que viene de un archivo subido por un usuario también.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B91-C01 — Activos](B91-C01.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C02 — Amenazas](B91-C02.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C03 — Autorización](B91-C03.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C04 — Mínimo privilegio](B91-C04.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C05 — Secretos](B91-C05.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C06 — Dependencias](B91-C06.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C07 — SBOM](B91-C07.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C08 — Validación de entrada](B91-C08.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C09 — Registro](B91-C09.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C10 — Respuesta a incidentes](B91-C10.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C11 — Modelado de amenazas](B91-C11.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C12 — Fronteras de confianza](B91-C12.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C13 — Autenticación y autorización](B91-C13.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C14 — MFA y recuperación](B91-C14.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C15 — Gestión de secretos](B91-C15.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C16 — Principio de menor privilegio](B91-C16.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C17 — Seguridad de dependencias y cadena de suministro](B91-C17.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C18 — SBOM y procedencia](B91-C18.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C19 — Validación de entradas](B91-C19.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C20 — Seguridad de APIs](B91-C20.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C21 — Registros sin datos sensibles](B91-C21.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C22 — Configuración segura](B91-C22.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C23 — Protección de copias](B91-C23.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C24 — Continuidad y recuperación](B91-C24.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C25 — Pruebas autorizadas](B91-C25.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C26 — Privacidad por diseño](B91-C26.md) | 📝 ficha (por desarrollar) | B71 |
| [B91-C27 — Divulgación responsable](B91-C27.md) | 📝 ficha (por desarrollar) | B71 |
<!-- clases:fin -->

## Clase por clase

Cada ficha describe qué se estudia, no una clase ya escrita. Salvo las que la tabla anterior marque como desarrolladas, son temarios por desarrollar.

### B91-C01 — Activos

La pregunta es qué estamos protegiendo exactamente. Un activo es cualquier cosa que tiene valor para la organización o para las personas: datos, equipos, cuentas, reputación, tiempo de servicio. La idea central es que sin una lista de activos no se puede priorizar. Si todo es crítico, nada lo es.

Un ejemplo breve: una tienda pequeña tiene un catálogo público, una lista de clientes con direcciones y una clave para cobrar. El catálogo se puede copiar sin gran daño. La lista de clientes obliga a cuidar la privacidad. La clave de cobro permite mover dinero. Los tres son activos, pero merecen cuidados distintos.

Lo que más cuesta es el trabajo de inventariar, que parece aburrido y se pospone. Esta clase abre el bloque y se conecta con amenazas, porque una amenaza solo tiene sentido frente a un activo.

### B91-C02 — Amenazas

Aquí se pregunta qué puede salir mal y por qué. Una amenaza es una causa posible de daño a un activo. Puede ser un error humano, un fallo técnico, un descuido de un proveedor o un abuso deliberado. La idea central es separar tres cosas: la amenaza, la debilidad que le permite actuar y el daño que resultaría.

Ejemplo: una copia de seguridad guardada en el mismo disco que el original. La amenaza es el fallo del disco. La debilidad es que la copia comparte destino. El daño es perder ambas. Con ese esquema se ve que arreglar la debilidad reduce el riesgo aunque la amenaza siga existiendo.

Cuesta resistir la tentación de pensar solo en atacantes. La mayoría de los incidentes reales nacen de errores y descuidos. Esta clase da entrada a los modelos de amenazas de la segunda fase.

### B91-C03 — Autorización

La pregunta es quién puede hacer qué sobre qué. Autorizar es decidir si una identidad ya conocida tiene permiso para una acción concreta sobre un recurso concreto. La idea central es que el permiso se comprueba en cada acción y en el lado que controlas, nunca confiando en lo que dice el cliente.

Ejemplo: un usuario consulta la factura número 120. El sistema debe comprobar que esa factura es suya, no solo que el usuario inició sesión. Olvidar esa segunda comprobación es uno de los fallos más comunes en aplicaciones.

Suele costar distinguir autorización de autenticación, que se tratan por separado más adelante. Esta clase se apoya en activos y prepara el mínimo privilegio.

### B91-C04 — Mínimo privilegio

La pregunta es cuánto poder conviene dar. El principio dice que cada persona, programa o servicio debe tener solo los permisos necesarios para su tarea, y solo mientras los necesita. La idea central es que un permiso que no existe no puede abusarse ni por error ni por mala intención.

Ejemplo: un programa que genera informes solo necesita leer una tabla. Si se le da permiso de escritura «por si acaso», un error en el programa podría borrar datos. Con permiso de solo lectura, el peor caso es mucho menor.

Cuesta porque dar más permisos es cómodo y quitarlos exige conocer el uso real. Conecta con autorización y con la clase posterior que lo retoma en contextos de nube y automatización.

### B91-C05 — Secretos

La pregunta es cómo manejar lo que debe permanecer reservado: contraseñas, claves de interfaces, certificados, llaves de firma. Un secreto es un valor cuyo conocimiento da poder. La idea central es que los secretos no viven en el código, no se envían por canales de chat y se pueden rotar, es decir, cambiar sin romper el sistema.

Ejemplo: una clave de servicio escrita dentro de un archivo que luego se sube a un repositorio público. Aunque se borre después, queda en el historial. La respuesta correcta es revocarla y emitir otra, no solo borrar la línea.

Cuesta aceptar que la rotación es parte normal de la vida, no una emergencia. Esta clase se amplía en la de gestión de secretos y se apoya en lo que verás en criptografía.

### B91-C06 — Dependencias

La pregunta es qué código ajeno usa tu programa y qué pasa si ese código falla. Casi todo software moderno se construye con bibliotecas de terceros. La idea central es que cada dependencia es confianza delegada, y que esa confianza se extiende a las dependencias de las dependencias.

Ejemplo: un proyecto pequeño declara diez bibliotecas. Al instalarlas, se descargan cientos de piezas indirectas. Si una de ellas tiene un fallo conocido, tu programa lo hereda sin que lo hayas escrito.

Cuesta porque actualizar rompe cosas y no actualizar acumula riesgo. Esta clase se continúa con la lista de componentes y con la cadena de suministro.

### B91-C07 — SBOM

La pregunta es cómo saber de qué está hecho un programa. Una SBOM, o lista de materiales de software, es un inventario legible por máquinas de los componentes y versiones que forman un producto. La idea central es la misma de una etiqueta de ingredientes: si aparece un aviso sobre un componente, puedes saber de inmediato si lo usas.

Ejemplo: se publica un fallo en la versión 2.3 de una biblioteca de imágenes. Con la lista a mano, buscas esa versión y respondes en minutos. Sin ella, revisas proyecto por proyecto.

Cuesta mantenerla actualizada y decidir qué detalle incluir. Se conecta con dependencias y con la clase de procedencia, que añade el origen verificable de cada pieza.

### B91-C08 — Validación de entrada

La pregunta es cómo tratar lo que llega desde fuera. Todo dato que cruza una frontera de confianza puede ser incorrecto, inesperado o malicioso. La idea central es comprobar forma, tipo, rango y longitud antes de usarlo, y preferir listas de lo permitido a listas de lo prohibido.

Ejemplo: un campo de edad debe ser un entero entre 0 y 130. Si llega «-5» o un texto largo, se rechaza con un mensaje claro y se registra el rechazo sin guardar el valor sospechoso completo.

Cuesta porque los datos válidos tienen muchas formas, y porque validar no sustituye a tratar los datos de forma segura después. Esta clase se amplía en validación de entradas y en seguridad de interfaces.

### B91-C09 — Registro

La pregunta es qué dejar anotado para poder entender lo ocurrido. Un registro, o log, es la bitácora de eventos de un sistema: accesos, errores, cambios. La idea central es que un buen registro responde quién, qué, cuándo y desde dónde, con la hora y el resultado.

Ejemplo: si una cuenta falla veinte veces seguidas al iniciar sesión, el registro permite detectarlo y actuar. Sin registro, el hecho pasa inadvertido.

Cuesta equilibrar el detalle con la privacidad, porque anotar demasiado crea otro riesgo. Esta clase se complementa con la de registros sin datos sensibles y con la de respuesta a incidentes.

### B91-C10 — Respuesta a incidentes

La pregunta es qué hacer cuando algo ya salió mal. Un incidente es un evento que compromete o amenaza un activo. La idea central es tener un plan antes de necesitarlo: quién decide, a quién se avisa, cómo se contiene el daño y cómo se recupera el servicio.

Ejemplo: se detecta que una clave pudo filtrarse. El plan indica revocarla, emitir otra, revisar los registros del periodo y avisar a quien corresponda. Improvisar esos pasos bajo presión produce errores.

Cuesta porque nadie quiere ensayar el desastre. Se conecta con registros, copias y continuidad, y cierra el núcleo conceptual.

### B91-C11 — Modelado de amenazas

La pregunta es cómo pensar en lo que puede fallar antes de construir. El modelado de amenazas es un ejercicio estructurado: se dibuja el sistema, se marcan sus partes y se examina cada una buscando qué podría ir mal y qué se hará al respecto. La idea central es que es más barato corregir un diseño en papel que un sistema en producción.

Ejemplo: al dibujar un formulario de contacto aparece que envía datos a un servicio externo. Eso plantea preguntas inmediatas sobre qué datos salen y qué pasa si ese servicio cae.

Cuesta empezar sin ser exhaustivo. Se apoya en activos y amenazas, y se enlaza con las fronteras de confianza.

### B91-C12 — Fronteras de confianza

La pregunta es dónde cambia el nivel de confianza. Una frontera de confianza es el punto en que los datos o las órdenes pasan de una zona con un nivel de control a otra con otro distinto. La idea central es que en cada cruce hay que comprobar, no suponer.

Ejemplo: el navegador de un usuario y tu servidor están a ambos lados de una frontera. Todo lo que el navegador envía debe tratarse como no confiable, aunque venga de tu propia página.

Cuesta ver las fronteras interiores, como la que separa un servicio interno de otro. Esta clase da forma concreta al modelado y a la validación.

### B91-C13 — Autenticación y autorización

La pregunta es cómo se demuestra quién eres y qué se te permite después. Autenticar es verificar una identidad; autorizar es decidir qué puede hacer esa identidad. La idea central es que son dos pasos distintos y que confundirlos produce fallos.

Ejemplo: iniciar sesión con usuario y clave autentica. Que luego solo puedas ver tus propios pedidos es autorización. Un sistema puede autenticar bien y autorizar mal.

Cuesta porque en las bibliotecas ambos pasos suelen venir mezclados. Esta clase retoma la clase de autorización con más profundidad y prepara el segundo factor.

### B91-C14 — MFA y recuperación

La pregunta es cómo reforzar el inicio de sesión y qué hacer cuando alguien pierde el acceso. La autenticación multifactor, o MFA, combina al menos dos tipos de prueba: algo que sabes, algo que tienes o algo que eres. La idea central es que la recuperación de cuenta es tan importante como el acceso, porque suele ser el eslabón más débil.

Ejemplo: un usuario pierde su teléfono. Si el procedimiento de recuperación solo pide una pregunta fácil de averiguar, el segundo factor deja de valer.

Cuesta equilibrar comodidad y protección. Se conecta con la clase anterior y con la de privacidad por diseño.

### B91-C15 — Gestión de secretos

La pregunta es cómo organizar secretos a escala. Cuando hay muchos servicios y entornos, se necesita un lugar controlado donde guardarlos, un registro de quién los usa y una rutina de rotación. La idea central es separar el secreto del código y entregarlo en tiempo de ejecución con acceso limitado.

Ejemplo: en lugar de copiar una clave en cada servidor, los servicios la piden a un almacén protegido que registra cada petición.

Cuesta pasar del «funciona» al «funciona y se puede rotar». Retoma la clase de secretos y se apoya en el mínimo privilegio.

### B91-C16 — Principio de menor privilegio

La pregunta es cómo aplicar el mínimo poder en sistemas reales y cambiantes. Aquí se estudia cómo se revisan permisos con el tiempo, cómo se otorgan accesos temporales y cómo se separan funciones. La idea central es que los permisos se acumulan si nadie los poda.

Ejemplo: una persona cambia de equipo y conserva los accesos del anterior. A los seis meses tiene más poder del que necesita. Una revisión periódica lo corrige.

Cuesta porque exige disciplina de proceso, no solo de técnica. Es la ampliación natural de la clase de mínimo privilegio.

### B91-C17 — Seguridad de dependencias y cadena de suministro

La pregunta es cómo confiar en todo lo que se incorpora al producto. La cadena de suministro de software incluye bibliotecas, herramientas de construcción, repositorios y proveedores. La idea central es que un eslabón débil afecta a todo lo que viene después.

Ejemplo: un paquete popular cambia de mantenedor y publica una versión con comportamiento inesperado. Fijar versiones y revisar cambios reduce la sorpresa.

Cuesta equilibrar la velocidad de actualización con la prudencia. Amplía la clase de dependencias y precede a la de procedencia.

### B91-C18 — SBOM y procedencia

La pregunta es cómo comprobar de dónde viene cada pieza y que no fue alterada. La procedencia es el registro verificable de cómo y por quién se produjo un componente. La idea central es unir el inventario con pruebas de origen, por ejemplo firmas.

Ejemplo: antes de desplegar, el sistema verifica que el paquete coincide con el publicado por su autor.

Cuesta porque los ecosistemas varían y las herramientas evolucionan; cualquier detalle concreto debe contrastarse con la documentación vigente. Retoma la clase de SBOM.

### B91-C19 — Validación de entradas

La pregunta es cómo sistematizar la validación en todo el sistema. Ya no se trata de un campo, sino de una política: dónde se valida, con qué reglas y qué se hace al rechazar. La idea central es centralizar las reglas para no olvidar ningún punto de entrada.

Ejemplo: un servicio recibe datos de un formulario, de un archivo y de otro servicio. Los tres pasan por la misma capa de comprobación.

Cuesta cubrir todos los canales, incluidos los poco obvios como nombres de archivo o cabeceras. Amplía la clase de validación de entrada.

### B91-C20 — Seguridad de APIs

La pregunta es cómo proteger las interfaces que otros programas usan. Una API expone operaciones; cada una es una puerta. La idea central es combinar autenticación, autorización por recurso, validación, límites de uso y registros.

Ejemplo: una operación «ver pedido» debe comprobar que el pedido pertenece a quien lo pide, y limitar cuántas consultas por minuto acepta una cuenta.

Cuesta porque las interfaces crecen rápido y se documentan poco. Reúne lo visto sobre autorización, entradas y registros.

### B91-C21 — Registros sin datos sensibles

La pregunta es cómo registrar sin crear un nuevo problema. Los registros pueden acabar con contraseñas, números personales o claves si nadie lo evita. La idea central es decidir de antemano qué no se anota y enmascarar lo que deba aparecer de forma parcial.

Ejemplo: en lugar de guardar un correo completo se guarda su primera letra y el dominio, lo suficiente para depurar sin exponer a la persona.

Cuesta porque los errores se escriben automáticamente y pueden arrastrar datos. Retoma la clase de registro con el enfoque de privacidad.

### B91-C22 — Configuración segura

La pregunta es cómo dejar un sistema bien ajustado desde el inicio. Muchos incidentes nacen de ajustes por defecto, puertos abiertos o cuentas de prueba olvidadas. La idea central es partir de una base mínima y endurecida, y comprobar que no se desvía con el tiempo.

Ejemplo: un panel de administración que queda accesible desde cualquier red porque nadie cambió el valor inicial.

Cuesta mantener la coherencia entre entornos. Se conecta con mínimo privilegio y con copias.

### B91-C23 — Protección de copias

La pregunta es cómo hacer que las copias de seguridad sirvan de verdad. Una copia que puede ser borrada o alterada junto con el original no protege. La idea central es separar las copias, controlar quién accede a ellas y cifrarlas cuando contienen datos sensibles.

Ejemplo: copias nocturnas guardadas en un lugar distinto, con permisos de solo escritura para el proceso que las crea.

Cuesta recordar que las copias también son un activo con datos. Prepara la clase de continuidad.

### B91-C24 — Continuidad y recuperación

La pregunta es cuánto tiempo y cuántos datos se pueden perder. Se definen dos metas: el tiempo máximo de recuperación y la antigüedad máxima aceptable de los datos recuperados. La idea central es que una recuperación no probada es solo una esperanza.

Ejemplo: si las copias se hacen cada seis horas, la pérdida máxima de datos es de seis horas. Si eso es inaceptable, hay que copiar más a menudo.

Cuesta ensayar de verdad. Reúne copias, registros y respuesta a incidentes.

### B91-C25 — Pruebas autorizadas

La pregunta es cómo comprobar la seguridad sin causar daño ni cometer una infracción. Una prueba autorizada tiene alcance, fechas y permiso escrito. La idea central es que la autorización es lo que separa una auditoría de una intrusión.

Ejemplo: antes de revisar una aplicación de un cliente se firma qué se puede probar, desde cuándo y con qué datos.

Cuesta aceptar los límites del permiso. Esta clase es deliberadamente conceptual y no enseña técnicas de ataque.

### B91-C26 — Privacidad por diseño

La pregunta es cómo evitar problemas de privacidad desde el principio. La idea central es recoger solo los datos necesarios, guardarlos el menor tiempo posible y dar control a las personas. El mejor dato protegido es el que nunca se recogió.

Ejemplo: un formulario que pide fecha de nacimiento completa cuando solo necesita saber si la persona es mayor de edad.

Cuesta porque los datos parecen útiles «por si acaso». Las normas aplicables dependen de la jurisdicción y deben consultarse en su texto vigente.

### B91-C27 — Divulgación responsable

La pregunta es qué hacer al encontrar un fallo en un sistema, propio o ajeno. La divulgación responsable es el proceso de avisar a quien puede corregirlo, darle tiempo razonable y coordinar la publicación. La idea central es proteger a los usuarios por encima del reconocimiento personal.

Ejemplo: quien descubre un fallo en una biblioteca de código abierto lo comunica al equipo por el canal indicado en su política de seguridad, sin difundirlo antes.

Cuesta porque los plazos y las normas varían según la organización. Cierra el bloque y vuelve a la cultura de aprender de cada fallo.

## Conceptos clave paso a paso

### Activo, amenaza, debilidad y riesgo

Estas cuatro palabras forman el esqueleto del bloque. Un activo es lo que vale. Una amenaza es lo que podría dañarlo. Una debilidad es el hueco por el que la amenaza actúa. El riesgo es la combinación de cuán probable es el daño y cuánto duele si ocurre.

Una forma sencilla de comparar riesgos es multiplicar una probabilidad estimada por un impacto en una escala que tú defines. El resultado no es una verdad física. Es una ayuda para ordenar y discutir. Si dos personas del equipo asignan números muy distintos, esa diferencia ya es información útil: señala que no se comparte la misma imagen del problema.

### Confidencialidad, integridad y disponibilidad

Son tres propiedades que se quieren conservar. La confidencialidad significa que solo ven la información quienes deben verla. La integridad significa que la información no cambia sin que se sepa y sin permiso. La disponibilidad significa que el sistema responde cuando se le necesita.

Rara vez se pueden maximizar las tres a la vez. Cifrar y aislar mucho mejora la confidencialidad, pero puede complicar el acceso legítimo. Replicar los datos en varios lugares mejora la disponibilidad, pero amplía la superficie que hay que cuidar. Decidir cuál pesa más en cada caso es una decisión de diseño, no un detalle técnico.

### Autenticar y autorizar

Autenticar responde a «¿quién eres?». Autorizar responde a «¿qué puedes hacer?». Una analogía: en la entrada de un edificio, el control de identidad es la autenticación; el que te indica a qué pisos puedes subir es la autorización.

La analogía tiene un límite. En un sistema informático la autorización debe comprobarse en cada acción, no solo en la entrada. Es como si cada puerta interior pidiera de nuevo la credencial. Olvidarlo produce el fallo conocido como acceso directo a objetos de otros usuarios, que consiste en que el sistema entrega un recurso porque se pidió su número, sin comprobar que pertenece a quien lo pide.

### Frontera de confianza

Imagina una aduana. Lo que viene del otro lado se revisa. Lo que ya está dentro, se supone revisado. Una frontera de confianza es una aduana interna de tu sistema.

La regla práctica es sencilla: los datos que cruzan una frontera se tratan como no confiables hasta que se validan. Esto incluye lo que manda un navegador, lo que contiene un archivo subido y lo que devuelve un servicio de terceros. También incluye, con menos obviedad, lo que envía otro servicio de tu propia empresa, porque puede haber sido comprometido o configurado mal.

### Defensa en profundidad

Es la idea de varias barreras independientes. Si una falla, la siguiente limita el daño. Recuerda la primera figura: datos, aplicación, identidad, infraestructura y personas.

Hay una trampa común. Poner muchas capas que dependen de lo mismo no da profundidad real. Si dos controles fallan por la misma causa, por ejemplo la misma clave compartida, funcionan como uno solo. La independencia es lo que cuenta.

### Mínimo privilegio y separación de funciones

El mínimo privilegio ya se ha explicado: cada pieza tiene solo el poder que necesita. La separación de funciones añade que una acción delicada no debería depender de una sola persona. Quien solicita un cambio no es quien lo aprueba.

Ambas ideas reducen el daño de un error y también el de un abuso interno. Su coste es cierta fricción. El arte está en que esa fricción caiga sobre lo que importa y no sobre cada tarea trivial.

### Secretos y su ciclo de vida

Un secreto nace, se usa, se rota y se retira. Cada etapa pide cuidado. Al nacer, se genera con una fuente de azar adecuada y con longitud suficiente. Al usarse, se entrega solo a quien lo necesita y no se escribe en registros. Al rotarse, se sustituye sin interrumpir el servicio. Al retirarse, se revoca para que ya no funcione.

El hábito más útil es suponer que algún día un secreto se filtrará y preparar el sistema para que cambiarlo sea un trámite corriente. Así, una filtración es una incomodidad y no una crisis.

### Superficie de ataque y cadena de suministro

La superficie de ataque es el conjunto de puntos por los que algo podría entrar o salir: puertos, interfaces, formularios, dependencias, cuentas. Reducirla es una de las formas más baratas de mejorar la seguridad. Lo que no está expuesto no puede fallar.

La cadena de suministro amplía esa superficie hacia atrás: todo lo que usas para construir y ejecutar tu software. La lista de materiales y la procedencia son los instrumentos para conocerla y comprobarla.

### Detectar, responder y recuperar

Prevenir no basta, porque algo se escapará. De ahí que existan tres actividades más. Detectar exige registros útiles y alguien que los mire. Responder exige un plan ensayado. Recuperar exige copias probadas y objetivos claros de tiempo y pérdida aceptables.

Un punto fino: el registro y la privacidad tiran en direcciones contrarias. Guardar más ayuda a investigar, pero aumenta el riesgo de exponer datos personales. La solución habitual es registrar hechos y no contenidos: que un acceso falló, desde qué lugar aproximado y a qué hora, sin guardar la clave que se escribió.

### Pruebas autorizadas y divulgación responsable

Probar tu propio sistema es sano. Probar el de otro sin permiso es un problema, aunque la intención sea ayudar. La autorización por escrito, con alcance y fechas, es lo que convierte una prueba en un servicio legítimo.

Cuando se encuentra un fallo, la divulgación responsable busca que se corrija antes de que se difunda. Los plazos y canales concretos dependen de cada organización y de la normativa aplicable; consúltalos en su política vigente y en una fuente primaria.

### Privacidad por diseño

Es la costumbre de preguntar, al diseñar, qué datos personales son indispensables. La respuesta honesta suele ser «menos de los que pensábamos». Recoger menos reduce el riesgo, el coste de almacenamiento y la carga de cumplir normas. Esas normas varían según el país y la fecha, así que ninguna se da aquí por universal.

## Ejemplos guiados

Los cálculos de esta sección se comprobaron con un pequeño programa en Python. Los datos son ficticios.

### Ejemplo 1: cuántas claves posibles hay

Queremos comparar tres formas de construir una clave. Para ello medimos el tamaño del espacio de posibilidades en bits. Un bit duplica el número de opciones. Si el espacio tiene N posibilidades equiprobables, los bits son log en base 2 de N.

Caso A: ocho caracteres elegidos al azar entre 62 símbolos (26 minúsculas, 26 mayúsculas y 10 dígitos). Cada carácter aporta log₂(62), que vale unos 5,954 bits. Para ocho caracteres, 8 × 5,954 = 47,63 bits.

Caso B: cuatro palabras elegidas al azar de una lista de 7.776 palabras. Cada palabra aporta log₂(7776) = 12,925 bits. Cuatro palabras dan 51,70 bits.

Caso C: seis palabras de la misma lista. 6 × 12,925 = 77,55 bits.

Conclusión: cuatro palabras al azar superan a ocho caracteres al azar y son más fáciles de recordar. Con seis palabras la diferencia es enorme: cada bit extra duplica el espacio, y 77,55 − 47,63 es casi 30 bits más, o sea más de mil millones de veces más posibilidades.

Una advertencia clave: estos números valen solo si la elección fue realmente aleatoria. Una clave elegida por una persona, aunque parezca rara, tiene mucha menos incertidumbre real. Y esto no es una predicción de nada ajeno, solo contar posibilidades.

### Ejemplo 2: limitar intentos cambia el juego

Un sistema pide un código de cuatro dígitos. Hay 10.000 códigos posibles. Si quien intenta adivinar solo puede hacer 3 intentos antes de un bloqueo, la probabilidad de acertar a ciegas es 3 / 10.000 = 0,0003, es decir 0,03 %.

Con un código de seis dígitos hay 1.000.000 de posibilidades, y con los mismos tres intentos la probabilidad baja a 3 / 1.000.000 = 0,000003.

Ahora imagina que no hubiera límite y que se pudieran hacer 1.000 intentos por segundo contra un espacio de 47,63 bits. Como promedio habría que recorrer la mitad del espacio. Esa mitad son 2^46,63 intentos, y a mil por segundo tomaría unos 3.453 años. Con 51,70 bits serían unos 57.998 años. Esas cifras son aritmética, no una receta: sirven para ver que el control importante no es solo la longitud de la clave, sino también limitar el ritmo de intentos y vigilar los fallos repetidos.

Lección: una defensa de tipo «límite de intentos» y una defensa de tipo «espacio grande» se complementan. Cada una compensa la debilidad de la otra.

### Ejemplo 3: cuántas dependencias hacen falta para heredar un fallo

Supón un proyecto con 200 dependencias, directas e indirectas. Imagina, como hipótesis de trabajo y sin que sea un dato real, que cada una tiene una probabilidad de 0,1 % de contener un fallo grave conocido en un año, y que son independientes.

La probabilidad de que ninguna lo tenga es 0,999 elevado a 200, que vale aproximadamente 0,8187. Por tanto, la probabilidad de que al menos una lo tenga es 1 − 0,8187 = 0,1813, o sea cerca de 18,1 %.

Si la probabilidad individual subiera a 0,5 %, la de «al menos una» sería 1 − 0,995^200 = 0,633, es decir 63,3 %.

La lección no es el número exacto, que es inventado para el ejercicio, sino la forma: muchas piezas con riesgos pequeños suman un riesgo grande. Por eso importa saber qué se usa (la lista de materiales) y poder reaccionar rápido.

### Ejemplo 4: ordenar riesgos con una tabla sencilla

Un equipo pequeño lista cuatro riesgos con estimaciones ficticias. Probabilidad anual estimada, impacto en escala de 1 a 10 y puntuación igual a probabilidad por impacto.

| Riesgo | Probabilidad | Impacto | Puntuación |
|---|---|---|---|
| A. Clave de servicio olvidada en el código | 0,30 | 2 | 0,60 |
| B. Pérdida del único disco de copias | 0,05 | 9 | 0,45 |
| C. Cuenta de administrador sin segundo factor | 0,10 | 5 | 0,50 |
| D. Fallo total del proveedor de alojamiento | 0,01 | 10 | 0,10 |

Ordenados de mayor a menor: A (0,60), C (0,50), B (0,45) y D (0,10). Pero mirar solo la puntuación engaña. El riesgo B tiene un impacto de 9, el más alto tras D, y puede amenazar la continuidad del negocio. Un equipo prudente podría tratarlo antes que C aunque su puntuación sea algo menor. La tabla ordena la conversación; no sustituye al criterio.

### Ejemplo 5: enmascarar datos en un registro

Queremos que un registro sirva para depurar sin guardar secretos. Escribimos una función que sustituye valores sensibles. Aplicada a la línea de ejemplo `login ok usuario=ana@ejemplo.org clave=Abc123 token=xyz`, el resultado fue:

`login ok usuario=a***@ejemplo.org clave=*** token=***`

El correo conserva la primera letra y el dominio, lo suficiente para saber a qué cuenta general se refiere. La clave y el token desaparecen del todo. Esto es mejor que guardar la línea completa y confiar en que nadie la lea.

Mira qué no resolvió el truco. Si el programa ya había escrito la línea original en otro sitio, por ejemplo en una consola o en un sistema de errores, el dato sigue expuesto. La regla sana es no incluir el secreto en el mensaje desde el origen y usar el enmascarado como segunda barrera.

### Ejemplo 6: disponibilidad y tiempo de caída

Un servicio promete una disponibilidad anual. Un año tiene 8.760 horas. Con 99 % de disponibilidad, el tiempo de caída permitido es 1 % de 8.760, o sea 87,6 horas, casi cuatro días. Con 99,9 %, son 8,76 horas. Con 99,99 %, son 0,876 horas, unos 52,6 minutos.

Cada «nueve» extra divide por diez el margen de caída, y suele costar bastante más construirlo. Preguntar cuántos nueves necesita realmente un servicio evita gastar de más o quedarse corto.

### Ejemplo 7: cuánto se puede perder con las copias

Si las copias se hacen cada 6 horas, en un día hay 24 / 6 = 4 copias. Si el sistema falla justo antes de la siguiente copia, se pierden hasta 6 horas de cambios. Esa cifra es la antigüedad máxima aceptable de datos recuperados si se restaura la última copia.

Si el negocio no tolera perder más de una hora, hay que copiar al menos cada hora, lo que da 24 copias al día. Y si el tiempo para restaurar una copia nunca se ha medido, el plan de recuperación es solo una suposición. Ensayar una restauración con datos de prueba es la única manera de saberlo.

### Ejemplo 8: un caso de análisis sin números

Una tienda pequeña guarda una clave de cobro dentro del código de su página, y el código vive en un repositorio compartido con un freelance. Analicemos con el esquema del bloque.

Activo: la capacidad de cobrar y los datos de pago. Amenaza: que la clave se use sin permiso. Debilidad: la clave está en el código y el código se comparte. Control inmediato: revocar la clave y emitir otra. Control estructural: guardarla en un almacén de secretos y dar al freelance solo acceso a lo que necesita. Detección: activar alertas sobre usos inusuales. Recuperación: tener un procedimiento escrito para rotarla en minutos.

Fíjate en que ninguna medida técnica sola resuelve el caso. Hace falta la combinación de diseño, acceso mínimo, registro y plan de respuesta, que es justo el recorrido del bloque.

## Errores frecuentes y malentendidos

**«Mi sistema es pequeño, nadie lo atacaría».** Muchos incidentes no son dirigidos. Herramientas automáticas buscan sistemas mal configurados sin fijarse en su tamaño. Además, los fallos internos y los errores humanos no distinguen entre grandes y pequeños.

**«La seguridad es cosa del equipo de seguridad».** Cada persona que escribe código, configura un servicio o comparte un archivo toma decisiones de seguridad. El equipo especializado ayuda, pero no puede estar en cada decisión.

**«Si lo ciframos, ya está».** El cifrado protege los datos en ciertos escenarios. No arregla permisos mal dados, claves mal guardadas ni entradas sin validar. Se estudia con detalle en B92.

**«Una contraseña con símbolos raros es una buena contraseña».** Lo que cuenta es la incertidumbre real. Una clave larga y aleatoria suele valer más que una corta con símbolos previsibles. Y ninguna clave sustituye a un segundo factor ni a un límite de intentos.

**«Validar en el navegador es suficiente».** El navegador está del lado del usuario, fuera de tu control. Sirve para ayudar al usuario, no para proteger el sistema. La validación que importa ocurre en el servidor.

**«Borré la clave del repositorio, problema resuelto».** El historial conserva versiones antiguas y pueden existir copias. Una clave expuesta se considera comprometida: se revoca y se reemplaza.

**«Los registros cuanto más completos, mejor».** Un registro con datos personales o secretos es un riesgo nuevo. Se registran hechos y se evita el contenido sensible.

**«Las copias de seguridad son un asunto de comodidad».** Una copia sin probar no es una garantía. Y una copia accesible con los mismos permisos que el original puede perderse junto con él.

**«Probar la seguridad de otros sin mala intención está bien».** Sin permiso, no. La autorización con alcance y fechas es lo que separa una prueba legítima de una intrusión, con consecuencias legales y técnicas posibles.

**«Cuando haya un incidente ya improvisaremos».** Bajo presión se cometen errores. El plan se escribe y se ensaya antes.

**«La inteligencia artificial o la computación cuántica pueden adivinar cualquier clave».** No es así para valores genuinamente aleatorios y de tamaño adecuado. El riesgo real suele estar en claves mal generadas, reutilizadas o filtradas, no en una predicción mágica.

**«Cumplir una lista de control equivale a estar seguro».** Las listas ayudan a no olvidar cosas, pero no sustituyen el análisis del sistema concreto. Cumplir es un mínimo, no una garantía.

## Glosario bilingüe

- **Activo (asset):** cualquier cosa con valor que se quiere proteger.
- **Amenaza (threat):** causa posible de daño a un activo.
- **Debilidad o vulnerabilidad (weakness, vulnerability):** hueco que permite que una amenaza cause daño.
- **Riesgo (risk):** combinación de probabilidad e impacto de un daño.
- **Confidencialidad, integridad, disponibilidad (confidentiality, integrity, availability):** las tres propiedades clásicas que se protegen.
- **Autenticación (authentication):** verificar quién es una identidad.
- **Autorización (authorization):** decidir qué puede hacer esa identidad.
- **Mínimo privilegio (least privilege):** dar solo los permisos necesarios.
- **Secreto (secret):** valor reservado cuyo conocimiento da poder.
- **Rotación (rotation):** sustituir un secreto por otro nuevo.
- **Dependencia (dependency):** código de terceros que usa tu programa.
- **Cadena de suministro (supply chain):** todo lo que interviene en construir y entregar el software.
- **SBOM (software bill of materials):** lista de materiales del software.
- **Procedencia (provenance):** registro verificable del origen de un componente.
- **Validación de entrada (input validation):** comprobar los datos que llegan antes de usarlos.
- **Frontera de confianza (trust boundary):** punto donde cambia el nivel de control.
- **Superficie de ataque (attack surface):** conjunto de puntos expuestos.
- **Registro (log):** bitácora de eventos del sistema.
- **Incidente (incident):** evento que compromete o amenaza un activo.
- **MFA (multi-factor authentication):** autenticación con más de un tipo de prueba.
- **Copia de seguridad (backup):** réplica de datos para poder recuperarlos.
- **Continuidad (continuity):** capacidad de seguir operando ante un fallo.
- **Prueba autorizada (authorized testing):** revisión de seguridad con permiso, alcance y fechas.
- **Privacidad por diseño (privacy by design):** incorporar la privacidad desde el diseño.
- **Divulgación responsable (responsible disclosure):** avisar de un fallo para que se corrija antes de difundirlo.
- **Modelado de amenazas (threat modeling):** ejercicio estructurado para anticipar fallos.

## Al terminar podrás

- Elaborar un inventario de activos de un sistema pequeño y explicar cuáles merecen más cuidado.
- Distinguir amenaza, debilidad y riesgo, y aplicar esa distinción a un caso.
- Separar autenticación de autorización y detectar dónde falta una comprobación.
- Aplicar el mínimo privilegio a una cuenta o servicio y justificar los permisos concedidos.
- Explicar el ciclo de vida de un secreto y qué hacer ante una filtración.
- Describir qué es una lista de materiales de software y para qué sirve ante un aviso de fallo.
- Diseñar reglas de validación para un formulario sencillo y decidir dónde aplicarlas.
- Proponer qué registrar y qué no, para depurar sin exponer datos sensibles.
- Redactar un plan breve de respuesta a incidentes con roles y pasos.
- Dibujar un modelo de amenazas básico con fronteras de confianza.
- Calcular, con aritmética sencilla, el tamaño de un espacio de claves y el efecto de limitar intentos.
- Definir metas de continuidad y comprobar si un esquema de copias las cumple.
- Explicar qué hace legítima una prueba de seguridad y cómo comunicar un hallazgo con responsabilidad.

## El hilo entre las clases

Las veintisiete clases cuentan una sola historia en cuatro actos.

El primer acto es entender qué hay en juego. Los activos y las amenazas fijan el vocabulario. Sin ellos, el resto parece una colección de reglas sin motivo. Con ellos, cada regla se lee como respuesta a una pregunta concreta.

El segundo acto es controlar quién hace qué. La autorización, el mínimo privilegio, la autenticación y el segundo factor forman una cadena. Primero se demuestra la identidad, luego se comprueba el permiso, y siempre se concede el menor poder posible. Los secretos entran aquí porque son lo que permite probar identidad entre programas.

El tercer acto es cuidar lo que entra y lo que se usa. Las entradas se validan, las interfaces se protegen y las dependencias se conocen gracias a la lista de materiales y a la procedencia. Las fronteras de confianza dan el criterio de dónde hacer cada comprobación.

El cuarto acto es operar y recuperarse. La configuración segura, los registros sin datos sensibles, las copias protegidas y la continuidad permiten vivir con el hecho de que algo fallará. La respuesta a incidentes es el pegamento. Las pruebas autorizadas, la privacidad por diseño y la divulgación responsable cierran el círculo: se prueba con permiso, se diseña recogiendo poco y se comunican los fallos para que otros también mejoren.

Cada clase de la segunda fase vuelve a una de la primera y la lleva más lejos. Autorización sirve de base a autenticación y autorización; mínimo privilegio, a menor privilegio; secretos, a gestión de secretos; dependencias y SBOM, a cadena de suministro y procedencia; validación de entrada, a validación de entradas y seguridad de APIs; registro, a registros sin datos sensibles; y respuesta a incidentes, a continuidad y recuperación. Esa estructura de espiral es deliberada: se entiende primero la idea y luego se aplica en contextos más reales.

## Debates abiertos y límites

La seguridad absoluta no existe. Esta frase es un lugar común, pero tiene consecuencias. Obliga a decidir qué riesgos se aceptan, y esa decisión es en parte técnica y en parte de valores. Quién la toma y con qué información es un tema abierto en toda organización.

Hay una tensión permanente entre seguridad y comodidad. Un segundo factor protege mejor, pero molesta. Una política de claves estricta se salta si nadie puede recordarla. Los diseños que ganan son los que hacen cómodo lo seguro, no los que castigan al usuario.

Otro debate es cuánta transparencia aplicar. Publicar una lista de materiales ayuda a quienes usan tu software, pero también muestra qué usas. Divulgar un fallo rápido protege a la comunidad, pero puede dar pistas antes de que exista un arreglo. No hay una respuesta universal; cada comunidad acuerda plazos y reglas, y conviene consultar sus políticas vigentes.

También se discute el equilibrio entre registro y privacidad. Más registros mejoran la investigación, pero conservan datos personales por más tiempo. Las normas de protección de datos varían por jurisdicción y fecha, y ninguna se presume universal. Este material no ofrece asesoría jurídica ni de cumplimiento; ante un caso real hay que consultar el texto vigente y a una persona cualificada.

Por último, hay límites del propio bloque. Es introductorio y defensivo. No cubre técnicas ofensivas, no sustituye una auditoría profesional ni una certificación, y no enseña a probar sistemas ajenos. Las cifras de los ejemplos son didácticas; no describen la frecuencia real de incidentes. Y las clases de este bloque están por desarrollar: el temario está revisado, pero falta redactarlas, ejecutarlas y someterlas a revisión humana independiente.

Sobre la inteligencia artificial y la computación cuántica, la posición honesta es modesta. Pueden influir en la forma de atacar y de defender, y conviene seguir su evolución en fuentes primarias. Pero no permiten predecir un valor genuinamente aleatorio generado de forma correcta. El énfasis práctico sigue estando en lo básico: generar bien, guardar bien, limitar bien y vigilar bien.

## Cómo estudiar el bloque

**Trabaja sobre un sistema tuyo.** Elige algo pequeño: una aplicación de prueba, un repositorio personal, una máquina virtual. En cada clase aplica la idea a ese mismo sistema. Al final tendrás un modelo de amenazas, un inventario y un plan de respuesta escritos por ti.

**Sigue el orden de las fases.** Haz primero las diez clases del núcleo y después las diecisiete de profundización. Cada clase de la segunda fase espera que recuerdes la de la primera con la que se corresponde.

**Escribe en lugar de solo leer.** Después de cada clase, anota en cinco líneas qué activo, qué amenaza y qué control viste. Esa costumbre vale más que releer.

**Haz las cuentas.** Repite los ejemplos 1, 2 y 6 con tus propios números. Verás cómo cambia el espacio de claves al añadir un carácter o una palabra, y cuánto margen de caída permite cada porcentaje de disponibilidad.

**Practica el hábito de preguntar «¿y si falla?».** Para cada control que diseñes, escribe qué pasa si no funciona. Si la respuesta es «todo se pierde», falta una capa.

**Usa las autoevaluaciones.** Tras cada fase, responde primero sin mirar y compara después. Si fallas una pregunta, vuelve a la clase correspondiente.

**Respeta los límites.** Practica solo sobre sistemas propios o autorizados. No pruebes servicios de terceros. Si dudas de si tienes permiso, no lo tienes.

**Contrasta con fuentes.** Todo dato concreto sobre normas, plazos, versiones o herramientas debe verificarse en la fuente primaria y en su fecha vigente.

## Para dar el bloque por cerrado

Puedes considerar el bloque cerrado cuando cumplas estos criterios.

Has elaborado por escrito, para un sistema propio, un inventario de activos y un modelo de amenazas con al menos una frontera de confianza señalada.

Puedes explicar con tus palabras la diferencia entre autenticar y autorizar y mostrar un ejemplo donde una falte.

Has revisado los permisos de una cuenta o servicio y los has reducido al mínimo necesario.

Tienes un plan de gestión de secretos: dónde viven, quién accede, cómo se rotan y qué haces si se filtran.

Sabes obtener la lista de componentes de un proyecto pequeño y sabes qué harías ante un aviso sobre uno de ellos.

Has escrito reglas de validación para al menos un punto de entrada y has verificado qué sucede con datos inválidos.

Tu registro de eventos incluye lo necesario para investigar y excluye contraseñas, claves y datos personales innecesarios.

Has definido metas de pérdida y tiempo de recuperación y has probado al menos una restauración con datos de prueba.

Has redactado un plan de respuesta a incidentes de una página y has simulado su ejecución sobre papel.

Puedes explicar qué convierte una prueba en autorizada y cómo comunicarías un hallazgo con responsabilidad.

Has respondido la autoevaluación con al menos ocho aciertos de diez, y has repasado las preguntas falladas.

Por último, un recordatorio de honestidad. Este cierre es un criterio de estudio, no una certificación. Ninguna clase de este bloque se declara completa sin revisión humana independiente.

## Referencias

Obras reales de carácter general, citadas de memoria. Toda cita o dato concreto debe contrastarse en la fuente original: consulta en línea no verificada.

- Ross Anderson, *Security Engineering: A Guide to Building Dependable Distributed Systems*, Wiley (varias ediciones). Libro general sobre ingeniería de seguridad. Consulta en línea no verificada.
- NIST, *Cybersecurity Framework* (marco de ciberseguridad del Instituto Nacional de Estándares y Tecnología de Estados Unidos), y NIST SP 800-61, guía de manejo de incidentes. Consulta en línea no verificada.
- OWASP Foundation, proyectos *Top 10* y *Cheat Sheet Series*, documentación abierta sobre seguridad de aplicaciones. Consulta en línea no verificada.
- Adam Shostack, *Threat Modeling: Designing for Security*, Wiley. Libro sobre modelado de amenazas. Consulta en línea no verificada.
- Jerome Saltzer y Michael Schroeder, «The Protection of Information in Computer Systems», *Proceedings of the IEEE*, 1975, donde se formulan principios de diseño como el mínimo privilegio. Consulta en línea no verificada.
- Proyectos abiertos de listas de materiales de software, como SPDX y CycloneDX, con su documentación pública. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B90 Aleatoriedad y futuro cuántico](../B90/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B92 Criptografía →](../B92/README.md)**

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
