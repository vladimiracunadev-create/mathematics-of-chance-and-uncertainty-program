<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B103

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2066 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2066-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B102 Legislación, impuestos y protección jurídica internacional](../B102/README.md) · [↩ Volver a la guía del bloque B103](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B104 Inversiones, preservación y crecimiento patrimonial →](../B104/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B103](../../assets/diagramas/paginas/curriculum_b103_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Todos los casos son ficticios. Las verificaciones numéricas se comprobaron con Python. Nada de esto es asesoría financiera, tributaria ni jurídica.

### Pregunta 1

Explica con tus palabras la diferencia entre un depósito bancario ordinario y un activo en custodia segregada.

**Respuesta**

En el depósito ordinario el dinero pasa a ser de la entidad y tú tienes un crédito contra ella. En la custodia segregada el activo sigue siendo tuyo y está separado de los bienes del custodio. Por eso, si la entidad quiebra, ambos casos se tratan de manera distinta. El contrato concreto decide en qué situación estás.

### Pregunta 2

Un tope ficticio de cobertura es 100 por persona y por entidad. Tienes 250 en una sola entidad. ¿Cuánto queda cubierto y cuánto expuesto?

**Respuesta**

Queda cubierto $\min(250, 100) = 100$ y expuesto $250 - 100 = 150$. Verificación: la función $\min$ devuelve el menor de los dos valores, así que lo cubierto nunca supera el tope.

### Pregunta 3

Con el mismo tope, repartes 300 en tres entidades, 100 en cada una. ¿Cuánto queda cubierto? ¿Qué supuesto habría que comprobar?

**Respuesta**

Cada entidad cubre 100, total 300. El supuesto es que las tres sean independientes y que la norma las cuente por separado. Si pertenecieran al mismo grupo económico y la regla contara por grupo, la cobertura sería menor.

### Pregunta 4

Convertir 10.000 unidades de moneda extranjera a pesos y volver a convertirlas con tipo medio 900 y margen de 1 % por lado, ¿cuánto se pierde?

**Respuesta**

Se vende a $900 \times 0{,}99 = 891$, y se obtiene $8.910.000$ pesos. Se recompra a $900 \times 1{,}01 = 909$, lo que da $8.910.000 / 909 \approx 9.801{,}98$. La pérdida es $198{,}02$ unidades, cerca de 1,98 %. Se paga el margen dos veces.

### Pregunta 5

Una transferencia de 5.000 tiene comisión fija de 15, corresponsal de 10 y margen de cambio del 1,2 %. ¿Cuál es el costo total en porcentaje?

**Respuesta**

El margen es $5.000 \times 0{,}012 = 60$. Suma: $15 + 10 + 60 = 85$. Porcentaje: $85 / 5.000 = 1{,}7\ \%$. Llegan $4.915$ de valor equivalente.

### Pregunta 6

¿Qué transporta la red SWIFT y por qué importa distinguirlo del movimiento de dinero?

**Respuesta**

Transporta mensajes con instrucciones entre bancos. El dinero se liquida en cuentas que los bancos mantienen entre sí, a veces con corresponsales. Importa porque el mensaje puede haber salido sin que el dinero haya llegado, y porque cada tramo puede cobrar o demorar.

### Pregunta 7

Con inflación constante de 4 % anual, ¿cuánto poder de compra queda tras tres años en 100.000 sin rendimiento?

**Respuesta**

El factor acumulado es $1{,}04^3 = 1{,}124864$. El poder de compra es $100.000 / 1{,}124864 \approx 88.899{,}64$. La pérdida real es cerca de 11,1 %. Es un modelo simple: la inflación real no es constante.

### Pregunta 8

¿Por qué una cuenta con rendimiento nominal igual a la inflación no «gana» en términos reales? ¿Qué papel juega una unidad reajustable como la UF?

**Respuesta**

Porque el valor real, lo que se puede comprar, queda igual: lo que sube el saldo lo compensa la subida de precios. Una unidad reajustable como la UF acompaña la inflación según su regla. No elimina el riesgo, solo cambia su forma: el monto ya no es fijo en pesos. Los detalles vigentes deben verificarse en la fuente oficial.

### Pregunta 9

Tu registro dice: saldo inicial 1.200, movimientos de menos 250, más 800, menos 90,5 y menos 35. El estado de cuenta indica 1.589,5. ¿Qué haces?

**Respuesta**

El saldo esperado es $1.200 - 250 + 800 - 90{,}5 - 35 = 1.624{,}5$. La diferencia es $1.624{,}5 - 1.589{,}5 = 35$. Se busca un cargo de 35 no anotado o repetido, comparando línea a línea con el estado de cuenta. La conciliación explica la diferencia con un documento.

### Pregunta 10

En el modelo de reserva del 10 %, ¿cuánto puede prestarse de un depósito de 1.000 y a qué tiende la suma de la cadena ideal?

**Respuesta**

Se puede prestar $1.000 \times 0{,}9 = 900$. La cadena $1.000 + 900 + 810 + \dots$ es geométrica de razón 0,9, con suma límite $1.000/(1-0{,}9) = 10.000$. Es un modelo de juguete: los sistemas reales tienen más reglas.

### Pregunta 11

¿Cuáles son tres señales de alerta en un mensaje que pide cambiar la cuenta de un proveedor y transferir hoy 4.000?

**Respuesta**

La urgencia, el cambio de cuenta por un canal poco verificable y la presión para actuar sin confirmar. La respuesta correcta es no usar el mismo canal, confirmar por un medio previamente conocido, aplicar doble autorización y registrar quién verificó. Si algo no coincide, no se envía.

### Pregunta 12

Para qué sirve la doble autorización y qué costo tiene?

**Respuesta**

Sirve para que un solo error o una sola persona engañada no basten para mover un monto grande. El costo es tiempo y coordinación. Es una decisión de diseño: se acepta algo de lentitud a cambio de menos riesgo.

### Pregunta 13

Un familiar recibe un poder para pagar cuentas fijas. ¿Qué límites conviene escribir?

**Respuesta**

Finalidad concreta, monto máximo, vigencia y forma de revocarlo. Un poder demasiado amplio concentra riesgo en una persona; uno demasiado estrecho paraliza. La redacción formal corresponde a un profesional habilitado.

### Pregunta 14

Gastos mensuales de 800, 150 y 300. ¿Cuánto es una reserva de seis meses y por qué importa dónde esté?

**Respuesta**

El mensual es $800 + 150 + 300 = 1.250$ y la reserva $1.250 \times 6 = 7.500$. Importa porque un depósito con penalización por retiro anticipado no es liquidez inmediata, aunque el saldo se vea igual.

### Pregunta 15

¿Por qué los bancos piden identificación y origen de fondos? ¿Qué es lo más útil que puedes hacer?

**Respuesta**

Porque deben conocer a sus clientes y vigilar patrones inusuales para prevenir el lavado de activos. Lo más útil es tener ordenados los comprobantes que muestren de dónde viene el dinero y cómo ha circulado. Nunca se trata de esquivar los controles.

<!-- pie:inicio -->
---

<div align="center">

**[← B102 Legislación, impuestos y protección jurídica internacional](../B102/README.md) · [↩ Volver a la guía del bloque B103](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B104 Inversiones, preservación y crecimiento patrimonial →](../B104/README.md)**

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
