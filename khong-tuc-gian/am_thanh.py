"""Nhạc nền tổng hợp (đàn tranh, sáo, tiếng nước) + giọng đọc. Dùng: python am_thanh.py giong1.wav giong2.wav ra.wav"""
import sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly, lfilter

SR, DUR = 44100, 15.0
VOICE_AT = (2.0, 5.2)          # khớp với lúc chữ hiện trong dung_video.py
N = int(SR * DUR)
rng = np.random.default_rng(7)


def filt(x, f, kind):
    return sosfilt(butter(2, f, kind, fs=SR, output="sos"), x)


def pluck(freq, dur=3.5, amp=1.0):
    n, p = int(SR * dur), int(SR / freq)
    x = np.zeros(n)
    x[:p] = filt(rng.uniform(-1, 1, p), 4500, "low")
    a = np.zeros(p + 2)
    a[0], a[p], a[p + 1] = 1, -0.4985, -0.4985
    return amp * lfilter([1], a, x) * np.minimum(1, np.arange(n)[::-1] / 4000)


def flute(freq, dur, amp):
    t = np.arange(int(SR * dur)) / SR
    vib = 0.005 * np.sin(2 * np.pi * 5 * t) * np.clip(t - .4, 0, 1)
    ph = 2 * np.pi * np.cumsum(freq * (1 + vib)) / SR
    tone = np.sin(ph) + .25 * np.sin(2 * ph) + .08 * np.sin(3 * ph)
    breath = filt(rng.normal(size=t.size), [freq * .9, freq * 2.5], "band") * .06
    return amp * (tone + breath) * np.clip(t / .25, 0, 1) * np.clip((dur - t) / .6, 0, 1)


def add(buf, x, at):
    i = int(at * SR)
    k = min(x.size, N - i)
    buf[i:i + k] += x[:k]


note = lambda m: 440 * 2 ** ((m - 69) / 12)
music = np.zeros(N)
for t, m, a in [(.1, 50, .9), (.5, 62, .6), (.9, 65, .6), (1.3, 69, .7), (3.3, 72, .6), (3.7, 69, .5), (4.1, 67, .5),
                (4.5, 65, .6), (5.0, 46, .9), (6.9, 65, .6), (7.3, 67, .6), (7.7, 69, .6), (8.1, 74, .8),
                (8.2, 50, .8), (9.2, 72, .5), (9.7, 69, .5), (10.2, 67, .6), (10.4, 48, .8), (11.2, 65, .5),
                (11.7, 67, .5), (12.2, 62, .8), (12.25, 50, .8), (12.4, 69, .5), (12.55, 74, .5)]:
    add(music, pluck(note(m), amp=a), t)
for t, m, d in [(7.4, 74, 1.6), (8.9, 77, 1.0), (9.8, 76, .8), (10.5, 72, 1.5), (11.9, 74, 2.8)]:
    add(music, flute(note(m), d, .12), t)
nir = int(SR * 2.2)
ir = rng.normal(size=nir) * np.exp(-np.arange(nir) / SR * 3)
wet = fftconvolve(music, ir / np.sqrt((ir ** 2).sum()))[:N]
music = music + .45 * wet

T = np.arange(N) / SR
water = filt(rng.normal(size=N), [300, 1600], "band") * (.6 + .4 * np.sin(2 * np.pi * T / 3.5))
for at in np.arange(.3, DUR - .3, .23) + rng.uniform(0, .15, len(np.arange(.3, DUR - .3, .23))):
    t = np.arange(int(.09 * SR)) / SR       # giọt nước
    f = rng.uniform(450, 1100)
    add(water, rng.uniform(.1, .5) * np.sin(2 * np.pi * (f * t + 2500 * t * t)) * np.exp(-t * 45) * np.clip(t / .004, 0, 1), at)

voice = np.zeros(N)
for path, at in zip(sys.argv[1:3], VOICE_AT):
    sr, v = wavfile.read(path)
    v = resample_poly(v.astype(float), SR, sr)
    add(voice, v / np.abs(v).max(), at)
voice = voice + .10 * fftconvolve(voice, ir / np.sqrt((ir ** 2).sum()))[:N]
env = filt(np.abs(voice), 3, "low")
duck = 1 - .5 * np.clip(env / (env.max() + 1e-9) * 2, 0, 1)

mix = .8 * voice + .30 * music / np.abs(music).max() * duck + .035 * water / np.abs(water).std() * .5
mix *= np.clip(T / .1, 0, 1) * np.clip((DUR - T) / 1.0, 0, 1)
st = np.stack([mix, np.roll(mix, 0)], 1)
wavfile.write(sys.argv[3], SR, (st / np.abs(st).max() * .9 * 32767).astype(np.int16))
