<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B41

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2123 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2123-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B40 Métodos históricos y fracasos](../B40/README.md) · [↩ Volver a la guía del bloque B41](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B42 Loterías de Chile →](../B42/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B41](../../assets/diagramas/paginas/curriculum_b41_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Todos los formatos y cifras son ficticios; las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

En un sorteo ficticio se extraen 6 números distintos de 49. ¿Cuántos conjuntos posibles de seis números hay y por qué se divide entre 720 al pasar de secuencias a conjuntos?

**Respuesta**: hay 13.983.816. Las secuencias ordenadas son 49·48·47·46·45·44 = 10.068.347.520. Cada conjunto aparece en 6! = 720 órdenes distintos, así que 10.068.347.520 / 720 = 13.983.816. Verificación: `comb(49, 6)` da 13983816.

### Pregunta 2

¿Cuál es la probabilidad de acertar exactamente 4 números en ese formato?

**Respuesta**: casos = C(6,4)·C(43,2) = 15·903 = 13.545. Probabilidad = 13.545 / 13.983.816, cerca de 0,000969, es decir, una entre unas 1.032. Verificación: `comb(6,4)*comb(43,2)` da 13545.

### Pregunta 3

Comprueba que las probabilidades de 0 a 6 aciertos forman una distribución válida.

**Respuesta**: los casos son 6.096.454, 5.775.588, 1.851.150, 246.820, 13.545, 258 y 1. Su suma es 13.983.816, igual al total, así que las probabilidades suman 1. Verificación: la suma en Python da 13983816.

### Pregunta 4

Un compañero dice que 1-2-3-4-5-6 es menos probable que otra combinación porque «es demasiado ordenada». ¿Qué le respondes?

**Respuesta**: en un sorteo uniforme toda combinación tiene la misma probabilidad, 1/13.983.816. Parece menos probable porque hay muchas combinaciones «desordenadas» y una sola «ordenada», pero cada una por separado es igual de probable. Lo que sí puede cambiar es el reparto si muchas personas eligen patrones parecidos.

### Pregunta 5

Con 14.000.000 de boletos aleatorios, ¿cuál es el número esperado de ganadores del nivel máximo y la probabilidad de que nadie gane (modelo de Poisson)?

**Respuesta**: L = 14.000.000 / 13.983.816, cerca de 1,0012. La probabilidad de cero ganadores es e^(−L), cerca de 0,3675. Verificación: `exp(-14e6/comb(49,6))` da 0,36745.

### Pregunta 6

Con la misma venta, ¿qué fracción del premio anunciado recibe en promedio un ganador cuando hay reparto?

**Respuesta**: el factor es (1 − e^(−L)) / L, cerca de 0,6318. En promedio, dado que hay ganador, el premio por persona es alrededor del 63 % del total, porque a veces se divide. Verificación: `(1-exp(-L))/L` da 0,6318.

### Pregunta 7

¿Un pozo acumulado muy grande hace más probable acertar? Justifica.

**Respuesta**: no. La probabilidad depende solo del formato (cuántos números se eligen y de cuántos). El pozo cambia el premio potencial y, en la práctica, puede cambiar el número de boletos vendidos, lo que modifica cuántos ganadores hay, pero no la probabilidad de cada boleto.

### Pregunta 8

Un diseño paga el nivel de 3 aciertos con una suma fija. ¿Quién soporta el riesgo y qué debe prever esa parte?

**Respuesta**: lo soporta la entidad que opera, porque debe pagar la suma aunque haya más ganadores de los esperados. Debe prever reservas y estimar no solo el promedio de ganadores (para 10.000.000 de boletos, cerca de 176.504) sino también su variabilidad.

### Pregunta 9

Cuántos boletos aciertan cinco números más el adicional, si el adicional se extrae de las 43 bolas restantes, y cuántos aciertan cinco sin adicional.

**Respuesta**: con adicional hay C(6,5)·1 = 6 casos. Sin adicional quedan 258 − 6 = 252. Probabilidad de la primera categoría: 6/13.983.816, una entre 2.330.636. Verificación: `comb(6,5)*comb(43,1)` da 258 y 258 − 6 = 252.

### Pregunta 10

El registro de emisión indica 10.000.000 de boletos y la recaudación equivale a 9.990.000. ¿Cómo procede una conciliación?

**Respuesta**: la diferencia es de 10.000 boletos, el 0,1 %. Se clasifica (anulaciones, devoluciones, cobros con retraso, errores de captura), se busca evidencia de cada caso, se documenta lo que queda sin explicar y se escala. La conciliación delimita y documenta; no presupone mala fe.

### Pregunta 11

Compara el número de combinaciones de un formato de 6 entre 49 con uno de 6 entre 45.

**Respuesta**: 13.983.816 y 8.145.060. El primero tiene unas 1,7 veces más combinaciones. Verificación: `comb(49,6)/comb(45,6)` da 1,7168. Al evaluar el cambio hay que separar este efecto del de precio y premios.

### Pregunta 12

Un artículo asegura que cierta lotería real devuelve un porcentaje concreto en premios. ¿Qué haces antes de repetir esa cifra?

**Respuesta**: localizas la fuente primaria vigente (el reglamento o la norma oficial), anotas su fecha y ámbito y distingues lo que dice el texto de lo que dicen los comentaristas. Si no puedes consultarla, escribes «consulta en línea no verificada» y no afirmas la cifra.

### Pregunta 13

¿Puede una inteligencia artificial predecir los números de un sorteo genuinamente aleatorio?

**Respuesta**: no. Si el sorteo es genuinamente uniforme e impredecible, ningún modelo supera el azar. Si alguien lograra predecirlo, indicaría un fallo de diseño o de integridad que la auditoría debería detectar.

<!-- pie:inicio -->
---

<div align="center">

**[← B40 Métodos históricos y fracasos](../B40/README.md) · [↩ Volver a la guía del bloque B41](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B42 Loterías de Chile →](../B42/README.md)**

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
