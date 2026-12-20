"""The Eggnog Riot, West Point 1826 - hoạt hình Manim, khớp theo giọng đọc."""
import json
import os
import random

import numpy as np
from manim import *

DEM, TROI, TUYET = "#0f1a2e", "#1c2c4a", "#dfe6ee"
KEM, NAU, VANG, DO = "#f5e9cf", "#3a2a22", "#f0b84a", "#b5402f"
DA, DA_TOI, XAM, XANH = "#8b8578", "#5d594f", "#7f8a99", "#22345c"
DA_NGUOI, GO, GO_TOI = "#e8b98f", "#8a5a34", "#5e3b22"
DAT = -2.3  # mặt đất; bên dưới dành cho phụ đề
R = random.Random(1826)


# ---------- hình cơ bản ----------
def hinh(mau, *diem):
    return Polygon(*[[x, y, 0] for x, y in diem], fill_color=mau, fill_opacity=1, stroke_width=0)


def o(x, y, w, h, mau, bo=0):
    r = RoundedRectangle(corner_radius=bo, width=w, height=h) if bo else Rectangle(width=w, height=h)
    return r.set_fill(mau, 1).set_stroke(width=0).move_to([x, y, 0])


def tron(x, y, r, mau):
    return Circle(radius=r).set_fill(mau, 1).set_stroke(width=0).move_to([x, y, 0])


def chu(s, co=40, mau=KEM, font="Noto Sans", rong=12.5):
    t = Text(s, font=font, font_size=co, color=mau, weight=BOLD)
    return t.scale_to_fit_width(rong) if t.width > rong else t


def tieu_de(s, co=64, mau=KEM, rong=12.5):
    return chu(s, co, mau, "Noto Serif", rong)


def bong(s, co=32, ben=-1, nen=KEM, mau=NAU):
    """Bong bóng thoại, đuôi lệch trái (-1) hoặc phải (1)."""
    t = chu(s, co, mau)
    b = o(0, 0, t.width + .6, t.height + .5, nen, .2)
    y = -b.height / 2
    x = ben * b.width * .25
    return VGroup(hinh(nen, (x - .15, y + .05), (x + .2, y + .05), (x + ben * .25, y - .35)), b, t)


# ---------- nhân vật (chân ở y=0, cao khoảng 2) ----------
def nguoi(nhin=1, vu_khi=None, si_quan=False, say=False):
    ao = XANH if si_quan else XAM
    g = VGroup(o(-.15, .3, .2, .62, "#e9e4d8" if not si_quan else "#39435a"),
               o(.15, .3, .2, .62, "#e9e4d8" if not si_quan else "#39435a"),
               o(-.13, .05, .28, .1, "#1b1b1f", .04), o(.17, .05, .28, .1, "#1b1b1f", .04))
    g.add(o(-.38, .95, .17, .62, ao, .08).rotate(-.18), hinh(ao, (-.34, .55), (.34, .55), (.28, 1.28), (-.28, 1.28)))
    if si_quan:
        g.add(*[tron(0, y, .035, VANG) for y in (.72, .9, 1.08)])
        g.add(o(-.3, 1.24, .22, .09, VANG, .04), o(.3, 1.24, .22, .09, VANG, .04))
    else:
        g.add(hinh("#f4f1ea", (-.27, 1.28), (-.17, 1.28), (.32, .6), (.22, .6)),
              hinh("#f4f1ea", (.27, 1.28), (.17, 1.28), (-.32, .6), (-.22, .6)))
    if vu_khi == "kiem":
        g.add(o(.52, 1.55, .07, 1.0, "#cfd8e2").rotate(-.15), o(.46, 1.07, .3, .07, VANG).rotate(-.15))
    elif vu_khi == "sung":
        g.add(o(.5, 1.2, .1, 1.1, GO), o(.5, 1.95, .05, .7, "#aeb7c2"))
    elif vu_khi == "gay":
        g.add(o(.55, 1.4, .13, .9, GO, .06).rotate(-.3))
    elif vu_khi == "coc":
        g.add(coc().scale(.2).move_to([.58, 1.15, 0]))
    g.add(o(.4, .98, .17, .62, ao, .08).rotate(.25 if not vu_khi else .5))
    g.add(tron(0, 1.5, .25, DA_NGUOI))
    if say:
        g.add(tron(nhin * .06 - .13, 1.44, .05, "#d9776a"), tron(nhin * .06 + .15, 1.44, .05, "#d9776a"))
    g.add(tron(nhin * .08 - .08, 1.52, .032, NAU), tron(nhin * .08 + .08, 1.52, .032, NAU))
    if si_quan:
        g.add(o(nhin * .08, 1.41, .24, .05, NAU, .02))
        g.add(hinh("#151a28", (-.45, 1.62), (.45, 1.62), (.2, 1.95), (-.2, 1.95)), o(0, 1.66, .8, .05, VANG))
    else:
        g.add(hinh("#1b1b22", (-.23, 1.64), (.23, 1.64), (.27, 2.02), (-.27, 2.02)),
              o(nhin * .08, 1.65, .5, .06, "#0c0c10", .02), tron(0, 1.83, .06, VANG), o(0, 2.1, .08, .2, DO, .04))
    return g


