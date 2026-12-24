<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 73 — Sistemas transaccionales

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 186 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-186-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B72 Datos e ingeniería](../B72/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B74 Infraestructura →](../B74/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 73 — Sistemas transaccionales](../../assets/diagramas/bloques/B73.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque estudia cómo se construye un sistema que mueve dinero sin perderlo, sin duplicarlo y sin inventarlo. Aquí todo el dinero es sintético: son cifras de práctica, no cuentas reales ni dinero de nadie. Lo que importa es la disciplina de ingeniería que hay detrás.

Piensa en una libreta de cuentas de una tienda de barrio. Cada vez que alguien paga, se anota una línea. Si la libreta está bien llevada, puedes reconstruir cualquier saldo sumando líneas. Si alguien arranca una hoja, o anota dos veces el mismo pago, la libreta miente. Un sistema transaccional es esa libreta, pero llevada por programas que trabajan a toda velocidad, a veces muchos a la vez, y que a veces fallan a mitad de una anotación.

El bloque responde a una pregunta central: ¿cómo diseñamos el sistema para que, pase lo que pase, las cuentas sigan cuadrando? La respuesta tiene varias piezas. La primera es un registro llamado libro mayor (en inglés, *ledger*), donde cada movimiento deja una huella. La segunda es la partida doble: cada movimiento tiene dos lados que se compensan. La tercera son las propiedades de una transacción, resumidas con la sigla ACID, que garantizan que un grupo de pasos se ejecute entero o no se ejecute.

Después viene lo que ocurre cuando hay prisa y fallos. Dos procesos pueden leer el mismo saldo a la vez y pisarse. Una red puede caerse justo después de enviar un pago, y el cliente reintenta. Un mensaje puede llegar dos veces. El bloque enseña a defenderse de todo eso con identificadores únicos, claves de idempotencia, bandejas de salida y de entrada, y pruebas de concurrencia.

También se estudia la mirada de fuera: la conciliación, que compara nuestro libro con las listas de otros sistemas; los reversos y las correcciones, que arreglan errores sin borrar la historia; y la auditoría, que permite demostrar qué pasó y quién lo autorizó. Todo ello sin exponer datos sensibles.

Este documento es una guía de estudio. No sustituye a las clases, pero explica con calma lo que se estudia en ellas, cómo se conectan y qué se espera que domines al final. Los ejemplos con números se han comprobado ejecutando código en Python con una base de datos pequeña en memoria.

Una advertencia sobre el estado del trabajo. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Este texto describe lo que se estudia; no afirma que las clases estén escritas, y nada aquí sustituye una revisión humana independiente.

Otra advertencia, esta de alcance. Este bloque no te enseña a operar un banco ni a cumplir una norma concreta de pagos. No da asesoría jurídica ni financiera. Enseña ideas de ingeniería y de análisis que valen para cualquier sistema que lleve cuentas. Cuando una regla depende de un país, una fecha o un contrato, se dice que debe verificarse con la fuente primaria.

## Por qué está en ese lugar de la ruta

El bloque 73 tiene dos prerrequisitos: [B71](../B71/README.md), sobre arquitectura de software, y [B72](../B72/README.md), sobre datos e ingeniería. La justificación del propio bloque lo resume así: el dinero sintético y los eventos requieren integridad contable y seguridad transaccional.

De B71 se hereda la forma de pensar en piezas. Un sistema transaccional casi nunca es un solo programa. Es un conjunto de servicios que se hablan por mensajes: uno recibe la orden, otro anota el movimiento, otro avisa al cliente. Saber qué es un servicio, qué es un evento y qué significa que dos partes estén acopladas te ahorra mucho esfuerzo cuando aparezcan las bandejas de salida y de entrada.

De B72 se hereda el trato con los datos. Aquí se usan tablas, claves, restricciones, consultas y la idea de que un dato tiene un esquema y una calidad. Una transacción es, en el fondo, una forma de modificar datos con garantías. Si no tienes claro qué es una clave primaria o una restricción de una tabla, conviene repasarlo antes.

¿Por qué después y no antes? Porque las garantías transaccionales solo se entienden bien cuando ya se ha sufrido, aunque sea en teoría, el problema que resuelven. Quien no ha visto datos corruptos no valora una restricción. Quien no ha diseñado un servicio no entiende por qué un reintento es peligroso.

Este bloque también conecta con la parte del programa que habla de dinero y de riesgo. Más adelante aparecen modelos de pérdidas, simulaciones y análisis de decisiones. Todos esos modelos asumen que los datos de partida son fiables. Este bloque enseña a comprobar esa fiabilidad: que el total cuadre, que no haya duplicados y que cada cifra tenga un rastro.

Hay un último motivo, de seguridad. Los sistemas de dinero son un objetivo evidente de errores y de abusos. Aprender pronto a proteger la integridad, a registrar quién autorizó qué y a no guardar datos sensibles innecesarios es parte de hacer bien el trabajo, no un añadido.

## Antes de empezar

No necesitas conocimientos contables. Si sabes qué es un saldo y entiendes que sumar y restar son operaciones inversas, tienes lo básico. De aritmética conviene dominar los enteros, porque en este bloque el dinero se guarda siempre en céntimos, como número entero, y nunca como decimal con coma flotante. La razón se explica más adelante.

Los ejemplos usan Python y su módulo `sqlite3`, que trae una base de datos pequeña dentro de la propia instalación. No hace falta instalar nada. Verás sentencias como `update` o `insert`; cada una se explica la primera vez. Si no conoces SQL, basta con leerlas como frases: «actualiza el saldo de la cuenta A restando 12000».

Tres hábitos te ayudarán. El primero es dibujar el estado antes y después de cada operación: dos cuentas, dos saldos, una flecha. El segundo es preguntarte siempre «¿qué pasa si esto se corta justo aquí?». El tercero es buscar el total que no debería cambiar, porque casi todos los errores transaccionales se descubren al ver que ese total se movió.

Una nota sobre el dinero. Todas las cifras de este bloque son ficticias. Las cuentas se llaman A, B, C o se identifican con códigos inventados. No se usan nombres de personas, números de tarjeta, ni cuentas bancarias reales, y no se conecta con ningún operador. Si alguna vez trabajas con datos de verdad, necesitarás permisos, controles y asesoría que este programa no sustituye.

Una nota sobre la notación. Las cantidades se escriben en el texto con coma decimal, como 120,00. Dentro del código aparecen en céntimos enteros, como 12000. Los asientos que restan llevan signo negativo y los que suman, positivo. Cada término técnico se explica al aparecer, y el glosario del final recoge el equivalente en inglés, útil para leer documentación.

## Mapa del bloque

El bloque tiene veinticinco clases en dos fases. La primera, núcleo conceptual, reúne diez clases: ledger sintético, atomicidad, consistencia, aislamiento, durabilidad, conciliación, identificadores, reintentos, integridad y auditoría. La segunda, profundización y transferencia, reúne quince clases que llevan esas ideas a casos más difíciles: partida doble, invariantes, ACID completo, niveles de aislamiento, carreras, idempotencia, bandejas de salida y entrada, conciliación de tres fuentes, reversos, registros inmutables, auditoría de autorizaciones, pruebas, recuperación, trazabilidad y protección de datos.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  L[Ledger sintético] --> PD[Partida doble]
  PD --> IV[Invariantes contables]
  L --> AT[Atomicidad]
  AT --> AC[Transacciones ACID]
  IV --> CO[Consistencia]
  CO --> AC
  AC --> AI[Aislamiento]
  AI --> NI[Niveles de aislamiento]
  NI --> CR[Carreras y bloqueos]
  CR --> PC[Pruebas de concurrencia]
  AC --> DU[Durabilidad]
  DU --> RF[Recuperación tras fallos]
  L --> ID[Identificadores]
  ID --> RE[Reintentos]
  RE --> IDE[Idempotencia]
  IDE --> OB[Outbox e inbox]
  L --> CN[Conciliación]
  CN --> C3[Conciliación de tres fuentes]
  C3 --> RV[Reversos y correcciones]
  L --> IN[Integridad]
  IN --> RI[Registro inmutable]
  RI --> AU[Auditoría]
  AU --> AA[Auditoría de autorizaciones]
  AU --> TR[Trazabilidad sin datos sensibles]
  TR --> PI[Protección de información]
```

La primera figura es el mapa de las veinticinco clases, ordenadas como se estudian. La primera fase ocupa las dos filas de arriba, en ámbar, y la segunda ocupa las tres de abajo, en azul. Se lee de izquierda a derecha y de arriba abajo.

![Mapa de las veinticinco clases del bloque en dos fases](../../assets/diagrams/B73/01-mapa-de-clases.svg)

Fíjate en un detalle de numeración. En la primera fase los números de clase avanzan de dos en dos (C01, C03, C05 y así hasta C19), y en la segunda de uno en uno (C21 a C35). Es una herencia de cómo se numeró el programa. No indica dificultad: manda la secuencia de estudio que sigue el mapa y la tabla de clases.

La segunda figura es la pieza que más conviene tener en la cabeza. Muestra una transferencia de 120,00 entre dos cuentas sintéticas, A y B. En el centro está el bloque atómico, con los dos asientos que lo componen. A los lados están las cuentas con sus saldos antes y después. Debajo aparecen cuatro comprobaciones que rodean al bloque: el invariante, la idempotencia, la conciliación y la auditoría.

![Anatomía de una transferencia sintética con sus cuatro comprobaciones](../../assets/diagrams/B73/02-anatomia-de-una-transferencia.svg)

Lee la figura así. Los dos asientos (menos 120,00 en A y más 120,00 en B) suman cero, y por eso el total del sistema, 800,00, es el mismo antes y después. El borde discontinuo indica que ambos asientos viven dentro de una sola unidad: o se confirman los dos o no se confirma ninguno. Las cuatro cajas inferiores son las preguntas que haremos a lo largo del bloque: ¿se conserva el total?, ¿qué pasa si el pedido llega dos veces?, ¿coincide mi libro con el de otros?, ¿puedo demostrar quién hizo qué?

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B73-C01 — Ledger sintético](B73-C01.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C03 — Atomicidad](B73-C03.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C05 — Consistencia](B73-C05.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C07 — Aislamiento](B73-C07.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C09 — Durabilidad](B73-C09.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C11 — Conciliación](B73-C11.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C13 — Identificadores](B73-C13.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C15 — Reintentos](B73-C15.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C17 — Integridad](B73-C17.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C19 — Auditoría](B73-C19.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C21 — Partida doble y cuentas sintéticas](B73-C21.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C22 — Invariantes contables](B73-C22.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C23 — Transacciones ACID](B73-C23.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C24 — Niveles de aislamiento](B73-C24.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C25 — Condiciones de carrera y bloqueos](B73-C25.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C26 — Idempotencia y deduplicación](B73-C26.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C27 — Outbox e inbox](B73-C27.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C28 — Conciliación de tres fuentes](B73-C28.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C29 — Reversos y correcciones](B73-C29.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C30 — Registro inmutable lógico](B73-C30.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C31 — Auditoría de autorizaciones](B73-C31.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C32 — Pruebas de concurrencia](B73-C32.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C33 — Recuperación después de fallos](B73-C33.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C34 — Trazabilidad sin datos sensibles](B73-C34.md) | 📝 ficha (por desarrollar) | B71, B72 |
| [B73-C35 — Protección de información financiera](B73-C35.md) | 📝 ficha (por desarrollar) | B71, B72 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde, su idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. Todas las clases de este bloque son fichas de temario revisado cuyo desarrollo está pendiente; el estado de cada una lo muestra la tabla anterior.

### B73-C01 — Ledger sintético

La pregunta de esta clase es dónde y cómo se anota el dinero para poder reconstruir cualquier saldo. Un libro mayor, o *ledger*, es un registro en el que cada movimiento es una línea que se añade y no se reescribe. El saldo no es un dato sagrado: es el resultado de sumar las líneas de una cuenta. Por eso se llama sintético aquí: las cuentas y los importes son inventados para practicar.

Un ejemplo breve. La cuenta A empieza con 500,00 y se anotan dos movimientos, menos 120,00 y más 30,00. El saldo es 410,00, y puedes recalcularlo siempre desde cero. Si alguien cambia la cifra del saldo sin dejar línea, el libro y el saldo discreparán, y esa discrepancia es la alarma.

Lo que suele costar es aceptar que se guarda el historial y no solo el último valor. Esta clase conecta con Partida doble, Integridad y Auditoría, que se apoyan en que el registro sea de solo añadir.

### B73-C03 — Atomicidad

¿Qué ocurre si el sistema se cae entre dos pasos que deben ir juntos? Atomicidad significa que un grupo de operaciones se trata como una sola: o se aplican todas o no se aplica ninguna. La palabra viene de «átomo», lo que no se divide. No hay estado intermedio visible ni definitivo.

Un ejemplo breve: mover 50,00 de A a B exige restar en A y sumar en B. Si el programa resta y se corta antes de sumar, esos 50,00 desaparecen. Con una transacción atómica, el corte provoca un *rollback*, es decir, el sistema vuelve al estado anterior, como si nunca hubiera empezado.

Lo que cuesta es imaginar los puntos de fallo: la luz, la red, un error de código. Conecta con Transacciones ACID, que la une a otras tres propiedades, y con Recuperación después de fallos, que explica cómo se logra por dentro.

### B73-C05 — Consistencia

Aquí la pregunta es qué significa que los datos estén «bien». Consistencia quiere decir que una transacción lleva al sistema de un estado válido a otro estado válido. «Válido» lo definen reglas: ningún saldo negativo si no se permite, el total conservado, cada asiento con su pareja. Esas reglas se llaman invariantes o restricciones.

Un ejemplo breve: una cuenta con restricción de saldo no negativo. Si intentas restar 999,99 a una cuenta con 380,00, la base de datos debe rechazar la operación completa. El sistema no se queda a medias; rechaza y revierte.

Lo que cuesta es entender que la consistencia de ACID depende de las reglas que tú declares: la base no adivina tu negocio. Conecta con Invariantes contables, que profundiza en esas reglas, e Integridad, que las protege frente a errores y manipulaciones.

### B73-C07 — Aislamiento

La pregunta es qué pasa cuando dos transacciones trabajan a la vez sobre los mismos datos. Aislamiento significa que cada una se comporta, en lo posible, como si estuviera sola. La idea intuitiva: dos cajeras atendiendo en paralelo no deben pisarse la misma anotación.

Un ejemplo breve: el saldo es 100,00 y dos retiradas de 80,00 llegan casi a la vez. Si ambas leen 100,00 antes de que la otra escriba, ambas creen que pueden retirar, y el saldo final es 20,00 cuando debería haberse rechazado una. El aislamiento existe para evitar esto.

Lo que cuesta es que el aislamiento total es caro y se relaja por grados. Conecta con Niveles de aislamiento, que ordena esos grados, y con Condiciones de carrera y bloqueos, que muestra los fallos concretos.

### B73-C09 — Durabilidad

¿Qué garantiza que una transacción confirmada no se pierda si el sistema se apaga un segundo después? Durabilidad quiere decir que, una vez confirmada, la transacción sobrevive a fallos. Se consigue escribiendo en un registro permanente antes de decir «hecho» al cliente.

Un ejemplo breve: el cliente recibe «pago confirmado» y, tres segundos después, el servidor se reinicia. Al arrancar, el pago debe seguir ahí. Si «confirmado» se dijo antes de escribir en disco, el sistema mintió.

Lo que cuesta es aceptar que guardar de verdad es más lento que guardar «en memoria», y que existe un compromiso entre velocidad y seguridad. Conecta con Recuperación después de fallos, donde se vuelve a leer ese registro, y con Atomicidad, porque ambas se apoyan en el mismo mecanismo de registro previo.

### B73-C11 — Conciliación

La pregunta es cómo sabemos que nuestro libro coincide con la realidad que otros ven. Conciliar es comparar dos listas de movimientos, la nuestra y la de un tercero, y explicar cada diferencia. No basta con que los totales cuadren: dos errores opuestos pueden compensarse y ocultarse.

Un ejemplo breve: nuestro libro tiene cuatro pagos y el extracto de otro sistema tiene tres, más uno que no conocemos. Hay que decidir si faltan por llegar, se perdieron o están repetidos. La conciliación no corrige sola; señala dónde mirar.

Lo que cuesta es distinguir diferencias de tiempo (todavía no llegó) de diferencias de error. Conecta con Identificadores, porque sin una clave común no se puede emparejar, y con Conciliación de tres fuentes y Reversos y correcciones, que la amplían.

### B73-C13 — Identificadores

¿Cómo reconocemos que dos registros hablan del mismo movimiento? Con un identificador único y estable. Un buen identificador no cambia, no se reutiliza y no revela datos personales. Puede ser un número de secuencia o un código aleatorio largo.

Un ejemplo breve: si dos pagos de 25,00 tienen la misma cuenta, el mismo importe y la misma hora, ¿son uno o dos? Sin identificador no se puede saber. Con él, la pregunta se responde mirando una columna.

Lo que cuesta es resistir la tentación de usar como identificador algo con significado, como un nombre o una fecha, que luego cambia o colisiona. Conecta con Reintentos e Idempotencia, que usan el identificador para detectar repeticiones, y con Conciliación, que lo usa para emparejar.

### B73-C15 — Reintentos

La pregunta es qué hacer cuando no sabemos si una operación llegó a hacerse. Si envías un pago y la respuesta no vuelve, puede que se haya hecho o no. Reintentar sin cuidado puede duplicar el efecto; no reintentar puede perderlo.

Un ejemplo breve: un cliente envía «cobrar 25,00» tres veces porque la red va lenta. Si el servidor trata cada envío como nuevo, cobra 75,00. Un reintento seguro se diseña para que repetirlo no cambie el resultado, y espera cada vez un poco más antes de volver a intentarlo.

Lo que cuesta es asumir que «fallo de red» no significa «no se hizo». Conecta con Identificadores y con Idempotencia y deduplicación, que ofrecen la defensa técnica, y con Outbox e inbox.

### B73-C17 — Integridad

¿Cómo evitamos que los datos se corrompan por error o por mala intención? Integridad es la propiedad de que los datos son exactos y no han sido alterados sin control. Se protege con restricciones en la base, con permisos y con sumas de comprobación.

Un ejemplo breve: una restricción que impide un monto igual a cero, otra que exige que cada asiento tenga cuenta existente, y una suma de comprobación que cambia si alguien modifica una línea antigua. Cada capa atrapa un tipo distinto de problema.

Lo que cuesta es que la integridad no es una sola técnica, sino varias capas. Conecta con Consistencia, con Registro inmutable lógico, que añade la cadena de huellas, y con Auditoría.

### B73-C19 — Auditoría

La pregunta es cómo demostramos, después, qué pasó, quién lo hizo y con qué autorización. Auditar es poder reconstruir la historia a partir de registros fiables. Un buen rastro responde a cuatro cosas: qué se hizo, quién, cuándo y por qué.

Un ejemplo breve: un ajuste manual de 40,00 aparece en el libro. La auditoría debe mostrar quién lo pidió, quién lo aprobó y qué documento lo respalda. Si no hay respuesta, el ajuste es sospechoso aunque el total cuadre.

Lo que cuesta es registrar lo suficiente sin registrar de más: el rastro no debe llenarse de datos sensibles. Conecta con Auditoría de autorizaciones, con Trazabilidad sin datos sensibles y con Registro inmutable lógico.

### B73-C21 — Partida doble y cuentas sintéticas

¿Por qué cada movimiento se anota en dos sitios? La partida doble dice que todo movimiento tiene un origen y un destino, y que lo que sale de un lado entra en otro. Así, la suma de todos los asientos de una operación es cero, y el dinero no aparece ni desaparece: solo cambia de cuenta.

Un ejemplo breve: pagar 120,00 genera menos 120,00 en la cuenta que paga y más 120,00 en la que cobra. Para entradas y salidas del sistema se usan cuentas puente sintéticas, como una «cuenta de caja», para que la regla de suma cero se cumpla siempre.

Lo que cuesta es pensar en cuentas que no son personas, sino lugares donde el dinero está o de donde viene. Conecta con Ledger sintético, con Invariantes contables y con Conciliación.

### B73-C22 — Invariantes contables

¿Qué cosas deben ser verdad siempre, sin importar qué operación se haga? Un invariante es una propiedad que se conserva. En un libro con partida doble, el principal es que la suma de todos los asientos del sistema es cero, o que el total de saldos no cambia por una transferencia interna.

Un ejemplo breve: tras mil transferencias aleatorias, el total sigue siendo 800,00. Si en algún momento vale 799,99, hay un error de redondeo, una pérdida o un duplicado. Se escribe el invariante como una consulta que se ejecuta con frecuencia.

Lo que cuesta es convertir una intuición («esto debe cuadrar») en una comprobación automática. Conecta con Consistencia, Pruebas de concurrencia y Conciliación.

### B73-C23 — Transacciones ACID

¿Cómo se reúnen las cuatro propiedades en un solo mecanismo? ACID son las iniciales de atomicidad, consistencia, aislamiento y durabilidad. Una transacción es el bloque que las ofrece juntas: empieza, hace sus pasos y termina con una confirmación o una reversión.

Un ejemplo breve: la transferencia de A a B envuelta en una transacción. Si todo va bien se confirma; si una restricción falla se revierte entera. Se prueba con código en la práctica del bloque.

Lo que cuesta es saber qué garantiza ACID y qué no: no protege contra una regla de negocio mal escrita ni contra reintentos del cliente. Conecta con las cuatro clases de propiedades y con Niveles de aislamiento.

### B73-C24 — Niveles de aislamiento

¿Cuánto aislamiento queremos y cuánto estamos dispuestos a pagar? Los niveles de aislamiento son grados que equilibran seguridad y rendimiento. Cada nivel permite o prohíbe ciertas anomalías: lecturas sucias, lecturas que cambian entre dos consultas, o filas que aparecen de repente.

Un ejemplo breve: en un nivel bajo, una transacción puede leer un saldo que otra aún no confirmó y que luego se revierte. En un nivel alto, eso no puede ocurrir, pero otras transacciones esperan más. Los nombres y detalles exactos dependen del sistema de base de datos y deben consultarse en su documentación.

Lo que cuesta es memorizar anomalías sin imaginarlas. Se trabajan con casos de dos transacciones intercaladas. Conecta con Aislamiento y con Condiciones de carrera y bloqueos.

### B73-C25 — Condiciones de carrera y bloqueos

¿Qué falla cuando el resultado depende de quién llega primero? Una condición de carrera ocurre cuando dos procesos acceden al mismo dato y el orden de sus pasos cambia el resultado. Un bloqueo es una forma de ordenar el acceso: mientras uno trabaja, el otro espera.

Un ejemplo breve: dos retiradas de 80,00 sobre un saldo de 100,00. Sin control, las dos leen 100,00 y la cuenta queda en 20,00 tras retirar 160,00 en total. Con un bloqueo o una actualización condicional, la segunda ve el saldo real y es rechazada.

Lo que cuesta es que los bloqueos mal usados provocan otro problema, el interbloqueo, en el que dos procesos se esperan mutuamente para siempre. Conecta con Aislamiento y con Pruebas de concurrencia.

### B73-C26 — Idempotencia y deduplicación

¿Cómo hacemos que repetir una orden sea inofensivo? Una operación es idempotente si aplicarla una vez o varias da el mismo resultado final. La técnica habitual es una clave de idempotencia: el cliente adjunta un código único, y el servidor recuerda los códigos ya procesados. Deduplicar es descartar repeticiones.

Un ejemplo breve: tres envíos del pago con la clave k-001 producen un único cobro de 25,00, mientras que sin clave producirían 75,00. El servidor devuelve la misma respuesta las tres veces.

Lo que cuesta es decidir cuánto tiempo guardar las claves y qué hacer si la misma clave llega con otro importe. Conecta con Identificadores, Reintentos y Outbox e inbox.

### B73-C27 — Outbox e inbox

¿Cómo se guarda un cambio y se avisa a otro sistema sin que uno de los dos pasos se pierda? El patrón outbox escribe el cambio y el mensaje de aviso en la misma transacción local; otro proceso envía luego los mensajes pendientes. El patrón inbox, en el receptor, anota los mensajes ya recibidos para no procesarlos dos veces.

Un ejemplo breve: se registra un pago y, en la misma transacción, una fila «avisar al sistema de recibos». Si el envío falla, la fila sigue pendiente y se reintenta. El receptor, gracias a su inbox, ignora los duplicados.

Lo que cuesta es aceptar que el aviso llegará «al menos una vez», no exactamente una, y que por eso el receptor debe ser idempotente. Conecta con Atomicidad, Idempotencia y Reintentos.

### B73-C28 — Conciliación de tres fuentes

¿Qué cambia cuando comparamos tres listas y no dos? Con tres fuentes, por ejemplo nuestro libro, el de un procesador de pagos y el de un banco, aparecen patrones: una discrepancia puede venir de un solo lado y las otras dos coinciden, lo que ayuda a localizar el error.

Un ejemplo breve: el pago t2 vale 25,00 en dos fuentes y 24,00 en la tercera. Lo más probable es un error en la tercera, aunque hay que confirmarlo. El pago t3 solo está en nuestro libro: quizá no se envió. El t5 solo está en el procesador: quizá no lo registramos.

Lo que cuesta es clasificar sin concluir demasiado pronto. Conecta con Conciliación, Identificadores y Reversos y correcciones.

### B73-C29 — Reversos y correcciones

¿Cómo se arregla un error en un libro que no se debe borrar? Con un reverso: un nuevo asiento de signo contrario que anula el efecto del anterior, y, si procede, un asiento corregido. El historial muestra el error, el reverso y la corrección.

Un ejemplo breve: se anotó por error un pago de 120,00. Se añade un asiento de menos 120,00 que lo compensa y después el pago correcto. El saldo queda bien y la historia es honesta.

Lo que cuesta es resistir la tentación de editar o borrar la fila equivocada, que destruye el rastro. Conecta con Ledger sintético, Registro inmutable lógico y Auditoría.

### B73-C30 — Registro inmutable lógico

¿Cómo hacemos que alterar el pasado sea detectable, aunque no sea imposible? «Inmutable lógico» significa que las reglas del sistema no permiten modificar filas antiguas, y que además se encadenan con huellas. Cada entrada guarda una huella (hash) que depende de la anterior; cambiar una rompe todas las siguientes.

Un ejemplo breve: tres entradas encadenadas; al cambiar 30,00 por 35,00 en la segunda, las huellas de la segunda y la tercera cambian. El cambio se descubre al recalcular.

Lo que cuesta es entender que esto detecta la manipulación, no la impide por sí solo. Conecta con Integridad, Auditoría y Reversos y correcciones.

### B73-C31 — Auditoría de autorizaciones

¿Cómo sabemos que quien hizo una operación tenía derecho a hacerla? Se registra quién solicitó, quién aprobó, con qué rol y bajo qué política. Un principio clave es la separación de funciones: quien pide un ajuste no debería ser quien lo aprueba.

Un ejemplo breve: un ajuste de 40,00 aparece aprobado por la misma persona que lo creó. La revisión debe marcarlo como excepción aunque el monto sea pequeño.

Lo que cuesta es diseñar el registro de modo que sea útil sin ser un archivo de datos personales. Conecta con Auditoría, Trazabilidad sin datos sensibles y Protección de información financiera.

### B73-C32 — Pruebas de concurrencia

¿Cómo se prueba algo que falla solo a veces? Con pruebas diseñadas para forzar intercalados, repetidas muchas veces y verificadas con invariantes. Una prueba de concurrencia lanza varias operaciones a la vez y, al final, comprueba que el total se conserva y que no hubo saldos imposibles.

Un ejemplo breve: lanzar cien transferencias entre tres cuentas desde varios hilos y comprobar que la suma sigue siendo la inicial. Si falla una vez entre mil ejecuciones, es un fallo real aunque pase la mayoría.

Lo que cuesta es aceptar que pasar una vez no demuestra nada. Conecta con Invariantes contables, Condiciones de carrera y Niveles de aislamiento.

### B73-C33 — Recuperación después de fallos

¿Qué hace el sistema al arrancar tras una caída? Recupera a partir del registro permanente: rehace lo confirmado que no llegó a los datos y deshace lo que quedó a medias. Después se ejecutan las comprobaciones de invariantes y la conciliación.

Un ejemplo breve: un corte ocurre con una transferencia a medias. Al reiniciar, el sistema ve en el registro que no se confirmó y la revierte. Otra que sí se confirmó se vuelve a aplicar si hace falta.

Lo que cuesta es probar la recuperación, porque no se practica a diario. Conecta con Durabilidad, Atomicidad y Pruebas de concurrencia.

### B73-C34 — Trazabilidad sin datos sensibles

¿Cómo seguimos la pista de una operación sin guardar datos que no debemos? Se usan identificadores opacos, sin significado personal, y se registran solo los datos necesarios. Se enmascaran o se omiten números completos y cualquier dato personal.

Un ejemplo breve: en lugar de anotar un nombre y un número de tarjeta, se anota un código de operación aleatorio y un código de cuenta sintética. Con ello se puede reconstruir el flujo sin identificar a nadie.

Lo que cuesta es equilibrar utilidad y privacidad: demasiado poco dato no permite investigar. Conecta con Auditoría, Identificadores y Protección de información financiera.

### B73-C35 — Protección de información financiera

¿Qué medidas protegen los datos de un sistema de dinero? Se estudian principios generales: mínimo privilegio, cifrado de datos en reposo y en tránsito, gestión de secretos fuera del código, copias de seguridad y separación entre datos de prueba y de producción. Los requisitos legales concretos varían según jurisdicción y deben consultarse en la fuente primaria.

Un ejemplo breve: un entorno de práctica solo contiene datos sintéticos, de modo que una filtración no expone a nadie. Los secretos se leen de variables de entorno y no se escriben en el repositorio.

Lo que cuesta es tomar la protección como parte del diseño y no como un parche final. Esta clase cierra el bloque y conecta con todas las anteriores, en especial con Trazabilidad y Auditoría de autorizaciones.

## Conceptos clave paso a paso

Antes de los ejemplos conviene fijar siete ideas. Cada una se presenta con intuición primero, definición después y un aviso sobre sus límites.

### El saldo es una consecuencia, no un dato

Imagina una cuenta de ahorro en papel. Lo importante no es la cifra al pie de la hoja, sino la lista de ingresos y gastos. El saldo es lo que sale al sumarla. En un sistema transaccional se hace igual: el libro guarda movimientos, y el saldo se calcula, o se guarda como copia de comodidad que siempre puede recalcularse.

La definición formal es sencilla. Si una cuenta tiene un saldo inicial y una lista de movimientos, el saldo actual es el inicial más la suma de todos los movimientos. Cada cantidad está en céntimos: positiva si entra dinero y negativa si sale.

El límite de la analogía está en la velocidad. Sumar mil millones de líneas cada vez que alguien consulta su saldo sería lento, así que se guarda una copia. Esa copia es útil, pero peligrosa: puede desviarse del libro. Por eso existe la comprobación de que ambos coinciden.

### Dinero en enteros, nunca en coma flotante

Un ordenador guarda los decimales como fracciones en base dos, y muchos decimales sencillos, como 0,1, no tienen representación exacta. Si sumas 0,1 y 0,2 obtienes 0,30000000000000004. Con importes pequeños el error parece inofensivo, pero se acumula y rompe los invariantes.

La solución es guardar céntimos como enteros: 12000 en lugar de 120,00. Los enteros se suman exactamente. Se convierte a coma decimal solo al mostrar. Si hay que dividir, por ejemplo repartir 100 céntimos entre tres cuentas, se decide de antemano qué hacer con el resto, de modo que la suma sea 100 y no se pierda ni se invente un céntimo.

### Partida doble: lo que sale, entra

La partida doble es la regla de que cada operación toca al menos dos cuentas y la suma de sus asientos es cero. Piensa en vasos comunicantes: el agua que sale de un vaso aparece en otro. Si en algún momento la suma de los asientos de una operación no es cero, la operación está mal formada y se rechaza antes de guardarla.

El límite de la analogía es que el dinero que entra al sistema desde fuera no sale de ningún vaso del sistema. Se modela con una cuenta puente, por ejemplo «caja», que representa el mundo exterior. Así, un ingreso de 500,00 es menos 500,00 en caja y más 500,00 en la cuenta del cliente, y la regla de suma cero sigue valiendo.

### Transacción y ACID

Una transacción es un grupo de operaciones que se confirma o se descarta como un todo. ACID son cuatro promesas. Atomicidad: todo o nada. Consistencia: de un estado válido a otro válido. Aislamiento: cada transacción actúa como si estuviera sola. Durabilidad: lo confirmado no se pierde.

Una buena imagen es el cierre de una compra en una caja. Mientras el cajero pasa los artículos, nada es definitivo. Cuando pulsa «cobrar», todo queda registrado a la vez. Si se cancela, no queda rastro.

Cada promesa tiene su límite. La atomicidad no te protege de una orden que repites tú mismo. La consistencia solo vale para las reglas que declaraste. El aislamiento se puede relajar por rendimiento. La durabilidad depende de que la escritura llegue de verdad a un medio permanente.

### Carreras y aislamiento

Una condición de carrera aparece cuando el resultado depende del orden en que se intercalan dos procesos. El patrón típico es leer, calcular y escribir. Si dos procesos leen el mismo valor antes de que cualquiera escriba, el segundo pisa el trabajo del primero, y esto se llama actualización perdida.

Hay tres defensas habituales. La primera es bloquear el dato: mientras uno trabaja, el otro espera. La segunda es una actualización condicional: «resta 80 solo si el saldo es al menos 80», hecha en una única sentencia. La tercera es el control optimista, que usa un número de versión y reintenta si alguien cambió el dato mientras tanto.

Los bloqueos tienen un precio: si dos procesos se esperan el uno al otro, se produce un interbloqueo. Por eso se procura tomar los bloqueos siempre en el mismo orden y mantenerlos poco tiempo.

### Idempotencia y reintentos

Una operación idempotente produce el mismo resultado final si se aplica una vez o muchas. Poner un interruptor en «encendido» es idempotente; sumar uno a un contador no lo es. Un pago, por naturaleza, no es idempotente, así que se le añade una clave de idempotencia: un código único por intención de pago.

El servidor guarda cada clave con su resultado. Si llega de nuevo, devuelve el resultado guardado sin volver a ejecutar. Hay que decidir qué hacer si la misma clave llega con otro importe: lo prudente es rechazarla como conflicto, porque probablemente es un error del cliente.

Esto es esencial porque en un sistema distribuido casi nunca se puede saber con seguridad si un mensaje llegó. La entrega suele ser «al menos una vez», así que la defensa se pone en el receptor.

### Conciliación, reversos y registro encadenado

Conciliar es comparar dos o más listas y clasificar cada diferencia: falta en una, sobra en otra, o difiere en el importe. Una diferencia no es automáticamente un error: puede ser un retraso. Se anotan en un estado, abierta o explicada, hasta cerrarlas.

Cuando se descubre un error confirmado, no se borra. Se añade un reverso, un asiento de signo contrario, y después el asiento correcto. La historia queda completa.

Para detectar manipulaciones se encadenan las entradas: cada una guarda una huella calculada con la anterior. Alterar una entrada antigua cambia su huella y la de todas las siguientes. Esto no impide el cambio, pero lo hace evidente a quien recalcule.

## Ejemplos guiados

Los números de estos ejemplos se han comprobado ejecutando código en Python con `sqlite3` y `hashlib`. Sigue cada paso con lápiz y papel y compara al final. Todas las cuentas y los importes son ficticios.

### Ejemplo 1: una transferencia atómica con partida doble

Hay dos cuentas sintéticas: A con 500,00 (50000 céntimos) y B con 300,00 (30000). El total es 800,00. La tabla de saldos tiene una restricción: el saldo no puede ser negativo.

Paso 1: transferir 120,00 (12000 céntimos) de A a B. Dentro de una transacción se resta 12000 a A, se suma 12000 a B y se anotan dos asientos, menos 12000 y más 12000. Se confirma. Resultado: A tiene 380,00 y B tiene 420,00. El total sigue siendo 800,00.

Paso 2: intentar otra transferencia de 50,00, pero con un corte simulado después de restar en A y antes de sumar en B. La transacción se revierte. Los saldos siguen en 380,00 y 420,00, y el total en 800,00.

Paso 3: intentar transferir 999,99 desde A. La restricción de saldo no negativo salta, la transacción se revierte y todo queda igual. La suma de todos los asientos guardados es 0 en todo momento.

```python
import sqlite3
db = sqlite3.connect(':memory:')
db.execute("create table saldo(cuenta text primary key, cents integer check(cents>=0))")
db.executemany("insert into saldo values(?,?)", [('A', 50000), ('B', 30000)])
def transferir(o, d, m, cortar=False):
    try:
        with db:
            db.execute("update saldo set cents=cents-? where cuenta=?", (m, o))
            if cortar:
                raise RuntimeError('corte')
            db.execute("update saldo set cents=cents+? where cuenta=?", (m, d))
        return 'ok'
    except Exception as e:
        return 'revertida'
print(transferir('A', 'B', 12000), db.execute("select * from saldo").fetchall())
print(transferir('A', 'B', 5000, True), db.execute("select * from saldo").fetchall())
print(transferir('A', 'B', 99999), db.execute("select * from saldo").fetchall())
```

La salida real es: la primera da `ok` con A en 38000 y B en 42000; la segunda y la tercera dan `revertida` y dejan 38000 y 42000.

### Ejemplo 2: la actualización perdida, paso a paso

El saldo de una cuenta es 100,00 (10000 céntimos). Llegan dos retiradas de 80,00 (8000). La regla del negocio dice que no se puede retirar más de lo que hay.

Paso 1: el proceso 1 lee el saldo y ve 10000. Paso 2: el proceso 2 lee el saldo y también ve 10000, porque el primero aún no escribió. Paso 3: el proceso 1 comprueba que 10000 es al menos 8000 y escribe 10000 menos 8000, es decir 2000. Paso 4: el proceso 2 hace lo mismo con su lectura antigua y escribe también 2000.

El saldo final es 2000, o sea 20,00. Pero se entregaron 160,00 y solo se descontaron 80,00: faltan 80,00 en el libro. El total del sistema ha cambiado y el invariante lo delata.

La corrección es una sola sentencia atómica y condicional: «resta 8000 a la cuenta si el saldo es al menos 8000». La primera retirada tiene éxito y deja 2000; la segunda no cumple la condición y se rechaza. Se retiran 80,00 y se rechazan otros 80,00, como debe ser.

### Ejemplo 3: idempotencia con una clave

Un cliente quiere cobrar 25,00 (2500 céntimos) y envía la orden con la clave k-001. Por un fallo de red, la envía tres veces.

Sin clave, el servidor trata cada envío como nuevo: 2500 más 2500 más 2500 da 7500, es decir 75,00. Es un triple cobro.

Con clave, el servidor guarda un registro con la clave y su resultado. En el primer envío, la clave no existe: ejecuta el cobro y guarda el resultado. En el segundo y el tercero, la clave ya existe: no ejecuta nada y devuelve el resultado guardado. Las tres respuestas son iguales y lo cobrado es 2500, o sea 25,00.

```python
procesadas, total = {}, 0
def cobrar(clave, cents):
    global total
    if clave in procesadas:
        return procesadas[clave]
    total += cents
    procesadas[clave] = total
    return total
print([cobrar('k-001', 2500) for _ in range(3)], total)
```

La salida es `[2500, 2500, 2500] 2500`. Cuidado: en un sistema real la comprobación y el guardado de la clave deben ocurrir en la misma transacción, o dos envíos simultáneos podrían pasar ambos la comprobación.

### Ejemplo 4: conciliar tres fuentes

Hay tres listas de pagos, en céntimos. Nuestro libro: t1 1000, t2 2500, t3 700 y t4 1800. El procesador: t1 1000, t2 2500, t4 1800 y t5 900. El banco: t1 1000, t2 2400 y t4 1800.

Se alinean por identificador y se compara fila a fila. En t1 y t4 las tres fuentes coinciden: están conciliados. En t2 el libro y el procesador dicen 2500 y el banco dice 2400. Dos fuentes contra una sugieren un error o una comisión en el banco, y hay que investigarlo; no se corrige a ciegas. El pago t3 solo está en nuestro libro, por 700: quizá no se envió, quizá está en tránsito. El pago t5 solo está en el procesador, por 900: quizá no lo registramos.

Hay tres casos abiertos: t2, t3 y t5. Ninguno se resuelve mirando solo los totales. Se abre un caso por cada uno y se cierra cuando se explica. Si hay que corregir algo en el libro, se hace con un reverso y un asiento nuevo, no editando.

### Ejemplo 5: un registro encadenado y la manipulación

Se tienen tres entradas: «A a B: 120,00», «B a C: 30,00» y «C a A: 10,00». Cada una guarda una huella de ocho caracteres calculada con la huella anterior y el texto de la entrada, usando SHA-256 recortado para la lectura. La cadena parte de ocho ceros.

Las huellas resultan: dd7b5a12, 09ae485f y 9cb14ab7. Ahora alguien cambia en la segunda entrada 30,00 por 35,00. Al recalcular, la segunda huella pasa a 3455cf11 y la tercera a 70c64a19. La primera no cambia, porque no depende de las siguientes.

Quien tenga guardada la huella final original ve que no coincide con la recalculada y sabe que algo se alteró entre la primera y la tercera entrada. Esto no dice quién lo hizo ni evita el cambio, pero convierte una manipulación silenciosa en un hecho comprobable. Por eso la huella final debe guardarse en un lugar distinto del propio registro.

```python
import hashlib
prev = '0' * 8
for e in ['A->B:120.00', 'B->C:30.00', 'C->A:10.00']:
    h = hashlib.sha256((prev + e).encode()).hexdigest()[:8]
    print(e, h)
    prev = h
```

### Ejemplo 6: repartir sin perder un céntimo

Hay que repartir 100 céntimos, es decir 1,00, entre tres cuentas por igual. Cien dividido entre tres da 33 con resto 1. Si cada cuenta recibe 33, el total repartido es 99 y se pierde un céntimo, lo que rompe el invariante.

La regla determinista es dar a cada cuenta el cociente, 33, y repartir el resto de uno en uno según un orden fijado de antemano, por ejemplo por identificador. Queda 34, 33 y 33. La suma es 34 más 33 más 33, igual a 100. Lo importante no es qué cuenta recibe el céntimo extra, sino que la regla sea conocida, fija y reproducible. En un caso real, la regla de redondeo la fija el contrato o la norma aplicable y debe verificarse con la fuente primaria.

## Errores frecuentes y malentendidos

Estos son los tropiezos más comunes. Conviene reconocerlos por su disfraz.

- **Guardar dinero como decimal de coma flotante.** Parece cómodo y funciona en las pruebas pequeñas. Con muchas operaciones aparecen céntimos fantasma. Usa enteros en la unidad mínima.
- **Pensar que «sin respuesta» significa «no se hizo».** Si la respuesta no llegó, la operación pudo haberse ejecutado. Reintentar sin clave de idempotencia duplica efectos.
- **Editar o borrar la fila equivocada.** Arregla el saldo y destruye el rastro. Lo correcto es un reverso y un asiento nuevo.
- **Leer, calcular y escribir en pasos separados.** Es la receta de la actualización perdida. Hazlo en una sola sentencia condicional o dentro de un bloqueo.
- **Creer que ACID lo arregla todo.** ACID protege dentro de una transacción. No impide que el cliente envíe dos veces la misma orden ni corrige una regla de negocio mal escrita.
- **Confundir cuadrar totales con estar conciliado.** Dos errores de signo contrario pueden compensarse. Hay que comparar línea por línea.
- **Probar la concurrencia una sola vez.** Un fallo que ocurre una vez entre mil pasa inadvertido. Se repite muchas veces y se comprueba un invariante.
- **Usar como identificador algo con significado.** Un nombre o una fecha cambian o chocan. Usa un identificador opaco y estable.
- **Registrar demasiado en el rastro.** Guardar números completos o datos personales «por si acaso» crea un riesgo nuevo. Registra lo mínimo útil.
- **Dar por hecho que una norma vale en todas partes.** Plazos, obligaciones y límites dependen de la jurisdicción, la fecha y el texto vigente.
- **Tratar una huella encadenada como una garantía absoluta.** Detecta cambios si se guarda la huella final fuera; no los impide.
- **Suponer que un bloqueo siempre ayuda.** Mal usado produce interbloqueos y esperas largas.

## Glosario bilingüe

- **Libro mayor / ledger**: registro de movimientos de dinero, de solo añadir.
- **Asiento / ledger entry**: una línea del libro con cuenta e importe.
- **Partida doble / double-entry bookkeeping**: regla de que cada operación suma cero entre al menos dos cuentas.
- **Invariante / invariant**: propiedad que debe cumplirse siempre.
- **Transacción / transaction**: grupo de operaciones que se confirma o se descarta entero.
- **Atomicidad / atomicity**: todo o nada.
- **Consistencia / consistency**: paso de un estado válido a otro válido.
- **Aislamiento / isolation**: cada transacción actúa como si estuviera sola.
- **Durabilidad / durability**: lo confirmado sobrevive a fallos.
- **Confirmar / commit**: dar por definitiva una transacción.
- **Revertir / rollback**: deshacer una transacción en curso.
- **Condición de carrera / race condition**: resultado que depende del orden de los pasos.
- **Actualización perdida / lost update**: una escritura que pisa a otra sin saberlo.
- **Bloqueo / lock**: mecanismo que hace esperar a otros procesos.
- **Interbloqueo / deadlock**: espera mutua sin salida.
- **Idempotencia / idempotency**: repetir no cambia el resultado.
- **Clave de idempotencia / idempotency key**: código único por intención de operación.
- **Deduplicación / deduplication**: descartar repeticiones.
- **Bandeja de salida / outbox**: mensajes pendientes guardados junto al cambio.
- **Bandeja de entrada / inbox**: registro de mensajes ya recibidos.
- **Conciliación / reconciliation**: comparación de listas para explicar diferencias.
- **Reverso / reversal**: asiento de signo contrario que anula otro.
- **Huella / hash**: resumen de longitud fija de un contenido.
- **Rastro de auditoría / audit trail**: registro de quién hizo qué y cuándo.
- **Separación de funciones / segregation of duties**: quien pide no aprueba.
- **Mínimo privilegio / least privilege**: dar solo los permisos necesarios.

## Al terminar podrás

- Explicar qué es un libro mayor y calcular un saldo a partir de sus movimientos.
- Expresar una operación con partida doble y comprobar que suma cero.
- Guardar dinero en enteros y repartir un importe sin perder céntimos.
- Describir cada letra de ACID, con un ejemplo y un límite de cada una.
- Reconocer una condición de carrera y proponer tres defensas, con sus costes.
- Diseñar una clave de idempotencia y explicar por qué hace seguros los reintentos.
- Describir los patrones de bandeja de salida y de entrada y por qué se combinan.
- Conciliar dos o tres listas, clasificar diferencias y decidir cuáles son retrasos.
- Corregir un error con un reverso sin borrar la historia.
- Explicar cómo una cadena de huellas hace evidente una manipulación.
- Registrar autorizaciones y trazas sin guardar datos sensibles.
- Diseñar pruebas que fuerzan intercalados y verifican invariantes.

## El hilo entre las clases

El bloque cuenta una sola historia en tres actos. En el primero se construye el libro: el ledger sintético, la partida doble y los invariantes dan la forma de los datos y dicen qué debe ser verdad siempre. Sin ese suelo, las garantías posteriores no tienen qué proteger.

En el segundo acto se protege el libro frente a los fallos. Atomicidad y durabilidad responden a «¿y si se corta?». Consistencia dice qué estados son válidos. Aislamiento, niveles y carreras responden a «¿y si dos hacen lo mismo a la vez?». Las pruebas de concurrencia y la recuperación comprueban que las promesas se cumplen de verdad.

En el tercer acto se mira al exterior, donde el sistema habla con otros. Los identificadores permiten reconocer un mismo movimiento. Los reintentos y la idempotencia hacen segura la comunicación incierta. Outbox e inbox unen el cambio local con el aviso. La conciliación comprueba que, vistos desde fuera, los libros coinciden, y los reversos arreglan lo que no coincide sin borrar nada.

Una cuarta línea corre en paralelo a todo: la confianza. Integridad, registro inmutable, auditoría, autorizaciones, trazabilidad y protección de la información responden a «¿cómo demuestro lo que pasó sin exponer lo que no debo?». Si lees el bloque como cuatro hilos, el libro, los fallos, el exterior y la confianza, cada clase encuentra su sitio. La figura de la transferencia resume esos hilos en un solo dibujo.

## Debates abiertos y límites

Este bloque enseña principios, no recetas universales. Hay preguntas sin respuesta única.

La primera es cuánto aislamiento comprar. Cuanto más estricto, más seguro y más lento. Muchos sistemas eligen un nivel intermedio y compensan con comprobaciones adicionales. No existe un nivel correcto para todos los casos: depende del coste de un error frente al coste de esperar.

La segunda es consistencia inmediata o eventual. En un sistema de un solo servidor se puede exigir que todo esté al día al instante. En uno distribuido, exigirlo todo siempre tiene un coste de disponibilidad. Muchos diseños aceptan que los datos converjan con un pequeño retraso y se apoyan en la conciliación para detectar problemas. Qué retraso es tolerable es una decisión de negocio, no solo técnica.

La tercera es la «entrega exactamente una vez». En la práctica, lo que se logra es entrega al menos una vez más un receptor idempotente, que produce un efecto equivalente. Conviene desconfiar de quien promete lo primero sin explicar cómo.

La cuarta es el equilibrio entre rastro y privacidad. Más datos en el rastro facilitan investigar, pero aumentan el daño de una filtración. Los principios de minimización ayudan, pero los requisitos concretos dependen de la jurisdicción y deben verificarse con la fuente primaria.

La quinta es el alcance de la inmutabilidad. Una cadena de huellas detecta cambios, pero no sustituye a los permisos ni a las copias de seguridad en lugares distintos. Algunas ideas de registros distribuidos se parecen a esto; su valor depende del problema, y aquí no se defiende ninguna tecnología concreta.

Por último, los límites de este bloque. No hay datos reales, no hay conexión con operadores ni bancos, y no se da asesoría jurídica, tributaria ni financiera. Los ejemplos son pequeños a propósito: un sistema real tiene muchos más casos, y se necesita revisión independiente de personas con experiencia antes de confiarle dinero de verdad.

## Cómo estudiar el bloque

Sigue la secuencia de la tabla, no los números de clase. Dedica una sesión a cada una o dos clases, y no avances sin poder hacer el ejercicio de cierre de la anterior.

Un método que funciona bien se resume en cinco pasos. Primero, lee la descripción de la clase en esta guía. Segundo, dibuja el estado antes y después de una operación, con dos cuentas y sus saldos. Tercero, pregúntate qué pasa si se corta en cada paso. Cuarto, escribe o ejecuta un pequeño código que lo compruebe. Quinto, explica con tus palabras qué invariante protege la técnica.

Practica el hábito de buscar el total. Siempre que algo no cuadre, calcula el total del sistema antes y después. El paso donde se mueve te dice dónde está el error.

Trabaja los ejemplos de este documento a mano antes de ejecutar el código. Después cambia los números y predice el resultado. Cuando falle tu predicción, ahí está lo que debes revisar.

Repasa con espaciado. Al terminar la fase uno, vuelve a contestar la autoevaluación de las primeras preguntas sin mirar la respuesta. Al terminar la fase dos, hazlo con todas. Si una pregunta te cuesta dos veces, vuelve a la clase correspondiente.

Estudia con otra persona si puedes. Explicar una condición de carrera a alguien, con dos vasos y dos cucharas, es una excelente comprobación de que la entiendes. Y recuerda: el estado real de las clases es de fichas por desarrollar, así que esta guía es tu mapa; no la tomes por un curso terminado.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan estas condiciones, todas a la vez. Has estudiado las veinticinco clases en su secuencia y has hecho a mano los ejercicios. Has contestado la autoevaluación del bloque y sabes explicar cada respuesta, no solo reproducirla. Y puedes resolver sin ayuda los seis ejemplos guiados de este documento y justificar cada paso.

Como prueba final, intenta lo siguiente sin mirar. Modela una transferencia con partida doble y demuestra que suma cero. Explica por qué dos retiradas simultáneas pueden dejar un saldo equivocado y propón dos defensas. Diseña una clave de idempotencia y explica qué hacer si llega con otro importe. Concilia tres listas pequeñas y clasifica las diferencias. Corrige un error con un reverso. Y describe qué datos no guardarías en un rastro de auditoría y por qué. Si lo logras con calma y con comprobación, estás listo para pasar al siguiente bloque.

Una nota sobre el estado del proyecto. Este documento cierra el temario del bloque, pero no certifica que las clases estén completas: las veinticinco son fichas por desarrollar, y ninguna se considera completa sin una revisión humana independiente.

## Referencias

- Gray, J. y Reuter, A., *Transaction Processing: Concepts and Techniques*, obra clásica sobre transacciones y recuperación. Consulta en línea no verificada de la edición concreta.
- Kleppmann, M., *Designing Data-Intensive Applications*, sobre transacciones, aislamiento y sistemas distribuidos. Consulta en línea no verificada de la edición vigente.
- Documentación oficial de SQLite y del módulo `sqlite3` de Python sobre transacciones y restricciones: consulta en línea no verificada de la versión usada.
- Documentación oficial del módulo `hashlib` de Python, sobre funciones de huella. Consulta en línea no verificada de la versión usada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B72 Datos e ingeniería](../B72/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B74 Infraestructura →](../B74/README.md)**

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
