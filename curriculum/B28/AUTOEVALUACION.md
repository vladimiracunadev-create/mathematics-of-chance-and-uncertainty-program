<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B28

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1151 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1151-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B27 Teoremas límite](../B27/README.md) · [↩ Volver a la guía del bloque B28](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B29 Medida y ergodicidad →](../B29/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B28](../../assets/diagramas/paginas/curriculum_b28_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, con lápiz y sin ordenador, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los ejemplos son ejercicios ficticios de modelado, no pronósticos.

### Pregunta 1

Explica con tus palabras la diferencia entre un sistema determinista y un sistema predecible. ¿Puede un sistema ser lo primero sin ser lo segundo?

**Respuesta**: determinista significa que el estado actual fija el futuro por completo; es una propiedad de la regla. Predecible significa que, además, podemos conocer el estado con precisión suficiente y que la dinámica no amplifica el error demasiado rápido; depende de la regla, de los instrumentos y del tiempo que se quiera mirar. Sí puede ser determinista y no predecible: en un sistema caótico la regla es exacta, pero cualquier error mínimo en el estado inicial crece de forma exponencial.

### Pregunta 2

En el mapa logístico con r = 2,5, encuentra los puntos fijos y decide cuál es estable.

**Respuesta**: se resuelve x = r·x·(1 − x). Una solución es x = 0. Si x ≠ 0, se divide entre x y queda 1 = r·(1 − x), es decir, x = 1 − 1/r = 0,6. La derivada del mapa es r·(1 − 2x). En 0 vale 2,5, mayor que uno en valor absoluto: inestable. En 0,6 vale 2,5·(1 − 1,2) = −0,5, de valor absoluto menor que uno: estable. Verificación: partiendo de 0,2 se obtiene 0,4 y luego 0,6.

### Pregunta 3

Con r = 3,2 el punto fijo positivo es 0,6875. ¿Es estable? ¿Qué hace entonces el sistema?

**Respuesta**: la derivada vale 3,2·(1 − 1,375) = −1,2, de valor absoluto mayor que uno, así que es inestable. El sistema se instala en un ciclo de dos valores, aproximadamente 0,5130 y 0,7995. Ese ciclo es estable porque el producto de las derivadas en sus dos puntos vale 0,16, menor que uno. Verificación: iterar desde 0,2 produce 0,512; 0,7995; 0,5129; 0,7995; 0,5130; 0,7995.

### Pregunta 4

¿En qué valor de r pierde estabilidad el punto fijo positivo del mapa logístico, y por qué ahí?

**Respuesta**: en r = 3. La derivada en ese punto fijo es 2 − r, y su valor absoluto supera uno cuando r pasa de 3, donde vale −1. Es la bifurcación de duplicación de periodo: nace un ciclo de dos valores.

### Pregunta 5

Con r = 4, dos órbitas empiezan en 0,2 y en 0,2000001. Describe cómo evoluciona la diferencia y cuándo deja de ser pequeña.

**Respuesta**: la diferencia inicial es de una diezmillonésima. Tras un paso es de unas 2,4 diezmillonésimas (la derivada en 0,2 vale 2,4); tras cinco, unas 3,9e-6; tras diez, unas 9,1e-5; tras quince, unas 5,3e-4; tras veinte, 0,11; y en el paso 22 supera 0,3. El crecimiento no es uniforme, pero en promedio equivale a multiplicar por unos 2 en cada paso. Verificación con el código del ejemplo 3 del bloque.

### Pregunta 6

¿Qué mide el exponente de Lyapunov y qué indica su signo?

**Respuesta**: mide la tasa media de crecimiento exponencial de la separación entre dos trayectorias muy próximas. Si es positivo, las trayectorias se separan: hay sensibilidad y, si el sistema es acotado y no periódico, caos. Si es negativo, se acercan y hay un equilibrio o ciclo estable. Si es cero, la situación es un borde. No es una propiedad de un punto, sino un promedio a lo largo de una órbita larga.

### Pregunta 7

Para el mapa logístico con r = 4 el exponente vale ln 2 ≈ 0,693. ¿Qué significa en términos de error por paso?

**Respuesta**: que el error se multiplica en promedio por e elevado a 0,693, es decir, por 2 en cada paso. Con r = 3,9 el exponente numérico es unos 0,495 y el factor es e^0,495 ≈ 1,64. Verificación: promediar ln|r·(1 − 2x)| sobre doscientas mil iteraciones tras mil de transitorio da 0,6931 para r = 4 y 0,4953 para r = 3,9.

### Pregunta 8

Estima el horizonte de predicción del mapa logístico con r = 4 si el error inicial es 1e-7 y se tolera un error de 1. ¿Y si el error inicial fuera 1e-16?

**Respuesta**: el horizonte es aproximadamente ln(D/δ₀)/λ, donde D es la tolerancia, δ₀ el error inicial y λ el exponente. Con D = 1 y δ₀ = 1e-7: ln(10⁷)/0,693 ≈ 16,12/0,693 ≈ 23,3 pasos, consistente con los 22 pasos observados en el ejemplo. Con 1e-16: ln(10¹⁶)/0,693 ≈ 53,2 pasos. Mejorar la precisión mil millones de veces solo añade unos 30 pasos; cada factor diez añade unos 3,3 pasos.

### Pregunta 9

¿Por qué mejorar mucho los instrumentos de medida no resuelve la predicción a largo plazo de un sistema caótico?

**Respuesta**: porque el horizonte crece con el logaritmo de la precisión, no proporcionalmente. Cada vez que la precisión se multiplica por diez, el horizonte gana apenas ln 10/λ pasos. Además, ningún instrumento da el estado con infinitas cifras, y un ordenador solo guarda un número finito de ellas. Es una limitación de principio, no de potencia de cálculo.

### Pregunta 10

Explica qué es un atractor y qué es su cuenca de atracción. Da un ejemplo con el mapa logístico.

**Respuesta**: un atractor es el conjunto hacia el que tienden las órbitas que empiezan en una región, y esa región es su cuenca de atracción. Con r = 2,5, el atractor es el punto 0,6; con r = 3,2, es el par de valores 0,5130 y 0,7995; con r = 3,9, es una región con estructura donde la órbita deambula sin repetirse. Un atractor se observa después de descartar el transitorio.

### Pregunta 11

¿Qué dos operaciones geométricas producen caos y por qué hacen falta ambas?

**Respuesta**: estirar y plegar. Estirar separa puntos cercanos y produce sensibilidad. Plegar mantiene el conjunto acotado, de modo que las trayectorias no escapan al infinito y se mezclan sin cesar. Solo con estirar, el sistema se iría lejos; solo con plegar, no habría sensibilidad.

### Pregunta 12

Calcula la dimensión del conjunto de Cantor y del triángulo de Sierpinski e interprétalas.

**Respuesta**: la dimensión de autosemejanza es ln N / ln(1/s), con N copias reducidas por el factor s. Cantor: N = 2, s = 1/3, así que ln 2/ln 3 ≈ 0,6309, menor que uno: más que puntos sueltos, menos que una línea. Sierpinski: N = 3, s = 1/2, así que ln 3/ln 2 ≈ 1,5850: más que una línea, menos que una superficie. Verificación con `math.log`.

### Pregunta 13

Un sistema continuo de una sola variable, ¿puede ser caótico? ¿Y un mapa de una sola variable? ¿Qué se necesita en el caso continuo?

**Respuesta**: un mapa de una variable sí, como el logístico con r = 4. Un sistema continuo autónomo de una variable no, porque la trayectoria solo puede ir en una dirección y no hay espacio para estirarse y plegarse sin cortarse. En tiempo continuo hacen falta al menos tres variables, como en el sistema de Lorenz.

### Pregunta 14

Con los parámetros clásicos de Lorenz, dos trayectorias empiezan con una diferencia de 1e-8 en x. ¿Qué se observa y cómo se estima la velocidad de separación?

**Respuesta**: la distancia se mantiene muy pequeña durante bastante tiempo y luego crece rápido: unas 1,6e-7 en t = 15,25, 8,7e-6 en t = 20,25, 0,015 en t = 25,25 y 0,15 en t = 30,25. Entre t = 20,25 y 30,25 el crecimiento medio es ln(0,15/8,7e-6)/10 ≈ 0,98 por unidad de tiempo, del orden del exponente principal de este sistema, cercano a 0,9 según la literatura (consulta en línea no verificada). Cuando la distancia alcanza el tamaño del atractor deja de crecer.

### Pregunta 15

¿Por qué es engañoso decir que dos simulaciones de un sistema caótico con pasos de tiempo distintos «no coinciden, así que una está mal»?

**Respuesta**: porque ambas pueden ser correctas. Cualquier diferencia mínima, incluida la del error de truncamiento del método, se amplifica exponencialmente. Lo que se espera es que ambas se mantengan en el mismo atractor y den estadísticas y exponentes parecidos, no que coincidan punto a punto a largo plazo.

### Pregunta 16

¿Qué hace una sección de Poincaré y para qué sirve?

**Respuesta**: registra el estado cada vez que la trayectoria cruza una superficie elegida. Convierte un flujo continuo en un mapa discreto de menor dimensión. Un ciclo que cruza una vez por vuelta aparece como un punto fijo; uno que cruza dos veces, como dos puntos; una trayectoria caótica, como una nube estructurada.

### Pregunta 17

Se tiene una sola serie medida de un sistema. ¿Cómo se reconstruye el espacio de fases y qué precauciones hay que tomar?

**Respuesta**: se construyen vectores con valores retrasados de la serie: el valor en el instante n, en n − τ, en n − 2τ, etcétera. Bajo ciertas condiciones, asociadas a un resultado de Takens, esa nube conserva la forma del atractor. Hay que elegir con cuidado el retardo τ y la dimensión del vector, y las condiciones teóricas rara vez se cumplen limpias con datos reales: pocos datos y ruido degradan la reconstrucción.

### Pregunta 18

¿Por qué una estimación de dimensión fractal baja, obtenida de una serie corta, no prueba que haya determinismo?

**Respuesta**: porque ciertos ruidos con memoria y series cortas pueden dar dimensiones estimadas bajas, y porque la estimación depende del rango de escalas y del ruido. Para protegerse se compara con series de control (sustitutos) que carecen de determinismo pero conservan propiedades como el espectro. La conclusión debe ser proporcional a la evidencia.

### Pregunta 19

La regla x → 2x módulo 1 es caótica sobre el papel. ¿Qué pasa si se itera en Python con 0,1 y por qué?

**Respuesta**: tras 55 pasos el valor cae a 0 y se queda ahí. Un número de doble precisión tiene 52 bits de mantisa; cada duplicación desplaza los bits a la izquierda y descarta el primero, y por la derecha entran ceros. Tras unos 55 pasos no queda ningún bit distinto de cero. Verificación: el bucle del ejemplo 7 devuelve `55 0.0`. Es un ejemplo de cómo la precisión finita rompe un caos teórico.

### Pregunta 20

¿Sirve una regla caótica como generador de números aleatorios? ¿Podría el caos, la inteligencia artificial o la computación cuántica predecir un sorteo genuinamente aleatorio?

**Respuesta**: no necesariamente. Un buen generador pseudoaleatorio exige buenas propiedades estadísticas, un periodo largo y, en seguridad, impredecibilidad práctica; el caos aporta sensibilidad, pero la precisión finita puede degenerar la regla y la serie puede tener correlaciones fuertes. Y un sorteo genuinamente aleatorio no es un sistema determinista con estado oculto que se pueda aprender: no hay estructura que explotar, ni con caos, ni con inteligencia artificial, ni con computación cuántica.

<!-- pie:inicio -->
---

<div align="center">

**[← B27 Teoremas límite](../B27/README.md) · [↩ Volver a la guía del bloque B28](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B29 Medida y ergodicidad →](../B29/README.md)**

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
