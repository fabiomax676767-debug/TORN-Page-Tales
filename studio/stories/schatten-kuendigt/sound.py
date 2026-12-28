# Runs inside audio.py. A sneaking double bass with finger snaps belongs to the shadow; a small waltz for the ballerina, trotting for the dachshund, drums in the deep for the shark. In the sister's room a music box plays the shadow's tune, slow and in major.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0)]); ht=pts([(0,0)])
for a in T["cuts"]: flip(a,.028)
end=T["total"]
def bass(at,s,g=.24,L=.55): n=int(L*SR); q=np.arange(n)/SR; f=hz(s); add(mus,(np.sin(2*np.pi*f*q+.9*np.exp(-q*30))+.45*np.sin(4*np.pi*f*q)+.2*np.sin(6*np.pi*f*q))*np.exp(-q*5.2)*np.minimum(1,q*260)+.25*bp(nz(n),500,2500)*np.exp(-q*90),at,g)
def snapf(at,g=.16): n=int(.07*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),1500,5200)*np.exp(-q*95)+.5*np.sin(2*np.pi*1750*q)*np.exp(-q*120),at,g)
def klar(at,s,L=.3,g=.06): n=int((L+.08)*SR); q=np.arange(n)/SR; f=hz(s)*(1+.008*np.sin(2*np.pi*5.2*q)); p=np.cumsum(f)/SR; x=np.sin(2*np.pi*p)+.45*np.sin(6*np.pi*p)+.2*np.sin(10*np.pi*p); add(mus,lp(x,2200)*np.minimum(1,q*40)*np.clip((L+.08-q)*14,0,1),at,g)
WALK=("A2","C3","D3","Eb3","E3","D3","C3","G2")
def sneak(a,b,st=.27,g=.24,ns=WALK,sn=.15):
    i=0
    while a<b-.08:
        bass(a,ns[i%len(ns)],g*(1 if i%2==0 else .8))
        if i%2 and sn: snapf(a,sn)
        a+=st; i+=1
LEAD=(("A4",.27),("C5",.27),("D5",.13),("Eb5",.27),("D5",.27),("C5",.27),("A4",.5))
def lead(at,g=.07,k=1.,b=1e9):
    for s,d in LEAD:
        if at<b-.1: klar(at,s,d*k*.85,g)
        at+=d*k
