<!-- cabecera:inicio -->
<div align="center">

# 📈 Resultados científicos

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2198 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2198-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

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
![Mapa de la página: Resultados científicos](../assets/diagramas/paginas/docs_resultados_cientificos.svg)
<!-- figura:fin -->

Resultados de referencia de los laboratorios, **reproducidos por pruebas automáticas** (`tests/test_core.py`). Son resultados sobre datos sintéticos y unidades ficticias: sirven para verificar el código y enseñar, **no** como hallazgos sobre el mundo real.

## 🧪 Qué significa «reproducido»

Cada laboratorio tiene un `expected.json` con su salida de referencia y semilla 42 por defecto. La prueba ejecuta el laboratorio y compara con tolerancia de coma flotante (`rel_tol = 1e-6`), porque el último decimal puede variar entre plataformas. Reproducir un resultado **no** certifica que el modelo sea correcto para un caso real.

## 📋 Laboratorios

| Lab | Nombre | Qué calcula | Campos de referencia |
|---|---|---|---|
| [L01](../laboratories/L01/README.md) | Mathematical Engine | Fracciones exactas y coeficientes binomiales. | `fraction`, `combinations_8_3` |
| [L02](../laboratories/L02/README.md) | Lottery Simulator | Distribución exacta de intersecciones de conjuntos sintéticos. | `synthetic_overlap_distribution`, `sum` |
| [L03](../laboratories/L03/README.md) | Casino Simulator | Frecuencias de un dado de juguete. | `frequencies`, `expected_each` |
| [L04](../laboratories/L04/README.md) | Sports Simulator | Distribución Poisson de marcadores ficticios. | `synthetic_score_pmf`, `omitted_mass` |
| [L05](../laboratories/L05/README.md) | Horse Racing Simulator | Normalización softmax de clases sintéticas. | `synthetic_class_probabilities`, `sum` |
| [L06](../laboratories/L06/README.md) | Combinatorial Engine | Verificación de cobertura de pruebas de software. | `covered`, `total`, `missing` |
| [L07](../laboratories/L07/README.md) | Randomness Laboratory | Frecuencias y rachas reproducibles; no certificación. | `ones`, `runs`, `note` |
| [L08](../laboratories/L08/README.md) | Chaos Laboratory | Sensibilidad del mapa logístico. | `initial_distance`, `final_distance` |
| [L09](../laboratories/L09/README.md) | Risk Laboratory | Cuantil y media de cola de pérdidas ficticias. | `synthetic_loss_q95`, `tail_mean` |
| [L10](../laboratories/L10/README.md) | Operator Simulator | Diferencia bruta con retorno hipotético. | `hypothetical_volume`, `hypothetical_return`, `gross_difference`, `note` |
| [L11](../laboratories/L11/README.md) | Market Simulator | Consistencia de probabilidades de un mercado ficticio. | `synthetic_quotes`, `sum`, `note` |
| [L12](../laboratories/L12/README.md) | AI Mathematics Laboratory | Búsqueda exhaustiva de coeficientes en un problema algebraico. | `coefficients`, `held_out` |
| [L13](../laboratories/L13/README.md) | Quantum Mathematics Laboratory | Simulación clásica de un qubit y regla de Born. | `amplitudes`, `probabilities`, `hardware` |
| [L14](../laboratories/L14/README.md) | Formal Verification Laboratory | Identidad de Pascal verificada en dominio finito. | `identity_pascal_checked`, `scope` |
| [L15](../laboratories/L15/README.md) | Regulatory Laboratory | Comparación de espacios de formatos ficticios. | `formats`, `causality` |
| [L16](../laboratories/L16/README.md) | Historical Reconstruction Laboratory | Cota combinatoria de un diseño pequeño; no reconstrucción histórica. | `coverage_lower_bound_toy`, `note` |
| [L17](../laboratories/L17/README.md) | Algorithm Benchmark | Equivalencia numérica de dos métodos; sin alegar aceleración. | `baseline`, `candidate`, `agree`, `timing` |
| [L18](../laboratories/L18/README.md) | Behavioral Laboratory | Independencia de una moneda justa. | `independent_event_probability`, `after_five_heads`, `note` |
| [L19](../laboratories/L19/README.md) | Scientific Validation Laboratory | Comparación de Brier sobre datos de juguete. | `baseline_brier`, `candidate_brier`, `note` |
| [L20](../laboratories/L20/README.md) | Mathematical Observatory | Huella de registro y puerta de revisión humana. | `catalog_sha256`, `review_required` |

## 🏛️ Laboratorio complementario

`python3 src/wealth_lab.py`: conciliación sintética y poder adquisitivo bajo inflación constante. Probado en `tests/test_wealth.py`. No es asesoría ni motor tributario.

## 📏 Estado

| Pregunta | Respuesta |
|---|---|
| ¿Las 20 salidas coinciden con su referencia? | Sí, en el CI de Linux, macOS y Windows |
| ¿Hay revisión científica independiente? | **Pendiente de revisión humana** |
| ¿Hay hallazgos nuevos? | No. El programa no afirma descubrimientos |
| ¿Se midieron tiempos o recursos? | No (**NOT RUN**) |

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
