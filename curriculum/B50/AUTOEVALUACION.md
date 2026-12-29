<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B50

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1535 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1535-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B49 Casinos digitales](../B49/README.md) · [↩ Volver a la guía del bloque B50](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B51 Hípica: estructura →](../B51/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B50](../../assets/diagramas/paginas/curriculum_b50_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Todos los casos son ficticios y las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Un casino ficticio recibe 50.000.000 en apuestas y devuelve el 95,5 % en premios. ¿Cuáles son sus ingresos brutos de juego y su margen sobre apuestas?

**Respuesta**: los premios son 47.750.000 y los ingresos brutos son la diferencia, 2.250.000. El margen sobre apuestas es 2.250.000 entre 50.000.000, es decir, 4,5 %. Verificación: `50_000_000 * (1 - 0.955)` da 2250000.0.

### Pregunta 2

Con el caso anterior, supón un gravamen del 15 % sobre los ingresos brutos, costos operativos de 900.000 y mercadeo de 450.000. Calcula el resultado neto y exprésalo como porcentaje de los ingresos brutos y de las apuestas.

**Respuesta**: el gravamen es 337.500 y los costos suman 1.350.000. Neto: 2.250.000 − 337.500 − 1.350.000 = 562.500. Sobre ingresos brutos es 25 % y sobre apuestas es 1,125 %. La tasa del 15 % es un supuesto de práctica, no un dato real. Verificación: 562500 / 2250000 = 0,25 y 562500 / 50000000 = 0,01125.

### Pregunta 3

Explica la diferencia entre ventaja teórica y hold. ¿Cuál es un parámetro fijo y cuál una variable aleatoria?

**Respuesta**: la ventaja teórica la determinan las reglas del juego y es un número fijo (si el RTP es 96 %, es 4 %). El hold es lo que la casa retuvo en un periodo concreto y cambia de un periodo a otro porque depende del azar. Es el mismo contraste que entre la probabilidad de cara de una moneda y la proporción de caras en diez lanzamientos.

### Pregunta 4

Un juego paga 0 con probabilidad 0,8074, 2 con 0,15, 10 con 0,04 y 100 con 0,0026 por cada unidad apostada. ¿Cuál es el retorno al jugador y cuántos ingresos brutos se esperan con 100.000 apuestas de una unidad?

**Respuesta**: el retorno es 0·0,8074 + 2·0,15 + 10·0,04 + 100·0,0026 = 0,3 + 0,4 + 0,26 = 0,96. La ventaja es 0,04, así que se esperan 100.000 · 0,04 = 4.000. Verificación: la suma ponderada da 0.96 en Python.

### Pregunta 5

En el mismo juego la desviación de una apuesta es 5,448. ¿Cuál es la desviación de 100.000 apuestas independientes y cuántas desviaciones separan un hold observado de 3,1 % del esperado?

**Respuesta**: la desviación de la suma es 5,448 · √100.000 ≈ 1.722,7. Un hold del 3,1 % son 3.100 de ingresos brutos, que difieren en 900 de los 4.000 esperados. 900 / 1.722,7 ≈ 0,52 desviaciones: una diferencia normal que no justifica alarma. Verificación: el cálculo en Python da −0,522.

### Pregunta 6

¿Por qué la desviación relativa baja cuando aumenta el número de apuestas independientes?

**Respuesta**: porque el valor esperado total crece como n, mientras que la desviación total crece como la raíz de n. La razón entre ambas es proporcional a 1/√n. Con 1.000 apuestas del juego anterior esa razón es 172,3 / 40 ≈ 4,3; con 1.000.000 es 5.447,8 / 40.000 ≈ 0,14. El resultado exige independencia: si las apuestas se mueven juntas, el efecto se debilita.

### Pregunta 7

En una simulación de 200 meses con 100.000 apuestas cada uno, cinco salieron en pérdida. ¿Qué comparación sugiere con la aproximación normal y qué lección se saca?

**Respuesta**: cinco de 200 es 2,5 %, mientras que la normal da unos 1,01 % de probabilidad de pérdida. La normal subestima la pérdida porque los premios altos hacen la distribución asimétrica y con cola gruesa. La lección es usar simulación o escenarios explícitos cuando hay premios altos y poco frecuentes. Verificación: la semilla 7 con ese código da 5 meses negativos.

### Pregunta 8

Un jackpot progresivo ficticio tiene saldo inicial de 400.000, recibe 200.000 de contribuciones y paga un premio de 150.000. ¿Cuál es el saldo final y cómo debe tratarse?

**Respuesta**: 400.000 + 200.000 − 150.000 = 450.000. Debe tratarse como pasivo: es dinero prometido a futuros ganadores, no una ganancia. Si la casa lo gastara como ingreso, quedaría sin fondos cuando alguien lo gane.

### Pregunta 9

Un premio de 1.000.000 se pagará en veinte cuotas iguales. ¿Cuánto sale de caja el primer mes y cuánto se reconoce por devengo?

**Respuesta**: cada cuota es 1.000.000 / 20 = 50.000, y eso es lo que sale de caja. El devengo reconoce el premio completo, 1.000.000, el día en que se gana. Mirar solo la caja haría parecer la deuda veinte veces más pequeña. La regla exacta de reconocimiento depende de la norma aplicable, que debe verificarse.

### Pregunta 10

Cinco juegos aportan 40, 25, 15, 10 y 10 % de los ingresos. Calcula el índice HHI y el número efectivo de juegos.

**Respuesta**: HHI = 1.600 + 625 + 225 + 100 + 100 = 2.650. El número efectivo es 10.000 / 2.650 ≈ 3,77. Aunque haya cinco juegos, el riesgo se comporta como si hubiera casi cuatro iguales. Verificación: `sum(c*c for c in [40,25,15,10,10])` da 2650.

### Pregunta 11

Dos juegos tienen desviación de 1.000 cada uno. ¿Cuál es la desviación de la suma si su correlación es 0, 0,5 y 1?

**Respuesta**: la fórmula es raíz de (1.000² + 1.000² + 2·r·1.000·1.000). Con r = 0 da 1.414,2; con 0,5 da 1.732,1; con 1 da 2.000. A más correlación, menos ahorro de riesgo; con correlación 1 no hay ninguno.

### Pregunta 12

Un régimen ficticio cobra el 10 % sobre las apuestas y otro el 20 % sobre los ingresos brutos. Con un hold del 4 %, ¿cuál es más pesado para el operador?

**Respuesta**: el primero equivale a 10 / 4 = 250 % de los ingresos brutos, y el segundo a 20 %. Parece que el 10 % es menor, pero la base cambia el resultado. Ninguna de estas tasas es real: el ejercicio enseña a llevar todo a una misma base antes de comparar.

### Pregunta 13

Seis meses ficticios de ingresos brutos (en millones) son 2,10; 2,35; 1,90; 2,60; 2,20 y 2,45. Calcula la media, la desviación y el coeficiente de variación, y comenta cuánto fiarte.

**Respuesta**: la media es 2,267, la desviación muestral es 0,252 y el coeficiente de variación es 0,111, es decir, 11,1 %. Con solo seis datos la estimación de volatilidad es muy incierta y no garantiza lo que vendrá. Verificación: `stdev` de la lista da 0.2523.

### Pregunta 14

Explica por qué un negocio rentable puede tener un problema de liquidez.

**Respuesta**: la rentabilidad es un resultado contable; la liquidez es disponer de efectivo en la fecha de pago. Si una obligación grande, como un premio, vence antes de que haya caja libre, el negocio falla en pagar aunque sea rentable. Para detectarlo se arma un calendario de entradas y salidas y se mide la brecha acumulada.

### Pregunta 15

¿Qué es una prueba de estrés y por qué no es un pronóstico?

**Respuesta**: es un ejercicio que fuerza un escenario adverso y plausible para ver si los recursos bastan. No es un pronóstico porque no dice cuán probable es el escenario, sino qué pasaría si ocurriera. Su valor está en revelar debilidades, como una reserva calculada solo con el promedio.

### Pregunta 16

¿Qué límites tiene el modelo de este bloque y qué debe verificarse con fuente primaria?

**Respuesta**: supone probabilidades de juego correctas, independencia entre apuestas y definiciones contables dadas, y no recoge fallos de software, fraude ni cambios de comportamiento. Además, toda tasa, base, definición de ingreso, norma o cifra de premios depende de la jurisdicción y de la fecha, y debe verificarse en la fuente primaria vigente. El modelo tampoco puede predecir sorteos genuinamente aleatorios.

<!-- pie:inicio -->
---

<div align="center">

**[← B49 Casinos digitales](../B49/README.md) · [↩ Volver a la guía del bloque B50](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B51 Hípica: estructura →](../B51/README.md)**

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
