<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B64

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2743 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2743-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B63 Gestión de riesgo institucional](../B63/README.md) · [↩ Volver a la guía del bloque B64](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B65 Empresas y proveedores →](../B65/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B64](../../assets/diagramas/paginas/curriculum_b64_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, con lápiz y papel, y solo después lee la respuesta. Todos los pagos son sintéticos y las verificaciones numéricas se comprobaron con Python y fracciones exactas.

### Pregunta 1

En un dilema del prisionero con pagos (cooperar-cooperar) 3 y 3, (cooperar-delatar) 0 y 5, (delatar-cooperar) 5 y 0, (delatar-delatar) 1 y 1, ¿cuál es el equilibrio de Nash y por qué es un dilema?

**Respuesta**: el único equilibrio es que ambos delaten, con pagos 1 y 1. Si el otro coopera, delatar da 5 frente a 3; si el otro delata, delatar da 1 frente a 0. Delatar es dominante para ambos. Es un dilema porque cooperar daría 3 a cada uno, que es mejor para los dos, pero esa casilla no es estable: cualquiera mejora desviándose. Verificación: al recorrer las cuatro casillas solo (delatar, delatar) cumple que ambos juegan mejor respuesta.

### Pregunta 2

Explica la diferencia entre estrategia dominante y simple «mejor en promedio». Pon un caso.

**Respuesta**: una estrategia es dominante si da más que cualquier otra frente a cada posible acción del rival. «Mejor en promedio» solo dice que, ponderando por alguna creencia, rinde más. Ejemplo: una fila con pagos 10 y 0 y otra con 4 y 4. Si el rival elige cada columna con igual probabilidad, la primera da 5 y la segunda 4, así que es mejor en promedio, pero no domina, porque frente a la segunda columna da 0 y no 4. La dominancia no necesita ninguna creencia sobre el rival.

### Pregunta 3

En un juego de 3 por 3 con filas T, M y B, la fila M da a A los pagos 2, 2 y 1 y la fila B da 1, 0 y 0 en las mismas columnas. ¿Qué se puede concluir?

**Respuesta**: en cada columna M da más que B (2 frente a 1, 2 frente a 0, 1 frente a 0), así que M domina estrictamente a B y B puede eliminarse. Es el primer paso de la eliminación iterada, que en el ejemplo guiado del bloque termina en la casilla (M, C) con pagos 2 y 2.

### Pregunta 4

Dos amigos eligen A o B sin comunicarse. Si coinciden en A, cada uno recibe 2; si coinciden en B, cada uno recibe 1; si no coinciden, 0. Calcula el equilibrio mixto.

**Respuesta**: sea $p$ la probabilidad de que el otro juegue A. Jugar A me da $2p$ y jugar B me da $1-p$. La indiferencia exige $2p = 1-p$, de donde $p = 1/3$. Por simetría ambos juegan A con probabilidad un tercio, y cada uno recibe $2/3$. Verificación: con $p=1/3$, $2p = 2/3$ y $1-p = 2/3$. Este equilibrio es peor para ambos que cualquiera de los dos equilibrios puros, (A, A) con 2 o (B, B) con 1.

### Pregunta 5

Matriz de ganancias de A en un juego de suma cero: fila uno, 3 y −1; fila dos, −2 y 4. Halla el maximin con acciones puras, el minimax con acciones puras y el valor del juego con mezclas.

**Respuesta**: los mínimos por fila son −1 y −2, así que el maximin puro es −1. Los máximos por columna son 3 y 4, así que el minimax puro es 3. No coinciden, de modo que no hay equilibrio puro. Con mezclas, A juega la fila uno con probabilidad $p$: obtiene $5p - 2$ contra la columna uno y $4 - 5p$ contra la dos. Igualando, $p = 3/5$ y el valor es 1. B juega la columna uno con probabilidad $q = 1/2$. Verificación con la fórmula: $(ad - bc)/(a + d - b - c) = (12 - 2)/10 = 1$.

### Pregunta 6

¿Qué dice el teorema minimax y por qué hacen falta estrategias mixtas?

**Respuesta**: en un juego finito de suma cero entre dos jugadores, y permitiendo estrategias mixtas, el mejor peor caso de A coincide con el menor mejor caso de B. Esa cifra común es el valor del juego. Hacen falta mixtas porque con acciones puras las dos cifras pueden diferir, como en la pregunta anterior (−1 frente a 3). La mezcla cierra la brecha porque hace impredecible a quien juega.

### Pregunta 7

Un entrante decide entrar o no. Si no entra, recibe 0 y el establecido 4. Si entra, el establecido elige pelear, con pagos −1 para cada uno, o aceptar, con pagos 2 para cada uno. Resuelve por inducción hacia atrás y di si «no entrar» puede ser equilibrio perfecto en subjuegos.

**Respuesta**: tras la entrada, el establecido compara −1 al pelear con 2 al aceptar y acepta. Sabiendo eso, el entrante compara 2 al entrar con 0 y entra. El resultado es (2, 2). Existe un equilibrio de Nash en el que el entrante no entra porque el establecido «amenaza» con pelear, pero esa amenaza no es creíble, ya que tras la entrada pelear es peor para él. Por eso «no entrar» no es perfecto en subjuegos.

### Pregunta 8

Con los pagos del dilema de la pregunta 1 y un factor de descuento $\delta$, ¿desde qué valor de $\delta$ sostiene la cooperación la estrategia gatillo? Compruébalo con $\delta = 0{,}4$ y $\delta = 0{,}6$.

**Respuesta**: cooperar siempre vale $3/(1-\delta)$ y traicionar una vez para ser castigado después vale $5 + \delta \cdot 1/(1-\delta)$. La condición es $3 \ge 5 - 4\delta$, es decir, $\delta \ge 1/2$. Con $\delta = 0{,}4$, cooperar vale 5 y traicionar vale unos 5,67: conviene traicionar. Con $\delta = 0{,}6$, cooperar vale 7,5 y traicionar 6,5: conviene cooperar. En $\delta = 1/2$ ambas valen 6.

### Pregunta 9

Si el dilema se repite un número finito y conocido de rondas, ¿qué dice la inducción hacia atrás sobre la cooperación? ¿Qué se observa a menudo en la práctica?

**Respuesta**: en la última ronda ya no hay futuro que castigar, así que se delata. Sabiendo eso, la penúltima ronda se vuelve como la última, y así hacia atrás: la teoría predice delación en todas las rondas. En la práctica, las personas suelen cooperar bastante más de lo previsto, y se ofrecen explicaciones con preferencias sociales o con incertidumbre sobre el tipo del otro. Las cifras de esos experimentos deben verificarse en fuentes primarias.

### Pregunta 10

En una subasta de segundo precio valoras el objeto en 10 y el mayor rival ofrece 3, 7, 9, 11 o 13 según el caso. Calcula tu ganancia total si ofreces 6, 10 o 12. ¿Qué concluyes?

**Respuesta**: con 6 ganas solo si el rival ofrece 3 y obtienes 7, así que la suma es 7. Con 10 ganas con 3, 7 y 9 y obtienes 7, 3 y 1; la suma es 11. Con 12 obtienes 7, 3, 1 y además, con 11, pagas 11 por algo que vale 10 y pierdes 1; con 13 pierdes la subasta. La suma es 10. Ofrecer el propio valor es lo mejor porque la oferta decide si ganas, no cuánto pagas. Es una estrategia dominante, no solo la mejor en este conjunto de casos.

### Pregunta 11

En un juego del halcón y la paloma con valor $V = 4$ y coste de pelea $C = 6$, ¿qué proporción de halcones es estable? ¿Qué pasa si la proporción es más alta?

**Respuesta**: un halcón espera $-p + 4(1-p)$ y una paloma $2(1-p)$. Igualando, $p = 2/3 = V/C$. Con esa proporción ambos rinden $2/3$. Si hay más de dos tercios de halcones, pelear cuesta caro y las palomas rinden más, así que los halcones disminuyen. Es una corrección automática propia de las dinámicas evolutivas.

### Pregunta 12

Una señal cuesta 3 al candidato diligente y 7 al otro, el empleador paga 10 con título y 4 sin título. ¿Se titula cada tipo? ¿Qué pasa si el coste del segundo baja a 5?

**Respuesta**: el diligente gana $10 - 3 = 7$ con título frente a 4 sin él, y se titula. El otro gana $10 - 7 = 3$ con título frente a 4 sin él, y no se titula. El título separa los tipos. Si el coste del segundo baja a 5, gana $10 - 5 = 5$, más que 4, y también se titula: la señal ya no separa. La señalización funciona por el diferencial de costes, no por lo que el título aporte en sí.

### Pregunta 13

Explica con tus palabras qué no prueba un modelo de teoría de juegos.

**Respuesta**: no prueba que las personas reales jueguen así ni que deban hacerlo. Prueba consecuencias lógicas de supuestos sobre jugadores, acciones, pagos e información. Si un supuesto es discutible, la conclusión es tan frágil como él. Por eso conviene cambiar un supuesto cada vez y comprobar si la conclusión resiste. Tampoco convierte la teoría en un método para ganar en juegos de azar ni autoriza a predecir sorteos aleatorios.

<!-- pie:inicio -->
---

<div align="center">

**[← B63 Gestión de riesgo institucional](../B63/README.md) · [↩ Volver a la guía del bloque B64](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B65 Empresas y proveedores →](../B65/README.md)**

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
