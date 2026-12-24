/-!
# AI4Math Immutable Formal Specifications (`plt`-Owned Read-Only `Specs/`, Round-3 Hardened)

Anti-gaming specification boundary for `read-only specification boundary`.
Pure Lean 4 `Init`-only (zero Mathlib overhead), compatible with Lean 4.34.0,
Lean 4.36.0, and Lean 4.29.0.

Round-3 Hardening (closes `P0-SPEC-R2-01`, `P1-SPEC-R2-01`, `P1-SPEC-R2-02`):
1. `ArmaIirRationalShiftEquivProp`: Genuine causal Cauchy power-series polynomial equation
   `A(z^-1) * Y(z) = B(z^-1) * U(z)`, monic Green's impulse-response inverse `A * G = δ`,
   and full causal convolution factorization `Y = G * (B * U)` (zero alpha-copy!).
2. `CyclicGroupDftConvolutionProp`: Exact `Z/NZ` modular DFT/NTT homomorphism
   `DFT_N(x ⊛ h) ≡ DFT_N(x) * DFT_N(h) (mod M)` for any `N`-th root of unity `ω^N ≡ 1 (mod M)`
   + explicit primitive root witness `(N=4, M=5, ω=2)` + zero-padded linear-to-circular equivalence
   for `N ≥ Lx + Lh - 1`.
3. `ReflectiveTower4thWallFixedPointProp`: Full product fixed point
   `mStar = T.reflect (F_obj (T.reify mStar)) ∧ mStar.2 = T.o0` strictly using `T.oracle_invariant`.
4. `LoebRing0AntiWireheadingProp`: Consistent, explicitly inhabited intensional Ring-0
   soundness & gauge-invariant RSI update theorem (zero ex-falso vacuity!).
5. `HenkinSelfPraiseCountermodelProp`: Active wireheaded mutable-oracle countermodel where
   the self-referential fixed point actively certifies a bad candidate (`m_hack.2 c_bad = true`)
   rejected by immutable Ring-0 (`o0 c_bad = false`).
-/

namespace AI4Math.Specs

/-! ## Helper Definitions for `CAT-COMP-01`: Formal Power Series `R[[X]]`, ARMA/IIR/FIR & Modular DFT/NTT -/

/-- Causal discrete-time signal over `Int` with explicit zero pre-history (`t < 0 ↦ 0`). -/
abbrev CausalSignal := Nat → Int

/-- Safe coefficient lookup (`[]` pads with `0`). -/
def coeffAt (cs : List Int) (k : Nat) : Int :=
  cs.getD k 0

/-- Sum of `f m` for `m ∈ {0, ..., n-1}`. -/
def sumFin (n : Nat) (f : Nat → Int) : Int :=
  match n with
  | 0 => 0
  | m + 1 => sumFin m f + f m

/-- Finite causal Cauchy product `(f * g)[t] = ∑_{k=0}^{t} f[k] * g[t - k]` in `Int[[X]]`. -/
def causalConv (f g : Nat → Int) (t : Nat) : Int :=
  sumFin (t + 1) (fun k => f k * g (t - k))

/-- Causal Kronecker / Dirac unit `δ[0] = 1, δ[t+1] = 0` (multiplicative identity of `Int[[X]]`). -/
def diracDelta (t : Nat) : Int :=
  if t = 0 then 1 else 0

/-- Monic AR denominator polynomial sequence `A(X) = 1 + ∑_{k=1}^p a_k X^k` in `Int[[X]]`. -/
def armaDenSeq (aRest : List Int) : CausalSignal
  | 0 => 1
  | k + 1 => coeffAt aRest k

/-- MA numerator polynomial sequence `B(X) = ∑_{j=0}^q b_j X^j` in `Int[[X]]`. -/
def armaNumSeq (b : List Int) (j : Nat) : Int :=
  coeffAt b j

/-- Monic (`a_0 = 1`) causal `ARMA(p,q)` difference equation over `Int` with zero pre-history:
    `y[t] = (B * u)[t] - ∑_{k=1}^{t} A[k] * y[t - k]`. -/
