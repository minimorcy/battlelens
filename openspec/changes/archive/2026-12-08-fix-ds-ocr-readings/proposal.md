## Why

Dos issues abiertas vienen de la fuente pixelada de los juegos de DS de 4.ª generación (HGSS):

- #14: el OCR lee «Xatu» siempre como «Hatu». La X y la H no están entre las letras confundidas, así que la mejor coincidencia (Natu/Xatu) se queda en 75, bajo el umbral de 80, y el rival no se reconoce.
- #2: «Misdreavus Lv9» da el nombre bien, pero el nivel se lee como «LOS» o «Lug». El lector de nivel por la forma de los dígitos solo conoce las fuentes de GBA.

Se descarta, de momento, un OCR propio con la fuente de los juegos.

## What Changes

- El buscador de nombres unifica también «X» con «H» (penalización de 3 puntos, como el resto). Comprobado: sin colisiones nuevas entre nombres; «Hatu» da Xatu con 97.
- El lector de nivel por píxeles añade los dígitos 0-9 de la fuente de combate de los juegos de DS de 4.ª generación (Diamante/Perla/Platino y HGSS), tomados de pret/pokeheartgold como se hizo con pret/pokeemerald para GBA.
- Los recortes de los informes de #14 y #2 pasan a ser fixtures de test.
- #1 (Yamask leído como Yanma) ya está resuelta en la versión actual; se cierra sin cambios.
- Fuera de alcance: la fuente de 5.ª generación (BW/B2W2), sin informes de fallos.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `name-recognition`: la coincidencia aproximada unifica también «X» con «H».
- `level-reading`: el nivel se lee por la forma de los dígitos también en la fuente de DS de 4.ª generación.

## Impact

- Código: `core/matcher.py` (`PIXEL_CONFUSIONS`), `vision/pixel_level.py` (`_FONTS` y, si hace falta, el tratamiento de la sombra del texto de DS).
- Tests: `tests/test_matcher_languages.py`, `tests/test_pixel_level.py`, fixtures nuevos en `tests/`.
- Guía de uso: no la afecta.
- `CHANGELOG.md` (dos idiomas): corrección visible.
