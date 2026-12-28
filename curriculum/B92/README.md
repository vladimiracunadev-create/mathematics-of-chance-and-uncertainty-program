<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 92 — Criptografía

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1087 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1087-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B91 Seguridad informática](../B91/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B93 Auditoría de aleatoriedad →](../B93/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 92 — Criptografía](../../assets/diagramas/bloques/B92.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

La criptografía es el conjunto de técnicas matemáticas que permiten proteger información cuando no podemos confiar en el canal por el que viaja ni en todas las personas que lo rodean. Dicho así suena abstracto. Dicho de otro modo: es la caja de herramientas que nos deja contestar cuatro preguntas muy cotidianas. ¿Este mensaje llegó entero? ¿Lo escribió quien dice haberlo escrito? ¿Alguien más pudo leerlo? ¿Este número que me dan es de verdad impredecible?

Este bloque estudia esas cuatro preguntas desde un punto de vista **defensivo y educativo**. Vamos a entender cómo funcionan las piezas, para qué sirve cada una, cuándo no sirve y qué errores de uso las dejan inservibles. No vamos a escribir instrucciones para romper sistemas ajenos, ni para saltarse controles, ni para adivinar los números aleatorios de un sistema que no es nuestro. Todo lo que hagamos con código será sobre claves de prueba, datos ficticios y sistemas propios.

El bloque tiene diez temas centrales y diecisiete de profundización. Los centrales son el hash, el código de autenticación de mensajes (MAC), las firmas digitales, el cifrado, los generadores pseudoaleatorios seguros (CSPRNG), las semillas, el compromiso con revelación (commit-reveal), la gestión de claves, la agilidad criptográfica y la criptografía poscuántica. Los de profundización vuelven sobre ellos con más detalle: colisiones, cifrado autenticado, criptografía asimétrica, intercambio de claves, certificados, entropía, rotación de claves, custodia, pruebas de integridad de registros, estándares del NIST, migración híbrida, amenazas cuánticas y bibliotecas seguras.

Hay una idea que organiza todo lo demás, y conviene decirla desde el principio. La criptografía **no es una sola cosa**. Es una familia de herramientas, y cada herramienta garantiza una propiedad distinta. El hash detecta cambios. El MAC detecta cambios y además demuestra que quien lo calculó conocía una clave secreta. La firma digital hace lo mismo, pero cualquiera puede comprobarla. El cifrado oculta el contenido. El generador aleatorio fabrica los secretos de los que depende todo lo anterior. Si usas una herramienta para una propiedad que no ofrece, el sistema parece seguro y no lo es. Casi todos los fallos reales de seguridad que se cuentan en la literatura vienen de ahí, y no de que las matemáticas fallen.

La justificación de este bloque dentro del programa dice que la criptografía exige distinguir confidencialidad, autenticidad, entropía y migración. Conviene traducir esas cuatro palabras. La **confidencialidad** es que solo los autorizados lean. La **autenticidad** es saber de quién viene algo y que no lo han alterado. La **entropía** es la cantidad de incertidumbre real que tiene un secreto; sin ella, una clave larga puede ser adivinable. La **migración** es la capacidad de cambiar de algoritmo con el tiempo, porque ningún algoritmo vive para siempre.

Aquí aparece el vínculo con el resto del programa, que trata del azar y la incertidumbre. En criptografía la incertidumbre no es un adorno: es el recurso que se protege. Una clave es, en el fondo, una elección al azar entre muchísimas posibilidades, y su seguridad se mide con la misma matemática que mide el azar en los bloques de probabilidad. Por eso este bloque se apoya en la probabilidad clásica y en la teoría de números, además de en la seguridad informática.

Una advertencia sobre el estado del trabajo. El temario de las veintisiete clases está revisado, pero **son fichas por desarrollar**. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio: explica lo que se estudia en cada clase, cómo se conectan y qué se espera que domines. No es una clase terminada ni revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

El bloque B92 tiene tres prerrequisitos: [B07](../B07/README.md) (Teoría de números), [B16](../B16/README.md) (Probabilidad clásica) y [B91](../B91/README.md) (Seguridad informática). Cada uno aporta algo distinto.

De la **teoría de números** vienen la aritmética modular, los números primos y las potencias módulo un número. Con ellas se entiende por qué un sistema de clave pública funciona: hay operaciones que son fáciles de hacer y difíciles de deshacer. Sin esa base, la criptografía asimétrica parece magia. Con ella, se ve como una consecuencia de unas pocas propiedades de los enteros.

De la **probabilidad clásica** vienen el conteo, los espacios muestrales y, sobre todo, la intuición correcta sobre colisiones. La paradoja del cumpleaños, que se estudia en probabilidad, explica por qué un hash de 256 bits ofrece solo unos 128 bits de resistencia a colisiones. También vienen la idea de uniformidad (todas las claves igual de probables) y la de entropía como medida de incertidumbre.

De la **seguridad informática** vienen el modelo de amenazas, la distinción entre activo, vulnerabilidad y riesgo, y el principio de que un sistema es tan fuerte como su eslabón más débil. La criptografía rara vez se rompe por las matemáticas. Se rompe por una clave mal guardada, un número aleatorio mal generado o una biblioteca mal usada. Ese enfoque práctico llega de B91.

Después de B92 viene [B93](../B93/README.md), la auditoría de aleatoriedad. La conexión es directa. Aquí aprendes qué es un generador seguro y por qué una semilla mal elegida lo arruina. Allí aprenderás a **auditar** si una fuente de números se comporta como debe, con pruebas estadísticas y con criterios de evidencia. Conviene llegar a B93 sabiendo qué significa «impredecible» en sentido criptográfico, porque no es lo mismo que «pasa un test estadístico».

Hay otra razón para colocar este bloque aquí. Casi todo lo que cuenta como «prueba de imparcialidad» en sistemas con azar descansa en piezas criptográficas: compromisos con revelación, registros con integridad comprobable, firmas sobre resultados. Entender qué prueban y qué no prueban esas piezas evita dos errores opuestos. Uno es creer que un sello criptográfico demuestra honestidad total. El otro es descartarlo como un adorno inútil. La respuesta correcta está en el medio, y este bloque te da las herramientas para ubicarla.

Por último, el bloque es un buen lugar para ejercitar la humildad técnica. En criptografía, la regla de oro es no inventar tus propios algoritmos. Estudiarás cómo funcionan las piezas para saber **elegir y usar** bien las bibliotecas existentes, no para sustituirlas.

## Antes de empezar

Necesitas tres cosas de los bloques previos. De teoría de números, saber qué es el resto de una división y qué significa «módulo». De probabilidad, entender qué es una elección uniforme entre varias opciones y cómo se cuentan posibilidades. De seguridad informática, tener a mano la idea de amenaza: quién querría hacer qué, con qué recursos, y qué activo está en juego.

No hace falta saber programar a fondo. Los fragmentos de código son cortos y se ejecutan con la biblioteca estándar de Python. Usaremos `hashlib` para los resúmenes, `hmac` para los códigos de autenticación, `secrets` para los números aleatorios seguros y la aritmética de enteros de Python para los ejemplos pequeños de clave pública. Léelos como quien lee una receta: fíjate en la entrada, en la salida y en qué cambia cuando cambias la entrada.

Tres hábitos te servirán desde el primer día.

El primero es **preguntar siempre qué propiedad se quiere**. Antes de nombrar una herramienta, di en una frase qué quieres garantizar: «que nadie cambie este archivo sin que me entere», «que solo mi equipo pueda leerlo», «que el sorteo no se pueda manipular después de publicado». La herramienta sale de la frase, no al revés.

El segundo es **desconfiar de lo casero**. Si te descubres escribiendo tu propia función de cifrado o tu propio generador de números aleatorios para un uso real, detente. Hay bibliotecas revisadas durante años por especialistas. Lo tuyo, por ingenioso que sea, no ha pasado por esa revisión.

El tercero es **separar el algoritmo del secreto**. Un principio clásico de la disciplina dice que la seguridad no debe depender de que el atacante ignore cómo funciona el sistema, sino de que ignore la clave. Los algoritmos buenos son públicos y estudiados. Lo único que se guarda es la clave.

Sobre la notación. Los números grandes se escriben como potencias de dos, porque los bits son la unidad natural: 2^128 es el resultado de multiplicar el número 2 por sí mismo 128 veces, o sea, las combinaciones posibles de 128 posiciones con dos opciones cada una. Cuando veas «de 128 bits», piensa en «2 elevado a 128 posibilidades». El símbolo `|` en los diagramas y ejemplos significa «concatenar», es decir, pegar un dato a continuación de otro. El símbolo ⊕ (o-exclusivo, XOR) significa que cada bit se compara con el bit correspondiente y da uno si son distintos y cero si son iguales. Cada término técnico se explica la primera vez que aparece, y al final tienes un glosario bilingüe porque casi toda la literatura está en inglés.

Una última nota sobre el tono. La criptografía tiene fama de difícil, y en parte la merece, pero la dificultad está más en los detalles de implementación que en las ideas. Las ideas caben en una página. Aquí vamos a dedicar el tiempo a que esas ideas queden firmes y a que sepas **dónde se rompen** en la práctica.

## Mapa del bloque

El bloque tiene veintisiete clases en dos fases. La primera, **núcleo conceptual**, reúne diez clases que presentan las piezas una por una: hash, MAC, firmas, cifrado, CSPRNG, semillas, commit-reveal, gestión de claves, agilidad criptográfica y poscuántica. La segunda, **profundización y transferencia**, reúne diecisiete clases que vuelven sobre esas piezas con más detalle, las combinan y las llevan a situaciones reales.

Una forma útil de ordenar todo es por la pregunta que responde cada pieza. El diagrama siguiente agrupa las clases en cuatro familias: integridad y autenticidad, confidencialidad, aleatoriedad y secretos, y operación a largo plazo. Las flechas indican «es necesario para entender a».

```mermaid
flowchart TD
  H[Hash y colisiones] --> M[MAC y autenticación]
  H --> CR[Commit-reveal]
  H --> MK[Pruebas de integridad]
  R[CSPRNG y entropía] --> S[Semillas y no reutilización]
  R --> K[Gestión de claves]
  S --> C[Cifrado autenticado]
  M --> C
  K --> C
  K --> A[Criptografía asimétrica]
  A --> IK[Intercambio de claves]
  A --> F[Firmas y verificación]
  F --> PKI[Certificados y PKI]
  K --> ROT[Rotación, custodia y recuperación]
  A --> PQ[Poscuántica y NIST]
  PQ --> MIG[Migración híbrida]
  MIG --> AG[Agilidad criptográfica]
  AG --> IMP[Implementaciones seguras]
```

El primer diagrama de imagen resume lo más importante del bloque: qué garantiza cada herramienta y qué no. Léelo como una tabla de doble entrada. Las filas son preguntas que podrías hacerte, y las columnas son las cuatro herramientas básicas.

![Tabla de lo que garantiza cada herramienta: hash, MAC, firma digital y cifrado autenticado frente a cinco preguntas](../../assets/diagrams/B92/01-que-garantiza-cada-herramienta.svg)

Fíjate en tres cosas de la tabla. Primera: **solo el cifrado oculta el contenido**. Un hash, un MAC y una firma dejan el mensaje a la vista; lo que protegen es que no cambie y, en los dos últimos casos, que venga de quien dice. Segunda: el MAC y la firma se parecen, pero no son iguales. El MAC se comprueba con la misma clave que lo creó, así que cualquiera que pueda verificarlo también podría fabricarlo. La firma se crea con una clave privada y se comprueba con una pública, así que verificar no da poder de falsificar. Tercera: el hash por sí solo no dice quién lo hizo, porque cualquiera puede calcularlo.

El segundo diagrama de imagen se centra en dos mecanismos que usan hashes para dejar evidencia: el compromiso con revelación y el árbol de Merkle. Los volveremos a ver en los ejemplos, pero conviene tener la imagen delante desde ahora.

![Compromiso con revelación a la izquierda y árbol de Merkle de cuatro registros a la derecha](../../assets/diagrams/B92/02-compromiso-y-arbol-de-merkle.svg)

A la izquierda está el compromiso con revelación en tres pasos. Primero eliges un valor y lo mezclas con un número secreto (el nonce) dentro de un hash. Segundo, publicas solo el resultado. Tercero, más adelante, entregas el valor y el nonce, y cualquiera recalcula el hash y comprueba que coincide. Mientras no reveles, nadie sabe tu valor. Después de publicar, no puedes cambiarlo sin que se note. A la derecha está el árbol de Merkle: cada registro se convierte en un hash, y los hashes se combinan de dos en dos hasta llegar a una única raíz. Con la raíz publicada, probar que un registro estaba incluido requiere solo unos pocos hashes y no toda la lista.

Para recorrer el bloque, el orden propuesto sigue la secuencia del temario, no los identificadores. Una buena estrategia es leer primero las diez clases del núcleo en orden y solo entonces entrar en las de profundización, eligiendo según tu interés. Si tu meta es trabajar con sorteos y registros, dale peso a hash, commit-reveal, CSPRNG, semillas e integridad de registros. Si tu meta es seguridad de sistemas, dale peso a cifrado autenticado, gestión de claves, PKI y migración.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B92-C01 — Hash](B92-C01.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C02 — MAC](B92-C02.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C03 — Firmas](B92-C03.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C04 — Cifrado](B92-C04.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C05 — CSPRNG](B92-C05.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C06 — Semillas](B92-C06.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C07 — Commit-reveal](B92-C07.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C08 — Gestión de claves](B92-C08.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C09 — Agilidad criptográfica](B92-C09.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C10 — Poscuántica](B92-C10.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C11 — Funciones hash y colisiones](B92-C11.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C12 — MAC y autenticación](B92-C12.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C13 — Cifrado simétrico autenticado](B92-C13.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C14 — Criptografía asimétrica](B92-C14.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C15 — Intercambio de claves](B92-C15.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C16 — Firmas y verificación](B92-C16.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C17 — Certificados y PKI](B92-C17.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C18 — CSPRNG y fuentes de entropía](B92-C18.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C19 — Semillas y no reutilización](B92-C19.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C20 — Gestión de claves y rotación](B92-C20.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C21 — Custodia y recuperación](B92-C21.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C22 — Commit-reveal como evidencia limitada](B92-C22.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C23 — Pruebas de integridad de registros](B92-C23.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C24 — Criptografía poscuántica y estándares NIST](B92-C24.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C25 — Migración híbrida y compatibilidad](B92-C25.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C26 — Amenazas cuánticas y límites](B92-C26.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
| [B92-C27 — Implementaciones y bibliotecas seguras](B92-C27.md) | 📝 ficha (por desarrollar) | B07, B16, B91 |
<!-- clases:fin -->

## Clase por clase

Cada ficha siguiente describe lo que se **estudia** en la clase: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases conecta. Recuerda que ninguna de estas clases está desarrollada todavía; son fichas de un temario revisado.

### B92-C01 — Hash

La pregunta es cómo reducir un archivo de cualquier tamaño a una huella corta que cambie por completo si el archivo cambia un solo bit. Una función hash toma datos de longitud arbitraria y devuelve un resumen de longitud fija, por ejemplo 256 bits en el caso de SHA-256. La idea central son tres propiedades deseadas: es fácil de calcular, no se puede deshacer de forma práctica y es muy difícil encontrar dos entradas distintas con el mismo resumen. Un ejemplo breve: el hash de la palabra «hola» y el de «hola.» (con un punto) no se parecen en nada, aunque difieren en un carácter. Lo que suele costar es entender que el hash **no es cifrado**: no se «descifra» porque no guarda el mensaje, solo lo resume. Conecta con la clase de colisiones, con el MAC, con el compromiso con revelación y con los árboles de Merkle.

### B92-C02 — MAC

La pregunta es cómo saber que un mensaje no fue alterado y que lo creó alguien que conoce una clave compartida. Un código de autenticación de mensajes (MAC, por *message authentication code*) combina el mensaje con una clave secreta para producir una etiqueta corta. Quien recibe el mensaje recalcula la etiqueta con la misma clave y la compara. Si coincide, el mensaje es íntegro y viene de alguien con la clave. Un ejemplo: dos servicios de una misma empresa comparten una clave y se envían órdenes con etiqueta; una orden alterada en tránsito no pasa la verificación. Lo que suele costar es ver por qué un hash simple concatenado con una clave no es un buen MAC y por qué se usa una construcción estudiada como HMAC. Conecta con hash, con cifrado autenticado y con gestión de claves.

### B92-C03 — Firmas

La pregunta es cómo demostrar a cualquiera, y no solo a quien comparte un secreto, que un mensaje lo produjo el titular de una clave. La firma digital usa un par de claves: una privada, que solo el titular conoce, y una pública, que se reparte. Se firma con la privada y se verifica con la pública. La idea central es la asimetría: verificar no da poder de firmar. Un ejemplo: un fabricante firma sus actualizaciones de software y cada equipo las verifica con la clave pública del fabricante antes de instalarlas. Lo que suele costar es distinguir firma de cifrado y entender que la firma prueba el uso de la clave, no la identidad de la persona. Conecta con criptografía asimétrica, con la verificación y con los certificados.

### B92-C04 — Cifrado

La pregunta es cómo hacer que un mensaje sea ilegible para quien no tenga la clave. Cifrar convierte un texto claro en un texto cifrado mediante un algoritmo y una clave, y descifrar lo recupera. En el cifrado simétrico la misma clave sirve para ambas operaciones. La idea central es el principio de que el algoritmo es público y solo la clave es secreta. Un ejemplo: un archivo de notas cifrado con una clave de 256 bits es ilegible sin ella, aunque todo el mundo conozca el algoritmo. Lo que suele costar es entender que cifrar **no garantiza** que el mensaje no haya sido modificado, y por eso se prefiere el cifrado autenticado. Conecta con el MAC, con la clave y con la generación de números aleatorios.

### B92-C05 — CSPRNG

La pregunta es de dónde salen los números imprevisibles que necesitan las claves y los nonces. Un generador pseudoaleatorio criptográficamente seguro (CSPRNG) es un algoritmo que, alimentado con una semilla de buena calidad, produce una secuencia que nadie puede distinguir ni predecir sin conocer esa semilla. La idea central es que no basta con que los números «parezcan» aleatorios: tienen que ser impredecibles aunque se conozca el algoritmo y se hayan visto muchas salidas. Un ejemplo: el módulo `secrets` de Python obtiene los bytes del sistema operativo, mientras que `random` está pensado para simulaciones y no debe usarse para claves. Lo difícil suele ser la diferencia entre aleatorio estadístico y aleatorio criptográfico. Conecta con semillas, entropía y con la auditoría de B93.

### B92-C06 — Semillas

La pregunta es qué es una semilla, de dónde sale y qué pasa si es mala o se repite. La semilla es el valor inicial secreto que pone en marcha un generador pseudoaleatorio. Toda la impredecibilidad del generador cuelga de ella. La idea central es que una semilla con poca entropía, por ejemplo la hora del reloj, reduce el espacio de búsqueda a unas pocas posibilidades aunque el algoritmo sea excelente. Un ejemplo: dos programas que arrancan con la misma semilla fija producen exactamente la misma secuencia, lo cual es útil para reproducir un experimento científico y desastroso para generar claves. Lo que suele costar es separar el uso científico, donde se quiere reproducibilidad, del uso criptográfico, donde se quiere lo contrario. Conecta con CSPRNG y con la no reutilización.

### B92-C07 — Commit-reveal

La pregunta es cómo comprometerse con un valor hoy sin revelarlo y poder demostrar mañana que no se cambió. El compromiso con revelación (commit-reveal) calcula un hash de un valor junto con un número secreto y publica solo el resultado; más tarde se revelan valor y número, y cualquiera comprueba la coincidencia. La idea central son dos propiedades: ocultación (el compromiso no delata el valor) y vinculación (no se puede abrir a otro valor). Un ejemplo: una organización publica el compromiso de un número semilla antes de un sorteo de prueba y lo revela después. Lo que suele costar es ver sus límites: no prueba que el valor fuera aleatorio. Conecta con hash, con integridad de registros y con la clase de evidencia limitada.

### B92-C08 — Gestión de claves

La pregunta es cómo se crean, guardan, usan, rotan y destruyen las claves a lo largo de su vida. Un algoritmo excelente con una clave mal cuidada no protege nada. La idea central es el ciclo de vida de la clave: generación con un CSPRNG, almacenamiento protegido, uso limitado a un propósito, rotación periódica y destrucción segura. Un ejemplo: separar la clave que cifra los datos de la clave que protege a esa clave, de modo que cambiar la segunda no obligue a recifrar todo. Lo que suele costar es que la gestión es una tarea de organización y de procesos, no solo de matemáticas. Conecta con CSPRNG, con custodia y recuperación y con la rotación.

### B92-C09 — Agilidad criptográfica

La pregunta es cómo diseñar un sistema para poder cambiar de algoritmo sin rehacerlo entero. Los algoritmos se debilitan con el tiempo, por avances en el análisis o en la computación, y un sistema que los tiene incrustados en todas partes envejece mal. La idea central es separar el qué (necesito un hash, una firma) del cómo (qué algoritmo concreto) y etiquetar cada dato con el algoritmo que se usó. Un ejemplo: guardar junto a cada contraseña derivada el identificador del método empleado para poder migrar poco a poco. Lo que suele costar es el equilibrio: demasiada flexibilidad abre la puerta a configuraciones débiles. Conecta con migración híbrida, con poscuántica y con implementaciones seguras.

### B92-C10 — Poscuántica

La pregunta es qué cambia en la criptografía si algún día existen computadoras cuánticas lo bastante grandes. Algunos esquemas de clave pública basados en factorización o en logaritmos discretos serían vulnerables a algoritmos cuánticos conocidos, mientras que los esquemas simétricos y los hashes se verían afectados de forma mucho más suave. La idea central es que la criptografía poscuántica son algoritmos clásicos, que corren en computadoras normales, diseñados para resistir también a las cuánticas. Un ejemplo: un dato que debe seguir secreto durante veinte años exige empezar a pensar en esto hoy. Lo que suele costar es separar el riesgo real del titular alarmista. Conecta con los estándares del NIST y con la agilidad.

### B92-C11 — Funciones hash y colisiones

La pregunta es qué tan difícil es de verdad encontrar dos entradas con el mismo hash y por qué la respuesta no es «2 elevado al número de bits». Una colisión es un par de entradas distintas con el mismo resumen. La idea central es la paradoja del cumpleaños: con N resultados posibles, bastan del orden de la raíz de N entradas para tener una probabilidad apreciable de colisión. Un ejemplo numérico: en un hash de 16 bits, con unos trescientos elementos ya hay casi una probabilidad de un medio de repetición. Lo que suele costar es la intuición, porque nuestra mente espera mucho más. Conecta con probabilidad clásica y con la elección de la longitud del hash.

### B92-C12 — MAC y autenticación

La pregunta es cómo usar los códigos de autenticación dentro de un protocolo sin abrir grietas. Esta clase baja a los detalles: qué se autentica exactamente, en qué orden se verifica, por qué la comparación de etiquetas debe hacerse en tiempo constante y por qué hay que incluir en lo autenticado el contexto (destino, versión, contador). La idea central es que una etiqueta válida para un mensaje no debe poder reutilizarse en otro lugar. Un ejemplo: una orden de transferencia con etiqueta válida que un tercero reenvía por segunda vez; sin un contador o un identificador único, el receptor la acepta dos veces. Lo que suele costar es ver los ataques de repetición como un fallo de diseño. Conecta con MAC y con cifrado autenticado.

### B92-C13 — Cifrado simétrico autenticado

La pregunta es cómo conseguir confidencialidad e integridad a la vez, con una sola operación bien hecha. El cifrado autenticado con datos asociados (AEAD) cifra el mensaje y produce una etiqueta que cubre tanto el texto cifrado como unos datos adicionales que viajan en claro, como una cabecera. La idea central es que cifrar sin autenticar deja abierta la puerta a modificaciones, y que combinar a mano un cifrado y un MAC es fácil de hacer mal. Un ejemplo: un mensaje con su cabecera de enrutamiento autenticada pero no cifrada. Lo que suele costar es el nonce: repetirlo con la misma clave rompe las garantías. Conecta con semillas, no reutilización y bibliotecas seguras.

### B92-C14 — Criptografía asimétrica

La pregunta es cómo dos partes que nunca se han visto pueden proteger su comunicación sin compartir antes un secreto. La criptografía asimétrica usa pares de claves relacionadas matemáticamente: una pública y una privada. La idea central es la existencia de operaciones fáciles en un sentido y difíciles en el contrario, como multiplicar dos primos grandes frente a factorizar el producto. Un ejemplo de juguete, con números diminutos, permite seguir el cálculo a mano: con primos 61 y 53, el módulo es 3233. Lo que suele costar es entender que la versión de juguete no es segura y que las versiones reales usan tamaños y rellenos que no se improvisan. Conecta con teoría de números, firmas e intercambio de claves.

### B92-C15 — Intercambio de claves

La pregunta es cómo acordar un secreto común hablando por un canal que otros pueden escuchar. En el intercambio de claves tipo Diffie-Hellman, cada parte combina un número privado con un valor público acordado, publica el resultado y, al combinar el valor del otro con su privado, ambas llegan al mismo secreto. La idea central es la conmutatividad de las potencias módulo un primo. Un ejemplo con números pequeños (primo 23, base 5) deja ver que quien solo escucha los valores públicos no obtiene el secreto sin resolver un problema difícil. Lo que suele costar es la autenticación: sin saber con quién se habla, el intercambio no protege. Conecta con firmas, certificados y poscuántica.

### B92-C16 — Firmas y verificación

La pregunta es qué hay que comprobar exactamente al verificar una firma y qué se concluye si sale bien. Verificar es más que ejecutar una función: hay que saber qué datos cubrió la firma, con qué algoritmo y con qué clave pública, y de dónde viene esa clave. La idea central es que una firma válida prueba que alguien con la clave privada firmó esos bytes, nada más. Un ejemplo: una firma válida sobre un documento no dice cuándo se firmó, salvo que haya un sellado de tiempo. Lo que suele costar es la ambigüedad al firmar datos estructurados, donde dos representaciones distintas pueden parecer iguales. Conecta con firmas, certificados y registros de integridad.

### B92-C17 — Certificados y PKI

La pregunta es cómo sabemos que una clave pública pertenece a quien dice. Un certificado es un documento firmado por una autoridad que liga una clave pública a una identidad; una infraestructura de clave pública (PKI) organiza esas autoridades en cadenas de confianza. La idea central es que la confianza se traslada: confías en una autoridad raíz y, por la cadena de firmas, en el titular final. Un ejemplo es la comprobación que hace un navegador de la cadena de un sitio web. Lo que suele costar es la revocación y la caducidad: ¿qué pasa cuando una clave se compromete? Conecta con firmas, gestión de claves y custodia.

### B92-C18 — CSPRNG y fuentes de entropía

La pregunta es de dónde obtiene un ordenador la incertidumbre inicial que necesita. La entropía es la medida de cuánta incertidumbre real hay en una fuente, y se mide en bits. Los sistemas operativos recogen eventos físicos imprevisibles y los mezclan en un reservorio que alimenta al generador. La idea central es que un generador seguro se alimenta una vez con buena entropía y luego produce todos los bytes que se quiera. Un ejemplo: un dispositivo recién arrancado, sin eventos acumulados, puede tener poca entropía al inicio. Lo que suele costar es distinguir entropía de longitud: una cadena larga puede tener poca entropía. Conecta con semillas, con probabilidad y con la auditoría de B93.

### B92-C19 — Semillas y no reutilización

La pregunta es qué valores no deben repetirse jamás y qué ocurre si se repiten. Hay números de un solo uso, como los nonces y los vectores iniciales, cuya repetición con la misma clave puede revelar información sobre los mensajes. La idea central es la distinción entre valores que deben ser secretos, valores que deben ser únicos y valores que solo deben ser distintos de un mensaje a otro. Un ejemplo: si se reutiliza el mismo flujo de bits para ocultar dos mensajes, la combinación de ambos textos cifrados equivale a la de los textos claros, y el secreto se pierde. Lo que suele costar es llevar la cuenta de lo usado. Conecta con cifrado autenticado y con CSPRNG.

### B92-C20 — Gestión de claves y rotación

La pregunta es cada cuánto y cómo cambiar una clave sin interrumpir el servicio. La rotación limita el daño si una clave se filtra y reduce la cantidad de datos protegida por una misma clave. La idea central es planificar la transición: durante un tiempo conviven la clave vieja, solo para verificar o descifrar, y la nueva, para producir. Un ejemplo: firmar con la clave nueva y seguir aceptando firmas de la anterior durante un periodo de gracia. Lo que suele costar es el inventario: no se puede rotar lo que no se sabe que existe. Conecta con gestión de claves, certificados y agilidad criptográfica.

### B92-C21 — Custodia y recuperación

La pregunta es cómo evitar que perder una clave signifique perder los datos, sin que eso cree una puerta trasera. La custodia reparte la responsabilidad de guardar claves entre personas o sistemas, y la recuperación define cómo restituirlas en una emergencia. La idea central es que hay una tensión entre disponibilidad y confidencialidad: más copias protegen contra la pérdida y aumentan la exposición. Un ejemplo es repartir un secreto en partes tales que hagan falta varias para reconstruirlo. Lo que suele costar es diseñar quién aprueba una recuperación y dejar rastro auditable. Conecta con gestión de claves, rotación y seguridad informática de B91.

### B92-C22 — Commit-reveal como evidencia limitada

La pregunta es qué demuestra de verdad un compromiso con revelación y qué no. Demuestra que el valor revelado es el mismo que se fijó antes. No demuestra que el valor fuera aleatorio, que se eligiera sin conocer información ajena ni que quien debía revelar lo hiciera. La idea central es el problema de la abstención: quien pierde con su valor puede negarse a revelarlo. Un ejemplo: si dos partes se comprometen a números y el resultado depende de ambos, quien revela último puede decidir no hacerlo. Lo que suele costar es resistir la tentación de llamar «prueba» a lo que es solo evidencia parcial. Conecta con hash, con integridad de registros y con el análisis de amenazas.

### B92-C23 — Pruebas de integridad de registros

La pregunta es cómo demostrar que un registro forma parte de una lista, o que la lista no fue alterada, sin entregar la lista entera. El árbol de Merkle combina hashes de dos en dos hasta una raíz única, y una prueba de inclusión necesita solo un hash por nivel. La idea central es que cambiar un registro cambia la raíz, de modo que publicar la raíz fija el contenido completo. Un ejemplo con cuatro registros: para probar el primero se entregan dos hashes. Lo que suele costar es entender qué se prueba: integridad, no veracidad; un registro falso bien incluido sigue siendo falso. Conecta con hash, commit-reveal y firmas.

### B92-C24 — Criptografía poscuántica y estándares NIST

La pregunta es qué esquemas se están estandarizando para resistir a computadoras cuánticas y qué hay que mirar al evaluarlos. El Instituto Nacional de Estándares y Tecnología de Estados Unidos (NIST) ha llevado un proceso público de evaluación de candidatos, y su documentación oficial es la fuente primaria para los nombres y estados actuales, que conviene consultar en línea porque cambian. La idea central es que los nuevos esquemas se basan en problemas matemáticos distintos de los clásicos y suelen tener claves o firmas más grandes. Un ejemplo de análisis: comparar tamaños y costes al pensar en dispositivos limitados. Lo que suele costar es la madurez: algoritmos jóvenes tienen menos años de revisión. Conecta con agilidad y migración.

### B92-C25 — Migración híbrida y compatibilidad

La pregunta es cómo pasar a algoritmos nuevos sin quedar expuestos si el nuevo resultara débil. Un esquema híbrido combina un algoritmo clásico y uno poscuántico, de modo que la seguridad se mantiene mientras al menos uno de ellos resista. La idea central es que migrar es un proceso con fases: inventariar, probar en paralelo, activar de forma gradual y retirar lo antiguo. Un ejemplo: un servicio que acepta ambas variantes durante un periodo y mide cuántos clientes ya usan la nueva. Lo que suele costar es la compatibilidad con sistemas viejos y el aumento de tamaño de los mensajes. Conecta con agilidad criptográfica, poscuántica y gestión de claves.

### B92-C26 — Amenazas cuánticas y límites

La pregunta es qué puede y qué no puede hacer la computación cuántica sobre la criptografía. Hay resultados teóricos sólidos sobre la ventaja cuántica contra ciertos problemas de clave pública, y una ventaja mucho menor sobre la búsqueda en espacios de claves simétricas, que se compensa duplicando la longitud. La idea central es no confundir posibilidad teórica con capacidad actual: construir máquinas del tamaño necesario es un problema de ingeniería abierto. Un ejemplo de razonamiento: el riesgo de «guardar hoy y descifrar mañana» obliga a proteger ya los datos de larga vida. Lo que suele costar es el equilibrio entre alarma y complacencia. Además, ni la IA ni la computación cuántica predicen un generador genuinamente aleatorio. Conecta con poscuántica y con el análisis de riesgo.

### B92-C27 — Implementaciones y bibliotecas seguras

La pregunta es cómo usar la criptografía sin romperla por un detalle de programación. Los fallos habituales no están en los algoritmos sino en el uso: parámetros por defecto débiles, comparaciones que filtran información por el tiempo que tardan, mensajes de error demasiado explícitos o claves en el código fuente. La idea central es preferir bibliotecas mantenidas, con interfaces de alto nivel que impidan el uso incorrecto, y mantenerlas actualizadas. Un ejemplo: elegir una función de verificación que compara en tiempo constante en lugar de un simple igual. Lo que suele costar es resistir la tentación de optimizar o personalizar. Conecta con todas las clases anteriores y con la revisión de código de B91.

## Conceptos clave paso a paso

Antes de resolver ejemplos conviene fijar seis ideas que sostienen todo el bloque. Se explican de a una, con la intuición primero y la definición después.

### Cuatro propiedades que no se deben mezclar

Cuando se habla de «seguridad» se mezclan, sin querer, cuatro cosas distintas. La **confidencialidad** es que solo lean los autorizados. La **integridad** es que los datos no cambien sin que se note. La **autenticidad** es saber quién los produjo. El **no repudio** es que el autor no pueda negar después que los produjo, y exige que otros puedan verificarlo.

Una analogía: una carta en un sobre cerrado tiene confidencialidad, pero no autenticidad, porque cualquiera pudo meterla. Una carta con sello de lacre tiene integridad y cierta autenticidad, pero se lee con solo romper el sello. Una carta firmada ante notario tiene no repudio. La analogía cojea, porque en criptografía las garantías son matemáticas y no físicas, pero ayuda a recordar que cada propiedad se compra con una herramienta distinta. El primer diagrama del bloque es justo esa tabla.

### Una huella no es un secreto

Un hash es una huella. Dos archivos iguales dan la misma huella, y dos archivos que difieren en un bit dan huellas sin parecido alguno. Esto se llama efecto avalancha. Pero una huella la puede calcular cualquiera, así que por sí sola no demuestra autoría. Y como la función es pública, si el conjunto de posibles entradas es pequeño, alguien puede probarlas todas y comparar. Por eso un hash de una contraseña corta, sin más, no la protege: hay que usar funciones lentas diseñadas para contraseñas, con una sal propia para cada una.

La sal es un dato aleatorio que se añade antes de calcular el hash. No es secreta, pero hace que dos personas con la misma contraseña tengan resúmenes distintos y obliga a repetir el trabajo para cada usuario.

### Clave: lo único que se guarda

El principio de Kerckhoffs, formulado en el siglo XIX, dice que un sistema criptográfico debe seguir siendo seguro aunque todo sobre él sea público salvo la clave. En la práctica significa dos cosas. Se usan algoritmos abiertos que miles de ojos han revisado. Y todo el esfuerzo de protección se concentra en las claves: cómo se generan, dónde viven y quién las toca. Un secreto que depende de que nadie conozca el algoritmo se llama «seguridad por oscuridad», y es frágil.

### Entropía: incertidumbre medida en bits

Si una clave se elige entre N opciones igual de probables, su entropía es el logaritmo en base dos de N, medido en bits. Una moneda justa tiene un bit. Un dado de seis caras tiene unos 2,58 bits. Una clave de 128 bits elegida al azar tiene 128 bits, o sea, 2 elevado a 128 posibilidades.

Lo importante es que la entropía depende **de cómo se eligió** el secreto, no de cuántos caracteres tiene. Una contraseña de veinte letras tomada de una frase famosa tiene muy poca entropía, porque quien la busque no recorrerá todas las cadenas posibles sino las frases conocidas. En cambio, una clave de 32 bytes sacada de un CSPRNG tiene los 256 bits completos.

### Aleatorio, pseudoaleatorio y criptográficamente seguro

Un número **verdaderamente aleatorio** viene de un proceso físico impredecible. Un número **pseudoaleatorio** lo produce un algoritmo determinista a partir de una semilla. Si el algoritmo sirve para simular, es un generador común, como el de `random` en Python; es rápido y reproducible, pero su estado interno se puede deducir a partir de suficientes salidas. Si el algoritmo está diseñado para que nadie pueda predecir la siguiente salida ni reconstruir las anteriores, aunque conozca todo menos la semilla, es un CSPRNG.

La regla práctica es corta: para simulaciones y experimentos, un generador común con semilla fija, porque interesa repetir. Para claves, nonces, sales y fichas de sesión, el generador del sistema operativo a través de una interfaz segura. Nunca al revés.

### Seguridad como medida de trabajo

Cuando se dice que un algoritmo tiene «128 bits de seguridad» se quiere decir que el mejor ataque conocido necesitaría del orden de 2 elevado a 128 operaciones. No se promete que sea imposible, se promete que es inviable con los recursos previsibles. Esa afirmación siempre es provisional y depende de lo que se conoce hoy. Por eso existe la agilidad criptográfica: la capacidad de cambiar cuando lo conocido cambie. Y por eso las recomendaciones oficiales se revisan, y hay que consultarlas en su fuente primaria en lugar de repetir cifras de memoria.

### Evidencia frente a prueba

Un compromiso con revelación, un registro con raíz de Merkle o una firma sobre un resultado son **evidencia**: hechos comprobables que reducen el espacio de lo que pudo ocurrir. Una prueba matemática en sentido estricto es otra cosa. La evidencia siempre se evalúa dentro de un modelo de amenazas: contra qué adversario, con qué capacidades, bajo qué supuestos. Un sello que protege contra la manipulación posterior no protege contra la manipulación anterior, es decir, contra que el valor ya estuviera sesgado cuando se selló.

## Ejemplos guiados

Todas las cifras de esta sección se calcularon con Python antes de escribirlas. Usan claves de prueba y datos ficticios. Sigue cada paso, mira qué cambia y compara con tu resultado.

### Ejemplo 1: el efecto avalancha

Calculemos el SHA-256 de «hola» y el de «hola.» (con punto). Cada resumen tiene 256 bits, que se escriben como 64 cifras hexadecimales. El primero empieza por `b221d9db` y el segundo por `3b952738`. No hay parecido visible.

Contemos ahora cuántos de los 256 bits difieren. Se hace un o-exclusivo entre ambos resúmenes y se cuentan los unos. Sale 125. Es decir, de 256 bits, 125 cambiaron, casi la mitad (48,8 %). Eso es lo que se espera de una buena función hash: cambiar un solo carácter de la entrada voltea más o menos la mitad de los bits de la salida, de forma que no hay forma de «acercarse» a un resumen deseado por aproximaciones sucesivas.

Un dato extra para comprobar tu entorno: el hash de la cadena vacía es `e3b0c442…b855`. Si tu biblioteca devuelve otra cosa, algo está mal.

```python
import hashlib
a = hashlib.sha256(b"hola").digest()
b = hashlib.sha256(b"hola.").digest()
print(sum(bin(x ^ y).count("1") for x, y in zip(a, b)))   # 125
```

### Ejemplo 2: la paradoja del cumpleaños

¿Cuántas personas hacen falta para que la probabilidad de que dos cumplan años el mismo día supere un medio? Se calcula la probabilidad de que **todos** cumplan en días distintos y se resta de uno. Con n personas y 365 días, esa probabilidad es el producto de 365/365 por 364/365 por 363/365, y así hasta n factores.

Con 22 personas, la probabilidad de coincidencia es 0,4757. Con 23, es 0,5073. Con solo 23 personas ya es más probable que sí a que no. La intuición se engaña porque comparamos cada persona con una concreta, cuando en realidad hay 253 parejas posibles (23 por 22 dividido entre 2).

Ahora trasladamos esto a un hash. Imagina un hash recortado a 16 bits, es decir, con 65.536 resultados posibles. Con solo 23 elementos la probabilidad de colisión es 0,0039. Con 300 elementos sube a 0,4961, casi un medio. La raíz cuadrada de 65.536 es 256, y 1,1774 por 256 da unos 301, que es el valor aproximado en el que se pasa de un medio. Para un hash de 256 bits, la raíz de 2^256 es 2^128, y por eso se dice que ofrece unos 128 bits de resistencia a colisiones, aunque sus resúmenes tengan 256 bits.

Moraleja de diseño: el tamaño del resumen debe elegirse pensando en la **raíz** del número de posibilidades.

```python
def p_colision(n, d):
    p = 1.0
    for i in range(n):
        p *= (d - i) / d
    return 1 - p
print(round(p_colision(23, 365), 4), round(p_colision(300, 2**16), 4))   # 0.5073 0.4961
```

### Ejemplo 3: verificar un mensaje con HMAC

Dos servicios de una misma organización comparten la clave de prueba `clave-de-prueba`. El primero envía la orden «transferir 10 a Ana» y adjunta su etiqueta HMAC-SHA256, que en hexadecimal empieza por `95fcf340`. El segundo recalcula la etiqueta con la misma clave y obtiene lo mismo, de modo que acepta.

Ahora alguien altera la orden en el camino y cambia el 10 por 90. La etiqueta de «transferir 90 a Ana» empieza por `c9c84390`. Como el receptor la calcula sobre lo que **recibió**, y la etiqueta adjunta corresponde a otro texto, no coinciden y la orden se rechaza. Sin conocer la clave, no se puede fabricar una etiqueta válida para el texto alterado.

Dos detalles de implementación. Primero, la comparación debe hacerse con una función diseñada para tiempo constante, como `hmac.compare_digest`, y no con un simple igual, porque este último puede terminar antes según dónde esté la primera diferencia y eso filtra información. Segundo, la etiqueta valida **ese** mensaje, no «ese mensaje en cualquier momento». Si la orden se repite tal cual, la etiqueta seguirá siendo válida. Para evitarlo, se incluye dentro de lo autenticado un contador o un identificador único y el receptor recuerda los ya vistos.

```python
import hmac, hashlib
k = b"clave-de-prueba"
t = hmac.new(k, b"transferir 10 a Ana", hashlib.sha256).hexdigest()
t2 = hmac.new(k, b"transferir 90 a Ana", hashlib.sha256).hexdigest()
print(hmac.compare_digest(t, t2))   # False
```

### Ejemplo 4: compromiso con revelación

Una organización quiere fijar hoy un valor para un ejercicio de sorteo ficticio, sin revelarlo. Elige el valor «rojo» y un nonce secreto `nonce-0042`. Calcula el hash de la cadena `nonce-0042|rojo` y publica solo el resultado, que empieza por `0860d79c`.

Más tarde revela el nonce y el valor. Cualquiera recalcula el hash de `nonce-0042|rojo` y comprueba que da lo mismo que se publicó. Si hubiera intentado abrirlo como `nonce-0042|azul`, el hash empezaría por `2079da71` y no coincidiría. Eso es la vinculación: no se puede abrir el compromiso a otro valor sin encontrar una colisión.

¿Para qué sirve el nonce? Si el valor posible fuera uno entre pocos, como «rojo» o «azul», cualquiera podría calcular los dos hashes y ver cuál coincide con el compromiso publicado. El nonce, largo y aleatorio, agranda el espacio de búsqueda y mantiene oculto el valor hasta la revelación.

¿Qué **no** demuestra? No demuestra que «rojo» se eligiera al azar, ni que no se conocieran de antemano las circunstancias. Tampoco obliga a revelar: quien no quiera abrir el compromiso puede callarse. El valor de la técnica es limitado, pero real: congela una decisión en el tiempo.

### Ejemplo 5: entropía de una contraseña y de una frase

La entropía de una elección uniforme es el logaritmo en base dos del número de opciones. Una contraseña de 12 caracteres elegidos al azar entre 62 símbolos (26 minúsculas, 26 mayúsculas y 10 cifras) tiene 12 por log2(62), es decir, 71,45 bits. Una frase de cuatro palabras elegidas al azar de una lista de 7.776 palabras (la que usan los dados) tiene 4 por log2(7776), o sea, 12,92 por 4 = 51,70 bits. Con cinco palabras sube a 64,62 bits, y con seis a unos 77,5.

Para tener una idea del margen, supón que quien audita **su propio** sistema estima que un adversario hipotético probaría mil millones de combinaciones por segundo. Recorrer 2^71,45 combinaciones llevaría unos 102.000 años, y recorrer 2^51,70 llevaría unos 42 días. La cifra de mil millones por segundo es una suposición del ejemplo, no una medida: sirve para comparar, no para prometer nada. La lección es doble: cuatro palabras al azar son más débiles de lo que parecen, y la longitud en caracteres no es lo que cuenta, sino la elección.

Una clave de 128 bits elegida bien, bajo el mismo ritmo supuesto, necesitaría unos 1,08 por 10^22 años. Por eso las claves simétricas modernas se generan con un CSPRNG y no se derivan de frases.

```python
import math
print(round(12*math.log2(62), 2), round(4*math.log2(7776), 2))   # 71.45 51.7
```

### Ejemplo 6: un árbol de Merkle con cuatro registros

Tenemos cuatro registros ficticios: `r1`, `r2`, `r3` y `r4`. Se calcula el SHA-256 de cada uno (H1 a H4). Luego se pega H1 con H2 y se hace hash para obtener H01, y se pega H3 con H4 para obtener H23. Por último, se pega H01 con H23 y se hace hash: esa es la raíz, que empieza por `de364343`.

Para probar que `r1` forma parte del conjunto, quien tiene la raíz publicada recibe `r1`, además de H2 y H23. Calcula H1, luego H01 como hash de H1 con H2, luego la raíz como hash de H01 con H23, y compara con la publicada. Son dos hashes entregados en lugar de tres. Con mil millones de registros serían unos 30. En general, la prueba crece con el logaritmo del número de registros.

Si alguien cambia `r3` por otra cosa, H3 cambia, H23 cambia y la raíz cambia. Por eso publicar la raíz fija el contenido entero. Pero atención a la limitación: la raíz no dice que los registros sean verdaderos, solo que son los mismos de cuando se calculó. Tampoco impide que alguien construya otra lista distinta con otra raíz, por lo que la raíz debe publicarse en un lugar que los demás puedan consultar y comparar.

### Ejemplo 7: clave pública con números de juguete

Los números reales de la criptografía asimétrica tienen cientos de cifras. Para ver la mecánica, usemos los muy pequeños. Se eligen dos primos, 61 y 53, y se calcula su producto n = 3233. Se calcula también (61 − 1) por (53 − 1) = 3120. Se elige un exponente público e = 17, que no comparte factores con 3120, y se calcula el exponente privado d = 2753, que cumple que 17 por 2753 deja resto 1 al dividir entre 3120.

Para «cifrar» el mensaje m = 65, se calcula 65 elevado a 17 módulo 3233, que da 2790. Quien tenga d calcula 2790 elevado a 2753 módulo 3233 y recupera 65. Para quien solo conoce n y e, recuperar d exige factorizar 3233, lo que aquí es trivial (es 61 por 53) y con primos de cientos de cifras se considera inviable con computadoras clásicas.

Tres advertencias. Esto es un modelo didáctico: las versiones reales usan rellenos y tamaños que no se improvisan, y no se deben programar a mano. En segundo lugar, los sistemas reales rara vez cifran mensajes largos con este método: lo usan para proteger una clave simétrica. En tercer lugar, un adversario con una computadora cuántica de gran escala rompería este tipo de esquema, y por eso existe el bloque poscuántico.

```python
n, e, d, m = 3233, 17, 2753, 65
c = pow(m, e, n)
print(c, pow(c, d, n))   # 2790 65
```

### Ejemplo 8: acordar un secreto en público

Dos personas, Ana y Bruno, acuerdan en abierto un primo p = 23 y una base g = 5. Ana elige en secreto a = 6 y publica A = 5^6 módulo 23 = 8. Bruno elige b = 15 y publica B = 5^15 módulo 23 = 19. Ana calcula B^a = 19^6 módulo 23 = 2. Bruno calcula A^b = 8^15 módulo 23 = 2. Ambos llegan a 2 sin que 2 viajara por el canal.

Quien escucha conoce 23, 5, 8 y 19. Para obtener el 2 tendría que hallar a o b, es decir, un logaritmo discreto. Con un primo de 23 es trivial probar todos los casos. Con parámetros reales, se considera inviable con computadoras clásicas. Es el mismo patrón que antes: lo fácil es elevar, lo difícil es deshacer.

Y aquí aparece la lección más importante: el intercambio **no autentica**. Si un intermediario se coloca entre Ana y Bruno y hace un intercambio con cada uno, ninguno lo nota. La solución es que cada parte firme sus valores públicos, con claves cuya titularidad se pueda comprobar con certificados. Intercambio de claves, firmas y certificados forman un trío.

### Ejemplo 9: por qué no se reutiliza un nonce

Supón un sistema de cifrado de flujo en el que el texto claro se combina con un flujo de bytes mediante o-exclusivo. Si se reutiliza el **mismo** flujo para dos mensajes, tenemos dos textos cifrados, c1 y c2. Al combinarlos entre sí, el flujo desaparece, porque cualquier valor combinado consigo mismo da cero, y queda la combinación de los dos textos claros.

Con datos ficticios, tomamos los mensajes `ATAQUE` y `RETIRO` y un flujo de seis bytes. Combinamos los dos textos cifrados y obtenemos los bytes 19, 17, 21, 24, 7 y 10. Y son exactamente los mismos que salen al combinar directamente los dos mensajes sin cifrar. Quien intercepta ambos textos cifrados no ve el flujo, pero ya tiene una relación entre los dos mensajes, y cuando uno de ellos tiene una estructura previsible, como una cabecera conocida, deduce el otro.

La lección para el diseño es sencilla: la unicidad del nonce no es un detalle. Los modos de cifrado autenticado se especifican con la condición de que el par clave-nonce no se repita, y fallar esa condición puede arruinar tanto la confidencialidad como la autenticidad. Conviene que el nonce provenga de un contador gestionado con cuidado o de un generador seguro con espacio suficiente, y que el sistema falle de forma segura si no puede garantizar la unicidad.

```python
m1, m2 = b"ATAQUE", b"RETIRO"
k = bytes([7, 200, 13, 99, 1, 250])
c1 = bytes(x ^ y for x, y in zip(m1, k))
c2 = bytes(x ^ y for x, y in zip(m2, k))
print(list(bytes(x ^ y for x, y in zip(c1, c2))))   # [19, 17, 21, 24, 7, 10]
```

### Ejemplo 10: análisis de un caso sin números

Una organización ficticia publica los resultados de un sorteo de prueba junto con la firma digital de la organización. Un lector se pregunta si eso demuestra que el sorteo fue justo.

Paso 1: ¿qué afirma la firma? Que alguien con la clave privada de la organización firmó esos bytes. No dice cómo se obtuvieron los resultados.

Paso 2: ¿qué falta para hablar de imparcialidad? Una descripción de la fuente de aleatoriedad, un compromiso previo con la semilla o con la lista de participantes y una forma de auditar el proceso. Todo eso entra en la evidencia, y la firma solo une la evidencia con su autor.

Paso 3: ¿qué amenazas quedan abiertas? Un sesgo previo a la firma, una clave comprometida o una organización que firma resultados elegidos a conveniencia. Contra lo primero ayuda un compromiso con revelación anterior al sorteo. Contra lo segundo, una buena gestión de claves y su rotación. Contra lo tercero, la verificación independiente, que ya no es criptografía.

Conclusión: la firma es una pieza necesaria y no suficiente. Aprender a decir «esto prueba A y no prueba B» es una de las competencias centrales del bloque.

## Errores frecuentes y malentendidos

Estos son los errores que más se repiten al estudiar o aplicar criptografía. Cada uno viene con la corrección.

**«Un hash cifra el mensaje.»** No. Un hash resume, y de un resumen no se recupera el original. Cifrar es reversible con la clave; hashear no es reversible. Son herramientas con fines distintos.

**«Si está cifrado, nadie lo puede modificar.»** No necesariamente. Un cifrado sin autenticación puede dejar que alguien altere el texto cifrado y que el receptor obtenga algo distinto sin darse cuenta. Por eso se usa cifrado autenticado.

**«Una clave larga siempre es segura.»** No. Lo que cuenta es la entropía de la elección, no la longitud. Una clave derivada de una frase conocida, de la fecha o del reloj tiene pocos bits reales.

**«El generador `random` sirve para todo.»** No. Es excelente para simular, pero predecible para quien observe suficientes salidas. Para secretos se usa el generador del sistema operativo.

**«La semilla fija da más seguridad.»** Al revés. Una semilla fija o con poca variedad da resultados repetibles, lo cual es bueno para reproducir un experimento y malo para proteger algo.

**«Un compromiso con revelación demuestra imparcialidad.»** No. Demuestra que un valor no cambió desde que se fijó. No demuestra que se eligiera al azar, y deja abierta la posibilidad de abstenerse.

**«Una firma válida significa que la persona lo aprobó.»** Significa que la clave privada se usó. Si la clave fue robada o está en un sistema comprometido, la firma sigue siendo válida. Por eso importan la custodia y la revocación.

**«Mi sistema tiene un secreto propio, entonces es más seguro.»** Los algoritmos secretos o caseros no han recibido revisión pública, y casi siempre tienen fallos. Lo prudente es usar estándares abiertos y proteger solo las claves.

**«Hay que cambiar todo a poscuántica ya, o no hace falta hacer nada.»** Ambas posturas son extremas. Lo razonable es inventariar qué se usa, qué datos deben ser confidenciales durante muchos años y planificar una migración gradual con agilidad.

**«La IA o un ordenador cuántico podrá predecir un generador seguro.»** No. Un generador criptográfico con semilla de buena calidad no es predecible con estos medios. Lo que sí puede ocurrir es que la semilla sea mala o el programa tenga un error.

**«Si la comparación da igual, da igual cómo la haga.»** No. Una comparación que se detiene en la primera diferencia puede filtrar, por el tiempo que tarda, información sobre el valor secreto. Se usan comparaciones diseñadas para tardar lo mismo.

**«Cifrar es suficiente y no necesito gestionar claves.»** Las claves son lo único que se protege. Perderlas puede significar perder los datos; filtrarlas significa perder la confidencialidad. La gestión es la mitad del trabajo.

## Glosario bilingüe

- **Criptografía / cryptography**: disciplina que estudia cómo proteger información frente a adversarios.
- **Confidencialidad / confidentiality**: propiedad de que solo los autorizados puedan leer.
- **Integridad / integrity**: propiedad de que los datos no cambien sin detección.
- **Autenticidad / authenticity**: certeza sobre el origen de un dato.
- **No repudio / non-repudiation**: imposibilidad de negar la autoría, con verificación por terceros.
- **Función hash / hash function**: función que resume datos de cualquier tamaño en un valor de longitud fija.
- **Colisión / collision**: dos entradas distintas con el mismo hash.
- **Efecto avalancha / avalanche effect**: cambio de un bit de entrada que altera aproximadamente la mitad de los bits de salida.
- **Sal / salt**: dato aleatorio no secreto que se añade antes de hashear una contraseña.
- **MAC / message authentication code**: etiqueta calculada con una clave secreta que prueba integridad y origen compartido.
- **HMAC / hash-based MAC**: construcción estándar de MAC a partir de una función hash.
- **Firma digital / digital signature**: etiqueta creada con una clave privada y verificable con la pública.
- **Clave pública y privada / public and private key**: par de claves de la criptografía asimétrica.
- **Cifrado simétrico / symmetric encryption**: cifrado con una sola clave compartida.
- **Cifrado asimétrico / asymmetric encryption**: cifrado con un par de claves.
- **AEAD / authenticated encryption with associated data**: cifrado que protege confidencialidad e integridad, con datos asociados autenticados.
- **Nonce / nonce**: valor que se usa una sola vez con una clave dada.
- **Vector de inicialización / initialization vector (IV)**: valor inicial de un modo de cifrado, a menudo no secreto pero con restricciones de unicidad.
- **CSPRNG / cryptographically secure pseudorandom number generator**: generador pseudoaleatorio imposible de predecir en la práctica.
- **Semilla / seed**: valor inicial que arranca un generador pseudoaleatorio.
- **Entropía / entropy**: medida de incertidumbre, en bits.
- **Compromiso con revelación / commit-reveal**: fijar un valor con un hash y abrirlo después.
- **Árbol de Merkle / Merkle tree**: estructura de hashes que permite pruebas de inclusión compactas.
- **Prueba de inclusión / inclusion proof**: conjunto mínimo de hashes que demuestra que un registro está en un árbol.
- **Intercambio de claves / key exchange**: protocolo para acordar un secreto sobre un canal público.
- **Certificado / certificate**: documento firmado que liga una clave pública con una identidad.
- **PKI / public key infrastructure**: conjunto de autoridades, reglas y procesos que gestionan certificados.
- **Rotación de claves / key rotation**: sustitución periódica de una clave por otra.
- **Agilidad criptográfica / cryptographic agility**: capacidad de cambiar de algoritmo con poco coste.
- **Criptografía poscuántica / post-quantum cryptography**: algoritmos clásicos diseñados para resistir a computadoras cuánticas.
- **Esquema híbrido / hybrid scheme**: combinación de un algoritmo clásico y uno poscuántico.
- **Tiempo constante / constant time**: operación cuya duración no depende de los valores secretos.
- **Modelo de amenazas / threat model**: descripción de quién ataca, con qué medios y contra qué activos.

## Al terminar podrás

Al terminar el bloque, si has estudiado cada clase y resuelto la autoevaluación, deberías poder hacer las siguientes cosas, y comprobarlas con tus propias palabras y con ejemplos.

- Distinguir confidencialidad, integridad, autenticidad y no repudio, y asignar a cada propiedad la herramienta que corresponde.
- Explicar qué es una función hash, qué significa que sea resistente a colisiones y por qué la longitud de un resumen se elige con la raíz del número de posibilidades.
- Calcular con la paradoja del cumpleaños la probabilidad de colisión para un tamaño de resumen dado.
- Diferenciar un MAC de una firma digital y decir en qué escenario conviene cada uno.
- Explicar por qué el cifrado debe ir acompañado de autenticación y qué papel tiene el nonce.
- Distinguir un generador común de un CSPRNG y elegir el correcto para cada uso.
- Medir en bits la entropía de una elección uniforme y reconocer cuándo una clave larga tiene pocos bits reales.
- Describir un compromiso con revelación y enumerar qué prueba y qué no prueba.
- Explicar cómo un árbol de Merkle permite probar la inclusión de un registro con pocos hashes.
- Seguir a mano el intercambio de claves y la clave pública con números pequeños, y explicar por qué la versión real es distinta.
- Describir el ciclo de vida de una clave, con rotación, custodia y recuperación.
- Explicar qué es la agilidad criptográfica y qué plan de migración híbrida tendría sentido ante un riesgo poscuántico.
- Elegir una biblioteca segura y reconocer los usos incorrectos más comunes.

## El hilo entre las clases

El bloque se puede leer como la historia de una confianza que se construye por capas.

Todo arranca con el **hash**, la herramienta más sencilla: una huella. Con la huella aprendemos qué es una propiedad criptográfica y qué es una colisión. A partir de ella se construyen cosas más ricas. Si añadimos una clave secreta, el hash se convierte en **MAC** y la huella adquiere autoría compartida. Si usamos claves de dos clases, aparece la **firma**, y la autoría se vuelve verificable por cualquiera. El **cifrado** se añade para la confidencialidad, y el **cifrado autenticado** reúne las dos garantías en una sola operación.

Pero todo lo anterior necesita **secretos**, y los secretos salen del azar. Por eso el bloque dedica un tramo a los **generadores seguros, la entropía y las semillas**. Aquí se cierra un círculo con el resto del programa: la incertidumbre bien medida es el recurso del que depende la seguridad. Una clave débil por mala entropía anula la mejor construcción.

Los secretos hay que cuidarlos, y ahí entran la **gestión de claves, la rotación y la custodia**. Y cuando dos partes necesitan confiar sin haberse visto, aparecen la **criptografía asimétrica, el intercambio de claves y los certificados**, que trasladan la confianza de una persona a una cadena verificable.

Los **compromisos con revelación y las pruebas de integridad de registros** son usos concretos de los hashes que conectan con el resto del programa: permiten dejar evidencia sobre procesos con azar. Su estudio exige también el pensamiento crítico del bloque: qué prueban y qué no.

El final del bloque mira al tiempo. La **agilidad, la criptografía poscuántica y la migración híbrida** plantean que ningún algoritmo es eterno. Y la clase de **implementaciones seguras** recuerda que la teoría se pierde en la práctica si se programa mal.

Hacia atrás, el bloque usa la teoría de números ([B07](../B07/README.md)), la probabilidad ([B16](../B16/README.md)) y la seguridad informática ([B91](../B91/README.md)). Hacia adelante, [B93](../B93/README.md) toma el testigo con la auditoría de la aleatoriedad.

## Debates abiertos y límites

La criptografía tiene preguntas que no están cerradas, y conviene saberlo.

La primera es **qué tan seguro es lo que consideramos seguro**. La seguridad de los esquemas de clave pública se apoya en problemas que se creen difíciles, pero no se ha demostrado que lo sean. Muchas garantías son del tipo «si este problema es difícil, entonces este esquema es seguro». Es un tipo de confianza razonable, basada en décadas de revisión, y a la vez es provisional.

La segunda es el **calendario de la amenaza cuántica**. No hay acuerdo sobre cuándo existirán máquinas suficientemente grandes, ni siquiera sobre si llegarán. Aun así, el argumento de «recolectar ahora, descifrar después» justifica actuar con antelación cuando los datos deben mantenerse secretos durante mucho tiempo. La decisión depende de cuánto valor y cuánta vida útil tengan esos datos. Los detalles de los estándares y sus nombres vigentes deben consultarse en la documentación oficial del NIST, consulta en línea no verificada.

La tercera es la **tensión entre privacidad y acceso excepcional**. Algunos defienden mecanismos de recuperación o de acceso de autoridades; otros sostienen que cualquier puerta especial debilita el conjunto. La discusión mezcla técnica, derecho y política, y este bloque no la resuelve: solo da los conceptos para entender qué se propone y qué riesgos técnicos trae.

La cuarta es la **verificabilidad de la aleatoriedad**. No se puede probar que una secuencia sea aleatoria; solo se puede no encontrar defectos con ciertas pruebas. Esa cuestión se desarrolla en B93.

El bloque también tiene límites propios. No convierte a nadie en diseñador de algoritmos, y no debe leerse como un manual de implementación: quien necesite proteger sistemas reales debe usar bibliotecas mantenidas, seguir las guías de sus autores y, cuando haya mucho en juego, contar con una revisión de especialistas. Tampoco ofrece asesoría jurídica sobre firmas electrónicas ni sobre regulación de la criptografía, que depende de la jurisdicción y de la fecha y debe verificarse en el texto vigente.

Por último, una frontera ética. Todo lo que se estudia aquí se aplica a sistemas **propios o con autorización expresa**. Entender cómo se rompen las cosas sirve para defenderlas, pero no se incluyen procedimientos para atacar sistemas ajenos, ni para saltarse controles, ni para predecir números de generadores que no controlas.

## Cómo estudiar el bloque

Una forma de organizar el estudio es en cuatro etapas, cada una con un objetivo claro.

**Etapa 1: las piezas básicas** (hash, MAC, firmas, cifrado). Lee cada ficha, ejecuta los ejemplos 1 al 3 y reescribe, con tus palabras, la tabla del primer diagrama. Si puedes explicarla sin mirarla, pasa a la siguiente.

**Etapa 2: el azar como recurso** (CSPRNG, semillas, entropía). Haz los ejemplos 5 y 9. Calcula la entropía de tres secretos que inventes, y razona cuánto de cada uno es realmente incertidumbre. Esta etapa une el bloque con la probabilidad y con B93.

**Etapa 3: confianza entre desconocidos** (asimétrica, intercambio de claves, firmas, certificados). Sigue a mano los ejemplos 7 y 8 con números distintos a los dados y verifica con Python. Dibuja la cadena de confianza de un certificado.

**Etapa 4: vida y futuro** (gestión de claves, rotación, custodia, agilidad, poscuántica, bibliotecas). Escribe un pequeño plan, en una página, para proteger una clave de una aplicación ficticia desde su creación hasta su retirada. Incluye cómo la sustituirías por un algoritmo nuevo.

Algunos consejos prácticos. Primero, antes de mirar cualquier solución, escribe qué propiedad se quiere garantizar. Segundo, lleva un cuaderno de «qué prueba y qué no prueba» con una línea por cada herramienta; es la herramienta de estudio más eficaz de todo el bloque. Tercero, cada vez que veas una cifra, pregúntate de dónde sale y si depende de una suposición. Cuarto, no memorices nombres de algoritmos; memoriza propiedades y razones, porque los nombres cambian. Quinto, en cuanto algo te parezca demasiado fácil, busca cómo se rompería: esa es la mitad del oficio.

Para repasar, usa la autoevaluación del bloque, que tiene preguntas con respuesta explicada. Responde primero por tu cuenta y mira la solución después. Si fallas una pregunta, vuelve al ejemplo correspondiente en lugar de releer todo.

Un ritmo razonable es una o dos fichas por sesión en el núcleo y una por sesión en la profundización, dejando un día de repaso por semana. Si el tiempo es corto, el recorrido mínimo es: hash, MAC, firmas, cifrado, CSPRNG, commit-reveal y gestión de claves, con los ejemplos 1, 2, 3, 4, 5 y 6.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, que conviene comprobar de forma honesta.

1. Puedes explicar, sin mirar, qué garantiza y qué no garantiza cada una de las cuatro herramientas básicas, con un ejemplo para cada una.
2. Has resuelto la autoevaluación completa, y las preguntas que fallaste las has vuelto a hacer pasados unos días.
3. Has reproducido con Python, con tus propias claves de prueba, los ejemplos del efecto avalancha, de la colisión y de la verificación con HMAC, y los resultados coinciden con los de la guía.
4. Sabes calcular la entropía de una elección uniforme y distinguir longitud de incertidumbre.
5. Puedes describir un compromiso con revelación y un árbol de Merkle y decir, para cada uno, una cosa que prueba y una que no.
6. Eres capaz de escribir una lista de verificación para una aplicación ficticia: dónde se generan las claves, quién las guarda, cada cuánto se rotan, cómo se recuperan y cómo se cambiaría de algoritmo.
7. Sabes decir cuándo **no** usarías tu propia implementación, y qué buscarías en una biblioteca.

Sobre el estado: este bloque es una guía de estudio con el temario revisado. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. El bloque no se declara completo mientras no pase una revisión humana independiente.

## Referencias

Todas las obras que siguen son reales y de uso común en este campo. No se indican páginas, DOI ni direcciones; antes de citarlas con precisión, comprueba edición y datos en la fuente: consulta en línea no verificada.

- Katz, J. y Lindell, Y., *Introduction to Modern Cryptography*, manual universitario de referencia sobre definiciones y pruebas de seguridad.
- Ferguson, N., Schneier, B. y Kohno, T., *Cryptography Engineering*, orientado al diseño y a los errores de implementación.
- Boneh, D. y Shoup, V., *A Graduate Course in Applied Cryptography*, texto de posgrado disponible públicamente por sus autores.
- Menezes, A., van Oorschot, P. y Vanstone, S., *Handbook of Applied Cryptography*, obra de consulta general.
- NIST, publicaciones sobre funciones hash (serie FIPS 180 y FIPS 202), sobre gestión de claves (serie SP 800-57) y sobre generación de bits aleatorios (serie SP 800-90), así como la documentación de su proceso de criptografía poscuántica.
- Documentos RFC del IETF sobre HMAC y sobre certificados X.509, como lectura técnica de segundo nivel.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B91 Seguridad informática](../B91/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B93 Auditoría de aleatoriedad →](../B93/README.md)**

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