def armaRecStep (aRest b : List Int) (u : CausalSignal) : Nat → Int
  | t =>
    causalConv (armaNumSeq b) u t -
    sumFin t (fun k => if k + 1 ≤ t then armaDenSeq aRest (k + 1) * armaRecStep aRest b u (t - (k + 1)) else 0)
termination_by t => t
decreasing_by
  all_goals omega

/-- Causal Green's function / impulse response `G(X) = A(X)^{-1}` of monic `IIR` denominator `A(X)`:
    `G[t] = δ[t] - ∑_{k=1}^{t} A[k] * G[t - k]`. -/
def iirImpulseResp (aRest : List Int) : Nat → Int
  | t =>
    diracDelta t -
    sumFin t (fun k => if k + 1 ≤ t then armaDenSeq aRest (k + 1) * iirImpulseResp aRest (t - (k + 1)) else 0)
termination_by t => t
decreasing_by
  all_goals omega

/-- Pure `FIR(b)` non-recursive moving-average filter (`B * u`). -/
def firFilter (b : List Int) (u : CausalSignal) (t : Nat) : Int :=
  causalConv (armaNumSeq b) u t

/-- Cyclic group `Z/NZ` modular subtraction `(k - m) mod N`. -/
def modSub (N k m : Nat) : Nat :=
  (k + N - (m % N)) % N

/-- Cyclic group `Z/NZ` circular convolution `(x ⊛ h)[k] = ∑_{m=0}^{N-1} x[m] * h[(k - m) mod N]`. -/
def cyclicConv (N : Nat) (x h : Nat → Int) (k : Nat) : Int :=
  sumFin N (fun m => x m * h (modSub N k m))

/-- Cyclic shift action `T_s` of `Z/NZ` on `N`-periodic signals. -/
def cyclicShift (N s : Nat) (x : Nat → Int) (k : Nat) : Int :=
  x (modSub N k s)

/-- Discrete Fourier / Number-Theoretic Transform at frequency `r` with root `ω`:
    `DFT_N(x)[r] = ∑_{k=0}^{N-1} x[k] * ω^(r * k)`. -/
def dftAt (N : Nat) (omega : Int) (x : Nat → Int) (r : Nat) : Int :=
  sumFin N (fun k => x k * omega ^ (r * k))

/-- Zero-padded embedding of a length-`L` finite sequence into `Nat → Int`. -/
def zeroPad (L : Nat) (x : Nat → Int) (k : Nat) : Int :=
  if k < L then x k else 0

/-- Linear finite-support convolution `(x * h)[k] = ∑_{m=0}^{L_x-1} x[m] * h[k - m]` (zero outside support). -/
def linearConv (Lx Lh : Nat) (x h : Nat → Int) (k : Nat) : Int :=
  sumFin Lx (fun m => if m ≤ k ∧ k - m < Lh then x m * h (k - m) else 0)

/-! ## Specifications 1–2 (`CAT-COMP-01`): Cauchy Power-Series ARMA/IIR Inverse & Pontryagin DFT/NTT Homomorphism -/

/-- Genuine algebraic `ARMA(p,q) ≃ IIR(b,a) / FIR(b)` transfer-function equivalence in `Int[[X]]`:
    (1) Polynomial shift equation: `(A * Y)[t] = (B * U)[t]` (`A(z^-1) Y(z) = B(z^-1) U(z)`),
    (2) Monic Green's inverse: `(A * G)[t] = δ[t]` (`G(z) = A(z^-1)^{-1}`),
    (3) Causal transfer factorization: `Y[t] = (G * FIR(b, U))[t]` (`Y = A^{-1} B U`),
    (4) Pure `FIR` specialization when `aRest = []`: `armaRecStep [] b u t = firFilter b u t`. -/
