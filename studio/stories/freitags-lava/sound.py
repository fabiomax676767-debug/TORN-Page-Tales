# Runs inside audio.py. A silly adventure tune over bubbling lava; everything stops for one small "Ups", and the frogs have the last word.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,.9),(C("rise"),.8),(C("photo"),.15),(C("tower"),.6),(C("jump"),1),(C("ask"),.15),(C("pale"),0),(C("window"),.2),(C("over"),0),(C("bro"),.8),(C("end"),0)]); ht=pts([(0,.6),(C("rise"),.6),(C("photo"),0),(C("jump"),1),(C("ask"),0),(C("bro"),.4),(C("end"),0)])
for a in T["cuts"]: flip(a,.04)
end=T["total"]
def blub(a,b,g=.05,k=3.2):
    x=a
    while x<b: f=r.uniform(90,240); gliss(x,r.uniform(.07,.16),f,f*r.uniform(1.8,2.6),g*r.uniform(.5,1.2)); x+=r.uniform(.4,1.6)/k
def lavabed(a,b,g=.05): add(fx,bp(nz(int((b-a)*SR)),40,190)*np.clip(np.minimum(np.arange(int((b-a)*SR))/(.15*SR),((b-a)*SR-np.arange(int((b-a)*SR)))/(.15*SR)),0,1),a,g); blub(a,b,g)
def boing(at,g=.12): gliss(at,.16,240,620,g); gliss(at+.14,.18,620,430,g*.6)
def pop(at,g=.5): slap(at,g); gliss(at,.2,260,1200,.10); add(fx,pluck(620,.6),at+.1,.10)
def quak(at,g=.16,f=150):
    for d,L in((0,.10),(.13,.17)): n=int(L*SR); q=np.arange(n)/SR; add(fx,np.sign(np.sin(2*np.pi*(f+40*q/L)*q))*(.55+.45*np.sin(2*np.pi*46*q))*np.sin(np.pi*q/L)**.6,at+d,g*.5)
