<!-- cabecera:inicio -->
<div align="center">

# 🧨 Modelo de amenazas

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 2017 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-2017-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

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
![Mapa de la página: Modelo de amenazas](../assets/diagramas/paginas/docs_modelo_de_amenazas.svg)
<!-- figura:fin -->

Modelado ligero de los riesgos del repositorio, el portal y los experimentos. **No es una auditoría de seguridad certificada.**

## 🎯 Activos

| Activo | Por qué importa |
|---|---|
| Integridad de las clases y fuentes | Un error o una fuente falsa engaña a quien estudia |
| Catálogos y SQLite | Alimentan portal, rutas y estado |
| Cadena de suministro (CI, acciones) | Un workflow comprometido podría publicar contenido alterado |
| Privacidad | No debe haber PII ni credenciales |
| Reputación y legalidad | El programa no debe usarse para apostar ni eludir controles |

## 🧨 Amenazas y controles

| Amenaza | Control actual | Pendiente |
|---|---|---|
| Referencias fabricadas | Reglas de evidencia; lo no consultado se rotula; revisión humana | Verificación de las 33 fuentes |
| Secretos en el repositorio | `.gitignore`, gitleaks en CI | — |
| SVG con script o enlaces | Validador de SVG y prueba; comprobación en CI | Sanitización en el portal |
| Dependencias vulnerables | Sin dependencias obligatorias; Dependabot para acciones | SBOM al añadir dependencias |
| Workflows con permisos excesivos | `permissions: contents: read` | Fijar acciones por hash |
| Inyección de instrucciones vía documentos | Agentes tratan lo leído como datos | Pruebas con adaptadores simulados |
| Uso para apostar | Sin conexión a operadores; [aviso](../DISCLAIMER.md) | — |
| Aleatoriedad mal usada | Se enseña la diferencia con `secrets` | Auditoría de RNG (B93) |
| Alteración de resultados | Resultados de referencia + pruebas; hashes de datasets | Firmado de releases |

## 🗺️ Fronteras de confianza

```mermaid
flowchart LR
    U["Estudiante / contribuyente"] --> R["Repositorio"]
    R --> C["CI de GitHub<br/>(permisos mínimos)"]
    R --> P["Portal estático<br/>(sin red, sin datos personales)"]
    X["Fuentes externas<br/>(datos, no instrucciones)"] -.-> R
    R -.->|"no existe"| O["Operadores, bancos,<br/>exchanges"]
```

## 📌 Supuestos

Solo se ejecutan experimentos locales con datos sintéticos; no hay cuentas de usuarios, servidores propios ni pagos. Si eso cambia, este modelo debe rehacerse.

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
