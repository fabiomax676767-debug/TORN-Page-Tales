# Runs inside audio.py. Light plucks with little beeps for the batteries, then a night with a soft hum, a warm end.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(C("mad"),.3),(C("smile"),0)]); ht=pts([(0,0)])
for a in T["cuts"]: flip(a,.04)
end=T["total"]
def beep(at,f=1320,g=.05,L=.09): tone(at,L,(f,f*2),g)
def down(at,g=.10): gliss(at,.8,760,90,g); add(fx,sub(46,1.0),at+.55,.35)
def hum(a,b,g=.05): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,(np.sin(2*np.pi*110*q)+.6*np.sin(2*np.pi*220*q+.5*np.sin(2*np.pi*3*q))+.3*np.sin(2*np.pi*330*q))*(.75+.25*np.sin(2*np.pi*2.2*q))*np.minimum(1,np.minimum(q,(b-a)-q)*3),a,g)
def warm(at,g=.2,d=.42): [box(at+x*d,s,g,3.4) for x,s in((0,"D5"),(1,"Gb5"),(2,"A5"),(3,"B5"),(4,"A5"))]
[beep(.05+i*.11,900+220*i,.05) for i in range(4)]; pattern(0,C("rule"),("D4","A4","Gb4","A4","B4","A4","Gb4","E4"),.19,.17); pads(0,C("rule"),("D3","A3","Gb4"),.05,.08); steps(.2,C("rule"),.35,.08)
k,z,e=G("rule","bei")-.1,G("rule","fällst")-.05,G("rule","egal")-.1; pattern(C("rule"),k,("G4","B4","D5","B4"),.19,.16); pads(C("rule"),k,("G2","D3","B3"),.05,.1); bell(G("rule","hundert"),.08); [beep(k+i*(z-k)/3,700-120*i,.07) for i in range(3)]; down(z-.05,.12); slam(z+.45,.8); down(e+.2,.09); slap(e+.72,.5); bubbles(e+.72,e+1.3,.07,10)
k=G("cost","streiten")-.1; pattern(C("cost"),k,("A4","B4","Db5","D5","E5","Gb5","G5","A5"),.17,.15); steps(C("cost")+.1,k,.24,.13); [beep(C("cost")+.5+i*.7,700,.05) for i in range(2)]; pads(k,C("opa"),("E3","Bb3","Db4"),.055,.05); [beep(k+.3+i*.08,900-40*i,.045,.05) for i in range(10)]; hit(k,.4)
k=G("opa","der",1)-.1; pads(C("opa"),k,("D3","A3","Gb4"),.06,.3); pads(k,C("nine"),("B2","Gb3","D4"),.06,.2); [box(C("opa")+.2+i*.55,s,.13) for i,s in enumerate(("Gb5","E5","D5","B4","A4","B4"))]; [beep(k+.25+i*.13,520+30*i,.05,.06) for i in range(9)]; tone(k+1.5,.28,(300,302),.07)
k,z=G("nine","davon")-.1,G("nine","und")-.1; pads(C("nine"),k,("G2","D3","B3"),.055,.2); pattern(k,z,("G4","B4","D5","G5","E5","D5"),.2,.14); pads(k,z,("C3","G3","E4"),.05,.2); crackle(k,z,.08); pads(z,C("mad"),("A2","E3","C4"),.065,.4,.5,900); [tick(z+.3+i*.62,.16) for i in range(3)]
pads(C("mad"),C("lazy"),("D2","A2","F3"),.08,.1,.1,800); riser(C("mad")+1.0,S("lazy"),.18); hit(S("lazy")-.02,.7); pads(C("lazy"),C("smile"),("D2","A2","Eb3"),.06,.05,.3,700)
pads(C("smile"),C("night"),("G2","D3","B3","Gb4"),.07,.5,.7); [box(C("smile")+.5+i*.55,s,.13,3) for i,s in enumerate(("B4","D5","Gb5"))]
# the night
pads(C("night"),C("cable"),("E2","B2","G3","D4"),.08,.5,.5,900); hum(C("night"),C("stop")+.3,.035); [box(C("night")+.3+i*.7,s,.10,3) for i,s in enumerate(("G5","E5","B4","D5","B4"))]; heart(C("cable"),C("count"),.2,.32,72); pads(C("cable"),C("count"),("C3","G3","B3","E4"),.08,.4)
for i,x_ in enumerate((G("count","hundert"),G("count","achtzig"),G("count","vierzig"),G("count","neun"))): beep(x_-.05,1100-250*i,.08,.12); add(fx,sub(60-5*i,.9),x_-.03,.18+.08*i)
pads(C("count"),C("twist"),("A2","E3","G3","C4"),.09,.4,.4,1000)
k=G("twist","meiner")-.1; pads(C("twist"),k,("B2","Gb3","D4"),.07,.3); pads(k,C("every"),("G2","D3","B3","Gb4"),.11,.1,.5,1900); hit(k,.35); warm(k+.05,.17,.4)
pads(C("every"),C("stop"),("E2","B2","G3","D4"),.10,.3,.4,1600); [box(C("every")+.2+i*.42,s,.15) for i,s in enumerate(("G5","Gb5","D5","B4","G4","B4","D5"))]; pads(C("stop"),C("you"),("C3","G3","E4"),.08,.2,.3); down(C("you")-.25,.05)
pads(C("you"),C("end"),("D3","A3","D4","Gb4"),.13,.12,.6,2200); warm(E("you")+.05,.2,.24)
# the hill
a,k,z=C("end"),G("end","das")-.1,G("end","aber")-.1; pads(a,k,("G2","D3","B3","G4"),.10,.3); pattern(a,z,("G4","B4","D5","Gb5","E5","D5","B4","D5"),.24,.12,box); pads(k,z,("E3","B3","G4"),.08,.2); [beep(k+.3+i*.4,620,.03,.05) for i in range(4)]; pads(z,G("end","zusammen"),("C3","G3","E4","B4"),.11,.2,.3); pads(G("end","zusammen"),END-.1,("D3","A3","D4","Gb4","A4","D5"),.16,.15,1.1,2500); warm(z+.05,.2,.4); warm(G("end","zusammen")+.4,.24,.36); shimmer(G("end","zusammen")+.2,.05)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("A5","D6","Gb6"))]; pads(END+.1,end,("D3","A3","Gb4"),.07,.3)
dr=mus/.05*1.05
