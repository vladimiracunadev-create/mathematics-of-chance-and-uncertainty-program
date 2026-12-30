<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B90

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

**[← B89 IA cuántica](../B89/README.md) · [↩ Volver a la guía del bloque B90](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B91 Seguridad informática →](../B91/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B90](../../assets/diagramas/paginas/curriculum_b90_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Recuerda que las clases del bloque son fichas por desarrollar.

### Pregunta 1

Una fuente entrega bits que valen uno con probabilidad 0,8. Calcula su entropía de Shannon y su entropía mínima por bit. ¿Cuál usarías para dimensionar un extractor y por qué?

**Respuesta**: la entropía de Shannon es menos 0,8 por log2(0,8) menos 0,2 por log2(0,2), unos 0,722 bits. La entropía mínima es menos log2(0,8), unos 0,322 bits. Para dimensionar un extractor se usa la mínima, porque es la medida prudente: mide lo fácil que es adivinar al primer intento apostando por el resultado más probable. Usar la de Shannon sobrestimaría la entropía más del doble. Verificación: `-(0.8*log2(0.8)+0.2*log2(0.2))` da 0.7219 y `-log2(0.8)` da 0.3219.

### Pregunta 2

Explica por qué un generador determinista puede pasar todas las pruebas estadísticas y aun así ser inseguro.

**Respuesta**: las pruebas estadísticas miran si los bits se parecen a los de una fuente perfecta, pero no miran de dónde salen. Un generador determinista con una semilla conocida produce una secuencia perfectamente predecible para quien la conozca, aunque su aspecto sea impecable. Pasar pruebas es una condición necesaria, no suficiente: detecta defectos, no certifica imprevisibilidad.

### Pregunta 3

Aplica el extractor de von Neumann a la fuente de la pregunta 1. ¿Qué fracción de las parejas se conserva y cuántos bits se esperan de 1.000 bits de entrada? ¿Cómo queda la proporción de unos en la salida?

**Respuesta**: una pareja se conserva si es 01 o 10. Su probabilidad es 2 por 0,8 por 0,2, es decir, 0,32. De 1.000 bits hay 500 parejas, así que se esperan 500 por 0,32, o sea 160 bits. Como 01 y 10 son igual de probables, la salida tiene la mitad de unos y la mitad de ceros, siempre que los bits de entrada sean independientes. Verificación: `2*0.8*0.2` da 0.32 y `500*0.32` da 160.

### Pregunta 4

Con 1.000 bits de la fuente de la pregunta 1 y un error objetivo de dos a la menos 32, ¿cuántos bits casi perfectos se pueden extraer como máximo?

**Respuesta**: la entropía mínima total es 1.000 por 0,322, unos 321,9 bits. El margen por el error es dos veces 32, es decir, 64 bits. Se pueden extraer unos 321,9 menos 64, es decir, 257 bits (se redondea hacia abajo). Pedir más daría bits que parecen buenos pero no lo son. Verificación: `int(1000*-log2(0.8) - 64)` da 257.

### Pregunta 5

En una prueba de frecuencia sobre 1.000 bits aparecen 480 unos. ¿Es sospechoso? Calcula el estadístico.

**Respuesta**: la diferencia entre unos y ceros es 480 menos 520, en valor absoluto 40. El estadístico es 40 dividido entre la raíz de 1.000, que da 1,265. Es el mismo valor que con 520 unos, y el valor p es unos 0,206: una desviación así aparece más de una de cada cinco veces con bits perfectos. No es sospechoso. Y aunque lo fuera, la prueba no diría qué falla. Verificación: `abs(480-520)/sqrt(1000)` da 1.265.

### Pregunta 6

Una prueba de salud de repeticiones usa una tasa de falsas alarmas de dos a la menos veinte. ¿Qué umbral resulta si la fuente declara 0,25 bits de entropía por muestra?

**Respuesta**: con la fórmula de la norma consultada, umbral igual a 1 más el techo de 20 dividido entre H. Aquí 20 entre 0,25 es 80 y el umbral es 81. Cuanto menos entropía declara la fuente, más repeticiones seguidas tolera la prueba. Verificación: `1 + ceil(20/0.25)` da 81. La fórmula debe confirmarse en el texto vigente de la norma.

### Pregunta 7

Dos fuentes independientes dan un uno con probabilidades 0,7 y 0,8. Se combinan con suma módulo dos. ¿Qué probabilidad de uno tiene el bit combinado? ¿Mejora el sesgo?

**Respuesta**: el bit combinado es uno cuando los bits difieren. Probabilidad: 0,7 por 0,2 más 0,8 por 0,3, es decir, 0,14 más 0,24, o sea 0,38. El sesgo respecto de 0,5 era de 0,2 y de 0,3, y ahora es de 0,12, que coincide con 2 por 0,2 por 0,3. Mejora. Pero solo si las fuentes son independientes; si comparten una causa, la mejora no está garantizada. Verificación: `0.7*0.2 + 0.8*0.3` da 0.38.

### Pregunta 8

Describe tres defectos reales que pueden estropear un QRNG aunque la física del proceso sea genuinamente cuántica.

**Respuesta**: primero, un estado mal preparado, que hace que un resultado salga más a menudo que otro. Segundo, detectores con eficiencia distinta o con disparos espurios, que mezclan bits no cuánticos con los cuánticos. Tercero, deriva con la temperatura o la alimentación, que cambia el sesgo con el tiempo. También valen ruido ambiental, umbrales mal calibrados y correlaciones entre lecturas. La idea es que «cuántico» describe el origen del azar, no la calidad del producto final.

### Pregunta 9

Distingue la amenaza del algoritmo de Shor de la del algoritmo de Grover y di qué respuesta requiere cada una.

**Respuesta**: Shor, en una máquina grande y con corrección de errores, factoriza enteros y calcula logaritmos discretos, lo que rompe sistemas como RSA y de curva elíptica. Alargar las claves no basta: hay que cambiar de algoritmo, y ahí entra la criptografía poscuántica. Grover acelera la búsqueda exhaustiva de forma cuadrática, de modo que una clave simétrica de 128 bits pasaría a tener un margen cercano a 64 bits en un análisis simplificado. Contra Grover basta con duplicar el tamaño de la clave. Verificación: `2**64` da 18446744073709551616. El coste real de estos ataques debe consultarse en la literatura.

### Pregunta 10

¿En qué se diferencian criptografía cuántica y criptografía poscuántica?

**Respuesta**: la criptografía cuántica usa fenómenos cuánticos para proteger información y requiere equipos especiales. La criptografía poscuántica son algoritmos clásicos, que corren en ordenadores corrientes, diseñados para resistir ataques de ordenadores cuánticos. Confundirlas es un error muy común, y casi siempre aparece al leer publicidad.

### Pregunta 11

Un fabricante anuncia «aleatoriedad perfecta garantizada por la física cuántica». Escribe cuatro preguntas que le harías.

**Respuesta**: una buena lista incluye: qué modelo de adversario se supone y qué se asume del aparato; qué evaluaciones independientes existen, de qué versión y de qué fecha; qué entropía mínima por bit se declara y cómo se mide; qué línea base clásica se ha comparado y cuál es el coste total. También cabe preguntar por las pruebas de salud en funcionamiento y por la cadena de suministro. La frase mezcla un resultado teórico con una garantía de producto, y la segunda exige evidencia.

### Pregunta 12

Un sorteo justo elige seis números entre cuarenta y nueve. ¿Cuál es la probabilidad de acertar la combinación y puede un modelo de aprendizaje automático mejorarla?

**Respuesta**: hay 13.983.816 combinaciones, así que la probabilidad es 1 entre 13.983.816, unos 7,15 por cada cien millones. Si las bolas son justas y los sorteos independientes, ningún modelo la mejora: el pasado no cambia la probabilidad del futuro y un modelo ajustado a un historial solo memoriza ruido. La evaluación honesta compara contra la línea base, que es acertar al azar, con datos que el modelo no ha visto. Verificación: `comb(49, 6)` da 13983816.

### Pregunta 13

¿Por qué una migración poscuántica empieza por un inventario y no por elegir un algoritmo?

**Respuesta**: porque lo difícil no es el algoritmo, sino saber dónde se usa cifrado, con qué algoritmos y cuánto tiempo deben permanecer secretos los datos. Con ese inventario se priorizan los datos de vida larga, que son los más expuestos a «recolectar ahora, descifrar después». La criptoagilidad, es decir, poder cambiar de algoritmo sin rehacer el sistema, hace después mucho más barato el cambio.

<!-- pie:inicio -->
---

<div align="center">

**[← B89 IA cuántica](../B89/README.md) · [↩ Volver a la guía del bloque B90](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B91 Seguridad informática →](../B91/README.md)**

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
