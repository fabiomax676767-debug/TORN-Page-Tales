# Runs inside audio.py. A town that is almost silent: cash bells, single music-box notes, a fire, and a birthday song that everybody sings together.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(C("fire"),.55),(C("window"),.8),(C("shout"),1.0),(C("first"),0)]); ht=pts([(0,0),(C("window"),.5),(C("shout"),.9),(C("first"),0)])
for a in T["cuts"]: flip(a,.035)
end=T["total"]
def cash(at,g=.10): click(at,g*2.2); [add(fx,pluck(f,.9),at+.05+d,g*.8) for d,f in((0,2349),(.07,3136))]
def clang(at,f=900,g=.2): n=int(.7*SR); q=np.arange(n)/SR; add(fx,sum(a*np.sin(2*np.pi*f*m*q+m)*np.exp(-q*d) for m,a,d in((1,.7,9),(1.47,.6,11),(2.09,.5,14),(2.83,.45,18),(3.9,.3,24)))+.6*bp(nz(n),1500,8000)*np.exp(-q*50),at,g)
def ting(at,g=.10,f=3200): add(fx,pluck(f,.5)+.6*pluck(f*1.51,.5),at,g)
def tune(at,ns,g=.15,L=2.8):
    for d,s in ns: box(at+d,s,g,L)
