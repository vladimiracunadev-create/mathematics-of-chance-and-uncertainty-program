<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B30

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1319 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1319-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B29 Medida y ergodicidad](../B29/README.md) · [↩ Volver a la guía del bloque B30](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B31 Optimización clásica →](../B31/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B30](../../assets/diagramas/paginas/curriculum_b30_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, con lápiz y papel, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los datos son ficticios o simulados.

### Pregunta 1

¿Qué significa que una distribución tenga «cola pesada»? ¿Basta con que sus valores típicos sean grandes?

**Respuesta**: significa que la probabilidad de superar un valor x cae más despacio que una exponencial cuando x crece. No basta con que los valores típicos sean grandes: una distribución puede tener valores medios grandes y cola ligera, o medios pequeños y cola pesada. Lo que define la cola es la velocidad con la que se desvanece la probabilidad, no el tamaño del centro. Un caso típico es la Pareto, cuya supervivencia es una potencia.

### Pregunta 2

Una Pareto de mínimo 1 e índice 2 tiene supervivencia $x^{-2}$. ¿Qué probabilidad hay de superar 10 y de superar 100? ¿Qué pasa con la probabilidad al duplicar el umbral?

**Respuesta**: superar 10 tiene probabilidad 0,01 y superar 100 tiene 0,0001. Al duplicar el umbral, la probabilidad se divide por $2^2 = 4$, sea cual sea el umbral de partida. Esa regularidad es la variación regular y es lo que permite extrapolar. Verificación: `10**-2` da 0,01 y `100**-2` da 0,0001.

### Pregunta 3

Compara la probabilidad de superar 10 en una exponencial de tasa 1 con la de una Pareto de índice 2. ¿Cuántas veces mayor es la segunda?

**Respuesta**: la exponencial da $e^{-10} \approx 0{,}0000454$ y la Pareto da 0,01. El cociente es 0,01 dividido entre 0,0000454, aproximadamente 220. La cola pesada multiplica por unas 220 veces la probabilidad en ese punto. Verificación: `0.01/exp(-10)` da cerca de 220,3.

### Pregunta 4

Con una Gumbel de posición 50 y escala 10, calcula el nivel de retorno a 10 años. Usa la fórmula $\mu - \sigma\ln(-\ln(1-1/T))$.

**Respuesta**: para T igual a 10, 1 menos 1/10 es 0,9. El logaritmo de 0,9 es −0,10536. Cambiado de signo es 0,10536, y su logaritmo natural es −2,2504. El nivel es 50 + 10 × 2,2504 = 72,5. Verificación: `50 - 10*log(-log(0.9))` da 72,50.

### Pregunta 5

Un suceso tiene probabilidad anual del 1 por ciento. ¿Cuál es la probabilidad de que ocurra al menos una vez en 30 años? ¿Y en 100 años?

**Respuesta**: la probabilidad de que no ocurra en un año es 0,99, y en n años, 0,99 elevado a n, si los años son independientes. Al menos una vez: 1 − 0,99^30 = 0,260 y 1 − 0,99^100 = 0,634. Un suceso «centenario» no ocurre exactamente cada cien años; tiene una probabilidad considerable de ocurrir en 30 años y una probabilidad apreciable de no ocurrir en 100. Verificación: `1-0.99**30` da 0,2603 y `1-0.99**100` da 0,6340.

### Pregunta 6

Mantén posición 50 y escala 10 en una GEV. ¿Cuánto vale el nivel de retorno a 100 años con forma 0 y con forma 0,2? ¿Qué enseña la diferencia?

**Respuesta**: con forma 0 vale 96,0 y con forma 0,2 vale 125,5. La diferencia es de casi 30 unidades por un cambio pequeño en un parámetro difícil de estimar con pocos datos. Enseña que el parámetro de forma domina los cuantiles lejanos y que un nivel de retorno sin intervalo es engañoso. Verificación con la fórmula de la GEV: `50 + 10/0.2*((-log(0.99))**(-0.2) - 1)` da 125,47.

### Pregunta 7

¿Qué significan los signos del parámetro de forma de una GEV: positivo, cero y negativo?

**Respuesta**: positivo indica cola pesada, sin tope, con máximos que pueden ser enormes. Cero indica cola de tipo exponencial, el caso de Gumbel. Negativo indica que existe un valor máximo posible que nunca se supera. Para la forma −0,2 y los mismos parámetros anteriores, el nivel de retorno a cien años es 80,1, claramente menor que 96,0, porque la distribución tiene techo.

### Pregunta 8

Datos ficticios: umbral 100, probabilidad de superarlo 0,05, GPD con escala 20 y forma 0,2. Calcula el cuantil del 99,9 por ciento.

**Respuesta**: se usa $u + (\sigma/\xi)[((1-p)/\zeta_u)^{-\xi} - 1]$. El cociente (1−p)/ζ es 0,001/0,05 = 0,02. Elevado a −0,2 da 2,1870. Menos uno es 1,1870. Por 20/0,2 = 100 da 118,7. Sumando el umbral, 218,7. Verificación: el código del ejemplo 4 da 218,7.

### Pregunta 9

Con el mismo modelo de la pregunta anterior, ¿cuánto vale el expected shortfall al 99,9 por ciento y qué relación guarda con el cuantil?

**Respuesta**: se usa (cuantil + escala − forma × umbral)/(1 − forma) = (218,7 + 20 − 20)/0,8 = 273,3. Es un 25 por ciento mayor que el cuantil. Significa que, dado que se está en la zona mala, la pérdida media es 273,3. Verificación: el código del ejemplo 4 da 273,3.

### Pregunta 10

En una Pareto de mínimo 1 e índice 3, calcula el cuantil del 99 por ciento y el expected shortfall al mismo nivel.

**Respuesta**: el cuantil resuelve $x^{-3} = 0{,}01$, así que x = 0,01^(−1/3) = 4,64. El expected shortfall es el cuantil por α/(α−1) = 3/2, es decir, 6,96. Con índice 1,5 el factor sería 3, y con índice 1 no existiría. Verificación: `0.01**(-1/3)` da 4,6416 y por 1,5 da 6,9624.

### Pregunta 11

¿Por qué conviene registrar con qué frecuencia se supera un umbral además de cuánto se supera?

**Respuesta**: porque un cuantil de los datos originales necesita las dos piezas. La GPD describe solo la parte «cuánto», condicionada a que haya superación. Sin la probabilidad de superar el umbral no se puede pasar de «el 1 por ciento más alto de las excedencias» a «el 0,05 por ciento más alto de todos los datos». Olvidar la frecuencia da cuantiles sin sentido.

### Pregunta 12

Un modelo anuncia un cuantil del 99 por ciento diario y en 250 días se observan 6 superaciones. ¿Hay motivo para rechazar el modelo?

**Respuesta**: se esperan 2,5. Si el modelo fuera correcto, la probabilidad de ver 6 o más sería 0,041, que es baja, pero no tanto como para una conclusión firme: con 5 o más sería 0,108. Hay indicios de que el modelo es optimista, pero con tan pocos casos la prueba tiene poca potencia. Lo honesto es decir que hay evidencia moderada y pedir más datos. Verificación con la binomial: la suma de las probabilidades de 6 a 250 aciertos con p=0,01 da 0,0412.

### Pregunta 13

Dos variables tienen correlación 0,7. ¿Se puede concluir qué probabilidad hay de que ambas sean extremas a la vez?

**Respuesta**: no. En una simulación, con una normal bivariante la probabilidad condicional de superar el cuantil del 99 por ciento sabiendo que la otra lo superó fue de alrededor de 0,27, y con una t de tres grados de libertad, alrededor de 0,48, con la misma correlación. La correlación no describe la dependencia de cola. Hace falta modelarla con una cópula y reconocer que esa elección es una hipótesis.

### Pregunta 14

¿Qué ventajas y qué costes tienen los máximos por bloque frente a las excedencias sobre un umbral?

**Respuesta**: los máximos por bloque son simples y casi no exigen decisiones salvo el tamaño del bloque, pero desperdician datos: con treinta años solo hay treinta máximos para estimar tres parámetros. Las excedencias aprovechan todos los valores altos, incluidos varios del mismo bloque, pero obligan a elegir el umbral y a tratar el agrupamiento de las excedencias. En la serie del mapa, por ejemplo, hay 12 máximos de bloque y 6 excedencias, y un bloque aporta dos de ellas.

### Pregunta 15

Si el entorno tiene una tendencia creciente, ¿qué problema tiene calcular un único nivel de retorno con todo el historial?

**Respuesta**: el nivel mezcla épocas con distinto comportamiento, así que subestima el riesgo actual si la tendencia es al alza y sobrestima el pasado. Un modelo no estacionario deja que posición, escala o forma dependan del tiempo, y entonces el nivel de retorno pasa a depender del año. El coste es el riesgo de ajustar ruido como tendencia, de modo que hay que comprobarlo con diagnósticos y, cuando se pueda, con backtesting.

### Pregunta 16

Redacta una frase para comunicar un riesgo extremo sin exagerar ni tranquilizar de más.

**Respuesta**: una posible frase es: «Con los datos disponibles, la estimación es de un 1 por ciento de probabilidad anual de superar este nivel, pero el margen de error es grande y podría ser bastante mayor; no es un suceso que ocurra cada cien años exactos». Incluye la cifra, la incertidumbre y la aclaración del malentendido más común. No hay una única respuesta correcta, pero toda buena respuesta incluye esos tres elementos.

<!-- pie:inicio -->
---

<div align="center">

**[← B29 Medida y ergodicidad](../B29/README.md) · [↩ Volver a la guía del bloque B30](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B31 Optimización clásica →](../B31/README.md)**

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
