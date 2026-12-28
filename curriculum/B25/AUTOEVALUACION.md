<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B25

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1025 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1025-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B24 Inferencia bayesiana](../B24/README.md) · [↩ Volver a la guía del bloque B25](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B26 Procesos estocásticos →](../B26/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B25](../../assets/diagramas/paginas/curriculum_b25_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, con lápiz y papel, y solo después lee la respuesta. Los datos son ficticios o simulados con semilla fija, y las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Con X = 1, 2, 3, 4, 5 e Y = 2, 4, 5, 4, 5, calcula la pendiente y la ordenada de la recta de mínimos cuadrados.

**Respuesta**: las medias son 3 y 4. La suma de productos de desviaciones es 6 y la suma de cuadrados de las desviaciones de X es 10, así que la pendiente es 0,6. La ordenada es 4 − 0,6·3 = 2,2. Verificación: el código del ejemplo guiado 1 devuelve 0,6 y 2,2.

### Pregunta 2

Para la recta anterior, calcula los residuos, su suma y el R².

**Respuesta**: las predicciones son 2,8; 3,4; 4,0; 4,6 y 5,2, y los residuos son −0,8; 0,6; 1,0; −0,6 y −0,2. Suman cero. La suma de sus cuadrados es 2,4 y la suma de cuadrados total es 6,0, de modo que R² = 1 − 2,4/6 = 0,6. Es decir, la recta explica el 60 % de la variación de Y en la muestra.

### Pregunta 3

¿Por qué los residuos de una regresión con ordenada suman cero y no están correlacionados con X?

**Respuesta**: porque mínimos cuadrados es una proyección. La predicción es el punto del subespacio generado por las columnas del modelo más cercano a Y, y el residuo queda perpendicular a ese subespacio. Perpendicular a la columna de unos significa que los residuos suman cero, y perpendicular a la columna de X significa que su producto escalar con X es cero. Verificación: −0,8·1 + 0,6·2 + 1,0·3 − 0,6·4 − 0,2·5 = 0.

### Pregunta 4

Un modelo predice muy bien pero su pendiente es 0,6. ¿Puedes afirmar que aumentar X en una unidad aumentará Y en 0,6? Justifica.

**Respuesta**: no. Una pendiente describe una comparación entre unidades con distinto X en la muestra. Para leerla como efecto de una intervención hace falta que esa comparación sea justa, es decir, que no haya confusores sin controlar, y eso no lo garantiza el ajuste. Predecir bien y estimar un efecto causal son objetivos distintos con criterios distintos.

### Pregunta 5

Los totales de un tratamiento ficticio muestran 58 recuperados de 100 tratados y 70 de 100 no tratados. Dentro de cada nivel de gravedad, el tratado se recupera más. ¿Qué explica la contradicción y cuál es la comparación justa si la mezcla estándar es mitad leves y mitad graves?

**Respuesta**: la gravedad es un confusor: los graves reciben más el tratamiento y se recuperan menos. Entre los leves, 90 % frente a 80 %; entre los graves, 50 % frente a 30 %. Estandarizando, el tratado tiene 0,5·0,9 + 0,5·0,5 = 0,70 y el no tratado 0,5·0,8 + 0,5·0,3 = 0,55, una ventaja de 15 puntos porcentuales. Solo es válido si la gravedad precede al tratamiento y no es consecuencia de él.

### Pregunta 6

En una simulación, Z causa X (con peso 1,5) y causa Y (con peso 3), y X causa Y con peso 2. ¿Qué pendiente esperas al regresar Y sobre X sin Z, si Z y el ruido de X son normales estándar? Compárala con el valor simulado 3,39.

**Respuesta**: el sesgo es el efecto de Z sobre Y por cov(X,Z)/var(X). Aquí cov(X,Z) = 1,5 y var(X) = 2,25 + 1 = 3,25. La pendiente esperada es 2 + 3·1,5/3,25 ≈ 3,38. La simulación dio 3,39, así que coincide. Al incluir Z, los coeficientes simulados fueron 2,00 y 2,99, cerca de los verdaderos 2 y 3.

### Pregunta 7

X e Y son independientes y C = X + Y + ruido. Si se añade C como control, ¿qué le pasa al coeficiente de X? ¿Por qué?

**Respuesta**: sale negativo, unos −0,50 en la simulación, aunque sin C era cercano a 0,01. C es un colisionador: recibe flechas de X y de Y. Condicionar por C crea una asociación entre sus causas, porque a C fijo, un X bajo exige un Y alto. Por eso conviene no ajustar por efectos comunes. Filtrar la muestra por C > 1 produjo una pendiente de −0,32.

### Pregunta 8

Clasifica cada caso como confusor, mediador o colisionador: (a) la edad influye en tomar un fármaco y en enfermar; (b) el fármaco reduce la presión y la presión reduce el riesgo; (c) la admisión a un programa depende tanto del talento como del esfuerzo.

**Respuesta**: (a) confusor, porque la edad es causa común de exposición y desenlace; se ajusta. (b) mediador, la presión es un paso del efecto del fármaco; no se ajusta si se busca el efecto total. (c) colisionador, la admisión recibe flechas del talento y del esfuerzo; condicionar por ella, por ejemplo mirando solo a los admitidos, crea una relación espuria entre talento y esfuerzo.

### Pregunta 9

Con una probabilidad de 0,3 en el grupo expuesto y de 0,1 en el no expuesto, calcula el riesgo relativo, el odds ratio y el coeficiente de una regresión logística con la exposición como única variable.

**Respuesta**: el riesgo relativo es 0,3/0,1 = 3. Las razones de probabilidades son 0,3/0,7 ≈ 0,43 y 0,1/0,9 ≈ 0,11, y su cociente es el odds ratio ≈ 3,86. El coeficiente logístico es su logaritmo natural, ≈ 1,35. Se parecen cuando el evento es raro, pero aquí no lo es, y el odds ratio exagera frente al riesgo relativo.

### Pregunta 10

¿Cuánto vale la probabilidad si el logit es −2, 0, 1 y 2? ¿Qué enseña eso sobre interpretar coeficientes logísticos?

**Respuesta**: los valores son aproximadamente 0,12; 0,50; 0,73 y 0,88. Un mismo cambio en el logit mueve la probabilidad más en el centro que en los extremos: un paso de −2 a −1 sube la probabilidad unos 0,15 (de 0,12 a 0,27), mientras que un paso de 0 a 1 la sube unos 0,23 (de 0,50 a 0,73). Por eso un coeficiente no es un cambio fijo de probabilidad; depende del punto de partida.

### Pregunta 11

Un grupo expuesto tiene 45 eventos en 1.500 personas-año y uno no expuesto 30 en 2.000 personas-año. Calcula las tasas y la razón de tasas. ¿Qué coeficiente tendría una regresión de Poisson?

**Respuesta**: las tasas son 45/1.500 = 0,030 y 30/2.000 = 0,015 por persona-año. La razón de tasas es 2. En la regresión de Poisson con enlace logarítmico y el tiempo de exposición como desplazamiento, el coeficiente de la exposición es ln 2 ≈ 0,693.

### Pregunta 12

¿Qué es la sobredispersión y qué consecuencia tiene si se ignora?

**Respuesta**: es una varianza de los conteos mayor que su media, cuando el modelo de Poisson supone que son iguales. Si se ignora, los errores estándar resultan demasiado pequeños, y se declaran significativos efectos que no lo son. Salidas habituales son el modelo binomial negativo y los errores estándar robustos.

### Pregunta 13

Con los cinco datos de la pregunta 1, la pendiente de mínimos cuadrados es 0,6. ¿Cuánto vale la pendiente de cresta con una penalización de 2? ¿Y de 10? ¿Qué se gana y qué se pierde?

**Respuesta**: con una sola variable centrada, la pendiente penalizada es covarianza dividida entre (varianza + penalización), es decir 6/(10 + λ). Con λ = 2 da 0,5 y con λ = 10 da 0,3. Se gana estabilidad y menos varianza, y se pierde insesgadez: el coeficiente queda encogido hacia cero. Sirve para predecir, no es una estimación honesta de un efecto causal.

### Pregunta 14

Con los cinco datos, la validación cruzada dejando uno fuera da un error cuadrático medio de 1,46 para la recta y de 1,88 para la media. El error de entrenamiento de la recta es 2,4/5 = 0,48. ¿Qué enseña la diferencia?

**Respuesta**: el error de entrenamiento es mucho más optimista que el error en datos no usados para ajustar, 0,48 frente a 1,46. Evaluar un modelo con los mismos datos con que se ajustó lo hace parecer mejor de lo que es. La recta sigue ganando a la media, pero con cinco puntos esa ventaja es frágil.

### Pregunta 15

Un grupo tratado pasa de 10 a 14 y un grupo de control de 9 a 11. Calcula la diferencia en diferencias y di qué supuesto la sustenta.

**Respuesta**: el cambio del tratado es 4, el del control es 2, y la diferencia en diferencias es 2. Se atribuye a la intervención si, sin ella, ambos grupos habrían evolucionado en paralelo. Ese supuesto de tendencias paralelas no se puede probar, pero se puede contrastar con datos de periodos anteriores.

### Pregunta 16

En una simulación con un confusor oculto, la regresión ingenua da 1,76 y el estimador con instrumento da 0,99, siendo 1 el efecto verdadero. ¿Qué tres condiciones debe cumplir el instrumento y por qué falla un instrumento débil?

**Respuesta**: debe influir en X, no tener otra vía hacia Y que no pase por X y no compartir causas con Y. El estimador es la covarianza del instrumento con Y dividida entre su covarianza con X. Si el instrumento mueve poco a X, el denominador es diminuto y el cociente se vuelve inestable y sensible a pequeñas violaciones de las condiciones.

### Pregunta 17

¿Por qué un experimento aleatorizado identifica el efecto promedio y los datos observacionales no, sin supuestos adicionales? Usa las cifras de la simulación: 0,96 frente a 3,46.

**Respuesta**: al asignar el tratamiento por azar, los grupos son comparables en promedio en todo lo demás, medido o no, y la diferencia de medias estima el efecto: 0,96, cerca del 1,0 verdadero. Cuando la asignación depende de una característica oculta que afecta al desenlace, la diferencia de medias mezcla efecto y diferencia previa: 3,46. Ajustando por esa característica, si estuviera medida, se vuelve a 1,02.

### Pregunta 18

Explica en dos o tres frases la diferencia entre un estimando predictivo y uno causal, con un ejemplo.

**Respuesta**: un estimando predictivo pregunta qué valor esperar de Y dadas ciertas características, y se juzga por el error en datos nuevos. Un estimando causal pregunta cuánto cambiaría Y si se interviniera sobre X, y se juzga por la plausibilidad de sus supuestos de identificación. Predecir quién abandonará un servicio es lo primero; decidir a quién ofrecerle un incentivo exige saber a quién cambia el incentivo, que es lo segundo.

<!-- pie:inicio -->
---

<div align="center">

**[← B24 Inferencia bayesiana](../B24/README.md) · [↩ Volver a la guía del bloque B25](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B26 Procesos estocásticos →](../B26/README.md)**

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
