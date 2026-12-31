# Runs inside audio.py. Part 2: chase under northern lights, the lamp theme from part 1 behind us, the animal's song on the water, the radio, the vote.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
TDV=S("dive")-.15; TW=S("chase")-.15; TR=E("faster")+.75; TMO=S("more")-.15; TST=S("stop"); TS2=TST+1.3; TBK=TS2+.45; TCV=S("cave")-.55; TV=G("vote","was")-.1; end=T["total"]
mu=pts([(0,.95),(S("dont")-.15,.75),(S("dont"),.2),(TW-.05,.12),(TW+.05,.95),(TR,1.1),(S("saved"),.8),(S("edge"),.95),(TS2,.7),(S("drift"),.5),(S("push"),.4),(S("stay"),.6),(S("thanks"),.65),(S("radio")-.1,.35),(S("where"),.5),(S("lamp"),.3),(E("lamp")+.1,.05),(S("none"),.5),(S("dad"),.35),(E("dad")+.2,.15),(S("there"),.7),(TV,.8),(end-.6,0)]); ht=pts([(0,1),(S("dont")-.1,.6),(S("dont"),0),(TW-.05,0),(TW+.05,1),(S("edge"),1),(TS2,.4),(S("push"),.2),(S("radio"),0),(S("there")-.1,0),(S("there"),.6),(TV,.9),(end-.6,0)])
def ks(a,b,fs,g=.10):  # broad strings
    pads(a,b,fs,g,.12,.5,1700)
