<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B10

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1087 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1087-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B09 Recurrencias](../B09/README.md) · [↩ Volver a la guía del bloque B10](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B11 Conteo básico →](../B11/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B10](../../assets/diagramas/paginas/curriculum_b10_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin ordenador, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los casos son ficticios.

### Pregunta 1

Demuestra que el coste 3n² + 10n + 5 es O(n²). Indica una constante y un punto de partida.

**Respuesta**: elige la constante 4 y el punto de partida 11. Pasando todo a un lado, la condición 3n² + 10n + 5 ≤ 4n² equivale a n² − 10n − 5 ≥ 0. Con n = 10 da −5 y no se cumple; con n = 11 da 6 y sí. Desde 11 la expresión solo crece, así que la desigualdad se mantiene. Verificación: con n = 11 el coste es 478 y la cota 484. La definición pide que exista algún par (constante, punto de partida), no que sea el mejor.

### Pregunta 2

¿Qué diferencia hay entre O, omega y theta? Pon un ejemplo en el que O sea cierta pero poco informativa.

**Respuesta**: O es una cota superior, omega una cota inferior y theta ambas a la vez, es decir, el ritmo exacto. Un coste lineal es O(n), pero también es O(n²) y O(2ⁿ), porque una cota superior puede ser muy holgada. Decir «es O(2ⁿ)» de un algoritmo lineal es verdad y casi no informa. Por eso, cuando se conoce el ritmo exacto, hay que usar theta.

### Pregunta 3

¿Cuántas comparaciones necesita como máximo la búsqueda binaria en una lista ordenada de un millón de elementos? ¿Y la lineal?

**Respuesta**: la binaria necesita ⌈log₂(1.000.001)⌉ = 20 comparaciones en el peor caso, porque cada una descarta la mitad de los candidatos. La lineal necesita hasta 1.000.000. Verificación: con una lista de 1000 elementos, el recuento real máximo es 10 y ⌈log₂(1001)⌉ = 10.

### Pregunta 4

Un algoritmo cuesta 2ⁿ pasos y el equipo ejecuta mil millones de pasos por segundo. ¿Cuánto tarda con n = 50 y con n = 60?

**Respuesta**: 2⁵⁰ ≈ 1,126 × 10¹⁵ pasos, que son unos 1,13 millones de segundos, cerca de 13 días. 2⁶⁰ ≈ 1,153 × 10¹⁸ pasos, unos 1,15 × 10⁹ segundos, alrededor de 36,5 años. Pasar de 50 a 60 multiplica el tiempo por 1024.

### Pregunta 5

¿Qué significa que un problema esté en NP? ¿Quiere decir «no polinómico»?

**Respuesta**: no. NP significa «polinómico no determinista». Un problema de decisión está en NP si, cuando la respuesta es sí, existe un certificado de tamaño polinómico que un verificador comprueba en tiempo polinómico. Todo problema de P está en NP, porque puede resolverse sin certificado. Lo que no se sabe es si hay problemas de NP fuera de P.

### Pregunta 6

Para el conjunto {3, 34, 4, 12, 5, 2} y la meta 9, da un certificado y di cuánto cuesta verificarlo. ¿Cuántos subconjuntos habría que mirar para buscarlo por fuerza bruta?

**Respuesta**: un certificado es el subconjunto {4, 5}; el verificador suma 4 + 5 y compara con 9, un coste de unos pocos pasos. Otro certificado válido es {3, 4, 2}. Por fuerza bruta hay 2⁶ = 64 subconjuntos. Verificación con código: exactamente dos subconjuntos suman 9.

### Pregunta 7

Explica la diferencia entre un problema NP-duro y uno NP-completo.

**Respuesta**: un problema es NP-duro si todo problema de NP se reduce a él en tiempo polinómico, aunque él mismo no esté en NP. Es NP-completo si además pertenece a NP. Todo NP-completo es NP-duro, pero no al revés. La versión de optimización del viajante es NP-dura; su versión de decisión («¿hay una ruta de longitud como mucho k?») es NP-completa.

### Pregunta 8

En el grafo con aristas 0-1, 1-2, 2-3, 3-4, 4-5, 5-0 y 1-4, el conjunto {0, 2, 4} es independiente. ¿Qué cobertura de vértices se obtiene y por qué funciona?

**Respuesta**: el complemento, {1, 3, 5}. Funciona porque ninguna arista tiene sus dos extremos en {0, 2, 4}, de modo que todas tocan algún vértice de {1, 3, 5}. En general, un conjunto es independiente si y solo si su complemento es una cobertura; por eso un independiente de tamaño k existe si y solo si hay una cobertura de tamaño n − k. Aquí 6 − 3 = 3. Verificación por búsqueda exhaustiva: el mayor independiente tiene 3 vértices y la menor cobertura también 3.

### Pregunta 9

Un arreglo dinámico duplica su capacidad al llenarse. Si parte de capacidad 1 y se añaden 1000 elementos, ¿cuántas copias se hacen en total y cuál es el coste medio por inserción?

**Respuesta**: las copias ocurren con tamaños 1, 2, 4, …, 512 y suman 1023. Con las 1000 escrituras nuevas, el total es 2023, y 2023 / 1000 ≈ 2,02 escrituras por inserción. Una inserción puntual puede costar hasta 512 copias, pero el coste amortizado es constante. Verificación con simulación: copias = 1023 y capacidad final 1024.

### Pregunta 10

¿Por qué una ordenación basada en comparaciones de 10 elementos necesita al menos 22 comparaciones en el peor caso?

**Respuesta**: hay 10! = 3.628.800 ordenaciones posibles de entrada, y cada comparación tiene dos resultados, así que k comparaciones distinguen como mucho 2ᵏ casos. Hace falta 2ᵏ ≥ 3.628.800, y como log₂(3.628.800) ≈ 21,79, se necesitan al menos 22. Este es un límite inferior para el problema, válido para cualquier algoritmo por comparaciones.

### Pregunta 11

Explica con tus palabras por qué el problema de la parada es indecidible.

**Respuesta**: supón que existiera un algoritmo H que decide si un programa termina con una entrada dada. Se construye un programa D que, dado un programa P, consulta a H sobre P con P como entrada y hace lo contrario: si H dice «termina», D entra en un bucle infinito; si dice «no termina», D se detiene. Al ejecutar D con D como entrada se obtiene una contradicción en ambos casos. Por tanto H no puede existir. Es una diagonalización, un caso de demostración por contradicción.

### Pregunta 12

Si algún día se demostrara que P = NP, ¿se podrían predecir los sorteos genuinamente aleatorios? Razona.

**Respuesta**: no. P contra NP trata de cuántos recursos cuesta hallar una respuesta que existe y está determinada por la entrada. Un sorteo genuinamente aleatorio no es una entrada de la que se pueda calcular el resultado: no hay nada que descubrir de antemano. Lo que sí cambiaría sería la dificultad de ciertos problemas, como romper algunos sistemas criptográficos, que dependen de que ciertas búsquedas sean costosas. La dificultad de cálculo no es azar ni imposibilidad predictiva.

### Pregunta 13

Un algoritmo de aproximación para la cobertura de vértices toma aristas sin vértices en común y mete ambos extremos. En el grafo de la pregunta 8 devuelve 6 vértices y el óptimo es 3. ¿Contradice la garantía de factor dos?

**Respuesta**: no, la confirma con igualdad. La garantía dice que el resultado es como mucho el doble del óptimo, y 6 = 2 × 3. Se cumple porque las aristas elegidas no comparten vértices y cualquier cobertura necesita al menos un extremo de cada una, así que el óptimo es al menos el número de aristas elegidas, y el algoritmo devuelve exactamente el doble de ese número.

<!-- pie:inicio -->
---

<div align="center">

**[← B09 Recurrencias](../B09/README.md) · [↩ Volver a la guía del bloque B10](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B11 Conteo básico →](../B11/README.md)**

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
