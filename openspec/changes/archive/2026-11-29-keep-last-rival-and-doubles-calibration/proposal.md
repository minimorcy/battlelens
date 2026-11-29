## Why

Cuando miras tu equipo en mitad del combate para decidir a quién sacar, el nombre del rival deja de verse y, a los 4 s, la ficha se oculta: justo cuando más la necesitas para comparar. BattleLens no puede distinguir esa pantalla del final del combate, pero la ficha sí debe desaparecer al salir del combate; un plazo algo mayor da margen para el vistazo sin dejarla a la vista después.

Además, «Calibrar a mano…» no pide la región del 2.º rival: quien juega combates dobles tiene que crear el perfil y luego recalibrar desde otro sitio. Y el diálogo de calibración dice qué hay que seleccionar con un texto pequeño arriba que pasa desapercibido.

## What Changes

- `detection.hide_after_seconds` pasa por defecto de `4` a `6` segundos: margen para mirar tu equipo sin que la ficha se oculte, y sigue ocultándose al salir del combate. Con `0` se queda con el último rival hasta que entre otro (Ajustes → Ficha). Los `config.toml` existentes conservan el valor que ya tengan guardado.
- En modo Panel, el fin del combate ya no quita la ficha: el panel conserva la del último rival hasta que entre otro o la ocultes a mano. En modo Overlay se oculta como hasta ahora.
- La calibración a mano de un perfil nuevo añade un paso opcional para el 2.º rival (combates dobles): rival, 2.º rival, tu Pokémon y menú de ataques (4 pasos).
- El diálogo de calibración destaca qué hay que seleccionar: el objetivo («nombre del Pokémon rival», etc.) sale como encabezado grande y visible encima de la captura, y las teclas quedan como texto secundario.

## Capabilities

### New Capabilities

### Modified Capabilities
- `battle-detection`: el plazo por defecto para ocultar la ficha al terminar el combate pasa de 4 s a 6 s.
- `panel-window`: al terminar el combate el panel conserva la ficha del último rival.
- `game-profiles`: la calibración a mano de un perfil nuevo incluye el paso opcional del 2.º rival y el diálogo muestra el objetivo de forma destacada.

## Impact

- Código: `core/config.py` (valor por defecto y plantilla), `app.py` (`_end_battle`, `_calibrate_new_with`), `ui/calibrator.py` (encabezado del objetivo), catálogo inglés en `i18n/`.
- Tests: `test_profiles_config.py` (valor por defecto), tests de la secuencia de calibración a mano y del diálogo.
- Guía de uso (`site/guide.html`, es/en): apartado «Calibrar a mano» (cuatro pasos con el 2.º rival), valor por defecto de «Ocultar al terminar el combate tras» en Ajustes → Ficha, el panel al terminar el combate, y la captura del diálogo de calibración si aparece en el script de capturas.
- `README.md` / `README.es.md` (tabla de configuración: `hide_after_seconds` = `6`) y `CHANGELOG.md` en los dos idiomas.
