<!-- cabecera:inicio -->
<div align="center">

# 🏛️ Gobernanza

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1580 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1580-2e8b57?style=flat-square)](docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](LICENSE-CONTENT.md)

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
![Mapa de la página: Gobernanza](assets/diagramas/paginas/governance.svg)
<!-- figura:fin -->

## Roles

| Rol | Quién | Responsabilidad |
|---|---|---|
| Propietario | [vladimiracunadev-create](https://github.com/vladimiracunadev-create) | Decisiones de alcance, licencias, versiones y publicación |
| Mantenimiento | Propietario y quien designe | Revisar contribuciones, mantener catálogos e identificadores |
| Revisión independiente | Persona distinta de quien redactó | Aprobar la exactitud, la pedagogía, las fuentes y las licencias de una clase |
| Contribuyentes | Cualquier persona | Proponer correcciones, clases y fuentes mediante pull request |

## Principios

1. **Evidencia antes que cantidad.** Ninguna clase se declara completa por tener muchas palabras o archivos.
2. **Autoría y revisión separadas.** Quien redacta una clase no la aprueba. Un agente de IA no certifica su propio trabajo.
3. **Identificadores estables.** Los 2.120 identificadores históricos se conservan o se redirigen ([aliases](curriculum/aliases.json)).
4. **Transparencia del estado.** Cada clase muestra su estado real; el [estado del programa](docs/status.md) se actualiza con cada cambio.
5. **Seguridad y ética.** No hay dinero real, ni conexión a operadores, ni datos personales. Véase [ética y gobernanza](docs/ETICA.md).

## Ciclo de vida de una clase

```mermaid
stateDiagram-v2
    [*] --> Inventariada
    Inventariada --> Planificada: revisión del bloque
    Planificada --> EnDesarrollo
    EnDesarrollo --> Desarrollada: validador estricto en verde
    Desarrollada --> Revisada: revisión independiente
    Revisada --> Aprobada: aprobación humana
    Aprobada --> Publicada
    Publicada --> PendienteActualizacion: fuente o norma cambia
    PendienteActualizacion --> EnDesarrollo
```

## Decisiones

Los cambios de alcance, licencia o identidad se registran en [CHANGELOG.md](CHANGELOG.md) y [docs/LICENSING_HISTORY.md](docs/LICENSING_HISTORY.md). Las diferencias materiales con otros programas del propietario no se unifican en silencio: se documentan y se consultan.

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
