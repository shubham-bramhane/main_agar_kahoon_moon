"""Build HarfBuzz-shaped 189-language calligraphy atlases for the 3D Om Shanti Om Pearl Moon."""

from __future__ import annotations

import os
from pathlib import Path
import random
import sys

os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
os.environ["SDL_VIDEODRIVER"] = "dummy"

import numpy as np
from PIL import Image
import pygame

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

import moon_data as md

CACHE_DIR = BASE_DIR / "cache"

FONT_PATHS = {
    "Latn": r"C:\Windows\Fonts\georgiai.ttf",
    "Cyrl": r"C:\Windows\Fonts\segoeuii.ttf",
    "Grek": r"C:\Windows\Fonts\georgiai.ttf",
    "Deva": r"C:\Windows\Fonts\Nirmala.ttc",
    "Telu": r"C:\Windows\Fonts\Nirmala.ttc",
    "Knda": r"C:\Windows\Fonts\Nirmala.ttc",
    "Taml": r"C:\Windows\Fonts\Nirmala.ttc",
    "Mlym": r"C:\Windows\Fonts\Nirmala.ttc",
    "Beng": r"C:\Windows\Fonts\Nirmala.ttc",
    "Gujr": r"C:\Windows\Fonts\Nirmala.ttc",
    "Guru": r"C:\Windows\Fonts\Nirmala.ttc",
    "Orya": r"C:\Windows\Fonts\Nirmala.ttc",
    "Sinh": r"C:\Windows\Fonts\Nirmala.ttc",
    "Arab": r"C:\Windows\Fonts\tahoma.ttf",
    "Hebr": r"C:\Windows\Fonts\tahoma.ttf",
    "Hani": r"C:\Windows\Fonts\msyh.ttc",
    "Jpan": r"C:\Windows\Fonts\YuGothM.ttc",
    "Kore": r"C:\Windows\Fonts\malgun.ttf",
    "Thai": r"C:\Windows\Fonts\LeelawUI.ttf",
    "Laoo": r"C:\Windows\Fonts\LeelawUI.ttf",
    "Ethi": r"C:\Windows\Fonts\ebrima.ttf",
    "Tibt": r"C:\Windows\Fonts\himalaya.ttf",
    "Mymr": r"C:\Windows\Fonts\mmrtext.ttf",
    "Geor": r"C:\Windows\Fonts\sylfaen.ttf",
    "Armn": r"C:\Windows\Fonts\sylfaen.ttf",
}
FALLBACK_FONT = r"C:\Windows\Fonts\segoeui.ttf"

# Dreamy Om Shanti Om Pearl Silver + Champagne Gold + Moonlit Rose Palette
MOON_PALETTE = np.array(
    [
        [255, 245, 250],  # Pure Pearl Moonlight
        [248, 198, 220],  # Soft Cinema Rose
        [255, 228, 192],  # Champagne Gold
        [224, 212, 255],  # Moonlit Lavender
        [246, 174, 206],  # Blush Rose
        [255, 236, 216],  # Warm Starlight
    ],
    dtype=np.uint8,
)


class GlyphCache:
    def __init__(self) -> None:
        self._fonts: dict[tuple[str, int, bool], pygame.font.Font] = {}
        self._stamps: dict[tuple[int, int, int], np.ndarray | None] = {}

    def _get_font(self, script: str, size: int, rtl: bool) -> pygame.font.Font:
        key = (script, size, rtl)
        f = self._fonts.get(key)
        if f is None:
            path = FONT_PATHS.get(script, FALLBACK_FONT)
            f = pygame.font.Font(path, size)
            try:
                f.set_script(script)
            except Exception:
                pass
            if rtl:
                try:
                    f.set_direction(pygame.DIRECTION_RTL)
                except Exception:
                    pass
            self._fonts[key] = f
        return f

    def get_stamp(self, entry: dict, size: int, angle_deg: float = 0.0) -> np.ndarray | None:
        q_ang = int(round(angle_deg / 5.0) * 5)
        key = (entry["id"], size, q_ang)
        if key in self._stamps:
            return self._stamps[key]

        script = entry["script"]
        rtl = entry["rtl"]
        text = entry["txt"]

        if script == "Latn" and any(ord(ch) > 0x017F for ch in text):
            font = pygame.font.Font(r"C:\Windows\Fonts\segoeuii.ttf", size)
        else:
            font = self._get_font(script, size, rtl)

        if any(m is None for m in font.metrics(text)):
            font = pygame.font.Font(FALLBACK_FONT, size)
            if any(m is None for m in font.metrics(text)):
                self._stamps[key] = None
                return None

        surf = font.render(text, True, (255, 255, 255))
        if q_ang != 0:
            surf = pygame.transform.rotate(surf, q_ang)
        alpha = pygame.surfarray.array_alpha(surf).T.copy()
        self._stamps[key] = alpha
        return alpha


