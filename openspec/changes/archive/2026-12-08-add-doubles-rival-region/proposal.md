## Why

En algunos juegos el nombre del rival no está en el mismo sitio en un combate individual que en uno doble. Con una sola región «Rival», o se calibra para individuales y en dobles se lee mal el primer rival, o al revés.

## What Changes

- El perfil admite una región opcional nueva, «1.er rival (combates dobles)», además de las actuales «Rival» (individuales), «2.º rival (combates dobles)», «Tu Pokémon» y «Menú de ataques».
- En cada lectura (reconocer ahora y detección automática), si el perfil tiene región de 1.er rival en dobles y la del 2.º rival reconoce un Pokémon, el combate se considera doble y el primer rival se lee en su región de dobles. Si no, se lee en la región «Rival», como ahora.
- La región del 2.º rival ya se lee en cada ciclo, así que comprobar si el combate es doble no añade lecturas; solo se lee la región de dobles en vez de la de individuales.
- La calibración a mano de un perfil nuevo pasa de 4 a 5 pasos: Rival, 1.er rival en dobles (opcional), 2.º rival, Tu Pokémon y Menú de ataques.
- La bandeja, el atajo de calibrar y Ajustes permiten calibrar y quitar la nueva región. Al aplicar un preset se conserva, igual que el 2.º rival.
- En dobles, el orden de las fichas en pantalla se calcula con la región del 1.er rival en dobles si existe.
- Los perfiles guardados sin la región nueva siguen funcionando igual.
- Fuera de alcance: dos regiones para tu Pokémon en dobles y presets con la región de dobles.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `game-profiles`: región opcional del 1.er rival en dobles en el modelo, la calibración a mano y las regiones opcionales.
- `name-recognition`: elección de la región del primer rival según el combate sea individual o doble.
- `battle-overlay`: el menú de la bandeja gestiona la región nueva.

## Impact

- Código: `core/profiles.py` (`rival_doubles_region`, `with_role_region`, `placed`, `regions`, `to_dict`/`from_dict`), `pipeline.py` (`read_regions` y `RecognitionPipeline.run`), `app.py` (calibración guiada, `REGION_TARGETS`, conservar la región al aplicar un preset, orden de las fichas, diccionarios de regiones), `ui/settings.py` (`REGION_ROWS`), `ui/tray.py`, catálogo inglés en `i18n/`.
- Tests: perfiles, pipeline (individual y doble), calibración y Ajustes.
- Guía de uso (`site/guide.html`, es y en): apartados de calibración, regiones del perfil, menú de la bandeja y Ajustes; capturas regeneradas con `tools/make_guide_screenshots.py`.
- `README.md`, `README.es.md` y `CHANGELOG.md` (dos idiomas).
