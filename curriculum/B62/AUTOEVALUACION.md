<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B62

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2017 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2017-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B61 Matemática de operadores](../B61/README.md) · [↩ Volver a la guía del bloque B62](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B63 Gestión de riesgo institucional →](../B63/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B62](../../assets/diagramas/paginas/curriculum_b62_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Todas las cifras son ficticias y las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Una plataforma tiene un costo fijo mensual de 120.000. Cada usuario paga 8 y cuesta 3,2. ¿Cuál es el margen por usuario y cuántos usuarios hacen falta para el equilibrio?

**Respuesta**: el margen de contribución es 8 menos 3,2, es decir 4,8. El equilibrio es 120.000 dividido entre 4,8, que da 25.000 usuarios. Verificación: `120000 / (8 - 3.2)` devuelve `25000.0`.

### Pregunta 2

Con los mismos datos, ¿cuál es el resultado mensual con 20.000 usuarios y con 40.000?

**Respuesta**: con 20.000 es 20.000 por 4,8 menos 120.000, o sea menos 24.000 (pérdida). Con 40.000 es 192.000 menos 120.000, o sea 72.000 (ganancia). Verificación: `20000*4.8-120000` da `-24000.0` y `40000*4.8-120000` da `72000.0`.

### Pregunta 3

Calcula el costo medio por usuario con 50.000 usuarios y explica por qué nunca bajará de 3,2.

**Respuesta**: el costo medio es 120.000 entre 50.000 más 3,2, es decir 2,4 más 3,2, que da 5,6. No baja de 3,2 porque el costo fijo repartido, aunque se haga cada vez más pequeño, es siempre positivo, y el costo variable por usuario se paga siempre. Verificación: `120000/50000 + 3.2` da `5.6`.

### Pregunta 4

Por una plataforma circulan 2.000.000 al mes. La comisión es del 12 %. ¿Cuál es el ingreso por comisión y qué error comete quien llama «ingreso» a los 2.000.000?

**Respuesta**: el ingreso por comisión es 12 % de 2.000.000, o sea 240.000. Quien llama ingreso al volumen mezcla dinero que circula con dinero que se retiene y exagera el negocio. Verificación: `2_000_000*0.12` da `240000.0`.

### Pregunta 5

Con esa comisión, un costo de procesar pagos del 2 % del volumen, 5.000 reclamaciones de 6 cada una y 120.000 de costo fijo, ¿cuál es el resultado y qué porcentaje del volumen representa?

**Respuesta**: 240.000 menos 40.000 menos 30.000 menos 120.000 es 50.000. Eso es 50.000 entre 2.000.000, es decir el 2,5 % del volumen. Verificación: `240000-40000-5000*6-120000` da `50000` y `50000/2_000_000` da `0.025`.

### Pregunta 6

Una operación tiene una tasa de error del 0,5 % sobre 1.000.000 de operaciones y cada error cuesta 6 resolverlo. ¿Cuánto cuesta en total y por qué es un costo variable?

**Respuesta**: hay 5.000 errores y el costo es 5.000 por 6, que son 30.000. Es variable porque crece con el número de operaciones: si las operaciones se duplican y la tasa se mantiene, el costo también se duplica. Verificación: `1_000_000*0.005*6` da `30000.0`.

### Pregunta 7

¿Cuántas parejas posibles hay en una red de 100 usuarios, y por qué esa cifra no es el valor de la red?

**Respuesta**: 100 por 99 entre 2 son 4.950 parejas. Es un recuento de conexiones posibles, no de conexiones usadas. En una red real casi nadie interactúa con casi nadie, y el valor depende de qué conexiones aportan algo. Verificación: `100*99//2` da `4950`.

### Pregunta 8

Cuatro plataformas tienen cuotas de 40, 30, 20 y 10 por ciento. Calcula el índice que suma los cuadrados de las cuotas y di qué ocurre si las dos pequeñas se fusionan.

**Respuesta**: 1.600 más 900 más 400 más 100 da 3.000. Tras la fusión las cuotas son 40, 30 y 30 y el índice es 1.600 más 900 más 900, o sea 3.400: sube 400. Si ese valor es motivo de preocupación depende de umbrales que fija cada autoridad y que deben consultarse en la fuente primaria. Verificación: `sum(x*x for x in [40,30,30])` da `3400`.

### Pregunta 9

¿Qué cuatro preguntas sirven para leer un impuesto sin conocer la tarifa, y por qué la base importa tanto como el porcentaje?

**Respuesta**: hecho generador (qué situación lo activa), sujeto (quién lo debe), base (sobre qué cantidad se calcula) y periodo (cuándo y cada cuánto). La base importa porque un mismo porcentaje aplicado a bases definidas de forma distinta, por ejemplo ingreso bruto o neto, da cifras muy diferentes. La tarifa concreta debe verificarse en el texto vigente de la jurisdicción.

### Pregunta 10

Define externalidad con un ejemplo y explica qué significa internalizarla.

**Respuesta**: es un costo o beneficio que recae en un tercero y que el precio no recoge. Ejemplo: el humo de una fábrica que perjudica a los vecinos. Internalizarla es lograr que quien la causa la tenga en cuenta, por ejemplo mediante una norma, un impuesto o una responsabilidad. Cada vía tiene costos propios y no hay una única solución.

### Pregunta 11

Separa en hecho, interpretación y supuesto: «Se procesaron 1.000.000 de operaciones; el modelo es rentable; la tasa de error seguirá en 0,5 %».

**Respuesta**: el primer enunciado es un hecho, porque se puede comprobar con registros. El segundo es una interpretación, porque es una lectura de los datos y depende de cómo se definan ingresos y costos. El tercero es un supuesto, porque se da por cierto algo futuro que nadie ha comprobado. Un buen análisis pide evidencia para el hecho, argumentos para la interpretación y pruebas de sensibilidad para el supuesto.

### Pregunta 12

Una métrica dice «0,5 % de errores». ¿Qué falta para que sea transparente?

**Respuesta**: falta el denominador y la definición. Hay que aclarar 0,5 % de qué (operaciones, usuarios o importes), qué cuenta como error, en qué periodo y cómo se midió. También conviene publicar sus límites. Sin eso, la cifra luce pero no informa.

<!-- pie:inicio -->
---

<div align="center">

**[← B61 Matemática de operadores](../B61/README.md) · [↩ Volver a la guía del bloque B62](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B63 Gestión de riesgo institucional →](../B63/README.md)**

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
