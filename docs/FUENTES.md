<!-- cabecera:inicio -->
<div align="center">

# 📚 Fuentes y evidencia

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1341 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1341-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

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
![Mapa de la página: Fuentes y evidencia](../assets/diagramas/paginas/docs_fuentes.svg)
<!-- figura:fin -->

Catálogo de partida de referencias ([`references/catalog.json`](../references/catalog.json)). **«Localizada» significa identificada en una búsqueda, no leída íntegramente ni verificada.** Comprobar que un enlace abre no equivale a verificar científicamente una fuente.

## 🧭 Cómo se trata la evidencia

| Nivel | Qué es | Cómo se usa |
|---|---|---|
| 🥇 Primaria o académica | Artículo original, libro académico, norma oficial, estándar, autoridad reguladora | Respalda afirmaciones matemáticas, jurídicas y empíricas |
| 🥈 Técnica oficial | Documentación de proveedor o institución | Respalda hechos técnicos con fecha y versión |
| 🥉 Contexto | Prensa, divulgación, declaraciones empresariales | Da contexto; **nunca** evidencia única de un resultado |
| ⚠️ Preprint | Sin revisión por pares | Se rotula como tal |

Reglas: cada afirmación material se vincula a su fuente; no se inventan DOI, páginas ni autores; lo no consultado se marca «consulta en línea no verificada»; la legislación exige texto consolidado y fecha de vigencia; las fuentes contradictorias se documentan.

```mermaid
flowchart LR
    A["Fuente localizada"] --> B["Abierta y leída"] --> C["Respalda la afirmación"] --> D["Revisada por otra persona"]
    A -.->|no basta| X["Citar"]
```

## 📚 Catálogo (33 referencias)

