<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B23

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2017 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2017-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B22 Muestreo](../B22/README.md) · [↩ Volver a la guía del bloque B23](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B24 Inferencia bayesiana →](../B24/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B23](../../assets/diagramas/paginas/curriculum_b23_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, con lápiz y papel, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los datos son ficticios.

### Pregunta 1

Explica con tus palabras la diferencia entre un estimador y una estimación. ¿Cuál de los dos es una variable aleatoria?

**Respuesta**: el estimador es la regla, la función que convierte datos en un número; antes de ver los datos es una variable aleatoria, porque depende de una muestra que puede cambiar. La estimación es el número concreto que sale al aplicar la regla a unos datos ya observados, y ese número es fijo. Por ejemplo, «sumar y dividir entre n» es el estimador de la media; 12,23 es una estimación.

### Pregunta 2

Un estimador tiene esperanza igual al parámetro verdadero, pero su varianza es enorme. Otro tiene un pequeño sesgo y una varianza diminuta. ¿Cómo se comparan con el error cuadrático medio?

**Respuesta**: el error cuadrático medio es la varianza más el sesgo al cuadrado. El primero tiene sesgo cero, pero toda su calidad depende de una varianza grande. El segundo suma un sesgo al cuadrado pequeño a una varianza pequeña. Si, por ejemplo, el primero tiene varianza 4 y el segundo sesgo 0,5 con varianza 0,5, el segundo da 0,25 + 0,5 = 0,75, mucho menor que 4. Un estimador algo sesgado puede ser mejor.

### Pregunta 3

Con muestras de tamaño 5 de una normal estándar, ¿cuál es el valor esperado del estimador de la varianza que divide la suma de cuadrados entre n? ¿Y el que divide entre n menos 1?

**Respuesta**: el primero tiene esperanza (n − 1)/n por la varianza, es decir 4/5 = 0,8; el segundo es insesgado y su esperanza es 1. Verificación por simulación con 100.000 muestras y semilla 23: los promedios fueron 0,803 y 1,004, coherentes con 0,8 y 1.

### Pregunta 4

Con diez datos de media 12,23 y desviación típica muestral 0,5250, calcula el error estándar y el intervalo del 95 % usando el valor crítico t de 2,2622.

**Respuesta**: el error estándar es 0,5250 entre la raíz de 10, o sea 0,1660. El margen es 2,2622 por 0,1660 = 0,3756. El intervalo es 12,23 ± 0,3756, es decir de 11,854 a 12,606. Verificación: `0.525/sqrt(10)` da 0,166 y `2.2622*0.166` da 0,3756.

### Pregunta 5

Un compañero dice: «Con este intervalo del 95 % hay un 95 % de probabilidad de que la media verdadera esté entre 11,854 y 12,606». ¿Qué corrección harías?

**Respuesta**: en el enfoque frecuentista la media verdadera es un número fijo, no una variable. Una vez calculado, el intervalo la contiene o no la contiene. El 95 % describe el método: si se repitiera el estudio muchas veces, alrededor del 95 % de los intervalos construidos así contendría la media. Una simulación con 20.000 muestras de tamaño 10 dio una cobertura de 94,985 %.

### Pregunta 6

En 400 tiradas de una moneda salen 224 caras. Contrasta la hipótesis de que la moneda es justa con una prueba z bilateral. ¿Qué valor de z y de p obtienes?

**Respuesta**: la proporción observada es 0,56; el error estándar bajo la nula es la raíz de (0,5·0,5/400) = 0,025; z = (0,56 − 0,5)/0,025 = 2,4. El valor p bilateral es 0,0164. Con alfa de 0,05 se rechaza la nula. Verificación en Python con la función de error `erf`: da 2,4 y 0,0164.

### Pregunta 7

En la pregunta anterior, ¿qué significa 0,0164? Indica una lectura correcta y una incorrecta.

**Respuesta**: la lectura correcta es que, si la moneda fuera justa, un resultado al menos así de extremo, en cualquiera de las dos direcciones, aparecería cerca del 1,64 % de las veces. Una lectura incorrecta es «hay un 1,64 % de probabilidad de que la moneda sea justa». El valor p se calcula suponiendo la nula; no da la probabilidad de la nula. Tampoco dice si la diferencia, 0,56 frente a 0,50, importa en la práctica.

### Pregunta 8

Si la moneda cayera de verdad cara el 55 % de las veces, ¿cuál sería aproximadamente la potencia del plan de 400 tiradas al 5 %? ¿Cuántas tiradas harían falta para llegar a 80 %?

**Respuesta**: la potencia es cercana a 0,516, solo algo más de la mitad. Para lograr 80 % se necesitan unas 783 tiradas, porque n = ((1,96·0,5 + 0,8416·raíz(0,55·0,45))/0,05)² ≈ 782,5, que se redondea hacia arriba. Verificación con el código del ejemplo 2.

### Pregunta 9

En la figura de errores y potencia, el umbral está en 1,645 y el efecto verdadero desplaza el centro a 2,8. ¿Qué pasa con alfa y beta si el umbral se mueve a 2,0 sin cambiar nada más?

**Respuesta**: alfa baja, porque queda menos área de la curva nula a la derecha del umbral (de 5 % a unos 2,3 %). Beta sube, porque más área de la curva alternativa queda a la izquierda (de 12,4 % a unos 21,2 %). Moverlo es un intercambio; solo más datos o un efecto mayor mejoran ambos errores a la vez. Verificación: 1 − Φ(2) ≈ 0,0228 y Φ(2 − 2,8) = Φ(−0,8) ≈ 0,212.

### Pregunta 10

Se hacen 20 pruebas independientes donde todas las hipótesis nulas son ciertas, cada una con alfa de 0,05. ¿Cuál es la probabilidad de al menos una falsa alarma? ¿Qué umbral por prueba daría Bonferroni?

**Respuesta**: la probabilidad es 1 − 0,95²⁰ = 0,6415, es decir, más del 64 %. Con Bonferroni el umbral por prueba es 0,05/20 = 0,0025, que mantiene la probabilidad de al menos una falsa alarma por debajo de 0,05. Una simulación con 20.000 repeticiones dio 0,641.

### Pregunta 11

Los valores p ordenados de diez pruebas son 0,001; 0,008; 0,012; 0,021; 0,035; 0,041; 0,049; 0,120; 0,320; 0,760. ¿Cuántos rechazos hay con Bonferroni, con Holm y con Benjamini-Hochberg al 5 %?

**Respuesta**: con Bonferroni (umbral 0,005) se rechaza una; con Holm también una, porque 0,008 supera 0,05/9 = 0,00556; con Benjamini-Hochberg se rechazan tres, ya que 0,012 ≤ 0,015 pero 0,021 > 0,020. Sin corrección habría siete. La diferencia refleja que Bonferroni y Holm controlan el FWER, y el procedimiento de Benjamini-Hochberg controla el FDR.

### Pregunta 12

Con diez tiempos de espera de suma 14,0 minutos, suponiendo una exponencial, calcula el estimador de máxima verosimilitud de la tasa, la información de Fisher y el error estándar aproximado.

**Respuesta**: el estimador es n/suma = 10/14 = 0,7143. La información de Fisher de la muestra es n/λ² = 10/0,7143² ≈ 19,6. El error estándar aproximado es 1/raíz(19,6) = 0,2259. Su varianza, 0,051, coincide con la cota de Cramér-Rao λ²/n. Como n es pequeño, este error es solo una aproximación asintótica.

### Pregunta 13

Dos grupos de cinco datos, A = 14, 17, 19, 22, 25 y B = 10, 12, 15, 16, 18, dan una diferencia de medias de 5,2. ¿Cuál es el valor p exacto de una prueba de permutación bilateral?

**Respuesta**: hay 252 maneras de repartir los diez datos en dos grupos de cinco, y en 20 de ellas el valor absoluto de la diferencia es al menos 5,2. El valor p es 20/252 = 0,0794. No se rechaza al 5 %, aunque el tamaño de efecto sea grande (alrededor de 1,38). Con tan pocos datos, la potencia es baja.

### Pregunta 14

Una prueba no rechaza la nula con p = 0,30. Un investigador concluye: «queda demostrado que no hay diferencia». ¿Qué falla y cómo debería plantearse la pregunta si de verdad interesa mostrar que son equivalentes?

**Respuesta**: no rechazar la nula no la demuestra; puede deberse a poca potencia. Para sostener equivalencia hay que fijar antes un margen de diferencia irrelevante, justificado por el contexto, y mostrar con una prueba de equivalencia (por ejemplo dos pruebas unilaterales) o con un intervalo de confianza que la diferencia queda por completo dentro de ese margen. La elección del margen es una decisión de dominio, no una cuestión puramente estadística.

<!-- pie:inicio -->
---

<div align="center">

**[← B22 Muestreo](../B22/README.md) · [↩ Volver a la guía del bloque B23](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B24 Inferencia bayesiana →](../B24/README.md)**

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
