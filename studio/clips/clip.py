"""python3 clips/clip.py in.mp4 out.mp4 --title "Text in der Mitte 😂" --cam x,y,w,h --game x,y,w,h [--start 0 --end 30] [--subs]
Turns a landscape stream clip into the layout the owner wants for TikTok (example of 27 Dec 2026): face camera on top, one white text box in the middle, the clip below.
cam and game are parts of the source picture, 0 to 1. Look at a frame first and set them by eye. --subs writes German subtitles from the speech.
--keep 1.9-10.2,11.6-20 keeps only these parts (source seconds) and joins them: cut the waiting out. --freeze 2.3: before this second the picture of 2.3 is shown (hides the buttons of a screen recording).
--lines file: own subtitles, one per line "start end text" in source seconds. --layout cam_h,text_y,game_y,game_h (standard 655,835,835,1085; BastiGHG has only a hand camera: 330,415,500,1319). --hide x,y,w,h (pixels) smears a small leftover, e.g. the edge of the hand camera. --even: quiet speech louder, shouting quieter. --suby: lower edge of the subtitles.
Only for footage the streamer allows: see clips/README.md."""
import argparse, subprocess, json, os, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920; FT = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
EM = next((p for p in ("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", "/usr/share/fonts/noto/NotoColorEmoji.ttf") if os.path.exists(p)), None)
a = argparse.ArgumentParser(); a.add_argument("src"); a.add_argument("out"); a.add_argument("--title", required=True); a.add_argument("--cam", default="0,0,.28,.28"); a.add_argument("--game", default="0,0,1,1"); a.add_argument("--start", type=float, default=0); a.add_argument("--end", type=float); a.add_argument("--subs", action="store_true"); a.add_argument("--keep"); a.add_argument("--freeze", type=float); a.add_argument("--hide"); a.add_argument("--even", action="store_true"); a.add_argument("--lines"); a.add_argument("--layout", default="655,835,835,1085"); a.add_argument("--suby", type=int, default=1490); o = a.parse_args(); CAM_H, TEXT_Y, GAME_Y, GAME_H = map(int, o.layout.split(","))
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
        if len(lines) <= 3 and max(width(l, f) for l in lines) <= 960 and not all(is_em(c) or c == "\ufe0f" for c in lines[-1]): break
        fs -= 3
    if len(lines) == 2:
        i = min(range(1, len(ws)), key=lambda i: abs(width(" ".join(ws[:i]), f) - width(" ".join(ws[i:]), f))); lines = [" ".join(ws[:i]), " ".join(ws[i:])]
    lh = int(fs * 1.32); y0 = TEXT_Y - lh * len(lines) // 2 - 6
    for i, l in enumerate(lines): w = width(l, f); d.rounded_rectangle((W / 2 - w / 2 - 30, y0 + i * lh - (0 if i else 8), W / 2 + w / 2 + 30, y0 + (i + 1) * lh + 8), 18, fill="white")
    for i, l in enumerate(lines):
        x = W / 2 - width(l, f) / 2
        for c in l:
            if c == "\ufe0f": continue
            if is_em(c) and EM: e = Image.new("RGBA", (136, 128)); ImageDraw.Draw(e).text((0, 0), c, font=ImageFont.truetype(EM, 109), embedded_color=True); e = e.crop(e.getbbox()).resize((int(fs * 1.02),) * 2, Image.LANCZOS); im.alpha_composite(e, (int(x + fs * .06), int(y0 + i * lh + (lh - fs) / 2 + fs * .04))); x += fs * 1.12
            else: d.text((x, y0 + i * lh + lh / 2), c, font=f, fill="black", anchor="lm"); x += f.getlength(c)
    im.save(path)
K = [tuple(float(v) for v in k.split("-")) for k in o.keep.split(",")] if o.keep else [(o.start, end)]
def out_t(t):  # source second -> second in the result
    n = 0
    for a0, b0 in K:
        if t <= b0: return n + max(0, t - a0)
        n += b0 - a0
    return n
def join(T):  # the kept parts as one file
    f = []; n = len(K)
    for i, (a0, b0) in enumerate(K):
        fr = o.freeze if o.freeze and a0 < o.freeze < b0 else None; v0 = fr or a0
        f.append("[0:v]fps=30,trim=%.3f:%.3f,setpts=PTS-STARTPTS%s[v%d]" % (v0, b0, ",tpad=start_mode=clone:start_duration=%.3f" % (fr - a0) if fr else "", i))
        f.append("[0:a]atrim=%.3f:%.3f,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=%.3f:d=0.03[a%d]" % (a0, b0, b0 - a0 - .03, i))
    f.append("".join("[v%d][a%d]" % (i, i) for i in range(n)) + "concat=n=%d:v=1:a=1[v][a]" % n)
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", o.src, "-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "10", "-c:a", "pcm_s16le", T + "/j.mov"]); return T + "/j.mov"
def subs(path):
    ts = lambda s: "%d:%02d:%05.2f" % (s // 3600, s // 60 % 60, s % 60); E = []
    if o.lines:
        for l in open(o.lines, encoding="utf-8"):
            if l.strip(): a0, b0, t = l.strip().split(" ", 2); E.append("Dialogue: 0,%s,%s,S,,0,0,0,,%s" % (ts(out_t(float(a0))), ts(out_t(float(b0))), t))
    else:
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
        for i, g in enumerate(G): e = min(g[-1][2] + .35, G[i + 1][0][1] if i + 1 < len(G) else 1e9); E.append("Dialogue: 0,%s,%s,S,,0,0,0,,%s" % (ts(g[0][1]), ts(max(e, g[0][1] + .2)), " ".join(v[0] for v in g).replace("{", "(").replace("}", ")")))
    open(path, "w").write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV\nStyle: S,Inter Black,78,&H00FFFFFF,&H00000000,&H64000000,0,1,7,2,2,90,150,%d\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" % (H - o.suby) + "\n".join(E) + "\n"); print("SUBTITLES (check every line):"); print("\n".join(e.split(",,")[-1] for e in E))
with tempfile.TemporaryDirectory() as T:
    if o.keep: P = o.src; J = join(T); o.src = J; o.start = 0; L = sum(b0 - a0 for a0, b0 in K)
    box(o.title, T + "/t.png"); v = "[0:v]" + ("delogo=x=%s:y=%s:w=%s:h=%s," % tuple(o.hide.split(",")) if o.hide else "") + "split=3[a][b][c];[c]%s,gblur=sigma=26,eq=brightness=-.12[bg];[a]%s[cam];[b]%s[game];[bg][cam]overlay=0:0[x];[x][game]overlay=0:%d[y];[y][1:v]overlay=0:0" % (crop(o.game, W, H), crop(o.cam, W, CAM_H), crop(o.game, W, GAME_H), GAME_Y)
    if o.subs or o.lines: subs(T + "/s.ass"); v += ",ass=%s/s.ass" % T
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(o.start), "-t", str(L), "-i", o.src, "-i", T + "/t.png", "-filter_complex", v + ",fps=30,format=yuv420p[v]", "-map", "[v]", "-map", "0:a?", "-af", ("acompressor=threshold=-38dB:ratio=3.5:attack=8:release=220:makeup=12dB," if o.even else "") + "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-maxrate", "9M", "-bufsize", "18M", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-map_metadata", "-1", o.out])
print(o.out, round(L, 1), "s", os.path.getsize(o.out) // 1024, "KB")
