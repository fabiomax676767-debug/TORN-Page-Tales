import numpy as np, cv2, ctypes, math, os
ROOT=os.path.dirname(os.path.abspath(__file__)); BUILD=os.environ.get('STUDIO_BUILD','/home/claude/build')
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
W,H=1080,1920
_l=ctypes.CDLL(BUILD+"/blend.so"); _u=np.ctypeslib.ndpointer(np.uint8)
def over(d,s,al=1.0):
    if d.size==0: return
    _l.over(ctypes.c_void_p(d.ctypes.data),ctypes.c_void_p(s.ctypes.data),d.shape[1],d.shape[0],d.strides[0],s.strides[0],int(round(al*256)))
def hexc(h): h=h.lstrip('#'); return np.array([int(h[4:6],16),int(h[2:4],16),int(h[0:2],16)],np.float32)
INK,NAVY,TEAL,FOAM,BONE,LAMP,RED,DARK=map(hexc,["0E1A2B","17324D","1F5A6B","86B7B4","EFE7D6","FFC845","D9412B","070D17"])
rng0=np.random.default_rng(7)
def _tex(n=2048):
    r=rng0; a=np.zeros((n,n),np.float32)
    for s,w in((1,.5),(3,.5),(9,.45),(60,.5)):
        m=max(2,n//s); a+=w*cv2.resize(r.standard_normal((m,m)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)
    f=np.zeros((n,n),np.float32)
    for _ in range(650):
        x,y=r.integers(0,n,2); th=r.uniform(0,6.28); L=r.uniform(8,34); cv2.line(f,(int(x),int(y)),(int(x+L*math.cos(th)),int(y+L*math.sin(th))),float(r.choice([-1,1])),1,cv2.LINE_AA)
    return np.clip(a+f*.7,-3,3)
_a=_tex(1024); TEX=np.block([[_a,_a[:,::-1]],[_a[::-1],_a[::-1,::-1]]])
class Layer:
    def __init__(s,img,x,y): s.img=np.ascontiguousarray(img); s.x=float(x); s.y=float(y); s.h,s.w=img.shape[:2]
    def cx(s): return s.x+s.w/2
    def cy(s): return s.y+s.h/2
def noise1(n,step,r):
    m=max(4,int(n/step)+3); k=r.uniform(-1,1,m); k[-1]=k[0]; return np.interp(np.linspace(0,m-1,n),np.arange(m),k)
def smooth(P,k=14):
    P=np.asarray(P,float); n=len(P); out=[]
    for i in range(n):
        p0,p1,p2,p3=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]
        for t in np.linspace(0,1,k,endpoint=False):
            out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    return np.array(out)
def dens(P,step=5):
    P=np.asarray(P,float); out=[]
    for i in range(len(P)):
        a,b=P[i],P[(i+1)%len(P)]; m=max(1,int(np.hypot(*(b-a))/step)); out+= [a+(b-a)*t for t in np.linspace(0,1,m,endpoint=False)]
    return np.array(out)
def fill(mask,P): cv2.fillPoly(mask,[np.round(P*16).astype(np.int32)],255,cv2.LINE_AA,4)
def grain(col,h,w,r,amt=.05):
    oy,ox=r.integers(0,2048-1,2); t=np.take(np.take(TEX,(np.arange(h)+oy)%2048,0),(np.arange(w)+ox)%2048,1)
    c=np.asarray(col,np.float32)
    if c.ndim==1: c=np.broadcast_to(c,(h,w,3))
    return np.clip(c*(1+amt*t[...,None])+t[...,None]*2.2,0,255)
