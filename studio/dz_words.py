"""Whole-reel check: transcribe whole.wav with gemini-transcribe-1 and list script words that are not spoken / spoken words not in script."""
import sys, json, base64, subprocess, urllib.request, difflib, time, os
sys.path.insert(0, "../reels/dz"); import scripts as SC
from dz_verify import norm, KEY
for rid in sys.argv[1:]:
    D = f"../reels/dz/{rid}"; tmp = f"{D}/_w.mp3"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/whole.wav", "-ac", "1", "-b:a", "96k", tmp], check=True)
    b = base64.b64encode(open(tmp, "rb").read()).decode(); os.remove(tmp)
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mp3", "data": b}}, {"text": "Transcribe verbatim."}]}], "generationConfig": {"temperature": 0}}
    for k in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-transcribe-1:generateContent",
                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": KEY}), timeout=300)); break
        except Exception as e: print(rid, getattr(e, "code", e)); time.sleep(10)
    heard = norm(d["candidates"][0]["content"]["parts"][0]["text"]); open(f"{D}/heard.txt", "w").write(" ".join(heard))
    script = norm(" ".join(sc["say"].replace("..", " ") for sc in SC.S[rid]["scenes"]))
    sm = difflib.SequenceMatcher(None, script, heard, autojunk=False); print(f"== {rid} match {sm.ratio():.2f}")
    for op, a0, a1, b0, b1 in sm.get_opcodes():
        if op != "equal": print(f"   {op:8s} script: {' '.join(script[a0:a1])!r:40s} heard: {' '.join(heard[b0:b1])!r}")
