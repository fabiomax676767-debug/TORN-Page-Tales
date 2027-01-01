"""python3 audio.py <story-folder> <1|2>   Mixes voices, music and effects."""
import sys, os, json, numpy as np, soundfile as sf, importlib.util
STORY=os.path.abspath(sys.argv[1]); BUILD=os.environ.get("STUDIO_BUILD","/home/claude/build"); OUT=BUILD+"/"+os.path.basename(STORY)+"/"
_s=importlib.util.spec_from_file_location("story",STORY+"/story.py"); story=importlib.util.module_from_spec(_s); _s.loader.exec_module(story)
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve
part=sys.argv[2]; T=json.load(open(OUT+f"tl{part}.json")); SR=48000; N=int(T["total"]*SR); r=np.random.default_rng(3); t=np.arange(N)/SR; c,st,en,END=T["c"],T["st"],T["en"],T["end"]
bp=lambda x,a,b,o=2: sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x); lp=lambda x,f,o=2: sosfilt(butter(o,f,'low',fs=SR,output='sos'),x); hp=lambda x,f,o=2: sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
nz=lambda n:r.standard_normal(n)
def env(pts): return np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
def add(b,x,at,g=1.0):
    i=int(at*SR); 
    if i<0 or i>=len(b): return
    k=min(len(x),len(b)-i); b[i:i+k]+=x[:k]*g
V=np.zeros(N); _v,_=sf.read(OUT+f"v{part}_N.wav"); V[:min(N,len(_v))]=_v[:N]; V=hp(V,75); e=np.sqrt(np.maximum(lp(V**2,12),0)+1e-9); V*=np.minimum(1,(0.13/np.maximum(e,1e-4)))**.35; V=np.tanh(V*1.15)
ir=nz(int(.9*SR))*np.exp(-np.arange(int(.9*SR))/SR*7.5); ir=bp(ir,250,5200); ir/=np.sqrt((ir**2).sum()); room=lambda x,g:x+g*fftconvolve(x,ir)[:len(x)]
bed=np.zeros(N); w=nz(N); lfo=lambda f,p=0:.5+.5*np.sin(2*np.pi*f*t+p)
wind=bp(w,180,700)*(.35+.65*lfo(.13)*lfo(.31,1))+.35*bp(w,700,1500)*lfo(.21,2)**2; sea=lp(nz(N),420)*(.25+.75*lfo(.14,1)**2); rain=hp(nz(N),2600)*.5+bp(nz(N),500,1800)*.25
def lv(segs,base):  # segs: (start,end,level)
    p=[(0,base)]
    for a,b,l in segs: p+=[(max(0,a-.05),p[-1][1]),(a+.25,l),(b-.05,l),(b+.25,base)]
    p.sort(key=lambda q:q[0]); return env(p+[(T["total"],p[-1][1])])
fx=np.zeros(N)
def drone(fs,g): 
    o=np.zeros(N)
    for k,f in enumerate(fs): o+=(np.sin(2*np.pi*f*t+k)+.6*np.sin(2*np.pi*f*1.004*t)+.25*np.sin(2*np.pi*2*f*t))*(.6+.4*lfo(.07+.02*k,k))/(1+k*.35)
    return lp(o,900)*g
def pluck(f,L=2.6): n=np.arange(int(L*SR))/SR; return (np.sin(2*np.pi*f*n)*np.exp(-n*2.6)+.45*np.sin(2*np.pi*f*2.76*n)*np.exp(-n*6)+.2*np.sin(2*np.pi*f*5.4*n)*np.exp(-n*12))*np.minimum(1,n*400)
def knock(): n=np.arange(int(.5*SR))/SR; return (np.sin(2*np.pi*(92*n+1.1*np.exp(-n*40)))*np.exp(-n*17)+.7*np.sin(2*np.pi*187*n)*np.exp(-n*26)+.35*np.sin(2*np.pi*410*n)*np.exp(-n*45)+.5*lp(nz(len(n)),1400)*np.exp(-n*70))
def sub(f=48,L=1.8): n=np.arange(int(L*SR))/SR; return np.sin(2*np.pi*(f*n+3*np.exp(-n*9)))*np.exp(-n*2.4)*np.minimum(1,n*200)
def heart(a,b,g0,g1,bpm=66):
    x=a
    while x<b:
        g=g0+(g1-g0)*(x-a)/max(.1,b-a)
        for d,k in((0,1),(.26,.7)): n=np.arange(int(.22*SR))/SR; add(fx,np.sin(2*np.pi*(52*n+.5*np.exp(-n*40)))*np.exp(-n*20),x+d,g*k)
        x+=60/bpm
