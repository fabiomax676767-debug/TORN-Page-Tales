# Runs inside audio.py. A chase: galloping low line, runners on ice, dogs, cracking ice; silence for the radio; a cold glassy theme for the lamp; a ticking vote at the end.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
TJ=S("gap")+3.15; TL=TJ+1.0; TR=E("ram")+.12; TST=S("stop"); TS2=TST+1.25; TOFF=S("opa")+.15; TON=E("opa")+.28; TSP=S("split")-.1; TV=G("vote","was")-.1; end=T["total"]
mu=pts([(0,1.0),(S("under")-.1,.45),(G("eyes","augen")-.05,0),(E("eyes")+.75,1.0),(TL,.85),(S("radio")-.1,.35),(S("papa"),.7),(TR,1.1),(S("where")-.2,.35),(S("what")-.1,0),(TSP,.55),(TV,.8),(end-.6,0)]); ht=pts([(0,1),(S("under"),.3),(G("eyes","augen"),0),(E("eyes")+.75,1),(S("radio"),.2),(S("papa"),.6),(TR,1),(S("where"),.2),(S("what")-.1,0),(TSP,.5),(TV,.9),(end-.6,0)])
def ks(a,b,fs,g=.10):  # broad strings
    pads(a,b,fs,g,.12,.5,1700)
# ---- the sled: runners, wind, paws
spd=env([(0,1),(S("see"),1),(S("what"),.72),(S("who"),.55),(TST,.55),(TS2,0),(end,0)]); air=env([(0,1),(TJ-.02,1),(TJ+.03,0),(TL-.02,0),(TL+.02,1),(end,1)]); q=nz(N)
fx+=(bp(q,900,3400)*(.6+.4*lfo(7.3)*lfo(3.1,1))*.020+lp(nz(N),240)*.045)*spd*air; fx+=wind*(.030+.022*spd)
x=0.0; i=0
while x<TS2-.1:
    v=float(np.interp(x,t[::4800],spd[::4800]))
    if not(TJ<x<TL):
        n=int(.05*SR); p=np.arange(n)/SR; add(fx,(lp(nz(n),900)*1.4+.5*np.sin(2*np.pi*120*p))*np.exp(-p*70),x,.055*(.6+.4*v)*(1 if i%4 in(0,1) else .6))
    x+=(.085,.10,.085,.135)[i%4]/max(.55,v); i+=1
def bark(at,g=.2,f=330):
    L=.17; n=int(L*SR); p=np.arange(n)/SR; k=p/L; F=f*np.interp(k,[0,.2,1],[.8,1.35,.7]); ph=np.cumsum(F)/SR; y=sum(np.sin(2*np.pi*ph*m)/m**.7 for m in range(1,9))*.4+bp(nz(n),500,3000)*.5; add(fx,bp(y,300,3200)*np.sin(np.pi*k)**.5*np.exp(-p*6),at,g)
def crack_(at,g=.5):  # a split running through thick ice: sharp snap and a falling metallic ring
    n=int(.9*SR); p=np.arange(n)/SR; add(fx,bp(nz(n),1500,9000)*np.exp(-p*60)*1.4+np.sin(2*np.pi*np.cumsum(260+2300*np.exp(-p*13))/SR)*np.exp(-p*7)*.35+lp(nz(n),300)*np.exp(-p*9)*1.6,at,g)
def chunk(at,g=.4): slap(at,g); add(fx,lp(nz(int(.4*SR)),700)*np.exp(-np.arange(int(.4*SR))/SR*12),at,g*.9)
def splash(at,g=.3,L=1.1): n=int(L*SR); p=np.arange(n)/SR; add(fx,(bp(nz(n),500,5200)*np.exp(-p*4.2)+lp(nz(n),380)*np.exp(-p*5)*1.2)*np.minimum(1,p*70),at,g)
def call(at,L=1.8,a=95,b=210,g=.30):  # the animal: a deep singing call
    n=int(L*SR); p=np.arange(n)/SR; k=p/L; F=np.interp(k,[0,.3,.65,1],[a,b,b*.82,a*.9])*(1+.012*np.sin(2*np.pi*5.2*p)); ph=np.cumsum(F)/SR; y=np.sin(2*np.pi*ph)+.55*np.sin(4*np.pi*ph)+.3*np.sin(6*np.pi*ph)+.15*np.sin(10*np.pi*ph); add(fx,fftconvolve(y*np.sin(np.pi*k)**.7,ir)[:n+int(.7*SR)]*.55+np.pad(y*np.sin(np.pi*k)**.7,(0,int(.7*SR)))[:n+int(.7*SR)]*.6,at,g)
