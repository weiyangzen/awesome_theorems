"""Auto-generated Manim CE Scene for scivis_cat06_symplectic_verlet (CAT-COMP-06).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class ScivisCat06SymplecticVerletScene(Scene):
    def construct(self):
        title = Text('为什么模拟行星亿年不漂移？辛几何与相空间面积守恒', font_size=34).to_edge(UP)
        hook = Text('用普通欧拉法算地球公转很快就会甩出太阳系，换一行辛积分代码却能稳跑十亿年？', font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
        # Beat 1 (4.0s): euler_spiral_out
        eq_1 = MathTex(r"det(J_euler) = 1 + dt^2 > 1", font_size=36)
        cap_1 = Text('显式欧拉法每步悄悄放大相空间面积，能量必然爆炸', font_size=24).next_to(eq_1, DOWN)
        self.play(Write(eq_1), FadeIn(cap_1), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_1), FadeOut(cap_1))
        # Beat 2 (5.0s): verlet_shear
        eq_2 = MathTex(r"det(J_verlet) = 1", font_size=36)
        cap_2 = Text('Verlet 蛙跳把演化拆成剪切映射，面积严格保 1', font_size=24).next_to(eq_2, DOWN)
        self.play(Write(eq_2), FadeIn(cap_2), run_time=5.0)
        self.wait(0.6)
        self.play(FadeOut(eq_2), FadeOut(cap_2))
        # Beat 3 (4.0s): kepler_ellipse
        eq_3 = MathTex(r"M = E - e sin(E)", font_size=36)
        cap_3 = Text('行星轨道、分子动力学与生态捕食环共享同一条辛几何不变量', font_size=24).next_to(eq_3, DOWN)
        self.play(Write(eq_3), FadeIn(cap_3), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_3), FadeOut(cap_3))
        outro = Text('辛积分器精确保持雅可比行列式 det(J) = 1，守住的是哈密顿流的相空间面积而非单步截断误差。', font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
