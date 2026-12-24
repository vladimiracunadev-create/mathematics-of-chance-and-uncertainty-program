<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 94 — Integridad y antifraude

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 117 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-117-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B93 Auditoría de aleatoriedad](../B93/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B95 Certificación y estándares →](../B95/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 94 — Integridad y antifraude](../../assets/diagramas/bloques/B94.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta muy práctica: cómo se protege un sistema que mueve dinero, premios o resultados para que nadie pueda aprovecharse de él en silencio. Un sistema íntegro es aquel en el que lo que se registra es lo que de verdad ocurrió, y en el que cualquier desviación deja una huella que alguien puede revisar. El antifraude es el conjunto de hábitos, controles y análisis que consiguen esa integridad.

Hasta aquí el programa ha construido las piezas técnicas. En el bloque de sistemas transaccionales viste cómo se registra una operación sin perderla ni duplicarla. En el de seguridad informática viste cómo se protege el acceso. En el de auditoría de aleatoriedad viste cómo se comprueba que un generador no está sesgado. Este bloque une esas piezas con una idea nueva: el fraude casi nunca es un problema de una sola máquina. Es un problema de personas, procesos, incentivos y datos.

El enfoque es defensivo y educativo, sin excepciones. Estudiamos cómo se diseña un control, cómo se detecta una anomalía, cómo se investiga con garantías y cómo se comunica un hallazgo. No encontrarás instrucciones para cometer un fraude ni para saltarse un control. Todo lo que se estudia se aplica solo a sistemas propios o con autorización expresa, y los casos que usamos son sintéticos.

Hay también un límite honesto sobre el azar. Un generador genuinamente aleatorio no se puede predecir ni con inteligencia artificial ni con computación cuántica, y este bloque no pretende lo contrario. Lo que sí se puede hacer es vigilar el proceso que rodea al sorteo: quién lo configura, quién lo aprueba, qué queda registrado y cómo se concilian los pagos. La integridad está en el proceso, no en adivinar el resultado.

El bloque tiene veintisiete clases. Empieza por la anatomía del fraude y de las amenazas internas, sigue con los controles que lo previenen, pasa a las técnicas que lo detectan y termina con lo que ocurre después: investigar, proteger a las personas, preservar la evidencia, gestionar el incidente y practicarlo en simulacros. Cada paso va acompañado de una advertencia, porque detectar mal también hace daño: una acusación infundada destruye a una persona inocente.

Una nota sobre el estado del trabajo. El temario de las veintisiete clases está revisado, pero las clases individuales son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este documento explica lo que se estudiará en cada clase de B94, no sustituye a las clases y no debe leerse como una clase terminada ni revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

B94 tiene tres prerrequisitos de bloque: [B73](../B73/README.md) (Sistemas transaccionales), [B91](../B91/README.md) (Seguridad informática) y [B93](../B93/README.md) (Auditoría de aleatoriedad). La justificación del propio bloque lo resume así: el antifraude requiere evidencia, controles institucionales y protección contra acusaciones infundadas.

Cada prerrequisito aporta una pieza concreta. De los sistemas transaccionales llega la idea de que una operación es un registro con un identificador, un importe, un estado y una hora, y de que sumar esos registros debe cuadrar. De la seguridad informática llegan los conceptos de acceso, privilegio, cifrado y registro de eventos. De la auditoría de aleatoriedad llega el hábito de contrastar lo que se observa con lo que se esperaría si todo funcionara bien, y el cuidado de no ver patrones donde solo hay azar.

Sin esas tres bases, el antifraude se queda en una colección de recetas. Con ellas, cada control tiene una razón. La segregación de funciones tiene sentido porque sabes que un solo usuario con todos los privilegios es un punto único de fallo. La conciliación tiene sentido porque sabes cómo se escribe cada transacción. Los umbrales de alerta tienen sentido porque sabes qué es una tasa de falsos positivos.

Piensa en un edificio con varias puertas. La seguridad informática pone cerraduras. Los sistemas transaccionales llevan el libro de entradas y salidas. La auditoría de aleatoriedad comprueba que el sorteo de la lotería de la comunidad es limpio. El antifraude es el administrador que se pregunta qué pasa si alguien con llave actúa de mala fe, y cómo se descubriría después. Por eso va tarde en la ruta: necesita que todo lo anterior exista para poder vigilarlo.

El bloque abre además una puerta hacia lo que sigue. Lo que aquí se aprende sobre evidencia, trazabilidad y control de cambios prepara el terreno para hablar de certificación y estándares, donde se formaliza qué debe demostrar una organización ante un tercero. Conviene llegar a ese punto con la intuición ya hecha.

## Antes de empezar

Necesitas tres cosas. La primera es leer una tabla de registros: filas con identificador, fecha, importe y usuario. La segunda es manejar porcentajes y fracciones con soltura, porque las tasas base ocupan una parte central del bloque. La tercera es una idea básica de probabilidad condicional: la probabilidad de un suceso sabiendo que otro ya ocurrió. Si esta última te resulta nueva, no te asustes. La construiremos con recuentos de personas, no con fórmulas abstractas.

Python se usa como cuaderno de comprobación. Los fragmentos son cortos y se apoyan en dos módulos de la biblioteca estándar: uno para resúmenes estadísticos y otro para funciones de huella (hash). Basta con leer el resultado y compararlo con el tuyo. Todos los datos son sintéticos: no hay personas reales, no hay credenciales y no hay conexión con ningún sistema.

Una regla de trabajo que te pedimos desde ya. Cada vez que estudies una técnica de detección, pregúntate tres cosas. Quién pierde si falla por exceso (una alarma falsa). Quién pierde si falla por defecto (un fraude que pasa). Y quién revisa la decisión de la máquina. Si no sabes responder alguna, la técnica todavía no está bien entendida.

Sobre la notación, en español escribimos la coma decimal en el texto y el punto dentro del código. Usaremos los símbolos de probabilidad que ya conoces: P(A) para la probabilidad de A y P(A | B) para la probabilidad de A sabiendo B. Cada símbolo se explica la primera vez que aparece, y el glosario bilingüe del final recoge los términos con su equivalente en inglés, muy útil porque casi toda la literatura del tema está en ese idioma.

Un último consejo de actitud. Este es un bloque donde es fácil sentirse detective. Resiste esa tentación. El buen trabajo antifraude se parece más al de un contable meticuloso y un archivista paciente que al de una película de espías. Lo valioso es el proceso repetible, no la corazonada brillante.

## Mapa del bloque

El bloque tiene veintisiete clases repartidas en dos fases. La fase de núcleo conceptual reúne diez clases impares (C01 a C19) que presentan los diez temas fundamentales: amenazas internas, segregación, trazas, conciliación, anomalías, falsos positivos, privacidad, controles de cambios, investigación autorizada y divulgación. La fase de profundización y transferencia reúne diecisiete clases (C21 a C37) que vuelven sobre esos temas con más detalle y añaden otros: la taxonomía del fraude, la aprobación dual, la calibración de alertas, la integridad de evidencias, la auditoría de proveedores, los accesos, el fraude digital y los incidentes.

El diagrama siguiente muestra cómo se apoyan las ideas. Las flechas indican «ayuda a entender a». Léelo de arriba abajo: primero entender la amenaza, luego prevenir, después detectar y, por último, responder.

```mermaid
flowchart TD
  T[Taxonomía y amenazas internas] --> S[Segregación y aprobación dual]
  T --> AC[Accesos y privilegios]
  S --> CC[Control de cambios]
  CC --> TR[Trazas y trazabilidad]
  AC --> TR
  TR --> CO[Conciliación]
  CO --> AN[Anomalías supervisadas y no supervisadas]
  AN --> FP[Falsos positivos y tasas base]
  FP --> CA[Calibración de alertas]
  CA --> RH[Revisión humana y debido proceso]
  RH --> IA[Investigación autorizada]
  IA --> EV[Integridad de evidencias]
  PR[Privacidad y minimización] --> IA
  PR --> AN
  PV[Auditoría de proveedores] --> CO
  FD[Fraude digital y suplantación] --> IN[Gestión de incidentes]
  EV --> IN
  IN --> SI[Simulación de incidentes]
  IN --> DV[Divulgación]
```

La primera figura es un mapa visual de las veintisiete clases en el orden en que se estudian. La fase uno, en ámbar, ocupa las dos primeras filas. La fase dos, en azul, ocupa las cuatro filas siguientes. Cada fila se lee de izquierda a derecha, y la línea punteada indica el salto de una fase a la otra.

![Mapa de las veintisiete clases del bloque en dos fases](../../assets/diagrams/B94/01-mapa-de-clases.svg)

Hay un detalle de numeración que conviene entender. Las clases del núcleo avanzan de dos en dos porque cada una heredó dos fichas antiguas que se fusionaron. La numeración no indica dificultad. Lo que manda es la secuencia de estudio que ves en el mapa y en la tabla de clases.

La segunda figura es un embudo de alertas. Resume la idea más importante y más contraintuitiva del bloque: cuando lo que buscas es raro, incluso un detector bueno produce más alarmas falsas que verdaderas. Arriba están las cien mil operaciones sintéticas; en el medio, las alertas que llegan a una persona; abajo, cuántas son fraude real y cuántas son falsas alarmas. Volveremos sobre ella con los números exactos en el primer ejemplo guiado.

![Embudo de alertas con falsas alarmas y fraudes detectados](../../assets/diagrams/B94/02-embudo-de-alertas.svg)

En la figura, la caja de la izquierda representa a las personas inocentes señaladas por error, y la de la derecha, a los fraudes realmente descubiertos. La caja punteada recuerda lo que se escapa. Una buena política antifraude mira las tres cajas a la vez: no basta con contar los éxitos.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B94-C01 — Amenazas internas](B94-C01.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C03 — Segregación](B94-C03.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C05 — Trazas](B94-C05.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C07 — Conciliación](B94-C07.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C09 — Anomalías](B94-C09.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C11 — Falsos positivos](B94-C11.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C13 — Privacidad](B94-C13.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C15 — Controles de cambios](B94-C15.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C17 — Investigación autorizada](B94-C17.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C19 — Divulgación](B94-C19.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C21 — Taxonomía de fraude y amenazas internas](B94-C21.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C22 — Segregación de funciones](B94-C22.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C23 — Aprobación dual](B94-C23.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C24 — Trazabilidad de cambios](B94-C24.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C25 — Conciliación de transacciones](B94-C25.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C26 — Detección de anomalías supervisada](B94-C26.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C27 — Anomalías no supervisadas](B94-C27.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C28 — Falsos positivos y tasas base](B94-C28.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C29 — Calibración de alertas](B94-C29.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C30 — Revisión humana y debido proceso](B94-C30.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C31 — Privacidad y minimización](B94-C31.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C32 — Integridad de evidencias](B94-C32.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C33 — Auditoría de proveedores](B94-C33.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C34 — Controles de acceso y privilegios](B94-C34.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C35 — Fraude digital y suplantación](B94-C35.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C36 — Gestión de incidentes](B94-C36.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
| [B94-C37 — Simulación de incidentes defensivos](B94-C37.md) | 📝 ficha (por desarrollar) | B73, B91, B93 |
<!-- clases:fin -->

## Clase por clase

Aviso de estado: lo que sigue describe lo que se estudia en cada clase. Todas las clases de B94 son fichas por desarrollar; ninguna está terminada ni ha tenido revisión humana independiente. Las ideas de cada ficha se retoman con más calma en los apartados de conceptos clave y de ejemplos guiados.

### B94-C01 — Amenazas internas

La pregunta de esta clase es incómoda pero necesaria: qué pasa cuando el problema no viene de fuera, sino de alguien que ya tiene acceso. Una amenaza interna es el riesgo que procede de personas con permisos legítimos: empleados, contratistas o proveedores. La idea central es que el acceso es una forma de confianza, y la confianza se puede abusar, por mala fe o por descuido.

Un ejemplo breve: una persona de soporte puede ver todos los premios pendientes de pago. Casi siempre lo usa para ayudar. Pero si nadie revisa cuándo ni por qué consulta una cuenta concreta, ese acceso es una puerta abierta. La clase distingue entre el acto malicioso, el error honesto y la negligencia, porque la respuesta correcta es distinta en cada caso.

Lo que suele costar es hablar de esto sin caer en la sospecha generalizada. El objetivo no es desconfiar de las personas, sino diseñar sistemas donde ninguna persona necesite ser digna de confianza absoluta. Conecta con segregación (C03), con trazas (C05) y con privacidad (C13).

### B94-C03 — Segregación

Esta clase pregunta cómo se reparte el trabajo para que nadie pueda hacer solo algo peligroso de principio a fin. Segregar es separar tareas incompatibles entre personas distintas. La idea central es sencilla: quien registra no debería ser quien aprueba, y quien aprueba no debería ser quien paga.

Un ejemplo concreto: en una cuenta de premios, una persona da de alta al beneficiario, otra aprueba el importe y una tercera, o un sistema, ordena el pago. Para cometer un fraude hacen falta ahora dos o tres complicidades, no una. Lo que suele costar es entender que segregar no es burocracia sin sentido, sino reducir el daño posible de cada persona. Conecta con la clase de segregación de funciones (C22), con la aprobación dual (C23) y con los accesos (C34).

### B94-C05 — Trazas

Aquí se estudia cómo se deja constancia de lo que ocurre. Una traza, o registro de auditoría, es la anotación ordenada en el tiempo de quién hizo qué, cuándo y sobre qué objeto. La idea central es que sin traza no hay forma de reconstruir los hechos, y con una traza que se puede editar en silencio tampoco.

Un ejemplo breve: si un administrador cambia el límite de un premio de 500 a 5.000 y la traza lo anota con usuario, hora y valor anterior, el cambio puede revisarse. Si la traza puede borrarse por el mismo administrador, vale poco. Lo que cuesta es decidir qué registrar sin acumular tanto dato que nadie lo mire. Conecta con la trazabilidad de cambios (C24), con la integridad de evidencias (C32) y con la privacidad (C13).

### B94-C07 — Conciliación

La clase responde a una pregunta contable: cómo se comprueba que dos registros independientes cuentan la misma historia. Conciliar es comparar dos fuentes de datos sobre las mismas operaciones y explicar cada diferencia. La idea central es que un fraude o un error casi siempre rompe una igualdad que debía cumplirse, como que el total pagado coincida con el total aprobado.

Un ejemplo breve: el sistema interno dice que se pagaron 561,50 y el banco ficticio dice 330,50. La diferencia de 231,00 no es un dato; es una pregunta, y la conciliación la descompone en operaciones que faltan, que sobran o que difieren en importe. Lo que cuesta es la paciencia de seguir cada partida hasta el final. Conecta con la conciliación de transacciones (C25), con los sistemas transaccionales de B73 y con la auditoría de proveedores (C33).

### B94-C09 — Anomalías

Esta clase pregunta qué significa que algo sea «raro» y cómo se mide. Una anomalía es una observación que se aleja de lo que el resto de los datos hace habitual. La idea central es que raro no equivale a fraudulento: una anomalía es solo una invitación a mirar, nunca una prueba.

Un ejemplo breve: si los importes diarios de un puesto suelen rondar los cincuenta y de pronto aparece uno de 400, el dato llama la atención. Puede ser un error de tecleo, una venta legítima excepcional o un abuso. La clase enseña a cuantificar la distancia al comportamiento habitual y a no confundir distancia con culpa. Lo que cuesta es resistirse a leer una cifra como un veredicto. Conecta con las anomalías supervisadas (C26), las no supervisadas (C27) y los falsos positivos (C11).

### B94-C11 — Falsos positivos

La clase responde a por qué una alerta que acierta a menudo puede estar equivocada casi siempre. Un falso positivo es una alerta sobre algo que en realidad no es un problema. La idea central es que la utilidad de una alerta depende no solo de lo buena que sea, sino de lo frecuente que es aquello que busca.

Un ejemplo breve: si solo una operación de cada doscientas es fraudulenta y el detector se equivoca el dos por ciento de las veces con las legítimas, la mayoría de las alertas serán falsas. Lo que cuesta es que la intuición dice lo contrario. Conecta con las tasas base (C28), con la calibración (C29) y con la revisión humana (C30).

### B94-C13 — Privacidad

Esta clase pregunta cuánto se puede vigilar sin dañar a las personas vigiladas. La privacidad, en este contexto, es el derecho de las personas a que sus datos se usen solo para fines legítimos y en la medida necesaria. La idea central es la minimización: recoger y conservar solo lo imprescindible, durante el tiempo imprescindible.

Un ejemplo breve: para detectar duplicados de pago basta con un identificador seudonimizado, no hace falta ver el nombre completo. Lo que cuesta es aceptar que menos datos a veces significa menos capacidad de detección, y que hay que decidir con criterio. Conecta con la privacidad y minimización (C31), con las trazas (C05) y con la investigación autorizada (C17). Las normas concretas dependen de la jurisdicción y deben verificarse en fuente primaria.

### B94-C15 — Controles de cambios

La clase responde a cómo se evita que una modificación en el sistema abra un hueco sin que nadie lo note. Un control de cambios es el procedimiento por el que una modificación se solicita, se justifica, se revisa, se aprueba y se registra antes de aplicarse. La idea central es que muchos fraudes y fallos comienzan con un cambio legítimo en apariencia.

Un ejemplo breve: alguien modifica una regla de cálculo de premios. Con control de cambios, otra persona revisa la diferencia, y el registro dice qué se tocó, quién lo pidió y quién lo aprobó. Lo que cuesta es mantener el rigor en los cambios «pequeños» y «urgentes». Conecta con la trazabilidad de cambios (C24), con la aprobación dual (C23) y con la gestión de incidentes (C36).

### B94-C17 — Investigación autorizada

Esta clase pregunta cómo se investiga una sospecha sin cometer abusos. La investigación autorizada es la que se hace con mandato claro, alcance limitado, registro de lo actuado y respeto a los derechos de las personas implicadas. La idea central es que investigar no da carta blanca: quien investiga también está sujeto a control.

Un ejemplo breve: ante una alerta sobre un empleado, se pide autorización para consultar solo los registros relacionados con las operaciones señaladas, y todo acceso queda anotado. Lo que cuesta es ceñirse al alcance cuando uno «ya está dentro» y la curiosidad empuja a mirar más. Conecta con la revisión humana (C30), la integridad de evidencias (C32) y la privacidad (C13).

### B94-C19 — Divulgación

La clase responde a quién debe saber qué, cuándo y cómo, cuando se descubre un problema. La divulgación es la comunicación responsable de un hallazgo a las personas, organismos o clientes que tienen derecho o necesidad de conocerlo. La idea central es que ocultar y publicar de golpe son dos extremos erróneos, y que hay un camino intermedio ordenado.

Un ejemplo breve: al descubrir un fallo que permitía duplicar un pago, se informa primero a quien puede corregirlo, se fija un plazo razonable y se comunica después a las partes afectadas con datos exactos y sin acusar a nadie sin pruebas. Lo que cuesta es equilibrar transparencia, seguridad y presunción de inocencia. Los deberes legales de notificación dependen de cada jurisdicción y deben verificarse. Conecta con la gestión de incidentes (C36) y con la investigación (C17).

### B94-C21 — Taxonomía de fraude y amenazas internas

Esta clase pregunta cómo se clasifican los fraudes para poder hablar de ellos con orden. Una taxonomía es una clasificación con criterios explícitos. La idea central es que no todos los fraudes son iguales: se distinguen por quién lo comete (interno, externo, colusión), por qué se busca (apropiación de activos, falseamiento de información, corrupción) y por dónde entra (proceso, dato, persona).

Un ejemplo breve: un pago duplicado hecho por error, una factura falsa de un proveedor ficticio y una suplantación de identidad pertenecen a familias distintas y piden controles distintos. Lo que cuesta es no forzar cada caso en una casilla única, porque los límites son borrosos. Conecta con las amenazas internas (C01), el fraude digital (C35) y la auditoría de proveedores (C33).

### B94-C22 — Segregación de funciones

La clase profundiza en cómo se diseña la separación de tareas. La segregación de funciones se concreta en una matriz que muestra qué combinaciones de permisos serían peligrosas en manos de una sola persona. La idea central es que el riesgo está en las combinaciones, no en cada permiso aislado.

Un ejemplo breve: crear un proveedor y aprobar pagos a proveedores son tareas razonables por separado, pero juntas permiten pagar a un proveedor inventado. Lo que cuesta es que en equipos pequeños la separación completa no siempre es posible, y entonces se compensa con revisiones adicionales. Conecta con la segregación básica (C03), la aprobación dual (C23) y los accesos (C34).

### B94-C23 — Aprobación dual

Esta clase estudia el control de dos personas, a veces llamado «cuatro ojos». La aprobación dual exige que dos personas distintas autoricen una operación sensible antes de que se ejecute. La idea central es que el control solo vale si ambas personas revisan de verdad y si no pueden aprobar su propia solicitud.

Un ejemplo breve: un cambio del porcentaje de retorno de un juego ficticio requiere una persona que lo proponga y otra que lo apruebe, y el sistema impide que sean la misma. Lo que cuesta es el aprobador que firma sin mirar por rutina. Conecta con la segregación (C22), el control de cambios (C15) y la revisión humana (C30).

### B94-C24 — Trazabilidad de cambios

La clase pregunta cómo se reconstruye la historia completa de un dato o de una configuración. La trazabilidad de cambios es la capacidad de seguir cada modificación desde su origen hasta su estado actual. La idea central es la inmutabilidad práctica: los registros nuevos se añaden, los antiguos no se reescriben, y se puede demostrar que nadie los alteró.

Un ejemplo breve: una cadena de huellas en la que cada entrada incluye la huella de la anterior hace evidente cualquier alteración posterior. Lo que cuesta es entender que la huella detecta el cambio, pero no impide hacerlo. Conecta con las trazas (C05), el control de cambios (C15) y la integridad de evidencias (C32).

### B94-C25 — Conciliación de transacciones

Esta clase lleva la conciliación al nivel de la operación individual. Conciliar transacciones es emparejar cada registro de un libro con su contraparte en otro, y clasificar las que no tienen pareja o tienen importes distintos. La idea central es que las diferencias se agrupan en pocos tipos: faltante, sobrante y discrepancia de importe.

Un ejemplo breve: de cinco operaciones del libro interno, una no aparece en el extracto ajeno, otra aparece con 54,25 en vez de 45,25 y el extracto trae una más que el libro desconoce. Lo que cuesta es distinguir un desfase de fechas, que se resuelve solo, de una diferencia real. Conecta con la conciliación básica (C07), con las trazas y con la auditoría de proveedores (C33).

### B94-C26 — Detección de anomalías supervisada

La clase pregunta qué hacer cuando ya existen ejemplos etiquetados de fraude y de operación normal. En la detección supervisada un modelo aprende de casos pasados con la etiqueta «fraude» o «legítimo» y puntúa los nuevos. La idea central es que el modelo solo reconoce lo que se parece a lo que ya vio.

Un ejemplo breve: con un historial sintético etiquetado se entrena un clasificador y se mide cuántos fraudes encuentra y cuántas alarmas falsas genera. Lo que cuesta son dos cosas: que los fraudes etiquetados son pocos y a menudo llegan tarde, y que las etiquetas pueden estar equivocadas. Conecta con los falsos positivos (C11, C28) y con la calibración (C29).

### B94-C27 — Anomalías no supervisadas

Esta clase estudia el caso contrario: no hay etiquetas. La detección no supervisada busca observaciones que se alejan del patrón general sin saber de antemano qué es fraude. La idea central es medir la rareza respecto al grupo, con estadísticos robustos que no se dejen arrastrar por los propios valores extremos.

Un ejemplo breve: con la mediana y la desviación absoluta mediana, un importe de 400 entre valores cercanos a 50 destaca con claridad, mientras que con la media y la desviación estándar clásicas queda disimulado. Lo que cuesta es que la rareza depende de cómo se define lo normal. Conecta con las anomalías (C09), la privacidad (C31) y la revisión humana (C30).

### B94-C28 — Falsos positivos y tasas base

La clase afronta con números el problema que C11 presentó con intuición. La tasa base es la frecuencia con que ocurre aquello que se busca, antes de mirar ninguna señal. La idea central es el teorema de Bayes, que dice cómo se actualiza una probabilidad con una evidencia, aplicado a alertas.

Un ejemplo breve: con prevalencia de 0,5 %, sensibilidad de 90 % y 2 % de falsas alarmas, solo cerca del 18 % de las alertas son fraude real. Lo que cuesta es distinguir P(alerta | fraude) de P(fraude | alerta), que son cosas muy distintas. Conecta con C11, con la calibración (C29) y con la revisión humana (C30).

### B94-C29 — Calibración de alertas

Esta clase pregunta cómo se elige el umbral a partir del cual salta una alerta. Calibrar es ajustar el umbral y comprobar que las puntuaciones del detector se corresponden con frecuencias reales. La idea central es que el umbral es una decisión de coste, no solo de estadística: depende de cuántas alertas puede revisar el equipo y de cuánto cuesta cada tipo de error.

Un ejemplo breve: con capacidad para revisar unas mil alertas al día, un umbral que genera dos mil cuatrocientas no sirve, aunque detecte más. Lo que cuesta es renunciar a detectarlo todo. Conecta con las tasas base (C28), con la detección supervisada (C26) y con la gestión de incidentes (C36).

### B94-C30 — Revisión humana y debido proceso

La clase responde a cómo se garantiza que una decisión automática no acabe en una sanción injusta. El debido proceso es el conjunto de garantías mínimas: informar a la persona, permitirle responder, decidir con evidencia y poder revisar la decisión. La idea central es que la alerta inicia una revisión y nunca equivale a una condena.

Un ejemplo breve: una cuenta marcada por una puntuación alta se revisa con un segundo criterio y se da a su titular la posibilidad de explicar los movimientos antes de bloquearla. Lo que cuesta es la tentación de confiar en el automatismo por comodidad. Conecta con los falsos positivos (C11), la investigación (C17) y la aprobación dual (C23). Las garantías exactas dependen de la jurisdicción.

### B94-C31 — Privacidad y minimización

Esta clase baja la privacidad a técnicas concretas. La minimización, la seudonimización y la limitación de la finalidad son las tres herramientas principales: recoger menos, ocultar identidades cuando no hacen falta y no reutilizar datos para fines que no se anunciaron. La idea central es que la protección de datos y la detección de fraude se pueden diseñar juntas.

Un ejemplo breve: sustituir el nombre por un código estable permite detectar un mismo beneficiario repetido sin que el analista sepa quién es, y solo se revela la identidad si una investigación autorizada lo justifica. Lo que cuesta es conciliar la utilidad analítica con el derecho de las personas. Conecta con C13, con las anomalías no supervisadas (C27) y con la investigación (C17).

### B94-C32 — Integridad de evidencias

La clase pregunta cómo se conserva una prueba de modo que siga valiendo después. La integridad de la evidencia es la capacidad de demostrar que un dato no ha cambiado desde que se recogió. La idea central combina tres cosas: una huella criptográfica del contenido, un registro de quién lo manejó (cadena de custodia) y un almacenamiento que impida alterarlo.

Un ejemplo breve: al copiar un registro de operaciones se calcula su huella, se anota quién lo copió y cuándo, y se guarda la huella aparte. Si luego la huella no coincide, algo cambió. Lo que cuesta es la disciplina de documentar cada manejo. Conecta con las trazas (C05), la trazabilidad (C24) y la investigación (C17). Los requisitos probatorios los fija cada ordenamiento.

### B94-C33 — Auditoría de proveedores

Esta clase estudia el riesgo que entra por terceros. La auditoría de proveedores es la revisión periódica de lo que hacen quienes prestan un servicio crítico: cumplimiento, controles, registros y resultados. La idea central es que externalizar una tarea no externaliza la responsabilidad.

Un ejemplo breve: un proveedor ficticio de generación de números aleatorios entrega informes mensuales, y la auditoría contrasta sus totales con los propios y revisa que sus certificados estén vigentes. Lo que cuesta es auditar con respeto, sin acceso más allá del acordado. Conecta con la conciliación (C07, C25), con la auditoría de aleatoriedad de B93 y con los accesos (C34).

### B94-C34 — Controles de acceso y privilegios

La clase pregunta quién puede hacer qué y por cuánto tiempo. El control de acceso decide qué identidades pueden usar qué recursos. La idea central es el mínimo privilegio: cada persona o proceso recibe solo los permisos que necesita para su tarea, y los pierde cuando deja de necesitarlos.

Un ejemplo breve: una cuenta de analista que lee registros no debería poder editarlos, y los permisos de quien cambia de puesto se revisan al cambiar. Lo que cuesta es la acumulación silenciosa de permisos con los años. Conecta con la segregación (C03, C22), con la seguridad informática de B91 y con las amenazas internas (C01).

### B94-C35 — Fraude digital y suplantación

Esta clase estudia cómo se defiende una organización de quien se hace pasar por otro. La suplantación es actuar con la identidad de alguien, mediante engaño o credenciales robadas. La idea central es defensiva: reconocer las señales, verificar por un segundo canal y proteger las cuentas con autenticación fuerte.

Un ejemplo breve: llega un mensaje que parece de la dirección pidiendo un pago urgente. El procedimiento correcto es confirmar la petición por otro medio conocido, antes de ejecutar nada. Lo que cuesta es que la urgencia y la apariencia de autoridad apagan el espíritu crítico. No se enseñan técnicas de ataque, sino de reconocimiento y respuesta. Conecta con los accesos (C34), los incidentes (C36) y la taxonomía (C21).

### B94-C36 — Gestión de incidentes

La clase responde a qué se hace cuando ya ha ocurrido. La gestión de incidentes es el proceso ordenado de detectar, contener, investigar, resolver y aprender de un suceso que afecta a la integridad. La idea central es que improvisar en plena crisis cuesta más que haber ensayado.

Un ejemplo breve: una conciliación revela un descuadre; se contiene congelando los pagos afectados, se preserva la evidencia, se analiza la causa y se corrige el control que falló. Lo que cuesta es documentar mientras se actúa. Conecta con la divulgación (C19), la integridad de evidencias (C32) y la simulación (C37).

### B94-C37 — Simulación de incidentes defensivos

La última clase ofrece un ensayo. Un simulacro defensivo es un ejercicio planificado, con datos sintéticos y en un entorno propio, donde el equipo practica detectar y responder a un incidente inventado. La idea central es que los planes escritos no valen hasta que se ponen a prueba.

Un ejemplo breve: se «inyecta» en un entorno de pruebas un descuadre ficticio y se mide cuánto tarda el equipo en detectarlo, contenerlo y comunicarlo. Lo que cuesta es tratar el simulacro como aprendizaje y no como examen para buscar culpables. Siempre se hace con autorización y sobre sistemas propios. Conecta con todo el bloque, en especial con la gestión de incidentes (C36) y la calibración (C29).

## Conceptos clave paso a paso

### El triángulo del fraude: presión, oportunidad y justificación

Una idea clásica en el estudio del fraude interno propone que, para que una persona cometa una apropiación, suelen coincidir tres factores. Hay una presión (una necesidad o un incentivo), una oportunidad (un hueco en los controles) y una justificación (una historia que la persona se cuenta para aceptar lo que hace). Es un modelo de ayuda para pensar, no una ley.

Lo útil para nosotros es que de los tres factores solo uno es plenamente controlable desde el diseño del sistema: la oportunidad. No podemos conocer la presión de cada persona ni leer sus justificaciones. Sí podemos cerrar huecos, separar tareas y dejar huellas. Por eso casi todo el bloque trata de reducir oportunidades, y por eso conviene leer el triángulo con cautela: no sirve para sospechar de quien pasa un mal momento.

### Prevenir, detectar y responder

Los controles se agrupan en tres funciones. Los preventivos impiden que algo ocurra, como exigir dos aprobaciones. Los detectivos descubren lo que ya pasó, como la conciliación mensual. Los correctivos limitan el daño y restauran la situación, como revertir un pago y revisar el control que falló.

Ninguna función basta sola. Un sistema solo preventivo es rígido y caro, y tarde o temprano alguien encuentra un rodeo. Uno solo detectivo llega siempre después del daño. La combinación sensata pone controles preventivos en lo grave y lo irreversible, y detectivos en lo frecuente y reversible. Esta distinción reaparece en casi todas las clases.

### Mínimo privilegio y segregación

El mínimo privilegio dice que cada identidad recibe solo lo que necesita. La segregación dice que las tareas que juntas permitirían un abuso se reparten entre identidades distintas. Aunque se parecen, responden a preguntas diferentes. El mínimo privilegio limita cuánto puede hacer una persona. La segregación limita qué combinaciones puede reunir.

Una analogía: la caja fuerte de un banco tiene dos llaves en manos distintas. Ninguna persona con una sola llave puede abrirla, y además cada llave solo sirve para esa caja. La analogía tiene un límite: si las dos personas se ponen de acuerdo, la caja se abre. Esa colusión es el punto débil de cualquier control basado en personas, y se mitiga con rotación, con revisiones independientes y con trazas que ninguna de las dos pueda editar.

### Traza, huella e inmutabilidad práctica

Una huella criptográfica, o hash, es un resumen de longitud fija que se calcula a partir de unos datos. Si cambia un solo carácter de los datos, la huella cambia por completo. Eso permite detectar alteraciones sin guardar una copia entera. Si cada entrada del registro incluye la huella de la anterior, se forma una cadena: alterar una entrada antigua rompe todas las posteriores.

Hay que entender con claridad qué hace y qué no hace. La cadena de huellas no impide que alguien modifique el registro. Hace que la modificación sea detectable, siempre que alguien conserve las huellas correctas en un lugar que el modificador no controle. Por eso el control completo exige guardar copias de las huellas aparte, con permisos distintos.

### Conciliación: la igualdad que debe cumplirse

Conciliar es comprobar una igualdad entre dos fuentes independientes. Si las dos fuentes comparten la misma debilidad, la igualdad no prueba nada. Por eso la independencia importa tanto: un libro interno contra un extracto bancario es una buena conciliación; un libro contra una copia de sí mismo no lo es.

El método tiene tres pasos. Primero se comparan los totales. Segundo, si no coinciden, se emparejan las partidas una a una por identificador. Tercero, se clasifican las diferencias en faltantes, sobrantes y discrepancias de importe, y se explica cada una. Cuando la suma de las explicaciones iguala la diferencia total, la conciliación está cerrada. Lo que queda sin explicar es lo que merece investigación.

### Anomalía no es fraude

Detectar anomalías consiste en medir cuánto se aleja un dato de lo habitual. Hay dos grandes familias. En la supervisada se dispone de ejemplos etiquetados y se entrena un modelo para reconocer lo parecido. En la no supervisada no hay etiquetas y se mide la rareza respecto al conjunto.

Para la rareza se usan medidas de distancia. Una muy conocida es la puntuación z, que cuenta cuántas desviaciones estándar separan un valor de la media. Tiene un defecto: los propios valores extremos inflan la media y la desviación y se camuflan. Una alternativa robusta usa la mediana y la desviación absoluta mediana, que apenas se mueven por un valor extremo. En cualquiera de los casos, la anomalía solo señala dónde mirar. La conclusión sobre qué ocurrió pertenece a la revisión y a la evidencia.

### Tasas base y la fórmula de Bayes en lenguaje llano

La sensibilidad es la proporción de fraudes reales que el detector señala. La tasa de falsas alarmas es la proporción de operaciones legítimas que señala por error. La prevalencia, o tasa base, es la proporción de fraudes entre todas las operaciones. La precisión, o valor predictivo positivo, es la proporción de alertas que son fraude real.

La precisión no se deduce solo de la sensibilidad y la tasa de falsas alarmas. Depende también de la prevalencia. Con la fórmula de Bayes: P(fraude | alerta) = P(alerta | fraude) · P(fraude) / P(alerta). Aquí P(fraude | alerta) es la probabilidad de que sea fraude sabiendo que hubo alerta; P(alerta | fraude) es la sensibilidad; P(fraude) es la prevalencia; y P(alerta) es la probabilidad total de alerta, que suma las alertas verdaderas y las falsas. La manera más fácil de entenderlo es contar personas, como haremos en el primer ejemplo.

### Calibrar es decidir con costes

Un detector produce una puntuación. El umbral convierte la puntuación en alerta. Un umbral bajo detecta más fraudes y genera más alertas falsas. Uno alto genera menos alertas pero deja pasar más fraudes. No hay un valor correcto en abstracto. Hay uno razonable dado cuántas alertas puede revisar el equipo, cuánto cuesta cada fraude no detectado y cuánto daño causa cada falsa acusación.

Una calibración honesta incluye además una comprobación: de las operaciones con puntuación del 80 %, ¿aproximadamente el 80 % son fraude? Si no lo son, la puntuación no es una probabilidad y no debe leerse como tal. Calibrar también significa revisar el umbral con el tiempo, porque los defraudadores se adaptan y los datos cambian.

### Debido proceso y presunción de inocencia

Una alerta es una hipótesis. Entre la hipótesis y la consecuencia sobre una persona debe haber pasos: revisión por alguien que entienda el contexto, posibilidad de explicar, decisión motivada y vía de recurso. Esto no es un adorno ético. Es también una cuestión de eficacia, porque las falsas acusaciones desgastan la confianza interna, y un equipo que no confía no colabora con las investigaciones.

El principio tiene un reflejo técnico: todo modelo que influya en una decisión sobre personas debe poder explicarse lo bastante como para que la revisión humana tenga algo que revisar. Una puntuación opaca que nadie entiende convierte la revisión en un sello de goma.

### Privacidad por diseño en el antifraude

Vigilar tiene un coste en intimidad. La minimización recoge menos. La seudonimización sustituye identidades por códigos mientras no hagan falta. La limitación de finalidad impide reutilizar datos recogidos para un fin con otro distinto. La retención limitada borra lo que ya no se necesita.

Estas medidas no son un freno al antifraude, sino un modo de hacerlo sostenible. Un sistema que acumula datos personales sin límite se convierte en un riesgo en sí mismo: es un tesoro para un atacante y una tentación para un curioso interno. Las obligaciones concretas dependen de la jurisdicción y de la fecha, y deben verificarse con el texto vigente.

### Evidencia, cadena de custodia e incidentes

Una evidencia es útil si se puede demostrar que es auténtica y que no ha cambiado. La cadena de custodia documenta cada persona que la manejó, cuándo y para qué. Un incidente bien gestionado sigue fases: preparación, detección, contención, erradicación, recuperación y lecciones aprendidas. La última se olvida con más frecuencia y es la que mejora el sistema.

Un hábito resume todo esto: cuando algo sospechoso aparezca, primero se preserva y luego se analiza. Apagar, borrar o «limpiar» antes de copiar destruye justo lo que habría explicado lo sucedido.

## Ejemplos guiados

Todos los números de esta sección se comprobaron ejecutando código en Python con datos sintéticos. Los casos son inventados y no se refieren a ninguna persona ni entidad real.

### Ejemplo 1: contar personas para entender una alerta

Imagina cien mil operaciones sintéticas. La prevalencia de fraude es 0,5 %. El detector tiene una sensibilidad del 90 % y una tasa de falsas alarmas del 2 %. ¿Qué proporción de las alertas es fraude real?

Paso 1: fraudulentas = 100.000 × 0,005 = 500. Legítimas = 100.000 − 500 = 99.500.

Paso 2: alertas verdaderas = 500 × 0,90 = 450. Fraudes no detectados = 500 − 450 = 50.

Paso 3: alertas falsas = 99.500 × 0,02 = 1.990.

Paso 4: alertas totales = 450 + 1.990 = 2.440. Precisión = 450 / 2.440 ≈ 0,1844, es decir, cerca del 18,4 %.

```python
N, prev, sens, fpr = 100000, 0.005, 0.90, 0.02
fraude = N * prev
legit = N - fraude
vp = fraude * sens
fp = legit * fpr
print(vp, fp, vp / (vp + fp))   # 450.0 1990.0 0.1844...
```

Lectura: aunque el detector parece bueno, más de ocho de cada diez alertas son falsas. Es el embudo de la segunda figura. Ahora cambia solo la tasa de falsas alarmas a 0,2 %: las alertas falsas bajan a 199 y la precisión sube a 450 / (450 + 199) ≈ 69,3 %. La lección es que, cuando lo buscado es raro, reducir las falsas alarmas vale más que subir la sensibilidad unos puntos.

### Ejemplo 2: conciliar dos libros paso a paso

El libro interno tiene cinco operaciones: T1 por 120,50; T2 por 80,00; T3 por 45,25; T4 por 300,00 y T5 por 15,75. El extracto externo ficticio tiene T1 por 120,50; T2 por 80,00; T3 por 54,25; T5 por 15,75 y T6 por 60,00.

Paso 1: total interno = 120,50 + 80,00 + 45,25 + 300,00 + 15,75 = 561,50. Total externo = 120,50 + 80,00 + 54,25 + 15,75 + 60,00 = 330,50. La diferencia (externo menos interno) es −231,00.

Paso 2: se emparejan por identificador. T4 solo está en el libro interno: faltante de 300,00. T6 solo está en el extracto: sobrante de 60,00. T3 está en ambos con importes distintos: 54,25 menos 45,25 deja una discrepancia de +9,00.

Paso 3: se suman las explicaciones: −300,00 + 60,00 + 9,00 = −231,00. Coincide con la diferencia total, así que la conciliación queda cerrada.

```python
interno = {"T1":120.50,"T2":80.00,"T3":45.25,"T4":300.00,"T5":15.75}
externo = {"T1":120.50,"T2":80.00,"T3":54.25,"T5":15.75,"T6":60.00}
print(sum(interno.values()), sum(externo.values()))   # 561.5 330.5
print(sum(externo.values()) - sum(interno.values()))  # -231.0
```

Lectura: cerrar la cuenta no resuelve el caso. Queda por explicar si T4 es un pago retenido, un error o algo peor, si T6 es una operación legítima no registrada y por qué T3 difiere en 9,00. Son tres preguntas para la investigación autorizada, no tres conclusiones.

### Ejemplo 3: una cadena de huellas delata una alteración

Se registran tres eventos de un sistema ficticio: «alta usuario U1», «cambio limite 500» y «aprobacion A7». Cada entrada se resume con SHA-256 sobre la huella anterior más el texto. Las huellas abreviadas a doce caracteres son: c7017932a5ba, 97fafc5c52e9 y 581136e1f417.

Ahora alguien cambia en el segundo evento el valor 500 por 5000. La primera huella no cambia, porque no depende de nada posterior: c7017932a5ba. La segunda pasa a c6d5e07d83a6 y la tercera a 8e4ff4b57f2e, aunque el tercer texto sea idéntico. Al comparar con las huellas guardadas aparte, el cambio queda a la vista y se sabe además a partir de qué entrada ocurrió.

```python
import hashlib
def h(s): return hashlib.sha256(s.encode()).hexdigest()
prev = "0" * 64
for e in ["alta usuario U1", "cambio limite 500", "aprobacion A7"]:
    prev = h(prev + "|" + e)
    print(e, prev[:12])
```

Lectura: la cadena no evita la alteración, pero la hace detectable y la localiza. Funciona solo si las huellas de referencia se guardan donde el posible alterador no pueda tocarlas.

### Ejemplo 4: un valor extremo que la media disimula

Los importes diarios sintéticos de un puesto son 52, 48, 50, 55, 47, 51, 49, 53, 50, 46 y 400. Con la media y la desviación estándar poblacional, la media es cerca de 81,9 y la desviación cerca de 100,6. La puntuación z del valor 400 es (400 − 81,9) / 100,6 ≈ 3,16. Con un corte habitual en 3,5 no se marcaría.

Con la versión robusta: la mediana es 50. Las diferencias absolutas respecto a 50 tienen mediana 2, que es la desviación absoluta mediana. La puntuación robusta modificada vale 0,6745 · (400 − 50) / 2 ≈ 118,0, enormemente superior a 3,5. El valor sí se marca, y ningún otro.

```python
import statistics as st
x = [52,48,50,55,47,51,49,53,50,46,400]
m = st.median(x); mad = st.median([abs(v - m) for v in x])
print(m, mad, 0.6745 * (400 - m) / mad)          # 50 2 118.04
print((400 - st.mean(x)) / st.pstdev(x))          # 3.16
```

Lectura: el propio valor extremo infla la media y la desviación y se esconde. Marcarlo solo quiere decir «mirad este». Podría ser un error de tecleo o una venta legítima excepcional.

### Ejemplo 5: calibrar el umbral con capacidad limitada

Con las mismas cien mil operaciones y 500 fraudes, comparemos tres configuraciones del detector. La primera tiene sensibilidad del 95 % y 5 % de falsas alarmas. La segunda, 90 % y 2 %. La tercera, 70 % y 0,5 %.

Primera: alertas verdaderas 475, falsas 4.975, total 5.450, precisión ≈ 8,7 %. Segunda: 450, 1.990, total 2.440, precisión ≈ 18,4 %. Tercera: 350, 498, total 848, precisión ≈ 41,3 %.

```python
for fpr, sens in [(0.05, 0.95), (0.02, 0.90), (0.005, 0.70)]:
    vp, fp = 500 * sens, 99500 * fpr
    print(round(vp), round(fp), round(vp + fp), round(vp / (vp + fp), 3))
```

Supón que el equipo puede revisar como máximo unas mil alertas al día durante el periodo analizado. Solo la tercera configuración cabe en esa capacidad, pero deja sin detectar 150 de los 500 fraudes. La segunda detecta más, pero produce 2.440 alertas, que desbordan al equipo. La respuesta no es un único «mejor»: es una decisión que pesa capacidad, coste del fraude no detectado y daño de las falsas acusaciones. Es un caso de análisis, no una receta.

### Ejemplo 6: dos controles independientes

Supón que un control preventivo detiene un 70 % de los intentos de cierto tipo y otro, independiente del primero, detiene un 60 %. ¿Qué proporción se escapa a ambos? Si son independientes, se escapa 0,3 × 0,4 = 0,12, es decir, el 12 %. Y se detiene 1 − 0,12 = 0,88, el 88 %.

La palabra decisiva es independiente. Si los dos controles fallan por la misma causa, por ejemplo porque dependen de la misma persona o de la misma configuración, la cuenta anterior es demasiado optimista. En el caso extremo de dependencia total, el segundo control no añade nada. Por eso la aprobación dual solo protege si los dos aprobadores son de verdad personas distintas con acceso a información distinta.

```python
print(1 - (1 - 0.7) * (1 - 0.6), 0.3 * 0.4)   # 0.88 0.12
```

## Errores frecuentes y malentendidos

**Confundir sensibilidad con precisión.** Decir «el detector acierta el 90 %» no significa que el 90 % de las alertas sean fraude. La sensibilidad habla de los fraudes que se ven. La precisión habla de las alertas que lo son. Con prevalencia baja, la segunda puede ser mucho menor.

**Olvidar la tasa base.** Es el error más extendido. Se mira solo cuánto acierta la prueba y no cuán frecuente es lo que se busca. El remedio es contar personas, como en el primer ejemplo.

**Tratar una anomalía como una prueba.** Un valor raro es una invitación a mirar. Tomarlo por una acusación vulnera la presunción de inocencia y produce daño.

**Creer que más datos personales significa más seguridad.** Acumular información que no se necesita aumenta el riesgo. La minimización protege a las personas y a la organización.

**Suponer que los controles se suman sin más.** Dos controles solo multiplican su eficacia si fallan por razones independientes. Si dependen de la misma persona o del mismo sistema, se parecen a uno solo.

**Aprobar por rutina.** Una aprobación dual con firmas automáticas es teatro de control. Mide cuánto tiempo y cuántas observaciones hay en las aprobaciones: si nunca hay ninguna, algo falla.

**Confiar en que la traza «lo registra todo».** Una traza que el propio vigilado puede editar o borrar no sirve. Además hay que registrar los eventos correctos: demasiados, y nadie los lee.

**Reescribir el registro para «corregir» un error.** La corrección honesta añade un asiento nuevo que explica el cambio. Sobrescribir destruye la trazabilidad.

**Investigar sin alcance.** Entrar a mirar «ya que estamos» más allá de lo autorizado convierte al investigador en un riesgo. El alcance se define antes y se registra.

**Pensar que la inteligencia artificial puede predecir un sorteo aleatorio.** No puede. Un generador genuinamente aleatorio no se anticipa ni con aprendizaje automático ni con computación cuántica. Lo que sí se vigila es el proceso humano y técnico que rodea al sorteo.

**Ocultar un incidente por miedo a la reputación.** Retrasar la comunicación suele agravar el daño. La divulgación ordenada protege más que el silencio, aunque los deberes concretos deben verificarse en cada jurisdicción.

**Hacer simulacros como examen.** Si el ejercicio se vive como una evaluación de personas, se esconderán los fallos. El simulacro mide el sistema, no a los individuos.

## Glosario bilingüe

- **Fraude / fraud**: engaño deliberado para obtener un beneficio indebido.
- **Amenaza interna / insider threat**: riesgo procedente de alguien con acceso legítimo.
- **Segregación de funciones / segregation of duties**: reparto de tareas para que nadie controle un proceso entero.
- **Aprobación dual / dual control, four-eyes principle**: dos personas autorizan una operación sensible.
- **Mínimo privilegio / least privilege**: dar solo los permisos necesarios.
- **Traza de auditoría / audit trail**: registro ordenado de quién hizo qué y cuándo.
- **Huella criptográfica / hash**: resumen de longitud fija que cambia si cambian los datos.
- **Cadena de custodia / chain of custody**: registro de quién manejó una evidencia.
- **Conciliación / reconciliation**: comparación de dos registros independientes sobre lo mismo.
- **Anomalía / anomaly, outlier**: observación que se aleja del comportamiento habitual.
- **Aprendizaje supervisado / supervised learning**: modelo entrenado con ejemplos etiquetados.
- **Aprendizaje no supervisado / unsupervised learning**: búsqueda de patrones sin etiquetas.
- **Falso positivo / false positive**: alerta sobre algo que no es un problema.
- **Falso negativo / false negative**: problema real que no genera alerta.
- **Sensibilidad / sensitivity, recall**: proporción de casos reales que se detectan.
- **Precisión / precision, positive predictive value**: proporción de alertas que son casos reales.
- **Tasa base / base rate, prevalence**: frecuencia del suceso buscado antes de mirar señales.
- **Umbral / threshold**: valor de la puntuación a partir del cual salta la alerta.
- **Calibración / calibration**: ajuste para que las puntuaciones correspondan a frecuencias reales.
- **Debido proceso / due process**: garantías mínimas antes de una decisión que afecta a una persona.
- **Minimización de datos / data minimization**: recoger solo lo imprescindible.
- **Seudonimización / pseudonymization**: sustituir identidades por códigos reversibles solo con autorización.
- **Control de cambios / change management**: procedimiento para solicitar, revisar y registrar modificaciones.
- **Gestión de incidentes / incident response**: proceso para detectar, contener y resolver un suceso.
- **Divulgación responsable / responsible disclosure**: comunicación ordenada de un hallazgo.
- **Suplantación / impersonation, spoofing**: actuar con la identidad de otro mediante engaño.
- **Colusión / collusion**: acuerdo entre varias personas para eludir un control.
- **Simulacro / tabletop exercise, drill**: ensayo planificado de una respuesta.

## Al terminar podrás

- Clasificar un caso de fraude o amenaza interna según quién, por qué y por dónde, y explicar qué control encaja con cada tipo.
- Diseñar una matriz sencilla de segregación de funciones y señalar qué combinaciones de permisos son peligrosas.
- Explicar por qué la aprobación dual solo protege si los aprobadores son independientes y revisan de verdad.
- Describir qué debe registrar una traza, y construir y verificar una cadena de huellas con datos sintéticos.
- Conciliar dos libros, clasificar las diferencias en faltantes, sobrantes y discrepancias, y comprobar que las explicaciones suman la diferencia total.
- Calcular la precisión de un detector a partir de la prevalencia, la sensibilidad y la tasa de falsas alarmas, contando personas.
- Distinguir una detección supervisada de una no supervisada y elegir entre media y mediana según haya valores extremos.
- Argumentar un umbral de alerta teniendo en cuenta capacidad de revisión y costes de ambos errores.
- Describir las garantías de una revisión humana y las medidas de privacidad por diseño.
- Explicar cómo se preserva una evidencia y qué fases tiene la gestión de un incidente.
- Planificar un simulacro defensivo con datos sintéticos y autorización explícita.

## El hilo entre las clases

Las veintisiete clases cuentan una sola historia con cinco actos. El primero es entender la amenaza: la taxonomía y las amenazas internas muestran quién puede dañar el sistema y por dónde. El segundo es prevenir: segregación, aprobación dual, accesos y control de cambios cierran oportunidades.

El tercero es dejar memoria: trazas, trazabilidad e integridad de evidencias garantizan que lo ocurrido pueda reconstruirse. El cuarto es detectar con cabeza: conciliación, anomalías, tasas base y calibración convierten datos en alertas útiles y evitan inundar al equipo. El quinto es actuar con garantías: revisión humana, privacidad, investigación autorizada, divulgación e incidentes protegen a las personas y a la organización cuando algo sale mal.

Hay tres hilos transversales. El primero es la evidencia: toda afirmación sobre un fraude debe apoyarse en datos que se puedan comprobar. El segundo es la proporcionalidad: cada control y cada vigilancia deben guardar relación con el riesgo que atajan. El tercero es el cuidado de las personas: detrás de cada alerta hay alguien que puede ser inocente.

Las conexiones entre bloques son igual de claras. La conciliación se apoya en lo aprendido en sistemas transaccionales. Los accesos y el fraude digital se apoyan en seguridad informática. La confianza en un sorteo se apoya en la auditoría de aleatoriedad. Y lo que aquí se estudia sobre evidencia prepara el siguiente bloque, dedicado a certificación y estándares.

## Debates abiertos y límites

**Vigilancia frente a confianza.** Cuanto más se vigila, más se detecta, pero también se erosiona la confianza y se invade la intimidad. No hay una respuesta universal. La proporcionalidad y la transparencia sobre qué se vigila y para qué son los mejores aliados.

**Modelos opacos frente a explicabilidad.** Los modelos complejos pueden detectar más, pero cuesta explicar por qué marcan algo, y sin explicación el debido proceso se debilita. Es un compromiso real entre rendimiento y rendición de cuentas.

**Sesgo en los datos de fraude.** Un modelo entrenado con fraudes ya descubiertos aprende de dónde se miró, no de dónde hay fraude. Si históricamente se revisó más a cierto grupo, el modelo repetirá y amplificará ese sesgo. Cómo medirlo y corregirlo es una cuestión abierta.

**Adaptación del adversario.** Quien defrauda aprende de los controles y cambia de táctica. Un detector que funcionaba deja de funcionar. Esto obliga a revisar y recalibrar, y limita cualquier promesa de eficacia permanente.

**Qué cuenta como evidencia y cuánto vale.** Los requisitos para que una prueba digital sea admisible dependen de cada ordenamiento y cambian con el tiempo. Lo que aquí se enseña es el método técnico de preservación; el valor jurídico debe consultarse con fuente primaria y profesionales cualificados.

**Divulgación: plazos y deberes.** Cuándo y a quién hay que notificar un incidente depende de la jurisdicción, del tipo de dato y de la fecha. Ninguna regla se presume universal.

**Límites del programa.** Este bloque no es asesoría jurídica, de cumplimiento ni de seguridad para un caso concreto. Los casos son ficticios y las cifras son didácticas. Ninguna técnica enseñada se debe usar contra sistemas o personas sin autorización, y nada de lo aquí descrito predice sorteos genuinamente aleatorios.

## Cómo estudiar el bloque

Sigue la secuencia del mapa: primero amenaza, luego prevención, después detección y por último respuesta. No saltes a las técnicas de detección sin haber entendido la segregación y las trazas, porque lo que se detecta depende de lo que se registra.

Dedica a cada clase tres momentos. Primero lee la ficha y escribe con tus palabras la pregunta que responde. Segundo, trabaja el ejemplo a mano con números pequeños y comprueba después con Python. Tercero, inventa un caso ficticio propio y analízalo con las tres preguntas del principio: quién pierde por exceso, quién pierde por defecto y quién revisa.

Con las tasas base, practica contando personas. Toma una prevalencia, una sensibilidad y una tasa de falsas alarmas, y construye el embudo antes de aplicar ninguna fórmula. Si lo haces cinco veces con cifras distintas, la intuición se corrige sola.

Para la conciliación y las trazas, prepara pequeños conjuntos sintéticos de diez a veinte filas, introduce a propósito un faltante, un sobrante y una discrepancia, y comprueba que tu método los encuentra y que las explicaciones suman. Después altera una entrada de una cadena de huellas y observa cuántas huellas posteriores cambian.

Estudia en parejas cuando puedas. Es una buena manera de practicar la aprobación dual: uno propone un control y el otro intenta encontrarle el punto débil, siempre sobre papel y con casos inventados. Y reserva un rato al final de cada semana para revisar tus errores: son tu mejor material de estudio.

Respeta siempre el marco del bloque. Todo se practica con datos sintéticos, en entornos propios y con autorización. Si en algún momento te surge la duda de si un ejercicio cruza esa línea, lo cruza: no lo hagas y consúltalo.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones a la vez. Has estudiado las veintisiete clases en su secuencia y has hecho los ejercicios. Has respondido la autoevaluación del bloque y sabes explicar cada respuesta, no solo repetirla. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento y justificar cada paso.

Como prueba final, intenta lo siguiente sin mirar. Construye el embudo de alertas con una prevalencia de 1 %, una sensibilidad del 80 % y un 3 % de falsas alarmas, y calcula la precisión. Concilia dos listas pequeñas y demuestra que tus explicaciones suman la diferencia. Explica en voz alta por qué una cadena de huellas detecta una alteración pero no la impide. Argumenta qué umbral elegirías con una capacidad de revisión dada. Y describe qué garantías ofrecerías a una persona señalada por un detector antes de tomar cualquier medida.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente.

## Referencias

- Cressey, D. R., *Other People's Money*: estudio clásico sobre la apropiación indebida por personas de confianza, origen del llamado triángulo del fraude. Consulta en línea no verificada de la edición.
- Association of Certified Fraud Examiners, *Report to the Nations*: informe periódico sobre fraude ocupacional. Consulta en línea no verificada de la edición y de las cifras vigentes.
- NIST, *Computer Security Incident Handling Guide* (SP 800-61): guía de referencia para la gestión de incidentes. Consulta en línea no verificada de la revisión vigente.
- Chandola, V., Banerjee, A. y Kumar, V., «Anomaly Detection: A Survey»: revisión muy citada sobre detección de anomalías. Consulta en línea no verificada.
- Kahneman, D., *Pensar rápido, pensar despacio*: sobre los sesgos de juicio, útil para entender el olvido de la tasa base. Consulta en línea no verificada de la edición.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B93 Auditoría de aleatoriedad](../B93/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B95 Certificación y estándares →](../B95/README.md)**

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
