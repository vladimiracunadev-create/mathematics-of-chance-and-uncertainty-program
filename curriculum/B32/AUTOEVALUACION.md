<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B32

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1603 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1603-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B31 Optimización clásica](../B31/README.md) · [↩ Volver a la guía del bloque B32](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B33 Simulación →](../B33/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B32](../../assets/diagramas/paginas/curriculum_b32_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Una mochila tiene capacidad 10. Los objetos tienen valores 60, 50, 70, 30 y 20 y pesos 5, 4, 6, 3 y 2. ¿Cuál es el valor máximo y qué objetos lo logran?

**Respuesta**: el máximo es 120, con los objetos de valor 50 y 70 (pesos 4 y 6, total 10). Hay 32 combinaciones y ninguna otra factible supera 120. Verificación: la enumeración con `itertools.product` y la tabla de programación dinámica dan 120.

### Pregunta 2

¿Qué valor da el voraz que ordena por valor entre peso en la misma mochila? ¿Es óptimo?

**Respuesta**: da 110: entran el objeto de valor 50 (peso 4) y el de 60 (peso 5), con peso 9, y ya no cabe nada más. No es óptimo, porque el óptimo es 120. Un voraz es una heurística: no promete calidad. Verificación: razones 12,5, 12, 11,67, 10 y 10; suma 50 + 60 = 110.

### Pregunta 3

Calcula la cota superior de la relajación lineal de esa mochila y explica por qué es una cota.

**Respuesta**: tras meter los objetos de valor 50 y 60 (peso 9) queda un hueco de 1, que se llena con 1/6 del objeto de valor 70 y peso 6. Aporta 70/6 = 11,67 y la cota es 121,67. Es cota superior porque al permitir fracciones hay más soluciones disponibles, y el mejor valor de un conjunto mayor no puede ser peor. Como los valores son enteros, el óptimo no pasa de 121.

### Pregunta 4

Con una solución de 120 y una cota de 121,67, ¿cuál es la brecha relativa a la solución? ¿Y si la solución fuera 110?

**Respuesta**: para 120 es (121,67 − 120) / 120 = 1,4 %; para 110 es (121,67 − 110) / 110 = 10,6 %. Hay que decir siempre respecto a qué número se divide, porque dividir por la cota daría un porcentaje algo distinto.

### Pregunta 5

Un árbol de decisión de cinco objetos tiene 63 nodos. Con las cotas del ejemplo, *branch and bound* visita 10. ¿Qué garantiza y qué ahorra?

**Respuesta**: ahorra la visita de los 53 nodos restantes, descartados por poda. Garantiza que 120 es óptimo, porque todas las ramas podadas tenían una cota que no superaba 120. No es una heurística: la prueba de optimalidad se puede revisar nodo por nodo. Verificación: 2⁶ − 1 = 63 y el recorrido instrumentado da 10 nodos visitados.

### Pregunta 6

Ocho zonas, antenas X (1 a 4), Y (5 a 8) y G (1, 2, 3, 5, 6). ¿Cuántas antenas elige el voraz y cuántas necesita el óptimo?

**Respuesta**: el voraz elige G (cubre 5), luego Y (cubre 7 y 8) y por último X (cubre 4): tres antenas. El óptimo son dos, X e Y. Ninguna antena sola cubre las ocho zonas. El voraz pierde una antena, lo cual es compatible con su garantía, que depende del logaritmo del número de elementos.

### Pregunta 7

¿Por qué una solución fraccionaria de una relajación no se puede redondear sin más?

**Respuesta**: porque redondear puede violar restricciones (por ejemplo, superar la capacidad) o alejarse del óptimo. En el triángulo con tres aristas, la relajación pone 1/2 en cada vértice con valor 1,5, pero el mínimo entero es 2, y redondear los tres a 1 da 3. La solución fraccionaria sirve como cota e información, no como decisión.

### Pregunta 8

¿Cuántas de las 8 asignaciones posibles cumplen la fórmula «(x₁ o x₂) y (no x₁ o x₃) y (no x₂ o no x₃) y (x₁ o no x₃)»? Da un certificado.

**Respuesta**: cumplen la fórmula exactamente dos de las ocho asignaciones: (x₁ falso, x₂ cierto, x₃ falso) y (x₁ cierto, x₂ falso, x₃ cierto). Cualquiera de las dos es un certificado: basta evaluar las cuatro cláusulas.

### Pregunta 9

A la fórmula anterior se añaden las cláusulas «no x₁», «x₂» y «x₃». ¿Es satisfacible? ¿Cuántas cláusulas, como máximo, se pueden cumplir en MaxSAT?

**Respuesta**: no es satisfacible, porque «x₂» y «x₃» obligan a que x₂ y x₃ sean ciertos y entonces «no x₂ o no x₃» falla. De las siete cláusulas se pueden cumplir como máximo seis, con una única asignación: x₁ falso, x₂ cierto, x₃ falso, que solo incumple «x₃».

### Pregunta 10

Tres personas, tres tareas, costes por fila (9, 2, 7), (6, 4, 3), (5, 8, 1). ¿Cuál es la asignación más barata y su coste?

**Respuesta**: la primera persona hace la tarea 2 (coste 2), la segunda la tarea 1 (coste 6) y la tercera la tarea 3 (coste 1): total 9. Los seis totales posibles son 14, 20, 9, 10, 21 y 16. Verificación: enumeración de las 6 permutaciones.

### Pregunta 11

Explica la diferencia entre algoritmo exacto, aproximado y heurístico con un ejemplo de cada uno.

**Respuesta**: exacto: *branch and bound* en la mochila, que garantiza factibilidad y optimalidad. Aproximado: el voraz de *set cover*, con una garantía demostrada que depende del logaritmo del número de elementos. Heurístico: el voraz por razón en la mochila, que da 110 sin ninguna promesa sobre qué tan lejos está de 120. La diferencia está en lo que cada uno demuestra, no en lo que parece razonable.

### Pregunta 12

En el pentágono con aristas 0-1, 1-2, 2-3, 3-4 y 4-0, ¿qué valor alcanza la búsqueda local para maximizar las aristas cortadas y por qué ese valor es óptimo?

**Respuesta**: empezando con todos los vértices juntos (corte 0), cambiar el vértice 0 da 2 y cambiar luego el vértice 2 da 4, y ningún cambio posterior mejora. Es el óptimo porque un ciclo de longitud impar no puede cortarse del todo: la enumeración de las 32 divisiones da máximo 4. En general, un óptimo local no tiene por qué ser global.

### Pregunta 13

¿De cuántas formas se suma 10 con las cantidades 2, 3, 5 y 7, usando cada una como mucho una vez?

**Respuesta**: de dos formas: 3 + 7 y 2 + 3 + 5. La tabla de programación dinámica para sumas de 0 a 10 queda 1, 0, 1, 1, 0, 2, 0, 2, 1, 1, 2, y la última casilla es 2. Verificación: enumeración de los 16 subconjuntos.

### Pregunta 14

Un equipo informa que su método metaheurístico «encontró el mejor valor» tras 30 ejecuciones aleatorias, y solo comunica ese mejor valor. ¿Qué falta para considerarlo evidencia?

**Respuesta**: falta la distribución completa (media, mediana, peor y mejor), la semilla de cada ejecución, el tiempo, las versiones y el hardware, y la comparación con una cota para saber la brecha. Sin eso, el mejor de 30 intentos sobrevalora el método y la comparación no se puede reproducir.

<!-- pie:inicio -->
---

<div align="center">

**[← B31 Optimización clásica](../B31/README.md) · [↩ Volver a la guía del bloque B32](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B33 Simulación →](../B33/README.md)**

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
