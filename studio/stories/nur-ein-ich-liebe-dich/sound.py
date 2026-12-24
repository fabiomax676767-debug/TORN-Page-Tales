# Runs inside audio.py. A small love theme on the music box; it comes back when she says it and at the end. Storm in the middle.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
mu=pts([(0,0),(C("phone"),.35),(C("out"),.6),(C("say"),0)]); ht=pts([(0,0),(C("out"),.4),(C("say"),0)])
for a in T["cuts"]: flip(a,.04)
end=T["total"]
def love(at,g=.2,d=.44): [box(at+x*d,s,g*k,3.4) for x,s,k in((0,"E5",1),(1,"G5",.9),(2,"C6",1),(3.5,"B5",.85),(4,"G5",.9),(5,"A5",1))]
def tweet(at,g=.05,k=3):
    for i in range(k): n=int(.10*SR); q=np.arange(n)/SR; f=2600+900*np.sin(np.pi*q/.10)+250*i; add(fx,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*q/.10),at+i*.13,g)
def flap(a,b,g=.05):
    while a<b: n=int(.07*SR); q=np.arange(n)/n; add(fx,bp(nz(n),300,1800)*np.sin(np.pi*q)**2,a,g); a+=.105
def out(at,g=.10): gliss(at,.9,900,180,g); add(fx,sub(50,1.2),at+.6,.25)
# the square: one time only
love(.08,.17,.40); pads(0,C("rule"),("C3","G3","E4","B4"),.075,.08); shimmer(.08,.05); tweet(.3,.05); flap(.15,3.3,.035); q=G("hook","ich"); pads(q,C("rule"),("F3","C4","A4"),.05,.2); out(q+.15,.06); tweet(3.35,.05,2)
z=G("rule","und")-.1; pads(C("rule"),z,("A2","E3","C4","G4"),.08,.2); pattern(C("rule"),z,("A4","C5","E5","G5","E5","C5"),.21,.12,box); flap(C("rule"),z,.04); tweet(C("rule")+.8,.05); pads(z,C("uncle"),("F2","C3","A3"),.07,.2,.4,900); out(z+.35,.11)
a=C("uncle"); z=G("uncle","pizza")-.55; pattern(a,C("mama")-.1,("C4","E4","G4","C5","A4","F4","G4","B4"),.17,.17); pads(a,C("mama")-.1,("C3","G3","E4"),.05,.1); flap(z,z+.5,.05); slap(z+.52,.35); bubbles(z+.52,z+1.1,.06,9); out(z+.6,.07)
k=G("mama","und")-.1; pads(C("mama"),k,("A2","E3","C4"),.07,.3); pads(k,C("fight"),("F2","C3","A3"),.07,.3); [box(C("mama")+.2+i*.62,s,.12) for i,s in enumerate(("E5","C5","A4","B4","G4","A4","F4"))]
pads(C("fight"),C("shout"),("D2","A2","F3"),.09,.1,.1,800); heart(C("fight")+.2,C("shout"),.3,.5,104); riser(C("fight")+1.4,S("shout"),.2); hit(S("shout")-.02,.7); pads(C("shout"),C("mute"),("D2","A2","Eb3"),.07,.05,.3,700); slap(G("shout","liebst"),.3)
k=G("mute","und")-.1; pads(C("mute"),k,("F3","C4","E4"),.045,.4); pads(k,C("storm"),("E2","B2","G3"),.07,.3,.5,700); [box(k+.1+i*.5,s,.12,3) for i,s in enumerate(("B4","G4","E4"))]
# storm
storm=env([(0,0),(C("storm")-.1,0),(C("storm")+.15,1),(C("oma")-.1,1),(C("oma")+.1,.10),(C("lost")-.1,.10),(C("lost")+.2,.62),(C("phone")-.1,.5),(C("phone")+.1,.10),(G("phone","mama")-.2,.10),(G("phone","mama"),1),(C("say")-.1,1.05),(E("say")-.1,.55),(E("say")+.6,.28),(C("fly"),.45),(C("found"),.35),(C("end")-.2,.25),(C("end")+.4,0),(end,0)])
gust=.55+.45*lfo(.23)*lfo(.11,1)+.25*lfo(.7,2); fx+=(bp(w,220,900)*1.5+bp(w,900,2600)*.55)*storm*gust*.30
def whistle(a,b,g=.02): n=int((b-a)*SR); q=np.arange(n)/SR; f=620+170*np.sin(2*np.pi*.31*q)+90*np.sin(2*np.pi*.83*q+1); add(fx,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*q/(b-a))**.5*(.6+.4*np.sin(2*np.pi*.6*q)),a,g)
whistle(C("storm"),C("oma"),.03); whistle(G("phone","mama"),C("say"),.03)
steps(C("storm"),C("oma"),.23,.15); pads(C("storm"),C("oma"),("D2","A2","F3","E4"),.08,.1); crackle(C("oma"),C("lost"),.05); pads(C("oma"),C("lost"),("Bb2","F3","D4"),.06,.3); [box(C("oma")+.3+i*.6,s,.10) for i,s in enumerate(("D5","A4","F4"))]
k,z=G("lost","ich",1)-.1,G("lost","bei")-.1; pads(C("lost"),k,("A2","E3","C4"),.06,.3); pads(k,z,("F2","C3","A3"),.08,.2,.4,800); pads(z,C("bird"),("E2","B2","G3"),.08,.1,.3,700); [box(C("lost")+.1+i*.45,s,.11) for i,s in enumerate(("E5","C5","A4","E5","C5","A4","B4","G4"))]
z=G("bird","nur")-.15; pads(C("bird"),z,("D2","A2","F3"),.075,.1,.3,800); steps(C("bird"),z,.42,.09); pads(z,C("phone"),("F3","C4","E4","A4"),.10,.3,.5,2200); love(z+.1,.17,.38); flap(z,z+1.5,.045); tweet(z+.5,.06); tweet(z+1.6,.05,2)
# the phone
for i in range(3):
    at=C("phone")+.05+i*.42; n=int(.30*SR); q=np.arange(n)/SR; add(fx,(np.sin(2*np.pi*1180*q)+np.sin(2*np.pi*1480*q))*(np.sin(2*np.pi*22*q)>0)*np.minimum(1,(.30-q)*30),at,.05)
