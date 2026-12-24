<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 34 — Decisiones y utilidad

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 231 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-231-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B33 Simulación](../B33/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B35 Información y problemas inversos →](../B35/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Bloque 34 — Decisiones y utilidad](../../assets/diagramas/bloques/B34.svg)
<!-- figura:fin -->

<!-- bloque:redactado -->

## De qué trata

Hasta ahora el programa ha enseñado a medir la incertidumbre. Este bloque da un paso distinto: enseña a **decidir** cuando la incertidumbre no desaparece. Decidir es elegir una acción antes de saber qué va a ocurrir. Llevar paraguas o no llevarlo. Lanzar un producto o esperar. Contratar un seguro o asumir el riesgo. En todos esos casos hay varias opciones, varios futuros posibles y consecuencias que no valen lo mismo para todos.

La idea central cabe en una frase: **un beneficio esperado alto no es una garantía**. Si una opción promete en promedio mucho, pero a veces te deja sin nada, puede que no te convenga. Y si otra opción rinde menos en promedio pero nunca te hunde, puede que sí. Este bloque da herramientas para pensar esa diferencia con orden, sin recurrir al instinto ni a la superstición.

Para lograrlo se estudian varias piezas que encajan entre sí. La primera es la **pérdida**: un número que dice cuánto duele equivocarse. La segunda es la **utilidad**: un número que dice cuánto vale, para una persona concreta, cada resultado. Con ellas se construye el criterio de la **utilidad esperada**, que es el promedio de lo que valen los resultados, y no el promedio del dinero. De ahí salen la aversión al riesgo, el equivalente cierto y la prima de riesgo.

Después aparecen criterios que no usan probabilidades, como el **minimax** y el **arrepentimiento** (en inglés, *regret*), útiles cuando no sabes o no quieres suponer cuán probable es cada futuro. Aparece también la **decisión bayesiana**, que sí usa probabilidades y las actualiza con datos. De ella nace una pregunta muy práctica: ¿cuánto vale averiguar algo antes de decidir? Es el **valor de la información**.

La segunda mitad del bloque amplía el mapa. Habla de la frontera eficiente, de la robustez, del riesgo de ruina, de la dominancia estocástica, de las decisiones que se encadenan en el tiempo, de la ambigüedad, del riesgo de cola y del criterio de Kelly visto como un objeto matemático con sus límites. Cierra con una idea sutil y muy útil: a veces lo mejor es esperar, y esperar tiene un valor que se puede calcular.

Una aclaración de enfoque. Este bloque no es un curso de apuestas ni de inversión. Los ejemplos usan dinero ficticio, negocios imaginarios y juegos de monedas porque son fáciles de calcular. No se dan recomendaciones personales de ninguna clase. Se enseña a **razonar** sobre decisiones, no a ganar con ellas. Tampoco se enseña a predecir sorteos genuinamente aleatorios: ninguna técnica de este bloque lo permite, y ni la inteligencia artificial ni la computación cuántica cambian eso.

Una advertencia sobre el estado del trabajo. El temario de las veinticuatro clases está revisado, pero las clases de este bloque son fichas por desarrollar. El estado de cada clase figura en la tabla de clases de la guía del bloque y el de todo el programa en el [estado del programa](../../docs/status.md); ninguna se considera completa sin revisión humana independiente. Esta guía describe lo que se estudia en cada ficha y cómo se conecta, pero nada de lo que sigue debe leerse como una clase terminada ni como una revisión humana independiente.

## Por qué está en ese lugar de la ruta

B34 tiene tres prerrequisitos de bloque, y cada uno aporta una pieza que aquí se usa sin pedir permiso.

El primero es [B18 — Variables aleatorias](../B18/README.md). Una decisión bajo incertidumbre se describe con una variable aleatoria: el resultado de cada acción es un número que depende del azar. Sin la idea de valor esperado, de varianza y de distribución, no hay forma de calcular una utilidad esperada ni de comparar dos opciones. Si en B18 el valor esperado era un resumen de una distribución, aquí será el motor de una elección.

El segundo es [B24 — Inferencia bayesiana](../B24/README.md). Cuando el bloque habla de decisión bayesiana y de valor de la información, necesita probabilidades a priori, verosimilitudes y probabilidades a posteriori. Lo que en B24 era «actualizar creencias» aquí se convierte en «actualizar creencias para escoger mejor». La unión es natural: primero aprendes qué crees, después qué haces con lo que crees.

El tercero es [B31 — Optimización clásica](../B31/README.md). Elegir la mejor acción es un problema de optimización: hay un conjunto de acciones posibles, una función que dice cuán buena es cada una y se busca el máximo o el mínimo. Muchos pasos de este bloque, como hallar la fracción óptima del criterio de Kelly o el punto donde una pérdida asimétrica se minimiza, son derivadas igualadas a cero. Esa herramienta viene de B31.

Hay también una razón de método. La justificación del bloque en el programa es conectar la incertidumbre con las decisiones humanas y no confundir el beneficio esperado con una garantía. Esa frase resume la lección más difícil: el promedio describe lo que pasa **muchas veces**, pero una persona vive **una sola vez** cada decisión importante. Entender esa brecha es lo que separa calcular de decidir.

Por último, B34 prepara lo que viene. Quien aprende aquí a separar «lo que creo que pasará» de «lo que me importa que pase» tiene una base sólida para los bloques que modelan riesgo, ahorro, seguros o simulaciones de estrategias. Por eso se coloca después de las probabilidades, la inferencia y la optimización, y no antes.

## Antes de empezar

Necesitas manejar con soltura cuatro ideas previas. La primera es el **valor esperado**: el promedio de los resultados ponderado por sus probabilidades. Si una moneda justa te da cien euros al salir cara y nada al salir cruz, el valor esperado es cincuenta euros. La segunda es la **probabilidad condicionada**, que mide la probabilidad de un suceso sabiendo que otro ocurrió. La tercera es la **regla de Bayes**, que actualiza una probabilidad con evidencia nueva. La cuarta es la **derivada**: la pendiente de una curva, que sirve para encontrar máximos y mínimos.

Si alguna de ellas está floja, repasa el bloque correspondiente antes de seguir. No es una obligación formal, pero sí una ayuda real. Los pasos de este bloque son cortos y se apoyan unos en otros; una laguna al principio se arrastra hasta el final.

Conviene también acostumbrarse a tres hábitos. El primero es **escribir siempre la tabla**: acciones en las filas, estados del mundo en las columnas y resultados dentro. Casi toda decisión se aclara cuando se dibuja así. El segundo es **separar los tres ingredientes**: qué puedo hacer, qué puede pasar y cuánto me importa cada resultado. El tercero es **comprobar con código**. Los fragmentos de Python de esta guía son pequeños y sirven para verificar cifras, no para esconder la idea.

Una nota sobre la notación. En español la coma separa la parte entera de la decimal, y así se escribe en el texto. Dentro del código se usa el punto. Se usa «u» para la utilidad, «E» para el valor esperado y «p» para las probabilidades. Cada símbolo nuevo se explica cuando aparece, y en el glosario hallarás los términos con su equivalente en inglés, útil para leer fuentes en ese idioma.

Una última advertencia de ánimo. Este tema toca decisiones que se parecen a las de la vida real: dinero, riesgo, seguros, inversión. Es fácil sentir que las fórmulas deben decirte qué hacer. No lo hacen. Las fórmulas ordenan el razonamiento y dejan claro qué supuestos has hecho. La decisión final depende de tus valores, tu situación y la información que tengas, y para casos personales de dinero, salud o derecho conviene consultar a profesionales cualificados.

## Mapa del bloque

El bloque tiene veinticuatro clases en dos fases. La primera, el **núcleo conceptual**, reúne diez clases y construye la caja de herramientas básica: pérdidas, utilidad esperada, aversión al riesgo, minimax, regret, decisión bayesiana, valor de información, frontera eficiente, robustez y riesgo de ruina. La segunda, **profundización y transferencia**, reúne catorce clases que afinan cada idea, la conectan con otras y la ponen a prueba en situaciones más realistas.

