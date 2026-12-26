<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 69 — Diseño digital responsable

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

**[← B68 Psicometría](../B68/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B70 Impacto social y salud →](../B70/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 69 — Diseño digital responsable](../../assets/diagramas/bloques/B69.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Cada pantalla que usamos toma decisiones por nosotros, aunque no lo notemos. Decide qué botón es grande y cuál es pequeño. Decide qué información aparece arriba y cuál queda escondida tres menús más abajo. Decide si salir de un servicio cuesta un clic o diez. Este bloque estudia esas decisiones de diseño con una pregunta de fondo: ¿la interfaz respeta la capacidad de la persona para decidir por sí misma, o la empuja contra su propio interés?

Conviene aclarar desde el principio qué tipo de bloque es. Es un bloque de **evaluación y protección**. Aprendemos a mirar una interfaz, a reconocer cuándo dificulta una decisión libre, a medir si la gente entiende lo que ve y a documentar por qué se tomó cada decisión. No aprendemos a construir mecanismos que expriman la atención o el dinero de nadie. Esa frontera es la razón de ser del bloque, y la justificación del temario lo dice con claridad: evaluar interfaces desde la autonomía y la protección, no diseñar mecanismos de explotación conductual.

El tema encaja en un programa sobre azar e incertidumbre por una razón sencilla. Muchos servicios digitales, desde juegos y sorteos hasta aplicaciones de inversión o de compras, presentan riesgos, probabilidades y costos. Lo que la persona entiende de esos números depende de cómo se le muestran. Una misma probabilidad puede escribirse de forma que se comprenda o de forma que se pase por alto. El bloque enseña a reconocer la diferencia y a comprobarla con datos, no con intuiciones.

El recorrido tiene dos mitades. La primera, de núcleo conceptual, presenta diez ideas: los patrones oscuros, la accesibilidad, la información de riesgo, los límites voluntarios, las pausas, la autoexclusión, las notificaciones, el diseño inclusivo, las pruebas con personas usuarias y la evaluación de daño. La segunda, de profundización y transferencia, retoma esas ideas con más detalle y las lleva a situaciones nuevas: una taxonomía completa de patrones, la presentación honesta de costos y probabilidades, la verificación de la autoexclusión, la accesibilidad cognitiva, la fricción que protege, el consentimiento en las notificaciones, la ética de los experimentos A/B, el sesgo de interfaz, la protección de menores, la auditoría de publicidad, las pruebas de comprensión y la documentación de decisiones.

Esto es una guía de estudio. No sustituye a las clases, pero explica con calma lo que se estudia en ellas, cómo se conecta y qué se espera que domines al final. Puedes leerla de principio a fin o volver a una sección concreta. Cuando una idea necesite números, usaremos cifras ficticias pero comprobadas con código, nunca datos inventados presentados como reales.

Una advertencia honesta sobre el estado del trabajo. El temario de las veintitrés clases está revisado, pero las clases de este bloque son todavía fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Por eso nada de lo que sigue debe leerse como una clase terminada ni como una revisión hecha por una persona ajena al proyecto.

También conviene decir qué no encontrarás aquí. No hay recetas para retener a la gente, para que gaste más o para que vuelva a toda hora. No hay técnicas de persuasión ni de perfilamiento de personas. Cuando se mencionan prácticas dañinas, es para que puedas reconocerlas, nombrarlas y evaluarlas. Todos los casos y cifras de este documento son ficticios o didácticos, y ningún dato personal, credencial ni conexión con un operador real interviene en el material.

## Por qué está en ese lugar de la ruta

El bloque tiene tres prerrequisitos de bloque: [B66](../B66/README.md) (Psicología del azar), [B67](../B67/README.md) (Economía conductual) y [B75](../B75/README.md) (Interfaces educativas). Cada uno aporta una pieza distinta, y conviene saber cuál para no llegar con huecos.

De [B66](../B66/README.md) viene la comprensión de cómo las personas perciben el azar. Allí se estudian las intuiciones erróneas sobre la probabilidad, como creer que una racha «debe» compensarse o que un casi acierto está más cerca de ganar que un fallo claro. Sin ese conocimiento, resulta difícil entender por qué una interfaz que presenta resultados de cierta manera puede distorsionar la percepción del riesgo. Aquí lo usamos del lado de la protección: si sabemos qué errores son frecuentes, podemos diseñar pantallas que no los alimenten y pruebas que los detecten.

De [B67](../B67/README.md) viene la economía conductual. Ese bloque explica que las decisiones humanas se apartan de la elección perfectamente racional de forma sistemática y predecible: pesan los valores por defecto, pesa el modo en que se enmarca una opción, pesa el esfuerzo de actuar. Esas mismas regularidades pueden usarse a favor de la persona o en su contra. B69 toma la postura de que el diseño responsable las usa, si acaso, para proteger, y las vigila cuando se emplean para lo contrario.

De [B75](../B75/README.md) viene el diseño de interfaces educativas. Puede sorprender que un bloque con número 75 sea prerrequisito de uno con número 69. La numeración del programa no siempre coincide con el orden de estudio, y la ruta lo resuelve con los prerrequisitos declarados, no con el número. Esa dependencia tiene sentido: para evaluar si una pantalla comunica bien, hace falta saber qué hace que una pantalla enseñe bien, cómo se explica una probabilidad, cómo se ordena una idea compleja y cómo se comprueba que alguien entendió.

Piensa en un laboratorio de seguridad de alimentos. Un inspector necesita saber qué es una dieta (B66), cómo come la gente de verdad (B67) y cómo se redacta bien una etiqueta (B75). Solo entonces puede inspeccionar con criterio. B69 es la inspección de las interfaces: se apoya en esas tres bases. La analogía tiene un límite: un alimento se analiza en un laboratorio con instrumentos, y una interfaz se evalúa con personas, cuyo comportamiento cambia con el contexto.

Hay también una razón de método. Este bloque usa números, pero con una función muy concreta: medir cuánto entiende la gente, cuánto hay de incertidumbre en esa medida y si un cambio de diseño causó un daño. Eso supone nociones básicas de proporciones, de muestras y de intervalos, que el programa ha ido construyendo antes. Ningún concepto estadístico nuevo se introduce sin explicarlo en el texto, pero ayuda llegar con la idea de que una proporción observada en pocas personas es una estimación y no una verdad.

Por último, el bloque cierra una etapa del programa: la que mira el comportamiento humano frente al azar. Los bloques siguientes, como [B70](../B70/README.md) (Impacto social y salud), amplían la mirada hacia el efecto colectivo. B69 es el punto donde lo aprendido sobre la mente se convierte en criterios concretos para revisar productos reales.

## Antes de empezar

No necesitas conocimientos de programación ni de diseño gráfico. Necesitas haber leído los bloques que se enumeraron arriba, o al menos recordar sus ideas centrales, y tener cierta comodidad con proporciones y porcentajes. Si una fracción como 31 sobre 40 te resulta natural, estás en condiciones de empezar.

Tres hábitos te servirán durante todo el bloque. El primero es mirar cada pantalla con dos preguntas: qué quiere que haga y qué me cuesta hacer otra cosa. El segundo es separar lo que una interfaz dice de lo que la persona entiende, porque no son lo mismo. El tercero es no confiar en una cifra suelta: pregúntate siempre sobre cuántas personas se midió y cuánto podría variar el resultado.

Una nota sobre la ética de trabajo. Cuando evalúes interfaces reales, hazlo con material público y con tu propio criterio, sin recoger datos de personas. En este bloque no hace falta acceder a cuentas ni a servicios de nadie. Los ejemplos son pantallas imaginarias descritas con palabras, y las pruebas con personas, cuando se mencionan, son diseños de estudio que debes entender, no instrucciones para recopilar información sensible.

Una nota sobre el código. Usamos Python solo como cuaderno de comprobación, con fragmentos cortos que reproducen los cálculos de los ejemplos. Hacen falta tres cosas: aritmética básica, raíces cuadradas y el módulo estándar de matemáticas. No se importa nada exótico. Si no programas, puedes seguir el razonamiento sin ejecutar nada, porque cada resultado se explica en palabras.

Una nota sobre el lenguaje. En español la coma separa la parte entera de la decimal, y así la escribimos en el texto. Dentro del código se usa el punto. Los términos técnicos en inglés aparecen entre paréntesis la primera vez, y el glosario bilingüe del final los reúne.

Por último, una cuestión de actitud. Este tema despierta opiniones fuertes, y a veces se discute con más enfado que datos. Aquí buscamos lo contrario: describir con precisión, distinguir lo que la evidencia respalda de lo que solo es plausible, y reconocer que muchas preguntas siguen abiertas. Decir «no lo sabemos con certeza» será una frase frecuente, y no es una debilidad. Es honestidad con quien lee.

## Mapa del bloque

El bloque tiene veintitrés clases en dos fases. La primera, llamada núcleo conceptual, reúne diez clases con las ideas básicas: patrones oscuros, accesibilidad, información de riesgo, límites voluntarios, pausas, autoexclusión, notificaciones, diseño inclusivo, pruebas con personas usuarias y evaluación de daño. La segunda, profundización y transferencia, reúne trece clases que afinan esas ideas y las aplican a casos nuevos.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas se leen como «ayuda a entender a». Fíjate en que casi todo desemboca en la documentación, porque el objetivo último es poder justificar con evidencia cada decisión.

```mermaid
flowchart TD
  PO[Patrones oscuros] --> TX[Taxonomía de patrones]
  AC[Accesibilidad] --> AG[Accesibilidad cognitiva]
  AC --> DI[Diseño inclusivo]
  IR[Información de riesgo] --> CP[Costos y probabilidades claros]
  CP --> PC[Pruebas de comprensión]
  LV[Límites voluntarios] --> DL[Diseño de límites y pausas]
  PA[Pausas] --> DL
  DL --> FP[Fricción protectora]
  AE[Autoexclusión] --> AV[Verificación de autoexclusión]
  NO[Notificaciones] --> NC[Notificaciones y consentimiento]
  DI --> MN[Protección de menores]
  UX[Pruebas UX] --> PC
  UX --> AB[Evaluación ética de A/B]
  AB --> SI[Sesgo de interfaz]
  TX --> AU[Auditoría de publicidad]
  EV[Evaluación de daño] --> AB
  PC --> DO[Documentación de decisiones]
  AV --> DO
  FP --> DO
  NC --> DO
  SI --> DO
  MN --> DO
  AU --> DO
```

La primera figura es una anatomía de pantalla. Representa una pantalla ficticia con cinco elementos que se auditan una y otra vez a lo largo del bloque: la información de costo y riesgo, el límite voluntario, la pausa, la salida y los avisos con consentimiento. A la derecha de cada elemento aparece la pregunta que hace una persona que audita. Lo importante de la figura es que las cinco preguntas tienen la misma forma: comparan el esfuerzo de hacer algo que protege con el esfuerzo de hacer algo que no protege.

![Anatomía de una pantalla ficticia con cinco elementos que se auditan: costo y riesgo, límite, pausa, salida y avisos](../../assets/diagrams/B69/01-pantalla-responsable.svg)

La segunda figura trata de la medición. Muestra tres resultados ficticios con su intervalo de incertidumbre: dos pruebas de comprensión, una con 40 personas y otra con 200, y una verificación de autoexclusión con 40 intentos. La línea discontinua marca un umbral fijado antes de mirar los datos. La lección visual es que dos mediciones con la misma proporción observada, 0,775, pueden decir cosas muy distintas según cuántas personas se midieron. Con 40 el intervalo cruza el umbral, con 200 queda casi entero por debajo. Volveremos sobre esto en los ejemplos guiados.

![Intervalos de confianza de tres mediciones ficticias frente a un umbral fijado de antemano](../../assets/diagrams/B69/02-incertidumbre-de-la-medicion.svg)

Fíjate en un detalle de numeración. Las clases del núcleo avanzan de dos en dos (C01, C03, y así hasta C19), mientras que las de profundización avanzan de uno en uno (C21 a C33). Es una huella de la numeración heredada del programa. No indica dificultad: lo que manda es la secuencia de estudio, que es la que sigue la tabla de clases.

## Las clases

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B69-C01 — Patrones oscuros](B69-C01.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C03 — Accesibilidad](B69-C03.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C05 — Información de riesgo](B69-C05.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C07 — Límites voluntarios](B69-C07.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C09 — Pausas](B69-C09.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C11 — Autoexclusión](B69-C11.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C13 — Notificaciones](B69-C13.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C15 — Diseño inclusivo](B69-C15.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C17 — Pruebas UX](B69-C17.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C19 — Evaluación de daño](B69-C19.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C21 — Patrones oscuros y taxonomía](B69-C21.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C22 — Información clara de costos y probabilidades](B69-C22.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C23 — Diseño de límites y pausas](B69-C23.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C24 — Autoexclusión y su verificación](B69-C24.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C25 — Accesibilidad cognitiva](B69-C25.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C26 — Fricción protectora](B69-C26.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C27 — Notificaciones y consentimiento](B69-C27.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C28 — Evaluación ética de A/B](B69-C28.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C29 — Detección de sesgo de interfaz](B69-C29.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C30 — Protección de menores](B69-C30.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C31 — Auditoría de publicidad](B69-C31.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C32 — Pruebas de comprensión](B69-C32.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
| [B69-C33 — Documentación de decisiones de diseño](B69-C33.md) | 📝 ficha (por desarrollar) | B66, B67, B75 |
<!-- clases:fin -->

## Clase por clase

Aquí se describe qué se estudia en cada clase. Cada descripción responde a la misma lista de cuestiones: qué pregunta atiende la clase, cuál es su idea central, un ejemplo breve, qué suele costar y con qué otras clases se enlaza. Todas las clases de este bloque son fichas por desarrollar. El temario está revisado, pero su redacción completa está pendiente y ninguna cuenta aún con revisión humana independiente.

### B69-C01 — Patrones oscuros

Esta clase pregunta cómo reconocer un diseño que empuja a la persona a decidir contra su propio interés. Un patrón oscuro (en inglés, *dark pattern*) es un recurso de interfaz que aprovecha la prisa, la costumbre o la confusión para obtener una decisión que la persona no habría tomado con información clara y calma. La idea central es que el problema no está en un elemento aislado sino en una asimetría: lo que le conviene al servicio es fácil, y lo que le conviene a la persona es difícil.

Un ejemplo breve: una ventana pide aceptar condiciones. El botón de aceptar es grande y llamativo, y la opción de rechazar es un enlace pequeño y gris que cuesta encontrar. Ninguno de los dos elementos es ilegal por sí mismo, pero juntos crean un camino fácil y otro difícil.

Lo que más cuesta es separar el diseño persuasivo legítimo, como destacar el botón principal de una tarea, del diseño que engaña o que obstruye. La frontera depende del contexto y del efecto sobre la decisión. La clase se conecta con Taxonomía de patrones, que los ordena en familias, y con Auditoría de publicidad, que aplica el mismo ojo crítico a los anuncios.

### B69-C03 — Accesibilidad

La pregunta de la clase es quién se queda fuera cuando una pantalla se diseña pensando en un único tipo de persona. Accesibilidad significa que personas con distintas capacidades puedan percibir, entender, operar y usar un servicio. Incluye la visión, la audición, el movimiento y la cognición. Su idea central es que las barreras están en el diseño, no en la persona.

Un ejemplo concreto es el contraste del texto. Un gris claro sobre fondo blanco puede parecer elegante y, sin embargo, ser ilegible para alguien con baja visión o para cualquiera bajo el sol. Las pautas de accesibilidad web fijan umbrales numéricos de contraste que se pueden medir, y en los ejemplos guiados calcularemos uno.

Lo que suele costar es entender que la accesibilidad no es un añadido final sino una propiedad de todo el proceso. También cuesta aceptar que cumplir una lista de verificación no garantiza que alguien pueda realmente usar el servicio. Esta clase prepara Diseño inclusivo y Accesibilidad cognitiva, y aporta el lenguaje para hablar de barreras en las auditorías.

### B69-C05 — Información de riesgo

Aquí se estudia cómo se muestran los riesgos y las probabilidades para que se entiendan. La pregunta es si una persona, tras leer la pantalla, puede decir con sus palabras cuánto podría perder y con qué frecuencia. La idea central es que el formato importa tanto como el número. Decir «probabilidad de 0,02» y decir «20 de cada 1000» son lo mismo desde el punto de vista matemático, pero se entienden de forma muy distinta.

Un ejemplo breve: en lugar de decir que un premio tiene un dos por ciento de probabilidad, se puede decir que en 1000 jugadas se esperan unas 20 con ese premio y 880 sin premio alguno. Los números absolutos con un denominador común suelen ser más fáciles de imaginar que los porcentajes sueltos.

Lo que más cuesta es resistir la tentación de destacar el número favorable y esconder el desfavorable. La clase se apoya en lo visto sobre percepción del azar y se prolonga en Costos y probabilidades claros y en Pruebas de comprensión, que comprueban si el formato elegido funciona.

### B69-C07 — Límites voluntarios

La clase atiende una pregunta práctica: ¿cómo puede una persona fijar de antemano cuánto tiempo o dinero está dispuesta a dedicar, y cómo ayuda la interfaz a respetarlo? Un límite voluntario es un tope que la persona elige ella misma, por ejemplo un máximo diario. La idea central es que el límite sirve a la autonomía: la persona decide en un momento de calma y la interfaz la ayuda a cumplir cuando la calma falta.

Un ejemplo breve: un usuario fija un tope diario de 20 unidades. Cuando lo alcanza, el servicio lo informa y no permite seguir ese día. Una práctica de diseño que se discute con frecuencia es que bajar el límite surta efecto de inmediato, mientras que subirlo exija una espera.

Lo que cuesta es distinguir un límite genuinamente voluntario de uno que el servicio coloca por defecto en un valor muy alto, que de poco sirve. La evidencia sobre su eficacia es mixta y debe consultarse en fuentes primarias. La clase conduce a Diseño de límites y pausas y se apoya en lo que B67 dice sobre valores por defecto.

### B69-C09 — Pausas

La pregunta es qué pasa cuando una interfaz invita a detenerse un momento. Una pausa es una interrupción breve o un descanso, ofrecido o impuesto con claridad, que permite a la persona reconsiderar si quiere seguir. La idea central es que una pausa solo protege si no se siente como un castigo ni como un trámite que se descarta sin leer.

Un ejemplo breve: tras 45 minutos de uso, aparece un mensaje que pregunta si se quiere descansar, con dos botones del mismo tamaño y peso visual: seguir o hacer una pausa de 24 horas. El diseño cuida que ninguna opción parezca la «correcta» a primera vista.

Lo que cuesta es comprobar si las pausas realmente cambian el comportamiento. La evidencia disponible es variada y depende del contexto, así que esta clase insiste en medir en vez de suponer. Se enlaza con Límites voluntarios, con Fricción protectora y con Pruebas UX, porque una pausa mal diseñada acaba siendo un aviso que todos cierran sin leer.

### B69-C11 — Autoexclusión

Esta clase responde a una pregunta seria: cómo puede una persona pedir que se le impida el acceso a un servicio durante un tiempo, y cómo se garantiza que esa petición funcione. La autoexclusión es una herramienta por la cual la persona se bloquea a sí misma, por un plazo o de forma indefinida. La idea central es que su valor depende de que sea fácil de pedir y difícil de burlar por accidente.

Un ejemplo breve: una persona pide una exclusión de seis meses. La interfaz debe confirmar el alcance, la fecha de fin y qué ocurre con los avisos. Si al día siguiente le llega un mensaje promocional, la herramienta falló, aunque el bloqueo de acceso funcione.

Lo que más cuesta es pensar en todos los caminos por los que la exclusión puede filtrarse: otras cuentas, otros dispositivos, mensajes ya programados. La clase prepara Autoexclusión y su verificación, y se vincula con Notificaciones y Protección de menores, donde también importa que el sistema recuerde una decisión.

### B69-C13 — Notificaciones

La pregunta es qué hace una notificación y a quién sirve. Una notificación es un aviso que el servicio envía a la persona sin que ella lo haya pedido en ese momento. La idea central es que su valor se mide por la utilidad que tiene para quien la recibe, no por la frecuencia con la que logra que abra la aplicación.

Un ejemplo breve: un recordatorio de que se alcanzó el límite del día es una notificación al servicio de la persona. Un mensaje que anuncia «te estás perdiendo algo» a medianoche no lo es, y tiende a funcionar como un anzuelo.

Lo que cuesta es distinguir información necesaria de insistencia. Se necesita también un criterio sobre horarios, frecuencia y canales. La clase conduce a Notificaciones y consentimiento, que añade la noción de permiso explícito, y se conecta con Autoexclusión, porque ningún aviso debería llegar a quien pidió quedar fuera.

### B69-C15 — Diseño inclusivo

Aquí se pregunta cómo diseñar para la diversidad real de personas, no para un usuario promedio imaginario. El diseño inclusivo considera desde el inicio diferencias de edad, idioma, capacidades, nivel de lectura, conexión a internet y contexto de uso. Su idea central es que lo que resuelve una barrera para unas personas suele mejorar la experiencia de todas.

Un ejemplo breve: los subtítulos ayudan a quien no oye, y también a quien mira un video en un autobús sin auriculares. Un lenguaje claro ayuda a quien lee con dificultad y a quien está cansado o con prisa.

Lo que cuesta es pasar de las buenas intenciones a decisiones concretas, y aceptar que a veces los intereses de grupos distintos chocan. La clase se apoya en Accesibilidad, se prolonga en Accesibilidad cognitiva y Protección de menores, y aporta la visión de conjunto para las pruebas con personas usuarias.

### B69-C17 — Pruebas UX

La pregunta de esta clase es cómo saber si una pantalla funciona sin conformarse con la opinión del equipo que la hizo. Una prueba de experiencia de usuario (en inglés, *UX testing*) observa a personas reales realizando tareas y registra dónde se atascan, qué malinterpretan y qué evitan. Su idea central es que el diseñador no es la persona usuaria y no puede ver sus propios puntos ciegos.

Un ejemplo breve: se pide a cinco personas que fijen un límite diario y se observa cuántas lo logran sin ayuda y cuánto tardan. Si tres de las cinco no encuentran la opción, el problema es del diseño, no de ellas.

Lo que cuesta es interpretar muestras pequeñas con honestidad: cinco personas sirven para descubrir problemas, no para estimar porcentajes. La clase se vincula con Pruebas de comprensión, que cuantifica, con Evaluación ética de A/B, y con Diseño inclusivo, que decide a quién incluir.

### B69-C19 — Evaluación de daño

La pregunta es cómo decidir si un diseño causa daño y de qué tamaño. Evaluar el daño es definir qué se considera un perjuicio, a quién afecta, con qué frecuencia y con qué gravedad. Su idea central es que el daño debe definirse antes de medirlo, y que el promedio puede esconder a las personas más afectadas.

Un ejemplo breve: una función hace que el tiempo medio de uso suba un cinco por ciento. Ese promedio puede deberse a que muchas personas usan un poco más, o a que unas pocas usan muchísimo más. Las dos situaciones tienen implicaciones éticas muy distintas.

Lo que cuesta es pasar de una impresión de «esto se siente mal» a indicadores observables, sin perder de vista lo que los indicadores no capturan. La clase alimenta Evaluación ética de A/B y Detección de sesgo de interfaz, y es la base de la documentación final.

### B69-C21 — Patrones oscuros y taxonomía

Esta clase vuelve sobre los patrones oscuros para ordenarlos. La pregunta es cómo clasificar de forma útil los distintos recursos engañosos u obstructivos. Una taxonomía es un sistema de clases con nombres y criterios claros, y su idea central es que nombrar bien permite detectar, comparar y discutir con precisión.

Un ejemplo breve: separar los patrones por el mecanismo que explotan, como la obstrucción de la salida, la presión de la prisa o la información escondida, ayuda a ver que cosas aparentemente distintas se parecen. Existen taxonomías publicadas por investigadores y por organismos reguladores, y sus detalles deben verificarse en las fuentes primarias.

Lo que cuesta es que las categorías se solapan y que un mismo elemento puede encajar en varias. La clase se apoya en Patrones oscuros y alimenta Auditoría de publicidad y Detección de sesgo de interfaz, que usan la taxonomía como lista de revisión.

### B69-C22 — Información clara de costos y probabilidades

La clase pregunta cuándo un costo o una probabilidad está realmente claro para quien lo lee. Información clara significa que la persona puede decir, sin hacer cuentas complicadas, cuánto pagará y qué puede esperar. Su idea central es que mostrar un dato no equivale a comunicarlo: debe estar visible, comprensible y comparable.

Un ejemplo breve: un servicio cobra una comisión por operación y otra mensual. Mostrar ambas por separado en letra pequeña es distinto de mostrar el costo total estimado para un uso típico, con la hipótesis de uso a la vista. Ese cálculo se puede reproducir y comprobar.

Lo que cuesta es decidir qué uso «típico» usar sin sesgarlo, y cómo presentar un rango en lugar de una cifra única. La clase profundiza Información de riesgo, se une a Pruebas de comprensión para comprobar el efecto y a Auditoría de publicidad, donde los costos aparecen en los anuncios.

### B69-C23 — Diseño de límites y pausas

Esta clase junta dos herramientas vistas por separado y pregunta cómo combinarlas bien. Diseñar límites y pausas es decidir valores iniciales, plazos, avisos, formas de cambiar un tope y mensajes, con la autonomía de la persona como criterio. La idea central es que cada detalle cuenta: quién fija el valor, cuándo se puede cambiar y qué dice el mensaje.

Un ejemplo breve: un límite que se puede subir con dos clics y sin espera protege poco, y uno que no se puede cambiar nunca puede resultar rígido y generar abandono del servicio. La mayoría de propuestas buscan un equilibrio, y cuál es el mejor depende de evidencia que debe consultarse.

Lo que cuesta es evaluar sin caer en el paternalismo ni en la indiferencia. La clase se apoya en Límites voluntarios y Pausas y conduce a Fricción protectora, donde se discute el esfuerzo que se pide a propósito.

### B69-C24 — Autoexclusión y su verificación

La pregunta es cómo comprobar que la autoexclusión realmente funciona. Verificar es diseñar pruebas que intenten saltarse la exclusión de forma legítima y controlada, por ejemplo sobre un sistema de prueba, y medir cuántas veces falla. Su idea central es que una herramienta de protección sin verificación es una promesa sin garantía.

Un ejemplo breve: en una prueba ficticia se simulan 40 intentos de reingreso y 3 tienen éxito. La proporción observada es 0,075, pero con tan pocas pruebas el intervalo de incertidumbre es amplio, y en los ejemplos guiados lo calcularemos. Esto solo se hace sobre sistemas propios o de prueba, nunca sobre servicios ajenos.

Lo que cuesta es aceptar que cero fallos observados no significan cero fallos reales. La clase se apoya en Autoexclusión y en Notificaciones y consentimiento, y desemboca en la documentación de decisiones.

### B69-C25 — Accesibilidad cognitiva

La clase pregunta qué hace que una pantalla sea difícil de entender, más allá de lo sensorial. Accesibilidad cognitiva es el conjunto de decisiones que reducen el esfuerzo mental de leer, recordar y decidir. Su idea central es que la claridad se diseña: frases cortas, un solo asunto por pantalla, términos consistentes y tiempo suficiente.

Un ejemplo breve: una condición de contrato escrita en una sola oración de cien palabras con tres negaciones es inaccesible aunque tenga buen contraste. Reescrita en tres frases cortas y con un ejemplo, puede entenderla casi cualquier persona.

Lo que cuesta es que la claridad se confunde con simplificar demasiado y omitir lo importante. La clase se apoya en Accesibilidad y Diseño inclusivo, y prepara Pruebas de comprensión, que miden con personas reales si lo escrito se entiende.

### B69-C26 — Fricción protectora

Esta clase estudia un concepto contraintuitivo: a veces un poco de esfuerzo extra ayuda. La fricción protectora es un paso deliberado que hace más lenta una acción de alto riesgo o difícil de deshacer, por ejemplo una confirmación con un resumen claro antes de un gasto elevado. Su idea central es que la fricción es protectora cuando sirve a la persona y es un patrón oscuro cuando sirve al servicio.

Un ejemplo breve: pedir confirmación para aumentar un límite protege. Hacer que cancelar una suscripción exija llamar por teléfono en horario de oficina obstruye. Ambos añaden esfuerzo, pero con propósitos opuestos.

Lo que cuesta es trazar la línea y comprobar con datos que la fricción realmente ayuda. La clase une Límites y pausas con Patrones oscuros, y obliga a aplicar el criterio de simetría de esfuerzo entre entrar y salir.

### B69-C27 — Notificaciones y consentimiento

La pregunta es qué significa que una persona haya consentido recibir avisos. Un consentimiento válido es libre, específico, informado y revocable: la persona sabe qué recibirá, puede elegir por tipo, y puede retirar el permiso con el mismo esfuerzo con que lo dio. Su idea central es que un «aceptar todo» no es un consentimiento significativo.

Un ejemplo breve: ofrecer interruptores separados para avisos de seguridad, de novedades y de promociones, todos desactivados por defecto salvo los imprescindibles, respeta el consentimiento. Una casilla premarcada y escondida no lo hace.

Lo que cuesta es que las normas sobre consentimiento varían según jurisdicción y época, y aquí solo explicamos principios, no obligaciones legales concretas. La clase se apoya en Notificaciones y Autoexclusión, y se prolonga en Protección de menores.

### B69-C28 — Evaluación ética de A/B

La clase pregunta cuándo es aceptable comparar dos versiones de una pantalla con personas reales. Un experimento A/B asigna al azar a las personas a una de dos versiones y compara resultados. Su idea central es que el método es neutro, pero su uso exige un examen ético: qué se mide, qué daño podría causar una de las versiones y cuándo hay que detener el experimento.

Un ejemplo breve: probar si un texto más claro mejora la comprensión es aceptable. Probar qué versión retiene más tiempo a la gente sin preguntar por el efecto en su bienestar plantea dudas serias. Antes de empezar se fija un criterio de parada por daño, y el cálculo del tamaño de muestra se verá en los ejemplos.

Lo que cuesta es que el experimento A/B parece inocuo por ser común. La clase se apoya en Evaluación de daño y Pruebas UX, y se enlaza con Detección de sesgo de interfaz.

### B69-C29 — Detección de sesgo de interfaz

La pregunta es cómo descubrir que una interfaz trata de forma desigual a grupos de personas sin que nadie lo haya querido. Sesgo de interfaz es una diferencia sistemática en la experiencia o en los resultados según características como la edad, el idioma o la discapacidad. La idea central es que el sesgo se detecta comparando resultados por grupo, no revisando intenciones.

Un ejemplo breve: si un formulario de autoexclusión se completa con éxito en el 90 % de los intentos en un idioma y en el 60 % en otro, hay una brecha que investigar, sin saber todavía su causa. Medir siempre implica el cuidado de no recoger más datos personales de los estrictamente necesarios.

Lo que cuesta es que los grupos pequeños dan estimaciones muy inciertas, y que revisar por grupos sin precaución puede producir falsas alarmas. La clase se apoya en Diseño inclusivo y Evaluación de daño, y aporta material a la documentación.

### B69-C30 — Protección de menores

Esta clase pregunta cómo se protege a niñas, niños y adolescentes en entornos digitales. La protección de menores comprende decisiones de diseño, como no dirigir ciertas funciones a quien no puede consentir, y cuestiones de verificación de edad, que tienen sus propios riesgos para la privacidad. Su idea central es que lo que es aceptable para una persona adulta puede no serlo para un menor.

Un ejemplo breve: un servicio de azar no debe resultar atractivo ni accesible para menores, y la forma de comprobar la edad debe equilibrar eficacia y protección de datos. Qué edad mínima corresponde, y qué exige la ley, depende de la jurisdicción y debe verificarse en el texto vigente.

Lo que cuesta es que no existe una solución técnica perfecta y todas implican compromisos. La clase se apoya en Diseño inclusivo, Notificaciones y consentimiento, y se enlaza con Auditoría de publicidad.

### B69-C31 — Auditoría de publicidad

La pregunta es cómo revisar un anuncio con criterio sistemático. Una auditoría de publicidad examina mensajes, imágenes, destinatarios y condiciones para detectar engaño, omisiones y dirigirse a quien no corresponde. Su idea central es aplicar una lista de revisión derivada de la taxonomía de patrones, con criterios escritos antes de mirar.

Un ejemplo breve: un anuncio destaca un premio máximo y apenas menciona que la probabilidad de obtenerlo es mínima. La auditoría anota qué se dice, qué se omite y a quién se dirige, y juzga la claridad con las mismas preguntas para todos los anuncios.

Lo que cuesta es mantener un criterio consistente entre revisores, y la medida de acuerdo entre ellos se calculará en los ejemplos. La clase se apoya en Taxonomía y en Información clara, y se enlaza con Protección de menores.

### B69-C32 — Pruebas de comprensión

Esta clase pregunta cómo medir si la gente entiende lo que se le muestra. Una prueba de comprensión plantea preguntas sobre el contenido de una pantalla, por ejemplo cuánto se pagará o qué probabilidad hay, y cuenta los aciertos. Su idea central es que la comprensión se mide con personas, no se supone, y que un porcentaje de aciertos sin intervalo es una cifra incompleta.

Un ejemplo breve: 31 de 40 personas responden bien. La proporción es 0,775, pero el intervalo va de 0,62 a 0,88 aproximadamente. Con 200 personas y la misma proporción, el intervalo se estrecha a un rango de 0,71 a 0,83.

Lo que cuesta es fijar de antemano qué nivel de comprensión se considera suficiente y no decidirlo después de ver los datos. La clase une Pruebas UX, Accesibilidad cognitiva e Información clara, y desemboca en la documentación.

### B69-C33 — Documentación de decisiones de diseño

La última clase pregunta cómo dejar constancia de por qué se diseñó algo de cierta manera. Documentar una decisión de diseño es registrar el problema, las alternativas, los criterios, la evidencia consultada, el daño posible y quién revisó. Su idea central es que lo que no está escrito no se puede auditar ni corregir.

Un ejemplo breve: una ficha de decisión sobre un límite diario anota el valor por defecto elegido, el motivo, las pruebas realizadas con su incertidumbre y la fecha en que se revisará. Una persona externa puede entonces discutir con base en algo concreto.

Lo que cuesta es hacerlo de forma honesta, incluyendo lo que no se sabe y los desacuerdos. Esta clase reúne todas las demás y funciona como cierre del bloque.

## Conceptos clave paso a paso

### Autonomía frente a manipulación

La autonomía es la capacidad de decidir según los propios valores y con información suficiente. Una interfaz respeta la autonomía cuando la persona puede entender las opciones, compararlas y elegir sin que el diseño la empuje de forma oculta. La manipulación aparece cuando el diseño actúa sobre la decisión por un camino que la persona no ve y que no aceptaría si lo viera.

Una prueba útil es la de la transparencia: si el recurso funciona solo mientras la persona no lo advierte, hay motivos para sospechar. Un recordatorio claro que ayuda a cumplir un propósito sigue funcionando aunque se explique. Un contador de tiempo falso que apremia deja de funcionar en cuanto se descubre. Esta prueba no resuelve todos los casos, porque hay zonas grises, pero ordena la discusión.

Conviene no confundir persuadir con manipular. Informar bien, destacar lo importante y facilitar una tarea influyen en la decisión, y es legítimo. Lo que se examina es si esa influencia respeta la capacidad de la persona de decir que no.

### La simetría de esfuerzo

Es la idea más útil del bloque. Consiste en comparar cuánto cuesta hacer algo que beneficia al servicio con cuánto cuesta hacer lo contrario. Registrarse en dos clics y darse de baja en doce rompe la simetría. Aceptar con un botón y rechazar con tres pantallas también.

El esfuerzo se mide en pasos, en tiempo, en lectura necesaria y en visibilidad. No se trata de que todo cueste lo mismo, sino de que el esfuerzo no esté puesto a propósito contra el interés de la persona. Una excepción razonable son las acciones que conviene frenar, como un gasto alto o la subida de un límite. Allí la asimetría protege.

Para auditar, se cuentan los pasos de ambos caminos y se anota la diferencia. La cifra no decide por sí sola, pero señala dónde mirar con más cuidado.

### Información que se entiende

Una información puede estar presente y ser inútil. Para que sirva debe ser visible, legible, comprensible y comparable. Visible significa que está donde se necesita en el momento de decidir. Legible, que su tamaño y contraste lo permiten. Comprensible, que usa palabras y formatos que la persona domina. Comparable, que permite contrastar opciones con la misma unidad.

Un formato muy estudiado es el de las frecuencias naturales: decir «20 de cada 1000» en lugar de «2 %». La literatura de comunicación del riesgo sugiere que este formato facilita el razonamiento en muchos contextos, aunque su ventaja depende de la tarea y de la población, y no debe tomarse como regla universal. La conclusión prudente es medir la comprensión en vez de suponerla.

Otro punto es el denominador. Una frase como «gana la mitad de las personas» no dice nada sin precisar de cuántas y durante cuánto tiempo. Un diseño honesto da la referencia completa.

### Control con salida

Los límites, las pausas y la autoexclusión son controles que la persona activa. Un control es útil si se puede encontrar, entender, activar y también desactivar de forma razonable. Los controles que se activan pero no se pueden revisar generan desconfianza, y los que se pueden desactivar sin ninguna espera pueden no proteger cuando más falta hace.

Por eso los diseños suelen proponer asimetría deliberada y transparente: reforzar de inmediato una protección y exigir un plazo para relajarla. La persona sabe de antemano cómo funciona, y esa claridad es lo que lo separa de la obstrucción.

### Qué dice la evidencia y qué no

Gran parte de lo que se afirma sobre diseño responsable se basa en estudios de calidad desigual. Algunos son experimentos controlados, otros son encuestas, otros son opiniones de especialistas. El bloque insiste en distinguir estos niveles. Cuando una clase diga que algo «funciona», debe preguntarse en qué contexto, con qué población, medido cómo y frente a qué alternativa.

También importa la diferencia entre significativo y relevante. Un efecto pequeño puede detectarse con una muestra enorme sin que importe en la práctica, y un efecto grande puede escaparse en una muestra pequeña. Por eso se reportan intervalos y se discuten tamaños, no solo si algo «salió significativo».

### Medir con incertidumbre

Cuando se mide la comprensión de 40 personas, la proporción de aciertos es una estimación de lo que ocurriría con toda la población que usará el servicio. El intervalo de confianza da un rango de valores compatibles con los datos. Para proporciones pequeñas o muestras reducidas, el intervalo de Wilson se comporta mejor que la fórmula más simple, y es el que usamos aquí.

Su idea intuitiva es sencilla: cuantas más personas, más estrecho el rango. Su error típico es leerlo como «la probabilidad de que la verdad esté dentro es del 95 %», cuando la interpretación correcta es sobre el procedimiento: repetido muchas veces, el 95 % de los intervalos construidos así contendría el valor real.

### Daño: definir antes de medir

Antes de un cambio, el equipo escribe qué consideraría daño: por ejemplo, un aumento del uso nocturno prolongado, un incremento de quejas por cobros no entendidos o una caída en el uso de las herramientas de límite. Escribirlo antes evita elegir después el indicador que mejor convenga. El daño tiene además dimensiones: cuánta gente, cuán grave, cuán reversible y a quién afecta de forma desproporcionada.

## Ejemplos guiados

Los números de estos ejemplos se comprobaron con código antes de escribirlos. Todos los datos son ficticios. Sigue cada paso con lápiz y compara al final.

### Ejemplo 1: mostrar un costo esperado como frecuencias

Un juego ficticio cuesta 1,00 por jugada. Con probabilidad 0,10 devuelve 5,00, con probabilidad 0,02 devuelve 20,00 y en el resto de los casos no devuelve nada. ¿Cuánto se espera recuperar por cada 1,00 jugado, y cómo se muestra esto de forma comprensible?

Paso 1: la devolución esperada es 0,10 por 5 más 0,02 por 20, es decir 0,50 más 0,40, que da 0,90. Por cada 1,00 jugado se esperan recuperar 0,90, y la pérdida esperada es 0,10.

Paso 2: la probabilidad de recibir algún premio en una jugada es 0,10 más 0,02, o sea 0,12.

Paso 3: en frecuencias naturales, de 1000 jugadas se esperan 100 con premio de 5, 20 con premio de 20 y 880 sin premio.

Paso 4: en 200 jugadas se espera perder 200 por 0,10, es decir 20,00 en promedio. Ese es un promedio: el resultado real de una persona variará.

Paso 5: la probabilidad de no ganar nada en 10 jugadas seguidas es 0,88 elevado a 10, aproximadamente 0,2785, o sea casi 28 de cada 100 personas pasarían diez jugadas sin ningún premio.

La pantalla honesta muestra la devolución media, el formato en 1000 jugadas y la advertencia de que el resultado individual varía. La comprobación:

```python
ev = 5*0.10 + 20*0.02
print(ev, 1-ev, 0.10+0.02, 1000*0.10, 1000*0.02, 1000*0.88, 200*(1-ev), 0.88**10)
```

### Ejemplo 2: la misma proporción con 40 y con 200 personas

Una prueba de comprensión sobre una pantalla de costos da 31 aciertos de 40 personas. La proporción es 31 entre 40, es decir 0,775. El equipo había fijado de antemano que quería comprobar que la comprensión llega al 0,80.

Con el intervalo de Wilson al 95 %, el rango compatible con los datos va de 0,625 a 0,877 aproximadamente. Como 0,80 cae dentro, no se puede afirmar ni que se alcanza ni que no se alcanza el umbral. La conclusión correcta es «necesitamos más datos o mejorar el diseño», no «casi llegamos».

Con 155 aciertos de 200 la proporción es otra vez 0,775, pero el intervalo se reduce a un rango de 0,712 a 0,827. Ahora el umbral 0,80 sigue dentro, aunque cerca del extremo alto, y la mayor parte del intervalo queda por debajo. La evidencia apunta a que no se alcanza, aunque sin certeza. Nótese cómo el tamaño de la muestra cambió la lectura sin cambiar la proporción.

```python
from math import sqrt
def wilson(k, n, z=1.96):
    p = k/n; d = 1 + z*z/n; c = p + z*z/(2*n)
    h = z*sqrt(p*(1-p)/n + z*z/(4*n*n)); return (c-h)/d, (c+h)/d
print(wilson(31, 40), wilson(155, 200))
```

### Ejemplo 3: el contraste de un texto

Las pautas de accesibilidad web piden, para texto normal, una razón de contraste de al menos 4,5 a 1 en su nivel AA. La razón se calcula con la luminancia relativa de los dos colores: (L1 más 0,05) dividido entre (L2 más 0,05), con L1 la mayor. Aquí L es una medida de cuánta luz percibida emite un color, entre 0 (negro) y 1 (blanco).

Probemos texto gris sobre fondo blanco. Con el gris #767676 la razón es 4,54, que cumple por muy poco. Con #777777, un gris apenas más claro, es 4,48 y no cumple. Con #999999 es 2,85, muy por debajo. Con #595959 es 7,0. Estas cifras muestran que a ojo la diferencia entre #767676 y #777777 es imperceptible, pero la medida cambia de lado del umbral.

Lección: un umbral numérico es una ayuda objetiva, pero cumplirlo no basta. Un texto con contraste suficiente sigue siendo difícil de leer si es diminuto o si está sobre una imagen.

```python
def lum(h):
    f = lambda c: c/12.92 if c <= .03928 else ((c+.055)/1.055)**2.4
    r, g, b = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return .2126*f(r) + .7152*f(g) + .0722*f(b)
def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la+.05)/(lb+.05)
print([round(cr(c, 'ffffff'), 2) for c in ('767676', '777777', '999999', '595959')])
```

### Ejemplo 4: tamaño de muestra para vigilar un daño en un A/B

Un equipo quiere comparar una versión nueva con la actual y vigilar un indicador de daño: la proporción de sesiones muy largas. En la versión actual es 2,0 % y le preocupa que en la nueva suba a 2,6 %. ¿Cuántas personas por grupo hacen falta para detectar ese aumento con un nivel de significación de 0,05 y una potencia de 0,80?

Se usa la fórmula habitual para comparar dos proporciones p1 y p2. Con p1 igual a 0,020 y p2 igual a 0,026, el resultado es unas 9.800 personas por grupo. Si los valores fueran 5,0 % y 6,0 %, harían falta unas 8.160 por grupo.

Dos lecciones. Primera, detectar diferencias pequeñas en indicadores poco frecuentes exige muestras grandes, así que un experimento corto con pocas personas no puede descartar un daño. Segunda, exponer a miles de personas a una versión que podría dañar plantea un problema ético, y por eso se define de antemano un criterio de parada y se monitoriza con cuidado. Esta es una simplificación didáctica: un diseño real con monitoreo secuencial requiere métodos más específicos.

```python
from math import sqrt
from statistics import NormalDist
z = NormalDist().inv_cdf
def n2(p1, p2, a=.05, pw=.8):
    pb = (p1+p2)/2
    return ((z(1-a/2)*sqrt(2*pb*(1-pb)) + z(pw)*sqrt(p1*(1-p1)+p2*(1-p2)))**2)/(p1-p2)**2
print(n2(.020, .026), n2(.05, .06))
```

### Ejemplo 5: acuerdo entre dos revisores de una auditoría

Dos personas revisan 50 pantallas ficticias y cada una anota si hay o no un patrón oscuro. Ambas dicen «sí» en 18, la primera dice «sí» y la segunda «no» en 4, la primera dice «no» y la segunda «sí» en 6, y ambas dicen «no» en 22.

Paso 1: coinciden en 18 más 22, es decir 40 de 50, un acuerdo observado de 0,80.

Paso 2: por azar se esperaría cierto acuerdo aunque cada revisor respondiera al azar según sus propias tasas. La primera dice «sí» en 22 de 50 y la segunda en 24 de 50. El acuerdo esperado por azar es (22/50)(24/50) más (28/50)(26/50), que da 0,5024.

Paso 3: el coeficiente kappa de Cohen es (0,80 menos 0,5024) dividido entre (1 menos 0,5024), que da 0,598. Es un acuerdo moderado: bastante mejor que el azar, pero lejos de perfecto. La señal práctica es que los criterios de la lista de revisión necesitan afinarse antes de confiar en los resultados.

```python
a, b, c, d = 18, 4, 6, 22; n = a+b+c+d
po = (a+d)/n; pe = ((a+b)/n)*((a+c)/n) + ((c+d)/n)*((b+d)/n)
print(po, pe, (po-pe)/(1-pe))
```

### Ejemplo 6: cero fallos no es cero riesgo

En una verificación ficticia de autoexclusión sobre un sistema de prueba se hacen 40 intentos de reingreso y 3 consiguen entrar. La proporción observada es 0,075. El intervalo de Wilson al 95 % va de 0,026 a 0,199: la tasa real de fugas podría ser de un 3 % o de casi un 20 %. Esa amplitud obliga a probar más y, sobre todo, a investigar por qué ocurrieron esas tres fugas.

Supón ahora que se arreglan las causas y en una nueva tanda de 40 intentos no hay ninguna fuga. La proporción observada es 0, pero el intervalo sigue yendo de 0 hasta aproximadamente 0,088. Es decir, con 40 intentos no se puede descartar que haya casi un 9 % de fugas. Una regla práctica conocida, la «regla de tres», dice que con cero eventos en n intentos el límite superior aproximado es 3 dividido entre n, que aquí da 0,075. Es una aproximación, y el intervalo de Wilson es algo más amplio.

```python
print(wilson(3, 40), wilson(0, 40), 3/40)
```

### Ejemplo 7: un caso de análisis de una pantalla de baja

Describamos una pantalla ficticia. Para darse de alta hacen falta dos pasos y un botón verde grande. Para darse de baja hay que entrar en «Ajustes», luego en «Cuenta», luego en «Más opciones», leer un mensaje que ofrece una ventaja si se queda, y confirmar con un enlace gris. Total: cinco pasos frente a dos.

Análisis. Primero, simetría de esfuerzo: 5 frente a 2, diferencia de 3 pasos. Segundo, visibilidad: la opción de baja está tres niveles por debajo y su control es gris y pequeño. Tercero, propósito: el paso del mensaje podría ser informativo o disuasorio, y eso depende de si ofrece información útil o solo busca retener. Cuarto, daño: quién se ve más afectado, probablemente quien tiene menos tiempo o menos práctica con las pantallas.

Conclusión provisional: hay indicios de obstrucción, y la recomendación es medir cuántas personas intentan darse de baja y cuántas lo consiguen, y simplificar el camino. La conclusión es provisional porque solo se ha analizado la pantalla, no el efecto observado en personas. Este tipo de razonamiento, ordenado en cuatro preguntas, es el que se practica en todo el bloque.

## Errores frecuentes y malentendidos

**«Si la información está en la pantalla, la persona la entendió.»** Es falso. Estar visible no equivale a ser comprendido. La comprensión se mide con personas, y la medida lleva incertidumbre.

**«Un patrón oscuro es siempre ilegal.»** No necesariamente. Algunos prácticas pueden ser lícitas en cierta jurisdicción y aun así dañar la autonomía. Otras están prohibidas o reguladas. Qué dice la ley en un lugar y fecha concretos debe verificarse en el texto vigente. Este bloque no ofrece asesoría jurídica.

**«Más fricción es siempre mejor para proteger.»** Tampoco. La fricción que sirve a la persona protege, y la que sirve al servicio obstruye. Además, demasiada fricción en una herramienta de protección puede hacer que la gente deje de usarla.

**«Más información siempre ayuda.»** Un exceso de información puede abrumar y ocultar lo importante. La clave es jerarquizar: poner primero lo que más pesa en la decisión.

**«Con cinco personas en una prueba ya tengo un porcentaje.»** Con cinco se descubren problemas, no se estiman proporciones. Un «80 % lo entiende» con cinco personas significa que cuatro lo entendieron, y el intervalo es enorme.

**«Si el promedio no empeora, no hay daño.»** El promedio puede esconder que un grupo pequeño empeora mucho. Conviene mirar la distribución y los grupos más vulnerables.

**«Decidimos el umbral después de ver los datos.»** Es una trampa. Fijar el criterio después permite ajustarlo al resultado deseado. El umbral se escribe antes.

**«El experimento A/B es neutro porque lo decide el azar.»** La asignación aleatoria es neutra, pero lo que se prueba y lo que se mide no. Debe evaluarse el posible daño de cada versión.

**«La accesibilidad es para una minoría.»** Todas las personas tenemos limitaciones temporales o situacionales: un brazo ocupado, una pantalla al sol, cansancio. Lo accesible mejora la experiencia de mucha gente.

**«Con no recoger datos sensibles, ya se evita el sesgo.»** No recoger datos protege la privacidad, pero también puede impedir ver brechas. Se necesita equilibrar ambos intereses, con medidas mínimas y justificadas.

**«La autoexclusión funciona porque existe el botón.»** Que exista no prueba que funcione. Se verifica con pruebas sobre sistemas propios, y se revisan los caminos que pueden filtrar mensajes o accesos.

**«La IA puede predecir el resultado de un sorteo o detectar con certeza a quien tiene problemas.»** No predice sorteos genuinamente aleatorios, y detectar a personas en riesgo es un problema abierto con errores en ambos sentidos. En este bloque no se perfila a nadie.

## Glosario bilingüe

- **Patrón oscuro / dark pattern, deceptive pattern**: recurso de interfaz que empuja a decidir contra el propio interés.
- **Autonomía / autonomy**: capacidad de decidir según valores propios y con información suficiente.
- **Simetría de esfuerzo / effort symmetry**: igualdad razonable entre el esfuerzo de elegir una opción y el de elegir su contraria.
- **Accesibilidad / accessibility**: propiedad de un servicio de poder ser usado por personas con distintas capacidades.
- **Accesibilidad cognitiva / cognitive accessibility**: reducción del esfuerzo mental de leer, recordar y decidir.
- **Diseño inclusivo / inclusive design**: diseño pensado desde el inicio para la diversidad de personas.
- **Razón de contraste / contrast ratio**: cociente entre las luminancias de dos colores, usado para medir legibilidad.
- **Frecuencia natural / natural frequency**: forma de expresar un riesgo como conteo de casos sobre un total, como 20 de 1000.
- **Límite voluntario / voluntary limit**: tope de tiempo o dinero que la persona fija para sí.
- **Pausa / break, cooling-off**: interrupción que permite reconsiderar.
- **Autoexclusión / self-exclusion**: herramienta por la que la persona se bloquea el acceso a un servicio.
- **Fricción protectora / protective friction**: paso deliberado que frena una acción de alto riesgo en beneficio de la persona.
- **Consentimiento / consent**: aceptación libre, específica, informada y revocable.
- **Prueba de usabilidad / usability test**: observación de personas realizando tareas.
- **Experimento A/B / A/B test**: comparación aleatorizada de dos versiones.
- **Intervalo de confianza / confidence interval**: rango de valores compatibles con los datos según un procedimiento.
- **Intervalo de Wilson / Wilson interval**: intervalo para una proporción con buen comportamiento en muestras pequeñas.
- **Kappa de Cohen / Cohen's kappa**: medida de acuerdo entre dos revisores corregida por el azar.
- **Sesgo de interfaz / interface bias**: diferencia sistemática de experiencia o resultado entre grupos.
- **Evaluación de daño / harm assessment**: definición y medición de perjuicios posibles.
- **Auditoría / audit**: revisión sistemática con criterios escritos de antemano.
- **Verificación de edad / age assurance**: procedimientos para estimar o comprobar la edad de una persona.

## Al terminar podrás

- Explicar qué es un patrón oscuro, distinguirlo del diseño persuasivo legítimo y nombrar a qué familia pertenece.
- Aplicar la simetría de esfuerzo contando los pasos de dos caminos opuestos en una pantalla.
- Calcular y leer la razón de contraste de dos colores y saber qué límite pide el nivel AA para texto normal.
- Reescribir una probabilidad como frecuencia natural y explicar por qué puede ayudar, con sus límites.
- Describir cómo debería funcionar un límite voluntario, una pausa y una autoexclusión, y qué preguntas hacer para comprobarlo.
- Calcular un intervalo de Wilson para una proporción y concluir con prudencia frente a un umbral fijado de antemano.
- Evaluar un experimento A/B con criterios éticos, incluyendo un criterio de parada y una estimación del tamaño de muestra.
- Calcular el acuerdo entre dos revisores con kappa e interpretarlo.
- Redactar una ficha de decisión de diseño que incluya alternativas, evidencia, incertidumbre y daño posible.
- Reconocer lo que el bloque no enseña: persuadir, retener o perfilar personas.

## El hilo entre las clases

Todo el bloque gira alrededor de una pregunta repetida: ¿esta pantalla ayuda a la persona a decidir bien o la empuja contra su interés? Las clases de la primera fase le dan a esa pregunta cinco ángulos. Los patrones oscuros enseñan a ver el problema. La accesibilidad y el diseño inclusivo preguntan para quién sirve la pantalla. La información de riesgo pregunta si se entiende. Los límites, las pausas y la autoexclusión preguntan qué herramientas de control tiene la persona. Las notificaciones preguntan quién decide cuándo se interrumpe. Las pruebas con personas usuarias y la evaluación de daño aportan los métodos para comprobar todo lo anterior.

La segunda fase repite esos ángulos con más rigor. La taxonomía convierte la intuición sobre patrones en una lista de revisión. La información clara de costos y las pruebas de comprensión convierten la idea de «se entiende» en una medida con incertidumbre. El diseño de límites y pausas y la fricción protectora afinan las herramientas de control y plantean cuándo el esfuerzo extra protege y cuándo obstruye. La verificación de la autoexclusión y las notificaciones con consentimiento aseguran que una decisión de la persona se respete de verdad. La ética del A/B y la detección de sesgo ponen límites a la experimentación y piden mirar a los grupos. La protección de menores y la auditoría de publicidad aplican el criterio a contextos especialmente sensibles. La documentación de decisiones cierra el círculo: lo que se decidió y por qué queda escrito para que otros lo discutan.

Fuera del bloque, el hilo conecta hacia atrás con [B66](../B66/README.md), que explica los errores de percepción que una interfaz podría alimentar o evitar, con [B67](../B67/README.md), que describe las regularidades de la decisión, y con [B75](../B75/README.md), que ofrece los principios para comunicar con claridad. Hacia adelante, [B70](../B70/README.md) lleva estas preguntas a la escala de la sociedad y la salud.

## Debates abiertos y límites

**¿Dónde termina la persuasión y empieza la manipulación?** No hay una frontera aceptada por todos. Algunos proponen la prueba de transparencia, otros se centran en el efecto sobre la decisión, otros en la intención. El bloque no resuelve el debate, pero entrena en razonar con criterios explícitos.

**¿Cuánta protección es paternalismo?** Los límites por defecto, las pausas o las confirmaciones protegen a algunas personas y molestan a otras. Cómo equilibrar protección y libertad depende de valores, y distintas sociedades llegan a respuestas distintas.

**¿Funcionan las pausas y los avisos de tiempo?** La evidencia es variada, y una parte puede depender de cómo se diseñan y de a quién se dirigen. Cualquier afirmación fuerte debe revisarse en estudios primarios, que aquí se citan como lectura pendiente («consulta en línea no verificada»).

**¿Cómo verificar la edad sin vigilar a todo el mundo?** Los métodos que mejor comprueban la edad suelen exigir más datos personales. No existe una solución sin compromisos, y el debate sobre el equilibrio entre protección de menores y privacidad sigue abierto.

**¿Qué hacer con las métricas de «compromiso» o *engagement*?** Medir el tiempo de uso es fácil, pero más tiempo no significa mejor servicio. Algunas organizaciones prefieren indicadores de valor percibido o de bienestar, que son más difíciles de medir. Aquí la posición del bloque es prudente: un indicador de uso nunca debe usarse solo para justificar un cambio.

**¿Es ético un experimento A/B sin avisar?** Depende del posible daño, del beneficio esperado y de la normativa aplicable. Hay posturas que piden consentimiento explícito y otras que lo consideran innecesario en cambios menores. Lo razonable es evaluar cada caso con criterios escritos.

**Límites del bloque.** Los datos son ficticios. Los umbrales numéricos de accesibilidad son ayudas, no garantías. Las normas de protección al consumidor, de datos y de publicidad cambian según el lugar y el tiempo, y aquí no se ofrece asesoría jurídica. El bloque no enseña a diseñar mecanismos de retención ni a perfilar personas. Y, como en todo el programa, la inteligencia artificial no predice sorteos genuinamente aleatorios.

## Cómo estudiar el bloque

Empieza por leer esta guía completa una vez, sin detenerte en cada ejemplo. Después, estudia las clases en el orden de la tabla, y al final de cada una vuelve a la sección correspondiente de «Clase por clase» para comprobar si puedes responder las cuatro preguntas que allí se plantean: qué pregunta atiende, cuál es su idea, qué ejemplo la ilustra y qué suele costar.

Reserva tiempo para practicar con pantallas. Una buena rutina es tomar una pantalla cualquiera que uses a diario y aplicarle la lista de las cinco preguntas de la primera figura. Anota los pasos de entrada y salida, qué información falta y qué controles ves. No hace falta publicar ni compartir nada: es un ejercicio de observación.

Reproduce los ejemplos con el código. Cambia las cifras y mira qué pasa: ¿qué ocurre con el intervalo si el mismo 77,5 % se mide con 400 personas? ¿Y si el acuerdo entre revisores sube a 90 %? Entender cómo se mueven los números enseña más que memorizar una fórmula.

Haz tres pausas de repaso. Tras la primera fase, comprueba que puedes explicar cada patrón, control y método con tus palabras. Tras las clases de medición, resuelve a mano un intervalo y un tamaño de muestra. Al final, escribe una ficha de decisión sobre una pantalla imaginaria, con alternativas y daño posible.

Contesta la autoevaluación sin mirar las respuestas. Si fallas una pregunta, vuelve a la sección de la guía que la trata y reformula la idea. Y cuando una explicación te parezca demasiado clara, desconfía un poco: pregunta qué evidencia la respalda y qué la contradice.

## Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando cumplas todo lo siguiente.

- Puedes describir con tus palabras cada una de las veintitrés clases y decir con cuáles se enlaza.
- Sabes aplicar la simetría de esfuerzo a una pantalla y justificar si hay obstrucción.
- Has calculado a mano o con código un intervalo de Wilson, un tamaño de muestra para dos proporciones y un kappa, y sabes leerlos.
- Distingues claramente entre mostrar un dato y comunicarlo, y sabes cómo comprobar la comprensión.
- Sabes explicar por qué la verificación de una herramienta de protección es parte de su diseño.
- Has respondido la autoevaluación con al menos ocho de diez preguntas bien y has corregido las demás.
- Has escrito una ficha de decisión de diseño que incluye evidencia, incertidumbre y daño posible.
- Entiendes los límites del bloque: datos ficticios, ausencia de asesoría jurídica y exclusión de técnicas de persuasión y perfilamiento.

Un recordatorio de estado: las clases de B69 son fichas por desarrollar y ninguna cuenta con revisión humana independiente. Este cierre es una pauta de autoestudio, no una certificación.

## Referencias

- W3C, *Web Content Accessibility Guidelines (WCAG)*: pautas de accesibilidad web que incluyen los criterios de contraste. Consulta en línea no verificada de la versión vigente.
- Brignull, H., trabajo sobre «deceptive patterns» (antes «dark patterns»), con catálogo de ejemplos. Consulta en línea no verificada.
- Thaler, R. y Sunstein, C., *Nudge* (2008): obra sobre arquitectura de la decisión y empujones, útil para discutir sus usos y sus límites. Consulta en línea no verificada de la edición.
- Gigerenzer, G. y Hoffrage, U., artículo de 1995 sobre formatos de frecuencias y razonamiento bayesiano. Consulta en línea no verificada.
- Wilson, E. B. (1927), artículo sobre estimación de proporciones: origen del intervalo que usamos. Consulta en línea no verificada.
- Cohen, J. (1960), artículo sobre el coeficiente de acuerdo entre evaluadores. Consulta en línea no verificada.
- Informe Belmont (1979): principios éticos para la investigación con personas. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B68 Psicometría](../B68/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B70 Impacto social y salud →](../B70/README.md)**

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
