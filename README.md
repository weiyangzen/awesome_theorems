# Awesome Theorems (`v6` — AI4Math 3-Layer Mega-Tree Public Portal)

> Curated, rights-audited public portal projecting **`10,016`** canonical propositions across **Mathematics (`8,012`)**, **Physics (`1,453`)**, and **Computer Science (`551`)** into an `x4s`-aligned **expanded 3-layer mega-tree (`9 L1 → 37 L2 → 106 L3`)** with a two-sorted **category-theoretic equivalence & duality atlas** backed by **`20` Lean 4 witnesses** verified in both `Lean 4.36.0` and `Lean 4.29.0`.

## Quick Navigation
- **[Expanded 3-Layer Mega-Tree Index (`9 L1 → 37 L2 → 106 L3`)](./tree/INDEX.md)** — Browse all `106` non-empty leaves across Math, Physics & CS (every Markdown page & JSONL shard `< 250 KB`).
- **[2026 Frontier Lean 4 Landscape (`FLT`, `RH/GRH`, `PhysLib`, `CSLib`, `ZK`, `Aeneas`)](./frontier/LEAN4_FRONTIER_2026.md)** — Live-verified registry of `26` frontier repositories with 3-axis epistemic status (`mechanical_verification`, `spec_audit_status`, `mathematical_consensus`).
- **[Categorical Equivalence & Cross-Discipline Duality Atlas](./categorical/ATLAS.md)** — **`4`** statement-level groupoid equivalences (Sort 2A `≃`) + **`27`** cross-theorem & cross-discipline structural hyperedges (Sort 2B, including Lawvere, Curry–Howard–Lambek, Galois, Legendre–Fenchel, Noether, Dagger-Compact ZX, Stone, and Gibbs–Bregman), anchored by [`categorical/AI4MathCatWitnesses.lean`](./categorical/AI4MathCatWitnesses.lean).
- **[Third-Party Notices & Compilation Carve-Out](./THIRD_PARTY_NOTICES.md)** — Strict 5-tier rights gate (`0` ShareAlike/GPL/unlicensed prose leakage).
- **[Pre-Refactor Stage 5.1/5.6 Archive Pointer](./ARCHIVE_POINTER.md)** — Immutable tag [`archive/pre-refactor-stage5.1-5f70c78`](https://github.com/weiyangzen/awesome_theorems/tree/archive/pre-refactor-stage5.1-5f70c78).

## Clone Size Honesty & Recommended Clone Command
- **Shallow `HEAD` Working Tree (`--depth 1`)**: **`< 25 MB`** (every `.md` and `.jsonl` file strictly `< 250 KB`):
  ```bash
  git clone --depth 1 https://github.com/weiyangzen/awesome_theorems.git
  ```
- **Full Historical Git Pack**: `> 544 MB` because pre-refactor Stage 1–5.6 monolithic snapshots remain intact in Git history (`archive/pre-refactor-stage5.1-5f70c78`) with zero history rewriting.

## Record/Field-Level Compilation Carve-Out (`CC-BY-4.0 §2(a)(5)(B)`)
The root [`LICENSE`](./LICENSE) applies **only** to `weiyangzen`'s original taxonomy, selection, curation scripts, and original Lean 4 witness code (`categorical/AI4MathCatWitnesses.lean`), and imposes **zero additional downstream restrictions** on any third-party record, signature, or excerpt inside composite `.jsonl` or `.md` files (see [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md)).

## Verify Locally
```bash
python3 tools/validate_public_portal.py
```
