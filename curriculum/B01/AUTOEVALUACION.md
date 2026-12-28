<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B01

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1203 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1203-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**⛔ primer bloque · [↩ Volver a la guía del bloque B01](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B02 Álgebra elemental →](../B02/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B01](../../assets/diagramas/paginas/curriculum_b01_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Divide menos diecisiete entre cinco con la división euclídea. ¿Cuáles son el cociente y el resto?

**Respuesta**: el cociente es menos cuatro y el resto es tres. La regla exige un resto entre cero y el valor absoluto del divisor menos uno. Se comprueba: cinco por menos cuatro es menos veinte, y menos veinte más tres es menos diecisiete. Verificación: `divmod(-17, 5)` devuelve `(-4, 3)`.

### Pregunta 2

Calcula el máximo común divisor de 252 y 198 con el algoritmo de Euclides y simplifica 198/252.

**Respuesta**: 252 = 1·198 + 54; 198 = 3·54 + 36; 54 = 1·36 + 18; 36 = 2·18 + 0. El último resto no nulo es 18. Al dividir numerador y denominador entre 18, 198/252 queda 11/14. Verificación: `gcd(252, 198)` da 18 y `Fraction(198, 252)` da 11/14.

### Pregunta 3

¿Por qué sumar tres cuartos y cinco sextos como 8/10 es un error? ¿Cuál es el resultado correcto?

**Respuesta**: porque los trozos son de distinto tamaño y no se pueden contar juntos hasta tener un denominador común; además, 8/10 es menor que cada sumando uno de los cuales ya vale 5/6, y una suma de positivos no puede ser menor que un sumando. Con denominador 12: 9/12 + 10/12 = 19/12. Verificación: `Fraction(3,4) + Fraction(5,6)` da 19/12.

### Pregunta 4

¿Qué es mayor, 0,9 o 0,12? ¿Y 7/8 o 5/6?

**Respuesta**: 0,9 es mayor, porque equivale a 0,90 y noventa centésimas superan a doce. Para 7/8 y 5/6, el producto cruzado da 7·6 = 42 y 5·8 = 40, de modo que 7/8 es mayor. En decimales son 0,875 y 0,8333.

### Pregunta 5

Un grupo tiene 9 personas que estudian y 6 que trabajan. Escribe la razón estudian a trabajan y la razón estudian a total. ¿Qué tipo de razón es cada una?

**Respuesta**: la primera es 9:6, que simplificada es 3:2, y es una razón parte-parte. La segunda es 9:15, que simplificada es 3:5, y es una razón parte-todo. La diferencia está en qué se pone en el denominador: otra parte o el total.

### Pregunta 6

Seis operarios terminan un trabajo en ocho días. ¿Cuántos días necesitarán cuatro operarios, suponiendo el mismo ritmo? Comprueba por un segundo camino.

**Respuesta**: la relación es inversa. El trabajo total es 6·8 = 48 operarios-día, y 48/4 = 12 días. Segundo camino: cuatro es dos tercios de seis, así que el tiempo se multiplica por tres medios: 8·3/2 = 12. Supone que el ritmo es el mismo y que no se estorban.

### Pregunta 7

Un precio de 100 sube un 20 % y luego baja un 20 %. ¿Cuál es el precio final y qué cambio porcentual total representa?

**Respuesta**: los factores son 1,2 y 0,8, y 100·1,2·0,8 = 96. El cambio total es una bajada del 4 %, porque el factor conjunto es 0,96. Los porcentajes sucesivos no se suman: se multiplican los factores. Verificación: `1.2*0.8` da 0.96.

### Pregunta 8

Un indicador pasa del 10 % al 15 %. Describe el cambio de dos maneras distintas y explica la diferencia.

**Respuesta**: en términos absolutos es una subida de cinco puntos porcentuales. En términos relativos es un aumento del cincuenta por ciento, porque 15 es una vez y media 10. Son afirmaciones distintas y ambas correctas; un titular debe decir cuál usa.

### Pregunta 9

Evalúa 8 − 2 · 3² y compáralo con (8 − 2) · 3². ¿Qué enseña la diferencia?

**Respuesta**: en la primera, el cuadrado va primero: 3² = 9, luego 2·9 = 18 y por último 8 − 18 = −10. En la segunda, el paréntesis fuerza 6·9 = 54. Un solo paréntesis cambia el resultado, así que ante la duda conviene escribirlo. Verificación: Python da −10 y 54.

### Pregunta 10

Convierte 90 km/h a metros por segundo cancelando unidades, y comprueba que el resultado es plausible.

**Respuesta**: 90 km/h · 1000 m/km · 1 h/3600 s = 90000/3600 = 25 m/s. Plausibilidad: en 10 segundos recorre 250 metros, un cuarto de kilómetro, coherente con unos 90 km en una hora. Camino inverso: 25 · 3,6 = 90.

### Pregunta 11

Escribe 0,000045 en notación científica y multiplícalo por 2·10⁷.

**Respuesta**: 0,000045 = 4,5·10⁻⁵. El producto es (4,5·2)·10^(−5+7) = 9·10² = 900. Verificación en Python: `0.000045 * 2e7` da 900.0.

### Pregunta 12

¿Por qué en Python la suma de 0,1 y 0,2 no da exactamente 0,3? ¿Cómo se evita el problema?

**Respuesta**: porque 0,1 y 0,2 no tienen representación binaria finita y el ordenador guarda aproximaciones; el resultado es 0,30000000000000004 y la comparación con 0,3 es falsa. No es un fallo, sino una aproximación con regla fija. Se evita con fracciones exactas (1/10 + 2/10 = 3/10) o comparando con una tolerancia.

### Pregunta 13

Una tienda vende 400 g a 3,60 y 600 g a 5,40. ¿Cuál sale más barato por kilo?

**Respuesta**: ninguno: ambos cuestan 9 por kilo, porque 3,60/0,4 = 9 y 5,40/0,6 = 9. Comparar tasas por unidad evita que el tamaño del envase engañe. Son datos ficticios de ejercicio.

### Pregunta 14

Calcula mentalmente el 15 % de 240 y explica el atajo.

**Respuesta**: el 10 % de 240 es 24, la mitad de eso es 12 y 24 + 12 = 36. Se confirma con el cálculo exacto 0,15·240 = 36. Además, el resultado es plausible: es menos de la cuarta parte de 240 y algo más del 10 %.

### Pregunta 15

¿Por qué `round(2.675, 2)` da 2,67 en Python y no 2,68?

**Respuesta**: porque 2,675 se guarda como un valor binario ligeramente inferior, 2,67499999999999982…, y al redondear a dos decimales queda en 2,67. Es una consecuencia de la coma flotante, no de la regla de redondeo. Conviene declarar con qué herramienta y convención se redondea.

<!-- pie:inicio -->
---

<div align="center">

**⛔ primer bloque · [↩ Volver a la guía del bloque B01](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B02 Álgebra elemental →](../B02/README.md)**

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