def flip(at,g=.10): n=int(.16*SR); q=np.arange(n)/n; add(fx,bp(nz(n),900,6000)*np.sin(np.pi*q)**2*(1-q),at-.03,g)
def match(at): 
    n=int(.7*SR); q=np.arange(n)/SR; add(fx,(bp(nz(n),1800,9000)*np.where(q<.12,q/.12,np.exp(-(q-.12)*6))+.5*bp(nz(n),200,900)*np.exp(-np.abs(q-.18)*9)),at,.34)
def crackle(a,b,g): 
    n=int((b-a)*SR); x=np.zeros(n); k=r.random(n)<.0006; x[k]=r.uniform(-1,1,k.sum()); add(fx,bp(x,900,7000)*6+bp(nz(n),120,420)*.10,a,g)
def scratch(a,b,g=.05): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),2200,7500)*np.clip(np.sin(2*np.pi*4.6*q+1.2*np.sin(2*np.pi*1.7*q))+.35,0,1)*np.minimum(1,np.minimum(q,q[::-1])*20),a,g)
def slide(at,L=1.1,g=.12): n=int(L*SR); q=np.arange(n)/n; add(fx,bp(nz(n),500,3800)*np.sin(np.pi*q)**1.2*(.7+.3*np.sin(2*np.pi*13*q*L)),at,g)
def rip(at,g=.5): 
    n=int(.62*SR); q=np.arange(n)/n; k=np.repeat(r.random(n//160+1),160)[:n]**2; add(fx,bp(nz(n),700,9500)*(.35+k*1.3)*np.minimum(1,q*14)*(1-q)**.6,at,g)
TG=T["tags"]; W=T["words"]; nn=lambda s:"".join(ch for ch in s.lower() if ch.isalnum())
ALIAS=story.META.get("alias",{})
def wt(tag,word,nth=0):
    word,nth=ALIAS.get(f"{tag}:{word}:{nth}",(word,nth)); return [w for w in W[TG[tag]] if nn(w[0])==word][nth][1]
C=lambda tag:c[TG[tag]]; E=lambda tag:en[TG[tag]]; S=lambda tag:st[TG[tag]]
def load(k): x,_=sf.read(OUT+f"v{part}_{k}.wav"); o=np.zeros(N); o[:min(N,len(x))]=x[:N]; return o
gate=lambda x:np.convolve((np.abs(x)>.003).astype(float),np.ones(int(.12*SR))/int(.12*SR),'same').clip(0,1)
def phone(x): return room(np.tanh(bp(x,320,3300,3)*3.2)*.55+bp(nz(N),500,3000)*.012*gate(x)**.5,.10)
def radio(x): return np.tanh(bp(x,420,2700,3)*6)*.42+bp(nz(N),600,3500)*.03*(gate(x)>.02)
def plain(x): return np.tanh(hp(x,80)*1.15)
def wall(x): return room(lp(np.tanh(x*2),900)*.9,.35)
CH=np.zeros(N)
for _k,_R in story.ROLES.items():
    if _k!="N": CH+={"phone":phone,"radio":radio,"wall":wall}.get(_R.get("fx"),plain)(load(_k))
def sq(at,g=.16): n=int(.09*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),700,4200)*np.exp(-q*18),at,g); add(fx,np.sin(2*np.pi*1350*q[:int(.05*SR)])*.4,at,g*.5)
VO=V+CH*1.05
def hit(at,g=1.0): 
    n=int(1.6*SR); q=np.arange(n)/SR; x=np.sin(2*np.pi*(43*q+2.6*np.exp(-q*13)))*np.exp(-q*3.0)+.35*lp(nz(n),900)*np.exp(-q*22); add(fx,x,at,.62*g)
