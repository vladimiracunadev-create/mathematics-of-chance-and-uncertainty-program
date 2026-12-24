<!-- cabecera:inicio -->
<div align="center">

# ✅ Validación

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 206 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-206-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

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
![Mapa de la página: Validación](../assets/diagramas/paginas/docs_validacion.svg)
<!-- figura:fin -->

Qué se comprueba, con qué herramienta, y qué **no** se comprueba.

| Control | Herramienta | Qué verifica | Qué no verifica |
|---|---|---|---|
| Pruebas unitarias | `python3 -m unittest discover -s tests -v` | Motores, laboratorios, catálogos, SQLite, documentación | Exactitud de clases de prosa |
| Auditoría del currículo | `scripts/audit_curriculum.py --strict` | Inventario, conteo preliminar, rechazo de «completa» | Calidad |
| Validador de clase | `scripts/validate_lesson.py --run-code` | Palabras, 3 SVG seguros, 5 ejercicios, 3 referencias, licencia, duplicación, código | Exactitud matemática, veracidad de fuentes |
| Enlaces internos | `scripts/check_links.py` | Que los enlaces relativos y anclas existan | Enlaces externos |
| Documentos | `scripts/build_chrome.py --check` | Cabeceras y pies al día | Contenido |
| Secretos | gitleaks en CI | Credenciales en el árbol | — |
| Revisión humana | Persona independiente | Rigor, pedagogía, fuentes, licencias | — |

## 🧭 Matriz de estados

| Estado | Significado | Quién lo concede |
|---|---|---|
| Inventariada / planificada | Ficha en el temario | Mantenimiento |
| En desarrollo | Se está redactando | Autoría |
| **Desarrollada** | Pasa el validador estricto | Automático |
| **Revisada** | Una persona distinta revisó exactitud, pedagogía y fuentes | Revisión humana |
| **Aprobada** | Aprobación humana final | Propietario |
| Publicada | Disponible en el portal | Mantenimiento |
| Pendiente de actualización | Una fuente o norma cambió | Mantenimiento |

```mermaid
flowchart LR
    V["Validador<br/>automático"] -->|"desarrollada"| H["Revisión<br/>humana"]
    H -->|"revisada"| A["Aprobación"]
    V -.->|"no puede conceder"| A
```

## 🧪 Casos negativos demostrados

Las pruebas comprueban que el validador **rechaza**: una clase de menos de 5.000 caracteres, un SVG inválido o inseguro, menos de 2 SVG distintos, menos de 3 ejercicios resueltos, menos de 3 referencias, ausencia de licencia y duplicación excesiva. Y la auditoría rechaza el estado «completa» mientras no exista revisión integral.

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
