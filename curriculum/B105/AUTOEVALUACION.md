<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B105

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1654 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1654-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B104 Inversiones, preservación y crecimiento patrimonial](../B104/README.md) · [↩ Volver a la guía del bloque B105](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B106 Seguridad personal, estafas, familia y continuidad patrimonial →](../B106/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B105](../../assets/diagramas/paginas/curriculum_b105_autoevaluacion.svg)
<!-- figura:fin -->

Preguntas del bloque «Monedas digitales, criptoactivos y custodia tecnológica». Todos los escenarios son ficticios y no constituyen asesoría financiera, tributaria ni jurídica. Intenta responder antes de leer la respuesta.

### Pregunta 1
Explica con tus palabras la diferencia entre el saldo de una cuenta bancaria y el control de una clave que mueve un criptoactivo.

**Respuesta**: el saldo bancario es una anotación de una deuda del banco contigo: tienes un derecho contra una institución, rodeado de reglas y de procedimientos de reclamo que dependen del país. Controlar una clave es tener la capacidad técnica de firmar operaciones, sin un deudor a quien reclamar. Por eso, perder la clave o ser engañado para firmar no tiene un equivalente de «llamar al banco». Cambia dónde se concentra el riesgo, no hay un modelo universalmente mejor.

### Pregunta 2
¿Cuáles son las tres capas con las que conviene analizar cualquier activo digital?

**Respuesta**: la capa jurídica (qué derecho tienes y contra quién), la técnica (quién controla las claves y qué puede fallar) y la económica (cuánto puede variar el valor, qué liquidez tiene y qué parte del patrimonio representa). Mirar solo una capa produce errores: creer que «el código es la ley», ignorar que una clave perdida no se recupera con un contrato, o fijarse en un precio sin poder acceder al activo.

### Pregunta 3
Una emisora ficticia tiene 100 unidades emitidas y reservas que valen 92. Calcula el respaldo. Si 50 unidades se canjean a la par, ¿cuánto recibiría como máximo cada unidad restante?

**Respuesta**: el respaldo es 92 ÷ 100 = 0,92, es decir, 92 %. Tras canjear 50 a la par, las reservas quedan en 92 − 50 = 42 para 100 − 50 = 50 unidades, de modo que cada una recibiría como máximo 42 ÷ 50 = 0,84. Verificación: 92 − 50 = 42 y 42 ÷ 50 = 0,84. El orden de llegada produce resultados distintos con el mismo token.

### Pregunta 4
¿Por qué un token que dice representar un local comercial no garantiza por sí mismo ningún derecho sobre el local?

**Respuesta**: porque el derecho nace de contratos, leyes y registros reconocidos, no del token. El token puede ser solo un marcador técnico. Si el contrato no existe, no es válido o no se reconoce en la jurisdicción pertinente, el token no otorga propiedad. Hay que leer los documentos jurídicos y consultar a un profesional.

### Pregunta 5
Una caída del 50 % en un precio, ¿qué subida exige para volver al punto inicial? ¿Y una caída del 30 %?

**Respuesta**: la subida necesaria es 1 ÷ (1 − caída) − 1. Para el 50 %: 1 ÷ 0,5 − 1 = 1, es decir, 100 %. Para el 30 %: 1 ÷ 0,7 − 1 ≈ 0,4286, es decir, 42,86 %. La asimetría se debe a que la subida se aplica sobre una base más pequeña.

### Pregunta 6
Con la serie ficticia 100, 112, 98, 105, 70, 84, 91, 63, 80, 95, ¿cuál es la caída máxima?

**Respuesta**: el pico previo al hundimiento es 112 y el mínimo posterior es 63. La caída máxima es 63 ÷ 112 − 1 = −0,4375, es decir, −43,75 %. El precio final (95) es solo un 5 % menor que el inicial (100), mientras que el recorrido incluyó una caída de casi 44 %. Mirar solo los extremos oculta el riesgo.

### Pregunta 7
Con p = 0,05 de compromiso por clave, independiente, ¿qué probabilidad hay de que un esquema dos de tres sea comprometido?

**Respuesta**: hace falta que al menos dos claves estén comprometidas: C(3,2)·p²·(1−p) + p³ = 3·0,0025·0,95 + 0,000125 = 0,00725, es decir, 0,725 %. Es mucho menor que el 5 % de una sola clave. Verificación con código: la suma de combinaciones da 0,00725.

