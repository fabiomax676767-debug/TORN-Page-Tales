# Runs inside audio.py. An old lift: motor hum, dings, sneaky pizzicato; under water, a giant purr, a sad little tune for the lift, a launch, a ticking vote.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
T13=E("f13")+.05; C13=E("shut")-.25; TT=S("touch")+.55; T27=E("f27")+.1; C27=E("pizza")+.15; TPW=S("duck")+.22; TUP=S("up")+.5; TSK=E("up")+.75; TRO=S("rope")-.1; TOP=E("last")+.15; TBT=S("two")-.1; TV=G("vote","welchen")-.1; end=T["total"]
mu=pts([(0,.9),(S("f13"),.6),(T13+.3,.9),(TT,1.0),(C13+.4,.75),(S("f27"),.6),(T27+.4,.9),(S("cat"),.6),(S("hungry"),.8),(TPW,1.1),(S("sorry"),.6),(S("who"),.4),(S("me"),.6),(S("forty"),.75),(S("up"),.7),(TUP,1.1),(TRO,.9),(S("last"),.7),(TOP+.5,.9),(TV,.9),(end-.6,0)]); ht=pts([(0,.8),(T13,.4),(TT,.9),(S("f27"),.3),(TPW,1),(S("sorry"),.2),(S("up"),.2),(TUP,1),(TRO,.8),(S("last"),.4),(TV,.9),(end-.6,0)])
def ks(a,b,fs,g=.10): pads(a,b,fs,g,.12,.5,1700)
def ding(at,g=.16): bell(at,g); tone(at,.5,(1318,1661),g*.35)
def splash(at,g=.3,L=1.1): n=int(L*SR); p=np.arange(n)/SR; add(fx,(bp(nz(n),500,5200)*np.exp(-p*4.2)+lp(nz(n),380)*np.exp(-p*5)*1.2)*np.minimum(1,p*70),at,g)
def door(at,g=.16): slide(at,.55,g); n=int(.55*SR); p=np.arange(n)/SR; add(fx,np.sin(2*np.pi*(95*p+30*p*p))*np.sin(np.pi*p/.55)**.6,at,g*.5); slap(at+.5,g*1.2)
# ---- the motor: louder and higher when it is faster
v=env([(0,5),(S("f13")-.5,5),(S("f13")+.1,0),(E("shut")+.4,0),(E("shut")+1,7),(S("f27")-.4,7),(S("f27")+.3,0),(C27+.8,0),(C27+1.5,2.6),(TUP,2.2),(TUP+1.6,26),(TRO,26),(TRO+1.6,9),(S("last"),6),(TOP,0),(end,0)]); ph=np.cumsum(46+v*5.5)/SR; sky=env([(0,0),(TSK-.1,0),(TSK+.4,1),(end,1)])
fx+=(np.sin(2*np.pi*ph)+.5*np.sin(4*np.pi*ph)+.25*np.sin(6.02*np.pi*ph))*np.minimum(1,v/5)*.030*(1-.6*sky)+lp(nz(N),300)*np.minimum(1,v/6)*.05+bp(nz(N),500,2600)*np.clip(v/26,0,1)*.035+wind*sky*.05
x=.2
while x<TSK:  # the joints of the rails
    q=float(np.interp(x,t[::4800],v[::4800]))
    if q>1: click(x,.07); x+=3/q/1.5
    else: x+=.1
