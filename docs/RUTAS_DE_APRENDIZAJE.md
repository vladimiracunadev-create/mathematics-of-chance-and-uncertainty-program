<!-- cabecera:inicio -->
<div align="center">

# 🧭 Rutas de aprendizaje

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1297 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1297-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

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
![Mapa de la página: Rutas de aprendizaje](../assets/diagramas/paginas/docs_rutas_de_aprendizaje.svg)
<!-- figura:fin -->

El número de un bloque **no** determina el orden de estudio: el orden lo marca el grafo de prerrequisitos ([`curriculum/prerequisite-order.json`](../curriculum/prerequisite-order.json)). Esta página se genera con `python3 scripts/build_docs.py` a partir de los catálogos.

## 🗺️ Mapa de rutas

```mermaid
flowchart LR
    F["🧱 Fundamentos"] --> C["🔢 Conteo"] --> P["🎲 Probabilidad y estadística"]
    P --> D["🌀 Dinámica y decisión"]
    P --> H["📜 Historia"]
    C --> I["🌎 Industrias y regulación"]
    P --> I
    P --> A["🤖 IA"]
    A --> Q["⚛️ Cuántica"]
    F --> S["🔐 Seguridad"]
    I --> W["🏦 Patrimonio"]
    S --> W
    D --> R["🔬 Investigación"]
    A --> R
    W --> R
```

Cada flecha indica una dependencia conceptual general; los prerrequisitos exactos de cada bloque están en las tablas.

## 🧱 Fundamentos matemáticos

Aritmética, álgebra, funciones, lógica, conjuntos, números y grafos.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B01](../curriculum/B01/README.md) | Aritmética | 20 | — |
| [B02](../curriculum/B02/README.md) | Álgebra elemental | 21 | B01 |
| [B03](../curriculum/B03/README.md) | Funciones y cálculo | 28 | B02 |
| [B04](../curriculum/B04/README.md) | Álgebra lineal | 26 | B02 |
| [B05](../curriculum/B05/README.md) | Lógica y demostración | 22 | B02 |
| [B06](../curriculum/B06/README.md) | Conjuntos y relaciones | 21 | B05 |
| [B07](../curriculum/B07/README.md) | Teoría de números | 24 | B05, B06 |
| [B08](../curriculum/B08/README.md) | Grafos | 24 | B06 |
| [B09](../curriculum/B09/README.md) | Recurrencias | 20 | B05, B06 |
| [B10](../curriculum/B10/README.md) | Complejidad discreta | 25 | B05, B09 |

## 🔢 Conteo y combinatoria

De contar casos a cubrir, condensar y demostrar.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B11](../curriculum/B11/README.md) | Conteo básico | 23 | B01, B06 |
| [B12](../curriculum/B12/README.md) | Conteo avanzado | 24 | B09, B11 |
| [B13](../curriculum/B13/README.md) | Cobertura combinatoria | 30 | B08, B11 |
| [B14](../curriculum/B14/README.md) | Condensación combinatoria | 26 | B13, B16 |
| [B15](../curriculum/B15/README.md) | Pruebas combinatorias | 24 | B13 |

## 🎲 Probabilidad y estadística

Del espacio muestral a la inferencia, la regresión y los teoremas límite.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B16](../curriculum/B16/README.md) | Probabilidad clásica | 28 | B06, B11 |
| [B17](../curriculum/B17/README.md) | Probabilidad condicional | 24 | B16 |
| [B18](../curriculum/B18/README.md) | Variables aleatorias | 27 | B03, B16 |
| [B19](../curriculum/B19/README.md) | Distribuciones discretas | 25 | B18 |
| [B20](../curriculum/B20/README.md) | Distribuciones continuas | 26 | B18 |
| [B21](../curriculum/B21/README.md) | Estadística descriptiva | 22 | B18 |
| [B22](../curriculum/B22/README.md) | Muestreo | 24 | B16, B21 |
| [B23](../curriculum/B23/README.md) | Inferencia frecuentista | 28 | B18, B22, B27 |
| [B24](../curriculum/B24/README.md) | Inferencia bayesiana | 28 | B17, B18 |
| [B25](../curriculum/B25/README.md) | Regresión y causalidad | 30 | B04, B21, B23 |
| [B26](../curriculum/B26/README.md) | Procesos estocásticos | 29 | B18, B17 |
| [B27](../curriculum/B27/README.md) | Teoremas límite | 26 | B18 |

