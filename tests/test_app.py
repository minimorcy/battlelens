import sys
import time

import numpy as np
import pytest
from PIL import Image, ImageDraw, ImageFont

pytestmark = [pytest.mark.windows, pytest.mark.skipif(sys.platform != "win32", reason="Windows")]


def _battle_frame(name: str) -> np.ndarray:
    img = Image.new("RGB", (240, 160), (112, 200, 160))
    d = ImageDraw.Draw(img)
    d.fontmode = "1"
    d.rectangle((10, 14, 110, 44), fill=(248, 248, 216), outline=(64, 64, 64))
    d.text((16, 17), name, fill=(64, 64, 64), font=ImageFont.truetype("consola.ttf", 10))
    return np.array(img.resize((720, 480), Image.NEAREST))


@pytest.fixture
def controller(qapp, tmp_path, monkeypatch):
    from battlelens.app import Controller
    from battlelens.core.config import Config
    from battlelens.core.pokedex import Pokedex

    monkeypatch.setenv("BATTLELENS_HOME", str(tmp_path))
    config = Config(
        hotkey_recognize="Ctrl+Alt+Shift+F20",
        hotkey_calibrate="Ctrl+Alt+Shift+F21",
        hotkey_hide="Ctrl+Alt+Shift+F22",
        updates_check=False,
        hotkey_toggle_mode="Ctrl+Alt+Shift+F18",
        hotkey_cycle_form="Ctrl+Alt+Shift+F17",
        hotkey_toggle_stream="Ctrl+Alt+Shift+F16",
        hotkey_search="Ctrl+Alt+Shift+F15",
        hotkey_type_chart="Ctrl+Alt+Shift+F14",
        hotkey_natures="Ctrl+Alt+Shift+F13",
        detection_enabled=False,
        hidden_sections_normal=(),  # ficha completa: los tests miran todas las secciones
        hidden_sections_competitive=(),
    )
    c = Controller(qapp, config, Pokedex.load())
    yield c
    c.hotkeys.stop()
    c.tray.hide()
    c.overlay.close()
    c.search_card.close()


@pytest.fixture
def fake_emulator(qapp):
    from PyQt6.QtGui import QImage, QPixmap
    from PyQt6.QtWidgets import QLabel

    frame = _battle_frame("ZIGZAGOON")
    label = QLabel()
    label.setWindowTitle("Fake emulator")
    label.setPixmap(QPixmap.fromImage(QImage(frame.data, 720, 480, frame.strides[0], QImage.Format.Format_RGB888).copy()))
    label.show()
    label.raise_()
    label.activateWindow()
    deadline = time.monotonic() + 0.6
    while time.monotonic() < deadline:
        qapp.processEvents()
        time.sleep(0.02)
    yield label
    label.close()


def _wait(qapp, predicate, timeout=5.0):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        qapp.processEvents()
        if predicate():
            return True
        time.sleep(0.02)
    return False


def test_reconocimiento_completo(qapp, controller, fake_emulator, tmp_path, requires_ocr):
    from battlelens.core.profiles import Profile, Region
    from battlelens.platform.windows import WindowInfo

    controller.select_window(WindowInfo(int(fake_emulator.winId()), "Fake emulator", "python.exe", 0))
    controller.profiles.save(Profile("Fake", Region.from_pixels(14, 16, 70, 13, 240, 160)))

    controller.recognize()
    assert _wait(qapp, lambda: not controller._busy and controller.overlay.isVisible())
    from PyQt6.QtWidgets import QLabel

    texts = [w.text() for w in controller.overlay.findChildren(QLabel)]
    assert "Zigzagoon" in texts
    assert (tmp_path / "state.json").exists()


def test_sin_ventana_ni_perfil_avisa(qapp, controller):
    messages = []
    controller.tray.notify = lambda msg, warning=False: messages.append(msg)
    controller.target = None
    controller.recognize()
    assert "ventana" in messages[-1]

    from battlelens.platform.windows import WindowInfo

    controller.target = WindowInfo(1, "x", "x.exe", 0)
    controller.recognize()
    assert "calibra" in messages[-1]
    assert not controller._busy


def test_aviso_de_atajos_no_registrados_con_todos_los_nombres(qapp, controller):
    from battlelens.platform.hotkeys import parse_hotkey

    messages = []
    controller.tray.notify = lambda msg, warning=False: messages.append(msg)
    # Antes, «search» y «type_chart» no tenían nombre y el aviso daba KeyError
    controller._startup_notices(["search", "type_chart"], {"search": parse_hotkey("Ctrl+Alt+B")})
    assert "buscar Pokémon (Ctrl+Alt+B)" in messages[-1] and "tabla de tipos (inválido)" in messages[-1]


def test_ventana_cerrada_borra_objetivo(qapp, controller, fake_emulator):
    from battlelens.core.profiles import Profile, Region
    from battlelens.platform.windows import WindowInfo

    messages = []
    controller.tray.notify = lambda msg, warning=False: messages.append(msg)
    controller.select_window(WindowInfo(0x7FFFFFF0, "gone", "gone.exe", 0))
    controller.profiles.save(Profile("Fake", Region(0.1, 0.1, 0.3, 0.1)))
    controller.recognize()
    assert _wait(qapp, lambda: not controller._busy)
    assert controller.target is None
    assert "no está disponible" in messages[-1]


def test_reconocimiento_simultaneo_se_ignora(qapp, controller, fake_emulator, requires_ocr):
    from battlelens.core.profiles import Profile, Region
    from battlelens.platform.windows import WindowInfo

    controller.select_window(WindowInfo(int(fake_emulator.winId()), "Fake emulator", "python.exe", 0))
    controller.profiles.save(Profile("Fake", Region.from_pixels(14, 16, 70, 13, 240, 160)))
    started = []
    original = controller._pool.start
    controller._pool.start = lambda task: (started.append(task), original(task))
    controller.recognize()
    controller.recognize()
    assert len(started) == 1
    assert _wait(qapp, lambda: not controller._busy)


