# Runs inside audio.py. An uneasy ticking tune, electric flicker, silence for the note, then house after house comes back.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(.05,.35),(C("plates"),.2),(C("note"),0),(C("run"),.95),(C("flicker"),.8),(C("scream"),.95),(C("back"),0)]); ht=pts([(0,0),(C("run"),.8),(C("flicker"),.4),(C("scream"),.8),(C("back"),0)])
for a in T["cuts"]: flip(a,.04)
end=T["total"]
def zap(a,b,g=.06,k=9):
    x=a
    while x<b: L=r.uniform(.03,.11); n=int(L*SR); q=np.arange(n)/SR; add(fx,(np.sign(np.sin(2*np.pi*r.uniform(70,130)*q))*.6+bp(nz(n),1500,7000)*.9)*np.exp(-q*8),x,g*r.uniform(.5,1.2)); x+=L+r.uniform(.02,1.6/k)
def pop(at,g=.5): slap(at,g); gliss(at,.22,260,1200,.10); add(fx,pluck(620,.6),at+.1,.10)
def motif(at,g=.14,d=.36): [box(at+x*d,s,g,3) for x,s in((0,"E5"),(1,"B4"),(2,"C5"),(3,"G4"))]
# eight o'clock
[tone(.02+i*.17,.10,(988,),.07) for i in range(2)]; zap(.12,1.75,.07,12); whoosh(1.55,.5,.25); pop(1.75,.8); hit(1.75,.6); motif(.05,.13,.42); pads(0,1.75,("E2","B2","G3"),.07,.05); pads(1.75,C("gone"),("C2","G2","E3"),.08,.05); motif(1.9,.11,.32)
k=G("gone","und")-.1; pads(C("gone"),k,("A2","E3","C4"),.055,.3,.4,900); pattern(k,C("plates")-.1,("G4","B4","D5","B4","E5","B4"),.24,.11,box); pads(k,C("plates"),("G2","D3","B3"),.045,.2)
k,z=G("plates","vier")-.1,G("plates","wir")-.1; pads(C("plates"),k,("E2","B2","G3","D4"),.06,.4,.4,1000); [tick(C("plates")+.1+i*.5,.12) for i in range(12)]
for j in range(4): at=C("plates")+.95+j*.5; add(fx,pluck(1500+120*j,.5),at,.12); click(at,.3); box(at,("E4","G4","B4","D5")[j],.13)
pads(k,z,("C3","G3","E4"),.06,.2); hit(k+.05,.35); pads(z,C("gap"),("A2","E3","C4"),.07,.3,.4,1000); motif(z+.1,.12,.36)
k=G("gap","auf")-.1
for j in range(4): add(fx,pluck(1900+150*j,.35),C("gap")+.6+j*.3,.09)
pads(C("gap"),k,("E2","B2","G3"),.06,.2); pads(k,C("note"),("C3","G3","B3"),.07,.2); q=G("gap","lücke")-.1; add(fx,sub(44,1.6),q,.5); motif(q,.12,.3)
pads(C("note"),C("read"),("A2","E3","C4"),.055,.4,.5,800); slide(C("note")+.8,.7,.12); heart(C("note")+1.2,C("read"),.2,.35,70)
pads(C("read"),C("forgot"),("F2","C3","E3"),.075,.4,.5,700); heart(C("read"),C("forgot"),.35,.5,78); scratch(S("read"),E("read"),.018); [box(C("read")+.2+i*.8,s,.10,3) for i,s in enumerate(("C5","B4","E5","B4"))]
pads(C("forgot"),C("run"),("A2","E3","C4","G4"),.10,.15,.5,1300); add(fx,sub(42,2.2),C("forgot")+.05,.6); motif(C("forgot")+.3,.13,.3)
# running against the clock
k,m1,m2=G("run","ich",1)-.1,G("run","jede")-.1,G("run","jeden")-.1; steps(C("run"),k,.19,.2); pads(C("run"),k,("E2","B2","G3"),.08,.1); pads(k,m1,("C3","G3","E4"),.07,.1); pads(m1,m2,("D3","A3","Gb4"),.07,.1); pads(m2,C("flicker"),("B2","Gb3","D4"),.075,.1); [tone(m1+.12+i*.32,.22,(660,528),.05) for i in range(3)]; [tick(C("run")+i*.25,.2) for i in range(int((C("scream")-C("run"))/.25))]
k=G("flicker","und")-.1; [tone(C("flicker")+.05+i*.4,.22,(988,),.07) for i in range(3)]; pads(C("flicker"),k,("E2","B2","E3"),.09,.1,.2,800); zap(k,C("back")-.1,.05,10); pads(k,C("scream"),("C2","G2","Eb3"),.09,.1,.2,800); hit(k,.6); riser(k+.4,C("scream"),.16)
pads(C("scream"),C("names"),("A2","E3","C4"),.09,.1); steps(C("scream"),C("scream")+.4,.2,.1)
for i,(x_,s) in enumerate(((G("names","familie"),"E4"),(G("names","oma"),"G4"),(G("names","herr"),"B4"),(G("names","ben"),"E5"))): hit(x_-.03,.5+.1*i); box(x_,s,.2); gliss(x_,.4,220+90*i,500+160*i,.05)
pads(C("names"),C("back"),("E2","B2","G3","B3"),.10,.1,.2,1500); riser(C("names")+1.2,C("back")+.1,.24)
# house after house
z0=C("back"); hit(z0+.12,1.0); add(fx,sub(48,1.6),z0+.12,.5)
for i,(d,s) in enumerate(((.15,"C5"),(.5,"E5"),(.85,"G5"),(1.2,"C6"),(1.5,"D6"),(1.8,"E6"))): pop(z0+d,.7); box(z0+d,s,.2)
pads(z0+.1,C("boy"),("C3","G3","C4","E4"),.13,.06,.5,2300); cheer(z0+.6,C("boy")+.6,.05); shimmer(z0+2,.05)
k=G("boy","mit")-.1; pads(C("boy"),k,("F2","C3","A3"),.07,.3); [pizz(C("boy")+.2+i*.4,s,.15) for i,s in enumerate(("F4","A4","C5","A4"))]; pads(k,C("late"),("G2","D3","B3"),.06,.1); [slap(k+.45+i*.42,.16) for i in range(3)]
pads(E("late")+.1,C("end"),("C3","G3","E4","B4"),.12,.1,.5,2300); [box(E("late")+.15+i*.24,s,.18,3) for i,s in enumerate(("E5","G5","B5","C6"))]
a=C("end"); k=G("end","und")-.1; pattern(a,END-.4,("C4","E4","G4","B4","A4","G4","E4","D4"),.21,.15); pads(a,k,("F2","C3","A3","E4"),.08,.2); pads(k,G("end","namen"),("G2","D3","B3","F4"),.09,.2,.3); pads(G("end","namen"),END-.1,("C3","G3","C4","E4","G4"),.15,.12,1,2400); [box(G("end","namen")+.3+i*.34,s,.2,3.4) for i,s in enumerate(("E5","B5","C6","G6"))]; add(fx,pluck(1700,.4),k+1.6,.10); crackle(k+2.6,END-.2,.07)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.8; dr=mus/.05*1.05
