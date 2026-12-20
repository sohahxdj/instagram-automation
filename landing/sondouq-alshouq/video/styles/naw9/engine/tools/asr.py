import sys,os,json,base64,urllib.request
key=(open(os.environ['GEMINI_KEY_FILE']).read().strip() if os.environ.get('GEMINI_KEY_FILE') else 'proxy-injected')
b=base64.b64encode(open(sys.argv[1],'rb').read()).decode()
body={"contents":[{"parts":[{"inline_data":{"mime_type":"audio/mp3","data":b}},{"text":"Transcribe this Arabic audio exactly, word for word, with no additions."}]}]}
for m in ['gemini-flash-latest']:
  try:
    r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(body).encode(),headers={'Content-Type':'application/json','x-goog-api-key':key})
    j=json.load(urllib.request.urlopen(r,timeout=120)); print(m); print(j['candidates'][0]['content']['parts'][0]['text']); break
  except Exception as e: print(m,'ERR',e)
