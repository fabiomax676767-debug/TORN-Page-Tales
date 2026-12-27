"""python3 clips/clip.py in.mp4 out.mp4 --title "Text in der Mitte 😂" --cam x,y,w,h --game x,y,w,h [--start 0 --end 30] [--subs]
Turns a landscape stream clip into the layout the owner wants for TikTok (example of 27 Dec 2026): face camera on top, one white text box in the middle, the clip below.
cam and game are parts of the source picture, 0 to 1. Look at a frame first and set them by eye. --subs writes German subtitles from the speech.
Only for footage the streamer allows: see clips/README.md."""
import argparse, subprocess, json, os, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920; CAM_H = 655; GAME_Y = 835; FT = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
EM = next((p for p in ("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", "/usr/share/fonts/noto/NotoColorEmoji.ttf") if os.path.exists(p)), None)
a = argparse.ArgumentParser(); a.add_argument("src"); a.add_argument("out"); a.add_argument("--title", required=True); a.add_argument("--cam", default="0,0,.28,.28"); a.add_argument("--game", default="0,0,1,1"); a.add_argument("--start", type=float, default=0); a.add_argument("--end", type=float); a.add_argument("--subs", action="store_true"); o = a.parse_args()
p = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", o.src])); sw, sh = p["streams"][0]["width"], p["streams"][0]["height"]; end = min(o.end or 1e9, float(p["format"]["duration"])); L = end - o.start
is_em = lambda c: ord(c) >= 0x1F000 or 0x2600 <= ord(c) <= 0x27BF
def crop(r, tw, th):  # largest part of r with the shape tw:th, centred, in even pixels
    x, y, w, h = [float(v) for v in r.split(",")]; x, y, w, h = x * sw, y * sh, w * sw, h * sh; k = tw / th
    if w / h > k: n = h * k; x += (w - n) / 2; w = n
    else: n = w / k; y += (h - n) / 2; h = n
    return "crop=%d:%d:%d:%d,scale=%d:%d:flags=lanczos" % (int(w) // 2 * 2, int(h) // 2 * 2, int(x), int(y), tw, th)
def box(txt, path, fs=80):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def width(s, f): return sum(f.size * 1.12 if is_em(c) else f.getlength(c) for c in s if c != "\ufe0f")
    while True:  # at most three lines, balanced
        f = ImageFont.truetype(FT, fs); ws = txt.split(); lines = [""]
        for w in ws:
            t = (lines[-1] + " " + w).strip()
            if width(t, f) <= 880 or not lines[-1]: lines[-1] = t
            else: lines.append(w)
        if len(lines) <= 3 and max(width(l, f) for l in lines) <= 960: break
        fs -= 3
    if len(lines) == 2:
        i = min(range(1, len(ws)), key=lambda i: abs(width(" ".join(ws[:i]), f) - width(" ".join(ws[i:]), f))); lines = [" ".join(ws[:i]), " ".join(ws[i:])]
    lh = int(fs * 1.32); y0 = GAME_Y - lh * len(lines) // 2 - 6
    for i, l in enumerate(lines): w = width(l, f); d.rounded_rectangle((W / 2 - w / 2 - 30, y0 + i * lh - (0 if i else 8), W / 2 + w / 2 + 30, y0 + (i + 1) * lh + 8), 18, fill="white")
    for i, l in enumerate(lines):
        x = W / 2 - width(l, f) / 2
        for c in l:
            if c == "\ufe0f": continue
            if is_em(c) and EM: e = Image.new("RGBA", (136, 128)); ImageDraw.Draw(e).text((0, 0), c, font=ImageFont.truetype(EM, 109), embedded_color=True); e = e.crop(e.getbbox()).resize((int(fs * 1.02),) * 2, Image.LANCZOS); im.alpha_composite(e, (int(x + fs * .06), int(y0 + i * lh + (lh - fs) / 2 + fs * .04))); x += fs * 1.12
            else: d.text((x, y0 + i * lh + lh / 2), c, font=f, fill="black", anchor="lm"); x += f.getlength(c)
    im.save(path)
def subs(path):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); from vox import asr_, hear, sf; import numpy as np
    wav = path + ".wav"; subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(o.start), "-t", str(L), "-i", o.src, "-ac", "1", "-ar", "16000", wav]); x, sr = sf.read(wav, dtype="float32"); r = asr_("de"); W_ = []
    for a0 in range(0, int(len(x) / sr) + 1, 20):
        q = x[a0 * sr:(a0 + 20) * sr]
        if len(q) < sr * .4: continue
        z = hear(r, np.concatenate([q, np.zeros(sr // 3, np.float32)]), sr)
        for tk, ts in zip(z.tokens, z.timestamps):
            if tk.startswith((" ", "▁")) or not W_: W_.append([tk.strip(" ▁"), a0 + ts, a0 + ts + .25])
            else: W_[-1][0] += tk; W_[-1][2] = a0 + ts + .2
    G = []
    for w in W_:
        if G and len(G[-1]) < 4 and w[1] - G[-1][-1][2] < .6 and len(" ".join(v[0] for v in G[-1])) + len(w[0]) < 18 and G[-1][-1][0][-1:] not in ".?!": G[-1].append(w)
        else: G.append([w])
    ts = lambda s: "%d:%02d:%05.2f" % (s // 3600, s // 60 % 60, s % 60); E = []
    for i, g in enumerate(G): e = min(g[-1][2] + .35, G[i + 1][0][1] if i + 1 < len(G) else 1e9); E.append("Dialogue: 0,%s,%s,S,,0,0,0,,%s" % (ts(g[0][1]), ts(max(e, g[0][1] + .2)), " ".join(v[0] for v in g).replace("{", "(").replace("}", ")")))
    open(path, "w").write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV\nStyle: S,Inter Black,78,&H00FFFFFF,&H00000000,&H64000000,0,1,7,2,2,90,150,430\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + "\n".join(E) + "\n"); print("SUBTITLES (check every line):"); print("\n".join(e.split(",,")[-1] for e in E))
with tempfile.TemporaryDirectory() as T:
    box(o.title, T + "/t.png"); v = "[0:v]split=3[a][b][c];[c]%s,gblur=sigma=26,eq=brightness=-.12[bg];[a]%s[cam];[b]%s[game];[bg][cam]overlay=0:0[x];[x][game]overlay=0:%d[y];[y][1:v]overlay=0:0" % (crop(o.game, W, H), crop(o.cam, W, CAM_H), crop(o.game, W, H - GAME_Y), GAME_Y)
    if o.subs: subs(T + "/s.ass"); v += ",ass=%s/s.ass" % T
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(o.start), "-t", str(L), "-i", o.src, "-i", T + "/t.png", "-filter_complex", v + ",fps=30,format=yuv420p[v]", "-map", "[v]", "-map", "0:a?", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "9M", "-bufsize", "18M", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-map_metadata", "-1", o.out])
print(o.out, round(L, 1), "s", os.path.getsize(o.out) // 1024, "KB")