El diagrama siguiente muestra cómo se apoyan unas ideas en otras. Las flechas indican «ayuda a entender a».

```mermaid
flowchart TD
  P[Pérdidas] --> UE[Utilidad esperada]
  UE --> AR[Aversión al riesgo]
  AR --> CC[Equivalente cierto]
  P --> MM[Criterio minimax]
  MM --> RG[Regret]
  RG --> AM[Arrepentimiento máximo]
  UE --> DB[Decisión bayesiana]
  DB --> VI[Valor de información]
  VI --> VP[Valor esperado de información perfecta]
  VI --> DS[Decisiones secuenciales]
  DS --> VE[Valor de esperar]
  AR --> FE[Frontera eficiente]
  UE --> DE[Dominancia estocástica]
  AR --> UL[Utilidad logarítmica]
  UL --> KE[Kelly y sus límites]
  KE --> RU[Riesgo de ruina]
  RU --> RD[Ruina con dependencia]
  MM --> RB[Robustez]
  RB --> OR[Optimización robusta por escenarios]
  RB --> AB[Ambigüedad]
  AR --> RC[Riesgo de cola]
  P --> PA[Pérdidas asimétricas]
  P --> MD[Matrices de decisión]
```

La primera figura es un mapa visual de las veinticuatro clases, ordenadas tal como se estudian. La fase uno ocupa las dos filas superiores y la fase dos las tres inferiores. Se lee de izquierda a derecha y de arriba abajo. Los colores distinguen las fases: el ámbar es el núcleo conceptual y el azul es la profundización.

![Mapa de las veinticuatro clases del bloque en dos fases](../../assets/diagrams/B34/01-mapa-de-clases.svg)

Fíjate en un detalle del mapa. Los números de la primera fase van de dos en dos: C01, C03, C05 y así hasta C19. Eso no significa que falten clases. Es una huella de que el temario se reordenó y cada clase de esa fase agrupa dos fichas antiguas, de ahí que cada una guarde dos identificadores heredados. La segunda fase usa numeración consecutiva, de C21 a C34.

La segunda figura resume la idea más importante de todo el bloque: la utilidad cóncava. Es una curva que sube cada vez más despacio. Cuanto más dinero tienes, menos te aporta un euro adicional. Esa forma de la curva es la que explica por qué una persona puede preferir veinticinco euros seguros a una lotería que en promedio da cincuenta. La figura se explica en detalle más adelante, en el ejemplo uno.

![Curva de utilidad cóncava con el equivalente cierto y la prima de riesgo](../../assets/diagrams/B34/02-utilidad-y-equivalente-cierto.svg)

La tercera figura pertenece a la fase de profundización. Muestra el crecimiento logarítmico de un capital según la fracción que se expone en cada jugada ficticia. Tiene una cima, y pasada cierta fracción la curva cae por debajo de cero. Es la imagen mental del criterio de Kelly como objeto matemático. Se interpreta con calma en el ejemplo cuatro.

![Curva de crecimiento logarítmico con su máximo y su cruce por cero](../../assets/diagrams/B34/03-curva-de-crecimiento-kelly.svg)

Una forma útil de leer el mapa es en tres capas. La capa de **valores** responde a «qué me importa» e incluye pérdidas, utilidad, aversión al riesgo y equivalente cierto. La capa de **creencias** responde a «qué creo que pasará» e incluye probabilidades, decisión bayesiana, información y ambigüedad. La capa de **estrategia** responde a «cómo elijo» e incluye minimax, regret, robustez, frontera eficiente, Kelly y las decisiones en el tiempo. Cada clase vive sobre todo en una capa, pero casi todas tocan las otras dos.

## Las clases

Esta tabla la genera automáticamente el proyecto a partir de la lista oficial de clases. Muestra el identificador, el título, la fase y el estado real de cada una. Hoy todas las clases de B34 aparecen como fichas por desarrollar.

