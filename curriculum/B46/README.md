<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 46 — Casinos y ruleta

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1025 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1025-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B45 Loterías de Asia y Oceanía](../B45/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B47 Juegos de cartas →](../B47/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 46 — Casinos y ruleta](../../assets/diagramas/bloques/B46.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia la ruleta como un sistema que se puede describir con probabilidad y también como un objeto físico que se puede medir. No es un curso para apostar. No enseña a ganar, ni a «entrar con ventaja», ni a elegir dónde poner una ficha. Es un bloque de análisis: queremos entender qué es una rueda, qué reglas la rodean, qué dice la matemática sobre sus resultados y qué papel juegan la inspección, la historia y la prudencia.

La ruleta es un laboratorio excelente por una razón sencilla. Tiene muy pocos resultados posibles, todos bien definidos, y unas reglas de pago escritas. Eso permite hacer cuentas exactas con fracciones, sin aproximaciones. En otros fenómenos, como el clima o los mercados, hay que estimar casi todo. Aquí, en el modelo ideal, se puede calcular casi todo.

Pero un modelo ideal no es la realidad. Una rueda real es de madera, metal y plástico. Se desgasta, se nivela mal, se inspecciona, se sustituye. Por eso el bloque tiene dos caras que se miran entre sí. La primera es el modelo: espacio de resultados, probabilidades, pagos, esperanza, varianza. La segunda es la verificación: qué se observa, con qué instrumentos, con qué error y cuándo una desviación es solo ruido.

El bloque se organiza en tres movimientos. En el primero conocemos las dos ruedas más citadas, la europea y la americana, y escribimos su espacio muestral. En el segundo medimos la ventaja de la casa, la volatilidad y la independencia de los giros, y desmontamos las ideas erróneas más repetidas. En el tercero hablamos de la mecánica, de las certificaciones, de las ruletas digitales, de las simulaciones y del riesgo económico de las personas reales.

Hay una idea que atraviesa todo: que algo sea **calculable** no significa que sea **recomendable**. Con las mismas cuentas con que un matemático descubre que una apuesta pierde, en promedio, una fracción fija de lo apostado, una persona puede entender por qué jugar tiene un costo esperado. Ese resultado no es una invitación ni una prohibición. Es información, y la información se usa para decidir con claridad, o para decidir no jugar.

Una advertencia de honestidad sobre el estado del trabajo. El temario de las veintitrés clases de este bloque está revisado, pero todas ellas son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio que explica el contenido y su lógica, no una clase terminada ni revisada por una persona independiente.

Una segunda advertencia, esta vez sobre datos concretos. En este bloque aparecen cifras que salen de un modelo ideal, como una probabilidad de uno entre treinta y siete. Esas cifras se pueden comprobar con código y con papel. En cambio, no encontrarás aquí fechas de origen, nombres de casinos ni listas de leyes. Cuando una afirmación depende de una fuente histórica o de una norma vigente, el texto lo dice y te invita a verificarla con la fuente primaria, porque la vigencia y la jurisdicción cambian.

## Por qué está en ese lugar de la ruta

B46 exige dos bloques previos: [B16](../B16/README.md), de probabilidad clásica, y [B18](../B18/README.md), de variables aleatorias. La justificación es casi directa. Para entender una ruleta hace falta contar casos favorables entre casos posibles, que es la probabilidad clásica. Y para entender un pago hace falta pensar en una cantidad que depende del azar, con su promedio y su dispersión, que es una variable aleatoria.

Dicho con una imagen: B16 te da el mapa de la rueda y B18 te da la forma de poner números a lo que ocurre sobre ella. Sin B16 no sabrías por qué la probabilidad de un número es uno entre treinta y siete. Sin B18 no tendrías el lenguaje de la esperanza y la varianza, que es justo lo que permite hablar de margen de casa y de volatilidad.

El bloque se apoya además en hábitos que vienen de antes. Del primer bloque de aritmética toma el cuidado con las fracciones y los porcentajes. De la probabilidad toma la idea de independencia. De la variable aleatoria toma el cálculo de promedios ponderados. No se vuelven a enseñar desde cero, pero se repasan en contexto cuando hacen falta.

También hay una razón de método. La justificación del bloque dice que la ruleta se estudia como sistema probabilístico y físico auditado, no como entrenamiento de apuestas. Esa frase fija el tono: aquí se audita, se mide, se compara, se separa lo que es hecho de lo que es opinión. Es un buen lugar de la ruta para practicar la mirada crítica, porque el tema está lleno de mitos que suenan convincentes y se pueden desarmar con cuentas sencillas.

Por último, el bloque funciona como puente. Después de él, ideas como el valor esperado negativo, la ruina del jugador o la diferencia entre una desviación del azar y un defecto real aparecen en otros contextos: control de calidad, seguros, simulación y decisiones bajo incertidumbre. La ruleta es el ejemplo más limpio para aprenderlas una vez y reutilizarlas muchas.

## Antes de empezar

Necesitas tres cosas. La primera es manejar fracciones y porcentajes con comodidad: saber que uno entre treinta y siete es, aproximadamente, 2,70 %. La segunda es recordar cómo se calcula un promedio ponderado, es decir, multiplicar cada valor por su probabilidad y sumar. La tercera es leer sin miedo un fragmento corto de Python. No hace falta programar: el código sirve para comprobar números, no para impresionar.

Conviene fijar de entrada el vocabulario mínimo. Una **casilla** es cada uno de los huecos numerados donde puede caer la bola. Una **apuesta** es la elección de un conjunto de casillas, con una cantidad asociada. El **pago** es lo que se devuelve si el resultado cae en ese conjunto. La **esperanza** de un pago es su promedio a largo plazo bajo un modelo. La **varianza** mide cuánto se dispersan los pagos alrededor de ese promedio. Todos estos términos se explican de nuevo cuando llegue su clase.

Una cuestión de seguridad intelectual. Todos los casos de este bloque son ficticios o de modelo. No se usan datos de personas, ni cuentas, ni operadores reales, ni transacciones. Las simulaciones son neutrales: sirven para ver cómo se comporta el riesgo, no para encontrar una táctica. Si en algún momento sientes que una cuenta te «da una pista» para jugar, detente: esa lectura es justo el error que el bloque quiere ayudarte a evitar.

Un hábito útil durante todo el bloque es separar tres planos. El plano del **modelo** pregunta qué pasaría en una rueda ideal. El plano de la **observación** pregunta qué se midió y con qué error. El plano de la **decisión** pregunta qué conviene hacer con esa información, y aquí el bloque se limita a explicar el riesgo y las medidas de protección. Mezclar los tres planos es la fuente de casi todos los malentendidos.

Y una nota sobre el tono con el que conviene leer. El tema atrae porque despierta fantasías de ganar. Léelo con la curiosidad de quien desarma un reloj: te interesa cómo funciona, no cuánto podría dar. Si algún día tú o alguien cercano siente que el juego deja de ser un pasatiempo, la clase de juego responsable de este bloque habla de ello con detalle, y buscar ayuda profesional local es siempre una buena decisión.

## Mapa del bloque

El bloque tiene veintitrés clases repartidas en dos fases. La primera, de **núcleo conceptual**, tiene diez clases: las dos ruedas, el espacio muestral, el sesgo físico, la independencia, el margen de casa, la volatilidad, la inspección mecánica, la historia y el juego responsable. La segunda, de **profundización y transferencia**, tiene trece clases que afinan lo anterior: reglas publicadas, categorías de resultados, distribuciones de pagos, esperanza y varianza, dependencia bajo hipótesis, desviación frente a sesgo, instrumentos de certificación, condiciones de observación, sistemas de progresión, ruletas digitales, comparación de reglas, simulaciones neutrales y riesgo económico.

El diagrama siguiente muestra cómo se apoyan las ideas. Una flecha significa «ayuda a entender a». Las dos entradas de arriba, las ruedas y el espacio muestral, alimentan a todo lo demás.

```mermaid
flowchart TD
  RE[Ruleta europea] --> EM[Espacio muestral]
  RA[Ruleta americana] --> EM
  EM --> IN[Independencia]
  EM --> CA[Categorías de resultados]
  CA --> DP[Distribución de pagos]
  DP --> EV[Esperanza y varianza]
  EV --> MC[Margen de casa]
  EV --> VO[Volatilidad]
  IN --> SP[Sistemas de progresión y falacias]
  MC --> SP
  VO --> RE2[Riesgo económico y protección]
  MC --> RE2
  SF[Sesgo físico] --> DM[Desviación frente a sesgo]
  IN --> DM
  DM --> OB[Condiciones de observación y error]
  OB --> IM[Inspección mecánica]
  IM --> CM[Certificación mecánica]
  CM --> RD[Digitales frente a mecánicas]
  HI[Historia y reglas] --> CR[Comparación de reglas]
  RE --> HI
  CR --> SM[Simulaciones neutrales]
  EV --> SM
  RE2 --> JR[Juego responsable]
```

La primera figura compara las dos ruedas casilla por casilla y traduce la diferencia en un número: el margen de casa. Una casilla más cambia la pérdida esperada de una apuesta a número pleno de un 2,70 % a un 5,26 %. Es el resultado central de las dos primeras clases y vuelve una y otra vez en el bloque.

![Casillas de la ruleta europea y americana, con la pérdida esperada por unidad apostada a número pleno](../../assets/diagrams/B46/01-casillas-y-margen.svg)

Fíjate en que las casillas verdes son las responsables de todo. Las apuestas a color, a paridad o a mitad nunca las cubren, y por eso un pago «justo» de uno a uno no es realmente justo. Más adelante veremos que la misma lógica explica el margen en cualquier otra apuesta, y que ciertas reglas especiales, que dependen de la mesa y de la norma vigente, pueden reducirlo.

La segunda figura trata de otra pregunta: cuándo un conteo raro es solo azar y cuándo podría señalar un defecto de la rueda. Dibuja la distribución de las veces que sale una casilla en 3.700 giros de una rueda ideal y marca la zona en la que cae casi todo lo normal. El conteo A está dentro. El conteo B queda fuera y, aun así, no prueba nada por sí solo.

![Curva de la distribución del número de veces que sale una casilla en una rueda ideal, con dos conteos observados](../../assets/diagrams/B46/02-azar-o-sesgo.svg)

Esta figura es la base de las clases sobre sesgo físico, desviación muestral y condiciones de observación. Enseña algo que cuesta aceptar: en 37 casillas, es normal que alguna se aleje bastante del promedio. Por eso una anomalía hallada después de mirar todas las casillas vale mucho menos que una anomalía predicha antes de mirar.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B46-C01 — Ruleta europea](B46-C01.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C02 — Ruleta americana](B46-C02.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C03 — Espacio muestral](B46-C03.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C04 — Sesgo físico](B46-C04.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C05 — Independencia](B46-C05.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C06 — Margen de casa](B46-C06.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C07 — Volatilidad](B46-C07.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C08 — Inspección mecánica](B46-C08.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C09 — Historia](B46-C09.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C10 — Juego responsable](B46-C10.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C11 — Historia de ruedas y reglas](B46-C11.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C12 — Espacios de resultados y categorías](B46-C12.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C13 — Distribuciones de pagos hipotéticos](B46-C13.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C14 — Esperanza y varianza de pagos](B46-C14.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C15 — Dependencia y sesgo bajo hipótesis](B46-C15.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C16 — Diferencia entre desviación muestral y sesgo físico](B46-C16.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C17 — Instrumentos de certificación mecánica](B46-C17.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C18 — Condiciones de observación y error](B46-C18.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C19 — Sistemas de progresión y falacias](B46-C19.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C20 — Ruletas digitales frente a mecánicas](B46-C20.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C21 — Comparación de reglas publicadas](B46-C21.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C22 — Simulaciones neutrales de riesgo](B46-C22.md) | 📝 ficha (por desarrollar) | B16, B18 |
| [B46-C23 — Riesgo económico y medidas de protección](B46-C23.md) | 📝 ficha (por desarrollar) | B16, B18 |
<!-- clases:fin -->

