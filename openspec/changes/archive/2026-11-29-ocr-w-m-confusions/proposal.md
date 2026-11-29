## Why

El OCR lee «Pawmo» como «p auno»: confunde la «W» con «u» y la «M» con «n». En un nombre de 5 letras, dos letras mal dejan la coincidencia en 75 puntos, bajo el umbral de 80, y el rival queda sin reconocer.

## What Changes

- La lista de letras que el OCR confunde se amplía con «W»↔«U» y «M»↔«N» (antes solo «A»↔«R» y «D»↔«O»), con la misma penalización de 3 puntos.
- Efecto colateral comprobado: «lanask*» en un juego en español, mala lectura de Yamask, pasa a reconocerse como Yamask (80,3) en lugar de quedar sin reconocer.

## Capabilities

### New Capabilities

### Modified Capabilities
- `name-recognition`: el requisito de coincidencia aproximada incluye las nuevas letras confundidas.

## Impact

`src/battlelens/core/matcher.py` (`PIXEL_CONFUSIONS`), `tests/test_matcher_languages.py` y un test nuevo para «p auno LV22».
