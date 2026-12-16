"""Render an episode script to MP3: Kokoro voices, intro/outro music, topic bumpers, and laughter after Pete.

Usage: python3 feed/render_episode.py <repo_dir> <[folder/]episode_id> <kokoro_model_dir> [workers]
  e.g. security-plus/SECPLUS-002 reads episodes/security-plus/SECPLUS-002.md, writes audio/security-plus/SECPLUS-002.mp3

Script lines look like **NAME:** text. A line containing [chime] marks a topic change.
Each spoken line is cached by voice+speed+text (TTS_CACHE, default /home/claude/tts-cache), so re-mixing
after changing music or laughter costs seconds, not minutes.
Assets (WAV): feed/assets/intro.wav, outro.wav, bumper.wav (original music, in the repo), and laugh
clips in LAUGH_DIR (default /home/claude/assets/laughs; kept out of the repo for licensing). Missing assets are skipped.
Env: NO_LAUGHS=1 or NO_MUSIC=1 to leave them out.
Requires: pip install kokoro-onnx soundfile; ffmpeg on PATH. Uses kokoro-fp32.onnx if present (faster on CPU).
"""
import glob, hashlib, os, random, re, subprocess, sys, tempfile
from multiprocessing import Pool
import numpy as np, soundfile as sf

VOICES = {  # name: (voice, speed)
    "DAN": ("am_santa", 0.95), "CLAIRE": ("bf_isabella", 1.0), "MAGGIE": ("af_sky", 1.02),
    "GRAHAM": ("bm_george", 0.97), "PETE": ("am_onyx", 1.0),
}
SR = 24000
CACHE = os.environ.get("TTS_CACHE", "/home/claude/tts-cache")
LAUGH_DIR = os.environ.get("LAUGH_DIR", "/home/claude/assets/laughs")
_k = None


def key(who, text):
    v, s = VOICES[who]
    return os.path.join(CACHE, hashlib.sha1(f"{v}|{s}|{text}".encode()).hexdigest() + ".npy")


def _init(model, voices):
    global _k
    import onnxruntime as ort
    from kokoro_onnx import Kokoro
    so = ort.SessionOptions(); so.intra_op_num_threads = 1; so.inter_op_num_threads = 1
    _k = Kokoro.from_session(ort.InferenceSession(model, so, providers=["CPUExecutionProvider"]), voices)


def _say(job):
    who, text = job
    voice, speed = VOICES[who]
    audio, _ = _k.create(text, voice=voice, speed=speed, lang="en-gb" if voice.startswith("b") else "en-us")
    np.save(key(who, text), audio.astype(np.float32))
    return who


def load(path):
    if not os.path.exists(path):
        return None
    a, sr = sf.read(path, dtype="float32", always_2d=True)
    a = a.mean(axis=1)
    if sr != SR:
        a = np.interp(np.linspace(0, len(a), int(len(a) * SR / sr), endpoint=False),
                      np.arange(len(a)), a).astype(np.float32)
    return a


def rms(a):
    return float(np.sqrt(np.mean(a ** 2))) if a is not None and len(a) else 0.0


def chime():
    t = np.arange(int(SR * 0.9)) / SR
    return (0.18 * np.exp(-t * 4.5) * (np.sin(2 * np.pi * 659 * t)
            + 0.6 * np.sin(2 * np.pi * 988 * np.clip(t - 0.18, 0, None)) * (t > 0.18))).astype(np.float32)


if __name__ == "__main__":
    repo, ep, mdir = sys.argv[1], sys.argv[2], sys.argv[3]
    workers = int(sys.argv[4]) if len(sys.argv) > 4 else (os.cpu_count() or 1)
    os.makedirs(CACHE, exist_ok=True)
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

    # 1. synthesize any lines not already cached
    todo = sorted({(w, t) for w, t in turns if w != "CHIME" and not os.path.exists(key(w, t))},
                  key=lambda j: -len(j[1]))
    if todo:
        with Pool(workers, initializer=_init, initargs=(model, os.path.join(mdir, "voices.bin"))) as pool:
            for n, _ in enumerate(pool.imap_unordered(_say, todo), 1):
                print(f"{n}/{len(todo)} new lines", flush=True)
    print(f"{len(todo)} synthesized, {sum(1 for w, _ in turns if w != 'CHIME') - len(todo)} from cache", flush=True)

    # 2. load assets and set levels relative to the voices
    assets = os.path.join(repo, "feed", "assets")
    music = os.environ.get("NO_MUSIC") != "1"
    intro = load(os.path.join(assets, "intro.wav")) if music else None
    outro = load(os.path.join(assets, "outro.wav")) if music else None
    bumper = load(os.path.join(assets, "bumper.wav")) if music else None
    laugh_files = [] if os.environ.get("NO_LAUGHS") == "1" else sorted(glob.glob(os.path.join(LAUGH_DIR, "*.wav")))
    laughs = [load(p) for p in laugh_files]
    weights = [0.25 if os.path.basename(p).startswith("rare-") else 1.0 for p in laugh_files]  # rare- clips: occasional
    voice = {(w, t): np.load(key(w, t)) for w, t in turns if w != "CHIME"}
    vr = float(np.median([rms(a) for a in voice.values()]))
    scale = lambda a, ratio: (a * (vr * ratio / rms(a))).astype(np.float32) if rms(a) else a
    intro, outro, bumper = [scale(a, 0.9) if a is not None else None for a in (intro, outro, bumper)]
    laughs = [scale(a, 0.55) for a in laughs]

    # 3. lay out the timeline as (start_sample, audio) events, then sum them
    s = lambda sec: int(SR * sec)
    events, t = [], 0
    if intro is not None:
        events.append((0, intro)); t = max(len(intro) - s(1.2), 0)  # Dan starts over the intro's tail
    rng, last = random.Random(ep), -1
    for who, text in turns:
        if who == "CHIME":
            b = bumper if bumper is not None else chime()
            t += s(0.45); events.append((t, b)); t += len(b) + s(0.35)
            continue
        a = voice[(who, text)]
        events.append((t, a)); t += len(a)
        if who == "PETE" and laughs:
            pool = [x for x in range(len(laughs)) if x != last] or [0]
            j = rng.choices(pool, weights=[weights[x] for x in pool])[0]; last = j
            t += s(0.12); events.append((t, laughs[j])); t += max(len(laughs[j]) - s(0.9), s(0.3))
        else:
            t += s(0.22 if len(text) < 60 else 0.34)
    if outro is not None:
        t += s(0.6); events.append((t, outro)); t += len(outro)
    mix = np.zeros(max(t, max(st + len(a) for st, a in events)) + s(0.3), dtype=np.float32)
    for st, a in events:
        mix[st:st + len(a)] += a
    peak = float(np.abs(mix).max())
    if peak > 0.98:
        mix *= 0.98 / peak

    wav = tempfile.mktemp(suffix=".wav")
    sf.write(wav, mix, SR)
    out = os.path.join(repo, "audio", f"{ep}.mp3")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5",
                    "-ar", "44100", "-codec:a", "libmp3lame", "-b:a", "64k", "-ac", "1",
                    "-metadata", f"title={title}", "-metadata", "artist=The Panel",
                    "-metadata", "album=The Panel: Cyber Study Sessions", "-metadata", "genre=Podcast", out],
                   check=True)
    os.remove(wav)
    print(f"wrote {out} ({len(mix) / SR / 60:.1f} min, laughs={len(laughs)}, music={intro is not None})")
