<!-- cabecera:inicio -->
<div align="center">

# 📖 Glosario

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2092 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2092-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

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
![Mapa de la página: Glosario](../assets/diagramas/paginas/docs_glosario.svg)
<!-- figura:fin -->

Términos esenciales, con su equivalente en inglés. El glosario extendido de laboratorios está en [`glossary/README.md`](../glossary/README.md); cada clase desarrollada incluye además su glosario bilingüe.

## 🏫 Términos del programa

| Término | English | Qué significa aquí |
|---|---|---|
| Bloque | block | Un tema que agrupa varias clases (B01, B02, …); hay 108 |
| Clase | lesson / class | Un documento de estudio con un objetivo propio; identificada como `B01-C03` |
| Clase prevista | planned lesson | Una ficha del temario, aún sin escribir. Antes se llamaba «unidad» |
| Clase desarrollada | developed lesson | Clase escrita que pasa el validador automático |
| Clase revisada / aprobada | reviewed / approved | Revisada o aprobada por una persona; hoy ninguna |
| Microclase | micro-lesson | Resumen breve con autoevaluación (hay 20) |
| Laboratorio | lab | Experimento reproducible de código (L01–L20) |

## 🔢 Conteo y combinatoria

| Término | English | Definición breve |
|---|---|---|
| Factorial | factorial | `n! = n·(n−1)·…·1`, con `0! = 1`; cuenta las ordenaciones de `n` objetos distintos |
| Permutación | permutation | Ordenación de objetos; importa el orden |
| Combinación | combination | Subconjunto sin orden; `C(n,k) = n! / (k!(n−k)!)` |
| Coeficiente binomial | binomial coefficient | Otro nombre de `C(n,k)` |
| Cobertura | covering | Familia de bloques que contiene cada subconjunto de tamaño `t` al menos una vez |

## 🎲 Probabilidad

| Término | English | Definición breve |
|---|---|---|
| Espacio muestral | sample space | Conjunto de todos los resultados posibles |
| Suceso | event | Subconjunto del espacio muestral |
| Probabilidad clásica | classical probability | Casos favorables sobre casos posibles, si son equiprobables |
| Probabilidad condicional | conditional probability | `P(A\|B) = P(A∩B)/P(B)`, con `P(B) > 0` |
| Independencia | independence | `P(A∩B) = P(A)P(B)` |
| Variable aleatoria | random variable | Función que asigna un número a cada resultado |
| Esperanza | expected value | Promedio ponderado por la probabilidad; `E[X] = Σ x·P(X=x)` |
| Varianza | variance | `Var(X) = E[(X−E[X])²]`; mide la dispersión |
| Ley de los grandes números | law of large numbers | Los promedios muestrales tienden a la esperanza al crecer la muestra |
| Teorema de Bayes | Bayes' theorem | `P(A\|B) = P(B\|A)P(A)/P(B)` |

## 📊 Estadística

| Término | English | Definición breve |
|---|---|---|
| Población y muestra | population, sample | Conjunto total y subconjunto observado |
| Estimador | estimator | Regla que calcula un valor a partir de la muestra |
| Intervalo de confianza | confidence interval | Rango construido con un procedimiento que cubre el valor verdadero con una frecuencia dada |
| Valor p | p-value | Probabilidad, bajo la hipótesis nula, de un resultado al menos tan extremo |
| Sesgo de supervivencia | survivorship bias | Error al mirar solo los casos que «sobrevivieron» |
| Calibración | calibration | Concordancia entre probabilidades predichas y frecuencias observadas |
| Puntuación de Brier | Brier score | Promedio de `(p − y)²`; menor es mejor |

## 🎰 Juegos y mercados

| Término | English | Definición breve |
|---|---|---|
| RTP | return to player | Retorno teórico esperado al jugador, en porcentaje del volumen |
| Margen del operador | house edge | `1 − RTP` en términos teóricos |
| Hold | hold | Porción del volumen que retiene el operador en un período |
| Takeout | takeout | Porción retirada del fondo común en apuestas mutuas |
| Volatilidad | volatility | Dispersión de los resultados de un juego |
| Odds / razón | odds | Razón entre favorables y desfavorables; no es la probabilidad |

## 💻 Computación y seguridad

| Término | English | Definición breve |
|---|---|---|
| Semilla | seed | Valor inicial que hace reproducible un generador pseudoaleatorio |
| Coma flotante | floating point | Representación aproximada de reales (IEEE 754) |
| Generador pseudoaleatorio | PRNG | Algoritmo determinista que imita aleatoriedad; no es criptográfico por defecto |
| Hash | hash | Resumen de longitud fija; verifica igualdad de bytes, no veracidad |
| Reproducibilidad | reproducibility | Obtener el mismo resultado con los mismos datos, código y semilla |
| Línea base | baseline | Método simple de comparación |
| Fuga de datos | data leakage | Información de prueba que se cuela en el entrenamiento |

## 🏛️ Regulación y patrimonio

| Término | English | Definición breve |
|---|---|---|
| Jurisdicción | jurisdiction | Territorio y autoridad cuya norma aplica |
| Vigencia | validity period | Período en que una norma está en vigor |
| KYC / AML | know your customer / anti-money laundering | Conocimiento del cliente y prevención del lavado de activos |
| Custodia | custody | Quién controla un activo o sus claves |
| Autocustodia | self-custody | Control directo de las claves por su titular |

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
