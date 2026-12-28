# Runs inside audio.py. A tuba walks heavily through the town, every secret lands with an iron clang. In the balloon the burner roars, crocodiles snap; above the clouds only a music box and strings are left. At the end the same tune, light, as a waltz.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
zf=T["en"][TG["fish"]]-.5; zc=G("car","gemacht")+.05; k0=G("up","hochgeschossen")-.15
mu=pts([(0,0),(C("out"),.55),(C("hamster"),.25),(C("still"),.5),(C("look"),0)]); ht=pts([(0,0),(C("out"),.5),(C("hamster"),0),(C("still"),.45),(C("look"),0)])
for a in T["cuts"]: flip(a,.028)
end=T["total"]
def tuba(at,s,g=.20,L=.34):
    n=int((L+.12)*SR); q=np.arange(n)/SR; f=hz(s); x=sum(np.sin(2*np.pi*f*k*q+.2*k)/k**.9 for k in(1,2,3,4,5)); add(mus,lp(x,620)*np.minimum(1,q*45)*np.exp(-np.maximum(0,q-L)*26)*(.75+.25*np.exp(-q*8)),at,g*.5)
def oom(a,b,bs,ch,st=.30,g=.18):
    i=0
    while a<b-.08:
        if i%2==0: tuba(a,bs[(i//2)%len(bs)],g,st*.8)
        else: [pizz(a,s,g*.42) for s in ch[(i//4)%len(ch)]]
        a+=st; i+=1
def clang(at,g=.4,f=210): n=int(.9*SR); q=np.arange(n)/SR; add(fx,sum(a*np.sin(2*np.pi*f*m*q)*np.exp(-q*d) for m,a,d in((1,.9,7),(2.76,.6,9),(5.4,.35,14),(8.9,.2,22))),at,g*.5); hit(at,g*1.5); slap(at,g*.7)
def stones(at,g=.16,k=8): [add(fx,knock(),at+.03+i*.055+r.uniform(0,.03),g*r.uniform(.5,1)) for i in range(k)]
def boing(at,g=.12,f=160,L=.7): n=int(L*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*np.cumsum(f*(1+.5*np.sin(2*np.pi*17*q)*np.exp(-q*4)))/SR)*np.exp(-q*5),at,g)
def whisp(a,b,g=.05): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),2600,8000)*np.clip(np.sin(2*np.pi*6.3*q)+.3*np.sin(2*np.pi*9.7*q),0,1),a,g)
def burn(a,b,g=.12): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,(lp(nz(n),500)*1.6+bp(nz(n),500,2600)*.5)*np.minimum(1,np.minimum(q*8,(q[-1]-q)*5)),a,g)
def snap(at,g=.5): slap(at,g); click(at,g*.9); add(fx,knock(),at+.01,g*.7)
def splash(at,g=.4,L=.8): n=int(L*SR); q=np.arange(n)/SR; add(fx,(bp(nz(n),400,3200)*np.exp(-q*5/L)+.7*bp(nz(n),2500,9000)*np.exp(-np.abs(q-.09)*8))*np.minimum(1,q*90),at,g); bubbles(at+.12,at+.7,g*.12,10)
def lap(a,b,g=.05): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),260,1500)*(.35+.65*np.sin(np.pi*((q/2.1)%1))**2)*np.minimum(1,np.minimum(q,q[::-1])*4),a,g)
def windy(a,b,g=.07): n=int((b-a)*SR); q=np.arange(n)/SR; add(fx,bp(nz(n),160,620)*(.5+.5*np.sin(2*np.pi*.35*q+1))*np.minimum(1,np.minimum(q,q[::-1])*2),a,g)
def pop(at,g=.35,f=700): n=int(.09*SR); q=np.arange(n)/SR; add(fx,np.sin(2*np.pi*np.cumsum(f*(1+5*q))/SR)*np.exp(-q*40),at,g); click(at,g*.5)
LEO=("C5","E5","G5","E5","A5","G5","E5")
def leo(at,step=.36,g=.16,ns=LEO,L=3.4): [box(at+i*step,s,g,L) for i,s in enumerate(ns)]
# three secrets, three thuds
z=[.28,G("hook","jedes")+.08,G("hook","schwerer")+.1]; whisp(0,z[1],.05); whisp(z[1]+.2,z[2]-.1,.05)
for i,x in enumerate(z): clang(x,(.38,.5,.85)[i],(260,220,165)[i]); stones(x+.1,(.10,.14,.26)[i],(4,6,11)[i])
tuba(.28,"G2",.2,.3); tuba(z[1],"E2",.22,.4); tuba(z[2],"C2",.34,.7); pads(0,z[2],("C3","E3","G3"),.05,.05,.2); pads(z[2],C("butcher"),("C2","G2","Eb3"),.09,.02,.3,700)
# the butcher
a=C("butcher"); z=G("butcher","gekracht")-.12; zl=z+.62; k=G("butcher","jetzt")-.15; oom(a,z,("C3","G2","A2","E2"),(("E4","G4"),("E4","A4")),.27,.2); creak(z-.75,.7,.07); clang(z,.5,150); stones(z+.02,.3,12); gliss(z+.1,.5,900,200,.07); hit(zl,.7); boing(zl,.12); whoosh(zl,.4,.12,300,1800,False); [pizz(k+.05+i*.2,s,.17) for i,s in enumerate(("E4","Eb4","D4","Db4","C4")) if k+.05+i*.2<C("mayor")]; tuba(k+1.15,"C2",.24,.5); x=zl+.1
while x<C("mayor"): creak(x,.22,.022); x+=.42
# the mayor and the crane
a=C("mayor"); oom(a,C("leo"),("F2","C3","F2","C2"),(("A3","C4"),("G3","C4")),.29,.22); n_=int((C("leo")-a)*SR); q_=np.arange(n_)/SR; add(fx,lp(np.sign(np.sin(2*np.pi*46*q_)),420)*np.minimum(1,np.minimum(q_,q_[::-1])*6),a,.05); creak(a+.3,.9,.06); creak(a+1.3,.8,.05); [tone(a+.2+i*.5,.22,(980,985),.03) for i in range(4)]
# the scale
a=C("leo"); z=G("leo","zwei")-.05; j=a+.45; pop(a+.05,.25,500); step(j,.4); boing(j,.10,200,.5); leo(a+.1,.3,.13,LEO[:5]); x=j
while x<z: tick(x,.16); x+=.09
clang(z+.05,.9,130); stones(z+.1,.26,12); boing(z+.05,.2,105,1.0); tuba(z+.05,"C2",.34,.8); pads(z,C("why"),("C2","G2","Eb3"),.08,.02,.2,700)
# elephant on the seesaw
a=C("why"); oom(a,C("nothing"),("A2","E2"),(("C4","E4"),),.34,.14)
def trumpet(at,g=.10): n=int(.75*SR); q=np.arange(n)/SR; f=np.interp(q/.75,[0,.2,.6,1],[280,520,470,330])*(1+.05*np.sin(2*np.pi*27*q)); p=np.cumsum(f)/SR; add(fx,bp(np.sign(np.sin(2*np.pi*p))+.4*np.sin(4*np.pi*p),350,3200)*np.sin(np.pi*q/.75)**.5,at,g)
trumpet(a+.9,.085); creak(a+.1,.9,.05); pads(C("nothing"),C("balloon"),("A2","E3","C4"),.09,.05,.3,1000); box(C("nothing")+.1,"C5",.13,3); box(C("nothing")+.55,"A4",.12,3)
# the balloon
a=C("balloon"); k=G("balloon","und")-.12; z=G("balloon","gesunken")-.3; oom(a,k,("C3","G2","F2","G2"),(("E4","G4"),("F4","A4")),.24,.16); [box(a+.05+i*.24,s,.15,2.6) for i,s in enumerate(("G4","C5","E5","G5","E5","A5","G5","E5","C6","B5"))if a+i*.24<k]; pads(a,k,("C3","G3","E4"),.08,.2,.3,1800); burn(a+.2,k-.3,.11); cheer(a+.1,k,.03)
pads(k,z,("D3","Ab3","F4"),.10,.05,.2,900); lap(k,C("up"),.05); [snap(k+.5+i*.43,.16) for i in range(5)]; gliss(z,.9,620,150,.08); burn(k,k+.6,.06); [burn(z+i*.22,z+i*.22+.12,.07) for i in range(4)]; tuba(z+.35,"D2",.3,.9)
# all secrets out
a=C("out"); hit(a,.6); pads(a,C("fish"),("D3","A3","F4"),.10,.03,.2,1300); pattern(a,C("fish"),("D4","A4","D5","A4"),.13,.13); [snap(a+.4+i*.7,.12) for i in range(3)]
a=C("fish"); pattern(a,zf,("D4",None,"F4","A4",None,"G4","F4","E4"),.15,.14); pads(a,C("car"),("Bb2","F3","D4"),.08,.05,.2,1200); [slap(a+.3+i*.42,.10) for i in range(8)]; pop(zf,.5,420); gliss(zf+.05,.6,700,260,.05); splash(zf+.95,.30); burn(zf+.2,zf+.8,.09); box(zf+.1,"A5",.16); box(zf+.22,"D6",.16)
a=C("car"); k=G("car","nicht")-.1; pattern(a,zc,("C4",None,"E4","G4",None,"F4","E4","D4"),.15,.14); pads(a,C("hamster"),("C3","G3","E4"),.08,.05,.2,1200); pop(zc,.5,420); gliss(zc+.05,.5,700,260,.05); box(zc+.1,"G5",.15); [pizz(k+.05+i*.16,s,.17) for i,s in enumerate(("G4","E4","C4"))]; tone(k+.15,.22,(392,494),.05); tone(k+.5,.3,(392,494),.05)
a=C("hamster"); [box(a+.1+i*.4,s,.14,3.2) for i,s in enumerate(("A4","C5","E5","D5","C5","B4","A4"))]; pads(a,C("still"),("A2","E3","C4"),.08,.2,.3,1000); [add(fx,np.sin(2*np.pi*np.cumsum(np.linspace(1900,2500,int(.09*SR)))/SR)*np.sin(np.pi*np.arange(int(.09*SR))/int(.09*SR)),a+1.0+x_,.05) for x_ in(0,.14,.95,1.09)]; x_=G("hamster","vierte")-.02; tuba(x_,"A2",.26,.25); tuba(x_+.3,"E2",.28,.6)
a=C("still"); k=G("still","aber")-.12; burn(a+.1,k,.12); gliss(a+.1,.8,300,520,.05); pads(a,k,("C3","G3","E4"),.09,.1,.2,1700); [box(a+.1+i*.15,s,.13,2) for i,s in enumerate(("C5","E5","G5","C6"))]; pads(k,C("look"),("D2","A2","F3","Ab3"),.11,.03,.2,900)
for x in(k+.1,k+.55,k+1.05,k+1.6): splash(x+.02,.26,.6); snap(x+.44,.55); whoosh(x,.45,.10,300,1800)
# everybody looks at Leo
a=C("look"); pads(a,C("truth"),("A2","E3"),.07,.3,.4,700); heart(a+.2,C("up"),.30,.62,66); creak(a+.3,.7,.04)
a=C("truth"); [box(a+.05+i*.62,s,.12,4) for i,s in enumerate(("E5","C5","A4"))]; pads(a,C("up"),("A2","E3","C4","B4"),.08,.5,.3,1000)
# up
a=C("up"); hit(a+.03,.8); whoosh(a,.9,.26,200,1500,False); gliss(a+.05,.7,520,110,.08); splash(a+.8,1.0,1.4); add(fx,sub(40,2.0),a+.8,1.0); clang(a+.8,.6,110); whoosh(k0,1.7,.55,250,4200); burn(k0,G("up","bis")+.7,.24); riser(a+.5,k0+.1,.14); k=G("up","bis")-.1; k2=G("up","da")-.12
pads(k0,k2,("C3","G3","E4","C5","G5"),.18,.1,.7,3200); [box(k0+.05+i*.11,s,.17,3) for i,s in enumerate(("C4","E4","G4","C5","E5","G5","C6","E6","G6","C7"))]; tuba(k0,"C2",.3,1.0); whoosh(k+.05,.8,.3,400,5000)
windy(k2-.3,C("moved"),.05); pads(k2,C("whose"),("F2","C3","A3","G4"),.11,.4,.5,1700); [box(k2+.15+i*.42,s,.15,4) for i,s in enumerate(("C6","G5","E5"))]
# he carried it for them
a=C("whose"); k=G("whose","er")-.12; z=G("whose","halbes")+.1; pads(a,k,("D3","A3","F4"),.10,.3,.3,1300); [box(a+.2+i*.5,s,.14,3.8) for i,s in enumerate(("A5","F5","D5"))]; pads(k,z,("G2","D3","Bb3"),.09,.1,.2,700)
def mumble(at,L,f,g): n=int(L*SR); q=np.arange(n)/SR; p=np.cumsum(f*(1+.12*np.sin(2*np.pi*2.7*q)+.05*np.sin(2*np.pi*4.9*q)))/SR; add(fx,lp(np.sign(np.sin(2*np.pi*p)),480)*np.clip(np.sin(2*np.pi*4.4*q)+.45,0,1)*np.minimum(1,np.minimum(q,q[::-1])*12),at,g)
mumble(k+.05,z-k-.1,118,.05); mumble(k+.3,1.0,190,.04); clang(z,.8,120); stones(z+.05,.18,8); pads(z,C("give"),("A2","E3","C4"),.11,.05,.4,900); [box(z+.45+i*.42,s,.15,4) for i,s in enumerate(("C5","E5","G5","E5","A5")) if z+.45+i*.42<C("give")-.1]
a=C("give"); pads(a,C("moved"),("F2","C3","A3","E4"),.13,.4,.6,1800); leo(a+.35,.40,.15,("A5","G5","E5","C5","D5","E5"),4); k=G("give","leo")+.35; shimmer(k+.2,.03)
# two streets away
W3=(("C3",("E4","G4")),("F2",("F4","A4")),("G2",("F4","B4")),("C3",("E4","G4")))
def waltz(a,b,st=.255,g=.15):
    i=0
    while a<b-.08:
        B_,H_=W3[(i//3)%4]
        if i%3==0: tuba(a,B_,g,st*.9)
        else: [pizz(a,s,g*.5) for s in H_]
        a+=st; i+=1
a=C("moved"); waltz(a,END-.25); pads(a,C("end"),("C3","G3","E4"),.08,.1,.3,1700); [box(a+.05+i*.255,s,.14,2.8) for i,s in enumerate(("G5","E5","G5","A5","F5","A5","G5","D5"))]; steps(a+.1,a+1.6,.18,.12); z=G("end","zwanzig")-.05
a=C("end"); x=a+.3
while x<z: tick(x,.13); x+=.08
pop(z,.35,800); shimmer(z+.05,.05); [box(z+.05+i*.09,s,.17,3) for i,s in enumerate(("C5","E5","G5","C6"))]; k=T["en"][TG["end"]]+.3; [box(k+i*.255,s,.19,3.2) for i,s in enumerate(LEO+("G5","C6","E6"))]; pads(z,END-.05,("C3","G3","E4","C5"),.11,.2,.6,2400); whoosh(k+.3,.7,.12,300,1800); whoosh(k+2.0,.7,.12,300,1800); cheer(k+.35,k+1.5,.02)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
fx*=.70; dr=mus/.05*1.05
