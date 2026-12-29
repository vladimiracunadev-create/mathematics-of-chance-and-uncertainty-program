<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B53

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1564 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1564-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B52 Datos hípicos](../B52/README.md) · [↩ Volver a la guía del bloque B53](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B54 Mercados hípicos →](../B54/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B53](../../assets/diagramas/paginas/curriculum_b53_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los datos son ficticios.

### Pregunta 1

Cinco caballos ficticios tienen puntuaciones 1,2, 0,8, 0,5, 0 y menos 0,5. ¿Qué probabilidad de ganar recibe el primero con el logit multinomial?

**Respuesta**: se calcula la exponencial de cada puntuación, se suman (8,8009) y se divide la del primero (3,3201) entre esa suma: 0,3772. Verificación: `math.exp(1.2) / sum(math.exp(x) for x in [1.2, .8, .5, 0, -.5])` da 0,3772.

### Pregunta 2

Si se suma 3 a las cinco puntuaciones de la pregunta 1, ¿cambia el reparto de probabilidades? ¿Por qué?

**Respuesta**: no cambia. El factor $e^{3}$ aparece multiplicando a cada término del numerador y del denominador, y se cancela. Por eso solo importan las diferencias entre puntuaciones, no sus valores absolutos. Verificación: el reparto recalculado con 3 añadido da de nuevo 0,3772, 0,2529, 0,1873, 0,1136 y 0,0689.

### Pregunta 3

Dos caballos difieren en 0,4 en su puntuación. ¿Por cuánto se multiplica la probabilidad relativa del primero respecto al segundo?

**Respuesta**: por $e^{0,4}$, aproximadamente 1,4918. No significa que gane cuarenta puntos porcentuales más: es una razón entre probabilidades, no una diferencia. Verificación: `math.exp(0.4)` da 1,4918.

### Pregunta 4

Con fuerzas 4, 3, 2 y 1 para A, B, C y D, calcula la probabilidad del orden A, B, C, D con Plackett-Luce.

**Respuesta**: primero 4/10 = 0,4; segundo, sin A, 3/6 = 0,5; tercero, sin A ni B, 2/3 = 0,6667; el último ya no tiene elección. El producto es 0,1333. Verificación: 0,4 × 0,5 × 2/3 = 0,13333 con código.

### Pregunta 5

Con las mismas fuerzas, ¿por qué el orden D, C, B, A es mucho menos probable, y cuánto vale?

**Respuesta**: porque exige que el más débil gane el primer puesto (1/10), luego C (2/9) y luego B (3/7). El producto es 6/630, es decir, 0,0095. Verificación: `1/10 * 2/9 * 3/7` da 0,00952. La suma de los 24 órdenes posibles da exactamente 1.

### Pregunta 6

Con esas fuerzas, ¿cuál es la probabilidad de que A gane y B quede segundo, sin importar el resto?

**Respuesta**: es 0,4 por 3/6, es decir, 0,2. Es la suma de los dos órdenes A, B, C, D y A, B, D, C. Verificación: 0,13333 + 0,06667 = 0,2.

### Pregunta 7

Un modelo acierta al favorito en 3 de 6 carreras. Otro modelo también. ¿Basta para decir que son igual de buenos probabilísticamente?

**Respuesta**: no. El porcentaje de aciertos ignora cuánta confianza tenía cada modelo. Pueden tener pérdidas logarítmicas muy distintas si uno repartió probabilidades razonables al resto y el otro fue extremadamente confiado. Para pronósticos probabilísticos hay que usar reglas de puntuación como la pérdida logarítmica o la puntuación de Brier.

### Pregunta 8

En cuatro caballos, ¿cuánto vale la pérdida logarítmica del baseline uniforme y cuánto la de un modelo que la mejora si su valor es 1,1333?

**Respuesta**: el baseline vale $\ln 4 = 1,3863$. El modelo mejora en 1,3863 menos 1,1333, es decir, 0,2530 (menor es mejor). Verificación: `math.log(4)` da 1,3863. Ojo: con ocho caballos el baseline vale 2,0794, y no se pueden comparar cifras de carreras de distinto tamaño.

### Pregunta 9

Un tramo de predicciones de 0,7 tiene 20 casos y el suceso ocurrió 11 veces. ¿Está mal calibrado?

**Respuesta**: no se puede afirmar. La frecuencia es 0,55 y su error típico es la raíz de 0,55·0,45/20, cerca de 0,111. El margen aproximado del 95 % es 0,218, mayor que la distancia 0,15 hasta 0,7. Hay poca información, no evidencia de mala calibración. Verificación: `1.96*math.sqrt(.55*.45/20)` da 0,218.

### Pregunta 10

Explica la diferencia entre calibración y discriminación con un ejemplo.

**Respuesta**: la calibración pregunta si los números coinciden con las frecuencias; la discriminación, si el modelo separa casos distintos. Un modelo que da 25 % a cada uno de cuatro caballos iguales está calibrado y no discrimina. Otro que ordena bien a los caballos pero asigna 90 % a un favorito que gana la mitad de las veces discrimina pero está mal calibrado.

### Pregunta 11

¿Por qué mezclar las carreras al azar entre entrenamiento y prueba produce una evaluación optimista?

**Respuesta**: porque el modelo puede aprender de carreras posteriores a las que luego predice, algo imposible en el uso real. Esa información del futuro es una filtración. La validación temporal ajusta con el pasado y prueba con el futuro, por ejemplo por temporadas completas.

### Pregunta 12

De diez participantes, dos abandonan y se calcula el tiempo medio solo con los ocho que terminan. ¿Qué problema tiene?

**Respuesta**: se descarta información, y los abandonos no son azar uniforme: pueden ser los caballos con problemas. La media de quienes terminan sobrestima el rendimiento de todos los que empezaron. Hay que informar la proporción de abandonos y usar un método que trate esos casos como censurados.

### Pregunta 13

Cien equipos prueban un modelo sin valor y solo se publica el de mejor resultado. ¿Qué pasa con la lectura del resultado publicado?

**Respuesta**: parecerá bueno solo por azar. Es el sesgo de publicación junto con las comparaciones múltiples: el máximo de muchos intentos es optimista. Para juzgar un resultado hay que saber cuántos intentos hubo, usar protocolos fijados de antemano y verificar con datos que nadie ha tocado.

### Pregunta 14

Con ocho participantes, ¿cuántos órdenes de llegada distintos existen?

**Respuesta**: ocho factorial, es decir, 8·7·6·5·4·3·2·1 = 40.320. Por eso no se enumeran todos al crecer el número de participantes y se usan modelos con pocas piezas. Verificación: `math.factorial(8)` da 40320.

<!-- pie:inicio -->
---

<div align="center">

**[← B52 Datos hípicos](../B52/README.md) · [↩ Volver a la guía del bloque B53](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B54 Mercados hípicos →](../B54/README.md)**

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
