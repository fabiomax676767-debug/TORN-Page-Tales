# Runs inside audio.py. Bright plucks in the colourful town, a storm for the flood, a build-up at the gate. mus goes into dr, so it ducks under the voices.
G=lambda tag,word,n=0:wt(tag,word,n)
mu=pts([(0,0),(C("dam"),.45),(C("roof"),.5),(C("n1"),.35),(C("boat"),.55),(C("a3"),0),(C("step"),.75),(C("shout"),0)]); ht=pts([(0,0),(C("dam"),.5),(C("a3"),0),(C("step"),.7),(C("shout"),0)])
mus=np.zeros(N); NT={n:i for i,n in enumerate(("C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B"))}
hz=lambda s:440*2**((NT[s[:-1]]+12*(int(s[-1])+1)-69)/12)
def pads(a,b,notes,g=.05,at=.4,re=.6,bright=1500):
    n=int((b-a+re)*SR); q=np.arange(n)/SR; x=np.zeros(n)
    for k,s in enumerate(notes):
        f=hz(s)
        for d in(.9975,1,1.003): x+=np.sin(2*np.pi*f*d*q+k*d*9)+.35*np.sin(4*np.pi*f*d*q+k)+.16*np.sin(6*np.pi*f*d*q)
    add(mus,lp(x,bright)*np.minimum(1,q/at)*np.clip((b-a+re-q)/re,0,1)*(1+.06*np.sin(2*np.pi*4.6*q)),a,g/len(notes))
def box(at,s,g=.15,L=2.6): add(mus,pluck(hz(s),L)+.12*pluck(hz(s)*2,L),at,g)
def pizz(at,s,g=.16): n=int(.5*SR); q=np.arange(n)/SR; f=hz(s); add(mus,(np.sin(2*np.pi*f*q)+.5*np.sin(4*np.pi*f*q)+.22*np.sin(6*np.pi*f*q))*np.exp(-q*11)*np.minimum(1,q*500),at,g)
def pattern(a,b,notes,step=.21,g=.15,f=pizz):
    i=0
    while a<b-.05:
        s=notes[i%len(notes)]
        if s: f(a,s,g*(1 if i%4==0 else .72))
        a+=step; i+=1
def bell(at,g=.10):
    for d,f in((0,2093),(.09,2637),(.21,2093)): add(fx,pluck(f,1.6),at+d,g)
def shimmer(at,g=.05,ns=("C6","E6","G6","C7","E7","G7")):
    for i,s in enumerate(ns): add(fx,pluck(hz(s),2.0),at+i*.055,g*(1-.07*i))
def drain(at,g=.12,top=1250,low=170,L=.6):  # a colour runs out: a falling whistle, bubbles, a small stone knock
    n=int(L*SR); q=np.arange(n)/SR; f=low+(top-low)*(1-q/L)**1.7; add(fx,np.sin(2*np.pi*np.cumsum(f*(1+.03*np.sin(2*np.pi*15*q)))/SR)*np.minimum(1,q*60)*(1-q/L)**.5,at,g)
    for i in range(7): m=int(.05*SR); p=np.arange(m)/SR; add(fx,np.sin(2*np.pi*(700+260*i)*(1+3*p)*p)*np.exp(-p*70),at+.05+i*.055,g*.7)
    m=int(.16*SR); p=np.arange(m)/SR; add(fx,(np.sin(2*np.pi*160*p)*np.exp(-p*30)+.5*bp(nz(m),900,3200)*np.exp(-p*60)),at+L*.95,g*1.9)
def step(at,g=.10): n=int(.12*SR); q=np.arange(n)/SR; add(fx,lp(nz(n),1100)*1.5*np.exp(-q*30)*np.minimum(1,q*200),at,g)
def steps(a,b,d=.23,g=.10):
    i=0
    while a<b: step(a,g*(1 if i%2 else .8)); a+=d; i+=1
def thunder(at,g=.5,L=3.2): n=int(L*SR); q=np.arange(n)/SR; add(fx,(lp(nz(n),160)*3.2*np.exp(-q*1.2)+bp(nz(n),200,1500)*np.exp(-q*9)*.8)*np.minimum(1,q*60)*(1+.5*np.sin(2*np.pi*5.3*q+np.sin(9*q))),at,g)
def creak(at,L=.8,g=.05): n=int(L*SR); q=np.arange(n)/SR; add(fx,bp(np.sign(np.sin(2*np.pi*np.cumsum(58+34*np.sin(2*np.pi*1.3*q))/SR)),400,2600)*np.sin(np.pi*q/L)**.6,at,g)
def slam(at,g=1): hit(at,.9*g); slap(at,.6*g); add(fx,knock(),at+.02,.5*g)
def cheer(a,b,g=.05):
    n=int((b-a)*SR); q=np.arange(n)/SR; x=np.zeros(n)
    for k in range(14):
        f=r.uniform(210,520); v=np.cumsum(f*(1+.10*np.sin(2*np.pi*r.uniform(.5,1.6)*q+k)+.012*np.sin(2*np.pi*r.uniform(5,7)*q)))/SR; y=np.sign(np.sin(2*np.pi*v))*.5+np.sin(2*np.pi*v); x+=(bp(y,650,1250)+.6*bp(y,2200,3000))*(.5+.5*np.sin(2*np.pi*r.uniform(.4,1.1)*q+k*2))
    add(fx,(x/14+.35*bp(nz(n),900,4200)*.4)*np.minimum(1,q/.35)*np.clip((b-a-q)/1.2,0,1),a,g)