@pytest.mark.parametrize(
    ("outcome", "available", "expected"),
    [("cancelled", False, "cancelada"), ("success", True, "Ya puedes"), ("success", False, "Reinicia")],
)
def test_resultado_instalacion_ocr(qapp, controller, monkeypatch, outcome, available, expected):
    from battlelens.platform.ocr_setup import InstallOutcome, InstallResult

    messages = []
    controller.tray.notify = lambda msg, warning=False: messages.append(msg)
    monkeypatch.setattr(type(controller), "ocr_available", staticmethod(lambda: available))
    controller.tray.set_ocr_missing(True)
    controller._on_ocr_installed(InstallResult(InstallOutcome(outcome), "es-ES", 0))
    assert expected in messages[-1]
    assert controller.tray.install_ocr_action.isVisible() == (not (outcome == "success" and available))


def test_activacion_automatica_por_juego(qapp, controller, fake_emulator):
    from battlelens.core.profiles import Profile, Region
    from battlelens.platform.windows import WindowInfo

    messages = []
    controller.tray.notify = lambda msg, warning=False: messages.append(msg)
    esmeralda = Profile("Esmeralda", Region(0.1, 0.1, 0.2, 0.05), game="emerald")
    espada = Profile("Espada", Region(0.1, 0.1, 0.2, 0.05), game="sword-shield")
    controller.profiles.save(espada)
    controller.profiles.save(esmeralda)  # queda activo
    fake_emulator.setWindowTitle("Eden Nightly | Pokémon Espada (64-bit) | 1.3.2")
    qapp.processEvents()

    controller.select_window(WindowInfo(int(fake_emulator.winId()), "x", "eden.exe", 0))
    assert controller.profiles.active_id == espada.id
    assert "Espada" in messages[-1]


def test_juego_sin_perfil_mantiene_el_activo(qapp, controller, fake_emulator):
    from battlelens.core.profiles import Profile, Region
    from battlelens.platform.windows import WindowInfo

    esmeralda = Profile("Esmeralda", Region(0.1, 0.1, 0.2, 0.05), game="emerald")
    controller.profiles.save(esmeralda)
    fake_emulator.setWindowTitle("Citra | Pokémon X")
    qapp.processEvents()
    controller.select_window(WindowInfo(int(fake_emulator.winId()), "x", "citra.exe", 0))
    assert controller.profiles.active_id == esmeralda.id


def test_cambiar_juego_del_perfil(qapp, controller):
    from battlelens.core.profiles import Profile, Region

    controller.tray.notify = lambda msg, warning=False: None
    p = Profile("Viejo", Region(0.1, 0.1, 0.2, 0.05))
    controller.profiles.save(p)
    controller.set_profile_game("sword-shield")
    assert controller.profiles.active.game == "sword-shield"
    controller.profiles.load(preferred_active=p.id)  # persistido en disco
    assert controller.profiles.active.game == "sword-shield"


def _show_frame(qapp, label, frame):
    from PyQt6.QtGui import QImage, QPixmap

    h, w = frame.shape[:2]
    label.setPixmap(QPixmap.fromImage(QImage(frame.data, w, h, frame.strides[0], QImage.Format.Format_RGB888).copy()))
    qapp.processEvents()


@pytest.fixture
def auto_controller(qapp, tmp_path, monkeypatch):
    from battlelens.app import Controller
    from battlelens.core.config import Config
    from battlelens.core.pokedex import Pokedex

    monkeypatch.setenv("BATTLELENS_HOME", str(tmp_path))
    config = Config(
        hotkey_recognize="Ctrl+Alt+Shift+F20",
        hotkey_calibrate="Ctrl+Alt+Shift+F21",
        hotkey_hide="Ctrl+Alt+Shift+F22",
        updates_check=False,
        hotkey_toggle_mode="Ctrl+Alt+Shift+F18",
        hotkey_cycle_form="Ctrl+Alt+Shift+F17",
        hotkey_toggle_stream="Ctrl+Alt+Shift+F16",
        hotkey_search="Ctrl+Alt+Shift+F15",
        hotkey_type_chart="Ctrl+Alt+Shift+F14",
        hotkey_natures="Ctrl+Alt+Shift+F13",
        detection_enabled=True,
        detection_interval_ms=200,
        detection_hide_after_seconds=1.0,
        detection_require_level=False,  # los fotogramas sintéticos solo llevan el nombre
    )
    c = Controller(qapp, config, Pokedex.load())
    yield c
    c._watch_timer.stop()
    c.hotkeys.stop()
    c.tray.hide()
    c.overlay.close()
    c.search_card.close()


def _overlay_name(controller):
    from PyQt6.QtWidgets import QLabel

    labels = [w for w in controller.overlay.findChildren(QLabel) if w.objectName() == "species-name"]
    return labels[0].text() if labels and controller.overlay.isVisible() else None


def test_deteccion_automatica_de_extremo_a_extremo(qapp, auto_controller, fake_emulator, requires_ocr):
    from battlelens.core.profiles import Profile, Region
    from battlelens.platform.windows import WindowInfo

    c = auto_controller
    c.tray.notify = lambda msg, warning=False: None
    c.profiles.save(Profile("Fake", Region.from_pixels(14, 16, 70, 13, 240, 160)))
    c.select_window(WindowInfo(int(fake_emulator.winId()), "Fake emulator", "python.exe", 0))
    assert c.auto_detect

    # 1. Entra en combate: la ficha aparece sin pulsar nada
    assert _wait(qapp, lambda: _overlay_name(c) == "Zigzagoon", timeout=6)

    # 2. Cambia el rival
    _show_frame(qapp, fake_emulator, _battle_frame("GEODUDE"))
    assert _wait(qapp, lambda: _overlay_name(c) == "Geodude", timeout=6)

    # 3. Termina el combate: escena sin recuadro de nombre → se oculta sola
    scene = np.full((480, 720, 3), (112, 200, 160), dtype=np.uint8)
    _show_frame(qapp, fake_emulator, scene)
    assert _wait(qapp, lambda: not c.overlay.isVisible(), timeout=6)


def test_conmutador_de_deteccion_persiste(qapp, controller, tmp_path):
    from battlelens.core.config import AppState

    controller.set_auto_detect(True)
    assert controller.auto_detect and controller.tray.auto_detect_action.isChecked()
    controller.set_auto_detect(False)
    assert not controller.auto_detect and not controller.tray.auto_detect_action.isChecked()
    assert AppState.load(tmp_path / "state.json").auto_detect is False


