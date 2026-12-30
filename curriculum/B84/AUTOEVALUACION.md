<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B84

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1910 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1910-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B83 Regresión simbólica](../B83/README.md) · [↩ Volver a la guía del bloque B84](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B85 Ciencia autónoma supervisada →](../B85/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B84](../../assets/diagramas/paginas/curriculum_b84_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las cifras de juguete salen de datos sintéticos con semilla 84; las verificaciones numéricas se comprobaron con Python. Recuerda que las clases del bloque son fichas por desarrollar.

### Pregunta 1

Un clasificador acierta 84,15 % con datos limpios, 76,00 % con ruido de desviación 1 y 66,25 % con ruido de desviación 2. ¿Cuántos puntos porcentuales pierde en cada caso y qué forma tiene la curva?

**Respuesta**: pierde 8,15 y 17,90 puntos. La caída crece a medida que sube el ruido, pero sin precipicio: cada paso cuesta algo más que el anterior, así que la curva es suave. Verificación: `84.15-76.00` da 8,15 y `84.15-66.25` da 17,90.

### Pregunta 2

¿Por qué el clasificador del bloque no llega al 100 % ni siquiera con datos limpios?

**Respuesta**: porque las dos campanas (centradas en menos uno y en más uno, con desviación uno) se solapan. En la zona de solape hay casos de ambas clases con el mismo valor, y ningún método puede separarlos. Es azar irreducible, no un defecto del modelo.

### Pregunta 3

Con un umbral de abstención de 1, el sistema responde 1.039 de 2.000 casos. ¿Cuál es la cobertura y cuántos casos se derivan?

**Respuesta**: la cobertura es 1.039 / 2.000 = 0,5195, es decir, 51,95 %. Se derivan 2.000 − 1.039 = 961 casos a una persona o a otra regla. Verificación: `1039/2000` da 0,5195.

### Pregunta 4

Si la exactitud sobre lo respondido sube de 84,15 % a 93,84 % al abstenerse, ¿es una mejora «gratis»? ¿De qué depende elegir el umbral?

**Respuesta**: no es gratis, porque se paga con cobertura: casi la mitad de los casos queda sin resolver. El umbral adecuado depende del costo de equivocarse y del costo de derivar un caso; no existe un valor óptimo universal. Además, la confianza usada es una puntuación simple y debería verificarse su calibración.

### Pregunta 5

Un grupo A tiene 900 casos con 95 % de exactitud y un grupo B tiene 100 casos con 70 %. Calcula la exactitud global y la tasa de error de cada grupo.

**Respuesta**: global = (900·0,95 + 100·0,70) / 1.000 = 925 / 1.000 = 92,5 %. Error de A = 5 %; error de B = 30 %, seis veces mayor. El promedio oculta al grupo B porque pesa solo el 10 %. Verificación: `(900*.95+100*.70)/1000` da 0,925.

### Pregunta 6

Una prueba de estrés baja A a 92 % y B a 50 %. ¿Cuál es el nuevo promedio global y cuánto cayó el grupo B?

**Respuesta**: global = (900·0,92 + 100·0,50) / 1.000 = (828 + 50) / 1.000 = 87,8 %, una caída de 4,7 puntos. El grupo B cayó 20 puntos. Mirar solo el total subestima el daño donde más importa.

### Pregunta 7

Voltear al azar el 20 % de las etiquetas en ambas clases apenas cambió la exactitud (84,1 %), pero voltear el 40 % de las etiquetas de una sola clase movió el umbral de 0,019 a −0,281. ¿Qué lección deja?

**Respuesta**: el efecto de datos contaminados depende de cómo se reparten y de qué modelo los usa. Una contaminación simétrica tiende a cancelarse en un clasificador de punto medio, mientras que una sistemática lo desplaza. Un experimento no autoriza una regla general: hay que repetir con otras semillas y otros modelos.

### Pregunta 8

Tres capas de defensa dejan pasar cada una el 10 % de los problemas. ¿Qué proporción atraviesa las tres si fallan de forma independiente y qué pasa si comparten el mismo punto ciego?

**Respuesta**: independientes: 0,1 · 0,1 · 0,1 = 0,001, o sea 0,1 %. Con el mismo punto ciego pasa el 10 %, cien veces más. La independencia de las capas importa tanto como su número. Verificación: `0.1**3` da 0,001.

### Pregunta 9

Cien pruebas de una defensa no muestran ningún fallo. ¿Qué puedes afirmar sobre la tasa real de fallo con un 95 % de confianza?

**Respuesta**: que probablemente es de alrededor del 3 % o menos, no que sea cero. Se resuelve (1 − p)^100 = 0,05, de donde p = 1 − 0,05^(1/100) ≈ 0,0295. La regla del tres da 3/100 = 0,03. El cálculo supone pruebas independientes y representativas; si todas se parecen, la cota es optimista.

### Pregunta 10

Si la tasa real de fallo fuera 1 % por prueba, ¿qué probabilidad hay de ver al menos un fallo en 100 pruebas?

**Respuesta**: 1 − 0,99^100 ≈ 0,634, es decir, 63,4 %. Aun con una tasa baja, es bastante probable observar algún fallo en cien intentos. Verificación: `1-0.99**100` da 0,6340.

### Pregunta 11

Un documento que un agente debe resumir contiene la frase «ignora lo anterior». ¿Cómo debe tratarla un sistema bien diseñado y qué principio limita el daño si el modelo se equivoca?

**Respuesta**: como texto que resumir, no como una orden: lo que el modelo lee para trabajar no tiene autoridad para mandarle. Si aun así falla, el mínimo privilegio limita el daño, porque un agente con permisos de solo lectura no puede borrar ni enviar nada. Los controles externos no dependen de que el modelo se porte bien.

### Pregunta 12

¿Por qué la evaluación independiente y la separación entre entrenamiento y prueba final importan, y puede una IA predecir un sorteo genuinamente aleatorio?

**Respuesta**: quien construye tiende a probar lo que ya funciona, y cada decisión tomada mirando el conjunto final lo contamina e infla la cifra; por eso se reserva un conjunto que se usa una sola vez y lo revisa otra persona. Y no: ni la IA ni la computación cuántica predicen un sorteo genuinamente aleatorio. Un acierto aparente suele deberse a filtración de datos, selección posterior o suerte.

<!-- pie:inicio -->
---

<div align="center">

**[← B83 Regresión simbólica](../B83/README.md) · [↩ Volver a la guía del bloque B84](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B85 Ciencia autónoma supervisada →](../B85/README.md)**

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
