# Runs inside audio.py. Every door that jumps out of the ground has its chord, every door that vanishes its puff. The tune that mum hums while she washes up is there from the start, very quietly, when somebody talks about home; the old woman knows it. At the end it is played once in full.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0)]); ht=pts([(0,0)])
for a in T["cuts"]: flip(a,.026)
end=T["total"]
TUNE=(("G4",1),("C5",1),("D5",1),("E5",2),("G5",1),("E5",1),("D5",1),("C5",2),("A4",1),("C5",1),("D5",1),("E5",1.5),("D5",.5),("C5",3))
def tune(at,beat=.36,g=.15,n=99,f=None,o=0,b=1e9):
    for s,d in TUNE[:n]:
        s_=s[:-1]+str(int(s[-1])+o)
        if at<b: (f or (lambda t,x,l: box(t,x,g,3.4)))(at,s_,d*beat)
        at+=d*beat
    return at
def summ(at,s,L,g=.05): # humming
    n=int((L+.05)*SR); q=np.arange(n)/SR; f=hz(s)/2*(1+.010*np.sin(2*np.pi*5*q)*np.minimum(1,q*3)); p=np.cumsum(f)/SR; x=np.sin(2*np.pi*p)+.55*np.sin(4*np.pi*p)+.25*np.sin(6*np.pi*p)+.1*np.sin(8*np.pi*p); add(mus,lp(x,1300)*np.minimum(1,q*16)*np.clip((L+.05-q)*18,0,1),at,g)
