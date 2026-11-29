## MODIFIED Requirements

### Requirement: Generaciones en la cabecera de la ficha
La cabecera de la ficha SHALL mostrar, en los modos Normal y Competitivo y junto al número de la Pokédex, el texto «Gen N» con la generación en la que debutó la forma mostrada: la del juego de debut de la forma si es una forma con juego de debut conocido, y si no la de la especie. Al pasar el ratón, MUST mostrarse un texto traducido que lo explique.

#### Scenario: Especie base
- **WHEN** se reconoce Bidoof
- **THEN** la cabecera muestra «Gen 4»

#### Scenario: Forma regional
- **WHEN** la ficha muestra Zigzagoon de Galar
- **THEN** la cabecera muestra «Gen 8»

#### Scenario: Mega
- **WHEN** la ficha muestra Mega Charizard X
- **THEN** la cabecera muestra «Gen 6»