def pop(at,g=.35,f=700): n=int(.09*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*np.cumsum(f*(1+5*q))/SR)*np.exp(-q*40),at,g); click(at,g*.5)
def grummel(at,L,f=130,g=.06): n=int(L*SR); q=np.arange(n)/SR; p=np.cumsum(f*(1+.16*np.sin(2*np.pi*3.1*q)+.07*np.sin(2*np.pi*7.3*q)))/SR; add(fx,bp(np.sign(np.sin(2*np.pi*p)),220,900)*np.clip(np.sin(2*np.pi*5.2*q)+.4,0,1)*np.minimum(1,np.minimum(q,q[::-1])*14),at,g)
def ping(at,g=.05): tone(at,.07,(1320,1760),g); tone(at+.09,.1,(1760,2210),g)
def spring(at,g=.10): n=int(.45*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*np.cumsum(170*(1+.4*np.sin(2*np.pi*15*q)*np.exp(-q*5)))/SR)*np.exp(-q*7),at,g)
def windy(a,b,g=.05): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),160,620)*(.5+.5*np.sin(2*np.pi*.35*q+1))*np.minimum(1,np.minimum(q,q[::-1])*2),a,g)
# the shadow has had enough
k=G("hook","und")-.1; z=G("hook","koffer")-.15; sneak(.03,C("note"),.27,.26); grummel(.05,.85,140,.08); grummel(1.1,.8,155,.07); lead(.12,.05,1,k); hit(.03,.45); ping(1.75,.035); slap(k+.15,.35); add(fx,knock(),k+.18,.3); creak(k+.3,.35,.05); click(k+.75,.4); click(k+.9,.35); steps(z,C("note"),.35,.22); klar(z+.1,"E5",.2,.05); klar(z+.38,"G5",.35,.05)
# the letter
a=C("note"); k1=G("note","immer")-.1; k2=G("note","immer",1)-.1; k3=G("note","mir")-.1; slide(a+.05,.5,.16); bass(a+.1,"A2"); bass(a+.64,"E2"); snapf(a+.9,.12)
steps(k1,k2,.22,.24); bass(k1,"D3"); bass(k1+.4,"C3"); slap(k1+.3,.2); [tick(k2+i*.13,.12) for i in range(9) if k2+i*.13<k3]; bass(k2,"Bb2"); bass(k2+.4,"A2"); ping(k2+.25,.03); slam(k3+.06,.75); bass(k3+.06,"E2",.32,.9); klar(k3+.1,"Bb4",.5,.05); pads(k3,C("rule"),("E2","Bb2","E3"),.07,.03,.3,800)
# you turn into one yourself
a=C("rule"); z=G("rule","wird")+.12; pads(a,z,("A2","Eb3","C4"),.09,.2,.1,900); x=a+.3; i=0
while x<z-.1: tick(x,.24); [add(fx,knock(),x,.10)]; x+=(z-a-.5)/7
riser(z-1.0,z,.16); gliss(z-.35,.4,900,220,.09); pop(z,.6,420); slam(z,.7); whoosh(z-.25,.45,.2,400,2600,False); bass(z,"A1",.36,1.1); pads(z,C("janitor"),("A2","C3","Eb3"),.07,.03,.3,700); add(fx,knock(),z+.63,.25)
# the caretaker on the wall
a=C("janitor"); sneak(a,C("shop"),.24,.20,("C3","E3","G3","E3","F3","A3","G3","E3"),.10); x=a+.48
while x<C("shop"): slap(x,.32); add(fx,np.sin(2*np.pi*140*np.arange(int(.12*SR))/SR)*np.exp(-np.arange(int(.12*SR))/SR*28),x,.3); x+=.952
[tone(a+.9+d,.12,(2350,2380),.03) for d in(0,.2)]; cheer(a+.2,C("shop"),.02)
# the shop
a=C("shop"); bell(a+.12,.12); sneak(a,C("noreturn"),.27,.22,("D3","F3","A3","F3","G3","Bb3","A3","E3")); [box(a+.2+i*.27,s,.10,2) for i,s in enumerate(("D5","F5","A5","G5","F5","E5","D5")) if a+.2+i*.27<C("noreturn")]; steps(a+.1,a+1.1,.33,.18)
a=C("noreturn"); hit(a+.05,.5); bell(a+1.15,.10); bass(a+.05,"D2",.3,.8); bass(a+.6,"A1",.3,.8)
# ballerina: one two three
a=C("ballet"); b_=C("dog"); i=0; x=a
while x<b_-.1: bass(x,("C3","G2","F2","G2")[(i//3)%4],.2,.4) if i%3==0 else [pizz(x,s,.07) for s in ("E4","G4")]; x+=.235; i+=1
[box(a+.03+i*.235,s,.17,2.2) for i,s in enumerate(("G5","E5","G5","A5","F5","D5","G5","E6")) if a+.03+i*.235<b_]; whoosh(a+.2,.5,.10,500,2600); whoosh(a+1.1,.5,.10,500,2600); shimmer(a+.5,.03)
# dachshund
a=C("dog"); z=G("dog","dackel")-.1; x=a; i=0
while x<z: pizz(x,("C4","E4","G4","E4")[i%4],.16); click(x+.03,.14); x+=.135; i+=1
steps(a,z,.31,.2); spring(z,.16); bass(z+.05,"C2",.3,.7); klar(z+.35,"E4",.16,.05); klar(z+.55,"Eb4",.16,.05); klar(z+.75,"D4",.4,.05)
n_=int(.7*SR); q_=np.arange(n_)/SR; add(fx,bp(nz(n_),2200,5200)*np.minimum(1,np.minimum(q_,q_[::-1])*12),z+.3,.05)
# shark
a=C("shark"); z=G("shark","hai")-.1; k=G("shark","mehr")-.12; pads(a,z,("D2","Eb2","A2"),.12,.5,.1,600); x=a+.1; d=.42
while x<z: add(fx,sub(62,.4),x,.55); add(fx,knock(),x,.2); x+=d; d=max(.13,d*.8)
hit(z,1.0); riser(z-.6,z,.16); [slap(z+q,.5) for q in(.36,)]; click(z+.36,.7); gliss(z+.3,.35,500,1300,.09); pads(z,k,("D2","Ab2","D3","F3"),.13,.02,.2,900); windy(k,C("flat"),.05); [bass(k+.1+i*.5,s,.2) for i,s in enumerate(("A2","E2","A2"))]; creak(k+.4,.5,.05)
# the arm
a=C("flat"); pads(a,C("found"),("A2","C3","Eb3","Ab3"),.10,.2,.3,1000)
for i in range(6): slide(a+.2+i*.38,.22,.09)
klar(a+.3,"E5",.3,.045); klar(a+.8,"Eb5",.6,.045); heart(a+.2,C("found"),.25,.4,84)
# home: laughing behind the door
a=C("found"); k=G("found","zimmer")-.15; sneak(a,k,.40,.17,("A2","C3","D3","E3"),0); pads(a,k,("A2","E3"),.05,.3,.3,800); steps(a+.1,k-.2,.4,.2); creak(k,.7,.07)
def kichern(at,g=.05,f0=640):
    for j in range(5): n=int(.10*SR); q=np.arange(n)/SR; p=np.cumsum(f0*(1.12-.05*j)*(1+.12*np.sin(np.pi*q/.10)))/SR; add(fx,bp(np.sin(2*np.pi*p)+.5*np.sin(4*np.pi*p)+.3*bp(nz(n),1800,5000),500,4200)*np.sin(np.pi*q/.10),at+j*.135,g)
kichern(G("found","bei")+.1,.022); kichern(k+.25,.05)
TUNE=("A4","C5","D5","E5","D5","C5","A4","G4","C5","E5")
pads(k,C("tea"),("F2","C3","A3","E4"),.11,.2,.4,1700); [box(k+.2+i*.36,s,.13,3.4) for i,s in enumerate(TUNE[:9]) if k+.2+i*.36<C("tea")]
a=C("tea"); pads(a,C("name"),("C3","G3","E4"),.10,.2,.4,1700); [box(a+.05+i*.36,s,.14,3.2) for i,s in enumerate(("G5","E5","C5","D5","E5","G5","A5","G5","E5"))if a+i*.36<C("name")-.3]; kichern(a+.5,.04,600)
for x in(a+.98,): add(fx,pluck(2950,.5),x,.10); add(fx,pluck(3700,.4),x+.02,.06)
a=C("name"); hit(a+.02,.45); pads(a,C("time"),("A2","E3"),.09,.05,.4,700); heart(a,C("time")+.2,.45,.5,60)
a=C("time"); pads(a,C("worse"),("F2","C3","A3"),.10,.2,.4,1500); [box(a+.05+i*.42,s,.14,3.6) for i,s in enumerate(("A5","G5","E5","C5"))]
a=C("worse"); pads(a,C("sunset"),("D2","A2","F3","C4"),.12,.3,.5,1000); [box(a+.1+i*.55,s,.13,4) for i,s in enumerate(("F5","E5","D5"))]
# the sun goes
a=C("sunset"); k=G("sunset","ich")-.1; k2=G("sunset","da")-.1; pads(a,k,("Bb2","F3","D4"),.11,.2,.3,1200); x=a
while x<k2: tick(x,.20); x+=.5 if x<k else .25
for x in(k+.35,k+.8): drain(x-.25,.09,700,150,.45)
riser(k,k2,.10); heart(k,k2,.4,.7,110); pads(k,k2,("A2","Eb3","C4"),.12,.1,.2,900); pads(k2,C("ask"),("F2","C3","A3","E4"),.10,.3,.4,1400); add(fx,knock(),k2+.75,.35); click(k2+.75,.4)
a=C("ask"); pads(a,C("cup"),("G2","D3","B3"),.09,.2,.3,1200); box(a+.1,"D5",.12,4); box(a+.6,"G5",.12,4)
a=C("cup"); k=G("cup","und")-.1; z=G("cup","tasse")-.05; heart(a+.2,z,.35,.5,70); bass(a+.3,"A2",.15); bass(a+1.1,"E2",.15); pads(a,z,("A2","E3"),.07,.3,.4,700); slide(k+.15,.55,.12); add(fx,pluck(2500,.5),z+.33,.12); add(fx,knock(),z+.33,.2)
z+=.35; shimmer(z,.06); pads(z,G("end","aber")-.1,("F2","C3","A3","E4","G4"),.16,.08,.5,2300); [box(z+.1+i*.2,s,.17,3.4) for i,s in enumerate(("A4","C5","D5","E5","G5","A5","C6"))]; bubbles(z,z+.4,.05,8)
a=C("end"); k=G("end","aber")-.1; add(fx,pluck(2950,.5),a+.9,.10); kichern(a+.55,.045,600)
sneak(k,END-.35,.27,.24); ping(k+.6,.03); lead(k+.54,.055,1,END); z=G("end","holt")-.05; creak(z,.3,.05); add(fx,knock(),z+.35,.3); z2=T["en"][TG["end"]]+.7; whoosh(z2,.4,.12,500,2400); slap(z2+.35,.3); klar(z2+.05,"C6",.12,.05); add(fx,knock(),z2+1.1,.25); bass(z2+1.12,"A1",.3,.8); klar(z2+1.12,"E5",.16,.05); klar(z2+1.35,"A5",.4,.05)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("A5","C6","E6"))]; pads(END+.1,end,("A2","E3","C4","G4"),.07,.3)
fx*=.72; dr=mus/.05*1.05
