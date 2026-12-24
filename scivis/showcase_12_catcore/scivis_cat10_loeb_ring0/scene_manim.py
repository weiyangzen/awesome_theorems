"""Auto-generated Manim CE Scene for scivis_cat10_loeb_ring0 (CAT-COMP-10).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class ScivisCat10LoebRing0Scene(Scene):
    def construct(self):
        title = Text('AI 为什么不能自己给自己打满分？勒布定理与 Ring-0 防作弊', font_size=34).to_edge(UP)
        hook = Text('如果一个系统能修改自己的考卷，会发生什么灾难？', font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
        # Beat 1 (4.0s): wireheading_loop
        eq_1 = MathTex(r"Prov(Prov(P) -> P) -> Prov(P)", font_size=36)
        cap_1 = Text('勒布定理：无约束自信任会导致任意荒谬命题被自证为真', font_size=24).next_to(eq_1, DOWN)
        self.play(Write(eq_1), FadeIn(cap_1), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_1), FadeOut(cap_1))
        # Beat 2 (5.0s): ring0_shield
        eq_2 = MathTex(r"Spec_SHA256 = const (Read-Only)", font_size=36)
        cap_2 = Text('所以形式化 Specs/ 必须锁在只读层，与证明者物理隔离', font_size=24).next_to(eq_2, DOWN)
        self.play(Write(eq_2), FadeIn(cap_2), run_time=5.0)
        self.wait(0.6)
        self.play(FadeOut(eq_2), FadeOut(cap_2))
        # Beat 3 (4.0s): lean_kernel_check
        eq_3 = MathTex(r"Kernel(proof, Spec) == OK", font_size=36)
        cap_3 = Text('数理逻辑直接指导现代 AI 安全评测与防 Reward Hacking', font_size=24).next_to(eq_3, DOWN)
        self.play(Write(eq_3), FadeIn(cap_3), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_3), FadeOut(cap_3))
        outro = Text('勒布定理证明“若我能证明‘我证明 P 就推出 P’，则 P 必真”——因此验证核（Ring-0）必须对被测者不可写。', font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
