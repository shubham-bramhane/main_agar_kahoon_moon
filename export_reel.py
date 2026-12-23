"""Deterministic 2K @ 60 FPS Exporter for Main Agar Kahoon 3D Pearl Moon via Headless Chrome + FFmpeg."""

from __future__ import annotations

import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import threading
import time
from urllib.parse import parse_qs, urlparse

PROJECT_ROOT = Path(__file__).resolve().parent
CHROME_BIN = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")


def _find_ffmpeg() -> str:
    env_ff = shutil.which("ffmpeg")
    if env_ff:
        return env_ff
    fallback = Path(
        r"D:\python\cosmic_morph_3d\.venv\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
    )
    if fallback.exists():
        return str(fallback)
    raise RuntimeError("FFmpeg executable not found.")


def _pick_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def run_capture(mode: str, check_dir: Path | None = None, out_mp4: Path | None = None) -> None:
    done_event = threading.Event()
    fatal_errors: list[str] = []
    frame_lock = threading.Lock()
    ff_proc: subprocess.Popen | None = None
    ff_stderr_chunks: list[bytes] = []
    t_start = time.perf_counter()
    frames_written = 0

    if mode == "export":
        assert out_mp4 is not None
        out_mp4.parent.mkdir(parents=True, exist_ok=True)
        cmd = [
            _find_ffmpeg(),
            "-y",
            "-hide_banner",
            "-loglevel",
            "warning",
            "-f",
            "image2pipe",
            "-vcodec",
            "mjpeg",
            "-r",
            "60",
            "-i",
            "-",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "17",
            "-profile:v",
            "high",
            "-level:v",
            "4.2",
            "-pix_fmt",
            "yuv420p",
            "-color_range",
            "tv",
            "-colorspace",
            "bt709",
            "-color_primaries",
            "bt709",
            "-color_trc",
            "bt709",
            "-movflags",
            "+faststart",
            str(out_mp4),
        ]
        ff_proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)

        def _drain() -> None:
            assert ff_proc is not None and ff_proc.stderr is not None
            while True:
                c = ff_proc.stderr.read(4096)
                if not c:
                    break
                ff_stderr_chunks.append(c)

        threading.Thread(target=_drain, daemon=True).start()
    elif check_dir is not None:
        check_dir.mkdir(parents=True, exist_ok=True)

    class Handler(SimpleHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(PROJECT_ROOT), **kwargs)

        def log_message(self, format: str, *args) -> None:
            return

        def _ok(self) -> None:
            self.send_response(200)
            self.send_header("Content-Length", "0")
            self.end_headers()

        def do_POST(self) -> None:
            nonlocal frames_written
            parsed = urlparse(self.path)
            qs = parse_qs(parsed.query)
            length = int(self.headers.get("Content-Length", "0"))
            body = self.rfile.read(length) if length > 0 else b""

            if parsed.path == "/log":
                print(f"[JS] {body.decode('utf-8', errors='replace')}", flush=True)
                self._ok()
                return
            if parsed.path == "/fatal":
                fatal_errors.append(body.decode("utf-8", errors="replace"))
                done_event.set()
                self._ok()
                return
            if parsed.path == "/check" and check_dir is not None:
                name = qs.get("name", ["frame.png"])[0]
                (check_dir / Path(name).name).write_bytes(body)
                self._ok()
                return
            if parsed.path == "/frame" and ff_proc is not None:
                with frame_lock:
                    assert ff_proc.stdin is not None
                    ff_proc.stdin.write(body)
                    frames_written += 1
                    if frames_written % 270 == 0 or frames_written == 1080:
                        print(f"[EXPORT] {frames_written}/1080 ({time.perf_counter() - t_start:.1f}s)", flush=True)
                self._ok()
                return
            if parsed.path == "/done":
                done_event.set()
                self._ok()
                return
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()

    port = _pick_free_port()
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()

    url = f"http://127.0.0.1:{port}/web/reel_capture.html?mode={mode}"
    user_data = tempfile.mkdtemp(prefix="moon_chrome_")
    chrome_proc = subprocess.Popen(
        [
            str(CHROME_BIN),
            "--headless=new",
            "--disable-gpu-sandbox",
            "--use-gl=angle",
            "--use-angle=d3d11",
            "--enable-webgl",
            "--ignore-gpu-blocklist",
            "--window-size=1440,2560",
            "--hide-scrollbars",
            f"--user-data-dir={user_data}",
            url,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    try:
        timeout = 90 if mode == "check" else 360
        if not done_event.wait(timeout=timeout):
            raise TimeoutError(f"Capture timed out after {timeout}s (frames={frames_written})")
        if fatal_errors:
            raise RuntimeError(fatal_errors[0])
    finally:
        chrome_proc.terminate()
        try:
            chrome_proc.wait(timeout=5)
        except Exception:
            chrome_proc.kill()
        server.shutdown()
        server.server_close()
        shutil.rmtree(user_data, ignore_errors=True)

    if ff_proc is not None:
        assert ff_proc.stdin is not None
        ff_proc.stdin.close()
        rc = ff_proc.wait()
        if rc != 0:
            raise RuntimeError(b"".join(ff_stderr_chunks).decode("utf-8", errors="replace"))
        assert out_mp4 is not None
        mb = out_mp4.stat().st_size / (1024 * 1024)
        print(f"DONE: {out_mp4} ({mb:.2f} MB) in {time.perf_counter() - t_start:.1f}s", flush=True)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["check", "export"], default="check")
    p.add_argument("--check-dir", default=None)
    p.add_argument("--out", default=str(PROJECT_ROOT / "main_agar_kahoon_moon_2k.mp4"))
    args = p.parse_args()
    run_capture(args.mode, check_dir=Path(args.check_dir) if args.check_dir else None, out_mp4=Path(args.out))


if __name__ == "__main__":
    main()
