# panel-window Specification

## Purpose
TBD - created by archiving change add-panel-window. Update Purpose after archive.
## Requirements
### Requirement: Elegir dónde se muestra la ficha
El sistema SHALL ofrecer en Ajustes › Ficha la opción «Mostrar la ficha en» con dos valores: **Overlay** (por defecto, ventanas flotantes sobre el juego) y **Panel** (una ventana normal). Se guarda en `config.toml` (`overlay.display`) y MUST aplicarse al momento, sin reiniciar.

#### Scenario: Valor por defecto
- **WHEN** se arranca por primera vez
- **THEN** la ficha se muestra como overlay

#### Scenario: Cambio en caliente
- **WHEN** el usuario elige «Panel» en Ajustes y guarda
- **THEN** la ficha y la tabla de tipos dejan de flotar sobre el juego y pasan a la ventana del panel

#### Scenario: Valor no válido
- **WHEN** `config.toml` tiene `display = "otro"`
- **THEN** se informa del error de configuración como con el resto de claves

### Requirement: Ventana del panel
En modo Panel, el sistema SHALL mostrar una ventana normal de Windows con marco, título «BattleLens», que se puede redimensionar y que no está «siempre encima». Se organiza en tres columnas: a la izquierda la ficha del rival (o las dos de un combate doble); en el centro la tabla de tipos de la generación del perfil activo, con los tipos del rival y los tuyos resaltados, y la tabla de naturalezas, escaladas para aprovechar el espacio libre; a la derecha el buscador y, debajo, la ficha buscada. Las fichas MUST desplazarse verticalmente si no caben y conservar el plegado de secciones con un clic en el título. Sin posición guardada, el panel SHALL abrirse con un tamaño que deje sitio a dos fichas y a la tabla.

#### Scenario: Combate en modo Panel
- **WHEN** se reconoce a Stufful con el modo Panel activo
- **THEN** el panel muestra la ficha de Stufful a la izquierda, la tabla de tipos en el centro con las columnas Normal y Lucha resaltadas y el buscador a la derecha

#### Scenario: Ficha buscada en el panel
- **WHEN** con la ficha de Stufful en el panel, el usuario busca Rotom
- **THEN** la ficha de Rotom aparece en la columna derecha, debajo del buscador, y la de Stufful sigue a la izquierda

#### Scenario: Redimensionar
- **WHEN** el usuario agranda la ventana del panel
- **THEN** las tablas crecen hasta llenar la columna central, sin pasar de su escala máxima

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

### Requirement: Abrir y cerrar el panel
El panel SHALL aparecer, sin quitar el foco al juego, al mostrarse una ficha o al activar el modo Panel. Si se cierra con la ✕ del marco, solo se oculta y MUST reaparecer con la siguiente ficha o con «Mostrar el panel» en la bandeja. Esa opción solo aparece en modo Panel.

#### Scenario: Reabrir desde la bandeja
- **WHEN** el usuario ha cerrado el panel y pulsa «Mostrar el panel» en la bandeja
- **THEN** el panel vuelve a abrirse donde estaba

### Requirement: Recordar posición y tamaño
El sistema SHALL guardar la posición y el tamaño del panel en `state.json` y MUST restaurarlos al volver a abrirlo, recolocándolo en una pantalla existente si el monitor guardado ya no está.

#### Scenario: Segunda pantalla
- **WHEN** el usuario deja el panel maximizado en su segundo monitor y reinicia BattleLens
- **THEN** el panel vuelve a abrirse en ese monitor con el mismo tamaño

