# Runs inside audio.py. Cartoon town, a slide whistle for shrinking, a big slow threat in the night, then a purring joke.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(C("quake"),.4),(C("eyes"),.7),(C("panic"),.8),(C("go"),.45),(C("scared"),.3),(C("walk"),.6),(C("grow"),.85),(C("light"),0)]); ht=pts([(0,0),(C("panic"),.6),(C("go"),0),(C("grow"),.6),(C("light"),0)])
for a in T["cuts"]: flip(a,.04)
end=T["total"]
def shrink(at,L=.7,g=.09): gliss(at,L,1500,260,g); add(fx,pluck(320,.5),at+L,.12)
def growl(a,b,g=.2): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,lp(np.sign(np.sin(2*np.pi*np.cumsum(44+5*np.sin(2*np.pi*.7*q))/SR))*(.6+.4*np.sin(2*np.pi*23*q)),420)*np.sin(np.pi*q/(b-a))**.5,a,g)
def purr(a,b,g=.09): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,lp(nz(n),500)*(np.sin(2*np.pi*24*q)>0)*(.55+.45*np.sin(2*np.pi*.55*q))*2.2*np.minimum(1,np.minimum(q,(b-a)-q)*4),a,g)
def stomp(at,g=.6): add(fx,sub(38,1.5),at,g); slap(at,.4*g); add(fx,lp(nz(int(.5*SR)),200)*np.exp(-np.arange(int(.5*SR))/SR*7),at,g*.8)
# the town
pattern(0,C("small"),("C4","E4","G4","A4","G4","E4","D4","G4"),.18,.17); pads(0,C("small"),("C3","G3","E4"),.05,.08); slide(.05,.4,.12); shrink(.7,1.3,.10); tweet_=0
k=G("small","vor")-.1; pattern(C("small"),k,("F4","A4","C5","A4"),.18,.15); pads(C("small"),k,("F2","C3","A3"),.045); n=int((k-C("small"))*SR); q=np.arange(n)/SR; add(fx,(np.sin(2*np.pi*2400*q+3*np.sin(2*np.pi*140*q)))*np.minimum(1,np.minimum(q*4,(n/SR-q)*4)),C("small"),.012); shrink(C("small")+.55,1.4,.08); pattern(k,C("big"),("D4","Gb4","A4","C5"),.18,.15); pads(k,C("big"),("D3","A3","Gb4"),.045); click(k+.1,.4); shrink(k+.2,.6,.05)
k=G("big","unser")-.1; pads(C("big"),k,("G2","D3","B3"),.06,.1); gliss(C("big")+.3,1.4,180,620,.09); pattern(k,C("mia"),("C4","C4","G4","C5","B4","G4","E4","G4"),.18,.17); pads(k,C("mia"),("C3","G3","E4"),.06); stomp(k,.4)
k,z=G("mia","sie")-.1,G("mia","vor")-.05; pattern(C("mia"),k,("E5","G5","C6","G5","E5","D5"),.21,.12,box); pads(C("mia"),k,("A2","E3","C4"),.05); pads(k,C("quake"),("F2","C3","Ab3"),.055); slap(z-.05,.5); bell(z,.07); shrink(z+.1,.4,.07)
# the night
k=C("quake")+.7; pads(C("quake"),C("eyes"),("D2","A2","F3"),.09,.1,.3,700); [stomp(k+i*.75,.7+.12*i) for i in range(int((C("panic")-k)/.75)+1)]
growl(C("eyes")+.1,C("panic")+.2,.22); pads(C("eyes"),C("panic"),("D2","Ab2","D3"),.10,.05,.2,700); hit(C("eyes")+.15,.8); [box(C("eyes")+.2+i*.5,s,.10,3) for i,s in enumerate(("D5","Ab4","F4","D4"))]
k1,k2,k3,z=G("panic","die")-.1,G("panic","die",1)-.1,G("panic","der")-.1,G("panic","erbse")-.15; [shrink(C("panic")+.12+i*.13,.5,.06) for i in range(3)]; shrink(k1+.25,.55,.09); shrink(k2+.25,.55,.09); shrink(k3+.5,max(.6,z-k3-.55),.10); slap(z,.4); bell(z+.05,.05); pads(C("panic"),k3,("D2","A2","F3"),.08,.05,.2,900); pads(k3,C("go"),("Bb1","F2","D3"),.08,.05,.3,900); stomp(k2-.3,.5)
steps(C("go"),C("scared"),.13,.10); pads(C("go"),C("scared"),("G2","D3","Bb3"),.07,.2); click(C("go")+.1,.3); heart(C("scared"),C("walk"),.5,.6,150); pads(C("scared"),C("walk"),("D3","F3"),.05,.1,.2,900)
k=G("walk","und")-.1; growl(C("walk"),C("grow"),.12); steps(C("walk"),k,.42,.10); steps(k,C("grow"),.34,.16); pads(C("walk"),k,("D2","A2","F3"),.08,.1,.3,800); pads(k,C("grow"),("F2","C3","A3"),.09,.3,.2,1300); [box(k+.1+i*.3,s,.13) for i,s in enumerate(("A4","C5","F5","A5"))]
n_=(C("light")-C("grow")-.25)/4.2
for i,s in enumerate(("G4","A4","C5","D5","F5")): at=C("grow")+i*n_; stomp(at+.05,.25+.1*i); box(at+.05,s,.2); gliss(at,.3,220+70*i,420+130*i,.05)
pads(C("grow"),C("light"),("Bb2","F3","D4"),.10,.2,.3,1600); riser(C("grow")+.6,C("light"),.2)
k=G("light","lampe")+.1; growl(C("light"),k,.12); click(k-.05,.7); pads(k,C("kitten"),("C3","G3","E4","B4","D5"),.12,.03,.4,2600); shimmer(k,.09); hit(k,.4)
# only a kitten
meow(C("kitten")+.25,.20); pattern(C("kitten")+.1,C("boo")-.2,("C4","E4","G4","E4","A4","G4","E4","D4"),.21,.15); pads(C("kitten"),C("boo")-.1,("C3","G3","E4"),.06,.1); meow(G("kitten","drei")+.55,.12); purr(G("kitten","das"),C("boo"),.10)
z=S("boo")+.12; hit(z-.05,.7); meow(z+.02,.2); shrink(z+.1,.6,.12); slap(z+.75,.4); bubbles(z+.45,z+1.1,.06,12); meow(z+.95,.06)
k,z=G("home","den")-.1,G("home","an")-.05; pattern(C("home"),z,("F4","A4","C5","D5","C5","A4","G4","Bb4"),.19,.16); pads(C("home"),z,("F2","C3","A3"),.06,.1); purr(C("home"),z,.10); gliss(C("home")+.2,z-C("home")-.3,150,340,.03); n=int((C("end")-z-.1)*SR); q=np.arange(n)/SR; add(fx,(bp(nz(n),300,2600)*.8+.5*np.sin(2*np.pi*np.cumsum(120+260*np.minimum(1,q*3))/SR))*np.minimum(1,q*8)*np.minimum(1,(n/SR-q)*10),z,.10); meow(z+.12,.14); shrink(z+.15,.55,.08)
a=C("end"); k=G("end","größte"); pads(a,k,("G2","D3","B3","F4"),.09,.15); gliss(a+.4,1.2,160,520,.06); pads(k,END-.1,("C3","G3","C4","E4","G4"),.16,.1,1.0,2500); pattern(k,END-.3,("C5","E5","G5","C6","B5","G5","E5","G5"),.18,.16); cheer(k-.3,END,.06); bell(k,.09); bell(k+1.3,.07); purr(k+.8,END,.06); meow(END-1.15,.16)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.55; dr=mus/.05*1.05
