"""Ciclo de reconocimiento: captura → recorte → preprocesado → OCR → coincidencia."""

from __future__ import annotations

import json
import logging
import threading
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Callable

import numpy as np
from PIL import Image

from .core.learnsets import Move
from .core.matcher import MatchResult, NameMatcher
from .core.moves import MAX_MOVES, MIN_MOVES, MoveMatcher
from .core.normalize import extract_level
from .core.pokedex import Pokedex, Species
from .core.presets import game_screen
from .core.profiles import Profile, Region
from .vision.viewport import find_viewport
from .vision.pixel_level import read_pixel_level
from .vision.preprocess import crop_region, fingerprint, level_variants, moves_variants, preprocess_variants

log = logging.getLogger(__name__)

CaptureFn = Callable[[int], np.ndarray]
OcrFn = Callable[[np.ndarray, tuple[str, ...]], "OcrLike"]


class OcrLike:  # protocolo mínimo de platform.ocr.OcrOutput
    text: str


@dataclass(frozen=True)
class RecognitionResult:
    match: MatchResult
    species: Species | None
    timings_ms: dict[str, float] = field(default_factory=dict)
    fingerprint: np.ndarray | None = None  # huella combinada de las regiones (detección automática)
    rival2: MatchResult | None = None  # 2.º rival (combates dobles), si el perfil tiene esa región
    own: MatchResult | None = None  # tu Pokémon, si el perfil tiene esa región
    levels: tuple[int | None, int | None, int | None] = (None, None, None)  # (rival, rival2, own)
    moves: tuple[Move, ...] = ()  # movimientos leídos en el menú de ataques, si es una lectura válida

    @property
    def recognized(self) -> bool:
        return self.species is not None

    @property
    def any_rival(self) -> bool:
        return self.species is not None or (self.rival2 is not None and self.rival2.recognized)

    @property
    def key(self) -> tuple[int | None, int | None, int | None]:
        """Combinación (rival, 2.º rival, tu Pokémon) para la detección automática."""
        return (
            self.match.species_id,
            self.rival2.species_id if self.rival2 else None,
            self.own.species_id if self.own else None,
        )


@dataclass(frozen=True)
class CropReading:
    match: MatchResult
    image: np.ndarray
    readings: tuple[str, ...]
    pixel_level: int | None = None  # nivel de los dígitos reconocidos por su forma (fuente de GBA)

    @property
    def level(self) -> int | None:
        """Nivel leído en cualquiera de las lecturas, empezando por la de mejor coincidencia (level-reading)."""
        return extract_level([self.match.raw_text, *self.readings], self.pixel_level)


def read_crop(crop: np.ndarray, ocr_fn: OcrFn, matcher: NameMatcher, languages: tuple[str, ...]) -> CropReading:
    """Pasa cada variante preprocesada por el OCR y conserva la de mayor puntuación.

    Se detiene en cuanto una variante alcanza 100 y se ha leído el nivel. Si el nivel no aparece,
    prueba el resto de variantes y la mitad derecha ampliada (improve-level-reading D2-D3).
    """
    variants = preprocess_variants(crop)
    best: MatchResult | None = None
    best_image = variants[0]
    readings: list[str] = []
    pending = list(variants)
    while pending:
        image = pending.pop(0)
        text = ocr_fn(image, languages).text
        readings.append(text)
        match = matcher.match(text, languages)
        if best is None or match.score > best.score or (not best.raw_text.strip() and text.strip()):
            best, best_image = match, image
        if match.score >= 100:
            break
    pixel_level = read_pixel_level(crop)
    if best is not None and best.score >= 100 and extract_level([best.raw_text, *readings], pixel_level) is None:
        extra = [*(v for v in pending if v.ndim == 2 and not _is_binary(v)), *(v for v in pending if _is_binary(v))]
        for image in extra:  # en GBA el nivel puede salir solo en las últimas binarizadas
            readings.append(ocr_fn(image, languages).text)
            if extract_level(readings[-1:]) is not None:
                break
        else:
            readings += [ocr_fn(image, languages).text for image in level_variants(crop)]
    return CropReading(best, best_image, tuple(readings), pixel_level)


def _is_binary(image: np.ndarray) -> bool:
    return image.ndim == 2 and bool(np.isin(image, (0, 255)).all())