| ID | Fuente | Alcance | Estado |
|---|---|---|---|
| R01 | [Stömmer: On the Lottery Problem](https://arxiv.org/abs/2408.06857) | Reconstrucción, no prueba del algoritmo original | localizado |
| R02 | [Benter: Computer Based Horse Race Handicapping](https://doi.org/10.1142/9789812819192_0019) | Trabajo publicado; no verificar ganancias a partir del artículo | localizado |
| R03 | [UK Gambling Commission RTS](https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/3-remote-gambling-and-software-technical-standards) | Reglas técnicas y controles | localizado |
| R04 | [Chile Decreto 542](https://www.bcn.cl/leychile/navegar?idNorma=1035539) | Consultar texto consolidado y vigencia | localizado |
| R05 | [Chile Ley 18568](https://www.bcn.cl/leychile/Navegar?idNorma=29960) | Consultar texto consolidado | localizado |
| R06 | [Dixon y Coles (1997)](https://doi.org/10.1111/1467-9876.00065) | Modelo de fútbol; pendiente lectura integral | bibliografía por revisar |
| R07 | [NIST Random Bit Generation](https://csrc.nist.gov/projects/random-bit-generation) | Normas de aleatoriedad; revisar versión | bibliografía por revisar |
| R08 | [Lean](https://lean-lang.org/) | Documentación formal | bibliografía por revisar |
| R09 | [Qiskit](https://www.ibm.com/quantum/qiskit) | Documentación técnica | bibliografía por revisar |
| R10 | [AlphaTensor](https://www.nature.com/articles/s41586-022-05172-4) | Descubrimiento algorítmico | bibliografía por revisar |
| R11 | [AlphaEvolve](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) | Descubrimiento algorítmico | bibliografía por revisar |
| R12 | [GLI standards](https://gaminglabs.com/gli-standards/) | Certificación; consultar versiones | bibliografía por revisar |
| R13 | [Massachusetts Inspector General](https://www.mass.gov/orgs/office-of-the-inspector-general) | Localizar informe Cash WinFall original | por localizar documento específico |
| R14 | [SCJ Chile](https://www.scj.gob.cl/) | Marco institucional; verificar normas vigentes | bibliografía por revisar |
| R15 | [SII: impuesto único de premios de lotería](https://www.sii.cl/preguntas_frecuentes/declaracion_renta/001_140_3378.htm) | Chile: tasa general específica de lotería; verificar tipo de premio y condiciones. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R16 | [BCN: DL 824, Ley sobre Impuesto a la Renta](https://www.bcn.cl/leychile/navegar?idNorma=6368&idVersion=2026-11-01) | Texto normativo fechado; artículo 20 N.º 6. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R17 | [CMF Educa: garantía estatal a los depósitos](https://www.cmfchile.cl/educa/621/w3-article-27460.html) | Distingue depósitos a plazo y obligaciones a la vista; revisar elegibilidad y topes. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R18 | [CMF: entidades no reguladas](https://www.cmfchile.cl/portal/principal/623/w4-article-28284.html) | Consultar registros y alertas; ausencia de alerta no prueba legitimidad. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R19 | [CMF Educa: criptoactivos](https://www.cmfchile.cl/educa/621/w3-article-53528.html) | Riesgos de plataformas, activos y supervisión. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R20 | [SII: tributación de compra y venta de criptomonedas](https://www.sii.cl/preguntas_frecuentes/criptomonedas/001_250_7872.htm) | Tratamiento tributario según calidad del contribuyente. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R21 | [Banco Central de Chile: moneda digital de banco central](https://www.bcentral.cl/es/web/banco-central/areas/hub-tecnologico-financiero/moneda-digital-de-banco-central) | Diferencia CBDC de dinero privado; exploración no implica emisión. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R22 | [FTC: fraudes de premios y loterías](https://consumer.ftc.gov/articles/fake-prize-sweepstakes-and-lottery-scams) | Señales de fraude; canales de EE. UU., adaptar denuncias a jurisdicción. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R23 | [Powerball: preguntas frecuentes](https://www.powerball.com/faqs?hl=en-US) | Reglas de cobro, anonimato y opciones de pago varían por jurisdicción. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R24 | [Illinois Lottery: cobro de premios](https://www.illinoislottery.com/help-center/faqs/winning) | Ejemplo de confidencialidad, cobro y orientación profesional en Illinois. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R25 | [Florida Lottery: guía de ganadores](https://floridalottery.com/winning/guide) | Ejemplo de plazos y divulgación; no generalizar a otros lugares. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R26 | [SII: fiscalización y reporte de criptoactivos](https://www.sii.cl/noticias/2025/220925noti02pcr.htm) | Reporte e intercambio de información; revisar resoluciones y vigencia. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R27 | [CMF Educa: alertas ciudadanas](https://www.cmfchile.cl/educa/621/w3-article-73687.html) | Prevención de estafas y riesgos financieros. | fuente oficial localizada 2026-12-06; revisión temática y vigencia pendientes |
| R28 | [MIT Mathematics for Computer Science](https://learn.mit.edu/c/unit/mitx?resource=4809) | Matemática discreta y algoritmos | localizada el 2026-12-06; lectura integral y asignación de evidencia por clase pendientes |
| R29 | [MIT Mathematics: catálogo de cursos](https://catalog.mit.edu/schools/science/mathematics/) | Secuencia de álgebra, probabilidad y análisis numérico | localizada el 2026-12-06; lectura integral y asignación de evidencia por clase pendientes |
| R30 | [NIST: Automated Combinatorial Testing](https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software/faqs) | Cobertura t-way y pruebas combinatorias | localizada el 2026-12-06; lectura integral y asignación de evidencia por clase pendientes |
| R31 | [Boyd y Vandenberghe: Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/) | Optimización convexa y dualidad | localizada el 2026-12-06; lectura integral y asignación de evidencia por clase pendientes |
| R32 | [IBM Quantum Learning: catálogo de cursos](https://quantum.cloud.ibm.com/learning/en/courses) | Información cuántica, algoritmos, ruido y modelos híbridos | localizada el 2026-12-06; lectura integral y asignación de evidencia por clase pendientes |
| R33 | [OECD: Financial consumer protection](https://www.oecd.org/en/topics/financial-consumer-protection.html) | Protección financiera y educación del consumidor | localizada el 2026-12-06; lectura integral y asignación de evidencia por clase pendientes |

Bibliografía específica por clase: sección «Referencias» de cada clase desarrollada. Catálogo estructurado opcional en BibTeX o CSL JSON: pendiente.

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
