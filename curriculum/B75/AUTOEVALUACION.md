<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B75

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1360 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1360-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B74 Infraestructura](../B74/README.md) · [↩ Volver a la guía del bloque B75](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B76 Aprendizaje automático →](../B76/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B75](../../assets/diagramas/paginas/curriculum_b75_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Los casos son ficticios.

### Pregunta 1

¿Por qué conviene separar estructura (HTML), presentación (CSS) y comportamiento (JavaScript)?

**Respuesta**: porque cada parte puede cambiar o fallar sin arrastrar a las otras. Si el script no carga, el contenido sigue legible; si cambias el diseño, no reescribes los textos. Es la base de la mejora progresiva: primero lo mínimo funcional y después las mejoras.

### Pregunta 2

Una persona usa un lector de pantalla y salta de título en título. ¿Qué ocurre si todos los títulos de una página son texto grande sin etiqueta de título?

**Respuesta**: el salto no funciona, porque el lector no reconoce los títulos como tales. Solo ve texto corrido. Las etiquetas HTML expresan significado, no solo aspecto, y las herramientas de apoyo dependen de ese significado.

### Pregunta 3

Calcula la razón de contraste del gris `#767676` sobre blanco y di si cumple el mínimo de 4,5 para texto normal.

**Respuesta**: la luminosidad relativa del gris es 0,1812 y la del blanco es 1. La razón es (1 + 0,05) / (0,1812 + 0,05) = 4,54, que supera 4,5 por poco. Verificación: la función `razon('#767676', '#ffffff')` redondeada a dos decimales da 4,54.

### Pregunta 4

El gris `#777777` es casi igual al anterior. ¿Cumple el mínimo? ¿Qué enseña la comparación?

**Respuesta**: su luminosidad es 0,1845 y la razón es 4,48, así que no llega a 4,5. Una diferencia casi invisible separa cumplir de no cumplir. Conviene dejar margen y no rozar el umbral. Verificación con el mismo código: 4,48.

### Pregunta 5

Dados los documentos ficticios 1 «el formulario accesible usa etiquetas claras», 2 «el contraste del texto debe ser suficiente», 3 «el formulario del portal tiene etiquetas» y 4 «la búsqueda local usa un índice», ¿qué devuelve la consulta «formulario Y etiquetas»?

**Respuesta**: «formulario» aparece en {1, 3} y «etiquetas» en {1, 3}. La intersección es {1, 3}. Verificación: `sorted(idx["formulario"] & idx["etiquetas"])` devuelve `[1, 3]`.

### Pregunta 6

Con los mismos documentos, ¿qué devuelve «formulario O contraste»?

**Respuesta**: la unión de {1, 3} y {2}, es decir, {1, 2, 3}. «O» amplía los resultados; «Y» los reduce. Verificación: `sorted(idx["formulario"] | idx["contraste"])` devuelve `[1, 2, 3]`.

### Pregunta 7

¿Por qué una búsqueda con índice invertido es más rápida que releer todos los documentos en cada consulta?

**Respuesta**: porque el trabajo de partir los textos en palabras se hace una sola vez, al construir el índice. Después, cada consulta solo localiza las listas de las palabras buscadas y las combina. El coste es construir y descargar el índice y mantenerlo al día cuando el contenido cambia.

### Pregunta 8

Si cada persona detecta un problema dado con probabilidad 0,31 de forma independiente, ¿qué probabilidad hay de que lo detecte al menos una de cinco? Comenta el supuesto.

**Respuesta**: 1 − (1 − 0,31)^5 = 0,844 aproximadamente. Verificación: `round(1 - 0.69**5, 3)` da 0,844. El supuesto de independencia y de igual probabilidad no siempre se cumple, y el valor 0,31 debe verificarse en la fuente original. Es un modelo para planificar, no una ley.

### Pregunta 9

Un portal tiene 23 clases previstas y ninguna desarrollada, pero su temario está revisado. ¿Es veraz una barra al 100 %? ¿Qué mostrarías?

**Respuesta**: no es veraz, porque mezcla «temario revisado» con «clase desarrollada». Un indicador honesto diría cero de veintitrés desarrolladas (0/23 = 0), y podría mostrar aparte que las veintitrés fichas están revisadas. Además debe indicar qué no mide.

### Pregunta 10

Una caché offline guarda las páginas de estudio. ¿Qué ventaja y qué riesgo tiene, y qué significa que sea «opcional»?

**Respuesta**: la ventaja es poder leer sin conexión y con más rapidez. El riesgo es mostrar una versión desactualizada sin que la persona lo note. «Opcional» significa que quien estudia decide si activa el guardado y que la página funciona igual sin él. Hace falta una política de renovación y un aviso claro.

### Pregunta 11

¿Por qué una herramienta automática de accesibilidad no basta para dar una página por accesible?

**Respuesta**: detecta fallos mecánicos, como un contraste insuficiente o una imagen sin texto alternativo, pero no puede juzgar si el texto alternativo es útil, si el orden de lectura es lógico o si alguien entiende el contenido. Hacen falta revisión manual con teclado y lectores de pantalla y pruebas con personas.

### Pregunta 12

Explica qué es «mobile-first» y por qué ayuda a decidir qué es esencial.

**Respuesta**: es diseñar primero para la pantalla más pequeña y ampliar después. El móvil obliga a elegir lo imprescindible, y lo que cabe ahí cabe en pantallas mayores. Diseñar al revés, encogiendo una página grande, suele dejar el móvil incómodo.

### Pregunta 13

¿Por qué no basta el color para comunicar información en un gráfico?

**Respuesta**: porque algunas personas no distinguen ciertos colores y porque un lector de pantalla no percibe el color. Hay que apoyar la información con texto, formas o etiquetas, y acompañar el gráfico con una descripción alternativa.

<!-- pie:inicio -->
---

<div align="center">

**[← B74 Infraestructura](../B74/README.md) · [↩ Volver a la guía del bloque B75](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B76 Aprendizaje automático →](../B76/README.md)**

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