## Clase por clase

Cada descripción responde a cinco preguntas: qué pregunta resuelve la clase, cuál es su idea central, un ejemplo breve, qué suele costar y con qué otras clases conecta. Describe lo que se estudia. Todas las clases de este bloque son fichas por desarrollar: su redacción completa y su revisión independiente están pendientes.

### B46-C01 — Ruleta europea

La pregunta de esta clase es qué es exactamente una ruleta europea y qué resultados admite. La idea central es que se trata de un conjunto de 37 casillas, numeradas del 0 al 36, donde el 0 es una casilla especial que no pertenece a ningún color ni a la paridad. La bola cae en una de ellas, y en el modelo ideal todas son igualmente posibles.

Un ejemplo breve: la probabilidad de que salga un número concreto es 1/37, aproximadamente 2,70 %. La probabilidad de que salga un número de un color dado es 18/37, cerca de 48,65 %, porque hay 18 casillas de cada color. Si sumas las probabilidades de rojo, negro y cero, obtienes 18/37 más 18/37 más 1/37, que es exactamente 1.

Lo que suele costar es distinguir «igualmente posibles» de «igualmente pagados». Las casillas tienen la misma probabilidad, pero una apuesta a un color cubre 18 casillas y una apuesta a un número cubre una, y eso cambia mucho cómo se reparten los pagos. La clase conecta con la siguiente, la ruleta americana, y con Espacio muestral, que formaliza el conjunto de resultados.

### B46-C02 — Ruleta americana

Aquí se pregunta qué cambia cuando la rueda tiene dos casillas especiales en lugar de una. La ruleta americana tiene 38 casillas: el 0, el 00 y los números del 1 al 36. La idea central es que añadir una casilla que nunca paga a las apuestas de color, paridad o número reduce la probabilidad de acertar sin cambiar los pagos habituales.

Un ejemplo breve: la probabilidad de un número pasa de 1/37 a 1/38, y la de un color pasa de 18/37 a 18/38, es decir, de 48,65 % a 47,37 %. Si el pago de un número sigue siendo 35 a 1, la pérdida esperada por unidad apostada pasa de 1/37 a 2/38, o sea, de 2,70 % a 5,26 %. La diferencia se debe a una sola casilla.

Lo que suele costar es la tentación de pensar que «una casilla más» es un detalle pequeño. Pequeño en casillas no es pequeño en efecto: se duplica casi la pérdida esperada. La clase comenta también que existen apuestas propias de esta rueda con un margen distinto, y que cada una debe analizarse con su pago publicado. Conecta con Ruleta europea, con Margen de casa y con Comparación de reglas publicadas.

### B46-C03 — Espacio muestral

La pregunta es qué es el conjunto de todos los resultados posibles y cómo se describe sin ambigüedad. El espacio muestral es esa lista completa, y cada resultado es un elemento suyo. En la ruleta europea, el espacio muestral es {0, 1, 2, …, 36}. En la americana añade el 00. La idea central es que todo lo demás, apuestas, probabilidades y pagos, se define como subconjuntos de ese espacio.

Un ejemplo breve: el evento «sale un número par distinto de cero» es el subconjunto {2, 4, …, 36}, con 18 elementos. El evento «sale un número mayor que 24» es {25, …, 36}, con 12 elementos. Su intersección tiene 6 elementos, los pares entre 26 y 36. Contar elementos es contar casos favorables.

Lo que suele costar es decidir qué cuenta como «el mismo resultado» y cómo tratar el cero, que es un resultado legítimo pero no pertenece a ciertas categorías. La clase prepara el terreno para Independencia, para las categorías de resultados y para todas las clases de pagos. Conecta con lo aprendido en probabilidad clásica de B16.

### B46-C04 — Sesgo físico

Esta clase pregunta si una rueda real puede favorecer unas casillas sobre otras y cómo se piensa esa posibilidad. Un sesgo físico es una desigualdad de probabilidades causada por una propiedad material del aparato: desnivel, desgaste, holgura. La idea central es que el modelo ideal es una hipótesis, no un hecho, y que desviarse de él es, en principio, posible.

Un ejemplo breve y puramente hipotético: si una casilla tuviera una probabilidad real de 1,2/37 en lugar de 1/37, en 3.700 giros se esperarían 120 apariciones en lugar de 100. Es una diferencia de 20 sobre una dispersión típica cercana a 9,9, algo difícil de distinguir del azar con tan pocos giros.

Lo que suele costar es entender que «posible» no es lo mismo que «frecuente» ni que «aprovechable». Un sesgo diminuto exige muchísimas observaciones para detectarse, y las reglas de inspección existen precisamente para que no se sostenga en el tiempo. La clase conecta con Inspección mecánica, con Dependencia y sesgo bajo hipótesis y con la clase que diferencia desviación muestral y sesgo físico.

### B46-C05 — Independencia

La pregunta es si lo que salió antes influye en lo que sale ahora. En un modelo ideal, los giros son independientes: el resultado de uno no cambia las probabilidades del siguiente. La idea central es que la rueda no tiene memoria. No sabe cuántas veces salió rojo ni cuánto «le toca» a otro color.

