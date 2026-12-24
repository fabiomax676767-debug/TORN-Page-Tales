# Runs inside audio.py. Must define mu (pulse level), ht (hi-hat level) and dr (drone); may add effects to fx and phone-hiss ranges to PH.
for a in T["cuts"]: flip(a,.085)
if part=="1":
    mu=pts([(0,.75),(C("call"),.12),(C("desk2"),.45),(C("addr"),.10),(C("house"),.30),(wt("house","because"),.75),(C("room98"),.12),(C("paint"),.55),(E("paint")-.45,.0),(C("police"),1.0),(C("flash"),.65),(C("call2"),.35),(C("eyes"),.05),(C("desk4"),1.0),(E("desk4")+.05,.0),(C("stay"),.0),(wt("stay","do"),.35),(END,.7),(T["total"]-.6,.3)])
    ht=pts([(0,.5),(C("call"),0),(C("police"),1),(C("flash"),0),(C("desk4"),1),(E("desk4"),0)])
    dr=low*pts([(0,.30),(C("call"),.75),(C("desk2"),.35),(C("addr"),.8),(C("house"),.4),(C("room98"),.85),(C("paint"),.4),(C("call2"),.7),(C("eyes"),1.1),(C("desk4"),.5),(C("dark"),.75),(C("stay"),.0),(wt("stay","do"),1.25),(END,.4),(T["total"],.2)])+.35*pad*pts([(0,.2),(C("room98"),.6),(C("paint"),.15),(T["total"],.1)])
    hit(.02,.55); hit(wt("hook","own"),.8); click(wt("desk","clicks")+.05,.5); tone(wt("desk","clicks")+.12,.16,(1000,),.05); hit(C("call"),.35); [slap(x_,.4) for x_ in(W[TG["addr"]][0][1]-.02,W[TG["addr"]][1][1]-.02)]; hit(wt("house","dropped"),.9); click(wt("house","alone"),.6); hit(wt("house","alone")+.02,.9); hit(W[TG["paint"]][-1][1],.8); scratch(S("paint")+.3,wt("paint","ago"),.05)
    a=C("police"); q=np.arange(int((C("flash")-a)*SR))/SR; sir=np.sin(2*np.pi*(760*q+ (170/(2*np.pi*.55))*np.sin(2*np.pi*.55*q)*1.0)); add(fx,bp(sir,500,1500)*np.minimum(1,q*1.5)*(q[::-1]>0)*np.minimum(1,q[::-1]*2),a,.032)
    for tg in("flash","stay"): sq(S(tg)-.16); sq(E(tg)+.04)
    riser(C("desk4")+.2,wt("desk4","under"),.30); hit(wt("desk4","under"),1.0)
    [tick(S("dark")+.05+.5*i,.10+.018*i) for i in range(int((C("stay")-S("dark"))/.5))]; heart(S("dark"),C("stay")-.1,.25,.75,92); riser(C("stay")-.72,C("stay")-.02,.35)
    hit(wt("stay","do")-.03,1.25); tone(wt("stay","do")-.02,1.6,(1244.5,1318.5,1480),.05); heart(E("stay"),END,.5,.5,100); rip(END,.5); hit(END+.45,.9)
    PH=[(C("call"),C("desk2")),(C("addr"),C("house")),(C("room98"),C("paint")),(C("call2"),C("desk4"))]
else:
    mu=pts([(0,.85),(C("house"),.55),(wt("house","to",0),.0),(C("desk"),.35),(C("tape"),.5),(wt("tape2","nothing"),.0),(C("file"),.55),(C("lily"),.0),(C("lily2"),.12),(C("prank"),.6),(E("prank")-.35,.0),(C("split"),.55),(wt("split","first"),.0),(C("line"),1.0),(C("desk2"),.35),(E("desk2"),.0)])
    ht=pts([(0,.7),(C("house"),0),(C("line"),1),(C("desk2"),0)])
    dr=low*pts([(0,.5),(C("house"),.6),(wt("house","to",0),1.1),(C("desk"),.3),(C("tape"),.45),(wt("tape2","nothing"),.9),(C("file"),.45),(C("lily"),.12),(C("lily2"),.8),(C("prank"),.5),(C("empty"),.5),(C("split"),.8),(wt("split","first"),1.25),(C("line"),.4),(C("desk2"),.6),(E("desk2")+.1,.0)])
    hit(.02,.7); hit(wt("found","living"),.9); [slap(wt("items",z)-.05,.42) for z in("blanket","spare","list")]; hit(wt("house","to",0),1.0); click(wt("house","to",0)+.05,.5)
    hit(wt("tape2","nothing")-.04,.9); slap(wt("tape2","nothing")-.04,.4); slap(wt("file","disconnected")-.03,.5); slap(wt("file","1998")-.03,.5); hit(wt("file","1998")-.02,.6); hit(wt("lily2","under")-.03,1.0); slap(wt("prank","prank")-.03,.7); hit(wt("prank","prank")-.03,.8)
    click(wt("prank","hung")+.2,.7); [tone(E("prank")+.02+.0+i*.42,.24,(480,620),.055) for i in range(3)]
    hit(C("empty"),.5); hit(wt("split","first")-.03,1.2); riser(C("split")+1.5,wt("split","first")-.05,.28)
    a=C("line"); 
    while a<C("desk2")-.05: tone(a,.30,(1046,1318),.06); a+=.62
    hit(wt("line","same")-.03,.9); heart(C("desk2"),E("desk2")+.6,.35,.55,96)
    for i,f in enumerate((349.2,440,523.3,587.3,698.5)): pass
    a=C("thanks")-.1
    for i,(tm,fs) in enumerate(((0,(174.6,261.6,349.2,440)),(1.55,(146.8,233.1,349.2,466.2)),(3.1,(174.6,261.6,440,523.3)))):
        for j,f in enumerate(fs): add(fx,pluck(f,3.2)*.8,a+tm+j*.09,.10)
    n=int((T["total"]-a)*SR); q=np.arange(n)/SR; add(fx,lp(sum(np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.003*q) for f in(174.6,220,261.6,349.2)),1400)*np.minimum(1,q/1.2),a,.020)
    def lilt(at,ns):
        for i,f in enumerate(ns): add(fx,pluck(f,2.4),at+i*.42,.055)
    lilt(C("lily")+.1,(440,523.3,587.3,523.3,440,349.2,440,392)); lilt(C("empty")+.3,(440,349.2,293.7,277.2)); rip(END,.45)
    PH=[(C("thanks"),END)]