# ---- the sled: runners, wind, paws; water under the floe afterwards
spd=env([(0,.3),(1.9,1),(TST,1),(TS2,0),(end,0)]); q=nz(N); sea_=env([(0,0),(TBK,0),(TBK+.6,1),(end,1)])
fx+=(bp(q,900,3400)*(.6+.4*lfo(7.3)*lfo(3.1,1))*.020+lp(nz(N),240)*.045)*spd; fx+=wind*(.030+.022*spd); fx+=lp(nz(N),520)*(.35+.65*lfo(.32)**2)*sea_*.055
x=0.0; i=0
while x<TS2-.1:
    v=float(np.interp(x,t[::4800],spd[::4800])); n=int(.05*SR); p=np.arange(n)/SR; add(fx,(lp(nz(n),900)*1.4+.5*np.sin(2*np.pi*120*p))*np.exp(-p*70),x,.055*(.6+.4*v)*(1 if i%4 in(0,1) else .6))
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
# ---- hook: the crack opens, the animal turns and dives
crack_(0,.75); hit(.02,.9); thunder(.05,.4,2.2); [crack_(x_,g_) for x_,g_ in((.45,.35),(.95,.45),(1.5,.3),(2.1,.25))]; call(.5,1.3,110,220,.18); [bark(x_,.15,f_) for x_,f_ in((1.72,330),(2.9,290),(4.95,340))]
ks(0,S("hold"),("E2","B2","E3","G3"),.14); ks(S("hold"),TDV,("C2","G2","E3","G3"),.12); ks(TDV,S("lead"),("A2","E3","C4"),.11); splash(TDV+.4,.5,1.6); call(TDV+.1,1.3,180,90,.26)
ks(S("lead"),S("way"),("F2","C3","A3"),.11); ks(S("way"),S("dont")-.15,("C3","G3","E4"),.12); [box(S("way")+.05+i*.16,s,.13,2.4) for i,s in enumerate(("G4","C5","E5","G5"))]; call(S("lead")+1.3,1.2,120,200,.12)
# ---- do not turn round
theme=("E5","B5","Bb5","G5","E5","F5"); [box(S("dont")+i*.46,s,.12,3.2) for i,s in enumerate(theme)]; pads(S("dont")-.1,TW,("E2","B2","F3","Bb3"),.10,.3,.1,800); heart(S("dont")+.2,TW-.1,.35,.7,92); add(fx,sub(37,2.4),S("dont"),.6); riser(TW-.6,TW,.25)
whoosh(TW,.5,.4); hit(TW+.4,.9); ks(TW,S("faster"),("E2","Bb2","E3","F3"),.14); ks(S("faster"),TR,("F2","B2","F3","Ab3"),.15); [box(TW+.6+i*.34,s,.13,2.6) for i,s in enumerate(theme+theme[:3])]; [bark(x_,.14,f_) for x_,f_ in((S("faster")+.5,330),(E("faster")+.1,350))]; riser(TR-1.3,TR,.32)
# ---- the animal bursts through the ice
hit(TR,1.3); crack_(TR,.95); thunder(TR,.8,3); splash(TR+.04,.6,1.9); call(TR+.12,1.9,110,270,.44); [chunk(TR+x_,g_) for x_,g_ in((.35,.5),(.6,.4),(.85,.45),(1.1,.35),(1.4,.3))]; gliss(TR+.1,1.3,900,240,.05); whoosh(TR+.1,1.2,.35,200,2000); slap(TR+1.75,.3); whoosh(TR+1.9,.45,.3)
ks(TR,TR+2.1,("E2","B2","E3","B3"),.15); ks(TR+2.1,TMO,("C2","G2","E3","G3"),.13); [box(S("saved")+.05+i*.13,s,.14,2) for i,s in enumerate(("G5","C6","E6"))]
# ---- lamps everywhere
[(match(TMO+.15+i*.13),box(TMO+.15+i*.13,s,.12,2.8)) for i,s in enumerate(("E5","F5","Gb5","G5","Ab5","A5","Bb5"))]; z=S("all"); [(match(z+.05+i*.13),box(z+.05+i*.13,s,.11,2.8)) for i,s in enumerate(("B5","Bb5","A5","Ab5","G5"))]; ks(TMO,S("all"),("E2","Bb2","E3"),.13); ks(S("all"),S("edge"),("F2","B2","F3"),.13); ks(S("edge"),TST,("Gb2","C3","Gb3","A3"),.14); riser(TST-1.2,TST,.25); [bark(S("edge")+x_,.14,f_) for x_,f_ in((.9,340),(1.7,300))]
slide(TST+.1,1.25,.55); n=int(1.1*SR); p=np.arange(n)/SR; add(fx,bp(nz(n),1200,6500)*np.sin(np.pi*p/1.1)**.8*(.7+.3*np.sin(2*np.pi*31*p)),TST+.1,.18); [bark(TST+x_,.18,f_) for x_,f_ in((.6,330),(.95,290),(1.3,340))]
# ---- the floe breaks off
[crack_(TS2+x_,g_) for x_,g_ in((.05,.3),(.22,.4),(.36,.5))]; crack_(TBK,.95); hit(TBK,1.1); thunder(TBK,.55,2.6); splash(TBK+.1,.5,1.6); [chunk(TBK+x_,.3) for x_ in(.4,.7,1.05)]; ks(TBK,S("push")-.2,("A2","E3","C4"),.11); splash(S("push")-.4,.3)
pads(S("push")-.2,S("stay"),("F2","C3","A3","E4"),.11,.3,.3,1500); call(S("push")+.95,1.2,110,190,.20)
pads(S("stay"),S("thanks"),("A2","E3","B3","C4"),.11,.3,.4,1200); [box(S("stay")+.3+i*.55,s,.08,3.2) for i,s in enumerate(theme)]
z=S("thanks"); pads(z,S("radio")-.1,("C3","G3","E4","B4"),.13,.2,.4,2200); [box(z+.1+i*.24,s,.15,3) for i,s in enumerate(("E5","G5","B5","C6","B5","G5","E5"))]; call(E("thanks")+.15,1.7,130,250,.34)
# ---- the radio
squelch(S("radio"),E("radio")); pads(S("radio")-.1,S("lamp"),("C3","G3","D4","E4"),.08,.3); [box(S("where")+.1+i*.15,s,.12,2.2) for i,s in enumerate(("G4","C5","E5"))]
squelch(S("lamp"),E("lamp")); z=E("lamp")+.12; add(fx,sub(37,2.6),z,.9); hit(z,.6); [box(z+.15+i*.28,s,.13,3.4) for i,s in enumerate(("E5","B5","Bb5"))]; heart(z+.1,S("none")+.1,.4,.6,86)
pads(S("none"),S("dad"),("E2","B2","F3","Bb3"),.12,.05,.3,1300); static(E("none")+.1,E("dad")+1.0,.026); tone(E("dad")+.95,.18,(420,),.06); pads(S("dad"),S("there")-.2,("E2","B2","G3"),.08,.2,.4,700); heart(E("dad")+.1,S("there"),.4,.75,100)
z=S("there"); hit(z,.7); ks(z,TCV,("E2","B2","F3","G3"),.12); [box(z+.6+i*.3,s,.12,2.8) for i,s in enumerate(theme[:4])]; splash(TCV+.1,.4,1.5); call(TCV+.35,1.6,120,230,.30); ks(TCV,S("vote"),("C2","G2","E3","B3"),.12); riser(S("vote")-.4,TV,.25)
hit(TV,.8); [pop_ for pop_ in ()]
for d,s in((0,"E5"),(.22,"B4"),(.42,"G5"),(.95,"E5"),(1.5,"B5")): box(TV+d,s,.20,2.2); slap(TV+d,.22)
a=TV+.1; seq_=(("E2","B2","G3"),("C2","G2","E3"),("A2","E3","C4"),("B2","Gb3","D4")); L=(end-.4-a)/4
for i,n_ in enumerate(seq_): ks(a+i*L,a+(i+1)*L,n_,.11)
pattern(a+.3,end-.7,("E4","B4","G4","B4","E5","B4","G4","B4"),.19,.13); x=TV+1.0; i=0
while x<end-.6: tick(x,.30 if i%2 else .42); x+=.5; i+=1
heart(TV+.8,end-.7,.35,.75,96); [box(TV+1.9+i*1.45,s,.12,3.2) for i,s in enumerate(("Bb5","G5","E5","F5"))]; call(TV+3.0,1.8,110,190,.16); riser(end-2.2,end-.35,.34); hit(end-.35,1.0); [crack_(TV+x_,.16) for x_ in(2.4,4.6,6.2)]
fx*=.62; dr=mus/.05*1.05
