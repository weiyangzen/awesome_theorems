"""Auto-generated Manim CE Scene for scivis_cat07_rayleigh_ritz (CAT-COMP-07).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class ScivisCat07RayleighRitzScene(Scene):
    def construct(self):
        title = Text('宇宙最懒的数学定律：瑞利商如何同时锁定量子基态与主成分？', font_size=34).to_edge(UP)
        hook = Text('为什么寻找分子的最低能量轨道和给高维数据降维解的是同一个极值问题？', font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
        # Beat 1 (4.0s): energy_bowl
        eq_1 = MathTex(r"R(x) = <x, A x> / <x, x> >= lambda_1", font_size=36)
        cap_1 = Text('任意试探波函数的期望能量都绝不会低于真实基态', font_size=24).next_to(eq_1, DOWN)
        self.play(Write(eq_1), FadeIn(cap_1), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_1), FadeOut(cap_1))
        # Beat 2 (5.0s): benzene_ring_mo
        eq_2 = MathTex(r"E_k = alpha + 2 beta cos(2*pi*k/n)", font_size=36)
        cap_2 = Text('苯环共轭大 pi 键轨道就是图拉普拉斯的特征向量', font_size=24).next_to(eq_2, DOWN)
        self.play(Write(eq_2), FadeIn(cap_2), run_time=5.0)
        self.wait(0.6)
        self.play(FadeOut(eq_2), FadeOut(cap_2))
        # Beat 3 (4.0s): pca_axis_align
        eq_3 = MathTex(r"max_v v^T C v  s.t. ||v||=1", font_size=36)
        cap_3 = Text('倒转符号即最大方差方向——数据科学与量子化学同源', font_size=24).next_to(eq_3, DOWN)
        self.play(Write(eq_3), FadeIn(cap_3), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_3), FadeOut(cap_3))
        outro = Text('对称/厄米算子的瑞利商下界 lambda_min <= <x,Ax>/<x,x> 统一了量子力学变分法与机器学习 PCA。', font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
