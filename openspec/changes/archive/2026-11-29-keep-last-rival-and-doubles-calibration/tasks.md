## 1. Ficha del último rival

- [x] 1.1 [mecánica] `Config.detection_hide_after_seconds` por defecto `6.0` (y el valor que use la plantilla de `config.toml`); actualizar `tests/test_profiles_config.py` (espera `6`) y comprobar que los tests de detección que fijan 4 s siguen pasando
- [x] 1.2 [mecánica] `_end_battle`: con `self.panel.docked` no llamar a `overlay.hide()` (el stream sí se oculta); test en el controlador de que en modo Panel la ficha sigue visible tras el fin del combate y en Overlay se oculta

## 2. Calibración a mano con 2.º rival

- [x] 2.1 [diseño] `_calibrate_new_with`: paso opcional `rival2` tras el rival, títulos `n/4`, y el perfil se crea con `rival2_region`
- [x] 2.2 [diseño] `CalibrationDialog`: encabezado destacado con el objetivo encima de la captura; la ayuda de teclas queda como texto secundario
- [x] 2.3 [mecánica] Textos nuevos en el catálogo inglés de `src/battlelens/i18n/`
- [x] 2.4 [mecánica] Tests: secuencia de 4 pasos en el controlador (dibujar rival y 2.º rival, saltar el resto → perfil con ambas regiones) y encabezado del diálogo

## 3. Documentación y cierre

- [x] 3.1 [mecánica] `site/guide.html` (es/en): «Calibrar a mano» con los cuatro pasos y el 2.º rival; «Ocultar al terminar el combate tras» con valor por defecto 6 s; en el apartado del panel, que al terminar el combate conserva la ficha del último rival; `uv run pytest tests/test_site.py`
- [x] 3.2 [mecánica] Regenerar capturas con `uv run python tools/make_guide_screenshots.py`
- [x] 3.3 [mecánica] `README.md` / `README.es.md` (`detection.hide_after_seconds` = `6`) y `CHANGELOG.md` en los dos idiomas
- [x] 3.4 [mecánica] Suite completa (`rtk test uv run pytest`)
- [ ] 3.5 [diseño] Prueba manual: perfil nuevo a mano con rival y 2.º rival en un combate doble; abrir el equipo en combate unos segundos y comprobar que la ficha sigue, y que se oculta al salir del combate

## Incidencias

- sin delegar: 1.1, 1.2, 2.3 y 2.4 eran de una o dos líneas cada una (valor por defecto, una entrada del catálogo, ajustes en tests ya existentes) y tocaban los mismos archivos que las tareas de diseño 2.1 y 2.2.
- El test del panel fallaba porque `PanelWindow.dock()` oculta la ficha al acoplarse; se muestra el combate después de acoplar.
- 3.5 (prueba manual en un combate doble real) queda pendiente del usuario: no se puede hacer desde la sesión. Suite: 636 pasan.
- Revisión: la guía decía que «Esperando combate…» solo sale si no ha habido combate; corregido (también sale al ocultar la ficha).
