<!-- cabecera:inicio -->
<div align="center">

# 🔎 Auditoría de licencias

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2150 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2150-2e8b57?style=flat-square)](docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[👋 Empieza](docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](README.md#-los-108-bloques) ·
[📋 Currículo](curriculum/README.md) ·
[🧭 Rutas](docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](docs/README.md) ·
[📚 Fuentes](docs/FUENTES.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Auditoría de licencias](assets/diagramas/paginas/licensing_audit.svg)
<!-- figura:fin -->

**Fecha de corte:** 18 de diciembre de 2026. Revisión técnica de procedencia y marcado; **no es un dictamen jurídico**.

## Resultado

MIT para el software y el código de ejemplo; CC BY-NC-SA 4.0 para la expresión pedagógica original. Datos, activos y obras de terceros se documentan por separado y conservan sus condiciones.

## Mapa de alcance

```mermaid
flowchart TD
    R["📦 Repositorio"] --> C["💻 Código<br/>src · scripts · tests · portal · harness"]
    R --> P["📚 Contenido pedagógico<br/>curriculum · docs · glossary · assets/diagrams"]
    R --> D["🗃️ Datos<br/>datasets · knowledge-base"]
    R --> X["🌐 Obras de terceros<br/>referencias y normas citadas"]
    C --> M["MIT"]
    P --> N["CC BY-NC-SA 4.0"]
    D --> S["Sintéticos propios: ver DATA_LICENSES.md"]
    X --> O["Derechos de sus titulares<br/>solo se citan o enlazan"]
```

| Ruta o elemento | Licencia o tratamiento |
|---|---|
| `src/`, `scripts/`, `tests/`, `harness/`, `portal/`, `.github/`, configuración | MIT |
| Bloques de código dentro de clases y documentos | MIT |
| Prosa de `curriculum/`, `docs/`, `glossary/`, README y guías | CC BY-NC-SA 4.0 |
| SVG de `assets/diagrams/` y `assets/diagramas/` | CC BY-NC-SA 4.0 (originales) |
| Notebooks | Mixto: código MIT, narrativa CC BY-NC-SA 4.0 |
| `datasets/synthetic_events.csv` | Sintético propio; ver [DATA_LICENSES.md](DATA_LICENSES.md) |
| `knowledge-base/catalog.sqlite` | Metadatos propios; no concede derechos sobre las fuentes enlazadas |
| Normas, artículos, estándares y marcas citados | Derechos de sus titulares; solo se citan |

## Hallazgos

| Punto | Estado |
|---|---|
| Titular del copyright MIT | **Vladimir Acuña**, como en los demás programas del propietario (antes: «project contributors») |
| Diferencias con otros programas | Ciberseguridad usa Apache-2.0 para código; este programa, [blockchain](https://github.com/vladimiracunadev-create/blockchain-learning-path) y el de IA usan MIT. Se documenta, **no se unifica**; decisión del propietario |
| Contribuciones ajenas | Ninguna recibida; no se relicencia nada de terceros |
| Material de terceros redistribuido | Ninguno detectado; solo enlaces y metadatos |
| Auditoría exhaustiva de derechos | **No realizada**; pendiente de revisión humana |

## Sobre la modalidad CC BY-NC-SA 4.0

Es una licencia de contenido, **no** de software, y **no** es de código abierto en sentido OSI por su cláusula NoComercial. Permite compartir y adaptar con atribución, sin fines comerciales y con la misma licencia. Una modificación posterior de la política no revoca derechos ya concedidos. Véanse [historia](docs/LICENSING_HISTORY.md), [modalidad](docs/LICENCIAS.md), [MIT](LICENSE), [contenido](LICENSE-CONTENT.md), [datos](DATA_LICENSES.md), [recursos](ASSET_LICENSES.md), [terceros](THIRD_PARTY_NOTICES.md) y [marcas](TRADEMARKS.md).

Fuentes: [MIT](https://opensource.org/license/mit) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [texto legal](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode).

<!-- pie:inicio -->
---

<div align="center">

**Define · calcula · simula · verifica · interpreta · duda**

**[Inicio](README.md)** · **[Currículo](curriculum/README.md)** · **[Rutas](docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](docs/GLOSARIO.md)** · **[Fuentes](docs/FUENTES.md)** · **[Estado](docs/status.md)** ·
**[Cambios](CHANGELOG.md)** · **[Contribuir](CONTRIBUTING.md)** · **[Seguridad](SECURITY.md)** ·
**[Ayuda](SUPPORT.md)** · **[Licencias](LICENSING_AUDIT.md)**

<br>

Programa de estudio e investigación. No es un servicio de apuestas, de asesoría financiera ni de predicción de sorteos.

**¿Te resulta útil? ⭐ Dale una estrella al repositorio.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program?style=social)](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program?style=social)](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 📐 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
