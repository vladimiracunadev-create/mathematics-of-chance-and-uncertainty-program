<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B58

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1778 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1778-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B57 Modelos deportivos](../B57/README.md) · [↩ Volver a la guía del bloque B58](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B59 eSports y virtuales →](../B59/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B58](../../assets/diagramas/paginas/curriculum_b58_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Los datos son ficticios y las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Un evento ocurre en el segundo 58 y llega en el segundo 75. ¿En qué ventana fija de 60 segundos cae según el tiempo de evento y según el de llegada?

**Respuesta**: por tiempo de evento cae en la ventana 0 (segundos 0 a 59), porque 58 dividido entre 60 da cociente 0. Por tiempo de llegada cae en la ventana 1, porque 75 dividido entre 60 da cociente 1. Para un análisis fiel a la realidad se usa el tiempo de evento. Verificación: `58 // 60` da 0 y `75 // 60` da 1.

### Pregunta 2

¿Por qué el promedio de la latencia puede engañar? ¿Qué se mira en su lugar?

**Respuesta**: porque unos pocos eventos muy lentos elevan la media y, a la vez, esconden que la mayoría es rápida o que la cola es muy mala. Se miran percentiles: la mediana, el 95 y el 99. En una simulación de diez mil retrasos con semilla 58 se obtuvo media 96,3 y mediana 80,2, pero percentil 95 de 217,5 y percentil 99 de 322,6.

### Pregunta 3

Con tolerancia de 10 segundos y el mayor tiempo de evento visto igual a 70, ¿cuánto vale la marca de agua? ¿Un evento con tiempo 58 es tardío?

**Respuesta**: la marca vale 70 menos 10, es decir, 60. El evento de tiempo 58 es menor que 60, así que es tardío. Con tolerancia 15 la marca sería 55 y el evento habría entrado a tiempo.

### Pregunta 4

¿Qué compromiso implica elegir una tolerancia grande en una marca de agua?

**Respuesta**: se pierden menos eventos legítimos por tardíos, pero los resultados se publican con más retraso, porque hay que esperar más antes de cerrar cada ventana. Una tolerancia corta hace lo contrario: resultados rápidos y más descartes. No hay valor universal; se elige mirando la distribución de latencias medida.

### Pregunta 5

Llegan los mensajes (101, gol), (102, tarjeta), (101, gol), (103, gol), (102, tarjeta), (101, gol). ¿Cuántos goles cuenta un contador ingenuo y cuántos uno idempotente?

**Respuesta**: el ingenuo cuenta cuatro mensajes de gol; el idempotente, que ignora identificadores ya vistos, cuenta dos (101 y 103). La protección depende de que el identificador sea único y estable entre reintentos.

### Pregunta 6

Los números de secuencia recibidos son 1, 2, 3, 5, 6, 9 y 10. ¿Cuáles faltan y qué porcentaje del rango se perdió?

**Respuesta**: faltan 4, 7 y 8. El rango del 1 al 10 tiene diez mensajes y faltan tres, es decir, el 30 %. Verificación: la lista de números del rango que no están en la recibida da `[4, 7, 8]`.

### Pregunta 7

¿Por qué no basta con los números de secuencia para detectar todas las pérdidas?

**Respuesta**: porque un hueco al final del flujo es invisible hasta que llega un mensaje posterior. Si se pierde el último mensaje, no hay número siguiente que delate la falta. Por eso se añade un latido periódico que informa del último número emitido y permite detectar también el silencio.

### Pregunta 8

Los remates, como (tiempo de evento, tiempo de llegada), son (10, 12), (40, 41), (80, 83), (95, 108) y (99, 101). ¿Cuántos conocía el sistema en el segundo 100?

**Respuesta**: tres, los de llegada 12, 41 y 83. Los dos restantes ocurrieron antes del 100 pero llegaron después (108 y 101). Contar cinco, filtrando por tiempo de evento, sería una fuga de información del futuro.

### Pregunta 9

¿Cuál es la diferencia entre una corrección y una retractación, y por qué no se borra el dato antiguo?

**Respuesta**: la corrección sustituye un dato por otro (por ejemplo, cambia quién marcó el gol); la retractación lo anula (el gol no cuenta). El dato antiguo se conserva como versión anterior para poder reconstruir lo que el sistema mostraba en cada instante y para poder auditar.

### Pregunta 10

Un panel está «en verde»: el servicio responde y no hay errores. Sin embargo, el marcador lleva diez minutos igual. ¿Qué falta en la observabilidad?

**Respuesta**: una métrica de antigüedad del dato servido, además de la de disponibilidad del servicio. Un sistema puede responder bien y estar sirviendo datos viejos. También conviene medir la tasa de eventos entrantes para distinguir «no pasa nada» de «algo falló».

### Pregunta 11

Un proveedor afirma que su feed tiene una latencia media menor que un segundo. ¿Qué preguntas harías antes de aceptarlo?

**Respuesta**: qué se mide exactamente (media, mediana o percentiles) y entre qué dos puntos; en qué periodo y con qué volumen; qué garantías hay sobre duplicados, orden y pérdidas; y cómo se compara con tu propia medición. La frase, sola, no permite decidir porque la media no describe la cola.

### Pregunta 12

¿Por qué los datos personales de los participantes exigen decisiones propias en un feed en vivo?

**Respuesta**: porque pueden identificar a personas y porque los registros y alertas también los contienen. Se aplica la minimización: recoger y conservar solo lo necesario y limitar el acceso. Las normas concretas dependen de la jurisdicción y de la fecha, así que deben consultarse en la fuente primaria vigente.

### Pregunta 13

¿Puede una técnica de procesamiento en vivo, por sofisticada que sea, predecir un sorteo genuinamente aleatorio?

**Respuesta**: no. Mejorar el orden, la limpieza y la honestidad temporal de los datos mejora el análisis, pero no vuelve predecible un proceso genuinamente aleatorio; tampoco lo hacen la inteligencia artificial ni la computación cuántica.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B57 Modelos deportivos](../B57/README.md) · [↩ Volver a la guía del bloque B58](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B59 eSports y virtuales →](../B59/README.md)**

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
