# Runs inside audio.py. A warm music box instead of a horror pulse. mus goes into dr, so it ducks under the voices.
mu=pts([(0,0),(C("shop"),.55),(E("shop")+.05,0),(C("home"),.4),(C("home")+1.4,0)]); ht=pts([(0,0),(C("shop"),.6),(E("shop"),0)])
tm=lambda x:float(np.interp(x,[0, 3.67, 8.47, 13.46, 15.65, 17.87, 23.43, 29.7, 31.12, 34.85, 38.2, 39.78, 42.26, 48.67, 51.21, 55.78, 62.01, 64.79, 69.28, 73.48, 76.55, 81.93, 85.0, 88.567, 91.167],list(c)+[END,T['total']]))  # times of the English version
mus=np.zeros(N); NT={n:i for i,n in enumerate(("C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B"))}
hz=lambda s:440*2**((NT[s[:-1]]+12*(int(s[-1])+1)-69)/12)
def pads(a,b,notes,g=.05,at=.5,re=.6,bright=1500):
    n=int((b-a+re)*SR); q=np.arange(n)/SR; x=np.zeros(n)
    for k,s in enumerate(notes):
        f=hz(s)
        for d in(.9975,1,1.003): x+=np.sin(2*np.pi*f*d*q+k*d*9)+.35*np.sin(4*np.pi*f*d*q+k)+.16*np.sin(6*np.pi*f*d*q)
    add(mus,lp(x,bright)*np.minimum(1,q/at)*np.clip((b-a+re-q)/re,0,1)*(1+.06*np.sin(2*np.pi*4.6*q)),a,g/len(notes))
def box(at,s,g=.15,L=2.6): add(mus,pluck(hz(s),L)+.12*pluck(hz(s)*2,L),at,g)
def arp(a,b,notes,step=.36,g=.12):
    i=0
    while a<b-.05: box(a,notes[i%len(notes)],g*(1 if i%len(notes)==0 else .72)); a+=step; i+=1
def bell(at,g=.10):
    for d,f in((0,2093),(.09,2637),(.21,2093)): add(fx,pluck(f,1.6),at+d,g)
def clink(at,g=.12,f=1850): add(fx,pluck(f,.7)+.4*pluck(f*1.51,.7),at,g)
def step(at,g=.10,snow=True): n=int(.13*SR); q=np.arange(n)/SR; add(fx,(bp(nz(n),900,5200)*(np.sin(2*np.pi*31*q)**2*.6+.4) if snow else lp(nz(n),700)*1.6)*np.exp(-q*26)*np.minimum(1,q*200),at,g)
def steps(a,b,d=.23,g=.10,snow=True):
    i=0
    while a<b: step(a,g*(1 if i%2 else .8),snow); a+=d; i+=1
def shimmer(at,g=.05,ns=("C6","E6","G6","C7","E7","G7")):
    for i,s in enumerate(ns): add(fx,pluck(hz(s),2.0),at+i*.055,g*(1-.07*i))
