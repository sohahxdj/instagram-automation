"""Voice + music + on-screen words for the kids3d clip.
  TMP=dir FRAMES=dir python kids3d_finish.py audio | video OUT.mp4   (needs edge-tts, numpy, Pillow, ffmpeg)
  VERT=1 makes the 1080x1920 Short: words on screen from frame 0 and an "Again!" that leads back into the loop.
  EP=freeze|leftright|count|oops (with VERT=1) takes its timing from kids3d_eps.py."""
import os, sys, math, asyncio, ssl, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
TMP = os.environ["TMP3"]; SR = 48000; DUR = 13.0; FPS = 24; HD = .62
HOPS = [2.5, 3.5, 4.5, 5.5, 8.5, 9.5]
LINES = [(.12, "The floor is lava! Ready?", "+12%"), (2.38, "Jump!", "+20%"), (3.38, "Jump!", "+20%"), (4.38, "Jump!", "+20%"), (5.38, "Jump!", "+20%"), (6.4, "Freeze!", "+5%"), (8.38, "Jump!", "+20%"), (9.38, "Big jump!", "+20%"), (10.6, "You did it! Woo hoo!", "+10%")]
WORDS = [(.2, 2.3, "THE FLOOR IS LAVA!", "FFD02E"), *[(h - .1, h + .75, "JUMP!", "FFFFFF") for h in HOPS[:4]], (6.4, 8.15, "FREEZE!", "8FE9FF"), (8.4, 9.25, "JUMP!", "FFFFFF"), (9.4, 10.3, "BIG JUMP!", "FFFFFF"), (10.6, 12.9, "YOU DID IT!", "FFD02E")]
VERT = os.environ.get("VERT") == "1"
if VERT:
    LINES[-1:] = [(10.55, "You did it!", "+10%"), (12.0, "Again!", "+10%")]
    WORDS[0] = (-.5, 2.3, "THE FLOOR\nIS LAVA!", "FFD02E"); WORDS[-1:] = [(10.6, 11.85, "YOU DID IT!", "FFD02E"), (11.95, 13.5, "AGAIN!", "FFFFFF")]
GAPS, FAN, TR, SFX = [(6.4, 8.25)], 10.4, 0, HOPS
if os.environ.get("EP"):
    from kids3d_eps import EPS
    _e = EPS[os.environ["EP"]]; DUR, LINES, WORDS, GAPS, FAN, TR = _e["dur"], _e["lines"], _e["words"], _e["gaps"], _e["fan"], _e["tr"]; SFX = _e.get("sfx") or [h[0] for h in _e["hops"] if h[0] > 0]
