# BattleLens

[English](README.md) · **Español** · [Web](https://battlelens.minim-labs.app)

**Ficha instantánea del Pokémon rival para juegos de Pokémon en cualquier emulador de PC.**

Durante un combate, BattleLens muestra junto al emulador los tipos del rival, sus debilidades, contra qué es fuerte, sus resistencias e inmunidades, sus estadísticas base, sus habilidades (con su descripción al pasar el ratón), su ratio de captura, la generación en que debutó y su cadena evolutiva, y cómo le va a tu Pokémon contra él.

No lee la memoria del emulador: lee **el nombre del rival en pantalla** con el OCR de Windows. Por eso funciona con cualquier emulador (mGBA, DeSmuME, melonDS, Citra…) y con cualquier generación, después de calibrar una vez por juego.

> BattleLens es un proyecto de fans no oficial. No está afiliado ni respaldado por Nintendo, The Pokémon Company, Creatures Inc. ni GAME FREAK inc. Pokémon y los nombres de los Pokémon son marcas registradas de sus respectivos titulares.

---

## Para jugadores

### Instalación

1. Ve a [**Releases**](https://github.com/minimorcy/battlelens/releases/latest) y descarga `BattleLens-Setup-x.y.z.exe`.
   - ¿Prefieres no instalar nada? Descarga `BattleLens-x.y.z-portable.zip`, descomprímelo y ejecuta `BattleLens.exe`.
2. Ejecuta el instalador. **No pide permisos de administrador.**
3. **Aviso de SmartScreen.** Si Windows muestra «Windows protegió su PC», pulsa **Más información → Ejecutar de todas formas**. Aparece porque el ejecutable no está firmado con un certificado de pago. Si quieres comprobar la descarga, compárala con `SHA256SUMS.txt`:
   ```powershell
   Get-FileHash .\BattleLens-Setup-x.y.z.exe -Algorithm SHA256
   ```

Requisitos: Windows 10 (versión 2004 o posterior) u 11, de 64 bits.

### OCR de Windows

BattleLens usa el reconocimiento de texto que trae Windows. Casi todos los equipos lo tienen ya en su idioma. Si falta, la app avisa al arrancar y ofrece **«Instalar OCR de Windows…»** en su menú; Windows te pedirá permiso para instalarlo.

### Uso

1. Al abrir BattleLens, la **pantalla de inicio** te pide la **Ventana del emulador**, el perfil de tu juego y el modo de la ficha; luego, **Empezar**. Puedes cambiarlos después desde el icono de la bandeja del sistema (junto al reloj) y quitar la pantalla de inicio en **Ajustes › General**.
2. **Configura el juego** (una sola vez por juego), durante un combate:
   - **Con un preset** (lo más fácil): bandeja → **Nuevo perfil con un preset…**. BattleLens localiza la imagen del juego en la ventana del emulador y dibuja dónde leerá el nombre del rival, el tuyo y el menú de ataques, con lo que lee en cada recuadro. Si caen sobre los nombres, pulsa **Guardar perfil**; si no, **Ajustar la imagen del juego** o **Calibrar a mano**. Presets: Rojo/Azul/Amarillo, Oro/Plata/Cristal, Rubí/Zafiro/Esmeralda, Rojo Fuego/Verde Hoja, Diamante/Perla/Platino, HeartGold/SoulSilver, Negro/Blanco (2) y Espada/Escudo.
   - **A mano**: pulsa `Ctrl+Alt+C`, dibuja un rectángulo que cubra el **nombre del rival** (cuanto más ajustado, mejor) y pulsa `Enter`. Después haz lo mismo, si quieres, con el **nombre de tu Pokémon** y el **menú de ataques** (*Volver a capturar* toma una captura nueva cuando abras el menú de Luchar; `Esc` salta el paso). BattleLens propone el nombre del perfil y el juego a partir del título de la ventana.
   - Con el juego indicado, la ficha usa sus **formas regionales** (Alola, Galar, Hisui, Paldea) y los tipos y la tabla de eficacias de **su generación**.
   - Al cambiar de juego, el perfil correspondiente **se activa solo**.
   - Para cambiar el juego de un perfil: **Ajustes › Perfiles** → **Juego**.
3. **En cada combate, la ficha aparece sola** junto al emulador en cuanto se ve el nombre del rival (**detección automática**) y se oculta unos segundos después de terminar el combate. Solo aparece si se lee el **nivel** junto al nombre del rival, como en la pantalla de combate, así que no salta en la Pokédex ni en los datos de tus Pokémon (desactívalo en **Ajustes › Reconocimiento → Solo en la pantalla de combate** si tus regiones no incluyen el nivel).
   - Si la desactivas desde la bandeja (**Detección automática**), pulsa `Ctrl+Alt+P` para reconocer a mano.
   - Pulsa **✕** en su esquina superior derecha o `Ctrl+Alt+H` para ocultarla. Arrástrala para moverla; un clic en el título de una sección la pliega.
   - **Busca cualquier Pokémon** en cualquier momento con `Ctrl+Alt+B` (o bandeja → **Buscar Pokémon…**): escribe un nombre y pulsa `Enter` para ver su ficha con el juego del perfil activo, en una ficha propia junto a la del rival.
   - **Modifica un perfil en vez de crear otro**: con un perfil activo, `Ctrl+Alt+C` pregunta qué región recalibrar (o si crear un perfil nuevo); renómbralo o aplícale un preset en **Ajustes › Perfiles**.
   - **Tabla de tipos** de la generación de tu juego con `Ctrl+Alt+T` (o bandeja → **Tabla de tipos**), con los tipos del rival (columnas) y los tuyos (filas) resaltados.
   - **¿Dos pantallas?** En **Ajustes › Ficha → Mostrar la ficha en: Panel**, las fichas, las tablas y un buscador siempre visible pasan a una ventana normal que puedes llevar al otro monitor, en vez de flotar sobre el juego.
   - Las **megaevoluciones y otras formas** (Rotom, Deoxys, Giratina…) muestran el mismo nombre en pantalla, así que usa las flechas **◀ ▶** junto al nombre de la ficha o `Ctrl+Alt+F` para alternar entre las formas disponibles en ese juego. La ficha se recalcula y mantiene esa forma mientras el Pokémon siga en combate.
4. **Elige el modo de la ficha** (bandeja → **Modo de la ficha**, `Ctrl+Alt+M` o Ajustes):
   - **Normal** (por defecto): ficha compacta para la aventura y la captura, con tipos, debilidades, contra qué es fuerte, **dificultad de captura** destacada, evolución y total de estadísticas.
   - **Competitivo**: todo lo anterior más el **nivel**, resistencias, **estadísticas reales a su nivel** (mínimo-máximo), **habilidades** con su descripción y su efecto («Levitación → Tierra ×0»), **movimientos probables** (los 4 últimos que aprende hasta su nivel en ese juego, marcando los que te hacen ×2) y datos de **entrenamiento** (EVs, peso para Patada Baja, perfil). Para leer el nivel, calibra la región del rival **incluyendo el nivel**.
5. **Opcional: tu Pokémon y combates dobles.** En **Ajustes › Perfiles** (bandeja → *Perfil activo → Gestionar perfiles…*) puedes calibrar también el nombre de **tu Pokémon** y el del **2.º rival**:
   - Con tu Pokémon, cada ficha muestra **«Contra tu X»**: lo que le hacen tus tipos, lo que te hacen los suyos y un veredicto (**Ventaja / Neutral / Desventaja**). Si tu Pokémon tiene apodo, no se puede reconocer.
   - Con el 2.º rival, en los combates dobles aparecen dos fichas una al lado de la otra.
   - Si en tu juego el nombre del primer rival está en otro sitio en los combates dobles, calibra también el **1.er rival (combates dobles)**: cuando se reconoce al 2.º rival, el primero se lee ahí en vez de en *Rival*.
   - **Tus movimientos:** calibra también el **menú de ataques** con el menú de «Luchar» abierto, sobre los 4 movimientos. Cada vez que lo abres, BattleLens lee los movimientos de tu Pokémon y los recuerda por especie; cada ficha muestra entonces **«Tus movimientos»** con cuánto le hace cada uno a ese rival. Mientras no se han leído, muestra los movimientos probables de tu Pokémon según su nivel.

La interfaz está en **español o inglés**: sigue el idioma de Windows, o elígelo en *Ajustes → Idioma de la interfaz* (`interface.language`). Los datos Pokémon (nombres, tipos, habilidades, movimientos) son un ajuste aparte, disponible en español, inglés, francés, alemán e italiano (`overlay.language`).

### Directo con OBS (opcional)

BattleLens está pensado para jugar y el modo stream es un extra: desactivado, no cambia nada. Tu ficha está oculta a propósito en la captura de pantalla, así que el público tiene su propia ficha a través de OBS:

1. Bandeja → **Modo stream (OBS)**.
2. Bandeja → **Copiar URL para OBS** (por defecto `http://localhost:17320/`).
3. En OBS, añade una **Fuente de navegador** con esa URL (p. ej., 800×900) y colócala en tu escena. El fondo es transparente.

La ficha del stream se actualiza con cada rival, entra y sale con una animación y se oculta al terminar el combate. Cerrar tu ficha no la oculta; `Ctrl+Alt+S` sí. Añade `?scale=1.5` a la URL para agrandarla. Tiene su propio modo de ficha (Normal por defecto) en *Ajustes → Modo stream* y solo escucha en tu propio PC (`127.0.0.1`).

### Configuración

Todo se puede cambiar desde bandeja → **Ajustes…** (los cambios se aplican al momento). Los mismos valores están en `%APPDATA%\BattleLens\config.toml`:

| Clave | Por defecto | Descripción |
|---|---|---|
| `hotkeys.recognize` / `calibrate` / `hide` | `Ctrl+Alt+P` / `C` / `H` | Atajos globales. Necesitan un modificador, porque las teclas F las usan los emuladores para los estados guardados |
| `recognition.threshold` | `80` | Puntuación mínima (0-100) para dar un nombre por reconocido |
| `recognition.debug` | `false` | Guarda en `debug/` cada recorte y lo que leyó el OCR |
| `detection.enabled` | `true` | Detección automática del combate (también desde la bandeja) |
| `detection.interval_ms` | `500` | Cada cuánto se vigila la región del nombre |
| `detection.hide_after_seconds` | `6` | Segundos sin ver al rival hasta ocultar la ficha (0 = nunca) |
| `overlay.mode` | `normal` | Ficha `normal` (compacta) o `competitive` (completa) |
| `overlay.display` | `overlay` | `overlay` (sobre el juego) o `panel` (ventana aparte con las fichas, las tablas y el buscador) |
| `hotkeys.toggle_mode` | `Ctrl+Alt+M` | Cambiar de modo |
| `hotkeys.cycle_form` | `Ctrl+Alt+F` | Alternar la forma del rival (megaevoluciones, Rotom…) |
| `hotkeys.toggle_stream` | `Ctrl+Alt+S` | Mostrar/ocultar la ficha del stream |
| `hotkeys.search` | `Ctrl+Alt+B` | Buscar un Pokémon |
| `hotkeys.type_chart` | `Ctrl+Alt+T` | Mostrar/ocultar la tabla de tipos |
| `hotkeys.natures` | `Ctrl+Alt+N` | Mostrar/ocultar la tabla de naturalezas |
| `stream.enabled` | `false` | Modo stream: fuente de navegador para OBS |
| `stream.port` | `17320` | Puerto local de la fuente para OBS (`http://localhost:17320/`) |
| `stream.card_mode` | `normal` | Ficha del stream: `normal` o `competitive`, independiente de la tuya |
| `interface.language` | `auto` | Menús, avisos y textos de la ficha: `auto` (idioma de Windows), `es` o `en` |
| `overlay.language` | `es` | Idioma de los datos Pokémon: `es`, `en`, `fr`, `de`, `it` |
| `overlay.auto_hide_seconds` | `0` | Ocultar la ficha tras N segundos (0 = nunca) |
| `overlay.type_icons` | `false` | Tipos como iconos en vez de etiquetas (se descargan una vez de PokéAPI, ver abajo) |
| `overlay.sprites` | `false` | Imagen del Pokémon en la cabecera de la ficha (se descarga de PokéAPI la primera vez que aparece cada uno, ver abajo) |
| `updates.check` | `true` | Avisar una vez al día si hay versión nueva en GitHub (única conexión saliente, además de los iconos de tipo y las imágenes de los Pokémon si los activas) |

### Si no reconoce bien

1. Pon `recognition.debug = true`, reinicia BattleLens y reconoce varios rivales.
2. En `%APPDATA%\BattleLens\debug\`, el archivo `*-recorte.png` debe contener solo el nombre. Si no, pulsa **Recalibrar…** junto a **Rival** en **Ajustes › Perfiles**.
3. Si el recorte es correcto y aun así falla, usa en la bandeja **Informar de un problema…**: crea un ZIP con tu configuración, el registro y una captura del emulador con lo que lee BattleLens en cada región (se ocultan tu carpeta y tu nombre de usuario; no se envía nada). Después abre el [formulario de «Fallo»](https://github.com/minimorcy/battlelens/issues/new/choose) con la versión, el emulador y el juego ya rellenados, y solo tienes que adjuntar el ZIP.

### Actualizaciones

BattleLens comprueba una vez al día si hay una versión nueva. Si la hay, te avisa y en la bandeja aparece **Descargar BattleLens X.Y.Z…**, que abre la página de descarga. Para instalarla, ejecuta el instalador nuevo: tus perfiles y ajustes se conservan. La comprobación se puede desactivar en **Ajustes**.

### Limitaciones conocidas

- Las **formas no regionales** (megaevoluciones, formas de Rotom…) no se distinguen por el nombre: elígelas con las flechas ◀ ▶ de la ficha o con `Ctrl+Alt+F`. Gigamax no aparece porque no cambia tipos ni estadísticas.
- **Lectura del nivel:** el nivel solo se lee si la región calibrada lo incluye. BattleLens reintenta con más variantes y con la mitad derecha ampliada, y tolera dígitos leídos como letras («Nv. 1G»). Si aun así no lo lee, el modo Competitivo muestra la ficha sin movimientos probables ni estadísticas a su nivel. El modo Normal no lo necesita.
- **Movimientos probables:** son los que llevaría un Pokémon salvaje o de un entrenador corriente; los líderes, los rivales y los equipos competitivos pueden llevar otros.
- **Estadísticas a su nivel** con la fórmula de cada juego (Gen 1-2, Let's Go, Leyendas: Arceus y Gen 3 en adelante); Leyendas Z-A y Champions usan por ahora la de la Gen 3 en adelante.
- **Tus movimientos** usan su tipo y potencia actuales (por ejemplo, Mordisco era Normal en la Gen 1), y los de tipo variable (Poder Oculto, Meteorobola, Teraexplosión) muestran su tipo base.
- **La comparativa es por tipos** (ataques con STAB) y tiene en cuenta las habilidades que cambian la eficacia: si todas las que puede tener en ese juego hacen lo mismo (la Levitación de Flygon), se aplica; si solo alguna (Bronzong), la ficha avisa («si tiene Levitación»). No se tienen en cuenta los objetos ni las habilidades que ignoran otras (Rompemoldes).

### Desinstalar

Desde *Configuración → Aplicaciones → Aplicaciones instaladas → BattleLens*. Al desinstalar, se te pregunta si quieres borrar también tus perfiles.

---

## Para desarrolladores

Requisitos: Windows 10/11 y [uv](https://docs.astral.sh/uv/), que descarga Python 3.12 automáticamente.

```bash
uv sync
uv run battlelens                         # ejecutar desde el código
uv run pytest                             # tests (los de OCR se omiten si no hay paquete de OCR)
uv run python tools/build_dataset.py      # regenerar data/pokedex.json y learnsets.json desde PokéAPI
uv run python packaging/make_icon.py      # regenerar el icono
uv run python tools/make_site_screenshots.py   # regenerar las capturas de la web
uv run python packaging/build.py --self-test   # .exe + instalador (requiere Inno Setup 6) + ZIP
```

Estructura: `core/` (lógica pura), `vision/` (preprocesado), `platform/` (Win32, captura, OCR, atajos), `ui/`, `pipeline.py`, `app.py`. Empaquetado en `packaging/`; CI y publicación en `.github/workflows/`; web en `site/` (ver [docs/deploy-website.md](docs/deploy-website.md)).

### Publicar una versión

1. Actualiza `version` en `pyproject.toml` y añade su sección en `CHANGELOG.md` con fecha.
2. Haz commit, crea la etiqueta y súbela:
   ```bash
   git tag v0.2.0 && git push origin main v0.2.0
   ```
3. GitHub Actions ejecuta los tests, compila, hace la autocomprobación del `.exe` y publica la Release con el instalador, el ZIP y `SHA256SUMS.txt`.

El proyecto sigue un desarrollo guiado por especificaciones con [OpenSpec](https://github.com/Fission-AI/OpenSpec): cada cambio tiene su propuesta, especificaciones, diseño y tareas en `openspec/` (en español).

## Licencia y créditos

- Código: [MIT](LICENSE).
- Datos de Pokémon: [PokéAPI](https://github.com/PokeAPI/pokeapi) (BSD-3-Clause).
- Iconos de tipo: no se distribuyen con la app. Si activas *Tipos como iconos*, BattleLens los descarga una sola vez (18 peticiones, así que GitHub ve tu IP) del repositorio público [PokeAPI/sprites](https://github.com/PokeAPI/sprites) a `%APPDATA%\BattleLens\type-icons\`. Las imágenes son © Nintendo/Creatures Inc./GAME FREAK inc.
- Imágenes de los Pokémon: tampoco se distribuyen. Si activas *Imagen del Pokémon*, la de cada uno se descarga la primera vez que aparece (una petición por Pokémon nuevo) del mismo repositorio a `%APPDATA%\BattleLens\sprites\`. © Nintendo/Creatures Inc./GAME FREAK inc.
