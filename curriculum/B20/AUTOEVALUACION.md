<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B20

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

**[← B19 Distribuciones discretas](../B19/README.md) · [↩ Volver a la guía del bloque B20](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B21 Estadística descriptiva →](../B21/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B20](../../assets/diagramas/paginas/curriculum_b20_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python (biblioteca estándar). Todos los casos son ficticios.

### Pregunta 1

Una variable continua tiene densidad uniforme entre 0 y 0,5. ¿Cuánto vale la densidad? ¿Es un problema que sea mayor que uno?

**Respuesta**: la altura es uno dividido entre la longitud, 1/0,5 = 2. No es un problema: la densidad es una altura, no una probabilidad. Lo que debe valer uno es el área total, 2 por 0,5 = 1.

### Pregunta 2

¿Por qué la probabilidad de que una variable continua valga exactamente 3 es cero, y cómo se obtiene entonces la probabilidad de estar entre 2 y 5 en una uniforme entre 0 y 10?

**Respuesta**: un punto tiene área cero bajo la densidad, así que la probabilidad es cero. Un intervalo tiene área: en la uniforme entre 0 y 10, la altura es 0,1 y el ancho 3, de modo que la probabilidad es 0,3. Verificación: (5 - 2) / 10 = 0,3.

### Pregunta 3

Las estaturas de un grupo siguen una normal de media 170 y desviación 7. ¿Qué proporción mide más de 180?

**Respuesta**: z = (180 - 170) / 7 = 1,4286. La probabilidad de superar ese valor en una normal estándar es 0,0766, unos 7,7 de cada 100. Verificación: `1 - Phi(1.4286)` con `Phi(z) = 0.5*(1+erf(z/sqrt(2)))` da 0,0766.

### Pregunta 4

En una exponencial de tasa 0,5 por minuto, calcula la probabilidad de esperar más de 3 minutos y la de esperar más de 5 habiendo esperado ya 2.

**Respuesta**: ambas valen e elevado a menos 1,5, es decir, 0,2231. La segunda coincide con la primera por la falta de memoria: P(X>5)/P(X>2) = e^(-2,5)/e^(-1) = e^(-1,5). Verificación: `exp(-1.5)` da 0,22313.

### Pregunta 5

¿Qué distribución tiene la suma de tres esperas exponenciales independientes de tasa 0,5? Da su media, su varianza y la probabilidad de superar 6.

**Respuesta**: una gamma de forma 3 y tasa 0,5. La media es 3/0,5 = 6 y la varianza 3/0,25 = 12. La probabilidad de superar 6 es e^(-3)(1 + 3 + 4,5) = 0,0498 por 8,5 = 0,4232. Verificación: `exp(-3)*(1+3+4.5)` da 0,4232.

### Pregunta 6

Una Weibull tiene forma 2 y escala 10. Calcula la supervivencia en 5 y en 10 y el riesgo en 5 y en 15. ¿Envejece la pieza?

**Respuesta**: S(5) = e^(-0,25) = 0,7788 y S(10) = e^(-1) = 0,3679. El riesgo es 0,2 por t/10, así que vale 0,1 en 5 y 0,3 en 15. Como crece con el tiempo, la pieza envejece (desgaste). Con forma 1 el riesgo sería constante y no habría envejecimiento.

### Pregunta 7

Si X es normal con parámetros 0 y 1 e Y = e^X, ¿qué ley tiene Y, y cuál es su mediana, su media y su moda?

**Respuesta**: es una lognormal. Su densidad en y es la normal estándar evaluada en ln y, dividida entre y (el jacobiano). La mediana es 1, la media e^0,5 = 1,6487 y la moda e^(-1) = 0,3679: tres centros distintos. Verificación con `exp(0.5)` y `exp(-1)`.

### Pregunta 8

Si Y = 2X + 3 y X es uniforme entre 0 y 1, ¿cuál es la densidad de Y?

**Respuesta**: Y es uniforme entre 3 y 5. La altura es un medio, porque el factor 1/2 del cambio de escala mantiene el área en uno: 0,5 por 2 = 1. Olvidar ese factor y dejar la altura en 1 daría un área de 2, que es imposible.

### Pregunta 9

¿Por qué se suman logaritmos de densidades en lugar de multiplicar densidades? Da un orden de magnitud para mil datos con densidad cercana a 0,2.

**Respuesta**: el producto de muchos números pequeños se redondea a cero en doble precisión (underflow). Para mil datos, 0,2 elevado a 1000 es del orden de 10^(-699), por debajo del mínimo representable (cerca de 10^(-308)), mientras que la suma de logaritmos es 1000 por ln 0,2, unos -1609, perfectamente manejable. Además, la suma facilita derivar al buscar la máxima verosimilitud.

### Pregunta 10

Una normal estándar solo se observa cuando es positiva. ¿Cuál es la media y la varianza de lo observado?

**Respuesta**: la media es raíz de (2/pi) = 0,7979 y la varianza es 1 - 2/pi = 0,3634. La densidad se reescala dividiendo entre P(X>0) = 0,5, y la varianza baja porque se eliminó la mitad izquierda. Verificación: `sqrt(2/pi)` da 0,7979.

### Pregunta 11

Mezcla a partes iguales dos normales de varianza 1 y medias 0 y 4. ¿Qué media y varianza tiene la mezcla? ¿Es una normal?

**Respuesta**: la media es 2. La varianza es 1 (dentro de los grupos) más 4 (entre grupos: el promedio de (0-2)^2 y (4-2)^2), es decir, 5. No es una normal: tiene dos picos. Mezclar densidades no es sumar variables.

### Pregunta 12

Con esperas de 2, 3 y 5 minutos, halla la estimación de máxima verosimilitud de la tasa de una exponencial. Con datos 4, 6 y 8, halla las dos varianzas habituales de una normal.

**Respuesta**: lambda = n / suma = 3/10 = 0,3, la inversa de la media (3,33). Para la normal, la media es 6; la varianza de máxima verosimilitud divide entre n y vale 8/3 = 2,67; la muestral divide entre n - 1 y vale 4. La primera tiende a ser sesgada hacia abajo con pocos datos.

### Pregunta 13

¿Por qué el promedio de una muestra de una Cauchy no se estabiliza al crecer la muestra? ¿Qué estimador sí lo hace?

**Respuesta**: la Cauchy no tiene media, así que la ley de los grandes números no se aplica; de hecho, el promedio de n datos de una Cauchy estándar sigue siendo una Cauchy estándar. En una simulación con semilla 7, los promedios de 100, 1.000, 10.000 y 100.000 datos fueron 0,150, -3,627, -0,264 y -1,690, sin tender a nada. La mediana muestral sí converge a la mediana de la ley, que es 0.

### Pregunta 14

¿Cuál es la probabilidad de que una Cauchy estándar supere 10? Compárala con la de una normal estándar.

**Respuesta**: es 0,5 - arctan(10)/pi = 0,0317, unas 3 de cada 100. En una normal estándar, la probabilidad es menor que 10^(-23). Esa diferencia enorme es lo que significa tener colas pesadas.

### Pregunta 15

Explica la transformación inversa y aplícala a una exponencial de tasa lambda.

**Respuesta**: si U es uniforme en (0,1) y F es la acumulada deseada, F^(-1)(U) tiene la ley de F. Para la exponencial, F(x) = 1 - e^(-lambda x), así que X = -ln(1 - U)/lambda. En una simulación de 100.000 valores con lambda 0,5 y semilla 20, la media fue 2,009 (teórica 2) y la fracción mayor que 3 fue 0,2236 (teórica 0,2231).

### Pregunta 16

En una Pareto con valor mínimo 1, ¿cuántos momentos existen según alfa? Da media y varianza si alfa = 3.

**Respuesta**: la media existe solo si alfa > 1, y la varianza solo si alfa > 2. Con alfa = 3, la media es alfa/(alfa-1) = 1,5 y la varianza es alfa/((alfa-1)^2 (alfa-2)) = 3/4 = 0,75. Con alfa = 2, la media vale 2 pero la varianza no existe.

### Pregunta 17

¿Qué es un gráfico Q-Q y qué forma tiene si los datos tienen colas más pesadas que la normal con la que se comparan?

**Respuesta**: es un gráfico de los cuantiles de los datos contra los cuantiles de la ley propuesta. Si encajan, los puntos caen cerca de una recta. Con colas más pesadas, los puntos de los extremos se separan de la recta hacia fuera (los menores bajan y los mayores suben), dando forma de S. Con pocos datos hay que tener cuidado: el ruido puede imitar esos patrones.

### Pregunta 18

¿Qué diferencia hay entre truncar y censurar? Pon un ejemplo de cada una.

**Respuesta**: en lo truncado, los valores fuera del tramo no entran en la muestra (por ejemplo, solo se registran las duraciones superiores a 1 hora). En lo censurado, el caso existe pero su valor es incompleto (por ejemplo, «sigue funcionando tras 5 años»). Descartar casos censurados sesga la estimación del tiempo de vida hacia abajo.

### Pregunta 19

Si X e Y son normales conjuntas de varianza 1 y correlación 0,6, ¿cuál es la varianza de X + Y y la varianza de Y dado X = x?

**Respuesta**: Var(X+Y) = 1 + 1 + 2·0,6 = 3,2. Dado X = x, Y es normal con media 0,6x y varianza 1 - 0,6^2 = 0,64. Verificación aritmética: 1 - 0,36 = 0,64.

### Pregunta 20

¿Cuál es la relación entre la t de Student con un grado de libertad, la Cauchy y la distribución F?

**Respuesta**: la t con un grado de libertad es exactamente la Cauchy estándar. Además, el cuadrado de una t con n grados es una F con 1 grado en el numerador y n en el denominador. Con 10 grados en el denominador, la media de la F es 10/8 = 1,25, no 1.

<!-- pie:inicio -->
---

<div align="center">

**[← B19 Distribuciones discretas](../B19/README.md) · [↩ Volver a la guía del bloque B20](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B21 Estadística descriptiva →](../B21/README.md)**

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
