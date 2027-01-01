# Runs inside audio.py. Happy New Year tune, ding, a very long stare, slap, silence, sad trombone.
HERE_=os.path.dirname(os.path.dirname(STORY)); exec(open(os.path.join(HERE_,"synth.py")).read())
end=T["total"]; mu=pts([(0,1),(2.85,1),(2.9,0),(3.6,.8),(8.3,.8),(end,.9)]); ht=pts([(0,.9),(2.85,.9),(2.9,0),(end,0)])
for i,(a,s) in enumerate(((0,"C5"),(.2,"E5"),(.4,"G5"),(.6,"C6"),(.9,"G5"),(1.1,"C6"),(1.4,"E5"),(1.6,"G5"),(1.8,"C6"),(2.1,"E6"),(2.4,"C6"))): box(.05+a,s,.24,1.6); pizz(.05+a,("C3","G3")[i%2],.2)
pads(0,2.8,("C3","G3","E4"),.10,.05,.2,2400); [match(x) for x in(.5,1.3,2.0)]; shimmer(.3,.07)
bell(2.75,.2); tone(2.75,.5,(1318,1661),.07); slide(2.95,.55,.2); slap(3.5,.2)
[(hit(3.75+i*.36,.9),add(fx,sub(44,.8),3.75+i*.36,.5)) for i in range(3)]; pads(4.9,6.9,("E2","F2","B2"),.10,.6,.1,500); heart(5.1,6.9,.3,.8,80); add(fx,sub(38,2.2),4.9,.7)
n=int(2*SR); p=np.arange(n)/SR; add(fx,lp(nz(n),340)*(.25+.75*np.clip(np.sin(2*np.pi*23*p),0,1)**2)*np.minimum(1,p*2),4.9,.22)
n=int(.9*SR); p=np.arange(n)/SR; k=p/.9; q=np.cumsum(np.interp(k,[0,.25,.6,1],[240,420,360,200]))/SR; add(fx,sum(np.sin(2*np.pi*q*m)/m**.8 for m in range(1,8))*np.sin(np.pi*k)**.6,5.9,.22)
whoosh(6.95,.5,.5,200,2600); hit(7.3,1.3); slap(7.3,.8); rip(7.42,.3); whoosh(7.6,.6,.4); pizz(8.2,"C3",.2)
def horn(at,L,f0,f1,g=.2): n=int(L*SR); p=np.arange(n)/SR; k=p/L; f=np.interp(k,[0,.12,.6,1],[f0*.97,f0,f0,f1])*(1+.012*np.sin(2*np.pi*5.5*p)*(k>.3)); q=np.cumsum(f)/SR; y=sum(np.sin(2*np.pi*q*m)/m**1.05 for m in range(1,12)); add(fx,lp(y,1500)*np.minimum(1,np.minimum(p*25,(L-p)*9)),at,g)
horn(8.95,.42,233,233); horn(9.42,.42,220,220); horn(9.89,.42,208,208); horn(10.36,1.4,196,174,.24)
[scratch(x,x+.12,.07) for x in(8.6,9.3,10.1,10.9,11.5)]
fx*=.75; dr=mus/.05*1.05
