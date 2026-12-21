# word alignment: python3 al.py script.txt voice.wav out.json
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import align as A
orig=A.speech_segments
A.speech_segments=lambda wav,noise='-30dB',d=0.12: orig(wav,'-30dB',0.12)
text=open(sys.argv[1]).read().strip()
res,dur,segs=A.align(text,sys.argv[2])
json.dump({'duration':dur,'words':res},open(sys.argv[3],'w'),ensure_ascii=False)
print(len(res),'words',dur)
