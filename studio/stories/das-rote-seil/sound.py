# Runs inside audio.py. An adventure: ropes that creak and snap tight, a marching tune through desert and snow, a fall, and a very quiet room.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(G("go","und")-.1,.6),(C("way"),.9),(G("way","abgerutscht"),0)]); ht=pts([(0,0),(G("go","und")-.1,.6),(C("way"),1.0),(G("way","abgerutscht"),0)])
for a in T["cuts"]: flip(a,.035)
end=T["total"]
def swish(at,L=.4,g=.2): whoosh(at,L,g,500,4200)
def tight(at,g=.5): slap(at,g); creak(at+.02,.35,g*.22); n=int(.5*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*(118+26*np.exp(-q*12))*q)*np.exp(-q*8),at,g*.8)
def snap(at,g=.3): click(at,g*2); add(fx,pluck(620,.4),at,g*.5); [box(at+.03+i*.07,s,g*.45,2) for i,s in enumerate(("G5","C6","E6"))]
def fallwater(a,b,g): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,(bp(nz(n),300,1800)+.5*bp(nz(n),1800,7000))*np.minimum(1,np.minimum(q,q[::-1])*8),a,g)
march=("G3","D4","G4","B4","A4","G4","D4","E4")
# tied together
swish(.05,.9,.28); swish(.5,.6,.25); creak(.55,.5,.08); tight(1.12,.75); hit(1.13,.5); pads(0,1.12,("G3","B3","D4"),.06,.05,.1); pads(1.15,C("rule"),("E3","B3","G4"),.07,.05,.3); [pizz(.05+i*.15,s,.16) for i,s in enumerate(("G4","A4","B4","D5","E5","G5"))]; [pizz(1.6+i*.24,s,.13) for i,s in enumerate(("E4","G4","B4","E4","G4","B4"))]
z=G("rule","hältst")+.05; pads(C("rule"),z,("C4","E4","G4"),.06,.1,.2); snap(z,.36); pads(z,C("lawn"),("G3","D4","B4"),.09,.05,.3,2000); slap(z+.4,.18)
a=C("lawn"); k=G("lawn","vor")-.12; pattern(a,k,("G4",None,"B4","D5",None,"B4","A4",None),.21,.15); pads(a,k,("G3","B3","D4"),.05,.1); [step(a+.2+i*.45,.12) for i in range(6)]
def snore(at): n=int(.75*SR); q=np.arange(n)/SR; add(fx,bp(np.sign(np.sin(2*np.pi*np.cumsum(62+14*np.sin(2*np.pi*.7*q))/SR))+.4*nz(n),150,900)*np.sin(np.pi*q/.75)**1.4,at,.11)
snore(a+.2); snore(a+1.6); hit(k,.45); pads(k,C("mayor")+.1,("Eb3","G3","C4"),.09,.1,.3,1000); [pizz(k+.1+i*.16,s,.17) for i,s in enumerate(("G4","Gb4","F4","E4"))]
a=C("mayor"); z=G("mayor","bewegen")+.02; pads(a,z,("C3","G3","E4"),.06,.1); [creak(a+.25+i*.42,.34,.08) for i in range(4)]; [pizz(a+.05+i*.24,s,.16) for i,s in enumerate(("C4","G3","C4","G3","D4","G3","D4","G3"))]; gliss(z,.38,900,260,.10); slam(z+.37,.8); [slap(z+.55+i*.1,.2-.05*i) for i in range(3)]
# her own rope
a,k,z=C("mine"),G("mine","seit")-.12,G("mine","und")-.12; pads(a,k,("E3","B3","G4"),.07,.3); [box(a+.1+i*.35,s,.15,3) for i,s in enumerate(("B4","E5","G5"))]; pads(k,z,("C3","G3","E4"),.07,.2); [box(k+.05+i*.2,s,.13,3) for i,s in enumerate(("G5","E5","C5","E5","G5","C6"))]; [creak(k+.2+i*.6,.4,.03) for i in range(2)]; pads(z,C("leave"),("A2","E3","C4","G4"),.10,.3,.4,1600); [box(z+.1+i*.4,s,.13,3.4) for i,s in enumerate(("E5","D5","B4","A4"))]; whoosh(z,1.8,.09,200,900)
pads(C("leave"),C("go"),("A2","E3","C4"),.07,.1,.3,900); hit(C("leave")+.05,.25)
k=G("go","und")-.12; pads(C("go"),k,("F2","C3","A3"),.07,.2,.3,1000); [box(C("go")+.2+i*.4,s,.12,3) for i,s in enumerate(("C5","A4","G4"))]
pattern(k,C("way"),march,.19,.18); pads(k,C("way"),("G2","D3","B3"),.09,.1,.2,1700); steps(k,C("way"),.35,.10)
k1,k2,z=G("way","durch",1)-.1,G("way","und")-.12,G("way","abgerutscht")-.02; pattern(C("way"),k1,("A3","E4","A4","C5","B4","A4"),.17,.18); pads(C("way"),k1,("A2","E3","C4"),.10,.05,.1,1700); pattern(k1,k2,("F4","A4","C5","F5","E5","C5"),.16,.17,box); pads(k1,k2,("F2","C3","A3"),.10,.05,.1,1700); whoosh(k1-.05,k2-k1+.15,.35,300,3000); fallwater(k2,C("hold"),.10); fallwater(C("hold"),C("house"),.075); pads(k2,z,("G2","D3","Bb3"),.10,.05,.1,1200); heart(k2,z,.4,.8,110); slide(z,.35,.35); gliss(z+.1,.95,900,220,.10); [slap(z+.15+i*.13,.25) for i in range(4)]
a=C("hold"); k=G("hold","irgendwer")-.12; tight(a+.02,1.0); hit(a+.02,1.0); [creak(a+.4+i*.7,.6,.12) for i in range(4)]; pads(a,k,("D2","A2","F3"),.10,.05,.3,800); heart(a+.3,k,.6,.4,96); pads(k,C("house"),("Bb2","F3","D4","A4"),.10,.3,.5,1700); [box(k+.1+i*.36,s,.15,3.4) for i,s in enumerate(("D5","F5","A5","G5","F5"))]; [creak(k+.6+i*.35,.3,.10) for i in range(3)]
# home
a=C("house"); steps(a,a+1.6,.36,.12); pads(a,C("ours"),("C3","G3","E4"),.07,.3,.3,1300); [box(a+.2+i*.42,s,.13,3) for i,s in enumerate(("E5","G5","C5","D5"))]; a=C("ours"); hit(a+.35,.55); pads(a+.05,C("sleeve"),("A2","E3","C4","Gb4"),.09,.1,.4,1000); add(fx,sub(48,1.4),a+.35,.4)
a=C("sleeve"); k=G("sleeve","und")-.12; slide(a+.1,1.2,.12); pads(a,k,("D3","A3","F4"),.07,.2,.2,1000); [pizz(a+.05+i*.25,s,.13) for i,s in enumerate(("D4","F4","A4","D5","A4","F4"))]; slide(k,.7,.14); riser(k,k+.85,.12); hit(k+.8,.6); pads(k+.75,C("world"),("Bb2","F3","Db4"),.09,.05,.3,900)
a,z,k=C("world"),G("world","damit")-.1,G("world","und")-.12; pattern(a,z,("G4","B4","D5","G5","D5","B4"),.13,.13,box); pads(a,z,("G2","D3","B3","Gb4"),.10,.2,.2,2000); steps(a,z+.15,.12,.08); pads(z,k,("E3","B3","G4"),.09,.1,.3,1500); [box(z+.1+i*.3,s,.14,3) for i,s in enumerate(("G5","E5","D5","B4"))]; pads(k,C("ask"),("C3","G3","Eb4"),.09,.1,.4,900); heart(k,C("ask"),.3,.4,70)
# the truth
pads(C("ask"),C("truth"),("A2","E3","C4"),.05,.2,.4,800); box(C("ask")+.05,"E5",.08,3.6)
k1,k2=G("truth","ich",1)-.12,G("truth","du")-.12; pads(C("truth"),k1,("F2","C3","A3"),.07,.3,.4,900); [box(C("truth")+.2+i*.55,s,.10,3.6) for i,s in enumerate(("C5","A4","F4"))]; pads(k1,k2,("D2","A2","F3"),.09,.1,.4,700); add(fx,sub(44,1.8),k1+.1,.35); whoosh(k2-.1,1.0,.10,300,1500); pads(k2,C("fall"),("Bb2","F3","D4","A4"),.10,.3,.5,1700); [box(k2+.1+i*.34,s,.14,3.4) for i,s in enumerate(("F5","D5","A5","F5","D5","C5","D5"))]; swish(k2+1.0,.4,.10)
z=G("fall","abgefallen")-.05; pads(C("fall"),z,("G2","D3","Bb3"),.06,.2,.2,800); drain(z-.02,.08,600,150); slap(z+.4,.42); hit(z+.4,.3)
# a new one
z=G("promise","versprochen")-.05; box(C("promise")+.05,"G4",.10,3); pads(C("promise"),z,("C3","G3"),.05,.3,.3,900); swish(z,.45,.22); tight(z+.42,.35); pads(z+.1,C("end"),("C3","G3","E4","B4"),.13,.1,.5,2200); [box(z+.15+i*.11,s,.16,3) for i,s in enumerate(("C5","E5","G5","B5","C6"))]
a=C("end"); z=G("end","es")-.1; pattern(a,z,("G4","B4","D5","G5","D5","B4"),.19,.16); pads(a,z,("G2","D3","B3"),.10,.1,.2,1900); pads(z,G("end","meter"),("A2","E3","C4","G4"),.10,.1,.2,2000); k=G("end","meter")+.3; pads(k,END-.05,("G2","D3","G3","B3","D4"),.17,.08,.9,2700); pattern(z,END-.6,("A4","C5","E5","D5","B4","G4","B4","D5"),.19,.13); [box(k+.1+i*.28,s,.2,3.6) for i,s in enumerate(("D5","G5","B5","A5","G5","D6","G6"))]; shimmer(k+.7,.05,("G5","B5","D6","G6","B6")); steps(a,END-.3,.36,.08)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.72; dr=mus/.05*1.05
