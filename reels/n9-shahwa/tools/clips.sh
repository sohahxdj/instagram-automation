# download the Mixkit stock clips listed in tpl/scenes.json (free license, needs mixkit.co + assets.mixkit.co allowed)
mkdir -p clips; for id in $(python3 -c "import json;print(' '.join(sorted({s[1] for s in json.load(open('tpl/scenes.json'))})))"); do
 [ -s clips/$id.mp4 ] || curl -s -f -A "Mozilla/5.0" "https://assets.mixkit.co/videos/$id/$id-720.mp4" -o clips/$id.mp4 || echo "fail $id"; done; ls clips | wc -l
