# Runs inside audio.py. Night: owl, crickets, a lullaby of seven notes that is heard every time somebody far away thinks of the girl. Thuds when people drop asleep.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(C("run"),.45),(C("pizza"),.55),(G("pizza","ausgegangen"),0),(G("pizza","pizza")+1.0,.6),(G("bed","saß")-.2,0)]); ht=pts([(0,0),(C("run"),.5),(G("pizza","ausgegangen"),0),(G("pizza","pizza")+1.0,.5),(G("bed","saß")-.2,0)])
for a in T["cuts"]: flip(a,.028)
end=T["total"]
LUL=("G4","C5","E5","D5","G5","E5","C5")
def lull(at,step=.34,g=.16,ns=LUL,o=0,L=3.6): [box(at+i*step,s[:-1]+str(int(s[-1])+o),g,L) for i,s in enumerate(ns)]
def crick(a,b,g=.018):
    n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*4300*q)*np.clip(np.sin(2*np.pi*23*q),0,1)*np.clip(np.sin(2*np.pi*1.1*q)*3,0,1)*np.minimum(1,np.minimum(q,q[::-1])*4),a,g)
def owl(at,g=.09):
    for d,L in((0,.2),(.32,.2),(.56,.6)): n=int(L*SR); q=np.arange(n)/SR; add(fx,(np.sin(2*np.pi*np.cumsum(392-30*q/L)/SR)+.25*np.sin(2*np.pi*np.cumsum(784-60*q/L)/SR))*np.sin(np.pi*q/L)**.7,at+d,g)
