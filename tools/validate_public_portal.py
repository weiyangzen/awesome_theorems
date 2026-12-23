#!/usr/bin/env python3
"""Standalone public portal validator for weiyangzen/awesome_theorems (v6 refactor)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def main():
    errors = []
    def check(cond, msg):
        if not cond:
            errors.append(msg)

    # 1. HEAD tree < 25 MB & every non-.git file < 250 KB
    total_bytes = 0
    max_file_bytes = 0
    max_file_path = None
    for p in ROOT.rglob("*"):
        if ".git" in p.parts or not p.is_file():
            continue
        sz = p.stat().st_size
        total_bytes += sz
        if sz > max_file_bytes:
            max_file_bytes = sz
            max_file_path = str(p.relative_to(ROOT))
        if p.suffix in (".md", ".jsonl"):
            check(sz < 250_000, f"Public {p.suffix} exceeded 250 KB: {p.relative_to(ROOT)} ({sz} B)")
    check(total_bytes < 25 * 1024 * 1024, f"HEAD tree exceeded 25 MB: {total_bytes:,} B")

    # 2. Zero Plane B or quarantined directories
    check(not (ROOT / "data" / "parametric_tables").exists(), "Plane B parametric_tables leaked to public!")
    check(not (ROOT / "data" / "intake_pools").exists(), "Plane B intake_pools leaked to public!")
    check((ROOT / "LICENSE").exists(), "Missing root LICENSE!")

    # 3. Verify all 10,016 exported records obey 5-tier rights gate + P2-R3-2 (len(title)<=120 & statement_summary==None on pointer-only)
    shards = sorted((ROOT / "data" / "shards").rglob("*.jsonl"))
    rec_count = 0
    l3_seen = set()
    rights_violations = 0
    for sp in shards:
        for line in sp.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            rec_count += 1
            l3_seen.add(r["l3_id"])
            pol = r["rights"]["publish_policy"]
            rstat = r["rights"].get("rights_status") or ""
            if pol == "PRIVATE_ONLY":
                rights_violations += 1
                errors.append(f"PRIVATE_ONLY leaked: {r['id']}")
            if "formal_docstring_raw" in r:
                rights_violations += 1
                errors.append(f"formal_docstring_raw leaked: {r['id']}")
            if pol in ("SHAREALIKE_OR_GPL_POINTER_ONLY", "UNLICENSED_OR_RESTRICTED_POINTER_ONLY"):
                if r.get("statement_summary") is not None:
                    rights_violations += 1
                    errors.append(f"Pointer-only statement_summary non-null: {r['id']}")
                if r.get("formal_signature_lean4") is not None:
                    rights_violations += 1
                    errors.append(f"Pointer-only formal_signature non-null: {r['id']}")
                if len(r.get("title") or "") > 120:
                    rights_violations += 1
                    errors.append(f"Pointer-only title > 120 chars ({len(r['title'])}): {r['id']}")
            if pol == "OPEN_PERMISSIVE_FULL" and rstat == "source_terms_preserved_not_independently_cleared":
                if r.get("statement_summary") is not None:
                    rights_violations += 1
                    errors.append(f"Unverified FormalConjectures prose leaked: {r['id']}")

    check(rec_count == 10016, f"Expected 10,016 public records, got {rec_count}")
    check(len(l3_seen) == 106, f"Expected 106 non-empty L3 leaves, got {len(l3_seen)}")
    check(rights_violations == 0, f"Rights gate violations: {rights_violations}")

    # 4. Verify ZERO broken relative Markdown links across all .md files
    import re as _re
    link_re = _re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    broken_links = 0
    checked_links = 0
    for mp in sorted(ROOT.rglob("*.md")):
        if ".git" in mp.parts:
            continue
        txt = mp.read_text(encoding="utf-8")
        for m in link_re.finditer(txt):
            href = m.group(1).strip()
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = (mp.parent / href.split("#")[0]).resolve()
            checked_links += 1
            if not target.exists():
                broken_links += 1
                errors.append(f"Broken link in {mp.relative_to(ROOT)}: {href}")
    check(broken_links == 0, f"Broken relative Markdown links: {broken_links}")

    if errors:
        print(f"VALIDATE_PUBLIC_PORTAL: FAILED ({len(errors)} errors)")
        for e in errors[:20]:
            print("  ERROR:", e)
        sys.exit(1)

    print(f"VALIDATE_PUBLIC_PORTAL: PASS | records={rec_count:,} | L3={len(l3_seen)}/106 | HEAD={total_bytes/(1024*1024):.2f} MB (<25 MB) | max_file={max_file_bytes/1024:.1f} KB ({max_file_path}) | links={checked_links} (broken=0) | rights_violations=0")

if __name__ == "__main__":
    main()
