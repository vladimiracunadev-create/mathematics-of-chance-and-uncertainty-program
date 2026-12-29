<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B78

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1778 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1778-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B77 Evaluación predictiva](../B77/README.md) · [↩ Volver a la guía del bloque B78](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B79 Aprendizaje por refuerzo →](../B79/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B78](../../assets/diagramas/paginas/curriculum_b78_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los datos son ficticios.

### Pregunta 1

Una neurona recibe las entradas 1 y 2 con pesos 0,5 y −1,0 y sesgo 0. Calcula su suma y su salida con ReLU.

**Respuesta**: la suma es 0,5 por 1 más −1,0 por 2, es decir −1,5. La ReLU deja pasar los positivos y convierte los negativos en cero, así que la salida es 0. Verificación: `max(0, 0.5*1 - 1.0*2)` da 0.

### Pregunta 2

¿Por qué una red de varias capas sin función de activación no es más expresiva que una sola capa?

**Respuesta**: porque cada capa sería una operación lineal y encadenar operaciones lineales da otra operación lineal. Toda la red equivaldría a una sola capa y solo trazaría fronteras rectas. La no linealidad es lo que permite curvar la frontera, por ejemplo para resolver el «o exclusivo».

### Pregunta 3

Una red tiene 784 entradas, una capa oculta de 128 neuronas y 10 salidas. ¿Cuántos parámetros tiene, contando sesgos?

**Respuesta**: la primera capa tiene 784 por 128 pesos más 128 sesgos, y la segunda 128 por 10 pesos más 10 sesgos. El total es 100.352 + 128 + 1.280 + 10 = 101.770. Verificación: `784*128+128+128*10+10` da 101770.

### Pregunta 4

En la red diminuta de la guía, la probabilidad de salida fue 0,343 y la etiqueta era 1. ¿Cuánto vale la pérdida y cuánto la derivada respecto de la suma de salida?

**Respuesta**: la pérdida es −ln(0,343), que vale 1,070. La derivada respecto de la suma de salida es p menos y, o sea 0,343 − 1 = −0,657. El signo negativo indica que subir la suma de salida bajaría la pérdida. Verificación: `-math.log(0.343)` da 1,07.

### Pregunta 5

¿Qué pasa si la tasa de aprendizaje es demasiado grande? ¿Y si es demasiado pequeña?

**Respuesta**: si es demasiado grande, los pasos se pasan del mínimo y la pérdida oscila o incluso crece. Si es demasiado pequeña, el entrenamiento avanza tan despacio que puede no llegar a una buena solución en un tiempo razonable. Se busca un valor intermedio, a menudo ajustándolo con datos de validación.

### Pregunta 6

Una consulta (1, 0) se compara con las claves (1, 0), (0, 1) y (1, 1). Calcula los pesos de atención, dividiendo por la raíz de 2.

**Respuesta**: los productos escalares son 1, 0 y 1, que tras dividir por 1,414 dan 0,707, 0 y 0,707. Las exponenciales son 2,028, 1 y 2,028, con suma 5,056. Los pesos son 0,401, 0,198 y 0,401, que suman uno. Verificación: se repite el cálculo con `math.exp` y da esos valores.

### Pregunta 7

¿Para qué sirve dividir por la raíz de la dimensión en la atención?

**Respuesta**: para evitar que los productos escalares crezcan con la dimensión de los vectores. Si crecen demasiado, el softmax se vuelve casi una elección de un solo elemento y los gradientes se hacen muy pequeños. La división mantiene los valores en una escala manejable.

### Pregunta 8

Con «rey» = (0,9; 0,1; 0,4) y «mesa» = (0,1; 0,9; 0,2), ¿cuánto vale el coseno y qué indica?

**Respuesta**: el producto escalar es 0,09 + 0,09 + 0,08 = 0,26. Las longitudes valen 0,990 y 0,927 aproximadamente, y su producto es 0,918. El coseno es 0,283. Indica poco parecido en este espacio inventado. Verificación: el cálculo con Python da 0,2832.

### Pregunta 9

Una serie con ciclo de cuatro pasos tiene como entrenamiento 10, 12, 14, 11 repetido tres veces. La prueba es 10, 12, 14, 13. Calcula el error absoluto medio del pronóstico ingenuo y del estacional ingenuo.

**Respuesta**: el ingenuo repite 11, con errores 1, 1, 3 y 2, y promedio 1,75. El estacional repite 10, 12, 14, 11, con errores 0, 0, 0 y 2, y promedio 0,5. Verificación: ambos promedios se comprobaron con código.

### Pregunta 10

Con los datos de la pregunta anterior, el error del pronóstico ingenuo dentro del entrenamiento vale 2,091. ¿Cuánto vale el error escalado del estacional?

**Respuesta**: es 0,5 dividido entre 2,091, o sea 0,239. Las diferencias consecutivas del entrenamiento son 2, 2, 3, 1 repetidas, y suman 23 en once pasos, que da 2,091. Un valor menor que uno indica que el modelo supera a la referencia.

### Pregunta 11

¿Por qué barajar al azar los datos de una serie temporal antes de dividir en entrenamiento y prueba es un error?

**Respuesta**: porque el modelo podría entrenar con observaciones posteriores a las que luego debe predecir. Eso es una fuga temporal y produce errores falsamente pequeños. La validación correcta respeta el orden: se entrena con el pasado y se prueba con el futuro, y se repite avanzando el origen.

### Pregunta 12

Tres modelos predicen 10, 20 y 30. A da 12, 18 y 33; B da 8, 23 y 28. Calcula el error medio de cada uno y del promedio de ambos.

**Respuesta**: A tiene errores 2, 2 y 3, con media 2,33. B tiene errores 2, 3 y 2, con media 2,33. El promedio da 10, 20,5 y 30,5, con errores 0, 0,5 y 0,5, y media 0,33. Mejora porque los errores van en direcciones opuestas. Verificación: calculado con Python.

### Pregunta 13

Entre cien modelos igual de buenos, ¿por qué el mejor en validación no es una estimación honesta de su rendimiento futuro?

**Respuesta**: porque se eligió precisamente el que tuvo más suerte en esa validación, y esa suerte no se repetirá. La estimación queda inflada. La solución es reservar datos que nadie use durante la búsqueda y evaluarlos una sola vez al final, o usar validación anidada.

### Pregunta 14

Las proporciones de una variable eran 0,5, 0,3 y 0,2 en entrenamiento y son 0,3, 0,3 y 0,4 ahora. Calcula el índice de estabilidad poblacional.

**Respuesta**: la suma por tramos es (0,3−0,5)·ln(0,3/0,5) + 0 + (0,4−0,2)·ln(0,4/0,2), que da 0,241. Es una señal de cambio que merece revisión; el umbral exacto es una regla práctica y no una ley. Verificación: `0.2408` con Python.

### Pregunta 15

Un intervalo anunciado como del noventa por ciento contiene el valor real en siete de diez casos. ¿Qué conclusión sacas?

**Respuesta**: la cobertura observada es del setenta por ciento, menor que la anunciada, así que el intervalo es demasiado estrecho y está mal calibrado. Con solo diez casos la conclusión es débil, así que conviene comprobarlo con más datos antes de afirmar algo firme.

### Pregunta 16

Explica la diferencia entre incertidumbre aleatoria y epistémica y di cuál reduce más datos.

**Respuesta**: la aleatoria es el ruido propio del fenómeno, como el resultado de un dado justo, y no desaparece con más datos. La epistémica nace de saber poco o de un modelo mal elegido y sí puede reducirse con más información o mejores modelos. Ninguna red puede predecir un sorteo genuinamente aleatorio.

### Pregunta 17

Un modelo da mucha importancia a una variable. ¿Se puede concluir que esa variable causa el resultado?

**Respuesta**: no. La importancia describe lo que el modelo usa, no lo que causa el fenómeno. La variable puede estar correlacionada con la causa real. Para hablar de causas hacen falta otro tipo de diseño y de análisis.

### Pregunta 18

Un anuncio promete que una IA cuántica predice los números de un sorteo. ¿Qué preguntas harías?

**Respuesta**: contra qué línea base se comparó, con qué datos y en qué condiciones, si el resultado fue teoría, simulación o experimento medido, y si lo reproduce alguien independiente. Si el mecanismo del sorteo es genuinamente aleatorio, ninguna técnica clásica ni cuántica puede predecirlo, por lo que la afirmación no es creíble.

<!-- pie:inicio -->
---

<div align="center">

**[← B77 Evaluación predictiva](../B77/README.md) · [↩ Volver a la guía del bloque B78](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B79 Aprendizaje por refuerzo →](../B79/README.md)**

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
