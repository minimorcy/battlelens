## Why

Al ver la ficha de un Pokémon no se sabe en qué generaciones aparece: si está en tu juego, si se quedó fuera de Espada/Escudo o si es exclusivo de unos pocos títulos. El dato ya está en `learnsets.json` (qué grupos de versiones tienen movimientos para cada Pokémon), así que se puede mostrar sin regenerar el dataset.

## What Changes

- La cabecera de la ficha (overlay y panel, modos Normal y Competitivo) muestra una tira con los números de generación del 1 al 9, debajo de los tipos y junto a la imagen del Pokémon. Las generaciones en las que aparece van resaltadas y el resto atenuadas.
- Al pasar el ratón por la tira, un texto traducible dice en qué generaciones aparece.
- Se usa la forma mostrada (p. ej. Zigzagoon de Galar → solo la 8); si la forma no tiene datos (algunas megas), se usa el Pokémon base.
- Si falta `learnsets.json` o el Pokémon no tiene datos, la cabecera sale sin tira, igual que ahora.
- Limitación conocida: PokéAPI aún no trae movimientos de Leyendas Z-A, Mega Dimension ni Champions, así que esos juegos no cuentan. Los DLC no tienen entradas propias, pero ya los cubre el juego base.
- Fuera de alcance: la ficha del modo stream (HTML para OBS) y regenerar el dataset.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `battle-overlay`: la ficha muestra además las generaciones en las que aparece el Pokémon.

## Impact

- Código: `core/learnsets.py` (nuevo `Learnsets.generations`), `ui/overlay.py` (tira en `_header`), catálogo inglés en `i18n/`.
- Tests: `Learnsets.generations` y la tira en la ficha; puede afectar a los tests de altura de la ficha.
- Guía de uso (`site/guide.html`, es y en): apartado de las secciones de la ficha (añadir «Generaciones» junto a «Captura») y el párrafo que dice qué se muestra siempre; capturas de la ficha regeneradas con `tools/make_guide_screenshots.py`.
- `README.md`, `README.es.md` y `CHANGELOG.md` (dos idiomas).