def _double_frame(rival: str, own: str) -> np.ndarray:
    img = Image.new("RGB", (240, 160), (112, 200, 160))
    d = ImageDraw.Draw(img)
    d.fontmode = "1"
    font = ImageFont.truetype("consola.ttf", 10)
    d.rectangle((10, 14, 110, 44), fill=(248, 248, 216), outline=(64, 64, 64))
    d.text((16, 17), rival, fill=(64, 64, 64), font=font)
    d.rectangle((130, 110, 230, 140), fill=(248, 248, 216), outline=(64, 64, 64))
    d.text((136, 113), own, fill=(64, 64, 64), font=font)
    return np.array(img.resize((720, 480), Image.NEAREST))


def test_auto_actualiza_al_cambiar_tu_pokemon(qapp, auto_controller, fake_emulator, requires_ocr):
    from battlelens.core.profiles import Profile, Region
    from battlelens.platform.windows import WindowInfo

    c = auto_controller
    c.tray.notify = lambda msg, warning=False: None
    profile = Profile("Fake", Region.from_pixels(14, 16, 70, 13, 240, 160),
                      own_region=Region.from_pixels(134, 112, 70, 13, 240, 160))
    c.profiles.save(profile)
    _show_frame(qapp, fake_emulator, _double_frame("GEODUDE", "TENTACOOL"))
    c.select_window(WindowInfo(int(fake_emulator.winId()), "Fake emulator", "python.exe", 0))

    def verdict():
        from PyQt6.QtWidgets import QLabel

        labels = [w.text() for w in c.overlay.findChildren(QLabel) if w.objectName() == "verdict"]
        return labels[0] if labels and c.overlay.isVisible() else None

    # Tentacool (Agua/Veneno) contra Geodude (Roca/Tierra): ventaja
    assert _wait(qapp, lambda: verdict() == "Ventaja", timeout=6)
    # Sacas a Pidgey (Normal/Volador) contra Geodude: desventaja
    _show_frame(qapp, fake_emulator, _double_frame("GEODUDE", "PIDGEY"))
    assert _wait(qapp, lambda: verdict() == "Desventaja", timeout=6)


# ---- ajustes y actualizaciones (add-settings-and-updates) --------------------------

def test_aplicar_ajustes_en_caliente(qapp, controller, tmp_path):
    from dataclasses import replace

    from battlelens.core.config import load_config
    from battlelens.platform.hotkeys import HotkeyManager, parse_hotkey

    controller.tray.notify = lambda msg, warning=False: None
    new = replace(controller.config, language="en", threshold=70.0, hotkey_recognize="Ctrl+Alt+Shift+F19",
                  detection_interval_ms=900)
    controller.apply_config(new)
    assert controller.overlay.language == "en" and controller.pipeline.matcher.threshold == 70.0
    assert controller._watch_timer.interval() == 900
    assert load_config(tmp_path / "config.toml") == new
    # el atajo antiguo queda libre y el nuevo ocupado
    probe_old = HotkeyManager({"x": parse_hotkey("Ctrl+Alt+Shift+F20")})
    probe_new = HotkeyManager({"x": parse_hotkey("Ctrl+Alt+Shift+F19")})
    try:
        assert probe_old.start() == []
        assert probe_new.start() == ["x"]
    finally:
        probe_old.stop()
        probe_new.stop()
    assert "Ctrl+Alt+Shift+F19" in controller.tray._recognize_action.text()


def test_aviso_de_version_nueva(qapp, controller):
    from battlelens.core.updates import Release

    messages = []
    controller.tray.notify = lambda msg, warning=False: messages.append(msg)
    controller._on_update_checked(Release("9.9.9", "https://example.invalid/r"))
    assert controller.tray.update_action.isVisible()
    assert controller.tray.update_action.text() == "Descargar BattleLens 9.9.9…"
    assert "9.9.9" in messages[-1]
    assert controller.state.last_update_check is not None


def test_sin_version_nueva_no_hay_opcion(qapp, controller):
    controller._on_update_checked(None)
    assert not controller.tray.update_action.isVisible()


def test_comprobacion_desactivada_no_consulta(qapp, controller):
    calls = []
    controller.check_for_updates(fetch=lambda: calls.append(1) or {})
    _wait_pool(qapp)
    assert calls == []  # updates_check=False en el fixture


def _wait_pool(qapp):
    from PyQt6.QtCore import QThreadPool

    QThreadPool.globalInstance().waitForDone(2000)
    qapp.processEvents()



# ---- modos de ficha (add-display-modes) -----------------------------------------------

def test_cambio_de_modo_redibuja_la_ficha_visible(qapp, controller, tmp_path):
    from PyQt6.QtWidgets import QLabel

    from battlelens.core.config import load_config

    controller.tray.notify = lambda msg, warning=False: None
    controller._show_battle((759, None, None), "sword-shield", None, (10, None, None))
    qapp.processEvents()

    def names(obj):
        return [w.text() for w in controller.overlay.findChildren(QLabel) if w.objectName() == obj]

    assert controller.overlay.mode == "normal" and not names("move")
    controller.toggle_mode()  # como Ctrl+Alt+M
    qapp.processEvents()
    assert controller.overlay.mode == "competitive"
    assert names("species-name") == ["Stufful"] and names("level") == ["Nv. 10"] and len(names("move")) == 4
    assert controller.tray.mode_actions["competitive"].isChecked()
    assert load_config(tmp_path / "config.toml").overlay_mode == "competitive"
    controller.set_mode("normal")
    qapp.processEvents()
    assert not names("move") and load_config(tmp_path / "config.toml").overlay_mode == "normal"


def _card_names(controller, obj, searched=False):
    from PyQt6.QtWidgets import QLabel

    card = controller.search_card if searched else controller.overlay
    return [w.text() for w in card.findChildren(QLabel) if w.objectName() == obj]


def test_cambiar_de_forma_rotom(qapp, controller):
    controller._show_battle((479, None, None), "platinum", None)
    qapp.processEvents()
    assert _card_names(controller, "species-name") == ["Rotom"]
    assert _card_names(controller, "form-hint") == ["Ctrl+Alt+Shift+F17: cambiar de forma"]
    controller.cycle_form()
    controller.cycle_form()  # como Ctrl+Alt+F dos veces
    qapp.processEvents()
    assert _card_names(controller, "species-name") == ["Rotom Lavado"]


def test_forma_se_mantiene_en_el_combate_y_se_olvida_al_salir(qapp, controller):
    controller._show_battle((6, None, None), "x-y", None)
    controller.cycle_form()
    controller._show_battle((6, None, None), "x-y", None)  # la detección vuelve a reconocerlo
    qapp.processEvents()
    assert _card_names(controller, "species-name") == ["Mega-Charizard X"]
    controller._show_battle((16, None, None), "x-y", None)  # entra otro Pokémon
    controller._show_battle((6, None, None), "x-y", None)
    qapp.processEvents()
    assert _card_names(controller, "species-name") == ["Charizard"]


