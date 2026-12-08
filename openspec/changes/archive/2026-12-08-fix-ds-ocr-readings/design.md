## Context

El OCR de Windows no admite fuentes propias. Para la fuente de GBA ya se resolvió con dos remedios baratos: letras confundidas en el matcher (`PIXEL_CONFUSIONS`) y dígitos comparados con patrones en `vision/pixel_level.py`. Este cambio aplica lo mismo a la fuente de DS de 4.ª generación.

Lecturas reales (informes de #14 y #2): «Hatu» ×14 para Xatu Lv48; «ñisdreavus LOS», «Lug», «LI..S» para Misdreavus Lv9. Los dígitos del DS llevan una sombra gris clara a la derecha y abajo.

## Decisions

### D1. «X» ↔ «H» en las letras confundidas
`PIXEL_CONFUSIONS = str.maketrans("ADWMX", "ROUNH")`. Comprobado sobre el índice completo: ningún par de nombres pasa a colisionar.

### D2. Dígitos de la fuente de DS
Se añade a `_FONTS` el juego de dígitos de la fuente de combate de Gen IV (fuente de los recuadros de HP en pret/pokeheartgold, la misma que usan DPPt), en el mismo formato de texto `#`/`.`. Se valida contra los recortes reales de los informes (Lv48, Lv9, Lv55, Lv12).

### D3. Sombra del texto
Si la sombra gris supera el umbral de Otsu y engorda los glifos, se separa la tinta de la sombra quedándose con el tono más oscuro del recorte antes de partir en glifos. Solo se toca si los fixtures lo exigen; los de GBA deben seguir pasando.

### D4. Borde escalonado de la caja de DS (descubierto al aplicar)
Con los recortes reales, los dígitos de DS (4, 8, 5, 1, 2, 9) ya coinciden con los patrones de `latin_small` de Gen III: no hace falta añadir una fuente. El fallo de #2 venía de un trozo del borde escalonado de la caja, a la derecha del 9: medía menos que la franja, se tomaba por un glifo y cortaba la lectura. Se descartan los glifos con filas vacías por medio (un dígito tiene tinta en todas sus filas). D2 y D3 quedan sin aplicar; si aparece un dígito de DS que no coincida (0, 3, 6 o 7 no se han visto), se añade entonces su patrón.

## Risks / Trade-offs

- Un patrón mal copiado daría un nivel erróneo en lugar de desconocido. Mitigación: `MAX_ERROR` igual y test con los recortes reales.
- Unificar X/H resta 3 puntos a la lectura correcta de un nombre con H, sin cambiar el ganador (sin colisiones).