# hook
whoosh(0,.6,.30); lavabed(.05,C("photo"),.05); hit(.1,.6); pattern(.05,C("glow"),("E4","B4","E5","B4","G4","B4","D5","B4"),.16,.15,pizz); pads(0,C("glow"),("E2","B2","E3"),.09,.05); [boing(.3+i*.6,.05) for i in range(3)]
k=G("hook","also")-.1; crackle(k+.42,k+1.2,.16); gliss(k+.05,.36,900,320,.06); slap(k+.42,.4)
k=G("glow","dann")-.1; [tick(C("glow")+.05+i*.3,.25) for i in range(4)]; [tone(G("glow","mitternacht")+.3+i*.28,.5,(659,988),.06) for i in range(3)]; riser(k-.3,k+1.0,.18); hit(k+.9,.7); pads(C("glow"),k,("E2","B2"),.05,.1); pads(k,G("glow","und")-.1,("C2","G2","Eb3"),.09,.2,.2,900)
k=G("glow","und")-.1; pattern(k,C("bus"),("G4","B4","D5","G5","E5","B4"),.17,.15,pizz); pads(k,C("bus"),("G2","D3","B3"),.08,.05); [boing(k+.2+i*.52,.05) for i in range(4)]
k=G("bus","und")-.1; pads(C("bus"),k,("A2","E3","C4"),.07,.05); [hit(C("bus")+.05+i*.24,.22) for i in range(5)]; [tone(C("bus")+.25+i*.16,.12,(392,494),.05) for i in range(2)]; z=G("bus","katapult")-.02; pads(k,C("rise"),("D3","A3","Gb4"),.07,.05); [box(k+.05+i*.12,s,.12) for i,s in enumerate(("D4","Gb4","A4","D5","Gb5"))]; click(z-.35,.3); whoosh(z,.5,.35); gliss(z+.05,.55,500,1500,.06); slap(z+.62,.55); pop(z+.64,.2)
k=G("rise","aber")-.12; pads(C("rise"),k,("A2","E3","C4","G4"),.08,.2); pattern(C("rise")+.1,k,("A4","C5","E5","C5"),.24,.11,pizz); gliss(G("rise","warum")-.05,.4,420,250,.05); pads(k,C("photo"),("F2","C3","Ab3"),.10,.3,.3,900); riser(k+.2,G("rise","dritten")+.3,.24); hit(G("rise","dritten")+.3,.9); heart(k,C("photo"),.3,.55,95)
k=G("photo","drei")-.1; pads(C("photo"),k,("C3","G3","E4"),.06,.3,.4,1000); flip(G("photo","altes")-.2,.2); shimmer(G("photo","foto"),.05); pattern(k,C("heinz"),("C5","E5","G5","E5","A5","G5","E5","C5"),.24,.13,box); pads(k,C("heinz"),("F2","C3","A3"),.06,.3,.4,1100); whoosh(G("photo","hinten"),.4,.2)
scratch(S("heinz")-.1,E("heinz"),.022); pads(C("heinz"),C("tower"),("G2","D3","F3","B3"),.09,.2,.3,1000); hit(E("heinz")+.05,.5)
k=G("tower","und")-.1; pads(C("tower"),k,("C3","G3","E4"),.08,.1); [box(C("tower")+.1+i*.22,s,.14) for i,s in enumerate(("C4","E4","G4","C5","E5","G5"))]; whoosh(k,.8,.2); pads(k,C("jump"),("F2","C3","A3","E4"),.08,.1); lavabed(C("tower"),k,.03)
# the run
lavabed(C("jump"),C("ask"),.06); pads(C("jump"),G("jump","vom",1),("E2","B2","G3"),.09,.05); pads(G("jump","vom",1),G("jump","hinter")-.1,("G2","D3","B3"),.09,.05); pads(G("jump","hinter")-.1,C("ask"),("A2","E3","C4"),.10,.05); pattern(C("jump"),C("ask"),("E4","G4","B4","E5","B4","G4","A4","C5"),.13,.16,pizz)
for x_,y_ in((G("jump","vom")+.1,G("jump","auto")+.12),(G("jump","vom",1)+.1,G("jump","dach")+.12)): whoosh(x_,.5,.25); gliss(x_,.3,300,800,.06); slap(y_,.5); hit(y_,.5); crackle(y_,y_+.6,.12)
k=G("jump","hinter")-.1; steps(k,C("ask"),.13,.22); [crackle(k+i*.6,k+i*.6+.5,.12) for i in range(3)]; [add(fx,sub(50,.6),k+.1+i*.6,.4) for i in range(3)]; riser(k,C("ask"),.16)
slap(C("ask"),.5); pads(C("ask")+.05,C("pale"),("A2","E3","B3"),.05,.05,.4,900); heart(C("ask")+.2,C("pale"),.25,.5,88)
[tick(C("pale")+.1+i*.4,.22) for i in range(int((C("ups")-C("pale"))/.4))]; k=G("pale","ganz"); gliss(k,.9,520,180,.06); pads(k-.1,C("ups")-.05,("D2","Ab2","F3"),.08,.3,.05,900)
z=E("ups")+.1; [box(z+.12+i*.18,s,.13,3) for i,s in enumerate(("E4","Eb4"))]; gliss(z+.12,.4,300,170,.05)
steps(C("window"),G("window","hat"),.26,.18); pads(C("window"),C("over"),("G2","D3","F3","B3"),.08,.2,.05,1300); riser(C("window")+1.1,C("over"),.18)
hit(C("over")+.05,.9); pads(C("over"),C("away"),("C3","G3","C4","E4"),.12,.05,.3,2200); [box(E("over")+.05+i*.1,s,.18) for i,s in enumerate(("C5","E5","G5","C6"))]
k=G("away","weg")-.35; lavabed(C("away"),k+.1,.06); gliss(k,.55,900,90,.12); whoosh(k,.6,.4); pop(k+.5,.7); add(fx,sub(46,1),k+.5,.5); pads(k+.5,C("bro"),("C3","G3","E4","G4"),.13,.05,.3,2400); cheer(k+.6,C("bro")+.5,.07); shimmer(k+.7,.05)
pattern(C("bro"),C("end"),("C5","E5","G5","E5","F5","A5","G5","E5"),.18,.16,pizz); pads(C("bro"),C("end"),("F2","C3","A3"),.07,.05); [boing(C("bro")+.3+i*.45,.05) for i in range(6)]; [tone(C("bro")+.5+i*.7,.05,(2400+300*(i%2),),.02) for i in range(4)]
# frogs
z=E("end")-.02; hit(z,.5); add(fx,sub(44,1.2),z+.05,.5); [tick(z+.12+i*.1,.2) for i in range(2)]
for d,s in((.35,"C5"),(.5,"E5"),(.65,"G5"),(.95,"C6"),(1.25,"E6")): pop(z+d-.03,.6); box(z+d,s,.2)
for d,f in((.62,150),(.85,190),(1.15,120),(1.55,170),(1.95,135)): quak(z+d,.13,f)
pads(z+1.5,END-.1,("C3","G3","E4"),.08,.2,.4,1600); pattern(z+1.6,END-.2,("C4","G4","E4","G4","F4","A4","G4","E4"),.19,.15,pizz); quak(z+2.95,.22,112); quak(z+3.45,.18,165); quak(z+3.95,.12,190)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.7; dr=mus/.05*1.05
