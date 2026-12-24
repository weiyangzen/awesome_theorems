# Awesome Theorems × X4S Science Tree v2 (`weiyangzen/awesome_theorems`)

> **Open-Source Structured Scientific Knowledge Skeleton · Lean 4 Categorical Compression Core · Verified Algorithms · Popular-Science Animation Engine**
>
> **License**: [MIT Non-Commercial License (MITNC-1.0)](./LICENSE) — Free for academic research, education, and non-commercial popular-science animation; commercial use requires explicit permission.

---

## Architecture Overview

| Layer | Directory | Assets & Scale | Verification |
|---|---|---|---|
| **Knowledge Skeleton** | [`tree/`](./tree/) | `8` L1 Domains → `243` L2 Branches → `3,399` L3 Leaves (`6,697` legacy alias bijection + `2,373` embodied leaf specs) | [`tree/x4s_tree_sdk.py`](./tree/x4s_tree_sdk.py) |
| **Theorem & Conjecture Corpus** | [`theorems/`](./theorems/) | `10,016` Theorems (Plane A) + `14,865` Conjectures (Plane B) = `24,881` entries, dependency graph, `479` Lean 4 formalizations | Structural & hash manifest |
| **CatCore Functors & Self-Reference** | [`catcore/`](./catcore/) | `12` Cross-Disciplinary Categorical Compression Functors (`CAT-COMP-01..12`, e.g. `ARMA ≅ IIR`, `Cyclic Group ≅ DFT`, `Kalman ≅ LQR`, `Löb Anti-Wireheading`) + `GEB_Aesthetics` | Lean `v4.34.0` `lake build` + `leanchecker` |
| **Algorithms & Scientific Bridges** | [`algorithms/`](./algorithms/) | `1,372` reference algorithm MVPs + `48` clean-room Scientific Bridge MVPs (DSP, Chemistry, Physics, Biology) = **`1,420`** verified implementations | `48/48` executable numerical selftests |
| **Sci-Vis Animation Engine** | [`scivis/`](./scivis/) | Deterministic StoryPack compiler (`storypack_compiler.py`), Manim/SVG/StoryN adapters, **`12` flagship CatCore showcases**, and interactive **3-Click HTML Explorer** | AST & SVG schema validation |

---

## Quickstart

```bash
# 1. Inspect the 3-level X4S Science Tree (8 L1 -> 243 L2 -> 3,399 L3)
python3 tree/x4s_tree_sdk.py

# 2. Run all 48 clean-room Scientific Bridge numerical selftests
python3 -c '
import importlib.util, pathlib
for p in sorted(pathlib.Path("algorithms/Bridge_MVPs").glob("*/*.py")):
    spec = importlib.util.spec_from_file_location(p.stem, p)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); mod.selftest()
print("All 48/48 Scientific Bridge MVPs passed!")
'

# 3. Compile all 12 Flagship CatCore Science Animation Showcases & 3-Click Explorer
python3 scivis/storypack_compiler.py
python3 scivis/explorer/build_3click_atlas.py
# Open scivis/explorer/index.html in any browser!

# 4. Verify all 12 CatCore Categorical Compression Theorems in Lean 4 (v4.34.0)
(cd catcore/cat_witnesses && lake build && lake env leanchecker AI4Math.CatCompression)

# 5. Run the Zero-Leak Air-Gap & License Integrity Scanner
python3 verify/airgap_scanner.py .
```

---

## 12 Flagship `CatCore` Cross-Disciplinary Isomorphisms

Every `CatCore` witness is formally verified in Lean `v4.34.0` ([`catcore/cat_witnesses/AI4Math/CatCompression.lean`](./catcore/cat_witnesses/AI4Math/CatCompression.lean)) and compiled into Manim + SVG + StoryN popular-science storypacks under [`scivis/showcase_12_catcore/`](./scivis/showcase_12_catcore/):

1. **`CAT-COMP-01`** — `arma_iir_rational_shift_equiv`: Time-Series ARMA ≅ Signal-Processing IIR Rational Filter
2. **`CAT-COMP-02`** — `cyclic_group_dft_convolution`: Finite Cyclic Group $\mathbb{Z}/N\mathbb{Z}$ ≅ DFT Circular Convolution
3. **`CAT-COMP-03`** — `kalman_lqr_riccati_duality`: Kalman Filter ≅ LQR Control Riccati Duality
4. **`CAT-COMP-04`** — `semiring_dp_elimination`: Semiring Variable Elimination ≅ Viterbi / Shortest-Path / Tropical DP
5. **`CAT-COMP-05`** — `detailed_balance_stationary`: Statistical Mechanics Detailed Balance ≅ Chemical Equilibrium / MCMC
6. **`CAT-COMP-06`** — `symplectic_verlet_unit_jacobian`: Hamiltonian Symplectic Flow ≅ Störmer-Verlet Unit-Jacobian Integrator
7. **`CAT-COMP-07`** — `rayleigh_ritz_variational_bound`: Quantum Rayleigh-Ritz Variational Principle ≅ Spectral PCA
8. **`CAT-COMP-08`** — `coboundary_laplacian_conservation`: Discrete Exterior Calculus Coboundary ≅ Kirchhoff / Graph Laplacian Conservation
9. **`CAT-COMP-09`** — `reflective_tower_4th_wall_fixed_point`: Gödel-Lawvere Diagonal Fixed Point ≅ Reflective Tower 4th-Wall Break
10. **`CAT-COMP-10`** — `loeb_ring0_anti_wireheading`: Löb's Theorem ≅ Ring-0 Anti-Wireheading Safety Invariant
11. **`CAT-COMP-11`** — `henkin_self_praise_unsound_countermodel`: Henkin Sentence ≅ Self-Praise Unsoundness Countermodel
12. **`CAT-COMP-12`** — `content_addressed_envelope_unicity`: Content-Addressed Hash Envelope ≅ Referential Unicity

---

## Citation & Licensing

Released under **[MIT Non-Commercial License (MITNC-1.0)](./LICENSE)**. Please attribute `weiyangzen/awesome_theorems` in academic works, derivative educational materials, and popular-science visualizations.
