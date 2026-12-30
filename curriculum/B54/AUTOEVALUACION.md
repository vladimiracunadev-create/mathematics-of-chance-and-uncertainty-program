<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B54

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1990 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1990-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B53 Modelos hípicos](../B53/README.md) · [↩ Volver a la guía del bloque B54](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B55 Auditoría hípica →](../B55/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B54](../../assets/diagramas/paginas/curriculum_b54_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Todos los datos son inventados con fines didácticos, y las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

En un fondo común hay 200.000 unidades apostadas y la deducción ficticia es del 10 %. ¿Cuál es el fondo neto?

**Respuesta**

El fondo neto es el total multiplicado por uno menos la deducción: 200.000 × 0,90 = 180.000. La deducción retirada es 20.000. Verificación en Python: `200000 * (1 - 0.10)` da 180000.

### Pregunta 2

Con el fondo neto de la pregunta anterior, si el caballo ganador tenía 36.000 unidades apostadas, ¿cuánto paga cada unidad apostada a él?

**Respuesta**

El pago bruto es el neto dividido entre el dinero ganador: 180.000 / 36.000 = 5. Cada unidad recibe 5, que incluye la devolución de la unidad apostada, de modo que la ganancia es de 4 por unidad. Verificación: `180000 / 36000` da 5.0.

### Pregunta 3

¿Por qué se dice que el pago de un fondo común «no se conoce hasta el cierre»?

**Respuesta**

Porque el pago depende de cuánto dinero haya en total y en cada opción, y eso sigue cambiando mientras se aceptan apuestas. La cifra que se ve durante el mercado es una estimación calculada con lo apostado hasta ese instante. Solo al cerrar se fijan los totales y, con ellos, el pago definitivo.

### Pregunta 4

Un fondo ficticio tiene cuatro opciones con 40.000, 30.000, 20.000 y 10.000 unidades. Calcula la suma de cuadrados de las proporciones y compárala con el mínimo posible.

**Respuesta**

Las proporciones son 0,4, 0,3, 0,2 y 0,1. Sus cuadrados son 0,16, 0,09, 0,04 y 0,01, y suman 0,30. El mínimo posible con cuatro opciones es 1/4 = 0,25, que se da si el dinero se reparte por igual. El valor 0,30 queda algo por encima, es decir, algo más concentrado que el reparto uniforme, pero lejos del máximo, que es 1. Verificación: `sum((v/100000)**2 for v in (40000,30000,20000,10000))` da 0,3 (hasta redondeo de coma flotante).

### Pregunta 5

En un fondo de 1.000 unidades con deducción del 15 %, un caballo tiene 250 unidades. Si añades 250 unidades más a ese caballo, ¿cómo cambia su pago por unidad?

**Respuesta**

Antes: neto 850, pago 850 / 250 = 3,4. Después: el fondo es 1.250, el neto 1.062,5, el caballo tiene 500 y el pago es 1.062,5 / 500 = 2,125. El pago cae unas 37,5 %, porque la apuesta es grande respecto al fondo. Es un ejemplo de baja liquidez. Verificación: `850/250` da 3.4 y `1250*0.85/500` da 2.125.

### Pregunta 6

Explica con tus palabras por qué, en conjunto, los participantes de un fondo con deducción no pueden recibir más de lo que ponen.

**Respuesta**

Porque lo que se reparte es el fondo neto, que es menor que el total apostado por la cuantía de la deducción. Si la deducción es del 15 %, el conjunto recibe como máximo el 85 % de lo apostado. Algunas personas ganan y otras pierden, pero la suma de todos los pagos nunca supera el neto.

### Pregunta 7

Un sistema de cuotas fijas ofrece 2,0, 4,0 y 4,0 a tres resultados. Calcula la suma de probabilidades implícitas e interpreta el resultado.

**Respuesta**

Los inversos son 0,5, 0,25 y 0,25, y suman 1,0. No hay margen en ese ejemplo: las probabilidades implícitas suman exactamente uno. Si la suma fuera mayor que uno, el exceso se interpretaría como margen del organizador. Verificación: `1/2 + 1/4 + 1/4` da 1.0.

### Pregunta 8

Verdadero o falso, con justificación: «Un caballo que paga mucho es más probable que gane, porque el mercado lo premia».

**Respuesta**

Falso. Un pago alto indica que hay poco dinero en esa opción, no que sea más probable. La relación entre dinero apostado y probabilidad real es justamente lo que se discute al hablar de eficiencia. El pago es una consecuencia del reparto del dinero, no una medida de probabilidad.

### Pregunta 9

Un caballo se retira y se devuelven sus 10.000 unidades. El fondo original era de 60.000 y la deducción es del 20 %. ¿Cuál es el nuevo fondo neto?

**Respuesta**

El nuevo total es 60.000 − 10.000 = 50.000. El neto es 50.000 × 0,80 = 40.000. Verificación: `(60000-10000)*0.8` da 40000.0. Fíjate en que la regla utilizada es ficticia; en un caso real hay que leer la norma que corresponda.

### Pregunta 10

Un texto dice: «La deducción se aplica al total de cada fondo». ¿Qué puedes afirmar y qué debes verificar antes de dar una cifra?

**Respuesta**

Puedes afirmar que la deducción se calcula sobre el total de cada fondo, de forma separada. No puedes afirmar el porcentaje, el destino del dinero ni la vigencia del texto: eso debe verificarse en la fuente primaria y en su versión vigente. Rellenar el hueco con una cifra supuesta sería inventar.

### Pregunta 11

Una persona observa que en 15 carreras los caballos de cierto tipo pagaron más de lo esperado y concluye que el mercado es ineficiente. ¿Qué objeciones harías?

**Respuesta**

Quince carreras son una muestra pequeña: el azar produce rachas. Además, habría que comprobar que el criterio del tipo se definió antes de mirar los datos, que no se descartaron carreras y que la comparación incluye la deducción. Por último, encontrar una regularidad pasada no implica que se repita, y no encontrarla tampoco prueba eficiencia.

### Pregunta 12

¿Por qué un movimiento llamativo de dinero no prueba por sí solo una irregularidad deportiva?

**Respuesta**

Porque puede haber explicaciones inocentes: nueva información pública, cambios de opinión, apuestas de un participante grande o simples errores. Un análisis serio separa el hecho observado, la hipótesis de irregularidad y las explicaciones alternativas, y solo con más evidencia independiente se puede sostener una conclusión.

<!-- pie:inicio -->
---

<div align="center">

**[← B53 Modelos hípicos](../B53/README.md) · [↩ Volver a la guía del bloque B54](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B55 Auditoría hípica →](../B55/README.md)**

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
