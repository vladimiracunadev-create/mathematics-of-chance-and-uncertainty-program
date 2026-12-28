<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B89

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1247 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1247-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B88 Optimización cuántica](../B88/README.md) · [↩ Volver a la guía del bloque B89](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B90 Aleatoriedad y futuro cuántico →](../B90/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B89](../../assets/diagramas/paginas/curriculum_b89_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, con lápiz y sin ejecutar nada, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python estándar. Los modelos son de juguete y los datos, sintéticos.

### Pregunta 1

Un feature map aplica una rotación de ángulo x a un qubit en estado cero, y la probabilidad de medir uno es el seno al cuadrado de x medios. ¿Cuánto vale con x igual a 0,5?

**Respuesta**: la mitad de 0,5 es 0,25, y el seno de 0,25 es 0,2474, cuyo cuadrado es 0,0612. Es decir, un 6,1 % de las mediciones darán uno. Verificación: `math.sin(0.5/2)**2` devuelve 0,06120872.

### Pregunta 2

Con el mismo mapa, el kernel entre dos datos es el coseno al cuadrado de la mitad de su diferencia. Calcula el kernel entre 0,5 y 1,7 e interpreta qué valor tendría entre un dato y él mismo.

**Respuesta**: la diferencia es 1,2, su mitad es 0,6, el coseno de 0,6 es 0,8253 y su cuadrado es 0,6812. Entre un dato y él mismo, la diferencia es cero, el coseno es uno y el kernel vale uno: parecido máximo. Verificación: `math.cos(0.6)**2` da 0,68117888.

### Pregunta 3

Un circuito tiene salida exacta f(theta) igual al coseno de theta. Aplica la regla del desplazamiento de parámetro en theta igual a 0,8 y compara con la derivada exacta.

**Respuesta**: la regla da la mitad de f(theta + pi/2) menos f(theta − pi/2). Esos valores son −0,7174 y 0,7174, así que el resultado es −0,7174. La derivada exacta es menos el seno de 0,8, también −0,7174. Coinciden porque, para puertas de rotación, la regla es exacta y no una aproximación. Verificación en código: ambos valores dan −0,71735609.

### Pregunta 4

Una salida Z de valor exacto 0,6967 se estima con 1.000 disparos. ¿Qué desviación típica tiene la estimación? ¿Y con 10.000?

**Respuesta**: la desviación es la raíz de (1 − 0,6967²)/N. Con N igual a 1.000 es la raíz de 0,5146/1.000, que da 0,0227. Con 10.000 es 0,0072. Multiplicar los disparos por diez divide el error por la raíz de diez, algo más de tres. Verificación: una simulación de 200 repeticiones dio 0,0234 y 0,0072.

### Pregunta 5

En el modelo de juguete con n rotaciones independientes y pérdida global, la varianza del gradiente es 1/8 por (3/8) elevado a n menos uno. Calcula su valor con 4 y con 8 qubits, y cuántas veces es menor la segunda.

**Respuesta**: con 4 qubits es 0,125 por 0,375 al cubo, es decir 0,00659. Con 8 es 0,125 por 0,375 a la séptima, es decir 0,00013. El cociente es 0,375 a la cuarta potencia inversa, unas 50,6 veces menor. Verificación: `0.125*(3/8)**3` y `0.125*(3/8)**7`. Limitación: es un modelo de juguete sin entrelazamiento.

### Pregunta 6

¿Por qué una varianza del gradiente tan pequeña es un problema para el entrenamiento híbrido, aun cuando el modelo esté bien planteado?

**Respuesta**: cada gradiente se estima con disparos y por tanto con error. Si el gradiente verdadero es más pequeño que ese error, la dirección elegida por el optimizador es casi aleatoria. Para distinguirlo del ruido habría que aumentar los disparos, y su número necesario crece como el inverso del cuadrado del gradiente. Por eso una varianza que cae de forma exponencial vuelve el entrenamiento muy costoso.

### Pregunta 7

Un modelo acierta 32 de 40 casos de prueba y otro acierta 31. ¿Se puede decir que el primero es mejor? Calcula el error estándar del primero.

**Respuesta**: no. La exactitud del primero es 0,80 y su error estándar es la raíz de 0,8 por 0,2 entre 40, es decir 0,0632. Un acierto de diferencia es 0,025, menos de la mitad de ese error. Un intervalo de Wilson del 95 % para el primero va de 0,652 a 0,895. Con tan pocos casos solo se detectan diferencias grandes.

### Pregunta 8

Con las mismas exactitudes, ¿cuál sería el error estándar con 400 casos de prueba? ¿Qué cambia en la conclusión?

**Respuesta**: la raíz de 0,16 entre 400 es 0,02. El error baja a la tercera parte, porque se multiplicó la muestra por diez y el error cae como la raíz de diez. Una diferencia de 0,025 ya es del orden de un error estándar, así que sigue sin ser concluyente, pero ya merece un análisis con varias particiones.

### Pregunta 9

Explica con tus palabras la diferencia entre ruido de disparos y ruido del dispositivo, y di cuál de los dos se reduce repitiendo más veces el experimento.

**Respuesta**: el ruido de disparos es estadístico: aparece porque medimos un número finito de veces y se reduce con más repeticiones. El ruido del dispositivo es un sesgo causado por imperfecciones en puertas y lecturas, y cambia el valor esperado verdadero. Repetir más no lo corrige: solo estima con más precisión un valor ya desplazado. Una barra de error que incluya solo el primero resulta demasiado optimista.

### Pregunta 10

Si cada una de 50 puertas conserva el 99 % de la señal, ¿cuánta señal queda? ¿Y si conserva el 98 %? Úsalo para explicar por qué se prefieren circuitos poco profundos. ¿Qué limitación tiene el modelo?

**Respuesta**: 0,99 elevado a 50 es 0,605 y 0,98 elevado a 50 es 0,364. Con una salida ideal de 0,6967 quedarían 0,4215 y 0,2537. Cada capa extra multiplica por un factor menor que uno, así que la señal cae de forma exponencial con la profundidad. Limitación: es una simplificación, no una medida de un dispositivo real, que tiene errores de distintos tipos.

### Pregunta 11

La codificación por amplitud guarda 2 elevado a n números en n qubits. ¿Cuántos números caben en 10 qubits? ¿Por qué eso no garantiza una ventaja?

**Respuesta**: caben 1.024. Pero en general preparar un estado arbitrario con esas amplitudes exige un número de operaciones que también crece como 2 elevado a n, salvo estructuras especiales, y la normalización pierde la escala original. Si el costo de cargar el dato se omite en la cuenta, una aceleración aparente puede desaparecer. Verificación: `2**10` da 1024.

### Pregunta 12

Un kernel de rotaciones independientes tiene un valor medio de 0,7026 elevado a n entre dos datos al azar. Calcula el valor con 16 variables y explica qué significa para un clasificador.

**Respuesta**: 0,7026 elevado a 16 es 0,0035. Todos los pares de datos distintos tienen un parecido casi nulo, así que la matriz del kernel se acerca a la identidad. Un clasificador con esa matriz solo puede memorizar los puntos de entrenamiento y generaliza mal. Verificación: `((1+(2/math.pi)**2)/2)**16` da 0,00353.

### Pregunta 13

Un circuito de 20 parámetros se entrena con parameter shift, 1.000 disparos por ejecución y 100 iteraciones. ¿Cuántos disparos se usan por dato? ¿Qué falta en esta cuenta?

**Respuesta**: son 20 parámetros por 2 ejecuciones por 1.000 disparos por 100 iteraciones, es decir 4.000.000. Faltan el costo de cargar el dato, las repeticiones con distintas semillas, la mitigación de errores, el tiempo de cola y el costo del cómputo clásico. El costo real debe sumarse completo y compararse con el de la línea base.

### Pregunta 14

Escribe una hipótesis falsable sobre un kernel cuántico y uno clásico, e indica qué resultado la refutaría.

**Respuesta**: un ejemplo es «con 200 datos sintéticos y diez particiones, el kernel cuántico supera a un kernel gaussiano bien ajustado en más de dos puntos de exactitud media». Se refuta si la diferencia media es menor que dos puntos o si el intervalo de la diferencia incluye el cero. Lo esencial es fijar de antemano métrica, umbral, comparación y número de repeticiones.

### Pregunta 15

Un titular dice que un algoritmo cuántico acierta el 92 % de las veces. Escribe cuatro preguntas que harías antes de creerlo y clasifica la afirmación por nivel.

**Respuesta**: preguntas posibles: cuántos casos de prueba (con 25, el error estándar rondaría 0,054), contra qué línea base, si fue en hardware o en simulación y con qué datos. Mientras no se sepa, no se puede ubicar en ningún nivel de evidencia: puede ser simulada o experimental, pero la frase del titular es, por sí sola, una afirmación comercial.

### Pregunta 16

¿Puede un modelo cuántico o de IA predecir el resultado de un sorteo genuinamente aleatorio si se le dan suficientes datos pasados? Justifica.

**Respuesta**: no. En un sorteo bien hecho cada resultado es independiente de los anteriores y no hay patrón que aprender. Cualquier acierto sobre datos pasados es sobreajuste o coincidencia y desaparece con datos nuevos. Ni más datos ni un modelo más sofisticado, ni siquiera uno cuántico, cambian eso.

<!-- pie:inicio -->
---

<div align="center">

**[← B88 Optimización cuántica](../B88/README.md) · [↩ Volver a la guía del bloque B89](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B90 Aleatoriedad y futuro cuántico →](../B90/README.md)**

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
