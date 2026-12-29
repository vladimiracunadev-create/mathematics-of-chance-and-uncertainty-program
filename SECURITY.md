<!-- cabecera:inicio -->
<div align="center">

# 🔒 Seguridad

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1853 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1853-2e8b57?style=flat-square)](docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](LICENSE-CONTENT.md)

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
![Mapa de la página: Seguridad](assets/diagramas/paginas/security.svg)
<!-- figura:fin -->

## Alcance

El código de este repositorio es una colección de scripts locales en Python (biblioteca estándar) y un portal estático. **No abre puertos, no llama a modelos ni a servicios externos, no maneja dinero ni se conecta a operadores, bancos o exchanges.** Solo se usan datos sintéticos o públicos autorizados.

## Reportar un problema

Si encuentras una vulnerabilidad, usa **Security → Report a vulnerability** en GitHub si está disponible. Si no lo está, abre un issue pidiendo un canal privado y **sin incluir detalles explotables**. No incluyas credenciales, datos personales ni material de terceros en un reporte.

```mermaid
flowchart LR
    A["🔍 Encuentras algo"] --> B{"¿Es explotable<br/>o expone a alguien?"}
    B -->|Sí| C["Canal privado<br/>sin detalles en público"]
    B -->|No| D["Issue normal<br/>con pasos para reproducir"]
```

## Modelo de riesgo

| Riesgo | Cómo aparece | Qué hace el programa | Qué te toca a ti |
|---|---|---|---|
| 🔑 Secretos publicados | Un `.env` o un token en un commit | `.env` está en `.gitignore`; el CI escanea secretos | Revisar `git status` y rotar lo filtrado |
| 👤 Datos personales | Un CSV con personas reales | Solo trae datos ficticios; sin PII en registros | Anonimizar antes, o no usarlos |
| 💉 Inyección de instrucciones | Un PDF o web que le habla a un agente | Los agentes tratan lo leído como datos | No ejecutar lo que un documento ajeno pida |
| 📚 Citas fabricadas | Un DOI verosímil e inexistente | Exige fuente abierta; lo no consultado se rotula | Abrir cada referencia antes de citarla |
| 🎰 Uso indebido | Usar un laboratorio para apostar | No hay conexión a operadores ni recomendaciones | No hacerlo; léase el [aviso](DISCLAIMER.md) |
| 🧮 Resultado numérico erróneo | Un cálculo mal verificado | Pruebas, resultados de referencia, validador de clases | Contrastar con una segunda vía |
| 🎲 Aleatoriedad débil | Usar `random` como si fuera criptográfico | Se enseña la diferencia; no certifica generadores | Para seguridad real, usar `secrets` |

## Buenas prácticas del proyecto

- Principio de mínimo privilegio en los workflows (`permissions: contents: read`).
- Sin dependencias obligatorias: la superficie de la cadena de suministro es mínima. [Dependabot](.github/dependabot.yml) vigila las acciones de CI.
- Escaneo de secretos con [gitleaks](.gitleaks.toml) y comprobación de enlaces en CI.
- Registros sin PII; semillas explícitas para reproducibilidad.
- Las auditorías de seguridad se hacen solo sobre sistemas propios o autorizados. No se investiga ni explota ninguna plataforma real.

Más contexto en [ética, seguridad y gobernanza](docs/ETICA.md).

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
