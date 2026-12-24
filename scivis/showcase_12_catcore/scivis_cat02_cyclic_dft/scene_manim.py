"""Auto-generated Manim CE Scene for scivis_cat02_cyclic_dft (CAT-COMP-02).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class ScivisCat02CyclicDftScene(Scene):
    def construct(self):
        title = Text('循环群上的魔法旋转：为什么卷积在频域变成乘法？', font_size=34).to_edge(UP)
        hook = Text('为什么把声音拆成正弦波后，最复杂的混响计算瞬间变成了逐点相乘？', font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
        # Beat 1 (4.0s): roots_of_unity
        eq_1 = MathTex(r"omega_n = exp(-2*pi*i/n)", font_size=36)
        cap_1 = Text('把信号排在钟表圆盘上，循环平移就是群乘法', font_size=24).next_to(eq_1, DOWN)
        self.play(Write(eq_1), FadeIn(cap_1), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_1), FadeOut(cap_1))
        # Beat 2 (5.0s): conv_to_mul
        eq_2 = MathTex(r"F(f * g) = F(f) . F(g)", font_size=36)
        cap_2 = Text('群特征标把 O(N^2) 卷积直接对角化为 O(N) 乘法', font_size=24).next_to(eq_2, DOWN)
        self.play(Write(eq_2), FadeIn(cap_2), run_time=5.0)
        self.wait(0.6)
        self.play(FadeOut(eq_2), FadeOut(cap_2))
        # Beat 3 (4.0s): goertzel_spectrum
        eq_3 = MathTex(r"X[k] = sum x[t] omega^(kt)", font_size=36)
        cap_3 = Text('从 X 射线晶体衍射到 5G 通信全靠这同一条群论定理', font_size=24).next_to(eq_3, DOWN)
        self.play(Write(eq_3), FadeIn(cap_3), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_3), FadeOut(cap_3))
        outro = Text('DFT 不是神秘公式，而是有限循环群 Z_n 上平移算子的特征基对角化。', font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
