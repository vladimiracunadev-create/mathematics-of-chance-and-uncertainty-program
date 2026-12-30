<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B22

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2017 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2017-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B21 Estadística descriptiva](../B21/README.md) · [↩ Volver a la guía del bloque B22](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B23 Inferencia frecuentista →](../B23/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B22](../../assets/diagramas/paginas/curriculum_b22_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todos los datos son sintéticos.

### Pregunta 1

Un periódico publica una encuesta en su sitio web y recibe 50.000 respuestas. Un instituto sortea 1.000 personas de un padrón y obtiene respuesta de 900. ¿Cuál de las dos estimaciones es más fiable para hablar de toda la población adulta?

**Respuesta**

En principio, la del instituto. La del periódico tiene muchísimos datos, pero responde quien visita el sitio y quiere participar: la probabilidad de entrar en la muestra es desconocida y probablemente distinta entre grupos. Eso es sesgo de selección, y no se reduce con más respuestas. La del instituto usa un mecanismo aleatorio con probabilidades conocidas y una tasa de respuesta alta. Aun así, conviene preguntar por la cobertura del padrón. La lección es que el tamaño reduce el error aleatorio, no el sistemático.

### Pregunta 2

Explica la diferencia entre parámetro, estimador y estimación con el ejemplo del porcentaje de piezas defectuosas de un lote.

**Respuesta**

El parámetro es el porcentaje real de defectuosas en todo el lote: un número fijo y desconocido. El estimador es la regla «porcentaje de defectuosas en la muestra». La estimación es el valor concreto que sale con las piezas que tocó revisar, por ejemplo 4 %. Si se repitiera el sorteo, la estimación cambiaría, y por eso el estimador se considera una variable aleatoria. El parámetro no cambia.

### Pregunta 3

Calcula el tamaño de muestra para estimar una proporción con margen de error de 0,03, confianza del 95 % (z igual a 1,96) y sin información previa sobre la proporción.

**Respuesta**

Se toma p igual a 0,5, el caso más exigente. n₀ = 1,96² · 0,5 · 0,5 / 0,03² = 0,9604 / 0,0009 = 1.067,1. Se redondea hacia arriba: **1.068**. Verificación en Python: `math.ceil(1.96**2*0.25/0.03**2)` da 1068. Redondear hacia arriba es obligatorio, porque con 1.067 el margen quedaría algo por encima de 0,03.

### Pregunta 4

Con la misma exigencia de la pregunta anterior, ¿cuántas unidades hacen falta si la población tiene N igual a 5.000 y se muestrea sin reposición?

**Respuesta**

n = n₀ / (1 + (n₀ − 1)/N) = 1.067,1 / (1 + 1.066,1/5.000) = 1.067,1 / 1,2132 = 879,6, es decir **880**. Verificación: el cálculo en Python da 880. La corrección ahorra unas 188 unidades porque la muestra ya es una fracción apreciable de la población. Con una población de millones, la corrección sería despreciable.

### Pregunta 5

Un colega dice: «para reducir a la mitad el error estándar basta con duplicar la muestra». ¿Es correcto?

**Respuesta**

No. El error estándar de una media es σ/√n. Para que baje a la mitad, √n debe duplicarse, es decir, n debe cuadruplicarse. Con n igual a 400 el error es σ/20; con 800 es σ/28,3, no σ/40; con 1.600 es σ/40. Por eso las mejoras de precisión tienen rendimientos decrecientes, y a partir de cierto punto es más rentable reducir sesgos que agrandar la muestra.

### Pregunta 6

Diferencia estratificación y muestreo por conglomerados: qué se hace con los grupos, cuál es su objetivo principal y qué ocurre con la precisión en cada caso.

**Respuesta**

En la estratificación se muestrea dentro de todos los grupos. Su objetivo es ganar precisión y funciona mejor con grupos homogéneos por dentro y distintos entre sí. En el muestreo por conglomerados se sortean algunos grupos y se observan dentro de ellos. Su objetivo es ahorrar costes, y suele perder precisión porque los miembros de un mismo grupo se parecen y aportan menos información. Confundirlos lleva a calcular mal el error: tratar conglomerados como aleatorio simple lo subestima.

### Pregunta 7

Una encuesta usa conglomerados de 20 personas y la correlación interna de la variable es 0,05. Calcula el efecto de diseño y el tamaño efectivo si se entrevistó a 1.000 personas.

**Respuesta**

deff = 1 + (m − 1)ρ = 1 + 19 · 0,05 = 1,95. El tamaño efectivo es 1.000 / 1,95 = 512,8, es decir, unas **513** personas. Verificación en Python: `1+19*0.05` da 1.95 y `1000/1.95` da 512.82. Las 1.000 entrevistas valen como 513 elegidas una a una. El error estándar se multiplica por √1,95 ≈ 1,40.

### Pregunta 8

En un diseño multietápico, una comuna entra con probabilidad 0,2, una manzana dentro de ella con probabilidad 0,1 y una vivienda dentro de la manzana con probabilidad 0,25. ¿Cuál es la probabilidad final de la vivienda y cuál su ponderador básico?

**Respuesta**

La probabilidad final es el producto de las de cada etapa: 0,2 · 0,1 · 0,25 = 0,005. El ponderador básico es el inverso: 1/0,005 = 200. Cada vivienda de la muestra representa a unas 200 viviendas de la población. Verificación: `0.2*0.1*0.25` da 0.005 y `1/0.005` da 200.

### Pregunta 9

Cuatro unidades tienen valores 40 y 60 con probabilidad de inclusión 0,1, y valores 30 y 20 con probabilidad 0,5. Calcula el estimador del total de Horvitz y Thompson y la media ponderada. Compárala con la media simple.

**Respuesta**

Los pesos son 10 para las dos primeras y 2 para las otras. Total: 40·10 + 60·10 + 30·2 + 20·2 = 400 + 600 + 60 + 40 = **1.100**. Suma de pesos: 24. Media ponderada: 1.100/24 = **45,83**. Media simple: 37,5. Difieren porque el grupo de valores altos estaba subrepresentado y la media simple lo ignora. Ponderar corrige el desequilibrio introducido por el diseño.

### Pregunta 10

Responde el 60 % de una muestra y, entre ellos, el 70 % está de acuerdo con una afirmación. Si entre quienes no responden fuera el 40 %, ¿cuál sería la proporción verdadera y cuánto se equivocaría la estimación con respondientes? ¿Se arregla con una muestra mayor?

**Respuesta**

Proporción verdadera: 0,6 · 0,70 + 0,4 · 0,40 = 0,42 + 0,16 = **0,58**. La estimación con respondientes (0,70) se equivoca en 12 puntos. Con una muestra tres veces mayor y la misma tasa de respuesta, el sesgo seguiría siendo 12 puntos, porque nace de que quien no responde es distinto, no del tamaño. Se atiende con seguimiento de ausentes, información auxiliar y ajustes de ponderación explicados. El 40 % del supuesto es solo ilustrativo.

### Pregunta 11

Diez datos sintéticos: 12, 15, 9, 20, 14, 11, 18, 25, 13, 16. Calcula el error estándar de la media con la fórmula clásica y con jackknife. ¿Qué esperas del bootstrap?

**Respuesta**

La media es 15,3 y la desviación típica muestral es 4,715. Error clásico: 4,715/√10 = **1,491**. El jackknife calcula la media diez veces quitando cada dato y aplica el factor (n − 1)/n: da 1,491, idéntico al clásico, como se espera para una media. Un bootstrap con 10.000 remuestras y semilla 2024 da cerca de 1,41, algo menor porque usa divisor n. Las tres cifras cuentan la misma historia.

### Pregunta 12

Un evento raro tiene probabilidad de 0,002 por unidad. Con una muestra aleatoria simple de 1.000 unidades, ¿cuál es la probabilidad de no observar ninguno? ¿Cuántas unidades harían falta para tener un 95 % de probabilidad de ver al menos uno?

**Respuesta**

Aproximando con independencia, P(ninguno) = (1 − 0,002)¹⁰⁰⁰ ≈ **0,135**: más del 13 % de las veces no se vería nada. Para observar al menos uno con probabilidad 0,95 se necesita (1 − 0,002)ⁿ ≤ 0,05, es decir, n ≥ ln 0,05 / ln 0,998 ≈ 1.496,4, o sea **1.497** unidades. Por eso, para eventos raros se sobremuestrea donde el evento es más probable y se corrige con ponderadores.

### Pregunta 13

Una votación en redes sociales reúne dos millones de participaciones. ¿Qué puede y qué no puede afirmarse con ella?

**Respuesta**

Puede describir lo que opinaron quienes participaron. No puede afirmarse que represente a la población, porque no se conoce con qué probabilidad cada persona podía participar, y esa probabilidad probablemente varía según la afición, el acceso a la plataforma y el interés. Sin probabilidades de inclusión conocidas, las fórmulas de error estándar y margen de error no tienen respaldo. El tamaño no compensa el mecanismo de selección.

### Pregunta 14

¿Por qué el bootstrap dato a dato falla con una serie temporal, y qué se hace en su lugar?

**Respuesta**

Remuestrear dato a dato trata las observaciones como independientes y rompe el orden: destruye la dependencia entre valores cercanos. El resultado subestima la incertidumbre de estadísticos que dependen de esa estructura. La solución es el bootstrap por bloques: se remuestrean tramos consecutivos de largo fijo, que conservan la dependencia local, y se pegan hasta armar una serie del tamaño original. Elegir el largo del bloque es un compromiso entre perder dependencia y quedarse con pocos bloques distintos.

### Pregunta 15

Un estudio observa que quienes usan una aplicación de estudio tienen mejores notas. ¿Puede concluirse que la aplicación mejora las notas? ¿Qué diseño permitiría acercarse a esa conclusión?

**Respuesta**

No necesariamente. Quienes eligen la aplicación pueden ser más motivados, y la motivación también sube las notas: hay un factor de confusión. El estudio es observacional, así que la diferencia mezcla el efecto de la aplicación con quién la eligió. Un diseño experimental, que asigne al azar quién recibe la aplicación, equilibra en promedio los demás factores, y permite leer la diferencia como efecto. Ese razonamiento se profundiza en el bloque de regresión y causalidad.

<!-- pie:inicio -->
---

<div align="center">

**[← B21 Estadística descriptiva](../B21/README.md) · [↩ Volver a la guía del bloque B22](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B23 Inferencia frecuentista →](../B23/README.md)**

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
