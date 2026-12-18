## Qué cambia

<!-- Resumen breve y el ID de las clases o documentos afectados. -->

## Por qué

## Cómo se verificó

- [ ] `python3 -m unittest discover -s tests -v`
- [ ] `python3 scripts/audit_curriculum.py --strict`
- [ ] `python3 scripts/validate_lesson.py <clase> --run-code` (si hay clases)
- [ ] `python3 scripts/build_chrome.py` y `python3 scripts/check_links.py`

## Lista de control

- [ ] No renumera ni elimina identificadores (se usan alias)
- [ ] Las referencias existen y respaldan lo que se afirma; lo no consultado está rotulado
- [ ] Datos sintéticos; sin PII, credenciales, apuestas ni conexión a operadores
- [ ] Licencias: MIT (código) / CC BY-NC-SA 4.0 (contenido); terceros según su licencia
- [ ] Declaro si usé IA y qué comprobé personalmente
- [ ] No cambia la versión ni crea releases