def static(a,b,g=.03): n=int((b-a)*SR); add(fx,bp(nz(n),900,4200)*(.5+.5*np.repeat(r.random(n//1200+1),1200)[:n]),a,g)
def squelch(a,b): tone(a-.10,.05,(1400,),.06); static(a-.06,b+.10,.018); tone(b+.10,.06,(980,),.05)
# ---- hook: the ice goes behind us
crack_(0,.7); hit(.02,.9); thunder(.05,.40,2.4); [crack_(x_,g_) for x_,g_ in((.42,.35),(.86,.55),(1.12,.4),(1.45,.45),(1.85,.3))]; [chunk(x_,.35) for x_ in(.7,1.0,1.3,1.6)]; whoosh(.40,.5,.35); whoosh(1.60,.5,.35); [splash(x_,.22) for x_ in(.95,1.4)]
[bark(x_,.16,f_) for x_,f_ in((2.35,330),(3.05,280),(4.1,350),(4.3,300))]; ks(0,S("hold"),("E2","B2","E3","G3"),.14); ks(S("hold"),S("said"),("C2","G2","E3","G3"),.12); ks(S("said"),S("held"),("A2","E3","C4"),.09); ks(S("held"),S("under")-.2,("B2","Gb3","D4"),.09)
[crack_(x_,.22) for x_ in(3.4,4.9,6.4,7.4)]
# ---- the shadow
pads(S("under")-.3,G("eyes","augen")-.1,("E2","B2","F3"),.10,.5,.2,600); add(fx,sub(38,2.4),S("under")-.3,.5); call(S("under")+1.15,1.7,70,125,.16); riser(S("eyes")-.2,G("eyes","augen")-.05,.20)
z=G("eyes","augen")-.05; hit(z,.8); add(fx,sub(41,2.0),z,.7); pads(z,E("eyes")+.8,("E2","Bb2","E3","F3"),.12,.05,.3,1100); [box(z+.1+i*.16,s,.13,2.4) for i,s in enumerate(("E5","F5","Bb5"))]; call(E("eyes")+.35,1.3,80,150,.20)
# ---- the jump
ks(E("eyes")+.8,S("gap")+1.3,("A2","E3","C4"),.10); ks(S("gap")+1.3,TJ,("B2","Gb3","D4","A4"),.13); riser(TJ-1.5,TJ,.30); [bark(x_,.15,f_) for x_,f_ in((TJ-.75,340),(TJ-.4,300))]
whoosh(TJ-.05,1.1,.45,200,2200); gliss(TJ,.9,300,900,.05); splash(TJ+.35,.10); hit(TL,1.0); chunk(TL,.6); slide(TL+.05,.7,.2); ks(TL,S("radio")-.1,("E2","B2","G3","B3"),.13); [box(TL+.1+i*.11,s,.15,2) for i,s in enumerate(("E5","G5","B5"))]
# ---- the radio and the lamp
squelch(S("radio"),E("radio")); pads(S("radio")-.1,S("papa"),("C3","G3","D4"),.06,.3); k=S("papa"); pads(k,S("ram"),("C3","G3","E4","G4"),.12,.1,.3,2200); [box(k+.15+i*.17,s,.15,2.6) for i,s in enumerate(("G4","C5","E5","G5","E5","G5","C6"))]; [bark(k+1.6,.12,320)]
# ---- the animal breaks through
ks(S("ram"),TR,("E2","Bb2","E3"),.13); thunder(TR-.35,.35,1.0); hit(TR,1.25); crack_(TR,.95); thunder(TR,.75,3); splash(TR+.05,.55,1.8); [chunk(TR+x_,g_) for x_,g_ in((.35,.5),(.62,.4),(.8,.45),(1.05,.35),(1.3,.3),(1.55,.25))]; call(TR+.25,1.9,110,260,.42); whoosh(TR+.1,.9,.4); splash(TR+1.75,.35); [bark(TR+x_,.17,f_) for x_,f_ in((.9,340),(1.15,300),(1.5,350))]
ks(TR,S("push"),("E2","B2","F3","Bb3"),.15); ks(S("push"),S("steer"),("A2","E3","C4"),.10); ks(S("steer"),S("where")-.1,("F2","C3","A3"),.10); slide(S("steer")+.3,1.0,.16)
# ---- which lamp?
squelch(S("where"),E("where")); pads(S("where")-.1,S("see"),("C3","G3","E4"),.06,.2); pads(S("see"),S("what")-.15,("F2","C3","A3","E4"),.09,.2); [box(S("see")+.4+i*.4,s,.10,2.6) for i,s in enumerate(("C5","E5","G5","A5","G5"))]
squelch(S("what"),E("what")); tone(S("what")-.12,.02,(600,),.03); add(fx,sub(36,2.6),E("what")+.25,.7); static(E("what")+.2,S("out")-.1,.012); heart(E("what")+.3,S("who"),.35,.55,72); squelch(S("out"),E("out")); pads(E("what")+.2,S("who")+.2,("E2","B2","F3"),.07,.6,.8,600); hit(E("out")+.15,.5)
theme=("E5","B5","Bb5","G5","E5","F5"); [box(S("who")+.2+i*.52,s,.11,3.4) for i,s in enumerate(theme)]; pads(S("who"),S("opa"),("E2","B2","G3","Bb3"),.10,.5,.6,800)
pads(S("opa"),TOFF+1.9,("E2","Bb2","E3"),.09,.3,.6,700); heart(S("opa")+.4,TON-.5,.35,.7,84); click(TOFF,.35); gliss(TOFF,.5,500,140,.05); [box(S("opa")+.6+i*.55,s,.08,3.4) for i,s in enumerate(("G5","Gb5","E5"))]
# lamp suddenly close
z=TON; slap(z,.6); hit(z,1.1); add(fx,sub(44,2.4),z,.9); n=int(.9*SR); p=np.arange(n)/SR; add(fx,sum(np.sin(2*np.pi*f*(1+.02*p)*p) for f in(1244,1318,1396,1480))/4*np.exp(-p*4),z,.22); match(z+.05); pads(z,TST+.2,("E2","B2","F3","Bb3","E4"),.14,.02,.3,1800)
# stop
slide(TST+.1,1.2,.55); n=int(1.1*SR); p=np.arange(n)/SR; add(fx,bp(nz(n),1200,6500)*np.sin(np.pi*p/1.1)**.8*(.7+.3*np.sin(2*np.pi*31*p)),TST+.1,.18); [bark(TST+x_,.18,f_) for x_,f_ in((.5,330),(.85,290),(1.2,340))]
n=int(1.6*SR); p=np.arange(n)/SR; add(fx,lp(np.sign(np.sin(2*np.pi*np.cumsum(62+6*np.sin(2*np.pi*3*p))/SR))*(.6+.4*nz(n)*.3),420)*np.sin(np.pi*p/1.6)**.7,TS2+.05,.10)
# the friendly giant
z=TS2-.1; splash(z,.5,1.8); hit(z,.6); [chunk(z+x_,.25) for x_ in(.3,.55)]; call(z+.45,1.9,120,235,.34); pads(TS2,S("eat")-.05,("C3","G3","E4","B4"),.11,.4,.3,1700); [box(S("help")+.25+i*.26,s,.12,2.8) for i,s in enumerate(("E5","G5","B5","C6","B5"))]
z=S("eat")-.05; pads(z,TSP,("C2","Gb2","C3"),.11,.05,.2,900); call(z+.05,1.2,70,95,.34); pizz(E("eat")+.05,"C3",.2); pizz(E("eat")+.22,"Gb2",.2)
# the split, the vote
crack_(TSP,.9); hit(TSP,1.0); thunder(TSP,.55,3); [crack_(TSP+x_,g_) for x_,g_ in((.35,.4),(.7,.35),(1.1,.3),(1.6,.25))]; splash(TSP+.4,.25); ks(TSP,S("vote"),("E2","B2","E3","F3"),.13); riser(S("vote")-.4,TV,.25)
hit(TV,.8); [pop_ for pop_ in ()]
for d,s in((0,"E5"),(.22,"B4"),(.42,"G5"),(.95,"E5"),(1.5,"B5")): box(TV+d,s,.20,2.2); slap(TV+d,.22)
a=TV+.1; seq_=(("E2","B2","G3"),("C2","G2","E3"),("A2","E3","C4"),("B2","Gb3","D4")); L=(end-.4-a)/4
for i,n_ in enumerate(seq_): ks(a+i*L,a+(i+1)*L,n_,.11)
pattern(a+.3,end-.7,("E4","B4","G4","B4","E5","B4","G4","B4"),.19,.13); x=TV+1.0; i=0
while x<end-.6: tick(x,.30 if i%2 else .42); x+=.5; i+=1
heart(TV+.8,end-.7,.35,.75,96); [box(TV+1.9+i*1.45,s,.12,3.2) for i,s in enumerate(("Bb5","G5","E5","F5"))]; call(TV+3.0,1.8,110,190,.16); riser(end-2.2,end-.35,.34); hit(end-.35,1.0); [crack_(TV+x_,.16) for x_ in(2.4,4.6,6.2)]
fx*=.62; dr=mus/.05*1.05
