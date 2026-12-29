<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B72

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1853 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1853-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B71 Arquitectura de software](../B71/README.md) · [↩ Volver a la guía del bloque B72](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B73 Sistemas transaccionales →](../B73/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B72](../../assets/diagramas/paginas/curriculum_b72_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python y el módulo `sqlite3`.

### Pregunta 1

Un CSV usa punto y coma como separador y trae el valor `12,50` en la columna de monto. ¿Qué ocurre si el lector espera coma como separador de campos y por qué importa declarar el formato?

**Respuesta**: el lector partiría `12,50` en dos campos y desordenaría la fila. Un CSV no dice nada sobre sí mismo: hay que declarar separador, coma decimal, codificación, formato de fecha y significado de los vacíos. Leer un CSV es interpretar, no solo cargar.

### Pregunta 2

Un campo de monto llega vacío. ¿Conviene convertirlo en cero? Justifica.

**Respuesta**: no. Cero es una medida; vacío es ausencia de medida. Convertirlo en cero baja las medias y esconde que faltaban datos. Se mantiene como ausencia y se decide con criterio, dejando la decisión escrita.

### Pregunta 3

Un archivo tiene 1.000.000 de filas y 10 columnas de 8 bytes. Una consulta usa 2 columnas. ¿Cuántos megabytes lee un formato columnar frente a uno por filas, sin compresión?

**Respuesta**: el total es 1.000.000 × 10 × 8 = 80 millones de bytes, es decir 80 MB. El formato columnar lee 1.000.000 × 2 × 8 = 16 MB, el 20 %. El formato por filas recorre los 80 MB. Es un orden de magnitud: los formatos reales añaden compresión y metadatos. Verificación: `1_000_000*2*8/1e6` da `16.0`.

### Pregunta 4

Con clientes Ana, Beto y Carla y cinco pedidos (Ana: 100, 50, 70; Beto: 200, 30), ¿qué devuelve una unión externa por la izquierda desde clientes con conteo y suma por cliente? ¿Y una unión interna?

**Respuesta**: la externa devuelve Ana 3 pedidos y 220, Beto 2 y 230, Carla 0 y 0 (usando `coalesce` para el vacío de la suma). La interna omite a Carla en silencio. Verificación: la consulta en SQLite dio exactamente esas filas.

### Pregunta 5

Para los pedidos de Ana ordenados por fecha (100, 50, 70), ¿cuáles son el acumulado y el monto anterior con funciones de ventana?

**Respuesta**: los acumulados son 100, 150 y 220; el monto anterior es vacío, 100 y 50. La ventana conserva todas las filas y añade columnas, a diferencia de la agrupación. El último acumulado, 220, coincide con el total agrupado, una prueba de consistencia.

### Pregunta 6

¿Qué pasa al insertar un pedido de un cliente inexistente con las claves foráneas activadas? ¿Qué protege?

**Respuesta**: el motor lanza un error de restricción de clave foránea (`FOREIGN KEY constraint failed` en SQLite). Protege la integridad referencial e impide pedidos huérfanos que contaminarían los resúmenes.

### Pregunta 7

En una tabla de 7 filas de sensores hay un duplicado exacto, un nulo y un valor -999 que significa «sin dato». ¿Qué dan `count(*)`, `count(valor)` y `count(distinct id)`?

**Respuesta**: 7, 6 y 6. `count(valor)` ignora el nulo; `count(distinct id)` es 6 porque el id 2 aparece dos veces, lo que delata el duplicado. Verificación: el resultado en SQLite fue `(7, 6, 6)`.

### Pregunta 8

Con esas mismas lecturas, ¿cuánto vale la media ingenua, la media sin el centinela y la media sin centinela ni duplicado?

**Respuesta**: la ingenua es aproximadamente -149,23, absurda para temperaturas. Sin el centinela, con cinco valores, es 20,72. Quitando además el duplicado, con cuatro valores (20,5; 21; 22,1; 19), es 82,6 / 4 = 20,65. Cada defecto mueve la cifra, unos con estruendo y otros con discreción.

### Pregunta 9

Una fuente tiene 10 registros. La primera carga incremental ve hasta el 6 y la segunda hasta el 9. ¿Cuántas filas trae cada una y qué da una tercera ejecución?

**Respuesta**: la primera trae 6 (marca 0), la segunda trae 3 (marca 6: los registros 7, 8 y 9) y la tercera no trae nada (marca 9). La salida vacía muestra idempotencia. Límite: si el registro 4 se modifica después, la marca de agua no lo detecta.

### Pregunta 10

Un precio de 100 registrado en enero se corrige a 90 en marzo con efecto retroactivo desde enero. ¿Qué precio válido el 1 de febrero devuelve una consulta con el conocimiento de febrero y otra con el de abril?

**Respuesta**: con el conocimiento de febrero, 100; con el de abril, 90. Son dos relojes: tiempo de validez (cuándo fue cierto) y tiempo de registro (cuándo se supo). El modelo bitemporal permite reproducir el informe antiguo y mostrar la cifra corregida. Verificación: ambas consultas en SQLite dieron esos valores.

### Pregunta 11

¿Por qué sirve una huella criptográfica para versionar datos?

**Respuesta**: cualquier cambio, aunque sea de un carácter, altera la huella por completo. Con SHA-256, `a,b` con `1,2` dio `492d5ea496056f1a...` y con `1,3` dio `8baab0330389def9...` (primeras 16 cifras). Guardarla junto a cada versión permite comprobar que es el mismo contenido.

### Pregunta 12

¿Qué diferencia hay entre zona cruda y zona curada, y por qué no se edita la primera?

**Respuesta**: la cruda guarda la copia fiel de lo recibido; la curada tiene tipos, nombres y reglas verificadas. La cruda no se edita para poder rehacer la limpieza si hubo un error y para probar qué se recibió realmente.

### Pregunta 13

Particionar cinco años de datos diarios por día o por mes: ¿cuántas carpetas resultan y qué conviene?

**Respuesta**: por día, 365 × 5 = 1.825 carpetas; por mes, 60. Para datos modestos, por mes evita miles de archivos diminutos. Elegir la granularidad depende de cómo se consulta.

<!-- pie:inicio -->
---

<div align="center">

**[← B71 Arquitectura de software](../B71/README.md) · [↩ Volver a la guía del bloque B72](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B73 Sistemas transaccionales →](../B73/README.md)**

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
