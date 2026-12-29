<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B101

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1580 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1580-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B100 Proyecto integrador](../B100/README.md) · [↩ Volver a la guía del bloque B101](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B102 Legislación, impuestos y protección jurídica internacional →](../B102/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B101](../../assets/diagramas/paginas/curriculum_b101_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Todos los casos son ficticios y las cifras son inventadas para practicar. Las verificaciones numéricas se comprobaron con Python. Nada de esto es asesoría financiera, tributaria ni jurídica.

### Pregunta 1

Recibes un mensaje que dice que ganaste y trae un enlace para «confirmar». ¿Cómo verificas el resultado?

**Respuesta**: con verificación independiente. No usas el enlace del mensaje. Buscas por tu cuenta el canal oficial del operador y comparas el resultado con tu boleto. Si ambos caminos coinciden, la confianza sube; si no, te detienes. El enlace es el camino de quien te escribe, no el tuyo.

### Pregunta 2

¿Por qué no conviene subir a una red social la foto de un boleto ganador?

**Respuesta**: porque una imagen nítida puede servir para reclamarlo en tu lugar y porque la divulgación es irreversible. Una vez publicada, no controlas quién la copia. Además atrae solicitudes y oportunistas. La custodia correcta es una copia privada y el original en lugar seguro.

### Pregunta 3

Un reglamento ficticio da 90 días corridos desde el sorteo del 10 de marzo de 2026. ¿Cuál es la fecha límite y cuándo pondrías una alarma 14 días antes?

**Respuesta**: la fecha límite es el 8 de junio de 2026 y la alarma cae el 25 de mayo de 2026. Verificación: `date(2026,3,10)+timedelta(days=90)` da 2026-06-08 y con 76 días da 2026-05-25. Si el reglamento hablara de días hábiles, la fecha cambiaría.

### Pregunta 4

Explica con tus palabras la diferencia entre una decisión reversible y una irreversible, y da un ejemplo de cada una.

**Respuesta**: una decisión reversible se puede deshacer con poco costo, como guardar una copia del boleto o esperar una semana. Una irreversible no se puede deshacer o cuesta mucho, como publicar la noticia o firmar un poder amplio. La regla del bloque es empezar por las reversibles.

### Pregunta 5

Un premio bruto es 1.000.000, con comisión del 2 % y retención del 15 %, ambas sobre el bruto. ¿Cuál es el líquido y qué porcentaje del bruto representa?

**Respuesta**: la comisión es 20.000 y la retención es 150.000. Los descuentos suman 170.000, así que el líquido es 830.000, que es el 83 % del bruto. Verificación: `1_000_000 - 20_000 - 150_000` da 830000.

### Pregunta 6

Con los mismos datos, la retención se calcula ahora sobre el valor tras restar la comisión. ¿Cuál es el nuevo líquido y por qué cambia?

**Respuesta**: la base pasa a ser 980.000. El 15 % de esa base es 147.000 y el líquido es 833.000, es decir, 3.000 más. Cambia porque la base del porcentaje es distinta. Por eso se pregunta siempre sobre qué cantidad se calcula cada descuento.

### Pregunta 7

Una serie ofrece 20 pagos de 60.000 al final de cada año. ¿Por qué no basta con sumar 1.200.000 para compararla con un pago único?

**Respuesta**: porque el dinero que llega más tarde pesa menos hoy. Hay que descontar cada pago con una tasa. Con el 4 % el valor presente es de unos 815.420, con el 2 % de unos 981.086 y con el 6 % de unos 688.195. Verificación con la suma de 60000/(1+r)^t para t de 1 a 20. La tasa es una suposición, así que se prueban varias.

### Pregunta 8

En la misma serie, ¿qué cambia si los pagos se hacen al inicio de cada año con tasa del 4 %?

**Respuesta**: cada pago llega un año antes, así que el valor presente sube a unos 848.036. El momento del pago importa tanto como el monto. Verificación: suma de 60000/1,04^t para t de 0 a 19.

### Pregunta 9

Tres personas aportan 1/2, 3/10 y 1/5 para un boleto que gana 100.000. ¿Cuánto recibe cada una y qué problema aparece si el premio es 100.001?

**Respuesta**: reciben 50.000, 30.000 y 20.000. Con 100.001 el reparto es 50.000,5, 30.000,3 y 20.000,2, y si la moneda no admite fracciones queda un residuo por asignar. Un acuerdo escrito previo debe decir quién lo recibe. Verificación con fracciones exactas de Python.

### Pregunta 10

Un mensaje exige pagar una tasa de 500 «hoy y en secreto» para liberar un premio. Nombra tres señales de alarma y qué haces.

**Respuesta**: las señales son pago por adelantado, urgencia y secreto. No pagas ni respondes, buscas el canal oficial por tu cuenta, guardas el mensaje como evidencia y avisas al operador o a la autoridad competente si corresponde. Un operador legítimo no pide dinero por adelantado para entregar un premio.

### Pregunta 11

¿Qué es un conflicto de interés y qué pregunta sencilla ayuda a detectarlo en un asesor?

**Respuesta**: hay conflicto de interés cuando el asesor gana según lo que tú decidas, por ejemplo una comisión por venderte un producto. La pregunta es «¿cómo cobras y ganas algo si contrato esto?». Una respuesta clara y por escrito reduce el riesgo, una vaga lo aumenta.

### Pregunta 12

¿Por qué se entrevista a varios profesionales con las mismas preguntas y no se contrata en la primera reunión?

**Respuesta**: porque comparar con criterios iguales permite ver diferencias reales y resta fuerza a la presión del momento. Quien insiste en firmar ese mismo día suele dar una mala señal de prudencia. Además, se comprueba la habilitación de cada uno en el registro oficial correspondiente.

### Pregunta 13

Menciona dos razones por las que no se debe tomar ninguna decisión grande en las primeras 24 horas.

**Respuesta**: la euforia empuja a decidir rápido y todavía no se ha verificado ni documentado nada. Además, las decisiones grandes suelen ser irreversibles y requieren asesoría y lectura de las reglas. Esas horas son para proteger y comprobar, no para comprometerse.

### Pregunta 14

¿Qué límites tiene este bloque y qué debe hacerse ante un caso real?

**Respuesta**: usa escenarios ficticios y no da asesoría financiera, tributaria ni jurídica. Ninguna tasa, norma o cobertura se presume universal y todo depende de jurisdicción, fecha y norma vigente. Ante un caso real se consultan las reglas del operador y a profesionales habilitados. Además, las clases del bloque son fichas por desarrollar.

<!-- pie:inicio -->
---

<div align="center">

**[← B100 Proyecto integrador](../B100/README.md) · [↩ Volver a la guía del bloque B101](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B102 Legislación, impuestos y protección jurídica internacional →](../B102/README.md)**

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
