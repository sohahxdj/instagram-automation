# precise forced alignment (MMS_FA): python3 falign.py script.txt v.wav out.json  -> words with start/end + confidence
import sys, json, re, subprocess, numpy as np, torch
from torchaudio.pipelines import MMS_FA as B
R = {'ا':'a','أ':'a','إ':'i','آ':'a','ب':'b','ت':'t','ث':'th','ج':'j','ح':'h','خ':'kh','د':'d','ذ':'dh','ر':'r','ز':'z','س':'s','ش':'sh','ص':'s','ض':'d','ط':'t','ظ':'dh','ع':"'",'غ':'gh','ف':'f','ق':'q','ك':'k','ل':'l','م':'m','ن':'n','ه':'h','ة':'h','و':'w','ي':'y','ى':'a','ئ':"'",'ؤ':"'",'ء':"'"}
ws = open(sys.argv[1]).read().split(); rom = [''.join(R.get(c, '') for c in w) or 'a' for w in ws]
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[2], '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
m = B.get_model(with_star=False); d = B.get_dict(star=None)
with torch.inference_mode(): em, _ = m(torch.tensor(x)[None])
import torchaudio.functional as F
toks = [d[c] for w in rom for c in w]; al, sc = F.forced_align(em, torch.tensor([toks]), blank=0); sp = F.merge_tokens(al[0], sc[0].exp()); r = len(x) / em.shape[1] / 16000; o = []; i = 0
for w, q in zip(ws, rom): s = sp[i:i + len(q)]; i += len(q); o.append({'w': w, 't': round(s[0].start * r, 3), 'e': round(s[-1].end * r, 3), 'c': round(float(np.mean([k.score for k in s])), 2)})
json.dump({'duration': len(x) / 16000, 'words': o}, open(sys.argv[3], 'w'), ensure_ascii=False)
print(' '.join(f"{k}:{a['w']}@{a['t']:.2f}{'' if a['c'] > .25 else '(?%.2f)' % a['c']}" for k, a in enumerate(o)))
