## ADDED Requirements

### Requirement: Nivel por la forma de los dígitos
El sistema SHALL leer el nivel comparando los dígitos que siguen a «Lv» al final de la fila de texto con los patrones de las fuentes pixeladas conocidas: las dos de Gen III (GBA), cuyos dígitos comparte la de combate de Gen IV (DS). Los trozos del borde de la caja (con filas vacías por medio) no cuentan como dígitos. Solo MUST aceptar un dígito casi idéntico a su patrón; si algún dígito no coincide, este método no da nivel y se usan las lecturas del OCR.

#### Scenario: Nivel de un dígito en DS
- **WHEN** el recorte del rival es «Misdreavus♀ Lv9» en HeartGold/SoulSilver y el OCR lee «Lug» o «LOS»
- **THEN** el nivel es 9

#### Scenario: Nivel de dos dígitos en DS
- **WHEN** el recorte del rival es «Xatu♂ Lv48» en HeartGold/SoulSilver
- **THEN** el nivel es 48

#### Scenario: Fuente desconocida
- **WHEN** los dígitos no coinciden con ningún patrón
- **THEN** este método no da nivel y se usa el de las lecturas del OCR
