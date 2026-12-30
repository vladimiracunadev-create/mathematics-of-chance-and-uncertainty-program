<!-- cabecera:inicio -->
<div align="center">

# 📐 Clases por bloque

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2177 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2177-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[👋 Empieza](../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../README.md#-los-108-bloques) ·
[📋 Currículo](../curriculum/README.md) ·
[🧭 Rutas](../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../docs/README.md) ·
[📚 Fuentes](../docs/FUENTES.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Clases por bloque](../assets/diagramas/paginas/docs_clases_por_bloque.svg)
<!-- figura:fin -->

El número de clases de cada bloque **no es una cuota**: lo fija el alcance, la profundidad, las dependencias y la carga cognitiva de su tema. Esta página se genera con `python3 scripts/build_docs.py` desde [`blocks.json`](../curriculum/blocks.json) y [`review.json`](../curriculum/review.json).

## 📏 En resumen

| Dato | Valor |
|---|---:|
| Bloques | 108 |
| Clases previstas de temario | 2.743 |
| Mínimo por bloque | 14 |
| Máximo por bloque | 43 |
| Promedio | 25,4 |
| Tamaños distintos | 23 |

> Cada fila cuenta **clases previstas en el temario** (cada una es una ficha con su título y su lugar en la ruta). Escritas y publicadas hay muchas menos: véase el [estado](status.md).

## 📊 Cuántos bloques tienen cada tamaño

| Clases por bloque | Bloques | Cuáles |
|---:|---:|---|
| 14 | 1 | B100 |
| 16 | 2 | B45, B65 |
| 17 | 1 | B43 |
| 18 | 2 | B44, B107 |
| 19 | 1 | B56 |
| 20 | 2 | B01, B09 |
| 21 | 3 | B02, B06, B89 |
| 22 | 9 | B05, B21, B36, B38, B50, B51, B54, B55, B108 |
| 23 | 10 | B11, B39, B40, B46, B62, B66, B69, B74, B75, B84 |
| 24 | 13 | B07, B08, B12, B15, B17, B22, B34, B52, B58, B59, B67, B71, B99 |
| 25 | 10 | B10, B19, B28, B47, B60, B61, B70, B73, B95, B97 |
| 26 | 18 | B04, B14, B20, B27, B31, B33, B35, B37, B41, B48, B49, B53, B80, B83, B85, B90, B96, B98 |
| 27 | 18 | B18, B29, B30, B32, B42, B57, B63, B68, B72, B79, B81, B82, B87, B88, B91, B92, B93, B94 |
| 28 | 5 | B03, B16, B23, B24, B78 |
| 29 | 4 | B26, B64, B76, B77 |
| 30 | 2 | B13, B25 |
| 31 | 1 | B86 |
| 32 | 1 | B101 |
| 37 | 1 | B103 |
| 38 | 1 | B102 |
| 40 | 1 | B105 |
| 41 | 1 | B106 |
| 43 | 1 | B104 |

## 🔎 Lectura honesta de la distribución

Hay 23 tamaños distintos, pero la mayoría se concentra: 78 de 108 bloques (72 %) tienen entre 22 y 27 clases previstas. Los extremos sí responden al tema: B104 Inversiones, preservación y crecimiento patrimonial (43), B106 Seguridad personal, estafas, familia y continuidad patrimonial (41), B105 Monedas digitales, criptoactivos y custodia tecnológica (40), B102 Legislación, impuestos y protección jurídica internacional (38), B103 Banca nacional, internacional y gestión financiera (37) son los más extensos; B100 Proyecto integrador (14), B45 Loterías de Asia y Oceanía (16), B65 Empresas y proveedores (16), B43 Loterías de América (17), B44 Loterías de Europa (18) los más acotados. La concentración central refleja que gran parte del temario tiene un alcance comparable; **no se ha verificado** con revisión experta que cada tamaño sea el óptimo. Si un bloque debería ser más grande o más pequeño, [propónlo](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/issues/new?template=clase.yml).

## 🗂️ Los 108 bloques

«Antes» es el número de fichas de la malla previa; «ahora», las Clases previstas tras la revisión orgánica; «nuevas», las incorporadas con justificación.

| Bloque | Tema | Antes | Ahora | Nuevas | Por qué este tamaño |
|---|---|---:|---:|---:|---|
| [B01](../curriculum/B01/README.md) | Aritmética | 20 | **20** | 10 | La aritmética debe enseñar magnitudes y errores antes de modelar dinero y probabilidades. |
| [B02](../curriculum/B02/README.md) | Álgebra elemental | 20 | **21** | 11 | Separar el lenguaje algebraico de los problemas inversos y de la interpretación gráfica. |
| [B03](../curriculum/B03/README.md) | Funciones y cálculo | 20 | **28** | 18 | El cálculo requiere una cadena de conceptos y una introducción multivariable que será usada en optimización. |
| [B04](../curriculum/B04/README.md) | Álgebra lineal | 20 | **26** | 16 | Ampliar las herramientas para estadística, optimización y circuitos cuánticos, no solo operaciones matriciales. |
| [B05](../curriculum/B05/README.md) | Lógica y demostración | 20 | **22** | 12 | La demostración debe distinguir evidencia empírica y certeza lógica, antes de verificar algoritmos. |
| [B06](../curriculum/B06/README.md) | Conjuntos y relaciones | 20 | **21** | 11 | Las relaciones y cardinalidades fundamentan diseños combinatorios y eventos medibles. |
| [B07](../curriculum/B07/README.md) | Teoría de números | 20 | **24** | 14 | La teoría de números conecta razonamiento discreto con criptografía; no requiere aún criptografía aplicada. |
| [B08](../curriculum/B08/README.md) | Grafos | 20 | **24** | 14 | Modelar relaciones, redes y restricciones con algoritmos verificables. |
| [B09](../curriculum/B09/README.md) | Recurrencias | 20 | **20** | 10 | Diferenciar fórmulas recurrentes, implementación y costos, enlazando a conteo avanzado. |
| [B10](../curriculum/B10/README.md) | Complejidad discreta | 20 | **25** | 15 | La dificultad de cálculo no es igual a la imposibilidad matemática ni predictiva. |
| [B11](../curriculum/B11/README.md) | Conteo básico | 20 | **23** | 13 | Antes de condensar combinaciones, aprender a reconocer qué se cuenta y qué queda fuera. |
| [B12](../curriculum/B12/README.md) | Conteo avanzado | 20 | **24** | 14 | Ampliar métodos de conteo con simetrías, recurrencias y análisis de casos. |
| [B13](../curriculum/B13/README.md) | Cobertura combinatoria | 20 | **30** | 20 | Es el núcleo de cobertura: enseñar definiciones, cotas, construcciones y certificados en profundidad. |
| [B14](../curriculum/B14/README.md) | Condensación combinatoria | 20 | **26** | 16 | Reconstruir el método histórico como hipótesis contrastable, sin confundirlo con predicción o garantía económica. |
| [B15](../curriculum/B15/README.md) | Pruebas combinatorias | 20 | **24** | 14 | Transferir la matemática de cobertura a pruebas de software y configuraciones reales. |
| [B16](../curriculum/B16/README.md) | Probabilidad clásica | 20 | **28** | 18 | La probabilidad necesita axiomas, modelos de azar e independencia explícita antes de cualquier predicción. |
| [B17](../curriculum/B17/README.md) | Probabilidad condicional | 20 | **24** | 14 | Condicionamiento e inferencia requieren ejercicios de tasas base y fallos de interpretación. |
| [B18](../curriculum/B18/README.md) | Variables aleatorias | 20 | **27** | 17 | Las variables aleatorias son objetos matemáticos, no meros números; conectar con simulación y riesgo. |
| [B19](../curriculum/B19/README.md) | Distribuciones discretas | 20 | **25** | 15 | Las distribuciones discretas requieren elección del modelo y supuestos de dependencia. |
| [B20](../curriculum/B20/README.md) | Distribuciones continuas | 20 | **26** | 16 | Distinguir densidad de probabilidad, colas y parámetros mediante modelos continuos. |
| [B21](../curriculum/B21/README.md) | Estadística descriptiva | 20 | **22** | 12 | La descripción de datos debe enseñar robustez y visualización honesta, no solo medidas centrales. |
| [B22](../curriculum/B22/README.md) | Muestreo | 20 | **24** | 14 | El diseño de muestra determina inferencia válida y riesgos de selección. |
| [B23](../curriculum/B23/README.md) | Inferencia frecuentista | 20 | **28** | 18 | Separar estimación, contrastes, decisiones y replicación. |
| [B24](../curriculum/B24/README.md) | Inferencia bayesiana | 20 | **28** | 18 | Profundizar construcción, cálculo y crítica de modelos bayesianos. |
| [B25](../curriculum/B25/README.md) | Regresión y causalidad | 20 | **30** | 20 | La regresión debe distinguir predicción, explicación y causalidad; introducir identificación explícita. |
| [B26](../curriculum/B26/README.md) | Procesos estocásticos | 20 | **29** | 19 | Procesos dependientes exigen separar dinámicas discretas, continuas y filtraciones. |
| [B27](../curriculum/B27/README.md) | Teoremas límite | 20 | **26** | 16 | Los teoremas límite requieren modos de convergencia, hipótesis y contraejemplos. |
| [B28](../curriculum/B28/README.md) | Caos y dinámica | 20 | **25** | 15 | El caos determinista no equivale al azar: explorar dinámicas y observabilidad. |
| [B29](../curriculum/B29/README.md) | Medida y ergodicidad | 20 | **27** | 17 | Formalizar probabilidad sobre espacios generales y corregir la interpretación de largo plazo. |
| [B30](../curriculum/B30/README.md) | Riesgos extremos | 20 | **27** | 17 | Riesgo de cola y extremos requieren modelos, diagnóstico e incertidumbre de extrapolación. |
| [B31](../curriculum/B31/README.md) | Optimización clásica | 20 | **26** | 16 | Separar formulación, geometría, algoritmos y certificados de optimalidad. |
| [B32](../curriculum/B32/README.md) | Optimización discreta | 20 | **27** | 17 | Distinguir algoritmos exactos, aproximados y heurísticos mediante evidencia. |
| [B33](../curriculum/B33/README.md) | Simulación | 20 | **26** | 16 | La simulación no sustituye una prueba: enseñar error, reproducibilidad y eficiencia. |
| [B34](../curriculum/B34/README.md) | Decisiones y utilidad | 20 | **24** | 14 | Conectar incertidumbre con decisiones humanas y no confundir beneficio esperado con garantía. |
| [B35](../curriculum/B35/README.md) | Información y problemas inversos | 20 | **26** | 16 | Separar entropía estadística, información física e identificabilidad de modelos. |
| [B36](../curriculum/B36/README.md) | Orígenes históricos | 20 | **22** | 12 | La historia necesita contexto, fuentes y transición conceptual, no biografías duplicadas. |
| [B37](../curriculum/B37/README.md) | Matemáticos de loterías | 20 | **26** | 16 | Estudiar cada caso separando premio bruto, beneficio, testimonio y evidencia; incorporar fracasos y cambios regulatorios. |
| [B38](../curriculum/B38/README.md) | Matemáticos de casinos | 20 | **22** | 12 | Distinguir estudios de cartas, ruleta, diseño matemático y teoría estratégica. |
| [B39](../curriculum/B39/README.md) | Investigadores de deportes e hípica | 20 | **23** | 13 | La hípica y el deporte requieren verificar resultados fuera de muestra y distinguir investigación de ganancias atribuidas. |
| [B40](../curriculum/B40/README.md) | Métodos históricos y fracasos | 20 | **23** | 13 | Los métodos refutados requieren explicación matemática y análisis de daños, no instrucciones de juego. |
| [B41](../curriculum/B41/README.md) | Loterías: diseño | 20 | **26** | 16 | El diseño de loterías incluye reglas, distribución económica, integridad y protección del público. |
| [B42](../curriculum/B42/README.md) | Loterías de Chile | 20 | **27** | 17 | Chile requiere separar operadores, productos, leyes, fiscalización y datos versionados. |
| [B43](../curriculum/B43/README.md) | Loterías de América | 20 | **17** | 17 | América tiene regímenes nacionales y subnacionales: no basta una ficha por país. |
| [B44](../curriculum/B44/README.md) | Loterías de Europa | 20 | **18** | 18 | Separar regulación nacional, operadores y cooperación multinacional. |
| [B45](../curriculum/B45/README.md) | Loterías de Asia y Oceanía | 20 | **16** | 16 | Separar Asia y Oceanía de África, y distinguir países de regiones administrativas. |
| [B46](../curriculum/B46/README.md) | Casinos y ruleta | 20 | **23** | 13 | Estudiar la ruleta como sistema probabilístico y físico auditado, no como entrenamiento de apuestas. |
| [B47](../curriculum/B47/README.md) | Juegos de cartas | 20 | **25** | 15 | Los juegos de cartas difieren por información, reglas y dependencia; ampliar sin uniformar. |
| [B48](../curriculum/B48/README.md) | Máquinas y juegos electrónicos | 20 | **26** | 16 | Los juegos electrónicos necesitan matemática de premios, RNG, ensayos y protección del consumidor. |
| [B49](../curriculum/B49/README.md) | Casinos digitales | 20 | **26** | 16 | Arquitectura digital con seguridad y controles verificables, sin conexión a operadores comerciales. |
| [B50](../curriculum/B50/README.md) | Economía de casinos | 20 | **22** | 12 | La economía debe explicar ingresos, pasivos y costos sin confundir margen y beneficio. |
| [B51](../curriculum/B51/README.md) | Hípica: estructura | 20 | **22** | 12 | Introducción a la competición hípica, bienestar animal y reglas antes del modelamiento. |
| [B52](../curriculum/B52/README.md) | Datos hípicos | 20 | **24** | 14 | La calidad y temporalidad del dato hípico son condiciones de cualquier estudio. |
| [B53](../curriculum/B53/README.md) | Modelos hípicos | 20 | **26** | 16 | Estudiar ranking, incertidumbre y calibración sin generar apuestas recomendadas. |
| [B54](../curriculum/B54/README.md) | Mercados hípicos | 20 | **22** | 12 | Los mercados hípicos de fondos comunes son distintos de cuotas fijas. |
| [B55](../curriculum/B55/README.md) | Auditoría hípica | 20 | **22** | 12 | Auditoría hípica debe proteger integridad, datos y bienestar, sin acusar desde anomalías. |
| [B56](../curriculum/B56/README.md) | Deportes: datos | 20 | **19** | 18 | Cada deporte tiene reglas, unidades y estructura de datos propias; ampliar a modalidades omitidas. |
| [B57](../curriculum/B57/README.md) | Modelos deportivos | 20 | **27** | 17 | Modelos deportivos necesitan separar distribución, evaluación y calibración fuera de muestra. |
| [B58](../curriculum/B58/README.md) | Eventos en vivo | 20 | **24** | 14 | Los eventos en vivo son un problema de ingeniería temporal y auditoría, no de ejecución comercial. |
| [B59](../curriculum/B59/README.md) | eSports y virtuales | 20 | **24** | 14 | Diferenciar competiciones humanas, simulaciones virtuales y aleatoriedad certificada. |
| [B60](../curriculum/B60/README.md) | Mercados de predicción | 20 | **25** | 15 | Investigar agregación de creencias y diseño de mercados, separando legalidad y calidad informativa. |
| [B61](../curriculum/B61/README.md) | Matemática de operadores | 20 | **25** | 15 | Distinguir métricas teóricas de juego, observadas y contables; mostrar impacto de reglas sobre consumidores. |
| [B62](../curriculum/B62/README.md) | Economía de plataformas | 20 | **23** | 13 | La plataforma no es solo motor matemático: costos, gobernanza y externalidades. |
| [B63](../curriculum/B63/README.md) | Gestión de riesgo institucional | 20 | **27** | 17 | Gestión de riesgo institucional requiere modelos, controles y supervisión independiente. |
| [B64](../curriculum/B64/README.md) | Teoría de juegos | 20 | **29** | 19 | La teoría de juegos requiere matemática de información imperfecta, repetición y mecanismos. |
| [B65](../curriculum/B65/README.md) | Empresas y proveedores | 20 | **16** | 13 | Investigar empresas como sistemas de roles y fuentes verificables, sin atribuir algoritmos privados. |
| [B66](../curriculum/B66/README.md) | Psicología del azar | 20 | **23** | 13 | El comportamiento humano requiere mecanismos cognitivos, evidencia y límites de diagnóstico. |
| [B67](../curriculum/B67/README.md) | Economía conductual | 20 | **24** | 14 | Economía conductual requiere teorías alternativas, experimentos y bienestar, no técnicas persuasivas. |
| [B68](../curriculum/B68/README.md) | Psicometría | 20 | **27** | 17 | Psicometría exige evidencia de fiabilidad y validez, y límites éticos de uso. |
| [B69](../curriculum/B69/README.md) | Diseño digital responsable | 20 | **23** | 13 | Evaluar interfaces desde autonomía y protección; no diseñar mecanismos de explotación conductual. |
| [B70](../curriculum/B70/README.md) | Impacto social y salud | 20 | **25** | 15 | La dimensión social necesita prevención, evidencia epidemiológica y acceso a apoyo. |
| [B71](../curriculum/B71/README.md) | Arquitectura de software | 20 | **24** | 14 | Arquitectura transferible a sistemas científicos y transaccionales, con decisiones justificadas. |
| [B72](../curriculum/B72/README.md) | Datos e ingeniería | 20 | **27** | 17 | La ingeniería de datos debe cubrir calidad, temporalidad, trazabilidad y reproducción. |
| [B73](../curriculum/B73/README.md) | Sistemas transaccionales | 20 | **25** | 15 | El dinero sintético y los eventos requieren integridad contable y seguridad transaccional. |
| [B74](../curriculum/B74/README.md) | Infraestructura | 20 | **23** | 13 | La infraestructura necesita perfiles de ejecución, costos y recuperación, no despliegues obligatorios. |
| [B75](../curriculum/B75/README.md) | Interfaces educativas | 20 | **23** | 13 | El portal debe convertir la investigación en una experiencia pedagógica accesible. |
| [B76](../curriculum/B76/README.md) | Aprendizaje automático | 20 | **29** | 19 | Introducción rigurosa a ML con modelos simples, evaluación y reproducibilidad antes de redes. |
| [B77](../curriculum/B77/README.md) | Evaluación predictiva | 20 | **29** | 19 | Un modelo útil requiere evaluación adecuada a la pregunta, calibración y prevención de fuga. |
| [B78](../curriculum/B78/README.md) | IA avanzada | 20 | **28** | 18 | Separar arquitecturas, tareas, limitaciones y costo real; profundizar series temporales. |
| [B79](../curriculum/B79/README.md) | Aprendizaje por refuerzo | 20 | **27** | 17 | RL debe enseñar decisiones secuenciales y limitaciones de evaluación, en simuladores neutrales. |
| [B80](../curriculum/B80/README.md) | Agentes de investigación | 20 | **26** | 16 | Los agentes deben ser instrumentos científicos auditables, no ejecutores de decisiones financieras. |
| [B81](../curriculum/B81/README.md) | Descubrimiento algorítmico | 20 | **27** | 17 | La IA puede descubrir algoritmos, pero cada resultado exige prueba, benchmark y contraejemplos. |
| [B82](../curriculum/B82/README.md) | Razonamiento matemático | 20 | **27** | 17 | Demostración formal no es generación de texto; profundizar lenguaje, certificados y verificación. |
| [B83](../curriculum/B83/README.md) | Regresión simbólica | 20 | **26** | 16 | Regresión simbólica debe distinguir descubrimiento de una ley y ajuste accidental. |
| [B84](../curriculum/B84/README.md) | IA adversarial y robustez | 20 | **23** | 13 | Robustez y seguridad experimental deben estudiar errores y defensas en entornos propios. |
| [B85](../curriculum/B85/README.md) | Ciencia autónoma supervisada | 20 | **26** | 16 | La ciencia asistida exige controles de independencia, falsabilidad y evaluación de evidencia. |
| [B86](../curriculum/B86/README.md) | Fundamentos cuánticos | 20 | **31** | 21 | Computación cuántica exige álgebra compleja, medición y circuitos antes de algoritmos. |
| [B87](../curriculum/B87/README.md) | Algoritmos cuánticos | 20 | **27** | 17 | Evaluar complejidad de consultas, preparación de estados y ventajas bajo supuestos explícitos. |
| [B88](../curriculum/B88/README.md) | Optimización cuántica | 20 | **27** | 17 | Optimización cuántica exige formular problemas, medir calidad y comparar con solvers clásicos. |
| [B89](../curriculum/B89/README.md) | IA cuántica | 20 | **21** | 11 | IA cuántica requiere comparación justa, costo de codificación y validación en dispositivos pequeños. |
| [B90](../curriculum/B90/README.md) | Aleatoriedad y futuro cuántico | 20 | **26** | 16 | Distinguir aleatoriedad cuántica, extracción y seguridad poscuántica sin exagerar capacidades. |
| [B91](../curriculum/B91/README.md) | Seguridad informática | 20 | **27** | 17 | Seguridad de sistemas propios desde diseño, operación y respuesta, sin instrucciones de abuso. |
| [B92](../curriculum/B92/README.md) | Criptografía | 20 | **27** | 17 | Criptografía requiere distinguir confidencialidad, autenticidad, entropía y migración. |
| [B93](../curriculum/B93/README.md) | Auditoría de aleatoriedad | 20 | **27** | 17 | La auditoría de azar exige modelos nulos, potencia estadística y límites de certificación. |
| [B94](../curriculum/B94/README.md) | Integridad y antifraude | 20 | **27** | 17 | Antifraude requiere evidencia, controles institucionales y protección contra acusaciones infundadas. |
| [B95](../curriculum/B95/README.md) | Certificación y estándares | 20 | **25** | 15 | Certificar no es demostrar ausencia de fallos; distinguir normas, auditoría y responsabilidades. |
| [B96](../curriculum/B96/README.md) | Derecho comparado | 20 | **26** | 16 | Derecho comparado exige fuentes primarias, competencia territorial y vigencia, no generalizaciones. |
| [B97](../curriculum/B97/README.md) | Contramedidas y política pública | 20 | **25** | 15 | No atribuir reformas a ganadores sin prueba causal; analizar objetivos y consecuencias reales. |
| [B98](../curriculum/B98/README.md) | Ética y metodología | 20 | **26** | 16 | La metodología y ética deben formar competencias transversales desde el inicio. |
| [B99](../curriculum/B99/README.md) | Observatorio científico | 20 | **24** | 14 | El observatorio necesita vigilancia científica trazable y revisiones de vigencia, no actualización automática sin pruebas. |
| [B100](../curriculum/B100/README.md) | Proyecto integrador | 20 | **14** | 14 | El proyecto integrador debe elegir un problema y demostrar resultados; no obligar IA o cuántica sin razón. |
| [B101](../curriculum/B101/README.md) | Gestión inmediata después de ganar un premio | 20 | **32** | 12 | Añadir gestión documental, decisiones reversibles, protección y contingencias posteriores al cobro. |
| [B102](../curriculum/B102/README.md) | Legislación, impuestos y protección jurídica internacional | 20 | **38** | 18 | La complejidad jurídica depende del tipo de premio, residencia, jurisdicción y patrimonio; ampliar casos y controles. |
| [B103](../curriculum/B103/README.md) | Banca nacional, internacional y gestión financiera | 20 | **37** | 17 | El riesgo de banca exige separar productos, derechos, garantías, contrapartes y operaciones internacionales. |
| [B104](../curriculum/B104/README.md) | Inversiones, preservación y crecimiento patrimonial | 20 | **43** | 23 | La preservación patrimonial requiere matemática financiera, diversificación, gobernanza y escenarios de largo plazo. |
| [B105](../curriculum/B105/README.md) | Monedas digitales, criptoactivos y custodia tecnológica | 20 | **40** | 20 | Los activos digitales necesitan distinguir naturaleza jurídica, custodia, seguridad, volatilidad y fiscalidad. |
| [B106](../curriculum/B106/README.md) | Seguridad personal, estafas, familia y continuidad patrimonial | 20 | **41** | 21 | La seguridad patrimonial es física, digital, familiar, psicológica y jurídica; requiere protocolos verificables y asistencia profesional. |
| [B107](../curriculum/B107/README.md) | Loterías de África y Oriente Medio | 0 | **18** | 18 | África y Oriente Medio estaban ausentes o mal ubicados en Asia/Oceanía; requieren bloque propio y evidencia local. |
| [B108](../curriculum/B108/README.md) | Cálculo científico y reproducibilidad numérica | 0 | **22** | 22 | Faltaba cálculo científico reproducible: las simulaciones, IA y cuántica dependen de precisión numérica y experimentación. |

## 🧭 Cómo se decide el tamaño

Un tema que no justifica 5.000 palabras sustantivas se integra en otra clase compatible; uno que exige más profundidad se divide en clases con objetivos realmente distintos. Se preservan los 2.120 identificadores históricos y las 1.056 redirecciones (150 en [aliases](../curriculum/aliases.json) para B01–B15 y 906 fichas fusionadas de B16–B108 recogidas en [alias-clases](../curriculum/alias-clases.json), junto con el mapa de renumeración consecutiva). Si la investigación aconseja ampliar, fusionar o mover unidades, se hace con migración documentada y se regenera esta página. Véanse la [revisión curricular](revision-curricular.md) y las [rutas](RUTAS_DE_APRENDIZAJE.md).

<!-- pie:inicio -->
---

<div align="center">

**Define · calcula · simula · verifica · interpreta · duda**

**[Inicio](../README.md)** · **[Currículo](../curriculum/README.md)** · **[Rutas](../docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](../docs/GLOSARIO.md)** · **[Fuentes](../docs/FUENTES.md)** · **[Estado](../docs/status.md)** ·
**[Cambios](../CHANGELOG.md)** · **[Contribuir](../CONTRIBUTING.md)** · **[Seguridad](../SECURITY.md)** ·
**[Ayuda](../SUPPORT.md)** · **[Licencias](../LICENSING_AUDIT.md)**

<br>

Programa de estudio e investigación. No es un servicio de apuestas, de asesoría financiera ni de predicción de sorteos.

**¿Te resulta útil? ⭐ Dale una estrella al repositorio.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program?style=social)](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program?style=social)](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 📐 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
