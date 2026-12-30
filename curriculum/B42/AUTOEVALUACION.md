<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B42

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2305 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2305-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B41 Loterías: diseño](../B41/README.md) · [↩ Volver a la guía del bloque B42](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B43 Loterías de América →](../B43/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B42](../../assets/diagramas/paginas/curriculum_b42_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Los casos son ficticios y las verificaciones numéricas se comprobaron con Python. Ninguna pregunta pide datos oficiales: esos se consultan en la fuente primaria vigente.

### Pregunta 1

Un compañero dice: «La Polla cambió la ley del Kino». Señala qué capas se están mezclando y cómo reformularías la frase para que se pueda verificar.

**Respuesta**: se mezclan al menos tres capas: el operador («la Polla»), el producto («el Kino») y la norma («la ley»). Además se afirma un cambio sin decir cuál, cuándo ni en qué nivel. Una versión verificable sería: «El texto N, de tipo T, publicado en la fecha F, modifica el artículo A del reglamento del juego J». Cada pieza lleva su fuente primaria y su fecha de consulta. Si alguna no se puede comprobar, se rotula como no verificada.

### Pregunta 2

¿Por qué es un error explicar un sorteo antiguo con el texto vigente hoy de una norma? ¿Cómo se evita?

**Respuesta**: es un anacronismo. La norma pudo cambiar entre el sorteo y hoy, de modo que el texto actual no es el que regía entonces. Se evita reconstruyendo el historial normativo y asignando a cada hecho la versión vigente en su fecha. Esa reconstrucción se anota en una ficha de evidencia con fechas de publicación y de entrada en vigor.

### Pregunta 3

Ordena de mayor a menor jerarquía, en un esquema general, estos tres textos: reglamento de un juego, ley, decreto. ¿Qué advertencia debes añadir?

**Respuesta**: en un esquema general, la ley está por encima del decreto y el decreto por encima del reglamento. Si dos textos chocan, prevalece el de nivel superior. La advertencia es que la jerarquía concreta depende del ordenamiento de cada país y debe verificarse en las fuentes jurídicas. Este esquema ayuda a pensar, pero no es una opinión jurídica.

### Pregunta 4

En un juego ficticio se eligen seis números distintos entre cuarenta. ¿Cuántas jugadas distintas existen y cuál es la probabilidad de acertar los seis?

**Respuesta**: el orden no importa, así que se usa el coeficiente binomial C(40, 6) = 40! / (6! · 34!) = 3.838.380. Solo una jugada coincide con las seis extraídas. La probabilidad es 1 entre 3.838.380, cerca de 0,00000026. Verificación: `math.comb(40, 6)` devuelve 3838380.

### Pregunta 5

En el mismo juego, ¿cuántas jugadas aciertan exactamente cinco números y cuál es su probabilidad?

**Respuesta**: hay que elegir cinco de los seis números extraídos, que son C(6, 5) = 6 formas, y un número de los treinta y cuatro restantes, que son 34 formas. Total: 6 · 34 = 204 jugadas. La probabilidad es 204 / 3.838.380, es decir, cerca de 0,0000531. Verificación: `comb(6,5)*comb(34,1)` da 204.

### Pregunta 6

Comprueba que la tabla de aciertos exactos del juego ficticio cubre todas las jugadas. Las cantidades son 1.344.904, 1.669.536, 695.640, 119.680, 8.415, 204 y 1 para cero a seis aciertos. ¿Cuánto suman?

**Respuesta**: la suma es 3.838.380, igual a C(40, 6). Esa igualdad es una prueba de coherencia del conteo: si no coincidiera, habría un error en alguna fila. Verificación: `sum(comb(6,k)*comb(34,6-k) for k in range(7))` da 3838380. Y la probabilidad de acertar al menos tres es (119.680 + 8.415 + 204 + 1) / 3.838.380 = 128.300 / 3.838.380, cerca de 3,34 %.

### Pregunta 7

Con precio de 500 pesos y premios fijos ficticios (seis aciertos, 500.000.000; cinco, 2.000.000; cuatro, 20.000; tres, 1.000), calcula el valor esperado por jugada y el retorno por boleto.

**Respuesta**: se suma cada premio por su probabilidad. Seis aciertos aportan unos 130,26; cinco, unos 106,29; cuatro, unos 43,85; tres, unos 31,18. El total es de 311,58 pesos. Dividido entre el precio, 500, da un retorno de 0,6232, o sea 62,32 %. Que sea menor que uno es una propiedad de diseño del juego ficticio. Verificación con Python: 311,5846 y 0,6232.

### Pregunta 8

Si se vendieran un millón de jugadas del juego anterior, ¿cuánto se recaudaría y cuánto se pagaría en premios, en promedio? ¿Qué te dice de la coherencia del cálculo?

**Respuesta**: se recaudarían 500.000.000 pesos. En promedio se pagarían unos 311.584.575 pesos, que es el 62,32 % de lo recaudado. Coincide con el retorno por boleto, y esa concordancia es la comprobación de coherencia esperada. Se trata de un promedio: en una realización concreta, sobre todo por el premio mayor, el pago puede ser muy distinto.

### Pregunta 9

Una serie ficticia de doce sorteos tiene los números 1, 2, 3, 4, 5, 6, 8, 9, 9, 10, 11 y 12. El recuento de filas es doce. ¿Está bien la serie? ¿Qué harías?

**Respuesta**: no está bien, aunque el recuento coincida. Falta el sorteo 7 y el 9 está duplicado: el hueco y el duplicado se compensan en el conteo. La validación correcta compara el conjunto observado con el esperado y busca repetidos. No se corrige a mano: se vuelve a la fuente primaria, se averigua qué ocurrió con el 7 y con el 9 y se anota el resultado con la fecha de la revisión. Verificación: la diferencia de conjuntos da [7] y los repetidos dan [9].

### Pregunta 10

Una norma ficticia tiene tres versiones, A, B y C, con plazos de reclamo de treinta, sesenta y noventa días. Un sorteo cae en el tramo de vigencia de B. ¿Qué plazo corresponde y qué error evitas?

**Respuesta**: corresponde el plazo de B, sesenta días. El error que se evita es aplicar la versión más reciente, la C, y concluir que la persona tenía noventa días, lo cual podría cambiar la conclusión sobre si un reclamo fue oportuno. La afirmación completa es: «según la versión B, vigente en la fecha del sorteo, el plazo era de sesenta días», acompañada de su fuente y de la fecha de consulta.

### Pregunta 11

Separa hecho, interpretación y juicio en esta frase ficticia: «Según el reglamento, los premios no reclamados pasan a un fondo, lo que demuestra que el sistema es injusto».

**Respuesta**: «según el reglamento, los premios no reclamados pasan a un fondo» es un hecho solo si se cita el artículo vigente. «Lo que demuestra» introduce una interpretación: hay que argumentar por qué ese destino sería problemático. «El sistema es injusto» es un juicio de valor, que puede defenderse pero no se deduce solo del hecho. Se reescribe de forma neutral citando el artículo, la fecha y la fuente, y el resto se discute aparte.

### Pregunta 12

Un amigo asegura haber encontrado «números calientes» en una serie histórica y propone usarlos. ¿Qué respondes?

**Respuesta**: en un sorteo genuinamente aleatorio los resultados son independientes, y las rachas aparecen por azar cuando se miran en retrospectiva. Un patrón hallado a posteriori no predice el próximo sorteo, ni con estadística, ni con inteligencia artificial ni con computación cuántica. Lo razonable es sospechar del sesgo de buscar patrones. Este programa no ofrece recomendaciones de apuesta.

### Pregunta 13

Quieres descargar una serie de resultados publicada por una fuente. Indica tres cosas que anotas antes de analizarla y una cosa que no haces.

**Respuesta**: anotas la condición de uso declarada por la fuente, la fecha de captura y el formato (con la versión de reglas a la que corresponde). No sorteas controles técnicos, no usas credenciales ajenas ni incorporas datos personales. Que un dato sea técnicamente alcanzable no lo hace utilizable. Con esas anotaciones, otra persona puede repetir tu análisis, que es lo que se llama reproducibilidad.

<!-- pie:inicio -->
---

<div align="center">

**[← B41 Loterías: diseño](../B41/README.md) · [↩ Volver a la guía del bloque B42](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B43 Loterías de América →](../B43/README.md)**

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
