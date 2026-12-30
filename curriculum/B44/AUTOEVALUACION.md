<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B44

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1937 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1937-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B43 Loterías de América](../B43/README.md) · [↩ Volver a la guía del bloque B44](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B45 Loterías de Asia y Oceanía →](../B45/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B44](../../assets/diagramas/paginas/curriculum_b44_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Los formatos, precios y premios son ficticios. Las verificaciones numéricas se comprobaron con Python. Las preguntas sobre normas reales no tienen una cifra única: piden método y fuente primaria vigente.

### Pregunta 1

Explica con tus palabras las tres capas con las que se ordena una lotería europea y pon un ejemplo de pregunta que pertenezca a cada una.

**Respuesta**: la primera capa es la coordinación entre países, que trata de lo que se acuerda cuando un juego se vende en varios territorios; una pregunta típica es «¿qué reglas del juego son comunes?». La segunda es la regla nacional o regional, que trata de quién puede ofrecer el juego y bajo qué límites; una pregunta típica es «¿qué autoridad controla y con qué licencia?». La tercera es el operador y su producto, que trata del reglamento, la tabla de premios y el precio; una pregunta típica es «¿cuál es el RTP?». Un mismo hecho vive en una sola capa, y conviene no atribuirlo a otra.

### Pregunta 2

Un documento afirma: «Europa prohíbe tal práctica». ¿Qué tres preguntas harías antes de aceptarlo?

**Respuesta**: ¿qué texto lo prohíbe, de qué nivel (nacional, regional o acuerdo entre operadores) y de qué fecha? Casi siempre la frase simplifica: lo prohíben ciertos Estados, no «Europa» como legislador único. Sin texto, nivel y fecha, la afirmación queda como «no verificada».

### Pregunta 3

Calcula cuántas combinaciones tiene un juego ficticio de seis números elegidos entre 49.

**Respuesta**: son 49·48·47·46·45·44 dividido entre 6·5·4·3·2·1, que da 13.983.816. Verificación: `comb(49, 6)` devuelve 13983816. La probabilidad de acertar los seis es uno entre ese número.

### Pregunta 4

Un formato ficticio elige cinco números entre 50 y dos entre 12. ¿Cuántas combinaciones tiene y cuántas veces más que el formato de la pregunta 3?

**Respuesta**: $\binom{50}{5}$ = 2.118.760 y $\binom{12}{2}$ = 66; el producto es 139.838.160. El cociente con 13.983.816 es 10, es decir, diez veces más combinaciones, y la probabilidad de acertar todo baja a la décima parte. Verificación: `comb(50,5)*comb(12,2)` da 139838160.

### Pregunta 5

En el juego de seis entre 49 con boleto de 1 unidad, premios de 10, 100 y 2.500 unidades por tres, cuatro y cinco aciertos, calcula el RTP.

**Respuesta**: los casos son 246.820, 13.545 y 258. Los valores esperados son 0,1765, 0,0969 y 0,0461, y suman 0,3195, es decir, un RTP de aproximadamente el 31,9 %. Verificación: la suma de `comb(6,k)*comb(43,6-k)/comb(49,6)*premio` da 0,3195.

### Pregunta 6

¿Por qué no se puede decir que un RTP del 32 % «le pasará» a quien compre un boleto?

**Respuesta**: porque el RTP es un promedio a largo plazo sobre muchísimos boletos. Un boleto concreto casi siempre devuelve cero o un premio pequeño, y rara vez uno grande. El RTP describe el diseño del juego, no el resultado de una persona.

### Pregunta 7

Se venden 20 millones de boletos al azar en el juego de seis entre 49. ¿Cuál es el número esperado de ganadores del premio mayor y la probabilidad de que no haya ninguno?

**Respuesta**: el número esperado es 20.000.000 entre 13.983.816, o sea, 1,43. Con Poisson, la probabilidad de cero ganadores es e elevado a −1,43, que da 0,239, en torno al 24 %. Verificación: `exp(-20_000_000/comb(49,6))` devuelve 0,239. Límite: el modelo supone boletos independientes y uniformes, y en la realidad muchas personas eligen números parecidos.

### Pregunta 8

Con solo 5 millones de boletos en el mismo juego, ¿qué cambia en la pregunta anterior y qué enseña?

**Respuesta**: el número esperado baja a 0,358 y la probabilidad de que nadie acierte sube a 0,699, cerca del 70 %. Enseña que la acumulación del bote es una consecuencia matemática de vender pocos boletos frente al número de combinaciones, no un hecho misterioso.

### Pregunta 9

¿Qué diferencia hay entre una fuente primaria, una secundaria y una terciaria? Da un ejemplo de cada una.

**Respuesta**: la primaria es el documento original, como el texto oficial de una norma o el reglamento de un juego. La secundaria es un análisis sobre documentos primarios, como un artículo académico. La terciaria resume fuentes secundarias, como una enciclopedia. Para afirmar un dato jurídico se usa la primaria y se contrasta con la secundaria.

### Pregunta 10

Una ficha dice que el país X «protege mejor al jugador» que el país Y porque su norma prevé más medidas. ¿Qué error hay y cómo se corrige?

**Respuesta**: salta de lo que la norma **prevé** a lo que el sistema **logra**. Entre ambos hay un escalón intermedio: lo que la autoridad **aplica**. Se corrige escribiendo «prevé más medidas», que es un hecho citado si está en el texto, y dejando la eficacia como «no verificada» hasta contar con datos de aplicación y de resultados.

### Pregunta 11

¿Cuál es la diferencia entre concesión y licencia, y por qué no basta con la etiqueta?

**Respuesta**: en una concesión el Estado cede a una entidad el derecho de explotar una actividad, normalmente con exclusividad y con condiciones. En una licencia se concede un permiso que podría darse a varios. Pero dos textos con la misma etiqueta pueden diferir mucho, así que hay que leer objeto, duración, obligaciones, control y causas de extinción.

### Pregunta 12

¿Por qué la fiscalidad se remite a B102 y no se explica con cifras en este bloque?

**Respuesta**: porque depende de la jurisdicción, de la fecha y de la situación de cada persona, y un dato fiscal sin esas referencias no sirve. Dar cifras sería además asesoría fiscal personalizada, que el programa no ofrece. Lo que sí se hace es formular las preguntas: quién tributa, qué se grava, a qué nivel y con qué texto vigente.

### Pregunta 13

¿Puede una inteligencia artificial o un ordenador cuántico predecir el resultado de un sorteo genuinamente aleatorio?

**Respuesta**: no. Si el sorteo es genuinamente aleatorio, no hay patrón que explotar. La estadística sirve para describir probabilidades y para auditar procedimientos, no para predecir un resultado concreto.

<!-- pie:inicio -->
---

<div align="center">

**[← B43 Loterías de América](../B43/README.md) · [↩ Volver a la guía del bloque B44](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B45 Loterías de Asia y Oceanía →](../B45/README.md)**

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
