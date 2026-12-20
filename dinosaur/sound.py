"""Original music and sound effects, made from scratch with numpy (nothing sampled, nothing licensed)."""
import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

SR = 48000
rng = np.random.default_rng(66)


def T(d): return np.arange(int(d * SR), dtype=np.float32) / SR
def env(n, a, r): e = np.ones(n, np.float32); a, r = min(int(a * SR), n // 2), min(int(r * SR), n // 2); e[:a] = np.linspace(0, 1, a); e[n - r:] = np.linspace(1, 0, r) ** 1.5; return e
def noise(d): return rng.standard_normal(int(d * SR)).astype(np.float32)
def filt(x, lo=None, hi=None, order=2):
    if lo and hi: s = butter(order, [lo, hi], 'band', fs=SR, output='sos')
    elif lo: s = butter(order, lo, 'high', fs=SR, output='sos')
    else: s = butter(order, hi, 'low', fs=SR, output='sos')
    return sosfilt(s, x, axis=-1).astype(np.float32)
def osc(f, d=None):  # phase-accumulating sine; f may be an array
    if np.isscalar(f): return np.sin(2 * np.pi * f * T(d))
    return np.sin(2 * np.pi * np.cumsum(f) / SR).astype(np.float32)
def harm(f, n, p=1.2, d=None):
    if np.isscalar(f): ph = 2 * np.pi * f * T(d)
    else: ph = 2 * np.pi * np.cumsum(f) / SR
    return sum(np.sin(k * ph + k * k * .7) / k ** p for k in range(1, n + 1)).astype(np.float32)
def norm(x, g=1.): return (x / (np.abs(x).max() + 1e-9) * g).astype(np.float32)
def midi(m): return 440 * 2 ** ((m - 69) / 12)


_IR = {}
def reverb(x, secs=2.4, wet=.35):
    """x: (2, n) stereo"""
    if secs not in _IR:
        t = T(secs); _IR[secs] = [filt(noise(secs) * np.exp(-5.5 * t / secs), 180, 5200) for _ in range(2)]
        _IR[secs] = [i / np.sqrt((i ** 2).sum()) for i in _IR[secs]]
    n = x.shape[1]; return x * (1 - wet * .4) + wet * np.stack([fftconvolve(x[c], _IR[secs][c])[:n] for c in (0, 1)]).astype(np.float32)


# ------------------------------------------------------------------ instruments
_N = {}
def inst(kind, m, d):
    key = (kind, m, round(d, 2))
    if key in _N: return _N[key]
    f, t = midi(m), T(d); n = len(t)
    if kind == 'pad': x = sum(harm(f * q, 7, 1.7, d) for q in (.996, 1, 1.0045)) * env(n, min(1.6, d * .35), min(2.0, d * .4)) * .33
    elif kind == 'choir': v = 1 + .004 * np.sin(2 * np.pi * 5 * t); x = filt(harm(f * v, 12, .9) + harm(f * 1.006 * v, 12, .9), 250, 2100) * env(n, .7, 1.2) * .5
    elif kind == 'drone': x = filt(harm(f, 14, 1., d) + harm(f * 1.007, 14, 1., d), hi=420) * (1 + .25 * np.sin(2 * np.pi * .13 * t)) * env(n, 1, 1.5) * .6
    elif kind == 'harp': x = harm(f, 6, 1.5, d) * np.exp(-3.4 * t) * env(n, .004, .08)
    elif kind == 'piano': x = sum(np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * t) * np.exp(-(1.3 + .7 * k) * t) / k ** 1.4 for k in range(1, 8)) * env(n, .004, .1)
    elif kind == 'bell': x = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-r * t) for k, a, r in ((1, 1, 2.5), (2.76, .35, 4.5), (5.4, .12, 8))) * env(n, .002, .1)
    elif kind == 'stac': x = filt(harm(f, 16, .95, d) + harm(f * 1.005, 16, .95, d), 120, 3400) * np.exp(-9 * t) * env(n, .008, .03) * .6
    elif kind == 'brass': x = filt(harm(f, 18, .85, d) + harm(f * .995, 18, .85, d), hi=1500) * env(n, .07, .35) * .5
    elif kind == 'flute': v = 1 + .006 * np.sin(2 * np.pi * 5.1 * t) * np.clip(t * 2 - .4, 0, 1); x = (harm(f * v, 3, 2.4) + .1 * filt(noise(d), 800, 5000)[:n]) * env(n, .12, .3) * .7
    elif kind == 'taiko': x = np.sin(2 * np.pi * (f * t + 9 * (1 - np.exp(-16 * t)) * f / 60)) * np.exp(-6 * t) + .35 * filt(noise(d), 90, 900) * np.exp(-28 * t)
    elif kind == 'tick': x = filt(noise(d), 2500, 8000) * np.exp(-60 * t) * .5
    _N[key] = x.astype(np.float32); return _N[key]


