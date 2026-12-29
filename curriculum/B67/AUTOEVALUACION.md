<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B67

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

**[← B66 Psicología del azar](../B66/README.md) · [↩ Volver a la guía del bloque B67](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B68 Psicometría →](../B68/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B67](../../assets/diagramas/paginas/curriculum_b67_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Los parámetros de la función de valor (0,88 y 2,25), de la de pesos (0,61) y de los descuentos son ilustrativos. Las verificaciones numéricas se comprobaron con Python. Todos los casos son ficticios.

### Pregunta 1

Una moneda justa da 150 con cara y quita 100 con cruz. Calcula su valor esperado en dinero y explica por qué la teoría prospectiva predice que muchas personas la rechazan.

**Respuesta**: el valor esperado es 0,5 por 150 menos 0,5 por 100, es decir, 25, positivo. La teoría prospectiva no promedia dinero, sino valores subjetivos medidos desde una referencia. Como la curva es más empinada en las pérdidas, la pérdida de 100 pesa más que la ganancia de 150. Con los parámetros ilustrativos el valor prospectivo es 0,5 por 82,2 menos 0,5 por 129,5, que da menos 23,6. Verificación: `0.5*v(150)+0.5*v(-100)` devuelve -23.6.

### Pregunta 2

¿Qué dos rasgos tiene la función de valor en forma de S y qué idea expresa cada uno?

**Respuesta**: el primero es la sensibilidad decreciente: cada unidad extra, de ganancia o de pérdida, importa menos cuanto más lejos de la referencia. Hace que la curva sea cóncava en las ganancias y convexa en las pérdidas. El segundo es la aversión a las pérdidas: la curva es más empinada a la izquierda, de modo que perder una cantidad pesa más que ganar la misma. Con la razón ilustrativa 2,25, perder 100 pesa 2,25 veces más que ganar 100 en la misma escala.

### Pregunta 3

Con $\alpha=0{,}88$ y $\lambda=2{,}25$, ¿cuánto habría que poder ganar con cara para ser indiferente ante una moneda que, con cruz, quita 100?

**Respuesta**: se busca $G$ tal que $G^{0{,}88}=2{,}25\cdot100^{0{,}88}$, de donde $G=(2{,}25\cdot100^{0{,}88})^{1/0{,}88}$, aproximadamente 251,3. Es más de dos veces y media la pérdida. Es una consecuencia de los parámetros elegidos, no una ley. Verificación: `(2.25*100**0.88)**(1/0.88)` da 251.3.

### Pregunta 4

¿Qué es el punto de referencia y por qué dos personas con el mismo sueldo final pueden sentir una ganancia y la otra una pérdida?

**Respuesta**: el punto de referencia es el nivel desde el cual se miden las ganancias y las pérdidas. Puede ser el statu quo, una expectativa, una meta o una comparación social. Si una persona esperaba una subida y no la recibió, vive el resultado como pérdida. Si otra esperaba una bajada y se libró, lo vive como ganancia. La cifra es la misma; lo que cambia es la referencia, que está en la cabeza y no en la nómina.

### Pregunta 5

Con la función de pesos con $\gamma=0{,}61$, $w(0{,}01)=0{,}0553$ y $w(0{,}99)=0{,}9116$. ¿Qué patrón general muestran esos números?

**Respuesta**: las probabilidades muy pequeñas se inflan, porque 1 % pesa como más de 5 %, y las muy altas se comprimen, porque 99 % pesa como poco más de 91 %. Ayuda a entender por qué algunas personas pagan por premios muy improbables o por seguros contra riesgos raros. No es un error de cálculo: la persona puede conocer la cifra exacta y aun así darle ese peso. Verificación: `w(0.01)` y `w(0.99)` en Python con la fórmula dada.

### Pregunta 6

Un billete da 1.000 con probabilidad del 1 %. Su valor esperado es 10. ¿Qué valor le asigna la teoría con los parámetros ilustrativos y qué conclusión extraes?

**Respuesta**: el valor subjetivo de 1.000 es $1000^{0{,}88}\approx436{,}5$ y el peso de 1 % es 0,0553. El valor es 0,0553 por 436,5, que da 24,1, más del doble que el valor esperado. La conclusión es que el modelo reproduce el interés por probabilidades pequeñas. Pero no explica por sí solo la compra de un billete (también hay entretenimiento y esperanza) ni permite predecir un sorteo aleatorio. Verificación: `w(0.01)*1000**0.88` da 24.1.

### Pregunta 7

Con descuento hiperbólico $V=A/(1+kD)$ y $k=0{,}2$, compara «100 hoy» con «110 mañana» y «100 en 30 días» con «110 en 31 días». ¿Qué ocurre con la preferencia?

**Respuesta**: hoy, 100 contra 110/1,2 = 91,7, se prefiere lo inmediato. En 30 días, 100/7 = 14,3 contra 110/7,2 = 15,3, se prefiere esperar un día más. La preferencia se invierte sin información nueva, solo porque el tiempo pasó. Es la inconsistencia temporal. Verificación: `H(100,0)`, `H(110,1)`, `H(100,30)` y `H(110,31)` dan 100.0, 91.7, 14.3 y 15.3.

### Pregunta 8

Repite la comparación de la pregunta anterior con descuento exponencial $A\delta^{D}$ y $\delta=0{,}9$. ¿Por qué ahora no hay inversión?

**Respuesta**: hoy, 100 contra 110 por 0,9, es decir, 99, gana lo inmediato. En 30 días, 100 por 0,9 elevado a 30 da 4,24 y 110 por 0,9 elevado a 31 da 4,20, y vuelve a ganar lo inmediato. El cociente entre las dos recompensas es 110 por 0,9 entre 100, igual a 0,99, a cualquier distancia, así que las curvas no se cruzan. En el modelo exponencial la paciencia por día extra es constante.

### Pregunta 9

El brote hipotético de 600 personas: el programa A salva con seguridad a 200 y el B salva a las 600 con probabilidad un tercio. Muestra que, redactado en términos de muertes, son el mismo problema, y explica qué enseña sobre el encuadre.

**Respuesta**: el valor esperado de B es 600 por un tercio, 200 vidas salvadas, igual que A. En términos de muertes, A es 400 muertes seguras y B es 600 muertes con probabilidad dos tercios, cuyo valor esperado es 400. Las dos redacciones describen lo mismo. Si las preferencias fueran invariantes a la descripción, la elección no cambiaría. La literatura informa de que sí cambia, lo que muestra que el marco de ganancia o pérdida modifica la actitud hacia el riesgo. Los porcentajes concretos deben tomarse de la fuente primaria. Verificación: `600*(1/3)`, `600*(2/3)` y `600-200` dan 200.0, 400.0 y 400.

### Pregunta 10

Un formulario con inscripción automática tiene 360 inscritos de 400, y el de siempre, 240 de 400. Calcula la diferencia y un intervalo aproximado del 95 %. ¿Basta eso para decir que mejora el bienestar?

**Respuesta**: las proporciones son 0,60 y 0,90, con diferencia 0,30. El error estándar es 0,0287 y el intervalo aproximado va de 0,244 a 0,356. La diferencia es grande y no parece casual. Pero mide inscripción, no bienestar. Hay que mirar si las personas se salen después, si compensan en otro sitio, si entendían la decisión y si la asignación fue aleatoria. Sin eso solo se puede decir que cambió la conducta. Verificación: el código del ejemplo 5 imprime `0.3 0.0287 0.244 0.356`.

### Pregunta 11

En la urna de Ellsberg hay 30 bolas rojas y 60 negras o amarillas en proporción desconocida. Explica por qué preferir «rojo» a «negro» y también «negro o amarillo» a «rojo o amarillo» contradice una única probabilidad subjetiva.

**Respuesta**: preferir rojo a negro implicaría $P(\text{rojo})>P(\text{negro})$. Preferir negro o amarillo a rojo o amarillo implicaría $P(\text{negro})>P(\text{rojo})$, porque el amarillo está en ambos lados y se cancela. Las dos desigualdades se contradicen. El patrón se interpreta como aversión a la ambigüedad: se evita la opción de probabilidad desconocida. Puede deberse también a desconfianza hacia quien arma la urna, y por eso no prueba por sí solo «irracionalidad».

### Pregunta 12

Un colegio paga un premio por cada libro leído y observa que aumenta el número de libros pero baja su dificultad. ¿Qué tres preguntas debería haberse hecho antes de diseñar el incentivo?

**Respuesta**: primero, qué mide realmente la métrica: cuenta libros, no comprensión ni gusto por leer. Segundo, qué se puede hacer para mejorar la métrica sin mejorar lo importante: elegir libros muy cortos. Tercero, qué ocurre con la motivación que ya existía: puede desplazarse si la lectura pasa a verse como una tarea pagada. Un incentivo se prueba primero a pequeña escala y se evalúa por el objetivo real, no solo por la métrica.

### Pregunta 13

Menciona tres condiciones que debe cumplir un nudge para considerarse responsable.

**Respuesta**: debe ser transparente, es decir, la persona podría saber qué se hace y por qué sin que eso lo anule. Debe ser fácil de revertir, con una salida clara y sin costes ocultos. Y debe evaluarse por el bienestar de quienes lo reciben, no solo por el aumento de una conducta ni por el beneficio de quien diseña. Una prueba útil: si la persona descubriera el diseño, ¿lo aceptaría? Cualquier uso que dependa de que no se dé cuenta queda fuera de este bloque.

### Pregunta 14

Un efecto grande aparece en un estudio de laboratorio con estudiantes y cantidades hipotéticas. Enumera cuatro preguntas que harías antes de aplicarlo a una política.

**Respuesta**: cuántas personas participaron y cuál es el tamaño del efecto con su incertidumbre. Si el resultado se ha replicado con otros datos y otras poblaciones. Si se sostiene con dinero real y en contextos fuera del laboratorio, que es la validez externa. Y si el estudio tuvo revisión ética y análisis preregistrado. Un resultado limpio parece más general de lo que es; la generalización se comprueba, no se supone.

<!-- pie:inicio -->
---

<div align="center">

**[← B66 Psicología del azar](../B66/README.md) · [↩ Volver a la guía del bloque B67](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B68 Psicometría →](../B68/README.md)**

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
