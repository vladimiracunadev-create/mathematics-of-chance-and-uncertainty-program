<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B48

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1990 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1990-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B47 Juegos de cartas](../B47/README.md) · [↩ Volver a la guía del bloque B48](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B49 Casinos digitales →](../B49/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B48](../../assets/diagramas/paginas/curriculum_b48_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin ayuda, y solo después lee la respuesta. Todos los juegos son ficticios. Las verificaciones numéricas se comprobaron con Python. Juego de referencia: pagos 0, 1, 2, 5, 20, 100 y 500 con probabilidades 65 %, 25 %, 6 %, 3 %, 0,8 %, 0,19 % y 0,01 %.

### Pregunta 1

Comprueba que la tabla del juego de referencia es una distribución válida y calcula su retorno teórico.

**Respuesta**: las probabilidades suman 65 + 25 + 6 + 3 + 0,8 + 0,19 + 0,01 = 100 %, y ninguna es negativa, así que es válida. El retorno es 0,25·1 + 0,06·2 + 0,03·5 + 0,008·20 + 0,0019·100 + 0,0001·500 = 0,25 + 0,12 + 0,15 + 0,16 + 0,19 + 0,05 = 0,92. Verificación: con recuentos sobre 10.000 partidas, la suma de pago por recuento es 9.200 y 9.200/10.000 = 0,92.

### Pregunta 2

¿Cuál es la ventaja de la casa del juego de referencia y qué significa?

**Respuesta**: es uno menos el retorno, es decir, 0,08 por unidad apostada. Significa que, en promedio y a muy largo plazo, de cada unidad apostada se devuelven 0,92 y 0,08 no. No dice nada seguro sobre una sesión concreta, que puede terminar en positivo o negativo.

### Pregunta 3

Calcula la frecuencia de pago y explica por qué es mayor que la probabilidad de ganar dinero neto.

**Respuesta**: la frecuencia es la suma de probabilidades de los resultados con pago mayor que cero: 25 + 6 + 3 + 0,8 + 0,19 + 0,01 = 35 %. La probabilidad de ganancia neta es menor porque el pago de 1 devuelve exactamente la apuesta y deja el neto en cero. Solo los pagos de 2 o más dan ganancia: 6 + 3 + 0,8 + 0,19 + 0,01 = 10 %. Verificación: 3.500 de 10.000 partidas pagan algo y 1.000 dejan ganancia.

### Pregunta 4

Calcula la varianza y la desviación típica del pago por partida.

**Respuesta**: el promedio de los cuadrados es (2.500·1 + 600·4 + 300·25 + 80·400 + 19·10.000 + 1·250.000)/10.000 = 484.400/10.000 = 48,44. La varianza es 48,44 − 0,92² = 47,5936 y la desviación típica es √47,5936 ≈ 6,899. Verificación: el código con fracciones exactas devuelve 47,5936 y 6,899.

### Pregunta 5

Dos juegos tienen el mismo retorno de 0,92. El primero tiene desviación típica 1,2 y el segundo 6,9. ¿Cuál es más volátil y qué esperas de sus sesiones cortas?

**Respuesta**: el segundo es más volátil, porque su desviación típica es mayor. En sesiones cortas, sus resultados se dispersan mucho más: habrá más sesiones muy buenas y más muy malas. El promedio a largo plazo es el mismo para ambos. La volatilidad cambia el recorrido, no el destino promedio.

### Pregunta 6

Con 100.000 partidas, calcula el error estándar del retorno observado y un intervalo aproximado al 95 % si se observó 0,9225.

**Respuesta**: el error estándar es 6,899/√100.000 = 0,0218. El margen es 1,96·0,0218 = 0,0428. El intervalo es 0,9225 ± 0,0428, es decir, de 0,880 a 0,965. El retorno teórico 0,92 cae dentro, así que la diferencia es compatible con el azar. Verificación: el código da 0,0218 y 0,0428.

### Pregunta 7

¿Cuántas partidas hacen falta, aproximadamente, para reducir el error estándar a la mitad? ¿Y a una décima parte?

**Respuesta**: el error estándar es σ/√n. Para reducirlo a la mitad hay que multiplicar n por 4. Para reducirlo a una décima parte hay que multiplicar n por 100. Por eso medir con precisión un retorno con premios raros exige muestras enormes, y por eso se prefiere calcularlo desde la tabla.

### Pregunta 8

Un premio tiene probabilidad 1/10.000 por partida. ¿Qué probabilidad hay de verlo al menos una vez en 10.000 partidas? ¿Y de no verlo nunca?

**Respuesta**: la probabilidad de verlo es 1 − (1 − 0,0001)^10.000 ≈ 0,6321, un 63 %. La de no verlo nunca es el complemento, 0,3679, un 37 %. «Una entre diez mil» no significa que aparezca una vez cada diez mil intentos. Verificación: el código da 0,6321.

### Pregunta 9

Tras 9.999 partidas sin ver el premio de 1/10.000, ¿es más probable que salga en la siguiente?

**Respuesta**: no. Las partidas son independientes y el generador no tiene memoria, así que la probabilidad sigue siendo 1/10.000. Creer lo contrario es la falacia del jugador. La ley de los grandes números habla de promedios en el largo plazo, no de compensar lo que ya ocurrió.

### Pregunta 10

Un generador entrega bytes uniformes del 0 al 255 y se toma el resto de dividir entre 10 para obtener un dígito. ¿Qué dígitos salen más y con qué probabilidad? ¿Cómo se corrige?

**Respuesta**: 256 = 25·10 + 6, así que los dígitos 0 a 5 aparecen 26 veces y los dígitos 6 a 9 aparecen 25 veces. Probabilidades: 26/256 ≈ 0,1016 y 25/256 ≈ 0,0977, en lugar de 0,1. Se corrige con rechazo: se descartan los bytes 250 a 255 y se vuelve a sortear, de modo que cada dígito sale 25 veces entre 250. Verificación: el recuento en código es [26, 26, 26, 26, 26, 26, 25, 25, 25, 25].

### Pregunta 11

En una máquina ficticia con tres rodillos independientes, el símbolo máximo sale en cada rodillo con probabilidad 1/10. Calcula la probabilidad del premio máximo y la de ver exactamente dos símbolos máximos. ¿Qué enseña la comparación?

**Respuesta**: el premio máximo exige tres símbolos: (1/10)³ = 0,001. Exactamente dos: hay tres posiciones para el que falla, así que 3·(1/10)²·(9/10) = 0,027. Es 27 veces más probable. Enseña que los casi aciertos son frecuentes sin ninguna trampa y que destacarlos en pantalla crea una impresión de cercanía que la probabilidad no respalda.

### Pregunta 12

Se lanza 600 veces un dado ficticio y salen las caras con frecuencias 90, 110, 95, 105, 98 y 102. Calcula χ² e interprétalo.

**Respuesta**: la esperada es 100 por cara. χ² = (100 + 100 + 25 + 25 + 4 + 4)/100 = 2,58. Con 5 grados de libertad, el valor crítico al 95 % es 11,07. Como 2,58 es menor, no hay evidencia de sesgo. Pero eso no prueba que el dado sea perfecto: solo que esta muestra no detectó defecto. Verificación: el código da 2,58.

### Pregunta 13

¿Por qué se separa la lógica de juego de la presentación, y qué debe decidirse antes de que empiece la animación?

**Respuesta**: la lógica decide el resultado y la presentación lo muestra. Separarlas permite probar la lógica a fondo sin pantalla y cambiar la apariencia sin alterar las probabilidades ni repetir pruebas. El resultado debe estar decidido y registrado antes de la animación; si la animación pudiera cambiarlo, el juego no sería auditable.

### Pregunta 14

Un juego tiene retorno base de 0,95 y cada apuesta aporta un 1 % a un premio acumulado que se paga entero a quien lo gana. ¿Cuál es el retorno total y por qué el fondo es una obligación?

**Respuesta**: el retorno total es 0,95 + 0,01 = 0,96, porque todo lo que entra al fondo sale como premio. El fondo es una obligación porque ese dinero ya no pertenece al operador: está comprometido a pagarse. Debe figurar en el registro y no puede reiniciarse o redirigirse sin dejar rastro.

### Pregunta 15

Un colega propone cambiar un premio de la tabla de 20 a 25 veces la apuesta «porque es un cambio pequeño». ¿Qué respondes?

**Respuesta**: que un cambio de tabla es un cambio de producto. Altera el retorno y la volatilidad: en el juego de referencia, pasar de 20 a 25 sube el aporte de ese premio de 0,16 a 0,20 y el retorno de 0,92 a 0,96. Por tanto debe versionarse con identificador y huella, repetirse el cálculo y las pruebas, y pasar por verificación independiente. Además debe revisarse qué exige la norma vigente de la jurisdicción correspondiente.

### Pregunta 16

Una afirmación dice que «la norma exige un retorno mínimo del X %». ¿Cómo la evalúas?

**Respuesta**: no la das por cierta ni la repites. Preguntas de qué jurisdicción es, de qué fecha, qué texto exacto la dice y si sigue vigente, y buscas la fuente primaria. Ninguna tasa o cobertura se presume universal. Si no puedes verificarla, la rotulas como «consulta en línea no verificada» y no construyes conclusiones sobre ella.

<!-- pie:inicio -->
---

<div align="center">

**[← B47 Juegos de cartas](../B47/README.md) · [↩ Volver a la guía del bloque B48](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B49 Casinos digitales →](../B49/README.md)**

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
