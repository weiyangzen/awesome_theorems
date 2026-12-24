"""Auto-generated Manim CE Scene for scivis_cat01_arma_iir (CAT-COMP-01).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class ScivisCat01ArmaIirScene(Scene):
    def construct(self):
        title = Text('从时间序列到降噪耳机：ARMA 与 FIR/IIR 的范畴同构', font_size=34).to_edge(UP)
        hook = Text('为什么预测股价的 ARMA 和降噪耳机的 IIR 滤波器是同一张电路图？', font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
        # Beat 1 (4.0s): delay_register
        eq_1 = MathTex(r"H(z) = B(z) / A(z)", font_size=36)
        cap_1 = Text('把过去输入与过去输出连成反馈环，这就是 ARMA 与 IIR 的共同骨架', font_size=24).next_to(eq_1, DOWN)
        self.play(Write(eq_1), FadeIn(cap_1), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_1), FadeOut(cap_1))
        # Beat 2 (5.0s): pole_zero_circle
        eq_2 = MathTex(r"|p_k| < 1", font_size=36)
        cap_2 = Text('只要极点落在单位圆内，系统就永远稳定收敛不会啸叫', font_size=24).next_to(eq_2, DOWN)
        self.play(Write(eq_2), FadeIn(cap_2), run_time=5.0)
        self.wait(0.6)
        self.play(FadeOut(eq_2), FadeOut(cap_2))
        # Beat 3 (4.0s): biquad_waveform
        eq_3 = MathTex(r"y[n] = sum b_k x[n-k] - sum a_k y[n-k]", font_size=36)
        cap_3 = Text('一段 10 行 Biquad 代码同时运行经济学预测与主动降噪', font_size=24).next_to(eq_3, DOWN)
        self.play(Write(eq_3), FadeIn(cap_3), run_time=4.0)
        self.wait(0.6)
        self.play(FadeOut(eq_3), FadeOut(cap_3))
        outro = Text('统计与信号处理并非两套理论，Z 变换把两者压缩成同一个有理传递函数 H(z)=B(z)/A(z)。', font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
