<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 55 — Auditoría hípica

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1126 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1126-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B54 Mercados hípicos](../B54/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B56 Deportes: datos →](../B56/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 55 — Auditoría hípica](../../assets/diagramas/bloques/B55.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque enseña a mirar con rigor los datos de las carreras de caballos sin acusar a nadie. Una auditoría es una revisión ordenada: se parte de unos registros, se comprueba si son coherentes y se cuenta qué se encontró y qué no. La palabra clave es «ordenada». Una auditoría no es una cacería ni una opinión con cifras.

El bloque nace de una frase de su justificación: la auditoría hípica debe proteger la integridad, los datos y el bienestar, sin acusar desde anomalías. Fíjate en las tres cosas que se protegen. La integridad es que el resultado de una carrera sea el que de verdad ocurrió. Los datos son el material con el que se reconstruye lo que ocurrió. El bienestar es el de los animales, que son los participantes que no pueden declarar.

Fíjate también en lo que la frase prohíbe: acusar desde anomalías. Una anomalía es un dato raro. Un dato raro puede venir de un fraude, pero casi siempre viene de algo más corriente: un reloj mal sincronizado, una casilla mal copiada, una pista mojada, un caballo que simplemente tuvo un día extraordinario. La disciplina de este bloque consiste en no saltar de «raro» a «culpable».

El temario recorre tres territorios. El primero es el de los datos: cómo se registran, cómo se protegen de cambios no autorizados, cómo se detectan huecos y valores extraños. El segundo es el de la prueba: cómo se documenta una evidencia, cómo se explica un hallazgo y cómo se escribe un informe que otra persona pueda repetir. El tercero es el de las personas y las instituciones: quién tiene competencia para decidir, cómo se protege a quien alerta y cómo se evita dañar a inocentes.

Es un bloque conceptual y metodológico. No encontrarás aquí instrucciones para apostar ni para esquivar controles, ni se nombran casos reales ni personas. Los ejemplos usan datos inventados y los números que aparecen se comprobaron con código. Lo que se aprende es un método de análisis que sirve igual en una carrera, en un laboratorio o en una oficina de cuentas.

Una advertencia sobre el estado del trabajo. El temario de las veintidós clases está revisado, pero ninguna de ellas está desarrollada todavía. De todo el programa, solo cinco clases de B01 (C01, C02, C03, C04 y C05) lo están. Este documento explica lo que se estudiará en cada clase de B55 y cómo encajan, pero no sustituye a las clases ni debe leerse como una clase terminada o revisada por una persona independiente.

Y una advertencia sobre el alcance. Las normas de cada país, de cada hipódromo y de cada organismo cambian con el tiempo. Cuando una clase hable de reglas concretas, habrá que verificarlas con la fuente primaria y con su fecha de vigencia. Aquí se enseña a leer una norma, no se afirma lo que dice ninguna en particular.

## Por qué está en ese lugar de la ruta

B55 exige tres bloques previos: [B52](../B52/README.md), [B91](../B91/README.md) y [B94](../B94/README.md). Cada uno aporta una pieza distinta, y conviene saber cuál.

El bloque B52 trata los datos hípicos. De él vienen las ideas de qué se registra en una carrera, qué significa cada campo y qué limitaciones tiene un conjunto de datos de este deporte. Sin eso, auditar sería como corregir un texto escrito en un idioma que no se conoce. Para detectar un tiempo extraño hay que saber primero qué es un tiempo normal en esa pista y a esa distancia.

El bloque B91 trata la seguridad informática. De él vienen las nociones de acceso, de registro de actividad y de protección de sistemas. Una auditoría de datos depende de que los sistemas que los guardan sean confiables. Si cualquiera puede editar una tabla sin dejar huella, ninguna revisión estadística sirve de nada.

El bloque B94 trata la integridad y el antifraude. De él vienen las ideas generales de cómo se manipula una información, qué señales suelen aparecer y por qué la prudencia importa tanto como la sospecha. B55 aplica esas ideas a un terreno concreto, el de las carreras de caballos, y añade lo que ese terreno tiene de propio: cronometrajes, inscripciones, documentación de los animales y organismos competentes.

Hay además una razón de método. En esta ruta se aprende a razonar con incertidumbre, y la auditoría es el lugar donde esa habilidad tiene consecuencias para personas reales. Equivocarse en un ejercicio de probabilidades no daña a nadie. Equivocarse en una acusación sí. Por eso este bloque llega tarde en la ruta: necesita los datos, la seguridad y la integridad ya entendidos, y necesita que el estudiante haya aprendido a desconfiar de sus propias conclusiones.

Por último, B55 es un ejemplo de transferencia. Todo lo que aquí se estudia sobre trazabilidad, falsos positivos o informes reproducibles se puede trasladar a otros ámbitos. Si dominas el método en un caso, sabrás aplicarlo en otro.

## Antes de empezar

No hace falta saber de caballos. Conviene tener claros los conceptos de media, desviación típica y porcentaje, y entender qué es una probabilidad condicional, porque aparecerá al hablar de falsos positivos. Si algo de eso se te ha olvidado, repasa los bloques de aritmética y estadística descriptiva antes de seguir.

Tampoco hace falta programar. En el bloque se usa Python como cuaderno de comprobación, con fragmentos muy cortos. Verás tres herramientas: el módulo de estadística básica, el de resúmenes criptográficos y las operaciones de aritmética simple. Basta con leer el resultado y compararlo con el tuyo.

Tres hábitos te servirán desde el primer día. El primero es separar siempre lo que se observó de lo que se interpreta. «El tiempo registrado fue de 65,0 segundos» es una observación. «Alguien manipuló el reloj» es una interpretación. Las dos frases son muy distintas y solo la primera es un hecho.

El segundo hábito es hacerse la pregunta alternativa. Ante cualquier hallazgo, escribe al menos dos explicaciones que no impliquen mala fe y comprueba si los datos las descartan. El tercero es anotar todo lo que haces, de modo que otra persona pueda repetirlo y llegar a lo mismo.

Una nota sobre el vocabulario. Se habla de «operador» para quien gestiona un sistema o una competición, de «proveedor» para quien entrega datos o servicios a terceros y de «organismo competente» para la institución con autoridad para investigar y decidir. Ninguno de esos términos supone culpa. Son papeles dentro de un sistema, y cada uno tiene sus controles.

Por último, una cuestión de ánimo. Este tema puede producir una sensación de desconfianza permanente. No es el objetivo. La auditoría bien hecha produce lo contrario: confianza fundada, porque se sabe qué se comprobó, cómo y con qué límites. Auditar no es sospechar de todos; es poder demostrar que las cosas están en orden, o localizar con precisión dónde no lo están.

## Mapa del bloque

El bloque tiene veintidós clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases que construyen las ideas básicas: fraude documental, integridad de resultados, datos anómalos, trazabilidad, controles de operador, gobernanza, explicabilidad, revisión humana, ética e informe reproducible. La segunda, llamada profundización y transferencia, reúne doce clases que bajan a casos y herramientas: inscripciones, control de cambios, cronometraje, accesos, incidentes, falsos positivos, sesgo por disponibilidad de datos, proveedores, organismos competentes, bienestar animal, denunciantes e informe sin atribuciones infundadas.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  T[Trazabilidad] --> CC[Control de cambios]
  T --> I[Integridad de resultados]
  F[Fraude documental] --> I
  I --> A[Datos anómalos]
  A --> FP[Falsos positivos]
  A --> CR[Anomalías de cronometraje]
  FP --> RH[Revisión humana]
  RH --> IR[Informe reproducible]
  IR --> IS[Informe sin atribuciones infundadas]
  G[Gobernanza] --> OC[Organismos competentes]
  G --> CO[Controles de operador]
  CO --> AC[Accesos a sistemas]
  E[Ética] --> D[Denunciantes]
  E --> RH
```

La primera figura es el recorrido de una alerta. Se lee de izquierda a derecha: un dato se registra con trazabilidad, pasa controles de calidad, puede disparar una alerta, la revisa una persona que busca explicaciones alternativas y, solo entonces, aparece en un informe. La flecha punteada que vuelve atrás recuerda que, si faltan datos o hay dudas, se regresa al registro en lugar de seguir adelante.

![Recorrido de una alerta, desde el registro del dato hasta el informe de evidencia](../../assets/diagrams/B55/01-del-dato-al-informe.svg)

Fíjate en el recuadro inferior de la figura. Dice qué se entrega y qué no. Se entregan hechos verificados, método, versión de los datos y límites. No se entregan culpables ni intenciones. Esa frontera entre describir y atribuir es el corazón del bloque, y volverá en casi todas las clases.

La segunda figura explica por qué esa frontera es tan importante. Es un embudo con un caso ficticio: de mil carreras revisadas, solo dos tienen una irregularidad real, y aun así un detector razonablemente bueno marca cerca de cincuenta. Casi todas las alertas son falsas alarmas. Más adelante, en los ejemplos, haremos la cuenta paso a paso.

![Embudo de alertas: de mil carreras, unas cincuenta alertas y menos de dos reales](../../assets/diagrams/B55/02-embudo-de-alertas.svg)

El embudo no dice que los detectores sean inútiles. Dice que una alerta es el comienzo de una pregunta, no el final de una investigación. Cuando lo que se busca es muy raro, aunque el detector sea bueno, la mayoría de sus avisos serán errores. Esa idea se llama efecto de la tasa base y explica casi toda la prudencia que pide el bloque.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B55-C01 — Fraude documental](B55-C01.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C02 — Integridad de resultados](B55-C02.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C03 — Datos anómalos](B55-C03.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C04 — Trazabilidad](B55-C04.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C05 — Controles de operador](B55-C05.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C06 — Gobernanza](B55-C06.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C07 — Explicabilidad](B55-C07.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C08 — Revisión humana](B55-C08.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C09 — Ética](B55-C09.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C10 — Informe reproducible](B55-C10.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C11 — Integridad de inscripciones y resultados](B55-C11.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C12 — Control de cambios en datos](B55-C12.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C13 — Anomalías de cronometraje](B55-C13.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C14 — Controles de acceso a sistemas](B55-C14.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C15 — Registro de incidentes](B55-C15.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C16 — Falsos positivos y explicaciones alternativas](B55-C16.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C17 — Sesgo por disponibilidad de datos](B55-C17.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C18 — Auditoría de proveedores](B55-C18.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C19 — Integridad deportiva y organismos competentes](B55-C19.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C20 — Bienestar animal y documentación](B55-C20.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C21 — Protección de denunciantes](B55-C21.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
| [B55-C22 — Informe de evidencia sin atribuciones infundadas](B55-C22.md) | 📝 ficha (por desarrollar) | B52, B91, B94 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción responde a una pregunta, expone la idea central, da un ejemplo breve, señala lo que suele costar y dice con qué otras clases se conecta. Las veintidós clases son fichas por desarrollar: el temario está revisado, pero ninguna está escrita todavía. Los ejemplos son inventados.

### B55-C01 — Fraude documental

¿Cómo se reconoce que un papel o un archivo no es lo que dice ser? La idea central es que un documento es una afirmación, y toda afirmación puede comprobarse contra otra fuente independiente. Un certificado, una inscripción o una hoja de resultados dicen algo sobre el mundo, y esa afirmación se contrasta con registros paralelos. Un ejemplo ficticio: una hoja de resultados indica que el caballo B llegó segundo, pero el registro de la fotografía de llegada, guardado por otra persona, lo sitúa tercero. La discrepancia no prueba mala intención, pero obliga a averiguar cuál de los dos registros es el fiel. Lo que más cuesta es no confundir un error de copia con una falsificación. La clase se apoya en lo aprendido en B94 y abre el camino a Integridad de resultados y a Trazabilidad, que ofrecen las herramientas para contrastar.

### B55-C02 — Integridad de resultados

¿Qué significa que el resultado publicado de una carrera sea íntegro? Significa que coincide con lo que ocurrió y que nadie lo cambió después sin dejar rastro. La clase separa tres capas: el hecho (el orden real de llegada), el registro (lo que se anotó) y la publicación (lo que se difundió). Cada paso entre capas es una oportunidad de error o de manipulación, y por tanto un punto donde conviene un control. Un caso ficticio: se corrige un puesto una hora después de publicarse; la corrección es legítima si queda anotado quién la pidió, por qué y con qué prueba. Cuesta entender que integridad no es lo mismo que exactitud: un dato puede ser íntegro y estar equivocado desde el origen. Conecta con Fraude documental, Control de cambios en datos y Anomalías de cronometraje.

### B55-C03 — Datos anómalos

¿Qué es un dato raro y qué hacemos con él? Un dato anómalo es un valor que se aparta de lo que el resto de los datos hace esperar. La clase presenta dos maneras de medir ese apartamiento: contar cuántas desviaciones típicas separan un valor de la media y comparar con la mediana y su desviación robusta. Un ejemplo breve: en diez tiempos de una prueba ficticia, un tiempo de 65,0 segundos se aleja unas tres desviaciones de la media del grupo. La clase insiste en que anómalo no significa incorrecto ni sospechoso: significa merecedor de una mirada. Lo que más cuesta es resistir la tentación de borrar el valor incómodo para que el modelo funcione. Se conecta con Falsos positivos, Cronometraje y Sesgo por disponibilidad de datos.

### B55-C04 — Trazabilidad

¿Puedo reconstruir de dónde salió un dato y qué le pasó por el camino? La trazabilidad es la capacidad de seguir un dato desde su origen hasta su uso, con quién lo tocó y cuándo. La clase explica el registro de actividad, las versiones y los resúmenes criptográficos, que sirven para detectar que algo cambió sin necesidad de ver qué. Un ejemplo ficticio: tres registros encadenados, cada uno con el resumen del anterior, de modo que alterar el segundo estropea los resúmenes de todos los que le siguen. Cuesta distinguir entre registrar mucho y registrar bien: un diario enorme que nadie puede leer no es trazabilidad. Conecta con Control de cambios, Registro de incidentes y Informe reproducible.

### B55-C05 — Controles de operador

¿Qué controles debe tener quien gestiona una competición o un sistema de datos? Un operador es quien administra, y por eso concentra poder sobre los registros. La idea central es que los controles no parten de la desconfianza hacia las personas, sino del reconocimiento de que cualquiera se equivoca. Se estudian la separación de funciones, la doble verificación y las revisiones periódicas. Un ejemplo ficticio: quien carga los resultados no es quien los aprueba. Cuesta ver que un control mal diseñado se convierte en una formalidad que nadie lee. La clase se apoya en B91 y se prolonga en Controles de acceso, Gobernanza y Auditoría de proveedores.

### B55-C06 — Gobernanza

¿Quién decide qué, con qué reglas y con qué rendición de cuentas? La gobernanza es el conjunto de papeles, normas y procedimientos que reparten las decisiones. Para auditar hace falta saber primero quién tiene la responsabilidad de cada cosa, porque un hallazgo sin destinatario no sirve. Se estudian conceptos como competencia, conflicto de intereses y rendición de cuentas. Un ejemplo ficticio: si un auditor interno depende del mismo responsable al que audita, su independencia queda comprometida. Lo que cuesta es acostumbrarse a que la respuesta correcta suele depender de la jurisdicción y de la fecha, y debe verificarse en el texto vigente. Conecta con Controles de operador, Organismos competentes y Ética.

### B55-C07 — Explicabilidad

¿Puedo explicar por qué un sistema marcó una carrera como sospechosa? La explicabilidad es la capacidad de decir, en lenguaje humano, qué datos y qué regla llevaron a una alerta. La clase sostiene que una alerta que no se puede explicar no se puede revisar ni defender. Se comparan reglas simples, como un umbral, con modelos más complejos, y se discute qué se gana y qué se pierde con cada uno. Un ejemplo ficticio: «el tiempo estuvo a más de tres desviaciones del grupo» es explicable; «el sistema dio puntuación alta» no lo es. Cuesta aceptar que a veces conviene un método algo menos potente pero comprensible. Conecta con Datos anómalos, Revisión humana y Falsos positivos.

### B55-C08 — Revisión humana

¿Qué papel tiene una persona cuando un sistema ya ha marcado una alerta? La clase defiende que la persona no está para firmar lo que dice la máquina, sino para dudar de ella con método. Revisar es buscar explicaciones alternativas, pedir datos que faltan y registrar el razonamiento. Un ejemplo ficticio: ante un tiempo muy rápido, la revisora comprueba el estado de la pista, la sincronización del reloj y el tramo medido antes de concluir nada. Lo que más cuesta es el llamado sesgo de automatización, la tendencia a creer lo que dice la máquina por el simple hecho de que lo dice. Conecta con Explicabilidad, Falsos positivos y Ética.

### B55-C09 — Ética

¿Qué debemos y qué no debemos hacer con los datos y con las personas que aparecen en ellos? La ética de la auditoría descansa en unas pocas ideas: proporcionalidad, presunción de inocencia, minimización de datos y respeto al debido proceso. La clase las explica con casos de dilema, no con listas de prohibiciones. Un ejemplo ficticio: publicar el nombre de una persona por una alerta no confirmada puede causar un daño que ninguna rectificación posterior repara. Cuesta ver que también existe un daño por omisión, el de callar algo que sí está probado. Conecta con Gobernanza, Revisión humana, Denunciantes e Informe sin atribuciones infundadas.

### B55-C10 — Informe reproducible

¿Cómo escribo un informe que otra persona pueda repetir y llegar al mismo resultado? Un informe reproducible dice qué datos usó, en qué versión, qué pasos siguió y con qué herramientas. La clase enseña a fijar las entradas con un resumen criptográfico, a guardar las semillas de cualquier proceso aleatorio y a separar los hechos de las conclusiones. Un ejemplo ficticio: el informe incluye el resumen del archivo analizado, de modo que cualquiera comprueba que trabaja con el mismo. Lo que cuesta es documentar mientras se trabaja y no después, cuando ya se olvidó qué se hizo. Se apoya en Trazabilidad y desemboca en Informe sin atribuciones infundadas.

### B55-C11 — Integridad de inscripciones y resultados

¿Qué puede fallar entre que un caballo se inscribe y que su resultado se publica? La clase sigue el ciclo completo de una participación: inscripción, admisión, carrera, resultado y reclamaciones. En cada etapa hay datos que deben coincidir con los de la etapa anterior. Un ejemplo ficticio: un caballo aparece en los resultados pero no figura en la lista de admitidos, y la discrepancia obliga a revisar ambos registros. Cuesta mantener a la vez la visión de conjunto y el detalle de cada paso. Conecta con Integridad de resultados, Fraude documental y Control de cambios en datos, y las reúne en un recorrido continuo.

### B55-C12 — Control de cambios en datos

¿Cómo se gestiona una corrección sin destruir la historia? Un control de cambios exige que cada modificación quede registrada con autor, fecha, motivo y valor anterior, y que el valor anterior no se borre. La clase compara el borrado con la anotación de una nueva versión. Un ejemplo ficticio: un tiempo corregido de 72,4 a 72,1 segundos conserva ambas cifras y la razón del cambio. Lo que más cuesta es aceptar que corregir a escondidas, aunque se corrija bien, destruye la confianza. Se apoya en Trazabilidad, se vincula con Controles de acceso y alimenta el Registro de incidentes.

### B55-C13 — Anomalías de cronometraje

¿Qué hace sospechoso un tiempo y qué lo hace simplemente inusual? La clase estudia cómo se mide el tiempo en una carrera, qué errores introducen los relojes y la sincronización, y cómo se comparan tiempos de pistas, distancias y estados del terreno distintos. Un ejemplo ficticio: un tiempo rápido en un tramo es poco informativo si la pista se declaró rápida ese día y otros caballos también corrieron más que de costumbre. Cuesta separar el efecto del terreno del efecto del caballo. Conecta con Datos anómalos, Falsos positivos y Sesgo por disponibilidad de datos, y con los conceptos de B52 sobre tiempos y pistas.

### B55-C14 — Controles de acceso a sistemas

¿Quién puede ver y quién puede modificar cada dato? La clase aplica la idea de privilegio mínimo: cada persona recibe solo el acceso que necesita para su tarea. Se estudian cuentas personales, registros de entrada, revocación de permisos y revisión periódica de quién tiene qué. Un ejemplo ficticio: una cuenta compartida impide saber quién editó un resultado, y por eso se sustituye por cuentas individuales. Lo que cuesta es que los controles de acceso parecen una molestia hasta el día en que hace falta atribuir un cambio. Se apoya en B91, y se enlaza con Controles de operador, Control de cambios y Registro de incidentes.

### B55-C15 — Registro de incidentes

¿Cómo se documenta algo que salió mal o parece haber salido mal? Un registro de incidentes anota qué se observó, cuándo, quién lo notó, qué se hizo y qué se decidió. La clase insiste en que se registra lo observable, no las sospechas sobre personas. Un ejemplo ficticio: «el reloj de meta marcó cero segundos de retraso respecto a la fotografía en dos carreras seguidas» es un registro útil; «el cronometrador hizo trampa» no lo es. Cuesta ser breve y exacto a la vez. Conecta con Trazabilidad, Controles de acceso y Denunciantes, y es la materia prima de los informes.

### B55-C16 — Falsos positivos y explicaciones alternativas

¿Por qué casi todas las alertas de un buen detector pueden ser falsas? Un falso positivo es una alerta sin irregularidad real. La clase explica el efecto de la tasa base con un cálculo de probabilidad condicional: cuando lo buscado es muy raro, hasta un detector bueno produce más falsas alarmas que aciertos. Un ejemplo ficticio: con dos irregularidades reales en mil carreras, solo unas tres de cada cien alertas son reales. Se practica también a listar explicaciones alternativas y a ver qué dato las separaría. Cuesta pensar en frecuencias en lugar de en porcentajes. Se apoya en Datos anómalos y sostiene Revisión humana y el Informe sin atribuciones infundadas.

### B55-C17 — Sesgo por disponibilidad de datos

¿Qué pasa con lo que no se midió? Hay carreras con cronometraje electrónico completo y carreras sin él, y hay pistas bien documentadas y otras casi sin registros. La clase explica que auditar solo lo que se puede medir produce una imagen sesgada: las anomalías aparecen donde hay datos, no necesariamente donde hay problemas. Un ejemplo ficticio: si el sistema revisa solo las carreras con cronometraje electrónico, una pista sin ese equipo parecerá «limpia» por ausencia de datos, no por falta de irregularidades. Cuesta recordar que ausencia de alertas no es ausencia de problemas. Conecta con Datos anómalos, Auditoría de proveedores y B52.

### B55-C18 — Auditoría de proveedores

¿Cómo se audita a quien nos entrega los datos o los servicios? Un proveedor, como una empresa de cronometraje o de datos, es una pieza de la cadena de confianza. La clase propone revisar contratos, controles, registros y la forma en que se corrigen los errores, con verificaciones por muestreo. Un ejemplo ficticio: se pide a un proveedor las versiones anteriores de un conjunto de resultados y se comprueba si los cambios están documentados. Cuesta mantener el equilibrio entre confiar y verificar. Se enlaza con Controles de operador, Controles de acceso y Gobernanza, y retoma las ideas de B91 sobre terceros.

### B55-C19 — Integridad deportiva y organismos competentes

¿Quién investiga y quién sanciona cuando hay indicios de irregularidad? La clase aclara que el auditor describe y el organismo competente decide. Se estudia cómo identificar la institución con competencia en un caso, qué información necesita y por qué conviene remitir la evidencia sin atribuir intenciones. Un ejemplo ficticio: un auditor que encuentra un patrón anómalo lo comunica al organismo que corresponde, con su método y sus límites, en lugar de difundirlo. Cuesta recordar que quién es competente depende de la jurisdicción y de la fecha, y debe verificarse en fuentes primarias. Conecta con Gobernanza, Ética y Protección de denunciantes.

### B55-C20 — Bienestar animal y documentación

¿Cómo se documenta el bienestar de los animales de manera que pueda auditarse? La clase trata los registros que acompañan a un caballo: identificación, controles veterinarios, descansos y tratamientos. La idea central es que el bienestar también deja huella documental, y que un hueco en esa documentación es una señal que merece atención. Un ejemplo ficticio: un caballo compite varias veces en pocos días sin que conste su control veterinario, y la ausencia se trata como un dato a aclarar, no como una prueba. Cuesta evitar el juicio sobre las personas y centrarse en el registro. No se dan pautas veterinarias; esas competen a profesionales. Conecta con Fraude documental y Organismos competentes.

### B55-C21 — Protección de denunciantes

¿Cómo se protege a quien da la alarma? La clase explica por qué un sistema sin canales seguros pierde información valiosa y por qué la confidencialidad es parte del diseño de una auditoría. Se estudian los canales de aviso, el trato de la identidad y la prohibición de represalias como principios, sin afirmar el texto de ninguna ley concreta. Un ejemplo ficticio: un empleado nota que se editan resultados y puede avisar sin que su nombre llegue al sujeto del aviso. Cuesta equilibrar la protección de quien alerta con los derechos de quien es mencionado. Conecta con Ética, Registro de incidentes y Organismos competentes.

### B55-C22 — Informe de evidencia sin atribuciones infundadas

¿Cómo se escribe un informe que informe sin acusar? El informe final separa cuatro cosas: hechos comprobados, interpretaciones posibles, hipótesis descartadas y límites. La clase enseña un lenguaje cuidadoso: «el registro presenta una discrepancia de tres puestos» en lugar de «se amañó el resultado». Un ejemplo ficticio: el informe incluye una lista de explicaciones alternativas y qué dato permitiría distinguirlas. Cuesta resistir la presión de dar un culpable. Es la clase de cierre: reúne Informe reproducible, Falsos positivos, Revisión humana, Ética y Organismos competentes.

## Conceptos clave paso a paso

### Hecho, indicio, hipótesis y conclusión

Casi todo el bloque descansa en distinguir cuatro tipos de enunciado. Un hecho es algo que se observó y se puede comprobar: «el registro dice 65,0 segundos». Un indicio es un hecho que apunta en alguna dirección sin probarla: «ese tiempo es muy distinto al de los demás». Una hipótesis es una explicación posible: «el reloj arrancó tarde». Una conclusión es una hipótesis que sobrevivió a las pruebas que podían refutarla.

Piensa en un médico ante una fiebre. La fiebre es un hecho. Es un indicio de infección, pero también puede venir de otras causas. Cada causa es una hipótesis, y el médico pide pruebas para separarlas. La analogía tiene un límite: un diagnóstico médico se corrige con tratamiento, mientras que una acusación pública es muy difícil de retirar. Por eso la auditoría exige más prudencia que la clínica a la hora de nombrar.

El error típico es saltar del hecho a la conclusión. Entre ambos hay siempre un tramo de trabajo: formular alternativas, buscar datos que las distingan y registrar qué se descartó. Cuando un informe omite ese tramo, lo que parece una conclusión es en realidad una sospecha con buena presentación.

### Integridad frente a exactitud

La exactitud pregunta si un dato coincide con la realidad. La integridad pregunta si un dato se mantiene tal como se registró, sin cambios no autorizados ni pérdidas. Son propiedades distintas, y ninguna implica la otra.

Un ejemplo: un cronometrador anota 72,4 segundos cuando el tiempo real fue 72,1. El dato es inexacto, pero puede ser íntegro, porque nadie lo tocó después. Al revés, un dato exacto puede perder integridad si alguien lo cambia a otro valor y luego, por casualidad, otro lo vuelve a cambiar sin registro. Hoy el valor coincide con la realidad, pero ya no hay manera de confiar en él.

Por eso la auditoría revisa dos cosas. Contrasta contra fuentes independientes para medir la exactitud y revisa la historia del dato para medir la integridad. Una sola de las dos revisiones deja puntos ciegos. Un sistema perfectamente trazable puede estar lleno de errores de origen, y un conjunto de datos muy exacto pero sin historia no permite saber si sigue siéndolo.

### Trazabilidad y resúmenes criptográficos

Un resumen criptográfico, también llamado huella o hash, es un número largo que se calcula a partir de unos datos. Si los datos cambian aunque sea un carácter, la huella cambia por completo. Y de la huella no se puede recuperar el dato original. Eso la hace útil para detectar alteraciones sin necesidad de guardar una segunda copia visible.

Imagina un precinto en un sobre. No dice lo que hay dentro, pero si se rompe, sabes que alguien lo abrió. La huella funciona como ese precinto. Una cadena de huellas lleva la idea un paso más allá: cada registro incluye la huella del anterior. Alterar un registro antiguo rompe la huella de todos los siguientes, y la manipulación salta a la vista. En los ejemplos guiados lo verás con tres registros.

Ahora el límite de la analogía. Un precinto roto dice que hubo una apertura, pero no dice quién ni por qué. La huella detecta un cambio, no lo explica. Para atribuirlo hacen falta registros de acceso, y aun así, atribuir una acción a una cuenta no es lo mismo que atribuirla a una persona. Además, la huella solo protege lo que se resume: si el dato nació mal, la huella certifica fielmente un dato malo.

### Anomalía no es culpa

Una anomalía es un valor que se aparta de lo esperado. Para medir cuánto se aparta, una herramienta habitual es la puntuación z. Se calcula restando la media del grupo al valor y dividiendo entre la desviación típica. En símbolos, z = (x − m) / s, donde x es el valor observado, m es la media del grupo y s es la desviación típica, que mide cuánto se dispersan los datos alrededor de la media. Una z de 3 significa que el valor está a tres desviaciones típicas de la media.

Hay un problema práctico. Un valor muy extremo infla la media y la desviación típica del grupo en el que está, y así se disfraza a sí mismo. La alternativa robusta usa la mediana y la desviación absoluta mediana, que se llama MAD por sus siglas en inglés. La mediana es el valor central de los datos ordenados, y la MAD es la mediana de las distancias de cada dato a la mediana. Como ambas ignoran los extremos, no se dejan arrastrar por ellos.

Aun con la mejor medida, una anomalía solo dice que algo es raro. Las causas inocentes son numerosas: un cambio en el terreno, un error de transcripción, un caballo que mejoró de verdad, un reloj descalibrado, un tramo medido con otro criterio. La anomalía abre una pregunta. Quien la cierra con una acusación se salta el trabajo que más importa.

### Falsos positivos y tasa base

Un detector se describe con dos cifras. La sensibilidad es la proporción de casos reales que detecta. La tasa de falsos positivos es la proporción de casos normales que marca por error. Un detector con sensibilidad de 90 % y tasa de falsos positivos de 5 % parece muy bueno.

El problema es que esas dos cifras no bastan para saber cuánto confiar en una alerta concreta. Falta una tercera, la tasa base, que es la frecuencia real de lo que se busca. Si lo buscado es muy raro, los casos normales son tantos que, aun con una tasa baja de error, producen muchas más falsas alarmas que los casos reales producen aciertos.

Una forma fácil de verlo es pensar en frecuencias absolutas en lugar de en porcentajes. Imagina mil carreras. Si solo dos son irregulares, el detector acierta en 1,8 de ellas. Pero entre las 998 normales marca por error el 5 %, que son casi 50. En total salen unas 52 alertas y menos de dos son reales. El cálculo exacto se hace en el ejemplo 3, y la segunda figura del bloque lo dibuja.

La consecuencia práctica es doble. Primero, una alerta no es una prueba: hace falta revisión. Segundo, la forma de reducir el daño no es afinar el detector hasta que «no falle», sino diseñar el proceso para que una alerta no tenga consecuencias hasta que haya sido contrastada.

### Revisión humana con método

Poner a una persona en el circuito no basta. Si la persona se limita a confirmar lo que propone el sistema, el sistema decide de hecho. Esto se llama sesgo de automatización: tendemos a dar por buena una respuesta que viene de una máquina, sobre todo cuando estamos cansados o con prisa.

Una revisión con método sigue pasos concretos. Se lee la alerta y su explicación. Se escriben al menos dos hipótesis inocentes. Se piden o se buscan los datos que distinguirían unas de otras. Se anota qué se encontró, también cuando no confirma la alerta. Y se decide si el caso se cierra, se amplía la revisión o se remite al organismo competente.

Conviene además que la revisión se haga sin conocer más de lo necesario. Si quien revisa sabe de antemano quién es la persona involucrada, su juicio se contamina. Ocultar identidades en la primera revisión, cuando es posible, protege tanto a los inocentes como a la propia investigación.

### Informe reproducible y lenguaje cuidadoso

Un informe es reproducible cuando otra persona, con los mismos datos y los mismos pasos, llega a la misma cifra. Para lograrlo se fija la entrada con una huella, se anotan las versiones del programa y se guardan las semillas de cualquier proceso aleatorio. Una semilla es el número inicial que determina una secuencia pseudoaleatoria, y guardarla permite repetirla.

Pero la reproducibilidad técnica no basta. También hay un asunto de lenguaje. «El resultado fue manipulado» atribuye una acción y una intención. «El registro presenta una diferencia de tres puestos con la fotografía de llegada» describe una discrepancia. La segunda frase es menos vistosa y mucho más defendible. Un buen informe usa verbos de observación: se registra, se observa, no se pudo verificar, no se encontró.

Por último, un informe honesto dice lo que no sabe. Una sección de límites indica qué datos faltaron, qué pruebas no se hicieron y qué conclusiones quedan abiertas. Eso no debilita el informe; lo hace creíble, porque enseña dónde termina la evidencia.

### Gobernanza, competencia y conflicto de intereses

Auditar es solo la mitad del trabajo. La otra mitad es que alguien con autoridad reciba el hallazgo y decida. Ese alguien es el organismo competente, y no siempre es obvio cuál es. Depende de la jurisdicción, del tipo de irregularidad y de la fecha. Por eso la clase de gobernanza enseña a preguntar: ¿quién tiene la competencia?, ¿qué norma la establece?, ¿está vigente?

Un conflicto de intereses aparece cuando quien debe juzgar tiene algo que ganar o perder con el resultado. No implica mala fe, pero compromete la apariencia y la realidad de la imparcialidad. Los sistemas bien diseñados lo evitan por estructura: separan funciones, rotan revisores y exigen declarar vínculos. Esta lógica sirve tanto para un hipódromo como para una empresa de datos.

### Bienestar animal como parte de la integridad

La integridad no es solo estadística. En las carreras hay animales cuya salud y cuyo trato dejan documentos: identificación, controles, tratamientos, descansos. Un documento ausente, duplicado o contradictorio también es una anomalía, aunque no sea numérica. La auditoría la trata con el mismo método: dato, indicio, hipótesis alternativa, revisión por quien tiene competencia.

Hay un límite importante. Este bloque no enseña a valorar clínicamente a un animal ni sustituye el criterio de veterinarios. Enseña a auditar los registros, es decir, a comprobar que la documentación existe, es coherente y se conserva. Las decisiones sobre el cuidado de un animal pertenecen a quienes tienen la formación y la competencia para tomarlas.

## Ejemplos guiados

Los números de los ejemplos 1 a 4 se comprobaron con código. Todos los datos son ficticios: no corresponden a ninguna carrera, persona ni animal reales. Sigue cada paso con lápiz y compara al final.

### Ejemplo 1: una cadena de huellas que delata un cambio

Tenemos tres registros ficticios, uno por línea: «R1|2031-05-01|Caballo A|llegada 1», «R2|2031-05-01|Caballo B|llegada 2» y «R3|2031-05-01|Caballo C|llegada 3». La huella de cada uno se calcula sobre la huella del anterior seguida del texto del registro. Para el primero, el «anterior» es una cadena de 64 ceros.

Con el algoritmo SHA-256, los primeros doce caracteres de las tres huellas resultan b47531c3865d, e632243fca02 y dcdc0723975d. Ahora alguien cambia el segundo registro a «llegada 3». La primera huella no cambia, porque el primer registro no se tocó, y sigue siendo b47531c3865d. Pero la segunda pasa a 3a9cf79c3e58 y la tercera a 3ebdccc1d325.

Lección: no hace falta comparar el contenido para saber que algo cambió. Basta comparar las huellas guardadas con las recalculadas, y la primera que no coincide señala dónde empezó la alteración. Lo que la huella no dice es quién cambió el registro ni por qué. Eso se averigua con el registro de accesos.

```python
import hashlib
regs = ["R1|2031-05-01|Caballo A|llegada 1",
        "R2|2031-05-01|Caballo B|llegada 2",
        "R3|2031-05-01|Caballo C|llegada 3"]
prev = "0" * 64
for r in regs:
    prev = hashlib.sha256((prev + r).encode()).hexdigest()
    print(prev[:12])
```

### Ejemplo 2: un tiempo extraño, medido de dos maneras

Diez tiempos ficticios de una prueba, en segundos, son 71,8; 72,1; 71,5; 72,4; 71,9; 72,0; 71,7; 72,3; 71,6 y 72,2. Un undécimo registro dice 65,0. Con los once datos, la media es 71,318 y la desviación típica es 2,115. La puntuación z del valor 65,0 es (65,0 − 71,318) / 2,115, que da unas −2,99. Casi tres desviaciones por debajo de la media.

Ahora la versión robusta. La mediana de los once datos es 71,9 y la MAD es 0,3. Con la fórmula robusta habitual, que multiplica por 0,6745 la distancia a la mediana antes de dividir por la MAD, el valor 65,0 da −15,51. Mientras tanto, el valor más alto del grupo normal, 72,4, da solo 1,12. La medida robusta separa mucho mejor al intruso, porque el propio dato extremo no la contamina.

Si se calcula la z del 65,0 frente a los diez datos restantes, la media pasa a 71,95 y la desviación a 0,303, y el valor sale a unas −22,96 desviaciones. Esta diferencia entre −2,99 y −22,96 es el efecto de disfraz que se describió antes: el dato extremo arrastra su propia referencia.

¿Qué se concluye? Que 65,0 merece revisión. No que sea falso. Las hipótesis inocentes son varias: reloj que arrancó tarde, distancia distinta a la declarada, error de transcripción de 72,0 como 65,0, tiempo de otra prueba mal asignado. Cada una se comprueba con un dato concreto, y hasta entonces no se escribe nada más que «registro anómalo pendiente de verificación».

```python
import statistics as st
t = [71.8,72.1,71.5,72.4,71.9,72.0,71.7,72.3,71.6,72.2,65.0]
m, s = st.mean(t), st.stdev(t)
med = st.median(t); mad = st.median([abs(x-med) for x in t])
print(round((65.0-m)/s, 2), round(0.6745*(65.0-med)/mad, 2))
```

### Ejemplo 3: el embudo de alertas

Un detector ficticio tiene sensibilidad del 90 % y una tasa de falsos positivos del 5 %. Se aplica a 1.000 carreras, de las cuales 2 son realmente irregulares, es decir, una tasa base de 0,002.

Aciertos esperados: 1.000 × 0,002 × 0,9 = 1,8. Falsas alarmas esperadas: 1.000 × 0,998 × 0,05 = 49,9. Alertas totales: 51,7. La probabilidad de que una alerta sea real es 1,8 dividido entre 51,7, que da 0,0348, es decir, cerca del 3,5 %.

Dicho de otro modo, de cada cien alertas, unas tres son reales y noventa y siete no lo son. El detector no es malo; el problema es la rareza de lo buscado. Para mejorar la situación podemos hacer una de dos cosas: combinar varias señales independientes antes de alertar, o diseñar el proceso de modo que la primera consecuencia de una alerta sea siempre una revisión y nunca una sanción. La segunda figura del bloque dibuja exactamente estas cantidades.

Un matiz: estos números son una ilustración. En la vida real ni se conoce la tasa base con precisión ni son constantes la sensibilidad y la tasa de falsos positivos. Por eso, en un informe, cualquier cifra de este tipo debe presentarse con su origen y con un rango, no como un valor exacto.

```python
prev, sens, fpr = 0.002, 0.9, 0.05
tp = 1000*prev*sens; fp = 1000*(1-prev)*fpr
print(round(tp,1), round(fp,1), round(tp/(tp+fp),4))
```

### Ejemplo 4: muchas comparaciones, muchas alertas por azar

Un auditor revisa 2.000 comparaciones independientes con un umbral que, en datos normales, se supera una de cada cien veces, es decir, el 1 %. Aunque todo esté en orden, esperaría 2.000 × 0,01 = 20 alertas por puro azar. Si la herramienta le muestra 23, la diferencia respecto a lo esperado es pequeña y no sugiere por sí sola un problema generalizado.

Esta cuenta enseña dos cosas. La primera es que mirar muchísimas cosas garantiza encontrar «rarezas», porque entre muchas pruebas alguna sale rara. Esto se llama problema de las comparaciones múltiples. La segunda es que una alerta debe valorarse contra lo que el azar ya predice. Lo que merece atención es la desviación respecto a esa expectativa, o un patrón repetido en un mismo punto, no la mera existencia de alertas.

### Ejemplo 5: sesgo por disponibilidad de datos, con aritmética simple

En una temporada ficticia hay 500 carreras. De ellas, 300 tienen cronometraje electrónico completo y 200 no lo tienen. El análisis solo puede aplicarse a las 300, y en ellas marca 9 con tiempos anómalos, o sea, 9 / 300 = 3 %.

Una lectura apresurada diría: «hay 9 anomalías en 500 carreras», es decir, 9 / 500 = 1,8 %. Esa cifra mezcla dos poblaciones. En las 200 carreras sin cronometraje no se pudo evaluar nada, de modo que sus cero alertas no significan que estén limpias. La cifra honesta es: «3 % de las carreras evaluables presentó tiempos anómalos; 40 % de las carreras no pudo evaluarse».

Observa qué afirma y qué no. Tampoco permite decir que en las 200 restantes habría otro 3 %: eso sería extrapolar sin base. Lo que sí hace el informe es señalar el hueco y proponer cerrarlo, por ejemplo exigiendo ese cronometraje o buscando una fuente alternativa. Los porcentajes de este ejemplo (60 % de cobertura y 3 %) se obtienen con divisiones simples y no dependen de ninguna tasa real.

### Ejemplo 6: del hecho a la frase de informe

Un caso de análisis, sin cálculos. En un registro ficticio, el caballo B figura segundo en la hoja de resultados y tercero en el registro de la fotografía de llegada. Se pide escribir tres frases: una de hecho, una de hipótesis y una de conclusión.

Hecho: «La hoja de resultados sitúa al caballo B en segundo lugar y el registro de la fotografía lo sitúa en tercero». Es observable y comprobable. Hipótesis: «La diferencia puede deberse a un error de copia, a una corrección posterior no documentada o a que una de las dos fuentes corresponde a otra versión». Es una lista de alternativas, y cada una puede contrastarse con un dato.

Conclusión: todavía ninguna, porque no se ha comprobado qué fuente es la original ni si hay un cambio registrado. Lo correcto es escribir «discrepancia pendiente de verificación» y pedir la historia de versiones de ambos registros. La tentación sería escribir «el resultado fue alterado», y esa frase se salta tres pasos de trabajo. Resolver este caso es, en pequeño, lo que hace la clase de informe sin atribuciones infundadas.

## Errores frecuentes y malentendidos

El primero es creer que una anomalía es una prueba. Una anomalía es una pregunta. Quien la presenta como prueba confunde el comienzo de la investigación con su final, y puede dañar a alguien sin fundamento.

El segundo es olvidar la tasa base. Se ve un detector con buenas cifras y se supone que casi todas sus alertas son verdaderas. El ejemplo del embudo muestra que, con eventos raros, ocurre lo contrario. Siempre conviene preguntar cuántos casos reales se esperan antes de interpretar una alerta.

El tercero es borrar el dato incómodo. Eliminar el valor extremo para que los números «salgan bien» destruye la evidencia y, además, impide saber si era un error o una señal. Lo correcto es conservarlo, marcarlo y documentar cómo se trató.

El cuarto es confundir integridad con exactitud. Un registro sin cambios sospechosos puede estar mal desde el principio, y un registro exacto sin historia no permite confiar en que siga igual. Se necesitan las dos comprobaciones.

El quinto es creer que la huella criptográfica atribuye responsabilidades. Detecta cambios, nada más. Quién cambió el dato lo dicen los registros de acceso, y aun eso solo identifica una cuenta.

El sexto es el sesgo de automatización. Dar por buena la respuesta del sistema porque viene del sistema. La cura es exigir que toda alerta pueda explicarse y que quien revisa escriba sus propias hipótesis antes de ver la conclusión del modelo.

El séptimo es auditar solo lo que se puede medir. Las carreras sin datos parecen limpias, pero solo están en silencio. Un informe honesto cuenta cuánto no pudo evaluarse.

El octavo es el lenguaje acusatorio. Escribir «manipuló», «robó» o «amañó» atribuye intención. Un informe debe decir qué se vio y qué se puede inferir con seguridad, y dejar la calificación a la autoridad competente.

El noveno es pensar que una norma vale en todas partes. Lo que se exige a un operador, a un denunciante o a un proveedor depende de la jurisdicción y de la fecha. Una regla leída en un sitio no se traslada a otro sin verificarlo.

El décimo es tratar la protección del denunciante como un trámite. Si el canal no es confiable, la información nunca llega. La confidencialidad no es un favor: es una condición para que el sistema funcione.

## Glosario bilingüe

- **Auditoría / audit**: revisión ordenada y documentada de registros y procesos para comprobar si son coherentes y fiables.
- **Integridad / integrity**: propiedad de un dato que se mantiene tal como se registró, sin cambios no autorizados.
- **Exactitud / accuracy**: grado en que un dato coincide con la realidad que describe.
- **Trazabilidad / traceability**: capacidad de seguir un dato desde su origen hasta su uso, con su historia de cambios.
- **Resumen criptográfico (hash) / hash**: huella numérica de unos datos; cambia por completo si los datos cambian.
- **Anomalía / anomaly**: valor que se aparta de lo que el resto de los datos hace esperar.
- **Valor atípico / outlier**: dato muy alejado del grupo; puede ser error, rareza legítima o señal.
- **Puntuación z / z-score**: número de desviaciones típicas que separan un valor de la media.
- **Mediana y MAD / median and MAD**: valor central y mediana de las distancias a ese valor; medidas robustas frente a extremos.
- **Falso positivo / false positive**: alerta sin irregularidad real.
- **Falso negativo / false negative**: irregularidad real que no genera alerta.
- **Sensibilidad / sensitivity**: proporción de casos reales que el detector detecta.
- **Tasa base / base rate**: frecuencia real, en la población, de lo que se busca.
- **Comparaciones múltiples / multiple comparisons**: efecto de que, al hacer muchas pruebas, algunas salgan raras por azar.
- **Explicabilidad / explainability**: capacidad de decir en lenguaje humano por qué se generó una alerta.
- **Sesgo de automatización / automation bias**: tendencia a aceptar lo que dice un sistema sin contrastarlo.
- **Control de cambios / change control**: procedimiento que registra autor, fecha, motivo y valor anterior de cada modificación.
- **Privilegio mínimo / least privilege**: principio de dar a cada persona solo el acceso que necesita.
- **Separación de funciones / segregation of duties**: reparto de tareas para que nadie controle un proceso de principio a fin.
- **Conflicto de intereses / conflict of interest**: situación en que quien juzga puede ganar o perder con el resultado.
- **Organismo competente / competent authority**: institución con autoridad para investigar y decidir en un caso.
- **Denunciante / whistleblower**: persona que alerta de una posible irregularidad.
- **Informe reproducible / reproducible report**: informe que otra persona puede repetir con los mismos datos y pasos.
- **Semilla / seed**: número inicial que fija una secuencia pseudoaleatoria para poder repetirla.
- **Presunción de inocencia / presumption of innocence**: principio de que nadie es culpable mientras no se demuestre.

## Al terminar podrás

Al cerrar el bloque deberías poder hacer las siguientes cosas, y comprobar cada una con un ejercicio propio.

- Separar, en un texto cualquiera, los hechos observados, los indicios, las hipótesis y las conclusiones, y reescribir las frases que los mezclan.
- Explicar con tus palabras la diferencia entre integridad y exactitud y dar un ejemplo en que una se cumple y la otra no.
- Calcular la huella de unos registros encadenados y explicar qué detecta y qué no detecta.
- Medir cuánto se aparta un dato del grupo con la puntuación z y con la medida robusta, y decir cuándo prefieres cada una.
- Calcular, con frecuencias absolutas, cuántas alertas de un detector serán reales cuando lo buscado es raro.
- Escribir al menos dos explicaciones inocentes para una anomalía y decir qué dato las distinguiría.
- Describir los controles básicos de un operador: separación de funciones, accesos mínimos, control de cambios y revisión periódica.
- Reconocer el sesgo por disponibilidad de datos y redactar una cifra que cuente también lo que no pudo evaluarse.
- Redactar un informe breve con lenguaje de observación, límites y datos reproducibles, sin atribuir intenciones.
- Explicar quién decide y quién describe en una investigación, y por qué la competencia debe verificarse en la fuente vigente.

## El hilo entre las clases

Las veintidós clases forman una sola historia. Empieza con un documento o un resultado, que son afirmaciones sobre el mundo. Fraude documental e Integridad de resultados enseñan a preguntar si esas afirmaciones se sostienen. Trazabilidad responde cómo se sabe que no cambiaron, y Control de cambios en datos cómo se corrigen sin perder la historia.

Cuando los datos están en orden, entra la estadística. Datos anómalos y Anomalías de cronometraje enseñan a localizar lo raro. Falsos positivos y Sesgo por disponibilidad de datos enseñan a no fiarse demasiado de lo que se localiza ni de lo que se deja de ver. Explicabilidad y Revisión humana añaden la parte de las personas: una alerta debe poder entenderse y debe pasar por una mente que duda.

Después aparece el sistema que rodea a los datos. Controles de operador, Controles de acceso a sistemas y Auditoría de proveedores recorren quién tiene poder sobre los registros. Gobernanza y Organismos competentes dicen a quién se informa. Registro de incidentes ofrece la forma de dejar constancia de lo que ocurre mientras ocurre.

Por último, aparecen las personas y los valores. Ética aporta la proporcionalidad y la presunción de inocencia. Protección de denunciantes cuida a quien alerta. Bienestar animal y documentación recuerda quién es el participante más vulnerable. Y la clase final, Informe de evidencia sin atribuciones infundadas, junta todo en un texto: hechos, límites y respeto.

Si lees el temario como un camino, la idea que se repite es sencilla: cada paso entre el dato y la decisión debe poder revisarse. Un dato revisable, una alerta explicable, una persona que duda con método, un organismo que decide y un informe que otro puede repetir. Cuando falta cualquiera de esos eslabones, la cadena entera pierde fuerza.

## Debates abiertos y límites

El primer debate es cuánto automatizar. Los detectores permiten revisar miles de carreras que ninguna persona podría mirar. Pero amplían el riesgo de falsos positivos y de sesgo de automatización. No hay una respuesta única; depende del coste de equivocarse en cada sentido y de lo que el sistema haga con una alerta.

El segundo es la transparencia frente a la reserva. Explicar con detalle cómo funciona un detector ayuda a que sea auditable, pero también puede ayudar a quien quiera burlarlo. Muchas organizaciones buscan un punto medio, con auditorías independientes que revisan el método sin publicarlo entero. Es un equilibrio razonable, no una solución definitiva.

El tercero es la privacidad. Para auditar se recogen datos de personas y animales, y cuanto más se recoge, más se expone. El principio de minimización pide recoger lo necesario y conservarlo el tiempo justo, pero decidir qué es «lo necesario» siempre admite discusión.

El cuarto es el equilibrio entre proteger al denunciante y respetar a la persona mencionada. Un canal demasiado opaco puede servir para difamar, y uno demasiado abierto deja sin protección a quien alerta. Cada sistema lo resuelve de manera distinta y conviene leer la norma vigente de cada lugar.

Y están los límites propios del bloque. No predice resultados, ni orienta apuestas, ni enseña a esquivar controles. No sustituye a profesionales jurídicos, veterinarios ni a las autoridades competentes. Los ejemplos son ficticios y los porcentajes ilustran un método, no describen la realidad de ninguna competición. Cualquier dato sobre reglas, cifras o instituciones debe contrastarse con la fuente primaria y su vigencia.

Un límite más conviene decirlo con claridad: la inteligencia artificial y la estadística no leen intenciones. Pueden señalar patrones, nunca motivos. La atribución de responsabilidad es un acto humano, institucional y sujeto a garantías.

## Cómo estudiar el bloque

Sigue el orden de la secuencia: primero las diez clases del núcleo conceptual y después las doce de profundización. No saltes la clase de Ética pensando que es «blanda». Es la que da sentido a las demás.

Para cada clase, usa este ritmo. Lee la ficha de esta guía y escribe en dos líneas qué pregunta responde. Luego haz el ejercicio mínimo: inventa un dato, aplica la idea y escribe la conclusión en lenguaje de observación. Por último, intenta explicarla en voz alta a alguien que no sepa del tema. Si te atascas, esa es la parte que debes repasar.

Practica con los ejemplos de esta guía cambiando los números. En el ejemplo 2 añade otro tiempo extraño y mira cómo se mueven la z y la medida robusta. En el ejemplo 3 prueba otra tasa base y observa cómo cae o sube el porcentaje de alertas reales. En el ejemplo 1 cambia un solo carácter y mira cuánto cambian las huellas. Este tipo de juego fija la intuición mejor que releer.

Haz un cuaderno de frases. Cada vez que leas una noticia o un texto sobre un fraude o una irregularidad, copia una frase y clasifícala como hecho, indicio, hipótesis o conclusión. Reescribe las que atribuyan intención sin pruebas. En pocas semanas notarás que lees de otra manera.

Usa la autoevaluación del bloque al terminar, sin mirar las respuestas. Corrige con ellas, y si fallas una pregunta, vuelve a la sección de conceptos correspondiente. Si estudias en grupo, reparte papeles: uno defiende la alerta, otro propone explicaciones alternativas y un tercero redacta el informe. Cambiar de papel enseña más que cualquier teoría.

Cuida el ritmo. Son temas que obligan a pensar con prudencia y cansan. Es preferible una hora atenta al día que una sesión larga en la que se acaba aceptando cualquier respuesta.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas estas condiciones. Resuelves, sin ayuda, la autoevaluación con al menos ocho de diez respuestas correctas y explicas las dos que falles. Reproduces los cálculos de los ejemplos 1 a 4 con tus propios números. Y escribes un informe de una página sobre un caso ficticio que incluya hechos, hipótesis alternativas, límites y lenguaje de observación.

Un chequeo final es leer tu informe como si fuera la persona aludida. ¿Hay alguna frase que le atribuya algo que no se probó? Si la hay, reescríbela. Si no la hay, vas bien.

Mientras las clases sigan en estado de temario revisado, este cierre es un criterio de estudio personal, no una certificación. El programa no declara completa ninguna clase sin revisión humana independiente, y este documento tampoco lo hace.

## Referencias

- Kahneman, D., *Pensar rápido, pensar despacio* (en inglés, *Thinking, Fast and Slow*): panorama de los sesgos de juicio, útil para entender el sesgo de automatización y la tentación de concluir pronto. Consulta en línea no verificada de la edición concreta.
- Gigerenzer, G., *Calculated Risks* (publicado también como *Reckoning with Risk*): defiende pensar con frecuencias absolutas para evitar errores con probabilidades condicionales y tasas base. Consulta en línea no verificada de la edición.
- Leys, C. y otros, «Detecting outliers: Do not use standard deviation around the mean, use absolute deviation around the median», artículo sobre la medida robusta basada en mediana y MAD. Consulta en línea no verificada de los datos de publicación.
- NIST, norma FIPS 180-4, *Secure Hash Standard*: define la familia de algoritmos SHA, entre ellos SHA-256. Consulta en línea no verificada de la versión vigente.
- Documentación oficial de Python sobre los módulos `hashlib` y `statistics`: consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B54 Mercados hípicos](../B54/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B56 Deportes: datos →](../B56/README.md)**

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
