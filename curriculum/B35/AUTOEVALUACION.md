<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B35

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2043 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2043-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B34 Decisiones y utilidad](../B34/README.md) · [↩ Volver a la guía del bloque B35](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B36 Orígenes históricos →](../B36/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B35](../../assets/diagramas/paginas/curriculum_b35_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y con la menor ayuda posible, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python.

### Pregunta 1

Calcula la entropía, en bits, de una moneda que sale cara con probabilidad 0,9 y cruz con 0,1. ¿Por qué es menor que la de una moneda equilibrada?

**Respuesta**: la entropía es 0,9·log₂(1/0,9) + 0,1·log₂(1/0,1), que da unos 0,137 + 0,332 = 0,469 bits. La moneda equilibrada tiene 1 bit. Es menor porque el resultado es más previsible: casi siempre sale cara y rara vez hay sorpresa. Verificación: `-sum(x*log2(x) for x in [.9,.1])` da 0,469.

### Pregunta 2

Con p = (0,5; 0,25; 0,125; 0,125) y q uniforme de cuatro resultados, calcula H(p), la entropía cruzada H(p, q) y la KL D(p‖q).

**Respuesta**: H(p) = 0,5·1 + 0,25·2 + 0,125·3 + 0,125·3 = 1,75 bits. Bajo q cada resultado cuesta 2 bits, así que H(p, q) = 2. La KL es la diferencia, 0,25 bits. Verificación: el código da 1,75, 2,0 y 0,25.

### Pregunta 3

¿Es simétrica la divergencia KL? Compruébalo con p = (0,9; 0,1) y q = (0,5; 0,5).

**Respuesta**: no. D(p‖q) = 0,9·log₂(0,9/0,5) + 0,1·log₂(0,1/0,5), unos 0,531 bits. D(q‖p) = 0,5·log₂(0,5/0,9) + 0,5·log₂(0,5/0,1), unos 0,737 bits. Los dos sentidos dan valores distintos, por lo que la KL no es una distancia.

### Pregunta 4

Dos bits X e Y coinciden con probabilidad 0,8 y cada uno es equilibrado. Calcula la información mutua.

**Respuesta**: la distribución conjunta es (0,4; 0,1; 0,1; 0,4), con entropía conjunta de unos 1,722 bits. Como H(Y) = 1, la entropía condicional H(X | Y) vale 0,722. Entonces I(X; Y) = H(X) − H(X | Y) = 1 − 0,722 = 0,278 bits. Verificación: la suma de p·log₂(p/(px·py)) da 0,278.

### Pregunta 5

Un amigo dice: «si dos variables tienen correlación cero, su información mutua es cero». ¿Es correcto?

**Respuesta**: no. La correlación detecta solo dependencia lineal. Una variable simétrica alrededor de cero y su cuadrado pueden tener correlación nula y, sin embargo, el cuadrado queda totalmente determinado por la variable, lo que implica información mutua positiva. Lo que sí es cierto es la inversa: si las variables son independientes, la información mutua es cero.

### Pregunta 6

Cuatro símbolos con probabilidades 0,4; 0,3; 0,2 y 0,1 se codifican con longitudes 1, 2, 3 y 3. ¿Es un código de prefijo posible? ¿Cuál es su longitud media y cómo se compara con la entropía?

**Respuesta**: la suma de 2 elevado a menos cada longitud es 0,5 + 0,25 + 0,125 + 0,125 = 1, así que es posible. La longitud media es 0,4·1 + 0,3·2 + 0,2·3 + 0,1·3 = 1,9 bits. La entropía es unos 1,846, y 1,846 ≤ 1,9, como exige el teorema de codificación. Verificación: el algoritmo de Huffman da exactamente esas longitudes.

### Pregunta 7

Calcula la capacidad de un canal binario simétrico con probabilidad de error 0,1 e interpreta el resultado.

**Respuesta**: la capacidad es 1 − H(0,1) = 1 − 0,469 = unos 0,531 bits por uso. Significa que, con una codificación adecuada, se puede enviar de forma fiable hasta cerca de 0,53 bits útiles por cada bit físico transmitido. Por encima de ese ritmo es imposible lograr un error arbitrariamente pequeño.

### Pregunta 8

Dos canales binarios simétricos idénticos, cada uno con error 0,1, se ponen en cadena. ¿Cuál es la probabilidad total de error y qué dice la desigualdad de procesamiento?

**Respuesta**: el bit llega mal si falla exactamente uno de los dos canales: 2·0,1·0,9 = 0,18. La capacidad del canal compuesto es 1 − H(0,18), unos 0,320 bits, menor que los 0,531 de uno solo. Concuerda con la desigualdad de procesamiento: el segundo canal no puede crear información que el primero perdió.

### Pregunta 9

Con 100 lanzamientos de una moneda cuya probabilidad de cara es 0,3, ¿cuál es la varianza mínima que permite la cota de Cramér-Rao para un estimador sin sesgo de esa probabilidad?

**Respuesta**: la información de Fisher por lanzamiento es 1/(0,3·0,7) = 4,76. Con 100 lanzamientos, la total es unos 476,2. La cota es su inverso: 0,0021, o sea, una desviación típica mínima de unos 0,046. Verificación: `0.3*0.7/100` da 0,0021.

### Pregunta 10

Resuelve x₁ + x₂ = 2 y x₁ + 1,0001·x₂ = 2,0001, y luego cambia el segundo término a 2,0002. ¿Qué observas y cómo se llama el fenómeno?

**Respuesta**: la primera solución es (1, 1). Con 2,0002, al restar las ecuaciones queda 0,0001·x₂ = 0,0002, así que x₂ = 2 y x₁ = 0, es decir, (0, 2). Un cambio de una diezmilésima en un dato mueve la solución en una unidad entera. Es un problema mal condicionado: su número de condición es unos 40 002.

### Pregunta 11

¿Qué diferencia hay entre un problema no identificable y uno mal condicionado? Pon un ejemplo de cada uno.

**Respuesta**: en un problema no identificable, parámetros distintos producen exactamente los mismos datos, así que ni con datos perfectos hay una respuesta única; por ejemplo, observar solo el producto a·b = 6. En un mal condicionado hay una única solución, pero el ruido se amplifica mucho; por ejemplo, el sistema de la pregunta anterior. Al primero se lo corrige cambiando el modelo o los experimentos, y al segundo, regularizando o midiendo mejor.

### Pregunta 12

Con prior normal de media 0 y desviación 1, ruido de desviación 0,5 y un dato y = 1,2, ¿cuáles son la media y la desviación de la posterior? ¿Qué λ de Tikhonov da la misma estimación?

**Respuesta**: la precisión del prior es 1 y la del dato 1/0,25 = 4, total 5, luego la varianza posterior es 0,2 y su desviación unos 0,447. La media es 0,2·(1,2/0,25) = 0,96. Con Tikhonov, minimizando (y − θ)² + λθ² con λ = 0,25/1 = 0,25, la solución es θ = 1,2/1,25 = 0,96, la misma.

### Pregunta 13

¿Por qué ninguna inteligencia artificial puede predecir mejor que el azar los resultados de un sorteo genuinamente aleatorio, equiprobable e independiente?

**Respuesta**: porque la entropía condicional de cada resultado dado todo el pasado es igual a su entropía, es decir, el pasado no aporta información alguna sobre el siguiente. Si no hay información que explotar, ningún algoritmo, por potente que sea, puede superar el azar, ni tampoco un ordenador cuántico. Esto no impide encontrar falsas pautas en una muestra corta, que es justo el error que hay que evitar.

<!-- pie:inicio -->
---

<div align="center">

**[← B34 Decisiones y utilidad](../B34/README.md) · [↩ Volver a la guía del bloque B35](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B36 Orígenes históricos →](../B36/README.md)**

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
