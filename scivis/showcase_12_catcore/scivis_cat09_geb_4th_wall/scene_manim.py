"""Auto-generated Manim CE Scene for scivis_cat09_geb_4th_wall (CAT-COMP-09).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class ScivisCat09Geb4thWallScene(Scene):
    def construct(self):
        title = Text('当镜子照见镜子：哥德尔不动点与打破第四面墙的数学本质', font_size=34).to_edge(UP)
        hook = Text('电影角色突然转头对你说话，和哥德尔不完备定理用的是同一个对角化不动点？', font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
        # Beat 1 (4.0s): diagonal_mirror
        eq_1 = MathTex(r"f(code(G)) = G", font_size=36)
        cap_1 = Text('把代码喂给自己：对角化构造出谈论自身真假的句子', font_size=24).next_to(eq_1, DOWN)
        self.play(Write(eq_1), FadeIn(cap_1), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_1), FadeOut(cap_1))
        # Beat 2 (5.0s): reflective_tower
        eq_2 = MathTex(r"Level_n -> Meta(Level_n)", font_size=36)
        cap_2 = Text('角色意识到自己在剧本里，本质是跨层反射映射', font_size=24).next_to(eq_2, DOWN)
        self.play(Write(eq_2), FadeIn(cap_2), run_time=5.0)
        self.wait(0.6)
        self.play(FadeOut(eq_2), FadeOut(cap_2))
        # Beat 3 (4.0s): strange_loop_ring
        eq_3 = MathTex(r"Fix(F) ~= F(Fix(F))", font_size=36)
        cap_3 = Text('GEB 怪圈连接了数理逻辑、编译器自举与艺术破壁', font_size=24).next_to(eq_3, DOWN)
        self.play(Write(eq_3), FadeIn(cap_3), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_3), FadeOut(cap_3))
        outro = Text('自指不是悖论玩笑：反射塔上的 Lawvere 不动点定理揭示了语言谈论自身时的严格结构边界。', font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
