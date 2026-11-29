## MODIFIED Requirements

### Requirement: Panel sin combate
Cuando no hay ficha del rival (✕, atajo de ocultar o temporizador), el panel SHALL seguir abierto y mostrar «Esperando combate…» en el hueco de la ficha. Además, la tabla de tipos MUST quitar el resaltado. El buscador y la ficha buscada MUST seguir como estaban. Al terminar el combate según la detección automática, el panel MUST NOT quitar la ficha: sigue mostrando la del último rival, con la tabla resaltada, hasta que se reconozca otro o el usuario la oculte.

#### Scenario: Fin del combate
- **WHEN** termina el combate con el panel abierto y la detección deja de ver al rival durante el plazo configurado
- **THEN** la ficha del último rival sigue en el panel y la tabla sigue resaltada

#### Scenario: Siguiente combate
- **WHEN** el panel conserva la ficha de Stufful del combate anterior y se reconoce a Pidgey
- **THEN** el panel pasa a mostrar la ficha de Pidgey

#### Scenario: Ocultar a mano
- **WHEN** el usuario pulsa el atajo de ocultar con el panel abierto
- **THEN** la ficha del rival desaparece, se ve «Esperando combate…», la tabla sigue visible sin resaltado y el buscador sigue disponible
