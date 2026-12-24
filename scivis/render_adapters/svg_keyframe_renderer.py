"""Deterministic zero-dependency SVG storyboard renderer for x4s.scivis_storypack.v1."""
from __future__ import annotations
import html


def render_storyboard_svg(story: dict) -> str:
    beats = story["visual_beats"]
    w, h = 1120, 420
    card_w = (w - 80 - 20 * (len(beats) - 1)) / max(1, len(beats))
    cards = []
    for idx, b in enumerate(beats):
        x = 40 + idx * (card_w + 20)
        cards.append(
            f'<rect x="{x:.1f}" y="145" width="{card_w:.1f}" height="210" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>'
            f'<text x="{x+14:.1f}" y="175" font-size="14" font-weight="bold" fill="#047857">Beat {b["beat"]} · {b["sec"]}s · {html.escape(b["visual"])}</text>'
            f'<rect x="{x+14:.1f}" y="192" width="{card_w-28:.1f}" height="64" rx="8" fill="#ECFDF5"/>'
            f'<text x="{x+card_w/2:.1f}" y="230" text-anchor="middle" font-family="monospace" font-size="15" font-weight="bold" fill="#0F172A">{html.escape(b["formula"])}</text>'
            f'<text x="{x+14:.1f}" y="285" font-size="13" fill="#334155">{html.escape(b["caption_zh"][:26])}</text>'
            f'<text x="{x+14:.1f}" y="308" font-size="12" fill="#64748B">{html.escape(b["caption_zh"][26:56])}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect width="{w}" height="{h}" fill="#FAFBFC"/>
  <rect x="20" y="18" width="{w-40}" height="106" rx="12" fill="#0F172A"/>
  <text x="40" y="54" font-size="20" font-weight="bold" fill="#FFFFFF">{html.escape(story["catcore_iso_id"])} · {html.escape(story["title_zh"])}</text>
  <text x="40" y="82" font-size="13" fill="#94A3B8">{html.escape(story["title_en"])}</text>
  <text x="40" y="106" font-size="13" fill="#34D399">Hook: {html.escape(story["intuition_hook"])}</text>
  {"".join(cards)}
  <text x="40" y="392" font-size="13" font-weight="bold" fill="#1D4ED8">Misconception Flip: {html.escape(story["misconception_flip"])}</text>
</svg>
'''
