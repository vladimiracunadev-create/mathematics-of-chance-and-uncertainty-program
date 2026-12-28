<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B102

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1341 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1341-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B101 Gestión inmediata después de ganar un premio](../B101/README.md) · [↩ Volver a la guía del bloque B102](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B103 Banca nacional, internacional y gestión financiera →](../B103/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B102](../../assets/diagramas/paginas/curriculum_b102_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, con lápiz y sin ayuda, y solo después lee la respuesta. Todas las cifras son ficticias y las verificaciones numéricas se comprobaron con Python. Ninguna tasa es oficial ni sirve para decidir en un caso real.

### Pregunta 1

Un premio anunciado es de 1.000.000 unidades ficticias y tiene un impuesto único supuesto del 15 %. ¿Cuál es el premio líquido? ¿Por qué no se debe planificar con la cifra anunciada?

**Respuesta**: el impuesto es 1.000.000 por 0,15, es decir, 150.000, y el líquido es 850.000. Se planifica con el líquido porque es el dinero que efectivamente llega; usar el bruto lleva a gastar 150.000 que no existen. Verificación: `1_000_000 * (1 - 0.15)` da 850000.

### Pregunta 2

Explica con una imagen la diferencia entre impuesto único, retención y declaración.

**Respuesta**: el impuesto único es un peaje: se paga una vez y la obligación sobre ese premio queda cerrada. La retención es una fianza: el pagador deja un anticipo a cuenta. La declaración es la cuenta final, donde se compara lo retenido con lo debido. Cuál mecanismo aplica a cada premio lo dice la norma vigente, no la costumbre.

### Pregunta 3

Con un premio de 1.000.000, una retención del 15 % y un impuesto final supuesto del 20 %, ¿qué saldo queda? ¿Y si la retención hubiera sido del 25 %?

**Respuesta**: con el 15 %, se retienen 150.000 y se deben 200.000, de modo que quedan 50.000 por pagar. Con el 25 %, se retienen 250.000 y se deben 200.000, y hay una devolución de 50.000. Verificación: `200000 - 150000` da 50000 y `200000 - 250000` da -50000, que se lee como devolución.

### Pregunta 4

Una persona pasa 150 días en un país A, 120 en B y 95 en C. Ningún país llega a un umbral supuesto de 183 días. ¿Se puede concluir que no es residente en ninguno?

**Respuesta**: no. Los días suman 365, pero la residencia depende de más criterios que los días, como la vivienda, la familia o el centro de intereses, y cada ley define los suyos. La conclusión correcta es que el caso es abierto y exige consultar las leyes locales, los convenios y los criterios de desempate. Verificación: `sum([150, 120, 95])` da 365.

### Pregunta 5

Distingue residencia de fuente y explica cómo se produce la doble tributación.

**Respuesta**: la residencia mira a la persona y la fuente mira a la renta. Un país puede gravar por residencia y otro por fuente. Si una persona residente en A recibe una renta de fuente B, ambos pueden reclamar el impuesto sobre la misma renta, y eso es la doble tributación. Los convenios y los métodos de exención o de crédito sirven para aliviarla.

### Pregunta 6

Una renta extranjera de 200.000 se grava en el país de residencia al 25 % supuesto. Calcula el crédito y el saldo cuando se pagaron 30.000 afuera y cuando se pagaron 60.000.

**Respuesta**: el impuesto interno es 50.000 y es el tope. Con 30.000 pagados, el crédito es 30.000 y quedan 20.000 por pagar. Con 60.000 pagados, el crédito es 50.000, el saldo es 0 y quedan 10.000 sin recuperar en este modelo. Verificación: `min(30000, 50000)` da 30000 y `min(60000, 50000)` da 50000.

### Pregunta 7

Tres personas aportaron en proporción 2, 2 y 1 por un boleto que ganó 900.000. ¿Cuánto corresponde a cada una, y cuánto queda neto con un impuesto supuesto del 20 % por parte?

**Respuesta**: la suma de las partes es 5, y cada unidad vale 180.000. Las partes son 360.000, 360.000 y 180.000. Los netos son 288.000, 288.000 y 144.000, que suman 720.000. Verificación: `900000 * 2 / 5` da 360000.0 y `360000 * 0.8` da 288000.0. El acuerdo escrito es la prueba de la atribución.

### Pregunta 8

Un vehículo de 120.000 es el premio, con un impuesto supuesto del 20 % sobre su valor. ¿Cuánto efectivo se necesita? ¿Qué pasa si la administración lo valora en 150.000?

**Respuesta**: el impuesto es 24.000, que debe pagarse en dinero aunque no se haya recibido dinero. Con un valor de 150.000, el impuesto sube a 30.000, es decir, 6.000 más. Es el problema de liquidez fiscal, y muestra que la valoración es un supuesto que debe documentarse. Verificación: `120000 * 0.2` da 24000.0 y `150000 * 0.2` da 30000.0.

### Pregunta 9

Con 500.000 invertidos a un 4 % anual y un impuesto supuesto del 18 % sobre la renta, ¿cuál es la renta neta y el rendimiento neto sobre el capital?

**Respuesta**: la renta anual es 20.000 y el impuesto es 3.600, de modo que la renta neta es 16.400. El rendimiento neto es 16.400 dividido entre 500.000, es decir, 3,28 %. Equivale a multiplicar el 4 % por el factor 0,82. Verificación: `500000 * 0.04 * 0.82` da 16400.0 y `16400 / 500000` da 0.0328.

### Pregunta 10

¿Por qué una cifra jurídica o tributaria debe llevar siempre fuente y fecha de consulta?

**Respuesta**: porque las normas tienen jerarquía y vigencia: pueden modificarse o derogarse, y una circular puede quedar desactualizada si cambia la ley. Sin fuente primaria y fecha, nadie puede reproducir ni comprobar el dato, y una cifra sin dueño es una hipótesis. Por eso la matriz comparada marca cada celda como verificada, por verificar o no aplicable.

### Pregunta 11

¿Qué diferencia hay entre corregir un error de buena fe y evadir? ¿Qué papel tiene la documentación?

**Respuesta**: corregir un error es informar y regularizar lo que se omitió sin intención; la evasión es el incumplimiento deliberado u ocultamiento de lo que la ley exige informar. La documentación ayuda a demostrar los hechos y la buena fe, y permite corregir rápido. Este bloque no enseña a evadir; enseña a detectar riesgos y a pedir ayuda a tiempo.

### Pregunta 12

¿Qué función cumplen los reportes internacionales como CRS, FATCA y CARF, y por qué no se deben presumir aplicables en todos los casos?

**Respuesta**: son marcos de transparencia por los que las administraciones intercambian o reciben información sobre cuentas o activos. CRS y CARF son marcos de la OCDE y FATCA es una ley de Estados Unidos. Cada uno tiene su alcance, sus países participantes y sus fechas, así que su aplicación a un caso concreto debe verificarse en fuentes oficiales y con asesoría habilitada.

### Pregunta 13

Un simulador de impuestos calcula siempre con una tasa fija escrita dentro del código. ¿Qué problema tiene y cómo se corrige?

**Respuesta**: esconde un supuesto. Si la tasa cambia, o el usuario está en otra jurisdicción o fecha, el programa da un resultado engañoso sin avisar. Se corrige parametrizando la tasa, el mecanismo, la jurisdicción y la fecha de vigencia como entradas, y haciendo que la salida los repita junto al resultado y diga que es un escenario ficticio.

<!-- pie:inicio -->
---

<div align="center">

**[← B101 Gestión inmediata después de ganar un premio](../B101/README.md) · [↩ Volver a la guía del bloque B102](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B103 Banca nacional, internacional y gestión financiera →](../B103/README.md)**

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
