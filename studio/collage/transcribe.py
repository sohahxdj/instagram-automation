import sys,os,json,base64,urllib.request
key=open(os.environ['GEMINI_KEY_FILE']).read().strip()
b=base64.b64encode(open(sys.argv[1],'rb').read()).decode()
body={"contents":[{"parts":[{"inline_data":{"mime_type":"audio/mp3","data":b}},{"text":"Transcribe every word in this audio verbatim in whatever language it is spoken (English or Arabic), from the very first second. Include everything."}]}]}
for m in ['gemini-3.8-flash','gemini-flash-latest','gemini-flash-lite-latest']:
  try:
    r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(body).encode(),headers={'Content-Type':'application/json','x-goog-api-key':key})
    j=json.load(urllib.request.urlopen(r,timeout=120)); print(m); print(j['candidates'][0]['content']['parts'][0]['text']); break
  except Exception as e: print(m,'ERR',e)
