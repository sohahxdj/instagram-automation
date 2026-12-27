#!/bin/bash
# finish.sh projectdir : raw.wav -> voice, alignment, wt.js, events (word-indexed ev.txt), mix, render.
# ev.txt holds JSON where "w12+.1" means start of word 12 + .1s
set -e; D=$(realpath "$1"); H=$(dirname "$(realpath "$0")")
[ -f $D/v.wav ] || $H/voice.sh $D/raw.wav $D/v.wav; [ -f $D/t.json ] || python3 $H/falign.py $D/script.txt $D/v.wav $D/t.json
python3 - $D <<'P'
import sys,json,re; D=sys.argv[1]; w=[x['t'] for x in json.load(open(D+'/t.json'))['words']]; open(D+'/wt.js','w').write('const WT='+json.dumps(w))
last=w[-1]; m=re.search(r'TOTAL = \+\(WT\[\d+\] \+ ([\d.]+)\)',open(D+'/scenes.js').read()); T=round(last+float(m[1]),2); open(D+'/total','w').write(str(T))
def r(x):
    if isinstance(x,list): return [r(y) for y in x]
    if isinstance(x,str) and x[0]=='w': a=re.match(r'w(\d+)([+-][\d.]+)?$',x); return round(max(.32,w[int(a[1])]+float(a[2] or 0)),2)
    return T if x=='END' else x
json.dump({k:r(v) for k,v in json.load(open(D+'/ev.txt')).items()},open(D+'/events.json','w'))
P
python3 $H/mix2.py $D/a.wav $(cat $D/total) $D/v.wav $D/events.json; [ -n "$NORENDER" ] || $H/render.sh $D
