<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B29

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1801 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1801-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B28 Caos y dinámica](../B28/README.md) · [↩ Volver a la guía del bloque B29](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B30 Riesgos extremos →](../B30/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B29](../../assets/diagramas/paginas/curriculum_b29_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Tienes el conjunto de resultados {1, 2, 3, 4}. ¿Es una sigma-álgebra la familia formada por el vacío, el total y el evento {1, 2}?

**Respuesta**: no. Falta el complemento de {1, 2}, que es {3, 4}. Una sigma-álgebra debe contener el complemento de cada uno de sus eventos. Añadiendo {3, 4} la familia {vacío, {1, 2}, {3, 4}, total} sí cumple las tres reglas: contiene el total, es cerrada por complemento y por uniones.

### Pregunta 2

¿Cuántos eventos tiene la sigma-álgebra generada por los conjuntos {1}, {2} y {3} en un espacio de cinco resultados {1, 2, 3, 4, 5}?

**Respuesta**: 16. Los conjuntos generadores dividen el espacio en cuatro bloques elementales: {1}, {2}, {3} y {4, 5}. Cada evento de la sigma-álgebra es una unión de bloques, y hay dos opciones por bloque (entra o no entra). Entonces hay 2 elevado a 4, es decir, 16. Verificación: un programa que cierra la familia por complementos y uniones devuelve 16 eventos.

### Pregunta 3

Para un dado equilibrado, el evento A es «sale par» y el evento B es «sale al menos cuatro». Calcula la probabilidad de A o B.

**Respuesta**: dos tercios. La probabilidad de A es 1/2, la de B es 1/2 y la de la intersección ({4, 6}) es 1/3. La unión vale 1/2 + 1/2 − 1/3 = 2/3. Verificación: la unión es {2, 4, 5, 6}, cuatro resultados de seis, y 4/6 = 2/3.

### Pregunta 4

Una medida de contar da a cada conjunto finito su número de elementos. ¿Es una medida de probabilidad sobre los números enteros? Justifica.

**Respuesta**: es una medida, pero no una de probabilidad. Cumple la aditividad y da cero al vacío, pero el total (todos los enteros) mide infinito y no uno. Una medida de probabilidad exige que el espacio completo mida exactamente uno. Si se restringe a un conjunto finito de n elementos y se divide cada tamaño entre n, se obtiene una probabilidad.

### Pregunta 5

Un dado equilibrado da el resultado X. Si solo sabes si salió par o impar, ¿cuánto vale la esperanza condicional de X en cada caso y cuál es el promedio de ese resultado?

**Respuesta**: vale 3 si salió impar (promedio de 1, 3 y 5) y 4 si salió par (promedio de 2, 4 y 6). Cada caso tiene probabilidad 1/2, de modo que el promedio es 3·(1/2) + 4·(1/2) = 7/2. Coincide con la esperanza del dado, 21/6 = 7/2, como exige la ley de la esperanza total. Verificación con fracciones exactas: ambos valores dan 7/2.

### Pregunta 6

Sea f_n la función que vale n sobre el intervalo (0, 1/n) y cero fuera. Calcula la integral de cada f_n, el límite puntual de las f_n y di si se puede intercambiar límite e integral.

**Respuesta**: la integral de cada f_n es n·(1/n) = 1 (comprobado con n = 1, 2, 5, 10 y 100). En cada punto x positivo, f_n(x) vale cero en cuanto 1/n es menor que x, así que el límite puntual es cero y su integral es cero. El límite de las integrales (1) no coincide con la integral del límite (0). No se puede intercambiar, porque no existe una función integrable que domine a todas las f_n. La desigualdad 0 ≤ 1 es la que predice el lema de Fatou.

### Pregunta 7

¿Qué hipótesis necesita el teorema de convergencia monótona y qué necesita el de convergencia dominada? ¿Cuál es más exigente con la forma de las funciones?

**Respuesta**: la convergencia monótona pide funciones no negativas y crecientes, y no exige ninguna cota; vale incluso si la integral es infinita. La convergencia dominada pide convergencia puntual y una función integrable que acote en valor absoluto a toda la sucesión; no exige monotonía. La monótona es más exigente con la forma (crecimiento y signo) y la dominada lo es con el tamaño (la cota integrable). Son complementarias y ninguna implica a la otra en sus hipótesis.

### Pregunta 8

Las medidas P = (1/2, 3/10, 1/5) y Q = (1/4, 1/4, 1/2) viven en tres resultados. Calcula la derivada de Radon-Nikodym de Q respecto a P y comprueba que su promedio bajo P es uno.

**Respuesta**: la derivada es el cociente punto a punto: (1/4)/(1/2) = 1/2, (1/4)/(3/10) = 5/6 y (1/2)/(1/5) = 5/2. Su promedio bajo P es (1/2)(1/2) + (5/6)(3/10) + (5/2)(1/5) = 1/4 + 1/4 + 1/2 = 1, que es la masa total de Q. Además, para cualquier función f, el promedio de f bajo Q es el promedio de f por la derivada bajo P. Con f = (1, 2, 3) ambos cálculos dan 9/4 (verificado con fracciones exactas).

### Pregunta 9

Una medida Q puede ser singular respecto a la medida de Lebesgue. Pon un ejemplo y explica por qué no tiene densidad.

**Respuesta**: la medida que da probabilidad uno al punto 3 y cero al resto (una distribución degenerada) es singular respecto a la medida de Lebesgue. Concentra toda su masa en {3}, que tiene longitud cero. No es absolutamente continua, porque asigna tamaño uno a un conjunto que Lebesgue considera nulo, y por eso el teorema de Radon-Nikodym no le asigna una densidad. Existen también medidas singulares sin puntos con masa, pero son más sutiles.

### Pregunta 10

Una medida es invariante bajo la transformación «sumar 1/2 y quedarse con la parte decimal» en el intervalo de cero a uno. ¿Lo es la longitud? ¿El sistema es ergódico?

**Respuesta**: la longitud es invariante, porque desplazar un intervalo no cambia su longitud. No es ergódico: la unión de los intervalos de 0 a 1/4 y de 1/2 a 3/4 queda en sí misma tras la transformación (el primero va al segundo y el segundo vuelve al primero) y su medida es 1/2, ni cero ni uno. Hay un conjunto invariante de medida intermedia. Verificación: con salida 0,1 la fracción de tiempo en [0; 0,25) es 0,5, y con salida 0,3 es 0.

### Pregunta 11

En el giro del círculo por el ángulo raíz de 2 menos 1, ¿qué predice el teorema de Birkhoff sobre la fracción de tiempo que la órbita pasa en [0; 0,25)? ¿Qué se observó en una simulación?

**Respuesta**: como el giro por un ángulo irracional es ergódico respecto a la longitud, el teorema predice que la fracción tiende a la medida del evento, 0,25, desde casi cualquier punto de salida. En la simulación, con salida 0,1, se obtuvo 0,25 con cien pasos, 0,2499 con diez mil y 0,250001 con un millón. Con salida 0,9 y un millón de pasos salió 0,249999.

### Pregunta 12

Una cadena de Markov tiene dos estados. Del primero pasa al segundo con probabilidad 0,1 y del segundo al primero con probabilidad 0,2. ¿Cuál es la distribución estacionaria?

**Respuesta**: se iguala el flujo de salida con el de entrada del primer estado: p·0,1 = q·0,2, con p + q = 1. De ahí q = p/2 y p = 2/3, q = 1/3. Comprobación: (2/3)(0,1) = 1/15 y (1/3)(0,2) = 1/15. Una simulación de un millón de pasos dio una fracción de tiempo en el primer estado de 0,6664, cercana a 2/3.

### Pregunta 13

Se elige con igual probabilidad una de dos monedas, una con probabilidad de cara 0,2 y otra con 0,8, y después se lanza la elegida muchas veces. ¿Es estacionario el proceso? ¿Es ergódico? ¿Qué pasa con la fracción de caras?

**Respuesta**: es estacionario, porque cada lanzamiento tiene la misma distribución en cualquier instante, pero no es ergódico. El promedio de conjunto de la fracción de caras es 0,5, mientras que cada trayectoria converge a 0,2 o a 0,8 según la moneda elegida. En seis simulaciones de cien mil lanzamientos se obtuvieron 0,7994, 0,7979, 0,2006, 0,8003, 0,1999 y 0,7990, ninguna cerca de 0,5. El caso ilustra que la estacionariedad no implica la ergodicidad.

### Pregunta 14

Una persona dice: «el promedio del grupo es positivo, así que a mí, con el tiempo, me irá bien». ¿Qué pregunta debes hacerle desde el punto de vista de este bloque?

**Respuesta**: hay que preguntar si el sistema es ergódico, es decir, si el promedio a lo largo de una trayectoria individual coincide con el promedio del grupo en un instante. Si no lo es, el promedio del grupo puede no describir lo que vive nadie. La pregunta no prueba que la persona se equivoque: pide la evidencia de la hipótesis ergódica. Este bloque es una herramienta de análisis y no sustituye el consejo de un profesional ni predice resultados individuales.

<!-- pie:inicio -->
---

<div align="center">

**[← B28 Caos y dinámica](../B28/README.md) · [↩ Volver a la guía del bloque B29](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B30 Riesgos extremos →](../B30/README.md)**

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
