<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B83

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1297 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1297-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B82 Razonamiento matemático](../B82/README.md) · [↩ Volver a la guía del bloque B83](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B84 IA adversarial y robustez →](../B84/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B83](../../assets/diagramas/paginas/curriculum_b83_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los datos son sintéticos, salvo los valores planetarios, que son aproximados y deben verificarse con una fuente primaria.

### Pregunta 1

Dibuja el árbol de (x + 2) · x − 3, cuenta sus nodos y evalúalo en x = 3.

**Respuesta**: la raíz es la resta. Su hijo izquierdo es el producto, cuyos hijos son la suma (de x y 2) y la hoja x. Su hijo derecho es la hoja 3. Hay siete nodos: tres operadores y cuatro hojas. Con x = 3: 3 + 2 = 5, 5 · 3 = 15, 15 − 3 = 12. Verificación: `(lambda x: (x+2)*x-3)(3)` devuelve 12.

### Pregunta 2

¿Por qué la regresión simbólica puede dar una fórmula que ajusta perfectamente y no es una ley?

**Respuesta**: porque busca entre un número enorme de fórmulas y, con suficiente libertad, alguna acomoda los datos por casualidad, incluido el ruido. Un ajuste solo mira hacia atrás. Una ley debe además mantenerse con datos nuevos, respetar las unidades, ser razonablemente simple y sobrevivir a pruebas diseñadas para refutarla.

### Pregunta 3

Con los datos de y = 2x² + 1 más ruido de desviación 0,5, los errores de prueba fueron 5,741 (recta), 0,324 (parábola) y 0,215 (grado seis). ¿Qué modelo elegirías y por qué?

**Respuesta**: la parábola. El gran salto de error ocurre entre la recta y la parábola, de 5,741 a 0,324. El grado seis gana solo 0,109 a cambio de cuatro parámetros más, y además extrapola mal. Verificación: 0,324 − 0,215 = 0,109 y 7 − 3 = 4 parámetros.

### Pregunta 4

En el mismo experimento, la ley verdadera vale 33 en x = 4. La parábola predice 35,09 y el grado seis predice 260,23. ¿Qué enseña esto?

**Respuesta**: que un menor error de prueba dentro del rango no garantiza buena extrapolación. El grado seis tiene mejor error en [−2, 2] pero se dispara fuera del rango, donde la parábola, que capta la estructura, queda cerca. Verificación: 2·4² + 1 = 33.

### Pregunta 5

¿Es dimensionalmente correcta la fórmula T = 2π · L · g para el periodo del péndulo, con L en metros y g en metros por segundo al cuadrado?

**Respuesta**: no. L · g tiene unidades de metros cuadrados por segundo al cuadrado, que no son segundos. La fórmula correcta usa la raíz de L entre g, cuyo cociente da segundos al cuadrado. Con L = 1 m y g ≈ 9,81 m/s², T ≈ 2,0061 s. Verificación: `2*math.pi*math.sqrt(1/9.81)`.

### Pregunta 6

Con operadores +, −, ·, / y hojas x y 1, ¿cuántas expresiones hay con exactamente tres operadores?

**Respuesta**: 5.120. Hay 5 formas de árbol (número de Catalan de 3), 4³ = 64 formas de elegir operadores y 2⁴ = 16 formas de elegir las cuatro hojas: 5 · 64 · 16 = 5.120. Verificación: `comb(6,3)//4 * 4**3 * 2**4` devuelve 5120.

### Pregunta 7

¿Por qué en la fórmula y = a · b · x no se pueden identificar a y b por separado?

**Respuesta**: porque solo importa el producto a·b. Con x = 5 y y = 30, los pares (2, 3), (1, 6) y (3, 2) dan todos 30. Se soluciona reparametrizando con una constante c = a·b, de modo que y = c · x y c = 6.

### Pregunta 8

Con valores aproximados de Marte (semieje 1,524 UA, periodo 1,881 años), ¿cómo contrastas T² = a³ y qué concluyes?

**Respuesta**: a³ = 3,5396 y T² = 3,5382. La diferencia relativa es de aproximadamente 0,04 %. La ley supera esta prueba, pero cuatro planetas no demuestran nada de forma definitiva y los datos son aproximados. Verificación: `1.524**3` y `1.881**2`.

### Pregunta 9

Un polinomio de grado cuatro pasa exactamente por los cinco números ficticios 12, 7, 31, 3 y 25 de un sorteo y predice 382 para el sexto. ¿Qué concluyes sobre predecir sorteos?

**Respuesta**: que el error cero en los datos solo refleja que hay tantos parámetros como puntos. El valor 382 es imposible en un sorteo de 1 a 49, lo que muestra que no había estructura que aprender. Ni la inteligencia artificial ni la computación cuántica predicen un sorteo genuinamente aleatorio. Verificación con fracciones exactas: la interpolación de Lagrange da 382 en t = 6 y 1.542 en t = 7.

### Pregunta 10

¿Qué cuatro preguntas haces antes de aceptar una fórmula candidata?

**Respuesta**: primera, si respeta las unidades; segunda, cuánto error tiene con datos que no vio; tercera, qué pasa fuera del rango de ajuste; cuarta, si supera a una línea base clásica bien ajustada. Si alguna respuesta es «no lo sé», todavía no hay conclusión.

### Pregunta 11

¿Por qué es importante contar cuántas fórmulas se probaron al juzgar la mejor?

**Respuesta**: porque con millones de candidatas es esperable que alguna ajuste bien por azar. Es el problema de las comparaciones múltiples. Cuanto mayor sea el esfuerzo de búsqueda, más exigente debe ser la validación con datos reservados y más conviene repetir con otras semillas.

### Pregunta 12

¿Por qué un resultado negativo es un resultado válido?

**Respuesta**: porque dice, con datos, menú de operadores y presupuesto concretos, que no se encontró una fórmula mejor que la línea base. Esa información evita repetir esfuerzos y protege contra el autoengaño. Debe documentarse con las condiciones de la búsqueda.

<!-- pie:inicio -->
---

<div align="center">

**[← B82 Razonamiento matemático](../B82/README.md) · [↩ Volver a la guía del bloque B83](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B84 IA adversarial y robustez →](../B84/README.md)**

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
