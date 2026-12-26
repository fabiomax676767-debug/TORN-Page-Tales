# Runs inside audio.py. A stiff little clock tune for the town without laughs, a sad circus waltz for the clown, and then everybody laughs (laugh.py must have run once).
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(C("key"),.55),(C("slip"),.7),(G("slip","ausgerutscht")-.05,0)]); ht=pts([(0,0),(C("key"),.6),(C("slip"),.8),(G("slip","ausgerutscht")-.05,0)])
for a in T["cuts"]: flip(a,.035)
end=T["total"]
LA={k:sf.read(OUT+f"lach_{k}.wav")[0] for k in("mann","frau","dick","jung","oma","kind","m2","f2","m3","f3")}
def lach(k,at,g=.5,p=1.0,fade=.05):
    x=LA[k]
    if p!=1: x=np.interp(np.arange(0,len(x)-1,p),np.arange(len(x)),x)
    n=int(fade*SR); x=x.copy(); x[-n:]*=np.linspace(1,0,n); add(fx,room(x,.06),at,g)
def long(k,at,n,g=.5,p=1.0):  # a laugh that goes on and on, each round a little different
    for i in range(n): q=p*(1+.045*np.sin(i*2.3)); lach(k,at,g*(1-.05*i),q); at+=len(LA[k])/SR/q*.93
def popp(at,g=.3): n=int(.16*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*np.cumsum(240+900*np.exp(-q*26))/SR)*np.exp(-q*22),at,g); [add(fx,pluck(f,.7),at+.04+i*.04,g*.22) for i,f in enumerate((1760,2217,2637))]
def horn(at,g=.22): n=int(.34*SR); q=np.arange(n)/SR; f=np.where(q<.15,392,311); p=2*np.pi*np.cumsum(f)/SR; add(fx,bp(np.sign(np.sin(p))+.6*np.sin(2*p),250,2600)*np.minimum(1,q*60)*np.exp(-np.maximum(0,q-.2)*20),at,g)
def cricket(a,b,g=.03):
    while a<b: n=int(.05*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/.05),a,g); add(fx,np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/.05),a+.07,g); a+=.36
def tick_(a,b,g=.16):
    i=0
    while a<b-.05: tick(a,g*(1 if i%2 else .65)); a+=.36; i+=1
