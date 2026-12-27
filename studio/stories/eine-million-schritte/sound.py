# Runs inside audio.py. Every step clicks. Seagulls, a small steam train, the sea; a ukulele tune that comes back slow at the end.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(C("rails")+.2,.35),(C("train"),.9),(G("run","zehn")+.55,0)]); ht=pts([(0,0),(C("train"),.7),(G("run","zehn")+.55,0)])
for a in T["cuts"]: flip(a,.03)
end=T["total"]
def uke(at,ns,g=.10,d=.022):
    for i,s in enumerate(ns): add(mus,pluck(hz(s),1.1)*np.exp(-np.arange(int(1.1*SR))/SR*3.2),at+i*d,g*(1-.07*i))
def strum(a,b,chs,step=.25,g=.085):
    i=0; pat=(1,0,.6,.8,0,.8,.6,0)
    while a<b-.08:
        k=pat[i%8]
        if k: uke(a,chs[(i//8)%len(chs)] if i%8 not in(3,7) else chs[(i//8)%len(chs)][::-1],g*k)
        a+=step; i+=1
Cc=("G4","C4","E4","C5"); Fc=("A4","C4","F4","C5"); Gc=("G4","D4","G4","B4"); Am=("A4","C4","E4","A4"); Dm=("A4","D4","F4","A4"); Em=("G4","E4","G4","B4")
def tock(at,g=.3,f=1500): click(at,g); add(fx,pluck(f,.12),at,g*.35)
def gullcry(at,g=.07):
    for j,(d,L) in enumerate(((0,.34),(.40,.22),(.68,.2))):
        n=int(L*SR); q=np.arange(n)/SR; f=np.interp(q/L,[0,.2,1],[900,1500,1050]); p=2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*31*q)))/SR; add(fx,(np.sin(p)+.5*np.sin(2*p)+.3*np.sin(3*p))*np.sin(np.pi*q/L)**.5,at+d,g*(1-.2*j))
def waves(a,b,g=.10,per=3.4):
    n=int((b-a)*SR); q=np.arange(n)/SR; e=.35+.65*np.sin(np.pi*((q/per)%1))**2; add(fx,(bp(nz(n),250,1500)*e+.35*bp(nz(n),1800,7000)*e**3)*np.minimum(1,np.minimum(q,q[::-1])*3),a,g)
def splash(at,g=.4): n=int(.7*SR); q=np.arange(n)/SR; add(fx,(bp(nz(n),500,3500)*np.exp(-q*7)+.7*bp(nz(n),2500,9000)*np.exp(-np.abs(q-.08)*9))*np.minimum(1,q*120),at,g); bubbles(at+.1,at+.6,g*.12,9)
def horn(at,L=.9,g=.16): n=int(L*SR); q=np.arange(n)/SR; add(fx,lp(sum(np.sign(np.sin(2*np.pi*f*q*(1+.004*np.sin(2*np.pi*5*q)))) for f in(466,587,740)),2600)*np.minimum(1,np.minimum(q*18,(L-q)*9)),at,g/3)
def chuff(a,b,d=.16,g0=.1,g1=.4):
    x=a
    while x<b: k=(x-a)/(b-a); n=int(.14*SR); q=np.arange(n)/SR; add(fx,(bp(nz(n),200,2400)*np.exp(-q*24)+.8*np.sin(2*np.pi*70*q)*np.exp(-q*20)),x,g0+(g1-g0)*k); x+=d
def bellx(a,b,g=.09):
    x=a
    while x<b: add(fx,pluck(1240,.5),x,g); add(fx,pluck(1660,.4),x,g*.6); x+=.42
# the last steps of a man
z=G("hook","stehen")-.02; x=z-.3*14
while x<z-.02:
    k=max(0,round((z-x)/.3)); 
    if x>0: step(x,.22); tock(x,.20 if k>5 else .34,1100+60*(14-k))
    x+=.3
