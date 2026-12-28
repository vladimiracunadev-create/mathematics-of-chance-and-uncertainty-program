<!-- cabecera:inicio -->
<div align="center">

# 🧰 Instalación

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1203 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1203-2e8b57?style=flat-square)](docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](LICENSE-CONTENT.md)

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
![Mapa de la página: Instalación](assets/diagramas/paginas/install.svg)
<!-- figura:fin -->

Para **leer** el programa no necesitas instalar nada: abre el [mapa curricular](curriculum/README.md) o las [clases desarrolladas](docs/status.md). Para ejecutar los laboratorios y las pruebas necesitas **Python 3.10 o superior**; no hay dependencias obligatorias.

## Perfiles

| Perfil | Para qué | Requisitos |
|---|---|---|
| 🪶 Ligero | Leer, ejecutar laboratorios L01–L20 y pruebas | Python 3.10+, sin paquetes |
| 🔬 Científico | Notebooks con gráficos (opcional) | NumPy, Pandas, Matplotlib o Colab |
| 🛠️ Desarrollo | Contribuir con código | Git, `uv` (recomendado) |
| 🌐 Portal | Ver el sitio estático | Cualquier navegador; `python -m http.server` |
| 🐳 Docker | Servir el portal en un contenedor | Docker (opcional) |

No se exige GPU, hardware cuántico, Docker ni servicios de pago. Perfiles de IA y cuántica son futuros y opcionales (véase la [hoja de ruta](ROADMAP.md)).

## Obtener el repositorio

```bash
git clone https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program.git
```

```bash
cd mathematics-of-chance-and-uncertainty-program
```

## Comprobar que funciona

Con uv:

```bash
uv run python -m unittest discover -s tests -v
```

Sin uv, en Linux, macOS o Chromebook con Linux:

```bash
python3 -m unittest discover -s tests -v
```

Sin uv, en Windows:

```powershell
py -3 -m unittest discover -s tests -v
```

## Comandos

Sustituye `python3` por `uv run python` o `py -3` según tu caso.

| Quiero | Comando |
|---|---|
| Ejecutar el laboratorio 6 | `python3 src/chance_lab.py 6` |
| Cambiar la semilla | `python3 src/chance_lab.py 7 --seed 123` |
| Laboratorio patrimonial (datos sintéticos) | `python3 src/wealth_lab.py` |
| Auditar el currículo | `python3 scripts/audit_curriculum.py --strict` |
| Validar una clase desarrollada | `python3 scripts/validate_lesson.py curriculum/B01/B01-C01.md --run-code` |
| Comprobar enlaces internos | `python3 scripts/check_links.py` |
| Regenerar cabeceras y pies | `python3 scripts/build_chrome.py` |
| Ver el portal | `python3 -m http.server 8000 --directory portal` y abrir <http://localhost:8000> |
| Revisión de un registro | `python3 harness/review.py registro.json` |

## Notebooks

Los 20 notebooks de [`notebooks/`](notebooks/) son autónomos: se pueden abrir en Google Colab (subir el archivo) o en Jupyter local. No dependen de archivos ocultos.

## Docker (opcional)

```bash
docker compose up --build
```

```bash
docker compose down
```

Solo levanta el portal. No elimina contenedores ni volúmenes de otros proyectos.

## Problemas frecuentes

| Síntoma | Causa probable | Solución |
|---|---|---|
| `python3: command not found` en Windows | El lanzador es `py` | Usa `py -3` |
| `ModuleNotFoundError: src` | Estás fuera de la raíz | `cd` a la raíz del repositorio |
| Un laboratorio difiere en el último decimal | Coma flotante entre plataformas | Las pruebas usan tolerancia; es esperable |
| El portal no carga datos | Abierto sin servidor y con restricciones del navegador | Usa `python -m http.server` |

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