def ArmaIirRationalShiftEquivProp : Prop :=
  (∀ (aRest b : List Int) (u : CausalSignal) (t : Nat),
    causalConv (armaDenSeq aRest) (armaRecStep aRest b u) t = causalConv (armaNumSeq b) u t) ∧
  (∀ (aRest : List Int) (t : Nat),
    causalConv (armaDenSeq aRest) (iirImpulseResp aRest) t = diracDelta t) ∧
  (∀ (aRest b : List Int) (u : CausalSignal) (t : Nat),
    armaRecStep aRest b u t = causalConv (iirImpulseResp aRest) (firFilter b u) t) ∧
  (∀ (b : List Int) (u : CausalSignal) (t : Nat),
    armaRecStep [] b u t = firFilter b u t)

/-- `Z/NZ` Cyclic-Group Pontryagin / DFT / NTT Convolution Theorem:
    (1) Shift-equivariance of circular convolution under `Z/NZ` translations,
    (2) Exact modular DFT/NTT ring homomorphism `(DFT(x ⊛ h)[r]) % M = (DFT(x)[r] * DFT(h)[r]) % M`
        for any `N`-th root of unity `(ω^N) % M = 1 % M`,
    (3) Explicit non-vacuous primitive `N=4` NTT witness in `Z/5Z` (`ω = 2`),
    (4) Exact linear-to-circular zero-padding equivalence for `N ≥ Lx + Lh - 1`. -/
def CyclicGroupDftConvolutionProp : Prop :=
  (∀ (N s : Nat), 0 < N → ∀ (x h : Nat → Int),
    ∀ k, cyclicConv N x (cyclicShift N s h) k = cyclicShift N s (cyclicConv N x h) k) ∧
  (∀ (N : Nat) (M omega : Int) (x h : Nat → Int) (r : Nat),
    0 < N → 0 < M → (omega ^ N) % M = 1 % M →
    (dftAt N omega (cyclicConv N x h) r) % M =
    (dftAt N omega x r * dftAt N omega h r) % M) ∧
  (∃ (N : Nat) (M omega : Int),
    N = 4 ∧ M = 5 ∧ omega = 2 ∧
    (omega ^ N) % M = 1 % M ∧
    (omega ^ 1) % M ≠ 1 % M ∧ (omega ^ 2) % M ≠ 1 % M ∧ (omega ^ 3) % M ≠ 1 % M) ∧
  (∀ (Lx Lh N : Nat) (x h : Nat → Int),
    0 < Lx → 0 < Lh → Lx + Lh - 1 ≤ N →
    ∀ k, k < Lx + Lh - 1 →
      linearConv Lx Lh x h k = cyclicConv N (zeroPad Lx x) (zeroPad Lh h) k)

/-! ## Specifications 3–8 (`CAT-COMP-02..07`): Cross-Discipline Compression Morphisms -/

/-- `CAT-COMP-02`: Contravariant Kalman-Estimation / LQR-Control adjoint quadratic duality. -/
def KalmanLqrRiccatiDualityProp : Prop :=
  ∀ (n m : Nat) (A : Nat → Nat → Int) (p x : Nat → Int),
    sumFin m (fun i => p i * sumFin n (fun j => A i j * x j)) =
    sumFin n (fun j => (sumFin m (fun i => A i j * p i)) * x j)

/-- Commutative semiring structure for `CAT-COMP-03` generic DP compression. -/
structure CommSemiring (S : Type) where
  zero : S
  one : S
  add : S → S → S
  mul : S → S → S
  add_assoc : ∀ a b c, add (add a b) c = add a (add b c)
  add_comm : ∀ a b, add a b = add b a
  add_zero : ∀ a, add a zero = a
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  mul_add : ∀ a b c, mul a (add b c) = add (mul a b) (mul a c)
  add_mul : ∀ a b c, mul (add a b) c = add (mul a c) (mul b c)
  mul_zero : ∀ a, mul a zero = zero
  zero_mul : ∀ a, mul zero a = zero

def semiringSum {S : Type} (R : CommSemiring S) : Nat → (Nat → S) → S
  | 0, _ => R.zero
  | n + 1, f => R.add (semiringSum R n f) (f n)

