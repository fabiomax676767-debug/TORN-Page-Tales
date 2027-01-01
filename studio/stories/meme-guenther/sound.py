# Runs inside audio.py. Every shot has its own stupid sound.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
end=T["total"]; mu=pts([(0,1),(end,1)]); ht=pts([(0,0),(end,0)]); C=[0,1.7,3.3,4.9,6.5,8.4]
def saw(at,L,f,g=.2,cut=1800): n=int(L*SR); p=np.arange(n)/SR; F=np.interp(p/L,np.linspace(0,1,len(f)),f); q=np.cumsum(F)/SR; y=sum(np.sin(2*np.pi*q*m)/m for m in range(1,14)); add(fx,lp(y,cut)*np.minimum(1,np.minimum(p*40,(L-p)*25)),at,g)
def blub(at,g=.3,f=260): n=int(.16*SR); p=np.arange(n)/SR; add(fx,np.sin(2*np.pi*np.cumsum(np.interp(p/.16,[0,1],[f,f*2.6]))/SR)*np.sin(np.pi*p/.16),at,g)
pads(0,1.65,("C3","G3","C4","E4","G4"),.22,.08,.1,2600); bell(.02,.2); blub(.7); blub(.95)
hit(C[1],1.2); add(fx,sub(36,1.6),C[1],.9); pads(C[1],C[2]-.05,("C2","Gb2","C3","Eb3"),.2,.05,.1,900); [saw(C[1]+1.1+i*.07,.06,[90,80],.25) for i in range(6)]
saw(C[2],.5,[60,140,170],.3,900); saw(C[2]+.5,.5,[70,66,74,68],.28,700); saw(C[2]+1.0,.55,[80,210,330],.34,1500); slide(C[2]+.98,.5,.35); [blub(C[2]+.6+i*.14,.2,420) for i in range(2)]; tone(C[2]+.62,.12,(392,494),.25); tone(C[2]+.78,.16,(392,494),.25)
hit(C[3],1.0)
for i,s in enumerate(("C5","C5","G5","C5","Eb5","C5","Bb4","C5")*2): pizz(C[3]+i*.1,s,.3); box(C[3]+i*.1,s,.2,.5)
for i in range(8): hit(C[3]+i*.2,.6); blub(C[3]+i*.2+.1,.25,200+60*(i%4)); tick(C[3]+i*.2+.1,.4)
hit(C[4],.9); pads(C[4],C[5]-.1,("E2","B2","F3","Bb3"),.18,.5,.05,700); heart(C[4]+.5,C[5]-.1,.5,.9,90); [box(C[4]+.8+i*.3,s,.18,2) for i,s in enumerate(("E5","Bb5","F5"))]; add(fx,sub(34,1.8),C[4]+.8,.9)
blub(C[5]+.25,.3,300); pop=int(.05*SR); p=np.arange(pop)/SR; add(fx,np.sin(2*np.pi*900*p)*np.exp(-p*90),C[5]+1.2,.7); slap(C[5]+1.2,.3)
fx*=.8; dr=mus/.05*1.05
