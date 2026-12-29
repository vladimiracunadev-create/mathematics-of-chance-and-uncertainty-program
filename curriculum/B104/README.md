<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 104 — Inversiones, preservación y crecimiento patrimonial

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1654 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1654-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B103 Banca nacional, internacional y gestión financiera](../B103/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B105 Monedas digitales, criptoactivos y custodia tecnológica →](../B105/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 104 — Inversiones, preservación y crecimiento patrimonial](../../assets/diagramas/bloques/B104.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque habla de qué hacer con un patrimonio una vez que existe. La pregunta no es «cómo se consigue dinero», sino «cómo se cuida, cómo se hace durar y, si es razonable, cómo se hace crecer sin jugarse lo esencial». Es un bloque de razonamiento, no de recetas. No encontrarás aquí carteras recomendadas, instrumentos con nombre propio ni consejos para una persona concreta.

Todo el bloque parte de una idea sencilla. Un patrimonio es un conjunto de derechos sobre el futuro: dinero en una cuenta, una parte de una empresa, una casa que se puede alquilar, una promesa de pago de un tercero. Todos esos derechos tienen dos propiedades: cuánto pueden rendir y cuánto pueden fallar. Casi todas las clases son variaciones sobre esas dos propiedades y sobre el tiempo que las separa.

El bloque tiene cuarenta y tres clases. Las primeras veinte forman el núcleo y construyen el vocabulario: objetivos, interés compuesto, valor presente, rentabilidad real, riesgo, liquidez, deuda, renta fija, acciones, fondos, bienes raíces, seguros, diversificación, simulación, retiros, inflación, empresas, gobernanza y planes a distintos plazos. Las veintitrés restantes profundizan: anualidades, tasas equivalentes, valor presente neto, ecuación de Fisher, curva de rendimientos, bonos indexados, valoración, custodia, alternativos, factores, la frontera de Markowitz, correlaciones, colas, retiros sostenibles, longevidad, impuestos, fraudes y sucesión.

La matemática que se usa es modesta pero se usa mucho. Potencias para el crecimiento compuesto. Sumas de series para las anualidades. Medias y desviaciones para describir el riesgo. Probabilidad para pensar en escenarios, y simulación para cuando la cuenta a mano se vuelve inabarcable. Todo eso viene de bloques anteriores, y aquí se pone a trabajar en un terreno donde equivocarse tiene consecuencias.

Y hay una advertencia que atraviesa cada página. Los números de este documento son ficticios y didácticos. Ninguna tasa, cobertura, impuesto o norma se presume universal: depende de la jurisdicción, de la fecha y del texto vigente, y debe comprobarse en la fuente primaria. Nada de lo que sigue es asesoría financiera, tributaria ni jurídica. Cuando una decisión real esté en juego, corresponde acudir a profesionales habilitados que conozcan tu caso.

Una nota sobre el estado del trabajo. El temario de las cuarenta y tres clases está revisado, pero las clases del bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees es una guía de estudio que explica qué se aprende, no una clase terminada ni revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

Este bloque pertenece al itinerario de patrimonio sobrevenido: el de quien recibe de golpe un capital y necesita pensar con calma antes de actuar. Por eso se apoya en cinco bloques anteriores, cada uno con un papel claro.

El primero es [B03 — Funciones y cálculo](../B03/README.md). El interés compuesto es una función exponencial, y entender cómo cambia una cantidad cuando cambian la tasa o el plazo es lenguaje de funciones. El segundo es [B18 — Variables aleatorias](../B18/README.md). Un rendimiento futuro no se conoce, y describirlo como variable aleatoria con media y dispersión es el punto de partida de todo el análisis de riesgo.

El tercero es [B30 — Riesgos extremos](../B30/README.md). Los patrimonios rara vez se arruinan por un año mediocre; se arruinan por un episodio extremo. Las clases sobre pérdidas máximas y colas conectan directamente con ese bloque. El cuarto es [B34 — Decisiones y utilidad](../B34/README.md), porque elegir qué hacer con un capital es decidir bajo incertidumbre, y no todas las personas pesan igual una pérdida y una ganancia del mismo tamaño.

El quinto es [B103 — Banca nacional, internacional y gestión financiera](../B103/README.md), que presenta el entorno: cómo funcionan los bancos, los pagos y la custodia. Este bloque toma ese terreno y pregunta qué se hace con el dinero una vez ordenado. Además mantiene referencias cruzadas con B16 (probabilidad clásica), B25 (regresión y causalidad) y B35 (información y problemas inversos), que aparecen cuando se estiman parámetros con pocos datos o se interpreta un resultado histórico.

Hay una razón de orden pedagógico. Se enseña la matemática del dinero en el tiempo antes de hablar de activos concretos, porque sin ella cualquier comparación entre un bono, una acción o un inmueble es una opinión disfrazada. Y se deja la gobernanza y la sucesión para el final porque son la parte que más se olvida y la que más protege: las reglas que decides antes de la presión valen más que las reflexiones que improvisas durante ella.

## Antes de empezar

Necesitas soltura con porcentajes, potencias y proporciones, que son el contenido de B01 y de B02. Necesitas haber visto qué es una función creciente y una exponencial, y qué significan la media y la desviación típica de una variable aleatoria. No hace falta saber de finanzas. Todo término del oficio se explica la primera vez que aparece y se recoge en el glosario bilingüe del final.

Tres hábitos te servirán desde el primer día. El primero es escribir siempre el plazo y la unidad de la tasa: una tasa anual no es una tasa mensual, y mezclarlas es el error más barato de cometer y el más caro de arrastrar. El segundo es preguntar qué tasa es: nominal o real, bruta o neta de costos. El tercero es dudar de los promedios hasta ver la trayectoria, porque dos caminos con el mismo promedio pueden acabar en lugares muy distintos.

El código que acompaña los ejemplos es Python corto. Se usa como cuaderno de comprobación, nunca como oráculo. Si el resultado no coincide con el tuyo, el desacuerdo es la parte útil: obliga a buscar quién se equivocó. Los datos son ficticios o sintéticos, sin cuentas reales, sin credenciales y sin conexión con ningún operador, banco o plataforma.

Una cuestión de ánimo. Las finanzas personales están rodeadas de ruido: promesas, miedo, urgencia y jerga. Este bloque propone lo contrario. Ir despacio, hacer la cuenta, escribir el supuesto, imaginar el peor escenario razonable y decidir qué se haría en él antes de que ocurra. Si sientes prisa mientras estudias algo de este bloque, es una señal que conviene respetar: la prisa es la herramienta favorita de quien quiere que no revises nada.

## Mapa del bloque

Las cuarenta y tres clases se organizan en dos fases. La fase de núcleo y casos (C01 a C20) construye el vocabulario y los primeros casos resueltos. La fase de profundización y transferencia (C21 a C43) vuelve sobre los mismos temas con más precisión matemática y con situaciones más difíciles. Muchas clases de la segunda fase son la hermana mayor de una de la primera: C21 retoma lo de C03, C24 lo de C04, C26 lo de C08, C37 lo de C16, y así sucesivamente.

El diagrama siguiente resume cómo se apoyan los grandes temas. La flecha significa «ayuda a entender a».

```mermaid
flowchart TD
  OBJ[Objetivos y horizonte] --> TIE[Dinero en el tiempo]
  TIE --> REN[Rentabilidad real y neta]
  REN --> RIE[Riesgo y liquidez]
  RIE --> ACT[Clases de activos]
  ACT --> DIV[Diversificación y correlación]
  DIV --> ASI[Asignación y simulación]
  ASI --> RET[Retiros y secuencia]
  RIE --> SEG[Seguros y deuda]
  ACT --> FRA[Fraudes y custodia]
  RET --> GOB[Gobernanza y plan]
  SEG --> GOB
  FRA --> GOB
  GOB --> SUC[Sucesión y revisión profesional]
```

Léelo de arriba abajo. Primero se fija qué se quiere y para cuándo. Después se aprende a mover dinero a lo largo del tiempo con interés, valor presente y tasas reales. Luego aparece el riesgo, que obliga a hablar de liquidez, deuda y seguros. Con ese equipaje se miran las clases de activos y se estudia cómo se combinan. Al final se simulan trayectorias, se piensa en retiros y se escribe una política con reglas, revisión profesional y sucesión.

La primera figura muestra por qué el tiempo es el protagonista del bloque. Compara mil unidades ficticias al cinco por ciento anual con interés simple y con interés compuesto, a los cero, cinco, diez, veinte y treinta años. A los diez años la diferencia es pequeña, 1.500 frente a 1.629. A los treinta ya es enorme, 2.500 frente a 4.322. Las barras naranjas crecen en línea recta y las azules se curvan hacia arriba.

![Barras que comparan mil unidades ficticias al cinco por ciento con interés simple y compuesto a lo largo de treinta años](../../assets/diagrams/B104/01-simple-frente-a-compuesto.svg)

La segunda figura enseña el riesgo de secuencia, una de las ideas más importantes del bloque. Una persona parte de 100.000 unidades ficticias y retira 5.000 cada año durante seis años. Los rendimientos anuales son los mismos en ambos casos, pero en un camino llegan en el orden favorable y en el otro en el orden inverso. El primero termina en 75.654 y el segundo en 62.095. El promedio de rendimientos es idéntico; lo que cambia es cuándo llegan las malas noticias. Si llegan al principio, hay que vender más participaciones para pagar los retiros, y esas ventas no se recuperan.

![Dos trayectorias de patrimonio con retiros anuales y los mismos rendimientos en orden distinto](../../assets/diagrams/B104/02-riesgo-de-secuencia.svg)

Estas dos imágenes son las dos caras del bloque. La primera dice que el tiempo trabaja a favor de quien deja que el crecimiento se componga. La segunda dice que el tiempo también trabaja en contra de quien necesita retirar justo cuando el mercado cae. Casi todas las clases son maneras de aprovechar la primera y protegerse de la segunda.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B104-C01 — Objetivos patrimoniales y horizonte temporal](B104-C01.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C02 — Interés simple y compuesto](B104-C02.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C03 — Valor presente y futuro de flujos](B104-C03.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C04 — Rentabilidad nominal, real y neta de costos](B104-C04.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C05 — Riesgo, volatilidad y pérdidas máximas](B104-C05.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C06 — Liquidez y reserva para contingencias](B104-C06.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C07 — Deuda, obligaciones y costo de oportunidad](B104-C07.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C08 — Renta fija, duración y riesgo crediticio](B104-C08.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C09 — Acciones y derechos económicos](B104-C09.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C10 — Fondos mutuos, ETF y costos](B104-C10.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C11 — Bienes raíces y concentración patrimonial](B104-C11.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C12 — Seguros y transferencia de riesgos](B104-C12.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C13 — Diversificación y correlación bajo crisis](B104-C13.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C14 — Asignación de activos como problema de investigación](B104-C14.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C15 — Simulación Monte Carlo de patrimonio](B104-C15.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C16 — Riesgo de secuencia y retiros periódicos](B104-C16.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C17 — Escenarios de inflación, deflación y devaluación](B104-C17.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C18 — Inversión empresarial y debida diligencia](B104-C18.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C19 — Política patrimonial, gobernanza y rebalanceo hipotético](B104-C19.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C20 — Plan patrimonial a 1, 5, 10 y 30 años](B104-C20.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C21 — Flujos de caja y anualidades](B104-C21.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C22 — Capitalización continua y tasas equivalentes](B104-C22.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C23 — Tasa interna de retorno y valor presente neto](B104-C23.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C24 — Tasa real y ecuación de Fisher](B104-C24.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C25 — Riesgo de mercado, crédito y liquidez](B104-C25.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C26 — Curva de rendimientos y convexidad](B104-C26.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C27 — Bonos indexados a inflación](B104-C27.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C28 — Renta variable y valoración fundamental introductoria](B104-C28.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C29 — Fondos y ETF: tracking error y estructura de costos](B104-C29.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C30 — Custodia y separación de activos](B104-C30.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C31 — Bienes raíces: liquidez, impuestos y mantenimiento](B104-C31.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C32 — Alternativos y activos ilíquidos](B104-C32.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C33 — Diversificación por factores y geografías](B104-C33.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C34 — Frontera de Markowitz y sus limitaciones](B104-C34.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C35 — Riesgo de estimación de correlaciones](B104-C35.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C36 — Simulación de shocks y pérdidas de cola](B104-C36.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C37 — Retiros sostenibles como hipótesis](B104-C37.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C38 — Longevidad y riesgo de secuencia](B104-C38.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C39 — Costos, impuestos y rentabilidad neta](B104-C39.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C40 — Inversiones empresariales y riesgo de concentración](B104-C40.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C41 — Fraudes de inversión y conflictos de interés](B104-C41.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C42 — Política de decisiones y revisión profesional](B104-C42.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
| [B104-C43 — Escenarios de sucesión y objetivos intergeneracionales](B104-C43.md) | 📝 ficha (por desarrollar) | B03, B18, B30, B34, B103 |
<!-- clases:fin -->

## Clase por clase

Cada descripción sigue el mismo guion: la pregunta que responde la clase, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas por desarrollar: aquí se explica lo que se estudia, no se afirma que la clase esté escrita ni revisada. Los ejemplos usan números ficticios y no son recomendaciones.

### B104-C01 — Objetivos patrimoniales y horizonte temporal

La pregunta es para qué se quiere el dinero y cuándo se necesitará. Sin respuesta, cualquier decisión es arbitraria. La idea central es que un objetivo se escribe con una cantidad, una fecha y una tolerancia al fallo: «necesitar 50.000 dentro de cinco años, sin poder aceptar perder más de una quinta parte». Un ejemplo ficticio: dinero para una vivienda en tres años y dinero para una jubilación en treinta no pueden tratarse igual, porque el primero no tiene tiempo para recuperarse de una caída. Lo que cuesta es separar deseos de necesidades y poner números a lo que solo era una sensación. Esta clase es la entrada al bloque. Todas las demás dependen de lo que aquí se escriba, y la clase de plan a cinco, diez y treinta años la retoma al final.

### B104-C02 — Interés simple y compuesto

La pregunta es cómo crece una cantidad cuando gana intereses. Con interés simple, el interés se calcula siempre sobre el capital inicial. Con interés compuesto, los intereses ganados se suman al capital y empiezan a ganar a su vez. La fórmula del compuesto es capital por uno más la tasa, elevado al número de períodos. Con 1.000 unidades al cinco por ciento anual, el simple da 1.500 a los diez años y el compuesto 1.628,89. Cuesta ver que la diferencia no es lineal: crece cada vez más rápido. También cuesta recordar que el mismo efecto actúa contra quien debe. Conecta con valor presente, con anualidades y con capitalización continua.

### B104-C03 — Valor presente y futuro de flujos

La pregunta es cuánto vale hoy un pago que llegará mañana, y cuánto valdrá mañana un pago de hoy. La idea central es que una unidad de dinero hoy vale más que una igual dentro de un año, porque hoy puede invertirse. El valor presente de un pago futuro se obtiene dividiendo entre uno más la tasa, elevado al plazo. Un pago de 1.000 dentro de dos años, con una tasa de descuento del cinco por ciento, vale hoy unos 907,03. Lo difícil es elegir la tasa: no hay una correcta, hay una que refleja el riesgo del pago. Se conecta hacia atrás con interés compuesto y hacia adelante con anualidades y valor presente neto.

### B104-C04 — Rentabilidad nominal, real y neta de costos

La pregunta es cuánto se ganó de verdad. Nominal es lo que dice el papel. Real es lo que queda después de descontar la subida de precios. Neta es lo que queda después de restar comisiones e impuestos. Un ejemplo con números inventados: una inversión que da ocho por ciento nominal cuando los precios suben cinco por ciento deja un rendimiento real de 2,86 por ciento, y no de tres. Cuesta aceptar que una diferencia aparentemente pequeña se acumule año tras año. La clase prepara la ecuación de Fisher y el estudio de costos. Es la lente con la que se mira cualquier cifra de rendimiento que aparezca después.

### B104-C05 — Riesgo, volatilidad y pérdidas máximas

La pregunta es qué significa que algo sea arriesgado. Hay dos respuestas complementarias. La volatilidad mide cuánto se dispersan los rendimientos alrededor de su promedio, normalmente con la desviación típica. La pérdida máxima, o caída desde el máximo, mide cuánto se perdió desde el punto más alto hasta el punto más bajo siguiente. Con rendimientos anuales de más diez, menos veinte, más quince, más cinco y menos diez por ciento, el capital termina en 0,956 de lo inicial y la peor caída fue de veinte por ciento. Cuesta separar la dispersión, que es simétrica, del dolor de perder, que no lo es. Conecta con variables aleatorias, con riesgos extremos y con diversificación.

### B104-C06 — Liquidez y reserva para contingencias

La pregunta es cuánto de lo que se tiene puede convertirse en dinero con rapidez y sin pérdida. La idea central es que un patrimonio grande puede tener un problema de caja pequeño: ser rico en activos y no poder pagar un imprevisto. La reserva para contingencias es una porción separada, en activos de bajo riesgo y fácil acceso, pensada para cubrir meses de gastos esenciales. Su tamaño no es universal; depende de la estabilidad de los ingresos y de las obligaciones de cada caso. Cuesta resistir la tentación de invertir esa reserva por rendir más. Se conecta con deuda, seguros y retiros, y es la primera defensa contra vender mal en el peor momento.

### B104-C07 — Deuda, obligaciones y costo de oportunidad

La pregunta es cuándo conviene pagar una deuda y cuándo no. Una deuda es un flujo negativo comprometido: se paga pase lo que pase. La idea central es comparar el costo de la deuda con lo que podría ganar ese mismo dinero en otro uso, que es el costo de oportunidad. Pagar un préstamo al ocho por ciento equivale a obtener un rendimiento seguro de ocho por ciento sobre ese dinero. Lo que cuesta es que el rendimiento de las inversiones es incierto y la deuda no. La clase conecta con tasa real, con anualidades y con liquidez, porque pagar de golpe una deuda puede dejar sin reserva.

### B104-C08 — Renta fija, duración y riesgo crediticio

La pregunta es qué se compra cuando se presta dinero a cambio de pagos pactados. Un bono promete cupones periódicos y la devolución del capital al final. Su precio sube cuando bajan las tasas del mercado y baja cuando suben. La duración mide cuánto se mueve el precio ante un cambio de la tasa. Un bono ficticio a tres años con cupón de cinco por ciento, cuando la tasa pasa de cinco a seis por ciento, baja de 100 a 97,33. Además existe el riesgo de crédito, el de que el emisor no pague. Cuesta entender que «fija» no significa «sin riesgo». Conecta con la curva de rendimientos y con los bonos indexados.

### B104-C09 — Acciones y derechos económicos

La pregunta es qué se posee cuando se tiene una acción. Se posee una porción de una empresa: derecho a una parte de sus ganancias y, según el caso, a votar. La idea central es que ese derecho es residual: se cobra después de pagar a los acreedores, por lo que el rendimiento es más incierto pero sin techo definido. Un ejemplo sin nombres: una empresa ficticia reparte parte de sus beneficios como dividendo y reinvierte el resto. Cuesta distinguir el precio de una acción de su valor, y la historia de la empresa de su futuro. Conecta con valoración fundamental, con fondos y con diversificación, porque una sola acción concentra riesgos que muchas acciones diluyen.

### B104-C10 — Fondos mutuos, ETF y costos

La pregunta es cómo se invierte en muchas cosas a la vez sin comprarlas una por una. Un fondo reúne dinero de muchas personas y lo invierte en conjunto. Un ETF es un tipo de fondo que se negocia como una acción. La idea central es que ambos ofrecen diversificación a cambio de un costo anual, y ese costo se descuenta sin que se vea en ninguna factura. Una diferencia de un punto porcentual al año, durante treinta años y a un rendimiento bruto de seis por ciento, convierte 10.000 en 57.435 en lugar de 43.219, es decir, una cuarta parte menos. Cuesta ver el costo porque es pequeño cada año. Conecta con tracking error y con costos e impuestos.

### B104-C11 — Bienes raíces y concentración patrimonial

La pregunta es qué cambia cuando una parte grande del patrimonio es un inmueble. La idea central es la concentración: un único activo, en un único lugar, con un único tipo de riesgo. Un inmueble da uso o renta, pero es difícil de dividir y lento de vender. Un caso ficticio: una persona cuyo patrimonio es en su mayor parte una casa tiene mucha riqueza y poca flexibilidad. Lo que cuesta es medir su rendimiento real, porque hay costos de mantención, de impuestos y de períodos sin arriendo. La clase conecta con liquidez, con diversificación y, más adelante, con la clase de bienes raíces que trata liquidez, impuestos y mantenimiento.

### B104-C12 — Seguros y transferencia de riesgos

La pregunta es qué riesgos conviene pagar a otro para que los asuma. Un seguro cambia una pérdida grande e incierta por un pago pequeño y seguro, la prima. La idea central es que tiene sentido asegurar lo que no podría soportarse, no lo que sí. Un ejemplo ficticio: asegurar una vivienda frente a un incendio, cuyo daño arruinaría el patrimonio, y no asegurar un electrodoméstico barato. Cuesta leer las exclusiones, los deducibles y los límites, que cambian de una póliza a otra y de un país a otro. Ninguna cobertura se presume universal. La clase conecta con utilidad y decisión, con riesgos extremos y con la reserva de contingencias.

### B104-C13 — Diversificación y correlación bajo crisis

La pregunta es por qué repartir ayuda, y cuándo deja de ayudar. Si dos activos no se mueven juntos, combinarlos baja el riesgo del conjunto sin bajar mucho el rendimiento esperado. Con dos activos de volatilidad veinte por ciento y pesos iguales, el conjunto tiene veinte por ciento si la correlación es uno, 14,1 por ciento si es cero y diez por ciento si es menos medio. El problema es que en las crisis las correlaciones suelen subir, y la protección se evapora cuando más se necesita. Cuesta aceptar que la diversificación es una ayuda, no un escudo. Conecta con Markowitz, con factores y con la estimación de correlaciones.

### B104-C14 — Asignación de activos como problema de investigación

La pregunta es qué proporción de cada tipo de activo conviene tener. Y la respuesta honesta es que no hay una fórmula cerrada. La asignación es un problema abierto que depende de los objetivos, del horizonte, de la tolerancia al riesgo y de supuestos inciertos sobre el futuro. Un ejercicio típico compara varias mezclas ficticias, por ejemplo sesenta y cuarenta, frente a escenarios distintos. Lo que cuesta es resistir la tentación de buscar «la mezcla óptima» como si existiera. La clase presenta la asignación como hipótesis que se prueba y se revisa. Conecta con simulación, con la frontera de Markowitz y con la política patrimonial.

### B104-C15 — Simulación Monte Carlo de patrimonio

La pregunta es cómo explorar muchos futuros posibles cuando la cuenta a mano es inabarcable. Se generan miles de trayectorias con rendimientos aleatorios, se aplican las reglas del plan y se observa la distribución de resultados. Con supuestos ficticios de rendimiento medio cinco por ciento, desviación doce por ciento y retiros de 4.000 al año sobre 100.000 durante treinta años, una simulación con semilla fija arrojó que en torno al trece por ciento de las trayectorias se agotaban. Cuesta recordar que el resultado es consecuencia de los supuestos, no una predicción. Conecta con variables aleatorias, con retiros y con simulación de shocks.

### B104-C16 — Riesgo de secuencia y retiros periódicos

La pregunta es por qué el orden de los rendimientos importa cuando se retira dinero. Mientras solo se acumula, el orden no cambia el resultado final, porque el producto de los factores es el mismo. Cuando se retira, sí cambia. Con seis rendimientos anuales ficticios y un retiro de 5.000 sobre 100.000, el orden favorable termina en 75.654 y el inverso en 62.095. Cuesta ver el mecanismo: vender barato en las primeras caídas deja menos capital para el rebote. Esta clase es la base de los retiros sostenibles y de la longevidad. Conecta con liquidez, porque una buena reserva evita vender en el mal momento.

### B104-C17 — Escenarios de inflación, deflación y devaluación

La pregunta es qué pasa con un patrimonio si cambian los precios o la moneda. La inflación reduce el poder de compra del dinero. La deflación lo aumenta, pero suele venir con deudas más pesadas. La devaluación abarata una moneda frente a otra y afecta a quien tiene deudas o ingresos en monedas distintas. Con cinco por ciento anual de inflación, el poder de compra de una cantidad quieta cae a un 78 por ciento en cinco años aproximadamente. Cuesta construir escenarios sin predecir. La clase trabaja con rangos, no con pronósticos. Conecta con tasa real, con bonos indexados y con deuda.

### B104-C18 — Inversión empresarial y debida diligencia

La pregunta es qué hay que comprobar antes de poner dinero en un negocio. Invertir en una empresa pequeña mezcla patrimonio y trabajo, y suele ser ilíquido y concentrado. La debida diligencia es el conjunto de verificaciones previas: quién es la contraparte, cómo se gana dinero, qué obligaciones existen, qué dice la documentación y quién la revisó. Un caso ficticio: un conocido propone entrar en su negocio con una promesa de retorno alto. Cuesta pedir pruebas a alguien de confianza. La clase conecta con fraudes, con concentración y con revisión profesional, y su regla de oro es que la prisa de la contraparte es una señal de alerta.

### B104-C19 — Política patrimonial, gobernanza y rebalanceo hipotético

La pregunta es quién decide, con qué reglas y cada cuánto. Una política patrimonial es un documento breve que fija objetivos, límites, procedimientos y responsables. El rebalanceo es devolver la mezcla a sus proporciones previstas cuando el mercado la desvió. Si una mezcla sesenta y cuarenta sube la parte de renta variable un veinte por ciento y la otra no se mueve, pasa a ser sesenta y cuatro por ciento y treinta y seis; hay que decidir de antemano si se corrige. Cuesta cumplir la regla justo cuando duele. La clase conecta con asignación, con sucesión y con la revisión profesional.

### B104-C20 — Plan patrimonial a 1, 5, 10 y 30 años

La pregunta es cómo se ve todo lo anterior en un solo documento por plazos. A un año importan la liquidez y las obligaciones inmediatas. A cinco, los proyectos de mediano plazo y la deuda. A diez, el crecimiento y el rebalanceo. A treinta, la longevidad, la inflación y la sucesión. Un ejemplo ficticio organiza una misma familia en cuatro cajones con reglas distintas para cada uno. Cuesta mantener la coherencia entre los cajones y revisar el plan cuando cambian las circunstancias. Esta clase cierra la fase de núcleo y reúne objetivos, tiempo, riesgo, liquidez y gobernanza en una estructura.

### B104-C21 — Flujos de caja y anualidades

La pregunta es cómo valorar una serie de pagos iguales a lo largo del tiempo. Una anualidad es una sucesión de pagos regulares. Su valor presente es el pago por uno menos uno más la tasa elevado a menos el número de períodos, todo dividido por la tasa. Con 500 al año durante diez años y una tasa del cuatro por ciento, el valor presente es 4.055,45. Un préstamo ficticio de 100.000 a diez años, con tasa mensual de uno por ciento, exige cuotas de 1.434,71, y se devuelven 172.165 en total. Cuesta ver la cuota como una mezcla de interés y capital. Conecta con deuda, con valor presente neto y con retiros.

### B104-C22 — Capitalización continua y tasas equivalentes

La pregunta es cómo comparar tasas que se capitalizan con distinta frecuencia. Una tasa nominal de seis por ciento capitalizada cada mes equivale a una efectiva anual de 6,168 por ciento. Y al revés, una efectiva de seis por ciento equivale a una nominal mensual de 5,841 por ciento. En el límite de capitalizar infinitas veces aparece el número e: con cinco por ciento continuo, la tasa efectiva es 5,127 por ciento. Cuesta mantener claro qué se compara con qué. La regla es llevar todo a una tasa efectiva anual antes de comparar. Conecta con interés compuesto y con funciones exponenciales de B03.

### B104-C23 — Tasa interna de retorno y valor presente neto

La pregunta es cómo decidir si un proyecto vale la pena cuando tiene pagos y cobros en fechas distintas. El valor presente neto suma los flujos descontados a una tasa elegida. La tasa interna de retorno es la tasa que lo hace cero. Con un desembolso de 1.000 y cobros de 300, 400 y 500 en los tres años siguientes, el valor presente neto es 17,63 al ocho por ciento y menos 21,04 al diez, y la tasa interna es 8,90 por ciento. Cuesta aceptar que ambas medidas pueden contradecirse al comparar proyectos de tamaños distintos. Conecta con anualidades, con inversión empresarial y con tasa real.

### B104-C24 — Tasa real y ecuación de Fisher

La pregunta es cómo se relacionan exactamente la tasa nominal, la inflación y la tasa real. La ecuación de Fisher dice que uno más la nominal es igual a uno más la real por uno más la inflación. Con ocho por ciento nominal y cinco de inflación, la real es 1,08 entre 1,05 menos uno, que da 2,857 por ciento. A tres años, 100 crecen a 125,97 nominales pero solo a 108,82 en poder de compra constante. La resta simple, tres por ciento, es una aproximación que falla cuando las tasas son altas. Cuesta recordar que la inflación futura es incierta. Conecta con la clase de rentabilidad real, con bonos indexados y con escenarios de inflación.

### B104-C25 — Riesgo de mercado, crédito y liquidez

La pregunta es qué tipos de riesgo distintos hay y cómo se distinguen. El riesgo de mercado es el de que los precios se muevan en contra. El de crédito es el de que la contraparte no pague. El de liquidez es el de no poder vender sin aceptar un precio muy inferior. Los tres pueden aparecer a la vez en una crisis, y se refuerzan entre sí. Un ejemplo ficticio: un activo cuyo precio baja un diez por ciento puede, además, no encontrar comprador. Cuesta no mezclar los tres en una sola palabra, «riesgo». Conecta con riesgos extremos de B30, con liquidez y con custodia.

### B104-C26 — Curva de rendimientos y convexidad

La pregunta es qué dice la relación entre plazo y tasa. La curva de rendimientos dibuja la tasa de bonos similares según su vencimiento. Normalmente es creciente, y a veces se invierte, lo que suele leerse con cautela como señal de expectativas, no como certeza. La convexidad corrige la duración: el precio de un bono no cambia en línea recta cuando cambia la tasa. En el bono ficticio de la clase de renta fija, la duración modificada es 2,72, así que una subida de un punto bajaría el precio un 2,72 por ciento aproximadamente; el cálculo exacto da 2,67. Cuesta aceptar esa pequeña diferencia como información. Conecta con renta fija y con inflación.

### B104-C27 — Bonos indexados a inflación

La pregunta es cómo se protege un bono contra la pérdida de poder de compra. Un bono indexado ajusta su capital, o sus pagos, según un índice de precios. Entonces su rendimiento real queda fijado de antemano, aunque el nominal no. La protección depende del índice elegido y de su definición, que varían según el país y no coinciden con la inflación que vive cada hogar. Un caso ficticio: dos personas con canastas de consumo distintas tienen inflaciones distintas aunque el índice sea el mismo. Cuesta entender que «indexado» no es «sin riesgo»: sigue habiendo riesgo de tasas y de crédito. Conecta con Fisher y con renta fija.

### B104-C28 — Renta variable y valoración fundamental introductoria

La pregunta es cuánto puede valer una empresa según lo que se espera que genere. La idea central es traer a valor presente los flujos futuros que corresponderían al propietario. Un modelo muy simple divide el pago esperado del próximo año entre la tasa de descuento menos la tasa de crecimiento, siempre que la primera supere a la segunda. Con un pago de 5, una tasa de ocho por ciento y un crecimiento de tres, el valor es 100. Cuesta ver que un pequeño cambio en los supuestos mueve mucho el resultado. Es un ejercicio de sensibilidad, no una receta. Conecta con acciones y con valor presente.

### B104-C29 — Fondos y ETF: tracking error y estructura de costos

La pregunta es cuánto se parece un fondo al índice que dice imitar. La diferencia entre ambos se llama error de seguimiento, o tracking error, y se mide con la desviación de la diferencia de rendimientos. Sus causas son costos, muestreo de los valores y desfases operativos. Además de la comisión anual existen costos de compra y venta y diferencias entre el precio de mercado y el valor de los activos del fondo. Cuesta leer el folleto, que está escrito para ser completo, no para ser claro. Conecta con la clase de fondos, con costos e impuestos y con custodia y separación de activos.

### B104-C30 — Custodia y separación de activos

La pregunta es dónde están los activos y de quién son. Quien guarda tus activos, el custodio, debería mantenerlos separados de los suyos, de modo que su quiebra no arrastre tu patrimonio. La idea central es saber qué estructura legal lo respalda y qué sucede si falla el intermediario. La respuesta depende de la jurisdicción, de la fecha y de la norma vigente, así que debe verificarse en la fuente primaria. Cuesta preguntar por algo que parece lejano hasta que deja de serlo. Conecta con fraudes, con B103 y con la política patrimonial. Es una pregunta de estructura, no de rendimiento.

### B104-C31 — Bienes raíces: liquidez, impuestos y mantenimiento

La pregunta es cuánto rinde realmente un inmueble. El rendimiento bruto es la renta anual dividida entre el precio. El neto resta mantención, vacíos, administración y tributos. Con una renta ficticia de 6.000 al año sobre un inmueble de 100.000, el bruto es seis por ciento, pero si los costos suman 2.000 el neto baja a cuatro. Además hay costos de comprar y vender, y plazos largos para hacerlo. Cuesta incluir los gastos que no llegan en forma de factura periódica. Los impuestos varían por jurisdicción y deben consultarse en la norma vigente. Conecta con concentración y con liquidez.

### B104-C32 — Alternativos y activos ilíquidos

La pregunta es qué se gana y qué se pierde con activos que no se negocian a diario. Algunos ejemplos son participaciones privadas, arte o bienes coleccionables. Pueden ofrecer rendimientos distintos de los del mercado, pero la valoración es escasa, las salidas son lentas y los costos son altos. Un precio que no se actualiza a diario puede parecer estable sin serlo: es una volatilidad escondida por falta de observación. Cuesta no confundir calma con seguridad. Conecta con liquidez, con diversificación y con fraudes, porque la opacidad es el terreno preferido de la información engañosa.

### B104-C33 — Diversificación por factores y geografías

La pregunta es si repartir entre muchos activos basta, o si hay que repartir entre causas de riesgo. Dos activos con nombres distintos pueden depender del mismo motor, por ejemplo el crecimiento económico o las tasas de interés. Un factor es una característica común, como el tamaño o la sensibilidad a las tasas. Repartir por geografías agrega otras fuentes de diferencia: monedas, regulaciones y ciclos. Lo que cuesta es medir cuánta diversificación real queda. Un conjunto de veinte activos que dependen del mismo factor sigue siendo una apuesta única. Conecta con correlación en crisis y con asignación.

### B104-C34 — Frontera de Markowitz y sus limitaciones

La pregunta es cómo elegir la mezcla que da el máximo rendimiento esperado para un riesgo dado. La frontera eficiente es el conjunto de mezclas que no pueden mejorarse en una dimensión sin empeorar la otra. Usa rendimientos esperados, volatilidades y correlaciones. El problema es que esos insumos son estimaciones, y pequeños cambios en ellos cambian mucho la mezcla recomendada. Es un instrumento elegante y frágil. Se estudia para entender su lógica y para no aplicarlo con ingenuidad. Cuesta aceptar que una frontera dibujada con datos pasados no es un mapa del futuro. Conecta con correlación, con asignación y con riesgo de estimación.

### B104-C35 — Riesgo de estimación de correlaciones

La pregunta es cuánta confianza merece un número de correlación calculado con pocos datos. Una correlación estimada con veinticuatro observaciones tiene un margen de error enorme. Además cambia con el tiempo y con el régimen del mercado. Cuesta aceptar que una cifra con tres decimales sea tan imprecisa. La idea de B35 sobre problemas inversos aparece aquí: con pocos datos, muchas correlaciones distintas son compatibles con lo observado. Una buena práctica es probar varias y mirar si la conclusión cambia. Conecta con diversificación bajo crisis, con Markowitz y con la simulación de shocks.

### B104-C36 — Simulación de shocks y pérdidas de cola

La pregunta es qué pasa con un patrimonio ante eventos raros pero graves. Una pérdida de cola es la que ocurre en el extremo de la distribución. La simulación de shocks aplica caídas bruscas y simultáneas a varios activos y mide el efecto sobre el conjunto. Un caso ficticio: una caída de treinta por ciento en renta variable combinada con una subida de las tasas de interés, que afecta también a los bonos. Cuesta imaginar combinaciones que nunca se han visto. Una pérdida de veinte por ciento exige una ganancia de veinticinco por ciento para recuperarse, y una de cincuenta, del cien por ciento. Conecta con B30, con simulación y con diversificación.

### B104-C37 — Retiros sostenibles como hipótesis

La pregunta es cuánto se puede retirar cada año sin agotar el patrimonio. No hay una respuesta única ni garantizada. Una regla del tipo «retirar un cierto porcentaje del capital inicial y ajustarlo por inflación» es una hipótesis que funcionó o no según el período histórico y los supuestos. Con rendimientos y retiros ficticios, una simulación puede mostrar la proporción de trayectorias que se agotan, como el trece por ciento ya mencionado. Cuesta aceptar que la tasa «segura» es una afirmación sobre el pasado, no una promesa. Conecta con riesgo de secuencia, con longevidad y con política patrimonial, que puede incluir reglas flexibles.

### B104-C38 — Longevidad y riesgo de secuencia

La pregunta es qué pasa si se vive más de lo previsto. Un plan que alcanza para veinticinco años y se necesita para treinta y cinco tiene un problema que no se resuelve con rentabilidad. La longevidad añade a la incertidumbre de los rendimientos la incertidumbre de la duración. Combinada con el riesgo de secuencia, agrava el efecto de las caídas tempranas. Cuesta pensar en horizontes tan largos con honestidad. Las respuestas posibles, que no son recomendaciones, incluyen reservas, flexibilidad en los gastos y ciertos productos de seguro que cada jurisdicción regula de modo distinto. Conecta con retiros sostenibles y con sucesión.

### B104-C39 — Costos, impuestos y rentabilidad neta

La pregunta es cuánto queda realmente después de comisiones y tributos. Con un rendimiento bruto de seis por ciento, un costo anual de un punto reduce el resultado a treinta años en una cuarta parte: 10.000 pasan a 43.219 en lugar de 57.435. Los impuestos añaden otra capa que depende por completo de la jurisdicción, de la fecha y del tipo de activo, y no se presumen universales. Cuesta comparar productos con estructuras de costo distintas. La regla de estudio es llevar todo a una rentabilidad neta comparable. Conecta con la rentabilidad real, con fondos y con bienes raíces. Para decisiones tributarias hay que recurrir a profesionales habilitados.

### B104-C40 — Inversiones empresariales y riesgo de concentración

La pregunta es qué ocurre cuando el patrimonio depende de una sola empresa. Quien ya trabaja en un negocio y además lo financia con sus ahorros tiene en una misma apuesta su ingreso y su capital. Si el negocio falla, falla todo a la vez. La idea central es que la concentración multiplica el riesgo sin multiplicar el rendimiento esperado. Un caso ficticio contrasta dos familias con el mismo capital, una con toda la riqueza en su empresa y otra con parte fuera de ella. Cuesta reconocer la lealtad al propio proyecto como un sesgo. Conecta con debida diligencia, con diversificación y con gobernanza.

### B104-C41 — Fraudes de inversión y conflictos de interés

La pregunta es cómo reconocer cuando la propuesta no es lo que parece. Los fraudes de inversión comparten rasgos: promesas de rendimiento alto y constante, urgencia, opacidad, presión social y dificultad para retirar el dinero. Un conflicto de interés aparece cuando quien aconseja gana más si eliges una opción que otra. No es lo mismo que un fraude, pero exige la misma prudencia. La clase enseña preguntas de verificación: quién custodia, quién regula, cómo se retira. Cuesta desconfiar de quien parece amable. Conecta con custodia, con alternativos y con la política de decisiones, y no entrega ningún procedimiento para eludir controles.

### B104-C42 — Política de decisiones y revisión profesional

La pregunta es cómo decidir bien cuando uno mismo es parte del problema. La idea central es escribir reglas antes de que haya presión: qué se hace si el mercado cae treinta por ciento, quién tiene que estar de acuerdo para un cambio grande, con qué frecuencia se revisa. Y saber cuándo pedir ayuda profesional: abogados, contadores, asesores financieros habilitados. Esta guía no sustituye a ninguno. Cuesta aceptar que una regla incómoda sea mejor que una decisión improvisada. Conecta con gobernanza, con utilidad y decisión de B34 y con todo lo anterior, porque esta clase es el filtro final de cada decisión del bloque.

### B104-C43 — Escenarios de sucesión y objetivos intergeneracionales

La pregunta es qué pasa con el patrimonio cuando la persona que lo gestiona ya no puede hacerlo. Incluye cuestiones de herencia, representación, información a la familia y valores compartidos. La idea central es que la sucesión se planifica, no se improvisa, y que lo más valioso a veces no es el capital, sino el conocimiento de cómo se decide. Las reglas jurídicas varían por país y por fecha y requieren profesionales habilitados. Cuesta hablar de ello en familia. La clase cierra el bloque conectando con el plan a treinta años, con la longevidad y con la política patrimonial, y deja como tarea escribir un breve documento de escenarios.

## Conceptos clave paso a paso

Unas pocas ideas sostienen las cuarenta y tres clases. Si las tienes firmes, cada clase nueva es una variación sobre ellas.

### El dinero tiene fecha

Una unidad de dinero sin fecha no significa nada. Cien hoy, cien dentro de un año y cien dentro de diez son tres cantidades distintas. La razón es que el dinero de hoy puede prestarse o invertirse, y el de mañana todavía no existe. Por eso casi toda la matemática financiera consiste en mover cantidades de una fecha a otra con una tasa. Hacia el futuro se multiplica por uno más la tasa, elevado al número de períodos. Hacia el presente se divide por esa misma cantidad.

Una analogía: es como convertir monedas. Para sumar euros y dólares primero se llevan a la misma moneda. Para sumar pagos de fechas distintas primero se llevan a la misma fecha. El límite de la analogía es que el tipo de cambio de una moneda a otra se observa, mientras que la tasa que mueve el dinero en el tiempo se elige o se estima, y de esa elección depende el resultado.

### Tasa nominal, real y neta

Hay tres lecturas de una misma ganancia. La nominal es la que se anuncia. La real descuenta la subida de precios. La neta descuenta costos e impuestos. Ninguna es «la verdadera»; responden a preguntas distintas. La nominal responde a cuánto dinero tendré. La real, a cuánto podré comprar con él. La neta, a cuánto me quedará de verdad.

El método es fijar siempre qué pregunta se está haciendo y calcular la tasa que corresponde. Con la ecuación de Fisher, la tasa real se obtiene dividiendo uno más la nominal entre uno más la inflación y restando uno. Quien compara una cifra nominal bruta de un producto con una cifra real neta de otro está comparando peras con manzanas.

### Riesgo no es solo volatilidad

La volatilidad mide cuánto se mueve un valor. Es útil porque es fácil de calcular, pero no capta todo. Una pérdida permanente, como la quiebra de un emisor, no se parece en nada a una caída que luego se recupera, aunque ambas muevan el precio. Tampoco captura la iliquidez, ni el riesgo de que las reglas cambien, ni el de no poder esperar.

Por eso se usan varias medidas a la vez: dispersión, caída máxima desde el máximo, probabilidad de no alcanzar el objetivo y pérdida en un escenario extremo. Ninguna basta por sí sola. La pregunta práctica más útil suele ser otra: ¿qué es lo peor que podría pasar y podría seguir adelante después?

### Promedio aritmético y promedio geométrico

Si un valor sube cincuenta por ciento y luego baja cincuenta por ciento, el promedio aritmético de los rendimientos es cero, pero el capital terminó en 0,75 del inicial. Se multiplican los factores uno coma cinco y cero coma cinco. El promedio que describe lo que de verdad le pasó al capital es el geométrico, que en este caso es menos 13,4 por ciento por período.

La diferencia crece con la volatilidad. Dos inversiones con el mismo promedio aritmético pero distinta dispersión terminan en lugares diferentes, y la más volátil termina peor. Esto se suele llamar «arrastre de la volatilidad», y es una de las razones por las que reducir el riesgo, aunque sea a costa de algo de rendimiento esperado, puede dejar más capital al final.

### Asimetría de las pérdidas

Perder un diez por ciento exige ganar once coma uno para volver al punto de partida. Perder veinte exige veinticinco. Perder cincuenta exige cien. La razón es que el porcentaje se calcula sobre una base más pequeña. No hay nada misterioso: es el cálculo de porcentajes sucesivos de B01 aplicado al patrimonio.

Esta asimetría explica por qué la preservación y el crecimiento no son lo mismo y por qué un patrimonio sobrevenido pone tanto énfasis en la primera. Evitar una gran pérdida vale más que lograr una buena ganancia equivalente, y ese es un argumento matemático, no una postura temperamental.

### Diversificación: lo que hace y lo que no hace

Combinar activos con rendimientos que no van exactamente a la par reduce la dispersión del conjunto. La reducción depende de la correlación, un número entre menos uno y uno que mide cuánto se mueven juntos dos activos. Con correlación uno no se gana nada. Con correlación menor se gana algo. Con correlación negativa se gana mucho.

Lo que la diversificación no hace es proteger de un riesgo que afecta a todos los activos a la vez, como una crisis sistémica, ni garantizar que las correlaciones de ayer sean las de mañana. La regla práctica es tratarla como una ayuda probable y no como una garantía.

### Escenarios en lugar de pronósticos

Nadie sabe cuánto rendirá un activo, cuánto subirán los precios o cuánto vivirá una persona. Lo que se puede hacer es construir escenarios coherentes y ver qué pasa en cada uno. Un escenario no es una predicción: es una pregunta del tipo «¿y si ocurre esto?». Con varios escenarios se averigua si el plan sobrevive a un rango razonable de futuros o solo funciona en uno.

La simulación Monte Carlo es la versión mecanizada de esta idea. Genera miles de trayectorias y resume. Es una herramienta potente, con una limitación seria: solo explora los futuros que sus supuestos permiten. Si el supuesto de partida es optimista, la simulación lo es también, solo que con aspecto de rigor.

### Gobernanza: decidir antes de tener miedo

Un patrimonio pasa por momentos en que la emoción empuja a decidir mal: euforia cuando todo sube, pánico cuando todo cae. La gobernanza es el conjunto de reglas que se escriben en frío para usarlas en caliente. Incluye quién decide, qué límites existen, cada cuánto se revisa y cuándo se llama a un profesional.

No elimina los errores, pero los acota. Es el equivalente a un plan de evacuación: nadie lo escribe con ganas, pero todos agradecen que exista cuando suena la alarma.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Son casos ficticios con fines didácticos y no sugieren ninguna decisión. Sigue cada paso con lápiz y compara al final.

### Ejemplo 1: el tiempo y el interés compuesto

Una persona ficticia coloca 1.000 unidades a un cinco por ciento anual. Con interés simple, cada año gana 50, así que a los diez años tiene 1.000 más 10 por 50, es decir, 1.500. Con interés compuesto, multiplica cada año por 1,05: a los diez años tiene 1.000 por 1,05 elevado a 10, que es 1.628,89. La diferencia es de 128,89.

A los treinta años la distancia es mucho mayor: 2.500 con simple y 4.321,94 con compuesto. Una regla útil es la del setenta y dos: dividir 72 entre la tasa en porcentaje da, de forma aproximada, los años para duplicar. Con cinco por ciento, 72 entre 5 es 14,4. El valor exacto es 14,21 años. La regla es una aproximación cómoda, no una ley.

```python
import math
print(1000*(1+0.05*10), round(1000*1.05**10, 2), round(1000*1.05**30, 2))
print(72/5, round(math.log(2)/math.log(1.05), 2))
```

### Ejemplo 2: tasa real con la ecuación de Fisher

Una inversión ficticia rinde ocho por ciento nominal en un año en que los precios suben cinco por ciento. La resta simple sugiere tres por ciento real. La ecuación de Fisher da 1,08 dividido entre 1,05, que es 1,028571, de modo que la tasa real es 2,857 por ciento. La diferencia parece pequeña, pero es de casi cinco por ciento del resultado en un solo año.

Con el paso de los años se acumula. En tres años, 100 unidades pasan a 125,97 en términos nominales, porque 1,08 al cubo es 1,2597. Pero en poder de compra constante solo son 108,82, porque la tasa real al cubo es 1,0882. Dos tercios de lo que parecía ganancia desaparecieron en el costo de vida. Comprobación: el cociente de 125,97 entre 1,05 al cubo es 108,82.

```python
print(round(1.08/1.05-1, 6), round(100*1.08**3, 2), round(100*(1.08/1.05)**3, 2))
```

### Ejemplo 3: valor presente neto y tasa interna de retorno

Un proyecto ficticio exige pagar 1.000 hoy y devuelve 300 al final del primer año, 400 al del segundo y 500 al del tercero. Con una tasa de descuento del ocho por ciento, se descuenta cada cobro: 300 entre 1,08, 400 entre 1,08 al cuadrado y 500 entre 1,08 al cubo. La suma menos 1.000 da un valor presente neto de 17,63. Es positivo, así que a esa tasa el proyecto aporta valor.

Al diez por ciento el valor presente neto es menos 21,04. La tasa interna de retorno es la que lo vuelve cero, y por interpolación y comprobación resulta 8,896 por ciento. Esto significa que si la tasa exigida al proyecto fuera menor que ese número, convendría aceptarlo, y si fuera mayor, rechazarlo. La conclusión depende de la tasa exigida, y esa es una elección que hay que justificar.

```python
cf=[-1000,300,400,500]
npv=lambda r: sum(c/(1+r)**t for t,c in enumerate(cf))
print(round(npv(0.08),2), round(npv(0.10),2), round(npv(0.08896),2))
```

### Ejemplo 4: el costo de un punto porcentual

Dos fondos ficticios obtienen el mismo rendimiento bruto de seis por ciento anual. El primero cobra un uno por ciento anual y el segundo no cobra nada, caso extremo pero útil para aislar el efecto. Con 10.000 unidades y treinta años, el que no cobra termina en 10.000 por 1,06 elevado a 30, o sea 57.434,91. El que cobra termina en 10.000 por 1,05 elevado a 30, o sea 43.219,42.

La diferencia es de 14.215,49, y el segundo resultado equivale al 75,2 por ciento del primero. Cada año el costo parece insignificante, y después de treinta se ha llevado una cuarta parte del resultado. Moraleja: los costos pequeños y constantes son un enemigo silencioso, y comparar productos exige expresar todo en rentabilidad neta.

```python
a=10000*1.06**30; b=10000*1.05**30
print(round(a,2), round(b,2), round(a-b,2), round(b/a,4))
```

### Ejemplo 5: riesgo de secuencia con retiros

Se parte de 100.000 unidades y se retiran 5.000 al final de cada año. Los rendimientos anuales ficticios son más 20, más 10, más 5, 0, menos 10 y menos 20 por ciento. En ese orden, los saldos son 115.000, 121.500, 122.575, 117.575, 100.818 y 75.654. En el orden inverso, los saldos son 75.000, 62.500, 57.500, 55.375, 55.913 y 62.095.

El producto de los factores es el mismo en ambos casos, 0,9979, así que sin retiros ambos terminarían igual. Con retiros, la diferencia es de 13.559. Explicación: en el orden inverso, las pérdidas llegan cuando el capital es mayor y los retiros obligan a vender activos baratos, que ya no participan en la recuperación. Es la idea de la segunda figura del bloque.

```python
g=[0.20,0.10,0.05,0.0,-0.10,-0.20]
def f(r):
    v=100000
    for x in r: v=v*(1+x)-5000
    return round(v)
print(f(g), f(g[::-1]))
```

### Ejemplo 6: una simulación con supuestos explícitos

Se simulan diez mil trayectorias de treinta años. El patrimonio inicial es 100.000 unidades ficticias, el retiro es 4.000 al año, y el rendimiento anual se toma de una distribución normal con media cinco por ciento y desviación doce por ciento. Con la semilla 42, el 13,41 por ciento de las trayectorias se agotan antes de los treinta años. La mediana del saldo final es 113.233 y en el decil más bajo el saldo es cero.

Lo importante es lo que no dice. No dice que la probabilidad real de agotarse sea 13,41 por ciento. Dice que, con esos supuestos, esa proporción de trayectorias simuladas lo hace. Si se cambia la media, la desviación o la forma de la distribución, el número cambia. Además la distribución normal subestima las caídas muy grandes. Un uso razonable es repetir el cálculo con varios supuestos y ver si la conclusión cualitativa se mantiene.

```python
import random
random.seed(42)
N=10000; fallos=0; fin=[]
for _ in range(N):
    v=100000
    for _ in range(30):
        v=v*(1+random.gauss(0.05,0.12))-4000
        if v<=0: v=0; break
    fin.append(v); fallos+= v<=0
fin.sort()
print(fallos/N, round(fin[N//2]))
```

### Ejemplo 7: cuota de un préstamo y qué se paga en total

Un préstamo ficticio de 100.000 se devuelve en 120 cuotas mensuales iguales con tasa mensual de uno por ciento. La cuota se calcula con la fórmula de la anualidad: capital por la tasa, dividido entre uno menos uno más la tasa elevado a menos el número de cuotas. Resulta 1.434,71. En total se pagan 120 cuotas, es decir, 172.165,14, de los cuales 72.165,14 son intereses.

La lectura útil es que los intereses son más del setenta por ciento del capital prestado. Si se tiene la posibilidad de pagar antes, el ahorro de intereses es el rendimiento seguro de la decisión, y debe compararse con lo que daría otro uso del dinero, sin olvidar la reserva de liquidez. Cualquier condición real de un préstamo, como comisiones o penalizaciones por pago anticipado, depende del contrato y de la norma vigente.

```python
r=0.01; n=120; L=100000
c=L*r/(1-(1+r)**-n)
print(round(c,2), round(c*n,2), round(c*n-L,2))
```

## Errores frecuentes y malentendidos

Estos son los tropiezos que más se repiten. Reconocerlos con antelación es la mejor vacuna.

El primero es mezclar períodos. Usar una tasa anual con plazos en meses, o una mensual con plazos en años, da resultados absurdos. El remedio es escribir al lado de cada tasa su período y convertir antes de calcular.

El segundo es confundir promedio con trayectoria. Un rendimiento medio de cinco por ciento no significa que el capital haya crecido cinco por ciento cada año, ni que vaya a hacerlo. Lo que cuenta es la secuencia de factores y su producto.

El tercero es restar en vez de dividir al calcular la tasa real. Ocho menos cinco da tres, pero la tasa real es 2,86. La diferencia es pequeña con tasas bajas y grande con tasas altas, que es justo cuando más importa.

El cuarto es olvidar los costos pequeños. Un uno por ciento anual suena a nada. Durante treinta años se come un cuarto del resultado. Si un producto no muestra su costo total con claridad, esa opacidad es información.

El quinto es creer que diversificar es tener muchos activos. Veinte activos que dependen de lo mismo son uno solo. La diversificación se mide por la variedad de causas de riesgo, no por el número de nombres.

El sexto es suponer que las correlaciones son estables. En las crisis suben. Un cálculo hecho con datos de épocas tranquilas puede subestimar el riesgo justo cuando se vuelve peligroso.

El séptimo es tratar el resultado de una simulación como un pronóstico. La simulación devuelve las consecuencias de unos supuestos. Si los supuestos están mal, el resultado es una mentira con decimales.

El octavo es confundir «fija» con «segura». Un bono de renta fija tiene un flujo de pagos pactado, pero su precio sube y baja, y el emisor puede no pagar. Lo fijo es el calendario, no el resultado.

El noveno es olvidar la liquidez. Un patrimonio puede ser grande y no servir para pagar una factura urgente. Quien se queda sin caja se ve obligado a vender en el peor momento, y eso convierte una caída temporal en una pérdida real.

El décimo es ignorar el riesgo de concentración. Tener la mayor parte del patrimonio en un negocio, un inmueble o una sola empresa significa que un único evento puede cambiarlo todo. La lealtad o la comodidad no son argumentos de riesgo.

El undécimo es dejarse llevar por la urgencia. Las propuestas que exigen decidir hoy, que prometen rendimientos altos y constantes o que no permiten verificar quién custodia el dinero merecen más preguntas, no menos.

El duodécimo es dar por universal lo que depende de la jurisdicción. Impuestos, coberturas de seguros, garantías de depósitos y reglas de herencia cambian de un país a otro y de un año a otro. Lo que leas aquí, o en cualquier otra parte, debe verificarse en la norma vigente.

Un último malentendido: creer que este tipo de estudio sustituye al consejo profesional. Este bloque ayuda a hacer mejores preguntas y a entender las respuestas. No analiza tu caso, no conoce tus circunstancias y no tiene responsabilidad profesional sobre nada.

## Glosario bilingüe

- **Patrimonio / net worth o wealth**: conjunto de bienes y derechos, menos las deudas.
- **Horizonte temporal / time horizon**: plazo en que se necesitará el dinero.
- **Interés simple / simple interest**: interés calculado siempre sobre el capital inicial.
- **Interés compuesto / compound interest**: interés que se suma al capital y genera nuevos intereses.
- **Valor presente / present value**: valor hoy de un pago futuro.
- **Valor futuro / future value**: valor en una fecha futura de una cantidad de hoy.
- **Tasa de descuento / discount rate**: tasa usada para traer flujos futuros al presente.
- **Rentabilidad nominal / nominal return**: rendimiento sin descontar la inflación.
- **Rentabilidad real / real return**: rendimiento descontada la inflación.
- **Rentabilidad neta / net return**: rendimiento después de costos e impuestos.
- **Ecuación de Fisher / Fisher equation**: relación entre tasa nominal, real e inflación.
- **Volatilidad / volatility**: dispersión de los rendimientos, normalmente la desviación típica.
- **Caída máxima / maximum drawdown**: mayor pérdida desde un máximo hasta el mínimo siguiente.
- **Liquidez / liquidity**: facilidad para convertir un activo en dinero sin pérdida relevante.
- **Reserva para contingencias / emergency fund**: dinero de fácil acceso para imprevistos.
- **Costo de oportunidad / opportunity cost**: lo que se deja de ganar al elegir una opción.
- **Bono / bond**: título de deuda con pagos pactados.
- **Cupón / coupon**: pago periódico de interés de un bono.
- **Duración / duration**: sensibilidad aproximada del precio de un bono a un cambio de tasas.
- **Convexidad / convexity**: curvatura de la relación entre precio y tasa.
- **Riesgo de crédito / credit risk**: riesgo de que la contraparte no pague.
- **Acción / share o stock**: participación en la propiedad de una empresa.
- **Fondo mutuo / mutual fund**: vehículo que reúne dinero de varios inversores.
- **ETF / exchange-traded fund**: fondo que se negocia en bolsa como una acción.
- **Error de seguimiento / tracking error**: desviación entre un fondo y su referencia.
- **Prima de seguro / insurance premium**: pago por transferir un riesgo.
- **Diversificación / diversification**: reparto del riesgo entre fuentes poco relacionadas.
- **Correlación / correlation**: medida de cuánto se mueven juntas dos variables.
- **Frontera eficiente / efficient frontier**: conjunto de mezclas con máximo rendimiento esperado por nivel de riesgo.
- **Simulación Monte Carlo / Monte Carlo simulation**: método que genera muchas trayectorias aleatorias.
- **Riesgo de secuencia / sequence risk**: efecto del orden de los rendimientos cuando hay retiros.
- **Anualidad / annuity**: serie de pagos regulares.
- **Valor presente neto / net present value**: suma de flujos descontados, incluida la inversión inicial.
- **Tasa interna de retorno / internal rate of return**: tasa que anula el valor presente neto.
- **Custodia / custody**: guarda de activos por un tercero.
- **Rebalanceo / rebalancing**: devolver una cartera a sus proporciones objetivo.
- **Debida diligencia / due diligence**: verificación previa de una operación.
- **Longevidad / longevity**: duración de la vida, que condiciona el plazo de un plan.
- **Gobernanza / governance**: reglas y responsables de las decisiones.

## Al terminar podrás

Al cerrar el bloque estarás en condiciones de hacer lo siguiente. Cada punto se comprueba con los ejemplos y con la autoevaluación.

Podrás escribir un objetivo patrimonial con cantidad, fecha y tolerancia a la pérdida, y distinguir entre lo que se necesita pronto y lo que puede esperar. Podrás mover cantidades en el tiempo con interés simple y compuesto, calcular valores presentes y futuros, y comparar tasas con distinta capitalización llevándolas a una efectiva anual.

Podrás distinguir rentabilidad nominal, real y neta, aplicar la ecuación de Fisher y medir cuánto se llevan los costos en un horizonte largo. Podrás describir un riesgo con volatilidad, caída máxima y escenario extremo, y explicar por qué no son lo mismo. Podrás reconocer qué hay detrás de un bono, de una acción, de un fondo y de un inmueble, y qué riesgos tiene cada uno.

Podrás calcular una cuota, un valor presente neto y una tasa interna, y saber cuándo ambas medidas pueden contradecirse. Podrás explicar por qué la diversificación ayuda y por qué falla en las crisis, y por qué la frontera de Markowitz es útil y frágil a la vez.

Podrás armar una simulación sencilla, interpretarla sin convertirla en una predicción y explicar el riesgo de secuencia con un ejemplo numérico. Podrás reconocer señales de fraude y de conflicto de interés, formular preguntas de verificación y escribir una política de decisiones con reglas previas. Y, sobre todo, sabrás cuándo detenerte y acudir a un profesional habilitado.

## El hilo entre las clases

El bloque se entiende mejor como una historia que como una lista. Empieza con una pregunta personal: qué se quiere y para cuándo. De ahí nace la necesidad de mover dinero en el tiempo, y por eso vienen el interés compuesto y el valor presente. Con ellos se puede decir cuánto vale algo futuro y cuánto costará una deuda.

Una vez que se sabe mover dinero en el tiempo, hay que decir cuánto se ganó de verdad, y aparecen la rentabilidad real y la neta. Esa ganancia es incierta, y entonces se necesita un lenguaje del riesgo. De ahí salen la volatilidad, las caídas máximas, la liquidez y los seguros. Con ese lenguaje se miran los activos uno por uno: renta fija, acciones, fondos, bienes raíces.

Mirados uno por uno, los activos plantean otra pregunta: qué pasa si se combinan. Aparecen la diversificación, la correlación, la asignación y, luego, la simulación, que permite explorar futuros que la cuenta a mano no alcanza. Con retiros periódicos, el orden de los rendimientos se vuelve decisivo, y de ahí se pasa al riesgo de secuencia, la longevidad y los retiros sostenibles.

La segunda fase afina cada tramo. Las anualidades afinan el valor presente. Las tasas equivalentes y la capitalización continua afinan el interés compuesto. La ecuación de Fisher afina la tasa real. La curva de rendimientos y la convexidad afinan la renta fija. Markowitz, las correlaciones y las colas afinan la diversificación. Los costos, los impuestos y los fraudes afinan la rentabilidad neta.

Finalmente, todo desemboca en reglas. Una política patrimonial, una revisión profesional y un plan de sucesión convierten lo aprendido en hábitos compartidos. Si miras el mapa, verás que la gobernanza recibe flechas de casi todos los temas. Eso es deliberado: una buena decisión técnica que nadie sabe cómo se tomó se pierde con facilidad.

## Debates abiertos y límites

Aquí hay más preguntas abiertas que respuestas cerradas, y conviene decirlo con claridad. La primera es cuánto se puede confiar en los rendimientos históricos. Sirven para ilustrar órdenes de magnitud y para probar planes, pero no garantizan nada sobre el futuro. Quien los toma como promesa confunde descripción con predicción.

La segunda es el valor de la diversificación en las crisis. Hay evidencia de que las correlaciones suben cuando el mercado cae, y también hay discusión sobre cuánto y con qué frecuencia. Un estudio concreto debe consultarse en su fuente; en este documento no se afirman cifras empíricas.

La tercera es la existencia de una asignación «óptima». La frontera de Markowitz es un marco elegante, pero sus resultados dependen de estimaciones muy inciertas, y en la práctica se prueba con muchas alternativas. Hay quienes prefieren reglas simples por robustez, y quienes prefieren modelos más finos. No hay un veredicto único.

La cuarta es la idea de retiro «seguro». Las reglas de retiro se calibran con ciertos períodos históricos y ciertos supuestos de rendimiento, de inflación y de duración de la vida. Cualquier porcentaje presentado como seguro debe leerse como hipótesis que funcionó en algunos casos y puede no hacerlo en otros.

La quinta es el límite de la matemática. Los modelos no ven un cambio de reglas, una crisis política, una fuga de información o una decisión errónea de un tercero. La matemática ayuda a pensar, no a eliminar la incertidumbre. Y la inteligencia artificial o la computación cuántica no predicen cómo se comportará el mercado ni ningún otro fenómeno genuinamente aleatorio.

Por último, un límite práctico y ético. Este bloque no ofrece asesoría financiera, tributaria ni jurídica, no recomienda productos ni carteras, y no explica cómo eludir controles o normas. Los casos son ficticios. Toda tasa, cobertura, impuesto o regla de herencia depende de la jurisdicción, de la fecha y del texto vigente y debe verificarse en la fuente primaria. Ante una decisión real, corresponde acudir a profesionales habilitados.

## Cómo estudiar el bloque

Sigue la secuencia del mapa. Las clases de la segunda fase dan por sabidas las de la primera. Una buena rutina por clase tiene cinco pasos.

Primero, lee la descripción y escribe con tus palabras qué pregunta responde. Segundo, resuelve a mano un ejemplo con números pequeños antes de usar el código. Tercero, escribe el supuesto más frágil del ejemplo, es decir, el que más cambiaría el resultado si fuera falso. Cuarto, repite el cálculo con otro supuesto y compara. Quinto, contesta las preguntas de la autoevaluación sin mirar las respuestas.

Reparte el esfuerzo con criterio. Las primeras clases, de interés compuesto, valor presente y tasa real, son las que más se reutilizan: merecen tiempo de comprensión, no de memoria. Las clases sobre activos conviene estudiarlas con una pregunta fija: ¿qué prometen, qué pueden fallar y qué costos tienen?

Para las simulaciones, cambia una cosa cada vez. Si modificas a la vez la media, la dispersión y el retiro, no sabrás qué produjo el cambio. Anota cada variación en una tabla pequeña. Y fija siempre la semilla del generador aleatorio para poder reproducir lo que viste.

Lleva un cuaderno de supuestos y de errores. Anota cada tasa que uses, de dónde sale y qué pasaría si fuera distinta. Anota también cada error que cometas y cómo lo detectaste. Ese cuaderno vale más que una hoja de fórmulas, porque entrena la humildad que este bloque pide.

Y recuerda la regla de los tres hábitos: escribir el período de cada tasa, preguntar qué tasa es y desconfiar de los promedios hasta ver la trayectoria. Estudiar poco y a menudo rinde más que estudiar mucho una vez. Si algo te genera ansiedad de decidir, detente: estudiar no es actuar.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan todas estas condiciones. Has estudiado las cuarenta y tres clases en su secuencia, con los cálculos hechos a mano. Has respondido la autoevaluación del bloque y sabes explicar cada respuesta, no solo repetirla. Y puedes resolver sin ayuda los siete ejemplos guiados de este documento y justificar cada paso.

Como prueba final, intenta lo siguiente sin mirar. Calcula un valor futuro con interés compuesto. Convierte una tasa nominal en real con la ecuación de Fisher. Calcula un valor presente neto y explica qué dice. Muestra con números que el orden de los rendimientos importa cuando hay retiros. Explica por qué veinte activos pueden ser una sola apuesta. Y escribe cinco reglas de una política de decisiones, con quién las aplica y cuándo se revisan.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las cuarenta y tres son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente. Tampoco sustituye a la revisión de profesionales habilitados para decisiones reales.

## Referencias

- Brealey, R. A., Myers, S. C. y Allen, F., *Principles of Corporate Finance*: manual clásico de valor presente, valor presente neto, riesgo y diversificación. Consulta en línea no verificada de la edición vigente.
- Markowitz, H., «Portfolio Selection», *The Journal of Finance*, 1952: artículo fundacional sobre la combinación de activos según media y varianza. Consulta en línea no verificada.
- Bodie, Z., Kane, A. y Marcus, A. J., *Investments*: texto general sobre renta fija, acciones, fondos y asignación de activos. Consulta en línea no verificada de la edición vigente.
- Fisher, I., *The Theory of Interest*: obra clásica donde se desarrolla la relación entre tasa nominal, real e inflación. Consulta en línea no verificada.
- Documentación oficial de Python sobre los módulos `random` y `math`, usados en las simulaciones de este documento. Consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B103 Banca nacional, internacional y gestión financiera](../B103/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B105 Monedas digitales, criptoactivos y custodia tecnológica →](../B105/README.md)**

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
