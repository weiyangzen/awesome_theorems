"""Auto-generated Manim CE Scene for scivis_cat04_semiring_dp (CAT-COMP-04).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class ScivisCat04SemiringDpScene(Scene):
    def construct(self):
        title = Text('换一对加号乘号，导航、解码、基因比对变成同一个算法', font_size=34).to_edge(UP)
        hook = Text('高德地图找最短路、手机纠正信号误码、生物学家比对 DNA 凭什么共用同一份代码？', font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
        # Beat 1 (4.0s): semiring_swap
        eq_1 = MathTex(r"(min, +) | (max, +) | (+, *)", font_size=36)
        cap_1 = Text('把普通加法换成 min 或 max，乘法换成加法', font_size=24).next_to(eq_1, DOWN)
        self.play(Write(eq_1), FadeIn(cap_1), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_1), FadeOut(cap_1))
        # Beat 2 (5.0s): trellis_grid
        eq_2 = MathTex(r"dp[v] = oplus_{u->v} (dp[u] otimes w(u,v))", font_size=36)
        cap_2 = Text('最短路、维特比解码与 Needleman-Wunsch 基因比对完全同构', font_size=24).next_to(eq_2, DOWN)
        self.play(Write(eq_2), FadeIn(cap_2), run_time=5.0)
        self.wait(0.6)
        self.play(FadeOut(eq_2), FadeOut(cap_2))
        # Beat 3 (4.0s): dna_align_anim
        eq_3 = MathTex(r"O(|V| + |E|)", font_size=36)
        cap_3 = Text('抽象出半环骨架后，一门算法通吃三大工程领域', font_size=24).next_to(eq_3, DOWN)
        self.play(Write(eq_3), FadeIn(cap_3), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_3), FadeOut(cap_3))
        outro = Text('只要满足半环分配律 (S, +, *), 动态规划消元就是同一个函子在不同代数结构上的实例化。', font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
