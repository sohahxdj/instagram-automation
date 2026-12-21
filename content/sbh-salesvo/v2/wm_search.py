# Search Wikimedia Commons for public-domain / CC0 photos. usage: python3 wm_search.py "query" [n]
import sys, json, urllib.request, urllib.parse
q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action":"query","format":"json","generator":"search","gsrsearch":q+" filetype:bitmap","gsrnamespace":6,"gsrlimit":40,
     "prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":900})
req = urllib.request.Request(u, headers={"User-Agent":"Mozilla/5.0 (compatible; ReelTool/1.0)"})
d = json.load(urllib.request.urlopen(req, timeout=30)); out = []
for p in (d.get("query",{}).get("pages",{}) or {}).values():
    ii = p["imageinfo"][0]; m = ii.get("extmetadata",{}); lic = m.get("LicenseShortName",{}).get("value","")
    if not any(k in lic.lower() for k in ["public domain","cc0","pd"]): continue
    if ii["width"] < 700: continue
    out.append({"title":p["title"],"lic":lic,"thumb":ii.get("thumburl"),"w":ii["width"],"h":ii["height"]})
print(json.dumps(out[:n], indent=0))
