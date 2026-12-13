import sys,json
sys.path.insert(0,'/home/user/instagram-automation/landing/sondouq-alshouq/video/story')
import align as A
orig=A.speech_segments
A.speech_segments=lambda wav,noise='-30dB',d=0.12: orig(wav,'-30dB',0.12)
text=open(sys.argv[1]).read().strip()
res,dur,segs=A.align(text,sys.argv[2])
json.dump({'duration':dur,'words':res},open(sys.argv[3],'w'),ensure_ascii=False)
print(len(segs),'segs',len(res),'words',dur)
print(' | '.join(f"{i}:{w['t']:.2f} {w['w']}" for i,w in enumerate(res)))
