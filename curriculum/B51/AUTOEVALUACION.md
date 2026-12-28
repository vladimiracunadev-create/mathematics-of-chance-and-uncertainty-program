<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B51

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1069 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1069-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B50 Economía de casinos](../B50/README.md) · [↩ Volver a la guía del bloque B51](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B52 Datos hípicos →](../B52/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B51](../../assets/diagramas/paginas/curriculum_b51_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y con calculadora solo para comprobar, y después lee la respuesta. Todos los datos son ficticios y las verificaciones numéricas se comprobaron con Python. Ninguna pregunta es una recomendación de apuesta.

### Pregunta 1

¿Qué diferencia hay entre un hecho, una norma y una interpretación? Pon un ejemplo de cada una sobre una carrera.

**Respuesta**: un hecho consta en un registro (la carrera fue de 1.200 metros); una norma la fija un reglamento (hay un peso mínimo); una interpretación es una conclusión que nadie puede comprobar del todo (corrió mal por el barro). Se contrastan de forma distinta: con el registro, con el texto vigente y con datos que aun así pueden dejarla abierta.

### Pregunta 2

Un hipódromo A y otro B ofrecen carreras de 1.200 metros. ¿Se pueden comparar sin más los tiempos? Razona.

**Respuesta**: no. La distancia nominal coincide, pero el trazado (curvas, rectas), la superficie y el estado de la pista pueden diferir, y todo eso cambia el tiempo. Antes de comparar hay que anotar las condiciones y, si no son equivalentes, ajustar con una suposición explícita o declarar que no se puede comparar.

### Pregunta 3

Convierte 1.200 metros a estadios (1 estadio = 201,168 m) y calcula la velocidad media si el tiempo fue de 71,5 s, en m/s y en km/h.

**Respuesta**: 1.200 ÷ 201,168 = 5,965 estadios, casi seis pero no seis. Velocidad: 1.200 ÷ 71,5 = 16,78 m/s; multiplicando por 3,6 se obtiene 60,42 km/h. Verificación: `1200/201.168`, `1200/71.5` y `1200/71.5*3.6` dan 5,9652; 16,7832 y 60,4196.

### Pregunta 4

Clasifica por escala de medición: superficie, estado de pista (firme, bueno, blando, pesado), tiempo y número de participantes.

**Respuesta**: la superficie es categórica nominal (sin orden); el estado de pista es categórica ordinal (hay orden, pero los escalones no son necesariamente iguales); el tiempo es numérico continuo; el número de participantes es numérico discreto. Importa porque cada escala admite resúmenes distintos: tiene sentido promediar tiempos, pero no etiquetas de superficie.

### Pregunta 5

Un pool ficticio de 100.000 unidades tiene un takeout del 18 %. ¿Cuánto queda para repartir? Si 20.000 unidades estaban en el ganador, ¿cuánto cobra cada unidad?

**Respuesta**: quedan 100.000 × 0,82 = 82.000. El pago por unidad es 82.000 ÷ 20.000 = 4,10. Verificación: `100000*(1-0.18)` da 82000.0 y `82000/20000` da 4.1.

### Pregunta 6

Con el pool anterior, los caballos B y C tenían 50.000 y 30.000 unidades. Calcula sus pagos si ganara cada uno y la suma de las probabilidades implícitas de A, B y C.

**Respuesta**: B pagaría 82.000 ÷ 50.000 = 1,64 y C 82.000 ÷ 30.000 = 2,7333. Las probabilidades implícitas son los inversos: 0,2439; 0,6098 y 0,3659, que suman 1,2195, igual que 1 ÷ 0,82. Esa suma supera a uno por la deducción, no por un error. Verificación con Python: la suma da 1.2195121951219512.

### Pregunta 7

¿Por qué no se debe interpretar el pago de un pool como la probabilidad real de que gane un caballo?

**Respuesta**: porque el pago refleja cómo se distribuyó el dinero entre los participantes y la deducción retirada, no una medida del mundo. Las implícitas suman más de uno y dependen de quién apostó cuánto. Pueden ser un dato interesante sobre el reparto, pero no una predicción de la carrera.

### Pregunta 8

Una regla ficticia de handicap asigna 60 kg al de valoración 100 y resta 0,5 kg por cada punto menos. ¿Qué carga lleva un caballo de valoración 90? ¿Y uno de 85?

**Respuesta**: 90 está 10 puntos por debajo: 60 − 5 = 55 kg. 85 está 15 por debajo: 60 − 7,5 = 52,5 kg. Verificación: `60 - 0.5*(100-90)` y `60 - 0.5*(100-85)` dan 55.0 y 52.5. La regla iguala por diseño, pero no garantiza que las posibilidades sean iguales.

### Pregunta 9

Dos caballos empatan en la llegada. Con el neto de 82.000 y una regla ficticia que divide el neto en dos mitades, ¿cuánto cobra cada unidad apostada a A (20.000) y a B (50.000)? ¿Qué te dice el resultado de B?

**Respuesta**: cada mitad es 41.000. A cobra 41.000 ÷ 20.000 = 2,05 por unidad; B cobra 41.000 ÷ 50.000 = 0,82. Que B cobre menos de 1 significa que quien tenía B recupera menos de lo puesto. Muchos reglamentos prevén mecanismos para ello, pero la regla usada aquí es inventada: hay que leer el reglamento de cada jurisdicción. Verificación: `41000/20000` y `41000/50000`.

### Pregunta 10

Los tiempos en pista firme son 71,2; 71,8; 72,4; 70,9 y 71,5 s. En pista pesada son 72,9; 73,5; 74,1; 72,6 y 73,2 s. Halla la diferencia de medias y estandariza 71,0 s en firme y 72,7 s en pesada.

**Respuesta**: las medias son 71,56 y 73,26 s, con diferencia de 1,70 s; la desviación típica muestral es 0,577 s en ambos grupos. Las puntuaciones estándar son (71,0 − 71,56) ÷ 0,577 = −0,97 y (72,7 − 73,26) ÷ 0,577 = −0,97. Ambos tiempos son igual de buenos respecto a su grupo. Límite: son datos inventados y estandarizar por grupo borra diferencias reales entre los caballos de cada grupo.

### Pregunta 11

En una carrera de 8 participantes, ¿de cuántas maneras pueden ocupar los tres primeros puestos, en orden? ¿Implica eso que cada desenlace tiene probabilidad 1/336?

**Respuesta**: 8 × 7 × 6 = 336 ordenaciones. No implica probabilidad 1/336: eso solo valdría si todos los desenlaces fueran igual de probables, y los caballos no son equivalentes. Contar casos posibles no es calcular probabilidades. Verificación: `math.perm(8, 3)` da 336.

### Pregunta 12

Un titular dice que hubo «veinte incidentes» en una temporada. ¿Qué preguntas harías antes de interpretar la cifra?

**Respuesta**: hay que preguntar cuál es el denominador (cuántas carreras o salidas), cómo se define «incidente», quién recogió el dato, en qué periodo y jurisdicción, y si hay datos comparables de otros periodos. Un número absoluto sin base no permite concluir si la situación es buena o mala.

### Pregunta 13

¿Qué es un resultado provisional y por qué importa distinguirlo del oficial cuando se trabaja con datos?

**Respuesta**: es el resultado conocido al terminar la carrera, antes de las revisiones previstas. Puede cambiar por una descalificación o una decisión de los comisarios, y entonces los puestos se reordenan. Por eso hay que anotar cuándo se obtuvo cada dato y si es definitivo; una tabla copiada antes puede quedar desactualizada.

### Pregunta 14

Un jinete gana el 30 % de sus carreras y otro el 10 %. ¿Puedes concluir que el primero monta mejor? ¿Qué más necesitas?

**Respuesta**: no. Pueden diferir en la calidad de los caballos que montan: si el primero monta favoritos y el segundo caballos modestos, la diferencia no se atribuye solo al jinete. Se necesita comparar a igualdad de calidad de montura o reconocer que el efecto no se puede separar con esos datos. Es un caso de factores confundidos.

<!-- pie:inicio -->
---

<div align="center">

**[← B50 Economía de casinos](../B50/README.md) · [↩ Volver a la guía del bloque B51](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B52 Datos hípicos →](../B52/README.md)**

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
