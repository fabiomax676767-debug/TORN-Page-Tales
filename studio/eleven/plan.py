"""python3 eleven/plan.py <story-folder> <status.json> ROLE=voice_id ...   Turns the word times ElevenLabs returns (creative_get_flow_run_status, saved to a file) into a cut plan plan.json: for every line of story.py the piece of the take, tempo, place and word times. Two roles with the same voice: N=<id>#1 G=<id>#2, in the order of the status file; the words must match, so a mix-up stops with an error."""
import sys,json,re,importlib.util,os
S=os.path.abspath(sys.argv[1]); M=json.load(open(sys.argv[2]))["media"]; V=dict(a.split("=") for a in sys.argv[3:]); O=os.environ.get("STUDIO_BUILD","/home/claude/build")+"/"+os.path.basename(S)+"/"
s=importlib.util.spec_from_file_location("story",S+"/story.py"); st=importlib.util.module_from_spec(s); s.loader.exec_module(st)
n=lambda w:re.sub(r"[^a-zäöüß]","",w.lower()); W={}
for r,v in V.items():
    v,_,k=v.partition("#"); w=[m for m in M if m["voice"]["voice_id"]==v][int(k or 1)-1]["words"]; o=[]; tag=False
    for q in w:
        if q["text"].startswith("["): tag=True
        if not tag: o.append(q)
        if q["text"].endswith("]"): tag=False
    W[r]=o
P=[]; t=.10; i={r:0 for r in W}
for who,txt,p,tag in st.P1:
    ws=txt.split(); q=W[who][i[who]:i[who]+len(ws)]; i[who]+=len(ws); assert [n(a["text"]) for a in q]==[n(w) for w in ws],(txt,q)
    sg=[[q[0]["start"]-.04,q[0]["end"]+.05]]; own=[0]
    for x,y in zip(q,q[1:]):  # a gap inside a line is cut down to .13 seconds
        if y["start"]-x["end"]>.15: sg.append([y["start"]-.04,y["end"]+.05])
        else: sg[-1][1]=y["end"]+.05
        own.append(len(sg)-1)
    sp=st.TEMPO.get(tag,st.TEMPO.get(who,1.08)); off=[]; L=0
    for x,y in sg: off.append(L-x); L+=y-x+.03
    d=(L-.03)/sp; f=lambda x,k:round(t+(x+off[k])/sp,3)
    P.append(dict(who=who,tag=tag,text=txt,sg=[[round(x,3),round(y,3)] for x,y in sg],sp=sp,start=round(t,3),end=round(t+d,3),words=[[w,f(k["start"],j),f(k["end"],j)] for w,k,j in zip(ws,q,own)])); t+=d+p
json.dump(dict(dur=round(t,3),lines=P),open(O+"plan.json","w"),ensure_ascii=False); print("total",round(t,2)); print(json.dumps([[p["who"],p["tag"],p["sg"],p["sp"],p["start"],p["end"]] for p in P],separators=(",",":")))
