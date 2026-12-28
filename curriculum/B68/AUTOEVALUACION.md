<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B68

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1360 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1360-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B67 Economía conductual](../B67/README.md) · [↩ Volver a la guía del bloque B68](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B69 Diseño digital responsable →](../B69/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B68](../../assets/diagramas/paginas/curriculum_b68_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, con lápiz y papel, y solo después lee la respuesta. Todos los datos son ficticios y las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Un cuestionario de «motivación» tiene un alfa de 0,95. ¿Basta eso para afirmar que mide bien la motivación?

**Respuesta**: no. El alfa es un coeficiente de consistencia interna, es decir, de fiabilidad. Dice que los ítems se mueven juntos, pero no que midan motivación. Pueden ser casi repetidos, pueden medir otra cosa de forma consistente y el alfa tampoco prueba que la escala sea unidimensional. Hace falta evidencia de validez: contenido, proceso de respuesta, estructura y relaciones con otras variables.

### Pregunta 2

Explica con tus palabras la diferencia entre fiabilidad y validez usando el ejemplo de una báscula.

**Respuesta**: una báscula que siempre marca 2 kg de más da números muy consistentes, por lo que es fiable, pero no pesa bien, de modo que su validez para conocer el peso es pobre. La fiabilidad pregunta por la consistencia de los números; la validez, por su significado. Una puntuación poco fiable no puede ser muy válida, pero una muy fiable puede no serlo.

### Pregunta 3

Una escala tiene desviación típica 15 y fiabilidad 0,91. Calcula el error estándar de medición y el intervalo del 95 % para un puntaje de 100.

**Respuesta**: SEM = 15 · raíz(1 − 0,91) = 15 · 0,3 = 4,5. El intervalo es 100 ± 1,96 · 4,5 = 100 ± 8,82, es decir, de 91,18 a 108,82. Verificación: `15*(1-0.91)**0.5` da 4,5. El intervalo supone error normal y de igual tamaño para todos los niveles.

### Pregunta 4

Con esa misma escala, ¿puedes afirmar que una persona con 100 puntos y otra con 104 tienen niveles distintos?

**Respuesta**: no con seguridad. La diferencia de 4 puntos es menor que el SEM de 4,5, y los dos intervalos del 95 % se solapan casi por completo. Afirmar que son distintas sería leer ruido como señal.

### Pregunta 5

Una persona pasa de 90 a 102 puntos en una escala de desviación 15 y fiabilidad 0,85. ¿Es un cambio fiable al 95 %?

**Respuesta**: el SEM es 15 · raíz(0,15) = 5,81. El error de la diferencia es raíz(2) · 5,81 = 8,22. El índice de cambio es 12/8,22 = 1,46, menor que 1,96, y el umbral de 1,96 · 8,22 = 16,1 puntos no se alcanza. El cambio es compatible con el ruido. Eso no prueba que no haya cambio; indica que este instrumento no permite afirmarlo con esa confianza. Verificación: `12/(2**0.5*15*(0.15)**0.5)` da 1,46.

### Pregunta 6

Un test tiene fiabilidad 0,60. Según Spearman-Brown, ¿qué fiabilidad se espera si se duplica con ítems equivalentes? ¿Y si se triplica?

**Respuesta**: con n = 2, r' = 2 · 0,60/(1 + 0,60) = 0,75. Con n = 3, r' = 3 · 0,60/(1 + 2 · 0,60) = 1,8/2,2 = 0,818. La mejora de añadir cada bloque es menor que la anterior, y la fórmula supone que los ítems añadidos son equivalentes a los originales, cosa que hay que justificar.

### Pregunta 7

Un coeficiente test-retest de 0,93 se obtuvo con las mismas personas. ¿Descarta que todas hayan subido varios puntos de media en la segunda aplicación?

**Respuesta**: no. La correlación mide si se mantiene el orden de las personas, no el nivel. Si todas suben cuatro puntos, la correlación puede seguir siendo muy alta. Para detectar un efecto de práctica hay que comparar las medias de las dos aplicaciones, además de correlacionarlas.

### Pregunta 8

En el modelo P = 1/(1 + e^−(θ − b)), un ítem tiene dificultad b = 0. Calcula la probabilidad de acierto para θ = 0, θ = 1 y θ = −1.

**Respuesta**: para θ = 0 el exponente es 0 y P = 1/(1 + 1) = 0,5. Para θ = 1, P = 1/(1 + e^−1) = 0,731. Para θ = −1, P = 1/(1 + e^1) = 0,269. Las dos últimas suman 1, porque la curva es simétrica alrededor de la dificultad. Verificación con `1/(1+math.exp(-1))` = 0,731.

### Pregunta 9

Un cribado tiene sensibilidad 0,90 y especificidad 0,85, y la condición afecta al 5 % de la población. ¿Cuál es el valor predictivo positivo?

**Respuesta**: en 1000 personas hay 50 con la condición y 950 sin ella. Dan positivo 45 de las primeras y 142,5 de las segundas. El valor predictivo es 45/(45 + 142,5) = 0,24. Un positivo se asocia con la condición en alrededor del 24 % de los casos. Por eso un positivo es una señal para evaluar mejor, no un diagnóstico.

### Pregunta 10

¿Qué ocurre con el valor predictivo positivo del ejercicio anterior si la prevalencia sube al 20 % y todo lo demás se mantiene?

**Respuesta**: en 1000 personas hay 200 con la condición y 800 sin ella. Dan positivo 180 y 120. El valor predictivo es 180/300 = 0,60. Cuanto más frecuente es la condición, más fiable es un positivo. La sensibilidad y la especificidad no cambian: cambia la composición del grupo.

### Pregunta 11

Una escala de ansiedad tiene media 100 y desviación 15 en su grupo de referencia. Convierte un puntaje de 115 en z, en puntuación T y en percentil aproximado.

**Respuesta**: z = (115 − 100)/15 = 1,0. La puntuación T es 50 + 10 · 1 = 60. Bajo una distribución normal, el percentil es 84,1. Si el grupo de referencia no fuera normal, habría que usar los percentiles empíricos de la muestra normativa. Y el percentil no es el porcentaje de aciertos.

### Pregunta 12

Un equipo compara las medias de dos grupos y encuentra una diferencia. ¿Qué debería comprobar antes de interpretarla?

**Respuesta**: la invarianza de medición, es decir, que el instrumento tenga la misma estructura, cargas y umbrales en ambos grupos, y la ausencia de ítems con funcionamiento diferencial relevante. Sin eso, la diferencia puede deberse a que el instrumento significa algo distinto en cada grupo. Además debería considerar si el grupo de referencia y las condiciones de aplicación eran comparables.

### Pregunta 13

Una persona obtiene un puntaje alto en un cuestionario de síntomas aplicado en un programa educativo. ¿Qué conclusiones son razonables y cuáles no?

**Respuesta**: es razonable concluir que el resultado merece una mirada más atenta y, si corresponde, derivar a un profesional habilitado siguiendo el protocolo previsto. No es razonable concluir que la persona tiene un trastorno, comunicar una etiqueta ni tomar decisiones definitivas. Un cribado orienta; el diagnóstico es un juicio clínico con más información. La comunicación debe ser cuidadosa y ofrecer vías de apoyo.

### Pregunta 14

Un grupo de personas con puntajes muy bajos en una primera medición mejora, en promedio, en la segunda sin recibir ninguna intervención. ¿Cómo se explica?

**Respuesta**: por regresión a la media. Quienes sacan puntajes extremos en una medición lo hacen en parte por el azar del error, y en la siguiente ese componente aleatorio tiende a ser menos extremo. Atribuir la mejora a una intervención sin un grupo de comparación es un error clásico en la medición longitudinal.

<!-- pie:inicio -->
---

<div align="center">

**[← B67 Economía conductual](../B67/README.md) · [↩ Volver a la guía del bloque B68](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B69 Diseño digital responsable →](../B69/README.md)**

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
