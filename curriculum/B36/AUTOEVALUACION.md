<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B36

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1801 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1801-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B35 Información y problemas inversos](../B35/README.md) · [↩ Volver a la guía del bloque B36](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B37 Matemáticos de loterías →](../B37/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B36](../../assets/diagramas/paginas/curriculum_b36_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora cuando se pueda, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los casos son ficticios o clásicos y ninguno es una recomendación de apuesta. Las preguntas de método histórico piden separar texto de época y relato moderno.

### Pregunta 1

A un jugador le faltan 2 victorias y a otro 3, con partidas equiprobables. ¿Qué probabilidad tiene el primero de ganar?

**Respuesta**: como máximo hacen falta 4 partidas más, con 16 secuencias igual de probables. El primero gana si logra al menos 2 de las 4: hay 6 secuencias con 2, 4 con 3 y 1 con 4, que suman 11. La probabilidad es 11/16. Verificación: el cálculo recursivo con `Fraction` da 11/16.

### Pregunta 2

Con un bote ficticio de 64 y el reparto de la pregunta anterior, ¿cuánto recibe cada jugador? ¿Por qué no es justo repartir por lo ganado hasta el momento?

**Respuesta**: el primero recibe 64 por 11/16, que es 44, y el segundo 20. Repartir por lo ganado ignora cuánto falta a cada uno, y eso determina sus opciones de ganar. Dos jugadores con la misma ventaja pasada pueden tener opciones muy distintas según lo corto o largo que sea el juego. Verificación: `64*F(11,16)` da 44 y el resto es 20.

### Pregunta 3

Usa el método recursivo para hallar la probabilidad de A cuando le falta 1 victoria y a B le faltan 2.

**Respuesta**: sea P(1, 2). La siguiente partida la gana A con probabilidad un medio y entonces A gana el bote. Si la gana B, el estado pasa a P(1, 1) que vale un medio. Entonces P(1, 2) = 1/2 por 1 más 1/2 por 1/2, que es 3/4. Verificación: el programa de recursión devuelve 3/4.

### Pregunta 4

¿Cuál es la esperanza de una situación que da 3 con probabilidad un medio y 7 con probabilidad un medio? ¿Y la de un dado equilibrado? ¿Es la esperanza del dado un resultado posible?

**Respuesta**: la primera es 1/2 por 3 más 1/2 por 7, que es 5. La del dado es la suma de 1 a 6 dividida por 6, o 7/2, que es 3,5. No es un resultado posible: ninguna cara vale 3,5. La esperanza es un centro de gravedad de los resultados, no un desenlace. Verificación: `sum(F(k,6) for k in range(1,7))` da 7/2.

### Pregunta 5

Con una moneda justa, ¿qué probabilidad hay de que la frecuencia de caras quede a no más de 0,05 de un medio en 10, en 100 y en 1000 lanzamientos? ¿Qué ilustra la tendencia?

**Respuesta**: en 10 lanzamientos solo vale exactamente 5 caras, con probabilidad 0,2461. En 100 valen de 45 a 55 caras y da 0,7287. En 1000 da 0,9986. Ilustra la ley de los grandes números: la proporción se concentra alrededor de la probabilidad al crecer los ensayos. Verificación: suma de probabilidades binomiales con `comb`.

### Pregunta 6

Tras seis caras seguidas en una moneda justa, ¿es más probable una cruz en el siguiente lanzamiento? Explica con la ley de los grandes números.

**Respuesta**: no. Los lanzamientos son independientes y la probabilidad de cruz sigue siendo un medio. La ley de los grandes números habla de la proporción a largo plazo, que se estabiliza porque los nuevos ensayos diluyen el peso de la racha, no porque la moneda «compense». Pensar lo contrario es la falacia del jugador.

### Pregunta 7

En 100 lanzamientos de una moneda justa, calcula con la aproximación normal sin corrección y con corrección la probabilidad de entre 45 y 55 caras. Compara con el valor exacto.

**Respuesta**: el promedio es 50 y la desviación típica es 5. Sin corrección, el área entre 45 y 55 estandarizados es entre menos 1 y 1, que da 0,6827. Con corrección, de 44,5 a 55,5, entre menos 1,1 y 1,1, da 0,7287. El valor exacto es 0,7287. La corrección de continuidad reduce el error de casi cinco centésimas a menos de una diezmilésima. Verificación: `erf` y suma de `comb`.

### Pregunta 8

Una condición afecta a 1 de cada 100 personas. Una prueba da positivo en el 90 % de quienes la tienen y en el 5 % de quienes no. ¿Qué probabilidad hay de tener la condición tras un positivo?

**Respuesta**: con 10000 personas, tienen la condición 100 y dan positivo 90. No la tienen 9900 y dan positivo 495. Los positivos son 585, de los cuales 90 la tienen: 90/585 = 2/13, o 0,1538. Es mucho menor que el 90 % porque la condición es rara y los falsos positivos de la mayoría sana pesan más. Verificación: la fracción exacta da 2/13.

### Pregunta 9

Con la regla de sucesión de Laplace, ¿qué estimación da para el siguiente ensayo tras 7 éxitos en 10 ensayos? ¿Y tras 5 ensayos sin éxito? ¿Qué supuesto esconde?

**Respuesta**: la regla da (éxitos + 1) entre (ensayos + 2). Con 7 en 10 sale 8/12, o 2/3. Con 0 en 5 sale 1/7. Esconde una probabilidad inicial uniforme sobre la probabilidad de éxito, que es una elección y no un hecho. Con otra elección los números cambiarían, aunque con muchos datos se acercarían.

### Pregunta 10

Una persona con riqueza 100 recibe una apuesta justa: ganar o perder 50 con probabilidad un medio. Con utilidad logarítmica, ¿le conviene aceptarla? ¿Cuál es su equivalente cierto?

**Respuesta**: la utilidad de no apostar es el logaritmo natural de 100, 4,6052. La utilidad esperada de apostar es 0,5 ln 150 + 0,5 ln 50 = 4,4613, menor. No le conviene según ese modelo. El equivalente cierto es e elevado a 4,4613, que es 86,60. Es una conclusión del modelo, no una ley. Verificación: `exp(0.5*log(150)+0.5*log(50))`.

### Pregunta 11

En el modelo del tiempo con dos estados, si hoy llueve, ¿qué probabilidad hay de que mañana, pasado y dentro de tres días esté seco? Tomando seco → seco 0,9 y lluvia → seco 0,5.

**Respuesta**: día 1: 0,5. Día 2: 0,9 por 0,5 más 0,5 por 0,5 da 0,70. Día 3: 0,9 por 0,70 más 0,5 por 0,30 da 0,78. Las probabilidades se acercan a 5/6. Verificación: iterar la transición cinco veces da 0,5, 0,7, 0,78, 0,812 y 0,8248.

### Pregunta 12

En ese mismo modelo, ¿qué error se comete si se calcula la probabilidad de dos días lluviosos seguidos suponiendo independencia?

**Respuesta**: en estado estable, la probabilidad de lluvia es 1/6. La probabilidad conjunta real es 1/6 por 0,5, o 1/12. Con independencia saldría 1/6 por 1/6, o 1/36. El error subestima la probabilidad en un factor de tres. Ignorar la dependencia puede cambiar mucho una conclusión.

### Pregunta 13

Con una tabla ficticia en la que de 800 personas vivas a los 40 quedan 500 a los 60, ¿cuál es la probabilidad de supervivencia en ese tramo? Si una póliza de un año paga 1000 con probabilidad 0,02, ¿cuál es la prima pura y su valor actual al 5 %?

**Respuesta**: la supervivencia es 500/800 = 0,625. La prima pura es 1000 por 0,02 = 20. Su valor actual descontando un año al 5 % es 20/1,05 = 19,05. Una prima real añade costes y márgenes, y depende de datos vigentes. Verificación: operaciones directas en Python.

### Pregunta 14

¿Qué tres reglas forman los axiomas de Kolmogórov y qué no dicen?

**Respuesta**: la probabilidad de cualquier suceso no es negativa, la del conjunto de todos los resultados es 1 y, para sucesos incompatibles, la probabilidad de la unión es la suma. No dicen qué significa la probabilidad en el mundo (frecuencia o creencia): solo cómo calcular sin contradicciones.

### Pregunta 15

Lees en un libro de divulgación: «Pascal inventó la probabilidad él solo en una noche». Aplica el protocolo de cuatro preguntas y decide cómo anotarla.

**Respuesta**: ¿qué dice el texto original? La frase no cita ninguno. ¿Qué problema se resolvía? No se indica. ¿Qué añade el relato moderno? Una invención súbita y un autor único. ¿Qué evidencia permitiría comprobarlo? Cartas y ediciones críticas, que deben consultarse. La anotación honesta es «afirmación sin fuente, consulta en línea no verificada», sin concluir que sea falsa ni verdadera.

### Pregunta 16

Un relato histórico menciona a tres hombres y ninguna mujer. ¿Qué puedes concluir y qué no?

**Respuesta**: puedes concluir que ese relato no registra a ninguna mujer. No puedes concluir que no participaron, ni tampoco atribuir un hallazgo concreto a alguien sin evidencia. Lo correcto es preguntar quién recogió datos, quién calculó y quién difundió, y buscar fuentes que lo confirmen o lo descarten.

### Pregunta 17

En el problema clásico de dados, calcula la probabilidad de al menos un seis en cuatro tiradas de un dado y de al menos un doble seis en veinticuatro tiradas de dos dados.

**Respuesta**: la primera es 1 menos (5/6) elevado a 4, que es 0,5177. La segunda es 1 menos (35/36) elevado a 24, que es 0,4914. Una está por encima de un medio y la otra por debajo, por poco. Verificación: ambas fórmulas en Python. Quién planteó el caso y cuándo debe comprobarse en fuente primaria.

### Pregunta 18

¿Por qué la ley de los grandes números no demuestra que ninguna estrategia de apuesta convierte un juego desfavorable en favorable?

**Respuesta**: porque la ley dice que el promedio por apuesta tiende a la esperanza de cada apuesta, y esa esperanza es negativa en un juego desfavorable. Cambiar el tamaño o el momento de las apuestas no cambia la esperanza por apuesta. A largo plazo, el promedio sigue siendo negativo. Esto es una explicación de concepto y no una recomendación de ningún tipo.

<!-- pie:inicio -->
---

<div align="center">

**[← B35 Información y problemas inversos](../B35/README.md) · [↩ Volver a la guía del bloque B36](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B37 Matemáticos de loterías →](../B37/README.md)**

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
