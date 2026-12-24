"""Auto-generated Manim CE Scene for scivis_cat05_detailed_balance (CAT-COMP-05).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class ScivisCat05DetailedBalanceScene(Scene):
    def construct(self):
        title = Text('微观可逆如何涌现宏观平衡？细致平衡与熵增之桥', font_size=34).to_edge(UP)
        hook = Text('分子每秒碰撞几十亿次，为什么房间里的空气不会突然缩到角落里？', font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
        # Beat 1 (4.0s): two_chamber_flux
        eq_1 = MathTex(r"pi_i P_{ij} = pi_j P_{ji}", font_size=36)
        cap_1 = Text('任意两个状态间的往返概率流严格相等，即细致平衡', font_size=24).next_to(eq_1, DOWN)
        self.play(Write(eq_1), FadeIn(cap_1), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_1), FadeOut(cap_1))
        # Beat 2 (5.0s): boltzmann_curve
        eq_2 = MathTex(r"F = U - T * S = -kT ln Z", font_size=36)
        cap_2 = Text('自由能极小化等价于热力学熵与香农信息熵的平衡', font_size=24).next_to(eq_2, DOWN)
        self.play(Write(eq_2), FadeIn(cap_2), run_time=5.0)
        self.wait(0.6)
        self.play(FadeOut(eq_2), FadeOut(cap_2))
        # Beat 3 (4.0s): mcmc_walk
        eq_3 = MathTex(r"sum_i pi_i P_{ij} = pi_j", font_size=36)
        cap_3 = Text('同一条守恒律驱动化学反应、种群演化与贝叶斯采样', font_size=24).next_to(eq_3, DOWN)
        self.play(Write(eq_3), FadeIn(cap_3), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_3), FadeOut(cap_3))
        outro = Text('细致平衡 pi(i)P(i->j) = pi(j)P(j->i) 把化学平衡、玻尔兹曼分布与 MCMC 采样统一在一起。', font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