def read_moves(crop: np.ndarray, ocr_fn: OcrFn, matcher: MoveMatcher, languages: tuple[str, ...]) -> tuple[Move, ...]:
    """Movimientos del menú de ataques (spec own-moves): se combinan los de todas las variantes, primero
    los que aparecen en más, hasta 4, en orden de aparición; vacío si son menos de 2."""
    seen: dict[str, tuple[int, int, Move]] = {}  # identificador → (veces, orden de aparición, movimiento)
    for image in moves_variants(crop):
        for move in matcher.match(ocr_fn(image, languages).text):
            count, order, _ = seen.get(move.identifier, (0, len(seen), move))
            seen[move.identifier] = (count + 1, order, move)
        if len(seen) >= MAX_MOVES and all(count > 1 for count, _, _ in seen.values()):
            break
    best = sorted(seen.values(), key=lambda v: (-v[0], v[1]))[:MAX_MOVES]
    moves = tuple(move for _, _, move in sorted(best, key=lambda v: v[1]))
    return moves if len(moves) >= MIN_MOVES else ()


class GameAreaTracker:
    """Dónde está la imagen del juego en cada tamaño de ventana (anchor-regions-to-game).

    Las regiones de un perfil se miden con la imagen del juego en un sitio (`Profile.game_area`); si la
    ventana del emulador cambia (pantalla completa, maximizada, barras de menús), la imagen se mueve y las
    regiones se llevan a su nuevo sitio. Se busca solo cuando cambia el tamaño de la captura; mientras no
    se encuentra con fiabilidad (pantalla en negro, transiciones), se reintenta en la siguiente.
    """

    def __init__(self) -> None:
        self._found: dict[tuple, Region] = {}
        self._lock = threading.Lock()

    def area(self, frame: np.ndarray, game_id: str | None) -> Region | None:
        screen = game_screen(game_id)
        if screen is None:
            return None
        h, w = frame.shape[:2]
        key = (w, h, game_id)
        with self._lock:
            if key in self._found:
                return self._found[key]
        viewport = find_viewport(frame, *screen)
        if not viewport.reliable or viewport.width <= 0 or viewport.height <= 0:
            return None
        area = Region.from_pixels(viewport.x, viewport.y, viewport.width, viewport.height, w, h)
        with self._lock:
            self._found[key] = area
        return area

    def place(self, profile: Profile, frame: np.ndarray) -> Profile:
        """El perfil con las regiones en la imagen del juego de esta captura (igual si no se puede)."""
        if profile.game_area is None:
            return profile
        area = self.area(frame, profile.game)
        if area is None:
            if profile.game_area is not None:
                log.debug("Imagen del juego no localizada (%sx%s): regiones sin mover", *frame.shape[1::-1])
            return profile
        return profile.placed(area)

    def reset(self) -> None:
        with self._lock:
            self._found.clear()


def crop_regions(frame: np.ndarray, profile: Profile) -> dict[str, np.ndarray]:
    """Recorta de una misma captura cada región configurada (rival, rival2, rival_doubles, own)."""
    return {role: crop_region(frame, region) for role, region in profile.regions().items()}


def combined_fingerprint(crops: dict[str, np.ndarray]) -> np.ndarray:
    """Huellas de todas las regiones concatenadas en horizontal (design.md D3)."""
    return np.hstack([fingerprint(c) for c in crops.values()])


def read_regions(
    crops: dict[str, np.ndarray], ocr_fn: OcrFn, matcher: NameMatcher, languages: tuple[str, ...]
) -> dict[str, CropReading]:
    """Lee cada recorte. Con `rival_doubles`, el rival sale de ese recorte si `rival2` reconoce especie
    (combate doble) y del de `rival` si no; el resultado no trae `rival_doubles` (add-doubles-rival-region D2)."""
    crops = dict(crops)
    doubles = crops.pop("rival_doubles", None)
    if doubles is None or "rival2" not in crops:
        return {role: read_crop(crop, ocr_fn, matcher, languages) for role, crop in crops.items()}
    rival2 = read_crop(crops["rival2"], ocr_fn, matcher, languages)
    source = doubles if rival2.match.recognized else crops["rival"]
    readings = {"rival": read_crop(source, ocr_fn, matcher, languages), "rival2": rival2}
    readings.update({role: read_crop(crop, ocr_fn, matcher, languages)
                     for role, crop in crops.items() if role not in readings})
    return readings


def rival_crop(crops: dict[str, np.ndarray], readings: dict[str, CropReading]) -> np.ndarray:
    """El recorte del que salió la lectura del rival (para el volcado de depuración)."""
    doubles = "rival_doubles" in crops and "rival2" in readings and readings["rival2"].match.recognized
    return crops["rival_doubles" if doubles else "rival"]


def levels_of(readings: dict[str, CropReading]) -> tuple[int | None, int | None, int | None]:
    return tuple(readings[r].level if r in readings else None for r in ("rival", "rival2", "own"))  # type: ignore[return-value]


