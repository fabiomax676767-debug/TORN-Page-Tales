# Runs inside audio.py. A cheeky march with tuba and plucks; everything that grows goes "plop"; the bear has a music box of his own.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(C("roll"),.7),(C("help"),.9),(C("rise")+.4,.2),(G("rise","und"),.6),(G("catch","aufgefangen")-.1,0)]); ht=pts([(0,0),(C("roll"),.8),(C("help"),0),(G("rise","und"),.6),(G("catch","aufgefangen")-.1,0)])
for a in T["cuts"]: flip(a,.03)
end=T["total"]
def tuba(at,s,L=.2,g=.17): n=int(L*SR); q=np.arange(n)/SR; f=hz(s); x=sum(np.sin(2*np.pi*f*k*q)/k**1.3 for k in range(1,8)); add(mus,lp(x,620)*np.minimum(1,q*60)*np.clip((L-q)*18,0,1),at,g)
def march(a,b,ch=("C","G","F","G"),step=.2,g=1.,oct_=2):
    M={"C":("C","G",("E4","G4","C5")),"G":("G","D",("D4","G4","B4")),"F":("F","C",("F4","A4","C5")),"A":("A","E",("E4","A4","C5")),"D":("D","A",("D4","F4","A4")),"E":("E","B",("E4","G4","B4"))}
    i=0
    while a<b-.06:
        r0,r5,c3=M[ch[(i//8)%len(ch)]]; j=i%4
        if j in(0,2): s=r0 if j==0 else r5; tuba(a,s+str(oct_ if s in"CDEF" else oct_-1),step*.95,.17*g)
        else: [pizz(a,s,.085*g) for s in c3]
        a+=step; i+=1
def tune(a,ns,step=.2,g=.14,f=None):
    for i,s in enumerate(ns):
        if s: (f or pizz)(a+i*step,s,g)
def plop(at,size=1.,g=.4): n=int((.12+.10*size)*SR); q=np.arange(n)/SR; f0=520/size; add(fx,np.sin(2*np.pi*np.cumsum(f0*(.45+1.5*np.minimum(1,q*14/size)))/SR)*np.exp(-q*15/size)*np.minimum(1,q*300),at,g); click(at,g*.5)
def spring(at,g=.25,f=150,L=1.1): n=int(L*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*np.cumsum(f*(1+.55*np.sin(2*np.pi*(13-5*q)*q)*np.exp(-q*2.2)))/SR)*np.exp(-q*3.2)*np.minimum(1,q*200),at,g); add(fx,np.sin(2*np.pi*np.cumsum(2.7*f*(1+.4*np.sin(2*np.pi*(13-5*q)*q)*np.exp(-q*2.2)))/SR)*np.exp(-q*4.5),at,g*.4)
def toot(at,s,L=.16,g=.16): n=int(L*SR); q=np.arange(n)/SR; f=hz(s)*(1+.02*np.sin(2*np.pi*9*q)); p=np.cumsum(f)/SR; x=sum(np.sin(2*np.pi*k*p)*(1/k**.6) for k in range(1,9)); add(fx,bp(x,500,4200)*np.minimum(1,np.minimum(q*60,(L-q)*40)),at,g)
def rumble(a,b,g0,g1): n=int((b-a)*SR); q=np.arange(n)/n; add(fx,(lp(nz(n),130)*2.6+.5*lp(nz(n),420))*(.7+.3*np.sin(2*np.pi*6.5*q*(b-a)))*(g0+(g1-g0)*q)*np.minimum(1,np.minimum(q,q[::-1])*24),a,1)
def coin(at,g=.3): [add(fx,pluck(f,.9),at+d,g*k) for d,f,k in((0,2637,.6),(.07,3520,1))]
def snore(at,g=.07): n=int(1.0*SR); q=np.arange(n)/SR; add(fx,lp(np.sign(np.sin(2*np.pi*np.cumsum(46+10*np.sin(2*np.pi*.5*q))/SR))+.5*nz(n),420)*np.sin(np.pi*q)**1.6,at,g)
# throw, wait a night, plop
z1=G("hook","morgen")-.1; z2=G("hook","doppelt")-.02; whoosh(.02,.45,.24,400,2600); plop(.52,1.,.35); slap(.56,.3); march(.02,z1-.2,("C","G"),.19); tune(.02,("E5","G5",None,"C6","B5","G5","A5",None,"G5"),.19,.13); gliss(z1-.45,.6,900,300,.07); x=z1
while x<z2: slap(x,.16); x+=.09
riser(z1,z2,.14); plop(z2,2.2,.8); hit(z2,.5); spring(z2+.05,.16,170,.8); pads(z2,C("sock"),("C3","G3","E4","C5"),.09,.03,.3,2000); tune(z2+.25,("C5","E5","G5","C6"),.11,.15)
# sock, broccoli
a=C("sock"); k=G("sock","ein")-.1; k2=G("sock","jetzt")-.1; z=G("sock","weggeworfen"); march(a,k,("F","C"),.2,.9); whoosh(z,.45,.16,400,2400); plop(z+.4,.8,.3); L=[k,k+(k2-k)*.34,k+(k2-k)*.67]; [(plop(q,1.2+j*.7,.55+.1*j),[pizz(q+.05+i*.06,s,.13) for i,s in enumerate((("C5","E5","G5"),("D5","F5","A5"),("E5","G5","B5"))[j])]) for j,q in enumerate(L)]; march(k2,C("brokk"),("C","G"),.2); tune(k2,("G5",None,"E5","G5","C6",None,"G5"),.2,.14); creak(k2+.2,.4,.05)
a=C("brokk"); k=G("brokk","inzwischen")-.1; march(a,C("teddy"),("A","D","G","C"),.19,.9); tune(a,("E5","C5","A4","C5","D5","F5","A5","F5"),.19,.12); whoosh(a+.1,1.0,.08,300,1500); [box(k+.05+i*.1,s,.12,2) for i,s in enumerate(("G5","C6","E6"))]
# the brother
a=C("teddy"); z=G("teddy","weggeworfen")+.05; k=G("teddy","weil")-.12; pads(a,k,("D3","A3","F4"),.06,.1,.2,1000); [tuba(a+.1+i*.4,s,.3,.15) for i,s in enumerate(("D2","D2","A1","D2"))]; whoosh(z-.1,.5,.2,400,2400); plop(z+.38,1.1,.4); drain(z+.5,.06,700,200)
[toot(k+.02+i*.17,s,.15,.10) for i,s in enumerate(("C5","C5","E5","Db5","G5","Gb5","F5","E5","C5","D5"))if k+.02+i*.17<C("door")-.1]
a=C("door"); k=G("door","so")-.12; pads(a,C("again"),("F3","C4","A4"),.08,.2,.3,1700); creak(a+.5,.5,.06); [box(a+.2+i*.3,s,.15,3) for i,s in enumerate(("C5","F5","A5","G5","F5","A5","C6","A5"))]; plop(a+1.0,.7,.2); shimmer(k+.1,.04)
a=C("again"); k1=G("again","noch",1)-.12; k2=G("again","noch",2)-.12; z=G("again","weggeworfen")-.25; march(a,k1,("A",),.17,1.1); whoosh(z,.45,.24,400,2400); slam(z+.4,.5); plop(z+.42,1.4,.4); march(k1,k2,("D",),.12,1.1); [creak(k1+.05+i*.25,.24,.09) for i in range(3)]; march(k2,C("street"),("E",),.10,1.2); n=int((C("street")-k2)*SR); q=np.arange(n)/SR; add(fx,bp(np.sign(np.sin(2*np.pi*np.cumsum(70+22*np.sin(2*np.pi*3*q))/SR)),120,900)*np.minimum(1,np.minimum(q,q[::-1])*12),k2,.10)
# too big
a=C("street"); hit(a+.15,1.1); plop(a+.12,3.6,.8); slam(a+.2,.5); add(fx,sub(40,1.8),a+.15,.6); pads(a+.1,C("stare"),("C2","G2","Eb3","C4"),.11,.05,.3,1100); [tuba(a+.6+i*.42,s,.38,.2) for i,s in enumerate(("C2","B1","Bb1","A1"))]
a=C("stare"); pads(a,C("in"),("Ab2","Eb3","B3","D4"),.09,.05,.3,900); [pizz(a+.05+i*.09,s,.10) for i,s in enumerate(("D5","Eb5")*7)]; heart(a,C("in"),.4,.5,130)
a=C("in"); k=G("in","er",1)-.1; pads(a,C("quake"),("F2","C3","A3","E4"),.10,.4,.4,1400); [box(a+.1+i*.36,s,.16,3.6) for i,s in enumerate(("A4","C5","E5","D5","C5","A4","G4","F4"))if a+.1+i*.36<C("quake")-.2]
# the ground shakes
a=C("quake"); rumble(a,C("gum"),.25,.45); add(fx,sub(38,1.6),a,.8); x=a
while x<C("gum")-.1: slap(x,.13*r.uniform(.5,1)); click(x+.03,.15); x+=.085
pads(a,C("gum"),("C2","G2","Gb3"),.09,.05,.2,900)
a=C("gum"); k=G("gum","auf")-.12; march(a,k,("G","C"),.22,.8); [(add(fx,bp(nz(int(.06*SR)),1500,6000)*np.exp(-np.arange(int(.06*SR))/SR*50),q-.04,.4),plop(q,.55,.32)) for q in(G("gum","spuckt")+.1,G("gum","jahren"),G("gum","kaugummi")+.15,G("gum","fenster")-.1)]; pads(k,C("roll"),("C3","G3","C4","Gb4"),.12,.1,.2,1500); hit(k+.1,.8); [tuba(k+.1+i*.3,s,.28,.22) for i,s in enumerate(("C2","Db2","C2","B1"))]
a=C("roll"); z=G("catch","aufgefangen")-.1; rumble(a,C("rise"),.30,.75); rumble(C("rise"),C("catch"),.35,.2); rumble(C("catch"),z,.3,.8); pattern(a,C("help"),("C5","B4","C5","Eb5","D5","C5","B4","G4"),.095,.17); pads(a,C("help"),("C2","G2","Eb3","Gb3"),.11,.05,.2,1200); k=G("fell","und")-.1; cheer(C("fell"),C("help")-.2,.11); steps(C("fell"),k+.2,.09,.16); tr=G("fell","hingefallen"); gliss(tr-.05,.35,800,250,.09); slam(tr+.25,.7);
a=C("help"); heart(a,C("rise"),.8,.9,140); pads(a,C("rise"),("Ab2","D3","F3","B3"),.12,.05,.2,1000)
# he gets up all the same
a=C("rise"); k=G("rise","und")-.1; pads(a,k,("A2","E3","C4","G4"),.10,.2,.2,1500); [box(a+.1+i*.3,s,.18,3.4) for i,s in enumerate(("A4","C5","E5","G5","E5","C5"))if a+.1+i*.3<k]; pads(k,C("catch"),("F2","C3","A3","F4","C5"),.16,.4,.2,2400); [tuba(k+i*.3,s,.28,.2) for i,s in enumerate(("F2","G2","A2","B2","C3","C3"))if k+i*.3<C("catch")]; [slam(k+q,.45) for q in(.35,.8)]; slam(k+1.25,.95); add(fx,sub(40,1.6),k+1.25,.6)
a=C("catch"); pads(a,z,("G2","D3","B3","F4"),.13,.05,.05,2200); riser(a,z,.22); hit(z,1.2); plop(z,3.2,.9); spring(z+.03,.42,105,1.5); slam(z+.02,.7); k=G("catch","mit")-.1; pads(z+.15,C("ear"),("C3","G3","E4","G4","C5"),.16,.05,.4,2600); spring(k+.05,.14,160,.8); cheer(k,C("ear")+.6,.07); tune(k+.1,("G5","C6","E6",None,"D6","E6"),.13,.14,box)
# in the left ear
a=C("ear"); k=G("ear","im")-.12; pads(a,C("none"),("F2","C3","A3","E4"),.10,.4,.4,1300); [box(a+.1+i*.34,s,.15,3.6) for i,s in enumerate(("C5","A4","F4","A4","C5","F5","E5","C5","A4","G4"))if a+.1+i*.34<C("none")-.1]; snore(a+.5); snore(a+2.2,.06)
march(C("none"),C("end"),("C","F"),.2,.9); tune(C("none"),("E5","G5","C6","G5","A5","F5","G5"),.2,.13)
# pocket money
a=C("end"); k=G("end","jeden")-.1; zz=G("end","taschengeld")-.06; [pizz(a+.05+i*.2,s,.17) for i,s in enumerate(("G4","E4","C4"))]; whoosh(k+.2,.4,.10,500,2600); coin(k+.68,.30); plop(k+.7,.7,.25); hit(zz,.8); pads(zz,END-.05,("C3","G3","E4","G4","C5"),.15,.03,.9,2600); [coin(zz+.12+i*.13,.22) for i in range(5)]; shimmer(zz+.3,.06); march(zz+.45,END-.5,("C","F","G","C"),.18,1.1); tune(zz+.45,("E5","G5","C6",None,"A5","F5","A5",None,"B5","G5","D6","B5","C6",None,"C6"),.18,.15)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.72; dr=mus/.05*1.05
