<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B56

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2224 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2224-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B55 Auditoría hípica](../B55/README.md) · [↩ Volver a la guía del bloque B56](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B57 Modelos deportivos →](../B57/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B56](../../assets/diagramas/paginas/curriculum_b56_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Todos los datos son ficticios, y las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

¿Por qué se dice que de la lista de eventos de un partido se puede deducir el marcador final, pero del marcador final no se puede deducir la lista de eventos?

**Respuesta**: porque el marcador es un resumen. Con los eventos basta contar los goles de cada equipo y se obtiene el marcador. Pero un 2 a 1 es compatible con muchísimas secuencias distintas: puede haberse decidido en el minuto 5 o en el 90. Al resumir se pierde información de forma irreversible. Por eso se habla de una escalera de niveles en la que se puede bajar de escalón, pero no subir.

### Pregunta 2

Un registro tiene estos eventos: minuto 10, Rojo, gol; minuto 30, Azul, gol; minuto 50, Rojo, gol anulado; minuto 70, Azul, gol en propia puerta (lo marca un jugador de Azul); minuto 85, Rojo, gol. ¿Cuál es el marcador?

**Respuesta**: Rojo 3 y Azul 1. Rojo suma el gol del minuto 10, el del 85 y el de propia puerta del 70, que cuenta a favor del rival del jugador que lo marca. El gol anulado no cuenta. Azul solo suma el del minuto 30. Si se hubiera contado el equipo del autor sin distinguir la propia puerta, Azul tendría 2 y Rojo 2, un error.

### Pregunta 3

Un equipo lanza 80 tiros de campo, captura 12 rebotes ofensivos, pierde el balón 14 veces y lanza 25 tiros libres. Estima sus posesiones con la fórmula de tiros menos rebotes ofensivos más pérdidas más 0,44 por tiros libres.

**Respuesta**: 80 menos 12 son 68, más 14 son 82, y 0,44 por 25 son 11. El total es 93 posesiones estimadas. Es una estimación por convención, no una medida. Verificación: `80-12+14+0.44*25` da 93.0.

### Pregunta 4

Con las 93 posesiones de la pregunta anterior, un equipo anotó 102 puntos. ¿Cuál es su eficiencia por cien posesiones?

**Respuesta**: 102 entre 93, por cien, da unos 109,7. Es la cifra que permite comparar con equipos de ritmo distinto. Verificación: `round(100*102/93, 1)` da 109.7.

### Pregunta 5

Dos equipos anotan 100 puntos. Uno lo hace en 80 posesiones y el otro en 100. ¿Cuál es más eficiente y por qué el marcador no lo muestra?

**Respuesta**: el primero, con 125 puntos por cien posesiones frente a 100 del segundo. El marcador solo cuenta puntos y no cuántas oportunidades hubo para conseguirlos. Un equipo que juega más lento tiene menos posesiones, y su eficiencia puede ser alta aunque su marcador no destaque.

### Pregunta 6

En tenis, quien saca gana cada punto con probabilidad 0,5. ¿Qué probabilidad tiene de ganar el juego? ¿Y si sube a 0,6?

**Respuesta**: con 0,5 la situación es simétrica y la probabilidad es 0,5. Con 0,6, bajo el supuesto de puntos independientes, la probabilidad de ganar el juego es aproximadamente 0,7357. Una ventaja moderada por punto se amplifica porque ganar un juego exige ganar varios puntos con dos de diferencia. Es un modelo simplificado: la fatiga y la presión rompen la independencia. Verificación con la fórmula exacta en código: 0,7357.

### Pregunta 7

Tres etapas de un corredor duran 2 h 30 min 15 s, 3 h 45 min 50 s y 1 h 20 min 40 s. ¿Cuál es el total?

**Respuesta**: en segundos son 9.015, 13.550 y 4.840. La suma es 27.405 segundos. Dividido entre 3.600, caben 7 horas y sobran 2.205 segundos, que son 36 minutos y 45 segundos. El total es 7 h 36 min 45 s. Verificación: `divmod(9015+13550+4840, 3600)` da 7 horas y 2205 segundos.

### Pregunta 8

¿Por qué es un error calcular el tiempo medio por vuelta de una carrera solo con los pilotos que terminaron?

**Respuesta**: porque quienes abandonan son datos censurados, no huecos aleatorios. Si el abandono se debe a averías o accidentes, el grupo que termina tiene sistemáticamente menos problemas. El promedio describe a ese grupo y no a toda la parrilla. Lo honesto es declarar qué se hizo con los ausentes y, si se excluyen, avisar de que la conclusión solo vale para quienes terminaron.

### Pregunta 9

Una jugadora acierta 3 de 4 lanzamientos y otra 30 de 40. ¿Tienen la misma proporción? ¿Merecen la misma confianza?

**Respuesta**: la proporción es 0,75 en ambos casos, pero la confianza no es la misma. El error estándar aproximado es la raíz de 0,75 por 0,25 dividido entre n. Con n igual a 4 es 0,2165, y con n igual a 40 es 0,0685, más de tres veces menor. Por eso se exige un número mínimo de intentos al ordenar por tasas. Verificación: `math.sqrt(.75*.25/4)` y `math.sqrt(.75*.25/40)`.

### Pregunta 10

El jugador A anota 24 puntos por partido en una temporada con media 18 y desviación típica 4. El jugador B anota 20 en otra con media 12 y desviación 4. ¿Quién destaca más respecto a su época?

**Respuesta**: para A, 24 menos 18 son 6, y 6 entre 4 da 1,5. Para B, 20 menos 12 son 8, y 8 entre 4 da 2. B se aleja más de la media de su época. Esto no prueba que B sea mejor jugador: solo dice que ocupa una posición más alta dentro de su grupo, con supuestos sobre quién entra en el cálculo y sobre la forma de las distribuciones.

### Pregunta 11

En béisbol hay ocho configuraciones posibles de corredores en las bases y tres cifras de eliminados por entrada. ¿Cuántos estados distintos hay?

**Respuesta**: ocho por tres, es decir, veinticuatro estados. Cada evento del juego cambia el estado, y por eso describir el béisbol por estados permite preguntar cuántas carreras se anotan, de media, desde cada situación. Verificación: `8*3` da 24.

### Pregunta 12

¿Por qué un dato de lesiones requiere más cuidado que un dato de goles?

**Respuesta**: porque es un dato de salud de personas concretas, y en muchas jurisdicciones recibe una protección especial. Conviene agregar, anonimizar y comprobar que en un grupo pequeño no se pueda reconocer a un individuo. Las normas exactas dependen de la jurisdicción y de la fecha, y deben consultarse en su texto vigente. Un análisis agregado de lesiones por horas de juego es útil y poco invasivo; una tabla con nombres y diagnósticos es otra cosa.

### Pregunta 13

Dos portales ofrecen resultados distintos del mismo partido. ¿Qué haces?

**Respuesta**: se prefiere la fuente primaria, es decir, la del organizador de la competición, se anota la fecha de consulta y se registra la discrepancia. Además se revisa la licencia de cada fuente, porque poder descargar un dato no implica poder reutilizarlo o redistribuirlo.

### Pregunta 14

¿Qué significa que una competición tenga cobertura desigual y por qué importa al comparar?

**Respuesta**: significa que una competición está registrada con más detalle que otra, por ejemplo con eventos frente a solo resultados finales. Importa porque los mismos análisis no son posibles en ambas, y porque la ausencia de datos no demuestra la ausencia de fenómeno. Comparar sin declararlo lleva a conclusiones engañosas.

<!-- pie:inicio -->
---

<div align="center">

**[← B55 Auditoría hípica](../B55/README.md) · [↩ Volver a la guía del bloque B56](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B57 Modelos deportivos →](../B57/README.md)**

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
