<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B74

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

**[← B73 Sistemas transaccionales](../B73/README.md) · [↩ Volver a la guía del bloque B74](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B75 Interfaces educativas →](../B75/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B74](../../assets/diagramas/paginas/curriculum_b74_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las cifras son ficticias y las verificaciones numéricas se comprobaron con Python.

### Pregunta 1
¿Qué diferencia hay entre repetir y reproducir un resultado?

**Respuesta**: Repetir es volver a ejecutar en tu propia máquina. Reproducir es que otra persona, en otro equipo y otro día, obtenga lo mismo siguiendo tu descripción. Para ello hay que declarar el sistema, las versiones de las dependencias, los datos y la semilla aleatoria.

### Pregunta 2
Un servicio promete 99,9 % de disponibilidad. ¿Cuántos minutos puede estar caído en un mes de 30 días?

**Respuesta**: El mes tiene 30 × 24 × 60 = 43.200 minutos. La parte caída es el 0,1 %: 43,2 minutos. Verificación: `43200*(1-0.999)` da 43,2.

### Pregunta 3
¿Por qué un archivo de bloqueo evita sorpresas y qué riesgo trae si nunca se actualiza?

**Respuesta**: Registra la versión exacta de cada paquete, de modo que cada instalación obtiene lo mismo. El riesgo es acumular fallos de seguridad sin corregir, por lo que se actualiza de forma planificada y con pruebas.

### Pregunta 4
Un paso de CI tarda 12 minutos sin caché y 2 con caché acertada. Con 80 % de aciertos, ¿cuál es el tiempo medio y el total de 40 ejecuciones?

**Respuesta**: Media: 0,8 × 2 + 0,2 × 12 = 4 minutos. Total: 40 × 4 = 160 minutos, frente a 480 sin caché. Verificación: `40*(0.8*2+0.2*12)` da 160.

### Pregunta 5
¿Qué debe incluir la clave de una caché y qué pasa si falta algo?

**Respuesta**: Todo lo que cambia el resultado, por ejemplo la huella del archivo de bloqueo. Si falta algo, la caché sirve resultados obsoletos y aparecen fallos que desaparecen al borrarla.

### Pregunta 6
Un análisis usa 1,5 GB casi siempre pero alcanza 5 GB durante dos segundos. ¿Cabe en un equipo de 4 GB?

**Respuesta**: No. Lo que decide es el pico, no la media. En el momento de 5 GB el programa se queda sin memoria y suele cerrarse. Por eso se mide el pico y se repite la medición.

### Pregunta 7
Una copia de 240 GB (1 GB = 1000 MB) se lee a 25 MB/s. ¿Cuánto tarda la restauración?

**Respuesta**: 240.000 / 25 = 9.600 segundos, es decir, 160 minutos o unas 2,67 horas. A 100 MB/s serían 40 minutos. Verificación: `240000/25/60` da 160. El cálculo ignora la preparación del destino y la verificación.

### Pregunta 8
¿Por qué sincronizar una carpeta no es hacer una copia de seguridad?

**Respuesta**: La sincronización replica también los borrados y las corrupciones. Una copia conserva versiones anteriores en otro lugar. Además, una copia solo está comprobada cuando se ha restaurado con éxito.

### Pregunta 9
Con tarifa ficticia de 0,05 por hora, compara una máquina encendida todo el mes (24 h × 30 días) con otra encendida 8 h en 22 días.

**Respuesta**: 0,05 × 720 = 36 frente a 0,05 × 176 = 8,80. El ahorro es de 27,20, cerca del 76 %. Verificación: `1-(0.05*176)/36` da 0,7556. No incluye almacenamiento ni transferencia.

### Pregunta 10
Llegan 120 peticiones por segundo, cada una tarda 0,25 s y cada instancia atiende 4 a la vez. ¿Cuántas instancias hacen falta con un uso objetivo del 70 %?

**Respuesta**: Concurrencia: 120 × 0,25 = 30. Instancias sin margen: 30 / 4 = 7,5. Con margen: 7,5 / 0,7 = 10,71, es decir, 11. Verificación: `math.ceil(120*0.25/4/0.7)` da 11.

### Pregunta 11
¿Qué responde cada una de las tres señales de observabilidad?

**Respuesta**: El registro dice qué ocurrió y cuándo. La métrica dice cuánto y con qué frecuencia. La traza dice por dónde pasó una petición. Se complementan y ninguna sustituye a las otras.

### Pregunta 12
Alguien subió una clave al repositorio y la borró en el siguiente cambio. ¿Está resuelto?

**Respuesta**: No. La clave sigue en el historial. Hay que revocarla, crear otra y guardarla en un almacén de secretos, no en el código.

### Pregunta 13
¿Cuándo no hace falta un contenedor?

**Respuesta**: Cuando el proyecto ya es reproducible con un gestor de entornos y un archivo de bloqueo y no depende de bibliotecas del sistema difíciles de instalar. El contenedor añade una capa que aprender, mantener y limpiar, así que se elige con razones y no por costumbre.

<!-- pie:inicio -->
---

<div align="center">

**[← B73 Sistemas transaccionales](../B73/README.md) · [↩ Volver a la guía del bloque B74](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B75 Interfaces educativas →](../B75/README.md)**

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
