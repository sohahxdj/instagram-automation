# python3 gt2.py text out.wav voice mode(sys|tag|plain) ; SYS from env
import sys,os,json,base64,urllib.request,urllib.error,wave,time
txt=open(sys.argv[1]).read().strip();key=open(os.environ['GEMINI_KEY_FILE']).read().strip()
b={"contents":[{"role":"user","parts":[{"text":txt}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":sys.argv[3]}}}}}
if os.environ.get('SYS'): b["systemInstruction"]={"parts":[{"text":os.environ['SYS']}]}
for a in range(int(os.environ.get('TRIES','2'))):
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/"+os.environ.get("TTS_MODEL","gemini-3.8-flash-tts")+":generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":key}),timeout=110))
        p=base64.b64decode(d['candidates'][0]['content']['parts'][0]['inlineData']['data']);w=wave.open(sys.argv[2],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(p);print(sys.argv[2],len(p)/48000);break
    except urllib.error.HTTPError as e:
        m=e.read().decode(); print(sys.argv[2],e.code,m[m.find('"message"'):][:200].replace('\n',' '),[x for x in m.split('"') if 'Per' in x])
        if e.code not in(429,500,503): break
        if a+1<int(os.environ.get("TRIES","2")): time.sleep(62)