def pop(at,g=.35,f=700): n=int(.09*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*np.cumsum(f*(1+5*q))/SR)*np.exp(-q*40),at,g); click(at,g*.5)
def door_in(at,ch=("C5","E5","G5","C6"),g=.10): whoosh(at-.05,.4,.16,250,2600); add(fx,knock(),at+.24,.35); slap(at+.24,.22); [add(fx,pluck(hz(s),2.2),at+.05+i*.05,g*(1-.1*i)) for i,s in enumerate(ch)]
def door_open(at,g=.05): creak(at,.35,g); add(fx,pluck(2350,.6),at,.05)
def door_shut(at,g=.6): slam(at,g*.7); click(at+.02,g*.6)
def puff(at,g=.25): n=int(.5*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),500,5200)*np.exp(-q*9)*np.minimum(1,q*200),at,g); [add(fx,pluck(hz(s),1.6),at+.03+i*.05,.05) for i,s in enumerate(("G6","E6","C6","G5"))]
def sea_(a,b,g=.08): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),260,1800)*(.4+.6*np.sin(np.pi*((q/1.7)%1))**2)*np.minimum(1,np.minimum(q,q[::-1])*6),a,g)
def windy(a,b,g=.09,lo=160,hi=700): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),lo,hi)*(.5+.5*np.sin(2*np.pi*.4*q+1))*np.minimum(1,np.minimum(q,q[::-1])*3),a,g)
def crick(a,b,g=.014): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*4300*q)*np.clip(np.sin(2*np.pi*23*q),0,1)*np.clip(np.sin(2*np.pi*1.1*q)*3,0,1)*np.minimum(1,np.minimum(q,q[::-1])*4),a,g)
def wasch(a,b,g=.07): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,(bp(nz(n),500,3200)*(.25+.75*np.clip(np.sin(2*np.pi*1.7*q),0,1)**2))*np.minimum(1,np.minimum(q,q[::-1])*8),a,g); bubbles(a+.1,b-.1,g*.45,int((b-a)*5))
def klirr(at,g=.08): add(fx,pluck(2350,.5),at,g); add(fx,pluck(3130,.4),at+.015,g*.6)
def brumm(at,L=1.1,g=.5): n=int(L*SR); q=np.arange(n)/SR; f=np.interp(q/L,[0,.2,.7,1],[95,150,120,60])*(1+.16*np.sin(2*np.pi*31*q)); p=np.cumsum(f)/SR; x=np.sign(np.sin(2*np.pi*p))+.6*np.sin(2*np.pi*.5*p)+.8*bp(nz(n),200,1700); add(fx,np.tanh(lp(x,1900)*1.6)*np.minimum(1,q*14)*np.clip((L-q)*4,0,1),at,g)
def oom(a,b,bs,ch,st=.27,g=.2):
    i=0
    while a<b-.08:
        if i%2==0: pizz(a,bs[(i//2)%len(bs)],g)
        else: [pizz(a,s,g*.42) for s in ch[(i//4)%len(ch)]]
        a+=st; i+=1
# doors to everywhere
z=G("hook","nur")-.02; sea_(0,1.3,.09); door_open(.02,.05); [add(fx,pluck(hz(s),2.4),.02+i*.05,.09) for i,s in enumerate(("C5","E5","G5","C6"))]; door_in(.65,("D5","F5","A5","D6")); door_in(1.25,("E5","G5","B5","E6")); oom(.1,z,("C3","G2","A2","F2"),(("E4","G4"),("C4","E4")),.24,.2); [box(.14+i*.24,s,.13,2.4) for i,s in enumerate(("G5","E5","G5","C6","B5","G5","A5","E5","F5","G5"))if .14+i*.24<z]; pads(0,z,("C3","G3","E4"),.07,.05,.1,1800); steps(.1,z,.16,.12)
for i in range(3): door_shut(z+.1*i+.02,.5); puff(z+.1*i+.10,.18)
gliss(z+.3,.5,620,240,.06)
# the neighbour
a=C("toilet"); k=G("toilet","aber")-.15; z=G("toilet","dringend")+.02; b_=C("dino"); [pizz(a+i*.17,s,.15) for i,s in enumerate(("C4","E4","G4","A4","G4","E4","C4","E4","G4","C5","A4","G4")) if a+i*.17<k]; pads(a,k,("C3","G3","E4"),.06,.05,.1,1700); door_in(k-.1); x=k+.1
while x<z: pizz(x,"E4",.13); x+=.105
door_open(z,.07); n_=int(1.1*SR); q_=np.arange(n_)/SR; f_=np.interp(q_,[0,.15,1.1],[500,900,240]); add(fx,(bp(nz(n_),350,2600)*(.6+.4*np.sin(2*np.pi*9*q_))+.35*np.sin(2*np.pi*np.cumsum(f_)/SR)*bp(nz(n_),4,30)*3)*np.minimum(1,np.minimum(q_*10,(1.1-q_)*3)),G("toilet","klo")+.12,.17); [tone(z+.12+i*.22,.2,(hz(s),hz(s)*1.5),.045) for i,s in enumerate(("E4","Eb4","D4"))]
# the dinosaurs
a=C("dino"); z=G("dino","zu")-.05; k=G("dino","wir")-.12; oom(a,z,("D3","A2"),(("F4","A4"),),.24,.18); door_open(a+.15); [box(a+.1+i*.24,s,.12,2) for i,s in enumerate(("A4","D5","F5","A5"))]; pads(z,k,("D2","Ab2","D3"),.13,.1,.1,900); hit(z+.15,.8); brumm(z+.25,.95,.34); add(fx,sub(46,1.0),z+.2,.7); cheer(z+.4,k+.1,.03); oom(k,C("uncle"),("C3","G2"),(("E4","G4"),),.27,.13); tick(k+.4,.2); tick(k+.94,.2); add(fx,knock(),k+.02,.3)
# the south pole
a=C("uncle"); z=G("uncle","zu")-.12; k=G("uncle","mein")-.12; windy(a,C("moon"),.13); [click(a+.35+i*.6,.3) for i in range(2)]; pads(a,z,("F3","A3","C4"),.07,.1,.1,1800); [box(a+.1+i*.27,s,.12,2.2) for i,s in enumerate(("F5","A5","C6","A5","G5")) if a+.1+i*.27<z]; door_shut(z,.8); puff(z+.28,.26); gliss(z+.1,.7,520,170,.08); pads(k,C("moon"),("D3","A3","F4"),.09,.1,.3,1000); x=k+.05; i=0
while x<C("moon")-.1: step(x,.26); pizz(x,("D3","A2")[i%2],.14); x+=.52; i+=1
def quak(at,g=.05): n=int(.16*SR); q=np.arange(n)/SR; add(fx,bp(np.sign(np.sin(2*np.pi*np.cumsum(330+130*np.sin(np.pi*q/.16))/SR)),500,2400)*np.sin(np.pi*q/.16),at,g)
quak(k+.9); quak(k+1.7,.04); quak(k+1.92,.04)
# bedtime: her tune for the first time
a=C("moon"); pads(a,C("socks"),("C3","G3","E4","D5"),.10,.2,.3,1700); shimmer(a+.1,.03); slap(a+.3,.12); slap(a+.75,.12); a=C("socks"); pads(a,C("night"),("F2","C3","A3","E4"),.10,.2,.4,1500); tune(a+.05,.30,.12,9); slide(G("socks","socken")-.05,.4,.07)
# the door in the night
a=C("night"); z=G("night","tür")-.25; k=G("night","von")-.12; crick(a,z,.016); x=a+.1
while x<z: tick(x,.13); x+=.5
pads(a,z,("A2","E3"),.05,.3,.05,600); door_in(z,("A4","C5","E5","A5"),.12); hit(z+.22,.8); pads(z+.2,C("woman"),("A2","E3","C4","B4"),.11,.1,.4,900); heart(z+.4,C("woman"),.4,.65,84); click(k-.25,.5); creak(k+.05,.7,.07); creak(k+.8,.7,.07); [box(k+.55+i*.42,s,.12,4) for i,s in enumerate(("E5","C5","B4"))]
a=C("woman"); pads(a,C("mama"),("D3","A3","F4"),.10,.3,.3,1200); steps(a+.1,a+1.0,.42,.12); [box(a+.2+i*.5,s,.12,4) for i,s in enumerate(("A5","F5","D5","E5","C5"))]; k=G("woman","barfuß")-.1; step(k+.1,.2)
a=C("mama"); pads(a,C("stairs"),("F2","C3","A3"),.08,.2,.5,1000); hit(a+.02,.35); box(a+1.25,"G4",.12,4); box(a+1.5,"C5",.12,4)
# down the stairs
a=C("stairs"); z=G("stairs","stufe")+.05; z2=G("stairs","knarrt")-.05; pads(a,z,("A2","E3","G3"),.08,.2,.2,800); x=a+.15; i=0
while x<z-.1: step(x,.22); pizz(x,("A3","G3","E3","D3","C3")[i%5],.13); x+=.40; i+=1
whoosh(z,.45,.10,300,1800); step(z+.55,.26); pizz(z+.55,"C4",.13); n_=int(.75*SR); q_=np.arange(n_)/SR; add(fx,bp(np.sign(np.sin(2*np.pi*np.cumsum(np.interp(q_,[0,.3,.75],[95,190,70]))/SR)),350,2800)*np.sin(np.pi*q_/.75)**.5,z2,.22); hit(z2,.3)
# mum hums
a=C("kitchen"); e_=C("scar"); wasch(a,C("scar"),.08); klirr(a+.5,.07); klirr(a+1.3,.05); tune(a+.05,.34,1,8,lambda t,s,l: summ(t,s,l*.92,.085),0,C("justlook")+1.6); pads(a,C("scar"),("C3","G3","E4"),.07,.2,.4,1300)
a=C("scar"); k=G("scar","genau")-.12; pads(a,k,("A2","E3","C4","G4"),.10,.3,.3,1100); riser(k-.9,k+.05,.08); hit(k+.05,.7); pads(k,C("years"),("F2","C3","A3","E4"),.12,.05,.4,1500); [box(k+.1+i*.3,s,.14,4) for i,s in enumerate(("G4","C5","D5","E5"))]; heart(k+.2,C("years"),.35,.45,70)
# seventy years back
a=C("years"); k1=G("years","nicht")-.1; k2=G("years","nicht",1)-.1; k3=G("years","in")-.1; pads(a,k1,("D3","A3","F4"),.12,.2,.2,1600); x=a+.1; d=.03
while x<k1: tick(x,.10); x+=.055
whoosh(a+.1,k1-a,.12,300,3000,False); [add(fx,pluck(hz(s),2),a+.2+i*.2,.05) for i,s in enumerate(("A5","F5","D5","A4","F4","D4"))]; sea_(k1-.1,k2+.2,.07); pads(k1,k2,("G2","D3","B3"),.11,.1,.2,1400); pads(k2,k3,("A2","E3","C4"),.11,.1,.2,1500); shimmer(k2+.2,.03); steps(a+.2,k3+.5,.4,.12); pads(k3,C("nosocks"),("F2","C3","A3","C5"),.16,.1,.4,2200); door_open(k3-.1,.05); tune(k3+.05,.26,.17,5)
# socks
a=C("nosocks"); k=G("nosocks","du")-.15; pads(a,k,("G2","D3","B3"),.09,.1,.3,1100); wasch(a,k,.03); hit(k+.05,.3); pads(k,C("dishes"),("C3","G3","E4","G4"),.15,.3,.5,1900); tune(k+.35,.34,.15,8)
# washing up together
a=C("dishes"); wasch(a,C("closed")-.1,.10); [klirr(a+x_,g_) for x_,g_ in((.3,.09),(1.1,.07),(1.75,.08),(2.5,.06))]; pads(a,C("closed"),("F2","C3","A3","E4"),.12,.2,.4,1700); tune(a+.05,.27,1,99,lambda t,s,l: summ(t,s,l*.92,.075),0,C("closed")-.1); [box(a+.05+i*.54,s,.11,3.4) for i,s in enumerate(("C5","E5","A5","G5","E5"))]
# gone
a=C("closed"); z=G("closed","zugegangen")+.15; pads(a,z,("A2","E3","C4"),.11,.2,.3,1200); [box(a+.1+i*.4,s,.12,4) for i,s in enumerate(("E5","D5","C5"))]; creak(z-.7,.6,.05); door_shut(z,.55); puff(z+.28,.2); crick(z+.5,C("know"),.012)
a=C("know"); pads(a,C("end"),("F2","C3","G3","A3"),.11,.3,.3,1500); [box(a+.1+i*.36,s,.15,3.6) for i,s in enumerate(("G4","C5","D5","E5"))]
# down to mum
a=C("end"); k=G("end","treppe")-.35; k2=T["en"][TG["end"]]-.12; oom(a,k2,("C3","G2"),(("E4","G4"),),.2,.18); steps(a,k2,.13,.24); creak(k+.45,.3,.10); pads(k2,END-.05,("C3","G3","E4","C5"),.17,.1,.7,2500); slide(k2+.05,.3,.08); klirr(k2+.35,.06); tune(k2+.05,.27,.19,9); tune(k2+.05,.27,1,9,lambda t,s,l: summ(t,s,l*.92,.05)); shimmer(k2+1.3,.05)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.70; dr=mus/.05*1.05
