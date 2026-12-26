<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 95 — Certificación y estándares

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 254 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-254-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B94 Integridad y antifraude](../B94/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B96 Derecho comparado →](../B96/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 95 — Certificación y estándares](../../assets/diagramas/bloques/B95.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Este bloque responde a una pregunta que parece sencilla: ¿qué significa que un sistema esté «certificado»? Mucha gente oye la palabra y entiende «garantizado», «sin fallos» o «aprobado para siempre». La realidad es más modesta y más interesante. Una certificación es una afirmación acotada: un tercero revisó cierto sistema, en cierta versión, contra ciertos requisitos, con ciertas pruebas, y dejó constancia de lo que encontró. Cada una de esas piezas importa. Si falta una, el certificado dice menos de lo que parece.

El bloque se mueve en el terreno de los sistemas de juego y de azar, pero lo que enseña vale para cualquier software o proceso que dependa de números aleatorios, de cálculos de probabilidad o de reglas que otros deben poder comprobar. Verás qué es un estándar técnico y quién lo publica. Verás qué hace un laboratorio de pruebas y por qué se le exige independencia. Verás cómo se diseña un plan de ensayo, cómo se guarda la evidencia, cómo se registra una no conformidad y cómo se corrige. Y, sobre todo, verás dónde termina lo que un certificado puede decir.

Los nombres que aparecen en la lista de temas son referencias reales, y conviene situarlas desde el principio. La Comisión de Juego del Reino Unido (UK Gambling Commission) publica normas técnicas para el juego a distancia, que en el temario se abrevian como «UK RTS». GLI son las siglas de Gaming Laboratories International, un laboratorio privado que además publica sus propios estándares. NIST es el Instituto Nacional de Estándares y Tecnología de Estados Unidos, que publica guías de seguridad y de generación de números aleatorios. ISO es la Organización Internacional de Normalización, cuyas normas sirven aquí como referencia general para sistemas de gestión y para el funcionamiento de los laboratorios. Del contenido exacto de cada documento no vamos a hablar de memoria: los textos cambian de versión y deben consultarse en la fuente oficial. Lo que sí podemos explicar es la lógica que comparten.

Esa lógica tiene cuatro ideas. Primera: un estándar es un conjunto de requisitos escrito de antemano, con una versión y una fecha. Segunda: comprobar los requisitos exige un método, y el método se escribe en un plan de pruebas. Tercera: quien comprueba debe ser independiente de quien fabrica, porque nadie es buen juez de su propio trabajo. Cuarta: todo lo que se afirma debe poder rastrearse hasta una evidencia. De estas cuatro ideas sale casi todo el resto.

La justificación del bloque en el currículo lo resume así: certificar no es demostrar ausencia de fallos; hay que distinguir entre normas, auditoría y responsabilidades. Esa frase será nuestro hilo. Cuando acabes, deberías leer un informe de certificación con ojo crítico: saber qué cubre, qué no cubre, qué versión protege y quién responde de qué.

Una advertencia sobre el enfoque. Este es un bloque defensivo y educativo. Se estudia cómo se evalúa y se audita un sistema propio o autorizado. No se explican maneras de saltarse controles, de engañar a un laboratorio ni de adivinar resultados de generadores de azar ajenos. Tampoco es un manual jurídico: lo que una jurisdicción exige hoy debe leerse en el texto vigente de su regulador, no aquí.

Una advertencia sobre el estado del trabajo. El temario de las veinticinco clases está revisado, pero las clases individuales de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Lo que lees aquí es una guía para orientarte, no una clase terminada ni revisada por una persona ajena al proyecto.

## Por qué está en ese lugar de la ruta

B95 tiene tres prerrequisitos: [B91](../B91/README.md) (Seguridad informática), [B93](../B93/README.md) (Auditoría de aleatoriedad) y [B94](../B94/README.md) (Integridad y antifraude). Cada uno aporta una pieza que aquí se usa sin volver a explicarla.

De la seguridad informática viene el vocabulario de amenaza, control, riesgo y defensa en profundidad. Un estándar es, en buena parte, una lista de controles que alguien decidió que deben existir. Sin saber qué es un control y para qué sirve, la lista parece un trámite.

De la auditoría de aleatoriedad viene la parte estadística. Ya sabes que un generador de números aleatorios se examina con pruebas, que una prueba tiene un nivel de significación y que pasar una batería no prueba que el generador sea perfecto. Aquí esa idea sube un escalón: ¿cómo se convierte una batería de pruebas en un requisito escrito, repetible y firmado por un tercero?

De integridad y antifraude viene la pregunta de qué puede salir mal con mala intención o con simple descuido. Un certificado protege frente a algunos fallos, pero no frente a todos. Entender el fraude ayuda a ver qué no cubre un ensayo de laboratorio.

La ruta pone este bloque después de esos tres por una razón de orden lógico. Primero se aprende a proteger un sistema, luego a medir su aleatoriedad, luego a detectar manipulaciones. Solo entonces tiene sentido preguntar cómo se deja todo eso por escrito para que otros lo verifiquen. Certificar es el último eslabón: convierte el trabajo técnico en una afirmación pública y comparable.

Mirando hacia delante, el bloque siguiente, [B96](../B96/README.md) (Derecho comparado), estudia cómo distintas jurisdicciones regulan estos temas. B95 prepara el terreno con una advertencia: ninguna norma ni cobertura se puede presumir universal. Lo que vale en un país, en una fecha y para un tipo de producto puede no valer en otro.

## Antes de empezar

No necesitas conocer ningún estándar de memoria. Tampoco hace falta saber programar a nivel avanzado. Hay tres cosas que sí conviene traer.

La primera es el hábito de preguntar «¿según qué documento, en qué versión?». Cuando alguien dice «cumple la norma», la pregunta útil es cuál norma, qué edición y qué partes. Verás que esta pregunta resuelve más malentendidos que cualquier fórmula.

La segunda es una noción básica de estadística. Recuerda que una prueba estadística puede equivocarse en dos sentidos: dar una alarma falsa o dejar pasar un fallo real. Recuerda también que con pocas pruebas se sabe poco. En los ejemplos usaremos probabilidades sencillas, potencias y una prueba de chi cuadrado. Cada símbolo se explica la primera vez que aparece.

La tercera es una actitud: la de revisor amable pero exigente. Un revisor no busca culpables. Busca que lo afirmado y lo comprobado coincidan. Si una frase de un informe no tiene evidencia detrás, la señala. Si la evidencia existe pero no apoya la frase, también.

Python aparece como cuaderno de comprobación. Los fragmentos son cortos y usan solo la biblioteca estándar: el módulo de azar con semilla fija para que los resultados se repitan, el módulo de combinatoria para contar casos y el módulo de resúmenes criptográficos para ver que dos versiones distintas dan huellas distintas. Los datos de todo el bloque son sintéticos o inventados para el ejemplo. Nunca se usan datos personales, credenciales ni conexiones a operadores reales.

Una nota sobre los términos. Casi todos los documentos de referencia están en inglés, así que en el glosario del final verás cada término en ambos idiomas. Cuando el texto diga «estándar» o «norma», se refiere a un documento técnico con requisitos. Cuando diga «certificado», se refiere a la constancia emitida tras una evaluación. Son cosas distintas y la confusión entre ambas es una de las fuentes de error que más veces verás.

## Mapa del bloque

El bloque tiene veinticinco clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases impares (C01 a C19): presenta los grandes actores y las piezas del proceso. Son los estándares y referencias (UK RTS, GLI, NIST, ISO), el auditor independiente, el plan de pruebas, la evidencia, las no conformidades, la remediación y los límites de una certificación. La segunda, llamada profundización y transferencia, reúne quince clases (C21 a C35) que vuelven sobre lo anterior con más detalle: alcance y versión, diferencias por producto, laboratorios acreditados, conflictos de interés, muestreo, cadena de evidencia, control de versiones, auditoría de cambios y comunicación pública.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  EST[Estándares: UK RTS, GLI, NIST, ISO] --> ALC[Alcance y versión]
  EST --> PLAN[Planes de prueba]
  AUD[Auditor independiente] --> LAB[Laboratorios acreditados]
  AUD --> IND[Independencia y conflictos]
  PLAN --> MUE[Muestreo]
  PLAN --> EVI[Evidencia y cadena de evidencia]
  MUE --> EVI
  EVI --> NC[No conformidades y hallazgos]
  NC --> REM[Remediación y seguimiento]
  ALC --> VER[Control de versiones certificadas]
  REM --> VER
  VER --> CAM[Auditoría de cambios]
  CAM --> LIM[Límites y comunicación pública]
  LAB --> EVI
  IND --> LIM
```

La primera figura es un mapa visual de las veinticinco clases, ordenadas como se estudian. Las dos primeras filas son la fase uno y las tres siguientes la fase dos. Los colores distinguen las fases: ámbar para el núcleo y azul para la profundización. Nota que muchas clases de la segunda fase llevan el mismo nombre que otras de la primera, con un añadido. Eso es intencionado: primero se conoce la idea y después se estudia con matices.

![Mapa de las veinticinco clases de B95 en dos fases](../../assets/diagrams/B95/01-mapa-de-clases.svg)

La segunda figura no muestra clases, sino el proceso que todas ellas describen. Se lee como un camino con seis paradas. Empieza en el estándar, donde se fijan el alcance y la versión. Sigue por el plan de ensayo, que dice qué se prueba y cómo. Pasa al laboratorio independiente, que ejecuta las pruebas. Llega a la evidencia y a los hallazgos, donde aparecen las no conformidades. Continúa en la remediación, donde se corrige y se vuelve a probar. Termina en el certificado, que queda ligado a una versión exacta. El recuadro de abajo recuerda lo más importante: cualquier cambio posterior reabre la pregunta de si el certificado sigue valiendo.

![Cadena de una certificación, del estándar al certificado y vuelta al cambio](../../assets/diagrams/B95/02-cadena-de-certificacion.svg)

Puedes usar la segunda figura como brújula. Cada vez que estudies una clase, pregúntate en qué parada está. Si la clase habla de planes de prueba, estás en la parada dos. Si habla de sellos de tiempo y huellas, estás en la parada cuatro. Si habla de qué decir al público, estás ya fuera del recuadro, en la comunicación.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B95-C01 — UK RTS](B95-C01.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C03 — GLI](B95-C03.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C05 — NIST](B95-C05.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C07 — ISO como referencia](B95-C07.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C09 — Auditor independiente](B95-C09.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C11 — Planes de prueba](B95-C11.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C13 — Evidencia](B95-C13.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C15 — No conformidades](B95-C15.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C17 — Remediación](B95-C17.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C19 — Limitaciones de certificación](B95-C19.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C21 — Alcance y versión de estándares](B95-C21.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C22 — UK Gambling Commission RTS](B95-C22.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C23 — GLI y diferencias por producto](B95-C23.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C24 — NIST y generación aleatoria](B95-C24.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C25 — ISO y sistemas de gestión](B95-C25.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C26 — Laboratorios acreditados](B95-C26.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C27 — Independencia y conflictos de interés](B95-C27.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C28 — Diseño de planes de ensayo](B95-C28.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C29 — Muestreo de pruebas](B95-C29.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C30 — Cadena de evidencia](B95-C30.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C31 — Hallazgos y no conformidades](B95-C31.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C32 — Remediación y seguimiento](B95-C32.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C33 — Control de versiones certificadas](B95-C33.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C34 — Auditoría de cambios](B95-C34.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
| [B95-C35 — Límites de certificación y comunicación pública](B95-C35.md) | 📝 ficha (por desarrollar) | B91, B93, B94 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción sigue el mismo guion: la pregunta que responde, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Los datos concretos de cada documento de referencia (números de apartado, plazos, umbrales) no se dan aquí y deben leerse en la edición vigente del texto original.

### B95-C01 — UK RTS

La pregunta de esta clase es qué es un estándar técnico emitido por un regulador y cómo se lee. Las normas técnicas del regulador británico para el juego a distancia, abreviadas RTS, son un buen primer ejemplo porque separan con claridad los requisitos (qué debe cumplir el sistema) de la manera de comprobarlos. La idea central es que un requisito bien escrito se puede verificar: dice qué debe ocurrir y deja espacio para una prueba. Un ejemplo breve: un requisito sobre aleatoriedad no dice «que sea justo», sino qué propiedades debe mostrar el resultado y cómo se demuestra. Lo que suele costar es leer un documento normativo sin perderse: hay definiciones, requisitos y notas, y no pesan lo mismo. Conecta con C22, que lo retoma con más detalle, con C03 por la comparación con otro estándar y con C13 porque todo requisito acaba pidiendo evidencia.

### B95-C03 — GLI

Aquí se estudia qué es un laboratorio de pruebas del sector y qué papel tiene un conjunto de estándares publicados por una entidad privada. La pregunta es: si el regulador fija exigencias, ¿quién prueba que el sistema las cumple? La idea central es que un laboratorio puede cumplir dos funciones a la vez, publicar estándares propios y evaluar productos frente a estándares propios o ajenos. Esa doble función es útil y obliga a pensar en independencia. Un ejemplo breve: un mismo producto puede evaluarse frente a la norma de un regulador y frente a una guía del laboratorio, y los informes no son intercambiables. Cuesta no confundir «lo certificó un laboratorio conocido» con «cumple la ley de mi país». Conecta con C23 (diferencias por producto), con C26 (laboratorios acreditados) y con C09 (auditor independiente).

### B95-C05 — NIST

La clase estudia qué aporta un organismo público de normalización a la evaluación de sistemas, en especial en seguridad y en generación de números aleatorios. La pregunta es qué significa que una guía técnica sea de referencia aunque no sea una ley. La idea central es que los documentos de NIST describen métodos y requisitos que otros adoptan por convención o por mandato: una batería de pruebas estadísticas para secuencias de bits, recomendaciones sobre generadores deterministas y sobre fuentes de entropía. Un ejemplo breve: aplicar una batería a una secuencia produce varios valores p, y leerlos exige saber qué probabilidad de falsa alarma se acepta. Cuesta entender que superar la batería no demuestra que el generador sea seguro. Conecta con C24, con B93 (auditoría de aleatoriedad) y con C19, los límites de una certificación.

### B95-C07 — ISO como referencia

Esta clase explica qué papel juegan las normas ISO cuando no son requisitos específicos del juego, sino marcos generales. La pregunta es qué se certifica cuando se certifica un sistema de gestión, y en qué se diferencia de certificar un producto. La idea central es que una norma de gestión evalúa cómo trabaja una organización (procesos, responsables, revisiones, mejora) y no el comportamiento de un programa concreto. Un ejemplo breve: una empresa puede tener su gestión de seguridad de la información auditada y aun así lanzar una versión con un error de cálculo, porque lo primero no examina el código. Cuesta distinguir proceso de producto. Conecta con C25 (ISO y sistemas de gestión), con C26 (laboratorios, porque otra norma ISO describe su competencia) y con C34 (auditoría de cambios).

### B95-C09 — Auditor independiente

La pregunta es quién tiene autoridad para decir que algo cumple y por qué se le cree. La idea central es la independencia: el auditor no debe depender, para su sustento ni para su reputación, del resultado que emita. Se estudian tres tipos de revisión: la interna (la hace la propia organización), la de segunda parte (la hace un cliente) y la de tercera parte (la hace alguien ajeno a ambos). Un ejemplo breve: si el equipo que programa un generador es también el que firma que funciona, falta un par de ojos distintos. Cuesta aceptar que independencia no es hostilidad: se puede colaborar sin perder la libertad de concluir lo contrario. Conecta con C27, con C26 y con C31.

### B95-C11 — Planes de prueba

Se estudia cómo se pasa de «hay que comprobar esto» a una lista ordenada de pruebas repetibles. La pregunta es qué debe contener un plan para que otra persona, en otro momento, obtenga lo mismo. La idea central es que cada prueba declara su objetivo, su requisito de origen, sus datos de entrada, los pasos, el resultado esperado y el criterio para decidir si pasa o no. Un ejemplo breve: «verificar que los resultados de un sorteo simulado se reparten por igual» se convierte en «generar seis mil resultados con una semilla anotada y calcular el chi cuadrado frente a un valor crítico fijado de antemano». Cuesta fijar el criterio antes de ver los datos. Conecta con C28 (diseño de planes de ensayo), con C29 (muestreo) y con C13 (evidencia).

### B95-C13 — Evidencia

La clase responde a qué cuenta como prueba de que algo se hizo y salió como se dice. La idea central es que la evidencia es un registro que otra persona puede revisar sin fiarse de quien lo presenta: la versión probada, la fecha, quién ejecutó, con qué datos y qué salió. Un ejemplo breve: una captura de pantalla con «aprobado» no basta; un registro con la huella del programa probado, la semilla, la salida completa y la firma de quien lo ejecutó, sí se puede comprobar. Lo que cuesta es registrar lo aburrido: versiones, parámetros, ajustes. Conecta con C30 (cadena de evidencia), con C15 (porque la evidencia sostiene o desmiente un hallazgo) y con C33 (versiones certificadas).

### B95-C15 — No conformidades

Aquí se aprende qué es una no conformidad: una diferencia comprobable entre lo que pide un requisito y lo que se encontró. La pregunta es cómo se redacta un hallazgo para que sea útil y justo. La idea central es que un buen hallazgo tiene cuatro partes: el requisito, la evidencia, la diferencia y su gravedad. Un ejemplo breve: «el sistema no registra la versión del generador en cada sesión, y el requisito pide poder reconstruirla» es un hallazgo; «el sistema parece poco fiable» no lo es. Cuesta separar la observación de la opinión. Conecta con C13, con C17 (remediación), con C31 (hallazgos y no conformidades en detalle) y con B94, porque algunas diferencias son señales de fraude y otras solo descuidos.

### B95-C17 — Remediación

La clase explica qué ocurre después de encontrar una no conformidad. La pregunta es cómo se corrige de manera que la corrección también se pueda comprobar. La idea central es que remediar no es solo arreglar: es corregir la causa, probar de nuevo lo afectado y dejar constancia. Un ejemplo breve: si una falla se debió a una configuración equivocada, no basta cambiarla; hay que revisar si otras instalaciones tienen la misma. Cuesta resistir la tentación de parchear el síntoma y declarar el caso cerrado. Conecta con C15, con C32 (remediación y seguimiento), con C33 (porque un arreglo crea una versión nueva) y con C34 (hay que auditar el cambio).

### B95-C19 — Limitaciones de certificación

Probablemente la clase más importante del núcleo. La pregunta es qué no puede decir un certificado. La idea central es que una certificación cubre un alcance, una versión y un conjunto finito de pruebas, y que ninguna prueba finita demuestra ausencia de fallos. Un ejemplo breve: si se prueban trescientos casos sin ningún fallo, no se puede afirmar que la tasa de fallos sea cero, sino que, con un nivel de confianza dado, es menor que cierta cota. Cuesta aceptar que «cero fallos observados» y «cero fallos» no son lo mismo. Conecta con casi todas las demás, en especial con C21 (alcance), C29 (muestreo) y C35 (comunicación pública).

### B95-C21 — Alcance y versión de estándares

La pregunta es a qué se refiere exactamente un certificado: qué sistema, qué módulos, qué entorno y contra qué edición de qué documento. La idea central es que el alcance traza una frontera, y todo lo que queda fuera no está cubierto. Del mismo modo, los estándares se revisan: una edición puede incluir requisitos que la anterior no tenía. Un ejemplo breve: un producto certificado frente a una edición antigua puede no cumplir la vigente, y el certificado sigue siendo cierto para lo que dijo. Cuesta leer la letra pequeña del alcance. Conecta con C01 y C03 (los estándares), con C33 (versiones del producto) y con C35 (qué se puede afirmar en público).

### B95-C22 — UK Gambling Commission RTS

Es la clase C01 vista con lupa. La pregunta es cómo se organizan, en un documento regulador real, los requisitos y cómo se vinculan con pruebas concretas. La idea central es aprender a «trazar»: de cada requisito a una prueba y de cada prueba a una evidencia. Un ejemplo breve: tomar un requisito cualquiera y construir una tabla de tres columnas con el requisito, la prueba que lo comprueba y la evidencia que se guardará. Cuesta que los documentos de regulador mezclan obligaciones, recomendaciones y notas, y hay que distinguirlas. Conecta con C01, C11 y C28, y recuerda que el texto vigente debe consultarse siempre en la fuente oficial; aquí no se cita ningún apartado de memoria.

### B95-C23 — GLI y diferencias por producto

La pregunta es por qué un mismo laboratorio usa estándares distintos según el tipo de producto. La idea central es que un generador de números, un juego de casino en línea, un sistema de apuestas deportivas o un terminal físico tienen riesgos diferentes, y por eso se evalúan con requisitos distintos. Un ejemplo breve: un requisito que tiene mucho sentido para un juego con resultados aleatorios puede no aplicarse a un producto cuyo resultado depende de un evento deportivo. Cuesta no generalizar un informe a productos parecidos pero no iguales. Conecta con C03, C21 y C28.

### B95-C24 — NIST y generación aleatoria

Aquí se estudia la parte de la guía de NIST dedicada a generar números aleatorios: qué es una fuente de entropía, qué es un generador determinista de bits y por qué ambos se evalúan de manera distinta. La pregunta es cómo se certifica algo cuyo resultado, por definición, no se puede predecir. La idea central es que no se evalúa un resultado suelto, sino el diseño, la fuente y el comportamiento estadístico en conjunto. Un ejemplo breve: una batería de pruebas puede aprobar una secuencia producida por un algoritmo débil, porque las pruebas miran el aspecto de la secuencia y no el origen. Cuesta separar «parece aleatorio» de «es imprevisible». Conecta con C05, con B93 y con C19. Este bloque no enseña a predecir generadores ajenos.

### B95-C25 — ISO y sistemas de gestión

La clase profundiza en lo que se certifica cuando se certifica un sistema de gestión. La pregunta es qué evidencia se pide a una organización para mostrar que sus procesos existen y funcionan. La idea central es el ciclo de planificar, hacer, verificar y mejorar, aplicado a cosas como el control de cambios, la gestión de incidentes y la formación del personal. Un ejemplo breve: una auditoría de gestión revisa que exista un procedimiento de cambios y una muestra de cambios reales que lo hayan seguido. Cuesta ver que esto complementa la certificación de producto, pero no la sustituye. Conecta con C07, C27 y C34.

### B95-C26 — Laboratorios acreditados

La pregunta es qué respalda a un laboratorio: quién comprueba al que comprueba. La idea central es la acreditación: un organismo reconocido evalúa la competencia técnica del laboratorio, de acuerdo con una norma internacional sobre laboratorios de ensayo, y revisa periódicamente que la mantenga. Un ejemplo breve: dos laboratorios que emiten informes parecidos pueden diferir en el alcance de su acreditación, y un informe fuera de ese alcance pesa menos. Cuesta recordar que acreditación y certificación son cosas distintas: se acredita a quien evalúa y se certifica lo evaluado. Conecta con C03, C07 y C09.

### B95-C27 — Independencia y conflictos de interés

La clase examina cuándo falla la independencia. La pregunta es cómo reconocer un conflicto de interés antes de que dañe una conclusión. La idea central es que el riesgo no depende de la mala fe: basta con que quien evalúa también asesoró en el diseño, depende económicamente de un solo cliente o tiene prisa por cerrar. Un ejemplo breve: un laboratorio que ayudó a escribir el producto y luego lo examina se revisa a sí mismo. Las salvaguardas habituales son separar equipos, declarar relaciones y rotar revisores. Cuesta admitir que a veces la solución es rechazar el encargo. Conecta con C09, C26 y C31.

### B95-C28 — Diseño de planes de ensayo

Aquí el plan de pruebas de C11 se diseña desde cero. La pregunta es cómo decidir qué probar primero y qué pruebas bastan. La idea central es partir del riesgo: se prueba con más detalle lo que, si falla, hace más daño o es más difícil de detectar después. Un ejemplo breve: el cálculo de un pago merece más casos que el color de un botón. El plan debe incluir criterios de aprobación fijados antes de ejecutar, datos sintéticos controlados y un orden que permita repetir. Cuesta equilibrar exhaustividad y tiempo. Conecta con C11, C29 y C22.

### B95-C29 — Muestreo de pruebas

Nunca se prueba todo. La pregunta es cuántos casos tomar y cómo elegirlos para que la conclusión sea defendible. La idea central es que una muestra bien elegida permite decir algo sobre el conjunto, siempre con incertidumbre. Un ejemplo breve: si el dos por ciento de las instalaciones tuviera un defecto y se revisaran cincuenta al azar, la probabilidad de ver al menos una defectuosa es aproximadamente del sesenta y cuatro por ciento; es decir, más de un tercio de las veces el defecto pasaría inadvertido. Cuesta aceptar que una muestra pequeña con «cero fallos» dice poco. Conecta con C19, C28 y C30.

### B95-C30 — Cadena de evidencia

La clase estudia cómo se conserva la evidencia sin que se pueda alterar sin dejar rastro. La pregunta es cómo sabe un tercero que el registro que ve es el que se generó. La idea central es combinar identificación (qué es), integridad (no ha cambiado) y trazabilidad (quién la tocó y cuándo). Un ejemplo breve: una huella criptográfica del archivo probado, anotada junto a la fecha, permite detectar cualquier cambio posterior. Cuesta mantener la disciplina cuando el proceso parece burocrático. Conecta con C13, C33 y con B91 y B94, por las ideas de integridad.

### B95-C31 — Hallazgos y no conformidades

Es la clase C15 en el trabajo real. La pregunta es cómo se clasifican y se priorizan los hallazgos cuando son muchos. La idea central es separar gravedad (cuánto daño puede causar), alcance (a cuánto afecta) y facilidad de corrección. Un ejemplo breve: de veinticinco pruebas, siete con diferencias hacen una proporción de veintiocho por ciento, pero esa cifra por sí sola no dice si son siete faltas leves o una grave. Cuesta no reducir un informe a un solo número. Conecta con C15, C17 y C32.

### B95-C32 — Remediación y seguimiento

La pregunta es cómo se cierra de verdad un hallazgo. La idea central es el seguimiento: fijar un responsable, un plazo y una verificación independiente de que la corrección funciona y no creó otro problema. Un ejemplo breve: de siete hallazgos, tres corregidos y verificados dejan cuatro abiertos, y un informe honesto lo dice con esa cifra. Cuesta evitar el cierre administrativo sin comprobación técnica. Conecta con C17, C33 y C34, porque corregir cambia el sistema.

### B95-C33 — Control de versiones certificadas

La clase responde a cómo saber que lo que se usa es lo que se certificó. La idea central es identificar cada versión de forma única, por ejemplo con una huella criptográfica del paquete, y guardar la lista de versiones aprobadas. Un ejemplo breve: dos configuraciones que difieren en una sola letra producen huellas completamente distintas, así que una diferencia mínima no pasa desapercibida. Cuesta mantener el vínculo entre el certificado y la versión a lo largo del tiempo. Conecta con C21, C30 y C34.

### B95-C34 — Auditoría de cambios

La pregunta es qué se hace cuando un sistema ya certificado cambia. La idea central es clasificar el cambio según su impacto: los hay que no afectan a lo certificado, los hay que exigen repetir algunas pruebas y los hay que obligan a una reevaluación completa. Un ejemplo breve: actualizar el texto de un mensaje no es lo mismo que sustituir el generador de números. Cuesta decidir el impacto sin subestimarlo, porque las dependencias son a veces invisibles. Conecta con C07, C25, C32 y C33.

### B95-C35 — Límites de certificación y comunicación pública

La clase de cierre. La pregunta es qué se puede decir al público sin engañarlo. La idea central es que la comunicación debe igualar a la evidencia: mencionar el alcance, la versión, la fecha y el emisor, y evitar expresiones absolutas como «totalmente seguro» o «imposible de manipular». Un ejemplo breve: «la versión tal fue evaluada por un laboratorio independiente frente a tal documento en tal fecha» es verificable; «es 100 % justo» no. Cuesta resistir la presión comercial de simplificar. Conecta con C19, C21 y B96, donde se verá cómo cambian las exigencias entre jurisdicciones.

## Conceptos clave paso a paso

Hay unas pocas ideas que atraviesan las veinticinco clases. Si las tienes claras, cada clase nueva es una variación sobre ellas.

### Norma, auditoría y certificado no son lo mismo

Una norma o estándar es un documento: dice qué se pide. Una auditoría es una actividad: alguien comprueba si lo pedido se cumple. Un certificado es una constancia: dice que, en una fecha, esa comprobación terminó con cierto resultado. Son tres cosas distintas, con tres autores posibles y tres maneras de fallar.

Una analogía: la ley de tráfico es la norma, la inspección técnica del coche es la auditoría y el sello en el parabrisas es el certificado. El sello no dice que el coche no se averiará. Dice que, el día de la inspección, pasó las pruebas previstas. El límite de la analogía es que un coche se inspecciona con pruebas físicas muy estandarizadas, mientras que un sistema de software puede cambiar con una sola línea, de modo que el vínculo entre sello y objeto es más frágil.

### Alcance y versión

El alcance dice qué parte del sistema se evaluó. La versión dice qué estado exacto de ese sistema. Juntos forman la frontera de lo que el certificado puede afirmar. Fuera de esa frontera no hay afirmación, ni a favor ni en contra.

Piensa en una foto con un recuadro. Lo que sale dentro del recuadro es lo certificado. Lo que queda fuera puede ser perfecto o terrible, pero el certificado no lo sabe. Cuando alguien dice «está certificado», la pregunta útil es: ¿qué sale en el recuadro?

### Independencia

Un revisor es independiente cuando su conclusión no cambia su situación personal o económica. Es una propiedad de la relación, no de la persona. Un auditor honesto puede dejar de ser independiente si depende de un único cliente. Por eso las normas sobre laboratorios y auditores piden políticas de imparcialidad, no solo buena voluntad.

La independencia tiene grados. La revisión interna es la menos independiente, pero la más rápida y la que mejor conoce el sistema. La de tercera parte es la más independiente, pero conoce menos el contexto. Un buen programa usa ambas.

### Pruebas finitas y conclusiones acotadas

Este es el corazón del bloque. Una prueba mira un número finito de casos. De un número finito de casos sin fallos no se puede deducir que no haya fallos. Lo que sí se puede deducir es una cota: con cierta confianza, la tasa de fallos es menor que cierto número.

Existe una regla práctica llamada regla del tres. Si se hacen n pruebas independientes y no se observa ningún fallo, con un nivel de confianza del noventa y cinco por ciento la tasa real de fallos no supera aproximadamente tres dividido entre n. Es una aproximación; en el ejemplo 2 la calcularemos exactamente. La lección es cualitativa: para demostrar una tasa muy baja hacen falta muchísimas pruebas, y con pocas, la cota es todavía alta.

### Falsas alarmas y pruebas múltiples

Una prueba estadística se configura con un nivel de significación, por ejemplo uno por ciento. Significa que, si el generador es bueno, la prueba lo marcará como sospechoso una de cada cien veces por puro azar. Si se aplican muchas pruebas independientes, la probabilidad de que alguna dé una falsa alarma crece. Por eso un informe serio explica cuántas pruebas se hicieron y cómo se interpretan los resultados en conjunto, no una a una.

Un valor p aislado «un poco bajo» entre quince pruebas no es una señal clara. Un valor p extremo, repetido con otra muestra, sí lo es. Distinguir ambos casos es parte del criterio profesional.

### Trazabilidad

Trazar es poder ir hacia atrás: del certificado al informe, del informe a la prueba, de la prueba al requisito y de la evidencia a la versión probada. Si algún eslabón falta, la cadena se rompe. La trazabilidad no hace verdadero lo afirmado, pero permite comprobarlo. Un sistema que no se puede comprobar solo puede creerse, y creer no es auditar.

### Seguridad y azar: qué no hace este bloque

Aclaremos un límite. Estudiar cómo se evalúa un generador de números aleatorios no es estudiar cómo adivinarlo. Si el generador está bien diseñado y bien alimentado, sus resultados no son predecibles, y ni la inteligencia artificial ni la computación cuántica cambian eso para un sorteo genuinamente aleatorio. Lo que sí puede ocurrir es que un diseño sea defectuoso, que se filtre una semilla o que la fuente de entropía sea pobre. Detectar esos problemas en sistemas propios o autorizados es el objetivo defensivo del bloque.

## Ejemplos guiados

Los números siguientes se comprobaron ejecutando código. Los datos son sintéticos. Ninguno describe un sistema, un operador ni un laboratorio reales.

### Ejemplo 1: ¿cuánto vale una muestra pequeña?

Imagina que una organización tiene instaladas muchas copias de un sistema y sospecha que un dos por ciento tiene una configuración defectuosa. Un revisor toma una muestra al azar de cincuenta copias. ¿Qué probabilidad hay de que encuentre al menos una defectuosa?

Paso 1: la probabilidad de que una copia elegida sea correcta es 1 − 0,02 = 0,98. Paso 2: si las elecciones son independientes, la probabilidad de que las cincuenta sean correctas es 0,98 elevado a 50. Paso 3: la probabilidad de encontrar al menos una defectuosa es 1 menos ese número. El resultado es 0,6358, es decir, aproximadamente un sesenta y cuatro por ciento. Dicho al revés: más de un tercio de las veces la muestra de cincuenta no vería nada y el revisor podría concluir, equivocadamente, que todo está bien.

Ahora un caso más realista, sin reposición. Hay 200 copias en total, 10 defectuosas (cinco por ciento) y se revisan 30. La probabilidad de no ver ninguna defectuosa es el número de maneras de elegir 30 entre las 190 buenas dividido entre el número de maneras de elegir 30 entre las 200. Eso da 0,1889. La probabilidad de detectar al menos una es 0,8111, algo más del ochenta y uno por ciento. La lección es que el tamaño de la muestra y la frecuencia del defecto deciden todo, y que un resultado «sin hallazgos» siempre debe acompañarse del tamaño de la muestra.

```python
from math import comb
print(1 - 0.98**50)
print(1 - comb(190, 30) / comb(200, 30))
```

### Ejemplo 2: cero fallos observados no es cero fallos

Un laboratorio ejecuta 300 pruebas independientes de un mismo requisito y no observa ningún fallo. ¿Qué se puede decir de la tasa real de fallos p?

Planteamiento: si la tasa real fuera p, la probabilidad de no ver ningún fallo en 300 pruebas sería (1 − p) elevado a 300. Se acepta como límite superior de la tasa el valor de p que haga esa probabilidad igual a 0,05 (confianza del noventa y cinco por ciento). Despejando, p = 1 − 0,05 elevado a 1/300. El valor es 0,00994, casi un uno por ciento. La regla del tres da 3/300 = 0,01, casi igual.

Con 1.000 pruebas sin fallos la cota baja a 0,00299, casi un tres por mil. Pasar de 300 a 1.000 pruebas mejora la cota, pero no la lleva a cero. Ninguna cantidad finita de pruebas sin fallos permite afirmar «cero». Esta es la razón técnica de que una certificación no demuestre ausencia de fallos.

```python
n = 300
print(1 - 0.05**(1/n), 3/n)
n = 1000
print(1 - 0.05**(1/n), 3/n)
```

### Ejemplo 3: leer una prueba de chi cuadrado sobre un dado sintético

Un plan de ensayo pide comprobar que un generador de resultados entre uno y seis reparte los valores por igual. Se genera, con semilla 2024, una muestra de 6.000 resultados. Si el reparto fuera exacto, cada cara saldría 1.000 veces. Los conteos observados fueron 1029, 1020, 956, 973, 976 y 1046.

El estadístico de chi cuadrado suma, para cada cara, el cuadrado de la diferencia entre lo observado y lo esperado, dividido entre lo esperado. Aquí: (29² + 20² + 44² + 27² + 24² + 46²)/1000 = (841 + 400 + 1936 + 729 + 576 + 2116)/1000 = 6,598. Con seis caras hay cinco grados de libertad (seis conteos menos uno, porque suman fijo 6.000). El valor crítico al cinco por ciento para cinco grados de libertad es aproximadamente 11,07, una cifra tabulada. Como 6,598 es menor que 11,07, no se rechaza la hipótesis de reparto uniforme.

Para ver la otra cara, se generó una muestra sintética con la cara seis un poco más probable (0,18 en vez de 0,1667) y las demás con 0,164. Con semilla 7 salieron 1024, 1014, 983, 930, 974 y 1075, y el estadístico fue 12,262, que supera 11,07: la prueba da alarma. Dos observaciones. Primera, con otra semilla el resultado podría haber sido distinto, porque la prueba tiene una potencia limitada. Segunda, el criterio de 11,07 debía estar escrito en el plan antes de mirar los datos. Si se elige después, la prueba pierde valor.

```python
import random
r = random.Random(2024)
c = [0]*6
for _ in range(6000):
    c[r.randrange(6)] += 1
print(c, sum((x-1000)**2/1000 for x in c))
```

### Ejemplo 4: muchas pruebas, muchas falsas alarmas

Un laboratorio aplica quince pruebas estadísticas independientes, cada una con nivel de significación del uno por ciento, a un generador que en realidad es correcto. ¿Cuál es la probabilidad de que al menos una dé una falsa alarma?

Cada prueba pasa con probabilidad 0,99. Todas pasan con probabilidad 0,99 elevado a 15. Al menos una falla con probabilidad 1 − 0,99^15 = 0,1399, casi un catorce por ciento. Con una sola prueba es 0,01; con cinco, 0,0490. La consecuencia práctica es que un informe debe fijar de antemano cómo se tratará una alarma aislada, por ejemplo repetir con otra muestra independiente, y no declarar un fallo del generador ante cada valor aislado.

```python
for k in (1, 5, 15):
    print(k, 1 - 0.99**k)
```

### Ejemplo 5: la huella de una versión

Dos configuraciones del mismo programa, que solo difieren en una letra, producen resúmenes SHA-256 totalmente distintos. Para el texto «motor-v1.4.2 config=A» los primeros dieciséis caracteres hexadecimales del resumen son 51cdcf10934f8935. Para «motor-v1.4.2 config=B» son d2a35d7305ac1fee. Los textos son inventados. Lo importante es que una diferencia mínima cambia por completo la huella. Por eso un certificado puede apuntar a la huella de la versión evaluada: si alguien despliega otra cosa, la huella no coincide y la discrepancia se detecta sin discutir.

Esta huella no demuestra que la versión sea buena. Solo demuestra que es la misma que se evaluó. Son dos preguntas diferentes y el control de versiones certificadas responde únicamente a la segunda.

```python
import hashlib
for t in ("motor-v1.4.2 config=A", "motor-v1.4.2 config=B"):
    print(hashlib.sha256(t.encode()).hexdigest()[:16])
```

### Ejemplo 6: un caso de análisis, el informe que dice demasiado

Un folleto afirma: «Nuestro sistema está certificado y es imposible de manipular». Analicemos la frase con las preguntas del bloque.

Pregunta uno, ¿qué se certificó? El folleto no dice qué módulo ni qué versión. Falta el alcance. Pregunta dos, ¿frente a qué documento? No hay edición ni fecha. Pregunta tres, ¿quién? No se nombra al laboratorio ni se indica su acreditación. Pregunta cuatro, ¿qué resultado? Un certificado puede incluir condiciones y observaciones, y la frase las omite. Pregunta cinco, ¿«imposible de manipular»? Ninguna evaluación finita demuestra una imposibilidad; como máximo, que ciertas pruebas no encontraron manipulación.

Una versión corregida y honesta sería: «La versión identificada con esta huella fue evaluada por un laboratorio acreditado frente a la edición indicada del documento de referencia, con el alcance descrito en el informe público; el informe está disponible». Es menos vistosa, pero cada palabra se puede comprobar. El ejercicio entrena una habilidad útil: pasar de la frase publicitaria a la frase comprobable.

## Errores frecuentes y malentendidos

**«Certificado significa sin fallos.»** No. Significa que ciertas pruebas, sobre cierto alcance y versión, se hicieron y dieron cierto resultado. El ejemplo 2 muestra por qué ninguna cantidad finita de pruebas demuestra cero fallos.

**«Una vez certificado, siempre certificado.»** Un certificado describe un momento y una versión. Si el sistema o el estándar cambian, hay que preguntar si sigue siendo válido. Muchos regímenes lo tratan con revisiones periódicas, pero el detalle depende de cada jurisdicción y debe leerse en el texto vigente.

**«Si lo certificó un laboratorio famoso, cumple la ley de mi país.»** La fama no es alcance. Un informe puede ser excelente y referirse a otro documento, otra edición u otro producto. La conformidad con la ley local la determina la norma local.

**Confundir acreditación con certificación.** Se acredita al laboratorio, es decir, se reconoce su competencia para cierto tipo de ensayos. Se certifica el producto o el sistema evaluado. Un laboratorio acreditado puede emitir un informe fuera de su alcance acreditado, y entonces ese informe pesa menos.

**Confundir norma de gestión con norma de producto.** Que una organización tenga un sistema de gestión certificado indica que sus procesos están auditados. No indica que cada versión de cada programa que lanza esté libre de errores.

**Fijar los criterios después de ver los datos.** Si el umbral de aprobación se escoge tras ver el resultado, siempre se puede encontrar uno que apruebe. El criterio debe estar escrito antes.

**Interpretar un valor p aislado como veredicto.** Entre muchas pruebas, algún valor bajo aparecerá por azar. Hay que mirar el conjunto y repetir ante dudas (ejemplo 4).

**Creer que pasar una batería estadística prueba que un generador es seguro.** Las baterías miran el aspecto de la secuencia. Un algoritmo de diseño débil pero con buen aspecto puede pasarlas. La seguridad se evalúa también por diseño, fuente de entropía y gestión de la semilla.

**Tratar un hallazgo como un insulto.** Una no conformidad es información. Si la organización la entierra, el siguiente revisor la encontrará más cara.

**Cerrar el hallazgo sin verificar.** Declarar «corregido» sin repetir la prueba afectada es cerrar un papel, no un problema.

**Olvidar que corregir crea una versión nueva.** Un arreglo cambia el sistema. Hay que identificar la versión nueva y decidir qué pruebas repetir.

**Comunicar más de lo que dice el informe.** Frases absolutas como «cien por cien justo» o «imposible de manipular» superan lo que cualquier evidencia puede apoyar.

**Presumir que una tasa, una norma o una cobertura vale en todas partes.** Depende de la jurisdicción, de la fecha y del texto vigente. Ante la duda se consulta la fuente oficial y, si hay una decisión jurídica de por medio, a un profesional cualificado.

## Glosario bilingüe

- **Estándar o norma / standard**: documento con requisitos técnicos, con edición y fecha.
- **Certificación / certification**: constancia emitida tras evaluar algo frente a requisitos.
- **Acreditación / accreditation**: reconocimiento formal de que un laboratorio u organismo es competente para cierto tipo de ensayos.
- **Auditoría / audit**: examen sistemático de si lo afirmado coincide con la evidencia.
- **Auditor independiente / independent auditor**: revisor sin vínculo que condicione su conclusión.
- **Laboratorio de ensayo / testing laboratory**: organización que ejecuta pruebas y emite informes.
- **Requisito / requirement**: condición que el sistema debe cumplir.
- **Alcance / scope**: parte del sistema y del entorno que cubre la evaluación.
- **Versión / version**: estado identificable y fijo de un sistema.
- **Plan de pruebas / test plan**: documento que define qué se prueba, cómo y con qué criterio.
- **Caso de prueba / test case**: una prueba concreta con entradas, pasos y resultado esperado.
- **Criterio de aprobación / pass criterion**: regla fijada de antemano para decidir si una prueba pasa.
- **Evidencia / evidence**: registro verificable de lo que se hizo y se obtuvo.
- **Cadena de evidencia / chain of evidence**: registro de quién custodió la evidencia y cuándo.
- **Trazabilidad / traceability**: posibilidad de enlazar requisito, prueba, evidencia y versión.
- **No conformidad / nonconformity**: diferencia comprobable entre un requisito y lo encontrado.
- **Hallazgo / finding**: observación recogida por un revisor, conforme o no.
- **Remediación / remediation**: corrección de la causa de un hallazgo y su verificación.
- **Seguimiento / follow-up**: control de que lo corregido sigue corregido.
- **Muestreo / sampling**: selección de una parte de los casos para inferir sobre el conjunto.
- **Valor p / p-value**: probabilidad de ver un resultado tan extremo si la hipótesis de partida fuera cierta.
- **Nivel de significación / significance level**: probabilidad de falsa alarma que se acepta en una prueba.
- **Chi cuadrado / chi-squared**: estadístico que compara conteos observados con esperados.
- **Entropía / entropy**: medida de imprevisibilidad de una fuente.
- **Resumen criptográfico o huella / hash or fingerprint**: valor derivado de un archivo que cambia con cualquier modificación.
- **Conflicto de interés / conflict of interest**: situación en que un interés propio puede sesgar un juicio profesional.
- **Sistema de gestión / management system**: conjunto de procesos de una organización para cumplir objetivos y mejorarlos.
- **Control de cambios / change control**: proceso para evaluar y registrar modificaciones.

## Al terminar podrás

- Explicar con tus palabras la diferencia entre norma, auditoría y certificado.
- Leer un certificado o un informe y localizar su alcance, su versión, su emisor y su fecha.
- Distinguir un estándar de requisitos de un marco de gestión y saber qué evalúa cada uno.
- Explicar qué es la independencia de un auditor y detectar un posible conflicto de interés.
- Convertir un requisito en un caso de prueba con criterio de aprobación escrito de antemano.
- Calcular la probabilidad de detectar un defecto con una muestra y la cota de la tasa de fallos tras cero fallos observados.
- Interpretar una prueba de chi cuadrado sencilla y explicar por qué varias pruebas elevan las falsas alarmas.
- Redactar una no conformidad con requisito, evidencia, diferencia y gravedad.
- Describir cómo se verifica una remediación y cómo se vincula un certificado a una versión.
- Reescribir una frase publicitaria exagerada en una frase comprobable.
- Reconocer que ningún texto de este bloque sustituye la consulta del documento vigente ni el consejo profesional.

## El hilo entre las clases

Las veinticinco clases cuentan una sola historia desde distintos ángulos. Empieza con los documentos que fijan los requisitos: UK RTS, GLI, NIST e ISO. Cada uno aporta algo distinto. Los reguladores dicen qué se exige en su ámbito. Los laboratorios publican y aplican estándares de ensayo. Los organismos de normalización ofrecen métodos y marcos generales. Esa variedad explica por qué «cumplir la norma» sin decir cuál es una frase vacía.

Después entra quien comprueba: el auditor independiente. La pregunta pasa de «qué se pide» a «quién lo comprueba y por qué le creemos». De ahí salen la acreditación, la independencia y los conflictos de interés.

Luego viene el método. El plan de pruebas convierte requisitos en casos. El muestreo decide cuántos casos y cuáles. La evidencia y su cadena registran lo hecho. Este tramo es el más técnico y el que usa más números: probabilidades de detección, cotas tras cero fallos, pruebas de chi cuadrado y falsas alarmas.

A continuación se encuentra la desviación. Las no conformidades describen diferencias, la remediación las corrige y el seguimiento comprueba que la corrección se mantiene. Ahí se ve que certificar es un proceso con ida y vuelta.

Después aparece el tiempo. Un certificado se emite sobre una versión, pero los sistemas cambian. El control de versiones y la auditoría de cambios enlazan la certificación con la vida real del producto.

Por último llega la comunicación, que cierra el círculo. Todo lo anterior fija lo que se puede afirmar con honestidad; la comunicación pública es el momento en que alguien decide si afirma exactamente eso o exagera. La clase sobre límites de la certificación vuelve así al punto de partida: certificar no es demostrar ausencia de fallos.

Con los bloques previos el hilo es claro. B91 enseña qué controles existen, B93 enseña a medir la aleatoriedad y B94 enseña qué puede salir mal con mala fe. B95 une los tres en un procedimiento comprobable. Con el bloque siguiente, B96, el hilo continúa: una vez que se sabe qué se puede decir con evidencia, hay que preguntar qué dice cada jurisdicción sobre quién debe hacerlo y con qué consecuencias.

## Debates abiertos y límites

**¿Cuánta independencia es suficiente?** En muchos sectores el cliente paga al laboratorio que lo evalúa. Eso permite que el sistema funcione, pero crea una tensión evidente. Se discuten salvaguardas como la rotación, la separación entre asesoría y evaluación y la supervisión por el organismo de acreditación. No hay una respuesta única.

**¿Certificación a cierto momento o vigilancia continua?** Un certificado de un día no dice qué ocurre al día siguiente. Algunos enfoques añaden controles continuos, registros y revisiones periódicas. Otros prefieren certificar procesos más que versiones. Las dos opciones tienen costes y huecos.

**Pruebas estadísticas y seguridad.** Las baterías estadísticas son útiles para detectar defectos groseros, pero no prueban que un generador resista a un adversario. Dónde termina la evaluación estadística y empieza la evaluación de diseño es un asunto en discusión técnica.

**Estándares privados frente a públicos.** Cuando un laboratorio publica estándares y también evalúa, hay ventajas de coherencia y riesgos de conflicto. Los reguladores adoptan soluciones distintas.

**Armonización internacional.** Un producto que se vende en varias jurisdicciones puede necesitar varias evaluaciones. Se debate cuánto se pueden reconocer mutuamente los resultados. Aquí no se afirma qué reconoce cada país; hay que consultar a cada regulador.

**Transparencia de los informes.** Publicar el informe completo ayuda a quien quiere comprobarlo, pero puede exponer detalles sensibles de seguridad. Cuánto publicar es un equilibrio, no una regla.

**Límites de este bloque.** No ofrece asesoría jurídica ni regulatoria. No describe técnicas ofensivas. No predice generadores ajenos. No asume que una tasa, una norma o una cobertura valga en todas partes. Lo que no se ha consultado en la fuente oficial se rotula «consulta en línea no verificada».

## Cómo estudiar el bloque

Una ruta sencilla. Empieza por la segunda figura y reconstruye la cadena de seis paradas con tus palabras, sin mirarla. Después lee las diez clases del núcleo en orden y, en cada una, escribe una frase que empiece por «Esto no demuestra que…». Es un buen ejercicio para interiorizar los límites.

Pasa luego a la fase dos. Aquí conviene estudiar por parejas: C21 con C33, C28 con C29, C27 con C26, C31 con C32, C34 con C25. En cada pareja, busca qué idea nueva añade la segunda sobre la primera.

Practica con los ejemplos. Rehace los cálculos del ejemplo 1 con otros números: cambia el porcentaje de defectuosos y el tamaño de la muestra, y mira cuánto cambia la probabilidad de detección. Rehace el ejemplo 2 con 100 y 3.000 pruebas. Cambia la semilla del ejemplo 3 y observa cómo varía el estadístico. No hace falta más que Python estándar.

Entrena la lectura crítica con frases reales de folletos o de páginas web de cualquier producto. Para cada frase, pregunta alcance, versión, documento, emisor y resultado. Si falta alguno, anótalo. Con diez frases verás un patrón.

Para repasar, usa la [autoevaluación del bloque](AUTOEVALUACION.md). Responde primero por tu cuenta y solo después lee la respuesta. Si fallas una pregunta, vuelve a la sección que la trata y reescribe la idea con un ejemplo propio.

Por último, un consejo de ritmo. Es un bloque de ideas más que de cuentas, y se aprende mejor en sesiones cortas con relectura que en una sola maratón. Y recuerda siempre la regla de oro: cuando una frase suene muy segura, pregunta qué evidencia la sostiene.

## Para dar el bloque por cerrado

Puedes considerar el bloque cerrado cuando cumplas estas condiciones.

- Sabes explicar, sin mirar, qué distingue una norma, una auditoría y un certificado, y pones un ejemplo de cada uno.
- Dado un certificado ficticio, localizas alcance, versión, emisor, fecha y condiciones, y dices qué no cubre.
- Calculas a mano o con Python la probabilidad de detectar un defecto con una muestra, y la cota tras cero fallos con la regla del tres.
- Interpretas una prueba de chi cuadrado sencilla y explicas por qué el umbral se fija antes.
- Redactas una no conformidad con sus cuatro partes y propones cómo verificar su corrección.
- Reescribes una frase publicitaria exagerada en una versión comprobable.
- Respondes bien al menos ocho de las diez preguntas de la autoevaluación y sabes explicar tus errores.
- Reconoces que las clases del bloque son fichas por desarrollar, que solo B01-C01, C03, C05, C07 y C09 lo están, y que nada de este texto sustituye la lectura de los documentos vigentes ni la revisión humana independiente.

## Referencias

- UK Gambling Commission, normas técnicas para el juego a distancia (Remote Gambling and Software Technical Standards): documento regulador real cuyo texto y edición vigentes deben leerse en la fuente oficial. Consulta en línea no verificada.
- NIST, serie de publicaciones especiales sobre generación de bits aleatorios (SP 800-90) y batería estadística para generadores (SP 800-22): referencias reales sobre generación y prueba de aleatoriedad. Consulta en línea no verificada de la edición vigente.
- ISO/IEC 17025, requisitos generales para la competencia de los laboratorios de ensayo y calibración, e ISO/IEC 27001, sistemas de gestión de la seguridad de la información: normas reales usadas como referencia. Consulta en línea no verificada de la edición vigente.
- Gaming Laboratories International (GLI), estándares publicados por la propia entidad: deben consultarse en el sitio oficial, porque sus códigos y ediciones cambian. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B94 Integridad y antifraude](../B94/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B96 Derecho comparado →](../B96/README.md)**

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
