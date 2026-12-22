# battle-detection Specification

## Purpose
Detección automática del combate: vigilar la región del nombre, decidir cuándo reconocer y cuándo mostrar u ocultar la ficha, sin intervención del usuario.
## Requirements
### Requirement: Vigilancia periódica
WHILE la detección automática está activada, hay ventana objetivo y perfil activo, el sistema SHALL capturar cada `detection.interval_ms` milisegundos (500 por defecto) la región del nombre del perfil activo y calcular su huella: una miniatura en escala de grises de 32×12 píxeles. Si la ventana está minimizada o una vigilancia anterior no ha terminado, ese ciclo se omite sin avisar.

#### Scenario: Vigilancia en marcha
- **WHEN** la detección automática está activada con ventana objetivo y perfil
- **THEN** la región se captura periódicamente sin interferir con el reconocimiento manual

#### Scenario: Ventana minimizada
- **WHEN** el emulador está minimizado
- **THEN** los ciclos se omiten sin mostrar ningún aviso

### Requirement: Disparo del reconocimiento
El sistema SHALL lanzar un reconocimiento sobre los recortes capturados cuando la huella lleva al menos 2 ciclos consecutivos estable (diferencia media absoluta ≤ 8 sobre 255 respecto al ciclo anterior) y además difiere de la huella del último intento de reconocimiento. La huella combina las de todas las regiones configuradas en el perfil (rival, 2.º rival y tu Pokémon). Mientras alguna región cambia, no se reconoce.

#### Scenario: Entrada en combate
- **WHEN** aparece el recuadro con el nombre del rival y se mantiene estable 2 ciclos
- **THEN** se reconoce una sola vez

#### Scenario: Escena en movimiento
- **WHEN** la región cambia en todos los ciclos (por ejemplo, al caminar)
- **THEN** no se lanza ningún reconocimiento

#### Scenario: Región sin cambios
- **WHEN** la región sigue igual que en el último intento
- **THEN** no se vuelve a reconocer

#### Scenario: Cambias de Pokémon
- **WHEN** solo cambia la región de tu Pokémon y se estabiliza
- **THEN** se vuelve a reconocer para actualizar la comparativa

### Requirement: Mostrar la ficha en modo automático
WHEN un reconocimiento automático identifica al menos a un rival y la combinación de especies reconocidas (rival, 2.º rival y tu Pokémon) es distinta de la que muestra la ficha, el sistema SHALL mostrar la ficha con esa combinación. Si la combinación es la misma, no hace nada (tampoco vuelve a mostrar una ficha que el usuario haya ocultado). Si no identifica a ningún rival, MUST NOT mostrar el aviso de «No reconocido».

#### Scenario: Nuevo rival
- **WHEN** la ficha muestra a Pidgey y la detección automática reconoce a Rattata
- **THEN** la ficha pasa a mostrar a Rattata

#### Scenario: Ficha ocultada por el usuario
- **WHEN** el usuario oculta la ficha de Stufful y la detección vuelve a reconocer a Stufful
- **THEN** la ficha no vuelve a aparecer

#### Scenario: Sin reconocer
- **WHEN** un reconocimiento automático no identifica ninguna especie
- **THEN** no se muestra ningún aviso

#### Scenario: Cambia tu Pokémon
- **WHEN** la ficha muestra a Venusaur contra tu Charizard y sacas a Blastoise
- **THEN** la ficha se actualiza con la comparativa contra Blastoise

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

### Requirement: Activar y desactivar
La detección automática SHALL estar activada por defecto según `detection.enabled` de `config.toml`, y el usuario MUST poder activarla o desactivarla desde la bandeja. El cambio hecho desde la bandeja se recuerda entre sesiones y tiene prioridad sobre `config.toml`.

#### Scenario: Desactivar desde la bandeja
- **WHEN** el usuario desmarca «Detección automática» y reinicia BattleLens
- **THEN** la detección sigue desactivada y solo funciona el atajo manual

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

