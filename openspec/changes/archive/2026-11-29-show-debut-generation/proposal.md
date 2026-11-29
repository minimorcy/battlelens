## Why

La tira 1-9 de la 0.12.0 no se entiende: son nueve números sueltos sin rótulo, y la lista que sale de `learnsets.json` tampoco es fiable (no cuenta Z-A ni Champions, y «tener movimientos» no es «estar en el juego»). Basta con un dato claro: la generación en la que debutó el Pokémon.

## What Changes

- La tira de generaciones desaparece. Junto al número de la Pokédex, la cabecera muestra «Gen N», la generación en la que debutó la forma mostrada (Charizard → Gen 1; Mega Charizard X → Gen 6; Zigzagoon de Galar → Gen 8). Tooltip traducido: «Debutó en la generación N».
- Sale de `pokedex.json` (generación de la especie y juego de debut de la forma), sin `learnsets.json`, así que se ve siempre.
- Se elimina `Learnsets.generations`, que ya no usa nadie.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `battle-overlay`: la cabecera muestra la generación de debut en lugar de la tira 1-9.

## Impact

- Código: `core/pokedex.py` (`SpeciesView.debut`), `ui/overlay.py` (`_header`), `core/learnsets.py`, catálogo inglés en `i18n/`.
- Tests: `test_card_sections.py`, `test_competitive.py` y un test de `debut` en la vista.
- Guía (`site/guide.html`, es y en), capturas, `README.md`, `README.es.md` y `CHANGELOG.md`.
