# Runs inside audio.py. A cheeky mirror waltz, then a quiet cellar, and one long warm hug.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,.6),(C("papa"),.25),(C("cellar"),0),(C("again"),0),(C("end"),.5)]); ht=pts([(0,.3),(C("aunt"),.5),(C("papa"),0)])
for a in T["cuts"]: flip(a,.04)
end=T["total"]
def glass(at,g=.10): [tone(at+i*.05,.5,(f,f*1.503),g*(1-.15*i)) for i,f in enumerate((1318,1760,2637))]
glass(0,.05); pattern(.1,C("teacher"),("C5","E5","G5","E5","A4","C5","E5","C5"),.2,.15,pizz); pads(0,C("teacher"),("C3","G3","E4"),.08,.05); steps(.1,1.6,.28,.10); cheer(.2,2.4,.03)
k=G("teacher","sein")-.15; pads(C("teacher"),k,("F2","C3","A3"),.07,.1); pattern(C("teacher"),k,("F4","A4","C5","A4"),.26,.12,pizz); glass(k,.05); pads(k,C("police"),("D3","A3","F4"),.06,.1); [gliss(x_,.7,90,60,.05) for x_ in (k+.3,k+1.5)]; [box(k+.3+i*.55,s,.11,3) for i,s in enumerate(("A4","F4","D4"))]
k=G("police","ihr")-.15; pads(C("police"),k,("E2","B2","G3"),.08,.05); [hit(C("police")+.1+i*.5,.25) for i in range(2)]; glass(k,.05); pattern(k,C("aunt"),("A4","C5","E5","C5","D5","F5","A5","F5"),.16,.17,pizz); [hit(k+.05+i*.42,.4) for i in range(int((C("aunt")-k)/.42))]; pads(k,C("aunt"),("A2","E3","C4"),.09,.05)
k=G("aunt","ihr")-.3; z=G("aunt","fenster")-.4; pads(C("aunt"),k,("C3","G3","E4","C5"),.08,.1); [box(C("aunt")+.1+i*.36,s,.13) for i,s in enumerate(("G4","C5","C5","C5","E5"))]; glass(k,.05); steps(k+.1,z,.14,.18); gliss(z,.35,300,900,.10); whoosh(z,.4,.25); gliss(z+.75,.6,1100,280,.09); slap(z+1.35,.4)
k=G("papa","er")-.1; pads(C("papa"),k,("A2","E3","C4"),.06,.2,.4,900); [tick(C("papa")+.2+i*.5,.11) for i in range(int((C("hand")-C("papa"))/.5))]; pads(k,G("papa","und")-.1,("F2","C3","A3"),.06,.3,.4,900); flip(k+.35,.12); pads(G("papa","und")-.1,C("hand"),("D2","A2","F3"),.07,.3,.4,800); [box(G("papa","und")+.2+i*.55,s,.11,3.4) for i,s in enumerate(("F4","E4","C4"))]
k=G("hand","hat")-.1; [box(C("hand")+.1+i*.2,s,.13) for i,s in enumerate(("C5","E5","G5"))]; flip(C("hand")+.3,.12); [slap(k+.25+i*.21,.14) for i in range(5)]; z=E("hand")-.75; slap(z,.3); gliss(z+.05,.5,420,210,.07)
k=G("cellar","einen")-.1; pads(C("cellar"),k,("E2","B2","G3"),.05,.3,.4,700); [gliss(C("cellar")+.3+i*.8,.45,170,230,.03) for i in range(2)]; whoosh(k,.7,.30); shimmer(k+.5,.06); glass(k+.7,.06); k2=G("cellar","und")-.1; pads(k,k2,("C3","G3","D4"),.06,.2); steps(k2,k2+.7,.28,.22); hit(k2+.1,.4); pads(k2,C("cover"),("A2","E3","B3"),.06,.1,.4,800)
pads(C("cover"),C("looked"),("D2","A2","F3"),.07,.1,.4,700); heart(C("looked"),C("hold"),.25,.5,80); riser(C("looked")+.3,C("hold")+.05,.10)
glass(C("hold")+.05,.08); shimmer(C("hold")+.1,.05); pads(C("hold"),C("turn"),("F2","C3","A3","E4"),.11,.4,.5,1500); [box(C("hold")+.35+i*.42,s,.17,3.4) for i,s in enumerate(("A4","C5","E5","G5","E5"))]
pads(C("turn"),C("how"),("D2","A2","F3","C4"),.07,.4,.5,900); [box(C("turn")+.5+i*.6,s,.12,3.4) for i,s in enumerate(("F4","E4"))]
pads(C("how"),C("copy"),("Bb2","F3","D4"),.06,.5,.5,800); [box(C("how")+.8+i*1.0,s,.09,3.6) for i,s in enumerate(("D5","C5","A4"))]
k=G("copy","und")-.1; pads(C("copy"),k,("C3","G3","E4"),.08,.4,.5,1200); [box(C("copy")+.2+i*.3,s,.13,3) for i,s in enumerate(("E4","G4","A4","C5","D5","E5","G5"))]; pads(k,C("stiff"),("F2","C3","A3","G4"),.09,.4,.5,1400); steps(k+.4,C("stiff")-.6,.26,.08)
heart(C("stiff"),G("stiff","und"),.32,.6,68); k=G("stiff","und")-.1; pads(C("stiff"),k,("G2","D3","A3","C4"),.07,.2,.4,900); pads(k,C("again"),("G2","D3","B3","F4"),.10,.4,.5,1500); [box(k+.3+i*.4,s,.14,3.4) for i,s in enumerate(("B4","D5","F5"))]
pads(C("again"),C("end"),("C3","G3","C4","E4","B4"),.16,.15,.5,2400); add(fx,sub(48,1.5),C("again")+.05,.4); [box(C("again")+.3+i*.22,s,.19,3.4) for i,s in enumerate(("E5","G5","C6"))]
a=C("end"); k=G("end","machen")-.15; pattern(a,END-.4,("C4","E4","G4","B4","A4","G4","E4","G4"),.21,.17); pads(a,k,("F2","C3","A3","E4"),.10,.2); pads(k,END-.1,("C3","G3","C4","E4","G4"),.15,.15,1,2400); glass(k+.2,.05); [box(k+.4+i*.3,s,.2,3.4) for i,s in enumerate(("E5","G5","B5","C6"))]; shimmer(E("end")+.5,.06)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.75; dr=mus/.05*1.05