### Pregunta 8
¿Qué riesgo nuevo introduce un esquema de firmas múltiples, aunque reduzca el robo?

**Respuesta**: el riesgo de quedar sin suficientes firmantes. En un dos de tres, si se pierden dos claves, nadie puede firmar. También añade complejidad operativa y de coordinación. Un buen diseño debe pensar en pérdida de acceso y en robo a la vez, y probarse periódicamente.

### Pregunta 9
Un anuncio promete 1 % diario garantizado con reinversión. ¿Por cuánto se multiplicaría el capital en 365 días y qué preguntas debes hacerte?

**Respuesta**: 1,01 elevado a 365 ≈ 37,78, es decir, el capital se multiplicaría casi por 38. Las preguntas son: de dónde saldría ese dinero, quién responde por la garantía, qué respaldo tiene, qué autorización o supervisión existe y por qué hay urgencia. Una promesa así, sin sujeto responsable ni mecanismo de cumplimiento, es una señal de alerta, aunque el cálculo por sí solo no demuestra una estafa.

### Pregunta 10
Una red cobra una comisión fija de 8 unidades. ¿Qué proporción representa al enviar 50, 500 y 5.000?

**Respuesta**: 8 ÷ 50 = 0,16 (16 %), 8 ÷ 500 = 0,016 (1,6 %) y 8 ÷ 5.000 = 0,0016 (0,16 %). Una comisión fija pesa mucho en importes pequeños. Conviene saber cómo se calcula antes de firmar, porque la operación, una vez final, no se puede deshacer.

### Pregunta 11
Con tres compras de 1 unidad a 20.000, 30.000 y 40.000, y una venta de 1,5 unidades a 50.000, calcula el resultado con el método «primero en entrar, primero en salir» y con costo promedio. ¿Qué enseña esto?

**Respuesta**: ingreso: 1,5 × 50.000 = 75.000. Con el primer método el costo es 20.000 + 0,5 × 30.000 = 35.000 y el resultado 40.000. Con costo promedio el promedio es 30.000, el costo es 45.000 y el resultado 30.000. Los métodos dan resultados distintos con los mismos hechos. Cuál es admisible depende de la norma vigente de cada jurisdicción, por lo que se consulta a un profesional. La enseñanza es que sin registros completos no se puede calcular de ningún modo.

### Pregunta 12
¿Qué diferencia hay entre una declaración del emisor, una atestación y una auditoría de las reservas de una stablecoin?

**Respuesta**: la declaración es lo que afirma el propio emisor. La atestación es una confirmación de un tercero sobre un hecho concreto en una fecha. La auditoría es un examen con alcance y método definidos, con una opinión final. Cada una responde preguntas distintas, y ninguna garantiza lo que quedó fuera de su alcance, por ejemplo deudas o liquidez posterior. Hay que leer qué se comprobó exactamente.

### Pregunta 13
Distingue privacidad legítima y ocultamiento ilícito. ¿Por qué no son lo mismo?

**Respuesta**: la privacidad legítima protege datos, seguridad física e intimidad financiera sin impedir el cumplimiento. El ocultamiento ilícito busca esconder dinero de origen ilegal o evadir obligaciones. La tecnología es neutral, y lo que cambia es el propósito y el cumplimiento. Ordenar registros y cumplir con la norma es compatible con proteger la privacidad frente a terceros.

### Pregunta 14
¿Por qué no se puede afirmar con certeza cuándo la computación cuántica obligará a migrar las firmas actuales?

**Respuesta**: porque no se sabe si, ni cuándo, existirán computadores cuánticos de la escala necesaria. Hay investigación y estándares de algoritmos alternativos, y la migración exige coordinación, pruebas y tiempo. Lo prudente es hacer un inventario de dónde se usa criptografía y qué información necesita protección a largo plazo, sin prometer plazos ni caer en el alarmismo.

<!-- pie:inicio -->
---

<div align="center">

**[← B104 Inversiones, preservación y crecimiento patrimonial](../B104/README.md) · [↩ Volver a la guía del bloque B105](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B106 Seguridad personal, estafas, familia y continuidad patrimonial →](../B106/README.md)**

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
