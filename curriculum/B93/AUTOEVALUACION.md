<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B93

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2150 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2150-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B92 Criptografía](../B92/README.md) · [↩ Volver a la guía del bloque B93](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B94 Integridad y antifraude →](../B94/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B93](../../assets/diagramas/paginas/curriculum_b93_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los datos son sintéticos y los ejercicios se refieren a generadores propios o de laboratorio.

### Pregunta 1

Un generador entrega 10.000 bits, con 5.100 unos. Aplica la prueba de frecuencia: calcula la suma $S$, el estadístico $z$ y el valor p. ¿Qué concluyes al nivel 0,01?

**Respuesta**: convertidos los bits en más y menos uno, $S = 5100 - 4900 = 200$. La desviación típica bajo la nula es $\sqrt{10000}=100$, así que $z=2{,}0$. El valor p es $\operatorname{erfc}(2/\sqrt{2})=0{,}0455$. Al nivel 0,01 no se rechaza la nula, y al nivel 0,05 sí. La conclusión honesta es «resultado dudoso»; conviene repetir con más datos. Verificación: `math.erfc(2/math.sqrt(2))` da 0,0455.

### Pregunta 2

Con 5.025 unos en 10.000 bits, ¿cuánto vale el valor p? ¿Qué diferencia práctica hay con la pregunta anterior?

**Respuesta**: $S=50$, $z=0{,}5$, valor p de 0,617. No hay ninguna señal. La diferencia está en que 5.100 unos ya queda a dos desviaciones típicas del centro, mientras que 5.025 queda a media. La desviación típica de la suma crece solo como $\sqrt{n}$, y por eso desviaciones del uno por ciento ya se notan con diez mil bits.

### Pregunta 3

Una secuencia de 100 bits tiene 42 unos, 58 ceros y 52 rachas. ¿Cuántas rachas se esperan y qué dice la prueba?

**Respuesta**: la media es $2\cdot42\cdot58/100+1=49{,}72$. La varianza es $(\mu-1)(\mu-2)/(n-1)=23{,}484$ y la desviación típica, 4,85. El estadístico es $z=(52-49{,}72)/4{,}85=0{,}47$ y el valor p, 0,638. Las 52 rachas son compatibles con la hipótesis nula. Verificación: se reproduce con el código del ejemplo 2 de la guía.

### Pregunta 4

La secuencia 0101…01 de cien bits tiene 50 unos y 50 ceros. ¿Qué dice la prueba de frecuencia y qué dice la de rachas?

**Respuesta**: la de frecuencia da $S=0$, $z=0$ y valor p de 1: perfecta. La de rachas ve 100 rachas, el máximo posible, frente a unas 51 esperadas ($2\cdot50\cdot50/100+1=51$). Esa diferencia es enorme y la nula se rechaza con claridad. Lección: cada prueba mira una propiedad distinta, y aprobar una no dice nada de la otra.

### Pregunta 5

Un dado se tira 600 veces y sale 88, 109, 107, 94, 105 y 97 veces cada cara. Calcula el chi cuadrado y decide al nivel 0,05.

**Respuesta**: se esperan 100 por cara. Los sumandos $(O-E)^2/E$ son 1,44; 0,81; 0,49; 0,36; 0,25 y 0,09, y la suma es 3,44 con 5 grados de libertad. El valor p es 0,632 y el valor crítico al nivel 0,05 es 11,07. No se rechaza la nula. Verificación: se calcula con la función de la cola de chi cuadrado o con una tabla.

### Pregunta 6

¿Por qué una prueba chi cuadrado sobre los 256 valores de un byte con solo mil datos no es fiable?

**Respuesta**: porque cada categoría espera $1000/256 \approx 3{,}9$ datos, por debajo de la regla práctica de cinco. En ese régimen, la distribución real del estadístico se aparta de la teórica y los valores p no son de fiar. Con 256 categorías, la regla pide al menos $5\cdot256=1280$ datos. Soluciones: recoger más datos, agrupar categorías (por ejemplo, mirar solo el bit más significativo) o usar una prueba exacta.

### Pregunta 7

Se aplican diez pruebas independientes al nivel 0,05 a un generador ideal. ¿Cuál es la probabilidad de al menos una falsa alarma? ¿Y con cien pruebas?

**Respuesta**: $1-0{,}95^{10}=0{,}401$, es decir, un 40 por ciento. Con cien pruebas, $1-0{,}95^{100}=0{,}994$, es decir, casi seguro. Por eso un fallo aislado entre muchas pruebas no basta para condenar un generador. Verificación: `1-0.95**10` da 0,4013.

### Pregunta 8

Los diez valores p ordenados son 0,001; 0,006; 0,009; 0,012; 0,035; 0,045; 0,21; 0,38; 0,57; 0,86. ¿Cuántos hallazgos declaran Bonferroni y Benjamini-Hochberg al nivel 0,05?

**Respuesta**: con Bonferroni, el umbral es $0{,}05/10=0{,}005$ y solo 0,001 lo cumple: un hallazgo. Con Benjamini-Hochberg se compara el valor en la posición $i$ con $0{,}05\,i/10$. El cuarto, 0,012, es menor que 0,020 y cumple, y el quinto, 0,035, no cumple 0,025. Se declaran cuatro hallazgos. Los criterios responden a preguntas distintas: uno controla cualquier error, el otro la proporción de falsos descubrimientos.

### Pregunta 9

Explica por qué un resultado «no se rechaza» con mil bits dice mucho menos que con cien mil bits. Apóyate en la potencia ante una frecuencia de unos de 0,51.

**Respuesta**: la potencia de la prueba de frecuencia al nivel 0,05 ante un sesgo de 0,51 es de 0,097 con mil bits, 0,516 con diez mil y prácticamente 1 con cien mil. Con mil bits, la prueba deja pasar el 90 por ciento de los generadores con ese defecto, así que no rechazar es poco informativo. Con cien mil bits, no rechazar permite afirmar que un sesgo de ese tamaño habría sido visto casi siempre.

### Pregunta 10

Calcula las entropías de Shannon y mínima de una moneda con probabilidad 0,6 de cara. ¿Cuál es la relevante para estimar la dificultad de adivinar el valor?

**Respuesta**: $H=-(0{,}6\log_2 0{,}6+0{,}4\log_2 0{,}4)=0{,}971$ bits. $H_{\min}=-\log_2 0{,}6=0{,}737$ bits. Para quien siempre apuesta por lo más probable, la medida relevante es la mínima, porque describe el peor caso. Siempre se cumple $H_{\min}\le H$. Verificación: `-math.log2(0.6)` da 0,737.

### Pregunta 11

El generador $x\to(5x+3)\bmod 64$ con semilla 1 recorre los 64 valores una vez por ciclo. ¿Qué valor tiene el chi cuadrado sobre 8 intervalos de ocho valores y qué enseña?

**Respuesta**: cada intervalo recibe exactamente 8 datos por ciclo y el chi cuadrado vale 0. Es una uniformidad demasiado perfecta para ser azar genuino, y además el generador es completamente predecible. Enseña dos cosas: que un valor extremadamente bajo del estadístico también es sospechoso y que aprobar pruebas de frecuencia no equivale a ser impredecible.

### Pregunta 12

Fijas la semilla 2024 y tiras un dado simulado diez veces; luego repites con la misma semilla. ¿Qué ocurre y qué implica para la reproducibilidad y para la seguridad?

**Respuesta**: salen exactamente las mismas diez tiradas, a saber 4, 2, 6, 5, 3, 2, 6, 4, 6, 3. Para un experimento, es una ventaja: cualquiera puede repetirlo. Para un sistema de seguridad, es un riesgo grave: si la semilla es conocida, toda la salida es conocida. Por eso las semillas de laboratorio se anotan y las de seguridad no se fijan ni se publican.

### Pregunta 13

Una autocorrelación con retardo uno de 0,0065 en mil datos, y otra de 0,305 en otra serie de mil datos. ¿Qué umbral aproximado usas y qué concluyes?

**Respuesta**: el umbral aproximado es $1{,}96/\sqrt{1000}=0{,}062$. La primera queda muy por debajo: sin señal de dependencia lineal. La segunda es unas cinco veces el umbral, lo que indica dependencia clara entre valores consecutivos. Salvedad: la autocorrelación solo detecta relaciones lineales y un solo retardo no agota las posibilidades.

### Pregunta 14

Resume en tres frases lo que debe decir un buen informe de auditoría de aleatoriedad.

**Respuesta**: debe decir qué se auditó y con cuántos datos, qué pruebas se eligieron de antemano y con qué corrección por multiplicidad; qué resultados salieron, con sus valores p y no solo un «pasa o no pasa»; y qué defectos habría detectado la auditoría (potencia) y qué queda fuera. Una frase modelo: «No se detectaron desviaciones en 100.000 bits con estas pruebas; un sesgo de frecuencia del uno por ciento habría sido detectado casi siempre; no se evaluó la impredecibilidad».

### Pregunta 15

¿Puede un modelo de inteligencia artificial predecir los resultados de un sorteo genuinamente aleatorio? ¿Qué cabe decir de las suites de pruebas y la impredecibilidad?

**Respuesta**: no. Un sorteo genuinamente aleatorio no es predecible con ninguna técnica, ni estadística, ni de aprendizaje automático, ni cuántica. Si un modelo parece acertar, lo más probable es que el generador tuviera un defecto o que la evaluación estuviera mal hecha. En cuanto a las suites, miden parecido con el azar ideal y no impredecibilidad: aprobarlas no demuestra seguridad.

<!-- pie:inicio -->
---

<div align="center">

**[← B92 Criptografía](../B92/README.md) · [↩ Volver a la guía del bloque B93](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B94 Integridad y antifraude →](../B94/README.md)**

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
