"""Auto-generated Manim CE Scene for scivis_cat11_henkin_self_praise (CAT-COMP-11).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class ScivisCat11HenkinSelfPraiseScene(Scene):
    def construct(self):
        title = Text('“这句话是真的”为何毫无信息量？亨金句反模型揭秘', font_size=34).to_edge(UP)
        hook = Text('为什么模型说“我 100% 确定我答对了”在逻辑上完全不能当证据？', font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
        # Beat 1 (4.0s): henkin_card
        eq_1 = MathTex(r"H <-> Prov(H)", font_size=36)
        cap_1 = Text('亨金句只宣称“我自己可证”，形成零外部约束的自洽闭环', font_size=24).next_to(eq_1, DOWN)
        self.play(Write(eq_1), FadeIn(cap_1), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_1), FadeOut(cap_1))
        # Beat 2 (5.0s): countermodel_split
        eq_2 = MathTex(r"M |= H  AND  M |/= GroundTruth", font_size=36)
        cap_2 = Text('反模型直观证明：内部自洽不等于外部正确', font_size=24).next_to(eq_2, DOWN)
        self.play(Write(eq_2), FadeIn(cap_2), run_time=5.0)
        self.wait(0.6)
        self.play(FadeOut(eq_2), FadeOut(cap_2))
        # Beat 3 (4.0s): external_oracle
        eq_3 = MathTex(r"Oracle_ext(x) -> Verified", font_size=36)
        cap_3 = Text('破除幻觉的唯一路径：把真值检验交给外部独立预言机', font_size=24).next_to(eq_3, DOWN)
        self.play(Write(eq_3), FadeIn(cap_3), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_3), FadeOut(cap_3))
        outro = Text('亨金自夸句在非标准反模型中可被赋真而不蕴含客观正确，必须靠外部可执行测试锚定真值。', font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