# chord progressions in D minor / F major / D major
CH = {'dark': [(38, 50, 53, 57), (34, 46, 53, 58), (31, 43, 50, 58), (33, 45, 52, 57)], 'hope': [(34, 46, 53, 62), (41, 53, 57, 60), (36, 48, 55, 64), (38, 50, 57, 65)],
      'warm': [(41, 57, 60, 65), (36, 55, 60, 64), (38, 57, 62, 65), (34, 58, 62, 65)], 'heroic': [(38, 50, 57, 65), (34, 46, 53, 62), (41, 53, 60, 65), (36, 48, 55, 64)]}


def music(mood, d, seed=0):
    r = np.random.default_rng(seed + 11); n = int(d * SR); x = np.zeros((2, n + SR * 4), np.float32)
    def put(kind, m, at, dur, g, pan=0.):
        i = int(at * SR)
        if i >= n: return
        s = inst(kind, m, dur); e = min(len(s), x.shape[1] - i); x[0, i:i + e] += s[:e] * g * (1 - max(0, pan)); x[1, i:i + e] += s[:e] * g * (1 + min(0, pan))
    k = 0
    if mood == 'silence':
        put('drone', 26, 0, d, .25); x *= .8
    elif mood in ('desolate', 'mystery', 'sad', 'tender', 'wonder'):
        ch = CH[{'desolate': 'dark', 'mystery': 'dark', 'sad': 'dark', 'tender': 'warm', 'wonder': 'hope'}[mood]]; bar = {'desolate': 6., 'mystery': 5., 'sad': 5., 'tender': 4., 'wonder': 4.}[mood]; at = 0.
        while at < d:
            c = ch[k % 4]
            for j, m in enumerate(c[1:]): put('pad', m, at, bar + 1.6, .16 if mood != 'tender' else .1, (j - 1) * .4)
            put('drone' if mood in ('desolate', 'mystery') else 'pad', c[0], at, bar + 1.2, .3)
            up = [m + 12 for m in c[1:]]
            if mood == 'tender':
                for j, q in enumerate([0, 1, 2, 1, 2, 1, 0, 1]): put('bell', up[q] + (12 if j in (2, 4) else 0), at + j * bar / 8, 1.8, .13, .5 - j / 8)
            elif mood == 'wonder':
                for j, q in enumerate([0, 1, 2, 0, 1, 2, 1, 2]): put('harp', up[q] + (12 if j > 3 and q == 0 else 0), at + j * bar / 8, 1.6, .16, j / 8 - .5)
                if k % 2: put('flute', up[2] + 12, at, bar * .7, .12); put('flute', up[1] + 12, at + bar * .72, bar * .3, .1)
                else: put('choir', up[0], at, bar + .8, .13)
            elif mood == 'sad':
                for j, q in enumerate([2, 1, 0]): put('piano', up[q], at + j * bar / 3.2 + r.random() * .05, 3.2, .3 - .05 * j, .2 - j * .2)
            elif mood == 'mystery':
                for j in range(5): put('bell', int(r.choice(up)) + 12, at + j + r.random() * .5, 2., .06, r.random() * 1.6 - .8)
            else:
                put('flute', up[int(r.integers(0, 3))], at + bar * .35, bar * .5, .09, r.random() - .5)
            at += bar; k += 1
    else:
        bpm = {'tension': 92, 'battle': 138, 'epic': 108}[mood]; b = 60 / bpm; ch = CH['heroic' if mood == 'epic' else 'dark']; at = 0.
        while at < d:
            c = ch[(k // 2) % 4]
            if mood == 'tension':
                for j in range(8): put('stac', c[1] + (1 if j == 6 else 0), at + j * b / 2, .4, .24 if j % 4 == 0 else .13, .3 * (-1) ** j)
                put('drone', c[0], at, b * 4 + .8, .28); put('taiko', 33, at, 1., .35)
                if k % 2: put('pad', c[3] + 12, at, b * 4 + 1, .05); put('pad', c[3] + 13, at, b * 4 + 1, .035)
            else:
                pat = [1, 0, 0, .6, 0, .5, .8, 0] if mood == 'battle' else [1, 0, 0, 0, .7, 0, .4, .5]
                for j, g in enumerate(pat):
                    if g: put('taiko', 33 if j % 4 == 0 else 38, at + j * b / 2, 1., .62 * g, .25 * (-1) ** j)
                    if mood == 'battle': put('tick', 60, at + j * b / 2, .12, .12)
                for j in range(8): put('stac', c[1 + j % 3] + (12 if j % 4 == 3 else 0), at + j * b / 2, .35, .2, .4 * (-1) ** j)
                put('brass', c[0] + 12, at, b * 3.6, .3); put('brass', c[2], at, b * 3.6, .17, -.3); put('brass', c[3], at, b * 3.6, .17, .3); put('drone', c[0], at, b * 4 + .5, .2)
                if mood == 'epic' or k % 4 > 1: put('choir', c[3] + 12, at, b * 4 + .4, .12); put('choir', c[2] + 12, at, b * 4 + .4, .1)
            at += b * 4; k += 1
    x = reverb(x, 2.4, .42 if mood not in ('battle',) else .25)[:, :n]
    g = {'battle': .5, 'epic': .5, 'tension': .5, 'silence': .3}.get(mood, .55); return norm(np.tanh(x * 1.1), g)


# ------------------------------------------------------------------ sound effects
def _slide(*k): # piecewise pitch curve: (time, Hz) ...
    d = k[-1][0]; return np.interp(T(d), [a for a, _ in k], [b for _, b in k]).astype(np.float32)
def steps(d, rate, low, g):
    x = np.zeros(int(d * SR) + SR, np.float32); t = .0
    while t < d: i = int(t * SR); s = thump(low * (.85 + .3 * rng.random()), .35) * (.5 + .5 * rng.random()); x[i:i + len(s)] += s; t += rate * (.6 + .8 * rng.random())
    return norm(x[:int(d * SR)], g)
def thump(f=45, d=.9): t = T(d); return np.sin(2 * np.pi * (f * t + 1.1 * (1 - np.exp(-22 * t)))) * np.exp(-6.5 * t / d * .9) + .4 * filt(noise(d), 60, 600) * np.exp(-24 * t)
def roar(d=2.8, f=62):
    p = _slide((0, f * .8), (d * .18, f * 1.75), (d * .6, f * 1.3), (d, f * .7)); t = T(d)[:len(p)]; n = len(p)
    p = p * (1 + .05 * filt(noise(d), hi=30)[:n] * 20); a = harm(p, 26, .7); rough = .55 + .45 * np.sign(osc(p * .5)) * .6
    br = filt(noise(d)[:n], 180, 2600) * (.6 + .4 * osc(27., d)[:n]); sub = harm(p * .5, 5, 1.)
    return norm(np.tanh((filt(a * rough, 70, 1900) * 1.2 + br * 1.1 + sub * .8) * env(n, .14, d * .42) * 1.6))
def growl(d=2.0, f=38): t = T(d); p = f * (1 + .12 * np.sin(2 * np.pi * .7 * t)); return norm(filt(harm(p, 30, .6) * (.5 + .5 * osc(23., d)) + noise(d) * .25, 50, 800) * env(len(t), .3, .8))
def call(d=2.2, f=150): p = _slide((0, f * .75), (.35, f), (d * .7, f * 1.12), (d, f * .8)); p = p * (1 + .012 * np.sin(2 * np.pi * 5.5 * T(d)[:len(p)])); return norm(filt(harm(p, 14, .8) + .5 * harm(p * 1.5, 8, 1.1), 130, 1500) * env(len(p), .12, .7))
def burst(d, lo, hi, dec): return norm(filt(noise(d), lo, hi) * np.exp(-dec * T(d)))
def sprinkle(d, per, fn, g=1.):
    x = np.zeros(int(d * SR) + SR * 2, np.float32)
    for _ in range(int(d * per)): s = fn(); i = int(rng.random() * d * SR); x[i:i + len(s)] += s * (.3 + .7 * rng.random())
    return norm(x[:int(d * SR)], g)
def chirp(d=.22, f=2300): p = _slide((0, f), (d * .4, f * 1.45), (d, f * .9)); return osc(p) * env(len(p), .02, .1)
def blob(f): return lambda: osc(_slide((0, f * (.7 + .6 * rng.random())), (.07, f * 1.6))) * env(int(.07 * SR), .005, .04)


def sfx(name, d=None):
    """Return (mono signal, gain). d is given for sounds that last a stretch of time."""
    D = d or 2.
    table = {
        'wind': lambda: (norm(filt(noise(D), 160, 900) * (.6 + .4 * np.sin(2 * np.pi * .17 * T(D) + 1)) * env(int(D * SR), 1.2, 1.2)), .13),
        'rumble': lambda: (norm(filt(noise(3.5), 25, 95) * env(int(3.5 * SR), .8, 1.8)), .55),
        'quake': lambda: (norm(filt(noise(D), 25, 120) * (.7 + .3 * np.sin(2 * np.pi * 2.3 * T(D))) * env(int(D * SR), .4, 1.5)), .6),
        'boom': lambda: (norm(np.tanh(2 * (filt(noise(4.), 25, 260) * np.exp(-1.3 * T(4.)) * 3 + thump(34, 4.)))), .8),
        'thunder': lambda: (norm(filt(noise(4.), 40, 500) * np.exp(-1.1 * T(4.)) * (.6 + .4 * np.sin(2 * np.pi * 3 * T(4.)))), .5),
        'thud': lambda: (norm(thump(40, 1.1)), .62), 'steps': lambda: (steps(D, .55, 52, 1.), .28), 'run': lambda: (steps(D, .13, 60, 1.), .36),
        'impact': lambda: (norm(np.tanh(3 * thump(52, .9) + 1.5 * burst(.9, 200, 2400, 22))), .7), 'crack': lambda: (norm(burst(.7, 700, 6500, 26) + .7 * burst(.7, 150, 900, 14)), .6),
        'rocks': lambda: (sprinkle(2.2, 16, lambda: burst(.2, 200, 1900, 30)) * np.exp(-.8 * T(2.2)), .42),
        'roar': lambda: (roar(), .85), 'growl': lambda: (growl(), .45), 'call': lambda: (call(), .42), 'snort': lambda: (norm(filt(noise(.6), 220, 1500) * (1 + .7 * osc(31., .6)) * env(int(.6 * SR), .06, .35)), .34),
        'hiss': lambda: (norm(filt(noise(.9), 2200, 7500) * env(int(.9 * SR), .1, .5)), .16), 'breath': lambda: (norm(filt(noise(1.9), 130, 800) * env(int(1.9 * SR), .7, 1.)), .3),
        'screech': lambda: (norm(filt(harm(_slide((0, 900), (.2, 1500), (.9, 1000)), 8, .7), 600, 5000) * env(int(.9 * SR), .05, .4)), .2),
        'crunch': lambda: (sprinkle(D, 3.2, lambda: burst(.16, 900, 5200, 34) + .5 * burst(.16, 250, 900, 30)), .26), 'rustle': lambda: (sprinkle(D, 9, lambda: filt(noise(.3), 2400, 9000) * env(int(.3 * SR), .1, .15)), .2),
        'splash': lambda: (sprinkle(D, 7, lambda: filt(noise(.5), 500, 5500) * np.exp(-8 * T(.5)) * env(int(.5 * SR), .02, .2)), .26), 'swish': lambda: (norm(filt(noise(.55), 350, 2200) * env(int(.55 * SR), .32, .18)), .4),
        'scrape': lambda: (norm(filt(noise(.9), 1200, 4800) * (.5 + .5 * np.sign(osc(38., .9))) * env(int(.9 * SR), .1, .4)), .22), 'snap': lambda: (norm(burst(.4, 500, 4800, 45) + thump(95, .4)), .6),
        'heart': lambda: (np.concatenate([np.concatenate([thump(48, .22), thump(42, .3) * .7, np.zeros(int(.48 * SR), np.float32)]) for _ in range(int(D) + 1)])[:int(D * SR)], .42),
        'insects': lambda: (norm(filt(noise(D), 4200, 5600) * (.5 + .5 * np.sign(osc(17., D))) * (.6 + .4 * osc(.8, D)) * env(int(D * SR), .8, .8)), .045),
        'birds': lambda: (sprinkle(D, 1.6, lambda: np.concatenate([chirp(.12, 2600 + 1500 * rng.random()) for _ in range(int(rng.integers(2, 5)))])), .09),
        'chirp': lambda: (np.concatenate([chirp(.2, 1500), np.zeros(2400, np.float32), chirp(.26, 1750)]), .3), 'drip': lambda: (blob(700)(), .3), 'flop': lambda: (norm(burst(.25, 300, 2600, 26)), .22),
        'water': lambda: (sprinkle(D, 24, blob(620)) * .6 + norm(filt(noise(D), 700, 3800)) * .12, .2), 'eggcrack': lambda: (sprinkle(.35, 22, lambda: burst(.06, 1800, 9000, 90)), .4), 'squash': lambda: (norm(filt(noise(.35), 250, 1700) * np.exp(-12 * T(.35))), .45),
        'fire': lambda: (norm(norm(filt(noise(D), 90, 700)) * .6 + sprinkle(D, 24, lambda: burst(.05, 1200, 7000, 110))) * env(int(D * SR), .6, .8), .3),
        'rain': lambda: (norm(filt(noise(D), 1100, 9000)) * env(int(D * SR), 1., 1.), .13)}
    if name not in table: raise KeyError(f'Unknown sound effect "{name}". Known: {", ".join(sorted(table))}')
    return table[name]()