def test_cambiar_de_forma_sin_formas_no_hace_nada(qapp, controller):
    controller._show_battle((16, 479, None), "platinum", None)  # Pidgey y Rotom: alterna el 2.º
    controller.cycle_form()
    qapp.processEvents()
    assert _card_names(controller, "species-name") == ["Pidgey", "Rotom Calor"]
    controller._show_battle((16, None, None), "platinum", None)
    controller.cycle_form()
    qapp.processEvents()
    assert _card_names(controller, "species-name") == ["Pidgey"]


def test_flechas_de_forma_en_la_tarjeta(qapp, controller):
    from PyQt6.QtWidgets import QPushButton

    def arrow(name):
        (button,) = [b for b in controller.overlay.findChildren(QPushButton) if b.objectName() == name]
        return button

    controller._show_battle((16, 479, None), "platinum", None)  # solo Rotom tiene otras formas
    qapp.processEvents()
    assert "Ctrl+Alt+Shift+F17" in arrow("form-next").toolTip()
    arrow("form-prev").click()  # hacia atrás: de Rotom a su última forma
    qapp.processEvents()
    names = _card_names(controller, "species-name")
    assert names[0] == "Pidgey" and names[1] not in ("Rotom", "Rotom Calor")
    arrow("form-next").click()
    qapp.processEvents()
    assert _card_names(controller, "species-name") == ["Pidgey", "Rotom"]


def test_movimientos_de_una_mega(qapp, controller):
    controller.set_mode("competitive")
    controller._show_battle((6, None, None), "x-y", None, (50, None, None))
    controller.cycle_form()
    qapp.processEvents()
    assert _card_names(controller, "species-name") == ["Mega-Charizard X"]
    assert len(_card_names(controller, "move")) == 4


def test_menu_de_ataques_actualiza_la_ficha(qapp, controller):
    from battlelens.core.learnsets import Learnsets
    from battlelens.core.profiles import Profile, Region

    profile = Profile("Espada", Region(0.6, 0.05, 0.2, 0.05), game="sword-shield")
    controller.profiles.save(profile)
    controller._show_battle((821, None, 813), "sword-shield", None, (None, None, None))
    qapp.processEvents()
    assert not _card_names(controller, "own-move")  # sin memoria ni nivel: no hay apartado
    moves = tuple(Learnsets.get().move(i) for i in ("ember", "double-kick"))
    controller._on_moves_read((profile, moves))
    qapp.processEvents()
    assert _card_names(controller, "own-move") == ["Ascuas", "Doble Patada"]
    assert controller.move_memory.get(profile.id, 813) == ["ember", "double-kick"]
    controller._on_moves_read((profile, ()))  # lectura no válida: no cambia nada
    assert controller.move_memory.get(profile.id, 813) == ["ember", "double-kick"]


def test_probables_de_tu_pokemon_con_nivel(qapp, controller):
    from battlelens.core.profiles import Profile, Region

    controller.profiles.save(Profile("Espada", Region(0.6, 0.05, 0.2, 0.05), game="sword-shield"))
    controller._show_battle((821, None, 813), "sword-shield", None, (None, None, 15))
    qapp.processEvents()
    assert len(_card_names(controller, "own-move")) == 4


def _free_port():
    import socket

    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def test_modo_stream_publica_y_oculta(qapp, controller, tmp_path):
    from battlelens.core.config import load_config

    controller.tray.notify = lambda msg, warning=False: None
    controller.apply_config(replace_config(controller, stream_port=_free_port()))
    controller.set_stream_enabled(True)  # como la casilla «Modo stream» de la bandeja
    assert controller.stream_server.running and controller.tray.stream_action.isChecked()
    assert controller.tray.copy_url_action.isEnabled()
    assert load_config(tmp_path / "config.toml").stream_enabled
    try:
        controller._show_battle((66, None, 813), "sword-shield", None, (16, None, 15))
        snapshot = controller.stream_state.snapshot()
        assert snapshot["visible"] and snapshot["cards"][0]["name"] == "Machop"
        assert snapshot["cards"][0]["versus"]["title"] == "Contra tu Scorbunny"

        controller.hide_overlay()  # clic en la ficha privada
        assert controller.stream_state.visible
        controller.toggle_stream_card()  # Ctrl+Alt+S
        assert not controller.stream_state.visible
        controller.toggle_stream_card()
        assert controller.stream_state.visible

        controller.overlay.show()
        controller._end_battle()  # la detección da por terminado el combate
        assert not controller.stream_state.visible and not controller.overlay.isVisible()

        controller.panel.dock()  # modo Panel: la ficha del último rival se queda; la del stream, no
        controller._show_battle((66, None, 813), "sword-shield", None, (16, None, 15))
        controller._end_battle()
        assert not controller.stream_state.visible and controller.overlay.isVisible()
        controller.panel.undock()
    finally:
        controller.set_stream_enabled(False)
    assert not controller.stream_server.running and not controller.tray.copy_url_action.isEnabled()


def test_modo_de_la_ficha_del_stream_desde_ajustes(qapp, controller):
    controller.tray.notify = lambda msg, warning=False: None
    controller._show_battle((66, None, None), "sword-shield", None, (16, None, None))
    assert controller.stream_state.snapshot()["cards"][0]["level"] is None
    controller.apply_config(replace_config(controller, stream_card_mode="competitive"))
    snapshot = controller.stream_state.snapshot()
    assert snapshot["mode"] == "competitive" and snapshot["cards"][0]["level"] == "Nv. 16"
    assert controller.overlay.mode == "normal"  # la ficha privada no cambia


def test_ajustes_reinician_el_servidor_en_otro_puerto(qapp, controller):
    controller.tray.notify = lambda msg, warning=False: None
    first, second = _free_port(), _free_port()
    controller.apply_config(replace_config(controller, stream_enabled=True, stream_port=first))
    try:
        assert controller.stream_server.port == first
        controller.apply_config(replace_config(controller, stream_port=second))
        assert controller.stream_server.port == second
        assert controller.tray.copy_url_action.text().endswith(f"(http://localhost:{second}/)")
    finally:
        controller.apply_config(replace_config(controller, stream_enabled=False))


