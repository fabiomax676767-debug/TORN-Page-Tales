"""python3 render.py <story-folder> <1|2> [t1 t2 ...]   With times: draws a contact sheet of those seconds. Without: renders the silent video."""
import sys, json, subprocess, os, importlib.util
from sets import *
import soundfile as sf
from brand import mark
FPS=30; STORY=os.path.abspath(sys.argv[1]); part=sys.argv[2]; _r=[x for x in sys.argv[3:] if x.startswith("range=")]; test=[float(x) for x in sys.argv[3:] if not x.startswith("range=")]
OUT=BUILD+"/"+os.path.basename(STORY)+"/"; _s=importlib.util.spec_from_file_location("story",STORY+"/story.py"); story=importlib.util.module_from_spec(_s); _s.loader.exec_module(story)
D=json.load(open(OUT+f"v{part}.json")); LN=D["lines"]; st=[l["start"] for l in LN]; en=[l["end"] for l in LN]
def P(t,a,b): return max(0.,min(1.,(t-a)/(b-a)))
def cut(i): return 0 if i==0 else max(en[i-1]+.02,st[i]-.14)
C=lambda t,a,b,z0,z1,x0=0,x1=0,y0=0,y1=0:(lambda p:(x0+(x1-x0)*p,y0+(y1-y0)*p,z0+(z1-z0)*p))(P(t,a,b))
def shock(t,ts): return sum(math.exp(-(t-k)*16) for k in ts if 0<=t-k<.4)

c=[cut(i) for i in range(len(LN))]; TG={l["tag"]:i for i,l in enumerate(LN)}; WD=[l["words"] for l in LN]
ALIAS=story.META.get("alias",{}); DEU=story.META.get("lang")=="de"
import eng; eng.SIGNS.update(story.META.get("signs",{}))
def wt(tag,word,nth=0):
    word,nth=ALIAS.get(f"{tag}:{word}:{nth}",(word,nth))
    k=[w for w in WD[TG[tag]] if N_(w[0])==word]; return k[nth][1]
N_=lambda s:"".join(ch for ch in s.lower() if ch.isalnum())
def envl(k):
    x,sr=sf.read(OUT+f"v{part}_{k}.wav",dtype="float32"); h=sr//60; e=np.array([np.abs(x[i:i+h]).max() for i in range(0,len(x),h)]); e=e/max(e.max(),1e-6); return lambda t:float(e[min(len(e)-1,max(0,int(t*60)))])**.8*.85+.03
def shk(t,t0,a=16,d=5):
    if t<t0: return (0,0)
    k=a*math.exp(-(t-t0)*d); r=np.random.default_rng(int(t*30)); return (r.uniform(-1,1)*k,r.uniform(-1,1)*k)
def cam(t,a,b,z0,z1,x0=0,x1=0,y0=0,y1=0,punch=None):
    p=P(t,a,b); z=z0+(z1-z0)*p; x=x0+(x1-x0)*p; y=y0+(y1-y0)*p
    z+=.05*math.exp(-(t-a)*9)
    for q in(punch or []):
        if t>=q: z+=.10*ease((t-q)/.12); s=shk(t,q); x+=s[0]; y+=s[1]
    return (x,y,z)
class LZ:
    def __init__(s,fn): s.fn=fn; s.o=None
    def __call__(s):
        if s.o is None: s.o=s.fn()
        return s.o
exec(compile(open(STORY+'/direct.py').read(),'direct.py','exec'))
# captions: short phrases on torn strips
caps=[]; WHO=[]
EM=story.EMPHASIS
def balance(ws,mx=19):
    n=len(ws); ln=lambda i,j:len(" ".join(x[0] for x in ws[i:j])); INF=1e9; best=[(0,0,[])]+[(INF,0,[])]*n; tgt=13
    for j in range(1,n+1):
        for i in range(j):
            q=ln(i,j)
            if q>mx and j-i>1: continue
            k=best[i][0]+(q-tgt)**2+(60 if j-i==1 and n>1 else 0)
            if k<best[j][0]: best[j]=(k,0,best[i][2]+[(i,j)])
    return [ws[i:j] for i,j in best[n][2]]
for l in LN:
    caps_who=l["who"]; k0=len(caps); cl=[];cur=[]
    for wd in l["words"]:
        cur.append(wd)
        if wd[0][-1] in ".,:?!": cl.append(cur);cur=[]
    if cur: cl.append(cur)
    k=0
    while k<len(cl)-1:
        t2=" ".join(x[0] for x in cl[k]+cl[k+1])
        if len(t2)<=17 and (cl[k][-1][0][-1]==',' ): cl[k]=cl[k]+cl[k+1]; del cl[k+1]
        else: k+=1
    for q in cl: caps+=balance(q)
    WHO+=[caps_who]*(len(caps)-k0)
CAP=[]
for i,q in enumerate(caps):
    txt=" ".join(x[0] for x in q).strip(" ,"); a=q[0][1]-.04; b=(caps[i+1][0][1]-.04) if i+1<len(caps) and caps[i+1][0][1]-q[-1][2]<.45 else q[-1][2]+.28
    fs=88 if len(txt)<=13 else 76 if len(txt)<=17 else 66
    r=np.random.default_rng(i); w=WHO[i]; low="".join(ch for ch in txt.lower() if ch.isalnum() or ch==" "); em=any(e in low for e in EM); cs=story.ROLES[w].get("caption"); pc_,cc_=(hexc(cs[0]),hexc(cs[1])) if cs else (RED,BONE) if em else (BONE,INK)
    CAP.append((a,b,stripe_text(txt,int(fs*(1.12 if em or w!="N" else 1)),col=cc_,paper=pc_,cx=W/2-10,cy=1345,seed=500+i),float(r.uniform(-2.2,2.2)),txt))
