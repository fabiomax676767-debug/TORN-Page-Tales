"""python3 voice.py <story-folder> [1|2]   Speaks every line, checks it with speech recognition, saves word timings."""
import re, json, sys, difflib, librosa
from vox import *; from kokoro_onnx import Kokoro
import importlib.util
STORY=os.path.abspath(sys.argv[1]); BUILD=os.environ.get("STUDIO_BUILD","/home/claude/build"); OUT=BUILD+"/"+os.path.basename(STORY)+"/"; os.makedirs(OUT,exist_ok=True); HERE=os.path.dirname(os.path.abspath(__file__))
_s=importlib.util.spec_from_file_location("story",STORY+"/story.py"); story=importlib.util.module_from_spec(_s); _s.loader.exec_module(story); P1,P2,ROLES=story.P1,story.P2,story.ROLES
from scipy.signal import butter,sosfilt
LANG=story.META.get("lang","en"); EN=LANG=="en"; SR=48000; asr=asr_(LANG); S3_=None if EN else super3_()
if EN: K=Kokoro(BUILD+"/models/kokoro-v1.0.onnx",BUILD+"/models/voices-v1.0.bin"); SU=super_(); PO=pocket_()
ref,rs=sf.read(HERE+"/narrator_ref.wav",dtype="float32")
say=lambda s:re.sub(r"\{([^|]*)\|[^}]*\}",r"\1",s)
def groups(s):  # [(display word, [spoken words])]
    out=[]
    for m in re.finditer(r"\{([^|]*)\|([^}]*)\}([.,?!]*)|(\S+)",s):
        out.append((m[2]+m[3],m[1].split()) if m[2] else (m[4],[m[4]]))
    return out
N_=lambda w:re.sub(r"[^a-z0-9äöüß]","",w.lower())
NUM={"911":["nine","one","one"],"9":["nine"],"1":["one"],"312":["three","twelve"],"14":["fourteen"],"1998":["nineteen","ninety","eight"],"98":["ninety","eight"],"19":["nineteen"],"3":["three"],"12":["twelve"],"okay":["ok"]}
if not EN: NUM={"911":["neun","elf"],"14":["vierzehn"],"312":["drei","uhr","zwölf"],"3":["drei"],"12":["zwölf"],"10":["zehn"],"1998":["neunzehnhundertachtundneunzig"],"110":["eins","eins","null"],"112":["eins","eins","zwei"],"2":["zwei"],"4":["vier"],"6":["sechs"],"20":["zwanzig"],"70":["siebzig"],"okay":["ok"]}
def heard(x,sr):
    y=librosa.resample(np.concatenate([np.zeros(int(.3*sr),np.float32),x,np.zeros(int(.4*sr),np.float32)]),orig_sr=sr,target_sr=16000); r=hear(asr,y,16000); W=[]
    for tk,ts in zip(r.tokens,r.timestamps):
        if tk.startswith((" ","▁")) or not W: W.append([tk.strip(" ▁"),ts-.3,ts-.3])
        else: W[-1][0]+=tk; W[-1][2]=ts-.3
    o=[]
    for w,a,b in W:
        for q in re.split(r"[-\s]",w):
            q=N_(q); 
            for z in NUM.get(q,[q] if q else []): o.append((z,a,b))
    return o,r.text
def score(txt,x,sr):
    h,t=heard(x,sr); a=[N_(w) for w in say(txt).replace("-"," ").split()]; b=[w for w,_,_ in h]
    if not EN: a="".join(a); b="".join(b)  # German compounds are often heard as two words
    return difflib.SequenceMatcher(None,a,b,autojunk=False).ratio(),h,t
def bnd(x,sr,th=.012):
    i=np.where(np.abs(x)>th*np.abs(x).max()*2)[0]; return x[max(0,i[0]-int(.02*sr)):i[-1]+int(.09*sr)]
def live(x,sr):
    y=librosa.resample(x,orig_sr=sr,target_sr=16000); f=librosa.yin(y,fmin=70,fmax=380,sr=16000,frame_length=1024,hop_length=256); e=librosa.feature.rms(y=y,frame_length=1024,hop_length=256)[0][:len(f)]; f=f[:len(e)][(e>.25*e.max())&(f[:len(e)]<370)&(f[:len(e)]>72)]
    if len(f)<10: return 0
    k=12*np.log2(f/np.median(f)); return float(k[np.abs(k)<14].std())
def narr(txt,seeds):
    best=None; n=len(say(txt).split())
    for sd in seeds:
        x,sr=say_pocket(PO,say(txt),ref,rs,temp=.75,seed=sd,steps=8); x=bnd(x,sr); s,h,t=score(txt,x,sr); rate=n/(len(x)/sr); q=s*10+min(live(x,sr),4)*.45-abs(rate-3.2)*.7
        if best is None or q>best[0]: best=(q,x,sr,s,t,rate)
        if s>=.999 and q>11.0: break
    return best[1:]
def kokoro(txt,R):
    x,sr=K.create(say(txt),voice=R["voice"],speed=R.get("speed",1.0),lang="en-us"); x=np.asarray(x,np.float32).ravel(); p=R.get("pitch",1.0)
    if p!=1: x=librosa.resample(x,orig_sr=int(sr*p),target_sr=sr)
    x=bnd(x,sr); s,h,t=score(txt,x,sr); return x,sr,s,t,0
def supert(txt,R):
    b=None
    for sp in(R.get("speed",1.0),R.get("speed",1.0)*1.08):
        x,sr=say_super(SU,say(txt),R["sid"],sp,16); x=bnd(x,sr); s,h,t=score(txt,x,sr)
        if b is None or s>b[2]: b=(x,sr,s,t,0)
    return b
