"""python3 check_lines.py <story-folder-name>   Hears every line of the finished mix (audio1.wav) and marks lines that are hard to understand with !!"""
import os,sys,json,difflib,re,numpy as np,librosa; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from vox import *
s=sys.argv[1]; O=os.environ.get("STUDIO_BUILD","/home/claude/build")+"/"+os.path.basename(s.rstrip("/"))+"/"; x,sr=sf.read(O+"audio1.wav",dtype="float32"); x=x.mean(1); y=librosa.resample(x,orig_sr=sr,target_sr=16000); r=asr_("de"); L=json.load(open(O+"v1.json"))["lines"]
for l in L:
    a,b=max(0,l["start"]-.25),l["end"]+.25; q=np.concatenate([np.zeros(4000,np.float32),y[int(a*16000):int(b*16000)],np.zeros(4000,np.float32)]); t=hear(r,q,16000).text
    n=lambda z:re.sub(r"[^a-zäöüß0-9]","",z.lower()); k=difflib.SequenceMatcher(None,n(l["text"]),n(t),autojunk=False).ratio(); print(f"{k:.2f} {'  ' if k>.85 else '!!'} {l['tag']:8} {t}")
