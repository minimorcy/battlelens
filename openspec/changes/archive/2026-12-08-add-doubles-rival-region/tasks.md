## 1. Perfil

- [x] 1.1 [mecánica] `core/profiles.py`: campo `rival_doubles_region`, rol `"rival_doubles"` en `with_role_region`, `placed`, `regions()`, `to_dict`/`from_dict` (D1); tests: guardar y cargar, perfil antiguo sin la región, quitarla.

## 2. Lectura

- [x] 2.1 [diseño] `pipeline.py`: elección individual/doble en `read_regions` y recorte del volcado en `RecognitionPipeline.run` (D2).
- [x] 2.2 [mecánica] Tests en `tests/test_pipeline.py` con un OCR falso: sin región de dobles se lee `rival`; con ella y `rival2` reconocido se lee `rival_doubles`; con ella y `rival2` vacío se lee `rival`; el resultado nunca trae la clave `rival_doubles`.

## 3. Interfaz

- [x] 3.1 [diseño] `app.py`: calibración guiada en 5 pasos, `REGION_TARGETS`, conservar la región al aplicar un preset, orden de las fichas (D3) y diccionarios de regiones; `ui/settings.py` (`REGION_ROWS`) y `ui/tray.py`; catálogo inglés en `i18n/`.
- [x] 3.2 [mecánica] Ajustar los tests de calibración, Ajustes y bandeja (títulos 1/5 … 5/5, fila y entradas nuevas).

## 4. Guía de uso y documentación

- [x] 4.1 [mecánica] Guía de uso: en `site/guide.html` (es y en) explicar la región «1.er rival (combates dobles)» en calibración, regiones del perfil, menú de la bandeja y Ajustes; regenerar capturas con `uv run python tools/make_guide_screenshots.py`; pasar `uv run pytest tests/test_site.py`.
- [x] 4.2 [mecánica] `README.md`, `README.es.md` y `CHANGELOG.md` (dos idiomas).

## Incidencias

- La bandeja ya no tiene submenú «Regiones del perfil»: las regiones se gestionan desde «Modificar o crear perfil…» (bandeja y atajo) y Ajustes, que salen de `REGION_ROWS`. Por eso `ui/tray.py` no cambia; basta la fila nueva.
- `make_guide_screenshots.py` regenera todas las capturas con ruido de píxeles; se restauraron las que no muestran la región nueva y solo se conservan `recalibrate.png` y `settings-profiles.png`.