def test_copiar_url_para_obs(qapp, controller):
    from PyQt6.QtGui import QGuiApplication

    messages = []
    controller.tray.notify = lambda msg, warning=False: messages.append(msg)
    port = _free_port()
    controller.apply_config(replace_config(controller, stream_enabled=True, stream_port=port))
    try:
        controller.copy_stream_url()
        assert QGuiApplication.clipboard().text() == f"http://localhost:{port}/"
        assert messages[-1] == f"URL copiada: http://localhost:{port}/"
    finally:
        controller.apply_config(replace_config(controller, stream_enabled=False))


def test_puerto_ocupado_avisa(qapp, controller):
    import socket

    warnings = []
    controller.tray.notify = lambda msg, warning=False: warnings.append(msg) if warning else None
    busy = socket.socket()
    busy.bind(("127.0.0.1", 0))
    busy.listen()
    port = busy.getsockname()[1]
    try:
        controller.apply_config(replace_config(controller, stream_enabled=True, stream_port=port))
        assert not controller.stream_server.running
        assert warnings == [f"El puerto {port} está ocupado: cámbialo en Ajustes."]
    finally:
        busy.close()
        controller.apply_config(replace_config(controller, stream_enabled=False))


def replace_config(controller, **changes):
    from dataclasses import replace

    return replace(controller.config, **changes)


def test_modo_desde_ajustes(qapp, controller):
    from dataclasses import replace

    controller.tray.notify = lambda msg, warning=False: None
    controller.apply_config(replace(controller.config, overlay_mode="competitive"))
    assert controller.overlay.mode == "competitive" and controller.tray.mode_actions["competitive"].isChecked()


def test_bloques_plegados_persisten(qapp, controller, tmp_path):
    """Lo plegado se guarda en state.json por modo y «Desplegar todas las secciones» lo vacía (improve-card-visuals)."""
    from battlelens.core.config import AppState

    controller.overlay.mode = "competitive"
    controller.overlay.show_species(controller.pokedex.get_species(759), None, level=10)
    qapp.processEvents()
    controller.overlay.toggle_block("abilities")
    assert AppState.load(tmp_path / "state.json").collapsed_sections == {"competitive": ["abilities"]}
    controller.expand_all_sections()
    assert AppState.load(tmp_path / "state.json").collapsed_sections == {}
    assert not any(b.collapsed for b in controller.overlay.blocks())


# ---- ventana de Ajustes con secciones (redesign-settings-window) ------------------------

def test_ajustes_ventana_unica_y_no_modal(qapp, controller):
    controller.tray.notify = lambda msg, warning=False: None
    controller.show_settings()
    window = controller._settings
    window.threshold.setValue(42)  # cambio sin guardar
    controller.show_settings("profiles")
    assert controller._settings is window and window.current_section() == "profiles"
    assert window.threshold.value() == 42 and not controller._modal_open
    window.ask_unsaved = lambda: "discard"
    window.close()


def test_ajustes_reflejan_la_bandeja(qapp, controller):
    controller.tray.notify = lambda msg, warning=False: None
    controller.show_settings()
    window = controller._settings
    controller.set_mode("competitive")
    controller.set_auto_detect(True)
    assert window.mode.currentData() == "competitive" and window.detection_enabled.isChecked()
    assert not window.has_changes()
    controller.set_auto_detect(False)
    window.hide()


def test_ajustes_guardan_y_aplican(qapp, controller, tmp_path):
    from battlelens.core.config import load_config

    controller.tray.notify = lambda msg, warning=False: None
    controller.show_settings()
    window = controller._settings
    window.language.setCurrentIndex(window.language.findData("en"))
    assert window._save()
    assert controller.overlay.language == "en" and load_config(tmp_path / "config.toml").language == "en"
    window.hide()


def test_perfil_desde_ajustes(qapp, controller, monkeypatch):
    from battlelens.core.profiles import Profile, Region

    controller.tray.notify = lambda msg, warning=False: None
    first, second = Profile("A", Region(0.1, 0.1, 0.2, 0.05)), Profile("B", Region(0.1, 0.1, 0.2, 0.05))
    controller.profiles.save(first, activate=True)
    controller.profiles.save(second, activate=False)
    controller.show_settings("profiles")
    window = controller._settings
    row = next(i for i in range(window.profile_list.count())
               if window.profile_list.item(i).data(0x0100) == second.id)  # Qt.ItemDataRole.UserRole
    window.profile_list.setCurrentRow(row)
    assert controller.profiles.active_id == second.id
    controller.set_profile_game("emerald")
    assert window.game_combo.currentData() == "emerald"
    from battlelens import app as app_module

    installs = []
    controller.install_ocr = installs.append
    monkeypatch.setattr(app_module, "available_languages", lambda: ["es-ES", "en-US"])
    controller.set_profile_language("fr")
    assert controller.profiles.active.ocr_languages == ("fr", "en") and installs == ["fr"]  # ofrece instalarlo
    assert window.game_language_combo.currentData() == "fr"
    controller.set_profile_language("en")
    assert controller.profiles.active.ocr_languages == ("en",)
    window.hide()


def test_cambiar_de_perfil_con_otras_regiones_no_rompe_la_deteccion(controller):
    """Con la detección en marcha, cambiar a un perfil con más regiones cerraba la app (ValueError en un slot)."""
    import numpy as np

    from battlelens.core.profiles import Profile, Region

    solo_rival = Profile("Solo rival", Region(0.1, 0.1, 0.3, 0.1))
    completo = Profile("Completo", Region(0.1, 0.1, 0.3, 0.1), own_region=Region(0.1, 0.8, 0.3, 0.1))
    controller.profiles.save(solo_rival, activate=True)
    controller.profiles.save(completo)
    controller.battle.on_frame(np.zeros((12, 32), np.uint8), 0.0)
    controller.tray.profile_selected.emit(completo.id)
    assert controller.profiles.active_id == completo.id
    assert controller.battle._last is None  # la detección empieza de cero con las regiones nuevas
    controller.battle.on_frame(np.zeros((12, 64), np.uint8), 0.5)


