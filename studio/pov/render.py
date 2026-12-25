"""python3 pov/render.py <story-folder> [t1 t2 ...] | range=a,b    First-person films. With times: contact sheet test1.jpg. With range: one silent piece. Without: writes the timeline only."""
import sys, os, json, math, base64, subprocess, http.server, threading, importlib.util, numpy as np, soundfile as sf, cv2
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); BUILD=os.environ.get("STUDIO_BUILD","/home/claude/build"); STORY=os.path.abspath(sys.argv[1]); OUT=BUILD+"/"+os.path.basename(STORY)+"/"; FPS=30
_s=importlib.util.spec_from_file_location("story",STORY+"/story.py"); story=importlib.util.module_from_spec(_s); _s.loader.exec_module(story)
D=json.load(open(OUT+"v1.json")); L=D["lines"]; st=[l["start"] for l in L]; en=[l["end"] for l in L]; end=round(D["dur"],3)
def env(k):
    x,sr=sf.read(OUT+f"v1_{k}.wav",dtype="float32"); h=sr//60; e=np.array([np.abs(x[i:i+h]).max() for i in range(0,len(x),h)]); return [round(float(v)**.8,2) for v in e/max(e.max(),1e-6)]
T=dict(lines=L,tag={l["tag"]:i for i,l in enumerate(L)},tags={l["tag"]:i for i,l in enumerate(L)},c=st,st=st,en=en,words=[l["words"] for l in L],end=end,total=end,cuts=[],env={k:env(k) for k in story.ROLES},colors={k:v["caption"] for k,v in story.ROLES.items()})
json.dump({k:v for k,v in T.items() if k!="env"},open(OUT+"tl1.json","w"))
arg=sys.argv[2:]
if not arg: print("total",end); raise SystemExit
roots={"three":BUILD+"/three/node_modules/three","fonts":BUILD+"/fonts","pov":HERE,"story":STORY}
class Q(http.server.SimpleHTTPRequestHandler):
    extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,".js":"text/javascript"}
    def translate_path(q,p): a=p.split("?")[0].strip("/").split("/",1); return os.path.join(roots.get(a[0],"/nonexistent"),a[1] if len(a)>1 else "")
    def log_message(q,*a): pass
srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start()
pw=sync_playwright().start(); br=pw.chromium.launch(args=["--use-angle=swiftshader","--use-gl=angle","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); pg=br.new_page(viewport={"width":1080,"height":1920}); err=[]
pg.on("pageerror",lambda e:err.append(str(e))); pg.on("console",lambda m:err.append(m.text) if m.type in("error","warning") else None)
pg.add_init_script("window.T="+json.dumps(T)); pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/pov/pov.html")
try: pg.wait_for_function("window.ready===true",timeout=90000)
except Exception: raise SystemExit("page did not start: "+" | ".join(err[:6]))
def jpg(t):
    try: return base64.b64decode(pg.evaluate("t=>window.shootFrame(t)",t).split(",",1)[1])
    except Exception as e: raise SystemExit(str(e)[:900]+" | "+" | ".join(err[:5]))
if arg[0].startswith("range="):
    a,b=[float(x) for x in arg[0][6:].split(",")]; i0,i1=round(a*FPS),min(round(b*FPS),math.ceil(end*FPS)); o=OUT+f"video1_{i0:05d}.mp4"; tmp=OUT+f"tmp1_{i0:05d}.mp4"
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-vf","scale=in_range=pc:out_range=tv,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","16","-r",str(FPS),"-video_track_timescale","15360",tmp],stdin=subprocess.PIPE)
    for i in range(i0,i1): ff.stdin.write(jpg(i/FPS))
    ff.stdin.close(); ff.wait()==0 and os.replace(tmp,o)
else:
    import time; ts=[float(x) for x in arg if "=" not in x]; F=[]; t0=time.time()
    for t in ts:
        f=cv2.imdecode(np.frombuffer(jpg(t),np.uint8),1); F.append(f)
        if len(ts)==1: cv2.imwrite(OUT+"one.jpg",f)
    print("s/frame",round((time.time()-t0)/len(ts),2)); n=min(6,len(ts)); k=next((int(x[2:]) for x in arg if x.startswith("w=")),360); h=k*16//9; S=np.zeros((h*math.ceil(len(F)/n),k*n,3),np.uint8)
    for i,f in enumerate(F): S[i//n*h:i//n*h+h,i%n*k:i%n*k+k]=cv2.resize(f,(k,h),interpolation=cv2.INTER_AREA)
    cv2.imwrite(OUT+"test1.jpg",S,[1,90])
print("\n".join(dict.fromkeys(err[:4]))); br.close(); pw.stop()
