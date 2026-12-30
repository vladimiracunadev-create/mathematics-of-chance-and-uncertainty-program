<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B33

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2542 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2542-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B32 Optimización discreta](../B32/README.md) · [↩ Volver a la guía del bloque B33](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B34 Decisiones y utilidad →](../B34/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B33](../../assets/diagramas/paginas/curriculum_b33_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Con n repeticiones independientes, ¿de qué depende el error estándar de un promedio y qué ocurre si multiplicas n por cien?

**Respuesta**: el error estándar es sigma entre la raíz de n, donde sigma es la desviación típica de una sola observación. Si n se multiplica por cien, la raíz de n se multiplica por diez y el error se divide entre diez, no entre cien. Por eso ganar una cifra decimal cuesta cien veces más cálculo. Verificación: para dos dados y la suma siete, sigma vale 0,3727 y los errores estándar para n igual a 100, 10.000 y 1.000.000 son aproximadamente 0,037, 0,0037 y 0,00037.

### Pregunta 2

¿Cuántos lanzamientos de dos dados hacen falta, aproximadamente, para estimar la probabilidad de sacar siete con un intervalo de semiancho 0,01 al 95 %?

**Respuesta**: n es 1,96 al cuadrado por p por uno menos p, dividido entre el semiancho al cuadrado. Con p igual a 1/6 queda 3,8416 por 0,13889 entre 0,0001, que da unos 5.336 lanzamientos. Verificación: `1.96**2*(1/6)*(5/6)/0.01**2` da 5335,56.

### Pregunta 3

¿Qué diferencia hay entre fijar una semilla y probar semillas hasta que el resultado guste?

**Respuesta**: fijar la semilla antes de mirar el resultado y anotarla da reproducibilidad: otra persona puede repetir el experimento y obtener las mismas cifras. Probar semillas hasta obtener un resultado favorable es manipular el experimento, porque se escoge el azar que conviene sin declararlo. La semilla no hace correcto un resultado; solo lo hace repetible.

### Pregunta 4

Para una exponencial con tasa lambda igual a 0,5, ¿qué valor produce el muestreo inverso cuando el uniforme es 0,5? ¿Y cuando es 0,9?

**Respuesta**: la fórmula es x igual a menos el logaritmo de uno menos u, dividido entre lambda. Con u igual a 0,5 sale menos ln(0,5) entre 0,5, es decir 1,3863, que es la mediana. Con u igual a 0,9 sale 4,6052. Verificación: `-math.log(1-0.5)/0.5` da 1,3863 y `-math.log(1-0.9)/0.5` da 4,6052.

### Pregunta 5

Se muestrea la densidad 6x(1−x) en el intervalo de cero a uno con rechazo y envolvente de altura 1,5. ¿Qué fracción de intentos se acepta? ¿Y si la altura fuera 3?

**Respuesta**: la fracción aceptada es uno entre la altura de la envolvente, porque el área bajo la densidad vale uno. Con 1,5 se acepta 2/3, unos 66,7 %. Con 3 solo se acepta 1/3. El método sigue siendo correcto, pero gasta el doble de intentos. Verificación: una ejecución con 50.000 aceptados dio 66,9 %.

### Pregunta 6

¿Por qué las variables antitéticas ayudaron al estimar la media de e elevado a U pero no ayudarían con una función que sube y baja?

**Respuesta**: la función e elevado a u es creciente. Si U es pequeña, uno menos U es grande, y los dos valores se compensan al promediarlos, así que la pareja fluctúa menos. Con una función que sube y baja, los valores en u y en uno menos u pueden ser parecidos o incluso estar correlacionados positivamente, y entonces no hay compensación y la varianza no baja. Verificación: la varianza de los términos bajó de 0,2416 a 0,0039, y el error estándar de 0,00348 a 0,00063.

### Pregunta 7

Se quiere estimar la probabilidad de que una normal estándar supere 4. ¿Por qué falla la simulación simple y cómo ayuda el importance sampling?

**Respuesta**: la probabilidad exacta es de unos 0,0000317, así que en cien mil muestras solo caen unas tres por encima de 4 y el error relativo es de más del 50 %. Con importance sampling se muestrea de una normal centrada en 4, donde el suceso es frecuente, y cada muestra se corrige con el peso e elevado a menos 4y más 8. Verificación: la simulación simple dio 0,00002; la ponderada, 0,0000316, con error relativo cercano al 0,7 %.

### Pregunta 8

Diez replicaciones independientes de mil lanzamientos dieron una media de 0,1674 y desviación típica 0,0134 entre replicaciones. ¿Cuál es el error estándar de la media global?

**Respuesta**: se divide la desviación típica entre replicaciones entre la raíz del número de replicaciones: 0,0134 entre la raíz de 10, que es 0,0042. Se usa esta forma porque cada replicación se trata como una observación independiente, lo que evita suponer independencia dentro de cada una. Verificación: `0.01342/10**0.5` da 0,00424.

### Pregunta 9

Un simulador da el mismo resultado equivocado con veinte semillas distintas. ¿Quiere decir que está validado?

**Respuesta**: no. Que el resultado sea estable entre semillas indica poca variabilidad estadística, no corrección. Un error sistemático en el código da el mismo valor equivocado con todas las semillas. La validación exige comparar con una solución exacta, con casos límite o con otra implementación independiente.

### Pregunta 10

¿Por qué no debe usarse un generador pensado para simulación al crear una clave secreta?

**Respuesta**: porque un generador de simulación se diseña por su uniformidad, largo periodo y velocidad, y su secuencia es reproducible a partir de la semilla. Si alguien conoce o adivina el estado, puede predecir los valores siguientes. Una clave secreta necesita impredecibilidad, que los generadores de seguridad intentan garantizar con mecanismos distintos.

### Pregunta 11

En una simulación de la cola de una ventanilla, los tiempos de espera de clientes seguidos son correlacionados. ¿Qué error comete quien calcula el error estándar como si fueran independientes y qué remedio hay?

**Respuesta**: subestima el error, porque la correlación positiva hace que la información efectiva sea menor que el número de observaciones. El remedio es usar replicaciones independientes, con una semilla distinta para cada una, o agrupar las observaciones en lotes largos y tratar cada lote como una observación.

### Pregunta 12

Un estudiante dice: «Mil millones de simulaciones cumplen la propiedad, así que está demostrada». ¿Qué le respondes?

**Respuesta**: que una simulación explora casos y no recorre todos. Puede refutar una afirmación si encuentra un contraejemplo, pero no la demuestra, porque la propiedad podría fallar en casos no visitados. Y si el modelo simulado difiere del real, tampoco prueba nada sobre el sistema real. Este es el sentido de la justificación del bloque: la simulación no sustituye una prueba.

<!-- pie:inicio -->
---

<div align="center">

**[← B32 Optimización discreta](../B32/README.md) · [↩ Volver a la guía del bloque B33](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B34 Decisiones y utilidad →](../B34/README.md)**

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
