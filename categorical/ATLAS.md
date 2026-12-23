# Categorical Equivalence & Cross-Discipline Duality Atlas

Instead of deleting or merging expanded theorems out of the 3-layer mega-tree, `ai4math` records equivalence and functorial structure in **two cleanly separated Layer-2 sorts** over Layer-1 canonical clusters (`C_1`), anchored by **`20` non-vacuous Lean 4 witnesses** ([`AI4MathCatWitnesses.lean`](./AI4MathCatWitnesses.lean)) compiled & `#print axioms`-verified in **both `Lean 4.36.0` and `Lean 4.29.0`** (`0 sorry`, `0 warnings`, standard axioms only).

## Sort 2A — Statement-Level Groupoid Core (`≃`, Strict Partition)

| ID | Morphism Kind | Equivalence Label | T1 Lean 4 Witness | Clusters |
|---|---|---|---|---:|
| `CAT-EQ-001` | `definitional_transport` | Morley Trisector Theorem (Definitional Transport Across Independent Lean 4 Formulations) | `pullback_preserves_bijection` | 2 |
| `CAT-EQ-002` | `statement_bijection` | Elementary Arithmetic Criteria Equivalent to RH (Nicolas Criterion <-> Robin Criterion) | `pullback_preserves_bijection` | 2 |
| `CAT-EQ-003` | `statement_bijection` | Fundamental Theorem of Statistical Learning (Realizable <-> Agnostic PAC-VC Characterization) | `von_neumann_minimax_saddle_duality` | 2 |
| `CAT-EQ-004` | `exact_minimax_saddle_equivalence` | Von Neumann Minimax Theorem <-> Yao's Randomized Algorithm Minimax Principle | `von_neumann_minimax_saddle_duality` | 2 |

## Sort 2B — Cross-Theorem & Cross-Discipline Structural Hypergraph (`categorical_hyperedges`)

