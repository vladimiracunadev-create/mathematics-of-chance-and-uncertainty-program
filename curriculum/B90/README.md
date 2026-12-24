<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 90 — Aleatoriedad y futuro cuántico

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 206 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-206-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B89 IA cuántica](../B89/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B91 Seguridad informática →](../B91/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 90 — Aleatoriedad y futuro cuántico](../../assets/diagramas/bloques/B90.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta que suena a ciencia ficción y que tiene consecuencias muy prácticas: ¿de dónde sale la aleatoriedad que usan los ordenadores y qué cambia si en el futuro se apoya en la física cuántica? Cada vez que una aplicación genera una clave, un código de un solo uso o una semilla para una simulación, necesita números que nadie pueda adivinar. Esos números no aparecen por arte de magia. Alguien, o algo, tiene que producirlos.

La mayoría de los programas usa generadores deterministas. Son fórmulas que, a partir de un valor inicial llamado semilla, escupen una larga lista de números que parecen azarosos. Funcionan muy bien, pero tienen un punto débil: toda la imprevisibilidad depende de la semilla. Si alguien la adivina, adivina todo lo demás. Por eso, de vez en cuando, hace falta una fuente que no sea una fórmula, sino un fenómeno físico. El ruido eléctrico de un componente, el instante en que se desintegra un átomo o el resultado de medir un fotón son ejemplos.

Aquí entra lo «cuántico». Según la teoría cuántica, algunas mediciones tienen resultados que no están decididos de antemano. Un generador cuántico de números aleatorios, o QRNG por sus siglas en inglés, intenta aprovechar eso. La idea es seductora, pero el bloque la trata con los pies en el suelo. Una cosa es lo que dice la teoría. Otra es lo que hace un aparato real, con ruido, desgaste y defectos de fabricación. Y otra distinta es lo que dice el folleto de quien lo vende.

La segunda mitad del tema mira hacia el otro lado del espejo. Si algún día existen ordenadores cuánticos grandes y fiables, ciertos sistemas de cifrado actuales dejarían de ser seguros. Eso no es una predicción de fecha, sino un riesgo que se gestiona con anticipación. El bloque explica qué amenaza plantea el algoritmo de Shor, qué cambia con el de Grover, qué significa «criptografía poscuántica» y por qué la palabra clave de la migración es criptoagilidad: poder cambiar de algoritmo sin rehacer todo.

La justificación del bloque dice que debe distinguir aleatoriedad cuántica, extracción y seguridad poscuántica sin exagerar capacidades. Ese «sin exagerar» es el hilo de todo el documento. Habrá cifras reales, comprobadas con código, y una regla constante: separar teoría, simulación, resultado experimental y afirmación comercial. Y habrá una línea base clásica para comparar siempre.

Hay un límite que conviene dejar claro desde la primera página. Ni la inteligencia artificial ni la computación cuántica pueden predecir el resultado de un sorteo genuinamente aleatorio. Si el proceso es justo, ninguna técnica adivina el número que saldrá. Esta guía no ofrece métodos para acertar sorteos ni consejos de apuestas. Es un programa de estudio sobre incertidumbre.

Una advertencia sobre el estado del trabajo. El temario de las veintiséis clases está revisado, pero ninguna de ellas está desarrollada todavía. Solo cinco clases de todo el programa (B01-C01, C03, C05, C07 y C09) lo están. Las clases de este bloque son fichas por desarrollar, y lo que lees aquí es la guía que explica qué se estudiará en cada una. Nada de lo que sigue debe leerse como una clase terminada ni revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

Este bloque tiene dos prerrequisitos: [B86](../B86/README.md), Fundamentos cuánticos, y [B92](../B92/README.md), Criptografía. Cada uno aporta una mitad de lo que se necesita aquí.

De B86 llega el vocabulario físico mínimo. Hace falta saber qué es un estado cuántico, qué significa medir y por qué el resultado de una medición puede ser probabilístico de verdad y no solo por ignorancia. Sin esa base, «generación por medición cuántica» sería una frase vacía. No se exige dominar el formalismo completo; basta con entender la regla de que la medición da probabilidades y con aceptar que no se trata de una limitación de nuestros instrumentos.

De B92 llega el lenguaje de la seguridad. Hace falta saber qué es una clave, qué es un adversario, qué quiere decir «seguridad computacional» y por qué un cifrado se considera roto cuando existe un ataque más barato que probar todas las claves. Sin esa base, hablar de Shor o de migración poscuántica sería repetir titulares.

El bloque está al final del recorrido por una razón de método. Aquí se juntan tres mundos que hasta ahora se habían estudiado por separado: la probabilidad y la estadística, que permiten medir si unos bits parecen aleatorios; la física cuántica, que ofrece una fuente de imprevisibilidad; y la criptografía, que exige garantías frente a un enemigo. Cuando se juntan, aparecen los problemas más interesantes. Por ejemplo, un test estadístico no puede demostrar que una fuente sea imprevisible, solo detectar ciertos defectos. Esa idea necesita todo lo anterior.

Hay también una razón de prudencia. El tema atrae mucha publicidad. Se anuncian «números verdaderamente aleatorios», «seguridad cuántica» y «cifrado a prueba de futuro». Un lector que llega hasta aquí ya tiene herramientas para leer esas frases con calma, preguntar por el modelo de adversario y pedir la línea base. Poner el bloque tarde en la ruta es una forma de vacunarse antes de exponerse al marketing.

Por último, este bloque cierra un círculo con el comienzo del programa. En el primer bloque se aprende a desconfiar de una cifra bonita sin comprobarla. Aquí se aplica el mismo hábito a una fuente de bits: no basta con que parezca buena, hay que saber de dónde viene, cuánto vale y qué puede romperla.

## Antes de empezar

Lo que necesitas saber ya lo has estudiado. De probabilidad, la idea de variable aleatoria, la independencia de dos sucesos y la ley de los grandes números en su versión intuitiva. De logaritmos, que el logaritmo en base 2 de un número dice cuántas veces hay que duplicar el uno para llegar a él. De cuántica, lo que ofrece B86. De criptografía, lo que ofrece B92. Si alguna pieza falla, repasa antes de seguir; el bloque se apoya en todas.

Tres hábitos te servirán desde el principio. El primero es preguntar siempre «¿frente a quién?». La aleatoriedad útil para un videojuego no es la misma que necesita una clave, porque en el segundo caso hay un adversario inteligente. El segundo es preguntar «¿según qué modelo?». Una garantía sin modelo es una promesa. El tercero es comparar con la línea base clásica: antes de elogiar un aparato cuántico, mide qué hace el generador criptográfico del sistema operativo.

El código de ejemplo es Python, y es corto. Se usa para tres cosas: calcular entropías con el módulo de matemáticas, simular fuentes con sesgo con el módulo de números aleatorios y comprobar cifras. No necesitas programar de antemano; lee el resultado y compáralo con tu cuenta. Una nota práctica: las simulaciones de este texto son deterministas porque fijan una semilla, así que puedes reproducirlas. Eso es perfecto para aprender y, precisamente, nunca sería aceptable para generar una clave real.

Sobre la notación. Los logaritmos son en base 2 salvo que se diga otra cosa, y la unidad de entropía es el bit. Un bit aquí es una unidad de información, no solo un cero o un uno. Escribiremos la coma decimal en el texto y el punto dentro del código. Cada símbolo se explica la primera vez que aparece, y el glosario del final trae los términos con su equivalente en inglés, imprescindible para leer normas y artículos.

Por último, una cuestión de ánimo. Es un tema donde abundan las frases rotundas. Si en algún momento sientes que «todo se resuelve con un aparato cuántico» o que «todo es humo», sospecha. La verdad suele ser intermedia y cuantificable. Este bloque entrena justamente esa posición intermedia.

## Mapa del bloque

El bloque tiene veintiséis clases en dos fases. La primera, el núcleo conceptual, reúne diez clases: qué es un QRNG, de dónde sale la entropía física, cómo se limpia con extractores, cómo se prueba la calidad, qué hardware existe, para qué sirven los simuladores, cómo se mitiga el ruido, qué es la criptografía poscuántica, cuánto cuesta todo eso y cuáles son los límites de predecir. La segunda fase, de profundización y transferencia, reúne dieciséis clases que desmenuzan cada tema con más rigor y lo llevan a la práctica de auditoría.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  F[Fuentes físicas de entropía] --> M[Medición cuántica]
  F --> S[Sesgo de dispositivos]
  M --> A[Modelo de adversario]
  S --> H[Entropía mínima]
  H --> X[Extractores]
  X --> T[Pruebas de salud y calidad]
  A --> C[Certificación de QRNG]
  T --> C
  X --> Y[Generadores híbridos]
  Y --> B[Comparación con CSPRNG]
  C --> B
  B --> K[Costos de hardware]
  M --> E[Errores de medición y ruido]
  E --> K
  B --> L[Límites predictivos]
  L --> V[Evaluación de afirmaciones comerciales]
  K --> V
  SH[Riesgo por Shor] --> P[Migración poscuántica y criptoagilidad]
  P --> V
```

La primera figura es un mapa visual de las veintiséis clases en sus dos fases. El ámbar es el núcleo conceptual y el azul es la profundización. Fíjate en que la numeración del núcleo avanza de dos en dos (C01, C03 y así hasta C19) y la de la profundización de uno en uno (C21 a C36). Es un detalle heredado de la numeración del programa y no indica dificultad. Lo que manda es la secuencia de estudio.

![Mapa de las veintiséis clases del bloque en dos fases](../../assets/diagrams/B90/01-mapa-de-clases.svg)

La segunda figura es la columna vertebral del bloque. Dibuja la tubería que va de una fuente física a una semilla utilizable. Primero está la fuente, que puede ser ruido físico o una medición cuántica. Después la digitalización, que convierte la señal en bits. Luego las pruebas de salud, que vigilan que la fuente siga funcionando. A continuación el extractor, que concentra la imprevisibilidad y descarta el sesgo. Y al final la semilla, que alimenta un generador determinista.

![Tubería de la fuente física a la semilla, con el fallo típico de cada etapa](../../assets/diagrams/B90/02-tuberia-de-la-fuente-a-la-semilla.svg)

Debajo de cada etapa hay una caja con su fallo típico. Esa es la idea pedagógica de la figura: una tubería es tan fuerte como su etapa más débil. En la parte inferior aparece la línea base clásica, el generador criptográfico del sistema operativo, y un aviso de límites. Volveremos a esa figura al hablar de extractores, de pruebas de salud y de certificación, porque casi todas las clases de la segunda fase son una lupa sobre una de sus cajas.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B90-C01 — QRNG](B90-C01.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C03 — Entropía física](B90-C03.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C05 — Extractores](B90-C05.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C07 — Pruebas de calidad](B90-C07.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C09 — Hardware](B90-C09.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C11 — Simuladores](B90-C11.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C13 — Mitigación de ruido](B90-C13.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C15 — Criptografía poscuántica](B90-C15.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C17 — Costos](B90-C17.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C19 — Límites predictivos](B90-C19.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C21 — Fuentes físicas de entropía](B90-C21.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C22 — Generación por medición cuántica](B90-C22.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C23 — Sesgo de dispositivos](B90-C23.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C24 — Modelos de adversario para QRNG](B90-C24.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C25 — Extractores de aleatoriedad](B90-C25.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C26 — Entropía mínima](B90-C26.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C27 — Pruebas de salud de fuentes](B90-C27.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C28 — Certificación de QRNG](B90-C28.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C29 — Generadores híbridos](B90-C29.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C30 — Comparación con CSPRNG](B90-C30.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C31 — Costos de hardware](B90-C31.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C32 — Errores de medición](B90-C32.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C33 — Riesgo criptográfico por Shor](B90-C33.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C34 — Migración poscuántica y criptoagilidad](B90-C34.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C35 — Limitaciones de inferir futuros sorteos](B90-C35.md) | 📝 ficha (por desarrollar) | B86, B92 |
| [B90-C36 — Evaluación de afirmaciones comerciales](B90-C36.md) | 📝 ficha (por desarrollar) | B86, B92 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Ninguna clase de este bloque está desarrollada todavía; todas son fichas por desarrollar y lo que sigue es el temario revisado.

### B90-C01 — QRNG

La pregunta de esta clase es qué es exactamente un generador cuántico de números aleatorios y qué promete. Un QRNG es un dispositivo que obtiene bits a partir de un proceso físico cuyo resultado, según la teoría cuántica, no está fijado antes de medirlo. La idea central es que su imprevisibilidad no viene de nuestra ignorancia, sino de la naturaleza del proceso.

Un ejemplo breve: se envía un fotón contra un espejo semitransparente. Con igual probabilidad pasa o rebota, y un detector anota cero o uno según el camino. La teoría dice que el resultado es genuinamente probabilístico. Lo que la clase advierte es que eso describe el proceso ideal. El aparato real tiene detectores imperfectos, y cada imperfección puede introducir sesgo.

Lo que más cuesta es separar la promesa de la teoría de la garantía del dispositivo. Un QRNG no es mágico: es un instrumento que hay que caracterizar. La clase conecta con Entropía física, que mide cuánta imprevisibilidad hay de verdad, y con Certificación de QRNG, que estudia cómo se comprueba la promesa.

### B90-C03 — Entropía física

La pregunta es cuánta imprevisibilidad contiene una fuente real. La entropía es una medida de incertidumbre: cuantos más resultados igual de probables, mayor es. En un bit justo vale un bit; en un bit que sale uno el 70 % de las veces vale menos.

La idea central es que la entropía se mide sobre el modelo de la fuente, no sobre una tira concreta de bits. Una tira de bits aislada no «tiene» entropía; la tiene el proceso que la generó. Un ejemplo: un reloj que cuenta ciclos de un oscilador y se queda con el último bit de cada lectura puede recibir ruido de las fluctuaciones térmicas, pero también puede ser casi periódico y entonces aporta muy poco.

Cuesta aceptar que unos bits de aspecto perfecto pueden venir de una fuente de entropía casi nula. La clase conecta hacia atrás con el cálculo de probabilidades y hacia delante con Entropía mínima, que es la medida prudente, y con Fuentes físicas de entropía, que describe candidatos concretos.

### B90-C05 — Extractores

La pregunta es qué se hace con una fuente real, que tiene sesgo y correlaciones, para obtener bits casi perfectos. Un extractor es un procedimiento que toma muchos bits de calidad mediocre y entrega menos bits de mucha mejor calidad. Es como destilar: se parte de un líquido turbio y se obtiene una cantidad menor de líquido limpio.

El ejemplo clásico es el de von Neumann: se leen los bits de dos en dos, se descartan las parejas iguales y de cada pareja distinta se conserva el primer bit. Si los bits son independientes y con sesgo constante, el resultado es justo. El precio es que se pierden muchos bits. Más adelante se verá el cálculo con cifras.

Lo que cuesta es que los extractores prometen cosas solo bajo hipótesis. Si los bits no son independientes, el truco de von Neumann deja de ser fiable. La clase conecta con Extractores de aleatoriedad, su versión más general, y con Entropía mínima, que dice cuántos bits se pueden extraer como máximo.

### B90-C07 — Pruebas de calidad

La pregunta es cómo comprobar si una tira de bits parece aleatoria. Una prueba estadística calcula una cantidad a partir de los bits y la compara con lo que se esperaría de bits perfectos. Si la diferencia es demasiado grande para ser casualidad, la prueba se considera fallida.

Un ejemplo sencillo es la prueba de frecuencia. En mil bits se espera que la mitad, unos 500, sean unos. Si salen 520, la diferencia es pequeña y compatible con el azar. Si salen 550, es sospechosa. Más adelante se calcula con números reales.

Lo que más cuesta es entender que pasar las pruebas no demuestra aleatoriedad. Un generador determinista bien diseñado las pasa todas. Las pruebas detectan defectos, no certifican virtudes. La clase conecta con Pruebas de salud de fuentes, que vigilan la fuente en funcionamiento, y con Certificación de QRNG, donde las pruebas son solo una parte de un proceso más amplio.

### B90-C09 — Hardware

La pregunta es qué componentes físicos se usan realmente para generar aleatoriedad. Hay circuitos que amplifican ruido eléctrico, osciladores cuya fase fluctúa, detectores de fotones y chips dedicados que ya vienen en procesadores y teléfonos. La idea central es que todo hardware tiene una cadena: sensor, amplificador, convertidor y lógica.

Un ejemplo breve: un diodo polarizado produce una pequeña tensión fluctuante. Un amplificador la hace medible y un comparador la convierte en cero o uno según supere un umbral. Si el umbral está algo desplazado, uno de los dos valores sale más a menudo, y ya hay sesgo.

Cuesta recordar que el hardware envejece y que su temperatura, su alimentación y su entorno modifican el comportamiento. La clase conecta con Sesgo de dispositivos, que analiza esos defectos, y con Costos de hardware, que pone precio a la solución.

### B90-C11 — Simuladores

La pregunta es qué se puede aprender simulando un dispositivo en lugar de construirlo. Un simulador es un programa que imita el comportamiento de un sistema físico. En este tema permite estudiar cómo se comportaría un QRNG con ciertos defectos, probar extractores y entrenarse con pruebas de calidad sin comprar nada.

Un ejemplo: se simula una fuente cuyos bits valen uno con probabilidad 0,7 y se mide cuántos bits entrega el extractor de von Neumann. Eso permite comprobar una predicción teórica con números. La idea central es que una simulación vale lo que valen sus supuestos.

Lo que cuesta es distinguir una simulación de un resultado experimental. Un simulador clásico no genera aleatoriedad cuántica: usa un generador determinista que imita el aspecto del azar. Por eso sirve para comprender, nunca para certificar. La clase conecta con Mitigación de ruido y con Evaluación de afirmaciones comerciales, donde se exige distinguir qué es simulación y qué es medición.

### B90-C13 — Mitigación de ruido

La pregunta es qué se hace con el ruido que estropea los aparatos cuánticos. El ruido es cualquier perturbación que desvía el resultado de lo ideal. En un QRNG, un poco de ruido clásico puede mezclarse con la señal cuántica y hacer que parte de la entropía sea predecible para un observador atento.

La idea central es que mitigar no es eliminar. Se puede reducir el ruido con mejor diseño, con calibración y con corrección posterior, pero lo que queda hay que contarlo. Un ejemplo: si se sabe que una fracción de la señal procede de interferencia ambiental, esa fracción se descuenta de la entropía que se declara.

Cuesta el optimismo de declarar la entropía ideal cuando se mide la real. La clase conecta con Errores de medición, que los cuantifica, y con Extractores, porque el extractor se dimensiona según la entropía que queda tras restar el ruido.

### B90-C15 — Criptografía poscuántica

La pregunta es qué algoritmos de cifrado y firma resisten a un ordenador cuántico. La criptografía poscuántica es la que corre en ordenadores normales, pero está diseñada para que ni siquiera un ordenador cuántico grande la rompa con los algoritmos que hoy se conocen. No requiere hardware cuántico.

La idea central es cambiar los problemas matemáticos difíciles en los que se apoya la seguridad. Los sistemas actuales dependen de factorizar enteros grandes o de calcular logaritmos discretos. Los nuevos se apoyan en otros problemas, como los de retículos o los de funciones de resumen. Un ejemplo: NIST, el organismo de normas de Estados Unidos, ha publicado estándares poscuánticos; el detalle de nombres y fechas debe consultarse en la fuente original.

Cuesta distinguir entre criptografía poscuántica y criptografía cuántica. La clase conecta con Riesgo criptográfico por Shor, que explica la amenaza, y con Migración poscuántica y criptoagilidad, que explica cómo pasar de un mundo al otro.

### B90-C17 — Costos

La pregunta es cuánto cuesta cada opción y si compensa. El coste no es solo el precio del aparato. Incluye el diseño, la certificación, la integración con el software, el mantenimiento y el riesgo de depender de un proveedor. La idea central es comparar siempre con la alternativa clásica, que suele costar casi cero.

Un ejemplo de análisis: un sistema necesita mil claves al día. El generador del sistema operativo las produce sin coste adicional. Un módulo cuántico las produce también, pero añade una compra, una validación y una pieza más que puede fallar. La pregunta no es si el módulo es mejor, sino si reduce un riesgo concreto que justifique su precio.

Lo que cuesta es ver los costes ocultos. La clase conecta con Costos de hardware, que entra en detalle, y con Evaluación de afirmaciones comerciales, porque un coste no declarado es una de las señales de alarma más comunes.

### B90-C19 — Límites predictivos

La pregunta es qué se puede y qué no se puede predecir con inteligencia artificial o con computación cuántica. La respuesta firme es que un proceso genuinamente aleatorio no se predice, por muy potente que sea la máquina. Predecir exige estructura, y un sorteo justo no la tiene.

La idea central es separar dos casos. Si el generador es defectuoso o determinista y alguien conoce o deduce su estado, sí se puede predecir. Si el proceso es genuinamente aleatorio, no. Un ejemplo: en un sorteo de seis números entre cuarenta y nueve, la probabilidad de acertar la combinación es de uno entre 13.983.816, y ningún modelo de aprendizaje automático la mejora si las bolas son justas.

Cuesta resistir las historias de «patrones» que aparecen al mirar el pasado de un sorteo. La clase conecta con Limitaciones de inferir futuros sorteos, que profundiza, y con los bloques de estadística donde se explica el sesgo de ver patrones donde no los hay.

### B90-C21 — Fuentes físicas de entropía

La pregunta es qué fenómenos físicos sirven como fuente de imprevisibilidad. Los candidatos habituales son el ruido térmico de un circuito, las fluctuaciones de fase de osciladores, el tiempo de llegada de eventos, como los de una desintegración, y los resultados de medir fotones. La clase los compara con un mismo criterio: cuánta entropía aportan por lectura y cuánto cuesta aprovecharla.

La idea central es que cada fuente tiene un régimen de funcionamiento donde su entropía es estable y otro donde se degrada. Un ejemplo: un oscilador libre muestreado con otro reloj puede dar bits útiles, pero si ambos relojes se sincronizan sin querer, la fuente se vuelve predecible.

Cuesta aceptar que una misma fuente puede pasar de buena a mala sin avisar. Por eso la clase conecta con Pruebas de salud de fuentes, que la vigilan, y con Sesgo de dispositivos, donde se estudia cómo se degrada.

### B90-C22 — Generación por medición cuántica

La pregunta es cómo se convierte una medición cuántica en bits. El esquema básico prepara un sistema en un estado que, al medirse, da dos resultados igual de probables, y anota el resultado. La regla de la teoría que lo sustenta es que la medición da probabilidades, y esas probabilidades dependen del estado preparado.

La idea central es que la calidad de los bits depende de dos cosas: lo bien preparado que esté el estado y lo bien que mida el detector. Un ejemplo: si el estado preparado no está exactamente equilibrado, un resultado sale algo más que el otro y la entropía baja, aunque la física siga siendo cuántica.

Lo que más cuesta es entender que «cuántico» no implica «perfecto». El origen del azar puede ser genuino y los bits finales, defectuosos. La clase conecta con QRNG, de la que es la versión técnica, y con Modelos de adversario para QRNG, que decide cuánta confianza se puede tener en esa preparación.

### B90-C23 — Sesgo de dispositivos

La pregunta es cómo los defectos de un aparato desvían sus bits. El sesgo es una preferencia por un resultado. Puede venir de un umbral mal calibrado, de un detector más sensible que otro o de una deriva con la temperatura. A veces es una preferencia estable; a veces cambia con el tiempo.

La idea central es que el sesgo se mide y se acota, no se ignora. Un ejemplo con cifras: si un bit vale uno con probabilidad 0,51, la entropía mínima por bit baja de 1 a unos 0,971 bits. Parece poco, pero se acumula y condiciona cuánto hay que comprimir después.

Cuesta distinguir sesgo constante, que un extractor corrige bien, de correlación entre bits, que es más difícil. La clase conecta con Hardware, de donde nace, y con Entropía mínima y Extractores, que lo corrigen.

### B90-C24 — Modelos de adversario para QRNG

La pregunta es contra quién se supone que protege el generador. Un modelo de adversario describe qué sabe y qué puede hacer el enemigo. El enemigo ingenuo solo observa la salida. El enemigo fuerte conoce el diseño y quizá influye en el aparato. Otro enemigo, más sutil, es el fabricante.

La idea central es que la seguridad depende del modelo. Se distinguen tres niveles de confianza: aparatos de los que nos fiamos, aparatos de los que nos fiamos a medias y aparatos de los que no nos fiamos. Un ejemplo: si el aparato lo hizo alguien que podría haber dejado un secreto dentro, un generador que parece perfecto puede ser predecible para esa persona.

Cuesta aceptar que no existe una seguridad sin supuestos. La clase conecta con Certificación de QRNG, donde se verifica el modelo, y con la clase de Evaluación de afirmaciones comerciales, que exige saber qué modelo se promete.

### B90-C25 — Extractores de aleatoriedad

La pregunta es cómo se construye un extractor con garantías demostrables. Mientras la clase de Extractores presenta la idea, esta la formaliza. Un extractor con semilla es una función que combina los bits de la fuente con una pequeña cantidad de bits aleatorios públicos y entrega una salida cuya distancia a la perfección se puede acotar.

La idea central es el compromiso entre entrada, salida y error. Dada una cantidad de entropía mínima en la entrada, se puede extraer un número de bits que es esa entropía menos un margen que depende del error deseado. Un ejemplo con números: de 1.024 bits con entropía mínima de unos 527 se pueden sacar unos 399 bits con error de dos a la menos sesenta y cuatro.

Lo que más cuesta es fiarse de la entropía de entrada: si se sobrestima, la garantía se rompe en silencio. La clase conecta con Entropía mínima y con Generadores híbridos.

### B90-C26 — Entropía mínima

La pregunta es qué medida de entropía es la prudente para seguridad. La entropía de Shannon es un promedio y puede resultar optimista. La entropía mínima se fija en el resultado más probable: es menos el logaritmo de la probabilidad máxima. Mide lo difícil que es adivinar al primer intento.

La idea central es que, para un adversario que prueba la opción más probable, lo que importa es esa probabilidad máxima. Un ejemplo: un bit con probabilidad 0,7 de salir uno tiene entropía de Shannon de unos 0,881 bits, pero entropía mínima de unos 0,515. La segunda es la que dimensiona los extractores.

Cuesta ver por qué un promedio no basta. La clase conecta con Entropía física, que presenta la entropía, y con Extractores de aleatoriedad y Pruebas de salud, que usan la mínima como referencia.

### B90-C27 — Pruebas de salud de fuentes

La pregunta es cómo se vigila una fuente mientras funciona. Una prueba de salud es una comprobación continua y barata que detecta fallos graves, como una fuente que se queda pegada en un valor. No evalúa la entropía fina; detecta averías.

La idea central es que las pruebas de salud se diseñan para que, si la fuente funciona bien, casi nunca den falsas alarmas, y si falla de forma grosera, salten pronto. Un ejemplo: la prueba de repeticiones cuenta cuántas veces seguidas sale el mismo valor y alarma si pasa de un umbral que depende de la entropía declarada. Con una entropía de 0,5 bits por muestra y una tasa de falsas alarmas de dos a la menos veinte, el umbral es de 41 repeticiones, según la fórmula de la norma consultada.

Cuesta recordar que las pruebas de salud no sustituyen a una buena fuente. Conecta con Pruebas de calidad y con Certificación de QRNG.

### B90-C28 — Certificación de QRNG

La pregunta es quién y cómo garantiza que un QRNG hace lo que dice. La certificación es un proceso de evaluación independiente frente a un criterio publicado. Incluye revisar el diseño, medir la salida, auditar el software y documentar el modelo de adversario.

La idea central es que certificar no es probar con una batería de pruebas. Un certificado depende de una versión de producto, de un criterio y de una fecha. Un ejemplo: dos productos pueden pasar las mismas pruebas estadísticas y, sin embargo, uno tener una cadena de suministro auditada y el otro no.

Lo que cuesta es leer un certificado: ¿qué cubre?, ¿qué excluye?, ¿hasta cuándo vale? La clase conecta con Modelos de adversario y con Evaluación de afirmaciones comerciales. Los nombres de normas concretas deben verificarse en la fuente original.

### B90-C29 — Generadores híbridos

La pregunta es por qué mezclar varias fuentes en un solo generador. Un generador híbrido combina entropía física con un generador determinista criptográfico, y a veces combina varias fuentes físicas. La mezcla está pensada para que el fallo de una pieza no destruya al conjunto.

La idea central es que combinar es prudente si se hace con las reglas adecuadas. Un ejemplo numérico: si dos bits independientes tienen sesgo de 0,2 y de 0,1 respecto del equilibrio, su suma módulo dos tiene un sesgo de 0,04, menor que ambos. Mezclar bits independientes reduce el sesgo.

Cuesta aceptar que mezclar fuentes que no son independientes no ofrece esa garantía. La clase conecta con Comparación con CSPRNG y con Extractores de aleatoriedad.

### B90-C30 — Comparación con CSPRNG

La pregunta es si un QRNG mejora al generador criptográfico del sistema operativo. Un CSPRNG, generador pseudoaleatorio criptográficamente seguro, es un algoritmo que, a partir de una semilla impredecible, produce una secuencia que ningún adversario realista distingue del azar. Está en todos los sistemas.

La idea central es que la línea base es muy fuerte. Un ejemplo de análisis: si el CSPRNG está bien sembrado, su seguridad no mejora mezclando más entropía de calidad. Lo que sí puede aportar un QRNG es una fuente de semilla independiente y diversa, útil en equipos nuevos o con poco ruido propio, como dispositivos que arrancan sin historia.

Cuesta rechazar la intuición de que lo físico siempre supera a lo algorítmico. La clase conecta con Generadores híbridos y con Costos de hardware.

### B90-C31 — Costos de hardware

La pregunta es cuánto cuesta construir, integrar y mantener hardware aleatorio. La clase desglosa las partidas: componentes, diseño, validación, ciclo de vida, repuestos y la pieza invisible, que es el tiempo de ingeniería.

La idea central es calcular el coste total de propiedad y compararlo con el riesgo que se reduce. Un ejemplo ficticio y sencillo: si un módulo cuesta lo mismo que cien equipos corrientes, tiene sentido solo si la amenaza que cubre vale más. No se usan precios de mercado reales porque cambian y deben consultarse con proveedores.

Cuesta separar el precio de lista del coste real. La clase conecta con Costos, que da el marco general, y con Evaluación de afirmaciones comerciales.

### B90-C32 — Errores de medición

La pregunta es qué tipos de error afectan a las mediciones y cómo se propagan. Hay errores aleatorios, que se compensan al repetir, y sistemáticos, que empujan siempre en el mismo sentido y no se compensan. Hay además errores de calibración y de lectura.

La idea central es que cada error reduce la entropía utilizable. Un ejemplo: un detector que a veces dispara sin recibir fotón añade bits que no vienen del proceso cuántico; esa parte no se puede contar como aleatoriedad cuántica. La clase enseña a presupuestar el error.

Cuesta que el error sistemático pase desapercibido, porque las pruebas estadísticas suaves no lo ven. La clase conecta con Mitigación de ruido y con Sesgo de dispositivos.

### B90-C33 — Riesgo criptográfico por Shor

La pregunta es qué amenaza plantea el algoritmo de Shor. Es un algoritmo cuántico que, en una máquina grande y con corrección de errores, factoriza enteros y calcula logaritmos discretos en tiempo razonable. Eso rompería sistemas como RSA y los de curva elíptica que hoy protegen casi toda la comunicación.

La idea central es separar teoría y realidad. La teoría dice que el algoritmo funciona; la realidad es que hoy no existe una máquina con tamaño y fiabilidad suficientes. Por eso el riesgo es de futuro incierto, pero con un matiz: los datos que se capturan hoy pueden descifrarse mañana. A eso se le llama «recolectar ahora, descifrar después».

Cuesta no caer ni en el pánico ni en la despreocupación. La clase conecta con Criptografía poscuántica y con Migración poscuántica y criptoagilidad.

### B90-C34 — Migración poscuántica y criptoagilidad

La pregunta es cómo se pasa de los algoritmos actuales a los resistentes sin romper nada. La criptoagilidad es la capacidad de un sistema para cambiar de algoritmo criptográfico con poco esfuerzo. Una migración empieza por un inventario: dónde se usa cifrado, qué algoritmos y con qué vida útil de los datos.

La idea central es priorizar. Los datos que deben seguir secretos muchos años son los primeros. Un ejemplo de análisis: un historial médico que debe protegerse treinta años exige más urgencia que un código de acceso que caduca en cinco minutos. Una opción habitual es la transición híbrida, que combina un algoritmo clásico y uno poscuántico para que, si uno falla, el otro respalde.

Cuesta porque lo difícil no es el algoritmo, sino encontrar todos los lugares donde se usa. La clase conecta con Riesgo por Shor y con Costos.

### B90-C35 — Limitaciones de inferir futuros sorteos

La pregunta es si algún método, incluida la inteligencia artificial, puede inferir resultados futuros de un sorteo. Si el sorteo es justo y sus resultados son independientes, la respuesta es no. Lo que ocurrió antes no cambia la probabilidad de lo que ocurrirá.

La idea central es que un modelo puede ajustarse a cualquier historial, y que ajustarse al pasado no demuestra capacidad de predicción. Un ejemplo: un modelo con muchos parámetros puede «explicar» perfectamente cien sorteos pasados y fallar en el siguiente, porque se ha memorizado el ruido. La forma honesta de evaluarlo es comprobar si supera a la línea base, que aquí es acertar al azar.

Cuesta porque nuestra mente busca patrones. La clase conecta con Límites predictivos y con los bloques de estadística sobre sobreajuste.

### B90-C36 — Evaluación de afirmaciones comerciales

La pregunta es cómo leer críticamente lo que anuncia un fabricante. Una afirmación comercial es una frase de venta; no es un resultado verificado. La clase propone una lista de preguntas: ¿qué modelo de adversario?, ¿qué pruebas independientes?, ¿qué línea base?, ¿qué coste total?, ¿qué versión y qué fecha?

La idea central es separar cuatro niveles: teoría, simulación, experimento y marketing. Un ejemplo de análisis: una frase como «aleatoriedad perfecta garantizada por la física cuántica» mezcla teoría, que es válida en el caso ideal, con una garantía del producto, que exige evidencia. Sin evidencia, es solo marketing.

Cuesta porque las frases suenan técnicas. La clase conecta con todas las anteriores y cierra el bloque.

## Conceptos clave paso a paso

### Qué significa «aleatorio» y por qué hay grados

En el habla corriente, aleatorio es lo que no se puede prever. En este bloque se afina esa idea con una pregunta: ¿imposible de prever para quién? Una tira de bits puede ser impredecible para ti y predecible para quien conoce la semilla. Por eso se habla de grados. El primero es la apariencia: la tira pasa pruebas estadísticas. El segundo es la imprevisibilidad computacional: ningún adversario realista, con tiempo y recursos limitados, la distingue del azar. El tercero es la imprevisibilidad física: ni siquiera un adversario con recursos ilimitados puede adivinarla, porque el proceso no está decidido de antemano.

Un generador determinista bien sembrado alcanza el segundo grado. Un buen generador físico aspira al tercero. La diferencia importa sobre todo cuando se piensa en el largo plazo y en adversarios muy potentes. Para la mayoría de usos cotidianos, el segundo grado es más que suficiente.

### Entropía: medir la incertidumbre

La entropía de Shannon de una variable con resultados de probabilidades p₁, p₂, … se define como menos la suma de cada p por el logaritmo en base 2 de esa p. Cada p es la probabilidad de un resultado. El signo menos compensa que los logaritmos de números menores que uno son negativos. Para un bit justo, con dos resultados de probabilidad un medio, la entropía vale 1 bit. Para un bit que es uno con probabilidad 0,7, vale unos 0,881 bits.

La intuición es el número medio de preguntas de sí o no que hay que hacer para identificar el resultado. Con un bit justo hace falta una pregunta. Con uno sesgado, a veces te basta una suposición inteligente, y por eso el promedio baja.

### Entropía mínima: la medida prudente

La entropía mínima mira solo el caso más probable. Se define como menos el logaritmo en base 2 de la probabilidad máxima. Responde a esta pregunta: si un adversario apuesta siempre por lo más probable, ¿cuántos intentos necesita? Para el bit con probabilidad 0,7 la probabilidad máxima es 0,7 y la entropía mínima es unos 0,515 bits, menor que la de Shannon.

La relación es siempre la misma: la entropía mínima nunca supera a la de Shannon. Las normas de seguridad prefieren la mínima porque es conservadora. Si la fuente no es sesgada ni correlacionada, ambas coinciden.

### Extraer: concentrar lo bueno

Un extractor transforma entrada con entropía parcial en salida casi uniforme. El resultado fundamental, conocido como lema del resto del hash, dice que si se aplica una función de resumen elegida al azar de una familia adecuada a una entrada con entropía mínima k, se pueden obtener aproximadamente k menos dos veces el logaritmo de uno partido por el error bits casi perfectos. Aquí k es la entropía mínima total de la entrada, y el error mide cuán lejos queda la salida de ser perfecta.

La lección práctica es la contabilidad: nunca se extraen más bits que la entropía disponible. Pedir más no da bits de más, da bits predecibles que parecen buenos.

### Probar sin demostrar

Una prueba estadística pregunta: si estos bits fueran perfectos, ¿cuán raro sería lo que observo? Si es muy raro, algo falla. Si no lo es, no se concluye que todo esté bien; se concluye que esta prueba no vio nada. Un generador puede pasar pruebas por buen diseño, no por ser aleatorio de verdad. Es el mismo razonamiento por el que un examen aprobado no prueba que sepas toda la asignatura.

Por eso se usan tres capas distintas. Las pruebas de calidad miran las muestras. Las pruebas de salud vigilan la fuente en marcha. La certificación revisa el diseño y el modelo. Ninguna basta sola.

### El papel del modelo de adversario

Una garantía de seguridad siempre dice «frente a este enemigo, con estos supuestos». Si el enemigo solo ve la salida, basta con que la salida parezca perfecta. Si el enemigo ha tocado el aparato, hace falta otra cosa: verificar el comportamiento sin fiarse del interior. Existe una familia de técnicas, llamadas independientes del dispositivo, que usan correlaciones imposibles de explicar sin física cuántica para certificar la aleatoriedad sin confiar en el aparato. Se han demostrado en laboratorio con grandes dificultades, y sus tasas de generación son muy bajas comparadas con las de un generador ordinario. Es un ejemplo de resultado experimental real, pero lejos de una solución comercial barata.

### Amenaza cuántica a la criptografía

Dos algoritmos cuánticos importan. El de Shor ataca los problemas de factorización y logaritmo discreto: con una máquina suficiente, los rompe de forma drástica, y por eso preocupa a RSA y a la criptografía de curva elíptica. El de Grover ataca la búsqueda por fuerza bruta con una aceleración cuadrática, es decir, reduce a la raíz cuadrada el número de pasos. Una clave de 128 bits, con 2¹²⁸ posibilidades, requeriría del orden de 2⁶⁴ pasos con Grover en un análisis simplificado. Duplicar el tamaño de clave compensa ese efecto en cifrado simétrico.

Esa asimetría explica la estrategia. Contra Shor no basta con alargar claves: hay que cambiar de algoritmo. Contra Grover, basta con claves más largas. Estos órdenes de magnitud son análisis teóricos simplificados; el coste real de ejecutar el ataque depende de factores de ingeniería que deben consultarse en la literatura.

### Distinguir cuatro niveles de evidencia

Para cualquier frase sobre tecnología cuántica, pregúntate en qué nivel está. La teoría es un resultado matemático o físico bajo supuestos. La simulación es un cálculo en un ordenador que imita el sistema. El experimento es una medición en un aparato real, con sus errores. La afirmación comercial es una frase de venta. Un buen lector pide que cada afirmación diga en qué nivel está, y desconfía cuando se salta de uno a otro sin avisar.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado con código antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: entropía de Shannon frente a entropía mínima

Una fuente defectuosa entrega bits que valen uno con probabilidad 0,7 y cero con probabilidad 0,3. ¿Cuánta entropía tiene cada bit?

Paso 1: la entropía de Shannon es menos la suma de cada probabilidad por su logaritmo en base 2. Con 0,7 el logaritmo es unos menos 0,5146 y con 0,3 es unos menos 1,7370. Paso 2: se multiplican y se suman: 0,7 por 0,5146 más 0,3 por 1,7370 da 0,3602 más 0,5211, es decir, unos 0,881 bits.

Paso 3: la entropía mínima es menos el logaritmo de la probabilidad máxima, 0,7, que da 0,5146 bits. La conclusión es que, para un adversario prudente, cada bit de esta fuente vale poco más de medio bit, no 0,881 y mucho menos 1. Si diseñaras un extractor con la cifra de Shannon, sobrestimarías la entropía en más de un 70 %. Comprobación con Python:

```python
from math import log2
p = 0.7
shannon = -(p*log2(p) + (1-p)*log2(1-p))
minima = -log2(max(p, 1-p))
print(round(shannon, 4), round(minima, 4))
```

La salida es 0.8813 y 0.5146.

### Ejemplo 2: el extractor de von Neumann con una moneda trucada

Con la misma fuente, de probabilidad 0,7 de uno, aplicamos la regla de von Neumann. Se leen los bits de dos en dos. Si la pareja es 01 o 10, se conserva el primer bit; si es 00 o 11, se descarta.

Paso 1: la probabilidad de que una pareja sea 01 es 0,3 por 0,7 y la de 10 es 0,7 por 0,3. Ambas valen 0,21. Por eso, dentro de las parejas que se conservan, el cero y el uno salen igual de a menudo. Paso 2: la probabilidad de conservar una pareja es 0,21 más 0,21, es decir, 0,42. Paso 3: de mil bits hay 500 parejas, así que se esperan 500 por 0,42, unos 210 bits de salida. El rendimiento es del 21 % de los bits de entrada.

Se simuló la regla con una semilla fija sobre 200 bloques de mil bits. En promedio salieron 209,3 bits por bloque y la proporción de unos fue 0,5005. La teoría y la simulación coinciden, con la salvedad de que la simulación usa un generador clásico: sirve para comprobar el cálculo, no para certificar nada físico.

```python
import random
random.seed(7)
p = 0.7
def vn(bits):
    return [a for a, b in zip(bits[::2], bits[1::2]) if a != b]
tot = ones = 0
for _ in range(200):
    b = [1 if random.random() < p else 0 for _ in range(1000)]
    o = vn(b); tot += len(o); ones += sum(o)
print(tot/200, ones/tot)
```

Una advertencia: este truco solo vale si los bits son independientes entre sí. Si hay correlación, la salida no es fiable.

### Ejemplo 3: cuántos bits se pueden extraer

Se toman 1.024 bits de la fuente anterior. Su entropía mínima por bit es 0,5146, así que la entropía mínima total es 1.024 por 0,5146, unos 526,9 bits. Se exige un error de dos a la menos sesenta y cuatro, lo que cuesta dos veces 64, es decir, 128 bits de margen.

Paso 1: entropía total, 526,9. Paso 2: margen, 128. Paso 3: bits extraíbles, 526,9 menos 128, unos 398,9, que se redondea hacia abajo a 398. Se pasa de 1.024 bits sesgados a unos 398 bits casi perfectos. Parece un gran sacrificio, pero es el precio de la garantía. Pedir 512 bits habría dado una salida que parece buena y no lo es.

```python
from math import log2
k = 1024 * -log2(0.7)
print(round(k, 1), int(k - 128))
```

La salida es 526.9 y 398.

### Ejemplo 4: una prueba de frecuencia

Se reciben 1.000 bits y 520 son unos. ¿Es sospechoso? El estadístico de la prueba de frecuencia es el valor absoluto de la diferencia entre unos y ceros, dividido entre la raíz del número de bits. Aquí hay 520 unos y 480 ceros: la diferencia es 40 y la raíz de 1.000 es 31,62, así que el estadístico vale 1,265.

El valor p se obtiene con la función de error complementaria evaluada en el estadístico dividido entre la raíz de 2. Da 0,206. Esto significa que, con bits perfectos, una desviación así o mayor aparece algo más de una de cada cinco veces. No es sospechoso. Si hubieran salido 550 unos, el estadístico sería 3,162 y el valor p unos 0,0016, es decir, una de cada 640 tiradas perfectas aproximadamente, algo claramente raro.

```python
from math import sqrt, erfc
for ones in (520, 550):
    s = abs(2*ones - 1000) / sqrt(1000)
    print(ones, round(s, 3), round(erfc(s/sqrt(2)), 4))
```

La salida es 1.265 con 0.2059 y 3.162 con 0.0016. Un valor p pequeño no dice qué falla, solo que algo no cuadra. Y pasar la prueba no prueba aleatoriedad.

### Ejemplo 5: mezclar fuentes independientes

Dos fuentes independientes entregan un bit cada una. La primera da un uno con probabilidad 0,7 y la segunda con probabilidad 0,6. Se calcula el bit combinado como suma módulo dos, que vale uno cuando los bits son distintos.

Paso 1: la probabilidad de que sean distintos es 0,7 por 0,4 más 0,6 por 0,3, es decir, 0,28 más 0,18, o sea 0,46. Paso 2: el sesgo respecto de 0,5 era de 0,2 y de 0,1 en las fuentes, y ahora es de 0,04. Coincide con la regla de que los sesgos se multiplican, dos veces el producto de ambos. Con una fuente perfecta en la mezcla, el resultado es exactamente 0,5.

La lección es doble. Mezclar fuentes independientes mejora el sesgo. Pero si las dos fuentes comparten una causa, por ejemplo la misma alimentación eléctrica, la independencia se pierde y la mejora desaparece. La comprobación con Python da 0,46.

```python
def xor(a, b): return a*(1-b) + b*(1-a)
print(round(xor(0.7, 0.6), 2), xor(0.7, 0.5))
```

### Ejemplo 6: ¿puede un modelo mejorar un sorteo justo?

Se considera un sorteo de seis números entre cuarenta y nueve. El número de combinaciones posibles es el número combinatorio de 49 sobre 6, que vale 13.983.816. Si las bolas son justas, la probabilidad de acertar la combinación completa con una elección cualquiera es 1 entre 13.983.816, unos 7,15 por cada cien millones.

Supón que alguien afirma que su modelo de aprendizaje automático eleva esa probabilidad. La evaluación honesta tiene tres pasos. Primero, la línea base: acertar al azar vale lo anterior. Segundo, una prueba fuera de muestra: el modelo se entrena con sorteos antiguos y se mide en sorteos nuevos que no ha visto. Tercero, un tamaño de muestra razonable. Con una probabilidad de acierto de siete en cien millones, hacen falta millones de sorteos para detectar siquiera una pequeña mejora, y no existen tantos.

La conclusión es que un historial corto nunca puede avalar una capacidad de predicción sobre un proceso genuinamente aleatorio. La comprobación con Python da 13983816 combinaciones y una probabilidad de 7,15 por 10 elevado a menos 8.

```python
from math import comb
n = comb(49, 6)
print(n, 1/n)
```

### Ejemplo 7: umbral de una prueba de salud

La prueba de repeticiones alarma cuando un mismo valor aparece muchas veces seguidas. Se fija una tasa de falsas alarmas de dos a la menos veinte, que es aproximadamente una cada millón de comprobaciones. Si la fuente declara H bits de entropía por muestra, el umbral es 1 más el techo de veinte dividido entre H.

Con H igual a 0,5, veinte entre 0,5 es 40 y el umbral es 41. Con H igual a 1, es 21. El mensaje es que una fuente con menos entropía declarada tolera series más largas de repeticiones antes de alarmar. La fórmula procede de la norma de pruebas de salud de entropía citada en las referencias; conviene confirmarla en el texto vigente.

```python
from math import ceil
for H in (0.5, 1.0):
    print(H, 1 + ceil(20 / H))
```

La salida es 41 y 21.

### Ejemplo 8: Grover y el tamaño de clave

Una clave simétrica de 128 bits tiene 2¹²⁸ valores posibles, un número de 39 cifras. La búsqueda exhaustiva clásica necesita en el peor caso todos ellos. El algoritmo de Grover, en un análisis simplificado, necesita del orden de la raíz cuadrada, 2⁶⁴, que es 18.446.744.073.709.551.616.

La conclusión práctica es que una clave de 128 bits se queda con un margen equivalente a 64 bits frente a un atacante cuántico ideal, y una de 256 bits se queda con 128. Esta es una cota teórica sencilla. No dice cuánto costaría de verdad ejecutar tantos pasos en una máquina real, y es probable que la dificultad de ingeniería sea enorme; ese dato debe buscarse en estudios específicos.

```python
print(2**64, 2**128)
```

## Errores frecuentes y malentendidos

El primer error es creer que «cuántico» significa «perfecto». El origen del azar puede ser genuino y la salida del aparato, defectuosa. La teoría describe un proceso ideal; el dispositivo real tiene detectores con imperfecciones, ruido y deriva.

El segundo error es confundir la apariencia con la imprevisibilidad. Un generador determinista pasa pruebas estadísticas y, aun así, es totalmente predecible para quien conoce su estado. Pasar pruebas es necesario, no suficiente.

El tercero es usar la entropía de Shannon cuando se necesita la mínima. Para seguridad importa el peor caso razonable, no el promedio. Sobrestimar la entropía lleva a extraer bits de más.

El cuarto es creer que un extractor «crea» aleatoriedad. No la crea: la concentra. Si la entrada tiene poca entropía, la salida tendrá poca, por mucho que el extractor sea elegante. Es una cuestión de contabilidad.

El quinto es mezclar fuentes sin comprobar su independencia. La mezcla ayuda cuando las fuentes son independientes, y no ayuda cuando comparten una causa común.

El sexto es no mirar la línea base. Un generador criptográfico bien sembrado ya es seguro frente a adversarios realistas. Comprar hardware cuántico sin preguntar qué riesgo concreto reduce es gastar sin criterio.

El séptimo es confundir criptografía cuántica con criptografía poscuántica. La primera usa fenómenos cuánticos para proteger información y requiere equipos especiales. La segunda usa algoritmos que corren en ordenadores corrientes. Se habla mucho de ambas con la misma palabra y son cosas distintas.

El octavo es dar por hecha una fecha. Nadie puede asegurar cuándo existirá un ordenador cuántico capaz de romper el cifrado actual. Tanto el pánico como la calma absoluta se apoyan en una fecha inventada. Lo razonable es gestionar el riesgo, sobre todo para datos que deben seguir secretos muchos años.

El noveno es creer que la inteligencia artificial puede adivinar un sorteo justo. Un modelo se ajusta al pasado, y ajustarse no equivale a predecir. En un proceso independiente y equilibrado no hay estructura que aprender.

El décimo es tragarse el resultado experimental de laboratorio como si fuera un producto. Que algo se haya demostrado una vez, en condiciones controladas, no significa que esté disponible, barato ni fiable en el mundo real.

El undécimo es olvidar el factor humano. Un excelente generador queda inutilizado si la semilla se registra en un fichero accesible, si se reutiliza o si se sustituye por una de prueba olvidada en producción.

## Glosario bilingüe

- **Aleatoriedad / randomness**: ausencia de patrón explotable; depende siempre del adversario y del modelo.
- **QRNG / quantum random number generator**: generador de números aleatorios basado en un proceso cuántico.
- **TRNG / true random number generator**: generador que toma su imprevisibilidad de un fenómeno físico.
- **PRNG / pseudorandom number generator**: generador determinista que parte de una semilla.
- **CSPRNG / cryptographically secure PRNG**: generador determinista cuya salida ningún adversario realista distingue del azar.
- **Semilla / seed**: valor inicial secreto de un generador determinista.
- **Entropía / entropy**: medida de la incertidumbre de una variable.
- **Entropía mínima / min-entropy**: menos el logaritmo de la probabilidad del resultado más probable.
- **Extractor / randomness extractor**: procedimiento que convierte una fuente débil en bits casi uniformes.
- **Sesgo / bias**: preferencia sistemática por un resultado.
- **Prueba de salud / health test**: comprobación continua que detecta averías de la fuente.
- **Modelo de adversario / adversary model**: descripción de lo que sabe y puede hacer el enemigo.
- **Independiente del dispositivo / device-independent**: certificación que no se fía del interior del aparato.
- **Algoritmo de Shor / Shor's algorithm**: algoritmo cuántico para factorizar y calcular logaritmos discretos.
- **Algoritmo de Grover / Grover's algorithm**: algoritmo cuántico de búsqueda con aceleración cuadrática.
- **Criptografía poscuántica / post-quantum cryptography**: algoritmos clásicos pensados para resistir a ordenadores cuánticos.
- **Criptoagilidad / crypto-agility**: capacidad de cambiar de algoritmo criptográfico con poco esfuerzo.
- **Línea base / baseline**: alternativa sencilla contra la que se compara una propuesta.
- **Valor p / p-value**: probabilidad de ver algo tan extremo si la hipótesis fuera cierta.
- **Recolectar ahora, descifrar después / harvest now, decrypt later**: capturar datos cifrados hoy para descifrarlos cuando haya capacidad.

## Al terminar podrás

- Explicar con tus palabras la diferencia entre aleatoriedad aparente, computacional y física.
- Calcular la entropía de Shannon y la mínima de una fuente sencilla, e interpretar por qué difieren.
- Describir el principio de un QRNG y señalar al menos tres defectos reales que pueden estropearlo.
- Aplicar el extractor de von Neumann y estimar cuántos bits entrega.
- Dimensionar cuántos bits se pueden extraer de una fuente con una entropía mínima dada.
- Realizar e interpretar una prueba de frecuencia, sabiendo qué prueba y qué no prueba.
- Explicar para qué sirven las pruebas de salud y qué hace saltar a la de repeticiones.
- Describir qué modelos de adversario existen y por qué cambian la seguridad.
- Comparar un QRNG con un CSPRNG y argumentar cuándo aporta valor.
- Distinguir la amenaza de Shor de la de Grover y la respuesta adecuada a cada una.
- Planificar los primeros pasos de una migración poscuántica con criptoagilidad.
- Evaluar críticamente una afirmación comercial, separando teoría, simulación, experimento y marketing.
- Defender, con la probabilidad en la mano, por qué ni la inteligencia artificial ni la computación cuántica adivinan un sorteo justo.

## El hilo entre las clases

Las veintiséis clases cuentan una sola historia en tres actos. El primer acto es el de la materia prima: de dónde sale la imprevisibilidad. Ahí están QRNG, Entropía física, Fuentes físicas de entropía, Generación por medición cuántica y Hardware. El segundo acto es el del refinado: cómo se mide, se limpia y se vigila lo que se obtiene. Ahí están Sesgo de dispositivos, Errores de medición, Mitigación de ruido, Entropía mínima, Extractores, Pruebas de calidad y Pruebas de salud. El tercer acto es el del juicio: qué merece confianza y qué no. Ahí están Modelos de adversario, Certificación, Generadores híbridos, la comparación con CSPRNG, los costos y la evaluación de afirmaciones comerciales.

Entre medias corre un segundo hilo, el de la amenaza cuántica. Riesgo criptográfico por Shor, Criptografía poscuántica y Migración con criptoagilidad responden a otra pregunta: qué hacer con lo que ya está protegido hoy. Y un tercer hilo, el de los límites predictivos, recuerda que ninguna de estas técnicas sirve para adivinar un azar genuino.

Los tres hilos se anudan en la última clase. Evaluar una afirmación comercial exige usar todo lo anterior: conocer la fuente, saber medir la entropía, entender el extractor, preguntar por el modelo de adversario, comparar con la línea base y poner precio. Por eso conviene estudiar el bloque en orden y no saltarse la fase uno.

Hay conexiones hacia fuera del bloque. Con [B86](../B86/README.md), porque la física de la medición sostiene el primer acto. Con [B92](../B92/README.md), porque la noción de adversario y de seguridad computacional sostiene el tercero. Y con los bloques de probabilidad y estadística, porque la entropía, la independencia y las pruebas de hipótesis son su lenguaje común.

## Debates abiertos y límites

El primer debate es práctico: ¿vale la pena un QRNG frente a un buen CSPRNG? Hay quien sostiene que una fuente física independiente añade resiliencia, sobre todo en dispositivos con poco ruido propio. Otros sostienen que el coste y la complejidad extra no se justifican cuando el sistema operativo ya ofrece una base sólida. La respuesta depende del caso concreto, y la línea base es el punto de partida del argumento.

El segundo debate es de fondo: ¿hasta qué punto se puede certificar la aleatoriedad cuántica sin confiar en el aparato? Las técnicas independientes del dispositivo prometen mucho, pero exigen condiciones experimentales exigentes y rinden muy pocos bits. Siguen siendo, por ahora, un campo de investigación y no una receta de producto.

El tercer debate es de calendario: ¿cuándo habrá ordenadores cuánticos capaces de romper el cifrado actual? No hay consenso firme y las estimaciones cambian con cada avance. Por eso la discusión sensata no gira en torno a una fecha, sino en torno a la vida útil de los datos y al coste de migrar.

El cuarto debate es de ingeniería: ¿conviene una transición híbrida, que combine un algoritmo clásico y uno poscuántico, o un cambio directo? La híbrida añade complejidad y protege frente al fallo de uno de los dos. El cambio directo es más simple y apuesta por la madurez del nuevo. Distintas organizaciones eligen distinto.

El quinto debate es epistemológico: ¿qué es «verdaderamente» aleatorio? La teoría cuántica estándar dice que ciertos resultados no están determinados de antemano, pero existen interpretaciones que no lo asumen. Para efectos prácticos, lo que importa es la imprevisibilidad frente al adversario, y esa se puede acotar con modelos concretos.

Y los límites de este documento. Es una guía de estudio, no un manual de implementación ni un asesoramiento de seguridad. No incluye procedimientos para generar claves reales ni recomendaciones de producto. Las normas citadas deben consultarse en su texto vigente, y los datos concretos de tamaños de clave, estándares o plazos requieren verificación con fuente primaria. Tampoco ofrece, ni puede ofrecer, métodos para acertar sorteos: no existen para procesos genuinamente aleatorios.

## Cómo estudiar el bloque

Empieza por el primer acto: lee las clases de QRNG, Entropía física y Hardware con una pregunta en la cabeza, ¿de dónde viene el azar y quién me asegura que es azar? Haz después los cálculos de entropía a mano, con una moneda trucada imaginaria, y verifica con el código del ejemplo 1. Tu objetivo es que la diferencia entre entropía de Shannon y mínima deje de ser abstracta.

Sigue con el segundo acto y construye un pequeño cuaderno de experimentos. Simula una fuente con sesgo, aplica el extractor de von Neumann y mide el rendimiento. Después prueba una fuente con correlación, por ejemplo una cuyo siguiente bit repite el anterior con probabilidad 0,8, y observa cómo se rompe la garantía. Ese contraste enseña más que cualquier explicación.

Dedica una sesión entera a las pruebas. Genera bits con un generador determinista y comprueba que pasan la prueba de frecuencia. Luego genera bits con un defecto sutil y observa qué pruebas lo detectan y cuáles no. La moraleja es que cada prueba ve un tipo de defecto.

Para el tercer acto, practica la lectura crítica. Busca descripciones comerciales de generadores o de «seguridad cuántica» y rellena una tabla con cuatro columnas: afirmación, nivel de evidencia, modelo de adversario y línea base. Si no puedes rellenar una celda, esa es una pregunta para el fabricante. Hazlo con ejemplos reales, pero sin copiar textos ajenos.

Para la parte poscuántica, haz un inventario ficticio: lista diez usos de cifrado de una organización imaginaria, anota cuántos años debe mantenerse secreto cada dato y ordena por urgencia. Es el ejercicio central de una migración y no requiere saber ninguna matemática nueva.

Espacia el estudio. Una sesión larga rinde menos que tres cortas en días distintos. Al final de cada sesión escribe, sin mirar, tres frases con lo que recuerdas, y compáralas después con el texto. Esa recuperación activa fija mucho mejor que releer.

Por último, usa la autoevaluación del bloque como diagnóstico, no como nota. Contesta primero a mano. Si fallas una pregunta, vuelve a la clase correspondiente, no a la respuesta. Y recuerda que ninguna clase se considera completa sin una revisión humana independiente.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veintiséis clases en su secuencia. Has contestado la autoevaluación y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los ocho ejemplos guiados de este documento y justificar cada paso.

Como prueba final, intenta lo siguiente sin mirar. Calcula la entropía de Shannon y la mínima de una fuente con probabilidad 0,8. Aplica el extractor de von Neumann y estima el rendimiento. Dimensiona cuántos bits puedes extraer de mil bits con un error dado. Haz una prueba de frecuencia sobre unos datos que te dé alguien. Explica la diferencia entre Shor y Grover. Y redacta, en cinco líneas, la evaluación crítica de una frase comercial inventada que prometa «aleatoriedad perfecta a prueba del futuro». Si lo logras con calma y con tus propias palabras, el bloque está cerrado.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: ninguna de las veintiséis está desarrollada todavía, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Von Neumann, J., «Various techniques used in connection with random digits» (1951): origen del truco para obtener bits justos a partir de una moneda sesgada. Consulta en línea no verificada de la edición concreta.
- Shor, P. W., artículo de 1994 sobre algoritmos cuánticos para factorizar y para el logaritmo discreto. Consulta en línea no verificada de los datos de publicación.
- Grover, L. K., artículo de 1996 sobre un algoritmo cuántico rápido de búsqueda en bases de datos. Consulta en línea no verificada.
- Impagliazzo, R., Levin, L. y Luby, M., trabajo de 1989 sobre generación pseudoaleatoria a partir de funciones unidireccionales, origen del lema del resto del hash. Consulta en línea no verificada.
- NIST, serie de publicaciones especiales 800-90 (A, B y C) sobre generadores de bits aleatorios y fuentes de entropía, y suite estadística 800-22. Consulta en línea no verificada de las ediciones vigentes.
- Pironio, S. y otros, «Random numbers certified by Bell's theorem», Nature, 2010: demostración experimental de aleatoriedad certificada independiente del dispositivo. Consulta en línea no verificada.
- Nielsen, M. y Chuang, I., *Quantum Computation and Quantum Information*: texto de referencia general sobre computación cuántica. Consulta en línea no verificada de la edición.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B89 IA cuántica](../B89/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B91 Seguridad informática →](../B91/README.md)**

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
