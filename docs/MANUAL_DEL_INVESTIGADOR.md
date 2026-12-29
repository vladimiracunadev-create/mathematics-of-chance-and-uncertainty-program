<!-- cabecera:inicio -->
<div align="center">

# 🔬 Manual del investigador

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1460 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1460-2e8b57?style=flat-square)](../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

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
![Mapa de la página: Manual del investigador](../assets/diagramas/paginas/docs_manual_del_investigador.svg)
<!-- figura:fin -->

Cómo plantear, ejecutar y registrar una investigación dentro del programa, con el protocolo de [`research/protocol.md`](../research/protocol.md).

## 🔬 Ciclo de una investigación

```mermaid
flowchart LR
    A["Pregunta<br/>y alcance"] --> B["Hipótesis falsable<br/>+ prerregistro"]
    B --> C["Fuentes, licencia,<br/>hash y fecha"]
    C --> D["Línea base<br/>y métricas fijadas"]
    D --> E["Experimento<br/>con semilla"]
    E --> F["Resultados<br/>incluidos los negativos"]
    F --> G["Revisión independiente<br/>humana"]
    G --> H["Publicar limitaciones<br/>y reproducibilidad"]
```

## 📋 Protocolo mínimo

| Paso | Qué se hace | Por qué |
|---|---|---|
| 1. Hipótesis | Enunciado que pueda refutarse, escrito **antes** de ver resultados | Evita ajustar la pregunta a los datos |
| 2. Fuentes | Registrar autor, título, fecha, URL o DOI, licencia y hash | Trazabilidad y derechos |
| 3. Separación de datos | Entrenamiento, validación y prueba, **por tiempo** cuando hay orden temporal | Previene la fuga de datos |
| 4. Línea base | Un método simple de referencia | Sin ella, una mejora no significa nada |
| 5. Métricas | Fijarlas de antemano (p. ej. Brier, log loss, calibración) | Evita elegir la que favorece |
| 6. Incertidumbre | Intervalos, sesgo, multiplicidad de pruebas, sobreajuste | Un número sin incertidumbre está incompleto |
| 7. Negativos | Registrar lo que no funcionó | Contrarresta el sesgo de publicación |
| 8. Revisión | Persona independiente y humana | Un agente no certifica su propio trabajo |

## ✅ Qué cuenta como evidencia

| Tipo | Uso |
|---|---|
| Demostración | Establece un resultado para todos los casos del dominio |
| Cálculo exacto | Establece el valor concreto; sirve para validar simulaciones |
| Simulación | Estima y explora; **no demuestra** |
| Verificación finita | Comprueba casos concretos; no equivale a demostrar para todos |
| Fuente primaria o académica | Respalda hechos históricos, jurídicos y empíricos |
| Prensa o divulgación | Contexto, nunca evidencia única |

Véanse [fuentes y evidencia](FUENTES.md) y [validación](VALIDACION.md).

## 🧾 Registro de revisión

El [harness](../harness/README.md) valida la estructura de un registro (autor y revisor distintos, evidencia, limitaciones):

```bash
python3 harness/review.py research/example-review.json
```

El harness **no** comprueba que la revisión humana realmente ocurriera.

## 🚫 Límites

No conectar experimentos a dinero real, operadores, bancos ni exchanges; no inferir perfiles de personas; no predecir RNG externos; no explotar vulnerabilidades de plataformas reales. Véase [ética](ETICA.md).

## 🤖 Con apoyo de agentes

Las especificaciones de [agentes y subagentes](DOCUMENTACION_DE_AGENTES.md) definen roles de investigación y de revisión. Son especificaciones, no servicios en ejecución.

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