def dat(m, x, y=DAT):
    return m.shift([x, y, 0])


def coc():
    """Cốc eggnog, cao khoảng 2.4."""
    quai = Circle(radius=.6, stroke_color="#c9d4de", stroke_width=16).move_to([1.15, 0, 0])
    return VGroup(quai, hinh("#c9d4de", (-1, 1.2), (1, 1.2), (.8, -1.2), (-.8, -1.2)),
                  hinh("#f3d998", (-.86, .8), (.86, .8), (.7, -1.05), (-.7, -1.05)),
                  *[tron(x, .85, .26, "#fff6df") for x in (-.6, -.2, .2, .6)],
                  *[tron(x, y, .035, GO) for x, y in ((-.5, .95), (-.1, .9), (.25, 1), (.6, .9), (.05, 1.02))])


def chai(mau="#3f6b4a"):
    return VGroup(o(0, .35, .34, .7, mau, .06), o(0, .82, .13, .35, mau), o(0, 1.0, .16, .09, GO), o(0, .35, .34, .26, KEM))


def trai_linh(w=7.6, h=3.6, tang=3, cot=7):
    """Doanh trại: trả về nhóm, trong đó .cua là danh sách cửa sổ."""
    g = VGroup(o(0, h / 2, w, h, DA), o(0, h + .06, w + .3, .16, DA_TOI),
               hinh("#4a4640", (-w / 2, h + .13), (w / 2, h + .13), (w / 2 - .6, h + .75), (-w / 2 + .6, h + .75)),
               hinh(TUYET, (-w / 2 + .35, h + .5), (w / 2 - .35, h + .5), (w / 2 - .6, h + .8), (-w / 2 + .6, h + .8)))
    for x in (-w * .3, 0, w * .3):
        g.add(o(x, h + .85, .4, .7, "#6d4a3c"), o(x, h + 1.22, .48, .1, TUYET))
    cua = []
    for r in range(tang):
        for c in range(cot):
            x, y = (c - (cot - 1) / 2) * w / (cot + .3), (r + .5) * h / tang + .05
            if r == 0 and c == cot // 2:
                g.add(o(x, .5, .75, 1.0, GO_TOI), tron(x + .22, .5, .05, VANG))
                continue
            kinh = o(x, y, .5, .68, VANG)
            g.add(o(x, y, .62, .8, DA_TOI), kinh, o(x, y, .04, .68, DA_TOI), o(x, y, .5, .04, DA_TOI))
            cua.append(kinh)
    g.cua = cua
    return g


def nui(y=DAT):
    return VGroup(hinh("#16233d", (-7.2, y), (-7.2, y + 2.2), (-4.5, y + 3.4), (-1.5, y + 1.6), (1.5, y + 2.9),
                       (4.6, y + 1.5), (7.2, y + 2.6), (7.2, y)))


def nen_dem(nui_=True):
    g = VGroup(o(0, 0, 14.4, 8.2, TROI), o(0, 2.9, 14.4, 2.4, DEM).set_opacity(.5))
    for _ in range(34):
        g.add(tron(R.uniform(-7, 7), R.uniform(.8, 3.9), R.choice([.015, .022, .03]), "#c8d4ea"))
    if nui_:
        g.add(nui())
    g.add(o(0, DAT - 1, 14.4, 2, TUYET), o(0, DAT - 1.15, 14.4, 1.7, "#0b1322").set_opacity(.82))
    return g


def nen_nha(mau="#6b4b3e"):
    g = VGroup(o(0, 0, 14.4, 8.2, mau))
    for i in range(13):
        g.add(o(-7.2 + i * 1.2, 1, .03, 7, NAU).set_opacity(.35))
    g.add(o(0, DAT - .05, 14.4, .14, NAU), o(0, DAT - 1.1, 14.4, 2.0, "#1d1512"))
    return g


def cua_so_trong(x, y):
    return VGroup(o(x, y, 1.5, 1.9, GO_TOI), o(x, y, 1.26, 1.66, DEM), o(x, y, .07, 1.66, GO_TOI),
                  o(x, y, 1.26, .07, GO_TOI), o(x, y - 1, 1.7, .14, TUYET))


def ban():
    return VGroup(o(0, .95, 3, .14, GO), o(-1.2, .45, .14, .9, GO_TOI), o(1.2, .45, .14, .9, GO_TOI))


