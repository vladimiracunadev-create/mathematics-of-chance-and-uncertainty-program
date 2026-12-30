<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B61

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2224 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2224-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B60 Mercados de predicción](../B60/README.md) · [↩ Volver a la guía del bloque B61](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B62 Economía de plataformas →](../B62/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B61](../../assets/diagramas/paginas/curriculum_b61_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python y los casos son ficticios.

### Pregunta 1

Tres resultados exclusivos tienen cuotas decimales 2,10, 3,40 y 3,60. Calcula el overround.

**Respuesta**: la suma de probabilidades implícitas es 1/2,10 + 1/3,40 + 1/3,60 = 0,47619 + 0,29412 + 0,27778 = 1,04809. El overround es 1,04809 menos 1, es decir, 4,81 por ciento. Verificación: `sum(1/c for c in (2.10,3.40,3.60))` da 1,04809.

### Pregunta 2

Normaliza las probabilidades implícitas de la pregunta anterior. ¿Por qué esa normalización no es «la verdad»?

**Respuesta**: se divide cada una entre 1,04809: 0,45434, 0,28062 y 0,26503, que suman uno. Es una convención proporcional; existen otras maneras de repartir el exceso (por ejemplo, restar lo mismo a cada una) que dan cifras algo distintas, y ninguna puede probarse correcta solo con las cuotas.

### Pregunta 3

Un juego paga 0 con probabilidad 0,52, 1 con 0,30, 2 con 0,13, 5 con 0,04 y 20 con 0,01 por unidad apostada. Calcula el RTP y la ventaja.

**Respuesta**: RTP = 0·0,52 + 1·0,30 + 2·0,13 + 5·0,04 + 20·0,01 = 0,96. La ventaja es 1 - 0,96 = 0,04, es decir, cuatro por ciento. Verificación con fracciones exactas: la suma da 24/25.

### Pregunta 4

Para el mismo juego, calcula la desviación típica de un pago y la desviación típica del hold en diez mil jugadas.

**Respuesta**: E[X²] = 0,30 + 0,52 + 1,00 + 4,00 = 5,82; varianza = 5,82 - 0,96² = 4,8984; desviación típica = 2,2132. En n = 10.000 jugadas, el hold tiene desviación típica 2,2132/100 = 0,0221, unos 2,2 puntos porcentuales.

### Pregunta 5

En diez mil jugadas de ese juego se observa un hold del siete por ciento. ¿Es una desviación alarmante respecto del cuatro por ciento esperado?

**Respuesta**: la diferencia es 0,03 y la desviación típica del hold es 0,0221, de modo que son 1,36 desviaciones típicas. Eso ocurre con frecuencia por azar; no es motivo para sospechar. Un valor fuera de la banda aproximada de -0,3 a 8,3 por ciento sí se saldría de lo habitual.

### Pregunta 6

¿Por qué un hold del nueve por ciento en mil jugadas puede ser menos sospechoso que uno del siete por ciento en diez mil?

**Respuesta**: porque la desviación típica del hold depende del número de jugadas: con mil es 0,0700 y con diez mil es 0,0221. El nueve por ciento son 0,71 desviaciones típicas; el siete por ciento son 1,36. La muestra pequeña tolera diferencias mayores. Verificación: (0,09-0,04)/(2,2132/√1000) = 0,71.

### Pregunta 7

Un fondo común ficticio recauda 100.000 unidades con takeout del 16 %. Los ganadores apostaron 20.000. ¿Cuánto cobra cada unidad apostada a ellos? ¿Cuánto si hubieran apostado 40.000?

**Respuesta**: se reparten 84.000. Con 20.000 apostadas el pago por unidad es 4,2; con 40.000, 2,1. El operador cobra 16.000 en ambos casos; la incertidumbre del pago recae sobre quienes juegan.

### Pregunta 8

Un operador recibe 1.000, 1.500 y 500 unidades en los resultados A, B y C, con cuotas 2,10, 3,40 y 3,60. ¿Cuál es el resultado del operador en cada escenario y cuál es la exposición máxima?

**Respuesta**: recauda 3.000. Si gana A paga 2.100 y gana 900; si gana B paga 5.100 y pierde 2.100; si gana C paga 1.800 y gana 1.200. La exposición máxima es la pérdida de 2.100 si gana B, a pesar de que las cuotas tengan overround positivo.

### Pregunta 9

Dos apuestas con desviación típica 2,21 cada una tienen correlación 0, 0,5 y 1. ¿Cuál es la desviación típica de su suma en cada caso?

**Respuesta**: es σ·√(2(1+ρ)): 3,13 con ρ = 0, 3,83 con ρ = 0,5 y 4,43 con ρ = 1. Con correlación perfecta no hay ningún beneficio de combinar las apuestas. Verificación: (2·2,2132²·(1+ρ))**0,5.

### Pregunta 10

¿Qué reserva cubriría el 99 % de los casos en diez mil jugadas del juego de ejemplo bajo una aproximación normal? ¿Qué limitación tiene ese cálculo?

**Respuesta**: con z = 2,326, la reserva es 2,326·221,32 - 400 = unas 115 unidades. La limitación es que la aproximación normal puede subestimar las colas largas, sobre todo con pocas jugadas y premios altos, y que no considera liquidez ni costos.

### Pregunta 11

Si el RTP real de un juego fuera 0,98 en lugar de 0,96 en un millón de unidades apostadas y los costos fueran de 25.000, ¿qué le pasa al beneficio?

**Respuesta**: con RTP 0,96 el ingreso es 40.000 y el beneficio 15.000; con RTP 0,98 el ingreso es 20.000 y el beneficio es -5.000. Una diferencia de dos puntos convierte un beneficio en pérdida, por eso las pruebas de estrés buscan los supuestos más sensibles.

### Pregunta 12

Explica la diferencia entre ventaja, hold y beneficio neto. ¿Por qué no se pueden comparar directamente?

**Respuesta**: la ventaja es una cifra teórica que sale de las reglas; el hold es un resultado observado en una muestra de jugadas, con su azar; el beneficio neto es una cifra contable que incluye costos, impuestos y reservas. Provienen de tres lentes distintas, con bases y periodos distintos, así que comparar sus porcentajes sin precisar eso conduce a conclusiones falsas.

### Pregunta 13

Una ficha afirma «retorno de hasta el 98 %». ¿Qué tres preguntas harías antes de usar esa cifra?

**Respuesta**: ¿es un máximo o un promedio?, ¿a qué base se refiere (apostado, depositado) y qué periodo o muestra cubre?, ¿cuál es la fuente y qué norma o documento la respalda en esa jurisdicción y fecha? Sin esas respuestas la cifra no es comparable con otras.

<!-- pie:inicio -->
---

<div align="center">

**[← B60 Mercados de predicción](../B60/README.md) · [↩ Volver a la guía del bloque B61](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B62 Economía de plataformas →](../B62/README.md)**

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