Un ejemplo breve: la probabilidad de cinco rojos seguidos en una rueda europea es (18/37) elevado a 5, que vale unos 2,72 %. Pero, dados ya cinco rojos, la probabilidad de que el sexto sea rojo sigue siendo 18/37, cerca de 48,65 %. La rareza de la racha completa no se transfiere al siguiente giro.

Lo que suele costar es la falacia del jugador, la creencia de que una racha obliga a un «equilibrio» inmediato. La ley de los grandes números habla de proporciones a largo plazo, no de compensaciones giro a giro. La clase conecta con Sistemas de progresión y falacias, con Dependencia bajo hipótesis y con la independencia estudiada en probabilidad.

### B46-C06 — Margen de casa

La pregunta es cuánto se pierde, en promedio, por cada unidad apostada. El margen de casa es la esperanza negativa del pago para quien apuesta, expresada como fracción de lo apostado. Su idea central es que no depende de la suerte de una noche, sino de la estructura de la apuesta: probabilidades y pagos.

Un ejemplo breve: en una apuesta a número pleno en la rueda europea, con pago de 35 a 1, se gana 35 con probabilidad 1/37 y se pierde 1 con probabilidad 36/37. La esperanza es 35/37 menos 36/37, es decir, menos 1/37, cerca de menos 2,70 %. En la rueda americana es menos 2/38, cerca de menos 5,26 %.

Lo que suele costar es interpretar el número. No significa que se pierda 2,70 % en cada giro, sino que, a muy largo plazo y en promedio, la pérdida tiende a esa fracción de lo apostado. En un giro concreto se gana o se pierde por completo. La clase conecta con Esperanza y varianza de pagos, con Volatilidad y con Riesgo económico y medidas de protección.

### B46-C07 — Volatilidad

La pregunta es cuánto se mueve el resultado alrededor del promedio. La volatilidad es la dispersión de los pagos, medida por la varianza o por su raíz, la desviación típica. Su idea central es que dos apuestas con el mismo margen pueden ser muy distintas en lo emocional y en lo económico, porque una agita mucho más el resultado.

Un ejemplo breve: una apuesta a rojo en la rueda europea tiene desviación típica cercana a 1,00 unidades por giro, mientras que una apuesta a un número tiene una cercana a 5,84. El promedio de ambas es el mismo, menos 1/37 por unidad, pero la segunda produce pagos raros y grandes y la primera, pagos frecuentes y pequeños.

Lo que suele costar es creer que menos volatilidad significa menos riesgo de perder. No es así: con pérdida esperada negativa, jugar más giros acerca el resultado al promedio, y eso, con una apuesta de baja volatilidad, vuelve casi segura la pérdida acumulada. La clase conecta con Margen de casa, con Distribuciones de pagos y con Riesgo económico.

### B46-C08 — Inspección mecánica

La pregunta es cómo se comprueba que una rueda real se parece al modelo. La inspección mecánica es el conjunto de revisiones físicas de nivel, simetría, desgaste, estado de las divisiones y funcionamiento. La idea central es que la confianza en una rueda no se declara: se construye con procedimientos repetibles y registrados.

Un ejemplo breve y genérico: una lista de comprobación puede incluir verificar que la superficie esté nivelada, que las divisiones de las casillas tengan una forma uniforme y que la bola recorra su pista sin obstáculos. Cada punto se anota con fecha y responsable. Qué puntos concretos exige un organismo y con qué frecuencia depende de la norma vigente, que debe consultarse en su fuente.

Lo que suele costar es entender que inspeccionar no es medir probabilidades, sino reducir las causas físicas de sesgo. La clase conecta con Sesgo físico, con Instrumentos de certificación mecánica y con Condiciones de observación y error.

### B46-C09 — Historia

La pregunta es de dónde viene el juego y cómo cambió. La clase estudia la historia de la ruleta como un caso para aprender a leer fuentes: qué se sabe con seguridad, qué se cuenta por tradición y qué es leyenda. La idea central es que la historia de un juego mezcla invención, regulación, comercio y cultura, y que cada afirmación debe tener fuente.

Un ejemplo breve de método: ante una frase del tipo «esta rueda se inventó por tal motivo», se pregunta quién lo afirma, cuándo, con qué documento y si otra fuente independiente coincide. No daremos aquí fechas ni nombres. Si una fecha te parece importante, verifícala con una fuente primaria o con una obra de historia reconocida.

Lo que suele costar es resistir las anécdotas redondas, que suenan bien y rara vez resisten una comprobación. La clase conecta con Historia de ruedas y reglas, con Comparación de reglas publicadas y con Juego responsable, porque la regulación nace de preocupaciones sociales.

### B46-C10 — Juego responsable

La pregunta es qué significa jugar sin que el juego haga daño. El juego responsable reúne conceptos y herramientas que protegen a las personas: límites de tiempo y de dinero, pausas, autoexclusión y acceso a ayuda profesional. La idea central es que, como el margen de la casa es negativo para quien apuesta, jugar es un gasto de ocio con un costo esperado, no una forma de ingreso.

Un ejemplo breve: si alguien decide un presupuesto de ocio de 50 unidades y apuesta 1 unidad por giro a rojo en una rueda europea, el costo esperado de 50 giros es unos 1,35 unidades. Pero la variabilidad es mucho mayor que ese promedio, y por eso el presupuesto se fija como pérdida máxima aceptable, no como expectativa.

Lo que suele costar es el autoengaño: recordar los aciertos y olvidar las pérdidas, o perseguir las pérdidas para recuperarlas. La clase no da consejos personalizados; presenta el marco y señala que ante dudas conviene hablar con profesionales y recursos locales. Conecta con Riesgo económico y medidas de protección y con Sistemas de progresión y falacias.

### B46-C11 — Historia de ruedas y reglas

La pregunta es cómo difieren las ruedas y las reglas entre lugares y épocas. La idea central es que «la ruleta» no es un único objeto: hay variantes de rueda, de pagos y de reglas especiales, y cada variante cambia las cuentas. La clase enseña a catalogarlas con una ficha estándar: número de casillas, pagos, trato del cero y reglas especiales.

Un ejemplo breve: dos mesas con la misma rueda de 37 casillas pueden diferir en lo que ocurre con las apuestas de pago uno a uno cuando sale el cero. Si una devuelve parte de la apuesta, la pérdida esperada para esa apuesta baja a la mitad, 1/74 en lugar de 1/37, cerca de 1,35 %. Esa regla existe solo en algunas mesas y debe verificarse en el reglamento vigente.

Lo que suele costar es no generalizar. Cada afirmación del tipo «la ruleta paga tanto» necesita su contexto. La clase conecta con Historia, con Comparación de reglas publicadas y con Margen de casa.

### B46-C12 — Espacios de resultados y categorías

La pregunta es cómo se agrupan los resultados en categorías sin perder información ni duplicar casos. Las categorías habituales son color, paridad, mitad, docena, columna y número. La idea central es que cada categoría es un subconjunto del espacio muestral, y que varias categorías pueden solaparse o dejar fuera el cero.

Un ejemplo breve: en la rueda europea, una docena tiene 12 casillas, una mitad tiene 18 y un color tiene 18. Una docena y una mitad pueden tener elementos en común, por ejemplo los números del 13 al 18. Contar bien las intersecciones evita errores como sumar dos veces el mismo caso.

Lo que suele costar es el cero, que queda fuera de casi todas las categorías, y la tentación de razonar con «mitades iguales». La clase conecta con Espacio muestral, con Distribuciones de pagos hipotéticos y con la probabilidad de uniones e intersecciones de B16.

### B46-C13 — Distribuciones de pagos hipotéticos

La pregunta es cómo se escribe, como variable aleatoria, lo que se gana o se pierde con una apuesta. Una distribución de pagos es la lista de valores posibles del pago y de la probabilidad de cada uno. La idea central es que, en este tema, el pago no se confunde con el resultado: el resultado es una casilla, el pago es una cantidad que depende de la apuesta elegida.

Un ejemplo breve: para una apuesta de una unidad a rojo en la rueda europea, el pago neto vale +1 con probabilidad 18/37 y −1 con probabilidad 19/37. Para un número pleno, vale +35 con probabilidad 1/37 y −1 con probabilidad 36/37. Las dos tablas ocupan dos líneas, pero cuentan historias muy distintas.

Lo que suele costar es mezclar pago bruto y pago neto, es decir, olvidar que la ficha apostada se pierde o se devuelve. La clase conecta con Esperanza y varianza de pagos y con la definición de variable aleatoria de B18. Todo es hipotético: se trabaja con apuestas de ficción y sin dinero real.

