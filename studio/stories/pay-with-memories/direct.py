# 3D story: the pictures come from world.js in this folder, drawn by world3d/kit.js.
sys.path.insert(0,os.path.join(ROOT,"world3d")); from stage import Stage
END=en[-1]+2.6; TOT=END+2.6; EXTRA=[]
_e={k:[round(f(i/60),3) for i in range(int(TOT*60))] for k,f in((k,envl(k)) for k in story.ROLES if k!="N")}
_st=Stage(STORY,dict(tags=[l["tag"] for l in LN],tag=TG,cut=c,st=st,en=en,words=WD,env=_e,end=END,alias=ALIAS))
def seg(f,t): f[:]=_st.frame(t)
