<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 82 — Razonamiento matemático

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1177 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1177-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B81 Descubrimiento algorítmico](../B81/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B83 Regresión simbólica →](../B83/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 82 — Razonamiento matemático](../../assets/diagramas/bloques/B82.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Hay una diferencia enorme entre decir que algo es cierto y demostrarlo. Un texto fluido puede afirmar que un teorema se cumple y sonar convincente de principio a fin. Una demostración formal, en cambio, es un objeto que una máquina puede comprobar paso a paso, sin fiarse de quién la escribió. Este bloque trata de esa segunda cosa: del razonamiento matemático que se puede verificar.

La razón de fondo la resume la justificación del propio bloque: demostración formal no es generación de texto. Un modelo de lenguaje produce secuencias que parecen razonamientos. Un asistente de pruebas, como Lean, exige que cada paso encaje con las reglas de la lógica. Entre ambos mundos hay un puente interesante, que es el de los sistemas que usan inteligencia artificial para buscar pruebas y un verificador formal para aceptarlas o rechazarlas. AlphaProof es el ejemplo que da nombre a la primera clase del bloque.

El bloque recorre cinco territorios. El primero es el lenguaje: qué es una sintaxis, qué es una semántica, qué son los tipos y cómo una proposición puede verse como un tipo. El segundo son las herramientas: tácticas, lemas, bibliotecas e inducción. El tercero son los certificados, es decir, los objetos pequeños que permiten comprobar de forma barata algo que costó mucho encontrar. El cuarto son los contraejemplos, que son la otra cara de toda prueba: lo que demuestra que algo es falso. El quinto son los límites: qué no puede decidirse, qué puede salir mal al formalizar y cómo integrar todo esto en un flujo de trabajo reproducible.

No hace falta venir de la lógica pura. Se parte de ideas que probablemente ya conoces, como las tablas de verdad, el método de inducción o la noción de algoritmo, y se las endurece poco a poco. Nada de lo que se explica aquí exige instalar programas para entenderlo. Cuando un ejemplo necesite números, los verás comprobados con código corto en Python, que sirve como cuaderno de comprobación y no como obstáculo.

Un aviso sobre el estado de este material. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees es una guía de estudio que explica qué se aprenderá en cada clase y cómo encaja con las demás. Las clases de este bloque son fichas por desarrollar, y ninguna debe leerse como un contenido terminado ni revisado por una persona ajena al proyecto.

Un segundo aviso, esta vez sobre el tono. Este es un programa de aprendizaje e investigación, no una plataforma de apuestas ni un servicio de predicción. Aquí la inteligencia artificial aparece como una herramienta para razonar y comprobar matemáticas, y se distinguen con cuidado cuatro cosas que suelen mezclarse: una teoría, una simulación, un resultado experimental y una afirmación comercial. Ninguna de ellas predice sorteos genuinamente aleatorios, y el bloque lo repite cada vez que el tema lo roza.

## Por qué está en ese lugar de la ruta

El bloque pide tres piezas previas. La primera es [B05](../B05/README.md), Lógica y demostración. Allí se aprende qué es una proposición, qué significan «y», «o», «si… entonces» y «para todo», y cómo se construye una demostración por cuadros, por contradicción o por inducción. Sin eso, un asistente de pruebas es un idioma extranjero sin gramática conocida.

La segunda es [B10](../B10/README.md), Complejidad discreta. Aquí importa una idea muy concreta: comprobar una solución suele ser mucho más barato que encontrarla. Esa asimetría es el motor de los certificados. Un solver puede tardar horas en hallar una respuesta, pero una persona o un programa pequeño puede validarla en segundos. Entender por qué eso es posible, y cuándo no lo es, exige el vocabulario de la complejidad.

La tercera es [B81](../B81/README.md), Descubrimiento algorítmico. Ese bloque enseña a ver los algoritmos como objetos que también se buscan, se comparan y se verifican. B82 toma esa mirada y la lleva a las demostraciones: una prueba es, en cierto sentido, un programa, y encontrarla es un problema de búsqueda. Venir de B81 ayuda a no sorprenderse cuando, más adelante, se hable de la correspondencia entre pruebas y programas.

El orden tiene también una razón práctica. Los bloques siguientes de la ruta hablan de regresión simbólica, de agentes que investigan y de modelos que proponen hipótesis. Todos ellos producen afirmaciones. Antes de seguir, conviene saber qué significa comprobar una afirmación de verdad. Este bloque funciona como un filtro de calidad para lo que vendrá: enseña a pedir un certificado donde otros se conforman con una explicación elocuente.

Por último, es un bloque que corrige una ilusión frecuente. Cuando una IA escribe una prueba larga y limpia, es fácil creer que debe ser correcta. Aquí se aprende a desconfiar de esa sensación y a sustituirla por un procedimiento: formalizar, verificar, revisar el enunciado y registrar qué se supone.

## Antes de empezar

No necesitas saber Lean ni haber usado un solver. Necesitas tres cosas modestas. Primero, soltura con la lógica elemental: saber que «si p entonces q» no es lo mismo que «si q entonces p», y que una frase con «para todo» se refuta con un solo caso en contra. Segundo, familiaridad con la inducción matemática en su forma clásica, con su caso base y su paso inductivo. Tercero, saber leer un fragmento corto de Python, porque los ejemplos numéricos se comprueban con código.

Conviene adoptar cuatro hábitos desde el principio. El primero es escribir los enunciados con precisión antes de intentar probarlos. El segundo es buscar siempre un contraejemplo antes de invertir horas en una prueba, porque a veces la afirmación es simplemente falsa. El tercero es distinguir lo que se ha comprobado de lo que se ha supuesto. El cuarto es anotar cuál es la base de confianza de cada resultado: ¿lo verificó una persona, un programa pequeño, un programa grande o nadie?

Una nota sobre la notación. Cuando aparezca código de Lean, se mostrará en bloques aparte y se explicará línea a línea. Esos fragmentos son ilustrativos y no se han ejecutado en este entorno, así que deben revisarse contra la versión de Lean que uses. Los fragmentos de Python, en cambio, sí se han ejecutado y sus resultados son los que se citan. Los símbolos lógicos se explican la primera vez que aparecen, y en el glosario del final están los términos con su equivalente en inglés, necesario para leer la documentación de las herramientas.

También conviene una actitud. Muchas personas creen que formalizar es «hacer lo mismo con más burocracia». No es así. Formalizar obliga a decidir cosas que el lenguaje natural deja en la sombra: qué tipo de objeto es cada símbolo, qué se supone y qué se concluye, en qué orden se cuantifican las variables. Esa obligación es incómoda y es, precisamente, su valor. Si una regla te parece rígida, pregúntate qué ambigüedad estaba evitando.

## Mapa del bloque

El bloque tiene veintisiete clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que presentan las ideas centrales: AlphaProof, Lean, tácticas, tipos, lemas, certificados, contraejemplos, pruebas automatizadas, límites de los modelos de lenguaje y revisión formal. La segunda, llamada profundización y transferencia, reúne diecisiete clases que van al detalle técnico y a los casos delicados: sintaxis y semántica, tipos dependientes, la correspondencia entre pruebas y programas, tácticas de Lean, bibliotecas, pruebas elementales, inducción, reescritura, SMT, certificados de solvers, contraejemplos extraídos, evidencia científica, hipótesis de modelos, axiomas, formalizaciones erróneas, límites de decidibilidad e integración continua.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  SS[Sintaxis y semántica] --> TD[Tipos dependientes]
  TD --> CH[Curry-Howard]
  CH --> LE[Lean y tácticas]
  LE --> LB[Lemas y bibliotecas]
  LB --> PE[Pruebas elementales]
  PE --> IN[Inducción formal]
  IN --> RS[Reescritura]
  LE --> SMT[Demostración con SMT]
  SMT --> CS[Certificados de solvers]
  CS --> CE[Contraejemplos validados]
  LE --> AP[AlphaProof y pruebas automáticas]
  AP --> LL[Límites de los LLM]
  LL --> HV[Verificar hipótesis de LLM]
  PE --> AX[Axiomas y consistencia]
  AX --> FI[Formalización incorrecta]
  AX --> DI[Decidibilidad e incompletitud]
  CS --> CI[Pruebas en CI]
  HV --> CI
```

La primera figura es un esquema de la cadena de confianza de una prueba formal. Se lee de izquierda a derecha en cinco etapas: un enunciado en lenguaje natural, su formalización, la búsqueda de la prueba, la comprobación por el núcleo verificador y la aceptación. Debajo de las etapas se señalan los riesgos de cada una. Lo importante es la frase final del dibujo: el verificador garantiza que la prueba es válida respecto al enunciado formal, pero no garantiza que ese enunciado diga lo que querías decir.

![Cadena de confianza de una prueba formal en cinco etapas](../../assets/diagrams/B82/01-cadena-de-confianza.svg)

Esa figura vuelve una y otra vez en el bloque. Las clases de Lean, tácticas y lemas viven en las etapas dos a cuatro. Las de certificados y solvers viven en la cuarta. Las de formalización incorrecta, axiomas y evidencia científica nos recuerdan que la primera y la segunda etapa son humanas y falibles. La integración continua intenta automatizar el control de todo el recorrido.

La segunda figura resume la correspondencia entre la lógica y los programas con tipos. A la izquierda están las proposiciones: «si A entonces B», «A y B», «A o B», «verdadero», «falso». A la derecha, los tipos que les corresponden: funciones, pares, sumas, un tipo con un solo valor y un tipo vacío. Es el corazón conceptual del bloque, y se desarrolla en las clases de tipos dependientes y de Curry-Howard.

![Tabla de dos columnas que traduce proposiciones en tipos y pruebas en programas](../../assets/diagrams/B82/02-curry-howard.svg)

Para leerla, piensa en un ejemplo cotidiano. Demostrar «si llueve entonces el suelo se moja» equivale a tener un procedimiento que, dada una prueba de que llueve, entrega una prueba de que el suelo se moja. Eso es exactamente una función. Demostrar «A y B» es entregar las dos pruebas juntas, como un par. Demostrar «A o B» es entregar una de las dos, indicando cuál. No hay magia: es una forma de contabilidad en la que las pruebas son cosas que se pueden construir y manipular.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B82-C01 — AlphaProof](B82-C01.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C02 — Lean](B82-C02.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C03 — Tácticas](B82-C03.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C04 — Tipos](B82-C04.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C05 — Lemas](B82-C05.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C06 — Certificados](B82-C06.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C07 — Contraejemplos](B82-C07.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C08 — Pruebas automatizadas](B82-C08.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C09 — Límites de LLM](B82-C09.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C10 — Revisión formal](B82-C10.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C11 — Sintaxis y semántica formal](B82-C11.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C12 — Tipos dependientes y proposiciones](B82-C12.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C13 — Correspondencia Curry-Howard](B82-C13.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C14 — Tácticas de Lean](B82-C14.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C15 — Lemas y bibliotecas](B82-C15.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C16 — Construcción de pruebas elementales](B82-C16.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C17 — Inducción formal](B82-C17.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C18 — Reescritura y simplificación](B82-C18.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C19 — Demostración asistida por SMT](B82-C19.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C20 — Certificados de solvers](B82-C20.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C21 — Extracción y validación de contraejemplos](B82-C21.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C22 — AlphaProof y evidencia científica](B82-C22.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C23 — Verificación de hipótesis de LLM](B82-C23.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C24 — Axiomas y consistencia](B82-C24.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C25 — Teoremas falsos por formalización incorrecta](B82-C25.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C26 — Límites de decidibilidad e incompletitud](B82-C26.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
| [B82-C27 — Integración de pruebas en CI](B82-C27.md) | 📝 ficha (por desarrollar) | B05, B10, B81 |
<!-- clases:fin -->

## Clase por clase

Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Ninguna de estas clases está desarrollada todavía: son fichas de temario revisado cuyo desarrollo está pendiente. Lo que sigue describe lo que se estudiará.

### B82-C01 — AlphaProof

La pregunta es qué significa que un sistema de inteligencia artificial «demuestre» un teorema. La idea central es que AlphaProof, según lo comunicado por DeepMind, combina un modelo que propone pasos con un verificador formal, Lean, que acepta o rechaza cada uno. Por eso no basta con que la prueba suene bien: tiene que compilar. Un ejemplo sencillo sirve de brújula. Un modelo puede proponer «aplica inducción sobre n», y el verificador decide si eso deja los objetivos correctos. Lo que cuesta es separar el anuncio de los hechos: cifras, problemas resueltos y condiciones de la prueba deben leerse en la fuente primaria, y aquí se tratan como consulta en línea no verificada. Conecta con Lean, con pruebas automatizadas y con AlphaProof y evidencia científica.

### B82-C02 — Lean

La pregunta es qué es Lean y por qué sirve para razonar. Lean es un lenguaje de programación y, a la vez, un asistente de pruebas: un entorno donde enunciados y demostraciones son código que se compila. La idea central es que si la demostración compila, el núcleo del sistema ha comprobado cada paso. Un ejemplo breve: el enunciado de que sumar cero a un número natural lo deja igual se escribe como un teorema y se cierra con una prueba corta. Lo difícil al principio es la sintaxis y leer los mensajes de error, que parecen crípticos. Conecta con Tácticas, con Tipos y con la clase de tácticas de Lean de la segunda fase.

### B82-C03 — Tácticas

La pregunta es cómo se construye una prueba sin escribir cada término a mano. Una táctica es una instrucción que transforma el objetivo pendiente en objetivos más simples. La idea central es trabajar hacia atrás: partes de lo que quieres demostrar y lo descompones. Un ejemplo: para probar «p y q», la táctica de constructor deja dos objetivos, uno para p y otro para q. Lo que suele costar es saber qué táctica elegir y entender el estado de la prueba tras aplicarla. Conecta con Lean, con Lemas, con Reescritura y simplificación y con Demostración asistida por SMT, que automatizan tramos enteros.

### B82-C04 — Tipos

La pregunta es qué es un tipo y por qué importa en matemáticas. Un tipo clasifica objetos: los números naturales, las listas, las funciones de un conjunto en otro. La idea central es que el verificador rechaza lo que no encaja, igual que no se puede sumar una lista con una fecha. Un ejemplo: una función de naturales a naturales tiene un tipo que dice qué recibe y qué devuelve. Lo que cuesta es abandonar la intuición de conjuntos, donde un objeto puede pertenecer a muchos conjuntos, y aceptar que en la teoría de tipos cada objeto tiene un tipo canónico. Conecta con Tipos dependientes y con Curry-Howard, donde los tipos también expresan proposiciones.

### B82-C05 — Lemas

La pregunta es cómo se divide una demostración grande en piezas manejables. Un lema es un resultado auxiliar que se demuestra aparte y se reutiliza. La idea central es la misma que en programación: no repetir código, nombrar lo que se repite. Un ejemplo: para probar una propiedad de las listas ordenadas, primero se prueba un lema sobre insertar un elemento. Lo que cuesta es decidir cuándo conviene extraer un lema y con qué enunciado exacto, porque un lema mal planteado no se puede aplicar. Conecta con Tácticas, con Lemas y bibliotecas de la segunda fase y con Construcción de pruebas elementales.

### B82-C06 — Certificados

La pregunta es cómo comprobar con poco esfuerzo algo que costó mucho encontrar. Un certificado es un objeto pequeño que acompaña a una respuesta y permite verificarla con rapidez. La idea central es la asimetría entre buscar y comprobar. Un ejemplo: si alguien afirma que un número es compuesto, basta que entregue un divisor, y comprobarlo es una división. Lo que cuesta es entender qué certifica exactamente y qué sigue siendo confianza ciega, por ejemplo en el programa que comprueba el certificado. Conecta con Complejidad discreta de B10, con Certificados de solvers y con Contraejemplos, que son certificados de falsedad.

### B82-C07 — Contraejemplos

La pregunta es cómo se refuta una afirmación universal. Un contraejemplo es un caso concreto que cumple las hipótesis y viola la conclusión. La idea central es que un solo caso basta para derribar un «para todo». Un ejemplo clásico: la expresión n al cuadrado más n más cuarenta y uno da primos para los valores de n de 0 a 39, pero falla en n igual a 40, porque da 1681, que es 41 por 41. Lo que cuesta es buscar con método y no confiar en que «hasta ahora funcionó». Conecta con Extracción y validación de contraejemplos y con Teoremas falsos por formalización incorrecta.

### B82-C08 — Pruebas automatizadas

La pregunta es qué parte de una demostración puede encontrar una máquina sin ayuda. Hay procedimientos de decisión para ciertas teorías, como la aritmética lineal, y hay búsqueda guiada por heurísticas o por modelos para el resto. La idea central es que automatizar la búsqueda no obliga a confiar en ella, siempre que el resultado se verifique. Un ejemplo: una táctica que cierra desigualdades lineales entre enteros. Lo que cuesta es entender por qué una táctica falla y qué le falta. Conecta con AlphaProof, con Demostración asistida por SMT y con Integración de pruebas en CI.

### B82-C09 — Límites de LLM

La pregunta es qué no pueden hacer de forma fiable los modelos de lenguaje al razonar. Un modelo genera texto probable, no deriva con garantías. La idea central es que su salida puede contener pasos que parecen válidos y no lo son, y que su confianza aparente no es una medida de corrección. Un ejemplo: pedirle una cuenta larga y recibir un resultado limpio pero equivocado en un dígito. Lo que cuesta es no sobrecorregir: los modelos también ayudan, sobre todo proponiendo pasos que luego se verifican. Conecta con Verificación de hipótesis de LLM, con Revisión formal y con AlphaProof.

### B82-C10 — Revisión formal

La pregunta es qué hay que mirar cuando una prueba ya compila. La idea central es que una prueba aceptada puede probar algo distinto de lo que se quería. La revisión se centra en tres cosas: el enunciado formal, las definiciones usadas y los axiomas adicionales. Un ejemplo: comprobar que una definición de «primo» incluye que el número sea mayor que uno. Lo que cuesta es hacer esa lectura crítica con la misma atención que se pone al buscar la prueba. Conecta con Axiomas y consistencia, con Teoremas falsos por formalización incorrecta y con Integración de pruebas en CI.

### B82-C11 — Sintaxis y semántica formal

La pregunta es qué distingue la forma de una expresión de su significado. La sintaxis dice qué cadenas de símbolos están bien formadas. La semántica dice qué significan o cuándo son verdaderas. La idea central es que una prueba formal opera sobre la forma, mientras que la verdad se define sobre el significado, y que la corrección de un sistema consiste en que ambas coinciden. Un ejemplo: en lógica proposicional, la fórmula p y no p se rechaza por su forma de contradicción y por su tabla de verdad. Cuesta mantener separados los dos planos. Conecta con Axiomas y consistencia y con Límites de decidibilidad.

### B82-C12 — Tipos dependientes y proposiciones

La pregunta es qué ocurre cuando un tipo puede depender de un valor. Un ejemplo es el tipo de los vectores de longitud n, que cambia con n. La idea central es que, si los tipos pueden depender de valores, también pueden expresar afirmaciones: «n es par» se vuelve un tipo, y tener un valor de ese tipo es tener una prueba. Cuesta aceptar que un tipo pueda ser una afirmación y no solo una colección. Conecta con Tipos, con Curry-Howard y con Construcción de pruebas elementales, donde se ve que las afirmaciones se construyen como se construye cualquier objeto.

### B82-C13 — Correspondencia Curry-Howard

La pregunta es por qué las pruebas se parecen tanto a los programas. La correspondencia dice que las proposiciones son tipos y las pruebas son programas de ese tipo. La idea central está en la segunda figura del bloque: una implicación es una función, una conjunción es un par y una disyunción es una suma. Un ejemplo: la prueba de que «A y B» implica «B y A» es el programa que intercambia las dos componentes de un par. Cuesta porque exige pensar con dos vocabularios a la vez. Conecta con Tipos dependientes, con Lean y con Tácticas de Lean.

### B82-C14 — Tácticas de Lean

La pregunta es cuáles son las tácticas de uso diario y cómo se combinan. Se estudian las que introducen hipótesis, separan casos, aplican lemas, reescriben y cierran objetivos. La idea central es que una buena prueba en tácticas se lee como un guion: cada línea tiene un propósito visible. Un ejemplo: una prueba que introduce dos hipótesis, separa un «y» en dos partes y cierra cada una con una regla conocida. Lo que cuesta es leer el estado de la prueba tras cada paso. Conecta con Tácticas de la primera fase, con Lemas y bibliotecas y con Reescritura y simplificación.

### B82-C15 — Lemas y bibliotecas

La pregunta es cómo aprovechar lo que otras personas ya han formalizado. Una biblioteca es una colección de definiciones y lemas organizada para reutilizarse. La idea central es que buena parte de formalizar consiste en encontrar el lema correcto y ajustar su forma, más que en demostrar desde cero. Un ejemplo: antes de probar que una suma es conmutativa, se busca si la biblioteca ya la incluye. Lo que cuesta es navegar nombres y convenciones. Conecta con Lemas, con Construcción de pruebas elementales y con Integración de pruebas en CI, porque las dependencias deben fijarse por versión.

### B82-C16 — Construcción de pruebas elementales

La pregunta es cómo se pasa de una demostración en papel a una formal. Se parte de pruebas cortas: propiedades de la lógica, de los naturales y de los conjuntos. La idea central es traducir cada paso informal en una táctica o en un lema, y detectar los pasos que el papel «se saltaba». Un ejemplo: probar que la suma de dos números pares es par obliga a escribir qué significa ser par. Lo que cuesta es la cantidad de detalle que la intuición omite. Conecta con Lemas y bibliotecas, con Inducción formal y con Revisión formal.

### B82-C17 — Inducción formal

La pregunta es cómo se justifica la inducción dentro de un sistema formal. En Lean, un tipo inductivo como los naturales viene con su principio de inducción: para probar algo de todos los naturales basta probarlo para el cero y probar que si vale para n vale para n más uno. La idea central es que la inducción no es un truco aparte, sino la consecuencia de cómo se define el tipo. Un ejemplo: la suma de los n primeros números impares es n al cuadrado, comprobada por código hasta 499 y demostrada por inducción. Conecta con Reescritura y con Pruebas elementales.

### B82-C18 — Reescritura y simplificación

La pregunta es cómo sustituir expresiones equivalentes de forma ordenada. Reescribir es aplicar una igualdad conocida para cambiar una parte de la expresión. Simplificar es hacerlo con un conjunto de reglas hasta que no queden cambios posibles. La idea central es que la igualdad permite cambiar «iguales por iguales», pero la dirección importa para que el proceso termine. Un ejemplo: reescribir cero más n como n con un lema de la biblioteca. Cuesta detectar bucles y saber cuándo una regla no debería ser automática. Conecta con Tácticas de Lean y con Inducción formal.

### B82-C19 — Demostración asistida por SMT

La pregunta es cómo usar un solver de satisfacibilidad módulo teorías. Un solver SMT decide si una fórmula con aritmética, vectores de bits u otras teorías admite una asignación que la haga verdadera. La idea central es probar un teorema pidiendo al solver que busque un caso donde falle: si no existe, el teorema vale. Un ejemplo: comprobar que dos expresiones enteras son equivalentes para todos los valores de entrada. Lo que cuesta es traducir bien el problema y entender un resultado «desconocido». Conecta con Pruebas automatizadas y con Certificados de solvers.

### B82-C20 — Certificados de solvers

La pregunta es cómo desconfiar menos de un solver. Los solvers son programas grandes y pueden tener errores. La idea central es que, cuando responden «insatisfacible» o «satisfacible», pueden entregar un testigo que otro programa más simple valida. Un ejemplo: una asignación que satisface cada cláusula se comprueba en tiempo lineal, y una refutación se comprueba paso a paso. Cuesta entender qué formato de certificado usa cada herramienta y qué parte del proceso queda fuera de la comprobación. Conecta con Certificados, con Demostración asistida por SMT y con Revisión formal.

### B82-C21 — Extracción y validación de contraejemplos

La pregunta es cómo convertir el fallo de un solver en un caso comprensible. Cuando una fórmula no se cumple, el solver suele entregar un modelo, es decir, valores concretos que la violan. La idea central es extraer ese modelo, traducirlo al problema original y comprobarlo con otro método. Un ejemplo: una desigualdad aparentemente cierta falla en un caso límite, como n igual a cero. Cuesta distinguir un contraejemplo real de uno producido por una formalización errónea. Conecta con Contraejemplos, con Certificados de solvers y con Teoremas falsos por formalización incorrecta.

### B82-C22 — AlphaProof y evidencia científica

La pregunta es cómo leer críticamente el anuncio de un sistema que resuelve problemas. La idea central es separar cuatro niveles: la teoría que lo sustenta, la simulación o la evaluación interna, el resultado experimental con condiciones publicadas y la afirmación comercial o de divulgación. Un ejemplo: ante la frase «resolvió problemas de olimpiada», se pregunta cuántos, con qué tiempo, con qué traducción del enunciado y con qué recursos. Cuesta resistir el relato épico. No se afirma aquí ninguna cifra sin verificar. Conecta con AlphaProof, con Límites de LLM y con Revisión formal.

### B82-C23 — Verificación de hipótesis de LLM

La pregunta es qué hacer con una conjetura propuesta por un modelo. La idea central es tratarla como una hipótesis: primero se busca un contraejemplo, luego se formaliza y solo entonces se intenta probar. Un ejemplo: un modelo sugiere que cierta fórmula da siempre un número primo, y una búsqueda ordenada la refuta en un caso pequeño. Cuesta mantener la disciplina de verificar incluso lo que parece obvio. Se compara siempre con una línea base clásica, por ejemplo una búsqueda exhaustiva o una prueba hecha a mano. Conecta con Límites de LLM, con Contraejemplos y con Extracción de contraejemplos.

### B82-C24 — Axiomas y consistencia

La pregunta es sobre qué se apoya todo el edificio. Un axioma es una afirmación que se acepta sin demostrar, y un sistema es consistente si no permite demostrar una contradicción. La idea central es que añadir un axioma sin cuidado puede volver inútil el sistema, porque de una contradicción se sigue cualquier cosa. Un ejemplo: declarar un axioma falso hace que cualquier teorema «se pruebe». Cuesta aceptar que la consistencia de un sistema potente no se puede demostrar desde dentro. Conecta con Límites de decidibilidad e incompletitud, con Revisión formal y con Teoremas falsos.

### B82-C25 — Teoremas falsos por formalización incorrecta

La pregunta es cómo puede una prueba válida demostrar algo que no es lo que se pretendía. La idea central es que el verificador comprueba el enunciado formal, y ese enunciado puede traducir mal el original. Un ejemplo muy sencillo: en los naturales con división entera, «n dividido entre dos, multiplicado por dos, es igual a n» es falso para n igual a tres, porque da dos. Cuesta detectarlo porque la prueba, si existe, es correcta. Conecta con Revisión formal, con Axiomas y consistencia y con Extracción de contraejemplos.

### B82-C26 — Límites de decidibilidad e incompletitud

La pregunta es qué problemas ningún algoritmo puede resolver en general. Un problema es decidible si existe un procedimiento que siempre termina con la respuesta correcta. La idea central es que hay problemas indecidibles, y que los sistemas formales suficientemente potentes tienen enunciados verdaderos que no pueden demostrar. Un ejemplo clásico es el problema de la parada: no existe un programa que decida, para cualquier programa y entrada, si termina. Cuesta no extraer conclusiones exageradas, como que «las matemáticas son inconsistentes». Conecta con Axiomas y consistencia y con Pruebas automatizadas.

### B82-C27 — Integración de pruebas en CI

La pregunta es cómo conseguir que una prueba siga siendo válida cuando el proyecto cambia. La integración continua ejecuta comprobaciones automáticas en cada cambio. La idea central es tratar las demostraciones como código: se compilan, se versionan y se rechazan si fallan. Un ejemplo: un cambio en una definición rompe tres teoremas, y el sistema lo señala antes de aceptar el cambio. Cuesta fijar versiones de herramientas y bibliotecas para que el resultado sea reproducible. Conecta con Lemas y bibliotecas, con Certificados de solvers y con Revisión formal.

## Conceptos clave paso a paso

### Enunciar, probar, verificar

Empecemos por lo más básico. Un enunciado es una frase que puede ser verdadera o falsa. Una prueba es una cadena de pasos que lleva de lo que se supone a lo que se afirma. Verificar es comprobar que cada paso es legítimo según unas reglas fijas. En papel, el verificador es una persona que lee con atención. En un asistente de pruebas, es un programa pequeño llamado núcleo, que solo conoce unas pocas reglas y las aplica sin cansarse.

La idea que organiza el bloque es que estas tres actividades pueden separarse. Una persona, un programa de búsqueda o un modelo de IA pueden proponer la prueba. Pero quien decide si es válida es siempre el verificador. Si la propuesta viene de una fuente poco fiable, no importa: lo único que se necesita es que el verificador sea fiable. Esa es la gran ventaja de lo formal frente a lo que solo parece convincente.

### Sintaxis y semántica

La sintaxis es la gramática: qué secuencias de símbolos son fórmulas bien escritas. La semántica es el significado: cuándo una fórmula es verdadera. Una analogía útil es un juego de mesa. La sintaxis es el reglamento que dice qué movimientos son legales. La semántica es la idea de «ganar», que existe fuera de las reglas. Un buen sistema formal es aquel en el que los movimientos legales llevan solo a posiciones realmente ganadoras. Esa propiedad se llama corrección.

La analogía tiene un límite: en un juego uno puede ver el tablero, y en lógica la verdad de un enunciado sobre infinitos objetos no se puede «ver» directamente. Por eso la semántica se define con cuidado, y por eso la relación entre lo demostrable y lo verdadero es uno de los temas centrales de la lógica del siglo veinte.

### Tipos y proposiciones

Un tipo es una etiqueta que dice qué clase de cosa es un objeto. Esa etiqueta evita errores tontos, como sumar peras con fechas. En los sistemas que usa Lean hay una idea más profunda. Una proposición, por ejemplo «dos más dos es cuatro», también es un tipo. Y una prueba de esa proposición es un objeto que habita ese tipo. Si el tipo está vacío, la proposición no tiene prueba.

Esto parece extraño al principio. Ayuda pensar en un buzón. La proposición es el buzón y la prueba es la carta que contiene. Un buzón con carta indica que la afirmación está probada. Un buzón que no puede tener cartas, porque nada encaja en él, es una afirmación falsa. La analogía se queda corta en un punto: en lógica, varias cartas distintas pueden probar lo mismo, y para Lean a menudo todas valen igual, algo que se llama irrelevancia de las pruebas.

### Curry-Howard

La correspondencia de Curry y Howard es el nombre de esa identificación. Una implicación «si A entonces B» corresponde a una función que transforma pruebas de A en pruebas de B. Una conjunción corresponde a un par. Una disyunción corresponde a una suma, donde se indica de qué lado se viene. La negación de A se entiende como «A implica falso», es decir, una función que, dada una prueba de A, produciría algo imposible.

La utilidad práctica es enorme. Comprobar una prueba se convierte en comprobar que un programa tiene el tipo correcto. Y construir una prueba se parece a escribir un programa guiado por los tipos. No hay que adoptar esta mirada para usar Lean, pero entenderla explica por qué el sistema se comporta como se comporta.

### Tácticas y términos

Hay dos maneras de escribir una prueba en Lean. La primera es escribir directamente el término, el programa que habita el tipo. La segunda es usar tácticas, que son instrucciones que construyen ese término por ti. Las tácticas funcionan hacia atrás: el sistema muestra un objetivo pendiente y cada táctica lo transforma en otros más sencillos hasta que no queda ninguno.

Una táctica no es de fiar por sí misma. Lo que se acepta es el término que produce, y el núcleo lo comprueba. Así, una táctica potente y complicada puede tener errores internos sin comprometer la corrección de las pruebas, porque si genera un término incorrecto, el núcleo lo rechaza. Este principio, que separa lo que construye de lo que comprueba, aparece también en los certificados.

### Lemas y bibliotecas

Un lema es un resultado intermedio. Una biblioteca es un conjunto organizado de definiciones y lemas. Casi nadie formaliza desde cero: se parte de lo que existe y se añade lo que falta. Por eso buena parte del oficio consiste en buscar el nombre de un lema y entender en qué forma exacta está enunciado. Un lema que parece el mismo puede tener las variables en otro orden o una hipótesis adicional.

Una consecuencia práctica: las bibliotecas cambian. Un nombre puede renombrarse, un enunciado puede reorganizarse. Por eso, para que una prueba se pueda reproducir, hay que fijar la versión de la biblioteca que se usó. Esa es una de las razones de la última clase del bloque, sobre integración continua.

### Inducción y recursión

Inducir sobre los números naturales es probar un caso base y un paso que lleva de n a n más uno. En un asistente de pruebas, esa estructura se obtiene de la definición misma del tipo de los naturales: un natural es cero o es el sucesor de otro natural. Probar algo por inducción es, entonces, considerar los dos casos y suponer la propiedad para el natural anterior.

La inducción tiene una compañera: la recursión, que sirve para definir funciones con la misma estructura. Una función definida por recursión se calcula, y esa capacidad de cálculo es la que permite a veces cerrar una prueba con solo «evaluar». Se verá con detalle en la clase de inducción formal y en la de reescritura.

### Certificados y verificación barata

Un certificado es una evidencia compacta de que una respuesta es correcta. La idea nace de una asimetría. Encontrar un divisor de un número grande puede costar mucho. Comprobar que un divisor dado divide al número cuesta una división. Entonces, en vez de pedir que confiemos en quien busca, le pedimos que entregue el certificado y lo comprobamos nosotros.

Hay certificados de «sí» y certificados de «no». Para decir que una fórmula es satisfacible, se entrega una asignación de valores. Para decir que no lo es, se entrega una refutación, una cadena de pasos que lleva a la contradicción. Los segundos suelen ser más grandes y más difíciles de producir, y por eso muchas herramientas ofrecen mejores garantías para uno de los casos que para el otro.

### Contraejemplos

Un contraejemplo es el certificado de que una afirmación universal es falsa. Si alguien dice «para todo n se cumple P», un único n donde P falla lo desmiente. Su valor pedagógico es alto: buscar un contraejemplo obliga a leer el enunciado con atención y a probar casos límite. Su valor práctico también: evita invertir tiempo en demostrar algo falso.

Un contraejemplo no prueba una afirmación existencial ni una universal. Que no encuentres uno tras mil intentos no significa que no exista. Esa distinción, entre «no encontré» y «no hay», es central en todo el bloque y reaparece al hablar de las hipótesis de los modelos de lenguaje.

### Solvers SAT y SMT

Un solver SAT recibe una fórmula lógica y decide si existe una asignación de verdadero y falso que la haga verdadera. Un solver SMT hace lo mismo con teorías añadidas, como los números enteros o los vectores de bits. Son programas muy optimizados que resuelven en segundos problemas que a una persona le llevarían una vida. Pero son grandes y complejos, y pueden contener errores.

La técnica habitual para usarlos en una demostración es negar el teorema y preguntar al solver si esa negación puede cumplirse. Si responde que no, el teorema vale para todos los casos que la teoría cubre. Si responde que sí, entrega un modelo, que es un contraejemplo concreto. De ahí la importancia de validarlo fuera del solver.

### Axiomas, consistencia y completitud

Un sistema formal parte de axiomas, y de ellos deduce teoremas. Es consistente si no demuestra a la vez una afirmación y su negación. Es completo si, para cada enunciado de su lenguaje, demuestra el enunciado o su negación. Los teoremas de incompletitud de Gödel dicen, en esencia, que un sistema consistente y suficientemente potente para hablar de aritmética no puede ser completo. Esta es una formulación aproximada; las hipótesis exactas deben consultarse en una fuente primaria.

Esto no significa que las matemáticas sean frágiles. Significa que ningún sistema único lo captura todo y que conviene saber con qué axiomas se trabaja. En Lean existen axiomas que se pueden activar o no, como el del tercero excluido. Un teorema que depende de ellos debe declararlo, y la revisión formal consiste en parte en leer esa lista.

### Decidibilidad

Un problema es decidible si existe un algoritmo que siempre termina y responde bien. Hay problemas decidibles muy útiles, como la aritmética lineal sobre los enteros sin multiplicación de variables. Y hay problemas indecidibles, como el de saber si un programa arbitrario termina. La frontera entre ambos explica por qué los asistentes de pruebas necesitan a la vez automatización y una persona que guíe: no existe una máquina que demuestre todo lo demostrable de forma garantizada.

## Ejemplos guiados

Los cálculos de esta sección se ejecutaron con Python 3 para comprobar las cifras. Los fragmentos de Lean que aparecen no se han ejecutado en este entorno.

### Ejemplo 1: inducción sobre una suma y comprobación numérica

Afirmación: la suma de los números de 1 a n vale n por (n más 1) dividido entre 2. Primero se prueba el caso base. Para n igual a 1, la suma es 1 y la fórmula da 1 por 2 entre 2, es decir, 1. Después se supone que la fórmula vale para n y se prueba para n más 1. La suma hasta n más 1 es la suma hasta n más el término (n más 1). Con la hipótesis, queda n por (n más 1) entre 2 más (n más 1). Sacando factor común (n más 1) se obtiene (n más 1) por (n más 2) entre 2, que es la fórmula con n más 1. La inducción está cerrada.

La comprobación con código es una prueba de cordura, no una prueba. Para todos los n entre 0 y 1000 la igualdad se cumple, y eso solo cubre 1001 casos de infinitos. La inducción es lo que cubre todos.

```python
print(all(sum(range(1, n + 1)) == n * (n + 1) // 2 for n in range(0, 1001)))
```

Resultado: `True`. En un asistente de pruebas, el mismo esquema se escribe indicando los dos casos de la inducción y dejando que una táctica de aritmética cierre cada uno. Algo parecido a lo siguiente, que debe revisarse contra tu versión de Lean:

```lean
example (n : Nat) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => omega
```

### Ejemplo 2: un contraejemplo que desmonta un patrón bonito

Afirmación tentadora: n al cuadrado más n más 41 es primo para todo n natural. Se comprueba para n igual a 0, 1, 2 y así sucesivamente. Los primeros casos parecen darle la razón, y de hecho se cumple para todos los n de 0 a 39. Pero la búsqueda ordenada encuentra el primer fallo en n igual a 40: 40 al cuadrado es 1600, más 40 es 1640, más 41 es 1681, y 1681 es 41 por 41.

```python
def es_primo(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
print([n for n in range(60) if not es_primo(n * n + n + 41)][:3])
print(40 * 40 + 40 + 41, 41 * 41)
```

Resultados: la lista `[40, 41, 44]` y los valores `1681 1681`. Moraleja: cuarenta aciertos seguidos no demuestran nada. El contraejemplo sí es una prueba completa de falsedad, y se verifica con una sola multiplicación.

### Ejemplo 3: un certificado de que un número es compuesto

Se quiere saber si 4294967297, que es 2 elevado a 32 más 1, es primo. Encontrar un divisor a mano parece difícil. Pero alguien entrega el certificado: el número 641. Comprobarlo cuesta una división: 4294967297 entre 641 da 6700417, y el resto es cero. Además, 641 por 6700417 es otra vez 4294967297. Por tanto el número es compuesto.

```python
print((2**32 + 1) % 641, (2**32 + 1) // 641, 641 * 6700417)
```

Resultado: `0 6700417 4294967297`. Fíjate en la asimetría. Quien lo halló pudo tardar mucho. Quien lo verifica hace dos operaciones. El certificado no dice cómo se encontró el divisor y no hace falta. Un caso así es el modelo en pequeño de lo que hacen los solvers con sus certificados.

### Ejemplo 4: demostrar por exhaustividad con una tabla de verdad

Se quiere comprobar que «si p implica q y q implica r, entonces p implica r». Con tres variables lógicas hay ocho combinaciones. Un programa pequeño recorre las ocho y comprueba que la fórmula resulta verdadera en todas, lo que la hace una tautología. Esto es, en miniatura, lo que hace un solver SAT: negar la fórmula y comprobar que no tiene solución. Por contraste, la fórmula «si p implica q entonces q implica p» falla en una sola combinación, p falso y q verdadero. Eso es un contraejemplo, y es además el error clásico de confundir una implicación con su recíproca.

```python
import itertools
imp = lambda a, b: (not a) or b
print(all(imp(imp(p, q) and imp(q, r), imp(p, r)) for p, q, r in itertools.product([0, 1], repeat=3)))
print([(p, q) for p, q in itertools.product([0, 1], repeat=2) if not imp(imp(p, q), imp(q, p))])
```

Resultados: `True` y `[(0, 1)]`. La tabla vale mientras hay pocas variables. Con n variables hay 2 elevado a n filas, y por eso los solvers usan estrategias más inteligentes que listar todo.

### Ejemplo 5: una formalización que cambia el teorema

Afirmación en lenguaje natural: «si divides un número entre dos y luego multiplicas por dos, recuperas el número». Un estudiante la formaliza sobre los naturales con la división entera, que descarta el resto. La afirmación formal es falsa, y no por un fallo de la prueba, sino del enunciado. Con n igual a 3, la división entera da 1 y al multiplicar por dos queda 2, no 3.

```python
print([(n, n // 2 * 2) for n in range(5)])
```

Resultado: `[(0, 0), (1, 0), (2, 2), (3, 2), (4, 4)]`. La igualdad se rompe en 1 y en 3. Se arregla de dos maneras: añadiendo la hipótesis de que n es par, o trabajando en los racionales, donde la división es exacta. Cualquiera de las dos es un cambio de enunciado, y debe declararse. El verificador habría aceptado sin quejas una prueba de cualquiera de las dos versiones. Por eso la revisión formal es parte del trabajo.

### Ejemplo 6: un certificado de satisfacibilidad

Sea la fórmula con tres variables x, y, z formada por tres cláusulas: «x o y», «no x o z» y «no y o no z». Hay ocho asignaciones posibles. Una búsqueda exhaustiva encuentra que exactamente dos las satisfacen: x falso, y verdadero, z falso; y x verdadero, y falso, z verdadero. Tomemos la primera como certificado. Se comprueba cláusula por cláusula: «x o y» es verdadera porque y lo es; «no x o z» es verdadera porque x es falsa; «no y o no z» es verdadera porque z es falsa. El certificado se valida en tres pasos, sin ninguna búsqueda.

```python
import itertools
cl = [[1, 2], [-1, 3], [-2, -3]]
val = lambda a, l: a[abs(l) - 1] if l > 0 else not a[abs(l) - 1]
sols = [a for a in itertools.product([False, True], repeat=3) if all(any(val(a, l) for l in c) for c in cl)]
print(len(sols), sols)
```

Resultado: `2 [(False, True, False), (True, False, True)]`. Esto ilustra el certificado de «sí». El certificado de «no» sería una refutación, más delicada de producir y más importante de verificar cuando un solver afirma que no hay solución.

## Errores frecuentes y malentendidos

El primero es creer que una prueba que compila demuestra lo que querías. Lo que garantiza el verificador es la validez respecto al enunciado escrito. Si el enunciado traduce mal la idea original, la prueba es perfecta y el resultado es irrelevante. El remedio es leer el enunciado formal como si fuese lo único que existe, y comprobar casos sencillos a mano.

El segundo es confundir una prueba con una explicación convincente. Un texto fluido, producido por una persona o por un modelo, puede contener un paso falso escondido en una frase razonable. Una prueba formal no admite esa clase de vaguedad. Eso no la hace mejor para enseñar, pero sí mejor para confiar.

El tercero es tomar la ausencia de contraejemplos por una prueba. Comprobar mil casos y no ver fallos solo sugiere. El ejemplo del polinomio que da primos hasta n igual a 39 es suficiente aviso. Una prueba exige argumentar para todos los casos, y un contraejemplo exige un solo caso.

El cuarto es fiarse de un solver sin certificado. Los solvers son programas y los programas tienen fallos. Si la respuesta es importante, hay que pedir el testigo o la refutación y validarlos con una herramienta independiente y más simple.

El quinto es olvidar los axiomas. Un teorema puede depender de axiomas adicionales, como el del tercero excluido o el de elección. Eso es legítimo, pero hay que declararlo. Si alguien introduce un axioma nuevo para «desatascar» una prueba, puede estar introduciendo una contradicción sin darse cuenta.

El sexto es confundir implicación con equivalencia. «Si llueve, el suelo se moja» no permite concluir que si el suelo está mojado, llovió. Es un error lógico que el formalismo hace visible porque exige probar cada dirección por separado.

El séptimo es esperar que la inteligencia artificial sustituya al razonamiento. Los sistemas de búsqueda con modelos pueden encontrar pruebas que a una persona le costarían mucho, pero necesitan un verificador, necesitan enunciados bien formalizados y se evalúan con condiciones concretas. Su éxito en un conjunto de problemas no se traduce automáticamente a otros. Y nada de esto permite predecir un sorteo genuinamente aleatorio: una prueba formal trata de lo que es necesariamente cierto, no de lo que va a pasar en una tirada.

El octavo es pensar que la incompletitud invalida las matemáticas. Los teoremas de Gödel limitan lo que un sistema puede demostrar de sí mismo. No impiden que el resto de la aritmética funcione ni que las pruebas verificadas sean válidas.

El noveno es no comparar con una línea base clásica. Cuando una herramienta de IA propone una conjetura o una prueba, la comparación honesta es contra lo que se obtiene con métodos conocidos: búsqueda exhaustiva en un rango, una táctica estándar o una demostración hecha por una persona. Sin esa referencia, no se sabe si la herramienta aporta algo.

## Glosario bilingüe

| Español | Inglés | Idea en una línea |
|---|---|---|
| Proposición | proposition | Afirmación que es verdadera o falsa |
| Demostración o prueba | proof | Cadena de pasos válidos que justifica un enunciado |
| Asistente de pruebas | proof assistant | Programa que ayuda a escribir y comprobar pruebas formales |
| Núcleo verificador | kernel | Parte pequeña que acepta o rechaza cada paso |
| Táctica | tactic | Instrucción que transforma un objetivo en otros más simples |
| Objetivo | goal | Lo que falta por demostrar en un momento dado |
| Tipo | type | Clasificación de un objeto o de una proposición |
| Tipo dependiente | dependent type | Tipo que depende de un valor |
| Correspondencia de Curry y Howard | Curry-Howard correspondence | Pruebas como programas, proposiciones como tipos |
| Lema | lemma | Resultado auxiliar demostrado aparte |
| Biblioteca | library | Colección reutilizable de definiciones y lemas |
| Inducción | induction | Probar un caso base y el paso de n a n más uno |
| Reescritura | rewriting | Sustituir una expresión por otra equivalente |
| Certificado | certificate | Evidencia compacta que permite verificar una respuesta |
| Contraejemplo | counterexample | Caso concreto que refuta una afirmación universal |
| Satisfacibilidad | satisfiability | Existencia de una asignación que hace verdadera una fórmula |
| Solver SMT | SMT solver | Programa que decide fórmulas con teorías añadidas |
| Modelo (de una fórmula) | model | Valores que satisfacen o violan la fórmula |
| Axioma | axiom | Afirmación aceptada sin demostración |
| Consistencia | consistency | Ausencia de contradicciones demostrables |
| Completitud | completeness | Todo enunciado o su negación es demostrable |
| Decidibilidad | decidability | Existencia de un algoritmo que siempre responde bien |
| Corrección | soundness | Lo demostrable es verdadero |
| Formalización | formalization | Traducción de un enunciado informal a uno formal |
| Integración continua | continuous integration | Comprobación automática en cada cambio |

## Al terminar podrás

Al cerrar el bloque deberías ser capaz de explicar con tus palabras la diferencia entre una prueba verificada y un texto plausible. Podrás leer un enunciado formal sencillo y decir qué afirma, qué supone y qué tipo de objeto es cada símbolo.

Podrás traducir una prueba corta de papel a una secuencia de tácticas, identificando qué lema usa cada paso. Podrás distinguir un certificado de «sí» de un certificado de «no» y explicar por qué comprobar suele ser más barato que buscar.

Sabrás buscar un contraejemplo con método, validarlo por un camino independiente y reconocer cuándo el fallo está en el enunciado y no en la afirmación original. Sabrás leer con espíritu crítico el anuncio de un sistema de IA matemática, separando teoría, simulación, resultado experimental y afirmación comercial.

Podrás describir los límites que impone la decidibilidad y la incompletitud sin exagerarlos. Y podrás proponer un esquema de integración continua para un conjunto de pruebas, con versiones fijadas y comprobación automática.

## El hilo entre las clases

Las clases del bloque no son veintisiete temas sueltos. Forman una historia en tres actos. En el primero se presenta el problema: queremos conclusiones que no dependan de la confianza en quien las produce. AlphaProof y los límites de los modelos de lenguaje muestran por qué ese deseo es actual y no teórico. Lean, las tácticas y los tipos ofrecen las herramientas básicas.

En el segundo acto se entra en el motor. La sintaxis y la semántica dan el marco. Los tipos dependientes y Curry-Howard dan la idea unificadora. Las tácticas de Lean, los lemas, las pruebas elementales, la inducción y la reescritura enseñan el oficio. Todo gira alrededor de una misma pregunta: ¿cómo se construye un objeto que el verificador acepte?

En el tercer acto aparecen las dos grandes fuentes de confianza adicional y sus límites. Por un lado, los solvers y sus certificados: se delega la búsqueda en una máquina potente, pero se exige un testigo que otra máquina más simple valide. Por otro, los contraejemplos, que cierran el paso a las afirmaciones falsas. Y por encima de todo, las clases sobre axiomas, formalizaciones incorrectas y decidibilidad recuerdan que la cadena de confianza tiene eslabones humanos y fronteras teóricas.

La última clase, sobre integración continua, cierra el círculo. Convierte todo lo anterior en un hábito de trabajo reproducible: cada cambio dispara una comprobación, y ninguna prueba se da por buena sin pasar por ella. Es la versión práctica de la frase que recorre el bloque: no confiar en lo que parece, verificar lo que se afirma.

## Debates abiertos y límites

Hay preguntas sin respuesta cerrada, y conviene presentarlas como tales. La primera es cuánto debe uno fiarse de las pruebas muy largas verificadas por máquina. Para unos, un verificador pequeño y auditado es más fiable que una revisión humana de miles de páginas. Para otros, sigue habiendo riesgo en la formalización y en el entorno de ejecución. Ambas posturas tienen parte de razón, y la respuesta depende del caso.

La segunda es qué valor tiene una prueba que nadie entiende. Una demostración verificada por computador establece que algo es cierto, pero puede no explicar por qué. Entre quienes hacen matemáticas hay quien valora la comprensión por encima de la certeza y quien considera ambas por igual. Este bloque no zanja el debate; propone que, al menos, se sepa en qué lado de la línea se está.

La tercera es el papel de la IA. Los sistemas que combinan un modelo con un verificador formal son un avance real en la forma de buscar pruebas. Pero cada anuncio debe leerse con cuidado. Hay que preguntar por las condiciones: qué problemas, qué recursos, cuántos intentos, quién formalizó los enunciados y qué se hizo a mano. Cualquier cifra concreta debe tomarse de la fuente primaria y, mientras no se haya consultado, tratarse como consulta en línea no verificada. Y hay que separar lo que es teoría, simulación, resultado experimental y afirmación comercial, porque se parecen en la superficie y valen cosas distintas.

La cuarta es la brecha entre lo informal y lo formal. Formalizar una teoría completa es un trabajo largo, y muchas áreas están poco cubiertas. Un resultado puede ser cierto y aun así no tener formalización disponible. Y una formalización disponible puede no coincidir exactamente con la definición que usa otra comunidad.

La quinta, y la más importante para el espíritu del programa, es el límite de lo que estas herramientas pueden decir del azar. Un asistente de pruebas puede demostrar propiedades de una distribución, de un algoritmo o de un modelo. No puede predecir el resultado de un sorteo genuinamente aleatorio, y ningún sistema de IA ni de computación cuántica lo consigue. Si un proveedor lo afirma, la afirmación es comercial, no matemática, y debe contrastarse con una línea base clásica, que en este caso es sencillamente el azar.

Por último, hay límites propios. Este documento describe un temario, no resultados propios; los fragmentos de Lean no se han ejecutado aquí; y nada sustituye a leer la documentación oficial de la versión que se vaya a usar.

## Cómo estudiar el bloque

Conviene seguir un orden y un ritmo. Primero, lee las dos o tres clases iniciales, sobre AlphaProof, Lean y tácticas, solo para tener el panorama. No intentes dominarlas. Después, pasa a la fase de profundización y vuelve sobre ellas con la perspectiva que dan los tipos y Curry-Howard.

Trabaja con el ordenador abierto. Si instalas Lean, empieza por los ejercicios más pequeños: pruebas de una línea sobre propiedades de la lógica. Si no puedes instalarlo, existen entornos en línea; su disponibilidad y sus versiones deben comprobarse en la documentación oficial. En cualquier caso, practica con Python las comprobaciones numéricas de los ejemplos, porque ver el contraejemplo con tus propios ojos fija mejor la idea.

Usa una rutina de cuatro pasos para cada enunciado nuevo. Escríbelo con precisión. Busca un contraejemplo durante unos minutos. Si no aparece, intenta una prueba en papel. Si la prueba sale, tradúcela a tácticas. Este orden evita la frustración de intentar probar algo falso.

Lleva un cuaderno de errores. Anota cada mensaje de error que no entendiste, qué lo causaba y cómo lo resolviste. En un asistente de pruebas, los mensajes son largos y al principio abruman, pero se repiten, y tras una semana reconocerás los habituales.

Explica en voz alta. Si puedes contarle a alguien por qué una prueba por inducción funciona, y no solo repetir su estructura, la has entendido. Si no puedes, falta una idea.

Reparte el esfuerzo. Las diez primeras clases piden comprensión; las diecisiete siguientes, práctica. Es mejor una hora al día durante varias semanas que una maratón de fin de semana. Y cuando una clase se atasque, avanza y vuelve más tarde: muchas ideas se aclaran con la siguiente.

Una última recomendación sobre el uso de modelos de lenguaje como apoyo. Pueden ayudarte a proponer un camino o a explicar un mensaje de error. Trata siempre su salida como una hipótesis: compílala, pruébala con casos y compárala con lo que haría un método clásico. Si no se verifica, no cuenta.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones a la vez. Has estudiado las veintisiete clases en su secuencia y has hecho a mano los ejercicios propuestos. Has contestado la autoevaluación del bloque y sabes justificar cada respuesta con tus palabras. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento, explicando por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Demuestra por inducción una fórmula de suma sencilla. Entrega un certificado que muestre que un número es compuesto y verifícalo. Encuentra un contraejemplo a una afirmación tentadora y valídalo por otro camino. Detecta en un enunciado formal una traducción errónea del original. Explica qué certifica un solver y qué queda fuera. Y describe, en pocas frases, qué no puede hacer ninguna herramienta, ni de IA ni cuántica, respecto de los sorteos genuinamente aleatorios.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas. Ninguna de las veintisiete está desarrollada todavía, y ninguna se considerará completa sin una revisión humana independiente.

## Referencias

- Lean, documentación oficial y libros de la comunidad («Theorem Proving in Lean 4» y «Mathematics in Lean»): introducción práctica a los asistentes de pruebas. Consulta en línea no verificada de la versión vigente.
- Wadler, P., «Propositions as Types»: artículo de divulgación sobre la correspondencia entre lógica y programación. Consulta en línea no verificada.
- Gödel, K., trabajo de 1931 sobre proposiciones formalmente indecidibles: origen de los teoremas de incompletitud. Consulta en línea no verificada de la edición concreta.
- DeepMind, comunicados y publicaciones sobre AlphaProof y AlphaGeometry: fuente primaria para cualquier cifra o resultado citado. Consulta en línea no verificada.
- Turing, A., trabajo de 1936 sobre números computables y el problema de la decisión: origen del problema de la parada. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B81 Descubrimiento algorítmico](../B81/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B83 Regresión simbólica →](../B83/README.md)**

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