def test_calibrar_a_mano_pide_rival_tu_pokemon_y_ataques(controller, monkeypatch):
    """Calibrar nuevo perfil: el rival y, opcionales, el 2.º rival, tu Pokémon y el menú de ataques (con otra captura)."""
    from battlelens import app as app_module
    from battlelens.core.profiles import Region

    first, menu = np.zeros((480, 720, 3), np.uint8), np.ones((480, 720, 3), np.uint8)
    drawn = {"rival": Region(0.6, 0.05, 0.3, 0.08), "rival_doubles": Region(0.6, 0.12, 0.3, 0.08),
             "rival2": Region(0.2, 0.05, 0.3, 0.08), "own": Region(0.05, 0.6, 0.3, 0.08), "moves": Region(0.5, 0.75, 0.45, 0.2)}
    asked = []

    class FakeCalibration:
        def __init__(self, image, title, target=app_module.Controller.REGION_TARGETS["rival"], optional=False,
                     recapture=None):
            role = next(r for r, t in app_module.Controller.REGION_TARGETS.items() if t == target)
            asked.append((role, optional, recapture is not None, title[-5:]))
            self.image = recapture() if role == "moves" else image  # «Volver a capturar» con el menú abierto
            self.region = drawn[role]

        def exec(self):
            return True

    monkeypatch.setattr(app_module, "CalibrationDialog", FakeCalibration)
    monkeypatch.setattr(app_module, "ask_profile", lambda name, games, game, lang: ("A mano", game))
    monkeypatch.setattr(controller, "_capture_for_calibration", lambda: menu)
    controller.tray.notify = lambda msg, warning=False: None
    controller._calibrate_new_with(first)
    assert asked == [("rival", False, False, "(1/5)"), ("rival_doubles", True, True, "(2/5)"),
                     ("rival2", True, True, "(3/5)"), ("own", True, True, "(4/5)"), ("moves", True, True, "(5/5)")]
    profile = controller.profiles.active
    assert (profile.region, profile.rival_doubles_region, profile.rival2_region, profile.own_region,
            profile.moves_region) == (drawn["rival"], drawn["rival_doubles"], drawn["rival2"], drawn["own"],
                                      drawn["moves"])


def test_calibrar_a_mano_saltando_lo_opcional(controller, monkeypatch):
    from battlelens import app as app_module
    from battlelens.core.profiles import Region

    class FakeCalibration:
        def __init__(self, image, title, target=None, optional=False, recapture=None):
            self.image, self.optional = image, optional
            self.region = None if optional else Region(0.6, 0.05, 0.3, 0.08)

        def exec(self):
            return not self.optional  # Esc / «Saltar»

    monkeypatch.setattr(app_module, "CalibrationDialog", FakeCalibration)
    monkeypatch.setattr(app_module, "ask_profile", lambda name, games, game, lang: ("Solo rival", game))
    controller.tray.notify = lambda msg, warning=False: None
    controller._calibrate_new_with(np.zeros((480, 720, 3), np.uint8))
    profile = controller.profiles.active
    assert profile.name == "Solo rival" and profile.own_region is None and profile.moves_region is None
    assert profile.rival2_region is None and profile.rival_doubles_region is None


def test_ctrl_c_cierra_la_app_y_los_errores_se_registran(qapp, monkeypatch, caplog):
    from battlelens import app as app_module

    quits = []
    monkeypatch.setattr(qapp, "quit", lambda: quits.append(1))
    app_module._log_unhandled(KeyboardInterrupt, KeyboardInterrupt(), None)
    assert quits == [1] and "Error no controlado" not in caplog.text
    app_module._log_unhandled(ValueError, ValueError("x"), None)
    assert quits == [1] and "Error no controlado" in caplog.text


def test_pantalla_de_inicio_aplica_perfil_modo_y_deteccion(controller, monkeypatch):
    from battlelens.core.config import load_config
    from battlelens.core.profiles import Profile, Region

    for name in ("Rojo Fuego", "Espada"):
        controller.profiles.save(Profile(name, Region(0.6, 0.05, 0.3, 0.08)), activate=True)
    profiles, active = controller._profiles_snapshot()
    other = next(p.id for p in profiles if p.id != active)
    controller.show_start_screen()
    dialog = controller._start
    assert dialog.profile_id == active and not dialog.auto_detect  # la detección viene apagada en el fixture
    dialog.profile_combo.setCurrentIndex(dialog.profile_combo.findData(other))
    dialog.mode_combo.setCurrentIndex(dialog.mode_combo.findData("competitive"))
    dialog.auto_toggle.setChecked(True)
    dialog.show_toggle.setChecked(False)
    dialog.accept()
    assert controller.profiles.active_id == other and controller.config.overlay_mode == "competitive"
    assert controller._watch_timer.isActive()
    assert load_config(controller.data_dir / "config.toml").start_screen is False


def test_deteccion_sin_nivel_no_muestra_la_ficha(controller, monkeypatch):
    fp = np.zeros((12, 32), np.uint8)
    shown = []
    monkeypatch.setattr(controller, "_show_battle", lambda *a: shown.append(a[0]))
    controller._on_auto_result(((None, 173, None), fp, None, (None, None, None)))  # Pokédex
    assert shown == []
    controller._busy = True
    controller._on_auto_result(((25, None, None), fp + 50, type("P", (), {"game": None})(), (12, None, None)))
    assert shown == [(25, None, None)]


@pytest.mark.parametrize("rival2_x, expected", [(0.49, ["Bulbasaur", "Charmander"]), (0.05, ["Bulbasaur", "Charmander"]),
                                                 (0.77, ["Charmander", "Bulbasaur"])])
def test_dobles_en_el_orden_de_la_pantalla(controller, monkeypatch, rival2_x, expected):
    """Las fichas van de izquierda a derecha como los recuadros, aunque el «2.º rival» esté a la izquierda."""
    from battlelens.core.profiles import Profile, Region

    rival_x = 0.76 if rival2_x < 0.76 else 0.3
    controller.profiles.save(Profile("Dobles", Region(rival_x, 0.03, 0.22, 0.06), game="sword-shield",
                                     rival2_region=Region(rival2_x, 0.03, 0.22, 0.06)), activate=True)
    shown = []
    monkeypatch.setattr(controller.overlay, "show_battle", lambda rivals, *a: shown.append([v.name for v in rivals]))
    controller._show_battle((4, 1, None), "sword-shield", None, (12, 14, None))  # rival Charmander, 2.º Bulbasaur
    assert shown == [expected]


