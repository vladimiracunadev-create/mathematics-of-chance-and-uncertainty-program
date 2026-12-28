<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B60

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

**[← B59 eSports y virtuales](../B59/README.md) · [↩ Volver a la guía del bloque B60](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B61 Matemática de operadores →](../B61/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B60](../../assets/diagramas/paginas/curriculum_b60_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, con papel y sin mirar la guía, y solo después lee la respuesta. Todos los mercados y cifras son sintéticos. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Un contrato binario ficticio paga 1 si el evento ocurre y 0 si no. Se negocia con compra a 0,60 y venta a 0,64. Calcula el precio medio y el spread.

**Respuesta**: el precio medio es (0,60 + 0,64) / 2 = 0,62 y el spread es 0,64 − 0,60 = 0,04. Verificación: `(0.60+0.64)/2` da 0,62 y la resta da 0,04 salvo redondeo.

### Pregunta 2

Con esos mismos precios, ¿por qué no es del todo correcto decir que «la probabilidad es 62 %»?

**Respuesta**: porque comprar cuesta 0,64 y vender rinde 0,60. Quien cree menos de 0,60 no compra y quien cree más de 0,64 no vende, así que el precio solo acota la creencia a un rango. Además la lectura supone neutralidad al riesgo y ausencia de comisiones. El 62 % es una aproximación central, no un hecho.

### Pregunta 3

Si el contrato «sí» se vende a 0,64 y el contrato «no» a 0,40, ¿cuánto suman y qué indica esa suma?

**Respuesta**: suman 1,04. En un mercado sin fricciones sumarían cerca de 1. El 0,04 sobrante es el costo conjunto de comprar ambos lados, por spread, comisiones o desacuerdo. Normalizando, 0,64 / 1,04 = 0,6154 y 0,40 / 1,04 = 0,3846, que sí suman 1.

### Pregunta 4

Un libro sintético ofrece 100 contratos a 0,64, 80 a 0,65, 120 a 0,67 y 200 a 0,70. ¿Cuánto cuesta comprar 250 de inmediato y cuál es el precio medio?

**Respuesta**: 100 a 0,64 cuestan 64; 80 a 0,65 cuestan 52; los 70 restantes a 0,67 cuestan 46,9. Total 162,9, y el precio medio es 162,9 / 250 = 0,6516. Verificación con un bucle en Python: 162,9.

### Pregunta 5

En la pregunta anterior, ¿cuánto es el deslizamiento respecto de comprar todo al mejor precio?

**Respuesta**: comprar 250 a 0,64 costaría 160. La diferencia 162,9 − 160 = 2,9 es el deslizamiento. Muestra que el spread cotizado subestima el costo de una orden grande.

### Pregunta 6

Pronósticos 0,9, 0,6, 0,2 y 0,7, con resultados 1, 1, 0 y 0. Calcula la puntuación de Brier y compárala con decir siempre 0,5.

**Respuesta**: los cuadrados son 0,01, 0,16, 0,04 y 0,49; su promedio es 0,175. Decir siempre 0,5 da 0,25. Por tanto estos pronósticos superan a la ignorancia total, aunque cuatro datos son pocos para concluir calidad.

### Pregunta 7

¿Qué significa que una regla de puntuación sea propia y por qué importa en un mercado?

**Respuesta**: una regla es propia cuando la mejor estrategia para quien pronostica es declarar su creencia real. Importa porque, si no lo fuera, convendría exagerar o suavizar probabilidades para obtener mejor nota, y las cifras dejarían de reflejar lo que la gente cree. Brier y logarítmica son propias.

### Pregunta 8

Un creador automático usa la función de costo con b = 100 y dos resultados. ¿Cuál es el precio inicial y la pérdida máxima?

**Respuesta**: el precio inicial es 0,5 porque las cantidades son iguales. La pérdida máxima es b por ln 2 = 100 por 0,6931 = 69,31. Verificación: `100*log(2)` da 69,3147.

### Pregunta 9

Con ese creador, alguien compra 50 contratos del primer resultado. ¿Cuánto paga y a qué precio queda el mercado?

**Respuesta**: paga C(50, 0) − C(0, 0) = 97,41 − 69,31 = 28,09, un promedio de 0,5619 por contrato. El precio sube a e^0,5 / (e^0,5 + 1) = 0,6225. Cada compra encarece la siguiente, y esa subida sustituye al libro de órdenes.

### Pregunta 10

Un creador cotiza 0,48 y 0,52 en un evento que cree de 50 %. Si el 10 % de los clientes conoce el desenlace, ¿gana o pierde en promedio por operación?

**Respuesta**: contra un cliente sin información gana 0,02; contra uno informado pierde 0,48. El promedio es 0,9 por 0,02 menos 0,1 por 0,48 = −0,030, así que pierde. Es selección adversa: las operaciones que le llegan están sesgadas hacia quien sabe más.

### Pregunta 11

¿Qué mitad de spread deja a ese creador en equilibrio cuando la fracción informada es 0,10?

**Respuesta**: debe cumplirse (1 − π) por s = π por (0,5 − s), lo que da s = 0,5 por π = 0,05. Cotizaría 0,45 y 0,55. Verificación numérica: 0,9 por 0,05 − 0,1 por 0,45 = 0, en el modelo simplificado.

### Pregunta 12

¿Por qué se dice que la legalidad de un mercado y la calidad informativa de su precio son preguntas distintas?

**Respuesta**: la legalidad depende de la jurisdicción, la fecha y el texto vigente de la norma, y se resuelve leyendo fuentes jurídicas. La calidad informativa depende de datos, calibración y comparación con alternativas, y se resuelve con estadística. Un mercado puede estar prohibido y ser muy informativo, o permitido y producir números pobres.

### Pregunta 13

Un evento se redacta como «subirá la temperatura el fin de semana». Señala dos problemas y propón una mejora.

**Respuesta**: no define la medida, la fuente, el lugar ni el umbral, y «el fin de semana» no fija fechas exactas. Una mejora verificable sería: «la estación Y registrará una temperatura máxima superior a 30 grados el día 15, según su informe oficial publicado antes de la fecha de cierre». Hay que prever además qué ocurre si el informe se corrige después.

<!-- pie:inicio -->
---

<div align="center">

**[← B59 eSports y virtuales](../B59/README.md) · [↩ Volver a la guía del bloque B60](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B61 Matemática de operadores →](../B61/README.md)**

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
