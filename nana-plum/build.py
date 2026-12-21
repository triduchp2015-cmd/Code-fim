#!/usr/bin/env python3
"""Dựng Short hoàn chỉnh (hình + lời thoại + phụ đề) từ một file tập phim JSON.
  python build.py episodes/001-kraken.json                  # tiếng Anh, giọng tạm flite
  python build.py episodes/001-kraken.json --tts edge       # giọng tự nhiên (pip install edge-tts)
  python build.py episodes/001-kraken.json --tts edge --lang vi
  python build.py episodes/001-kraken.json --voices giong/  # giọng tự thu: 01.wav, 02.wav...
  python build.py episodes/001-kraken.json --stills 1,5,9   # chỉ xuất ảnh thử
"""
import argparse, base64, json, os, re, subprocess, sys, wave
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from pathlib import Path
import numpy as np
ROOT, SR, FPS = Path(__file__).resolve().parent, 48000, 30
FLITE = {"narrator": ("rms", "atempo=1.06"), "nana": ("slt", "asetrate=16000*1.07,aresample=48000,atempo=0.95"), "captain": ("awb", "asetrate=16000*0.88,aresample=48000,atempo=1.2"), "scientist": ("awb", "asetrate=16000*1.1,aresample=48000")}
EDGE = {"en": {"narrator": "en-GB-RyanNeural", "nana": "en-GB-SoniaNeural", "captain": "en-GB-ThomasNeural", "scientist": "en-US-ChristopherNeural"},
        "vi": {"narrator": "vi-VN-NamMinhNeural", "nana": "vi-VN-HoaiMyNeural", "captain": "vi-VN-NamMinhNeural", "scientist": "vi-VN-NamMinhNeural"}}
TONE = {"narrator": ("+6%", "-2Hz"), "nana": ("-6%", "-6Hz"), "captain": ("+12%", "-10Hz"), "scientist": ("+14%", "+12Hz")}
PIPER = {"narrator": "en_GB-alan-medium", "nana": "en_GB-cori-high", "captain": "en_GB-northern_english_male-medium", "scientist": "en_US-joe-medium"}

