"""Paper-cut picture sets. Every class draws itself with draw(frame, t, cam, ...). See GUIDE.md for the list."""
from eng import *
from functools import lru_cache
ease=lambda x:(lambda x:x*x*(3-2*x))(max(0.,min(1.,x)))
def boil(i,t,k=1.0,fps=7):
    r=np.random.default_rng(int(t*fps)*131+i*17); a=r.uniform(-1,1,3)*k; return dict(tx=a[0]*.9,ty=a[1]*.9,rot=a[2]*.12)
def B(f,L,i,t,cam=(0,0,1),d=1.0,tx=0,ty=0,rot=0,**k):
    b=boil(i,t); z=1+(cam[2]-1)*d; L2x=(W/2,900)
    # camera zoom is about the frame centre: pivot there, then translate
    s=k.pop('s',1.0)
    if 'piv' in k or rot or s!=1 or 'sx' in k or 'sy' in k:
        piv=k.pop('piv',(L.cx(),L.cy())); px=L2x[0]+(piv[0]+tx-L2x[0])*z+cam[0]*d; py=L2x[1]+(piv[1]+ty-L2x[1])*z+cam[1]*d
        blit(f,L,px-piv[0]+b['tx'],py-piv[1]+b['ty'],s*z,rot+b['rot'],piv,**k)
    else: blit(f,L,cam[0]*d+tx*z+b['tx'],cam[1]*d+ty*z+b['ty'],z,b['rot']*.5,L2x,**k)
def campt(x,y,cam,d): z=1+(cam[2]-1)*d; return W/2+(x-W/2)*z+cam[0]*d, 900+(y-900)*z+cam[1]*d
def gradpaper(c0,c1,seed,y0=-300,y1=H+300):
    def paint(c,x0,yy0):
        h=c.shape[0]; g=np.clip((np.arange(h)+yy0-0)/H,0,1)[:,None,None].astype(np.float32); t=c/np.maximum(c0,1)[None,None]; return np.clip(t*(c0*(1-g)+c1*g),0,255)
    return torn(rect(-200,-200,W+400,H+400),c0,seed,rim=0,amp=0,shadow=(0,0,0,0),paint=paint,step=60,gr=.07)
def wave(y,amp,L,seed,col,rim=8):
    x=np.arange(-300,W+301,L/2); r=np.random.default_rng(seed); P=[]
    for i,xx in enumerate(x):
        P.append((xx,y+(-amp if i%2 else amp*.35)+r.uniform(-amp,amp)*.25))
    x2=np.linspace(-300,W+300,260); ys=np.interp(x2,[p[0] for p in P],[p[1] for p in P]); k=np.hanning(9); k/=k.sum(); ys=np.convolve(np.pad(ys,4,'edge'),k,'valid')
    return torn(list(zip(x2,ys))+[(W+300,H+300),(-300,H+300)],col,seed,rim=rim,amp=3.5,shadow=(0,-10,16,.45))
def cloud(cx,cy,w,h,seed,col):
    r=np.random.default_rng(seed); t=np.linspace(0,2*np.pi,11,endpoint=False); P=[(cx+w/2*np.cos(a)*r.uniform(.8,1.1),cy+h/2*np.sin(a)*r.uniform(.6,1.25)) for a in t]; return torn(smooth(P),col,seed,rim=8,shadow=(8,14,16,.4))
LX,LY=600,560   # lamp centre of the exterior lighthouse
class Exterior:
    def __init__(s,storm):
        s.storm=storm
        c0,c1=(hexc("0C1626"),hexc("27414D")) if storm else (hexc("10233F"),hexc("2C5A73"))
        s.sky=gradpaper(c0,c1,1); s.moon=torn(ell(270,430,105,105),hexc("F3EAD2"),2,rim=6,shadow=(0,0,40,.0))
        cc=hexc("22323F") if storm else hexc("274865")
        s.cl=[cloud(180,300,620,190,3,cc*.85),cloud(900,430,680,200,4,cc),cloud(420,170,900,200,5,cc*.7),cloud(150,560,520,150,6,cc*1.15)]
        w1,w2,w3,w4=(hexc("1C3E4A"),hexc("16323E"),hexc("112632"),hexc("0B1A25")) if storm else (hexc("2F6E80"),hexc("235568"),hexc("1A4156"),hexc("112C40"))
        a=(34,44,62,80) if storm else (12,16,22,28)
        s.w=[wave(1110,a[0],210,11,w1),wave(1200,a[1],270,12,w2),wave(1330,a[2],340,13,w3),wave(1500,a[3],420,14,w4)]
        s.rock=torn(smooth([(330,1290),(380,1150),(470,1090),(560,1060),(690,1055),(790,1100),(860,1170),(930,1290),(900,1420),(360,1420)],8),hexc("1B222B"),15,rim=7,amp=7)
        tw=lambda y:78+ (y-660)*(125-78)/(1080-660)
        def band(y0,y1,c,sd): return torn([(LX-tw(y0),y0),(LX+tw(y0),y0),(LX+tw(y1),y1),(LX-tw(y1),y1)],c,sd,rim=4,amp=2.2,shadow=(9,10,12,.4))
        s.tower=[band(655,1085,BONE*.93,16),band(735,835,RED*.92,17),band(930,1025,RED*.92,18)]
        s.door=torn([(LX-32,1085),(LX-32,1040),(LX-20,1018),(LX,1010),(LX+20,1018),(LX+32,1040),(LX+32,1085)],DARK*1.4,19,rim=3,amp=1.5,shadow=(0,0,0,0))
        s.win=torn(rect(LX-15,865,30,42),DARK*1.4,20,rim=3,amp=1.5,shadow=(0,0,0,0))
        s.gal=torn(rect(LX-105,628,210,30),hexc("1B222B"),21,rim=4,amp=2)
        s.roomon=torn(rect(LX-52,505,104,122),LAMP,22,rim=4,amp=2,shadow=(0,0,0,0)); s.roomoff=torn(rect(LX-52,505,104,122),hexc("1A2A33"),22,rim=4,amp=2,shadow=(0,0,0,0))
        s.bars=[torn(rect(LX+dx-4,505,8,122),hexc("1B222B"),23,rim=0,amp=1,shadow=(0,0,0,0)) for dx in(-52,0,52)]
        s.dome=torn(smooth([(LX-74,508),(LX-48,455),(LX,425),(LX+48,455),(LX+74,508)],8),RED*.85,24,rim=4,amp=2)
        s.g=glow(LX,LY,430,LAMP*.75); s.g2=glow(270,430,330,hexc("5E7FA0")*.5)
        bm=np.zeros((560,1500,4),np.float32); xx=np.arange(1500)/1500; 
        for x in range(1500):
            hh=16+xx[x]*230; y=np.abs(np.arange(560)-280); m=np.clip((hh-y)/14,0,1)*(1-xx[x])**.8*.62; bm[:,x,:3]=m[:,None]*hexc("FFE08A"); bm[:,x,3]=m*150
        s.beam=Layer(np.clip(bm,0,255).astype(np.uint8),LX,LY-280)
        r=np.random.default_rng(5); rn=np.zeros((H+400,W+400,4),np.uint8)
        for _ in range(420):
            x,y=r.integers(0,W+400),r.integers(0,H+400);L=r.integers(40,110); al=int(r.integers(60,150)); cv2.line(rn,(int(x),int(y)),(int(x-L*.32),int(y+L)),(al,int(al*.95),int(al*.85),al),int(r.integers(2,4)),cv2.LINE_AA)
        s.rain=Layer(rn,0,0)
    def draw(s,f,t,cam,on=1.0,flash=0,swell=1.0):
        B(f,s.sky,0,0,cam,.1)
        if not s.storm: addglow(f,s.g2,cam[0]*.15,cam[1]*.15); B(f,s.moon,1,t,cam,.15)
        v=60 if s.storm else 9
        for i in(2,0,1,3):
            L=s.cl[i]; B(f,L,2+i,t,cam,.2+.05*i,tx=((t*v*(.6+.25*i)+i*200)%1500)-700 if s.storm else t*v*(.5+.2*i))
        if flash>0: cv2.add(f,np.full_like(f,int(90*flash)),dst=f)
        B(f,s.w[0],10,t,cam,.45,tx=math.sin(t*1.1)*26*swell,ty=math.sin(t*1.7)*10*swell)
        B(f,s.w[1],11,t,cam,.6,tx=math.sin(t*1.2+1.3)*34*swell,ty=math.sin(t*1.9+1)*14*swell)
        if on>.01:
            lx,ly=campt(LX,LY,cam,.8)
            for ph in(0,math.pi):
                th=t*1.25+ph; c=math.cos(th); 
                if abs(c)>.03: blit(f,s.beam,lx-LX,ly-LY,1,-3 if c>0 else 3,(LX,LY),al=on*min(1,.35+.65*abs(c)),sx=c,sy=.75+.5*(math.sin(th)*.5+.5))
        for i,L in enumerate([s.rock]+s.tower+[s.door,s.win]): B(f,L,20,t,cam,.8)
        B(f,s.roomoff,20,t,cam,.8)
        if on>.01: B(f,s.roomon,20,t,cam,.8,al=on)
        for L in s.bars+[s.gal,s.dome]: B(f,L,20,t,cam,.8)
        if on>.01: addglow(f,s.g,campt(LX,LY,cam,.8)[0]-LX,campt(LX,LY,cam,.8)[1]-LY,k=on*(.85+.15*abs(math.cos(t*1.25))))
        B(f,s.w[2],12,t,cam,1.0,tx=math.sin(t*1.25+2.2)*44*swell,ty=math.sin(t*1.8+2)*20*swell)
        B(f,s.w[3],13,t,cam,1.25,tx=math.sin(t*1.35+.6)*56*swell,ty=math.sin(t*2.0+.3)*26*swell)
        if s.storm: blit(f,s.rain,-200-((t*520)%200),-400+((t*1700)%400)); blit(f,s.rain,-60-((t*380+90)%200),-400+((t*1250+170)%400),al=.6)

