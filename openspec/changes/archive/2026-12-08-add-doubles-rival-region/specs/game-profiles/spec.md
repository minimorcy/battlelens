## MODIFIED Requirements

### Requirement: Modelo de perfil
Un perfil SHALL contener: identificador, nombre visible, región del nombre del rival, idiomas de OCR preferidos, fecha de creación y, de forma opcional, el juego (identificador del grupo de versiones), la región del nombre del 1.er rival en combates dobles, la región del nombre del 2.º rival (combates dobles) y la región del nombre de tu Pokémon. Todas las regiones se expresan como fracciones (x, y, ancho, alto) en el rango [0, 1] respecto al área cliente. Los perfiles guardados sin los campos opcionales MUST seguir cargándose, con esos campos sin especificar.

#### Scenario: Región relativa
- **WHEN** se calibra una región de 160×24 px en (480, 40) sobre un área cliente de 960×640
- **THEN** el perfil guarda la región (0.5, 0.0625, 0.1667, 0.0375) con al menos 4 decimales

#### Scenario: Perfil antiguo sin juego
- **WHEN** se carga un perfil guardado antes de existir el campo de juego
- **THEN** se carga correctamente con el juego sin especificar

#### Scenario: Perfil sin regiones opcionales
- **WHEN** se carga un perfil que solo tiene la región del rival
- **THEN** se carga correctamente sin región del 1.er rival en dobles, del 2.º rival ni de tu Pokémon

### Requirement: Calibración interactiva
El sistema SHALL ofrecer un modo de calibración que muestre una captura de la ventana objetivo y permita dibujar con el ratón un rectángulo sobre ella, confirmarlo con Enter o cancelarlo con Esc. El diálogo MUST mostrar qué hay que seleccionar (por ejemplo, «nombre del Pokémon rival») como encabezado destacado encima de la captura, con las teclas como texto secundario. La calibración a mano de un perfil nuevo SHALL pedir, en este orden, la región del rival (obligatoria) y, de forma opcional (Esc o «Saltar»), la del 1.er rival en combates dobles, la del 2.º rival (combates dobles), la de tu Pokémon y la del menú de ataques, indicando el paso en el título (1/5 … 5/5). Al confirmar un perfil nuevo, el sistema MUST pedir el nombre del perfil y el juego, proponiendo ambos según el juego detectado en el título de la ventana. Como alternativa a dibujar las regiones, el sistema SHALL ofrecer crear el perfil con un preset del juego (spec `game-presets`).

#### Scenario: Calibración completada
- **WHEN** el usuario dibuja un rectángulo, pulsa Enter, y confirma nombre y juego
- **THEN** se crea el perfil con esa región y ese juego, y pasa a ser el perfil activo

#### Scenario: Perfil de combates dobles a mano
- **WHEN** el usuario calibra a mano un perfil nuevo y dibuja el rival y el 2.º rival, y salta el 1.er rival en dobles, tu Pokémon y el menú de ataques
- **THEN** se crea el perfil con la región del rival y la del 2.º rival, sin las demás

#### Scenario: Dobles con el primer rival en otro sitio
- **WHEN** el usuario calibra a mano un perfil nuevo y dibuja el rival, el 1.er rival en dobles y el 2.º rival
- **THEN** se crea el perfil con esas tres regiones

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

### Requirement: Regiones opcionales
El sistema SHALL permitir calibrar sobre una captura, para el perfil activo, la región del nombre del 1.er rival en combates dobles, la del 2.º rival, la de tu Pokémon y la del menú de ataques (con el mismo diálogo y las mismas validaciones que la región del rival), y SHALL permitir quitarlas. La región del menú de ataques MUST NOT formar parte de la huella de detección del combate ni de las regiones de nombres. Al aplicar un preset, las regiones del 1.er rival en dobles y del 2.º rival (que los presets no traen) SHALL conservarse, llevadas a la nueva imagen del juego si se puede.

#### Scenario: Calibrar tu Pokémon
- **WHEN** el usuario elige «Calibrar tu Pokémon…», dibuja el rectángulo y pulsa Enter
- **THEN** el perfil activo guarda esa región como la de tu Pokémon

#### Scenario: Quitar la región del 2.º rival
- **WHEN** el usuario elige «Quitar 2.º rival»
- **THEN** el perfil deja de tener esa región y los reconocimientos vuelven a leer solo un rival

#### Scenario: Calibrar el menú de ataques
- **WHEN** el usuario elige «Calibrar menú de ataques…» con el menú de «Luchar» abierto, dibuja el rectángulo sobre los 4 movimientos y pulsa Enter
- **THEN** el perfil activo guarda esa región como la del menú de ataques, y los perfiles guardados antes de este cambio se siguen cargando sin ella

#### Scenario: Calibrar el 1.er rival en dobles
- **WHEN** el usuario elige «Calibrar 1.er rival (dobles)…» durante un combate doble, dibuja el rectángulo sobre el nombre del primer rival y pulsa Enter
- **THEN** el perfil activo guarda esa región, y en los combates individuales se sigue leyendo la región del rival

#### Scenario: Quitar el 1.er rival en dobles
- **WHEN** el usuario elige «Quitar 1.er rival (dobles)»
- **THEN** el perfil deja de tener esa región y el primer rival se lee siempre en la región del rival
