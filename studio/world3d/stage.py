"""Runs a 3D story in headless Chrome and hands its frames to render.py. Use in direct.py: stage=Stage(STORY,timeline); f[:]=stage.frame(t)."""
import http.server, threading, os, base64, json, functools, numpy as np, cv2
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); BUILD=os.environ.get("STUDIO_BUILD","/home/claude/build")
class Stage:
    def __init__(s,story,timeline):
        roots={"three":BUILD+"/three/node_modules/three","fonts":BUILD+"/fonts","world3d":HERE,"story":story}
        class Q(http.server.SimpleHTTPRequestHandler):
            extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,".js":"text/javascript"}
            def translate_path(q,p): a=p.split("?")[0].strip("/").split("/",1); return os.path.join(roots.get(a[0],"/nonexistent"),a[1] if len(a)>1 else "")
            def log_message(q,*a): pass
        s.srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),Q); threading.Thread(target=s.srv.serve_forever,daemon=True).start()
        s.pw=sync_playwright().start(); s.br=s.pw.chromium.launch(args=["--use-angle=swiftshader","--use-gl=angle","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); s.pg=s.br.new_page(viewport={"width":1080,"height":1920}); s.err=[]
        s.pg.on("pageerror",lambda e:s.err.append(str(e))); s.pg.on("console",lambda m:s.err.append(m.text) if m.type=="error" else None)
        s.pg.goto(f"http://127.0.0.1:{s.srv.server_address[1]}/world3d/page.html"); s.pg.evaluate("t=>{window.T=t}",timeline)
        try: s.pg.wait_for_function("window.ready===true",timeout=60000)
        except Exception: raise SystemExit("3D page did not start: "+" | ".join(s.err[:5]))
    def frame(s,t): return cv2.imdecode(np.frombuffer(base64.b64decode(s.pg.evaluate("t=>window.shootFrame(t)",t).split(",",1)[1]),np.uint8),1)
