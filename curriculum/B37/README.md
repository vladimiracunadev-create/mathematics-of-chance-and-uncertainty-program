<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 37 — Matemáticos de loterías

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 186 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-186-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B36 Orígenes históricos](../B36/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B38 Matemáticos de casinos →](../B38/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 37 — Matemáticos de loterías](../../assets/diagramas/bloques/B37.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia a personas que, a lo largo de la historia, se hicieron preguntas matemáticas sobre loterías. Algunas se las hicieron en el siglo dieciocho. Otras, mucho más cerca de nosotros. En todas hay una misma tensión: un sorteo es aleatorio, pero el diseño de las reglas, los premios y los controles es humano, y de ese diseño a veces nacen situaciones raras.

Conviene dejar claro desde el principio lo que este bloque no es. No es un manual para ganar. No enseña a elegir números, ni a apostar, ni a esquivar controles. Ninguna lotería bien diseñada se puede vencer con una cifra de la suerte, y la inteligencia artificial o la computación cuántica no predicen sorteos genuinamente aleatorios. Lo que sí enseña es a leer con cuidado historias famosas y a separar lo que está documentado de lo que se cuenta.

Las historias del temario llevan nombres propios: La Condamine, Voltaire, Mandel, Klincewicz, Selbee, Harvey, Ginther, Srivastava y un caso que el temario llama Rook TX. Se suman un episodio de la Francia del siglo dieciocho, un cambio de formato en Irlanda, un juego de Massachusetts que acabó en un informe del inspector general, y revisiones de controles regulatorios posteriores. Todos son casos que se citan mucho. Y justo por eso se repiten con adornos que nadie comprobó.

Por eso el método pesa más que las anécdotas. Cada caso se estudia con las mismas preguntas. ¿Qué se afirma exactamente? ¿Quién lo afirma y con qué documento? ¿Qué parte es premio bruto y qué parte es beneficio? ¿Qué parte es hecho, qué parte es testimonio y qué parte es interpretación? ¿Cuántos intentos fallidos no se ven porque nadie los cuenta? Aprender a hacer esas preguntas es la meta del bloque.

La justificación del bloque lo resume bien: estudiar cada caso separando premio bruto, beneficio, testimonio y evidencia, e incorporar los fracasos y los cambios regulatorios. Los fracasos importan porque la historia suele contarla quien ganó. Los cambios regulatorios importan porque casi todo caso llamativo termina cambiando las reglas, y ese final es parte de la lección.

Una advertencia de honestidad sobre este documento. Los nombres, fechas, cifras de premios y detalles jurídicos de los casos reales no se afirman aquí con precisión, porque no se han consultado fuentes primarias en esta redacción. Donde hace falta un dato, verás la fórmula «debe verificarse con fuente primaria y vigencia». Los números que sí aparecen en los ejemplos pertenecen a loterías ficticias que se inventan para practicar, y se han comprobado con código.

Una segunda advertencia, sobre el estado del trabajo. El temario de las veintiséis clases está revisado, pero las clases son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Nada de lo que describe esta guía debe leerse como una clase terminada ni revisada por una persona independiente.

Este programa es de estudio e investigación. No es un servicio de apuestas, ni de asesoría financiera, tributaria o jurídica. Si alguna vez una norma, un impuesto o un premio concreto te importa de verdad, consulta el texto vigente de tu jurisdicción y a un profesional cualificado.

## Por qué está en ese lugar de la ruta

B37 tiene tres prerrequisitos de bloque: [B14](../B14/README.md) (Condensación combinatoria), [B16](../B16/README.md) (Probabilidad clásica) y [B36](../B36/README.md) (Orígenes históricos). Cada uno aporta una pieza distinta, y conviene verlas por separado.

De B14 viene el arte de contar. Para saber cuántos boletos distintos admite una lotería hay que saber cuántas combinaciones existen, y eso es combinatoria. Sin ese cálculo, frases como «casi nadie gana» no tienen número detrás. Con él, se puede decir cuántos boletos serían necesarios para cubrir todas las posibilidades y cuánto costaría hacerlo.

De B16 viene la probabilidad clásica: casos favorables entre casos posibles cuando todos son igual de probables. Con esa idea se calcula la probabilidad de acertar tres, cuatro o cinco números de una lotería de ejemplo, y de ahí el valor esperado de un boleto. El valor esperado es el promedio de lo que se cobra por boleto si se repitiera el juego muchísimas veces. Es la brújula del bloque.

De B36 viene la mirada histórica. Los problemas de azar tienen una historia: se plantearon, se discutieron, se resolvieron mal y luego mejor. Estudiar historia obliga a hablar de fuentes y de cómo se sabe lo que se sabe. Esa disciplina es la que B37 lleva al extremo, porque las historias de loterías están llenas de leyendas.

Hay además una razón de método para colocar el bloque aquí. Hasta ahora el programa enseñó herramientas. B37 es el primer lugar donde se aplican todas juntas a casos reales y desordenados, con datos que faltan, cifras dudosas y personas con intereses. Es un entrenamiento de pensamiento crítico con matemáticas dentro.

Un aviso sobre el orden. Las clases de B37 se estudian en la secuencia de la tabla, y no según los números de sus identificadores. Los identificadores heredados avanzan de dos en dos al principio y de uno en uno después. No indican dificultad: manda la secuencia.

Piensa en el bloque como un taller de peritaje. Un perito no pregunta si la historia es bonita, sino qué se puede probar. Aquí entrenas ese oficio con cuentas que cualquiera puede repetir, sin necesidad de jugar nunca.

## Antes de empezar

Necesitas tres cosas. La primera es saber contar combinaciones: cuántas maneras hay de elegir seis números de cuarenta. La segunda es saber calcular una probabilidad como casos favorables entre casos posibles. La tercera es leer una fecha, una cifra y una cita con ojo crítico. Si dudas de las dos primeras, repasa B14 y B16 antes de seguir.

Python se usa como cuaderno de comprobación. Los fragmentos son cortos y emplean el módulo matemático para las combinaciones y el módulo de fracciones para los resultados exactos. No hace falta programar: basta leer el resultado y compararlo con el que obtienes a mano. En el texto, la coma separa los decimales y el punto separa los millares, como en español. En el código se usa el punto decimal, porque es lo que entiende el lenguaje.

Tres hábitos te servirán durante todo el bloque. El primero es separar siempre cuatro cosas que la prensa mezcla: lo que se ganó como premio, lo que se gastó, lo que quedó después de costes e impuestos, y lo que costó en tiempo y esfuerzo. El segundo es preguntar por la fuente de cada afirmación. El tercero es preguntar por los que no aparecen en la historia: los que lo intentaron y perdieron.

Una convención de este documento: cuando una cifra es de un caso real, se rotula como dato a verificar y no se da. Cuando es de un ejemplo, se llama ficticia. Nunca se mezclan. Esa disciplina es parte del aprendizaje, y si la adoptas en tus notas evitarás repetir errores famosos.

Una nota de ánimo. Los casos de este bloque son llamativos, y es fácil sentir curiosidad por «el truco». Aquí el truco es otro: ver que casi todo lo llamativo se explica con aritmética sencilla, con reglas mal diseñadas y con sesgos de selección. Esa explicación es más interesante que cualquier secreto.

## Mapa del bloque

El bloque tiene veintiséis clases en dos fases. La primera, núcleo conceptual, reúne diez clases dedicadas a las personas y a los grupos: La Condamine, Voltaire, Mandel, Klincewicz, Selbee, Harvey, Ginther, Srivastava, Rook TX y los métodos no confirmados. La segunda, profundización y transferencia, reúne dieciséis clases que cambian de punto de vista: pasan de las personas a los contextos, a las cifras y a los métodos de análisis.

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas significan «ayuda a entender a».

```mermaid
flowchart TD
  B14[Combinatoria B14] --> CO[Contar boletos y combinaciones]
  B16[Probabilidad clásica B16] --> VE[Valor esperado por boleto]
  B36[Historia B36] --> FU[Fuentes y contexto]
  CO --> VE
  VE --> DI[Diseño del juego y fallos]
  FU --> CA[Casos históricos]
  DI --> CA
  CA --> NE[Premio bruto frente a ganancia neta]
  CA --> SS[Sesgo de supervivencia]
  FU --> ES[Escalera de evidencia]
  NE --> AU[Auditoría de cifras]
  SS --> AU
  ES --> AU
  AU --> RE[Reconstrucción bajo hipótesis]
  DI --> RG[Controles regulatorios]
  RE --> MF[Matriz de fuentes por caso]
  RG --> MF
```

La primera figura es una cascada con cifras ficticias. Va de la izquierda a la derecha: primero los premios brutos, luego los impuestos hipotéticos y el coste de los boletos, y al final la ganancia neta. Resume una idea que vuelve en casi todas las clases: un premio grande no es lo mismo que un beneficio.

![Cascada ficticia del premio bruto a la ganancia neta, con impuestos hipotéticos y coste de los boletos](../../assets/diagrams/B37/01-del-premio-a-la-ganancia.svg)

La figura muestra un caso inventado en el que se cobran 130.000 unidades en premios, se pagan 26.000 de impuestos hipotéticos, se gastan 100.000 en boletos y quedan 4.000. Es un cuatro por ciento de lo gastado. Si además se dedicaron 2.000 horas de trabajo, salen unas dos unidades por hora. Todas las cifras son inventadas para el ejercicio y no corresponden a ningún caso real.

La segunda figura es una escalera de cinco peldaños. Ordena los tipos de fuente de menos a más fiables: el rumor, la prensa, el testimonio de los protagonistas, el informe oficial y los datos primarios con su reconstrucción.

![Escalera de evidencia de cinco peldaños, del rumor a los datos primarios](../../assets/diagrams/B37/02-escalera-de-evidencia.svg)

La escalera no dice que arriba todo sea cierto y abajo todo falso. Dice que cuanto más cerca del hecho, más se puede comprobar. Un informe oficial puede tener errores y un testimonio puede ser exacto. Pero el informe se puede contrastar con sus datos, y el testimonio, a menudo, solo con otro testimonio. Volveremos a la escalera en las clases sobre fuentes primarias, sobre comparación de evidencia y sobre la matriz final.

Fíjate en la estructura del mapa. Arriba hay tres raíces: contar, probar y saber de historia. En medio están los casos, que usan las tres. Abajo están los métodos que se aprenden de los casos: separar premio de beneficio, vigilar el sesgo de supervivencia y ordenar la evidencia. Todo desemboca en una matriz de fuentes por caso, que es el producto final del bloque.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B37-C01 — La Condamine](B37-C01.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C03 — Voltaire](B37-C03.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C05 — Mandel](B37-C05.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C07 — Klincewicz](B37-C07.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C09 — Selbee](B37-C09.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C11 — Harvey](B37-C11.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C13 — Ginther](B37-C13.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C15 — Srivastava](B37-C15.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C17 — Rook TX](B37-C17.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C19 — Métodos no confirmados](B37-C19.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C21 — Lotería francesa de 1729 y contexto fiscal](B37-C21.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C22 — Archivo de casos Mandel por jurisdicción](B37-C22.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C23 — Irlanda 1992 y causalidad del cambio de formato](B37-C23.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C24 — Cash WinFall e informe del inspector general](B37-C24.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C25 — Diferencia entre premios y ganancias netas en los Selbee](B37-C25.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C26 — MIT y metodología documentada](B37-C26.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C27 — Joan Ginther y ausencia de prueba del método](B37-C27.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C28 — Mohan Srivastava y divulgación responsable](B37-C28.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C29 — Texas 2023 y documentación oficial](B37-C29.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C30 — Casos de grupos sin rentabilidad](B37-C30.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C31 — Auditoría de cifras monetarias históricas](B37-C31.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C32 — Selección de ganadores y sesgo de supervivencia](B37-C32.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C33 — Comparación de evidencia entre investigadores](B37-C33.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C34 — Controles regulatorios posteriores](B37-C34.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C35 — Reconstrucción matemática bajo hipótesis](B37-C35.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
| [B37-C36 — Matriz de fuentes primarias por caso](B37-C36.md) | 📝 ficha (por desarrollar) | B14, B16, B36 |
<!-- clases:fin -->

## Clase por clase

Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Las veintiséis clases son fichas por desarrollar. Lo que se lee aquí es el temario revisado, no clases ya escritas. Y como los casos reales no se han contrastado con fuentes primarias en esta redacción, los ejemplos concretos son ficticios o plantean preguntas de método, no afirmaciones de hecho.

### B37-C01 — La Condamine

La pregunta de esta clase es cómo se estudia a una figura histórica cuando casi todo lo que sabemos llega por relatos posteriores. La Condamine aparece en el temario como uno de los nombres asociados a un episodio de la Francia del siglo dieciocho, en el que se habría aprovechado un fallo de diseño de una lotería estatal. El detalle de fechas, cifras y personas debe verificarse con fuente primaria.

La idea central es separar el hecho del relato. Un hecho es algo que un documento de la época respalda. Un relato es lo que se contó después, a veces con gusto por lo anecdótico. Un ejemplo breve de método: si un texto dice que alguien «ganó una fortuna», se pregunta quién lo escribió, cuándo, con qué documento y en qué moneda se medía la fortuna.

Lo que suele costar es resistir lo pintoresco. Las historias famosas se repiten sin comprobarse, y el estudiante debe acostumbrarse a decir «no lo sé todavía». La clase conecta con Voltaire, que comparte el episodio, y con Lotería francesa de 1729 y contexto fiscal, donde se amplía el marco.

### B37-C03 — Voltaire

Aquí se responde a qué papel se atribuye a Voltaire en esa misma historia y cómo evaluar una atribución. Es un caso de reputación: cuando un nombre es famoso, se le pegan hechos que quizá no sean suyos. La clase estudia cómo se comprueba que una persona hizo algo, y qué diferencia hay entre «participó», «se benefició» y «lo organizó».

Un ejemplo breve de análisis: imagina un documento ficticio que lista a veinte participantes de un sorteo. Si el nombre famoso aparece una vez, no se puede decir que lideró nada. Para afirmarlo hay que encontrar un texto que lo diga, y mejor si son dos independientes.

Cuesta, otra vez, la tentación de adornar. Una frase ingeniosa atribuida a alguien famoso circula más que un recibo. La clase se apoya en La Condamine y prepara la Auditoría de cifras monetarias históricas, porque las cifras de épocas lejanas casi nunca se pueden comparar sin una conversión explícita.

### B37-C05 — Mandel

La pregunta es qué significa «cubrir todas las combinaciones» de una lotería y cuándo un plan así puede tener sentido matemático. En el temario, Mandel es el nombre asociado a ese tipo de proyecto. Las cifras y los detalles jurídicos de sus casos, que dependen de la jurisdicción y de la fecha, deben verificarse con fuente primaria.

La idea central es una cuenta de tres números: cuántos boletos hay que comprar para cubrir todas las combinaciones, cuánto cuestan y cuánto se espera cobrar. Un ejemplo breve con una lotería ficticia de seis números entre cuarenta: hay 3.838.380 combinaciones. Si cada boleto costara dos unidades, cubrirlas todas costaría 7.676.760. El plan solo se justifica si el premio esperado supera ese coste, y aun así quedan problemas prácticos y la posibilidad de compartir el premio.

Cuesta ver que «seguro que sale» no equivale a «sale a cuenta». Cubrir todo garantiza acertar, pero no garantiza ganar dinero. La clase conecta con el Archivo de casos Mandel por jurisdicción y con la Reconstrucción matemática bajo hipótesis.

### B37-C07 — Klincewicz

Esta clase se pregunta qué pasa cuando un grupo organizado actúa sobre un juego cuyas reglas lo permiten. El nombre figura en el temario junto al episodio de Irlanda de 1992, que se estudia con más detalle en una clase de profundización. De nuevo, fechas, cifras y hechos concretos deben verificarse con fuente primaria.

La idea central es la diferencia entre lo posible y lo legítimo. Que un plan sea matemáticamente coherente no dice si estaba permitido, ni si fue buena idea, ni si ganó dinero. Un ejemplo breve de análisis: si una norma cambia después de un episodio llamativo, se pregunta si el cambio fue consecuencia del episodio o si ya estaba previsto. Probar esa causalidad es difícil y la clase insiste en no darla por hecha.

Lo que cuesta es distinguir correlación temporal de causa. Que algo ocurra después no significa que ocurra por eso. Conecta con Irlanda 1992 y causalidad del cambio de formato, con Mandel por el tipo de plan, y con Controles regulatorios posteriores.

### B37-C09 — Selbee

La pregunta es cómo se estudia un caso en el que hubo premios repetidos durante años y qué dicen esos premios sobre la rentabilidad real. Selbee es el nombre del temario para ese caso, en torno a un juego con una característica de diseño que se estudia en otra clase. Las cifras exactas, las fechas y las condiciones del juego deben verificarse con fuente primaria.

La idea central es la distinción entre premio y ganancia neta. Cobrar mucho no es ganar mucho si se gastó mucho. Un ejemplo breve: con cifras ficticias, un grupo que gasta 100.000 y cobra 130.000 en premios brutos, con un impuesto hipotético del veinte por ciento sobre los premios, termina con 4.000, que es un cuatro por ciento de lo gastado. El titular hablaría de 130.000; la cuenta honesta habla de 4.000.

Cuesta porque los titulares dan siempre el número más grande. Conecta con Diferencia entre premios y ganancias netas en los Selbee, que desarrolla ese cálculo, y con Cash WinFall e informe del inspector general, donde se estudia el diseño del juego.

### B37-C11 — Harvey

Se pregunta cómo se documenta una metodología cuando quienes la aplicaron son estudiantes o aficionados y dejan pocos papeles. El temario incluye a Harvey junto al entorno universitario del que se habla en la clase sobre metodología documentada. Los hechos concretos del caso deben verificarse con fuente primaria.

La idea central es que una metodología se puede evaluar si se puede reconstruir. Si alguien explica qué hizo, con qué datos y con qué cálculo, un tercero puede repetir la cuenta bajo las mismas hipótesis. Si no, queda un testimonio. Un ejemplo breve: dos grupos dicen haber ganado con el mismo método, pero solo uno publicó sus supuestos y sus datos. Solo el segundo caso permite una comprobación independiente.

Lo que cuesta es aceptar que «funcionó» no es una explicación. La clase enlaza con MIT y metodología documentada y con Reconstrucción matemática bajo hipótesis.

### B37-C13 — Ginther

La pregunta es qué se puede concluir cuando una misma persona figura con varios premios grandes. La clase estudia el caso como ejemplo de cómo se razona ante una coincidencia rara. Los datos concretos del caso real deben verificarse con fuente primaria; aquí se trabaja el método.

La idea central es que «raro» depende de a quién se compara. Es muy raro que una persona señalada de antemano gane varias veces. No lo es tanto que, entre muchísimos compradores, alguien acumule varios premios. Un ejemplo breve con números ficticios: si cada boleto tiene una probabilidad de un uno por ciento de dar premio y una persona compra diez, la probabilidad de que obtenga al menos dos premios es de 0,43 por ciento. Entre 5.000 personas así se esperan unas 21 con dos o más premios, sin ningún truco.

Cuesta ver que la sorpresa depende de cuándo se mira. Conecta con Joan Ginther y ausencia de prueba del método, con Selección de ganadores y sesgo de supervivencia, y con la combinatoria de B14.

### B37-C15 — Srivastava

Responde a qué hace un analista cuando detecta un defecto en un producto de azar y cómo debe comunicarlo. El temario enlaza este nombre con un caso de billetes rascables y con la idea de divulgación responsable. Los detalles reales deben verificarse con fuente primaria.

La idea central es que un defecto es una dependencia que no debería existir. Si un dato visible del billete se relaciona con el resultado oculto, hay información que se filtra. Un ejemplo breve con cifras ficticias: de 10.000 billetes, 500 son premiados, un 5 por ciento. Si un patrón visible aparece en 400 de los premiados y en 600 de los no premiados, entre los 1.000 billetes con patrón hay 400 premiados, es decir, un 40 por ciento, ocho veces la tasa base. Eso es un defecto de diseño.

Cuesta separar el análisis del abuso. La clase se centra en el análisis y en la comunicación al responsable, no en cómo explotar nada. Conecta con Mohan Srivastava y divulgación responsable y con el teorema de Bayes de B16.

### B37-C17 — Rook TX

La pregunta es qué se hace con un caso del que se tienen pocos datos fiables. El temario incluye una entrada llamada Rook TX, sobre la que esta guía no afirma ningún hecho: no se ha consultado una fuente primaria y no se sabe si el nombre corresponde a un episodio, a una localidad o a una etiqueta de archivo. Rotularlo así es la primera lección.

La idea central es que un archivo de casos puede contener entradas de calidades muy distintas. Algunas tienen documento oficial, otras solo una mención. Un ejemplo breve de método: se crea una ficha con cuatro campos, qué se afirma, quién lo afirma, qué documento lo respalda y qué falta, y se rellena solo con lo comprobado. Si el campo del documento queda vacío, el caso se marca como no confirmado.

Cuesta tolerar un vacío. La clase entrena a dejarlo escrito en lugar de rellenarlo con una conjetura. Conecta con Métodos no confirmados y con Matriz de fuentes primarias por caso.

### B37-C19 — Métodos no confirmados

La pregunta es qué hacer con los métodos que se atribuyen a ganadores famosos pero nadie ha podido comprobar. Cierra el núcleo conceptual. La idea central es la carga de la prueba: quien afirma que un método funciona debe mostrar datos y supuestos, no basta con que alguien haya ganado.

Un ejemplo breve: un sistema ficticio que dice «jugar los números que menos han salido». En un sorteo genuinamente aleatorio y sin memoria, cada combinación tiene la misma probabilidad en cada sorteo, de modo que el historial no cambia el valor esperado. Se puede comprobar con una simulación y con la cuenta exacta de la probabilidad de cada nivel de premio.

Lo que cuesta es la falacia del jugador: creer que lo que no ha salido «está debido». La clase la desmonta con cifras. Conecta con Ginther, Rook TX y Selección de ganadores y sesgo de supervivencia, y es el puente hacia la fase de profundización.

### B37-C21 — Lotería francesa de 1729 y contexto fiscal

La pregunta es por qué un Estado organizaría una lotería y qué contexto fiscal la rodeaba. La clase estudia el diseño como instrumento de recaudación, no como juego. Las fechas, las cifras de premios y los detalles del contexto fiscal deben verificarse con fuente primaria y vigencia.

La idea central es que el diseño de una lotería responde a un propósito, y un fallo de diseño puede ser una consecuencia de ese propósito. Un ejemplo breve de análisis: si el premio total prometido supera lo recaudado por la venta, el organizador pierde dinero con independencia de la suerte, y la pregunta es qué esperaba obtener a cambio.

Cuesta imaginar el marco de una época con otras monedas y otras normas. Conecta con La Condamine y Voltaire, y con la Auditoría de cifras monetarias históricas.

### B37-C22 — Archivo de casos Mandel por jurisdicción

La pregunta es cómo se compara un mismo tipo de plan cuando se intentó bajo reglas distintas en lugares distintos. La idea central es que la ley y el diseño del juego condicionan el resultado, y que un mismo método puede ser viable en un sitio e imposible en otro. Cada dato jurídico debe verificarse con fuente primaria y vigencia.

Un ejemplo breve de método: se construye una tabla con una columna por jurisdicción y filas como «tamaño del premio», «plazo para comprar», «límites de compra» y «fuente». Se rellena solo con lo documentado y se deja en blanco el resto. Comparar columnas enseña qué variable decide.

Cuesta no generalizar: una norma de un lugar no vale en otro. Conecta con Mandel y con Controles regulatorios posteriores.

### B37-C23 — Irlanda 1992 y causalidad del cambio de formato

La pregunta es si un cambio de formato de una lotería se debió a un episodio concreto. Es una clase sobre causalidad. Los hechos del caso real deben verificarse con fuente primaria; aquí se aprende a plantear la pregunta.

La idea central es que para atribuir una causa hacen falta tres cosas: que el cambio fuera posterior, que existieran razones documentadas y que se descartaran otras explicaciones. Un ejemplo breve: si el formato cambia seis meses después, se pregunta si el cambio ya estaba anunciado, si hubo otros motivos como la caída de ventas, y qué dice el organizador.

Cuesta porque lo secuencial seduce. Conecta con Klincewicz y con Controles regulatorios posteriores.

### B37-C24 — Cash WinFall e informe del inspector general

La pregunta es qué muestra un informe oficial sobre el diseño de un juego y cómo se lee. Cash WinFall es el nombre de un juego de Massachusetts del que habla el temario, junto a un informe de una inspección general. Las cifras y conclusiones del informe deben verificarse en el documento original.

La idea central es el «roll-down»: cuando el bote llega a un tope sin ganador, el dinero se reparte entre niveles inferiores de premio. En ese momento el valor esperado por boleto puede cambiar mucho. Un ejemplo con cifras ficticias aparece en los ejemplos guiados, donde se calcula cuántos boletos hacen que desaparezca la ventaja.

Cuesta captar que el valor esperado depende de cuánta gente compra. Conecta con Selbee, con MIT y metodología documentada y con Reconstrucción matemática bajo hipótesis.

### B37-C25 — Diferencia entre premios y ganancias netas en los Selbee

La pregunta es qué parte de lo cobrado es realmente ganancia. La idea central es una resta ordenada: premios brutos, menos coste de boletos, menos impuestos aplicables, menos otros costes, y aparte el valor del tiempo. Las cifras reales de esos casos deben verificarse con fuente primaria; la cuenta se practica con números ficticios.

Un ejemplo breve: con 130.000 de premios, 100.000 de boletos y un impuesto hipotético del veinte por ciento sobre los premios, la ganancia es 130.000 por 0,8, que son 104.000, menos 100.000, es decir, 4.000. Si el tipo fuera de 25 por ciento, el resultado sería negativo. La conclusión depende de un supuesto que el titular no menciona.

Cuesta recordar que los impuestos y las condiciones cambian con el lugar y la fecha. Conecta con Selbee y con la Auditoría de cifras monetarias históricas.

### B37-C26 — MIT y metodología documentada

La pregunta es qué hace que una metodología sea documentable. La idea central es que un método se puede evaluar cuando se pueden repetir sus pasos. Se describen los elementos mínimos: hipótesis, datos, cálculo y resultado esperado. Los hechos del caso real deben verificarse con fuente primaria.

Un ejemplo breve: una hoja ficticia con las columnas «supuesto», «dato», «fuente» y «cálculo». Si una fila no tiene fuente, la conclusión que depende de ella queda en suspenso. Se trabaja también el modo de redactar un informe que otra persona pueda repetir.

Cuesta aceptar que documentar da más trabajo que calcular. Conecta con Harvey, con Cash WinFall y con Reconstrucción matemática bajo hipótesis.

### B37-C27 — Joan Ginther y ausencia de prueba del método

La pregunta es qué significa que no haya prueba de un método. La idea central es que la ausencia de prueba no demuestra que no hubiera método, pero tampoco permite afirmar que lo hubo. La postura honesta es «no hay evidencia suficiente», y se explica por qué. Los datos reales deben verificarse con fuente primaria.

Un ejemplo breve: un jugador ficticio gana tres veces. Hay tres explicaciones: azar, método o selección. Se calcula con cifras ficticias cuántos jugadores como él se esperarían por azar. Si el número esperado es 21, que haya uno no prueba nada.

Cuesta aceptar la incertidumbre como resultado. Conecta con Ginther y con Selección de ganadores y sesgo de supervivencia.

### B37-C28 — Mohan Srivastava y divulgación responsable

La pregunta es cómo se comunica un fallo de diseño sin causar daño. La idea central es que el análisis puede ser legítimo y el uso de ese análisis puede no serlo. Se estudia el principio de divulgación responsable: avisar al responsable, dar tiempo y no publicar el procedimiento explotable. Los hechos concretos deben verificarse con fuente primaria.

Un ejemplo breve: al detectar un patrón ficticio en billetes, el informe describe el problema en general, aporta cifras agregadas y propone una corrección, sin dar instrucciones para aprovecharlo. Esta clase no enseña a explotar ningún sistema.

Cuesta equilibrar transparencia y riesgo. Conecta con Srivastava y con Controles regulatorios posteriores.

### B37-C29 — Texas 2023 y documentación oficial

La pregunta es cómo se trabaja con documentación oficial reciente y qué cuidado exige. El temario menciona un episodio en Texas en 2023. No se afirma aquí ningún dato, porque no se ha consultado la documentación; lo que se aprende es el método para leerla.

La idea central es fijar para cada documento su fecha, su autor, su alcance y su vigencia. Un ejemplo breve: una ficha ficticia con «documento», «emisor», «fecha de emisión», «fecha de consulta» y «qué afirma literalmente». Se anota la cita literal, no la paráfrasis de un medio.

Cuesta distinguir lo que dice el documento de lo que se le atribuye. Conecta con Rook TX, Cash WinFall y Matriz de fuentes primarias por caso.

### B37-C30 — Casos de grupos sin rentabilidad

La pregunta es qué se aprende de los que intentaron lo mismo y no ganaron. La idea central es que los fracasos son datos igual que los éxitos. Si solo se estudian los grupos que terminaron en prensa, se ve una imagen torcida. Los casos concretos deben verificarse con fuente primaria; aquí se trabaja con ejemplos ficticios.

Un ejemplo breve: de 20 grupos ficticios que ensayan un plan, 3 ganan y 17 pierden. La historia que circula es la de los 3. Una estimación honesta de la tasa de éxito usa los 20, es decir, un 15 por ciento, y todavía habría que ver cuánto ganan y cuánto pierden.

Cuesta encontrar datos de los fracasos, porque nadie los publica. Conecta con Selección de ganadores y sesgo de supervivencia.

### B37-C31 — Auditoría de cifras monetarias históricas

La pregunta es cuánto valen las cifras de otras épocas y cómo se comparan. La idea central es que una cifra sin fecha, moneda y fuente no es una cifra, es una frase. Para comparar valores de épocas distintas hay que explicar el índice o la equivalencia usada, y reconocer su incertidumbre.

Un ejemplo breve: una cantidad ficticia de 1.000 unidades en una época y 1.000 en otra no son comparables sin un factor de conversión. Si el factor es 12, las cantidades son 1.000 y 12.000 en las mismas unidades. Se pide siempre rotular el supuesto.

Cuesta resistir el deseo de dar un «equivalente actual». Conecta con La Condamine, Voltaire, Lotería francesa de 1729 y Diferencia entre premios y ganancias netas.

### B37-C32 — Selección de ganadores y sesgo de supervivencia

La pregunta es por qué las historias que oímos son las de los que ganaron. La idea central es el sesgo de supervivencia: se observan solo los casos que «sobreviven» a un filtro, y de ellos se concluye algo sobre todos. En loterías el filtro es la noticia: solo se cuenta al que gana.

Un ejemplo breve con números comprobados: si 5.000 personas compran cada una diez boletos y cada boleto tiene un uno por ciento de dar premio, la probabilidad de que una persona dada tenga al menos dos premios es de 0,0043. Se esperan unas 21 personas con dos o más, y la probabilidad de que haya al menos una es prácticamente uno. Ese «caso asombroso» es casi seguro.

Cuesta porque la sorpresa se siente como evidencia. Conecta con Ginther, con Casos de grupos sin rentabilidad y con los cursos de estadística posteriores.

### B37-C33 — Comparación de evidencia entre investigadores

La pregunta es cómo se comparan dos informes que dicen cosas distintas sobre un mismo caso. La idea central es alinear las afirmaciones: qué dice cada uno, con qué fuente y con qué supuestos. Se pone cada afirmación en una tabla y se marca dónde coinciden y dónde no.

Un ejemplo breve: dos autores ficticios dan cifras distintas del premio. Se descubre que uno mide el premio bruto y el otro el neto. La discrepancia desaparece al etiquetar bien. No siempre ocurre, y entonces hay que volver a la fuente primaria.

Cuesta no tomar partido por quien cuenta mejor la historia. Conecta con la escalera de evidencia, con MIT y metodología documentada y con Matriz de fuentes primarias por caso.

### B37-C34 — Controles regulatorios posteriores

La pregunta es qué cambios de reglas o de controles siguieron a los casos llamativos y qué buscaban. La idea central es que los controles son respuestas de diseño: topes de compra, cambios de formato, auditorías o requisitos de transparencia. Cuáles existen en cada lugar y desde cuándo debe verificarse con texto vigente.

Un ejemplo breve: un cambio ficticio que elimina el reparto de bote hacia niveles inferiores. Con el cálculo de valor esperado se ve que la ventaja desaparece. La clase no enseña a evitar controles, sino a entender por qué existen.

Cuesta distinguir entre una regla anunciada y una regla en vigor. Conecta con Archivo de casos Mandel, Irlanda 1992, Cash WinFall y Srivastava.

### B37-C35 — Reconstrucción matemática bajo hipótesis

La pregunta es cómo se reconstruye con números un caso que no se conoce del todo. La idea central es que toda reconstrucción es condicional: «si se cumplen estas hipótesis, entonces sale esto». Se escriben las hipótesis, se hace la cuenta y se prueba qué pasa al cambiarlas.

Un ejemplo breve: en una lotería ficticia, el valor esperado base por boleto es 0,53 sobre un precio de 2. Si un reparto extraordinario añade 2.500.000 entre un millón de boletos, el valor sube a 3,03. Con dos millones de boletos baja a 1,78. Un análisis de sensibilidad muestra que la conclusión depende de cuánta gente compre.

Cuesta aceptar que la respuesta sea un rango. Conecta con Cash WinFall, con MIT y con el análisis de sensibilidad de otros bloques.

### B37-C36 — Matriz de fuentes primarias por caso

La pregunta final es cómo dejar organizado todo lo aprendido. La idea central es una matriz con una fila por caso y columnas fijas: afirmación, fuente primaria, fecha, vigencia, tipo de evidencia, cifra verificada y estado. Es el producto que cierra el bloque.

Un ejemplo breve: una fila ficticia dice «afirmación: el premio fue X; fuente: informe oficial; fecha: pendiente; estado: por verificar». Una fila con el estado «por verificar» es mejor que una fila rellenada con un dato no comprobado.

Cuesta mantener la disciplina de no rellenar. Reúne las veinticinco clases anteriores y es la herramienta de trabajo con la que se sale del bloque.


## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las veintiséis clases. Con ellas, cada caso nuevo es una variación sobre algo que ya conoces.

### Contar boletos: de la combinatoria a la cuenta

Una lotería de «seis números entre cuarenta» pide elegir seis números distintos sin importar el orden. El número de maneras se escribe $C(40,6)$ y se lee «combinaciones de cuarenta tomadas de seis en seis». Vale 3.838.380. Es decir, hay casi cuatro millones de boletos distintos posibles, y solo uno coincide con el sorteo.

Con ese número se responden muchas preguntas. La probabilidad de acertar los seis es uno entre 3.838.380, unas 2,6 millonésimas. Cubrir todas las combinaciones exige comprar todos los boletos distintos. Y si el premio mayor no se reparte, no hay otra salida que comprar muchos boletos. Cada pregunta se vuelve una cuenta, y las cuentas se pueden comprobar.

Una analogía: es como saber cuántas llaves distintas existen para una cerradura de seis pins. El límite de la analogía es que aquí nadie «abre» nada; el sorteo no se deja forzar y todas las llaves pesan igual.

### Valor esperado: el promedio de muchas repeticiones

El valor esperado de un boleto es lo que se cobraría de media por boleto si el juego se repitiera un número enorme de veces. Se calcula multiplicando cada premio por su probabilidad y sumando. Si un premio de cien unidades tiene una probabilidad de 0,0022, aporta unas 0,22 unidades al promedio.

En una lotería normal el valor esperado es menor que el precio del boleto. La diferencia es lo que retiene el organizador para gastos, impuestos y fines que fije la ley de cada lugar. Un caso llamativo es el que rompe esa regla: un juego cuyo valor esperado, en cierta situación, supera el precio. Casi todas las historias del bloque pasan por ahí, y por eso importa entender el cálculo.

El valor esperado no es una predicción para un boleto. Un boleto da o no da premio. El promedio solo aparece cuando hay muchas repeticiones, y aun entonces con fluctuaciones. De ahí la advertencia de que una ventaja matemática pequeña puede ser invisible en pocas jugadas.

### Premio bruto, premio neto, beneficio y ganancia por hora

Son cuatro cantidades distintas que la prensa confunde. El premio bruto es lo que se cobra antes de descontar nada. El premio neto es lo que queda tras los impuestos o retenciones que correspondan, que dependen del lugar y la fecha. El beneficio es lo que sobra después de restar todo lo gastado, empezando por el coste de los boletos. La ganancia por hora divide el beneficio entre el tiempo dedicado.

Un titular suele dar el bruto porque es el más grande. Una decisión informada necesita el beneficio. La figura de la cascada muestra esa diferencia con cifras ficticias: del bruto de 130.000 queda un beneficio de 4.000. La moraleja es que la pregunta «¿cuánto ganó?» no tiene respuesta hasta que se dice qué se está midiendo.

### Sesgo de supervivencia

Imagina que te cuentan solo las historias de los que ganaron. La imagen que te formas es que ganar es normal. Pero los que perdieron no salen en los periódicos, y son muchísimos más. A eso se llama sesgo de supervivencia: sacar conclusiones mirando solo lo que superó un filtro.

En loterías el filtro es la noticia. Con una cuenta se ve la diferencia entre sorprenderse y entender. Si cinco mil personas juegan y cada una tiene una pequeña probabilidad de acumular dos premios, es casi seguro que alguna lo logre. Esa persona será un caso célebre. No hace falta ningún método para explicarla, aunque tampoco se puede excluir uno solo por esa cuenta.

La analogía del cernidor ayuda: lo que queda en la malla es lo que atrajo tu atención, no una muestra de todo lo que cayó. El límite está en que el sesgo no demuestra que no haya método, solo que la historia no lo prueba.

### Diseño del juego y fallos de diseño

Una lotería es un conjunto de reglas: cuánto cuesta, cómo se reparten los premios, qué pasa si nadie acierta, cuántos boletos se pueden comprar. Un fallo de diseño es una combinación de reglas que produce algo que el organizador no quería, como un valor esperado mayor que el precio en ciertas circunstancias, o una relación entre un dato visible y un resultado oculto.

Estudiar fallos no es cazar atajos. Es entender por qué los reguladores revisan las reglas y por qué los organizadores cambian formatos. Los fallos de diseño son, además, un excelente material de enseñanza, porque obligan a plantear el cálculo completo en lugar de repetir una frase.

### Escalera de evidencia

No todas las fuentes pesan igual. La figura de la escalera ordena cinco tipos: el rumor, la prensa o la divulgación, el testimonio de los protagonistas, el informe oficial o documento, y los datos primarios con una reconstrucción. Cuanto más arriba, más cerca del hecho y más fácil de comprobar.

La escalera se usa con dos reglas. La primera es subir siempre que se pueda: si una cifra viene de un artículo, buscar de dónde la sacó el artículo. La segunda es no confundir peldaño con verdad: un informe oficial puede tener errores, y por eso se mira también su fecha y su vigencia. Una cifra que no se puede subir de peldaño se rotula «por verificar» y no se usa como base de nada.

### Hipótesis explícitas y análisis de sensibilidad

Toda reconstrucción matemática de un caso se apoya en supuestos: cuántos boletos se vendieron, qué impuestos se aplicaron, si el premio se compartió. Escribirlos de forma explícita permite revisarlos. Y variarlos de forma ordenada permite ver cuánto depende la conclusión de cada uno.

Eso es un análisis de sensibilidad. Se cambia un supuesto cada vez y se mira cuánto se mueve el resultado. Si la conclusión cambia de signo con un cambio pequeño, la conclusión es frágil y conviene decirlo. Si resiste, se puede afirmar con más confianza, siempre «bajo estas hipótesis».

### Causalidad frente a coincidencia temporal

Que un cambio de reglas ocurra después de un episodio llamativo es una coincidencia temporal. Para decir que fue por ese episodio hacen falta más cosas: un documento que lo diga, ausencia de otras causas plausibles y coherencia con el calendario. La clase sobre Irlanda 1992 entrena ese filtro.

Una analogía: si el gallo canta y sale el sol, nadie piensa que el gallo lo causa, porque sabemos el mecanismo. En historia de reglas el mecanismo es menos claro y la tentación mayor. El límite de la analogía es que, a veces, el episodio sí fue la causa, y entonces la tarea es demostrarlo, no negarlo por sistema.

### Divulgación responsable

Cuando alguien analiza un producto y encuentra un defecto, tiene opciones. Puede avisar al responsable, puede publicarlo todo o puede aprovecharlo. La práctica aceptada como responsable es avisar, dar un plazo razonable y, al publicar, describir el problema en general sin dar un procedimiento para abusar. Esta guía sigue esa regla: los análisis son conceptuales y no se explica cómo explotar nada.

## Ejemplos guiados

Los números de los ejemplos 1 a 5 se han comprobado con código antes de escribirlos. Todos pertenecen a loterías y grupos ficticios, inventados para practicar. Ninguno reproduce un caso real, y ninguno es una recomendación de apuesta.

### Ejemplo 1: contar boletos y probabilidades por nivel de premio

Una lotería ficticia pide elegir 6 números entre 40. Cada boleto cuesta 2 unidades. Calculemos cuántos boletos distintos hay y con qué probabilidad se acierta cada nivel.

Paso 1: el total es $C(40,6) = 3.838.380$. Paso 2: acertar exactamente $k$ números significa elegir $k$ de los 6 premiados y $6-k$ de los 34 no premiados, de modo que los casos favorables son $C(6,k) \cdot C(34,6-k)$. Paso 3: se divide entre el total.

Con $k=6$ hay 1 caso favorable, y la probabilidad es 1 entre 3.838.380, unas 0,00000026. Con $k=5$ hay 204 casos, y la probabilidad es 0,0000531. Con $k=4$ hay 8.415 casos y la probabilidad es 0,00219. Con $k=3$ hay 119.680 casos y la probabilidad es 0,03118, es decir, un 3,1 por ciento.

Cubrir todas las combinaciones costaría $3.838.380 \cdot 2 = 7.676.760$ unidades. Esa es la cifra con la que habría que comparar el premio mayor esperado, y aun así quedaría el riesgo de compartirlo.

```python
from math import comb
n = comb(40, 6)
print(n, n * 2)
for k in (6, 5, 4, 3):
    c = comb(6, k) * comb(34, 6 - k)
    print(k, c, c / n)
```

### Ejemplo 2: valor esperado y punto de equilibrio con un reparto extraordinario

Seguimos con la lotería ficticia. Supongamos que los premios fijos son 5 por acertar 3 números, 100 por acertar 4 y 3.000 por acertar 5. Dejamos fuera el premio mayor para simplificar.

Paso 1: el aporte de cada nivel es la probabilidad por el premio. Con 3 aciertos: 0,03118 por 5 da 0,1559. Con 4 aciertos: 0,00219 por 100 da 0,2192. Con 5 aciertos: 0,0000531 por 3.000 da 0,1594. Paso 2: la suma es 0,5346 por boleto. El boleto cuesta 2, de modo que en condiciones normales se recupera algo más de una cuarta parte, sin contar el premio mayor.

Paso 3: imaginemos una regla ficticia por la que, cuando el premio mayor no tiene ganador, se reparten 2.500.000 unidades entre los niveles inferiores. Si se venden $S$ boletos, el aporte extra por boleto es aproximadamente $2.500.000 / S$. Con $S = 1.000.000$ el extra es 2,5 y el valor esperado sube a 3,03, por encima del precio de 2. Con $S = 2.000.000$ el extra es 1,25 y el valor esperado es 1,78, por debajo del precio.

Paso 4: el punto de equilibrio es el $S$ en que el valor esperado iguala al precio. Se resuelve $2.500.000 / S = 2 - 0,5346$, lo que da $S \approx 1.705.989$ boletos. Si se venden más, el reparto se diluye y la ventaja desaparece.

La lección es que la ventaja de un juego así depende de cuánta gente compra, y que se limita a la situación en que ocurre el reparto. Además, un valor esperado mayor que el precio no es un beneficio seguro: hay varianza, hay costes y hay reglas. Es un ejercicio de cálculo, no una recomendación.

```python
from math import comb
n = comb(40, 6)
pr = {3: 5, 4: 100, 5: 3000}
base = sum(comb(6, k) * comb(34, 6 - k) / n * v for k, v in pr.items())
R = 2_500_000
print(base, base + R / 1_000_000, base + R / 2_000_000, R / (2 - base))
```

### Ejemplo 3: por qué una coincidencia asombrosa es casi segura

Cinco mil personas ficticias compran cada una diez boletos independientes. Cada boleto tiene una probabilidad de 0,01 de dar un premio. ¿Qué probabilidad hay de que una persona concreta tenga al menos dos premios?

Paso 1: el número de premios de una persona sigue un reparto binomial con $n=10$ y $p=0{,}01$. Paso 2: es más cómodo calcular el complemento: la probabilidad de cero premios es $0{,}99^{10} \approx 0{,}9044$ y la de uno es $10 \cdot 0{,}01 \cdot 0{,}99^{9} \approx 0{,}0914$. Paso 3: «al menos dos» es $1 - 0{,}9044 - 0{,}0914 \approx 0{,}0043$. El cálculo exacto da 0,004266.

Paso 4: entre 5.000 personas, el número esperado con dos o más premios es $5.000 \cdot 0{,}004266 \approx 21{,}3$. Y la probabilidad de que no haya ninguna es $(1-0{,}004266)^{5.000}$, un número minúsculo, de modo que la de que haya al menos una es 0,9999999995.

La conclusión es que, en un grupo grande, «alguien con varios premios» es casi seguro. Si luego el nombre de esa persona se hace famoso, se puede construir una leyenda con un método detrás. El cálculo no dice que no exista un método; dice que la historia no lo prueba. Por eso hay que mirar a todos los que jugaron, no solo al que ganó.

```python
from math import comb
p, T = 0.01, 10
q = sum(comb(T, j) * p**j * (1 - p)**(T - j) for j in range(2, T + 1))
print(q, 5000 * q, 1 - (1 - q) ** 5000)
```

### Ejemplo 4: del premio bruto a la ganancia neta

Un grupo ficticio gasta 100.000 unidades en boletos a lo largo de un año y cobra 130.000 en premios brutos. Supongamos un impuesto hipotético del 20 por ciento sobre los premios, solo para el ejercicio. Dedica 2.000 horas al trabajo de comprar, revisar y cobrar.

Paso 1: el bruto es 130.000. Paso 2: el impuesto hipotético es 130.000 por 0,2, es decir, 26.000, y quedan 104.000. Paso 3: se resta lo gastado: 104.000 menos 100.000 deja 4.000. Paso 4: el rendimiento sobre lo gastado es 4.000 entre 100.000, un 4 por ciento. Paso 5: por hora, 4.000 entre 2.000 son 2 unidades.

Ahora se mide la fragilidad del resultado. Si el impuesto hipotético fuera del 25 por ciento, quedarían 97.500 y el resultado sería de menos 2.500, una pérdida. La conclusión «hubo ganancia» depende de un supuesto que el titular no menciona. Y aún faltaría restar los desplazamientos, el tiempo de otras personas y cualquier otro coste.

El ejemplo enseña tres cosas: que se debe preguntar siempre «¿bruto o neto?», que el tipo impositivo concreto de un lugar y fecha debe verificarse con el texto vigente, y que una ganancia pequeña puede ser inferior a lo que supone el trabajo.

```python
bruto, gasto, tasa = 130_000, 100_000, 0.20
neto = bruto * (1 - tasa)
print(neto - gasto, (neto - gasto) / gasto, (neto - gasto) / 2000)
print(bruto * 0.75 - gasto)
```

### Ejemplo 5: un patrón visible en un billete ficticio

Un lote ficticio tiene 10.000 billetes rascables. De ellos, 500 son premiados, es decir, un 5 por ciento. Un analista observa que cierto dibujo visible aparece en 400 de los billetes premiados y en 600 de los no premiados.

Paso 1: los billetes con el dibujo son $400 + 600 = 1.000$. Paso 2: la probabilidad de premio entre ellos es $400 / 1.000 = 0{,}40$. Paso 3: la tasa base era 0,05, de modo que el dibujo multiplica por 8 la probabilidad. Paso 4: por contraste, entre los billetes sin dibujo, 100 son premiados de 9.000, que es un 1,1 por ciento.

Esto se llama probabilidad condicionada. La probabilidad de premio dado el dibujo es muy distinta de la tasa base. En un producto bien diseñado no debería haber ninguna relación entre lo visible y lo oculto. Si la hay, es un defecto, y el responsable debe saberlo.

La acción correcta del analista es informar al responsable con cifras agregadas, no publicar un procedimiento. Esta guía se detiene aquí a propósito: el ejemplo enseña a detectar la dependencia, no a explotarla.

```python
con, premiados_con = 1000, 400
sin, premiados_sin = 9000, 100
print(premiados_con / con, premiados_sin / sin, (premiados_con / con) / 0.05)
```

### Ejemplo 6: separar hecho, testimonio e interpretación

Este ejemplo no es numérico. Se resuelve un caso de análisis sobre un texto ficticio. Imagina un artículo que dice: «El grupo ganó una fortuna con un método secreto, según contó uno de sus miembros a una revista. Un informe oficial posterior recomendó cambiar las reglas».

Paso 1: se trocea la frase en afirmaciones simples. A: el grupo ganó una fortuna. B: usó un método secreto. C: un miembro lo contó a una revista. D: un informe oficial recomendó cambiar las reglas.

Paso 2: se clasifica cada una. C es un hecho de segundo nivel: dice que hubo una entrevista, y se comprueba buscando la revista. D es una afirmación que se comprueba con el informe, y se sube a la parte alta de la escalera. A mezcla dos cosas: «fortuna» es una valoración y no una cifra; hay que preguntar si es premio bruto o beneficio. B es un testimonio sobre algo oculto, y no se puede comprobar mientras el método sea secreto.

Paso 3: se anota qué falta. De A, la cifra y su definición. De B, cualquier documento. De D, la fecha y el alcance del informe. Paso 4: se redacta una versión honesta: «Un miembro afirma haber usado un método no descrito. Existe un informe oficial por verificar que recomienda cambios de reglas. Las ganancias no están cuantificadas».

La versión honesta es menos vistosa, pero cada palabra puede defenderse. Ese es el estándar del bloque.

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten al estudiar este tema. Reconocerlos antes es la mejor vacuna.

El primero es confundir premio con ganancia. Un titular que dice «ganó un millón» no dice cuánto gastó, cuánto pagó de impuestos ni cuánto tardó. La corrección es preguntar por las cuatro cantidades: bruto, neto, beneficio y ganancia por hora.

El segundo es el sesgo de supervivencia. Se estudian los que ganaron y se concluye que el método funciona. La corrección es preguntar cuántos lo intentaron, y buscar los casos que no salieron en la prensa.

El tercero es creer que cubrir todas las combinaciones garantiza beneficio. Garantiza acertar, no ganar dinero: puede haber otros ganadores con quienes compartir, costes de compra y límites legales. La corrección es comparar el premio esperado con el coste de cubrir todo.

El cuarto es la falacia del jugador, que consiste en pensar que lo que no ha salido tiene que salir. En un sorteo genuinamente aleatorio no hay memoria. La corrección es calcular la probabilidad de cada nivel de premio y ver que no depende del historial.

El quinto es creer que la inteligencia artificial o la computación cuántica pueden predecir un sorteo aleatorio. No pueden: no hay información que extraer de un proceso genuinamente aleatorio. Lo que sí pueden es ayudar a analizar defectos de diseño, que es otro asunto.

El sexto es tratar un testimonio como un documento. Quien cuenta su propia historia tiene intereses, memoria falible y una versión que defender. La corrección es subir en la escalera hasta encontrar un documento.

El séptimo es la causalidad por simple orden temporal. Un cambio de reglas posterior a un caso no prueba que el caso lo provocara. La corrección es pedir un documento del propio organizador que explique el cambio.

El octavo es comparar cifras de épocas distintas sin conversión. Mil unidades de hace siglos no son mil unidades de hoy. La corrección es rotular moneda, fecha y supuesto, y admitir la incertidumbre.

El noveno es rellenar un hueco con una conjetura plausible. Es lo más peligroso, porque la conjetura se repite hasta parecer un dato. La corrección es dejar la casilla en blanco y rotularla «por verificar».

El décimo es creer que una ventaja de valor esperado es dinero seguro. Hay varianza, hay costes, hay límites y hay normas que cambian. La corrección es hacer análisis de sensibilidad y no concluir más de lo que los supuestos permiten.

Y un malentendido de fondo: pensar que estudiar estos casos es aprender a apostar. El objetivo es el contrario. Es aprender a leer una promesa de ganancia con las preguntas de un perito, y a notar cuándo una historia no tiene detrás una cuenta.

## Glosario bilingüe

- **Lotería / lottery**: juego de azar en el que se asignan premios mediante un sorteo.
- **Combinación / combination**: selección de elementos sin importar el orden.
- **Probabilidad clásica / classical probability**: casos favorables entre casos posibles, si son igual de probables.
- **Valor esperado / expected value**: promedio de lo que se cobraría por boleto en muchas repeticiones.
- **Premio bruto / gross prize**: importe cobrado antes de descontar nada.
- **Premio neto / net prize**: importe tras impuestos o retenciones aplicables.
- **Beneficio / profit**: lo que queda tras restar todos los costes, incluido el de los boletos.
- **Sesgo de supervivencia / survivorship bias**: error de concluir mirando solo los casos que superaron un filtro.
- **Reparto del bote a niveles inferiores / roll-down**: regla por la que un premio mayor sin ganador se distribuye entre niveles inferiores.
- **Fallo de diseño / design flaw**: combinación de reglas que produce un efecto no previsto.
- **Probabilidad condicionada / conditional probability**: probabilidad de un suceso sabiendo que ocurrió otro.
- **Tasa base / base rate**: frecuencia general de un suceso antes de mirar información adicional.
- **Fuente primaria / primary source**: documento o dato más cercano al hecho estudiado.
- **Testimonio / testimony**: relato de un protagonista o testigo.
- **Análisis de sensibilidad / sensitivity analysis**: estudio de cómo cambia un resultado al variar los supuestos.
- **Divulgación responsable / responsible disclosure**: práctica de avisar al responsable de un defecto antes de publicarlo.
- **Regulador / regulator**: organismo que fija o vigila las reglas de un sector.
- **Jurisdicción / jurisdiction**: territorio o ámbito en el que rige una norma.
- **Vigencia / validity period**: periodo durante el que una norma está en vigor.
- **Hipótesis / assumption**: supuesto explícito del que depende un cálculo.
- **Varianza / variance**: medida de cuánto se dispersan los resultados alrededor del promedio.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás contar los boletos distintos de una lotería sencilla, calcular la probabilidad de cada nivel de premio y obtener el valor esperado por boleto. Podrás explicar por qué ese valor suele quedar por debajo del precio y qué tendría que ocurrir para que lo superara en alguna situación.

Podrás separar premio bruto, premio neto, beneficio y ganancia por hora, y rehacer la cuenta de un titular con supuestos explícitos. Podrás explicar con un cálculo por qué una coincidencia asombrosa en un grupo grande es casi segura, y reconocer el sesgo de supervivencia en una historia.

Podrás ordenar fuentes en la escalera de evidencia, citar una afirmación con su fecha y su vigencia, y rotular «por verificar» lo que no hayas comprobado. Podrás comparar dos informes que discrepan y localizar el origen de la diferencia.

Podrás distinguir causalidad de coincidencia temporal al leer un cambio de reglas, y explicar qué es la divulgación responsable de un defecto. Podrás construir una matriz de fuentes por caso y mantenerla honesta.

Y, por encima de todo, podrás leer una promesa de ganancia con las preguntas de un perito: ¿qué se mide?, ¿quién lo dice?, ¿cuántos faltan en la historia?, ¿qué supuestos sostienen la cuenta?

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con los nombres propios, porque las personas son la puerta de entrada. La Condamine y Voltaire plantean el problema del relato: qué se sabe de verdad de un episodio lejano. Mandel introduce la idea de cubrir combinaciones y obliga a hacer la cuenta completa. Klincewicz añade la pregunta por las reglas y su cambio.

Selbee y Harvey llevan la discusión a la rentabilidad y a la metodología: cuánto se cobró, cuánto se gastó y si se puede reconstruir lo que se hizo. Ginther muestra la fuerza del azar en un grupo grande, y Srivastava el caso del defecto de diseño y de la comunicación responsable. Rook TX y los métodos no confirmados enseñan a convivir con lo que no se sabe.

La segunda fase cambia de mirada. En lugar de seguir a las personas, sigue a los métodos. La lotería francesa y el contexto fiscal explican por qué se diseña un juego. Irlanda y Cash WinFall muestran cómo cambian los formatos y qué dicen los informes oficiales. Las clases sobre premios y ganancias, auditoría de cifras y sesgo de supervivencia formalizan las preguntas que ya se venían haciendo.

Las tres últimas clases cierran el círculo. Los controles regulatorios explican cómo responde el sistema. La reconstrucción bajo hipótesis enseña a hacer cuentas honestas con datos incompletos. Y la matriz de fuentes por caso reúne todo en una herramienta de trabajo que se puede reutilizar en otros temas.

Si miras el mapa del principio, verás que casi cada clase de la segunda fase generaliza algo que antes se vio en un caso. Es deliberado: la idea es que cada método aparezca primero en una historia concreta y luego como herramienta general, de modo que se recuerde y se pueda aplicar a casos nuevos.

## Debates abiertos y límites

Este bloque toca terrenos donde hay discusiones legítimas y datos que cambian. Conviene conocerlos para no convertir una opinión en un dogma.

Un primer asunto es cuánta ventaja matemática hace falta para que algo sea «rentable». Un valor esperado mayor que el precio puede no compensar el tiempo, el riesgo y los costes. Distintas personas ponen el umbral en lugares distintos, y la matemática no lo decide por sí sola.

Un segundo asunto es la ética del análisis de defectos. Algunos opinan que publicar un defecto presiona al responsable para corregirlo. Otros, que da un arma a quien quiera abusar. La práctica de la divulgación responsable intenta un camino intermedio, pero no hay un acuerdo universal sobre los plazos ni sobre qué detalles se pueden publicar.

Un tercer asunto es la causalidad de los cambios de reglas. Casi nunca hay un documento que lo diga todo, y los historiadores discrepan. El bloque enseña a mantener la duda sin caer en el escepticismo vacío.

Hay también límites que no dependen de opiniones. Las cifras monetarias y jurídicas de los casos reales deben verificarse con fuente primaria y vigencia. Ninguna tasa, norma o cobertura es universal: depende de jurisdicción, de fecha y de texto vigente. Los ejemplos de esta guía son ficticios, y sus resultados dependen de sus supuestos.

Cabe recordar, por último, el límite de la técnica. Ni los métodos estadísticos ni la inteligencia artificial ni la computación cuántica predicen un sorteo genuinamente aleatorio. Lo que se puede estudiar con provecho son los diseños, las reglas, las fuentes y los sesgos de la narración. Nada de lo dicho es una recomendación de apuesta ni asesoría financiera, tributaria o jurídica personalizada.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes clases. Las de la segunda fase dan por sabidas las de la primera. Una rutina de cinco pasos por clase funciona bien.

Primero, lee la pregunta de la clase y anota qué crees saber. Segundo, lee la explicación y subraya cada afirmación que sea un hecho concreto. Tercero, para cada una pregunta «¿qué fuente lo respalda?» y márcala como verificada o por verificar. Cuarto, resuelve a mano los ejemplos numéricos antes de mirar la solución y compruébalos con el código. Quinto, haz la autoevaluación y vuelve a la explicación solo para lo que fallaste.

Mantén una ficha por caso con cuatro campos: afirmación, fuente, fecha y estado. Esa ficha será tu matriz de fuentes de la última clase, y es mejor construirla poco a poco que de golpe. Cuando no tengas fuente, deja el campo en blanco y escribe «por verificar». No lo rellenes con lo que «seguro que fue».

Dedica más tiempo de comprensión a las ocho primeras clases, donde se asientan el contar, el valor esperado y la separación de premio y beneficio. Dedica más práctica a las de profundización, donde se aplica el método a casos y a cifras. Si una clase se resiste, avanza y vuelve: muchas ideas se aclaran con el uso.

Usa la técnica de explicarlo en voz alta a alguien que no conoce los casos. Si no puedes explicar por qué un titular mezcla bruto y neto, falta algo. Y recuerda practicar un poco cada día, porque el hábito de preguntar por la fuente se afianza con repetición y con ejemplos variados.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintiséis clases en su secuencia, con los ejercicios hechos a mano. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo repetirla. Y puedes resolver sin ayuda los seis ejemplos guiados, explicando por qué es válido cada paso.

Como prueba final, intenta lo siguiente sin mirar. Calcula cuántos boletos distintos tiene una lotería de seis números entre cuarenta y la probabilidad de acertar tres. Calcula el valor esperado de un boleto con una tabla de premios inventada. Rehace la cuenta de un titular ficticio separando bruto, neto y beneficio. Explica con un cálculo por qué en un grupo grande aparece casi seguro alguien con varios premios. Ordena cinco fuentes en la escalera de evidencia. Y redacta una fila de la matriz de fuentes con el estado «por verificar» donde corresponda.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las veintiséis clases de B37 son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

## Referencias

- Pierre-Simon Laplace, *Essai philosophique sur les probabilités*: obra clásica de divulgación sobre la probabilidad y su interpretación. Consulta en línea no verificada de la edición concreta.
- William Feller, *An Introduction to Probability Theory and Its Applications*, vol. 1: texto clásico que cubre combinatoria, probabilidad discreta y valor esperado. Consulta en línea no verificada de la edición.
- Documentación oficial de Python sobre los módulos matemático (función de combinaciones) y de fracciones: consulta en línea no verificada de la versión usada.
- Los informes oficiales, sentencias, normas y notas de los organizadores de cada caso (por ejemplo, el informe de la inspección general citado en el temario): no se han consultado en esta redacción; deben localizarse y verificarse con fuente primaria, fecha y vigencia.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B36 Orígenes históricos](../B36/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B38 Matemáticos de casinos →](../B38/README.md)**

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
