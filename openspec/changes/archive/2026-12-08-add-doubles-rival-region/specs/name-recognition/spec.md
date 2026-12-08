## MODIFIED Requirements

### Requirement: Recorte de la región
El sistema SHALL recortar de una misma captura cada región configurada en el perfil activo (rival, 1.er rival en dobles, 2.º rival y tu Pokémon), convirtiendo las fracciones a píxeles según el tamaño actual de la captura, y SHALL leer cada recorte por separado con el mismo procedimiento de preprocesado, OCR y coincidencia. Si el perfil tiene región del 1.er rival en dobles, el sistema SHALL leer primero la del 2.º rival: si reconoce una especie, el combate es doble y el primer rival MUST leerse en la región del 1.er rival en dobles; si no, en la región del rival. El resultado tiene siempre un único primer rival.

#### Scenario: Ventana redimensionada
- **WHEN** el perfil se calibró a 960×640 y la captura actual es de 1440×960
- **THEN** el recorte cubre la misma zona relativa del juego, escalada proporcionalmente

#### Scenario: Varias regiones
- **WHEN** el perfil tiene región de rival, de 2.º rival y de tu Pokémon
- **THEN** un único reconocimiento devuelve tres resultados, uno por región, a partir de una sola captura

#### Scenario: Apodo en tu Pokémon
- **WHEN** tu Pokémon tiene un apodo que no coincide con ninguna especie
- **THEN** el resultado de esa región es «no reconocido» y los de los rivales no se ven afectados

#### Scenario: Combate doble con región propia
- **WHEN** el perfil tiene región del 1.er rival en dobles y la del 2.º rival reconoce a Rattata
- **THEN** el primer rival se lee en la región del 1.er rival en dobles y no en la del rival

#### Scenario: Combate individual con región de dobles
- **WHEN** el perfil tiene región del 1.er rival en dobles y la del 2.º rival no reconoce ninguna especie
- **THEN** el primer rival se lee en la región del rival