def torn(P,col,seed=0,rim=9,amp=4,shadow=(8,14,16,.5),rimcol=BONE,gr=.05,paint=None,step=5):
    r=np.random.default_rng(seed); P=dens(P,step); n=len(P)
    T=np.roll(P,-2,0)-np.roll(P,2,0); N=np.stack([T[:,1],-T[:,0]],1); N/=np.maximum(np.hypot(N[:,0],N[:,1]),1e-6)[:,None]
    x,y=P[:,0],P[:,1]; A=np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y); N*= 1 if A>0 else -1
    d=noise1(n,9,r)*amp*.6+noise1(n,3,r)*amp*.35+noise1(n,1,r)*amp*.2
    Q=P+N*d[:,None]; rw=rim*np.clip(.55+.75*noise1(n,7,r)+.35*noise1(n,1.6,r),.05,1.6)
    R=Q+N*rw[:,None]
    pad=int(rim*2+shadow[2]*2+max(abs(shadow[0]),abs(shadow[1]))+6)
    x0,y0=np.floor(R.min(0)-pad); x1,y1=np.ceil(R.max(0)+pad); x0=max(x0,-420);y0=max(y0,-420);x1=min(x1,W+420);y1=min(y1,H+420)
    w,h=int(x1-x0),int(y1-y0); o=np.array([x0,y0])
    mt=np.zeros((h,w),np.uint8); fill(mt,Q-o); mr=mt.copy()
    if rim>0: mr[:]=0; fill(mr,R-o)
    a_t=mt.astype(np.float32)/255; a_r=np.maximum(mr.astype(np.float32)/255,a_t)
    c=grain(col,h,w,r,gr)
    if paint is not None: c=paint(c,x0,y0)
    rc=grain(rimcol,h,w,r,.07); rgb=rc*(1-a_t[...,None])+c*a_t[...,None]
    out=np.zeros((h,w,4),np.float32); out[...,:3]=rgb*a_r[...,None]; out[...,3]=a_r*255
    if shadow[3]>0:
        q=4; sm=cv2.resize(mr,(max(1,w//q),max(1,h//q)),interpolation=cv2.INTER_AREA); M=np.float32([[1,0,shadow[0]/q],[0,1,shadow[1]/q]])
        sm=cv2.warpAffine(sm,M,(sm.shape[1],sm.shape[0])); sm=cv2.GaussianBlur(sm,(0,0),shadow[2]/q); sm=cv2.resize(sm,(w,h),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255*shadow[3]
        out[...,3]=255*(a_r+sm*(1-a_r))
    return Layer(np.clip(out,0,255).astype(np.uint8),x0,y0)
def rect(x,y,w,h): return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
def ell(cx,cy,rx,ry,n=60): t=np.linspace(0,2*np.pi,n,endpoint=False); return np.stack([cx+rx*np.cos(t),cy+ry*np.sin(t)],1)
def glow(cx,cy,R,col,k=1.0):
    q=4; n=int(2*R/q); yy,xx=np.mgrid[0:n,0:n]; d=np.hypot(xx-n/2,yy-n/2)/(n/2); g=np.clip(1-d,0,1)**2.2*k
    im=cv2.resize((g[...,None]*col).astype(np.float32),(n*q,n*q)); im=im+np.random.default_rng(1).uniform(-.5,.5,im.shape); return (np.clip(im,0,255).astype(np.uint8),int(cx-R),int(cy-R))
def addglow(f,g,tx=0,ty=0,k=1.0):
    im,x,y=g; x=int(x+tx);y=int(y+ty); h,w=im.shape[:2]; X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0: return
    s=im[Y0-y:Y1-y,X0-x:X1-x]; r=f[Y0:Y1,X0:X1]
    if k<.999: s=cv2.convertScaleAbs(s,alpha=k)
    cv2.add(r,np.ascontiguousarray(s),dst=r)
def blit(f,L,tx=0,ty=0,s=1.0,rot=0,piv=None,al=1.0,sx=1.0,sy=1.0):
    if al<=.003: return
    if piv is None: piv=(L.cx(),L.cy())
    c,sn=math.cos(math.radians(rot)),math.sin(math.radians(rot)); a,b=c*s*sx,-sn*s*sy; d,e=sn*s*sx,c*s*sy
    ox=piv[0]+tx+a*(L.x-piv[0])+b*(L.y-piv[1]); oy=piv[1]+ty+d*(L.x-piv[0])+e*(L.y-piv[1])
    xs=[ox,ox+a*L.w,ox+b*L.h,ox+a*L.w+b*L.h]; ys=[oy,oy+d*L.w,oy+e*L.h,oy+d*L.w+e*L.h]
    X0,Y0=max(0,int(min(xs))-1),max(0,int(min(ys))-1); X1,Y1=min(f.shape[1],int(max(xs))+2),min(f.shape[0],int(max(ys))+2)
    if X1<=X0 or Y1<=Y0: return
    if abs(rot)<1e-6 and abs(a-1)<1e-6 and abs(e-1)<1e-6 and abs(ox-round(ox))<1e-3 and abs(oy-round(oy))<1e-3:
        ix,iy=round(ox),round(oy); src=L.img[max(0,-iy):,max(0,-ix):]; X0,Y0=max(0,ix),max(0,iy); X1=min(f.shape[1],X0+src.shape[1]);Y1=min(f.shape[0],Y0+src.shape[0])
        if X1<=X0 or Y1<=Y0: return
        over(f[Y0:Y1,X0:X1],src[:Y1-Y0,:X1-X0],al); return
    M=np.float32([[a,b,ox-X0],[d,e,oy-Y0]]); w=cv2.warpAffine(L.img,M,(X1-X0,Y1-Y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)); over(f[Y0:Y1,X0:X1],w,al)
FD=BUILD+"/fonts/"
SIGNS={}  # English sign text -> text in the language of the story
def font(n,s): return ImageFont.truetype(FD+n+".ttf",s)
def textmask(txt,n,s,sp=0):
    F=font(n,s); b=F.getbbox(txt); w=int(b[2]-b[0]+sp*len(txt)+20); h=int(b[3]-b[1]+20); im=Image.new("L",(w,h),0); D=ImageDraw.Draw(im)
    if sp:
        x=10-b[0]
        for ch in txt: D.text((x,10-b[1]),ch,font=F,fill=255); x+=F.getlength(ch)+sp
        im=im.crop((0,0,int(x)+10,h))
    else: D.text((10-b[0],10-b[1]),txt,font=F,fill=255)
    return np.array(im)
def textlayer(txt,n,s,col,x,y,anchor="l",sp=0):
    txt=SIGNS.get(txt,txt)
    m=textmask(txt,n,s,sp).astype(np.float32)/255; h,w=m.shape; x0=x-10 if anchor=="l" else x-w/2
    o=np.zeros((h,w,4),np.float32); o[...,:3]=m[...,None]*col; o[...,3]=m*255; return Layer(o.astype(np.uint8),x0,y-10)
def stripe_text(txt,s,col=INK,paper=BONE,fontn="alfa-slab-one",cx=W/2,cy=H/2,px=34,py=22,seed=0,rim=0,rot=0,sp=1):
    txt=SIGNS.get(txt,txt)
    m=textmask(txt,fontn,s,sp).astype(np.float32)/255; h,w=m.shape; w2,h2=w-20+2*px,h-20+2*py; r=np.random.default_rng(seed); j=lambda:r.uniform(-5,5)
    P=[(cx-w2/2+j(),cy-h2/2+j()),(cx+w2/2+j(),cy-h2/2+j()),(cx+w2/2+j(),cy+h2/2+j()),(cx-w2/2+j(),cy+h2/2+j())]
    def paint(c,x0,y0):
        X=int(cx-w/2-x0);Y=int(cy-h/2-y0); mm=m[...,None]; reg=c[Y:Y+h,X:X+w]; reg[:]=reg*(1-mm)+col*mm; return c
    return torn(P,paper,seed,rim=7 if rim==0 else rim,amp=3.5,shadow=(5,9,9,.55),rimcol=np.minimum(paper*1.1+10,255),paint=paint,gr=.035,step=4)
