import os,sys,json,base64,urllib.request,urllib.error,wave,re
def tts(text,voice,out,model="gemini-3.8-flash-tts"):
    b={"contents":[{"parts":[{"text":text}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
    r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",json.dumps(b).encode(),{"Content-Type":"application/json","x-goog-api-key":os.environ["GK"]})
    try:d=json.load(urllib.request.urlopen(r,timeout=100))
    except urllib.error.HTTPError as e:return out,model,e.code,e.read().decode()[-900:]
    try:p=d["candidates"][0]["content"]["parts"][0]["inlineData"]
    except Exception:return out,json.dumps(d)[-900:]
    a=base64.b64decode(p["data"]);sr=int((re.search(r"rate=(\d+)",p["mimeType"]) or [0,24000])[1])
    if a[:4]==b"RIFF":open(out,"wb").write(a)
    else:
        w=wave.open(out,"wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a);w.close()
    return out,p["mimeType"],round(len(a)/2/sr,1)
