#!/usr/bin/env python3
"""Air-Gap Zero-Leak & License Integrity Scanner for weiyangzen/awesome_theorems.
Scans EVERY file in the working tree (including this scanner itself — NO self-skip)
plus Git commit logs for:
  1. Generic private/LAN IPs (RFC1918), local workstation/NAS absolute paths, and API credentials.
  2. SHA-256-hashed denylist of internal infrastructure / private repository tokens (zero plaintext leakage).
  3. Oversized blobs (>20 MB), total repository footprint (<150 MB), and MIT-NC LICENSE presence.
"""
from __future__ import annotations
import argparse, hashlib, json, os, pathlib, re, subprocess, sys

# Generic structural regexes constructed via concatenation so the script never self-matches.
GENERIC_PATTERNS = {
    "rfc1918_private_ip": re.compile(
        r"\b(?:192" + r"\.168\.\d+\.\d+|10\.\d+\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+)\b"
    ),
    "local_or_nas_abs_path": re.compile(
        r"(?:^|[\s\x22\x27`(=])(?:/" + r"Users/|/" + r"home/|/" + r"volume\d+/)[A-Za-z0-9_.-]+"
    ),
    "credential_secret": re.compile(
        r"\b(?:" + "sk-" + r"[A-Za-z0-9]{20,}|" + "ghp_" + r"[A-Za-z0-9]{20,}|"
        + "gho_" + r"[A-Za-z0-9]{20,}|" + "AKIA" + r"[0-9A-Z]{16})\b"
    ),
    "private_key_block": re.compile(r"-----BEGIN [A-Z ]+ " + r"PRIVATE KEY-----"),
}

# SHA-256 digests of forbidden internal/private identifiers (zero plaintext exposure in public repo).
FORBIDDEN_TOKEN_SHA256 = {
    "41f6f655f226697d5f6b22bc038454bf843578a30eab17bb3dd5b2ed6d68c927",
    "44ec21cc6dd20eb06a2fce00b86b62318f00abe35eb0190cdaf6acb944e3b313",
    "50b2a61743663325520f994d821c9c5c01e3045a3d1f2801da1b6c4c36991d03",
    "546800ea9d6a4548f513faf2a446a1edf400bac78af80158d79a3ac96fb3002a",
    "57aefd0b0ad3391aec22ba27a1a434449d171a66375daf676a14459432ea5220",
    "60471d90ca2960b67913c903d22a720ecdb161df44225718e64b961df6c7e603",
    "6797cce9e5046e767b9189cc35fe53e90cffc132840e2f027f0e8a5dc7ac6834",
    "697a4d1db1500789a2d5e828bec1d89b252cb2c8114874ba9705bd4e91eccca0",
    "7cca0dd5662a4c38e7fadd4c5af1b54611eea23c48ed12a121c9b8801dbfeabe",
    "7e0bb4e9af62203d4b2b309af3d80bd0b454fbfb5ef4ec73c27574c4bfa58a28",
    "979f98b9ba8eb14df0cf7f73a36f7e9245b66e24e9261527fc42f39324628530",
    "9ecf4c9e6af56aee27a2e75d7b7de44d4042de00068560c2ef28e4e5af89fa04",
    "b244e241bd4e77fb952eefd86e72fb50ed449b634c441ead977152a0d459b61d",
    "b93d54ff73022aa815b1777c5eb1a6edf46a4035219ceca78ee83e52f0b0f0d0",
    "bbf524a1d1376029d3eaf9c692bb613405f438baaebfa1488ff269f650b12396",
    "bc57e849a1e4a48ce6d4b8a6796b6794f85c68ca1f1c61dd47328889339b2e4c",
    "be28857ba0f6b8bc7961a73df30cc3c312e95f3e992ba6b5f48a535ebfda050a",
    "be5fe9713194bc89ade4ac4effa6243186f3e41f1a93f8c6452c0705e1315280",
    "dbb4c49dab784f0de8d666e8b26fe3a662b37df6c0c4f2ed4f0073791076752c",
    "e42d8f70c6445d752b36bc47e110597bd1a75ea504a27f1d8517a627abeb02d9",
    "e42fb2c9621a5c2212f0fadeafd9fb53bee7ca846d2a2a3f30d269d6fb422a65",
    "fdf52543af8a83a6b55ba77bd7207acc7cf610546fdb1fcc433346e1f26c4f1f",
}

TOKEN_SPLIT_WIDE = re.compile(r"[^A-Za-z0-9_./-]+")
TOKEN_SPLIT_NARROW = re.compile(r"[^A-Za-z0-9_.-]+")