HW="homemade-apple"
def hand(txt,s,col,x,y): return textlayer(txt,HW,s,col,x,y)
def reveal(L,p):
    if p>=1: return L
    w=max(1,int(L.w*p)); im=L.img[:,:w].copy(); k=min(w,18); im[:,w-k:]=(im[:,w-k:]*np.linspace(1,0,k)[None,:,None]).astype(np.uint8); return Layer(im,L.x,L.y)
class Book:
    """open logbook, filmed from above; the page of interest fills the frame"""
    def __init__(s,kind):
        s.kind=kind
        def wood(c,x0,y0):
            h,w=c.shape[:2]; yy=np.arange(h)[:,None]; xx=np.arange(w)[None]; g=np.sin((yy+18*np.sin(xx/260.+yy/300.))/11.)*.05+np.sin((yy+30*np.sin(xx/400.))/37.)*.06; seam=((yy+int(y0))%330<7); c=c*(1+g[...,None]); c[np.broadcast_to(seam,(h,w))]*=.45; return np.clip(c,0,255)
        s.desk=torn(rect(-200,-200,W+400,H+400),hexc("4A2E22"),30,rim=0,amp=0,shadow=(0,0,0,0),paint=wood,step=60)
        s.cover=torn(rect(20,232,1100,985),hexc("7A2A22"),31,rim=0,amp=2,shadow=(16,24,26,.6))
        def lined(c,x0,y0):
            for y in range(355,1160,92):
                yy=int(y-y0); 
                if 0<yy<c.shape[0]-2: c[yy:yy+2]*=np.array([.93,.86,.78],np.float32)
            return c
        s.under=torn(rect(58,262,1050,930),BONE*.86,32,rim=3,amp=2,shadow=(8,10,10,.4))
        s.page=torn(rect(48,250,1050,925),hexc("F2E8D0"),33,rim=4,amp=2,shadow=(6,8,10,.4),paint=lined)
        def gut(c,x0,y0):
            return c
        s.lamp=glow(860,260,1250,hexc("FFB648")*.36); s.vig=None
        P=lambda *a:a
        if kind=="write": rows=[("Mon.  Fair. Lamp lit. All well.",INK),("Tue.  Fog. Lamp lit. All well.",INK),("Wed.  Cold. Lamp lit. All well.",INK),("Thu.  Clear. Lamp lit. All well.",INK)]
        elif kind in("hook","friday"): rows=[("Thu.  Clear. Lamp lit. All well.",INK),("Fri.  Storm from the west.",INK),("Lamp out at eleven.",INK),("Do not open the door.",INK)]
        elif kind=="end": rows=[("Sat.",INK),("Do not open",INK),("the door.",INK)]
        else: rows=[]
        s.rows=[]
        if kind=="end":
            s.rows=[hand("Sat.",74,INK,110,300),hand("Do not open",98,INK,110,520),hand("the door.",98,INK,110,740)]
        elif kind=="write": s.rows=[hand(a,45,c,92,322+i*184) for i,(a,c) in enumerate(rows)]
        elif kind in("hook","friday"):
            s.rows=[hand(rows[0][0],45,INK*1.0,92,300),hand("Fri.",64,INK,92,470),hand("Storm from the west.",61,INK,92,620),hand("Lamp out at eleven.",61,INK,92,785),hand("Do not open the door.",61,INK,92,950)]
        s.circ=[]
        th=np.linspace(-2.3,4.6,90); r=np.random.default_rng(3)
        s.cp=np.stack([215+178*np.cos(th)*(1+.03*np.linspace(0,1,90)),528+82*np.sin(th)*(1+.10*np.linspace(0,1,90))],1)
        s.up=[(90+i*8.2,1078+5*math.sin(i*.5)+i*.05) for i in range(108)]
        s.pen=torn([(0,0),(26,-52),(330,-420),(372,-385),(58,-20)],hexc("20303C"),35,rim=5,amp=1.5,shadow=(26,34,18,.5)); s.nib=torn([(-2,2),(22,-52),(58,-20)],LAMP*.9,36,rim=2,amp=.8,shadow=(0,0,0,0))
        if kind=="torn":
            s.left=torn(rect(-60,250,560,925),hexc("F2E8D0"),40,rim=4,amp=2,paint=lined); s.right=torn(rect(640,250,560,925),hexc("F2E8D0"),41,rim=4,amp=2,paint=lined)
            r=np.random.default_rng(8); ys=np.linspace(250,1175,34); e=np.concatenate([[(500,250)],[(565+r.uniform(-34,34)+20*math.sin(y/70),y) for y in ys],[(500,1175)]]); s.stub=torn(e,hexc("F2E8D0"),42,rim=22,amp=11,rimcol=hexc("FFFDF5"),shadow=(14,12,12,.55))
            s.rows=[hand("Lamp lit.",48,INK,60,340),hand("All well.",48,INK,60,520),hand("Sun.",56,INK,740,330),hand("Fair.",48,INK,740,500),hand("All well.",48,INK,740,680)]
            s.dark=torn(rect(500,250,140,925),hexc("2A1712"),43,rim=0,amp=0,shadow=(0,0,0,0))
    def stroke(s,f,pts,p,col,w,cam):
        n=int(len(pts)*p)
        if n<2: return
        q=np.array([campt(x,y,cam,1) for x,y in pts[:n]]); cv2.polylines(f,[np.round(q*16).astype(np.int32)],False,tuple(float(c) for c in col),int(w*cam[2]),cv2.LINE_AA,4)
    def draw(s,f,t,cam,prog=None,circle=0,under=0,penrow=None,rot=0,dim=1.0):
        B(f,s.desk,0,0,cam,1); B(f,s.cover,1,0,cam,1); B(f,s.under,2,0,cam,1)
        if s.kind=="torn":
            for i,L in enumerate([s.dark,s.right,s.left,s.stub]): B(f,L,3,0,cam,1)
        else: B(f,s.page,3,0,cam,1)
        prog=prog or [1]*len(s.rows); tip=None
        for i,(L,p) in enumerate(zip(s.rows,prog)):
            if p>0:
                B(f,reveal(L,p),3,0,cam,1)
                if p<1: tip=(L.x+L.w*p,L.y+L.h*.62+6*math.sin(p*70))
        if circle: s.stroke(f,s.cp,circle,RED,9,cam)
        if under: s.stroke(f,s.up,under,RED,10,cam)
        if tip and penrow: 
            for L in(s.pen,s.nib): B(f,L,60,0,cam,1,tx=tip[0],ty=tip[1])
        addglow(f,s.lamp,k=dim*(.93+.07*math.sin(t*9)*math.sin(t*3.1)))

CAPB=[(-150,120),(-158,60),(-120,5),(0,-22),(120,5),(158,60),(150,120)]
def figback(cx,y,s,col,seed,rimcol=BONE):
    P=lambda pts:[(cx+a*s,y+b*s) for a,b in pts]
    coat=torn(smooth(P([(-70,300),(-150,345),(-262,420),(-318,560),(-345,800),(-385,1700),(385,1700),(345,800),(318,560),(262,420),(150,345),(70,300)]),6),col,seed,rim=8,amp=5,rimcol=rimcol)
    col2=torn(smooth(P([(-128,235),(-160,330),(-120,372),(0,385),(120,372),(160,330),(128,235),(0,262)]),6),np.minimum(col*1.45+6,255),seed+1,rim=6,rimcol=rimcol)
    head=torn(smooth(P([(-118,110),(-126,190),(-96,270),(0,300),(96,270),(126,190),(118,110)]),6),hexc("B98F6E")*.62,seed+2,rim=5,rimcol=rimcol)
    hair=torn(smooth(P([(-120,100),(-124,170),(-88,232),(0,246),(88,232),(124,170),(120,100)]),6),hexc("2B1C17"),seed+3,rim=4,rimcol=rimcol,shadow=(0,0,0,0))
    cap=torn(smooth(P(CAPB),6),np.minimum(col*1.2+4,255),seed+4,rim=6,rimcol=rimcol); band=torn(P([(-152,92),(152,92),(150,130),(-150,130)]),DARK*1.3,seed+5,rim=3,rimcol=rimcol,shadow=(0,4,6,.4))
    return [coat,head,hair,col2,cap,band]
