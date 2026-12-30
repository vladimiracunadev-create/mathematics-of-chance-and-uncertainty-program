<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B59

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

**[← B58 Eventos en vivo](../B58/README.md) · [↩ Volver a la guía del bloque B59](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B60 Mercados de predicción →](../B60/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B59](../../assets/diagramas/paginas/curriculum_b59_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los datos son sintéticos o hipotéticos.

### Pregunta 1

Un equipo gana cada mapa con probabilidad 0,55 y los mapas son independientes. ¿Con qué probabilidad gana una serie al mejor de tres?

**Respuesta**: 0,5748. Gana si consigue dos mapas seguidos (0,55 · 0,55 = 0,3025) o dos de tres con una derrota intermedia (2 · 0,55² · 0,45 = 0,27225). Suma: 0,57475, que redondeado da 0,5748. Verificación: la función de serie del ejemplo 1 devuelve 0,5748.

### Pregunta 2

¿Por qué un formato al mejor de cinco no puede dar ventaja a un equipo cuya probabilidad por mapa es exactamente 0,5?

**Respuesta**: Porque alargar la serie solo amplifica una ventaja que ya existe. Con 0,5 por mapa, la simetría hace que la probabilidad de ganar la serie sea 0,5 para cualquier número de mapas. Verificación numérica: la serie al mejor de uno, tres y cinco da 0,5 en los tres casos.

### Pregunta 3

Con 0,55 por mapa, ¿cuánto sube la probabilidad al pasar de mejor de tres a mejor de cinco? ¿Qué supuesto lleva el cálculo?

**Respuesta**: Pasa de 0,5748 a 0,5931, unos 1,8 puntos porcentuales. El supuesto es que los mapas son independientes y con la misma probabilidad cada uno; en la práctica el ánimo o la información acumulada pueden romperlo.

### Pregunta 4

Seiscientas tiradas de un dado virtual dan 98, 107, 94, 100, 105 y 96. Calcula el estadístico de ji cuadrado e interprétalo.

**Respuesta**: Esperado: 100 por cara. Diferencias: -2, 7, -6, 0, 5, -4; cuadrados: 4, 49, 36, 0, 25, 16; suma 130; dividido entre 100 da 1,3. Con cinco grados de libertad el valor crítico al 5 % es de unos 11,07, así que 1,3 no da evidencia contra la uniformidad. Eso no prueba que el generador sea perfecto, solo que esta prueba con estos datos no detecta nada.

### Pregunta 5

Con recuentos 120, 95, 100, 85, 100 y 100 en seiscientas tiradas, el estadístico es 6,5. ¿Concluyes que el dado es justo?

**Respuesta**: No se puede concluir eso. 6,5 queda por debajo de 11,07, así que no se rechaza la uniformidad, pero con solo seiscientas tiradas la prueba tiene poca potencia: una desviación moderada sigue siendo compatible con el azar. Ausencia de evidencia no es evidencia de ausencia. Verificación: (400+25+0+225+0+0)/100 = 6,5.

### Pregunta 6

Un personaje pasa de 52 % a 48 % de victorias tras un parche, con mil partidas por periodo. ¿La diferencia es concluyente?

**Respuesta**: No. El error típico de la diferencia es de unos 0,0223 y el intervalo aproximado al 95 % va de -0,004 a 0,084, que incluye el cero. El estadístico z es de unos 1,79, menor que 1,96. Con cien partidas por periodo, z baja a 0,57. Además habría que comprobar si cambió la población que usa el personaje.

### Pregunta 7

¿Por qué no conviene unir datos de dos versiones del juego para tener más muestra?

**Respuesta**: Porque cada versión es, en la práctica, un juego distinto. Más filas de otro juego no son más datos del mismo. Lo correcto es etiquetar la versión, analizar por separado y justificar por escrito cuándo se pueden combinar, porque la comparabilidad exige que lo medido signifique lo mismo.

### Pregunta 8

Un simulador asigna 1,6 goles esperados al local y 1,1 al visitante con distribución de Poisson. ¿Qué probabilidades de victoria local, empate y victoria visitante resultan?

**Respuesta**: Por cálculo exacto: 0,4896, 0,2489 y 0,2615, que suman 1. Una simulación de cien mil partidos con semilla 59 dio 0,4914, 0,2492 y 0,2594. Las diferencias son error de simulación. Esto no valida el modelo respecto al fútbol real: solo muestra que la simulación reproduce lo que el modelo implica.

### Pregunta 9

Con ratings de 1600 y 1500, ¿qué probabilidad esperada de victoria da la fórmula de Elo al favorito? ¿Y con 200 puntos de diferencia?

**Respuesta**: Con 100 puntos: 1 / (1 + 10^(-0,25)) = 0,64. Con 200 puntos: 0,7597. La fórmula es un modelo de valoración con supuestos, no una ley sobre los equipos.

### Pregunta 10

¿Cuántas partidas hacen falta para estimar una tasa de victoria con margen de error de 2 puntos al 95 % de confianza, en el caso más desfavorable?

**Respuesta**: 1,96² · 0,25 / 0,02² = 2401 partidas. Con margen de 5 puntos bastan 385. Reducir el margen a la mitad exige cuatro veces más datos, y todos deben proceder de la misma versión.

### Pregunta 11

Explica con tus palabras la diferencia entre una física simulada y un RNG en un juego virtual.

**Respuesta**: En una física simulada el resultado sale de posiciones, velocidades y colisiones calculadas; con las mismas condiciones iniciales, se repite. En un RNG el resultado se decide sorteando un número y comparándolo con una tabla; se repite solo si se repite la semilla. Desde fuera pueden parecer iguales, por eso hay que revisar la documentación y comprobar la distribución.

### Pregunta 12

Un patrón de resultados de un equipo se aparta mucho de lo esperado. ¿Es prueba de manipulación? ¿Qué harías?

**Respuesta**: No es prueba, es una señal que merece revisión. Un enfoque defensivo documenta el patrón, comprueba explicaciones inocentes (cambio de versión, alineación, muestra pequeña), aplica un procedimiento justo y respeta la presunción de inocencia y la privacidad. Un umbral estricto reduce falsas alarmas pero deja pasar más casos reales.

### Pregunta 13

¿Por qué sustituir el nombre de un jugador por un código no garantiza su anonimato?

**Respuesta**: Eso es seudonimización. Combinar varios datos (horarios, rendimiento, región, nivel) puede volver a identificar a una persona. Por eso conviene minimizar los datos recogidos, separar la identidad del análisis y proteger lo guardado; las normas aplicables varían según jurisdicción y deben verificarse.

### Pregunta 14

Una animación muestra un partido virtual con jugadores y comentarista. ¿Es un hecho deportivo?

**Respuesta**: No. Es la visualización de un resultado generado por un modelo o por un RNG con equipos ficticios. Lo que se puede auditar son los supuestos, los parámetros, la semilla y la distribución de resultados, no un rendimiento humano.

<!-- pie:inicio -->
---

<div align="center">

**[← B58 Eventos en vivo](../B58/README.md) · [↩ Volver a la guía del bloque B59](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B60 Mercados de predicción →](../B60/README.md)**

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
