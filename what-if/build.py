#!/usr/bin/env python3
"""Dựng video "What If" ngang 1920x1080: giọng đọc tiếng Anh + phụ đề gắn sẵn + file .srt (Anh, Việt).
  python build.py episodes/001-moon-10-years.json --tts edge     # giọng tự nhiên (cần mạng)
  python build.py episodes/001-moon-10-years.json --tts piper    # giọng dự phòng
  python build.py episodes/001-moon-10-years.json                # giọng máy tạm (flite), để thử
  python build.py ... --stills 5,20,60                           # chỉ xuất ảnh thử
Độ dài video được canh đúng "target" (giây) trong file JSON.
"""
import argparse, asyncio, time, base64, json, os, re, subprocess, sys, wave
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from pathlib import Path
import numpy as np
ROOT, SR, FPS, W, H = Path(__file__).resolve().parent, 48000, 30, 1920, 1080
EDGE_VOICES = ["en-US-AndrewNeural", "en-US-GuyNeural", "en-US-ChristopherNeural"]
PIPER_VOICE = "en_US-ryan-high"

def run(*a): subprocess.run([str(x) for x in a], check=True)
def ff(*a): run("ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *a)

def load(p, tempo=1.0):
    af = ["-af", f"atempo={tempo:.4f}"] if abs(tempo-1) > .002 else []
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), *af, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); loud = np.where(np.abs(x) > .01)[0]
    a = max(0, loud[0]-600) if len(loud) else 0; x = x[a:loud[-1]+2400] if len(loud) else x
    rms = np.sqrt(np.mean(x[np.abs(x) > .02]**2)) if len(loud) else 1
    return np.tanh(x*.2/rms)*.95, a/SR

