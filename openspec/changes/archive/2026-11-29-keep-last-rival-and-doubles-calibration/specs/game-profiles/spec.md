## MODIFIED Requirements

### Requirement: Calibración interactiva
El sistema SHALL ofrecer un modo de calibración que muestre una captura de la ventana objetivo y permita dibujar con el ratón un rectángulo sobre ella, confirmarlo con Enter o cancelarlo con Esc. El diálogo MUST mostrar qué hay que seleccionar (por ejemplo, «nombre del Pokémon rival») como encabezado destacado encima de la captura, con las teclas como texto secundario. La calibración a mano de un perfil nuevo SHALL pedir, en este orden, la región del rival (obligatoria) y, de forma opcional (Esc o «Saltar»), la del 2.º rival (combates dobles), la de tu Pokémon y la del menú de ataques, indicando el paso en el título (1/4 … 4/4). Al confirmar un perfil nuevo, el sistema MUST pedir el nombre del perfil y el juego, proponiendo ambos según el juego detectado en el título de la ventana. Como alternativa a dibujar las regiones, el sistema SHALL ofrecer crear el perfil con un preset del juego (spec `game-presets`).

#### Scenario: Calibración completada
- **WHEN** el usuario dibuja un rectángulo, pulsa Enter, y confirma nombre y juego
- **THEN** se crea el perfil con esa región y ese juego, y pasa a ser el perfil activo

#### Scenario: Perfil de combates dobles a mano
- **WHEN** el usuario calibra a mano un perfil nuevo y dibuja el rival y el 2.º rival, y salta tu Pokémon y el menú de ataques
- **THEN** se crea el perfil con la región del rival y la del 2.º rival, sin las demás

#### Scenario: Saltar el 2.º rival
- **WHEN** el usuario pulsa Esc en el paso del 2.º rival
- **THEN** la calibración sigue con tu Pokémon y el perfil se crea sin región del 2.º rival

#### Scenario: Objetivo destacado
- **WHEN** se abre el diálogo de calibración de la región de tu Pokémon
- **THEN** encima de la captura aparece destacado «nombre de tu Pokémon»

#### Scenario: Juego propuesto
- **WHEN** se calibra un perfil nuevo con la ventana "… | Pokémon Espada (64-bit) | …"
- **THEN** el diálogo propone el nombre «Pokémon Espada» y el juego «Espada / Escudo»

#### Scenario: Calibración cancelada
- **WHEN** el usuario pulsa Esc durante la calibración
- **THEN** no se crea ni se modifica ningún perfil

#### Scenario: Rectángulo demasiado pequeño
- **WHEN** el usuario confirma un rectángulo de menos de 8 px de alto o de ancho
- **THEN** se rechaza con un mensaje y la calibración sigue abierta

#### Scenario: Calibración sin ventana objetivo
- **WHEN** el usuario inicia la calibración sin ventana objetivo seleccionada
- **THEN** se le indica que seleccione primero una ventana y no se abre la calibración

#### Scenario: Con un preset
- **WHEN** el usuario elige «Nuevo perfil con un preset…» en lugar de calibrar
- **THEN** se abre el asistente de preset (spec `game-presets`)