<!-- clases:inicio -->
| Clase | Estado | Prerrequisitos |
|---|---|---|
| [B34-C01 — Pérdidas](B34-C01.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C03 — Utilidad esperada](B34-C03.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C05 — Aversión al riesgo](B34-C05.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C07 — Criterio minimax](B34-C07.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C09 — Regret](B34-C09.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C11 — Decisión bayesiana](B34-C11.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C13 — Valor de información](B34-C13.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C15 — Frontera eficiente](B34-C15.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C17 — Robustez](B34-C17.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C19 — Riesgo de ruina](B34-C19.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C21 — Matrices de decisión](B34-C21.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C22 — Funciones de pérdida asimétricas](B34-C22.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C23 — Utilidad logarítmica y límites](B34-C23.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C24 — Dominancia estocástica](B34-C24.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C25 — Equivalente cierto](B34-C25.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C26 — Decisiones secuenciales](B34-C26.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C27 — Valor esperado de información perfecta](B34-C27.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C28 — Ambigüedad y probabilidades imprecisas](B34-C28.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C29 — Optimización robusta por escenarios](B34-C29.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C30 — Arrepentimiento máximo](B34-C30.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C31 — Riesgo de cola y utilidad](B34-C31.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C32 — Criterio de Kelly como objeto matemático y límites](B34-C32.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C33 — Riesgo de ruina con dependencia](B34-C33.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
| [B34-C34 — Decisiones reversibles y valor de esperar](B34-C34.md) | 📝 ficha (por desarrollar) | B18, B24, B31 |
<!-- clases:fin -->

## Clase por clase

Cada ficha de esta sección describe qué se estudia, no una clase ya escrita. Todas están por desarrollar. La descripción sigue siempre el mismo orden: la pregunta que responde la clase, la idea central, un ejemplo breve, lo que suele costar y con qué otras clases se conecta.

### B34-C01 — Pérdidas

Pregunta que responde: ¿cómo se pone número al daño de equivocarse? La idea central es la **función de pérdida**: una regla que, para cada acción y cada estado del mundo, dice cuánto cuesta lo ocurrido. Una pérdida puede ser dinero perdido, tiempo desperdiciado o simplemente una medida de error. Ejemplo breve: si predices que mañana habrá treinta clientes y llegan cuarenta, la pérdida puede ser diez, la diferencia entre ambas cifras. Lo que suele costar es aceptar que la pérdida **no es un hecho de la naturaleza**, sino una elección de quien decide. Dos personas con distinta situación asignan pérdidas distintas al mismo suceso. Esta clase abre el bloque y se conecta con la utilidad esperada (C03), con las pérdidas asimétricas (C22) y con las matrices de decisión (C21).

### B34-C03 — Utilidad esperada

Pregunta que responde: si una opción tiene varios resultados posibles, ¿cómo la valoro con un solo número? La idea central es sustituir cada resultado por su **utilidad**, un número que mide cuánto valor tiene para quien decide, y luego promediar esas utilidades con las probabilidades. A ese promedio se le llama utilidad esperada. Ejemplo breve: una lotería que da cien euros o nada, con igual probabilidad, tiene valor esperado cincuenta, pero su utilidad esperada depende de cómo valores el dinero. Cuesta distinguir entre el promedio del dinero y el promedio de lo que el dinero vale. Se conecta con la aversión al riesgo (C05), con el equivalente cierto (C25) y con la utilidad logarítmica (C23).

### B34-C05 — Aversión al riesgo

Pregunta que responde: ¿por qué mucha gente prefiere una cantidad segura a una apuesta con el mismo promedio? La idea central es que la utilidad del dinero suele ser **cóncava**: cada euro adicional aporta algo menos que el anterior. Con esa forma, un resultado seguro vale más que una mezcla de extremos con el mismo promedio. Ejemplo breve: perder la mitad de tus ahorros duele más de lo que te alegra ganar la mitad extra. Cuesta separar la aversión al riesgo de la mera cobardía; es una propiedad matemática de la curva, no un defecto. Se conecta con la utilidad esperada (C03), la frontera eficiente (C15) y el riesgo de cola (C31).

### B34-C07 — Criterio minimax

Pregunta que responde: ¿qué hago si no sé las probabilidades, o no me fío de ellas? La idea central es un criterio prudente: para cada acción miras su **peor resultado** y eliges la acción cuyo peor resultado sea el mejor posible. En un contexto de pérdidas se llama minimax, porque minimizas la pérdida máxima. En un contexto de ganancias se habla de maximin. Ejemplo breve: entre abrir un local pequeño que nunca pierde mucho y uno grande que puede perder bastante, el criterio escoge el pequeño. Cuesta aceptar que ignora por completo las probabilidades, incluso las evidentes. Se conecta con el regret (C09), la robustez (C17) y el arrepentimiento máximo (C30).

### B34-C09 — Regret

Pregunta que responde: ¿cuánto me arrepentiré de mi elección una vez que se conozca el estado del mundo? La idea central es medir, para cada estado, la diferencia entre lo que habrías ganado con la mejor acción posible y lo que ganaste con la que elegiste. Esa diferencia es el **regret** o arrepentimiento. Ejemplo breve: si llevas paraguas y no llueve, el regret es pequeño; si no lo llevas y llueve, es mayor. Cuesta ver que el regret de una acción depende de las demás acciones disponibles, no solo de sí misma. Se conecta con minimax (C07), con el arrepentimiento máximo (C30) y con el valor esperado de información perfecta (C27).

### B34-C11 — Decisión bayesiana

Pregunta que responde: ¿cómo decido cuando tengo creencias previas y nuevos datos? La idea central es combinar dos cosas ya conocidas: la regla de Bayes, que actualiza las probabilidades, y la utilidad esperada, que evalúa las acciones. Se actualiza primero y se elige después, usando las probabilidades a posteriori. Ejemplo breve: una prueba diagnóstica ficticia cambia la probabilidad de que un lote esté defectuoso, y con esa nueva probabilidad se decide si se revisa o no. Cuesta no confundir la probabilidad de la evidencia dado el estado con la probabilidad del estado dada la evidencia. Se conecta con B24, con el valor de información (C13) y con las decisiones secuenciales (C26).

### B34-C13 — Valor de información

Pregunta que responde: ¿cuánto vale enterarme de algo antes de decidir? La idea central es comparar dos mundos: decidir ahora con lo que sabes y decidir después de observar un dato. La diferencia de utilidad esperada entre ambos es el **valor de la información**. Ejemplo breve: pagar por un análisis de mercado solo tiene sentido si el análisis puede cambiar tu decisión y si cuesta menos que el beneficio que aporta. Cuesta entender que una información que nunca cambia la decisión vale cero, aunque sea muy interesante. Se conecta con la decisión bayesiana (C11), con el valor esperado de información perfecta (C27) y con el valor de esperar (C34).

### B34-C15 — Frontera eficiente

Pregunta que responde: entre muchas opciones con distinto promedio y distinta variabilidad, ¿cuáles merece la pena considerar? La idea central es que una opción es **ineficiente** si otra ofrece más rendimiento esperado con el mismo riesgo, o el mismo rendimiento con menos riesgo. Las que no son ineficientes forman la frontera eficiente. Ejemplo breve: de tres proyectos ficticios, uno rinde menos y arriesga más que otro, así que se descarta sin pensar en preferencias. Cuesta recordar que la frontera elimina opciones malas, pero no elige entre las buenas; eso depende de la aversión al riesgo. Se conecta con la aversión (C05), la dominancia estocástica (C24) y el riesgo de cola (C31).

### B34-C17 — Robustez

Pregunta que responde: ¿qué tan bien aguanta una decisión si mis supuestos están equivocados? La idea central es evaluar la decisión no solo en el escenario más probable, sino en un abanico de escenarios razonables, y preferir las que funcionan aceptablemente en casi todos. Ejemplo breve: un plan que es óptimo si la demanda crece, pero desastroso si se estanca, es frágil frente a otro algo peor en el mejor caso pero tolerable en todos. Cuesta aceptar sacrificar algo de rendimiento esperado a cambio de estabilidad. Se conecta con minimax (C07), la ambigüedad (C28) y la optimización robusta por escenarios (C29).

### B34-C19 — Riesgo de ruina

Pregunta que responde: ¿cuál es la probabilidad de quedar fuera de juego antes de alcanzar una meta? La idea central es que la ruina es un estado **absorbente**: una vez que el capital llega a cero, no hay vuelta atrás, y por eso el promedio engaña. Ejemplo breve: en un juego de monedas ficticias con ventaja ligeramente negativa, la probabilidad de ruina crece muy deprisa aunque cada jugada parezca inofensiva. Cuesta intuir que los problemas de ruina no se resuelven con el valor esperado. Se conecta con la utilidad logarítmica (C23), con Kelly (C32) y con la ruina con dependencia (C33).

### B34-C21 — Matrices de decisión

Pregunta que responde: ¿cómo organizo una decisión con varias acciones y varios estados para verla de un vistazo? La idea central es la tabla de acciones por estados, donde cada celda contiene un resultado, y sobre ella se pueden aplicar todos los criterios del bloque. Ejemplo breve: tres tamaños de local frente a tres niveles de demanda forman una matriz de nueve cifras con la que se calculan promedios, peores casos y arrepentimientos. Cuesta construir bien las celdas, porque exigen decidir qué cuenta como resultado. Se conecta con casi todas las clases anteriores, sobre todo con minimax (C07), regret (C09) y decisión bayesiana (C11).

### B34-C22 — Funciones de pérdida asimétricas

Pregunta que responde: ¿qué cambia cuando equivocarse por exceso cuesta distinto que equivocarse por defecto? La idea central es que la mejor predicción deja de ser el promedio y pasa a ser un **cuantil**, un punto de la distribución que deja una proporción dada de casos por debajo. Ejemplo breve: si quedarse sin existencias cuesta el triple que tener sobrante, conviene pedir más de lo que se espera vender. Cuesta aceptar que «la mejor estimación» depende de qué error duele más. Se conecta con la clase de pérdidas (C01), con la decisión bayesiana (C11) y con el riesgo de cola (C31).

### B34-C23 — Utilidad logarítmica y límites

Pregunta que responde: ¿qué ocurre si la utilidad del dinero es su logaritmo, y hasta dónde es razonable esa suposición? La idea central es que el logaritmo representa una curva cóncava particular, en la que lo que importa es el cambio **proporcional** del capital y no el cambio absoluto. Ejemplo breve: pasar de cien a doscientos euros aporta lo mismo que pasar de mil a dos mil. Cuesta recordar que el logaritmo es un modelo entre muchos y que no describe por igual a todas las personas ni todas las situaciones. Se conecta con la aversión (C05), con Kelly (C32) y con el riesgo de ruina (C19).

### B34-C24 — Dominancia estocástica

Pregunta que responde: ¿puedo preferir una opción a otra sin conocer la función de utilidad exacta de quien decide? La idea central es la **dominancia**: si una distribución da siempre al menos tanta probabilidad de superar cualquier umbral que otra, la prefieren todos los que prefieren más a menos. Existe una versión más débil que añade aversión al riesgo. Ejemplo breve: una opción que paga veinte o cuarenta con igual probabilidad domina a otra que paga diez o treinta. Cuesta ver que es un criterio parcial: muchas parejas de opciones no se pueden comparar así. Se conecta con la frontera eficiente (C15), la aversión (C05) y la utilidad esperada (C03).

### B34-C25 — Equivalente cierto

Pregunta que responde: ¿qué cantidad segura me daría lo mismo que esta opción incierta? La idea central es resolver la ecuación en la que la utilidad de esa cantidad iguala la utilidad esperada de la opción. Ese número es el **equivalente cierto**, y la diferencia entre el valor esperado y el equivalente cierto es la **prima de riesgo**. Ejemplo breve: para una lotería de cero o cien con utilidad raíz cuadrada, el equivalente cierto es veinticinco. Cuesta recordar que el equivalente cierto cambia de una persona a otra. Se conecta con la utilidad esperada (C03), la aversión (C05) y la utilidad logarítmica (C23).

### B34-C26 — Decisiones secuenciales

Pregunta que responde: ¿cómo decido cuando las decisiones se encadenan y lo que hago hoy cambia lo que puedo hacer mañana? La idea central es razonar **hacia atrás**: primero se resuelve la última decisión, y después se sube paso a paso hasta la primera, usando en cada nodo la mejor elección posterior. Se representa con árboles de decisión. Ejemplo breve: decidir si hacer una prueba piloto y, según el resultado, si lanzar el producto completo. Cuesta separar bien los nodos de decisión de los nodos de azar. Se conecta con el valor de información (C13), con la decisión bayesiana (C11) y con el valor de esperar (C34).

### B34-C27 — Valor esperado de información perfecta

Pregunta que responde: ¿cuánto pagaría como máximo por saber con certeza qué va a pasar? La idea central es calcular el valor esperado si pudieras elegir la mejor acción en cada estado, y restar el valor esperado de la mejor acción sin información. Ese resultado es el **valor esperado de información perfecta**, abreviado EVPI. Ejemplo breve: en el ejemplo tres de esta guía el EVPI es diecinueve unidades. Cuesta recordar que es una cota superior: ninguna información real puede valer más que la perfecta. Se conecta con el regret (C09), con el valor de información (C13) y con las matrices de decisión (C21).

### B34-C28 — Ambigüedad y probabilidades imprecisas

Pregunta que responde: ¿qué hago cuando ni siquiera sé cuáles son las probabilidades? La idea central es distinguir **riesgo** (probabilidades conocidas) de **ambigüedad** (probabilidades inciertas) y trabajar con rangos o con conjuntos de distribuciones posibles en lugar de una sola. Ejemplo breve: una moneda de la que solo sabes que la probabilidad de cara está entre cuarenta y sesenta por ciento. Cuesta aceptar que una probabilidad puede ser, ella misma, incierta. Se conecta con la robustez (C17), con la decisión bayesiana (C11) y con la optimización robusta (C29).

### B34-C29 — Optimización robusta por escenarios

Pregunta que responde: ¿cómo elijo una acción que se comporte bien en un conjunto de escenarios que yo mismo defino? La idea central es plantear un problema de optimización cuyo objetivo es el peor desempeño sobre la lista de escenarios, o un promedio ponderado con penalización por los malos. Ejemplo breve: elegir un presupuesto que funcione razonablemente bien con tres escenarios de precios. Cuesta decidir qué escenarios incluir, porque la solución solo es robusta frente a lo que la lista contempla. Se conecta con la optimización clásica de B31, con la robustez (C17) y con minimax (C07).

### B34-C30 — Arrepentimiento máximo

Pregunta que responde: ¿qué acción minimiza el peor arrepentimiento posible? La idea central es aplicar el criterio minimax, pero no a las pérdidas directas, sino a la tabla de regrets construida en C09. Ejemplo breve: en el ejemplo tres, el local mediano tiene arrepentimiento máximo cincuenta, menor que los otros dos locales. Cuesta ver que este criterio puede elegir distinto que el minimax sobre pérdidas, porque mide otra cosa. Se conecta con el regret (C09), con el minimax (C07) y con la robustez (C17).

### B34-C31 — Riesgo de cola y utilidad

Pregunta que responde: ¿cómo se mide y se evita el daño extremo, el que ocurre poco pero duele mucho? La idea central es mirar la **cola** de la distribución, la zona de pérdidas grandes, con medidas como el valor en riesgo y la pérdida esperada condicionada a estar en la cola. Ejemplo breve: dos carteras ficticias con el mismo percentil noventa y cinco, pero una con una cola mucho más pesada. Cuesta aceptar que una sola cifra de riesgo oculta mucha información. Se conecta con la aversión al riesgo (C05), con la frontera eficiente (C15) y con las pérdidas asimétricas (C22).

### B34-C32 — Criterio de Kelly como objeto matemático y límites

Pregunta que responde: si repites una jugada con ventaja, ¿qué fracción del capital maximiza el crecimiento a largo plazo? La idea central es maximizar el valor esperado del logaritmo del capital, lo que da una fracción óptima concreta. Se estudia como objeto matemático, con sus supuestos y sus límites, no como consejo. Ejemplo breve: con probabilidad 0,55 y pago uno a uno, la fracción que maximiza el crecimiento es 0,10. Cuesta recordar que exige conocer con exactitud la probabilidad y que apostar el doble de esa fracción anula el crecimiento. Se conecta con la utilidad logarítmica (C23) y con el riesgo de ruina (C19 y C33).

### B34-C33 — Riesgo de ruina con dependencia

Pregunta que responde: ¿cambia el riesgo de ruina cuando los resultados no son independientes entre sí? La idea central es que la dependencia concentra los malos resultados en los mismos momentos y aumenta la probabilidad de ruina, aunque cada pérdida individual tenga la misma probabilidad. Ejemplo breve: dos negocios que fallan cada uno con probabilidad 0,1 fallan a la vez con probabilidad 0,01 si son independientes, y con 0,1 si dependen totalmente uno del otro. Cuesta resistir la tentación de multiplicar probabilidades sin comprobar la independencia. Se conecta con la ruina simple (C19), con el riesgo de cola (C31) y con B18.

### B34-C34 — Decisiones reversibles y valor de esperar

Pregunta que responde: ¿cuándo conviene actuar ya y cuándo esperar a saber más? La idea central es que una decisión que no se puede deshacer exige más cautela, y que esperar tiene valor cuando traerá información que cambie la decisión. Ejemplo breve: en el ejemplo seis, invertir hoy aporta una ganancia esperada de cinco, y esperar a ver el valor del proyecto la eleva a quince, aunque con descuento y costes reales la comparación cambia. Cuesta no confundir esperar con la parálisis, porque esperar también tiene costes. Se conecta con las decisiones secuenciales (C26), con el valor de información (C13) y con la ambigüedad (C28).

## Conceptos clave paso a paso

### Las tres piezas de toda decisión

Toda decisión bajo incertidumbre tiene tres ingredientes. Las **acciones** son lo que puedes elegir. Los **estados del mundo** son lo que puede ocurrir y no controlas. Los **resultados** son lo que obtienes al combinar una acción con un estado. Si falta alguna de las tres piezas, el problema está mal planteado.

Piensa en salir de casa. Las acciones son llevar paraguas o no. Los estados son que llueva o que no llueva. Los resultados son cuatro: paraguas con lluvia, paraguas sin lluvia, sin paraguas con lluvia y sin paraguas sin lluvia. Esas cuatro casillas forman la matriz de decisión más pequeña posible. Casi todo lo que sigue en el bloque es una forma distinta de leer una tabla así.

Hay una cuarta pieza, que no es obligatoria: las **probabilidades** de los estados. Algunos criterios las usan y otros no. Entender cuándo hacen falta es parte del aprendizaje.

### De pérdida a utilidad: dos caras de una moneda

Una pérdida mide cuánto cuesta un resultado. Una utilidad mide cuánto vale. Son la misma idea mirada desde lados opuestos: minimizar pérdida es lo mismo que maximizar utilidad si defines la utilidad como menos la pérdida. Se usa una u otra según lo que resulte más natural. En predicción y estadística se habla de pérdidas; en economía y teoría de la decisión, de utilidades.

Lo importante es que ninguna de las dos es objetiva. Una pérdida de cien euros no pesa igual para quien tiene mil que para quien tiene un millón. Por eso el bloque insiste en que el número que mide el valor lo fija quien decide, y que cambiar ese número cambia la mejor decisión.

### Valor esperado frente a utilidad esperada

El valor esperado promedia **dinero**. La utilidad esperada promedia **valor del dinero**. Cuando la utilidad es una recta, es decir, cuando cada euro vale lo mismo para ti, ambas coinciden. Cuando la utilidad se curva, divergen.

La analogía del agua ayuda, con su límite. Si tienes sed, el primer vaso vale muchísimo y el décimo casi nada. El dinero se parece en que el primer euro de seguridad pesa más que el euro número un millón. La analogía falla en que el dinero se puede guardar y reinvertir, y el agua no, de modo que el valor del dinero depende también del futuro.

### Aversión al riesgo como forma de la curva

Una persona es **aversa al riesgo** si prefiere el valor esperado seguro a la lotería que lo tiene como promedio. Matemáticamente, eso equivale a que su utilidad sea cóncava. Una curva cóncava es la que, al tomar dos puntos, queda por encima del segmento que los une. Esa propiedad se llama desigualdad de Jensen, y es la razón por la que la utilidad esperada de una lotería queda por debajo de la utilidad de su valor esperado.

Quien es **neutral al riesgo** tiene utilidad lineal y solo mira promedios. Quien **busca el riesgo** tiene utilidad convexa y prefiere la lotería. La mayoría de las personas es aversa en las decisiones grandes, y sin embargo puede comportarse de otra manera en juegos pequeños; el modelo es una simplificación, no una ley.

### Equivalente cierto y prima de riesgo

El equivalente cierto es la cantidad segura que te deja indiferente frente a una lotería. Se obtiene calculando la utilidad esperada y deshaciendo la utilidad: si u es la utilidad y U su valor esperado, el equivalente cierto es el número x tal que u(x) = U. La **prima de riesgo** es el valor esperado menos el equivalente cierto. Dice cuánto estás dispuesto a renunciar, en promedio, para evitar la incertidumbre.

Este concepto convierte una preferencia abstracta en una cifra comparable. Dos personas con distinta aversión tienen distintos equivalentes ciertos para la misma lotería, y la prima de riesgo mide esa diferencia.

### Criterios sin probabilidades

Cuando las probabilidades no se conocen, se usan reglas que solo miran la tabla. El **maximin** elige la acción cuyo peor resultado es el mejor. El **maximax** es el optimista: elige la acción cuyo mejor resultado es el mejor. El criterio de **Hurwicz** mezcla ambos con un grado de optimismo. El criterio de **Laplace** supone que todos los estados son igual de probables y promedia. El de **regret** minimiza el arrepentimiento máximo.

Ninguno es «el correcto». Cada uno traduce una actitud: prudencia, optimismo, indiferencia o miedo a lamentarse. El valor del bloque está en ver qué actitud esconde cada regla y en comprobar que, con la misma tabla, distintas reglas dan distintas respuestas.

### Decisión bayesiana y valor de la información

En una decisión bayesiana partes de probabilidades a priori, observas un dato, las actualizas con la regla de Bayes y eliges la acción de mayor utilidad esperada con las probabilidades nuevas. El resultado depende del dato observado, así que el método entrega una **estrategia**: una receta que dice qué hacer con cada dato posible.

El valor de la información se obtiene al comparar dos números: la utilidad esperada de la mejor estrategia con el dato y la utilidad esperada de la mejor acción sin él. Si no son distintos, la información no vale nada. Esto da un criterio práctico: antes de pagar por un dato, pregunta si podría hacerte cambiar de decisión.

### Dominancia, frontera y robustez

La dominancia permite descartar opciones sin conocer las preferencias exactas. Una opción domina a otra si es mejor en todos los estados, y esa es la dominancia más simple. La dominancia estocástica extiende la idea a distribuciones completas. La frontera eficiente aplica el mismo espíritu al par rendimiento y riesgo.

La robustez cambia la pregunta. En vez de «¿qué acción es mejor si mi modelo es cierto?», pregunta «¿qué acción sigue siendo aceptable si mi modelo se equivoca?». Es una respuesta a una incomodidad real: casi todos los modelos están equivocados en algo.

### Ruina, crecimiento y Kelly

En una decisión que se repite, el capital no se promedia como en una sola jugada: se **multiplica**. Ganar el diez por ciento y perder el diez por ciento no deja el capital igual, sino un uno por ciento más abajo. Por eso, a largo plazo, lo que importa es el promedio del logaritmo del factor de crecimiento, no el promedio del factor.

El criterio de Kelly encuentra la fracción del capital que maximiza ese promedio logarítmico. Es un resultado matemático limpio con tres supuestos fuertes: se conocen las probabilidades, las jugadas se repiten muchas veces y no hay costes ni límites. Cuando alguno falla, el resultado deja de ser una guía. Y el riesgo de ruina recuerda que, antes de hablar de crecimiento, hay que sobrevivir.

### Esperar también es una acción

Una decisión secuencial se resuelve de atrás hacia delante. Al llegar al último nodo, la mejor acción es evidente; con ella se calcula el valor del nodo anterior, y así hasta el principio. En ese esquema esperar es una acción más, que tiene un coste y una ventaja: la ventaja es que puedes ver más datos antes de comprometerte. El **valor de esperar** es la diferencia entre actuar ahora y actuar después de observar. Es mayor cuanto más irreversible es la decisión y cuanto más informativo es lo que se verá.

## Ejemplos guiados

Todas las cifras de esta sección se comprobaron con código antes de escribirlas. Sigue cada paso con lápiz y papel y compara al final. Todos los casos usan dinero y situaciones ficticias.

### Ejemplo 1: equivalente cierto y prima de riesgo

Una lotería ficticia da cien euros con probabilidad un medio y nada con probabilidad un medio. Su valor esperado es 0,5 por 100 más 0,5 por 0, es decir, cincuenta euros. Supón que quien decide valora el dinero con la utilidad raíz cuadrada, u(x) igual a la raíz de x. La letra x es la cantidad de euros.

Paso uno: la utilidad de cien es diez, y la de cero es cero. Paso dos: la utilidad esperada es 0,5 por 10 más 0,5 por 0, que vale cinco. Paso tres: el equivalente cierto es el número que cumple raíz de x igual a cinco, y eso es x igual a veinticinco. Paso cuatro: la prima de riesgo es cincuenta menos veinticinco, es decir, veinticinco euros.

Interpretación: para esa persona, veinticinco euros seguros son tan buenos como la lotería. Si le ofrecen cuarenta euros seguros, los prefiere, porque su utilidad es la raíz de cuarenta, que es 6,32 y supera a cinco. La segunda figura de la guía dibuja exactamente esta situación: la curva azul es la utilidad, la recta discontinua es la mezcla de cero y cien, y el punto verde en el eje horizontal marca el veinticinco.

Una variante con logaritmos. Con riqueza inicial de cien euros, una apuesta que lleva a ciento cincuenta o a cincuenta con igual probabilidad tiene valor esperado cien. Con utilidad logarítmica, la utilidad esperada es 0,5 por ln 150 más 0,5 por ln 50, que da 4,4613. El equivalente cierto es la exponencial de ese número: 86,60. La prima de riesgo es 13,40 euros. El código lo confirma.

```python
from math import sqrt, log, exp
print(0.5 * sqrt(100) + 0.5 * sqrt(0), (0.5 * 10) ** 2)   # 5.0  25.0
print(exp(0.5 * log(150) + 0.5 * log(50)))                 # 86.6025...
```

### Ejemplo 2: una matriz de decisión leída con cuatro criterios

Una persona ficticia debe elegir el tamaño de un local ante tres niveles de demanda: baja, media y alta, con probabilidades 0,3, 0,5 y 0,2. Los resultados, en miles de euros, son estos.

| Acción | Demanda baja | Demanda media | Demanda alta |
|---|---|---|---|
| Local pequeño | 40 | 60 | 60 |
| Local mediano | 10 | 80 | 100 |
| Local grande | −30 | 50 | 150 |

Maximin: los peores resultados son 40, 10 y −30. El mejor de ellos es 40, así que el criterio elige el local pequeño. Valor esperado: pequeño da 0,3·40 + 0,5·60 + 0,2·60 = 54; mediano da 0,3·10 + 0,5·80 + 0,2·100 = 63; grande da 0,3·(−30) + 0,5·50 + 0,2·150 = 46. El mayor es 63, así que la regla del promedio elige el local mediano.

Regret: el mejor resultado de cada columna es 40, 80 y 150. La tabla de arrepentimientos resulta así: pequeño, 0, 20 y 90; mediano, 30, 0 y 50; grande, 70, 30 y 0. Los máximos por fila son 90, 50 y 70. El mínimo de esos máximos es 50, así que el criterio de arrepentimiento máximo elige también el local mediano.

La lección: el mismo cuadro da dos respuestas según el criterio. El maximin elige la opción prudente y los otros dos la intermedia. Ninguna es «la verdadera»; cada una responde a otra pregunta. Si cambian las probabilidades, el valor esperado puede cambiar de ganador y los dos criterios sin probabilidades no se mueven.

### Ejemplo 3: valor de información perfecta

Con la misma tabla se calcula cuánto valdría saber la demanda antes de elegir. Si supieras que la demanda es baja, elegirías el local pequeño y obtendrías 40. Si fuera media, elegirías el mediano y obtendrías 80. Si fuera alta, elegirías el grande y obtendrías 150. El valor esperado con información perfecta es 0,3·40 + 0,5·80 + 0,2·150, es decir, 12 + 40 + 30 = 82.

Sin información, lo mejor era el local mediano con 63. La diferencia, 82 menos 63, es 19. Ese número es el valor esperado de información perfecta. Significa que ningún estudio de mercado, por bueno que sea, debería costar más de diecinueve mil euros en este problema. Y fíjate en la coincidencia: 19 es también el arrepentimiento esperado del local mediano. No es casual; el valor de la información perfecta es igual al arrepentimiento esperado mínimo.

### Ejemplo 4: Kelly como objeto matemático

Una jugada ficticia gana con probabilidad 0,55 y paga uno a uno: si expones una fracción f de tu capital, ganas o pierdes esa fracción. El factor de crecimiento esperado del logaritmo es g(f) igual a 0,55·ln(1 + f) + 0,45·ln(1 − f). La letra f es un número entre cero y uno.

Derivando e igualando a cero se obtiene la fracción óptima f igual a 0,55 menos 0,45, que es 0,10. Con ella, g vale 0,005008 por jugada, y el capital se duplicaría tras unas 138 jugadas en el caso típico. Con la mitad, f igual a 0,05, g vale 0,003753: se conserva cerca del setenta y cinco por ciento del crecimiento con menos oscilación. Con el doble, f igual a 0,20, g vale −0,000138: el crecimiento desaparece. Con f igual a 0,30, g vale −0,0162, y el capital tiende a encogerse.

La tercera figura muestra eso: una cima en 0,10 y un cruce por cero cerca de 0,20. La lección no es «apuesta esto», sino que existe una asimetría. Quedarse corto cuesta poco crecimiento; pasarse cuesta mucho. Además, todo el cálculo supone que 0,55 es exacto. Si la verdadera probabilidad fuera menor, la fracción «óptima» estaría sobrestimada y sería peligrosa.

```python
from math import log, exp
g = lambda f: 0.55 * log(1 + f) + 0.45 * log(1 - f)
print([round(g(f), 6) for f in (0.05, 0.10, 0.20, 0.30)])
```

### Ejemplo 5: riesgo de ruina y dependencia

Un jugador ficticio parte con diez fichas y quiere llegar a veinte. Cada ronda gana o pierde una ficha. Con una moneda justa, la probabilidad de ruina es uno menos diez entre veinte, es decir, 0,50. Si la meta fuera cuarenta fichas, la probabilidad de ruina sería 0,75: cuanto más lejos la meta, más probable es caer antes.

Con probabilidad de ganar de 0,48 por ronda, la fórmula para el caso con ventaja contraria da una probabilidad de ruina de 0,690 si la meta es veinte, y de 0,948 si es cuarenta. Con 0,52 a favor, baja a 0,310 y 0,426. Dos puntos porcentuales por ronda cambian el destino del juego entero. Es la señal de que en problemas de ruina los promedios por ronda engañan.

Sobre la dependencia: dos negocios independientes que fallan cada uno con probabilidad 0,1 fallan los dos con probabilidad 0,1 por 0,1, que es 0,01. Si dependen por completo uno del otro, fallan juntos con probabilidad 0,1. La probabilidad de quedar sin ninguno se multiplica por diez solo por haber supuesto de forma errónea la independencia.

### Ejemplo 6: asimetría, cola y esperar

**Pérdida asimétrica.** Una tienda ficticia puede pedir 10, 20, 30, 40 o 50 unidades. La demanda es 10, 20, 30, 40 o 50 con probabilidades 0,1, 0,2, 0,4, 0,2 y 0,1. Quedarse corto cuesta 3 por unidad faltante y quedarse largo cuesta 1 por unidad sobrante. La demanda media es 30. Pero la pérdida esperada de pedir 30 es 16, y la de pedir 40 es 14. La razón es el cociente 3 entre 3 más 1, que vale 0,75: conviene pedir la cantidad más pequeña cuya probabilidad acumulada llegue a 0,75, y esa es 40, porque la acumulada en 30 es 0,70 y en 40 es 0,90.

**Cola.** Dos opciones de pérdidas. La primera pierde 0 con probabilidad 0,90, 20 con 0,06 y 100 con 0,04. La segunda pierde 0 con 0,90 y 20 con 0,10. Ambas tienen el mismo valor en riesgo al noventa y cinco por ciento, que es 20. Pero la pérdida media dentro del cinco por ciento peor vale 84 en la primera y 20 en la segunda. Además, la pérdida media de la primera es 5,2 y la de la segunda es 2,0, así que la primera es peor en promedio. Pero el punto del ejemplo es otro: el valor en riesgo, por sí solo, no distingue una cola de otra, y la primera esconde un riesgo de 100 que la segunda no tiene.

**Esperar.** Un proyecto cuesta 100 y valdrá mañana 130 o 80 con igual probabilidad. Hoy su valor esperado es 105, así que invertir ya da una ganancia esperada de 5. Si esperas y solo inviertes cuando vale 130, ganas 30 con probabilidad 0,5, o sea 15. Con una tasa de descuento del diez por ciento, esos 15 de mañana valen unos 13,64 hoy, que sigue superando a 5. El valor de esperar es positivo porque la información de mañana evita invertir en el mal escenario.

## Errores frecuentes y malentendidos

**«El valor esperado es lo que me va a pasar.»** No. Es el promedio de muchas repeticiones imaginarias. En una sola decisión puedes obtener un resultado muy distinto del promedio, y puede que ni siquiera sea un resultado posible. Una moneda que da cien o cero tiene valor esperado cincuenta, y nunca te entrega cincuenta.

**«Si el valor esperado es positivo, hay que aceptar.»** Solo si el riesgo de ruina no pesa. Una apuesta con alto promedio y una pequeña probabilidad de perderlo todo puede ser mala para quien no puede permitirse perderlo todo. El promedio no sabe de supervivencia.

**«La aversión al riesgo es irracional.»** No necesariamente. Si la utilidad del dinero es cóncava, preferir lo seguro es la decisión que maximiza esa utilidad. Lo que sí puede ser un error es no darse cuenta de que se tiene esa preferencia, o aplicarla de manera incoherente.

**«La utilidad se mide en euros.»** La utilidad es una escala de preferencias. Sus unidades son arbitrarias: si multiplicas todas las utilidades por dos o les sumas una constante, las decisiones no cambian. Lo que importa es la forma de la curva, no los valores absolutos.

**«El minimax es el criterio seguro y por tanto el mejor.»** Es el más pesimista. Rechaza cualquier opción con una pequeña probabilidad de un mal resultado, aunque a cambio ofrezca grandes ventajas en casi todos los demás casos. Es útil cuando de verdad no hay forma de asignar probabilidades o cuando un mal resultado es inaceptable.

**«Regret y pérdida son lo mismo.»** El regret compara con la mejor acción posible en cada estado, así que depende de las demás opciones. Una acción puede perder dinero y tener regret cero, si en ese estado era la mejor de todas.

**«Más información siempre vale la pena.»** Solo vale si puede cambiar la decisión y si cuesta menos de lo que aporta. Una información fascinante que no altera lo que harías vale exactamente cero.

**«Kelly es una receta para ganar.»** Es una propiedad matemática de un modelo con probabilidades exactas. Con probabilidades estimadas con error, con costes o con dependencia, la fracción teórica puede ser excesiva. La figura de Kelly enseña por qué: exponer el doble de lo óptimo ya anula el crecimiento.

**«Si dos riesgos son independientes, puedo multiplicar sus probabilidades.»** Solo si de verdad lo son. En situaciones de crisis, los fallos suelen correlacionarse. La ruina con dependencia es mucho más probable que la calculada bajo independencia.

**«Un solo número resume el riesgo.»** Ni la desviación estándar ni el valor en riesgo cuentan la historia completa. Dos opciones con el mismo valor en riesgo pueden tener colas muy distintas, como en el ejemplo seis.

**«Esperar es no decidir.»** Esperar es una acción con su propio coste y su propio beneficio. Se evalúa como las demás.

**«Los datos de ejemplo me dicen qué hacer con mi dinero.»** No. Todas las cifras de este bloque son ficticias y sirven para ejercitar el razonamiento. Para decisiones personales de inversión, seguros, salud o derecho, hay que acudir a profesionales cualificados.

## Glosario bilingüe

- **Acción (action):** una de las opciones que puede elegir quien decide.
- **Estado del mundo (state of nature):** una forma en que puede resultar lo que no controlas.
- **Resultado o pago (outcome, payoff):** lo que se obtiene al combinar una acción con un estado.
- **Matriz de decisión (decision matrix, payoff table):** la tabla de acciones por estados con un resultado en cada celda.
- **Función de pérdida (loss function):** regla que asigna un costo a cada pareja de acción y estado.
- **Utilidad (utility):** número que mide cuánto valora una persona cada resultado.
- **Utilidad esperada (expected utility):** promedio de las utilidades, ponderado por las probabilidades.
- **Aversión al riesgo (risk aversion):** preferencia por lo seguro frente a una lotería de igual valor esperado.
- **Equivalente cierto (certainty equivalent):** cantidad segura que da la misma utilidad que una opción incierta.
- **Prima de riesgo (risk premium):** valor esperado menos equivalente cierto.
- **Maximin / minimax:** criterios que optimizan el peor caso, vistos como ganancia o como pérdida.
- **Regret o arrepentimiento (regret):** diferencia entre lo mejor posible en un estado y lo obtenido.
- **Decisión bayesiana (Bayesian decision):** elegir con la utilidad esperada calculada con probabilidades actualizadas.
- **Valor de la información (value of information):** mejora de la utilidad esperada gracias a observar un dato antes de decidir.
- **EVPI (expected value of perfect information):** valor esperado de la información perfecta.
- **Frontera eficiente (efficient frontier):** conjunto de opciones que no están dominadas en rendimiento y riesgo.
- **Robustez (robustness):** capacidad de una decisión de funcionar aceptablemente cuando el modelo falla.
- **Riesgo de ruina (risk of ruin):** probabilidad de llegar a un capital nulo o inaceptable.
- **Dominancia estocástica (stochastic dominance):** relación entre distribuciones que permite preferir una a otra sin conocer la utilidad exacta.
- **Ambigüedad (ambiguity):** incertidumbre sobre las propias probabilidades.
- **Riesgo de cola (tail risk):** peligro de resultados extremos y poco probables.
- **Valor en riesgo (value at risk):** umbral de pérdida que se supera con una probabilidad fijada.
- **Criterio de Kelly (Kelly criterion):** fracción de capital que maximiza el crecimiento logarítmico esperado.
- **Árbol de decisión (decision tree):** diagrama de nodos de decisión y de azar que se resuelve hacia atrás.
- **Valor de esperar (value of waiting, option value):** ventaja de postergar una decisión para observar más.

## Al terminar podrás

Al cerrar el bloque deberías poder hacer, con soltura, las siguientes tareas. Primero, **plantear** cualquier decisión sencilla como una matriz de acciones, estados y resultados, y decir con claridad qué supuestos escondes en cada celda. Segundo, **calcular** el valor esperado y la utilidad esperada de una opción, y explicar por qué pueden dar rankings distintos.

Tercero, **interpretar** la aversión al riesgo como una forma de la curva de utilidad, y calcular un equivalente cierto y una prima de riesgo para una utilidad sencilla. Cuarto, **aplicar** maximin, minimax, regret y el criterio bayesiano a la misma tabla y comparar las respuestas sin proclamar que una sea la correcta.

Quinto, **actualizar** probabilidades con la regla de Bayes y usarlas para elegir, y medir el valor de una información con la diferencia entre decidir con ella y sin ella. Sexto, **acotar** ese valor con el de la información perfecta. Séptimo, **reconocer** una frontera eficiente y una relación de dominancia, y explicar qué parte de la elección queda aún abierta.

Octavo, **distinguir** riesgo de ruina, riesgo de cola y varianza, y saber por qué uno solo no basta. Noveno, **leer** el criterio de Kelly como un objeto matemático con supuestos, y decir por qué una fracción excesiva anula el crecimiento. Décimo, **razonar** sobre decisiones encadenadas y sobre cuándo esperar, y sobre la ambigüedad y la robustez cuando los números no son fiables.

Y algo que no figura en ninguna fórmula: **desconfiar con método** de la frase «el promedio es positivo, luego conviene». Si al final del bloque esa frase te hace preguntar por la ruina, por la cola, por la información y por quién decide, el bloque ha cumplido su propósito.

## El hilo entre las clases

Si el bloque se lee de corrido, aparece una historia con seis capítulos. El primero es el de **qué duele**: las pérdidas (C01) y la matriz de decisión (C21) dan el vocabulario. Sin ellas no se sabe qué se compara. El segundo es el de **cuánto vale**: la utilidad esperada (C03), la aversión al riesgo (C05) y el equivalente cierto (C25) dicen cómo se convierte un resultado en una cifra de valor personal.

El tercer capítulo es el de **qué hago si no sé las probabilidades**. Ahí viven el minimax (C07), el regret (C09), el arrepentimiento máximo (C30), la robustez (C17), la ambigüedad (C28) y la optimización por escenarios (C29). Todas comparten una actitud: tomar en serio que el modelo puede fallar.

El cuarto es el de **qué hago si sí tengo probabilidades y puedo aprender**. La decisión bayesiana (C11) lleva al valor de información (C13), a la información perfecta (C27), a las decisiones secuenciales (C26) y a esperar (C34). Aquí la incertidumbre ya no es un fenómeno que se sufre, sino un recurso que se puede reducir pagando.

El quinto es el de **cuántos riesgos y de qué tipo**. La frontera eficiente (C15), la dominancia estocástica (C24) y el riesgo de cola (C31) ofrecen maneras de comparar opciones que no se resumen en un promedio. El sexto es el de **qué pasa si repito**: el riesgo de ruina (C19), la utilidad logarítmica (C23), Kelly (C32) y la ruina con dependencia (C33) muestran que en procesos repetidos el capital se multiplica y los promedios aritméticos pierden su valor.

Mirando hacia atrás, cada capítulo reutiliza un bloque previo. El valor esperado viene de [B18](../B18/README.md), el cambio de creencias de [B24](../B24/README.md) y la búsqueda de máximos de [B31](../B31/README.md). Mirando hacia delante, la idea de que decidir exige separar valores, creencias y estrategia sirve para cualquier modelo posterior que ponga números al riesgo.

## Debates abiertos y límites

Este bloque presenta herramientas, no verdades cerradas. Hay varias discusiones vivas que conviene conocer.

**¿La utilidad esperada describe lo que la gente hace?** La teoría de la utilidad esperada nace de un conjunto de axiomas sobre preferencias coherentes. Desde hace décadas, la psicología y la economía del comportamiento han documentado desviaciones sistemáticas, como la sobreponderación de probabilidades pequeñas o la sensibilidad a cómo se plantea un problema. Hay teorías alternativas, entre ellas la teoría prospectiva. Que la gente se desvíe del modelo no demuestra que el modelo sea una mala **norma**, pero sí que no es una buena descripción en todos los casos. Conviene distinguir lo descriptivo de lo normativo.

**¿Se pueden comparar utilidades de personas distintas?** La utilidad de una persona es una escala propia, y no hay una unidad común. Por eso es delicado sumar utilidades de varias personas para decidir en grupo. Este bloque trabaja con una sola persona que decide, y deja fuera los problemas colectivos.

**¿Existen las probabilidades «objetivas»?** En un dado equilibrado, quizá. En el negocio, el clima o la política, las probabilidades son subjetivas o están estimadas con error. La ambigüedad (C28) toma en serio esa duda. Algunos autores sostienen que no todo se resuelve con una sola distribución a priori; otros defienden que siempre se puede, y que lo que hace falta es reflexionar mejor. La discusión sigue abierta.

**¿Minimax o Bayes?** Los criterios sin probabilidades y los bayesianos responden a actitudes distintas. Los primeros rinden mejor cuando el costo de equivocarse es catastrófico o cuando los datos son escasos. Los segundos aprovechan toda la información disponible. No hay un árbitro externo, y por eso se enseñan ambos.

**Kelly y sus límites.** El criterio de Kelly maximiza el crecimiento asintótico del capital en un modelo ideal. Pero quien tenga una utilidad distinta, un horizonte finito, costes de transacción o incertidumbre sobre las probabilidades, tendrá una fracción óptima distinta. Muchos investigadores recomiendan fracciones menores que la teórica por prudencia ante el error de estimación, y esa prudencia es en sí misma una forma de robustez. En este programa se estudia como objeto matemático, no como estrategia para jugar.

**Riesgo de cola y datos escasos.** Los eventos extremos son raros, por lo que hay pocos datos para estimarlos. Una medida de cola calculada con una muestra pequeña es frágil. Eso no invalida las medidas, pero obliga a presentarlas con su incertidumbre.

**Lo que este bloque no hace.** No predice sorteos genuinamente aleatorios: si el mecanismo es aleatorio de verdad, ningún método de decisión, ni la inteligencia artificial ni la computación cuántica, puede anticipar su resultado. No da asesoría financiera, tributaria ni jurídica personalizada, ni recomienda apuestas. No enseña a eludir controles ni normas. Las tasas, normas y coberturas de seguros que existan en un país dependen de la jurisdicción, de la fecha y del texto vigente, y deben verificarse en fuente primaria.

## Cómo estudiar el bloque

Una ruta razonable sigue el orden de las clases, pero con un ritmo distinto en cada fase. En la fase uno conviene ir despacio y rehacer cada ejemplo a mano. En la fase dos puedes alternar: lee la ficha, intenta el ejemplo propio y compara con el código.

Una rutina que funciona para cada clase tiene cuatro pasos. **Plantear:** escribe la tabla de acciones, estados y resultados antes de calcular nada. **Estimar:** adivina en voz alta cuál será la mejor acción y por qué. **Calcular:** haz la cuenta a mano. **Comprobar:** repite con un fragmento corto de Python y compara con tu estimación. Si no coinciden, no borres: busca la causa. Casi siempre es un signo, una probabilidad mal asignada o una celda que no significa lo que creías.

Un buen ejercicio es **cambiar un supuesto cada vez**. Toma la matriz del ejemplo dos, modifica una probabilidad y observa qué criterio cambia de respuesta y cuál no. Después modifica un resultado. Después añade una cuarta acción. Esa exploración enseña más que diez problemas ya resueltos.

Otro hábito útil es **explicar con tus palabras** a alguien que no sabe el tema, o a ti mismo por escrito, qué dice el resultado y qué no dice. Si no puedes decir «esto no significa que...», todavía no has entendido el límite.

Reparte el esfuerzo según tu dificultad. Si te cuesta la parte numérica, dedica tiempo a la utilidad esperada y al equivalente cierto. Si te cuesta la parte conceptual, escribe los argumentos de los debates y busca ejemplos propios. Si te cuesta la programación, empieza por copiar los fragmentos y cambiar un número cada vez.

Y una advertencia práctica: no confundas tener un cálculo con tener una decisión. El cálculo es un insumo. Pregúntate siempre qué supuestos lo sostienen, qué pasaría si fallaran y qué información adicional podría cambiarlo. La autoevaluación de este bloque está en [AUTOEVALUACION.md](AUTOEVALUACION.md); resuélvela por tu cuenta antes de leer las respuestas.

## Para dar el bloque por cerrado

Puedes considerar cerrado el bloque cuando cumplas, sin ayuda, cada uno de estos puntos. Dibujas la matriz de decisión de un problema nuevo y distingues acciones, estados y resultados. Calculas valor esperado y utilidad esperada y explicas, con una curva, por qué difieren. Calculas un equivalente cierto y una prima de riesgo con una utilidad dada.

Aplicas maximin, regret y el criterio bayesiano a una misma tabla y comparas las respuestas con argumentos y no con preferencias. Actualizas una probabilidad con la regla de Bayes y calculas el valor de una información, acotado por el de la información perfecta. Reconoces cuándo una opción domina a otra y cuándo la comparación queda abierta.

Explicas por qué un promedio positivo no garantiza nada en problemas de ruina, y por qué la dependencia agrava el riesgo. Lees la curva de crecimiento de Kelly e indicas qué supuestos la sostienen. Resuelves un árbol de decisión hacia atrás e interpretas el valor de esperar. Y respondes correctamente al menos ocho de las diez preguntas de la autoevaluación, de manera explicada.

Mientras las clases siguen por desarrollar, este criterio de cierre es una guía de estudio, no una certificación. Nadie ajeno al proyecto ha revisado todavía las clases, y por eso ningún bloque se declara «completo» sin esa revisión.

## Referencias

Las obras de esta lista existen y se conocen por su título y autoría. No se incluyen identificadores ni páginas concretas para no inventar datos. Todas las entradas requieren **consulta en línea no verificada**: confirma edición, año y disponibilidad en una biblioteca o en el sitio del editor antes de citarlas.

- John von Neumann y Oskar Morgenstern, *Theory of Games and Economic Behavior* (Princeton University Press). Base axiomática de la utilidad esperada. Consulta en línea no verificada.
- Leonard J. Savage, *The Foundations of Statistics*. Probabilidad subjetiva y decisión. Consulta en línea no verificada.
- Abraham Wald, *Statistical Decision Functions*. Origen del enfoque minimax en estadística. Consulta en línea no verificada.
- Howard Raiffa y Robert Schlaifer, *Applied Statistical Decision Theory*. Decisión bayesiana y valor de la información. Consulta en línea no verificada.
- James O. Berger, *Statistical Decision Theory and Bayesian Analysis*. Texto de referencia general. Consulta en línea no verificada.
- Harry Markowitz, «Portfolio Selection», *The Journal of Finance*. Artículo clásico sobre rendimiento y riesgo. Consulta en línea no verificada.
- John L. Kelly Jr., «A New Interpretation of Information Rate», *Bell System Technical Journal*. Origen del criterio que lleva su nombre. Consulta en línea no verificada.
- Daniel Ellsberg, «Risk, Ambiguity, and the Savage Axioms», *The Quarterly Journal of Economics*. Punto de partida del debate sobre ambigüedad. Consulta en línea no verificada.
- Daniel Kahneman y Amos Tversky, «Prospect Theory: An Analysis of Decision under Risk», *Econometrica*. Crítica descriptiva a la utilidad esperada. Consulta en línea no verificada.
- Aharon Ben-Tal, Laurent El Ghaoui y Arkadi Nemirovski, *Robust Optimization*. Optimización robusta. Consulta en línea no verificada.
- William Feller, *An Introduction to Probability Theory and Its Applications*, volumen 1. Tratamiento clásico del problema de la ruina del jugador. Consulta en línea no verificada.

Licencia del contenido educativo original: CC BY-NC-SA 4.0; código de ejemplo: MIT.

<!-- pie:inicio -->
---

<div align="center">

**[← B33 Simulación](../B33/README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B35 Información y problemas inversos →](../B35/README.md)**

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