def sing(x,sr,notes,beat=.40):
    """Turns one spoken word into sung notes (one per syllable): keeps the voice, replaces the pitch, stretches the vowels."""
    import pyworld as pw; nn={n:i for i,n in enumerate(("C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B"))}; hz=[440*2**((nn[n[:-1]]+12*(int(n[-1])+1)-69)/12) for n in notes]
    y=x.astype(np.float64); f,t=pw.harvest(y,sr,f0_floor=65,f0_ceil=500); sp=pw.cheaptrick(y,f,t,sr); ap=pw.d4c(y,f,t,sr); n=len(f); v=np.where(f>0)[0]; a,b=v[0],v[-1]; want=int((beat*len(notes)+.12)/.005); k=max(1.,want/max(1,b-a)); q=np.concatenate([np.arange(0,a),np.linspace(a,b,int((b-a)*k)),np.arange(b,n)]); i=np.clip(np.round(q).astype(int),0,n-1)
    m=len(i); A=a; B=a+int((b-a)*k); u=np.clip((np.arange(m)-A)/max(1,B-A),0,.999)*len(notes); g=np.array([hz[int(z)] for z in u]); g=np.convolve(np.pad(g,(8,8),'edge'),np.ones(17)/17,'valid'); tt=np.arange(m)*.005; g*=1+.012*np.sin(2*np.pi*5.4*tt)*np.clip((tt-.25)/.2,0,1); F=np.where(f[i]>0,g,0.)
    return pw.synthesize(F,sp[i].copy(order="C"),ap[i].copy(order="C"),sr).astype(np.float32)
def german(txt,R):
    """Several takes with Supertonic 3; keeps the clear, lively one with a natural pace."""
    best=None; n=len(re.sub(r"[^a-zäöüß]","",say(txt).lower())); want=R.get("pace",14.0); p=R.get("pitch",1.0)
    import hashlib; ck=OUT+"take_"+hashlib.md5(json.dumps([txt,R,LANG],sort_keys=True).encode()).hexdigest()[:12]+".npz"
    if os.path.exists(ck): z=np.load(ck,allow_pickle=True); return z["x"],int(z["sr"]),float(z["s"]),str(z["t"]),float(z["rate"])
    for k in range(R.get("takes",4)):
        x,sr=say_super(S3_,say(txt),R["sid"],R.get("speed",1.0)*(1,1.04,.97,1.02,.99,1.05,.95)[k%7],10,LANG)
        if p!=1: x=librosa.resample(x,orig_sr=int(sr*p),target_sr=sr)
        x=bnd(x,sr); s,h,t=score(txt,x,sr); rate=n/(len(x)/sr); q=s*12+min(live(x,sr),5)*.35-abs(rate-want)*.18
        if best is None or q>best[0]: best=(q,x,sr,s,t,rate)
    if R.get("notes"): best=(best[0],bnd(sing(best[1],best[2],R["notes"]),best[2]),*best[2:])
    np.savez(ck,x=best[1],sr=best[2],s=best[3],t=best[4],rate=best[5]); return best[1:]
def speak(txt,R): return german(txt,R) if not EN else narr(txt,range(1,9)) if R["engine"]=="pocket" else kokoro(txt,R) if R["engine"]=="kokoro" else supert(txt,R)
def words(txt,x,sr):
    g=groups(txt); h,_=heard(x,sr); A=[N_(w) for _,ws in g for w in ws]; own=[i for i,(_,ws) in enumerate(g) for w in ws]; B=[w for w,_,_ in h]; T=[None]*len(A); D=len(x)/sr
    for m in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
        for k in range(m.size): T[m.a+k]=h[m.b+k][1]
    if T[0] is None: T[0]=0.0
    T[0]=min(T[0],.08); kn=[i for i,v in enumerate(T) if v is not None]; T=list(np.interp(range(len(A)+1),kn+[len(A)],[T[i] for i in kn]+[D-.05])); st=[]
    for i in range(len(g)): st.append(T[own.index(i)])
    st.append(D-.05); return [(g[i][0],max(0,st[i]-.03),max(st[i]+.05,st[i+1]-.03)) for i in range(len(g))]
for name,P in(("1",P1),("2",P2)):
    if len(sys.argv)>2 and sys.argv[2]!=name: continue
    t=.10; tr={k:[] for k in ROLES}; meta=[]
    for who,txt,p,tag in P:
        x,sr,s,h,rate=speak(txt,ROLES[who]); w=words(txt,x,sr); y=librosa.resample(x,orig_sr=sr,target_sr=SR); y=y/np.sqrt((y**2).mean()+1e-9)*.11; d=len(y)/SR
        tr[who].append((t,y)); meta.append(dict(who=who,text=txt,start=round(t,3),end=round(t+d,3),tag=tag,words=[(a,round(t+b,3),round(t+c,3)) for a,b,c in w])); print(f"{t:6.2f}-{t+d:6.2f} {who} {'OK ' if s>=.93 else 'BAD'} {s:.2f} {h}",flush=True); t+=d+p
    n=int((t+4)*SR)
    for k in tr:
        o=np.zeros(n,np.float32)
        for a,y in tr[k]: i=int(a*SR); o[i:i+len(y)]+=y
        sf.write(OUT+f"v{name}_{k}.wav",o,SR,subtype="FLOAT")
    json.dump(dict(dur=t,lines=meta),open(OUT+f"v{name}.json","w"),indent=1); print("PART",name,"speech ends at",round(t,2),"s",flush=True)
