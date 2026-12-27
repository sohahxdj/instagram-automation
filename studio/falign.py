"""Forced alignment (torchaudio MMS_FA + uroman): exact start/end of every script word in the voice.
align(wav_path, words) -> [(start_s, end_s), ...]  one per word."""
import re, torch, torchaudio, uroman as _ur
_U = _ur.Uroman(); _B = torchaudio.pipelines.MMS_FA
_M = None
DIG = {"١": "واحد", "٢": "اثنين", "٣": "ثلاثة", "٤": "أربعة", "٥": "خمسة", "٦": "ستة", "٧": "سبعة", "٨": "ثمانية", "٩": "تسعة"}
def norm(w):
    w = "".join(DIG.get(ch, ch) for ch in w)
    r = _U.romanize_string(w).lower(); r = re.sub(r"[^a-z']", "", r)
    return r or "a"
def align(wav, words):
    global _M
    if _M is None: _M = _B.get_model(with_star=False).eval()
    import subprocess, numpy as np
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-f", "s16le", "-ac", "1", "-ar", str(_B.sample_rate), "-"], capture_output=True).stdout
    x = torch.from_numpy(np.frombuffer(pcm, np.int16).astype(np.float32) / 32768).unsqueeze(0)
    with torch.inference_mode(): em, _ = _M(x)
    toks = _B.get_tokenizer()([norm(w) for w in words])
    spans = _B.get_aligner()(em[0], toks)
    k = x.shape[1] / em.shape[1] / _B.sample_rate
    return [(round(s[0].start * k, 3), round(s[-1].end * k, 3)) for s in spans]
if __name__ == "__main__":
    import sys
    ws = open(sys.argv[2]).read().split()
    for w, (a, b) in zip(ws, align(sys.argv[1], ws)): print(f"{a:6.2f} {b:6.2f}  {w}")