SINGLE=story.META.get("single",False)
TAG=stripe_text((f"TEIL {part} VON 2" if DEU else f"PART {part} OF 2"),34,col=BONE,paper=RED,cx=W/2,cy=176,px=24,py=14,seed=9)
# end card
card=np.zeros((H,W,3),np.uint8); blit(card,gradpaper(RED,RED*.72,700) if part=="1" and not SINGLE else gradpaper(NAVY,DARK*1.6,700))
def cardlines(ls):
    for s,fs,y,cc,pp in ls: blit(card,stripe_text(s,fs,col=cc,paper=pp,cx=W/2,cy=y,seed=int(y)),rot=-1.5)
for L in mark(W/2,560,250): blit(card,L)
if part=="1" and not SINGLE: cardlines([("TEIL 2" if DEU else "PART 2",170,985,INK,BONE),(story.META["teaser"],62,1190,BONE,INK)])
else: cardlines([("TORN PAGE",128,960,INK,BONE),("TALES",128,1140,INK,LAMP),(("Jeden Tag neue Storys" if DEU else "A new story every day" if SINGLE else "Stories in two parts"),54,1330,BONE,INK)])
r=np.random.default_rng(77); EY=np.linspace(-20,H+20,130); EX=W/2+60*np.sin(EY/210)+np.convolve(r.uniform(-70,70,130),np.ones(3)/3,'same')
sheets=None
VIG=np.zeros((H,W),np.float32); yy,xx=np.mgrid[0:H,0:W]; VIG=1-.34*np.clip(np.hypot((xx-W/2)/(W*.78),(yy-H*.47)/(H*.62))-.45,0,1)**1.5; VIG=(np.repeat(VIG[...,None],3,2)*255).astype(np.uint8)
GR=[(np.random.default_rng(k).normal(0,5.5,(H,W)).astype(np.float32)) for k in range(4)]; GP=[np.repeat(np.clip(g,0,30).astype(np.uint8)[...,None],3,2) for g in GR]; GN=[np.repeat(np.clip(-g,0,30).astype(np.uint8)[...,None],3,2) for g in GR]
CUTS=sorted(c[1:]+EXTRA)
def body(t):
    f=np.zeros((H,W,3),np.uint8); seg(f,t); return f
def frame(t):
    global sheets
    if t<END: f=body(t)
    else:
        if sheets is None:
            b=body(END-1e-3); g=np.dstack([b,np.full((H,W),255,np.uint8)]); o=[]
            for sd in(0,1):
                m=np.zeros((H,W),np.uint8); pts=np.stack([EX+(14 if sd==0 else 0),EY],1); poly=np.vstack([pts,[(-50,H+20),(-50,-20)] if sd==0 else [(W+50,H+20),(W+50,-20)]]); fill(m,poly)
                m2=np.zeros((H,W),np.uint8); pts=np.stack([EX+(-6 if sd==0 else 6)+np.random.default_rng(5+sd).uniform(-9,9,len(EY)),EY],1); fill(m2,np.vstack([pts,[(-50,H+20),(-50,-20)] if sd==0 else [(W+50,H+20),(W+50,-20)]]))
                im=np.where(m2[...,None]>127,b,np.array([240,250,255],np.uint8)); a=(m.astype(np.float32)/255)[...,None]; o.append(Layer(np.dstack([(im*a).astype(np.uint8),m]),0,0))
            sheets=o
        p=P(t,END,END+.62); e=p*p*(3-2*p); f=card.copy(); z=1+.03*P(t,END,TOT)
        f=cv2.warpAffine(f,np.float32([[z,0,(1-z)*W/2],[0,z,(1-z)*800]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        if p<1: blit(f,sheets[0],-760*e,40*e,1,5*e,(0,H)); blit(f,sheets[1],760*e,70*e,1,-6*e,(W,H))
    f=cv2.multiply(f,VIG,scale=1/255)
    if t<END:
        if not SINGLE: blit(f,TAG,rot=-1.2)
        for a,b,L,ro,_ in CAP:
            if a<=t<b: q=min(1,(t-a)/.11); blit(f,L,0,(1-q)*16,.90+.10*q+.03*math.sin(math.pi*q),ro,al=min(1,.35+q))
    k=int(t*10)%4; f=cv2.subtract(cv2.add(f,GP[k]),GN[k]); return f
json.dump(dict(cuts=CUTS,tags=TG,words=WD,end=END,total=TOT,c=c,st=st,en=en,caps=[(a,b,x) for a,b,_,_,x in CAP]),open(OUT+f"tl{part}.json","w"))
if test:
    im=[cv2.resize(frame(t),(360,640),interpolation=cv2.INTER_AREA) for t in test]
    n=6; im+= [np.zeros_like(im[0])]*((-len(im))%n); cv2.imwrite(OUT+f"test{part}.jpg",np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)]))
    print("TOT",TOT,[x[4] for x in CAP]); sys.exit()
N=int(round(TOT*FPS)); a0,a1=(0,N) if not _r else [min(N,int(round(float(q)*FPS))) for q in _r[0][6:].split(",")]; tmp=OUT+f"tmp{part}_{a0}.mp4"; final=OUT+(f"video{part}.mp4" if not _r else f"video{part}_{a0:05d}.mp4"); ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-g","60","-threads","1",tmp],stdin=subprocess.PIPE)
for i in range(a0,a1): ff.stdin.write(cv2.cvtColor(frame(i/FPS),cv2.COLOR_BGR2RGB).tobytes())
ff.stdin.close(); assert ff.wait()==0; os.rename(tmp,final); print(final,"done",a1-a0)
