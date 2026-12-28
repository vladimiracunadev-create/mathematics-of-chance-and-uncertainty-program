<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B15

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1025 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1025-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B14 Condensación combinatoria](../B14/README.md) · [↩ Volver a la guía del bloque B15](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B16 Probabilidad clásica →](../B16/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B15](../../assets/diagramas/paginas/curriculum_b15_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los sistemas descritos son ficticios.

### Pregunta 1

Un servicio se prueba con 4 factores de niveles 3, 3, 2 y 2. ¿Cuántas configuraciones completas hay y cuántos pares de niveles hay que cubrir con fuerza dos?

**Respuesta**: la tabla completa tiene 3·3·2·2 = 36 configuraciones. Los pares se cuentan por cada pareja de factores multiplicando sus niveles: 9 + 6 + 6 + 6 + 6 + 4 = 37. Verificación: sumar `a*b` sobre `combinations([3,3,2,2], 2)` da 37.

### Pregunta 2

¿Cuál es la cota inferior de filas de un arreglo de fuerza dos para esos mismos cuatro factores? ¿Por qué?

**Respuesta**: 9. Cada fila cubre un único par de niveles de dos factores dados, y los dos factores de tres niveles tienen 3·3 = 9 pares distintos, así que hacen falta al menos 9 filas. Un generador voraz obtuvo 9, de modo que alcanza la cota en este caso.

### Pregunta 3

Con 13 factores de tres niveles, ¿cuántas configuraciones completas hay y cuántos pares hay que cubrir? ¿Cuántos pares cubre una sola prueba?

**Respuesta**: 3^13 = 1.594.323 configuraciones. Hay C(13, 2) = 78 parejas de factores y 9 combinaciones por pareja, es decir 702 pares. Una prueba cubre un par por cada pareja de factores, o sea 78. Por eso 702/78 = 9 es la cota inferior, y en la práctica un generador voraz obtuvo 20 pruebas.

### Pregunta 4

Explica la diferencia entre un arreglo ortogonal y un arreglo de cobertura.

**Respuesta**: en un arreglo ortogonal cada combinación de niveles de t columnas aparece exactamente el mismo número de veces. En un arreglo de cobertura basta con que aparezca al menos una vez. El segundo es más flexible, admite niveles distintos por factor y suele necesitar menos filas, pero pierde las propiedades estadísticas del equilibrio exacto.

### Pregunta 5

En 10 factores binarios, ¿cuántas combinaciones hay que cubrir con t = 2, t = 3 y t = 4? ¿Cuántas configuraciones completas hay?

**Respuesta**: con t = 2, C(10, 2)·2² = 45·4 = 180. Con t = 3, C(10, 3)·2³ = 120·8 = 960. Con t = 4, C(10, 4)·2⁴ = 210·16 = 3.360. La tabla completa tiene 2^10 = 1.024 configuraciones. Verificación con `math.comb`. Nota que el número de combinaciones por cubrir con t = 4 ya supera al de configuraciones completas, pero cada fila cubre muchas a la vez.

### Pregunta 6

Con tres factores de tres niveles, ¿cuántos tríos de niveles cubre un arreglo de 9 filas como máximo y cuántos tríos hay en total? ¿Qué implica para los fallos de tres factores?

**Respuesta**: nueve filas cubren como máximo 9 tríos distintos, y hay 3³ = 27 tríos posibles. Es decir, un tercio. Un fallo que exija tres niveles concretos a la vez tiene una probabilidad de 9/27 de estar contenido en el arreglo si ese trío no se eligió expresamente. Por eso, si hay sospecha de interacciones de tres factores, hay que subir la fuerza o usar fuerza variable.

### Pregunta 7

Una regla dice que el sistema S2 no funciona en móvil. ¿Cómo cambia el objetivo de cobertura en el sistema de la pregunta 1?

**Respuesta**: se prohíbe el par (S2, móvil), de modo que los pares cubribles son 36 y no 37. Las configuraciones prohibidas son las que contienen ese par: 1·3·1·2 = 6, por lo que quedan 30 de las 36. El objetivo pasa a ser cubrir esos 36 pares posibles. Verificación: enumerar con `product` y filtrar da 30.

### Pregunta 8

Una prueba aleatoria elige los tres factores de tres niveles al azar. ¿Con qué probabilidad contiene un par concreto de niveles? ¿Y con 9 pruebas independientes, al menos una vez?

**Respuesta**: la probabilidad por prueba es 1/9. Con 9 pruebas independientes, 1 − (8/9)^9 ≈ 0,654, es decir, un 65 por ciento. Un arreglo de 9 filas lo cubre con seguridad. Verificación: `1-(8/9)**9` da 0,6536.

### Pregunta 9

¿Cuántas pruebas aleatorias independientes hacen falta para tener al menos 95 por ciento de probabilidad de contener un par concreto?

**Respuesta**: hay que cumplir (8/9)^n ≤ 0,05. Con n = 25, (8/9)^25 ≈ 0,0526, no basta. Con n = 26, ≈ 0,0468, sí. Hacen falta 26 pruebas. El valor sale de n ≥ ln(0,05)/ln(8/9). Esto vale para un par concreto y pruebas independientes.

### Pregunta 10

Un campo acepta edades de 18 a 65 años, ambas incluidas. Indica las particiones de equivalencia y los valores límite que probarías.

**Respuesta**: hay tres particiones: menores de 18 (inválida), de 18 a 65 (válida) y mayores de 65 (inválida). Los valores límite son 17, 18, 65 y 66. Hay 65 − 18 + 1 = 48 edades válidas. Con 18 se detecta un «mayor que» escrito en lugar de «mayor o igual que», cosa que una edad central como 40 jamás revelaría.

### Pregunta 11

Se generan 24 mutantes y el conjunto de pruebas mata 18. ¿Cuál es la puntuación de mutación y qué debes revisar antes de decir que las pruebas son débiles?

**Respuesta**: 18/24 = 0,75, o 75 por ciento. Antes de concluir nada hay que revisar los 6 mutantes vivos, porque algunos pueden ser equivalentes al programa original, y esos no se pueden matar. Los datos del ejemplo son inventados.

### Pregunta 12

Un conjunto completo de 1.000 pruebas de 30 segundos se sustituye por un arreglo de 25 pruebas. ¿Cuánto tiempo se ahorra y qué se pierde?

**Respuesta**: 1.000·30 s = 30.000 s, que son 8 horas y 20 minutos. 25·30 s = 750 s, que son 12,5 minutos. Se ahorra casi todo el tiempo, pero se renuncia a cobertura de combinaciones de más factores y a configuraciones concretas. Si ese riesgo es aceptable es una decisión de ingeniería, no una cuenta.

### Pregunta 13

¿Por qué no conviene combinar dos valores inválidos en una misma prueba negativa?

**Respuesta**: porque el sistema suele detenerse en el primer error que encuentra. El segundo valor inválido queda enmascarado y no se sabe si se controla bien. Cada entrada inválida se prueba sola, con el resto de valores válidos.

### Pregunta 14

Si falla la fila 7 de un arreglo de fuerza dos, ¿cómo ayuda el arreglo a localizar la causa?

**Respuesta**: se buscan los pares de niveles de la fila 7 que no aparecen en ninguna fila que pasa. Esos pares son los sospechosos. Si un par solo aparece en la fila 7, es el primer candidato. Para confirmarlo, se diseñan pruebas nuevas que contengan ese par con el resto de niveles distintos. Si el fallo depende de tres factores, puede que el par no baste para explicarlo.

<!-- pie:inicio -->
---

<div align="center">

**[← B14 Condensación combinatoria](../B14/README.md) · [↩ Volver a la guía del bloque B15](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B16 Probabilidad clásica →](../B16/README.md)**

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
