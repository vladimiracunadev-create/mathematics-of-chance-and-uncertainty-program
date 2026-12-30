<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B08

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1963 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1963-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B07 Teoría de números](../B07/README.md) · [↩ Volver a la guía del bloque B08](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B09 Recurrencias →](../B09/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B08](../../assets/diagramas/paginas/curriculum_b08_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Un grafo tiene 8 vértices y sus grados son 3, 3, 2, 2, 2, 2, 1 y 1. ¿Cuántas aristas tiene? ¿Podría existir un grafo con grados 3, 3, 3, 2, 2 y 1?

**Respuesta**: La suma de grados es 3+3+2+2+2+2+1+1 = 16, y por el lema del apretón de manos es el doble del número de aristas, así que hay 8 aristas. Para el segundo caso, 3+3+3+2+2+1 = 14 es par y hay cuatro vértices de grado impar, un número par, así que el lema no lo descarta. Y sí existe: la eliminación de Havel-Hakimi lo reduce paso a paso hasta ceros. Verificación: `sum([3,3,2,2,2,2,1,1])` da 16 y `sum([3,3,3,2,2,1])` da 14.

### Pregunta 2

Un árbol tiene 12 vértices. ¿Cuántas aristas tiene? Si se le añade una arista nueva entre dos vértices que ya existen, ¿qué ocurre?

**Respuesta**: Tiene 11 aristas, porque un árbol con n vértices tiene n−1. Al añadir una arista entre dos vértices que ya estaban unidos por un único camino, se crea exactamente un ciclo, formado por la arista nueva y ese camino. El grafo sigue conexo, pero ya no es un árbol. Razón: empezando con 12 componentes sueltas, cada arista útil reduce en uno el número de componentes, y hacen falta 11 para llegar a una.

### Pregunta 3

En el grafo con aristas A-B, A-C, B-D, C-D, D-E, E-F y C-F, calcula las distancias en número de aristas desde A con un BFS.

**Respuesta**: Capa 0: A. Capa 1: B y C. Capa 2: D (desde B o C) y F (desde C). Capa 3: E. Distancias: B 1, C 1, D 2, F 2, E 3. Verificación con un BFS en Python con deque: devuelve {'A': 0, 'B': 1, 'C': 1, 'D': 2, 'F': 2, 'E': 3}.

### Pregunta 4

¿Es bipartito el grafo de la pregunta anterior? ¿Y un ciclo de cinco vértices? Justifica con ciclos impares.

**Respuesta**: El grafo de la pregunta anterior es bipartito: los grupos {A, D, F} y {B, C, E} no tienen aristas internas, y sus ciclos (A-B-D-C-A y D-E-F-C-D) tienen longitud 4, par. Un ciclo de cinco vértices no es bipartito porque su único ciclo tiene longitud 5, impar. Un grafo es bipartito exactamente cuando no tiene ciclos de longitud impar.

### Pregunta 5

¿Cuántos colores necesita el método voraz para un ciclo de cinco vértices numerados de 0 a 4 y visitados en ese orden? ¿Se puede hacer con dos?

**Respuesta**: Colores obtenidos: 0→0, 1→1, 2→0, 3→1, 4→2, es decir, tres colores. Con dos no se puede, porque con dos colores los vértices deberían alternar, y un ciclo de longitud impar obliga a que dos vecinos coincidan. El número cromático del ciclo de cinco vértices es 3.

### Pregunta 6

Aplica Dijkstra desde A al grafo ponderado con pesos A-B 7, A-C 2, B-D 1, C-D 5, D-E 3, E-F 1, C-F 10. ¿Cuál es la distancia a F y por qué camino?

**Respuesta**: Distancias finales: C 2, B 7, D 7, E 10, F 11. El camino a F es A-C-D-E-F, con coste 2+5+3+1 = 11, mejor que A-C-F, que cuesta 12. Verificación con una cola de prioridad en Python: el diccionario de distancias coincide.

### Pregunta 7

Con los mismos pesos, calcula el peso del árbol generador mínimo y di cuántas aristas tiene.

**Respuesta**: Kruskal acepta B-D (1), E-F (1), A-C (2), D-E (3) y C-D (5), y rechaza A-B y C-F porque cerrarían ciclos. Son 5 aristas, las necesarias para 6 vértices, con peso total 12. El total de todos los pesos es 29, así que el árbol usa menos de la mitad.

### Pregunta 8

En una red con capacidades s→a 10, s→b 5, a→b 15, a→t 5 y b→t 10, ¿cuál es el flujo máximo? Demuéstralo con un corte.

**Respuesta**: El flujo máximo es 15: se envían 5 por s-a-t, 5 por s-b-t y 5 por s-a-b-t. El corte que deja solo s de un lado cruza s→a y s→b, con capacidad 10+5 = 15. Como ningún flujo supera a ningún corte, 15 es óptimo. Los otros cortes valen 25 (con s y a), 20 (con s y b) y 15 (con s, a y b).

### Pregunta 9

Tres personas aceptan estas tareas: Ana {T1, T2}, Beto {T1}, Cris {T1, T2}. ¿Hay un reparto en que cada persona tenga una tarea distinta?

**Respuesta**: No. El conjunto de las tres personas solo tiene dos tareas aceptables, y la condición de Hall exige al menos tres. Ese trío es el certificado de la imposibilidad. Dicho de otro modo, tres personas necesitan tres tareas distintas y solo hay dos.

### Pregunta 10

Una red de dependencias tiene los arcos X1→X2, X2→X3, X2→X4 y X3→X4. Da un orden topológico. ¿Es único? ¿Qué pasaría si se añadiera X4→X1?

**Respuesta**: Un orden válido es X1, X2, X3, X4, y aquí es el único porque la red es una cadena. Si se añadiera X4→X1 aparecería el ciclo X1→X2→X3→X4→X1, y no existiría ningún orden topológico: cada tarea esperaría a otra del ciclo.

### Pregunta 11

¿Tiene ciclo euleriano un grafo conexo con grados 4, 4, 2, 2 y 2? ¿Y uno con grados 5, 3, 3 y 3?

**Respuesta**: El primero sí: es conexo y todos los grados son pares. Su suma es 14, así que tiene 7 aristas. El segundo no: sus cuatro grados son impares. Esos grados son los de los puentes de Königsberg, que por eso no admiten un recorrido que use cada puente una sola vez.

### Pregunta 12

En un grafo aleatorio con 10 vértices y probabilidad 0,3 de arista, ¿cuántas aristas se esperan y cuál es el grado esperado de un vértice? ¿Qué probabilidad hay de que un grafo aleatorio con 4 vértices y p = 1/2 sea conexo?

**Respuesta**: Hay 45 pares posibles, así que se esperan 45·0,3 = 13,5 aristas, y el grado esperado es 9·0,3 = 2,7. Con 4 vértices y p = 1/2 hay 2^6 = 64 grafos igual de probables, de los que 38 son conexos: la probabilidad es 38/64 = 0,59375. Verificación: enumerar las 64 máscaras de aristas y contar con una estructura de unión-búsqueda.

### Pregunta 13

Explica en dos frases por qué decidir si un grafo se puede colorear con dos colores es fácil, pero con tres es difícil.

**Respuesta**: Con dos colores el problema equivale a ser bipartito, y un recorrido BFS o DFS que alterna colores lo decide en tiempo lineal. Con tres colores el problema es NP-completo: no se conoce un algoritmo rápido para todos los grafos. Que sea difícil no significa imposible, y para grafos concretos se usan heurísticas y resolutores.

<!-- pie:inicio -->
---

<div align="center">

**[← B07 Teoría de números](../B07/README.md) · [↩ Volver a la guía del bloque B08](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B09 Recurrencias →](../B09/README.md)**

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
