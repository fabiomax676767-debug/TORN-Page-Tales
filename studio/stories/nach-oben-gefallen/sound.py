# Runs inside audio.py. A playful midnight tune, then a chase, weightless music in the clouds, a warm march home.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(C("empty"),.35),(C("run"),.9),(C("bell"),0),(C("catch"),1),(C("fall"),0)]); ht=pts([(0,0),(C("run"),.9),(C("bell"),0),(C("catch"),.8),(C("fall"),0)])
for a in T["cuts"]: flip(a,.045)
end=T["total"]
# midnight: bell, and everything goes up
tower(.02,196,.26); [gliss(.15+i*.22,1.3,180+40*i,700+120*i,.035) for i in range(4)]; whoosh(.1,2.6,.10); pattern(.05,C("stuff"),("E4","B4","G4","B4","E5","B4","G4","B4"),.17,.16); pads(0,C("stuff"),("E2","B2","G3"),.06,.05)
k1,k2,k3=G("stuff","autos")-.12,G("stuff","mülltonnen")-.12,G("stuff","herr")-.12
pattern(C("stuff"),k3,("C4","G4","E4","G4","C5","G4","E4","G4"),.17,.15); pads(C("stuff"),k3,("C3","G3","E4"),.05); whoosh(k1,.8,.18); tone(k1+.05,.10,(415,523),.07); tone(k1+.22,.16,(415,523),.07); whoosh(k2,.7,.14); [slap(k2+.1+i*.16,.18) for i in range(3)]
pattern(k3,C("belt")-.1,("F4","A4","C5","F5","E5","C5","A4","C5"),.19,.16); pads(k3,C("belt")-.1,("F2","C3","A3","E4"),.055); bubbles(k3,C("belt"),.05,26); gliss(k3,1.2,300,900,.05)
u,z=G("belt","und")-.1,G("belt","fällt")-.15
pads(C("belt"),u,("A2","E3","C4"),.05,.2); [box(C("belt")+.1+i*.5,s,.10) for i,s in enumerate(("A4","C5","E5"))]; click(C("belt")+.55,.3); click(C("belt")+.85,.3); steps(u,z,.3,.10); pads(u,z,("D3","A3","F4"),.05,.1); whoosh(z,1.4,.32); gliss(z,1.3,260,1500,.08); add(fx,sub(44,1.6),z,.4); pads(z,C("papa"),("Bb2","F3","D4"),.05,.1)
k,z=G("papa","er")-.1,E("papa")-.55; pads(C("papa"),k,("D3","A3","F4"),.055,.3); pads(k,z,("Bb2","F3","D4","A4"),.05,.2); [box(C("papa")+.2+i*.6,s,.11) for i,s in enumerate(("D5","A4","F4","A4","Bb4"))]; meow(k-.05,.06); whoosh(z,1.3,.3); gliss(z,1.1,240,1300,.07); meow(z+.12,.05)
# the empty bed
pads(C("empty"),C("street"),("D2","A2","E3"),.08,.3,.3,700); heart(C("empty")+.4,C("run"),.18,.4,80); [tick(C("empty")+.3+i*.5,.12) for i in range(18)]; hit(G("empty","leer")-.15,.5)
pads(C("street"),C("lamp"),("Bb2","F3","C4"),.055,.3); pads(C("lamp"),C("run"),("F3","C4","A4","E5"),.055,.3); [box(C("lamp")+.2+i*.5,s,.13) for i,s in enumerate(("A4","C5","F5","E5"))]
i_,z=G("run","ich")-.1,G("run","bin")-.1; [tick(C("run")+i*.25,.3) for i in range(6)]; hit(C("run"),.5); pads(C("run"),C("bell"),("D2","A2","D3"),.08,.05,.05,700); slide(i_+.1,.7,.14); slide(i_+.7,.6,.12); steps(z,C("bell"),.17,.20); riser(z-.3,C("bell"),.26)
# twelve
tower(C("bell")+.02,147,.5,4.2); tower(E("bell")-.12,147,.42,4); z=E("bell")-.15; whoosh(z,1.6,.3); gliss(z,1.4,160,900,.07); add(fx,sub(40,2.4),z,.6); pads(z,C("catch"),("D2","Ab2","D3"),.08,.05,.05,700); steps(z,C("catch"),.16,.18)
g_,l_,z=G("catch","fuß")-.05,G("catch","die")-.1,E("catch")+.12; whoosh(C("catch"),.8,.2); slap(g_,.6); add(fx,sub(52,1.0),g_,.5); creak(l_,1.2,.07); creak(l_+1.1,1.1,.09); pads(C("catch"),z,("D2","A2","F3"),.08,.05,.03,900); [tick(G("catch","drei")-.05+i*.3,.35) for i in range(3)]; riser(l_,z,.25); slap(z,1.0); hit(z,.9); whoosh(z,.6,.4)
# falling up
k,m_=G("fall","immer")-.1,G("fall","mitten")-.15; n=int((C("city")-C("fall")+.2)*SR); q=np.arange(n)/n; add(fx,(bp(nz(n),200,1400)*(1-q*.5)+bp(nz(n),1200,5200)*q)*(.35+.65*q)*np.minimum(1,(1-q)*8),C("fall"),.26)
pads(C("fall"),k,("D3","A3","F4"),.06,.1); pads(k,m_,("E3","B3","G4"),.065,.1); pads(m_,C("city"),("F3","C4","A4"),.07,.1); pattern(C("fall"),C("city"),("D5","F5","A5","F5"),.13,.10); [whoosh(m_+i*.42,.5,.24) for i in range(4)]
# the city above the clouds
pads(C("city"),C("caught"),("Bb2","F3","D4","A4","C5"),.10,.5,.6,2200); shimmer(C("city")+.05,.07); shimmer(C("city")+1.6,.04,("D6","F6","A6","C7","F7")); pattern(C("city")+.2,C("caught"),("Bb4","D5","F5","A5","F5","D5"),.26,.12,box)
hug=lambda at,g=.2,d=.4: [box(at+i*d,s,g,3.4) for i,s in enumerate(("C5","F5","A5","G5","F5"))]
slap(C("caught")+.35,.4); pads(C("caught"),C("seen"),("F2","C3","A3","E4"),.09,.1); pads(C("seen"),C("rope"),("Bb2","F3","D4","A4"),.085,.2); hug(S("seen")+.05,.17,.42)
# the rope that is too short
u,z=G("rope","um")-.1,G("rope","es")-.1; pads(C("rope"),u,("D3","A3","F4"),.055,.3); pads(u,z,("G2","D3","Bb3"),.055,.3); [slide(C("rope")+.3+i*.85,.5,.07) for i in range(5)]; [pizz(C("rope")+.2+i*.42,s,.13) for i,s in enumerate(("D4","F4","A4","D4","F4","A4","G4","Bb4","D5","G4"))]; pads(z,C("line"),("Eb3","Bb3","G4"),.055,.2); gliss(z+.1,1.6,700,240,.05); add(fx,sub(46,1.4),G("rope","kurz"),.35)
k=G("line","wäscheleine")-.15; heart(C("line"),k,.3,.5,96); pads(C("line"),k,("C3","G3"),.05,.1,.1,900); pads(k,C("down"),("C3","G3","E4","Bb4"),.09,.1,.2); shimmer(k+.45,.06); cheer(k+.5,C("down")+.1,.045)
# home
a=C("down"); k,z=G("down","sogar")-.1,G("down","mit")-.1; pattern(a,C("end"),("F4","A4","C5","F5","C5","A4","G4","Bb4"),.19,.17); pads(a,k,("F2","C3","A3","F4"),.09,.1); pads(k,C("end"),("Bb2","F3","D4","G4"),.09,.1); bell(a+.05,.08); bell(a+.8,.06); cheer(a,k+.4,.045); gliss(k,z-k,900,200,.05); slam(z+.2,.7); bubbles(z+.2,z+1.4,.07,22); whoosh(z+.15,.5,.25,400,5000,False)
a=C("end"); k=G("end","mit")-.12; pads(a,k,("C3","G3","E4","Bb4"),.08,.2,.2); steps(a+.6,a+1.1,.25,.14); slap(k,.25); meow(k+.18,.17); pads(k+.05,END-.1,("F2","C3","F3","A3","C4","F4"),.15,.1,.9,2400); hug(k+.75,.24,.34); shimmer(k+.8,.05); cheer(k+.4,END,.045); pattern(k+2.5,END-.2,("F5","A5","C6","A5"),.17,.12)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("F5","A5","C6"))]; pads(END+.1,end,("F3","A3","C4"),.07,.3)
dr=mus/.05*1.05
