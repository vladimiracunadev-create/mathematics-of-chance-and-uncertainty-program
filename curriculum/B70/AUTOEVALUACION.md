<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B70

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1778 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1778-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B69 Diseño digital responsable](../B69/README.md) · [↩ Volver a la guía del bloque B70](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B71 Arquitectura de software →](../B71/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B70](../../assets/diagramas/paginas/curriculum_b70_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python; los datos son ficticios.

### Pregunta 1

¿Qué diferencia hay entre riesgo y daño?

**Respuesta**: El riesgo es la posibilidad de que algo malo ocurra; el daño es la consecuencia que ya ocurrió. Participar en juegos implica cierto riesgo, y el daño aparece solo en una parte de los casos. Medirlos por separado evita decir «hay daño» solo porque «hay riesgo».

### Pregunta 2

Dos hogares pierden 720 en un mes; uno ingresa 24.000 y otro 2.400. ¿Qué proporción del ingreso supone cada pérdida?

**Respuesta**: Un 3 % y un 30 %. Se divide 720 entre cada ingreso: 0,03 y 0,30. La cifra absoluta es igual y el efecto muy distinto. Verificación: `720/24000` da 0.03 y `720/2400` da 0.3.

### Pregunta 3

¿Por qué es un error tratar toda participación en juego como un trastorno?

**Respuesta**: Porque la mayoría de las personas que participan no desarrolla un problema de salud. Se trata de un espectro, y solo un profesional puede evaluar un trastorno. Tratar todo como enfermedad es inexacto y estigmatiza.

### Pregunta 4

Un cribado tiene sensibilidad 0,85 y especificidad 0,90; la prevalencia es 2 %. Con 10.000 personas, ¿cuál es el valor predictivo positivo?

**Respuesta**: Hay 200 personas con el problema: se marcan 170. De las 9.800 sin el problema, se marcan por error 980. El valor predictivo es 170/1.150, aproximadamente 14,8 %. Verificación: `170/(170+980)` da 0.1478.

### Pregunta 5

¿Qué enseña el resultado de la pregunta anterior sobre el uso de un cribado?

**Respuesta**: Que un positivo es una invitación a evaluar y no un diagnóstico, porque con prevalencia baja hay muchas falsas alarmas. Nunca debe usarse para etiquetar a alguien.

### Pregunta 6

En la ciudad T el riesgo baja de 18 % a 12 % tras una campaña; en la ciudad C, sin campaña, baja de 17 % a 15 %. Estima el efecto por diferencia de diferencias.

**Respuesta**: Cambio en T: menos 6 puntos; en C: menos 2 puntos. La diferencia es menos 4 puntos porcentuales. Supone que ambas habrían evolucionado en paralelo sin la campaña, supuesto que debe discutirse. Verificación: `(12-18)-(15-17)` da -4.

### Pregunta 7

¿Por qué una cifra de casos que sube puede no indicar un empeoramiento?

**Respuesta**: Porque el denominador puede haber cambiado. Una tasa por cien mil relaciona casos con población: 150 casos en 1.200.000 son 12,5 por cien mil y en 1.250.000 son 12,0. Además, si un servicio se conoce más, las consultas pueden subir sin que el problema crezca.

### Pregunta 8

¿Qué significa que un factor de riesgo esté «asociado» a un problema?

**Respuesta**: Que aparece junto a él con más frecuencia, sin que ello pruebe que lo cause. Los factores describen poblaciones y no sirven para predecir ni señalar a una persona concreta, por lo que no deben usarse para perfilar.

### Pregunta 9

Menciona los tres niveles de prevención con un ejemplo de cada uno.

**Respuesta**: Primaria: educación sobre el azar antes de que haya problema. Secundaria: cribado breve con orientación para detectar pronto. Terciaria: grupos de apoyo tras un tratamiento para evitar recaídas.

### Pregunta 10

Un estudiante cuenta que sus deudas de juego no le dejan dormir. ¿Cuál es la respuesta responsable?

**Respuesta**: Escuchar sin juzgar, no dar consejo clínico, ofrecer información sobre servicios oficiales y animarle a consultar a un profesional. El papel es orientar y derivar, no diagnosticar ni tratar.

### Pregunta 11

Un intervalo de confianza del 95 % para una prevalencia muestral del 3 % (n = 2.000) va de 2,34 % a 3,84 %. ¿Qué cubre y qué no?

**Respuesta**: Cubre el error de muestreo: el rango de valores plausibles para la proporción real. No corrige sesgos de respuesta ni de cobertura. Verificación con el método de Wilson en Python.

### Pregunta 12

¿Cómo se comprueba que un listado de recursos de ayuda es fiable?

**Respuesta**: Buscando en el sitio de la autoridad sanitaria, comprobando la fecha de actualización, distinguiendo servicios oficiales de comerciales y verificando que sean confidenciales. Los servicios varían según la jurisdicción y cambian con el tiempo.

### Pregunta 13

¿Qué requisitos tiene un consentimiento informado real?

**Respuesta**: Información comprensible, voluntariedad, capacidad para decidir y posibilidad de retirarse sin penalización. Además, se minimizan los datos, se separan los identificadores y se limita el acceso.

### Pregunta 14

¿Por qué «persona con problemas de juego» es preferible a una etiqueta?

**Respuesta**: Porque sitúa el problema en la conducta y no en la identidad, lo que reduce el estigma y facilita pedir ayuda. Cuidar el lenguaje no suaviza los hechos: informa sin humillar y sin persuadir.

<!-- pie:inicio -->
---

<div align="center">

**[← B69 Diseño digital responsable](../B69/README.md) · [↩ Volver a la guía del bloque B70](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B71 Arquitectura de software →](../B71/README.md)**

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
