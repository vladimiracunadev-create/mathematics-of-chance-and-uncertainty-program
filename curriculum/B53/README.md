<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 53 — Modelos hípicos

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

**[← B52 Datos hípicos](../B52/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B54 Mercados hípicos →](../B54/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 53 — Modelos hípicos](../../assets/diagramas/bloques/B53.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Una carrera de caballos termina con un orden de llegada. Primero, segundo, tercero, y así hasta el último. Este bloque estudia cómo se puede construir un modelo matemático que asigne probabilidades a esos órdenes. No lo hace para decirte qué jugar. Lo hace para que aprendas una familia de herramientas muy rica: elegir entre varias opciones, ordenar, medir si una probabilidad es honesta y reconocer cuánto no sabemos.

El corazón del bloque son dos preguntas. La primera es cómo se pasa de «este caballo parece más fuerte que aquel» a un número entre cero y uno. La segunda es cómo se comprueba, con datos y con paciencia, que ese número significa algo. La primera pregunta pertenece al mundo de los modelos de elección y de ranking. La segunda pertenece al mundo de la evaluación de pronósticos. Entre las dos se construye todo el bloque.

Los modelos hípicos tienen una particularidad que los hace muy buenos para aprender. Una carrera no tiene dos resultados posibles, como una moneda, sino muchos. Si corren ocho caballos, hay cuarenta mil trescientos veinte órdenes de llegada distintos. Esa cifra es ocho factorial, es decir, ocho por siete por seis y así hasta uno. Es un número grande, pero finito, y se puede comprobar con una línea de código. La cantidad de órdenes crece tan deprisa que pronto es imposible enumerarlos todos. Por eso se necesitan modelos con pocas piezas capaces de generar todos los órdenes a la vez.

Verás tres grandes ideas. La primera es el **logit multinomial**: una fórmula para repartir una probabilidad total entre varias opciones a partir de una puntuación para cada una. La segunda es el **modelo de Plackett-Luce**: una forma de extender esa fórmula desde «quién gana» hasta «cómo queda el orden completo». La tercera es el **modelo de Bradley-Terry**, el caso más sencillo, que compara solo de dos en dos. Todas comparten el mismo esqueleto, y entender uno ayuda a entender los demás.

Después vienen las ideas de evaluación. Una probabilidad puede ser buena o mala, y hay maneras precisas de medirlo. Hablaremos de la **calibración**, que pregunta si lo que el modelo llama «treinta por ciento» ocurre más o menos tres de cada diez veces. Hablaremos de las **reglas de puntuación**, que dan una nota a un pronóstico. Y hablaremos de las **comparaciones con un baseline**, es decir, con un modelo muy simple que sirve de vara de medir. Un modelo complicado que no supera a uno trivial no ha aprendido nada útil.

Por último, el bloque trata de la honestidad con la incertidumbre. Los datos hípicos son escasos por caballo, cambian con las temporadas, tienen carreras donde el caballo no termina y están marcados por decisiones humanas. Un modelo serio lo reconoce, reporta intervalos y evita sobrevender sus resultados. Aprenderás a validar sin hacer trampas con el tiempo, a detectar la deriva entre hipódromos y a leer con ojo crítico los resultados que otros publican.

Una advertencia de fondo. Este bloque es de matemáticas y de método científico. No contiene recomendaciones de apuesta, no promete ganancias y no enseña a sacar provecho de ningún operador. Los datos que verás son ficticios o sintéticos. Cuando se mencione la práctica real de la industria, se hará como caso de estudio para analizar sus preguntas, no como receta. Y cuando una cifra concreta del mundo real no sea universalmente conocida y segura, se dirá que debe verificarse con fuente primaria y vigencia.

Otra advertencia, sobre el estado del trabajo. El temario de las veintiséis clases está revisado, pero todas ellas son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento es la guía de estudio del bloque; explica lo que se estudiará, pero no equivale a las clases ni ha pasado por una revisión humana independiente.

## Por qué está en ese lugar de la ruta

El bloque tiene cuatro prerrequisitos, y cada uno aporta una pieza distinta.

De [B24](../B24/README.md), «Inferencia bayesiana», llega la manera de pensar que combina lo que se sabía antes con lo que muestran los datos. Los modelos hípicos tienen pocos datos por caballo, y la idea de «encoger» una estimación hacia un promedio razonable es de origen bayesiano. También llega la forma correcta de hablar de incertidumbre: no como un número único, sino como un abanico de valores plausibles.

De [B25](../B25/README.md), «Regresión y causalidad», llega la idea de explicar un resultado mediante variables: la distancia, la edad, la superficie. Los modelos de este bloque son regresiones disfrazadas, en las que el resultado no es un número sino una elección o un orden. También llega la cautela causal. Que una variable se asocie con ganar no significa que ganar se deba a ella, y confundir ambas cosas es uno de los errores más antiguos del análisis de datos.

De [B51](../B51/README.md), «Hípica: estructura», llega el vocabulario del dominio: qué es un hipódromo, qué es una carrera, qué significan la distancia, la superficie, el hándicap y los reglamentos. Sin ese vocabulario, las variables del modelo serían letras sin significado. Y de [B52](../B52/README.md), «Datos hípicos», llega todo lo relativo a los datos: identificadores, historial, valores ausentes, datos censurados, calidad, deriva y sesgo de selección. Un modelo es tan bueno como los datos que lo alimentan, y ese bloque enseña a mirarlos con sospecha sana.

El orden tiene lógica. Primero se aprende a pensar con probabilidades y con incertidumbre. Después se aprende a explicar resultados con variables. Luego se conoce el dominio. Luego se conocen sus datos. Solo entonces tiene sentido construir un modelo, porque ya se sabe de qué está hecho y cómo puede fallar.

Piensa en un taller. Antes de construir un reloj hay que saber qué es una rueda dentada, cómo se talla el metal y qué errores de medida son tolerables. Los cuatro bloques anteriores son esa preparación. Este bloque es el primero donde se ensambla algo, y por eso también es el primero donde aparecen las preguntas incómodas: ¿funciona de verdad?, ¿cómo lo sé?, ¿y si estoy engañándome?

Hay también una razón de cierre. La justificación del bloque dice que sirve para estudiar ranking, incertidumbre y calibración sin generar apuestas recomendadas. Esa frase marca el límite. Todo lo que se aprende aquí es conocimiento general sobre modelos de ranking y evaluación de probabilidades, y se aplica igual a otros ámbitos: clasificaciones deportivas, preferencias de consumidores, pruebas de selección o motores de búsqueda.

## Antes de empezar

Conviene traer tres cosas. La primera es soltura con las probabilidades condicionadas, es decir, con frases como «la probabilidad de que ocurra A sabiendo que ya ocurrió B». Plackett-Luce es, en el fondo, una cadena de probabilidades condicionadas. La segunda es una idea básica de regresión: un resultado que depende de variables mediante coeficientes. La tercera es la costumbre de preguntarse de dónde salen los datos.

También necesitas saber qué es una función exponencial. Aquí aparece como una manera de convertir cualquier número, positivo o negativo, en un número positivo. Se escribe $e^{x}$, donde $e$ es una constante de valor aproximado 2,718 y $x$ es el exponente. Tiene dos propiedades que usaremos sin parar. Siempre da un resultado mayor que cero. Y convierte sumas en productos: $e^{a+b}=e^{a}\cdot e^{b}$.

Una nota sobre el código. Los fragmentos de ejemplo están en Python y son cortos. No hace falta programar de antemano. Basta con ejecutarlos y comparar con lo que se hizo a mano. Todos los números de los ejemplos guiados se han comprobado ejecutando código antes de escribirlos.

Otra nota, sobre el lenguaje. En español la coma separa la parte entera de la decimal, y así se escribe en el texto. En el código se usa el punto. Verás muchas veces la palabra «caballo» y la palabra «participante». Son sinónimos en este contexto, pero en el bloque de datos B52 se vio que un mismo caballo puede aparecer en muchas carreras, y cada aparición en una carrera concreta es un «participante». Esa distinción importa porque el modelo trabaja con participantes, no con caballos en abstracto.

Por último, un hábito mental. Cuando te encuentres un modelo, pregúntate siempre tres cosas. Primero, qué predice exactamente. Segundo, con qué datos se ajustó y con cuáles se evaluó. Tercero, contra qué se comparó. Si alguna de las tres respuestas falta, el resultado no es fiable, por brillante que parezca.

## Mapa del bloque

El bloque tiene veintiséis clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases: logit multinomial, Plackett-Luce, ranking, calibración, variables latentes, incertidumbre, Benter como caso, comparación con baseline, validación temporal y limitaciones. La segunda, llamada profundización y transferencia, reúne dieciséis clases que amplían: probabilidad de orden, Bradley-Terry, empates, logit condicional, efectos jerárquicos, pista y distancia, tiempos y supervivencia, abandonos, interacciones, validación por temporada, evaluación multiclase, subgrupos, baselines no informativos, estimación de incertidumbre, deriva y sesgo de publicación.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  LM[Logit multinomial] --> PL[Plackett-Luce]
  LM --> LC[Logit condicional]
  PL --> RK[Ranking]
  PL --> BT[Bradley-Terry]
  PL --> EM[Empates]
  LC --> VL[Variables latentes]
  VL --> JE[Efectos jerarquicos]
  JE --> PD[Pista y distancia]
  JE --> IN[Interacciones caballo-jockey]
  RK --> PO[Probabilidad de orden]
  PL --> CA[Calibracion]
  CA --> CS[Calibracion por subgrupos]
  CA --> EV[Evaluacion multiclase]
  EV --> BL[Baselines]
  BL --> CB[Comparacion con baseline]
  CB --> VT[Validacion temporal]
  VT --> VS[Validacion por temporada]
  VT --> DE[Deriva entre hipodromos]
  VL --> TS[Tiempo y supervivencia]
  TS --> CE[Abandonos censurados]
  CA --> UN[Incertidumbre]
  UN --> UE[Estimacion de incertidumbre]
  CB --> BE[Benter como caso]
  BE --> LI[Limitaciones]
  LI --> SP[Sesgo de publicacion]
```

La primera figura ilustra la idea más importante del bloque: un orden de llegada se construye puesto a puesto. Cuatro caballos ficticios, A, B, C y D, tienen «fuerzas» de cuatro, tres, dos y uno. En el primer paso compiten los cuatro y la probabilidad de cada uno es su fuerza dividida entre la suma, diez. En el segundo paso, si A ya fue colocado, compiten los tres restantes con una suma de seis. En el tercero compiten dos. El último puesto ya no tiene elección. El producto de las tres probabilidades da la probabilidad del orden completo.

![Tres barras apiladas que muestran cómo se construye el orden A, B, C, D por extracciones sucesivas en un modelo Plackett-Luce](../../assets/diagrams/B53/01-plackett-luce-por-pasos.svg)

Mira cómo cambia el reparto de una barra a la siguiente. A tenía cuarenta por ciento en el primer paso y desaparece en el segundo porque ya está colocado. Los demás se reparten el cien por cien con proporciones nuevas, pero las proporciones entre ellos se conservan: B sigue valiendo una vez y media lo que vale C. Esa propiedad, que la fuerza relativa no cambia aunque cambie quién compite, es la que hace tan manejable al modelo. También es una limitación, como veremos en los debates abiertos.

La segunda figura trata de la otra mitad del bloque, la evaluación. Es un diagrama de calibración. En el eje horizontal está la probabilidad que dio el modelo; en el vertical, la frecuencia con que realmente ocurrió. Si el modelo fuera perfecto, los puntos caerían sobre la diagonal. Los puntos son datos ficticios, y las barras rojas muestran el margen de error aproximado. Casi todas las barras cruzan la diagonal, lo que indica que con tan pocos casos no se puede concluir mucho.

![Diagrama de calibración con cuatro grupos de predicciones, la diagonal de calibración perfecta y barras de error](../../assets/diagrams/B53/02-calibracion-con-incertidumbre.svg)

La lección de la figura es incómoda y valiosa. Mucha gente mira un gráfico de calibración, ve que un punto está lejos de la diagonal y declara que el modelo está mal. Pero si la barra de error es larga, esa distancia puede ser puro azar. Antes de concluir nada, hay que mirar cuántos casos hay en cada grupo. Esta idea reaparece en las clases de incertidumbre, de calibración por subgrupos y de comparación científica.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B53-C01 — Logit multinomial](B53-C01.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C02 — Plackett-Luce](B53-C02.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C03 — Ranking](B53-C03.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C04 — Calibración](B53-C04.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C05 — Variables latentes](B53-C05.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C06 — Incertidumbre](B53-C06.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C07 — Benter como caso](B53-C07.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C08 — Comparación con baseline](B53-C08.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C09 — Validación temporal](B53-C09.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C10 — Limitaciones](B53-C10.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C11 — Probabilidad de orden y ranking](B53-C11.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C12 — Modelo Bradley-Terry](B53-C12.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C13 — Modelos Plackett-Luce con empates](B53-C13.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C14 — Logit condicional](B53-C14.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C15 — Modelos multinomiales y efectos jerárquicos](B53-C15.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C16 — Efectos de pista y distancia](B53-C16.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C17 — Modelos de tiempo y supervivencia](B53-C17.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C18 — Datos censurados por abandono](B53-C18.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C19 — Interacciones caballo-jockey](B53-C19.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C20 — Validación por temporada](B53-C20.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C21 — Evaluación de probabilidades multiclase](B53-C21.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C22 — Calibración por subgrupos](B53-C22.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C23 — Baselines no informativos](B53-C23.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C24 — Estimación de incertidumbre](B53-C24.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C25 — Deriva entre hipódromos](B53-C25.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
| [B53-C26 — Sesgo de publicación y comparación científica](B53-C26.md) | 📝 ficha (por desarrollar) | B24, B25, B51, B52 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Las veintiséis clases del bloque son fichas por desarrollar: el temario está revisado, pero la redacción de cada clase está pendiente. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

### B53-C01 — Logit multinomial

La pregunta de esta clase es cómo repartir una probabilidad total entre varias opciones cuando cada una tiene una puntuación. La idea central es la función softmax. Se toma la puntuación de cada opción, se eleva la constante $e$ a ese valor y se divide entre la suma de todos esos resultados. El reparto sale siempre positivo y suma uno, que es lo que se exige a una probabilidad.

Un ejemplo breve: cinco caballos ficticios con puntuaciones 1,2, 0,8, 0,5, 0 y menos 0,5. La suma de las exponenciales es 8,8009 y el primer caballo recibe 37,7 por ciento. Lo que más cuesta es entender que solo importan las diferencias entre puntuaciones, no sus valores absolutos. Sumar tres a todas deja el reparto intacto. La clase conecta con Plackett-Luce, que extiende el reparto a órdenes completos, y con Logit condicional, que explica de dónde salen las puntuaciones.

### B53-C02 — Plackett-Luce

Esta clase responde a una pregunta natural: si el logit multinomial dice quién gana, ¿cómo se asigna probabilidad a todo el orden de llegada? La idea es elegir puesto a puesto. Primero se reparte el primer puesto entre todos. Luego se retira al ganador y se reparte el segundo entre los restantes con la misma fórmula, y así hasta el final. La probabilidad del orden es el producto de esos pasos.

Con fuerzas 4, 3, 2 y 1, el orden A, B, C, D tiene probabilidad 0,1333 y el orden inverso 0,0095. Lo que cuesta es aceptar que un solo conjunto de fuerzas explique todos los órdenes a la vez. Es una enorme economía de parámetros, pero impone supuestos fuertes, que la clase de limitaciones retomará. Conecta con Ranking, con Probabilidad de orden y con Modelos Plackett-Luce con empates.

### B53-C03 — Ranking

La clase se pregunta qué es, matemáticamente, un ranking y cómo se compara un orden con otro. Un ranking es una permutación: una lista ordenada sin repeticiones. Se estudian maneras de medir cuánto se parecen dos permutaciones, por ejemplo contando los pares de elementos que aparecen en orden contrario en una y en otra.

Un ejemplo breve: el orden A, B, C, D y el orden B, A, C, D se diferencian en un solo par, el de A y B, mientras que A, B, C, D y D, C, B, A difieren en los seis pares posibles. Lo que suele costar es distinguir entre acertar el ganador y acertar el orden entero, que son tareas de dificultad muy distinta. Se conecta con Plackett-Luce, que genera rankings aleatorios, y con Probabilidad de orden y ranking, que usa estas ideas para calcular probabilidades concretas.

### B53-C04 — Calibración

La pregunta es si las probabilidades de un modelo son honestas. Un modelo está calibrado si, entre todas las veces que dijo «treinta por ciento», el suceso ocurrió cerca del treinta por ciento de las veces. La calibración no dice si el modelo es útil para distinguir casos, solo si sus números significan lo que dicen.

El método típico agrupa las predicciones en tramos y compara, tramo a tramo, la probabilidad media predicha con la frecuencia observada. Lo que cuesta es que cada tramo tiene pocos casos y el azar mueve mucho los porcentajes. La segunda figura del bloque lo muestra: con cuarenta casos, un tres sobre cuarenta no se distingue de un diez por ciento. La clase conecta con Evaluación de probabilidades multiclase, con Calibración por subgrupos y con Incertidumbre.

### B53-C05 — Variables latentes

Aquí se estudia lo que no se observa pero se supone que existe. La «habilidad» de un caballo no aparece en ningún registro; se infiere a partir de resultados. Una variable latente es una cantidad escondida que explica lo que sí vemos. La puntuación del logit multinomial es un ejemplo: es un número oculto del que se deriva la probabilidad.

Un ejemplo breve: dos caballos que ganan el mismo número de carreras pueden tener habilidades distintas si uno corrió contra rivales mucho más fuertes. La habilidad latente intenta corregir ese contexto. Lo que cuesta es aceptar que la variable es una construcción del modelo, no una propiedad medida del animal. Conecta con Logit condicional, con Efectos jerárquicos y con la idea bayesiana de B24, porque estimar algo escondido exige hablar de incertidumbre.

### B53-C06 — Incertidumbre

La clase pregunta cuánto no sabemos. Un modelo no devuelve solo un número, sino un número con un margen. Se distinguen dos fuentes. La incertidumbre aleatoria es el azar propio de la carrera, que ningún dato elimina. La incertidumbre epistémica viene de saber poco, por ejemplo de tener pocas carreras de un caballo, y puede reducirse con más datos.

Un ejemplo breve: un caballo con tres carreras y otro con treinta pueden tener la misma habilidad estimada, pero la estimación del primero es mucho más vaga. Lo que cuesta es resistirse a reducir todo a un número único. Conecta con Estimación de incertidumbre, con Variables latentes y con la figura de calibración, donde las barras de error son una forma visible de esta idea.

### B53-C07 — Benter como caso

Esta clase usa un caso histórico conocido de la literatura como material de análisis, no como recomendación. Se trata de un trabajo publicado sobre cómo construir un modelo de logit multinomial a partir de muchas variables, combinarlo con otra fuente de información de probabilidades y evaluar si mejora. Los detalles concretos, las fechas y los resultados deben verificarse con la fuente primaria, porque no se reproducen aquí de memoria.

Lo que se estudia son las preguntas del caso. ¿Qué datos se usaron? ¿Cómo se evaluó fuera de muestra? ¿Qué se comparó con qué? ¿Qué se puede y qué no se puede concluir de un informe de un solo autor? Lo que cuesta es separar los hechos del relato, y aprender a leer un caso con espíritu crítico. Conecta con Comparación con baseline y con Sesgo de publicación y comparación científica.

### B53-C08 — Comparación con baseline

La pregunta es respecto a qué se mide un modelo. Un baseline es un punto de referencia sencillo. Si un modelo sofisticado no supera a un baseline barato, la sofisticación no aporta nada. La idea central es que toda puntuación de un modelo solo tiene sentido al lado de la puntuación de otro.

Ejemplo breve: en carreras de cuatro caballos, el baseline más tonto reparte un cuarto a cada uno y obtiene una pérdida logarítmica media de 1,3863. Un modelo que no baje de ahí no ha aprendido nada. Lo que cuesta es elegir un baseline justo, ni demasiado débil, que hace brillar al modelo, ni demasiado fuerte para el objetivo del estudio. Conecta con Baselines no informativos y con Validación temporal.

### B53-C09 — Validación temporal

Esta clase responde a por qué no se puede mezclar el pasado con el futuro. Un modelo que se evalúa con carreras que ya vio, o con carreras posteriores a las que usó para ajustarse, parece mejor de lo que es. La validación temporal respeta el orden del tiempo: se ajusta con lo anterior y se evalúa con lo posterior.

Un ejemplo breve: si el modelo aprende de las carreras de enero a junio y se prueba en las de julio, la prueba imita el uso real. Si se mezclan al azar, una carrera de julio puede ayudar a predecir una de marzo, y eso es imposible en la vida real. Lo que cuesta es detectar las filtraciones sutiles de información. Conecta con Validación por temporada, con Deriva entre hipódromos y con Datos hípicos de B52.

### B53-C10 — Limitaciones

La clase pregunta qué no puede hacer un modelo. Aun con buenos datos, hay límites. La carrera es un suceso con mucho azar, los caballos cambian, las condiciones de pista varían y los datos reales llegan incompletos. Se estudia también que el supuesto de independencia entre alternativas, típico del logit, puede fallar si dos participantes son casi iguales.

Ejemplo breve: si un caballo se retira y su cuota se reparte entre los demás en proporción, el modelo asume que cada uno gana lo mismo que le correspondía, y puede que no sea cierto. Lo que cuesta es aceptar que un modelo bueno sigue siendo un modelo. Conecta con casi todas las clases, y en particular con Sesgo de publicación y comparación científica.

### B53-C11 — Probabilidad de orden y ranking

La pregunta de esta clase es cómo se obtienen probabilidades de eventos que dependen del orden: que A termine entre los dos primeros, que A llegue segundo, que B supere a C. La idea es sumar las probabilidades de todos los órdenes que cumplen la condición. Con cuatro caballos hay veinticuatro órdenes, y es fácil sumarlos.

Con las fuerzas 4, 3, 2 y 1, la probabilidad de que A llegue segundo es 0,3159 y la de que esté entre los dos primeros es 0,7159. Lo que cuesta es que, al crecer el número de caballos, enumerar deja de ser viable y hay que simular. Conecta con Plackett-Luce, con Ranking y con Estimación de incertidumbre, porque la simulación tiene su propio error.

### B53-C12 — Modelo Bradley-Terry

Aquí se estudia el caso más simple: comparar de dos en dos. Cada participante tiene una fuerza positiva y la probabilidad de que uno supere a otro es su fuerza dividida entre la suma de las dos. Es el logit multinomial con solo dos opciones, y es la pieza con la que se construyen muchos sistemas de clasificación.

Ejemplo breve: con fuerzas 1,5 y 0,5, la probabilidad de que el primero supere al segundo es 0,75. Lo que cuesta es pasar de comparaciones por pares a un orden total sin contradicciones: A supera a B y B supera a C no obliga a A a superar a C en cada carrera concreta, solo en probabilidad. Conecta con Plackett-Luce, del que es caso particular, y con Logit condicional.

### B53-C13 — Modelos Plackett-Luce con empates

La clase se pregunta qué hacer cuando dos participantes terminan juntos. El modelo básico exige un orden estricto, pero las carreras pueden tener llegadas indistinguibles o dividirse una posición. Hay varias formas de ampliar el modelo, y cada una cambia las probabilidades.

Un ejemplo breve: si A y B llegan juntos en primer lugar, ¿se cuenta como A, B, o como B, A, o como un evento distinto? La respuesta depende de una decisión de modelado que debe quedar escrita. Lo que cuesta es ver que ignorar el empate no es neutro, porque obliga a inventar un orden que no ocurrió. Conecta con Plackett-Luce, con Ranking y con la calidad de datos de B52.

### B53-C14 — Logit condicional

Esta clase responde cómo se conectan las puntuaciones con las características de cada participante. En el logit condicional, la puntuación es una combinación lineal de variables del participante: su edad, el peso asignado, la distancia hasta su salida. Los coeficientes son comunes a todos los caballos de la carrera, y la elección depende de las diferencias entre ellos.

Ejemplo breve: si un coeficiente vale 0,4 para una variable que sube una unidad, las probabilidades relativas de ganar se multiplican por $e^{0,4}$, cerca de 1,49. Lo que cuesta es interpretar «relativas» y no confundirlas con un aumento de cuarenta puntos porcentuales. Conecta con Logit multinomial, con Variables latentes y con la regresión de B25.

### B53-C15 — Modelos multinomiales y efectos jerárquicos

La pregunta es cómo tratar grupos que se parecen entre sí: caballos del mismo entrenador, carreras del mismo hipódromo. Un efecto jerárquico asume que los parámetros de cada grupo salen de una distribución común. Así, un grupo con pocos datos toma prestada información del conjunto, lo que se llama encogimiento.

Un ejemplo breve: un entrenador con tres participantes no debería tener una estimación tan extrema como la de uno con trescientos. Lo que cuesta es entender que encoger no es ignorar, sino equilibrar. Conecta con la inferencia bayesiana de B24, con Variables latentes y con Efectos de pista y distancia.

### B53-C16 — Efectos de pista y distancia

La clase pregunta si un caballo rinde igual en cualquier condición. La superficie, la distancia y el estado del terreno pueden favorecer a unos más que a otros. Se estudia cómo incluir estos efectos y cómo evitar inventar uno a partir de muy pocos casos.

Ejemplo breve: un caballo que solo ha corrido dos veces en una distancia larga y ganó una no demuestra preferencia alguna. Lo que cuesta es distinguir una preferencia real de una coincidencia, y recordar que las condiciones de la pista cambian de un día a otro. Conecta con Efectos jerárquicos, con Interacciones caballo-jockey y con Hípica: estructura de B51.

### B53-C17 — Modelos de tiempo y supervivencia

Se pregunta aquí si, en lugar de modelar el orden, conviene modelar el tiempo de llegada. Los modelos de supervivencia estudian cuánto tarda en ocurrir un suceso. Terminar una carrera puede verse como un suceso con su propio tiempo. Un tiempo menor significa llegar antes.

Un ejemplo breve: dos caballos con tiempos medios casi iguales pueden tener distinto reparto de tiempos, y eso cambia la probabilidad de ganar. Lo que cuesta es que los tiempos dependen de la pista y de la distancia, y no son comparables sin ajustar. Conecta con Variables latentes, con Datos censurados por abandono y con Plackett-Luce, que puede verse como una consecuencia de ciertos modelos de tiempos.

### B53-C18 — Datos censurados por abandono

La clase pregunta qué hacer cuando un caballo no termina. Si abandona, su tiempo de llegada no existe, pero sabemos algo: que fue mayor que el momento del abandono, o que no llegó. Eso se llama censura. Descartar esos casos sesga el análisis, porque los abandonos no son un azar uniforme.

Ejemplo breve: si de diez participantes dos no terminan y se calcula el tiempo medio solo con los ocho que sí terminaron, la media sale artificialmente buena. Lo que cuesta es decidir qué significa la censura en cada reglamento. Conecta con Modelos de tiempo y supervivencia y con los datos censurados de B52.

### B53-C19 — Interacciones caballo-jockey

La pregunta es si el efecto de un caballo y el de su jinete simplemente se suman o si se potencian. Una interacción es un efecto que solo aparece cuando se combinan dos factores. Es una idea general de la regresión que aquí tiene una aplicación concreta.

Ejemplo breve: un jinete puede aportar una ventaja con un tipo de caballo y no con otro. Lo que cuesta es que cada pareja caballo-jinete tiene muy pocas carreras, así que cualquier interacción estimada es inestable y exige encogimiento. Conecta con Efectos jerárquicos, con Incertidumbre y con la prudencia causal de B25.

### B53-C20 — Validación por temporada

Aquí se aplica la validación temporal a un calendario real. Las temporadas tienen su ritmo: cambian los caballos, los jinetes, las categorías y a veces los reglamentos. Evaluar por temporadas completas, ajustando con las anteriores y probando en la siguiente, imita mejor el uso futuro del modelo.

Ejemplo breve: si el modelo se ajusta con tres temporadas y se prueba en la cuarta, el resultado muestra cómo se comportaría ante datos nuevos. Lo que cuesta es tener suficientes temporadas y no repetir tantas veces la prueba que, por casualidad, alguna salga bien. Conecta con Validación temporal, con Deriva entre hipódromos y con Sesgo de publicación.

### B53-C21 — Evaluación de probabilidades multiclase

La pregunta es cómo se puntúa un pronóstico que reparte probabilidad entre más de dos opciones. Se estudian la pérdida logarítmica y la puntuación de Brier. Ambas son reglas propias: se maximizan cuando el modelo declara honestamente su mejor estimación.

Ejemplo comprobado: en seis carreras ficticias de cuatro caballos, un modelo obtiene una pérdida logarítmica media de 1,1333 y una puntuación de Brier de 0,5992. El baseline uniforme obtiene 1,3863 y 0,75. Lo que cuesta es que acertar el ganador no basta: el modelo también debe haber dado probabilidades razonables al resto. Conecta con Calibración, con Baselines y con Comparación con baseline.

### B53-C22 — Calibración por subgrupos

La clase pregunta si el modelo está calibrado para todos por igual. Puede estar bien calibrado en general y fallar para los caballos jóvenes, para una distancia concreta o para un hipódromo. Se estudia cómo comprobarlo y los riesgos de revisar demasiados subgrupos.

Ejemplo breve: si se examinan veinte subgrupos, es normal que uno parezca mal calibrado por pura casualidad. Lo que cuesta es equilibrar la exigencia de revisar con la tentación de ver señales donde solo hay ruido. Conecta con Calibración, con Estimación de incertidumbre y con Deriva entre hipódromos.

### B53-C23 — Baselines no informativos

Se pregunta aquí qué sería un modelo que no sabe nada. El baseline uniforme reparte la probabilidad por igual. Otro baseline usa solo la frecuencia histórica de cada posición de salida. Sirven para saber cuánto aporta cada ingrediente nuevo.

Ejemplo breve: con ocho participantes, el baseline uniforme da una pérdida logarítmica de 2,0794, es decir, el logaritmo natural de ocho. Lo que cuesta es no confundir «no informativo» con «tonto»: algunos baselines simples son sorprendentemente difíciles de batir. Conecta con Comparación con baseline y con Evaluación multiclase.

### B53-C24 — Estimación de incertidumbre

La clase responde cómo se pone un margen de error a una métrica de evaluación. Una técnica sencilla es el remuestreo, o bootstrap: se repite muchas veces el cálculo con muestras tomadas con reemplazo de los mismos datos, y se observa cuánto varía el resultado.

Ejemplo comprobado: con doscientas carreras simuladas, la pérdida logarítmica media fue 1,7883 y el intervalo por remuestreo fue aproximadamente de 1,67 a 1,91. Lo que cuesta es entender que un intervalo no dice que el valor verdadero esté dentro con seguridad, sino que describe la variabilidad del método. Conecta con Incertidumbre, con Calibración por subgrupos y con la inferencia de B24.

### B53-C25 — Deriva entre hipódromos

La pregunta es qué ocurre cuando el modelo se entrena en un lugar y se usa en otro, o cuando el lugar cambia con el tiempo. La deriva es el cambio en la distribución de los datos. Un modelo que aprendió en una pista puede perder calidad en otra con superficie, distancias o reglamentos distintos.

Ejemplo breve: si el modelo se ajusta con datos de una pista de arena y se aplica en una de césped, sus coeficientes de superficie no se transfieren. Lo que cuesta es detectar la deriva a tiempo, antes de que dañe la calidad de las predicciones. Conecta con Validación temporal, con Datos hípicos de B52 y con Calibración por subgrupos.

### B53-C26 — Sesgo de publicación y comparación científica

La última clase se pregunta cómo leer resultados ajenos. Se publican más los éxitos que los fracasos, y se prueban muchos modelos antes de presentar el mejor. Ese filtro hace que lo publicado parezca más prometedor que lo real. La comparación científica honesta pide protocolos fijados de antemano, datos compartidos y métricas acordadas.

Ejemplo breve: si cien equipos prueban cada uno un modelo sin valor y solo se publica el que sale mejor, el resultado publicado parecerá bueno solo por azar. Lo que cuesta es mantener la humildad ante cifras llamativas. Conecta con Benter como caso, con Limitaciones y con todas las clases de evaluación.

## Conceptos clave paso a paso

Esta sección recorre las ideas centrales en el orden en que conviene aprenderlas. Cada una se apoya en la anterior. Si alguna te resulta opaca, vuelve atrás: casi siempre el problema está un peldaño más abajo.

### De una puntuación a una probabilidad

Imagina que tienes cinco caballos y quieres decir cuán probable es que gane cada uno. Lo primero que se te ocurre es darle a cada uno una nota. Un caballo con nota alta debería ganar más a menudo que uno con nota baja. El problema es que las notas pueden ser cualquier número, incluso negativo, y las probabilidades tienen que ser positivas y sumar uno.

La solución es un truco en dos pasos. Primero se convierte cada nota en un número positivo con la función exponencial. Se llama $s_i$ a la nota del caballo $i$, y se calcula $e^{s_i}$. Segundo, se divide cada resultado entre la suma de todos. La probabilidad del caballo $i$ es entonces

$$P(i)=\frac{e^{s_i}}{\sum_j e^{s_j}}.$$

El símbolo $\sum_j$ significa «suma sobre todos los caballos $j$». Esta fórmula se llama softmax, y es el logit multinomial en su versión más básica.

Hay una consecuencia sutil. Si sumas la misma cantidad a todas las notas, el resultado no cambia, porque el factor $e^{c}$ aparece arriba y abajo y se cancela. Por eso la nota de un caballo no tiene un valor absoluto que interpretar. Lo único con sentido es la diferencia entre notas. Cuando la nota de un caballo supera a la de otro en 0,4, el primero tiene $e^{0,4}$, cerca de 1,49 veces la probabilidad del segundo. Esa razón entre probabilidades se llama razón de momios, o odds en inglés.

La analogía del reparto de una tarta ayuda, pero tiene límites. Es cierto que la tarta se reparte en porciones proporcionales a $e^{s_i}$. Lo que la analogía no cuenta es que las notas mismas son estimaciones inciertas. Nadie conoce la nota verdadera de un caballo; solo se tiene una estimación basada en pocos datos.

### Del ganador al orden completo

El logit multinomial responde quién gana. Pero una carrera produce un orden entero. Plackett-Luce propone la idea de que ese orden se genera por pasos. En el primer paso se elige al ganador con la fórmula anterior. En el segundo se retira al ganador y se vuelve a aplicar la fórmula entre los que quedan. Y así sucesivamente.

Para fijar ideas, usa «fuerza» en lugar de «nota»: la fuerza $w_i=e^{s_i}$ es siempre positiva. La probabilidad de un orden $\pi_1,\pi_2,\dots,\pi_n$ es

$$P(\pi)=\prod_{k=1}^{n}\frac{w_{\pi_k}}{\sum_{m=k}^{n} w_{\pi_m}}.$$

El símbolo $\prod$ significa producto. El denominador del paso $k$ suma las fuerzas de los que aún no han sido colocados. La primera figura del bloque dibuja justamente este mecanismo con cuatro caballos.

Hay una propiedad bonita: la suma de las probabilidades de todos los órdenes posibles es exactamente uno. Con cuatro caballos son veinticuatro órdenes y se puede comprobar sumándolos. Otra propiedad: el primer paso da exactamente el mismo resultado que el logit multinomial, así que Plackett-Luce contiene al logit como caso particular cuando solo se mira al ganador.

La limitación que debes anotar desde ya es la siguiente. El modelo supone que, una vez retirado un caballo, las fuerzas relativas de los demás no cambian. Si B valía una vez y media lo que C, lo seguirá valiendo aunque A haya ganado. En la vida real, quizá un caballo muy rápido en la salida haga que otros sufran, y la relación cambie. El modelo no lo captura.

### Comparar de dos en dos

Bradley-Terry es el caso con dos participantes. Si el primero tiene fuerza $a$ y el segundo fuerza $b$, la probabilidad de que el primero supere al segundo es $a/(a+b)$. Es la misma idea, reducida al mínimo.

Su valor didáctico es que permite pensar con comparaciones por pares. Si tienes cuatro caballos, hay seis pares, y cada carrera te informa sobre varios a la vez: el que llega segundo supera a los que llegan tercero y cuarto. Con esa información se pueden ajustar las fuerzas. Plackett-Luce y Bradley-Terry son parientes, y la diferencia práctica es qué parte de la carrera se mira: el puesto o el par.

### Variables latentes y explicación

Hasta ahora las fuerzas eran números dados. En la práctica hay que estimarlas. Una forma es darle a cada caballo su propia fuerza y ajustar a partir de los resultados. Otra forma, más económica, es expresar la fuerza como función de características observables: edad, peso asignado, resultado reciente. Esto es el logit condicional.

Fíjate en la diferencia. En la primera forma, la fuerza de cada caballo es una variable latente: no la observamos, la inferimos. En la segunda, la fuerza se calcula con una fórmula a partir de datos. En la práctica se combinan ambas. Se explica lo que se puede con variables y se deja un resto latente para lo que no se ha medido: la forma física, el temperamento, un cambio de entrenador.

La palabra «latente» no significa misteriosa. Significa «no medida directamente». Muchas cantidades importantes en ciencia son así: la inteligencia, la presión de un mercado, la calidad de un jugador. El modelo les da una definición operativa y las estima.

### Calibración y poder de discriminación

Un pronóstico puede fallar de dos maneras distintas. Puede no distinguir bien los casos fáciles de los difíciles, y entonces decimos que tiene poca **discriminación**. O puede distinguirlos bien pero poner números equivocados, y entonces decimos que está mal **calibrado**. Son dos propiedades independientes.

Un ejemplo para sentir la diferencia. Un modelo que siempre dice «veinticinco por ciento» a cada uno de cuatro caballos está perfectamente calibrado si los cuatro ganan por igual, pero no discrimina nada. Otro que ordena bien a los caballos pero exagera, diciendo «noventa por ciento» para el favorito que gana la mitad de las veces, discrimina bien pero está mal calibrado. Lo ideal es tener ambas cosas.

La calibración se mira con un gráfico, como el de la segunda figura. Se agrupan las predicciones, se calcula la probabilidad media predicha en cada grupo y se compara con la frecuencia observada. Una trampa habitual es agrupar con muy pocos casos por grupo. Entonces la frecuencia observada oscila tanto por azar que cualquier conclusión es prematura.

### Reglas de puntuación

Para dar una nota a un pronóstico existen reglas de puntuación. Las dos más comunes son la pérdida logarítmica y la puntuación de Brier. La pérdida logarítmica toma el logaritmo natural de la probabilidad que el modelo dio a lo que finalmente ocurrió y le cambia el signo. Cuanto menor, mejor. Castiga con dureza que el modelo diera probabilidad muy baja a algo que ocurrió.

La puntuación de Brier suma, para cada opción, el cuadrado de la diferencia entre la probabilidad dada y lo ocurrido, que vale uno para el suceso observado y cero para los demás. También es mejor cuanto menor.

Ambas son reglas **propias**. Eso significa que el modelo obtiene la mejor nota esperada si declara su verdadera creencia. No hay incentivo para exagerar ni para esconderse. Esta propiedad es la razón por la que se prefieren a medidas más intuitivas como el porcentaje de aciertos, que no premia la honestidad probabilística: un modelo puede acertar al favorito y aun así haber dado probabilidades absurdas.

### Validar sin hacer trampa

Entrenar y evaluar en los mismos datos es hacer trampa sin darse cuenta. El modelo ya vio las respuestas. Para evitarlo se separa una parte de los datos que el modelo nunca ve durante el ajuste. En datos que tienen orden temporal, la separación debe respetar ese orden: se ajusta con el pasado y se prueba con el futuro.

La validación temporal tiene un enemigo silencioso, la filtración de información. Ocurre cuando alguna variable contiene datos que en el momento de la predicción aún no existían. Un ejemplo sería usar el resultado de la carrera para calcular una característica «reciente» del caballo. Cuando hay filtración, el resultado de la evaluación es mejor de lo que será en la realidad.

Existe también un riesgo de segundo orden. Si pruebas muchos modelos y te quedas con el que mejor puntúa en el mismo conjunto de prueba, ese conjunto deja de ser independiente. Has «entrenado» sobre él con tu decisión humana. Por eso los protocolos serios reservan un último tramo de datos que se toca una sola vez.

### Incertidumbre en las métricas

Una métrica calculada sobre pocas carreras es una estimación, no una verdad. Si se repitiera el experimento con otras carreras, saldría otro valor. El remuestreo, o bootstrap, es una manera de ver cuánto cambiaría. Se toman muchas muestras con reemplazo de las carreras observadas, se recalcula la métrica en cada una y se mira la dispersión.

Un intervalo estrecho dice que la métrica es estable con esos datos. Uno ancho dice que podría ser muy distinta. La regla práctica es sencilla: dos modelos cuyos intervalos se solapan mucho no están claramente separados, y hay que ser prudente al declarar a uno mejor que otro.

### Datos censurados

No todos los datos llegan completos. Si un caballo no termina la carrera, falta su tiempo o su puesto. Esa ausencia no es azar puro: suele estar relacionada con lo que se quiere medir. A esta situación se la llama censura cuando se sabe algo parcial, por ejemplo que el tiempo habría sido mayor que el momento del abandono.

El análisis de supervivencia nació para estos casos. Su idea clave es no descartar lo parcial, sino usarlo con su significado exacto. Quien termina aporta un tiempo; quien abandona aporta la información de que, hasta ese punto, aún no había terminado.

### Deriva y sesgo de publicación

El mundo cambia. Los hipódromos cambian sus superficies, los reglamentos se actualizan y los participantes envejecen. Un modelo ajustado con datos antiguos puede dejar de ser válido. Esa pérdida de validez por cambio en los datos es la deriva. Se detecta comparando el comportamiento del modelo en datos recientes con su comportamiento histórico.

El sesgo de publicación es de otra naturaleza, pero igual de importante. Se publica lo que funciona. Quien lee solo ve los éxitos y subestima cuántos intentos fallidos hubo detrás. Mientras no se conozca el número de intentos, el resultado publicado debe leerse con descuento.

## Ejemplos guiados

Todos los casos son ficticios. Los números se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: de puntuaciones a probabilidades

Cinco caballos ficticios tienen puntuaciones 1,2, 0,8, 0,5, 0 y menos 0,5. Queremos la probabilidad de ganar de cada uno con el logit multinomial.

Paso 1: calcula la exponencial de cada puntuación. Dan aproximadamente 3,3201, 2,2255, 1,6487, 1 y 0,6065. Paso 2: súmalas. La suma es 8,8009. Paso 3: divide cada una entre la suma. Resultan 0,3772, 0,2529, 0,1873, 0,1136 y 0,0689, que suman uno.

Para ver la invariancia, súmale tres a las cinco puntuaciones y repite: sale el mismo reparto. Para ver la razón entre dos caballos, divide la probabilidad del primero entre la del segundo: 0,3772 entre 0,2529 da 1,4918, que es $e^{0,4}$, porque las puntuaciones difieren en 0,4. Verificación en código:

```python
import math
s = [1.2, 0.8, 0.5, 0.0, -0.5]
e = [math.exp(x) for x in s]
p = [x / sum(e) for x in e]
print(round(sum(e), 4), [round(x, 4) for x in p])
print(round(p[0] / p[1], 4), round(math.exp(0.4), 4))
```

### Ejemplo 2: un orden de llegada con Plackett-Luce

Cuatro caballos con fuerzas 4, 3, 2 y 1. Queremos la probabilidad del orden A, B, C, D. Es el recorrido de la primera figura.

Paso 1: A gana con 4 entre 10, es decir, 0,4. Paso 2: sin A, la suma de fuerzas es 6, y B queda segundo con 3 entre 6, es decir, 0,5. Paso 3: sin A ni B, la suma es 3, y C queda tercero con 2 entre 3, que es 0,6667. Paso 4: D queda último con probabilidad uno. El producto es 0,4 por 0,5 por 0,6667, que da 0,1333.

El orden inverso, D, C, B, A, da 1 entre 10, por 2 entre 9, por 3 entre 7, por uno, es decir, 0,0095. Si sumas los veinticuatro órdenes posibles obtienes exactamente uno. Y si buscas la probabilidad de que A llegue segundo, sumas los seis órdenes con A en segundo lugar y obtienes 0,3159. La probabilidad de que A esté entre los dos primeros es 0,7159.

Un resultado interesante: la probabilidad de que A gane y B quede segundo, sin importar el resto, es 0,4 por 0,5, es decir, 0,2. Verificación:

```python
import itertools
w = [4, 3, 2, 1]
def pl(orden):
    resto, pr = sum(w), 1.0
    for i in orden:
        pr *= w[i] / resto
        resto -= w[i]
    return pr
print(round(pl([0, 1, 2, 3]), 5), round(pl([3, 2, 1, 0]), 5))
print(round(sum(pl(o) for o in itertools.permutations(range(4))), 10))
print(round(sum(pl(o) for o in itertools.permutations(range(4)) if o[1] == 0), 5))
```

### Ejemplo 3: puntuar pronósticos y compararlos con un baseline

Seis carreras ficticias de cuatro caballos. En cada una, el modelo dio un reparto de probabilidades y se sabe quién ganó. Los repartos fueron, en orden de caballos: 0,50, 0,25, 0,15, 0,10 con ganador el primero; 0,40, 0,30, 0,20, 0,10 con ganador el segundo; 0,55, 0,20, 0,15, 0,10 con ganador el primero; 0,35, 0,35, 0,20, 0,10 con ganador el tercero; 0,45, 0,25, 0,20, 0,10 con ganador el primero; 0,30, 0,30, 0,25, 0,15 con ganador el cuarto.

Paso 1: la pérdida logarítmica de cada carrera es menos el logaritmo natural de la probabilidad que el modelo dio al ganador. Paso 2: se promedia. El promedio es 1,1333. Paso 3: el baseline uniforme da un cuarto a cada uno, y su pérdida logarítmica es el logaritmo natural de cuatro, 1,3863. El modelo mejora al baseline en 0,2530.

Con Brier ocurre lo mismo: el modelo saca 0,5992 y el baseline, 0,75, que es uno menos un cuarto. Acertó al favorito en tres de seis carreras. Fíjate en la última carrera: ganó el caballo al que se dio solo 0,15, y esa sola carrera aporta mucha pérdida. Con tan pocas carreras, cualquier conclusión es frágil, y eso lo veremos en el ejemplo siguiente. Verificación:

```python
import math
carreras = [([.5,.25,.15,.1],0),([.4,.3,.2,.1],1),([.55,.2,.15,.1],0),
            ([.35,.35,.2,.1],2),([.45,.25,.2,.1],0),([.3,.3,.25,.15],3)]
ll = sum(-math.log(p[g]) for p, g in carreras) / 6
br = sum(sum((p[j] - (j == g))**2 for j in range(4)) for p, g in carreras) / 6
print(round(ll, 4), round(br, 4), round(math.log(4), 4))
```

### Ejemplo 4: leer una calibración con sus márgenes de error

Un modelo ficticio dio probabilidades que se agrupan en cuatro tramos. En el tramo de 0,1 hubo 40 predicciones y el suceso ocurrió 3 veces. En el de 0,3 hubo 50 y ocurrió 18. En el de 0,5 hubo 30 y ocurrió 16. En el de 0,7 hubo 20 y ocurrió 11.

Paso 1: las frecuencias observadas son 0,075, 0,36, 0,533 y 0,55. Paso 2: el error típico de una frecuencia es la raíz de $f(1-f)/n$, donde $f$ es la frecuencia y $n$ el número de casos. Valen 0,042, 0,068, 0,091 y 0,111. Paso 3: un margen aproximado del 95 por ciento es 1,96 veces el error típico: 0,082, 0,133, 0,179 y 0,218.

Paso 4: compara con la probabilidad predicha. En el tramo de 0,7 el observado es 0,55, a 0,15 de distancia, pero el margen es 0,218. No hay motivo para declarar mal calibrado a ese tramo. Tampoco se demuestra que esté bien: simplemente hay poca información. La segunda figura dibuja exactamente estos cuatro grupos. Verificación:

```python
import math
for q, n, k in [(0.1, 40, 3), (0.3, 50, 18), (0.5, 30, 16), (0.7, 20, 11)]:
    f = k / n
    se = math.sqrt(f * (1 - f) / n)
    print(q, round(f, 3), round(se, 3), round(1.96 * se, 3))
```

### Ejemplo 5: el intervalo de una métrica por remuestreo

Se simularon 2.000 carreras de ocho participantes con puntuaciones aleatorias, y los resultados se generaron con las mismas probabilidades que se usaron para evaluarlas. Es decir, el modelo era el verdadero. Aun así, su pérdida logarítmica media fue 1,715, menor que 2,0794, que es el logaritmo natural de ocho y corresponde al baseline uniforme.

Ahora se tomaron solo las primeras 200 carreras. La pérdida media fue 1,7883. Se repitió 2.000 veces el cálculo con muestras con reemplazo de esas 200, y se ordenaron los resultados. El intervalo central de 95 por ciento fue de aproximadamente 1,67 a 1,91. Todo el intervalo queda por debajo de 2,0794.

La lección es doble. Primero, con doscientas carreras el valor oscila lo bastante como para que la diferencia entre 1,715 y 1,7883 no signifique nada. Segundo, la mejora frente al baseline, en este caso construido, sí es clara. Todo esto es simulado: sirve para entender el método, no para afirmar nada del mundo real. Verifica con tu propia semilla y compara.

### Ejemplo 6: un caso de análisis sobre abandonos

Caso resuelto sin cifras de la vida real. Un analista tiene diez participantes de una carrera ficticia. Ocho terminan y dos abandonan a mitad de camino. Calcula el tiempo medio de los ocho que terminaron y dice que «el tiempo típico es X».

Pregunta 1: ¿qué información se ha tirado? Los dos abandonos. Pregunta 2: ¿son los abandonos un azar uniforme? No necesariamente; pueden ser los caballos con problemas o los más exigidos. Pregunta 3: ¿cómo cambia la conclusión? La media de los que terminan sobrestima el rendimiento típico de todos los que empezaron.

Respuesta razonada: hay que reportar también la proporción que no terminó y usar un método que trate esos abandonos como censurados, no como ausentes. Mientras eso no se haga, cualquier frase del tipo «el tiempo típico» debe acompañarse de «entre quienes terminaron».

## Errores frecuentes y malentendidos

**Confundir la nota con la probabilidad.** Una nota alta no es una probabilidad alta de manera directa. La probabilidad depende de las notas de todos los demás. Un caballo con la misma nota puede tener probabilidades muy distintas en dos carreras con rivales distintos.

**Creer que acertar al favorito es evaluar el modelo.** El porcentaje de aciertos ignora cuánta confianza tenía el modelo. Dos modelos con los mismos aciertos pueden tener pérdidas logarítmicas muy diferentes. Para evaluar probabilidades hay que usar reglas de puntuación.

**Interpretar un coeficiente como puntos porcentuales.** Un coeficiente de 0,4 multiplica las probabilidades relativas por 1,49. No suma cuarenta puntos. La probabilidad final depende de todos los demás participantes.

**Mezclar el tiempo.** Dividir las carreras al azar en entrenamiento y prueba deja que el modelo «vea el futuro». La evaluación sale optimista. Hay que separar por fecha.

**Ver señales en el ruido.** Con pocas carreras por subgrupo, cualquier porcentaje sale extremo con facilidad. Antes de declarar que un subgrupo está mal calibrado hay que mirar el intervalo.

**Confundir calibración con utilidad.** Un modelo puede estar calibrado y no servir de mucho si no discrimina. Un modelo con mucha discriminación puede ser engañoso si está mal calibrado.

**Olvidar el baseline.** Una pérdida de 1,1 no significa nada hasta saber con qué se compara. Con cuatro caballos el baseline uniforme da 1,3863, pero con ocho da 2,0794, y los números no son comparables entre carreras de tamaño distinto.

**Ignorar los abandonos.** Quitar de la muestra los casos incompletos cambia la pregunta que se responde. Es una de las fuentes de sesgo más comunes.

**Creer que el modelo prueba una causa.** Que una variable mejore la predicción no demuestra que cause la victoria. La regresión describe asociaciones, y la causalidad exige otros argumentos, como se vio en B25.

**Probar muchos modelos y publicar el mejor.** Si se prueban cien variantes, la mejor lo será en parte por azar. Hay que contar los intentos y reservar datos de prueba intactos.

**Pensar que la IA o la computación cuántica predicen el resultado.** Ni una ni otra pueden predecir el azar genuino de una carrera. Pueden ajustar mejor un modelo, pero no eliminar la incertidumbre propia del suceso.

**Tomar los datos como neutros.** Los registros hípicos se generan por decisiones humanas: qué caballos corren, dónde y contra quién. Esa selección condiciona lo que el modelo aprende, como se discutió en B52 al hablar del sesgo de selección.

## Glosario bilingüe

- **Logit multinomial / multinomial logit**: modelo que reparte probabilidad entre varias opciones a partir de una puntuación para cada una.
- **Softmax / softmax**: función que convierte puntuaciones cualesquiera en probabilidades positivas que suman uno.
- **Logit condicional / conditional logit**: variante en la que la puntuación depende de características de cada opción, con coeficientes comunes.
- **Plackett-Luce / Plackett-Luce model**: modelo que genera un orden completo eligiendo puesto a puesto.
- **Bradley-Terry / Bradley-Terry model**: modelo de comparación por pares con una fuerza por participante.
- **Fuerza / strength**: número positivo que mide el peso relativo de un participante en el modelo.
- **Ranking / ranking**: lista ordenada de participantes, es decir, una permutación.
- **Permutación / permutation**: ordenación de un conjunto de elementos sin repetir.
- **Variable latente / latent variable**: cantidad no observada que se infiere a partir de los datos.
- **Calibración / calibration**: coincidencia entre las probabilidades predichas y las frecuencias observadas.
- **Discriminación / discrimination**: capacidad de un pronóstico para separar casos distintos.
- **Regla de puntuación / scoring rule**: función que da una nota a un pronóstico probabilístico.
- **Pérdida logarítmica / log loss**: menos el logaritmo de la probabilidad que se dio a lo ocurrido.
- **Puntuación de Brier / Brier score**: suma de cuadrados de las diferencias entre probabilidad y resultado.
- **Regla propia / proper scoring rule**: regla que se optimiza declarando la creencia verdadera.
- **Baseline / baseline**: modelo sencillo usado como punto de comparación.
- **Validación temporal / temporal validation**: evaluación que respeta el orden del tiempo.
- **Filtración / leakage**: uso involuntario de información que no existía al predecir.
- **Remuestreo / bootstrap**: técnica que repite el cálculo con muestras tomadas con reemplazo.
- **Censura / censoring**: situación en la que solo se conoce parcialmente un valor, por ejemplo por abandono.
- **Supervivencia / survival analysis**: conjunto de métodos para tiempos hasta un suceso.
- **Efecto jerárquico / hierarchical effect**: parámetro de grupo que proviene de una distribución común.
- **Encogimiento / shrinkage**: acercar estimaciones extremas hacia un promedio razonable.
- **Interacción / interaction**: efecto que aparece solo al combinar dos factores.
- **Deriva / drift**: cambio en la distribución de los datos con el tiempo o el lugar.
- **Sesgo de publicación / publication bias**: tendencia a publicar resultados favorables.
- **Razón de momios / odds ratio**: cociente entre dos razones de probabilidad.

## Al terminar podrás

- Convertir un conjunto de puntuaciones en un reparto de probabilidades y explicar por qué solo importan las diferencias.
- Calcular la probabilidad de un orden de llegada completo con Plackett-Luce y la de eventos derivados, como quedar segundo o entre los dos primeros.
- Explicar qué añade Bradley-Terry y cuándo conviene pensar por pares.
- Distinguir entre variables observadas y latentes, y entender por qué el logit condicional las conecta con características de cada participante.
- Evaluar un pronóstico multiclase con pérdida logarítmica y puntuación de Brier, y compararlo con un baseline justo.
- Leer un gráfico de calibración con sus márgenes de error sin sacar conclusiones prematuras.
- Diseñar una validación temporal sin filtraciones y entender por qué importa la separación por temporadas.
- Reconocer cuándo hay censura por abandono y por qué descartar esos casos sesga el análisis.
- Detectar señales de deriva entre hipódromos y de sesgo de publicación al leer resultados ajenos.
- Describir con honestidad las limitaciones de un modelo de este tipo y negarte a presentarlo como una promesa.

## El hilo entre las clases

El bloque se puede leer como una historia en cuatro actos. En el primero, de Logit multinomial a Ranking, se construye la maquinaria básica: repartir probabilidad, generar órdenes y compararlos. En el segundo, de Calibración a Incertidumbre, se aprende a juzgar lo construido. Un modelo sin evaluación es solo una fórmula.

En el tercero, de Benter como caso a Limitaciones, se confrontan las ideas con un caso real y con los límites de cualquier modelo. Allí se aprende a leer críticamente. El cuarto acto es la profundización: se añaden empates, jerarquías, tiempos, abandonos, subgrupos y deriva. Cada una de esas clases responde a un problema que aparece cuando el modelo básico choca con datos reales.

Los hilos transversales son tres. El primero es la economía de parámetros: todo el bloque busca que pocos números expliquen muchos resultados. El segundo es la honestidad probabilística: cada clase insiste en que una probabilidad es una afirmación que puede contrastarse. El tercero es la prudencia ante los datos: de dónde vienen, qué falta y qué se ha filtrado.

Hacia atrás, el bloque usa el razonamiento bayesiano de B24, la regresión y la cautela causal de B25, el vocabulario de B51 y los datos de B52. Hacia adelante, sirve de modelo para cualquier problema de ranking y de evaluación de pronósticos, dentro y fuera del mundo hípico.

## Debates abiertos y límites

El primer debate es el de los supuestos. Plackett-Luce supone que las fuerzas relativas no cambian a lo largo de los pasos. Hay alternativas más flexibles, pero cuestan más parámetros y exigen más datos. No hay un consenso único sobre cuál es mejor; depende del objetivo y de los datos disponibles.

El segundo debate es qué medir. La pérdida logarítmica castiga con dureza los fallos muy confiados; la puntuación de Brier es más suave. Elegir una u otra es una decisión que debe justificarse de antemano. Y tampoco hay acuerdo universal sobre cuántos tramos usar en un gráfico de calibración, un detalle que cambia el aspecto del resultado.

El tercer debate es epistemológico. Los casos publicados de modelos exitosos son pocos y difíciles de verificar de forma independiente. Un informe de un solo autor sobre su propio sistema no es lo mismo que una replicación. Conviene leerlos como fuentes de preguntas, no como pruebas.

Hay también límites que ninguna técnica elimina. Una carrera es un suceso con mucho azar. Los datos de cada caballo son escasos. Las condiciones cambian. Los mercados y los reglamentos varían por jurisdicción y por fecha. Cualquier afirmación sobre rendimiento real debe verificarse con fuente primaria y vigencia, y nunca asumirse universal.

Por último, el límite ético y de uso. Este bloque enseña a analizar modelos, no a apostar. Una buena calibración no garantiza ninguna ganancia, y toda decisión que involucre dinero real depende de factores que este programa no cubre ni recomienda. La inteligencia artificial y la computación cuántica no cambian esto: no pueden predecir resultados genuinamente aleatorios.

## Cómo estudiar el bloque

Empieza por el primer ejemplo guiado y repítelo a mano, sin mirar la solución. Luego ejecuta el código y compara. Si los números difieren, busca el error en tu cuenta antes de culpar a la máquina. Ese hábito de contrastar es el que más rinde.

Estudia en bloques cortos. Una sesión de cuarenta minutos puede cubrir una clase: diez minutos de lectura, quince de ejemplo, quince de ejercicios y cinco para anotar dudas. Después de dos o tres clases, haz una pausa y reescribe con tus palabras la idea central de cada una. Si no puedes, vuelve a leer.

Usa datos sintéticos propios. Inventa cuatro o cinco caballos con fuerzas distintas, simula miles de carreras con el modelo de Plackett-Luce y comprueba que las frecuencias observadas se acercan a las probabilidades calculadas. Después estropea el modelo a propósito, por ejemplo cambiando las fuerzas en la simulación, y observa cómo reacciona la calibración. Aprenderás más que leyendo.

Lleva un cuaderno de errores. Cada vez que te equivoques, anota qué creías y qué era verdad. Los errores de este bloque tienden a repetirse: confundir nota con probabilidad, olvidar el baseline, mezclar el tiempo. Si los registras, los reconocerás antes.

Espacia el repaso. Vuelve a las ideas de calibración y de validación una semana después de verlas. Y al leer un resultado ajeno, ponte siempre las tres preguntas del principio: qué predice, con qué datos se ajustó y se evaluó, y contra qué se comparó.

## Para dar el bloque por cerrado

Puedes considerar cerrado el bloque cuando seas capaz de lo siguiente, sin mirar los apuntes.

1. Calcular, con lápiz y papel, un reparto de probabilidades a partir de cinco puntuaciones, y explicar por qué sumar una constante no lo cambia.
2. Calcular la probabilidad de un orden completo de cuatro caballos con Plackett-Luce y de un evento como «A queda segundo».
3. Explicar con tus palabras la diferencia entre calibración y discriminación, con un ejemplo de cada fallo.
4. Evaluar un pronóstico multiclase con pérdida logarítmica y compararlo con el baseline uniforme.
5. Leer un gráfico de calibración con barras de error y decir qué se puede y qué no se puede concluir.
6. Diseñar una validación temporal por temporadas y señalar dos posibles filtraciones de información.
7. Explicar por qué descartar abandonos sesga un análisis y qué alternativa existe.
8. Resumir en un párrafo las limitaciones de un modelo hípico y por qué no constituye una recomendación de apuesta.
9. Responder correctamente al menos ocho de las diez preguntas de la [autoevaluación](AUTOEVALUACION.md).

Recuerda el estado real: las clases de este bloque son fichas por desarrollar y esta guía no ha tenido revisión humana independiente. El bloque no debe darse por completo hasta que las clases estén redactadas, comprobadas con código y revisadas.

## Referencias

- Luce, R. D., *Individual Choice Behavior: A Theoretical Analysis* (1959): obra clásica sobre el axioma de elección que da origen a los modelos logit de elección. Consulta en línea no verificada de la edición.
- Plackett, R. L., «The Analysis of Permutations», *Journal of the Royal Statistical Society, Series C* (1975): artículo que formaliza el modelo de órdenes por elecciones sucesivas. Consulta en línea no verificada.
- Bradley, R. A. y Terry, M. E., «Rank Analysis of Incomplete Block Designs: I. The Method of Paired Comparisons», *Biometrika* (1952): origen del modelo de comparación por pares. Consulta en línea no verificada.
- McFadden, D., «Conditional Logit Analysis of Qualitative Choice Behavior» (1974): desarrolla el logit condicional. Consulta en línea no verificada de la publicación concreta.
- Brier, G. W., «Verification of Forecasts Expressed in Terms of Probability», *Monthly Weather Review* (1950): origen de la puntuación que lleva su nombre. Consulta en línea no verificada.
- Gneiting, T. y Raftery, A. E., «Strictly Proper Scoring Rules, Prediction, and Estimation», *Journal of the American Statistical Association* (2007): revisión de las reglas de puntuación propias. Consulta en línea no verificada.
- Cox, D. R., «Regression Models and Life-Tables», *Journal of the Royal Statistical Society, Series B* (1972): base de los modelos de supervivencia con covariables. Consulta en línea no verificada.
- Benter, W., informe sobre sistemas informáticos de pronóstico hípico (década de 1990): caso de estudio citado en la literatura; su contenido, fecha y publicación exactos deben verificarse con la fuente primaria. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B52 Datos hípicos](../B52/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B54 Mercados hípicos →](../B54/README.md)**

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
