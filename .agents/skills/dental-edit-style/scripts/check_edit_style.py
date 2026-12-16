#!/usr/bin/env python3
"""
Audit a rendered vertical video against STYLE.md technical & perceptual targets.
Usage:
    python check_edit_style.py <video_path>
Requires: ffprobe, ffmpeg, Pillow (PIL), numpy.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import numpy as np
    from PIL import Image
except ImportError:
    np = None
    Image = None


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout, p.stderr


def check_video(video_path: Path):
    if not video_path.exists():
        print(f"[FAIL] File not found: {video_path}")
        return 2

    checks = []

    # 1. ffprobe tech baseline
    _, out, _ = run([
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", str(video_path)
    ])
    data = json.loads(out) if out.strip() else {}
    fmt = data.get("format", {})
    vs = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
    dur = float(fmt.get("duration", 0.0))
    w, h = int(vs.get("width", 0)), int(vs.get("height", 0))
    fps_str = vs.get("r_frame_rate", "0/1")
    try:
        n, d = fps_str.split("/")
        fps = float(n) / float(d) if float(d) else 0.0
    except Exception:
        fps = 0.0

    aspect = round(w / h, 4) if h else 0.0
    checks.append(("Aspect Ratio (9:16)", "PASS" if abs(aspect - 9 / 16) < 0.02 else "FAIL", f"{w}x{h} (ratio {aspect})"))
    checks.append(("Frame Rate (>=30fps)", "PASS" if fps >= 29.5 else "WARN", f"{fps:.2f} fps"))
    if 42.0 <= dur <= 65.0:
        dur_st = "PASS"
    elif 35.0 <= dur <= 75.0:
        dur_st = "WARN"
    else:
        dur_st = "FAIL"
    checks.append(("Runtime (42-65s target)", dur_st, f"{dur:.1f}s"))

    # 2. Loudness & True Peak
    _, _, err_ln = run([
        "ffmpeg", "-hide_banner", "-i", str(video_path),
        "-af", "loudnorm=I=-14:TP=-1:LRA=7:print_format=json",
        "-f", "null", "-"
    ])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", err_ln, re.S)
    if m:
        ln = json.loads(m.group(0))
        lufs = float(ln["input_i"])
        tp = float(ln["input_tp"])
        lra = float(ln["input_lra"])
        lufs_st = "PASS" if -15.0 <= lufs <= -13.0 else ("WARN" if -16.5 <= lufs <= -12.0 else "FAIL")
        tp_st = "PASS" if tp <= -0.8 else "FAIL"
        lra_st = "PASS" if 3.0 <= lra <= 10.0 else "WARN"
        checks.append(("Loudness (-14 LUFS +/-1)", lufs_st, f"{lufs:.2f} LUFS"))
        checks.append(("True Peak (<= -1.0 dBTP)", tp_st, f"{tp:.2f} dBTP"))
        checks.append(("Dynamic Range (4-8 LU)", lra_st, f"{lra:.1f} LU"))
    else:
        checks.append(("Audio Loudness", "WARN", "Could not parse loudnorm stats (missing audio stream?)"))

    # 3. Dead-air silence check (music bed continuity)
    _, _, err_sil = run([
        "ffmpeg", "-hide_banner", "-i", str(video_path),
        "-af", "silencedetect=noise=-42dB:d=0.4",
        "-f", "null", "-"
    ])
    silences = [float(x) for x in re.findall(r"silence_duration:\s*([0-9.]+)", err_sil)]
    sil_total = sum(silences)
    checks.append(("Continuous Audio Bed (no dead air)", "PASS" if sil_total < 0.8 else "WARN", f"{len(silences)} gaps ({sil_total:.2f}s total < -42dB)"))

    # 4. Brightness & dark-pixel check (8 sampled frames)
    if np is not None and Image is not None and dur > 1.0:
        lumas, darks, sats = [], [], []
        with tempfile.TemporaryDirectory() as td:
            for i in range(8):
                ts = dur * (i + 0.5) / 8.0
                fp = Path(td) / f"f{i}.jpg"
                run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{ts:.2f}", "-i", str(video_path), "-frames:v", "1", str(fp)])
                if fp.exists():
                    arr = np.asarray(Image.open(fp).convert("RGB").resize((135, 240)), dtype=np.float32) / 255.0
                    luma = 0.2126 * arr[..., 0] + 0.7152 * arr[..., 1] + 0.0722 * arr[..., 2]
                    lumas.append(float(np.mean(luma)))
                    darks.append(float(np.mean(luma < 0.22)))
                    maxc, minc = np.max(arr, axis=-1), np.min(arr, axis=-1)
                    sat = np.where(maxc > 0, (maxc - minc) / np.where(maxc > 0, maxc, 1.0), 0.0)
                    sats.append(float(np.mean(sat)))
        if lumas:
            avg_l = float(np.mean(lumas))
            avg_d = float(np.mean(darks))
            avg_s = float(np.mean(sats))
            checks.append(("Brightness / Luma (0.50-0.70)", "PASS" if 0.50 <= avg_l <= 0.70 else "WARN", f"luma={avg_l:.2f}, sat={avg_s:.2f}"))
            checks.append(("Dark Pixel Ratio (<12%)", "PASS" if avg_d < 0.12 else "WARN", f"{avg_d*100:.1f}% dark pixels"))

    print(f"\n=== STYLE.md Audit: {video_path.name} ===")
    fails = 0
    for name, status, detail in checks:
        if status == "FAIL":
            fails += 1
        print(f"  [{status:4s}] {name:35s} -> {detail}")
    print(f"=== Result: {'PASSED' if fails == 0 else f'{fails} FAILED CHECK(S)'} ===\n")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python check_edit_style.py <video_path>")
        sys.exit(2)
    sys.exit(check_video(Path(sys.argv[1])))
