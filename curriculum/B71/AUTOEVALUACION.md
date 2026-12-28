<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B71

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

**[← B70 Impacto social y salud](../B70/README.md) · [↩ Volver a la guía del bloque B71](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B72 Datos e ingeniería →](../B72/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B71](../../assets/diagramas/paginas/curriculum_b71_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Una pieza tiene disponibilidad 0,999. ¿Cuántas horas al año se espera que esté caída?

**Respuesta**: un año tiene 365 por 24, es decir 8.760 horas. La parte caída es 1 menos 0,999, o sea 0,001. Entonces 8.760 por 0,001 da 8,76 horas, unos 525,6 minutos. Verificación: `365*24*(1-0.999)` da 8,76.

### Pregunta 2

Una petición necesita tres piezas en serie, cada una con disponibilidad 0,999. ¿Cuál es la disponibilidad conjunta?

**Respuesta**: en serie deben funcionar todas, así que se multiplican: 0,999 elevado a 3, aproximadamente 0,997003. La caída esperada sube a unos 1.575 minutos al año. Cada dependencia añadida resta disponibilidad. Verificación: `0.999**3`.

### Pregunta 3

Dos copias independientes de una pieza con disponibilidad 0,999 funcionan en paralelo, y basta con una. ¿Qué disponibilidad se obtiene y qué supuesto se hace?

**Respuesta**: fallan ambas a la vez con probabilidad 0,001 por 0,001, que es 0,000001. La disponibilidad es 1 menos eso, 0,999999. El supuesto es que los fallos son independientes. Si comparten causa, como el mismo centro de datos, el resultado es optimista. Verificación: `1-(1-0.999)**2`.

### Pregunta 4

Explica con un ejemplo la diferencia entre una operación idempotente y una que no lo es.

**Respuesta**: una operación es idempotente si aplicarla varias veces tiene el mismo efecto que aplicarla una. «Poner el saldo en 50» lo es. «Sumar 10 al saldo» no lo es, porque cada repetición cambia el resultado. Para volver segura la segunda se adjunta una clave única y se descartan las órdenes ya vistas.

### Pregunta 5

En una simulación con semilla 7, mil operaciones de 10 unidades y pérdida de respuesta con probabilidad 0,3, ¿qué se obtiene sin y con clave de idempotencia?

**Respuesta**: sin clave hubo 1.490 aplicaciones y 14.900 unidades. Con clave, 1.000 aplicaciones y 10.000 unidades. Lo esperado sin protección es cerca de 1.000 dividido entre 0,7, unas 1.430 aplicaciones, coherente con 1.490. Verificación: ejecutar el código del ejemplo 2 del bloque.

### Pregunta 6

Un cliente reintenta cinco veces con espera inicial de 0,1 segundos, doblándola cada vez. ¿Cuánto espera en total?

**Respuesta**: las esperas son 0,1, 0,2, 0,4, 0,8 y 1,6, que suman 3,1 segundos. Ese dato debe caber en el plazo total prometido a quien llama. Verificación: `sum(0.1*2**k for k in range(5))` da 3,1 salvo redondeo.

### Pregunta 7

Un módulo recibe una dependencia entrante y emite tres. Calcula su inestabilidad e interprétala.

**Respuesta**: Ca es 1 y Ce es 3. I = Ce/(Ca+Ce) = 3/4 = 0,75. Es bastante inestable: depende de mucho y casi nadie depende de él, así que es fácil de cambiar pero sensible a los cambios de sus dependencias. Conviene que contenga lo cambiante y no las reglas centrales.

### Pregunta 8

Con N = 3 copias, ¿garantizan R = 2 y W = 2 que una lectura vea la última escritura? ¿Y R = 1, W = 1?

**Respuesta**: la condición es R + W > N. Con 2 + 2 = 4 > 3 se cumple, así que toda lectura toca al menos una copia con la última escritura. Con 1 + 1 = 2, no se cumple y puede leerse un dato viejo. La segunda opción es más rápida pero ofrece menos garantía.

### Pregunta 9

¿Qué diferencia hay entre un comando, un evento y una consulta?

**Respuesta**: un comando es una petición que cambia el estado y puede ser rechazada, por ejemplo «registrar experimento». Un evento es un hecho ya ocurrido, como «experimento registrado», y no se rechaza. Una consulta es una pregunta que no modifica nada. Los comandos suelen nombrarse en imperativo y los eventos en pasado.

### Pregunta 10

¿Por qué un monolito modular puede ser mejor que tres servicios para un equipo de tres personas?

**Respuesta**: separar en servicios compra independencia de despliegue pero añade red, versiones, fallos parciales y trabajo operativo. Un equipo pequeño suele aprovechar poco esa independencia y sufrir mucho ese coste. Un monolito modular mantiene límites claros con menos complejidad, y se deja anotada en un ADR la señal que obligaría a extraer un servicio.

### Pregunta 11

¿Qué debe contener un ADR útil?

**Respuesta**: el contexto, la decisión tomada, las alternativas consideradas y las consecuencias aceptadas, incluyendo lo que se sacrifica, y una señal para revisarla. Un ADR que solo elogia la decisión no cumple su función, porque lo que se olvida con el tiempo es el porqué y lo descartado.

### Pregunta 12

¿Qué hace reproducible a un experimento de simulación, y qué prueba sencilla lo comprueba?

**Respuesta**: fijar la semilla del generador, la configuración completa, la versión del código y el entorno. Una prueba sencilla es reiniciar la semilla 42 y comprobar que se obtienen los mismos números (0,6394, 0,025 y 0,275 con cuatro decimales), y calcular una huella de la configuración para etiquetar cada resultado. Si cambia un carácter de la configuración, la huella cambia.

### Pregunta 13

En una arquitectura en capas, ¿hacia dónde deben apuntar las dependencias y qué señal de alarma existe?

**Respuesta**: hacia el dominio, que contiene las reglas estables y no depende de nadie. La señal de alarma es que el dominio importe algo de la base de datos o de la pantalla: la flecha va al revés y el núcleo queda atado a un detalle técnico, lo que impide probar el cálculo por separado.

<!-- pie:inicio -->
---

<div align="center">

**[← B70 Impacto social y salud](../B70/README.md) · [↩ Volver a la guía del bloque B71](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B72 Datos e ingeniería →](../B72/README.md)**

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