MISREAD_MIN_SCORE = 50.0  # por debajo, el texto es ruido del OCR y solo llenaría el registro
MISREAD_MAX = 300  # tope por sesión: fuera del combate la región puede leer textos distintos sin parar


def log_misreads(readings: dict[str, CropReading], seen: set) -> None:
    """Apunta, una vez por sesión, los textos sin reconocer y los Pokémon sin nivel (log-unrecognized-readings)."""
    for role, reading in readings.items():
        if len(seen) >= MISREAD_MAX:
            return
        match, text = reading.match, reading.match.raw_text.strip()
        if match.recognized:
            if reading.level is None and (role, match.species_id) not in seen:
                seen.add((role, match.species_id))
                log.info("Sin nivel en %s: %s, lecturas=%r", role, match.matched_name, list(reading.readings))
        elif text and match.score >= MISREAD_MIN_SCORE and (role, text) not in seen:
            seen.add((role, text))
            log.info("Sin reconocer en %s: OCR=%r (más parecido: %s, %.0f), lecturas=%r",
                     role, text, match.matched_name, match.score, list(reading.readings))


class RecognitionPipeline:
    def __init__(
        self,
        pokedex: Pokedex,
        matcher: NameMatcher,
        capture_fn: CaptureFn,
        ocr_fn: OcrFn,
        debug_dir: Path | None = None,
        move_matcher: MoveMatcher | None = None,
    ) -> None:
        self.pokedex = pokedex
        self.matcher = matcher
        self.capture_fn = capture_fn
        self.ocr_fn = ocr_fn
        self.debug_dir = debug_dir
        self.move_matcher = move_matcher
        self.game_area = GameAreaTracker()

    def run(self, hwnd: int, profile: Profile) -> RecognitionResult:
        """Lanza CaptureError u OcrLanguageError si no se puede completar el ciclo."""
        timings: dict[str, float] = {}
        t0 = time.perf_counter()

        def lap(name: str) -> None:
            nonlocal t0
            now = time.perf_counter()
            timings[name] = round((now - t0) * 1000, 1)
            t0 = now

        frame = self.capture_fn(hwnd)
        lap("captura")
        profile = self.game_area.place(profile, frame)
        crops = crop_regions(frame, profile)
        lap("recorte")
        readings_by_role = read_regions(crops, self.ocr_fn, self.matcher, profile.ocr_languages)
        reading = readings_by_role["rival"]
        crop = rival_crop(crops, readings_by_role)
        best, best_image, readings = reading.match, reading.image, list(reading.readings)
        rival2 = readings_by_role["rival2"].match if "rival2" in readings_by_role else None
        own = readings_by_role["own"].match if "own" in readings_by_role else None
        levels = levels_of(readings_by_role)
        moves: tuple[Move, ...] = ()
        if profile.moves_region is not None and self.move_matcher is not None:
            moves = read_moves(crop_region(frame, profile.moves_region), self.ocr_fn, self.move_matcher,
                               profile.ocr_languages)
        lap("ocr")
        timings["total"] = round(sum(timings.values()), 1)

        species = self.pokedex.get_species(best.species_id) if best.species_id is not None else None
        log.info(
            "OCR=%r → %s (%.0f) en %s ms [%d variantes]",
            best.raw_text,
            species.identifier if species else "no reconocido",
            best.score,
            timings,
            len(readings),
        )
        if self.debug_dir is not None:
            self._dump(crop, best_image, profile, best, timings, readings)
        return RecognitionResult(best, species, timings, combined_fingerprint(crops), rival2, own, levels, moves)

    def _dump(self, crop, processed, profile, match: MatchResult, timings, readings: list[str]) -> None:
        try:
            self.debug_dir.mkdir(parents=True, exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
            _write_png(self.debug_dir / f"{stamp}-recorte.png", crop)
            _write_png(self.debug_dir / f"{stamp}-preprocesado.png", processed)
            (self.debug_dir / f"{stamp}.json").write_text(
                json.dumps(
                    {
                        "perfil": profile.name,
                        "ocr": match.raw_text,
                        "candidato": match.matched_name,
                        "especie": match.species_id,
                        "puntuacion": match.score,
                        "tiempos_ms": timings,
                        "lecturas": readings,
                    },
                    ensure_ascii=False,
                    indent=2,
                ),
                encoding="utf-8",
            )
        except OSError as exc:
            log.warning("No se pudo guardar el volcado de depuración: %s", exc)


def _write_png(path: Path, image: np.ndarray) -> None:
    Image.fromarray(image).save(path, format="PNG")
