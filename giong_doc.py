"""Tạo giọng đọc (Piper), mốc thời gian và phụ đề cho video.

Kết quả: giong.wav, thoi_gian.json, eggnog_riot.srt
Chạy:    python giong_doc.py en_US-norman-medium.onnx
"""
import json
import sys
import wave

import numpy as np

# (lời để máy đọc, [các dòng phụ đề], khoảng nghỉ sau câu - giây)
# Dấu | trong phụ đề là chỗ xuống dòng.
KICH_BAN = [
    ("Cadets at America's most famous military academy once wrecked their own barracks, over eggnog.",
     ["Cadets at America's most famous|military academy", "once wrecked their own barracks|over eggnog."], .7),
    ("Christmas Eve, eighteen twenty-six. West Point.", ["Christmas Eve, 1826. West Point."], .35),
    ("The superintendent has banned alcohol.", ["The superintendent has banned alcohol."], .3),
    ("So cadets smuggle gallons of liquor across the Hudson River.",
     ["So cadets smuggle gallons of liquor|across the Hudson River."], .7),
    ("At four in the morning, Captain Hitchcock wakes up to noise.",
     ["At four in the morning,|Captain Hitchcock wakes up to noise."], .3),
    ("He breaks up one party.", ["He breaks up one party."], .5),
    ("Then, at another, a drunk cadet bursts in to warn everyone: Hitchcock is coming!",
     ["Then, at another, a drunk cadet|bursts in to warn everyone:", "Hitchcock is coming!"], .9),
    ("Hitchcock is already standing there.", ["Hitchcock is already standing there."], 1.2),
    ("That cadet was Jefferson Davis, future president of the Confederacy.",
     ["That cadet was Jefferson Davis,|future president of the Confederacy."], .4),
    ("He's sent to his room. He goes.", ["He's sent to his room. He goes."], .35),
    ("And that may have saved him.", ["And that may have saved him."], .8),
    ("Then a rumor spreads.", ["Then a rumor spreads."], .3),
    ("Hitchcock had sent for the comm, short for commandant.",
     ["Hitchcock had sent for the \"'com,\"|short for commandant."], .3),
    ("Some cadets heard he'd called the bombardiers. The artillery.",
     ["Some cadets heard he'd called|the bombardiers. The artillery."], .6),
    ("So more cadets grab weapons to defend their building.",
     ["So more cadets grab weapons|to defend their building."], .35),
    ("Then they wreck it themselves.", ["Then they wreck it themselves."], .35),
    ("Windows. Furniture. Stair railings.", ["Windows. Furniture. Stair railings."], .9),
    ("The artillery was never coming.", ["The artillery was never coming."], 1.0),
    ("Nineteen cadets were convicted.", ["Nineteen cadets were convicted."], .3),
    ("Davis wasn't charged.", ["Davis wasn't charged."], .8),
    ("When new barracks went up in the eighteen forties, you had to walk outside just to change floors.",
     ["When new barracks went up in the 1840s,", "you had to walk outside|just to change floors."], .35),
    ("West Point's historian called that crowd control.",
     ["West Point's historian called that|crowd control."], .9),
    ("Two hundred years ago this Christmas, West Point cadets armed themselves to save their barracks.",
     ["Two hundred years ago this Christmas,", "West Point cadets armed themselves|to save their barracks."], .5),
    ("The only people attacking it, were them.", ["The only people attacking it|were them."], 2.6),
]
DAU = 0.5  # im lặng đầu video


def moc(t):
    m = round(t * 1000)
    return f"{m // 3600000:02}:{m // 60000 % 60:02}:{m // 1000 % 60:02},{m % 1000:03}"


def kinh_vo(sr, to=.22):
    """Tiếng kính vỡ: nhiễu ngắn cộng vài tiếng leng keng tắt dần."""
    r = np.random.default_rng(1826)
    t = np.arange(int(sr * .7)) / sr
    x = np.diff(r.normal(size=t.size), prepend=0) * np.exp(-t * 28) * .5
    for _ in range(14):
        tre, f = r.uniform(0, .25), r.uniform(2500, 7000)
        x += (t > tre) * np.sin(2 * np.pi * f * t) * np.exp(-np.clip(t - tre, 0, None) * 30) * .25
    return x / np.abs(x).max() * to


def main():
    from piper import PiperVoice
    giong = PiperVoice.load(sys.argv[1])
    sr = giong.config.sample_rate
    doan, cau, srt, t = [np.zeros(int(DAU * sr))], [], [], DAU
    for loi, phu_de, nghi in KICH_BAN:
        with wave.open("_tam.wav", "wb") as w:
            giong.synthesize_wav(loi, w)
        with wave.open("_tam.wav", "rb") as w:
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
        ok = np.flatnonzero(np.abs(x) > .01)  # cắt khoảng lặng thừa
        x = x[max(0, ok[0] - int(.03 * sr)): ok[-1] + int(.08 * sr)]
        dai = x.size / sr
        cau.append([t, t + dai])
        tong, a = sum(map(len, phu_de)), t
        for p in phu_de:
            b = a + dai * len(p) / tong
            srt.append([a, b, p.replace("|", "\n")])
            a = b
        srt[-1][1] += min(.5, nghi * .8)
        doan += [x, np.zeros(int(nghi * sr))]
        t += (x.size + int(nghi * sr)) / sr
    y = np.concatenate(doan)
    y *= .8 / np.abs(y).max()
    a, b = cau[16]
    for luc in (a, cau[15][0] + .5, cau[23][1] + .25):
        k, i = kinh_vo(sr), int(luc * sr)
        y[i:i + k.size] += k[: y.size - i]
    with wave.open("giong.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    json.dump({"cau": cau, "tong": y.size / sr}, open("thoi_gian.json", "w"))
    with open("eggnog_riot.srt", "w", encoding="utf-8") as f:
        for i, (a, b, p) in enumerate(srt, 1):
            f.write(f"{i}\n{moc(a)} --> {moc(b)}\n{p}\n\n")
    print(f"{len(srt)} phu de, {y.size / sr:.1f} giay")


if __name__ == "__main__":
    main()
