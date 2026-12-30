<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B97

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1910 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1910-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B96 Derecho comparado](../B96/README.md) · [↩ Volver a la guía del bloque B97](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B98 Ética y metodología →](../B98/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B97](../../assets/diagramas/paginas/curriculum_b97_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, con lápiz y papel, y solo después lee la respuesta. Los datos son ficticios y las verificaciones numéricas se comprobaron con Python. Ninguna pregunta pide afirmar fechas, leyes o cifras reales de un país: para eso se consulta la fuente primaria y su vigencia.

### Pregunta 1

Un juego pasa de elegir seis números entre 45 a elegir seis entre 49. ¿Por qué factor aproximado crece el número de combinaciones y qué ocurre con la probabilidad de acertar el premio mayor?

**Respuesta**: las combinaciones pasan de 8.145.060 a 13.983.816, un factor de 1,7168. La probabilidad del premio mayor, que es uno dividido por ese número, se reduce en la misma proporción: es unas 1,72 veces más difícil. Verificación: `comb(49, 6) / comb(45, 6)` da 1,7168.

### Pregunta 2

Se venden cinco millones de boletos elegidos al azar e independientes. ¿Cuál es la probabilidad de que nadie acierte el premio mayor en cada formato, el de 45 y el de 49?

**Respuesta**: es (1 − 1/C) elevado a 5.000.000. Con C = 8.145.060 sale 0,5413 y con C = 13.983.816 sale 0,6994. Con el formato grande es más probable que el premio se acumule. El cálculo supone compras independientes y al azar. Verificación: `(1 - 1/c) ** 5_000_000` en cada caso.

### Pregunta 3

Con un fondo de premios de cinco millones, el reparto A da el 40 por ciento al premio mayor y el B el 30 por ciento. ¿Cuánto cambia el total pagado y cuánto cambia el dinero del premio mayor?

**Respuesta**: el total pagado no cambia, porque ambos repartos suman el cien por cien del fondo. El premio mayor pasa de dos millones a un millón y medio, es decir, medio millón menos, que se reparte entre las otras categorías. Redistribuir cambia la forma de la distribución, no el total. Verificación: 0,40 × 5.000.000 = 2.000.000 y 0,30 × 5.000.000 = 1.500.000.

### Pregunta 4

Una norma cambió poco después de que se hablara de una racha de aciertos de una persona. ¿Basta eso para afirmar que la racha causó el cambio? ¿Qué harías?

**Respuesta**: no basta. La sucesión en el tiempo no es causa. Habría que escribir explicaciones rivales, como un plan previo, un cambio de ley o una decisión comercial, y buscar fuentes primarias con fecha que permitan distinguirlas. Mientras no haya prueba, es una hipótesis y debe rotularse así.

### Pregunta 5

En una región con reforma el índice pasa de 100 a 92. En una región sin reforma pasa de 100 a 98. ¿Cuál es el efecto estimado por diferencia en diferencias y qué supuesto necesita?

**Respuesta**: el cambio tratado es menos 8, el cambio de comparación es menos 2 y la diferencia es menos 6. El supuesto es el de tendencias paralelas: sin la reforma, ambas regiones habrían evolucionado de forma parecida. No se puede probar, pero se pueden buscar señales, como el comportamiento anterior a la reforma. Verificación: (92 − 100) − (98 − 100) = −6.

### Pregunta 6

¿Para qué sirve una prueba de placebo y qué resultado favorece al supuesto de tendencias paralelas?

**Respuesta**: consiste en fingir una reforma en un momento anterior, cuando no hubo ninguna, y repetir la cuenta. Si el «efecto» falso sale cercano a cero, la hipótesis de tendencias paralelas se hace más creíble. Si sale grande, ya había diferencias previas. En el ejemplo del bloque sale menos 1, pequeño frente a menos 6, aunque eso no es una garantía.

### Pregunta 7

Un grupo de ingresos de 12.000 gasta 300 al año y otro de 100.000 gasta 500. ¿Cuál soporta una carga mayor y cómo se llama el patrón?

**Respuesta**: la carga relativa es gasto dividido por ingreso: 300/12.000 = 2,5 por ciento y 500/100.000 = 0,5 por ciento. Aunque el segundo grupo gasta más euros, el primero soporta una carga cinco veces mayor. Si la carga baja al subir el ingreso, el patrón se llama regresivo. Verificación: 2,5 / 0,5 = 5.

### Pregunta 8

¿Por qué no es lo mismo «paga más» que «pesa más»? Da un ejemplo con tus propias palabras.

**Respuesta**: «paga más» compara cantidades absolutas, y «pesa más» compara la carga respecto de los recursos. Quien gana poco puede pagar menos euros y, sin embargo, ceder una parte mayor de su ingreso. Por eso el análisis distributivo usa proporciones. Es útil describir el patrón con ambos datos, euros y proporción, y no mezclarlos.

### Pregunta 9

Si el uno por ciento de los registros tiene un defecto y se auditan 100 al azar, ¿qué probabilidad hay de ver al menos uno? ¿Y cuántos hacen falta para llegar al 95 por ciento?

**Respuesta**: la probabilidad es 1 − 0,99 elevado a 100, que da 0,634. Para llegar al 95 por ciento se necesitan 299 registros, porque 0,99 elevado a 299 queda justo por debajo de 0,05. Verificación: `ceil(log(0.05)/log(0.99))` da 299. El cálculo supone muestreo aleatorio simple.

### Pregunta 10

Un informe dice: «Se revisaron 50 registros y no se encontró ningún defecto, luego el sistema es correcto». ¿Qué le falta a esa conclusión?

**Respuesta**: «no encontré nada» no prueba que no haya nada. Con 50 registros y un defecto del uno por ciento, la probabilidad de detectarlo era solo 0,395. Un informe honesto indica el tamaño de la muestra, el método y qué tamaño de defecto podría haberse escapado. Es una conclusión más modesta, pero verdadera.

### Pregunta 11

Una regla detecta el 90 por ciento de los casos reales y señala por error al 5 por ciento de los no problemáticos. Si el problema afecta al uno por ciento, ¿qué proporción de las alertas es correcta y qué implica para el debido proceso?

**Respuesta**: de diez mil operaciones hay 100 casos y la regla acierta en 90. De las 9.900 restantes señala 495 por error. Hay 585 alertas y 90 son correctas, el 15,4 por ciento. Implica que una alerta debe ser el inicio de una revisión con derecho a conocer el motivo, a responder y a pedir una revisión, y no una sanción automática. Verificación: 90 / (90 + 495) = 0,154.

### Pregunta 12

Describe las tres preguntas de la proporcionalidad y aplícalas a una prohibición total de ventas nocturnas decidida para frenar un abuso poco frecuente.

**Respuesta**: son la idoneidad, que pregunta si la medida sirve al objetivo; la necesidad, que pregunta si existe otra menos gravosa que lo consiga; y el equilibrio, que pregunta si el beneficio compensa la carga. Una prohibición total puede ser poco necesaria si un aviso o un límite por compra bastaran, y puede cargar a muchas personas por un problema poco frecuente. La aplicación concreta depende de la jurisdicción y del texto vigente.

### Pregunta 13

¿Cómo clasificarías estas tres frases: «la norma se publicó en tal fecha», «la reforma se debió al interés de un operador» y «quizá hubo un plan comercial previo»?

**Respuesta**: la primera es un hecho que debe documentarse con fuente primaria y fecha; la segunda es una interpretación que exige prueba causal; la tercera es una hipótesis rival que debe contrastarse. Separar hecho, interpretación e hipótesis evita presentar como comprobado lo que solo es plausible. Todo lo no consultado se rotula «consulta en línea no verificada».

<!-- pie:inicio -->
---

<div align="center">

**[← B96 Derecho comparado](../B96/README.md) · [↩ Volver a la guía del bloque B97](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B98 Ética y metodología →](../B98/README.md)**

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
