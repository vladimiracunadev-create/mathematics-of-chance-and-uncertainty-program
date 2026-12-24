<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 09 — Recurrencias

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

**[← B08 Grafos](../B08/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B10 Complejidad discreta →](../B10/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 09 — Recurrencias](../../assets/diagramas/bloques/B09.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia las cosas que se definen a partir de sí mismas. Una escalera se sube escalón a escalón: para llegar al décimo hay que haber pisado el noveno. Una deuda de este mes depende de la del mes pasado. El número de formas de pagar una cantidad depende del número de formas de pagar cantidades menores. En todos esos casos, lo que viene ahora se calcula con lo que vino antes. A esa idea se la llama recurrencia.

Una recurrencia tiene siempre dos partes. La primera es la regla, que dice cómo obtener el término siguiente a partir de los anteriores. La segunda son los valores de partida, que se llaman casos base y que no se deducen de nada: se dan. Sin regla no hay avance. Sin casos base no hay punto de partida. Cuando falta cualquiera de las dos, la definición queda coja, y buena parte del bloque consiste en aprender a no dejarla coja.

El bloque tiene tres hilos que se trenzan. El primero es matemático: qué sucesiones nacen de una regla recurrente, cómo se les halla una fórmula directa y qué dice esa fórmula sobre el tamaño del resultado. Aquí viven las recurrencias lineales, las ecuaciones características, las funciones generadoras y las matrices. El segundo hilo es computacional: cómo se escribe una recurrencia como programa, cuánto cuesta ejecutarlo y cómo se evita repetir trabajo con la memoización y la programación dinámica. El tercer hilo es de demostración: cómo se prueba que una recurrencia hace lo que decimos, con invariantes, cotas e inducción fuerte.

¿Por qué esto importa en un programa sobre azar e incertidumbre? Porque muchas cantidades de ese mundo se definen paso a paso. Las probabilidades de un recorrido aleatorio se calculan sumando las del paso anterior. El número de secuencias de resultados que cumplen una condición se cuenta con una recurrencia. Los procesos que evolucionan en el tiempo, como un saldo o una cola, son sucesiones recursivas. Y el coste de los algoritmos que usaremos en simulación y en conteo se expresa con recurrencias. Este bloque da el lenguaje y las herramientas para todo eso, y deja preparado el terreno para el conteo avanzado.

Un aviso sobre el estado del trabajo. El temario de las veinte clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio del bloque entero, no una clase terminada, y nada de ello está revisado todavía por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

El bloque tiene dos prerrequisitos: [B05](../B05/README.md), que trata de lógica y demostración, y [B06](../B06/README.md), que trata de conjuntos y relaciones. Cada uno aporta algo distinto y necesario.

De la lógica y la demostración se toma la inducción. Una recurrencia define una sucesión, pero para afirmar algo sobre todos sus términos hace falta demostrarlo, y la herramienta natural es la inducción: se prueba el caso base, se prueba que cada paso conserva la propiedad y se concluye para todos. Sin esa técnica, una fórmula cerrada sería un acto de fe. Con ella es un teorema. También se usa la lógica para razonar con cuidado sobre los casos base, que es donde casi todos los errores se esconden.

De los conjuntos y las relaciones se toma el lenguaje de las sucesiones y las funciones. Una sucesión es una función cuyo dominio son los números naturales. Muchos conteos se plantean como «el conjunto de todas las secuencias de longitud n que cumplen tal cosa», y la recurrencia sale de partir ese conjunto en trozos que no se solapan y cuyo total se suma. Esa técnica de partir y sumar es pura teoría de conjuntos. Las relaciones, además, sirven para hablar de orden y de dependencia entre subproblemas, que es lo que organiza la programación dinámica.

¿Y qué viene después? El bloque siguiente trata de la complejidad discreta, y allí las recurrencias de divide y vencerás son protagonistas: sin ellas no se puede medir cuánto cuesta un algoritmo recursivo. Más adelante, los bloques de conteo básico y de conteo avanzado usan una y otra vez la misma maniobra: contar con una recurrencia y resolverla con funciones generadoras. La justificación de este bloque en el currículo lo dice con claridad: hay que diferenciar la fórmula recurrente, su implementación y su coste, y enlazarlo todo con el conteo avanzado.

Hay además una razón de método. Este es el primer bloque donde se separan tres cosas que en la escuela suelen mezclarse: lo que se define, lo que se calcula y lo que se demuestra. Aprender a distinguirlas es una de las habilidades más rentables de todo el programa.

## Antes de empezar

Necesitas tres cosas. La primera es soltura con el álgebra básica: despejar una incógnita, operar con potencias y resolver una ecuación de segundo grado. La segunda es haber visto una demostración por inducción, aunque sea una sola. La tercera es leer un programa muy corto en Python sin asustarte. No hace falta programar bien; basta con entender qué hace una función que se llama a sí misma.

Conviene fijar el vocabulario desde ya. Una sucesión es una lista ordenada de números que se indexa con los naturales. Se escribe a₀, a₁, a₂, y así sucesivamente, y el subíndice se llama índice. Una recurrencia de orden k es una regla en la que cada término depende de los k anteriores. La de Fibonacci es de orden dos, porque cada término usa los dos anteriores. El orden dice cuántos casos base hacen falta: uno por cada término del que depende la regla.

Tres hábitos te ayudarán durante todo el bloque. El primero es calcular a mano los primeros términos antes de buscar ninguna fórmula. Seis o siete valores bastan para sospechar un patrón. El segundo es comprobar siempre la fórmula hallada contra esos valores. El tercero es preguntarse, ante cada recurrencia, cuántos casos base necesita y si realmente los tiene todos.

En cuanto al código, se usa Python como cuaderno de comprobación. Los fragmentos son breves y se centran en cuatro herramientas: una función que se llama a sí misma, un diccionario o una lista para guardar resultados, un bucle que rellena una tabla y un pequeño producto de matrices. Las cifras de los ejemplos se han calculado ejecutando esos fragmentos. Si una cifra no coincide con la tuya, primero revisa tus casos base.

Una nota de notación. En el texto los números se escriben como en español, con coma decimal. En el código se usa el punto, que es lo que entiende el lenguaje. La notación O grande, que mide cómo crece un coste, se explica cuando aparece. Los términos técnicos se dan con su equivalente en inglés en el glosario final, porque la mayor parte de las fuentes están en ese idioma.

## Mapa del bloque

El bloque tiene veinte clases en dos fases. La primera, el núcleo conceptual, tiene diez clases y va de la idea de sucesión hasta la inducción fuerte. En ella se aprende qué es una recurrencia, cómo se escribe como programa, cómo se resuelve el caso lineal más famoso, cómo se ahorra trabajo y cómo se demuestra que todo funciona. La segunda fase, la profundización y transferencia, tiene otras diez y generaliza: ecuaciones características, términos no homogéneos, divide y vencerás, el teorema maestro, las tablas de estados, la reconstrucción de soluciones, las matrices, las series generadoras y la convergencia.

El diagrama siguiente muestra cómo se apoyan las ideas. Cada flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  S[Sucesiones] --> R[Recursión]
  R --> FI[Fibonacci]
  FI --> RL[Recurrencias lineales]
  RL --> FG[Funciones generadoras]
  R --> ME[Memoización]
  ME --> PD[Programación dinámica]
  R --> IV[Invariantes]
  IV --> CO[Cotas]
  R --> IF[Inducción fuerte]
  RL --> EC[Ecuaciones características]
  EC --> NH[No homogéneas]
  R --> DV[Divide y vencerás]
  DV --> TM[Teorema maestro]
  PD --> TE[Tabulación de estados]
  TE --> RS[Reconstrucción de soluciones]
  RL --> MA[Matrices]
  FG --> SG[Series generadoras]
  S --> CV[Convergencia]
  IF --> CB[Casos base]
```

La primera figura es el mapa de las veinte clases en su orden de estudio. Cada ficha lleva su código de clase y su título. La fila de arriba, en ámbar, es el núcleo conceptual. La de abajo, en azul, es la profundización. La línea punteada recuerda que, al acabar la primera fila, se sigue por la segunda.

![Mapa de las veinte clases del bloque B09 en dos fases](../../assets/diagrams/B09/01-mapa-de-clases.svg)

Fíjate en la numeración. Los códigos de la fase uno avanzan de dos en dos, de C01 a C19, y los de la fase dos avanzan de uno en uno, de C21 a C30. Es una herencia de cómo se numeró el programa y no indica dificultad ni orden. Manda la secuencia de estudio, que es la del mapa.

La segunda figura es la imagen que justifica medio bloque. Muestra el árbol de llamadas de la función de Fibonacci escrita de la forma más ingenua. El valor que se pide es el de la posición cinco, y para obtenerlo el programa hace quince llamadas, aunque solo hay seis valores distintos que calcular. Los nodos naranja son repeticiones. Los verdes son la primera vez que se calcula cada valor. A la derecha se ve la lista de seis valores que guarda la versión con memoria.

![Árbol de llamadas de fib(5) con las repeticiones señaladas](../../assets/diagrams/B09/02-arbol-fibonacci-memoizacion.svg)

Lo que enseña el árbol es que escribir bien una recurrencia no basta. Hay que mirar cuánto trabajo repite. La memoización y la programación dinámica nacen de mirar ese dibujo y decir: guardemos lo que ya sabemos. Volveremos a esta figura en las clases de memoización, de programación dinámica y de tabulación de estados.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B09-C01 — Sucesiones](B09-C01.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C03 — Recursión](B09-C03.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C05 — Fibonacci](B09-C05.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C07 — Recurrencias lineales](B09-C07.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C09 — Funciones generadoras](B09-C09.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C11 — Memoización](B09-C11.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C13 — Programación dinámica](B09-C13.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C15 — Invariantes](B09-C15.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C17 — Cotas](B09-C17.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C19 — Inducción fuerte](B09-C19.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C21 — Ecuaciones características](B09-C21.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C22 — Recurrencias no homogéneas](B09-C22.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C23 — Recurrencias de divide y vencerás](B09-C23.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C24 — Teorema maestro y límites](B09-C24.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C25 — Tabulación de estados](B09-C25.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C26 — Reconstrucción de soluciones](B09-C26.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C27 — Recurrencias matriciales](B09-C27.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C28 — Series generadoras ordinarias y exponenciales](B09-C28.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C29 — Convergencia de sucesiones recursivas](B09-C29.md) | 📝 ficha (por desarrollar) | B05, B06 |
| [B09-C30 — Verificación de casos base](B09-C30.md) | 📝 ficha (por desarrollar) | B05, B06 |
<!-- clases:fin -->

## Clase por clase

Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar. Lo que sigue describe lo que se estudia, no una clase ya escrita.

### B09-C01 — Sucesiones

La pregunta de esta clase es cómo se habla con rigor de una lista infinita de números ordenados. Una sucesión es una función que a cada índice natural le asigna un valor. En lugar de escribir f de n se escribe aₙ, con el índice abajo, pero es lo mismo. Hay dos maneras de darla. Una es la fórmula explícita, que da el término n directamente. La otra es la recurrencia, que lo da a partir de los anteriores.

Un ejemplo breve: la sucesión que empieza en 3 y suma 4 cada vez. La fórmula explícita es 3 más 4n. La recurrencia es a₀ igual a 3 y aₙ igual a aₙ₋₁ más 4. Ambas dan 3, 7, 11, 15. La clase compara las dos formas y estudia las sucesiones aritméticas y geométricas como primeros casos.

Lo que más cuesta es el índice: empezar en cero o en uno cambia todas las fórmulas, y mezclar ambas convenciones produce errores de una unidad. Conecta con Recursión, que usa la recurrencia como programa, y con Convergencia de sucesiones recursivas, que pregunta adónde se acerca la lista.

### B09-C03 — Recursión

Aquí se responde a cómo se escribe un programa que se resuelve a sí mismo. Una función recursiva se llama con una versión más pequeña del mismo problema. Necesita dos piezas: un caso base, que se resuelve sin más llamadas, y un paso recursivo, que reduce el problema y se apoya en la respuesta de la llamada más pequeña. Es la misma estructura que la recurrencia matemática, vista como código.

Un ejemplo breve: el factorial de n se define como n por el factorial de n menos uno, con el factorial de cero igual a uno. Al ejecutarlo para n igual a 4, las llamadas se apilan hasta llegar al caso base y luego se resuelven de vuelta, devolviendo 1, 1, 2, 6 y 24.

Cuesta tener fe en que la llamada interior «ya funciona». La clave es razonar por inducción: si la función es correcta para los problemas más pequeños, lo es para este. También cuesta ver la pila de llamadas y el riesgo de que no termine nunca. Conecta con Sucesiones, con Fibonacci y con Inducción fuerte, que es la forma de demostrar que una función recursiva es correcta.

### B09-C05 — Fibonacci

La pregunta es qué pasa cuando cada término depende de los dos anteriores. La sucesión de Fibonacci empieza en 0 y 1, y cada término es la suma de los dos que lo preceden: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55. Es el ejemplo estándar de recurrencia de orden dos, y sirve de laboratorio para casi todo lo que viene después.

Un ejemplo breve: el número de formas de subir una escalera de diez peldaños dando pasos de uno o de dos es 89, que es el término once de la sucesión. La razón es que el último paso fue de uno, y quedaban nueve peldaños, o fue de dos, y quedaban ocho. La clase también estudia que el cociente entre términos consecutivos se acerca a la razón áurea, cerca de 1,618.

Cuesta sobre todo ver que la versión recursiva ingenua hace un trabajo enorme: para el término veinticinco ejecuta 242.785 llamadas. Eso motiva la memoización. Conecta con Recurrencias lineales, con Matrices y con Funciones generadoras.

### B09-C07 — Recurrencias lineales

Esta clase responde a cómo se estudian, en general, las recurrencias donde cada término es una combinación de los anteriores con coeficientes fijos. Se llaman lineales porque los términos anteriores aparecen sumados y multiplicados por constantes, sin elevarlos al cuadrado ni multiplicarlos entre sí. Se llaman homogéneas cuando no hay un término suelto añadido.

Un ejemplo breve: aₙ igual a 5 aₙ₋₁ menos 6 aₙ₋₂, con a₀ igual a 0 y a₁ igual a 1, da 0, 1, 5, 19, 65, 211. La clase enseña la idea central: las soluciones se pueden sumar y multiplicar por constantes y siguen siendo soluciones, y el número de casos base fija cuántas soluciones independientes existen.

Lo que más cuesta es aceptar que una fórmula con potencias, como tres a la n menos dos a la n, reproduce exactamente la secuencia. Conviene comprobarlo con los primeros valores. Conecta con Ecuaciones características, que da el método para hallar esa fórmula, y con Recurrencias no homogéneas, que añade un término suelto.

### B09-C09 — Funciones generadoras

La pregunta es cómo se puede guardar toda una sucesión dentro de un solo objeto algebraico. La función generadora de una sucesión es una serie de potencias cuyos coeficientes son los términos: a₀ más a₁ x más a₂ x² y así sucesivamente. Se trata la serie como una cuenta formal, sin preocuparse por si converge para algún valor concreto de x.

Un ejemplo breve: la serie con todos los coeficientes iguales a uno equivale a una fracción, uno entre uno menos x. Para Fibonacci, la recurrencia se traduce en una ecuación sencilla para la función generadora, y despejando se obtiene una fracción con el polinomio uno menos x menos x² en el denominador.

Cuesta la idea de que x no es un número que se evalúa, sino un marcador de posición que lleva la cuenta del índice. También cuesta pasar de la fracción de vuelta a los coeficientes. Conecta con Recurrencias lineales y con Series generadoras ordinarias y exponenciales, que amplía la familia de series.

### B09-C11 — Memoización

Aquí se responde a cómo evitar que un programa recursivo repita la misma cuenta mil veces. La memoización consiste en guardar en una tabla el resultado de cada llamada la primera vez, y consultar la tabla antes de calcular. Si el valor ya está, se devuelve; si no, se calcula, se guarda y se devuelve.

Un ejemplo breve: con memoria, el término cincuenta de Fibonacci se obtiene con unas pocas decenas de operaciones en lugar de billones de llamadas, y da 12.586.269.025. El árbol de llamadas de la segunda figura del bloque lo resume: quince llamadas se reducen a seis valores.

Lo que cuesta es decidir qué forma tiene la clave de la tabla, y notar que la memoización solo ayuda cuando los subproblemas se repiten de verdad. Además gasta memoria y puede agotar la pila de llamadas si la recursión es muy profunda. Conecta con Recursión, con Programación dinámica, que hace lo mismo de abajo arriba, y con Tabulación de estados.

### B09-C13 — Programación dinámica

La pregunta es cómo resolver problemas de optimización o de conteo que se descomponen en subproblemas que se solapan. La programación dinámica tiene dos ingredientes: una subestructura, es decir, la respuesta global se compone de respuestas a problemas más pequeños; y un solapamiento, es decir, esos problemas más pequeños se repiten. Entonces se resuelve cada uno una vez, normalmente rellenando una tabla en un orden adecuado.

Un ejemplo breve: contar de cuántas maneras se pueden pagar cien unidades con monedas de 1, 5, 10, 25 y 50. La respuesta es 292, y se obtiene con una tabla de cien casillas que se actualiza moneda a moneda. La clase insiste en el tamaño del problema, la relación entre estados y el orden de cálculo.

Cuesta definir bien el estado, que es lo mínimo que hay que recordar para seguir. Un estado mal elegido da una tabla enorme o una respuesta incorrecta. Conecta con Memoización, con Tabulación de estados y con Reconstrucción de soluciones.

### B09-C15 — Invariantes

La pregunta es cómo se razona sobre un proceso que se repite sin tener que seguirlo paso a paso. Un invariante es una propiedad que se cumple antes de empezar y que cada paso conserva. Si se cumple al principio y nunca se rompe, se cumple al final, y de ella se puede extraer la conclusión que interesa.

Un ejemplo breve: en el algoritmo de Euclides, el máximo común divisor de la pareja de números no cambia en ningún paso. Por eso, cuando el resto llega a cero, el último divisor es el máximo común divisor de la pareja original. El invariante convierte un proceso en una demostración.

Cuesta elegir el invariante, porque exige un poco de intuición: debe ser lo bastante fuerte para dar la conclusión y lo bastante débil para conservarse. Conecta con Inducción fuerte, que demuestra que se conserva, y con Verificación de casos base, que garantiza que se cumple al comenzar.

### B09-C17 — Cotas

La pregunta es cómo acotar el tamaño de un término cuando todavía no tenemos una fórmula exacta. Una cota superior asegura que el valor no pasa de cierto límite; una cota inferior asegura que no baja de otro. A menudo basta una cota para decidir si un algoritmo es viable o si una sucesión diverge.

Un ejemplo breve: los términos de Fibonacci cumplen que el término n es como máximo dos elevado a n. Se prueba por inducción, usando que dos elevado a n menos uno más dos elevado a n menos dos es menor que dos elevado a n. La clase introduce también la notación asintótica, que describe el crecimiento sin cifras exactas.

Cuesta elegir una cota que sea demostrable y a la vez útil, porque una cota demasiado holgada no dice nada. Conecta con Invariantes, con Teorema maestro y límites, y con Convergencia de sucesiones recursivas.

### B09-C19 — Inducción fuerte

La pregunta es qué hacer cuando, para demostrar el paso n, no basta conocer el paso anterior. En la inducción fuerte se supone que la propiedad vale para todos los valores menores que n, no solo para n menos uno, y con eso se demuestra para n. Es el esquema natural para recurrencias de orden mayor que uno y para funciones recursivas que se llaman con varios tamaños.

Un ejemplo breve: demostrar que todo entero mayor que uno es producto de primos. Si n es primo, ya está. Si no, se parte como un producto de dos números menores, y cada uno, por hipótesis, es producto de primos. Se usan muchos valores anteriores a la vez.

Cuesta entender que no es una técnica más potente en lo lógico, sino más cómoda: toda inducción fuerte puede reescribirse como ordinaria. También cuesta acordarse de que cada caso base necesario debe comprobarse. Conecta con Recursión, con Cotas y con Verificación de casos base.

### B09-C21 — Ecuaciones características

La pregunta es cómo se halla una fórmula cerrada para una recurrencia lineal homogénea con coeficientes constantes. La idea es probar soluciones de la forma r elevado a n. Al sustituir, la recurrencia se convierte en una ecuación polinómica en r, la ecuación característica. Sus raíces dicen qué potencias sirven, y la solución general es una combinación de ellas.

Un ejemplo breve: para aₙ igual a 5 aₙ₋₁ menos 6 aₙ₋₂, la ecuación es r² menos 5r más 6, con raíces 2 y 3. La solución es A por 2ⁿ más B por 3ⁿ, y los casos base fijan A y B. Con a₀ igual a 0 y a₁ igual a 1 resulta 3ⁿ menos 2ⁿ. Para Fibonacci las raíces son irracionales y dan la fórmula de Binet.

Cuesta cuando hay raíces repetidas, que exigen añadir un factor n, y cuando son complejas. Conecta con Recurrencias lineales y con Recurrencias no homogéneas.

### B09-C22 — Recurrencias no homogéneas

La pregunta es qué cambia cuando a la recurrencia lineal se le suma un término que no depende de los anteriores. La solución se escribe como la suma de dos piezas: la solución general de la parte homogénea y una solución particular que absorbe el término suelto. Se busca la particular con un tanteo guiado por la forma del término.

Un ejemplo breve: aₙ igual a 2 aₙ₋₁ más 1, con a₀ igual a 0. Una solución particular es la constante menos uno, y la homogénea es A por 2ⁿ. Con el caso base se obtiene 2ⁿ menos 1, que es el número mínimo de movimientos de la torre de Hanoi con n discos.

Cuesta saber qué tanteo probar, y no olvidar que las constantes del caso base se calculan al final, con la solución completa y no solo con la homogénea. Conecta con Ecuaciones características y con Recurrencias de divide y vencerás.

### B09-C23 — Recurrencias de divide y vencerás

La pregunta es cuánto cuesta un algoritmo que parte el problema en trozos más pequeños, los resuelve y combina las respuestas. Su coste se describe con una recurrencia donde el tamaño se divide, como T de n igual a a veces T de n entre b más el coste de combinar.

Un ejemplo breve: la ordenación por mezcla parte la lista en dos mitades y las funde con n pasos. Con T de uno igual a cero, resulta que T de 1024 vale 10.240, que es 1024 por diez. La clase enseña a dibujar el árbol de recursión y a sumar el trabajo por niveles.

Cuesta la aritmética cuando n no es potencia de la base, porque aparecen suelos y techos. Se resuelve estudiando primero las potencias exactas. Conecta con Teorema maestro y límites, con Cotas y con el bloque de Complejidad discreta.

### B09-C24 — Teorema maestro y límites

La pregunta es si existe una receta que resuelva de un golpe las recurrencias de divide y vencerás. El teorema maestro compara dos fuerzas: lo que cuesta combinar en cada nivel y cuánto crece el número de subproblemas. Según cuál domine, el coste total lo manda la raíz, las hojas o está equilibrado entre niveles.

Un ejemplo breve: con T de n igual a 3 T de n entre 2 más n, dominan las hojas y el coste crece como n elevado a log₂ 3, cerca de n elevado a 1,585. Con n igual a 1024, el valor exacto es 175.099.

Cuesta recordar los casos y, sobre todo, sus límites: el teorema no cubre todas las recurrencias, por ejemplo cuando los trozos no son del mismo tamaño o la diferencia con el término de combinación es pequeña. Hay que saber detectar cuándo no se aplica. Conecta con Divide y vencerás y con Cotas.

### B09-C25 — Tabulación de estados

La pregunta es cómo se organiza una tabla de programación dinámica de forma que todo lo que se necesite ya esté calculado. Tabular es rellenar de abajo arriba, en un orden compatible con las dependencias. Se identifican los estados, las transiciones entre ellos y el orden en que se visitan.

Un ejemplo breve: la subsucesión común más larga de dos palabras. Para las cadenas ABCBDAB y BDCABA, la tabla tiene ocho por siete casillas y el valor final es 4. Cada casilla depende de su vecina de arriba, de la izquierda y de la diagonal.

Cuesta ver que el orden de rellenado es un recorrido por dependencias, y que a veces basta guardar solo la fila anterior para ahorrar memoria. Conecta con Programación dinámica, con Memoización y con Reconstrucción de soluciones.

### B09-C26 — Reconstrucción de soluciones

La pregunta es cómo pasar del valor óptimo a la solución concreta que lo logra. Una tabla suele decir cuánto vale lo mejor, pero no cuál es. Para recuperarla se guarda, en cada estado, qué decisión lo produjo, o se recorre la tabla hacia atrás repitiendo las comparaciones.

Un ejemplo breve: en la subsucesión común más larga de ABCBDAB y BDCABA, la tabla da longitud 4, y recorriéndola desde la última casilla se recupera una subsucesión concreta de cuatro letras, como BCBA. Puede haber varias soluciones de igual valor.

Cuesta decidir qué empates se rompen y cómo, y no confundir el valor con la solución. Conecta con Tabulación de estados y con Programación dinámica.

### B09-C27 — Recurrencias matriciales

La pregunta es cómo se acelera el cálculo de un término lejano. Una recurrencia lineal de orden k se puede escribir como el producto de una matriz por un vector de k términos. Pasar de un paso al siguiente es multiplicar por esa matriz, y llegar al paso n es multiplicar n veces, es decir, elevar la matriz a la n.

Un ejemplo breve: para Fibonacci, la matriz es de dos por dos, con filas 1 1 y 1 0. Elevándola por cuadrados sucesivos, el término cincuenta, 12.586.269.025, sale con unas seis elevaciones al cuadrado y unos pocos productos, en lugar de cincuenta sumas.

Cuesta el paso de escribir la matriz sin equivocarse de orden, y entender que la rapidez viene de elevar al cuadrado y no de la matriz en sí. Conecta con Recurrencias lineales, con Fibonacci y con el bloque de Álgebra lineal.

### B09-C28 — Series generadoras ordinarias y exponenciales

La pregunta es cuándo conviene una serie ordinaria y cuándo una exponencial. La ordinaria lleva el término aₙ junto a xⁿ y sirve para contar objetos sin etiquetas, como composiciones de un número. La exponencial lleva aₙ junto a xⁿ dividido entre n factorial y sirve para objetos etiquetados, donde el orden de las etiquetas importa.

Un ejemplo breve: los números de Catalan, 1, 1, 2, 5, 14, 42, 132, siguen una recurrencia con una suma de productos. Esa suma de productos es exactamente la forma en que se multiplican dos series, y por eso la serie los captura bien.

Cuesta saber cuál elegir y leer las operaciones de series como operaciones de conteo: sumar series es unir casos, multiplicarlas es combinar partes. Conecta con Funciones generadoras y con el bloque de Conteo avanzado.

### B09-C29 — Convergencia de sucesiones recursivas

La pregunta es adónde se acerca una sucesión definida por recurrencia, y si de verdad llega. Se estudia el punto fijo, un valor que la regla deja inalterado, y si los términos se acercan a él o se alejan. Es el análisis de estabilidad más sencillo.

Un ejemplo breve: aₙ igual a la mitad de aₙ₋₁ más 3, con a₀ igual a 0, da 3, 4,5, 5,25, 5,625, 5,8125 y se acerca a 6, el punto fijo. Otro ejemplo es el método de Newton para la raíz de dos, que desde 3/2 da 17/12, 577/408 y 665857/470832, y duplica casi las cifras correctas en cada paso.

Cuesta distinguir una sucesión que converge de una que parece converger porque los primeros términos se parecen. Conecta con Cotas, con Sucesiones y con el bloque de Caos y dinámica.

### B09-C30 — Verificación de casos base

La pregunta es cómo estar seguros de que una recurrencia, una función recursiva o una inducción arrancan bien. Los casos base son la parte más pequeña y la que más errores esconde: uno que falta deja la definición incompleta, uno equivocado propaga el error a todo, y uno que se omite en una inducción fuerte puede invalidar la prueba.

Un ejemplo breve: una función recursiva para Fibonacci que solo trate el caso cero fallará con la entrada uno, porque pedirá el término menos uno. La clase da una lista de comprobación: cuántos casos base exige el orden, si cubren todos los tamaños pequeños y si la regla los alcanza siempre.

Cuesta porque los casos base parecen triviales y se revisan con prisa. Conecta con Inducción fuerte, con Recursión y con Invariantes, y cierra el bloque con una pregunta de higiene que vale para todo lo anterior.

## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las veinte clases. Si las tienes claras, cada clase nueva es una variación sobre ellas.

### Regla y casos base: las dos mitades de una recurrencia

Una recurrencia no es una fórmula; es una fórmula más un punto de partida. La regla dice cómo avanzar y los casos base dicen desde dónde. Con la misma regla y casos base distintos salen sucesiones distintas. La regla aₙ igual a aₙ₋₁ más aₙ₋₂ da Fibonacci si se empieza en 0 y 1, y da la sucesión de Lucas si se empieza en 2 y 1.

Una analogía: la regla es el reglamento de un juego y los casos base son la posición inicial del tablero. El mismo reglamento con otra posición inicial da otra partida. El límite de la analogía es que en un juego se puede empezar de muchas formas, mientras que una recurrencia de orden k pide exactamente k valores iniciales. Ni uno menos, porque la regla no podría arrancar; ni uno más, porque sobraría y podría contradecir lo que la regla ya determina.

### Definir, calcular y demostrar son tres cosas distintas

Esta es la distinción que ordena el bloque. Definir es decir qué sucesión se quiere: eso lo hace la recurrencia. Calcular es obtener un término concreto: se puede hacer con recursión, con memoria, con una tabla o con una fórmula. Demostrar es probar una propiedad para todos los términos: se hace con inducción, con invariantes o con cotas.

Una misma sucesión admite muchos métodos de cálculo con costes muy distintos. La definición de Fibonacci no cambia, pero calcularla con la recursión ingenua es exponencialmente más caro que hacerlo con un bucle, y este es a su vez más lento, para posiciones enormes, que elevar una matriz al cuadrado repetidamente. Confundir la definición con el método de cálculo lleva a creer que «la recurrencia es lenta», cuando lo lento es una forma concreta de ejecutarla.

### Fórmula cerrada frente a recurrencia

Una fórmula cerrada da el término n sin pasar por los anteriores. Una recurrencia lo da paso a paso. La fórmula cerrada es cómoda para saber cómo crece la sucesión, y la recurrencia suele ser más fácil de escribir y de justificar. Pasar de una a otra es el trabajo de la ecuación característica, de las funciones generadoras y de la intuición.

Pero «cerrada» no significa «mejor». La fórmula de Fibonacci con la raíz de cinco usa números irracionales, y calculada con decimales de precisión limitada se equivoca para posiciones grandes. En cambio, la recurrencia con enteros es exacta. La buena práctica es usar la fórmula para entender el crecimiento y la recurrencia con enteros para obtener cifras exactas.

### Subproblemas que se repiten

El árbol de la segunda figura es la imagen central de la parte computacional. Una recursión que se divide en subproblemas independientes, como la ordenación por mezcla, no repite trabajo: cada trozo se resuelve una vez. Una recursión cuyos subproblemas se solapan, como Fibonacci, repite trabajo sin límite. La diferencia decide si se necesita memoria.

Para decidir, se hace una pregunta sencilla: ¿hay algún valor de la entrada con el que la función se llame más de una vez? Si la respuesta es sí, guardar los resultados ahorra tiempo. Si la respuesta es no, guardar solo gasta memoria. La memoización y la programación dinámica son dos maneras de guardar: una de arriba abajo, bajo demanda, y otra de abajo arriba, rellenando todo en orden.

### Estado: lo mínimo que hay que recordar

El estado es la información que basta para seguir adelante sin mirar el pasado. En Fibonacci, el estado son los dos últimos valores. En el pago con monedas, es la cantidad que queda por pagar y las monedas que aún se pueden usar. Elegir bien el estado es el arte de la programación dinámica: un estado demasiado pobre pierde información y da respuestas falsas, y uno demasiado rico crea una tabla gigantesca.

Una buena prueba es preguntarse cuántos estados distintos hay. El coste de la tabla es, aproximadamente, ese número multiplicado por lo que cuesta calcular cada casilla. Si el número de estados crece de forma exponencial, la técnica no ayuda.

### Contar el coste con otra recurrencia

El tiempo de un programa recursivo se describe con otra recurrencia. Si una función hace una llamada con un tamaño menor en uno y un trabajo constante, el coste crece linealmente. Si hace dos llamadas con tamaño menor en uno, crece de forma exponencial. Si parte en dos mitades y combina en tiempo lineal, crece como n por el logaritmo de n. Resolver esas recurrencias con el árbol de recursión o con el teorema maestro es lo que permite comparar algoritmos sin ejecutarlos.

Recuerda que estas cifras hablan de cómo crece el coste, no de segundos. Una constante grande puede hacer que un método asintóticamente peor sea más rápido para tamaños pequeños. Por eso el bloque insiste en dar siempre los dos datos: la forma del crecimiento y, cuando se mide, el tamaño concreto.

### Convergencia: adónde va una sucesión recursiva

Cuando la regla se aplica una y otra vez, los términos pueden estabilizarse, crecer sin límite, oscilar o comportarse de forma errática. Un punto fijo es un valor que, al aplicarle la regla, se devuelve a sí mismo. Si los términos se acercan a él, el punto fijo es estable. Para reglas del tipo «la mitad del anterior más una constante» se acercan siempre. Para otras, como las que duplican el error cada vez, se alejan.

El ejemplo más simple es el de la media entre un valor y su inverso, que lleva a la raíz cuadrada. Que una sucesión se acerque a un valor no significa que lo alcance: la distancia puede ser tan pequeña como se quiera sin llegar a cero. Esa distinción es la entrada al bloque de límites y de dinámica.

## Ejemplos guiados

Todas las cifras de estos ejemplos se han calculado ejecutando código. Sigue cada paso a mano y compara al final.

### Ejemplo 1: cuánto trabajo repite la recursión ingenua

Queremos el término veinticinco de Fibonacci con la función recursiva más directa: si n es menor que dos, devolver n; si no, sumar la llamada con n menos uno y la llamada con n menos dos.

Paso 1: la sucesión empieza 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, y el término veinticinco es 75.025. Paso 2: se cuentan las llamadas. Para el término cinco hay quince, como muestra la segunda figura del bloque. Para el veinticinco hay 242.785. Paso 3: se compara con la cantidad de valores distintos, que son veintiséis, del cero al veinticinco. Se hacen casi diez mil veces más llamadas que valores necesarios.

Hay una regularidad: el número de llamadas del término n es dos veces el término n más uno de Fibonacci, menos uno. Para n igual a 25, el término 26 es 121.393, y dos por 121.393 menos uno es 242.785. Con memoria, cada valor se calcula una vez y el cómputo se reduce a veintiséis cálculos.

```python
llamadas = 0
def fib(n):
    global llamadas
    llamadas += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)
