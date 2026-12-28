<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B34

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1052 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1052-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B33 Simulación](../B33/README.md) · [↩ Volver a la guía del bloque B34](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B35 Información y problemas inversos →](../B35/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B34](../../assets/diagramas/paginas/curriculum_b34_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Todas las situaciones son ficticias. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Una lotería da cien euros con probabilidad un medio y nada con probabilidad un medio. Con utilidad raíz cuadrada, ¿cuáles son la utilidad esperada, el equivalente cierto y la prima de riesgo?

**Respuesta**: la utilidad esperada es 0,5·10 + 0,5·0 = 5. El equivalente cierto cumple raíz de x igual a 5, así que x vale 25. El valor esperado es 50, y la prima de riesgo es 50 − 25 = 25. Verificación: `(0.5*10)**2` da 25.0.

### Pregunta 2

¿Por qué una persona con utilidad cóncava prefiere cuarenta euros seguros a la lotería de la pregunta 1, aunque su valor esperado sea mayor?

**Respuesta**: porque lo que promedia es la utilidad, no el dinero. La utilidad de cuarenta es raíz de 40, que vale 6,32, y supera a la utilidad esperada de la lotería, que es 5. La concavidad hace que perder lo que se pone en juego pese más que lo que se podría ganar. Verificación: `40**0.5` da 6.3245.

### Pregunta 3

Con riqueza de cien euros y utilidad logarítmica, una apuesta lleva a 150 o a 50 con igual probabilidad. Calcula el equivalente cierto.

**Respuesta**: la utilidad esperada es 0,5·ln 150 + 0,5·ln 50, que vale 4,4613. El equivalente cierto es la exponencial de ese número, 86,60. El valor esperado es 100, así que la prima de riesgo es 13,40. Verificación: `exp(0.5*log(150)+0.5*log(50))` da 86.6025.

### Pregunta 4

En la matriz del ejemplo dos (local pequeño 40, 60, 60; mediano 10, 80, 100; grande −30, 50, 150), ¿qué elige el criterio maximin?

**Respuesta**: los peores resultados son 40, 10 y −30. El mayor de ellos es 40, que corresponde al local pequeño. Este criterio no usa las probabilidades y elige la opción más prudente.

### Pregunta 5

Con las probabilidades 0,3, 0,5 y 0,2 para demanda baja, media y alta, calcula el valor esperado de cada local y di cuál elige la regla del promedio.

**Respuesta**: pequeño, 0,3·40 + 0,5·60 + 0,2·60 = 54; mediano, 0,3·10 + 0,5·80 + 0,2·100 = 63; grande, 0,3·(−30) + 0,5·50 + 0,2·150 = 46. Elige el mediano, con 63. Verificación: 54, 63 y 46 con una suma ponderada en Python.

### Pregunta 6

Construye la tabla de regrets de esa matriz y halla la acción de arrepentimiento máximo mínimo.

**Respuesta**: los mejores resultados por columna son 40, 80 y 150. Los regrets son: pequeño, 0, 20 y 90; mediano, 30, 0 y 50; grande, 70, 30 y 0. Los máximos por fila son 90, 50 y 70, y el menor es 50, del local mediano. Observa que aquí maximin y arrepentimiento máximo no coinciden.

### Pregunta 7

Calcula el valor esperado de información perfecta para ese problema y explica qué significa.

**Respuesta**: con información perfecta se obtiene 40, 80 o 150 según el estado, y su valor esperado es 0,3·40 + 0,5·80 + 0,2·150 = 82. Sin información, lo mejor es 63. El EVPI es 82 − 63 = 19. Significa que ninguna información, por buena que sea, debería costar más de 19 (mil euros). Coincide con el arrepentimiento esperado del local mediano.

### Pregunta 8

Un lanzamiento ficticio gana 100 con probabilidad 0,4 y pierde 60 con probabilidad 0,6. Una prueba da positivo con probabilidad 0,8 si el estado es favorable y con 0,3 si no lo es. ¿Cuál es la probabilidad de positivo y la de estado favorable dado un positivo?

**Respuesta**: la probabilidad de positivo es 0,8·0,4 + 0,3·0,6 = 0,50. Por Bayes, la probabilidad de estado favorable dado un positivo es 0,32 entre 0,50, es decir, 0,64. Sin prueba, el valor esperado de lanzar es 0,4·100 − 0,6·60 = 4.

### Pregunta 9

Con los datos de la pregunta 8, calcula el valor de la prueba (EVSI) y compáralo con el de información perfecta.

**Respuesta**: con positivo, lanzar da 0,64·100 − 0,36·60 = 42,4. Con negativo la probabilidad favorable es 0,08 entre 0,5, o sea 0,16, y lanzar daría −34,4, así que no se lanza y se obtiene 0. El valor con prueba es 0,5·42,4 + 0,5·0 = 21,2. Sin prueba era 4, luego el valor de la prueba es 17,2. La información perfecta valdría 0,4·100 = 40. La prueba aporta 17,2, menos que 40, como debe ser.

### Pregunta 10

En una jugada con probabilidad 0,55 de ganar y pago uno a uno, ¿qué fracción maximiza el crecimiento logarítmico? ¿Qué ocurre al duplicarla?

**Respuesta**: la fracción óptima es 0,55 − 0,45 = 0,10, con un crecimiento de 0,005008 por jugada. Con el doble, 0,20, el crecimiento es −0,000138: se anula e incluso se vuelve ligeramente negativo. Verificación: `0.55*log(1.2)+0.45*log(0.8)` da −0.000138. La lección es que pasarse de la fracción óptima cuesta mucho más que quedarse corto.

### Pregunta 11

Un juego de una ficha por ronda con probabilidad 0,5 de ganar empieza con 10 fichas y busca llegar a 40. ¿Cuál es la probabilidad de ruina? ¿Y si la probabilidad de ganar fuera 0,48 con meta 20?

**Respuesta**: con 0,5 la probabilidad de ruina es 1 − 10/40 = 0,75. Con 0,48 y meta 20, la fórmula del jugador arruinado da 0,690. Una ventaja ligeramente negativa por ronda eleva mucho la ruina, porque es un estado absorbente.

### Pregunta 12

Dos negocios fallan cada uno con probabilidad 0,1. ¿Cuál es la probabilidad de que fallen ambos si son independientes? ¿Y si dependen por completo?

**Respuesta**: con independencia, 0,1·0,1 = 0,01. Con dependencia total, ambos fallan juntos con probabilidad 0,1, diez veces más. Suponer independencia sin comprobarla subestima el riesgo de ruina.

### Pregunta 13

Una tienda pierde 3 por cada unidad faltante y 1 por cada unidad sobrante. La demanda es 10, 20, 30, 40 y 50 con probabilidades 0,1, 0,2, 0,4, 0,2 y 0,1. ¿Cuánto conviene pedir?

**Respuesta**: la razón crítica es 3/(3+1) = 0,75. Las probabilidades acumuladas son 0,1, 0,3, 0,7, 0,9 y 1,0. La menor cantidad con acumulada de al menos 0,75 es 40. La pérdida esperada de pedir 40 es 14, menor que la de pedir 30, que es 16, aunque la demanda media sea 30.

### Pregunta 14

Un proyecto cuesta 100 y valdrá 130 o 80 con igual probabilidad. ¿Qué es mejor, invertir hoy o esperar a conocer su valor, si solo se invierte con 130?

**Respuesta**: invertir hoy da una ganancia esperada de 0,5·130 + 0,5·80 − 100 = 5. Esperar da 0,5·(130 − 100) = 15, porque se evita invertir cuando vale 80. Con descuento del diez por ciento, 15 equivale a unos 13,64 hoy, que sigue superando a 5. Esperar vale algo porque la información de mañana cambia la decisión.

<!-- pie:inicio -->
---

<div align="center">

**[← B33 Simulación](../B33/README.md) · [↩ Volver a la guía del bloque B34](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B35 Información y problemas inversos →](../B35/README.md)**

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
