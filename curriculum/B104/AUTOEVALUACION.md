<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B104

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1535 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1535-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B103 Banca nacional, internacional y gestión financiera](../B103/README.md) · [↩ Volver a la guía del bloque B104](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B105 Monedas digitales, criptoactivos y custodia tecnológica →](../B105/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B104](../../assets/diagramas/paginas/curriculum_b104_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, con lápiz y sin calculadora cuando sea posible, y solo después lee la respuesta. Todos los casos son ficticios y didácticos; no son recomendaciones. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Con 1.000 unidades ficticias al 5 % anual, ¿cuánto hay a los diez años con interés simple y con interés compuesto? ¿Cuál es la diferencia?

**Respuesta**: con interés simple se ganan 50 por año, así que son 1.000 + 10 · 50 = 1.500. Con interés compuesto se multiplica por 1,05 cada año: 1.000 · 1,05^10 = 1.628,89. La diferencia es 128,89. Verificación: `1000*1.05**10` da 1628.894…

### Pregunta 2

¿Cuántos años tarda en duplicarse un capital al 5 % anual compuesto? Compara la regla del 72 con el valor exacto.

**Respuesta**: la regla del 72 da 72 / 5 = 14,4 años. El valor exacto es ln 2 / ln 1,05 ≈ 14,21 años. La regla es una aproximación cómoda, no una ley. Verificación: `math.log(2)/math.log(1.05)` da 14.2067.

### Pregunta 3

Una inversión rinde 8 % nominal y la inflación es 5 %. ¿Cuál es la tasa real? ¿Por qué no es exactamente 3 %?

**Respuesta**: la ecuación de Fisher dice que 1 + real = (1 + nominal) / (1 + inflación). Así, 1,08 / 1,05 = 1,028571, y la real es 2,857 %. La resta da 3 %, que es solo una aproximación; con tasas bajas es cercana, con tasas altas falla más. Verificación: `1.08/1.05-1`.

### Pregunta 4

En el caso anterior, ¿cuánto valen 100 unidades después de tres años, en términos nominales y en poder de compra constante?

**Respuesta**: nominalmente, 100 · 1,08^3 = 125,97. En poder de compra constante, 100 · (1,08 / 1,05)^3 = 108,82. Dos tercios del aparente aumento (25,97) desaparecen: solo 8,82 es ganancia real. Verificación: se ejecutan ambas expresiones en Python.

### Pregunta 5

Un proyecto exige pagar 1.000 hoy y devuelve 300, 400 y 500 al final de los años 1, 2 y 3. Calcula el valor presente neto al 8 % y al 10 %, e interpreta.

**Respuesta**: al 8 %, 300/1,08 + 400/1,08² + 500/1,08³ − 1.000 = 17,63. Al 10 %, el valor es −21,04. La tasa interna de retorno, que anula el valor presente neto, es 8,896 %. Si la tasa exigida es menor que esa cifra, el proyecto aporta valor; si es mayor, no. La decisión depende de la tasa exigida, que hay que justificar.

### Pregunta 6

Un préstamo ficticio de 100.000 se devuelve en 120 cuotas mensuales con tasa mensual de 1 %. ¿Cuánto es la cuota y cuántos intereses se pagan en total?

**Respuesta**: cuota = 100.000 · 0,01 / (1 − 1,01^−120) = 1.434,71. El total pagado es 120 · 1.434,71 = 172.165,14, de modo que los intereses suman 72.165,14, más del 70 % del capital. Verificación: se evalúa la fórmula en Python.

### Pregunta 7

Dos activos tienen volatilidad de 20 % cada uno y se combinan al 50 % cada uno. ¿Cuál es la volatilidad del conjunto si la correlación es 1, 0 y −0,5?

**Respuesta**: la varianza del conjunto es 0,25σ₁² + 0,25σ₂² + 2 · 0,25 · ρ σ₁σ₂. Con ρ = 1 resulta 20 %; con ρ = 0, 14,14 %; con ρ = −0,5, 10 %. Cuanto menos se mueven juntos, más baja el riesgo del conjunto. Pero en crisis, ρ suele subir, y la ayuda disminuye.

### Pregunta 8

Un valor sube 50 % y luego baja 50 %. ¿Cuál es el promedio aritmético de los rendimientos, el resultado real y el promedio geométrico por período?

**Respuesta**: el promedio aritmético es 0. El capital termina en 1,5 · 0,5 = 0,75 del inicial, una pérdida de 25 %. El promedio geométrico es √0,75 − 1 = −13,4 % por período. Sirve para entender que el promedio aritmético no describe lo que le pasó al capital.

### Pregunta 9

Se pierde 20 % y luego se quiere recuperar el capital. ¿Qué ganancia hace falta? ¿Y si se pierde 50 %?

**Respuesta**: tras perder 20 %, queda 0,8 del capital; para volver a 1 hace falta 1 / 0,8 − 1 = 25 %. Tras perder 50 %, queda 0,5; hace falta 1 / 0,5 − 1 = 100 %. La asimetría se debe a que el porcentaje se aplica sobre una base menor.

### Pregunta 10

Con 100.000 inicial y retiros de 5.000 anuales, los rendimientos +20, +10, +5, 0, −10 y −20 % dan un saldo final de 75.654. En orden inverso, 62.095. ¿Por qué cambia si el producto de los factores es el mismo?

**Respuesta**: porque los retiros se restan en cada paso. En el orden inverso, las caídas llegan cuando el capital es mayor y obligan a vender barato; ese capital ya no participa en la recuperación. Sin retiros ambos terminarían en 0,9979 del inicial. La diferencia es de 13.559. Es el riesgo de secuencia.

### Pregunta 11

Un fondo A rinde 6 % bruto sin costos y un fondo B rinde 6 % bruto pero cobra 1 % anual. Con 10.000 y 30 años, ¿cuánto termina cada uno y qué parte del resultado se lleva el costo?

**Respuesta**: A termina en 10.000 · 1,06^30 = 57.434,91. B en 10.000 · 1,05^30 = 43.219,42. La diferencia es 14.215,49, y B queda en el 75,2 % de A: el costo se lleva casi una cuarta parte del resultado. Un costo pequeño y constante pesa mucho a largo plazo.

### Pregunta 12

¿Por qué una simulación con 13,41 % de trayectorias agotadas no significa que la probabilidad de agotar el patrimonio sea 13,41 %?

**Respuesta**: porque ese número es consecuencia de los supuestos (media, desviación, distribución normal, retiros constantes) y de una semilla concreta. Si cambian los supuestos o la forma de la distribución, cambia el número. Además la normal subestima las caídas extremas. La simulación responde «con estos supuestos», no «en la realidad».

### Pregunta 13

Un bono ficticio vale 100 al 5 % y 97,33 al 6 %. ¿Qué enseña esto sobre renta fija?

**Respuesta**: que el precio baja cuando suben las tasas, y que «renta fija» significa pagos pactados, no resultado fijo. La caída fue de 2,67 %, cercana a la que predice la duración modificada (2,72). Además existe el riesgo de crédito: el emisor podría no pagar.

### Pregunta 14

Una persona tiene casi todo su patrimonio en su propia empresa y además trabaja en ella. ¿Qué riesgo corre y qué preguntas debería hacerse?

**Respuesta**: corre un riesgo de concentración: ingreso y capital dependen del mismo evento. Debería preguntarse qué pasa si la empresa fracasa, cuánto de su patrimonio queda fuera, qué liquidez tiene y quién revisa sus supuestos. Este razonamiento es conceptual; para un caso real hace falta un profesional habilitado.

### Pregunta 15

Enumera cuatro señales de alerta de un posible fraude de inversión y explica por qué la urgencia es una de ellas.

**Respuesta**: promesas de rendimiento alto y constante, opacidad sobre quién custodia el dinero, dificultad para retirarlo, presión social o de tiempo. La urgencia impide verificar, y verificar es la defensa principal. Una buena propuesta aguanta preguntas; una mala necesita que no se hagan.

<!-- pie:inicio -->
---

<div align="center">

**[← B103 Banca nacional, internacional y gestión financiera](../B103/README.md) · [↩ Volver a la guía del bloque B104](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B105 Monedas digitales, criptoactivos y custodia tecnológica →](../B105/README.md)**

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
