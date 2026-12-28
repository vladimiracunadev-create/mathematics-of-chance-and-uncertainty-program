<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B107

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1271 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1271-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B106 Seguridad personal, estafas, familia y continuidad patrimonial](../B106/README.md) · [↩ Volver a la guía del bloque B107](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B108 Cálculo científico y reproducibilidad numérica →](../B108/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B107](../../assets/diagramas/paginas/curriculum_b107_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Los países y las entidades de los casos son ficticios. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Explica con tus palabras la diferencia entre norma, autoridad y operador. ¿Por qué conviene anotarlas en filas o columnas separadas aunque una misma institución las reúna?

**Respuesta**: la norma es el texto que fija lo permitido; la autoridad es quien vigila su cumplimiento; el operador es quien organiza y vende el juego. Se anotan por separado porque cada una necesita su propia fuente y su propia fecha. Si una sola entidad cumple las tres funciones, se deja constancia de que coinciden, pero no se fusionan en una sola nota.

### Pregunta 2

Una nota dice «en el país X no hay lotería» y su única base es que una búsqueda no dio resultados. ¿Qué error lógico contiene y cómo se reescribe?

**Respuesta**: confunde la ausencia de hallazgos con la ausencia del hecho. Se reescribe como «sin evidencia tras buscar en tales fuentes en tal fecha». Esa fórmula es verdadera, no prejuzga y puede mejorarse con una búsqueda posterior.

### Pregunta 3

Un comunicado de prensa afirma que cierta modalidad fue autorizada, pero no cita el texto legal. ¿En qué estado queda esa jurisdicción para esa modalidad?

**Respuesta**: en «sin evidencia suficiente» o «parcial», con una nota que dice «comunicado de prensa, pendiente de localizar el texto». No se considera autorización documentada, porque falta la fuente primaria.

### Pregunta 4

Una licencia autoriza «puntos de venta autorizados» de un operador. ¿Puede concluirse que autoriza una aplicación móvil?

**Respuesta**: no. El canal es una dimensión independiente del producto y de la jurisdicción. Para afirmarlo hace falta una norma o una condición de licencia que mencione el canal en línea. Sin ese texto, la celda del canal digital queda sin verificar.

### Pregunta 5

En una lotería de 6 de 45, con orden irrelevante, ¿cuántas combinaciones hay?

**Respuesta**: C(45, 6) = 8.145.060. Se calcula como 45·44·43·42·41·40 dividido entre 6·5·4·3·2·1. Verificación: `comb(45, 6)` devuelve 8145060.

### Pregunta 6

En esa misma lotería, ¿cuál es la probabilidad de acertar exactamente tres números?

**Respuesta**: hay C(6, 3) = 20 formas de elegir tres de los seis ganadores y C(39, 3) = 9.139 formas de elegir tres de los treinta y nueve restantes. Los casos favorables son 20·9.139 = 182.780, y la probabilidad es 182.780/8.145.060 ≈ 0,02244, es decir, aproximadamente un caso de cada 44,56. Verificación: `comb(6,3)*comb(39,3)/comb(45,6)` da 0,02244.

### Pregunta 7

Una entidad vende 2.000.000 de boletos a 2 unidades y destina el 50 % de las ventas a premios. ¿Cuál es el retorno medio por boleto? ¿Y si destinara el 55 %?

**Respuesta**: las ventas son 4.000.000. Con el 50 %, los premios suman 2.000.000 y el retorno medio es 1,00 por boleto. Con el 55 %, los premios suman 2.200.000 y el retorno medio es 1,10 por boleto. La diferencia es de 0,10 por boleto. El porcentaje real de un país o de un operador no se calcula: se lee en su reglamento.

### Pregunta 8

En la matriz de ejemplo de veinte celdas hay 6 verificadas, 4 parciales y 10 sin verificar. Calcula la proporción de cada estado y di qué mide.

**Respuesta**: 6/20 = 0,30; 4/20 = 0,20; 10/20 = 0,50. Mide cuánto de la investigación está respaldado por fuentes, no cuán regulado o abierto es un país. Verificación: `[6, 4, 10]` divididos entre 20 dan 0,3; 0,2 y 0,5.

### Pregunta 9

Tres cambios normativos ficticios ocurren el 10 de marzo de 2015, el 1 de julio de 2019 y el 15 de enero de 2023. Calcula los intervalos en días y el total en años aproximados. ¿Qué cautela hay que tener al interpretarlos?

**Respuesta**: los intervalos son 1.574 y 1.294 días; el total es 2.868 días, unos 7,85 años. La cautela es que tres fechas son una muestra muy pequeña y no permiten hablar de un ritmo estable. Además, hay que anotar qué tipo de fecha se usó, por ejemplo la de publicación, para que la comparación sea limpia. Verificación con `date` de Python: `(date(2019,7,1)-date(2015,3,10)).days` da 1574.

### Pregunta 10

¿Por qué una norma «autoriza el producto A» no permite concluir que autoriza el producto B, aunque se parezcan?

**Respuesta**: porque la autorización delimita un perímetro con las palabras de la norma. Extender el alcance por analogía es una inferencia, no un dato. Lo correcto es marcar el producto B como «no cubierto o no verificado» y buscar el texto que lo mencione.

### Pregunta 11

¿Qué información debe llevar la anotación correcta de una norma?

**Respuesta**: la jurisdicción exacta y el nivel de gobierno; el documento y la parte citada; el idioma original de la fuente y si se leyó una traducción; la fecha de publicación, la de entrada en vigor y la de consulta; y el alcance en producto, canal y persona. Sin esos datos, la nota no es trazable.

### Pregunta 12

¿Por qué la fiscalidad y el cobro de premios se tratan en este bloque solo como un cuestionario de preguntas?

**Respuesta**: porque dependen de la jurisdicción, de la fecha y del texto vigente, y cambian con el tiempo. El bloque enseña a formular las preguntas, como si existe retención, si el premio tributa o cuál es el plazo para reclamar, y remite el desarrollo al bloque B102 y a las fuentes oficiales. No ofrece asesoría tributaria personalizada.

<!-- pie:inicio -->
---

<div align="center">

**[← B106 Seguridad personal, estafas, familia y continuidad patrimonial](../B106/README.md) · [↩ Volver a la guía del bloque B107](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B108 Cálculo científico y reproducibilidad numérica →](../B108/README.md)**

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
