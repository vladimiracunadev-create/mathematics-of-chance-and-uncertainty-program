<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 19 — Distribuciones discretas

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

**[← B18 Variables aleatorias](../B18/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B20 Distribuciones continuas →](../B20/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 19 — Distribuciones discretas](../../assets/diagramas/bloques/B19.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque es un catálogo razonado de modelos para contar. Una distribución discreta es una regla que dice qué valores enteros puede tomar una variable aleatoria y con qué probabilidad toma cada uno. Si lanzas una moneda diez veces y cuentas las caras, el resultado es un número entre cero y diez. La distribución dice cuánto pesa cada uno de esos once números.

En el bloque anterior, [B18](../B18/README.md), aprendiste qué es una variable aleatoria, qué es una función de masa de probabilidad y cómo se calculan una media y una varianza. Aquí damos un paso más. En vez de inventar una regla distinta para cada problema, vemos que muchos problemas distintos comparten la misma estructura. Cuando reconoces la estructura, tienes la fórmula casi gratis.

Piensa en los modelos de este bloque como herramientas de un taller. Un destornillador no sirve para clavar un clavo, y un martillo no sirve para apretar un tornillo. Con las distribuciones pasa igual. La binomial cuenta éxitos en un número fijo de intentos. La geométrica cuenta cuántos intentos hacen falta hasta el primer éxito. La hipergeométrica cuenta éxitos cuando se saca sin devolver. La de Poisson cuenta sucesos que llegan a lo largo del tiempo. Elegir bien la herramienta es la mitad del trabajo.

El bloque tiene tres tramos. El primero presenta las distribuciones clásicas: Bernoulli, binomial, geométrica, binomial negativa, hipergeométrica, Poisson, multinomial y uniforme discreta. El segundo enseña a combinarlas: mezclas, convoluciones y sumas de indicadores. El tercero mira con lupa los casos incómodos: ensayos que no son idénticos, poblaciones pequeñas, datos recortados, exceso de ceros, cálculo exacto con recurrencias y comprobación de supuestos.

La justificación del bloque dice que las distribuciones discretas requieren elección del modelo y supuestos de dependencia. Esa frase es el corazón de todo lo que sigue. Una fórmula correcta aplicada a un problema que no cumple sus supuestos da un número limpio y equivocado. Por eso, en cada modelo preguntaremos qué se supone, cuándo se rompe y cómo se nota.

Una advertencia sobre el estado del trabajo. El temario de las 25 clases está revisado, pero todas son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Esta guía explica lo que se estudiará en cada clase, pero no es una clase terminada ni cuenta con revisión humana independiente. Los ejemplos numéricos de esta guía se calcularon con código antes de escribirlos.

Un último apunte de propósito. Todo el material usa datos ficticios y situaciones neutras: piezas defectuosas, llamadas a una centralita, dados, monedas, cartas. Son modelos de aprendizaje, no instrumentos para decidir apuestas ni inversiones.

## Por qué está en ese lugar de la ruta

El bloque depende de [B18](../B18/README.md), que enseña las variables aleatorias discretas, su función de masa y los conceptos de esperanza y varianza. Sin eso, las distribuciones de este bloque serían una lista de fórmulas para memorizar. Con eso, cada una es una respuesta natural a una pregunta que ya sabes formular.

Piensa en la relación entre un idioma y su vocabulario. B18 te da la gramática: qué es una variable, qué significa que sus probabilidades sumen uno, cómo se resume con un valor medio. B19 te da el vocabulario de uso frecuente, las palabras que aparecen una y otra vez en problemas reales. Quien solo sabe gramática puede construir cualquier frase, pero tarda mucho. Quien conoce el vocabulario reconoce rápido de qué habla el problema.

Hay una segunda razón para este lugar. Las distribuciones discretas son la puerta de entrada a casi todo lo que viene después. Las leyes de los grandes números, el teorema central del límite, la inferencia estadística y los modelos de riesgo usan una y otra vez la binomial y la de Poisson como ejemplos de referencia. Si dominas aquí cómo se suman variables independientes y cómo se aproxima una distribución con otra, los bloques posteriores resultan mucho más ligeros.

También hay una razón de método. Este bloque es el primero en el que el supuesto de independencia pasa a ser protagonista. Hasta ahora, «independiente» era una palabra de definición. Aquí se vuelve una decisión de modelado: ¿puedo suponer que los intentos no se influyen? A veces sí, y la binomial funciona de maravilla. A veces no, como cuando se saca de una urna pequeña sin devolver, y entonces hace falta la hipergeométrica. Aprender a decidir eso es una habilidad que se usa en todo el programa.

Por último, el bloque cierra con ajuste y comprobación de supuestos. Es la primera vez que miramos datos y preguntamos si el modelo les sienta bien. Esa pregunta, en versiones más sofisticadas, vuelve en los bloques de estadística. Conviene plantarla pronto, cuando los cálculos aún son pequeños y se pueden hacer a mano.

## Antes de empezar

Necesitas tener claro lo que enseña [B18](../B18/README.md). En concreto cuatro ideas. Una variable aleatoria discreta toma valores que se pueden listar. Su función de masa asigna a cada valor una probabilidad entre cero y uno, y todas suman uno. La esperanza, o media, es el promedio de los valores ponderado por sus probabilidades. La varianza mide cuánto se alejan los valores de la media, en promedio, al cuadrado.

También ayuda manejar con soltura los números combinatorios. Recuerda que $\binom{n}{k}$, que se lee «n sobre k», cuenta de cuántas maneras se eligen k elementos entre n sin importar el orden. Por ejemplo, de cinco personas se pueden elegir dos de diez maneras distintas. Si esa notación te resulta lejana, repasa los bloques de combinatoria antes de seguir.

Python se usa como cuaderno de comprobación. Basta con tres herramientas: la función `comb` del módulo `math` para los números combinatorios, el módulo `fractions` para trabajar con fracciones exactas y la función `exp` para la exponencial. No hace falta saber programar. Se trata de leer el resultado y compararlo con el tuyo.

Tres hábitos te ayudarán. El primero es escribir la historia del problema antes de elegir la fórmula: ¿qué cuento y qué se repite? El segundo es comprobar que las probabilidades suman uno, algo que detecta muchísimos errores. El tercero es comparar siempre el resultado con la intuición: si te sale que algo muy raro ocurre con probabilidad 0,9, desconfía.

Una nota de notación. Escribimos $X \sim \text{Bin}(n, p)$ para decir «la variable X sigue una distribución binomial con parámetros n y p». El símbolo $\sim$ significa «se distribuye como». Un parámetro es un número que fija cuál miembro de la familia estamos usando. La coma separa la parte entera de la decimal en el texto; en el código se usa el punto.

## Mapa del bloque

El bloque tiene 25 clases en dos fases. La primera, núcleo conceptual, tiene diez clases con las distribuciones clásicas y las dos herramientas de combinación, mezclas y convoluciones. La segunda, profundización y transferencia, tiene quince clases que refinan, generalizan y ponen a prueba lo anterior.

El diagrama siguiente muestra cómo se apoyan las ideas. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  BE[Bernoulli] --> BI[Binomial]
  BE --> GE[Geométrica]
  GE --> BN[Binomial negativa]
  BI --> HI[Hipergeométrica]
  BI --> PO[Poisson]
  BI --> MU[Multinomial]
  UN[Uniforme discreta] --> CA[Categórica]
  BE --> SI[Suma de indicadores]
  SI --> HE[Ensayos heterogéneos]
  HE --> PB[Poisson-binomial]
  GE --> AM[Ausencia de memoria]
  HI --> PF[Poblaciones finitas]
  HI --> HM[Hipergeométrica multivariante]
  BI --> AP[Aproximación binomial-Poisson]
  PO --> AP
  BI --> CV[Convoluciones]
  CV --> MX[Mezclas]
  MX --> MF[Mezclas finitas]
  PO --> TC[Truncamiento y censura]
  PO --> ZE[Exceso de ceros]
  CA --> EM[Distribución empírica]
  CV --> NA[Número de aciertos]
  NA --> RE[Recurrencias]
  EM --> AJ[Ajuste y supuestos]
  RE --> AJ
```

La primera figura es un gráfico de barras de la binomial con diez ensayos y probabilidad 0,3. Sirve de retrato de familia: casi todas las distribuciones discretas que verás tienen una forma parecida, con un pico cerca de la media y colas que bajan hacia los extremos.

![Barras de la binomial con n = 10 y p = 0,3, con la media marcada en 3](../../assets/diagrams/B19/01-forma-de-la-binomial.svg)

Lee la figura con calma. El eje horizontal muestra el número de éxitos, de cero a diez. El eje vertical muestra la probabilidad de cada número. La barra más alta corresponde a tres éxitos y vale 0,267. La línea discontinua marca la media, que también es tres. Fíjate en dos cosas. Primero, que la barra más alta apenas supera un cuarto: aun el resultado más probable ocurre solo en una de cada cuatro repeticiones. Segundo, que la forma no es simétrica, porque p vale 0,3 y no 0,5: la cola derecha es más larga que la izquierda.

La segunda figura es un mapa de elección. Responde a la pregunta práctica de todo el bloque: dado un problema, ¿qué distribución uso? El primer criterio es qué estás contando, no qué fórmula recuerdas.

![Mapa de decisión que parte de qué se cuenta y llega a cada distribución discreta](../../assets/diagrams/B19/02-mapa-de-eleccion.svg)

El mapa se lee de arriba abajo. Si hay un solo intento, es Bernoulli. Si cuentas éxitos en un número fijo de intentos, es binomial cuando cada intento es independiente con la misma probabilidad, e hipergeométrica cuando sacas sin devolver de una población finita. Si cuentas intentos hasta que ocurre algo, es geométrica para el primer éxito y binomial negativa para el r-ésimo. Si cuentas sucesos por unidad de tiempo o de espacio, piensa en Poisson. Si hay varias categorías, es multinomial. Y si todos los valores son igual de probables, uniforme discreta. El mapa no sustituye al criterio, pero evita el error más común: elegir por la fórmula que mejor recuerdas.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B19-C01 — Bernoulli](B19-C01.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C03 — Binomial](B19-C03.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C05 — Geométrica](B19-C05.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C07 — Binomial negativa](B19-C07.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C09 — Hipergeométrica](B19-C09.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C11 — Poisson](B19-C11.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C13 — Multinomial](B19-C13.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C15 — Uniforme discreta](B19-C15.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C17 — Mezclas](B19-C17.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C19 — Convoluciones](B19-C19.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C21 — Indicadores y suma de Bernoulli](B19-C21.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C22 — Binomial y ensayos heterogéneos](B19-C22.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C23 — Poisson-binomial](B19-C23.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C24 — Geométrica y ausencia de memoria](B19-C24.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C25 — Hipergeométrica y poblaciones finitas](B19-C25.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C26 — Hipergeométrica multivariante](B19-C26.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C27 — Aproximaciones binomial-Poisson](B19-C27.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C28 — Truncamiento y censura](B19-C28.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C29 — Distribuciones con exceso de ceros](B19-C29.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C30 — Distribución categórica](B19-C30.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C31 — Distribución discreta empírica](B19-C31.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C32 — Mezclas finitas](B19-C32.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C33 — Distribución del número de aciertos](B19-C33.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C34 — Cálculo exacto con recurrencias](B19-C34.md) | 📝 ficha (por desarrollar) | B18 |
| [B19-C35 — Ajuste y comprobación de supuestos](B19-C35.md) | 📝 ficha (por desarrollar) | B18 |
<!-- clases:fin -->

## Clase por clase

Cada descripción responde a la pregunta que plantea la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Las 25 clases de este bloque son fichas por desarrollar: aquí se describe lo que se estudia, no se afirma que estén escritas.

### B19-C01 — Bernoulli

La pregunta es cómo se describe un único intento con dos resultados posibles. La idea central es la variable de Bernoulli: vale 1 si hay éxito y 0 si no, y el parámetro p es la probabilidad de éxito. Su media es p y su varianza es p(1−p). Un ejemplo es lanzar una moneda y llamar éxito a la cara. Con p = 0,5 la media es 0,5 y la varianza 0,25. Lo que más cuesta es aceptar que «éxito» es solo una etiqueta: puede ser que una pieza salga defectuosa. También cuesta ver que esta variable tan pequeña es el ladrillo con el que se construyen casi todas las demás. Conecta con la binomial, que suma Bernoullis, y con la suma de indicadores del final del bloque.

### B19-C03 — Binomial

La pregunta es cuántos éxitos se obtienen en n intentos. La idea central es que, si los intentos son independientes y todos tienen la misma probabilidad p, la probabilidad de exactamente k éxitos es $\binom{n}{k}p^k(1-p)^{n-k}$. El combinatorio cuenta de cuántas maneras se reparten los k éxitos entre los n intentos. Un ejemplo es diez piezas con probabilidad 0,3 de defecto cada una. La media es np y la varianza es np(1−p). Lo que cuesta es comprobar los dos supuestos, independencia y probabilidad constante, porque la fórmula funciona aunque no se cumplan y da un resultado equivocado. Conecta con Bernoulli, con la hipergeométrica y con la aproximación de Poisson.

### B19-C05 — Geométrica

La pregunta es cuántos intentos hacen falta hasta el primer éxito. La idea central es que fallar k−1 veces seguidas y acertar a la k-ésima tiene probabilidad $(1-p)^{k-1}p$. La media es 1/p. Un ejemplo es tirar un dado hasta ver un seis: con p = 1/6 se esperan seis tiradas en promedio. Lo que cuesta es la convención, porque algunos textos cuentan los fallos y otros los intentos, y las fórmulas cambian en uno. También cuesta aceptar que la media sea 6 y que aun así sea corriente tardar más. Conecta con la binomial negativa, que generaliza a varios éxitos, y con la clase de ausencia de memoria.

### B19-C07 — Binomial negativa

La pregunta es cuántos intentos hacen falta hasta conseguir r éxitos. La idea central es que el último intento debe ser un éxito y que, antes, deben repartirse r−1 éxitos entre los intentos anteriores. La probabilidad de necesitar exactamente t intentos es $\binom{t-1}{r-1}p^r(1-p)^{t-r}$. Un ejemplo es lanzar una moneda hasta tener tres caras: con p = 0,5, necesitar seis lanzamientos tiene probabilidad 0,156. Cuesta distinguirla de la binomial, porque ahora lo fijo es el número de éxitos y lo aleatorio es el número de intentos. Conecta con la geométrica, que es el caso r = 1, y con la binomial por la relación entre «contar éxitos» y «contar intentos».

### B19-C09 — Hipergeométrica

La pregunta es cuántos elementos de un tipo salen cuando se extrae una muestra sin devolverla de una población finita. La idea central es contar casos: elegir k del tipo buscado entre K, y n−k del resto entre N−K, dividido por todas las muestras posibles. Un ejemplo es un lote de 20 piezas con 4 defectuosas, del que se toman 5 al azar. Lo que cuesta es entender por qué ya no es binomial: cada extracción cambia la composición de lo que queda. Conecta con la binomial como límite cuando la población es muy grande, y con las clases de poblaciones finitas y de hipergeométrica multivariante.

### B19-C11 — Poisson

La pregunta es cuántos sucesos ocurren en un intervalo cuando llegan al azar y a un ritmo medio constante. La idea central es que, con tasa media λ (lambda), la probabilidad de observar k sucesos es $e^{-\lambda}\lambda^k/k!$. Un ejemplo son las llamadas a una centralita ficticia, con media de tres por minuto. La media y la varianza valen ambas λ, rasgo que se usa para sospechar de los datos. Lo que cuesta es entender la hipótesis implícita: sucesos independientes, sin agrupación, con tasa estable. Conecta con la binomial mediante la aproximación para sucesos raros y con el truncamiento y el exceso de ceros.

### B19-C13 — Multinomial

La pregunta es cómo se reparten n intentos entre varias categorías, no solo dos. La idea central es una generalización natural de la binomial: la probabilidad de un reparto concreto $(n_1,\dots,n_m)$ es $\frac{n!}{n_1!\cdots n_m!}p_1^{n_1}\cdots p_m^{n_m}$. Un ejemplo es lanzar un dado seis veces y pedir que salga cada cara una vez, que ocurre con probabilidad 0,0154. Cuesta ver que las categorías no son independientes entre sí: si una sube, las demás deben bajar, porque el total es fijo. Conecta con la binomial como caso de dos categorías, con la categórica y con la hipergeométrica multivariante.

### B19-C15 — Uniforme discreta

La pregunta es cómo se modela una situación en la que todos los valores posibles son igual de probables. La idea central es que, con m valores, cada uno pesa 1/m. Un dado justo es el ejemplo de manual. La media es el punto medio de los valores extremos, y la varianza crece con el cuadrado del número de valores. Lo que cuesta es la tentación de usarla por defecto cuando no se sabe nada: decir «no sé» no equivale a decir «todos son igual de probables», y confundir ambas cosas lleva a modelos engañosos. Conecta con la distribución categórica y con los generadores de números aleatorios.

### B19-C17 — Mezclas

La pregunta es qué distribución sigue una variable cuando la población está formada por subgrupos con comportamientos distintos. La idea central es la ley de la probabilidad total: se pondera cada subgrupo por su peso. Un ejemplo es una población donde el 70 % tiene probabilidad de éxito 0,2 y el 30 % tiene 0,8; la probabilidad global de éxito es 0,38. Lo que cuesta es notar que la mezcla no es una binomial con p = 0,38, aunque la media coincida. La mezcla es más dispersa porque guarda la heterogeneidad. Conecta con la clase de mezclas finitas, con el exceso de ceros y con el ajuste de supuestos.

### B19-C19 — Convoluciones

La pregunta es cómo se obtiene la distribución de una suma de variables independientes. La idea central es que la probabilidad de que la suma valga s se obtiene sumando todos los pares de valores que dan s. Un ejemplo es la suma de dos dados: hay un modo de sacar 2, seis modos de sacar 7 y un modo de sacar 12. Cuesta el cálculo, que se hace pesado a mano, y por eso se aprende a organizarlo con tablas y con código. Conecta con la binomial, que es la convolución de Bernoullis, con la suma de Poissons y con el cálculo exacto mediante recurrencias.

### B19-C21 — Indicadores y suma de Bernoulli

La pregunta es cómo calcular la media de un conteo sin conocer toda su distribución. La idea central es escribir el conteo como suma de indicadores, variables que valen 1 o 0, y usar que la esperanza de una suma es la suma de las esperanzas, aunque los indicadores no sean independientes. Un ejemplo es el número esperado de coincidencias al repartir cartas numeradas. Lo que cuesta es distinguir lo que sí requiere independencia, como la varianza, de lo que no la requiere, como la media. Conecta con la binomial, con la hipergeométrica y con la Poisson-binomial.

### B19-C22 — Binomial y ensayos heterogéneos

La pregunta es qué ocurre con el número de éxitos cuando cada intento tiene su propia probabilidad. La idea central es que la media sigue siendo la suma de las probabilidades, pero la varianza es menor que la de una binomial con la misma media, porque la variabilidad entre probabilidades «ayuda» a que el total se concentre. Un ejemplo son tres intentos con probabilidades 0,1, 0,5 y 0,9. Cuesta aceptar que usar la probabilidad media sobrestime la dispersión. Conecta con la clase de Poisson-binomial y con las mezclas.

### B19-C23 — Poisson-binomial

La pregunta es cuál es la distribución exacta de un número de éxitos con probabilidades distintas. La idea central es que se calcula con una recurrencia sencilla: se incorpora un intento a la vez y se actualizan las probabilidades de cada total. Con probabilidades 0,1, 0,5 y 0,9 resultan 0,045, 0,455, 0,455 y 0,045 para 0, 1, 2 y 3 éxitos. Cuesta el cálculo cuando n es grande, y por eso se estudian aproximaciones. Conecta con la binomial como caso particular, con la suma de indicadores y con la clase de recurrencias.

### B19-C24 — Geométrica y ausencia de memoria

La pregunta es si el pasado de una espera cambia lo que queda por esperar. La idea central es que la geométrica no tiene memoria: dado que llevas cuatro fallos, la probabilidad de esperar seis intentos más es la misma que al principio. Un ejemplo es el dado: haber tardado ya mucho en ver un seis no lo vuelve más probable. Cuesta porque choca con la intuición de la «ley de compensación». Conecta con la geométrica, con los procesos que se verán más adelante y con los errores de razonamiento ante secuencias aleatorias.

### B19-C25 — Hipergeométrica y poblaciones finitas

La pregunta es cuándo el hecho de no devolver importa de verdad. La idea central es el factor de corrección: si la muestra es una fracción pequeña de la población, la hipergeométrica se parece a la binomial; si es una fracción grande, la varianza real es menor que la binomial. Un ejemplo es tomar 5 de 20 piezas frente a 5 de 20.000. Cuesta decidir cuándo se puede ignorar la diferencia. Conecta con la hipergeométrica, la binomial y la idea de muestreo con y sin reposición.

### B19-C26 — Hipergeométrica multivariante

La pregunta es cómo se reparten las categorías en una muestra sin reposición cuando hay más de dos tipos. La idea central es contar casos por categoría y dividir entre todas las muestras posibles. Un ejemplo es una urna con bolas de tres colores de la que se extraen varias a la vez. Cuesta el manejo de los combinatorios, que se multiplican. Conecta con la multinomial, que es su versión con reposición, y con la hipergeométrica simple.

### B19-C27 — Aproximaciones binomial-Poisson

La pregunta es cuándo una binomial se puede sustituir por una Poisson. La idea central es que, con n grande y p pequeña, la binomial se parece a una Poisson con λ = np. Un ejemplo es 200 intentos con p = 0,01: la probabilidad exacta de 2 éxitos es 0,2720 y la aproximada, 0,2707. Cuesta cuantificar el error y decidir cuándo la aproximación es aceptable. Conecta con la binomial, con Poisson y con los bloques posteriores sobre límites.

### B19-C28 — Truncamiento y censura

La pregunta es qué hacer cuando los datos observados no incluyen todo el rango. La idea central es distinguir dos casos: truncar es no ver ciertos valores, y censurar es ver que están en un tramo sin saber el valor exacto. Un ejemplo es registrar solo los días con al menos una llamada. Cuesta no confundir ambos casos y recordar que hay que renormalizar las probabilidades. Conecta con Poisson, con el exceso de ceros y con el ajuste de supuestos.

### B19-C29 — Distribuciones con exceso de ceros

La pregunta es qué pasa cuando hay muchos más ceros de los que el modelo clásico espera. La idea central es mezclar un componente que siempre da cero con otro que sigue una distribución habitual. Un ejemplo es una mezcla con 30 % de ceros «estructurales» y una Poisson de media 2: la probabilidad total de cero sube de 0,135 a 0,395. Cuesta distinguir los ceros estructurales de los casuales. Conecta con las mezclas, con Poisson y con el truncamiento.

### B19-C30 — Distribución categórica

La pregunta es cómo se describe un único resultado con varias categorías. La idea central es una lista de probabilidades que suman uno, una por categoría. Es la generalización de Bernoulli a más de dos resultados. Un ejemplo es el color de una bola extraída de una urna con tres colores. Cuesta la notación, porque se puede describir con un vector. Conecta con la multinomial, con la uniforme discreta y con la distribución empírica.

### B19-C31 — Distribución discreta empírica

La pregunta es cómo se construye una distribución a partir de datos, sin suponer una fórmula. La idea central es asignar a cada valor su frecuencia relativa observada. Un ejemplo es registrar 50 tiradas de un dado y calcular la proporción de cada cara. Cuesta aceptar que, con pocos datos, la empírica es ruidosa y difiere de la teórica por puro azar. Conecta con la categórica, con el ajuste de supuestos y con la simulación.

### B19-C32 — Mezclas finitas

La pregunta es cómo se modela una población formada por un número pequeño de subgrupos conocidos. La idea central es combinar las distribuciones de cada subgrupo con sus pesos. La media global es la media ponderada, pero la varianza incluye un término extra que mide cuánto difieren los subgrupos. Un ejemplo es combinar dos distribuciones binomiales con parámetros distintos. Cuesta reconocer los subgrupos cuando no se observan directamente. Conecta con las mezclas, con la binomial heterogénea y con el ajuste.

### B19-C33 — Distribución del número de aciertos

La pregunta es cómo se obtiene y se interpreta la distribución del total de aciertos en un conjunto de intentos, cuando no son todos iguales. La idea central es unir lo visto: suma de indicadores, convolución y recurrencia. Un ejemplo es un cuestionario de preguntas con distinta dificultad. Cuesta mantener ordenados los supuestos de independencia. Conecta con la Poisson-binomial, la convolución y las recurrencias.

### B19-C34 — Cálculo exacto con recurrencias

La pregunta es cómo calcular una distribución exacta sin fórmulas cerradas ni miles de sumas. La idea central es construir la distribución paso a paso, aprovechando que cada paso depende del anterior. Un ejemplo es calcular las probabilidades de la binomial con la relación entre términos consecutivos. Cuesta cuidar los errores numéricos cuando los números son muy pequeños. Conecta con la convolución, la Poisson-binomial y el uso de Python.

### B19-C35 — Ajuste y comprobación de supuestos

La pregunta es cómo saber si un modelo discreto describe bien unos datos. La idea central es comparar las frecuencias observadas con las esperadas y mirar si la diferencia es compatible con el azar. Un ejemplo es contrastar si los conteos de llamadas por minuto se parecen a una Poisson. Cuesta resistir la tentación de forzar el modelo, y recordar que un buen ajuste no demuestra que el mecanismo sea el supuesto. Conecta con la distribución empírica, la dispersión de Poisson y los bloques de inferencia.

## Conceptos clave paso a paso

### Una distribución es una historia, no una fórmula

Antes de escribir nada, cuenta la historia del problema. «Hago diez intentos independientes y cuento cuántos salen bien» es una historia binomial. «Repito hasta que salga bien» es una historia geométrica. Cada distribución es el resultado matemático de una historia concreta. Cuando la historia cambia, cambia la distribución, aunque los números parezcan los mismos.

La analogía es una receta. La fórmula es la lista de pasos, pero lo que importa es el plato que quieres cocinar. Si te equivocas de plato, seguir bien la receta no te salva. El límite de la analogía es que en matemáticas puedes comprobar la historia: pregúntate si los intentos son independientes, si p es constante y si el número de intentos está fijado de antemano.

### Éxito, fracaso y la variable de Bernoulli

Un intento con dos resultados se codifica con 1 (éxito) y 0 (fracaso). La probabilidad de éxito es p y la de fracaso es 1−p, que se escribe también q. La media vale p, porque es el promedio de un 1 con peso p y un 0 con peso 1−p. La varianza vale p(1−p), que es máxima cuando p es 0,5 y se acerca a cero cuando p es muy cercana a 0 o a 1. Tiene sentido: un intento casi seguro tiene poca incertidumbre.

### De Bernoulli a binomial: contar maneras

Para obtener k éxitos en n intentos hay que fijar dos cosas. Cada ordenación concreta de k éxitos y n−k fracasos tiene la misma probabilidad, $p^k(1-p)^{n-k}$. Y el número de ordenaciones distintas es $\binom{n}{k}$. Se multiplican y listo. Por eso la binomial no es un truco, sino una consecuencia de contar.

Su media es np y su varianza np(1−p). Una forma de verlo sin fórmulas: la binomial es la suma de n variables de Bernoulli, la media de una suma es la suma de las medias, y para variables independientes lo mismo vale para las varianzas.

### Esperar frente a contar

Hay dos preguntas distintas que se confunden con facilidad. Contar es fijar el número de intentos y preguntar cuántos éxitos hubo: binomial. Esperar es fijar el número de éxitos y preguntar cuántos intentos hicieron falta: geométrica si el éxito es uno, binomial negativa si son r. La diferencia es qué queda fijo y qué es aleatorio. En la primera, el número de intentos es fijo y los éxitos son aleatorios. En la segunda, los éxitos son fijos y los intentos son aleatorios.

### Con reposición frente a sin reposición

Si sacas una bola de una urna y la devuelves, cada extracción es idéntica a la anterior y las extracciones son independientes. Es el mundo binomial. Si no la devuelves, la composición cambia. La primera bola roja que sale vuelve menos probable otra roja, así que las extracciones dejan de ser independientes. Es el mundo hipergeométrico.

Cuando la población es enorme, quitar unas pocas bolas apenas cambia la composición, y las dos distribuciones casi coinciden. Esto es lo que justifica usar binomial en encuestas a poblaciones grandes. Cuando la población es pequeña, la diferencia importa.

### Sucesos raros y la llegada de Poisson

Imagina dividir un minuto en muchísimos trocitos y suponer que en cada trocito puede llegar una llamada con probabilidad minúscula. El número de llamadas en el minuto es una binomial con n enorme y p diminuta. En el límite, con np = λ fijo, esa binomial se convierte en una Poisson. Esta es la idea tras la aproximación y también tras el uso de Poisson para contar sucesos en un intervalo.

Los supuestos son tres: los sucesos llegan de uno en uno, son independientes entre sí y la tasa es estable. Si hay ráfagas, la varianza real supera a la media, y la Poisson se queda corta.

### Suma de variables y convolución

Cuando sumas dos variables independientes, la distribución de la suma sale de recorrer todos los pares de valores que dan ese total. A esa operación se la llama convolución. Sirve para entender por qué la suma de dos binomiales independientes con el mismo p es otra binomial, y por qué la suma de dos Poisson independientes es otra Poisson con la tasa sumada. También explica por qué la suma de dos dados tiene forma de triángulo.

### Mezclar no es sumar

Una suma combina variables que ocurren a la vez. Una mezcla elige una de varias distribuciones al azar y luego observa solo esa. La mezcla se calcula ponderando: la probabilidad de cada valor es la suma, sobre los subgrupos, de peso por probabilidad dentro del subgrupo. Un buen ejemplo es un grupo en que unos aciertan casi siempre y otros casi nunca: el promedio puede esconder que nadie se parece a él.

### Linealidad de la esperanza

La media de una suma es la suma de las medias, siempre, sin necesitar independencia. Esta propiedad es una de las más útiles de la probabilidad. Permite calcular la media de un conteo complicado escribiéndolo como suma de indicadores y sumando probabilidades sencillas. Ojo: la varianza de una suma solo es la suma de las varianzas si las variables no se influyen entre sí.

### Modelo, supuesto y comprobación

Un modelo es una simplificación con supuestos. Un supuesto es una afirmación que aceptamos para poder calcular. La comprobación es el paso en que miramos si esa afirmación es razonable para los datos. En este bloque aparecen tres comprobaciones básicas: sumar probabilidades y ver que dan uno, comparar la media con la varianza cuando se esperan iguales y comparar frecuencias observadas con esperadas.

## Ejemplos guiados

Todas las cifras de estos ejemplos se obtuvieron ejecutando código antes de escribirlas. Sigue cada paso con lápiz y compara al final.

### Ejemplo 1: piezas defectuosas con la binomial

Una máquina produce piezas y cada una sale defectuosa con probabilidad 0,3, de forma independiente. Se examinan diez. ¿Cuál es la probabilidad de encontrar exactamente tres defectuosas?

Paso 1: identifica la historia. Hay diez intentos independientes con p constante, así que $X \sim \text{Bin}(10; 0{,}3)$. Paso 2: cuenta las ordenaciones, $\binom{10}{3} = 120$. Paso 3: calcula $0{,}3^3 = 0{,}027$ y $0{,}7^7 = 0{,}0823543$. Paso 4: multiplica 120 por 0,027 por 0,0823543 y obtienes 0,2668. Es la barra más alta de la primera figura.

Para «como máximo tres» se suman las probabilidades de 0, 1, 2 y 3, y resulta 0,6496. La media es np = 3 y la varianza es np(1−p) = 2,1. La comprobación en Python devuelve esos valores.

```python
from math import comb
b = lambda n, p, k: comb(n, k) * p**k * (1 - p)**(n - k)
print(round(b(10, 0.3, 3), 4), round(sum(b(10, 0.3, k) for k in range(4)), 4))
```

### Ejemplo 2: esperar un seis y la ausencia de memoria

Se tira un dado justo hasta que sale un seis. Aquí p = 1/6. ¿Cuál es la probabilidad de que el primer seis llegue exactamente en la cuarta tirada? Hay que fallar tres veces y acertar una: (5/6)³·(1/6) = 125/1296, que es 0,0965. La media es 1/p = 6 tiradas.

Ahora la ausencia de memoria. La probabilidad de necesitar más de 4 tiradas es (5/6)⁴ = 0,4823, y la de necesitar más de 10 es (5/6)¹⁰ = 0,1615. Dado que ya llevas 4 fallos, la probabilidad de superar las 10 tiradas es el cociente, 0,1615/0,4823 = 0,3349. Y la probabilidad de necesitar más de 6 tiradas desde cero es (5/6)⁶, también 0,3349. Coinciden: el pasado de fallos no se acumula como una deuda a favor del seis.

### Ejemplo 3: lote pequeño y muestra sin reposición

Un lote ficticio tiene 20 piezas, 4 de ellas defectuosas. Se extraen 5 sin devolverlas. ¿Cuál es la probabilidad de encontrar exactamente 1 defectuosa?

Casos favorables: elegir 1 defectuosa entre 4, que son 4 maneras, y 4 buenas entre 16, que son 1820 maneras. Casos totales: elegir 5 entre 20, que son 15504. La probabilidad es 4·1820/15504 = 455/969 = 0,4696. Las probabilidades para 0, 1, 2, 3 y 4 defectuosas son 0,2817, 0,4696, 0,2167, 0,0310 y 0,0010, y suman 1. La media es 5·4/20 = 1.

Si por error usaras una binomial con p = 4/20 = 0,2 y n = 5, obtendrías 0,4096 para una defectuosa. La diferencia, de más de seis puntos, aparece porque la población es pequeña y las extracciones no son independientes.

### Ejemplo 4: Poisson y su aproximación a la binomial

En una centralita ficticia llegan en promedio 3 llamadas por minuto. Con Poisson, la probabilidad de un minuto sin llamadas es e⁻³ = 0,0498. La probabilidad de cinco o más es 0,1847.

Ahora la aproximación. Con 200 intentos y p = 0,01, la media es np = 2. La binomial da P(X=2) = 0,2720 y la Poisson con λ = 2 da 0,2707. Para cero éxitos son 0,1340 y 0,1353. Las diferencias aparecen en el tercer decimal, así que la aproximación es buena. Con n = 5 y p = 0,2 sería peor, porque n no es grande ni p pequeña.

### Ejemplo 5: la binomial negativa

Se lanza una moneda justa hasta obtener tres caras. ¿Cuál es la probabilidad de necesitar exactamente seis lanzamientos? El sexto lanzamiento debe ser cara, y en los cinco anteriores debe haber exactamente dos caras. Hay $\binom{5}{2} = 10$ maneras. La probabilidad es 10·0,5³·0,5³ = 10/64 = 0,15625. La media de intentos es r/p = 3/0,5 = 6.

### Ejemplo 6: convolución de dos dados y multinomial

Para la suma de dos dados, la cuenta por pares da 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1 casos sobre 36 para las sumas de 2 a 12. La suma 7 tiene 6/36 = 0,1667. Es una convolución: cada total se obtiene sumando todos los pares que lo dan.

Con la multinomial, la probabilidad de que seis lanzamientos de un dado muestren cada cara exactamente una vez es 6!/6⁶ = 720/46656 = 0,0154. Y con diez intentos, probabilidades 0,5, 0,3 y 0,2 y reparto 5, 3, 2, el valor es 10!/(5!·3!·2!)·0,5⁵·0,3³·0,2² = 2520·0,03125·0,027·0,04 = 0,0851.

### Ejemplo 7: heterogeneidad, mezcla y exceso de ceros

Tres intentos con probabilidades 0,1, 0,5 y 0,9. La recurrencia, añadiendo un intento a cada paso, da 0,045, 0,455, 0,455 y 0,045 para 0, 1, 2 y 3 éxitos. La media es 1,5 y la varianza es la suma de p(1−p), que es 0,09+0,25+0,09 = 0,43. Una binomial con n = 3 y p = 0,5, con la misma media, tendría varianza 0,75. La heterogeneidad reduce la dispersión.

Una mezcla distinta: el 70 % de los casos tiene p = 0,2 y el 30 % tiene p = 0,8. La probabilidad global de éxito es 0,7·0,2+0,3·0,8 = 0,38. En dos intentos de un mismo individuo, la probabilidad de dos éxitos es 0,7·0,04+0,3·0,64 = 0,22, mientras que una binomial con p = 0,38 daría 0,1444. La mezcla guarda la correlación que aparece cuando los intentos pertenecen a la misma persona.

Por último, un exceso de ceros: con 30 % de ceros estructurales y el 70 % restante siguiendo Poisson con media 2, la probabilidad de cero es 0,3 + 0,7·0,1353 = 0,3947, mucho mayor que el 0,1353 de una Poisson pura. Si observas solo valores positivos (truncamiento en cero), la probabilidad de 1 pasa a ser 0,2707/(1−0,1353) = 0,3130.

```python
from math import exp, factorial
po = lambda l, k: exp(-l) * l**k / factorial(k)
print(round(0.3 + 0.7 * po(2, 0), 4), round(po(2, 1) / (1 - po(2, 0)), 4))
```

## Errores frecuentes y malentendidos

- **Aplicar la binomial sin comprobar la independencia.** Es el error más común. Si los intentos se influyen, la fórmula sigue dando un número, pero ese número no responde a tu problema.
- **Confundir «contar éxitos» con «contar intentos».** Pregunta siempre qué está fijo y qué es aleatorio. La binomial fija intentos; la binomial negativa fija éxitos.
- **Olvidar la convención de la geométrica.** Algunos textos cuentan los intentos hasta el éxito y otros los fracasos antes del éxito. Las fórmulas se desplazan en uno. Anota cuál usas.
- **Creer que una racha de fallos «deja una deuda».** La geométrica no tiene memoria. La falacia del jugador surge de pensar que el azar compensa. Lo que se compensa es la proporción a largo plazo, no cada tirada.
- **Usar binomial con muestras grandes sin reposición.** Si la muestra es una fracción apreciable de la población, la hipergeométrica es la correcta y la binomial sobrestima la varianza.
- **Aplicar Poisson cuando hay ráfagas.** Si los datos muestran una varianza mucho mayor que la media, hay agrupación y la Poisson no ajusta.
- **Usar la probabilidad media en ensayos heterogéneos.** La media coincide, pero la dispersión no.
- **Suponer que una mezcla es una binomial.** Una mezcla de subgrupos tiene más dispersión que una binomial con la misma media.
- **Confundir «no sé» con «uniforme».** La uniforme es un supuesto fuerte, no una confesión de ignorancia.
- **Tomar un buen ajuste como prueba del mecanismo.** Que unos datos se parezcan a una Poisson no demuestra que los sucesos sean independientes.
- **Olvidar que las probabilidades deben sumar uno.** Es la comprobación más barata y detecta muchos fallos de cálculo.
- **Confundir truncar con censurar.** Truncar es no ver ciertos valores. Censurar es ver que están en un tramo sin su valor exacto.

## Glosario bilingüe

- **Variable de Bernoulli / Bernoulli variable**: variable que vale 1 con probabilidad p y 0 con probabilidad 1−p.
- **Ensayo / trial**: un intento individual del experimento.
- **Éxito y fracaso / success and failure**: etiquetas de los dos resultados de un ensayo.
- **Distribución binomial / binomial distribution**: número de éxitos en n ensayos independientes con probabilidad p constante.
- **Distribución geométrica / geometric distribution**: número de ensayos hasta el primer éxito.
- **Binomial negativa / negative binomial**: número de ensayos hasta el r-ésimo éxito.
- **Hipergeométrica / hypergeometric**: número de éxitos en una muestra sin reposición de una población finita.
- **Distribución de Poisson / Poisson distribution**: número de sucesos en un intervalo con tasa media λ.
- **Multinomial / multinomial**: reparto de n ensayos entre varias categorías.
- **Uniforme discreta / discrete uniform**: todos los valores con la misma probabilidad.
- **Función de masa / probability mass function**: probabilidad de cada valor de una variable discreta.
- **Parámetro / parameter**: número que fija el miembro concreto de una familia de distribuciones.
- **Convolución / convolution**: operación que da la distribución de una suma de variables independientes.
- **Mezcla / mixture**: distribución obtenida al elegir al azar entre varias distribuciones.
- **Indicador / indicator**: variable que vale 1 si ocurre un suceso y 0 si no.
- **Ausencia de memoria / memorylessness**: propiedad por la que el pasado de una espera no cambia el futuro.
- **Truncamiento / truncation**: no observar valores fuera de un rango.
- **Censura / censoring**: saber solo que un valor cae en un tramo.
- **Exceso de ceros / zero inflation**: más ceros de los que predice el modelo base.
- **Distribución empírica / empirical distribution**: frecuencias relativas observadas en datos.
- **Recurrencia / recurrence**: fórmula que calcula cada término a partir de los anteriores.

## Al terminar podrás

- Identificar la historia de un problema y elegir entre Bernoulli, binomial, geométrica, binomial negativa, hipergeométrica, Poisson, multinomial y uniforme.
- Calcular probabilidades exactas con la fórmula de cada modelo y comprobar que suman uno.
- Obtener la media y la varianza de cada modelo y explicar qué dicen.
- Escribir un conteo como suma de indicadores y usar la linealidad de la esperanza.
- Calcular la distribución de una suma de variables independientes mediante una convolución.
- Explicar por qué una mezcla no es lo mismo que una suma ni que una binomial con la media promedio.
- Decidir cuándo la aproximación de Poisson a la binomial es razonable y cuánto error comete.
- Distinguir truncamiento de censura y reconocer un exceso de ceros.
- Construir una distribución empírica a partir de datos y compararla con un modelo.
- Escribir en Python una comprobación breve de cada resultado importante.

## El hilo entre las clases

Todo el bloque nace de una variable muy pequeña, la de Bernoulli. Cuando repites el intento n veces y cuentas los éxitos, nace la binomial. Cuando esperas hasta el primer éxito, nace la geométrica, y cuando esperas hasta el r-ésimo, la binomial negativa. Cuando dejas de devolver lo extraído, la binomial se transforma en hipergeométrica. Cuando el número de intentos es enorme y la probabilidad pequeña, la binomial se transforma en Poisson. Cuando hay más de dos categorías, la binomial se transforma en multinomial.

La segunda mitad del bloque cambia la pregunta. En vez de «qué distribución es esta», se pregunta «qué pasa si combino distribuciones o si algún supuesto falla». Las convoluciones suman, las mezclas ponderan, los indicadores simplifican medias y la recurrencia calcula lo exacto. Los ensayos heterogéneos y la Poisson-binomial rompen la condición de p constante. La hipergeométrica en poblaciones finitas rompe la independencia. El truncamiento, la censura y el exceso de ceros rompen la observación completa.

Por último, la distribución empírica y el ajuste de supuestos cierran el círculo. Después de aprender modelos, se vuelve a los datos y se pregunta cuál de ellos describe mejor lo observado. Ese movimiento, de datos a modelo y de modelo a datos, es el tema del programa en bloques posteriores. Aquí lo practicas en pequeño.

## Debates abiertos y límites

Un primer límite es que ningún modelo discreto es «el verdadero». Una moneda real no es exactamente una Bernoulli con p = 0,5: es una aproximación útil. Lo importante es saber si la aproximación es suficiente para la decisión que se quiere tomar.

Segundo, la elección entre modelos competidores no siempre tiene respuesta única. Datos con exceso de varianza pueden describirse con una mezcla, con una binomial negativa o con efectos de grupo. Cada una cuenta una historia distinta y con pocos datos no se pueden distinguir. Conviene tener la humildad de decir que los datos son compatibles con varias historias.

Tercero, las aproximaciones tienen regiones de validez que se discuten. Las reglas del tipo «n grande y p pequeña» son orientativas, y el error depende de la cantidad que se quiera calcular. Verifica con el cálculo exacto cuando sea posible.

Cuarto, la independencia rara vez es exacta en datos reales. Se supone por comodidad y se comprueba por prudencia. Cuando hay dependencia, los modelos de este bloque pueden subestimar la incertidumbre.

Por último, la IA y la computación cuántica no predicen sorteos genuinamente aleatorios. Un modelo discreto describe las frecuencias a largo plazo, no el resultado de un intento. Nada de lo que se estudia aquí sirve para anticipar el resultado de un sorteo ni constituye consejo de apuesta o inversión.

## Cómo estudiar el bloque

Empieza por las diez clases del núcleo, en el orden de la tabla, porque cada una usa las anteriores. Antes de leer la fórmula de una distribución, escribe con tus palabras la historia que cuenta. Después deduce la fórmula tú mismo con un caso pequeño, por ejemplo n = 3, y solo entonces comprueba con el texto.

En cada clase, haz tres cosas. Resuelve un ejemplo a mano. Verifícalo con un fragmento corto de Python. Y escribe una frase que empiece con «Este modelo falla cuando…». Esa frase es la más valiosa, porque te entrena para reconocer cuándo no aplicar la fórmula.

Reserva la segunda fase para después. Las clases de profundización asumen que ya dominas las ocho distribuciones básicas. Si te atascas en la Poisson-binomial o en las recurrencias, vuelve a la suma de indicadores: casi siempre allí está la clave.

Cada pocas clases, haz un repaso con el mapa de elección y tapa los nombres de las distribuciones. Inventa una situación para cada hoja del mapa. Y al final del bloque, contesta la [autoevaluación](AUTOEVALUACION.md) sin mirar las respuestas. Calcula, en lo posible, a mano y verifica con código. Si fallas una pregunta, relee la sección correspondiente y vuelve a intentarla al día siguiente.

## Para dar el bloque por cerrado

Puedes considerar el bloque cerrado cuando cumplas lo siguiente. Dado un problema nuevo, escribes su historia y eliges el modelo sin mirar la lista. Calculas probabilidades exactas con la fórmula y verificas que suman uno. Puedes explicar con tus palabras la diferencia entre binomial e hipergeométrica y entre binomial y binomial negativa. Sabes decir cuándo una aproximación es aceptable. Reconoces un conteo que se puede escribir como suma de indicadores. Distingues una mezcla de una suma. Y has respondido la autoevaluación con al menos ocho aciertos de diez, razonando cada respuesta.

Una condición adicional, que no depende de ti: las clases de este bloque son fichas por desarrollar, y una guía como esta no pasa a «completa» sin una revisión humana independiente. Hasta entonces, cierra el bloque para ti, pero no lo des por certificado.

## Referencias

- Feller, W., *An Introduction to Probability Theory and Its Applications*, volumen 1: tratado clásico que desarrolla las distribuciones discretas y sus aproximaciones. Consulta en línea no verificada de la edición concreta.
- Ross, S., *A First Course in Probability*: texto introductorio con capítulos sobre variables aleatorias discretas, binomial, Poisson e hipergeométrica. Consulta en línea no verificada de la edición vigente.
- Blitzstein, J. y Hwang, J., *Introduction to Probability*: libro de texto con tratamiento intuitivo de indicadores, historias de distribuciones y convoluciones. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos `math` y `fractions`: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B18 Variables aleatorias](../B18/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B20 Distribuciones continuas →](../B20/README.md)**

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
