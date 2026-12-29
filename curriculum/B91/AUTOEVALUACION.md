<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B91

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

**[← B90 Aleatoriedad y futuro cuántico](../B90/README.md) · [↩ Volver a la guía del bloque B91](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B92 Criptografía →](../B92/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B91](../../assets/diagramas/paginas/curriculum_b91_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y sin mirar las respuestas. Los datos son ficticios y los cálculos se comprobaron con código. Las clases del bloque son fichas por desarrollar.

### Pregunta 1

¿Qué diferencia hay entre un activo, una amenaza y una debilidad?

**Respuesta**: El activo es lo que vale y se quiere proteger. La amenaza es una causa posible de daño. La debilidad es el hueco que permite a la amenaza dañar el activo. Ejemplo: la copia guardada en el mismo disco (debilidad) frente a un fallo del disco (amenaza) pone en riesgo los datos (activo).

### Pregunta 2

Un usuario inicia sesión y luego pide la factura 120, que es de otra persona, y el sistema se la entrega. ¿Qué falló?

**Respuesta**: Falló la autorización, no la autenticación. El usuario fue identificado bien, pero el sistema no comprobó que esa factura le perteneciera. La comprobación debe hacerse en cada acción, en el servidor.

### Pregunta 3

Explica el principio de mínimo privilegio con un ejemplo.

**Respuesta**: Cada persona o programa recibe solo los permisos necesarios para su tarea. Un programa que genera informes solo necesita leer; con permiso de escritura, un error podría borrar datos. Con solo lectura, el peor caso se reduce.

### Pregunta 4

Calcula los bits de una clave de 8 caracteres al azar entre 62 símbolos.

**Respuesta**: Cada carácter aporta log2(62) ≈ 5,954 bits. Para 8 caracteres: 8 × 5,954 ≈ 47,63 bits. Verificación: 8·log2(62) = 47,6336.

### Pregunta 5

¿Cuántos bits aportan cuatro palabras al azar de una lista de 7.776?

**Respuesta**: Cada palabra aporta log2(7776) ≈ 12,925 bits; cuatro dan ≈ 51,70 bits. Es más que los 47,63 de ocho caracteres al azar entre 62 símbolos, siempre que la elección sea realmente aleatoria.

### Pregunta 6

Un código de 4 dígitos permite 3 intentos antes de bloquear. ¿Qué probabilidad hay de acertar a ciegas?

**Respuesta**: Hay 10.000 códigos. La probabilidad es 3/10.000 = 0,0003, o 0,03 %. Con 6 dígitos sería 3/1.000.000 = 0,000003. Limitar intentos reduce mucho la probabilidad.

### Pregunta 7

¿Por qué no basta con borrar del repositorio una clave que se subió por error?

**Respuesta**: El historial conserva las versiones antiguas y pueden existir copias. Una clave expuesta se considera comprometida: se revoca y se emite otra, y se revisan los registros del periodo.

### Pregunta 8

Con 200 dependencias independientes y 0,1 % de probabilidad anual de fallo grave cada una (hipótesis didáctica), ¿cuál es la probabilidad de que al menos una lo tenga?

**Respuesta**: La probabilidad de que ninguna lo tenga es 0,999^200 ≈ 0,8187. La de al menos una es 1 − 0,8187 ≈ 0,1813, es decir cerca de 18,1 %. Muestra cómo muchos riesgos pequeños se acumulan.

### Pregunta 9

¿Para qué sirve una SBOM?

**Respuesta**: Es un inventario legible por máquinas de los componentes y versiones de un producto. Ante un aviso sobre un componente permite saber rápido si se usa y dónde, sin revisar proyecto por proyecto.

### Pregunta 10

¿Por qué validar solo en el navegador no es suficiente?

**Respuesta**: El navegador está del lado del usuario, fuera del control del sistema; su comprobación puede evitarse. La validación que protege debe repetirse en el servidor, tras la frontera de confianza.

### Pregunta 11

¿Cuánto tiempo de caída anual permite una disponibilidad de 99,9 %?

**Respuesta**: Un año tiene 8.760 horas. El 0,1 % son 8,76 horas. Con 99 % serían 87,6 horas y con 99,99 % unos 52,6 minutos. Cada nueve extra divide el margen por diez.

### Pregunta 12

Si las copias se hacen cada 6 horas, ¿cuál es la pérdida máxima de datos y cómo se reduciría a una hora?

**Respuesta**: Se pueden perder hasta 6 horas de cambios. Para limitar la pérdida a una hora hay que copiar al menos cada hora, o sea 24 copias al día en lugar de 4. Además hay que ensayar la restauración para conocer el tiempo real.

### Pregunta 13

¿Qué convierte una prueba de seguridad en autorizada?

**Respuesta**: Un permiso escrito con alcance, fechas y condiciones por parte de quien controla el sistema. Sin él, probar un sistema ajeno puede ser ilegal y dañino aunque la intención sea buena.

### Pregunta 14

¿Pueden la IA o la computación cuántica predecir una clave genuinamente aleatoria bien generada?

**Respuesta**: No. Un valor realmente aleatorio y de tamaño adecuado no se predice. El riesgo práctico suele estar en claves mal generadas, reutilizadas o filtradas.

<!-- pie:inicio -->
---

<div align="center">

**[← B90 Aleatoriedad y futuro cuántico](../B90/README.md) · [↩ Volver a la guía del bloque B91](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B92 Criptografía →](../B92/README.md)**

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
