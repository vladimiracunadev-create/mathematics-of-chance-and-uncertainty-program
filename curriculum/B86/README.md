<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 86 — Fundamentos cuánticos

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 162 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-162-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B85 Ciencia autónoma supervisada](../B85/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B87 Algoritmos cuánticos →](../B87/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 86 — Fundamentos cuánticos](../../assets/diagramas/bloques/B86.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque explica las piezas básicas con las que se describe un ordenador cuántico. No enseña todavía algoritmos famosos ni promete velocidades milagrosas. Enseña el lenguaje: qué es un qubit, qué le pasa cuando lo medimos, cómo se transforma con puertas, qué cambia cuando hay varios qubits juntos y por qué un aparato real nunca se comporta como el dibujo ideal.

Conviene decir desde ya algo importante para un programa sobre azar e incertidumbre. La mecánica cuántica tiene una forma muy particular de probabilidad. Un estado cuántico no es una lista de probabilidades. Es una lista de **amplitudes**, que son números complejos. Las probabilidades salen de ellas al final, cuando se mide, elevando cada amplitud al cuadrado de su módulo. Esa pequeña diferencia lo cambia todo, porque las amplitudes pueden sumarse y cancelarse entre sí, algo que las probabilidades normales jamás hacen.

El bloque tiene treinta y una clases. Las diez primeras forman el núcleo conceptual: qubit, superposición, medición, regla de Born, matrices unitarias, puertas, entrelazamiento, interferencia, circuitos y ruido. Las veintiuna restantes profundizan: amplitudes complejas, vectores normalizados, la esfera de Bloch, la notación bra-ket, los operadores hermíticos, las bases de medición, las puertas controladas, el producto tensorial, los estados de Bell, los circuitos reversibles, las matrices densidad, los canales con ruido, la decoherencia, el teorema de no clonación, la simulación de circuitos pequeños y el error estadístico al repetir medidas.

Lo que vas a encontrar aquí es una guía de estudio. Explica con calma cada idea, la conecta con las demás y propone ejemplos con números comprobados. No sustituye a las clases, pero te permite entender de qué va el bloque antes de entrar en el detalle.

Una advertencia de honestidad, que repetiremos más de una vez. El temario de las treinta y una clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Por eso este documento describe lo que se estudiará, no clases ya escritas ni revisadas por una persona ajena al proyecto.

Otra advertencia, esta vez sobre el tema. La computación cuántica atrae mucho ruido comercial. Aquí separaremos siempre cuatro cosas: la **teoría** (lo que dicen las matemáticas), la **simulación** (lo que calcula un programa clásico), el **resultado experimental** (lo que midió un aparato real) y la **afirmación comercial** (lo que alguien quiere vender). Nada de esto predice sorteos. Un sorteo genuinamente aleatorio no se adivina, ni con una IA ni con un ordenador cuántico. Y cuando comparemos algo cuántico con algo clásico, la comparación honesta empieza por una línea base clásica bien hecha.

## Por qué está en ese lugar de la ruta

La justificación del bloque en el currículo es breve: la computación cuántica exige álgebra compleja, medición y circuitos antes de algoritmos. Cada palabra de esa frase tiene un motivo.

Primero, el álgebra. Un estado cuántico es un vector, una puerta es una matriz y un registro de varios qubits se construye con productos de matrices y de vectores. Por eso el bloque se apoya en [B04](../B04/README.md), que enseña álgebra lineal: vectores, matrices, productos, normas y autovalores. Si no te mueves con soltura entre un vector y una matriz, el resto resultará opaco. La novedad aquí es que los números serán complejos, así que la primera parte del bloque insiste en las amplitudes complejas.

Segundo, la medición. Lo que observamos de un sistema cuántico siempre es una variable aleatoria: un resultado entre varios posibles, con su probabilidad. Por eso el bloque se apoya en [B18](../B18/README.md), que trata las variables aleatorias. Entender qué es una distribución, qué es una esperanza y cómo se estima una frecuencia con un número finito de repeticiones es indispensable para leer los resultados de cualquier circuito.

Tercero, el cálculo. Simular un circuito pequeño en un ordenador corriente es la mejor forma de aprender, y cualquier simulación sufre de errores numéricos y de problemas de reproducibilidad. Por eso aparece [B108](../B108/README.md), sobre cálculo científico y reproducibilidad numérica. Allí se aprende a fijar semillas, a medir errores y a documentar un experimento para que otra persona lo repita.

El bloque va justo antes de [B87](../B87/README.md), que trata los algoritmos cuánticos, y después de [B85](../B85/README.md), que trata la ciencia autónoma supervisada. No es casual. Los algoritmos de B87 solo se entienden cuando ya se domina la interferencia, el entrelazamiento y el ruido. Pasar directamente a ellos sin estas bases equivale a leer una receta sin saber qué es hervir.

Hay también una razón de método. En este bloque se practica una disciplina que el programa valora mucho: no confundir lo que una teoría permite con lo que un aparato logra. Un circuito de veinte líneas puede escribirse en un minuto. Que funcione en un chip real, con ruido, es otra historia. Aprender esa diferencia temprano evita muchas decepciones y muchas exageraciones.

## Antes de empezar

Necesitas tres cosas, y ninguna es difícil. La primera es saber qué es un vector y qué es una matriz, y haber multiplicado una matriz por un vector alguna vez. La segunda es entender qué es una probabilidad y qué significa que dos probabilidades sumen uno. La tercera es una idea muy básica de qué es un número complejo: un número con parte real y parte imaginaria, que se escribe como a más b i, donde i es la unidad imaginaria y cumple que i al cuadrado vale menos uno. Si esto último te suena lejano, la clase de amplitudes complejas lo repasa desde cero.

No hace falta saber física. De hecho, el bloque evita las historias de gatos, ondas y partículas, porque suelen confundir más que ayudar. Aquí el qubit es un objeto matemático con reglas claras. Esas reglas se pueden aprender sin saber nada de átomos.

Sobre la notación, usaremos tres convenciones. Un estado se escribe con una barra y un paréntesis angular, como en |0⟩, que se lee «ket cero». Los dos estados básicos de un qubit son |0⟩ y |1⟩. Las probabilidades se escriben como números entre cero y uno, con coma decimal en el texto y con punto dentro del código de ejemplo, porque así lo exige el lenguaje. Cada símbolo nuevo se explica la primera vez que aparece, y el glosario del final reúne los términos con su equivalente en inglés, útil para leer fuentes en ese idioma.

Sobre el código: los ejemplos usan Python estándar, sin librerías externas, con números complejos nativos y con el módulo de números aleatorios. La razón es que así cualquiera puede ejecutarlos sin instalar nada y ver cada operación. Existen paquetes especializados para simular circuitos, pero para aprender conviene escribir a mano un vector de dos números y una matriz de dos filas. Verás que ocupa pocas líneas.

Sobre el ánimo: la computación cuántica tiene fama de imposible. No lo es. Lo que sí tiene es costumbres que chocan con la intuición cotidiana. Si algo te parece raro, no te alarmes. Es normal, y la forma de superarlo es la misma de siempre: calcular un caso pequeño a mano, comprobarlo con un programa y volver a leer la explicación.

## Mapa del bloque

Las treinta y una clases se agrupan en dos fases. La primera, el **núcleo conceptual**, tiene diez clases que presentan cada idea en su forma más simple. La segunda, **profundización y transferencia**, tiene veintiuna clases que dan el detalle formal, añaden las herramientas que faltan y llegan hasta el ruido y la simulación.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas significan «ayuda a entender a».

```mermaid
flowchart TD
  Q[Qubit y superposición] --> A[Amplitudes y vectores normalizados]
  A --> B[Esfera de Bloch y bra-ket]
  A --> M[Medición y regla de Born]
  M --> BM[Bases de medición y operadores hermíticos]
  A --> U[Matrices unitarias]
  U --> P[Puertas de un qubit]
  P --> I[Interferencia y fases relativas]
  P --> C[Puertas controladas]
  C --> T[Producto tensorial y registros]
  T --> E[Separables, entrelazados y Bell]
  P --> R[Circuitos reversibles]
  E --> D[Matrices densidad y estados mixtos]
  M --> D
  D --> N[Canales, ruido y decoherencia]
  E --> NC[No clonación]
  R --> S[Simulación de circuitos pequeños]
  N --> S
  M --> ES[Medición repetida y error estadístico]
  S --> ES
```

La primera figura es una ruta de cinco etapas. La primera es el estado, con el qubit, las amplitudes y la esfera de Bloch. La segunda es la medición. La tercera son las puertas, que transforman estados. La cuarta son los registros, donde aparecen el producto tensorial y el entrelazamiento. La quinta es lo real, con matrices densidad, ruido, no clonación, simulación y error. Cada columna responde a una pregunta: qué es, qué obtengo al medir, cómo lo transformo, qué pasa con varios qubits y qué cambia cuando el mundo no es ideal.

![Ruta de cinco etapas del bloque: estado, medición, puertas, registros y estados reales](../../assets/diagrams/B86/01-ruta-del-qubit-al-ruido.svg)

La segunda figura reúne en una sola imagen las dos ideas más visuales del bloque. A la izquierda, un corte de la esfera de Bloch. Los polos son los estados |0⟩ y |1⟩. El punto marcado como |+⟩ está en el ecuador y es una mezcla pareja, mientras que el punto a sesenta grados del polo norte tiene tres cuartos de probabilidad de dar cero. La altura del punto decide las probabilidades. A la derecha, un circuito de dos qubits: una puerta H y una puerta CNOT. Al medir al final, solo salen 00 y 11, cada uno con probabilidad un medio. Volveremos a ambas figuras en las secciones de conceptos y de ejemplos.

![Corte de la esfera de Bloch y circuito de Bell con sus probabilidades](../../assets/diagrams/B86/02-esfera-de-bloch-y-circuito-de-bell.svg)

Un detalle de la numeración heredada del programa: los identificadores de las diez primeras clases avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que los de la segunda fase avanzan de uno en uno (C21 a C41). No indica dificultad. Lo que manda es el orden de estudio, que es el de la tabla de clases.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B86-C01 — Qubit](B86-C01.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C03 — Superposición](B86-C03.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C05 — Medición](B86-C05.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C07 — Born](B86-C07.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C09 — Matrices unitarias](B86-C09.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C11 — Puertas](B86-C11.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C13 — Entrelazamiento](B86-C13.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C15 — Interferencia](B86-C15.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C17 — Circuitos](B86-C17.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C19 — Ruido](B86-C19.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C21 — Amplitudes complejas](B86-C21.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C22 — Vectores normalizados](B86-C22.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C23 — Esfera de Bloch](B86-C23.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C24 — Notación bra-ket](B86-C24.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C25 — Operadores hermíticos](B86-C25.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C26 — Regla de Born y medición](B86-C26.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C27 — Bases de medición](B86-C27.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C28 — Puertas de un qubit](B86-C28.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C29 — Puertas controladas](B86-C29.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C30 — Producto tensorial y registros](B86-C30.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C31 — Estados separables y entrelazados](B86-C31.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C32 — Estados de Bell](B86-C32.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C33 — Interferencia y fases relativas](B86-C33.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C34 — Circuitos reversibles](B86-C34.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C35 — Matrices densidad](B86-C35.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C36 — Estados mixtos](B86-C36.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C37 — Canales cuánticos y ruido](B86-C37.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C38 — Decoherencia](B86-C38.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C39 — No clonación](B86-C39.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C40 — Simulación de circuitos pequeños](B86-C40.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
| [B86-C41 — Medición repetida y error estadístico](B86-C41.md) | 📝 ficha (por desarrollar) | B04, B18, B108 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar: el temario está revisado, pero su redacción completa está pendiente y nada aquí debe leerse como una clase terminada.

### B86-C01 — Qubit

¿Qué es un qubit y en qué se parece y se diferencia de un bit? Un bit vale cero o uno. Un qubit es un sistema que, al medirlo, también da cero o uno, pero antes de medirlo se describe con dos números complejos llamados amplitudes. La idea central es que el qubit no es «un bit con suerte», sino un vector de dos componentes. Ejemplo breve: el estado con amplitudes 0,6 y 0,8 da cero con probabilidad 0,36 y uno con 0,64. Lo que más cuesta es soltar la imagen de «vale cero y uno a la vez», que confunde. Mejor pensar en un vector con reglas. Esta clase prepara a Superposición, a Amplitudes complejas y a la esfera de Bloch, y toda la parte restante del bloque la usa sin avisar.

### B86-C03 — Superposición

¿Qué significa que un estado sea una superposición? Significa que el estado es una combinación de los estados básicos, con una amplitud para cada uno. La idea central es que una superposición no es una mezcla de ignorancia: no es «está en cero o en uno, pero no sé cuál». Es un estado definido, con propiedades propias. Ejemplo breve: el estado más, que reparte la amplitud por igual, no es cero ni uno, pero se puede reconocer con otra medición. Cuesta aceptar que dos estados con las mismas probabilidades de salida pueden ser objetos distintos. La clave, que la clase desarrolla, está en las fases. Conecta con Interferencia, Amplitudes complejas y, más adelante, con Estados mixtos.

### B86-C05 — Medición

¿Qué pasa cuando miramos un qubit? Se obtiene un resultado, cero o uno, y el estado cambia: después de medir queda en el estado que corresponde al resultado obtenido. La idea central es que medir no es leer pasivamente una etiqueta; es una operación que destruye la superposición original. Ejemplo breve: si preparas el estado más y mides, sale cero o uno con la misma probabilidad, y al medir de nuevo obtienes siempre lo mismo que la primera vez. Lo difícil es aceptar que la información de las amplitudes no se puede leer de una sola medida. Hacen falta muchas repeticiones del experimento. Conecta con Born, con Bases de medición y con Medición repetida y error estadístico.

### B86-C07 — Born

¿Cómo se pasa de las amplitudes a las probabilidades? Con la regla de Born: la probabilidad de un resultado es el módulo de su amplitud elevado al cuadrado. El módulo de un número complejo a más b i es la raíz de a al cuadrado más b al cuadrado. Ejemplo breve: una amplitud de 0,6 da probabilidad 0,36, y una amplitud de 0,8i, con módulo 0,8, da 0,64. Cuesta recordar que la fase de la amplitud no cambia esa probabilidad, aunque sí cambia lo que ocurre después de aplicar una puerta. La regla exige, además, que las probabilidades sumen uno, lo que lleva a la normalización. Conecta con Vectores normalizados, Regla de Born y medición y con la teoría de probabilidad de B18.

### B86-C09 — Matrices unitarias

¿Qué transformaciones están permitidas sobre un estado cuántico? Las unitarias. Una matriz unitaria U es una matriz cuadrada cuya traspuesta conjugada, escrita U con una daga, cumple U daga por U igual a la identidad. La idea central es que conserva la longitud del vector, o sea, conserva que las probabilidades sumen uno, y además es reversible. Ejemplo breve: intercambiar cero y uno es unitario; poner a cero un qubit sin más no lo es. Lo que más cuesta es comprobar la propiedad con números complejos, porque hay que conjugar. Conecta con el álgebra de B04, con Puertas y con Circuitos reversibles.

### B86-C11 — Puertas

¿Qué es una puerta cuántica? Es una matriz unitaria con nombre, que actúa sobre uno o varios qubits, igual que una puerta lógica actúa sobre bits. La idea central es que un circuito es una secuencia de puertas, y que cada una se aplica multiplicando una matriz por el vector de estado. Ejemplo breve: la puerta X cambia cero por uno y uno por cero, como la negación clásica. Cuesta entender que, a diferencia de lo clásico, aquí no hay puertas que «borren» información: todas son reversibles. En esta primera presentación se nombran las puertas principales y se ve su efecto sobre los estados básicos. Conecta con Puertas de un qubit, Puertas controladas y con Circuitos.

### B86-C13 — Entrelazamiento

¿Qué pasa cuando dos qubits están correlacionados de una forma que no admite descripción por separado? Se dice que están entrelazados. La idea central es que el estado conjunto no se puede escribir como un estado del primero por un estado del segundo. Ejemplo breve: en el estado de Bell, al medir los dos qubits siempre coinciden, pero ninguno de los dos resultados estaba fijado de antemano. Lo que más cuesta es no caer en dos tópicos: que el entrelazamiento permite enviar mensajes más rápido que la luz, algo que no ocurre, y que se parece a un par de guantes separados, algo que tampoco es cierto. Conecta con Producto tensorial, Estados separables y entrelazados y Estados de Bell.

### B86-C15 — Interferencia

¿Por qué las amplitudes pueden cancelarse? Porque son números complejos que pueden tener signos y fases opuestos. La idea central es que, si hay dos caminos posibles para llegar a un mismo resultado, sus amplitudes se suman antes de elevar al cuadrado, y la suma puede dar menos que cada una por separado. Ejemplo breve: aplicar la puerta H dos veces seguidas devuelve exactamente el estado inicial, porque las rutas hacia uno se anulan entre sí. Esto no tiene análogo en la probabilidad ordinaria, donde sumar caminos siempre suma. Lo que cuesta es llevar la cuenta de los signos. Conecta con Superposición, con Interferencia y fases relativas y, en B87, con los algoritmos.

### B86-C17 — Circuitos

¿Cómo se describe un cálculo cuántico completo? Con un circuito: líneas horizontales, una por qubit, y puertas colocadas de izquierda a derecha, con mediciones al final. La idea central es que el circuito es una receta que se lee en orden, y que cada paso es una multiplicación de matrices. Ejemplo breve: H sobre el primer qubit y luego CNOT entre los dos prepara el estado de Bell. Lo que más cuesta es el orden: las matrices se escriben en sentido contrario al dibujo, porque la primera puerta es la que está más cerca del vector. Conecta con Producto tensorial, Circuitos reversibles y con Simulación de circuitos pequeños.

### B86-C19 — Ruido

¿Por qué los aparatos reales no se comportan como los circuitos ideales? Porque cada puerta, cada espera y cada medición introducen errores. La idea central es que el ruido acumula: pequeños errores por puerta se multiplican en circuitos largos. Ejemplo breve: si cada puerta conserva el estado con fiabilidad 0,99, tras cincuenta puertas queda una fiabilidad de 0,605, es decir, más o menos seis de cada diez veces todo va bien. Se trata de un modelo ilustrativo, no de una cifra de ningún dispositivo concreto. Cuesta pasar de la idea cualitativa a un modelo cuantitativo. Conecta con Matrices densidad, Canales cuánticos y ruido y Decoherencia.

### B86-C21 — Amplitudes complejas

¿Por qué hacen falta números complejos? Porque una amplitud necesita guardar dos datos: cuánto pesa y qué fase tiene. Un número complejo a más b i hace las dos cosas. La idea central es la forma polar: un módulo, que da la probabilidad, y un ángulo, que es la fase. Ejemplo breve: la amplitud i tiene módulo uno y ángulo de noventa grados; su cuadrado vale menos uno, de modo que multiplicar por i dos veces invierte el signo. Cuesta ver la fase como algo que no se mide directamente pero que influye en la interferencia. Conecta con Qubit, Interferencia, Esfera de Bloch y con el álgebra lineal de B04.

### B86-C22 — Vectores normalizados

¿Por qué los estados son vectores de longitud uno? Porque las probabilidades de todos los resultados deben sumar uno. La idea central es la norma: la raíz de la suma de los módulos al cuadrado. Un vector con norma distinta de uno no es un estado válido, pero se puede normalizar dividiendo entre su norma. Ejemplo breve: el vector con amplitudes 1 y 1 tiene norma raíz de dos; al dividir cada componente entre esa norma, se obtiene el estado más. Lo que cuesta es recordar que la normalización no cambia las razones entre componentes. Conecta con Born, Matrices unitarias, que conservan la norma, y con la comprobación numérica de las simulaciones.

### B86-C23 — Esfera de Bloch

¿Cómo se dibuja un qubit? Con un punto sobre una esfera. La idea central es que todo estado puro de un qubit corresponde a un punto de la superficie, con |0⟩ en el polo norte y |1⟩ en el polo sur. La altura del punto indica cuánto pesa cada resultado, y el ángulo alrededor del eje vertical es la fase relativa. Ejemplo breve: un estado a sesenta grados del polo norte da cero con probabilidad 0,75 y uno con 0,25. Cuesta recordar que ángulos opuestos en la esfera corresponden a estados ortogonales, no a ángulos opuestos en el vector. Conecta con Amplitudes complejas, Puertas de un qubit, que son giros de la esfera, y con Matrices densidad.

### B86-C24 — Notación bra-ket

¿Cómo se escribe de forma compacta todo lo anterior? Con la notación de Dirac. Un ket, escrito |ψ⟩, es un vector columna. Un bra, escrito ⟨ψ|, es su traspuesta conjugada, un vector fila. Su producto ⟨φ|ψ⟩ es un número, el producto interno, y |φ⟩⟨ψ| es una matriz. La idea central es que la notación hace obvias las operaciones. Ejemplo breve: ⟨0|1⟩ vale cero porque los estados básicos son ortogonales. Cuesta el cambio de hábito de lectura, de izquierda a derecha. Conecta con Vectores normalizados, Operadores hermíticos y Matrices densidad, donde un proyector se escribe como |ψ⟩⟨ψ|.

### B86-C25 — Operadores hermíticos

¿Qué matrices representan cantidades que se pueden medir? Las hermíticas, que son iguales a su traspuesta conjugada. La idea central es que tienen autovalores reales, y esos autovalores son los posibles resultados de la medición. Ejemplo breve: la matriz Z, con unos en la diagonal con signos opuestos, es hermítica y sus autovalores son uno y menos uno. Cuesta distinguir hermítica de unitaria: una describe lo que se mide, la otra lo que se hace al estado, y algunas matrices, como X, Y y Z, son ambas cosas. Conecta con Matrices unitarias, con Bases de medición y con Regla de Born y medición.

### B86-C26 — Regla de Born y medición

¿Cómo se formaliza la medición con operadores? Cada resultado posible se asocia a un proyector, una matriz que «recoge» la parte del estado que corresponde a ese resultado. La probabilidad es la longitud al cuadrado de esa parte y, tras medir, el estado se normaliza. Ejemplo breve: medir con el proyector sobre cero deja el estado |0⟩ con probabilidad igual al módulo cuadrado de su amplitud. Cuesta entender que el estado posterior depende del resultado obtenido. Esta clase vuelve sobre Born con más rigor y conecta con Notación bra-ket, Bases de medición y Medición repetida y error estadístico.

### B86-C27 — Bases de medición

¿Se puede medir de otra manera que no sea «cero o uno»? Sí. Una base de medición es un conjunto de estados ortogonales de longitud uno, y medir en esa base da como resultado uno de ellos. La idea central es que la misma información cambia de aspecto según la base. Ejemplo breve: el estado |0⟩ medido en la base formada por más y menos da cada resultado con probabilidad un medio, porque el solapamiento entre cero y más tiene módulo cuadrado un medio. Cuesta entender que ninguna base es «la verdadera». Conecta con Operadores hermíticos, Puertas de un qubit, que cambian de base, y con No clonación.

### B86-C28 — Puertas de un qubit

¿Qué puertas actúan sobre un solo qubit? Las más habituales son X, Y, Z, H, S y T. La idea central es que cada una es un giro de la esfera de Bloch: X, Y y Z son medias vueltas alrededor de un eje, y H intercambia los ejes Z y X. Ejemplo breve: H aplicada a |0⟩ da el estado más, y aplicada al más devuelve |0⟩. Cuesta recordar cuál puerta cambia qué, y conviene construirse una tabla propia. La clase usa matrices de dos por dos con números complejos. Conecta con Esfera de Bloch, Interferencia y fases relativas y con Circuitos.

### B86-C29 — Puertas controladas

¿Cómo hace una puerta que algo ocurra solo si otro qubit vale uno? Con una puerta controlada. La idea central es que hay un qubit de control y un qubit objetivo: si el control está en cero no pasa nada, y si está en uno se aplica una puerta al objetivo. Ejemplo breve: la CNOT aplicada a los estados 10 y 11 los intercambia, y deja intactos 00 y 01. Cuesta ver que, con el control en superposición, la puerta actúa «en las dos ramas a la vez» y fabrica entrelazamiento. Conecta con Puertas de un qubit, Producto tensorial y registros y Estados de Bell.

### B86-C30 — Producto tensorial y registros

¿Cómo se describen dos o más qubits? Con el producto tensorial, también llamado de Kronecker. La idea central es que un registro de n qubits tiene 2 elevado a n amplitudes: dos qubits, cuatro; diez, mil veinticuatro; treinta, más de mil millones. Ejemplo breve: el producto de |0⟩ por |1⟩ es el estado |01⟩, un vector de cuatro componentes con un uno en la segunda posición. Cuesta el orden de los qubits y la forma de las matrices grandes. Esa explosión de tamaño explica por qué simular circuitos grandes es difícil para un ordenador clásico. Conecta con Entrelazamiento, Puertas controladas y Simulación de circuitos pequeños.

### B86-C31 — Estados separables y entrelazados

¿Cómo se sabe si dos qubits están entrelazados? Si el estado conjunto se puede escribir como un producto de un estado del primero por uno del segundo, es separable. Si no, es entrelazado. La idea central es que el producto tensorial genera estados separables, pero la suma de dos productos puede dejar de serlo. Ejemplo breve: el estado con amplitud un medio en cada una de las cuatro combinaciones es separable, pues es el producto de más por más; el estado de Bell no lo es. Cuesta aplicar el criterio con números reales. Hay un truco con el determinante de la matriz de amplitudes. Conecta con Entrelazamiento, Estados de Bell y Matrices densidad.

### B86-C32 — Estados de Bell

¿Cuáles son los ejemplos más simples de entrelazamiento máximo? Los cuatro estados de Bell, que forman una base de dos qubits. La idea central es que son combinaciones de 00 y 11, o de 01 y 10, con amplitudes iguales en módulo. Ejemplo breve: el primero se prepara con H sobre el primer qubit y CNOT, y al medir da 00 o 11, cada uno con probabilidad 0,5. Cuesta ver que, medido en la base cero-uno, es indistinguible de una moneda doble con resultados siempre iguales; la diferencia aparece al medir en otras bases. Conecta con Entrelazamiento, Bases de medición y con No clonación.

### B86-C33 — Interferencia y fases relativas

¿Qué papel juega la fase entre amplitudes? La fase relativa decide si dos caminos se refuerzan o se anulan. La idea central es que la fase global, común a todo el estado, no tiene efecto observable, pero la fase relativa entre componentes sí lo tiene. Ejemplo breve: los estados más y menos tienen las mismas probabilidades al medir en la base cero-uno, pero una puerta H los convierte en |0⟩ y |1⟩, respectivamente. Cuesta distinguir ambos tipos de fase. Esta clase conecta con Puertas de un qubit, con Esfera de Bloch, donde la fase relativa es un ángulo, y con la preparación de los algoritmos.

### B86-C34 — Circuitos reversibles

¿Qué significa que un circuito sea reversible? Que se puede deshacer: dado el resultado, se recupera la entrada. La idea central es que toda puerta unitaria tiene inversa, igual a su traspuesta conjugada, y un circuito se invierte aplicando las inversas en orden contrario. Ejemplo breve: la CNOT es su propia inversa, y una puerta no reversible como la conjunción lógica clásica (AND) se puede volver reversible añadiendo un qubit auxiliar. Cuesta ver por qué la reversibilidad no contradice que la medición sea irreversible. Conecta con Matrices unitarias, Circuitos y con Simulación, donde comprobar «circuito seguido de su inverso» sirve de prueba.

### B86-C35 — Matrices densidad

¿Cómo se describe un sistema del que no conocemos del todo el estado? Con una matriz densidad. La idea central es que ρ, la letra griega ro, es una matriz que resume tanto estados puros como mezclas, y que sirve también para describir una parte de un sistema entrelazado. Ejemplo breve: el estado más tiene ρ con cuatro entradas iguales a 0,5, mientras que una mezcla pareja de cero y uno tiene ρ con 0,5 solo en la diagonal. Cuesta ver que ambas dan las mismas probabilidades en la base cero-uno y, aun así, son distintas. Conecta con Notación bra-ket, Estados mixtos y Canales cuánticos.

### B86-C36 — Estados mixtos

¿Qué diferencia hay entre un estado puro y uno mixto? El puro tiene toda la información posible. El mixto refleja incertidumbre clásica: no sabemos cuál de varios estados puros se preparó. La idea central es la pureza, que se mide con la traza de ρ al cuadrado: vale uno si el estado es puro y baja hasta un medio en la mezcla pareja de un qubit. Ejemplo breve: una mezcla pareja de cero y uno tiene pureza 0,5. Cuesta aceptar que la misma matriz puede venir de preparaciones distintas. Conecta con Matrices densidad, Entrelazamiento, pues una mitad de un estado de Bell es mixta, y Decoherencia.

### B86-C37 — Canales cuánticos y ruido

¿Cómo se modela el ruido de forma matemática? Con canales cuánticos: transformaciones de matrices densidad que representan lo que le pasa a un qubit al interactuar con su entorno. La idea central es que un canal mezcla el estado con errores con ciertas probabilidades. Ejemplo breve: el canal de desfase con probabilidad 0,1 reduce a 0,4 los valores fuera de la diagonal del estado más y deja las probabilidades de cero y uno intactas; el canal despolarizante con probabilidad 0,2 sobre |0⟩ deja probabilidades 0,9 y 0,1. Cuesta elegir el canal adecuado. Conecta con Ruido, Decoherencia y Matrices densidad.

### B86-C38 — Decoherencia

¿Por qué los efectos cuánticos desaparecen en el mundo cotidiano? Por decoherencia: la interacción con el entorno hace que la información de las fases se pierda, y el estado se parece cada vez más a una mezcla clásica. La idea central es que no hace falta que nadie «mire» para que ocurra. Ejemplo breve: en el desfase, los términos fuera de la diagonal se encogen en cada paso, y la interferencia se apaga. Cuesta no confundirla con la medición, aunque se parecen. Se estudia con modelos sencillos, sin afirmar cifras de ningún dispositivo real. Conecta con Ruido, Canales cuánticos y ruido y Estados mixtos.

### B86-C39 — No clonación

¿Se puede copiar un estado cuántico desconocido? No. El teorema de no clonación dice que ninguna operación unitaria copia todos los estados posibles. La idea central es una prueba corta: si una máquina copiara cero y más, entraría en contradicción con la linealidad. Ejemplo breve: copiar |0⟩ y |1⟩ es posible, por ser estados conocidos y ortogonales, como hace la CNOT; copiar el más no. Cuesta distinguir clonar de medir y reproducir. Es una limitación esencial, no técnica. Conecta con Medición, Unitarias y Estados de Bell, y es la base de resultados de criptografía cuántica que se tratarán en otros bloques.

### B86-C40 — Simulación de circuitos pequeños

¿Cómo se comprueba todo lo anterior sin un ordenador cuántico? Simulando el circuito en un ordenador corriente. La idea central es guardar el vector de estado completo, aplicar cada puerta como una multiplicación y calcular las probabilidades al final. Ejemplo breve: con dos qubits, el vector tiene cuatro componentes y el circuito de Bell se simula en tres líneas. Cuesta ver el límite: cada qubit añadido duplica la memoria, así que treinta qubits con números complejos de dieciséis bytes ocupan unos dieciséis gigabytes. Es también la mejor práctica de reproducibilidad: fijar semillas y comparar con resultados exactos. Conecta con B108, Producto tensorial y Medición repetida.

### B86-C41 — Medición repetida y error estadístico

¿Cuántas veces hay que repetir un circuito para fiarse de las frecuencias? Depende de la precisión que se busque. La idea central es que cada repetición, llamada tiro o disparo, es un ensayo de Bernoulli, y la frecuencia observada tiene un error típico de la raíz de p por uno menos p, dividida entre la raíz del número de tiros. Ejemplo breve: con probabilidad 0,25 y mil tiros, el error típico es 0,0137; para bajarlo a 0,005 harían falta 7.500. Cuesta aceptar que mejorar la precisión cuesta mucho: para reducir el error a la mitad hace falta cuadruplicar los tiros. Conecta con B18, con Medición y con las comparaciones honestas frente a una línea base clásica.

## Conceptos clave paso a paso

### Un estado es un vector, no una probabilidad

Empecemos por lo más importante. En el mundo clásico, si una moneda cae cara con probabilidad 0,7 y cruz con 0,3, el estado de nuestra ignorancia es la lista (0,7; 0,3). Esa lista suma uno y ya está. En el mundo cuántico, el estado de un qubit es otra lista de dos números, pero esos números son las **amplitudes**, y son complejos. Se escriben a y b, y el estado completo es a por |0⟩ más b por |1⟩.

¿Qué obtenemos al medir? Cero con probabilidad igual al módulo de a al cuadrado, y uno con probabilidad igual al módulo de b al cuadrado. El módulo de un número complejo es su «tamaño»: la raíz de la suma de los cuadrados de su parte real y su parte imaginaria. Para que las dos probabilidades sumen uno, hace falta que el módulo de a al cuadrado más el módulo de b al cuadrado valga uno. A eso se le llama que el vector esté normalizado.

La analogía con la moneda ayuda hasta cierto punto. Se parece en que hay dos resultados y probabilidades. Falla en que las amplitudes pueden tener signo y fase, y por eso pueden cancelarse. Una moneda no puede cancelarse a sí misma.

### La fase: lo que no se ve y sí importa

Una amplitud compleja tiene dos datos: su tamaño y su ángulo. El tamaño decide la probabilidad. El ángulo se llama **fase**. Dos amplitudes con el mismo tamaño y fases distintas dan la misma probabilidad al medir, pero no se comportan igual después de pasar por puertas.

Hay una distinción que conviene fijar con calma. La **fase global** es el ángulo que multiplica a todo el estado. Multiplicar el vector entero por un número de módulo uno no cambia nada observable, porque todas las probabilidades siguen igual y todas las puertas actúan igual. La **fase relativa** es la diferencia de ángulo entre las dos componentes. Esa sí cambia lo que ocurre al aplicar una puerta H después. Por eso los estados más y menos, que solo se distinguen por un signo relativo, dan resultados idénticos al medir directamente y resultados opuestos tras una H.

### Medir cambia el estado

La regla de Born da las probabilidades. Lo que viene después es igual de importante: tras medir y obtener un resultado, el estado queda en el que corresponde a ese resultado. Si salió cero, el qubit pasa a ser |0⟩. Si volvemos a medir de inmediato, saldrá cero otra vez con certeza.

Esto explica por qué una sola medición no basta para conocer las amplitudes. Solo vemos un resultado y el estado original se perdió. Para estimar las probabilidades hay que preparar el mismo estado muchas veces y medir cada vez. Cada preparación y medición se llama un **tiro**. La frecuencia observada se parece a la probabilidad, con un error estadístico que se calcula como en cualquier otro experimento de ensayos independientes.

### Puertas: giros reversibles

Una puerta de un qubit es una matriz de dos por dos que conserva la norma. Eso se llama ser **unitaria**. La imagen más útil es la esfera de Bloch: cada estado puro es un punto de una esfera, y una puerta unitaria de un qubit es un giro de esa esfera. Los giros no pierden información, así que siempre se pueden deshacer.

La puerta X intercambia |0⟩ y |1⟩. La puerta Z cambia el signo de la amplitud de |1⟩ y deja la de |0⟩. La puerta H, de Hadamard, convierte |0⟩ en el estado más y |1⟩ en el estado menos. Con solo H y puertas de fase se puede llegar, de manera aproximada, a cualquier punto de la esfera. Esa observación no se demuestra aquí; basta con saber que la familia de giros es muy rica.

### Varios qubits: el tamaño explota

Un qubit tiene dos amplitudes. Dos qubits tienen cuatro, una por cada combinación 00, 01, 10 y 11. Tres tienen ocho. En general, n qubits tienen 2 elevado a n amplitudes. Se combinan con el **producto tensorial**, que coloca todas las combinaciones de componentes.

Este crecimiento exponencial tiene dos caras. Por un lado, es la fuente del poder potencial de los ordenadores cuánticos, porque el estado «contiene» muchísima información. Por otro, es la razón por la que simular muchos qubits en un ordenador corriente es costoso. Pero cuidado con una conclusión apresurada: que el estado tenga muchas amplitudes no significa que podamos leerlas todas. Al medir, solo obtenemos una cadena de n bits. Aprovechar esa riqueza es justamente el trabajo de los algoritmos del bloque B87.

### Entrelazamiento: lo que no se puede dividir

Algunos estados de dos qubits se pueden escribir como un estado del primero por un estado del segundo. Se llaman **separables**. Otros no. Se llaman **entrelazados**. En un estado entrelazado, las partes no tienen cada una su propio estado puro; solo el conjunto lo tiene.

La prueba más sencilla para dos qubits es esta. Escribe las cuatro amplitudes en una tabla de dos por dos y calcula el determinante, es decir, la diagonal principal multiplicada menos la secundaria. Si vale cero, el estado es separable. Si no, está entrelazado. En el estado de Bell, las amplitudes son 0,7071 en 00 y 11, y cero en 01 y 10. El determinante es 0,7071 por 0,7071, o sea 0,5, distinto de cero. Está entrelazado.

### Estados puros y estados mixtos

Hasta aquí hemos hablado de estados puros, descritos por un vector. Pero en la realidad a veces no sabemos qué estado se preparó, o solo vemos una parte de un sistema mayor. Entonces se usa la **matriz densidad**, una matriz ρ que resume lo que sabemos. Un estado puro tiene pureza uno. Un estado mixto tiene pureza menor.

Un hecho que sorprende al principio: si tienes dos qubits en un estado de Bell y descartas uno, el otro queda en el estado de máxima mezcla, con pureza un medio. Toda la información está en las correlaciones, no en las partes. Esa es otra forma de ver qué significa estar entrelazado.

### Ruido, canales y decoherencia

Un **canal cuántico** es la descripción matemática de lo que le pasa a un estado cuando interactúa con su entorno. Los más sencillos son tres. El **canal de desfase** reduce los términos fuera de la diagonal de ρ: destruye la fase relativa sin tocar las probabilidades de cero y uno. El **canal despolarizante** mezcla el estado con la máxima mezcla. El **canal de amortiguamiento** empuja el estado hacia |0⟩.

La **decoherencia** es el nombre del efecto conjunto: el entorno «se lleva» la información de fase y la interferencia desaparece. No requiere que nadie observe. Basta con que el qubit no esté perfectamente aislado. En esta guía hablamos de modelos y de órdenes de magnitud ilustrativos; las cifras de cualquier dispositivo real deben consultarse en la documentación del fabricante o en artículos revisados, y aquí figuran como consulta en línea no verificada.

### Teoría, simulación, experimento y publicidad

Una buena costumbre del bloque es etiquetar cada afirmación. Una **teoría** dice qué predicen las matemáticas, por ejemplo que tras H y CNOT solo salen 00 y 11. Una **simulación** calcula esa predicción en un ordenador clásico y puede incluir ruido modelado. Un **experimento** mide en un aparato real y siempre tiene errores. Una **afirmación comercial** resume todo eso en una frase de marketing, a menudo sin línea base.

Esa línea base importa. Si alguien afirma que un procedimiento cuántico es «mejor», la pregunta inmediata es: ¿mejor que qué método clásico, bien implementado, con el mismo tiempo y los mismos recursos? Sin esa comparación, la afirmación no se puede evaluar. Y si se refiere a predecir sorteos, la respuesta es corta: un sorteo genuinamente aleatorio no se puede predecir, ni con IA ni con computación cuántica. Lo máximo que se puede hacer es describir su distribución.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron ejecutando código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: normalizar, medir y comprobar

Tomemos el estado con amplitudes 3/5 para |0⟩ y 4i/5 para |1⟩, es decir, 0,6 y 0,8 multiplicado por i. Primero comprobamos la normalización: el módulo de 0,6 al cuadrado es 0,36, y el de 0,8i al cuadrado es 0,64. La suma es 1, así que es un estado válido.

Al medir, sale cero con probabilidad 0,36 y uno con 0,64. La fase i no influye en esas cifras. Ahora aplicamos la puerta H. La primera componente nueva es (0,6 más 0,8i) dividido entre raíz de dos, que vale 0,4243 más 0,5657i, y la segunda es (0,6 menos 0,8i) dividido entre raíz de dos, que vale 0,4243 menos 0,5657i. El módulo al cuadrado de cada una es 0,18 más 0,32, o sea 0,5. Resultado: tras la H, las probabilidades son 0,5 y 0,5. La moraleja es que la fase, invisible antes, cambió el reparto de probabilidades después de la puerta. Sin la i, habríamos obtenido 0,98 y 0,02.

```python
import math
s = 1 / math.sqrt(2)
psi = [3/5, 4j/5]
print(sum(abs(x)**2 for x in psi), [abs(x)**2 for x in psi])
h = [[s, s], [s, -s]]
out = [sum(h[i][j] * psi[j] for j in range(2)) for i in range(2)]
print(out, [round(abs(x)**2, 6) for x in out])
```

### Ejemplo 2: interferencia con dos puertas H

Partimos de |0⟩. Una puerta H da el estado más, con amplitudes 0,7071 y 0,7071. Una segunda H toma cada una de esas amplitudes y reparte otra vez. La amplitud de |0⟩ recibe 0,7071 por 0,7071 desde la primera componente, que vale 0,5, y otros 0,5 desde la segunda, y suma 1. La amplitud de |1⟩ recibe 0,5 de la primera y menos 0,5 de la segunda, y suma 0. Los dos caminos hacia |1⟩ se cancelan.

Si en lugar de eso ponemos una puerta Z entre las dos H, el signo cambia en el camino de |1⟩ y es ahora el camino de |0⟩ el que se anula: el resultado final es |1⟩. En matrices, H por Z por H es igual a X, la puerta que intercambia cero y uno. Es un ejemplo mínimo de cómo una fase decide el resultado. Con probabilidades clásicas, repartir dos veces al azar jamás devolvería con certeza el punto de partida.

```python
import math
s = 1 / math.sqrt(2)
H = [[s, s], [s, -s]]; Z = [[1, 0], [0, -1]]
def mm(a, b): return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
print([[round(x, 10) for x in r] for r in mm(H, H)])
print([[round(x, 10) for x in r] for r in mm(mm(H, Z), H)])
```

### Ejemplo 3: el estado de Bell

Preparamos dos qubits en |00⟩, un vector de cuatro componentes con un uno al principio. Aplicamos H al primer qubit: queda 0,7071 en 00 y 0,7071 en 10. Ahora aplicamos CNOT con el primer qubit de control. Esa puerta intercambia las amplitudes de 10 y 11, y deja 00 y 01. Como 11 valía cero, el resultado es 0,7071 en 00 y 0,7071 en 11. Las probabilidades son 0,5 para 00, 0,5 para 11 y cero para 01 y 10.

La interpretación es la siguiente. Cada qubit, mirado solo, da cero o uno con probabilidad un medio, igual que una moneda justa. Pero los dos resultados coinciden siempre. Eso se llama correlación perfecta. Lo que distingue al estado de Bell de un par de monedas pegadas con el mismo resultado es lo que ocurre al medir en otras bases, que se estudia en las clases de bases de medición y estados de Bell. Con el solo dato de las medidas en cero y uno no se puede distinguir.

```python
import math
s = 1 / math.sqrt(2)
st = [s, 0, s, 0]          # H en el primer qubit sobre |00>
st = [st[0], st[1], st[3], st[2]]   # CNOT: intercambia 10 y 11
print(st, [round(abs(x)**2, 6) for x in st])
```

### Ejemplo 4: un punto de la esfera de Bloch

Tomemos el estado con amplitudes cos(30°) y sen(30°), es decir, 0,8660 y 0,5. Corresponde a un punto situado a sesenta grados del polo norte, el que dibuja la segunda figura. La probabilidad de cero es 0,8660 al cuadrado, que vale 0,75, y la de uno es 0,5 al cuadrado, que vale 0,25.

La altura del punto, es decir, la diferencia de esas dos probabilidades, vale 0,5 y coincide con el coseno de sesenta grados. La coordenada horizontal, doble producto de las dos amplitudes, vale 0,8660 y coincide con el seno de sesenta grados. Por eso la longitud del vector desde el centro vale uno: el punto está en la superficie. Moraleja: el ángulo de la esfera es el doble del ángulo que aparece en las amplitudes, y esa «mitad» sorprende al principio.

```python
import math
th = math.pi / 3
v = [math.cos(th/2), math.sin(th/2)]
print([round(x**2, 4) for x in v], round(2*v[0]*v[1], 4), round(v[0]**2 - v[1]**2, 4))
```

### Ejemplo 5: puro, mixto y ruido

Un qubit en el estado más tiene matriz densidad con las cuatro entradas iguales a 0,5. Su pureza, la traza de ρ al cuadrado, vale 1. Una mezcla pareja de |0⟩ y |1⟩ tiene 0,5 en la diagonal y cero fuera, y pureza 0,5. Ambas dan las mismas probabilidades al medir en cero y uno, pero la primera produce interferencia y la segunda no.

Apliquemos un desfase con probabilidad 0,1 al estado más. Las entradas fuera de la diagonal se multiplican por uno menos dos veces 0,1, o sea por 0,8, y pasan de 0,5 a 0,4. La probabilidad de medir más al final pasa a ser (1 más 2 por 0,4) dividido entre 2, es decir, 0,9. Con un despolarizante de probabilidad 0,2 sobre |0⟩, las probabilidades quedan en 0,9 y 0,1 y la pureza baja a 0,9 al cuadrado más 0,1 al cuadrado, que es 0,82. En ambos casos el ruido hace desaparecer la ventaja de la superposición.

```python
p = 0.1
fuera = 0.5 * (1 - 2*p); print(fuera, (1 + 2*fuera) / 2)
q = 0.2
a = (1 - q) + q/2; b = q/2; print(a, b, a*a + b*b)
```

### Ejemplo 6: cuántos tiros necesito

Supón que un circuito da el resultado uno con probabilidad 0,25. Con n tiros, el error típico de la frecuencia es la raíz de 0,25 por 0,75 dividida entre la raíz de n. Con 100 tiros vale 0,0433, con 1.000 vale 0,0137 y con 10.000 vale 0,0043. Para llegar a 0,005 hacen falta 0,1875 dividido entre 0,005 al cuadrado, es decir, 7.500 tiros.

Con una simulación de semilla fija (semilla 7) salieron 28, 279 y 2.471 unos en 100, 1.000 y 10.000 tiros, o sea frecuencias 0,28, 0,279 y 0,2471. Cada una queda cerca de 0,25 y dentro de un par de errores típicos. Otra semilla daría otros números; lo que se repite es el tamaño del error. Además, tras 50 puertas con fiabilidad 0,99 cada una queda 0,605 de probabilidad de que todo vaya bien, y con fiabilidad 0,999 queda 0,951: pequeñas mejoras por puerta pesan mucho.

```python
import math, random
random.seed(7)
for n in (100, 1000, 10000):
    c = sum(random.random() < 0.25 for _ in range(n))
    print(n, c, c/n, round(math.sqrt(0.25*0.75/n), 4))
print(0.25*0.75/0.005**2, round(0.99**50, 3), round(0.999**50, 3))
```

## Errores frecuentes y malentendidos

El primer malentendido es creer que un qubit «vale cero y uno a la vez» y que por eso guarda mucha información. Un qubit guarda dos números complejos, pero al medirlo solo entrega un bit. Lo valioso de la superposición está en cómo se combinan las amplitudes, no en leerlas todas.

El segundo es confundir una superposición con una mezcla. El estado más no es «cero o uno, no sé cuál». Es un estado definido que, tras una puerta H, da |0⟩ con certeza. Una mezcla pareja no hace eso. La diferencia se ve en la matriz densidad, y por eso se estudia en esa clase.

El tercero es olvidar la normalización. Un vector como (1, 1) no es un estado hasta dividir entre raíz de dos. Si olvidas ese paso, las probabilidades sumarán dos. Una buena costumbre es comprobar la norma al final de cada cálculo.

El cuarto es pensar que la fase no importa. La fase global no importa. La relativa sí. Quien descarta toda fase no podrá explicar la interferencia.

El quinto es leer los circuitos al revés. En el dibujo, la primera puerta está a la izquierda. En la fórmula, está a la derecha, pegada al vector. El orden de multiplicación de matrices es el inverso del orden del dibujo.

El sexto es creer que el entrelazamiento envía mensajes. Medir un qubit de un par entrelazado no permite al otro lado leer ningún mensaje, porque sus probabilidades locales no cambian. Solo al comparar los resultados por un canal ordinario aparece la correlación.

El séptimo es creer que más qubits significa siempre más potencia. Sin corrección de errores, el ruido crece con el tamaño del circuito. Un procesador de muchos qubits ruidosos puede ser menos útil que uno pequeño y fiable. Cualquier comparación seria incluye una línea base clásica.

El octavo es confundir simulación con experimento. Un resultado calculado en un ordenador corriente demuestra lo que dice la teoría para ese modelo, no lo que hace un aparato real. Y un resultado de un aparato real, con ruido, no es la predicción ideal.

El noveno es esperar que la IA o la computación cuántica adivinen números de sorteo. Un sorteo bien hecho es impredecible; solo se conoce su distribución. Ningún método, cuántico o no, convierte esa impredecibilidad en ventaja.

El décimo es dar por buena una frecuencia sin su error. Si dos experimentos dan 0,28 y 0,25 con cien tiros cada uno, la diferencia es menor que el error típico y no significa nada. Toda frecuencia debe ir acompañada del número de tiros.

## Glosario bilingüe

- **Qubit / qubit**: sistema cuántico de dos estados básicos, descrito por dos amplitudes complejas.
- **Amplitud / amplitude**: número complejo asociado a un resultado; su módulo al cuadrado es una probabilidad.
- **Superposición / superposition**: estado que combina varios estados básicos con amplitudes.
- **Fase / phase**: ángulo de una amplitud compleja; la relativa afecta a la interferencia.
- **Normalización / normalization**: condición de que las probabilidades sumen uno.
- **Regla de Born / Born rule**: la probabilidad de un resultado es el módulo cuadrado de su amplitud.
- **Medición / measurement**: operación que da un resultado y actualiza el estado.
- **Matriz unitaria / unitary matrix**: matriz que conserva la norma y es reversible.
- **Matriz hermítica / Hermitian matrix**: matriz igual a su traspuesta conjugada; sus autovalores son reales.
- **Puerta cuántica / quantum gate**: matriz unitaria con nombre que actúa sobre uno o más qubits.
- **Puerta de Hadamard / Hadamard gate**: puerta H, que crea superposiciones parejas.
- **Puerta controlada / controlled gate**: puerta que actúa sobre un qubit solo si otro vale uno.
- **Producto tensorial / tensor product**: operación que combina los estados de varios qubits.
- **Estado separable / separable state**: estado de varios qubits que es producto de estados individuales.
- **Entrelazamiento / entanglement**: correlación que impide describir las partes por separado.
- **Estado de Bell / Bell state**: estado entrelazado máximo de dos qubits.
- **Esfera de Bloch / Bloch sphere**: representación geométrica de un estado puro de un qubit.
- **Notación bra-ket / bra-ket notation**: notación de Dirac para vectores y productos internos.
- **Matriz densidad / density matrix**: matriz que describe estados puros y mixtos.
- **Estado mixto / mixed state**: estado con incertidumbre clásica sobre cuál estado puro se preparó.
- **Pureza / purity**: traza de ρ al cuadrado; vale uno en estados puros.
- **Canal cuántico / quantum channel**: transformación de matrices densidad que modela ruido.
- **Decoherencia / decoherence**: pérdida de coherencia de fase por interacción con el entorno.
- **No clonación / no-cloning**: imposibilidad de copiar un estado cuántico desconocido.
- **Tiro / shot**: una repetición completa de preparación y medición.
- **Línea base clásica / classical baseline**: método clásico con el que se compara un resultado cuántico.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás escribir el estado de un qubit como un vector con amplitudes complejas, comprobar que está normalizado y calcular las probabilidades de medición con la regla de Born. Podrás distinguir fase global de fase relativa y explicar por qué la segunda importa.

Podrás aplicar a mano las puertas X, Y, Z, H, S y CNOT, leer un circuito pequeño de izquierda a derecha, y escribir su efecto como un producto de matrices. Podrás representar un estado puro de un qubit en la esfera de Bloch y relacionar su altura con las probabilidades.

Podrás construir registros con el producto tensorial, decidir si un estado de dos qubits es separable o entrelazado y preparar los estados de Bell. Podrás explicar con tus palabras por qué el entrelazamiento no envía mensajes y por qué no se puede clonar un estado desconocido.

Podrás describir un estado con una matriz densidad, calcular su pureza y aplicar un canal sencillo de desfase o despolarizante. Y podrás simular un circuito pequeño con Python estándar, fijar una semilla, calcular el error estadístico de las frecuencias y decidir cuántos tiros hacen falta.

Por encima de todo, podrás etiquetar una afirmación como teoría, simulación, experimento o publicidad, y pedir la línea base clásica antes de creer en una ventaja.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con el qubit, un vector de dos amplitudes. Las amplitudes son complejas, y de ahí surge la necesidad de normalizar. Para ver el vector se dibuja la esfera de Bloch y se adopta la notación bra-ket.

Con el estado en la mano, aparece la pregunta de qué obtenemos al medir. La regla de Born responde con probabilidades. Los operadores hermíticos y las bases de medición generalizan la respuesta: se puede medir en bases distintas y cada elección da información distinta.

Después viene la dinámica. Las matrices unitarias son las únicas transformaciones permitidas, y sus ejemplos con nombre son las puertas. Las puertas de un qubit son giros de la esfera. Dos puertas H separadas por una fase producen interferencia, y ese fenómeno pasa a ser la herramienta principal.

Con una puerta controlada se pasa de uno a dos qubits. El producto tensorial describe el registro y enseña por qué el tamaño crece como una potencia de dos. Las puertas controladas fabrican entrelazamiento, y los estados de Bell lo muestran en su forma pura. Los circuitos reversibles sistematizan lo aprendido: todo circuito unitario se puede deshacer.

Luego se rompe el idealismo. Las matrices densidad permiten describir estados que no conocemos del todo, y una mitad de un sistema entrelazado es un estado mixto. Los canales modelan el ruido, la decoherencia explica por qué el mundo cotidiano parece clásico y la no clonación marca un límite de fondo.

Por último, la simulación de circuitos pequeños junta todo y exige las prácticas de reproducibilidad de B108. La medición repetida y el error estadístico cierran el círculo, porque nos devuelven a la teoría de la probabilidad de B18 y recuerdan que, al final, lo que se observa son frecuencias con error.

Si miras el diagrama del mapa, verás que casi todas las clases de profundización tienen una raíz en el núcleo conceptual. Es deliberado: cada idea vuelve dos veces, primero para entenderla y después para usarla con rigor.

## Debates abiertos y límites

Este bloque enseña matemáticas estándar y establecidas, pero rodea a un campo donde hay discusiones vivas. Conviene conocerlas para no tomar por hecho lo que es opinión.

El primero es la **interpretación** de la medición. Las matemáticas del bloque son las mismas para quienes defienden distintas interpretaciones. Qué significa realmente el «colapso» sigue siendo objeto de debate filosófico y físico. En esta guía no se toma partido: se usan las reglas, que concuerdan con los experimentos.

El segundo es la **ventaja cuántica**. Hay problemas para los que se conocen algoritmos cuánticos teóricamente mejores que los clásicos conocidos, pero que un procesador real con ruido supere en la práctica a la mejor solución clásica es una afirmación que hay que examinar caso por caso. A veces aparecen después algoritmos clásicos mejores que reducen o eliminan la ventaja anunciada. La actitud correcta es pedir los detalles del experimento, de la línea base y del coste.

El tercero es el **ruido y la corrección de errores**. Existe una teoría de corrección de errores cuánticos, pero implementarla a gran escala exige muchos qubits físicos por cada qubit lógico. Cuántos y para cuándo es una cuestión abierta, y cualquier cifra concreta debe verificarse en fuentes recientes. En este bloque solo se modelan canales sencillos.

El cuarto es el **uso comercial del lenguaje**. Expresiones como «prueba todas las posibilidades a la vez» son metáforas engañosas. Confunden la existencia de amplitudes con la posibilidad de leerlas. Una buena práctica es traducir cada eslogan a una afirmación comprobable.

Los límites del bloque también conviene decirlos. No trata algoritmos, que son de B87. No hace física de dispositivos concretos. No da cifras de rendimiento de ningún aparato. No usa datos reales, ni credenciales, ni conexiones a servicios en la nube: todo es cálculo local con datos sintéticos. Y recuerda, una vez más, que la computación cuántica no predice sorteos genuinamente aleatorios.

## Cómo estudiar el bloque

Una buena forma de seguir el bloque tiene cuatro pasos para cada clase. Primero, lee la descripción de esta guía y escribe en una línea qué pregunta responde. Segundo, trabaja el ejemplo a mano con lápiz y papel, con números pequeños. Tercero, repítelo en Python con las funciones mínimas del ejemplo y compara. Cuarto, escribe un error típico que tú mismo hayas cometido.

Conviene seguir el orden de las fases. Empieza por el núcleo conceptual aunque ya conozcas parte del tema, porque el vocabulario es la base de todo lo demás. Antes de pasar a la profundización, comprueba que puedes normalizar un vector, calcular probabilidades y aplicar H a mano.

Para el cálculo con números complejos, ten a mano una tabla: el conjugado de a más b i es a menos b i; el módulo al cuadrado es a al cuadrado más b al cuadrado; multiplicar por i gira noventa grados. Con eso se hace casi todo.

Haz una pequeña colección de estados que te sepas de memoria: |0⟩, |1⟩, más, menos y el estado de Bell. Para cada uno, anota amplitudes, probabilidades y punto de la esfera. Será tu banco de pruebas para cualquier puerta nueva.

Guarda un cuaderno de simulaciones con la semilla, el número de tiros y el resultado. Es la costumbre de reproducibilidad de B108 aplicada a este tema. Si una frecuencia no te cuadra, primero comprueba la norma del estado, después el orden de las puertas y por último el error estadístico.

Para repasar, usa la [autoevaluación del bloque](AUTOEVALUACION.md). Responde antes de mirar las soluciones y, si fallas, vuelve a la sección de conceptos correspondiente. Dos semanas después, repite las preguntas que fallaste. El aprendizaje espaciado funciona mejor que releer.

Por último, no tengas prisa. El bloque tiene treinta y una clases porque cada idea merece su espacio. Dos o tres clases por semana, con ejercicios, son más eficaces que un maratón.

## Para dar el bloque por cerrado

Puedes considerar cerrado el bloque cuando cumplas todo esto.

- Normalizas un vector de dos o cuatro componentes complejos y calculas las probabilidades de medición sin ayuda.
- Distingues fase global de relativa con un ejemplo propio, y explicas por qué más y menos se separan tras una puerta H.
- Aplicas a mano X, Z, H y CNOT sobre estados básicos y sobre más, y verificas con un programa corto.
- Representas un estado puro en la esfera de Bloch y relacionas su altura con las probabilidades de cero y uno.
- Decides si un estado de dos qubits es separable con el determinante y construyes los cuatro estados de Bell.
- Explicas qué es una matriz densidad, calculas la pureza de un estado y aplicas un desfase o un canal despolarizante.
- Simulas un circuito de dos o tres qubits con Python estándar, fijando la semilla, y calculas el error estadístico de las frecuencias.
- Clasificas cinco afirmaciones de prensa o de publicidad como teoría, simulación, experimento o eslogan, y pides la línea base clásica en cada caso.
- Contestas bien al menos ocho de las diez preguntas de la autoevaluación, con la explicación.

Aviso de estado: el temario está revisado, pero las clases del bloque son fichas por desarrollar y ninguna cuenta aún con revisión humana independiente. «Cerrado» significa que cumples el criterio de esta guía, no que el bloque esté certificado.

## Referencias

- Nielsen, M. A. y Chuang, I. L., *Quantum Computation and Quantum Information*: texto de referencia sobre qubits, puertas, medición, entrelazamiento, matrices densidad y canales. Consulta en línea no verificada de la edición concreta.
- Mermin, N. D., *Quantum Computer Science: An Introduction*: introducción breve y clara orientada a quien viene de las matemáticas y la informática. Consulta en línea no verificada de la edición concreta.
- Wootters, W. K. y Zurek, W. H., «A single quantum cannot be cloned», *Nature*, 1982: artículo sobre el teorema de no clonación. Consulta en línea no verificada.
- IBM Quantum Learning, catálogo de cursos: material introductorio sobre información cuántica, circuitos y ruido (referencia R32 del programa; localizada, con lectura integral y asignación de evidencia por clase pendientes). Consulta en línea no verificada.
- Documentación oficial de Python sobre números complejos y el módulo de números aleatorios: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B85 Ciencia autónoma supervisada](../B85/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B87 Algoritmos cuánticos →](../B87/README.md)**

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