## 🌀 Dinámica, decisión e información

Caos, medida, riesgos extremos, optimización, simulación, utilidad e información.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B28](../curriculum/B28/README.md) | Caos y dinámica | 25 | B03, B04 |
| [B29](../curriculum/B29/README.md) | Medida y ergodicidad | 27 | B03, B06, B18, B27 |
| [B30](../curriculum/B30/README.md) | Riesgos extremos | 27 | B20, B23, B26 |
| [B31](../curriculum/B31/README.md) | Optimización clásica | 26 | B03, B04 |
| [B32](../curriculum/B32/README.md) | Optimización discreta | 27 | B10, B13, B31 |
| [B33](../curriculum/B33/README.md) | Simulación | 26 | B19, B20, B27, B108 |
| [B34](../curriculum/B34/README.md) | Decisiones y utilidad | 24 | B18, B24, B31 |
| [B35](../curriculum/B35/README.md) | Información y problemas inversos | 26 | B04, B18, B25 |

## 📜 Historia e investigadores

Orígenes, matemáticos de loterías y casinos, métodos y fracasos.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B36](../curriculum/B36/README.md) | Orígenes históricos | 22 | B05, B16 |
| [B37](../curriculum/B37/README.md) | Matemáticos de loterías | 26 | B14, B16, B36 |
| [B38](../curriculum/B38/README.md) | Matemáticos de casinos | 22 | B16, B36, B64 |
| [B39](../curriculum/B39/README.md) | Investigadores de deportes e hípica | 23 | B25, B36 |
| [B40](../curriculum/B40/README.md) | Métodos históricos y fracasos | 23 | B26, B34, B37 |

## 🌎 Industrias y regulación

Loterías, casinos, hípica, deportes, mercados y operadores; derecho comparado.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B41](../curriculum/B41/README.md) | Loterías: diseño | 26 | B13, B19 |
| [B42](../curriculum/B42/README.md) | Loterías de Chile | 27 | B41, B96 |
| [B43](../curriculum/B43/README.md) | Loterías de América | 17 | B41, B96 |
| [B44](../curriculum/B44/README.md) | Loterías de Europa | 18 | B41, B96 |
| [B45](../curriculum/B45/README.md) | Loterías de Asia y Oceanía | 16 | B41, B96 |
| [B46](../curriculum/B46/README.md) | Casinos y ruleta | 23 | B16, B18 |
| [B47](../curriculum/B47/README.md) | Juegos de cartas | 25 | B17, B19, B64 |
| [B48](../curriculum/B48/README.md) | Máquinas y juegos electrónicos | 26 | B18, B20 |
| [B49](../curriculum/B49/README.md) | Casinos digitales | 26 | B48, B71, B91 |
| [B50](../curriculum/B50/README.md) | Economía de casinos | 22 | B18, B41 |
| [B51](../curriculum/B51/README.md) | Hípica: estructura | 22 | B21 |
| [B52](../curriculum/B52/README.md) | Datos hípicos | 24 | B21, B51, B72 |
| [B53](../curriculum/B53/README.md) | Modelos hípicos | 26 | B24, B25, B51, B52 |
| [B54](../curriculum/B54/README.md) | Mercados hípicos | 22 | B51, B61 |
| [B55](../curriculum/B55/README.md) | Auditoría hípica | 22 | B52, B91, B94 |
| [B56](../curriculum/B56/README.md) | Deportes: datos | 19 | B21, B72 |
| [B57](../curriculum/B57/README.md) | Modelos deportivos | 27 | B24, B25, B56, B77 |
| [B58](../curriculum/B58/README.md) | Eventos en vivo | 24 | B26, B56, B72 |
| [B59](../curriculum/B59/README.md) | eSports y virtuales | 24 | B48, B56 |
| [B60](../curriculum/B60/README.md) | Mercados de predicción | 25 | B17, B34, B64 |
| [B61](../curriculum/B61/README.md) | Matemática de operadores | 25 | B18, B19, B41 |
| [B62](../curriculum/B62/README.md) | Economía de plataformas | 23 | B50, B61 |
| [B63](../curriculum/B63/README.md) | Gestión de riesgo institucional | 27 | B30, B34, B61 |
| [B64](../curriculum/B64/README.md) | Teoría de juegos | 29 | B17, B34 |
| [B65](../curriculum/B65/README.md) | Empresas y proveedores | 16 | B49, B61, B95 |
| [B96](../curriculum/B96/README.md) | Derecho comparado | 26 | B05 |
| [B97](../curriculum/B97/README.md) | Contramedidas y política pública | 25 | B37, B41, B96 |
| [B107](../curriculum/B107/README.md) | Loterías de África y Oriente Medio | 18 | B41, B96 |

