"""Render an episode script (episodes/ID.md) to audio/ID.mp3 with Kokoro voices.

Usage: python3 feed/render_episode.py <repo_dir> <[folder/]episode_id> <kokoro_model_dir> [workers]
(for example: security-plus/SECPLUS-002 reads episodes/security-plus/SECPLUS-002.md and writes audio/security-plus/SECPLUS-002.mp3)
Script lines look like **NAME:** text. A line containing [chime] inserts a short transition chime.
Uses kokoro-fp32.onnx if present (about twice as fast on CPU as the int8 model), else kokoro.onnx.
Requires: pip install kokoro-onnx soundfile; ffmpeg on PATH.
"""
import os, re, subprocess, sys, tempfile
from multiprocessing import Pool
import numpy as np, soundfile as sf

VOICES = {  # name: (voice, speed)
    "DAN": ("am_santa", 0.95), "CLAIRE": ("bf_isabella", 1.0), "MAGGIE": ("af_sky", 1.02),
    "GRAHAM": ("bm_george", 0.97), "PETE": ("am_onyx", 1.0),
}
SR = 24000
_k = None


def _init(model, voices):
    global _k
    import onnxruntime as ort
    from kokoro_onnx import Kokoro
    so = ort.SessionOptions(); so.intra_op_num_threads = 1; so.inter_op_num_threads = 1
    _k = Kokoro.from_session(ort.InferenceSession(model, so, providers=["CPUExecutionProvider"]), voices)


def _say(job):
    i, who, text = job
    voice, speed = VOICES[who]
    audio, _ = _k.create(text, voice=voice, speed=speed, lang="en-gb" if voice.startswith("b") else "en-us")
    return i, audio.astype(np.float32)


def chime():
    t = np.arange(int(SR * 0.9)) / SR
    tone = 0.18 * np.exp(-t * 4.5) * (np.sin(2 * np.pi * 659 * t)
           + 0.6 * np.sin(2 * np.pi * 988 * np.clip(t - 0.18, 0, None)) * (t > 0.18))
    return tone.astype(np.float32)


if __name__ == "__main__":
    repo, ep, mdir = sys.argv[1], sys.argv[2], sys.argv[3]
    workers = int(sys.argv[4]) if len(sys.argv) > 4 else (os.cpu_count() or 1)
    model = os.path.join(mdir, "kokoro-fp32.onnx")
    if not os.path.exists(model):
        model = os.path.join(mdir, "kokoro.onnx")
    md = open(os.path.join(repo, "episodes", f"{ep}.md"), encoding="utf-8").read()
    title = re.search(r"^# (.+)$", md, re.M).group(1)
    turns = []
    for line in md.split("## Script", 1)[1].splitlines():
        line = line.strip()
        if "[chime]" in line:
            turns.append(("CHIME", None))
        elif (m := re.match(r"\*\*([A-Z]+):\*\*\s*(.+)", line)):
            turns.append((m.group(1), m.group(2).replace("*", "")))

    jobs = [(i, w, t) for i, (w, t) in enumerate(turns) if w != "CHIME"]
    jobs.sort(key=lambda j: -len(j[2]))  # longest first keeps workers evenly loaded
    rendered = {}
    with Pool(workers, initializer=_init, initargs=(model, os.path.join(mdir, "voices.bin"))) as pool:
        for n, (i, audio) in enumerate(pool.imap_unordered(_say, jobs), 1):
            rendered[i] = audio
            print(f"{n}/{len(jobs)}", flush=True)

    gap = lambda s: np.zeros(int(SR * s), dtype=np.float32)
    parts = []
    for i, (who, text) in enumerate(turns):
        if who == "CHIME":
            parts += [gap(0.5), chime(), gap(0.6)]
        else:
            parts += [rendered[i], gap(0.22 if len(text) < 60 else 0.34)]

    wav = tempfile.mktemp(suffix=".wav")
    sf.write(wav, np.concatenate(parts), SR)
    out = os.path.join(repo, "audio", f"{ep}.mp3")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5",
                    "-ar", "44100", "-codec:a", "libmp3lame", "-b:a", "64k", "-ac", "1",
                    "-metadata", f"title={title}", "-metadata", "artist=The Panel",
                    "-metadata", "album=The Panel: Cyber Study Sessions", "-metadata", "genre=Podcast", out],
                   check=True)
    os.remove(wav)
    print(f"wrote {out}")
