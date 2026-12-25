# Runs inside audio.py. A cheeky plucked tune, a slide-whistle and a thump for everything that flies over the fence, a grumpy little thunder at the end.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(C("war"),.75),(C("tent"),0)]); ht=pts([(0,0),(C("war"),.9),(C("tent"),0)])
for a in T["cuts"]: flip(a,.035)
end=T["total"]
def blow(at): n=int(.45*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),500,3200)*np.sin(np.pi*q/.45)**.7,at-.12,.16); shimmer(at+.12,.035)
def steal(at,land,g=1.0): gliss(at,land-at,260,1250,.13*g); whoosh(at,land-at+.1,.22*g); slap(at,.25*g); hit(land,.75*g); add(fx,sub(62,.5),land,.35*g); [add(fx,pluck(f,.5),land+.05+i*.05,.05*g) for i,f in enumerate((1568,2093))]
def boing(at,g=.16): n=int(.5*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*np.cumsum(190+150*np.sin(2*np.pi*9*q)*np.exp(-q*5)+260*q)/SR)*np.exp(-q*6),at,g)
def bark(at,g=.22,f=420): n=int(.16*SR); q=np.arange(n)/SR; p=2*np.pi*np.cumsum(f*(1.35-2.6*q))/SR; add(fx,bp(np.sign(np.sin(p))*.6+np.sin(p)+.5*nz(n),300,2400)*np.minimum(1,q*200)*np.exp(-q*16),at,g)
def whine(at,L=.7,g=.07): n=int(L*SR); q=np.arange(n)/SR; k=q/L; f=np.interp(k,[0,.3,1],[620,900,480]); p=2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*8*q)))/SR; add(fx,(np.sin(p)+.4*np.sin(2*p))*np.sin(np.pi*k)**.7,at,g)
def trumpet(at,ns,d=.32,g=.10):  # sad wah-wah
    for i,s in enumerate(ns): L=d if i<len(ns)-1 else d*2.6; n=int(L*SR); q=np.arange(n)/SR; f=hz(s)*(1+(.02*np.sin(2*np.pi*6*q) if i==len(ns)-1 else 0)); p=2*np.pi*np.cumsum(np.full(n,1.0)*f)/SR; x=sum(np.sin(p*m)/m for m in range(1,8)); add(mus,bp(x,300,1400+700*0)*(.6+.4*np.sin(2*np.pi*3.2*q)**2)*np.minimum(1,q*30)*np.minimum(1,(L-q)*14),at+i*d,g)
