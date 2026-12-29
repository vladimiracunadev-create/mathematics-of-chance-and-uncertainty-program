<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B39

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1778 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1778-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B38 Matemáticos de casinos](../B38/README.md) · [↩ Volver a la guía del bloque B39](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B40 Métodos históricos y fracasos →](../B40/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B39](../../assets/diagramas/paginas/curriculum_b39_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los casos son ficticios.

### Pregunta 1

Dos jugadores tienen 1600 y 1500 puntos Elo. ¿Qué probabilidad esperada tiene el primero?

**Respuesta**: la probabilidad es 1 / (1 + 10^(-100/400)) = 0,640. La del segundo es 0,360 y ambas suman uno. Verificación: `1/(1+10**((1500-1600)/400))` da 0,6401.

### Pregunta 2

Con K igual a 20, ¿cómo cambian las puntuaciones si el favorito (1600) gana y si pierde?

**Respuesta**: si gana, sube 20·(1−0,640) = 7,2 puntos (1607,2) y el rival baja a 1492,8. Si pierde, baja 20·0,640 = 12,8 puntos (1587,2) y el rival sube a 1512,8. Perder siendo favorito mueve más que ganar, porque es la sorpresa lo que se premia o se castiga.

### Pregunta 3

Cuatro caballos ficticios tienen puntuaciones 1,2, 0,8, 0,5 y 0. ¿Qué probabilidad de ganar tiene el primero?

**Respuesta**: se exponencia: 3,320, 2,226, 1,649 y 1,000, con suma 8,194. El primero tiene 3,320/8,194 = 0,405. Las cuatro probabilidades (0,405, 0,272, 0,201 y 0,122) suman uno. Verificación con `math.exp`.

### Pregunta 4

En la carrera anterior, ¿cuál es la probabilidad de que el primer caballo gane y el segundo sea segundo, con la regla secuencial simple?

**Respuesta**: 0,405 · 0,272 / (1 − 0,405) = 0,185. Se explica así: tras ganar el primero, los otros compiten con probabilidades reescaladas por 1 − 0,405. Es un supuesto del modelo, no una ley.

### Pregunta 5

Tres cuotas decimales son 2,50, 3,40 y 3,10. ¿Cuánto suman las probabilidades implícitas y qué significa?

**Respuesta**: 0,4000 + 0,2941 + 0,3226 = 1,0167. El exceso de 0,0167 es el margen incorporado al precio. Para comparar con un modelo se normaliza dividiendo entre 1,0167, y resulta 0,393, 0,289 y 0,317.

### Pregunta 6

¿Por qué el modelo de Dixon y Coles corrige solo cuatro marcadores bajos?

**Respuesta**: porque el modelo de Poisson independiente describe peor la frecuencia del 0-0, 1-0, 0-1 y 1-1. Un factor con el parámetro rho ajusta esas casillas y deja el resto igual. El parámetro se estima con datos y depende de la liga y del periodo.

### Pregunta 7

Con medias 1,5 y 1,1 y rho = −0,1, ¿cuánto vale el factor del 0-0 y cómo cambia su probabilidad?

**Respuesta**: el factor es 1 − 1,5·1,1·(−0,1) = 1,165. La probabilidad pasa de 0,0743 a 0,0865. Verificación: 0,07427·1,165 = 0,08653. Las correcciones se compensan y el total sigue siendo uno.

### Pregunta 8

¿Qué añade Glicko a Elo y qué efecto tiene en la probabilidad esperada?

**Respuesta**: añade una desviación de la valoración, que mide cuánto se desconoce la fuerza real. A mayor desviación del rival, menor factor g y probabilidad más cercana a medio. Con 1600 contra 1500 la probabilidad pasa de 0,638 (desviación 50) a 0,595 (desviación 350).

### Pregunta 9

Un modelo A da probabilidades 0,70, 0,60, 0,80, 0,55 y 0,65 y los resultados fueron 1, 0, 1, 0, 1. Calcula la medida cuadrática y compárala con la referencia que dice siempre 0,5.

**Respuesta**: los errores al cuadrado son 0,09, 0,36, 0,04, 0,3025 y 0,1225, con media 0,183. La referencia da 0,250. A es mejor, aunque con cinco eventos la conclusión no es firme. Verificación en Python.

### Pregunta 10

¿Por qué una evaluación sobre los mismos datos del ajuste es poco fiable y qué es una validación prospectiva?

**Respuesta**: porque el modelo ya vio las respuestas y puede haber memorizado el ruido, lo que se llama sobreajuste. La validación prospectiva fija el método, registra la predicción con fecha antes de que ocurra el resultado y solo después la compara. Es la prueba más exigente.

### Pregunta 11

Alguien dice que cierto grupo ganó mucho con un modelo, sin mostrar registros. ¿Qué conclusión honesta puedes sacar?

**Respuesta**: que la afirmación es «no verificable con la información disponible». Se separan tres niveles: existencia del modelo, resultados y causa de los resultados. Sin registros con fecha, método fijado de antemano, costos y replicación independiente, es un relato y no una prueba. Eso no acusa a nadie.

### Pregunta 12

¿Por qué «acertar al ganador más veces» no basta para decir que un pronóstico probabilístico es mejor?

**Respuesta**: porque un pronóstico probabilístico se juzga por su calibración y su poder de separación. Un modelo que siempre elige al favorito puede acertar mucho y estar mal calibrado. Las medidas cuadrática y logarítmica evalúan ambas cosas a la vez.

<!-- pie:inicio -->
---

<div align="center">

**[← B38 Matemáticos de casinos](../B38/README.md) · [↩ Volver a la guía del bloque B39](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B40 Métodos históricos y fracasos →](../B40/README.md)**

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
