#!/usr/bin/env python3
"""Tách một video thành từng cảnh để phân tích nhịp dựng.
  python tach_canh.py video.mp4                 # cảnh .mp4 + ảnh đại diện + âm thanh + bảng canh.csv
  python tach_canh.py video.mp4 --srt           # thêm lời thoại .srt (pip install faster-whisper)
  python tach_canh.py video.mp4 --nguong 0.08   # nhạy hơn (mặc định 0.12)
Chỉ dùng với video của bạn hoặc video bạn được phép dùng.
"""
import argparse, csv, subprocess
from pathlib import Path
import cv2

def detect(path, thr, min_len):
    cap = cv2.VideoCapture(str(path)); fps = cap.get(cv2.CAP_PROP_FPS) or 30; D, prev, n = [0.], None, 0
    while True:
        ok, f = cap.read()
        if not ok: break
        f = cv2.resize(f, (90, 160)); hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); H = []
        # so màu theo lưới 4x3: bắt được cú cắt giữa hai cảnh cùng tông màu
        for r in range(4):
            for c in range(3):
                h = cv2.calcHist([hsv[r*40:r*40+40, c*30:c*30+30]], [0, 1, 2], None, [12, 4, 4], [0, 180, 0, 256, 0, 256]); H.append(cv2.normalize(h, h, 1, 0, cv2.NORM_L1))
        if prev is not None:
            D.append(sum(cv2.compareHist(a, b, cv2.HISTCMP_BHATTACHARYYA) for a, b in zip(prev, H))/12)
        prev = H; n += 1
    cap.release(); cuts = [0]
    # cú cắt = thay đổi đủ lớn VÀ vọt hẳn so với các khung xung quanh (rung máy hay chuyển động nhanh thì không vọt)
    for i in range(1, n):
        near = D[max(1, i-6):i]+D[i+1:i+7]
        if D[i] > thr and D[i] > 2.5*max(near, default=0) and i-cuts[-1] >= min_len*fps: cuts.append(i)
    return [(a/fps, b/fps) for a, b in zip(cuts, cuts[1:]+[n])]

def ff(*a): subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *map(str, a)], check=True)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("video", type=Path); ap.add_argument("--nguong", type=float, default=.12); ap.add_argument("--ngan-nhat", type=float, default=.5); ap.add_argument("--srt", action="store_true"); ap.add_argument("--ngon-ngu"); a = ap.parse_args()
    out = Path("canh")/a.video.stem; out.mkdir(parents=True, exist_ok=True); sc = detect(a.video, a.nguong, a.ngan_nhat)
    with open(out/"canh.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh); w.writerow(["cảnh", "bắt đầu (s)", "kết thúc (s)", "dài (s)"])
        for i, (s, e) in enumerate(sc, 1):
            w.writerow([i, round(s, 2), round(e, 2), round(e-s, 2)])
            ff("-ss", f"{s:.3f}", "-i", a.video, "-t", f"{e-s:.3f}", "-c:v", "libx264", "-crf", 18, "-preset", "veryfast", "-c:a", "aac", out/f"canh-{i:02d}.mp4")
            ff("-ss", f"{(s+e)/2:.3f}", "-i", a.video, "-frames:v", 1, "-q:v", 3, out/f"canh-{i:02d}.jpg")
    has = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(a.video)], capture_output=True, text=True).stdout.strip()
    if has: ff("-i", a.video, "-vn", "-ac", 1, "-ar", 16000, out/"am-thanh.wav")
    if a.srt and has:
        from faster_whisper import WhisperModel
        f = lambda t: "%02d:%02d:%02d,%03d" % (t//3600, t//60 % 60, t % 60, int(t*1000) % 1000)
        seg, _ = WhisperModel("small", compute_type="int8").transcribe(str(out/"am-thanh.wav"), language=a.ngon_ngu)
        (out/"loi-thoai.srt").write_text("\n".join(f"{i}\n{f(s.start)} --> {f(s.end)}\n{s.text.strip()}\n" for i, s in enumerate(seg, 1)), encoding="utf-8")
    print(f"{len(sc)} cảnh, trung bình {sum(e-s for s, e in sc)/len(sc):.1f}s/cảnh -> {out}")
if __name__ == "__main__": main()
