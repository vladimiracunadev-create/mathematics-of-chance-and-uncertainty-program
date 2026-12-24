<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 39 — Investigadores de deportes e hípica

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

**[← B38 Matemáticos de casinos](../B38/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B40 Métodos históricos y fracasos →](../B40/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 39 — Investigadores de deportes e hípica](../../assets/diagramas/bloques/B39.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque trata de una pregunta que parece sencilla y no lo es: cuando alguien afirma que un modelo estadístico predice bien los resultados de un deporte, ¿qué hace falta para creerlo? Aquí estudiamos a las personas y las ideas que, en las carreras de caballos y en deportes como el fútbol o el ajedrez, intentaron convertir datos en pronósticos. Pero no las estudiamos como héroes ni como fórmulas mágicas. Las estudiamos como casos de método.

Un método es una manera ordenada de pasar de los datos a una conclusión. Cada nombre del temario representa una idea concreta. Benter, Bolton y Chapman se asocian con modelos que estiman la probabilidad de que cada caballo gane una carrera. Dixon y Coles se asocian con un modelo de goles para el fútbol. Elo y Glickman se asocian con sistemas que asignan una puntuación a cada jugador o equipo y la actualizan partido a partido. Ziemba se asocia con el estudio de los mercados de apuestas como si fueran mercados financieros. Woods aparece como el caso en que la evidencia pública es escasa y hay que aprender a razonar con ella.

El bloque no enseña a apostar. Tampoco promete que exista un modelo que gane dinero. Lo que sí enseña es a leer un artículo o un relato de éxito con las preguntas correctas: ¿con qué datos se ajustó el modelo?, ¿con qué datos se probó?, ¿se midió contra una referencia sensata?, ¿cuánta incertidumbre admite la cifra?, ¿quién cuenta la historia y qué gana contándola?

Hay una razón para unir deporte e hípica en un mismo bloque. Ambos son laboratorios naturales. Producen resultados repetidos, con reglas estables y con un registro público de lo ocurrido. Eso permite comprobar una predicción contra la realidad, algo imposible en muchos otros terrenos. Al mismo tiempo, son terrenos con mucho ruido, con mercados que reaccionan a la información y con relatos muy atractivos que no siempre resisten un examen. Esa mezcla los hace ideales para aprender a pensar con cuidado.

Una advertencia sobre el estado del trabajo. Este documento es la guía de estudio del bloque. Describe qué se estudia, cómo se conecta y cómo se aprende. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Aquí encontrarás explicaciones y ejemplos con cifras comprobadas con código, pero nada de esto equivale a una clase terminada y revisada por una persona ajena al proyecto.

Otra advertencia, que conviene tener presente desde el inicio. Los nombres, fechas, resultados y cifras históricas concretos no se afirman aquí salvo que sean muy conocidos y seguros. Cuando una cifra o un hecho dependa de una fuente, se dice que debe verificarse con la fuente primaria y con su vigencia. Esa honestidad forma parte de la lección: en este terreno circulan muchas cifras repetidas sin comprobar.

Por último, un aviso de alcance. Todo lo que sigue es material de estudio y de investigación. No es asesoría de apuestas, financiera ni jurídica. Los números de los ejemplos son inventados o calculados a propósito para ilustrar un método. Ninguno describe la rentabilidad de nadie.

## Por qué está en ese lugar de la ruta

El bloque tiene dos prerrequisitos: [B25](../B25/README.md), dedicado a la regresión y la causalidad, y [B36](../B36/README.md), dedicado a los orígenes históricos. Los dos explican por qué el bloque está donde está.

De la regresión viene la herramienta. Casi todos los modelos de este bloque son regresiones disfrazadas. Un modelo para caballos estima una probabilidad a partir de rasgos como la forma reciente o la distancia. Un modelo de goles estima cuántos goles esperamos de cada equipo a partir de su fuerza ofensiva y defensiva. Un sistema de rating es, en el fondo, un ajuste continuo de una estimación. Si no tienes clara la idea de ajustar un modelo, de interpretar sus coeficientes y de distinguir correlación de causa, estas clases parecerán recetas.

De la causalidad viene la cautela. Que una variable sirva para predecir no significa que provoque el resultado. Un caballo que gana mucho tiene un buen historial, pero el historial no lo hace ganar; es un reflejo de su calidad. Distinguir predicción de explicación evita muchos malentendidos que veremos más adelante.

De los orígenes históricos viene el contexto. B36 enseña a leer la historia del azar y de las apuestas con método, separando lo documentado de lo legendario. Eso es justo lo que se necesita para las clases sobre Woods y sobre los estudios contradictorios. Allí no se trata de recordar anécdotas, sino de preguntar qué fuente respalda cada afirmación.

Hay también un motivo de orden pedagógico. La justificación del bloque, tal como figura en el temario, dice que la hípica y el deporte requieren verificar resultados fuera de muestra y distinguir investigación de ganancias atribuidas. Esa frase resume el bloque entero. «Fuera de muestra» significa probar el modelo con datos que no usó para aprender. «Ganancias atribuidas» significa beneficios que otros dicen que alguien obtuvo, sin que sepamos si es cierto. Para entender ambas ideas hace falta haber estudiado regresión y haber aprendido a desconfiar de las historias.

Dentro del programa, este bloque funciona como un punto de aplicación. Reúne herramientas de bloques anteriores y las pone a prueba en un terreno con mercado, con competencia y con relatos. Más adelante, la misma disciplina servirá para evaluar cualquier sistema de pronóstico, también los que no tienen nada que ver con apuestas, como clasificar universidades o prever demanda. Esa transferencia es el cierre natural del bloque.

## Antes de empezar

Para seguir este bloque te conviene traer cuatro ideas ya conocidas, aunque sea de forma básica.

La primera es la probabilidad como número entre cero y uno. Una probabilidad de 0,25 equivale a una de cada cuatro posibilidades, o veinticinco por ciento. La segunda es la idea de modelo: una simplificación de la realidad con parámetros que se estiman a partir de datos. La tercera es la regresión, es decir, ajustar una relación entre variables. La cuarta es la desconfianza metódica: preguntar siempre de dónde sale un dato antes de usarlo.

También te ayudará saber leer una cuota. En el vocabulario de las apuestas, una cuota decimal indica cuánto se recibe por cada unidad apostada si se acierta, incluyendo la unidad inicial. Una cuota de 2,50 equivale a una probabilidad implícita de uno dividido entre 2,50, que es 0,40. Usaremos esa conversión solo como lenguaje para hablar de precios y de probabilidades. No es una invitación a apostar.

Dos hábitos de trabajo te ayudarán desde el principio. El primero es separar siempre tres cosas: lo que dice una fuente, lo que tú entiendes de ella y lo que tú infieres. El segundo es anotar la fecha y el alcance de cada afirmación. Una regla de un mercado en un año y un lugar no vale como ley universal.

Sobre el código: Python se usa como cuaderno de comprobación. Los fragmentos son cortos y se apoyan en la biblioteca estándar. Si no programas, puedes leer el resultado y compararlo con el cálculo a mano que se muestra en el texto. Para quien sí programa, cada ejemplo puede reproducirse en pocas líneas.

Una nota de notación. En el texto escribimos la coma decimal, como en español. En el código se usa el punto. Cuando aparece un símbolo, como la letra griega rho o la letra K, se explica la primera vez. Si algún término te resulta nuevo, el glosario bilingüe al final trae su equivalente en inglés, útil para leer fuentes originales.

Y una nota de ánimo. Este es un bloque donde es fácil sentirse impresionado por los nombres. Conviene recordar que un nombre famoso no es una demostración. Lo que cuenta es el método y lo que podemos comprobar. Si en algún momento sientes que «te falta saber más del autor», recuerda que justo esa duda es sana: es la pregunta por la evidencia.

## Mapa del bloque

El bloque tiene veintitrés clases en dos fases. La primera fase, llamada núcleo conceptual, reúne diez clases dedicadas cada una a un nombre o idea: Benter, Woods, Bolton, Chapman, Dixon, Coles, Elo, Glickman, Ziemba y los mercados eficientes. La segunda fase, llamada profundización y transferencia, reúne trece clases que vuelven sobre esas ideas con más detalle, las comparan, las ponen a prueba y las llevan a otros terrenos.

Una forma útil de ordenar el bloque es agruparlo en cinco familias de ideas. Las verás en la primera figura. La primera familia son los modelos de carreras y de orden de llegada. La segunda son los modelos de goles y marcadores. La tercera son los sistemas de rating. La cuarta es la de mercados y eficiencia. La quinta es la de evidencia y validación, que atraviesa a todas las demás.

![Cinco familias de ideas del bloque: carreras, goles, rating, mercados y evidencia, todas apuntando a la misma pregunta sobre la evidencia fuera de muestra](../../assets/diagrams/B39/01-familias-de-modelos.svg)

La figura muestra algo importante en su parte inferior. Las cuatro primeras familias son técnicas distintas, pero todas desembocan en una única pregunta: ¿qué evidencia fuera de muestra sostiene la afirmación? Por eso la quinta familia no es un apéndice. Es el criterio con el que se juzgan las otras.

El siguiente diagrama muestra cómo se apoyan unas clases en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  RG[Regresión y causalidad B25] --> BE[Benter]
  HI[Orígenes históricos B36] --> WO[Woods y evidencia pública]
  BE --> BC[Bolton y Chapman]
  BC --> RO[Modelos de rango y orden]
  RG --> DC[Dixon y Coles]
  DC --> DL[Corrección de resultados bajos]
  RG --> EL[Elo]
  EL --> GL[Glickman e incertidumbre]
  HI --> ME[Mercados eficientes]
  ME --> ZI[Ziemba y finanzas]
  ZI --> EC[Estudios contradictorios]
  WO --> EC
  RO --> VA[Retrospectiva frente a prospectiva]
  DL --> VA
  GL --> VA
  EC --> VA
  VA --> TR[Transferencia no comercial]
  BD[Bases de datos deportivas] --> VA
```

En el diagrama se ve que la validación es un punto de llegada. Los modelos de carreras, de goles y de rating confluyen en ella, junto con el estudio de los mercados. Y de ella sale la transferencia a otros terrenos.

La segunda figura explica la idea que más pesa en el bloque: la diferencia entre mirar el pasado y esperar al futuro.

![Línea de tiempo con tres formas de evaluar un modelo: sobre lo mismo, sobre datos reservados y de forma prospectiva](../../assets/diagrams/B39/02-retrospectiva-y-prospectiva.svg)

Léela de arriba abajo. En la franja superior hay un eje de tiempo con tres tramos: el pasado con el que se ajusta el modelo, los datos que se reservan y el futuro que aún no ocurrió. En la opción A, el modelo se evalúa sobre los mismos datos con los que se ajustó. Es la forma más cómoda y la menos fiable, porque el modelo ya vio las respuestas. En la opción B, se ajusta con una parte y se mide con otra reservada. Es mejor, aunque todavía puede haber filtraciones si el investigador probó muchos modelos y se quedó con el que mejor funcionó en lo reservado. En la opción C, se fija el método, se registra la predicción con su fecha y solo después se conoce el resultado. Es la prueba más exigente. La clase sobre validación retrospectiva frente a prospectiva desarrolla esta figura.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B39-C01 — Benter](B39-C01.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C03 — Woods](B39-C03.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C05 — Bolton](B39-C05.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C07 — Chapman](B39-C07.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C09 — Dixon](B39-C09.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C11 — Coles](B39-C11.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C13 — Elo](B39-C13.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C15 — Glickman](B39-C15.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C17 — Ziemba](B39-C17.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C19 — Mercados eficientes](B39-C19.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C21 — Benter y su publicación original](B39-C21.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C22 — Bolton y Chapman: comparación de modelos](B39-C22.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C23 — Woods y límites de evidencia pública](B39-C23.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C24 — Modelos de rango y orden](B39-C24.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C25 — Dixon-Coles y corrección de resultados bajos](B39-C25.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C26 — Elo como sistema de rating](B39-C26.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C27 — Glicko y estimación de incertidumbre](B39-C27.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C28 — Ziemba y finanzas de mercados](B39-C28.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C29 — Investigadores de predicción deportiva contemporánea](B39-C29.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C30 — Historia de bases de datos deportivas](B39-C30.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C31 — Estudios de eficiencia y resultados contradictorios](B39-C31.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C32 — Validación retrospectiva frente a prospectiva](B39-C32.md) | 📝 ficha (por desarrollar) | B25, B36 |
| [B39-C33 — Transferencia a clasificación y pronósticos no comerciales](B39-C33.md) | 📝 ficha (por desarrollar) | B25, B36 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue un guion parecido: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar. Lo que lees es lo que se estudiará, no una clase ya escrita.

### B39-C01 — Benter

La pregunta es cómo se construye un modelo que convierta datos de carreras en la probabilidad de que cada caballo gane. El nombre de Benter se asocia en la literatura con un informe publicado sobre sistemas informáticos para analizar carreras de caballos. La idea central es doble. Primero, se estima la calidad de cada caballo con una regresión sobre variables observables. Segundo, esa estimación se compara con la que está implícita en los precios del mercado, porque lo interesante no es acertar el ganador sino saber si el modelo añade información que el mercado ya no tiene.

Un ejemplo breve: si el mercado asigna un veinte por ciento a un caballo y tu modelo un veinticinco, la diferencia no prueba nada por sí sola. Puede ser información real o puede ser ruido de estimación. La clase enseña a plantear esa diferencia como una hipótesis y no como un hallazgo.

Lo que más cuesta es entender que un modelo puede ser bueno como modelo y aun así no servir para ganar frente a un mercado competitivo. Conecta con la clase de regresión del bloque B25, con la de Benter y su publicación original, y con la de mercados eficientes.

### B39-C03 — Woods

Esta clase responde a una pregunta metodológica: qué hacemos cuando de un personaje solo conocemos relatos y no datos. El nombre de Woods aparece en el temario como caso de evidencia pública limitada. La idea central es que una historia de éxito es una afirmación, no una prueba. Para evaluarla hay que preguntar quién la cuenta, con qué documentos, con qué cifras auditables y con qué intereses.

Un ejemplo breve: imagina que alguien asegura haber ganado mucho con un sistema, pero no muestra registros con fecha, ni el método, ni las pérdidas. Falta casi todo lo necesario para evaluarlo. Lo que se puede decir con honestidad es «no verificable», y eso ya es una conclusión útil.

Lo que cuesta es resistir el atractivo del relato. Las historias de éxito convencen más que las tablas. La clase entrena la costumbre de separar hecho, interpretación y rumor. Conecta con la de Woods y límites de evidencia pública, con la de estudios contradictorios y con los criterios de fuentes del bloque B36.

### B39-C05 — Bolton

La pregunta es qué estructura estadística permite estimar, para una carrera con varios caballos, la probabilidad de que cada uno gane. El nombre de Bolton se asocia, junto con el de Chapman, con un modelo de elección múltiple aplicado a carreras. La idea central es sencilla: a cada caballo se le asigna una puntuación que combina sus rasgos, y esa puntuación se convierte en probabilidad de manera que todas las probabilidades de la carrera sumen uno.

Un ejemplo breve: con cuatro caballos y puntuaciones 1,2, 0,8, 0,5 y 0, la probabilidad del primero resulta cercana al cuarenta por ciento. Se calcula exponenciando cada puntuación y dividiendo entre la suma, como se verá en los ejemplos guiados.

Lo que cuesta es comprender por qué se usa la exponencial y qué significa que las probabilidades «compitan» entre sí dentro de una carrera. Conecta con la regresión logística de B25, con la clase de Chapman y con los modelos de rango y orden.

### B39-C07 — Chapman

Esta clase responde a una pregunta de comparación: ¿qué ocurre cuando un mismo problema se modela de formas distintas y se pide a los modelos que den la cara? Chapman es el segundo nombre del par de investigadores asociado con la comparación de modelos de carreras. La idea central es que un modelo no se juzga por su elegancia, sino por cómo predice datos que no vio.

Un ejemplo breve: dos modelos pueden asignar probabilidades distintas a las mismas carreras. Si uno acierta más veces pero es mucho más seguro de sí mismo cuando se equivoca, la medida de error adecuada lo castiga más. La clase presenta medidas de calidad de pronósticos probabilísticos y enseña a interpretarlas.

Lo que cuesta es abandonar la idea de que «acertar al ganador» es la medida correcta. Un pronóstico probabilístico se mide por su calibración y por su capacidad de separar casos, no solo por el acierto. Conecta con las clases de Bolton, de Bolton y Chapman comparación de modelos, y de validación prospectiva.

### B39-C09 — Dixon

La pregunta es cómo modelar cuántos goles marca cada equipo en un partido de fútbol. El nombre de Dixon forma pareja con el de Coles. La idea central es tratar los goles de cada equipo como conteos aleatorios, descritos con la distribución de Poisson, cuya media depende de la fuerza ofensiva del equipo y de la fuerza defensiva del rival, con un ajuste por jugar en casa.

Un ejemplo breve: si se espera que un equipo marque 1,5 goles y el otro 1,1, la distribución de Poisson permite calcular la probabilidad de cada marcador, como el empate a uno, que resulta cercano al doce por ciento si los goles fueran independientes.

Lo que cuesta es aceptar que los goles no son independientes en la realidad, y que el modelo simple los trata como si lo fueran. Conecta con la distribución de Poisson de bloques anteriores, con la clase de Coles y con la de corrección de resultados bajos.

### B39-C11 — Coles

Esta clase completa a la anterior y responde a la pregunta: ¿cómo se estiman en la práctica las fuerzas de los equipos y cómo se mantienen al día? Coles es el segundo nombre del modelo de fútbol de Dixon y Coles. La idea central es que los parámetros se estiman por máxima verosimilitud, es decir, eligiendo los valores que hacen más probables los resultados observados, y que los partidos recientes pesan más que los antiguos.

Un ejemplo breve: un equipo que goleaba hace tres temporadas y hoy es mediocre no debería arrastrar el mismo peso con su pasado remoto. Un peso que decae con el tiempo expresa esa intuición.

Lo que cuesta es entender que la elección de cuánto pesa el pasado es una decisión del investigador y se debe justificar con datos reservados. Conecta con la clase de Dixon, con la de Dixon-Coles y corrección de resultados bajos, y con la de Elo, que resuelve un problema parecido con otra técnica.

### B39-C13 — Elo

La pregunta es cómo asignar a cada participante una cifra de fuerza que se actualice con cada resultado. Elo se asocia con un sistema pensado para el ajedrez que ha sido adoptado en muchos otros ámbitos. La idea central es que la diferencia de puntuación entre dos rivales fija una probabilidad esperada de victoria, y que tras el partido la puntuación se corrige en proporción a la sorpresa.

Un ejemplo breve: con 1600 frente a 1500 puntos, la probabilidad esperada del favorito es de 0,64. Si gana, sube poco, porque lo esperable ocurrió. Si pierde, baja mucho más.

Lo que cuesta es entender qué mide realmente la cifra: es una estimación relativa, que depende del grupo de rivales y no de una escala absoluta. Conecta con la clase de Elo como sistema de rating, con la de Glickman, y con la regresión logística de B25.

### B39-C15 — Glickman

La pregunta es cuánto podemos fiarnos de una puntuación de fuerza. Glickman se asocia con el sistema Glicko, que añade a cada puntuación una medida de su incertidumbre. La idea central es que una cifra de rating sin margen de error engaña: un jugador que no compite hace meses es menos conocido que uno que juega cada semana, aunque ambos tengan la misma puntuación.

Un ejemplo breve: dos jugadores con 1600 puntos no son iguales si de uno sabemos mucho y del otro poco. El sistema registra esa diferencia con una desviación de la valoración, que crece con la inactividad y se reduce al jugar.

Lo que cuesta es pasar de pensar en un número a pensar en una distribución. Conecta con Elo, con la clase de Glicko y estimación de incertidumbre, y con la idea de intervalo de los bloques de inferencia anteriores.

### B39-C17 — Ziemba

Esta clase se pregunta qué ocurre cuando se mira el mercado de apuestas con las herramientas de las finanzas. Ziemba es el nombre asociado con trabajos sobre mercados de carreras y sobre gestión de capital con riesgo. La idea central es que los precios de un mercado de apuestas pueden estudiarse como precios de activos: ¿reflejan bien la información?, ¿hay sesgos sistemáticos?

Un ejemplo breve: si las cuotas implícitas de todos los participantes de una carrera suman más que uno, esa suma excedente es el margen del organizador, y hay que descontarla antes de comparar un precio con una probabilidad.

Lo que cuesta es separar el análisis del mercado de la tentación de explotar sus supuestos errores. Esta clase no entra en cuánto apostar. Conecta con mercados eficientes, con Ziemba y finanzas de mercados, y con el bloque de finanzas del programa.

### B39-C19 — Mercados eficientes

La pregunta es si el precio de un mercado ya contiene toda la información disponible. La idea central es la hipótesis de eficiencia, que admite grados: en su versión débil, los precios incorporan la información de los precios pasados; en versiones más fuertes, incorporan información pública o incluso privada. Que se cumpla o no es una cuestión empírica y depende del mercado y de la época.

Un ejemplo breve: si un modelo público supera al mercado durante un tiempo, la eficiencia sugiere que otros lo copiarán y la ventaja se erosionará. Que la ventaja desaparezca no prueba que nunca existió.

Lo que cuesta es entender que «eficiente» no significa «perfecto», sino «difícil de superar de forma sistemática tras descontar costos». Conecta con Ziemba, con la clase de estudios contradictorios y con la de validación prospectiva.

### B39-C21 — Benter y su publicación original

Esta clase pide leer despacio una fuente primaria. La pregunta es qué dice exactamente el texto original y qué se le ha añadido después en resúmenes y comentarios. La idea central es la lectura por capas: primero lo que el autor afirma, luego los datos que presenta, luego lo que deja sin demostrar.

Un ejemplo breve: un artículo puede describir un modelo con detalle y mostrar buenos resultados sobre un periodo, pero no incluir todos los costos ni una verificación independiente. Anotar esa diferencia es el ejercicio de la clase. Los datos y afirmaciones concretos deben comprobarse en el original, que aquí figura como consulta en línea no verificada.

Lo que cuesta es leer sin dejarse llevar por la reputación del autor. Conecta con la clase de Benter, con la de Woods y límites de evidencia pública y con las fuentes del programa.

### B39-C22 — Bolton y Chapman: comparación de modelos

La pregunta es cómo comparar con justicia dos modelos de carreras. La idea central es que la comparación debe hacerse sobre los mismos datos, con la misma partición temporal y con una medida de calidad elegida de antemano. Si cada modelo se mide con un criterio distinto, la comparación no significa nada.

Un ejemplo breve: dos modelos dan probabilidades distintas a cinco carreras. Con una medida cuadrática y con una logarítmica puede cambiar cuál parece mejor, y la clase enseña a explicar por qué.

Lo que cuesta es aceptar que «mejor» depende del criterio. Conecta con Bolton, con Chapman, con la validación retrospectiva frente a prospectiva y con las medidas de calibración.

### B39-C23 — Woods y límites de evidencia pública

La pregunta es hasta dónde se puede llegar con evidencia pública incompleta. La idea central es graduar la confianza: lo documentado, lo plausible, lo conjeturable y lo desconocido. Cada afirmación recibe una etiqueta, y las conclusiones se redactan con el nivel de seguridad que esas etiquetas permiten.

Un ejemplo breve: «existe un modelo» puede estar documentado; «el modelo gana dinero» puede ser solo una afirmación sin registros; «gana más que el mercado de forma sostenida» es conjetura. Mezclar los tres niveles es el error típico.

Lo que cuesta es redactar con prudencia sin caer en el escepticismo vacío. Dudar no es negar. Conecta con la clase de Woods, con la de estudios de eficiencia y con la de investigadores contemporáneos.

### B39-C24 — Modelos de rango y orden

La pregunta es qué hacer cuando no interesa solo quién gana, sino el orden completo de llegada. La idea central es que, a partir de las probabilidades de ganar, se pueden construir las de quedar segundo, tercero y así sucesivamente, suponiendo una regla de elección secuencial. Es la lógica de los modelos de orden, de los que existen varias variantes.

Un ejemplo breve: con las probabilidades de victoria 0,405, 0,272, 0,201 y 0,122, la probabilidad de que el primero gane y el segundo quede en segundo lugar sale cerca de 0,185 bajo la regla secuencial más sencilla.

Lo que cuesta es notar que esa regla es un supuesto, no una verdad, y que puede fallar en los puestos bajos. Conecta con Bolton, con Chapman y con la validación de pronósticos.

### B39-C25 — Dixon-Coles y corrección de resultados bajos

La pregunta es por qué el modelo simple de goles falla con los marcadores más bajos. La idea central es que el empate a cero, el empate a uno y las victorias por uno a cero aparecen con frecuencias algo distintas de las que predice la distribución de Poisson independiente. El modelo añade un factor de corrección, controlado por un parámetro llamado rho, para esos cuatro marcadores.

Un ejemplo breve: con medias de 1,5 y 1,1 goles y rho igual a menos 0,1, el empate a cero sube de 0,0743 a 0,0865, mientras el uno a cero cae de 0,1114 a 0,0992. La suma total sigue siendo uno.

Lo que cuesta es entender que el parámetro se estima con datos y que su valor depende de la liga y del periodo. Conecta con Dixon, con Coles y con la validación.

### B39-C26 — Elo como sistema de rating

La pregunta es qué propiedades tiene un sistema de puntuación por actualización y qué decisiones de diseño esconde. La idea central es que la regla de actualización tiene un parámetro de velocidad, la letra K, que fija cuánto se mueve la puntuación tras cada partido. Un K alto reacciona rápido pero es nervioso; un K bajo es estable pero lento.

Un ejemplo breve: con K igual a 20, un favorito de 1600 que gana a uno de 1500 gana unos 7,2 puntos, y si pierde cede unos 12,8.

Lo que cuesta es decidir el K y tratar con jugadores nuevos, sin historial. Conecta con la clase de Elo, con la de Glicko y con la de transferencia a clasificaciones no comerciales.

### B39-C27 — Glicko y estimación de incertidumbre

La pregunta es cómo se propaga la incertidumbre de la puntuación a la predicción. La idea central es que, cuando el rival es poco conocido, su puntuación pesa menos y la probabilidad esperada se acerca a medio. Se logra con un factor reductor que depende de la desviación de la valoración.

Un ejemplo breve: con 1600 frente a 1500, la probabilidad esperada es 0,640 si no hay incertidumbre en el rival, y baja hasta 0,595 si su desviación es de 350 puntos.

Lo que cuesta es relacionar este factor con una idea probabilística y no verlo como un truco. Conecta con Glickman, con Elo y con los intervalos de bloques de inferencia.

### B39-C28 — Ziemba y finanzas de mercados

La pregunta es qué se gana y qué se pierde al tratar un mercado de apuestas como un mercado financiero. La idea central es la analogía de los activos: cada resultado posible es como un activo que paga si ocurre algo. La analogía ilumina, pero tiene límites, porque los mercados de apuestas son cerrados, de suma negativa tras el margen y con información muy particular.

Un ejemplo breve: tres cuotas de 2,50, 3,40 y 3,10 implican probabilidades que suman 1,017. Ese 1,7 por ciento sobrante es el margen incorporado al precio.

Lo que cuesta es no confundir el estudio con una receta. Conecta con Ziemba, con mercados eficientes y con el estudio de riesgo de bloques anteriores.

### B39-C29 — Investigadores de predicción deportiva contemporánea

La pregunta es qué cambió con los datos modernos, el aprendizaje automático y la investigación abierta. La idea central es que hoy hay más datos y más potencia de cálculo, pero también más posibilidades de autoengaño, porque se pueden probar miles de modelos hasta que uno parezca bueno por casualidad.

Un ejemplo breve: si se prueban cien modelos inútiles sobre los mismos datos, uno de ellos lucirá bien por pura suerte. Corregirlo exige reservar datos, registrar pruebas y publicar resultados negativos.

Lo que cuesta es distinguir un avance real de una mejora de laboratorio. Esta clase no afirma nombres concretos; indica cómo identificar fuentes serias. Conecta con validación prospectiva y con las bases de datos deportivas.

### B39-C30 — Historia de bases de datos deportivas

La pregunta es cómo se registran los resultados y por qué eso condiciona lo que se puede investigar. La idea central es que todo dato nace de decisiones de registro: qué se anota, quién lo anota y con qué criterio. Una base mal documentada puede inducir conclusiones falsas sin que nadie lo note.

Un ejemplo breve: si un registro histórico anota solo carreras de ciertas categorías, un modelo entrenado con él puede no servir para las demás. La falta de datos no es neutra.

Lo que cuesta es investigar el origen de los datos, que suele ser aburrido y decisivo. Los detalles históricos concretos deben verificarse con fuente primaria. Conecta con las clases de Benter, de Elo y de contemporáneos.

### B39-C31 — Estudios de eficiencia y resultados contradictorios

La pregunta es por qué distintos estudios sobre la eficiencia de los mercados de apuestas llegan a conclusiones diferentes. La idea central es que las diferencias suelen venir de los datos, el periodo, la definición de ganancia, la inclusión de costos y el método de prueba, más que de que unos tengan razón y otros no.

Un ejemplo breve: un estudio puede encontrar una ventaja antes de costos, y otro no encontrarla después de ellos. Ambos pueden ser correctos y contestar preguntas distintas.

Lo que cuesta es comparar estudios sin tomar partido. Conecta con mercados eficientes, con Woods y con la validación.

### B39-C32 — Validación retrospectiva frente a prospectiva

La pregunta es cómo se prueba de verdad un modelo. La idea central es la que muestra la segunda figura: ajustar y medir sobre los mismos datos infla el resultado; reservar datos mejora la prueba; registrar predicciones antes de que ocurran los resultados es lo más exigente. Entre medias hay filtraciones sutiles, como usar información que no estaba disponible en la fecha del pronóstico.

Un ejemplo breve: un modelo con muy buena medida cuadrática sobre lo ya visto y con un resultado mediocre sobre lo reservado está sobreajustado.

Lo que cuesta es mantener la disciplina de no mirar los datos reservados hasta el final. Conecta con todas las clases anteriores.

### B39-C33 — Transferencia a clasificación y pronósticos no comerciales

La pregunta es qué de todo esto sirve fuera de las apuestas. La idea central es que los sistemas de rating, los modelos de conteo y la evaluación de pronósticos se aplican a clasificaciones, a competiciones y a previsiones de demanda o de ocupación, sin ninguna relación con apostar.

Un ejemplo breve: un sistema tipo Elo puede ordenar a participantes de un torneo escolar y mostrar en cuánto confiamos en cada puesto.

Lo que cuesta es adaptar los supuestos al nuevo terreno. Conecta con Elo, Glicko y la validación, y cierra el bloque.

## Conceptos clave paso a paso

### De la puntuación a la probabilidad

Un modelo de carreras empieza con una puntuación para cada caballo. La puntuación es un número que resume lo bueno que parece el caballo según los datos. Puede ser negativa o positiva y no es todavía una probabilidad.

Para convertirla se usa la función exponencial. Esta función toma cualquier número y devuelve un número positivo. Así se evita que haya probabilidades negativas. Luego se divide cada valor entre la suma de todos los de la carrera. El resultado son números positivos que suman uno, es decir, una distribución de probabilidad. Esta conversión se llama softmax, y es la base del modelo de elección múltiple asociado con Bolton y Chapman.

Una propiedad útil es que solo importan las diferencias entre puntuaciones. Si sumas la misma cantidad a todas, las probabilidades no cambian. Por eso, a veces se fija una puntuación de referencia en cero.

### Probabilidad implícita y margen

Una cuota decimal c implica una probabilidad uno dividido entre c. Aquí c es la cuota y la probabilidad resultante está entre cero y uno. Si se suman las probabilidades implícitas de todos los resultados de un evento, el total suele superar uno. Esa diferencia es el margen que incorpora quien fija los precios.

Para comparar un precio con una probabilidad de un modelo hay que quitar el margen. Un método sencillo es dividir cada probabilidad implícita entre su suma, lo que las deja sumando uno. Es una normalización proporcional. Existen otras formas de repartir el margen, y la elección cambia un poco los resultados. Es un detalle técnico que importa cuando las diferencias son pequeñas.

### Calibración y poder de separación

Un pronóstico probabilístico puede fallar de dos maneras. Puede estar mal calibrado: cuando dice veinte por ciento, el hecho ocurre mucho más o mucho menos de una de cada cinco veces. O puede tener poco poder de separación: dice casi lo mismo para todos los casos y no distingue los fáciles de los difíciles.

La calibración se revisa agrupando pronósticos parecidos y comparando la frecuencia observada con la prevista. El poder de separación se revisa viendo si los casos que ocurrieron tenían probabilidades mayores que los que no ocurrieron. Un buen pronóstico necesita ambas cosas, y las medidas de error, como la cuadrática o la logarítmica, las mezclan en una sola cifra.

### Qué es un sistema de rating

Un sistema de rating asigna a cada participante un número y define cómo ese número se convierte en probabilidad y cómo se corrige tras un resultado. Tiene tres piezas. La primera es la regla que traduce diferencia de puntos en probabilidad. La segunda es la regla de actualización, que corrige en proporción a la sorpresa. La tercera es la elección de parámetros, como la velocidad de ajuste.

La intuición es la de un termómetro que se calibra con cada medición. Si el resultado fue el esperado, casi no se mueve. Si fue una sorpresa, se mueve más. El límite de la analogía es que un termómetro mide una cantidad real, y un rating solo mide una fuerza relativa dentro de un grupo.

### Eficiencia: tres niveles de exigencia

Decir que un mercado es eficiente puede significar cosas distintas. En el nivel más débil, no se puede predecir el precio futuro usando solo precios pasados. En el siguiente, tampoco con información pública. En el más exigente, ni siquiera con información privada.

Cada nivel se contrasta de modo diferente y con resultados que pueden diferir según mercado y época. Importa fijar qué nivel se discute antes de dar una opinión, porque muchas discusiones son malentendidos sobre el nivel.

### Qué significa «fuera de muestra»

Los datos de ajuste son los que el modelo usa para aprender sus parámetros. Los datos fuera de muestra son otros, que el modelo no vio. Un modelo con suficientes parámetros puede memorizar los datos de ajuste y verse perfecto, y fallar en cuanto aparece algo nuevo. Esa falla se llama sobreajuste.

En series de tiempo, como las de carreras o partidos, la partición debe respetar el orden temporal: se ajusta con el pasado y se evalúa con el futuro. Mezclar al azar partidos de distintas fechas permite que el modelo «vea» información del futuro. Es una filtración, y produce resultados optimistas.

### Evidencia y relato

Una cifra solo vale lo que valga su procedencia. Para evaluar una afirmación de rentabilidad hay que preguntar por registros con fecha, por el método fijado de antemano, por el tamaño de la muestra, por los costos incluidos y por una verificación independiente. Si faltan varias de esas piezas, la afirmación es un relato y se trata como tal.

Esto no equivale a decir que el relato sea falso. Equivale a decir que no es evidencia suficiente. La diferencia es la que permite mantener una mente abierta sin ser ingenuo.

## Ejemplos guiados

Las cifras de estos ejemplos se han comprobado con código antes de escribirlas. Las situaciones son inventadas con fines didácticos y no describen la rentabilidad de nadie. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: la probabilidad esperada y la actualización de Elo

Dos jugadores tienen 1600 y 1500 puntos. La probabilidad esperada del primero es uno dividido entre uno más diez elevado a la diferencia de puntuaciones cambiada de signo y dividida entre 400. La diferencia es cien, así que el exponente es menos cien entre 400, o sea menos 0,25. Diez elevado a 0,25 es cerca de 1,778, el denominador es 2,778 y la probabilidad es 0,640. La del segundo es 0,360, y suman uno.

Ahora fijemos K igual a 20. Si gana el favorito, el resultado real es uno. La sorpresa es uno menos 0,640, es decir 0,360, y la corrección es 20 por 0,360, o sea 7,2 puntos. El favorito pasa a 1607,2 y el otro baja a 1492,8. Si en cambio pierde el favorito, el resultado real es cero, la sorpresa es menos 0,640 y la corrección es menos 12,8: pasa a 1587,2, y su rival sube a 1512,8. Un empate valdría medio punto y movería al favorito a 1597,2.

Observa la simetría: lo que uno gana, el otro lo pierde. Y observa que perder siendo favorito cuesta más puntos que ganar. Con 400 puntos de diferencia, el favorito tendría una probabilidad esperada de 0,909, y ganar casi no lo movería.

```python
def E(a, b): return 1 / (1 + 10 ** ((b - a) / 400))
e = E(1600, 1500); K = 20
print(round(e, 3), round(1600 + K * (1 - e), 1), round(1600 + K * (0 - e), 1))
```

### Ejemplo 2: de puntuaciones a probabilidades de carrera y a orden de llegada

Una carrera ficticia tiene cuatro caballos con puntuaciones 1,2, 0,8, 0,5 y 0. Exponenciamos: 3,320, 2,226, 1,649 y 1,000. La suma es 8,194. Las probabilidades de ganar son 0,405, 0,272, 0,201 y 0,122, que suman uno.

Para el orden de llegada usamos la regla secuencial más sencilla: una vez que alguien gana, los demás compiten entre sí con probabilidades reescaladas. La probabilidad de que el primer caballo gane y el segundo quede segundo es 0,405 por 0,272 dividido entre uno menos 0,405, es decir 0,185. En cambio, que el segundo gane y el primero quede segundo da 0,151. La diferencia viene de que ser favorito pesa en ambos pasos.

Sumando todos los casos, la probabilidad de que el segundo caballo termine entre los dos primeros es 0,563. Esa regla es un supuesto del modelo, no una ley de las carreras. Si en datos reales los puestos bajos se comportan distinto, el modelo se corrige o se cambia.

```python
import math
s = [1.2, 0.8, 0.5, 0.0]
ex = [math.exp(x) for x in s]; p = [x / sum(ex) for x in ex]
print([round(x, 3) for x in p], round(p[0] * p[1] / (1 - p[0]), 3))
```

### Ejemplo 3: la corrección de resultados bajos

Supón que esperamos 1,5 goles del equipo local y 1,1 del visitante, y que rho vale menos 0,1. Con Poisson independiente, la probabilidad del empate a cero es 0,0743, la del uno a cero es 0,1114, la del cero a uno es 0,0817 y la del uno a uno es 0,1226.

El factor de corrección para el cero a cero es uno menos el producto de las dos medias por rho, que es 1,165. Para el cero a uno es uno más la media local por rho, que es 0,85. Para el uno a cero es uno más la media visitante por rho, que es 0,89. Para el uno a uno es uno menos rho, que es 1,10. Cualquier otro marcador no cambia.

Al multiplicar, el cero a cero pasa a 0,0865, el cero a uno a 0,0695, el uno a cero a 0,0992 y el uno a uno a 0,1348. La suma total sigue siendo uno, porque las correcciones se compensan. El efecto sobre los resultados agregados es modesto: la probabilidad de empate pasa de 0,258 a 0,282, la de victoria local de 0,464 a 0,452 y la de visitante de 0,278 a 0,266.

Moraleja: una corrección pequeña en cuatro casillas cambia el empate más de lo que parece, porque los marcadores bajos concentran mucha probabilidad.

### Ejemplo 4: probabilidades implícitas y margen

Un evento con tres resultados tiene cuotas decimales 2,50, 3,40 y 3,10. Las probabilidades implícitas son 0,4000, 0,2941 y 0,3226. Suman 1,0167. El exceso, 0,0167, es el margen que incorpora el precio.

Para comparar con un modelo normalizamos: dividimos cada una entre 1,0167. Queda 0,3934, 0,2893 y 0,3173, que suman uno. Si un modelo dice 0,42 para el primer resultado, la discrepancia con el mercado es de unos 2,7 puntos porcentuales. Esa diferencia, por sí sola, no es una conclusión: puede ser información o puede ser ruido, y solo la validación prospectiva puede ayudar a decidir cuál.

```python
odds = [2.50, 3.40, 3.10]; ip = [1 / o for o in odds]; S = sum(ip)
print(round(S, 4), [round(x / S, 4) for x in ip])
```

### Ejemplo 5: el efecto de la incertidumbre en Glicko

En el sistema Glicko, la probabilidad esperada usa un factor g que depende de la desviación de la valoración del rival. Con q igual al logaritmo natural de diez dividido entre 400, el factor es uno entre la raíz de uno más tres por q al cuadrado por la desviación al cuadrado, dividido entre pi al cuadrado.

Para 1600 contra 1500 con el rival conocido (desviación 50), g vale 0,988 y la probabilidad esperada es 0,638. Con desviación 200, g baja a 0,844 y la probabilidad a 0,619. Con desviación 350, g es 0,669 y la probabilidad cae a 0,595. A mayor incertidumbre sobre el rival, el pronóstico se acerca a medio.

Esto formaliza una intuición: si no sabemos bien cómo es el rival, no deberíamos estar tan seguros del favorito.

### Ejemplo 6: retrospectiva y prospectiva con medidas de error

Cinco eventos ficticios terminan con resultados 1, 0, 1, 0 y 1. El modelo A asigna probabilidades 0,70, 0,60, 0,80, 0,55 y 0,65. El modelo B asigna 0,90 a todos. La medida cuadrática, que promedia el cuadrado del error, da 0,183 para A y 0,330 para B. La medida logarítmica, que castiga más las seguridades equivocadas, da 0,545 para A y 0,984 para B. Una referencia ingenua que dice 0,5 siempre obtiene 0,250 y 0,693.

Entonces A supera a la referencia y B queda peor que ella, porque era muy seguro y se equivocó en dos de cinco. Con solo cinco eventos, estas cifras son ilustrativas y no concluyentes. Con muestras tan pequeñas la suerte domina. Una validación seria necesita muchos más casos y una referencia fijada de antemano.

```python
import math
out = [1, 0, 1, 0, 1]; A = [.7, .6, .8, .55, .65]
print(round(sum((p - o) ** 2 for p, o in zip(A, out)) / 5, 3))
print(round(-sum(math.log(p if o else 1 - p) for p, o in zip(A, out)) / 5, 3))
```

### Ejemplo 7: un caso de análisis de evidencia

Un texto afirma que cierto equipo de investigadores obtuvo grandes beneficios con un modelo. Aplicamos el método en cinco pasos, sin decidir aún si es cierto. Primero, separar lo que se afirma: existencia de un modelo, resultados y su causa. Segundo, preguntar por la fuente: ¿es el propio equipo, un tercero o un rumor? Tercero, buscar registros con fecha y método fijado de antemano. Cuarto, revisar si se incluyeron costos y pérdidas. Quinto, ver si alguien independiente replicó algo.

Si solo se cumple el primer paso, la conclusión honesta es que el modelo puede existir y que sus resultados son «no verificables con la información disponible». Ese juicio no acusa a nadie. Delimita lo que sabemos.

## Errores frecuentes y malentendidos

El primer error es creer que un buen modelo estadístico equivale a un buen negocio. Un modelo puede estimar probabilidades razonables y aun así no superar los precios de un mercado, porque el mercado ya las incorpora y además cobra un margen. Predecir y ganar son problemas distintos.

El segundo error es evaluar con los mismos datos que se usaron para ajustar. Es el fallo más común y el más tentador, porque da resultados espléndidos. Un modelo que se ve perfecto sobre el pasado puede ser inútil sobre el futuro.

El tercero es mezclar el orden temporal. Si un partido de marzo ayuda a predecir uno de enero, hay una filtración. Los datos deben dividirse respetando la fecha y usando solo información disponible en el momento del pronóstico.

El cuarto es creer que acertar más veces significa pronosticar mejor. Un pronóstico probabilístico se juzga por calibración y por poder de separación. Un modelo que siempre elige al favorito acierta a menudo, pero puede estar muy mal calibrado.

El quinto es olvidar el margen. Comparar una cuota directamente con una probabilidad sin quitar el margen distorsiona la comparación. Y el sexto, relacionado, es olvidar los costos de transacción y de acceso al mercado cuando se habla de ventajas.

El séptimo es tomar un rating como una medida absoluta. Una puntuación Elo de 1600 solo tiene sentido dentro de un grupo y de un sistema. No se pueden comparar puntuaciones de sistemas distintos como si fueran la misma escala.

El octavo es ignorar la incertidumbre. Dos jugadores con la misma puntuación pueden diferir mucho en cuánto sabemos de ellos. Presentar un número sin su margen de error comunica más seguridad de la que existe.

El noveno es la falacia del superviviente. Conocemos las historias de quienes tuvieron éxito y no las de quienes lo intentaron y fracasaron. Si solo vemos a los ganadores, el método parece más eficaz de lo que es.

El décimo es probar muchos modelos y quedarse con el mejor sin registrar cuántos se probaron. El mejor de muchos suele ser bueno por azar. La corrección es reservar datos intactos para una prueba final y anotar todo lo que se intentó.

El undécimo es repetir cifras sin su fuente. En este terreno circulan números de ganancias, tasas y fechas que se copian de un texto a otro. Si no puedes señalar la fuente primaria y su vigencia, trátalo como dato no verificado.

Y el duodécimo es pensar que dudar de un relato equivale a acusar a su protagonista. No lo es. La duda metódica solo reconoce que falta evidencia, y eso es compatible con el respeto.

## Glosario bilingüe

- **Pronóstico probabilístico / probabilistic forecast**: predicción expresada como probabilidad y no como un simple sí o no.
- **Modelo de elección múltiple / multinomial logit**: modelo que reparte la probabilidad entre varias opciones a partir de sus puntuaciones.
- **Softmax / softmax**: transformación que convierte puntuaciones en probabilidades positivas que suman uno.
- **Cuota decimal / decimal odds**: lo que se recibe por unidad apostada si se acierta, incluida la unidad inicial.
- **Probabilidad implícita / implied probability**: uno dividido entre la cuota.
- **Margen / overround o vig**: exceso sobre uno de la suma de probabilidades implícitas.
- **Rating / rating**: puntuación relativa de fuerza asignada a un participante.
- **Elo / Elo rating**: sistema de rating que actualiza según la sorpresa del resultado.
- **Factor K / K-factor**: parámetro que fija la velocidad de actualización de un rating.
- **Glicko / Glicko**: sistema de rating que añade una medida de incertidumbre.
- **Desviación de la valoración / rating deviation**: medida de cuánto se desconoce la fuerza real de un participante.
- **Distribución de Poisson / Poisson distribution**: modelo de conteos de sucesos raros e independientes, usado para goles.
- **Verosimilitud / likelihood**: probabilidad de los datos observados según unos parámetros.
- **Mercado eficiente / efficient market**: mercado cuyos precios reflejan la información disponible.
- **Calibración / calibration**: coincidencia entre probabilidades anunciadas y frecuencias observadas.
- **Poder de separación / discrimination**: capacidad de distinguir los casos que ocurren de los que no.
- **Medida cuadrática / Brier score**: promedio del cuadrado de los errores de un pronóstico.
- **Pérdida logarítmica / log loss**: medida que castiga con fuerza las seguridades equivocadas.
- **Sobreajuste / overfitting**: ajuste excesivo a los datos disponibles que no se sostiene con datos nuevos.
- **Filtración / leakage**: uso accidental de información que no estaba disponible en el momento del pronóstico.
- **Retrospectivo / retrospective (backtest)**: prueba sobre datos pasados ya existentes.
- **Prospectivo / prospective**: prueba con predicciones registradas antes de conocer el resultado.
- **Fuera de muestra / out of sample**: datos que el modelo no usó para ajustarse.
- **Sesgo del superviviente / survivorship bias**: error de mirar solo los casos que lograron quedar visibles.

## Al terminar podrás

Podrás explicar con tus palabras cómo se pasa de las puntuaciones de unos participantes a probabilidades que suman uno, y por qué eso exige una función como la exponencial. Podrás calcular la probabilidad esperada y la actualización de un rating tipo Elo, y explicar qué cambia con el factor K.

Sabrás leer una cuota como una probabilidad implícita, descontar el margen y comparar el resultado con la estimación de un modelo, sin confundir esa comparación con una recomendación.

Podrás describir el modelo de goles de Dixon y Coles, explicar por qué se corrigen los marcadores bajos y calcular el efecto de la corrección en un caso concreto. También podrás explicar qué añade la medida de incertidumbre de Glicko frente a un rating simple.

Podrás distinguir las tres formas de evaluar un modelo: sobre los mismos datos, sobre datos reservados y de forma prospectiva, y señalar qué errores permite cada una. Podrás calcular dos medidas de error de un pronóstico y explicar por qué una referencia ingenua es el punto de partida obligado.

Podrás aplicar un protocolo de lectura crítica a un relato de éxito: separar hecho, interpretación y rumor, pedir fuentes primarias y graduar la confianza. Y sabrás transferir esas herramientas a clasificaciones y pronósticos no comerciales.

## El hilo entre las clases

El hilo del bloque es una escalera de exigencia. Los primeros peldaños construyen modelos: de carreras con Benter, Bolton y Chapman, de goles con Dixon y Coles, y de rating con Elo y Glickman. Cada modelo responde a la pregunta de cómo se pasa de datos a probabilidades.

El peldaño siguiente cambia de pregunta. Ya no es cómo se construye un modelo, sino qué dice el mercado. Ziemba y los mercados eficientes enseñan que los precios son también pronósticos, y que un modelo debe compararse con ellos y no solo con la realidad.

El tercer peldaño es el de la evidencia. Woods y los estudios contradictorios muestran que no todo lo que se cuenta puede comprobarse, y que dos estudios serios pueden discrepar por razones de método. La historia de las bases de datos recuerda que los datos mismos son una construcción.

El último peldaño es la validación. La clase sobre retrospectiva y prospectiva reúne todo: es el criterio que decide cuándo creer un modelo. Y la transferencia final demuestra que las herramientas no dependen del terreno de las apuestas.

Dentro de ese hilo hay parejas de clases que se responden. Benter y Bolton comparten la idea de convertir puntuaciones en probabilidades. Dixon y Coles comparten el modelo de goles. Elo y Glickman comparten la lógica del rating, con la incertidumbre como diferencia. Las clases de la segunda fase vuelven sobre cada pareja para compararla, ponerla a prueba o trasladarla.

Si tuvieras que resumir el bloque en una frase sería esta: un pronóstico vale lo que valga la prueba que lo respalda. Todo lo demás son maneras de construir pronósticos o de examinarlos.

## Debates abiertos y límites

El primer debate es el de la eficiencia. ¿Son los mercados de apuestas eficientes? La respuesta depende del mercado, del periodo y de qué nivel de eficiencia se discuta. Hay estudios que encuentran sesgos y otros que no los encuentran tras descontar costos, y no existe una respuesta única válida en todo lugar y época. Cualquier cifra concreta debe verificarse con su fuente y su vigencia.

El segundo debate es el de la evidencia privada. Muchos resultados de sistemas comerciales no se publican, por razones comprensibles. Eso limita lo que se puede comprobar. La consecuencia es que los relatos sobre éxitos privados deben tratarse con prudencia, y que lo que se enseña aquí es el método y no las anécdotas.

El tercer debate es cuánto aporta el aprendizaje automático moderno. Los modelos flexibles encuentran patrones que los modelos clásicos no ven, pero también se sobreajustan con más facilidad. Si aportan o no depende de cada problema, y la respuesta rigurosa viene de la validación prospectiva.

El cuarto es el de la comparación entre sistemas de rating. Elo es simple y robusto; Glicko añade incertidumbre; hay otras variantes. Ninguno es el mejor en todos los casos. Depende de cuántos datos hay, de cuán a menudo se juega y de qué se quiere predecir.

Los límites del bloque deben quedar claros. Primero, ningún modelo de este bloque predice resultados genuinamente aleatorios, y la inteligencia artificial o la computación cuántica tampoco cambian eso. Segundo, un modelo describe patrones del pasado y puede dejar de funcionar si el entorno cambia. Tercero, la vigencia de cualquier regla, norma o mercado depende de jurisdicción y fecha. Cuarto, nada aquí es asesoría de apuestas, financiera, tributaria ni jurídica.

Por último, hay una cuestión ética. Estudiar mercados de apuestas es legítimo y útil como ejercicio de método, pero conviene recordar que el juego puede causar daño a quien lo practica. El programa no promueve apostar y no ofrece instrucciones para ello. Si tú o alguien cercano siente que el juego se le va de las manos, buscar ayuda profesional es siempre una opción válida.

## Cómo estudiar el bloque

Conviene estudiar en tres vueltas. En la primera lee cada clase para entender la idea y su ejemplo, sin preocuparte por los detalles. En la segunda, repite los cálculos con lápiz y papel y luego con código. En la tercera, escribe con tus propias palabras la pregunta de cada clase y la objeción más seria que se le puede hacer.

Mantén un cuaderno de afirmaciones. Cada vez que leas algo del tipo «este modelo acierta tanto» o «este método ganó tanto», anota la afirmación, la fuente, la fecha y qué tipo de validación respalda la cifra. Con el tiempo, el cuaderno te mostrará cuántas afirmaciones carecen de respaldo, y eso es un aprendizaje valioso.

Practica el diseño de pruebas. Antes de mirar resultados, escribe qué medida de error usarás, con qué datos reservados, con qué referencia ingenua y qué resultado te haría cambiar de opinión. Esa promesa por escrito, hecha antes, es la mejor protección contra el autoengaño.

Alterna técnica y crítica. Después de una clase de modelo, estudia una de evidencia. Por ejemplo, tras Elo, lee la de validación. Así evitas dos riesgos: quedarte con la técnica sin criterio o con el criterio sin técnica.

Usa casos propios, no comerciales. Un torneo de ajedrez escolar, una liga amateur o las clasificaciones de un videojuego sirven para probar un sistema de rating con datos que tú mismo registras y sin ningún riesgo. Registrar tus predicciones antes de los partidos es un ejercicio de validación prospectiva real.

Y cuida los tiempos. Este bloque no es una carrera. Si una clase te cuesta, no avances hasta poder explicar su idea a alguien que no sabe del tema. Si no puedes, la explicación aún no está hecha.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado si cumples estas condiciones. Sabes explicar, sin mirar apuntes, cómo se pasa de puntuaciones a probabilidades en un modelo de carrera y por qué suman uno. Sabes calcular a mano la probabilidad esperada y la actualización de un rating Elo, y explicar el papel del factor K.

Sabes leer una cuota, descontar el margen y comparar con un modelo, dejando claro que la comparación no es una recomendación. Sabes describir la corrección de resultados bajos del modelo de goles y calcular su efecto en un caso. Sabes explicar qué añade la incertidumbre de Glicko.

Sabes distinguir validación sobre los mismos datos, sobre datos reservados y prospectiva, y señalar qué filtraciones son posibles en cada una. Sabes calcular dos medidas de error y compararlas con una referencia ingenua.

Sabes aplicar el protocolo de lectura crítica a una historia de éxito y redactar una conclusión graduada, sin acusar ni creer a ciegas. Has contestado la autoevaluación de [AUTOEVALUACION.md](AUTOEVALUACION.md) con al menos ocho de diez respuestas razonadas.

Recuerda que, mientras las clases del bloque sean fichas por desarrollar y no tengan revisión humana independiente, este cierre es personal y orientativo. No equivale a una certificación ni a una declaración de que el bloque esté completo.

## Referencias

- Benter, W., informe sobre sistemas informáticos de análisis y apuestas en carreras de caballos, incluido en el temario como fuente R02 de [FUENTES](../../docs/FUENTES.md). Trabajo publicado; no debe usarse para verificar ganancias. Consulta en línea no verificada de la edición concreta.
- Dixon, M. J. y Coles, S. G., artículo de 1997 sobre modelización de resultados de fútbol, fuente R06 de [FUENTES](../../docs/FUENTES.md). Pendiente de lectura integral; consulta en línea no verificada.
- Elo, A., *The Rating of Chessplayers, Past and Present*, libro clásico sobre el sistema de puntuación que lleva su nombre. Consulta en línea no verificada de la edición.
- Glickman, M., artículos sobre el sistema Glicko y la estimación de la incertidumbre de las puntuaciones. Consulta en línea no verificada de los títulos y años exactos.
- Bolton, R. y Chapman, R., artículo sobre un modelo de elección múltiple aplicado a carreras de caballos. Consulta en línea no verificada de los datos de publicación.
- Brier, G. W., artículo clásico sobre la verificación de pronósticos expresados como probabilidades. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B38 Matemáticos de casinos](../B38/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B40 Métodos históricos y fracasos →](../B40/README.md)**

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
