"""محاذاة كلمات السكربت مع الصوت: يكتشف فترات الكلام من السكتات، ثم يوزع الكلمات عليها (برمجة ديناميكية) حسب طولها."""
import json, re, subprocess, sys

def speech_segments(wav, noise='-35dB', d=0.18):
    out = subprocess.run(['ffmpeg', '-i', wav, '-af', f'silencedetect=noise={noise}:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav], capture_output=True, text=True).stdout)
    starts = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    sil = []
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else dur
        sil.append((s, e))
    segs, cur = [], 0.0
    if sil and sil[0][0] <= 0.05: cur = sil[0][1]; sil = sil[1:]
    for s, e in sil:
        if s - cur > 0.05: segs.append((cur, s))
        cur = e
    if dur - cur > 0.15: segs.append((cur, dur))
    return segs, dur

SPOKEN = {'11': 'احدعش', '100': 'مية', '30': 'ثلاثين', '60': 'ستين', '3': 'ثلاث', '5': 'خمس', '7': 'سبع'}
def weight(w):
    core = re.sub(r'[^؀-ۿ0-9]', '', w)
    for k, v in SPOKEN.items():
        core = core.replace(k, v)
    return len(core) + 1.6

def align(text, wav):
    words = text.split()
    segs, dur = speech_segments(wav)
    W, S = len(words), len(segs)
    wt = [weight(w) for w in words]
    rate = sum(e - s for s, e in segs) / sum(wt)
    punct = [bool(re.search(r'[.،,:؟?!"]|\.\.', w)) for w in words]
    pre = [0]
    for x in wt: pre.append(pre[-1] + x)
    INF = 1e18
    dp = [[INF] * (S + 1) for _ in range(W + 1)]; bk = [[0] * (S + 1) for _ in range(W + 1)]
    dp[0][0] = 0
    for j in range(1, S + 1):
        d = segs[j - 1][1] - segs[j - 1][0]
        for i in range(1, W + 1):
            for k in range(max(0, i - 25), i):
                if dp[k][j - 1] >= INF: continue
                pred = (pre[i] - pre[k]) * rate
                c = (pred - d) ** 2 / max(d, 0.3) + (0 if punct[i - 1] or i == W else 0.25)
                if dp[k][j - 1] + c < dp[i][j]: dp[i][j] = dp[k][j - 1] + c; bk[i][j] = k
    res, i = [], W
    for j in range(S, 0, -1):
        k = bk[i][j]; s, e = segs[j - 1]; tot = pre[i] - pre[k]; t = s
        grp = []
        for m in range(k, i):
            d = (e - s) * wt[m] / tot; grp.append({'w': words[m], 't': round(t, 3), 'd': round(d, 3)}); t += d
        res = grp + res; i = k
    return res, dur, segs

if __name__ == '__main__':
    text = open(sys.argv[1], encoding='utf-8').read().strip()
    res, dur, segs = align(text, sys.argv[2])
    json.dump({'duration': dur, 'words': res}, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(len(segs), 'segments,', len(res), 'words, dur', round(dur, 2))
    # اطبع بداية كل مقطع للمراجعة
    for w in res:
        print(f"{w['t']:6.2f} {w['w']}", end=' | ')
