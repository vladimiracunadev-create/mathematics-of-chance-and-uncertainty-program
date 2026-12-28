<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B03

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1341 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1341-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B02 Álgebra elemental](../B02/README.md) · [↩ Volver a la guía del bloque B03](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B04 Álgebra lineal →](../B04/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B03](../../assets/diagramas/paginas/curriculum_b03_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Halla el dominio real de f(x) = raíz de (x − 3) dividido entre (x − 5).

**Respuesta**

Hay dos condiciones. La raíz exige x − 3 mayor o igual que 0, es decir, x mayor o igual que 3. El denominador exige x distinto de 5. El dominio es el intervalo desde 3 hasta el infinito, quitando el 5. Un error común es olvidar la segunda condición, porque la primera «ocupa toda la atención».

### Pregunta 2

Con f(x) = x + 1 y g(x) = x², calcula g(f(2)) y f(g(2)). ¿Qué te dice el resultado?

**Respuesta**

f(2) = 3 y g(3) = 9, así que g(f(2)) = 9. Por otro lado g(2) = 4 y f(4) = 5, así que f(g(2)) = 5. Los resultados difieren: la composición no es conmutativa, y el orden de aplicación importa.

### Pregunta 3

Halla la inversa de f(x) = 2x + 3 y comprueba que f⁻¹(f(4)) = 4.

**Respuesta**

Se escribe y = 2x + 3 y se despeja x: x = (y − 3)/2. Así f⁻¹(y) = (y − 3)/2. Comprobación: f(4) = 11 y f⁻¹(11) = (11 − 3)/2 = 4. La inversa deshace lo que hizo f. Existe porque f no repite salidas.

### Pregunta 4

Calcula el límite de (x² − 4)/(x − 2) cuando x tiende a 2. ¿Importa que la función no esté definida en 2?

**Respuesta**

Se factoriza: (x − 2)(x + 2)/(x − 2) = x + 2 para x distinto de 2. Al acercarse x a 2, el valor se acerca a 4. No importa que la función no esté definida en 2, porque el límite solo mira los puntos cercanos. Verificación numérica: con x = 2,001 el cociente vale 4,001 y con x = 1,999 vale 3,999.

### Pregunta 5

La función vale 1 si x < 0 y vale 2 si x ≥ 0. ¿Es continua en 0? ¿Qué tipo de discontinuidad tiene?

**Respuesta**

No es continua. Por la izquierda el límite es 1 y por la derecha es 2, así que el límite bilateral no existe. Es una discontinuidad de salto. En una discontinuidad evitable el límite existiría pero no coincidiría con el valor, y en una infinita la función crecería sin cota.

### Pregunta 6

Deriva f(x) = sen(x²) y evalúa la derivada en x = 1.

**Respuesta**

Por la regla de la cadena, la derivada es cos(x²) multiplicada por la derivada de la función interna, 2x. Queda 2x·cos(x²). En x = 1 vale 2·cos(1), aproximadamente 1,0806. Una diferencia finita con paso muy pequeño da 1,0806046, lo que confirma el resultado.

### Pregunta 7

En la circunferencia x² + y² = 25, halla la pendiente de la tangente en el punto (3, 4) con derivación implícita.

**Respuesta**

Se deriva ambos lados respecto de x: 2x + 2y·y' = 0, de donde y' = −x/y. En (3, 4) la pendiente es −3/4. Es coherente con la geometría: el radio hacia (3, 4) tiene pendiente 4/3, y la tangente es perpendicular, con pendiente opuesta e inversa, −3/4.

### Pregunta 8

Clasifica los puntos críticos de f(x) = x³ − 6x² + 9x y da sus valores.

**Respuesta**

f'(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3), luego los puntos críticos son x = 1 y x = 3. La segunda derivada es f''(x) = 6x − 12. En x = 1 vale −6, negativa, así que es un máximo local con f(1) = 4. En x = 3 vale 6, positiva, así que es un mínimo local con f(3) = 0. En x = 2 la segunda derivada se anula y cambia de signo: punto de inflexión.

### Pregunta 9

Con una lámina cuadrada de 12 cm se recortan cuadrados de lado x en las esquinas para hacer una caja sin tapa. ¿Qué x da el mayor volumen y cuánto vale?

**Respuesta**

El volumen es V(x) = x(12 − 2x)². Su derivada es (12 − 2x)(12 − 6x), que se anula en x = 6 y en x = 2. El valor x = 6 es el borde y da volumen cero. En x = 2 el volumen es 2·8² = 128 centímetros cúbicos. Comprobación: V(1) = 100 y V(3) = 108, ambos menores que 128.

### Pregunta 10

Calcula con el teorema fundamental la integral de x² entre 0 y 1 y compárala con una suma de Riemann de cien rectángulos por la izquierda.

**Respuesta**

Una antiderivada de x² es x³/3. Se evalúa: 1/3 − 0 = 1/3, aproximadamente 0,3333. La suma de Riemann por la izquierda con n = 100 da 0,32835, algo menor porque la función es creciente. Por la derecha daría 0,33835. El valor exacto queda entre ambas, y la diferencia entre las dos es 1/100.

### Pregunta 11

¿Converge la serie 1 + 1/2 + 1/4 + 1/8 + …? ¿Y la serie armónica 1 + 1/2 + 1/3 + …?

**Respuesta**

La primera es geométrica con primer término 1 y razón 1/2, y converge a 1/(1 − 1/2) = 2. La armónica no converge, aunque sus términos tienden a cero: diverge muy lentamente. Tras mil términos suma aproximadamente 7,49 y sigue creciendo sin cota. Que los términos tiendan a cero es necesario pero no suficiente.

### Pregunta 12

Aproxima e^0,5 con el polinomio de Taylor de grado 3 en torno a 0 y estima el error.

**Respuesta**

El polinomio es 1 + x + x²/2 + x³/6. En x = 0,5 da 1 + 0,5 + 0,125 + 0,0208333 = 1,6458333. El valor real es 1,6487213, así que el error es cercano a 0,0029. Con el término de grado 4 se llega a 1,6484375, y el error baja a unas tres diezmilésimas.

### Pregunta 13

Calcula el gradiente de f(x, y) = x² + 3xy + y² en (1, 2) y el determinante del hessiano. ¿Qué tipo de punto crítico sería el origen?

**Respuesta**

fx = 2x + 3y = 8 y fy = 3x + 2y = 7, así que el gradiente es (8, 7). El hessiano tiene filas (2, 3) y (3, 2), constante, con determinante 2·2 − 3·3 = −5. Al ser negativo, el único punto crítico, el origen, es un punto de silla, no un mínimo ni un máximo.

### Pregunta 14

¿Verdadero o falso? «Si f'(c) = 0, entonces f tiene un máximo o un mínimo en c». Da un ejemplo.

**Respuesta**

Falso. La función f(x) = x³ tiene f'(0) = 0, pero en el origen no hay máximo ni mínimo: la función sigue creciendo a ambos lados. Para clasificar un punto crítico hay que mirar el cambio de signo de la primera derivada o el signo de la segunda, y recordar que si la segunda vale cero el criterio no decide.

<!-- pie:inicio -->
---

<div align="center">

**[← B02 Álgebra elemental](../B02/README.md) · [↩ Volver a la guía del bloque B03](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B04 Álgebra lineal →](../B04/README.md)**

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
