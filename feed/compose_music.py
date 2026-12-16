"""Compose the show's intro, outro, and topic bumper: acoustic drum kit + slap bass, in E, 104 BPM.

Writes MIDI with mido, renders it with FluidSynth and the FluidR3 General MIDI soundfont (MIT license),
then trims and fades. Output: feed/assets/{intro,outro,bumper}.wav and .mid
Usage: python3 feed/compose_music.py <repo_dir> [soundfont]
Requires: pip install mido soundfile numpy; apt install fluidsynth fluid-soundfont-gm
"""
import os, subprocess, sys
import mido, numpy as np, soundfile as sf

repo = sys.argv[1]
SF2 = sys.argv[2] if len(sys.argv) > 2 else "/usr/share/sounds/sf2/FluidR3_GM.sf2"
OUT = os.path.join(repo, "feed", "assets"); os.makedirs(OUT, exist_ok=True)
TPB, BPM = 480, 104
STEP = TPB // 4  # one sixteenth note
BASS, DRUMS = 0, 9
KICK, SNARE, STICK, HAT, PEDAL, OPEN, CRASH, HITOM, MIDTOM, LOWTOM, FLOOR = 36, 38, 37, 42, 44, 46, 49, 50, 47, 45, 41
E1, G1, A1, B1, D2, E2, G2, A2 = 28, 31, 33, 35, 38, 40, 43, 45


def groove(bar):
    """Drum events for one bar: (step, note, velocity)."""
    ev = [(0, KICK, 112), (7, KICK, 96), (10, KICK, 104),
          (4, SNARE, 112), (12, SNARE, 116), (6, SNARE, 34), (9, SNARE, 30), (15, SNARE, 42)]
    ev += [(s, HAT, 92 if s % 4 == 0 else 66) for s in (0, 2, 4, 6, 8, 10, 12)] + [(14, OPEN, 82)]
    return [(bar * 16 + s, n, v) for s, n, v in ev]


RIFF_A = [(0, E1, 112, 2), (2, E2, 122, 1), (3, E1, 44, 1), (4, E1, 100, 1), (6, G1, 102, 1), (7, A1, 108, 1),
          (8, E1, 112, 2), (10, E2, 122, 1), (11, D2, 100, 1), (12, B1, 106, 1), (14, A1, 100, 1), (15, G1, 96, 1)]
RIFF_B = [(0, E1, 112, 2), (2, E2, 122, 1), (3, E1, 44, 1), (4, E1, 100, 1), (6, G1, 102, 1), (7, A1, 108, 1),
          (8, A1, 112, 2), (10, A2, 122, 1), (11, G2, 104, 1), (12, E2, 112, 1), (13, D2, 102, 1), (14, B1, 104, 1),
          (15, A1, 100, 1)]


def riff(bar, pattern):
    return [(bar * 16 + s, n, v, d) for s, n, v, d in pattern]


def fill(start, length=4):
    """Snare-to-toms sixteenth fill ending on the step before `start + length`."""
    notes = [SNARE, SNARE, HITOM, MIDTOM, LOWTOM, FLOOR, LOWTOM, FLOOR][-length:]
    return [(start + i, n, 70 + i * (45 // length)) for i, n in enumerate(notes)]


def song(drum_ev, bass_ev, end_step, fall=False):
    mid = mido.MidiFile(ticks_per_beat=TPB)
    tr = mido.MidiTrack(); mid.tracks.append(tr)
    msgs = [(0, mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(BPM))),
            (0, mido.Message("program_change", channel=BASS, program=36)),  # Slap Bass 1
            (0, mido.Message("control_change", channel=BASS, control=91, value=30)),
            (0, mido.Message("control_change", channel=DRUMS, control=91, value=45))]
    for st, n, v in drum_ev:
        msgs += [(st * STEP, mido.Message("note_on", channel=DRUMS, note=n, velocity=v)),
                 (st * STEP + STEP // 2, mido.Message("note_off", channel=DRUMS, note=n))]
    for st, n, v, d in bass_ev:
        msgs += [(st * STEP, mido.Message("note_on", channel=BASS, note=n, velocity=v)),
                 (st * STEP + d * STEP - 25, mido.Message("note_off", channel=BASS, note=n))]
    if fall:  # pitch fall on the final bass note
        last = max(st for st, *_ in bass_ev)
        for i in range(1, 13):
            msgs.append(((last + 2) * STEP + i * 40, mido.Message("pitchwheel", channel=BASS, pitch=-int(8191 * i / 12))))
    msgs.append((end_step * STEP, mido.MetaMessage("end_of_track")))
    msgs.sort(key=lambda m: (m[0], m[1].type == "note_on"))
    t = 0
    for at, m in msgs:
        tr.append(m.copy(time=at - t)); t = at
    return mid


def render(name, mid, tail):
    mpath, wpath = os.path.join(OUT, f"{name}.mid"), os.path.join(OUT, f"{name}.wav")
    mid.save(mpath)
    raw = wpath + ".raw.wav"
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.9", "-r", "44100", "-F", raw, SF2, mpath], check=True)
    a, sr = sf.read(raw, dtype="float32"); os.remove(raw)
    start = np.where(np.abs(a).max(axis=1) > 0.003)[0][0]
    end = np.where(np.abs(a).max(axis=1) > 0.02)[0][-1]  # trim the long cymbal and reverb decay
    a = a[start: min(len(a), end + int(sr * tail))]
    fade = int(sr * min(tail, 0.6)); a[-fade:] *= np.linspace(1, 0, fade)[:, None]
    a *= 0.89 / np.abs(a).max()
    sf.write(wpath, a, sr)
    print(f"{name}: {len(a) / sr:.1f}s")


# Intro: one-beat fill, two bars of groove, final hit
d = fill(0) + [(4 + s, n, v) for s, n, v in groove(0) + groove(1)] + [(36, CRASH, 118), (36, KICK, 118)]
d.append((4, CRASH, 110))
b = [(4 + s, n, v, l) for s, n, v, l in riff(0, RIFF_A) + riff(1, RIFF_B)] + [(36, E1, 118, 6), (36, E2, 100, 6)]
render("intro", song(d, b, 44), tail=1.0)

# Outro: four bars of groove with a fill into the last bar, final hit with a bass fall
d = [(s, n, v) for bar in range(4) for s, n, v in groove(bar)]
d = [e for e in d if not (44 <= e[0] < 48)] + fill(44) + [(0, CRASH, 112), (32, CRASH, 100), (64, CRASH, 122), (64, KICK, 120)]
b = riff(0, RIFF_A) + riff(1, RIFF_B) + riff(2, RIFF_A) + riff(3, RIFF_B) + [(64, E1, 120, 6), (64, E2, 104, 6)]
render("outro", song(d, b, 76, fall=True), tail=1.4)

# Bumper: two-beat fill with a bass run up, then a hit
d = fill(0, 8) + [(8, CRASH, 112), (8, KICK, 116)]
b = [(0, E1, 108, 1), (2, G1, 104, 1), (3, A1, 106, 1), (4, B1, 108, 1), (5, D2, 110, 1), (6, E2, 118, 1),
     (7, G2, 112, 1), (8, E1, 118, 4), (8, E2, 104, 4)]
render("bumper", song(d, b, 14), tail=0.6)