## 🧠 Conducta y sociedad

Psicología, economía conductual, psicometría, diseño responsable e impacto social.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B66](../curriculum/B66/README.md) | Psicología del azar | 23 | B17, B21 |
| [B67](../curriculum/B67/README.md) | Economía conductual | 24 | B34, B66 |
| [B68](../curriculum/B68/README.md) | Psicometría | 27 | B21, B23, B66 |
| [B69](../curriculum/B69/README.md) | Diseño digital responsable | 23 | B66, B67, B75 |
| [B70](../curriculum/B70/README.md) | Impacto social y salud | 25 | B66, B68 |

## 💻 Ingeniería y datos

Arquitectura, datos, sistemas transaccionales, infraestructura y cálculo numérico.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B71](../curriculum/B71/README.md) | Arquitectura de software | 24 | B05, B08 |
| [B72](../curriculum/B72/README.md) | Datos e ingeniería | 27 | B21, B71 |
| [B73](../curriculum/B73/README.md) | Sistemas transaccionales | 25 | B71, B72 |
| [B74](../curriculum/B74/README.md) | Infraestructura | 23 | B71 |
| [B75](../curriculum/B75/README.md) | Interfaces educativas | 23 | B71 |
| [B108](../curriculum/B108/README.md) | Cálculo científico y reproducibilidad numérica | 22 | B01, B03, B04, B05 |

## 🤖 Inteligencia artificial

Aprendizaje automático, agentes, descubrimiento algorítmico y ciencia supervisada.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B76](../curriculum/B76/README.md) | Aprendizaje automático | 29 | B04, B21, B25 |
| [B77](../curriculum/B77/README.md) | Evaluación predictiva | 29 | B23, B76 |
| [B78](../curriculum/B78/README.md) | IA avanzada | 28 | B76, B77 |
| [B79](../curriculum/B79/README.md) | Aprendizaje por refuerzo | 27 | B26, B34, B76 |
| [B80](../curriculum/B80/README.md) | Agentes de investigación | 26 | B71, B72, B76 |
| [B81](../curriculum/B81/README.md) | Descubrimiento algorítmico | 27 | B10, B32, B76, B108 |
| [B82](../curriculum/B82/README.md) | Razonamiento matemático | 27 | B05, B10, B81 |
| [B83](../curriculum/B83/README.md) | Regresión simbólica | 26 | B03, B25, B76 |
| [B84](../curriculum/B84/README.md) | IA adversarial y robustez | 23 | B77, B91 |
| [B85](../curriculum/B85/README.md) | Ciencia autónoma supervisada | 26 | B77, B80, B98 |

## ⚛️ Computación cuántica

