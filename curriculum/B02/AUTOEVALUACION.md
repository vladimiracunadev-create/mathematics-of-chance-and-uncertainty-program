<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B02

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 20 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-20-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B01 Aritmética](../B01/README.md) · [↩ Volver a la guía del bloque B02](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B03 Funciones y cálculo →](../B03/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B02](../../assets/diagramas/paginas/curriculum_b02_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Recuerda que las clases del bloque son fichas por desarrollar: estas preguntas ponen a prueba las ideas descritas en la [guía del bloque](README.md).

### Pregunta 1

Resuelve $3x + 7 = 25$ y comprueba la solución.

**Respuesta**: se resta siete en los dos lados y queda $3x = 18$; se divide entre tres y queda $x = 6$. Comprobación: tres por seis es dieciocho, y dieciocho más siete es veinticinco. Verificación: `(25 - 7) / 3` da 6.

### Pregunta 2

Resuelve $x/2 + x/3 = 10$. ¿Por qué conviene multiplicar por seis?

**Respuesta**: seis es un múltiplo común de los denominadores dos y tres, así que al multiplicar todos los términos por seis desaparecen las fracciones: $3x + 2x = 60$, luego $x = 12$. Comprobación: doce medios son seis, doce tercios son cuatro, y la suma es diez. Verificación con `Fraction`: `10 / (Fraction(1,2) + Fraction(1,3))` da 12.

### Pregunta 3

Resuelve el sistema $2x + 3y = 12$, $x - y = 1$.

**Respuesta**: de la segunda ecuación, $x = y + 1$. Se sustituye: $2(y+1) + 3y = 12$, es decir, $5y + 2 = 12$, así que $y = 2$ y $x = 3$. En la primera, dos por tres más tres por dos es doce; en la segunda, tres menos dos es uno. Geométricamente son dos rectas que se cruzan en el punto tres y dos.

### Pregunta 4

Decide cuántas soluciones tienen $x + y = 3$ con $2x + 2y = 8$, y $x + y = 3$ con $2x + 2y = 6$.

**Respuesta**: el primer sistema es incompatible: dividiendo la segunda ecuación entre dos queda $x + y = 4$, que contradice a $x + y = 3$. No tiene solución, y las rectas son paralelas. El segundo es indeterminado: la segunda ecuación es la primera multiplicada por dos y dice lo mismo, así que cualquier pareja que sume tres sirve, por ejemplo uno y dos, o cero y tres. Tiene infinitas soluciones, porque las dos rectas coinciden.

### Pregunta 5

Resuelve $-2x + 3 > 11$. ¿Qué ocurre con el sentido de la desigualdad y por qué?

**Respuesta**: se resta tres y queda $-2x > 8$. Al dividir entre menos dos, el sentido se invierte y resulta $x < -4$. Se invierte porque multiplicar por un negativo refleja la recta numérica: lo que estaba a la derecha pasa a la izquierda. Prueba con valores: $x = -5$ da trece, que es mayor que once, y sirve; $x = 0$ da tres, que no lo es, y no sirve.

### Pregunta 6

Desarrolla $(x + 2)(x^2 - x + 3)$ y comprueba con $x = 2$. ¿Cuál es el grado del resultado?

**Respuesta**: se multiplica cada término del primer factor por cada término del segundo: $x^3 - x^2 + 3x + 2x^2 - 2x + 6$, que al agrupar da $x^3 + x^2 + x + 6$. El grado es tres, suma de los grados uno y dos. Con $x = 2$, el producto es cuatro por cinco, veinte, y el desarrollado es ocho más cuatro más dos más seis, veinte. Verificación con Python en varios valores: coinciden en cero, uno, dos y menos uno.

### Pregunta 7

Factoriza $x^2 + 7x + 12$ y di cuáles son las soluciones de $x^2 + 7x + 12 = 0$.

**Respuesta**: se buscan dos números que sumen siete y multipliquen doce: tres y cuatro. Queda $(x + 3)(x + 4)$. Como un producto vale cero si algún factor lo vale, las soluciones son $x = -3$ y $x = -4$. Comprobación con $x = 1$: uno más siete más doce es veinte, y cuatro por cinco es veinte.

### Pregunta 8

Resuelve $2x^2 + 3x - 2 = 0$ con la fórmula general. ¿Qué dice el discriminante?

**Respuesta**: con $a = 2$, $b = 3$ y $c = -2$, el discriminante es $9 + 16 = 25$, positivo, así que hay dos soluciones reales distintas. La fórmula da $x = (-3 \pm 5)/4$, es decir, $x = 1/2$ y $x = -2$. Sustituyendo $x = 1/2$: dos por un cuarto es un medio, más uno y medio es dos, menos dos es cero. Verificación en Python: discriminante 25 y soluciones 0,5 y menos 2.

### Pregunta 9

¿Es correcto escribir $(a + b)^2 = a^2 + b^2$? Pruébalo con $a = 7$ y $b = 3$.

**Respuesta**: no. El desarrollo correcto es $a^2 + 2ab + b^2$. Con los valores dados, $(7+3)^2$ es cien, mientras que $7^2 + 3^2$ es cuarenta y nueve más nueve, cincuenta y ocho. El término que falta es $2ab$, que vale cuarenta y dos, y cincuenta y ocho más cuarenta y dos suma cien.

### Pregunta 10

Calcula $51 \cdot 49$ sin multiplicar directamente.

**Respuesta**: se escribe como $(50 + 1)(50 - 1)$, una suma por su diferencia, que vale $50^2 - 1^2$. Eso es dos mil quinientos menos uno, es decir, 2.499. Verificación: `51 * 49` da 2499.

### Pregunta 11

Resuelve $|x - 3| < 2$ y expresa la solución como intervalo. ¿Sirve $x = 5$?

**Respuesta**: la desigualdad dice que $x$ está a menos de dos unidades de tres, es decir, $-2 < x - 3 < 2$. Sumando tres, $1 < x < 5$, el intervalo abierto $(1, 5)$. El cinco no sirve: queda a distancia exactamente dos, y la desigualdad es estricta. Sí sirven, por ejemplo, el dos y el tres.

### Pregunta 12

Resuelve $(x - 1)/(x + 2) \ge 0$.

**Respuesta**: los puntos donde puede cambiar el signo son $x = 1$, que anula el numerador, y $x = -2$, que anula el denominador. Se prueba un valor en cada tramo: con menos tres da cuatro, positivo; con menos uno da menos dos, negativo; con dos da un cuarto, positivo. En uno el cociente vale cero y cumple el «mayor o igual»; menos dos queda excluido porque el cociente no existe. La solución es $x < -2$ o $x \ge 1$.

### Pregunta 13

Una tarifa ficticia cobra cinco euros hasta diez unidades y, por encima, ochenta céntimos por cada unidad que excede diez. ¿Cuánto cuestan quince y treinta unidades?

**Respuesta**: para quince, se pagan cinco euros más cinco unidades extra a 0,8, es decir, cinco más cuatro, nueve euros. Para treinta, cinco más veinte unidades extra a 0,8, es decir, cinco más dieciséis, veintiún euros. Verificación con la función definida por tramos: 9 y 21.

### Pregunta 14

Un capital ficticio de mil euros crece un cinco por ciento anual compuesto. ¿Cuánto hay a los diez años y cuánto tarda aproximadamente en duplicarse?

**Respuesta**: el factor anual es 1,05, así que a los diez años hay $1000 \cdot 1{,}05^{10}$, unos 1.628,89 euros. Para duplicarse se resuelve $1{,}05^t = 2$, y se obtiene $t = \ln 2 / \ln 1{,}05$, aproximadamente 14,2 años. Verificación con Python: 1628,89 y 14,2067.

### Pregunta 15

Despeja $C$ en $F = \frac{9}{5}C + 32$ y comprueba con $C = 37$. ¿Qué te dice el análisis dimensional de «distancia igual a velocidad más tiempo»?

**Respuesta**: se resta treinta y dos, $F - 32 = \frac{9}{5}C$, y se multiplica por cinco novenos: $C = \frac{5}{9}(F - 32)$. Con $C = 37$ resulta $F = 98{,}6$, y al volver atrás sale $C = 37$. Sobre la segunda parte, la ecuación es imposible: se sumarían kilómetros por hora con horas, que son dimensiones distintas. La forma correcta es el producto: sesenta kilómetros por hora durante dos horas y media dan 150 kilómetros, porque las horas se cancelan.

<!-- pie:inicio -->
---

<div align="center">

**[← B01 Aritmética](../B01/README.md) · [↩ Volver a la guía del bloque B02](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B03 Funciones y cálculo →](../B03/README.md)**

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