PROF=dict(
 face=[(-60,120),(120,120),(138,150),(132,178),(150,205),(184,246),(178,266),(150,272),(156,290),(166,300),(154,312),(160,328),(146,342),(148,372),(118,400),(60,404),(30,470),(-90,470),(-120,300)],
 hair=[(-130,110),(-60,108),(-30,130),(-46,190),(-60,250),(-110,300),(-150,250),(-150,170)],
 cap=[(-158,120),(-172,56),(-126,4),(0,-26),(110,-10),(152,40),(146,112)],
 brim=[(70,104),(150,100),(236,128),(240,142),(150,138),(72,134)],
 band=[(-158,88),(148,82),(148,122),(-156,126)],
 collar=[(-150,360),(-60,410),(60,420),(150,372),(176,470),(120,560),(-120,560),(-196,470)],
 coat=[(-170,440),(-300,520),(-372,680),(-420,1750),(440,1750),(390,700),(300,540),(170,450),(0,540)])
def profile(cx,y,s,flip,col,skin,seed,rimcol=BONE):
    P=lambda k:[(cx+(-a if flip else a)*s,y+b*s) for a,b in PROF[k]]
    o=[torn(smooth(P("face"),6),skin,seed,rim=5,rimcol=rimcol),torn(smooth(P("hair"),6),hexc("2B1C17"),seed+1,rim=4,rimcol=rimcol,shadow=(3,5,6,.35)),
       torn(smooth(P("coat"),6),col,seed+2,rim=8,amp=5,rimcol=rimcol),torn(smooth(P("collar"),6),np.minimum(col*1.45+6,255),seed+3,rim=6,rimcol=rimcol),
       torn(smooth(P("cap"),6),np.minimum(col*1.2+4,255),seed+4,rim=6,rimcol=rimcol),torn(P("band"),DARK*1.3,seed+5,rim=3,rimcol=rimcol,shadow=(0,3,5,.3)),torn(smooth(P("brim"),5),DARK*1.5,seed+6,rim=4,rimcol=rimcol)]
    ex,ey=(cx+(-104 if flip else 104)*s,y+180*s); o.append(torn(ell(ex,ey,9*s,12*s,18),DARK,seed+7,rim=0,amp=.6,shadow=(0,0,0,0))); return o
def planks(x0,x1,y0,y1,n,col,seed,**k):
    w=(x1-x0)/n; return [torn(rect(x0+i*w+2,y0,w-4,y1-y0),col*(1+.10*((i*7)%3-1)),seed+i,rim=4,amp=2.5,shadow=(6,6,8,.45),**k) for i in range(n)]
class Room:
    """inside the tower: keeper from behind, facing the door"""
    def __init__(s,warm):
        s.warm=warm; wall=hexc("3B4A4C") if warm else hexc("14222D")
        s.wall=gradpaper(wall,wall*.6,50); r=np.random.default_rng(4); s.st=[]
        for row in range(9):
            for c in range(6):
                x=-80+c*230+(row%2)*110; y=60+row*150; s.st.append(torn(smooth([(x,y),(x+100,y-6),(x+200,y),(x+206,y+60),(x+198,y+126),(x+96,y+130),(x+2,y+124),(x-5,y+60)],3),wall*r.uniform(.88,1.16),60+row*6+c,rim=3,amp=3,shadow=(3,5,6,.35),rimcol=wall*1.5))
        bg=np.zeros((H,W,3),np.uint8); blit(bg,s.wall)
        for L in s.st: blit(bg,L)
        frame=torn([(322,1210),(322,520),(370,400),(470,330),(540,318),(610,330),(710,400),(758,520),(758,1210)],hexc("20160F"),120,rim=6,amp=4); blit(bg,frame)
        dc=hexc("6B4630") if warm else hexc("3A2A22")
        s.doorl=[]
        def arch(i,n=4):
            xs=np.linspace(358+i*91,358+(i+1)*91,8); top=[(x,362+((x-540)/182.)**2*150) for x in xs]; return [(xs[0]+2,1200)]+[(min(max(x,xs[0]+2),xs[-1]-2),y) for x,y in top]+[(xs[-1]-2,1200)]
        s.doorl=[torn(arch(i),dc*(1+.1*((i*7)%3-1)),130+i,rim=3,amp=2,shadow=(4,5,7,.45),rimcol=dc*2.0) for i in range(4)]
        s.hw=[torn(rect(362,560,250,30),DARK*1.5,140,rim=3,amp=1.5,rimcol=hexc("5C6468")),torn(rect(362,960,250,30),DARK*1.5,141,rim=3,amp=1.5,rimcol=hexc("5C6468")),torn(ell(680,800,26,26,24),LAMP*.55,142,rim=4,amp=1),]
        floor=torn([(-200,1205),(W+200,1205),(W+200,H+200),(-200,H+200)],wall*.45,143,rim=6,amp=4); blit(bg,floor)
        s.bg=Layer(np.dstack([bg,np.full((H,W),255,np.uint8)]),0,0)
        s.fig=figback(540,770,.86,hexc("1E3A52") if warm else hexc("0F1F2E"),150,rimcol=BONE if warm else hexc("8FA3A8"))
        s.gl=glow(540,820,1000,LAMP*.5 if warm else hexc("E8A23C")*.33); s.gapg=glow(540,1215,420,hexc("7FB6C9")*.55)
        s.dk=None
    def draw(s,f,t,cam,shake=0,light=1.0):
        z=1+(cam[2]-1)*.6; blit(f,s.bg,cam[0]*.6,cam[1]*.6,max(z,1.0),0,(W/2,900))
        r=np.random.default_rng(int(t*30)); sx=r.uniform(-1,1)*shake*7; 
        for L in s.doorl+s.hw: B(f,L,5,t,cam,.6,tx=sx,ty=0)
        addglow(f,s.gapg,k=.8); addglow(f,s.gl,k=light*(.9+.1*math.sin(t*11)*math.sin(t*4.3)))
        br=math.sin(t*1.7)*3
        for L in s.fig: B(f,L,9,t,cam,1.15,ty=br)
class Door:
    """close on the bottom of the door: gap, light, two feet outside, page sliding in"""
    def __init__(s):
        c=hexc("4A3326"); s.back=gradpaper(DARK,DARK,160)
        s.pl=planks(60,1020,-150,1010,5,c,161,rimcol=c*2.1)
        s.fr=[torn(rect(-150,-150,215,1200),hexc("1C2730"),170,rim=6,amp=4,rimcol=hexc("60747C")),torn(rect(1015,-150,215,1200),hexc("1C2730"),171,rim=6,amp=4,rimcol=hexc("60747C"))]
        s.hg=[torn(smooth([(60,300),(640,320),(690,352),(640,384),(60,404)],5),DARK*1.6,172,rim=5,amp=2,rimcol=hexc("66757A"))]+[torn(ell(x,352,15,15,16),hexc("7D8A8C"),173+i,rim=3,amp=1) for i,x in enumerate((150,330,510))]
        s.lt=[torn(ell(872,600,62,62,30),hexc("80693B"),180,rim=5,amp=2),torn(ell(872,600,27,27,24),DARK,181,rim=3,amp=1,shadow=(0,0,0,0))]
        s.gap=torn(rect(-150,1000,1400,95),hexc("8FC3CF"),182,rim=0,amp=2,shadow=(0,0,0,0))
        s.feet=[torn(smooth([(x-78,1110),(x-70,1030),(x-50,985),(x+50,985),(x+70,1030),(x+78,1110)],5),DARK,183+i,rim=0,amp=3,shadow=(0,0,0,0)) for i,x in enumerate((430,650))]
        s.floor=torn([(-200,1085),(W+200,1085),(W+200,H+200),(-200,H+200)],hexc("22303A"),190,rim=7,amp=4,rimcol=hexc("7E949B"),shadow=(0,0,0,0))
        s.g=glow(540,1050,640,hexc("7FC1D6")*.62); 
        q=np.zeros((560,900,4),np.float32); yy,xx=np.mgrid[0:560,0:900]; m=np.clip(1-yy/560,0,1)**1.6; 
        for cx in(340,560):
            wd=70+yy*.18; a=np.clip((wd-np.abs(xx-cx-(cx-450)*yy/900.))/30,0,1)*m*.75; q[...,3]=np.maximum(q[...,3],a*255)
        s.sh=Layer(q.astype(np.uint8),90,1090)
        def ptxt(c,x0,y0):
            for k in range(6): yy=int(1130+k*34-y0); c[yy:yy+3,int(400-x0):int(690-x0)]*=.45
            return c
        s.page=torn([(350,1095),(735,1085),(760,1330),(330,1345)],hexc("E9E3CF"),195,rim=8,amp=5,paint=ptxt,shadow=(6,14,14,.6)); s.wet=torn(smooth([(330,1290),(500,1270),(740,1300),(800,1380),(560,1420),(300,1390)],6),hexc("0E1C26"),196,rim=0,amp=3,shadow=(0,0,0,0))
    def draw(s,f,t,cam,shake=0,slide=None,feet=1.0,shift=0):
        B(f,s.back,0,0,cam,.5); B(f,s.gap,1,t,cam,1)
        for L in s.feet: B(f,L,2,t,cam,1,al=feet,tx=shift)
        r=np.random.default_rng(int(t*30)); sx=r.uniform(-1,1)*shake*9; sy=r.uniform(-1,1)*shake*4
        for i,L in enumerate(s.pl): B(f,L,3+i,t,cam,1,tx=sx,ty=sy)
        for L in s.hg+s.lt: B(f,L,3,t,cam,1,tx=sx,ty=sy)
        for L in s.fr: B(f,L,12,t,cam,1)
        B(f,s.floor,13,t,cam,1); 
        addglow(f,s.g,k=.85+.15*math.sin(t*2.1)); blit(f,s.sh,shift,0,al=feet)
        if slide is not None:
            e=ease(slide); clip=int(1078); g=f[clip:].copy()
            B(g,Layer(s.wet.img,s.wet.x,s.wet.y-clip),14,0,(0,0,1),1,al=e*.8); blit(g,Layer(s.page.img,s.page.x,s.page.y-clip),0,-270*(1-e)+20,1,-5*(1-e)-3); f[clip:]=g
