<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 21 — Estadística descriptiva

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 254 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-254-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B20 Distribuciones continuas](../B20/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B22 Muestreo →](../B22/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 21 — Estadística descriptiva](../../assets/diagramas/bloques/B21.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Cuando alguien te entrega una hoja con mil números, lo primero que quieres saber es qué dicen. Mirar los mil valores uno por uno no sirve de nada. La estadística descriptiva es el arte de resumir esos datos sin traicionarlos. Con unas pocas cifras y unos pocos dibujos intenta responder a tres preguntas sencillas: dónde se concentran los datos, cuánto se dispersan y qué forma tienen.

Este bloque no trata todavía de adivinar nada sobre el futuro ni de generalizar a una población que no hemos visto. Eso corresponde a la inferencia y llegará más adelante. Aquí nos quedamos con los datos que tenemos delante y aprendemos a contarlos bien. Describir bien es más difícil de lo que parece, porque cada resumen deja cosas fuera. Una media dice dónde está el centro, pero no dice si todos los valores son parecidos o si hay uno gigantesco que tira de ella. Un gráfico puede ser claro o puede estar diseñado, a propósito o por descuido, para que se vea una historia que los números no cuentan.

Por eso el bloque insiste en dos ideas que recorren todas las clases. La primera es la robustez: preferir, cuando haga falta, resúmenes que no se rompen porque aparezca un dato raro. La segunda es la honestidad visual: dibujar sin exagerar. La justificación del propio bloque lo dice así: la descripción de datos debe enseñar robustez y visualización honesta, no solo medidas centrales.

El recorrido empieza por las medidas de posición central: la media, la mediana y la moda. Sigue con los cuantiles, que dividen los datos en trozos, y con las medidas de dispersión: el rango, la desviación y la varianza. Después viene la forma de la distribución, con la asimetría y la curtosis, y con el histograma como herramienta para verla. La detección de valores atípicos cierra la primera mitad.

La segunda mitad profundiza. Se aclara qué se puede calcular según la escala en que se mide cada variable, se construyen tablas de frecuencia acumulada y se ven otras medias, como la ponderada y la geométrica. Se separa la varianza de una muestra de la de una población, se conocen resúmenes robustos como el rango intercuartílico, el diagrama de caja y la función de distribución empírica. Por último se pasa a pares de variables con los gráficos de dispersión, se distingue la asociación lineal de la no lineal, se estudian los subgrupos, se habla de datos faltantes y se termina con las visualizaciones engañosas.

Todo esto tiene una razón de ser dentro del programa. Más adelante se simularán azares, se compararán modelos con datos y se juzgarán afirmaciones sobre riesgo. En cada una de esas tareas aparecerá una tabla de resultados. Quien no sabe describirla con rigor tiende a quedarse con la primera cifra bonita que encuentra. Aquí se aprende a no hacerlo.

Una advertencia sobre el estado del trabajo. El temario de las veintidós clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento describe lo que se estudiará y explica los conceptos con calma; no debe leerse como una clase terminada ni revisada por una persona ajena al proyecto. Los datos de todos los ejemplos son ficticios y los cálculos se comprobaron con código.

## Por qué está en ese lugar de la ruta

El bloque tiene un prerrequisito: [B18](../B18/README.md), dedicado a las variables aleatorias. Podría parecer raro que la estadística descriptiva venga después de hablar de variables aleatorias, porque en muchos cursos se enseña al revés. La razón es de método. Para describir unos datos con sentido hay que saber qué relación guardan con el azar que los produjo.

En B18 se aprende que una variable aleatoria es una regla que asigna un número a cada resultado de un experimento, y que tiene una esperanza y una varianza teóricas. Aquí se aprende el lado práctico de esas mismas ideas. La media de unos datos es el primo concreto de la esperanza. La varianza de unos datos es el primo concreto de la varianza teórica. La diferencia es que lo teórico se define sobre un modelo y lo descriptivo se calcula sobre una lista finita de números reales. Entender esa pareja de ideas, la teórica y la medida, es uno de los grandes hilos del programa.

Hay además un motivo práctico. Los bloques siguientes de distribuciones, muestreo e inferencia empiezan siempre mirando los datos. Se dibuja un histograma antes de elegir un modelo, se calcula una mediana antes de afirmar que algo es típico y se busca un valor atípico antes de ajustar nada. Todo eso son herramientas de este bloque. Quien llega a esos temas sin dominarlas pierde tiempo reaprendiendo en mitad de una demostración.

Por último, este bloque es un buen lugar para educar la sospecha. La estadística descriptiva es el terreno donde más fácil resulta engañar con datos verdaderos: escoger la medida que más conviene, cortar un eje, olvidarse de un subgrupo o presentar un promedio sin decir cuánta dispersión esconde. Aprender aquí a leer con ojo crítico un gráfico y un resumen protege durante el resto del programa y también fuera de él.

## Antes de empezar

Necesitas tener claro lo que se vio en el bloque anterior de variables aleatorias, sobre todo la idea de esperanza y de varianza como resúmenes de un azar, y lo básico de la aritmética: sumas, promedios sencillos, fracciones, porcentajes, potencias y raíces. Si recuerdas que elevar al cuadrado quita el signo y que una raíz cuadrada deshace ese cuadrado, tienes lo suficiente. Una parte de los cálculos se hará a mano con pocos datos y otra con Python.

Tres hábitos te servirán desde el principio. El primero es mirar los datos antes de resumirlos: ordenarlos, dibujarlos, ver el mínimo y el máximo. El segundo es preguntarte siempre de qué tipo es cada columna. No es lo mismo un número de camiseta, una temperatura y una cantidad de dinero, y la escala de medición decide qué cuentas tienen sentido. El tercero es acompañar cada medida central con una medida de dispersión, porque un centro sin su dispersión es una media verdad.

Sobre Python. Usaremos el módulo estándar de estadística, que trae media, mediana, moda, varianza, desviación y cuantiles, y el módulo de matemáticas para productos y raíces. No hace falta instalar nada. Los fragmentos son cortos y están para que compares con tus cuentas, no para que programes.

Una nota sobre la notación. En el texto escribimos los decimales con coma, como es costumbre en español, y en el código con punto, porque así lo entiende el lenguaje. Los símbolos se explican la primera vez que aparecen. La suma de una lista de datos se escribe con la letra griega sigma mayúscula. La media de una muestra se escribe con una equis con una barra encima, que leemos «equis barra». El número de datos se llama n. Con eso y con paciencia alcanza.

Una última nota de ánimo. Es habitual creer que la estadística consiste en aplicar fórmulas. En realidad consiste en tomar decisiones sobre qué resumen es honesto para unos datos concretos. Las fórmulas son la parte fácil; el criterio es lo que se entrena.

## Mapa del bloque

El bloque tiene veintidós clases en dos fases. La primera, el núcleo conceptual, reúne diez clases: media, mediana, moda, cuantiles, rango, desviación, asimetría, curtosis, histogramas y valores atípicos. La segunda, la profundización y transferencia, reúne doce: escalas de medición, tablas de frecuencia acumulada, media ponderada y geométrica, varianza muestral frente a poblacional, IQR y desviación absoluta mediana, diagramas de caja, ECDF, gráficos de dispersión, asociación lineal y no lineal, estadística por subgrupos, datos faltantes y visualizaciones engañosas.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  ME[Media] --> DE[Desviación]
  MD[Mediana] --> CU[Cuantiles]
  MO[Moda] --> ES[Escalas de medición]
  CU --> RA[Rango]
  CU --> IQ[IQR y MAD]
  RA --> DE
  DE --> VM[Varianza muestral y poblacional]
  DE --> AS[Asimetría]
  AS --> KU[Curtosis]
  CU --> HI[Histogramas]
  HI --> AT[Valores atípicos]
  IQ --> AT
  AT --> BC[Diagramas de caja]
  HI --> EC[ECDF]
  EC --> FA[Frecuencia acumulada]
  ME --> MP[Media ponderada y geométrica]
  DE --> DI[Dispersión]
  DI --> AL[Asociación lineal y no lineal]
  AL --> SG[Subgrupos]
  SG --> FL[Datos faltantes]
  FL --> VE[Visualizaciones engañosas]
```

La primera figura reúne en un solo dibujo la idea más importante del núcleo: el efecto de un dato extremo sobre la media y sobre la mediana. Arriba hay un diagrama de puntos con nueve tiempos de espera ficticios. Ocho están entre 12 y 25 minutos y uno vale 95. La línea verde marca la mediana, 18, y la línea roja discontinua marca la media, 26,4. Abajo se repite el mismo conjunto con un diagrama de caja, que veremos en detalle en su clase.

![Diagrama de puntos y de caja que muestran cómo un valor atípico arrastra la media pero no la mediana](../../assets/diagrams/B21/01-media-mediana-atipico.svg)

Mira la distancia entre las dos líneas. Esos ocho minutos y pico de diferencia son la huella del dato extremo. En un conjunto sin valores raros, media y mediana quedarían casi juntas. Cuando se separan, los datos te están diciendo algo: hay asimetría, hay un valor atípico, o ambas cosas. Esa lectura, que una separación entre medidas es una pista, aparecerá una y otra vez.

La segunda figura trata de la parte visual del bloque. Muestra dos gráficos de barras con los mismos datos. En el de la izquierda el eje parte de cero y la diferencia entre el grupo A, con 50, y el grupo B, con 52, se ve modesta, que es lo que es: un cuatro por ciento. En el de la derecha el eje empieza en 49 y la barra B parece el triple de alta que la A.

![Dos gráficos de barras con los mismos datos, uno con el eje desde cero y otro con el eje truncado](../../assets/diagrams/B21/02-eje-truncado.svg)

Ningún dato cambió entre los dos paneles. Cambió solo el marco, y con él la impresión del lector. La última clase del bloque se dedica a este tipo de trampas, pero conviene tener la imagen en la cabeza desde el principio, porque cada gráfico que dibujes durante el bloque debe superar esa prueba.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B21-C01 — Media](B21-C01.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C03 — Mediana](B21-C03.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C05 — Moda](B21-C05.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C07 — Cuantiles](B21-C07.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C09 — Rango](B21-C09.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C11 — Desviación](B21-C11.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C13 — Asimetría](B21-C13.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C15 — Curtosis](B21-C15.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C17 — Histogramas](B21-C17.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C19 — Valores atípicos](B21-C19.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C21 — Escalas de medición](B21-C21.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C22 — Tablas de frecuencia acumulada](B21-C22.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C23 — Media ponderada y geométrica](B21-C23.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C24 — Varianza muestral frente a poblacional](B21-C24.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C25 — IQR y desviación absoluta mediana](B21-C25.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C26 — Diagramas de caja](B21-C26.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C27 — ECDF](B21-C27.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C28 — Gráficos de dispersión](B21-C28.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C29 — Asociación lineal y no lineal](B21-C29.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C30 — Estadística por subgrupos](B21-C30.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C31 — Datos faltantes y calidad descriptiva](B21-C31.md) | 📝 ficha (por desarrollar) | B18 |
| [B21-C32 — Visualizaciones engañosas y ejes truncados](B21-C32.md) | 📝 ficha (por desarrollar) | B18 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que sigue es el temario revisado, explicado para que sepas qué te espera.

### B21-C01 — Media

La pregunta es qué número representa bien a un conjunto de datos si solo puedo usar uno. La media aritmética responde sumando todos los valores y dividiendo entre cuántos son. Su imagen mental más útil es la del reparto equitativo: si pusieras todos los valores en un montón y los repartieras a partes iguales, a cada uno le tocaría la media. También es el punto de equilibrio de una balanza: si cada dato es un peso colocado sobre una regla, la media es el lugar donde la regla se sostiene con un dedo.

Un ejemplo breve: los datos 2, 4 y 9 suman 15 y son tres, así que la media es 5. Las desviaciones respecto a 5 son menos tres, menos uno y más cuatro, y suman cero. Esa suma nula es una propiedad que define a la media.

Lo que suele costar es entender que la media es sensible. Un único valor enorme la arrastra, como muestra la primera figura del bloque. También cuesta aceptar que la media puede no coincidir con ningún dato real, y que «el promedio de hijos» sea un número con decimales no significa nada absurdo. Esta clase conecta con la Mediana, que es su alternativa robusta, con la Desviación, que mide cuánto se alejan los datos de la media, y con la Media ponderada y geométrica, que la generalizan.

### B21-C03 — Mediana

Aquí se responde qué valor deja la mitad de los datos por debajo y la mitad por encima. La mediana es el dato que queda en el medio cuando se ordenan de menor a mayor. Si el número de datos es par, no hay un único dato central y se toma el punto medio entre los dos centrales. Su atractivo es que solo depende del orden, no de cuán grandes sean los extremos.

Un ejemplo breve: con los tiempos 12, 15, 15, 16, 18, 20, 22, 25 y 95 la mediana es 18, el quinto dato de nueve. Si el 95 fuese un millón, seguiría siendo 18. Y si quitas el 95 y quedan ocho datos, la mediana pasa a ser 17, el punto medio entre 16 y 18.

Lo que suele costar es recordar que hay que ordenar antes de elegir, y que con cantidad par de datos no se escoge uno, sino que se promedian los dos centrales. También cuesta ver que la mediana pierde información: no distingue entre un 25 y un 2.500 si ambos están por encima del centro. Conecta con Cuantiles, de los que es un caso particular, con Valores atípicos, ante los que resiste, y con IQR y desviación absoluta mediana, que son medidas de dispersión construidas a su alrededor.

### B21-C05 — Moda

La pregunta es cuál es el valor que más se repite. La moda es el dato de mayor frecuencia, y a diferencia de la media y la mediana no necesita que los datos sean números: sirve para colores, marcas o categorías. Es la única medida central que tiene sentido cuando la variable solo clasifica.

Un ejemplo breve: en los tiempos 12, 15, 15, 16, 18, 20, 22, 25 y 95 la moda es 15, porque aparece dos veces y los demás una. En un conjunto sin repeticiones no hay moda útil. En uno con dos valores igual de frecuentes hay dos modas y se dice que es bimodal, lo que a veces delata que se han mezclado dos grupos distintos.

Lo que suele costar es que con datos continuos, medidos con muchos decimales, casi nunca hay valores repetidos, y entonces se habla de la clase modal de un histograma, es decir, del tramo más poblado. También cuesta aceptar que una moda puede estar lejos del centro. Conecta con Escalas de medición, que explica por qué la moda es la única medida legítima para categorías, con Histogramas, donde se ve como un pico, y con Estadística por subgrupos, porque dos modas suelen señalar dos subgrupos.

### B21-C07 — Cuantiles

Esta clase responde a cómo cortar un conjunto ordenado de datos en trozos del mismo tamaño. Un cuantil de orden p deja por debajo una proporción p de los datos. Los cuartiles cortan en cuatro partes, los deciles en diez y los percentiles en cien. La mediana es el cuartil del medio, el percentil 50.

Un ejemplo breve: con los nueve tiempos de espera ficticios, el primer cuartil es 15, la mediana es 18 y el tercer cuartil es 22 según el método llamado inclusivo. Eso significa que la mitad central de los datos queda entre 15 y 22 minutos.

Lo que suele costar es una sorpresa incómoda: no hay una única definición de cuantil. Los programas usan varios métodos de interpolación que dan resultados algo distintos con pocos datos, y con el método exclusivo el tercer cuartil de ese mismo conjunto sería 23,5. La buena práctica es decir siempre qué método se usó. Conecta con Mediana, con Rango y con IQR, porque el rango intercuartílico es la distancia entre dos cuantiles, y con Diagramas de caja y ECDF, que son dibujos de cuantiles.

### B21-C09 — Rango

La pregunta es cuánto se extiende el conjunto de datos de punta a punta. El rango es el máximo menos el mínimo. Es la medida de dispersión más sencilla que existe y se entiende en un segundo.

Un ejemplo breve: en los tiempos de espera el máximo es 95 y el mínimo es 12, de modo que el rango es 83 minutos. Pero si quitas el 95, el rango pasa a ser 13. Un solo dato multiplica por más de seis la medida, y eso ya adelanta su principal defecto.

Lo que suele costar es entender por qué algo tan simple se usa tan poco como único resumen. El rango solo mira dos datos, el mayor y el menor, y se olvida de todos los demás. Además tiende a crecer cuando se añaden datos, porque cuantos más datos hay, más probable es que aparezca uno extremo. Conecta con Cuantiles, que ofrecen rangos recortados como el intercuartílico, con Desviación, que usa todos los datos, y con Valores atípicos, que son precisamente los que inflan el rango.

### B21-C11 — Desviación

Aquí se pregunta cuánto se separan, en promedio, los datos de su centro. La idea es medir la distancia de cada dato a la media y resumirla. Como las distancias con signo suman cero, se elevan al cuadrado, se promedian y se obtiene la varianza. La desviación estándar es la raíz cuadrada de la varianza, y tiene la ventaja de venir en las mismas unidades que los datos.

Un ejemplo breve: para 2, 4, 4, 4, 5, 5, 7 y 9 la media es 5, los cuadrados de las desviaciones suman 32, y la varianza es 4 si se divide entre los ocho datos. La desviación estándar vale 2. Es decir, un dato típico está a unas dos unidades de la media.

Lo que suele costar es el porqué del cuadrado y la raíz, que parecen un rodeo, y la diferencia entre dividir entre n o entre n menos uno, que se aclara en otra clase. También cuesta interpretar el número: una desviación de 2 es grande o pequeña según la escala de los datos. Conecta con Media, de la que depende, con Varianza muestral frente a poblacional, con Asimetría y Curtosis, que usan potencias más altas de las mismas desviaciones, y con IQR y desviación absoluta mediana, que son sus versiones robustas.

### B21-C13 — Asimetría

La pregunta es si la distribución se estira más hacia un lado que hacia el otro. Una distribución es simétrica si el lado izquierdo es el espejo del derecho. Es asimétrica positiva si tiene una cola larga hacia los valores altos, y negativa si la cola larga va hacia los bajos. El coeficiente de asimetría resume esto en un número, que es positivo, cero o negativo según el caso.

Un ejemplo breve: los nueve tiempos de espera tienen un coeficiente de asimetría de 2,37, claramente positivo, por la cola que provoca el 95. Sin ese dato, el coeficiente baja a 0,37, casi simétrico. Una regla práctica asociada: con cola derecha, la media suele quedar por encima de la mediana.

Lo que suele costar es el nombre, porque «asimetría positiva» suena a algo bueno y solo describe la dirección de la cola. También cuesta que existan varias fórmulas, algunas con correcciones para muestras pequeñas, y que con pocos datos el número sea muy inestable. Conecta con Media y Mediana, cuya separación es una pista de asimetría, con Curtosis, que mira el siguiente momento, y con Histogramas, donde la asimetría se ve de un vistazo.

### B21-C15 — Curtosis

Aquí se estudia cuánto pesan las colas de una distribución frente a su centro. La curtosis mide, en un número, si los valores extremos son frecuentes o raros. La referencia habitual es la distribución normal, que tiene curtosis 3. Lo que supera ese valor se llama exceso de curtosis positivo y indica colas más pesadas.

Un ejemplo breve: para los nueve tiempos con el 95, la curtosis calculada con momentos es 6,81. Sin el 95, con ocho datos, es 2,10. Un solo valor extremo la multiplica por más de tres. Con tan pocos datos estos números son demasiado inestables para sacar conclusiones, pero muestran el mecanismo: la curtosis eleva las desviaciones a la cuarta potencia, así que premia a los extremos como ninguna otra medida.

Lo que suele costar es la interpretación. Se dice a veces que la curtosis mide «lo puntiaguda» que es una curva, y eso es engañoso: lo que mide es el peso de las colas. Conecta con Asimetría, con Desviación, con Valores atípicos, que son lo que más pesa en ella, y con los bloques posteriores de distribuciones, donde las colas pesadas importan mucho en riesgo.

### B21-C17 — Histogramas

La pregunta es cómo dibujar la forma de una variable numérica. El histograma divide el rango de valores en tramos consecutivos llamados clases o cajones, cuenta cuántos datos caen en cada uno y dibuja una barra por tramo. Las barras van pegadas porque el eje es continuo, y lo que importa es el área.

Un ejemplo breve: con los ocho tiempos sin el 95 y tramos de cinco minutos, el tramo de 10 a 15 contiene un dato, el de 15 a 20 contiene cuatro, el de 20 a 25 contiene dos y el de 25 a 30 contiene uno. Se ve un pico en el segundo tramo y una cola suave a la derecha.

Lo que suele costar es la elección del ancho de los tramos. Con tramos demasiado anchos se pierde la forma, y con tramos demasiado estrechos aparece ruido que no significa nada. No existe un ancho perfecto, y por eso se prueban varios. Conecta con Moda, que es el pico, con Asimetría y Curtosis, que describen la forma, con ECDF, que es una alternativa que no necesita elegir tramos, y con Visualizaciones engañosas, porque el histograma también admite trucos.

### B21-C19 — Valores atípicos

Se responde a la pregunta de qué hacer con los datos que parecen no pertenecer al grupo. Un valor atípico es uno muy alejado del resto. Hay reglas para señalarlos, como marcar todo dato que quede más allá de una vez y media el rango intercuartílico por fuera de la caja. Pero la regla solo avisa: decidir si el dato es un error, un caso raro verdadero o la señal de un fenómeno distinto exige conocer el contexto.

Un ejemplo breve: con cuartiles 15 y 22, el rango intercuartílico es 7, y las cercas están en 4,5 y 32,5. El 95 queda fuera y se señala. Sin él, con cuartiles 15 y 20,5, las cercas son 6,75 y 28,75, y el 25 queda dentro.

Lo que suele costar es resistir dos tentaciones opuestas: borrar los atípicos sin pensar, porque estorban, o ignorar que existen. Se tiene que investigar primero qué son. Conecta con IQR y desviación absoluta mediana, que dan la regla, con Diagramas de caja, que los dibujan, con Datos faltantes y calidad descriptiva, porque muchos atípicos son errores de captura, y con Media y Rango, que son las medidas que más sufren.

### B21-C21 — Escalas de medición

La pregunta es qué operaciones tienen sentido según cómo se midió cada variable. La clasificación clásica distingue cuatro escalas. La nominal solo clasifica, como el color o la ciudad. La ordinal además ordena, como «bajo, medio, alto». La de intervalo tiene distancias con sentido pero cero arbitrario, como la temperatura en grados Celsius. La de razón tiene un cero verdadero, como la longitud o el dinero.

Un ejemplo breve: calcular la media de los números de camiseta de un equipo es posible, pero no significa nada, porque son etiquetas. En cambio, decir que 40 grados no es «el doble de calor» que 20 grados es acertado, porque el cero de la escala Celsius es una convención.

Lo que suele costar es que la clasificación admite matices y debates, y que en la práctica se calculan medias de escalas ordinales, como las encuestas de acuerdo de uno a cinco, con cautela. Conecta con Moda, la única medida válida para categorías, con Mediana, válida desde las ordinales, con Media, que pide intervalo o razón, y con Media geométrica, que pide razón.

### B21-C22 — Tablas de frecuencia acumulada

Aquí se aprende a resumir un conjunto de datos en una tabla que dice cuántas veces aparece cada valor y cuántos datos hay hasta ese valor inclusive. La frecuencia absoluta es el conteo, la relativa es el conteo dividido entre el total, y la acumulada es la suma corrida de las anteriores.

Un ejemplo breve: con los diez datos 1, 2, 2, 3, 3, 3, 4, 4, 4 y 4, el valor 3 aparece tres veces, la frecuencia acumulada hasta el 3 es 6 y la acumulada relativa es 0,6. Es decir, el sesenta por ciento de los datos es menor o igual que 3.

Lo que suele costar es la lectura inversa, de la tabla a los cuantiles: encontrar el primer valor cuya frecuencia acumulada alcance la proporción buscada. También cuesta cuando los datos se agrupan en intervalos, porque se pierde el valor exacto de cada dato. Conecta con Cuantiles, con Histogramas, de los que es la versión numérica, y con ECDF, que es su versión gráfica y exacta.

### B21-C23 — Media ponderada y geométrica

La pregunta es qué hacer cuando no todos los datos pesan igual, o cuando se combinan por multiplicación. La media ponderada asigna a cada dato un peso y divide la suma de valor por peso entre la suma de los pesos. La media geométrica es la raíz n-ésima del producto de n números positivos, y es la que corresponde a factores de crecimiento.

Un ejemplo breve: una nota final se forma con 20 por ciento de una prueba con 6, 30 por ciento de otra con 5 y 50 por ciento de una tercera con 4. La media ponderada es 4,7, mientras que la media simple sería 5. Para la geométrica: un valor que sube un diez por ciento y luego baja un diez por ciento queda en 0,99 de su valor inicial, y la media geométrica de los dos factores, 1,10 y 0,90, es 0,995, no 1.

Lo que suele costar es elegir la media adecuada y no usar la aritmética de factores de crecimiento. Conecta con Media, de la que es generalización, con Escalas de medición, y con los bloques de porcentajes del primer bloque del programa y de series posteriores.

### B21-C24 — Varianza muestral frente a poblacional

La pregunta es por qué a veces se divide entre n y a veces entre n menos uno. Si los datos son toda la población, se divide entre n y se obtiene la varianza poblacional. Si son una muestra de una población mayor, se divide entre n menos uno y se obtiene la varianza muestral, que corrige una tendencia a quedarse corta.

Un ejemplo breve: con 2, 4, 4, 4, 5, 5, 7 y 9, la suma de cuadrados de desviaciones es 32. Entre 8 da 4 y entre 7 da 4,571. Las desviaciones estándar son 2 y 2,138. Con pocos datos la diferencia se nota, y con miles casi desaparece.

Lo que suele costar es el porqué. Una intuición es que las desviaciones respecto a la media de la muestra suman cero, así que solo n menos uno de ellas son libres. Otra es que la media de la muestra está hecha a la medida de esos datos, y por eso las desviaciones respecto a ella son algo menores que respecto a la media real. Conecta con Desviación, con la inferencia posterior, donde esta corrección se demuestra, y con B18, donde la varianza teórica aparece sin esta distinción.

### B21-C25 — IQR y desviación absoluta mediana

Se responde cómo medir la dispersión sin que un dato extremo la dispare. El rango intercuartílico, IQR, es la diferencia entre el tercer y el primer cuartil, la anchura de la mitad central de los datos. La desviación absoluta mediana, MAD, es la mediana de las distancias de cada dato a la mediana.

Un ejemplo breve: los nueve tiempos tienen un IQR de 7 y una MAD de 3. Su desviación estándar es 26, inflada por el 95. Sin el 95, el IQR es 5,5, la MAD es 2,5 y la desviación estándar muestral es 4,26. Las medidas robustas casi no se movieron; la clásica cayó a una sexta parte.

Lo que suele costar es la elección: la robusta no es siempre la mejor, porque a veces el dato extremo es justamente lo importante, como en riesgos de cola. Conecta con Cuantiles, Mediana, Valores atípicos y Diagramas de caja.

### B21-C26 — Diagramas de caja

La pregunta es cómo resumir en un solo dibujo la posición, la dispersión y los atípicos. El diagrama de caja dibuja una caja desde el primer al tercer cuartil con una línea en la mediana, unos bigotes que se extienden hasta el dato más lejano dentro de las cercas, y puntos para lo que queda fuera.

Un ejemplo breve: en la primera figura, la caja va de 15 a 22, la mediana está en 18, el bigote derecho llega a 25 y el 95 aparece como un punto aislado. Se ve de golpe que hay cola derecha y un atípico.

Lo que suele costar es leerlo bien: la caja no muestra la forma interna, y dos distribuciones muy distintas pueden dibujar la misma caja. Es una herramienta para comparar grupos más que para ver la forma. Conecta con Cuantiles, IQR, Valores atípicos y Estadística por subgrupos, donde se dibujan varias cajas juntas.

### B21-C27 — ECDF

Aquí se responde cómo mostrar todos los datos acumulados sin elegir tramos. La función de distribución empírica, ECDF por sus siglas en inglés, vale en cada punto x la proporción de datos menores o iguales que x. Es una escalera que sube un escalón de altura uno entre n en cada dato y llega a uno al final.

Un ejemplo breve: con los diez datos 1, 2, 2, 3, 3, 3, 4, 4, 4, 4, la ECDF vale 0,1 en el 1, 0,3 en el 2, 0,6 en el 3 y 1 en el 4. Leyendo en horizontal se obtienen los cuantiles: la mediana es donde la escalera cruza 0,5.

Lo que suele costar es que parece menos amable que el histograma, aunque ofrece más: no oculta nada y permite comparar dos grupos dibujando sus escaleras. Conecta con Tablas de frecuencia acumulada, con Cuantiles, con Histogramas, y con la inferencia posterior, donde la ECDF es el estimador de la distribución verdadera.

### B21-C28 — Gráficos de dispersión

La pregunta es cómo ver la relación entre dos variables numéricas medidas en los mismos individuos. Cada individuo es un punto cuyas coordenadas son sus dos valores. De la nube de puntos se lee dirección, fuerza, forma y puntos raros.

Un ejemplo breve: con las parejas 1 con 2, 2 con 4, 3 con 5, 4 con 4, 5 con 6 y 6 con 9, la nube sube de izquierda a derecha, con algo de ruido. Si el último punto se cambia por 6 con 1, la subida desaparece casi por completo.

Lo que suele costar es dibujar antes de calcular y mirar la nube con paciencia. También cuesta saber cuál variable va en cada eje y no confundir una nube densa con una relación causal. Conecta con Asociación lineal y no lineal, con Valores atípicos, con Estadística por subgrupos, porque los colores revelan grupos ocultos, y con Visualizaciones engañosas.

### B21-C29 — Asociación lineal y no lineal

Aquí se estudia cuánto de la relación entre dos variables es una recta. El coeficiente de correlación de Pearson, que se escribe r, vale entre menos uno y uno. Cerca de uno, los puntos suben en línea; cerca de menos uno, bajan; cerca de cero, no hay relación lineal. Pero cero no significa independencia.

Un ejemplo breve: con las equis menos tres a tres y las ye iguales a su cuadrado, la correlación es exactamente cero, aunque la ye depende por completo de la equis. La relación es una parábola, no una recta. Para las parejas del ejemplo anterior la correlación es 0,90, y al cambiar el último punto cae a cero a efectos prácticos.

Lo que suele costar es recordar que la correlación solo ve rectas y que no prueba causas. Conecta con Gráficos de dispersión, con Valores atípicos, que pueden fabricarla o destruirla, y con los bloques posteriores de regresión y de dependencia entre variables aleatorias.

### B21-C30 — Estadística por subgrupos

La pregunta es qué pasa con un resumen general cuando los datos provienen de grupos distintos. Calcular las medidas dentro de cada subgrupo puede cambiar la conclusión. A veces un grupo gana en cada subgrupo y pierde en el total, un fenómeno conocido como paradoja de Simpson.

Un ejemplo breve con datos ficticios: el tratamiento A tiene éxito en 273 de 350 casos y el B en 289 de 350, así que el B parece mejor, 83 por ciento frente a 78. Pero separando por gravedad, A gana en los casos leves, 93 por ciento frente a 87, y gana en los graves, 73 por ciento frente a 69. La causa es que A trató muchos más casos graves, que son más difíciles.

Lo que suele costar es decidir cuál lectura es la correcta, la global o la desglosada. No hay una regla puramente aritmética; depende de la causa que genera los datos. Conecta con Diagramas de caja por grupo, con Asociación lineal, con Datos faltantes y con la inferencia causal posterior.

### B21-C31 — Datos faltantes y calidad descriptiva

Aquí se pregunta qué hacemos con las celdas vacías y con los datos dudosos antes de resumir nada. Un dato faltante puede ser un olvido sin importancia o una señal. Si faltan al azar, el resumen pierde precisión; si faltan por una razón ligada a lo que se mide, el resumen se sesga.

Un ejemplo breve: si en una encuesta de ingresos los que más ganan no contestan, la media de los respondientes quedará por debajo de la real, y no hay forma de saberlo mirando solo las respuestas. Por eso se informa siempre cuántos datos faltan y se examinan los patrones.

Lo que suele costar es la tentación de borrar las filas incompletas o de rellenar con la media sin avisar, lo que encoge artificialmente la dispersión. También cuesta documentar la calidad: unidades, duplicados, rangos imposibles. Conecta con Valores atípicos, con Estadística por subgrupos y con Visualizaciones engañosas, y es un cierre honesto antes de pasar a la inferencia.

### B21-C32 — Visualizaciones engañosas y ejes truncados

La pregunta final es cuándo un gráfico verdadero engaña. Los trucos habituales son cortar el eje vertical, usar áreas o volúmenes para representar una sola dimensión, elegir la ventana temporal que más conviene, mezclar escalas y omitir la incertidumbre.

Un ejemplo breve: dos barras con 50 y 52 y un eje que parte de 49 hacen que la segunda parezca el triple de la primera, cuando la diferencia real es del cuatro por ciento. Es lo que muestra la segunda figura del bloque.

Lo que suele costar es detectar el truco cuando el gráfico es atractivo, y reconocer que uno mismo puede caer en él sin querer. Una regla útil es que el eje de las barras debe empezar en cero, porque la longitud de la barra es la información. En líneas el eje puede recortarse si se avisa. Esta clase conecta con todo el bloque, en especial con Histogramas, Gráficos de dispersión y Datos faltantes.


## Conceptos clave paso a paso

### Describir es resumir, y resumir es perder

Todo resumen tira información a la basura. La media de mil datos es un solo número, y mil datos distintos pueden compartir la misma media. Eso no es un defecto; es la gracia del resumen, porque un resumen sirve justamente porque es corto. Lo que sí es un defecto es olvidar qué se tiró. Por eso este bloque enseña a combinar medidas: un centro, una dispersión y un dibujo. Las tres juntas dejan mucho menos espacio al engaño que cualquiera por separado.

Una analogía útil es la de un mapa. Un mapa de carreteras omite los árboles, y está bien así, porque quieres llegar a otra ciudad. Pero si vas a acampar, esos mismos árboles importan, y el mapa de carreteras no te sirve. Las medidas estadísticas son mapas: cada una conserva unas cosas y descarta otras, y la pregunta correcta es qué necesitas ver. El límite de la analogía es que un mapa se puede comparar con el territorio, y con los datos muchas veces el territorio, la población completa, no se conoce.

### Tres preguntas sobre cualquier conjunto de datos

Casi todo el bloque responde a tres preguntas. La primera es dónde está el centro, y la contestan la media, la mediana y la moda. La segunda es cuánto se dispersan los datos, y la contestan el rango, la varianza, la desviación estándar, el rango intercuartílico y la desviación absoluta mediana. La tercera es qué forma tienen, y la contestan la asimetría, la curtosis, el histograma, el diagrama de caja y la función de distribución empírica.

Si ante unos datos nuevos escribes una frase que responda a las tres, ya los describiste. Algo como: «los tiempos se concentran entre 15 y 22 minutos, con una mitad central estrecha y una cola larga hacia la derecha causada por un dato de 95». Esa frase es mejor que cualquier lista de números sueltos, porque se puede entender sin la tabla delante.

### La media como punto de equilibrio

La media aritmética de n datos se escribe con una equis con barra, y vale la suma de todos los datos dividida entre n. En símbolos, $\bar{x} = \frac{1}{n}\sum x_i$, donde $x_i$ es el dato número i y la sigma mayúscula indica que se suman todos. Es la cifra que cada dato recibiría si el total se repartiera por igual.

Su propiedad más profunda es que la suma de las desviaciones respecto a ella es cero. Eso quiere decir que si cada dato es un peso sobre una regla, la media es el punto donde la regla queda en equilibrio. Pensado así se entiende por qué un dato lejano tira tanto: un peso colocado lejos del punto de apoyo hace mucha palanca. Un niño pequeño sentado en el extremo de un balancín pesa más de lo que pesa en el centro.

La media tiene otra propiedad: es el valor que hace mínima la suma de los cuadrados de las distancias a los datos. Esa propiedad explica por qué la media y la varianza van siempre de la mano. Cuando se elige la media se está eligiendo, sin decirlo, una forma de medir la distancia, la del cuadrado.

### La mediana como posición

La mediana no es un promedio, es una posición. Se ordenan los datos y se escoge el del medio. Su virtud es que no le importa cuánto valen los extremos, solo en qué lado del medio caen. La suma de los valores absolutos de las distancias a los datos es mínima cuando se toma la mediana, igual que la suma de cuadrados lo es con la media. La mediana y la media son, de este modo, dos respuestas a dos preguntas distintas sobre la distancia.

La palabra que describe esta ventaja es robustez. Una medida es robusta si un puñado de datos extraños no la cambia mucho. La mediana puede soportar que casi la mitad de los datos se contaminen antes de romperse, mientras que a la media le basta un solo dato disparatado. Una manera de verlo: si multiplicas por mil el máximo de una lista, la media explota y la mediana ni se entera.

### Cuantiles: de la mediana a todo el abanico

Si la mediana corta los datos en dos mitades, los cuantiles cortan en las proporciones que quieras. El cuantil de orden 0,25 es el primer cuartil, el de 0,75 es el tercero, y el de 0,9 es el decil nueve. Se usan para describir tanto el centro como los extremos de una distribución: el percentil 99 de un tiempo de respuesta dice cuánto tarda lo peor del uno por ciento de los casos, y eso a menudo importa más que el promedio.

Un detalle técnico que no se debe pasar por alto: para n datos, el cuantil pocas veces cae exactamente sobre un dato. Hay que decidir cómo interpolar entre dos vecinos. Existen varias convenciones razonables, y los paquetes estadísticos no usan todos la misma. Con muchos datos las diferencias se desvanecen; con pocos, no. Por eso conviene escribir qué método se empleó.

### Dispersión: de la distancia al cuadrado

Para medir cuánto se separan los datos de la media se podría promediar la distancia con signo, pero eso da cero siempre. Hay dos salidas. Una es tomar el valor absoluto de cada distancia, que da la desviación media absoluta. La otra es elevar al cuadrado, que da la varianza. El cuadrado tiene ventajas matemáticas notables, porque es una función suave y porque las varianzas de variables independientes se suman, una propiedad que se aprovechará mucho en los bloques siguientes.

El precio es que la varianza se expresa en unidades al cuadrado, minutos cuadrados en nuestro ejemplo, y eso no se interpreta fácilmente. Se arregla con la raíz cuadrada, que devuelve la desviación estándar, otra vez en minutos. Una desviación estándar de dos minutos significa, grosso modo, que un dato típico se aleja unos dos minutos de la media. La palabra «grosso modo» importa: no es la distancia promedio exacta, sino la raíz cuadrada del promedio de los cuadrados, un poco mayor.

### Por qué n menos uno

La varianza de una muestra se calcula dividiendo la suma de cuadrados entre n menos uno, no entre n. La intuición más amable es esta: las desviaciones respecto a la media de la muestra suman cero, así que si conoces n menos una de ellas, la última queda determinada. Hay solo n menos uno de datos independientes, los llamados grados de libertad.

Otra forma de verlo es que la media de la muestra se ajusta a los datos que tiene, de modo que las distancias a ella resultan algo menores que las distancias a la media verdadera, que no conocemos. Dividir entre n las subestima en promedio, y dividir entre n menos uno compensa esa tendencia. La demostración formal llegará en el bloque de inferencia; aquí basta con tener la intuición y recordar que la diferencia se nota con pocos datos.

### Forma: asimetría y curtosis

La asimetría y la curtosis son la continuación natural de la varianza. La varianza promedia las desviaciones al cuadrado; la asimetría promedia las desviaciones al cubo y las compara con la desviación estándar al cubo; la curtosis hace lo mismo con la cuarta potencia. Al subir el exponente, los datos lejanos pesan cada vez más. El cubo conserva el signo, de modo que una cola a la derecha da un número positivo y una a la izquierda, uno negativo. La cuarta potencia siempre es positiva, de modo que solo informa del peso de las colas, no de su lado.

Por la misma razón estos números son frágiles. Un solo dato lejano puede dominar la suma, como se vio con el tiempo de 95 minutos. Con pocos datos, tomar la curtosis como evidencia de algo sería como juzgar el clima de una ciudad por un día.

### Histograma, ECDF y caja: tres dibujos de la misma verdad

El histograma agrupa los datos en tramos y dibuja barras. Es intuitivo, pero depende del ancho de los tramos. La función de distribución empírica no agrupa nada: sube un escalón por dato y reproduce exactamente la información. El diagrama de caja comprime todo en cinco números más los atípicos. Cada dibujo responde mejor a una pregunta distinta: el histograma muestra la forma y los picos, la ECDF permite leer cuantiles y comparar grupos, la caja permite comparar muchas distribuciones de un vistazo.

Una buena práctica es dibujar al menos dos de ellos. Si ambos cuentan la misma historia, probablemente es cierta. Si se contradicen, hay algo que mirar con más cuidado, normalmente el ancho de los tramos o la presencia de subgrupos.

### Atípicos: avisar, investigar, decidir

La regla de las cercas de Tukey declara atípico lo que quede más allá de una vez y media el IQR de los cuartiles. No es una ley de la naturaleza, es un semáforo. Que un dato salte la valla significa que merece atención, no que sobre. Hay tres destinos posibles: el dato es un error y se corrige o se retira con constancia escrita, el dato es real y raro y se conserva, o el dato revela que hay dos poblaciones mezcladas y entonces hay que separarlas.

El procedimiento sano es este. Primero se mira el dato original, si es posible. Segundo se calcula el resumen con él y sin él, y se informa de ambos. Tercero se decide, y se anota la decisión. Informar de ambos resultados protege contra la tentación de elegir el que da la conclusión deseada.

### Dos variables a la vez

Cuando hay dos variables, el dibujo natural es el de dispersión y la medida más conocida es la correlación de Pearson. Se calcula como el promedio de los productos de las desviaciones tipificadas de cada variable, es decir, de cada dato menos su media y dividido entre su desviación. Es un número sin unidades entre menos uno y uno.

Lo importante es saber qué no dice. No dice causalidad. No detecta relaciones curvas. Se deja arrastrar por un atípico. Y puede cambiar de signo al separar por subgrupos. La respuesta metodológica es siempre la misma: dibuja antes de calcular, y calcula dentro de cada grupo además de en el total.

### Honestidad visual

Un gráfico es una afirmación. Para que sea honesta, la longitud o el área que se dibuja debe ser proporcional al número que representa. Esa es la razón de que las barras partan de cero: lo que se compara es la longitud. En un gráfico de líneas, lo que se compara es la pendiente y la posición, y se admite un eje recortado si se avisa de forma visible. Otras reglas: usar escalas iguales al comparar paneles, no cambiar la ventana temporal a conveniencia, no representar una dimensión con una figura que crece en dos, y mostrar la incertidumbre cuando exista.

## Ejemplos guiados

Todos los datos de estos ejemplos son ficticios. Los números se comprobaron con código antes de escribirlos. Sigue los pasos con lápiz y papel y compara al final.

### Ejemplo 1: media, mediana y moda con un valor extremo

Un servicio ficticio registró nueve tiempos de espera en minutos: 12, 15, 15, 16, 18, 20, 22, 25 y 95. Primero ordenamos, y ya están ordenados. La suma es 238 y hay nueve datos, así que la media es 238 entre 9, que da 26,44. El dato del medio, el quinto, es 18, y esa es la mediana. El valor que más se repite es 15, con dos apariciones, y esa es la moda.

Compara las tres: moda 15, mediana 18, media 26,4. La media es mucho mayor que las otras dos y eso delata una cola hacia la derecha. Ahora quitemos el 95. La suma pasa a ser 143 con ocho datos, y la media es 17,875. Con ocho datos la mediana es el punto medio entre el cuarto y el quinto, 16 y 18, es decir, 17. Un solo dato movió la media más de ocho minutos y la mediana apenas uno. Ese es el contraste de la primera figura.

```python
import statistics as st
d = [12, 15, 15, 16, 18, 20, 22, 25, 95]
print(st.mean(d), st.median(d), st.mode(d))
print(st.mean(d[:-1]), st.median(d[:-1]))
```

### Ejemplo 2: cuartiles, IQR, cercas y MAD

Con los mismos nueve datos, el método inclusivo da primer cuartil 15, mediana 18 y tercer cuartil 22. El rango intercuartílico es 22 menos 15, es decir, 7. La cerca superior es el tercer cuartil más una vez y media el IQR: 22 más 10,5 da 32,5. La inferior es 15 menos 10,5, que da 4,5. El 95 supera 32,5 y se marca como atípico; los demás quedan dentro.

Para la desviación absoluta mediana se calcula la distancia de cada dato a la mediana 18: 6, 3, 3, 2, 0, 2, 4, 7 y 77. Ordenadas son 0, 2, 2, 3, 3, 4, 6, 7 y 77, y la del medio es 3. La MAD vale 3, y no se inmuta por el 77.

Un aviso sobre el método: el método exclusivo de cuantiles da para el tercer cuartil 23,5 en vez de 22, y entonces el IQR sería 8,5 y la cerca superior 36,25. El 95 sigue siendo atípico, pero los números cambian, y por eso hay que decir qué método se usó. Sin el 95 los cuartiles inclusivos son 15 y 20,5, el IQR es 5,5 y las cercas son 6,75 y 28,75.

```python
import statistics as st
d = [12, 15, 15, 16, 18, 20, 22, 25, 95]
q1, q2, q3 = st.quantiles(d, n=4, method="inclusive")
iqr = q3 - q1
print(q1, q2, q3, iqr, q1 - 1.5*iqr, q3 + 1.5*iqr)
print(st.median([abs(x - q2) for x in d]))
```

### Ejemplo 3: varianza poblacional frente a muestral

Tomemos ocho datos: 2, 4, 4, 4, 5, 5, 7 y 9. La suma es 40 y la media es 5. Las desviaciones respecto a 5 son menos 3, menos 1, menos 1, menos 1, 0, 0, 2 y 4, y su suma es cero, como debe ser. Los cuadrados son 9, 1, 1, 1, 0, 0, 4 y 16, que suman 32.

Si estos ocho datos fueran toda la población, la varianza poblacional es 32 entre 8, es decir, 4, y la desviación estándar es 2. Si fueran una muestra, la varianza muestral es 32 entre 7, que da 4,571, y la desviación es 2,138. La diferencia entre ambas desviaciones es de cerca del siete por ciento. Con un millón de datos sería de una millonésima parte.

Con los nueve tiempos de espera, la desviación estándar muestral es 26,01 y la poblacional 24,53. En ambos casos, lo que más pesa en el resultado es el 95.

```python
import statistics as st
x = [2, 4, 4, 4, 5, 5, 7, 9]
print(st.mean(x), st.pvariance(x), st.pstdev(x))
print(st.variance(x), st.stdev(x))
```

### Ejemplo 4: media ponderada y media geométrica

Una asignatura combina tres pruebas: la primera pesa 20 por ciento y se sacó un 6, la segunda pesa 30 por ciento y se sacó un 5, la tercera pesa 50 por ciento y se sacó un 4. La media ponderada es 0,2 por 6 más 0,3 por 5 más 0,5 por 4, es decir, 1,2 más 1,5 más 2,0, que da 4,7. La media simple, que ignora los pesos, daría 5, y sería injusta con el peso real de cada prueba.

Para la geométrica, supón que el precio de un artículo ficticio cambia en tres años con factores 1,20, 0,80 y 1,10, es decir, sube un veinte, baja un veinte y sube un diez por ciento. El factor total es 1,20 por 0,80 por 1,10, que vale 1,056. La media geométrica es la raíz cúbica de 1,056, que da 1,0183: un crecimiento medio de un 1,83 por ciento anual que, repetido tres veces, reproduce el total. La media aritmética de los factores es 1,0333, y si se repitiera tres veces daría 1,1033, un valor falso. Con dos factores, 1,10 y 0,90, el producto es 0,99 y la media geométrica es 0,995, mientras que la aritmética, 1, sugeriría que no hay pérdida.

```python
import math, statistics as st
print(0.2*6 + 0.3*5 + 0.5*4, st.mean([6, 5, 4]))
f = [1.20, 0.80, 1.10]
print(math.prod(f), st.geometric_mean(f), st.mean(f))
```

### Ejemplo 5: tabla de frecuencia acumulada y ECDF

Diez datos ficticios: 1, 2, 2, 3, 3, 3, 4, 4, 4, 4. La tabla se arma contando cada valor. El 1 aparece una vez y la acumulada es 1, con proporción 0,1. El 2 aparece dos veces, la acumulada es 3 y la proporción 0,3. El 3 aparece tres veces, la acumulada es 6 y la proporción 0,6. El 4 aparece cuatro veces, la acumulada es 10 y la proporción 1.

Esa última columna es la ECDF evaluada en cada valor. Para hallar la mediana se busca el primer valor cuya proporción acumulada llegue a 0,5, que es el 3. Para hallar el percentil 90, el primero que llegue a 0,9, que es el 4. Entre dos valores la función es constante, así que su gráfica es una escalera con tantos escalones como datos distintos.

Un histograma con tramos de cinco minutos para los ocho tiempos sin el 95 da cuentas de 1, 4, 2 y 1 en los tramos que empiezan en 10, 15, 20 y 25. Las cuentas suman 8, como debe ser. Cambiar a tramos de tres minutos reorganizaría las barras, y esa sensibilidad es la razón de usar también la ECDF.

```python
from collections import Counter
t = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
acc = 0
for k, c in sorted(Counter(t).items()):
    acc += c
    print(k, c, acc, acc / len(t))
```

### Ejemplo 6: forma de la distribución

Con el mismo procedimiento de momentos descrito antes, los nueve tiempos tienen un coeficiente de asimetría de 2,37 y una curtosis de 6,81, es decir, un exceso de 3,81 sobre el valor 3 de la normal. Sin el 95, los ocho tiempos restantes dan asimetría de 0,37 y curtosis de 2,10. El dato aislado transformó una distribución casi simétrica en una de cola derecha muy marcada.

La lección no es que haya que quitar el dato, sino que estos coeficientes con tan pocos datos son extremadamente sensibles y que hay que mirarlos junto con un dibujo. Otras fórmulas, con correcciones para muestras, darían cifras algo diferentes.

```python
import statistics as st
def momento(v, k):
    m = st.mean(v)
    return sum((a - m)**k for a in v) / len(v)
d = [12, 15, 15, 16, 18, 20, 22, 25, 95]
print(momento(d, 3) / momento(d, 2)**1.5, momento(d, 4) / momento(d, 2)**2)
```

### Ejemplo 7: la correlación solo ve rectas

Primero, las parejas (1, 2), (2, 4), (3, 5), (4, 4), (5, 6) y (6, 9). Los puntos suben con algo de ruido, y el coeficiente de Pearson sale 0,90. Ahora cambia el último punto por (6, 1). La nube ya no sube, y el coeficiente cae a cero a efectos prácticos. Un solo punto cambió una conclusión entera.

Segundo, las equis menos tres, menos dos, menos uno, cero, uno, dos y tres, con la ye igual al cuadrado de la equis. La dependencia es total, pero la correlación sale exactamente cero, porque la parte izquierda de la parábola cancela a la derecha. Si solo calculases r, concluirías que no hay relación.

```python
import math, statistics as st
def corr(a, b):
    ma, mb = st.mean(a), st.mean(b)
    num = sum((p - ma) * (q - mb) for p, q in zip(a, b))
    den = math.sqrt(sum((p - ma)**2 for p in a) * sum((q - mb)**2 for q in b))
    return num / den
print(corr([1,2,3,4,5,6], [2,4,5,4,6,9]))
print(corr([-3,-2,-1,0,1,2,3], [9,4,1,0,1,4,9]))
```

### Ejemplo 8: la paradoja de Simpson con datos ficticios

Se comparan dos tratamientos ficticios, A y B, en 350 casos cada uno. Hay dos tipos de caso: leves y graves. El tratamiento A tuvo éxito en 81 de 87 leves y en 192 de 263 graves. El B, en 234 de 270 leves y en 55 de 80 graves.

Por tipo: en los leves, A logra 81 entre 87, el 93,1 por ciento, y B logra 234 entre 270, el 86,7 por ciento. En los graves, A logra 192 entre 263, el 73,0 por ciento, y B logra 55 entre 80, el 68,8 por ciento. A gana en ambos tipos. En el total, A logra 273 entre 350, el 78,0 por ciento, y B logra 289 entre 350, el 82,6 por ciento. B gana en el total.

La explicación es la mezcla. A recibió muchos más casos graves, 263 contra 80, y los casos graves tienen menos éxito para cualquier tratamiento. Los promedios generales mezclan dos cosas: la calidad del tratamiento y la dificultad de los casos. Decidir cuál lectura vale requiere saber cómo se asignaron los casos, y eso es información de contexto, no de aritmética.

```python
A = {"leve": (81, 87), "grave": (192, 263)}
B = {"leve": (234, 270), "grave": (55, 80)}
for k in A:
    print(k, A[k][0]/A[k][1], B[k][0]/B[k][1])
print(273/350, 289/350)
```

### Ejemplo 9: cuánto engaña un eje truncado

Dos grupos tienen valores 50 y 52. La diferencia relativa es 2 entre 50, el cuatro por ciento. En un gráfico de barras con eje desde cero, la barra B mide 52 y la A mide 50, una proporción de 1,04. Si el eje empieza en 49, las alturas visibles son 3 y 1, y la barra B parece tres veces más alta. El cálculo es 52 menos 49 entre 50 menos 49.

Una comprobación sencilla antes de publicar un gráfico de barras es dividir la altura dibujada entre el valor real. Si las proporciones no coinciden, el eje está recortado. En ese caso, o se parte del cero, o se cambia a un gráfico de puntos donde el eje recortado no distorsiona longitudes.

```python
a, b, base = 50, 52, 49
print(b / a, (b - base) / (a - base), (b - a) / a)
```

## Errores frecuentes y malentendidos

El primer error es creer que «promedio» significa siempre media. En el lenguaje cotidiano se usa para el valor típico, y ese valor típico puede ser una mediana, como ocurre con los ingresos, donde pocas fortunas enormes arrastran la media. Pregunta siempre qué medida se calculó. Una cifra de promedio sin nombre es una cifra a medias.

El segundo error es calcular la media de lo que no se puede promediar. Hacer la media de números de camiseta, de códigos postales o de puestos de una clasificación produce un número que no significa nada. Antes de promediar hay que pensar en la escala de medición. Un error cercano es promediar porcentajes sin ponderar: el promedio de un diez por ciento de un grupo de cien personas y un cincuenta por ciento de un grupo de diez no es el treinta por ciento, porque los grupos pesan distinto.

El tercer error es usar la media aritmética con factores de crecimiento. Si un valor sube un cincuenta por ciento y luego baja un cincuenta, la media aritmética de las variaciones es cero y sin embargo el valor final es un 75 por ciento del inicial. Para factores multiplicativos corresponde la media geométrica.

El cuarto error es dar un centro sin una dispersión. «El tiempo medio fue de 20 minutos» puede describir un servicio muy regular o uno desastroso en el que unos esperan cinco y otros treinta y cinco. La dispersión es lo que distingue un caso del otro.

El quinto error es borrar los atípicos porque no gustan. Un dato extremo puede ser un error, y entonces se corrige, o puede ser lo más importante del conjunto. En riesgos, los casos extremos son a menudo el objeto de estudio. Descartar sin registrar es una forma de manipular los datos, aunque sea sin querer.

El sexto error es olvidar que los cuantiles dependen del método. Dos programas pueden dar un tercer cuartil distinto con los mismos datos, y ninguno se equivoca. Se anota el método y se sigue.

El séptimo error es confundir la desviación estándar con el error o con un rango. Una desviación de 2 no significa que todos los datos estén dentro de dos unidades de la media. Significa que, grosso modo, la distancia típica es de ese orden. Tampoco debe interpretarse sin forma: las reglas del tipo «el 95 por ciento queda a dos desviaciones» valen solo para formas concretas como la campana normal, no en general.

El octavo error es creer que una correlación cercana a cero prueba que no hay relación, o que una correlación alta prueba una causa. La primera se refuta con la parábola; la segunda, con cualquier par de series que crezcan con el tiempo sin tener nada que ver. La correlación mide cuánto se parecen dos listas a una recta, nada más.

El noveno error es dibujar un histograma con un solo ancho de tramo y creer lo que se ve. Una forma que aparece con un ancho y desaparece con otro no es un hallazgo, es un artefacto. Se prueban varios anchos y se comparan con la ECDF.

El décimo error es tratar los datos faltantes como si no existieran. Rellenar con la media reduce la dispersión de forma artificial, y borrar filas incompletas sesga el resumen si los que faltan son distintos de los que están. Lo mínimo es informar cuántos faltan y por qué se cree que faltan.

El undécimo error es leer la paradoja de Simpson como un truco matemático. No hay trucos: hay una variable oculta que se mezcla con la comparación. Siempre que se comparen grupos, hay que preguntarse si los casos de cada grupo son comparables.

El duodécimo error es el visual. Barras con el eje recortado, áreas que se duplican cuando se quería duplicar una altura, ventanas de tiempo elegidas por conveniencia, escalas distintas en paneles que se comparan. Son errores de diseño que parecen hechos de datos.

## Glosario bilingüe

- **Estadística descriptiva / descriptive statistics**: conjunto de métodos para resumir y mostrar datos sin generalizar más allá de ellos.
- **Población y muestra / population and sample**: el conjunto completo de interés y la parte que se observa de él.
- **Variable / variable**: característica que se mide en cada individuo.
- **Media aritmética / arithmetic mean**: suma de los datos dividida entre su número.
- **Mediana / median**: valor que deja la mitad de los datos por debajo y la mitad por encima.
- **Moda / mode**: valor más frecuente.
- **Cuantil, cuartil, percentil / quantile, quartile, percentile**: valores que dejan por debajo una proporción dada de los datos.
- **Rango / range**: máximo menos mínimo.
- **Rango intercuartílico (IQR) / interquartile range**: tercer cuartil menos primer cuartil.
- **Varianza / variance**: promedio de los cuadrados de las desviaciones respecto a la media.
- **Desviación estándar / standard deviation**: raíz cuadrada de la varianza.
- **Desviación absoluta mediana (MAD) / median absolute deviation**: mediana de las distancias a la mediana.
- **Asimetría / skewness**: medida de hacia qué lado se estira la cola.
- **Curtosis / kurtosis**: medida del peso de las colas frente al centro.
- **Histograma / histogram**: gráfico de barras contiguas que cuenta datos por tramos.
- **Función de distribución empírica (ECDF) / empirical cumulative distribution function**: proporción de datos menores o iguales que cada valor.
- **Diagrama de caja / box plot**: dibujo con la caja entre cuartiles, la mediana, los bigotes y los atípicos.
- **Valor atípico / outlier**: dato muy alejado del resto.
- **Robustez / robustness**: poca sensibilidad a datos extremos.
- **Escala nominal, ordinal, de intervalo y de razón / nominal, ordinal, interval and ratio scales**: niveles de información de una medición.
- **Frecuencia absoluta, relativa y acumulada / absolute, relative and cumulative frequency**: conteo, proporción y suma corrida.
- **Media ponderada / weighted mean**: media en la que cada dato tiene un peso.
- **Media geométrica / geometric mean**: raíz n-ésima del producto de n números positivos.
- **Grados de libertad / degrees of freedom**: cantidad de datos que pueden variar libremente tras imponer una condición.
- **Gráfico de dispersión / scatter plot**: nube de puntos de dos variables.
- **Correlación de Pearson / Pearson correlation**: medida de asociación lineal entre menos uno y uno.
- **Paradoja de Simpson / Simpson's paradox**: inversión de una comparación al agrupar o desagrupar subgrupos.
- **Datos faltantes / missing data**: valores no registrados.
- **Eje truncado / truncated axis**: eje que no parte de cero.

## Al terminar podrás

Podrás calcular a mano y con Python la media, la mediana y la moda de un conjunto pequeño, y explicar con tus palabras por qué a veces difieren. Sabrás construir cuartiles, el rango intercuartílico y las cercas de los atípicos, y decir qué método de cálculo usaste.

Podrás distinguir la varianza muestral de la poblacional y justificar la división entre n menos uno con la idea de los grados de libertad. Podrás elegir entre una medida de dispersión clásica y una robusta según el problema.

Podrás leer e interpretar un histograma, un diagrama de caja y una función de distribución empírica, y sabrás qué ventaja y qué límite tiene cada uno. Sabrás armar una tabla de frecuencia acumulada y usarla para encontrar cuantiles.

Podrás decidir qué operaciones tienen sentido según la escala de medición, y escoger entre las medias aritmética, ponderada y geométrica. Podrás calcular una correlación, entender qué no dice y detectar una relación no lineal con un dibujo.

Podrás comparar subgrupos, reconocer una paradoja de Simpson y explicar por qué un promedio global puede contradecir los parciales. Sabrás reportar los datos faltantes y la calidad de un conjunto antes de resumirlo. Por último, podrás revisar un gráfico ajeno con ojo crítico y señalar con precisión qué lo hace engañoso, y dibujar los tuyos de manera honesta.

## El hilo entre las clases

Hay un hilo que cruza todo el bloque y conviene hacerlo explícito. Empieza con la media y la mediana, dos centros que se contestan mutuamente. Esa tensión, entre una medida que usa todos los valores y otra que solo usa el orden, es la semilla de la robustez. Los cuantiles generalizan a la mediana y de ellos salen el IQR, los diagramas de caja, las cercas de los atípicos y la función de distribución empírica.

Por el otro lado, la media genera la desviación. La desviación, al elevar las distancias a potencias más altas, genera la asimetría y la curtosis. Y de la media viene también la corrección de n menos uno, que prepara el terreno para la inferencia. Cada herramienta clásica tiene su gemela robusta: la media y la mediana, la desviación y la MAD o el IQR. Conocerlas por parejas ayuda a recordarlas.

Los dibujos conectan ambas ramas. El histograma deja ver la moda, la asimetría y la curtosis. La ECDF muestra los cuantiles. La caja resume cuartiles y atípicos. El gráfico de dispersión extiende todo a dos variables y trae la correlación. La estadística por subgrupos recuerda que cada resumen depende de a quién se incluye, los datos faltantes recuerdan que depende de quién falta, y las visualizaciones engañosas recuerdan que también depende de cómo se dibuja.

Hacia atrás, el bloque aprovecha B18: la media de unos datos es la contraparte observada de una esperanza y la varianza muestral lo es de la varianza teórica. Hacia delante, abre el camino a las distribuciones continuas, al muestreo y a la inferencia, que preguntan hasta qué punto un resumen de una muestra permite hablar de una población.

## Debates abiertos y límites

Uno de los debates más antiguos es qué medida central es «la correcta». La respuesta honesta es que depende de la pregunta. Si importa el total, como en un reparto, la media es insustituible. Si importa el caso típico, la mediana suele ser mejor. Cada comunidad científica tiene sus costumbres, y conviene conocerlas sin tomarlas por verdades universales.

Otro debate es el del tratamiento de los atípicos. Hay quien defiende reglas automáticas por su transparencia y quien las rechaza porque confunden «raro» con «erróneo». No hay consenso. Lo defendible es declarar la regla antes de mirar los resultados y mostrar el análisis con y sin los casos señalados.

También hay discusión sobre la curtosis. Muchos manuales la describen como la «puntiagudez», y varios autores han señalado que eso es engañoso porque lo que mide es el peso de las colas. Tampoco hay una única definición de los cuantiles y del exceso de curtosis, y el valor concreto depende del paquete y de sus opciones. Las referencias del final son un buen punto de partida para ese debate.

Sobre las escalas de medición, la clasificación clásica en cuatro niveles ha sido criticada por rígida, y hay opiniones enfrentadas sobre si se puede promediar una escala de acuerdo de uno a cinco. Una postura prudente es calcular y reportar la mediana y la distribución completa, y usar la media con aviso.

Los límites del bloque son claros. La estadística descriptiva resume datos, no demuestra nada sobre lo que no se ha medido. No ofrece intervalos de confianza ni contrastes, y no dice si una diferencia es real o es producto del azar de la muestra. Tampoco permite concluir causas. Y como todos los datos de los ejemplos son ficticios, ninguna cifra aquí debe tomarse como un hecho sobre el mundo. Nada de lo explicado sirve para predecir sorteos genuinamente aleatorios: ni un buen resumen de resultados pasados ni una nube de puntos bien dibujada le dan ventaja a nadie sobre un azar bien hecho.

## Cómo estudiar el bloque

Una estrategia que funciona bien es alternar entre mano y máquina. Calcula a mano con conjuntos de menos de diez datos, hasta que la media, la mediana, la desviación y los cuartiles te salgan sin pensar. Después repite con Python para comprobar. Si tu resultado difiere, antes de culpar al programa revisa el método: por ejemplo, la división entre n o n menos uno, o el método de los cuartiles.

Una segunda estrategia es dibujar siempre. Para cada conjunto de datos de los ejercicios, haz un diagrama de puntos, un histograma con dos anchos distintos, una caja y una ECDF, aunque sea a mano. Escribe una frase que describa lo que ves antes de calcular nada. Luego compara tu frase con los números.

Una tercera es la prueba del atípico. Toma un conjunto, añade un dato disparatado y observa qué medidas se mueven y cuáles no. Repite con un dato en el centro. Esa práctica de «probar a romper» construye intuición de robustez más rápido que cualquier lectura.

Una cuarta es coleccionar gráficos engañosos de revistas o medios, sin atribuir intenciones, y escribir qué los hace poco fiables. Redibújalos con honestidad. Es un ejercicio que vale tanto como cualquier problema.

Una sugerencia de ritmo: dedica una semana corta a las diez clases del núcleo, con ejemplos pequeños, y otra a las doce de profundización, con conjuntos algo mayores. Al terminar cada clase, escribe en tres líneas qué pregunta responde, cuál es la idea central y cuál es el error típico. Si no puedes, vuelve a leerla. La autoevaluación del bloque está en un archivo aparte, [AUTOEVALUACION](AUTOEVALUACION.md). Resuélvela sin mirar las respuestas.

Y recuerda el estado del trabajo: las clases de este bloque son fichas por desarrollar. Mientras no existan completas, esta guía es tu material principal y los ejemplos con código son tu laboratorio.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado si cumples estos puntos. Dado un conjunto de al menos diez datos inventados por ti, calculas sin ayuda la media, la mediana, la moda, el rango, los cuartiles, el IQR, la varianza y la desviación estándar, con la versión muestral y la poblacional, y compruebas con Python.

Dibujas el histograma con dos anchos distintos, la caja y la ECDF, y escribes una frase de tres partes sobre centro, dispersión y forma. Señalas los atípicos con la regla de las cercas y explicas qué harías con ellos y qué informarías.

Explicas con una frase por qué la media se mueve más que la mediana ante un dato extremo, y con otra por qué se divide entre n menos uno. Distingues una media aritmética, una ponderada y una geométrica, y eliges la correcta en un caso de notas y en un caso de crecimientos.

Calculas una correlación, reconoces su límite con una relación curva y descartas una conclusión causal. Reconoces una paradoja de Simpson en una tabla por subgrupos. Describes cómo trataste los datos faltantes en un ejemplo. Y revisas un gráfico de barras, indicando si el eje es honesto.

Finalmente, resuelves la autoevaluación con al menos ocho de las diez preguntas bien y explicas con tus palabras las dos que falles. Este criterio es de autocontrol y no equivale a una revisión humana independiente del contenido.

## Referencias

- Tukey, J. W., *Exploratory Data Analysis*, Addison-Wesley, 1977: obra clásica sobre el diagrama de caja y el análisis exploratorio. Consulta en línea no verificada de la edición.
- Anscombe, F. J., «Graphs in Statistics», *The American Statistician*, 1973: artículo clásico que muestra conjuntos con los mismos resúmenes y formas muy distintas. Consulta en línea no verificada.
- Hyndman, R. J. y Fan, Y., «Sample Quantiles in Statistical Packages», *The American Statistician*, 1996: describe las distintas definiciones de cuantil muestral. Consulta en línea no verificada.
- Stevens, S. S., «On the Theory of Scales of Measurement», *Science*, 1946: origen de la clasificación en escalas nominal, ordinal, de intervalo y de razón. Consulta en línea no verificada.
- Huff, D., *How to Lie with Statistics*, 1954: introducción divulgativa a los engaños con gráficos y promedios. Consulta en línea no verificada de la edición.
- Documentación oficial de Python sobre el módulo de estadística: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B20 Distribuciones continuas](../B20/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B22 Muestreo →](../B22/README.md)**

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
