# Build queue.json for the sales voice-over reels (sv01 already published manually).
import json, os
D = os.path.dirname(os.path.abspath(__file__)); Q = f"{D}/queue.json"
old = {i["id"]: i for i in json.load(open(Q))} if os.path.exists(Q) else {}
items = [old.get("sv01", {"id": "sv01", "status": "published", "media_id": "18113213957206943", "published_at": "2026-12-21T23:54:08Z"})]
for vid in sorted(os.listdir(f"{D}/vids")):
    p = f"{D}/vids/{vid}/video.json"
    if not os.path.exists(p): continue
    v = json.load(open(p)); m = v["music"].replace("_", " ")
    cap = f'{v["caption"]}\n\n{v["tags"]}\n\nMusic: "{m}" by Kevin MacLeod (incompetech.com), CC BY 4.0'
    items.append(old.get(vid, {"id": vid, "video_url": f"https://she-became-her-kit.vercel.app/m/{vid}.mp4", "cover_url": f"https://she-became-her-kit.vercel.app/m/{vid}_cover.jpg", "caption": cap, "status": "pending"}))
json.dump(items, open(Q, "w"), indent=1, ensure_ascii=False); print(len(items), "items,", sum(i["status"] == "pending" for i in items), "pending")
