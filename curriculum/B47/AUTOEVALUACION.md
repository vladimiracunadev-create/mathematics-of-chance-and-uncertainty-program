<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B47

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1564 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1564-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B46 Casinos y ruleta](../B46/README.md) · [↩ Volver a la guía del bloque B47](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B48 Máquinas y juegos electrónicos →](../B48/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B47](../../assets/diagramas/paginas/curriculum_b47_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta, a mano y sin ayuda, y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python. Todas las cantidades de dinero, pagos o fichas son ficticias.

### Pregunta 1

¿Cuántas manos distintas de cinco cartas hay en una baraja de 52 cartas, sin tener en cuenta el orden? ¿Cuántas formas hay de recibir cinco cartas teniendo en cuenta el orden?

**Respuesta**: sin orden hay $\binom{52}{5} = 2.598.960$ manos. Con orden hay $52 \times 51 \times 50 \times 49 \times 48 = 311.875.200$ listas. La segunda cifra es 120 veces la primera, porque cada mano se puede ordenar de $5! = 120$ maneras. Verificación: `comb(52,5)` da 2.598.960 y `120*comb(52,5)` da 311.875.200.

### Pregunta 2

Calcula la probabilidad de que las dos primeras cartas de una baraja bien mezclada sean ases, con reemplazo y sin reemplazo. ¿Cuál es menor y por qué?

**Respuesta**: con reemplazo es $(4/52)^2 = 1/169 \approx 0{,}59\ \%$. Sin reemplazo es $\frac{4}{52}\cdot\frac{3}{51} = 1/221 \approx 0{,}45\ \%$. La segunda es menor porque, tras sacar un as y quedárselo, quedan solo tres ases entre cincuenta y una cartas. Verificación con fracciones exactas: `Fraction(4,52)*Fraction(3,51)` da 1/221.

### Pregunta 3

Sin mirar la primera carta, ¿cuál es la probabilidad de que la segunda carta de una baraja mezclada sea un as? ¿Por qué no es $3/51$?

**Respuesta**: es $1/13$, igual que para la primera carta. Se obtiene con la probabilidad total: $\frac{4}{52}\cdot\frac{3}{51}+\frac{48}{52}\cdot\frac{4}{51} = \frac{204}{2652} = \frac{1}{13}$. El valor $3/51$ solo vale si sabes que la primera carta fue un as. Sin esa información, hay que promediar los dos casos posibles. La idea de fondo es la simetría: nada distingue la segunda posición de la primera mientras no mires.

### Pregunta 4

Cuenta cuántas manos de cinco cartas son un póker (cuatro cartas del mismo rango) y qué proporción del total representan.

**Respuesta**: se elige el rango de las cuatro cartas, 13 formas, y la quinta carta entre las 48 restantes. Resultan $13 \times 48 = 624$ manos. La proporción es $624/2.598.960 \approx 0{,}00024$, es decir, aproximadamente 0,024 %, una de cada 4.165 manos. Verificación: `13*48` da 624.

### Pregunta 5

Cuenta las manos de cinco cartas que son un full (un trío y una pareja de rangos distintos).

**Respuesta**: rango del trío, 13 formas; palos del trío, $\binom{4}{3} = 4$; rango de la pareja entre los 12 restantes, 12 formas; palos de la pareja, $\binom{4}{2} = 6$. Total: $13 \times 4 \times 12 \times 6 = 3.744$ manos. Verificación: `13*4*12*6` da 3.744.

### Pregunta 6

Comprueba que los seis patrones de rango (cinco rangos distintos, una pareja, doble pareja, trío, full y póker) suman todas las manos. Los recuentos son 1.317.888; 1.098.240; 123.552; 54.912; 3.744 y 624.

**Respuesta**: $1.317.888 + 1.098.240 = 2.416.128$; más 123.552 da 2.539.680; más 54.912 da 2.594.592; más 3.744 da 2.598.336; más 624 da 2.598.960, que es el total. Que la suma coincida confirma que las categorías no se solapan y que no falta ninguna. Verificación: la suma en Python da 2.598.960.

### Pregunta 7

En el blackjack con una baraja, ¿cuál es la probabilidad de que las dos primeras cartas sean un as y una carta de valor diez? ¿Y con ocho barajas?

**Respuesta**: con una baraja hay 4 ases y 16 cartas de valor diez. La probabilidad es $\frac{2\times 4\times 16}{52\times 51} = \frac{32}{663} \approx 0{,}0483$. Con ocho barajas hay 32 ases, 128 cartas de valor diez y 416 cartas: $\frac{2\times 32\times 128}{416\times 415} = \frac{256}{5395} \approx 0{,}0475$. La diferencia, pequeña, procede de la dependencia entre extracciones. Verificación con `Fraction` da 32/663 y 256/5395.

### Pregunta 8

En el baccarat, con una baraja y dos cartas, ¿cuál es la probabilidad de que el total (módulo diez) sea nueve? Recuerda que las cartas de valor diez y las figuras cuentan cero.

**Respuesta**: hay $52 \times 51 = 2.652$ parejas ordenadas de cartas distintas. De ellas, 256 dan total nueve. La probabilidad es $256/2652 \approx 0{,}0965$, algo más de un 9,6 %. Verificación: un recuento de todas las parejas con `(v[i]+v[j]) % 10 == 9` da 256.

### Pregunta 9

Ves cinco cartas, cuatro de ellas del mismo palo. De las 47 cartas que no ves, nueve son de ese palo. ¿Cuál es la probabilidad de que la próxima carta sea de ese palo? ¿Y de que al menos una de las dos próximas lo sea?

**Respuesta**: con una carta, $9/47 \approx 0{,}1915$. Con dos, es más fácil calcular el complementario. Hay $\binom{47}{2} = 1.081$ parejas y $\binom{38}{2} = 703$ no contienen ninguna de las nueve. La probabilidad es $1 - 703/1081 = 378/1081 \approx 0{,}3497$. No es el doble de la primera porque los dos intentos no son independientes y sus sucesos se solapan. Verificación: `1-comb(38,2)/comb(47,2)` da 0,3497.

### Pregunta 10

Un algoritmo de mezcla de tres cartas intercambia cada posición con otra elegida al azar entre las tres. ¿Por qué no puede ser uniforme?

**Respuesta**: genera $3^3 = 27$ caminos igualmente probables y hay $3! = 6$ órdenes finales. Una mezcla uniforme exigiría que cada orden recibiera $27/6 = 4{,}5$ caminos, pero los caminos son números enteros. Al enumerarlos, tres órdenes reciben 5 caminos y tres reciben 4, así que algunos órdenes son un 25 % más probables que otros. El algoritmo de Fisher y Yates usa 6 caminos y es uniforme. Verificación: una enumeración de los 27 caminos da cinco, cinco, cinco, cuatro, cuatro y cuatro.

### Pregunta 11

Se simulan 200.000 manos de cinco cartas y se observa una frecuencia de 0,4220 de «una pareja exacta». El valor exacto es 0,42257. ¿Es sospechosa la diferencia?

**Respuesta**: no. La diferencia es de unos 0,0005. El error típico es $\sqrt{p(1-p)/n} = \sqrt{0{,}4226 \times 0{,}5774/200.000} \approx 0{,}0011$. La diferencia es menor que un error típico, así que el resultado es compatible con el valor exacto. Haría falta una diferencia de varios errores típicos para sospechar un fallo en el código.

### Pregunta 12

Un mazo supera una prueba de ji cuadrado sobre la posición de una carta marcada. ¿Se puede concluir que la mezcla es uniforme?

**Respuesta**: no. Una prueba solo detecta ciertos tipos de defecto. Aprobar quiere decir que no se encontró problema con ese método, no que no exista. Para afirmar uniformidad hay que razonar sobre el algoritmo o el procedimiento de mezcla, como en el recuento de caminos de la pregunta anterior, y complementar con varias pruebas distintas.

### Pregunta 13

Un equilibrio de Nash, ¿garantiza que un jugador gane? Explica en pocas líneas.

**Respuesta**: no. Un equilibrio es un conjunto de estrategias tal que nadie puede mejorar cambiando solo la suya. Asegura que la estrategia no es explotable, pero el resultado esperado de un jugador en equilibrio puede ser neutro o incluso desfavorable por las reglas del juego. Es una garantía de no ser previsible, no de ganar.

### Pregunta 14

Un amigo dice: «llevan diez cartas sin salir ases, así que el siguiente tiene que ser as». ¿Qué respondes?

**Respuesta**: que ningún suceso «tiene que» ocurrir. Lo que sí es cierto es que, al no haber salido ases, quedan los cuatro en menos cartas, y la probabilidad condicional de que la próxima sea un as es $4/42 \approx 0{,}095$ si se han visto diez cartas sin ases, frente a $4/52 \approx 0{,}077$ al principio. Es una subida real, pero pequeña, y no es una certeza. Confundir ese ajuste con una «compensación» es la falacia del jugador. Verificación: `4/42` da 0,0952.

<!-- pie:inicio -->
---

<div align="center">

**[← B46 Casinos y ruleta](../B46/README.md) · [↩ Volver a la guía del bloque B47](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B48 Máquinas y juegos electrónicos →](../B48/README.md)**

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
