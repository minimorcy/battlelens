## ADDED Requirements

### Requirement: Registro de lecturas fallidas
La detección automática SHALL apuntar en el registro de la aplicación el texto del OCR de cada región que no reconoce ningún Pokémon, con el nombre más parecido y su puntuación, y el de cada Pokémon reconocido cuyo nivel no se lee, con todas sus lecturas. Cada texto (o cada especie sin nivel) MUST apuntarse una sola vez por sesión. Los textos vacíos o con puntuación inferior a 50 no se apuntan, y MUST haber un tope de 300 apuntes por sesión.

#### Scenario: Texto no reconocido
- **WHEN** la región del rival lee «lunch lag» (Munchlax, 78) en dos ciclos seguidos
- **THEN** el registro contiene una sola línea con «lunch lag», el nombre más parecido y la puntuación

#### Scenario: Texto que no es un nombre
- **WHEN** la región lee un texto vacío o con puntuación inferior a 50
- **THEN** no se apunta nada

#### Scenario: Pokémon sin nivel
- **WHEN** la región del rival reconoce a Pancham y no se lee el nivel
- **THEN** el registro contiene una sola línea con la especie y las lecturas del OCR

#### Scenario: Tope por sesión
- **WHEN** ya se han apuntado 300 lecturas en la sesión
- **THEN** no se apunta ninguna más
