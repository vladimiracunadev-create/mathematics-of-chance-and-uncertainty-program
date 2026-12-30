<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B73

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2066 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2066-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B72 Datos e ingeniería](../B72/README.md) · [↩ Volver a la guía del bloque B73](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B74 Infraestructura →](../B74/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B73](../../assets/diagramas/paginas/curriculum_b73_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todas las cifras son ficticias.

### Pregunta 1

En una transferencia de 120,00 de A a B, ¿qué asientos se anotan y cuánto suman?

**Respuesta**: se anotan menos 120,00 en A y más 120,00 en B. Suman cero, y por eso el total del sistema no cambia. Verificación: -12000 + 12000 = 0.

### Pregunta 2

A tiene 500,00 y B 300,00. Tras transferir 120,00 de A a B, ¿qué saldos hay y cuál es el total?

**Respuesta**: A queda con 380,00 y B con 420,00; el total es 800,00, igual que antes (500 + 300 = 380 + 420). Se comprobó con `sqlite3`: 38000 y 42000 céntimos.

### Pregunta 3

¿Qué significa atomicidad? Pon un ejemplo de qué pasa si falta.

**Respuesta**: Que un grupo de pasos se aplica entero o no se aplica. Si falta y el sistema se corta tras restar en A y antes de sumar en B, esos importes desaparecen. Con una transacción, el corte provoca un rollback y los saldos vuelven al estado anterior.

### Pregunta 4

¿Por qué el dinero se guarda en céntimos enteros y no como decimal de coma flotante?

**Respuesta**: Porque muchos decimales no se representan exactamente en binario. Verificación: en Python `0.1 + 0.2` da `0.30000000000000004`, mientras que `10 + 20` en céntimos da exactamente 30. Los errores se acumulan y rompen los invariantes.

### Pregunta 5

El saldo es 100,00 y llegan dos retiradas de 80,00 que leen el saldo antes de escribir. ¿Cuál es el saldo final y qué falla?

**Respuesta**: El saldo final es 20,00 (10000 − 8000 = 2000 escrito dos veces). Falla el aislamiento: es una actualización perdida, porque se entregaron 160,00 y solo se descontaron 80,00. Una actualización condicional atómica rechazaría la segunda.

### Pregunta 6

Nombra tres defensas contra una condición de carrera y un riesgo de cada una.

**Respuesta**: Bloqueo (riesgo: interbloqueo o esperas largas), actualización condicional en una sola sentencia (riesgo: hay que diseñar bien la condición) y control optimista con versión (riesgo: reintentos si hay mucha contención).

### Pregunta 7

Un cliente envía tres veces el cobro de 25,00 con la misma clave de idempotencia. ¿Cuánto se cobra?

**Respuesta**: Se cobra 25,00 una sola vez; las tres respuestas son iguales. Sin clave serían 75,00 (3 × 2500 = 7500 céntimos). Para que funcione, comprobar y guardar la clave debe hacerse en la misma transacción.

### Pregunta 8

¿Qué hacer si la misma clave de idempotencia llega con un importe distinto?

**Respuesta**: Rechazarla como conflicto y no ejecutar nada, porque probablemente es un error del cliente. Aceptarla con el nuevo importe cambiaría el significado de una orden ya procesada.

### Pregunta 9

Libro: t1 1000, t2 2500, t3 700, t4 1800. Procesador: t1 1000, t2 2500, t4 1800, t5 900. Banco: t1 1000, t2 2400, t4 1800. ¿Qué diferencias hay?

**Respuesta**: Tres casos abiertos: t2 difiere en el banco (2400 frente a 2500), t3 solo está en el libro y t5 solo está en el procesador. t1 y t4 están conciliados. Cada caso se investiga: puede ser retraso, comisión o error.

### Pregunta 10

¿Por qué no basta con que los totales cuadren para decir que dos listas están conciliadas?

**Respuesta**: Porque dos errores de signo contrario pueden compensarse. Ejemplo: un pago de 100 de más y otro de 100 de menos dejan el mismo total. Hay que comparar línea por línea por identificador.

### Pregunta 11

Se anotó por error un pago de 120,00. ¿Cómo se corrige sin perder la historia?

**Respuesta**: Se añade un reverso de menos 120,00, que anula el efecto, y después el asiento correcto. No se edita ni se borra la fila original, para conservar el rastro de auditoría.

### Pregunta 12

Tres entradas encadenadas por huellas: al cambiar 30,00 por 35,00 en la segunda, ¿qué huellas cambian?

**Respuesta**: Cambian la segunda (de 09ae485f a 3455cf11) y la tercera (de 9cb14ab7 a 70c64a19); la primera no, porque no depende de las posteriores. Se detecta el cambio, pero no se impide.

### Pregunta 13

Reparte 100 céntimos entre tres cuentas sin perder ninguno.

**Respuesta**: 100 entre 3 da 33 y resto 1. Con una regla fija, por ejemplo dar el resto por orden de identificador, queda 34, 33 y 33; la suma es 100. Dar 33 a cada una perdería un céntimo.

### Pregunta 14

¿Qué garantiza ACID y qué no?

**Respuesta**: Garantiza, dentro de una transacción, atomicidad, consistencia respecto a las reglas declaradas, aislamiento (según el nivel) y durabilidad. No garantiza que una regla de negocio esté bien escrita ni evita que el cliente repita una orden.

### Pregunta 15

¿Por qué la entrega «al menos una vez» exige un receptor idempotente?

**Respuesta**: Porque el mensaje puede llegar repetido tras un reintento. Si el receptor no reconoce los duplicados, aplicará el efecto varias veces. El inbox y la idempotencia convierten los duplicados en inofensivos.

### Pregunta 16

¿Qué debe registrar un buen rastro de auditoría y qué no debe guardar?

**Respuesta**: Debe registrar qué se hizo, quién, cuándo y bajo qué autorización, con identificadores opacos. No debe guardar datos personales ni números completos de tarjeta o cuenta si no son estrictamente necesarios.

<!-- pie:inicio -->
---

<div align="center">

**[← B72 Datos e ingeniería](../B72/README.md) · [↩ Volver a la guía del bloque B73](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B74 Infraestructura →](../B74/README.md)**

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
