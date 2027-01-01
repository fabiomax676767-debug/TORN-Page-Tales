"""python3 eleven/remote.py <story-folder> <roles, e.g. JNP>   Prints the script for an ElevenLabs sandbox node. It cuts the takes by plan.json exactly like place.py, adds them to the rest of the mix and sets the loudness like finish.sh.
Inputs of the node (all kind audio): rest = rest1.flac (LEAVE=JNP python3 audio.py <story> 1, by raw GitHub link), take_j, take_n, take_p ... = the takes (wire the speech nodes directly). Output: ton.m4a. Only for roles without fx. A line can be made louder with GAIN={"tag":1.3} in story.py."""
import sys,json,os,importlib.util
S=os.path.abspath(sys.argv[1]); R=sys.argv[2]; O=os.environ.get("STUDIO_BUILD","/home/claude/build")+"/"+os.path.basename(S)+"/"
s=importlib.util.spec_from_file_location("story",S+"/story.py"); st=importlib.util.module_from_spec(s); s.loader.exec_module(st); G=getattr(st,"GAIN",{})
bad=[r for r in R if st.ROLES[r].get("fx")]; assert not bad,f"roles with fx stay in the rest: {bad}"
P=[[l["who"],l["sg"],l["sp"],l["start"],l["end"],G.get(l["tag"],1)] for l in json.load(open(O+"plan.json"))["lines"] if l["who"] in R]
print('''set -euo pipefail
'''+"\n".join(f'ffmpeg -nostdin -y -v error -i "$TAKE_{r}" -ac 1 -ar 48000 "$TMP/t_{r}.wav"' for r in R)+'''
python3 - <<'PY'
import os,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
T=os.environ['TMP']+'/'; SR=48000; RO="'''+R+'''"; X={r:sf.read(T+f't_{r}.wav')[0] for r in RO}; B=sf.read(os.environ['REST'])[0]/.6; N=len(B); W={r:np.zeros(N) for r in RO}
for who,sg,sp,st,en,g in '''+json.dumps(P,separators=(",",":"))+''':
    d=int((en-st)*SR); s=int(st*SR); pre=min(.09,sg[0][0]); s-=int(pre/sp*SR); d+=int(pre/sp*SR); y=[]
    for j,(a,b) in enumerate([[sg[0][0]-pre,sg[0][1]],*sg[1:]]):
        if j: y.append(np.zeros(int(.03*SR)))
        z=X[who][int(a*SR):int(b*SR)].copy(); k=int(.01*SR); z[:k]*=np.linspace(0,1,k); z[-k:]*=np.linspace(1,0,k); y.append(z)
    sf.write(T+'a.wav',np.concatenate(y),SR); subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',T+'a.wav','-af',f'rubberband=tempo={sp}:formant=preserved','-ar',str(SR),T+'b.wav'],check=True)
    z=sf.read(T+'b.wav')[0]; z=np.pad(z,(0,max(0,d-len(z))))[:d]; z=z/np.sqrt((z**2).mean()+1e-9)*.11*g; z=z[max(0,-s):]; s=max(0,s); W[who][s:s+len(z)]+=z[:N-s]
F=lambda x,f,t,o=2:sosfilt(butter(o,f,t,fs=SR,output='sos'),x); v=np.zeros(N)
for r in RO:
    if r=='N':
        V=F(W[r],75,'high'); e=np.sqrt(np.maximum(F(V**2,12,'low'),0)+1e-9); V=np.tanh(V*np.minimum(1,(.13/np.maximum(e,1e-4)))**.35*1.15); q=np.arange(int(.9*SR))/SR; ir=F(np.random.default_rng(3).standard_normal(len(q))*np.exp(-q*7.5),[250,5200],'band'); ir/=np.sqrt((ir**2).sum()); v+=(V+.05*fftconvolve(V,ir)[:N])*1.35
    else: v+=np.tanh(F(W[r],80,'high')*1.15)*1.45
m=B+v[:,None]; m=np.tanh(m*1.1)/1.1; m/=np.abs(m).max()/.92; sf.write(T+'m.wav',m,SR)
PY
ffmpeg -nostdin -y -v error -i "$TMP/m.wav" -af "loudnorm=I=-14:TP=-2:LRA=9,aresample=48000,alimiter=limit=0.8:level=false" -c:a aac -b:a 192k "$OUT/ton.m4a"''')