def test_dobles_con_region_de_dobles_ordena_por_ella(controller, monkeypatch):
    """Con región de dobles, el orden compara el 2.º rival con ella y no con la del rival."""
    from battlelens.core.profiles import Profile, Region

    controller.profiles.save(Profile("Dobles", Region(0.76, 0.03, 0.22, 0.06), game="sword-shield",
                                     rival2_region=Region(0.49, 0.03, 0.22, 0.06),
                                     rival_doubles_region=Region(0.2, 0.03, 0.22, 0.06)), activate=True)
    shown = []
    monkeypatch.setattr(controller.overlay, "show_battle", lambda rivals, *a: shown.append([v.name for v in rivals]))
    controller._show_battle((4, 1, None), "sword-shield", None, (12, 14, None))
    assert shown == [["Charmander", "Bulbasaur"]]


def test_buscar_pokemon_abre_su_propia_ficha(qapp, controller, monkeypatch):
    """La ficha buscada va aparte de la del rival y no sale en el stream (spec pokemon-search)."""
    from battlelens import app
    from battlelens.core.profiles import Profile, Region

    opened = []

    class FakeDialog:
        def __init__(self, entries, matcher):
            assert ("Rotom Lavado", [("Eléctrico", "electric"), ("Agua", "water")], (479, "rotom-wash")) in entries
            self.choice = (479, "rotom-wash")  # como elegir la sugerencia «Rotom Lavado»
            self.raised = 0
            opened.append(self)

        def exec(self):
            controller.search_pokemon()  # el atajo otra vez con el buscador abierto
            assert not controller._modal_open  # la detección sigue mientras se escribe
            return 1

        def raise_(self):
            self.raised += 1

        def activateWindow(self):
            pass

    monkeypatch.setattr(app, "SearchDialog", FakeDialog)
    controller.profiles.save(Profile("Platino", Region(0.6, 0.05, 0.2, 0.05), game="platinum"))
    controller._show_battle((759, None, None), "platinum", None)  # rival: Stufful
    stream = controller._stream_args
    controller.search_pokemon()  # como Ctrl+Alt+B
    qapp.processEvents()
    assert len(opened) == 1 and opened[0].raised == 1 and controller._search is None  # un solo buscador
    assert _card_names(controller, "species-name") == ["Stufful"]  # la del rival no cambia
    assert controller.search_card.isVisible() and _card_names(controller, "species-name", True) == ["Rotom Lavado"]
    assert controller._last_search == (479, "rotom-wash", "platinum") and controller._stream_args is stream

    controller.cycle_form()  # el atajo de forma es solo del rival
    controller.search_card.form_step.emit(479, 1)  # ▶ de la ficha buscada
    qapp.processEvents()
    assert _card_names(controller, "species-name", True) not in (["Rotom Lavado"], [])
    assert _card_names(controller, "species-name") == ["Stufful"]

    controller._show_battle((25, None, None), "platinum", None)  # llega otro rival
    controller._end_battle()  # y termina el combate
    controller.hide_overlay()
    assert not controller.overlay.isVisible() and controller.search_card.isVisible()
    controller.search_card.close_by_user()
    assert not controller.search_card.isVisible()


def test_ficha_buscada_recuerda_su_posicion(qapp, controller, tmp_path):
    from battlelens.core.config import AppState

    controller.search_card.moved.emit(30, 40)  # como al soltarla tras arrastrarla
    state = AppState.load(tmp_path / "state.json")
    assert state.search_card_pos == [30, 40] and state.overlay_pos is None


def test_tabla_de_tipos_con_el_juego_y_los_tipos_de_la_ficha(qapp, controller):
    from battlelens.core.profiles import Profile, Region

    controller.profiles.save(Profile("Rojo", Region(0.6, 0.05, 0.2, 0.05), game="red-blue"))
    controller.toggle_type_chart()  # como Ctrl+Alt+T
    chart = controller.type_chart
    assert chart.isVisible() and chart.generation == 1 and len(chart.types) == 15 and not chart.highlight

    controller._show_battle((94, None, None), "red-blue", None)  # Gengar en Gen 1: Fantasma/Veneno
    assert chart.highlight == {"ghost", "poison"} and not chart.highlight_rows
    controller._show_battle((94, 74, 6), "red-blue", None)  # dobles con Geodude y tu Charizard
    assert chart.highlight == {"ghost", "poison", "rock", "ground"}
    assert chart.highlight_rows == {"fire", "flying"}  # tus tipos: filas (atacas)
    chart.grab()  # pinta filas, columnas, cruces y leyenda
    controller.hide_overlay()
    assert not chart.highlight and not chart.highlight_rows
    controller.toggle_type_chart()
    assert not chart.isVisible()


def test_tabla_de_tipos_recuerda_posicion_y_tamano(qapp, controller, tmp_path):
    from PyQt6.QtCore import QPoint

    from battlelens.core.config import AppState

    controller.toggle_type_chart()
    chart = controller.type_chart
    chart.saved_pos = QPoint(40, 50)
    chart.set_scale(1.3)
    chart.changed.emit()  # como al soltar el tirador
    state = AppState.load(tmp_path / "state.json")
    assert state.type_chart_pos == [40, 50] and state.type_chart_scale == 1.3
    controller.toggle_type_chart()
    natures = controller.nature_chart
    natures.saved_pos = QPoint(60, 70)
    natures.set_scale(0.8)
    natures.changed.emit()
    state = AppState.load(tmp_path / "state.json")
    assert state.nature_chart_pos == [60, 70] and state.nature_chart_scale == 0.8
    assert state.type_chart_scale == 1.3  # no pisa la de tipos


# ---- editar perfiles existentes (edit-existing-profiles) ----------------------------------------

def test_atajo_de_calibrar_con_y_sin_perfil(controller, monkeypatch):
    from battlelens import app as app_module
    from battlelens.core.profiles import Profile, Region
    from battlelens.platform.windows import WindowInfo

    calls = []
    monkeypatch.setattr(controller, "calibrate_new", lambda: calls.append("new"))
    monkeypatch.setattr(controller, "calibrate_region", lambda role: calls.append(role))
    controller.calibrate()  # sin perfiles: crea uno sin preguntar
    assert calls == ["new"]

    controller.profiles.save(Profile("Espada", Region(0.6, 0.05, 0.2, 0.05), own_region=Region(0, 0.8, 0.2, 0.05)))
    controller.target = WindowInfo(1, "Emu", "emu.exe", 0)
    asked = []

    def fake_ask(name, regions, allow_new):
        asked.append((name, [(r, present) for r, _label, present in regions], allow_new))
        return answers.pop(0)

    monkeypatch.setattr(app_module, "ask_calibration_target", fake_ask)
    answers = ["own", "new", None]
    controller.calibrate()
    controller.calibrate()
    controller.calibrate()  # cancelado
    assert calls == ["new", "own", "new"]
    assert asked[0] == ("Espada", [("rival", True), ("rival_doubles", False), ("rival2", False), ("own", True),
                                      ("moves", False)], True)
    assert not controller._modal_open


