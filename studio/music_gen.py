"""Original background score generator (no copyrighted material).

Composes a short orchestral loop per mood with midiutil and renders it with
FluidSynth + the FluidR3 GM soundfont (MIT licensed), then adds reverb and
normalises loudness so it sits as a low bed under the voice.

usage: python3 music_gen.py <mood> <seconds> <out.wav> [seed]
moods: dramatic | epic | sad | tense
"""
import random, subprocess, sys, os, tempfile
from midiutil import MIDIFile

SF = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
# chord = (root midi note, minor?)  — i VI III VII style progressions
MOODS = {
    "dramatic": dict(bpm=96, prog=[(50, 1), (46, 0), (53, 0), (48, 0)]),          # Dm Bb F C
    "epic":     dict(bpm=120, prog=[(52, 1), (48, 0), (55, 0), (50, 0)]),         # Em C G D
    "sad":      dict(bpm=76, prog=[(45, 1), (53, 0), (48, 0), (55, 0)]),          # Am F C G
    "tense":    dict(bpm=104, prog=[(48, 1), (48, 1), (44, 0), (43, 0)]),         # Cm Cm Ab G
}


def triad(root, minor):
    return [root, root + (3 if minor else 4), root + 7]


def compose(mood, secs, seed=0):
    R = random.Random(seed); M = MOODS[mood]; bpm = M["bpm"]
    bars = int(secs * bpm / 60 / 4) + 2
    mf = MIDIFile(6, deinterleave=False);
    for t in range(6): mf.addTempo(t, 0, bpm)
    # channels: 0 strings pad, 1 cello/bass, 2 piano, 3 brass, 4 timpani, 9 drums
    prog = {0: 49 if mood == "sad" else 48, 1: 42, 2: 0, 3: 60 if mood == "epic" else 61, 4: 47}
    for ch, p in prog.items(): mf.addProgramChange(ch, ch, 0, p)
    shift = R.choice([0, 2, -2])
    for b in range(bars):
        root, mn = M["prog"][b % 4]; root += shift; t0 = b * 4
        ch_notes = triad(root, mn)
        # strings pad: whole-bar chord, swell louder every 4 bars
        v = 52 + (10 if b % 4 == 0 else 0) + (8 if b >= 4 else 0)
        for n in ch_notes: mf.addNote(0, 0, n + 12, t0, 4, v)
        mf.addNote(0, 0, ch_notes[0] + 24, t0, 4, v - 10)
        if mood == "sad":
            mf.addNote(1, 1, root - 12, t0, 4, 60)
            arp = [ch_notes[0] + 12, ch_notes[1] + 12, ch_notes[2] + 12, ch_notes[1] + 24]
            for i in range(8): mf.addNote(2, 2, arp[i % 4] + (12 if i in (3, 7) else 0), t0 + i * 0.5, 0.9, 58 + R.randint(-6, 6))
            if b % 2 == 1: mf.addNote(2, 2, ch_notes[2] + 36, t0 + 3, 1, 50)
        else:
            # driving cello/bass ostinato in 8ths (16ths for epic)
            step = 0.25 if mood == "epic" else 0.5
            for i in range(int(4 / step)):
                n = root - 12 + (12 if (mood == "tense" and i % 4 == 3) else 0)
                mf.addNote(1, 1, n, t0 + i * step, step * 0.8, 74 if i % (int(1 / step)) == 0 else 58)
            if mood in ("dramatic", "epic") and b % 2 == 0:   # brass statement
                for n in ch_notes: mf.addNote(3, 3, n, t0, 2.5, 66 if mood == "epic" else 54)
            if mood in ("dramatic", "tense") and b % 2 == 1:  # high piano motif
                mot = R.choice([[2, 1, 0], [0, 1, 2], [2, 0, 1]])
                for i, k in enumerate(mot): mf.addNote(2, 2, ch_notes[k] + 24, t0 + 1 + i, 0.9, 50)
            # timpani on downbeats
            mf.addNote(4, 4, root - 12 if root - 12 >= 36 else root, t0, 1, 80 if b % 4 == 0 else 60)
            # percussion (GM drum channel 9)
            dr = 9
            if mood == "epic":
                for bt in (0, 1.5, 2, 3.5): mf.addNote(5, dr, 36, t0 + bt, 0.5, 92)
                for bt in (1, 3): mf.addNote(5, dr, 38, t0 + bt, 0.5, 64)
                for bt in (2.5, 2.75, 3, 3.25): mf.addNote(5, dr, 45 if bt < 3 else 41, t0 + bt, 0.25, 74)
            elif mood == "dramatic":
                for bt in (0, 2.5): mf.addNote(5, dr, 41, t0 + bt, 0.5, 82)
                mf.addNote(5, dr, 45, t0 + 3, 0.5, 66)
            else:  # tense heartbeat
                for bt in (0, 0.4, 2, 2.4): mf.addNote(5, dr, 36, t0 + bt, 0.3, 84 if bt in (0, 2) else 62)
                for i in range(8): mf.addNote(5, dr, 42, t0 + i * 0.5, 0.2, 34)
            if b % 4 == 0: mf.addNote(5, dr, 49, t0, 2, 70)
    return mf


def render(mood, secs, out, seed=0):
    d = tempfile.mkdtemp(); mid = os.path.join(d, "m.mid"); raw = os.path.join(d, "raw.wav")
    with open(mid, "wb") as f: compose(mood, secs, seed).writeFile(f)
    subprocess.run(["fluidsynth", "-ni", "-g", "0.8", "-r", "48000", "-F", raw, SF, mid], check=True, capture_output=True)
    fade = max(0, secs - 1.5)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                    f"aecho=0.8:0.6:60|120:0.25|0.15,atrim=0:{secs},afade=t=in:d=0.4,afade=t=out:st={fade}:d=1.5,"
                    "loudnorm=I=-13:TP=-1.5:LRA=9,aresample=48000", "-ac", "2", out], check=True)


if __name__ == "__main__":
    render(sys.argv[1], float(sys.argv[2]), sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 0)
