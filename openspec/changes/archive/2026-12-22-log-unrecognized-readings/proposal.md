## Why

Para arreglar los nombres que el OCR lee mal hacen falta las lecturas reales, y hoy no quedan en ningún sitio: la detección automática (unas 4.300 líneas del `app.log` de dos meses de partidas) solo apunta la especie detectada. El texto del OCR solo se registra en el reconocimiento manual (147 lecturas). Tampoco queda rastro de los niveles que no se leen (Pancham sin nivel 6 de 15 veces).

## What Changes

- La detección automática apunta en `app.log` el texto del OCR de cada región que no reconoce (con el nombre más parecido y su puntuación) y el de cada Pokémon reconocido sin nivel (con todas las lecturas).
- Una sola vez por texto (o por especie sin nivel) en cada sesión, y solo si la puntuación llega a 50, con un tope de 300 apuntes por sesión, para no llenar el registro. Los textos de diálogos y menús con alguna palabra parecida a un nombre también se apuntan: no se distinguen por la puntuación.
- Sin cambios en el matcher ni en la lectura del nivel: se decidirán con los datos que salgan.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `battle-detection`: la detección automática registra las lecturas no reconocidas y los niveles no leídos.

## Impact

- Código: `pipeline.py` (función nueva `log_misreads`), `app.py` (`_read_auto`).
- Tests: `tests/test_pipeline.py`.
- Guía de uso y README: no les afecta (el registro ya viaja en el informe de problemas).
- `CHANGELOG.md` (dos idiomas).
