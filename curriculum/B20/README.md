<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 20 — Distribuciones continuas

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

**[← B19 Distribuciones discretas](../B19/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B21 Estadística descriptiva →](../B21/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 20 — Distribuciones continuas](../../assets/diagramas/bloques/B20.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Hasta ahora, en el programa, las variables aleatorias que hemos visto contaban cosas: cuántas caras salen, cuántos clientes llegan, cuántos aciertos hay en diez intentos. Sus valores se pueden listar uno por uno. Este bloque cambia de mundo. Aquí las variables miden: cuánto tarda una pieza en fallar, qué estatura tiene una persona elegida al azar, qué fracción de una población piensa algo, cuánto cae una acción en un día malo. Esos valores no se pueden listar, porque entre dos cualesquiera siempre cabe un tercero.

Ese salto trae una sorpresa que conviene decir pronto. En una variable continua, la probabilidad de que salga un valor exacto es cero. No es una exageración: es lo que ocurre cuando repartes una cantidad fija de probabilidad entre infinitos puntos. Lo que sí tiene probabilidad es un intervalo. Para describir cómo se reparte esa probabilidad se usa una herramienta nueva, la densidad. La densidad no es una probabilidad. Es una altura, y la probabilidad de un intervalo es el área que queda debajo de esa altura.

Una vez entendida la densidad, el bloque recorre un catálogo de familias de distribuciones. Cada familia es un molde con uno o dos mandos, llamados parámetros, que permiten ajustar el molde a una situación real. Empezamos por la uniforme, que es el molde más sencillo, y por la normal, que es la más famosa. Seguimos con la exponencial, la gamma, la beta, la lognormal, la Weibull y la Pareto. Después aparecen las que sirven para contrastar y estimar: la t de Student, la chi cuadrado y la F. Más adelante vienen los casos que ponen a prueba las intuiciones, como la Cauchy, que ni siquiera tiene media.

La segunda mitad del bloque se ocupa de las herramientas. Cómo cambiar de escala o de unidades sin perder el hilo. Cómo transformar una densidad cuando se aplica una función a la variable, con el factor llamado jacobiano. Por qué los programas trabajan con logaritmos de densidades. Cómo se ve una normal en varias dimensiones. Cómo se recorta una distribución, cómo se mezclan varias, cómo se modela el tiempo hasta un fallo con la función de riesgo. Cómo se estiman los parámetros con la máxima verosimilitud, cómo se comprueba un ajuste con gráficos cuantil-cuantil, qué significa tener colas pesadas y cómo se fabrican números aleatorios de cualquier ley a partir de una uniforme.

La justificación del bloque, dicha en una frase, es esta: distinguir la densidad de probabilidad, las colas y los parámetros mediante modelos continuos. Densidad, colas y parámetros son las tres palabras que se repetirán en todas las clases. La densidad dice dónde se amontona la probabilidad. Las colas dicen qué pasa en los extremos, donde viven los eventos raros y los riesgos. Los parámetros dicen cómo se ajusta el molde a los datos.

Este documento es una guía de estudio. Explica con calma lo que se estudia en las veintiséis clases, cómo se conectan y qué se espera que domines al final. Usa números reales y comprobados con código. Una advertencia sobre el estado del trabajo: el temario de las veintiséis clases está revisado, pero todavía son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Nada de lo que aquí se describe debe leerse como una clase ya escrita ni revisada por una persona ajena al proyecto.

Y una aclaración de identidad. Esto es un programa de aprendizaje e investigación. Los casos son ficticios y los datos son sintéticos. Nada de este bloque es una recomendación de apuesta, de inversión ni de predicción de sorteos.

## Por qué está en ese lugar de la ruta

El único prerrequisito de bloque es [B18 — Variables aleatorias](../B18/README.md). Allí se aprende que una variable aleatoria es una regla que asigna un número a cada resultado, que tiene una función de distribución acumulada, una esperanza y una varianza, y que a veces se describe con una función de masa. B20 toma todo eso y lo lleva al terreno continuo. Si en B18 viste la función de masa, aquí verás su hermana, la densidad. Si viste la esperanza como un promedio ponderado, aquí verás que el promedio ponderado se convierte en una integral.

Es útil comparar con [B19 — Distribuciones discretas](../B19/README.md), aunque no sea prerrequisito formal. Allí se estudian la binomial, la de Poisson y otras que cuentan. Muchas de las distribuciones de este bloque son sus parientes continuos: la exponencial es la versión continua de «esperar al primer éxito», la gamma es la versión continua de «esperar al éxito número n», y la normal aparece como límite de sumas de muchos ensayos. Quien haya pasado por B19 reconocerá esas parejas con más facilidad. Aun así, el bloque se puede seguir sin él, siempre que B18 esté firme.

Después de este bloque, el programa entra en la estadística. [B21 — Estadística descriptiva](../B21/README.md) resume datos con medias, medianas y gráficos, y usa de continuo la idea de histograma como aproximación de una densidad. Más adelante, la inferencia, los intervalos de confianza y los contrastes de hipótesis dependen de que la normal, la t, la chi cuadrado y la F ya sean conocidas. Es decir, B20 es la caja de herramientas que luego se usa en casi todo.

Hay una razón de método para colocarlo aquí. El programa quiere que aprendas a desconfiar con inteligencia de un modelo. Y el error más típico de un modelo continuo no está en el centro, sino en la cola. Usar una normal donde los datos tienen colas pesadas es la manera más habitual de subestimar el riesgo. Por eso el bloque insiste tanto en las colas, los cuantiles extremos y los gráficos de comparación. Es mejor aprender esa lección con datos ficticios y sin consecuencias que con dinero o con decisiones reales.

## Antes de empezar

Necesitas estas ideas de B18: variable aleatoria, función de distribución acumulada, esperanza y varianza. Necesitas también un poco de cálculo, y aquí conviene ser honestos sobre cuánto. Hace falta saber qué es una integral como área bajo una curva. Hace falta saber derivar funciones sencillas, como una potencia o una exponencial. No hace falta resolver integrales difíciles a mano; casi todas las que aparecen se dan hechas o se comprueban con código.

Tres hábitos te ayudarán desde el primer día. El primero es dibujar. Una densidad es una forma, y verla vale más que leer su fórmula. El segundo es preguntarte siempre «¿en qué unidades está esto?». Una densidad tiene unidades de probabilidad por unidad de la variable, y ese detalle evita muchos errores. El tercero es comprobar con simulación: generar miles de valores con Python y ver si la frecuencia observada se parece a lo que predice la fórmula.

Sobre Python. Se usa solo como cuaderno de comprobación. Las ejecuciones de este documento usaron únicamente la biblioteca estándar: el módulo de matemáticas, el generador de números aleatorios y el de estadística básica. Si tienes una biblioteca científica instalada, tendrás funciones ya hechas para cada familia, pero no son imprescindibles. Un fragmento breve sirve para fijar la idea. La probabilidad de que una normal estándar quede entre menos uno y uno se puede obtener con la función de error del módulo de matemáticas:

```python
from math import erf, sqrt
Phi = lambda z: 0.5 * (1 + erf(z / sqrt(2)))
print(Phi(1) - Phi(-1))   # 0.6826894921370859
```

Una nota de notación. En el texto, los números llevan coma decimal, como es costumbre en español; en el código, punto. La letra X mayúscula nombra la variable aleatoria y la x minúscula, un valor concreto. La función de densidad se escribe f de x y la acumulada, F de x. La letra griega mu es la media, sigma es la desviación típica, lambda es una tasa y pi, cuando aparece como constante, vale aproximadamente 3,14159. Cada símbolo nuevo se explica la primera vez que aparece, y el glosario final reúne los términos con su equivalente en inglés, útil para leer fuentes en ese idioma.

Por último, una cuestión de ánimo. Este bloque tiene fama de ser «el de las fórmulas». No lo es. Las fórmulas son etiquetas de formas. Quien aprende las formas, sus parentescos y sus colas, puede reconstruir la mitad de las fórmulas cuando las necesita. Si una fórmula no te convence, es buena señal: significa que pides la razón que la sostiene.

## Mapa del bloque

El bloque tiene veintiséis clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases dedicadas a las familias básicas: uniforme, normal, exponencial, gamma, beta, lognormal, Weibull, Pareto, Student y chi cuadrado. La segunda, llamada profundización y transferencia, reúne dieciséis clases. Las primeras seis son herramientas de manejo (escala, transformación, logaritmos, normal multivariante, F y Cauchy), y las siguientes añaden otras familias y técnicas de modelado: logística, triangular, truncadas, mezclas, supervivencia, cuantiles extremos, máxima verosimilitud, gráficos Q-Q, colas pesadas y simulación inversa.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  D[Densidad y acumulada] --> U[Uniforme]
  D --> N[Normal]
  D --> E[Exponencial]
  E --> G[Gamma]
  E --> W[Weibull]
  G --> X[Chi cuadrado]
  N --> X
  N --> LN[Lognormal]
  N --> T[Student]
  X --> T
  X --> F[Distribución F]
  T --> CA[Cauchy]
  U --> B[Beta]
  U --> SI[Simulación inversa]
  D --> ES[Escala y localización]
  ES --> JA[Jacobiano]
  JA --> LD[Logaritmos de densidad]
  LD --> MV[Máxima verosimilitud]
  MV --> QQ[Gráficos Q-Q]
  N --> NM[Normal multivariante]
  N --> MG[Mezclas gaussianas]
  N --> TR[Truncadas]
  W --> SU[Supervivencia y hazard]
  P[Pareto] --> CP[Colas pesadas]
  CA --> CP
  CP --> CE[Cuantiles extremos]
```

Léelo como un árbol genealógico. Arriba está la idea de densidad, de la que sale todo. De ahí cuelgan tres ramas grandes. La de los tiempos de espera, con la exponencial, la gamma y la Weibull. La de las campanas y su descendencia, con la normal, la chi cuadrado, la t y la F. Y la de las colas pesadas, con la Pareto y la Cauchy. Las herramientas (escala, jacobiano, logaritmos, verosimilitud, Q-Q, simulación) cruzan todas las ramas.

La primera figura resume esos parentescos de otra manera, con las familias como cajas y sus relaciones como flechas rotuladas.

![Mapa de parentesco entre las distribuciones continuas del bloque](../../assets/diagrams/B20/01-parentesco-de-familias.svg)

Fíjate en las relaciones de la figura, porque ahorran memoria. De la uniforme sale cualquier otra ley por transformación inversa. Sumar exponenciales da una gamma. La chi cuadrado es una suma de cuadrados de normales. La t de Student es una normal dividida entre la raíz de una chi cuadrado ajustada, y con un solo grado de libertad coincide con la Cauchy. La lognormal es la exponencial de una normal. La F es un cociente de dos chi cuadrado. Con ese puñado de relaciones, doce o trece fórmulas se reducen a tres o cuatro ideas.

Hay un detalle de numeración que conviene aclarar. Los identificadores del núcleo conceptual avanzan de dos en dos (C01, C03, C05 y así hasta C19), mientras que los de la profundización avanzan de uno en uno desde C21 hasta C36. Es una herencia del programa y no indica orden de dificultad. Lo que manda es la secuencia de estudio, que es la que sigue la tabla de clases.

La segunda figura se centra en lo que da título a este bloque cuando se mira con atención: las colas.

![Densidad normal frente a Cauchy y colas en escala logarítmica](../../assets/diagrams/B20/02-colas-normal-exponencial-pareto.svg)

A la izquierda se ven dos densidades de aspecto parecido: una normal y una Cauchy. En el centro, la Cauchy es algo más baja (su pico vale 0,318 frente a 0,399), pero en los extremos queda por encima. A la derecha se mide la probabilidad de superar un valor, en escala logarítmica, para tres leyes de colas distintas. En esa escala, la normal desciende en picado, y por eso su línea llega al suelo del gráfico antes de x igual a 8; la exponencial baja en línea recta; y una Pareto desplazada baja tan despacio que casi parece plana. Eso es lo que significa «cola pesada»: los eventos extremos son raros, pero no tan raros como una campana haría creer.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B20-C01 — Uniforme](B20-C01.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C03 — Normal](B20-C03.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C05 — Exponencial](B20-C05.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C07 — Gamma](B20-C07.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C09 — Beta](B20-C09.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C11 — Lognormal](B20-C11.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C13 — Weibull](B20-C13.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C15 — Pareto](B20-C15.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C17 — Student](B20-C17.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C19 — Chi cuadrado](B20-C19.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C21 — Cambio de escala y localización](B20-C21.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C22 — Transformación de densidades con Jacobiano](B20-C22.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C23 — Logaritmos de densidad](B20-C23.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C24 — Normal multivariante](B20-C24.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C25 — Distribución F](B20-C25.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C26 — Distribución Cauchy](B20-C26.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C27 — Distribución logística](B20-C27.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C28 — Distribución triangular](B20-C28.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C29 — Distribuciones truncadas](B20-C29.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C30 — Mezclas gaussianas](B20-C30.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C31 — Modelos de supervivencia y hazard](B20-C31.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C32 — Cuantiles y percentiles extremos](B20-C32.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C33 — Métodos de ajuste por máxima verosimilitud](B20-C33.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C34 — Comparación de familias con gráficos Q-Q](B20-C34.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C35 — Momentos y colas pesadas](B20-C35.md) | 📝 ficha (por desarrollar) | B18 |
| [B20-C36 — Simulación por transformación inversa](B20-C36.md) | 📝 ficha (por desarrollar) | B18 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que sigue es, por tanto, el temario revisado explicado en lenguaje llano, no el texto final de las clases.

### B20-C01 — Uniforme

La pregunta de esta clase es cómo se describe «no sé nada, todos los valores de un tramo son igual de plausibles». La uniforme en el tramo de a hasta b tiene una densidad plana, con altura uno dividido entre la longitud b menos a. Como el área total debe ser uno, esa altura se deduce sola. La probabilidad de un subtramo es su longitud relativa.

Un ejemplo breve: una persona llega al azar a una parada en la que pasa un autobús cada diez minutos. Su espera es uniforme entre cero y diez. La probabilidad de esperar entre dos y cinco minutos es tres décimos, y la espera media es cinco. Lo que suele costar es aceptar que la densidad vale lo mismo en todos los puntos y que aun así cada punto tiene probabilidad cero. Conecta con Beta, que es una uniforme flexible, y con Simulación por transformación inversa, donde la uniforme entre cero y uno es la materia prima.

### B20-C03 — Normal

Aquí se estudia la campana: la distribución que describe cantidades que son la suma de muchos pequeños efectos independientes. La normal tiene dos parámetros. La media mu marca el centro y la desviación típica sigma marca la anchura. La regla práctica dice que cerca del sesenta y ocho por ciento de la probabilidad queda a una desviación del centro, cerca del noventa y cinco por ciento a dos y cerca del noventa y nueve coma siete a tres.

Un ejemplo breve: si las estaturas ficticias de un grupo siguen una normal de media 170 y desviación 7, medir más de 180 equivale a estar a 1,43 desviaciones por encima, y eso ocurre en torno al 7,7 por ciento. Lo que más cuesta es el paso de estandarizar, restando la media y dividiendo entre sigma, y distinguir entre la densidad y la probabilidad. Conecta con casi todo el bloque: Lognormal, Student, Chi cuadrado, Normal multivariante y Mezclas gaussianas nacen de ella.

### B20-C05 — Exponencial

La pregunta es cuánto se espera hasta que ocurra algo cuando el suceso no «envejece». La exponencial tiene un solo parámetro, la tasa lambda, que cuenta sucesos por unidad de tiempo. Su media es uno dividido entre lambda. Su rasgo más llamativo es la falta de memoria: haber esperado ya dos minutos no cambia lo que falta por esperar.

Un ejemplo breve: si llegan, en promedio, medio aviso por minuto, la espera media es de dos minutos y la probabilidad de esperar más de tres es la exponencial de menos uno coma cinco, es decir, unos 22 de cada 100 casos. Lo que suele costar es confundir la tasa con la media, que son inversas una de la otra. Conecta con la distribución de Poisson de B19, que cuenta los sucesos mientras la exponencial mide los tiempos entre ellos, y con Gamma y Weibull, que la generalizan.

### B20-C07 — Gamma

Esta clase responde a una pregunta natural después de la exponencial: ¿cuánto hay que esperar hasta que ocurran varios sucesos? La respuesta es una gamma. Tiene un parámetro de forma, que es el número de sucesos cuando es entero, y un parámetro de tasa, que es el mismo lambda de la exponencial. La suma de n exponenciales independientes con la misma tasa es una gamma de forma n.

Un ejemplo breve: con una tasa de medio aviso por minuto, esperar tres avisos lleva seis minutos de media y la varianza es doce. La probabilidad de que lleve más de seis minutos es de 42 por ciento aproximadamente, bastante mayor que la mitad que haría pensar la intuición de «la media es el centro». Lo que cuesta es que la gamma es asimétrica, con cola a la derecha, y que existen dos convenciones para el segundo parámetro, la tasa y la escala. Conecta con Chi cuadrado, que es un caso especial, y con Beta, a través del cociente de gammas.

### B20-C09 — Beta

La pregunta es cómo describir una cantidad que vive entre cero y uno: una proporción, un porcentaje de éxito, una probabilidad desconocida. La beta tiene dos parámetros positivos, a y b, que mueven la forma. Con a y b iguales a uno es la uniforme. Con a mayor que b, la masa se carga hacia el uno; con a menor, hacia el cero.

Un ejemplo breve: la beta con a igual a tres y b igual a dos tiene media 0,6 y varianza 0,04. La probabilidad de que la proporción sea menor que 0,5 es de 0,3125, que se calcula a mano porque la densidad es un polinomio. Lo que cuesta es la interpretación de los parámetros: no son «éxitos y fracasos» sin más, aunque se parezcan. Conecta con Uniforme, con la binomial de B19 y con Distribuciones truncadas, porque restringe una variable a un intervalo.

### B20-C11 — Lognormal

Se estudia aquí qué ocurre cuando los efectos no se suman, sino que se multiplican. Una variable es lognormal si su logaritmo es normal. Por eso toma solo valores positivos y tiene cola larga a la derecha. Sus parámetros, mu y sigma, son la media y la desviación del logaritmo, no de la variable misma, y ese es el principal motivo de confusión.

Un ejemplo breve: con mu igual a cero y sigma igual a uno, la mediana es uno, pero la media es la raíz de e, unos 1,65, y la moda es 0,37. Tres «centros» distintos para una misma ley. La probabilidad de superar e al cuadrado, unos 7,39, es la misma que la de que una normal estándar supere dos, es decir, 2,3 por ciento. Conecta con Normal, con Cambio de variables con Jacobiano y con Momentos y colas pesadas, porque sus colas son más pesadas que las de una normal.

### B20-C13 — Weibull

La pregunta es cómo modelar el tiempo hasta un fallo cuando el riesgo cambia con la edad. La Weibull tiene un parámetro de escala y uno de forma. Si la forma es uno, es una exponencial. Si es menor que uno, el riesgo baja con el tiempo, como en objetos que fallan al principio y luego duran. Si es mayor que uno, el riesgo sube, como en el desgaste.

Un ejemplo breve: con forma dos y escala diez, la probabilidad de sobrevivir hasta el tiempo diez es la exponencial de menos uno, 0,368, y la tasa instantánea de fallo pasa de 0,1 en el tiempo cinco a 0,2 en el diez. Lo que cuesta es leer la forma como «cuánto envejece» el sistema. Conecta con Exponencial, con Supervivencia y hazard y con Simulación inversa, porque su cuantil se escribe en forma cerrada.

### B20-C15 — Pareto

Esta clase introduce las colas de potencia. En la Pareto, la probabilidad de superar un valor x decrece como x elevado a menos alfa, y no como una exponencial. Por eso los valores enormes, aunque raros, aparecen con una frecuencia que una campana consideraría imposible. El parámetro alfa manda: cuanto menor es, más pesada es la cola.

Un ejemplo breve: con valor mínimo uno y alfa igual a dos, la probabilidad de superar diez es de uno por ciento y la de superar cien es de 0,01 por ciento, solo cien veces menos aunque el umbral sea diez veces mayor. La media es dos. Con alfa menor o igual que uno la media ni siquiera existe. Lo que cuesta es aceptar que un parámetro pueda hacer desaparecer un momento. Conecta con Cauchy, con Momentos y colas pesadas y con Cuantiles y percentiles extremos.

### B20-C17 — Student

La pregunta es qué distribución sigue una media muestral cuando la desviación típica no se conoce y hay que estimarla con los mismos datos. La respuesta es la t de Student. Se parece a la normal, con forma de campana simétrica, pero con colas más pesadas. Un parámetro, los grados de libertad, controla cuánto: con pocos grados las colas son gruesas y con muchos la t se confunde con la normal.

Un ejemplo breve: con cinco grados de libertad la varianza es cinco tercios, 1,67, frente a uno de la normal; con diez baja a 1,25. Con un solo grado es la Cauchy. Lo que cuesta es entender qué son los grados de libertad, que no son un conteo de datos sin más. Conecta con Chi cuadrado, porque la t se construye con ella en el denominador, con Cauchy y con la inferencia que viene en bloques posteriores.

### B20-C19 — Chi cuadrado

Aquí se estudia la distribución de una suma de cuadrados de normales estándar independientes. El número de sumandos son los grados de libertad. Siempre toma valores positivos y es asimétrica hacia la derecha. Es un caso especial de la gamma, y por eso comparte con ella la elegancia de las fórmulas.

Un ejemplo breve: con un grado de libertad, superar 3,841 tiene probabilidad 0,05, porque equivale a que una normal estándar quede fuera del intervalo de menos 1,96 a 1,96. Con dos grados, el umbral para 0,05 es 5,991. Lo que cuesta es ver por qué elevar al cuadrado cambia la forma de la ley. Conecta con Normal, Gamma, Student y F, y es la base de los contrastes de bondad de ajuste que verás más adelante.

### B20-C21 — Cambio de escala y localización

La pregunta es qué le pasa a una distribución cuando cambias de unidades o desplazas el origen: de centímetros a metros, de grados Celsius a Fahrenheit. Si Y es a por X más b, con a positivo, la media se transforma igual que la variable, la desviación se multiplica por a y la densidad se estira y se desplaza, con un factor uno dividido entre a para que el área siga valiendo uno.

Un ejemplo breve: si una uniforme entre cero y uno se convierte en dos veces X más tres, queda uniforme entre tres y cinco, con altura un medio. Lo que cuesta es olvidar ese factor de la altura. Conecta con Normal y Uniforme, que se estandarizan así, con Transformación con Jacobiano, que es su generalización, y con las familias de localización y escala como la logística y la Cauchy.

### B20-C22 — Transformación de densidades con Jacobiano

Esta clase responde a «si conozco la densidad de X, ¿cuál es la de una función de X?». La regla, para una función estrictamente creciente o decreciente, es que la nueva densidad en y es la antigua evaluada en la preimagen, multiplicada por el valor absoluto de la derivada de la preimagen. Ese factor es el jacobiano. Mide cuánto se estira o se comprime el eje en cada punto.

Un ejemplo breve: si X es normal estándar y se define Y como e elevado a X, la densidad de Y en y es la normal evaluada en el logaritmo de y, dividida entre y. Eso es la lognormal. Lo que cuesta es no olvidar el valor absoluto ni dividir entre el factor equivocado. Conecta con Cambio de escala, con Lognormal, con Chi cuadrado y con Logaritmos de densidad.

### B20-C23 — Logaritmos de densidad

La pregunta es por qué los programas casi nunca multiplican densidades, sino que suman sus logaritmos. Porque el producto de cientos de números pequeños se vuelve cero en un ordenador, mientras que la suma de sus logaritmos se mantiene en un rango manejable. Además, el logaritmo convierte potencias y exponenciales en productos y sumas, lo que simplifica los cálculos.

Un ejemplo breve: el logaritmo de la densidad normal estándar en x igual a uno es menos 1,419. Si tienes mil datos, cada uno con densidad cercana a 0,2, el producto sería del orden de diez elevado a menos setecientos, que un ordenador de doble precisión redondea a cero, mientras que la suma de logaritmos, unos menos mil seiscientos, se guarda sin problema. Lo que cuesta es recordar que una densidad puede ser mayor que uno y que su logaritmo sea positivo. Conecta con Jacobiano y con Máxima verosimilitud.

### B20-C24 — Normal multivariante

La pregunta es cómo se describen varias variables normales a la vez, con sus dependencias. Se necesita un vector de medias y una matriz de covarianzas, que reúne las varianzas en la diagonal y las covarianzas fuera de ella. Una propiedad notable es que cualquier combinación lineal de variables conjuntamente normales es normal, y que, en este caso especial, correlación cero equivale a independencia.

Un ejemplo breve: con dos variables de varianza uno y correlación 0,6, la suma tiene varianza 3,2, y condicionada a que la primera valga x, la segunda sigue siendo normal con media 0,6 por x y varianza 0,64. Lo que cuesta es visualizar las elipses de densidad constante y recordar que «correlación cero implica independencia» solo vale aquí, no en general. Conecta con Normal, con Covarianza y correlación de bloques anteriores y con Mezclas gaussianas.

### B20-C25 — Distribución F

La pregunta es cómo comparar dos variabilidades. La F es el cociente de dos chi cuadrado, cada una dividida entre sus grados de libertad. Tiene, por tanto, dos parámetros, uno para el numerador y otro para el denominador. Es positiva, asimétrica y, cuando el denominador tiene muchos grados de libertad, su media se acerca a uno.

Un ejemplo breve: con diez grados de libertad en el denominador, la media de la F es diez entre ocho, es decir, 1,25, aunque el cociente de dos varianzas iguales «debería» valer uno. Es un efecto de que el denominador fluctúa. Lo que cuesta es el orden de los grados de libertad, porque intercambiarlos da otra distribución. Conecta con Chi cuadrado, con Student, ya que el cuadrado de una t es una F con un grado en el numerador, y con el análisis de la varianza de bloques posteriores.

### B20-C26 — Distribución Cauchy

Esta clase es un contraejemplo instructivo. La Cauchy tiene forma de campana, pero sus colas son tan pesadas que no tiene media ni varianza. Sus parámetros no son media y desviación, sino un centro, que es la mediana, y una escala, que es la mitad del rango entre los cuartiles. Es la t de Student con un grado de libertad.

Un ejemplo breve: la probabilidad de que una Cauchy estándar supere diez es 0,0317, unas 3 de cada 100, mientras que en una normal estándar sería menor que diez elevado a menos veintitrés. Si promedias muestras de una Cauchy, el promedio no se estabiliza: el de cien mil datos es tan errático como el de uno solo. Lo que cuesta es aceptar que la ley de los grandes números pueda fallar. Conecta con Student, Pareto y Momentos y colas pesadas.

### B20-C27 — Distribución logística

La pregunta es qué hay de nuevo en una campana cuyas colas son algo más pesadas que las de la normal y cuya acumulada tiene una forma sencilla. La logística tiene acumulada uno dividido entre uno más e elevado a menos x, con parámetros de localización y escala. Su acumulada tiene forma de S y se puede invertir a mano, lo que facilita simular y ajustar.

Un ejemplo breve: en la logística estándar, la probabilidad de quedar por debajo de dos es 0,881, y la desviación típica es pi entre la raíz de tres, unos 1,81. Lo que cuesta es compararla con la normal sin creer que son lo mismo: se parecen en el centro y se separan en las colas. Conecta con Normal, con Cambio de escala y con la regresión logística de bloques posteriores, donde la función S aparece como modelo de probabilidad.

### B20-C28 — Distribución triangular

La pregunta es cómo modelar una cantidad de la que solo se conoce un mínimo, un máximo y un valor más probable. La triangular tiene esos tres parámetros y una densidad en forma de tejado. Es útil cuando faltan datos y se recurre al juicio de personas expertas.

Un ejemplo breve: con mínimo cero, moda dos y máximo seis, la media es la suma de los tres divididos entre tres, 2,67, la varianza es 1,56 y la probabilidad de quedar por debajo de la moda es un tercio. Lo que cuesta es notar que la media no coincide con la moda cuando la forma es asimétrica. Conecta con Uniforme, de la que es una generalización, y con Distribuciones truncadas. Es un modelo de apoyo para simulaciones sencillas, no una ley que la naturaleza produzca por sí sola.

### B20-C29 — Distribuciones truncadas

La pregunta es qué ocurre si solo observamos la variable dentro de un tramo, o si sabemos que está dentro de él. La densidad truncada es la original restringida al tramo y reescalada, dividiendo entre la probabilidad de ese tramo, para que el área vuelva a valer uno. Truncar cambia la media y reduce la varianza.

Un ejemplo breve: una normal estándar truncada a valores positivos tiene media 0,798 y varianza 0,363, bastante menor que uno. Si se trunca a valores mayores que uno, la media sube a 1,525. Lo que cuesta es distinguir truncar de censurar: en lo truncado el dato fuera del tramo no existe; en lo censurado se sabe que existe, pero no su valor. Conecta con Normal, Beta, Supervivencia (los datos censurados) y Máxima verosimilitud.

### B20-C30 — Mezclas gaussianas

La pregunta es cómo describir datos que provienen de varios grupos mezclados. Una mezcla gaussiana es un promedio ponderado de varias normales. Con ella se pueden producir densidades con dos picos, asimetrías o colas más pesadas que las de cualquier normal individual.

Un ejemplo breve: una mezcla a partes iguales de una normal de media cero y otra de media cuatro, ambas con varianza uno, tiene media dos y varianza cinco, porque a la varianza dentro de cada grupo se suma la varianza entre grupos. Lo que cuesta es no confundir una mezcla con una suma: sumar variables normales da otra normal, y mezclar densidades no. Conecta con Normal multivariante, con Máxima verosimilitud y con la agrupación de datos en bloques de aprendizaje automático.

### B20-C31 — Modelos de supervivencia y hazard

La pregunta es cómo hablar del tiempo hasta un suceso cuando algunos casos aún no han ocurrido. La función de supervivencia es la probabilidad de superar un tiempo t. La función de riesgo o hazard es la tasa instantánea de fallo entre quienes han sobrevivido hasta t. Las dos se obtienen una de la otra y de la densidad.

Un ejemplo breve: en la exponencial el riesgo es constante e igual a lambda; en la Weibull de forma dos crece en línea recta con el tiempo. Lo que cuesta es entender que el riesgo no es una probabilidad sino una tasa, y que los datos censurados, aquellos en que el suceso aún no ocurre al terminar el estudio, no se pueden descartar sin sesgar. Conecta con Exponencial, Weibull, Truncadas y Máxima verosimilitud.

### B20-C32 — Cuantiles y percentiles extremos

La pregunta es qué valor deja una proporción dada de la probabilidad por debajo. El cuantil es la inversa de la acumulada. Los extremos, como el percentil noventa y nueve, importan porque marcan umbrales de riesgo: cuánto hay que aguantar para cubrir casi todos los casos.

Un ejemplo breve: con tasa 0,5, el percentil noventa y nueve de una exponencial es 9,21, mientras que la mediana es solo 1,39. Para una Weibull de forma dos y escala diez son 21,5 y 8,3. Lo que cuesta es que los cuantiles extremos se estiman mal con pocos datos y que dependen mucho de la forma de la cola que se suponga. Conecta con Pareto, Cauchy, Colas pesadas y Gráficos Q-Q.

### B20-C33 — Métodos de ajuste por máxima verosimilitud

La pregunta es cómo elegir los parámetros de una familia a partir de datos. La verosimilitud es la densidad evaluada en los datos observados, vista como función de los parámetros. El método de máxima verosimilitud escoge los parámetros que la hacen mayor. En la práctica se maximiza su logaritmo.

Un ejemplo breve: con tiempos de espera dos, tres y cinco, la estimación de la tasa de una exponencial es tres entre diez, 0,3, es decir, uno dividido entre la media. Con datos cuatro, seis y ocho de una normal, la estimación de la varianza es 2,67 si se divide entre n, y 4 si se divide entre n menos uno. Lo que cuesta es que máxima verosimilitud no garantiza ausencia de sesgo. Conecta con Logaritmos de densidad, Truncadas, Mezclas y Gráficos Q-Q.

### B20-C34 — Comparación de familias con gráficos Q-Q

La pregunta es cómo saber si unos datos se parecen a una familia sin depender solo de una prueba numérica. Un gráfico cuantil-cuantil coloca en un eje los cuantiles de los datos y en el otro los de la ley propuesta. Si encajan, los puntos caen sobre una recta. Las desviaciones de la recta tienen forma reconocible: curvas en los extremos delatan colas pesadas o ligeras.

Un ejemplo breve: unos datos exponenciales dibujados contra una normal forman una curva en forma de J, por su asimetría, y los de una Cauchy muestran extremos que se disparan hacia arriba y hacia abajo. Lo que cuesta es leer el gráfico sin ver patrones donde solo hay ruido con pocos puntos. Conecta con Cuantiles extremos, Colas pesadas, Máxima verosimilitud y el análisis exploratorio de B21.

### B20-C35 — Momentos y colas pesadas

La pregunta es cuántos momentos, es decir, promedios de potencias de la variable, existen. Una cola es pesada cuando decrece más despacio que una exponencial. En esos casos, algunos momentos son infinitos o no existen, y los resúmenes habituales dejan de ser fiables.

Un ejemplo breve: en una Pareto con valor mínimo uno y alfa igual a tres, la media es 1,5 y la varianza es 0,75; con alfa igual a dos, la media existe, pero la varianza no. La t de Student con dos grados de libertad tiene media y no tiene varianza. Lo que cuesta es renunciar a la tranquilidad de «la media muestral siempre converge». Conecta con Pareto, Cauchy, Student, Lognormal y Cuantiles extremos.

### B20-C36 — Simulación por transformación inversa

La pregunta final es cómo producir, con un ordenador, números aleatorios de la ley que se quiera. La idea es sencilla: si U es uniforme entre cero y uno y F es la acumulada de la ley deseada, entonces la inversa de F evaluada en U tiene exactamente esa ley. Sirve cuando la inversa se puede escribir.

Un ejemplo breve: para una exponencial de tasa lambda, X es menos el logaritmo de uno menos U, dividido entre lambda. En una simulación de cien mil valores con tasa 0,5, la media salió de 2,009 y la fracción mayor que tres fue de 0,2236, frente a los 2 y 0,2231 teóricos. Lo que cuesta es que no todas las acumuladas tienen inversa explícita, como la normal, y entonces se usan aproximaciones o otros métodos. Conecta con Uniforme, Weibull, Logística, Cauchy, y con Cuantiles.

## Conceptos clave paso a paso

### De la masa a la densidad

En una variable discreta, cada valor tiene una probabilidad y la suma de todas vale uno. En una continua, esa idea se rompe: hay demasiados valores, y cada uno por separado tiene probabilidad cero. La salida es cambiar de pregunta. En vez de «¿cuál es la probabilidad de este valor?», se pregunta «¿cuánta probabilidad hay por unidad de longitud cerca de este valor?». Esa cantidad es la densidad.

Una analogía ayuda. Piensa en una barra de metal con masa total de un kilo. Ningún punto de la barra pesa algo, pero un trozo sí. La densidad de la barra, en gramos por centímetro, dice cuánta masa hay por tramo. La probabilidad de un intervalo es la masa de ese trozo: el área bajo la densidad entre sus extremos. El límite de la analogía está en las unidades. La densidad de probabilidad puede ser mayor que uno, porque es una altura y no un reparto. Lo que no puede superar uno es el área total.

La densidad se escribe f de x. Cumple dos reglas. Nunca es negativa, y el área total bajo ella es uno. La función de distribución acumulada, F de x, da la probabilidad de quedar por debajo de x, y es el área acumulada desde el extremo izquierdo hasta x. Derivar la acumulada devuelve la densidad. Integrar la densidad devuelve la acumulada. Todo el bloque se apoya en ese par.

### Parámetros: los mandos del molde

Una familia de distribuciones es un molde con mandos. Los mandos son los parámetros. En la normal son la media y la desviación; en la exponencial, la tasa; en la beta, los dos parámetros de forma. Cambiar un parámetro mueve o deforma la curva sin cambiar su especie.

Hay tres tipos de mandos que conviene distinguir. Los de localización desplazan la curva a izquierda o derecha. Los de escala la estiran o la comprimen. Los de forma cambian su aspecto: pasan de simétrica a asimétrica, de una cola ligera a una pesada. La normal tiene localización y escala, pero no forma. La Weibull tiene escala y forma. La Cauchy tiene localización y escala, y su forma es fija pero extrema.

Un error muy habitual es creer que los parámetros siempre coinciden con la media y la desviación. En la normal sí. En la lognormal no: son la media y la desviación del logaritmo. En la gamma y la exponencial, cada fuente usa una convención: tasa o escala. La tasa es el inverso de la escala. Antes de usar una fórmula o una función de un programa, comprueba qué convención emplea.

### Esperanza y varianza como integrales

La esperanza de una variable continua es el promedio de sus valores, ponderado por la densidad. Se calcula multiplicando cada x por la densidad en x y sumando, es decir, integrando. La varianza mide cuánto se alejan los valores de ese promedio, al cuadrado. La desviación típica es su raíz y vuelve a las unidades originales.

Un detalle importante: la integral puede no existir. Si la cola es tan pesada que el área de x por la densidad es infinita, la esperanza no está definida. No es un fallo del cálculo; es una propiedad de la ley. La Cauchy es el ejemplo clásico, y la Pareto con alfa pequeño es otro. Entender cuándo el promedio teórico existe es una de las ideas centrales del bloque.

### Estandarizar: comparar sin unidades

Estandarizar es restar la media y dividir entre la desviación. El resultado es una variable sin unidades, que mide cuántas desviaciones se aleja un valor del centro. Para la normal, esa variable es una normal estándar, con media cero y desviación uno, y todas las probabilidades de la familia se reducen a una sola tabla, o a una sola función.

Si en un examen ficticio la media es 70 y la desviación es 10, una nota de 90 queda dos desviaciones por encima. Una nota de 8,5 en otra escala con media 7 y desviación 1 queda 1,5 desviaciones por encima. Comparar las notas sin estandarizar sería comparar manzanas y peras. Estandarizar tiene su límite: solo da probabilidades correctas si la forma de la distribución es la que se supone.

### Tiempos de espera y falta de memoria

La exponencial es el modelo de espera cuando la probabilidad de que algo ocurra en el próximo instante no depende de cuánto se lleva esperando. Es la única ley continua con esa propiedad. La gamma suma esperas. La Weibull permite que el riesgo suba o baje con el tiempo. Juntas forman la familia de los modelos de duración.

Para pensar con claridad conviene distinguir tres funciones. La densidad dice cuánta probabilidad hay en torno a un tiempo. La supervivencia dice la probabilidad de llegar vivo a ese tiempo. El riesgo dice la tasa de fallo en ese instante, entre quienes llegaron. El riesgo es la densidad dividida entre la supervivencia. Dos sistemas pueden tener la misma densidad parecida y riesgos muy distintos, y es el riesgo lo que informa sobre el envejecimiento.

### Productos frente a sumas

Cuando una cantidad es la suma de muchas contribuciones pequeñas e independientes, su distribución tiende a ser normal. Es la intuición del teorema central del límite, que se desarrolla en bloques posteriores. Cuando una cantidad es el producto de muchos factores positivos, es su logaritmo el que se comporta como suma, y la cantidad misma tiende a ser lognormal.

Esta dualidad explica por qué hay estaturas que parecen normales y patrimonios que parecen lognormales o peor. Un crecimiento por factores sucesivos, como un cinco por ciento aquí y un tres por ciento allá, es multiplicativo. Conviene no abusar de la explicación: es una intuición, no una prueba de que cualquier conjunto de datos reales sea lognormal. Los datos reales exigen ser comprobados con gráficos de ajuste y con juicio.

### Colas: dónde se juega el riesgo

La cola de una distribución es lo que pasa lejos del centro. Se mide con la probabilidad de superar un valor grande, o con la función de supervivencia. Una cola ligera, como la de la normal, baja a una velocidad cuadrática en el exponente. Una cola exponencial baja en línea recta en escala logarítmica. Una cola de potencia, como la de la Pareto, baja tan despacio que los extremos siguen apareciendo.

Hay un dato práctico: con una normal, los valores a más de cinco desviaciones del centro son tan raros que, en la práctica, se ignoran. Con colas pesadas, no. Un análisis de riesgo que use una normal donde los datos tienen cola de potencia subestima sistemáticamente los eventos grandes. No es un matiz teórico. Es la diferencia entre una previsión razonable y una sorpresa.

### Verosimilitud: invertir la pregunta

Una distribución con parámetros dados responde a «¿qué datos son probables?». La verosimilitud invierte la pregunta: con los datos ya observados, ¿qué parámetros los hacen más probables? Se obtiene evaluando la densidad en los datos y mirándola como función de los parámetros. Se maximiza, casi siempre, su logaritmo, porque transforma un producto en una suma y facilita derivar.

Esta inversión es fuente de errores de interpretación. La verosimilitud no es la probabilidad de que los parámetros tomen cierto valor. Es una medida de qué tan bien encajan con los datos. Convertirla en una probabilidad sobre los parámetros exige añadir información previa, y eso se hace en bloques de inferencia bayesiana.

### Simular es invertir una acumulada

La acumulada convierte un valor en una probabilidad entre cero y uno. Su inversa, el cuantil, hace lo contrario. Si sorteas una probabilidad uniforme y la conviertes en un valor con la inversa, obtienes un valor de la ley deseada. Es la transformación inversa, y es la forma más elegante de ver que todas las leyes continuas están emparentadas con la uniforme.

Esta idea tiene una consecuencia práctica. Puedes verificar cualquier modelo continuo simulándolo y comparando con la fórmula. Y tiene una consecuencia conceptual: un generador de números pseudoaleatorios es una simulación, no un oráculo. La IA y la computación cuántica no predicen sorteos genuinamente aleatorios; lo que hacen estos métodos es reproducir las propiedades estadísticas de una ley, no adivinar el siguiente valor de un sorteo.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Todas las situaciones son ficticias.

### Ejemplo 1: estaturas y la campana

Supón que las estaturas de un grupo ficticio siguen una normal de media 170 centímetros y desviación 7. ¿Qué proporción mide más de 180?

Paso 1: estandariza. El valor 180 menos la media 170 es 10, y 10 dividido entre 7 es 1,4286. Esa es la distancia en desviaciones. Paso 2: busca la probabilidad de que una normal estándar supere 1,4286. Vale 0,0766, es decir, unos 7,7 de cada 100. Paso 3: por simetría, la proporción que mide menos de 160 es la misma, 0,0766. Paso 4: la proporción entre 165 y 175 corresponde a estar a menos de 5/7 desviaciones del centro, y es 0,5249, algo más de la mitad.

La estimación previa concuerda: 180 está a poco más de una desviación y media del centro, y la regla del sesenta y ocho, noventa y cinco y noventa y nueve coma siete dice que fuera de una desviación queda el treinta y dos por ciento, repartido por mitades; fuera de 1,43 desviaciones debía quedar bastante menos que el dieciséis por ciento de cada lado, y salió 7,7.

```python
from math import erf, sqrt
Phi = lambda z: 0.5 * (1 + erf(z / sqrt(2)))
z = (180 - 170) / 7
print(round(z, 4), round(1 - Phi(z), 4), round(Phi(5/7) - Phi(-5/7), 4))
# 1.4286 0.0766 0.5249
```

### Ejemplo 2: esperas sin memoria

Los avisos llegan a una tasa de 0,5 por minuto. La espera hasta el siguiente es exponencial. Quiero tres cosas: la probabilidad de esperar más de tres minutos, la probabilidad de esperar más de cinco habiendo ya esperado dos, y la mediana.

Paso 1: la probabilidad de superar un tiempo t es la exponencial de menos lambda por t. Con t igual a tres, el exponente es menos 1,5 y el resultado, 0,2231. Paso 2: la probabilidad condicionada es el cociente de la supervivencia en cinco entre la supervivencia en dos, es decir, la exponencial de menos 2,5 entre la de menos 1. Queda la exponencial de menos 1,5, otra vez 0,2231. Haber esperado ya dos minutos no cambió nada: esa es la falta de memoria. Paso 3: la mediana es el logaritmo de dos dividido entre lambda, 1,3863 minutos. Es menor que la media de 2 minutos, lo que confirma la asimetría.

Una simulación lo corrobora. Con cien mil valores generados por transformación inversa, la media salió de 2,009 y la fracción mayor que tres, de 0,2236.

```python
import random
from math import exp, log
lam = 0.5
print(round(exp(-lam*3), 4), round(exp(-lam*5)/exp(-lam*2), 4), round(log(2)/lam, 4))
random.seed(20)
xs = [-log(1 - random.random()) / lam for _ in range(100000)]
print(round(sum(xs)/len(xs), 3), round(sum(x > 3 for x in xs)/len(xs), 4))
# 0.2231 0.2231 1.3863
# 2.009 0.2236
```

### Ejemplo 3: sumar esperas con una gamma

Quiero la probabilidad de que tres avisos consecutivos, a tasa 0,5, tarden más de seis minutos en total.

Paso 1: la suma de tres exponenciales es una gamma de forma tres y tasa 0,5, con media 6 y varianza 12. Paso 2: para formas enteras, la probabilidad de superar t es la exponencial de menos lambda por t, multiplicada por la suma de los términos de uno hasta la potencia de lambda por t elevada a n menos uno, divididas por sus factoriales. Aquí lambda por t es 3 y la suma es uno más tres más 4,5, es decir, 8,5. Paso 3: la exponencial de menos tres vale 0,0498, y 0,0498 por 8,5 da 0,4232.

El resultado supera con claridad al valor intuitivo, que sería un medio para el tiempo medio. La asimetría hacia la derecha empuja la media por encima de la mediana. Una simulación sumando tres exponenciales lo confirma: la media fue 5,994 y la fracción mayor que seis, 0,4226.

```python
from math import exp
x = 0.5 * 6
print(round(exp(-x) * (1 + x + x*x/2), 4))   # 0.4232
```

### Ejemplo 4: riesgo creciente en una Weibull

Una pieza ficticia dura un tiempo Weibull con forma dos y escala diez. ¿Cuál es la probabilidad de que sobreviva cinco unidades de tiempo, o diez? ¿Cómo cambia su riesgo? ¿Qué tiempo supera el uno por ciento más largo?

Paso 1: la supervivencia es la exponencial de menos el cociente t entre escala, elevado a la forma. En cinco da la exponencial de menos 0,25, que vale 0,7788. En diez da la exponencial de menos uno, 0,3679. Paso 2: el riesgo es forma entre escala por t entre escala elevado a forma menos uno. Con forma dos, vale 0,2 por t entre diez. En cinco es 0,1 y en quince es 0,3: crece en línea recta, es decir, la pieza envejece. Paso 3: la mediana es diez por la raíz del logaritmo de dos, 8,326. Paso 4: el valor que solo el uno por ciento supera es diez por la raíz del logaritmo de cien, 21,46.

Compara con una exponencial de riesgo constante 0,1: la probabilidad de sobrevivir diez sería también la exponencial de menos uno, pero la de sobrevivir veinte sería 0,135 frente a 0,018 de la Weibull. Misma supervivencia en diez, destinos muy distintos después.

### Ejemplo 5: cuando el promedio no se estabiliza

Se generan cien mil valores de una normal estándar y cien mil de una Cauchy estándar, y se calcula el promedio de los primeros 100, 1.000, 10.000 y 100.000.

Para la normal, los promedios fueron 0,163, 0,072, 0,016 y 0,0039: se acercan a cero a medida que crece la muestra, como predice la ley de los grandes números. Para la Cauchy fueron 0,150, menos 3,627, menos 0,264 y menos 1,690: no convergen. Un solo valor extremo puede mover el promedio entero.

La razón es que la Cauchy no tiene media. Su cola es tan pesada que la probabilidad de superar diez es 0,0317, unas 3 de cada 100, mientras que en una normal sería un número menor que diez elevado a menos veintitrés. Es un buen recordatorio de que un resumen que sirve para una ley puede no tener sentido para otra. La mediana, en cambio, sí se estabiliza.

```python
import random, math
random.seed(7)
cs = [math.tan(math.pi * (random.random() - .5)) for _ in range(100000)]
ns = [random.gauss(0, 1) for _ in range(100000)]
for m in (100, 1000, 10000, 100000):
    print(m, round(sum(cs[:m])/m, 3), round(sum(ns[:m])/m, 4))
```

### Ejemplo 6: ajustar por máxima verosimilitud

Con tres esperas ficticias de 2, 3 y 5 minutos, ¿qué tasa de exponencial las hace más verosimiles? La verosimilitud es el producto de lambda por la exponencial de menos lambda por cada dato. Su logaritmo es tres veces el logaritmo de lambda menos lambda por la suma de los datos. Derivando e igualando a cero, lambda es tres dividido entre la suma, que es diez. La estimación es 0,3, es decir, la inversa de la media, que es 3,33.

Un segundo caso, con una normal y datos 4, 6 y 8. La media estimada es 6. La varianza que maximiza la verosimilitud divide entre n, y es 8 entre 3, 2,67. La varianza muestral habitual divide entre n menos uno, y es 4. Ninguna es «la correcta» en abstracto: la primera maximiza la verosimilitud, pero tiende a quedarse corta con pocos datos, y la segunda corrige ese sesgo.

### Ejemplo 7: recortar una campana

Una normal estándar solo se observa cuando es positiva. ¿Cuál es la media de lo observado?

Paso 1: la densidad truncada es la original sobre los valores positivos, dividida entre la probabilidad de ser positiva, que es un medio. Es decir, la densidad se duplica en ese tramo. Paso 2: la media es la raíz de dos entre pi, 0,7979. Paso 3: la varianza es uno menos dos entre pi, 0,3634, menor que uno, porque se eliminó la mitad de los valores. Si el corte fuera en uno en lugar de cero, la media subiría a 1,525, porque se conservan solo los valores grandes.

### Ejemplo 8: mezclar dos grupos

Dos grupos ficticios de igual tamaño tienen medidas normales de media 0 y 4, ambas con varianza uno. Se mezclan sin saber a qué grupo pertenece cada medida. ¿Qué media y qué varianza tiene el conjunto?

La media es el promedio de las medias, es decir, 2. La varianza es el promedio de las varianzas, que es 1, más el promedio de los cuadrados de las diferencias entre cada media y el centro, que es 4 en ambos casos. Total: 5. La varianza total es mucho mayor que la de cada grupo, porque incluye la separación entre grupos. Y la mezcla, con medias separadas cuatro desviaciones, tiene dos picos, algo que ninguna normal puede mostrar.

## Errores frecuentes y malentendidos

**Creer que la densidad es una probabilidad.** La densidad puede ser mayor que uno. Por ejemplo, la uniforme entre cero y un medio tiene altura dos. Lo que no puede superar uno es el área. Para obtener una probabilidad, hay que integrar sobre un intervalo.

**Pensar que un valor con densidad alta tiene probabilidad alta.** En una variable continua, cada punto tiene probabilidad cero. La densidad alta solo significa que hay mucha probabilidad por unidad de longitud cerca de ese punto.

**Confundir tasa y escala.** En la exponencial y la gamma, la tasa lambda y la escala 1/lambda son inversas. Mezclarlas cambia la media por su inverso. Comprueba la convención de cada programa.

**Olvidar el factor de la altura al cambiar de escala.** Si estiras la variable multiplicándola por a, la densidad se aplana dividiendo entre a. Sin ese factor, el área ya no vale uno.

**Creer que mu y sigma de una lognormal son su media y su desviación.** Son los de su logaritmo. La media de la lognormal es e elevado a mu más sigma al cuadrado entre dos.

**Suponer que la media siempre existe.** Para la Cauchy no existe, y para la Pareto con alfa menor o igual que uno tampoco. Calcular el promedio de una muestra sigue dando un número, pero ese número no estima nada estable.

**Confundir mezclar con sumar.** La suma de dos variables normales independientes es normal. La mezcla de dos densidades normales no lo es: puede tener dos picos.

**Tomar la correlación cero por independencia.** Solo equivale a independencia cuando las variables son conjuntamente normales. En general, hay variables dependientes con correlación cero.

**Elegir la familia por su aspecto en el histograma.** Un histograma con pocos datos y mal escogidos los intervalos puede engañar. Usa gráficos Q-Q y, sobre todo, razones de fondo: ¿la variable es una suma, un producto, un tiempo de espera, una proporción?

**Usar la normal para riesgos extremos.** Si la cola real es pesada, la normal subestima los eventos grandes. Compara siempre los cuantiles extremos del modelo con los de los datos.

**Confundir truncar con censurar.** Lo truncado desaparece de la muestra. Lo censurado aparece, pero con su valor incompleto, por ejemplo «más de cinco años».

**Creer que máxima verosimilitud es infalible.** Con pocos datos puede ser sesgada, y con modelos mal elegidos da respuestas precisas a la pregunta equivocada.

**Esperar que un generador aleatorio «aprenda» el sorteo.** Una simulación reproduce las propiedades de una ley. No predice el siguiente valor de un proceso genuinamente aleatorio.

## Glosario bilingüe

- **Variable continua / continuous variable**: variable que toma valores en un intervalo, sin saltos.
- **Densidad de probabilidad / probability density function (pdf)**: función cuya área bajo la curva en un intervalo es la probabilidad de ese intervalo.
- **Función de distribución acumulada / cumulative distribution function (cdf)**: probabilidad de quedar por debajo de un valor.
- **Cuantil / quantile**: valor que deja una proporción dada de la probabilidad por debajo.
- **Percentil / percentile**: cuantil expresado en porcentaje.
- **Parámetro / parameter**: número que ajusta una distribución dentro de su familia.
- **Localización y escala / location and scale**: parámetros que desplazan y estiran la distribución.
- **Parámetro de forma / shape parameter**: parámetro que cambia el aspecto de la curva.
- **Uniforme / uniform**: densidad plana en un intervalo.
- **Normal o gaussiana / normal or Gaussian**: campana simétrica descrita por media y desviación.
- **Exponencial / exponential**: ley del tiempo de espera sin memoria.
- **Tasa / rate**: sucesos por unidad de tiempo.
- **Gamma / gamma**: suma de esperas exponenciales y su generalización.
- **Beta / beta**: ley sobre el intervalo de cero a uno.
- **Lognormal / lognormal**: ley cuya logaritmo es normal.
- **Weibull / Weibull**: ley de duraciones con riesgo variable en el tiempo.
- **Pareto / Pareto**: ley de cola de potencia.
- **t de Student / Student's t**: campana de colas más pesadas, con grados de libertad.
- **Grados de libertad / degrees of freedom**: parámetro de las leyes t, chi cuadrado y F.
- **Chi cuadrado / chi-squared**: suma de cuadrados de normales estándar.
- **Distribución F / F distribution**: cociente de dos chi cuadrado normalizadas.
- **Cauchy / Cauchy**: campana sin media ni varianza.
- **Logística / logistic**: campana con acumulada en forma de S.
- **Triangular / triangular**: ley con densidad de tejado entre mínimo y máximo.
- **Jacobiano / Jacobian**: factor que corrige la densidad al transformar la variable.
- **Verosimilitud / likelihood**: densidad de los datos vista como función de los parámetros.
- **Máxima verosimilitud / maximum likelihood**: método que elige los parámetros que más favorecen los datos.
- **Truncada / truncated**: ley restringida a un tramo y reescalada.
- **Censura / censoring**: situación en que solo se sabe que un valor supera, o no, un límite.
- **Mezcla / mixture**: promedio ponderado de varias densidades.
- **Supervivencia / survival function**: probabilidad de superar un tiempo.
- **Riesgo o hazard / hazard rate**: tasa instantánea de fallo entre quienes sobreviven.
- **Cola pesada / heavy tail**: cola que decrece más despacio que una exponencial.
- **Gráfico Q-Q / Q-Q plot**: gráfico que compara cuantiles de dos distribuciones.
- **Transformación inversa / inverse transform sampling**: método de simulación con la inversa de la acumulada.
- **Momento / moment**: promedio de una potencia de la variable.

## Al terminar podrás

- Explicar por qué un punto concreto tiene probabilidad cero y por qué un intervalo no.
- Leer una densidad como altura y una probabilidad como área, y detectar cuándo una densidad pasa de uno sin problema.
- Estandarizar una normal y calcular probabilidades de intervalos con una función de error o una tabla.
- Distinguir las familias por la pregunta que responden: duración, suma de esperas, proporción, producto de factores, comparación de varianzas.
- Describir qué cambia al estirar o desplazar una variable, y hallar la densidad de una función de ella con el jacobiano.
- Justificar por qué se trabaja con logaritmos de densidades.
- Explicar qué aporta la normal multivariante y qué significa la matriz de covarianzas.
- Truncar y mezclar distribuciones, y calcular su media y su varianza.
- Interpretar la función de supervivencia y el riesgo de un modelo de duración.
- Reconocer una cola pesada, saber qué momentos pueden faltar y por qué importa.
- Estimar parámetros por máxima verosimilitud en casos sencillos y valorar un ajuste con un gráfico Q-Q.
- Simular una variable continua con la transformación inversa y verificar la simulación contra la fórmula.

## El hilo entre las clases

Hay un hilo que recorre las veintiséis clases: elegir un modelo es afirmar algo sobre cómo se produce la cantidad. La uniforme afirma ignorancia dentro de un tramo. La normal afirma suma de muchos efectos. La exponencial afirma ausencia de memoria. La gamma afirma suma de esperas. La beta afirma una proporción acotada. La lognormal afirma multiplicación de efectos. La Weibull afirma un riesgo que cambia. La Pareto afirma una cola de potencia. Antes de ajustar un modelo, pregunta siempre qué mecanismo afirma.

El segundo hilo es el de las transformaciones. La estandarización, el cambio de escala, el jacobiano y la transformación inversa son la misma idea mirada desde ángulos distintos: cómo cambia una densidad cuando se cambia la variable. Quien domina eso ve que la lognormal es una normal transformada, que la chi cuadrado es una normal elevada al cuadrado y que simular es invertir una acumulada.

El tercer hilo es el de las colas. Empieza en la normal, con su caída veloz. Pasa por la exponencial y la lognormal, con colas moderadas. Llega a la Pareto, la Student y la Cauchy, con colas pesadas. Las clases de cuantiles extremos, gráficos Q-Q y momentos retoman ese hilo con herramientas para medirlo.

El cuarto hilo es el de los datos. La máxima verosimilitud, los logaritmos de densidad, el truncamiento, la censura y los gráficos Q-Q son el puente entre un modelo teórico y observaciones concretas. Aquí el bloque prepara el terreno de la estadística: un modelo no se «cree», se contrasta.

Por último, hay un hilo de honestidad. Todas las distribuciones del bloque son idealizaciones. Ninguna estatura real es exactamente normal, porque puede ser negativa en la fórmula y no en la realidad. Ningún tiempo de fallo es exactamente exponencial. Un modelo es útil si sus errores son pequeños para el propósito que se persigue, y eso solo se sabe comprobando.

## Debates abiertos y límites

**¿Cuándo es razonable la normal?** Se justifica por el teorema central del límite, pero ese teorema habla de sumas de muchos efectos con varianza finita. Si los efectos son pocos, dependientes o de cola pesada, la aproximación falla. Mucha práctica estadística usa la normal por comodidad más que por convicción, y es sano saber cuándo.

**Colas pesadas en la práctica.** Se debate si ciertos fenómenos tienen realmente cola de potencia o si basta una lognormal. Distinguirlas con datos finitos es difícil, porque las diferencias aparecen justo donde hay menos observaciones. La respuesta honesta suele ser: depende del rango que se observe y del propósito.

**Elegir la familia frente a no elegirla.** Los métodos que no suponen una familia, llamados no paramétricos, evitan el riesgo de una elección errónea, pero necesitan más datos y dan menos información sobre extremos. Los paramétricos son más eficientes, pero dependen de la suposición. No hay una regla universal.

**Verosimilitud y probabilidad previa.** Existen escuelas distintas sobre cómo interpretar los parámetros: como números fijos y desconocidos, o como cantidades con su propia incertidumbre. Este bloque se limita a la verosimilitud; la comparación de enfoques pertenece a bloques posteriores.

**Límites de los números aleatorios.** Un generador pseudoaleatorio es determinista: dada la semilla, produce siempre la misma secuencia. Es suficiente para simular, pero no es un proceso físico aleatorio. Ni la inteligencia artificial ni la computación cuántica predicen sorteos genuinamente aleatorios.

**Límites de este bloque.** Los ejemplos son ficticios y los datos son sintéticos. Las cifras no se deben usar para decisiones reales. Ninguna tasa, norma o cobertura jurídica, financiera o sanitaria se presume universal: depende de la jurisdicción, de la fecha y del texto vigente. Este programa no es un servicio de apuestas, de asesoría financiera ni de predicción de resultados.

## Cómo estudiar el bloque

Empieza dibujando. Antes de leer la fórmula de una familia, esboza su densidad y marca dónde está el centro, dónde la cola y qué parámetro mueve cada cosa. Después comprueba tu esbozo con un fragmento de código que dibuje o tabule la densidad.

Estudia por parentescos, no por listas. Aprende primero la uniforme, la normal y la exponencial. Luego pregúntate: ¿qué ocurre si sumo exponenciales? ¿Y si elevo una normal al cuadrado? ¿Y si tomo su exponencial? Cada respuesta es una familia nueva, y deducirla es más duradero que memorizarla.

Practica la estimación antes de calcular. Para cada ejercicio dilo en voz alta: «debería dar más o menos tanto». Una probabilidad de más de uno, una varianza negativa o una media por fuera del rango son señales de error que se detectan al instante si estimas antes.

Simula todo lo que puedas. Genera mil, cien mil datos y compara su histograma, su media y sus proporciones con la fórmula. La simulación no demuestra nada, pero es una red de seguridad contra los errores de fórmula, de unidades y de convención.

Lleva una hoja de «convenciones». Para cada familia, anota cómo la define cada herramienta que uses: tasa o escala, desviación o varianza, grados de libertad. Es una hoja pequeña que evita errores grandes.

Dosifica el ritmo. Las diez primeras clases se pueden estudiar a razón de una por sesión. Las de profundización se agrupan mejor en tres paquetes: herramientas (C21 a C24 y C27), nuevas familias y recortes (C25, C26, C28 a C30), y práctica con datos (C31 a C36). Intercala siempre un día de repaso con la autoevaluación de este bloque, que está en [AUTOEVALUACION.md](AUTOEVALUACION.md).

Por último, tolera la incomodidad de la cola. Es la parte menos intuitiva del bloque, porque trata de sucesos que casi no ocurren. Dedica tiempo extra a las clases de Pareto, Cauchy, momentos y cuantiles extremos, y vuelve a la segunda figura cuando tengas dudas.

## Para dar el bloque por cerrado

Da el bloque por cerrado cuando puedas responder con tus propias palabras, sin mirar, a estas comprobaciones. Explica por qué la probabilidad de un punto es cero en una variable continua y qué representa la densidad. Estandariza un valor de una normal y da la probabilidad de superarlo. Calcula la probabilidad de que una exponencial supere un tiempo dado y explica por qué la condicionada coincide con la original. Indica qué familia usarías para una proporción, para un producto de factores, para la suma de esperas y para un cociente de varianzas, y por qué.

Debes poder hallar la densidad de una función creciente de una variable con el jacobiano, y explicar por qué se suman logaritmos de densidades. Debes poder calcular la media y la varianza de una mezcla y de una normal truncada, y explicar la diferencia entre truncar y censurar. Debes poder escribir la verosimilitud de la exponencial y deducir su estimación, y explicar el sesgo de la varianza de máxima verosimilitud.

Debes poder reconocer una cola pesada, nombrar un caso sin media y otro sin varianza, y justificar por qué un gráfico Q-Q con extremos disparados delata colas pesadas. Y debes poder simular una exponencial y una Weibull con transformación inversa, y comparar el resultado con la fórmula.

Si fallas en tres o más de estos puntos, vuelve a las clases implicadas antes de pasar al siguiente bloque. Ten presente además el estado real del trabajo: las clases de B20 son fichas por desarrollar y nada de esto ha pasado una revisión humana independiente. Cierra el bloque con el estudio de [B21 — Estadística descriptiva](../B21/README.md).

## Referencias

- Johnson, N. L., Kotz, S. y Balakrishnan, N., *Continuous Univariate Distributions*, volúmenes 1 y 2: obra de consulta clásica sobre las familias continuas. Consulta en línea no verificada de la edición concreta.
- Casella, G. y Berger, R. L., *Statistical Inference*: texto de referencia para densidades, transformaciones, verosimilitud y distribuciones de muestreo. Consulta en línea no verificada de la edición.
- Ross, S. M., *A First Course in Probability*: introducción general a las variables continuas, con muchos ejemplos. Consulta en línea no verificada de la edición.
- Documentación oficial del módulo `statistics` y del módulo `random` de Python: referencia de funciones de generación y de resumen. Consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B19 Distribuciones discretas](../B19/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B21 Estadística descriptiva →](../B21/README.md)**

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
