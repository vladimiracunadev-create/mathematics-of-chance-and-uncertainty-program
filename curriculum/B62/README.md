<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 62 — Economía de plataformas

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 206 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-206-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B61 Matemática de operadores](../B61/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B63 Gestión de riesgo institucional →](../B63/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 62 — Economía de plataformas](../../assets/diagramas/bloques/B62.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia una plataforma como lo que es: un negocio con cuentas. Hasta ahora el programa ha mirado el motor matemático de un servicio de juego o de entretenimiento. Ahora damos un paso atrás y preguntamos qué cuesta mantenerlo, de dónde sale el dinero, quién lo paga y quién soporta los daños que nadie factura.

La idea es sencilla. Una plataforma no es solo un algoritmo que reparte resultados. Es una empresa con servidores, personal, contratos, auditorías y obligaciones. Tiene ingresos, y también costos. Algunos costos no dependen de cuánta gente la use. Otros crecen con cada usuario. Y hay costos que no aparecen en ninguna factura de la empresa, porque los paga otra persona: una familia, un sistema de salud, una comunidad.

El bloque recorre esas piezas en un orden natural. Empieza por los costos fijos y los variables, que son el esqueleto de cualquier modelo de negocio. Sigue con los ingresos y los impuestos, que son lo que entra y lo que se debe entregar. Después llega la parte más conceptual: las externalidades, las redes, la competencia y los incentivos. Al final se bajan esas ideas a la práctica con el costo de infraestructura, de cumplimiento y de certificación, con las economías de escala, con la dependencia de proveedores y con las métricas de impacto.

Es un bloque de **análisis**, no de predicción ni de recomendación. No te dirá cuánto gana una plataforma real, porque no usamos cifras de empresas reales. Usaremos números ficticios, sencillos y comprobados con código, para que veas cómo se razona. Tampoco es un manual para montar un negocio, ni una guía para esquivar controles. Es una forma de leer un modelo económico con criterio.

Hay una razón más profunda para estudiarlo. Cuando un modelo matemático es bueno, es fácil creer que el negocio que lo usa también lo es. No siempre es así. Un motor impecable puede sostener una empresa que pierde dinero, que depende de un solo proveedor o que traslada sus costos a terceros. Aprender a ver esas grietas es parte de pensar con honestidad sobre la incertidumbre.

Una advertencia sobre el estado del trabajo. El temario de las veintitrés clases está revisado, pero todas son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía de estudio que explica con calma qué se estudia, por qué y cómo. No es una clase terminada ni revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

El bloque tiene dos prerrequisitos: [B50 — Economía de casinos](../B50/README.md) y [B61 — Matemática de operadores](../B61/README.md). Los dos explican su posición.

De B50 llega el vocabulario económico básico de un servicio de azar: margen, volumen, costo por unidad de servicio y la diferencia entre lo que se apuesta y lo que se retiene. En esta etapa ese vocabulario se generaliza. Ya no hablamos de un local con mesas, sino de una plataforma digital con muchos usuarios, y los mismos conceptos vuelven con más capas.

De B61 llega la mirada del operador: cómo se calculan sus indicadores, qué exige su matemática interna y qué obligaciones tiene. Aquí se amplía esa mirada para incluir lo que queda fuera del motor. El motor puede ser correcto y la economía de la plataforma, frágil. Esa distancia es precisamente el tema.

La justificación del propio bloque lo dice en una frase: la plataforma no es solo motor matemático, también son costos, gobernanza y externalidades. Por eso va después de la matemática del operador y antes de la gestión de riesgo institucional, que es el [bloque siguiente (B63)](../B63/README.md). Para gestionar un riesgo institucional hay que saber primero de qué está hecha la institución: qué le cuesta, de quién depende y qué efectos produce fuera de ella.

Piensa en un coche. B61 te enseñó cómo funciona el motor. B62 te enseña cuánto cuesta el garaje, el combustible, el seguro, la revisión periódica y el ruido que hace en la calle. Un buen ingeniero conoce las dos cosas. Un buen analista, también.

Hay además una razón de método. En B62 se junta mucho material de otras áreas: algo de contabilidad, algo de microeconomía, algo de derecho y algo de ética. No hace falta ser experto en ninguna. Hace falta saber plantear las preguntas correctas y distinguir un hecho de una interpretación, un dato de una suposición y un costo de un precio.

## Antes de empezar

Necesitas la aritmética básica del primer bloque: porcentajes, razones y la costumbre de estimar antes de calcular. Con eso basta para casi todo. Los ejemplos usan sumas, restas, multiplicaciones y divisiones. Si te acuerdas de que un porcentaje es una fracción de cien, ya estás listo.

Tres hábitos te servirán todo el bloque. El primero es **separar siempre las cuentas**. Cuando veas una cifra de ingresos, pregunta de qué tipo es y a quién pertenece. El segundo es **preguntar quién paga**. Todo costo lo paga alguien, aunque no sea quien lo causa. El tercero es **desconfiar de lo que no se mide**. Lo que no tiene número suele quedar fuera de la conversación, y a veces es lo más importante.

Una nota sobre los datos. Todas las cifras de esta guía son **ficticias**. Se eligieron para que las cuentas salgan limpias y se comprobaron con Python. No describen a ninguna empresa real ni a ningún mercado real. Cuando hablemos de impuestos, de normas o de certificaciones, explicaremos el concepto y el método de lectura, no una tarifa ni una ley concreta. Cualquier tasa, norma o requisito depende de la jurisdicción, de la fecha y del texto vigente, y debe verificarse siempre en la fuente primaria.

Una nota sobre el tono. Este programa es de estudio e investigación. No es una plataforma de apuestas, no recomienda jugar y no ofrece asesoría financiera, tributaria ni jurídica. Cuando aparezca un ejemplo con dinero, es una herramienta para entender un mecanismo, nunca una invitación a hacer algo.

Por último, la notación. En español se usa la coma decimal y el punto para separar los miles. Dentro del código de ejemplo se usa el punto decimal, porque es lo que entiende el lenguaje. Cada término nuevo se explica la primera vez que aparece, y el glosario del final trae su equivalente en inglés, útil para leer fuentes en ese idioma.

## Mapa del bloque

El bloque tiene veintitrés clases en dos fases. La primera, **núcleo conceptual**, reúne diez clases que construyen las ideas centrales: costos fijos, costos variables, ingresos, impuestos, externalidades, redes, competencia, incentivos, sostenibilidad y auditoría económica. La segunda, **profundización y transferencia**, reúne trece clases que aplican esas ideas a situaciones concretas: modelos de ingresos, infraestructura, cumplimiento, certificación, escala, proveedores, efectos de red, concentración, conflictos, externalidades sanitarias, reclamaciones, sostenibilidad ética y métricas de impacto.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  CF[Costos fijos] --> ES[Economías de escala]
  CV[Costos variables] --> ES
  CF --> EQ[Punto de equilibrio]
  CV --> EQ
  IN[Ingresos] --> MI[Modelos de ingresos]
  IN --> EQ
  IM[Impuestos] --> MI
  MI --> AU[Auditoría económica]
  EX[Externalidades] --> ESS[Externalidades sanitarias y sociales]
  RE[Redes] --> ER[Efectos de red]
  ER --> CO[Competencia]
  CO --> CC[Concentración]
  IC[Incentivos] --> CN[Conflictos de interés]
  ES --> DP[Dependencia de proveedores]
  CF --> INF[Infraestructura y datos]
  AU --> CUM[Cumplimiento y certificación]
  CUM --> RC[Reclamaciones y errores]
  EX --> SO[Sostenibilidad]
  ESS --> SO
  CN --> SO
  SO --> ME[Métricas de impacto y transparencia]
  RC --> ME
```

La primera figura es el mapa de los flujos de una plataforma de dos lados. Los usuarios y los oferentes aportan ingresos a la plataforma. La plataforma entrega pagos a proveedores, impuestos al Estado y honorarios a los certificadores. Y hay una flecha punteada hacia la sociedad, que representa los daños que nadie factura. Esa flecha es la protagonista de media clase del bloque.

![Flujos de dinero y de costos de una plataforma de dos lados](../../assets/diagrams/B62/01-flujos-de-una-plataforma.svg)

Fíjate en que las flechas continuas se pueden poner en una hoja de cálculo, y la punteada no. Un buen análisis económico empieza por reconocer qué parte del problema es contable y cuál no. Volveremos sobre ello al hablar de externalidades y de métricas de impacto.

La segunda figura es la más numérica del bloque. Muestra cómo baja el costo medio por usuario cuando el costo fijo se reparte entre más gente, hasta cruzar el ingreso por usuario. Ese cruce es el punto de equilibrio. La usaremos como columna vertebral de los costos, de las economías de escala y de la dependencia de proveedores.

![Costo medio por usuario frente al número de usuarios y punto de equilibrio](../../assets/diagrams/B62/02-costo-medio-y-equilibrio.svg)

En el gráfico, el costo variable es el suelo: el costo medio nunca baja de ahí, por mucho que crezca la plataforma. La distancia entre el precio y ese suelo es el margen por usuario, y el punto naranja marca dónde ese margen, multiplicado por los usuarios, cubre el costo fijo. Antes de ese punto hay pérdida; después, ganancia. Todo lo demás son matices sobre esa estructura.

Una nota sobre la numeración. Como en el resto del programa, los identificadores de las clases del núcleo avanzan de dos en dos (C01, C03, hasta C19) y los de la profundización avanzan de uno en uno (C21 a C33). Es un detalle heredado de la numeración del programa y no indica dificultad. Manda la secuencia de estudio, que es la de la tabla.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B62-C01 — Costos fijos](B62-C01.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C03 — Costos variables](B62-C03.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C05 — Ingresos](B62-C05.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C07 — Impuestos](B62-C07.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C09 — Externalidades](B62-C09.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C11 — Redes](B62-C11.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C13 — Competencia](B62-C13.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C15 — Incentivos](B62-C15.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C17 — Sostenibilidad](B62-C17.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C19 — Auditoría económica](B62-C19.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C21 — Modelos de ingresos y separación contable](B62-C21.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C22 — Costos de infraestructura y datos](B62-C22.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C23 — Costos de cumplimiento](B62-C23.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C24 — Costos de certificación](B62-C24.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C25 — Economías de escala](B62-C25.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C26 — Dependencia de proveedores](B62-C26.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C27 — Efectos de red](B62-C27.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C28 — Concentración y competencia](B62-C28.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C29 — Incentivos y conflictos](B62-C29.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C30 — Externalidades sanitarias y sociales](B62-C30.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C31 — Costos de reclamaciones y errores](B62-C31.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C32 — Sostenibilidad financiera y ética](B62-C32.md) | 📝 ficha (por desarrollar) | B50, B61 |
| [B62-C33 — Métricas de impacto y transparencia](B62-C33.md) | 📝 ficha (por desarrollar) | B50, B61 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Las veintitrés clases del bloque son fichas por desarrollar: el temario está revisado, pero la redacción completa de cada clase está pendiente.

### B62-C01 — Costos fijos

La pregunta es qué paga la plataforma aunque nadie la use. Un costo fijo es el que no cambia cuando cambia el número de usuarios, al menos dentro de un rango razonable: salarios del equipo base, alquileres, licencias anuales, la auditoría de cada año. La idea central es que estos costos son la parte que hay que «repartir» entre los usuarios para no perder dinero.

Un ejemplo breve: si el costo fijo mensual es de 120.000 y hay 10.000 usuarios, cada uno carga 12 de ese costo. Con 100.000 usuarios, cada uno carga solo 1,2. Lo que más cuesta es distinguir lo fijo de lo que parece fijo: un servidor alquilado por meses es fijo, pero si hay que alquilar más al crecer, el costo se parece más a un escalón. Esta clase conecta con Costos variables, con Economías de escala y con el punto de equilibrio que aparece en el segundo gráfico.

### B62-C03 — Costos variables

La pregunta es qué cuesta cada usuario o cada operación adicional. Un costo variable crece al ritmo del uso: comisiones de pago por transacción, consumo de nube por consulta, soporte por reclamación. La idea central es que el costo variable por unidad fija el «suelo» del costo medio. Por mucho que crezca la plataforma, no se puede bajar de ahí.

Un ejemplo breve: si cada usuario cuesta 3,2 al mes y paga 8, el margen por usuario es 4,8. Eso se llama margen de contribución, porque es lo que cada usuario «contribuye» a pagar los costos fijos. Lo que suele costar es clasificar bien: una misma factura puede tener una parte fija y otra variable. Se conecta con Costos fijos, con Ingresos y con Costos de reclamaciones y errores, donde lo variable se ve en su versión más incómoda.

### B62-C05 — Ingresos

La pregunta es de dónde viene el dinero y cuánto de ese dinero es realmente de la plataforma. Los ingresos pueden venir de suscripciones, de comisiones, de publicidad o de la venta de servicios. La idea central es la diferencia entre **ingreso bruto** y **ingreso neto**: no todo lo que pasa por la plataforma es suyo. Una parte se devuelve, otra se paga a terceros y otra pertenece a quien vende.

Un ejemplo breve: si por la plataforma circulan 2.000.000 y la comisión es del 12 %, el ingreso por comisión es de 240.000, no de 2.000.000. Confundir el volumen que circula con el ingreso propio es uno de los errores más comunes al leer cifras. La clase se conecta con Modelos de ingresos y separación contable, y con Impuestos, porque lo que se declara depende de cómo se defina el ingreso.

### B62-C07 — Impuestos

La pregunta es qué parte de lo que entra debe entregarse al Estado y cómo se razona sobre ello sin mezclar jurisdicciones. Esta clase no enseña tarifas, porque cambian con el país, con la fecha y con el texto vigente. Enseña **el método**: identificar qué hecho genera el impuesto, quién es el sujeto obligado, sobre qué base se calcula y qué periodo cubre.

Un ejemplo breve de método: supongamos un impuesto ficticio del 10 % sobre el ingreso neto. Antes de calcular hay que decidir qué es «ingreso neto», y esa decisión puede mover la cifra mucho más que el porcentaje. Lo que más cuesta es resistir la tentación de aplicar una regla de un lugar a otro. Toda tasa debe verificarse en la fuente primaria. La clase conecta con Ingresos, con Costos de cumplimiento y con Auditoría económica.

### B62-C09 — Externalidades

La pregunta es qué efectos produce la plataforma sobre personas que no son parte del trato. Una **externalidad** es un costo o un beneficio que recae en un tercero y que el precio no recoge. Un ejemplo cotidiano es el humo de una fábrica: la fábrica no paga el daño a los vecinos, y por eso tiende a producir más de lo que sería razonable.

La idea central es que, cuando un costo no se paga, desaparece del cálculo de quien lo causa, pero no de la realidad. En una plataforma, las externalidades pueden ser sociales, sanitarias o de otro tipo, y se estudian con más detalle en la clase de externalidades sanitarias y sociales. Lo que cuesta es medirlas, porque no hay una factura que las registre. Se conecta con Incentivos, con Sostenibilidad y con Métricas de impacto.

### B62-C11 — Redes

La pregunta es por qué una plataforma vale más cuanta más gente la usa. Una red es un conjunto de usuarios conectados, y su valor depende de cuántas conexiones permite. La idea central es el **efecto de red**: cada usuario nuevo mejora el servicio para los que ya estaban, porque hay más con quién interactuar.

Un ejemplo breve: con 10 usuarios hay 45 parejas posibles, con 100 hay 4.950 y con 1.000 hay 499.500. Las conexiones crecen mucho más deprisa que los usuarios. Pero cuidado: el número de parejas posibles es un adorno, no un valor. No todas las parejas se usan ni tienen el mismo peso. Esta clase prepara la de Efectos de red y la de Concentración y competencia.

### B62-C13 — Competencia

La pregunta es qué disciplina a una plataforma cuando hay otras alternativas. En un mercado competitivo, los precios y la calidad se ajustan porque los usuarios pueden irse. La idea central es que la competencia no es solo cuántas empresas hay, sino qué tan fácil es cambiar de una a otra.

Un ejemplo breve: si cambiar de plataforma obliga a perder el historial, los contactos y los saldos, el usuario queda «atado» y la competencia real es menor de lo que parece. Lo que suele costar es distinguir competencia aparente de competencia efectiva. La clase conecta con Redes, con Dependencia de proveedores y con Concentración y competencia, donde se usan índices para medir qué tan repartido está un mercado.

### B62-C15 — Incentivos

La pregunta es por qué la gente y las empresas hacen lo que hacen. Un **incentivo** es lo que premia o penaliza una conducta. La idea central es que, si queremos entender el comportamiento de una plataforma, hay que mirar cómo gana dinero, porque ahí está la brújula que orienta sus decisiones.

Un ejemplo breve: si la plataforma gana más cuanto más tiempo permanece cada usuario, tiene un incentivo a retenerlo, aunque a la persona no le convenga. Eso no demuestra mala fe; describe una estructura. Lo que cuesta es no moralizar y no ingenuamente suponer que todos los intereses coinciden. Se conecta con Externalidades, con Incentivos y conflictos, y con Sostenibilidad financiera y ética.

### B62-C17 — Sostenibilidad

La pregunta es si la plataforma puede mantenerse en el tiempo sin agotar nada, ni su caja ni su entorno. La idea central es que la sostenibilidad tiene al menos dos caras: la **financiera**, que pide que los ingresos cubran los costos de forma estable, y la **social**, que pide que el modelo no dependa de dañar a otros.

Un ejemplo breve: una plataforma puede mostrar beneficios este año porque aplaza inversiones en seguridad. Es rentable hoy y frágil mañana. Lo que cuesta es poner horizonte temporal a las cuentas. La clase conecta con Costos fijos, con Externalidades y con la clase posterior de Sostenibilidad financiera y ética, que la profundiza.

### B62-C19 — Auditoría económica

La pregunta es cómo comprobamos que las cuentas dicen la verdad. Auditar es contrastar lo que se afirma con la evidencia disponible. La idea central es que una buena auditoría separa **hechos** (lo que ocurrió y se puede comprobar) de **interpretaciones** (lo que se concluye de ellos) y de **supuestos** (lo que se da por cierto sin comprobar).

Un ejemplo breve: una cifra de ingresos puede ser correcta y, sin embargo, engañosa si mezcla ingresos propios con dinero de terceros. Lo que cuesta es pedir y leer la evidencia en lugar de fiarse del resumen. Esta clase cierra el núcleo y conecta con Impuestos, con Modelos de ingresos y separación contable y con Costos de cumplimiento y certificación.

### B62-C21 — Modelos de ingresos y separación contable

La pregunta es cómo se mantiene ordenado el dinero cuando hay varias fuentes y varios dueños. La idea central es la **separación contable**: llevar por separado lo que es de la plataforma, lo que pertenece a los usuarios y lo que se debe a terceros. Mezclarlo oculta la situación real.

Un ejemplo breve: los saldos que los usuarios tienen depositados no son ingresos de la plataforma, son una obligación hacia ellos. Contarlos como ingreso infla la imagen financiera. Lo que cuesta es entender por qué un saldo alto no es riqueza propia. La clase se apoya en Ingresos y en Auditoría económica, y prepara la lectura de Costos de cumplimiento.

### B62-C22 — Costos de infraestructura y datos

La pregunta es cuánto cuesta mantener funcionando el soporte técnico: servidores, almacenamiento, redes, seguridad y datos. La idea central es que parte de este costo es fijo y parte variable, y que los datos tienen un costo propio de guardarlos, protegerlos y eliminarlos.

Un ejemplo breve: guardar más datos de los necesarios no es gratis. Cuesta almacenamiento, cuesta custodia y cuesta riesgo si hay una filtración. Lo que suele costar es ver el dato como un activo sin ver también su pasivo. La clase conecta con Costos fijos y variables, con Dependencia de proveedores y con Costos de cumplimiento, porque proteger datos suele ser una obligación.

### B62-C23 — Costos de cumplimiento

La pregunta es cuánto cuesta cumplir las reglas. El cumplimiento incluye registros, controles, informes, formación y revisiones. La idea central es que este costo existe aunque no se vea y que tiene una parte fija considerable: la norma pide lo mismo a una plataforma pequeña y a una grande.

Un ejemplo breve: si cumplir cuesta 30.000 al año, para una plataforma con 1.000 usuarios son 30 por persona; para una con 100.000, son 0,30. Eso significa que las reglas pueden favorecer sin querer a las grandes. Qué se exige en cada lugar debe verificarse en la norma vigente. Se conecta con Impuestos, con Certificación y con Economías de escala.

### B62-C24 — Costos de certificación

La pregunta es cuánto cuesta demostrar a un tercero que el sistema cumple un estándar. Una certificación suele implicar preparación, auditoría externa, correcciones y renovaciones periódicas. La idea central es que certificar no es un gasto único: se repite, y lo que se certifica cambia cuando cambia el sistema.

Un ejemplo breve: certificar que un generador de números aleatorios funciona como se declara cuesta dinero cada vez que se modifica. Lo que cuesta es presupuestar la renovación y no solo la primera vez. Qué certificaciones existen y cuáles se exigen depende del lugar y de la fecha, y debe verificarse en fuente primaria. La clase conecta con Costos de cumplimiento y con Auditoría económica.

### B62-C25 — Economías de escala

La pregunta es por qué crecer puede abaratar cada unidad. Hay economías de escala cuando el costo medio baja al aumentar la producción, normalmente porque el costo fijo se reparte entre más unidades. La idea central es la fórmula del costo medio: costo fijo dividido entre unidades, más costo variable por unidad.

Un ejemplo con los números del segundo gráfico: con 10.000 usuarios el costo medio es 15,2; con 25.000 es 8; con 100.000 es 4,4. Baja, pero nunca llega a 3,2. Lo que suele costar es notar que la escala no es magia: tiene un suelo, y a veces, al crecer mucho, aparecen costos nuevos. Conecta con Costos fijos y variables, con Efectos de red y con Concentración.

### B62-C26 — Dependencia de proveedores

La pregunta es cuánto depende la plataforma de terceros que no controla. Un proveedor puede ser la nube, el procesador de pagos o el proveedor de datos. La idea central es el **riesgo de concentración en un proveedor**: si uno solo sostiene una función crítica, sus decisiones se vuelven decisiones de la plataforma.

Un ejemplo breve: si un solo procesador de pagos gestiona todos los cobros y cambia sus condiciones, la plataforma tiene poco margen para reaccionar. Lo que cuesta es medir esa dependencia, porque funciona bien hasta que deja de funcionar. Conecta con Costos de infraestructura, con Competencia y con Economías de escala, y prepara la gestión de riesgo institucional del bloque siguiente.

### B62-C27 — Efectos de red

La pregunta es cómo cambia el valor de un servicio al crecer su base de usuarios, y de qué tipo es ese cambio. Hay efectos **directos**, cuando cada usuario ayuda a los demás, y **indirectos**, cuando más usuarios de un lado atraen a más del otro. La idea central es que estos efectos pueden crear círculos virtuosos, pero también barreras para los recién llegados.

Un ejemplo breve: una plataforma con más oferentes atrae a más usuarios, y con más usuarios atrae a más oferentes. Lo que cuesta es no creer que el efecto de red es siempre positivo ni siempre ilimitado: puede saturarse o volverse negativo si se masifica la mala experiencia. Se apoya en Redes y desemboca en Concentración y competencia.

### B62-C28 — Concentración y competencia

La pregunta es qué tan repartido o concentrado está un mercado. Un índice habitual es la suma de los cuadrados de las cuotas de mercado, expresadas en porcentaje. La idea central es que ese número resume en una cifra cuánto pesan los mayores participantes.

Un ejemplo breve: con cuatro empresas de cuotas 40, 30, 20 y 10, el índice es 3.000. Con cuatro empresas iguales de 25, es 2.500. Si las dos pequeñas se fusionan, el índice sube. Lo que cuesta es interpretar el número: qué umbral se considera preocupante lo fija cada autoridad y cada época, y debe consultarse en la fuente. Conecta con Competencia, con Efectos de red y con Economías de escala.

### B62-C29 — Incentivos y conflictos

La pregunta es qué ocurre cuando los intereses de la plataforma, de los usuarios y de otros actores chocan. Un conflicto de interés aparece cuando quien decide gana o pierde según la decisión. La idea central es identificar quién gana con cada conducta y si quien decide es quien se beneficia.

Un ejemplo breve: si la misma entidad fija las reglas, cobra por el servicio y resuelve las quejas, hay un conflicto potencial. No implica que obre mal, pero sí que se necesitan controles. Lo que cuesta es describir el conflicto sin acusar. Se apoya en Incentivos y conecta con Auditoría económica y con Sostenibilidad financiera y ética.

### B62-C30 — Externalidades sanitarias y sociales

La pregunta es cómo se piensan los daños a la salud y al entorno social que produce un servicio. Aquí las externalidades de la clase anterior toman forma concreta: costos para las familias, para los servicios de salud y para la comunidad. La idea central es que son costos reales, aunque se paguen en otra cuenta.

Un ejemplo de método con números ficticios: si de 1.000 usuarios 20 sufren un daño que cuesta 500 a cada uno, el costo social es de 10.000, aunque la plataforma no pague nada. Lo que cuesta es medir sin culpar y sin minimizar. Conecta con Externalidades, con Sostenibilidad y con Métricas de impacto. No contiene consejos personales: es un análisis colectivo.

### B62-C31 — Costos de reclamaciones y errores

La pregunta es cuánto cuesta equivocarse y atender a quien reclama. Un error puede ser técnico, humano o de proceso. Cada reclamación consume tiempo, soporte y, a veces, compensaciones. La idea central es que la tasa de errores, multiplicada por el costo de resolver cada uno, es un costo variable que crece con la escala.

Un ejemplo breve: con 1.000.000 de operaciones y una tasa de error del 0,5 %, hay 5.000 casos; si cada uno cuesta 6, son 30.000. Lo que suele costar es ver que un porcentaje pequeño puede ser un costo grande. Conecta con Costos variables, con Auditoría económica y con Métricas de impacto.

### B62-C32 — Sostenibilidad financiera y ética

La pregunta es si el negocio se sostiene sin depender de prácticas que no resistirían la luz. La idea central es unir las dos caras de la sostenibilidad: las cuentas que cuadran y la conducta que se puede explicar en público sin vergüenza.

Un ejemplo de análisis: un modelo que solo es rentable si una pequeña parte de los usuarios sufre daños es financieramente sólido pero éticamente frágil, y a largo plazo también puede ser financieramente frágil si cambia la norma. Lo que cuesta es no reducir la ética a un adorno final. Se apoya en Sostenibilidad, en Incentivos y conflictos y en Externalidades sanitarias y sociales.

### B62-C33 — Métricas de impacto y transparencia

La pregunta es qué números mostrar para que otros puedan juzgar a la plataforma. Una métrica de impacto mide efectos, no solo actividad. La idea central es que la transparencia exige definir cada métrica, decir cómo se calcula y publicar también sus límites.

Un ejemplo breve: decir «tenemos un 0,5 % de errores» sin aclarar el denominador no informa. Hay que decir 0,5 % de qué: de operaciones, de usuarios, de importes. Lo que cuesta es resistir las métricas que lucen pero no informan. Esta clase cierra el bloque y reúne Auditoría económica, Externalidades y Reclamaciones, y alimenta la gestión de riesgo institucional del bloque siguiente.

## Conceptos clave paso a paso

### Margen de contribución y punto de equilibrio

Empecemos por la idea más útil de todo el bloque. Cada usuario trae un ingreso y un costo propio. La diferencia entre ambos es el **margen de contribución**: lo que cada usuario deja para pagar lo que no depende de él. Si un usuario paga 8 y cuesta 3,2, deja 4,8.

Los costos fijos son un «agujero» de tamaño conocido. Cada usuario rellena una parte del agujero. El **punto de equilibrio** es el número de usuarios que lo rellena exactamente. Se calcula dividiendo el costo fijo entre el margen por usuario. Con 120.000 de costo fijo y 4,8 de margen, hacen falta 25.000 usuarios.

La analogía del cubo con agujero sirve hasta cierto punto. El agua que entra es el margen y el nivel del cubo es el resultado. Pero un cubo no cambia de forma, y en una plataforma los costos fijos suelen subir por escalones al crecer. Por eso el punto de equilibrio es una guía, no una promesa.

### Costo medio y economías de escala

El **costo medio** es el costo total dividido entre el número de usuarios. Como el costo fijo se reparte, el costo medio baja al crecer. Pero tiene un suelo: el costo variable. La curva del segundo gráfico lo muestra: cae deprisa al principio y se aplana después.

Esto explica por qué crecer es tan atractivo y tan peligroso a la vez. Atractivo, porque cada usuario nuevo abarata a todos. Peligroso, porque antes del equilibrio la plataforma pierde dinero cada mes, y hay que financiar ese tramo hasta llegar. Quien no puede financiarlo no llega.

### Ingreso bruto, ingreso neto y dinero de terceros

Una plataforma maneja mucho más dinero del que gana. Parte es de los usuarios, parte de los oferentes y parte se debe a terceros. Llamamos **volumen** a lo que circula, **ingreso bruto** a lo que la plataforma factura y **ingreso neto** a lo que le queda tras restar costos directos como los de procesar pagos.

Por qué importa: si comparas el volumen con los costos, todo parece enorme y rentable. Si comparas el ingreso neto con los costos, ves la verdad. La separación contable consiste en no mezclar nunca esas tres cantidades en una misma columna.

### Impuestos como método y no como tarifa

Un impuesto se lee con cuatro preguntas. **Hecho generador**: qué situación lo activa. **Sujeto**: quién lo debe. **Base**: sobre qué cantidad se calcula. **Periodo**: cada cuánto y desde cuándo. La tarifa es solo la quinta pregunta, y la menos estable.

Cuando alguien afirma «el impuesto es del tanto por ciento», la pregunta correcta es «¿del tanto por ciento de qué?». La base suele importar más que la tarifa. Y en todo caso, el texto vigente de cada jurisdicción manda sobre cualquier ejemplo de una guía como esta.

### Externalidades: lo que el precio no dice

Un precio resume una negociación entre dos partes. Si hay una tercera parte afectada, el precio no la incluye. Esa tercera parte es la externalidad. Puede ser negativa, como un daño, o positiva, como un beneficio que otros disfrutan sin pagar.

El razonamiento económico clásico propone **internalizar** la externalidad: hacer que quien la causa la tenga en cuenta, por ejemplo mediante una norma, un impuesto o una responsabilidad. No es la única vía y cada una tiene costos propios. Lo que importa aquí es el hábito: ante cualquier modelo de negocio, preguntar quién queda fuera de la cuenta.

### Redes y efectos de red

Una red tiene valor porque conecta. Con n usuarios, el número de parejas posibles es n por (n menos 1) dividido entre 2. Esa fórmula cuenta pares, no valor. Sirve para mostrar el ritmo al que crecen las posibilidades, no para valorar una empresa.

Hay efectos **directos** e **indirectos**. En los directos, cada usuario mejora el servicio de los demás porque se puede comunicar con ellos. En los indirectos, un lado atrae al otro: más oferentes atraen usuarios y más usuarios atraen oferentes. Los efectos pueden tener techo: pasado cierto punto, más usuarios no mejoran el servicio, o incluso lo empeoran.

### Concentración y competencia

Para medir cuán repartido está un mercado se usa un índice que suma los cuadrados de las cuotas. Elevar al cuadrado hace que las cuotas grandes pesen mucho más que las pequeñas. Un mercado con una sola empresa vale 10.000 en esa escala y uno muy fragmentado se acerca a cero.

El índice dice cuán concentrado está un mercado, no si hay competencia efectiva. Para eso hay que mirar también la facilidad de cambiar de proveedor, las barreras de entrada y la conducta real de las empresas. Y los umbrales con los que las autoridades califican un mercado de «concentrado» son decisiones de política que cambian y deben consultarse en la fuente.

### Incentivos y conflictos

Un incentivo se ve preguntando «¿quién gana si ocurre esto?». Si la respuesta apunta a quien decide, hay un conflicto potencial. Estudiar incentivos no es sospechar de todo el mundo, sino describir estructuras para diseñar controles.

El control típico es separar funciones: que quien cobra no sea quien audita, y que quien fija las reglas no sea el único que las interpreta. Aquí la matemática ayuda poco y la organización mucho, y por eso el bloque conecta con la gobernanza.

### Cumplimiento y certificación como costos recurrentes

Cumplir cuesta una vez al implantar y cuesta cada año al mantener. La parte fija es notable. Certificar añade honorarios, tiempo de equipo y correcciones. Si el sistema cambia, hay que volver a demostrar que sigue cumpliendo.

El error habitual es presupuestar solo el primer año. Un análisis honesto dibuja el costo a varios años y reconoce la incertidumbre: nadie sabe con exactitud cuándo cambiará una norma.

### Sostenibilidad e impacto

La sostenibilidad pregunta si el modelo aguanta. La financiera mira la caja y el riesgo. La ética mira si el modelo depende de dañar a otros. Las métricas de impacto intentan poner números a lo segundo. Ninguna métrica es perfecta, y por eso la transparencia exige publicar también cómo se define y qué no mide.

### Auditoría: hechos, interpretaciones y supuestos

Cada afirmación económica se puede etiquetar. Un **hecho** es comprobable: «se procesaron tantas operaciones». Una **interpretación** es una lectura: «el modelo es rentable». Un **supuesto** es lo que se da por cierto sin comprobar: «la tasa de errores se mantendrá». Auditar es mantener esas tres etiquetas separadas y exigir evidencia para los hechos, argumentos para las interpretaciones y sensibilidad para los supuestos.

## Ejemplos guiados

Los números de estos ejemplos son ficticios y se comprobaron con Python antes de escribirlos. Sigue cada paso con lápiz y papel y compara al final.

### Ejemplo 1: punto de equilibrio y costo medio

Una plataforma ficticia tiene un costo fijo mensual de 120.000. Cada usuario paga 8 al mes y cuesta 3,2 en costos variables.

Paso 1: el margen por usuario es 8 menos 3,2, que son 4,8. Paso 2: el punto de equilibrio es 120.000 dividido entre 4,8, es decir, 25.000 usuarios. Paso 3: con 20.000 usuarios el resultado es 20.000 por 4,8 menos 120.000, o sea menos 24.000, una pérdida. Con 40.000 usuarios es 40.000 por 4,8 menos 120.000, o sea 72.000 de ganancia.

Paso 4: el costo medio con q usuarios es 120.000 entre q más 3,2. Con 10.000 usuarios da 15,2; con 25.000 da 8, igual al precio; con 50.000 da 5,6; con 100.000 da 4,4. Fíjate en que a 25.000 el costo medio iguala al precio. Eso es lo que significa «equilibrio».

```python
F, p, v = 120000, 8, 3.2
print(F / (p - v))                     # 25000.0
print([F / q + v for q in (10000, 25000, 50000, 100000)])
print(20000 * (p - v) - F, 40000 * (p - v) - F)
```

### Ejemplo 2: del volumen al resultado

Por la plataforma circula un volumen de 2.000.000 en un mes. La comisión es del 12 %. El costo de procesar pagos es del 2 % del volumen. Se producen 5.000 reclamaciones que cuestan 6 cada una. El costo fijo es de 120.000.

Paso 1: ingreso por comisión, 12 % de 2.000.000, es 240.000. Paso 2: costo de procesar pagos, 2 % de 2.000.000, es 40.000. Paso 3: ingreso tras procesar pagos, 240.000 menos 40.000, es 200.000. Paso 4: costo de reclamaciones, 5.000 por 6, es 30.000. Paso 5: resultado, 200.000 menos 30.000 menos 120.000, es 50.000.

Lección: el volumen de 2.000.000 impresiona, pero el resultado es 50.000. Eso es el 2,5 % del volumen. Si por error hubiéramos llamado «ingreso» a los 2.000.000, habríamos exagerado el negocio cuarenta veces. Es el tipo de confusión que la separación contable evita.

```python
G = 2_000_000
ing = G * 0.12
res = ing - G * 0.02 - 5000 * 6 - 120000
print(ing, res, res / G)               # 240000.0 50000.0 0.025
```

### Ejemplo 3: cuántas parejas hay en una red

Si una red tiene n usuarios, el número de parejas posibles es n por (n menos 1) entre 2. Con 10 usuarios, 10 por 9 entre 2 son 45. Con 100, 100 por 99 entre 2 son 4.950. Con 1.000 son 499.500.

Observa que los usuarios se multiplican por 10 y las parejas por unas 110 y por unas 101. Las posibilidades crecen más deprisa que la base. Pero esto es un recuento, no un valor: en una red real casi nadie interactúa con casi nadie, y el valor depende de qué parejas se usan. La cifra sirve para entender el ritmo, no para fijar un precio.

```python
print([n * (n - 1) // 2 for n in (10, 100, 1000)])   # [45, 4950, 499500]
```

### Ejemplo 4: concentración antes y después de una fusión

Un mercado ficticio tiene cuatro plataformas con cuotas de 40, 30, 20 y 10 por ciento. El índice suma los cuadrados: 1.600 más 900 más 400 más 100, que son 3.000. Si hubiera cuatro de 25 cada una, sería 4 por 625, o sea 2.500. Con dos de 50, sería 5.000.

Ahora las dos plataformas pequeñas, de 20 y 10, se fusionan en una de 30. Las cuotas pasan a 40, 30 y 30, y el índice es 1.600 más 900 más 900, es decir, 3.400. Subió 400. Lección: una fusión entre las pequeñas también concentra, porque un cuadrado crece más que la suma de los cuadrados de sus partes. Si ese cambio es o no motivo de preocupación depende de umbrales que fija cada autoridad y que deben consultarse en la fuente primaria.

```python
h = lambda s: sum(x * x for x in s)
print(h([40, 30, 20, 10]), h([25] * 4), h([40, 30, 30]), h([50, 50]))
# 3000 2500 3400 5000
```

### Ejemplo 5: un caso de análisis sobre quién paga

Una plataforma ficticia es rentable porque un grupo pequeño de usuarios genera mucho gasto y un subconjunto de ellos sufre un daño. Resolvamos el caso con preguntas, sin cifras que no tengamos.

Pregunta 1: ¿qué hecho está comprobado? Que la plataforma es rentable y que existe un grupo con daño; la proporción hay que medirla. Pregunta 2: ¿quién paga el daño? Las personas afectadas, sus familias y quizá los servicios públicos; la plataforma, no. Pregunta 3: ¿qué supuesto sostiene la rentabilidad? Que el daño no tenga consecuencias para el negocio, por ejemplo por una norma futura. Pregunta 4: ¿qué métrica haría visible el problema? La proporción de usuarios afectados sobre el total, con denominador claro.

Conclusión de método: antes de juzgar, se separan hechos, interpretaciones y supuestos, y se anota qué dato falta. Ese inventario es el producto del análisis, no una opinión.

## Errores frecuentes y malentendidos

**Confundir volumen con ingreso.** Lo que circula por la plataforma no es lo que gana. Se corrige mirando siempre la comisión o el margen y no el flujo total.

**Creer que crecer siempre abarata.** Las economías de escala tienen suelo, y al crecer pueden aparecer costos nuevos. El costo medio no baja de ahí.

**Tratar un costo como fijo para siempre.** Muchos costos son fijos por tramos. Si el servicio se duplica, quizá haya que duplicar un servidor o un equipo.

**Olvidar la renovación.** La certificación y el cumplimiento se repiten. Presupuestar solo el primer año es optimista.

**Mezclar saldos de usuarios con ingresos.** El dinero que debes devolver no es tuyo. Se corrige con cuentas separadas.

**Leer el índice de concentración como veredicto.** Es un resumen. Un mismo valor puede ser inocuo en un mercado con cambio fácil de proveedor y preocupante en otro con barreras altas.

**Confundir número de parejas con valor de red.** El recuento de conexiones posibles no es valor.

**Pensar que lo que no se factura no existe.** Una externalidad no tiene factura, pero tiene costo. Se corrige preguntando quién queda fuera de la cuenta.

**Moralizar o minimizar.** Analizar incentivos no es acusar, y señalar un daño no es exagerar. El método es describir la estructura y medir.

**Aplicar una norma de un lugar a otro.** Impuestos, requisitos y umbrales dependen de la jurisdicción y de la fecha. Un ejemplo de esta guía nunca sustituye al texto vigente.

**Publicar una métrica sin denominador.** «Un 0,5 %» no dice nada hasta que se aclara de qué.

## Glosario bilingüe

- **Costo fijo / fixed cost**: costo que no cambia con el número de usuarios, al menos en un tramo.
- **Costo variable / variable cost**: costo que crece con cada usuario u operación.
- **Margen de contribución / contribution margin**: ingreso por usuario menos su costo variable.
- **Punto de equilibrio / break-even point**: nivel de actividad en el que el resultado es cero.
- **Costo medio / average cost**: costo total dividido entre las unidades.
- **Economía de escala / economy of scale**: reducción del costo medio al crecer la producción.
- **Volumen / volume**: dinero total que circula por la plataforma.
- **Ingreso bruto y neto / gross and net revenue**: lo facturado y lo que queda tras costos directos.
- **Comisión / take rate**: porcentaje del volumen que retiene la plataforma.
- **Separación contable / segregation of accounts**: llevar por separado el dinero propio y el ajeno.
- **Externalidad / externality**: costo o beneficio que recae en un tercero y el precio no recoge.
- **Internalizar / to internalize**: hacer que quien causa una externalidad la tenga en cuenta.
- **Efecto de red / network effect**: aumento del valor del servicio al crecer sus usuarios.
- **Plataforma de dos lados / two-sided platform**: la que conecta dos grupos que se necesitan.
- **Concentración / concentration**: grado en que pocas empresas dominan un mercado.
- **Costo de cambio / switching cost**: lo que cuesta al usuario pasar a otra plataforma.
- **Incentivo / incentive**: lo que premia o penaliza una conducta.
- **Conflicto de interés / conflict of interest**: situación en que quien decide se beneficia de la decisión.
- **Cumplimiento / compliance**: adecuación a las normas aplicables.
- **Certificación / certification**: verificación externa de que se cumple un estándar.
- **Auditoría / audit**: contraste de lo afirmado con la evidencia.
- **Sostenibilidad / sustainability**: capacidad de mantenerse sin agotar la caja ni el entorno.
- **Métrica de impacto / impact metric**: medida de efectos y no solo de actividad.
- **Transparencia / transparency**: publicar datos, definiciones y límites de manera verificable.

## Al terminar podrás

Podrás distinguir un costo fijo de uno variable y calcular un punto de equilibrio con un margen de contribución. Sabrás explicar por qué baja el costo medio al crecer y por qué tiene un suelo. Podrás separar volumen, ingreso bruto e ingreso neto, y leer un resultado sin confundir esas tres cantidades.

Sabrás leer un impuesto con las cuatro preguntas del método sin necesitar la tarifa, y sabrás que la tarifa debe verificarse en la fuente. Podrás reconocer una externalidad, describir quién la paga y proponer qué métrica la haría visible.

Podrás explicar un efecto de red con sus límites, calcular un índice de concentración y decir qué no te dice. Podrás describir un incentivo y un conflicto de interés sin acusar. Podrás presupuestar cumplimiento y certificación como costos recurrentes. Y podrás auditar un argumento económico separando hechos, interpretaciones y supuestos.

## El hilo entre las clases

Hay un hilo que recorre las veintitrés clases: **la cuenta completa**. Costos fijos y variables dibujan la estructura. Ingresos e impuestos dicen qué entra y qué se entrega. Hasta ahí, todo cabe en una hoja de cálculo.

Luego el hilo sale de la hoja. Las externalidades introducen a quien no está en la cuenta. Las redes y la competencia explican por qué algunas cuentas mejoran con el tamaño y por qué el mercado puede quedar en pocas manos. Los incentivos explican por qué las decisiones tienden hacia donde está el dinero.

La segunda fase vuelve a bajar a tierra con costos concretos: infraestructura, cumplimiento, certificación, reclamaciones. Y retoma lo conceptual con la escala, la dependencia, la concentración y la ética. La última clase, métricas de impacto y transparencia, es el punto donde todo se reúne: ¿qué números mostramos para que otros juzguen?

Ese hilo conecta hacia atrás con el motor matemático de B61 y hacia delante con la gestión de riesgo institucional de B63. Lo que aquí se aprende es a ver la institución completa, que es lo que esa gestión necesita.

## Debates abiertos y límites

**¿Cuánto debe responder una plataforma por lo que ocurre fuera de ella?** Hay posturas distintas sobre dónde termina la responsabilidad. Un análisis honesto presenta los argumentos de cada una y evita decidir por quien lee.

**¿Qué mide bien el impacto?** Cualquier métrica simplifica. Algunas son fáciles de medir y poco informativas; otras importan pero cuestan de observar. No existe una cifra única.

**¿Es bueno o malo que los mercados se concentren?** Las economías de escala y los efectos de red pueden dar servicios mejores y más baratos, y también reducir la competencia. La respuesta depende del caso y de la evidencia.

**¿Debe la regulación ser igual para grandes y pequeños?** Los costos de cumplimiento tienen una parte fija, y eso afecta distinto. Es un debate de política que esta guía solo plantea.

**Límites de esta guía.** Las cifras son ficticias. Los modelos son simplificaciones: no incluyen impuestos reales, tipos de cambio ni comportamientos estratégicos. No se ofrece asesoría financiera, tributaria ni jurídica. No hay recomendaciones de juego. La inteligencia artificial y la computación cuántica tampoco predicen sorteos genuinamente aleatorios, y nada de lo que aquí se estudia lo hace. Las fichas de las clases siguen por desarrollar, y ningún contenido está revisado por una persona independiente.

## Cómo estudiar el bloque

Primero lee la guía entera sin prisa, para ver el paisaje. Después estudia cada clase en el orden de la tabla. Sigue esta rutina en cada una: formula la pregunta con tus palabras, escribe un ejemplo propio con cifras pequeñas, comprueba la cuenta con unas líneas de Python y anota qué supuesto sostiene tu ejemplo.

Lleva un cuaderno de **cuentas separadas**. Cada vez que veas una cifra, apunta de qué tipo es: volumen, ingreso, costo, saldo ajeno o impacto. Esa costumbre vale más que cualquier fórmula.

Practica con **preguntas de auditoría**: qué hecho, qué interpretación, qué supuesto. Aplícalas a titulares y a informes que leas. Y cuando alguien cite una tarifa o una norma, escribe «verificar en fuente primaria y vigencia».

Usa la autoevaluación después de cada fase, no antes. Responde sin mirar y luego lee la explicación. Si fallas, el valor está en entender por qué fallaste. Dedica una sesión de repaso a las clases que conectan lo conceptual con lo numérico: Economías de escala y Concentración.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas estas condiciones. Calculas sin ayuda un punto de equilibrio y un costo medio, y explicas por qué tiene suelo. Pasas de un volumen a un resultado separando cada cuenta. Lees cualquier impuesto con las cuatro preguntas y no inventas tarifas. Identificas una externalidad y propones una métrica con denominador claro. Calculas un índice de concentración y explicas sus límites. Distingues hechos, interpretaciones y supuestos en un texto económico. Y respondes bien al menos nueve de las diez preguntas de la autoevaluación.

Una condición más: puedes explicar el bloque a otra persona en cinco minutos, con un ejemplo, sin leer. Si puedes, lo has entendido. Recuerda además que las clases son fichas por desarrollar y que ningún contenido de este programa se declara completo sin una revisión humana independiente.

## Referencias

- Rochet, J.-C. y Tirole, J., artículos sobre mercados de dos lados, de comienzos de los años 2000: introducen el análisis económico de plataformas que conectan dos grupos. Consulta en línea no verificada de los títulos y datos exactos.
- Pigou, A. C., *The Economics of Welfare*: obra clásica donde se desarrolla la idea de externalidad y de su corrección. Consulta en línea no verificada de la edición.
- Shapiro, C. y Varian, H., *Information Rules*: libro sobre economía de redes y de la información. Consulta en línea no verificada de la edición.
- Documentación oficial de Python sobre aritmética y formato de números: consulta en línea no verificada de la versión usada.
- Textos oficiales vigentes de la jurisdicción que corresponda sobre impuestos, cumplimiento y competencia: deben consultarse en la fuente primaria, con su fecha de vigencia.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B61 Matemática de operadores](../B61/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B63 Gestión de riesgo institucional →](../B63/README.md)**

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