def waltz(at,ns,d=.2,g=.14): [ (pizz if i%3 else box)(at+i*d,s,g*(1 if i%3==0 else .7)) for i,s in enumerate(ns) if s]
# the man who laughs
long("mann",.02,2,.42,1.05); tick_(.05,C("price"),.12); popp(.55,.34); popp(1.35,.36); gliss(.55,.35,300,1100,.05); [pizz(.1+i*.18,s,.15) for i,s in enumerate(("C4","G4","C4","G4","C4","G4","Gb4","F4","E4","Eb4"))]; pads(0,C("price"),("C3","G3","E4"),.05,.05); drain(1.75,.10)
k=G("price","ein")-.12; q=G("price","kichern"); lach("kind",q-.12,.22,1.05); lach("frau",q+.35,.18,1.1); popp(q+.35,.18); tick_(C("price"),k,.12); [pizz(C("price")+.1+i*.22,s,.13) for i,s in enumerate(("C4","G4","E4","G4","C4","G4"))]; long("dick",k,2,.34); long("mann",k+.1,2,.3,.95); long("m2",k+.2,2,.3,1.04); [popp(k+x,.36) for x in(.45,.7,.95)]; pads(k,C("ban"),("F3","A3","C4"),.07,.05)
k1,k2=G("ban","kitzeln")-.12,G("ban","und")-.12; tick_(C("ban"),k2,.2); hit(C("ban")+.05,.45); [pizz(C("ban")+.05+i*.36,s,.15) for i,s in enumerate(("C3","G3","C3","G3","C3","G3","C3"))]; hit(k1+.05,.4); slap(k1+.05,.3); pads(k2,C("me"),("A2","E3","C4"),.08,.3,.4,900); waltz(k2+.1,("E5","C5","A4","D5","B4","G4","C5","A4","E4"),.19,.13); creak(k2+.3,.7,.05)
k=G("me","seit")-.12; box(C("me")+.05,"C5",.14); box(C("me")+.3,"E5",.12); pads(C("me"),k,("C3","G3"),.05,.1); whoosh(k,.8,.14); pads(k,C("oma"),("F3","A3","C4","E4"),.08,.1,.3,1500); [tick(k+.05+i*.045,.10) for i in range(20)]; [box(k+.1+i*.1,"C5",.07,1) for i in range(8)]
k=G("oma","die")-.12; pattern(C("oma"),C("woman")-.1,("C4","E4","G4",None,"A4","G4","E4",None),.19,.15); pads(C("oma"),C("woman"),("C3","G3","E4"),.045,.1); [tick(C("oma")+.1+i*.16,.10) for i in range(int((C("woman")-C("oma"))/.16)-1)]; bell(k+.05,.05)
k1,k2=G("woman","richtig")-.12,G("woman","alle")-.12; pads(C("woman"),k1,("D3","A3","F4"),.07,.2,.3,1000); [click(C("woman")+.2+i*.42,.3) for i in range(4)]; hit(k1+.05,.45); pads(k1,k2,("Bb2","F3","Db4"),.08,.05,.2,900); creak(k1+.1,.6,.07); pads(k2,C("ball"),("D3","F3","Ab3"),.07,.05,.2,1000); [pizz(k2+.05+i*.12,s,.12) for i,s in enumerate(("D5","Db5","D5","Db5","D5","Db5","D5","Db5"))]
a=C("ball"); k=G("ball","und")-.12; whoosh(a,.9,.18); gliss(a+.05,.9,500,1300,.03); [slap(a+x,g) for x,g in((1.18,.4),(1.5,.25),(1.75,.15))]; pads(a,k,("G2","D3","B3"),.05,.1); pads(k,C("age"),("E3","B3","G4"),.06,.2,.3,1200); [box(k+.15+i*.4,s,.11,3) for i,s in enumerate(("G4","B4","D5","B4"))]
hit(G("age","vierunddreißig")-.02,.5); pads(G("age","vierunddreißig"),C("photo"),("C3","Eb3","Ab3"),.09,.05,.4,1100)
a=C("photo"); k=G("photo","dann")-.12; waltz(a+.05,("C5","E4","G4","E5","G4","C5","D5","F4","A4","G5","B4","D5","C5","E4","G4"),.2,.17); pads(a,k,("C3","G3","E4","A4"),.08,.1,.2,1800); lach("f2",a+.3,.26); lach("frau",a+1.0,.24); lach("f2",a+1.95,.30,1.03); lach("m3",a+1.2,.18); slap(a+2.07,.5); bubbles(a+2.08,a+2.4,.07,8); popp(a+.9,.2); popp(a+1.85,.2); popp(a+2.55,.2); hit(k,.6); pads(k,C("again"),("A2","E3","C4"),.10,.05,.4,900); steps(k,C("again")-.1,.21,.13); creak(k+.7,.5,.07)
a=C("again"); pads(a,C("key"),("F2","C3","A3","E4"),.09,.4,.4,1400); [box(a+.15+i*.42,s,.13,3.6) for i,s in enumerate(("A4","C5","E5","D5"))]
# the prison
a=C("key"); pads(a,C("crowd"),("D2","A2","F3"),.08,.1,.3,700); [add(fx,pluck(f,.5),a+.4+i*.07,.10) for i,f in enumerate((3100,3700,2900,3400))]; [add(fx,pluck(f,.4),a+1.0+i*.17,.05) for i,f in enumerate((3300,2900,3600,3100))]; steps(a+.8,C("crowd"),.17,.08); [pizz(a+.05+i*.17,s,.13) for i,s in enumerate(("D4","F4","Ab4","F4","D4","F4","Ab4","B4","Ab4","F4"))]
k=G("crowd","und")-.12; creak(C("crowd"),.9,.12); slam(C("crowd")+.35,.4); pads(C("crowd"),k,("Bb1","F2","D3"),.10,.1,.2,700); steps(C("crowd")+.2,k,.3,.12); hit(k,.6); pads(k,C("slip"),("D2","A2","Eb3"),.10,.05,.3,700); heart(k,C("slip"),.5,.7,100)
a=C("slip"); k1,z=G("slip","er")-.1,G("slip","ausgerutscht")-.05; [tick(a+.1+i*.06,.05) for i in range(int((k1-a-.2)/.06))]; pads(a,k1,("D2","A2","F3"),.07,.05,.2,700); steps(k1,z,.12,.17); [pizz(k1+i*.12,s,.15) for i,s in enumerate(("D4","F4","A4","D5")*4) if k1+i*.12<z]; slide(z,.3,.35); gliss(z,.62,300,1500,.12); slam(z+.72,1.0); horn(z+.84,.26); click(z+1.05,.4)
cricket(z+1.35,C("laugh")+.5,.035)
# laughing
a=C("laugh"); k1,k2=G("laugh","dann")-.12,G("laugh","dann",1)-.12; g_=G("laugh","gekichert"); lach("kind",g_+.05,.26,.92); lach("jung",g_+.42,.26,.95); long("frau",k1+.05,2,.3); long("m2",k1+.1,2,.3); long("f3",k1+.3,2,.28); V_=("mann","dick","f2","jung","oma","kind","m2","m3","f3","frau")
for i,v in enumerate(V_): long(v,k2+.05+i*.06,7,.26-.012*i,.94+.03*(i%5)); long(v,k2+.55+i*.09,5,.13,1.08-.03*(i%4))
cheer(k2+.2,G("beards","und"),.05); pads(a,k1,("G2","D3"),.05,.2,.2,800); hit(k2,.5); pads(k2,C("beards"),("G2","D3","B3","F4"),.10,.05,.2,1900); shimmer(k2+.2,.06)
a=C("beards"); k,z=G("beards","und")-.12,G("beards","endlich")-.02; [popp(a+.1+i*.13,.26) for i in range(8)]; waltz(a,("C5","E4","G4","E5","G4","C5","G5","C5","E5"),.17,.19); pads(a,k,("C3","G3","E4"),.12,.05,.2,2100); waltz(k,("F5","A4","C5","E5","A4","C5","D5","G4","B4"),.17,.18); pads(k,z,("F2","C3","A3"),.10,.05,.1,2000); popp(z,.45); pads(z,C("couple"),("G2","D3","B3","F4"),.12,.05,.2,2200); shimmer(z+.05,.07); lach("oma",z+.35,.3)
a=C("couple"); pads(a,C("young"),("F2","C3","A3","E4"),.13,.2,.4,2000); [box(a+.1+i*.3,s,.17,3.6) for i,s in enumerate(("A4","C5","E5","G5","E5","C5"))]; steps(a,a+.7,.16,.12); lach("f3",a+1.5,.10); lach("m2",a+.6,.08)
a=C("young"); pads(a,C("end"),("G2","D3","B3"),.08,.2,.3,1300); [box(a+.1+i*.4,s,.14,3.4) for i,s in enumerate(("G4","B4","D5"))]
a=C("end"); k=G("end","und")-.12; popp(a+.02,.4); pads(a,k,("C3","G3","E4"),.11,.05,.2,2000); waltz(a+.05,("C5","E4","G4","E5","G4","C5","G5","B4","D5","C5"),.2,.16); pads(k,E("end"),("F2","C3","A3","D4"),.11,.1,.3,1900); [box(k+.1+i*.3,s,.15,3) for i,s in enumerate(("F5","E5","D5","A4","B4","D5"))]; q=E("end")+.1; pads(q,END-.05,("C3","G3","C4","E4","G4"),.17,.06,.9,2700); [box(q+i*.2,s,.21,3.6) for i,s in enumerate(("E5","G5","C6","G5","E6"))]; long("dick",q+.35,3,.3,.98); long("oma",q+.5,3,.3); popp(q+.1,.2); shimmer(q+.9,.05)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.75; dr=mus/.05*1.05
