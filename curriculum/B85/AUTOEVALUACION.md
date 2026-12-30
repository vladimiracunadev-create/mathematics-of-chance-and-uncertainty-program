<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B85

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

**[← B84 IA adversarial y robustez](../B84/README.md) · [↩ Volver a la guía del bloque B85](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B86 Fundamentos cuánticos →](../B86/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B85](../../assets/diagramas/paginas/curriculum_b85_autoevaluacion.svg)
<!-- figura:fin -->

Preguntas de repaso del bloque «Ciencia autónoma supervisada». Todos los casos son ficticios; las cifras se comprobaron con código. Intenta responder antes de leer cada respuesta.

### Pregunta 1

¿Qué hace falsable a una hipótesis? Reescribe «el nuevo método es mejor» como hipótesis falsable.

**Respuesta**: una hipótesis es falsable si prohíbe algunos resultados posibles y se puede declarar de antemano qué observación la refutaría. Hacen falta una medida, una comparación y una regla de decisión. Ejemplo: «con 356 datos por grupo, el método nuevo eleva la tasa de acierto al menos cinco puntos sobre la línea base clásica ajustada; si la diferencia es menor, se rechaza». Verificación conceptual: la frase original no prohibía ningún resultado, la reescrita prohíbe todos los que den menos de cinco puntos.

### Pregunta 2

¿Por qué un prerregistro se escribe antes de ver los datos y qué debe incluir como mínimo?

**Respuesta**: porque su valor está en impedir que el análisis se elija después de conocer el resultado. Debe incluir hipótesis, variables, criterios de exclusión de datos, tamaño de muestra, prueba estadística y regla de decisión, con fecha. Si más tarde hay cambios, se declaran como desviaciones con su motivo; no se esconden.

### Pregunta 3

Calcula el tamaño de muestra por grupo para distinguir 0,30 de 0,40 con alfa de 0,05 a dos colas y potencia de 0,80.

**Respuesta**: con z_a = 1,9600 y z_b = 0,8416, p̄ = 0,35, la fórmula n = (z_a·√(2p̄(1−p̄)) + z_b·√(p1(1−p1)+p2(1−p2)))² / (p2−p1)² da 355,94, que se redondea a 356 por grupo. Verificación con la biblioteca estándar de Python: el código del ejemplo 1 imprime 355.94 y 356.

### Pregunta 4

Con solo 50 datos por grupo en el caso anterior, ¿qué potencia se tiene y qué implica?

**Respuesta**: la potencia es aproximadamente 0,184. El error típico de la diferencia es raíz de (0,3·0,7/50 + 0,4·0,6/50) ≈ 0,0949 y la diferencia real es 0,10. Implica que el experimento detectaría el efecto real menos de una vez de cada cinco, y un nulo sería poco informativo. Se verifica con el código del ejemplo 1.

### Pregunta 5

Se hacen 20 pruebas con alfa de 0,05 y todas las hipótesis son nulas. ¿Cuál es la probabilidad de al menos un falso positivo?

**Respuesta**: es 1 − 0,95^20 = 0,6415. La probabilidad de ningún falso positivo es 0,95^20 ≈ 0,3585. Con la corrección de Bonferroni, alfa por prueba es 0,05/20 = 0,0025 y la probabilidad de algún falso positivo baja a 1 − 0,9975^20 ≈ 0,0488. Una simulación con semilla 7 y 2.000 repeticiones dio 0,6495 y 0,0445, cercanas a esos valores.

### Pregunta 6

Aplica Bonferroni, Holm y Benjamini-Hochberg a los valores p 0,001; 0,008; 0,012; 0,030; 0,041; 0,049; 0,200; 0,450; 0,620; 0,900 con alfa de 0,05.

**Respuesta**: Bonferroni usa el umbral 0,05/10 = 0,005 y solo 0,001 pasa: un hallazgo. Holm compara con 0,005; 0,00556; 0,00625… y se detiene en 0,008, que no pasa: un hallazgo. Benjamini-Hochberg compara con 0,005; 0,010; 0,015; 0,020… y pasan los tres primeros (0,001; 0,008; 0,012) pero no el cuarto (0,030 > 0,020): tres hallazgos. Sin corregir serían seis.

### Pregunta 7

¿Cuándo conviene controlar la tasa de falsos descubrimientos en lugar del error global?

**Respuesta**: cuando se hace una exploración amplia y los candidatos se van a verificar después, porque se acepta que una proporción esperada de los hallazgos sea falsa a cambio de más potencia. Cuando un solo error sería grave, o no habrá verificación posterior, conviene un control estricto del error global como Bonferroni o Holm.

### Pregunta 8

De 1.000 hipótesis, 100 son verdaderas, la potencia es 0,80 y alfa es 0,05. ¿Qué proporción de los hallazgos son reales?