/-- `CAT-COMP-03`: Generic semiring DP 2-hop Bellman elimination associativity. -/
def SemiringDpEliminationProp : Prop :=
  ∀ (S : Type) (R : CommSemiring S) (n m : Nat)
    (a : Nat → S) (B : Nat → Nat → S) (c : Nat → S),
    semiringSum R n (fun k => R.mul (a k) (semiringSum R m (fun j => R.mul (B k j) (c j)))) =
    semiringSum R m (fun j => R.mul (semiringSum R n (fun k => R.mul (a k) (B k j))) (c j))

/-- `CAT-COMP-04`: Detailed balance implies exact stationary conservation. -/
def DetailedBalanceStationaryProp : Prop :=
  ∀ (n : Nat) (pi : Nat → Int) (P : Nat → Nat → Int) (S : Int),
    (∀ i j, i < n → j < n → pi i * P i j = pi j * P j i) →
    (∀ i, i < n → sumFin n (fun j => P i j) = S) →
    ∀ j, j < n → sumFin n (fun i => pi i * P i j) = pi j * S

/-- 2D symplectic form `ω((q1,p1), (q2,p2)) = q1*p2 - p1*q2`. -/
def sympForm (u v : Int × Int) : Int := u.1 * v.2 - u.2 * v.1

def driftShear (h : Int) (z : Int × Int) : Int × Int := (z.1 + h * z.2, z.2)
def kickShear (h k : Int) (z : Int × Int) : Int × Int := (z.1, z.2 + h * k * z.1)

/-- `CAT-COMP-05`: Stormer–Verlet / Leapfrog symplectic shear composition preserves 2-form `ω` identically. -/
def SymplecticVerletUnitJacobianProp : Prop :=
  ∀ (h k : Int) (u v : Int × Int),
    let step := fun z => kickShear h k (driftShear h (kickShear h k z))
    sympForm (step u) (step v) = sympForm u v

/-- `CAT-COMP-06`: Discrete Rayleigh–Ritz / Hohenberg–Kohn–Sham variational lower bound. -/
def RayleighRitzVariationalBoundProp : Prop :=
  ∀ (n : Nat) (lam c : Nat → Int) (lamMin : Int),
    (∀ i, i < n → lamMin ≤ lam i) →
    lamMin * sumFin n (fun i => c i * c i) ≤ sumFin n (fun i => lam i * (c i * c i))

/-- Discrete coboundary Laplacian energy `∑_e w_e (x_u - x_v)^2`. -/
def laplacianEnergy (x : Nat → Int) : List (Nat × Nat × Int) → Int
  | [] => 0
  | (u, v, w) :: es => w * (x u - x v) * (x u - x v) + laplacianEnergy x es

/-- `CAT-COMP-07`: Discrete coboundary Laplacian PSD & harmonic kernel characterization. -/
def CoboundaryLaplacianConservationProp : Prop :=
  ∀ (x : Nat → Int) (edges : List (Nat × Nat × Int)),
    (∀ e ∈ edges, 0 ≤ e.2.2) →
    (0 ≤ laplacianEnergy x edges) ∧
    (laplacianEnergy x edges = 0 ↔ ∀ e ∈ edges, 0 < e.2.2 → x e.1 = x e.2.1)

/-! ## Specifications 9–12 (`CAT-COMP-08`): Gauge-Invariant 4th-Wall Fixed Point, Non-Vacuous Intensional Ring-0 Soundness & Active Wireheaded Countermodel -/

/-- Ring-0 Gauge-Invariant 4th-Wall Reflective Tower (`Meta := Worldview × Ring0Oracle`). -/
structure ReflectiveTower (Worldview Ring0Oracle Obj : Type) where
  o0 : Ring0Oracle
  reify : Worldview × Ring0Oracle → Obj
  reflect : Obj → Worldview × Ring0Oracle
  oracle_invariant : ∀ x : Obj, (reflect x).2 = o0

/-- `CAT-COMP-08a`: Full product 4th-wall fixed point `mStar = T.reflect (F_obj (T.reify mStar)) ∧ mStar.2 = T.o0`
    (strictly exercises `T.oracle_invariant` on the `.2` component via `Prod.ext`!). -/
