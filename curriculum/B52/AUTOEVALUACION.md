<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B52

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1627 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1627-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B51 Hípica: estructura](../B51/README.md) · [↩ Volver a la guía del bloque B52](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B53 Modelos hípicos →](../B53/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B52](../../assets/diagramas/paginas/curriculum_b52_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Los datos son sintéticos y las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

¿Por qué el nombre de un caballo no sirve como clave primaria? Da dos motivos.

**Respuesta**: porque no cumple las condiciones de una clave. Puede repetirse entre animales distintos, así que no es único. Y puede cambiar a lo largo de la vida del animal o escribirse de varias formas, así que no es estable. Se crea un identificador propio, sin significado, y el nombre se guarda como atributo con fechas de vigencia.

### Pregunta 2

Una tabla sintética contiene «Lucero Azul», «LUCERO  AZUL», «Lucéro Azul», «Lucero-Azul», «Luzero Azul» y «Trueno Gris». Tras quitar acentos, pasar a minúsculas, cambiar signos por espacios y colapsar espacios, ¿cuántas cadenas distintas quedan?

**Respuesta**: tres: «lucero azul», «luzero azul» y «trueno gris». Las cuatro primeras variantes coinciden tras normalizar. «Luzero Azul» sigue distinta porque la diferencia es una letra, no de forma. Verificación: el conjunto de cadenas normalizadas tiene 3 elementos.

### Pregunta 3

¿Qué distancia de edición hay entre «lucero azul» y «luzero azul»? ¿Basta para fusionarlos?

**Respuesta**: la distancia es 1, porque se cambia una sola letra. No basta: una distancia pequeña es una pista, no una prueba, y dos animales distintos pueden tener nombres casi iguales. Hay que pedir evidencia adicional, como la fecha de nacimiento, y registrar la decisión. Verificación: con la función de distancia de edición, entre «lucero azul» y «trueno gris» da 8, mucho mayor.

### Pregunta 4

Convierte el tiempo 1:12,45 a segundos y calcula la velocidad media en una carrera de 1.200 metros, en metros por segundo y en kilómetros por hora.

**Respuesta**: 1 minuto son 60 segundos, así que el tiempo es 60 + 12,45 = 72,45 segundos. La velocidad media es 1.200 / 72,45 ≈ 16,56 metros por segundo. Al multiplicar por 3,6 resultan unos 59,6 kilómetros por hora. Verificación: `1200/72.45` da 16,563 y por 3,6 da 59,627.

### Pregunta 5

Un estadio mide 201,168 metros. ¿Cuántos metros son 8 estadios y qué distancia conocida es?

**Respuesta**: 8 × 201,168 = 1.609,344 metros, que es una milla estatutaria. La conversión inversa, 1.609,344 / 201,168, devuelve exactamente 8. Verificación: `8*201.168` da 1609.344.

### Pregunta 6

Con los tiempos 72,4; 71,8; 73,0; 71,2 y 72,0 de un mismo caballo, calcula la media de las tres carreras anteriores a la cuarta. Después calcula la media «con fuga» que incluye la propia cuarta, y explica por qué la segunda es incorrecta.

**Respuesta**: las tres anteriores son la primera, la segunda y la tercera: (72,4 + 71,8 + 73,0) / 3 = 72,4. La media con fuga usa la segunda, la tercera y la cuarta: (71,8 + 73,0 + 71,2) / 3 = 72,0. Es incorrecta porque contiene el valor que se quería describir, 71,2, y por eso se acerca más a él. Verificación: `mean(t[0:3])` da 72.4 y `mean(t[1:4])` da 72.0.

### Pregunta 7

Si una carrera fue el 20 de marzo de 2024 y la siguiente del mismo caballo el 25 de abril de 2024, ¿cuántos días de descanso hubo?

**Respuesta**: 36 días: quedan 11 días de marzo (del 20 al 31), más 25 de abril, que suman 36. Verificación: la resta de fechas en Python devuelve 36 días.

### Pregunta 8

Diez tiempos sintéticos son 70,0; 70,5; 71,0; 71,5; 72,0; 72,5; 73,0; 74,0; 75,0 y 76,0. Si los tres más lentos no se registran, ¿cuál es el error de la media de los observados respecto de la verdadera? ¿Qué tipo de ausencia es?

**Respuesta**: la media verdadera es 72,55 y la de los siete observados es 71,5, de modo que el error es 1,05 segundos por defecto. Es una ausencia no aleatoria (MNAR), porque falta justo por el valor que tiene, y por eso el sesgo siempre tiene el mismo signo. Verificación: `mean(x)` da 72.55 y `mean(x[:7])` da 71.5.

### Pregunta 9

Con los mismos diez tiempos, el cronómetro oficial se detiene en 74,0 y los tiempos mayores se guardan como 74,0. ¿Cuál es la media con tope, y por qué es mejor guardar un indicador de censura?

**Respuesta**: tres tiempos (74,0; 75,0 y 76,0) se guardan como 74,0, así que la media con tope es 72,25. El indicador permite saber que esos valores significan «74 o más» y no tiempos exactos, de modo que se puedan usar métodos que respeten la censura. Verificación: `mean([min(v, 74.0) for v in x])` da 72.25.

### Pregunta 10

Cinco caballos sintéticos tienen los puestos A: 1, 2, 1, 3; B: 8, 7; C: 2, 3, 2; D: 9; E: 6, 5, 7, 6. Calcula el puesto medio de todos y el de los que tienen al menos tres carreras. ¿Qué enseña la diferencia?

**Respuesta**: en total hay 14 resultados con suma 62, así que el puesto medio es 4,43. Los caballos A, C y E suman 11 resultados con suma 38, y el medio es 3,45. La diferencia de casi un puesto viene del filtro, que elimina a B y D. Enseña que un filtro cambia la población y que las conclusiones valen solo para la población filtrada.

### Pregunta 11

Una tabla de 8 filas tiene 2 tiempos vacíos, 1 negativo y un par carrera-caballo repetido. ¿Qué completitud y qué proporción de tiempos válidos tiene?

**Respuesta**: la completitud es 6 de 8, es decir, 0,75, porque 2 tiempos faltan. Los tiempos válidos, no vacíos y positivos, son 5 de 8, es decir, 0,625. El par repetido es un problema de unicidad, que se mide aparte. Verificación: 8 − 2 = 6 y 8 − 2 − 1 = 5.

### Pregunta 12

Diferencia el tiempo del hecho del tiempo de conocimiento con un ejemplo, y explica por qué importa para evitar la fuga.

**Respuesta**: el tiempo del hecho es cuándo ocurrió lo descrito, por ejemplo la llegada a la meta; el tiempo de conocimiento es cuándo se publicó o pudo usarse el dato, por ejemplo la publicación del resultado, o una corrección posterior. Para describir una situación en una fecha solo se pueden usar datos cuyo tiempo de conocimiento sea anterior o igual a ella. Si solo se guarda el valor final, es fácil usar por error algo que todavía no se sabía.

### Pregunta 13

¿Por qué una división aleatoria de carreras en entrenamiento y prueba suele ser un error cuando los datos tienen orden temporal?

**Respuesta**: porque la prueba puede contener carreras anteriores a algunas del entrenamiento, y entonces el modelo «ve el futuro». Además, la deriva hace que el periodo posterior se parezca menos al pasado, lo que una mezcla al azar oculta. La alternativa es una fecha de corte, con todo el entrenamiento antes y toda la prueba después.

### Pregunta 14

¿Qué garantiza un contrato de datos y qué no garantiza?

**Respuesta**: garantiza forma y reglas verificables: columnas, tipos, rangos, claves únicas, frecuencia de actualización. No garantiza veracidad: un tiempo puede ser positivo, estar en rango y ser falso. Por eso el contrato complementa, y no sustituye, la comparación con otras fuentes y el sentido común sobre el orden de magnitud.

<!-- pie:inicio -->
---

<div align="center">

**[← B51 Hípica: estructura](../B51/README.md) · [↩ Volver a la guía del bloque B52](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B53 Modelos hípicos →](../B53/README.md)**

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
