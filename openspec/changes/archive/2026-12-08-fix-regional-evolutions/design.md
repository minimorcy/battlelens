## Context

`tools/build_dataset.py` elige una fila de `pokemon_evolution` por `evolved_species_id` (la primera, o la `is_default`). Ninetales tiene dos: Piedra Fuego (sin forma) y Piedra Hielo con `evolved_pokemon_form_id=10206` (`ninetales-alola`). `Pokedex.evolution_stages` solo conoce la condición de la especie.

## Decisions

### D1. Evolución por forma en el dataset
Las filas con `evolved_pokemon_form_id` se asignan a la forma de `pokemon_forms` con ese `id` (el diccionario de la forma recibe `"evolution"`, con el mismo formato que el de la especie). La condición de la especie se elige solo entre las filas sin `evolved_pokemon_form_id`; si no hay ninguna, se usa la regla actual. Así se cubren Alola, Galar, Hisui y Paldea sin listas a mano.

### D2. Cadena según la región mostrada
`evolution_stages(species_id, generation, lang, region=None)`: `region` es el prefijo regional de la forma mostrada (`alola`, `galar`, `hisui`, `paldea`), que `view` pasa cuando la forma es `kind == "regional"`. Para cada especie de la cadena, si tiene una forma regional cuyo `form` empieza por ese prefijo y con evolución propia, se usa esa condición; si no, la de la especie. Los nombres de las etapas no cambian.

**Alternativa descartada:** filtrar las ramas con `required_pokemon_form_id`. Cambia qué especies salen en la cadena y tiene casos raros (Meowth de Galar → Persian no existe, pero Persian no exige forma). Queda fuera; se anota como limitación.

## Risks / Trade-offs

- Las formas con condición igual a la de la especie no ganan nada, pero tampoco cambian.
- Hace falta regenerar `pokedex.json`; la caché `tools/.cache` ya tiene las columnas necesarias.
