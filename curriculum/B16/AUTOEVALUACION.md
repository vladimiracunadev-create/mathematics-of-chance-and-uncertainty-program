<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B16

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1387 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1387-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B15 Pruebas combinatorias](../B15/README.md) · [↩ Volver a la guía del bloque B16](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B17 Probabilidad condicional →](../B17/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B16](../../assets/diagramas/paginas/curriculum_b16_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y escribiendo el espacio muestral antes de calcular, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Se lanzan dos dados honestos. ¿Cuál es la probabilidad de que la suma sea 9?

**Respuesta**: es 4/36, es decir, 1/9. Los pares que suman 9 son (3,6), (4,5), (5,4) y (6,3): cuatro casos entre 36 equiprobables. Verificación: un recuento por enumeración da 4 pares y la fracción exacta 1/9.

### Pregunta 2

Una persona dice que, con dos dados, la suma 2 y la suma 7 son igual de probables porque «cada una es un resultado posible entre once». ¿Qué falla?

**Respuesta**: las once sumas no son equiprobables. La suma 2 solo se obtiene con (1,1), un caso de 36; la suma 7 se obtiene de seis maneras. La definición clásica solo vale sobre los 36 pares, que sí son equiprobables. Las probabilidades son 1/36 y 6/36.

### Pregunta 3

Se lanzan tres dados honestos. ¿Cuál es la probabilidad de que salga al menos un seis?

**Respuesta**: 91/216, aproximadamente 0,4213. Por el complemento, la probabilidad de ningún seis es 5/6 al cubo, que es 125/216, y se resta de uno. Verificación: 1 − 125/216 = 91/216. La cota de la unión da 0,5, que es mayor, como debe ser.

### Pregunta 4

En una baraja de 52 naipes, ¿cuál es la probabilidad de sacar un corazón o una figura (jota, reina o rey) al extraer un naipe?

**Respuesta**: 22/52, que simplificado es 11/26. Hay 13 corazones y 12 figuras, pero 3 naipes son ambas cosas (la jota, la reina y el rey de corazones). La regla de la suma da (13 + 12 − 3)/52. Si no se resta la intersección, saldría 25/52, un error por exceso.

### Pregunta 5

Una urna tiene 5 bolas rojas y 3 azules. Se extraen dos bolas sin reemplazo. ¿Cuál es la probabilidad de que las dos sean rojas? ¿Y si hay reemplazo?

**Respuesta**: sin reemplazo, 5/8 por 4/7 es 20/56, o sea 5/14. Con reemplazo, 5/8 por 5/8 es 25/64. Comprobación por conteo sin reemplazo: C(5,2)/C(8,2) = 10/28 = 5/14. Es menor sin reemplazo porque cada roja extraída deja menos rojas en la urna.

### Pregunta 6

¿Pueden dos eventos con probabilidad positiva ser a la vez mutuamente excluyentes e independientes?

**Respuesta**: no. Si son excluyentes, P(A y B) = 0. Si fueran independientes, P(A y B) = P(A) por P(B), que es positivo. Ambas cosas no pueden ser ciertas a la vez. La conclusión práctica es que, con probabilidades positivas, excluyentes implica dependientes: saber que ocurrió uno asegura que el otro no.

### Pregunta 7

Una fábrica ficticia tiene tres máquinas que producen el 50 %, el 30 % y el 20 % de las piezas, con tasas de defecto del 1 %, el 2 % y el 3 %. ¿Qué proporción de piezas es defectuosa?

**Respuesta**: 0,017, es decir, el 1,7 %. Se pondera: 0,5 × 0,01 + 0,3 × 0,02 + 0,2 × 0,03 = 0,005 + 0,006 + 0,006. Verificación: con fracciones exactas, 17/1000. La respuesta debe quedar entre la menor y la mayor tasa de defecto, y lo hace.

### Pregunta 8

Se lanzan dos monedas honestas. A es «la primera es cara», B es «la segunda es cara» y C es «las dos coinciden». ¿Son independientes por pares? ¿Y mutuamente?

**Respuesta**: son independientes por pares, pero no mutuamente. Cada evento tiene probabilidad 1/2 y cada pareja se intersecta en cara-cara, con probabilidad 1/4, igual que 1/2 por 1/2. La intersección de los tres también es cara-cara y vale 1/4, no 1/8. Verificación: el recuento da 0,25 en las cuatro intersecciones.

### Pregunta 9

Demuestra, a partir de los axiomas de Kolmogórov, que P(no A) = 1 − P(A).

**Respuesta**: A y su complemento no tienen resultados en común, y su unión es todo el espacio. Por aditividad, P(A) + P(no A) = P(espacio completo). Por el segundo axioma, esa probabilidad es 1. Despejando, P(no A) = 1 − P(A). Cada paso usa un axioma, y no hace falta la equiprobabilidad.

### Pregunta 10

Se reparten cinco naipes de una baraja de 52 con cuatro ases. Calcula la probabilidad exacta de recibir al menos un as y compárala con la cota de la unión.

**Respuesta**: la probabilidad exacta es 1 − C(48,5)/C(52,5) = 18472/54145, aproximadamente 0,3412. La cota de la unión da 5 por 4/52, que es 5/13, aproximadamente 0,3846. La cota es mayor que el valor exacto, como corresponde. La cota inferior de segundo orden da 0,3394, también coherente.

### Pregunta 11

Se elige un punto al azar y de forma uniforme en un cuadrado de lado 1. ¿Cuál es la probabilidad de que la suma de sus coordenadas sea menor que 1? ¿Y de que caiga exactamente en la esquina inferior izquierda?

**Respuesta**: la primera es 1/2, el área del triángulo bajo la diagonal dividida entre el área total, que es 1. La segunda es 0, porque un punto aislado tiene área nula. Aun así, la esquina no es lógicamente imposible: es un caso de probabilidad cero que puede ocurrir. Una simulación de 200.000 puntos con semilla 16 dio 0,50173 para la primera.

### Pregunta 12

Se lanza una moneda honesta hasta que salga la primera cara. ¿Cuál es la probabilidad de que haga falta más de diez lanzamientos? ¿Por qué no puede haber equiprobabilidad en este espacio?

**Respuesta**: la probabilidad de que la primera cara llegue en un lanzamiento hasta el décimo es 1/2 + 1/4 + … + 1/1024 = 1023/1024. Por lo tanto, más de diez lanzamientos tiene probabilidad 1/1024. No puede haber equiprobabilidad porque hay infinitos resultados: si cada uno tuviera la misma probabilidad positiva, la suma superaría uno; si fuera cero, la suma sería cero y no uno.

### Pregunta 13

Un amigo lanza una moneda honesta y salen diez cruces seguidas. Dice que la próxima tiene que ser cara. ¿Qué responderías?

**Respuesta**: en el modelo de una moneda honesta y lanzamientos independientes, la probabilidad de cara en el siguiente lanzamiento sigue siendo 1/2. La moneda no tiene memoria. Si la racha hace dudar de que la moneda sea honesta, esa es una pregunta sobre el modelo, no una razón para que el azar «compense». Es la falacia del jugador.

<!-- pie:inicio -->
---

<div align="center">

**[← B15 Pruebas combinatorias](../B15/README.md) · [↩ Volver a la guía del bloque B16](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B17 Probabilidad condicional →](../B17/README.md)**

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
