"""python3 eleven/check_story.py <story-folder>   Before credits are spent: do the prompts in TAKES hold exactly the words of the script, are title and tags short enough, and about how long will the film be?"""
import sys,re,os,importlib.util
S=os.path.abspath(sys.argv[1]); s=importlib.util.spec_from_file_location("story",S+"/story.py"); st=importlib.util.module_from_spec(s); s.loader.exec_module(st)
RATE={"N":13.0,"E":10.4,"A":14.3}  # letters per second of the untouched takes of Der Aufzug part 1; others: 13
n=lambda w:re.sub(r"[^a-zäöüß]","",w.lower()); T=getattr(st,"TAKES",{}); ok=True; tot=.1; cost=0
for r in st.ROLES:
    a=[n(w) for l in st.P1 if l[0]==r for w in l[1].split()]; b=[n(w) for w in re.sub(r"\[[^\]]*\]"," ",T.get(r,"")).split()]; cost+=len(T.get(r,""))
    if T and a!=b: ok=False; print("TAKE",r,"does not match:",next(((i,x,y) for i,(x,y) in enumerate(zip(a+['-'],b+['-'])) if x!=y),None))
for who,txt,p,tag in st.P1: tot+=len(txt)/RATE.get(who,13)/st.TEMPO.get(tag,st.TEMPO.get(who,1.08))+p
tags=[l[3] for l in st.P1]; miss=set(tags)^set(getattr(st,"SHOTS",dict.fromkeys(tags)))
if len(set(tags))<len(tags) or miss: ok=False; print("tags twice or without a shot:",miss)
for t in [st.META["titles"][0],getattr(st,"NOVOTE",{}).get("title","")]:
    if len(t)>100 or (t and "elevenlabs.io" not in t): ok=False; print("title:",len(t),t)
print("OK" if ok else "PROBLEM",os.path.basename(S),"| about",round(tot),"s |",sum(len(l[1].split()) for l in st.P1),"words | about",cost,"letters in the prompts | title",len(st.META["titles"][0]))
