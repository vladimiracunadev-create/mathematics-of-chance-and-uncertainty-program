<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 41 — Loterías: diseño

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

**[← B40 Métodos históricos y fracasos](../B40/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B42 Loterías de Chile →](../B42/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 41 — Loterías: diseño](../../assets/diagramas/bloques/B41.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Una lotería es un contrato público escrito con números. Alguien fija unas reglas, vende boletos, hace un sorteo y reparte premios según esas reglas. Este bloque estudia cómo se diseña ese contrato y cómo se comprueba que se cumple. No enseña a jugar mejor ni a elegir números. Enseña a leer una lotería como lo haría una persona que audita, que regula o que diseña.

Conviene dejar clara la postura desde el principio. Este programa no es una plataforma de apuestas y este bloque no da recomendaciones de apuesta. Tampoco afirma datos reales de ninguna lotería concreta: ni premios, ni fechas, ni leyes, ni porcentajes oficiales. Todos los ejemplos usan formatos ficticios, inventados para estudiar, y los números se calculan con código. Cuando hable de normas reales, el texto explicará cómo se lee una norma, no qué dice la tuya.

La pregunta de fondo del bloque es esta: dado un sorteo uniforme, ¿qué decisiones de diseño quedan por tomar y qué consecuencias tiene cada una? Un sorteo uniforme es aquel en que todas las combinaciones posibles tienen la misma probabilidad. Esa parte es matemática pura y está resuelta. Lo interesante viene después. Hay que decidir cuántos premios habrá, cuánto vale cada uno, qué ocurre si nadie acierta, qué ocurre si aciertan muchas personas a la vez, cuánto se queda la entidad que opera, cuánto va a un fin social, cómo se emiten los boletos sin trampas y cómo se demuestra al público que el sorteo fue limpio.

El bloque se organiza alrededor de tres ejes. El primero es el eje de la probabilidad: sorteos uniformes, extracción sin reemplazo, probabilidad exacta de cada categoría. El segundo es el eje del dinero: premios por niveles, pozos que se acumulan, premios compartidos, premios fijos y variables, costo administrativo. El tercero es el eje de la confianza: auditoría, transparencia, controles de venta, conciliación, publicación de probabilidades y evaluación del impacto social.

Un detalle importante sobre el estado del trabajo. El temario de las veintiséis clases está revisado, pero las clases de este bloque son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio completa del bloque, pero no una clase terminada ni revisada por una persona ajena al proyecto.

Esta guía puede leerse de corrido, como un pequeño libro, o por secciones. Cada vez que haga falta un número, lo verás calculado de verdad. Cuando un tema dependa de una ley o de una cifra oficial, verás en su lugar el método para encontrar y leer esa fuente.

## Por qué está en ese lugar de la ruta

El bloque tiene dos prerrequisitos: [B13](../B13/README.md), sobre cobertura combinatoria, y [B19](../B19/README.md), sobre distribuciones discretas. Cada uno aporta una herramienta sin la cual no se avanza.

De B13 viene el arte de contar combinaciones. Para saber cuántas formas hay de elegir seis números entre cuarenta y nueve hace falta el coeficiente binomial. Para saber cuántas de esas formas aciertan exactamente cuatro, hace falta combinar dos coeficientes. Sin esa maquinaria, las probabilidades de una lotería se quedarían en frases vagas como «es muy difícil». Con ella, se convierten en fracciones exactas que pueden publicarse y auditarse.

De B19 viene la idea de distribución. La cantidad de aciertos de un boleto no es un número fijo: es una variable que toma valores con ciertas probabilidades. La cantidad de personas que aciertan el premio mayor tampoco es fija. Ese segundo hecho es el más delicado del bloque, porque de él depende el reparto de premios compartidos. Describirlo bien exige distribuciones discretas, en particular la hipergeométrica y la de Poisson como aproximación.

Hay además una razón de oficio. Una lotería mezcla en un solo objeto matemática, dinero, derecho, tecnología y ética pública. Por eso el bloque se sitúa después de haber aprendido a contar y a describir distribuciones, y antes de bloques que cruzan este material con la regulación y con el riesgo. Quien llega aquí ya sabe calcular. Lo nuevo es aprender qué preguntas hacer sobre un cálculo que afecta a muchas personas.

La justificación del propio bloque lo resume bien: el diseño de loterías incluye reglas, distribución económica, integridad y protección del público. Las cuatro palabras importan. Las reglas son lo que se escribe. La distribución económica es lo que se paga. La integridad es lo que impide que alguien haga trampa. La protección del público es lo que obliga a decir la verdad sobre las probabilidades y sobre los costos sociales.

## Antes de empezar

Necesitas tres cosas. La primera es soltura con el coeficiente binomial: saber qué significa «n sobre k», que cuenta las formas de elegir k elementos de n sin importar el orden, y poder calcularlo. La segunda es entender qué es una probabilidad como fracción de casos favorables sobre casos posibles, cuando todos son igualmente probables. La tercera es haber visto qué es una variable aleatoria discreta y qué es su valor esperado, es decir, el promedio a largo plazo.

No hace falta saber programar. Los fragmentos de Python del bloque son muy cortos. Usan la función de combinaciones del módulo matemático, aritmética exacta con fracciones y, en un ejemplo, la exponencial. Se pueden leer como una calculadora comentada.

Una advertencia de método. En este bloque aparecen cifras como «uno entre trece millones». Esas cifras son de un formato ficticio que se elige solo porque es sencillo de calcular. No son las de ninguna lotería real. Si un día quieres hablar de una lotería real, la fuente es el reglamento vigente de la entidad que la opera, y debes citarlo con su fecha. Sin esa consulta, cualquier cifra es una suposición.

Otra advertencia, de ánimo. Este tema atrae mitos: números calientes, números fríos, sistemas infalibles, inteligencias artificiales que adivinan. El bloque los trata como lo que son, objetos de estudio estadístico. Ninguna técnica, ni de aprendizaje automático ni cuántica, predice un sorteo genuinamente aleatorio. Lo que sí se puede estudiar es cómo se comporta el diseño y qué le ocurre a quien participa, siempre con datos sintéticos o públicos y sin conexión alguna con operadores reales.

Por último, una nota de lectura. Cuando se dice «ficha» se habla de una clase prevista cuyo texto aún está por escribir. Cuando se dice «ejemplo» se habla de un cálculo hecho en esta guía y comprobado con código. Mantener esa distinción te evita creer que existe más contenido del que realmente hay.

## Mapa del bloque

El bloque tiene veintiséis clases en dos fases. La primera, el núcleo conceptual, reúne diez clases: sorteos uniformes, extracción sin reemplazo, premios por niveles, pozo acumulado, premios compartidos, costo social, probabilidad exacta, reglas históricas, auditoría y transparencia. La segunda, profundización y transferencia, reúne dieciséis clases que bajan al detalle: modalidades de boletos, premios fijos y variables, probabilidad por categoría, reparto de premios compartidos, bolsas acumuladas, sorteos adicionales, elegibilidad y caducidad, costos administrativos, sorteos físicos y digitales, controles de venta, conciliación, publicación de probabilidades, auditoría histórica, cambios de formato y equidad.

El diagrama siguiente muestra cómo se apoyan las ideas. Una flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  SU[Sorteo uniforme] --> ER[Extracción sin reemplazo]
  ER --> PE[Probabilidad exacta]
  PE --> PN[Premios por niveles]
  PN --> PF[Premios fijos y variables]
  PN --> PC[Premios compartidos]
  PN --> PA[Pozo acumulado]
  PC --> DP[Distribución de premios compartidos]
  PA --> BA[Bolsas y redistribución]
  PN --> CA[Costo administrativo y destino]
  CA --> CS[Costo social]
  SU --> SF[Sorteos físicos]
  SU --> SD[Sorteos digitales certificados]
  SF --> AU[Auditoría]
  SD --> AU
  AU --> TR[Transparencia]
  TR --> PP[Publicación de probabilidades]
  AU --> CO[Conciliación y controles]
  RH[Reglas históricas] --> CF[Cambios de formato]
  CS --> EQ[Impacto social y equidad]
```

La primera figura es un esquema del recorrido del dinero. A la izquierda entran las ventas. De ahí se reparte el dinero entre el fondo de premios, el costo administrativo y el destino social fijado por la norma. El fondo de premios se divide por niveles y cada nivel se paga entre sus ganadores. Si un nivel queda vacío, su dinero vuelve al sorteo siguiente en forma de pozo acumulado. Abajo, una franja recuerda que todo el recorrido está sometido a controles.

![Flujo del dinero y las reglas de un sorteo ficticio, desde la venta hasta el pago y el pozo acumulado](../../assets/diagrams/B41/01-flujo-de-un-sorteo.svg)

Lo valioso de esa figura es que obliga a nombrar cada decisión. Quién fija la parte que va a premios, cómo se reparte entre niveles, qué pasa con el nivel vacío. Cada flecha es una regla que alguien tuvo que escribir y que alguien puede auditar.

La segunda figura muestra, para un sorteo ficticio de seis números entre cuarenta y nueve, cuántas combinaciones producen cada cantidad de aciertos. Está en escala logarítmica porque los valores van de una combinación a seis millones. Mira cómo cae la barra: más de seis millones de combinaciones sin ningún acierto y una sola con los seis.

![Combinaciones que producen de cero a seis aciertos en un sorteo ficticio de seis entre cuarenta y nueve](../../assets/diagrams/B41/02-combinaciones-por-aciertos.svg)

Esa caída explica por qué los premios altos son escasos y los bajos son abundantes. También explica por qué un diseño necesita varios niveles: con un único premio por acertar los seis, casi nadie cobraría nunca y el juego perdería sentido. La numeración de las clases avanza de dos en dos en el núcleo y de uno en uno en la profundización. Es herencia del programa y no indica dificultad; lo que manda es la secuencia de la tabla.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B41-C01 — Sorteos uniformes](B41-C01.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C03 — Extracción sin reemplazo](B41-C03.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C05 — Premios por niveles](B41-C05.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C07 — Pozo acumulado](B41-C07.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C09 — Premios compartidos](B41-C09.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C11 — Costo social](B41-C11.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C13 — Probabilidad exacta](B41-C13.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C15 — Reglas históricas](B41-C15.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C17 — Auditoría](B41-C17.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C19 — Transparencia](B41-C19.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C21 — Modalidades numéricas y de boletos](B41-C21.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C22 — Premios fijos y variables](B41-C22.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C23 — Probabilidad de cada categoría](B41-C23.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C24 — Distribución de premios compartidos](B41-C24.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C25 — Bolsas acumuladas y mecanismos de redistribución](B41-C25.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C26 — Sorteos adicionales y dependencia](B41-C26.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C27 — Reglas de elegibilidad y caducidad](B41-C27.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C28 — Costo administrativo y destino de fondos](B41-C28.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C29 — Diseño de sorteos físicos](B41-C29.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C30 — Diseño de sorteos digitales certificados](B41-C30.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C31 — Controles de venta y emisión](B41-C31.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C32 — Conciliación de boletos](B41-C32.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C33 — Publicación de probabilidades](B41-C33.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C34 — Auditoría de reglas históricas](B41-C34.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C35 — Evaluación de cambios de formato](B41-C35.md) | 📝 ficha (por desarrollar) | B13, B19 |
| [B41-C36 — Impacto social y evaluación de equidad](B41-C36.md) | 📝 ficha (por desarrollar) | B13, B19 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Recuerda que todas son fichas por desarrollar. Lo que sigue es el contenido previsto, no una clase escrita.

### B41-C01 — Sorteos uniformes

La pregunta es qué significa que un sorteo sea justo en sentido matemático. La respuesta es la uniformidad: todos los resultados posibles tienen la misma probabilidad. Si un bombo contiene cuarenta y nueve bolas idénticas y se mezcla bien, cada bola tiene la misma opción de salir primero. La clase define el espacio muestral, es decir, el conjunto de todos los resultados, y explica por qué contar casos favorables sobre casos posibles basta cuando hay uniformidad. Un ejemplo breve: un dado honesto da probabilidad un sexto a cada cara. Lo que suele costar es distinguir «uniforme» de «parecido a lo que esperaba». Un resultado que a ti te parece raro, como los números del uno al seis, tiene exactamente la misma probabilidad que cualquier otro. Conecta con extracción sin reemplazo y con los sorteos físicos y digitales.

### B41-C03 — Extracción sin reemplazo

Aquí la pregunta es qué cambia cuando una bola que sale no vuelve al bombo. La idea central es que los resultados dejan de ser independientes: cada extracción modifica lo que queda. En el formato ficticio de seis entre cuarenta y nueve, la primera bola tiene probabilidad seis cuarenta y nueveavos de ser una de las seis premiadas en tu boleto, y la siguiente tiene cinco entre cuarenta y ocho. Multiplicando estas fracciones se obtiene exactamente uno entre 13.983.816, y eso se comprobó con código. La clase también compara con la extracción con reemplazo, donde un número puede repetirse. Lo difícil es no confundir el orden con el conjunto: sacar 3, 7 y 9 es lo mismo que sacar 9, 3 y 7 si solo importa qué números salieron. Conecta con probabilidad exacta y con el bloque de combinatoria.

### B41-C05 — Premios por niveles

La clase responde por qué una lotería no paga un solo premio. Un diseño con un único premio mayor sería casi imposible de ganar y poco atractivo. La idea central es repartir el fondo de premios en niveles según la cantidad de aciertos: pocos ganadores con premios grandes y muchos ganadores con premios pequeños. Un ejemplo ficticio: el nivel de seis aciertos recibe el cuarenta por ciento del fondo, y el de tres aciertos, el quince. Cada nivel se divide entre quienes lo alcanzan. Lo que suele costar es ver que el porcentaje asignado y el premio individual son cosas distintas: un nivel con mucho porcentaje puede dar un premio por persona pequeño si hay muchos ganadores. Conecta con probabilidad de cada categoría y con premios fijos y variables.

### B41-C07 — Pozo acumulado

La pregunta es qué pasa con el dinero de un nivel si nadie lo gana. En muchos diseños ese dinero se traslada al sorteo siguiente. A ese traslado se le llama pozo acumulado, o en inglés rollover. La idea central es que el pozo crece cuando no hay ganador y se reinicia cuando alguien acierta. Un ejemplo en el bloque: con cinco millones de boletos vendidos en el formato ficticio, la probabilidad de que nadie acierte los seis es de alrededor del setenta por ciento, así que acumular es lo normal. Lo que cuesta es percibir que un pozo grande no cambia la probabilidad de acertar. Solo cambia el premio potencial y, con él, el comportamiento de la gente. Conecta con premios compartidos y con bolsas acumuladas y redistribución.

### B41-C09 — Premios compartidos

Responde a una pregunta incómoda: si varias personas aciertan, ¿qué le toca a cada una? En un diseño de reparto proporcional, el premio del nivel se divide entre todas. La idea central es que el número de ganadores de un nivel es una variable aleatoria, no un dato fijo. Si se venden catorce millones de boletos en el formato ficticio, el número esperado de ganadores del nivel máximo es cercano a uno, pero puede ser cero, uno, dos o más. Un ejemplo resuelto más abajo calcula el premio esperado por ganador. Lo que cuesta es entender que el premio mayor «anunciado» no es el que se cobra cuando se comparte. Conecta con la distribución de Poisson de B19 y con la clase de reparto de premios compartidos.

### B41-C11 — Costo social

La pregunta es qué cuesta una lotería a la sociedad más allá del precio del boleto. La idea central es separar el gasto monetario del impacto sobre las personas y sobre los hogares. La clase enseña a plantear la evaluación: quién gasta, cuánto gasta en proporción a su ingreso, qué beneficios públicos se financian y qué riesgos existen, como el juego problemático. Un ejemplo de análisis: dos políticas con el mismo ingreso para el Estado pueden tener efectos muy distintos según quién compre más boletos. Lo difícil es no mezclar hechos con valoraciones y no afirmar cifras reales sin fuente primaria. Conecta con costo administrativo, destino de fondos y evaluación de equidad.

### B41-C13 — Probabilidad exacta

La pregunta es cómo se obtiene la probabilidad de cada categoría de premio sin aproximaciones. La respuesta es el conteo hipergeométrico: formas de acertar k números entre los seis premiados, multiplicadas por formas de fallar los restantes, divididas entre el total de combinaciones. En el formato ficticio, acertar exactamente tres números ocurre en 246.820 casos de 13.983.816, algo más del uno y medio por ciento. La clase insiste en trabajar con fracciones exactas y no con decimales redondeados. Lo que cuesta es no olvidar el término «fallar el resto» en el producto. Conecta con probabilidad por categoría y con publicación de probabilidades.

### B41-C15 — Reglas históricas

Se pregunta cómo han cambiado las reglas de las loterías y cómo se estudia ese cambio sin inventar historia. La idea central es un método: para analizar una regla pasada hay que localizar el texto original, su fecha y su ámbito, y distinguir lo que dice la norma de lo que dicen los comentaristas. La clase no afirma fechas ni países concretos. Enseña a construir una línea de tiempo con fuentes citadas y a marcar lo no verificado. Un ejemplo de ejercicio: comparar dos versiones de un reglamento ficticio y listar qué cambió. Lo que cuesta es resistir la tentación de rellenar huecos con anécdotas. Conecta con auditoría de reglas históricas y con evaluación de cambios de formato.

### B41-C17 — Auditoría

La pregunta es cómo se demuestra que un sorteo se hizo conforme a las reglas. Auditar es comprobar de forma independiente. La idea central es separar tres cosas: que el mecanismo sea correcto, que se haya aplicado como estaba escrito y que quede evidencia para quien revise después. Un ejemplo: si el reglamento dice que el equipo se verifica antes del sorteo, la auditoría busca el registro firmado de esa verificación. Lo que cuesta es entender que auditar no es sospechar, sino dejar rastro. Conecta con transparencia, con los controles de venta y con la auditoría de reglas históricas.

### B41-C19 — Transparencia

La clase responde qué debe saber el público para confiar con razón. Transparencia significa publicar reglas, probabilidades, reparto de fondos y resultados en un formato comprensible. La idea central es que publicar no basta: hay que publicar de modo que una persona sin formación matemática entienda el orden de magnitud. Un ejemplo: decir «una probabilidad entre casi catorce millones» comunica mejor que un número con ocho ceros. Lo que cuesta es equilibrar claridad y exactitud, porque una simplificación puede inducir a error. Conecta con publicación de probabilidades y con impacto social.

### B41-C21 — Modalidades numéricas y de boletos

La pregunta es qué formas puede tomar un boleto y qué cambia en las matemáticas de cada una. Hay modalidades en las que se eligen números de un conjunto, otras en que se compra un boleto con un número impreso y se sortea el número completo, y otras de raspado. La idea central es que cada modalidad define su propio espacio de resultados. Un ejemplo: elegir tres dígitos con reemplazo da mil combinaciones, mientras que elegir seis de cuarenta y nueve sin reemplazo da casi catorce millones. Lo que cuesta es no trasladar a una modalidad lo aprendido en otra. Conecta con sorteos uniformes y con probabilidad de cada categoría.

### B41-C22 — Premios fijos y variables

Se pregunta quién asume el riesgo del premio. En un premio fijo, la entidad se compromete a una cantidad, gane quien gane. En uno variable, el premio depende de lo recaudado y del número de ganadores. La idea central es que el riesgo se traslada: con premio fijo lo soporta quien opera; con premio variable lo soporta quien participa. Un ejemplo: si el nivel de tres aciertos paga una cantidad fija, la entidad debe tener reservas por si hay más ganadores de lo esperado. Lo que cuesta es calcular la variabilidad, no solo el promedio. Conecta con premios por niveles y con premios compartidos.

### B41-C23 — Probabilidad de cada categoría

Esta clase lleva la probabilidad exacta a una tabla completa: de cero a seis aciertos, con su cantidad de casos y su probabilidad. La pregunta es cómo verificar que la tabla cuadra. La respuesta es sumar todas las filas, que debe dar el total de combinaciones. En el ejemplo ficticio, 6.096.454 más 5.775.588 más 1.851.150 más 246.820 más 13.545 más 258 más 1 suma 13.983.816. Lo que cuesta es incluir las categorías especiales, como un número adicional, sin contar dos veces. Conecta con probabilidad exacta, con publicación de probabilidades y con sorteos adicionales.

### B41-C24 — Distribución de premios compartidos

La pregunta es cómo se modela cuántas personas aciertan a la vez. Si los boletos se eligen al azar, el número de ganadores de un nivel sigue aproximadamente una distribución de Poisson, con media igual a boletos vendidos por probabilidad de acierto. La idea central es que el premio esperado por ganador es menor que el premio total, porque a veces se divide. Un ejemplo resuelto más abajo da, para catorce millones de boletos, un factor cercano a 0,63. Lo que cuesta es notar que los números elegidos por la gente no son uniformes, y eso rompe la hipótesis. Conecta con premios compartidos y con bolsas acumuladas.

### B41-C25 — Bolsas acumuladas y mecanismos de redistribución

Se pregunta qué hacer con el dinero que se acumula y no se gana. Algunos diseños fijan un tope y redistribuyen el exceso a niveles inferiores, otros lo trasladan indefinidamente. La idea central es que el mecanismo de acumulación es una regla de diseño con efectos medibles sobre la dispersión de premios. Un ejemplo ficticio: un tope de acumulación que, al alcanzarse, reparte el sobrante entre el nivel de cinco y el de cuatro aciertos. Lo que cuesta es seguir el rastro del dinero entre sorteos sin perder fondos en el cálculo. Conecta con pozo acumulado y con destino de fondos.

### B41-C26 — Sorteos adicionales y dependencia

La pregunta es qué ocurre cuando un boleto participa en más de un sorteo, por ejemplo uno principal y otro complementario. La idea central es la dependencia: si ambos sorteos usan el mismo boleto, los sucesos no son independientes en la forma en que se defina el boleto, y las probabilidades conjuntas deben calcularse con cuidado. Un ejemplo: un número adicional extraído de las bolas restantes crea la categoría de cinco aciertos más el adicional, con 6 casos entre 13.983.816. Lo que cuesta es no multiplicar probabilidades sin comprobar independencia. Conecta con probabilidad por categoría y con distribuciones discretas.

### B41-C27 — Reglas de elegibilidad y caducidad

Se pregunta quién puede ganar y hasta cuándo puede cobrar. La elegibilidad define requisitos como edad, residencia o boleto válido. La caducidad fija un plazo para reclamar. La idea central es que estas reglas, aunque parecen administrativas, cambian el valor real del premio y la equidad del sistema. Un ejemplo de análisis: si los premios no reclamados vuelven al fondo, la regla de plazo afecta a cuánto se reparte. Lo que cuesta es no afirmar plazos reales: cada jurisdicción y cada fecha los fija. Conecta con destino de fondos y con auditoría.

### B41-C28 — Costo administrativo y destino de fondos

La pregunta es a dónde va cada unidad de dinero recaudada. La idea central es la descomposición: ventas igual a premios más costo administrativo más destino fijado por norma. Con un reparto ficticio del cincuenta por ciento a premios, un diez a operación y un cuarenta al destino social, cada boleto de una unidad devuelve en promedio cincuenta centésimas en premios. Estos porcentajes son inventados para el ejemplo. Lo que cuesta es leer las normas reales, porque la descomposición se expresa de formas diferentes y exige fuente primaria. Conecta con costo social y con transparencia.

### B41-C29 — Diseño de sorteos físicos

La clase pregunta cómo se diseña un sorteo con bolas, bombos o ruedas para que sea realmente uniforme. La idea central es que la uniformidad matemática es un ideal y la física real lo aproxima. Las bolas deben ser indistinguibles en peso y tamaño, el mezclado debe ser suficiente y el procedimiento debe ser público y verificable. Un ejemplo: pesar las bolas antes del sorteo y registrar el resultado. Lo que cuesta es no confundir una apariencia de azar con un mecanismo auditable. Conecta con sorteos uniformes y con auditoría.

### B41-C30 — Diseño de sorteos digitales certificados

Se pregunta cómo se sortea con un generador de números aleatorios y cómo se certifica. La idea central es que un generador digital produce secuencias que deben ser impredecibles para quien juega y reproducibles para quien audita, dos exigencias que se concilian con una semilla bien gestionada y con registros. Un ejemplo: un sorteo con semilla registrada y comprometida antes de la venta. Lo que cuesta es distinguir un generador estadísticamente bueno de uno seguro. Conecta con sorteos físicos y con auditoría. Ninguna inteligencia artificial predice un sorteo genuinamente aleatorio.

### B41-C31 — Controles de venta y emisión

La pregunta es cómo se evita que se venda un boleto después del sorteo o que se emita uno falso. La idea central es el control de cierre: un instante a partir del cual no se aceptan ventas, y un registro con sello de tiempo de cada boleto emitido. Un ejemplo: cada boleto lleva un identificador único y se comprueba contra el registro central. Lo que cuesta es aceptar que el control debe ser anterior al sorteo y no posterior. Conecta con conciliación de boletos y con auditoría. Todo se estudia con datos sintéticos y sin conexión a sistemas reales.

### B41-C32 — Conciliación de boletos

Aquí se pregunta cómo se comprueba que lo vendido, lo registrado y lo cobrado coinciden. La conciliación compara dos o más listas independientes y señala las diferencias. La idea central es que una diferencia no siempre es fraude: puede ser un error de captura o un retraso. Un ejemplo: si se registran diez millones de boletos vendidos y el fondo recibido corresponde a nueve millones novecientos noventa mil, hay diez mil boletos por explicar. Lo que cuesta es clasificar las diferencias y documentarlas. Conecta con controles de venta y con auditoría.

### B41-C33 — Publicación de probabilidades

La pregunta es qué probabilidades debe publicar una lotería y cómo. La idea central es que la información debe ser exacta, comparable y legible. Publicar para cada nivel la cantidad de combinaciones favorables y la probabilidad, en la forma «una entre N», es una práctica sensata. Un ejemplo: «una entre 13.983.816» para el nivel máximo del formato ficticio. Lo que cuesta es decidir qué simplificaciones son honestas. Conecta con probabilidad exacta, transparencia e impacto social.

### B41-C34 — Auditoría de reglas históricas

Se pregunta cómo se revisa si una regla pasada se cumplió y qué efecto tuvo. La idea central es reconstruir, con documentos primarios, qué decía la regla y qué datos hay de su aplicación. Un ejercicio: tomar un reglamento ficticio con su historial de versiones y comprobar que cada sorteo aplicó la versión vigente en su fecha. Lo que cuesta es la disciplina documental y no rellenar vacíos con memoria. Conecta con reglas históricas y con evaluación de cambios de formato.

### B41-C35 — Evaluación de cambios de formato

La pregunta es qué ocurre cuando se modifica el formato, por ejemplo al pasar de seis entre cuarenta y cinco a seis entre cuarenta y nueve. La idea central es comparar probabilidades, premios esperados y reparto antes y después. Con los números del bloque, el formato de cuarenta y nueve tiene 13.983.816 combinaciones y el de cuarenta y cinco tiene 8.145.060, es decir, el primero tiene unas 1,7 veces más combinaciones. Lo que cuesta es separar el efecto del formato del efecto del precio y del tamaño del premio. Conecta con probabilidad exacta y con reglas históricas.

### B41-C36 — Impacto social y evaluación de equidad

La clase pregunta quién gana y quién pierde con el diseño. La idea central es que una lotería puede ser matemáticamente correcta y aun así injusta en su efecto. La equidad se evalúa preguntando por la carga relativa sobre distintos grupos y por la calidad de la información que reciben. Un ejemplo de análisis: comparar el gasto como proporción del ingreso en hogares distintos con datos ficticios. Lo que cuesta es hacerlo sin moralizar y sin afirmar datos reales no verificados. Conecta con costo social, destino de fondos y transparencia, y cierra el bloque.

## Conceptos clave paso a paso

### Paso 1: el sorteo uniforme y el espacio de resultados

Empieza por lo más simple. Un sorteo uniforme es un experimento con muchos resultados posibles, todos igual de probables. A la lista de todos los resultados se la llama espacio muestral. Si el espacio tiene N resultados y los sucesos son todos igual de probables, la probabilidad de un resultado concreto es uno entre N. La de un conjunto de resultados es la cantidad de resultados del conjunto dividida entre N.

La analogía útil es un bombo con bolas idénticas. Su límite es que un bombo real nunca es perfecto, y por eso existe el diseño de sorteos físicos. En el modelo matemático la uniformidad se supone. En la práctica se construye y se audita.

### Paso 2: sacar sin devolver

En la lotería ficticia de este bloque se extraen seis números distintos de un conjunto de cuarenta y nueve. Cada número extraído no vuelve al bombo. Eso es extraer sin reemplazo. Importa porque la probabilidad de la segunda extracción depende de la primera. Si ya salió el 7, el 7 no puede salir otra vez.

Hay dos formas de contar. Una es contar secuencias, donde importa el orden: hay 49 por 48 por 47 por 46 por 45 por 44, que son 10.068.347.520 secuencias. Otra es contar conjuntos, donde el orden no importa. Como cada conjunto de seis números puede ordenarse de 6 factorial, es decir 720, formas distintas, se divide: 10.068.347.520 entre 720 da 13.983.816. Ese número es el coeficiente binomial «49 sobre 6» y cuenta los conjuntos posibles. Ese es el espacio muestral útil para un boleto.

### Paso 3: acertar exactamente k números

Tu boleto tiene seis números. El sorteo tiene seis números ganadores. Quieres saber cuántos boletos posibles tienen exactamente k aciertos. Piensa en dos grupos de números: los seis ganadores y los cuarenta y tres restantes. Para acertar k, eliges k de los seis ganadores y 6 menos k de los cuarenta y tres restantes. Se multiplican las dos cantidades porque las elecciones son independientes entre sí:

casos con k aciertos = C(6, k) · C(43, 6 − k)

Aquí C(n, k) es el coeficiente binomial, que cuenta formas de elegir k elementos de n. La probabilidad es esa cantidad entre 13.983.816. A este modelo se le llama distribución hipergeométrica, y es la que da forma a todas las tablas de probabilidad de una lotería de este tipo.

### Paso 4: del recuento a los niveles de premio

Un nivel de premio es una categoría de acierto con su propia regla de pago. Para diseñarlos hay una idea guía: cuanto menos probable es una categoría, más debe pagar. Pero ese «más» es una decisión, no una ley matemática. Se decide qué fracción del fondo de premios va a cada nivel, y de ahí sale el premio por ganador cuando se conoce cuántos fueron.

Piensa en una tarta. El fondo de premios es la tarta. Cada nivel recibe una porción. Dentro de cada porción, los ganadores del nivel se reparten el trozo. Si hay muchos ganadores, tocan trozos pequeños. Si no hay ninguno, el trozo queda sin comer. En ese caso el diseño debe decir qué se hace con él, y ahí aparece el pozo acumulado.

### Paso 5: premio fijo, premio variable y quién soporta el riesgo

Cuando el premio de un nivel es variable, el reparto depende de las ventas y del número de ganadores. Cuando es fijo, la entidad se compromete a una suma. La diferencia no es de forma, es de riesgo. El premio fijo traslada la incertidumbre a quien opera. El variable la traslada a quien gana, porque su premio puede salir mayor o menor de lo imaginado.

Un diseño real mezcla ambos. Los niveles bajos suelen ser más estables y los altos más variables. La clase de premios fijos y variables enseña a calcular, para cada nivel, no solo el promedio sino también cuánto puede desviarse.

### Paso 6: cuántas personas aciertan a la vez

Supón que se venden S boletos y que cada uno es independiente y uniforme. La probabilidad de que un boleto acierte el nivel máximo es p. El número esperado de ganadores es S por p. Llamemos L a ese valor. Cuando S es grande y p es pequeño, el número de ganadores se parece mucho a una distribución de Poisson de media L. Esa distribución da la probabilidad de k ganadores como L elevado a k, por e elevado a menos L, dividido entre k factorial. Aquí e es el número 2,71828… que aparece al calcular con exponenciales.

Con ella se obtienen dos cantidades importantes. La probabilidad de que nadie gane es e elevado a menos L, y es la probabilidad de que haya acumulación. Y el premio esperado por ganador, si el premio total se divide entre todos los ganadores, resulta ser (1 menos e a la menos L) dividido entre L, multiplicado por el premio total. Ese factor siempre es menor que uno cuando L es positivo. Compartir tiene costo.

La hipótesis de boletos independientes y uniformes es un modelo. En la realidad la gente no elige números al azar, y por eso hay más coincidencias de las que predice el modelo. El método no cambia, pero los datos para calibrarlo deben venir de ventas reales, que este programa no usa.

### Paso 7: el pozo que se acumula

El pozo acumulado es el dinero de un nivel que nadie ganó y que pasa al sorteo siguiente. La probabilidad de acumular en un sorteo es e elevado a menos L. Si L es pequeño, casi seguro acumulas. Si L es grande, casi seguro alguien gana. Hay un equilibrio entre ventas y probabilidad de acierto que el diseñador puede mover cambiando el tamaño del formato.

Un punto sutil: el pozo no cambia la probabilidad de acertar. Solo cambia el tamaño del premio. Pero sí cambia el comportamiento de la gente, y por tanto S. Ese bucle, premio grande, más ventas, más probabilidad de reparto, es una de las razones por las que el diseño no se puede evaluar solo con la matemática del sorteo.

### Paso 8: de dónde sale el dinero y a dónde va

El balance es sencillo. Todo lo recaudado se reparte en tres partes: premios, costo administrativo y destino fijado por la norma. Si el porcentaje de premios es r, entonces por cada unidad de dinero que paga una persona, la esperanza matemática de lo que recibe en premios es r, sin contar efectos de compartir. A esa razón se la llama retorno al jugador, o RTP por sus siglas en inglés. En una lotería con premios variables, el RTP es un promedio de largo plazo y no una garantía para ningún boleto individual.

Se sigue que, por diseño, el valor esperado de un boleto es menor que su precio siempre que la parte de premios sea menor que la recaudación. Eso no es un defecto técnico. Es una consecuencia de que haya costos y destino social. La pregunta de política pública es si esa estructura se comunica con claridad y si el destino de fondos se cumple.

### Paso 9: integridad, auditoría y conciliación

Un buen diseño matemático puede arruinarse con un mal proceso. La integridad se protege en tres momentos. Antes del sorteo, con controles de emisión y de cierre de ventas. Durante el sorteo, con un mecanismo físico o digital verificable. Después, con conciliación entre boletos vendidos, dinero recibido y premios pagados.

Auditar es dejar que alguien independiente repita esas comprobaciones con la evidencia que quedó. Por eso cada paso debe dejar rastro: registros con fecha, identificadores únicos, actas firmadas. Sin rastro no hay auditoría posible, solo confianza.

### Paso 10: transparencia y honestidad numérica

Publicar probabilidades es una obligación moral antes que técnica. Decir «una entre 13.983.816» es exacto. Decir «muy difícil» no informa. Decir «tienes grandes posibilidades» es engañoso. Una buena publicación incluye las probabilidades de todos los niveles, el reparto del dinero y la advertencia de que el promedio de largo plazo no es lo que obtiene una persona concreta.

Por último, la evaluación social. No basta con que el diseño sea legal. Hay que preguntar cómo se distribuye la carga, qué se hace con quienes juegan más de lo que pueden y si la publicidad respeta la verdad sobre las probabilidades. Estas preguntas se contestan con evidencia, y esa evidencia se cita con su fuente y su vigencia.

## Ejemplos guiados

Los tres primeros son numéricos y se comprobaron con Python. Los dos últimos son casos de análisis. Todo el material es ficticio: una lotería de seis números entre cuarenta y nueve, con boletos de una unidad monetaria.

### Ejemplo 1: la tabla de probabilidades por aciertos

Objetivo: calcular cuántas combinaciones dan cada número de aciertos y comprobar que suman el total.

Paso 1: el total es C(49, 6). Paso 2: para cada k de 0 a 6 se calcula C(6, k) por C(43, 6 − k). Paso 3: se dividen entre el total.

```python
from math import comb
T = comb(49, 6)
for k in range(7):
    n = comb(6, k) * comb(43, 6 - k)
    print(k, n, n / T)
```

Resultado: 0 aciertos, 6.096.454 casos, probabilidad 0,4360. 1 acierto, 5.775.588 casos, 0,4130. 2 aciertos, 1.851.150 casos, 0,1324. 3 aciertos, 246.820 casos, 0,01765. 4 aciertos, 13.545 casos, 0,000969. 5 aciertos, 258 casos, 0,0000184. 6 aciertos, 1 caso, 0,0000000715. El total es 13.983.816, comprobado al sumar.

Lectura: la probabilidad de acertar los seis es una entre 13.983.816. Con tres aciertos es una entre unos 56,7. Esa abismal diferencia justifica el diseño por niveles. Este ejemplo es la base de la segunda figura del bloque.

### Ejemplo 2: reparto por niveles con precio de una unidad

Objetivo: ver cuánto paga cada nivel y qué retorno resulta, bajo un reparto inventado.

Suposición: se venden 10.000.000 de boletos de una unidad. El 50 % de las ventas va a premios, es decir 5.000.000. Ese fondo se reparte así: 40 % al nivel de seis aciertos, 10 % al de cinco, 20 % al de cuatro y 30 % al de tres. Los porcentajes suman 100 % del fondo. El número esperado de ganadores de cada nivel es 10.000.000 por su probabilidad.

Cálculo para el nivel de seis aciertos: ganadores esperados 0,715; fondo del nivel 2.000.000 (el 40 % de 5.000.000); premio por ganador, suponiendo que hay uno, de 2.796.763. Para el nivel de cinco: 184,5 ganadores esperados, fondo 500.000, premio de unas 2.710. Para cuatro: 9.686 ganadores, fondo 1.000.000, premio de unas 103. Para tres: 176.504 ganadores, fondo 1.500.000, premio de unas 8,5.

Aquí hay una trampa de lectura que conviene señalar. El premio del nivel de seis aciertos de 2.796.763 se obtiene dividiendo el fondo del nivel entre la cantidad esperada de ganadores, 0,715, que es un promedio y no un caso real. En un sorteo concreto habrá 0, 1 o más ganadores. Por eso el cálculo correcto del premio por ganador es condicional: dado que hay al menos uno. Es el tema del ejemplo 3.

### Ejemplo 3: el costo de compartir

Objetivo: calcular la probabilidad de acumular y el premio esperado por ganador con tres tamaños de venta.

Para el nivel máximo, p = 1/13.983.816. Con S boletos, L = S/13.983.816. La probabilidad de que nadie acierte es e elevado a menos L. El factor de compartir, que es el premio esperado por ganador como fracción del premio total dado que hay ganadores, se toma como (1 menos e a la menos L) dividido entre L.

```python
from math import exp, comb
T = comb(49, 6)
for S in (5_000_000, 14_000_000, 40_000_000):
    L = S / T
    print(S, round(L, 4), round(exp(-L), 4), round((1 - exp(-L)) / L, 4))
```

Resultados: con 5.000.000 de boletos, L = 0,3576, la probabilidad de acumular es 0,6994 y el factor es 0,8408. Con 14.000.000, L = 1,0012, acumular tiene probabilidad 0,3675 y el factor es 0,6318. Con 40.000.000, L = 2,8604, acumular tiene probabilidad 0,0572 y el factor es 0,3296.

Lectura: cuantos más boletos, menos acumulación y más reparto. Con catorce millones, un premio anunciado se paga entero solo en una parte de los casos, y en promedio vale cerca del 63 % de lo anunciado. Eso es una propiedad del diseño, no un fraude. Y es una razón de peso para publicar con claridad cómo se reparte.

Observa también un dato complementario con L = 1,0012: dado que alguien gana, la probabilidad de que haya dos o más ganadores es de aproximadamente 0,418. Esto se comprobó con la misma fórmula de Poisson. Es una cifra del modelo, no una medición de ninguna lotería real.

### Ejemplo 4: un número adicional crea una categoría nueva

Muchos formatos añaden un séptimo número extraído de los cuarenta y tres restantes. Se pide cuántos boletos aciertan cinco números más el adicional. Se eligen cinco de los seis ganadores, y el sexto número del boleto debe ser justamente el adicional: C(6, 5) por 1 igual a 6 casos. Probabilidad: 6 entre 13.983.816, es decir una entre 2.330.636.

La categoría «cinco aciertos sin adicional» deja de ser los 258 casos de la tabla del ejemplo 1 y pasa a ser 258 menos 6, es decir 252 casos. Lo importante es la lógica: al crear una categoría nueva se quita casos a otra, y la suma total debe seguir siendo 13.983.816. Si no cuadra, hay un doble conteo.

### Ejemplo 5: caso de conciliación

Datos ficticios. El registro de emisión indica 10.000.000 de boletos vendidos. La cuenta de recaudación muestra el equivalente a 9.990.000. Se piden los pasos de análisis.

Primero se calcula la diferencia: 10.000 boletos, el 0,1 % de lo vendido. Segundo, se clasifica: ¿hay boletos anulados, devoluciones, ventas cuyo cobro se registra con retraso? Tercero, se busca evidencia para cada categoría. Cuarto, se documenta lo que queda sin explicar y se escala. Quinto, se comprueba que ninguna de esas diferencias cambia la elegibilidad de boletos en el sorteo. La conciliación no acusa a nadie: delimita la diferencia y deja constancia de cómo se resolvió.

## Errores frecuentes y malentendidos

El primer error es creer que un número «debe salir» porque lleva tiempo sin salir. En un sorteo uniforme con extracciones independientes entre sorteos, el bombo no tiene memoria. Cada sorteo empieza de cero. La idea contraria se llama a veces falacia del jugador. La corrección es recordar que la probabilidad de cada combinación es la misma en cada sorteo.

El segundo error es pensar que una combinación «bonita» es menos probable que una «fea». Los números del uno al seis tienen la misma probabilidad que cualquier otro conjunto de seis. Lo que cambia es que muchas personas eligen patrones, y eso afecta al reparto de premios compartidos, no a la probabilidad de salir.

El tercero es confundir probabilidad con premio. Un pozo grande no hace más fácil acertar. Hace mayor el premio posible, y suele aumentar las ventas, lo que a su vez puede aumentar el reparto. Quien confunda las dos cosas razonará mal sobre cualquier diseño.

El cuarto es multiplicar probabilidades sin comprobar independencia. En la extracción sin reemplazo la segunda bola depende de la primera. Si se multiplica como si no dependieran, se obtiene un número incorrecto. El camino correcto es el de probabilidades condicionales, o el de contar conjuntos con coeficientes binomiales.

El quinto es olvidar el factor «fallar el resto». Al contar los casos con k aciertos, quien solo calcula C(6, k) está contando las formas de elegir los aciertos, pero no las de completar el boleto con números que no ganan. Hay que multiplicar por C(43, 6 − k).

El sexto es el redondeo prematuro. Si se redondea 0,0000000715 a cero, desaparece la categoría más importante. Por eso se trabaja con fracciones exactas y, al presentar, con la forma «una entre N».

El séptimo es afirmar cifras reales de memoria. Es tentador decir que tal lotería devuelve tal porcentaje o que tal ley fija tal plazo. Si no has leído el texto vigente, no lo sabes. La corrección es citar fuente primaria con fecha o escribir «consulta en línea no verificada».

El octavo es confundir auditoría con sospecha. Una auditoría que no encuentra problemas es un buen resultado. Su valor está en la evidencia que deja, no en acusar a nadie.

El noveno es creer que la inteligencia artificial o la computación cuántica pueden predecir un sorteo genuinamente aleatorio. No pueden. Un sistema que lo lograra demostraría que el sorteo no era aleatorio, y entonces sería un fallo de diseño que la auditoría debería detectar.

El décimo es olvidar el factor humano en el costo social. El diseño matemático puede ser limpio y el efecto sobre ciertos hogares, grave. Evaluar equidad exige preguntar por quién soporta la carga, no solo por el promedio.

## Glosario bilingüe

- Sorteo uniforme (uniform draw): aquel en que todos los resultados posibles son igual de probables.
- Espacio muestral (sample space): conjunto de todos los resultados posibles.
- Extracción sin reemplazo (drawing without replacement): sacar elementos sin devolverlos, de modo que no se repiten.
- Coeficiente binomial (binomial coefficient): cantidad de formas de elegir k elementos de n sin importar el orden.
- Distribución hipergeométrica (hypergeometric distribution): distribución de los aciertos al extraer sin reemplazo de una población con dos tipos de elementos.
- Nivel de premio (prize tier): categoría de acierto con su propia regla de pago.
- Fondo de premios (prize fund): parte de lo recaudado destinada a pagar premios.
- Pozo acumulado (rollover, jackpot carry-over): dinero de un nivel sin ganador que pasa al sorteo siguiente.
- Premio compartido (shared prize, split prize): premio que se divide entre varios ganadores del mismo nivel.
- Retorno al jugador (return to player, RTP): fracción de lo apostado que se devuelve en premios en promedio de largo plazo.
- Valor esperado (expected value): promedio a largo plazo de una cantidad aleatoria.
- Distribución de Poisson (Poisson distribution): modelo del número de sucesos raros en un conjunto grande de intentos.
- Costo administrativo (administrative cost): parte de la recaudación que cubre la operación.
- Auditoría (audit): comprobación independiente de que algo se hizo conforme a lo establecido.
- Conciliación (reconciliation): comparación de registros independientes para explicar diferencias.
- Elegibilidad (eligibility): conjunto de condiciones para poder ganar o cobrar.
- Caducidad (expiry): plazo tras el cual un premio ya no puede reclamarse.
- Generador de números aleatorios (random number generator, RNG): mecanismo que produce secuencias para sortear.
- Semilla (seed): valor inicial que determina la secuencia de un generador digital.
- Equidad (equity, fairness): reparto justo de cargas y beneficios entre grupos.

## Al terminar podrás

Al terminar el bloque deberías poder hacer cosas concretas, no solo recitar ideas.

Podrás calcular, para un formato de sorteo sin reemplazo, el espacio muestral y la probabilidad exacta de cada nivel, y comprobar que la tabla suma el total. Podrás explicar con tus palabras la diferencia entre contar secuencias y contar conjuntos.

Podrás diseñar, en el papel y con datos ficticios, una estructura de niveles de premio con su reparto del fondo, y calcular el premio por ganador en un escenario. Podrás decir cuándo un premio es fijo y cuándo variable, y quién soporta el riesgo en cada caso.

Podrás modelar el número de ganadores de un nivel con una distribución de Poisson, calcular la probabilidad de acumulación y el factor de compartir, e interpretar esos números sin exagerar su alcance.

Podrás describir qué controles protegen la integridad de un sorteo físico o digital, qué es una conciliación y qué evidencia debe dejar una auditoría.

Podrás leer una norma o un reglamento con método: identificar la fecha, el ámbito, qué fija y qué no, y qué datos faltan para afirmar algo. Sabrás decir «esto necesita fuente primaria» sin vergüenza.

Y podrás evaluar un cambio de formato o un diseño desde la equidad, formulando preguntas bien planteadas sobre quién gana, quién paga y quién informa.

## El hilo entre las clases

Si el bloque fuera un viaje, empezaría en un bombo y terminaría en una pregunta de política pública. Las diez primeras clases construyen la lógica: se define un sorteo uniforme, se extrae sin reemplazo, se calcula la probabilidad exacta, se reparte el fondo en niveles, se acumula lo no ganado, se comparte lo ganado entre varios y se mira el costo social. Las reglas históricas, la auditoría y la transparencia son la otra cara: cómo se escribe, se vigila y se cuenta todo eso.

Las dieciséis clases de profundización toman cada una de esas ideas y la llevan a un caso más fino. Modalidades de boletos amplía el espacio de resultados. Premios fijos y variables precisa quién asume el riesgo. Probabilidad de cada categoría completa la tabla. Distribución de premios compartidos introduce el modelo de Poisson. Bolsas acumuladas refina la mecánica del pozo. Sorteos adicionales trae la dependencia.

Después viene el bloque de operación: elegibilidad y caducidad, costos y destino, sorteos físicos, sorteos digitales, controles de venta y conciliación. Es la parte menos matemática y más valiosa para quien audita. Cierran la publicación de probabilidades, la auditoría histórica, la evaluación de cambios de formato y la equidad.

Hay un hilo que atraviesa todo. Es la pregunta «¿cómo lo sabes?». En cada clase, un número debe venir de un cálculo y una afirmación sobre el mundo debe venir de una fuente. Quien aprende a hacer esa pregunta ya domina la mitad del bloque.

## Debates abiertos y límites

Este tema tiene discusiones legítimas que no se resuelven con una fórmula, y conviene presentarlas como abiertas.

La primera es la tensión entre atractivo y protección. Premios mayores atraen más participación, pero también pueden fomentar un gasto que algunas personas no pueden sostener. Dónde poner el límite es una decisión política que depende de valores, no solo de datos.

La segunda es cuánta información es suficiente. Publicar todas las probabilidades es exacto, pero puede abrumar. Simplificar es más legible, pero puede engañar. No hay una respuesta única, y por eso se estudia con ejemplos y no con recetas.

La tercera es el destino de los fondos. Que una parte de lo recaudado vaya a un fin social es un argumento de quienes defienden el sistema y un motivo de crítica para quienes sostienen que se financia con un gasto regresivo. Esta guía no toma partido. Dice cómo plantear la pregunta y qué evidencia se necesita.

La cuarta es el límite del modelo. El modelo de Poisson supone elecciones al azar, y la gente no elige al azar. Cuánto distorsiona eso el reparto es una pregunta empírica que exige datos que este programa no maneja.

La quinta son los sorteos digitales. Certificar un generador exige conocimientos de criptografía y de pruebas estadísticas que van más allá de este bloque. Se presenta la idea general y se remite a bloques posteriores y a las normas técnicas, que hay que consultar en su versión vigente.

Un límite adicional es de método. Este bloque no analiza casos reales con datos reales. Eso exigiría fuentes primarias y vigentes, y el programa solo trabaja con datos sintéticos o públicos autorizados, sin conexión a operadores ni a bancos.

## Cómo estudiar el bloque

Primero, lee la guía entera una vez sin detenerte, solo para tener el mapa. Después, haz los cálculos del ejemplo 1 con tu propio código y comprueba que obtienes los mismos números. Si no coinciden, busca el término que falta antes de seguir.

Segundo, trabaja por fases. En el núcleo conceptual, dedica una sesión corta a cada clase. Escribe en una hoja la pregunta que responde, la idea central y un ejemplo propio. En la profundización, agrupa las clases por afinidad: probabilidad, dinero, integridad e impacto.

Tercero, practica la comprobación cruzada. Cada vez que calcules una probabilidad, comprueba que las probabilidades de todas las categorías suman uno. Cada vez que repartas dinero, comprueba que la suma de premios no supera el fondo.

Cuarto, ensaya la lectura de normas con documentos ficticios que te inventes o con textos públicos que consultes tú mismo. Practica el hábito de anotar fecha y fuente, y de escribir «no verificado» donde corresponda.

Quinto, usa la autoevaluación del bloque. Respóndela por escrito antes de mirar las soluciones. Las preguntas numéricas tienen verificación con código; las de análisis tienen criterios de respuesta.

Sexto, explica lo aprendido a alguien más. Si puedes decir en tres frases por qué el premio esperado por ganador es menor que el premio anunciado, lo has entendido. Si necesitas diez, repite el ejemplo 3.

Por último, cuida el ritmo. Veintiséis clases son muchas. Es razonable estudiar dos o tres por semana y repasar cada cierto tiempo.

## Para dar el bloque por cerrado

Puedes considerar el bloque cerrado cuando cumplas estas condiciones, comprobables por ti.

Sabes calcular de memoria el método para obtener la probabilidad de un nivel y lo has ejecutado con código para el formato del ejemplo. Tu tabla suma el total de combinaciones.

Puedes explicar, sin leer, por qué el pozo acumulado no cambia la probabilidad de acertar, y por qué compartir reduce el premio esperado por ganador.

Has resuelto la autoevaluación con al menos ocho respuestas correctas de diez, y has entendido los errores de las demás.

Has redactado, para un reglamento ficticio de una página, una lista de cinco preguntas de auditoría con la evidencia que pedirías.

Y entiendes qué no sabes: no tienes cifras reales de ninguna lotería y sabes dónde buscarlas. Una advertencia final de honestidad: dar el bloque por cerrado en esta guía significa dominar el temario, no certificar que las clases estén completas. Las clases siguen siendo fichas por desarrollar, y ninguna se declara completa sin revisión humana independiente.

## Referencias

Obras de referencia general que se pueden consultar para los fundamentos. Todas figuran como consulta en línea no verificada: confirma edición, año y disponibilidad antes de citarlas.

- William Feller, *An Introduction to Probability Theory and Its Applications*, volumen 1: tratado clásico de probabilidad discreta, incluye combinatoria y la aproximación de Poisson. Consulta en línea no verificada.
- Sheldon Ross, *A First Course in Probability*: texto introductorio con distribuciones discretas, valor esperado y problemas de combinatoria. Consulta en línea no verificada.
- Ronald Graham, Donald Knuth y Oren Patashnik, *Concrete Mathematics*: referencia para coeficientes binomiales y técnicas de conteo. Consulta en línea no verificada.
- Normas y reglamentos vigentes de la jurisdicción que se estudie: la fuente primaria para cualquier dato de reglas, plazos, reparto de fondos o probabilidades publicadas. Deben localizarse en el boletín oficial correspondiente y citarse con su fecha. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B40 Métodos históricos y fracasos](../B40/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B42 Loterías de Chile →](../B42/README.md)**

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