CW, CH = (1080, 1920) if VERT else (1920, 1080)
def audio():
    import edge_tts, edge_tts.communicate as C
    ca = "/root/.ccr/ca-bundle.crt"
    if os.path.exists(ca): C.SSL_CTX = ssl.create_default_context(cafile=ca)
    async def go(): await asyncio.gather(*[asyncio.wait_for(edge_tts.Communicate(s, "en-US-AnaNeural", rate=r, proxy=os.environ.get("HTTPS_PROXY")).save(f"{TMP}/v{i}.mp3"), 40) for i, (_, s, r) in enumerate(LINES)])
    asyncio.run(go()); N = int(DUR*SR); v = np.zeros(N); m = np.zeros(N + SR*2); fx = np.zeros(N + SR*2)
    def add(b, t, x, g): a = int(t*SR); x = x[:max(0, len(b) - a)]; b[a:a + len(x)] += x*g
    for i, (t, s, _) in enumerate(LINES):
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{TMP}/v{i}.mp3", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16)/32768
        ix = np.nonzero(np.abs(x) > .012)[0]; x = x[ix[0]:ix[-1] + 2000]; x = x/(np.sqrt(np.mean(x[np.abs(x) > .02]**2)))*.19; add(v, t, x, 1); print(s, round(len(x)/SR, 2), "s")
    tt = lambda d: np.arange(int(d*SR))/SR; f = lambda n: 440*2**((n + TR - 69)/12); rng = np.random.default_rng(2)
    pl = lambda n, d=.35: sum(np.sin(2*np.pi*f(n)*k*tt(d))*np.exp(-(7 + 3*k)*tt(d))/k for k in (1, 2, 3))
    kick = np.sin(2*np.pi*(48*tt(.25) + 70/18*(1 - np.exp(-18*tt(.25)))))*np.exp(-14*tt(.25)); hat = np.diff(rng.normal(size=int(.05*SR) + 1))*np.exp(-90*tt(.05)); clap = rng.normal(size=int(.12*SR))*np.exp(-32*tt(.12))
    ch = [(48, (64, 67, 72)), (53, (65, 69, 72)), (55, (62, 67, 71)), (48, (64, 67, 72))]; tune = [72, 76, 79, 76, 77, 81, 77, 72, 74, 79, 83, 79, 84, 79, 76, 72]
    for e in range(int(DUR/.25)):
        t = e*.25; b, c3 = ch[(e//8) % 4]
        if any(a <= t < z for a, z in GAPS):
            if e % 2 == 0: add(m, t, pl(84 + (e//2) % 2, .12), .22)
            continue
        if e % 2 == 0: add(m, t, kick, .55); add(m, t, pl(b if e % 4 == 0 else b + 7, .4), .5); add(m, t, pl(tune[(e//2) % 16]), .3)
        else: add(m, t, hat, .12); [add(m, t, pl(n - 0, .2), .13) for n in c3]
        if e % 4 == 2: add(m, t, clap, .16)
    sw = lambda a, b, d: np.sin(2*np.pi*np.cumsum(np.linspace(a, b, int(d*SR)))/SR)*np.sin(np.linspace(0, np.pi, int(d*SR)))
    for h in SFX: add(fx, h, sw(260, 820, .3), .22); add(fx, h + HD, sw(190, 80, .16), .4)
    [add(fx, g[0] - .05, sw(1500, 500, .3), .16) for g in GAPS]; [add(fx, FAN + k*.07, pl(n, .8), .3) for k, n in enumerate((72, 76, 79, 84, 88, 91))]
    e = np.convolve(np.abs(v), np.ones(6000)/6000, "same"); m = m[:N]*(1 - .45*np.clip(e/.05, 0, 1)); m[-int(.6*SR):] *= np.linspace(1, 0, int(.6*SR))
    x = np.clip(v + m*.32 + fx[:N]*.6, -1, 1)
    with wave.open(f"{TMP}/m0.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{TMP}/m0.wav", "-af", "loudnorm=I=-15:TP=-1.5", "-ar", str(SR), "-ac", "2", f"{TMP}/mix.wav"], check=True)
def word(txt, c):
    ft = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts/BalooBhaijaan2.ttf"), 300 if txt.isdigit() else 176 if VERT else 190); ft.set_variation_by_axes([800])
    L = [(l, ft.getbbox(l, stroke_width=18)) for l in txt.split("\n")]; LH = 138; W = max(b[2] - b[0] for _, b in L) + 60; y0 = 30 - L[0][1][1]
    im = Image.new("RGBA", (int(W), int(y0 + LH*(len(L) - 1) + L[-1][1][3] + 30))); sh = im.copy(); at = [((W - (b[2] - b[0]))/2 - b[0], y0 + LH*i) for i, (_, b) in enumerate(L)]
    a, d = ImageDraw.Draw(sh), ImageDraw.Draw(im); K = (60, 10, 40, 170)
    for (x, y), (l, _) in zip(at, L): a.text((x, y + 12), l, font=ft, fill=K, stroke_width=18, stroke_fill=K); d.text((x, y), l, font=ft, fill=(90, 24, 110), stroke_width=18, stroke_fill=(90, 24, 110))
    for (x, y), (l, _) in zip(at, L): d.text((x, y), l, font=ft, fill="#" + c)
    sh = sh.filter(ImageFilter.GaussianBlur(7)); sh.alpha_composite(im); g = min(1, 980/sh.width) if VERT else 1      # keep a margin on phones
    return sh.resize((int(sh.width*g), int(sh.height*g)), Image.LANCZOS) if g < 1 else sh
def video(out):
    F = os.environ["FRAMES"]; ims = [word(w[2], w[3]) for w in WORDS]
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{CW}x{CH}", "-r", str(FPS), "-i", "-", "-i", f"{TMP}/mix.wav", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for k in range(round(DUR*FPS)):
        im = Image.open(f"{F}/f_{k:04d}.png").convert("RGB").resize((CW, CH), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2)); t = k/FPS
        for (a, b, txt, _), w in zip(WORDS, ims):
            if a <= t < b:
                u = t - a; s = max(.05, 1 - math.exp(-u*22) + .22*math.exp(-u*8)*math.sin(u*24))*min(1, (b - t)/.1 + .05); q = w.resize((max(1, int(w.width*s)), max(1, int(w.height*s))), Image.BICUBIC); im.paste(q, (CW//2 - q.width//2, (330 if VERT else 960 if "JUMP" in txt or "YOU" in txt else 150) - q.height//2  # low, so it never hides the face in mid-air
                         ), q)
        p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait() == 0
if __name__ == "__main__": audio() if sys.argv[1] == "audio" else video(sys.argv[2])
