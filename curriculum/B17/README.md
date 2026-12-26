<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 17 — Probabilidad condicional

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

**[← B16 Probabilidad clásica](../B16/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B18 Variables aleatorias →](../B18/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 17 — Probabilidad condicional](../../assets/diagramas/bloques/B17.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia una pregunta que hacemos todo el tiempo sin darnos cuenta: ¿cuánto cambia lo que creemos cuando recibimos una pista? Si sabes que ha llovido por la mañana, la probabilidad de encontrar el suelo mojado sube. Si sabes que un análisis ha dado positivo, la probabilidad de que algo ocurra se mueve. Esa idea, la de ajustar una probabilidad cuando se conoce un dato nuevo, se llama probabilidad condicional.

Hasta ahora, en el bloque anterior, la probabilidad de un suceso se calculaba contando casos favorables entre casos posibles, y todos los casos se miraban a la vez. Aquí cambiamos el punto de vista. Ya no miramos todo el universo de posibilidades. Miramos solo la parte que sigue siendo compatible con lo que sabemos. Es como entrar en una biblioteca enorme y decidir, de pronto, que solo vas a mirar una estantería. Las preguntas son las mismas, pero el conjunto sobre el que contestas es más pequeño.

El bloque tiene un hilo claro. Primero se define el condicionamiento y se aprende a leerlo con tablas y con árboles, que son dos maneras de ver lo mismo. Después aparece el resultado más famoso del tema, el teorema de Bayes, que permite darle la vuelta a una probabilidad condicionada: pasar de «si ocurre A, qué tan probable es B» a «si ocurre B, qué tan probable es A». Esa vuelta parece un truco menor y es, en realidad, la base de casi todo el razonamiento con datos.

La segunda mitad del bloque pone a prueba esa herramienta. Se estudian las pruebas diagnósticas, con su sensibilidad y su especificidad, y se ve por qué un resultado positivo en una prueba muy buena puede significar poco cuando la condición buscada es rara. Se estudian las trampas del razonamiento: la paradoja de Simpson, en la que una tendencia que aparece en cada grupo se invierte al juntarlos; el problema de Monty Hall, en el que casi todo el mundo se equivoca de entrada; y los colisionadores, en los que condicionar crea relaciones que no existían.

También se introducen los odds, que son una forma de hablar de probabilidades más cómoda para actualizar creencias, y las razones de verosimilitud, que miden cuánto pesa una pista. El bloque termina con ideas que miran hacia delante: redes bayesianas elementales, datos faltantes, condicionar sobre sucesos de probabilidad cero y calibración de probabilidades.

Este documento es una guía de estudio. No sustituye a las clases, sino que explica con calma qué se estudia en cada una, cómo se conectan y qué se espera que domines al final. Todos los casos son ficticios. Cuando aparece un número, se ha comprobado con código antes de escribirlo. Nada de lo que verás es una recomendación médica, financiera ni de apuestas: son ejercicios para aprender a razonar.

Una advertencia sobre el estado del trabajo. El temario de las veinticuatro clases está revisado, pero todavía son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí describe lo que se estudiará en cada clase; no debe leerse como una clase terminada ni revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

B17 tiene un prerrequisito de bloque: [B16](../B16/README.md), dedicado a la probabilidad clásica. Allí se aprende a medir la incertidumbre cuando todos los resultados elementales son igual de probables: se cuenta lo favorable y se divide entre lo posible. Sin esa base no hay nada que condicionar. No se puede hablar de «la probabilidad de A sabiendo B» si todavía no se tiene claro qué es la probabilidad de A, qué es un espacio de resultados y cómo se combinan sucesos con las palabras «y», «o» y «no».

Piensa en la probabilidad clásica como una fotografía. Describe el mundo tal como es antes de saber nada más. La probabilidad condicional es el paso siguiente: es una fotografía recortada, el mismo paisaje encuadrado de otra manera tras recibir una pista. Por eso va justo después.

Hay una segunda razón de orden. La probabilidad condicional es el punto en el que la probabilidad deja de ser un juego de dados y se convierte en una herramienta de razonamiento sobre el mundo real. Los dados rara vez te preguntan algo del estilo «dado que el resultado es par». La vida sí: «dado que la prueba salió positiva», «dado que la persona es de este grupo», «dado que el cliente no pagó la última cuota». Casi todo lo que se estudiará después, desde variables aleatorias hasta inferencia estadística, usa condicionamiento en alguna parte.

Una tercera razón es de método. La justificación del bloque dice que el condicionamiento y la inferencia requieren ejercicios de tasas base y fallos de interpretación. Es una forma sobria de decir que aquí se cometen los errores de razonamiento más conocidos de toda la probabilidad, y que conviene cometerlos pronto, en ejercicios ficticios, para reconocerlos después en situaciones reales. Confundir «la probabilidad de A dado B» con «la probabilidad de B dado A» es probablemente el error más extendido de la estadística aplicada, y se arregla con práctica deliberada más que con memoria.

Por último, el bloque abre la puerta a lo que sigue: la independencia, las variables aleatorias, las distribuciones y la estadística bayesiana. Si algún día quieres entender qué significa que un modelo esté «calibrado», o por qué un resultado «significativo» no equivale a una hipótesis probable, el camino pasa por aquí.

## Antes de empezar

Necesitas lo que se vio en B16: saber qué es un suceso, calcular probabilidades por conteo, entender la probabilidad de la unión y del complemento, y manejar fracciones, decimales y porcentajes con comodidad. Si dudas de cómo se pasa de una fracción a un porcentaje, repasa B01, que es el bloque de aritmética del programa.

Antes de las clases conviene tener a mano cuatro hábitos.

El primero es poner nombre a las cosas. En problemas de condicionamiento, casi todos los fallos vienen de no tener claro cuál es el suceso que se calcula y cuál es el dato conocido. Escribe siempre «quiero saber la probabilidad de esto, sabiendo esto otro». Ese orden de palabras decide el problema.

El segundo hábito es el de traducir porcentajes a personas. Decir «el uno por ciento tiene la condición» cuesta imaginarlo. Decir «de cada cien personas, una la tiene» se entiende de inmediato. Veremos que el truco de imaginar un grupo concreto, de mil o de diez mil personas, hace que muchos problemas difíciles se vuelvan casi evidentes.

El tercero es dibujar. Un árbol o una tabla tardan un minuto en hacerse y ahorran muchos errores. Las dos figuras de este documento son ejemplos de ese dibujo.

El cuarto es comprobar con código. En el bloque se usa Python como cuaderno de comprobación, nunca como obstáculo. Los fragmentos son cortos y se apoyan en el módulo de fracciones exactas, que evita errores de redondeo, y en simulaciones muy sencillas con números aleatorios. Si no sabes programar, basta con leer el resultado y compararlo con el tuyo.

Una nota de notación. Escribiremos $P(A)$ para «la probabilidad de A», que es un número entre 0 y 1. Escribiremos $P(A \mid B)$ para «la probabilidad de A sabiendo que ha ocurrido B»; la barra vertical se lee «dado» o «condicionado a». El símbolo $\cap$ significa «y a la vez» (intersección) y $\cup$ significa «o» (unión). La letra con una raya o con el signo $^c$ indica el complementario, es decir, «no A». Cada símbolo nuevo se explica la primera vez que aparece, y el glosario del final recoge los términos en español y en inglés, útiles para leer fuentes en ese idioma.

Una cuestión de ánimo. Es normal que el condicionamiento incomode. Estudios clásicos de psicología del razonamiento muestran que personas con formación, incluidos profesionales sanitarios, se equivocan con estos problemas cuando se presentan con porcentajes. Equivocarse al principio no indica falta de capacidad. Indica que el cerebro no viene de fábrica con esta herramienta, y que se aprende. Para aprender bien, primero la intuición, luego la definición, después el ejemplo y, por último, el error típico.

## Mapa del bloque

El bloque tiene veinticuatro clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases: condicionamiento, Bayes, tablas de contingencia, árboles, odds, independencia condicional, paradoja de Simpson, Monty Hall, tasas base y probabilidades posteriores. Son las ideas centrales y los problemas clásicos. La segunda fase, llamada profundización y transferencia, reúne catorce clases que formalizan lo anterior (regla de la multiplicación, particiones, Bayes con varias hipótesis), lo aplican a pruebas diagnósticas y lo extienden hacia las redes bayesianas, los datos faltantes, los límites del condicionamiento y la calibración.

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  CO[Condicionamiento] --> RM[Regla de la multiplicación]
  CO --> TC[Tablas de contingencia]
  CO --> AR[Árboles]
  RM --> PA[Particiones y probabilidad total]
  PA --> BA[Bayes]
  TC --> BA
  AR --> BA
  BA --> B3[Bayes con varias hipótesis]
  BA --> OD[Odds]
  OD --> RV[Razones de verosimilitud]
  RV --> OP[Odds previas y posteriores]
  BA --> TB[Tasas base]
  TB --> SE[Sensibilidad y especificidad]
  SE --> PD[Pruebas diagnósticas y prevalencia]
  PD --> FP[Falsos positivos en eventos raros]
  CO --> IC[Independencia condicional]
  IC --> VL[Variable latente]
  IC --> CL[Colisionadores]
  CL --> RB[Redes bayesianas elementales]
  TC --> SI[Paradoja de Simpson]
  BA --> MH[Monty Hall]
  BA --> PP[Probabilidades posteriores]
  PP --> CA[Calibración]
  TC --> DF[Datos faltantes]
  CO --> CZ[Probabilidad cero como límite]
```

El orden de estudio no es exactamente el de las flechas, sino el de la secuencia de la tabla de clases. Los identificadores del núcleo avanzan de dos en dos (C01, C03, C05 y así hasta C19) y los de la profundización avanzan de uno en uno (C21 a C34). Es un detalle de la numeración heredada del programa, que se conserva para no romper enlaces. No indica dificultad: lo que manda es la secuencia.

La primera figura es el árbol de frecuencias naturales de una prueba diagnóstica ficticia. Parte de diez mil personas, las divide según tengan o no la condición y luego según el resultado de la prueba. Al final se cuentan los positivos: noventa son verdaderos y cuatrocientos noventa y cinco son falsos. Es la imagen que más conviene grabar de todo el bloque, porque convierte un cálculo con porcentajes en un simple recuento de personas.

![Árbol de frecuencias naturales: diez mil personas, prevalencia del 1 %, sensibilidad del 90 % y especificidad del 95 %](../../assets/diagrams/B17/01-arbol-frecuencias-naturales.svg)

Observa lo que enseña el árbol. De los quinientos ochenta y cinco positivos totales, solo noventa corresponden a personas con la condición, algo más de una de cada siete. La prueba acierta casi siempre con cada persona, y aun así la mayoría de los positivos son falsos. La explicación no está en la prueba, sino en que hay muchísimas más personas sanas que enfermas, y un pequeño error sobre un grupo enorme produce más casos que un gran acierto sobre un grupo diminuto.

La segunda figura muestra la paradoja de Simpson con un ejemplo ficticio. Hay dos tratamientos, A y B, y dos tipos de casos, fáciles y difíciles. En cada tipo de caso, A tiene mejor tasa de éxito que B. Pero al juntar todos los casos, B parece mucho mejor. La paradoja se disuelve al fijarse en que B se aplicó casi siempre a casos fáciles y A casi siempre a casos difíciles.

![Paradoja de Simpson: A gana en cada grupo, pero B gana al juntar los grupos](../../assets/diagrams/B17/02-paradoja-de-simpson.svg)

Las dos figuras comparten una enseñanza: el número que importa depende de qué grupo estás mirando. Condicionar es elegir un grupo. Y elegir mal el grupo, o mezclar grupos distintos sin darse cuenta, es la fuente de casi todos los malentendidos que veremos.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B17-C01 — Condicionamiento](B17-C01.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C03 — Bayes](B17-C03.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C05 — Tablas de contingencia](B17-C05.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C07 — Árboles](B17-C07.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C09 — Odds](B17-C09.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C11 — Independencia condicional](B17-C11.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C13 — Paradoja de Simpson](B17-C13.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C15 — Monty Hall](B17-C15.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C17 — Tasas base](B17-C17.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C19 — Probabilidades posteriores](B17-C19.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C21 — Regla de la multiplicación](B17-C21.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C22 — Particiones y ley de probabilidad total](B17-C22.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C23 — Bayes con tres o más hipótesis](B17-C23.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C24 — Razones de verosimilitud](B17-C24.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C25 — Odds previas y posteriores](B17-C25.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C26 — Sensibilidad y especificidad](B17-C26.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C27 — Pruebas diagnósticas y prevalencia](B17-C27.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C28 — Dependencia por variable latente](B17-C28.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C29 — Colisionadores y condicionamiento](B17-C29.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C30 — Redes bayesianas elementales](B17-C30.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C31 — Tablas de contingencia con datos faltantes](B17-C31.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C32 — Falsos positivos en eventos raros](B17-C32.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C33 — Condicionamiento de eventos de probabilidad cero como límite](B17-C33.md) | 📝 ficha (por desarrollar) | B16 |
| [B17-C34 — Calibración de probabilidades condicionadas](B17-C34.md) | 📝 ficha (por desarrollar) | B16 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Las veinticuatro clases de B17 son fichas por desarrollar: el temario está revisado, pero ninguna está desarrollada todavía. No te sorprenda que las fichas enlazadas estén casi vacías; este texto es la explicación disponible.

### B17-C01 — Condicionamiento

La pregunta de esta clase es cómo cambia la probabilidad de un suceso cuando sabemos que otro ha ocurrido. La idea central es reducir el universo. Si sabes que B ha pasado, todo lo que está fuera de B deja de ser posible, y la probabilidad de A pasa a medirse solo dentro de B. En símbolos, $P(A \mid B) = P(A \cap B) / P(B)$: la parte de A que cabe dentro de B, dividida entre el tamaño de B.

Un ejemplo breve: se lanzan dos dados y se sabe que al menos uno ha dado seis. Hay once resultados con algún seis, y cinco de ellos suman diez o más. La probabilidad de sumar diez o más, sabiendo eso, es cinco entre once, no cinco entre treinta y seis.

Lo que más cuesta es aceptar que la información cambia el denominador, no solo el numerador. También cuesta no confundir «y» con «dado que». La clase abre el bloque y todas las demás dependen de ella. Conecta de inmediato con Regla de la multiplicación y con Tablas de contingencia.

### B17-C03 — Bayes

Esta clase responde a una pregunta de dirección: si conocemos la probabilidad de B cuando A es cierto, ¿podemos hallar la probabilidad de A cuando B es cierto? El teorema de Bayes dice que sí, siempre que conozcamos también cuán probable era A antes de la pista. La fórmula es $P(A \mid B) = P(B \mid A)\,P(A) / P(B)$.

Piensa en un detective. Antes de ver la pista tiene una sospecha inicial, la probabilidad previa. La pista es más o menos esperable según la sospecha sea cierta o falsa. Bayes combina las dos cosas y entrega una sospecha actualizada.

Un ejemplo breve: una prueba acierta el 90 % de las veces entre quienes tienen la condición y falla el 5 % entre quienes no la tienen. Si la condición afecta al 1 %, un positivo sitúa la probabilidad en torno al 15 %, no en el 90 %. Lo difícil es resistir la tentación de invertir la condicional sin más. La clase conecta con Tasas base, Probabilidades posteriores y Bayes con tres o más hipótesis.

### B17-C05 — Tablas de contingencia

La pregunta es cómo ordenar los datos para que las probabilidades condicionales se lean casi a simple vista. Una tabla de contingencia, también llamada tabla de doble entrada, cruza dos características. Por ejemplo, filas para «positivo» y «negativo», columnas para «con la condición» y «sin la condición». En cada celda se anota cuántos casos cumplen las dos cosas.

La idea central es que cada probabilidad condicional es una razón entre una celda y un total de fila o de columna. La probabilidad de tener la condición dado un positivo se lee dividiendo la celda correcta entre el total de la fila de positivos. Cambiar de fila a columna cambia la pregunta.

Un ejemplo breve: de cien personas, veinte fuman y de ellas doce tosen. La probabilidad de toser dado que fuman es doce entre veinte, es decir 0,6. Lo que cuesta es elegir el total correcto como denominador. La clase prepara Paradoja de Simpson y Tablas con datos faltantes.

### B17-C07 — Árboles

La pregunta es cómo calcular probabilidades cuando los sucesos ocurren por etapas, una tras otra. Un árbol de probabilidad dibuja cada etapa como una ramificación. Sobre cada rama se escribe la probabilidad condicionada a todo lo que ocurrió antes, y para hallar la probabilidad de un camino completo se multiplican las ramas que lo forman.

La idea central es doble: se multiplica a lo largo de un camino y se suma entre caminos distintos que llevan al mismo resultado. Es la regla de la multiplicación y la regla de la suma dibujadas.

Un ejemplo breve: una urna tiene 4 bolas rojas y 6 azules, y se extraen dos sin devolver. La probabilidad de sacar dos rojas es 4/10 por 3/9, que vale 2/15. Lo que cuesta es recordar que, sin reposición, la segunda rama cambia. La clase se apoya en Condicionamiento y alimenta Bayes y Probabilidad total.

### B17-C09 — Odds

Esta clase introduce otra forma de decir lo mismo que una probabilidad. Los odds de un suceso son la razón entre la probabilidad de que ocurra y la de que no ocurra. Si la probabilidad es 0,2, los odds son 0,2 entre 0,8, es decir 1 a 4. Se pasa de uno a otro con $p/(1-p)$ en un sentido y $o/(1+o)$ en el otro, donde $o$ son los odds.

La idea central es que, en odds, actualizar con una pista se reduce a multiplicar. Los odds finales son los odds iniciales por un factor que mide la fuerza de la pista. Eso hace los cálculos bayesianos mucho más cortos.

Un ejemplo breve: probabilidad 0,5 equivale a odds 1 a 1; probabilidad 0,75 equivale a 3 a 1. Aquí «odds» no es el término de las casas de apuestas: es un concepto matemático y no se hablará de apuestas. Lo que cuesta es no confundir odds con probabilidad. La clase conecta con Razones de verosimilitud y Odds previas y posteriores.

### B17-C11 — Independencia condicional

La pregunta es si dos sucesos, que parecen relacionados, dejan de estarlo cuando conocemos un tercer dato. Dos sucesos A y B son condicionalmente independientes dado C si, una vez que sabes C, saber B ya no cambia la probabilidad de A. En símbolos, $P(A \mid B \cap C) = P(A \mid C)$.

La idea central es que la independencia no es absoluta: depende de qué sepas. Dos pruebas distintas sobre la misma persona suelen estar relacionadas porque las dos reflejan si la persona tiene la condición. Pero, sabiendo ya si la tiene, el azar de cada prueba puede ser separado.

Un ejemplo breve: dos termómetros que miden la misma habitación marcan valores parecidos entre sí, pero, conocida la temperatura real, cada error es suyo. Lo que cuesta es distinguir independencia, independencia condicional e incompatibilidad. La clase prepara Variable latente, Colisionadores y Redes bayesianas.

### B17-C13 — Paradoja de Simpson

La pregunta es cómo puede una tendencia invertirse al juntar grupos. La paradoja de Simpson ocurre cuando una opción es mejor en cada subgrupo y, sin embargo, parece peor en el conjunto. Es una paradoja de apariencia: no hay ninguna contradicción aritmética.

La idea central es que el resultado conjunto es un promedio ponderado de los de cada grupo, y los pesos pueden ser muy distintos para cada opción. En la segunda figura del bloque, A gana entre los casos fáciles y entre los difíciles, pero casi todos sus casos son difíciles, y por eso su promedio global es bajo.

Un ejemplo breve con datos ficticios está resuelto más adelante. Lo que cuesta es decidir cuál lectura es la correcta: la separada o la conjunta. La respuesta depende de la causa de la mezcla y no sale de la tabla sola. Conecta con Tablas de contingencia, Colisionadores y Variable latente.

### B17-C15 — Monty Hall

La pregunta es un acertijo célebre. Hay tres puertas, con un premio detrás de una y nada detrás de las otras dos. Eliges una. Quien presenta el concurso, que sabe dónde está el premio, abre otra puerta que no tiene premio y te ofrece cambiar. ¿Conviene cambiar?

La respuesta es que sí: cambiar gana dos de cada tres veces, y mantenerse gana una de cada tres. La idea central es que la información que aporta quien presenta depende de una regla: nunca abre la puerta del premio y nunca abre la tuya. Esa regla es la que concentra en la otra puerta la probabilidad de las dos que no elegiste.

Un ejemplo breve: eliges la puerta uno. Con probabilidad 1/3 el premio estaba ahí; con 2/3 estaba en una de las otras y te la acaban señalando. Lo que cuesta es la intuición del «50 por ciento». Conecta con Bayes, Probabilidades posteriores y Colisionadores.

### B17-C17 — Tasas base

La pregunta es por qué ignoramos lo frecuente que es algo antes de evaluar una pista. La tasa base, o prevalencia en un contexto médico, es la proporción del suceso en la población antes de cualquier prueba. Olvidarla es el error de la tasa base: se atiende solo a la pista y no a lo que ya sabíamos.

La idea central es que una pista fuerte no basta si lo buscado es muy raro. La probabilidad final depende de dos cosas a la vez: cuán buena es la pista y cuán probable era el suceso de antemano.

Un ejemplo breve: si solo una de cada mil piezas es defectuosa, un detector que se equivoca el 2 % de las veces marcará muchas piezas buenas por cada defectuosa. El árbol de frecuencias lo muestra con claridad. Lo que cuesta es tomar en serio un número que parece irrelevante. La clase conecta con Bayes, Sensibilidad y especificidad y Falsos positivos en eventos raros.

### B17-C19 — Probabilidades posteriores

La pregunta es cómo se actualiza una creencia al ir llegando datos. La probabilidad posterior es la probabilidad de una hipótesis tras ver la evidencia. Si luego llega más evidencia, la posterior de hoy se convierte en la previa de mañana, y se repite el proceso.

La idea central es el aprendizaje en cadena: cada dato reajusta lo que pensábamos y el orden en que llegan los datos, bajo ciertas condiciones, no cambia el resultado final. Un ejemplo breve: una moneda sospechosa se lanza varias veces; cada cara refuerza un poco la sospecha de que está cargada y cada cruz la rebaja.

Lo que cuesta es entender que una posterior no es una verdad, sino un estado de información que depende de la previa elegida. La clase conecta con Bayes, Odds previas y posteriores y Calibración. Aquí la palabra «creencia» se usa en sentido técnico: un grado de confianza expresado en números, que debe corregirse con datos.

### B17-C21 — Regla de la multiplicación

La pregunta es cómo hallar la probabilidad de que ocurran dos sucesos a la vez. La regla de la multiplicación dice que $P(A \cap B) = P(A)\,P(B \mid A)$. Para tres sucesos se encadena: $P(A \cap B \cap C) = P(A)\,P(B \mid A)\,P(C \mid A \cap B)$.

La idea central es que es la definición de condicional leída al revés: si $P(B \mid A)$ es una razón, la intersección es el producto. Un ejemplo breve: sacar dos ases seguidos de una baraja de cuarenta y ocho cartas españolas, sin reponer. La probabilidad de sacar dos ases es 4/48 por 3/47, que es 1/188. Con la baraja francesa de cincuenta y dos cartas es 4/52 por 3/51, que es 1/221.

Lo que cuesta es usar la probabilidad sin condicionar en el segundo factor. Se confunde con la independencia, que es el caso especial en el que $P(B \mid A)=P(B)$. La clase da el fundamento a Árboles y a Redes bayesianas.

### B17-C22 — Particiones y ley de probabilidad total

La pregunta es cómo calcular la probabilidad de un suceso cuando depende de varios escenarios posibles. Una partición es un reparto del universo en trozos que no se solapan y que juntos lo cubren todo. La ley de probabilidad total dice que $P(B) = \sum_i P(B \mid A_i)\,P(A_i)$: la probabilidad de B es el promedio ponderado de sus probabilidades en cada trozo.

La idea central es dividir para vencer. En lugar de calcular B de golpe, se calcula en cada escenario y se suman los resultados con sus pesos.

Un ejemplo breve: una fábrica con tres máquinas que producen distintas proporciones con distintas tasas de fallo, y la pregunta global es qué fracción de piezas falla. Lo que cuesta es comprobar que los trozos de verdad forman una partición. La clase es el denominador de Bayes: sin ella no se puede normalizar. Conecta con Bayes con tres o más hipótesis.

### B17-C23 — Bayes con tres o más hipótesis

La pregunta es qué ocurre cuando hay más de dos explicaciones posibles. Con dos hipótesis, A y no A, el teorema es simple. Con tres o más, se calcula el producto de previa por verosimilitud para cada hipótesis y se divide cada uno entre la suma de todos.

La idea central es la normalización: las posteriores deben sumar uno, y el denominador es justo la probabilidad total de la evidencia. Un ejemplo breve: tres máquinas fabrican el 50 %, el 30 % y el 20 % de las piezas, con tasas de defecto de 1 %, 2 % y 5 %. Si una pieza es defectuosa, la tercera máquina, la menos productiva, pasa a ser la más probable. Está resuelto más adelante.

Lo que cuesta es llevar la contabilidad sin perderse. Conviene una tabla con tres columnas: previa, verosimilitud y producto. La clase conecta con Particiones y con Probabilidades posteriores.

### B17-C24 — Razones de verosimilitud

La pregunta es cuánto pesa una pista, con un único número. La razón de verosimilitud compara la probabilidad de la evidencia si la hipótesis es cierta con la probabilidad de la misma evidencia si es falsa. Si vale 18, la pista es dieciocho veces más esperable cuando la hipótesis es cierta.

La idea central es que esa razón mide la pista sin depender de la tasa base. La tasa base entra después, al multiplicar por los odds iniciales. Para una prueba, el valor de un positivo es sensibilidad entre uno menos especificidad.

Un ejemplo breve: con sensibilidad 90 % y especificidad 95 %, la razón de un positivo es 0,90 entre 0,05, es decir 18. Lo que cuesta es no confundirla con una probabilidad. Una razón de 18 no significa «18 por ciento». La clase conecta con Odds, con Sensibilidad y especificidad y con Odds previas y posteriores.

### B17-C25 — Odds previas y posteriores

La pregunta es cómo encadenar pistas con la menor cantidad de cuentas posible. La regla es: odds posteriores igual a odds previas por razón de verosimilitud. Con varias pistas, se multiplican todas las razones, siempre que las pistas sean condicionalmente independientes.

La idea central es que la actualización pasa a ser una multiplicación sencilla, y que en escala logarítmica sería una suma. Un ejemplo breve: odds previas de 1 a 99 y una razón de 18 dan odds posteriores de 18 a 99, es decir, probabilidad cercana a 0,154. Una segunda prueba independiente con otra razón de 18 las lleva a 324 a 99, probabilidad de 0,766.

Lo que cuesta es justificar la independencia condicional entre pruebas. Si las dos pruebas fallan por el mismo motivo, multiplicar las razones exagera la certeza. La clase conecta con Independencia condicional, Razones de verosimilitud y Probabilidades posteriores.

### B17-C26 — Sensibilidad y especificidad

La pregunta es cómo describir la calidad de una prueba sin mezclarla con la población. La sensibilidad es la probabilidad de dar positivo entre quienes tienen la condición. La especificidad es la probabilidad de dar negativo entre quienes no la tienen. Son dos condicionales con el condicionante «real», no «resultado».

La idea central es que son propiedades de la prueba, mientras que el valor predictivo, la probabilidad de tener la condición dado el resultado, depende además de la prevalencia. Es el mismo contraste entre $P(+ \mid C)$ y $P(C \mid +)$.

Un ejemplo breve: sensibilidad de 90 % significa que, de cien personas que la tienen, noventa dan positivo y diez dan falso negativo. Lo que cuesta es no mezclar los nombres. Conviene recordar que una prueba muy sensible sirve para descartar y una muy específica para confirmar, siempre con matices. La clase conecta con Razones de verosimilitud y con Pruebas diagnósticas.

### B17-C27 — Pruebas diagnósticas y prevalencia

La pregunta es qué significa realmente un resultado positivo o negativo en un grupo concreto. Aquí se juntan las piezas: prevalencia, sensibilidad y especificidad producen los valores predictivos positivo y negativo. El valor predictivo positivo es la probabilidad de tener la condición dado un positivo; el negativo, la de no tenerla dado un negativo.

La idea central es que cambiar de población cambia los valores predictivos aunque la prueba sea la misma. La misma prueba aplicada a un grupo con más prevalencia da más positivos verdaderos.

Un ejemplo breve: una prueba con sensibilidad 90 % y especificidad 95 % tiene valor predictivo positivo de unos 15 % si la prevalencia es 1 %. Este bloque no da consejo médico: enseña a leer una cifra, y cualquier decisión de salud corresponde a profesionales sanitarios. Lo que cuesta es hablar de «la fiabilidad de la prueba» como un solo número. Conecta con Tasas base y con Falsos positivos en eventos raros.

### B17-C28 — Dependencia por variable latente

La pregunta es por qué cosas aparentemente sin relación aparecen asociadas. Una variable latente es una causa que no se observa directamente y que afecta a varias cosas observadas. Si dos resultados dependen de ella, parecen conectados entre sí aunque no se influyan.

La idea central es que condicionar a la variable latente, cuando se conoce, elimina la dependencia, y que ignorarla la crea. Un ejemplo breve: el número de helados vendidos y el número de personas que se bañan en el mar suben a la vez porque ambos dependen de la temperatura.

Lo que cuesta es que el factor oculto no se ve en los datos. También se estudia cómo la dependencia latente rompe la hipótesis de pruebas independientes: dos pruebas que dependen de la misma condición de fondo no suman evidencia por separado. La clase conecta con Independencia condicional y con Paradoja de Simpson.

### B17-C29 — Colisionadores y condicionamiento

La pregunta es cuándo condicionar crea una relación en lugar de quitarla. Un colisionador es una variable que recibe flechas de dos causas distintas. Si esas causas son independientes entre sí, condicionar al colisionador las hace dependientes.

La idea central es el sesgo de selección: cuando miras solo a quienes cumplen un criterio influido por dos cualidades, esas cualidades parecen opuestas. Si para entrar en un grupo se requiere talento o esfuerzo, entre los admitidos quien tiene poco de uno suele tener mucho del otro.

Un ejemplo breve con una simulación de datos ficticios está resuelto en este documento: dos cualidades sin relación que, tras la selección, muestran una correlación negativa fuerte. Lo que cuesta es que contradice la costumbre de «ajustar por todo». La clase conecta con Variable latente, Simpson y Redes bayesianas.

### B17-C30 — Redes bayesianas elementales

La pregunta es cómo organizar muchas variables y sus dependencias en un solo modelo. Una red bayesiana es un grafo de flechas donde cada variable depende solo de sus padres, y la probabilidad conjunta es el producto de las probabilidades condicionadas de cada nodo.

La idea central es que el grafo codifica independencias condicionales: lo que no está conectado no se influye directamente. Con una red pequeña se puede inferir una variable desconocida a partir de otras observadas.

Un ejemplo breve: lluvia y riego son causas de que el césped esté mojado. Si el césped está mojado y descubres que el riego estaba encendido, la lluvia se vuelve menos probable: es el efecto de «explicar». Lo que cuesta es leer correctamente las flechas. La clase usa Regla de la multiplicación, Independencia condicional y Colisionadores, y es una introducción a los modelos gráficos.

### B17-C31 — Tablas de contingencia con datos faltantes

La pregunta es qué hacer cuando algunas celdas o algunas respuestas no se conocen. Los datos faltantes pueden faltar al azar o por una razón ligada a lo que se mide. En el segundo caso, ignorarlos sesga las probabilidades condicionales.

La idea central es plantearse por qué falta cada dato antes de calcular. Un ejemplo breve: en una encuesta, quienes tienen peores resultados responden menos; calcular el promedio solo con respuestas disponibles da una cifra demasiado optimista.

Lo que cuesta es que no hay un truco matemático que sustituya a saber por qué se perdieron los datos. La clase muestra cotas, es decir, el peor y el mejor valor posibles según qué ocurra con los datos ausentes, y mantiene la honestidad sobre lo que no se sabe. Conecta con Tablas de contingencia, Paradoja de Simpson y Calibración.

### B17-C32 — Falsos positivos en eventos raros

La pregunta es cómo se comporta una prueba muy buena cuando lo buscado es excepcional. Si la condición afecta a una persona entre diez mil, hasta una prueba con 99 % de sensibilidad y de especificidad produce muchos más falsos positivos que verdaderos.

La idea central es contar: de un millón de personas, cien tienen la condición y noventa y nueve dan positivo; entre las 999.900 sanas, el 1 % da positivo, casi diez mil personas. La probabilidad de tenerla dado un positivo es de aproximadamente uno por ciento.

Lo que cuesta es que el resultado choca con la intuición de que «un 99 % es casi seguro». La clase discute estrategias razonables: repetir la prueba con otra independiente o aplicarla solo donde la prevalencia sea mayor. Conecta con Tasas base, Pruebas diagnósticas y Odds posteriores.

### B17-C33 — Condicionamiento de eventos de probabilidad cero como límite

La pregunta es qué significa condicionar a un suceso que tiene probabilidad cero, algo que ocurre al medir cantidades continuas. La fórmula habitual divide entre $P(B)$, y no se puede dividir entre cero.

La idea central es tratar el suceso como el límite de sucesos cada vez más estrechos con probabilidad positiva. Se condiciona a «la medida está entre x y x más un poquito», y se hace tender ese poquito a cero.

Un ejemplo breve de la dificultad: sobre una esfera, condicionar a un meridiano o a un paralelo, que son ambos conjuntos de probabilidad cero, puede dar respuestas distintas según cómo se aproxime el conjunto. Este es un tema de frontera dentro del bloque y se presenta de forma intuitiva, sin teoría de la medida. Lo que cuesta es aceptar que el resultado depende de cómo se tome el límite. La clase conecta con Condicionamiento y Probabilidades posteriores.

### B17-C34 — Calibración de probabilidades condicionadas

La pregunta es cómo saber si las probabilidades que damos son fiables. Un pronosticador está calibrado si, entre todos los días en que dijo «70 % de probabilidad de lluvia», llovió aproximadamente el 70 % de ellos. La calibración compara lo que se dice con lo que ocurre.

La idea central es que una probabilidad condicional también se puede evaluar con datos: se agrupan las predicciones por nivel y se mide la frecuencia observada en cada grupo.

Un ejemplo breve: si un modelo asigna 0,9 a cien casos y solo se cumplen sesenta, está sobreconfiado. La calibración no es lo mismo que la capacidad de distinguir casos; un modelo puede discriminar bien y estar mal calibrado. Lo que cuesta es que hacen falta muchos datos por tramo. La clase cierra el bloque y conecta con Probabilidades posteriores, Sensibilidad y especificidad y Datos faltantes.

## Conceptos clave paso a paso

Esta sección recoge las ideas que sostienen todo el bloque. Se explican una a una, siguiendo el orden intuición, definición, ejemplo y cuidado. Si una clase te resulta oscura, vuelve aquí.

### Condicionar es recortar el universo

Imagina una caja con cien fichas. Cuarenta son rojas y sesenta azules. Entre las rojas, diez tienen una estrella. La probabilidad de que una ficha al azar tenga estrella es, contando todas, diez entre cien. Ahora alguien te dice que la ficha elegida es roja. El universo se ha reducido a las cuarenta rojas, y dentro de ellas diez tienen estrella. La probabilidad de estrella, sabiendo que es roja, es diez entre cuarenta.

Esa es toda la idea. La definición formal solo la escribe con símbolos: $P(A \mid B) = P(A \cap B)/P(B)$. Aquí $A$ y $B$ son sucesos, $P(A \cap B)$ es la probabilidad de que ocurran los dos, y $P(B)$ es la probabilidad de lo que sabemos. Se exige que $P(B)$ sea mayor que cero, porque no se puede dividir entre cero. Fíjate en que el denominador es la probabilidad de B, no la de A. Todo error de signo, de orden o de dirección en este tema suele ser un error de denominador.

Hay una analogía útil: condicionar es como acercar el zoom de un mapa. El territorio es el mismo, pero solo ves una región y ahora calculas proporciones dentro de ella. La analogía tiene un límite: en un mapa, alejarte devuelve el mundo entero y en probabilidad la información, una vez conocida, no se desconoce. Cuando cambia lo que sabes, cambia el recorte.

### La probabilidad condicional no es simétrica

La probabilidad de que una persona que fuma tenga tos no es la misma que la de que una persona con tos fume. Puede haber mucha más gente con tos por otros motivos. Es el error más difundido de todo el tema, y tiene nombre: confundir $P(A \mid B)$ con $P(B \mid A)$. A veces se llama «la falacia del fiscal» en el contexto jurídico, donde se cambia «la probabilidad de la evidencia si es inocente» por «la probabilidad de inocencia dada la evidencia». Son preguntas distintas con respuestas distintas.

El teorema de Bayes es precisamente el puente entre las dos direcciones. Pero el puente tiene peaje: hace falta conocer la tasa base. Sin ella, la dirección contraria no se puede calcular.

### Tabla y árbol: dos formas de ver lo mismo

La tabla de contingencia reparte a los individuos en celdas según dos características. El árbol los reparte por etapas. Ambos contienen los mismos números. La tabla es mejor para ver los dos sentidos a la vez, porque la misma celda se divide entre el total de su fila o de su columna según la pregunta. El árbol es mejor para seguir el orden en que ocurren las cosas, porque cada rama es una condicional.

Un truco que simplifica mucho es usar frecuencias naturales: pasar de «un 1 % y un 90 %» a «de diez mil personas, cien y noventa». Los números enteros son más fáciles de manejar que los porcentajes encadenados. Los decimales y las fracciones se pueden mantener para comprobar, pero el razonamiento ocurre con personas contadas. La primera figura del bloque está construida así.

### La regla de la multiplicación y la ley de la probabilidad total

Despejando de la definición se obtiene la regla de la multiplicación: la probabilidad de que ocurran A y B es la de A por la de B sabiendo A. Es la regla que usan los árboles al multiplicar a lo largo de un camino.

La ley de la probabilidad total es su compañera. Si el mundo se divide en escenarios que no se solapan y cubren todas las posibilidades, la probabilidad de un suceso es la suma, escenario por escenario, de la probabilidad del escenario por la probabilidad del suceso dentro de él. El símbolo $\sum$ significa «sumar todos los términos». En un árbol, es sumar los caminos que acaban en el resultado buscado.

Estas dos reglas son la maquinaria de Bayes. El numerador del teorema es una multiplicación. El denominador es una probabilidad total.

### El teorema de Bayes, paso a paso

El teorema dice que $P(A \mid B) = P(B \mid A)\,P(A)/P(B)$. Léelo como una receta de cuatro pasos.

Primer paso: escribe la previa $P(A)$, lo que creías de A antes de la pista. Segundo paso: escribe la verosimilitud $P(B \mid A)$, es decir, qué tan esperable es la pista si A es cierto. Tercer paso: calcula $P(B)$ sumando sobre todos los escenarios, con la ley de la probabilidad total. Cuarto paso: divide. El resultado es la posterior $P(A \mid B)$.

La intuición es una balanza. La previa pesa en un plato y la pista pesa en el otro. Si lo que buscas es muy raro, la previa pesa poco y hacen falta pistas contundentes para equilibrar. La balanza tiene un límite como analogía: no todas las pistas se suman. Se multiplican, y por eso conviene pasarse a odds cuando hay varias.

### Odds y razones de verosimilitud

Los odds son la probabilidad de que algo ocurra dividida entre la probabilidad de que no ocurra. Si la probabilidad es 0,2, los odds son 0,25, es decir, 1 a 4. Los odds van de 0 a infinito, y probabilidad 0,5 equivale a odds de 1.

La ventaja de los odds es que la regla de Bayes queda así: odds posteriores igual a odds previos por razón de verosimilitud. La razón de verosimilitud es el cociente entre la probabilidad de la evidencia si la hipótesis es cierta y la probabilidad de la evidencia si es falsa. Así separamos dos preguntas que antes iban mezcladas: cuánto creía antes, y cuánto vale la pista.

Para una prueba con sensibilidad $s$ y especificidad $e$, la razón de verosimilitud de un positivo es $s/(1-e)$ y la de un negativo es $(1-s)/e$. Con sensibilidad 0,9 y especificidad 0,95, un positivo vale 18 y un negativo vale aproximadamente 0,105. Cuanto más lejos de uno está la razón, más informativa es la pista. Una razón cercana a uno casi no mueve nada.

### Independencia, independencia condicional y sus trampas

Dos sucesos son independientes si saber uno no cambia la probabilidad del otro. En ese caso, la probabilidad de que ocurran los dos es el producto de las probabilidades. Es una propiedad útil y frágil, porque desaparece o aparece según qué información tengas.

La independencia condicional es la versión relativa: dos sucesos son independientes una vez conocido un tercero. Dos pruebas distintas sobre la misma persona son dependientes si no sabes si tiene la condición, porque un positivo en una sube la sospecha para la otra. Pero son independientes, dentro de cada grupo, si cada una falla por su cuenta. Esa es la hipótesis que permite multiplicar razones de verosimilitud.

En el sentido contrario, dos causas independientes pueden volverse dependientes si condicionas a su efecto común. Eso es un colisionador. Y un tercer caso, la causa común oculta o variable latente, crea dependencia que desaparece al condicionar a ella. Tres estructuras, tres comportamientos distintos. La clave es dibujar el esquema de quién influye en quién antes de decidir si condicionar es sensato.

### La paradoja de Simpson y la agregación

Un porcentaje global es un promedio ponderado de los porcentajes de cada grupo. Los pesos son el tamaño de cada grupo para cada opción. Si dos opciones se aplican a mezclas de grupos muy distintas, sus promedios no son comparables, aunque cada grupo se compare bien.

Esto no es un fallo aritmético. Es una advertencia sobre qué comparación responde a qué pregunta. Para decidir qué tratamiento funciona mejor sobre un tipo de caso, importan las tasas por grupo. Para decidir cuántos éxitos habrá en una población concreta con la mezcla actual, importa la tasa global. Ninguna tabla dice cuál lectura es la apropiada: hace falta conocer cómo se formaron los grupos. Por eso la paradoja se enseña junto con las ideas de causa, variable latente y colisionador.

### Monty Hall, o por qué importa la regla del presentador

El acertijo de las tres puertas es un problema de condicionamiento con una regla oculta. Quien presenta sabe dónde está el premio y siempre abre una puerta vacía distinta de la tuya. Esa regla hace que la información que recibes no sea neutral.

La forma más clara de verlo es contar. Cuando eliges, tienes un tercio de probabilidad de haber acertado y dos tercios de haber fallado. Si fallaste, el presentador está obligado a abrir la única puerta vacía restante, y cambiar te lleva al premio. Si acertaste, cambiar te hace perder. Como fallar ocurre dos de cada tres veces, cambiar gana dos de cada tres.

Si el presentador abriera una puerta al azar, sin saber, y casualmente fuera vacía, la cuenta sería otra: el reparto quedaría en mitad y mitad. La probabilidad depende del procedimiento, no solo de lo observado. Es una de las lecciones más importantes del bloque.

### Tasa base, prevalencia y valor predictivo

La tasa base es la frecuencia de lo que buscas en la población donde actúas. En medicina se llama prevalencia. La sensibilidad y la especificidad son propiedades de la prueba. El valor predictivo positivo es la probabilidad de tener la condición dado un positivo, y depende de ambas cosas a la vez.

Una fórmula compacta, con $p$ la prevalencia, $s$ la sensibilidad y $e$ la especificidad, es $VPP = sp/(sp + (1-e)(1-p))$. Se lee así: los verdaderos positivos divididos entre todos los positivos, que son los verdaderos más los falsos. Lo que importa no es memorizarla, sino entender que el denominador tiene dos partes y la de falsos crece cuando $p$ es pequeño, porque $1-p$ queda cercano a uno.

### Eventos raros, probabilidad cero y límites

Con eventos raros, los falsos positivos dominan. Con eventos de probabilidad cero, como que una medida continua valga exactamente un número concreto, la condicional ni siquiera se puede definir con la fórmula habitual. En ambos casos aprendemos lo mismo: la fórmula funciona dentro de unas condiciones, y hay que saber cuáles. Cuando se sale de ellas, hace falta una definición más cuidadosa, o un límite, o aceptar que la pregunta estaba mal planteada.

### Calibración: dime cuánto crees y veremos cuánto aciertas

Una probabilidad se puede evaluar. Si dices 80 % muchas veces, deberías acertar cerca del 80 % de ellas. La calibración compara lo dicho con lo ocurrido, por tramos. No mide si acertaste en un caso concreto, porque una probabilidad del 80 % no está «equivocada» cuando ocurre el 20 % restante. Mide la coherencia a lo largo del tiempo. Es el punto en el que la probabilidad condicional deja de ser un cálculo y se convierte en una disciplina de honestidad intelectual.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final. Todos los casos son ficticios.

### Ejemplo 1: una prueba positiva con prevalencia baja

Una condición afecta al 1 % de un grupo. Una prueba tiene sensibilidad del 90 % y especificidad del 95 %. ¿Cuál es la probabilidad de tener la condición si la prueba da positivo?

Imaginemos diez mil personas. Con la condición hay cien (el 1 %) y sin ella nueve mil novecientas. De las cien, noventa dan positivo (el 90 %) y diez dan negativo. De las nueve mil novecientas, el 5 % da positivo falso, es decir, cuatrocientas noventa y cinco, y las restantes nueve mil cuatrocientas cinco dan negativo. Los positivos totales son 90 más 495, es decir, 585. De ellos, solo 90 son verdaderos. La probabilidad es 90 entre 585, que es 2 entre 13, aproximadamente 0,154.

Con Bayes se llega a lo mismo: la probabilidad de positivo es 0,01 por 0,9 más 0,99 por 0,05, es decir, 0,0585; la posterior es 0,009 entre 0,0585. La probabilidad de un positivo en toda la población es 5,85 %.

```python
from fractions import Fraction as F
p, s, e = F(1, 100), F(9, 10), F(95, 100)
vp = p * s
fp = (1 - p) * (1 - e)
print(vp / (vp + fp), float(vp / (vp + fp)), float(vp + fp))
print(10000 * vp, 10000 * fp)
```

Resultado: la fracción exacta 2/13, el decimal 0,1538, la probabilidad de positivo 0,0585 y los recuentos 90 y 495. La enseñanza es que un positivo triplica o cuadruplica la sospecha inicial, pero la deja lejos de la certeza. Con la prueba negativa, la probabilidad de estar sano sube a cerca de 0,9989.

### Ejemplo 2: Monty Hall por simulación

Podemos comprobar la respuesta del acertijo sin fiarnos de la intuición. Repetimos cien mil veces el juego: el premio y la elección inicial se sortean, el presentador abre una puerta vacía distinta de la elegida, y se anota si cambiar o mantenerse gana.

```python
import random
random.seed(7)
n = 100000
cambiar = mantener = 0
for _ in range(n):
    premio = random.randrange(3)
    elegida = random.randrange(3)
    abre = random.choice([d for d in range(3) if d != elegida and d != premio])
    otra = 3 - elegida - abre
    cambiar += (otra == premio)
    mantener += (elegida == premio)
print(cambiar / n, mantener / n)
```

Con esa semilla el resultado es 0,66775 para cambiar y 0,33225 para mantenerse. Los valores exactos son dos tercios y un tercio, y la simulación se queda cerca. Es una buena ilustración de un principio general: una simulación no demuestra, pero confirma o desmiente una intuición. La línea clave es la de `abre`, que codifica la regla del presentador. Si la cambias, cambia el resultado.

### Ejemplo 3: paradoja de Simpson con datos ficticios

Dos tratamientos, A y B, se prueban en casos fáciles y difíciles. Entre los casos fáciles, A se aplicó a 10 y tuvo 8 éxitos, es decir, 80 %; B se aplicó a 90 y tuvo 70 éxitos, es decir, 77,8 %. Entre los casos difíciles, A se aplicó a 90 y tuvo 30 éxitos, es decir, 33,3 %; B se aplicó a 10 y tuvo 3 éxitos, es decir, 30 %.

En cada grupo, A supera a B. Pero al juntarlos, A tiene 38 éxitos de 100, es decir 38 %, y B tiene 73 de 100, es decir 73 %. La aparente contradicción desaparece al mirar la mezcla: casi todos los casos de A fueron difíciles, y casi todos los de B fueron fáciles. El 38 % es un promedio ponderado de 80 % y 33,3 % con pesos de 10 y 90, y el 73 % lo es de 77,8 % y 30 % con pesos de 90 y 10.

```python
print(8/10, 70/90, 30/90, 3/10, (8+30)/100, (70+3)/100)
```

La segunda figura del bloque dibuja estas seis cifras. La pregunta de decisión es qué tratamiento conviene en un caso dado, y para eso las tasas por grupo son las adecuadas. Si la dificultad del caso se conoce antes de elegir, A es mejor. La tabla agregada engaña porque responde a otra pregunta.

### Ejemplo 4: tres máquinas y Bayes con varias hipótesis

Tres máquinas fabrican el 50 %, el 30 % y el 20 % de las piezas. Sus tasas de defecto son del 1 %, el 2 % y el 5 %. Se escoge una pieza al azar y resulta defectuosa. ¿Qué máquina la fabricó con mayor probabilidad?

Primero, la ley de la probabilidad total. La probabilidad de pieza defectuosa es 0,5 por 0,01, más 0,3 por 0,02, más 0,2 por 0,05, es decir 0,005 más 0,006 más 0,010, que da 0,021. Luego, cada posterior es el producto de previa por tasa dividido entre 0,021. Para la primera máquina, 0,005 entre 0,021, que es 5/21, aproximadamente 0,238. Para la segunda, 0,006 entre 0,021, que es 2/7, aproximadamente 0,286. Para la tercera, 0,010 entre 0,021, que es 10/21, aproximadamente 0,476.

La tercera máquina, la que fabrica menos piezas, es la más probable origen de una pieza defectuosa. Las tres posteriores suman uno, como debe ser. La comprobación en Python con fracciones exactas da 5/21, 2/7 y 10/21.

```python
from fractions import Fraction as F
previa = [F(1, 2), F(3, 10), F(1, 5)]
defecto = [F(1, 100), F(2, 100), F(5, 100)]
pd = sum(a * b for a, b in zip(previa, defecto))
print(float(pd), [a * b / pd for a, b in zip(previa, defecto)])
```

### Ejemplo 5: odds, razón de verosimilitud y dos pruebas

Con la misma prueba del primer ejemplo, la razón de verosimilitud de un positivo es 0,9 entre 0,05, es decir 18. Las odds previas son 1 a 99, que son 1/99. Las posteriores son 18/99, que simplifican a 2/11. Convertidas a probabilidad, 2/11 entre 1 más 2/11 es 2/13, otra vez aproximadamente 0,154. Coinciden con el cálculo del ejemplo 1, como debe ser.

Si una segunda prueba independiente, con las mismas características, también da positivo, multiplicamos otra vez por 18. Las odds pasan a 324/99, que simplifican a 36/11. La probabilidad es 36 entre 47, aproximadamente 0,766. Una prueba positiva sube la sospecha del 1 % al 15 %, y dos pruebas positivas independientes la suben al 77 %.

```python
from fractions import Fraction as F
o = F(1, 99) * 18
o2 = o * 18
print(o, float(o / (1 + o)), o2, float(o2 / (1 + o2)))
```

El detalle crucial es la palabra «independiente». Si la segunda prueba fuese una repetición del mismo análisis sobre la misma muestra, probablemente fallaría por el mismo motivo y multiplicar por 18 exageraría la certeza.

### Ejemplo 6: un evento raro y un colisionador

Primera parte. Una condición afecta a una persona entre diez mil. La prueba tiene sensibilidad y especificidad del 99 %. En un millón de personas hay cien con la condición: noventa y nueve dan positivo. Entre las 999.900 sin ella, el 1 % da positivo, es decir 9.999. La probabilidad de tener la condición dado un positivo es 99 entre 10.098, unos 0,0098, menos del 1 %. Una prueba de «99 %» deja la probabilidad en uno por ciento.

Segunda parte. Con una simulación de 200.000 personas ficticias se generan dos cualidades independientes, con media 0 y desviación 1, y se selecciona a quienes suman más de 1,5. Esa selección retiene a un 14,4 % del total aproximadamente. En todo el grupo, la correlación entre las dos cualidades es de aproximadamente cero (−0,001). Entre los seleccionados baja a cerca de −0,68. Las cualidades eran independientes y el filtro las ha vuelto opuestas, porque quien pasó con poco de una tenía que tener mucho de la otra.

```python
import random, statistics as st
random.seed(3)
datos = [(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(200000)]
def corr(p):
    a = [x for x, _ in p]; b = [y for _, y in p]
    ma, mb = st.mean(a), st.mean(b)
    return sum((x - ma) * (y - mb) for x, y in p) / len(p) / (st.pstdev(a) * st.pstdev(b))
sel = [p for p in datos if p[0] + p[1] > 1.5]
print(corr(datos), corr(sel), len(sel) / len(datos))
```

Este ejemplo enseña que ajustar por una variable, o limitarse a un grupo seleccionado, puede crear asociaciones que no existen en la población completa.

### Ejemplo 7: dos dados y un caso con «al menos uno»

Se lanzan dos dados. ¿Cuál es la probabilidad de que la suma sea 10 o más, sabiendo que al menos un dado muestra un seis? Los casos con algún seis son 11: el (6,6) y los diez en que solo un dado es seis. De ellos, suman diez o más (4,6), (5,6), (6,6), (6,4) y (6,5), que son cinco. La probabilidad es 5/11, aproximadamente 0,4545. Sin la condición, la probabilidad de sumar 10 o más sería 6/36, es decir, 1/6.

Saber que hay un seis ha casi triplicado la probabilidad, de 0,167 a 0,455. Un recuento en Python sobre las 36 parejas devuelve 5 y 11. Es un ejemplo pequeño para ver el recorte del universo en acción.

## Errores frecuentes y malentendidos

El primer error, el más extendido, es invertir la condicional sin darse cuenta. Pensar «la prueba acierta el 90 %, luego un positivo significa 90 % de probabilidad» confunde la probabilidad de positivo dada la condición con la de la condición dada positivo. Se evita escribiendo siempre en voz alta qué va a la izquierda y qué a la derecha de la barra.

El segundo error es olvidar la tasa base. Se fija uno en la calidad de la prueba y no en la rareza de lo que se busca. Se evita con la práctica de las frecuencias naturales: imagina el grupo de diez mil y cuenta personas.

El tercero es creer que «independiente» significa «incompatible». Dos sucesos son incompatibles si no pueden ocurrir a la vez, y entonces, si ambos tienen probabilidad positiva, son muy dependientes: saber que ocurre uno te asegura que el otro no. La independencia es otra cosa: saber uno no mueve el otro.

El cuarto es multiplicar probabilidades que no se pueden multiplicar. La probabilidad de dos sucesos a la vez es el producto solo si son independientes. En general, el segundo factor es condicionado.

El quinto es aplicar la regla de «cambiar siempre» de Monty Hall fuera de su contexto. La solución depende de que el presentador sepa dónde está el premio y actúe siempre igual. Si cambia el procedimiento, cambia la respuesta.

El sexto es leer la tabla agregada y sacar conclusiones causales. La paradoja de Simpson avisa de que un porcentaje global mezcla grupos. Pero tampoco es cierto que «separar por grupos» sea siempre lo correcto: si el grupo es una consecuencia del tratamiento, separar puede ocultar el efecto real.

El séptimo es ajustar por todo. Condicionar sobre una variable que es efecto común de dos causas crea relaciones falsas. Antes de condicionar, conviene dibujar quién influye en quién.

El octavo es llamar «probabilidad» a un odds, o al revés. Los odds 1 a 4 corresponden a una probabilidad de 0,2, no de 0,25. Una razón de verosimilitud tampoco es una probabilidad.

El noveno es multiplicar razones de verosimilitud de pruebas que no son independientes entre sí. Con dos pruebas que fallan por el mismo motivo, el segundo positivo aporta mucho menos de lo que parece.

El décimo es tomar una posterior por una verdad definitiva. Es un grado de confianza que depende de la previa elegida y del modelo usado. Con datos nuevos, cambia.

El undécimo es suponer que una prueba «con 99 % de acierto» es casi infalible. Depende de qué mide ese 99 %: sensibilidad, especificidad, exactitud global o valor predictivo. Son cantidades diferentes y la palabra «acierto» las mezcla.

El duodécimo es dividir entre cero sin darse cuenta. Condicionar a un suceso de probabilidad cero exige una definición especial, y la respuesta puede depender de cómo se aproxime ese suceso.

## Glosario bilingüe

- **Probabilidad condicional / conditional probability**: probabilidad de un suceso sabiendo que otro ha ocurrido.
- **Suceso / event**: conjunto de resultados posibles al que se le asigna probabilidad.
- **Intersección / intersection**: que ocurran dos sucesos a la vez.
- **Teorema de Bayes / Bayes' theorem**: regla que relaciona una probabilidad condicional con su inversa.
- **Probabilidad previa / prior probability**: probabilidad de una hipótesis antes de ver la evidencia.
- **Verosimilitud / likelihood**: probabilidad de la evidencia dada una hipótesis.
- **Probabilidad posterior / posterior probability**: probabilidad de una hipótesis tras ver la evidencia.
- **Tabla de contingencia / contingency table**: tabla de doble entrada con recuentos de dos características.
- **Árbol de probabilidad / probability tree**: diagrama de ramas con las probabilidades de cada etapa.
- **Partición / partition**: reparto del universo en partes que no se solapan y lo cubren entero.
- **Ley de la probabilidad total / law of total probability**: la probabilidad de un suceso es el promedio ponderado de sus probabilidades en cada parte de una partición.
- **Odds / odds**: probabilidad de que ocurra dividida entre la de que no ocurra.
- **Razón de verosimilitud / likelihood ratio**: cociente entre la probabilidad de la evidencia si la hipótesis es cierta y si es falsa.
- **Independencia / independence**: dos sucesos son independientes si saber uno no cambia la probabilidad del otro.
- **Independencia condicional / conditional independence**: independencia que se da una vez conocido un tercer suceso.
- **Paradoja de Simpson / Simpson's paradox**: inversión de una tendencia al agregar grupos.
- **Tasa base / base rate**: frecuencia de un suceso en la población antes de la evidencia.
- **Prevalencia / prevalence**: tasa base de una condición en una población.
- **Sensibilidad / sensitivity**: probabilidad de resultado positivo entre quienes tienen la condición.
- **Especificidad / specificity**: probabilidad de resultado negativo entre quienes no la tienen.
- **Valor predictivo positivo / positive predictive value**: probabilidad de tener la condición dado un positivo.
- **Falso positivo / false positive**: positivo en alguien que no tiene la condición.
- **Variable latente / latent variable**: variable que no se observa y que influye en varias observadas.
- **Colisionador / collider**: variable que recibe influencia de dos causas.
- **Red bayesiana / Bayesian network**: grafo de variables con probabilidades condicionadas.
- **Calibración / calibration**: coincidencia entre las probabilidades dichas y las frecuencias observadas.
- **Datos faltantes / missing data**: valores que no se han observado.
- **Sesgo de selección / selection bias**: distorsión por mirar solo un subgrupo filtrado.

## Al terminar podrás

Al terminar el bloque deberías poder hacer las siguientes cosas, y comprobarlas con los ejercicios de la autoevaluación.

- Explicar con tus palabras qué significa condicionar y calcular una probabilidad condicional a partir de una tabla, un árbol o un recuento.
- Distinguir sin dudar $P(A \mid B)$ de $P(B \mid A)$ y decir cuál de las dos responde a una pregunta dada.
- Aplicar el teorema de Bayes con dos o con varias hipótesis, usando la ley de la probabilidad total para el denominador.
- Convertir porcentajes en frecuencias naturales de personas y resolver con ellas problemas de pruebas diagnósticas.
- Pasar de probabilidades a odds y actualizar con razones de verosimilitud, incluyendo varias pruebas independientes.
- Reconocer cuándo una hipótesis de independencia condicional es razonable y cuándo no.
- Detectar y explicar la paradoja de Simpson en una tabla de datos, y decir qué comparación responde a qué pregunta.
- Resolver el problema de Monty Hall y explicar por qué la regla del presentador importa.
- Describir qué pasa con los falsos positivos en eventos raros y por qué una prueba muy exacta puede dar positivos poco fiables.
- Explicar qué es un colisionador y por qué condicionar puede crear asociaciones falsas.
- Leer una red bayesiana pequeña y calcular una probabilidad con la regla de la multiplicación.
- Evaluar con datos si unas probabilidades están calibradas, y decir con honestidad qué se puede y qué no se puede concluir.

## El hilo entre las clases

El bloque se puede leer como una historia en cuatro actos.

El primer acto es el recorte. Las clases de condicionamiento, regla de la multiplicación, tablas y árboles enseñan a mirar un subconjunto del universo y a calcular allí. Son las herramientas para organizar los números. Nada de lo siguiente se entiende sin ellas.

El segundo acto es la vuelta. Bayes, las particiones y la ley de probabilidad total convierten una probabilidad en su inversa. Esta vuelta necesita una previa, y ahí aparecen las tasas base. Cuando se juntan, surge el primer gran susto del bloque: los falsos positivos de las pruebas muy buenas sobre fenómenos raros.

El tercer acto es la forma cómoda. Los odds y las razones de verosimilitud reescriben Bayes como una multiplicación. Con ellos se pueden encadenar varias pruebas y se separa lo que vale la pista de lo que creías antes. De ahí vienen sensibilidad, especificidad y pruebas diagnósticas, que son esta maquinaria aplicada a un contexto concreto.

El cuarto acto es el de las trampas y las extensiones. La paradoja de Simpson, Monty Hall, la variable latente y los colisionadores muestran que condicionar no siempre es inocente. Las redes bayesianas organizan estas ideas en esquemas con flechas. Los datos faltantes recuerdan que a veces ni siquiera sabemos cuál es el universo. Los eventos de probabilidad cero muestran el límite de la fórmula. Y la calibración cierra el círculo, preguntando si las probabilidades que damos se corresponden con lo que ocurre.

Hacia atrás, el bloque se apoya en [B16](../B16/README.md), que da los conceptos de suceso, espacio de resultados y conteo. Hacia delante, el condicionamiento reaparece en variables aleatorias, valores esperados condicionales, inferencia estadística y toma de decisiones bajo incertidumbre. Un buen indicador de que dominas el bloque es que, al abrir un tema nuevo, reconoces en él una condicional escondida.

## Debates abiertos y límites

Hay cuestiones sobre las que no hay consenso, y conviene decirlo con claridad.

La primera es el significado de «probabilidad». Para unos, es una frecuencia a largo plazo; para otros, un grado de confianza razonable. Las dos lecturas calculan igual dentro de este bloque, pero se interpretan de manera distinta, sobre todo para las previas. El bloque usa ambas sin tomar partido, y señala dónde importa la diferencia.

La segunda es la elección de la previa. El teorema de Bayes funciona con cualquier previa, pero el resultado depende de ella. Con datos abundantes la influencia se diluye. Con pocos datos, no. Elegir previas razonables, y mostrar cómo cambia la conclusión al variarlas, es una práctica honesta y no un defecto.

La tercera es la interpretación causal de la paradoja de Simpson. Existen métodos formales para decidir cuándo conviene separar por grupos y cuándo no, pero requieren supuestos sobre las causas que no se pueden comprobar solo con la tabla. Ningún truco aritmético lo sustituye.

La cuarta es la dificultad de condicionar sobre un suceso de probabilidad cero. Las definiciones modernas lo resuelven con herramientas de teoría de la medida, y la respuesta depende de qué variable se esté condicionando, no solo del suceso. Este bloque lo plantea con intuición y no con rigor completo.

La quinta es el límite de los modelos sencillos. Las pruebas diagnósticas rara vez son independientes y sus sensibilidades cambian con la persona y con el momento. Una cuenta exacta sobre un modelo simplificado puede dar una falsa sensación de precisión.

Hay también un límite de uso, que es importante. Este bloque no da consejo médico, jurídico, financiero ni de apuestas. Un cálculo con datos ficticios no sustituye la consulta con profesionales ni con las fuentes primarias. Y ninguna técnica del bloque, ni la inteligencia artificial ni la computación cuántica, permite predecir resultados de sorteos genuinamente aleatorios: condicionar sobre el pasado de un sorteo limpio no cambia sus probabilidades futuras.

Por último, los datos reales casi nunca son tan limpios como los de los ejemplos. Los recuentos tienen error, los grupos se solapan y las definiciones cambian. Todo lo que se aprende aquí es un punto de partida para pensar con orden, no una garantía de acertar.

## Cómo estudiar el bloque

Un plan razonable es avanzar por fases y no saltarse el recorte inicial.

En la primera semana, estudia el condicionamiento, las tablas y los árboles. Haz a mano cinco problemas con tablas y cinco con árboles. Para cada uno, escribe primero qué se pregunta y qué se sabe. No pases de fase hasta que puedas explicar por qué el denominador es el que es.

En la segunda semana, estudia Bayes y las tasas base. Resuelve cada problema dos veces: con la fórmula y con frecuencias naturales de personas. Si las dos respuestas no coinciden, hay un error en alguna parte, y encontrarlo enseña más que acertar a la primera.

En la tercera semana, estudia odds, razones de verosimilitud, sensibilidad y especificidad. Reescribe en odds los problemas de la semana anterior y verifica que dan lo mismo. Practica con dos pruebas encadenadas y discute si la independencia condicional es razonable.

En la cuarta semana, estudia las trampas: Simpson, Monty Hall, variable latente y colisionadores. Aquí ayuda mucho simular. Escribe un programa corto, cambia una regla y observa cómo cambia el resultado.

En la última fase, estudia las extensiones: redes bayesianas, datos faltantes, probabilidad cero y calibración. Son temas más abstractos. Lee despacio y no te angusties si necesitas dos pasadas.

Algunos consejos generales. Dibuja siempre. Escribe los símbolos con su significado la primera vez. Explica el problema en voz alta a alguien, real o imaginario. Usa el código para comprobar, no para pensar por ti. Y revisa la autoevaluación del bloque después de intentarla por tu cuenta, a mano, y solo entonces lee la respuesta. Si te equivocas, anota qué tipo de error fue: de dirección, de tasa base, de independencia o de aritmética. Ese registro vale más que cualquier resumen.

## Para dar el bloque por cerrado

Puedes considerar el bloque cerrado cuando cumplas, de forma honesta, los siguientes criterios.

Sabes resolver sin mirar apuntes un problema de prueba diagnóstica con tabla de frecuencias, con la fórmula de Bayes y con odds, y los tres métodos coinciden. Sabes explicar por qué un positivo en una prueba muy buena puede tener una probabilidad baja de ser verdadero. Reconoces la paradoja de Simpson en una tabla y dices qué decisión depende de la tasa por grupo y cuál de la global. Resuelves el problema de Monty Hall y sabes decir qué cambiaría si el presentador no supiera dónde está el premio. Distingues independencia, independencia condicional e incompatibilidad con un ejemplo de cada una. Has respondido las preguntas de la autoevaluación del bloque y has entendido cada error que cometiste.

Hay además dos criterios de honestidad. El primero, que puedas decir qué suposiciones usa cada cálculo: independencia, previa elegida, población de referencia. El segundo, que sepas cuándo no conviene confiar en una cifra, por ejemplo cuando la tasa base es desconocida o los datos faltan por motivos relacionados con el resultado.

Recuerda el estado real del material. El temario está revisado, pero las veinticuatro clases son fichas por desarrollar y ninguna ha pasado revisión humana independiente. Por eso este documento no declara el bloque «completo»: lo considera una guía de estudio redactada, pendiente de las clases y de su revisión.

## Referencias

- Bayes, T., «An Essay towards solving a Problem in the Doctrine of Chances», *Philosophical Transactions of the Royal Society*, publicado tras la muerte del autor: texto fundacional del teorema que lleva su nombre. Consulta en línea no verificada de la edición y los datos de publicación.
- Laplace, P.-S., *Essai philosophique sur les probabilités*: exposición clásica del razonamiento probabilístico, incluida la actualización de creencias. Consulta en línea no verificada de la edición.
- Kolmogórov, A. N., *Foundations of the Theory of Probability* (traducción inglesa de una obra alemana): formaliza la probabilidad condicional en un marco axiomático. Consulta en línea no verificada de la edición.
- Gigerenzer, G., y Hoffrage, U., trabajos sobre frecuencias naturales y razonamiento bayesiano: base de la idea de contar personas en lugar de manipular porcentajes. Consulta en línea no verificada del artículo concreto.
- Pearl, J., *Causality* y *Probabilistic Reasoning in Intelligent Systems*: referencia para colisionadores, redes bayesianas y la lectura causal de la paradoja de Simpson. Consulta en línea no verificada de la edición.
- Documentación oficial de Python sobre los módulos `fractions`, `random` y `statistics`: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B16 Probabilidad clásica](../B16/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B18 Variables aleatorias →](../B18/README.md)**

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
