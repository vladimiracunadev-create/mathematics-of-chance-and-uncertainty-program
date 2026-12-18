# Reglas de mantenimiento

- Identidad: `mathematics-of-chance-and-uncertainty-program`, programa de aprendizaje e investigación. No es una plataforma de apuestas.
- Mantener la versión 0.1.0 durante la construcción inicial; no incrementar versión ni crear releases sin autorización expresa.
- Leer README, `curriculum/summary.json` y `docs/status.md` antes de editar.
- Preservar identificadores, alias, laboratorios L01–L20 y sus resultados de referencia; ampliar sin eliminar.
- Una clase solo pasa a «desarrollada» si `python scripts/validate_lesson.py <archivo> --run-code` no da errores. Nunca se declara «completa» sin revisión humana independiente.
- No inventar fuentes, DOI, páginas, leyes, cifras de premios ni biografías. Lo no consultado se rotula «consulta en línea no verificada».
- Datos sintéticos o públicos autorizados; sin PII, sin credenciales, sin transacciones, sin conexiones a operadores o bancos.
- Todo cambio de código lleva pruebas ejecutadas: `python3 -m unittest discover -s tests -v`.
- Tras editar documentos: `python3 scripts/build_chrome.py` y `python3 scripts/check_links.py`.
- Licencias: código MIT; contenido educativo original CC BY-NC-SA 4.0; terceros según su licencia.
- Sin force push, sin reescribir tags existentes.
