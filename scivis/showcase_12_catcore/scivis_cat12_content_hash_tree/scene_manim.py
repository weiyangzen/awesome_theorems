"""Auto-generated Manim CE Scene for scivis_cat12_content_hash_tree (CAT-COMP-12).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class ScivisCat12ContentHashTreeScene(Scene):
    def construct(self):
        title = Text('用指纹给全人类科学知识编号：内容寻址与 3-Click 科学星图', font_size=34).to_edge(UP)
        hook = Text('怎样把 3,399 个科学叶子、2.5 万条定理和 1,420 个算法拧成永不重复的唯一坐标？', font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
        # Beat 1 (4.0s): hash_envelope
        eq_1 = MathTex(r"SHA256(a) = SHA256(b) => a = b", font_size=36)
        cap_1 = Text('内容即地址：任何微小篡改都会立刻改变指纹', font_size=24).next_to(eq_1, DOWN)
        self.play(Write(eq_1), FadeIn(cap_1), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_1), FadeOut(cap_1))
        # Beat 2 (5.0s): three_click_tree
        eq_2 = MathTex(r"1 -> 8 L1 -> 243 L2 -> 3,399 L3", font_size=36)
        cap_2 = Text('3 次点击直达全人类科学任一细分叶子，单目录不超 35 项', font_size=24).next_to(eq_2, DOWN)
        self.play(Write(eq_2), FadeIn(cap_2), run_time=5.0)
        self.wait(0.6)
        self.play(FadeOut(eq_2), FadeOut(cap_2))
        # Beat 3 (4.0s): fiber_projection
        eq_3 = MathTex(r"pi: E -> B  (99.62% coverage)", font_size=36)
        cap_3 = Text('用格罗滕迪克纤维化实现零拷贝跨学科映射与科普漫游', font_size=24).next_to(eq_3, DOWN)
        self.play(Write(eq_3), FadeIn(cap_3), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_3), FadeOut(cap_3))
        outro = Text('内容寻址指纹 + 3 层正交划分让每条知识只存一份本体，按范畴函子零拷贝投射到全学科。', font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