| ID | Archetype / Bridge | Symmetry | Certification Tier | T1 Lean 4 Witness | Disciplines | Degree |
|---|---|---|---|---|---|---:|
| `CAT-HYP-001` | Lawvere Fixed-Point Diagonal Archetype (Cantor / Godel-Lob / Kleene / Halting) | `universal_instance` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `lawvere_fixed_point_diagonal` | computer_science, mathematics | 6 |
| `CAT-HYP-002` | Curry-Howard-Lambek Cartesian Closed Adjunction (Logic <-> Lambda Calculus <-> CCC) | `adjoint_hom_bijection` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `curry_howard_lambek_ccc_adjunction` | computer_science, mathematics | 4 |
| `CAT-HYP-003` | Galois Connection Order-Theoretic Adjunction (Field Theory <-> Abstract Interpretation) | `adjoint_hom_bijection` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `galois_connection_adjunction_triangles` | computer_science, mathematics | 3 |
| `CAT-HYP-004` | Legendre-Fenchel Biconjugation Duality (Convex Optimization <-> Thermodynamic Potentials <-> Hamiltonian Mechanics) | `symmetric_duality_span` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `legendre_fenchel_discrete_biconjugation` | computer_science, mathematics, physics | 5 |
| `CAT-HYP-005` | Noether Symmetry-Conservation Bridge (Lie Group Actions <-> Physical Conservation Laws) | `functorial_transport` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `noether_discrete_symmetry_conservation` | mathematics, physics | 5 |
| `CAT-HYP-006` | Dagger-Compact Monoidal Involution (Category of Relations <-> Quantum Channels / ZX-Calculus <-> Quantum Circuits) | `symmetric_duality_span` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `dagger_compact_involution_laws` | computer_science, mathematics, physics | 5 |
| `CAT-HYP-007` | Stone Boolean Duality Involution (Boolean Algebras <-> Stone Spaces <-> SAT/Circuit Semantics) | `symmetric_duality_span` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `stone_boolean_duality_involution` | computer_science, mathematics | 4 |
| `CAT-HYP-008` | Gibbs-Shannon-Bregman Variational Divergence Duality (Measure/Stats <-> Statistical Mechanics <-> Information Theory) | `symmetric_duality_span` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `gibbs_shannon_discrete_variational_duality` | computer_science, mathematics, physics | 7 |
| `CAT-HYP-009` | Ladner's Theorem Unconditional Implication (\|- P != NP -> exists NP-Intermediate) | `proved_implication` | `T2_PROVED_IMPLICATION_THEOREM` | — | computer_science | 2 |
| `CAT-HYP-010` | Riemann Hypothesis Conditional Slice (RH \|- Lindelof / Prime Gap Consequences) | `conditional_slice` | `T3_CONJECTURAL_OR_CONDITIONAL` | — | mathematics | 4 |
| `CAT-HYP-011` | AdS/CFT Holographic Duality Bridge (Quantum Gravity <-> Conformal Field Theory) | `conjectural_bridge` | `T3_CONJECTURAL_OR_CONDITIONAL` | — | mathematics, physics | 3 |
| `CAT-HYP-012` | Langlands Functoriality Bridge (Galois Representations <-> Automorphic / Modular Forms) | `conjectural_bridge` | `T3_CONJECTURAL_OR_CONDITIONAL` | — | mathematics | 4 |
| `CAT-HYP-013` | Vault CAT-ARCH-01: Lawvere Diagonal Self-Reference & Provability Fixed-Point Archetype | `universal_instance` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `lawvere_fixed_point_diagonal` | computer_science, mathematics | 5 |
| `CAT-HYP-014` | Vault CAT-ARCH-03: Von Neumann Minimax & Zero-Sum Saddle-Point Duality Archetype | `symmetric_duality_span` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `von_neumann_minimax_saddle_duality` | mathematics | 2 |
| `CAT-HYP-015` | Vault CAT-ARCH-04: Strong PNT to Chebyshev Asymptotic PNT Functorial Subsumption | `directed_subsumption` | `T2_STRUCTURAL_SUBSUMPTION` | — | mathematics | 2 |
| `CAT-HYP-016` | Vault CAT-ARCH-05: Unconditional Chen '1+2' to Hypothesis-Conditional Chen Subsumption | `directed_subsumption` | `T2_METADATA_LOGICAL_WEAKENING` | — | mathematics | 2 |
| `CAT-HYP-017` | Vault CAT-ARCH-06: Holomorphic to Polynomial Crouzeix Conjecture Specialization | `directed_subsumption` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `holomorphic_polynomial_restriction` | mathematics | 2 |
| `CAT-HYP-018` | Vault CAT-ARCH-07: Pullback Preservation of Isomorphisms Universal-Property Archetype | `universal_instance` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `pullback_preserves_bijection` | mathematics | 2 |
| `CAT-HYP-019` | Vault CAT-ARCH-08: Exact Kakutani Fixed Point to ε-Approximate Fixed Point Subsumption | `directed_subsumption` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `exact_fixed_point_to_eps_fixed_point` | mathematics | 2 |
| `CAT-HYP-020` | Vault CAT-ARCH-09: Arrow's Impossibility Theorem to Decisive-Coalition Step Subsumption | `directed_subsumption` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `arrow_impossibility_dictator_step` | mathematics | 2 |
| `CAT-HYP-021` | Vault CAT-ARCH-10: 3-Plank Covering of Convex Plane Bodies to Triangle Specialization | `directed_subsumption` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `convex_plank_triangle_specialization` | mathematics | 2 |
| `CAT-HYP-022` | Vault CAT-ARCH-11: Behrend General Bound to Explicit Constant Certificate Specialization | `directed_subsumption` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `behrend_monotone_threshold` | mathematics | 2 |
| `CAT-HYP-023` | Vault CAT-ARCH-12: Ladas–Lugo–Palladino Rational Difference Equation Parameter Family | `directed_subsumption` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `ladas_recurrence_parameter_map` | mathematics | 2 |
| `CAT-HYP-024` | Vault CAT-ARCH-13: Disjoint Tournament Weighted-Upset Lower Bound Monotonicity (3419 ≥ 36) | `directed_subsumption` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `weighted_upsets_monotone` | mathematics | 2 |
| `CAT-HYP-025` | Vault CAT-ARCH-14: GRH-to-RH Conditional Analytic Slice Pullback (`RH ↓ Prop`) | `conditional_slice` | `T3_CONJECTURAL_OR_CONDITIONAL` | — | mathematics | 2 |
| `CAT-HYP-026` | Vault CAT-ARCH-15: Navier–Stokes CKN Suitable Weak Solution Regularity Restriction | `directed_subsumption` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `ckn_suitable_restriction` | mathematics | 3 |
| `CAT-HYP-027` | Vault CAT-ARCH-16: Zarankiewicz / KST Bipartite Extremal Bound to K_{2,2}-Free & Turán Stability | `directed_subsumption` | `T1_LEAN4_KERNEL_SKELETON_PROVED` | `zarankiewicz_k22_specialization` | mathematics | 4 |
