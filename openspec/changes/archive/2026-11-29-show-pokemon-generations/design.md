## Context

`learnsets.json` guarda, por Pokémon (y forma), los grupos de versiones en los que tiene movimientos, y una tabla `version_groups` → (generación, orden). Es la mejor señal disponible de «en qué juegos aparece». `Learnsets` se carga una sola vez, en diferido (≈1 MB). La cabecera de la ficha se construye en `PanelWindow._header` (`ui/overlay.py`): nombre, tipos (con la imagen al lado si está activada) y captura.

## Goals / Non-Goals

**Goals:**
- Tira de generaciones 1-9 en la cabecera, siempre visible en Normal y Competitivo.
- Sin regenerar el dataset ni cambiar su formato.

**Non-Goals:**
- La ficha del modo stream.
- Distinguir «capturable» de «solo por intercambio o HOME».
- Hacer la tira ocultable desde Ajustes › Ficha.

## Decisions

- **D1. Fuente: `learnsets.json` en tiempo de ejecución.** Nuevo `Learnsets.generations(pokemon) -> tuple[int, ...]`, ordenada y sin repetidos, a partir de las claves de `_pokemon[pokemon]` y `_vg`. La alternativa era precalcularla en `tools/build_dataset.py` dentro de `pokedex.json`, pero obliga a regenerar todos los datos desde PokéAPI y arrastrar cambios ajenos. Cargar `Learnsets` en el modo Normal cuesta una lectura única de ≈1 MB.
- **D2. Forma mostrada, con el Pokémon base de respaldo.** `generations(view.pokemon)` y, si sale vacía, `generations(view.base_pokemon)`, igual que hace `_moves` con las megas.
- **D3. Presentación.** Fila de 9 etiquetas pequeñas (11 px) dentro del mismo bloque que los tipos, en la columna junto a la imagen, para no robar ancho al nombre. Resaltadas: color de texto normal y negrita; atenuadas: `theme.TEXT_MUTED` con poca opacidad. Tooltip traducible: «Aparece en las generaciones: 4, 5, 6, 7, 8». Sin prefijo «Gen» en la tira, para que quepa en la ficha estrecha y en el combate doble.
- **D4. Sin datos, sin tira.** Si `Learnsets.get()` lanza `LearnsetsMissingError` o la tupla sale vacía, no se añade nada.
- **D5. Generación máxima fija a `CURRENT_GENERATION` (9)**, la constante que ya existe en `core/pokedex.py`.

## Risks / Trade-offs

- [Leyendas Z-A, Mega Dimension y Champions no tienen movimientos en PokéAPI] → no cuentan; los Pokémon que solo estén ahí no tendrán la 9 resaltada. Se dice en la guía como limitación.
- [Aparecer en los datos ≠ ser capturable] → aceptado; el tooltip dice «aparece», no «se captura».
- [La cabecera crece unos 16 px] → la ficha se ajusta al alto de pantalla; se revisan los tests de altura.
