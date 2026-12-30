<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B94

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

**[← B93 Auditoría de aleatoriedad](../B93/README.md) · [↩ Volver a la guía del bloque B94](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B95 Certificación y estándares →](../B95/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B94](../../assets/diagramas/paginas/curriculum_b94_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Todos los casos son sintéticos y el enfoque es defensivo. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Explica con tus palabras por qué una alerta puede estar equivocada casi siempre aunque el detector «acierte el 90 %».

**Respuesta**: porque el acierto del detector (la sensibilidad) mide cuántos fraudes reales se señalan, no cuántas alertas son fraude. Si el fraude es muy poco frecuente, las operaciones legítimas son tantas que incluso una tasa pequeña de falsas alarmas produce más alertas falsas que verdaderas. Falta la tasa base para completar el cuadro.

### Pregunta 2

Con 100.000 operaciones sintéticas, prevalencia del 1 %, sensibilidad del 80 % y falsas alarmas del 3 %, calcula cuántas alertas hay y qué proporción es fraude real.

**Respuesta**: fraudes = 1.000, legítimas = 99.000. Alertas verdaderas = 1.000 × 0,80 = 800. Alertas falsas = 99.000 × 0,03 = 2.970. Total = 3.770. Precisión = 800 / 3.770 ≈ 0,212, es decir, cerca del 21,2 %. Verificación: `800/(800+2970)` da 0,2122.

### Pregunta 3

Distingue P(alerta | fraude) de P(fraude | alerta). ¿Cuál es la sensibilidad y cuál la precisión?

**Respuesta**: P(alerta | fraude) es la probabilidad de que haya alerta sabiendo que hay fraude: es la sensibilidad. P(fraude | alerta) es la probabilidad de que haya fraude sabiendo que hubo alerta: es la precisión o valor predictivo positivo. Confundirlas es el error de la tasa base. La segunda depende además de la prevalencia.

### Pregunta 4

¿Qué diferencia hay entre segregación de funciones y mínimo privilegio? Da un ejemplo de cada una.

**Respuesta**: el mínimo privilegio limita cuánto puede hacer una identidad: un analista que solo lee registros no necesita permiso de edición. La segregación limita qué combinaciones de tareas puede reunir una persona: quien crea proveedores no debería aprobar pagos a proveedores. Una limita la cantidad de permisos; la otra, las combinaciones peligrosas.

### Pregunta 5

Dos controles independientes detienen el 50 % y el 80 % de los intentos de cierto tipo. ¿Qué proporción detienen juntos? ¿Qué pasa si no son independientes?

**Respuesta**: se escapa 0,5 × 0,2 = 0,10, así que juntos detienen el 90 %. Si fallan por la misma causa, por ejemplo porque los revisa la misma persona, la cuenta es demasiado optimista y en el caso extremo el segundo no añade nada. Verificación: `1-(1-0.5)*(1-0.8)` da 0,9.

### Pregunta 6

El libro interno suma 200,00 y el extracto externo suma 170,00. Hay una partida de 50,00 solo en el libro, una de 20,00 solo en el extracto y una partida con 10,00 de diferencia a favor del libro. ¿Cuadran las explicaciones?

**Respuesta**: la diferencia externo menos interno es 170 − 200 = −30. Las explicaciones suman −50 (faltante en el extracto) + 20 (sobrante) − 10 (discrepancia a favor del libro) = −40. No cuadran: quedan 10,00 sin explicar, y esa parte debe investigarse. Una conciliación se cierra cuando la suma de las explicaciones iguala la diferencia total.

### Pregunta 7

¿Qué detecta una cadena de huellas criptográficas y qué no puede hacer?

**Respuesta**: detecta que una entrada anterior fue modificada, porque cambia su huella y las de todas las posteriores, lo que además indica desde dónde se alteró. No impide la alteración, y solo es fiable si las huellas de referencia se guardan en un lugar que el posible alterador no controle.

### Pregunta 8

En los importes 10, 12, 11, 13 y 90, ¿qué ventaja tiene la mediana frente a la media para describir lo habitual?

**Respuesta**: la mediana es 12 y no se mueve por el valor extremo de 90. La media (27,2) sí se desplaza mucho y la desviación estándar crece, de modo que el propio valor extremo se camufla en las medidas clásicas. Por eso en detección de anomalías se prefieren estadísticos robustos como la mediana y la desviación absoluta mediana. Verificación: `statistics.median([10,12,11,13,90])` da 12.

### Pregunta 9

¿Por qué una anomalía no debe tratarse como una prueba de fraude? ¿Qué debe ocurrir antes de actuar contra una persona?

**Respuesta**: porque lo raro puede ser un error de tecleo, una operación legítima excepcional o un cambio de hábitos. La anomalía indica dónde mirar. Antes de cualquier medida debe haber revisión humana con contexto, información a la persona, oportunidad de explicar, decisión motivada y vía de recurso. Es el debido proceso y la presunción de inocencia.

### Pregunta 10

Un equipo puede revisar mil alertas al día. Un umbral genera 2.440 y otro 848. ¿Cuál elegirías y qué debes considerar?

**Respuesta**: solo el de 848 cabe en la capacidad, pero detecta menos fraudes. La elección no es puramente estadística: depende de cuántos fraudes no detectados se toleran, de lo que cuesta cada uno, del daño de las falsas acusaciones y de si se puede ampliar la capacidad. Además hay que revisar el umbral con el tiempo, porque los datos cambian.

### Pregunta 11

Menciona tres medidas de privacidad por diseño aplicables a un sistema antifraude.

**Respuesta**: minimización (recoger solo lo imprescindible), seudonimización (analizar con códigos y revelar la identidad solo si una investigación autorizada lo justifica) y limitación de la finalidad y de la retención (no reutilizar los datos para otros fines y borrarlos cuando ya no se necesiten). Los requisitos legales concretos dependen de la jurisdicción y deben verificarse.

### Pregunta 12

¿Por qué se dice que «primero se preserva y luego se analiza» ante un suceso sospechoso?

**Respuesta**: porque apagar, borrar o limpiar antes de copiar destruye la evidencia que explicaría lo ocurrido. Primero se calcula la huella de lo recogido, se anota quién lo manejó (cadena de custodia) y se guarda a salvo; después se analiza una copia. Así la evidencia conserva su valor y puede demostrarse que no cambió.

### Pregunta 13

¿Puede la inteligencia artificial o la computación cuántica predecir el resultado de un sorteo genuinamente aleatorio? ¿Qué se vigila entonces en un sorteo?

**Respuesta**: no. Un generador genuinamente aleatorio no es predecible por esos medios. Lo que se vigila es el proceso que lo rodea: quién configura el sorteo, quién aprueba los cambios, qué queda en las trazas y si los pagos concilian con lo aprobado. La integridad está en el proceso y no en adivinar el resultado.

### Pregunta 14

Diseña, en un párrafo, un simulacro defensivo para el equipo, indicando sus condiciones mínimas.

**Respuesta**: una buena respuesta incluye datos sintéticos, un entorno propio o autorizado y un incidente inventado, por ejemplo un descuadre ficticio en la conciliación. Se mide cuánto tarda el equipo en detectarlo, contenerlo, preservar la evidencia y comunicarlo, y se recogen lecciones aprendidas. El ejercicio evalúa el sistema, no a las personas, y nunca se dirige contra sistemas o personas sin autorización.

<!-- pie:inicio -->
---

<div align="center">

**[← B93 Auditoría de aleatoriedad](../B93/README.md) · [↩ Volver a la guía del bloque B94](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B95 Certificación y estándares →](../B95/README.md)**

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
