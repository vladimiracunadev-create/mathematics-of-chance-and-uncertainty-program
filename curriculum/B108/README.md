<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 108 — Cálculo científico y reproducibilidad numérica

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1963 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1963-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B107 Loterías de África y Oriente Medio](../B107/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · último bloque ⛔**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 108 — Cálculo científico y reproducibilidad numérica](../../assets/diagramas/bloques/B108.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta que parece tonta y no lo es: ¿cuánto puedes fiarte de un número que sale de un ordenador? Cuando escribes una suma en Python y obtienes una cifra, sientes que la máquina «sabe» la respuesta. En realidad hace una aproximación muy buena, pero aproximación al fin y al cabo. Casi siempre esa diferencia no se nota. A veces lo cambia todo.

El ejemplo clásico cabe en una línea. Sumas 0,1 y 0,2 y el programa no responde 0,3, sino 0,30000000000000004. Eso no es un fallo del lenguaje ni de tu máquina. Es una consecuencia de cómo se guardan los números con coma. Entender por qué ocurre, cuánto pesa y cómo defenderse es el corazón del bloque.

El bloque tiene dos mitades que se apoyan una en otra. La primera es el **cálculo científico**: cómo representa un ordenador los números, qué errores comete, cómo se aproximan funciones, cómo se buscan raíces, cómo se calculan áreas y cómo se resuelven ecuaciones que cambian con el tiempo. La segunda es la **reproducibilidad**: cómo dejar un experimento numérico tan bien anotado que otra persona, en otra máquina y otro día, obtenga lo mismo o sepa explicar por qué no.

Las dos mitades hablan de confianza. En la primera, confianza en la cifra: ¿cuántas cifras son de fiar? En la segunda, confianza en el proceso: ¿puedo repetir esto y, sobre todo, puede repetirlo otra persona? Un resultado que nadie puede repetir se parece mucho a una anécdota.

Este bloque importa especialmente en un programa sobre azar e incertidumbre. Las simulaciones de Monte Carlo suman millones de términos. Los modelos probabilísticos multiplican cientos de probabilidades diminutas. Los algoritmos de aprendizaje automático y los simuladores cuánticos viven de álgebra lineal con decimales finitos. Si el cálculo numérico es frágil, todo lo que se apoya en él lo es. La justificación del bloque lo dice sin rodeos: faltaba cálculo científico reproducible, porque las simulaciones, la IA y la cuántica dependen de precisión numérica y experimentación.

Una advertencia de honestidad sobre el estado del trabajo. El temario de las 22 clases está revisado, pero **ninguna de ellas está desarrollada todavía**. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio: explica qué se estudia, por qué y cómo se conecta, pero no sustituye a las clases ni ha pasado una revisión humana independiente. Los números de los ejemplos se calcularon ejecutando código, y aun así conviene que los repitas tú.

Una última precisión. Nada de lo que se cuenta aquí es asesoría de inversión, de apuestas ni de cualquier otra decisión personal. Es técnica de cálculo aplicada a datos ficticios o sintéticos, y las cifras reales de cualquier dominio deben verificarse con fuente primaria.

## Por qué está en ese lugar de la ruta

El bloque tiene cuatro prerrequisitos: [B01](../B01/README.md) (Aritmética), [B03](../B03/README.md) (Funciones y cálculo), [B04](../B04/README.md) (Álgebra lineal) y [B05](../B05/README.md) (Lógica y demostración). Cada uno aporta una pieza concreta.

De B01 viene todo lo que tiene que ver con magnitudes y errores. Allí se aprende qué es el redondeo, qué es una cifra significativa y por qué la aritmética exacta y la de coma flotante no son lo mismo. B108 retoma justo ese final y lo lleva muy lejos: lo que en B01 es una advertencia, aquí es un tema de estudio con método propio.

De B03 vienen las funciones, las derivadas y las integrales. Para buscar raíces con el método de Newton necesitas saber qué es una derivada. Para integrar numéricamente necesitas saber qué es una integral. Para resolver una ecuación diferencial necesitas saber qué significa «cambiar con el tiempo». B108 no enseña esos conceptos; enseña a calcularlos con un ordenador sin que el error se coma el resultado.

De B04 viene el álgebra lineal: vectores, matrices y sistemas de ecuaciones. Los métodos iterativos y la noción de condicionamiento hablan de matrices desde el primer momento. Sin ese vocabulario, la clase sobre sistemas de ecuaciones sería un muro.

De B05 viene la forma de pensar de las demostraciones y las propiedades. Cuando se prueba un programa numérico no basta con comparar con una respuesta conocida; se comprueban propiedades que deben cumplirse siempre, como «la suma no depende del orden salvo por una diferencia diminuta». Ese estilo de razonamiento es el de B05.

Hay una razón más de método. Muchos bloques posteriores usan simulaciones, optimización o modelos con probabilidades muy pequeñas. Quien llega a ellos sabiendo de dónde sale el error numérico, y cómo registrar un experimento para que otra persona lo repita, trabaja con otra tranquilidad. Es un bloque de herramientas: no se estudia por sí mismo, se estudia para que lo demás aguante.

## Antes de empezar

Necesitas saber operar con fracciones, decimales y potencias, tal como se explica en B01. Necesitas haber visto una derivada y una integral, aunque sea de forma elemental. Necesitas saber qué es una matriz y qué significa resolver un sistema de dos ecuaciones. Y necesitas cierta costumbre de razonar con «si pasa esto, entonces pasa aquello».

También ayuda saber leer un poco de Python. No hace falta ser programador. Los fragmentos de código son cortos y se usan como cuaderno de comprobación: escribes algo, lo ejecutas y lo comparas con lo que esperabas. Se usan casi siempre solo la biblioteca estándar: el módulo de fracciones, el de decimales, el de matemáticas y el de números aleatorios. Cuando el bloque hable de vectorización o de paquetes científicos, lo hará como tema de estudio y te dirá qué herramientas hacen falta.

Un hábito que conviene adoptar desde la primera clase: antes de ejecutar, escribe qué esperas ver. Hazlo con una cifra aproximada. Si el resultado difiere de lo que esperabas, no lo ignores: ahí hay algo que aprender. Muchos descubrimientos de este bloque nacen de una sorpresa pequeña, como que dos expresiones iguales en papel den cifras distintas en pantalla.

Una nota sobre notación. En el texto escribimos la coma decimal a la española, y en el código el punto, que es lo que entiende el lenguaje. Los números muy grandes o muy pequeños se escriben a veces en notación científica: 1e16 significa 1 seguido de dieciséis ceros, y 1e-8 significa 0,00000001. Cada símbolo nuevo se explica la primera vez que aparece, y el glosario del final trae los términos con su equivalente en inglés, necesario para leer documentación.

Por último, un consejo de ánimo. Este bloque tiene fama de árido porque habla de errores. Es al revés: aprender a medir un error es aprender a decir cuánto sabes. Una persona que sabe que su resultado tiene ocho cifras fiables vale más que una que presenta quince cifras sin saber si alguna sirve.

## Mapa del bloque

Las 22 clases forman una secuencia especializada que va de lo pequeño a lo grande. Primero se estudian los números y sus errores (C01 a C09). Después se estudian los métodos que calculan cosas con ellos (C10 a C14). Por último se estudia cómo comprobar, medir, repetir y documentar (C15 a C22).

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas significan «ayuda a entender a».

```mermaid
flowchart TD
  C01[Representación binaria] --> C02[IEEE 754 y redondeo]
  C02 --> C04[Error absoluto y relativo]
  C03[Aritmética exacta] --> C15[Comparación con SymPy]
  C04 --> C05[Cancelación]
  C05 --> C06[Condicionamiento]
  C05 --> C07[Suma compensada]
  C07 --> C08[Probabilidades pequeñas]
  C08 --> C09[Log-sum-exp]
  C06 --> C11[Raíces]
  C06 --> C14[Álgebra lineal iterativa]
  C10[Interpolación] --> C12[Cuadratura]
  C12 --> C13[Ecuaciones diferenciales]
  C13 --> C14
  C15 --> C18[Pruebas de tolerancias]
  C16[Vectorización] --> C17[Benchmarks]
  C18 --> C19[Semillas y versiones]
  C19 --> C20[Cuadernos autónomos]
  C20 --> C21[Python R Julia C++]
  C21 --> C22[Registros y verificación]
```

La primera figura explica de dónde viene el error. Un cálculo científico es una cadena: datos, modelo, método, máquina y resultado. En cada eslabón entra un tipo de error distinto, y cada uno se combate con herramientas distintas. Los datos traen su propio error de medida y no lo crea el código. El modelo simplifica el mundo y eso queda fuera del bloque. El método aproxima lo que no se puede resolver exacto y comete un error de truncamiento. La máquina guarda cifras limitadas y comete un error de redondeo. Al final, todo se acumula, y la tarea es medir ese conjunto y anotarlo.

![Cadena de cinco etapas de un cálculo con el error que entra en cada una](../../assets/diagrams/B108/01-fuentes-de-error.svg)

Mira la parte baja de la figura. Reparte las herramientas del bloque por etapas: bisección, Newton y cuadratura frente al truncamiento; suma compensada y log-sum-exp frente al redondeo; tolerancias, semillas y registros para verificar. Cuando una clase te parezca aislada, vuelve a esa imagen y pregúntate en qué eslabón actúa.

La segunda figura explica la idea más sorprendente del bloque: los números que una máquina puede guardar no están repartidos por igual. Entre uno y dos hay tantos como entre dos y cuatro, o entre cuatro y ocho. Por eso el hueco entre dos vecinos se duplica cada vez que el número se duplica.

![Tres tramos de la recta con los mismos puntos y huecos que se duplican](../../assets/diagrams/B108/02-numeros-flotantes-y-huecos.svg)

La parte baja muestra la consecuencia. Cerca de diez mil billones (1e16), el hueco entre vecinos es de dos unidades. Si le sumas uno, el resultado cae justo a mitad de camino y el redondeo lo devuelve al número de partida. El uno desaparece sin avisar. Esa imagen explica por qué importa el orden de una suma y por qué existen la suma compensada y el log-sum-exp.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B108-C01 — Representación binaria de números](B108-C01.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C02 — IEEE 754 y error de redondeo](B108-C02.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C03 — Aritmética racional y decimal exacta](B108-C03.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C04 — Error absoluto y relativo](B108-C04.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C05 — Estabilidad numérica y cancelación](B108-C05.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C06 — Condicionamiento de problemas](B108-C06.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C07 — Suma compensada](B108-C07.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C08 — Evaluación estable de probabilidades pequeñas](B108-C08.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C09 — Log-sum-exp y underflow](B108-C09.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C10 — Interpolación y aproximación](B108-C10.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C11 — Búsqueda de raíces por bisección y Newton](B108-C11.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C12 — Integración y cuadratura numérica](B108-C12.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C13 — Solución numérica de ecuaciones diferenciales](B108-C13.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C14 — Métodos iterativos de álgebra lineal](B108-C14.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C15 — Comparación de precisión con SymPy](B108-C15.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C16 — Vectorización y memoria](B108-C16.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C17 — Benchmarks de tiempo y recursos](B108-C17.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C18 — Pruebas de tolerancias y propiedades](B108-C18.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C19 — Reproducibilidad de semillas y versiones](B108-C19.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C20 — Cuadernos científicos autónomos](B108-C20.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C21 — Comparación Python R Julia y C++](B108-C21.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
| [B108-C22 — Registros de experimentos y verificación independiente](B108-C22.md) | 📝 ficha (por desarrollar) | B01, B03, B04, B05 |
<!-- clases:fin -->

## Clase por clase

Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases conecta. Todas las clases del bloque son fichas por desarrollar. Lo que sigue describe lo que se estudia, no una lección ya escrita.

### B108-C01 — Representación binaria de números

La pregunta es cómo guarda un ordenador un número. La respuesta es en base dos, con solo ceros y unos. Cada posición vale el doble que la anterior, igual que en base diez cada posición vale diez veces más. Los enteros se guardan sin problema mientras quepan en el espacio reservado. Las fracciones traen una sorpresa: un decimal tan amable como 0,1 no tiene escritura finita en binario, igual que un tercio no la tiene en decimal. El ordenador guarda el vecino más cercano que sí cabe.

Un ejemplo breve: 0,5 se escribe 0,1 en binario y es exacto, mientras que 0,1 se repite sin fin y se guarda cortado. Lo que más cuesta es aceptar que «decimal sencillo» no significa «binario sencillo». Esta clase abre el bloque y alimenta a Estándar IEEE 754, que describe cómo se organiza el espacio.

### B108-C02 — IEEE 754 y error de redondeo

La pregunta es cómo se reparten los bits para guardar un número con coma. El estándar IEEE 754 divide el espacio en tres partes: un signo, un exponente que dice la escala y una mantisa que guarda las cifras. En doble precisión se usan 64 bits y se obtienen unas quince o dieciséis cifras decimales fiables. La consecuencia es que hay un número finito de valores guardables, con huecos entre ellos, y que cada operación redondea al vecino más cercano.

Un ejemplo breve: el número más pequeño que sumado a uno cambia el resultado ronda 2,2 por diez a la menos dieciséis, y se llama épsilon de máquina. Cuesta entender que el hueco depende del tamaño, como muestra la segunda figura. La clase conecta con Error absoluto y relativo, que da el vocabulario para medir esos huecos, y con casos especiales como infinito o «no es un número».

### B108-C03 — Aritmética racional y decimal exacta

La pregunta es si se puede calcular sin redondear nada. Sí, a cambio de más memoria y más tiempo. La aritmética racional guarda cada número como una fracción de dos enteros, y el módulo de fracciones de Python la ofrece. La aritmética decimal exacta guarda las cifras en base diez con la precisión que elijas, útil para cantidades con céntimos.

Un ejemplo breve: con fracciones, un décimo más dos décimos da exactamente tres décimos, cosa que la coma flotante no logra. Lo que cuesta es decidir cuándo compensa pagar la exactitud, porque las fracciones crecen y ralentizan los cálculos largos. Esta clase da la vara de medir contra la que se comparan las demás y conecta con Comparación de precisión con SymPy.

### B108-C04 — Error absoluto y relativo

La pregunta es cómo se mide cuánto se equivoca un cálculo. El error absoluto es la distancia entre el valor calculado y el verdadero. El error relativo divide esa distancia entre el tamaño del valor verdadero, y dice qué fracción del total se perdió. Equivocarse por un metro al medir un campo de fútbol es poco. Equivocarse por un metro al medir una mesa es muchísimo.

Un ejemplo breve: aproximar 1000 por 1001 da error absoluto 1 y relativo 0,001; aproximar 2 por 3 da absoluto 1 y relativo 0,5. Lo que suele costar es elegir cuál usar y qué hacer cuando el valor verdadero es cero, donde el relativo no existe. Conecta con todas las clases siguientes, porque es el idioma en el que se dicen los resultados.

### B108-C05 — Estabilidad numérica y cancelación

La pregunta es por qué dos fórmulas iguales en papel dan resultados distintos en pantalla. La cancelación ocurre cuando se restan dos números casi iguales: las cifras buenas coinciden y se anulan, y quedan las cifras dudosas. Un algoritmo es estable si no amplifica los errores pequeños y es inestable si los agranda.

Un ejemplo breve: la expresión uno menos coseno de x, dividida entre x al cuadrado, vale casi un medio para x pequeño. Con x igual a diez a la menos ocho, la forma directa da exactamente cero y la forma reescrita con un seno da 0,5. Lo que cuesta es detectar la resta peligrosa. Esta clase prepara a Condicionamiento de problemas y a Suma compensada.

### B108-C06 — Condicionamiento de problemas

La pregunta es qué problemas son delicados por naturaleza, con independencia del algoritmo. Un problema está mal condicionado si un cambio minúsculo en los datos produce un cambio enorme en la respuesta. Se mide con un número de condición: cuanto mayor, más se amplifica la duda de los datos.

Un ejemplo breve: el sistema formado por x más y igual a 2 y x más 1,0001 y igual a 2,0001 tiene solución x e y iguales a 1. Si el segundo miembro pasa de 2,0001 a 2,0002, la solución salta a x igual a 0 e y igual a 2. Lo que cuesta es separar «mal problema» de «mal algoritmo», porque se confunden. Conecta con Estabilidad numérica y con Métodos iterativos de álgebra lineal.

### B108-C07 — Suma compensada

La pregunta es cómo sumar muchos números sin que los errores pequeños se acumulen. La suma ingenua pierde un poco en cada paso. El algoritmo de Kahan guarda en una variable auxiliar lo que se perdió y lo reincorpora en el paso siguiente.

Un ejemplo breve: sumar un millón de veces 0,1 con suma ingenua da 100000,00000133, con un error cercano a 1,3 por diez a la menos seis. La suma compensada da 100000,0 exacto y la función de suma exacta de Python coincide. Lo que cuesta es entender por qué la variable auxiliar no desaparece por obra del compilador o del orden de operaciones. Conecta con las simulaciones de Monte Carlo y con Probabilidades pequeñas.

### B108-C08 — Evaluación estable de probabilidades pequeñas

La pregunta es cómo calcular una probabilidad cuando es tan pequeña que un decimal normal la confunde con cero o con uno. Un truco central es usar funciones especiales que se portan bien cerca de cero, como el logaritmo de uno más x y la exponencial menos uno, en vez de sumar uno y restar uno a mano.

Un ejemplo breve: la probabilidad de que ocurra al menos un suceso en mil intentos independientes, cada uno con probabilidad de una en diez mil millones, es uno menos la probabilidad complementaria elevada a mil. Calculado directo da 1,0000000328 por diez a la menos siete, con errores en la octava cifra, y calculado con las funciones estables da 9,9999995 por diez a la menos ocho. Cuesta aceptar que el camino «obvio» pierda cifras. Conecta con C05 y con C09.

### B108-C09 — Log-sum-exp y underflow

La pregunta es cómo sumar probabilidades que son tan pequeñas que el ordenador las redondea a cero. Ese fenómeno se llama desbordamiento por abajo, o underflow. La solución es trabajar con logaritmos y, al sumar, sacar el máximo como factor común para que nada se anule. Es el truco log-sum-exp.

Un ejemplo breve: con logaritmos menos 1000, menos 1001 y menos 1002, la exponencial de cada uno vale cero para el ordenador y el cálculo ingenuo falla. Restando el máximo antes de exponenciar se obtiene el logaritmo de la suma, cerca de menos 999,59. Lo que cuesta es pensar en logaritmos en vez de en probabilidades. Conecta con modelos probabilísticos y con aprendizaje automático.

### B108-C10 — Interpolación y aproximación

La pregunta es cómo reconstruir una función entera a partir de unos pocos puntos conocidos. Interpolar es trazar una curva que pasa por esos puntos. Aproximar es elegir una curva sencilla que se parezca a la función aunque no pase exacta por ningún punto.

Un ejemplo breve: unir once puntos igualmente espaciados con un único polinomio puede ser un desastre cerca de los extremos. Con la función de una entre uno más veinticinco x al cuadrado, el polinomio de grado diez se aparta de la función 1,88 unidades en x igual a 0,95. Lo que cuesta es abandonar la idea de que más puntos significa mejor ajuste. Conecta con Cuadratura y con Ecuaciones diferenciales.

### B108-C11 — Búsqueda de raíces por bisección y Newton

La pregunta es cómo resolver una ecuación que no se deja despejar. La bisección parte un intervalo por la mitad una y otra vez, quedándose con el trozo donde la función cambia de signo. Es lenta pero segura. El método de Newton usa la derivada para saltar mucho más rápido, pero puede perderse si se empieza mal.

Un ejemplo breve: para la raíz cuadrada de 2, Newton arranca en 1 y tras cuatro pasos tiene 1,4142135623746899, con error de 1,6 por diez a la menos doce. La bisección necesita veinte pasos para bajar de una millonésima. Lo que cuesta es elegir el punto inicial. Conecta con Condicionamiento, porque una raíz múltiple es un problema mal condicionado.

### B108-C12 — Integración y cuadratura numérica

La pregunta es cómo calcular un área cuando no existe una fórmula para la integral. La cuadratura aproxima el área con piezas sencillas: trapecios o parábolas. Más piezas dan más precisión, hasta que el redondeo y el coste lo impiden.

Un ejemplo breve: el área bajo el seno de cero a pi vale exactamente 2. Con cuatro trapecios se obtiene 1,8961 y con dieciséis, 1,99357. El método de Simpson con solo cuatro intervalos ya da 2,00456. Lo que cuesta es estimar el error sin conocer la respuesta. Conecta con Interpolación, de donde nace la idea, y con Ecuaciones diferenciales.

### B108-C13 — Solución numérica de ecuaciones diferenciales

La pregunta es cómo seguir en el tiempo algo que cambia según una regla. Una ecuación diferencial dice cuánto cambia una cantidad en cada instante. El método de Euler avanza a pasos pequeños: nuevo valor igual a valor actual más paso por cambio.

Un ejemplo breve: para la ecuación en la que una cantidad decrece a una velocidad proporcional a sí misma, con valor inicial 1, el valor exacto en el instante 1 es 0,36788. Con diez pasos Euler da 0,34868, con cien da 0,36603 y con mil da 0,36770. Lo que cuesta es notar que reducir el paso mejora la cifra solo hasta cierto punto. Conecta con Métodos iterativos y con Estabilidad.

### B108-C14 — Métodos iterativos de álgebra lineal

La pregunta es cómo resolver sistemas de ecuaciones enormes sin invertir matrices. Un método iterativo parte de una conjetura y la va corrigiendo, usando las ecuaciones una a una. El método de Jacobi calcula cada incógnita con los valores del paso anterior.

Un ejemplo breve: para cuatro x más y igual a 9 y x más tres y igual a 10, la solución exacta es x igual a 1,5454 e y igual a 2,8182. Empezando en cero, Jacobi llega en ocho pasos a x igual a 1,5454 e y igual a 2,8180, con tres decimales correctos. Lo que cuesta es saber cuándo converge. Conecta con Condicionamiento y con Vectorización.

### B108-C15 — Comparación de precisión con SymPy

La pregunta es cómo saber cuánto se equivocó mi cálculo si no conozco la respuesta. SymPy es una biblioteca de cálculo simbólico: opera con expresiones exactas. Comparar tu resultado numérico con el de SymPy da una vara de medir.

Un ejemplo breve: pedirle a SymPy la raíz cuadrada de 2 con cincuenta cifras permite ver cuántas de las dieciséis cifras de la versión de la máquina son correctas. Lo que cuesta es no creer que SymPy valga como juez en todo, porque también tiene límites y puede ser lenta. Conecta con Aritmética exacta y con Pruebas de tolerancias.

### B108-C16 — Vectorización y memoria

La pregunta es por qué un bucle escrito a mano es mucho más lento que una operación sobre toda una lista. Vectorizar es pedirle a una biblioteca que opere sobre bloques de datos contiguos en memoria, con código ya optimizado.

Un ejemplo breve: sumar un millón de números con un bucle de Python interpretado y con una función que opera en bloque puede diferir por un orden de magnitud en tiempo; la cifra exacta depende de la máquina y debe medirse en la tuya. Lo que cuesta es entender que la memoria es un recurso, no solo el tiempo. Conecta con Benchmarks y con Comparación entre lenguajes.

### B108-C17 — Benchmarks de tiempo y recursos

La pregunta es cómo medir bien cuánto tarda y cuánta memoria gasta un programa. Un benchmark es una medición repetida, controlada y anotada. Una sola medición engaña, porque el sistema tiene otras tareas.

Un ejemplo breve: repetir la misma operación varias veces y quedarse con el mínimo y la mediana suele dar una idea más honesta que un único número. Lo que cuesta es resistirse a conclusiones rápidas, como declarar «más rápido» una diferencia que cabe dentro del ruido. Conecta con Vectorización y con Registros de experimentos.

### B108-C18 — Pruebas de tolerancias y propiedades

La pregunta es cómo comprobar que un programa numérico es correcto si casi nunca da el resultado exacto. Se comparan resultados con una tolerancia: se acepta una diferencia pequeña, absoluta o relativa. Y se prueban propiedades, no solo casos: por ejemplo, que la suma no cambie, salvo una diferencia mínima, si se reordenan los términos.

Un ejemplo breve: probar con igualdad exacta que 0,1 más 0,2 es 0,3 falla; probar que la diferencia es menor que diez a la menos nueve pasa. Lo que cuesta es elegir una tolerancia razonable, ni tan estricta que falle siempre ni tan laxa que no vea nada. Conecta con Error absoluto y relativo y con la lógica de B05.

### B108-C19 — Reproducibilidad de semillas y versiones

La pregunta es cómo conseguir que una simulación con azar dé lo mismo cuando se repite. Un generador pseudoaleatorio produce una secuencia que parece azar pero depende de un valor inicial, la semilla. Con la misma semilla y la misma versión del programa sale la misma secuencia.

Un ejemplo breve: crear dos generadores con la semilla 42 y pedirles dos números da en ambos 0,6394267984578837 y 0,025010755222666936. Lo que cuesta es recordar que la versión también cuenta: cambiar de biblioteca puede cambiar la secuencia. Conecta con Cuadernos autónomos y con Registros de experimentos.

### B108-C20 — Cuadernos científicos autónomos

La pregunta es cómo entregar un análisis que otra persona pueda ejecutar sin pedirte nada más. Un cuaderno autónomo reúne texto, código, datos y entorno en un solo lugar. Se ejecuta de principio a fin y da lo mismo.

Un ejemplo breve: un cuaderno que declara la semilla, las versiones de las bibliotecas y el origen de los datos, y que se vuelve a ejecutar desde cero antes de entregarlo. Lo que cuesta es la disciplina de no depender del estado oculto de una sesión previa. Conecta con Semillas y versiones y con Registros de experimentos.

### B108-C21 — Comparación Python R Julia y C++

La pregunta es qué lenguaje conviene para qué tarea numérica. Python es cómodo y tiene un ecosistema enorme. R brilla en estadística. Julia fue diseñada para cálculo científico rápido. C++ da control fino y máxima velocidad, a cambio de más esfuerzo. La respuesta correcta suele depender del equipo y del problema.

Un ejemplo breve: la misma suma de un millón de términos puede escribirse en los cuatro lenguajes y dar resultados que difieren en las últimas cifras por el orden de las operaciones. Lo que cuesta es evitar la guerra de preferencias y comparar con medidas. Conecta con Benchmarks y con Verificación independiente.

### B108-C22 — Registros de experimentos y verificación independiente

La pregunta es qué hay que apuntar para que un experimento numérico se pueda auditar. Un registro anota qué se ejecutó, con qué datos, con qué semilla, con qué versiones, en qué máquina y qué salió. La verificación independiente consiste en que otra persona, sin tu código, rehaga el cálculo por otro camino.

Un ejemplo breve: una ficha de una página con parámetros y resultados, más un segundo cálculo hecho por otra persona con otro método que coincide dentro de la tolerancia pactada. Lo que cuesta es aceptar que quien verifica puede decir que algo está mal. Conecta con todo el bloque y cierra la secuencia.

## Conceptos clave paso a paso

Esta sección recorre las ideas centrales en el orden en que conviene aprenderlas. Cada una sigue el mismo camino: intuición, definición, ejemplo, error típico y conexión.

### Un número en el ordenador es un vecino cercano, no el número

Piensa en una regla con marcas cada milímetro. Si mides algo que mide 3,4 milímetros, tienes que anotar 3 o 4. La regla no tiene marca para el valor real. El ordenador es igual: tiene una regla con un número enorme pero finito de marcas, y cada número real se sustituye por la marca más cercana.

Con la coma flotante la regla tiene una particularidad: las marcas no están a la misma distancia. Cerca de cero están muy juntas y lejos de cero están muy separadas, como muestra la segunda figura del bloque. El estándar IEEE 754 reparte las marcas de modo que, en cada tramo entre dos potencias de dos, haya la misma cantidad. Entre uno y dos hay tantas como entre mil veinticuatro y dos mil cuarenta y ocho.

La definición formal dice que un número en doble precisión se escribe como un signo, una mantisa y un exponente: es una cifra entre uno y dos multiplicada por una potencia de dos. La mantisa tiene cincuenta y tres cifras binarias, lo que da unas quince o dieciséis cifras decimales significativas. Un número con más cifras que esas se redondea.

Un ejemplo cotidiano: el décimo, 0,1, en binario es 0,0001100110011… con el grupo 0011 repitiéndose sin fin. Se corta y se guarda el vecino más cercano, que vale 0,1000000000000000055511151231257827… Esa diferencia es minúscula, de unos 5,6 por diez a la menos dieciocho, y por eso nadie la nota hasta que se acumula.

El error típico es creer que es culpa del lenguaje. No lo es: ocurre igual en Python, en R, en Julia, en C++ y en una calculadora científica, porque todos siguen el mismo estándar. Lo que cambia entre lenguajes es la forma de mostrar el número. Esto conecta con las clases C01 y C02.

### Medir el error: absoluto, relativo y cifras fiables

Una vez que aceptas que todo número guardado es aproximado, necesitas una forma de decir cuánto. El **error absoluto** es la diferencia, sin signo, entre el valor calculado y el valor verdadero. Se mide en las mismas unidades que la cantidad. El **error relativo** es ese error dividido entre el valor verdadero. No tiene unidades y suele darse como fracción o porcentaje.

La intuición está en la proporción. Un error de un gramo es enorme si pesas una pluma y despreciable si pesas un camión. El error relativo recoge esa diferencia. Por eso casi todas las comparaciones numéricas serias se hacen con error relativo, salvo cuando el valor verdadero es cero, que obliga a usar el absoluto.

De ahí sale la idea de **cifras fiables**: si el error relativo es aproximadamente diez a la menos seis, tienes unas seis cifras fiables. En doble precisión, una operación suelta lleva un error relativo máximo de la mitad del épsilon de máquina, es decir, de un poco más de un diez a la menos dieciséis. Una operación suelta casi nunca es el problema. El problema aparece cuando se encadenan millones, o cuando una resta destruye cifras de golpe.

El error típico aquí es comparar números con una igualdad exacta. Preguntar si el resultado es igual a 0,3 es mala idea. Lo correcto es preguntar si el resultado está dentro de una tolerancia de 0,3. Y ahí aparece una decisión de diseño: la tolerancia absoluta y la relativa no son intercambiables, y lo prudente es usar las dos a la vez. Esto conecta con C04 y con C18.

### Cancelación: perder cifras al restar

La cancelación es el accidente más común del cálculo científico. Ocurre cuando restas dos números muy parecidos. Imagina que dos personas miden la altura de un edificio con una regla poco precisa y obtienen 152,3412 y 152,3409 metros. La diferencia, 0,0003, está hecha solo de las últimas cifras, que son las menos fiables. Aunque cada medida fuera buena, la resta es mala.

En el ordenador pasa lo mismo. Los dos números comparten sus cifras iniciales, que se anulan al restar. Quedan las cifras finales, que son justo las dudosas. El resultado conserva pocas cifras fiables, o ninguna, aunque cada número de partida tuviera dieciséis.

El remedio casi nunca es una máquina mejor. Es una fórmula mejor. Si una expresión resta dos cantidades casi iguales, se busca una expresión equivalente que no las reste. Para uno menos coseno de x con x pequeño, la identidad que lo reescribe como dos veces el seno de x medios al cuadrado evita la resta. Para las raíces de una ecuación de segundo grado cuando uno de los términos es mucho mayor que los otros, se calcula primero la raíz grande y después la pequeña dividiendo el término independiente entre ella.

Un error frecuente es creer que la cancelación es un fallo del programa. No lo es: la resta en sí es exacta cuando los números están próximos. Lo que ocurre es que el error que ya traían los datos pasa a ser dominante. Este concepto une C05 con C06 y con C08.

### Estabilidad y condicionamiento: dos preguntas distintas

Estas dos ideas se confunden mucho, y separarlas es de las mejores cosas que se aprenden en el bloque. El **condicionamiento** es una propiedad del problema: dice cuánto cambia la respuesta cuando cambian los datos un poquito. La **estabilidad** es una propiedad del algoritmo: dice si el método añade más error del inevitable.

Una analogía con un límite. Imagina que te piden situar un punto donde se cortan dos rectas casi paralelas. Un temblor mínimo en una de las rectas mueve el corte muchísimo. Eso es un problema mal condicionado, y ningún método lo arregla porque el desorden viene de la propia pregunta. En cambio, si el corte está bien definido y tú lo calculas con un método que amplifica los pequeños errores, el culpable es el algoritmo, y otro método lo mejora.

La definición práctica del condicionamiento es el **número de condición**: cuánto se amplifica, como máximo, el error relativo de los datos en el resultado. Si vale cien, esperas perder dos cifras. Si vale diez a la diez, esperas perder diez de tus dieciséis cifras.

Un ejemplo guiado más abajo muestra un sistema de ecuaciones donde un cambio de una diezmilésima en un dato cambia la solución de 1 y 1 a 0 y 2. El error típico es culpar al método de resolución cuando el problema ya era frágil. Esto conecta con C06, C11 y C14.

### Sumar bien: orden, compensación y logaritmos

Sumar parece lo más inocente que existe y, sin embargo, es donde mejor se ve el redondeo. Cada vez que sumas un número pequeño a una suma parcial ya grande, el resultado se redondea al hueco más cercano, y parte del número pequeño se pierde. Con un millón de términos, esas pérdidas se acumulan.

Hay tres defensas, cada una más sofisticada que la anterior. La primera es el orden: sumar primero los números pequeños evita que se pierdan contra uno grande. La segunda es la **suma compensada**, o de Kahan: se guarda en una variable auxiliar lo que se perdió en cada paso y se vuelve a añadir en el siguiente. La tercera es usar una suma exacta por construcción, como la función de suma de la biblioteca de matemáticas de Python, que lleva sumas parciales sin pérdida.

Cuando los números son probabilidades diminutas, aparece otro riesgo: que el resultado se redondee a cero. Un número como diez a la menos mil cuatrocientos no cabe en doble precisión y se vuelve cero. La defensa es trabajar con logaritmos. Multiplicar probabilidades se convierte en sumar logaritmos, y sumar probabilidades se hace con el truco log-sum-exp: se saca el máximo como factor común, de modo que el mayor sumando valga uno y los demás sean razonables.

El error típico es convertir a probabilidad demasiado pronto. Se calcula todo en escala logarítmica y solo al final, si hace falta, se vuelve a la escala normal. Estas ideas unen C07, C08 y C09.

### Aproximar: interpolar, buscar raíces, integrar

La segunda mitad técnica del bloque cambia de pregunta. Ya no se trata de cuidar los números, sino de calcular cosas que no tienen fórmula cerrada. Hay cuatro familias.

La **interpolación** reconstruye una función a partir de puntos. Suena a «cuantos más puntos mejor», pero no es así: con puntos igualmente espaciados y un polinomio de grado alto, el ajuste oscila cerca de los extremos. Es un ejemplo de que más trabajo no siempre da más precisión.

La **búsqueda de raíces** resuelve ecuaciones del tipo «función igual a cero». La bisección es lenta y segura: si una función es positiva en un extremo y negativa en el otro, y no tiene saltos, corta por algún punto de en medio, y partir por la mitad acorrala ese punto. Newton usa la pendiente para acelerar: en cada paso sustituye la curva por su recta tangente y busca dónde esa recta corta el eje. Converge muy deprisa si el punto de partida es bueno y puede fallar si es malo.

La **cuadratura** calcula integrales sumando piezas. Los trapecios sustituyen la curva por segmentos y Simpson por parábolas. La idea de fondo es compartida: más piezas, menos error de truncamiento, hasta el punto en que el error de redondeo empieza a pesar.

Las **ecuaciones diferenciales** se resuelven avanzando en el tiempo a pasos pequeños. El método de Euler calcula el cambio en el punto actual y lo extiende un paso. Es sencillo y ayuda a ver la idea, aunque otros métodos más finos consiguen la misma precisión con menos pasos.

El hilo común es que todas esas técnicas tienen un parámetro de afinado, que es el paso, el número de puntos o el número de iteraciones. Y todas tienen dos errores en tensión: el de truncamiento baja al afinar y el de redondeo puede subir. El error típico es afinar sin medir y quedarse en la cifra que parece mejor. Esto cubre de C10 a C14.

### Álgebra lineal con iteraciones

Resolver un sistema de ecuaciones lineales con millones de incógnitas por eliminación directa puede ser demasiado costoso. Los **métodos iterativos** empiezan con una conjetura y la corrigen una y otra vez. Cada vuelta usa las ecuaciones para mejorar la estimación anterior.

El método de Jacobi es el más sencillo. Para cada incógnita despeja su valor usando las demás del paso anterior. El de Gauss-Seidel es parecido pero aprovecha cada valor nuevo en cuanto se calcula. Ambos convergen en ciertas condiciones, por ejemplo cuando la diagonal de la matriz domina a los demás elementos de su fila.

La pregunta práctica es cuándo parar. Se para cuando el cambio entre dos iteraciones, o el residuo, que es cuánto falla la ecuación con la estimación actual, es menor que una tolerancia. El error típico es parar cuando el cambio es pequeño sin mirar el condicionamiento: en un sistema mal condicionado, un residuo pequeño no garantiza una solución cercana. Esto cubre C14 y se apoya en C06.

### Comprobar: contra lo exacto, contra propiedades y contra otra persona

Un cálculo numérico sin comprobación es una opinión. Hay tres niveles de comprobación, y conviene usarlos juntos.

El primero es comparar con una referencia exacta, o de mucha más precisión, en casos pequeños. Para eso sirven la aritmética racional y las bibliotecas de cálculo simbólico: te dicen cuántas cifras de tu resultado son buenas. El segundo es comprobar propiedades que deben cumplirse siempre. Por ejemplo, que unas probabilidades sumen uno dentro de una tolerancia, que una matriz simétrica siga siéndolo, o que el resultado no cambie al reordenar los términos más allá de una diferencia mínima. El tercero es la verificación independiente: otra persona, con otro código o con otro método, rehace el cálculo.

La razón de usar los tres es que fallan por motivos distintos. La referencia exacta solo existe en casos simples. Las propiedades no prueban que el resultado sea el correcto, solo que es coherente. La verificación independiente es cara pero es la que detecta errores de interpretación.

El error típico es fijar una tolerancia a ojo. Una tolerancia razonable sale del análisis del error esperado: se calcula cuánto se espera perder y se deja un margen. Esto cubre C15 y C18.

### Reproducibilidad: que el resultado se pueda repetir

Reproducir un experimento numérico significa obtener el mismo resultado con los mismos datos y el mismo código. Replicarlo significa obtener una conclusión equivalente con datos nuevos. Las dos son valiosas, y en este bloque se trabaja la primera.

Tres cosas rompen la reproducibilidad con frecuencia. La primera es el azar sin semilla: si usas números pseudoaleatorios y no fijas el valor inicial, cada ejecución da algo distinto. La segunda son las versiones: el mismo código con otra versión de una biblioteca puede dar cifras distintas, a veces porque cambia el algoritmo de generación y a veces porque cambia el orden de las operaciones. La tercera es el entorno: otro sistema operativo, otro procesador o más hilos de ejecución pueden alterar el orden de una suma y, con él, las últimas cifras.

Por eso un registro de experimento anota semilla, versiones, parámetros, datos y fecha. Un cuaderno científico autónomo va más lejos: reúne todo para ejecutarse de principio a fin sin depender de nada ajeno. El error típico es fiarse de una sesión interactiva con variables que quedaron de ejecuciones anteriores. La regla de oro es reiniciar y volver a ejecutar todo desde cero antes de dar algo por bueno. Esto cubre de C19 a C22.

### Rendimiento: rápido sin dejar de ser correcto

El último concepto es el rendimiento. Vectorizar significa operar sobre bloques de datos en lugar de uno a uno, y suele ser mucho más rápido porque las bibliotecas están escritas en lenguajes compilados y aprovechan la memoria. Pero el rendimiento tiene dos caras: tiempo y memoria. Un cálculo que va rápido pero no cabe en memoria no sirve.

Medir bien exige repetir, anotar la máquina y no sacar conclusiones de una sola ejecución. Y exige no sacrificar la corrección. Una versión más rápida que cambia el orden de la suma puede alterar las últimas cifras, y eso no es un fallo mientras quede dentro de la tolerancia acordada. Lo importante es que la tolerancia se pacte antes y no después de ver el resultado. Esto cubre C16, C17 y C21.

## Ejemplos guiados

Los números de estos ejemplos se obtuvieron ejecutando código en Python con doble precisión. Te animamos a repetirlos. Si tu versión da cifras ligeramente distintas en las últimas posiciones, ese hecho ya es un ejemplo del bloque.

### Ejemplo 1 — El famoso 0,1 más 0,2

**Planteamiento.** Quieres saber si 0,1 más 0,2 es igual a 0,3 en el ordenador.

**Paso 1: estimar.** En papel, 0,1 más 0,2 da 0,3. Esperamos igualdad.

**Paso 2: calcular.** En doble precisión, el resultado es 0,30000000000000004. La comparación con 0,3 da falso. La diferencia absoluta es 5,55 por diez a la menos diecisiete.

**Paso 3: entender.** Ni 0,1 ni 0,2 ni 0,3 se guardan exactos. Cada uno es el vecino más cercano. El de 0,1 vale 0,1000000000000000055511… Al sumarlos, los errores se combinan y el resultado cae en una marca vecina a la de 0,3.

**Paso 4: arreglar.** Con fracciones exactas, un décimo más dos décimos es tres décimos y la comparación da verdadero. Con la aritmética decimal de Python, 0,1 más 0,2 da exactamente 0,3. Con coma flotante, la comparación correcta usa tolerancia: la diferencia debe ser menor que, por ejemplo, diez a la menos nueve.

**Lección.** No compares con igualdad exacta. Elige entre aritmética exacta, si el tamaño del problema lo permite, o tolerancia, si no.

```python
from fractions import Fraction
from decimal import Decimal
import math
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
print(Fraction(1, 10) + Fraction(2, 10) == Fraction(3, 10))
print(Decimal('0.1') + Decimal('0.2'))
print(math.isclose(0.1 + 0.2, 0.3, rel_tol=1e-9))
```

### Ejemplo 2 — Cancelación en uno menos coseno

**Planteamiento.** Calcula uno menos coseno de x, dividido entre x al cuadrado, para x muy pequeño. Se sabe que el valor tiende a un medio.

**Paso 1: estimar.** Para x pequeño, el coseno es casi uno, y la resta es casi cero. Dividir un casi cero entre un casi cero requiere cuidado.

**Paso 2: calcular directo.** Con x igual a diez a la menos cuatro, la fórmula directa da 0,49999999696. Con x igual a diez a la menos ocho, da 0,0. La cifra se ha perdido por completo.

**Paso 3: reescribir.** Una identidad dice que uno menos coseno de x es igual a dos veces el seno de x medios al cuadrado. Con ella no hay resta. Con x igual a diez a la menos cuatro da 0,49999999958 y con x igual a diez a la menos ocho da 0,5.

**Paso 4: interpretar.** Para diez a la menos ocho, el coseno vale 0,99999999999999995 aproximadamente, y el ordenador lo redondea a 1. La resta da cero exacto. Para diez a la menos cuatro, la pérdida es menor, pero ya se pierden unas ocho de las dieciséis cifras.

**Lección.** Antes de usar una fórmula, busca restas de cantidades parecidas. Si las hay, busca una forma equivalente sin resta.

```python
import math
for x in (1e-4, 1e-8):
    directo = (1 - math.cos(x)) / x**2
    estable = 2 * math.sin(x / 2)**2 / x**2
    print(x, directo, estable)
```

### Ejemplo 3 — Un millón de décimos

**Planteamiento.** Suma un millón de veces 0,1. El resultado exacto es 100000.

**Paso 1: estimar.** Un millón por un décimo es cien mil.

**Paso 2: suma ingenua.** Con un bucle que acumula, el resultado es 100000,00000133. El error absoluto es 1,33 por diez a la menos seis y el relativo, 1,33 por diez a la menos once. Parece diminuto, pero ya se ve que no es exacto.

**Paso 3: suma de la biblioteca.** La función de suma exacta de la biblioteca de matemáticas devuelve 100000,0. Lleva sumas parciales con corrección interna.

**Paso 4: suma compensada.** Aplicando Kahan, que guarda en una variable el error de cada paso y lo reincorpora, el resultado es también 100000,0.

**Paso 5: interpretar.** Cada suma ingenua pierde menos de medio hueco, pero el hueco crece con la suma parcial y los errores se acumulan en una misma dirección, porque el décimo guardado es ligeramente mayor que el décimo real.

**Lección.** Si sumas muchísimos términos, usa suma compensada o la función exacta de la biblioteca.

```python
import math
s = 0.0
for _ in range(10**6):
    s += 0.1
print(repr(s), math.fsum([0.1] * 10**6))
def kahan(xs):
    s = c = 0.0
    for x in xs:
        y = x - c
        t = s + y
        c = (t - s) - y
        s = t
    return s
print(repr(kahan([0.1] * 10**6)))
```

### Ejemplo 4 — Log-sum-exp con probabilidades que desaparecen

**Planteamiento.** Tienes tres logaritmos de probabilidades: menos 1000, menos 1001 y menos 1002. Quieres el logaritmo de la suma de las probabilidades.

**Paso 1: estimar.** Las tres probabilidades son astronómicamente pequeñas, del orden de diez a la menos cuatrocientos treinta y cuatro. Eso no cabe en doble precisión, cuyo mínimo ronda diez a la menos trescientos ocho para números normales.

**Paso 2: cálculo ingenuo.** La exponencial de menos 1000 se redondea a cero, y las otras dos también. La suma es cero y el logaritmo de cero no existe.

**Paso 3: truco.** Se toma el máximo, que es menos 1000, y se restan a todos. Quedan 0, menos 1 y menos 2. Sus exponenciales son 1, 0,3679 y 0,1353, que suman 1,5032. El logaritmo de esa suma es 0,4076.

**Paso 4: deshacer.** Sumando el máximo, el resultado es menos 1000 más 0,4076, es decir, menos 999,5924.

**Lección.** Cuando sumes probabilidades en escala logarítmica, resta siempre el máximo antes de exponenciar.

```python
import math
a = [-1000, -1001, -1002]
m = max(a)
print(m + math.log(sum(math.exp(v - m) for v in a)))
```

### Ejemplo 5 — Raíz cuadrada de 2 por Newton y por bisección

**Planteamiento.** Resuelve x al cuadrado menos 2 igual a cero.

**Paso 1: estimar.** La raíz está entre 1 y 2, porque uno al cuadrado es uno y dos al cuadrado es cuatro.

**Paso 2: Newton.** La fórmula es x nuevo igual a x menos la función entre su derivada, con función x al cuadrado menos 2 y derivada 2x. Partiendo de 1: el primer paso da 1,5; el segundo, 1,41667; el tercero, 1,414216; el cuarto, 1,4142135623746899. El error del cuarto paso es de 1,6 por diez a la menos doce. El quinto ya da 1,4142135623730951, igual a la mejor aproximación guardable.

**Paso 3: bisección.** Partiendo del intervalo de 1 a 2 y quedándote con la mitad donde la función cambia de signo, necesitas 20 pasos para que el intervalo mida menos de una millonésima. Es el valor esperado, porque dos elevado a veinte supera un millón.

**Paso 4: comparar.** Newton duplica aproximadamente las cifras correctas en cada paso. La bisección gana una cifra binaria por paso, es decir, un poco menos de un tercio de cifra decimal.

**Lección.** Newton es rapidísimo si está bien lanzado. La bisección es segura. En la práctica se combinan.

```python
import math
x = 1.0
for i in range(1, 6):
    x = x - (x * x - 2) / (2 * x)
    print(i, repr(x), abs(x - math.sqrt(2)))
lo, hi, n = 1.0, 2.0, 0
while hi - lo > 1e-6:
    mid = (lo + hi) / 2
    if mid * mid - 2 > 0:
        hi = mid
    else:
        lo = mid
    n += 1
print(n, lo, hi)
```

### Ejemplo 6 — Cuadratura del seno

**Planteamiento.** Calcula la integral del seno entre 0 y pi. El valor exacto es 2.

**Paso 1: estimar.** El seno parte de 0, sube a 1 y vuelve a 0. Una campana de altura 1 y base unos 3,14 tiene un área menor que 3,14. Un valor cercano a 2 es plausible.

**Paso 2: trapecios.** Con n trapecios iguales de ancho pi entre n, la suma de las alturas en los puntos interiores por el ancho da 1,8961 con n igual a 4, 1,9742 con 8 y 1,99357 con 16. Los errores respectivos son 0,1039, 0,0258 y 0,0064.

**Paso 3: observar.** Al duplicar n, el error se divide por casi cuatro. Es la huella de un método de segundo orden.

**Paso 4: Simpson.** Con solo cuatro intervalos, el método de Simpson da 2,00456, con error de 0,0046, mucho mejor que los trapecios con el mismo trabajo.

**Lección.** Una buena fórmula vale más que muchos puntos. Mide cómo cambia el error al duplicar el trabajo para saber el orden del método.

```python
import math
for n in (4, 8, 16):
    h = math.pi / n
    t = h * sum(math.sin(i * h) for i in range(1, n))
    print(n, t, abs(t - 2))
```

### Ejemplo 7 — Un sistema mal condicionado

**Planteamiento.** Resuelve x más y igual a 2 y x más 1,0001 y igual a 2,0001. Después, cambia el segundo miembro de 2,0001 a 2,0002.

**Paso 1: resolver.** Restando las dos ecuaciones queda 0,0001 y igual a 0,0001, luego y igual a 1 y x igual a 1.

**Paso 2: perturbar.** Con 2,0002, la resta da 0,0001 y igual a 0,0002, luego y igual a 2 y x igual a 0.

**Paso 3: comparar.** El dato cambió una parte en veinte mil, aproximadamente 0,005 %. La solución cambió de 1 y 1 a 0 y 2, un cambio del cien por cien. El número de condición, en norma infinito, vale unos 40.004, y es del orden de lo que se ve.

**Paso 4: interpretar.** Las dos rectas son casi paralelas y por eso su corte se mueve mucho. No hay algoritmo que arregle esto: hay que mejorar los datos o aceptar la incertidumbre.

**Lección.** Antes de confiar en una solución, estima el condicionamiento.

### Ejemplo 8 — Euler y el efecto del paso

**Planteamiento.** Resuelve la ecuación en la que una cantidad decrece a una velocidad igual a sí misma, con valor inicial 1, hasta el instante 1. La solución exacta es la exponencial de menos uno, 0,367879.

**Paso 1: estimar.** Un decrecimiento continuo del cien por cien por unidad de tiempo deja menos de la mitad. Esperamos algo cerca de 0,37.

**Paso 2: método.** En cada paso, el nuevo valor es el actual multiplicado por uno menos el paso.

**Paso 3: resultados.** Con 10 pasos, 0,34868 (error 0,0192). Con 100, 0,36603 (error 0,00185). Con 1000, 0,36770 (error 0,00018).

**Paso 4: interpretar.** Cada vez que el paso se divide por diez, el error se divide por casi diez. Es un método de primer orden: el error es proporcional al paso.

**Lección.** Mide el error con varios pasos. Si no se reduce como esperas, hay un error en el código o en el método.

### Ejemplo 9 — Jacobi en ocho pasos

**Planteamiento.** Resuelve cuatro x más y igual a 9 y x más tres y igual a 10.

**Paso 1: solución exacta.** Resolviendo, x vale 17 entre 11, es decir 1,5454, e y vale 31 entre 11, es decir 2,8182.

**Paso 2: iterar.** Con x e y iniciales en cero, cada paso calcula x como nueve menos y, entre cuatro, e y como diez menos x, entre tres, con los valores del paso anterior. Tras el primer paso: 2,25 y 3,3333. Tras el segundo: 1,4167 y 2,5833. Tras el tercero: 1,6042 y 2,8611. Tras el octavo: 1,5454 y 2,8180.

**Paso 3: interpretar.** La diagonal domina, porque cuatro supera a uno y tres supera a uno, y el método converge oscilando alrededor de la solución.

**Lección.** Documenta el criterio de parada y comprueba el residuo.

### Ejemplo 10 — Semilla y reproducibilidad

**Planteamiento.** Quieres que una simulación pequeña dé siempre lo mismo.

**Paso 1: sin semilla.** Cada ejecución da cifras distintas. No se puede comparar con la de otra persona.

**Paso 2: con semilla.** Creando un generador con la semilla 42 y pidiendo dos números aleatorios, se obtienen 0,6394267984578837 y 0,025010755222666936. Al repetirlo con otra instancia y la misma semilla, salen los mismos dos.

**Paso 3: registrar.** Se anota la semilla, la versión del lenguaje y la de la biblioteca, porque otra versión puede producir otra secuencia.

**Lección.** Una semilla sin versión es media reproducibilidad.

```python
import random
a = random.Random(42)
b = random.Random(42)
print([a.random() for _ in range(2)])
print([b.random() for _ in range(2)])
```

## Errores frecuentes y malentendidos

**«Si el programa da 0,30000000000000004 hay un fallo.»** No. Es el comportamiento esperado del estándar. El fallo sería no saber que ocurre. Se resuelve con tolerancias o con aritmética exacta.

**«Más cifras impresas significa más precisión.»** No. Imprimir treinta cifras de un número de coma flotante enseña las cifras exactas del vecino guardado, no cifras más verdaderas. La precisión la fija la representación, no el número de cifras mostradas.

**«Comparar con igualdad es suficiente.»** Casi nunca. Con coma flotante, la igualdad exacta falla por motivos que no tienen que ver con la corrección. Se usa tolerancia, y se razona sobre su tamaño.

**«El error de redondeo es siempre insignificante.»** Una operación suelta lo es. Millones de operaciones o una resta de números cercanos no lo son. La clave es saber cuántas y cuáles.

**«La suma es asociativa.»** En matemáticas sí; en coma flotante, no. Sumar en otro orden puede dar otra cifra final. Esto explica por qué una versión paralela de un programa da últimas cifras distintas de una secuencial.

**«Un algoritmo estable arregla un problema mal condicionado.»** No. La estabilidad evita añadir error de más, pero no puede deshacer la sensibilidad propia del problema.

**«Newton siempre converge.»** No. Puede divergir, saltar a otra raíz o quedarse atascado si la derivada es casi cero. Por eso se suele proteger con un intervalo seguro.

**«Reducir el paso siempre mejora.»** Mejora el error de truncamiento hasta que el de redondeo domina. Pasar de un paso razonable a uno diminuto puede empeorar el resultado y gasta tiempo.

**«Con la misma semilla se obtiene lo mismo en cualquier máquina y versión.»** Con el mismo generador y versión, sí; con otra versión de una biblioteca, no está garantizado. Y los programas con hilos paralelos pueden variar por el orden de las sumas.

**«Un benchmark es un número.»** Es una distribución. Una medición única mezcla el programa con el ruido del sistema.

**«Mi tolerancia es diez a la menos seis y ya está.»** Una tolerancia sin razonamiento es un número mágico. Debe salir del error esperado y ser explicable.

**«Si SymPy dice otra cosa, SymPy tiene razón.»** Es una buena referencia, pero también se equivoca por errores de uso, por simplificaciones o por configuración. Se contrasta.

**«Reproducible significa correcto.»** No. Un cálculo erróneo también puede repetirse siempre igual. La reproducibilidad es necesaria para auditar, no suficiente para confiar.

**«Verificar es repetir mi propio código.»** Eso es comprobar que no cambió. Verificar de verdad es rehacer el cálculo por otro camino.

## Glosario bilingüe

- **Épsilon de máquina** (machine epsilon): distancia entre uno y el siguiente número guardable; en doble precisión, unos 2,2 por diez a la menos dieciséis.
- **Coma flotante** (floating point): forma de guardar números con signo, mantisa y exponente.
- **Doble precisión** (double precision): formato de 64 bits del estándar, con unas quince o dieciséis cifras decimales fiables.
- **Mantisa** (significand, mantissa): parte del número que guarda sus cifras significativas.
- **Exponente** (exponent): parte que fija la escala, la potencia de dos por la que se multiplica la mantisa.
- **Redondeo** (rounding): sustitución de un valor por el número guardable más cercano.
- **Desbordamiento por arriba** (overflow): resultado demasiado grande, que se convierte en infinito.
- **Desbordamiento por abajo** (underflow): resultado demasiado pequeño, que se convierte en cero o en un número con pocas cifras.
- **Error absoluto** (absolute error): diferencia sin signo entre el valor calculado y el verdadero.
- **Error relativo** (relative error): error absoluto dividido entre el valor verdadero.
- **Cifras significativas** (significant digits): cifras que aportan información fiable sobre el valor.
- **Cancelación** (cancellation): pérdida de cifras fiables al restar dos números muy parecidos.
- **Estabilidad** (stability): propiedad del algoritmo de no amplificar los errores más de lo inevitable.
- **Condicionamiento** (conditioning): propiedad del problema de ser más o menos sensible a cambios en los datos.
- **Número de condición** (condition number): medida de cuánto se amplifica el error relativo de los datos.
- **Suma compensada** (compensated summation, Kahan summation): suma que guarda y reincorpora lo que se pierde en cada paso.
- **Log-sum-exp**: técnica para sumar cantidades en escala logarítmica restando antes el máximo.
- **Interpolación** (interpolation): construcción de una curva que pasa por puntos dados.
- **Raíz** (root): valor que anula una función.
- **Bisección** (bisection): método que parte un intervalo por la mitad en cada paso.
- **Método de Newton** (Newton's method): método que usa la recta tangente para acercarse a una raíz.
- **Cuadratura** (quadrature): cálculo aproximado de una integral por suma de piezas.
- **Error de truncamiento** (truncation error): error por sustituir un proceso exacto por uno aproximado.
- **Método de Euler** (Euler's method): método de primer orden para ecuaciones diferenciales.
- **Método iterativo** (iterative method): método que mejora una estimación paso a paso.
- **Residuo** (residual): cuánto falla una ecuación con la estimación actual.
- **Tolerancia** (tolerance): diferencia máxima que se acepta entre dos valores.
- **Vectorización** (vectorization): operar sobre bloques de datos en lugar de elemento a elemento.
- **Benchmark** (benchmark): medición repetida y controlada del tiempo o los recursos de un programa.
- **Semilla** (seed): valor inicial de un generador pseudoaleatorio.
- **Reproducibilidad** (reproducibility): obtener el mismo resultado con los mismos datos y código.
- **Replicabilidad** (replicability): obtener una conclusión equivalente con datos nuevos.
- **Cuaderno científico** (computational notebook): documento que reúne texto, código y resultados.
- **Verificación independiente** (independent verification): rehacer un cálculo por otro camino y por otra persona.

## Al terminar podrás

Si el bloque se estudia con calma, al final podrás hacer lo que sigue. Cada punto es una capacidad que se puede comprobar.

Podrás explicar con tus palabras por qué 0,1 no se guarda exacto y por qué la suma de 0,1 y 0,2 no da 0,3. Podrás describir las tres partes de un número en coma flotante y decir cuántas cifras decimales fiables da la doble precisión.

Podrás calcular el error absoluto y el relativo de una aproximación, decidir cuál conviene usar y traducirlo a un número de cifras fiables. Podrás reconocer una resta peligrosa en una fórmula y proponer una versión equivalente que no pierda cifras.

Podrás distinguir un problema mal condicionado de un algoritmo inestable y explicar por qué la diferencia importa. Podrás estimar, con un número de condición, cuántas cifras puedes perder al resolver un sistema.

Podrás sumar muchos términos con suma compensada o con la función exacta de la biblioteca. Podrás evaluar probabilidades pequeñas con funciones estables y sumar en escala logarítmica con log-sum-exp.

Podrás interpolar con prudencia y explicar por qué un polinomio de grado alto puede oscilar. Podrás encontrar raíces con bisección y con Newton, y decidir cuál usar. Podrás aproximar integrales con trapecios y con Simpson y medir cómo baja el error al afinar. Podrás avanzar una ecuación diferencial con el método de Euler y comprobar su orden.

Podrás resolver un sistema pequeño con el método de Jacobi, definir un criterio de parada y comprobar el residuo. Podrás comparar un resultado numérico con uno exacto de SymPy o de las fracciones de Python y concluir cuántas cifras son correctas.

Podrás escribir pruebas con tolerancias razonadas y con propiedades. Podrás medir tiempo y memoria con repeticiones y reportar la dispersión. Podrás fijar una semilla, anotar versiones y escribir un cuaderno que se ejecute de principio a fin. Podrás comparar lenguajes con criterios medibles y no con preferencias.

Por último, podrás redactar un registro de experimento que otra persona entienda y pueda auditar, y podrás pedir y recibir una verificación independiente sin tomarla como un ataque.

## El hilo entre las clases

Si quitas los nombres de las clases, el bloque cuenta una sola historia en tres actos y una coda.

El primer acto se llama **el número no es el número**. Las clases C01 a C04 muestran que un ordenador sustituye cada valor por un vecino guardable y que ese gesto tiene una medida: el error absoluto y el relativo. Es el acto de las malas noticias, pero también el que da el vocabulario para el resto.

El segundo acto se llama **cómo se estropea un cálculo y cómo se cuida**. Las clases C05 a C09 enseñan los mecanismos concretos: la cancelación, la sensibilidad del problema, el acumulado de pequeños errores y la pérdida de probabilidades diminutas. A cada mecanismo le acompaña su remedio: reescribir fórmulas, estimar el condicionamiento, compensar la suma, usar funciones estables y trabajar en logaritmos.

El tercer acto se llama **calcular cosas difíciles con cabeza**. Las clases C10 a C14 usan lo anterior para aproximar funciones, resolver ecuaciones, calcular áreas y seguir sistemas en el tiempo. Aquí el error de truncamiento y el de redondeo compiten, y se aprende a equilibrarlos.

El cuarto acto, en realidad una coda, se llama **que se pueda comprobar**. Las clases C15 a C22 llevan la mirada del cálculo al proceso: comparar con lo exacto, medir tiempo y memoria, probar con tolerancias y propiedades, fijar semillas y versiones, empaquetar cuadernos, comparar lenguajes y registrar experimentos. Si el segundo y el tercer acto son técnica, éste es ética del oficio: dejar las cosas de modo que se puedan revisar.

Hay conexiones concretas que conviene recordar. La representación binaria (C01) explica el épsilon que se usa al comparar con tolerancias (C18). La cancelación (C05) explica por qué se necesitan fórmulas alternativas en probabilidades pequeñas (C08). El condicionamiento (C06) explica por qué Newton falla en raíces múltiples (C11) y por qué los métodos iterativos se atascan (C14). La suma compensada (C07) tiene su hermana en la cuadratura, que también suma muchos términos (C12). La aritmética exacta (C03) es la referencia de la comparación con SymPy (C15). Las semillas (C19) hacen repetibles las pruebas de propiedades (C18) y los benchmarks (C17). Y la verificación independiente (C22) es el control final de todo lo demás.

Fuera del bloque, lo aprendido alimenta otros. En una simulación de Monte Carlo se suman muchos términos con azar controlado por una semilla. En un modelo probabilístico se multiplican probabilidades pequeñas en escala logarítmica. En aprendizaje automático se resuelven sistemas y se iteran optimizaciones. En un simulador cuántico se manejan matrices complejas con tolerancias. En todos esos casos, la pregunta «¿cuánto me puedo fiar de esta cifra?» es la misma, y este bloque es el que enseña a contestarla.

## Debates abiertos y límites

El cálculo científico es una disciplina madura y aun así deja preguntas sin cerrar. Conviene conocerlas para no tomar las recetas como verdades absolutas.

**¿Qué precisión basta?** Doble precisión es el valor por omisión en muchas áreas, y suele sobrar. Pero hay campos donde se usan precisiones menores, por velocidad y memoria, y otros donde se usan mayores, por sensibilidad. No hay respuesta universal: depende del problema, del condicionamiento y del coste. Cualquier afirmación del tipo «con esto basta» debe justificarse para cada caso.

**¿Exactitud o velocidad?** La aritmética exacta evita el redondeo y es más lenta. La coma flotante es rápida y aproximada. Entre las dos hay estrategias mixtas, como calcular con una precisión y refinar con otra. Cuánta exactitud compra cada técnica, y a qué coste, es una cuestión práctica y cambiante.

**¿Reproducible bit a bit o reproducible dentro de una tolerancia?** Exigir que dos ejecuciones den exactamente los mismos bits obliga a fijar el orden de todas las operaciones, y eso puede frenar el cálculo paralelo. Aceptar una tolerancia es más flexible pero exige pactarla. Distintos campos toman posturas diferentes, y ninguna es la única razonable.

**¿Cuánto cuenta el entorno?** Una semilla y una versión no siempre bastan. El procesador, el sistema operativo, el compilador y los hilos pueden alterar las últimas cifras. Una vía es empaquetar el entorno completo, y otra es diseñar los cálculos para que no dependan de esos detalles. Cuál conviene depende del caso.

**¿Qué lenguaje?** Las comparaciones entre Python, R, Julia y C++ dependen del problema, de la biblioteca concreta y de quién escribe el código. Un buen programa en un lenguaje «lento» puede ganar a uno mediocre en un lenguaje «rápido». Las generalizaciones se tratan con desconfianza y las medidas, con cuidado.

**¿Y la IA o la computación cuántica?** Ninguna de las dos elimina el error numérico ni predice sorteos genuinamente aleatorios. Un modelo de aprendizaje automático usa precisiones reducidas y arrastra sus propios errores de redondeo. Un procesador cuántico real tiene ruido y exige técnicas propias de control de error. Lo que sí hacen es depender, como cualquier otro cálculo, de que la parte numérica esté bien hecha.

Los límites de este bloque también merecen ser dichos. No enseña análisis numérico completo ni sustituye a un curso de álgebra lineal numérica. No cubre cálculo en paralelo a gran escala ni sistemas especializados de alto rendimiento. Los ejemplos son pequeños a propósito, para que se puedan resolver y verificar a mano o en segundos. Y todo dato es sintético o ficticio: aquí no hay cifras reales de ningún sector, y quien las necesite debe consultar la fuente primaria.

## Cómo estudiar el bloque

El orden recomendado es el de las clases, porque cada una usa lo de la anterior. Aun así, no hace falta empezar por el principio absoluto si ya dominas algo. Un buen punto de entrada es el ejemplo de 0,1 más 0,2: si te sorprende, empieza por C01. Si no, salta a C04 o C05.

Una rutina sencilla para cada clase tiene cuatro pasos. Primero, lee la descripción de esta guía y apunta una pregunta propia. Segundo, estima antes de calcular: escribe qué cifra esperas. Tercero, ejecuta el código y compara. Cuarto, escribe en dos líneas qué aprendiste y qué te sigue sin quedar claro.

Alterna teoría y práctica en sesiones cortas. Treinta o cuarenta minutos de lectura seguidos de otro tanto de experimento rinden más que una tarde entera de lectura. Los conceptos de este bloque se fijan cuando los ves romperse en tu pantalla.

Lleva un cuaderno de errores. Cada vez que un resultado te sorprenda, anota la entrada, la salida, lo que esperabas y la explicación. Con el tiempo tendrás una colección personal de casos, que vale más que cualquier lista ajena.

Repite los ejemplos con variaciones. Cambia el paso de Euler, el punto inicial de Newton o la semilla, y observa qué cambia. Predice antes de ejecutar. Si aciertas la tendencia, tienes la intuición; si no, ahí está el aprendizaje.

Practica la verificación cruzada. Cuando calcules algo, hazlo por dos caminos: uno directo y otro con una fórmula equivalente, o con fracciones exactas, o con una biblioteca. Si coinciden dentro de una tolerancia que sepas justificar, avanza. Si no, no sigas hasta entender por qué.

Cuida el registro desde el primer día. Aunque el ejercicio sea pequeño, anota semilla, versión y fecha. Es la mejor manera de que el hábito esté listo cuando el proyecto sea grande.

Pide revisión. Enseña un cálculo a otra persona y pídele que intente romperlo. Es la versión doméstica de la verificación independiente de la última clase. Recuerda además que este material está en construcción: si encuentras una cifra que no sale, trátala como un hallazgo y no como un fracaso.

Por último, administra el ritmo. Son 22 clases; si dedicas dos sesiones a cada una, el bloque cabe en unas ocho semanas a razón de seis sesiones por semana, y si dedicas una, en la mitad. Lo importante es la constancia y no la velocidad.

## Para dar el bloque por cerrado

Considera el bloque cerrado cuando puedas afirmar cada punto de la lista siguiente con un ejemplo propio, no solo con la definición.

Primero, representación y error. Sabes explicar por qué 0,1 no es exacto y puedes calcular errores absoluto y relativo de una aproximación. Sabes cuántas cifras fiables da la doble precisión y cuándo no puedes confiar en ellas.

Segundo, estabilidad. Has encontrado, en una fórmula nueva para ti, una cancelación y la has resuelto con una forma equivalente. Sabes decir si un fallo viene del problema o del algoritmo.

Tercero, sumas y probabilidades. Has sumado muchos términos con suma compensada o con la función exacta y has visto la diferencia con la suma ingenua. Has resuelto un cálculo con log-sum-exp y puedes explicar por qué la versión directa falla.

Cuarto, métodos. Has resuelto una ecuación con bisección y con Newton, una integral con trapecios y con Simpson, una ecuación diferencial con Euler y un sistema pequeño con Jacobi. En cada caso has medido cómo cambia el error al afinar.

Quinto, comprobación. Has contrastado al menos un resultado con aritmética exacta o con SymPy, y has escrito pruebas con tolerancia razonada y con propiedades.

Sexto, reproducibilidad. Has fijado una semilla y anotado versiones, y has ejecutado un cuaderno completo desde cero con el mismo resultado. Has registrado un experimento con datos, parámetros y resultados.

Séptimo, verificación. Alguien ajeno ha rehecho uno de tus cálculos por otro camino y ha coincidido contigo dentro de la tolerancia, o se ha encontrado y corregido una discrepancia.

Octavo, la autoevaluación. Respondes al menos ocho de las diez preguntas de la [autoevaluación](AUTOEVALUACION.md) sin mirar las respuestas, y entiendes por qué fallaste las demás.

Una nota de honestidad sobre el cierre. Este documento permite dar el bloque por cerrado a efectos de estudio personal. No equivale a una certificación, y los materiales de las clases todavía están por desarrollar y por pasar revisión humana independiente.

## Referencias

Las obras que siguen existen y son de referencia en la materia. No se citan páginas, números de edición ni enlaces. Toda la información de esta sección es consulta en línea no verificada: comprueba título, autoría, año y edición en el catálogo de tu biblioteca o en la página del editor antes de citarlas.

- David Goldberg, «What Every Computer Scientist Should Know About Floating-Point Arithmetic», artículo publicado en ACM Computing Surveys (consulta en línea no verificada).
- Nicholas J. Higham, «Accuracy and Stability of Numerical Algorithms», libro editado por SIAM (consulta en línea no verificada).
- Lloyd N. Trefethen y David Bau, «Numerical Linear Algebra», libro editado por SIAM (consulta en línea no verificada).
- IEEE, estándar IEEE 754 para aritmética en coma flotante, en sus distintas revisiones (consulta en línea no verificada).
- William Kahan, trabajo sobre reducción de errores de truncamiento en sumas, publicado en Communications of the ACM en la década de 1960 (consulta en línea no verificada).
- Geir Kjetil Sandve y colaboradores, «Ten Simple Rules for Reproducible Computational Research», artículo publicado en PLOS Computational Biology (consulta en línea no verificada).
- Documentación oficial de Python sobre los módulos fractions, decimal y math (consulta en línea no verificada).

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B107 Loterías de África y Oriente Medio](../B107/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · último bloque ⛔**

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
