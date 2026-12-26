# Runs inside audio.py. Every head has its own weather, so every head has its own sound. A sun theme that turns out to be the hum of a light bulb; a storm; and then silence in the middle.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(C("door"),.55),(C("roof"),1.0),(C("shout"),.9),(C("in"),1.1),(G("middle","nichts")-.1,0)]); ht=pts([(0,0),(C("roof"),.7),(C("in"),1.0),(G("middle","nichts")-.1,0)])
for a in T["cuts"]: flip(a,.035)
end=T["total"]
def theme(at,g=.17,d=.27,f=box): [f(at+x*d,s,g) for x,s in((0,"D5"),(1,"Gb5"),(2,"A5"),(3,"D6"),(5,"B5"),(6,"A5"),(7,"Gb5"))]
def zap(at,g=.5): n=int(.5*SR); q=np.arange(n)/SR; add(fx,(np.sign(np.sin(2*np.pi*(90+900*np.exp(-q*22))*q))*.4+bp(nz(n),1500,9000))*np.exp(-q*11)*(.5+.5*np.sign(np.sin(2*np.pi*47*q))),at,g); thunder(at+.03,g*.9,1.8)
def squish(at,g=.3): n=int(.22*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),350,1700)*np.sin(np.pi*q/.22)**.7*(1+.8*np.sin(2*np.pi*38*q)),at,g); bubbles(at+.05,at+.3,.08,7)
def hum(a,b,g=.02): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,(np.sin(2*np.pi*100*q)+.6*np.sin(2*np.pi*200*q)+.35*np.sin(2*np.pi*400*q))*np.minimum(1,np.minimum(q,q[::-1])*20),a,g)
def drip(at,f=1500,g=.10): n=int(.14*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*f*(1+2.6*q)*q)*np.exp(-q*34),at,g)
R_=env([(0,.030),(C("rules")-.1,.030),(C("rules"),.006),(G("rules","und"),.02),(C("snow"),0),(C("timo"),.008),(G("timo","sogar"),.02),(C("rain"),.050),(G("rain","und"),.045),(G("rain","und")+.8,.003),(C("closet"),.0),(C("closet")+.1,.012),(C("door"),.02),(G("door","aufgegangen")-.15,.03),(G("door","aufgegangen"),.10),(C("in"),.09),(G("middle","nichts")-.15,.08),(G("middle","nichts")-.05,0),(C("umbrella"),0),(C("umbrella")+.3,.035),(C("kitchen"),.030),(G("end","trocken"),.018),(END,.018),(END+.1,0),(end,0)]); fx+=rain*R_
W_=env([(0,0),(C("snow")-.02,0),(C("snow")+.1,.26),(C("timo")-.1,.26),(C("timo"),0),(G("door","aufgegangen")-.15,.05),(G("door","aufgegangen")+.05,.5),(C("roof"),.55),(C("shout"),.42),(C("in"),.5),(G("middle","nichts")-.15,.5),(G("middle","nichts")+.05,.035),(C("umbrella"),.03),(C("umbrella")+1.5,0),(end,0)]); fx+=(bp(w,220,900)*1.4+bp(w,900,2600)*.45)*(.55+.45*lfo(.23)*lfo(.11,1)+.25*lfo(.7,2))*W_*.5
# the street: all kinds of weather at once
theme(.12,.18,.30); pads(0,C("rules"),("D3","A3","Gb4"),.07,.05); [pizz(.12+i*.3,s,.12) for i,s in enumerate(("D3","A3","D3","A3","G3","D4","A3","A3"))]; thunder(1.55,.16,1.4)
k,z=G("rules","und")-.12,G("rules","blitz")-.02; pads(C("rules"),k,("G3","B3","D4","Gb4"),.07,.1); gliss(C("rules")+.15,.7,440,1320,.05); shimmer(C("rules")+.5,.06,("D6","Gb6","A6","D7","Gb7")); pads(k,z,("E2","B2","G3"),.08,.1,.2,800); riser(k+.3,z,.2); zap(z,.55); hit(z,.8); [crackle(z+.3,C("snow")-.05,.08)]
a=C("snow"); pads(a,C("timo"),("B2","Gb3","D4"),.07,.1,.3,1000); [add(fx,pluck(2600+300*(i%3),.4),a+.1+i*.11,.022) for i in range(18)]; [pizz(a+.1+i*.36,s,.15) for i,s in enumerate(("B4","Gb4","D4","Gb4","B4"))]
k=G("timo","sogar")-.12; theme(C("timo"),.18,.24); pads(C("timo"),k,("D3","A3","D4","Gb4"),.08,.1); hum(C("timo"),k,.010); pads(k,C("rain"),("G2","D3","Bb3"),.08,.2,.5,900); steps(k,C("rain"),.38,.10); [box(k+.15+i*.42,s,.12,3) for i,s in enumerate(("D5","Bb4","A4","G4"))]
k=G("rain","und")-.12; pads(C("rain"),k,("G2","D3","Bb3","F4"),.08,.3,.4,900); [drip(C("rain")+.1+i*.19,1200+230*(i*3%5),.09) for i in range(8)]; [gliss(C("rain")+.75,.12,900,1300,.05)]; pads(k,C("shoes"),("D3","A3","Gb4"),.10,.3,.4,1800); theme(k+.35,.16,.27); hum(k+.3,C("shoes")-.1,.010)
k,z=G("shoes","nur")-.1,G("shoes","seine")-.12; theme(C("shoes")+.02,.18,.22,pizz); pads(C("shoes"),k,("G3","B3","D4","Gb4"),.08,.1); cheer(C("shoes")+.1,k,.025); pads(k,z,("E3","B3"),.05,.1,.3,700); squish(z+.33,.35); squish(z+.93,.38); pads(z,C("closet"),("E2","B2","G3"),.06,.1,.4,700); pizz(z+.35,"E4",.15); pizz(z+.95,"Eb4",.15); drip(z+1.2,1400,.12)
# the wardrobe
a=C("closet"); k=G("closet","aus")-.12; pads(a,C("wire"),("B1","Gb2","D3"),.09,.3,.6,600); thunder(G("closet","donnern")-.15,.34,2.4); creak(k+.1,.9,.10); thunder(k+.45,.3,1.8); [drip(a+.2+i*.55,1100,.10) for i in range(5)]; heart(a+.2,C("wire"),.35,.55,84)
k,z=G("wire","es")-.12,G("wire","draht")+.1; pads(C("wire"),k,("G2","D3","A3"),.06,.3,.4,900); hum(C("wire"),z,.022); [box(C("wire")+.25+i*.42,s,.12,3) for i,s in enumerate(("D5","Gb5","A5"))]; hit(k+.06,.45); pads(k,C("door"),("E2","B2","G3"),.07,.1,.5,700); click(z,.8); [tone(z+.06+i*.13,.05,(100,200,400),.10) for i in range(3)]; click(z+.48,.9); drain(z+.45,.10,700,120)
k,z=G("door","und")-.1,G("door","aufgegangen")-.15; thunder(C("door")+.1,.3,2.0); [creak(C("door")+.3+i*.55,.5,.10) for i in range(3)]; [add(fx,knock(),k-.2+i*.13,.35+.07*i) for i in range(8)]; riser(k,z,.35); slam(z,1.2); thunder(z,.7,2.8); whoosh(z-.05,1.3,.45,250,3200)
# the storm
a=C("roof"); z=a+.28; k=G("roof","und")-.1; creak(a,.4,.16); slam(z,1.2); [slap(z+.1+i*.09,.35) for i in range(7)]; thunder(z+.25,.55,3); pads(a,C("shout"),("B1","Gb2","D3","F3"),.12,.05,.2,1200); gliss(k,1.2,300,1100,.07); whoosh(k,1.4,.4)
pads(C("shout"),C("in"),("G2","D3","Bb3"),.10,.05,.2,1200); thunder(G("shout","ich")-.1,.35,2.2); k=G("in","ich")-.1; steps(C("in"),k,.085,.14); pads(C("in"),k,("A2","E3","C4"),.10,.05,.1,1200); pads(k,C("middle"),("B1","Gb2","B2"),.12,.05,.3,900); hit(k,.8); steps(k+.1,C("middle"),.42,.16); thunder(k+.5,.4,2.0)
k=G("middle","nichts")-.12; pads(C("middle"),k,("B1","Gb2","D3"),.11,.05,.05,1000); riser(C("middle")+.4,k,.30); thunder(C("middle")+.9,.35,1.5)
# silence
box(k+.12,"D6",.12,4); box(k+1.15,"A5",.09,4); box(k+1.9,"Gb5",.07,4); tone(k+.15,C("cry")-k,(1174,),.004)
a=C("cry"); k=G("cry","und")-.12; [box(a+.2+i*.62,s,.12,3.6) for i,s in enumerate(("B4","D5","Gb5","E5","D5","B4"))]; pads(k,C("umbrella"),("G2","D3","B3"),.07,.6,.7,900); drip(k+.7,1300,.05); drip(k+1.6,1200,.05)
a=C("umbrella"); op=G("umbrella","aufgemacht")-.25; pads(a,op,("E3","B3","D4"),.07,.4,.4,1100); [box(a+.2+i*.5,s,.12,3) for i,s in enumerate(("G4","B4","D5","Gb5","E5"))]; whoosh(op-.1,.35,.25,400,2600); slap(op+.18,.5); pads(op+.1,C("kitchen"),("D3","A3","D4","Gb4"),.14,.1,.5,2200); theme(op+.25,.2,.25); shimmer(op+.35,.05,("D6","Gb6","A6","D7"))
a=C("kitchen"); pads(a,C("end"),("G2","D3","B3","D4"),.10,.2,.3,1800); pattern(a,C("end"),("D4","Gb4","A4","D5","B4","A4"),.21,.15); [add(fx,pluck(3000+250*i,.3),a+.3+i*.6,.05) for i in range(3)]
a=C("end"); k=G("end","trocken"); pads(a,k,("A2","E3","G3","Db4"),.10,.2,.2,1700); [box(a+.1+i*.33,s,.14,3) for i,s in enumerate(("E5","A5","G5","E5"))]; pads(k,END-.05,("D3","A3","D4","Gb4","A4"),.17,.08,.9,2600); theme(k+.35,.22,.27); box(k+2.55,"D6",.2,4); shimmer(k+.95,.05,("D6","Gb6","A6","D7","Gb7")); steps(k+.05,k+.35,.17,.12)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.75; dr=mus/.05*1.05