def slap(at,g=.45): n=int(.22*SR); q=np.arange(n)/SR; add(fx,(np.sin(2*np.pi*(110*q+.7*np.exp(-q*50)))*np.exp(-q*24)+.8*bp(nz(n),400,5200)*np.exp(-q*48)),at,g)
def click(at,g=.3): n=int(.03*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),1200,7000)*np.exp(-q*220),at,g); add(fx,np.sin(2*np.pi*900*q)*np.exp(-q*160),at+.045,g*.6)
def tone(at,L,fs,g): n=int(L*SR); q=np.arange(n)/SR; e=np.minimum(1,np.minimum(q,q[::-1])*200); add(fx,sum(np.sin(2*np.pi*f*q) for f in fs)*e/len(fs),at,g)
def riser(a,b,g=.4): n=int((b-a)*SR); q=np.arange(n)/n; add(fx,(np.sin(2*np.pi*np.cumsum(70+260*q**2)/SR)*.5+bp(nz(n),500,6000)*.5)*q**2.4,a,g)
def tick(at,g=.35): n=int(.05*SR); q=np.arange(n)/SR; add(fx,(np.sin(2*np.pi*2100*q)+.6*np.sin(2*np.pi*3300*q))*np.exp(-q*140),at,g)
# music: a pulsing low line that tightens with the story
BPM=108; st8=60/BPM/2; RO={"i":73.42,"VI":58.27,"iv":49.0,"V":55.0}; seq=["i","i","VI","i","i","iv","VI","V"]
pul=np.zeros(N); hat=np.zeros(N); k=0; x=0.0
while x<T["total"]-.1:
    f=RO[seq[(k//8)%8]]; n=int(st8*.95*SR); q=np.arange(n)/SR; y=(np.sign(np.sin(2*np.pi*f*q))*.5+np.sin(2*np.pi*f*q)+.4*np.sin(2*np.pi*2*f*q))*np.exp(-q*9)*np.minimum(1,q*300)*(1 if k%2==0 else .62); add(pul,y,x)
    if k%2==1: m=int(.05*SR); add(hat,hp(nz(m),6000)*np.exp(-np.arange(m)/SR*90),x)
    k+=1; x+=st8
pul=lp(pul,420); pad=drone((146.8,220,174.6),1); low=drone((73.4,110,146.8),1)
def pts(d): 
    p=[(0,d[0][1])]
    for a,l in d: p+=[(max(0,a-.04),p[-1][1]),(a+.12,l)]
    return env(p+[(T["total"],p[-1][1])])
PH=[]
exec(compile(open(STORY+'/sound.py').read(),'sound.py','exec'))
for a,b in PH: q=env([(0,0),(a,0),(a+.06,1),(b-.06,1),(b,0),(T["total"],0)]); fx+=bp(nz(N),400,3200)*q*.006
e=np.sqrt(np.maximum(lp(VO**2,6),0)+1e-9); duck=1-.55*np.clip(e*7,0,1)
bed=pul*mu*.13+hat*ht*.035+dr*.05; wide=np.roll(dr,int(.013*SR))*.02
mix=room(V,.05)*1.35+CH*1.45+bed*duck+fx*(.55+.35*duck)
if os.environ.get("STEM"):  # everything except the voices, ducked under them: for voices that are mixed in somewhere else (see GUIDE, ElevenLabs)
    b_=bed*duck+fx*(.55+.35*duck); k_=int(.45*SR); f_=np.ones(N); f_[-k_:]=np.linspace(1,0,k_); sf.write(OUT+f"stem{part}.wav",np.stack([(b_+wide*duck)*f_,(b_-wide*duck)*f_],1).astype("float32"),SR,subtype="FLOAT"); print("stem peak",round(float(np.abs(b_).max()),3))
if os.environ.get("LEAVE"):  # LEAVE=E or LEAVE=JNP: the whole mix except the voices of these roles (still ducked under them), 0.6 loud. They are added in the ElevenLabs sandbox by eleven/remote.py
    q_=os.environ["LEAVE"]; v_=CH-sum({"phone":phone,"radio":radio,"wall":wall}.get(story.ROLES[z].get("fx"),plain)(load(z)) for z in q_ if z!="N"); m_=room(V,.05)*1.35*("N" not in q_)+v_*1.45+bed*duck+fx*(.55+.35*duck); k_=int(.45*SR); f_=np.ones(N); f_[-k_:]=np.linspace(1,0,k_); z_=np.stack([(m_+wide*duck)*f_,(m_-wide*duck)*f_],1)*.6; sf.write(OUT+f"rest{part}.flac",z_,SR,subtype="PCM_24"); print("rest peak",round(float(np.abs(z_).max()),3))
f=np.ones(N); k=int(.45*SR); f[-k:]=np.linspace(1,0,k); L=(mix+wide*duck)*f; R=(mix-wide*duck)*f; o=np.stack([L,R],1); o=np.tanh(o*1.1)/1.1; o/=max(1e-6,np.abs(o).max())/.92
sf.write(OUT+f"audio{part}.wav",o,SR)
r=lambda x,a,b:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
print(part,"voice",round(r(VO*1.35,0,END),1),"bed",round(r(bed*duck,0,END),1),"fx",round(r(fx,0,END),1))
