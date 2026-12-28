<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B24

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1225 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1225-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B23 Inferencia frecuentista](../B23/README.md) · [↩ Volver a la guía del bloque B24](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B25 Regresión y causalidad →](../B25/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B24](../../assets/diagramas/paginas/curriculum_b24_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los casos son ficticios.

### Pregunta 1

Explica con tus palabras qué son la prior, la verosimilitud y la posterior en el caso de una moneda de la que quieres estimar la probabilidad de cara.

**Respuesta**: la prior describe lo que crees sobre la probabilidad de cara antes de ver lanzamientos, por ejemplo una campana centrada en 0,5. La verosimilitud dice, para cada valor posible de esa probabilidad, cuán esperables son los lanzamientos que observaste. La posterior es lo que crees después: se obtiene multiplicando prior por verosimilitud y reescalando para que el área sea uno. Resume la información de ambas fuentes.

### Pregunta 2

Una moneda da siete caras en diez lanzamientos. Con una prior beta de parámetros 2 y 2, ¿cuál es la posterior y cuál su media?

**Respuesta**: por conjugación se suman las caras al primer parámetro y las cruces al segundo: beta(2 + 7, 2 + 3) = beta(9, 5). La media es 9/14 = 0,643. Verificación: `9/14` da 0.6428571428571429.

### Pregunta 3

¿Por qué la verosimilitud no es una distribución de probabilidad del parámetro? Da un ejemplo numérico.

**Respuesta**: porque sus valores, al recorrer el parámetro, no suman uno ni tienen área uno. Con siete caras en diez lanzamientos, la probabilidad de ese resultado es 0,267 si θ = 0,7, 0,117 si θ = 0,5 y 0,001 si θ = 0,2. Esas tres cifras no suman uno y no son probabilidades de θ. Solo comparan qué valor explica mejor los datos. Para obtener una distribución sobre θ hay que multiplicar por la prior y normalizar. Verificación: `math.comb(10,7)*0.7**7*0.3**3` da 0.2668.

### Pregunta 4

Con siete caras en diez lanzamientos, calcula la media posterior bajo tres priors: beta(1,1), beta(2,2) y beta(20,20). ¿Qué enseña la comparación?

**Respuesta**: las posteriores son beta(8,4), beta(9,5) y beta(27,23), con medias 8/12 = 0,667, 9/14 = 0,643 y 27/50 = 0,540. La prior fuerte pesa como cuarenta lanzamientos imaginarios frente a diez reales, y por eso la posterior casi no se mueve de 0,5. La comparación enseña que el peso de la prior se mide en tamaño muestral equivalente y que con pocos datos la conclusión puede depender mucho de ella.

### Pregunta 5

Para la posterior beta(9,5), la probabilidad de que θ sea mayor que 0,5 es de 0,867 y el intervalo creíble central del 95 % va de 0,386 a 0,861. ¿Cómo se leen ambas cifras?

**Respuesta**: la primera dice que, dados el modelo y los datos, hay un 86,7 % de plausibilidad de que la moneda favorezca la cara. La segunda dice que hay un 95 % de probabilidad de que θ esté entre 0,386 y 0,861. Es un intervalo ancho porque diez lanzamientos informan poco. No es un intervalo de confianza: este último habla de lo que pasaría al repetir el muestreo, no de la probabilidad del parámetro dados los datos.

### Pregunta 6

Con la posterior beta(9,5), ¿cuál es la probabilidad de obtener exactamente cinco caras en cinco lanzamientos nuevos? ¿Por qué es mayor que 0,643 elevado a cinco?

**Respuesta**: la predictiva da 143/952 = 0,150. Con θ fijo en 0,643 sería 0,643 elevado a cinco, es decir, 0,111. La predictiva es mayor porque promedia sobre todos los θ plausibles, y los valores altos de θ aportan mucho a la probabilidad de cinco caras. Incorpora la incertidumbre del parámetro además de la variabilidad de los datos. Verificación: `Fraction(9*10*11*12*13, 14*15*16*17*18)` da 143/952.

### Pregunta 7

Una prior gamma de forma 3 y tasa 1 se combina con conteos 2, 5, 3 y 6 en cuatro intervalos. ¿Cuál es la posterior y su media?

**Respuesta**: la forma pasa a 3 + 16 = 19 y la tasa a 1 + 4 = 5. La posterior es gamma(19, 5), con media 19/5 = 3,8 y desviación típica √19/5 = 0,872. La media muestral sola es 4, y la prior, que valía como un intervalo imaginario con media 3, tira un poco hacia abajo.

### Pregunta 8

En un modelo normal con varianza conocida, la prior de la media es normal(100, 15²) y se observan nueve datos con media 108 y desviación 12. Calcula la media posterior y la desviación posterior.

**Respuesta**: la precisión de la prior es 1/225 = 0,00444 y la de los datos es 9/144 = 0,0625. La suma, 0,06694, es la precisión posterior, así que la desviación es 1/√0,06694 = 3,865. La media es (100·0,00444 + 108·0,0625)/0,06694 = 107,47. Los datos pesan un 93,4 %. Verificación en código: da 107.47 y 3.865.

### Pregunta 9

¿Por qué hace falta MCMC si ya tenemos conjugación? ¿Qué tiene de especial que Metropolis-Hastings no necesite la constante de normalización?

**Respuesta**: la conjugación solo cubre unos pocos modelos sencillos. En modelos más ricos la posterior no tiene fórmula y la integral que la normaliza es inviable por cuadrícula en dimensión alta. MCMC muestrea la posterior sin calcular esa integral. Metropolis-Hastings acepta o rechaza movimientos comparando el valor de la posterior sin normalizar en dos puntos, y en ese cociente la constante se cancela.

### Pregunta 10

Dos cadenas cortas de MCMC, con saltos diminutos, que partieron de 0,05 y 0,95, dieron un R-hat de 5,45. En cambio, cuatro cadenas largas dieron 1,001. ¿Qué dice cada resultado?

**Respuesta**: R-hat compara la variación entre cadenas con la de dentro de cada una. Un valor de 5,45 dice que las cadenas no se han encontrado y que no representan una misma distribución: el cálculo no ha convergido. Un valor de 1,001 dice que exploran la misma región, lo que apoya la convergencia. No prueba que el modelo sea adecuado, solo que el cálculo llegó a la posterior del modelo.

### Pregunta 11

En el muestreo de Metropolis de la posterior beta(9,5) con salto normal de desviación 0,15, la aceptación fue de 0,665. ¿Qué pasaría con un salto de 0,001 y con uno de 5?

**Respuesta**: con un salto de 0,001 casi todo se acepta pero la cadena apenas se mueve, de modo que es muy lenta y muy autocorrelacionada. Con un salto de 5 casi todas las propuestas caen fuera de [0,1] o en zonas de baja densidad y se rechazan, así que la cadena se queda quieta. Un tamaño intermedio equilibra ambos problemas.

### Pregunta 12

Un grupo de 4 estudiantes y otro de 100 tienen la misma media muestral de 60. La media general es 50, la dispersión entre grupos 5 y la de los datos 10. ¿Qué estimación contraída recibe cada grupo?

**Respuesta**: el peso de cada media muestral es (n/100)/(n/100 + 1/25). Con 4 es 0,5, y la estimación es 50 + 0,5·10 = 55. Con 100 es 0,962, y la estimación es 59,62. El grupo pequeño se acerca más a la media general porque sus datos son menos informativos. Es el pooling parcial.

### Pregunta 13

Compara un modelo con θ = 0,5 exacto y otro con prior plana para siete caras en diez lanzamientos. ¿Cuál es el factor de Bayes y qué dice?

**Respuesta**: la evidencia del primero es C(10,7)/2¹⁰ = 0,117, y la del segundo es 1/11 = 0,091. El factor de Bayes del segundo frente al primero es 0,78, es decir, 1,29 a favor de la moneda justa. Es una diferencia mínima: los datos no distinguen bien. Con setenta caras en cien lanzamientos el factor pasa a 427, y con prior beta(2,2) el de siete en diez sube a 0,95. La cifra depende de la prior.

### Pregunta 14

Con prior beta(2,2), diez lanzamientos e intervalos creíbles del 90 %, la cobertura medida fue 0,894 si θ se simula desde esa misma prior y 0,720 si se simula desde beta(5,1). ¿Qué enseña esto?

**Respuesta**: que la calibración por simulación confirma que el método funciona en su propio mundo, pues 0,894 está muy cerca de 0,90. Pero si el mundo real se parece poco a la prior, la garantía en promedio se pierde y la cobertura baja. Por eso se necesitan también chequeos con datos reales y análisis de sensibilidad.

### Pregunta 15

¿Para qué sirve un chequeo predictivo previo y qué mira un chequeo predictivo posterior?

**Respuesta**: el previo simula datos solo desde la prior y la verosimilitud, antes de ver datos, para comprobar que lo que el modelo considera posible es razonable; por ejemplo, con prior beta(2,2) y diez lanzamientos, la probabilidad de 0 caras es 0,039, y la de 5, 0,126. El posterior simula datos desde la posterior predictiva y los compara con los reales mediante un estadístico elegido, para ver si el modelo reproduce rasgos importantes. Si el dato real queda en un extremo, el modelo falla en ese aspecto.

<!-- pie:inicio -->
---

<div align="center">

**[← B23 Inferencia frecuentista](../B23/README.md) · [↩ Volver a la guía del bloque B24](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B25 Regresión y causalidad →](../B25/README.md)**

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
