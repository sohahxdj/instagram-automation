import asyncio, ssl, os, json, subprocess, edge_tts, edge_tts.communicate as C
C.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
D = os.path.dirname(os.path.abspath(__file__)); VOICE = os.environ.get("VOICE", "en-US-AvaNeural")
SEGS = json.load(open(f"{D}/segs.json"))
async def synth(t, p):
    c = edge_tts.Communicate(t, VOICE, rate="-6%", pitch="-2Hz", boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY"))
    w = []
    with open(p, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio": f.write(ch["data"])
            elif ch["type"] == "WordBoundary": w.append([ch["text"], ch["offset"]/1e7, (ch["offset"]+ch["duration"])/1e7])
    return w
out = []
for i, s in enumerate(SEGS):
    p = f"{D}/tts/s{i:02d}.mp3"; w = asyncio.run(synth(s["say"], p))
    dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout)
    out.append({"i": i, "dur": dur, "words": w})
json.dump(out, open(f"{D}/tts/raw.json", "w"), indent=1)
print([round(o["dur"],2) for o in out])