async def edge(text, voice, rate, out):
    import edge_tts
    try: com = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    except TypeError: com = edge_tts.Communicate(text, voice, rate=rate)
    words = []
    with open(out, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio": f.write(ch["data"])
            elif ch["type"] == "WordBoundary": words.append([ch["offset"]/1e7, (ch["offset"]+ch["duration"])/1e7, ch["text"]])
    return words

def speak(i, text, a, tmp):
    """Trả về (đường dẫn file giọng, danh sách từ có mốc thời gian hoặc None)."""
    if a.tts == "edge":   # cả video dùng MỘT giọng; câu nào lỗi thì thử lại đúng giọng đó
        out = tmp/f"v{i:02d}.mp3"
        for k in range(6):
            try:
                w = asyncio.run(edge(text, a.voice, a.rate, out))
                if out.exists() and out.stat().st_size > 2000: return out, w
            except Exception as e: print("edge lỗi, thử lại", a.voice, k+1, e, flush=True)
            time.sleep(3+4*k)
        raise RuntimeError("edge-tts không đọc được câu %d" % i)
    out = tmp/f"v{i:02d}.wav"
    if a.tts == "piper": run(sys.executable, "-m", "piper", "-m", PIPER_VOICE, "-f", out, "--", text); return out, None
    txt = tmp/f"v{i:02d}.txt"; txt.write_text(text); ff("-f", "lavfi", "-i", f"flite=textfile={os.path.relpath(txt)}:voice=rms", out); return out, None

def pick_voice(a, tmp):
    for v in EDGE_VOICES:
        for k in range(3):
            try:
                asyncio.run(edge("Hello there.", v, a.rate, tmp/"thu.mp3")); print("giọng đọc:", v, flush=True); return v
            except Exception as e: print("thử giọng lỗi", v, e, flush=True); time.sleep(4)
    raise RuntimeError("edge-tts không có giọng nào chạy được")

def caption_chunks(text, words, d, t0):
    """Cắt câu thành từng cụm ngắn để hiện phụ đề trên hình."""
    toks = text.split(); groups, cur = [], []
    for w in toks:
        cur.append(w)
        if len(cur) >= 6 or len(" ".join(cur)) >= 30 or re.search(r"[.!?,]$", w): groups.append(cur); cur = []
    if cur: groups.append(cur)
    merged = []
    for gr in groups:   # không để sót một chữ lẻ trên màn hình
        if merged and (len(gr) <= 1 or (gr is groups[-1] and len(gr) <= 2)) and len(merged[-1])+len(gr) <= 8 and not re.search(r"[.!?]$", merged[-1][-1]): merged[-1] = merged[-1]+gr
        else: merged.append(gr)
    groups = []
    for gr in merged:
        if groups and len(groups[-1]) == 1 and len(gr) <= 6: groups[-1] = groups[-1]+gr
        else: groups.append(gr)
    if words and len(words) >= len(toks)*.8:
        st = [w[0] for w in words]; k = 0; res = []
        for gi, gr in enumerate(groups):
            s = st[min(k, len(st)-1)]; k += len(gr); res.append([s, " ".join(gr)])
        out = []
        for j, (s, txt) in enumerate(res):
            e = res[j+1][0] if j+1 < len(res) else d
            out.append({"t0": t0+max(0, s), "t1": t0+min(d, e), "text": re.sub(r"[,.]$", "", txt)})
        return out
    L = [len(" ".join(g))+4 for g in groups]; u = t0; out = []
    for gr, l in zip(groups, L):
        e = u+d*l/sum(L); out.append({"t0": u, "t1": e, "text": re.sub(r"[,.]$", "", " ".join(gr))}); u = e
    return out

def timeline(ep, a, tmp):
    lines = [l for s in ep["scenes"] for l in s["lines"]]
    if a.tts == "edge": a.voice = pick_voice(a, tmp)
    with ThreadPoolExecutor(2) as ex: got = list(ex.map(lambda q: speak(q[0]+1, q[1]["en"], a, tmp), enumerate(lines)))
    GAP, PRE = .28, .15
    voices = [load(p) for p, _ in got]
    speech = sum(len(x)/SR for x, _ in voices); fixed = len(lines)*GAP+len(ep["scenes"])*PRE+sum(s.get("tail", .3) for s in ep["scenes"])
    target = ep.get("target"); tempo = 1.0
    for _ in range(4):   # quá dài: đọc nhanh lên một chút cho vừa target
        if not target or speech+fixed <= target-.4: break
        tempo = min(1.25, tempo*speech/max(1, target-.6-fixed))
        voices = [load(p, tempo) for p, _ in got]; speech = sum(len(x)/SR for x, _ in voices)
    if tempo > 1.12: print("CẢNH BÁO: kịch bản hơi dài, giọng bị đọc nhanh", tempo, flush=True)
    extra = max(0.0, target-(speech+fixed)) if target else 0.0
    weights = [len(s["lines"]) for s in ep["scenes"]]; print(f"giọng {speech:.1f}s, tempo {tempo:.3f}, chèn thêm {extra:.1f}s", flush=True)
    T, k, tl, placed = 0.0, 0, {"scenes": [], "captions": [], "lines": [], "title": ep["title"]}, []
    for si, s in enumerate(ep["scenes"]):
        sc = {k2: v for k2, v in s.items() if k2 not in ("lines",)}; sc["t0"] = T; sc["lines"] = []; T += PRE
        for l in s["lines"]:
            (x, trim), (_, words) = voices[k], got[k]; d = len(x)/SR
            ww = [[(w0/tempo)-trim, (w1/tempo)-trim, t] for w0, w1, t in words] if words else None
            sc["lines"].append({"t0": T, "t1": T+d}); placed.append((T, x))
            tl["lines"].append({"t0": T, "t1": T+d, "en": l["en"], "vi": l["vi"]})
            tl["captions"] += caption_chunks(l["en"], ww, d, T)
            T += d+GAP+extra*weights[si]/sum(weights)/len(s["lines"]); k += 1
        T += s.get("tail", .3)
        if si == len(ep["scenes"])-1 and target: T = float(target)
        T = round(T*FPS)/FPS; sc["t1"] = T; tl["scenes"].append(sc)
    tl["dur"] = T; return tl, placed

# ---------- âm thanh: nhạc nền và hiệu ứng đều tự tổng hợp, không dùng bản thu có bản quyền ----------
def mix(tl, placed, out):
    N = int(tl["dur"]*SR); rng = np.random.default_rng(3); voice, music, fx = (np.zeros((N, 2)) for _ in range(3))
    def add(b, t, x, g=1., pan=0.):
        i = int(t*SR)
        if i >= N or i < 0: return
        x = x[:N-i]; b[i:i+len(x), 0] += x*g*np.sqrt(.5-pan*.5)*1.414; b[i:i+len(x), 1] += x*g*np.sqrt(.5+pan*.5)*1.414
    for t, x in placed: add(voice, t, x)
    def lp(x, f):
        a = np.exp(-2*np.pi*f/SR); y = np.empty_like(x); z = 0.
        from scipy.signal import lfilter
        return lfilter([1-a], [1, -a], x)
    def noise(d): return rng.standard_normal(int(d*SR))
    tt = np.arange(N)/SR
    # nhạc nền vũ trụ: hợp âm đệm chậm + arpeggio nhẹ + nốt trầm
    prog = [[57, 60, 64, 69], [53, 57, 60, 65], [48, 52, 55, 60], [55, 59, 62, 67]]
    hz = lambda m: 440*2**((m-69)/12); bar = 8.0
    for i in range(int(tl["dur"]/bar)+1):
        ch = prog[i % 4]; n = int((bar+2.5)*SR); q = np.arange(n)/SR; env = np.clip(q/2.2, 0, 1)*np.clip((bar+2.5-q)/2.5, 0, 1)
        pad = sum(np.sin(2*np.pi*hz(m)*q*(1+dt))+.3*np.sin(4*np.pi*hz(m)*q*(1-dt)) for m in ch for dt in (-.0025, .0025))
        add(music, i*bar, pad*env*.018, 1, -.3); add(music, i*bar, pad*env*.018, 1, .3)
        add(music, i*bar, np.sin(2*np.pi*hz(ch[0]-24)*q)*env*.08)
        for j in range(16):
            m = ch[[0, 2, 1, 3, 2, 3, 1, 2][j % 8]]+12; d = 1.4; q2 = np.arange(int(d*SR))/SR
            note = (np.sin(2*np.pi*hz(m)*q2)+.25*np.sin(6*np.pi*hz(m)*q2))*np.exp(-q2*3.2)*np.minimum(1, q2*200)
            add(music, i*bar+j*.5, note*.03, 1, .5*np.sin(j))
    music[:, 0] = lp(music[:, 0], 5000); music[:, 1] = lp(music[:, 1], 5000)
    def whoosh(d=1.3):
        q = np.arange(int(d*SR))/SR; x = noise(d); y = np.zeros_like(x); f = 300+3000*np.sin(np.pi*q/d)**2; z = 0.
        a = np.exp(-2*np.pi*f/SR)
        for i2 in range(len(x)): z = a[i2]*z+(1-a[i2])*x[i2]; y[i2] = z
        return y*np.sin(np.pi*q/d)**1.5*3
    def thud(d=.7): q = np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*(52*q+18*(1-np.exp(-q*12))))+.4*lp(noise(d), 400)*3)*np.exp(-q*7)
    def chime(d=2.5): q = np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*f*q)*np.exp(-q*k) for f, k in ((1046.5, 2.2), (1568, 3), (2093, 4)))*.4*np.minimum(1, q*300)
    def rumble(d=3.): q = np.arange(int(d*SR))/SR; return lp(noise(d), 120)*12*np.sin(np.pi*q/d)
    def clicks(d=5.):
        x = np.zeros(int(d*SR))
        for c in np.cumsum(rng.exponential(.07, int(d*30))):
            i = int(c*SR)
            if i < len(x)-200: x[i:i+200] += rng.standard_normal(200)*np.exp(-np.arange(200)/25)
        return x*.8
    def alarm(d=2.4): q = np.arange(int(d*SR))/SR; return np.sign(np.sin(2*np.pi*np.where((q*2.5) % 1 < .5, 880, 660)*q))*.15*(np.sin(np.pi*q/d)**.3)
    def boing(d=.5): q = np.arange(int(d*SR))/SR; return np.sin(2*np.pi*np.cumsum(220+160*np.exp(-q*6))/SR)*np.exp(-q*6)*.6
    MAKE = {"whoosh": whoosh, "thud": thud, "chime": chime, "rumble": rumble, "clicks": clicks, "alarm": alarm, "boing": boing}
    for s in tl["scenes"]:
        if s.get("chapter"): add(fx, s["t0"], whoosh(1.1), .16); add(fx, s["t0"]+.35, thud(.6), .18)
        for e in s.get("sfx", []):
            x = MAKE[e["type"]](e["len"]) if "len" in e else MAKE[e["type"]]()
            add(fx, (s["lines"][e["line"]]["t0"] if "line" in e else s["t0"])+e.get("at", 0), x, e.get("gain", .4))
        if s["id"] == "hop":
            t = s["t0"]+.85
            while t < s["t1"]-.3: add(fx, t, thud(.5), .22); add(fx, t, lp(noise(.4), 2500)*np.exp(-np.arange(int(.4*SR))/SR*9), .12); t += 1.6
    env = np.convolve(np.abs(voice).mean(1), np.ones(4800)/4800, "same"); duck = (1-.5*np.clip(env*10, 0, 1))[:, None]
    y = voice*1.15+music*duck*1.1+fx*.7*(1-.35*np.clip(env*10, 0, 1))[:, None]; y = np.tanh(y*1.1)
    fade = np.clip(tt/0.4, 0, 1)*np.clip((tl["dur"]-tt)/1.5, 0, 1); y *= fade[:, None]
    tmp = out.with_suffix(".raw.wav")
    with wave.open(str(tmp), "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1)*32000).astype("<i2").tobytes())
    ff("-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", out); tmp.unlink()

def srt(tl, lang, p):
    f = lambda t: "%02d:%02d:%02d,%03d" % (t//3600, t//60 % 60, t % 60, int(t*1000) % 1000)
    p.write_text("\n".join(f"{i}\n{f(l['t0'])} --> {f(l['t1'])}\n{l[lang]}\n" for i, l in enumerate(tl["lines"], 1)), encoding="utf-8")

def shoot(tl, jobs):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        exe = os.environ.get("CHROME") or next((p for p in ("/usr/bin/google-chrome", "/usr/bin/chromium") if os.path.exists(p)), None)
        b = pw.chromium.launch(executable_path=exe, args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": W, "height": H}); pg.on("pageerror", lambda e: print("LỖI TRANG:", e, flush=True))
        pg.goto((ROOT/"render.html").as_uri()); pg.wait_for_function("window.ready===true"); pg.evaluate("t=>init(t)", tl)
        grab = lambda f: base64.b64decode(pg.evaluate("t=>frame(t)", (f+.01)/FPS).split(",")[1])
        for out, f0, f1 in jobs:
            if out.endswith(".jpg"): Path(out).write_bytes(grab(f0)); continue
            part = out[:-4]+".part.mp4"
            p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-vf", "scale=out_range=tv:out_color_matrix=bt709", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", part], stdin=subprocess.PIPE)
            for f in range(f0, f1): p.stdin.write(grab(f))
            p.stdin.close()
            if p.wait(): raise RuntimeError("ffmpeg lỗi")
            os.replace(part, out); print("xong", Path(out).name, flush=True)
        b.close()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("episode"); ap.add_argument("--tts", choices=["flite", "edge", "piper"], default="flite")
    ap.add_argument("--rate", default="-6%"); ap.add_argument("--stills"); ap.add_argument("--jobs", type=int, default=max(2, (os.cpu_count() or 2))); a = ap.parse_args()
    ep = json.loads(Path(a.episode).read_text(encoding="utf-8")); name = Path(a.episode).stem; out = ROOT/"output"/name; tmp = out/"tmp"; tmp.mkdir(parents=True, exist_ok=True)
    tl, placed = timeline(ep, a, tmp); (out/"timeline.json").write_text(json.dumps(tl, ensure_ascii=False))
    print(f"Dài {tl['dur']:.2f}s", [(s["id"], round(s["t0"], 1)) for s in tl["scenes"]], flush=True)
    if a.stills: shoot(tl, [(str(out/f"still-{float(t):06.1f}.jpg"), int(float(t)*FPS), 0) for t in a.stills.split(",")]); return
    mix(tl, placed, out/"audio.wav"); [srt(tl, l, out/f"{name}.{l}.srt") for l in ("en", "vi")]
    n = round(tl["dur"]*FPS); cuts = sorted({0, n, *[round(s["t0"]*FPS) for s in tl["scenes"]]}); segs = list(zip(cuts, cuts[1:]))
    jobs = [(str(tmp/f"s{i:02d}.mp4"), f0, f1) for i, (f0, f1) in enumerate(segs)]; groups = [[] for _ in range(a.jobs)]
    for j in sorted(jobs, key=lambda j: j[1]-j[2]): min(groups, key=lambda h: sum(q[2]-q[1] for q in h)).append(j)
    with ProcessPoolExecutor(a.jobs) as ex: [f.result() for f in [ex.submit(shoot, tl, h) for h in groups if h]]
    (tmp/"list.txt").write_text("".join(f"file 's{i:02d}.mp4'\n" for i in range(len(jobs))))
    final = ROOT/"video"/f"{name}.mp4"; final.parent.mkdir(exist_ok=True)
    ff("-f", "concat", "-safe", "0", "-i", tmp/"list.txt", "-i", out/"audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{tl['dur']:.3f}", "-movflags", "+faststart", final)
    for l in ("en", "vi"): os.replace(out/f"{name}.{l}.srt", ROOT/"video"/f"{name}.{l}.srt")
    print("Xong:", final, flush=True)

if __name__ == "__main__": main()
