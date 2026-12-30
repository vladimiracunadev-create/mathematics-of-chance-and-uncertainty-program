<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B57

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

**[← B56 Deportes: datos](../B56/README.md) · [↩ Volver a la guía del bloque B57](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B58 Eventos en vivo →](../B58/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B57](../../assets/diagramas/paginas/curriculum_b57_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Todos los datos son ficticios. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Un equipo tiene una media de 1,5 goles por partido. Con la distribución de Poisson, ¿cuál es la probabilidad de que marque exactamente un gol?

**Respuesta**: la fórmula es P(k) = e^(−λ) · λ^k / k!. Con λ = 1,5 y k = 1 queda e^(−1,5) · 1,5 = 0,2231 · 1,5 = 0,3347. Verificación: `exp(-1.5) * 1.5` da 0,3347.

### Pregunta 2

Con medias 1,5 (local) y 1,1 (visitante) y goles independientes, ¿cuánto vale la probabilidad del marcador 1-1?

**Respuesta**: se multiplican las probabilidades de un gol de cada equipo: 0,3347 · 0,3662 = 0,1226. Se multiplica porque, por independencia, la probabilidad conjunta es el producto de las marginales.

### Pregunta 3

Con esas mismas medias, ¿qué probabilidades de victoria local, empate y victoria visitante da el modelo? ¿Por qué suman uno?

**Respuesta**: 0,4642, 0,2577 y 0,2781. Suman uno porque los tres grupos de marcadores cubren todos los casos posibles sin solaparse (tomando un tope de 15 goles por equipo, lo que queda fuera es despreciable). Es una buena comprobación de cualquier cálculo.

### Pregunta 4

En el modelo de Dixon-Coles con ρ = −0,1 y esas medias, calcula el factor τ del marcador 0-0 y explica qué efecto tiene.

**Respuesta**: τ(0,0) = 1 − λ_local · λ_visitante · ρ = 1 − 1,5 · 1,1 · (−0,1) = 1,165. Multiplica la probabilidad del 0-0 de 0,0743 a 0,0865. Hace que el 0-0 sea más probable de lo que dice la independencia. Los otros tres marcadores corregidos (0-1, 1-0, 1-1) tienen factores 0,85, 0,89 y 1,1.

### Pregunta 5

¿Por qué, tras la corrección de Dixon-Coles, la suma de las probabilidades sigue siendo uno?

**Respuesta**: porque los aumentos del 0-0 y del 1-1 se compensan exactamente con las bajadas del 0-1 y del 1-0. Se puede comprobar numéricamente: la suma da 1,0. Además, la probabilidad de empate sube de 0,2577 a 0,2822.

### Pregunta 6

Dos equipos tienen ratings Elo 1500 y 1400. Calcula la probabilidad esperada de que gane el de 1500.

**Respuesta**: 1 / (1 + 10^((1400 − 1500)/400)) = 1 / (1 + 10^(−0,25)) = 0,6401. Verificación: `1/(1+10**(-100/400))` da 0,6401.

### Pregunta 7

Con K = 20 y esos ratings, ¿cuál es el nuevo rating del favorito si pierde? ¿Y si empata?

**Respuesta**: si pierde, 1500 + 20 · (0 − 0,6401) = 1487,2. Si empata, 1500 + 20 · (0,5 − 0,6401) = 1497,2. El cambio es proporcional a la sorpresa, así que perder cuesta más que lo que se gana al ganar (+7,2).

### Pregunta 8

Si se añade una ventaja local de 60 puntos al equipo de 1500, ¿cuánto sube la probabilidad esperada de que gane?

**Respuesta**: la diferencia efectiva pasa a 160 puntos y la probabilidad pasa de 0,6401 a 0,7153. La ventaja local se estima con datos y no es igual en todos los deportes ni en todas las ligas.

### Pregunta 9

¿Qué añade Glicko a un rating Elo y para qué sirve?

**Respuesta**: añade una desviación del rating, que mide cuánta incertidumbre hay sobre la fuerza real del equipo. Es grande si se ha jugado poco o hace mucho que no se juega. Sirve para que los equipos con pocos datos cambien más rápido y para comunicar cuánto nos fiamos de cada rating.

### Pregunta 10

Un equipo marcó 7 goles en 3 partidos (2,33 por partido) y la media de la liga es 1,35. Con un modelo jerárquico simple, peso n/(n+k) y k = 3, ¿cuál es la estimación?

**Respuesta**: el peso es 3/6 = 0,5, así que la estimación es 0,5 · 2,33 + 0,5 · 1,35 = 1,84. Con k = 10, el peso baja a 0,231 y la estimación es 1,576. A más fe en que los equipos se parecen, más se acerca al promedio.

### Pregunta 11

Calcula la puntuación de Brier de estos tres pronósticos de victoria local: (0,6; ganó), (0,5; no ganó), (0,8; ganó). ¿Y la de un baseline que siempre dice 2/3?

**Respuesta**: términos (0,6 − 1)² = 0,16, (0,5 − 0)² = 0,25 y (0,8 − 1)² = 0,04, que suman 0,45; el Brier es 0,15. El baseline da (1/3)² + (2/3)² + (1/3)² = 0,1111 + 0,4444 + 0,1111 = 0,6667, y entre tres es 0,2222. Aquí el modelo es mejor, pero con tres partidos la diferencia no es concluyente.

### Pregunta 12

¿Por qué barajar todos los partidos al azar antes de separar entrenamiento y prueba es un error en un modelo deportivo?

**Respuesta**: porque el modelo se entrenaría con partidos posteriores a algunos de los que luego pronostica. Esa información del futuro no existiría en una situación real. La evaluación sale optimista. El método correcto respeta el orden del tiempo, como en la validación rolling origin.

### Pregunta 13

Describe una validación rolling origin para una temporada con 38 jornadas, entrenando como mínimo con 10.

**Respuesta**: se entrena con las jornadas 1 a 10 y se pronostica la 11; luego con 1 a 11 y se pronostica la 12; y así hasta pronosticar la 38. La puntuación final es el promedio de todos los pronósticos, comparado con el de un baseline sobre las mismas jornadas. Nunca entra en el entrenamiento un partido posterior al que se pronostica.

### Pregunta 14

Una alineación clave juega con probabilidad 0,7. Con él, el equipo gana con 0,55; sin él, con 0,40. ¿Cuál es el pronóstico antes de conocer la alineación?

**Respuesta**: por la ley de la probabilidad total, 0,7 · 0,55 + 0,3 · 0,40 = 0,385 + 0,12 = 0,505. Cuando se confirme la alineación, el pronóstico pasará a 0,55 o a 0,40, y eso es información nueva, no un error previo.

### Pregunta 15

Un modelo complejo obtiene un Brier de 0,230 y un baseline histórico obtiene 0,229 sobre las mismas jornadas fuera de muestra. ¿Qué conclusión es honesta?

**Respuesta**: que el modelo no supera al baseline y que ese es un resultado válido, que debe documentarse. Una diferencia tan pequeña, además, cae dentro del ruido de una muestra deportiva. No se debe cambiar la métrica ni retocar el modelo con los datos de prueba hasta que gane.

### Pregunta 16

¿Qué diferencia hay entre estar calibrado y discriminar bien?

**Respuesta**: calibrar es que, entre los pronósticos de un cierto valor, la frecuencia observada coincida con ese valor. Discriminar es separar los casos con más probabilidad de los de menos. Un modelo que siempre dice la frecuencia global está calibrado, pero no discrimina. Uno que ordena bien pero exagera las probabilidades discrimina, pero no está calibrado.

<!-- pie:inicio -->
---

<div align="center">

**[← B56 Deportes: datos](../B56/README.md) · [↩ Volver a la guía del bloque B57](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B58 Eventos en vivo →](../B58/README.md)**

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
