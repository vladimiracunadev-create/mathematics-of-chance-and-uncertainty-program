<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B04

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1824 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1824-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B03 Funciones y cálculo](../B03/README.md) · [↩ Volver a la guía del bloque B04](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B05 Lógica y demostración →](../B05/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B04](../../assets/diagramas/paginas/curriculum_b04_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y con papel, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Las clases de este bloque están desarrolladas, cada una con diagramas, ejercicios resueltos y fuentes; ninguna se considera completa sin una revisión humana independiente.

### Pregunta 1

Calcula el producto escalar de $(1, 0)$ y $(1, 1)$ y el ángulo que forman. ¿Son ortogonales los vectores $(2, -1)$ y $(1, 2)$?

**Respuesta**

El producto escalar de $(1, 0)$ y $(1, 1)$ es $1 \cdot 1 + 0 \cdot 1 = 1$. Las longitudes son 1 y $\sqrt{2}$, de modo que el coseno del ángulo es $1/\sqrt{2} \approx 0{,}7071$, y el ángulo es de 45 grados. Para el segundo par, el producto escalar es $2 \cdot 1 + (-1) \cdot 2 = 0$. Como es cero, los vectores son ortogonales. La verificación es directa y no necesita más cálculo.

### Pregunta 2

Dadas $A$ con filas $(1, 2)$ y $(0, 1)$ y $B$ con filas $(1, 0)$ y $(3, 1)$, calcula $AB$ y $BA$. ¿Qué conclusión sacas?

**Respuesta**

Fila por columna, $AB$ tiene filas $(7, 2)$ y $(3, 1)$. Por ejemplo, la entrada superior izquierda es $1 \cdot 1 + 2 \cdot 3 = 7$. En cambio, $BA$ tiene filas $(1, 2)$ y $(3, 7)$. Los dos productos existen pero son distintos, así que el producto de matrices no es conmutativo. La verificación con un programa de tres líneas da exactamente esos resultados.

### Pregunta 3

Resuelve $x + y = 3$ y $x - y = 1$ y explica el resultado por filas y por columnas.

**Respuesta**

Sumando las dos ecuaciones, $2x = 4$, luego $x = 2$ e $y = 1$. Por filas, las rectas $x + y = 3$ y $x - y = 1$ se cortan en el punto $(2, 1)$. Por columnas, $2 \cdot (1, 1) + 1 \cdot (1, -1) = (3, 1)$, es decir, el segundo miembro es una combinación de las columnas con pesos 2 y 1. Las dos lecturas coinciden porque son la misma afirmación vista desde ángulos distintos.

### Pregunta 4

¿Cuál es el rango de la matriz con filas $(1, 2, 3)$, $(2, 4, 6)$ y $(1, 0, 1)$? ¿Cuál es la dimensión de su núcleo? Da un vector del núcleo.

**Respuesta**

La segunda fila es el doble de la primera, así que sobra. La primera y la tercera no son proporcionales, de modo que son independientes. El rango es 2. Por el balance de dimensiones, el núcleo tiene dimensión $3 - 2 = 1$. Resolviendo $x + z = 0$ y $x + 2y + 3z = 0$ se obtiene $x = -z$ e $y = -z$, y un vector del núcleo es $(-1, -1, 1)$. Verificación: $-1 - 2 + 3 = 0$ y $-1 + 0 + 1 = 0$. Su determinante es 0, como corresponde a una matriz singular.

### Pregunta 5

Resuelve por eliminación el sistema $2x + y - z = 8$, $-3x - y + 2z = -11$, $-2x + y + 2z = -3$ y comprueba la solución.

**Respuesta**

Eliminando con el método gaussiano se llega a una forma triangular cuya última fila es $z/5 = -1/5$, de modo que $z = -1$. Sustituyendo hacia atrás se obtiene $y = 3$ y $x = 2$. Comprobación en las tres ecuaciones: $4 + 3 + 1 = 8$; $-6 - 3 - 2 = -11$; $-4 + 3 - 2 = -3$. Las tres se cumplen. Como el determinante de la matriz es $-1$, distinto de cero, la solución es única.

### Pregunta 6

Calcula el determinante de la matriz con filas $(3, 1)$ y $(1, 2)$ e interpreta su significado geométrico. ¿Qué pasaría si fuera cero?

**Respuesta**

El determinante es $3 \cdot 2 - 1 \cdot 1 = 5$. Significa que la matriz multiplica por 5 todas las áreas: el cuadrado unidad se convierte en un paralelogramo de área 5. Si el determinante fuera cero, el paralelogramo se aplastaría en un segmento o un punto, la matriz perdería información, no tendría inversa y sus columnas serían dependientes.

### Pregunta 7

Halla los autovalores de la matriz con filas $(4, 1)$ y $(2, 3)$ y un autovector de cada uno.

**Respuesta**

La traza es 7 y el determinante es $12 - 2 = 10$. La ecuación característica es $\lambda^2 - 7\lambda + 10 = 0$, con soluciones $\lambda = 5$ y $\lambda = 2$. Para $\lambda = 5$, el vector $(1, 1)$ cumple $A(1, 1) = (5, 5)$. Para $\lambda = 2$, el vector $(1, -2)$ cumple $A(1, -2) = (2, -4) = 2(1, -2)$. Verificación: la suma de autovalores es 7, igual que la traza, y su producto es 10, igual que el determinante. Los autovectores no son perpendiculares porque la matriz no es simétrica.

### Pregunta 8

Para la matriz con filas $(2, 1)$ y $(1, 2)$, calcula la quinta potencia usando la diagonalización.

**Respuesta**

Sus autovalores son 3 y 1, con autovectores $(1, 1)$ y $(1, -1)$. Entonces $A = PDP^{-1}$, y $A^5 = PD^5P^{-1}$ con $D^5$ de diagonal $(243, 1)$. Deshaciendo el cambio de base, $A^5$ tiene en la diagonal $(243 + 1)/2 = 122$ y fuera de la diagonal $(243 - 1)/2 = 121$. Es decir, $A^5$ tiene filas $(122, 121)$ y $(121, 122)$. Una comprobación posible: la traza de $A^5$ debe ser $3^5 + 1^5 = 244$, y $122 + 122 = 244$.

### Pregunta 9

Ajusta por mínimos cuadrados una recta a los puntos $(1, 2)$, $(2, 3)$, $(3, 5)$ y $(4, 4)$. ¿Cuánto vale la suma de los cuadrados de los residuos?

**Respuesta**

Las sumas son $\sum x = 10$, $\sum y = 14$, $\sum x^2 = 30$ y $\sum xy = 39$. La pendiente es $(4 \cdot 39 - 10 \cdot 14)/(4 \cdot 30 - 100) = 16/20 = 0{,}8$. El término independiente es $3{,}5 - 0{,}8 \cdot 2{,}5 = 1{,}5$. La recta es $y = 1{,}5 + 0{,}8x$. Los residuos son $-0{,}3$; $-0{,}1$; $1{,}1$ y $-0{,}7$, y la suma de sus cuadrados es $0{,}09 + 0{,}01 + 1{,}21 + 0{,}49 = 1{,}8$. Además, la suma de los residuos es cero, lo que confirma que el residuo es perpendicular al vector de unos.

### Pregunta 10

Calcula las normas 1, euclídea y del máximo del vector $(3, -4, 12)$. ¿Qué relación guardan entre sí?

**Respuesta**

La norma 1 es $3 + 4 + 12 = 19$. La euclídea es $\sqrt{9 + 16 + 144} = 13$. La del máximo es 12. Se cumple $12 \le 13 \le 19$. En general, la norma del máximo es la menor de las tres y la norma 1 es la mayor, porque sumar los valores absolutos nunca da menos que tomar el mayor, y la raíz de la suma de cuadrados queda entre ambos.

### Pregunta 11

El sistema $x + y = 2$, $x + 1{,}0001\,y = 2$ tiene solución $(2, 0)$. Si cambias el segundo miembro de la segunda ecuación a $2{,}0001$, ¿cuál es la nueva solución? ¿Qué enseña esto?

**Respuesta**

Restando las dos ecuaciones, $0{,}0001\,y = 0{,}0001$, de donde $y = 1$ y $x = 1$. La nueva solución es $(1, 1)$. Un cambio de una diezmilésima en los datos provoca un cambio de una unidad en la solución. Esto enseña que el sistema está mal condicionado: sus dos ecuaciones describen rectas casi idénticas, y la inversa de su matriz tiene entradas de tamaño 10.000. Un resultado con muchas cifras no garantiza fiabilidad cuando el problema es sensible.

### Pregunta 12

Una matriz simétrica tiene autovalores 3 y $-1$. ¿Es positiva semidefinida? ¿Y si sus autovalores fueran 3 y 1? Da un ejemplo de cada caso.

**Respuesta**

Con un autovalor negativo no es positiva semidefinida, porque existe un vector, el autovector de $-1$, para el cual $x^T A x$ es negativo. Con autovalores 3 y 1, todos no negativos, sí lo es. Un ejemplo del primer caso es la matriz con filas $(1, 2)$ y $(2, 1)$, y del segundo, la de filas $(2, 1)$ y $(1, 2)$. Observa que las entradas de ambas son positivas: mirar los signos de las entradas no sirve para decidirlo.

### Pregunta 13

Si tienes un espacio con dos cúbits, cuya descripción usa un producto tensorial de dos espacios de dimensión 2, ¿qué dimensión tiene el espacio combinado? ¿Y con tres cúbits? Calcula también el producto tensorial de $(1, 2)$ y $(3, 4)$.

**Respuesta**

En el producto tensorial las dimensiones se multiplican: $2 \cdot 2 = 4$ para dos cúbits y $2 \cdot 2 \cdot 2 = 8$ para tres. El producto de $(1, 2)$ y $(3, 4)$ combina cada componente del primero con cada una del segundo: $(1 \cdot 3, 1 \cdot 4, 2 \cdot 3, 2 \cdot 4) = (3, 4, 6, 8)$. El crecimiento multiplicativo explica por qué simular sistemas cuánticos con muchos cúbits en un ordenador clásico se vuelve costoso.

### Pregunta 14

Una matriz de 1.000 por 1.000 tiene solo 5.000 entradas distintas de cero. ¿Cuántos números guardarías en forma densa y cuántos, aproximadamente, en forma dispersa? ¿Qué fracción es?

**Respuesta**

En forma densa se guardan $1000 \cdot 1000 = 1.000.000$ números. En forma dispersa bastan unos 5.000 valores, más sus posiciones, que duplican o triplican algo la cifra según el formato, pero siguen siendo del orden de unos pocos miles. Los valores no nulos son el $0{,}5\,\%$ del total. La ganancia solo es real si los algoritmos evitan tocar los ceros, y operaciones como la eliminación pueden crear entradas nuevas, lo que hay que vigilar.

<!-- pie:inicio -->
---

<div align="center">

**[← B03 Funciones y cálculo](../B03/README.md) · [↩ Volver a la guía del bloque B04](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B05 Lógica y demostración →](../B05/README.md)**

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
