# Main Agar Kahoon — 3D Pearl-Rose Moon & Stardust Ring (189 Languages)

> *"Kisi zabaan mein bhi woh lafz hi nahi..."* — **23,733 phrases of admiration across 189 languages** wrapped onto a procedural **3D Pearl-Silver Full Moon** surrounded by a tilted **2,800-particle stardust ring** in Three.js & Python.

![Python](https://img.shields.io/badge/Python-3.15-3776AB?style=flat-square&logo=python&logoColor=white)
![Three.js](https://img.shields.io/badge/Three.js-WebGL-000000?style=flat-square&logo=threedotjs&logoColor=white)
![GLSL](https://img.shields.io/badge/GLSL-Lunar%20Shader-F8BBD0?style=flat-square)
[![Instagram](https://img.shields.io/badge/Instagram-%40shubham.devlog-E4405F?style=flat-square&logo=instagram&logoColor=white)](https://www.instagram.com/shubham.devlog/)

---

## Highlights

- **189 Languages · 23,733 Phrases:** Localized admiration phrases in [moon_data.py](./moon_data.py) and [admiration.json](./admiration.json), featuring Hindi (`तुम बेहद खूबसूरत हो`), Marathi (`तू खूप सुंदर आहेस`), Punjabi (`ਤੂੰ ਬਹੁਤ ਸੋਹਣੀ ਏਂ`), Urdu (`تم بے حد خوبصورت ہو`), Bengali (`তুমি ভীষণ সুন্দর`), Gujarati, Telugu, Kannada, Tamil, and 180+ global languages.
- **Zero-Tofu HarfBuzz Calligraphy Atlases:** Generated via `pygame-ce` HarfBuzz shaping in [build_atlases.py](./build_atlases.py) (`cache/moon_world_2048.png` & `cache/moon_india_2048.png`).
- **Procedural 3D Moon & 2,800-Star Ring:** Custom GLSL FBM lunar maria shading, champagne-rose Fresnel halo, and tilted orbiting stardust ring in [web/reel_capture.js](./web/reel_capture.js).

---

## Quick Start

```bash
git clone https://github.com/shubham-bramhane/main_agar_kahoon_moon.git
cd main_agar_kahoon_moon
pip install pygame-ce numpy pillow
```

### Rebuild Atlases (Optional — pre-built PNGs included)

```bash
python build_atlases.py
```

### Render 2K Check Frames or Export 18s 2K 60 FPS Video

```bash
python export_reel.py --mode check --check-dir ./check_frames
python export_reel.py --mode export --out main_agar_kahoon_moon_2k.mp4
```

---

## Project Files

| File / Folder | Purpose |
| --- | --- |
| `moon_data.py` / `admiration.json` | 189-language admiration dataset (`23,733` phrases) |
| `build_atlases.py` | HarfBuzz zero-tofu global & India calligraphy atlas generator |
| `web/reel_capture.html` & `web/reel_capture.js` | Three.js 3D Pearl Moon, GLSL lunar shader, stardust ring & split-screen UI |
| `export_reel.py` | Deterministic Headless Chrome + FFmpeg 2K 60 FPS exporter |
| `cache/*.png` | Pre-rendered global & India moon calligraphy atlases |
| `17_main_agar_kahoon_moon_cover.png` | Grid-safe 2K Instagram Reel cover |

---

## Connect

Built by **Shubham Bramhane** — follow **[@shubham.devlog](https://www.instagram.com/shubham.devlog/)** on Instagram and **[@shubham.devlog](https://www.youtube.com/@shubham.devlog)** on YouTube for more Python, Three.js & creative coding reels.