JOK=("C4","E4","G4","E4","A4","G4","E4","D4"); JO2=("G3","B3","D4","G4","F4","D4","B3","G3")
# teddy
blow(.2); steal(.32,1.35); pattern(.05,G("hook","aber")-.15,JOK,.17,.16); pads(0,2.4,("C3","G3","E4"),.05,.05); k=G("hook","aber")-.12; trumpet(k+.55,("E4","Eb4","D4"),.3,.09)
a,k,z=C("pool"),G("pool","und")-.12,G("pool","zack"); pattern(a,k,JO2,.17,.15); blow(k-.55); steal(z+.1,z+.78,1.1); bubbles(z-.3,z+.1,.06,6); boing(z+.34); n=int(.5*SR); add(fx,lp(nz(n),1400)*np.exp(-np.arange(n)/SR*7),z+.8,.3); pattern(z+1.0,C("hair")-.1,JOK,.17,.13)
a,k,z=C("hair"),G("hair","und")-.1,G("hair","seitdem")-.12; e=G("hair","wollte")+.12; pattern(a,k,("A3","C4","E4","C4","G4","E4"),.2,.15); blow(e-.05); steal(e,e+.6,.9); add(fx,pluck(1318,.8),e+.62,.12); trumpet(z+.25,("G4","Gb4","F4","E4"),.27,.10)
W_=[C("war"),G("war","dann",1)-.1,G("war","dann",2)-.1,G("war","dann",3)-.1]
for i,x_ in enumerate(W_): steal(x_+.42,x_+.42+(.6,.55,.6,.75)[i],1.0); pattern(x_,x_+.42,(("C4","E4","G4"),("D4","F4","A4"),("E4","G4","B4"),("F4","A4","C5"))[i],.10,.17); pads(x_,x_+1.0,(("C3","G3","E4"),("D3","A3","F4"),("E3","B3","G4"),("F3","C4","A4"))[i],.07,.03,.2,1700)
[boing(W_[0]+.05+i*.29,.10) for i in range(2)]; hit(W_[3]+1.18,.8)
pads(C("tent"),C("dog"),("A2","E3","C4"),.07,.3,.5,900); trumpet(C("tent")+.35,("A3","G3","F3","E3"),.34,.08); bark(C("tent")+1.4,.12)
z=G("dog","hund")-.25; pads(C("dog"),z,("F3","C4","A4"),.05,.2,.3,1200); bark(C("dog")+.25); bark(C("dog")+.5,.18); steal(z,z+.5,.8); whine(z+.75,.7,.09); pads(z+.4,C("enough"),("D3","A3","F4"),.09,.2,.4,900); box(z+.7,"A4",.14,3); box(z+1.05,"F4",.14,3); box(z+1.4,"D4",.14,3)
hit(C("enough"),.7); pads(C("enough"),C("eleven"),("E2","B2","E3"),.12,.05,.3,900); heart(C("enough"),C("eleven"),.5,.7,110)
a,k=C("eleven"),G("eleven","und")-.1; [box(a+.1+i*.28,s,.14,2.4) for i,s in enumerate(("C5","E5","G5","C6","B5"))]; pads(a,k,("C3","G3","E4"),.07,.2); cheer(k,C("w1")+.3,.05); pattern(k,C("w1"),("E4","F4","E4","F4"),.12,.12)
for i,x_ in enumerate(("w1","w2","w3")): hit(C(x_),.45+.12*i); pizz(C(x_)+.05,("C4","Eb4","Gb4")[i],.2); pads(C(x_),C(x_)+.6,(("C3","G3"),("Eb3","Bb3"),("Gb3","C4"))[i],.06,.03,.2)
whine(E("w3")-.1,.5,.05)
# all alone at the long table
a,k,z=C("alone"),G("alone","zwei")-.12,G("alone","und")-.12; creak(a+.1,.5,.05); pads(a,k,("A2","E3","C4"),.06,.3,.4,900); [pizz(k+.05+i*.95,s,.18) for i,s in enumerate(("G4","A4"))]; pads(k,z,("F3","C4","A4"),.05,.1); pads(z,C("idea"),("A2","E3","C4","G4"),.10,.3,.6,1100); [box(z+.25+i*.55,s,.15,3.2) for i,s in enumerate(("E5","C5","A4","G4"))]; whine(z+1.5,.6,.04)
q=G("idea","das")-.1; pads(C("idea"),q,("D3","A3"),.05,.2); shimmer(q,.06); pattern(q,C("wish")-.1,("C4","E4","G4","C5","B4","G4"),.2,.13); pads(q,C("wish"),("C3","G3","E4"),.06,.2); e=E("wish")+.25; pads(C("wish"),e,("F3","A3","C4"),.07,.2); tone(E("wish")-.1,.3,(1760,),.01); blow(e); riser(e,C("laugh")+.25,.14)
# the bad mood flies away
a=C("laugh"); z=a+.25; thunder(a,.18,1.2); gliss(z,1.35,220,980,.12); whoosh(z,1.4,.22); pads(z+.45,C("back"),("G3","B3","D4","G4"),.12,.1,.4,2100); [box(z+.5+i*.2,s,.18,2.8) for i,s in enumerate(("G4","B4","D5","G5","B5","D6"))]; cheer(z+.6,C("back")+.2,.045); bark(z+1.3,.15); hit(z+1.4,.4)
k,z,y=G("back","das")-.12,G("back","den")-.12,G("back","sogar")-.12; pattern(C("back"),y,JOK,.16,.16); steps(C("back"),k,.2,.10); steal(k+.05,k+.6,1.1); steal(z+.02,z+.5,.6); bark(z+.45,.2); bark(z+.68,.16); e=G("back","haare")-.05; steal(y+.1,e+.1,.7); shimmer(e+.12,.06); pads(C("back"),C("grill"),("C3","G3","E4"),.08,.1,.3,1900)
# grill
a,k=C("grill"),G("grill","alle")-.12; n=int((C("me")-a)*SR); add(fx,bp(nz(n),2600,9000)*(.7+.3*np.sin(2*np.pi*2.3*np.arange(n)/SR)),a,.035); crackle(a,C("me"),.10); pattern(a,C("me")-.08,JOK+JO2,.165,.16); pads(a,k,("C3","G3","E4"),.08,.1,.3,1900); pads(k,C("me")-.1,("F3","C4","A4"),.08,.1,.1,1900); cheer(k,C("me"),.04); bark(a+1.2,.13)
# and me
a=C("me"); drain(a-.05,.10); add(fx,hp(nz(int((END-a)*SR)),3000)*.6,a,.030); add(fx,bp(nz(int((END-a)*SR)),500,1800)*.3,a,.05); pads(a+.1,C("end"),("E2","Bb2"),.10,.1,.2,700); box(a+.35,"E4",.12,3); thunder(S("end")+.1,.55,2.0); hit(S("end")+.05,.7); thunder(E("end")+.2,.35,1.8); trumpet(E("end")+.55,("E4","Eb4","D4","Db4"),.3,.10); bark(E("end")+1.25,.18); bark(E("end")+1.5,.14); pizz(E("end")+2.6,"C4",.24); pizz(E("end")+2.78,"C5",.2)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.68; dr=mus/.05*1.05