def wah(at,a=880,b=330,L=.5,g=.05): n=int(L*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*np.cumsum(a+(b-a)*(q/L)**.7)/SR)*np.sin(np.pi*q/L)**.8,at,g)
theme=lambda at,g=.2,d=.42,o="": [box(at+i*d,s,g,3.4) for i,s in enumerate(("A5","C6","F5"))]
for a in T["cuts"]: flip(a,.045)
# the town
bell(.02,.09); clink(1.05,.12); arp(0,tm(3.6),("F4","A4","C5","A4","E5","C5")); pads(0,tm(3.6),("F3","A3","C4","E4"),at=.15)
arp(tm(3.67),tm(6.3),("Bb4","D5","F5","D5")); pads(tm(3.6),tm(6.3),("Bb2","F3","A3","D4")); arp(tm(6.36),tm(8.4),("C5","E5","G5","E5")); pads(tm(6.3),tm(8.4),("C3","G3","Bb3","E4"))
slap(wt("prices","bread"),.22); clink(wt("prices","one"),.08); clink(wt("prices","bike"),.10,2350); clink(wt("prices","bike")+.17,.10,2350)
arp(tm(8.5),tm(11.4),("D4","A4","F5","A4")); pads(tm(8.4),tm(11.4),("D3","A3","C4","F4")); pads(tm(11.4),tm(13.4),("G3","Bb3","Db4","F4"),.045); [box(tm(11.5)+i*.62,s,.10) for i,s in enumerate(("Db5","Bb4","G4"))]
for i in range(5): clink(wt("rich","everything")+i*.07,.05,2500+180*(i%3))
# mom's rule, and what she sold
pads(tm(13.45),tm(15.6),("Bb2","D3","F3","A3"),.06); arp(tm(13.5),tm(15.5),("D5","F5","A5","F5"),.5,.11); pads(tm(15.6),tm(17.8),("F3","A3","C4"),.06); theme(tm(15.7),.09,.6)
pads(tm(17.87),tm(20.0),("D3","F3","A3","C4")); pads(tm(20.0),tm(23.3),("G2","D3","Bb3","F4"))
for w_,s in(("kiss","A5"),("day","G5"),("ocean","F5")): clink(wt("sold",w_)-.05,.14); box(wt("sold",w_)-.05,s,.17); wah(wt("sold",w_)+.32)
# bedtime
R_=np.zeros(N); a,b=C("night"),C("sick"); R_+=env([(0,0),(a,0),(a+.5,1),(b-.1,1),(b+.3,.35),(C("clinic")-.1,.35),(C("clinic")+.2,0),(C("memory"),0),(C("memory")+.5,.8),(C("look")-.2,.8),(C("look")+.4,0),(T["total"],0)]); fx+=rain*R_*.045
pads(tm(23.4),tm(26.4),("F3","C4","E4","A4"),.055); pads(tm(26.4),tm(29.6),("Bb2","F3","D4","A4"),.055); arp(tm(23.5),tm(28.4),("F4","C5","A4","E5"),.5,.09); theme(C("night2")+.12,.22); pads(tm(29.6),tm(31.1),("F3","A3","C4","F4"),.08,.15)
# sick
pads(C("sick"),C("clinic"),("D3","A3","F4"),.07,bright=700); [box(C("sick")+.2+i*.8,s,.10) for i,s in enumerate(("F5","E5","D5","A4"))]; heart(S("sick")+1.6,C("clinic"),.3,.5,58)
pads(C("clinic"),C("price"),("Bb2","F3","Db4"),.06,bright=800); q0=C("clinic"); [tone(q0+.3+i*.95,.09,(988,),.028) for i in range(3)]
hit(wt("price","years")-.03,.8); add(fx,sub(44,2.4),wt("price","ten"),.35); pads(C("price"),C("ten")+.1,("D2","A2","F3"),.09,.05,bright=500)
pads(C("ten"),C("wake"),("D3","F3","A3"),.05,bright=600); box(wt("ten","old")+.35,"A4",.14); box(wt("ten","old")+.8,"F4",.12)
# waking up: hopeful, then everything stops
pads(C("wake"),tm(45.0),("Bb2","F3","D4","A4"),.05); pads(tm(45.0),C("lost")-.28,("C3","G3","E4","Bb4"),.055,re=.22); arp(C("wake")+.1,C("lost")-.45,("D5","F5","A5","F5"),.42,.10)
add(fx,sub(40,2.6),wt("lost","lost")+.18,.5); n=int(2.2*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*3100*q)*np.exp(-q*1.5)*np.minimum(1,q*3),wt("lost","lost")+.1,.012); box(E("lost")+.12,"A5",.10); box(E("lost")+.62,"Ab5",.09)
pads(C("all"),tm(53.3),("D3","F3","C4"),.08,bright=800); pads(tm(53.3),C("shop"),("Bb2","D3","A3"),.08,bright=800)
for i in range(10): clink(C("all")+.35+i*.34,.07,1500+60*i)
theme(wt("all","so"),.13,.5)
# the shop
steps(C("shop"),wt("shop","shop")+.3); bell(wt("shop","and")-.05,.10); pads(C("shop"),tm(58.9),("D3","A3","D4"),.07,.1,bright=900); pads(tm(58.9),E("shop"),("Bb2","F3","Db4"),.08,.1,.05,900); heart(wt("shop","take"),E("shop"),.4,.8,118)
for x_ in(wt("shop","mine"),wt("shop","them"),wt("shop","back")): slap(x_-.03,.35)
hit(wt("gone","gone")-.02,.6); pads(C("gone"),C("jar"),("D3","A3","E4"),.045,bright=600)
slide(wt("jar","reached"),.6,.05); clink(wt("jar","one"),.16); pads(C("jar"),C("refused"),("Bb2","F3","C4"),.05,.8); [box(wt("jar","one")+i*.42,s,.13) for i,s in enumerate(("F5","A5","C6","E6"))]
pads(C("refused"),C("home"),("G2","D3","Bb3","A4"),.06); box(wt("refused","refused"),"D6",.13); box(wt("refused","buy"),"C6",.13)
# home, and the last memory
steps(C("home"),wt("home","i",1)); pads(C("home"),wt("home","opened"),("C3","G3","Bb3"),.06,.1,.1); riser(C("home")+.1,wt("home","opened"),.10); clink(wt("home","opened"),.18,1500); shimmer(wt("home","opened")+.04,.06); pads(wt("home","opened"),C("memory"),("F3","C4","A4","E5"),.055,.2)
pads(C("memory"),tm(79.0),("Bb2","F3","D4","A4"),.055); pads(tm(79.0),C("look")-.05,("C3","G3","D4","G4"),.055); arp(C("memory")+.2,tm(81.6),("F5","A5","C6","A5"),.55,.08)
pads(C("look"),C("end")-.12,("C3","G3","Bb3"),.04,.9,.12,700); heart(wt("look","then"),C("end")-.3,.25,.35,62)
# there you are
a=S("end"); theme(a,.26); pads(a-.05,END-.1,("F2","C3","F3","A3","C4","F4"),.15,.25,1.0,2200); shimmer(a+.9,.03); [box(a+1.5+i*.36,s,.15) for i,s in enumerate(("C5","F5","A5","C6","F6"))]; rip(END,.35); theme(END+.5,.18,.34); pads(END+.1,T["total"],("F3","A3","C4"),.07,.3)
dr=mus/.05*1.05
