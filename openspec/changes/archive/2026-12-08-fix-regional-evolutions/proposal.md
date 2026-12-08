## Why

La ficha de una forma regional muestra en «Evolución» la condición de la forma normal: Vulpix de Alola sale con «Piedra Fuego» cuando evoluciona con Piedra Hielo. El generador del dataset guarda una sola condición por especie y descarta las filas de PokéAPI marcadas con `evolved_pokemon_form_id`, que son las de las formas regionales.

## What Changes

- El dataset guarda, además de la condición de cada especie, la condición de cada forma regional que tenga una propia (p. ej. Ninetales de Alola: Piedra Hielo).
- La condición de la especie sale solo de las filas sin forma de destino, así que ya no la pisa la de una forma regional.
- Cuando la ficha muestra una forma regional (elegida o automática por juego), la cadena evolutiva usa la condición de la forma de esa misma región en cada especie que la tenga, y la de la especie en el resto.
- Se regenera `pokedex.json`.
- Fuera de alcance: ocultar ramas exclusivas de otra forma (p. ej. Perrserker en la cadena de Meowth de Kanto). La cadena se sigue mostrando entera, como ahora.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `pokemon-data`: la cadena evolutiva usa la condición de la forma regional mostrada.

## Impact

- Código: `tools/build_dataset.py` (evoluciones por forma), `core/pokedex.py` (`Form.evolution`, `evolution_stages` con forma, llamada desde `view`), `src/battlelens/data/pokedex.json` regenerado.
- Tests: `tests/test_build_dataset.py` y `tests/test_games_and_forms.py`.
- Guía de uso: no la afecta (la sección «Evolución» se explica igual).
- `CHANGELOG.md` (dos idiomas): corrección visible.