def dai_bac():
    banh = VGroup(tron(0, .55, .55, GO_TOI), tron(0, .55, .42, "#2b2320"), tron(0, .55, .1, VANG))
    for a in range(4):
        banh.add(o(0, .55, .06, .95, GO).rotate(a * PI / 4))
    return VGroup(o(-.6, .4, 1.5, .14, GO).rotate(.35), o(.45, .98, 2.1, .36, "#3c4350", .14).rotate(.14),
                  o(1.42, 1.12, .12, .46, "#2a303b").rotate(.14), banh)


def di(m, huong, giay, buoc=6, cao=.09, rf=linear):
    goc, huong = m.get_center().copy(), np.array([*huong, 0.0])
    return UpdateFromAlphaFunc(
        m, lambda mm, a: mm.move_to(goc + huong * a + UP * cao * abs(np.sin(a * PI * buoc))),
        run_time=giay, rate_func=rf)


def rung(m, giay=.4, bien=.07):
    goc = m.get_center().copy()
    return UpdateFromAlphaFunc(
        m, lambda mm, a: mm.move_to(goc + RIGHT * bien * np.sin(a * 40) * (1 - a)), run_time=giay, rate_func=linear)


class VideoCuaToi(MovingCameraScene):
    # ---------- thời gian ----------
    def nap(self):
        if os.path.exists("thoi_gian.json"):
            d = json.load(open("thoi_gian.json"))
            self.cau, self.tong = d["cau"], d["tong"]
        else:  # chưa có giọng đọc: ước tính theo độ dài câu
            from giong_doc import DAU, KICH_BAN
            t, self.cau = DAU, []
            for loi, _, nghi in KICH_BAN:
                self.cau.append([t, t + len(loi) / 15])
                t += len(loi) / 15 + nghi
            self.tong = t

    def den(self, t):
        con = t - self.renderer.time
        if con > .04:
            self.wait(con)

    def luc(self, i, phan=0.0):
        a, b = self.cau[i]
        return a + (b - a) * phan

    def dien(self, *anims, den=None, giay=.5, **kw):
        """Diễn trong `giay` giây, hoặc cho tới mốc `den`."""
        if den is not None:
            giay = max(.15, den - self.renderer.time)
        self.play(*anims, run_time=giay, **kw)

    def canh(self, i, *vat, tuyet=False):
        """Chuyển cảnh, xong đúng lúc câu i bắt đầu."""
        self.den(self.cau[i][0] - .32)
        man = o(0, 0, 14.6, 8.4, "#070c16").set_opacity(0)
        self.add(man)
        self.play(man.animate.set_opacity(1), run_time=.16)
        for m in list(self.mobjects):
            m.clear_updaters()
        self.clear()
        self.add(*vat)
        if tuyet:
            self.add(self.tuyet_roi())
        self.add(man)
        self.play(man.animate.set_opacity(0), run_time=.16)
        self.remove(man)

    def tuyet_roi(self):
        g = VGroup(*[tron(R.uniform(-7.2, 7.2), R.uniform(DAT, 4.1), R.uniform(.02, .05), WHITE).set_opacity(.8)
                     for _ in range(45)])
        v = [(R.uniform(-.25, .05), R.uniform(.5, 1.1)) for _ in g]

        def roi(mm, dt):
            for h, (vx, vy) in zip(mm, v):
                h.shift([vx * dt, -vy * dt, 0])
                if h.get_y() < DAT:
                    h.move_to([R.uniform(-7.2, 7.2), 4.1, 0])
        return g.add_updater(roi)

    def vo(self, kinh, them=(), giay=.6):
        """Làm vỡ các cửa kính."""
        manh, anims = [], []
        for k in kinh:
            c = k.get_center()
            for _ in range(5):
                s = R.uniform(.08, .17)
                m = hinh("#ffe3a0", (0, s), (s, -s * .6), (-s * .8, -s * .4)).move_to(c)
                vx, vy, q = R.uniform(-1.6, 1.6), R.uniform(.3, 1.8), R.uniform(-5, 5)
                goc = m.copy()
                manh.append(m)
                anims.append(UpdateFromAlphaFunc(
                    m, lambda mm, a, goc=goc, vx=vx, vy=vy, q=q: mm.become(goc).rotate(q * a).shift(
                        [vx * a, vy * a - 3.2 * a * a, 0]).set_opacity(1 - a ** 3), rate_func=linear))
            k.set_fill("#10141d")
        self.add(*manh)
        self.play(*anims, *them, run_time=giay)
        self.remove(*manh)

    # ---------- các cảnh ----------
    def construct(self):
        self.camera.background_color = DEM
        self.nap()
        self.mo_dau()
        self.west_point()
        self.bat_tiec()
        self.davis_xong_vao()
        self.jefferson_davis()
        self.tin_don()
        self.pha_trai()
        self.khong_ai_den()
        self.ket_an()
        self.trai_moi()
        self.ket()

    def mo_dau(self):
        nha = trai_linh().scale(.95, about_point=ORIGIN).shift([-2.6, DAT, 0])
        self.add(nen_dem(), nha, self.tuyet_roi())
        c = coc().scale(1.15).move_to([4.2, -.75, 0])
        td = VGroup(tieu_de("THE EGGNOG", 60, VANG, 5), tieu_de("RIOT", 104, KEM)).arrange(DOWN, buff=.1)
        td.move_to([4.2, 2.35, 0])
        self.den(self.luc(0, .12))
        self.dien(FadeIn(td, shift=DOWN * .3), giay=.5)
        self.den(self.luc(0, .52))
        self.vo(R.sample(nha.cua, 6))
        self.vo([k for k in nha.cua if R.random() < .3])
        self.den(self.luc(0, .8))
        goc = c.get_center().copy()
        c.shift(UP * 7)
        self.add(c)
        self.dien(c.animate.move_to(goc), giay=.35, rate_func=rush_into)
        self.dien(rung(nha), giay=.35)

    def west_point(self):
        song = VGroup(o(0, DAT + .2, 14.4, 1.9, "#274468"),
                      *[o(R.uniform(-7, 7), R.uniform(DAT - .4, DAT + 1), R.uniform(.4, 1.2), .03, "#5b7ca6")
                        for _ in range(22)])
        bo = hinh(TUYET, (-7.2, DAT + 1.1), (-7.2, DAT + 2.0), (-2.4, DAT + 1.9), (-1.2, DAT + 1.1))
        bo2 = hinh(TUYET, (7.2, DAT + 1.1), (7.2, DAT + 1.6), (5.2, DAT + 1.5), (4.4, DAT + 1.1))
        nha = trai_linh().scale(.5, about_point=ORIGIN).shift([-4.8, DAT + 1.9, 0])
        quan = VGroup(o(6.2, DAT + 2, .95, .8, GO), hinh(GO_TOI, (5.6, DAT + 2.4), (6.8, DAT + 2.4), (6.2, DAT + 2.95)),
                      o(6.2, DAT + 1.95, .28, .36, VANG))
        toi = o(0, DAT - 1.15, 14.4, 1.7, "#0b1322").set_opacity(.82)
        ngay = VGroup(tieu_de("CHRISTMAS EVE, 1826", 54, VANG), chu("West Point, New York", 34)).arrange(DOWN, buff=.2)
        ngay.move_to([1.6, 2.9, 0])
        self.canh(1, nen_dem(), song, bo, bo2, nha, quan, toi, tuyet=True)
        self.dien(FadeIn(ngay, shift=DOWN * .2), giay=.6)

        self.den(self.luc(2))
        bang = VGroup(o(0, 0, 4.4, 2.4, GO_TOI, .1), o(0, 0, 4.1, 2.1, KEM, .05))
        ve = VGroup(chai().scale(1.4).move_to([-1.2, 0, 0]),
                    Circle(radius=.85, stroke_color=DO, stroke_width=14).move_to([-1.2, 0, 0]),
                    Line([-1.8, .6, 0], [-.6, -.6, 0], color=DO, stroke_width=14))
        lenh = VGroup(tieu_de("NO", 52, DO), tieu_de("ALCOHOL", 34, NAU, 1.9)).arrange(DOWN, buff=.12).move_to([.85, 0, 0])
        bang = VGroup(bang, ve, lenh).move_to([1.6, 1.35, 0])
        self.dien(FadeOut(ngay), FadeIn(bang, scale=1.5), giay=.4)

        self.den(self.luc(3) - .1)
        thuyen = VGroup(nguoi(-1).scale(.5, about_point=ORIGIN).shift([-.6, .1, 0]), nguoi(-1).scale(.5, about_point=ORIGIN).shift([.75, .1, 0]),
                        *[VGroup(o(x, .42, .4, .5, GO, .1), o(x, .52, .42, .05, NAU), o(x, .32, .42, .05, NAU))
                          for x in (-.1, .3)],
                        hinh(GO_TOI, (-1.4, .35), (1.4, .35), (1.05, -.15), (-1.05, -.15)))
        thuyen.move_to([5.2, DAT + .65, 0])
        nuoc = o(0, DAT + .12, 14.4, .25, "#274468")
        self.add(thuyen, nuoc, toi)
        self.dien(FadeOut(bang, shift=UP), FadeIn(thuyen), giay=.3)
        self.play(di(thuyen, (-6.3, 0), max(1.5, self.luc(4) - .45 - self.renderer.time), 5, .07, smooth))

    def bat_tiec(self):
        """Nhà cắt dọc: Hitchcock ngủ bên dưới, tiệc bên trên."""
        tren = .75
        nen = VGroup(o(0, 0, 14.4, 8.2, DEM), o(0, 2.35, 12.6, 3.1, "#7a5443"), o(0, -.85, 12.6, 2.95, "#3b4256"),
                     o(0, tren - .05, 12.9, .22, NAU), o(0, DAT - .05, 14.4, .14, NAU),
                     o(0, DAT - 1.1, 14.4, 2.0, "#0b1322"), o(0, 3.95, 12.9, .22, NAU))
        giuong = VGroup(o(-3.6, DAT + .45, 3.2, .3, GO), o(-5.15, DAT + .7, .16, 1.3, GO_TOI),
                        o(-2.05, DAT + .45, .16, .8, GO_TOI), o(-4.6, DAT + .75, .8, .3, KEM, .12))
        dau = VGroup(tron(-4.5, DAT + 1.0, .26, DA_NGUOI), hinh(DO, (-4.72, DAT + 1.12), (-4.3, DAT + 1.2), (-5.0, DAT + 1.55)),
                     o(-4.35, DAT + .93, .18, .05, NAU, .02))
        chan = o(-3.1, DAT + .78, 2.0, .38, "#8c3b36", .14)
        dong_ho = VGroup(tron(1.2, -.35, .6, GO_TOI), tron(1.2, -.35, .5, KEM),
                         Line([1.2, -.35, 0], [1.2, .03, 0], color=NAU, stroke_width=6),
                         Line([1.2, -.35, 0], [1.42, -.48, 0], color=NAU, stroke_width=8))
        gio = chu("4:00 A.M.", 34, VANG).move_to([3.2, -.35, 0])
        khach = [dat(nguoi(1 if x < 0 else -1, "coc", say=True), x, tren).scale(.95, about_point=[x, tren, 0])
                 for x in (-4.6, -2.9, -1.2, 1.0, 2.7, 4.4)]
        b = ban().scale(.7, about_point=ORIGIN).shift([-.1, tren, 0])
        c = coc().scale(.28).move_to([-.1, tren + 1.05, 0])
        ngay = VGroup(*[chu("z", s, KEM) for s in (22, 30, 38)])
        for k, z in enumerate(ngay):
            z.move_to([-3.95 + k * .3, DAT + 1.45 + k * .25, 0])
        self.canh(4, nen, giuong, dau, chan, dong_ho, gio, b, c, *khach, ngay)
        nhac = VGroup(*[chu("♪", 40, VANG).move_to([x, 3.35, 0]) for x in (-3.7, -2.0, 1.9, 3.6)])
        self.dien(*[di(k, (0, 0), 1, 4, .12) for k in khach], FadeIn(nhac, shift=UP * .3), den=self.luc(4, .55))
        hit = dat(nguoi(1, si_quan=True), -1.0)
        self.remove(ngay)
        than = chu("!", 60, VANG).move_to([-4.4, DAT + 1.9, 0])
        self.dien(rung(dau), FadeIn(than, scale=2), giay=.4)
        self.den(self.luc(4, .9))
        self.dien(FadeOut(dau), FadeOut(than), FadeIn(hit, shift=UP * .3), giay=.3)

        self.den(self.luc(5) - .15)
        self.dien(hit.animate.move_to([.05 - 5.5, tren + 1, 0]), FadeOut(nhac), giay=.4)
        self.dien(*[di(k, (9, 0), 1, 8, .12) for k in khach], den=max(self.luc(5, 1) + .1, self.renderer.time + .7))

    def davis_xong_vao(self):
        cua_toi = o(-5.1, DAT + 1.45, 1.7, 2.9, "#14100e")
        khung = o(-5.1, DAT + 1.5, 2.0, 3.1, GO_TOI)
        canh_cua = VGroup(o(-5.1, DAT + 1.45, 1.7, 2.9, GO), tron(-4.45, DAT + 1.35, .08, VANG))
        khach = [dat(nguoi(-1 if x > 1 else 1, "coc", say=True), x) for x in (-1.5, .0, 2.6, 3.8)]
        b = ban().shift([1.25, DAT, 0])
        c = coc().scale(.42).move_to([1.25, DAT + 1.5, 0])
        ch = [chai().scale(.6, about_point=ORIGIN).shift([x, DAT + 1.02, 0]) for x in (.2, 2.2)]
        self.canh(6, nen_nha(), cua_so_trong(1.2, 1.9), khung, cua_toi, canh_cua, *khach, b, c, *ch)
        self.dien(*[di(k, (0, 0), 1, 3, .1) for k in khach], den=self.luc(6, .28))
        davis = dat(nguoi(1, say=True), -5.1)
        self.add(davis, *khach)
        self.dien(canh_cua.animate.stretch(.12, 0).move_to([-5.95, DAT + 1.45, 0]), giay=.18)
        self.dien(di(davis, (1.7, 0), 1, 4, .15), giay=.6)
        self.den(self.luc(6, .74))
        noi = bong("HITCHCOCK IS COMING!", 38).move_to([-2.5, 1.15, 0])
        self.dien(FadeIn(noi, scale=.6), giay=.2)
        self.den(self.luc(7) - .35)
        # máy quay lia sang: đại úy đứng sẵn ở góc phòng
        hit = dat(nguoi(-1, si_quan=True), 5.7).scale(1.15, about_point=[5.7, DAT, 0])
        self.dien(FadeIn(hit), giay=.2)
        khung_hinh = self.camera.frame
        self.dien(khung_hinh.animate.scale(.62).move_to([2.7, DAT + 1.05, 0]), FadeOut(noi), giay=.45)
        self.den(self.luc(7, 1) + .25)
        self.dien(khung_hinh.animate.scale(1 / .62).move_to(ORIGIN), giay=.35)
        self.dien(*[rung(k, bien=.05) for k in (*khach, davis)], giay=.3)

    def jefferson_davis(self):
        khung = VGroup(o(-3.6, .75, 4.0, 5.0, VANG), o(-3.6, .75, 3.6, 4.6, "#35506b"))
        d = nguoi(1).scale(1.95).move_to([-3.6, .45, 0])
        ten = tieu_de("JEFFERSON DAVIS", 54, VANG, 6.6).move_to([2.6, 1.3, 0])
        phu = chu("Future president\nof the Confederacy", 38, KEM, rong=6).move_to([2.6, -.1, 0])
        self.canh(8, nen_nha("#4a3038"), khung, d)
        self.dien(FadeIn(ten, shift=RIGHT * .3), giay=.5)
        self.den(self.luc(8, .52))
        self.dien(FadeIn(phu, shift=RIGHT * .3), giay=.5)

        hit = dat(nguoi(1, si_quan=True), -4.6)
        dv = dat(nguoi(1), -2.3)
        khungcua = o(4.2, DAT + 1.5, 2.1, 3.1, GO_TOI)
        toi = o(4.2, DAT + 1.45, 1.8, 2.9, "#14100e")
        bien = VGroup(o(4.2, 1.35, 2.2, .55, KEM, .06), chu("DAVIS", 30, NAU).move_to([4.2, 1.35, 0]))
        self.canh(9, nen_nha(), khungcua, toi, bien, hit, dv)
        lenh = bong("TO YOUR ROOM!", 36).move_to([-3.3, .75, 0])
        self.dien(FadeIn(lenh, scale=.6), giay=.2)
        self.den(self.luc(9, .5))
        self.dien(di(dv, (6.5, 0), 1, 9, .1), FadeOut(lenh), den=max(self.luc(9, 1) + .2, self.renderer.time + .9))
        cua = VGroup(o(4.2, DAT + 1.45, 1.8, 2.9, GO), tron(4.9, DAT + 1.35, .08, VANG))
        self.remove(dv)
        self.add(cua)
        self.den(self.luc(10, .3))
        z = VGroup(*[chu("z", s, KEM).move_to([5.5 + i * .3, .2 + i * .35, 0]) for i, s in enumerate((30, 40, 52))])
        self.dien(LaggedStart(*[FadeIn(k, shift=UP * .2) for k in z], lag_ratio=.4), giay=.8)

    def tin_don(self):
        xs = (-5.6, -2.8, 0, 2.8, 5.6)
        hit = dat(nguoi(1, si_quan=True), xs[0])
        hoc = [dat(nguoi(-1, say=i % 2 == 0), x) for i, x in enumerate(xs[1:])]
        self.canh(11, nen_nha("#51424f"), hit, *hoc)
        cham = [chu("psst", 30, KEM).move_to([x + 1.4, DAT + 1.9, 0]) for x in xs[1:4]]
        self.dien(LaggedStart(*[FadeIn(k, scale=.5) for k in cham], lag_ratio=.4), den=self.luc(11, 1))
        self.den(self.luc(12, .2))
        a = bong("Send for the 'com!", 34).move_to([-4.2, 1.0, 0])
        self.dien(*[FadeOut(k) for k in cham], FadeIn(a, scale=.6), giay=.25)
        self.den(self.luc(12, .62))
        nghia = VGroup(tieu_de("'com = commandant", 54, VANG)).move_to([0, 2.9, 0])
        self.dien(FadeIn(nghia, shift=DOWN * .2), giay=.35)
        self.den(self.luc(13, .05))
        b = bong("The 'com?", 30).move_to([-1.7, .75, 0])
        self.dien(FadeIn(b, scale=.6), FadeOut(a), giay=.2)
        self.den(self.luc(13, .28))
        c = bong("The bom...?", 30).move_to([1.2, .75, 0])
        self.dien(FadeIn(c, scale=.6), giay=.2)
        self.den(self.luc(13, .5))
        d = bong("THE BOMBARDIERS!", 42, 1, DO, KEM).move_to([3.8, 1.3, 0])
        self.dien(FadeIn(d, scale=.4), FadeOut(b), FadeOut(c), giay=.2)
        self.dien(*[di(k, (0, 0), 1, 1, .35) for k in hoc], giay=.35)
        self.den(self.luc(13, .78))
        sung = dai_bac().scale(1.15).move_to([-.2, 2.75, 0])
        self.dien(FadeOut(nghia), FadeIn(sung, scale=.5), giay=.3)

    def pha_trai(self):
        nha = trai_linh(9.4, 4.3, 3, 9).shift([0, DAT, 0])
        self.canh(14, nen_dem(), nha, tuyet=True)
        loai = ("kiem", "sung", "gay")
        trai = [dat(nguoi(1, loai[i % 3]), -8.2 - i * 1.0) for i in range(4)]
        phai = [dat(nguoi(-1, loai[(i + 1) % 3]), 8.2 + i * 1.0) for i in range(4)]
        self.add(*trai, *phai)
        self.dien(*[di(m, (3.9, 0), 1, 9, .14) for m in trai], *[di(m, (-3.9, 0), 1, 9, .14) for m in phai],
                  den=self.luc(14, .9))
        self.den(self.luc(15, .1))
        kinh = nha.cua[:]
        R.shuffle(kinh)
        tat_ca = trai + phai
        self.vo(kinh[:3], [di(m, (0, 0), 1, 2, .2) for m in tat_ca], .7)
        self.den(self.luc(16))
        self.vo(kinh[3:13], [rung(nha)], .6)
        self.den(self.luc(16, .33))
        ghe = VGroup(o(0, 0, .7, .1, GO), o(-.3, .4, .1, .8, GO), o(-.28, -.3, .09, .6, GO), o(.28, -.3, .09, .6, GO))
        bb = ban().scale(.5)
        nem = []
        for m, x, vx in ((ghe, -1.2, -1.5), (bb, 1.5, 1.2), (ghe.copy(), 0, .5)):
            m.move_to([x, DAT + 2.2, 0])
            goc = m.copy()
            nem.append(UpdateFromAlphaFunc(m, lambda mm, a, goc=goc, vx=vx: mm.become(goc).rotate(-vx * a).shift(
                [vx * a, 3.2 * a - 5.0 * a * a, 0]), rate_func=linear))
            self.add(m)
        self.dien(*nem, giay=.75)
        self.den(self.luc(16, .62))
        lan = VGroup(o(0, .5, 3.4, .12, GO), *[o(-1.5 + i * .5, .05, .09, .85, GO) for i in range(7)])
        lan.move_to([0, DAT + 4.4, 0])
        goc = lan.copy()
        self.add(lan)
        self.dien(UpdateFromAlphaFunc(lan, lambda mm, a: mm.become(goc).rotate(.5 * a).shift([.3 * a, -3.0 * a * a, 0])),
                  giay=.6, rate_func=linear)
        self.vo(kinh[13:20], [rung(nha, bien=.12)], .6)

    def khong_ai_den(self):
        s = np.linspace(0, 1, 40)  # con đường trống uốn lượn về phía chân trời
        tam, rong, y = .9 * np.sin(s * 5) + s * 1.6, 1.3 * (1 - s) ** 1.4 + .05, DAT + 1.5 * s ** .8
        duong = hinh("#aab6c5", *zip(tam - rong, y), *zip((tam + rong)[::-1], y[::-1]))
        doi = hinh(TUYET, (-7.2, DAT), (-7.2, DAT + 1.4), (-2, DAT + 1.65), (3, DAT + 1.5), (7.2, DAT + 1.9), (7.2, DAT))
        bien = VGroup(o(-3.6, DAT + .9, .16, 1.8, GO_TOI), o(-3.6, DAT + 1.75, 2.5, .75, GO),
                      chu("ARTILLERY", 26, KEM, rong=2.2).move_to([-3.6, DAT + 1.75, 0]), o(-3.6, DAT + 2.17, 2.5, .12, TUYET, .05))
        self.canh(17, nen_dem(), doi, duong, bien, tuyet=True)
        self.den(self.luc(17, 1) + .05)
        s = chu(". . .", 60, KEM).move_to([.3, .9, 0])
        self.dien(FadeIn(s), giay=.35)

    def ket_an(self):
        hang = VGroup()
        for i in range(19):
            r, c = (0, i) if i < 10 else (1, i - 10)
            hang.add(nguoi(1).scale(.62).move_to([-6.2 + c * .86 + r * .43, 1.55 - r * 1.75, 0]))
        so = tieu_de("19", 130, DO).move_to([4.6, 2.2, 0])
        kq = tieu_de("CONVICTED", 44, KEM, 4).move_to([4.6, .95, 0])
        self.canh(18, nen_nha("#31384a"), hang)
        gach = [Cross(h, stroke_color=DO, stroke_width=6, scale_factor=.8) for h in hang]
        self.dien(LaggedStart(*[FadeIn(g, scale=1.6) for g in gach], lag_ratio=.12), FadeIn(so, scale=1.3),
                  den=max(self.luc(18, .65), self.renderer.time + .6))
        self.dien(FadeIn(kq, shift=UP * .2), giay=.3)
        self.den(self.luc(19) - .1)
        d = dat(nguoi(-1), 4.6).scale(1.0)
        nhan = VGroup(o(0, 0, 3.6, .62, "#3f7a55", .1), chu("DAVIS: NOT CHARGED", 26, KEM, rong=3.3)).move_to([4.6, .2, 0])
        self.dien(FadeIn(d, shift=LEFT * .5), FadeOut(kq), so.animate.scale(.8).move_to([4.6, 2.5, 0]),
                  *[m.animate.set_opacity(.35) for m in (hang, *gach)], giay=.4)
        self.den(self.luc(19, .4))
        self.dien(FadeIn(nhan, scale=1.3), giay=.25)

    def trai_moi(self):
        """Nhà cắt dọc hai tầng, giữa hai tầng không có lối đi bên trong."""
        x0, x1, giua = -6.2, 1.8, DAT + 2.4
        rong, tam = x1 - x0, (x0 + x1) / 2
        nha = VGroup(o(tam, DAT + 2.45, rong + .4, 5.0, DA_TOI), o(tam, giua + 1.2, rong, 2.2, "#7a5f4d"),
                     o(tam, DAT + 1.15, rong, 2.2, "#6b5243"), o(tam, DAT + 5.05, rong + .8, .22, TUYET))
        for x in (-4.9, -2.9, -.9):
            for y in (DAT + 1.35, giua + 1.4):
                nha.add(o(x, y, .7, .95, GO_TOI), o(x, y, .56, .8, "#22345c"))
        thang = VGroup(*[o(x1 + .2 + (i + .5) * .3, giua - (i + .5) * .3 + .12, .34, .1, GO) for i in range(8)],
                       Line([x1 + .25, giua + .75, 0], [x1 + 2.65, DAT + .85, 0], color=GO_TOI, stroke_width=7))
        cua = VGroup(o(x1 + .1, DAT + 1.0, .3, 2.0, "#14100e"), o(x1 + .1, giua + 1.05, .3, 2.0, "#14100e"))
        nam = VGroup(tieu_de("1840s", 66, VANG), chu("NEW BARRACKS", 30)).arrange(DOWN, buff=.12).move_to([4.9, 2.75, 0])
        h = dat(nguoi(1), -3.4).scale(.85, about_point=[-3.4, DAT, 0])
        self.canh(20, nen_dem(), self.tuyet_roi(), nha, cua, thang, h)
        self.dien(FadeIn(nam, shift=DOWN * .2), giay=.4)
        self.den(self.luc(20, .42))
        tong = max(1.8, self.luc(20, 1) + .2 - self.renderer.time)
        self.play(di(h, (8.3, 0), tong * .42, 9, .08))
        self.play(di(h, (-2.75, 2.4), tong * .3, 6, .06))
        self.play(di(h, (-3.2, 0), tong * .28, 5, .08))
        self.den(self.luc(21, .62))
        dau = VGroup(o(0, 0, 5.2, 1.0, DO, .1), tieu_de("CROWD CONTROL", 44, KEM, 4.8)).rotate(.08).move_to([4.2, .3, 0])
        self.dien(FadeIn(dau, scale=1.8), giay=.22)
        self.dien(rung(dau), giay=.3)

    def ket(self):
        nha = trai_linh(7.0, 3.5, 3, 7).shift([0, DAT, 0])
        nam = tieu_de("1826  –  2026", 60, VANG).move_to([0, 3.35, 0])
        loai = ("kiem", "sung", "gay")
        xs = (-6.1, -5.0, -3.9, 3.9, 5.0, 6.1)

        def linh(huong):
            g = [dat(nguoi(huong * (-1 if x < 0 else 1), loai[i % 3]), x) for i, x in enumerate(xs)]
            return g
        ra = linh(1)
        self.canh(22, nen_dem(), nha, tuyet=True)
        self.dien(FadeIn(nam), giay=.5)
        self.den(self.luc(22, .45))
        self.dien(*[FadeIn(m, shift=UP * .4) for m in ra], giay=.5)
        self.den(self.luc(22, .75))
        self.dien(*[di(m, (0, 0), 1, 2, .18) for m in ra], giay=.5)
        self.den(self.luc(23, .5))
        vao = linh(-1)  # tất cả quay mặt vào chính doanh trại của mình
        self.remove(*ra)
        self.add(*vao)
        self.dien(*[di(m, (.35 if x < 0 else -.35, 0), 1, 2, .3) for m, x in zip(vao, xs)], giay=.45)
        self.den(self.luc(23, 1) + .2)
        self.vo(nha.cua, [rung(nha, bien=.1)], .8)
        het = VGroup(o(0, 0, 14.6, 8.4, "#070c16"), tieu_de("THE EGGNOG RIOT", 76, KEM).move_to([0, .6, 0]),
                     chu("West Point, Christmas 1826", 34, VANG).move_to([0, -.5, 0]))
        self.den(self.tong - 1.5)
        self.dien(FadeIn(het), giay=.4)
        self.den(self.tong)
