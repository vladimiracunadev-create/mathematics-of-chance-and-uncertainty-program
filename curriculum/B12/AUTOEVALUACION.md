<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B12

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2542 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2542-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B11 Conteo básico](../B11/README.md) · [↩ Volver a la guía del bloque B12](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B13 Cobertura combinatoria →](../B13/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B12](../../assets/diagramas/paginas/curriculum_b12_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

En un grupo de 40 personas, 25 hablan inglés, 18 hablan francés y 9 hablan ambos idiomas. ¿Cuántas no hablan ninguno?

**Respuesta**: Hablan alguno 25 + 18 - 9 = 34, porque las 9 que hablan ambos se contaron dos veces al sumar. No hablan ninguno 40 - 34 = 6. Es la inclusión-exclusión con dos conjuntos.

### Pregunta 2

¿Cuántos enteros del 1 al 100 no son divisibles por 2, 3 ni 5?

**Respuesta**: Por inclusión-exclusión, 100 - (50 + 33 + 20) + (16 + 10 + 6) - 3 = 26. Verificación: `sum(1 for i in range(1,101) if all(i%p for p in (2,3,5)))` da 26.

### Pregunta 3

Entre 13 personas, ¿por qué dos al menos cumplen años el mismo mes? ¿Se puede asegurar lo mismo con 12?

**Respuesta**: Hay 12 meses (cajas) y 13 personas (objetos), así que alguna caja tiene dos por el principio del palomar. Con 12 personas no se puede asegurar: cada una podría haber nacido en un mes distinto.

### Pregunta 4

Cinco enteros cualesquiera, ¿tienen siempre dos con el mismo resto al dividir entre 4?

**Respuesta**: Sí. Los restos posibles son 0, 1, 2 y 3, es decir, cuatro cajas, y hay cinco objetos. Alguna caja recibe al menos dos números.

### Pregunta 5

Calcula el número de derangements de 4 elementos y la probabilidad de que una permutación al azar de 4 elementos no deje a nadie en su sitio.

**Respuesta**: D(4) = 24 - 24 + 12 - 4 + 1 = 9. La probabilidad es 9/24 = 0,375. Verificación con código: los primeros valores 0, 1, 2, 9, 44 salen de la fórmula con factoriales. La proporción 0,375 ya está cerca de 1/e, que vale 0,3679.

### Pregunta 6

¿Cuántas funciones sobreyectivas hay de un conjunto de 5 elementos a uno de 3?

**Respuesta**: Por inclusión-exclusión, 3^5 - 3·2^5 + 3·1^5 = 243 - 96 + 3 = 150. Coincide con S(5,3)·3! = 25·6 = 150 (verificado con código).

### Pregunta 7

Calcula S(5,3) con la recurrencia, sabiendo que S(4,2) = 7 y S(4,3) = 6, y deduce el número de Bell B(5) sabiendo que S(5,1)=1, S(5,2)=15, S(5,4)=10 y S(5,5)=1.

**Respuesta**: S(5,3) = 3·S(4,3) + S(4,2) = 3·6 + 7 = 25. B(5) = 1 + 15 + 25 + 10 + 1 = 52. El objeto nuevo o forma un grupo solo (S(4,2)) o se une a uno de los 3 grupos existentes (3·S(4,3)).

### Pregunta 8

¿Cuántas particiones tiene el entero 10? ¿Cuántas con todos los sumandos distintos y cuántas con todos impares?

**Respuesta**: 42 en total, 10 con sumandos distintos y 10 con sumandos impares. Que las dos últimas cantidades coincidan es un resultado clásico de Euler; la enumeración con código lo confirma.

### Pregunta 9

¿Cuántos números de Catalan hay para n = 5 y qué cuentan en términos de paréntesis?

**Respuesta**: C(5) = C(10,5)/6 = 252/6 = 42. Cuenta las maneras de escribir 5 pares de paréntesis bien emparejados. Con n = 4 son 14 y con n = 3 son 5; una enumeración de caminos de Dyck confirma 14 y 42.

### Pregunta 10

Cuenta los collares de 4 cuentas con 2 colores, donde dos collares son iguales si uno es una rotación del otro.

**Respuesta**: Hay 16 coloraciones. Las rotaciones de 0, 90, 180 y 270 grados dejan fijas 16, 2, 4 y 2. Por Burnside, (16 + 2 + 4 + 2)/4 = 6. Un recuento directo por enumeración da 6.

### Pregunta 11

Cuenta los collares de 6 cuentas con 3 colores bajo rotaciones.

**Respuesta**: Una rotación de i posiciones deja fijas 3^mcd(i,6) coloraciones: 729, 3, 9, 27, 9 y 3. La suma es 780 y 780/6 = 130. Una enumeración por fuerza bruta de las 729 coloraciones también da 130.

### Pregunta 12

Si al aplicar Burnside obtienes un resultado que no es entero, ¿qué te dice eso?

**Respuesta**: Que hay un error: el número de órbitas siempre es un entero. Causas típicas: olvidar la identidad, olvidar alguna simetría o contar mal los puntos fijos de una de ellas.

### Pregunta 13

Plantea una función generadora para pagar 10 unidades con monedas de 1, 2 y 5 y di cuántas maneras hay.

**Respuesta**: Se multiplican las series de cada moneda (todas las potencias de x, las pares y los múltiplos de 5) y se lee el coeficiente de x^10. Da 10 maneras. El cálculo incremental con código devuelve los coeficientes 1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 10.

### Pregunta 14

Demuestra por doble conteo que la suma de k·C(n,k), con k de 0 a n, vale n·2^(n-1), y comprueba con n = 6.

**Respuesta**: Cuenta pares (comité, presidente del comité). Eligiendo primero el tamaño k del comité y luego al presidente entre sus miembros hay k·C(n,k) pares por tamaño. Eligiendo primero al presidente (n maneras) y luego a cualquier subconjunto de los otros n-1, hay n·2^(n-1). Para n = 6 ambos valen 192.

### Pregunta 15

¿Qué promete la aproximación de Stirling n! ≈ raíz(2πn)·(n/e)^n? Compruébalo con n = 20.

**Respuesta**: Promete que el cociente entre n! y la aproximación se acerca a 1 cuando n crece; no promete que la diferencia absoluta sea pequeña. Para n = 20, 20! = 2.432.902.008.176.640.000 y la aproximación da unos 2,4228·10^18, un cociente de 0,9958, es decir, error relativo menor del uno por ciento aunque la diferencia absoluta es enorme.

<!-- pie:inicio -->
---

<div align="center">

**[← B11 Conteo básico](../B11/README.md) · [↩ Volver a la guía del bloque B12](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B13 Cobertura combinatoria →](../B13/README.md)**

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
