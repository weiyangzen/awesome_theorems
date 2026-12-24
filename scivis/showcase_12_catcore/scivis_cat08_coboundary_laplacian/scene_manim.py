"""Auto-generated Manim CE Scene for scivis_cat08_coboundary_laplacian (CAT-COMP-08).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class ScivisCat08CoboundaryLaplacianScene(Scene):
    def construct(self):
        title = Text('边界的边界是零：一条拓扑等式锁死电路、热扩散与麦克斯韦方程', font_size=34).to_edge(UP)
        hook = Text('基尔霍夫电流定律、扩散守恒、流体散度凭什么都长得一模一样？', font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
        # Beat 1 (4.0s): graph_incidence
        eq_1 = MathTex(r"L = B^T B,  1^T L x = 0", font_size=36)
        cap_1 = Text('每条边流出多少就流入多少，总守恒是矩阵转置的直接推论', font_size=24).next_to(eq_1, DOWN)
        self.play(Write(eq_1), FadeIn(cap_1), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_1), FadeOut(cap_1))
        # Beat 2 (5.0s): fick_diffusion
        eq_2 = MathTex(r"du/dt = D * Laplacian(u)", font_size=36)
        cap_2 = Text('热传导、地下水达西流与化学扩散全由同一算子驱动', font_size=24).next_to(eq_2, DOWN)
        self.play(Write(eq_2), FadeIn(cap_2), run_time=5.0)
        self.wait(0.6)
        self.play(FadeOut(eq_2), FadeOut(cap_2))
        # Beat 3 (4.0s): dec_mesh_curl
        eq_3 = MathTex(r"d (d omega) = 0", font_size=36)
        cap_3 = Text('边界的边界为空——物理学守恒律背后的纯几何真相', font_size=24).next_to(eq_3, DOWN)
        self.play(Write(eq_3), FadeIn(cap_3), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_3), FadeOut(cap_3))
        outro = Text('离散外微分 L = d^T d 与 d^2 = 0 在任何图和网格上自动保证通量守恒与无旋/无源分解。', font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
