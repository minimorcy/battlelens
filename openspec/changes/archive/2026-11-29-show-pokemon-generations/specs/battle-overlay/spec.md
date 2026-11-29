## ADDED Requirements

### Requirement: Generaciones en la cabecera de la ficha
La cabecera de la ficha SHALL mostrar, en los modos Normal y Competitivo, una tira con las generaciones del 1 al 9, debajo de los tipos y junto a la imagen del Pokémon. Las generaciones en las que la forma mostrada tiene movimientos en `learnsets.json` MUST ir resaltadas y el resto atenuadas; si la forma no tiene datos, se usan los del Pokémon base. Al pasar el ratón por la tira, MUST mostrarse un texto traducido con la lista de generaciones. Si falta `learnsets.json` o el Pokémon no tiene datos, la cabecera MUST mostrarse sin tira.

#### Scenario: Pokémon ausente de generaciones recientes
- **WHEN** se reconoce Bidoof
- **THEN** la tira resalta las generaciones 4, 5, 6, 7 y 8 y atenúa la 1, 2, 3 y 9

#### Scenario: Forma regional
- **WHEN** la ficha muestra Zigzagoon de Galar
- **THEN** la tira resalta solo la generación 8

#### Scenario: Mega sin datos propios en una generación
- **WHEN** la forma mostrada no tiene entradas en `learnsets.json`
- **THEN** la tira usa las generaciones del Pokémon base

#### Scenario: Sin learnsets.json
- **WHEN** no existe `learnsets.json`
- **THEN** la cabecera muestra nombre, tipos y captura sin la tira
