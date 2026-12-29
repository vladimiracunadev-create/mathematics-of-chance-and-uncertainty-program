<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B55

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1702 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1702-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B54 Mercados hípicos](../B54/README.md) · [↩ Volver a la guía del bloque B55](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B56 Deportes: datos →](../B56/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B55](../../assets/diagramas/paginas/curriculum_b55_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, sin mirar las respuestas, y solo después contrasta. Todos los datos son ficticios. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Un cronometrador anota 72,4 segundos cuando el tiempo real fue 72,1 y nadie toca el registro después. ¿Es un dato exacto? ¿Es íntegro?

**Respuesta**: no es exacto, porque no coincide con la realidad, pero sí es íntegro, porque se mantiene tal como se registró. Exactitud e integridad son propiedades distintas. Para medir la primera se contrasta con fuentes independientes; para medir la segunda se revisa la historia del dato.

### Pregunta 2

Clasifica como hecho, indicio, hipótesis o conclusión: (a) «el registro dice 65,0 segundos»; (b) «ese tiempo es muy distinto al de los demás»; (c) «el reloj arrancó tarde»; (d) «el reloj arrancó tarde, porque se comprobó contra la fotografía de llegada y la diferencia coincide».

**Respuesta**: (a) hecho, porque se observa en el registro. (b) indicio, porque apunta a algo sin probarlo. (c) hipótesis, porque es una explicación posible aún no contrastada. (d) conclusión, porque la hipótesis se contrastó con una prueba que podía haberla refutado.

### Pregunta 3

Tres registros se encadenan con SHA-256, cada uno con la huella del anterior. Si se altera el segundo, ¿qué huellas cambian y cuáles no?

**Respuesta**: la primera no cambia, porque no depende del segundo. Cambian la segunda y la tercera, porque la tercera incluye la huella de la segunda. Verificación con los registros del ejemplo 1: las huellas originales empiezan por b47531c3865d, e632243fca02 y dcdc0723975d; tras la alteración, por b47531c3865d, 3a9cf79c3e58 y 3ebdccc1d325.

### Pregunta 4

¿Qué no puede decir una huella criptográfica aunque detecte un cambio?

**Respuesta**: no dice quién hizo el cambio ni por qué, ni si el dato original era correcto. Solo señala que algo cambió desde que se calculó. Para atribuir una acción hacen falta registros de acceso, y aun así identifican una cuenta, no necesariamente una persona.

### Pregunta 5

En once tiempos ficticios, diez están entre 71,5 y 72,4 segundos y uno vale 65,0. Con la puntuación z clásica sale unos −2,99 y con la medida robusta unos −15,51. ¿Por qué la robusta separa mejor al valor extremo?

**Respuesta**: porque la media y la desviación típica se calculan incluyendo al propio valor extremo, y este las deforma: sube la desviación y mueve la media, lo que disimula su lejanía. La mediana y la MAD ignoran los extremos, de modo que la referencia no se contamina. Verificación: con la media de 71,318 y la desviación de 2,115 resulta −2,99; con la mediana 71,9 y la MAD 0,3 resulta −15,51 usando el factor 0,6745.

### Pregunta 6

Un detector tiene sensibilidad del 95 % y tasa de falsos positivos del 2 %. Se aplica a 10.000 carreras y la tasa base es del 1 %. ¿Qué proporción de las alertas es real?

**Respuesta**: aciertos esperados: 10.000 × 0,01 × 0,95 = 95. Falsas alarmas: 10.000 × 0,99 × 0,02 = 198. Alertas totales: 293. Proporción real: 95 / 293 ≈ 0,324, es decir, algo menos de un tercio. Aun con un detector bueno, dos de cada tres alertas son falsas porque lo buscado es poco frecuente.

### Pregunta 7

Con el detector del ejemplo 3 (sensibilidad 90 %, falsos positivos 5 %, tasa base 0,002), ¿cuántas alertas esperas en 1.000 carreras y cuántas son reales?

**Respuesta**: aciertos 1.000 × 0,002 × 0,9 = 1,8; falsas alarmas 1.000 × 0,998 × 0,05 = 49,9; en total 51,7 alertas, de las cuales unas 1,8 son reales, cerca del 3,5 %. Verificación: 1,8 / 51,7 = 0,0348.

### Pregunta 8

Un auditor revisa 2.000 comparaciones independientes con un umbral que se supera el 1 % de las veces por azar. Obtiene 23 alertas. ¿Es una cantidad llamativa?

**Respuesta**: no necesariamente. El azar ya predice 2.000 × 0,01 = 20 alertas, así que 23 está muy cerca de lo esperado. Es el problema de las comparaciones múltiples: al mirar muchas cosas, algunas salen raras por casualidad. Lo que merece atención sería una cifra muy superior a la esperada o un patrón repetido en el mismo punto.

### Pregunta 9

De 500 carreras, 300 tienen cronometraje electrónico y en ellas hay 9 con tiempos anómalos. ¿Cuál es la cifra honesta que debe publicarse y por qué no es 9 / 500?

**Respuesta**: 9 / 300 = 3 % de las carreras evaluables, y 200 / 500 = 40 % de las carreras no pudo evaluarse. Dividir entre 500 da 1,8 %, que mezcla dos poblaciones y trata las 200 sin datos como si estuvieran limpias. La ausencia de datos no es ausencia de problemas, y tampoco permite suponer que en esas 200 habría el mismo 3 %.

### Pregunta 10

Reescribe sin atribuir intención: «Se amañó el resultado del caballo B».

**Respuesta**: una versión defendible es «la hoja de resultados sitúa al caballo B en segundo lugar y el registro de la fotografía de llegada lo sitúa en tercero; la discrepancia está pendiente de verificación». Describe lo observado, no afirma una acción ni una intención y pide los datos que faltan, como la historia de versiones de ambos registros.

### Pregunta 11

¿Por qué una revisión humana que solo confirma lo que dice el sistema no es una verdadera revisión?

**Respuesta**: porque, en la práctica, la decisión la toma el sistema. Es el sesgo de automatización. Una revisión real exige escribir hipótesis alternativas, buscar datos que las distingan, anotar también lo que no confirma la alerta y poder cerrar el caso. Ocultar la identidad de las personas implicadas en la primera revisión ayuda a que el juicio no se contamine.

### Pregunta 12

¿Qué diferencia hay entre el papel del auditor y el del organismo competente, y por qué conviene verificar quién es el competente en cada caso?

**Respuesta**: el auditor describe lo que encontró, con su método y sus límites; el organismo competente investiga, decide y, si procede, sanciona. Quién es competente depende de la jurisdicción, del tipo de irregularidad y de la fecha, de modo que debe confirmarse en la norma vigente y en la fuente primaria, no en una regla leída en otro lugar.

### Pregunta 13

¿Por qué una cuenta compartida de acceso a un sistema de resultados debilita una auditoría?

**Respuesta**: porque impide saber quién hizo cada cambio. Un registro de accesos solo atribuye acciones a cuentas, y si varias personas usan la misma, la trazabilidad se rompe. El principio de privilegio mínimo y las cuentas individuales permiten que cada modificación pueda revisarse y, si es legítima, explicarse.

<!-- pie:inicio -->
---

<div align="center">

**[← B54 Mercados hípicos](../B54/README.md) · [↩ Volver a la guía del bloque B55](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B56 Deportes: datos →](../B56/README.md)**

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
