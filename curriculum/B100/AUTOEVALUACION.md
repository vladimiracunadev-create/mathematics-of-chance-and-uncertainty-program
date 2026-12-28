<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B100

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1052 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1052-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B99 Observatorio científico](../B99/README.md) · [↩ Volver a la guía del bloque B100](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B101 Gestión inmediata después de ganar un premio →](../B101/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B100](../../assets/diagramas/paginas/curriculum_b100_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin mirar el bloque, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

¿Por qué «el predictor funciona» no es una buena hipótesis de proyecto? Reescríbela para que sea falsable.

**Respuesta**: porque no dice qué resultado la contradiría; si el éxito la confirma y el fracaso se atribuye a la mala suerte, no afirma nada. Una versión falsable fija medida, tamaño y umbral: «con 10.000 lanzamientos simulados, el predictor reduce la puntuación de Brier al menos 0,01 respecto del baseline». Unos datos concretos podrían refutarla, y esa posibilidad es lo que la hace científica.

### Pregunta 2

¿Qué es un preregistro y por qué se escribe antes de ver los resultados?

**Respuesta**: es un documento fechado que fija hipótesis, medida, tamaño de muestra, reglas de exclusión y análisis antes de mirar los datos. Se escribe antes porque, una vez vistos los resultados, es muy fácil (y casi siempre inconsciente) ajustar la pregunta a lo que salió. El preregistro frena ese espejismo y separa el trabajo confirmatorio del exploratorio.

### Pregunta 3

¿Cuántos lanzamientos de un dado justo hay que simular para estimar P(seis) con margen de 0,01 y confianza del 95 %? ¿Y si no se supiera nada de p?

**Respuesta**: con p = 1/6, n = 1,96² · (1/6)(5/6) / 0,01² = 5.335,6, que se redondea hacia arriba a 5.336. Sin información sobre p se usa el peor caso p = 0,5 y sale 1,96² · 0,25 / 0,0001 = 9.604. Verificación: `math.ceil(1.96**2*(1/6)*(5/6)/0.01**2)` da 5336 y `1.96**2*0.25/0.01**2` da 9604 (con redondeo de coma flotante).

### Pregunta 4

Con 10.000 lanzamientos simulados y p = 1/6, ¿cuál es el error típico de la frecuencia del seis?

**Respuesta**: es la raíz de p(1 − p)/n = raíz de (1/6)(5/6)/10.000, que vale aproximadamente 0,00373. Un margen del 95 % es 1,96 · 0,00373 ≈ 0,0073. Verificación: `math.sqrt((1/6)*(5/6)/10000)` da 0,0037267…

### Pregunta 5

Si haces 20 comparaciones independientes con nivel 0,05 y ninguna diferencia es real, ¿qué probabilidad hay de obtener al menos una «significativa»? ¿Qué umbral propone Bonferroni?

**Respuesta**: la probabilidad de no equivocarse en ninguna es 0,95²⁰ ≈ 0,3585, así que la de al menos una falsa alarma es 1 − 0,3585 ≈ 0,6415. Bonferroni divide el nivel entre el número de pruebas: 0,05/20 = 0,0025. Verificación: `1-0.95**20` da 0,64151… y `0.05/20` da 0,0025.

### Pregunta 6

¿Qué es un baseline de paja y por qué es un problema?

**Respuesta**: es una referencia tan débil que cualquier método la supera, de modo que la comparación no demuestra nada. El problema es que un modelo complejo parece bueno solo porque se le comparó con un listón bajo. Un baseline honesto es una referencia simple pero difícil de batir, como la probabilidad teórica en un fenómeno aleatorio.

### Pregunta 7

En la moneda justa, un baseline siempre predice 0,5. ¿Cuál es su puntuación de Brier y cuál es el valor esperado de una alternativa que predice 0,6 tras cara y 0,4 tras cruz?

**Respuesta**: el baseline obtiene siempre (0,5 − y)² = 0,25. Para la alternativa, como el siguiente lanzamiento es independiente y sale cara con probabilidad 1/2, el error esperado con pronóstico 0,6 es 0,5 · 0,4² + 0,5 · 0,6² = 0,5 · 0,16 + 0,5 · 0,36 = 0,26; con 0,4 ocurre lo mismo por simetría. La alternativa pierde 0,01 de media. Verificación: `0.25+0.01` da 0,26 y la simulación con semilla 2024 da 0,2617.

### Pregunta 8

En la simulación con semilla 2024, la diferencia media fue 0,0117 con error típico 0,0010. ¿Qué intervalo aproximado del 95 % resulta y qué se concluye?

**Respuesta**: 0,0117 ± 1,96 · 0,0010, es decir, de 0,0097 a 0,0137. Como el intervalo no incluye el cero, la alternativa es peor que el baseline en esta muestra, lo que concuerda con el valor teórico de 0,01. Conclusión honesta: en una moneda justa no hay patrón que aprender y la complejidad extra solo añade error.

### Pregunta 9

Diferencia entre verificación y validación.

**Respuesta**: verificar es comprobar que el código y los cálculos hacen lo que se pretende, por ejemplo que la frecuencia simulada del seis queda cerca de 1/6. Validar es comprobar que el modelo representa la realidad que quiere describir. Un programa puede estar perfectamente verificado y, aun así, modelar algo que no se parece al mundo.

### Pregunta 10

¿Puede la inteligencia artificial o la computación cuántica predecir un sorteo genuinamente aleatorio? ¿Qué haces si tu proyecto parece lograrlo?

**Respuesta**: no. Si el proceso es aleatorio de verdad, no hay información previa que explotar, y ningún método supera de forma sostenida a la probabilidad teórica. Si algo parece lograrlo, lo probable es un error de código, una fuga de datos, un sesgo de selección o un generador defectuoso; se audita, se prueba con otra semilla y se busca el contraejemplo antes de creerlo.

### Pregunta 11

En una línea ficticia se inspeccionan 200 piezas y 7 salen defectuosas. Da la proporción y su intervalo normal y de Wilson del 95 %.

**Respuesta**: la proporción es 7/200 = 0,035. El intervalo normal usa error típico raíz de 0,035 · 0,965/200 ≈ 0,0130 y da de 0,0095 a 0,0605. El de Wilson da de 0,0171 a 0,0705. Con números pequeños el método importa y debe declararse. Verificación: se calculó con el código del cuarto ejemplo guiado.

### Pregunta 12

Un informe no incluye la semilla, cita «datos de internet» sin fuente y eligió la métrica después de probar tres. ¿Qué problemas hay y qué se puede afirmar?

**Respuesta**: falta de reproducibilidad (semilla), de obtención lícita y trazable de datos (fuente y licencia) y de preregistro, con tres comparaciones implícitas: el riesgo de falsa alarma sube a 1 − 0,95³ ≈ 0,1426. La reparación mínima es fijar la semilla, citar la fuente, declarar las tres métricas y corregir o repetir con la métrica elegida de antemano. Mientras tanto solo puede decirse que el resultado no es verificable, no que el modelo sea malo.

### Pregunta 13

¿Qué diferencia hay entre reproducir y replicar, y por qué ninguna clase se considera completa sin revisión independiente?

**Respuesta**: reproducir es obtener los mismos números con los mismos datos y código; replicar es llegar a conclusiones consistentes con datos nuevos y el mismo método, una prueba más fuerte. La revisión independiente aporta una mirada que no comparte los puntos ciegos del autor, y por eso encuentra fallos que él no ve; en este programa es una regla de estado, no un trámite.

<!-- pie:inicio -->
---

<div align="center">

**[← B99 Observatorio científico](../B99/README.md) · [↩ Volver a la guía del bloque B100](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B101 Gestión inmediata después de ganar un premio →](../B101/README.md)**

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
