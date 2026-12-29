<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B87

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1677 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1677-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B86 Fundamentos cuánticos](../B86/README.md) · [↩ Volver a la guía del bloque B87](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B88 Optimización cuántica →](../B88/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B87](../../assets/diagramas/paginas/curriculum_b87_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin calculadora, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todas las clases del bloque son fichas por desarrollar, y estas preguntas no certifican su dominio.

### Pregunta 1

Un amigo dice que un computador cuántico «prueba todas las soluciones a la vez, así que resuelve cualquier búsqueda al instante». ¿Qué le responderías?

**Respuesta**: que la superposición no basta. Al medir solo se obtiene un resultado, y sin interferencia bien diseñada sería uno cualquiera. Grover consigue una ganancia cuadrática, de N a raíz de N consultas, y es óptima para la búsqueda no estructurada. No es instantánea ni general.

### Pregunta 2

Con ocho elementos y uno marcado, ¿cuántas rondas de Grover conviene hacer y qué probabilidad de acierto se obtiene?

**Respuesta**: dos rondas, con probabilidad 0,9453. Con una ronda sale 0,7812 y con tres baja a 0,3301. Verificación: simulación con listas de números que refleja respecto del promedio tras invertir el signo del elemento marcado.

### Pregunta 3

Para N igual a 16, theta cumple que su seno vale 1/4. Calcula la probabilidad tras k rondas para k de 0 a 4.

**Respuesta**: es el seno al cuadrado de (2k más 1) por theta. Da 0,0625; 0,4727; 0,9084; 0,9613 y 0,5817. Se maximiza en k igual a 3; con cuatro rondas se pasa de la vertical. Verificación: `sin((2*k+1)*asin(1/4))**2`.

### Pregunta 4

Buscas en una colección de un millón de elementos sin orden. ¿Cuántas consultas necesita Grover y cuántas el método clásico en promedio?

**Respuesta**: Grover, unas 785 (pi cuartos por mil, que es 785,4, redondeado hacia abajo); el método clásico, unas 500.000,5 en promedio. La proporción es de unas 637 a una, pero solo en consultas: no incluye el costo del oráculo ni de los datos.

### Pregunta 5

¿Por qué el costo de construir el oráculo puede anular la ventaja de Grover?

**Respuesta**: porque cada consulta es un circuito completo, reversible, que suele costar al menos tanto como el verificador clásico y a menudo el doble por tener que deshacer los cálculos. Si el verificador usa mil puertas, 785 consultas exigen del orden de millón y medio de puertas. La ventaja en consultas no es ventaja en puertas ni en tiempo.

### Pregunta 6

En estimación de fase con tres qubits, ¿qué resultado se mide si phi vale 3/8, y qué distribución sale si phi vale 1/3?

**Respuesta**: con 3/8 se mide 3 con probabilidad uno, porque es una fracción binaria exacta. Con 1/3 sale una distribución: para los valores 0 a 7, 0,0156; 0,0316; 0,1749; 0,6878; 0,0469; 0,0186; 0,0126 y 0,0119. El más probable es 3, que equivale a 0,375. Verificación: suma directa de exponenciales complejas.

### Pregunta 7

Con p igual a 0,3, calcula la cota de error de la estimación de amplitud con M igual a 256 y las muestras clásicas que dan la misma desviación típica.

**Respuesta**: la cota es dos pi por raíz de 0,21 entre 256, más pi al cuadrado entre 256 al cuadrado, es decir, 0,0114. El muestreo clásico necesita n igual a 0,21 entre 0,0114 al cuadrado, unas 1.616 muestras. Es una comparación de peor caso, sin ruido ni costo por aplicación.

### Pregunta 8

¿Cuánta memoria exige simular de forma directa 30 qubits y cuánta 40, con 16 bytes por amplitud?

**Respuesta**: 2 elevado a 30 por 16 bytes son 16 gibibytes; 2 elevado a 40 por 16 son 16 tebibytes, es decir, 1.024 veces más. Cada qubit adicional duplica la memoria. Verificación: `2**30*16/2**30` da 16.

### Pregunta 9

Factoriza 15 reduciéndolo a un período, con base 7.

**Respuesta**: las potencias de 7 módulo 15 son 1, 7, 4, 13, 1, así que el período es 4. Entonces 7 al cuadrado es 49 y el máximo común divisor de 48 y 15 es 3, y el de 50 y 15 es 5. De modo que 15 es 3 por 5. La parte cuántica de Shor sirve para hallar el período cuando el número es gigantesco.

### Pregunta 10

Si cada puerta de un circuito falla con probabilidad 0,001, ¿con qué probabilidad sale bien un circuito de mil puertas y uno de diez mil, sin corrección de errores?

**Respuesta**: con 0,999 elevado a 1.000, unas 0,368; con 0,999 elevado a 10.000, unas 0,0000453, prácticamente nunca. Por eso los circuitos largos requieren corrección de errores. Verificación: `0.999**1000` y `0.999**10000`.

### Pregunta 11

Con tres copias de un bit y error independiente de 0,1 por copia, ¿con qué probabilidad falla el voto por mayoría?

**Respuesta**: falla si se equivocan dos o tres copias: 3 por 0,1 al cuadrado por 0,9 más 0,1 al cubo, igual a 0,028, mejor que 0,1. En lo cuántico no se puede copiar un estado desconocido, así que se usan códigos con síndromes, pero la idea de redundancia es la misma.

### Pregunta 12

Un paso cuántico tarda mil veces más que uno clásico. ¿A partir de qué tamaño N gana Grover en tiempo, ignorando datos y oráculo?

**Respuesta**: gana cuando mil por la raíz de N es menor que N, es decir, para N mayor que un millón. Y eso sin contar la carga de datos ni la corrección de errores, que elevan el umbral. De ahí la importancia de distinguir ventaja teórica de práctica.

### Pregunta 13

Un modelo acierta el 55 por ciento de 1.000 lanzamientos de una moneda justa. ¿Prueba que predice el azar?

**Respuesta**: no. Con probabilidad 0,5 el número esperado de aciertos es 500 y la desviación típica es unos 15,8, de modo que 550 está a 3,16 desviaciones. Es raro para un solo modelo, pero si se probaron muchos y se presenta el mejor, es esperable. Hay que evaluar con datos nuevos; ni la inteligencia artificial ni la computación cuántica predicen un sorteo genuinamente aleatorio.

### Pregunta 14

Clasifica estas frases como teoría, simulación, experimento o afirmación comercial: «Grover necesita del orden de raíz de N consultas», «un programa clásico calculó el circuito de 12 qubits», «nuestra máquina resolverá la logística mundial en cinco años».

**Respuesta**: la primera es teoría, un teorema sobre el modelo de consultas. La segunda es simulación. La tercera es afirmación comercial, una promesa sin evidencia. Un experimento sería un dato medido en una máquina concreta, con su ruido y su fecha, que habría que verificar en fuente primaria.

<!-- pie:inicio -->
---

<div align="center">

**[← B86 Fundamentos cuánticos](../B86/README.md) · [↩ Volver a la guía del bloque B87](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B88 Optimización cuántica →](../B88/README.md)**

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