### B46-C14 — Esperanza y varianza de pagos

La pregunta es cómo se resume una distribución de pagos en dos números. La esperanza es el promedio ponderado por probabilidades. La varianza es el promedio ponderado de las distancias al cuadrado respecto de la esperanza. La idea central es que ambos números juntos describen qué se pierde en promedio y cuánto se mueve el resultado.

Un ejemplo breve: para el número pleno europeo, la esperanza es −1/37, unos −0,027, y la varianza ronda 34,08, de modo que la desviación típica es unos 5,84. Para rojo, la esperanza es la misma, pero la desviación típica es casi 1,00. El mismo promedio esconde dispersiones muy distintas.

Lo que suele costar es la fórmula de la varianza y su interpretación, porque eleva al cuadrado y cambia las unidades. La raíz cuadrada devuelve la medida a unidades de pago. La clase conecta con Margen de casa, con Volatilidad y con la ley de los grandes números.

### B46-C15 — Dependencia y sesgo bajo hipótesis

La pregunta es qué cambiaría si los giros no fueran independientes o si una casilla tuviera más probabilidad. Se trabaja con hipótesis explícitas: «supongamos que la probabilidad de la casilla X es p». La idea central es que, si se declara el supuesto, se pueden calcular sus consecuencias sin afirmar que sea real.

Un ejemplo breve: supón una rueda ficticia donde una casilla tiene probabilidad 1,2/37. Su pago esperado por unidad en pleno sería 35 por 1,2/37 menos el resto, que da una cifra positiva en el papel. La clase usa esto para ver con qué precisión haría falta medir, no para animar a buscar ruedas así, que las inspecciones y reglas buscan evitar.

Lo que suele costar es no confundir una hipótesis de trabajo con una conclusión. Un modelo con sesgo es un ejercicio de sensibilidad, igual que lo sería en ingeniería. La clase conecta con Sesgo físico, con Independencia y con la inferencia estadística de bloques posteriores.

### B46-C16 — Diferencia entre desviación muestral y sesgo físico

La pregunta es cómo distinguir el ruido del azar de un defecto real. La desviación muestral es la diferencia entre lo observado y lo esperado en una muestra finita, y ocurre incluso en una rueda perfecta. El sesgo físico es una diferencia en la probabilidad misma. La idea central es que una desviación no prueba un sesgo.

Un ejemplo breve, con la figura del bloque: en 3.700 giros se esperan 100 apariciones por casilla, con dispersión típica de unas 9,9. Un conteo de 108 es normal. Uno de 135 es raro para una casilla elegida de antemano, pero con 37 casillas es esperable que alguna de ellas se aleje bastante, y por eso se necesita repetir la medición.

Lo que suele costar es el problema de las comparaciones múltiples: si miras muchas casillas, algo llamativo aparece por casualidad. La clase conecta con Condiciones de observación y error, con la prueba chi cuadrado y con la inferencia de bloques de estadística.

### B46-C17 — Instrumentos de certificación mecánica

La pregunta es con qué herramientas y procedimientos se certifica que un aparato cumple una especificación. La idea central es que una certificación no es una opinión: es un conjunto de mediciones, con instrumentos calibrados, criterios escritos y un registro que otra persona puede auditar. Qué laboratorios o entes certifican y bajo qué norma cambia según la jurisdicción.

Un ejemplo breve y genérico: un nivel de burbuja o un instrumento de medición de inclinación, un calibre para medir holguras y un cronómetro para repetir trayectos forman parte de una caja de herramientas típica. Cada uno tiene una incertidumbre propia, que debe constar en el informe.

Lo que suele costar es entender que un certificado dice «cumple lo medido, bajo estas condiciones, en esta fecha», no «es perfecto para siempre». La clase conecta con Inspección mecánica, con Condiciones de observación y error y con Ruletas digitales frente a mecánicas.

### B46-C18 — Condiciones de observación y error

La pregunta es qué hace fiable o no una observación. Toda medición tiene error: de instrumento, de registro, de tamaño de muestra y de selección. La idea central es que los datos de una rueda solo valen si se sabe cómo se obtuvieron: quién anotó, cuántos giros, en qué condiciones, si se eligieron las casillas antes o después de mirar.

Un ejemplo breve: si una persona anota resultados a mano durante horas, es plausible que se equivoque en algunos. Si 1 de cada 100 registros es erróneo, en 3.700 giros hay unos 37 errores, bastante para alterar un conteo de una casilla. Por eso se usan registros dobles y comprobaciones cruzadas.

Lo que suele costar es el sesgo de selección: contar solo lo que llamó la atención. La clase conecta con Desviación y sesgo, con Inspección mecánica y con las ideas de calidad de datos de bloques de estadística.

### B46-C19 — Sistemas de progresión y falacias

La pregunta es si cambiar el tamaño de las apuestas según lo ocurrido modifica la esperanza. Un sistema de progresión es una regla para ajustar la apuesta tras ganar o perder; el ejemplo más citado es duplicar tras perder. La idea central es que, con giros independientes y esperanza negativa, ninguna regla de ajuste convierte una esperanza negativa en positiva.

Un ejemplo breve y de análisis: con una reserva de 63 unidades y apuesta base de 1, se puede aguantar seis pérdidas seguidas. La probabilidad de esa racha en la rueda europea es (19/37) elevado a 6, unos 1,83 %. Entonces, cada ciclo gana 1 con probabilidad 98,17 % y pierde 63 con probabilidad 1,83 %, y la esperanza por ciclo es negativa, cerca de −0,17 unidades.

Lo que suele costar es que el sistema «parece funcionar» muchas veces seguidas. Las ganancias pequeñas y frecuentes ocultan una pérdida rara y enorme. La clase conecta con Independencia, con Volatilidad y con Juego responsable, y no recomienda ninguna regla de apuesta.

### B46-C20 — Ruletas digitales frente a mecánicas

La pregunta es en qué se parecen y en qué se diferencian una rueda física y una ruleta simulada por software. La idea central es que en una rueda digital el azar lo produce un generador de números pseudoaleatorios, un algoritmo, y no una bola real. Su calidad no se inspecciona con un nivel sino con pruebas estadísticas y con revisión del código y del proceso.

Un ejemplo breve: una ruleta digital europea elige un número entre 0 y 36 con un generador. Si el generador es bueno, cada casilla sale con probabilidad 1/37 y los giros son independientes. Si el generador tiene un defecto, aparecerían patrones que una prueba de uniformidad puede detectar.

Lo que suele costar es entender que «digital» no significa «amañado» ni «perfecto». Significa que las preguntas de auditoría cambian: semilla, algoritmo, registro y certificación del software. La clase conecta con Instrumentos de certificación mecánica, con Condiciones de observación y con los bloques sobre generadores de números pseudoaleatorios. Recuerda además que ni la inteligencia artificial ni la computación cuántica pueden predecir un sorteo genuinamente aleatorio.

### B46-C21 — Comparación de reglas publicadas

La pregunta es cómo se compara, de forma justa, dos reglamentos de ruleta. Se usa una ficha homogénea: casillas, pagos por tipo de apuesta, trato del cero, reglas especiales, límites. La idea central es que comparar exige las mismas condiciones: misma unidad apostada y mismo tipo de apuesta, y entonces se calcula la esperanza de cada reglamento.

Un ejemplo breve: dos reglamentos hipotéticos A y B pagan igual a número pleno, pero A tiene 37 casillas y B tiene 38. El margen de A es 1/37 y el de B es 2/38, y la comparación queda en dos números. Si en lugar de eso difieren en una regla del cero, hay que recalcular la apuesta afectada.

Lo que suele costar es leer el texto normativo con precisión y no confiar en resúmenes de terceros. La clase conecta con Historia de ruedas y reglas, con Margen de casa y con Simulaciones neutrales. Cualquier regla real debe leerse en su versión vigente y de su jurisdicción.

### B46-C22 — Simulaciones neutrales de riesgo

La pregunta es cómo se usa el ordenador para ver el comportamiento del riesgo sin apostar. Una simulación neutral genera giros ficticios, calcula pagos y resume resultados, sin buscar una táctica. La idea central es que simular sirve para ver distribuciones, comprobar fórmulas y entender la variabilidad.

Un ejemplo breve: simular 1.000 giros de una unidad a rojo en la rueda europea muchas veces muestra que la pérdida media se acerca a 27 unidades, pero con una dispersión típica de unas 32. Aproximadamente una de cada cinco simulaciones termina con ganancia, y el promedio igual es negativo.

