<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B65

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1460 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1460-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B64 Teoría de juegos](../B64/README.md) · [↩ Volver a la guía del bloque B65](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B66 Psicología del azar →](../B66/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B65](../../assets/diagramas/paginas/curriculum_b65_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, sin mirar, y solo después lee la explicación. Los casos numéricos usan datos ficticios y se comprobaron con Python.

### Pregunta 1

¿Por qué conviene describir una industria por roles y no solo por nombres de empresas?

**Respuesta**: Porque una empresa puede cumplir varios roles y cambiar de nombre o de dueño, mientras que el rol (fabrica contenido, opera, suministra datos, prueba, regula) es estable. El mapa por roles muestra dependencias y responsabilidades sin quedar obsoleto.

### Pregunta 2

Un texto afirma que «la empresa usa tal fórmula secreta para fijar sus precios». No hay documento. ¿Qué frase honesta puedes escribir?

**Respuesta**: Una del tipo «se afirma, sin documento verificable, que…; no hay información pública que lo confirme». La fórmula privada es especulación: sin fuente no puede presentarse como hecho. Además, saber que se usa un modelo no revela cómo funciona.

### Pregunta 3

Ordena de mayor a menor fuerza: foro anónimo, informe anual original, nota de prensa de la empresa, artículo de prensa especializada.

**Respuesta**: Informe anual original (primaria), nota de prensa (institucional secundaria: dice lo que la empresa comunica), artículo especializado (análisis de terceros) y foro anónimo (rumor). Cada peldaño limita el verbo que puedes usar: «el documento dice», «la entidad afirma», «según este análisis», o solo una pregunta.

### Pregunta 4

Un reparto de gasto entre cuatro proveedores es 50, 30, 10 y 10 por ciento. Calcula el índice de Herfindahl-Hirschman.

**Respuesta**: Se elevan al cuadrado y se suman: 2.500 + 900 + 100 + 100 = 3.600. Verificación: `sum(x*x for x in [50,30,10,10])` devuelve 3600. Es más concentrado que cuatro cuotas iguales, que dan 2.500.

### Pregunta 5

Si dos actores con cuotas de 20 y 30 por ciento se fusionan, ¿cuánto sube el índice?

**Respuesta**: Sube en el doble del producto de las cuotas: 2 × 20 × 30 = 1.200. Se comprueba porque (20+30)² − 20² − 30² = 2.500 − 400 − 900 = 1.200. El número describe el cambio de reparto, no dice si es lícito.

### Pregunta 6

La oferta A cobra 50.000 fijos más el 3 % de la actividad; la B, 20.000 fijos más el 4,5 %. ¿En qué volumen cuestan lo mismo?

**Respuesta**: 50.000 + 0,03x = 20.000 + 0,045x. Entonces 30.000 = 0,015x y x = 2.000.000. En ese volumen ambas cuestan 110.000. Verificación: 50000+0.03·2e6 = 110000 y 20000+0.045·2e6 = 110000. Por debajo de ese volumen es más barata la B; por encima, la A.

### Pregunta 7

En la pregunta anterior, ¿qué no captura el cálculo y por qué importa?

**Respuesta**: Captura solo cuotas lineales. No recoge plazos, costes de integración, coste de salir, calidad del soporte ni dependencia tecnológica. Un buen informe presenta el cálculo y enumera esas partes aparte, porque pueden invertir la decisión.

### Pregunta 8

Explica la diferencia entre acreditar un laboratorio y certificar un producto.

**Respuesta**: La acreditación reconoce que el laboratorio es competente para ciertas pruebas. La certificación dice que un producto concreto pasó esas pruebas en una versión y fecha dadas. Ambas tienen alcance: fuera de la norma, versión y fecha indicadas, no afirman nada.

### Pregunta 9

Un certificado es de una versión 1.2 de un software. La empresa lanza la 1.3. ¿Puedes afirmar que la 1.3 está certificada?

**Respuesta**: No. El certificado cubre lo que dice su alcance. Si la 1.3 está cubierta, debe constar en un documento; si no, la frase correcta es «no consta». Si una actualización exige nueva prueba lo decide la normativa aplicable, que se lee en su texto vigente.

### Pregunta 10

Una simulación de 4 millones de rondas, con desviación típica 5 por ronda, da un retorno de 0,9395; el declarado es 0,94. Calcula el error estándar y decide si la diferencia es sospechosa.

**Respuesta**: Raíz de 4.000.000 = 2.000, así que el error estándar es 5/2.000 = 0,0025 y el margen al 95 % ≈ 1,96·0,0025 = 0,0049. La diferencia es 0,0005, mucho menor. Es compatible con el azar. Verificación: `5/(4e6**0.5)` da 0.0025. Eso no prueba que el valor teórico sea exacto, solo que los datos no lo contradicen.

### Pregunta 11

¿Qué ocurre con el error estándar si multiplicas por 100 el número de rondas?

**Respuesta**: Se divide entre 10, porque depende de la raíz cuadrada: √100 = 10. Cien veces más datos dan un margen diez veces menor, no cien veces menor.

### Pregunta 12

Distingue estándar técnico y ley. ¿Por qué importa al leer un requisito?

**Respuesta**: Un estándar es un documento técnico versionado, publicado por una organización. Se vuelve obligatorio solo si una autoridad lo adopta. Por eso un requisito debe leerse en el texto vigente de la jurisdicción concreta y no deducirse de otra.

### Pregunta 13

¿Qué es un conflicto de interés potencial y qué hacer con él?

**Respuesta**: Es una situación en la que un papel puede torcer el juicio en otro, por ejemplo asesorar y luego certificar un mismo producto. No prueba mala conducta. Se gestiona con separación funcional, equipos distintos, registros y revisión independiente, y se describe sin acusar.

### Pregunta 14

¿Qué diferencia hay entre el matemático de juegos y el científico de datos?

**Respuesta**: El primero parte del modelo: calcula probabilidades, retorno teórico y varianza. El segundo parte de datos observados: mide, segmenta y comprueba si lo observado concuerda con lo esperado. En equipos pequeños una persona puede hacer ambos. Saber calcular un juego no permite ganarle.

### Pregunta 15

¿Por qué ni la IA ni la computación cuántica pueden predecir un sorteo genuinamente aleatorio?

**Respuesta**: Porque un sorteo aleatorio por construcción no contiene información que permita anticipar el resultado. Esas tecnologías pueden estimar probabilidades o analizar datos, pero no sustituyen la ausencia de patrón. Quien lo promete hace un reclamo comercial, no una afirmación técnica.

### Pregunta 16

Una cifra de ingresos de una empresa aparece en un informe de hace años. ¿Cómo la citarías?

**Respuesta**: Con fuente y fecha: «según el informe de tal fecha, la entidad declaró…», y con la advertencia de que debe verificarse en la fuente primaria vigente, pues la estructura de la empresa o los criterios de medida pueden haber cambiado.

<!-- pie:inicio -->
---

<div align="center">

**[← B64 Teoría de juegos](../B64/README.md) · [↩ Volver a la guía del bloque B65](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B66 Psicología del azar →](../B66/README.md)**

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