print(fib(25), llamadas)  # 75025 242785
```

### Ejemplo 2: hallar y comprobar una fórmula cerrada

Sea aₙ igual a 5 aₙ₋₁ menos 6 aₙ₋₂, con a₀ igual a 0 y a₁ igual a 1. Primero se calculan los términos: a₂ es 5 por 1 menos 6 por 0, es decir 5; a₃ es 5 por 5 menos 6 por 1, es decir 19; a₄ es 65; a₅ es 211. La lista hasta el índice diez termina en 58.025.

Ahora la ecuación característica. Se prueba aₙ igual a rⁿ y queda r² igual a 5r menos 6, es decir r² menos 5r más 6 igual a cero. Se factoriza como r menos 2 por r menos 3, de modo que las raíces son 2 y 3. La solución general es A por 2ⁿ más B por 3ⁿ.

Los casos base fijan las constantes. Con n igual a 0, A más B es 0. Con n igual a 1, 2A más 3B es 1. De la primera, A es menos B; sustituyendo, B es 1 y A es menos 1. La fórmula es 3ⁿ menos 2ⁿ. Comprobación: para n igual a 10, 59.049 menos 1.024 da 58.025, igual que la recurrencia. Siempre se comprueba con varios valores, no con uno solo.

```python
a = [0, 1]
for n in range(2, 11):
    a.append(5*a[-1] - 6*a[-2])