Fundamentos, algoritmos, optimización y aleatoriedad cuántica.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B86](../curriculum/B86/README.md) | Fundamentos cuánticos | 31 | B04, B18, B108 |
| [B87](../curriculum/B87/README.md) | Algoritmos cuánticos | 27 | B10, B86 |
| [B88](../curriculum/B88/README.md) | Optimización cuántica | 27 | B31, B32, B86 |
| [B89](../curriculum/B89/README.md) | IA cuántica | 21 | B76, B86, B88 |
| [B90](../curriculum/B90/README.md) | Aleatoriedad y futuro cuántico | 26 | B86, B92 |

## 🔐 Seguridad y confianza

Seguridad, criptografía, auditoría de aleatoriedad, antifraude y certificación.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B91](../curriculum/B91/README.md) | Seguridad informática | 27 | B71 |
| [B92](../curriculum/B92/README.md) | Criptografía | 27 | B07, B16, B91 |
| [B93](../curriculum/B93/README.md) | Auditoría de aleatoriedad | 27 | B23, B35, B92 |
| [B94](../curriculum/B94/README.md) | Integridad y antifraude | 27 | B73, B91, B93 |
| [B95](../curriculum/B95/README.md) | Certificación y estándares | 25 | B91, B93, B94 |

## 🔬 Investigación e integración

Ética, metodología, observatorio científico y proyecto integrador.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B98](../curriculum/B98/README.md) | Ética y metodología | 26 | B05 |
| [B99](../curriculum/B99/README.md) | Observatorio científico | 24 | B72, B98 |
| [B100](../curriculum/B100/README.md) | Proyecto integrador | 14 | B85, B95, B97, B98 |

## 🏦 Patrimonio sobrevenido

Gestión inmediata, impuestos, banca, inversiones, criptoactivos y seguridad personal.

| Bloque | Tema | Clases previstas | Prerrequisitos |
|---|---|---:|---|
| [B101](../curriculum/B101/README.md) | Gestión inmediata después de ganar un premio | 32 | B41, B66, B96 |
| [B102](../curriculum/B102/README.md) | Legislación, impuestos y protección jurídica internacional | 38 | B96, B101 |
| [B103](../curriculum/B103/README.md) | Banca nacional, internacional y gestión financiera | 37 | B01, B63, B101 |
| [B104](../curriculum/B104/README.md) | Inversiones, preservación y crecimiento patrimonial | 43 | B03, B18, B30, B34, B103 |
| [B105](../curriculum/B105/README.md) | Monedas digitales, criptoactivos y custodia tecnológica | 40 | B92, B103 |
| [B106](../curriculum/B106/README.md) | Seguridad personal, estafas, familia y continuidad patrimonial | 41 | B66, B70, B91, B94, B101 |

## 🧭 Orden de estudio recomendado (topológico)

Secuencia completa que respeta todos los prerrequisitos. Puedes saltar bloques que ya dominas si tus prerrequisitos están cubiertos.

B01 → B02 → B03 → B04 → B05 → B28 → B31 → B06 → B96 → B98 → B108 → B07  
B08 → B09 → B11 → B71 → B10 → B12 → B13 → B16 → B74 → B75 → B91 → B15  
B32 → B14 → B17 → B18 → B36 → B92 → B19 → B20 → B21 → B24 → B26 → B27  
B46 → B86 → B37 → B41 → B48 → B22 → B51 → B66 → B72 → B34 → B29 → B33  
B87 → B88 → B90 → B42 → B43 → B44 → B45 → B50 → B61 → B97 → B107 → B49  
B23 → B101 → B52 → B56 → B73 → B99 → B40 → B64 → B67 → B54 → B62 → B25  
B30 → B68 → B102 → B58 → B59 → B38 → B47 → B60 → B69 → B35 → B39 → B53  
B76 → B63 → B70 → B93 → B77 → B79 → B80 → B81 → B83 → B89 → B103 → B94  
B57 → B78 → B84 → B85 → B82 → B104 → B105 → B55 → B95 → B106 → B65 → B100

> Las rutas **no** implican que todas las clases estén desarrolladas. Consulta el [estado real](status.md).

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
