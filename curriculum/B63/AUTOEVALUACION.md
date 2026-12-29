<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B63

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1726 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1726-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B62 Economía de plataformas](../B62/README.md) · [↩ Volver a la guía del bloque B63](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B64 Teoría de juegos →](../B64/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B63](../../assets/diagramas/paginas/curriculum_b63_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los datos son sintéticos.

### Pregunta 1

Un informe dice «VaR al 99 % a un día: 274 mil». ¿Significa que la pérdida máxima de un día es 274 mil?

**Respuesta**: no. Es un umbral que, según el modelo, se supera solo en alrededor de uno de cada cien días. No dice cuánto se pierde cuando se supera. Además, la cifra depende del nivel de confianza, del horizonte, de los datos y del método, de modo que sin esos datos la frase está incompleta.

### Pregunta 2

Con las pérdidas diarias (en miles) menos 120, menos 85, menos 60, menos 45, menos 30, menos 22, menos 15, menos 10, menos 5, 0, 8, 15, 25, 40, 55, 70, 95, 140, 210 y 380, calcula el VaR y el ES históricos al 90 %, tomando como VaR la segunda peor pérdida.

**Respuesta**: la cola del 10 % de veinte datos son los dos peores: 380 y 210. El VaR es 210 y el ES es el promedio, (380 + 210) / 2 = 295. Verificación: `s = sorted(l, reverse=True); s[1]` da 210 y `sum(s[:2])/2` da 295.0.

### Pregunta 3

Si en la pregunta 2 el peor día fuera 900 en vez de 380, ¿qué ocurre con el VaR y con el ES?

**Respuesta**: el VaR sigue en 210 porque el borde de la cola no cambió. El ES sube a (900 + 210) / 2 = 555. Muestra que el VaR no ve lo que pasa más allá del umbral y el ES sí.

### Pregunta 4

Dos posiciones tienen riesgos diarios aislados de 72 mil y 80 mil, con correlación 0,2. ¿Cuál es la desviación del conjunto y el VaR al 99 % con la normal?

**Respuesta**: la desviación es la raíz de 72² + 80² + 2·0,2·72·80, que da unos 117,8 mil. Con el cuantil 2,326, el VaR es unos 274 mil. Verificación: el código del ejemplo 2 devuelve 117847 y 274154.

### Pregunta 5

Con los datos de la pregunta 4, ¿qué pasa con el VaR si la correlación sube a 0,9 y por qué importa?

**Respuesta**: la desviación pasa a unos 148,2 mil y el VaR a unos 344,7 mil, alrededor de un 26 % más, sin que cambien las posiciones. Importa porque las correlaciones tienden a subir en las crisis, de modo que la diversificación estimada en calma se sobreestima justo cuando más se necesita.

### Pregunta 6

Dos préstamos independientes pierden 100 cada uno con probabilidad 4 %. ¿Cuánto vale el VaR al 95 % de cada uno, el de la cartera conjunta y qué muestra?

**Respuesta**: cada préstamo tiene 4 % de probabilidad de perder, menor que el 5 % de la cola, así que su VaR es 0. La probabilidad de al menos un impago es 1 − 0,96² = 7,84 %, mayor que 5 %, de modo que el VaR conjunto es 100, mayor que 0 + 0. El VaR no es subaditivo. El ES conjunto es 103,2, menor que la suma 160, y sí lo es.

### Pregunta 7

Un modelo de VaR al 99 % se prueba con 250 días y tiene 5 excepciones. ¿Basta para rechazarlo?

**Respuesta**: no necesariamente. Se esperan 2,5 excepciones y la probabilidad de ver 5 o más con un modelo correcto es de 10,8 %, no despreciable. Con 8 o más la probabilidad sería 0,4 %, lo que sí levanta sospechas. Verificación con la binomial de n = 250 y p = 0,01.

### Pregunta 8

Calcula el índice de Herfindahl-Hirschman de una cartera con participaciones 40 %, 25 %, 15 %, 10 % y 10 %, y el número efectivo de componentes.

**Respuesta**: 0,16 + 0,0625 + 0,0225 + 0,01 + 0,01 = 0,265, que multiplicado por diez mil da 2.650. El número efectivo es 1 / 0,265, unos 3,77. La cartera se comporta como si tuviera menos de cuatro clientes iguales.

### Pregunta 9

Una exposición de 30 millones, con probabilidad de incumplimiento de 2 % y pérdida dado el incumplimiento de 60 %, ¿qué pérdida esperada tiene?

**Respuesta**: 30 × 0,02 × 0,6 = 0,36 millones. Es la pérdida esperada, que se cubre con reservas o con precio; la desviación posible alrededor de ese valor es la pérdida inesperada y se respalda con capital.

### Pregunta 10

¿Por qué se dice que un cambio en un modelo también es un riesgo y qué lo gobierna?

**Respuesta**: porque modificar datos, parámetros o código puede mover una cifra sin que el mundo haya cambiado, o introducir un error. La gobernanza de cambios define quién propone, quién evalúa, quién aprueba y cómo se documenta, incluso en cambios de emergencia, con revisión posterior.

### Pregunta 11

¿Qué diferencia hay entre una prueba de estrés y un estrés inverso?

**Respuesta**: la prueba de estrés parte de un escenario y calcula el daño. El estrés inverso parte de un daño inaceptable, por ejemplo agotar el capital, y busca qué cadena de hechos lo causaría. El segundo ayuda a descubrir vulnerabilidades que no se habían imaginado. Ninguno es una predicción.

### Pregunta 12

Enumera los pasos de un método para leer una norma y explica por qué se separan hechos de interpretaciones.

**Respuesta**: fuente y jerarquía, vigencia, ámbito y jurisdicción, obligación concreta con plazo y evidencia, excepciones y sanciones, y separación entre texto e interpretaciones. Lo que el texto dice es un hecho verificable en la fuente primaria; lo que alguien cree que significa es una opinión que puede estar equivocada o desactualizada.

### Pregunta 13

¿Qué quiere decir la ley de Goodhart y qué hacer al respecto?

**Respuesta**: que una medida usada como meta pierde valor como medida, porque la gente adapta su conducta a la cifra. La respuesta no es abandonar las métricas, sino usar varias, desconfiar de las perfectas y auditar cómo se producen.

<!-- pie:inicio -->
---

<div align="center">

**[← B62 Economía de plataformas](../B62/README.md) · [↩ Volver a la guía del bloque B63](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B64 Teoría de juegos →](../B64/README.md)**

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
