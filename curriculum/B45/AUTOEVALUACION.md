<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B45

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2662 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2662-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B44 Loterías de Europa](../B44/README.md) · [↩ Volver a la guía del bloque B45](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B46 Casinos y ruleta →](../B46/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B45](../../assets/diagramas/paginas/curriculum_b45_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Los casos son ficticios; ninguna pregunta describe un país real. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Un informe dice: «en el país se permite la lotería». El país es una federación. ¿Qué hay que preguntar antes de aceptar la frase?

**Respuesta**: hay que preguntar de qué nivel de gobierno procede la regla y si vale en todos los estados o territorios. En una federación las competencias pueden repartirse entre el nivel nacional y los estados, de modo que la frase puede ser cierta en unos y falsa en otros. Lo correcto es nombrar el estado y la norma, con su fecha, y verificarlo en fuente primaria.

### Pregunta 2

Enumera las cuatro preguntas del método de lectura de una jurisdicción y di qué documento sirve para responder cada una.

**Respuesta**: quién decide (organigrama o texto de competencias del regulador), qué texto rige (la norma vigente con su fecha de consulta), qué controles hay (condiciones de licencia, reglamentos y guías del regulador) y qué prueba lo anterior (informes oficiales, auditorías y datos comprobables). Si alguna no tiene respuesta con fuente, se anota «por verificar».

### Pregunta 3

Un operador es de propiedad estatal, pero lo que no se reparte en premios entra en una cuenta general. Otro es privado y destina un porcentaje fijo a un fin social. ¿Cuál es «público»?

**Respuesta**: la pregunta está mal planteada, porque «público» puede referirse a la propiedad del operador, al origen de la autorización, al destino de los fondos o a la supervisión. El primero es público por propiedad y el segundo, en parte, por destino. Conviene responder papel por papel: operador, autoridad y beneficiario.

### Pregunta 4

Calcula cuántas combinaciones tiene un juego de elegir 5 números entre 30, sin orden, y la probabilidad de acertar con un boleto.

**Respuesta**: el número de combinaciones es C(30, 5) = 30·29·28·27·26 / 120 = 142.506, y la probabilidad es 1/142.506, aproximadamente 0,00000702. Verificación: `math.comb(30, 5)` devuelve 142506.

### Pregunta 5

En el juego de 6 números entre 45 (8.145.060 combinaciones), se venden 8.145.060 boletos elegidos al azar de manera independiente. ¿Es seguro que habrá un ganador?

**Respuesta**: no. El número esperado de acertantes es 1, pero la probabilidad de que haya al menos uno es 1 − (1 − 1/8.145.060)^8.145.060, que vale aproximadamente 0,6321. Los boletos al azar se repiten entre sí y dejan combinaciones sin cubrir. Verificación en Python: `1 - (1 - 1/8145060)**8145060` da 0,6321 redondeado a cuatro cifras.

### Pregunta 6

Un rasca ficticio vende 1.000.000 de boletos a 2 unidades. Premia 200.000 boletos con 2, 60.000 con 5, 20.000 con 10, 1.000 con 100 y 50 con 1.000. Calcula el RTP y la proporción de boletos premiados.

**Respuesta**: el dinero jugado es 2.000.000 y el repartido es 400.000 + 300.000 + 200.000 + 100.000 + 50.000 = 1.050.000, de modo que el RTP es 0,525, es decir, 52,5 %. Los boletos premiados son 281.050, o sea el 28,105 % de la tirada. Son dos medidas distintas: una cuenta dinero y la otra cuenta boletos.

### Pregunta 7

Explica con tus palabras por qué el RTP no es una promesa para una persona concreta.

**Respuesta**: el RTP es un promedio sobre una cantidad enorme de jugadas. Un grupo pequeño de jugadas puede quedar muy por encima o muy por debajo. En el ejemplo de mil boletos con RTP de 48,5 %, el retorno esperado es 485 unidades, con una desviación típica de unas 113,8, y en una simulación de 2.000 series los resultados fueron desde 210 hasta 957. El promedio describe el conjunto, no cada serie.

### Pregunta 8

En una bolsa común, el nivel superior recibe el 40 % de un fondo que es el 50 % de unas ventas de 10.000.000. ¿Cuánto recibe cada acertante si hay 4?

**Respuesta**: el fondo es 5.000.000 y el nivel superior 2.000.000. Con 4 acertantes, cada uno recibe 2.000.000 / 4 = 500.000 unidades. Verificación: `10_000_000*0.5*0.4/4` da 500000.0. Si el medio dice «el premio será de 2.000.000», habría que preguntar si es garantizado o una estimación.

### Pregunta 9

Una puntuación da 34 a la jurisdicción A y 36 a la B con ciertos pesos. Con pesos iguales, ambas suman 14. ¿Qué enseña esto?

**Respuesta**: que el orden depende de los pesos y que los pesos son una decisión subjetiva. Una puntuación única oculta esa decisión. Es mejor presentar la cuadrícula completa, con las celdas vacías marcadas «por verificar», y decir para qué pregunta importa cada criterio. Verificación: 3·4+2·5+2·3+3·2 = 34; 3·3+2·2+2·4+3·5 = 36; 4+5+3+2 = 14 y 3+2+4+5 = 14.

### Pregunta 10

Para cinco islas imaginarias solo se encontró texto legal de dos. ¿Cuál es la conclusión honesta?

**Respuesta**: «dos descritas y tres sin evidencia consultada», no «tres sin regulación». Hay que distinguir entre evidencia ausente, que es no haber encontrado nada, y evidencia negativa, que es una fuente fiable que afirma que algo no existe. Se anota dónde se buscó y qué quedó pendiente.

### Pregunta 11

Una nota sin autor afirma que una reforma redujo las ventas. ¿Qué tres tipos de afirmación contiene y cómo se comprueba cada uno?

**Respuesta**: contiene un hecho legal (que la reforma existe, se comprueba en el texto y su fecha), un hecho estadístico (que las ventas bajaron, se comprueba con una serie publicada por una fuente primaria) y una causa (que bajaron por la reforma, que es una interpretación y exige comparar con periodos anteriores y descartar otras explicaciones). Una fuente sin autor, sola, no sostiene ninguna.

### Pregunta 12

¿Por qué se trata a Taiwán en este bloque como ámbito regulatorio propio, y qué debe quedar claro al hacerlo?

**Respuesta**: porque el bloque es documental y la unidad de análisis es la regulación del juego, no la soberanía. Debe quedar claro que se hace por método y que no implica tomar posición en ningún debate político. La misma disciplina se aplica a cualquier territorio con estatus discutido.

### Pregunta 13

¿Qué diferencia hay entre una licencia y una autorización puntual, y cómo se comprueba si un operador la tiene?

**Respuesta**: una licencia es una habilitación con condiciones, normalmente de alcance general y duración definida; una autorización puede ser puntual, por ejemplo para un evento. El alcance real se comprueba en el registro oficial del regulador, con la fecha de la consulta, y no en el anuncio del operador.

<!-- pie:inicio -->
---

<div align="center">

**[← B44 Loterías de Europa](../B44/README.md) · [↩ Volver a la guía del bloque B45](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B46 Casinos y ruleta →](../B46/README.md)**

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
