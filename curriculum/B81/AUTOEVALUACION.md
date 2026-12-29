<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B81

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1580 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1580-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B80 Agentes de investigación](../B80/README.md) · [↩ Volver a la guía del bloque B81](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B82 Razonamiento matemático →](../B82/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B81](../../assets/diagramas/paginas/curriculum_b81_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los datos son ficticios o sintéticos.

### Pregunta 1

Explica con tus palabras las cuatro piezas del bucle de descubrimiento algorítmico y qué ocurre si falta la selección.

**Respuesta**: las piezas son la población de candidatos, la variación (mutación, mezcla o propuesta de un modelo de lenguaje), la evaluación automática que da un fitness y la selección que conserva a los mejores. Sin selección hay variación pero ningún progreso: los candidatos cambian sin que nada empuje hacia lo mejor, y el sistema se comporta como un generador de ruido.

### Pregunta 2

El método de filas y columnas multiplica dos matrices de 2×2 con 8 multiplicaciones y el esquema de Strassen con 7. Si se aplica de forma recursiva, ¿cuántas multiplicaciones de números necesita cada método para matrices de 4×4 y de 8×8?

**Respuesta**: cada nivel de recursión multiplica el conteo por 8 (clásico) o por 7 (Strassen). Para 4×4 son dos niveles: 8² = 64 contra 7² = 49. Para 8×8 son tres: 8³ = 512 contra 7³ = 343. Verificación: `[8**k for k in (2,3)]` da `[64, 512]` y `[7**k for k in (2,3)]` da `[49, 343]`. Contar multiplicaciones no es medir tiempo: sumas, memoria y estabilidad numérica también cuentan.

### Pregunta 3

¿Qué valor aproximado tiene el exponente de crecimiento del esquema de Strassen y cómo se obtiene?

**Respuesta**: es el logaritmo en base 2 de 7, porque al duplicar el tamaño de la matriz se hacen 7 subproblemas de la mitad de tamaño. Vale aproximadamente 2,807, por debajo del 3 del método clásico. Verificación: `math.log2(7)` da 2,8074.

### Pregunta 4

Una cadena de 20 bits tiene un único objetivo (todo unos). ¿Cuántas cadenas distintas hay, y cuántos intentos necesitaría en promedio una búsqueda al azar? Compara con el resultado de la búsqueda evolutiva del ejemplo guiado.

**Respuesta**: hay 2²⁰ = 1.048.576 cadenas, y el azar necesitaría del orden de un millón de intentos. La búsqueda evolutiva de un padre y un hijo, con 30 semillas fijas, gastó una media de unas 121 evaluaciones (mediana 93,5, mínimo 54, máximo 535). La ventaja es de casi nueve mil veces, pero el problema es fácil porque cada bit se mejora por separado.

### Pregunta 5

¿Por qué informar solo de la mejor de las 30 corridas de una búsqueda evolutiva es engañoso?

**Respuesta**: porque la búsqueda usa azar y cada corrida es una muestra. En el ejemplo, las corridas van de 54 a 535 evaluaciones, casi diez veces de diferencia. Quedarse con la mejor oculta esa dispersión y fabrica un rendimiento que casi nadie obtendría. Lo honesto es dar media, mediana y rango, con semillas declaradas.

### Pregunta 6

Un candidato ordena listas quitando los valores repetidos y ordenando el resto. Da un contraejemplo y explica por qué basta uno solo.

**Respuesta**: con la lista (3, 1, 3) devuelve (1, 3) en lugar de (1, 3, 3). Basta un caso porque la afirmación era universal («siempre ordena bien»): ningún número de aciertos la prueba, pero un solo fallo la refuta. Es la asimetría entre confirmar y refutar.

### Pregunta 7

Con listas de 5 valores elegidos al azar entre 0 y 9, ¿cuál es la probabilidad de que los cinco sean distintos? ¿Qué implica para detectar el candidato de la pregunta 6?

**Respuesta**: es (10·9·8·7·6)/10⁵ = 30.240/100.000 = 0,3024. Por tanto el candidato falla con probabilidad de aproximadamente 0,70 en cada lista, y se delata enseguida (en la simulación falló el 71,8 % de 2.000 listas). Con valores entre 0 y 999, en cambio, la probabilidad de algún repetido es de alrededor de 0,01, y el fallo puede pasar inadvertido. Verificación: `math.perm(10,5)/10**5` da 0,3024.

### Pregunta 8

Seis candidatos ficticios, con porcentaje de pruebas superadas y tiempo: A (100 %, 9,0 s), B (100 %, 5,0 s), C (98 %, 3,0 s), D (95 %, 3,5 s), E (90 %, 1,0 s) y F (100 %, 6,0 s). ¿Cuáles forman el frente de Pareto y por qué?

**Respuesta**: forman el frente B, C y E. A y F están dominados por B (mismo porcentaje, menos tiempo). D está dominado por C (más pruebas superadas y menos tiempo). Nadie supera a B, a C ni a E en los dos ejes a la vez. El frente no elige cuál usar: eso depende de cuánto se valore la corrección frente a la rapidez. La comprobación con código devuelve `['B', 'C', 'E']`.

### Pregunta 9

Probamos 100 variantes de un algoritmo que en realidad son todas equivalentes y anunciamos la que obtuvo el mejor puntaje en un benchmark con ruido. ¿Qué mejora aparente cabe esperar y cómo se evita el engaño?

**Respuesta**: si el puntaje de cada variante es ruido con media 0 y desviación 1, el máximo de 100 valores ronda 2,5, es decir, una «mejora» de dos desviaciones y media sin que exista ninguna. Con 10 variantes ronda 1,5 y con 1.000 ronda 3,2. Se evita fijando el benchmark antes de mirar resultados, midiendo al ganador en un conjunto oculto no usado para elegir y declarando cuántas variantes se probaron.

### Pregunta 10

Una búsqueda hace 100.000 evaluaciones de medio segundo cada una, y antes hubo 20 corridas de ajuste con la décima parte de evaluaciones. ¿Cuánto cuesta en horas de una máquina la corrida principal y cuánto el total?

**Respuesta**: la principal cuesta 100.000 × 0,5 = 50.000 s, unas 13,9 horas. Las 20 corridas de ajuste suman 20 × 0,1 = 2 corridas equivalentes, otras 27,8 horas. El total es de unas 41,7 horas, el triple. Informar solo de la corrida principal subestima el costo real. Verificación: `50000/3600` da 13,89.

### Pregunta 11

Un esquema de multiplicación de matrices con menos multiplicaciones, ¿es siempre más rápido en la práctica? Justifica y di cómo se comprobaría.

**Respuesta**: no necesariamente. Puede exigir más sumas, más memoria o tener peor estabilidad numérica, y las librerías clásicas están muy optimizadas. La corrección del esquema se demuestra con álgebra y se verifica con casos, mientras que su rapidez se mide en máquinas y tamaños concretos, comparando con el mejor método clásico y con el mismo presupuesto.

### Pregunta 12

Un artículo de prensa dice que una IA «predice» el resultado de un sorteo genuinamente aleatorio. ¿Cómo lo analizas con las cuatro categorías de evidencia y qué concluyes?

**Respuesta**: se separa lo demostrado, lo medido, lo simulado y lo anunciado, y se pregunta contra qué línea base se comparó. Un sorteo genuinamente aleatorio no tiene patrón que aprender, de modo que ninguna técnica (aprendizaje automático, evolución artificial o computación cuántica) lo predice. Un aparente acierto suele deberse a elegir resultados favorables, a probar muchas variantes o a evaluar sobre datos ya conocidos. La afirmación es, como mucho, un anuncio sin respaldo.

<!-- pie:inicio -->
---

<div align="center">

**[← B80 Agentes de investigación](../B80/README.md) · [↩ Volver a la guía del bloque B81](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B82 Razonamiento matemático →](../B82/README.md)**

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