for a in T["cuts"]: flip(a,.045)
end=T["total"]
# the colourful town: quick plucks in G
bell(.02,.07); a,b=0,C("rules"); pattern(a,b,("G4","D5","B4","D5","G4","E5","C5","E5"),.2,.17); pads(a,b,("G2","D3","B3"),.05,.08)
drain(.12,.10); drain(G("hook","lüge")-.05,.16); drain(G("hook","farbe")-.05,.10,900)
a,b=C("rules"),C("gate"); k=G("rules","große")-.1; pattern(a,k,("A4","E5","C5","E5"),.2,.15); pads(a,k,("A2","E3","C4"),.045); pattern(k,b,("D4","A4","Gb4","A4"),.2,.15); pads(k,b,("D3","A3","C4"),.045); drain(G("rules","schuhe"),.13); drain(G("rules","haare"),.17,1500)
# the gate
z=G("gate","für")-.05; pads(C("gate"),z,("E2","B2","G3"),.08,.2,.2,900); pads(z,C("papa"),("E2","B2"),.06,.02,.4,500); steps(C("gate")+.1,z-.1,.45,.13); creak(z-.75,.7,.045); slam(z+.03,1); [box(C("gate")+.3+i*.75,s,.10) for i,s in enumerate(("E5","D5","B4","G4"))]
# dad
a,b=C("papa"),C("dam"); q=G("papa","er")-.1; pattern(a,q,("G4","B4","D5","G5","E5","D5","B4","D5"),.2,.17); pads(a,q,("G2","D3","B3","E4"),.05); pattern(q,b-.35,("C5","E5","G5","E5"),.2,.13); pads(q,b-.1,("C3","G3","E4"),.05,.2,.1); cheer(a,q,.02)
# the storm
R_=env([(0,0),(C("dam")-.05,0),(C("dam")+.05,1),(C("morning")-.1,1),(C("morning")+.1,0),(end,0)]); fx+=rain*R_*.075; fx+=wind*R_*.16; fx+=sea*env([(0,0),(C("roof")-.1,0),(C("roof")+.2,.5),(C("morning")-.1,.6),(C("morning")+.3,.16),(C("law")-.1,.14),(C("law"),0),(end,0)])*.7
k=G("dam","damm")-.1; thunder(C("dam")+.1,.45); pads(C("dam"),k,("D2","A2","F3"),.09,.05,.1,600); [slap(C("dam")+.15+i*.22,.32) for i in range(5)]; riser(C("dam")+.2,k,.2); slam(k,1.2); add(fx,sub(38,2.6),k,.7)
n=int(2.6*SR); p=np.arange(n)/SR; add(fx,(lp(nz(n),900)*1.6+bp(nz(n),900,5000)*.7)*np.minimum(1,p*8)*np.exp(-p*1.05),k,.38)
thunder(C("roof")+.15,.35); thunder(G("roof","dach"),.22); pads(C("roof"),C("q1"),("D2","A2","F3","A3"),.08,.2,.5,900); heart(C("roof")+1.5,C("a1"),.18,.35,84)
pads(C("q1"),C("n1"),("Bb2","F3","D4"),.055,.3); g1=G("n1","grau")-.3; pads(C("n1"),C("q2"),("A2","E3","Db4"),.06,.05); drain(g1,.15,1000); heart(C("n1"),C("n2"),.25,.4,92)
pads(C("q2"),C("n2"),("Bb2","F3","D4","A4"),.055,.3); thunder(S("a2")-.15,.3); g2=G("n2","jacke")+.05; pads(C("n2"),G("n2","meine")-.1,("G2","D3","Bb3"),.065,.05); drain(g2,.17,900,120,.8); pads(G("n2","meine")-.1,C("boat"),("A2","E3","G3"),.055); [box(G("n2","meine")+i*.55,s,.11) for i,s in enumerate(("A4","G4","E4","Db4"))]; hit(G("n2","ich")-.05,.5)
pads(C("boat"),C("a3"),("F2","C3","A3","C4"),.07,.2); bell(C("boat")+.2,.05); [box(G("boat","mit")+i*.3,s,.12) for i,s in enumerate(("C5","A4","F4"))]
# the last lie: everything thins out
theme=lambda at,g=.2,d=.45: [box(at+i*d,s,g,3.4) for i,s in enumerate(("G5","E5","B4","D5"))]
pads(C("a3"),C("n3"),("G2","D3","B3"),.055,.4); theme(C("a3")+.15,.13,.5); g3=G("n3","letzte")-.05; pads(C("n3"),g3+.3,("E2","B2","G3"),.06,.2); drain(g3,.15,800,90,1.3); pads(g3+.3,C("morning")-.1,("C2","G2","E3"),.075,.1,.3,700); add(fx,sub(40,2.6),G("n3","verschwunden")+.45,.55); thunder(G("n3","verschwunden")+.55,.42); [box(g3+.7+i*.5,s,.12,3) for i,s in enumerate(("E5","D5","B4","G4"))]
# morning
k,z=G("morning","er")-.1,G("morning","aber")-.08; pads(C("morning"),k,("C3","G3","D4"),.05,.8); [box(C("morning")+.3+i*.7,s,.09) for i,s in enumerate(("G4","D5","E5"))]; pads(k,z,("G2","D3","B3","D4"),.075,.1); shimmer(k+.05,.035,("G5","B5","D6","G6")); pads(z,C("law"),("E2","B2","G3"),.07,.1); add(fx,sub(44,1.8),G("morning","komplett"),.3)
pads(C("law"),C("step"),("E2","B2","E3"),.09,.03,.2,600); hit(S("law")-.05,.6); slap(G("law","muss"),.35)
steps(C("step")+.1,G("step","gestellt")-.3,.2,.16); pads(C("step"),C("shout")-.05,("C3","G3","D4"),.07,.3,.1); riser(C("step")+1.0,S("shout")-.02,.22); hit(G("step","gestellt")-.3,.5)
hit(S("shout")+.02,.8); add(fx,sub(46,1.6),S("shout"),.4)
# one after the other: every lost colour lands on a higher note
k0,g,h,k3=G("wave","haare")-.05,G("wave","grau",1)-.1,G("wave","lehrerin")+.15,G("wave","dann",2)-.08; k1,k2=G("wave","dann")-.08,G("wave","dann",1)-.08
pads(C("wave"),k1,("C3","G3","E4"),.06,.1); pads(k1,k2,("D3","A3","Gb4"),.06,.1); pads(k2,k3,("E3","B3","G4"),.065,.1); pads(k3,C("mayor"),("C3","G3","E4","G4"),.09,.1); pattern(k1,k2,("D4","A4","D5","A4"),.2,.13); pattern(k2,k3,("E4","B4","E5","B4"),.2,.15); pattern(k3,C("mayor"),("G4","C5","E5","G5"),.13,.17)
for x_,s,d in((k0,"C5",.13),(g,"D5",.14),(h,"E5",.14)): drain(x_,d); box(x_+.35,s,.2)
for i,s in enumerate(("G5","A5","B5","C6","D6","E6")): drain(k3+.15+i*.14,.075,1300+80*i,220,.45); box(k3+.4+i*.14,s,.13)
# the mayor
k=G("mayor","und",1)-.15; pads(C("mayor"),k,("A2","E3"),.05,.1,.2,800); heart(C("mayor")+.2,k,.25,.45,88); creak(k+.2,1.0,.05); slam(k+1.15,.9)
z=E("lie")-.55; pads(C("lie"),z,("D3","A3"),.035,.3,.1,700); drain(z-.2,.16,1500,150,.7); drain(z+.1,.10,1000,120,.5); bell(z+.5,.06)
# the grey town, never so beautiful
a=C("end"); n4=("G2","D3","G3","B3","D4","G4"); z=G("end","und")-.15; pads(a,z,n4,.12,.12,.3,2200); pads(z,G("end","schön"),("C3","G3","C4","E4","G4"),.12,.1,.3,2300); pads(G("end","schön"),END-.1,n4,.15,.1,.9,2500)
pattern(a,END-.5,("G4","B4","D5","G5","B5","G5","D5","B4"),.2,.15); theme(a+.05,.22,.4); [box(G("end","schön")+.05+i*.3,s,.2,3.4) for i,s in enumerate(("G5","B5","D6","G6"))]; shimmer(G("end","schön")+.1,.05); cheer(a-.1,END,.05); add(fx,sub(49,1.6),a,.35)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","B5","D6"))]; pads(END+.1,end,("G3","B3","D4"),.07,.3)
dr=mus/.05*1.05
