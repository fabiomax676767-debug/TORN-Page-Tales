"""python3 stories/aelter-durch-lachen/laugh.py   Speaks laughs with several local voices and saves them as lach_*.wav for sound.py."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from vox import *; import librosa
O=os.environ.get("STUDIO_BUILD","/home/claude/build")+"/aelter-durch-lachen/"; tts=super3_(); asr=asr_("de")
L=[("mann","Hahahahahaha!",6,1.0,1.0),("frau","Hihihihihi!",1,1.05,1.08),("dick","Hohohohoho!",9,.95,.95),("jung","Hahahahaha!",5,1.05,1.08),("oma","Hehehehehe!",4,1.0,1.0),("kind","Hihihihihihi!",3,1.1,1.2),("m2","Hahaha! Hahaha!",8,1.05,1.0),("f2","Hahahahaha!",2,1.05,1.05),("m3","Hohoho! Haha!",7,1.05,.97),("f3","Hahaha! Hihihi!",0,1.05,1.06)]
for n,x,sid,sp,p in L:
    y,sr=say_super(tts,x,sid,sp,12,"de")
    if p!=1: y=librosa.resample(y,orig_sr=int(sr*p),target_sr=sr)
    i=np.where(np.abs(y)>.02*np.abs(y).max())[0]; y=y[i[0]:i[-1]+int(.08*sr)]; z=librosa.resample(y,orig_sr=sr,target_sr=48000); z=z/np.sqrt((z**2).mean())*.1; sf.write(O+f"lach_{n}.wav",z,48000,subtype="FLOAT")
    e=librosa.feature.rms(y=y,frame_length=1024,hop_length=256)[0]; e=e/e.max(); pk=librosa.util.peak_pick(e,pre_max=4,post_max=4,pre_avg=8,post_avg=8,delta=.06,wait=5); r16=librosa.resample(np.concatenate([np.zeros(4800,np.float32),y,np.zeros(8000,np.float32)]),orig_sr=sr,target_sr=16000); print(n,round(len(y)/sr,2),"s","peaks",len(pk),hear(asr,r16,16000).text)
