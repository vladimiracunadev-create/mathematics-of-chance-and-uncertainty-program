<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 63 — Gestión de riesgo institucional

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

**[← B62 Economía de plataformas](../B62/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B64 Teoría de juegos →](../B64/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 63 — Gestión de riesgo institucional](../../assets/diagramas/bloques/B63.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta muy concreta: ¿cómo mira el riesgo una organización entera, y no una sola persona con su dinero? Un banco, una aseguradora, un fondo de pensiones o una empresa grande no pueden decidir cada riesgo «a ojo». Necesitan números que se puedan comparar, reglas que se puedan auditar y personas que respondan por ellas. Aquí aprendes cómo se construye ese sistema y, sobre todo, dónde se rompe.

El bloque combina dos mundos. El primero es el de las medidas: el valor en riesgo, que se conoce por sus siglas inglesas VaR, y la pérdida esperada de cola, que se conoce como Expected Shortfall o ES. Ambas resumen en una cifra «cuánto podríamos perder en un mal día». El segundo mundo es el de las personas y los procesos: quién fija cuánto riesgo se tolera, quién vigila, quién avisa, quién decide y quién comprueba que todo eso se hizo bien.

Verás que las medidas matemáticas son solo una parte del trabajo. Un modelo perfecto, usado por una organización sin controles, produce falsas seguridades. Y un excelente sistema de controles, apoyado en números malos, produce disciplina inútil. Por eso el bloque recorre ambos lados: el cálculo y el gobierno.

Hay también una tercera idea que atraviesa todo el bloque: los números de riesgo son modelos, y los modelos pueden fallar. Una cifra de VaR es una opinión matemática sobre el futuro, escrita con datos del pasado y con supuestos que alguien eligió. Aprender a leerla con respeto y con desconfianza a la vez es la habilidad central.

El bloque parte de tus conocimientos sobre riesgos extremos, sobre utilidad y decisión, y sobre la matemática de los operadores. Con ellos recorre veintisiete temas. Los hay técnicos, como el VaR histórico y paramétrico, la coherencia de una medida o las correlaciones bajo estrés. Los hay de naturaleza más organizativa, como la taxonomía de riesgos, el apetito y la tolerancia, el escalamiento de alertas o la gobernanza de cambios. Y los hay que mezclan ambas cosas, como las pruebas de estrés, el estrés inverso o la validación independiente de modelos.

Conviene decir desde ahora lo que este bloque no es. No es una guía para ganar dinero ni para apostar mejor. No da asesoría financiera, jurídica ni tributaria. Tampoco te enseña a esquivar un control: explica por qué existen y cómo se evalúa si funcionan. Todos los casos que verás son ficticios y los datos son sintéticos. Cuando hablemos de normas o marcos de supervisión, explicaremos cómo se lee una norma y qué preguntas hacerle, sin afirmar cifras ni artículos concretos, porque eso cambia con la jurisdicción y con la fecha.

Una advertencia honesta sobre el estado del trabajo. El temario de las veintisiete clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Ninguna de las de este bloque lo está. Esta guía describe lo que se estudiará en ellas, y no sustituye a una clase terminada ni a una revisión humana independiente.

## Por qué está en ese lugar de la ruta

El bloque tiene tres prerrequisitos, y cada uno aporta una pieza distinta.

El primero es [B30](../B30/README.md), «Riesgos extremos». Allí se estudia por qué las colas de una distribución importan más de lo que parece y por qué un suceso raro puede dominar la historia de una cartera. Sin esa base, el VaR parece una cifra amable. Con ella, se entiende que el VaR describe hasta dónde llega la zona razonable y calla sobre lo que pasa después.

El segundo es [B34](../B34/README.md), «Decisiones y utilidad». La gestión institucional es, en el fondo, un problema de decisión: cuánto riesgo aceptar a cambio de qué. La noción de utilidad enseña que dos pérdidas del mismo tamaño no duelen igual a todos, y que una institución puede tener aversión al riesgo distinta de la de sus dueños. De ahí nace el concepto de apetito de riesgo.

El tercero es [B61](../B61/README.md), «Matemática de operadores». Aporta el lenguaje con el que se tratan transformaciones y agregaciones: cómo se combinan efectos de varias fuentes, cómo se propagan y cómo se acumulan. Esa forma de pensar sirve para entender cómo se suman riesgos que no son independientes.

Piensa en un cuerpo de bomberos. Antes de organizar un parque de bomberos hay que saber qué es un incendio grande (riesgos extremos), cuánto se está dispuesto a invertir en prevención frente a respuesta (decisiones y utilidad) y cómo se combinan los recursos (operadores). Solo entonces tiene sentido hablar de protocolos, simulacros, inspecciones y turnos. Este bloque es esa organización.

Hay otra razón para colocarlo tarde en la ruta. La gestión de riesgo institucional obliga a mezclar disciplinas: estadística, derecho, tecnología, comportamiento humano y gobierno. Quien llega aquí sin un buen manejo de la cola de una distribución tiende a convertir el tema en burocracia. Quien llega sin sensibilidad por las organizaciones tiende a convertirlo en una ecuación sin dueño. La ruta intenta que llegues con las dos mitades.

## Antes de empezar

Necesitas tres cosas. La primera es soltura con porcentajes, cuantiles y desviación típica. Un cuantil es el valor que deja una fracción dada de los datos por debajo: el cuantil del 99 % es el valor que supera al 99 % de las observaciones. La desviación típica mide cuánto se dispersan los datos alrededor de su promedio.

La segunda es una idea intuitiva de correlación. Dos variables están correlacionadas cuando tienden a moverse juntas. El coeficiente de correlación va de menos uno a uno: con uno, se mueven al unísono; con cero, no hay relación lineal; con menos uno, se mueven en sentidos opuestos. Lo repasaremos aquí, pero ayuda llegar con la idea.

La tercera es la disposición a leer con cuidado. Muchos conceptos de este bloque tienen definiciones cortas y consecuencias largas. Una frase como «el VaR al 99 % a un día es de 274 mil» parece clara, pero esconde al menos cuatro decisiones: qué datos, qué método, qué horizonte y qué nivel de confianza. Aprenderás a preguntar por cada una.

Los ejemplos numéricos usan Python como cuaderno de comprobación. Los fragmentos son cortos y se pueden leer sin saber programar. Todas las cifras de las secciones de ejemplos se calcularon antes de escribirse. Los datos son sintéticos: no corresponden a ninguna institución real. Las cantidades se expresan en miles o millones de una moneda ficticia, y no se refieren a ningún mercado concreto.

Una nota de notación. En el texto, la coma separa los decimales, como se hace en español. En el código se usa el punto. Cuando aparezca un símbolo, lo explicaremos en el momento. Y cuando aparezca una sigla, la desarrollaremos la primera vez y la incluiremos en el glosario bilingüe del final.

## Mapa del bloque

Las veintisiete clases se reparten en dos fases. La primera, «núcleo conceptual», tiene diez clases y construye el vocabulario: VaR, Expected Shortfall, correlaciones, concentración, riesgo operacional, riesgo de modelo, riesgo legal, pruebas de estrés, controles y reportes. La segunda, «profundización y transferencia», tiene diecisiete clases que afinan lo anterior, lo aplican a casos específicos y lo conectan con la organización: taxonomía, apetito, variantes del VaR, coherencia, liquidez, contraparte, fraude, tecnología, validación, escenarios, capital, indicadores, cambios, backtesting y auditoría.

El diagrama siguiente muestra cómo se apoyan los temas. Las flechas significan «ayuda a entender a». Las medidas alimentan las pruebas de estrés y el capital; los controles y los reportes cierran el círculo hacia la gobernanza.

```mermaid
flowchart TD
  T[Taxonomía de riesgo] --> A[Apetito y tolerancia]
  A --> L[Límites e indicadores]
  T --> VaR[VaR]
  VaR --> ES[Expected Shortfall]
  VaR --> BT[Backtesting]
  ES --> COH[Coherencia]
  C[Correlaciones] --> VaR
  C --> CE[Correlaciones bajo estrés]
  CON[Concentración] --> L
  VaR --> ST[Stress testing]
  ST --> SC[Escenarios severos]
  ST --> RS[Estrés inverso]
  SC --> CAP[Capital y reservas]
  RS --> CAP
  OP[Riesgo operacional] --> CTL[Controles]
  MOD[Riesgo de modelo] --> VAL[Validación independiente]
  LEG[Riesgo legal] --> CTL
  CTL --> REP[Reportes]
  L --> REP
  VAL --> AUD[Auditoría y límites de métricas]
  REP --> ESC[Escalamiento]
  ESC --> GOB[Gobernanza de cambios]
```

La primera ilustración del bloque resume la idea más importante de la parte matemática: la cola de las pérdidas. Obsérvala con calma antes de seguir.

![Curva de pérdidas con una cola larga a la derecha; una línea marca el VaR y otra más lejana el Expected Shortfall](../../assets/diagrams/B63/01-var-y-es-en-la-cola.svg)

La curva muestra con qué frecuencia ocurre cada tamaño de pérdida. A la izquierda están los días normales, que son la mayoría. A la derecha hay una cola larga, con días malos que ocurren rara vez. La línea roja discontinua es el VaR: el umbral que deja a la derecha una fracción pequeña de los casos, aquí el uno por ciento. La línea morada es el Expected Shortfall: el promedio de lo que cuesta cada caso dentro de la zona sombreada. Siempre queda más a la derecha que el VaR, porque promedia solo los casos peores que el umbral. Esa diferencia, aparentemente pequeña en el dibujo, es la razón por la que existen ambas medidas.

La segunda ilustración muestra la parte organizativa.

![Ciclo de cinco pasos, de apetito a escalamiento, y tres bandas que representan las tres líneas de defensa](../../assets/diagrams/B63/02-ciclo-de-riesgo-y-tres-lineas.svg)

Arriba hay un ciclo: se define cuánto riesgo se acepta (apetito), se traduce en topes concretos (límites), se mide si se respetan (medición), se informa (reporte) y, si algo se desborda, se sube la alerta a quien puede decidir (escalamiento). Lo aprendido vuelve a influir en el apetito, por eso la flecha punteada cierra el ciclo. Abajo se ven las tres líneas: quienes asumen el riesgo, quienes lo vigilan con independencia y quienes auditan a ambos. Es un esquema didáctico: cada institución lo organiza a su manera y según lo que su regulación le exija.

Para recorrer el bloque con orden, la tabla de la sección siguiente se genera automáticamente con el estado real de cada clase.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B63-C01 — VaR](B63-C01.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C02 — Expected shortfall](B63-C02.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C03 — Correlaciones](B63-C03.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C04 — Concentración](B63-C04.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C05 — Riesgo operacional](B63-C05.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C06 — Riesgo de modelo](B63-C06.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C07 — Riesgo legal](B63-C07.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C08 — Stress testing](B63-C08.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C09 — Controles](B63-C09.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C10 — Reportes](B63-C10.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C11 — Taxonomía de riesgo](B63-C11.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C12 — Apetito y tolerancia de riesgo](B63-C12.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C13 — VaR histórico y paramétrico](B63-C13.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C14 — Expected shortfall y coherencia](B63-C14.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C15 — Correlaciones bajo estrés](B63-C15.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C16 — Riesgo de liquidez](B63-C16.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C17 — Riesgo de contraparte](B63-C17.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C18 — Riesgo de fraude interno](B63-C18.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C19 — Riesgo tecnológico y continuidad](B63-C19.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C20 — Riesgo de modelo y validación independiente](B63-C20.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C21 — Escenarios severos pero plausibles](B63-C21.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C22 — Estrés inverso](B63-C22.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C23 — Capital económico y reservas](B63-C23.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C24 — Indicadores de riesgo y escalamiento](B63-C24.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C25 — Gobernanza de cambios](B63-C25.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C26 — Pruebas de sensibilidad y backtesting](B63-C26.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
| [B63-C27 — Auditoría y límites de métricas](B63-C27.md) | 📝 ficha (por desarrollar) | B30, B34, B61 |
<!-- clases:fin -->

## Clase por clase

Las clases se describen en el orden de la secuencia propuesta, que es el que conviene seguir. Los identificadores no determinan el orden. Recuerda que son fichas por desarrollar: lo que sigue explica lo que se estudiará, no una clase ya escrita.

### B63-C01 — VaR

La pregunta es sencilla: ¿cuánto podría perder la institución en un horizonte corto, con una confianza dada? El VaR (valor en riesgo) responde con un umbral. Decir «VaR al 99 % a un día de 274 mil» significa que, según el modelo, solo en uno de cada cien días se esperaría perder más que eso. Es una frontera, no un promedio ni un máximo.

La idea central es leerlo bien. No dice cuánto se pierde cuando se cruza el umbral. Y depende de tres elecciones: el nivel de confianza, el horizonte y el método de cálculo. Un ejemplo breve: con 250 días de datos, el 99 % deja en la cola unos dos días y medio, así que el cuantil se apoya en muy pocas observaciones.

Cuesta aceptar que una cifra tan precisa en apariencia sea tan frágil. La clase conecta con B63-C02 (qué pasa dentro de la cola), con B63-C13 (los métodos) y con B63-C26 (cómo se comprueba que funciona).

### B63-C02 — Expected shortfall

Si el VaR dice dónde empieza lo malo, esta clase pregunta: cuando efectivamente ocurre lo malo, ¿cuánto cuesta en promedio? El Expected Shortfall, también llamado pérdida esperada de cola, es ese promedio de las pérdidas que superan el umbral del VaR.

La idea central es que el ES mira dentro de la cola y el VaR solo mira su borde. Un ejemplo corto: dos carteras pueden tener el mismo VaR y, sin embargo, una puede perder mucho más que la otra en los peores días. El VaR no lo distingue; el ES sí.

Lo que suele costar es estimarlo, porque se calcula con las pocas observaciones extremas que hay. También cuesta aceptar que mejor medida no significa medida exacta. Conecta con B63-C01, con la coherencia de B63-C14 y con las pruebas de estrés de B63-C08, que exploran colas que los datos no muestran.

### B63-C03 — Correlaciones

La pregunta es cómo se combinan los riesgos de varias posiciones. La respuesta depende de cuánto se mueven juntas. Si dos activos no se mueven al mismo tiempo, parte de sus pérdidas se compensa; a eso se llama diversificación. Si se mueven al unísono, no hay compensación.

La idea central es que el riesgo total no es la suma de los riesgos individuales, salvo que la correlación sea uno. Con dos posiciones cuyos riesgos diarios aislados son 72 mil y 80 mil, el riesgo conjunto con correlación 0,2 es unos 118 mil, bastante menor que 152 mil. Lo revisaremos en un ejemplo.

Cuesta recordar que la correlación se estima con datos pasados y puede cambiar. Conecta con B63-C15 (correlaciones bajo estrés), con B63-C04 (concentración) y con el VaR paramétrico de B63-C13.

### B63-C04 — Concentración

Esta clase pregunta si la institución depende demasiado de pocas cosas: un cliente, un sector, una región, un proveedor o un emisor. La concentración es la otra cara de la diversificación. Aunque cada posición parezca segura, tener muchos huevos en una cesta crea un punto único de falla.

La idea central es medir esa dependencia con números simples, como la participación de los mayores y un índice que suma los cuadrados de las participaciones, el índice de Herfindahl-Hirschman. Un ejemplo: cinco clientes con 40, 25, 15, 10 y 10 por ciento de la cartera dan un índice de 2.650, frente a 2.000 si todos pesaran igual.

Lo difícil es ver las concentraciones escondidas, como dos sectores que dependen del mismo factor. Conecta con B63-C03, con los límites de B63-C12 y con el capital de B63-C23.

### B63-C05 — Riesgo operacional

La pregunta es qué pierde una institución cuando fallan sus procesos, sus personas, sus sistemas o por hechos externos. No se trata de un movimiento del mercado, sino de una equivocación, un fraude, una caída informática o un desastre.

La idea central es que estas pérdidas tienen forma propia: muchos incidentes pequeños y frecuentes, y pocos grandes y raros. Un ejemplo: errores de digitación que cuestan poco cada vez, frente a una interrupción prolongada de un sistema crítico.

Cuesta porque los datos son escasos para lo grave y porque la causa suele ser humana y organizativa. Conecta con B63-C09 (controles), con B63-C18 (fraude interno), con B63-C19 (tecnología y continuidad) y con B63-C11 (taxonomía). Se estudian también las pérdidas casi evitadas, que son una fuente de aprendizaje barata.

### B63-C06 — Riesgo de modelo

La pregunta es qué ocurre cuando el modelo con el que medimos el riesgo está equivocado, mal usado o mal entendido. El riesgo de modelo es el que nace de confiar en una representación imperfecta de la realidad.

La idea central es que todo modelo simplifica, y la simplificación tiene un precio. Un ejemplo: un VaR paramétrico que supone una distribución normal y subestima las colas gruesas. El error no está en la aritmética, sino en el supuesto.

Cuesta porque los modelos funcionan bien hasta que dejan de hacerlo, y suele ser en los momentos peores. Conecta con la validación independiente de B63-C20, con el backtesting de B63-C26 y con la auditoría de B63-C27.

### B63-C07 — Riesgo legal

La pregunta es qué pierde una institución por contratos defectuosos, incumplimientos normativos, litigios o cambios de regla. Es un riesgo que no se mide con una curva de mercado, sino con lectura cuidadosa de textos.

La idea central es aprender cómo se lee una norma: quién está obligado, a qué, desde cuándo, con qué excepciones y con qué sanción. Un ejemplo de método: ante una obligación nueva, separar el texto de la ley, el reglamento que la desarrolla y la interpretación de la autoridad.

Cuesta que la vigencia y la jurisdicción cambian el resultado, de modo que ninguna regla se presume universal. Esta clase no da asesoría jurídica. Conecta con B63-C05, con B63-C09 y con B63-C25.

### B63-C08 — Stress testing

La pregunta es qué le pasaría a la institución si ocurriera un golpe fuerte que los datos recientes no muestran. Una prueba de estrés aplica un escenario severo y calcula el efecto sobre pérdidas, liquidez o capital.

La idea central es que complementa al VaR: el VaR usa la historia, el estrés imagina. Un ejemplo ficticio: una caída simultánea de varios precios y una subida del costo de financiarse, y se calcula la pérdida resultante.

Cuesta elegir escenarios que sean duros sin ser absurdos, y evitar que el ejercicio sea una formalidad. Conecta con B63-C21 (escenarios), con B63-C22 (estrés inverso), con B63-C15 y con B63-C23.

### B63-C09 — Controles

La pregunta es cómo se evita, se detecta o se corrige un fallo antes de que cause daño. Un control es una medida concreta: una doble firma, un límite automático, una conciliación diaria, una revisión independiente.

La idea central es distinguir controles preventivos, detectivos y correctivos, y preguntar de cada uno si de verdad funciona. Un ejemplo: exigir dos aprobaciones para un pago grande es preventivo; revisar cada mañana las excepciones es detectivo.

Cuesta porque un control que existe en papel puede no operar en la práctica. Conecta con B63-C05, B63-C18, B63-C25 y la auditoría de B63-C27. Una pregunta útil para cada control es: ¿qué evidencia dejaría si funcionara, y quién la mira? Si nadie la mira, probablemente no controla nada.

### B63-C10 — Reportes

La pregunta es qué información debe llegar a quién, con qué frecuencia y con qué claridad para que se pueda decidir. Un reporte no es un volcado de cifras, es una herramienta de decisión.

La idea central es que un buen reporte responde tres cosas: dónde estamos, frente a qué límite, y qué se propone hacer. Un ejemplo: un tablero que muestra el uso del límite de VaR como porcentaje, con una señal de color y una nota sobre la causa del cambio.

Cuesta equilibrar detalle y claridad, y no esconder malas noticias bajo promedios. Conecta con B63-C24 (indicadores y escalamiento), con B63-C12 (apetito) y con B63-C27.

### B63-C11 — Taxonomía de riesgo

La pregunta es cómo se ordenan y nombran los riesgos para que toda la organización hable el mismo idioma. Una taxonomía es una clasificación con jerarquía: riesgos de mercado, de crédito, de liquidez, operacionales, legales, de modelo y otros.

La idea central es que sin nombres comunes no se pueden sumar, comparar ni asignar responsables. Un ejemplo: un incidente informático que causa una pérdida de mercado debe clasificarse con criterios claros para no contarlo dos veces ni dejarlo sin dueño.

Cuesta que las categorías se solapan. Conecta con B63-C05, B63-C12 y con todos los temas que siguen, porque la taxonomía es el índice del resto.

### B63-C12 — Apetito y tolerancia de riesgo

La pregunta es cuánto riesgo está dispuesta a aceptar la institución para cumplir sus objetivos. El apetito es una declaración general; la tolerancia es el margen concreto de desviación aceptable, y los límites son su traducción operativa.

La idea central es que el apetito conecta la estrategia con los números. Un ejemplo: «no arriesgamos más de cierta fracción del capital en un mal año» se traduce después en límites por área.

Cuesta redactarlo de forma medible y no como eslogan. Conecta con B34 (utilidad), B63-C24 (indicadores) y B63-C23 (capital). Un buen apetito suele combinar cifras, como un tope de pérdida, con criterios cualitativos, como no tolerar fallos de conducta. Piensa en un termostato: el apetito es la temperatura deseada y los límites son los márgenes que activan la calefacción o el aire.

### B63-C13 — VaR histórico y paramétrico

La pregunta es cómo se calcula el VaR. Hay dos grandes caminos. El histórico ordena las pérdidas pasadas y toma el cuantil. El paramétrico supone una forma de distribución, por lo común la normal, y calcula el cuantil con la media y la desviación.

La idea central es que cada método hace trampa de manera distinta. El histórico no supone forma, pero depende de que el pasado reciente se parezca al futuro. El paramétrico es limpio y rápido, pero puede subestimar las colas.

Un ejemplo: con veinte pérdidas ordenadas, el histórico al 90 % toma la segunda peor. Cuesta decidir cuántos datos usar. Conecta con B63-C01, B63-C06 y B63-C26.

### B63-C14 — Expected shortfall y coherencia

La pregunta es qué propiedades debería tener una buena medida de riesgo. Una medida coherente cumple cuatro: monotonía, invariancia por traslación, homogeneidad positiva y subaditividad. La subaditividad dice que el riesgo de juntar dos carteras no debe superar la suma de sus riesgos.

La idea central es que el VaR puede violar la subaditividad y el ES no. Un ejemplo: dos préstamos independientes, cada uno con 4 % de probabilidad de impago, tienen VaR al 95 % nulo cada uno, pero el VaR de ambos juntos es positivo.

Cuesta aceptar que una medida muy usada tenga defectos teóricos. Conecta con B63-C01, B63-C02 y B63-C27.

### B63-C15 — Correlaciones bajo estrés

La pregunta es qué ocurre con la diversificación en las crisis. La experiencia general muestra que, en momentos de tensión, muchos activos tienden a caer a la vez, de modo que las correlaciones estimadas en calma suelen subestimar el riesgo.

La idea central es que la diversificación es más débil justo cuando más se necesita. Un ejemplo: con las dos posiciones de antes, pasar la correlación de 0,2 a 0,9 sube el VaR de unos 274 mil a unos 345 mil.

Cuesta porque no se puede estimar bien con datos de calma. Conecta con B63-C03, B63-C08 y B63-C21. Una analogía útil es la de un barco con compartimentos estancos: la diversificación funciona mientras los compartimentos aguantan, pero una tormenta grande puede llenarlos todos a la vez. La analogía tiene un límite, porque en finanzas los compartimentos no están dibujados de antemano.

### B63-C16 — Riesgo de liquidez

La pregunta es si la institución podrá pagar lo que debe cuando se lo exijan, y si podrá vender sus activos sin hundir su precio. Hay dos caras: la liquidez de financiamiento, que es poder conseguir fondos, y la liquidez de mercado, que es poder vender sin descuento fuerte.

La idea central es que una institución solvente puede quedarse sin caja. Un ejemplo: vender un activo de 10 con un descuento del 15 % en un mal momento deja 8,5 y no 10.

Cuesta porque la liquidez desaparece cuando todos la buscan a la vez. Conecta con B63-C08, B63-C15 y B63-C23.

### B63-C17 — Riesgo de contraparte

La pregunta es qué pasa si la otra parte de un contrato no cumple. El riesgo de contraparte es el de pérdida por incumplimiento de quien nos debe algo o nos debe cumplir un acuerdo.

La idea central es separar tres piezas: la exposición, la probabilidad de incumplimiento y la pérdida dada el incumplimiento. Un ejemplo ficticio: exposición de 30 millones, probabilidad del 2 % y pérdida del 60 % dan una pérdida esperada de 0,36 millones.

Cuesta porque la exposición cambia con el mercado y las contrapartes están enlazadas. Conecta con B63-C04, B63-C15 y B63-C07.

### B63-C18 — Riesgo de fraude interno

La pregunta es cómo se protege una institución de quienes trabajan en ella. El fraude interno es el que cometen empleados o directivos, a veces con colusión.

La idea central es que se previene con diseño, no con desconfianza personal: separación de funciones, doble control, rotación, registros que no se pueden borrar y canales de denuncia. Un ejemplo: quien aprueba un pago no debería ser quien lo registra.

Cuesta equilibrar confianza y verificación, y recordar que se trata de diseñar procesos, no de acusar. Conecta con B63-C05, B63-C09 y B63-C27. Un detalle que suele sorprender es que los casos de fraude interno rara vez son sofisticados; casi siempre aprovechan un hueco simple de control, como una cuenta sin revisión o una aprobación que nadie mira. Por eso el trabajo consiste en buscar esos huecos.

### B63-C19 — Riesgo tecnológico y continuidad

La pregunta es qué pasa cuando fallan los sistemas, los datos o los proveedores tecnológicos, y cuánto tarda la institución en volver a operar. Aquí aparecen la continuidad del negocio y la recuperación ante desastres.

La idea central es fijar cuánto tiempo se tolera estar caído y cuántos datos se pueden perder. Un ejemplo: un servicio crítico con una caída de ocho horas frente a una tolerancia de dos.

Cuesta porque las dependencias son largas y a veces invisibles. Conecta con B63-C05, B63-C09 y B63-C25. Aparecen dos medidas prácticas que conviene conocer por su sigla: el tiempo máximo de recuperación y la cantidad máxima de datos que se acepta perder. Una cosa es tener una copia de seguridad y otra haber comprobado que se puede restaurar a tiempo; solo la segunda cuenta como control.

### B63-C20 — Riesgo de modelo y validación independiente

La pregunta es quién comprueba los modelos y cómo. La validación independiente es la revisión de un modelo por personas ajenas a quienes lo construyeron y lo usan.

La idea central es examinar tres cosas: si el concepto es razonable, si los datos y el código hacen lo que dicen, y si los resultados se comportan bien frente a la realidad. Un ejemplo: reproducir el cálculo con otro código y comparar.

Cuesta mantener la independencia real y evitar que se convierta en un trámite. Conecta con B63-C06, B63-C26, B63-C25 y B63-C27. Un validador también pregunta por los límites de uso: para qué decisión fue construido el modelo y para cuáles no debe emplearse. Un modelo bueno aplicado fuera de su terreno sigue siendo un riesgo.

### B63-C21 — Escenarios severos pero plausibles

La pregunta es cómo diseñar un escenario de estrés que sea serio sin ser fantasioso. «Severo pero plausible» es la fórmula que busca ese equilibrio.

La idea central es combinar historia, juicio experto y coherencia económica. Un ejemplo: un escenario con caída de precios, alza de costos de financiamiento y cierre de un mercado, donde cada pieza se justifica por la otra.

Cuesta porque lo plausible es subjetivo y porque los escenarios cómodos son tentadores. Conecta con B63-C08, B63-C22 y B63-C15. Un truco pedagógico es redactar el escenario como una historia con causa y efecto: qué pasa primero, qué lo agrava y qué lo frena. Si la historia no se sostiene, el escenario probablemente tampoco. Se estudian también los escenarios históricos y los hipotéticos, con sus ventajas y límites.

### B63-C22 — Estrés inverso

La pregunta se invierte: en vez de elegir el escenario y calcular el daño, se elige un daño inaceptable y se busca qué escenario lo causaría. Ese es el estrés inverso.

La idea central es descubrir vulnerabilidades que no se habían imaginado. Un ejemplo: si el capital es de 50 y se quiere saber qué combinación de hechos lo agotaría, se parte de una pérdida de 50 y se razona hacia atrás.

Cuesta porque exige imaginación disciplinada. Conecta con B63-C08, B63-C21 y B63-C23. El resultado no es una predicción, sino un mapa de fragilidades: indica qué cadena de hechos habría que vigilar y qué defensas faltan. Cuando la cadena sale demasiado fácil, es señal de que hay una debilidad seria que corregir.

### B63-C23 — Capital económico y reservas

La pregunta es cuánto colchón necesita la institución para absorber pérdidas sin quebrar. El capital económico es la estimación interna de ese colchón, ligada a un nivel de confianza alto.

La idea central es relacionar las medidas de riesgo con una cantidad de recursos propios. Las reservas cubren pérdidas esperadas; el capital cubre las inesperadas. Un ejemplo: si la pérdida esperada es 10 y el cuantil extremo es 60, el capital cubre la diferencia, 50.

Cuesta porque depende de modelos y supuestos. Conecta con B63-C01, B63-C02, B63-C08 y B63-C12. Los números de este ejemplo son ficticios y sirven solo para ver la lógica. También se discute que el capital económico es una estimación interna, que no debe confundirse con el capital que exige una autoridad, cuyas reglas hay que consultar en la fuente primaria vigente.

### B63-C24 — Indicadores de riesgo y escalamiento

La pregunta es cómo saber a tiempo que algo se tuerce y a quién avisar. Un indicador de riesgo es una medida que anticipa o resume un problema; el escalamiento es el camino que sigue la alerta.

La idea central es fijar umbrales con niveles: verde, ámbar y rojo, cada uno con una acción y un responsable. Un ejemplo: un límite usado al 80 % activa una revisión; al 100 % obliga a informar a un comité.

Cuesta evitar el exceso de alertas y la fatiga. Conecta con B63-C10, B63-C12 y B63-C25. Un indicador adelantado avisa antes del daño, como el aumento de errores de conciliación; uno rezagado informa de lo ya ocurrido, como las pérdidas del trimestre. Un buen conjunto de indicadores mezcla ambos y deja claro quién responde cuando la luz se pone roja.

### B63-C25 — Gobernanza de cambios

La pregunta es cómo se modifican modelos, límites, procesos y sistemas sin introducir riesgos nuevos. La gobernanza de cambios define quién propone, quién evalúa, quién aprueba y cómo se deja constancia.

La idea central es que un cambio también es un riesgo. Un ejemplo: modificar el periodo de datos de un modelo puede mover el VaR sin que el mundo haya cambiado, y debe pasar por revisión.

Cuesta que los cambios urgentes tienden a saltarse el proceso. Conecta con B63-C06, B63-C20 y B63-C27. El proceso también debe prever los cambios de emergencia, con aprobación abreviada y revisión posterior, para que la urgencia no sirva de excusa. Cada cambio deja una huella que la auditoría puede seguir.

### B63-C26 — Pruebas de sensibilidad y backtesting

La pregunta es cómo comprobar que las medidas son confiables. Las pruebas de sensibilidad cambian un supuesto a la vez y miran cuánto se mueve el resultado. El backtesting compara las pérdidas reales con las que el modelo predijo.

La idea central es contar excepciones. Con un VaR al 99 % y 250 días se esperan 2,5 días con pérdida mayor. Ver cinco ocurre con una probabilidad de poco más del 10 %, de modo que no basta para condenar al modelo.

Cuesta porque pocos datos dan poca potencia estadística. Conecta con B63-C01, B63-C13 y B63-C20.

### B63-C27 — Auditoría y límites de métricas

La pregunta es cuánto se puede confiar en las propias métricas y quién lo comprueba. La auditoría es la revisión independiente de que los procesos existen, funcionan y se documentan.

La idea central es reconocer que toda métrica tiene límites: se puede manipular, mal interpretar o dejar de medir lo importante. Es la ley de Goodhart en versión institucional: cuando una medida se vuelve objetivo, deja de ser buena medida.

Un ejemplo: un área que reduce su VaR cambiando la composición justo antes del corte. Cuesta mantener la humildad frente a los números. Conecta con todo el bloque, en especial con B63-C06, B63-C09 y B63-C10.

## Conceptos clave paso a paso

### Riesgo, incertidumbre y pérdida

En el lenguaje de este bloque, el riesgo es la posibilidad de una pérdida que importa, y la incertidumbre es lo que no sabemos sobre cuándo, cuánto y por qué. Una institución trabaja con ambos. Cuando puede asignar probabilidades razonables, habla de riesgo medible. Cuando no, habla de incertidumbre, y entonces necesita escenarios, juicio y prudencia más que fórmulas.

Conviene separar tres tamaños de pérdida. La pérdida esperada es la que se espera en promedio y se trata como un costo del negocio. La pérdida inesperada es la desviación posible alrededor de ese promedio. La pérdida extrema es la que cae en la cola. Las reservas se piensan para la primera, el capital para la segunda y los planes de contingencia para la tercera.

### Del cuantil al VaR

Un cuantil es un valor que deja una proporción dada de los datos por debajo. El VaR al 99 % es el cuantil 99 de la distribución de pérdidas: el valor que la pérdida supera solo con probabilidad del uno por ciento. Si la pérdida diaria se llama P, escribimos que la probabilidad de que P supere el VaR es igual a uno menos la confianza.

Tres parámetros lo definen. El nivel de confianza, por ejemplo 95 % o 99 %. El horizonte, por ejemplo un día o diez días. Y la moneda y la cartera a la que se aplica. Cambiar cualquiera produce otro número. Por eso un VaR sin esos tres datos es una frase incompleta.

Una regla práctica de escala, válida solo bajo supuestos fuertes, dice que el riesgo crece con la raíz del tiempo: pasar de un día a diez multiplica el VaR por la raíz de diez, unas 3,16 veces. Supone que los días son independientes y parecidos, lo que en una crisis rara vez se cumple. Es una aproximación, no una ley.

### Dos caminos para calcular: histórico y paramétrico

El método histórico toma las pérdidas pasadas, las ordena y lee el cuantil. Tiene una virtud: no inventa una forma para la distribución. Y un defecto: solo sabe lo que pasó en la ventana elegida. Si la ventana fue tranquila, el VaR sale pequeño; si incluye una crisis, sale grande, y ambos pueden ser engañosos.

El método paramétrico supone que las pérdidas siguen una distribución conocida, normalmente la normal, y calcula el cuantil con la media y la desviación típica. Para la normal, el cuantil del 99 % está a unas 2,326 desviaciones típicas por encima de la media, y el del 95 % a unas 1,645. Es rápido y fácil de descomponer por posiciones. Su defecto es que la realidad suele tener colas más gruesas que la normal.

Existe un tercer camino, la simulación, que genera muchos escenarios con un modelo. No lo desarrollamos aquí; basta saber que hereda los supuestos del modelo que se simula.

### Expected Shortfall y coherencia

El ES al 99 % es el promedio de las pérdidas que superan el VaR al 99 %. Responde a «si lo malo ocurre, ¿cuánto cuesta en promedio?». Para la normal, equivale a unas 2,665 desviaciones típicas, algo más que las 2,326 del VaR. En distribuciones con colas gruesas, la brecha entre ambos es mucho mayor.

La coherencia es una lista de propiedades deseables de una medida de riesgo. La más discutida es la subaditividad: el riesgo de dos carteras unidas no debería ser mayor que la suma de sus riesgos por separado, porque unir carteras puede diversificar, no empeorar. El VaR puede romper esa propiedad en casos de colas peculiares; el ES la cumple. Es una razón técnica por la cual muchos marcos de supervisión han discutido pasar del VaR al ES. Qué marco exige qué y desde cuándo debe verificarse en la fuente primaria vigente.

Eso no vuelve al ES perfecto. Es más difícil de estimar y de probar con datos, porque descansa en las pocas observaciones extremas. Una medida más sensible a la cola es también más ruidosa.

### Correlación y diversificación

La varianza de una suma de dos riesgos incluye un término cruzado que depende de la correlación. Con la desviación típica de cada posición, a y b, y la correlación r, la desviación del conjunto es la raíz de a al cuadrado, más b al cuadrado, más dos veces r por a por b. Si r vale uno, se obtiene a más b, y no hay beneficio. Si r vale cero, el resultado es menor. Si r es negativa, la reducción es mayor.

La lección es doble. Primero, la diversificación es real y se puede medir. Segundo, depende de un número, la correlación, que se estima con datos pasados y es inestable. Las correlaciones tienden a subir en las crisis, de modo que el beneficio de diversificar aparece más pequeño justo cuando se necesita más. Los equipos de riesgo suelen reportar el VaR con la correlación observada y con otra más severa, para ver la diferencia.

### Concentración

La concentración se mide con la participación de los mayores componentes y con el índice de Herfindahl-Hirschman: se elevan al cuadrado las participaciones, expresadas como fracción, se suman y se multiplican por diez mil. Con n componentes iguales, vale diez mil dividido entre n. Su inverso, escalado, da un «número efectivo» de componentes: cuántos componentes iguales equivaldrían a la cartera real.

Hay que mirar también la concentración oculta: dos clientes distintos que dependen del mismo proveedor, o dos sectores sensibles al mismo factor. Esa es la razón por la que la concentración no se agota en una tabla de participaciones.

### Riesgo operacional, tecnológico, legal y de fraude

Estos riesgos nacen en procesos, personas, sistemas y textos. Tienen en común que sus datos son pocos y desiguales, que muchos incidentes pequeños conviven con unos pocos graves, y que su control es sobre todo de diseño. Se gestionan con identificación de riesgos y controles, con indicadores, con incidentes registrados y con pruebas de que los controles funcionan.

En lo legal, el método es de lectura: quién, qué, cuándo, dónde, con qué excepción y con qué consecuencia. Siempre hay que preguntar por la jurisdicción y la fecha, y distinguir entre el texto de una norma, su desarrollo reglamentario y las interpretaciones de la autoridad o de los comentaristas. Los hechos y las interpretaciones no son lo mismo y deben anotarse por separado.

### Riesgo de modelo y validación independiente

Un modelo es una máquina de simplificar. El riesgo de modelo aparece cuando la simplificación se olvida, cuando el modelo se usa fuera de su terreno o cuando tiene un error de implementación. La defensa es la validación independiente: un equipo distinto del que construye y usa el modelo revisa el concepto, los datos, el código y el comportamiento en la práctica.

Se usan tres herramientas. La réplica, que reproduce el cálculo de forma independiente. El análisis de sensibilidad, que cambia un supuesto cada vez. Y el backtesting, que compara predicciones con resultados reales. Se complementan: la réplica detecta errores de código, la sensibilidad muestra la fragilidad y el backtesting contrasta con la realidad.

### Pruebas de estrés y escenarios

Una prueba de estrés calcula el efecto de un escenario severo. Un escenario «severo pero plausible» es duro, pero tiene una historia coherente. El estrés inverso hace el camino contrario: parte de un daño inaceptable y busca qué lo causaría. Ambos complementan al VaR porque no dependen de que el pasado reciente contenga lo peor.

Una prueba de estrés no es una predicción ni una probabilidad. Es una pregunta del tipo «¿qué pasaría si?», y su valor está en lo que la organización decide a partir de la respuesta: si cambia límites, si prepara financiación de reserva, si reduce una posición.

### Apetito, tolerancia y límites

El apetito de riesgo declara cuánto riesgo se busca o se acepta para lograr los objetivos. La tolerancia es la desviación máxima admisible respecto de lo previsto. Los límites son las cifras operativas que bajan ese apetito a cada área. Entre el apetito y el límite hay una cadena de traducción que debe poder seguirse en ambos sentidos.

Los límites suelen tener niveles. Un nivel de aviso activa una conversación; un nivel de límite exige una decisión; un exceso exige un escalamiento. Es esencial que cada nivel tenga una acción asignada y una persona que responda. Un límite sin consecuencias es solo una sugerencia.

### Capital, reservas y liquidez

Las reservas cubren pérdidas que se esperan. El capital cubre pérdidas inesperadas hasta cierta confianza. La liquidez es otra cosa: es tener efectivo o activos vendibles para pagar a tiempo. Una institución puede tener capital suficiente y fallar por falta de caja, o tener caja y capital escaso. Las tres cosas se vigilan por separado y se vinculan en las pruebas de estrés.

### Controles, reportes y escalamiento

Un control puede prevenir, detectar o corregir. Un reporte sirve para decidir. El escalamiento sube la información al nivel adecuado cuando se cruza un umbral. Los tres forman un sistema nervioso: si falta uno, el cuerpo siente pero no reacciona. Un buen reporte es corto, comparable en el tiempo, coherente en sus definiciones y honesto sobre su incertidumbre.

### Gobernanza, auditoría y los límites de las métricas

La gobernanza reparte decisiones y responsabilidades. El modelo de las tres líneas, que muestra la segunda ilustración, separa a quienes asumen el riesgo, quienes lo vigilan con independencia y quienes auditan. La separación importa porque nadie debería calificar su propio trabajo.

Toda métrica tiene límites. Puede medir mal, puede manipularse, puede dejar fuera lo importante o puede volverse un objetivo que distorsiona la conducta. La observación habitual, conocida como ley de Goodhart, sostiene que una medida usada como meta pierde parte de su valor como medida. La respuesta madura no es desechar las métricas, sino usar varias, desconfiar de las perfectas y auditar cómo se producen.

## Ejemplos guiados

Todas las cifras de esta sección se calcularon con código antes de escribirse. Los datos son sintéticos y las cantidades se expresan en miles de una moneda ficticia, salvo que se indique otra cosa. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: VaR y ES históricos con veinte días

Imagina las pérdidas diarias, en miles, de una cartera ficticia durante veinte días. Un número negativo es una ganancia: menos 120, menos 85, menos 60, menos 45, menos 30, menos 22, menos 15, menos 10, menos 5, 0, 8, 15, 25, 40, 55, 70, 95, 140, 210 y 380.

Queremos el VaR y el ES al 90 %. Con veinte datos, el diez por ciento peor son dos días. Primer paso: ordenar de peor a mejor. Las dos peores pérdidas son 380 y 210. Segundo paso: elegir una convención para el cuantil. Aquí tomamos como VaR la segunda peor pérdida, 210, que es el borde de la cola. Otras convenciones interpolan y dan cifras algo distintas, de modo que conviene siempre declarar la que se usa.

Tercer paso: el ES es el promedio de las pérdidas de la cola. Con las dos peores, el promedio de 380 y 210 es 295. La lectura es esta: el umbral es 210, y cuando se supera, la pérdida media es 295, un 40 % mayor.

Ahora el contraste. Cambia solo el peor día: en lugar de 380, una cartera hermana sufre 900, y el resto es idéntico. El VaR sigue siendo 210, porque el borde no cambió. Pero el ES sube a 555. El VaR no vio la diferencia y el ES sí. Esa es la razón de ser del ES.

```python
l = [-120,-85,-60,-45,-30,-22,-15,-10,-5,0,8,15,25,40,55,70,95,140,210,380]
s = sorted(l, reverse=True)
print(s[1], sum(s[:2]) / 2)          # 210 295.0
l2 = l[:-1] + [900]
s2 = sorted(l2, reverse=True)
print(s2[1], sum(s2[:2]) / 2)        # 210 555.0
```

Una advertencia: con solo veinte datos, estos números son ilustrativos. En la práctica se usan cientos de observaciones, y aun así la cola extrema depende de muy pocas.

### Ejemplo 2: VaR paramétrico de dos posiciones y el efecto de la correlación

Una cartera ficticia tiene dos posiciones: A, de 6 millones, con volatilidad diaria de 1,2 %, y B, de 4 millones, con volatilidad diaria de 2,0 %. Las volatilidades individuales en dinero son: A, 6 millones por 0,012, igual a 72 mil; B, 4 millones por 0,02, igual a 80 mil.

Suponemos que las pérdidas siguen una normal con media cero y que la correlación entre A y B es 0,2. La desviación del conjunto es la raíz de 72 al cuadrado más 80 al cuadrado más dos por 0,2 por 72 por 80, todo en miles. Eso da unos 117,8 mil. El VaR al 99 % es 2,326 por 117,8, es decir, unos 274 mil.

Si la correlación fuera 1, la desviación sería la suma simple, 152 mil, y el VaR sería unos 353,6 mil. La diferencia, unos 79 mil, es el beneficio de diversificación bajo ese supuesto.

Ahora el estrés: si en una crisis la correlación sube a 0,9, la desviación pasa a 148,2 mil y el VaR a unos 344,7 mil. El VaR subió alrededor de un 26 % sin que cambiaran las posiciones, solo por el supuesto de correlación. Es una forma clara de ver por qué los equipos de riesgo muestran este resultado con más de una correlación.

```python
import math
from statistics import NormalDist
z = NormalDist().inv_cdf(0.99)
a, b = 6e6*0.012, 4e6*0.02
for r in (0.2, 0.9, 1.0):
    sd = math.sqrt(a*a + b*b + 2*r*a*b)
    print(r, round(sd), round(z*sd))
# 0.2 117847 274154 ; 0.9 148162 344677 ; 1.0 152000 353605
```

La limitación: se supuso normalidad, media cero y correlación constante. Los tres supuestos pueden fallar a la vez.

### Ejemplo 3: cuando el VaR no es subaditivo

Considera dos préstamos ficticios e independientes. Cada uno pierde 100 si cae en impago, con probabilidad de 4 %, y 0 en caso contrario. Se usa un VaR al 95 %.

Para un préstamo solo: la probabilidad de perder algo es 4 %, menor que el 5 % de la cola. Entonces el cuantil 95 es 0 y el VaR de cada préstamo es 0. La suma de los dos VaR individuales es 0.

Para los dos juntos: la probabilidad de que no haya ningún impago es 0,96 al cuadrado, es decir 92,16 %. Eso deja 7,84 % de probabilidad de perder algo, que supera el 5 %. Entonces el cuantil 95 de la cartera conjunta es 100. El VaR de la cartera, 100, es mayor que la suma de los VaR, 0. Se violó la subaditividad: unir los préstamos pareció aumentar el riesgo, lo cual contradice la intuición de diversificar.

Con el ES al 95 %, cada préstamo da 80 (el 4 % de probabilidad con pérdida de 100, repartido en una cola de 5 %: cuatro por cien entre cinco por ciento). La cartera conjunta tiene probabilidad 0,16 % de perder 200 y 7,68 % de perder 100. Su cola del 5 % es 0,16 % a 200 y 4,84 % a 100, de modo que el ES es 103,2. La suma de los ES individuales es 160, y 103,2 es menor: el ES respeta la subaditividad y refleja el beneficio de diversificar.

### Ejemplo 4: backtesting con 250 días

Un modelo declara un VaR al 99 % diario. En 250 días hábiles se espera, en promedio, 250 por 0,01, es decir 2,5 excepciones: días en que la pérdida superó el VaR. Si el modelo es correcto y los días son independientes, el número de excepciones sigue una distribución binomial con 250 intentos y probabilidad 0,01.

Calculamos la probabilidad de ver al menos cierta cantidad. Al menos 3: 45,7 %. Al menos 4: 24,2 %. Al menos 5: 10,8 %. Al menos 6: 4,1 %. Al menos 8: 0,4 %.

La lectura es esta. Ver 5 excepciones es algo molesto pero no concluyente: ocurriría más de una vez de cada diez con un modelo perfecto. Ver 8 sí despierta sospechas serias, porque ocurriría cuatro veces de cada mil. Y ver 0 o 1 también merece pregunta, porque podría indicar un modelo demasiado conservador.

```python
from math import comb
n, p = 250, 0.01
def p_ge(k):
    return sum(comb(n, i) * p**i * (1-p)**(n-i) for i in range(k, n+1))
print([(k, round(p_ge(k), 4)) for k in (3, 4, 5, 6, 8)])
# [(3, 0.4568), (4, 0.2419), (5, 0.1078), (6, 0.0412), (8, 0.004)]
```

El mensaje metodológico es que el backtesting tiene poca potencia: con pocos datos, un modelo mediocre y uno bueno pueden parecer iguales. Por eso se combina con réplica, sensibilidad y juicio.

### Ejemplo 5: concentración con el índice de Herfindahl-Hirschman

Una cartera ficticia de préstamos reparte su saldo entre cinco clientes: 40 %, 25 %, 15 %, 10 % y 10 %. Elevamos al cuadrado cada fracción: 0,16, 0,0625, 0,0225, 0,01 y 0,01. Sumamos: 0,265. Multiplicamos por diez mil: 2.650.

Una cartera repartida en partes iguales entre los mismos cinco clientes tendría 0,2 al cuadrado cinco veces, que es 0,2, es decir 2.000, el mínimo posible con cinco clientes. El número efectivo de clientes es el inverso de la suma, uno dividido entre 0,265, unos 3,77. La cartera real se comporta como si tuviera menos de cuatro clientes iguales, aunque tenga cinco.

Qué hacer con la cifra es una decisión de gobierno: un límite de concentración puede fijarse sobre la mayor participación, sobre el índice o sobre ambos. La cifra no decide por sí sola; solo muestra lo que de otro modo se ve a ojo.

### Ejemplo 6: pérdida esperada de contraparte y capital como diferencia

Una exposición ficticia de 30 millones frente a una contraparte tiene probabilidad de incumplimiento de 2 % en el año y una pérdida dado el incumplimiento de 60 %. La pérdida esperada es 30 por 0,02 por 0,6, igual a 0,36 millones. Esa cifra se trata como un costo y se cubre con reservas o con precio.

Para el capital, imagina una cartera cuya pérdida esperada es 10 y cuyo cuantil extremo, con alta confianza, es 60. El capital económico que cubre la pérdida inesperada es la diferencia, 50. La idea es que lo esperado se provisiona y lo inesperado se respalda con capital. Las cifras son ilustrativas y la forma exacta de calcular el capital depende del marco que se aplique.

### Ejemplo 7: un caso de análisis, cómo leer una norma sin ser abogado

Este caso no es numérico. Supón que una institución ficticia recibe una nueva regla sobre reportes de incidentes. El método tiene seis pasos. Primero, identificar la fuente: ¿es una ley, un reglamento, una circular o una guía? Tienen jerarquías distintas. Segundo, la vigencia: desde cuándo rige y si fue modificada. Tercero, el ámbito: a quién obliga y en qué jurisdicción. Cuarto, la obligación concreta: qué hay que hacer, en qué plazo y con qué evidencia. Quinto, las excepciones y las sanciones. Sexto, separar el texto de las interpretaciones: lo que dice la norma es un hecho; lo que un comentarista cree que significa es una opinión.

El resultado de aplicar el método es una ficha que dice qué proceso debe cambiar, quién es el responsable y cómo se probará que se cumple. Si alguna pregunta no tiene respuesta clara, se escala al área jurídica. Nada de esto sustituye la asesoría de un profesional cualificado, y cualquier dato concreto debe contrastarse con la fuente primaria vigente.

## Errores frecuentes y malentendidos

**«El VaR es la pérdida máxima.»** No lo es. Es un umbral que se espera superar con una probabilidad pequeña. Las pérdidas que lo superan pueden ser muchas veces mayores. Cada vez que leas una cifra de VaR, completa mentalmente la frase: «y si lo supera, no sabemos cuánto».

**«Un VaR bajo significa una cartera segura.»** Un VaR bajo puede venir de una ventana de datos tranquila, de una correlación demasiado optimista o de un modelo que ignora las colas. Es una medida de lo que ocurrió en el modelo, no una garantía del futuro.

**«El ES es siempre mejor que el VaR.»** Mira más dentro de la cola y cumple la subaditividad, pero es más difícil de estimar y de probar con datos. Mejor en teoría no significa más confiable en la práctica con pocas observaciones.

**«Diversificar siempre reduce el riesgo.»** Reduce el riesgo cuando las correlaciones son menores que uno y estables. En una crisis, las correlaciones suben y el beneficio se encoge. Además, diversificar mal puede crear concentraciones ocultas.

**«La correlación observada es una constante.»** Es una estimación hecha con datos de un periodo. Cambia con el tiempo y con el régimen del mercado. Una buena práctica es mostrar el resultado con varias correlaciones.

**«Si el backtesting sale bien, el modelo es correcto.»** El backtesting tiene poca potencia con pocos datos. Un modelo puede pasarlo por azar y fallar justo cuando importa. Es una condición necesaria, no suficiente.

**«Una prueba de estrés predice lo que va a pasar.»** No. Es una pregunta de tipo «¿qué pasaría si?». Su valor está en las decisiones que provoca. Si nunca cambia nada tras una prueba de estrés, probablemente fue una formalidad.

**«El riesgo operacional es lo que sobra después de medir los demás.»** Es una familia propia de riesgos, con causas, datos y controles distintos. Tratarlo como residuo lo deja sin dueño.

**«Un control existente es un control efectivo.»** Un control que está escrito y no se ejecuta, o que se ejecuta sin que nadie mire el resultado, no protege. La pregunta correcta es qué evidencia deja y quién la revisa.

**«Cumplir la norma es lo mismo que gestionar el riesgo.»** El cumplimiento es un mínimo exigible, no el fin del trabajo. Una institución puede cumplir y estar mal gestionada, o gestionar bien y tener que corregir un incumplimiento formal.

**«Mi modelo fue validado, así que es seguro.»** La validación es una fotografía en una fecha, con un alcance. Cambios de datos, de uso o de mercado pueden volverla obsoleta. De ahí la gobernanza de cambios.

**«Los reportes más detallados son los mejores.»** Un exceso de detalle esconde lo importante. Un buen reporte prioriza, compara y propone acciones.

**«La norma de otro país es igual a la mía.»** Ninguna regla, tasa o cobertura se presume universal. Depende de la jurisdicción, de la fecha y del texto vigente.

## Glosario bilingüe

- **Valor en riesgo (Value at Risk, VaR):** umbral de pérdida que se espera superar solo con una probabilidad pequeña en un horizonte dado.
- **Pérdida esperada de cola (Expected Shortfall, ES):** promedio de las pérdidas que superan el VaR.
- **Cuantil (quantile):** valor que deja por debajo una proporción dada de los datos.
- **Nivel de confianza (confidence level):** proporción de casos que el VaR deja del lado seguro.
- **Horizonte (horizon):** periodo sobre el que se mide la pérdida.
- **Medida coherente (coherent risk measure):** medida de riesgo que cumple monotonía, invariancia por traslación, homogeneidad positiva y subaditividad.
- **Subaditividad (subadditivity):** el riesgo conjunto no supera la suma de los riesgos separados.
- **Correlación (correlation):** medida de cuánto se mueven juntas dos variables.
- **Diversificación (diversification):** reducción del riesgo total al combinar posiciones no perfectamente correlacionadas.
- **Concentración (concentration):** dependencia excesiva de pocas posiciones, clientes, sectores o proveedores.
- **Índice de Herfindahl-Hirschman (Herfindahl-Hirschman index):** suma de los cuadrados de las participaciones.
- **Riesgo operacional (operational risk):** pérdida por fallos de procesos, personas, sistemas o eventos externos.
- **Riesgo de modelo (model risk):** pérdida por errores o mal uso de un modelo.
- **Riesgo legal (legal risk):** pérdida por contratos, litigios o incumplimientos normativos.
- **Riesgo de liquidez (liquidity risk):** imposibilidad de pagar a tiempo o de vender sin un descuento fuerte.
- **Riesgo de contraparte (counterparty risk):** pérdida si la otra parte de un contrato incumple.
- **Exposición (exposure):** monto que está en juego frente a una contraparte o posición.
- **Pérdida dado el incumplimiento (loss given default, LGD):** fracción de la exposición que se pierde cuando hay impago.
- **Prueba de estrés (stress test):** cálculo del efecto de un escenario severo.
- **Estrés inverso (reverse stress test):** búsqueda del escenario que causaría un daño inaceptable.
- **Backtesting (backtesting):** comparación de predicciones con resultados reales.
- **Prueba de sensibilidad (sensitivity analysis):** variación de un supuesto para ver cuánto cambia el resultado.
- **Apetito de riesgo (risk appetite):** nivel y tipo de riesgo que la institución busca o acepta.
- **Tolerancia al riesgo (risk tolerance):** desviación máxima admisible respecto de lo previsto.
- **Límite (limit):** tope operativo que traduce el apetito a una cifra.
- **Capital económico (economic capital):** estimación interna del colchón para pérdidas inesperadas.
- **Reserva o provisión (reserve, provision):** monto apartado para pérdidas esperadas.
- **Indicador de riesgo clave (key risk indicator, KRI):** medida que anticipa o resume un problema.
- **Escalamiento (escalation):** subida de una alerta al nivel que puede decidir.
- **Tres líneas (three lines model):** esquema que separa a quienes asumen el riesgo, quienes lo vigilan y quienes auditan.
- **Validación independiente (independent validation):** revisión de un modelo por personas ajenas a su construcción.
- **Control (control):** medida que previene, detecta o corrige un fallo.
- **Taxonomía (taxonomy):** clasificación jerárquica y común de los riesgos.
- **Ley de Goodhart (Goodhart's law):** una medida usada como meta pierde valor como medida.

## Al terminar podrás

- Explicar con palabras propias qué significan VaR y ES, y por qué ninguna de las dos cifras es «la pérdida máxima».
- Calcular un VaR y un ES históricos con una lista pequeña de pérdidas, declarando la convención usada.
- Calcular un VaR paramétrico de dos posiciones y mostrar el efecto de cambiar la correlación.
- Explicar con un contraejemplo por qué el VaR puede no ser subaditivo y el ES sí.
- Calcular un índice de concentración y traducirlo a un número efectivo de componentes.
- Distinguir pérdida esperada, inesperada y extrema, y relacionarlas con reservas, capital y planes de contingencia.
- Describir los riesgos operacional, tecnológico, legal y de fraude interno y los tipos de control que los atenúan.
- Diseñar una prueba de estrés y un estrés inverso sencillos y explicar qué decisiones debería provocar cada uno.
- Interpretar un backtesting contando excepciones y calculando probabilidades binomiales.
- Explicar cómo se pasa de un apetito de riesgo a límites, indicadores y escalamiento.
- Aplicar un método de seis pasos para leer una norma sin afirmar más de lo que el texto dice.
- Reconocer los límites de las métricas y explicar el papel de la validación y de la auditoría.

## El hilo entre las clases

El bloque cuenta una sola historia en tres actos. En el primero se aprende a medir. El VaR da un umbral, el ES mira dentro de la cola, las correlaciones y la concentración explican cómo se combinan las posiciones. Es la parte más matemática, y su lección es doble: medir es posible, y toda medida tiene un costado ciego.

En el segundo acto se aprende a imaginar y a defender. Las pruebas de estrés y el estrés inverso suplen la ceguera del pasado reciente. Los controles reducen la probabilidad y el impacto de fallos operacionales, tecnológicos, legales y de fraude. La liquidez y la contraparte recuerdan que no todo riesgo es una oscilación de precios: algunos son promesas que otros pueden romper.

En el tercer acto se aprende a gobernar. El apetito dice cuánto se quiere arriesgar, los límites y los indicadores lo traducen, los reportes lo informan, el escalamiento lo activa y la gobernanza de cambios evita que lo modifiquen sin pensar. La validación independiente y la auditoría vigilan al propio sistema. El capital y las reservas cierran el círculo, porque transforman el riesgo medido en recursos concretos.

Mira cómo se llaman unas a otras. La taxonomía da el mapa; sin ella no se sabe a quién asignar cada riesgo. El VaR alimenta los límites. Los límites dependen del apetito, que a su vez depende de la utilidad que estudiaste en B34. El backtesting vuelve al VaR y le pide cuentas. La validación independiente supervisa al backtesting. Y la auditoría revisa que todo esto se haga de verdad. Es un ciclo, como muestra la segunda ilustración, y no una línea recta.

La conexión con el resto del programa es directa. Los riesgos extremos de B30 explican por qué la cola es el protagonista. La decisión bajo utilidad de B34 explica por qué dos instituciones razonables eligen límites distintos. La matemática de operadores de B61 explica cómo se componen efectos y agregados. Y los bloques posteriores sobre decisión estratégica y juegos recogerán estas ideas cuando hay varios actores con intereses distintos.

## Debates abiertos y límites

**¿VaR o ES?** La discusión sigue abierta. El ES tiene mejores propiedades teóricas, pero es más difícil de probar con datos. Algunas voces defienden mantener el VaR por su simplicidad y por poder hacerse backtesting directo. Otras prefieren el ES por su atención a la cola. Qué se exige en cada jurisdicción debe verificarse en la fuente primaria vigente.

**¿Se pueden confiar las correlaciones de crisis?** No hay consenso sobre cómo estimarlas. Si se usan las de calma, se subestima el riesgo; si se usan las de crisis, se sobreestima en tiempos normales. La práctica habitual es mostrar ambas.

**¿Hasta dónde cuantificar el riesgo operacional?** Hay quien defiende modelos estadísticos de pérdidas y quien prefiere el juicio experto y los escenarios, porque los datos son escasos para lo grave.

**¿Qué es «plausible»?** La palabra «plausible» en «severo pero plausible» no tiene definición objetiva. Dos equipos honestos pueden proponer escenarios muy distintos. Cuando los escenarios son siempre cómodos, el ejercicio pierde fuerza.

**¿Cuánta independencia exige la validación?** Una validación demasiado cercana al modelo es complaciente; una demasiado lejana no lo entiende. Encontrar el punto medio es un problema organizativo, no matemático.

**¿Gestionar o cumplir?** Algunos sistemas se vuelven rituales de cumplimiento. El debate de fondo es cómo evitar que el papeleo desplace al juicio.

Hay además límites que conviene reconocer con humildad. Los datos son sintéticos y los casos ficticios. Nada aquí es asesoría financiera, jurídica ni tributaria. Las normas se mencionan como método de lectura, sin afirmar artículos, plazos ni cifras. La inteligencia artificial y la computación cuántica no predicen sucesos genuinamente aleatorios, y no sustituyen la validación ni el juicio. Y las clases del bloque son fichas por desarrollar: esta guía anticipa lo que se estudiará y debe leerse junto con la revisión humana independiente que todavía falta.

## Cómo estudiar el bloque

Empieza por la taxonomía y el apetito, aunque sean más «blandos». Te darán el vocabulario y el marco para entender por qué importan las cifras. Después recorre las medidas en este orden: VaR, ES, correlaciones, concentración. Cada una corrige un defecto de la anterior.

Con cada medida, haz el cálculo a mano con una lista pequeña y luego repite en Python. Haz siempre dos cosas: declara la convención y cambia un supuesto para ver cuánto se mueve el resultado. Esa costumbre, que es una prueba de sensibilidad en miniatura, vale más que cualquier fórmula memorizada.

Para los riesgos no cuantitativos, practica con casos. Elige una situación ficticia, por ejemplo una caída de un proveedor, y responde: ¿qué categoría de la taxonomía? ¿Qué control debería haberlo prevenido? ¿Qué indicador lo habría anticipado? ¿A quién se escala? Escribe las respuestas en media página.

Dedica una sesión entera a la lectura de normas con el método de seis pasos. Escoge un texto breve de cualquier ámbito y haz la ficha: fuente, vigencia, ámbito, obligación, excepciones y sanciones, y anota aparte las interpretaciones. Verás qué fácil es mezclar hechos con opiniones.

Reserva tiempo para el backtesting y para las pruebas de estrés. Son los temas donde más se aprende de los errores. Calcula probabilidades binomiales con distintos números de excepciones y escribe qué decidirías en cada caso y por qué.

Un ritmo razonable es una clase por sesión, con una pausa cada cinco para repasar. Antes de cada pausa, contesta sin mirar la autoevaluación y luego compara. Si una pregunta te falla, vuelve a la sección de conceptos y rehaz el ejemplo. Y al final, explica el ciclo de la segunda ilustración a alguien que no sepa del tema: si puedes hacerlo con palabras simples, lo has entendido.

## Para dar el bloque por cerrado

Puedes considerar el bloque cerrado cuando cumplas estos criterios.

1. Resuelves sin ayuda las diez preguntas de la autoevaluación y explicas tus razones, no solo el resultado.
2. Calculas VaR y ES históricos con una lista de al menos veinte datos y justificas la convención.
3. Reproduces el ejemplo de dos posiciones y puedes decir qué pasa si cambias la correlación, el nivel de confianza o los pesos.
4. Explicas con tus palabras el contraejemplo de subaditividad.
5. Interpretas un backtesting con un número de excepciones dado y dices qué harías y qué no concluirías.
6. Redactas un escenario severo pero plausible y un estrés inverso para un caso ficticio.
7. Traduces un apetito de riesgo a límites, indicadores y reglas de escalamiento con responsables.
8. Aplicas el método de seis pasos a una norma y separas hechos de interpretaciones.
9. Nombras al menos tres límites de las métricas y cómo se mitigan.
10. Reconoces con honestidad lo que no sabes y a qué fuente primaria acudirías.

Mientras las clases sigan siendo fichas por desarrollar, el cierre del bloque es provisional. El estado «completo» solo puede declararse tras una revisión humana independiente.

## Referencias

- Artzner, P., Delbaen, F., Eber, J.-M. y Heath, D., trabajo clásico sobre medidas coherentes de riesgo, que introduce la idea de coherencia y la subaditividad. Consulta en línea no verificada de los datos de publicación.
- Jorion, P., *Value at Risk*, libro de referencia sobre el VaR y su uso en la gestión de riesgos financieros. Consulta en línea no verificada de la edición.
- McNeil, A., Frey, R. y Embrechts, P., *Quantitative Risk Management*, texto sobre medidas de riesgo, dependencia y colas. Consulta en línea no verificada de la edición.
- Comité de Supervisión Bancaria de Basilea, documentos del marco de Basilea sobre riesgo de mercado, de crédito y operacional: deben consultarse en la fuente primaria con su versión vigente. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos `math` y `statistics`, usados en los ejemplos. Consulta en línea no verificada de la versión empleada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B62 Economía de plataformas](../B62/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B64 Teoría de juegos →](../B64/README.md)**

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
