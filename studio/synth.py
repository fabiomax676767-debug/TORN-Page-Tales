# Instruments and effects for the 3D stories. Use in sound.py: exec(open(os.path.join(HERE_,"synth.py")).read()) after HERE_=os.path.dirname(os.path.dirname(STORY)).
# Then: mu/ht levels, pads, box, pattern, pizz, bell, shimmer, drain, steps, thunder, creak, slam, cheer, whoosh, meow; music into mus, effects into fx, and at the end dr=mus/.05*1.05
G=lambda tag,word,n=0:wt(tag,word,n)
mus=np.zeros(N); NT={n:i for i,n in enumerate(("C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B"))}
hz=lambda s:440*2**((NT[s[:-1]]+12*(int(s[-1])+1)-69)/12)
def pads(a,b,notes,g=.05,at=.4,re=.6,bright=1500):
    n=int((b-a+re)*SR); q=np.arange(n)/SR; x=np.zeros(n)
    for k,s in enumerate(notes):
        f=hz(s)
        for d in(.9975,1,1.003): x+=np.sin(2*np.pi*f*d*q+k*d*9)+.35*np.sin(4*np.pi*f*d*q+k)+.16*np.sin(6*np.pi*f*d*q)
    add(mus,lp(x,bright)*np.minimum(1,q/at)*np.clip((b-a+re-q)/re,0,1)*(1+.06*np.sin(2*np.pi*4.6*q)),a,g/len(notes))
def box(at,s,g=.15,L=2.6): add(mus,pluck(hz(s),L)+.12*pluck(hz(s)*2,L),at,g)
def pizz(at,s,g=.16): n=int(.5*SR); q=np.arange(n)/SR; f=hz(s); add(mus,(np.sin(2*np.pi*f*q)+.5*np.sin(4*np.pi*f*q)+.22*np.sin(6*np.pi*f*q))*np.exp(-q*11)*np.minimum(1,q*500),at,g)
def pattern(a,b,notes,step=.21,g=.15,f=pizz):
    i=0
    while a<b-.05:
        s=notes[i%len(notes)]
        if s: f(a,s,g*(1 if i%4==0 else .72))
        a+=step; i+=1
def bell(at,g=.10):
    for d,f in((0,2093),(.09,2637),(.21,2093)): add(fx,pluck(f,1.6),at+d,g)
def shimmer(at,g=.05,ns=("C6","E6","G6","C7","E7","G7")):
    for i,s in enumerate(ns): add(fx,pluck(hz(s),2.0),at+i*.055,g*(1-.07*i))
def drain(at,g=.12,top=1250,low=170,L=.6):  # a colour runs out: a falling whistle, bubbles, a small stone knock
    n=int(L*SR); q=np.arange(n)/SR; f=low+(top-low)*(1-q/L)**1.7; add(fx,np.sin(2*np.pi*np.cumsum(f*(1+.03*np.sin(2*np.pi*15*q)))/SR)*np.minimum(1,q*60)*(1-q/L)**.5,at,g)
    for i in range(7): m=int(.05*SR); p=np.arange(m)/SR; add(fx,np.sin(2*np.pi*(700+260*i)*(1+3*p)*p)*np.exp(-p*70),at+.05+i*.055,g*.7)
    m=int(.16*SR); p=np.arange(m)/SR; add(fx,(np.sin(2*np.pi*160*p)*np.exp(-p*30)+.5*bp(nz(m),900,3200)*np.exp(-p*60)),at+L*.95,g*1.9)
def step(at,g=.10): n=int(.12*SR); q=np.arange(n)/SR; add(fx,lp(nz(n),1100)*1.5*np.exp(-q*30)*np.minimum(1,q*200),at,g)
def steps(a,b,d=.23,g=.10):
    i=0
    while a<b: step(a,g*(1 if i%2 else .8)); a+=d; i+=1
def thunder(at,g=.5,L=3.2): n=int(L*SR); q=np.arange(n)/SR; add(fx,(lp(nz(n),160)*3.2*np.exp(-q*1.2)+bp(nz(n),200,1500)*np.exp(-q*9)*.8)*np.minimum(1,q*60)*(1+.5*np.sin(2*np.pi*5.3*q+np.sin(9*q))),at,g)
def creak(at,L=.8,g=.05): n=int(L*SR); q=np.arange(n)/SR; add(fx,bp(np.sign(np.sin(2*np.pi*np.cumsum(58+34*np.sin(2*np.pi*1.3*q))/SR)),400,2600)*np.sin(np.pi*q/L)**.6,at,g)
def slam(at,g=1): hit(at,.9*g); slap(at,.6*g); add(fx,knock(),at+.02,.5*g)
def cheer(a,b,g=.05):
    n=int((b-a)*SR); q=np.arange(n)/SR; x=np.zeros(n)
    for k in range(14):
        f=r.uniform(210,520); v=np.cumsum(f*(1+.10*np.sin(2*np.pi*r.uniform(.5,1.6)*q+k)+.012*np.sin(2*np.pi*r.uniform(5,7)*q)))/SR; y=np.sign(np.sin(2*np.pi*v))*.5+np.sin(2*np.pi*v); x+=(bp(y,650,1250)+.6*bp(y,2200,3000))*(.5+.5*np.sin(2*np.pi*r.uniform(.4,1.1)*q+k*2))
    add(fx,(x/14+.35*bp(nz(n),900,4200)*.4)*np.minimum(1,q/.35)*np.clip((b-a-q)/1.2,0,1),a,g)
def whoosh(at,L=1.2,g=.2,a=250,b=2600,up=True):  # air rushing past
    n=int(L*SR); q=np.arange(n)/n; x=nz(n); lo=bp(x,a,b*.4); hi=bp(x,b*.4,b); k=q if up else 1-q; add(fx,(lo*(1-k)+hi*k)*np.sin(np.pi*q)**1.1,at,g)
def gliss(at,L=1.0,a=220,b=880,g=.06): n=int(L*SR); q=np.arange(n)/SR; f=a*(b/a)**(q/L); add(fx,np.sin(2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*7*q)))/SR)*np.sin(np.pi*q/L)**.6,at,g)
def tower(at,f=196,g=.3,L=3.4):  # big clock bell
    n=int(L*SR); q=np.arange(n)/SR; add(fx,sum(a*np.sin(2*np.pi*f*m*q)*np.exp(-q*d) for m,a,d in((.5,.5,.9),(1,1,1.2),(1.19,.55,1.7),(1.5,.4,2.2),(2,.5,2.6),(2.74,.3,3.6),(4.1,.16,6)))*np.minimum(1,q*600),at,g)
def meow(at,g=.12): n=int(.62*SR); q=np.arange(n)/SR; k=q/.62; f=np.interp(k,[0,.25,.6,1],[520,860,760,430]); p=np.cumsum(f)/SR; x=np.sin(2*np.pi*p)+.6*np.sin(4*np.pi*p)+.45*np.sin(6*np.pi*p)+.2*np.sin(8*np.pi*p); add(fx,bp(x,500,3400)*np.sin(np.pi*k)**.55,at,g)
def bubbles(a,b,g=.05,k=16):
    for i in range(k): m=int(.06*SR); p=np.arange(m)/SR; f=r.uniform(500,1500); add(fx,np.sin(2*np.pi*f*(1+4*p)*p)*np.exp(-p*60),a+(b-a)*i/k+r.uniform(0,.05),g)
