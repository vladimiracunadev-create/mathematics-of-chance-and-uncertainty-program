<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B49

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1087 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1087-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B48 Máquinas y juegos electrónicos](../B48/README.md) · [↩ Volver a la guía del bloque B49](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B50 Economía de casinos →](../B50/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B49](../../assets/diagramas/paginas/curriculum_b49_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Los datos son ficticios y las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Explica la diferencia entre identificar, autenticar y autorizar con un ejemplo.

**Respuesta**: identificar es afirmar quién eres, autenticar es demostrarlo (con algo que sabes, tienes o eres) y autorizar es decidir qué puedes hacer una vez demostrado. Ejemplo: una persona introduce su contraseña correcta, así que queda autenticada, pero eso no la autoriza a leer el libro contable de otra cuenta.

### Pregunta 2

¿Por qué una licencia no es un sello universal de calidad? Nombra al menos cuatro datos que debes localizar al leerla.

**Respuesta**: porque es un permiso condicionado que depende de la autoridad, el territorio, el periodo y las obligaciones. Al leerla se anotan quién emite, quién recibe, qué actividades cubre, qué territorios, fechas de inicio y fin y condiciones. Su vigencia debe verificarse en la fuente primaria.

### Pregunta 3

¿Por qué la geolocalización de un cliente debe tratarse como una estimación y no como un hecho?

**Respuesta**: porque las señales (dirección de red, zona horaria, datos de red móvil) pueden ser indirectas o falsearse, por ejemplo con intermediarios. Por eso se combinan varias señales y se mide la confianza del resultado, en lugar de esperar un sí o un no seguro.

### Pregunta 4

Calcula las huellas de una cadena de dos eventos con SHA-256 truncado a 8 caracteres, partiendo de «00000000», para «apertura sesion» y «deposito ficticio 50». Después cambia el segundo a «deposito ficticio 500» y di qué ocurre.

**Respuesta**: cada huella es SHA-256 del texto «previa|evento». La primera es a9d10719 y la segunda dcb0d73e. Con 500 en lugar de 50, la segunda pasa a 79c22a34, y todas las siguientes también cambiarían. Verificación: `hashlib.sha256((prev+"|"+ev).encode()).hexdigest()[:8]`. La cadena no impide editar, pero hace que editar sea detectable.

### Pregunta 5

Un depósito ficticio de 50 sobre saldo 100 llega dos veces con la clave k1, y luego uno de 30 con la clave k2. ¿Cuál es el saldo final con un servidor idempotente y con uno ingenuo?

**Respuesta**: el idempotente deja 100 más 50 más 30, es decir 180, porque ignora la segunda orden con k1. El ingenuo suma 50 dos veces y 30 una vez y llega a 230. La diferencia de 50 es la orden duplicada. Verificación: el diccionario de claves devuelve 150, 150 y 180.

### Pregunta 6

¿Por qué la clave de idempotencia debe generarla quien envía la orden y no el servidor al recibirla?

**Respuesta**: porque el reintento debe llevar la misma clave que el primer intento. Si el servidor generara una clave nueva en cada recepción, vería cada reintento como una orden distinta y duplicaría el efecto.

### Pregunta 7

El libro interno suma 90 (apuntes 50, 30, −20, 40, −10) y un informe externo ficticio suma 115. ¿Qué diferencia hay y qué haces con ella?

**Respuesta**: 115 menos 90 es 25. Se busca un apunte de 25 en el informe que no esté en el libro y se explica su origen con el registro de eventos. La corrección, si procede, es un apunte nuevo con motivo; nunca se edita ni se borra un apunte antiguo para que cuadre. Si no hay explicación, se abre un incidente.

### Pregunta 8

Distingue equidad, integridad y seguridad. ¿Puede un sistema ser íntegro y no equitativo?

**Respuesta**: equidad pregunta si los resultados siguen la distribución anunciada; integridad, si lo registrado coincide con lo ocurrido y no se alteró; seguridad, si personas no autorizadas pueden acceder o modificar. Sí: un generador sesgado cuyos resultados se registran sin alteración es íntegro pero no equitativo.

### Pregunta 9

Un juego de juguete paga 10 con probabilidad 1/20, 2 con probabilidad 3/20 y 1 con probabilidad 1/10, y nada en el resto. Cada intento cuesta 1. ¿Cuál es el retorno esperado y por qué hay que versionar la tabla?

**Respuesta**: 1/20·10 + 3/20·2 + 1/10·1 = 1/2 + 3/10 + 1/10 = 9/10, es decir 0,9 unidades por unidad jugada (90 %). Es un promedio a largo plazo, no una predicción de una sesión. Si la tabla cambia, el retorno cambia, así que cada giro debe registrar con qué versión se calculó. Verificación: `Fraction(1,20)*10 + Fraction(3,20)*2 + Fraction(1,10)` da 9/10.

### Pregunta 10

Llegan 40 peticiones por segundo y cada una tarda 0,25 s. ¿Cuántas hay en curso en promedio y cuántos servidores de 4 simultáneas harían falta como mínimo?

**Respuesta**: por la ley de Little, 40 por 0,25 son 10 peticiones en curso. Con 4 por servidor, 10 entre 4 es 2,5, que se redondea hacia arriba a 3. En la práctica se añade margen para los picos.

### Pregunta 11

Con probabilidad de fallo 0,05 por intento e independencia, ¿cuál es la probabilidad de éxito con uno, dos y tres intentos? ¿Qué límite tiene el cálculo?

**Respuesta**: 0,95; 1 − 0,05² = 0,9975; y 1 − 0,05³ = 0,999875. El límite es la independencia: en una caída real de red todos los intentos fallan juntos. Además, los reintentos solo son seguros si la operación es idempotente.

### Pregunta 12

¿Por qué un certificado de la versión 1.2 de un juego no cubre la versión 1.3, y cómo se hace la comprobación posterior?

**Respuesta**: porque una certificación es una fotografía con alcance y fecha sobre un objeto concreto. La comprobación posterior consiste en verificar, con huellas de código y configuración, que lo que está en funcionamiento coincide con lo examinado.

### Pregunta 13

Ante la frase «el titular podrá ofrecer juegos en el territorio X, salvo donde se determine lo contrario», ¿qué falta para convertirla en un control técnico?

**Respuesta**: falta saber quién determina las excepciones, con qué procedimiento, desde qué fecha y qué áreas concretas excluye. Implementar «todo el territorio X» sería suponer algo que el texto no dice. Hay que verificar con la fuente primaria y su vigencia.

<!-- pie:inicio -->
---

<div align="center">

**[← B48 Máquinas y juegos electrónicos](../B48/README.md) · [↩ Volver a la guía del bloque B49](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B50 Economía de casinos →](../B50/README.md)**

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
