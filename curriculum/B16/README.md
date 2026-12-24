<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 16 — Probabilidad clásica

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

**[← B15 Pruebas combinatorias](../B15/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B17 Probabilidad condicional →](../B17/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 16 — Probabilidad clásica](../../assets/diagramas/bloques/B16.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque enseña la forma más antigua y más clara de medir la incertidumbre. Imagina que lanzas un dado. No sabes qué cara saldrá, pero sí sabes qué caras pueden salir. Esa lista de posibilidades, junto con una regla para repartir «cuánta confianza» le toca a cada una, es el corazón de la probabilidad clásica.

La idea parece sencilla, y lo es en los primeros pasos. Se escribe el conjunto de todos los resultados posibles, se llama «evento» a cualquier grupo de esos resultados que nos interese, y se asigna a cada evento un número entre cero y uno. Cero significa que el evento no ocurre nunca dentro del modelo. Uno significa que ocurre siempre. Lo que hay en medio mide cuán plausible es.

Lo valioso del bloque no es la cuenta, sino el orden. Primero se declara el modelo: qué resultados existen y cuáles se consideran igual de probables. Después se razona con reglas que no dependen de la situación concreta: la regla del complemento, la regla de la suma, la regla del producto para sucesos independientes y la fórmula de la probabilidad total. Por último se mira desde arriba y se descubre que todas esas reglas salen de tres axiomas muy cortos, los axiomas de Kolmogórov. Un axioma es una regla de partida que se acepta sin demostrarla, y de la cual se deduce todo lo demás.

La segunda mitad del bloque se ocupa de los casos incómodos. ¿Qué pasa si extraemos bolas de una urna y las devolvemos, o no? ¿Qué significa que dos eventos sean independientes «por pares» pero no «mutuamente»? ¿Puede un evento tener probabilidad cero y ocurrir de todas formas? ¿Cómo se reparte la confianza cuando los resultados no son un número finito sino un tramo continuo, como un punto elegido al azar sobre un segmento? ¿Cuándo una simulación en el ordenador sustituye a un cálculo exacto, y cuándo lo confirma?

Hay un hilo que recorre todo el bloque y conviene decirlo desde ahora. La probabilidad clásica no habla del mundo directamente. Habla de un **modelo** del mundo. Si el modelo es bueno, los números sirven. Si el modelo es malo, los números son correctos y aun así engañan. Aprender a distinguir una cosa de la otra es, probablemente, la lección más útil de las veintiocho.

Este programa es de estudio e investigación. No es un servicio de apuestas ni ofrece predicción de sorteos. Los casos que verás son dados, monedas, urnas, naipes y fábricas ficticias, elegidos porque son fáciles de describir con exactitud.

Una advertencia sobre el estado del trabajo. El temario de las veintiocho clases está revisado, pero las clases individuales de este bloque son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento explica qué se estudia en cada clase de B16, pero no equivale a una clase terminada ni revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

B16 tiene dos prerrequisitos de bloque: [B06](../B06/README.md), que trata de conjuntos y relaciones, y [B11](../B11/README.md), que trata del conteo básico. Cada uno aporta una herramienta que aquí se usa sin descanso.

De los conjuntos viene el lenguaje. Un evento es un conjunto de resultados. La unión de dos eventos es la unión de dos conjuntos, la intersección es la intersección y el complemento es el complemento. Si ya sabes dibujar un diagrama de Venn y leer una igualdad entre conjuntos, la mitad del vocabulario de la probabilidad te resultará familiar. Lo nuevo es que, a cada conjunto, ahora se le pone un número.

Del conteo viene la capacidad de calcular. Cuando todos los resultados son igual de probables, la probabilidad de un evento es una cuenta: casos favorables entre casos posibles. Pero esa cuenta puede ser enorme. Contar las manos de cinco naipes posibles en una baraja de 52 exige combinaciones, y no se resuelve a mano enumerando una por una. Sin el bloque de conteo, la probabilidad clásica se queda sin motor.

La justificación del propio bloque lo resume bien: la probabilidad necesita axiomas, modelos de azar e independencia explícita antes de cualquier predicción. Eso explica por qué esta es la primera estación de probabilidad y no una más avanzada. Cualquier método posterior da por supuestas estas bases. La probabilidad condicionada, las variables aleatorias, las distribuciones, la estadística inferencial y los procesos estocásticos reutilizan los mismos axiomas y las mismas reglas.

Hay también una razón de higiene mental. La intuición humana sobre el azar falla de maneras sistemáticas. Confunde «poco probable» con «imposible», cree que una racha debe «compensarse», o toma por independientes sucesos que no lo son. Estudiar la probabilidad clásica con cuidado, y con ejemplos verificables, es una vacuna contra esos errores antes de que aparezcan en modelos más complejos, donde cuesta mucho más detectarlos.

Por último, el bloque ayuda a separar dos preguntas que suelen mezclarse. La primera es «¿qué dice el modelo?». La segunda es «¿se parece el modelo a la realidad?». La primera se resuelve con matemática. La segunda exige datos, experimentos y juicio. B16 se concentra en la primera sin olvidar que la segunda existe.

## Antes de empezar

Necesitas tres cosas, y ninguna es difícil.

La primera es fluidez con fracciones y porcentajes: saber que un medio es 0,5 y que 1/6 es aproximadamente 0,1667. La segunda es la idea de conjunto: elementos, subconjuntos, unión, intersección y complemento, tal como se trabajan en B06. La tercera es contar con tino: el principio de multiplicación y las combinaciones de B11, por ejemplo cuántas manos de cinco naipes hay en una baraja de 52 (son 2.598.960).

No hace falta saber programar, aunque se usa Python como cuaderno de comprobación. Los fragmentos son cortos y emplean tres herramientas. La primera es el módulo de fracciones exactas, que evita los errores de redondeo. La segunda es la función que enumera todos los resultados posibles de un experimento, como los 36 pares de dos dados. La tercera es un generador de números pseudoaleatorios con semilla fija, para que cualquiera pueda repetir la simulación y obtener lo mismo. «Pseudoaleatorio» significa que lo produce una fórmula determinista que imita el azar; con la misma semilla, siempre da la misma secuencia.

Una nota sobre la notación. Se escribe P(A) para «la probabilidad del evento A». El símbolo Ω, la letra griega omega mayúscula, designa el espacio muestral, es decir, el conjunto de todos los resultados posibles. Se usa A∪B para la unión («A o B»), A∩B para la intersección («A y B») y el complemento de A se escribe con una A con barra encima o con A elevada a la c. En el texto escribiremos «el complemento de A» casi siempre en palabras. En las fórmulas, cada símbolo se explica la primera vez que aparece, y en el glosario bilingüe encontrarás el término en inglés, útil para leer fuentes en ese idioma.

Una cuestión de actitud. Muchas personas se bloquean con la probabilidad porque los problemas se parecen entre sí y las reglas parecen intercambiables. Aquí el método es el contrario: antes de usar cualquier fórmula, se pregunta qué resultados hay, si son igual de probables y qué evento se pide. Con esas tres preguntas bien contestadas, la fórmula casi se elige sola. Si te equivocas, no es un fracaso. Es información sobre qué parte del modelo no habías mirado.

## Mapa del bloque

El bloque tiene veintiocho clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que construyen el vocabulario y las reglas: espacio muestral, eventos, equiprobabilidad, complemento, unión, intersección, independencia, exclusión mutua, probabilidad total y los axiomas de Kolmogórov. La segunda, llamada profundización y transferencia, reúne dieciocho clases que afinan esas ideas, las llevan a casos difíciles y las conectan con la simulación.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  EM[Espacio muestral] --> EV[Eventos]
  EV --> EQ[Equiprobabilidad]
  EQ --> CO[Complemento]
  EV --> UN[Unión]
  EV --> IN[Intersección]
  UN --> SG[Suma generalizada]
  IN --> IND[Independencia]
  UN --> EX[Exclusión mutua]
  IN --> PT[Probabilidad total]
  EX --> AX[Axiomas de Kolmogórov]
  CO --> AX
  AX --> AN[Aditividad numerable]
  AX --> BO[Cotas de unión y Bonferroni]
  IND --> IPM[Independencia por pares y mutua]
  EQ --> RE[Extracciones con y sin reemplazo]
  RE --> MU[Muestreo y sesgo]
  AN --> PC[Eventos de probabilidad cero]
  EQ --> FE[Frecuencia frente a probabilidad]
  FE --> SI[Simulación y cálculo exacto]
  PC --> GE[Probabilidad geométrica]
  IPM --> CE[Contraejemplos]
  AX --> CL[Probabilidad y certeza lógica]
```

La primera figura es un mapa visual de las veintiocho clases, en el orden en que se estudian. Se lee de izquierda a derecha y de arriba abajo. El color ámbar marca la fase de núcleo conceptual y el azul la de profundización. Verás que la fase 2 es casi el doble de larga que la primera: esa es la señal de que lo difícil de la probabilidad no está en las reglas básicas, sino en aplicarlas sin trampa a situaciones nuevas.

![Mapa de las veintiocho clases del bloque en dos fases](../../assets/diagrams/B16/01-mapa-de-clases.svg)

La segunda figura baja a un ejemplo concreto que se usará durante todo el bloque: el espacio muestral de dos dados. Cada casilla de la cuadrícula es un resultado. Hay 36 y todos tienen la misma probabilidad. En verde está el evento «la suma es 7», con seis casillas; en rosa, «sale al menos un 6», con once; en violeta, las dos casillas que cumplen ambas condiciones. Con esa imagen se ven a la vez la regla del complemento, la regla de la suma y el significado de la intersección.

![Cuadrícula de 36 resultados de dos dados con los eventos suma siete y al menos un seis](../../assets/diagrams/B16/02-cuadricula-de-dos-dados.svg)

Fíjate en una cosa que el mapa deja ver. Los números de las clases saltan: C01, C03, C05 y así hasta C19, y luego C21, C22, C23 y todas las siguientes. Los identificadores no determinan el orden de estudio. Lo que manda es la secuencia, que es la que sigue este documento. Los identificadores se conservan porque otros archivos del programa se apoyan en ellos, y cambiarlos rompería enlaces.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B16-C01 — Espacio muestral](B16-C01.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C03 — Eventos](B16-C03.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C05 — Equiprobabilidad](B16-C05.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C07 — Complemento](B16-C07.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C09 — Unión](B16-C09.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C11 — Intersección](B16-C11.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C13 — Independencia](B16-C13.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C15 — Exclusión mutua](B16-C15.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C17 — Probabilidad total](B16-C17.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C19 — Axiomas de Kolmogórov](B16-C19.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C21 — Eventos elementales y compuestos](B16-C21.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C22 — Álgebra de eventos](B16-C22.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C23 — Axioma de aditividad numerable](B16-C23.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C24 — Probabilidad de conjuntos disjuntos](B16-C24.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C25 — Regla de la suma generalizada](B16-C25.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C26 — Cotas de unión y Bonferroni](B16-C26.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C27 — Extracciones con reemplazo](B16-C27.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C28 — Extracciones sin reemplazo](B16-C28.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C29 — Muestreo uniforme y sesgo de selección](B16-C29.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C30 — Independencia por pares y mutua](B16-C30.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C31 — Eventos de probabilidad cero](B16-C31.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C32 — Frecuencia empírica frente a probabilidad teórica](B16-C32.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C33 — Probabilidad geométrica](B16-C33.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C34 — Espacios finitos y numerables](B16-C34.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C35 — Construcción de contraejemplos](B16-C35.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C36 — Azar físico y modelamiento](B16-C36.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C37 — Diferencia entre probabilidad y certeza lógica](B16-C37.md) | 📝 ficha (por desarrollar) | B06, B11 |
| [B16-C38 — Representación mediante simulación y cálculo exacto](B16-C38.md) | 📝 ficha (por desarrollar) | B06, B11 |
<!-- clases:fin -->

## Clase por clase

Cada ficha siguiente explica qué se estudia en la clase: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases conecta. Recuerda que son descripciones del temario; las clases de B16 están todavía por desarrollar.

### B16-C01 — Espacio muestral

La pregunta es: ¿qué puede pasar? Antes de hablar de probabilidades hay que escribir con claridad la lista de resultados posibles. A esa lista se le llama espacio muestral y se representa con la letra griega Ω. Cada elemento de Ω es un resultado, y los resultados deben ser excluyentes entre sí (solo uno ocurre) y completos (alguno ocurre).

Un ejemplo breve: al lanzar una moneda, Ω tiene dos elementos, cara y cruz. Al lanzar dos monedas distinguibles, tiene cuatro: cara-cara, cara-cruz, cruz-cara y cruz-cruz. Lo que más cuesta es decidir qué se considera «distinto». Si las dos monedas fueran idénticas y no se pudieran distinguir, ¿cuenta cara-cruz una vez o dos? El modelo correcto es el que trata las monedas como distinguibles. Esta clase prepara a todas las demás y se apoya en el conteo de B11. Conecta de inmediato con los eventos de B16-C03.

### B16-C03 — Eventos

La pregunta es: ¿qué grupo de resultados me interesa? Un evento es un subconjunto del espacio muestral. «Que la suma de dos dados sea 7» es un evento. Se reúne en él todos los resultados que cumplen la condición, que son (1,6), (2,5), (3,4), (4,3), (5,2) y (6,1).

Se dice que un evento «ocurre» cuando el resultado real pertenece a ese subconjunto. Esto convierte una frase del lenguaje corriente en un objeto matemático preciso, y por eso es la clase que más se parece a B06. Lo que suele costar es traducir un enunciado. «Al menos un seis» y «exactamente un seis» son eventos distintos, y confundirlos es uno de los errores más repetidos. Esta clase enlaza hacia atrás con el espacio muestral y hacia delante con todas las operaciones: complemento, unión e intersección.

### B16-C05 — Equiprobabilidad

La pregunta es: ¿cuándo basta con contar? Si todos los resultados de un espacio muestral finito tienen la misma probabilidad, la probabilidad de un evento es el número de resultados favorables dividido por el número de resultados posibles. Es la definición clásica, asociada al nombre de Laplace.

Un ejemplo: en un dado honesto, la probabilidad de sacar un número par es 3 entre 6, es decir, un medio. Lo importante es la condición. No es una ley de la naturaleza que los resultados sean equiprobables; es un supuesto de modelado. Un dado cargado, o una moneda doblada, rompen el supuesto. La clase insiste en que la fórmula es válida solo si se ha justificado esa igualdad. Se apoya en el conteo de B11 y es la base de las extracciones, el muestreo y la simulación que aparecen más adelante.

### B16-C07 — Complemento

La pregunta es: ¿es más fácil calcular lo contrario? El complemento de un evento A reúne todos los resultados que no están en A. Como A y su complemento no se solapan y juntos cubren todo el espacio, sus probabilidades suman 1. De ahí sale la regla P(no A) = 1 − P(A).

Un ejemplo: la probabilidad de que salga al menos un seis al tirar dos dados es más fácil por el camino contrario. Que no salga ningún seis tiene 25 casos de 36, así que el evento pedido tiene 1 − 25/36 = 11/36. Lo que suele costar es reconocer cuándo conviene este atajo: casi siempre que aparece la expresión «al menos uno». La clase conecta con la unión, porque el complemento permite pasar de «y» a «o», y con los axiomas, de los que esta regla es la primera consecuencia.

### B16-C09 — Unión

La pregunta es: ¿cuál es la probabilidad de que ocurra A, o B, o ambos? La unión de dos eventos reúne los resultados que están en uno, en otro o en los dos. Si se suman sin más las probabilidades de A y de B, los resultados comunes se cuentan dos veces.

La regla correcta resta ese exceso: P(A o B) = P(A) + P(B) − P(A y B). Un ejemplo con una baraja de 52 naipes: sacar un corazón o una figura. Hay 13 corazones, 12 figuras y 3 naipes que son ambas cosas, de modo que la probabilidad es (13 + 12 − 3) entre 52, es decir, 22/52, que simplificado es 11/26. El error típico es olvidar el término que se resta. La clase prepara la suma generalizada y las cotas de Bonferroni de la fase 2.

### B16-C11 — Intersección

La pregunta es: ¿cuál es la probabilidad de que ocurran A y B a la vez? La intersección reúne los resultados que están en ambos eventos. En la cuadrícula de dos dados, «la suma es 7» y «sale al menos un 6» comparten solo dos casillas: (1,6) y (6,1).

Calcular una intersección exige mirar los resultados concretos o conocer cómo se relacionan los eventos. No hay una fórmula universal que dé P(A y B) solo a partir de P(A) y P(B). Esa es una de las ideas que más cuesta aceptar, porque el producto parece tentador. Solo bajo independencia, que es la siguiente clase, el producto es correcto. La intersección conecta con la unión (aparece en su fórmula) y con la probabilidad total, y es la puerta de entrada a la probabilidad condicionada de bloques posteriores.

### B16-C13 — Independencia

La pregunta es: ¿saber que ocurrió A cambia lo que espero de B? Dos eventos son independientes cuando la probabilidad de que ocurran ambos es el producto de sus probabilidades: P(A y B) = P(A) × P(B). En palabras, conocer uno no aporta información sobre el otro.

Un ejemplo: al lanzar dos monedas, «la primera sale cara» y «la segunda sale cara» son independientes, y la probabilidad de que ocurran las dos es 1/2 por 1/2, es decir, 1/4. Lo que suele costar es distinguir independencia de otras ideas que suenan parecido, sobre todo de la exclusión mutua. Dos eventos de probabilidad positiva que no pueden ocurrir juntos son dependientes, no independientes. La clase es esencial para las extracciones con reemplazo y para toda la estadística posterior.

### B16-C15 — Exclusión mutua

La pregunta es: ¿pueden ocurrir a la vez? Dos eventos son mutuamente excluyentes, o disjuntos, cuando no comparten ningún resultado. Que un dado muestre un número par y que muestre un 3 son eventos disjuntos.

Para eventos disjuntos, la regla de la suma se simplifica: la probabilidad de la unión es la suma de las probabilidades, porque la intersección es vacía y su probabilidad es cero. Lo que suele costar es la confusión con la independencia. Un evento y su complemento son excluyentes y, sin embargo, fuertemente dependientes: si ocurre uno, sabes con certeza que el otro no. La clase aclara esa frontera con ejemplos y conecta con los axiomas, donde la aditividad para disjuntos es una de las reglas fundacionales.

### B16-C17 — Probabilidad total

La pregunta es: ¿cómo calculo la probabilidad de un evento cuando depende de qué «escenario» ocurrió antes? La idea es dividir y vencer. Se parte el espacio en trozos que no se solapan y que juntos lo cubren, se calcula la probabilidad del evento dentro de cada trozo y se combinan ponderando por el peso de cada trozo.

Un ejemplo ficticio: una fábrica tiene tres máquinas que producen el 50 %, el 30 % y el 20 % de las piezas, con defectos del 1 %, el 2 % y el 3 %. La probabilidad de que una pieza elegida al azar sea defectuosa es 0,5 × 0,01 + 0,3 × 0,02 + 0,2 × 0,03 = 0,017. La dificultad está en elegir bien la partición. La clase enlaza con la intersección, con los axiomas y, más adelante, con la regla de Bayes.

### B16-C19 — Axiomas de Kolmogórov

La pregunta es: ¿cuáles son las reglas mínimas de las que se deduce todo lo demás? En 1933, Andréi Kolmogórov propuso una base axiomática para la probabilidad. Son tres reglas: toda probabilidad es mayor o igual que cero; la probabilidad del espacio muestral completo es uno; y la probabilidad de la unión de eventos disjuntos es la suma de sus probabilidades.

Todo lo demás se deduce. Por ejemplo, la regla del complemento sale de la segunda y la tercera juntas. Lo que suele costar es el cambio de mentalidad: ya no se define qué «es» la probabilidad, sino qué propiedades debe cumplir cualquier asignación para llamarse así. Es una clase de síntesis que ordena las diez anteriores y abre la fase 2.

### B16-C21 — Eventos elementales y compuestos

La pregunta es: ¿cómo se construyen los eventos complejos a partir de los más simples? Un evento elemental contiene un único resultado, como el par (3,4) al lanzar dos dados. Un evento compuesto reúne varios, y su probabilidad se obtiene sumando las de los elementales que lo forman.

Esta descomposición es la herramienta de cálculo más fiable cuando hay dudas. Si no sabes qué fórmula usar, enumera los resultados elementales y suma. Un ejemplo: «la suma es 7» es la unión de seis eventos elementales, cada uno con probabilidad 1/36, de modo que la probabilidad es 6/36. Cuesta más cuando los elementales no son equiprobables, porque entonces no basta con contar. La clase se apoya en B16-C03 y B16-C05 y prepara el álgebra de eventos.

### B16-C22 — Álgebra de eventos

La pregunta es: ¿qué conjuntos de eventos forman un sistema coherente al que asignar probabilidades? Un álgebra de eventos es una familia de eventos cerrada bajo las operaciones básicas: si A está en ella, también su complemento; si A y B lo están, también su unión. De ese modo cualquier combinación lógica de eventos sigue siendo un evento al que se le puede asignar probabilidad.

En espacios finitos se puede tomar todos los subconjuntos y no hay problema. Lo sutil aparece con espacios infinitos, donde no siempre es posible asignar probabilidad a todos los subconjuntos. La clase usa las leyes de De Morgan de B06 para mostrar que cerrarse bajo complemento y unión basta para cerrarse también bajo intersección. Prepara la aditividad numerable.

### B16-C23 — Axioma de aditividad numerable

La pregunta es: ¿qué pasa cuando hay infinitos eventos? El tercer axioma de Kolmogórov, en su forma completa, exige que la probabilidad de la unión de una lista infinita de eventos disjuntos, numerada como primero, segundo, tercero y así sucesivamente, sea la suma de la serie de sus probabilidades.

Un ejemplo: lanzar una moneda hasta que salga cara. El número de lanzamientos puede ser 1, 2, 3 y así sin límite. Con probabilidades 1/2, 1/4, 1/8 y siguientes, la serie suma 1, como debe. Lo que suele costar es aceptar que una suma infinita puede dar un número finito, algo que se apoya en las series geométricas. La clase conecta con los eventos de probabilidad cero y con los espacios numerables.

### B16-C24 — Probabilidad de conjuntos disjuntos

La pregunta es: ¿cuándo se puede simplemente sumar? Si una lista de eventos no tiene resultados en común de dos en dos, la probabilidad de que ocurra alguno es la suma de sus probabilidades. Es la forma práctica del tercer axioma.

Un ejemplo con un dado: la probabilidad de sacar 1, 2 o 3 es 1/6 + 1/6 + 1/6, que es 1/2. El truco más útil de la clase es trocear un evento complicado en piezas disjuntas, aunque no sean equiprobables, y sumar. El error típico es sumar probabilidades de eventos que sí se solapan, lo cual puede dar un total superior a 1, una señal inequívoca de que algo falla. La clase conecta con la exclusión mutua y con la regla de la suma generalizada.

### B16-C25 — Regla de la suma generalizada

La pregunta es: ¿cómo se calcula la unión de tres o más eventos que se solapan? Para dos eventos se resta la intersección. Para tres, se suman las probabilidades individuales, se restan las de las intersecciones de dos en dos y se vuelve a sumar la intersección de los tres. Es el principio de inclusión y exclusión de B11 con probabilidades en lugar de cardinales.

Un ejemplo: con tres eventos, la suma alterna sumar, restar y sumar de nuevo corrige los conteos dobles y triples. Lo que suele costar es llevar la cuenta de los signos y de qué intersecciones faltan. Una buena comprobación es que el resultado nunca puede superar 1. La clase conecta con las cotas de Bonferroni, que son versiones truncadas de esta fórmula.

### B16-C26 — Cotas de unión y Bonferroni

La pregunta es: ¿qué se puede decir de una unión cuando no se conocen las intersecciones? La cota de la unión afirma que la probabilidad de que ocurra al menos uno de varios eventos no supera la suma de sus probabilidades individuales. Las desigualdades de Bonferroni refinan esa idea: truncar la fórmula de inclusión y exclusión tras un término sumado da una cota superior, y tras un término restado da una cota inferior.

Un ejemplo con tres dados: la probabilidad de que salga algún seis es 91/216, que son 0,4213 aproximadamente. La cota superior da 0,5 y la inferior de segundo orden da 0,4167. Lo que suele costar es recordar que es una cota y no una igualdad. Sirve cuando calcular lo exacto es difícil, y conecta con la regla de la suma y con la simulación.

### B16-C27 — Extracciones con reemplazo

La pregunta es: ¿qué pasa si, al sacar una bola de una urna, la devuelvo antes de volver a sacar? Entonces la urna es idéntica en cada extracción y las extracciones son independientes. Las probabilidades se multiplican.

Un ejemplo ficticio: una urna con 5 bolas rojas y 3 azules. La probabilidad de sacar dos rojas con reemplazo es (5/8) por (5/8), que es 25/64. Lo que suele costar es traducir un enunciado con palabras como «con reposición» o «devolviendo la bola». La clase se apoya en la independencia y prepara el contraste con la clase siguiente. Es también el modelo que justifica tratar una población grande como si las extracciones fueran independientes.

### B16-C28 — Extracciones sin reemplazo

La pregunta es: ¿qué cambia si la bola extraída no se devuelve? La composición de la urna cambia después de cada extracción, y por eso las extracciones ya no son independientes. La probabilidad de la segunda depende de lo que salió primero.

Con la misma urna de 5 rojas y 3 azules, sacar dos rojas sin reemplazo tiene probabilidad (5/8) por (4/7), que es 20/56, o sea 5/14. Es menor que los 25/64 del caso con reemplazo. Se puede contar también con combinaciones, lo cual da el mismo resultado. Lo que suele costar es actualizar el número de bolas en cada paso. La clase conecta con el conteo de B11 y con la probabilidad condicionada de bloques posteriores.

### B16-C29 — Muestreo uniforme y sesgo de selección

La pregunta es: ¿cuándo una muestra representa de verdad a la población? En el muestreo uniforme cada elemento de la población tiene la misma probabilidad de ser elegido. Es el modelo equiprobable aplicado a la selección.

Un ejemplo ficticio: para opinar sobre un servicio, se entrevista solo a quienes pasan por la puerta de una oficina un martes por la mañana. Esa muestra no es uniforme: deja fuera a quien no pasó por allí. Es un sesgo de selección. Lo que suele costar es ver el sesgo, porque los números de la muestra pueden ser correctos y aun así describir otra población. La clase conecta con la equiprobabilidad y con la frecuencia empírica.

### B16-C30 — Independencia por pares y mutua

La pregunta es: ¿basta con que cada par de eventos sea independiente para que el grupo lo sea? No. Independencia por pares exige que cada pareja cumpla la regla del producto. Independencia mutua exige además que lo cumplan todas las subfamilias, incluida la intersección de todos.

El ejemplo clásico usa dos monedas justas. Sea A «la primera es cara», B «la segunda es cara» y C «las dos coinciden». Cada pareja es independiente, con probabilidad conjunta de 1/4, pero la intersección de los tres tiene probabilidad 1/4 y no 1/8. Se atribuye a Bernstein una construcción de este tipo. Lo que suele costar es aceptar que la información puede estar escondida en el grupo y no en las parejas. La clase enlaza con la construcción de contraejemplos.

### B16-C31 — Eventos de probabilidad cero

La pregunta es: ¿probabilidad cero significa imposible? En un espacio finito con resultados equiprobables, sí. Pero en espacios continuos, no. Si se elige un punto al azar de un segmento, la probabilidad de acertar exactamente un valor concreto es cero, y aun así algún valor sale.

La explicación es que hay infinitos puntos posibles y la probabilidad se reparte entre ellos de modo que cada uno recibe una parte nula, mientras que los tramos reciben partes positivas. De ahí la expresión «casi seguro»: un evento de probabilidad uno que no es lógicamente seguro. Lo que suele costar es abandonar la identificación entre probabilidad y posibilidad. La clase conecta con la aditividad numerable y con la probabilidad geométrica.

### B16-C32 — Frecuencia empírica frente a probabilidad teórica

La pregunta es: ¿qué relación hay entre lo que se calcula y lo que se observa? La probabilidad teórica sale del modelo. La frecuencia empírica es la fracción de veces que ocurrió el evento en una serie de repeticiones. Para dos dados, la probabilidad teórica de sumar 7 es 1/6, que es 0,1667; en una simulación de 100.000 lanzamientos con semilla 16 se obtuvo una frecuencia de 0,16708.

La frecuencia se acerca a la teórica al repetir muchas veces, pero no coincide exactamente ni compensa rachas pasadas. Lo que suele costar es la falacia de que «ya tocaba». La clase prepara la simulación y conecta con la equiprobabilidad. No demuestra ninguna ley de los grandes números, que se estudia en bloques posteriores.

### B16-C33 — Probabilidad geométrica

La pregunta es: ¿cómo se mide la probabilidad cuando los resultados llenan un continuo? Se sustituye el conteo por la medida: longitud, área o volumen. Si un punto se elige al azar de forma uniforme dentro de una región, la probabilidad de caer en una parte es el cociente entre la medida de esa parte y la medida del total.

Un ejemplo: se eligen dos números al azar entre 0 y 1. ¿Cuál es la probabilidad de que su suma sea menor que 1? Es el área del triángulo bajo la diagonal del cuadrado unidad, que es 1/2. Una simulación con 200.000 pares y semilla 16 dio 0,50173. Lo que suele costar es decidir qué significa «al azar»; la paradoja de Bertrand muestra que distintas elecciones de «azar» dan respuestas distintas. La clase conecta con los eventos de probabilidad cero.

### B16-C34 — Espacios finitos y numerables

La pregunta es: ¿qué cambia cuando hay infinitos resultados que se pueden numerar? Un espacio finito tiene un número limitado de resultados. Uno numerable tiene infinitos, pero se pueden listar uno detrás de otro, como los números naturales. El número de lanzamientos hasta la primera cara es un caso típico.

En un espacio numerable no puede haber equiprobabilidad: si todos los resultados tuvieran la misma probabilidad positiva, la suma sería infinita; y si fuera cero, la suma sería cero. La probabilidad debe decrecer. Lo que suele costar es asumir que el modelo «de contar casos» ya no sirve. La clase se apoya en la aditividad numerable y prepara los modelos de probabilidad con series.

### B16-C35 — Construcción de contraejemplos

La pregunta es: ¿cómo se demuestra que una afirmación general es falsa? Con un único caso concreto en el que no se cumple. En probabilidad, los contraejemplos son la mejor defensa contra las intuiciones engañosas.

Algunos ejemplos que se trabajan: dos eventos disjuntos que no son independientes; tres eventos independientes por pares pero no mutuamente; un evento de probabilidad cero que sí ocurre. La clase enseña un método: formular la afirmación, buscar el espacio muestral más pequeño posible donde falle y comprobarlo con números exactos. Lo que suele costar es resistirse a «demostrar» con ejemplos que sí cumplen la regla. Un ejemplo favorable nunca prueba una afirmación general; uno contrario sí la refuta.

### B16-C36 — Azar físico y modelamiento

La pregunta es: ¿cuándo se parece un modelo de azar a un dispositivo real? Una moneda, un dado o una ruleta son objetos físicos. Que sean equiprobables es una hipótesis de modelado que debe contrastarse con mediciones, no una verdad matemática.

Un ejemplo: tratar una moneda real como si diera cara con probabilidad 1/2 es razonable, pero no es exacto, y un dado desgastado puede alejarse del modelo. En este programa los dados y las monedas se usan como casos ficticios e ideales. La clase discute la diferencia entre aleatoriedad del dispositivo y falta de información, y recuerda que la inteligencia artificial y la computación cuántica no pueden predecir un sorteo genuinamente aleatorio. Conecta con la frecuencia empírica.

### B16-C37 — Diferencia entre probabilidad y certeza lógica

La pregunta es: ¿un resultado muy probable es un resultado seguro? No. La certeza lógica es una propiedad de una deducción: si las premisas son verdaderas, la conclusión lo es necesariamente. La probabilidad cuantifica el grado de confianza bajo incertidumbre.

Un ejemplo: la probabilidad de que no salga ningún seis en tres dados es 125/216, un 58 %, y eso no impide que salga uno. Lo que suele costar es el paso contrario: tomar una probabilidad alta por una garantía, o una probabilidad baja por una imposibilidad. La clase también distingue entre un modelo con probabilidades exactas y una afirmación sobre el mundo, que depende de supuestos. Conecta con el complemento y con los eventos de probabilidad cero.

### B16-C38 — Representación mediante simulación y cálculo exacto

La pregunta es: ¿cuándo conviene calcular y cuándo simular? El cálculo exacto da el valor del modelo, con fracciones si el espacio es finito. La simulación genera muchos resultados con un generador pseudoaleatorio y mide la frecuencia del evento, que se aproxima al valor exacto con un margen de error.

Ambas vías se complementan. Para el cálculo de dos dados basta enumerar los 36 casos. Para un problema complicado, la simulación sirve de control: si el cálculo y la simulación discrepan mucho, hay un error en uno de los dos. Lo que suele costar es interpretar una simulación como una prueba y olvidar que depende de la semilla y del tamaño de la muestra. La clase cierra el bloque y conecta con casi todas las anteriores.

## Conceptos clave paso a paso

Antes de los ejemplos conviene fijar las ideas que sostienen todo el bloque. Cada una se presenta así: primero la intuición, después la definición, luego un caso y, por último, el error típico.

### Modelo, resultado y evento

Un modelo de probabilidad es una descripción simplificada de una situación con azar. Tiene tres piezas. La primera es el espacio muestral Ω, la lista de resultados posibles. La segunda es la familia de eventos, que son los grupos de resultados sobre los que se puede preguntar. La tercera es la función de probabilidad P, que asigna a cada evento un número.

Piensa en un mapa. Un mapa no es el territorio: omite casi todo y conserva lo que importa para un propósito. Un modelo de azar funciona igual. La analogía tiene un límite: un mapa se puede comprobar caminando, mientras que un modelo de probabilidad solo se comprueba repitiendo muchas veces la situación y comparando frecuencias. El error típico consiste en olvidar que hay un modelo detrás y hablar de «la» probabilidad de un suceso, como si fuera una propiedad del suceso y no del modelo elegido.

### Contar casos favorables entre posibles

Cuando todos los resultados son igual de probables, la probabilidad se reduce a una división. En el numerador va el número de resultados del evento. En el denominador, el número de resultados de Ω. Es la definición clásica y le da nombre al bloque.

Lo que hace útil esta regla es que convierte un problema de azar en un problema de conteo, y el conteo ya se estudió en B11. Lo que la hace peligrosa es la condición de equiprobabilidad. Un caso clásico de error: pensar que, al lanzar dos dados, la suma 7 y la suma 12 son igual de probables «porque son dos resultados posibles». La suma 7 tiene seis maneras de producirse, y la suma 12 solo una, el par (6,6). Contar sumas en lugar de pares rompe la equiprobabilidad. La regla vale para los 36 pares, no para las once sumas posibles, que no son igual de probables.

### El complemento y el truco de «al menos uno»

Hay eventos que se describen mal de frente y bien por su opuesto. «Al menos un seis en tres dados» obliga a mirar un seis, o dos, o tres. Su complemento, «ningún seis», es una sola condición: cada dado muestra algo distinto de seis.

Como un evento y su complemento no se solapan y entre los dos cubren todo, sus probabilidades suman uno. De ahí que la probabilidad de «al menos uno» sea uno menos la probabilidad de «ninguno». Para tres dados, la probabilidad de ningún seis es 5/6 por 5/6 por 5/6, que es 125/216, y la de al menos un seis es 91/216. El error típico es multiplicar tres veces 1/6 y creer que da la respuesta, cuando ese producto es la probabilidad de sacar tres seises.

### Sumar, restar y no contar dos veces

La unión de dos eventos se calcula sumando las probabilidades y restando la de la intersección. La imagen es la de dos círculos solapados: la zona común se ha medido dos veces, y hay que quitarla una.

La regla se generaliza a tres eventos con un patrón alterno: se suman las individuales, se restan las intersecciones de a dos y se vuelve a sumar la intersección triple. La clave para recordarla es que cada resultado debe quedar contado exactamente una vez. Si los eventos son disjuntos, la intersección es vacía y la regla se reduce a una suma simple. El error típico es sumar sin restar cuando los eventos se solapan, lo que puede producir probabilidades mayores que uno.

### Independencia: producto, no parecido

Se dice que A y B son independientes cuando P(A y B) es igual a P(A) por P(B). Intuitivamente, saber que ocurrió A no cambia lo que se espera de B. La definición es una igualdad que se comprueba con números, no una sensación.

Esto exige cuidado con dos confusiones. La primera es creer que «no se tocan» equivale a «son independientes»; eso es exclusión mutua, y es casi lo contrario. La segunda es creer que la independencia se deduce de que los eventos «no tienen que ver» en la vida real; a veces dos fenómenos físicamente separados están ligados por el modo en que se define el evento. La independencia es una propiedad del modelo, y debe declararse de forma explícita, tal como dice la justificación del bloque.

### Partir para calcular: la probabilidad total

Algunas probabilidades son difíciles de calcular de una vez y fáciles por trozos. Se divide el espacio en escenarios que no se solapan y que cubren todo. Dentro de cada escenario se calcula la probabilidad del evento, y luego se combinan con el peso de cada escenario.

Es la misma idea que calcular la nota media de un curso a partir de las notas de cada grupo: cada grupo pesa según su tamaño. La analogía tiene un límite: una media de notas es un promedio ponderado de cantidades, mientras que aquí lo que se pondera son probabilidades condicionadas a cada escenario. El error típico es usar pesos que no suman uno, o escenarios que se solapan, con lo cual algunos casos se cuentan dos veces.

### Los tres axiomas y lo que se deduce

Los axiomas de Kolmogórov dicen tres cosas muy simples. Primero, ninguna probabilidad es negativa. Segundo, la probabilidad de que ocurra algo, es decir, del espacio completo, es uno. Tercero, si varios eventos no se solapan, la probabilidad de que ocurra alguno es la suma de las probabilidades de cada uno.

De ahí se deducen las demás reglas. El complemento sale de que un evento y su opuesto son disjuntos y su unión es el espacio entero. La probabilidad de un evento nunca pasa de uno porque ya vale a lo sumo la del espacio completo. La regla de la suma sale de trocear la unión en partes disjuntas. Lo importante es la economía: con tres reglas, un edificio entero. La obra de Kolmogórov, publicada en alemán en 1933 con el título *Grundbegriffe der Wahrscheinlichkeitsrechnung*, es la referencia histórica de este enfoque.

### Lo discreto, lo numerable y lo continuo

En un espacio finito se puede asignar a cada resultado una probabilidad y sumar. En uno numerable (infinito, pero listable) hay que sumar series, y las probabilidades deben ir decreciendo. En un espacio continuo, como un tramo de recta, la probabilidad se mide con longitud o área y cada punto aislado recibe probabilidad cero.

Estos tres mundos comparten los axiomas, pero cambian las técnicas. Es una de las razones por las que la fase 2 del bloque existe: para que el paso de lo finito a lo infinito no sorprenda. La analogía del reparto de una tarta sirve hasta cierto punto: con diez invitados se reparten porciones; con infinitos invitados, cada uno recibe una porción tan fina que se anula, y solo tiene sentido hablar de trozos con grosor.

### Simular y calcular son dos caminos al mismo sitio

El cálculo exacto responde con una fracción. La simulación responde con una frecuencia observada. Ninguna reemplaza a la otra. La primera es precisa pero exige que el problema sea tratable. La segunda es aproximada pero casi siempre se puede hacer.

Un buen hábito es usar la simulación como control de lo calculado. Si el valor exacto es 1/6, que es 0,1667, y la simulación da 0,1671 con 100.000 repeticiones, todo es coherente. Si diera 0,25, algo falla. El error típico es leer un resultado simulado como una demostración, cuando es una estimación sujeta a variación de una repetición a otra.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Todos los casos son ficticios.

### Ejemplo 1: dos dados, complemento y unión

Lanzamos dos dados honestos de seis caras. El espacio muestral tiene 6 por 6, es decir, 36 pares, todos con probabilidad 1/36. Queremos tres cosas.

Primero, la suma es 7. Los pares son (1,6), (2,5), (3,4), (4,3), (5,2) y (6,1): seis casos. La probabilidad es 6/36, o sea 1/6.

Segundo, sale al menos un seis. Por el camino del complemento: ningún seis son 5 por 5, que es 25 pares. La probabilidad es 1 menos 25/36, es decir, 11/36.

Tercero, la suma es 7 o sale al menos un seis. Los dos eventos se solapan en (1,6) y (6,1). La regla de la suma da 6/36 más 11/36 menos 2/36, que es 15/36 o 5/12. La figura 2 muestra las casillas de cada evento. Una comprobación mental: 15 casillas coloreadas en la cuadrícula coinciden con el cálculo.

```python
from itertools import product
from fractions import Fraction
d = list(product(range(1, 7), repeat=2))
A = {x for x in d if sum(x) == 7}
B = {x for x in d if 6 in x}
print(Fraction(len(A), 36), Fraction(len(B), 36), Fraction(len(A | B), 36), len(A & B))
```

La salida es 1/6, 11/36, 5/12 y 2.

### Ejemplo 2: la urna, con y sin reemplazo

Una urna ficticia tiene 5 bolas rojas y 3 azules, 8 en total. Sacamos dos bolas y queremos que las dos sean rojas.

Con reemplazo, la bola se devuelve y la urna queda igual. Las extracciones son independientes: 5/8 por 5/8 es 25/64, aproximadamente 0,39.

Sin reemplazo, tras sacar una roja quedan 4 rojas entre 7 bolas. La probabilidad es 5/8 por 4/7, que es 20/56, o 5/14, aproximadamente 0,357. Por conteo se llega al mismo valor: hay C(5,2) = 10 maneras de elegir dos rojas entre C(8,2) = 28 parejas, y 10/28 es 5/14.

Observa que sin reemplazo es menos probable. Cada roja que sale deja menos rojas en la urna. Otra pregunta: la probabilidad de sacar una roja y una azul, sin importar el orden, es 5/8 por 3/7 más 3/8 por 5/7, que es 30/56, o 15/28. Se suman dos caminos disjuntos.

```python
from fractions import Fraction as F
from math import comb
print(F(5,8)**2, F(5,8)*F(4,7), F(comb(5,2), comb(8,2)), F(5,8)*F(3,7)+F(3,8)*F(5,7))
```

La salida es 25/64, 5/14, 5/14 y 15/28.

### Ejemplo 3: probabilidad total en una fábrica ficticia

Una fábrica ficticia tiene tres máquinas. La máquina 1 produce el 50 % de las piezas, la 2 el 30 % y la 3 el 20 %. Sus tasas de defecto son 1 %, 2 % y 3 %. ¿Qué probabilidad hay de que una pieza elegida al azar sea defectuosa?

Los escenarios «viene de la máquina 1», «de la 2» y «de la 3» no se solapan y cubren todo. Se pondera: 0,5 por 0,01 es 0,005; 0,3 por 0,02 es 0,006; 0,2 por 0,03 es 0,006. La suma es 0,017, un 1,7 %.

Como apunte hacia bloques posteriores, si la pieza sale defectuosa, la fracción que viene de la máquina 2 es 0,006 entre 0,017, es decir, 6/17, aproximadamente 0,353. Es una pregunta de probabilidad condicionada que aquí solo se menciona. Una comprobación de sensatez: la tasa global debe quedar entre la menor (1 %) y la mayor (3 %), y 1,7 % lo cumple.

```python
from fractions import Fraction as F
p = F(50,100)*F(1,100) + F(30,100)*F(2,100) + F(20,100)*F(3,100)
print(p, float(p), F(30,100)*F(2,100)/p)
```

La salida es 17/1000, 0.017 y 6/17.

### Ejemplo 4: independiente por pares, no mutuamente

Se lanzan dos monedas honestas. Definimos A como «la primera es cara», B como «la segunda es cara» y C como «las dos monedas coinciden». El espacio muestral tiene cuatro resultados equiprobables, cada uno con probabilidad 1/4.

Cada evento tiene probabilidad 1/2. La intersección de A y B es cara-cara: 1/4, igual que 1/2 por 1/2. La de A y C también es cara-cara: 1/4. La de B y C, igual. Así, las tres parejas son independientes.

Pero la intersección de los tres es otra vez cara-cara, con probabilidad 1/4. Si fueran mutuamente independientes, debería ser 1/2 por 1/2 por 1/2, que es 1/8. No lo es. El grupo es independiente por pares y no mutuamente. Intuición: conociendo A y B, sabes con certeza qué ocurre con C, pues C queda determinado por ambas.

```python
from itertools import product
S = list(product([0,1], repeat=2))
A = {s for s in S if s[0]==1}; B = {s for s in S if s[1]==1}; C = {s for s in S if s[0]==s[1]}
print(len(A&B)/4, len(A&C)/4, len(B&C)/4, len(A&B&C)/4)
```

La salida es 0.25 cuatro veces; el cuarto valor debería ser 0.125 si hubiese independencia mutua.

### Ejemplo 5: cotas de unión con cinco naipes

Se reparten cinco naipes de una baraja de 52, que tiene cuatro ases. ¿Cuál es la probabilidad de recibir al menos un as?

Por el complemento: no recibir ningún as es elegir 5 naipes entre los 48 que no son ases, es decir, C(48,5) entre C(52,5). La probabilidad pedida es 1 menos esa fracción, que da 18472/54145, aproximadamente 0,3412.

Ahora las cotas. Sea Ai el evento «el naipe de la posición i es un as». Cada uno tiene probabilidad 4/52. La cota de la unión da 5 por 4/52, que es 5/13 o 0,3846: una cota superior. La cota inferior de segundo orden resta la probabilidad de cada pareja de posiciones, que es 4/52 por 3/51, repetida 10 veces, y da 0,3394. El valor exacto 0,3412 queda entre ambos. Las cotas no son exactas, pero aquí están cerca y se calculan sin contar manos completas.

```python
from math import comb
from fractions import Fraction as F
exacto = 1 - F(comb(48,5), comb(52,5))
sup = 5*F(4,52); inf = sup - 10*F(4,52)*F(3,51)
print(exacto, float(exacto), float(sup), float(inf))
```

La salida es 18472/54145, 0.34115800166220334, 0.38461538461538464 y 0.3393665158371041.

### Ejemplo 6: probabilidad geométrica y simulación

Se eligen al azar, y de manera uniforme, dos números x e y entre 0 y 1. ¿Cuál es la probabilidad de que x más y sea menor que 1? El par (x, y) es un punto del cuadrado de lado 1, cuya área es 1. Los puntos con x más y menor que 1 forman un triángulo bajo la diagonal, de área base por altura entre dos, es decir, 1/2. La probabilidad es 1/2.

Una segunda pregunta: ¿cuál es la probabilidad de que x al cuadrado más y al cuadrado sea menor que 1? Es el cuarto de círculo unidad, de área pi entre 4, aproximadamente 0,7854.

Una simulación de 200.000 pares con semilla 16 dio 0,50173 para la primera pregunta. Para la segunda, el cuádruple de la frecuencia fue 3,13864, una aproximación de pi con unos dos decimales de acierto. Cambiar la semilla cambia esas cifras. La simulación confirma el cálculo sin demostrarlo.

```python
import random
random.seed(16)
n = 200000
print(sum(1 for _ in range(n) if random.random() + random.random() < 1) / n)
random.seed(16)
print(4 * sum(1 for _ in range(n) if random.random()**2 + random.random()**2 < 1) / n)
```

### Ejemplo 7: lanzar hasta que salga cara

Se lanza una moneda honesta hasta obtener la primera cara. El número de lanzamientos puede ser 1, 2, 3 y así sin límite. La probabilidad de que ocurra en el lanzamiento k es 1/2 elevado a k, porque exige k−1 cruces seguidas de una cara.

Las probabilidades son 1/2, 1/4, 1/8, y así sucesivamente. Suman 1 al sumar toda la serie, tal como exige el segundo axioma junto con la aditividad numerable. Sumar solo los diez primeros términos da 1023/1024, es decir, 0,99902. La probabilidad de que la primera cara tarde más de diez lanzamientos es lo que falta: 1/1024.

Este ejemplo tiene una moraleja: en un espacio numerable no hay equiprobabilidad posible, y las probabilidades deben ir decreciendo. Que la primera cara aparezca en un lanzamiento muy tardío no es imposible, solo es cada vez menos probable.

```python
from fractions import Fraction as F
print(sum(F(1, 2**k) for k in range(1, 11)), 1 - F(1, 1024))
```

La salida es 1023/1024 dos veces.

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten en probabilidad clásica. Reconocerlos con antelación es la mejor vacuna.

El primero es suponer equiprobabilidad sin justificarla. Al lanzar dos dados, hay once sumas posibles, del 2 al 12, pero no son igual de probables: la suma 7 tiene seis maneras y la suma 2, solo una. La forma de evitarlo es contar sobre los 36 pares, no sobre las sumas.

El segundo es confundir exclusión mutua con independencia. Dos eventos que no pueden ocurrir a la vez parecen «no tener nada que ver», pero en realidad se informan mutuamente: si ocurre uno, el otro seguro no ocurre. Salvo que alguno tenga probabilidad cero, los eventos disjuntos son dependientes.

El tercero es multiplicar sin haber comprobado independencia. El producto de probabilidades solo es la probabilidad de la intersección cuando los eventos son independientes. Sin reemplazo, por ejemplo, la segunda extracción depende de la primera, y se multiplica por la probabilidad actualizada, no por la inicial.

El cuarto es sumar sin restar el solapamiento. Si una suma de probabilidades supera uno, hay un error seguro. Una probabilidad nunca puede pasar de uno, y eso funciona como alarma automática.

El quinto es la falacia del jugador, que consiste en creer que, tras una racha de cruces, la cara «está más cerca» de salir. Con lanzamientos independientes, la moneda no recuerda. Después de diez cruces seguidas, la probabilidad de cara en el siguiente lanzamiento sigue siendo un medio, si el modelo es el de una moneda honesta.

El sexto es identificar probabilidad cero con imposibilidad. En espacios continuos, elegir exactamente un número fijado de antemano tiene probabilidad cero, y sin embargo cualquier número elegido tenía esa misma probabilidad. Lo contrario también ocurre: probabilidad uno no equivale a certeza lógica.

El séptimo es tomar la frecuencia observada por la probabilidad. Diez lanzamientos con siete caras no prueban que la moneda esté cargada. La frecuencia fluctúa, y sus oscilaciones son menores solo cuando se repite muchas veces.

El octavo es ignorar el sesgo de selección. Calcular bien sobre una muestra mal elegida da una respuesta correcta a la pregunta equivocada. Antes de calcular, conviene preguntar quién entró en la muestra y quién quedó fuera.

El noveno es leer una simulación como demostración. Una simulación con una semilla concreta ofrece una estimación. Para afirmar un valor exacto hace falta el cálculo o una demostración.

El décimo es mezclar el modelo con el mundo. La probabilidad de 1/6 para cada cara es un supuesto del modelo del dado ideal. Un dado real puede apartarse de él, y ninguna fórmula lo detectará por sí sola.

## Glosario bilingüe

- **Espacio muestral / sample space**: conjunto de todos los resultados posibles de un experimento aleatorio, escrito Ω.
- **Resultado / outcome**: cada elemento del espacio muestral.
- **Evento / event**: subconjunto del espacio muestral; ocurre si el resultado pertenece a él.
- **Evento elemental / elementary event**: evento con un solo resultado.
- **Evento compuesto / compound event**: evento con varios resultados.
- **Probabilidad / probability**: número entre 0 y 1 asignado a un evento, según un modelo.
- **Equiprobabilidad / equiprobability, equally likely outcomes**: situación en que todos los resultados tienen la misma probabilidad.
- **Casos favorables y posibles / favorable and possible cases**: numerador y denominador de la definición clásica.
- **Complemento / complement**: eventos de Ω que no están en A; su probabilidad es 1 menos P(A).
- **Unión / union**: evento «A o B (o ambos)».
- **Intersección / intersection**: evento «A y B a la vez».
- **Eventos disjuntos o mutuamente excluyentes / disjoint, mutually exclusive events**: eventos sin resultados en común.
- **Independencia / independence**: P(A y B) = P(A) × P(B).
- **Independencia por pares / pairwise independence**: cada pareja de eventos es independiente.
- **Independencia mutua / mutual independence**: toda subfamilia de eventos cumple la regla del producto.
- **Partición / partition**: familia de eventos disjuntos cuya unión es Ω.
- **Probabilidad total / law of total probability**: P(A) como suma ponderada de las probabilidades de A en cada parte de una partición.
- **Axiomas de Kolmogórov / Kolmogorov axioms**: no negatividad, normalización y aditividad.
- **Aditividad numerable / countable additivity**: la probabilidad de una unión numerable de eventos disjuntos es la suma de la serie.
- **Álgebra de eventos / algebra of events**: familia de eventos cerrada bajo complemento y uniones finitas.
- **Cota de la unión / union bound**: P(unión) no supera la suma de las probabilidades individuales.
- **Desigualdades de Bonferroni / Bonferroni inequalities**: cotas obtenidas al truncar la inclusión y exclusión.
- **Con reemplazo / with replacement**: el elemento extraído se devuelve antes de la siguiente extracción.
- **Sin reemplazo / without replacement**: el elemento extraído no se devuelve.
- **Muestreo uniforme / uniform sampling**: selección en la que cada elemento tiene la misma probabilidad de ser elegido.
- **Sesgo de selección / selection bias**: distorsión que viene de cómo se eligió la muestra.
- **Casi seguro / almost sure**: evento de probabilidad 1 que no es necesariamente cierto en sentido lógico.
- **Frecuencia relativa / relative frequency**: fracción de repeticiones en que ocurrió el evento.
- **Probabilidad geométrica / geometric probability**: probabilidad como cociente de longitudes, áreas o volúmenes.
- **Contraejemplo / counterexample**: caso concreto que refuta una afirmación general.
- **Semilla / seed**: valor inicial de un generador pseudoaleatorio, que permite repetir una simulación.
- **Simulación / simulation**: estimación de una probabilidad repitiendo muchas veces un experimento generado por ordenador.

## Al terminar podrás

Al terminar el bloque deberías ser capaz de hacer lo siguiente, sin ayuda y con un ejemplo propio de cada punto.

- Describir un experimento aleatorio con su espacio muestral, decidiendo con argumentos qué resultados se consideran distintos y si son equiprobables.
- Traducir enunciados del lenguaje corriente a eventos, y distinguir «al menos uno» de «exactamente uno».
- Calcular probabilidades por casos favorables entre posibles, usando el conteo de B11 cuando enumerar no es práctico.
- Aplicar el complemento, la regla de la suma y su generalización sin contar ningún resultado dos veces.
- Comprobar si dos eventos son independientes mediante la igualdad del producto, y no por intuición.
- Diferenciar eventos excluyentes, independientes e independientes por pares, y construir ejemplos de cada caso.
- Calcular probabilidades totales a partir de una partición y comprobar que los pesos suman uno.
- Enunciar los tres axiomas de Kolmogórov y deducir de ellos el complemento y la probabilidad de la unión.
- Comparar extracciones con y sin reemplazo y explicar por qué la segunda rompe la independencia.
- Reconocer un sesgo de selección en el diseño de una muestra.
- Explicar por qué un evento de probabilidad cero puede ocurrir en un espacio continuo, y qué significa «casi seguro».
- Resolver un problema de probabilidad geométrica con áreas y longitudes.
- Construir un contraejemplo pequeño y exacto para refutar una regla falsa.
- Contrastar un cálculo exacto con una simulación reproducible, y interpretar la diferencia.
- Distinguir entre lo que dice un modelo y lo que ocurre en el mundo físico.

## El hilo entre las clases

Si quitas los nombres de las clases y miras la historia completa, el bloque cuenta una sola cosa: cómo pasar de la intuición del azar a un sistema de reglas fiable.

La historia empieza con el vocabulario. El espacio muestral dice qué puede pasar. Los eventos agrupan resultados en preguntas. La equiprobabilidad da la primera manera de responderlas: contar. Hasta ahí, todo es descripción y aritmética.

Después llegan las operaciones. El complemento, la unión y la intersección permiten combinar eventos como se combinan conjuntos. Cada operación trae su regla de cálculo, y cada regla se comprueba en la cuadrícula de los dos dados. Las ideas de independencia y exclusión mutua separan dos situaciones que parecen parecidas y son muy distintas. La probabilidad total enseña a dividir un problema en escenarios.

Con los axiomas de Kolmogórov, el bloque da un paso atrás. Las reglas que hemos ido descubriendo una por una resultan ser consecuencias de tres. Ese cambio de punto de vista tiene un premio práctico: cualquier regla nueva que alguien proponga se puede evaluar preguntando si se deduce de los axiomas.

La fase 2 usa esa base para llegar más lejos. La aditividad numerable abre la puerta a los espacios infinitos. Las cotas de Bonferroni permiten acotar sin conocer todas las intersecciones. Las extracciones con y sin reemplazo muestran la diferencia entre independencia y dependencia con un caso tangible. El muestreo muestra que un buen cálculo no arregla un mal diseño. Los eventos de probabilidad cero y la probabilidad geométrica llevan las ideas al continuo.

Las últimas clases miran la relación entre el modelo y el mundo. Los contraejemplos protegen del exceso de confianza. El azar físico recuerda que la equiprobabilidad es una hipótesis. La diferencia entre probabilidad y certeza lógica pone cada concepto en su lugar. Y la simulación contrasta todo lo anterior con el ordenador.

Este hilo prepara lo que viene después. La probabilidad condicionada y la regla de Bayes usarán la intersección y la probabilidad total. Las variables aleatorias asignarán números a los resultados. Las distribuciones, la estadística inferencial y los procesos estocásticos dependerán de los axiomas y de la independencia. Si algún punto de este bloque queda flojo, volverá a aparecer en cada uno de esos temas.

## Debates abiertos y límites

La probabilidad clásica es un punto de partida, no la última palabra, y es honesto señalar sus límites.

El primero es el problema de la equiprobabilidad. La definición clásica necesita saber que los casos son igual de probables, y a veces ese conocimiento viene de una simetría física, otras de una convención y otras de un simple hábito. Decir «los casos son equiprobables porque no tenemos razón para preferir uno» es un argumento discutible, y de hecho es un debate histórico sobre los fundamentos. Distintas elecciones de «igualmente probable» pueden llevar a respuestas diferentes, como muestra la paradoja de Bertrand en la probabilidad geométrica.

El segundo es qué significa realmente la probabilidad. Hay varias interpretaciones: la clásica (casos favorables entre posibles), la frecuentista (límite de frecuencias en repeticiones), la subjetiva (grado de creencia de una persona) y la axiomática (cualquier medida que cumpla los tres axiomas). Los axiomas de Kolmogórov son neutros: permiten trabajar con todas. Qué interpretación es la correcta para cada situación sigue siendo una discusión abierta entre estudiosos.

El tercero es la dificultad de los espacios infinitos. No siempre se puede asignar probabilidad a todos los subconjuntos de un espacio continuo, y por eso se trabaja con familias restringidas de eventos. Este bloque lo menciona, pero un tratamiento riguroso pertenece a la teoría de la medida, que queda fuera de su alcance.

El cuarto es el modelado del azar físico. Un dado ideal es un objeto matemático. Un dado real puede tener pequeñas asimetrías. Cuánta desviación importa depende del uso, y esa decisión no sale de las matemáticas. Del mismo modo, una simulación depende de un generador pseudoaleatorio, que es una fórmula determinista y no azar genuino.

El quinto es un límite de aplicación. Ni la inteligencia artificial ni la computación cuántica predicen resultados de un sorteo genuinamente aleatorio. Lo único que se puede estudiar con rigor son las probabilidades del modelo. Este programa no ofrece métodos para ganar en juegos de azar, y los ejemplos con dados, naipes o urnas existen para entender el razonamiento.

Por último, ninguna probabilidad concreta de la vida real se presume universal. Las que aparecen en regulaciones, seguros, juegos o sorteos dependen de la jurisdicción, de la fecha y del texto vigente, y deben verificarse con fuente primaria cuando importen.

## Cómo estudiar el bloque

Un plan razonable es avanzar por la secuencia y dedicar a cada clase una sesión de estudio, no necesariamente en un día. Veintiocho clases dan para varias semanas si se estudia con regularidad.

Para cada clase, sigue este ritmo. Lee primero la ficha de este documento y formula con tus palabras la pregunta de la clase. Después resuelve un ejemplo propio con un dado, una moneda o una urna. Al final, escribe el espacio muestral completo antes de calcular nada. Hacerlo parece lento y ahorra la mayoría de los errores.

Usa Python como cuaderno de comprobación. Con fracciones exactas puedes verificar un cálculo a mano. Con una simulación con semilla fija, puedes ver si el resultado se parece. Cambia la semilla y observa cuánto oscila la frecuencia.

Dos hábitos ayudan mucho. El primero es dibujar: un diagrama de Venn o una cuadrícula como la de los dos dados aclaran más que un párrafo. El segundo es buscar contraejemplos. Cuando una regla te parezca obvia, intenta romperla con el espacio muestral más pequeño que se te ocurra.

Para repasar, usa el archivo de autoevaluación del bloque. Responde primero por tu cuenta y mira la respuesta después. Si fallas una pregunta, no la corrijas solo con la solución: vuelve a la clase correspondiente y explica en voz alta dónde estuvo el fallo.

Si te atascas con el conteo, regresa a B11. Si lo que falla es el lenguaje de conjuntos, regresa a B06. Volver a un prerrequisito no es un retroceso, es parte normal del aprendizaje.

## Para dar el bloque por cerrado

Puedes considerar cerrado el bloque cuando se cumplan estas condiciones, comprobadas con honestidad.

Sabes escribir el espacio muestral de un experimento nuevo y justificar si sus resultados son equiprobables. Resuelves sin ayuda los ejemplos guiados de este documento y sabes modificarlos: cambias las cifras, rehaces el cálculo y verificas con código. Distingues con ejemplos propios entre eventos excluyentes, independientes e independientes por pares. Enuncias los tres axiomas y deduces de ellos al menos el complemento y la regla de la suma.

Además, respondes la autoevaluación con al menos el ochenta por ciento de aciertos y explicas cada respuesta, no solo la eliges. Puedes contrastar un cálculo exacto con una simulación reproducible e interpretar sus diferencias. Y reconoces los límites del modelo: sabes que la equiprobabilidad es un supuesto y que probabilidad alta no es certeza.

Una advertencia final de honestidad. Dar el bloque por cerrado en tu estudio personal no equivale a que las clases estén desarrolladas ni revisadas por una persona independiente. Esas fichas siguen pendientes de desarrollo, y ningún contenido de este programa debe considerarse «completo» hasta que haya revisión humana independiente.

## Referencias

- Kolmogórov, A. N., *Grundbegriffe der Wahrscheinlichkeitsrechnung* (1933): obra fundacional de la formulación axiomática de la probabilidad. Consulta en línea no verificada de las ediciones y traducciones disponibles.
- Laplace, P.-S., *Essai philosophique sur les probabilités* (1814): exposición clásica de la definición de probabilidad por casos favorables entre posibles. Consulta en línea no verificada de la edición concreta.
- Grinstead, C. M. y Snell, J. L., *Introduction to Probability*: texto introductorio con acceso libre según su edición. Consulta en línea no verificada.
- Blitzstein, J. K. y Hwang, J., *Introduction to Probability*: texto introductorio con muchos ejemplos y contraejemplos. Consulta en línea no verificada de la edición vigente.
- Documentación oficial de Python sobre los módulos de fracciones, de números aleatorios y de iteradores combinatorios: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B15 Pruebas combinatorias](../B15/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B17 Probabilidad condicional →](../B17/README.md)**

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
