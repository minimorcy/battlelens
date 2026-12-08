# BattleLens

**English** · [Español](README.es.md) · [Website](https://battlelens.minim-labs.app)

**Instant info card for your opponent in Pokémon games, on any PC emulator.**

During a battle, BattleLens shows next to the emulator your opponent's types, weaknesses, what it's strong against, resistances and immunities, base stats, abilities (with their description on hover), catch rate, the generation it debuted in and evolution chain, plus how your own Pokémon fares against it.

It doesn't read the emulator's memory: it reads **the opponent's name on screen** with Windows' built-in OCR. That's why it works with any emulator (mGBA, DeSmuME, melonDS, Citra…) and any generation, after a one-time calibration per game.

> BattleLens is an unofficial fan project. It is not affiliated with, endorsed, sponsored or approved by Nintendo, The Pokémon Company, Creatures Inc. or GAME FREAK inc. Pokémon and Pokémon character names are trademarks of their respective owners.

---

## For players

### Installation

1. Go to [**Releases**](https://github.com/minimorcy/battlelens/releases/latest) and download `BattleLens-Setup-x.y.z.exe`.
   - Rather not install anything? Download `BattleLens-x.y.z-portable.zip`, unzip it and run `BattleLens.exe`.
2. Run the installer. **No administrator rights needed.**
3. **SmartScreen warning.** If Windows shows "Windows protected your PC", click **More info → Run anyway**. It appears because the executable isn't signed with a paid certificate. To verify the download, compare it with `SHA256SUMS.txt`:
   ```powershell
   Get-FileHash .\BattleLens-Setup-x.y.z.exe -Algorithm SHA256
   ```

Requirements: 64-bit Windows 10 (version 2004 or later) or 11.

### Windows OCR

BattleLens uses the text recognition that ships with Windows. Almost every PC already has it for its language. If it's missing, the app tells you on startup and offers **"Install Windows OCR…"** (*Instalar OCR de Windows…*) in its menu; Windows will ask for permission to install it.

### Usage

1. When BattleLens opens, the **start screen** asks for the **Emulator window** (*Ventana del emulador*), your game's profile and the card mode, then **Start**. You can change them later from the icon in the system tray (next to the clock), and turn the start screen off in **Settings → General**.
2. **Set up the game** (once per game), during a battle:
   - **With a preset** (easiest): tray → **New profile from a preset…** (*Nuevo perfil con un preset…*). BattleLens finds the game image in the emulator window and draws where it will read the opponent's name, yours and the moves menu, with what it reads in each box. If the boxes sit on the names, click **Save profile**; if not, **Adjust the game image** or **Calibrate manually**. Presets: Red/Blue/Yellow, Gold/Silver/Crystal, Ruby/Sapphire/Emerald, FireRed/LeafGreen, Diamond/Pearl/Platinum, HeartGold/SoulSilver, Black/White (2) and Sword/Shield.
   - **Manually**: press `Ctrl+Alt+C`, draw a rectangle around the **opponent's name** (the tighter, the better) and press `Enter`. Then do the same, optionally, for **your Pokémon's name** and the **moves menu** (*Capture again* takes a new screenshot once you open the Fight menu; `Esc` skips the step). BattleLens suggests the profile name and the game from the window title.
   - With the game set, the card uses its **regional forms** (Alola, Galar, Hisui, Paldea) and the types and type chart of **its generation**.
   - When you switch games, the matching profile **is activated automatically**.
   - To change a profile's game: **Settings → Profiles** (*Ajustes › Perfiles*) → **Game**.
3. **In every battle the card appears by itself** next to the emulator as soon as the opponent's name is visible (**automatic detection**), and hides a few seconds after the battle ends. It only appears when the opponent's **level** is read next to its name, as on the battle screen, so it doesn't pop up in the Pokédex or on your Pokémon's summary (turn it off in **Settings → Recognition → Only on the battle screen** if your regions don't include the level).
   - If you turn it off from the tray (**Automatic detection** / *Detección automática*), press `Ctrl+Alt+P` to recognise manually.
   - Click **✕** in its top-right corner or press `Ctrl+Alt+H` to hide it. Drag it to move it; click a section title to collapse it.
   - **Search any Pokémon** at any time with `Ctrl+Alt+B` (or tray → **Search Pokémon…**): type a name and press `Enter` to see its card for the active profile's game, in its own card next to the opponent's.
   - **Edit a profile instead of creating another**: with an active profile, `Ctrl+Alt+C` asks which region to recalibrate (or whether to create a new profile); rename it or apply a preset to it in **Settings → Profiles**.
   - **Type chart** for your game's generation with `Ctrl+Alt+T` (or tray → **Type chart**), with the opponent's types (columns) and yours (rows) highlighted.
   - **Two screens?** In **Settings › Card → Show the card in: Panel**, the cards, the charts and an always-visible search box move into a regular window you can put on your other monitor instead of floating over the game.
   - **Mega Evolutions and other forms** (Rotom, Deoxys, Giratina…) show the same name on screen, so use the **◀ ▶** arrows next to the card's name or `Ctrl+Alt+F` to cycle through the forms available in that game; the card is recalculated and keeps that form while the Pokémon stays in battle.
4. **Choose the card mode** (tray → **Card mode** / *Modo de la ficha*, `Ctrl+Alt+M` or *Ajustes*):
   - **Normal** (default): a compact card for adventuring and catching, with types, weaknesses, what it's strong against, highlighted **catch difficulty**, evolution and stat total.
   - **Competitive**: everything above plus the **level**, resistances, **actual stats at its level** (min–max), **abilities** with their description and effect ("Levitate → Ground ×0"), **likely moves** (the last 4 it learns up to its level in that game, flagging the ones that hit you ×2) and **training** data (EVs, weight for Low Kick, stat profile). To read the level, calibrate the opponent's region **including the level**.
5. **Optional: your Pokémon and double battles.** In **Settings → Profiles** (*Ajustes › Perfiles*; tray → *Perfil activo → Gestionar perfiles…*) you can also calibrate the name of **your Pokémon** and of the **2nd opponent**:
   - With your Pokémon, each card shows **"Against your X"** (*Contra tu X*): what your types do to it, what its types do to you, and a verdict (**Advantage / Neutral / Disadvantage** — *Ventaja / Neutral / Desventaja*). Nicknamed Pokémon can't be recognised.
   - With the 2nd opponent, double battles show two cards side by side.
   - If your game puts the first opponent's name somewhere else in double battles, also calibrate **1st opponent (double battles)** (*1.er rival (combates dobles)*): when the 2nd opponent is recognized, the first one is read there instead of in *Rival*.
   - **Your moves:** also calibrate the **move menu** (*Menú de ataques*) with the Fight menu open, over the 4 moves. Each time you open it, BattleLens reads your Pokémon's moves and remembers them per species; every card then shows **"Your moves"** (*Tus movimientos*) with how much each one does to that opponent. Until they're read, it shows your Pokémon's likely moves for its level.

The interface is in **English or Spanish**: it follows your Windows language, or choose it in *Settings → Interface language* (`interface.language`). The Spanish menu names are given in *italics* above. Pokémon data (names, types, abilities, moves) is a separate setting, available in English, Spanish, French, German and Italian (`overlay.language`).

### Streaming with OBS (optional)

BattleLens is built for playing, and the stream mode is an extra: turned off, nothing changes. Your own card is hidden from screen capture on purpose, so viewers get their own card through OBS:

1. Tray → **Stream mode (OBS)** (*Modo stream (OBS)*).
2. Tray → **Copy URL for OBS** (*Copiar URL para OBS*) — by default `http://localhost:17320/`.
3. In OBS, add a **Browser source** with that URL (e.g. 800×900) and place it in your scene. The background is transparent.

The stream card updates with every opponent, slides in and out, and hides when the battle ends. Closing your private card doesn't hide it; `Ctrl+Alt+S` does. Add `?scale=1.5` to the URL to make it bigger. It has its own card mode (Normal by default) in *Settings → Stream mode*, and it only listens on your own PC (`127.0.0.1`).

### Configuration

Everything can be changed from tray → **Settings…** (*Ajustes…*) (changes apply immediately). The same values live in `%APPDATA%\BattleLens\config.toml`:

| Key | Default | Description |
|---|---|---|
| `hotkeys.recognize` / `calibrate` / `hide` | `Ctrl+Alt+P` / `C` / `H` | Global hotkeys. They need a modifier, because emulators use the F keys for save states |
| `recognition.threshold` | `80` | Minimum score (0-100) to accept a recognised name |
| `recognition.debug` | `false` | Saves every crop and what the OCR read into `debug/` |
| `detection.enabled` | `true` | Automatic battle detection (also from the tray) |
| `detection.interval_ms` | `500` | How often the name region is checked |
| `detection.hide_after_seconds` | `6` | Seconds without seeing the opponent before hiding the card (0 = never) |
| `overlay.mode` | `normal` | `normal` (compact) or `competitive` (full) card |
| `overlay.display` | `overlay` | `overlay` (over the game) or `panel` (separate window with the cards, the charts and the search box) |
| `hotkeys.toggle_mode` | `Ctrl+Alt+M` | Switch mode |
| `hotkeys.cycle_form` | `Ctrl+Alt+F` | Cycle the opponent's form (Mega Evolutions, Rotom…) |
| `hotkeys.toggle_stream` | `Ctrl+Alt+S` | Show/hide the stream card |
| `hotkeys.search` | `Ctrl+Alt+B` | Search for a Pokémon |
| `hotkeys.type_chart` | `Ctrl+Alt+T` | Show/hide the type chart |
| `hotkeys.natures` | `Ctrl+Alt+N` | Show/hide the nature chart |
| `stream.enabled` | `false` | Stream mode: browser source for OBS |
| `stream.port` | `17320` | Local port of the OBS source (`http://localhost:17320/`) |
| `stream.card_mode` | `normal` | Stream card: `normal` or `competitive`, independent of yours |
| `interface.language` | `auto` | Menus, notices and card labels: `auto` (Windows language), `es` or `en` |
| `overlay.language` | `es` | Pokémon data language: `es`, `en`, `fr`, `de`, `it` |
| `overlay.auto_hide_seconds` | `0` | Hide the card after N seconds (0 = never) |
| `overlay.type_icons` | `false` | Show types as icons instead of labels (downloaded once from PokéAPI, see below) |
| `overlay.sprites` | `false` | Pokémon picture in the card header (each one downloaded from PokéAPI the first time it appears, see below) |
| `updates.check` | `true` | Check once a day for a new version on GitHub (the only outgoing connection, besides the type icons and Pokémon pictures if you turn them on) |

### If recognition fails

1. Set `recognition.debug = true`, restart BattleLens and recognise a few opponents.
2. In `%APPDATA%\BattleLens\debug\`, the `*-recorte.png` file should contain only the name. If not, click **Recalibrate…** next to **Opponent** in **Settings → Profiles** (*Ajustes › Perfiles*).
3. If the crop looks right and it still fails, use tray → **Report a problem…** (*Informar de un problema…*): it creates a ZIP with your settings, the log and a capture of the emulator with what BattleLens reads in each region (your user folder and name are hidden; nothing is sent). It then opens the ["Bug" form](https://github.com/minimorcy/battlelens/issues/new/choose) with the version, emulator and game filled in, so you only have to attach the ZIP.

### Updates

BattleLens checks once a day whether there's a new version. If there is, it lets you know and the tray shows **Download BattleLens X.Y.Z…** (*Descargar BattleLens X.Y.Z…*), which opens the download page. To install it, run the new installer: your profiles and settings are kept. The check can be turned off in **Settings**.

### Known limitations

- **Non-regional forms** (Mega Evolutions, Rotom forms…) can't be told apart by name: choose them with the card's ◀ ▶ arrows or `Ctrl+Alt+F`. Gigantamax isn't listed because it doesn't change types or stats.
- **Level reading:** the level is only read if the calibrated region includes it. BattleLens retries with extra variants and a zoomed-in read of the right half, and tolerates digits misread as letters ("Nv. 1G"), but if it still can't read it, Competitive mode shows the card without likely moves or stats at its level. Normal mode doesn't need it.
- **Likely moves** are what a wild Pokémon or an ordinary trainer's Pokémon would know; gym leaders, rivals and competitive teams may carry others.
- **Stats at its level** use each game's formula (Gen 1-2, Let's Go, Legends: Arceus and Gen 3+); Legends Z-A and Champions use the Gen 3+ one for now.
- **Your moves** use their current type and power (e.g. Bite was Normal in Gen 1), and moves with a variable type (Hidden Power, Weather Ball, Tera Blast) show their base type.
- **The matchup is type-based** (STAB attacks) and accounts for abilities that change effectiveness: when every ability the Pokémon can have in that game does the same thing (Flygon's Levitate), it's applied; when only some do (Bronzong), the card warns you ("if it has Levitate"). Held items and abilities that ignore others (Mold Breaker) aren't considered.

### Uninstall

From *Settings → Apps → Installed apps → BattleLens*. When uninstalling, you're asked whether to delete your profiles too.

---

## For developers

Requirements: Windows 10/11 and [uv](https://docs.astral.sh/uv/), which downloads Python 3.12 automatically.

```bash
uv sync
uv run battlelens                         # run from source
uv run pytest                             # tests (OCR tests are skipped without an OCR language pack)
uv run python tools/build_dataset.py      # regenerate data/pokedex.json and learnsets.json from PokéAPI
uv run python packaging/make_icon.py      # regenerate the icon
uv run python tools/make_site_screenshots.py   # regenerate the website screenshots
uv run python packaging/build.py --self-test   # .exe + installer (needs Inno Setup 6) + ZIP
```

Layout: `core/` (pure logic), `vision/` (preprocessing), `platform/` (Win32, capture, OCR, hotkeys), `ui/`, `pipeline.py`, `app.py`. Packaging in `packaging/`; CI and releases in `.github/workflows/`; website in `site/` (see [docs/deploy-website.md](docs/deploy-website.md)).

### Publishing a release

1. Bump `version` in `pyproject.toml` and add its dated section to `CHANGELOG.md`.
2. Commit, create the tag and push it:
   ```bash
   git tag v0.2.0 && git push origin main v0.2.0
   ```
3. GitHub Actions runs the tests, builds, self-tests the `.exe` and publishes the Release with the installer, the ZIP and `SHA256SUMS.txt`.

The project follows spec-driven development with [OpenSpec](https://github.com/Fission-AI/OpenSpec): every change has its proposal, specs, design and tasks in `openspec/` (written in Spanish).

## License and credits

- Code: [MIT](LICENSE).
- Pokémon data: [PokéAPI](https://github.com/PokeAPI/pokeapi) (BSD-3-Clause).
- Type icons: they don't ship with the app. If you turn on *Types as icons*, BattleLens downloads them once (18 requests, so GitHub sees your IP) from the public [PokeAPI/sprites](https://github.com/PokeAPI/sprites) repository into `%APPDATA%\BattleLens\type-icons\`. The images are © Nintendo/Creatures Inc./GAME FREAK inc.
- Pokémon pictures: they don't ship either. If you turn on *Pokémon picture*, each one is downloaded the first time it appears (one request per new Pokémon) from the same repository into `%APPDATA%\BattleLens\sprites\`. © Nintendo/Creatures Inc./GAME FREAK inc.
