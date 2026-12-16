"""Prepare laugh clips for the mix: mono 24 kHz WAV, leading silence trimmed, capped length, fade out.

Usage: python3 feed/prep_laughs.py <out_dir> <clip> [clip ...]
Prefix an output name with "rare-" (by passing a source file whose name starts with "rare-") to make the
renderer pick it less often. Uses ffmpeg to decode any format.
"""
import os, subprocess, sys, tempfile
import numpy as np, soundfile as sf

SR, MAX_SEC, FADE = 24000, 3.2, 0.6
out_dir = sys.argv[1]; os.makedirs(out_dir, exist_ok=True)
for src in sys.argv[2:]:
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(SR), tmp], check=True)
    a, _ = sf.read(tmp, dtype="float32"); os.remove(tmp)
    loud = np.where(np.abs(a) > 0.02 * np.abs(a).max())[0]
    a = a[max(loud[0] - int(0.02 * SR), 0): loud[-1] + int(0.2 * SR)]
    if len(a) > MAX_SEC * SR:
        a = a[: int(MAX_SEC * SR)]
    f = min(int(FADE * SR), len(a) // 3)
    a[-f:] *= np.linspace(1, 0, f)
    a[: int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))
    a *= 0.9 / np.abs(a).max()
    name = os.path.splitext(os.path.basename(src))[0].replace(" ", "_") + ".wav"
    sf.write(os.path.join(out_dir, name), a, SR)
    print(f"{name}: {len(a) / SR:.1f}s")