class Match:
    def __init__(s,ln):
        s.ln=ln; s.bg=gradpaper(hexc("0B1420"),hexc("05090F"),200); top=560 if ln>.5 else 930; s.top=top
        s.stick=torn([(528,top+20),(556,top+18),(566,1240),(520,1240)],hexc("C9A06A"),201,rim=5,amp=1.6,rimcol=hexc("F0DDB4")); s.char=torn(smooth([(522,top-12),(544,top-30),(566,top-10),(564,top+70),(524,top+74)],5),hexc("1A1210"),202,rim=2,amp=2.5,rimcol=hexc("6A3A22"))
        sk=hexc("D9A47E")*.92; rc=hexc("FFE9D2")
        s.hand=[torn(smooth([(560,1090),(650,1065),(745,1085),(800,1160),(850,1300),(1010,1420),(1250,1560),(1250,2100),(500,2100),(520,1700),(560,1500),(590,1330),(575,1200)],7),sk*.86,203,rim=7,amp=3,rimcol=rc)]
        s.thumb=[torn(smooth([(420,1108),(505,1078),(575,1100),(590,1150),(570,1215),(520,1300),(500,1480),(520,1700),(380,2100),(150,2100),(230,1640),(300,1360),(360,1190)],7),sk,204,rim=7,amp=3,rimcol=rc),torn(smooth([(478,1098),(535,1090),(568,1112),(572,1148),(540,1168),(492,1158)],6),hexc("F3CDB0"),205,rim=4,amp=1.5,rimcol=rc,shadow=(0,0,0,0))]
        s.cuff=torn([(-200,1720),(1300,1600),(1300,2300),(-200,2300)],hexc("0F1F2E"),206,rim=8,amp=5,rimcol=hexc("8FA3A8"))
        y=top-10
        def fl(k,c,sd,sc): return torn(smooth([(544+dx*sc,y+dy*sc) for dx,dy in[(0,60),(-62,20),(-78,-50),(-48,-130),(-14,-210),(4,-290),(22,-205),(56,-130),(80,-48),(60,22)]],7),c,sd,rim=5,amp=3,rimcol=hexc("FFF3C4"),shadow=(0,0,0,0))
        s.fl=[[fl(0,hexc("F2872B"),210+i,1.0),fl(0,LAMP,220+i,.68),fl(0,hexc("FFF6D8"),230+i,.38)] for i in range(4)]
        s.g=glow(544,y-90,900,hexc("FF9E32")*.62); s.y=y
    def draw(s,f,t,cam,lit=1.0,k=1.0):
        B(f,s.bg,0,0,cam,.3); addglow(f,s.g,cam[0],cam[1],k=lit*(.88+.12*math.sin(t*13)*math.sin(t*5)))
        for L in s.hand: B(f,L,1,t,cam,1)
        for L in(s.stick,s.char): B(f,L,2,t,cam,1)
        for L in s.thumb: B(f,L,1,t,cam,1)
        if lit>0.02:
            fr=s.fl[int(t*9)%4]; sw=math.sin(t*5)*4+math.sin(t*11.3)*2
            for i,L in enumerate(fr): B(f,L,3+i,t,cam,1,rot=sw*(1+.3*i),piv=(544,s.y+50),s=lit*k*(1+.05*math.sin(t*14+i)))
class Split:
    """the same keeper on both sides of a torn door"""
    def __init__(s):
        s.l=gradpaper(hexc("5A3B22"),hexc("2B1A10"),240); s.gl=glow(120,760,900,LAMP*.5)
        s.ext_sky=hexc("142634"); r=np.random.default_rng(12); ys=np.linspace(-120,H+120,60); s.edge=[(566+46*math.sin(y/230)+r.uniform(-20,20),y) for y in ys]
        s.r=torn(s.edge+[(W+300,H+120),(W+300,-120)],hexc("16303F"),241,rim=26,amp=9,rimcol=hexc("FFFDF5"),shadow=(-18,6,22,.7))
        s.a=profile(210,520,.98,False,hexc("234764"),hexc("D9A47E"),250); s.b=profile(880,520,.98,True,hexc("234764")*.62,hexc("6E93A3")*.8,270,rimcol=hexc("BFD3D8"))
        rn=np.zeros((H+400,W+400,4),np.uint8)
        for _ in range(420):
            x,y=r.integers(0,W+400),r.integers(0,H+400);L=r.integers(40,110); al=int(r.integers(60,140)); cv2.line(rn,(int(x),int(y)),(int(x-L*.3),int(y+L)),(al,int(al*.95),int(al*.85),al),int(r.integers(2,4)),cv2.LINE_AA)
        s.rn=Layer(rn,0,0); s.mask=None
    def draw(s,f,t,cam,part=1.0,rv=1.0):
        g=f.copy(); B(f,s.l,0,0,cam,.3); addglow(f,s.gl,k=.92+.08*math.sin(t*8))
        for L in s.a: B(f,L,1,t,cam,.8,tx=-520*(1-part))
        off=640*(1-rv)
        # right half is drawn on its own sheet and cut along the tear
        g[:]=0; B(g,s.r,2,0,cam,.9,tx=off); 
        if s.mask is None or True:
            z=1+(cam[2]-1)*.9; pts=np.array([(W/2+(x-W/2)*z+cam[0]*.9+off+10,900+(y-900)*z+cam[1]*.9) for x,y in s.edge]+[(W+900,H+400),(W+900,-400)]); m=np.zeros((H,W),np.uint8); fill(m,pts)
        B(f,s.r,2,0,cam,.9,tx=off); h=f.copy(); 
        for L in s.b: B(h,L,3,t,cam,.8,tx=off)
        blit(h,s.rn,-200-((t*520)%200),-400+((t*1700)%400)); cv2.copyTo(h,m,f)
