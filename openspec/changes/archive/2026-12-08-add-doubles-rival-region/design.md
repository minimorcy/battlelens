## Context

`Profile.regions()` devuelve `rival`, `rival2` y `own`. `crop_regions` recorta todas y `read_regions` las lee, tanto en `RecognitionPipeline.run` (reconocer ahora) como en `Controller._read_auto` (detección automática). La huella de detección combina todos los recortes.

## Decisions

### D1. Rol nuevo `rival_doubles`
Campo `Profile.rival_doubles_region: Region | None`, rol `"rival_doubles"` en `with_role_region`, `placed` lo mueve con el resto y `to_dict`/`from_dict` lo guardan (ausente = None). `regions()` lo incluye tras `rival2`, así que entra en la huella: los cambios en la caja de dobles también disparan el reconocimiento.

### D2. Decisión individual/doble en `read_regions`
Es el único punto común a los dos caminos de lectura. Si hay recorte `rival_doubles`, se lee primero `rival2`; si reconoce especie, el combate es doble y el resultado `rival` sale de leer el recorte `rival_doubles`; si no, de leer `rival`. El diccionario devuelto no incluye `rival_doubles`, así que `levels_of`, la clave `(rival, rival2, own)` y el resto no cambian. `RecognitionPipeline.run` usa para el volcado de depuración el recorte que se leyó de verdad.

Sin región de dobles, el comportamiento es exactamente el actual.

### D3. Orden de las fichas
`app.py` compara la x del 2.º rival con la del rival para ordenar las fichas. Con región de dobles, compara con esa.

### D4. Calibración y menús
Calibración a mano: rival (1/5), rival_doubles (2/5, opcional), rival2, own, moves. La bandeja, el atajo de calibrar y `REGION_ROWS` de Ajustes añaden la fila «1.er rival (combates dobles)», que se puede quitar. Al aplicar un preset se conserva y se lleva a la nueva imagen del juego, igual que `rival2`.

## Risks / Trade-offs

- Si en individuales algo legible cae dentro de la región del 2.º rival y se reconoce como especie, el combate se toma por doble. Es el mismo riesgo que hoy con el 2.º rival y se evita calibrando una región ajustada.
- En dobles se lee `rival2` antes que el rival: el orden de las lecturas cambia, pero no su número.
