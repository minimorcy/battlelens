## 1. Dataset

- [x] 1.1 [diseño] `tools/build_dataset.py`: evolución por forma con `evolved_pokemon_form_id` y condición de especie solo de filas sin forma de destino (D1); test en `tests/test_build_dataset.py` con una fila de Ninetales normal (Piedra Fuego) y otra de Alola (Piedra Hielo).
- [x] 1.2 [mecánica] Regenerar `src/battlelens/data/pokedex.json` con `tools/build_dataset.py` (usando la caché) y comprobar que `ninetales-alola` trae `ice-stone` y la especie 38 sigue con `fire-stone`.

## 2. Ficha

- [x] 2.1 [diseño] `core/pokedex.py`: `Form.evolution`, carga desde el JSON y `evolution_stages(..., region)` usada desde `view` (D2).
- [x] 2.2 [mecánica] Tests en `tests/test_games_and_forms.py`: Vulpix de Alola (forma elegida y automática en `sun-moon`) → Ninetales (Piedra Hielo); Vulpix normal → Piedra Fuego; una cadena sin formas sigue igual.

## 3. Documentación

- [x] 3.1 [mecánica] `CHANGELOG.md` (dos idiomas): la evolución de las formas regionales muestra su propia condición.

## Incidencias

- sin delegar: 1.2 era un solo comando (`tools/build_dataset.py` con caché) más una comprobación; ninguna especie cambió de condición respecto al JSON anterior.
