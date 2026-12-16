"""Ask Gemini (audio understanding) for the start/end time of every '..' chunk in a reel's whole.wav (after tempo).
Writes reels/dz/<id>/align.json = [[t0,t1],...] in seconds of the tempo'd audio."""
import os, sys, json, base64, re, urllib.request, subprocess, time
sys.path.insert(0, "../reels/dz"); import scripts as SC
KEY = open(os.environ.get("GEMINI_KEY_FILE", "/tmp/claude-0/s/608213599404/scratchpad/.gk")).read().strip()
MODELS = os.environ.get("ALIGN_MODELS", "gemini-3.5-flash,gemini-2.5-flash,gemini-3.5-pro,gemini-2.5-pro").split(",")
def chunks(rid): return [c.strip() for sc in SC.S[rid]["scenes"] for c in sc["say"].split("..") if c.strip()]
def ask(rid):
    D = f"../reels/dz/{rid}"; tmp = f"{D}/_al.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/whole.wav", "-af", "atempo=1.07", "-ac", "1", "-b:a", "96k", tmp], check=True)
    b = base64.b64encode(open(tmp, "rb").read()).decode(); os.remove(tmp)
    cs = chunks(rid); lst = "\n".join(f"{i + 1}. {c}" for i, c in enumerate(cs))
    prompt = ("This audio is a woman reading the numbered Algerian Arabic phrases below, in order. For EVERY phrase give the exact time "
              "in seconds (3 decimals) where its first word starts and where its last word ends in the audio. Be precise to the syllable. "
              f"Return ONLY JSON: [[start,end], ...] with exactly {len(cs)} pairs.\n\n" + lst)
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mp3", "data": b}}, {"text": prompt}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    for m in MODELS:
        for k in range(2):
            try:
                req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", data=json.dumps(body).encode(),
                                             headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
                d = json.load(urllib.request.urlopen(req, timeout=300)); txt = d["candidates"][0]["content"]["parts"][0]["text"]
                a = json.loads(re.search(r"\[.*\]", txt, re.S).group(0))
                if len(a) == len(cs): json.dump(a, open(f"{D}/align.json", "w")); print(rid, m, "ok", len(a), flush=True); return a
                print(rid, m, "len", len(a), len(cs), flush=True)
            except Exception as e: print(rid, m, getattr(e, "code", e), flush=True); time.sleep(4)
if __name__ == "__main__":
    for rid in sys.argv[1:]: ask(rid)