def run(*a): subprocess.run([str(x) for x in a], check=True)
def ff(*a): run("ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *a)
def load(p):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    loud = np.where(np.abs(x) > .012)[0]
    x = x[max(0, loud[0]-500):loud[-1]+1500] if len(loud) else x
    rms = np.sqrt(np.mean(x[np.abs(x) > .02]**2)) if len(loud) else 1
    return np.tanh(x*.17/rms)

def speak(i, line, a, tmp):
    if a.voices:
        f = next((p for p in sorted(Path(a.voices).glob(f"{i:02d}.*"))), None)
        if not f: sys.exit(f"Thiếu file giọng {i:02d}.wav trong {a.voices}")
        return load(f)
    text = line[a.lang]
    if a.tts == "edge":
        out = tmp/f"v{i:02d}.mp3"
        run(sys.executable, "-m", "edge_tts", "--voice", EDGE[a.lang][line["who"]], f"--rate={TONE[line['who']][0]}", f"--pitch={TONE[line['who']][1]}", "--text", text, "--write-media", out)
        return load(out)
    if a.tts == "piper":
        out = tmp/f"v{i:02d}.wav"; run(sys.executable, "-m", "piper", "-m", PIPER[line["who"]], "-f", out, "--", text); return load(out)
    if a.lang != "en": sys.exit("Giọng flite chỉ có tiếng Anh. Tiếng Việt: dùng --tts edge hoặc --voices.")
    v, fx = FLITE[line["who"]]; txt = tmp/f"v{i:02d}.txt"; txt.write_text(text)
    out = tmp/f"v{i:02d}.wav"; ff("-f", "lavfi", "-i", f"flite=textfile={os.path.relpath(txt)}:voice={v}", "-af", fx, out); return load(out)

def chunks(text):
    cur = []
    for w in text.split():
        cur.append(w)
        if len(cur) == 3 or len(" ".join(cur)) >= 12 or re.search(r"[.!?,]$", w): yield " ".join(cur); cur = []
    if cur: yield " ".join(cur)

def timeline(ep, a, tmp):
    lines = [l for s in ep["scenes"] for l in s["lines"]]
    with ThreadPoolExecutor(4) as ex: voices = list(ex.map(lambda q: speak(q[0]+1, q[1], a, tmp), enumerate(lines)))
    tl, placed = layout(ep, a, voices, 0)
    if "target" in ep:  # kéo giãn khoảng nghỉ cuối mỗi cảnh cho khớp độ dài mong muốn (vd. 175 giây)
        extra = max(-.25, min(3., (ep["target"]-tl["dur"])/len(ep["scenes"])))
        tl, placed = layout(ep, a, voices, extra)
    return tl, placed

def layout(ep, a, voices, extra):
    T, k, tl, placed = 0.0, 0, {"scenes": [], "captions": [], "lines": []}, []
    for s in ep["scenes"]:
        sc = {"id": s["id"], "t0": T, "lines": [], "sfx": s.get("sfx", []), "opt": s.get("opt", {})}; T += .12
        for l in s["lines"]:
            x = voices[k]; d = len(x)/SR; sc["lines"].append({"who": l["who"], "t0": T, "t1": T+d}); placed.append((T, l["who"], x))
            tl["lines"].append({"t0": T, "t1": T+d, "who": l["who"], "en": l["en"], "vi": l["vi"]})
            parts = list(chunks(l[a.lang])); W = [len(p)+3 for p in parts]; u = T
            for p, w in zip(parts, W):
                e = u + d*w/sum(W); tl["captions"].append({"t0": u, "t1": e, "text": re.sub(r"[.,]$", "", p), "who": l["who"]}); u = e
            T += d+.2; k += 1
        T = round((T+max(.1, s.get("tail", .3)+extra))*FPS)/FPS; sc["t1"] = T; tl["scenes"].append(sc)
    tl["dur"] = T; n = int(T*FPS)+1; tl["mouth"] = {}
    for who in ("nana", "captain", "scientist"):
        m = np.zeros(n)
        for t, w, x in placed:
            if w == who:
                for f in range(int(t*FPS), min(n, int((t+len(x)/SR)*FPS)+1)):
                    i = int((f/FPS-t)*SR); seg = x[max(0, i):max(0, i)+1600]
                    if len(seg): m[f] = min(1, float(np.sqrt(np.mean(seg**2)))*4.2)
        tl["mouth"][who] = [round(float(v), 3) for v in m]
    return tl, placed

def mix(tl, placed, out):
    """Trộn giọng + nhạc gảy + tiếng sóng + hiệu ứng, tất cả tự tổng hợp nên không dính bản quyền."""
    N = int(tl["dur"]*SR); voice, bed, fx = np.zeros(N), np.zeros(N), np.zeros(N); rng = np.random.default_rng(1)
    def add(b, t, x, g=1.):
        i = int(t*SR)
        if 0 <= i < N: e = min(N, i+len(x)); b[i:e] += x[:e-i]*g
    for t, _, x in placed: add(voice, t, x)
    def pluck(f, d=.4): t = np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t))*np.exp(-t*9)
    def noise(d, lo): x = rng.standard_normal(int(d*SR)); k = max(1, int(SR/lo/2)); return np.convolve(x, np.ones(k)/k, "same")*np.sqrt(k)
    def boom(d=.9): t = np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*(45*t+14*(1-np.exp(-t*9))))*1.1+noise(d, 900)[:len(t)]*.35)*np.exp(-t*6)
    def spl(d=1.): t = np.arange(int(d*SR))/SR; return noise(d, 3500)[:len(t)]*np.exp(-t*4)*np.minimum(1, t*25)*.4
    t = np.arange(N)/SR; bed += noise(tl["dur"]+.01, 500)[:N]*(.011+.006*np.sin(2*np.pi*t/5))
    b = 60/112/2; seq = [0, 7, 4, 7, 5, 9, 7, 4, 2, 9, 5, 9, 7, 11, 7, 2]; i = 0
    while i*b < tl["dur"]:
        add(bed, i*b, pluck(261.6*2**(seq[i % 16]/12)), .045)
        if i % 4 == 0: add(bed, i*b, pluck([130.8, 174.6, 146.8, 196][i//4 % 4]/1, .7), .085)
        i += 1
    for s in tl["scenes"]:
        z, L = s["t0"], s["lines"]; add(fx, max(0, z-.08), spl(.25), .25)
        for e in s["sfx"]:  # hiệu ứng khai báo trong JSON: at tính từ đầu cảnh, hoặc từ đầu câu thoại "line"
            kind = e["type"]; q = np.arange(int(1.9*SR))/SR
            if kind == "boom": x = boom()
            elif kind == "splash": x = spl()
            elif kind == "rumble": x = noise(1.9, 300)[:len(q)]*np.sin(np.pi*q/1.9)**.6*.6
            elif kind == "chime":
                x = np.zeros(int(1.2*SR))
                for j, n in enumerate([0, 4, 7, 12]): p = pluck(523*2**(n/12), .8); k = int(j*.09*SR); x[k:k+len(p)] += p
            elif kind == "whistle":
                x = np.sin(2*np.pi*np.cumsum(900+400*np.sin(np.pi*q/1.9)+30*np.sin(2*np.pi*6*q))/SR)*np.sin(np.pi*q/1.9)**2*.5+noise(1.9, 2500)[:len(q)]*np.sin(np.pi*q/1.9)*.25
            elif kind == "boing": x = np.sin(2*np.pi*np.cumsum(170+90*np.exp(-q*3)+60*np.sin(2*np.pi*11*q)*np.exp(-q*2))/SR)*np.exp(-q*3.2)
            else: x = np.convolve(((q*(70+9*np.sin(2*np.pi*23*q))) % 1-.5)+noise(1.9, 600)[:len(q)]*.15, np.ones(40)/40, "same")*np.sin(np.pi*q/1.9)**.5
            add(fx, (L[e["line"]]["t0"] if "line" in e else z)+e.get("at", 0), x, e.get("gain", .4))
        if s["id"] == "hook": add(fx, z, boom(1.2), .3); add(fx, z+.1, spl(1.4), .4)
        if s["id"] == "mast": add(fx, L[2]["t0"]-.35, boom(), .6)
        if s["id"] == "cannon":
            add(fx, z+1.15, boom(), .6); add(fx, z+1.5, pluck(900, .5), .3); add(fx, z+2.25, boom(), .45); add(fx, z+2.3, spl(), .5)
        if s["id"] == "lift": add(fx, z+.5, spl(.8), .35)
        if s["id"] == "roar":
            q = np.arange(int(1.9*SR))/SR; saw = ((q*(70+9*np.sin(2*np.pi*23*q))) % 1-.5); add(fx, z, np.convolve(saw+noise(1.9, 600)[:len(q)]*.15, np.ones(40)/40, "same")*np.sin(np.pi*q/1.9)**.5, .34)
        if s["id"] == "jumper":
            for j, n in enumerate([0, 4, 7, 12]): add(fx, z+j*.09, pluck(523*2**(n/12), .8), .14)
        if s["id"] == "loop": add(fx, L[1]["t0"], boom(1.2), .35); add(fx, L[1]["t0"], spl(1.3), .45)
    env = np.convolve(np.abs(voice), np.ones(4800)/4800, "same"); duck = 1-.55*np.clip(env*12, 0, 1)
    y = voice+bed*duck+fx*(1-.5*np.clip(env*12, 0, 1)); y = np.tanh(y*1.05); y[-1200:] *= np.linspace(1, 0, 1200)
    tmp = out.with_suffix(".raw.wav")
    with wave.open(str(tmp), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32000).astype("<i2").tobytes())
    ff("-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", out); tmp.unlink()

def srt(tl, lang, p):
    f = lambda t: "%02d:%02d:%02d,%03d" % (t//3600, t//60 % 60, t % 60, int(t*1000) % 1000)
    p.write_text("\n".join(f"{i}\n{f(l['t0'])} --> {f(l['t1'])}\n{l[lang]}\n" for i, l in enumerate(tl["lines"], 1)), encoding="utf-8")

def browser(pw):
    exe = os.environ.get("CHROME") or next((p for p in ("/usr/bin/google-chrome", "/usr/bin/chromium") if os.path.exists(p)), None)
    return pw.chromium.launch(executable_path=exe, args=["--no-sandbox", "--allow-file-access-from-files"])

def shoot(tl, jobs):
    """jobs: (tên file, frame đầu, frame cuối). File .jpg = ảnh thử, .mp4 = một cảnh."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = browser(pw); pg = b.new_page(); pg.on("pageerror", lambda e: print("LỖI TRANG:", e)); pg.goto((ROOT/"render.html").as_uri()); pg.evaluate("t=>init(t)", tl)
        grab = lambda f: base64.b64decode(pg.evaluate("t=>frame(t)", (f+.01)/FPS).split(",")[1])
        for out, f0, f1 in jobs:
            if out.endswith(".jpg"): Path(out).write_bytes(grab(f0)); continue
            part = out[:-4]+".part.mp4"
            p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-vf", "scale=out_range=tv", "-pix_fmt", "yuv420p", part], stdin=subprocess.PIPE)
            for f in range(f0, f1): p.stdin.write(grab(f))
            p.stdin.close()
            if p.wait(): raise RuntimeError("ffmpeg lỗi")
            os.replace(part, out); print("xong", Path(out).name, flush=True)
        b.close()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("episode"); ap.add_argument("--tts", choices=["flite", "edge", "piper"], default="flite"); ap.add_argument("--lang", choices=["en", "vi"], default="en")
    ap.add_argument("--voices"); ap.add_argument("--stills"); a = ap.parse_args()
    ep = json.loads(Path(a.episode).read_text(encoding="utf-8")); out = ROOT/"output"/(Path(a.episode).stem+"-"+a.lang); tmp = out/"tmp"; tmp.mkdir(parents=True, exist_ok=True)
    tl, placed = timeline(ep, a, tmp); (out/"timeline.json").write_text(json.dumps(tl, ensure_ascii=False)); print(f"Dài {tl['dur']:.1f}s", [(s["id"], round(s["t0"], 1)) for s in tl["scenes"]])
    if a.stills: shoot(tl, [(str(out/f"still-{float(t):05.1f}.jpg"), int(float(t)*FPS), 0) for t in a.stills.split(",")]); return
    mix(tl, placed, out/"audio.wav"); [srt(tl, l, out/f"phu-de.{l}.srt") for l in ("en", "vi")]
    jobs = [(str(tmp/f"s{i}.mp4"), round(s["t0"]*FPS), round(s["t1"]*FPS)) for i, s in enumerate(tl["scenes"])]
    halves = [[], []]
    for j in sorted(jobs, key=lambda j: j[1]-j[2]): min(halves, key=lambda h: sum(q[2]-q[1] for q in h)).append(j)
    with ProcessPoolExecutor(2) as ex: [f.result() for f in [ex.submit(shoot, tl, h) for h in halves]]
    (tmp/"list.txt").write_text("".join(f"file 's{i}.mp4'\n" for i in range(len(jobs))))
    ff("-f", "concat", "-safe", "0", "-i", tmp/"list.txt", "-i", out/"audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out/"video.mp4"); (ROOT/"video").mkdir(exist_ok=True); os.replace(out/"video.mp4", ROOT/"video"/f"{out.name}.mp4"); [os.replace(out/f"phu-de.{l}.srt", ROOT/"video"/f"{out.name}.{l}.srt") for l in ("en", "vi")]; print("Xong: video/"+out.name+".mp4")
if __name__ == "__main__": main()
