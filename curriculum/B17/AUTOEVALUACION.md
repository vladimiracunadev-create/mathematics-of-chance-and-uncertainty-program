<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B17

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1087 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1087-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B16 Probabilidad clásica](../B16/README.md) · [↩ Volver a la guía del bloque B17](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B18 Variables aleatorias →](../B18/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B17](../../assets/diagramas/paginas/curriculum_b17_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Todos los casos son ficticios. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

En un lote de 100 piezas hay 40 rojas y 60 azules; de las rojas, 10 tienen una marca. Se elige una pieza al azar y se sabe que es roja. ¿Cuál es la probabilidad de que tenga marca?

**Respuesta**: al saber que es roja, el universo se reduce a las 40 rojas, y 10 de ellas tienen marca. La probabilidad es 10/40 = 0,25. La fórmula da lo mismo: $P(\text{marca} \cap \text{roja}) = 10/100$ y $P(\text{roja}) = 40/100$, y su cociente es 0,25. Sin la información, la probabilidad de marca sería 10/100 = 0,1 en este lote. Verificación: `Fraction(10, 40)` devuelve 1/4.

### Pregunta 2

Se lanzan dos dados. ¿Cuál es la probabilidad de que la suma sea 10 o más, sabiendo que al menos un dado ha dado seis?

**Respuesta**: hay 11 resultados con algún seis. De ellos suman 10 o más cinco: (4,6), (5,6), (6,6), (6,4) y (6,5). La probabilidad es 5/11, aproximadamente 0,4545. No es 5/36, porque el universo ya no tiene 36 casos sino 11. Verificación: contar sobre las 36 parejas da 5 casos favorables y 11 posibles.

### Pregunta 3

Una condición afecta al 1 % de un grupo. Una prueba tiene sensibilidad del 90 % y especificidad del 95 %. Si una persona da positivo, ¿qué probabilidad tiene de tener la condición?

**Respuesta**: con 10.000 personas, 100 tienen la condición y 90 de ellas dan positivo; de las 9.900 sin ella, el 5 % da positivo, es decir 495. Positivos totales: 585. La probabilidad es 90/585 = 2/13, aproximadamente 0,154. No es 0,90, porque esa cifra es la probabilidad de positivo dada la condición, que es otra pregunta. Verificación: `Fraction(90, 585)` devuelve 2/13.

### Pregunta 4

¿Qué diferencia hay entre $P(A \mid B)$ y $P(B \mid A)$? Pon un ejemplo en el que sean muy distintas.

**Respuesta**: la primera es la probabilidad de A cuando se sabe B, y la segunda es la de B cuando se sabe A. Se relacionan por el teorema de Bayes y coinciden solo si $P(A)=P(B)$. Ejemplo: casi todas las personas que sufren cierta enfermedad rara presentan un síntoma frecuente, pero casi nadie con ese síntoma tiene la enfermedad. La primera probabilidad es alta y la segunda, minúscula. Confundirlas es el error más común del tema.

### Pregunta 5

Tres máquinas fabrican el 50 %, el 30 % y el 20 % de las piezas, con tasas de defecto del 1 %, el 2 % y el 5 %. Una pieza es defectuosa. ¿Con qué probabilidad vino de la tercera máquina?

**Respuesta**: la probabilidad total de defecto es 0,5·0,01 + 0,3·0,02 + 0,2·0,05 = 0,021. La posterior de la tercera máquina es 0,010/0,021 = 10/21, aproximadamente 0,476. Las de las otras dos son 5/21 (0,238) y 2/7 (0,286); las tres suman 1. Aunque la tercera máquina fabrica pocas piezas, es la más probable origen de una defectuosa porque falla mucho más. Verificación con fracciones exactas: 5/21, 2/7 y 10/21.

### Pregunta 6

Pasa a odds la probabilidad 0,2 y a probabilidad los odds 3 a 1.

**Respuesta**: los odds son $p/(1-p)$, es decir, 0,2/0,8 = 0,25, o sea 1 a 4. Para la vuelta se usa $o/(1+o)$: con $o=3$, es 3/4 = 0,75. Un error típico es decir que los odds 1 a 4 equivalen a una probabilidad de 0,25: la probabilidad es 1/5 = 0,2, porque el total de «partes» es 1 + 4 = 5.

### Pregunta 7

Con sensibilidad 0,9 y especificidad 0,95, ¿cuál es la razón de verosimilitud de un resultado positivo? Si las odds previas son 1 a 99, ¿cuáles son las posteriores y su probabilidad?

**Respuesta**: la razón es sensibilidad entre uno menos especificidad: 0,9/0,05 = 18. Las odds posteriores son (1/99)·18 = 18/99 = 2/11, y su probabilidad es (2/11)/(1+2/11) = 2/13, aproximadamente 0,154. Coincide con el cálculo por frecuencias de la pregunta 3. Verificación: `F(1,99)*18` devuelve 2/11.

### Pregunta 8

Dos pruebas independientes, con la razón de verosimilitud 18 cada una, dan positivo. Las odds previas son 1 a 99. ¿Cuál es la probabilidad final? ¿Qué hipótesis hace falta para multiplicar las dos razones?

**Respuesta**: las odds finales son (1/99)·18·18 = 324/99 = 36/11, y la probabilidad es 36/47, aproximadamente 0,766. La hipótesis es la independencia condicional: dado que se tiene o no la condición, el resultado de una prueba no debe informar sobre el de la otra. Si las dos fallan por el mismo motivo, multiplicar exagera la certeza. Verificación: 36/11 dividido entre 47/11 da 36/47 en fracciones exactas.

### Pregunta 9

En el problema de Monty Hall, ¿conviene cambiar de puerta? Explícalo sin fórmulas y di qué cambia si quien presenta abre una puerta al azar, sin saber dónde está el premio.

**Respuesta**: conviene cambiar: gana dos de cada tres veces. Al elegir, hay 1/3 de haber acertado y 2/3 de haber fallado. Si fallaste, quien presenta está obligado a abrir la única puerta vacía restante, y cambiar te da el premio. Si no sabe dónde está y abre una puerta al azar que resulta vacía, el reparto pasa a ser mitad y mitad, porque la regla ya no concentra la probabilidad en la otra puerta. Verificación por simulación con cien mil partidas y semilla fija: cambiar gana 0,66775 y mantenerse gana 0,33225.

### Pregunta 10

El tratamiento A tiene 8 éxitos de 10 en casos fáciles y 30 de 90 en difíciles; el B tiene 70 de 90 en fáciles y 3 de 10 en difíciles. Calcula las tasas por grupo y las globales. ¿Qué ocurre y por qué?

**Respuesta**: en casos fáciles, A tiene 80 % y B 77,8 %. En difíciles, A tiene 33,3 % y B 30 %. Globalmente, A tiene 38/100 = 38 % y B 73/100 = 73 %. A gana en cada grupo y pierde en el total: es la paradoja de Simpson. Ocurre porque A se aplicó sobre todo a casos difíciles, y B a casos fáciles, así que las tasas globales son promedios con pesos distintos. Para decidir con un caso de dificultad conocida, sirven las tasas por grupo.

### Pregunta 11

Una condición afecta a una persona de cada diez mil y la prueba tiene sensibilidad y especificidad del 99 %. Si das positivo, ¿cuál es aproximadamente la probabilidad de tener la condición?

**Respuesta**: en un millón de personas hay 100 con la condición y 99 de ellas dan positivo. Entre las 999.900 sin ella, el 1 % da positivo: 9.999. Positivos totales: 10.098. La probabilidad es 99/10.098, aproximadamente 0,0098, menos del uno por ciento. La prueba es excelente, pero la condición es tan rara que los falsos positivos superan en cien veces a los verdaderos. Verificación: `99/10098` da 0,00980.

### Pregunta 12

Dos cualidades independientes se filtran: solo se admite a quienes suman más que un umbral. ¿Qué ocurre con la relación entre las cualidades entre los admitidos? ¿Cómo se llama el fenómeno?

**Respuesta**: entre los admitidos aparece una asociación negativa, porque quien llega con poco de una cualidad necesita mucho de la otra para pasar el umbral. Es un efecto de colisionador, o sesgo de selección: condicionar sobre un efecto común de dos causas crea dependencia entre ellas. En una simulación de 200.000 personas ficticias, la correlación pasó de unos −0,001 en todo el grupo a unos −0,68 entre los admitidos.

### Pregunta 13

¿Qué diferencia hay entre dos sucesos independientes y dos sucesos incompatibles?

**Respuesta**: dos sucesos son independientes si saber que uno ocurre no cambia la probabilidad del otro. Son incompatibles si no pueden ocurrir a la vez. Si ambos tienen probabilidad positiva e incompatibles, son dependientes: saber que ocurre uno asegura que el otro no ocurre, y su probabilidad condicionada pasa a ser cero. Ejemplo: al lanzar un dado, «sale par» y «sale impar» son incompatibles y muy dependientes.

### Pregunta 14

Un pronosticador dice «70 % de probabilidad de lluvia» en 200 días y llueve en 120. ¿Está bien calibrado en ese tramo? ¿Basta con eso para decir que es un buen pronosticador?

**Respuesta**: la frecuencia observada es 120/200 = 0,6, por debajo de lo declarado: es algo sobreconfiado en ese tramo. Una buena calibración no basta: un pronosticador que siempre dijera la frecuencia general de lluvia estaría calibrado y no distinguiría un día de otro. Hace falta también capacidad de discriminar entre días distintos. Además, una diferencia de diez puntos con 200 casos puede deberse en parte al azar, y conviene considerar la variabilidad antes de concluir.

<!-- pie:inicio -->
---

<div align="center">

**[← B16 Probabilidad clásica](../B16/README.md) · [↩ Volver a la guía del bloque B17](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B18 Variables aleatorias →](../B18/README.md)**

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