m_=G("phone","mama")-.1; k=G("phone","und")-.1; click(C("phone")+1.15,.4); hit(C("phone")+1.2,.6); pads(C("phone")+1.15,m_,("D2","A2"),.07,.05,.2,600); pads(m_,k,("D2","A2","F3"),.08,.2,.3,800); steps(m_,k,.36,.12); pads(k,C("out"),("Bb1","F2","D3"),.10,.1,.4,600); add(fx,sub(42,2),G("phone","zurückgekommen"),.5)
k,z=G("out","ich",1)-.1,G("out","also")-.1; steps(C("out"),k,.2,.16); pads(C("out"),k,("D2","A2","F3"),.08,.1,.2,900); pads(k,z,("G2","D3","Bb3"),.075,.2); pads(z,C("say"),("A2","E3","A3"),.07,.3); heart(z,S("say"),.35,.55,70)
# she says it
e=E("say")-.1; box(S("say"),"E5",.13); add(fx,sub(48,1.8),e,.5); whoosh(e,.9,.24); shimmer(e,.10); shimmer(e+.35,.06,("G6","C7","E7","G7")); tweet(e+.35,.07); pads(e-.05,C("fly"),("C3","G3","E4","B4"),.13,.06,.6,2400); love(e+.02,.24,.36)
k=G("fly","und")-.1; pads(C("fly"),k,("A2","E3","C4","G4"),.085,.2); out(C("fly")+.35,.08); pads(k,C("found"),("F2","C3","A3","E4"),.11,.1,.3,2400); flap(k,C("found")+.3,.06); whoosh(k,1.2,.25); pattern(k,C("found"),("F5","A5","C6","E6"),.13,.12,box); tweet(k+.4,.06)
k=G("found","unter")-.1; pads(C("found"),k,("G2","D3","B3","F4"),.09,.2); pads(k,C("end"),("C3","G3","E4"),.10,.2,.5,2000); flap(C("found"),k+.4,.045); tweet(k+.4,.05,2); steps(k+.65,k+1.4,.2,.14); [box(C("found")+.2+i*.45,s,.14) for i,s in enumerate(("D5","G5","B5","D6"))]; love(k+.9,.16,.4)
# the two dark hearts
a=C("end"); k=G("end","und")-.1; pads(a,k,("F2","C3","A3","C4"),.09,.4); pads(k,G("end","warum"),("G2","D3","B3","F4"),.10,.2,.3); pads(G("end","warum"),END-.1,("C3","G3","C4","E4","G4","B4"),.16,.15,1.0,2500); heart(a+.2,END-.4,.22,.3,64); heart(a+.42,END-.4,.14,.2,64); love(k+.1,.2,.42); love(G("end","warum")+.3,.24,.34); tweet(k+.8,.05); tweet(k+2.2,.05,2); shimmer(G("end","warum")+.2,.04)
rip(END,.35); [box(END+.45+i*.17,s,.2) for i,s in enumerate(("G5","C6","E6"))]; pads(END+.1,end,("C3","G3","E4"),.07,.3)
dr=mus/.05*1.05
