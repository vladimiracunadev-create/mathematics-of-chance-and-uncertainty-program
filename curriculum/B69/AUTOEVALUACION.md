<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B69

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1508 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1508-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B68 Psicometría](../B68/README.md) · [↩ Volver a la guía del bloque B69](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B70 Impacto social y salud →](../B70/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B69](../../assets/diagramas/paginas/curriculum_b69_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los datos son ficticios.

### Pregunta 1

¿Qué es la simetría de esfuerzo y por qué ayuda a auditar una pantalla?

**Respuesta**: es la comparación entre cuánto cuesta elegir lo que conviene al servicio y cuánto cuesta elegir lo contrario, en pasos, tiempo y visibilidad. Si registrarse exige 2 pasos y darse de baja 5, la diferencia de 3 pasos señala dónde mirar. No decide por sí sola, porque cierta asimetría puede proteger, como una confirmación antes de subir un límite.

### Pregunta 2

Un juego cuesta 1,00; devuelve 5,00 con probabilidad 0,10 y 20,00 con probabilidad 0,02. ¿Cuál es la devolución esperada por 1,00 jugado y cómo se dice en frecuencias naturales?

**Respuesta**: 0,10·5 + 0,02·20 = 0,50 + 0,40 = 0,90. En 1000 jugadas se esperan 100 premios de 5, 20 premios de 20 y 880 sin premio. Verificación: `5*.10+20*.02` da 0.9.

### Pregunta 3

¿Cuál es la probabilidad de no ganar nada en 10 jugadas seguidas del juego anterior?

**Respuesta**: la probabilidad de no ganar en una jugada es 0,88, y como las jugadas son independientes se multiplica: 0,88 elevado a 10, aproximadamente 0,2785. Verificación: `0.88**10`.

### Pregunta 4

31 de 40 personas entienden una pantalla de costos y el criterio fijado era 0,80. ¿Se puede afirmar que se alcanza?

**Respuesta**: no. La proporción es 0,775 y el intervalo de Wilson al 95 % va de 0,625 a 0,877 aproximadamente; como contiene 0,80, los datos no permiten concluir. Hace falta más muestra o mejorar el diseño. Verificación con la función de Wilson del ejemplo 2.

### Pregunta 5

Con la misma proporción, 155 de 200, ¿qué cambia respecto de 31 de 40?

**Respuesta**: la proporción sigue en 0,775, pero el intervalo se estrecha a unos 0,712–0,827. Más personas reducen la incertidumbre sin cambiar la estimación puntual. La mayor parte del intervalo queda por debajo de 0,80, así que la evidencia apunta a que el umbral no se alcanza.

### Pregunta 6

¿Cumple el gris #777777 sobre blanco el contraste de 4,5 a 1 para texto normal? ¿Y #767676?

**Respuesta**: #777777 da 4,48 y no cumple; #767676 da 4,54 y cumple por poco. Verificación con la función `cr` del ejemplo 3. Aunque se cumpla el umbral, el texto puede seguir siendo difícil de leer si es muy pequeño.

### Pregunta 7

Distingue fricción protectora de un patrón oscuro de obstrucción. Da un ejemplo de cada una.

**Respuesta**: ambas añaden esfuerzo, pero la protectora sirve a la persona y la de obstrucción sirve al servicio. Pedir confirmación antes de subir un límite es protectora. Exigir una llamada telefónica en horario de oficina para cancelar una suscripción que se contrató en dos clics es obstrucción. El criterio es el propósito y la simetría entre entrar y salir.

### Pregunta 8

En una verificación de autoexclusión, 3 de 40 intentos de reingreso tienen éxito. ¿Qué se puede decir de la tasa real de fugas?

**Respuesta**: la proporción observada es 0,075, y el intervalo de Wilson al 95 % va de 0,026 a 0,199, así que la tasa real podría ir de un 3 % a casi un 20 %. Es una medida imprecisa y, además de ampliar la muestra, hay que investigar por qué ocurrieron las tres fugas. Verificación: `wilson(3, 40)`.

### Pregunta 9

Si en 40 intentos no se observa ninguna fuga, ¿se puede decir que no hay fugas?

**Respuesta**: no. El intervalo de Wilson va de 0 a unos 0,088, de modo que no se descarta una tasa cercana al 9 %. La regla de tres da una cota aproximada de 3/40 = 0,075. Cero observados no es cero reales.

### Pregunta 10

¿Cuántas personas por grupo se necesitan, aproximadamente, para detectar un aumento de 2,0 % a 2,6 % en un indicador de daño con significación 0,05 y potencia 0,80? ¿Qué implica éticamente?

**Respuesta**: unas 9.800 por grupo (la cuenta da 9.797). Implica que los experimentos pequeños no pueden descartar un daño en indicadores poco frecuentes, y que exponer a miles de personas a una versión posiblemente dañina exige un criterio de parada definido de antemano. Verificación con la función `n2` del ejemplo 4.

### Pregunta 11

Dos revisores coinciden en 40 de 50 pantallas (18 «sí» y 22 «no» comunes). ¿Cuánto vale kappa de Cohen?

**Respuesta**: el acuerdo observado es 0,80 y el esperado por azar 0,5024, así que kappa es (0,80 − 0,5024)/(1 − 0,5024) ≈ 0,598. Es un acuerdo moderado y sugiere afinar los criterios de la lista de revisión. Verificación con el código del ejemplo 5.

### Pregunta 12

¿Por qué un promedio que no empeora puede esconder un daño?

**Respuesta**: porque un grupo pequeño puede empeorar mucho mientras la mayoría no cambia o mejora ligeramente. Por eso la evaluación de daño define de antemano indicadores, mira la distribución y revisa a los grupos más vulnerables, y no se conforma con un promedio.

<!-- pie:inicio -->
---

<div align="center">

**[← B68 Psicometría](../B68/README.md) · [↩ Volver a la guía del bloque B69](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B70 Impacto social y salud →](../B70/README.md)**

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