# pots
for i,(x,f) in enumerate(((.50,760),(.62,980),(.72,640),(.82,1150),(.92,870),(1.02,700),(1.12,900),(1.25,1020))): clang(x,f,.20 if i<5 else .09)
[cash(.60+i*.14,.09) for i in range(5)]; pads(1.3,C("prices"),("G3","D4","B4"),.035,.3)
k,z=G("prices","lachen")-.1,G("prices","und")-.1; q=G("prices","wort"); pads(C("prices"),k,("C3","G3","E4"),.045,.2); cash(q+.2,.13); pads(k,z,("F3","A3","C4"),.045,.2); [cash(k+.25+i*.36,.12) for i in range(3)]; [pizz(k+.1+i*.2,s,.12) for i,s in enumerate(("C5","E5","G5","E5","C5","E5"))]
q=G("prices","tausend")+.1; whoosh(q-.5,.5,.3,300,3000); slam(q,1.0); add(fx,sub(44,1.4),q,.6); [cash(q+.05+i*.06,.09) for i in range(6)]
k=G("sleep","der")-.12; pads(C("sleep"),k,("A2","E3","C4"),.05,.3,.4,900); [cash(C("sleep")+.15+i*.24,.075) for i in range(int((k-C("sleep"))/.24))]; drain(k+.05,.12); [pizz(k+.5+i*.32,s,.15) for i,s in enumerate(("E4","Eb4","D4","Db4"))]
k=G("rich","aber")-.12
for i in range(int((k-C("rich"))/.24)): (pizz if i%3 else box)(C("rich")+i*.24,(("C4","G4","E5"),("B3","G4","F5"))[(i//3)%2][i%3],.15)
[tone(C("rich")+.1+i*.36,.34,(hz(s),hz(s)*1.5),.035) for i,s in enumerate(("C5","E5","G5","C6","B5","G5"))]; [cash(C("rich")+.2+i*.36,.06) for i in range(6)]
pads(k,C("mama"),("D3","A3","F4"),.04,.4,.5,900); scratch(k+.15,C("mama")-.3,.016)
# the mother without a voice: the first notes of the song, always broken off
tune(C("mama")+.35,((0,"G4"),(.35,"G4"),(.6,"A4"),(1.1,"G4")),.11); pads(C("mama"),C("save"),("A2","E3","C4"),.045,.5,.5,800); tune(G("mama","ich")+.2,((0,"G4"),(.35,"G4"),(.6,"A4")),.09)
a,k,z=C("save"),G("save","für")-.1,G("save","zu")-.1; x=a+.25; i=0
while x<k-.1: ting(x,.11,2700+240*(i%4)); x+=.30-.012*i; i+=1
pads(a,k,("F3","A3","C4"),.05,.3); pads(k,z,("G3","B3","D4"),.06,.2); tune(k+.1,((0,"G4"),(.3,"G4"),(.55,"A4"),(1.0,"G4"),(1.45,"C5")),.13); pads(z,C("fire")-.05,("C3","G3","E4"),.07,.2); shimmer(z+.2,.035)
# fire
crackle(C("fire"),C("bill")-.1,.16); add(fx,lp(nz(int((C("bill")-C("fire"))*SR)),220)*1.2,C("fire"),.10); add(fx,sub(46,1.8),C("fire")+.05,.7); pads(C("fire"),C("window"),("D2","A2","F3","Ab3"),.10,.2,.3,700); [tone(G("fire","und")+.1+i*.55,.4,(180-20*i,),.03) for i in range(3)]
pads(C("window"),G("window","und")-.12,("Bb2","F3","Db4"),.09,.2,.3,900); q=G("window","mit"); [ting(q+.1+i*.17,.06,2900+200*i) for i in range(3)]; heart(C("window"),C("shout"),.3,.6,92); riser(G("window","und")-.1,C("shout")+.12,.34)
for i,x_ in enumerate((G("shout","feuer"),G("shout","wacht"),G("shout","auf"),G("shout","alle"),G("shout","raus"))): hit(x_-.02,.75); cash(x_+.10,.11); cash(x_+.17,.09)
pads(C("shout"),C("first"),("D3","A3","D4","F4"),.12,.05,.3,1700)
tone(C("first")+.02,1.6,(1320,),.012); pads(C("first")+.5,C("out"),("F3","C4","A4"),.07,.6,.5,1300); tune(C("first")+1.0,((0,"C5"),(.4,"A4"),(.8,"F4")),.12)
k=G("out","und")-.12; steps(C("out"),k,.09,.10); pads(C("out"),k,("G2","D3","B3"),.07,.1); [gliss(k+.35+i*.22,.12,1700,2300,.05) for i in range(3)]; [pizz(k+.1+i*.22,s,.14) for i,s in enumerate(("G4","B4","D5"))]
# the bill
slide(C("bill")+.25,.8,.20); pads(C("bill"),C("sum"),("A2","E3","C4"),.06,.2,.3,900); [tick(S("sum")+.25+i*.42,.22) for i in range(3)]; k=G("sum","das")-.1; pads(C("sum"),k,("F2","C3","Ab3"),.07,.1,.3,800); slam(G("sum","fünftausend"),.55); pads(k,C("empty"),("E2","B2","G3"),.08,.1,.4,800); [cash(G("sum","euro")+i*.09,.07) for i in range(5)]
pads(C("empty"),C("knock"),("A2","E3","C4"),.05,.4,.6,700); ting(C("empty")+.35,.10,2600); ting(C("empty")+.62,.05,2600); tune(G("empty","mein"),((0,"G4"),(.45,"G4")),.10)
q=G("knock","geklopft")+.05
for i in range(3): add(fx,knock(),q+i*.25,1.0)
cash(q+.12,.08); cash(q+.40,.08); k=G("knock","klopfen"); cash(k+.3,.13); cash(k+.42,.10); pads(k-.1,C("street"),("D3","G3","B3"),.045,.3); riser(k+.8,C("street")+.1,.10)
# the street
k=G("street","und")-.12; creak(C("street")+.05,.6,.05); pads(C("street"),k,("G2","D3","B3","D4"),.09,.3,.4,1500); pads(k,C("s1"),("G2","D3","B3","F4"),.09,.2,.3,1700); [ting(k+.35+i*.19,.055,2600+170*(i%5)) for i in range(8)]
a,b_,c_,d_=S("s1"),S("s2"),S("s3"),S("s4"); [cash(x_+.18,.05) for x_ in(a,b_,c_,d_)]
tune(0,((a+.06,"G4"),(b_+.05,"G4"),(b_+.45,"A4"),(b_+.85,"G4"),(c_+.05,"C5"),(d_+.04,"B4")),.17); pads(a,c_,("C3","G3","E4"),.07,.1,.2,1800); pads(c_,d_,("C3","E3","G3","C4"),.08,.05,.2,1800); pads(d_,C("each")+.1,("G2","D3","B3","G4"),.10,.05,.4,2000)
e=C("each")+.15; tune(e,((0,"G4"),(.32,"G4"),(.55,"A4"),(1.0,"G4"),(1.45,"D5"),(1.9,"C5")),.15); pads(e,G("each","aber")-.1,("G2","D3","B3","F4"),.09,.2,.3,2000); pads(G("each","aber")-.1,C("last"),("C3","G3","C4","E4"),.13,.1,.4,2300); hit(G("each","aber")-.1,.35)
l=C("last")+.05; tune(l,((0,"G4"),(.32,"G4"),(.55,"G5"),(1.0,"E5"),(1.45,"C5")),.15); pads(l,S("end")-.1,("F3","A3","C4"),.09,.2,.4,1800); ting(l+.55,.07,2900)
n_=S("end"); tune(n_,((.0,"B4"),(.42,"A4")),.12); cash(n_+.45,.06); q=E("end")+.35; tune(q,((0,"F5"),(.26,"F5"),(.48,"E5"),(.95,"C5"),(1.4,"D5"),(1.85,"C5")),.2,3.4); pads(n_+.1,q,("D3","A3","F4"),.08,.2,.3,1500); pads(q,q+.9,("C3","G3","E4"),.12,.1,.3,2300); pads(q+.9,q+1.8,("G2","D3","B3","F4"),.12,.1,.3,2300); pads(q+1.8,END+.1,("C3","G3","C4","E4","G4"),.17,.1,.8,2600); shimmer(q+1.9,.05)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.8; dr=mus/.05*1.05