strum(.04,G("hook","danach")-.1,(Cc,Am),.21,.10); pads(0,z,("C3","G3","E4"),.05,.1,.1); riser(z-1.1,z,.12); slam(z,.95); creak(z+.05,.4,.10); pads(z,C("post"),("A2","E3","C4"),.09,.03,.3,900); gullcry(z+.6,.06)
# the postman, the rich, the match
k=G("post","wir")-.12; strum(C("post"),C("rich"),(Fc,Cc),.22,.10); pads(C("post"),C("rich"),("F2","C3","A3"),.05,.2); gullcry(C("post")+1.3,.05); [box(k+.1+i*.2,s,.11,2) for i,s in enumerate(("A5","C6","G5"))]; tock(k+1.3,.35,2300)
a=C("rich"); k=G("rich","und")-.12; [pizz(a+i*.21,s,.17) for i,s in enumerate(("C4","G4","E4","G4","C4","G4","D4","G4","B3")) if a+i*.21<k]; pads(a,k,("C3","G3","E4","B4"),.08,.1); [add(mus,pluck(hz(s),1),a+.1+i*.12,.09) for i,s in enumerate(("G5","B5","D6"))]; steps(a,k,.39,.14)
strum(k,C("oma"),(Gc,),.17,.10); [slap(k+q,.3) for q in(.35,.8,1.0)]; hit(k+1.42,.35); cheer(k+1.35,C("oma")+.3,.05); slide(k+.1,.9,.06)
# grandma and the sea on the wall
a=C("oma"); k=G("oma","seit")-.1; pads(a,k,("F2","C3","A3","E4"),.08,.3,.4,1200); [box(a+.2+i*.42,s,.13,3) for i,s in enumerate(("A4","C5","E5","C5"))]; tock(G("oma","hundert"),.5,1800); shimmer(G("oma","hundert")+.05,.035); pads(k,C("sea"),("D3","A3","F4"),.08,.3,.4,1100); [box(k+.1+i*.42,s,.12,3) for i,s in enumerate(("F5","D5","A4","D5","C5"))]; x=k
while x<C("sea"): click(x,.10); x+=.5
waves(C("sea"),C("never")+1.6,.10,2.4); pads(C("sea"),C("never"),("C3","G3","E4"),.09,.2,.3,1500); [box(C("sea")+.1+i*.3,s,.15,3) for i,s in enumerate(("E5","G5","C6"))]
k=G("never","und")-.1; pads(C("never"),k,("A2","E3","C4","G4"),.08,.3,.3,1300); strum(k,C("barrow"),(Fc,),.18,.11); x=k+.1
while x<C("barrow"): slap(x,.10); x+=.285
# off to the beach
a=C("barrow"); strum(a,C("hat"),(Cc,Fc,Gc,Cc),.19,.12); pads(a,C("hat"),("C3","G3","E4"),.07,.1); [box(a+.05+i*.38,s,.13,2.4) for i,s in enumerate(("E5","G5","A5","G5","E5","D5","E5","G5","C6","B5"))]; steps(a,C("hat"),.39,.12); x=a+.1
while x<C("hat"): creak(x,.3,.035); x+=.78
a=C("hat"); z=G("hat","hut")+.1; k=G("hat","ich")-.1; whoosh(a,z-a+.5,.34,250,2400); whoosh(z-.1,1.3,.34,400,3600); gliss(z,1.1,500,1300,.05); pads(a,k,("D3","A3","F4","C5"),.08,.1,.2,1300); [pizz(z+i*.12,s,.15) for i,s in enumerate(("D5","E5","F5","G5","A5","B5","C6"))]; pattern(k,C("rails"),("C5","E5","G5","E5"),.12,.15); steps(k,C("rails"),.2,.16)
# the crossing
a=C("rails"); z=G("rails","umgedreht")-.15; k=G("rails","steckte")-.1; pads(a,z,("F2","C3","A3"),.06,.1,.2); hit(z+.35,.6); pads(z+.3,k,("Ab2","Eb3","B3"),.08,.05,.3,900); hit(k,.75); bellx(k+.1,G("run","zehn")+.6,.075); pads(k,C("train"),("E3","Bb3","D4"),.09,.05,.3,1000); heart(k,C("train"),.4,.7,118)
a=C("train"); k=G("train","ich")-.1; horn(a+.05,.95,.30); chuff(a,C("stand"),.13,.16,.34); chuff(C("stand"),G("run","zehn")+.6,.12,.22,.5); pads(a,k,("D2","A2","F3","Ab3"),.11,.05,.2,900); add(fx,sub(44,1.6),a+.05,.5); pads(k,C("stand"),("Eb2","Bb2","Gb3"),.11,.05,.2,900); heart(k,C("stand"),.6,.8,132)
a=C("stand"); hit(a+.3,.9); pads(a,C("run"),("D3","A3","D4","F4"),.12,.05,.2,1500); [tock(a+q,.5,1900) for q in(.55,.8)]; riser(a+.2,C("run"),.16)
a=C("run"); L=G("run","zehn")+.2+.3; pattern(a,L,("D4","A4","D5","F5","E5","D5","A4","F4"),.095,.20); pads(a,L,("D2","A2","F3","D4"),.12,.03,.1,1700); x=a
while x<L: tock(x,.30,1500+500*(x-a)/(L-a)); step(x,.2); x+=.11
horn(G("run","vierzig")+.1,.5,.26); horn(L-.35,1.0,.40); whoosh(L-.05,.9,.45,300,3000); hit(L+.42,1.1); add(fx,sub(42,2.0),L+.42,.9)
z=G("saved","vorbei")+.1; n=int((z-L-.4)*SR); q=np.arange(n)/SR; add(fx,(lp(nz(n),420)*1.5+.55*bp(nz(n),500,2600)*(.55+.45*np.sign(np.sin(2*np.pi*4.2*q))))*np.minimum(1,np.minimum(q*7,q[::-1]*5)),L+.4,.33)
x=L+.45
while x<z: add(fx,knock(),x,.24); add(fx,knock(),x+.09,.18); x+=.36
whoosh(z-.1,.9,.2,300,1800,False)
# in the grass
a=z+.1; waves(a,C("carry"),.05,3.6); pads(a,C("two"),("F3","C4","A4"),.09,.3,.4,1700); [box(a+.3+i*.24,s,.15,3) for i,s in enumerate(("A5","C6","F5","A5"))]; gullcry(a+.7,.05)
a=C("two"); k=G("two","bis")-.1; tock(G("two","zwei"),.6,1200); hit(G("two","zwei"),.45); pads(a,k,("D3","A3","F4"),.07,.1,.3,900); pads(k,C("hear"),("Bb2","F3","D4"),.08,.2,.4,1000); [box(k+.1+i*.11,s,.08,2) for i,s in enumerate(("D5","E5","F5","G5","A5","Bb5","C6","D6"))]
a=C("hear"); waves(a,C("carry")+.2,.10,2.8); pads(a,C("carry"),("A2","E3","C4"),.07,.2,.4,900); [box(a+.4+i*.55,s,.11,3.6) for i,s in enumerate(("E5","C5","A4"))]
# on his back, down to the water
a=C("carry"); k=G("carry","von")-.15; waves(a,END,.11,3.3); pads(a,k,("F2","C3","A3","E4"),.11,.5,.4,1500); steps(a,C("down"),.45,.16); [box(a+.2+i*.42,s,.15,3.4) for i,s in enumerate(("C5","E5","F5","A5","G5","E5","F5"))]; x=a+.1
while x<C("down"): tock(x,.12,1700); x+=.45
pads(k,C("down"),("G2","D3","B3","F4"),.12,.1,.4,1800); pads(C("down"),C("steps")+.1,("C3","G3","D4"),.09,.2,.5,1300); [box(C("down")+.3+i*.5,s,.13,3.4) for i,s in enumerate(("G5","E5","D5"))]
z1=G("steps","eins")+.04; z2=G("step2","zwei")+.04; splash(z1+.24,.22); tock(z1-.04,.25,1300); pads(z1+.3,z2,("F2","C3","A3","G4"),.10,.2,.3,1500); box(z1+.34,"C6",.14,3); splash(z2+.24,.30); tock(z2-.04,.25,1700); pads(z2+.3,C("there"),("C3","G3","E4","G4","C5"),.16,.1,.6,2500); [box(z2+.40+i*.10,s,.18,3.4) for i,s in enumerate(("C5","E5","G5","C6","E6"))]; hit(z2+.42,.35)
a=C("there"); k=G("there","mit")-.12; pads(a,k,("A2","E3","C4","G4"),.12,.3,.5,1900); [box(a+.1+i*.4,s,.15,3.4) for i,s in enumerate(("A5","G5","E5","C5"))]; pads(k,C("end"),("F2","C3","A3","E4"),.12,.2,.5,1900); [box(k+.1+i*.36,s,.14,3.4) for i,s in enumerate(("A4","C5","E5","D5"))]; slam(k+.15,.25)
# coffee at the sea
a=C("end"); strum(a,END-.7,(Cc,Fc,Cc,Gc),.22,.12); pads(a,END-.05,("C3","G3","E4"),.10,.2,.8,2200); gullcry(a+.2,.055); gullcry(a+2.9,.05); k=G("end","kaffee"); tock(k,.4,2400); [box(k+.35+i*.26,s,.19,3.4) for i,s in enumerate(("E5","G5","C6","B5","A5","G5","C6"))]; shimmer(k+1.0,.04)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.72; dr=mus/.05*1.05