Lo que suele costar es interpretar bien: que una simulación acabe en ganancia no desmiente la esperanza negativa. La clase conecta con Esperanza y varianza, con Volatilidad y con los bloques de simulación Monte Carlo. Todo dato es sintético.

### B46-C23 — Riesgo económico y medidas de protección

La pregunta es cómo se piensa el riesgo cuando hay dinero real de una persona real. Se estudian la pérdida acumulada, la ruina, el costo esperado de jugar y las medidas de protección como límites de depósito, de tiempo y de pérdida, y la autoexclusión. La idea central es que el riesgo económico se entiende con las mismas cuentas del bloque y se gestiona con decisiones de protección, no con tácticas de juego.

Un ejemplo breve: con la apuesta a rojo europea y 100 giros de una unidad, el costo esperado es unas 2,70 unidades, pero la probabilidad de terminar con ganancia es de alrededor de 39 %. Ambos datos son verdaderos a la vez. Por eso decidir con el promedio solo no basta, y el límite de pérdida es una herramienta práctica.

Lo que suele costar es aceptar que un costo esperado pequeño por giro se acumula con el número de giros. La clase no ofrece asesoría personal, ni financiera ni jurídica; remite a recursos locales de ayuda. Conecta con Juego responsable, con Margen de casa y con Sistemas de progresión.

## Conceptos clave paso a paso

### Espacio muestral y eventos

Empecemos por lo más simple. Si lanzas una moneda, los resultados posibles son dos. Si giras una ruleta europea, son treinta y siete. Ese conjunto de resultados posibles se llama **espacio muestral**. Es la lista completa, sin repetir y sin dejar fuera nada.

Un **evento** es una pregunta que se puede responder mirando el resultado, como «¿salió rojo?». Matemáticamente, un evento es un subconjunto del espacio muestral: el grupo de casillas que hacen verdadera la pregunta. «Rojo» es un grupo de 18 casillas. «Par» es otro grupo, de 18 casillas sin contar el cero.

La probabilidad clásica dice que, si todos los resultados son igualmente posibles, la probabilidad de un evento es el número de casos favorables dividido entre el número de casos posibles. Aquí el símbolo P(A) se lee «probabilidad de A». Así, P(rojo) = 18/37. La condición clave es «igualmente posibles», que en la rueda real es una hipótesis que la inspección intenta sostener.

El error típico es tratar el cero como si no existiera. Cuando se dice «es casi un cincuenta por ciento», se está redondeando 18/37 a 18/36, y esa diferencia pequeña es justo la que sostiene el margen de casa.

### Pago, esperanza y margen de casa

Una apuesta tiene un resultado en dinero. Si apuestas una unidad a rojo, o ganas una unidad o pierdes una. A esa cantidad la llamamos **pago neto**. Como depende del azar, es una variable aleatoria: un número cuyo valor lo decide el resultado.

La **esperanza** es el promedio que obtendrías si repitieras la apuesta una enorme cantidad de veces. Se calcula multiplicando cada pago posible por su probabilidad y sumando. Se escribe E(X), donde X es el pago. Para rojo en la rueda europea, E(X) = (+1)·(18/37) + (−1)·(19/37) = −1/37.

Ese −1/37, unos −2,70 %, es el **margen de casa** de la apuesta. Se lee como el costo esperado por cada unidad apostada. No dice que cada giro pierda 2,70 %. Dice que, si pudieras jugar infinitas veces, el promedio de pérdida por unidad se acercaría a ese valor. Es lo que en el lenguaje común se llama «la ventaja de la casa».

Hay un detalle elegante: en la rueda europea, casi todas las apuestas habituales de pago estándar tienen el mismo margen, 1/37. Si una cubre 12 casillas y paga 2 a 1, la esperanza es 2·(12/37) − 25/37 = −1/37. Las apuestas se distinguen en volatilidad, no en margen. Si alguna regla especial cambia el trato del cero, el cálculo se rehace y debe leerse en el reglamento vigente.

### Varianza y volatilidad

Dos apuestas pueden tener el mismo promedio y comportarse de forma muy distinta. La **varianza** mide esa diferencia. Se calcula como el promedio de los cuadrados de las distancias a la esperanza: Var(X) = E[(X − E(X))²]. Se eleva al cuadrado para que las distancias hacia arriba y hacia abajo no se cancelen.

Como la varianza queda en unidades al cuadrado, se usa su raíz cuadrada, la **desviación típica**, que se escribe σ y vuelve a las unidades del pago. En la rueda europea, σ vale unas 1,00 para rojo y unas 5,84 para un número pleno. La segunda apuesta se mueve casi seis veces más.

En el lenguaje común, esa dispersión se llama **volatilidad**. Una apuesta volátil da pagos grandes y raros. Una poco volátil da pagos pequeños y frecuentes. Un detalle importante: la volatilidad no cambia el costo esperado, pero cambia la experiencia, el riesgo de ruina rápida y la facilidad con que se confunde la suerte con el acierto.

Cuando se suman n giros independientes, la esperanza se multiplica por n y la desviación típica solo por la raíz de n. Para 100 giros de rojo, la esperanza es −2,70 y σ ronda 10. El costo esperado crece más rápido que la dispersión, y por eso, con muchos giros, el promedio manda.

### Independencia y falacia del jugador

Dos eventos son **independientes** si saber que ocurrió uno no cambia la probabilidad del otro. En la ruleta ideal, los giros lo son. La probabilidad de que dos giros seguidos den rojo es el producto: (18/37)·(18/37). Es la regla de multiplicar probabilidades de eventos independientes.

La **falacia del jugador** es creer que una racha crea una necesidad de compensación. Después de cinco rojos, la gente piensa «ya toca negro». Pero la rueda no cuenta. La probabilidad del siguiente sigue siendo la de siempre. Es un error tan extendido que merece una clase propia.

Hay una falacia hermana, la «mano caliente», que cree lo contrario: que una racha seguirá. En una rueda ideal es igual de falsa. En una rueda real, una persistencia sistemática solo sería razonable si hubiera una causa física, que debe demostrarse con mediciones y no suponerse.

La **ley de los grandes números** dice que la proporción observada se acerca a la probabilidad cuando el número de giros crece. Pero lo hace sin «compensar» las desviaciones pasadas: simplemente las diluye entre muchos giros nuevos. Esa distinción entre compensar y diluir es la clave para desmontar la falacia.

### Desviación muestral frente a sesgo físico

Si lanzas una moneda justa 10 veces, no esperas exactamente 5 caras. Ese margen de variación es **desviación muestral**: ocurre por tener pocas observaciones. Con una rueda ideal de 37 casillas y 3.700 giros, esperamos 100 apariciones por casilla, con dispersión típica de unas 9,9. Son oscilaciones normales.

El **sesgo físico** es otra cosa. Es una diferencia real en la probabilidad, causada por la rueda. Para detectarlo hay que comparar lo observado con lo que daría un modelo sin sesgo y preguntar cuán sorprendente sería. Una herramienta clásica es la prueba chi cuadrado, que suma las diferencias al cuadrado entre lo observado y lo esperado, dividas por lo esperado.

Un punto delicado son las comparaciones múltiples. Si miras 37 casillas y declaras sospechosa la más rara, casi siempre encontrarás una que cae fuera del rango. Por eso la regla sana es fijar la hipótesis antes de mirar, o corregir por el número de comparaciones. Una anomalía descubierta a posteriori es una pista, no una prueba.

Detectar un sesgo pequeño exige muchos datos. Si una casilla tuviera 20 % más de probabilidad que las otras, en 3.700 giros el exceso esperado sería 20 y su distancia al promedio sería de unas 2 desviaciones típicas, apenas llamativa. Con 37.000 giros, la distancia sube a más de 6. Es una lección de potencia estadística: lo pequeño necesita mucha muestra.

### Inspección, certificación y observación

Una rueda real se verifica en dos niveles. El primero es **físico**: nivel, desgaste, simetría, holguras. El segundo es **estadístico**: comparar los resultados observados con el modelo. Cada nivel tiene su error, y ninguno basta por sí solo. Un aparato impecable puede tener un registro sucio, y al revés.

La **certificación** es la constancia formal de que un equipo cumple una especificación en una fecha y bajo condiciones determinadas. Los procedimientos y los organismos cambian según la jurisdicción. Lo importante del método es que sea repetible, que use instrumentos calibrados y que deje registro auditable.

La **observación** también se audita. Importa quién anota, cuántos giros se registran, si la elección de qué mirar se hizo antes o después y qué errores de transcripción son posibles. Un error pequeño por registro puede acumular decenas de fallos en miles de giros, suficiente para falsear un conteo.

