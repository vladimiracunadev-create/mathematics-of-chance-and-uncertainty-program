<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B88

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1654 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1654-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B87 Algoritmos cuánticos](../B87/README.md) · [↩ Volver a la guía del bloque B88](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B89 IA cuántica →](../B89/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B88](../../assets/diagramas/paginas/curriculum_b88_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python en un ordenador corriente (simulación, sin hardware cuántico).

### Pregunta 1

¿Qué significan las siglas QUBO y por qué «sin restricciones» no quiere decir «sin reglas»?

**Respuesta**: significan optimización binaria cuadrática sin restricciones. Las variables valen 0 o 1 y el objetivo tiene como máximo productos de dos variables. Las reglas del problema no desaparecen: se incorporan al objetivo como penalizaciones, que suman un castigo cuando se rompe la regla.

### Pregunta 2

En un grafo de cuatro nodos con aristas 0-1, 1-2, 2-3, 3-0 y 0-2, ¿cuál es el corte máximo y cuántas cadenas de bits lo alcanzan?

**Respuesta**: el corte máximo es 4 y lo alcanzan dos cadenas, 0101 y 1010. Verificación: se enumeran las 16 cadenas y se cuentan las aristas con extremos distintos; el máximo es 4.

### Pregunta 3

Para ese grafo, ¿qué diagonal tiene la matriz QUBO y qué valor mínimo toma el objetivo?

**Respuesta**: la diagonal es $-3, -2, -3, -2$ porque los nodos 0 y 2 tocan tres aristas y los nodos 1 y 3 tocan dos. Cada arista aporta $+2$ fuera de la diagonal. El mínimo es $-4$, igual al corte máximo con el signo cambiado. Verificación: la igualdad QUBO $=-$corte se cumple en las 16 cadenas.

### Pregunta 4

¿Qué cambio de variable pasa de QUBO a Ising y qué valores toman las variables nuevas?

**Respuesta**: $s_i=2x_i-1$, o bien $x_i=(1+s_i)/2$. Los espines valen $-1$ o $+1$. El cambio añade campos, acoplamientos y una constante; la constante no altera cuál es la mejor configuración.

### Pregunta 5

En el mismo grafo, el corte vale $(5-H)/2$, donde $H$ es la suma de $s_is_j$ sobre las aristas. ¿Qué valor de $H$ corresponde al óptimo?

**Respuesta**: con corte 4, $H=5-2\cdot4=-3$. Es la energía mínima. Verificación: el mínimo de $H$ sobre las 16 configuraciones es $-3$ y la relación se cumple en todas.

### Pregunta 6

Con valores 5, 4, 3 y 1, la regla «elige exactamente dos» y la penalización $A(\sum x_i-2)^2$, ¿a partir de qué peso $A$ deja de convenir romper la regla y por qué?

**Respuesta**: pasar de dos a tres elementos suma el valor 3 y cuesta $A$ de penalización. Conviene romperla mientras $A<3$; con $A=3$ hay empate y con $A>3$ ya no conviene. Verificación: con $A=2$ el mínimo es 1110 (no factible); con $A=4$ y $A=6$ es 1100 (factible).

### Pregunta 7

¿Por qué una energía baja no basta para aceptar una solución?

**Respuesta**: porque, si la penalización es débil, una solución que rompe las reglas puede tener menos energía que una válida (como 1110 con $A=2$ en la pregunta 6). Por eso se recalcula siempre el valor y las reglas en el problema original, con código independiente del modelo.

### Pregunta 8

Una simulación de QAOA con una capa en el grafo anterior da un corte esperado de 3,23. ¿Qué razón de aproximación es y con qué se compara?

**Respuesta**: $3{,}23/4\approx0{,}81$. Se compara con el azar, cuyo corte medio es 2,5 (razón 0,625), y con el óptimo, 4. Es una mejora sobre el azar. No dice nada sobre ventaja, porque una enumeración de 16 casos es instantánea.

### Pregunta 9

Si la probabilidad de obtener un corte óptimo en una ejecución es 0,318, ¿cuál es la probabilidad de verlo al menos una vez en 5 ejecuciones?

**Respuesta**: $1-(1-0{,}318)^5\approx0{,}852$. Se calcula la probabilidad de no verlo nunca, $0{,}682^5$, y se resta a 1. Supone ejecuciones independientes y sin ruido, algo que en un dispositivo real hay que verificar.

### Pregunta 10

Un estado de prueba de un cúbit tiene energía $E(\theta)=\cos\theta+0{,}5\sin\theta$. ¿Cuál es el mínimo exacto y qué dice el principio variacional?

**Respuesta**: el mínimo exacto es $-\sqrt{1{,}25}\approx-1{,}1180$. El principio dice que ninguna energía medida puede quedar por debajo. Verificación: en $\theta=0,\pi/2,\pi,3\pi/2$ la energía vale $1;\ 0{,}5;\ -1;\ -0{,}5$; el barrido fino da un mínimo de $-1{,}1180$ cerca de $\theta=3{,}61$.

### Pregunta 11

Un método obtiene un corte de 3 donde el óptimo es 4. ¿Qué brecha tiene y qué debes preguntar antes de celebrarlo?

**Respuesta**: $(4-3)/4=0{,}25$, o sea 25 %. Antes de celebrar hay que preguntar contra qué rival se comparó: azar, búsqueda local o solver exacto, con qué tiempo y con qué ajuste. Sin línea base clásica el número no significa nada.

### Pregunta 12

¿Cuántas configuraciones tiene un problema de 50 variables binarias y por qué ese número no demuestra ventaja cuántica?

**Respuesta**: $2^{50}=1.125.899.906.842.624$. Ese número explica por qué no se enumera, pero muchos problemas grandes se resuelven bien con solvers clásicos que usan cotas y estructura sin enumerar. La ventaja requiere comparar con ellos.

### Pregunta 13

Menciona tres componentes del costo total de ejecución que un anuncio suele omitir.

**Respuesta**: por ejemplo la traducción al formato del dispositivo y el embedding, las repeticiones del circuito y el ajuste de parámetros por el optimizador clásico, y la espera en cola y la validación posterior. El costo total se mide de punta a punta.

### Pregunta 14

¿Por qué ni la IA ni la computación cuántica pueden predecir un sorteo genuinamente aleatorio, y en qué se diferencia eso de optimizar?

**Respuesta**: un sorteo bien hecho no tiene un patrón explotable, así que no hay estructura que aprender. Optimizar una decisión con reglas conocidas sí tiene estructura: hay un objetivo y restricciones definidas. Son tareas de naturaleza distinta.

<!-- pie:inicio -->
---

<div align="center">

**[← B87 Algoritmos cuánticos](../B87/README.md) · [↩ Volver a la guía del bloque B88](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B89 IA cuántica →](../B89/README.md)**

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
