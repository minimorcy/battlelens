## 1. Nombres

- [x] 1.1 [mecánica] `core/matcher.py`: añadir «X»→«H» a `PIXEL_CONFUSIONS` (D1); test en `tests/test_matcher_languages.py`: «Hatu» en un juego en español → Xatu (#178) con 97, y los tests de confusiones existentes siguen pasando.

## 2. Nivel

- [x] 2.1 [diseño] `vision/pixel_level.py`: dígitos de la fuente de DS de Gen IV (D2) y tratamiento de la sombra si hace falta (D3). Resuelto con D4: descartar el borde escalonado; los dígitos ya coinciden.
- [x] 2.2 [mecánica] Fixtures con los recortes `rival.png` de los informes de #14 (Xatu Lv48) y #2 (Misdreavus Lv9), y tests en `tests/test_pixel_level.py`: niveles 48 y 9; los tests de GBA siguen pasando.

## 3. Cierre

- [x] 3.1 [mecánica] `CHANGELOG.md` (dos idiomas): Xatu y el nivel en los juegos de DS de 4.ª generación.
- [x] 3.2 [mecánica] Cerrar #1 en GitHub indicando que ya está resuelta (con el permiso del usuario) y referenciar #2 y #14 en el PR.

## Incidencias

- 2.1: el plan (D2, añadir los dígitos de pret/pokeheartgold) partía de que la fuente de DS no se conocía. Al depurar los recortes reales, los dígitos ya coincidían con `latin_small`; el nivel 9 se perdía por un trozo del borde de la caja tomado como glifo. Se resolvió con D4 (design.md).
- sin delegar: 3.2 eran dos comandos de `gh` (cerrar #1 y referenciar #2 y #14 en el PR), con el permiso del usuario. Antes se comprobó con el informe de #1 que «yanask*» ya da Yamask (#562) con 97.
