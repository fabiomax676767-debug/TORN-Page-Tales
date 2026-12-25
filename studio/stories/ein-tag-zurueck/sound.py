# Runs inside audio.py. A ticking race: tape rewinds, a broken bridge, a warm kitchen tune, then drums until the bus stops.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(C("bridge"),.8),(C("press"),.5),(C("morning"),0),(C("bus"),.75),(C("again"),1.0),(C("all"),1.1),(C("crash"),1.2),(C("none"),0)]); ht=pts([(0,0),(C("again"),.7),(C("all"),1.0),(C("none"),0)])
for a in T["cuts"]: flip(a,.035)
end=T["total"]
def rewind(a,b,g=.12):  # tape running backwards: chattering squeal that speeds up and slows down
    n=int((b-a)*SR); q=np.arange(n)/SR; k=q/q[-1]; f=500+1900*np.sin(np.pi*k)**.7; f=f*(1+.22*np.sign(np.sin(2*np.pi*13*q))+.10*np.sin(2*np.pi*31*q)); x=np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(2*np.pi*np.cumsum(f*1.5)/SR); x=bp(np.tanh(x*1.4),400,5200)*(.6+.4*np.sign(np.sin(2*np.pi*17*q)))+.5*bp(nz(n),1500,7000); add(fx,x*np.minimum(1,q*30)*np.minimum(1,(q[-1]-q)*18),a,g)
def press(at): click(at,.9); add(fx,sub(70,.5),at,.5); add(fx,pluck(440,.5),at+.02,.14)
def splat(at,g=.6): slap(at,g); bubbles(at+.03,at+.35,.10,9); n=int(.3*SR); q=np.arange(n)/SR; add(fx,lp(nz(n),1600)*np.exp(-q*13),at,g*.7)
def crash(at,g=1.0):
    thunder(at,.75*g,3.0); hit(at,1.0*g)
    for i in range(16): slap(at+.05+i*.075+r.uniform(0,.05),r.uniform(.12,.42)*g)
    [creak(at-.25+i*.3,.5,.07*g) for i in range(3)]
