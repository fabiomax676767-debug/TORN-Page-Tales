"""python3 eleven/place.py <story-folder> [folder with one take per role: N.mp3, J.mp3 ...]
With takes: cuts them by plan.json into v1_<role>.wav, ready for audio.py. Without: stand-in voices made from the word times, so that the film can be drawn before the takes are here. Writes v1.json both times, with the same times, so the film stays valid."""
import sys,json,os,subprocess,numpy as np,soundfile as sf
S=os.path.abspath(sys.argv[1]); O=os.environ.get("STUDIO_BUILD","/home/claude/build")+"/"+os.path.basename(S)+"/"; P=json.load(open(O+"plan.json")); SR=48000; n=int((P["dur"]+4)*SR); R={l["who"] for l in P["lines"]}; W={r:np.zeros(n) for r in R}; r_=np.random.default_rng(1); X={}
if len(sys.argv)>2:
    for r in R: subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-i",f"{sys.argv[2]}/{r}.mp3","-ac","1","-ar",str(SR),O+"take.wav"],check=True); X[r]=sf.read(O+"take.wav")[0]
for l in P["lines"]:
    d=int((l["end"]-l["start"])*SR); s=int(l["start"]*SR)
    if X:
        y=[]; pre=min(.09,l["sg"][0][0]); s-=int(pre/l["sp"]*SR); d+=int(pre/l["sp"]*SR)  # a little more before the first word: ElevenLabs' word times start a touch late
        for j,(a,b) in enumerate([[l["sg"][0][0]-pre,l["sg"][0][1]],*l["sg"][1:]]):
            if j: y.append(np.zeros(int(.03*SR)))
            z=X[l["who"]][int(a*SR):int(b*SR)].copy(); k=int(.01*SR); z[:k]*=np.linspace(0,1,k); z[-k:]*=np.linspace(1,0,k); y.append(z)
        sf.write(O+"a.wav",np.concatenate(y),SR); subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-i",O+"a.wav","-af",f"rubberband=tempo={l['sp']}:formant=preserved","-ar",str(SR),O+"b.wav"],check=True); z=sf.read(O+"b.wav")[0]; z=np.pad(z,(0,max(0,d-len(z))))[:d]
    else:
        t=l["start"]+np.arange(d)/SR; e=np.zeros(d)
        for w,a,b in l["words"]:
            k=max(1,round(len(w)/3.2)); u=np.clip((t-a)/max(.05,b-a),0,1); e=np.maximum(e,np.where((t>=a)&(t<=b),.25+.75*np.abs(np.sin(np.pi*u*k)),0))
        z=r_.standard_normal(d)*e
    z=z/np.sqrt((z**2).mean()+1e-9)*.11; z=z[max(0,-s):]; s=max(0,s); W[l["who"]][s:s+len(z)]+=z
for r in W: sf.write(O+f"v1_{r}.wav",W[r].astype("float32"),SR,subtype="FLOAT")
json.dump(dict(dur=P["dur"],lines=[{k:l[k] for k in("who","text","start","end","tag","words")} for l in P["lines"]]),open(O+"v1.json","w"),ensure_ascii=False,indent=1); print("placed","takes" if X else "stand-ins",P["dur"])
