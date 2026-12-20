from manim import *

class VideoCuaToi(Scene):
    def construct(self):
        self.camera.background_color = "#87CEEB"

        # Cảnh 1: tiêu đề
        chu = Text("Xin chào Việt Nam!", font="Noto Sans", color=BLACK)
        self.play(Write(chu))
        self.wait(1)
        self.play(FadeOut(chu))

        # Cảnh 2: mặt đất, mặt trời
        dat = Rectangle(width=15, height=2, color=GREEN, fill_opacity=1)
        dat.to_edge(DOWN, buff=0)
        mat_troi = Circle(radius=0.7, color=YELLOW, fill_opacity=1)
        mat_troi.to_corner(UR)
        self.play(FadeIn(dat), GrowFromCenter(mat_troi))

        # Nhân vật người que
        nguoi = VGroup(
            Circle(radius=0.35, color=BLACK).shift(UP * 1.35),
            Line(UP, DOWN * 0.3, color=BLACK),
            Line(LEFT * 0.6 + UP * 0.5, RIGHT * 0.6 + UP * 0.5, color=BLACK),
            Line(DOWN * 0.3, LEFT * 0.4 + DOWN * 1.2, color=BLACK),
            Line(DOWN * 0.3, RIGHT * 0.4 + DOWN * 1.2, color=BLACK),
        )
        nguoi.next_to(dat, UP, buff=0).shift(LEFT * 5)

        self.play(FadeIn(nguoi))
        self.play(nguoi.animate.shift(RIGHT * 8), run_time=3)
        self.play(nguoi.animate.shift(UP), rate_func=there_and_back)
        self.wait(1)
