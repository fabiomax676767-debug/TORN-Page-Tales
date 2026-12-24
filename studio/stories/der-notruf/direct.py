# Runs inside render.py. Must define seg(f,t), END, TOT and EXTRA (extra cut times) for the current part ("1" or "2").
EG=envl("G"); EO=envl("O") if part=="1" else None
DE,CA,CD,HO,BY,BB,UN,IT,TA,FI,LI=[LZ(f) for f in(Desk,Call,lambda:Call(True),House,lambda:Bed(True),lambda:Bed(False),Under,Items,Tape,File,Line)]
rr=np.random.default_rng(12); EDY=np.linspace(-60,H+60,70); EDX=540+34*np.sin(EDY/210)+rr.uniform(-16,16,70)
TEAR=LZ(lambda:torn(list(zip(EDX-13,EDY))+list(zip(EDX[::-1]+13,EDY[::-1])),hexc("FFFDF5"),41,rim=9,amp=7,rimcol=hexc("FFFFFF"),shadow=(-10,4,18,.7)))
def two(f,t,cm,el,er):
    BY().draw(f,t,cm,eye=el,dark=.72,eyeset=BY().eyeL); g=np.zeros_like(f); BB().draw(g,t,cm,eye=er,dark=.8,eyeset=BB().eyeR); m=np.zeros((H,W),np.uint8); fill(m,np.array(list(zip(EDX,EDY))+[(W+80,H+80),(W+80,-80)])); cv2.copyTo(g,m,f); blit(f,TEAR())
glw=glow(520,640,1100,hexc("FFB648")*.42)
if part=="1":
    KN=[]; END=en[-1]+.75; TOT=END+2.5; hc=wt("hook","from")-.05; h2=wt("house","because")-.05; al=wt("house","alone"); dd=wt("desk","and")-.05; pc=wt("police","eight")-.1; fl=en[TG["flash"]]
    EXTRA=[hc,dd,h2,pc,wt("stay","do")-.04]
    def seg(f,t):
        i=max(k for k in range(len(c)) if t>=c[k]); g=LN[i]["tag"]; a=c[i]; b=c[i+1] if i+1<len(c) else END
        if g=="hook":
            if t<hc: DE().draw(f,t,cam(t,-.3,hc,1.0,1.12),red=.5*max(0,math.sin(t*7)))
            else: HO().draw(f,t,cam(t,hc,b,1.05,1.32,0,60,0,50,[wt("hook","own")]),lit=1)
        elif g=="desk":
            if t<dd: DE().draw(f,t,cam(t,a,dd,1.1,1.02),red=.75*max(0,math.sin((t-wt("desk","the",1))*14)) if t>wt("desk","the",1) else 0)
            else: CA().draw(f,t,cam(t,dd,b,1.0,1.04),lambda q:.05+.05*abs(math.sin(q*9)))
        elif g=="call": CA().draw(f,t,cam(t,a,b,1.04,1.13),EG)
        elif g in("desk2","desk3"): DE().draw(f,t,cam(t,a,b,1.04,1.13,0,-20 if g=="desk3" else 20))
        elif g=="addr": CD().draw(f,t,cam(t,a,b,1.02,1.08,punch=[]),EG,[w[1] for w in WD[i]])
        elif g=="house":
            if t<h2: DE().draw(f,t,cam(t,a,h2,1.12,1.3,punch=[wt("house","dropped")]),red=.25)
            else: HO().draw(f,t,cam(t,h2,b,1.02,1.18,0,40,0,40,[al]),lit=1 if t>al else 0)
        elif g=="room98": BY().draw(f,t,cam(t,a,b,1.0,1.16,0,-70,0,40),girl=True,dark=.74)
        elif g=="paint":
            p=P(t,a+.35,wt("paint","ago")+.3); cm=cam(t,a,b,1.0,1.08,punch=[WD[i][-1][1]]); BY().draw(f,t,cm,dark=.8)
            if p>0:
                h=np.zeros_like(f); BB().draw(h,t,cm,dark=.85); X=-120+p*(W+300); m=np.zeros((H,W),np.uint8); ys=np.linspace(-20,H+20,60); xs=X+45*np.sin(ys/62)+30*np.sin(ys/23+1); fill(m,np.array(list(zip(xs,ys))+[(-50,H+20),(-50,-20)])); cv2.copyTo(h,m,f)
        elif g=="police":
            if t<pc: HO().draw(f,t,cam(t,a,pc,1.0,1.06),police=1,carx=-760*(1-ease(P(t,a,a+1.3))))
            else: HO().draw(f,t,cam(t,pc,b,1.12,1.24,0,20,0,20),police=.8,torch=1)
        elif g=="flash":
            q=P(t,a,b); BB().draw(f,t,cam(t,a,b,1.05,1.14,0,0,0,-30),torch=(200+760*abs(math.sin(q*4.4)),700+380*q,400),eye=1 if t>b-.42 else 0,eyeset=BB().eyeR)
        elif g=="call2": CA().draw(f,t,cam(t,a,b,1.0,1.1),lambda q:.05+.07*abs(math.sin(q*8)))
        elif g=="eyes": UN().draw(f,t,cam(t,a,b,1.0,1.2,0,0,0,30),eye=1 if not .9<(t-a)<1.0 else .1,look=26*math.sin((t-a)*3),beam=(540+620*math.sin((t-a)*3),1120,.8))
        elif g=="desk4": DE().draw(f,t,cam(t,a,b,1.1,1.26,punch=[wt("desk4","under")]),red=.55*max(0,math.sin(t*9)))
        elif g=="dark": UN().draw(f,t,cam(t,a,b,1.0,1.42,0,0,0,40),eye=ease(P(t,b-.75,b-.45)))
        else:
            if t<EXTRA[4]: CA().draw(f,t,cam(t,a,EXTRA[4],1.15,1.2),EO)
            else: UN().draw(f,t,cam(t,EXTRA[4],END,1.35,1.75,0,0,0,60,[EXTRA[4]]),eye=1.25,beam=(540,980,1),face=1)