def plumps(at,g=.7): slam(at,g*.6); add(fx,sub(58,.7),at,g*.5)
def pop(at,g=.35,f=700): n=int(.09*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*np.cumsum(f*(1+5*q))/SR)*np.exp(-q*40),at,g); click(at,g*.5)
def yawn(at,g=.07): n=int(.8*SR); q=np.arange(n)/n; add(fx,lp(np.sign(np.sin(2*np.pi*np.cumsum(330-150*q)/SR)),900)*np.sin(np.pi*q)**1.2,at,g)
def snore(at,g=.10,L=1.0): n=int(L*SR); q=np.arange(n)/SR; add(fx,lp(np.sign(np.sin(2*np.pi*np.cumsum(52+16*np.sin(2*np.pi*.5*q))/SR))+.6*nz(n),700)*np.sin(np.pi*q/L)**1.5,at,g)
def ring(at,L=.8,g=.2): n=int(L*SR); q=np.arange(n)/SR; x=np.zeros(n); k=.0; h=(np.sin(2*np.pi*1870*q)+.7*np.sin(2*np.pi*2510*q)+.4*np.sin(2*np.pi*3920*q)); add(fx,h*(.35+.65*np.abs(np.sin(2*np.pi*13*q)))*np.minimum(1,np.minimum(q*50,(L-q)*8)),at,g/2)
def windy(a,b,g=.07): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),160,620)*(.5+.5*np.sin(2*np.pi*.35*q+1))*np.minimum(1,np.minimum(q,q[::-1])*2),a,g)
# everybody drops
k=G("hook","wenn")-.1; [pizz(.04+i*.17,s,.16) for i,s in enumerate(("E5","C5","G4","E4","C4","G3","E3")) if .04+i*.17<k]; pads(0,k,("C3","G3","E4"),.07,.05,.2,1300); slide(.42,.24,.06); slap(.66,.4); bubbles(.68,.95,.05,8); plumps(1.36,.8); gliss(1.0,.36,700,240,.07); yawn(1.5,.05)
z=G("hook","keiner")+.05; pads(k,z,("F3","A3","C4"),.07,.05,.1,1500); box(k+.1,"A4",.12,2); box(k+.3,"C5",.12,2); pop(z,.4); meow(z+.05,.10); z2=z+.42; gliss(z2,.34,700,240,.07); plumps(z2+.34,.8); pads(z2+.3,C("teacher"),("D3","Ab3","B3"),.07,.05,.3,900)
a=C("teacher"); z=G("teacher","klingelt")-.02; pattern(a,z,("C5",None,"G4","C5","E5",None,"D5","G4"),.17,.15); pads(a,z,("C3","E3","G3"),.05,.1,.2); ring(z,.85,.22); pop(z+.1,.3); pop(z+.16,.3,900); cheer(z+.05,C("mayor")+.2,.05); plumps(z+.44,.75)
a=C("mayor"); k=G("mayor","der",1)-.1; [tone(a+.05+i*.21,.17,(hz(s),hz(s)*1.5),.045) for i,s in enumerate(("G4","G4","C5","E5","D5","C5","E5","G5","E5","C5"))if a+.05+i*.21<k-.1]; pads(a,k,("C3","G3","E4"),.08,.05,.2,1500); pads(k,C("house"),("A2","Eb3","C4"),.08,.05,.3,800); [tick(k+.1+i*.5,.22) for i in range(4)]; yawn(k+.7,.07)
# the house on the hill
a=C("house"); k=G("house","manche")-.12; windy(a,C("awake"),.10); owl(a+.5); owl(k-1.2,.06); tower(a+.05,110,.16,4); pads(a,k,("A2","E3","C4","F4"),.10,.4,.4,900); [box(a+.4+i*.55,s,.11,4) for i,s in enumerate(("E5","C5","A4","F4","E4"))]; pads(k,C("awake"),("D2","A2","F3","Bb3"),.10,.2,.4,700); [snore(k+.2+i*1.0,.045) for i in range(3)]; creak(k+.8,.9,.05); km=G("house","seit")-.1; hit(km,.4); box(km+.1,"D5",.10,4); box(km+.6,"A4",.10,4)
# always awake: the lullaby comes in through the window
a=C("awake"); k=G("awake","irgendwer")-.12; crick(a,C("papa"),.018); pads(a,k,("F2","C3","A3"),.07,.3,.4,1000); [tick(a+.2+i*.5,.12) for i in range(5)]; pads(k,C("papa"),("C3","G3","E4","B4"),.09,.3,.5,1600); lull(k+.1,.29,.15); shimmer(k+.2,.025)
a=C("papa"); snore(a+.05,.17,.75); snore(a+.95,.17,.75); [pizz(a+.3+i*.4,s,.12) for i,s in enumerate(("C3","G2","C3"))]
a=C("mama"); k=G("mama","papa")-.12; pads(a,k,("A2","E3","C4"),.08,.3,.4,900); [box(a+.2+i*.5,s,.10,3.8) for i,s in enumerate(("C5","B4","A4","E4"))]; pads(k,C("photo"),("D2","A2","F3"),.08,.2,.4,650); hit(C("dont")+.05,.35)
# the photograph
a=C("photo"); k=G("photo","und")-.12; z=G("photo","gedacht")-.1; slide(a+.1,.5,.13); crick(a,C("light"),.014); pads(a+.6,k,("F2","C3","A3","E4"),.08,.4,.4,1300); lull(a+.95,.30,.09,LUL[:4]); pads(k,z,("G2","D3","B3"),.06,.2,.3,900); pop(z,.4,620); pads(z,C("light"),("C3","G3","E4","B4"),.10,.05,.4,1900); lull(z+.05,.16,.15,LUL[:5],0)
a=C("light"); z=G("light","licht")-.02; windy(a,C("run"),.08); pads(a,z,("A2","E3","B3"),.07,.2,.1,800); riser(z-.8,z,.10); hit(z,.6); click(z,.6); pads(z,C("run")+.1,("F2","C3","A3","E4","G4"),.15,.03,.4,2300); shimmer(z+.05,.07); [box(z+.1+i*.13,s,.17,3.4) for i,s in enumerate(("C5","E5","G5","C6"))]
# running, and pizza
a=C("run"); wb=G("run","sonst")-.1; pattern(a,C("pizza"),("A4","C5","E5","C5","F4","A4","C5","A4"),.115,.15); pads(a,wb,("A2","E3","C4"),.09,.05,.2,1500); pads(wb,C("pizza"),("D2","A2","F3","Ab3"),.10,.05,.2,1200); steps(a,C("pizza"),.19,.16); heart(wb,C("pizza"),.4,.6,130)
a=C("pizza"); z=G("pizza","ausgegangen")+.02; k=G("pizza","da")-.12; zp=G("pizza","pizza")+.1; pads(a,z,("D3","A3","C4"),.06,.05,.05,900); [click(z-.45+i*.13,.25) for i in range(3)]; drain(z,.16,900,110,.7); hit(z+.05,.7); [pizz(k+.05+i*.17,s,.18) for i,s in enumerate(("G3","B3","D4","F4","E4","C4"))]; pop(k+.05,.3,420); pop(zp+.95,.45,760); hit(zp+.95,.3); shimmer(zp+1.0,.05)
# the last bed
a=C("bed"); k=G("bed","saß")-.1; steps(a,k,.19,.16); pads(a,k,("F2","C3","Ab3"),.09,.05,.3,900); creak(k-.1,.8,.09); pads(k,C("sorry"),("A2","E3","C4","G4"),.09,.3,.4,1300); shimmer(k+.15,.025,("A5","C6","E6","G6")); [box(k+.3+i*.45,s,.11,3.6) for i,s in enumerate(("E5","C5","G4"))]
a=C("sorry"); pads(a,C("truth"),("F2","C3","A3","E4"),.09,.4,.5,1200); lull(a+.15,.46,.085,LUL,0,4)
a=C("truth"); k1=G("truth","papa")-.12; k2=G("truth","und")-.12; windy(a,k1,.05); steps(a,k1,.38,.10); pads(a,k1,("C3","G3","E4"),.08,.3,.3,1400); [box(a+.1+i*.3,s,.12,3) for i,s in enumerate(("E5","G5","C6","G5","E5"))]; zw=G("truth","wütend")+.05; pads(k1,zw,("D2","A2","F3"),.08,.1,.2,700); pop(zw,.5,520); hit(zw,.4); windy(k2,C("dream"),.06); zn=G("truth","nicht",0)+.1; pads(k2,C("dream"),("Bb2","F3","D4"),.09,.2,.5,900); gliss(zn,.5,620,220,.05); plumps(zn+.5,.45); box(zn+.7,"D5",.11,4); box(zn+1.05,"Bb4",.11,4)
# eight years of dreaming
a=C("dream"); pads(a,C("tonight"),("C3","G3","E4","B4","D5"),.14,.3,.6,2200); lull(a+.1,.30,.19); lull(a+.1+.15,.30,.05,LUL,1); shimmer(a+.4,.04)
a=C("tonight"); crick(a,C("end"),.014); pads(a,C("think"),("F2","C3","A3","E4"),.08,.3,.4,1300); [box(a+.2+i*.42,s,.11,3.4) for i,s in enumerate(("A4","C5","F5","E5","C5","A4"))]
a=C("think"); z=G("think","pizza")-.02; pads(a,z,("G2","D3","B3","F4"),.07,.2,.1,1300); [pizz(a+.2+i*.32,s,.12) for i,s in enumerate(("G3","B3","D4","F4","D4","B3"))if a+.2+i*.32<z]; pop(z,.5,420); [pizz(z+.05+i*.09,s,.13) for i,s in enumerate(("E4","C4","G3"))]
a=C("end"); zs=G("end","eingeschlafen")+.12; k=a+2.15; pads(a,k,("C3","G3","E4"),.09,.2,.4,1400); lull(a+.15,.27,.14); snore(zs+.5,.03,.9); crick(a,END,.014); pads(k,END-.05,("F2","C3","A3","E4","G4"),.16,.2,.9,2300); [(box(k+.25+i*.13,s,.14,3.4),click(k+.25+i*.13,.12)) for i,s in enumerate(("C5","E5","G5","A5","C6","E5","G5","C6","E6","G5","C6","E6","G6","C6"))]; shimmer(k+.3,.05); pads(k+1.3,END-.05,("C3","G3","E4","C5"),.10,.3,.9,2400)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.72; dr=mus/.05*1.05
