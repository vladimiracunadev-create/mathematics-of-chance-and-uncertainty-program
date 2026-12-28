<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B21

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1126 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1126-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B20 Distribuciones continuas](../B20/README.md) · [↩ Volver a la guía del bloque B21](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B22 Muestreo →](../B22/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B21](../../assets/diagramas/paginas/curriculum_b21_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Todos los datos son ficticios y las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Los tiempos de espera 12, 15, 15, 16, 18, 20, 22, 25 y 95 minutos tienen media, mediana y moda. Calcúlalas e indica cuál de las tres se parece menos a un dato típico.

**Respuesta**: la suma es 238, y entre 9 datos la media es 26,44. El quinto dato ordenado es 18, que es la mediana. El 15 aparece dos veces, así que la moda es 15. La media es la menos representativa porque el 95 la arrastra hacia arriba. Verificación: `st.mean(d)` da 26,44, `st.median(d)` da 18 y `st.mode(d)` da 15.

### Pregunta 2

Quita el 95 de la lista anterior. ¿Cuánto cambian la media y la mediana? ¿Qué te enseña eso?

**Respuesta**: sin el 95 quedan ocho datos con suma 143, y la media es 17,875, casi nueve minutos menos. La mediana es el promedio de 16 y 18, es decir, 17, solo un minuto menos. La mediana es robusta y la media no. Verificación: `st.mean(d[:-1])` da 17,875 y `st.median(d[:-1])` da 17.

### Pregunta 3

Con el método inclusivo, los cuartiles de los nueve tiempos son 15, 18 y 22. Calcula el IQR y las cercas de los atípicos. ¿Es atípico el 95?

**Respuesta**: el IQR es 22 menos 15, es decir, 7. Una vez y media el IQR es 10,5. La cerca inferior es 15 menos 10,5, que da 4,5, y la superior es 22 más 10,5, que da 32,5. El 95 supera 32,5, así que es atípico. Los demás datos quedan dentro. Verificación: `st.quantiles(d, n=4, method="inclusive")` devuelve `[15.0, 18.0, 22.0]`.

### Pregunta 4

Con el método exclusivo, el tercer cuartil de esos nueve datos es 23,5. ¿Se equivocó alguno de los dos métodos?

**Respuesta**: no. Hay varias definiciones razonables de cuantil y con pocos datos dan valores algo distintos. Con 23,5 el IQR es 8,5 y la cerca superior es 36,25, y el 95 sigue siendo atípico. Lo importante es declarar el método usado. Verificación: `st.quantiles(d, n=4, method="exclusive")` da `[15.0, 18.0, 23.5]`.

### Pregunta 5

Calcula la desviación absoluta mediana (MAD) de los nueve tiempos y compárala con la desviación estándar muestral.

**Respuesta**: la mediana es 18 y las distancias a ella son 6, 3, 3, 2, 0, 2, 4, 7 y 77. Ordenadas, la del medio es 3, así que la MAD vale 3. La desviación estándar muestral es 26,01, casi nueve veces mayor, porque el 95 pesa mucho al elevar su distancia al cuadrado. La MAD apenas lo nota. Verificación: `st.median([abs(x-18) for x in d])` da 3 y `st.stdev(d)` da 26,01.

### Pregunta 6

Para los datos 2, 4, 4, 4, 5, 5, 7 y 9, calcula la varianza poblacional y la muestral y explica por qué se dividen entre números distintos.

**Respuesta**: la media es 5 y la suma de cuadrados de las desviaciones es 32. La varianza poblacional es 32 entre 8, o sea 4. La muestral es 32 entre 7, que da 4,571. Se divide entre n menos uno en la muestral porque las desviaciones respecto a la media de la propia muestra suman cero, así que hay solo n menos uno de ellas libres, y porque la media de la muestra se ajusta a sus datos y deja las distancias algo cortas. Verificación: `st.pvariance(x)` da 4 y `st.variance(x)` da 4,571.

### Pregunta 7

Una nota final pesa 20 por ciento de una prueba con 6, 30 por ciento de otra con 5 y 50 por ciento de una tercera con 4. Calcula la nota final y compárala con la media simple.

**Respuesta**: la media ponderada es 0,2 por 6 más 0,3 por 5 más 0,5 por 4, que da 1,2 más 1,5 más 2,0, es decir, 4,7. La media simple es 5. Son distintas porque la simple ignora que la prueba en que más flojo fue el estudiante pesa la mitad. Verificación: `0.2*6 + 0.3*5 + 0.5*4` da 4,7.

### Pregunta 8

Un precio cambia con factores 1,20, 0,80 y 1,10. ¿Cuál es el factor total y cuál es el factor medio por periodo? ¿Por qué no sirve la media aritmética?

**Respuesta**: el producto es 1,056, un aumento total del 5,6 por ciento. La media geométrica es la raíz cúbica de 1,056, que da 1,0183. La media aritmética de los factores es 1,0333, y elevada al cubo daría 1,1033, que no reproduce el total real. Para factores que se multiplican corresponde la geométrica. Verificación: `math.prod(f)` da 1,056 y `st.geometric_mean(f)` da 1,0183.

### Pregunta 9

Con los diez datos 1, 2, 2, 3, 3, 3, 4, 4, 4, 4, construye la tabla de frecuencia acumulada relativa y di cuánto vale la ECDF en el 3.

**Respuesta**: las frecuencias son 1, 2, 3 y 4 para los valores 1, 2, 3 y 4. Las acumuladas son 1, 3, 6 y 10, y las relativas 0,1, 0,3, 0,6 y 1. La ECDF en el 3 vale 0,6: el sesenta por ciento de los datos es menor o igual que 3. Verificación: el recuento con `Counter` y la suma corrida dan esas cifras.

### Pregunta 10

La correlación de Pearson entre x igual a menos tres, menos dos, menos uno, cero, uno, dos y tres, y su cuadrado y igual a x al cuadrado, es cero. ¿Significa que son independientes?

**Respuesta**: no. La y está totalmente determinada por la x, pero la relación es una parábola y no una recta. La parte izquierda y la derecha se cancelan en el promedio de productos y la correlación sale exactamente cero. La correlación solo mide la asociación lineal. Verificación: la función de correlación del ejemplo devuelve 0,0.

### Pregunta 11

En un estudio ficticio, el tratamiento A tuvo éxito en 273 de 350 casos y el B en 289 de 350. Separando en casos leves y graves, A logra 81 de 87 y 192 de 263, y B logra 234 de 270 y 55 de 80. ¿Qué tratamiento es mejor?

**Respuesta**: en el total, B parece mejor, con 82,6 por ciento frente a 78,0. Pero por tipo, A gana en los leves, 93,1 frente a 86,7, y en los graves, 73,0 frente a 68,8. Es una paradoja de Simpson: A trató muchos más casos graves, que son más difíciles. Decidir cuál lectura vale requiere saber cómo se asignaron los casos. Verificación: 273/350 es 0,78 y 289/350 es 0,8257.

### Pregunta 12

Un gráfico de barras muestra 50 y 52 con el eje vertical empezando en 49. ¿Cuántas veces más alta parece la segunda barra y cuál es la diferencia real?

**Respuesta**: las alturas visibles son 1 y 3, de modo que parece tres veces más alta. La diferencia real es 2 entre 50, es decir, un cuatro por ciento. El eje truncado exagera la diferencia. En un gráfico de barras el eje debe partir de cero, porque lo que se compara es la longitud. Verificación: `(52-49)/(50-49)` da 3 y `52/50` da 1,04.

<!-- pie:inicio -->
---

<div align="center">

**[← B20 Distribuciones continuas](../B20/README.md) · [↩ Volver a la guía del bloque B21](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B22 Muestreo →](../B22/README.md)**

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
