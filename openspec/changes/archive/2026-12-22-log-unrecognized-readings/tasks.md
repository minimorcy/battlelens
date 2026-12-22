## 1. Registro

- [x] 1.1 [diseño] `pipeline.py`: `log_misreads(readings, seen)` y llamada desde `_read_auto` en `app.py`.
- [x] 1.2 [mecánica] Test «Texto no reconocido»: en `tests/test_pipeline.py`, una lectura no reconocida con puntuación ≥ 50 se registra una vez con su texto y no se repite.
- [x] 1.3 [mecánica] Test «Texto que no es un nombre»: una lectura con puntuación < 50 o vacía no se registra.
- [x] 1.4 [mecánica] Test «Pokémon sin nivel»: un Pokémon reconocido sin nivel se registra una vez con sus lecturas.
- [x] 1.5 [mecánica] Test «Tope por sesión»: con 300 apuntes ya hechos no se registra nada más.

## 2. Cierre

- [x] 2.1 [mecánica] `CHANGELOG.md` (dos idiomas).

## Incidencias

- 1.3: la idea de filtrar por puntuación los textos que no son nombres no funciona: un diálogo («Guardar la partida» → Gurdurr, 78) puntúa como un nombre mal leído. Se deja el mínimo de 50 solo para el ruido y se añade un tope de 300 apuntes por sesión (tarea 1.5).
- sin delegar: 1.2-1.5 y 2.1 son cuatro tests de pocas líneas sobre la función recién escrita y dos líneas de CHANGELOG.