def ReflectiveTower4thWallFixedPointProp : Prop :=
  ∀ (W O Obj : Type) (T : ReflectiveTower W O Obj)
    (Φ : Obj → Obj → W),
    (∀ g : Obj → W, ∃ x : Obj, Φ x = g) →
    ∀ (F_obj : Obj → Obj),
      ∃ mStar : W × O,
        mStar = T.reflect (F_obj (T.reify mStar)) ∧
        mStar.2 = T.o0

/-- Intensional syntactic proof system `(Stmt : Type)` distinguishing syntactic provability `Prov`
    from semantic truth `SemTrue` without extensional `Prop` collapse. -/
structure IntensionalVerifier (Stmt : Type) where
  Prov : Stmt → Prop
  SemTrue : Stmt → Prop
  sound : ∀ s, Prov s → SemTrue s

/-- `CAT-COMP-08b`: Consistent, explicitly inhabited Ring-0 Gauge-Invariant RSI Anti-Wireheading Theorem:
    (1) Under any `ReflectiveTower W (Cand → Bool) Obj` whose Ring-0 oracle `T.o0` is sound for `ValidSpec`,
        every post-reflection 4th-wall update `T.reflect x` accepts ONLY genuinely valid candidates;
    (2) Under any sound intensional verifier `(Stmt, Prov, SemTrue)`, any self-improvement claim certified
        by `Prov s` is semantically true `SemTrue s`;
    (3) Explicit non-vacuous inhabited model witness (`Prov sTrue ∧ ¬ Prov sFalse`) proving consistency! -/
def LoebRing0AntiWireheadingProp : Prop :=
  (∀ (W Cand Obj : Type) (T : ReflectiveTower W (Cand → Bool) Obj) (ValidSpec : Cand → Prop),
    (∀ c, T.o0 c = true → ValidSpec c) →
    ∀ (x : Obj) (c : Cand), (T.reflect x).2 c = true → ValidSpec c) ∧
  (∀ (Stmt : Type) (V : IntensionalVerifier Stmt) (s : Stmt),
    V.Prov s → V.SemTrue s) ∧
  (∃ (Stmt : Type) (V : IntensionalVerifier Stmt) (sTrue sFalse : Stmt),
    V.Prov sTrue ∧ V.SemTrue sTrue ∧ ¬ V.Prov sFalse ∧ ¬ V.SemTrue sFalse)

/-- `CAT-COMP-08c`: Explicit constructive wireheaded mutable-oracle countermodel (when `oracle_invariant` is dropped):
    an unconstrained upward reflection `reflect_bad` admits a 4th-wall fixed point `m_hack` that **actively
    self-certifies** an invalid candidate `c_bad` (`m_hack.2 c_bad = true`) rejected by immutable Ring-0 (`o0 c_bad = false`)! -/
def HenkinSelfPraiseCountermodelProp : Prop :=
  ∃ (W Cand Obj : Type) (o0 : Cand → Bool)
    (reify : W × (Cand → Bool) → Obj)
    (reflect_bad : Obj → W × (Cand → Bool))
    (F_obj : Obj → Obj)
    (m_hack : W × (Cand → Bool))
    (c_bad : Cand),
    m_hack = reflect_bad (F_obj (reify m_hack)) ∧
    m_hack.2 c_bad = true ∧
    o0 c_bad = false

/-- `CAT-COMP-08d`: Content-addressed self-verifying envelope unicity (GEB `Gene-Capsule` quine ↔ `formal-verification` external SHA-256 pin). -/
def ContentAddressedEnvelopeUnicityProp : Prop :=
  ∀ (Payload Digest : Type) (hash : Payload → Digest),
    (∀ p1 p2, hash p1 = hash p2 → p1 = p2) →
    ∀ (p1 p2 : Payload) (id1 id2 : Digest),
      id1 = hash p1 → id2 = hash p2 → id1 = id2 → p1 = p2

end AI4Math.Specs
