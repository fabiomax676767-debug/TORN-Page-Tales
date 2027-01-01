# Runs inside audio.py. Own track, 128 bpm: quiet strings, then a drop with kick, clap, bass, a lead and Günther saying "blub" on the beat.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
end=T["total"]; B=60/128; D=4.7; mu=pts([(0,.9),(D-.06,1),(D-.05,0),(D,1),(12.6,1),(end,0)]); ht=pts([(0,0),(end,0)])
def kick(at,g=.9): n=int(.34*SR); p=np.arange(n)/SR; add(fx,np.sin(2*np.pi*(48*p+4.6*(1-np.exp(-p*34))))*np.exp(-p*9)+.3*bp(nz(n),1500,7000)*np.exp(-p*160),at,g)
def clap(at,g=.5): n=int(.24*SR); p=np.arange(n)/SR; e=sum(np.exp(-np.maximum(0,p-d)*70)*(p>=d) for d in(0,.011,.022))*.5+np.exp(-p*18)*.6; add(fx,bp(nz(n),900,6500)*e,at,g)
def hh_(at,g=.14,d=70): n=int(.12*SR); p=np.arange(n)/SR; add(fx,hp(nz(n),7000)*np.exp(-p*d),at,g)
def bass(at,L,f,g=.3): n=int(L*SR); p=np.arange(n)/SR; y=sum(np.sin(2*np.pi*f*m*p)/m for m in range(1,10)); add(fx,(lp(y,520)+.7*np.sin(2*np.pi*f*p))*np.minimum(1,np.minimum(p*120,(L-p)*60)),at,g)
def lead(at,L,f,g=.13):
    n=int(L*SR); p=np.arange(n)/SR; y=sum(np.sin(2*np.pi*f*k*m*p)/m for k in(1,1.006,.994) for m in range(1,9)); add(fx,lp(y,3600)*np.minimum(1,np.minimum(p*90,(L-p)*40))*np.exp(-p*1.6),at,g)
def blub(at,g=.5,f=260): n=int(.15*SR); p=np.arange(n)/SR; add(fx,(np.sin(2*np.pi*np.cumsum(np.interp(p/.15,[0,1],[f,f*2.5]))/SR))*np.sin(np.pi*p/.15),at,g)
def boom(at,g=.35): n=int(1.5*SR); p=np.arange(n)/SR; add(fx,lp(nz(n),420)*np.exp(-p*3.4)*2+bp(nz(n),2500,8000)*(r.random(n)<.05)*np.exp(-p*2.2)*np.minimum(1,np.maximum(0,p-.12)*8)*1.4,at,g)
H=lambda s:440*2**(({"C":0,"Db":1,"D":2,"Eb":3,"E":4,"F":5,"Gb":6,"G":7,"Ab":8,"A":9,"Bb":10,"B":11}[s[:-1]]+12*(int(s[-1])+1)-69)/12)
# quiet part
pads(0,2.2,("A2","E3","A3","C4"),.16,.5,.3,1500); pads(2.15,D-.05,("F2","C3","A3","E4"),.18,.3,.1,2000); [box(a,s,.17,3) for a,s in((.25,"E5"),(.62,"A5"),(1.25,"C6"),(1.6,"B5"),(2.2,"A5"),(2.75,"E6"))]; add(fx,lp(nz(int(D*SR)),500)*.5,0,.05); [blub(x,.10) for x in(3.5,3.75)]
riser(2.9,D-.03,.42); [clap(D-1.4+i*.175,.10+.03*i) for i in range(8)]; whoosh(D-.5,.5,.4,300,4000)
# the drop
hit(D,1.3); boom(D,.6); n_=int((13.1-D)/B); prog=(("A1","A3","C4","E4"),("F1","F3","A3","C4"),("C2","G3","C4","E4"),("G1","G3","B3","D4")); mel=("A5","E5",None,"A5","C6",None,"B5","G5","A5","E5",None,"C6","D6",None,"E6","D6")
for i in range(n_):
    t_=D+i*B; ch=prog[(i//4)%4]; kick(t_,.95); hh_(t_+B/2,.20,30)
    if i%2: clap(t_,.55)
    for k in range(4): hh_(t_+k*B/4,.08)
    for k in(.5,.75) : bass(t_+k*B,B*.23,H(ch[0]),.34)
    pads(t_+B*.42,t_+B*.98,ch[1:],.13,.02,.06,3000)
    for k in range(2):
        m_=mel[(i*2+k)%16]
        if m_: lead(t_+k*B/2,B*.46,H(m_))
    if i%4==3: blub(t_+B*.5,.55,300); blub(t_+B*.75,.5,380)
    if i%2==0: boom(t_+.05,.20)
[whoosh(D+x*B-.14,.24,.22,400,3000) for x in(2,4,5,6,7,8,10,12,13,14)]; meow(D+6*B+.05,.3); hit(D+14*B,1.0)
fx*=.62; dr=mus/.05*1.05
