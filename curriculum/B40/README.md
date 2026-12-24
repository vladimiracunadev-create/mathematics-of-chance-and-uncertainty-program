<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 40 — Métodos históricos y fracasos

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 231 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-231-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B39 Investigadores de deportes e hípica](../B39/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B41 Loterías: diseño →](../B41/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 40 — Métodos históricos y fracasos](../../assets/diagramas/bloques/B40.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia las promesas que no se cumplen. Durante generaciones se han ofrecido «sistemas» para vencer al azar: reglas para subir o bajar la apuesta, secuencias con nombre propio, listas de números que supuestamente «están a punto de salir». Aquí no se enseña a usarlos. Se enseña a desmontarlos con matemáticas, y a entender por qué siguen resultando tan convincentes.

Hay dos grandes familias de fracasos. La primera es matemática. Son las progresiones de apuesta, como la martingala, la de Fibonacci, la de D'Alembert y la de Labouchère. Prometen convertir un juego desfavorable en uno rentable cambiando solo el tamaño de las apuestas. El bloque explica, con cuentas que puedes comprobar, que eso es imposible: cambiar el tamaño de la apuesta cambia cómo se reparte el resultado, pero no mueve el signo de la expectativa.

La segunda familia es de razonamiento y de evidencia. Son los sesgos: el de supervivencia, la publicación selectiva, la falacia del jugador, el sesgo retrospectivo, las pruebas múltiples, la extrapolación abusiva. Aquí el fallo no está en una fórmula concreta, sino en la forma de mirar los datos. Se ve lo que sobrevivió, se oculta lo que falló y se concluye que hay un patrón donde solo hay azar con buena prensa.

Entre ambas familias hay un puente: la expectativa negativa. Si cada apuesta tiene una expectativa desfavorable, ninguna regla de decisión construida solo con apuestas pasadas puede darle la vuelta. Esa idea, con su demostración intuitiva y sus matices, recorre todo el bloque.

El bloque tiene también una dimensión ética. Una afirmación como «este método gana» no es solo un error técnico: puede causar daño real a quien la cree. Por eso se estudia cómo revisar afirmaciones de ganancias, cómo detectar publicaciones comerciales sin evidencia y cómo separar un hecho verificable de una interpretación interesada.

Una advertencia de enfoque. Aquí se explican conceptos, preguntas y métodos de análisis. No hay recomendaciones de apuesta, ni instrucciones para jugar, ni consejos financieros. Los casos son ficticios o simulados, y los datos históricos concretos (fechas, nombres, cifras de casos reales) no se afirman si no son universalmente conocidos: se deben comprobar en fuente primaria.

Una advertencia sobre el estado del trabajo. El temario de las veintitrés clases está revisado, pero todavía son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Esta guía explica lo que se estudiará en cada clase de B40, no las sustituye ni las declara terminadas.

## Por qué está en ese lugar de la ruta

B40 exige tres bloques previos: [B26](../B26/README.md), sobre procesos estocásticos; [B34](../B34/README.md), sobre decisiones y utilidad; y [B37](../B37/README.md), sobre los matemáticos de loterías. Cada uno aporta una pieza sin la cual el análisis quedaría cojo.

De los procesos estocásticos viene la idea de que el capital de alguien que apuesta repetidamente es una trayectoria aleatoria: un camino que se mueve ronda a ronda. Sin ese lenguaje, hablar de «racha», de «ruina» o de «tiempo hasta quedarse sin fondos» sería puro cuento. De las decisiones y la utilidad viene la noción de expectativa y de aversión al riesgo: saber que un resultado esperado negativo no se arregla con un truco, y que además importa cuánto duele cada pérdida, no solo cuánto vale en promedio. Del bloque sobre matemáticos de loterías viene el hábito de leer cómo se razonó históricamente sobre el azar y de distinguir una aportación genuina de una leyenda.

La razón de fondo es la que figura en la justificación del propio bloque: los métodos refutados requieren explicación matemática y análisis de daños, no instrucciones de juego. Dicho de otro modo, el bloque está colocado después de haber aprendido las herramientas, porque desmontar un sistema exige usarlas. No se puede demostrar que una martingala fracasa si no se sabe qué es una expectativa, qué es una trayectoria y qué significa que dos rondas sean independientes.

Hay además una razón de higiene intelectual. Un programa que enseña probabilidad corre el riesgo de que alguien salga de él pensando «ahora sí puedo ganar». B40 está para vacunar contra eso. Quien termina el bloque no sabe un truco más: sabe por qué los trucos no funcionan y sabe hacer las preguntas incómodas a quien los vende.

Por último, el bloque sirve de puente hacia lo que viene. Las ideas de sesgo de selección, de pruebas múltiples y de replicación se reutilizan fuera del juego: en la evaluación de fondos de inversión, de tratamientos, de algoritmos y de cualquier estudio. Aprenderlas en un terreno donde las reglas son simples es una excelente forma de entrenarse.

## Antes de empezar

Hace falta soltura con tres cosas. La primera es la expectativa: el promedio ponderado de los resultados posibles. Si una apuesta de una unidad gana otra unidad con probabilidad p y pierde la unidad con probabilidad q, la expectativa es p menos q, en unidades por apuesta. La segunda es la independencia: dos rondas son independientes cuando lo que ocurrió en una no cambia las probabilidades de la otra. La tercera es la idea de simulación: repetir muchas veces un experimento aleatorio en el ordenador para ver qué pasa en promedio y con qué dispersión.

También conviene tener claro un vocabulario mínimo. Una progresión es una regla que fija el tamaño de la próxima apuesta en función de lo ocurrido antes. Un ciclo es la secuencia de apuestas que va desde que se empieza con la apuesta base hasta que se «recupera» y se vuelve a ella. La ruina es quedarse sin capital para seguir apostando. El límite de mesa es el máximo que permite apostar el establecimiento. Todo se explicará de nuevo al aparecer, pero tener la palabra a mano ayuda.

Python se usa como cuaderno de comprobación. Los fragmentos son cortos: un generador de números aleatorios con semilla fija para que el resultado sea reproducible, bucles sencillos y alguna fracción exacta. No hace falta ser programador. Basta con leer el resultado y compararlo con el cálculo a mano.

Para fijar ideas, casi todos los ejemplos usan una ruleta europea de treinta y siete casillas (del 0 al 36) y una apuesta a color. Es un modelo habitual: dieciocho casillas ganan, dieciocho pierden y el cero hace perder. La probabilidad de ganar es dieciocho entre treinta y siete, y la de perder es diecinueve entre treinta y siete. Es un modelo didáctico. Las condiciones reales de cualquier juego dependen de la jurisdicción, del operador y del reglamento vigente, y deben consultarse en la fuente oficial; aquí solo sirven para hacer cuentas.

Un último hábito. Antes de dejarte convencer por un resultado, pregúntate siempre tres cosas: cuántas veces se probó, qué se dejó fuera y quién gana si lo creo. Esas tres preguntas son el esqueleto de todo el bloque.

## Mapa del bloque

El bloque tiene veintitrés clases repartidas en dos fases. La primera, de núcleo conceptual, tiene diez clases: las cuatro progresiones históricas (martingala, Fibonacci, D'Alembert y Labouchère) y seis ideas sobre evidencia y sesgos (supervivencia, publicación selectiva, falacia del jugador, resultados nulos, replicación y conflictos de interés). La segunda fase, de profundización y transferencia, tiene trece clases que unen todo con el análisis matemático (expectativa, límites, distribución de pérdidas), con la estadística (independencia, patrones, pruebas múltiples) y con la ética de las afirmaciones.

El diagrama siguiente muestra cómo se apoyan las ideas unas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  EX[Expectativa negativa] --> MA[Martingala]
  EX --> FI[Fibonacci]
  EX --> DA[D'Alembert]
  EX --> LA[Labouchère]
  MA --> PR[Progresiones y expectativa negativa]
  FI --> PR
  DA --> PR
  LA --> PR
  PR --> LM[Límites de capital y de mesa]
  LM --> DP[Distribución de pérdidas]
  IND[Independencia de rondas] --> GF[Falacia del jugador]
  GF --> IP[Ilusión de patrones]
  SV[Sesgo de supervivencia] --> SG[Selección de sistemas ganadores]
  PS[Publicación selectiva] --> RN[Resultados nulos]
  RN --> RE[Replicación]
  SG --> PM[Pruebas múltiples]
  PM --> RE
  RE --> CI[Conflictos de interés]
  CI --> PC[Publicaciones comerciales]
  PC --> ET[Revisión ética de afirmaciones]
  DP --> SE[Simulación de escenarios negativos]
```

Observa que el mapa tiene dos columnas vertebrales. La de la izquierda es matemática y va de la expectativa negativa a la distribución de pérdidas. La de la derecha es de evidencia y va del sesgo de supervivencia a la revisión ética. Se juntan al final: una simulación honesta de escenarios negativos es, en el fondo, un ejercicio de ética.

La primera figura es la columna matemática hecha imagen. Muestra qué ocurre con el tamaño de la apuesta cuando se dobla tras cada derrota. Las barras crecen como una potencia de dos y la última ya no cabe en un capital de mil unidades. La figura no está a escala lineal, porque una barra de 512 unidades aplastaría a la de una; sirve para ver la forma del crecimiento, no para medir.

![Barras con la apuesta necesaria tras cero a nueve derrotas seguidas al doblar cada vez](../../assets/diagrams/B40/01-apuesta-que-se-duplica.svg)

La segunda figura es la columna de evidencia. Es un embudo: se prueban mil sistemas sin ventaja real, unos pocos acaban acertando una racha larga por pura casualidad y solo se anuncia uno. A la derecha se resume el cálculo de las pruebas múltiples, que veremos con detalle en los ejemplos. Lo importante de la imagen es lo que no se ve en el anuncio: el resto del embudo.

![Embudo de la selección: mil sistemas probados, los pocos que acertaron por casualidad y el único que se anuncia](../../assets/diagrams/B40/02-embudo-de-seleccion.svg)

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B40-C01 — Martingala](B40-C01.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C03 — Fibonacci](B40-C03.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C05 — D Alembert](B40-C05.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C07 — Labouchère](B40-C07.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C09 — Sesgo de supervivencia](B40-C09.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C11 — Publicación selectiva](B40-C11.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C13 — Falacia del jugador](B40-C13.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C15 — Resultados nulos](B40-C15.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C17 — Replicación](B40-C17.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C19 — Conflictos de interés](B40-C19.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C21 — Progresiones y expectativa negativa](B40-C21.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C22 — Martingalas matemáticas frente a sistema histórico](B40-C22.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C23 — Límites de capital y de mesa](B40-C23.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C24 — Distribución de pérdidas acumuladas](B40-C24.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C25 — Estrategias con sesgo retrospectivo](B40-C25.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C26 — Prueba de independencia de rondas](B40-C26.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C27 — Ilusión de patrones en secuencias](B40-C27.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C28 — Sesgo de selección de sistemas ganadores](B40-C28.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C29 — Falacias de extrapolación](B40-C29.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C30 — Pruebas múltiples de estrategias](B40-C30.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C31 — Publicaciones comerciales sin evidencia](B40-C31.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C32 — Simulación de escenarios negativos](B40-C32.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
| [B40-C33 — Revisión ética de afirmaciones de ganancias](B40-C33.md) | 📝 ficha (por desarrollar) | B26, B34, B37 |
<!-- clases:fin -->

## Clase por clase

Cada descripción responde a cinco cosas: qué pregunta contesta la clase, su idea central, un ejemplo breve, qué suele costar y con qué otras clases conecta. Recuerda que todas estas clases son fichas por desarrollar: aquí se describe lo que se estudiará, no un contenido ya redactado.

### B40-C01 — Martingala

La pregunta es si doblar la apuesta tras cada pérdida garantiza ganar al final. La idea central: sí garantiza una pequeña ganancia en cada ciclo cuando el ciclo termina bien, pero exige un capital que crece como una potencia de dos y no cambia la expectativa. Cada apuesta sigue teniendo expectativa negativa, y la suma de apuestas con expectativa negativa tiene expectativa negativa.

Un ejemplo breve: se apuesta una unidad a color. Tras tres derrotas seguidas se han perdido siete unidades y la siguiente apuesta es de ocho. Si esa gana, se recuperan las siete y queda una de beneficio. Parece un negocio redondo, hasta que se calcula cuántas derrotas seguidas caben en el capital. Lo que más cuesta es sentir que una racha larga de derrotas es rara, porque lo es en un ciclo, pero con muchos ciclos deja de serlo. Conecta con Límites de capital y de mesa y con Distribución de pérdidas acumuladas.

### B40-C03 — Fibonacci

La pregunta es si usar una progresión más suave que doblar evita el problema. En la versión que se estudia, las apuestas siguen la sucesión de Fibonacci: uno, uno, dos, tres, cinco, ocho, trece. Tras perder se avanza un paso; tras ganar se retroceden dos. La idea central es que crece más despacio que doblar, pero igualmente sin tope, y que su comodidad es solo aparente.

Un ejemplo breve: tras diez derrotas seguidas se han perdido ciento cuarenta y tres unidades, porque uno más uno más dos y así hasta cincuenta y cinco suman eso. La apuesta siguiente sería de ochenta y nueve. Crece más lento que una martingala, pero crece. Lo que cuesta es entender que «más lento» no es «a salvo»: sigue sin existir ninguna regla de tamaño que cambie el signo de la expectativa. Conecta con Martingala, por contraste, y con Progresiones y expectativa negativa.

### B40-C05 — D Alembert

La pregunta es si una progresión «equilibrada», que sube una unidad tras perder y baja una tras ganar, es más segura. Su nombre recuerda al matemático francés, pero no hace falta creer que él la propusiera: el origen concreto debe verificarse con fuente primaria. La idea central es que el sistema parece prudente porque los saltos son pequeños, y esa apariencia de prudencia es justo lo que la hace atractiva.

Un ejemplo breve: se parte de una unidad. Se pierde, y se pasa a dos. Se pierde otra vez, y se pasa a tres. Se gana, y se baja a dos. Las apuestas oscilan, y quien las sigue siente que «se compensa». Lo que cuesta es ver que compensar el número de victorias y derrotas no compensa el dinero cuando la probabilidad de ganar es menor que un medio. Conecta con Falacia del jugador, porque comparte con ella la creencia en que el azar «equilibra».

### B40-C07 — Labouchère

La pregunta es si un plan escrito con anticipación, que reparte el objetivo de ganancia en una lista de números, protege contra la mala racha. En esta progresión se escribe una lista, la apuesta es la suma de los extremos, y la lista se acorta cuando se gana y se alarga cuando se pierde. La idea central es que el plan fija un beneficio objetivo, la suma de la lista, pero no la probabilidad de alcanzarlo antes de quedarse sin capital.

Un ejemplo breve: con la lista uno, dos, tres, la primera apuesta es cuatro. Si se pierde, la lista pasa a uno, dos, tres, cuatro y la siguiente apuesta es cinco. Si ahora se ganan dos rondas seguidas, la lista queda vacía y el resultado neto es de seis unidades, que es justo la suma inicial. Lo que cuesta es notar que la lista se alarga en las malas rachas, y por tanto la apuesta crece cuando más duele. Conecta con Martingala y con Límites de capital y de mesa.

### B40-C09 — Sesgo de supervivencia

La pregunta es qué conclusión sacamos cuando solo vemos lo que no desapareció. La idea central: si la observación está filtrada por «seguir existiendo», el promedio de lo visible no representa al conjunto. Quien solo conoce a los que acertaron cree que acertar es lo normal.

Un ejemplo breve: mil personas ficticias lanzan una moneda justa diez veces y cada una anota sus aciertos. La probabilidad de acertar las diez es una entre mil veinticuatro, así que esperamos casi una persona con diez aciertos, y es muy posible que haya al menos una. Esa persona parece tener un don, y las novecientas noventa y nueve restantes no cuentan en el relato. Lo que cuesta es acordarse de preguntar por los ausentes. Conecta con Sesgo de selección de sistemas ganadores y con Publicación selectiva.

### B40-C11 — Publicación selectiva

La pregunta es qué pasa cuando se difunden solo los resultados favorables. La idea central: aunque cada resultado publicado sea verdadero, el conjunto de lo publicado puede dar una imagen falsa si se dejaron fuera los que no salieron bien. Es el mismo mecanismo de la supervivencia, pero aplicado a informes, estudios y anuncios.

Un ejemplo breve: una empresa ficticia prueba veinte variantes de un sistema, y presenta solo la que tuvo mejor resultado, sin decir que probó veinte. El resultado presentado es real, y su interpretación es engañosa. Lo que cuesta es que el engaño no requiere mentir: basta con callar. Conecta con Resultados nulos y con Pruebas múltiples de estrategias, porque ambas explican cuánto se infla lo publicado respecto de lo que ocurrió.

### B40-C13 — Falacia del jugador

La pregunta es si, tras una racha, el próximo resultado está «obligado» a cambiar. La idea central: en rondas independientes el azar no tiene memoria, y por tanto la probabilidad de la siguiente ronda no depende de las anteriores. La creencia contraria se llama falacia del jugador.

Un ejemplo breve: se simularon dos millones de lanzamientos de una moneda justa y se miró qué ocurría justo después de cinco caras seguidas. Hubo 62.387 casos y en el cincuenta por ciento de ellos, casi exactamente, salió cara otra vez. La proporción observada fue de 0,5007. Lo que cuesta es que la intuición pide compensación, y la ley de los grandes números no la ofrece: promedia, no corrige. Conecta con Prueba de independencia de rondas y con D'Alembert.

### B40-C15 — Resultados nulos

La pregunta es qué valor tiene un estudio que concluye «no hay efecto». La idea central: un resultado nulo es información, no un fracaso. Si solo se publican los hallazgos llamativos, la literatura sobre cualquier sistema parecerá favorable aunque no haya nada.

Un ejemplo breve: cien equipos prueban de forma independiente un método sin ventaja real. Con un umbral del cinco por ciento, cabe esperar unos cinco que «encuentren algo». Si solo esos cinco publican, el lector ve cinco éxitos y ningún fracaso. Lo que cuesta es aceptar que «no pasó nada» sea una conclusión legítima, porque casi nadie aplaude un resultado nulo. Conecta con Publicación selectiva y con Replicación.

### B40-C17 — Replicación

La pregunta es cómo sabemos que un resultado no fue un golpe de suerte. La idea central: un hallazgo es más creíble cuando otra persona, con datos nuevos y el mismo método declarado de antemano, llega a lo mismo. Replicar es repetir la prueba en condiciones que podrían haberla refutado.

Un ejemplo breve: un sistema muestra ganancia en una simulación de mil rondas. Se declara su regla por escrito, se genera una simulación nueva con otra semilla y se vuelve a evaluar. Si la ventaja desaparece, probablemente era un artefacto de la primera muestra. Lo que cuesta es resistir la tentación de ajustar la regla después de ver el segundo resultado, porque eso lo convierte en otra prueba más. Conecta con Resultados nulos y con Estrategias con sesgo retrospectivo.

### B40-C19 — Conflictos de interés

La pregunta es quién gana si una afirmación se cree. La idea central: un conflicto de interés no vuelve falsa una afirmación, pero obliga a pedir más evidencia y a mirar cómo se obtuvo. No se trata de acusar, sino de contabilizar incentivos.

Un ejemplo breve: alguien vende un curso que promete un método ganador. Si el método funcionara, vender el curso sería la peor decisión económica, porque compartiría su ventaja con todos. Ese razonamiento no demuestra nada por sí solo, pero obliga a pedir pruebas independientes. Lo que cuesta es distinguir entre desconfiar con método y desconfiar por reflejo. Conecta con Publicaciones comerciales sin evidencia y con Revisión ética de afirmaciones de ganancias.

### B40-C21 — Progresiones y expectativa negativa

La pregunta es si alguna progresión puede cambiar el signo de la expectativa. La idea central: no, y se puede explicar sin fórmulas difíciles. La ganancia total es la suma de lo que se gana o pierde en cada apuesta, y cada apuesta tiene expectativa negativa. Cambiar el tamaño de la apuesta ponderando esas expectativas con números positivos no puede dar un total positivo.

Un ejemplo breve: en la ruleta europea, apostar una unidad a color tiene expectativa de menos 1/37, unas 0,027 unidades. Si se aposta ocho, la expectativa es ocho veces esa cifra, también negativa. Lo que cuesta es ver que una progresión puede producir muchas victorias pequeñas, y que eso se confunde con una expectativa positiva. Resume y cierra las cuatro clases de progresiones anteriores.

### B40-C22 — Martingalas matemáticas frente a sistema histórico

La pregunta es por qué la palabra «martingala» significa cosas distintas. En probabilidad, una martingala es un proceso cuyo valor esperado futuro, dado el pasado, es igual al valor presente: describe un juego justo. El sistema histórico de doblar apuestas lleva el mismo nombre, pero es otra cosa. La idea central es separar el concepto matemático del truco de apuestas.

Un ejemplo breve: en un juego justo, el capital es una martingala, y ningún plan de apuestas permitido, con capital finito, cambia su valor esperado. En un juego con ventaja de la casa, el capital deja de ser martingala y pasa a tener tendencia a la baja. Lo que cuesta es no mezclar los dos significados, porque comparten palabra y a veces se usan para dar apariencia de rigor. Conecta con B26 y con Martingala.

### B40-C23 — Límites de capital y de mesa

La pregunta es qué pasa cuando el sistema choca con un tope. Hay dos topes. El de capital: nadie tiene fondos infinitos. El de mesa: el establecimiento limita la apuesta máxima. La idea central es que los topes son justo lo que impide la secuencia que el sistema necesita para «recuperar».

Un ejemplo breve: con un capital de 1.000 unidades, nueve derrotas seguidas dejan perdidas 511 y exigen una apuesta de 512, lo que suma 1.023, más que el capital. Si además la mesa limitara la apuesta a 500, tampoco se podría. Lo que cuesta es que el tope aparece muy rara vez, y por eso parece ignorable. Conecta con Martingala y con Distribución de pérdidas acumuladas.

### B40-C24 — Distribución de pérdidas acumuladas

La pregunta es cómo se reparten los resultados finales, no solo su promedio. La idea central: dos sistemas con la misma expectativa pueden tener formas muy distintas. Una progresión típica produce muchas pequeñas ganancias y unas pocas pérdidas enormes, de modo que la mediana puede ser positiva aunque el promedio sea negativo.

Un ejemplo breve: tras cien rondas de una unidad a color con probabilidad de ganar de dieciocho entre treinta y siete, el resultado esperado es de unas menos 2,7 unidades, y en la simulación el 57 % de los jugadores termina por debajo de cero. Lo que cuesta es leer un histograma con una cola larga. Conecta con Simulación de escenarios negativos y con B26.

### B40-C25 — Estrategias con sesgo retrospectivo

La pregunta es qué ocurre cuando una regla se ajusta mirando datos que ya ocurrieron. La idea central: con suficientes parámetros se puede ajustar una regla que «habría ganado» en el pasado, sin que eso diga nada sobre el futuro. El pasado ya está escrito y la regla se hizo a su medida.

Un ejemplo breve: se tiene una secuencia de mil resultados aleatorios y se prueban cientos de reglas hasta encontrar una que habría ganado. Esa regla no tiene poder predictivo: sobre una secuencia nueva rendirá como cualquier otra. Lo que cuesta es notar la diferencia entre ajustar y predecir. Conecta con Replicación y con Pruebas múltiples de estrategias.

### B40-C26 — Prueba de independencia de rondas

La pregunta es cómo comprobar con datos si una ronda influye en la siguiente. La idea central: se comparan las frecuencias observadas con las que cabría esperar si fueran independientes, y se mide si la diferencia es mayor que la que produciría el azar por sí solo.

Un ejemplo breve: en una secuencia simulada de mil lanzamientos, la correlación entre un resultado y el siguiente fue de 0,049. Para esa longitud, la variación típica del azar es de unos 0,032, así que 0,049 está dentro de lo esperable. Lo que cuesta es entender que «no rechazar la independencia» no es lo mismo que demostrarla. Conecta con Falacia del jugador y con Ilusión de patrones en secuencias.

### B40-C27 — Ilusión de patrones en secuencias

La pregunta es por qué vemos orden donde no lo hay. La idea central: las secuencias aleatorias tienen rachas más largas de lo que nuestra intuición espera, y por eso una secuencia «demasiado regular» es en realidad la sospechosa.

Un ejemplo breve: en cien lanzamientos de una moneda justa, la probabilidad de que aparezca una racha de seis o más resultados iguales seguidos, sean caras o cruces, es de 0,807, es decir, más de cuatro de cada cinco secuencias. Quien la ve cree que hay algo raro, y no lo hay. Lo que cuesta es abandonar la idea de que aleatorio significa alternado. Conecta con Falacia del jugador y con Prueba de independencia de rondas.

### B40-C28 — Sesgo de selección de sistemas ganadores

La pregunta es por qué los sistemas que conocemos suelen «ganar». La idea central: nos llegan los que sobrevivieron al filtrado, y el filtrado no es neutral. Entre muchos sistemas sin ventaja, algunos tendrán un buen historial por casualidad, y son esos los que se promocionan.

Un ejemplo breve: se prueban cincuenta sistemas sin ventaja durante treinta rondas. En promedio, el mejor acierta unas veintiuna veces, aunque cada sistema acertaría quince. Si solo se muestra el mejor, parece extraordinario. Lo que cuesta es que el mejor existe de verdad, y es real que acertó. Conecta con Sesgo de supervivencia y con Pruebas múltiples.

### B40-C29 — Falacias de extrapolación

La pregunta es cuándo es legítimo estirar lo observado más allá de donde se observó. La idea central: una tendencia o un promedio válidos en un rango no tienen por qué serlo fuera de él, y menos aún si hay topes, cambios de régimen o colas largas.

Un ejemplo breve: una simulación corta con pocos ciclos muestra una ganancia constante de una unidad por ciclo. Extrapolarla a miles de ciclos ignora que la rara pérdida enorme todavía no ha aparecido. Lo que cuesta es que la extrapolación parece natural, casi una lectura directa de la gráfica. Conecta con Límites de capital y de mesa y con Simulación de escenarios negativos.

### B40-C30 — Pruebas múltiples de estrategias

La pregunta es cómo cambia la evidencia cuando se prueban muchas ideas. La idea central: cada prueba adicional da otra oportunidad de un falso positivo. Con un umbral del cinco por ciento y cien pruebas, se esperan cinco falsos positivos, y la probabilidad de al menos uno es de 0,994.

Un ejemplo breve: con cien pruebas, un umbral corregido de 0,05 entre 100, es decir 0,0005, deja la probabilidad de no tener ningún falso positivo en 0,951. Lo que cuesta es que la corrección parece excesiva hasta que se hace la cuenta. Conecta con Sesgo de selección de sistemas ganadores y con Replicación.

### B40-C31 — Publicaciones comerciales sin evidencia

La pregunta es qué debe tener una publicación para merecer crédito. La idea central: no basta con que suene técnica. Una afirmación creíble declara el método, los datos, el número de intentos, el periodo y los resultados desfavorables, y permite que un tercero repita el análisis.

Un ejemplo breve: un folleto ficticio promete «resultados comprobados» sin decir cuántas rondas, qué capital ni qué se dejó fuera. Se puede aplicar una lista de comprobación y comprobar que fallan cinco de seis criterios. Lo que cuesta es que el folleto está bien escrito y usa vocabulario matemático. Conecta con Conflictos de interés y con Revisión ética de afirmaciones de ganancias.

### B40-C32 — Simulación de escenarios negativos

La pregunta es cómo imaginar lo peor sin ser catastrofista. La idea central: una simulación honesta no muestra solo el caso medio, sino la cola. Se estudian los percentiles bajos, el tiempo hasta la ruina y la fracción de trayectorias que no pueden continuar.

Un ejemplo breve: con una martingala, un capital de 1.000, un límite de mesa de 500 y quinientas rondas, en la simulación el 45 % de las trayectorias termina sin poder seguir el plan, y el capital medio final fue de unas 952 unidades. Lo que cuesta es resistirse a mirar solo el promedio. Conecta con Distribución de pérdidas acumuladas y con Falacias de extrapolación.

### B40-C33 — Revisión ética de afirmaciones de ganancias

La pregunta es cómo se evalúa, con criterio y con respeto, una promesa de ganancia. La idea central: una afirmación es éticamente defendible si es veraz, verificable y proporcionada al riesgo. Revisar no es denunciar; es preguntar qué evidencia hay y qué daño podría causar si resultara falsa.

Un ejemplo breve: ante la frase «gana siempre con este método», se pregunta por el denominador (cuántos lo probaron), por el periodo, por el capital, por los casos fallidos y por quién se beneficia. Lo que cuesta es hacerlo sin dar consejo personalizado: la clase enseña un método de revisión, no un veredicto sobre casos reales. Cierra el bloque y conecta con todas las clases anteriores, especialmente con Conflictos de interés.

## Conceptos clave paso a paso

### La expectativa negativa, explicada sin fórmulas difíciles

Imagina que cada apuesta es una pequeña tienda donde, en promedio, pagas un poco más de lo que recibes. En la ruleta europea de nuestro modelo, apostar una unidad a color gana una unidad con probabilidad 18/37 y pierde una unidad con probabilidad 19/37. La expectativa es la ganancia posible por su probabilidad, sumada: 18/37 por 1, más 19/37 por menos 1, es decir menos 1/37. Eso son unas 0,027 unidades perdidas por cada unidad apostada.

Fíjate en el detalle clave: se pierde una fracción de lo apostado, no una cantidad fija. Si apuestas ocho unidades, la pérdida esperada es ocho veces mayor. El tamaño de la apuesta funciona como un multiplicador. Un multiplicador positivo no cambia el signo de un número negativo.

Eso lleva a la regla general de este bloque. El resultado total de cualquier plan de apuestas es la suma de los resultados de cada apuesta. Si el plan decide el tamaño de cada apuesta mirando solo lo que ya ocurrió, no mira el futuro, y la expectativa de cada apuesta sigue siendo la misma. La expectativa del total es entonces la suma de números negativos multiplicados por tamaños positivos: negativa. Hay matices técnicos sobre cuándo y cómo se detiene el plan, y los veremos al hablar de los topes, pero la idea es esta.

### Ganar a menudo no es ganar en promedio

La confusión más profunda del bloque es mezclar frecuencia de victorias con valor esperado. Una progresión puede producir una ganancia en la gran mayoría de los ciclos y aun así tener expectativa negativa. El truco es que concentra las pérdidas en pocos episodios muy grandes.

Piensa en alguien que cobra una moneda cada día, y un día de cada mil paga una factura enorme. La mayoría de los días termina con una moneda más. Si la factura es lo bastante grande, el promedio es negativo. Cuando se mira la vida de un sistema por días sueltos, se ve la moneda; cuando se mira el total, se ve la factura.

La palabra que describe esto es asimetría. La distribución de resultados no es simétrica: muchas ganancias chicas a un lado, pocas pérdidas enormes al otro. En una distribución así, la mediana y la media pueden estar en lados opuestos del cero. Por eso este bloque insiste tanto en estudiar la forma de la distribución, y no solo un promedio.

### La martingala: el mecanismo, la suma y el tope

La regla de doblar tras cada derrota funciona así. Se apuesta una unidad. Si se gana, se cobra una unidad y se empieza de nuevo. Si se pierde, se apuesta dos. Si se pierde otra vez, cuatro. Tras k derrotas seguidas el total perdido es 1 más 2 más 4 y así hasta 2 elevado a k−1, que suma 2 elevado a k, menos 1. La apuesta siguiente es 2 elevado a k. Si esa gana, se cobra 2 elevado a k, y el balance del ciclo es 2^k menos (2^k − 1), igual a 1.

La demostración del 1 final es un pequeño ejercicio de series. La suma de las potencias de dos desde 1 hasta 2^(k−1) es 2^k − 1, porque cada potencia de dos es una más que la suma de todas las anteriores. Es una identidad que se comprueba con las manos: 1, 1+2=3, 1+2+4=7, 1+2+4+8=15. Siempre una menos que la siguiente potencia.

Hasta aquí parece magia. La parte que falta es el tope. Quien tiene un capital C solo puede aguantar un número finito de derrotas seguidas. Si ese número es n, el ciclo termina bien con probabilidad 1 menos q elevado a n, donde q es la probabilidad de perder una ronda. Y termina mal, con una pérdida de 2^n − 1 unidades, con probabilidad q elevado a n.

Con n = 7 y q = 19/37, la probabilidad de un ciclo malo es de 0,0094 y la pérdida es de 127 unidades. El ciclo bueno gana una unidad con probabilidad de 0,9906. El balance esperado del ciclo es 0,9906 menos 0,0094 por 127, que da unas menos 0,205 unidades. Negativo, como anuncia la regla general. Se cobra una unidad casi siempre y se paga una factura grande casi nunca, y el producto sale en contra.

Un matiz importante: si el juego fuera justo (probabilidad de ganar de un medio), la expectativa del ciclo sería exactamente cero. La martingala no crea ventaja ni siquiera ahí. Solo la reparte de otra forma.

### Fibonacci, D'Alembert y Labouchère: lo que cambia y lo que no

Las otras progresiones cambian la receta, no el resultado. La de Fibonacci usa la sucesión en la que cada término es la suma de los dos anteriores: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55. Tras diez derrotas el total perdido es 143 y la siguiente apuesta es 89. Crece más despacio que la potencia de dos, y por eso el capital aguanta más derrotas seguidas. Pero crece. Y cuando se gana, el sistema retrocede dos pasos, no todos, de modo que no siempre «recupera» lo perdido: una victoria no limpia la cuenta.

La de D'Alembert sube una unidad tras una derrota y baja una tras una victoria. Se apoya en una intuición: si hay tantas victorias como derrotas, la suma de los ajustes se anula y queda ganancia. Esa intuición necesita una probabilidad de ganar de un medio. Con probabilidad menor, hay más derrotas que victorias, y la apuesta se queda más tiempo en niveles altos. Además, cuando las derrotas se agrupan, la apuesta sube justo en ese tramo.

La de Labouchère reparte el objetivo en una lista. Con la lista 1, 2, 3 el objetivo es 6 unidades. Se apuesta la suma de los extremos, 4. Si se gana, se tachan los extremos. Si se pierde, la cantidad perdida se añade al final de la lista. Lo comprobamos con un recorrido: se pierde 4 (lista 1, 2, 3, 4), se gana 5 (lista 2, 3), se gana 5 (lista vacía). Balance: menos 4, más 5, más 5, que da 6. Es exactamente la suma inicial. El plan cumple su objetivo cuando llega al final. Cuando no llega, la lista está larga y las apuestas son grandes.

Las tres tienen la misma estructura: un mecanismo que garantiza un beneficio pequeño en el caso favorable y que, a cambio, expone a una pérdida creciente en el desfavorable. Lo que cambia es la velocidad con que crece la exposición. Ninguna cambia el signo.

### Límites de capital y de mesa

Un plan de apuestas sin límites es un objeto matemático, no un plan real. Dos límites lo convierten en real. El primero es el capital, que es finito. El segundo es el límite de mesa, un máximo de apuesta fijado por quien ofrece el juego, que puede variar según el lugar y el momento y que debe consultarse en el reglamento vigente.

Lo importante es entender por qué los límites son inevitables y no un detalle. Un sistema que necesita apuestas arbitrariamente grandes para funcionar es un sistema cuya promesa depende de algo que no existe. Se puede decir con precisión: el beneficio de uno por ciclo es válido solo si el ciclo puede continuar. Y que pueda continuar depende de un límite que se alcanza con probabilidad pequeña pero no cero.

Con un capital de 1.000 y la regla de doblar, tras nueve derrotas seguidas se han perdido 511 y la siguiente apuesta es 512. Juntas suman 1.023. No se puede. Con un límite de mesa de 500, tampoco. La probabilidad de nueve derrotas seguidas con q = 19/37 es de unas 0,0025, pero el ciclo se repite muchas veces.

### Independencia y falacia del jugador

Dos rondas son independientes si el resultado de una no altera la probabilidad de la otra. En una moneda o una ruleta ideal, así es. Entonces, tras cinco caras seguidas, la probabilidad de cara en el lanzamiento siguiente sigue siendo un medio. La moneda no recuerda.

La falacia del jugador es creer que sí. Tiene dos caras, curiosamente opuestas. En una, se cree que tras una racha «toca» el cambio. En otra, se cree que la racha va a seguir porque «está caliente». Ambas parten del error de pensar que el pasado empuja al futuro.

¿Y la ley de los grandes números, que dice que a largo plazo la frecuencia se acerca a la probabilidad? No contradice nada. Esa ley dice que las frecuencias se estabilizan porque las desviaciones iniciales se diluyen entre muchos lanzamientos, no porque se compensen. Si tras cien lanzamientos hay diez caras de más, tras diez mil esas diez caras siguen ahí, pero pesan mucho menos en el porcentaje.

### Rachas: lo aleatorio se ve menos aleatorio de lo que es

Una secuencia aleatoria tiene rachas. Es una consecuencia directa de la independencia: no hay ningún mecanismo que corte una racha. Lo sorprendente es su longitud. En cien lanzamientos de moneda justa, la probabilidad de ver al menos una racha de seis resultados iguales seguidos, de cualquiera de los dos lados, es de 0,807; la de siete es de 0,542 y la de ocho es de 0,315. Estos números se calculan con un pequeño programa que lleva la cuenta de la racha actual, y se comprueban con una simulación.

La lección es doble. Por un lado, ver una racha larga no es prueba de nada. Por otro, una secuencia sin rachas largas es sospechosa, porque suele ser señal de que alguien la escribió a mano intentando que «parezca» aleatoria.

### Sesgos de selección: el filtro invisible

Todo el segundo grupo de clases gira alrededor de un mismo esquema. Hay un conjunto grande de intentos. Un filtro, a veces natural y a veces deliberado, deja pasar solo los que tienen buena pinta. El público ve lo filtrado y razona como si fuera el conjunto completo. La conclusión es falsa sin que nadie haya mentido en ninguna frase.

El filtro puede tomar nombres distintos. Si el filtro es que el sistema siga existiendo, es sesgo de supervivencia. Si es que el autor decide publicar solo lo favorable, es publicación selectiva. Si es que de entre muchas reglas se elige la que mejor ajustó los datos pasados, es sesgo retrospectivo. Si es que se hacen muchas pruebas y se informa solo de la significativa, son pruebas múltiples. El remedio es siempre el mismo: pedir el denominador, es decir, cuántos intentos hubo y qué pasó con los demás.

### Replicar: la prueba de fuego

Un resultado que sobrevive a una réplica honesta vale mucho más. «Honesta» significa que la regla se fijó antes de mirar los datos nuevos y que los datos nuevos no se usaron para retocarla. Si se retoca, la réplica deja de ser una prueba y pasa a ser otra ronda de ajuste.

Replicar también incluye conservar los resultados nulos. Cuando una réplica no confirma el hallazgo, no es un fracaso del replicador: es información valiosa sobre el hallazgo. Un sistema de evidencia sano publica ambos resultados.

### Evaluar una afirmación de ganancias

Cuando alguien afirma que un método gana, el análisis se organiza con una lista corta de preguntas. ¿Qué dice exactamente el método y puede escribirse como una regla sin ambigüedad? ¿Con qué datos se evaluó, y eran independientes de los usados para diseñarlo? ¿Cuántos métodos se probaron antes de este? ¿Qué periodo, qué capital y qué límites se supusieron? ¿Qué resultados desfavorables se omiten? ¿Quién se beneficia si la gente lo cree? Una afirmación que no resiste esas seis preguntas no está probada, aunque tampoco esté refutada: está simplemente sin evidencia.

Observa que el método no consiste en probar que el autor miente. Consiste en comprobar si la afirmación dice lo bastante como para poder ser verificada. Una afirmación que no puede verificarse es una promesa, no un resultado.

## Ejemplos guiados

Todos los casos usan datos ficticios o simulados. Las cifras se obtuvieron ejecutando el código que se muestra, con las semillas indicadas, y por eso pueden reproducirse. Una semilla es un número que fija la secuencia de números pseudoaleatorios: con la misma, sale lo mismo.

### Ejemplo 1: el balance exacto de un ciclo de martingala con tope

**Enunciado.** Se sigue la regla de doblar tras cada derrota en una ruleta europea, apostando a color. El capital permite siete derrotas seguidas como máximo. ¿Cuál es el balance esperado de un ciclo?

**Paso 1: las probabilidades de una ronda.** Ganar tiene probabilidad de 18/37 y perder de 19/37, porque el cero hace perder.

**Paso 2: el ciclo malo.** El ciclo termina mal si hay siete derrotas seguidas. Su probabilidad es (19/37) elevado a 7, que es 0,009416. En ese caso se han perdido 1 + 2 + 4 + 8 + 16 + 32 + 64 = 127 unidades.

**Paso 3: el ciclo bueno.** Si no hay siete derrotas seguidas, hay una victoria antes, y el ciclo gana exactamente 1 unidad. Su probabilidad es 1 menos 0,009416, es decir, 0,990584.

**Paso 4: la expectativa.** Se multiplica cada resultado por su probabilidad: 0,990584 por 1, menos 0,009416 por 127. Eso da menos 0,2052 unidades por ciclo.

```python
from fractions import Fraction
q = Fraction(19, 37)
n = 7
malo = q ** n
print(float(malo))                              # 0.009415928...
print(float((1 - malo) * 1 - malo * (2**n - 1)))  # -0.205238...
```

**Lectura.** En unos 106 ciclos se espera un desastre (1 entre 0,009416), y entre desastres se acumulan unas 105 monedas de beneficio. Una sola derrota de 127 cancela más de lo que ganaron más de cien ciclos. Se observa también lo que predecía la regla general: el signo es negativo. Y se verifica con exactitud usando fracciones, sin errores de redondeo.

### Ejemplo 2: la simulación completa, con capital y límite de mesa

**Enunciado.** Se simulan 20.000 trayectorias de una martingala con capital de 1.000 unidades, un límite de mesa de 500 y hasta 500 rondas. Se quiere conocer el saldo final medio y cuántas trayectorias no pueden continuar el plan.

**Paso 1: la regla.** Se empieza con una unidad. Tras perder se dobla. Tras ganar se vuelve a una unidad. El plan se detiene si la apuesta necesaria supera el saldo o el límite de mesa.

**Paso 2: el código.**

```python
import random

def martingala(capital, limite_mesa, rondas, p_ganar, rng):
    saldo, apuesta = capital, 1
    for _ in range(rondas):
        if apuesta > saldo or apuesta > limite_mesa:
            return saldo, True          # el plan se rompe
        saldo -= apuesta
        if rng.random() < p_ganar:
            saldo += 2 * apuesta
            apuesta = 1
        else:
            apuesta *= 2
    return saldo, False

rng = random.Random(40)
res = [martingala(1000, 500, 500, 18/37, rng) for _ in range(20000)]
print(sum(s for s, _ in res) / len(res))   # 951.64
print(sum(b for _, b in res) / len(res))   # 0.4495
```

**Paso 3: los resultados.** El saldo final medio fue de 951,6 unidades, es decir, unas 48 menos que el capital inicial. Y el 44,95 % de las trayectorias llegó a un punto en el que la apuesta necesaria ya no cabía.

**Paso 4: la lectura.** El promedio es negativo, de acuerdo con la teoría. Pero hay un dato más fino: en esa simulación el 54,8 % de las trayectorias terminó con más saldo que al inicio. Es decir, la mayoría «ganó», y el promedio sigue siendo negativo. Esa es la asimetría de la que hablábamos: muchas ganancias chicas y unas cuantas pérdidas enormes.

**Paso 5: con una moneda justa.** Si se repite con probabilidad de ganar de 0,5, el saldo medio es de unas 1.000,2 unidades, prácticamente igual al capital. La diferencia con el caso anterior es la expectativa negativa. Y aun así el 38 % de las trayectorias termina rota por el tope. Doblar no mejora un juego justo, solo lo vuelve más peligroso.

### Ejemplo 3: el embudo de mil sistemas

**Enunciado.** Mil personas ficticias lanzan una moneda justa diez veces cada una, anotando si «acertaron» una predicción. ¿Cuántas acertarán las diez? ¿Cuál es la probabilidad de que haya alguna?

**Paso 1: un solo sistema.** Acertar las diez cuando cada una tiene probabilidad de un medio es (1/2) elevado a 10, es decir 1/1.024, unas 0,00098.

**Paso 2: mil sistemas.** El número esperado de sistemas con diez aciertos es 1.000 dividido entre 1.024, o sea, 0,977. Casi uno.

**Paso 3: probabilidad de que exista al menos uno.** La probabilidad de que ninguno lo logre es (1 − 1/1.024) elevado a 1.000. La complementaria es de 0,6236. Es decir, en casi dos de cada tres repeticiones del experimento habría un «prodigio».

```python
p = 1 / 1024
print(1000 * p)                 # 0.9765625
print(1 - (1 - p) ** 1000)      # 0.6236...
```

**Lectura.** Quien presenta a ese ganador y calla los 999 restantes no miente en ningún dato, y engaña igualmente. La pregunta que desmonta el truco es «¿cuántos se probaron?». Es justo el embudo de la segunda figura.

### Ejemplo 4: cien pruebas con un umbral del cinco por ciento

**Enunciado.** Se evalúan cien estrategias sin ventaja real, cada una con una prueba que da falso positivo con probabilidad de 0,05. ¿Qué cabe esperar?

**Paso 1.** El número esperado de falsos positivos es 100 por 0,05, igual a 5.

**Paso 2.** La probabilidad de al menos un falso positivo es 1 menos 0,95 elevado a 100, que da 0,9941.

**Paso 3: corregir el umbral.** Si se exige 0,05 entre 100, es decir 0,0005, la probabilidad de no tener ningún falso positivo sube a (1 − 0,0005) elevado a 100, igual a 0,9512.

```python
print(100 * 0.05, 1 - 0.95**100, (1 - 0.0005)**100)
# 5.0  0.99407...  0.95121...
```

**Lectura.** Con cien pruebas, «encontrar algo» es casi seguro aunque no haya nada. La corrección tiene un costo, que es perder sensibilidad para ventajas pequeñas, y por eso se discute en los debates abiertos del bloque.

### Ejemplo 5: la mejor de cincuenta

**Enunciado.** Cincuenta sistemas sin ventaja juegan treinta rondas independientes, y cada ronda se acierta con probabilidad de un medio. ¿Qué tan bueno parecerá el mejor?

**Paso 1: un sistema.** La probabilidad de acertar 21 o más de 30 es 0,0214. Es poco probable para uno solo.

**Paso 2: el mejor de cincuenta.** La probabilidad de que al menos uno llegue a 21 es 1 menos (1 − 0,0214) elevado a 50, que da 0,6607.

**Paso 3: la simulación.** En 5.000 repeticiones con semilla 7, el mejor sistema acertó en promedio 21,08 veces de 30, frente a las 15 esperadas para un sistema cualquiera.

**Lectura.** El mejor de un grupo no es una muestra de un sistema: es un máximo, y los máximos están por encima del promedio incluso cuando no hay nada. Presentarlo como «el sistema» es un caso de sesgo de selección.

### Ejemplo 6: rachas y falacia del jugador

**Enunciado.** ¿Es raro ver seis caras seguidas en cien lanzamientos? ¿Qué ocurre justo después de cinco caras?

**Paso 1: la racha.** Se lleva la cuenta de la longitud de la racha actual en cada lanzamiento y se acumula la probabilidad de haber alcanzado la longitud buscada. Con fracciones exactas, la probabilidad de al menos una racha de seis o más resultados iguales (de cualquiera de los dos lados) en cien lanzamientos es 0,807. Para siete es 0,542 y para ocho es 0,315. Si solo se cuentan rachas de caras, las cifras bajan a 0,546, 0,318 y 0,170, porque se vigila un solo lado.

**Paso 2: la comprobación.** En 20.000 secuencias simuladas de cien lanzamientos (semilla 5), el 80,6 % tuvo una racha de seis o más. Coincide con el cálculo exacto.

**Paso 3: tras cinco caras.** Se simularon dos millones de lanzamientos (semilla 43) y se buscaron todas las veces en que los cinco anteriores eran caras. Hubo 62.387 casos, y en ellos salió cara el 50,07 % de las veces. Es decir, prácticamente un medio.

```python
import random
rng = random.Random(43)
seq = [rng.random() < 0.5 for _ in range(2_000_000)]
casos = caras = 0
for i in range(5, len(seq)):
    if all(seq[i-5:i]):
        casos += 1
        caras += seq[i]
print(casos, caras / casos)   # 62387 0.5007...
```

**Lectura.** Las rachas largas son normales y no anuncian un cambio. La moneda no compensa. Cualquier regla que apueste a que «ya toca» parte de una premisa que los datos desmienten.

### Ejemplo 7: trayectorias de cien rondas a una unidad

**Enunciado.** Alguien apuesta una unidad a color durante cien rondas, siempre la misma cantidad. ¿Cómo se distribuye su resultado?

**Paso 1: la media teórica.** Cien por menos 1/37 da unas menos 2,70 unidades.

**Paso 2: la simulación.** En 20.000 trayectorias (semilla 44), la media fue de menos 2,81. El percentil 5 fue de menos 20, la mediana de menos 2 y el percentil 95 de más 14. El 57,1 % terminó en pérdida.

**Lectura.** La pérdida media es pequeña frente a la dispersión: a un lado se llega a menos 20 y al otro a más 14. Por eso, en una muestra pequeña de rondas, ganar o perder casi no dice nada sobre la expectativa. Una persona con una buena racha puede creer que ha descubierto un método, cuando simplemente cayó en la cola favorable de una distribución centrada en un valor negativo. Si el mismo experimento lo hacen mil personas, unas cuantas terminarán con más 14 o más, y esas son las que cuentan su historia.

### Ejemplo 8: caso de análisis de un folleto ficticio

**Enunciado.** Un folleto inventado afirma: «Nuestro método transforma una unidad en mil. Resultados comprobados. Más de diez años de experiencia». ¿Qué se puede decir?

**Paso 1: separar las afirmaciones.** Hay tres: que el método transforma una unidad en mil, que está comprobado y que lleva más de diez años. Cada una se evalúa por separado.

**Paso 2: preguntar por el denominador.** ¿Cuántas personas lo aplicaron? ¿Cuántas ganaron y cuántas perdieron? El folleto no lo dice.

**Paso 3: preguntar por la forma del riesgo.** Una unidad convertida en mil exige o una probabilidad pequeña de un premio enorme o una progresión que sobrevive a un tramo larguísimo. En ambos casos la distribución es asimétrica, y el folleto solo muestra un lado.

**Paso 4: preguntar por la verificabilidad.** ¿Hay una regla escrita sin ambigüedad, datos publicados y una forma de repetir el cálculo? No se menciona nada de eso.

**Paso 5: la conclusión.** La afirmación está «sin evidencia», que no es lo mismo que «falsa». El método de análisis permite decir con precisión qué falta y por qué.


## Errores frecuentes y malentendidos

**«Si pierdo, la próxima tiene que salir».** Es la falacia del jugador en estado puro. Las rondas independientes no se deben nada entre sí. La suerte no tiene una cuenta pendiente que saldar. Señal de alerta: cualquier frase que contenga «ya toca», «tiene que cambiar» o «está caliente».

**«Doblar garantiza ganar una unidad».** Garantiza ganar una unidad si el ciclo termina. Lo que no garantiza es que pueda terminar. Quien olvida la condición «si el ciclo termina» olvida justamente la parte donde está la pérdida grande. Señal de alerta: una garantía que no menciona el capital.

**«Si gano más veces de las que pierdo, voy ganando».** Contar victorias no es contar dinero. Con apuestas de tamaños distintos, una sola derrota grande puede superar a muchas victorias pequeñas. Se debe comparar siempre el resultado en unidades, no en número de rondas.

**«Una progresión suave es una progresión segura».** Que el crecimiento sea lento no lo vuelve inofensivo. La de Fibonacci crece menos que doblar, pero igualmente sin tope. La seguridad depende del tope, no de la velocidad.

**«El mejor sistema que he visto lleva años funcionando».** Los años de funcionamiento solo importan si se sabe cuántos sistemas se probaron y cuántos dejaron de existir. Es sesgo de supervivencia: hablamos con los que siguen.

**«La simulación dio positivo, luego funciona».** Una simulación es un experimento y puede equivocarse por tamaño muestral, por semilla o por un error de código. Más grave todavía es ajustar la regla mirando la misma simulación. Hay que separar los datos con que se diseña de los datos con que se evalúa.

**«No encontré diferencias, así que son independientes».** No rechazar una hipótesis no equivale a demostrarla. Con pocos datos, una prueba casi nunca detecta una dependencia pequeña. Se dice «no hay evidencia de dependencia con estos datos», no «la independencia está probada».

**«Los resultados nulos no sirven».** Sirven mucho. Un estudio que concluye «no hay efecto» evita que otros pierdan tiempo y dinero, y corrige la imagen que dejan los éxitos publicados. Su ausencia en la literatura no significa que no existan.

**«Desconfío de todo lo que venga de quien vende».** Desconfiar por reflejo es tan poco informativo como creer por reflejo. Un conflicto de interés pide más evidencia, no una condena. Se revisa el método, no el carácter del autor.

**«Mi caso es diferente».** Es una frase habitual de quien ha tenido una buena racha. La estadística no dice que nadie gane en una muestra corta; dice que ganar en una muestra corta es compatible con una expectativa negativa. Ni lo uno ni lo otro es una prueba sobre un caso individual.

**Confundir «martingala» matemática con «martingala» de apuestas.** Comparten nombre y poco más. La primera describe un juego justo; la segunda, una regla de apuestas. Aquí se separan siempre en la clase de Martingalas matemáticas frente a sistema histórico.

**Pedir una «prueba» donde solo hay evidencia.** En estadística no se demuestra que algo sea cierto con absoluta seguridad. Se acumula evidencia. Lo que sí puede demostrarse con certeza es algo matemático, como que una regla de apuestas con expectativa negativa por ronda tiene expectativa negativa total, bajo las hipótesis declaradas.

## Glosario bilingüe

| Término | Equivalente en inglés | Idea en una línea |
|---|---|---|
| Martingala (sistema) | Martingale betting system | Doblar la apuesta tras cada derrota |
| Martingala (matemática) | Martingale | Proceso cuyo valor esperado futuro es el presente |
| Progresión de apuestas | Betting progression | Regla que fija la apuesta según lo ocurrido |
| Expectativa | Expected value | Promedio ponderado de los resultados |
| Ventaja de la casa | House edge | Pérdida esperada por unidad apostada |
| Ciclo | Cycle | Secuencia de apuestas hasta volver a la base |
| Ruina | Ruin | Quedarse sin capital para seguir |
| Límite de mesa | Table limit | Apuesta máxima permitida |
| Independencia | Independence | Una ronda no cambia las probabilidades de otra |
| Falacia del jugador | Gambler's fallacy | Creer que el azar compensa rachas |
| Racha | Streak, run | Resultados iguales consecutivos |
| Sesgo de supervivencia | Survivorship bias | Mirar solo lo que sigue existiendo |
| Publicación selectiva | Publication bias, selective reporting | Difundir solo lo favorable |
| Resultado nulo | Null result | Hallazgo de que no hay efecto |
| Replicación | Replication | Repetir una prueba con datos nuevos |
| Sesgo retrospectivo | Hindsight bias, backtest overfitting | Ajustar una regla a datos ya conocidos |
| Prueba múltiple | Multiple testing | Muchas pruebas, más falsos positivos |
| Falso positivo | False positive | Detectar un efecto que no existe |
| Conflicto de interés | Conflict of interest | Incentivo que puede sesgar un informe |
| Cola de la distribución | Tail | Zona de resultados extremos |

## Al terminar podrás

- Explicar con palabras propias por qué ninguna progresión de apuestas cambia el signo de la expectativa.
- Calcular, con fracciones exactas, el balance esperado de un ciclo de martingala con un tope de derrotas.
- Simular trayectorias de capital y leer la media, la mediana y la cola de la distribución.
- Distinguir entre frecuencia de victorias y ganancia esperada.
- Reconocer la falacia del jugador y comprobar la independencia con datos.
- Calcular la probabilidad de una racha y entender por qué las secuencias aleatorias parecen «ordenadas».
- Describir los mecanismos de sesgo de supervivencia, publicación selectiva, sesgo retrospectivo y pruebas múltiples.
- Aplicar una corrección sencilla por pruebas múltiples y explicar su costo.
- Usar una lista de preguntas para revisar una afirmación de ganancias sin dar consejo personalizado.
- Distinguir la martingala matemática de la martingala de apuestas.

## El hilo entre las clases

El bloque empieza con las cuatro progresiones porque son el caso más limpio. Cada una promete algo, y se puede calcular exactamente qué ocurre. Aprendes en ellas la técnica básica: escribir el balance de un ciclo, calcular su probabilidad y comparar frecuencia con valor esperado.

Luego el bloque cambia de mirada. En lugar de preguntarse cómo funciona un sistema, pregunta cómo llegó a nosotros. Ahí entran el sesgo de supervivencia, la publicación selectiva y la falacia del jugador. Esa segunda mirada es más general y sirve más allá de los juegos: se puede aplicar a un anuncio, a un artículo o a un informe de inversión.

La fase de profundización une las dos miradas. Con la expectativa negativa, los topes y la distribución de pérdidas, se vuelve al lado matemático, ahora con más herramientas. Con la independencia, los patrones, las pruebas múltiples y la extrapolación, se vuelve al lado de la evidencia, también con más herramientas. Y al final, las clases sobre publicaciones comerciales, simulación de escenarios negativos y revisión ética juntan todo en una práctica profesional: cómo hablar de ganancias sin engañar.

Si hubiera que condensar el hilo en tres frases, serían estas. Primera: el tamaño de la apuesta no cambia el signo de la expectativa. Segunda: lo que vemos está filtrado, y hay que preguntar por lo que no vemos. Tercera: una afirmación que no puede verificarse no es un resultado. Todas las clases son variaciones de estas tres ideas.

## Debates abiertos y límites

**¿Corregir por pruebas múltiples es siempre buena idea?** Corregir reduce los falsos positivos, pero también hace perder ventajas pequeñas pero reales. En campos distintos se prefieren soluciones distintas. No hay una respuesta única: depende del costo de equivocarse en cada dirección.

**¿Qué se considera «replicación»?** Hay quien exige repetir con los mismos datos y el mismo código. Otros piden datos nuevos. Otros piden un enfoque distinto sobre la misma pregunta. Cada nivel responde a una duda diferente, y conviene decir cuál se hizo.

**¿Hasta dónde llega la responsabilidad de quien comunica?** Si alguien cree una promesa de ganancia y pierde, ¿quién responde? La respuesta depende de la jurisdicción, de la regulación vigente y del texto concreto de la afirmación. Aquí se enseña a analizar, no a dictaminar, y cualquier cuestión legal debe consultarse con fuentes oficiales y profesionales competentes.

**¿Son útiles las simulaciones de escenarios negativos?** Ayudan, pero dependen del modelo. Si el modelo ignora una posibilidad, la simulación no la mostrará. Un buen análisis incluye pruebas de sensibilidad: cambiar supuestos y ver si la conclusión resiste.

**Límites del bloque.** Se usa un modelo simple (ruleta europea, apuesta a color) para que las cuentas sean claras. Los juegos reales tienen reglas, comisiones y condiciones propias que pueden diferir. Los hechos históricos sobre el origen de cada sistema no se afirman aquí; deben verificarse con fuente primaria. Y la inteligencia artificial o la computación cuántica no predicen sorteos genuinamente aleatorios: no hay en ellas ningún atajo para saltarse la independencia.

## Cómo estudiar el bloque

Empieza por las progresiones, pero con lápiz, no con programa. Escribe a mano el ciclo de una martingala con cinco derrotas, sumando lo perdido y comprobando que la victoria deja una unidad. Solo después pasa al código. Si no entiendes el ciclo a mano, la simulación será una caja negra.

Haz siempre la misma pregunta doble. Primero: «¿cuál es la frecuencia de ganar?». Después: «¿cuál es la ganancia esperada?». Pon las dos cifras una junto a la otra. La distancia entre ellas es lo que enseña el bloque.

Reproduce las simulaciones con otras semillas. Si el resultado cambia poco, es estable. Si cambia mucho, tu muestra es pequeña. Esa costumbre vale para toda la estadística.

Al pasar a la fase de evidencia, practica con casos propios inventados. Escribe tres afirmaciones de ganancias ficticias y aplica la lista de preguntas. Después intercambia con alguien y comprueba si encuentra las mismas fallas. Es un buen ejercicio de lectura crítica.

Distribuye el estudio. Las cuatro progresiones caben en una semana de trabajo tranquilo. Las seis ideas de evidencia necesitan otra. La fase de profundización puede llevar dos o tres más, porque exige escribir código y comparar resultados. No hay prisa: lo valioso es que las ideas se asienten.

Finalmente, haz la autoevaluación del bloque, en [AUTOEVALUACION.md](AUTOEVALUACION.md), sin mirar las respuestas. Anota cuáles fallaste y vuelve a la sección correspondiente de esta guía.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado si cumples todo lo siguiente:

- Sabes explicar, sin fórmulas, por qué una progresión no cambia el signo de la expectativa.
- Has calculado a mano y con código el balance de un ciclo de martingala con tope.
- Has simulado trayectorias y puedes decir cuál es la media, la mediana y qué pasa en la cola.
- Puedes describir con un ejemplo cada sesgo: supervivencia, publicación selectiva, retrospectivo y pruebas múltiples.
- Has comprobado con datos simulados que tras una racha la probabilidad no cambia.
- Sabes aplicar la lista de preguntas a una afirmación de ganancias y redactar una crítica respetuosa.
- Has respondido la autoevaluación con al menos ocho aciertos y entiendes tus errores.

Recuerda el estado real del trabajo: las clases de este bloque son fichas por desarrollar, y ninguna se declara completa sin una revisión humana independiente. Este cierre mide tu comprensión de la guía, no la finalización de las clases.

## Referencias

- Feller, W., *An Introduction to Probability Theory and Its Applications*, volumen 1: tratamiento clásico de paseos aleatorios y de la ruina del jugador. Consulta en línea no verificada de la edición.
- Williams, D., *Probability with Martingales*: introducción a las martingalas como concepto matemático, útil para separarlo del sistema de apuestas. Consulta en línea no verificada de la edición.
- Kahneman, D., *Pensar rápido, pensar despacio*: sobre intuiciones erróneas ante el azar, entre ellas la falacia del jugador. Consulta en línea no verificada de la edición.
- Ioannidis, J. P. A., «Why Most Published Research Findings Are False», *PLoS Medicine*: artículo sobre sesgos, pruebas múltiples y publicación selectiva. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos `random` y `fractions`: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B39 Investigadores de deportes e hípica](../B39/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B41 Loterías: diseño →](../B41/README.md)**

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