**Respuesta**: se detectan 100·0,80 = 80 verdaderos y aparecen 900·0,05 = 45 falsos positivos. Hay 125 hallazgos y 80/125 = 0,64. Si solo 10 fueran verdaderas, serían 8 aciertos y 990·0,05 = 49,5 falsos: 8/57,5 ≈ 0,139. Cuanto más rara es la verdad entre las ideas probadas, más baja es la proporción de hallazgos reales.

### Pregunta 9

Explica la diferencia entre reproducir, replicar y generalizar con un ejemplo.

**Respuesta**: reproducir es rehacer el análisis con los mismos datos y código; replicar es repetir el estudio con datos nuevos; generalizar es comprobar si se mantiene en condiciones distintas. Ejemplo: una simulación con semilla 7 que se vuelve a ejecutar y da lo mismo es una reproducción; ejecutarla con otras semillas es una réplica; ejecutarla con otros tamaños de muestra y otros tipos de datos es probar generalización. Un análisis erróneo puede reproducirse perfectamente, por eso la reproducibilidad no basta.

### Pregunta 10

¿Por qué un agente crítico basado en el mismo modelo y con las mismas instrucciones aporta poca independencia?

**Respuesta**: porque comparte los mismos sesgos y puntos ciegos que el agente que revisa, así que tiende a coincidir también en los errores. La independencia se gana variando modelo, instrucciones e información disponible, exigiendo críticas verificables y, sobre todo, con una persona en la puerta de aprobación.

### Pregunta 11

Una huella SHA-256 de un archivo coincide con la registrada. ¿Qué se puede y qué no se puede concluir?

**Respuesta**: se puede concluir que el archivo es idéntico al que se registró, porque cualquier cambio de un carácter altera la huella por completo. No se puede concluir que su contenido sea correcto: un archivo erróneo con huella registrada sigue siendo erróneo. La huella garantiza identidad, no verdad. Ejemplo: cambiar la semilla de 42 a 43 en la configuración del ejemplo 6 cambia la huella de 6d8e6dbe2aa35cbc a 486417fe0bebda04.

### Pregunta 12

Un agente encuentra una regla que acierta el 14,1 % en 500 dígitos aleatorios de entrenamiento. ¿Por qué no debe considerarse una predicción?

**Respuesta**: porque la regla se eligió como la mejor de 200 candidatas sobre los mismos datos, y la mejor de muchas sobre azar siempre luce bien. En 500 datos nuevos la misma regla acierta el 10,4 %, lo esperado por azar, y una línea base trivial (predecir el dígito más frecuente, el 3) acierta el 11,6 %. Un sorteo genuinamente aleatorio no tiene estructura que una IA o un procesador cuántico puedan explotar.

### Pregunta 13

Un folleto afirma que un procesador cuántico «predice mejor que cualquier método clásico». ¿Qué cuatro preguntas haces?

**Respuesta**: primero, si es teoría, simulación, experimento medido o mensaje comercial; segundo, cuál fue la línea base clásica y si estaba bien ajustada; tercero, qué se predijo, porque en sorteos genuinamente aleatorios no hay nada que predecir mejor que el azar; cuarto, si hay prerregistro y réplica independiente. Sin respuestas, la afirmación queda como hipótesis sin evidencia suficiente.

### Pregunta 14

¿Cómo se audita una lista de citas generada por un modelo de lenguaje?

**Respuesta**: se localiza cada fuente en un catálogo o en la fuente primaria, se confirma que existe con esos autores y título, se lee el pasaje y se comprueba que respalda la frase que se le atribuye. Las que no se pueden encontrar o no dicen lo atribuido se marcan y se retiran. Se deja constancia de la fecha y del resultado de cada comprobación, y se recuerda que una cita que suena bien no es una cita verificada.

### Pregunta 15

Define dos criterios para graduar la autonomía de un agente y da un ejemplo de acción permitida y otra con puerta humana.

**Respuesta**: los criterios son el daño posible si sale mal y la reversibilidad de la acción. Ejecutar simulaciones con datos sintéticos en un entorno aislado es de bajo daño y reversible, así que puede ser automático. Enviar un manuscrito, gastar presupuesto o contactar con personas reales es difícil de revertir y exige aprobación de una persona con nombre, con información suficiente y capacidad real de decir que no.

### Pregunta 16

¿Por qué un resultado nulo con poca potencia es poco informativo, y cómo se informa bien un nulo?

**Respuesta**: porque con pocos datos incluso un efecto real pasa desapercibido, así que «no se detectó» no equivale a «no existe». Se informa con el tamaño de muestra, la potencia para el efecto mínimo de interés, el intervalo de confianza y el contexto: por ejemplo, «no se detectó diferencia mayor de 0,05 con 400 datos por grupo». Así el nulo acota los efectos posibles en lugar de quedar como un vacío.

<!-- pie:inicio -->
---

<div align="center">

**[← B84 IA adversarial y robustez](../B84/README.md) · [↩ Volver a la guía del bloque B85](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B86 Fundamentos cuánticos →](../B86/README.md)**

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