def test_renombrar_perfil(controller):
    from battlelens.core.profiles import Profile, Region

    profile = Profile("Pokémon Espada", Region(0.6, 0.05, 0.2, 0.05), game="sword-shield")
    controller.profiles.save(profile)
    controller.rename_profile("  Espada (Eden)  ")
    renamed = controller.profiles.active
    assert renamed.name == "Espada (Eden)" and renamed.id == profile.id and renamed.region == profile.region
    assert len(controller.profiles.profiles) == 1
    controller.rename_profile("   ")  # vacío: no cambia
    assert controller.profiles.active.name == "Espada (Eden)"


def test_aplicar_un_preset_al_perfil_activo(controller, monkeypatch):
    import numpy as np

    from battlelens import app as app_module
    from battlelens.core.presets import preset_for
    from battlelens.core.profiles import Profile, Region
    from battlelens.vision.viewport import Viewport

    old_area = Region(0.0, 0.0, 1.0, 1.0)
    rival2 = Region(0.1, 0.1, 0.2, 0.05)
    doubles = Region(0.1, 0.2, 0.2, 0.05)
    profile = Profile("Mi Esmeralda", Region(0.5, 0.5, 0.1, 0.1), game="emerald", rival2_region=rival2,
                      rival_doubles_region=doubles, game_area=old_area)
    controller.profiles.save(profile)

    class FakeWizard:
        def __init__(self, image, games, proposed, read_fn):
            assert proposed == "emerald"  # propone el juego del perfil
            self.action, self.game_id = "save", "emerald"
            self.preset, self.viewport = preset_for("emerald"), Viewport(160, 40, 960, 640)

        def exec(self):
            return True

    monkeypatch.setattr(app_module, "PresetWizard", FakeWizard)
    controller.tray.notify = lambda msg, warning=False: None
    controller._apply_preset_with(profile, np.zeros((720, 1280, 3), dtype=np.uint8))
    updated = controller.profiles.active
    assert len(controller.profiles.profiles) == 1  # no se crea otro perfil
    assert (updated.id, updated.name, updated.game) == (profile.id, "Mi Esmeralda", "emerald")
    assert updated.region != profile.region and updated.own_region is not None and updated.moves_region is not None
    new_area = Region.from_pixels(160, 40, 960, 640, 1280, 720)
    assert updated.game_area == new_area and updated.rival2_region == rival2.remap(old_area, new_area)
    assert updated.rival_doubles_region == doubles.remap(old_area, new_area)


def test_preset_a_mano_recalibra_sin_crear_perfil(controller, monkeypatch):
    import numpy as np

    from battlelens import app as app_module
    from battlelens.core.profiles import Profile, Region

    profile = Profile("Mi Esmeralda", Region(0.5, 0.5, 0.1, 0.1), game="emerald")
    controller.profiles.save(profile)

    class FakeWizard:
        def __init__(self, *args):
            self.action = "manual"

        def exec(self):
            return True

    asked, recalibrated = [], []
    monkeypatch.setattr(app_module, "PresetWizard", FakeWizard)
    monkeypatch.setattr(app_module, "ask_calibration_target",
                        lambda name, regions, allow_new: asked.append(allow_new) or "rival")
    monkeypatch.setattr(controller, "calibrate_region", recalibrated.append)
    controller._apply_preset_with(profile, np.zeros((720, 1280, 3), dtype=np.uint8))
    assert asked == [False] and recalibrated == ["rival"] and len(controller.profiles.profiles) == 1


def test_bandeja_modificar_o_crear_perfil(controller, monkeypatch):
    calls = []
    monkeypatch.setattr(controller, "calibrate", lambda: calls.append("calibrate"))
    controller.tray.calibrate_requested.disconnect()
    controller.tray.calibrate_requested.connect(controller.calibrate)
    assert "Ctrl+Alt+Shift+F21" in controller.tray._calibrate_action.text()  # pista del atajo de calibrar
    controller.tray._calibrate_action.trigger()
    assert calls == ["calibrate"]


def test_iconos_de_tipo_desde_ajustes(qapp, controller, tmp_path):
    """Activar la opción descarga los que faltan; con los 18 se dibujan iconos; desactivarla vuelve a etiquetas."""
    from dataclasses import replace

    from test_type_icons import fill_cache

    controller.tray.notify = lambda msg, warning=False: None
    started = []
    controller.type_icons.ensure = lambda: started.append(True)  # sin red
    assert controller.type_icons.directory == tmp_path / "type-icons"
    assert controller.overlay.type_icons is None
    controller.apply_config(replace(controller.config, type_icons=True))
    assert started and controller.overlay.type_icons is None  # aún no están todos: etiquetas
    fill_cache(controller.type_icons.directory, controller.pokedex.type_numbers.values())
    controller.type_icons.finished.emit()
    assert controller.overlay.type_icons is controller.type_icons and len(controller.type_chart.icons) == 18
    controller.apply_config(replace(controller.config, type_icons=False))
    assert controller.overlay.type_icons is None and controller.type_chart.icons == {}
    assert (controller.type_icons.directory / "10.png").exists()  # la caché no se borra


def test_buscador_del_panel(qapp, controller, monkeypatch):
    from battlelens import app

    monkeypatch.setattr(app, "SearchDialog", lambda *a: pytest.fail("en modo panel no se abre el diálogo"))
    controller._set_display("panel")
    try:
        controller.search_pokemon()  # el atajo enfoca el buscador del panel
        field = controller.search_field
        field.edit.setText("Clefairy")
        field.edit.returnPressed.emit()
        qapp.processEvents()
        assert controller.search_card.isVisible() and not controller.search_card.isWindow()
        assert _card_names(controller, "species-name", True) == ["Clefairy"] and field.edit.text() == ""
        assert not controller.overlay.isVisible()  # la del rival no aparece
    finally:
        controller._set_display("overlay")
    assert controller.search_card.isWindow()
