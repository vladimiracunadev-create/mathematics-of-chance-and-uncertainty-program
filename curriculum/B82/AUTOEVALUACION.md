<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B82

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2458 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2458-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B81 Descubrimiento algorítmico](../B81/README.md) · [↩ Volver a la guía del bloque B82](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B83 Regresión simbólica →](../B83/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B82](../../assets/diagramas/paginas/curriculum_b82_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Una prueba en Lean compila sin errores. ¿Qué garantiza eso y qué no?

**Respuesta**: garantiza que cada paso es válido según las reglas del núcleo respecto al enunciado formal escrito. No garantiza que ese enunciado diga lo que se quería decir, ni que las definiciones sean las correctas, ni que no se hayan añadido axiomas problemáticos. Por eso hay que revisar el enunciado, las definiciones y los axiomas.

### Pregunta 2

¿Por qué una táctica defectuosa no pone en peligro la corrección de una prueba?

**Respuesta**: porque lo que se acepta no es la táctica sino el término que produce, y el núcleo lo comprueba. Si la táctica genera un término incorrecto, el núcleo lo rechaza. Separar lo que construye de lo que comprueba es la idea de fondo de los asistentes de pruebas.

### Pregunta 3

Según la correspondencia de Curry y Howard, ¿a qué corresponden una implicación, una conjunción y una disyunción?

**Respuesta**: la implicación corresponde a una función que transforma pruebas de A en pruebas de B. La conjunción corresponde a un par con una prueba de cada parte. La disyunción corresponde a una suma, donde se entrega una de las dos pruebas indicando de cuál se trata.

### Pregunta 4

Demuestra por inducción que la suma de los números de 1 a n vale n(n+1)/2 y comprueba la fórmula para n entre 0 y 1000.

**Respuesta**: caso base, n igual a 1: la suma es 1 y la fórmula da 1·2/2 = 1. Paso inductivo: si vale para n, la suma hasta n+1 es n(n+1)/2 + (n+1) = (n+1)(n+2)/2, que es la fórmula con n+1. Verificación: `all(sum(range(1,n+1))==n*(n+1)//2 for n in range(0,1001))` devuelve `True`. Esa comprobación cubre 1001 casos; la inducción cubre todos.

### Pregunta 5

La expresión n² + n + 41 da un primo para n de 0 a 39. ¿Es primo para todo n? Justifica.

**Respuesta**: no. Para n = 40 vale 1600 + 40 + 41 = 1681, que es 41 · 41. Un solo caso basta como contraejemplo. Verificación con Python: la lista de n para los que no es primo empieza por `[40, 41, 44]`, y `40*40+40+41` y `41*41` dan ambos 1681.

### Pregunta 6

Alguien afirma que 4294967297 (2³² + 1) es compuesto y entrega el número 641. ¿Cómo lo compruebas y qué has verificado exactamente?

**Respuesta**: se divide: 4294967297 entre 641 da 6700417 con resto cero, y 641 · 6700417 = 4294967297. Has verificado que el número es compuesto, sin necesidad de saber cómo se encontró el divisor. Verificación: `(2**32+1) % 641` devuelve `0` y `(2**32+1)//641` devuelve `6700417`.

### Pregunta 7

¿Por qué «no encontré un contraejemplo» no equivale a «la afirmación es cierta»?

**Respuesta**: porque el contraejemplo puede estar fuera del rango explorado. El caso de n² + n + 41 muestra que cuarenta aciertos seguidos no bastan. Solo una prueba, que cubre todos los casos, establece la verdad de una afirmación universal; un contraejemplo establece su falsedad.

### Pregunta 8

¿La fórmula «si p entonces q» implica «si q entonces p»? Busca un contraejemplo con una tabla de verdad.

**Respuesta**: no. Con p falso y q verdadero, «si p entonces q» es verdadera (la premisa es falsa) y «si q entonces p» es falsa. Verificación: recorriendo las cuatro combinaciones, el único par donde falla es `(0, 1)`. Es la confusión entre una implicación y su recíproca.

### Pregunta 9

En los naturales con división entera, ¿es cierto que n/2·2 = n? ¿Qué enseña este caso sobre la formalización?

**Respuesta**: es falso para los impares. Para n = 3, la división entera da 1 y al multiplicar por dos queda 2. Verificación: `[(n, n//2*2) for n in range(5)]` da `[(0,0),(1,0),(2,2),(3,2),(4,4)]`. La enseñanza es que una prueba válida de un enunciado mal formalizado no prueba lo que se quería; hay que añadir la hipótesis de paridad o cambiar de dominio y declararlo.

### Pregunta 10

La fórmula con cláusulas «x o y», «no x o z» y «no y o no z» ¿es satisfacible? Entrega un certificado y valídalo.

**Respuesta**: sí. Una asignación válida es x falso, y verdadero, z falso. «x o y» se cumple por y; «no x o z» se cumple porque x es falso; «no y o no z» se cumple porque z es falso. Verificación: la búsqueda exhaustiva encuentra exactamente 2 asignaciones, `(False, True, False)` y `(True, False, True)`.

### Pregunta 11

¿Por qué conviene pedir un certificado a un solver y no fiarse de su respuesta?

**Respuesta**: porque los solvers son programas grandes y pueden contener errores. Si entregan un testigo, como una asignación o una refutación, otro programa mucho más sencillo puede validarlo. Así la confianza recae en un verificador pequeño y no en el solver completo.

### Pregunta 12

Un anuncio dice que un sistema de IA «resolvió problemas de olimpiada». ¿Qué preguntas harías antes de aceptar la afirmación?

**Respuesta**: cuántos problemas, con qué recursos y tiempo, cuántos intentos, quién formalizó los enunciados, qué se hizo a mano y cuál es la línea base clásica. Además, hay que separar teoría, simulación, resultado experimental y afirmación comercial, y tomar cualquier cifra de la fuente primaria.

### Pregunta 13

¿Puede un asistente de pruebas, o una IA, predecir el resultado de un sorteo genuinamente aleatorio? Explica.

**Respuesta**: no. Un asistente de pruebas puede demostrar propiedades de un modelo o de un algoritmo, pero no el resultado de una tirada. Ni la inteligencia artificial ni la computación cuántica predicen sorteos genuinamente aleatorios; la línea base honesta es el azar mismo.

### Pregunta 14

¿Qué dicen, aproximadamente, los teoremas de incompletitud y qué no dicen?

**Respuesta**: dicen que un sistema consistente y suficientemente potente para hablar de aritmética no puede demostrar todos los enunciados verdaderos de su lenguaje. No dicen que las matemáticas sean inconsistentes ni invalidan las pruebas verificadas. Las hipótesis exactas deben consultarse en una fuente primaria.

<!-- pie:inicio -->
---

<div align="center">

**[← B81 Descubrimiento algorítmico](../B81/README.md) · [↩ Volver a la guía del bloque B82](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B83 Regresión simbólica →](../B83/README.md)**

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
