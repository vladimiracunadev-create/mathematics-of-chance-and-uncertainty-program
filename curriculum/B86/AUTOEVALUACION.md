<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B86

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2066 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2066-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B85 Ciencia autónoma supervisada](../B85/README.md) · [↩ Volver a la guía del bloque B86](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B87 Algoritmos cuánticos →](../B87/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B86](../../assets/diagramas/paginas/curriculum_b86_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin ayuda, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python estándar. Recuerda que las clases del bloque son fichas por desarrollar: estas preguntas evalúan la guía de estudio.

### Pregunta 1

Un qubit tiene amplitudes 0,6 para |0⟩ y 0,8i para |1⟩. ¿Está normalizado? ¿Qué probabilidades da al medir?

**Respuesta**: sí. El módulo de 0,6 al cuadrado es 0,36 y el de 0,8i al cuadrado es 0,64, y 0,36 más 0,64 vale 1. Al medir sale cero con probabilidad 0,36 y uno con 0,64. La fase i no altera esas probabilidades. Verificación: `abs(0.6)**2 + abs(0.8j)**2` da 1,0.

### Pregunta 2

El vector con amplitudes 1 y 1 no es un estado válido. ¿Cómo se corrige y qué estado resulta?

**Respuesta**: su norma es la raíz de 1 más 1, o sea raíz de 2, distinta de uno. Se divide cada componente entre raíz de 2 y queda (0,7071; 0,7071), el estado más. Ahora las probabilidades son 0,5 y 0,5 y suman uno. La normalización no cambia la razón entre componentes, solo la escala.

### Pregunta 3

Explica con tus palabras la diferencia entre una superposición y una mezcla estadística. Da un experimento que las distinga.

**Respuesta**: una superposición es un estado definido que combina amplitudes; una mezcla refleja que no sabemos cuál estado puro se preparó. El estado más y la mezcla pareja de cero y uno dan las mismas probabilidades al medir en cero y uno. Se distinguen aplicando una puerta H antes de medir: el más da cero con certeza, mientras que la mezcla sigue dando 0,5 y 0,5. La diferencia está en la fase relativa y en la interferencia.

### Pregunta 4

Calcula el resultado de aplicar dos veces la puerta H a |0⟩ y explica qué pasa con el camino hacia |1⟩.

**Respuesta**: tras la primera H el estado es (0,7071; 0,7071). La segunda H da 0,7071 por 0,7071 más 0,7071 por 0,7071, que es 1, en |0⟩, y 0,5 menos 0,5, que es 0, en |1⟩. Los dos caminos hacia |1⟩ llegan con signos opuestos y se anulan: es interferencia destructiva. Resultado: |0⟩ con certeza. Verificación: el producto de la matriz H por sí misma da la identidad.

### Pregunta 5

¿Qué matriz resulta de H por Z por H, y qué hace sobre |0⟩?

**Respuesta**: resulta la matriz X, con unos fuera de la diagonal y ceros en ella. Sobre |0⟩ da |1⟩. Se interpreta así: una puerta H cambia de la base cero-uno a la base más-menos, la Z actúa allí como un cambio de signo que equivale a un intercambio, y la segunda H vuelve. Verificación en Python con el producto de matrices: `[[0.0, 1.0], [1.0, 0.0]]`.

### Pregunta 6

Prepara el estado de Bell con H y CNOT a partir de |00⟩. ¿Qué resultados pueden salir y con qué probabilidad? ¿Por qué no basta con medir en la base cero-uno para decir que está entrelazado?

**Respuesta**: tras H sobre el primer qubit queda 0,7071 en 00 y 0,7071 en 10; la CNOT intercambia 10 y 11 y deja 0,7071 en 00 y 0,7071 en 11. Pueden salir 00 y 11, cada uno con probabilidad 0,5; 01 y 10 tienen probabilidad cero. Medir solo en cero y uno no basta, porque un par de monedas que siempre coinciden, es decir, una mezcla de 00 y 11, da las mismas frecuencias. La diferencia aparece al medir en otras bases, como la de más y menos.

### Pregunta 7

Con la matriz de amplitudes [[0,5; 0,5], [0,5; 0,5]], ¿el estado de dos qubits es separable? ¿Y con [[0,7071; 0], [0; 0,7071]]?

**Respuesta**: se calcula el determinante, que es la diagonal principal por sí misma menos la secundaria. En el primer caso es 0,5 por 0,5 menos 0,5 por 0,5, o sea cero: es separable, y es el producto de más por más. En el segundo caso es 0,7071 por 0,7071 menos 0 por 0, que vale 0,5, distinto de cero: está entrelazado, y es el estado de Bell. Verificación: `0.5*0.5 - 0.5*0.5` da 0,0.

### Pregunta 8

El estado a sesenta grados del polo norte de la esfera de Bloch tiene amplitudes cos(30°) y sen(30°). ¿Qué probabilidades da? ¿Y cuánto vale la diferencia entre ellas?

**Respuesta**: cos(30°) vale 0,8660, y su cuadrado es 0,75. sen(30°) vale 0,5, y su cuadrado es 0,25. La diferencia, 0,5, coincide con el coseno de 60°, la altura del punto sobre el centro de la esfera. Verificación: `math.cos(math.pi/6)**2` da 0,75 y `math.sin(math.pi/6)**2` da 0,25, aproximadamente. Obsérvese que el ángulo en la esfera es el doble del que aparece en las amplitudes.

### Pregunta 9

Un qubit en el estado más sufre un desfase con probabilidad 0,1. ¿Cuánto valen ahora las entradas fuera de la diagonal de su matriz densidad y qué probabilidad hay de medirlo en el estado más?

**Respuesta**: las entradas fuera de la diagonal se multiplican por uno menos dos veces 0,1, o sea por 0,8, y pasan de 0,5 a 0,4. La probabilidad de medir más es 0,5 más la entrada fuera de la diagonal, es decir, (1 más 2 por 0,4) entre 2, que vale 0,9. Antes del desfase era 1. Las probabilidades de cero y uno siguen siendo 0,5 y 0,5: el ruido destruyó la fase, no el reparto.

### Pregunta 10

Compara la pureza de un estado puro con la de una mezcla pareja de cero y uno, y calcula la pureza tras un canal despolarizante de probabilidad 0,2 sobre |0⟩.

**Respuesta**: la pureza es la traza de ρ al cuadrado. Para un estado puro vale 1. Para la mezcla pareja de un qubit vale 0,5, porque 0,5 al cuadrado más 0,5 al cuadrado es 0,5. Tras el canal despolarizante sobre |0⟩, las probabilidades pasan a 0,9 y 0,1, y la pureza vale 0,81 más 0,01, es decir, 0,82. Verificación: `0.9**2 + 0.1**2` da 0,82 con pequeño error de redondeo.

### Pregunta 11

Explica con una prueba corta por qué no existe una máquina que copie cualquier estado cuántico desconocido.

**Respuesta**: supón una operación unitaria que copie |0⟩ en |00⟩ y |1⟩ en |11⟩. Por linealidad, aplicada al estado más, daría 0,7071 de |00⟩ más 0,7071 de |11⟩, que es el estado de Bell. Pero copiar el estado más debería dar el más por el más, con cuatro amplitudes iguales a 0,5. Son estados distintos, así que la suposición es contradictoria. Se pueden copiar estados conocidos u ortogonales entre sí, pero no todos a la vez.

### Pregunta 12

Un circuito da el resultado uno con probabilidad 0,25. ¿Cuál es el error típico de la frecuencia con 1.000 tiros? ¿Cuántos tiros hacen falta para bajarlo a 0,005?

**Respuesta**: el error típico es la raíz de 0,25 por 0,75 dividida entre la raíz de 1.000, que vale 0,0137. Para llegar a 0,005 hace falta que n valga 0,1875 entre 0,005 al cuadrado, es decir, 7.500 tiros. Para reducir el error a la mitad hay que cuadruplicar los tiros. Verificación: `0.25*0.75/0.005**2` da 7500,0.

### Pregunta 13

Una empresa afirma que su procesador cuántico «supera a los métodos clásicos» en una tarea. ¿Qué cuatro preguntas haces antes de aceptarlo? ¿Y si afirma que predice un sorteo?

**Respuesta**: primero, si el resultado es teoría, simulación o experimento real. Segundo, contra qué línea base clásica se comparó y si estaba bien optimizada. Tercero, con cuántos tiros y con qué error estadístico. Cuarto, bajo qué ruido y con qué recursos, tiempo incluido. Si afirma predecir un sorteo genuinamente aleatorio, la respuesta es que no es posible: ni la IA ni la computación cuántica predicen resultados genuinamente aleatorios, y la afirmación debe tratarse como falsa o como un error de método.

### Pregunta 14

¿Cuántos números complejos hacen falta para guardar el estado de 20 qubits? ¿Y cuánta memoria ocupan si cada uno usa 16 bytes?

**Respuesta**: son 2 elevado a 20, es decir, 1.048.576 amplitudes. A 16 bytes cada una, son 16.777.216 bytes, o sea 16 MiB, cómodo para un ordenador corriente. Con 30 qubits son 1.073.741.824 amplitudes y 16 GiB. Cada qubit adicional duplica la memoria. Verificación: `2**20 * 16 / 2**20` da 16,0 y `2**30 * 16 / 2**30` da 16,0.

<!-- pie:inicio -->
---

<div align="center">

**[← B85 Ciencia autónoma supervisada](../B85/README.md) · [↩ Volver a la guía del bloque B86](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B87 Algoritmos cuánticos →](../B87/README.md)**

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
