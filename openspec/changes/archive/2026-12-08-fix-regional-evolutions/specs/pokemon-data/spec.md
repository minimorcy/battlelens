## MODIFIED Requirements

### Requirement: Cadena evolutiva según el juego
El sistema SHALL calcular, para una especie y un juego opcional, su cadena evolutiva completa (desde la especie base hasta las últimas evoluciones, incluidas las ramas) agrupada en etapas, con la condición de cada evolución en el idioma de la interfaz. MUST omitir las especies introducidas en una generación posterior a la del juego. Las condiciones se expresan como: «Nv. N», el nombre del objeto, «Intercambio» (con el objeto equipado si lo hay), «Amistad» (con «de día» o «de noche» si aplica) o «Especial» para el resto. Si la ficha muestra una forma regional, cada especie de la cadena que tenga una forma de esa misma región con condición de evolución propia MUST mostrar esa condición en lugar de la de la especie.

#### Scenario: Cadena lineal
- **WHEN** se calcula la cadena de Charmeleon (#5)
- **THEN** es Charmander → Charmeleon (Nv. 16) → Charizard (Nv. 36)

#### Scenario: Ramas
- **WHEN** se calcula la cadena de Eevee (#133) sin juego
- **THEN** la segunda etapa incluye Vaporeon (Piedra Agua), Jolteon (Piedra Trueno) y Flareon (Piedra Fuego), entre otras

#### Scenario: Evoluciones posteriores al juego
- **WHEN** se calcula la cadena de Pikachu (#25) para el juego `red-blue`
- **THEN** es Pikachu → Raichu (Piedra Trueno), sin Pichu (Gen 2)

#### Scenario: Sin evolución
- **WHEN** se calcula la cadena de Tauros (#128)
- **THEN** la cadena tiene una sola etapa y la ficha no muestra el apartado de evolución

#### Scenario: Forma regional
- **WHEN** la ficha muestra a Vulpix de Alola (#37), elegida a mano o automática en `sun-moon`
- **THEN** la cadena es Vulpix → Ninetales (Piedra Hielo)

#### Scenario: Forma normal
- **WHEN** la ficha muestra a Vulpix (#37) en `red-blue`
- **THEN** la cadena es Vulpix → Ninetales (Piedra Fuego)
