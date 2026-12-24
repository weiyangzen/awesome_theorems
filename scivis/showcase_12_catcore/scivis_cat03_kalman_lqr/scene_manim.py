"""Auto-generated Manim CE Scene for scivis_cat03_kalman_lqr (CAT-COMP-03).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class ScivisCat03KalmanLqrScene(Scene):
    def construct(self):
        title = Text('看清世界与控制世界是镜像：卡尔曼滤波 ⇔ LQR 对偶', font_size=34).to_edge(UP)
        hook = Text('为什么“猜出火箭在哪”和“把火箭开稳”解的是同一条里卡提方程？', font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
        # Beat 1 (4.0s): noisy_orbit
        eq_1 = MathTex(r"P_{k+1} = A P A^T + Q - K R K^T", font_size=36)
        cap_1 = Text('向前推演不确定度：卡尔曼滤波不断融合噪声观测', font_size=24).next_to(eq_1, DOWN)
        self.play(Write(eq_1), FadeIn(cap_1), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_1), FadeOut(cap_1))
        # Beat 2 (5.0s): mirror_transpose
        eq_2 = MathTex(r"(A, C, Q, R) <-> (A^T, B^T, Q_c, R_c)", font_size=36)
        cap_2 = Text('把时间箭头倒过来并做转置，方程一字不差变成 LQR 控制', font_size=24).next_to(eq_2, DOWN)
        self.play(Write(eq_2), FadeIn(cap_2), run_time=5.0)
        self.wait(0.6)
        self.play(FadeOut(eq_2), FadeOut(cap_2))
        # Beat 3 (4.0s): riccati_converge
        eq_3 = MathTex(r"K* = (R + B^T P B)^-1 B^T P A", font_size=36)
        cap_3 = Text('一个不动点同时支配自动驾驶定位与机械臂稳控', font_size=24).next_to(eq_3, DOWN)
        self.play(Write(eq_3), FadeIn(cap_3), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_3), FadeOut(cap_3))
        outro = Text('时间反转 + 矩阵转置把最优观测与最优控制严格互换，感知与行动在范畴上互为对偶。', font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
