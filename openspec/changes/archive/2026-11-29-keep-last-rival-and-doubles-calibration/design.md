## Context

- La detección oculta la ficha cuando, vencido `detection.hide_after_seconds` con la huella distinta, una relectura por OCR no ve rival (`BattleDetector.on_frame` → `RECOGNIZE` con `_confirming`, `on_result` → `HIDE`). Con `0` no hay relectura ni `HIDE`: un rival nuevo la sustituye por la vía normal (`SHOW`). Ese camino ya existe y se usa hoy.
- `_calibrate_new_with` (app.py) encadena `CalibrationDialog` para rival y, opcionales, `own` y `moves`. La región `rival2` solo se calibra después, con «Recalibrar» o con el atajo.
- `CalibrationDialog` pone el objetivo en negrita dentro de un párrafo de ayuda normal encima de la captura.

- `_end_battle` (app.py) oculta el overlay y la ficha del stream; en modo Panel, `overlay.hide()` deja el hueco con «Esperando combate…».

## Goals / Non-Goals

**Goals:**
- Más margen para mirar tu equipo sin perder la ficha, que sigue ocultándose al salir del combate, sin opciones nuevas.
- Crear un perfil de dobles en una sola pasada de «Calibrar a mano…».
- Que se vea de un vistazo qué hay que seleccionar en cada paso.

**Non-Goals:**
- Distinguir la pantalla del equipo del final del combate (no hay señal fiable en el OCR).
- Añadir el 2.º rival a los presets.
- Migrar los `config.toml` existentes: quien ya tiene `hide_after_seconds = 4` guardado lo conserva.

## Decisions

- **D1. Solo cambia el valor por defecto** (`Config.detection_hide_after_seconds = 6.0`). Alternativas descartadas: `0` (la ficha quedaría a la vista tras el combate, y el usuario quiere que se oculte) y una lógica nueva para distinguir la pantalla del equipo (no hay señal fiable). Quien necesite más tiempo puede subirlo en Ajustes → Ficha, y con `0` no se oculta.
- **D1b. Panel: `_end_battle` no oculta la ficha si `self.panel.docked`**. La detección sigue marcando el fin (`_shown = None`), así que el mismo rival en otro combate se vuelve a dibujar sin problema. La ficha del stream (OBS) se sigue ocultando: el panel es para quien juega y el stream para el público. El atajo de ocultar y la ✕ se comportan igual que ahora.
- **D2. Paso del 2.º rival justo detrás del rival** (`for role in ("rival2", "own", "moves")`, títulos `n/4`), con el mismo `optional=True` y `recapture` que los demás y anclado con `_anchor_region`. Va pegado al rival porque se dibuja en la misma zona de la pantalla.
- **D3. Encabezado del objetivo**: un `QLabel` propio encima de la ayuda con el texto del objetivo (p. ej. «Nombre del Pokémon rival»), en fuente grande y en negrita, con el color de acento del tema. La ayuda (teclas y «es opcional») se queda debajo, en texto secundario. Así no cambian los textos traducibles existentes más que lo justo.

## Risks / Trade-offs

- Si miras tu equipo más de 6 s, la ficha se oculta y vuelve al regresar al combate (se relee el nombre). Es el mismo comportamiento que hoy, con 2 s más de margen.
- La calibración a mano pasa a tener un paso más. Es opcional, se salta con Esc.