MAX_FILE_BYTES = 20 * 1024 * 1024
MAX_REPO_BYTES = 150 * 1024 * 1024
SKIP_DIRS = {".git", ".lake", "__pycache__", ".pytest_cache"}


def _sha256_hex(token: str) -> str:
    return hashlib.sha256(token.lower().encode("utf-8")).hexdigest()


def scan_text(rel: str, text: str) -> list[dict]:
    findings: list[dict] = []
    for kind, pat in GENERIC_PATTERNS.items():
        m = pat.search(rel) or pat.search(text)
        if m:
            findings.append({"file": rel, "rule": kind, "match": m.group(0)[:80]})

    # Token-hash denylist scan across both path segments and content tokens
    combined = rel + "\n" + text
    seen_hashes: set[str] = set()
    for splitter in (TOKEN_SPLIT_WIDE, TOKEN_SPLIT_NARROW):
        for tok in splitter.split(combined):
            if not tok or len(tok) > 80:
                continue
            cleaned = tok.strip("./-")
            candidates = (tok, cleaned) if cleaned and cleaned != tok else (tok,)
            for cand in candidates:
                h = _sha256_hex(cand)
                if h in FORBIDDEN_TOKEN_SHA256 and h not in seen_hashes:
                    seen_hashes.add(h)
                    findings.append({
                        "file": rel,
                        "rule": "forbidden_internal_token_hash",
                        "match_sha256_prefix": h[:16],
                    })
    return findings


def scan_repo(repo_dir: pathlib.Path, check_git: bool = True, require_license: bool = True) -> dict:
    findings: list[dict] = []
    total_bytes = 0
    file_count = 0

    for root, dirs, files in os.walk(repo_dir):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in files:
            fp = pathlib.Path(root) / fn
            rel = fp.relative_to(repo_dir).as_posix()
            sz = fp.stat().st_size
            total_bytes += sz
            file_count += 1
            if sz > MAX_FILE_BYTES:
                findings.append({"file": rel, "rule": "oversized_blob_gt_20mb", "match": f"{sz} bytes"})
            else:
                raw = fp.read_bytes()
                if b"\x00" not in raw[:4096]:
                    text = raw.decode("utf-8", errors="ignore")
                    findings.extend(scan_text(rel, text))

    if require_license:
        lic = repo_dir / "LICENSE"
        if not lic.is_file():
            findings.append({"file": "LICENSE", "rule": "missing_mit_nc_license", "match": "absent"})
        else:
            ltxt = lic.read_text(encoding="utf-8", errors="ignore")
            if "MIT" not in ltxt or "Non-Commercial" not in ltxt:
                findings.append({"file": "LICENSE", "rule": "invalid_mit_nc_license", "match": ltxt[:80]})

    git_commits_checked = 0
    git_sz = 0
    if check_git and (repo_dir / ".git").is_dir():
        log_out = subprocess.check_output(["git", "-C", str(repo_dir), "log", "--all", "--format=%H %s%n%b"], text=True)
        git_commits_checked = len(subprocess.check_output(["git", "-C", str(repo_dir), "rev-list", "--all"], text=True).splitlines())
        findings.extend(scan_text("<git-commit-log>", log_out))
        git_sz = sum(p.stat().st_size for p in (repo_dir / ".git").rglob("*") if p.is_file())
        if total_bytes + git_sz > MAX_REPO_BYTES:
            findings.append({"file": "<repo-total>", "rule": "repo_size_gt_150mb", "match": f"{(total_bytes + git_sz)/1e6:.2f} MB"})
    elif total_bytes > MAX_REPO_BYTES:
        findings.append({"file": "<repo-total>", "rule": "repo_size_gt_150mb", "match": f"{total_bytes/1e6:.2f} MB"})

    return {
        "repo_dir": str(repo_dir),
        "files_scanned": file_count,
        "working_tree_mb": round(total_bytes / (1024 * 1024), 2),
        "git_dir_mb": round(git_sz / (1024 * 1024), 2),
        "total_repo_mb": round((total_bytes + git_sz) / (1024 * 1024), 2),
        "git_commits_checked": git_commits_checked,
        "findings_count": len(findings),
        "findings": findings[:50],
        "passed": len(findings) == 0,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("repo_dir")
    ap.add_argument("--no-git", action="store_true")
    ap.add_argument("--no-license", action="store_true")
    ap.add_argument("-o", "--out")
    args = ap.parse_args()
    res = scan_repo(pathlib.Path(args.repo_dir).resolve(), check_git=not args.no_git, require_license=not args.no_license)
    out_txt = json.dumps(res, indent=2, ensure_ascii=False)
    if args.out:
        pathlib.Path(args.out).write_text(out_txt + "\n", encoding="utf-8")
    print(out_txt)
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
