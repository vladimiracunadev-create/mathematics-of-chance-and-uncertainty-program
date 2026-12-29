<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B95

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1702 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1702-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B94 Integridad y antifraude](../B94/README.md) · [↩ Volver a la guía del bloque B95](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B96 Derecho comparado →](../B96/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B95](../../assets/diagramas/paginas/curriculum_b95_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los datos son sintéticos.

### Pregunta 1

Explica la diferencia entre norma, auditoría y certificado.

**Respuesta**: la norma es un documento con requisitos, la auditoría es la actividad de comprobar si se cumplen y el certificado es la constancia emitida tras esa comprobación. Cada uno tiene su autor y su manera de fallar: una norma puede ser ambigua, una auditoría puede ser superficial y un certificado puede comunicarse de forma exagerada.

### Pregunta 2

Un producto «está certificado». ¿Qué cinco datos pedirías para saber qué significa?

**Respuesta**: el alcance (qué módulos y entorno), la versión exacta evaluada, el documento de referencia con su edición, el emisor con su acreditación y la fecha, además de las condiciones u observaciones. Sin ellos, la frase no se puede comprobar.

### Pregunta 3

Se revisan 50 copias al azar de un sistema en el que el 2 % tiene un defecto. ¿Qué probabilidad hay de encontrar al menos una defectuosa?

**Respuesta**: 1 − 0,98^50 = 0,6358, aproximadamente el 64 %. Verificación: `1 - 0.98**50` da 0.6358. Más de un tercio de las veces la muestra no vería ningún defecto.

### Pregunta 4

Hay 200 copias, 10 defectuosas, y se revisan 30 sin reposición. ¿Probabilidad de detectar al menos una?

**Respuesta**: la probabilidad de no ver ninguna es C(190,30)/C(200,30) = 0,1889, y la de detectar al menos una es 0,8111. Verificación: `1 - comb(190,30)/comb(200,30)` da 0.8111.

### Pregunta 5

Tras 300 pruebas independientes sin fallos, ¿qué cota superior (confianza del 95 %) puedes dar para la tasa de fallos?

**Respuesta**: p = 1 − 0,05^(1/300) = 0,00994, casi el 1 %. La regla del tres da 3/300 = 0,01. No se puede decir que la tasa sea cero. Verificación: `1 - 0.05**(1/300)` da 0.009936.

### Pregunta 6

Con 1.000 pruebas sin fallos, ¿cuál es la cota y por qué no llega a cero?

**Respuesta**: 1 − 0,05^(1/1000) = 0,00299, casi un tres por mil. Mejora, pero ninguna cantidad finita de pruebas sin fallos da cero, porque siempre existe alguna tasa pequeña compatible con no haber visto ningún fallo.

### Pregunta 7

Un dado sintético se simula 6.000 veces y se obtienen los conteos 1029, 1020, 956, 973, 976 y 1046. Calcula el estadístico de chi cuadrado y concluye con el valor crítico 11,07 (cinco grados de libertad, nivel del 5 %).

**Respuesta**: la suma de (observado − 1000)² / 1000 es (841 + 400 + 1936 + 729 + 576 + 2116)/1000 = 6,598. Como es menor que 11,07, no se rechaza el reparto uniforme. Verificación: el código del ejemplo 3 da 6.598.

### Pregunta 8

¿Por qué debe fijarse el umbral de aprobación antes de ver los datos?

**Respuesta**: si se elige después, siempre se puede hallar un umbral que apruebe cualquier resultado, y la prueba deja de discriminar. El plan de pruebas escribe el criterio de antemano para que la decisión no dependa de lo que salió.

### Pregunta 9

Un laboratorio aplica 15 pruebas independientes al 1 % a un generador correcto. ¿Probabilidad de al menos una falsa alarma?

**Respuesta**: 1 − 0,99^15 = 0,1399, casi el 14 %. Por eso una alarma aislada entre muchas pruebas debe tratarse con un procedimiento previsto, como repetir con otra muestra. Verificación: `1 - 0.99**15` da 0.1399.

### Pregunta 10

¿Qué diferencia hay entre acreditación y certificación?

**Respuesta**: se acredita a quien evalúa, reconociendo su competencia para cierto tipo de ensayos, y se certifica lo evaluado. Un informe emitido fuera del alcance acreditado del laboratorio pesa menos aunque el laboratorio sea conocido.

### Pregunta 11

Una organización tiene un sistema de gestión certificado. ¿Garantiza eso que cada versión de su software esté libre de errores?

**Respuesta**: no. Una norma de gestión evalúa procesos (control de cambios, incidentes, formación), no el comportamiento de un programa concreto. Complementa la certificación de producto, pero no la sustituye.

### Pregunta 12

Qué cuatro partes tiene una no conformidad bien redactada y pon un ejemplo de lo que no lo es.

**Respuesta**: requisito, evidencia, diferencia y gravedad. «No se registra la versión del generador en cada sesión y el requisito pide poder reconstruirla» es una no conformidad. «El sistema parece poco fiable» es una opinión sin requisito ni evidencia.

### Pregunta 13

¿Por qué una huella criptográfica ayuda a controlar versiones y qué no demuestra?

**Respuesta**: cualquier cambio mínimo altera la huella por completo, así que se detecta que lo desplegado no es lo evaluado. Pero la huella no demuestra que la versión sea correcta, solo que es la misma. Verificación: dos textos que difieren en una letra dan resúmenes SHA-256 distintos, 51cdcf10934f8935 y d2a35d7305ac1fee en sus primeros dieciséis caracteres.

### Pregunta 14

Reescribe de forma comprobable: «Nuestro sistema está certificado y es imposible de manipular».

**Respuesta**: por ejemplo, «la versión identificada con esta huella fue evaluada por un laboratorio acreditado frente a la edición indicada del documento de referencia, con el alcance descrito en el informe público». La palabra «imposible» se elimina porque ninguna evaluación finita demuestra una imposibilidad.

### Pregunta 15

Una actualización cambia el texto de un mensaje, y otra sustituye el generador de números aleatorios. ¿Cómo deberían tratarse en la auditoría de cambios?

**Respuesta**: la primera probablemente no afecta a lo certificado y basta con registrarla. La segunda afecta al núcleo de lo evaluado y exige repetir pruebas o una reevaluación. La clasificación se hace por impacto, y ante la duda se asume el impacto mayor.

<!-- pie:inicio -->
---

<div align="center">

**[← B94 Integridad y antifraude](../B94/README.md) · [↩ Volver a la guía del bloque B95](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B96 Derecho comparado →](../B96/README.md)**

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
