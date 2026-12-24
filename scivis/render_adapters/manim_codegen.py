"""Compile a x4s.scivis_storypack.v1 JSON into a runnable Manim CE Python Scene."""
from __future__ import annotations
import ast, json, pathlib


def compile_manim_scene(story: dict) -> str:
    cls_name = "".join(w.capitalize() for w in story["story_id"].replace("-", "_").split("_")) + "Scene"
    beats_code = []
    for b in story["visual_beats"]:
        beats_code.append(
            f'        # Beat {b["beat"]} ({b["sec"]}s): {b["visual"]}\n'
            f'        eq_{b["beat"]} = MathTex(r"{b["formula"]}", font_size=36)\n'
            f'        cap_{b["beat"]} = Text({b["caption_zh"]!r}, font_size=24).next_to(eq_{b["beat"]}, DOWN)\n'
            f'        self.play(Write(eq_{b["beat"]}), FadeIn(cap_{b["beat"]}), run_time={b["sec"]})\n'
            f'        self.wait(0.6)\n'
            f'        self.play(FadeOut(eq_{b["beat"]}), FadeOut(cap_{b["beat"]}))'
        )
    src = f'''"""Auto-generated Manim CE Scene for {story["story_id"]} ({story["catcore_iso_id"]}).
License: MIT-NC | Source: weiyangzen/awesome_theorems
"""
from manim import Scene, Text, MathTex, Write, FadeIn, FadeOut, DOWN, UP


class {cls_name}(Scene):
    def construct(self):
        title = Text({story["title_zh"]!r}, font_size=34).to_edge(UP)
        hook = Text({story["intuition_hook"]!r}, font_size=22).next_to(title, DOWN)
        self.play(FadeIn(title), FadeIn(hook))
        self.wait(1.0)
        self.play(FadeOut(hook))
{chr(10).join(beats_code)}
        outro = Text({story["misconception_flip"]!r}, font_size=20)
        self.play(FadeIn(outro))
        self.wait(1.5)
'''
    ast.parse(src)  # Syntax verification!
    return src
