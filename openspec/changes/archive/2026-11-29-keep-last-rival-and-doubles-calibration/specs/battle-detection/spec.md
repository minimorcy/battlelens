## MODIFIED Requirements

### Requirement: Ocultación al terminar el combate
IF `detection.hide_after_seconds` es mayor que 0, THEN el sistema SHALL ocultar la ficha mostrada cuando la huella de la región lleve ese tiempo distinta de la del último reconocimiento correcto sin que se haya vuelto a reconocer esa especie. Al ocultarla, la especie deja de considerarse mostrada, de modo que el mismo rival en un combate posterior vuelve a mostrarse. El valor por defecto MUST ser `6`, para que dé tiempo a echar un vistazo a tu equipo en mitad del combate sin perder la ficha y que esta se oculte al salir del combate.

#### Scenario: Fin del combate
- **WHEN** termina el combate y la región muestra el escenario durante 6 s (valor por defecto)
- **THEN** la ficha se oculta

#### Scenario: Vistazo breve a tu equipo
- **WHEN** la ficha muestra a Venusaur y el usuario abre la pantalla de su equipo durante 4 s y vuelve al combate
- **THEN** la ficha sigue mostrando a Venusaur

#### Scenario: Cambio breve durante el combate
- **WHEN** una animación tapa el nombre durante 1 s y después vuelve a reconocerse la misma especie
- **THEN** la ficha no se oculta

#### Scenario: Mismo rival en otro combate
- **WHEN** la ficha de Stufful se ocultó al terminar el combate y empieza otro combate contra Stufful
- **THEN** la ficha vuelve a mostrarse