def pack_atlas(
    width: int,
    height: int,
    entries: list[dict],
    sizes: tuple[int, ...],
    cache: GlyphCache,
    seed: int,
    pad: int = 8,
    max_attempts: int = 4200,
) -> Image.Image:
    rng = random.Random(seed)
    rgb = np.zeros((height, width, 3), dtype=np.uint8)
    occ = np.zeros((height, width), dtype=np.uint8)
    weights = [e["n"] for e in entries]
    placed = 0

    for size_idx, sz in enumerate(sizes):
        attempts = max_attempts if size_idx < 2 else int(max_attempts * 1.5)
        for _ in range(attempts):
            entry = rng.choices(entries, weights=weights, k=1)[0]
            ang = rng.choice([-5, 0, 0, 0, 5])
            stamp = cache.get_stamp(entry, sz, ang)
            if stamp is None:
                continue
            sh, sw = stamp.shape
            if sw + pad * 2 >= width or sh + pad * 2 >= height:
                continue

            x = rng.randint(pad, width - sw - pad)
            y = rng.randint(pad, height - sh - pad)

            y0, y1 = max(0, y - pad // 2), min(height, y + sh + pad // 2)
            x0, x1 = max(0, x - pad // 2), min(width, x + sw + pad // 2)
            if np.any(occ[y0:y1, x0:x1]):
                continue

            col = MOON_PALETTE[rng.randrange(len(MOON_PALETTE))]
            a = (stamp.astype(np.float32) / 255.0)[:, :, None]
            roi = rgb[y : y + sh, x : x + sw].astype(np.float32)
            rgb[y : y + sh, x : x + sw] = np.clip(roi + col[None, None, :] * a, 0, 255).astype(np.uint8)
            occ[y : y + sh, x : x + sw] = np.maximum(occ[y : y + sh, x : x + sw], (stamp > 24).astype(np.uint8))
            placed += 1

    print(f"Packed {width}x{height} moon atlas: {placed} phrases placed")
    return Image.fromarray(rgb, mode="RGB")


def main() -> None:
    pygame.init()
    pygame.font.init()
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    md.export_json()
    entries = md.get_languages()
    india_entries = [e for e in entries if e["india"]]
    cache = GlyphCache()

    # 1. Global 189-language equirectangular moon wrap (2048x1024)
    world_img = pack_atlas(
        width=2048,
        height=1024,
        entries=entries,
        sizes=(36, 26, 20, 15),
        cache=cache,
        seed=20261223,
        pad=8,
        max_attempts=3400,
    )
    world_path = CACHE_DIR / "moon_world_2048.png"
    world_img.save(world_path, optimize=True)
    print(f"Saved {world_path}")

    # 2. High-DPI India Close-Up Moon Atlas (2048x2048)
    india_img = pack_atlas(
        width=2048,
        height=2048,
        entries=india_entries,
        sizes=(66, 50, 38, 28),
        cache=cache,
        seed=20261224,
        pad=12,
        max_attempts=3200,
    )
    india_path = CACHE_DIR / "moon_india_2048.png"
    india_img.save(india_path, optimize=True)
    print(f"Saved {india_path}")

    pygame.quit()


if __name__ == "__main__":
    main()
