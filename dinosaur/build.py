#!/usr/bin/env python3
"""The Last Green Valley: builds the whole film from script.txt and web/shots.js.

  python build.py                 everything (voice, music, picture, join) -> out/the_last_green_valley.mp4
  python build.py --episode 3     one episode only (9 = finale)            -> out/episode_3.mp4
  python build.py --scenes 13-15  a few scenes, to check a change          -> out/scenes_13-15.mp4
  python build.py --join          join finished episodes into the full film
"""
import argparse, base64, hashlib, json, os, re, shutil, subprocess, sys, wave
from pathlib import Path
import numpy as np
import sound
from sound import SR

HERE, SEC = Path(__file__).resolve().parent, 10
OUT, TMP = HERE / 'out', HERE / 'build'
FF = shutil.which('ffmpeg') or 'ffmpeg'
NAME = 'the_last_green_valley'


def run(*a, **k): return subprocess.run([FF, '-hide_banner', '-loglevel', 'error', '-y', *map(str, a)], check=True, **k)


def read_script():
    scenes, title = [], None
    for ln in (HERE / 'script.txt').read_text('utf8').splitlines():
        ln = ln.strip()
        if not ln or ln[0] == '#': continue
        if ln[0] == '[': title = [x.strip() for x in ln[1:-1].split('|')]; continue
        n, mood, fx, en, vi = [x.strip() for x in ln.split('|')]
        eff = []
        for q in fx.split():
            m = re.fullmatch(r'(\w+)@([\d.]+)(?:-([\d.]+))?', q)
            if not m: raise ValueError(f'Scene {n}: cannot read sound "{q}"')
            eff.append((m[1], float(m[2]), float(m[3]) if m[3] else None))
        scenes.append(dict(n=int(n), mood=mood, fx=eff, en='' if en == '-' else en, vi='' if vi == '-' else vi, ep=title, episode=(int(n) - 1) // 12 + 1)); title = None
    return scenes


# ---------------------------------------------------------------- narrator
def kokoro():
    """Natural voice (Kokoro, Apache-2.0). Used when the package and its two model files are present."""
    d = Path(os.environ.get('KOKORO_DIR', HERE / 'models')); a, b = d / 'kokoro-v1.0.onnx', d / 'voices-v1.0.bin'
    if not (a.exists() and b.exists()): return None
    try: from kokoro_onnx import Kokoro
    except ImportError: return None
    k = Kokoro(str(a), str(b)); voice = os.environ.get('VOICE', 'bm_george')
    def say(text, path):
        x, sr = k.create(text, voice=voice, speed=.9, lang='en-gb'); pcm = (np.clip(x, -1, 1) * 32767).astype('<i2')
        with wave.open(str(path), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())
    return say


def flite(text, path):
    """Plain built-in ffmpeg voice: needs no download, sounds robotic."""
    t = TMP / 'line.txt'; t.write_text(text.replace('...', ',').replace('rex', 'recks')); run('-f', 'lavfi', '-i', f"flite=textfile='{t}':voice=rms", path)


def load(path, af='anull'):
    r = run('-i', path, '-af', af, '-f', 'f32le', '-ac', 1, '-ar', SR, '-', stdout=subprocess.PIPE); return np.frombuffer(r.stdout, np.float32)


def narrate(scenes):
    eng = os.environ.get('VOICE_ENGINE', 'auto'); say = kokoro() if eng in ('auto', 'kokoro') else None
    if eng == 'kokoro' and not say: sys.exit('VOICE_ENGINE=kokoro, but the kokoro-onnx package or its model files are missing (see README).')
    kind = 'kokoro' if say else 'flite'; print('Narrator voice:', kind); say = say or flite; lines = {}
    for s in scenes:
        if not s['en']: continue
        h = hashlib.md5((kind + os.environ.get('VOICE', '') + s['en']).encode()).hexdigest()[:10]; p = TMP / f'voice_{h}.wav'
        if not p.exists(): say(s['en'], p)
        trim = 'silenceremove=1:0:-48dB,areverse,silenceremove=1:0:-48dB,areverse'
        tone = ',asetrate=15100,aresample=48000,highpass=70,equalizer=f=180:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=2' if kind == 'flite' else ',highpass=60,equalizer=f=160:t=q:w=1:g=2'
        x = load(p, trim + tone); start = 1.5 if s['ep'] else .7; room = SEC - start - .45
        if len(x) / SR > room: x = load(p, trim + tone + f',atempo={len(x) / SR / room:.4f}')[:int(room * SR)]
        x = x * (.1 / (np.sqrt((x ** 2).mean()) + 1e-9)); s['start'], s['end'] = start, start + len(x) / SR; lines[s['n']] = x
    return lines


# ---------------------------------------------------------------- soundtrack
def soundtrack(scenes, path):
    """Voice + music + effects for a run of scenes, at YouTube loudness (-14 LUFS)."""
    lines = narrate(scenes); n = len(scenes) * SEC * SR; mus = np.zeros((2, n + SR * 3), np.float32); fx = np.zeros_like(mus); vo = np.zeros(n + SR, np.float32); i = 0
    while i < len(scenes):
        j = i
        while j < len(scenes) and scenes[j]['mood'] == scenes[i]['mood']: j += 1
        d = (j - i) * SEC + 1.2; m = sound.music(scenes[i]['mood'], d, scenes[i]['n']); f = int(1.2 * SR); m[:, :f] *= np.sin(np.linspace(0, np.pi / 2, f)); m[:, -f:] *= np.cos(np.linspace(0, np.pi / 2, f))
        a = i * SEC * SR; mus[:, a:a + m.shape[1]] += m; i = j
    for q, s in enumerate(scenes):
        for name, at, end in s['fx']:
            x, g = sound.sfx(name, end - at if end else None); x = x * g; a = int((q * SEC + at) * SR); e = min(len(x), fx.shape[1] - a); pan = .25 * np.sin(a * .37); fx[0, a:a + e] += x[:e] * (1 - max(0, pan)); fx[1, a:a + e] += x[:e] * (1 + min(0, pan))
        if s['n'] in lines: a = int((q * SEC + s['start']) * SR); vo[a:a + len(lines[s['n']])] = lines[s['n']]
    fx = sound.reverb(fx, 1.6, .25); talk = np.abs(vo) > .004; k = int(.35 * SR); duck = np.convolve(talk[::48].astype(np.float32), np.hanning(2 * k // 48) , 'same'); duck = np.clip(np.repeat(duck, 48)[:n] / 40, 0, 1)
    v = sound.reverb(np.stack([vo, vo]), 1.6, .07)[:, :n]
    mix = mus[:, :n] * (.62 - .34 * duck) + fx[:, :n] * (.72 - .42 * duck) + v * 1.55; f = int(.5 * SR); mix[:, -f:] *= np.linspace(1, 0, f); mix = np.tanh(mix * .9)
    raw = TMP / 'mix.f32'; mix.T.astype('<f4').tofile(raw); run('-f', 'f32le', '-ar', SR, '-ac', 2, '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11', '-ar', SR, path); raw.unlink()


def srt(scenes, key, path, base):
    def tc(t): ms = int(round(t * 1000)); return f'{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}'
    o = []
    for q, s in enumerate(scenes):
        if s[key]: a = (s['n'] - base) * SEC; o.append(f"{len(o) + 1}\n{tc(a + s['start'])} --> {tc(a + min(s['end'] + .5, SEC - .05))}\n{s[key]}\n")
    path.write_text('\n'.join(o), 'utf8')


# ---------------------------------------------------------------- picture
VID = ['-vf', 'scale=in_range=full:in_color_matrix=bt601:out_range=tv:out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-video_track_timescale', '30000']


def film(job):
    """Film a list of scenes, one encoded file per scene."""
    scenes, fps, meta = job; from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto((HERE / 'web/index.html').as_uri()); pg.evaluate('t => setText(JSON.parse(t))', json.dumps(meta))
        if errs: sys.exit('Error in web/*.js: ' + errs[0])
        for n in scenes:
            out = TMP / f'scene_{n:03}.mp4'; part = TMP / f'part_{n:03}.mp4'
            if out.exists(): continue
            ff = subprocess.Popen([FF, '-hide_banner', '-loglevel', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', str(fps), '-i', '-', *VID, '-r', str(fps), str(part)], stdin=subprocess.PIPE)
            for f in range(0, SEC * fps, 10):
                for d in pg.evaluate('([n, f, k, r]) => frames(n, f, k, r, .92)', [n, f, min(10, SEC * fps - f), fps]): ff.stdin.write(base64.b64decode(d))
            ff.stdin.close()
            if ff.wait(): sys.exit(f'ffmpeg failed on scene {n}')
            part.rename(out); print(f'scene {n} done', flush=True)
        b.close()


def concat(files, dst, audio=None):
    lst = TMP / (dst.stem + '.txt'); lst.write_text(''.join(f"file '{Path(f).resolve()}'\n" for f in files)); t = dst.with_name('tmp_' + dst.name)
    if audio: run('-f', 'concat', '-safe', 0, '-i', lst, '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', t)
    else: run('-f', 'concat', '-safe', 0, '-i', lst, '-c', 'copy', '-movflags', '+faststart', t)
    t.rename(dst); print('Wrote', dst)


def build(scenes, dst, fps, workers):
    wav = TMP / (dst.stem + '.wav'); soundtrack(scenes, wav)
    meta = {s['n']: dict(en=s['en'], start=s.get('start', 0), end=s.get('end', 0), ep=s['ep']) for s in scenes}
    for s in scenes: # film again when the caption, its timing or the drawing code changed
        src = json.dumps(meta[s['n']]) + str(fps) + ''.join(q.read_text('utf8') for q in sorted((HERE / 'web').glob('*.js'))); h = hashlib.md5(src.encode()).hexdigest(); k = TMP / f"scene_{s['n']:03}.key"
        if not k.exists() or k.read_text() != h: (TMP / f"scene_{s['n']:03}.mp4").unlink(missing_ok=True); k.write_text(h)
    ns = [s['n'] for s in scenes]; import multiprocessing as mp
    with mp.get_context('spawn').Pool(workers) as pool: pool.map(film, [(ns[i::workers], fps, meta) for i in range(workers)])
    concat([TMP / f'scene_{n:03}.mp4' for n in ns], dst, wav)
    for k in ('en', 'vi'): srt(scenes, k, dst.with_name(f'{dst.stem}_{k}.srt'), ns[0])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--episode', type=int, choices=range(1, 10)); ap.add_argument('--scenes'); ap.add_argument('--join', action='store_true'); ap.add_argument('--fps', type=int, default=30); ap.add_argument('--workers', type=int, default=max(1, os.cpu_count() or 1))
    o = ap.parse_args(); OUT.mkdir(exist_ok=True); TMP.mkdir(exist_ok=True); S = read_script(); eps = [OUT / f'episode_{i}.mp4' for i in range(1, 10)]
    if o.scenes: a, _, b = o.scenes.partition('-'); return build([s for s in S if int(a) <= s['n'] <= int(b or a)], OUT / f'scenes_{o.scenes}.mp4', o.fps, o.workers)
    if not o.join:
        for e in ([o.episode] if o.episode else range(1, 10)): build([s for s in S if s['episode'] == e], eps[e - 1], o.fps, o.workers)
    if o.join or not o.episode:
        miss = [p.name for p in eps if not p.exists()]
        if miss: sys.exit('Missing: ' + ', '.join(miss))
        concat(eps, OUT / f'{NAME}.mp4')
        for k in ('en', 'vi'): # shift and join the subtitle files
            n, out = 0, []
            for e, p in enumerate(eps):
                for blk in re.split(r'\n\s*\n', p.with_name(f'{p.stem}_{k}.srt').read_text('utf8').strip()):
                    n += 1; _, tm, *tx = blk.split('\n'); sh = lambda m: (lambda v: f'{v // 3600000:02}:{v // 60000 % 60:02}:{v // 1000 % 60:02},{v % 1000:03}')((int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3]) + e * 12 * SEC) * 1000 + int(m[4])); out.append(f"{n}\n{re.sub(r'(\d+):(\d+):(\d+),(\d+)', sh, tm)}\n" + '\n'.join(tx) + '\n')
            (OUT / f'{NAME}_{k}.srt').write_text('\n'.join(out), 'utf8')


if __name__ == '__main__': main()
