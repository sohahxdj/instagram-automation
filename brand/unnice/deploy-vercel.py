"""Deploy brand/unnice/landing to Vercel as its own static project.
Auth: header is added by the network proxy, or set VERCEL_TOKEN locally."""
import base64,json,os,pathlib,subprocess,sys,time
API="https://api.vercel.com";root=pathlib.Path(__file__).parent/"landing";name=sys.argv[1] if len(sys.argv)>1 else "unnice"
def call(path,body=None):
    c=["curl","-sS","-m","60","-H","Content-Type: application/json"]
    if os.getenv("VERCEL_TOKEN"):c+=["-H","Authorization: Bearer "+os.environ["VERCEL_TOKEN"]]
    if body is not None:c+=["--data-binary","@-"]
    r=subprocess.run(c+[API+path],input=json.dumps(body) if body is not None else None,capture_output=True,text=True)
    if r.returncode:sys.exit(r.stderr)
    d=json.loads(r.stdout)
    if "error" in d:sys.exit(json.dumps(d["error"]))
    return d
files=[{"file":str(p.relative_to(root)),"data":base64.b64encode(p.read_bytes()).decode(),"encoding":"base64"} for p in sorted(root.rglob("*")) if p.is_file()]
d=call("/v13/deployments?skipAutoDetectionConfirmation=1",{"name":name,"target":"production","files":files,"projectSettings":{"framework":None}})
for _ in range(20):
    d=call("/v13/deployments/"+d["id"])
    if d["readyState"] in("READY","ERROR","CANCELED"):break
    time.sleep(3)
print(d["readyState"],d["url"],d.get("alias"))
