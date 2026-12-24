"""Export x4s.scivis_storypack.v1 into StoryN v8 compatible plain-text director beat sheet."""
from __future__ import annotations


def export_storyn_script(story: dict) -> str:
    lines = [
        f"# {story['catcore_iso_id']} · {story['title_zh']}",
        f"- Story ID: `{story['story_id']}`",
        f"- Lean 4 Theorem Witness: `{story['lean4_theorem']}`",
        f"- Intuition Hook: {story['intuition_hook']}",
        f"- Misconception Flip: {story['misconception_flip']}",
        "",
        "## Beat Sheet",
        "| Beat | Duration (s) | Visual Anchor | Formula | Narration (ZH) |",
        "|---:|---:|---|---|---|",
    ]
    for b in story["visual_beats"]:
        lines.append(f"| {b['beat']} | {b['sec']} | `{b['visual']}` | `{b['formula']}` | {b['caption_zh']} |")
    lines.append("")
    lines.append("## Public Source Refs")
    for ref in story["source_public_refs"]:
        lines.append(f"- `{ref}`")
    return "\n".join(lines) + "\n"