def splash(at,g=.4): n=int(1.6*SR); q=np.arange(n)/SR; add(fx,(lp(nz(n),900)*1.6+bp(nz(n),1200,6000)*.6)*np.minimum(1,q*40)*np.exp(-q*2.4),at,g); bubbles(at+.4,at+1.5,.06,14)
def engine(a,b,f0=62,f1=78,g=.10): n=int((b-a)*SR); q=np.arange(n)/SR; f=np.linspace(f0,f1,n); p=2*np.pi*np.cumsum(f)/SR; x=np.sign(np.sin(p))*.5+np.sin(p*2)*.5+np.sin(p*3)*.3; add(fx,lp(x*(1+.3*np.sin(2*np.pi*11*q)),620)*np.minimum(1,np.minimum(q,q[::-1])*12),a,g)
def pan(a,b,g=.05): n=int((b-a)*SR); add(fx,bp(nz(n),2500,9000)*(.6+.4*np.sin(2*np.pi*3.1*np.arange(n)/SR))*np.minimum(1,np.arange(n)/SR*4),a,g); crackle(a,b,g*2.2)
# cake, button, rewind
gliss(.1,.6,350,900,.10); splat(.74,.8); press(1.45); rewind(1.75,3.35,.16); add(fx,pluck(880,1),3.4,.10); pads(0,1.4,("C3","G3","E4"),.05,.05); [pizz(.05+i*.17,s,.14) for i,s in enumerate(("C5","E5","G5","C6"))]
a,k=C("lotto"),G("lotto","und")-.12; pattern(a,k,("C4","E4","G4","A4","G4","E4"),.17,.14); pads(a,k,("C3","G3","E4"),.05,.1); shimmer(a+.35,.05); [bell(a+.4+i*.5,.05) for i in range(3)]; drain(k+.55,.16); [pizz(k+.75+i*.24,s,.16) for i,s in enumerate(("G4","Gb4","F4","E4"))]
a=C("hair"); pattern(a,a+1.2,("D4","F4","A4","F4"),.17,.13); press(a+1.35); rewind(a+1.36,a+1.76,.15); shimmer(a+1.8,.05); pads(a,C("keep"),("G2","D3","B3"),.045,.1)
pads(C("keep"),C("bridge"),("F3","C4","E4","A4"),.08,.3,.5,1500); [box(C("keep")+.1+i*.42,s,.14,3) for i,s in enumerate(("A4","C5","E5","C5","G5","E5"))]
# the bridge
z=G("bridge","eingestürzt")-.35; k=G("bridge","und",1)-.1; engine(C("bridge"),z+.1,70,84,.12); pads(C("bridge"),z,("D2","A2","F3"),.10,.2,.2,700); creak(z-.75,.8,.10); crash(z,1.0); splash(z+.8,.5); pads(k,C("press"),("Bb2","F3","Db4"),.09,.2,.4,900); tone(k+.1,1.6,(1480,),.010); heart(k,C("press")+.7,.6,.9,96)
k=G("press","gedrückt")+.05; riser(C("press"),k,.2); press(k); e=C("morning"); rewind(k+.2,e,.19); whoosh(e-.7,.75,.3); [tick(k+.3+i*.07,.14) for i in range(int((e-k-.4)/.07))]
# six in the morning
a,k,z=C("morning"),G("morning","papa")-.12,G("morning","er")-.15; [tick(a+.05+i*.5,.25) for i in range(3)]; [add(fx,pluck(f,.5),a+.15+i*.16,.05) for i,f in enumerate((2700,3100,2700))]; pan(k,z,.05); pads(k,z,("G2","D3","B3"),.05,.3); pattern(k,z,("G4","B4","D5","B4"),.24,.10,box); pads(z,C("keys"),("C3","G3","E4","B4"),.13,.12,.5,2300); [box(z+.05+i*.2,s,.18,3) for i,s in enumerate(("E5","G5","B5"))]
a,k=C("keys"),G("keys","und")-.12; pan(a,k,.045); whoosh(a+.2,.5,.12); [add(fx,pluck(f,.5),a+.72+i*.05,.12) for i,f in enumerate((3100,3700,2900))]; splat(a+.76,.25); pattern(a,k,("D4","F4","A4","F4","D5","A4"),.16,.12); [slide(k+.1+i*.5,.4,.13) for i in range(3)]; pattern(k,C("plead"),("C4","Eb4","G4","Eb4"),.2,.13)
pads(C("plead"),C("kneel"),("A2","E3","C4"),.08,.1,.4,1000); heart(C("plead"),C("fourth"),.35,.5,84); pads(C("kneel"),C("fourth"),("F2","C3","A3"),.06,.3,.4,900); [box(C("kneel")+.3+i*.5,s,.12,3) for i,s in enumerate(("A4","C5","B4","A4","E5"))]
q=G("fourth","vierte"); pads(C("fourth"),q,("D3","A3"),.05,.3,.3,700); add(fx,sub(44,2.0),q,.7); pads(q,C("door"),("Bb2","F3","D4","A4"),.11,.05,.5,1500); tone(q,.9,(1174,1760),.02)
for i,(x_,s) in enumerate(((G("door","mama"),"D4"),(G("door","oma"),"F4"),(G("door","mein"),"A4"))): hit(x_-.05,.45+.1*i); box(x_,s,.2,3)
pads(C("door"),G("door","alle")-.15,("D3","A3","F4"),.08,.2,.3,1200); k=G("door","alle")-.15; pads(k,C("bus"),("Bb2","F3","D4"),.10,.2,.4,1200); [click(k+.3+i*.42,.35) for i in range(4)]
k=G("bus","stürzt")-.15; pads(C("bus"),k,("G2","D3","Bb3"),.08,.2,.3,900); engine(k,C("again"),52,66,.16); [tone(k+.2+i*.22,.16,(622,740),.05) for i in range(2)]; cheer(k,C("again")+.1,.03)
W_=[C("again"),G("again","gewusst")-.1,G("again","und")+.1,G("again","allein")-.15,C("all")]
for i in range(4): hit(W_[i],.7+.1*i); engine(W_[i],W_[i+1],60+6*i,84+6*i,.12); pads(W_[i],W_[i+1],(("D2","A2","F3"),("Bb2","F3","D4"),("G2","D3","Bb3"),("A2","E3","Db4"))[i],.10,.05,.2,1200)
[rewind(x_-.02,x_+.16,.12) for x_ in W_[1:4]]; creak(W_[3]+.2,.9,.14)
a=C("all"); engine(a,C("hands"),64,96,.13); pattern(a,C("hands"),("D4","A4","D5","A4","F5","D5"),.15,.17); pads(a,C("hands"),("D3","A3","D4","F4"),.12,.05,.2,1900); cheer(a+.2,C("hands"),.04)
a=C("hands"); q=G("hands","hand")-.12; pads(a,q,("Bb2","F3","D4"),.10,.1,.2,1400); pads(q,C("crash"),("C3","G3","E4"),.11,.1,.2,1500); heart(a,C("crash"),.6,1.0,112); riser(a+1.0,C("crash")+.1,.22); engine(a+1.2,C("crash")+.3,50,80,.14)
z=C("crash"); n=int(1.15*SR); q=np.arange(n)/SR; add(fx,bp(np.sin(2*np.pi*np.cumsum(2300-700*q+60*np.sin(2*np.pi*31*q))/SR)+.7*nz(n),1200,4200)*np.minimum(1,q*30)*np.clip((1.15-q)*3,0,1),z+.1,.20); [tone(z+.15+i*.2,.17,(622,740),.06) for i in range(2)]; add(fx,sub(50,.8),z+1.15,.5); k=G("crash","und")-.12; slide(z+1.2,.5,.12)
crash(k+.3,1.25); splash(k+1.1,.7); pads(k,C("none"),("D2","A2","D3","F3"),.13,.1,.9,1000)
# breakfast
a,b_,k=C("none"),C("end"),G("end","stimmt")-.2; pads(a,b_,("F2","C3","A3","E4"),.10,.4,.4,1700); [box(a+.1+i*.36,s,.16,3) for i,s in enumerate(("A4","C5","E5","G5","E5"))]; pattern(b_,k,("C4","E4","G4","B4","A4","G4","E4","G4"),.21,.15); pads(b_,k,("G2","D3","B3","F4"),.10,.2,.3,2000); pads(k,END-.05,("C3","G3","C4","E4","G4"),.16,.08,.9,2600); [box(k+.05+i*.24,s,.21,3.4) for i,s in enumerate(("E5","G5","C6","G5","E6"))]; shimmer(k+.9,.05); [add(fx,pluck(3000+200*i,.3),b_+.4+i*.7,.05) for i in range(3)]
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.62; dr=mus/.05*1.05
