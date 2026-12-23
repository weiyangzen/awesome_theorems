# Third-Party Notices & Record/Field-Level Compilation Carve-Out

## 1. Record/Field-Level Compilation Carve-Out (`CC-BY-4.0 §2(a)(5)(B)` & Permissive Excerpts)

The repository root [`LICENSE`](./LICENSE) applies **exclusively** to `weiyangzen`'s original taxonomy design, selection, curation metadata, scripts, and original Lean 4 witness code (`categorical/AI4MathCatWitnesses.lean`).

It imposes **zero additional terms, zero downstream restrictions, and zero effective technological measures** (`CC-BY-4.0 §2(a)(5)(B)`) on any individual third-party record, formal signature, excerpt, or attribution field embedded inside composite `.jsonl` or `.md` files in this repository. Each third-party record carries its own `rights.upstream_spdx`, `rights.authors`, `rights.source_url`, and `rights.publish_policy` and remains governed solely by its upstream license.

## 2. Enforced 5-Tier `publish_policy` Summary (`10,016` Exported Plane A Records)

| `publish_policy` | Records | Handling in This Public Repository |
|---|---:|---|
| `OPEN_PERMISSIVE_FULL` | `5,275` | `Apache-2.0` / `MIT` / `BSD` / `Unlicense`: publishes Lean 4 formal signature + factual metadata + upstream URL. All `FormalConjectures` records marked `source_terms_preserved_not_independently_cleared` have `formal_docstring` and unverified upstream prose **stripped**. |
| `OPEN_CC_BY_VERBATIM_ATTRIBUTED` | `8` | `CC-BY-4.0` / `CC-BY-3.0`: full per-record `{authors, title, source_url, upstream_spdx, modification_note}` under the Compilation Carve-Out above. |
| `SHAREALIKE_OR_GPL_POINTER_ONLY` | `322` | `CC-BY-SA-4.0` (`268` OEIS), `CC-BY-SA-3.0` (`43` AIMPL), `GPL`/`LGPL`/`AGPL` (`11` Vault): **zero verbatim upstream prose or code copied**; purely factual synthesized ID titles (`≤ 120` chars), `statement_summary = null`, SPDX tag, and external URL only. |
| `UNLICENSED_OR_RESTRICTED_POINTER_ONLY` | `4,411` | `NO_LICENSE_FILE` Vault repos, `Open Problem Garden` (`110` wording-excluded), `OpenConjecture`, `Claim_Catalog_v4` (`unknown` rights), and `6` folded ConjectureBench family headers: **zero verbatim prose copied**; factual title (`≤ 120` chars), `statement_summary = null`, taxonomy coords, epistemic status, and external URL only. |
| `PRIVATE_ONLY` | `0` exported | Plane B (`14,865` CB rows), `16` quarantined Physics rows, and `458` legacy `.lean` files remain strictly inside private `zenkit-labs/ai4math`. |

## 3. Primary Upstream Attributions
- **Mathlib4** (`Apache-2.0`): The Mathlib4 Contributors — https://github.com/leanprover-community/mathlib4
- **Formal Conjectures** (`Apache-2.0` Lean code; upstream docstrings stripped): Google DeepMind — https://github.com/google-deepmind/formal-conjectures
- **Anthropic FLT / Imperial FLT / CSLib / PhysLib / Aeneas / ArkLib / Clean / lean-smt / lean-mlir / lsernau/grh-lean** (`Apache-2.0`): Respective upstream authors (linked per record in `frontier/LEAN4_FRONTIER_2026.md` & `data/shards/`).
- **Open Logic Project** (`CC-BY-4.0`): https://openlogicproject.org/
- **OEIS** (`CC-BY-SA-4.0`, pointer-only factual IDs): https://oeis.org/
- **AIMPL** (`CC-BY-SA-3.0`, pointer-only factual IDs): https://aimpl.org/