En una ruleta digital, el equivalente de la inspección física es la revisión del generador de números pseudoaleatorios, de su semilla y de su registro. Se emplean pruebas estadísticas de uniformidad e independencia, y la verificación del código y del proceso. Que sea digital no la hace ni más ni menos honesta: cambia los instrumentos con que se audita.

### Sistemas de progresión

Un sistema de progresión es una regla para cambiar la cantidad apostada según los resultados anteriores. La más famosa duplica tras cada pérdida. La promesa implícita es que una sola victoria recupera todo lo perdido más una unidad. Es verdad, mientras el capital y los límites de la mesa lo permitan.

Pero la esperanza total no cambia. En cada giro, la esperanza del pago por unidad apostada sigue siendo negativa. Si sumas pagos esperados de apuestas de distinto tamaño, el resultado es una suma de esperanzas negativas. La regla cambia la **forma** de la distribución: muchas ganancias pequeñas y una pérdida rara y grande, pero no el signo del promedio.

Ese cambio de forma tiene un efecto psicológico fuerte. El sistema «funciona» durante mucho tiempo, y eso refuerza la confianza justo antes de la pérdida grande. El análisis honesto muestra el costo total esperado y la probabilidad de la racha que agota la reserva. No se trata de mejorar el sistema: se trata de entender por qué no puede.

### Riesgo económico y protección

Hasta aquí todo es matemática del modelo. El **riesgo económico** añade que detrás del pago hay una persona con un presupuesto. La esperanza negativa hace que la pérdida esperada crezca con el número de giros y con el tamaño de la apuesta. La volatilidad hace que el camino sea irregular y que algunas personas terminen por encima del punto de partida por casualidad.

Las **medidas de protección** son decisiones tomadas antes de jugar, cuando se piensa con claridad: un límite de pérdida, un límite de tiempo, pausas, no jugar con dinero necesario para otras cosas y, si hace falta, autoexclusión. Funcionan porque no dependen de que el jugador mantenga la lucidez en medio de la emoción.

Este bloque no ofrece recomendaciones personalizadas. Si el juego te causa angustia, te lleva a pedir dinero o a esconderlo, busca ayuda profesional y recursos de tu localidad. Reconocer una dificultad a tiempo es una decisión inteligente, no una debilidad.

## Ejemplos guiados

Las cifras de estos ejemplos se comprobaron con código antes de escribirlas. Son ejemplos de modelo con una rueda ideal y apuestas de ficción. Sigue cada paso con lápiz y papel y compara el final.

### Ejemplo 1: el margen de casa de un número pleno en las dos ruedas

Queremos la esperanza de una apuesta de una unidad a un número, con pago de 35 a 1, en la rueda europea y en la americana.

Paso 1: en la europea hay 37 casillas, así que la probabilidad de acertar es 1/37 y la de fallar es 36/37. Paso 2: el pago neto es +35 si aciertas y −1 si fallas. Paso 3: la esperanza es 35·(1/37) + (−1)·(36/37) = 35/37 − 36/37 = −1/37, unos −0,0270, es decir, −2,70 %.

Paso 4: en la americana, la probabilidad de acertar es 1/38 y la de fallar es 37/38. La esperanza es 35/38 − 37/38 = −2/38 = −1/19, unos −0,0526, o sea, −5,26 %. Una casilla más duplicó casi la pérdida esperada. Paso 5: la varianza europea ronda 34,08 y la desviación típica 5,84, mientras que la americana tiene varianza cercana a 33,21 y desviación típica de 5,76. Ambas son de volatilidad alta y casi iguales entre sí.

```python
from fractions import Fraction as F
for n in (37, 38):
    p = F(1, n)
    ev = p*35 - (1-p)
    print(n, ev, float(ev))
```

### Ejemplo 2: rojo frente a número, mismo costo, distinta volatilidad

Comparemos dos apuestas de una unidad en la rueda europea. A: rojo. B: número pleno. Primero, las esperanzas. Para A es (18/37)·1 − (19/37)·1 = −1/37. Para B es −1/37, como vimos. El costo esperado es el mismo.

Ahora la dispersión. Para A, el pago vale +1 o −1, y su cuadrado es siempre 1. La varianza es 1 − (1/37)², que da unos 0,9993, y la desviación típica es casi 1,000. Para B, el cuadrado del pago es 35² = 1.225 con probabilidad 1/37, o 1 con probabilidad 36/37. Eso da E[X²] ≈ 34,08 después de sumar, y la varianza es 34,08 − (1/37)², cerca de 34,08, con σ ≈ 5,84.

La conclusión es que B se mueve casi seis veces más que A, con igual costo esperado. Para 100 giros de una unidad con cada apuesta, la esperanza total es −2,70 en ambos casos. La desviación típica total es σ·√100, es decir, unas 10,0 para A y unas 58,4 para B. Con B, una racha larga sin acertar es normal, y un único acierto grande puede dejar el balance en positivo, sin que eso cambie el promedio.

Un dato interesante: con B, la probabilidad de no acertar nunca en 100 giros es (36/37)¹⁰⁰, cerca de 6,46 %. Ver 100 giros sin que salga un número elegido no es una rareza extrema.

```python
import math
from fractions import Fraction as F
for nombre, pagos in (("rojo", [(1, F(18,37)), (-1, F(19,37))]),
                      ("pleno", [(35, F(1,37)), (-1, F(36,37))])):
    e = sum(x*p for x, p in pagos)
    v = sum(x*x*p for x, p in pagos) - e*e
    print(nombre, float(e), math.sqrt(v))
print((36/37)**100)
```

### Ejemplo 3: cuánto cuesta jugar y cuál es la probabilidad de terminar en positivo

Imagina 100 giros de una unidad a rojo en la rueda europea. El costo esperado es 100/37, unas 2,70 unidades. La desviación típica total es de unas 10,0, porque cada giro aporta σ ≈ 1 y se combinan 100 giros independientes, lo que da √100 = 10.

Con una aproximación normal, la probabilidad de terminar con ganancia es la de superar el punto de partida, que está a unas 0,27 desviaciones típicas por encima del promedio. Eso da una probabilidad cercana a 39 %. Con 1.000 giros, el costo esperado es unas 27,0 unidades y la desviación típica ronda 31,6; el punto de partida queda a 0,85 desviaciones por encima, y la probabilidad baja a cerca de 20 %.

Lectura honesta de los dos números. A corto plazo, terminar por encima es bastante común. A largo plazo, el costo esperado domina y esa probabilidad se encoge. Ninguna de las dos cosas es un consejo: es el panorama que justifica fijar un límite de pérdida antes de jugar, o decidir no jugar.

```python
import math
for n in (100, 1000):
    mu = -n/37
    s = math.sqrt(n*(1-(1/37)**2))
    z = (0-mu)/s
    p = 0.5*math.erfc(z/math.sqrt(2))
    print(n, round(mu,2), round(s,2), round(p,3))
```

### Ejemplo 4: la racha que no obliga a nada

Calculemos cinco rojos seguidos en la rueda europea. Por independencia, se multiplica: (18/37)⁵ ≈ 0,0272, es decir, 2,72 %. Seis rojos seguidos: (18/37)⁶ ≈ 0,0133, o 1,33 %. Son eventos poco frecuentes, pero ocurren: en un largo registro de giros aparecen.

Ahora la pregunta clave: ya vistos cinco rojos, ¿cuál es la probabilidad de que el sexto sea rojo? Por independencia, es 18/37 ≈ 48,65 %, no 1,33 %. La probabilidad conjunta de seis es el producto 2,72 % por 48,65 %, que da 1,33 %. Lo raro era la racha entera mirada desde antes de empezar, no el último eslabón una vez dados los anteriores.

Una frase útil para recordarlo: la probabilidad de una racha larga es pequeña, pero la probabilidad de continuarla no cambia. Y si tienes un registro de 5.000 giros, esperar alguna racha larga de un mismo color es esperar lo normal.

```python
p = 18/37
print(p**5, p**6, p)
```

### Ejemplo 5: por qué duplicar tras perder no cambia el signo del promedio

Analicemos, como ejercicio de lógica, una regla de duplicación con una reserva de 63 unidades y apuesta base de 1 a rojo en la rueda europea. Si se pierde, se apuesta el doble en el siguiente giro; si se gana, se vuelve a 1. Con esa reserva se pueden pagar 1 + 2 + 4 + 8 + 16 + 32 = 63 unidades, es decir, seis pérdidas seguidas.

