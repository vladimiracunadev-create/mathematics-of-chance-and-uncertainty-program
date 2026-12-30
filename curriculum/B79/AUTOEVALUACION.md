<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B79

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1937 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1937-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B78 IA avanzada](../B78/README.md) · [↩ Volver a la guía del bloque B79](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B80 Agentes de investigación →](../B80/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B79](../../assets/diagramas/paginas/curriculum_b79_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los entornos son simuladores sintéticos y neutrales.

### Pregunta 1

Con tus palabras, ¿qué diferencia al aprendizaje por refuerzo del supervisado?

**Respuesta**: en el supervisado cada ejemplo trae su respuesta correcta. En refuerzo no hay respuesta correcta a la vista: el agente actúa, recibe una recompensa a menudo tardía y debe deducir qué decisiones la causaron. Además, lo que el agente hace cambia los datos que verá después.

### Pregunta 2

Un agente recibe una recompensa de uno en cada paso, para siempre. ¿Cuánto vale el retorno descontado con γ igual a 0,9? ¿Y con γ igual a 0,5?

**Respuesta**: la suma geométrica vale uno dividido por uno menos γ. Con 0,9 da 10. Con 0,5 da 2. Cuanto más paciente es el agente, más valioso le parece el mismo flujo. Verificación: `1/(1-0.9)` da 10 y `1/(1-0.5)` da 2.

### Pregunta 3

En la cadena de cuatro estados del bloque (avanzar funciona con probabilidad 0,8, cada paso cuesta 1, la meta da 10), calcula la primera estimación del valor de s2 partiendo de valores cero.

**Respuesta**: con probabilidad 0,8 se llega a la meta y se recibe 10, y con 0,2 se queda y se recibe menos 1. La estimación es 0,8 por 10 más 0,2 por menos 1, es decir 7,8. Verificación: `0.8*10 + 0.2*(-1)` da 7,8.

### Pregunta 4

Con esa misma cadena y γ igual a 0,9, el valor óptimo V de s2 cumple V = 7,8 + 0,18 V. Despeja V.

**Respuesta**: pasando 0,18 V al otro lado queda 0,82 V igual a 7,8, así que V es 7,8 dividido por 0,82, unos 9,51. El 0,18 sale de 0,2 por 0,9, la probabilidad de quedarse multiplicada por el descuento. Verificación: `7.8/0.82` da 9,5122.

### Pregunta 5

Un agente cree que el estado s vale 5. Tras un paso recibe menos 1 y llega a un estado que estima en 8. Con γ de 0,9 y tasa de aprendizaje de 0,1, ¿cuál es el nuevo valor de s por diferencias temporales?

**Respuesta**: el objetivo es menos 1 más 0,9 por 8, que da 6,2. El error es 6,2 menos 5, es decir 1,2. El nuevo valor es 5 más 0,1 por 1,2, es decir 5,12. Verificación: `5 + 0.1*((-1 + 0.9*8) - 5)` da 5,12 (con redondeo de coma flotante).

### Pregunta 6

¿Qué diferencia hay entre SARSA y Q-learning, y cuándo pueden dar políticas distintas?

**Respuesta**: SARSA actualiza con la acción que realmente elegirá a continuación, incluida la exploración. Q-learning actualiza con el mejor valor posible, aunque no lo vaya a elegir. Dan políticas distintas cuando explorar es costoso, por ejemplo cerca de un acantilado ficticio: SARSA aprende un camino prudente y Q-learning uno pegado al borde.

### Pregunta 7

En una máquina de premios ficticia, un agente voraz sin exploración repite siempre el brazo con mejor promedio. ¿Qué riesgo corre?

**Respuesta**: puede quedarse con un brazo mediocre por una racha de suerte inicial y no volver a probar los otros. En la simulación del bloque, con tres brazos de 0,3, 0,5 y 0,6, en 102 de 200 repeticiones el brazo más usado no era el mejor. Un poco de exploración (epsilon de 0,1) subió el promedio de 497 a unos 567 premios en mil tiradas.

### Pregunta 8

Un registro de decisiones eligió la acción 1 solo el 5 % de las veces. Quieres evaluar una política nueva que la elige el 90 %. ¿Cuál es el peso de importancia de esas observaciones y qué consecuencia tiene?

**Respuesta**: el peso es 0,9 dividido por 0,05, es decir 18. Pocas observaciones cargan con mucho peso, así que la estimación es insesgada pero muy inestable: en la simulación del bloque la dispersión pasó de unos 0,06 a unos 0,22. Si el registro nunca hubiera elegido esa acción, no se podría estimar nada. Verificación: `0.9/0.05` da 18.

### Pregunta 9

Un entorno premia con 1 cada paso por una casilla marcada y con 10 una sola vez al llegar a la meta. Con γ de 0,99, ¿qué conviene al agente y qué enseña el caso?

**Respuesta**: dar vueltas durante cien pasos suma unos 63,40 descontados, mientras que ir a la meta suma unos 6,73. El agente prefiere dar vueltas, y hace bien: optimiza lo que se escribió. El problema es la recompensa, no el algoritmo. Verificación: `sum(0.99**t for t in range(100))` da 63,40.

### Pregunta 10

En la cadena, Q-learning aprendió una política con retorno medio de unos 5,01. La regla «siempre avanzar» da 5,01 también. ¿Qué conclusión es honesta?

**Respuesta**: el aprendizaje redescubrió una regla que se podía escribir a mano, así que no aporta ventaja sobre esa línea base. Comparar solo con la política aleatoria (0,64) habría exagerado el logro. Hay que comparar con varias políticas simples y mostrar la dispersión sobre varias semillas.

### Pregunta 11

¿Puede un agente de aprendizaje por refuerzo, o uno basado en computación cuántica, predecir los números de una lotería genuinamente aleatoria?

**Respuesta**: no. Los resultados de un sorteo genuino son independientes e impredecibles, y ningún método tiene ventaja sistemática. Un acierto en una simulación breve es suerte y desaparece al repetir. Una afirmación contraria es comercial hasta que exista un experimento reproducible, con línea base clásica y fuente primaria verificable.

### Pregunta 12

¿Por qué conviene reportar varias semillas y no solo la mejor?

**Respuesta**: porque los resultados dependen del azar de cada ejecución. Presentar la mejor selecciona suerte y exagera el rendimiento. La media y la dispersión sobre todas las semillas muestran qué se puede esperar de forma razonable.

<!-- pie:inicio -->
---

<div align="center">

**[← B78 IA avanzada](../B78/README.md) · [↩ Volver a la guía del bloque B79](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B80 Agentes de investigación →](../B80/README.md)**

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
