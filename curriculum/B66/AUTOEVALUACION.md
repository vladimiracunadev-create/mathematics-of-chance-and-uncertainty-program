<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B66

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1203 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1203-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B65 Empresas y proveedores](../B65/README.md) · [↩ Volver a la guía del bloque B66](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B67 Economía conductual →](../B67/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B66](../../assets/diagramas/paginas/curriculum_b66_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los casos son ficticios y no hay ninguna recomendación de juego.

### Pregunta 1

Se lanza una moneda justa y salen cinco caras seguidas. ¿Cuál es la probabilidad de que el sexto lanzamiento sea cruz? ¿Y la de que las cinco caras ocurran seguidas antes de empezar?

**Respuesta**: la del sexto lanzamiento es 1/2, porque los lanzamientos son independientes y la moneda no tiene memoria. Con la definición: P(cara en el sexto | cinco caras) = (1/64) / (1/32) = 1/2. La probabilidad de las cinco caras antes de empezar es 1/32, unos 0,031. Lo raro era la racha, no el lanzamiento siguiente. Verificación: `0.5**5` da 0.03125 y `0.5**6 / 0.5**5` da 0.5.

### Pregunta 2

Una persona dice: «Si lanzo mil veces, la proporción de caras se acerca a un medio; por tanto, después de una racha de cruces, la moneda debe compensar». ¿Qué falla?

**Respuesta**: confunde dilución con corrección. La proporción se acerca a un medio porque el exceso inicial queda diluido entre muchos lanzamientos nuevos, no porque la moneda los compense. Un exceso de 10 cruces en los primeros 20 lanzamientos pesa poco entre 10.000 lanzamientos más, sin que ninguno de ellos esté «obligado» a corregir nada. La ley de los grandes números habla de la proporción a largo plazo, no de cada lanzamiento.

### Pregunta 3

Una prueba ficticia detecta al 90 % de quienes tienen cierta condición y da falso positivo en el 9 % de quienes no la tienen. La condición afecta al 1 % de la población. Si alguien da positivo, ¿qué probabilidad hay de que la tenga?

**Respuesta**: unos 9,2 %. En mil personas, 10 tienen la condición y 9 de ellas dan positivo. De las 990 restantes, unas 89 dan positivo. Hay 98 positivos y solo 9 con la condición: 9/98 es algo más de 9 %. Con la fórmula: 0,01 · 0,9 / (0,01 · 0,9 + 0,99 · 0,09) = 0,0917. Verificación: el cálculo en Python devuelve 0.0917... La intuición que responde 90 % ignora la tasa base.

### Pregunta 4

¿Por qué es más probable ver al menos un 60 % de caras en diez lanzamientos que en cien?

**Respuesta**: porque la proporción de una muestra pequeña se dispersa más. La desviación típica de la proporción es 0,5 · raíz(1/n): 0,158 con n = 10 y 0,05 con n = 100. Las probabilidades exactas de obtener al menos 60 % de caras son 0,377 con diez lanzamientos y 0,0284 con cien. Verificación con combinaciones: `sum(comb(10,i) for i in range(6,11))/2**10` da 0.377 y el equivalente con 100 y 60 da 0.0284.

### Pregunta 5

En un grupo de 23 personas, ¿cuál es la probabilidad de que al menos dos cumplan años el mismo día? Explica por qué sorprende tanto.

**Respuesta**: unos 0,507. Se calcula la probabilidad de que todos tengan días distintos, (365/365)(364/365)…(343/365) ≈ 0,493, y se resta de 1. Sorprende porque la intuición piensa en «mi cumpleaños» y no cuenta que con 23 personas hay 253 pares posibles de coincidir. Con muchas oportunidades, lo raro para cada una se vuelve probable en conjunto.

### Pregunta 6

Un suceso tiene probabilidad de una entre un millón para cada persona de un millón de personas independientes. ¿Cuál es la probabilidad de que le ocurra a alguien?

**Respuesta**: 1 − (1 − 10⁻⁶)^1.000.000 ≈ 0,632. Es más probable que ocurra a alguien que no. Para quien lo vive parece un milagro, pero para la población es esperable. Esta es la lógica de la interpretación de eventos raros: hay que contar cuántas oportunidades había. Verificación: `1-(1-1e-6)**1_000_000` da 0.632...

### Pregunta 7

Una apuesta ficticia a cara o cruz paga 150 si sale cara y cobra 100 si sale cruz. Calcula su valor esperado. ¿Por qué podría alguien rechazarla sin cometer un error aritmético?

**Respuesta**: el valor esperado es 0,5 · 150 − 0,5 · 100 = 25. Alguien puede rechazarla si pesa cada pérdida más que cada ganancia, por aversión a las pérdidas. Con un peso ilustrativo de 2 para las pérdidas, el valor subjetivo sería 0,5 · 150 − 0,5 · 2 · 100 = −25. Rechazarla puede ser una preferencia legítima. Lo que no sería correcto es creer que su valor esperado es negativo. El factor 2 es solo un ejemplo, no una cifra universal.

### Pregunta 8

Una máquina ficticia de tres rodillos con diez símbolos equiprobables paga si salen tres símbolos premiados. ¿Qué probabilidad tiene el premio y qué probabilidad tiene un casi acierto de dos premiados y un fallo en el tercero? ¿Informa el casi acierto sobre el siguiente giro?

**Respuesta**: el premio tiene probabilidad (1/10)³ = 0,001. El casi acierto tiene (1/10)(1/10)(9/10) = 0,009, nueve veces más frecuente. Cada giro es independiente, así que el casi acierto no cambia la probabilidad del siguiente: no hay «cercanía» real, solo una sensación. Verificación: `.1*.1*.9` da 0.009.

### Pregunta 9

Alguien declara diez intervalos con confianza del 90 % y solo seis contienen el valor real. ¿Cómo lo evalúas y qué cautela debes tener?

**Respuesta**: si la confianza fuera honesta, la probabilidad de acertar seis o menos de diez sería 0,0128, algo más de un 1 %. Es un resultado improbable, y sugiere sobreconfianza. La cautela es que diez intervalos son una muestra pequeña, que no se puede etiquetar a una persona y que conviene repetir con más casos. La corrección práctica es ensanchar los intervalos. Verificación: la suma de la binomial para k de 0 a 6 con p = 0,9 da 0.0128.

### Pregunta 10

¿Qué probabilidad hay de que en veinte lanzamientos de una moneda justa aparezca al menos una racha de cinco caras seguidas? ¿Qué enseña esto sobre cómo inventamos secuencias «al azar»?

**Respuesta**: alrededor de 0,25, una de cada cuatro series. Enseña que las secuencias reales contienen rachas con más frecuencia de la que la intuición espera. Quien inventa una serie suele evitar rachas largas y alternar demasiado, y quien ve una racha real puede creer que está trucada. Verificación con programación dinámica: 0.2499 (una simulación de 200.000 series dio 0,251).

### Pregunta 11

Se dice que «el riesgo se duplica». ¿Qué pregunta debes hacer antes de alarmarte y cómo reformularías el dato?

**Respuesta**: hay que preguntar «¿de cuánto a cuánto?». Un riesgo relativo de 2 puede ser pasar de 2 a 4 de cada 1.000, una subida absoluta de 2 casos por cada mil, o de 20 a 40 de cada 100, mucho más grave. Se reformula con frecuencias naturales y con la referencia de partida. Un titular honesto da el riesgo absoluto además del relativo.

### Pregunta 12

Distingue una buena decisión de un buen resultado con un ejemplo.

**Respuesta**: una buena decisión se evalúa con lo que se sabía, las opciones disponibles y las probabilidades y valores asignados, no con el desenlace. Ejemplo ficticio: aceptar una opción con valor esperado positivo y poco riesgo es una buena decisión aunque salga mal una vez. Aceptar una opción con valor esperado negativo y salir ganando es un buen resultado, pero no una buena decisión. Confundirlas es la raíz del sesgo retrospectivo y de aprender lecciones equivocadas.

### Pregunta 13

Al promediar, por secuencia, la proporción de caras que sigue a una cara en las 14 secuencias de cuatro lanzamientos que tienen al menos una cara en las tres primeras posiciones, sale 17/42 y no 1/2. ¿Significa que la moneda tiene memoria?

**Respuesta**: no. La moneda es justa y los lanzamientos son independientes. El resultado se debe a cómo se calcula el promedio: en secuencias cortas, promediar proporciones por secuencia introduce un sesgo de selección. Si se juntan todos los lanzamientos de todas las secuencias, la proporción es 1/2. La lección es que la forma de medir puede crear un efecto aparente, por lo que hay que revisar el método antes de sacar conclusiones sobre la mano caliente. Verificación: el cálculo con fracciones da 14 secuencias y 17/42.

<!-- pie:inicio -->
---

<div align="center">

**[← B65 Empresas y proveedores](../B65/README.md) · [↩ Volver a la guía del bloque B66](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B67 Economía conductual →](../B67/README.md)**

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
