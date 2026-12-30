<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B37

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2092 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2092-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B36 Orígenes históricos](../B36/README.md) · [↩ Volver a la guía del bloque B37](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B38 Matemáticos de casinos →](../B38/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B37](../../assets/diagramas/paginas/curriculum_b37_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Todas las cifras pertenecen a loterías y grupos ficticios y se comprobaron con Python. Los casos reales deben verificarse con fuente primaria y vigencia.

### Pregunta 1

¿Cuántos boletos distintos tiene una lotería ficticia de seis números entre cuarenta y cuánto costaría cubrirlos todos a 2 unidades cada uno?

**Respuesta**: hay $C(40,6) = 3.838.380$ boletos. Cubrirlos todos costaría 3.838.380 por 2, es decir, 7.676.760 unidades. Verificación: `comb(40, 6)` devuelve 3838380.

### Pregunta 2

En esa lotería, ¿cuál es la probabilidad de acertar exactamente tres números?

**Respuesta**: los casos favorables son $C(6,3) \cdot C(34,3) = 20 \cdot 5.984 = 119.680$. Se dividen entre 3.838.380 y resulta 0,03118, un 3,1 por ciento. Verificación: `comb(6,3)*comb(34,3)/comb(40,6)`.

### Pregunta 3

Con los premios ficticios de 5, 100 y 3.000 por acertar 3, 4 y 5 números, ¿cuál es el valor esperado por boleto sin contar el premio mayor?

**Respuesta**: 0,03118 por 5 da 0,1559; 0,002192 por 100 da 0,2192; 0,0000531 por 3.000 da 0,1594. La suma es 0,5346. Es bastante menor que el precio de 2, y por eso una lotería normal retiene una parte de lo recaudado.

### Pregunta 4

Si un reparto extraordinario ficticio añade 2.500.000 entre un millón de boletos, ¿cuánto vale el valor esperado? ¿Y con dos millones?

**Respuesta**: el extra es 2.500.000 entre $S$. Con un millón es 2,5 y el valor esperado es 3,03. Con dos millones es 1,25 y resulta 1,78. La ventaja depende de cuánta gente compra. Es un ejercicio de cálculo, no una recomendación.

### Pregunta 5

¿Cuántos boletos hacen que desaparezca la ventaja del ejemplo anterior?

**Respuesta**: se resuelve 2.500.000 entre $S$ igual a $2 - 0{,}5346$, lo que da $S \approx 1.705.989$. Con más boletos, el valor esperado cae por debajo del precio. Verificación: `2_500_000 / (2 - 0.534574)`.

### Pregunta 6

Un grupo ficticio cobra 130.000 en premios y gasta 100.000 en boletos. Con un impuesto hipotético del 20 por ciento sobre los premios, ¿cuál es el beneficio y qué porcentaje es de lo gastado?

**Respuesta**: 130.000 por 0,8 son 104.000, y 104.000 menos 100.000 deja 4.000, un 4 por ciento de lo gastado. Si el impuesto hipotético fuera del 25 por ciento, quedarían 97.500 y habría una pérdida de 2.500. Depende de un supuesto que debe verificarse.

### Pregunta 7

Explica la diferencia entre premio bruto, premio neto, beneficio y ganancia por hora.

**Respuesta**: el bruto es lo cobrado antes de descontar nada. El neto es lo que queda tras los impuestos o retenciones aplicables. El beneficio resta además todo lo gastado, empezando por los boletos. La ganancia por hora divide el beneficio entre el tiempo dedicado. Un titular suele dar el bruto porque es el mayor.

### Pregunta 8

Cinco mil personas ficticias compran cada una diez boletos con probabilidad 0,01 de premio por boleto. ¿Cuál es la probabilidad de que una persona dada tenga al menos dos premios y cuántas personas así se esperan?

**Respuesta**: la probabilidad es 0,004266, calculada como uno menos la probabilidad de cero premios menos la de uno. Se esperan unas 21,3 personas. La probabilidad de que haya al menos una es 0,9999999995. Verificación con la suma binomial de dos a diez.

### Pregunta 9

¿Qué es el sesgo de supervivencia y cómo aparece en las historias de ganadores de lotería?

**Respuesta**: es el error de concluir mirando solo los casos que superaron un filtro. En loterías el filtro es la noticia: solo se cuenta al que gana y no a los muchos que perdieron. El cálculo de la pregunta 8 muestra que una coincidencia asombrosa es casi segura en un grupo grande, sin necesidad de método. No prueba que no lo hubiera, solo que la historia no lo demuestra.

### Pregunta 10

Un lote ficticio de 10.000 billetes tiene 500 premiados. Un dibujo visible aparece en 400 premiados y en 600 no premiados. ¿Cuál es la probabilidad de premio dado el dibujo y cuántas veces supera a la tasa base?

**Respuesta**: hay 1.000 billetes con dibujo y 400 premiados, de modo que la probabilidad es 0,40. La tasa base es 0,05, así que se multiplica por 8. Sin dibujo, 100 de 9.000 son premiados, un 1,1 por ciento. Es una dependencia que no debería existir y debe comunicarse al responsable con cifras agregadas, sin publicar un procedimiento de abuso.

### Pregunta 11

Ordena de menor a mayor peso estas fuentes: informe oficial, rumor, testimonio de un protagonista, datos primarios con reconstrucción, prensa.

**Respuesta**: rumor, prensa, testimonio, informe oficial y datos primarios con reconstrucción. Es la escalera de evidencia. Que un peldaño sea más alto no lo hace infalible: se miran también la fecha, el autor y la vigencia.

### Pregunta 12

Un cambio de formato ocurre seis meses después de un episodio llamativo. ¿Basta eso para decir que el episodio lo causó?

**Respuesta**: no. Es una coincidencia temporal. Hacen falta un documento del organizador que lo explique, la exclusión de otras causas posibles, como una caída de ventas o un cambio ya anunciado, y coherencia con el calendario. Sin eso, se afirma solo que ocurrió después.

### Pregunta 13

¿Por qué no se puede comparar sin más «mil unidades» de una época lejana con «mil unidades» de hoy?

**Respuesta**: porque la moneda, su poder adquisitivo y las normas cambian. Una cifra sin fecha, moneda y fuente es solo una frase. Para compararlas hay que explicar la conversión usada y reconocer su incertidumbre. Con un factor ficticio de 12, mil unidades antiguas serían 12.000 en unidades actuales, pero ese factor sería un supuesto.

### Pregunta 14

De 20 grupos ficticios que ensayan un plan, 3 ganan y 17 pierden. ¿Qué tasa de éxito es la honesta y qué falta por saber?

**Respuesta**: 3 entre 20 es 15 por ciento. La historia que circula es la de los 3. Falta saber cuánto ganaron y cuánto perdieron los demás, y con qué supuestos se mide el beneficio.

### Pregunta 15

¿Pueden la inteligencia artificial o la computación cuántica predecir un sorteo genuinamente aleatorio? ¿Qué sí se puede estudiar?

**Respuesta**: no pueden, porque en un sorteo genuinamente aleatorio no hay información que extraer del pasado. Lo que sí se puede estudiar son los diseños de juego, los fallos de diseño, las fuentes y los sesgos de la narración. Este programa no es un servicio de apuestas ni de predicción.

### Pregunta 16

Redacta una fila honesta de la matriz de fuentes para una afirmación que no has podido comprobar.

**Respuesta**: por ejemplo, «Afirmación: el premio fue X; fuente primaria: pendiente; fecha: pendiente; vigencia: no aplica; tipo de evidencia: testimonio; cifra verificada: no; estado: por verificar». Una fila con estado «por verificar» es mejor que una rellenada con un dato no comprobado.

<!-- pie:inicio -->
---

<div align="center">

**[← B36 Orígenes históricos](../B36/README.md) · [↩ Volver a la guía del bloque B37](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B38 Matemáticos de casinos →](../B38/README.md)**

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