class Page:
    def __init__(s):
        s.bg=gradpaper(hexc("22303A"),hexc("0F1A22"),300)
        def wet(c,x0,y0):
            r=np.random.default_rng(6); h,w=c.shape[:2]; m=np.zeros((h//4+1,w//4+1),np.float32)
            for _ in range(16): cv2.ellipse(m,(int(r.integers(0,w//4)),int(r.integers(0,h//4))),(int(r.integers(14,60)),int(r.integers(12,46))),0,0,360,float(r.uniform(.4,1)),-1)
            m=cv2.resize(cv2.GaussianBlur(m,(0,0),5),(w,h)); return np.clip(c*(1-.20*m[...,None]*np.array([.6,.8,1.],np.float32)),0,255)
        r=np.random.default_rng(9); L=[(96+r.uniform(-14,22),y) for y in np.linspace(1190,240,26)]
        s.pg=torn(L+[(990,225),(1000,1190)],hexc("EDE3CA"),301,rim=16,amp=8,paint=wet,rimcol=hexc("FFFDF5"),shadow=(14,22,26,.65))
        s.rows=[hand("Night one.",72,INK,170,290),hand("Something climbed",60,INK,170,455),hand("out of the sea.",60,INK,170,575),hand("It has my face.",60,INK,170,735),hand("It has my voice.",60,INK,170,855),hand("I don't think it knows",54,RED*.8,170,1015),hand("what it is.",54,RED*.8,170,1110)]
        s.g=glow(640,300,1100,hexc("FF9E32")*.34)
    def draw(s,f,t,cam,prog):
        B(f,s.bg,0,0,cam,.3); B(f,s.pg,1,0,cam,1)
        for L,p in zip(s.rows,prog):
            if p>0: B(f,reveal(L,p),1,0,cam,1)
        addglow(f,s.g,k=.85+.15*math.sin(t*12)*math.sin(t*4))
class Puddle:
    def __init__(s):
        c=hexc("33434C"); s.bg=gradpaper(hexc("0D1820"),hexc("0D1820"),320); s.fl=[torn([(-200,560+i*190+ (i*i*6)),(W+200,560+i*190+(i*i*6)),(W+200,560+(i+1)*200+(i+1)**2*6),(-200,560+(i+1)*200+(i+1)**2*6)],c*(1+.09*((i*5)%3-1)),321+i,rim=4,amp=3,rimcol=c*1.9) for i in range(7)]
        s.pud=torn(smooth([(120,980),(300,890),(560,905),(800,880),(980,985),(940,1120),(700,1190),(420,1165),(200,1130)],8),hexc("1D6478"),340,rim=9,amp=4,rimcol=hexc("A8D5D8"),shadow=(0,0,0,0)); s.pud2=torn(smooth([(260,1000),(420,945),(640,955),(830,985),(800,1080),(560,1120),(330,1085)],8),hexc("123F52"),341,rim=0,amp=3,shadow=(0,0,0,0))
        def boot(x,fl,sd):
            g=lambda P:[(x+(-a if fl else a),b) for a,b in P]
            return [torn(smooth(g([(-88,-150),(88,-150),(84,700),(96,860),(118,960),(96,1035),(0,1052),(-88,1035),(-98,960),(-90,860)]),6),hexc("16232C"),sd,rim=7,amp=3,rimcol=hexc("8FA3A8")),torn(g([(-96,1000),(108,1000),(104,1048),(-92,1048)]),hexc("0A1015"),sd+1,rim=4,amp=2,rimcol=hexc("6E8086"),shadow=(0,0,0,0)),torn(smooth(g([(-140,-300),(140,-300),(128,430),(0,455),(-128,430)]),6),hexc("0F1F2E"),sd+2,rim=7,amp=6,rimcol=hexc("8FA3A8"))]
        s.boots=boot(395,True,350)+boot(690,False,360); s.g=glow(540,700,900,hexc("E8A23C")*.25)
        s.drop=torn(smooth([(0,-34),(-15,4),(0,20),(15,4)],6),hexc("86CDD6"),370,rim=3,amp=.6,shadow=(0,0,0,0))
    def draw(s,f,t,cam,grow):
        B(f,s.bg,0,0,cam,.5)
        for i,L in enumerate(s.fl): B(f,L,1,0,cam,1)
        g=.25+.85*ease(grow); B(f,s.pud,2,t,cam,1,s=g,piv=(545,1030)); B(f,s.pud2,3,t,cam,1,s=g,piv=(545,1030))
        for k in range(3):
            p=(t*.55+k/3)%1; c=campt(545+(-160,30,190)[k],1040+(20,55,-20)[k],cam,1); cv2.ellipse(f,(int(c[0]),int(c[1])),(int(20+150*p*g),int(6+42*p*g)),0,0,360,tuple(float(v) for v in hexc("A8D5D8")*(1-p)+hexc("1D6478")*p),max(1,int(4*(1-p)+1)),cv2.LINE_AA)
        for L in s.boots: B(f,L,5,t,cam,1)
        for k in range(3):
            p=(t*1.1+k*.37)%1; B(f,s.drop,8,0,cam,1,tx=(300,560,800)[k],ty=420+600*p*p,al=1 if p<.97 else 0)
        addglow(f,s.g)

# ---- sets from The 911 Call ----
SE="special-elite"
SKIN=hexc("D9A47E"); NIGHT=hexc("101C2E")
def typed(s,fs,x,y,c=INK,anchor="l"): return textlayer(s,SE,fs,c,x,y,anchor)
def strip(s,fs,cx,cy,c=INK,p=BONE,seed=1,fontn="alfa-slab-one"): return stripe_text(s,fs,col=c,paper=p,cx=cx,cy=cy,seed=seed,fontn=fontn)
def pop(p): p=max(0,min(1,p)); return 0 if p<=0 else 1.35-.35*ease(p*1.0) if p<1 else 1.0
def eyes(cx,cy,s,seed,c=hexc("F6F0D0")):
    o=[]
    for d in(-1,1): 
        x=cx+d*62*s; o.append(torn(smooth([(x-40*s,cy+4*s*d*0),(x-14*s,cy-21*s),(x+18*s,cy-20*s),(x+40*s,cy+2*s),(x+12*s,cy+20*s),(x-18*s,cy+19*s)],6),c,seed+d+1,rim=2,amp=1.5,shadow=(0,0,0,0),rimcol=hexc("FFFDF0"))); 
        o.append(torn(ell(x,cy,11*s,13*s,20),DARK,seed+5+d,rim=0,amp=.5,shadow=(0,0,0,0)))
    return o
class Desk:
    def __init__(s):
        bg=np.zeros((H,W,3),np.uint8); blit(bg,gradpaper(hexc("16263C"),hexc("0A1220"),700))
        for i in range(6): blit(bg,torn(rect(-60+i*210,-100,196,1250),hexc("1A2C44")*(1+.08*((i*5)%3-1)),710+i,rim=2,amp=3,shadow=(4,6,8,.35),rimcol=hexc("33506E")))
        sc=hexc("1E6A74"); fr=hexc("0A111B")
        for i,(x,y,w,h) in enumerate(((-40,470,380,300),(350,400,390,320),(750,470,380,300))):
            blit(bg,torn(rect(x-18,y-18,w+36,h+36),fr,720+i,rim=5,amp=2,rimcol=hexc("5D7488"))); blit(bg,torn(rect(x,y,w,h),sc*(1.15 if i==1 else .85),725+i,rim=0,amp=1,shadow=(0,0,0,0)))
        for k in range(9): cv2.line(bg,(360+k*44,404),(330+k*52,716),(120,150,70),3,cv2.LINE_AA)
        for k in range(6): cv2.line(bg,(354,425+k*52),(736,415+k*56),(120,150,70),3,cv2.LINE_AA)
        blit(bg,torn(ell(560,520,20,20,20),RED,731,rim=5,amp=1))
        for k in range(24): hh=18+60*abs(math.sin(k*1.7)); cv2.rectangle(bg,(-20+k*15,int(620-hh)),(-12+k*15,int(620+hh)),(170,215,205),-1)
        blit(bg,strip("3:12",78,940,620,LAMP,DARK*1.4,733))
        blit(bg,torn([(-200,980),(W+200,980),(W+200,H+200),(-200,H+200)],hexc("2B2030"),735,rim=7,amp=4,rimcol=hexc("8A7A92")))
        s.bg=Layer(np.dstack([bg,np.full((H,W),255,np.uint8)]),0,0)
        cx,y,k=540,640,.92; P=lambda pts:[(cx+a*k,y+b*k) for a,b in pts]; shirt=hexc("31557A")
        s.fig=[torn(smooth(P([(-70,290),(-150,335),(-262,410),(-318,560),(-345,800),(-385,1700),(385,1700),(345,800),(318,560),(262,410),(150,335),(70,290)]),6),shirt,740,rim=8,amp=5),
          torn(smooth(P([(-78,200),(-84,300),(-60,345),(0,356),(60,345),(84,300),(78,200)]),6),SKIN*.8,741,rim=5),torn(smooth(P([(-104,322),(-60,356),(0,370),(60,356),(104,322),(116,372),(0,414),(-116,372)]),6),shirt*1.35,742,rim=5),
          torn(smooth(P([(-128,60),(-134,150),(-104,236),(-50,262),(0,256),(50,262),(104,236),(134,150),(128,60),(70,-6),(0,-22),(-70,-6)]),6),hexc("2B1C17"),743,rim=6)]
        arc=[(cx+158*k*math.cos(a),y+(104+158*math.sin(a))*k) for a in np.linspace(math.pi*1.02,math.pi*1.98,40)]; arc2=[(cx+136*k*math.cos(a),y+(104+136*math.sin(a))*k) for a in np.linspace(math.pi*1.98,math.pi*1.02,40)]
        s.fig+=[torn(arc+arc2,DARK*1.6,744,rim=4,amp=1.5),torn(smooth(P([(-178,70),(-128,62),(-122,190),(-172,196)]),5),RED*.95,745,rim=5,amp=2),torn(smooth(P([(178,70),(128,62),(122,190),(172,196)]),5),RED*.95,746,rim=5,amp=2)]
        s.g=glow(540,560,820,hexc("3FB5B8")*.42); s.r=glow(540,300,1300,RED*.55)
    def draw(s,f,t,cam,red=0,light=1.0):
        z=1+(cam[2]-1)*.6; blit(f,s.bg,cam[0]*.6,cam[1]*.6,z,0,(W/2,900)); addglow(f,s.g,k=light*(.9+.1*math.sin(t*7)*math.sin(t*2.3)))
        for L in s.fig: B(f,L,9,t,cam,1.15,ty=math.sin(t*1.9)*3)
        if red>0: addglow(f,s.r,k=red)
class Call:
    """the call on screen: the bars follow the real voice"""
    def __init__(s,addr=False):
        s.bg=gradpaper(hexc("0D1828"),hexc("070C16"),750); s.scr=torn(rect(70,270,940,880),hexc("14303C"),751,rim=7,amp=4,rimcol=hexc("7FA3AE"))
        s.head=strip("911 CALL",92,W/2,330,BONE,RED,752); s.tm=strip("3:12 AM",62,W/2,470,INK,LAMP,753); s.bar=torn(rect(0,-100,24,200),hexc("FFD873"),754,rim=4,amp=2,shadow=(3,5,6,.4),rimcol=hexc("FFF6D8"))
        s.g=glow(540,760,760,hexc("FFC845")*.30); s.ad=[strip("14",150,250,985,INK,BONE,755),strip("MAPLE",104,590,970,INK,BONE,756),strip("STREET",104,640,1085,INK,BONE,757)] if addr else []
        if addr and "ADDR" in SIGNS: s.ad=[strip(SIGNS["ADDR"][0],100,W/2-20,955,INK,BONE,755),strip(SIGNS["ADDR"][1],150,W/2+210,1085,INK,BONE,756)]  # street first, then the number
    def draw(s,f,t,cam,amp,wt=None):
        B(f,s.bg,0,0,cam,.3); B(f,s.scr,1,t,cam,1); addglow(f,s.g,k=min(1,.3+amp(t)*1.2))
        for i in range(23):
            d=abs(i-11); a=amp(t-d*.022)*(1-d*.045)*(0.55+.45*abs(math.sin(i*2.1+t*17))); B(f,s.bar,0,0,cam,1,tx=126+i*36,ty=740,sy=.05+1.25*a,piv=(12,0))
        B(f,s.head,3,t,cam,1.05); B(f,s.tm,4,t,cam,1.05)
        for L,w in zip(s.ad,wt or []):
            p=(t-w)/.14
            if p>0: B(f,L,6,t,cam,1.1,s=pop(p),al=min(1,p*2))
class House:
    def __init__(s):
        s.sky=gradpaper(hexc("0E1B33"),hexc("27496B"),760); s.moon=torn(ell(850,330,92,92),hexc("F3EAD2"),761,rim=6,shadow=(0,0,0,0)); s.mg=glow(850,330,330,hexc("5E7FA0")*.5)
        s.cl=[cloud(200,280,560,150,762,hexc("203B5C")),cloud(820,470,520,130,763,hexc("2A4A6E"))]
        s.hill=torn(smooth([(-300,1100),(100,1040),(500,1010),(900,1050),(1400,1110),(1400,2200),(-300,2200)],8),hexc("16303A"),764,rim=7,amp=5,shadow=(0,-8,14,.4))
        b=hexc("5A7186"); s.house=[torn(rect(290,640,500,470),b,765,rim=6,amp=3)]+[torn(rect(293,690+i*70,494,5),b*.72,766+i,rim=0,amp=1,shadow=(0,0,0,0)) for i in range(6)]
        s.roof=[torn(rect(640,430,62,150),hexc("6A3630"),775,rim=5,amp=2),torn([(236,662),(540,408),(844,662)],hexc("7A2F2A"),776,rim=7,amp=4)]
        def win(x,y,w,h,sd): return [torn(rect(x-14,y-14,w+28,h+28),BONE*.92,sd,rim=3,amp=2),torn(rect(x,y,w,h),hexc("0B1420"),sd+1,rim=0,amp=1,shadow=(0,0,0,0))]
        s.w=win(355,710,110,130,777)+win(615,710,110,130,779)+win(355,925,110,120,781); s.lit=torn(rect(355,710,110,130),LAMP,783,rim=0,amp=1,shadow=(0,0,0,0)); s.crs=[torn(rect(406,710,8,130),BONE*.92,784,rim=0,amp=1,shadow=(0,0,0,0)),torn(rect(355,771,110,8),BONE*.92,785,rim=0,amp=1,shadow=(0,0,0,0))]
        s.cr2=[torn(rect(x+51,y,8,h),BONE*.8,786,rim=0,amp=1,shadow=(0,0,0,0)) for x,y,h in((615,710,130),(355,925,120))]
        s.door=[torn(rect(590,905,132,205),BONE*.92,787,rim=3,amp=2),torn(rect(604,918,104,192),RED*.62,788,rim=0,amp=1,shadow=(0,0,0,0)),torn(ell(690,1020,8,8,12),LAMP,789,rim=2,amp=.5)]
        s.path=torn(smooth([(600,1105),(712,1105),(800,1400),(1000,2100),(300,2100),(520,1400)],6),hexc("43545E"),790,rim=6,amp=4,shadow=(0,0,0,0)); s.no=strip("14",46,656,880,INK,LAMP,791)
        tr=hexc("0A141C"); s.tree=[torn(smooth([(110,1180),(130,800),(60,640),(20,560),(80,620),(134,720),(140,520),(156,520),(164,700),(230,600),(270,560),(236,650),(178,790),(190,1180)],4),tr,792,rim=5,amp=4,rimcol=hexc("5C7686"))]
        s.fence=[torn([(x,1210),(x+26,1180),(x+52,1210),(x+52,1400),(x,1400)],BONE*.8,793+i,rim=4,amp=2) for i,x in enumerate((-20,60,140,220,300,860,940,1020))]+[torn(rect(-30,1270,390,26),BONE*.74,802,rim=3,amp=2),torn(rect(850,1270,300,26),BONE*.74,803,rim=3,amp=2)]
        s.gl=glow(410,775,520,LAMP*.6); s.pr=glow(150,1150,900,hexc("FF3A2E")*.75); s.pb=glow(950,1150,900,hexc("2E6BFF")*.85)
        s.girl=[torn(smooth([(392,842),(396,800),(412,790),(430,800),(434,842)],5),DARK*1.2,805,rim=0,amp=.8,shadow=(0,0,0,0)),torn(ell(413,778,17,19,24),DARK*1.2,806,rim=0,amp=.8,shadow=(0,0,0,0))]
        s.arm=torn([(428,806),(450,768),(457,772),(436,816)],DARK*1.2,807,rim=0,amp=.5,shadow=(0,0,0,0)); s.fb=torn(ell(0,0,46,46,24),hexc("FFF6D8"),808,rim=0,amp=2,shadow=(0,0,0,0))
        s.car=[torn(smooth([(-40,1240),(20,1150),(110,1100),(260,1096),(350,1150),(470,1170),(500,1250),(490,1330),(-40,1330)],6),hexc("E4E2D8"),809,rim=6,amp=3),torn(smooth([(60,1160),(125,1118),(250,1116),(320,1160)],4),hexc("16232C"),810,rim=2,amp=1.5,shadow=(0,0,0,0)),torn(rect(-40,1210,530,48),hexc("1D3C66"),811,rim=0,amp=2,shadow=(0,0,0,0)),torn(ell(80,1330,56,56,30),DARK*1.4,812,rim=5,amp=2),torn(ell(385,1330,56,56,30),DARK*1.4,813,rim=5,amp=2)]
        s.lr=torn(rect(150,1070,50,30),hexc("FF4A3A"),814,rim=3,amp=1); s.lb=torn(rect(204,1070,50,30),hexc("3A7BFF"),815,rim=3,amp=1)
    def draw(s,f,t,cam,lit=0,girl=0,police=0,torch=0,carx=0):
        B(f,s.sky,0,0,cam,.1); addglow(f,s.mg,cam[0]*.15,cam[1]*.15); B(f,s.moon,1,t,cam,.15)
        for i,L in enumerate(s.cl): B(f,L,2+i,t,cam,.25,tx=t*(6+4*i))
        B(f,s.hill,4,t,cam,.7); B(f,s.path,5,t,cam,.8)
        for L in s.roof[:1]+s.house+s.roof[1:]+s.w: B(f,L,6,t,cam,.8)
        if torch:
            for k,(x,y) in enumerate(((670,775),(410,985))): B(f,s.fb,60+k,0,cam,.8,tx=x+30*math.sin(t*3+k*2),ty=y+20*math.sin(t*2.3+k),s=.8)
        if lit>0:
            B(f,s.lit,6,t,cam,.8,al=lit)
            if girl>0:
                for L in s.girl: B(f,L,6,t,cam,.8,al=girl)
                B(f,s.arm,6,t,cam,.8,al=girl,rot=14*math.sin(t*7),piv=(432,810))
        for L in s.crs+s.cr2+s.door+[s.no]+s.tree: B(f,L,6,t,cam,.8)
        if lit>0: x,y=campt(410,775,cam,.8); addglow(f,s.gl,x-410,y-775,k=lit*(.92+.08*math.sin(t*6)))
        for L in s.fence: B(f,L,8,t,cam,1.1)
        if police>0:
            for L in s.car: B(f,L,9,t,cam,1.15,tx=carx)
            a=(t*2.6)%1; B(f,s.lr,9,t,cam,1.15,tx=carx,al=1 if a<.5 else .3); B(f,s.lb,9,t,cam,1.15,tx=carx,al=1 if a>=.5 else .3); addglow(f,s.pr if a<.5 else s.pb,k=police*(1-abs((a%.5)-.25)*1.6))
class Bed:
    def __init__(s,yellow,light=True):
        s.yel=yellow; wc=hexc("C99A35") if yellow else hexc("3E6076"); bg=np.zeros((H,W,3),np.uint8); blit(bg,gradpaper(wc,wc*.62,820))
        r=np.random.default_rng(3)
        if yellow:
            for i in range(9): blit(bg,torn(rect(-40+i*140,-40,44,1100),wc*1.17,821+i,rim=0,amp=2,shadow=(0,0,0,0)))
            for i in range(9):
                for j in range(8):
                    x=52+i*140;y=60+j*140+(i%2)*70
                    for k in range(5): a=k*1.256+.3; blit(bg,torn(ell(x+15*math.cos(a),y+15*math.sin(a),10,10,10),BONE*.95,830+k,rim=0,amp=1,shadow=(1,2,2,.3)))
                    blit(bg,torn(ell(x,y,8,8,10),RED*.8,836,rim=0,amp=.6,shadow=(0,0,0,0)))
        else:
            for i in range(7): blit(bg,torn(rect(-60+i*190,-60,186,1130),wc*(1+.05*((i*5)%3-1)),840+i,rim=0,amp=2,shadow=(2,2,4,.25)))
        wx=720
        for L in(torn(rect(wx-20,250,280,370),BONE*.9,850,rim=5,amp=3),torn(rect(wx,270,240,330),hexc("12294A"),851,rim=0,amp=1,shadow=(0,0,0,0)),torn(ell(wx+170,345,40,40,30),hexc("F3EAD2"),852,rim=4,amp=1,shadow=(0,0,0,0)),torn(rect(wx+114,270,12,330),BONE*.9,853,rim=0,amp=1,shadow=(0,0,0,0)),torn(rect(wx,420,240,12),BONE*.9,854,rim=0,amp=1,shadow=(0,0,0,0))): blit(bg,L)
        cur=hexc("9A3B34") if yellow else hexc("22384A")
        blit(bg,torn(smooth([(wx-60,225),(wx+40,225),(wx+20,420),(wx-10,660),(wx-70,660)],5),cur,855,rim=5,amp=3)); blit(bg,torn(smooth([(wx+205,225),(wx+310,225),(wx+320,660),(wx+262,660),(wx+225,420)],5),cur,856,rim=5,amp=3))
        for i in range(6): blit(bg,torn([(-200,1040+i*70+i*i*7),(W+200,1040+i*70+i*i*7),(W+200,1300+i*110+i*i*7),(-200,1300+i*110+i*i*7)],hexc("5B3A28")*(.8+.05*((i*5)%3)),860+i,rim=3,amp=3,shadow=(0,-3,5,.3),rimcol=hexc("9A6B4C")))
        s.bg=Layer(np.dstack([bg,np.full((H,W),255,np.uint8)]),0,0)
        wd=hexc("4A2C1E"); s.gap=torn(rect(120,960,800,190),hexc("05080D"),870,rim=0,amp=2,shadow=(0,10,20,.6))
        s.fr=[torn(smooth([(86,640),(120,560),(200,520),(290,520),(360,560),(392,640),(392,980),(86,980)],4),wd*1.1,871,rim=6,amp=3),torn(rect(92,930,46,235),wd,872,rim=4,amp=2),torn(rect(900,900,50,265),wd,873,rim=4,amp=2)]
        bl=hexc("B5483E") if yellow else hexc("6B7F8C"); s.mat=[torn(rect(120,850,800,110),BONE*.95,874,rim=5,amp=3),torn(smooth([(130,800),(200,770),(330,775),(380,815),(370,868),(140,868)],5),hexc("FFFDF5"),875,rim=5,amp=2)]
        s.bl=torn(smooth([(330,838),(520,800),(760,806),(925,836),(935,960),(925,1010),(860,985),(770,1015),(660,985),(560,1012),(450,988),(350,1008),(322,930)],6),bl,876,rim=7,amp=4)
        s.eye=eyes(600,1078,.72,880); s.eyeL=eyes(300,1078,.62,890); s.eyeR=eyes(760,1078,.62,895)
        hr=hexc("6A3B22"); s.girl=[torn(smooth([(420,850),(440,700),(500,650),(560,650),(618,700),(640,850)],6),hexc("E9E2F0"),900,rim=6,amp=3),torn(smooth([(446,640),(436,540),(470,470),(530,448),(590,470),(622,540),(614,640),(590,668),(470,668)],6),hr,901,rim=5,amp=3),torn(ell(530,570,62,68,40),SKIN*1.12,902,rim=4,amp=1.5,rimcol=hexc("FFEBD8")),torn(smooth([(464,560),(476,500),(530,484),(586,500),(598,560),(566,524),(530,518),(494,524)],5),hr,903,rim=0,amp=1.5,shadow=(0,3,5,.3)),torn(ell(508,574,7,10,14),DARK,904,rim=0,amp=.4,shadow=(0,0,0,0)),torn(ell(552,574,7,10,14),DARK,905,rim=0,amp=.4,shadow=(0,0,0,0)),torn(ell(530,606,9,6,14),RED*.7,906,rim=0,amp=.4,shadow=(0,0,0,0)),torn(smooth([(600,520),(630,528),(636,610),(606,618),(614,570)],5),RED,907,rim=4,amp=1.5),torn(smooth([(560,740),(600,690),(622,610),(644,616),(640,700),(600,780)],5),hexc("E9E2F0")*.93,908,rim=4,amp=2)]
        s.moon=glow(800,500,900,hexc("8FB4E0")*.30); y,x=np.mgrid[0:H//4,0:W//4]; s.yx=(y*4.,x*4.)
    def draw(s,f,t,cam,eye=0,girl=False,torch=None,dark=.62,pair=False,look=0,eyeset=None):
        z=1+(cam[2]-1)*.7; blit(f,s.bg,cam[0]*.7,cam[1]*.7,z,0,(W/2,900)); 
        for L in [s.gap]: B(f,L,1,t,cam,.9)
        for L in s.fr[:1]+s.mat: B(f,L,2,t,cam,.9)
        if girl:
            for L in s.girl: B(f,L,7,t,cam,.9,ty=math.sin(t*2.2)*2)
        for L in s.fr[1:]+[s.bl]: B(f,L,2,t,cam,.9)
        if torch is None and dark<1:
            cv2.convertScaleAbs(f,dst=f,alpha=dark); addglow(f,s.moon,k=1)
        if torch is not None:
            yy,xx=s.yx; m=np.clip(1.25-np.hypot((xx-torch[0])/torch[2],(yy-torch[1])/(torch[2]*.8)),0,1); m=cv2.resize((m*m*(3-2*m)*.95+.16).astype(np.float32),(W,H)); f[:]=np.clip(f*m[...,None]*1.12,0,255).astype(np.uint8)
        ES=eyeset or (s.eye if not pair else s.eyeL+s.eyeR)
        if eye>0:
            for L in ES: B(f,L,3,0,cam,.9,al=1 if eye>.05 else 0,sy=max(.05,eye),tx=look,piv=(L.cx(),L.cy()))
class Under:
    """floor level, looking under the bed"""
    def __init__(s):
        s.fl=[torn([(-200,1000+i*60+i*i*14),(W+200,1000+i*60+i*i*14),(W+200,2300),(-200,2300)],hexc("4A3022")*(.78+.07*((i*5)%3)),920+i,rim=4,amp=3,rimcol=hexc("8A6248"),shadow=(0,-4,6,.35)) for i in range(6)]
        s.dk=gradpaper(hexc("04070C"),hexc("0A1018"),926); s.top=torn(smooth([(-300,-300),(1400,-300),(1400,500),(1180,560),(1040,520),(900,585),(740,530),(600,590),(450,535),(300,588),(150,530),(0,575),(-300,520)],7),hexc("5B7487"),927,rim=9,amp=5)
        s.top2=torn(rect(-200,-200,1500,520),hexc("D8D0BC"),928,rim=6,amp=4); s.leg=[torn(rect(20,440,92,640),hexc("4A2C1E"),929,rim=5,amp=3),torn(rect(970,440,92,640),hexc("4A2C1E"),930,rim=5,amp=3)]
        s.e=eyes(540,800,1.55,935); s.beam=glow(0,0,900,hexc("FFF1C0")*.62); s.face=torn(smooth([(330,1010),(350,820),(420,690),(540,650),(660,690),(730,820),(750,1010)],7),hexc("0D141C"),940,rim=6,amp=4,rimcol=hexc("2F4350"),shadow=(0,0,0,0))
    def draw(s,f,t,cam,eye=1,look=0,beam=None,face=0,red=0):
        B(f,s.dk,0,0,cam,.5)
        if face: B(f,s.face,1,t,cam,.7,al=face)
        if eye>.04:
            for L in s.e: B(f,L,0,0,cam,.7,sy=max(.05,eye),tx=look,piv=(L.cx(),800))
        for i,L in enumerate(s.fl): B(f,L,2,0,cam,.9)
        for L in s.leg+[s.top,s.top2]: B(f,L,4,t,cam,1)
        if beam is not None: addglow(f,s.beam,beam[0],beam[1],k=beam[2])
class Items:
    def __init__(s):
        s.bg=gradpaper(hexc("26343F"),hexc("111A22"),950); s.c=[]
        def card(cx,cy,sd,ro): return torn(_r([(cx-190,cy-170),(cx+190,cy-170),(cx+190,cy+170),(cx-190,cy+170)],ro,(cx,cy)),BONE,sd,rim=8,amp=4)
        def _r(P,a,c): a=math.radians(a); return [(c[0]+(x-c[0])*math.cos(a)-(y-c[1])*math.sin(a),c[1]+(x-c[0])*math.sin(a)+(y-c[1])*math.cos(a)) for x,y in P]
        g=[card(300,440,951,-4),torn(_r(rect(160,480,280,70),-4,(300,440)),hexc("8E332C"),952,rim=5,amp=3),torn(_r(rect(166,412,268,72),-4,(300,440)),hexc("B5483E"),953,rim=5,amp=3),torn(_r(rect(172,346,256,70),-4,(300,440)),hexc("CF5F52"),949,rim=5,amp=3)]+[torn(_r(rect(x,350,16,196),-4,(300,440)),BONE*.95,948,rim=0,amp=1.5,shadow=(0,0,0,0)) for x in(215,370)]
        k=[card(780,520,954,5),torn(ell(700,520,62,62,36),LAMP,955,rim=6,amp=2),torn(ell(700,520,26,26,24),BONE,956,rim=0,amp=1,shadow=(0,0,0,0)),torn([(755,500),(910,500),(910,570),(884,570),(884,540),(862,540),(862,562),(838,562),(838,540),(755,540)],LAMP,957,rim=4,amp=1.5)]
        l=[torn(_r(rect(270,690,560,470),-2,(550,925)),hexc("F2E8D0"),958,rim=9,amp=4)]+[typed(a,56,320,y,c) for a,y,c in(("MY SHIFTS",730,RED*.85),("MON  11pm - 7am",830,INK),("TUE  11pm - 7am",905,INK),("WED  off",980,INK),("THU  11pm - 7am",1055,INK))]
        s.c=[g,k,l]; s.g=glow(540,600,1000,hexc("FFF1C0")*.28)
    def draw(s,f,t,cam,ts):
        B(f,s.bg,0,0,cam,.3)
        for i,(c,w) in enumerate(zip(s.c,ts)):
            p=(t-w)/.16
            if p>0:
                q=c[0]; px,py=q.cx(),q.cy(); sc=pop(p)
                for L in c: B(f,L,3+i,t,cam,1,s=sc,piv=(px+(0),py),al=min(1,p*2)) if False else blit(f,L,cam[0],cam[1],sc*cam[2],0,(px,py),al=min(1,p*2))
        addglow(f,s.g)
class Tape:
    def __init__(s):
        s.bg=gradpaper(hexc("0D1828"),hexc("070C16"),970); s.p=[torn(rect(60,330,960,330),hexc("14303C"),971,rim=6,amp=4,rimcol=hexc("7FA3AE")),torn(rect(60,730,960,330),hexc("14303C"),972,rim=6,amp=4,rimcol=hexc("7FA3AE"))]
        s.l=[strip("ME",56,150,330,INK,BONE,973),strip("HER",56,166,730,INK,LAMP,974)]; s.b=torn(rect(0,-100,16,200),BONE,975,rim=3,amp=1.5,shadow=(2,3,4,.3)); s.fl=torn(rect(90,890,900,9),LAMP,976,rim=2,amp=1.2,shadow=(0,0,0,0)); s.ph=torn(rect(536,300,9,790),RED,977,rim=3,amp=1); s.no=strip("NOTHING",120,W/2,895,BONE,RED,978)
    def draw(s,f,t,cam,no=None):
        B(f,s.bg,0,0,cam,.3)
        for L in s.p: B(f,L,1,t,cam,1)
        for i in range(-1,33):
            x=100+i*30-((t*90)%30); n=i+int(t*90//30); r=np.random.default_rng(n+500); talk=1 if (n//9)%2==0 else .06; a=talk*(.25+.95*r.random())
            if 80<x<985: B(f,s.b,0,0,cam,1,tx=x,ty=500,sy=max(.05,a),piv=(8,0))
        B(f,s.fl,2,t,cam,1); B(f,s.ph,3,t,cam,1)
        for L in s.l: B(f,L,4,t,cam,1.05)
        if no is not None and t>no: B(f,s.no,5,t,cam,1.1,s=pop((t-no)/.14),rot=-4)
class File:
    def __init__(s):
        s.desk=torn(rect(-200,-200,W+400,H+400),hexc("3A2A22"),980,rim=0,amp=0,shadow=(0,0,0,0),step=60); s.fo=[torn([(60,300),(420,300),(460,250),(760,250),(790,300),(1030,300),(1030,1180),(60,1180)],hexc("C9A25E"),981,rim=6,amp=3),torn(rect(110,350,860,780),hexc("F4ECD6"),982,rim=6,amp=3)]
        s.t=[typed("911 CALL LOG",66,160,395,RED*.85),typed("DATE:   OCT 1998",52,160,520),typed("ADDRESS:",52,160,610),typed("14 MAPLE STREET",60,160,680),typed("CALLER:  LILY, AGE 7",52,160,800),typed('"a man under my bed"',50,160,890,hexc("4A4A55"))]
        s.st1=stripe_text("DISCONNECTED",92,col=BONE,paper=RED,cx=540,cy=1030,seed=985); s.st2=stripe_text("PRANK",190,col=BONE,paper=RED,cx=560,cy=800,seed=986); s.yr=stripe_text("1998",150,col=INK,paper=LAMP,cx=740,cy=560,seed=987); s.g=glow(700,350,1100,hexc("FFB648")*.36)
    def draw(s,f,t,cam,dis=None,yr=None,prank=None):
        B(f,s.desk,0,0,cam,1)
        for L in s.fo: B(f,L,1,0,cam,1)
        for L in s.t: B(f,L,1,0,cam,1)
        for L,w,ro in((s.st1,dis,-5),(s.yr,yr,6),(s.st2,prank,-11)):
            if w is not None and t>w: B(f,L,3,0,cam,1.02,s=pop((t-w)/.13),rot=ro,al=min(1,(t-w)/.05))
        addglow(f,s.g)
class Line:
    def __init__(s):
        s.bg=gradpaper(hexc("1A2433"),hexc("0A101A"),990); s.pan=torn(rect(90,280,900,880),hexc("26364A"),991,rim=8,amp=4,rimcol=hexc("7F97AE")); s.tm=strip("3:12 AM",110,W/2,410,LAMP,DARK*1.5,992); s.off=torn(ell(540,790,215,215,70),hexc("5A1A16"),993,rim=10,amp=4); s.on=torn(ell(540,790,190,190,70),hexc("FF4A38"),994,rim=0,amp=3,shadow=(0,0,0,0)); s.lab=strip("SAME NUMBER",66,W/2,1090,INK,BONE,995); s.g=glow(540,790,900,hexc("FF3A2E")*.95)
    def draw(s,f,t,cam,b,lab=None):
        B(f,s.bg,0,0,cam,.3); 
        for L in(s.pan,s.tm,s.off): B(f,L,1,t,cam,1)
        B(f,s.on,1,t,cam,1,al=b); addglow(f,s.g,k=b)
        if lab and t>lab: B(f,s.lab,4,t,cam,1.05,s=pop((t-lab)/.14))