else:
    KN=[]; END=en[-1]+1.35; TOT=END+2.7; th=wt("house","to"); pr=wt("prank","prank"); ft=wt("split","first"); EXTRA=[]
    def seg(f,t):
        i=max(k for k in range(len(c)) if t>=c[k]); g=LN[i]["tag"]; a=c[i]; b=c[i+1] if i+1<len(c) else END
        if g=="found": UN().draw(f,t,cam(t,-.4,b,1.0,1.45,0,0,0,50,[wt("found","living")]),eye=1 if not 2.6<t<2.72 else .1,beam=(540+260*math.sin(t*1.6),1000,.9),face=1)
        elif g=="items": IT().draw(f,t,cam(t,a,b,1.0,1.05),[wt("items","blanket")-.05,wt("items","spare")-.05,wt("items","list")-.05])
        elif g=="house": HO().draw(f,t,cam(t,a,b,1.05,1.45,0,110,0,60,[th]),lit=0 if t>th+.05 else 1)
        elif g=="desk": DE().draw(f,t,cam(t,a,b,1.1,1.0))
        elif g in("tape","tape2"): TA().draw(f,t,cam(t,c[TG["tape"]],c[TG["file"]],1.0,1.1),no=wt("tape2","nothing")-.04)
        elif g=="file": FI().draw(f,t,cam(t,a,b,1.0,1.1,punch=[]),dis=wt("file","disconnected")-.03,yr=wt("file","1998")-.03)
        elif g=="lily": BY().draw(f,t,cam(t,a,b,1.0,1.12,0,20,0,60),girl=True,dark=.9); addglow(f,glw,k=.6)
        elif g=="lily2": BY().draw(f,t,cam(t,a,b,1.1,1.26,0,0,40,-120),girl=True,dark=.62,eye=ease(P(t,wt("lily2","under")-.05,wt("lily2","under")+.15)))
        elif g=="prank": FI().draw(f,t,cam(t,a,b,1.04,1.14,punch=[pr]),yr=0,prank=pr-.03)
        elif g=="empty": BY().draw(f,t,cam(t,a,b,1.22,1.05,0,0,-40,0),dark=.42)
        elif g=="split": two(f,t,cam(t,a,b,1.0,1.12,0,0,0,-30,[ft]),1 if t>ft-.03 else 0,1)
        elif g=="line": LI().draw(f,t,cam(t,a,b,1.0,1.14),b=.15+.85*(1 if (t-a)%.62<.34 else 0),lab=wt("line","same")-.03)
        elif g=="desk2": DE().draw(f,t,cam(t,a,b,1.05,1.2),red=.25)
        else: BY().draw(f,t,cam(t,a,END,1.0,1.24,0,30,0,110),girl=True,dark=1.0); addglow(f,glw,k=.55+.45*ease(P(t,a,a+1.6)))
