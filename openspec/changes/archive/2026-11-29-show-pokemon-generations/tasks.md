## 1. Datos

- [x] 1.1 [mecánica] Añadir `Learnsets.generations(pokemon)` en `core/learnsets.py` (D1) y sus tests: Bidoof → (4, 5, 6, 7, 8), Meltan → (7, 8), `zigzagoon-galar` → (8,), Pokémon desconocido → ().

## 2. Ficha

- [x] 2.1 [diseño] Tira de generaciones en `PanelWindow._header` (D2-D5), con tooltip traducido y entrada en el catálogo inglés de `i18n/`.
- [x] 2.2 [mecánica] Tests de la ficha: Bidoof muestra la tira con 4-8 resaltadas; sin `learnsets.json` no hay tira; los tests de altura existentes siguen pasando.

## 3. Guía de uso y documentación

- [x] 3.1 [mecánica] Guía de uso: en `site/guide.html` (es y en) añadir «Generaciones» a las secciones de la ficha, incluirla en lo que se muestra siempre y anotar la limitación de Z-A/Champions; regenerar capturas con `uv run python tools/make_guide_screenshots.py`; pasar `uv run pytest tests/test_site.py`.
- [x] 3.2 [mecánica] `README.md`, `README.es.md` y `CHANGELOG.md` (dos idiomas).

## Incidencias

- sin delegar: 1.1 era un método de una línea y cuatro asserts.
- `uv run` falla al sincronizar porque BattleLens está abierto y bloquea `battlelens.exe`; los tests se lanzan con `uv run --no-sync`.