Un ciclo termina de dos maneras. Si en algún momento de los seis giros se acierta, el ciclo gana 1 unidad neta. La probabilidad de que ocurra es 1 − (19/37)⁶, unos 98,17 %. Si se pierden los seis, el ciclo pierde 63. Esa probabilidad es (19/37)⁶, cerca de 1,83 %.

La esperanza por ciclo es 0,9817·1 − 0,0183·63, que da unos −0,17 unidades. Negativa, como era de esperar. Obsérvalo con calma: la regla produjo una ganancia casi segura de 1 unidad y, con muy baja frecuencia, una pérdida de 63. Cambió la **forma** del riesgo, no su signo. Y si la mesa tuviera un límite máximo de apuesta, la reserva efectiva sería aún menor.

```python
q = 19/37
print(q**6, (1-q**6)*1 - q**6*63)
```

### Ejemplo 6: leer una regla del cero como análisis de un caso

Un caso de análisis, sin números reales de ningún operador. Una mesa ficticia, con rueda europea, anuncia: «en las apuestas de pago uno a uno, si sale el cero se devuelve la mitad de la apuesta». ¿Cómo se evalúa?

Paso 1: define las tres situaciones. Con probabilidad 18/37 se gana 1; con 18/37 se pierde 1; con 1/37 sale el cero y se pierde 1/2. Paso 2: la esperanza es 18/37 − 18/37 − 1/74 = −1/74, es decir, −1,35 %. Paso 3: compárala con la regla sin devolución, −1/37 = −2,70 %. La mitad exacta.

Paso 4: la lectura crítica. La regla reduce el costo esperado de esa apuesta, pero no lo elimina, y no cambia las apuestas que no están cubiertas por ella. Además, el texto concreto, su alcance y su vigencia dependen del reglamento de cada lugar. El método es siempre el mismo: traducir la regla a casos, asignar probabilidades y calcular.

```python
from fractions import Fraction as F
e = F(18,37) - F(18,37) - F(1,37)*F(1,2)
print(e, float(e))
```

## Errores frecuentes y malentendidos

**«Si salieron muchos rojos, ya toca negro».** Es la falacia del jugador. En una rueda ideal, cada giro es independiente. La proporción de largo plazo se acerca a la esperada por dilución, no por compensación.

**«Un 18/37 es casi 50 %, así que es un juego justo».** La diferencia entre 18/37 y 18/36 puede parecer minúscula, pero es toda la ventaja de la casa. «Casi justo» y «justo» producen resultados distintos cuando se repite muchas veces.

**«Los pagos grandes compensan las pocas probabilidades».** Compensarían solo si el pago fuese justo, y no lo es: el pago de 35 a 1 se queda un poco por debajo de lo que equilibraría la probabilidad. Esa pequeña distancia es el margen de casa.

**«Si una apuesta cubre más casillas, es mejor».** Cubre más casillas, sí, pero paga menos. En la rueda europea, las apuestas de pago estándar comparten el mismo margen, así que lo que cambia es la dispersión, no el costo esperado.

**«El margen de 2,70 % significa que pierdo 2,70 % en cada giro».** No. En un giro se gana o se pierde la apuesta entera. El 2,70 % es un promedio a muy largo plazo. Confundir ambos niveles lleva a mala interpretación de resultados concretos.

**«Una desviación grande en una casilla prueba que la rueda está sesgada».** No por sí sola. Con 37 casillas, que alguna se aleje es normal. La prueba solo es seria si la hipótesis se fija antes de mirar o si se corrige por comparaciones múltiples.

**«Un sistema de progresión mejora mis posibilidades».** Cambia la forma del riesgo, no el signo del promedio. Da victorias pequeñas frecuentes y derrotas grandes raras. No altera la esperanza por unidad apostada.

**«Una ruleta digital se puede predecir si se observa lo suficiente».** Un buen generador pasa pruebas de uniformidad e independencia. Un generador defectuoso es un problema de auditoría, no una oportunidad. Y ni la inteligencia artificial ni la computación cuántica pueden predecir un sorteo genuinamente aleatorio.

**«Si hay certificación, la rueda es perfecta».** Una certificación dice que cumple lo medido, en una fecha y bajo ciertas condiciones. El desgaste y los cambios exigen nuevas inspecciones.

**«Cualquier regla de la ruleta es igual en todas partes».** No. Rueda, pagos, trato del cero y límites varían con la mesa, la jurisdicción y la fecha. Cualquier afirmación concreta debe verificarse con el reglamento vigente.

**«La simulación demostró que se gana».** Una simulación que termina en ganancia es una trayectoria posible, no una refutación de la esperanza. Para evaluar un método hay que mirar la distribución de muchos resultados.

**«Esto me sirve para planear jugar».** El bloque no es un entrenamiento de apuestas. Si una cuenta te parece una pista para jugar, el análisis se ha desviado de su propósito.

## Glosario bilingüe

- **Ruleta europea / European roulette**: rueda de 37 casillas, del 0 al 36.
- **Ruleta americana / American roulette**: rueda de 38 casillas, con 0 y 00.
- **Casilla / pocket**: cada hueco numerado donde cae la bola.
- **Espacio muestral / sample space**: conjunto de todos los resultados posibles.
- **Evento / event**: subconjunto del espacio muestral.
- **Probabilidad clásica / classical probability**: casos favorables entre casos posibles, si son igualmente posibles.
- **Independencia / independence**: un resultado no cambia la probabilidad de otro.
- **Falacia del jugador / gambler's fallacy**: creer que una racha obliga a compensarse.
- **Pago neto / net payoff**: lo que se gana o se pierde descontando la apuesta.
- **Esperanza / expected value**: promedio ponderado por probabilidades.
- **Varianza / variance**: promedio de los cuadrados de las distancias a la esperanza.
- **Desviación típica / standard deviation**: raíz cuadrada de la varianza.
- **Volatilidad / volatility**: dispersión de los resultados alrededor del promedio.
- **Margen de casa / house edge**: costo esperado por unidad apostada, para quien apuesta.
- **Retorno al jugador / return to player (RTP)**: complemento del margen, la fracción devuelta en promedio.
- **Sesgo físico / physical bias**: desigualdad real de probabilidades por causas materiales.
- **Desviación muestral / sampling deviation**: diferencia entre lo observado y lo esperado por azar.
- **Comparaciones múltiples / multiple comparisons**: riesgo de hallar algo raro solo por mirar muchas cosas.
- **Prueba chi cuadrado / chi-squared test**: prueba que compara frecuencias observadas y esperadas.
- **Inspección mecánica / mechanical inspection**: revisión física de un aparato.
- **Certificación / certification**: constancia formal de cumplimiento de una especificación.
- **Generador pseudoaleatorio / pseudorandom number generator**: algoritmo que produce números con apariencia aleatoria.
- **Sistema de progresión / betting progression**: regla que cambia la apuesta según resultados previos.
- **Ruina del jugador / gambler's ruin**: agotar el capital antes de alcanzar una meta.
- **Autoexclusión / self-exclusion**: medida voluntaria para quedar fuera del juego.
- **Juego responsable / responsible gambling**: conjunto de prácticas para limitar el daño.

## Al terminar podrás

- Describir con precisión el espacio muestral de la ruleta europea y de la americana.
- Calcular probabilidades de eventos habituales contando casos favorables y posibles.
- Escribir la distribución de pagos de una apuesta de ficción y obtener su esperanza y su varianza.
- Explicar por qué una casilla extra cambia el margen de casa de 1/37 a 2/38 en el número pleno.
- Distinguir apuestas por su volatilidad aunque tengan el mismo costo esperado.
- Reconocer y refutar la falacia del jugador con el argumento de la independencia.
- Separar una desviación muestral de un posible sesgo físico y saber qué pedir para decidir entre ambas.
- Explicar qué es una inspección, una certificación y una condición de observación, y por qué importan.
- Comparar reglamentos publicados con una ficha homogénea y recalcular el efecto de una regla del cero.
- Analizar un sistema de progresión y mostrar por qué no cambia el signo del promedio.
- Diseñar una simulación neutral de riesgo y leer su distribución sin conclusiones de apuesta.
- Describir medidas de protección y reconocer cuándo conviene buscar ayuda profesional.

## El hilo entre las clases

Las clases forman una historia con tres tramos. En el primero, **qué hay en la rueda**: las dos versiones, su espacio muestral y la idea de que todo evento es un subconjunto. De ahí sale la probabilidad de cada apuesta por simple conteo.

