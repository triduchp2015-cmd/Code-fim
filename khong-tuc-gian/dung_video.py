"""Làm bức tranh thủy mặc chuyển động. Dùng: python dung_video.py amthanh.wav ra.mp4 [giây_xem_thử ...]"""
import os
import subprocess
import sys
from multiprocessing import get_context
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, DUR = 1080, 1920, 30, 15.0
ART_DY, TEXT_DY, CUT = 330, 170, 436      # vị trí tranh / chữ trong khung dọc 9:16
LINE_AT = ((1.9, 3.5), (5.1, 7.0))        # thời gian viết từng dòng chữ

src = cv2.imread(os.path.join(HERE, "tranh.png")).astype(np.float32) / 255
h, w = src.shape[:2]
Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
rng = np.random.default_rng(3)


def poly(*pts):
    m = np.zeros((h, w), np.uint8)
    cv2.fillPoly(m, [np.array(pts, np.int32)], 1)
    return m


def noise(hh, ww, scales):
    out = sum(a * cv2.resize(rng.random((hh // s + 2, ww // s + 2)).astype(np.float32), (ww, hh), interpolation=cv2.INTER_CUBIC)
              for s, a in scales)
    return (out - out.min()) / (out.max() - out.min())


def ease(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


# --- Vùng tranh ---
rocks = (poly((0, 0), (1080, 0), (1080, 600), (805, 640), (600, 612), (612, 690), (495, 705), (495, 752), (385, 768),
              (225, 780), (225, 814), (140, 820), (140, 850), (0, 862))
         | poly((1080, 430), (930, 520), (840, 600), (800, 690), (745, 745), (712, 828), (765, 838), (835, 897), (960, 904), (1080, 914))
         | poly((680, 1440), (720, 1385), (820, 1340), (830, 1310), (930, 1290), (965, 1210), (1080, 1135), (1080, 1440)))
cv2.circle(rocks, (896, 1256), 80, 1, -1)              # logo đứng yên
cv2.rectangle(rocks, (782, 1036), (1066, 1084), 1, -1)  # tên kênh đứng yên
boat = (poly((0, 1055), (160, 1034), (175, 935), (200, 865), (245, 828), (246, 735), (275, 718), (300, 733), (345, 768),
             (352, 860), (385, 925), (430, 918), (440, 878), (515, 808), (578, 736), (598, 748), (530, 830), (478, 900),
             (465, 962), (610, 925), (712, 948), (692, 1020), (600, 1130), (480, 1192), (300, 1242), (0, 1332))
        | poly((130, 1240), (180, 1240), (62, 1390), (28, 1390)))
dist = lambda m: cv2.distanceTransform((1 - m).astype(np.uint8), cv2.DIST_L2, 5)
d_boat = dist(boat)
d_solid = np.minimum(dist(rocks), d_boat)
near_rock = cv2.GaussianBlur(rocks.astype(np.float32), (0, 0), 12)
w_boat = np.exp(-(d_boat / (55 - 35 * near_rock)) ** 2)
depth = np.clip((Y - 600) / 700, 0, 1)                 # càng gần càng chảy mạnh
taper = np.clip((d_solid - 2) / 30, 0, 1)

# Hướng dòng chảy: xa thì xuôi xuống, gần thì trôi ngược mạn thuyền
near = ease((Y - 760) / 200)
hull = ease((Y - 1000) / 180) * ease((760 - X) / 250)
fx = -.35 * (1 - near) - .95 * near
fy = .9 * (1 - near) + near * (.08 + .40 * hull)
amp = np.minimum(18 + 34 * depth, .75 * d_solid)
fx, fy = fx * amp, fy * amp

w_head = np.exp(-(((X - 300) / 62) ** 2 + ((Y - 800) / 75) ** 2) ** 2)
w_beard = np.exp(-(((X - 328) / 26) ** 2 + ((Y - 905) / 45) ** 2)) * np.clip((Y - 845) / 60, 0, 1)
w_sleeve = np.exp(-(((X - 470) / 40) ** 2 + ((Y - 1020) / 55) ** 2))

# --- Chữ: tách từng nét để "viết" dần từ trái sang phải ---
ink = 1 - src[:, :, 1]
n, lab, st, cen = cv2.connectedComponentsWithStats((ink[:CUT] > .12).astype(np.uint8), connectivity=8)
text = np.zeros((2, CUT, w), np.float32)
for i in range(1, n):
    if st[i, 4] < 12 or st[i, 1] > 428:
        continue
    line = int(cen[i, 1] > 238)
    m = cv2.dilate((lab == i).astype(np.uint8), np.ones((3, 3)))
    text[line] = np.maximum(text[line], m * ink[:CUT])
wob = noise(CUT, w, [(40, 1), (9, .5)])

# --- Giấy, viền mực loang, sương, mặt trời ---
paper = np.array([.905, .955, .975], np.float32) * (1 - .035 * noise(H, W, [(300, 1), (40, .3), (3, .25)])[..., None])
gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
bleed = noise(H, W, [(220, 1), (60, .5), (14, .2)])
bleed = .55 * bleed + .45 * np.hypot((gx - 300) / 900, (gy - 1230) / 900).clip(0, 1.4) / 1.4
bleed = (bleed - bleed.min()) / (bleed.max() - bleed.min())
bottom = noise(h, w, [(90, 1), (20, .5), (5, .3)])
bottom = np.clip((h - Y - 8 - 70 * bottom) / 40, 0, 1)
top = np.clip((Y - CUT) / 10, 0, 1)
mist = noise(360, W * 2 + 200, [(150, 1), (70, .6), (30, .2)])
mist = np.clip((mist - .42) * 2.4, 0, 1)
ridge = np.array([(0, 560), (490, 522), (560, 496), (600, 512), (655, 490), (722, 457), (800, 500), (848, 485), (930, 515), (1080, 560)], np.float32)
ridge_y = np.interp(np.arange(W), ridge[:, 0], ridge[:, 1])


def warp_art(t):
    s = np.sin
    ang = np.deg2rad(.75) * s(2 * np.pi * t / 4.2)
    bx = 4 * s(2 * np.pi * t / 5.6)
    by = 7 * s(2 * np.pi * t / 4.2 + .8)
    dx = w_boat * (bx - ang * (Y - 1150))
    dy = w_boat * (by + ang * (X - 330))
    a2 = np.deg2rad(1.8) * s(2 * np.pi * t / 5 + 1)     # gật đầu nhẹ
    dx += -a2 * (Y - 880) * w_head + w_beard * (5 * s(2 * np.pi * t / 2.4 + Y / 40)) + w_sleeve * 3 * s(2 * np.pi * t / 2.9 + Y / 45)
    dy += a2 * (X - 290) * w_head
    rip = taper * (1 + 2.5 * depth)
    dx += rip * s(Y / 13 + 2.4 * t + X / 70)
    dy += rip * .9 * s(X / 34 - 2.1 * t + Y / 25)
    out = 0
    for k in (0, .5):                                   # hai pha hòa nhau -> nước chảy liên tục
        p = (t / 2.6 + k) % 1
        wt = 1 - abs(2 * p - 1)
        out = out + wt * cv2.remap(src, (X - dx - fx * (p - .5) * 1.5).astype(np.float32), (Y - dy - fy * (p - .5) * 1.5).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return np.clip(out, 0, 1), by


def rings(img, t, by):
    """Vòng sóng lan ra từ đầu sào."""
    lay = np.zeros((h, w), np.float32)
    for k in range(3):
        p = (t / 3.2 + k / 3) % 1
        r = 14 + 120 * p
        cv2.ellipse(lay, (int(48 * 8), int((1382 + by * .4) * 8)), (int(r * 8), int(r * .27 * 8)), 0, 15, 330, float((1 - p) ** 1.3 * .75), 2, cv2.LINE_AA, 3)
    lay *= np.clip((d_boat + 1) / 4, 0, 1)
    return img * (1 - lay[..., None] * .8)


def birds(img, t):
    lay = np.zeros((H, W), np.float32)
    for i, (ox, oy, sz) in enumerate([(0, 0, 21), (-62, 26, 17), (-50, -30, 15), (-118, 48, 14), (-112, -52, 12)]):
        x = -40 + (t - 6.4) * 175 + ox
        y = 735 - (t - 6.4) * 13 + oy + 6 * np.sin(t * 1.7 + i)
        if not -60 < x < W + 60:
            continue
        f = np.sin(t * 9 + i * 1.3)
        u = np.linspace(0, 1, 9)
        for sd in (-1, 1):
            px = x + sd * sz * u
            py = y - sz * (.75 * f * u + .45 * np.sin(np.pi * u))
            pts = np.stack([px, py], 1)
            for j in range(8):
                cv2.line(lay, tuple((pts[j] * 8).astype(int)), tuple((pts[j + 1] * 8).astype(int)), .88, max(1, 4 - j // 2), cv2.LINE_AA, 3)
    return img * (1 - lay[..., None])


def frame(t):
    art, by = warp_art(t)
    art = rings(art, t, by)
    alpha = (top * bottom)[..., None]
    art = 1 - (1 - art) * alpha

    # máy quay tiến chậm; phần tranh đặt dưới phần chữ
    z = 1 + .05 * ease(t / DUR)
    M = np.float32([[z, 0, 760 * (1 - z)], [0, z, ART_DY + 900 * (1 - z)]])
    big = cv2.warpAffine(art, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(1, 1, 1))

    # mặt trời lên khi "thấy lối đi"
    up = ease((t - 5.0) / 3.5)
    cx, cy, r = 722 * z + 760 * (1 - z), 905 - 135 * up, 74
    ry = np.interp(np.arange(W), np.arange(W) * z + M[0, 2], ridge_y * z + M[1, 2])
    above = np.clip((ry[None, :] - gy) / 2, 0, 1)
    dd = np.hypot(gx - cx, gy - cy)
    disc = np.clip((r - dd) / 2.5 + .5, 0, 1) * above * min(1, up * 3) * (.80 + .15 * bleed)
    glow = np.exp(-(dd / 330) ** 2) * up * .42
    river = np.exp(-((gx - (690 - .12 * (gy - 900))) / (90 + .30 * np.clip(gy - 900, 0, 900))) ** 2) * np.clip((gy - 900) / 80, 0, 1) * np.clip((1650 - gy) / 500, 0, 1) * up
    river *= .34 + .10 * np.sin(gy / 11 - 5 * t + gx / 60)
    tint = 1 - (glow + river)[..., None] * np.array([.62, .27, .02], np.float32)
    red = np.array([.20, .27, .84], np.float32)
    canvas = tint * (1 - disc[..., None] * (1 - red)) * big

    # sương trôi ngang chân núi
    off = int(t * 26)
    band = np.zeros((H, W), np.float32)
    band[790:1150] = mist[:, W + 100 - off:2 * W + 100 - off] * np.sin(np.linspace(0, np.pi, 360))[:, None] ** 1.3
    canvas = canvas + (1 - canvas) * (band * .72)[..., None]
    canvas = birds(canvas, t)

    # mở đầu: tranh loang ra như mực thấm giấy
    rv = np.clip((ease(t / 2.3) * 1.25 - bleed) / .13, 0, 1)[..., None]
    canvas = 1 - (1 - canvas) * rv

    for i, (a, b) in enumerate(LINE_AT):
        if t > a:
            edge = 130 + (t - a) / (b - a) * 860
            vis = np.clip((edge - np.arange(w)[None, :] - 45 * wob) / 28, 0, 1)
            lay = text[i] * vis
            canvas[TEXT_DY:TEXT_DY + CUT] *= 1 - lay[..., None] * .97
    return (np.clip(canvas * paper, 0, 1) * 255 + .5).astype(np.uint8)


if __name__ == "__main__":
    audio, out = sys.argv[1:3]
    if sys.argv[3:]:
        cv2.imwrite(out, np.hstack([frame(float(t)) for t in sys.argv[3:]]))
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", audio, "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    cv2.setNumThreads(1)
    with get_context("fork").Pool(max(1, os.cpu_count() or 2)) as pool:
        for img in pool.imap(frame, [k / FPS for k in range(int(DUR * FPS))]):
            p.stdin.write(img.tobytes())
    p.stdin.close()
    sys.exit(p.wait())