# ---- hook
hit(.02,.8); ding(.42,.16); creak(.1,.7,.05); pattern(.1,S("f13"),("E3","G3","B3","G3","Bb3","G3","E3","D3"),.2,.17); ks(0,S("f13"),("E2","B2","G3"),.08); [box(.45+i*.2,s,.13,2) for i,s in enumerate(("E5","Bb5","B5"))]; pizz(E("five")+.05,"E3",.2); pizz(E("five")+.2,"Bb2",.2)
ding(S("f13")-.12); door(T13)
# ---- the sea
bubbles(T13+.1,C13+.4,.05,26); n=int((C13+.5-T13)*SR); add(fx,lp(nz(n),420)*np.sin(np.pi*np.arange(n)/n)**.4,T13,.07); pads(T13+.1,TT,("C3","G3","E4","B4"),.13,.3,.3,1400); shimmer(T13+.3,.06); [box(T13+.45+i*.28,s,.14,3) for i,s in enumerate(("E5","G5","B5","D6","B5","G5","E5"))]
sq(TT,.2); splash(TT+.02,.35,.8); add(fx,bp(nz(int((C13+.2-TT)*SR)),900,6000)*np.minimum(1,np.arange(int((C13+.2-TT)*SR))/SR*6),TT,.055); hit(TT,.7); pattern(TT+.2,C13+.4,("E3","F3","E3","Gb3"),.15,.18); ks(TT,C13+.4,("E2","Bb2","E3"),.10); door(C13,.2); hit(C13+.45,.5); splash(C13+.4,.2)
pizz(S("socks")-.1,"G3",.18); [pizz(E("socks")+.1+i*.14,s,.17) for i,s in enumerate(("E3","C3","G2"))]; sq(E("socks")+.45,.14); sq(E("socks")+.75,.14)
ding(S("f27")-.12); door(T27)
# ---- the giant room and the cat
pads(T27+.1,S("huge"),("F3","A3","C4","E4"),.11,.3,.3,2000); [box(T27+.3+i*.22,s,.13,2.6) for i,s in enumerate(("A4","C5","E5","A5","E5"))]; pads(S("huge"),S("cat")-.8,("D3","A3","F4"),.09,.2,.3,1500)
[(hit(S("cat")-.85+i*.33,.8),add(fx,sub(44,.8),S("cat")-.85+i*.33,.5)) for i in range(3)]; ks(S("cat")-.8,S("hungry"),("D2","A2","Eb3"),.12)
def purr(a,b,g): n=int((b-a)*SR); p=np.arange(n)/SR; add(fx,lp(nz(n),340)*(.25+.75*np.clip(np.sin(2*np.pi*23*p),0,1)**2)*(.6+.4*np.sin(2*np.pi*.8*p)),a,g)
purr(S("cat")-.2,TPW-.2,.22); n=int(1.3*SR); p=np.arange(n)/SR; k=p/1.3; f_=np.interp(k,[0,.25,.6,1],[190,330,290,160]); q=np.cumsum(f_)/SR; add(fx,sum(np.sin(2*np.pi*q*m)/m**.8 for m in range(1,8))*np.sin(np.pi*k)**.6,E("cat")+.03,.20)
riser(TPW-.8,TPW,.25); whoosh(TPW-.3,.6,.4,200,2400); hit(TPW+.12,1.1); slap(TPW+.13,.6); rip(TPW+.3,.3); ks(S("hungry"),TPW,("D2","Ab2","D3","F3"),.13); ks(TPW,S("pizza")-.2,("D2","A2","Eb3","Gb3"),.14); whoosh(TPW+.45,.6,.35); [scratch(TPW+x_,TPW+x_+.12,.08) for x_ in(.95,1.2,1.45)]; purr(TPW+1.0,C27+.3,.20)
[pizz(E("pizza")+.02+i*.13,s,.18) for i,s in enumerate(("D3","Db3","C3"))]; door(C27,.2); ding(S("sorry")-.1,.12)
# ---- the lift speaks: a small sad waltz
pattern(S("sorry"),S("who"),("G3","E3","C3","E3"),.26,.14); [pizz(E("who")+.1+i*.16,s,.17) for i,s in enumerate(("E3","G3","Bb3"))]; tone(S("me")-.1,.14,(880,),.07); tone(S("me")+.05,.2,(1175,),.07)
a=S("forty")-.15; L=(S("wish")-a)/4; [pads(a+i*L,a+(i+1)*L,n_,.11,.25,.4,1500) for i,n_ in enumerate((("A2","E3","C4"),("F2","C3","A3"),("C3","G3","E4"),("E2","B2","G3")))]; [box(a+i*L*4/11,s,.16,3) for i,s in enumerate(("E5","C5","A4","C5","A4","F4","G4","E5","C5","B4","G4"))]
pads(S("wish"),TUP,("F2","C3","A3","E4"),.10,.2,.3,1800); [box(S("up")-.1+i*.17,s,.16,2.6) for i,s in enumerate(("C5","E5","G5","C6"))]
# ---- up
riser(TUP-.5,TUP+.2,.3); hit(TUP+.2,1.1); thunder(TUP+.2,.4,2); whoosh(TUP+.2,1.6,.4,200,3200); slam(TSK,.5); hit(TSK,1.2); shimmer(TSK+.1,.09); [ks(TUP+.2+i*.62,TUP+.2+(i+1)*.62,n_,.16) for i,n_ in enumerate((("C3","G3","E4"),("D3","A3","Gb4"),("F3","C4","A4"),("G3","D4","B4"),("C3","G3","E4","C5"),("F3","C4","A4"))) if TUP+.2+(i+1)*.62<TRO+.2]; pattern(TUP+.3,TRO,("C5","E5","G5","C6","G5","E5"),.13,.14,box)
z=S("rope")+.35; creak(TRO-.1,.9,.12); slap(z,.6); hit(z,1.0); gliss(z,.6,900,200,.06); crackle(TRO,TOP,.10); ks(TRO,S("last"),("E2","Bb2","E3","F3"),.14); heart(TRO+.3,S("last"),.4,.7,104); z=E("last")+.05; slap(z,.6); hit(z,.9); creak(z,.8,.12)
pads(S("last"),TOP,("C3","G3","Eb4"),.10,.2,.2,1300); door(TOP,.16); shimmer(TOP+.3,.07); pads(TOP+.2,S("vote"),("F2","C3","A3","E4"),.13,.3,.3,2200); [box(TOP+.4+i*.24,s,.13,3) for i,s in enumerate(("A5","G5","E5","C5"))]; [(ding(TBT+i*.25,.15),pop_) for i,pop_ in enumerate((0,1))]; riser(S("vote")-.4,TV,.25)
hit(TV,.8); [pop_ for pop_ in ()]
for d,s in((0,"E5"),(.22,"B4"),(.42,"G5"),(.95,"E5"),(1.5,"B5")): box(TV+d,s,.20,2.2); slap(TV+d,.22)
a=TV+.1; seq_=(("E2","B2","G3"),("C2","G2","E3"),("A2","E3","C4"),("B2","Gb3","D4")); L=(end-.4-a)/4
for i,n_ in enumerate(seq_): ks(a+i*L,a+(i+1)*L,n_,.11)
pattern(a+.3,end-.7,("E4","B4","G4","B4","E5","B4","G4","B4"),.19,.13); x=TV+1.0; i=0
while x<end-.6: tick(x,.30 if i%2 else .42); x+=.5; i+=1
heart(TV+.8,end-.7,.35,.75,96); [box(TV+1.9+i*1.45,s,.12,3.2) for i,s in enumerate(("Bb5","G5","E5","F5"))]; riser(end-2.2,end-.35,.34); hit(end-.35,1.0); [creak(TV+x_,.7,.09) for x_ in(1.8,3.6,5.4)]
fx*=.62; dr=mus/.05*1.05
# "Ganz nach oben." falls together with the launch: music and effects step back for the line, the voice comes forward, the full punch starts right after it
lo=env([(0,1),(S("up")-.1,1),(S("up"),.34),(E("up")+.02,.34),(E("up")+.14,1),(end,1)]); fx*=lo; dr*=lo; mu=mu*lo; ht=ht*lo; CH*=env([(0,1),(S("up")-.05,1),(S("up"),1.3),(E("up"),1.3),(E("up")+.1,1),(end,1)])
