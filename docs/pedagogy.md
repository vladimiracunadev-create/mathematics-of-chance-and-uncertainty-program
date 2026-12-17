# Estándar pedagógico

Una clase completa exige contexto, prerrequisitos, objetivos, definición formal y simple, fórmula con variables, unidades, ejemplo sencillo a avanzado, código reproducible y comentado, ejercicios resueltos, evaluación, fuentes, limitaciones y revisión humana. El contenido inicial incluye microclases, no sustituye un curso completo.

## Estándar ampliado (obligatorio para clases completas)

Cada clase canónica debe contener al menos **5.000 palabras sustantivas** en español (no se cuentan código, fórmulas aisladas, bibliografía, tablas de datos, navegación ni relleno); tres SVG originales y distintos con `viewBox`, `title`, `desc`, contraste, etiquetas y explicación; tres fuentes pertinentes comprobadas salvo excepción justificada y revisada; cinco ejercicios específicos resueltos; progresión desde intuición a formalización y práctica; código comentado y probado cuando proceda; revisión independiente de rigor, pedagogía, fuentes y licencias. Los mínimos globales se derivan de curriculum/summary.json y cambian con el temario; no son cifras alcanzadas.

La plantilla en `curriculum/templates/lesson.md` define los apartados. Ejecutar `python scripts/audit_curriculum.py` para un inventario preliminar de palabras; `--strict` rechaza declaraciones de completitud hasta incorporar la revisión integral y sus verificadores. Estos controles no certifican la calidad, la autenticidad de fuentes ni el contenido original. El prompt maestro actualizado externo especifica la implementación integral.

## Diseño orgánico

No asignar 20 clases por bloque ni dos fichas por tema. Determinar unidades por resultados de aprendizaje, profundidad, dependencias, práctica y evidencias. Usar la revisión por bloque, revisar solapamientos antes de redactar, separar solo conceptos autónomos y fusionar redundancias. La plantilla es orientativa: elegir demostración, caso histórico, análisis legal, práctica o simulación según la naturaleza de la clase. El mínimo de 5.000 palabras sigue vigente y no justifica relleno.
