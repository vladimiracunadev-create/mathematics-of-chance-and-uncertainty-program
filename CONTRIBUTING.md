<!-- cabecera:inicio -->
<div align="center">

# 🤝 Cómo contribuir

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 206 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-206-2e8b57?style=flat-square)](docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](LICENSE-CONTENT.md)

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
![Mapa de la página: Cómo contribuir](assets/diagramas/paginas/contributing.svg)
<!-- figura:fin -->

Las contribuciones más valiosas, en orden: **corregir un error matemático o de contenido**, **corregir o mejorar una fuente**, aportar un ejemplo o ejercicio mejor, mejorar la accesibilidad y, por último, el código.

## Antes de empezar

Lee [AGENTS.md](AGENTS.md), la [metodología](docs/METODOLOGIA.md), el [estándar pedagógico](docs/pedagogy.md) y la [guía de redacción de una clase](docs/guia-redaccion-clase.md). Cumple el [código de conducta](CODE_OF_CONDUCT.md).

## Reglas de contenido

- Se amplía sin eliminar. Los identificadores (`B01-C05`) son estables y no se renumeran; los históricos se redirigen en [aliases](curriculum/aliases.json).
- Ninguna referencia sin comprobar que existe y que sostiene lo que se le atribuye. Sin DOI, páginas ni URLs inventados.
- Los datos de ejemplo se rotulan como ficticios o sintéticos. Nada de dinero real, operadores reales ni recomendaciones de apuestas.
- No se marca una ficha como «desarrollada» si no pasa el validador; nunca se marca «completa» sin revisión humana independiente.
- Español claro; los términos técnicos se definen la primera vez y se añaden al [glosario](docs/GLOSARIO.md).

## Agregar o desarrollar una clase

```mermaid
flowchart LR
    A["Elegir ficha<br/>según prerrequisitos"] --> B["Redactar ≥ 5.000 caracteres<br/>+ 2 SVG + 3 ejercicios"]
    B --> C["validate_lesson.py<br/>--run-code"]
    C -->|errores| B
    C -->|sin errores| D["Pull request<br/>estado: desarrollada"]
    D --> E["Revisión independiente"]
```

1. Parte de la plantilla [`curriculum/templates/lesson.md`](curriculum/templates/lesson.md) y conserva el encabezado `# ID | Título`.
2. Crea al menos tres SVG distintos en `assets/diagrams/<ID>/`.
3. Escribe el estado `Estado: desarrollada; revisión independiente pendiente.`
4. Ejecuta el validador y corrige hasta que no haya errores.
5. Añade el ID a la lista del CI en `.github/workflows/ci.yml`.

## Antes de abrir un pull request

```bash
python3 -m unittest discover -s tests -v
```

```bash
python3 scripts/audit_curriculum.py --strict
```

```bash
python3 scripts/build_chrome.py && python3 scripts/check_links.py
```

Describe qué cambiaste, por qué y cómo lo verificaste. Si usaste IA para producir contenido, decláralo e indica qué comprobaste personalmente.

## Commits

Mensajes breves en imperativo con prefijo convencional: `feat:`, `fix:`, `docs:`, `test:`, `chore:`.

## Versiones

El proyecto permanece en 0.1.0 durante la construcción inicial. No incluyas cambios de versión ni releases en un pull request.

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