En el segundo tramo, **qué significa para el dinero**: las categorías de resultados fijan qué casillas cubre cada apuesta, la distribución de pagos pone números a lo que se gana o pierde, y la esperanza y la varianza resumen costo y dispersión. El margen de casa y la volatilidad son esos dos resúmenes con nombre propio.

En el tercer tramo, **qué hacemos con la incertidumbre y con la realidad física**: la independencia explica por qué no hay memoria, el sesgo físico plantea la posibilidad de que el modelo falle y la diferencia con la desviación muestral explica cómo se decide. La inspección, la certificación y las condiciones de observación son la respuesta práctica, y las ruletas digitales trasladan la misma pregunta al software.

Atravesando todo, la historia y la comparación de reglas enseñan a leer contextos y textos normativos, las simulaciones neutrales sirven para comprobar lo calculado, y el riesgo económico y el juego responsable devuelven el análisis al plano humano. Si una clase te parece aislada, pregúntate en cuál de los tres tramos está y qué pieza anterior usa.

Una forma de ver el hilo es con una pregunta que se repite: «¿qué supuesto estoy haciendo?». En la primera mitad el supuesto es que la rueda es ideal. En la segunda se discute cuándo esa suposición es razonable y cómo se comprueba. El bloque entero es un ejercicio de hacer explícitos los supuestos antes de sacar conclusiones.

## Debates abiertos y límites

El bloque trata un tema donde conviven matemática, regulación y ética, y no todo está cerrado. Conviene saber dónde terminan las certezas.

**Modelo ideal frente a rueda real.** Una rueda perfecta es un modelo útil, pero ningún aparato real lo es. La discusión sobre cuánta desviación es tolerable y cómo se mide depende del instrumento, de la norma y del tamaño de muestra. No hay un número universal.

**Potencia estadística y sesgos pequeños.** Un sesgo diminuto puede ser real y a la vez indetectable con los datos disponibles. Declarar «no hay sesgo» porque la prueba no lo vio es un error: la ausencia de evidencia no es evidencia de ausencia, sobre todo con pocas observaciones.

**Aleatoriedad física y aleatoriedad algorítmica.** Hay debate sobre qué significa «aleatorio» en un proceso físico muy sensible a las condiciones iniciales y en un algoritmo determinista. Lo que importa para este bloque es la distinción práctica: ninguna técnica, ni de inteligencia artificial ni cuántica, puede predecir un sorteo genuinamente aleatorio, y un generador pseudoaleatorio se juzga por sus pruebas y por su auditoría.

**Regulación y diversidad de reglas.** Las normas de juego difieren entre países, y cambian. Este bloque no afirma qué es legal o permitido en ninguna parte. Cualquier cifra o requisito concreto debe consultarse en la norma primaria y en su versión vigente. Tampoco ofrece asesoría jurídica.

**Autonomía y protección.** Hay una tensión entre la libertad de decidir y la protección frente a un posible daño. Las medidas de juego responsable se discuten: qué límites son obligatorios, cuáles voluntarios, cómo medir su eficacia. Aquí solo se presentan los conceptos y la forma de evaluar la evidencia.

**Qué no cubre el bloque.** No cubre estrategias de apuesta, no evalúa operadores concretos, no maneja datos de personas ni transacciones y no ofrece asesoría financiera. Tampoco cubre las matemáticas de otros juegos ni de los mercados financieros, aunque algunas ideas se parezcan.

**Estado del trabajo.** Todas las clases del bloque son fichas por desarrollar, el temario está revisado pero no hay clases completas ni revisión independiente. Los números de esta guía se comprobaron con código, y las referencias deben consultarse en su edición vigente.

## Cómo estudiar el bloque

Una ruta razonable sigue la secuencia de la tabla de clases. Empieza por las dos ruedas y el espacio muestral. Antes de seguir, comprueba que puedes escribir de memoria el número de casillas y las probabilidades básicas, y que sabes por qué suman uno.

Después ve a los pagos. Para cada apuesta nueva, escribe su distribución de pagos en una tabla de dos o tres filas y calcula la esperanza a mano, con fracciones. Verifica con Python. Repite con una apuesta distinta cada día durante una semana, y notarás que el margen de 1/37 aparece una y otra vez.

Cuando llegues a la independencia y a las falacias, haz un experimento mental honesto: simula 10.000 giros y busca las rachas de cinco rojos seguidos. Mira qué ocurre con el giro siguiente a cada racha. Verás que la proporción de rojos sigue siendo cercana a 18/37. Es la mejor forma de convencerse de que la rueda no tiene memoria.

En las clases de sesgo y observación, practica con hipótesis escritas antes de mirar los datos. Escribe una frase como «espero que la casilla 17 salga entre 80 y 120 veces en 3.700 giros» y comprueba después. Anota también cuántas casillas miraste. Eso te entrena en la disciplina contra las comparaciones múltiples.

En las clases de historia y de reglas, trabaja como un detective de fuentes. Para cada afirmación, anota quién la hace, qué documento la sostiene y si otra fuente la confirma. Lo que no puedas verificar, márcalo como «consulta en línea no verificada» y no lo uses como premisa.

Algunas pautas generales. Estudia en sesiones cortas de cuarenta y cinco minutos, con pausas. Escribe con tus palabras la idea de cada clase en tres líneas. Vuelve a los errores frecuentes de esta guía al final de cada semana y comprueba si cometerías alguno. Si una cuenta te sale rara, antes de buscar otra fórmula revisa si contaste bien el cero.

Y una pauta de bienestar. Este es un tema que toca emociones. Si en algún momento notas que el estudio te despierta ganas de probar suerte, o que te cuesta separarlo del juego real, haz una pausa, habla con alguien de confianza y, si hace falta, con un servicio de ayuda de tu localidad. Aprender sobre el riesgo no debería aumentar el riesgo.

## Para dar el bloque por cerrado

Considera el bloque cerrado cuando puedas responder, sin mirar las notas, a lo siguiente.

Primero, describir el espacio muestral de ambas ruedas y calcular la probabilidad de color, paridad, docena y número. Segundo, escribir la distribución de pagos de al menos tres tipos de apuesta y calcular su esperanza y su desviación típica, con fracciones y con código. Tercero, explicar con tus palabras por qué el margen de casa es una propiedad de la estructura de la apuesta y no de la racha de una noche.

Cuarto, argumentar por qué los giros independientes no tienen memoria y desmontar la falacia del jugador con un cálculo. Quinto, distinguir una desviación muestral de un sesgo físico, explicar el problema de las comparaciones múltiples y decir qué se necesitaría para decidir.

Sexto, describir qué comprueban una inspección mecánica y una certificación, qué no garantizan y cómo cambian en una ruleta digital. Séptimo, analizar un sistema de progresión y mostrar que su esperanza sigue siendo negativa. Octavo, comparar dos reglamentos hipotéticos con una ficha homogénea.

Noveno, explicar qué mide una simulación neutral y qué no puede probar. Décimo, enumerar medidas de protección y reconocer señales de alarma, con la disposición de buscar ayuda profesional local.

Para comprobarlo, resuelve la [autoevaluación del bloque](AUTOEVALUACION.md) y compara. Un criterio práctico es acertar al menos ocho de diez preguntas y poder explicar con tus palabras las dos que falles. Recuerda la salvedad de honestidad: aunque tú des el bloque por cerrado, las clases siguen siendo fichas por desarrollar y no pasan a «completa» sin revisión humana independiente.

## Referencias

- Feller, W., *An Introduction to Probability Theory and Its Applications*, volumen I: tratado clásico de probabilidad discreta, con espacios muestrales, independencia y esperanza. Consulta en línea no verificada de la edición.
- Grinstead, C. M. y Snell, J. L., *Introduction to Probability*: libro de texto de acceso abierto con capítulos sobre probabilidad discreta, esperanza y ley de los grandes números. Consulta en línea no verificada de la versión vigente.
- Ross, S. M., *A First Course in Probability*: texto introductorio con variables aleatorias, esperanza y varianza. Consulta en línea no verificada de la edición.
- Documentación oficial de Python sobre los módulos `fractions`, `math` y `random`: base de las comprobaciones de esta guía. Consulta en línea no verificada de la versión usada.
- Reglamentos y normas de juego de cada jurisdicción, y los textos de organismos de certificación: fuentes primarias que deben consultarse en su versión vigente. Consulta en línea no verificada; este bloque no afirma contenido normativo concreto.
- Organismos y líneas de ayuda de tu localidad sobre juego responsable: consulta en línea no verificada de los recursos vigentes.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B45 Loterías de Asia y Oceanía](../B45/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B47 Juegos de cartas →](../B47/README.md)**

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
