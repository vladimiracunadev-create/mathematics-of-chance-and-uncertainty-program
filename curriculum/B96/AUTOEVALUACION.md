<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B96

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2066 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2066-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B95 Certificación y estándares](../B95/README.md) · [↩ Volver a la guía del bloque B96](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B97 Contramedidas y política pública →](../B97/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B96](../../assets/diagramas/paginas/curriculum_b96_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Todos los territorios y normas son ficticios; las verificaciones numéricas se comprobaron con Python. Este material no es asesoría jurídica.

### Pregunta 1

Una ley ficticia de Alfa exige autorización previa para cierto sorteo. Un reglamento del mismo Estado dice que basta un aviso, y la ley no delega nada. ¿Cuál se aplica y por qué?

**Respuesta**: se aplica la ley. Tiene rango superior y el reglamento no puede contradecirla. Si la ley hubiera delegado expresamente en el reglamento la fijación de excepciones, el reglamento sería un desarrollo válido. La conclusión depende de leer el texto de la ley, así que se anota como pendiente de fuente primaria.

### Pregunta 2

¿Qué cuatro ejes necesita una afirmación jurídica para ser comprobable?

**Respuesta**: territorio, fecha, autoridad y texto. Sin territorio no se sabe dónde vale; sin fecha, cuándo; sin autoridad, quién puede decidir; y sin texto oficial es solo una opinión. Si falta un dato, se anota «desconocido».

### Pregunta 3

Hoy es el 20 de diciembre de 2026. Una fuente fue consultada el 15 de marzo de 2026. ¿Cuántos días de antigüedad tiene?

**Respuesta**: 280 días. Se restan las fechas. Verificación: `(date(2026,12,20) - date(2026,3,15)).days` devuelve 280.

### Pregunta 4

Una norma ficticia estuvo vigente del 1 de enero de 2025 al 30 de junio de 2026, ambos días incluidos. ¿Estaba vigente el 1 de julio de 2026?

**Respuesta**: no. La condición es inicio ≤ fecha ≤ fin y esa fecha es posterior al fin. Verificación: la comparación `date(2025,1,1) <= date(2026,7,1) <= date(2026,6,30)` da `False`. Aun así habría que revisar si existe una disposición transitoria que prolongue la norma para hechos anteriores.

### Pregunta 5

¿En qué se diferencian una licencia y una concesión?

**Respuesta**: la licencia autoriza a un particular a ejercer una actividad bajo condiciones. La concesión traslada, por un tiempo y con condiciones, la gestión de un servicio o bien público a un tercero. Como los sistemas usan los términos de forma distinta, se identifica la figura leyendo el instrumento y no el nombre.

### Pregunta 6

Un sitio dice «estamos licenciados». ¿Es evidencia suficiente de que es legal en Alfa? Explica qué harías.

**Respuesta**: no. Es una declaración del propio operador. Habría que identificar qué autoridad concede licencias para Alfa, buscar el registro oficial, anotar el alcance, el periodo y la fecha de la búsqueda. Si no aparece, se escribe «no encontrado en el registro consultado el [fecha]», que no equivale a «no tiene licencia».

### Pregunta 7

Distingue fuente primaria, secundaria y terciaria con un ejemplo de cada una.

**Respuesta**: la primaria es el texto oficial de la norma, por ejemplo la publicación en el boletín oficial. La secundaria comenta o analiza esa fuente, como un manual o un artículo. La terciaria resume secundarias, como una enciclopedia o una tabla comparativa. Cuanto más lejos del texto oficial, más pasos de interpretación pueden introducir errores.

### Pregunta 8

¿Por qué comparar dos sistemas por la palabra «autorización» puede inducir a error?

**Respuesta**: porque la misma palabra puede designar figuras distintas: en un sistema una autorización previa, en otro una comunicación posterior. El método funcional compara la solución a un mismo problema, por ejemplo el control de quién ofrece el servicio, no el rótulo.

### Pregunta 9

Una matriz tiene 3 territorios y 4 temas. Ocho celdas tienen fuente primaria con fecha. ¿Cuál es la cobertura y qué mide?

**Respuesta**: hay 3 × 4 = 12 celdas y la cobertura es 8/12 = 2/3, es decir, unos 66,7 %. Mide cuánto del trabajo está respaldado por evidencia fechada, no cuánto del derecho se ha entendido. Verificación: `8/12` da 0,666…

### Pregunta 10

Un contrato elige los tribunales de Beta, pero el consumidor vive en Alfa. ¿Prevalece siempre la cláusula?

**Respuesta**: no necesariamente. Las cláusulas de ley aplicable y de foro tienen límites cuando chocan con normas imperativas, como algunas de protección del consumidor. Qué prevalece depende de la norma y de la fecha, y debe verificarse en la fuente primaria.

### Pregunta 11

¿Por qué la clase de fiscalidad se remite a B102 en vez de calcular impuestos?

**Respuesta**: porque la fiscalidad depende de residencia, tipo de ingreso, norma vigente y fecha, y exige un tratamiento especializado. Esta clase solo enseña a reconocer que la pregunta es tributaria y a derivarla, sin dar tasas ni reglas generales que podrían ser falsas.

### Pregunta 12

Una sentencia ficticia anula una multa por falta de motivación. ¿Se puede concluir que la actividad multada es legal?

**Respuesta**: no. La decisión resuelve un caso concreto y anula esa multa por ese defecto. Al leer una sentencia se separan hechos, normas, razonamiento y fallo, y se distingue lo que se decide de lo que se dice de paso. Generalizar de más es un error frecuente.

### Pregunta 13

¿Qué diferencia hay entre «no encontré la norma» y «la norma no existe»?

**Respuesta**: no encontrar un dato en una búsqueda es un resultado parcial. Se anota qué se buscó, dónde y cuándo, y la fila queda como «consulta en línea no verificada» o «sin evidencia». Afirmar que no existe exigiría una fuente primaria que lo muestre.

<!-- pie:inicio -->
---

<div align="center">

**[← B95 Certificación y estándares](../B95/README.md) · [↩ Volver a la guía del bloque B96](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B97 Contramedidas y política pública →](../B97/README.md)**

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