print(a[10], 3**10 - 2**10)  # 58025 58025
```

### Ejemplo 3: el coste de la ordenación por mezcla

La ordenación por mezcla parte la lista en dos mitades, ordena cada una y las funde. Si T de n es el número de pasos de fusión, la recurrencia es T de n igual a T de la mitad más T de la otra mitad más n, con T de uno igual a cero.

Paso 1: para n igual a 8, T de 8 es 24. Se ve por niveles: el primer nivel funde con 8 pasos, el segundo con dos fusiones de 4, que suman 8, y el tercero con cuatro fusiones de 2, que suman otros 8. Tres niveles de 8 pasos dan 24. Paso 2: el número de niveles para n igual a una potencia de dos es el logaritmo en base dos de n, así que T de n es n por log₂ n. Paso 3: para n igual a 1.024, hay diez niveles de 1.024 pasos y T es 10.240. Para n igual a 1.000, que no es potencia de dos, el cálculo exacto da 9.976, una cifra muy cercana a 1.000 por log₂ 1.000, que ronda 9.966. El orden de magnitud es el mismo.

El árbol de recursión explica por qué el trabajo se reparte por igual entre los niveles. Es el caso equilibrado del teorema maestro.

```python
from functools import lru_cache
@lru_cache(None)
def T(n): return 0 if n == 1 else T(n//2) + T(n - n//2) + n
print(T(8), T(1024), T(1000))  # 24 10240 9976
```

### Ejemplo 4: formas de pagar una cantidad con monedas

¿De cuántas maneras se pueden pagar 100 unidades con monedas de 1, 5, 10, 25 y 50, sin importar el orden? El estado es la cantidad a pagar. Se empieza con una tabla de 101 casillas: una forma de pagar cero, y cero formas de pagar las demás. Después se procesa cada moneda y, para cada cantidad desde el valor de la moneda hasta cien, se suma a la casilla la de la cantidad menos la moneda.

Una prueba pequeña con solo tres monedas: pagar 10 con 1, 5 y 10 da cuatro formas. Son diez unidades sueltas; cinco más cinco unidades sueltas; dos de cinco; una de diez. Con las cinco monedas y cien unidades, el resultado es 292.

Conviene entender el orden de los bucles. Si se recorren primero las monedas y luego las cantidades, cada combinación se cuenta una vez. Si se invierten los bucles, se contarían las secuencias ordenadas, con muchas más formas. Es un error típico y cambia la pregunta que se contesta.

```python
def formas(t, monedas):
    w = [1] + [0]*t
    for c in monedas:
        for s in range(c, t+1):
            w[s] += w[s-c]
    return w[t]
print(formas(10, [1,5,10]), formas(100, [1,5,10,25,50]))  # 4 292
```

### Ejemplo 5: un término lejano con matrices

La recurrencia de Fibonacci se escribe con una matriz de dos por dos cuyas filas son 1 1 y 1 0. Multiplicada por el vector con dos términos consecutivos, avanza un paso. Elevada a la n, la entrada de arriba a la derecha es el término n.

Para n igual a 50 se escribe 50 en binario, 110010, y se eleva al cuadrado repetidamente: M, M², M⁴, M⁸, M¹⁶ y M³². Se multiplican solo las potencias que corresponden a las cifras uno del binario, que son M², M¹⁶ y M³². Son unos pocos productos de matrices de dos por dos en lugar de cuarenta y nueve sumas. El resultado es 12.586.269.025, igual al que da el bucle simple.

La ventaja no se nota con n igual a 50, pero sí con índices enormes, donde la cantidad de pasos crece como el logaritmo de n y no como n. Eso sí: los números mismos crecen y, si son gigantes, cada producto cuesta más. Se compara el método con un bucle sencillo y se comprueba que dan lo mismo.

```python
def mm(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def fibm(n):
    R, M = [[1,0],[0,1]], [[1,1],[1,0]]
    while n:
        if n & 1: R = mm(R, M)
        M = mm(M, M); n >>= 1
    return R[0][1]
print(fibm(50))  # 12586269025
```

### Ejemplo 6: dos sucesiones que convergen

Primera: aₙ igual a la mitad de aₙ₋₁ más 3, con a₀ igual a 0. Los términos son 3, 4,5, 5,25, 5,625, 5,8125 y 5,90625. El punto fijo cumple que x es la mitad de x más 3, de donde x vale 6. La distancia a 6 se reduce a la mitad en cada paso: 6, 3, 1,5, 0,75, y así sucesivamente. Es una convergencia lenta pero segura.

Segunda: el método de Newton para la raíz de dos, xₙ igual a la mitad de xₙ₋₁ más 2 entre xₙ₋₁, desde 3/2. Los términos exactos son 17/12, 577/408, 665.857/470.832, y en decimales 1,41666, 1,414215, 1,41421356237. El valor verdadero es casi 1,41421356237. Aquí los términos son fracciones, no decimales truncados, y el número de cifras correctas casi se duplica en cada paso.

La comparación enseña que dos sucesiones convergentes pueden hacerlo a ritmos muy distintos, y que decir «converge» no basta: hay que decir también cuánto tarda.

```python
from fractions import Fraction as F
x = F(3, 2)
for _ in range(3):
    x = (x + 2/x) / 2
    print(x, float(x))
```

## Errores frecuentes y malentendidos

El primer error es olvidar un caso base. Una recurrencia de orden dos que solo tiene un valor inicial no define nada, y una función recursiva sin caso base no termina. Se previene contando: orden k, k casos base.

El segundo es tomar mal los casos base. Empezar Fibonacci en 1 y 1 en lugar de 0 y 1 desplaza la sucesión una posición, y todas las fórmulas con índices dejan de coincidir. La causa suele ser mezclar convenciones de las fuentes. La defensa es escribir los tres primeros términos antes de nada.

El tercero es el error de una unidad en los índices, el famoso «fuera por uno». Aparece al pasar de la fórmula al código, cuando se confunde cuántos términos hay con cuál es el último índice. Se detecta con un caso pequeño calculado a mano.

El cuarto es creer que recursivo significa lento. La lentitud del ejemplo de Fibonacci viene del solapamiento de subproblemas, no de la recursión. La ordenación por mezcla es recursiva y muy eficiente. Se corrige preguntando si los subproblemas se repiten.

El quinto es memoizar siempre. Si los subproblemas no se repiten, la memoria solo gasta recursos. Además, en lenguajes con pila limitada, una recursión muy profunda puede fallar aunque esté memoizada, y entonces conviene la versión que rellena una tabla en un bucle.

El sexto es resolver una recurrencia y no comprobar. Un error de signo en una raíz da una fórmula que parece razonable. Basta comparar con los primeros seis o siete términos calculados a mano.

El séptimo es aplicar el teorema maestro fuera de su campo. Requiere subproblemas del mismo tamaño y una forma concreta del término de combinación. Si el problema se parte en trozos desiguales, hay que usar el árbol de recursión o una prueba por inducción.

El octavo es confundir la cota con el valor. Decir que el coste es del orden de n por el logaritmo de n no dice cuántos segundos tarda ni que sea mejor que un coste cuadrático para tamaños pequeños. Las constantes importan en la práctica.

El noveno es una trampa de las funciones generadoras: tratar x como un número y pretender evaluar la serie. En el tratamiento formal, la serie no se evalúa ni exige convergencia. Es una forma de llevar la cuenta, y las operaciones son álgebra de coeficientes.

El décimo es pensar que una sucesión que parece estabilizarse converge. Un puñado de términos parecidos no prueba nada. Hay sucesiones que se quedan casi quietas durante muchos pasos y luego se disparan. Se necesita un argumento: una cota, un punto fijo estable o una demostración.

## Glosario bilingüe

- **Sucesión / sequence**: lista ordenada de términos indexada por los naturales.
- **Término / term**: cada valor de una sucesión.
- **Índice / index**: posición de un término en la sucesión.
- **Recurrencia / recurrence relation**: regla que da un término a partir de los anteriores.
- **Orden de una recurrencia / order**: cuántos términos previos usa la regla.
- **Caso base / base case**: valor inicial dado, que no se deduce de la regla.
- **Recursión / recursion**: función que se define o se ejecuta llamándose a sí misma.
- **Fórmula cerrada / closed form**: expresión que da el término n sin pasar por los anteriores.
- **Recurrencia lineal homogénea / linear homogeneous recurrence**: combinación lineal de términos previos sin término suelto.
- **Ecuación característica / characteristic equation**: polinomio cuyas raíces dan las soluciones de una recurrencia lineal.
- **Solución particular / particular solution**: una solución concreta de la parte no homogénea.
- **Función generadora / generating function**: serie de potencias cuyos coeficientes son los términos.
- **Memoización / memoization**: guardar los resultados de llamadas para no repetirlas.
- **Programación dinámica / dynamic programming**: resolver subproblemas solapados una sola vez, guardando sus resultados.
- **Estado / state**: información mínima necesaria para continuar.
- **Tabulación / tabulation**: rellenar una tabla de estados de abajo arriba.
- **Invariante / invariant**: propiedad que un proceso conserva en cada paso.
- **Cota / bound**: límite superior o inferior para un valor.
- **Inducción fuerte / strong induction**: inducción que usa todos los casos anteriores como hipótesis.
- **Divide y vencerás / divide and conquer**: estrategia que parte un problema en trozos, los resuelve y combina.
- **Teorema maestro / master theorem**: receta para resolver ciertas recurrencias de divide y vencerás.
- **Punto fijo / fixed point**: valor que la regla de la recurrencia deja sin cambios.
- **Convergencia / convergence**: acercamiento de los términos a un valor límite.
- **Razón áurea / golden ratio**: límite del cociente de términos consecutivos de Fibonacci, cerca de 1,618.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente, y cada punto se comprueba con ejercicios y con la autoevaluación.

Podrás distinguir una sucesión, su regla recurrente y sus casos base, y decir cuántos casos base necesita una recurrencia de un orden dado. Podrás calcular a mano los primeros términos y detectar patrones sin fiarte de ellos hasta comprobarlos.

Podrás escribir una función recursiva con su caso base y su paso, razonar sobre su corrección por inducción y estimar cuántas llamadas hace. Podrás reconocer cuándo los subproblemas se solapan, y entonces aplicar memoización o rellenar una tabla, definiendo bien el estado y el orden de cálculo, y recuperar la solución concreta además del valor óptimo.

Podrás resolver recurrencias lineales homogéneas con la ecuación característica, tratar los términos sueltos con una solución particular, y comprobar la fórmula con varios términos. Podrás plantear la función generadora de una recurrencia sencilla y leer sus operaciones como operaciones de conteo.

Podrás plantear y resolver el coste de un algoritmo de divide y vencerás con el árbol de recursión o el teorema maestro, y saber cuándo este último no se aplica. Podrás escribir una recurrencia lineal con matrices y acelerar el cálculo de términos lejanos.

Y podrás demostrar propiedades con invariantes, cotas e inducción fuerte, y analizar a qué valor se acerca una sucesión recursiva, con argumentos y no con impresiones.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con las sucesiones, que dan el objeto de estudio. La recursión da la primera forma de calcular una sucesión definida por recurrencia, y Fibonacci es el ejemplo en el que todo se prueba por primera vez. De ahí salen dos caminos.

El primero es el camino de las fórmulas. Las recurrencias lineales sistematizan el caso de coeficientes constantes. Las funciones generadoras empaquetan la sucesión en un objeto algebraico, y la fase dos las completa con las ecuaciones características, los términos no homogéneos, las matrices y las series ordinarias y exponenciales. Todo ese camino responde a la pregunta de cómo es el término n sin pasar por los anteriores.

El segundo es el camino del cálculo. La memoización sale de ver el árbol repetido de Fibonacci. La programación dinámica generaliza la memoización a problemas de optimización y conteo. La tabulación de estados organiza la tabla y la reconstrucción de soluciones recupera la respuesta además del valor. Este camino responde a cuánto cuesta calcular y cómo ahorrar.

Un tercer hilo, transversal, es el de la demostración. Los invariantes, las cotas y la inducción fuerte garantizan que lo que escribimos es correcto y cuánto crece. La verificación de casos base cierra el círculo, porque todo el edificio descansa en los valores iniciales. El divide y vencerás y el teorema maestro unen el segundo y el tercer hilo: miden el coste de un cálculo recursivo con una demostración. Y la convergencia de sucesiones recursivas conecta el bloque con los límites y con la dinámica, que se retoman más adelante.

Si miras el mapa del principio, verás que casi cada clase de la segunda fase generaliza una de la primera. Es deliberado: cada idea vuelve dos veces, la primera para entenderla y la segunda para usarla con más generalidad y con costes a la vista.

## Debates abiertos y límites

Este bloque parece cerrado, pero tiene zonas donde no hay una única respuesta correcta. Conviene conocerlas para no convertir una convención en un dogma.

Un primer asunto es el índice de partida. Hay libros que empiezan Fibonacci en cero y otros en uno, y la diferencia desplaza todas las fórmulas. Ninguna es incorrecta; lo importante es declarar cuál se usa. Un segundo asunto es el nombre de las técnicas. La frontera entre memoización y programación dinámica es difusa, y algunos autores llaman programación dinámica solo a la versión que rellena la tabla de abajo arriba. Aquí se distinguen por la dirección del cálculo, sin darle más importancia a la etiqueta que a la idea.

Hay también discusiones didácticas legítimas. ¿Conviene enseñar primero la recursión o la iteración? ¿Cuánta teoría de funciones generadoras hace falta cuando existen programas que resuelven la mayoría de las recurrencias? Este programa defiende que hay que resolver a mano lo suficiente para entender de dónde sale la fórmula, y que después la herramienta sirve para comprobar, no para sustituir la comprensión. Es una postura, no una verdad indiscutible.

Cabe recordar los límites que no son de opinión. El teorema maestro cubre una familia concreta de recurrencias, no todas. Las fórmulas cerradas con números irracionales exigen precisión exacta o enteros para dar cifras fiables. Una cota asintótica no dice nada sobre tamaños pequeños. Y la memoización no ayuda si los subproblemas no se repiten ni si el número de estados distintos es inmenso. Por último, que una sucesión recursiva parezca converger en los primeros términos no es una demostración.

Una advertencia general. Los ejemplos de monedas o de pagos de este bloque son ejercicios ficticios de conteo y de algoritmos. No son consejos financieros ni recomendaciones de ninguna clase, y cualquier norma o tasa concreta depende de la jurisdicción, de la fecha y del texto vigente, de modo que debe consultarse en su fuente primaria cuando importe. Tampoco hay aquí método alguno para predecir resultados de sorteos genuinamente aleatorios: una recurrencia que describe una probabilidad no permite adivinar el siguiente resultado.

## Cómo estudiar el bloque

Sigue la secuencia del mapa y no te saltes clases aunque el título te suene. Las de la segunda fase dan por sabidas las de la primera. Una rutina de cinco pasos por clase funciona bien.

Primero, lee qué pregunta responde la clase y anota qué te suena y qué no. Segundo, lee la explicación con lápiz y calcula a mano los primeros términos de cada ejemplo. Tercero, antes de ver la solución, intenta escribir tú la regla y los casos base. Cuarto, comprueba con el código y fíjate en las diferencias. Quinto, haz la autoevaluación y vuelve a la explicación solo para lo que falló.

Reparte el esfuerzo con sentido. Las diez primeras clases merecen más tiempo de comprensión y las diez últimas, más tiempo de práctica con casos variados. Si una clase se resiste, no insistas más de una sesión larga: avanza y vuelve con la perspectiva que da la siguiente, porque muchas ideas se aclaran con el uso.

Dos hábitos son especialmente rentables aquí. El primero es dibujar el árbol de llamadas o la tabla de estados de un ejemplo pequeño antes de escribir código. El segundo es llevar un cuaderno de errores donde anotes cada fallo, su causa y la manera de detectarlo, empezando por los casos base y los índices. Ese cuaderno vale más que una hoja de fórmulas.

Usa también la técnica de explicarlo en voz alta como si se lo contaras a alguien que no sabe nada. Si no puedes, falta entender algo. Y reparte el estudio en sesiones cortas: la repetición espaciada con ejemplos variados afianza más que una maratón de fin de semana.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veinte clases en su secuencia, con los ejercicios hechos a mano. Has contestado la [autoevaluación](AUTOEVALUACION.md) del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento y explicar por qué cada paso es válido.

Como prueba final, intenta lo siguiente sin mirar. Escribe la recurrencia y los casos base de un problema de conteo nuevo y calcula sus primeros términos. Halla la fórmula cerrada de una recurrencia lineal de orden dos con la ecuación característica y compruébala. Dibuja el árbol de llamadas de una función recursiva y decide si merece memoización. Rellena la tabla de un problema de programación dinámica pequeño y recupera una solución concreta. Resuelve el coste de un algoritmo de divide y vencerás. Y explica con un invariante o una inducción por qué un proceso repetitivo es correcto. Si lo logras con calma y con comprobación, estás listo para pasar al siguiente bloque.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las veinte clases de B09 son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Graham, R. L., Knuth, D. E. y Patashnik, O., *Concrete Mathematics*, Addison-Wesley; tratamiento clásico de recurrencias, sumas y funciones generadoras (consulta en línea no verificada: edición y año exactos).
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. y Stein, C., *Introduction to Algorithms*, MIT Press; recurrencias de divide y vencerás, teorema maestro y programación dinámica (consulta en línea no verificada: edición y año exactos).
- Rosen, K. H., *Discrete Mathematics and Its Applications*, McGraw-Hill; relaciones de recurrencia e inducción (consulta en línea no verificada: edición y año exactos).
- Wilf, H. S., *generatingfunctionology*, texto sobre funciones generadoras (consulta en línea no verificada: edición, editorial y disponibilidad).

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B08 Grafos](../B08/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B10 Complejidad discreta →](../B10/README.md)**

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
