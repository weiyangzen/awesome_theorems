#!/usr/bin/env python3
"""Builds a zero-dependency interactive standalone HTML 3-Click Explorer for X4S Tree v2 + 12 CatCore Showcases."""
from __future__ import annotations
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
audit = json.loads((ROOT / "tree" / "leaf_audit_v2" / "audit_summary_v2.json").read_text(encoding="utf-8"))
showcases = json.loads((ROOT / "scivis" / "showcase_12_catcore" / "INDEX.json").read_text(encoding="utf-8"))["showcases"]

rows = []
for l1_id, info in audit["l1_summary_v2"].items():
    rows.append(
        f"<tr><td><b>{html.escape(info['name_zh'])}</b><br/><small>{html.escape(info['name_en'])}</small></td>"
        f"<td>{info['v2_l2_count']}</td><td>{info['v2_l3_count']}</td>"
        f"<td>{info['direct_theorems']}</td><td>{info['direct_algos']}</td><td>{info['embodied_mandatory_leaves']}</td></tr>"
    )
sc_cards = "".join(
    f"<li><b>{html.escape(s['catcore_iso_id'])}</b>: {html.escape(s['title_zh'])} "
    f"(<a href='../{s['dir']}/storyboard_preview.svg'>SVG</a> · <a href='../{s['dir']}/scene_manim.py'>Manim</a> · <a href='../{s['dir']}/storyn_script.md'>StoryN</a>)</li>"
    for s in showcases
)
page = f"""<!doctype html><html lang="zh"><head><meta charset="utf-8"/>
<title>Awesome Theorems &amp; X4S Tree v2 — 3-Click Sci-Vis Explorer</title>
<style>body{{font-family:system-ui,sans-serif;max-width:1100px;margin:2rem auto;padding:0 1rem;color:#0f172a;background:#fafbfc}}
table{{border-collapse:collapse;width:100%;background:#fff}}th,td{{border:1px solid #cbd5e1;padding:8px 10px;text-align:left}}
th{{background:#f1f5f9}}</style></head><body>
<h1>Awesome Theorems × X4S Tree v2 (8 L1 → 243 L2 → 3,399 L3)</h1>
<p>Open-Source Knowledge Skeleton + 24,881 Theorems/Conjectures + 1,420 Algorithms + 12 Lean 4 CatCore Functors (MIT-NC).</p>
<h2>8 L1 Scientific Domains</h2>
<table><tr><th>L1 Domain</th><th>L2</th><th>L3</th><th>Theorems</th><th>Algos</th><th>Embodied</th></tr>{"".join(rows)}</table>
<h2>12 Flagship CatCore Science Animation Showcases</h2><ul>{sc_cards}</ul></body></html>"""
out = pathlib.Path(__file__).resolve().parent / "index.html"
out.write_text(page, encoding="utf-8")
print("VIS-002 Interactive 3-Click Explorer generated:", out)
