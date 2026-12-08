# game-profiles Specification

## Purpose
Perfiles de calibración por juego: dónde aparece el nombre del rival en la pantalla de cada juego, su persistencia y cuál está activo.
## Requirements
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

### Requirement: Persistencia de perfiles
El sistema SHALL guardar cada perfil como un archivo JSON en `%APPDATA%\BattleLens\profiles\` y MUST cargarlos todos al arrancar.

#### Scenario: Recarga tras reinicio
- **WHEN** se crea un perfil y se reinicia la aplicación
- **THEN** el perfil aparece disponible con la misma región

#### Scenario: Archivo corrupto
- **WHEN** un archivo de perfil no es JSON válido o no cumple el esquema
- **THEN** se ignora ese archivo, se registra un aviso en el log y el resto de perfiles se cargan

### Requirement: Perfil activo
El sistema SHALL mantener exactamente un perfil activo cuando exista al menos un perfil, MUST permitir cambiarlo desde la bandeja del sistema y MUST recordar el último perfil activo entre ejecuciones.

#### Scenario: Cambio de perfil
- **WHEN** el usuario selecciona otro perfil en el menú de la bandeja
- **THEN** los siguientes reconocimientos usan la región de ese perfil

#### Scenario: Sin perfiles
- **WHEN** no existe ningún perfil y el usuario lanza un reconocimiento
- **THEN** el sistema indica que hay que calibrar primero

### Requirement: Recalibrar y eliminar
El sistema SHALL permitir modificar los perfiles existentes en lugar de crear otros: recalibrar cualquiera de las regiones del perfil activo, cambiarle el nombre, reaplicarle un preset y eliminar perfiles.

- **Atajo de calibrar:** con un perfil activo, el atajo de calibrar (por defecto `Ctrl+Alt+C`) SHALL preguntar si se quiere recalibrar una región del perfil activo (Rival, 2.º rival, Tu Pokémon o Menú de ataques) o crear un perfil nuevo. Sin perfiles, SHALL empezar directamente la calibración de un perfil nuevo. El botón «Calibrar a mano…» de Ajustes sigue creando siempre un perfil nuevo.
- **Renombrar:** la tarjeta Perfil activo de *Ajustes › Perfiles* SHALL tener un campo Nombre que renombra el perfil al terminar de editarlo, sin cambiar su identificador ni sus regiones. Un nombre vacío MUST rechazarse y volver al anterior.
- **Aplicar un preset:** la tarjeta Perfil activo SHALL ofrecer «Aplicar un preset…», que abre el asistente de preset proponiendo el juego del perfil. Al guardar, el perfil activo SHALL pasar a tener las regiones, el juego y la imagen del juego del preset, conservando su nombre y su identificador. La región del 2.º rival (que los presets no traen) SHALL conservarse, llevada a la nueva imagen del juego si se puede. Si en el asistente se elige «Calibrar a mano…», SHALL ofrecerse recalibrar las regiones del perfil, no crear otro.

#### Scenario: Recalibración
- **WHEN** el usuario recalibra el perfil activo y confirma un nuevo rectángulo
- **THEN** se sobrescribe la región manteniendo el identificador y el nombre del perfil

#### Scenario: Atajo con un perfil activo
- **WHEN** el perfil «Espada» está activo, el usuario pulsa `Ctrl+Alt+C` y elige «Tu Pokémon»
- **THEN** se abre la calibración de la región de su Pokémon en «Espada» y no se crea ningún perfil

#### Scenario: Atajo para un perfil nuevo
- **WHEN** el perfil «Espada» está activo, el usuario pulsa `Ctrl+Alt+C` y elige «Crear un perfil nuevo…»
- **THEN** empieza la calibración de un perfil nuevo como hasta ahora

#### Scenario: Atajo sin perfiles
- **WHEN** no hay perfiles y el usuario pulsa `Ctrl+Alt+C`
- **THEN** empieza la calibración de un perfil nuevo sin preguntar

#### Scenario: Renombrar
- **WHEN** el usuario cambia el nombre «Pokémon Espada» por «Espada (Eden)» y sale del campo
- **THEN** el perfil se guarda con el nombre nuevo, el mismo identificador y las mismas regiones, y la lista y la bandeja lo muestran

#### Scenario: Nombre vacío
- **WHEN** el usuario borra el nombre y sale del campo
- **THEN** el campo vuelve al nombre anterior y el perfil no cambia

#### Scenario: Reaplicar un preset
- **WHEN** el usuario pulsa «Aplicar un preset…» en el perfil «Espada (Eden)» y guarda el asistente
- **THEN** «Espada (Eden)» conserva nombre e identificador y pasa a tener las regiones del preset, y no aparece ningún perfil nuevo

#### Scenario: Eliminación del perfil activo
- **WHEN** el usuario elimina el perfil activo y quedan otros perfiles
- **THEN** se borra su archivo y pasa a ser activo otro perfil existente

### Requirement: Activación automática del perfil por juego
WHEN se selecciona una ventana objetivo o se va a reconocer, el sistema SHALL detectar el juego por el título de la ventana y, si el perfil activo no es de ese juego y existe un perfil que sí lo es, MUST activarlo y avisarlo en la bandeja. Si no hay ningún perfil de ese juego, el perfil activo no cambia.

#### Scenario: Cambio de juego
- **WHEN** el perfil activo es de Esmeralda, existe uno de Espada y el usuario reconoce con la ventana "… Pokémon Espada …"
- **THEN** se activa el perfil de Espada antes de reconocer y se avisa en la bandeja

#### Scenario: Juego sin perfil propio
- **WHEN** el juego detectado no tiene perfil
- **THEN** se mantiene el perfil activo

### Requirement: Cambiar el juego de un perfil
El sistema SHALL permitir cambiar el juego del perfil activo desde el menú de la bandeja, incluida la opción «Sin especificar».

#### Scenario: Asignar juego a un perfil antiguo
- **WHEN** el usuario elige «Espada / Escudo» en el menú de juego del perfil activo
- **THEN** el perfil se guarda con ese juego y las siguientes fichas usan las formas de Galar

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

### Requirement: Modificar o crear un perfil desde la bandeja
La bandeja SHALL ofrecer «Modificar o crear perfil…», con la pista del atajo de calibrar, que hace lo mismo que ese atajo. Con un perfil activo, pregunta qué región recalibrar o si crear un perfil nuevo. Sin perfiles, empieza la calibración de uno nuevo.

#### Scenario: Desde la bandeja con un perfil activo
- **WHEN** el perfil «Espada» está activo y el usuario elige «Modificar o crear perfil…» en la bandeja
- **THEN** se abre el diálogo para elegir qué recalibrar en «Espada» o crear un perfil nuevo

#### Scenario: Pista del atajo
- **WHEN** el atajo de calibrar es `Ctrl+Alt+C`
- **THEN** la opción de la bandeja muestra `Ctrl+Alt+C`

