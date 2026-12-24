import AI4Math.Specs.CatCompressionSpecs

/-!
# AI4Math Cross-Discipline Categorical Compression & Self-Reference Proofs (`cat_selfref`, Round-3 Hardened)

Proves all 12 specifications from `plt`-owned immutable `AI4Math.Specs.CatCompressionSpecs`
with ZERO `sorry`, ZERO warnings, ZERO `native_decide`, ZERO custom axioms across
Lean 4.34.0 (`read-only specification boundary` + `leanchecker`), Lean 4.36.0, and Lean 4.29.0.
-/

namespace AI4Math.CatCompression

open AI4Math.Specs

/-! ## Core Arithmetic & `sumFin` Lemmas -/

private theorem sumFin_congr (n : Nat) (f g : Nat → Int)
    (h : ∀ i, i < n → f i = g i) : sumFin n f = sumFin n g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumFin]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h m (Nat.lt_succ_self m)]

private theorem sumFin_zero (n : Nat) (f : Nat → Int)
    (h : ∀ i, i < n → f i = 0) : sumFin n f = 0 := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumFin]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h m (Nat.lt_succ_self m)]
    omega

private theorem sumFin_add (n : Nat) (f g : Nat → Int) :
    sumFin n (fun i => f i + g i) = sumFin n f + sumFin n g := by
  induction n with
  | zero => simp [sumFin]
  | succ m ih =>
    simp only [sumFin]
    rw [ih]
    omega

private theorem sumFin_mul_left (n : Nat) (c : Int) (f : Nat → Int) :
    c * sumFin n f = sumFin n (fun i => c * f i) := by
  induction n with
  | zero => simp [sumFin]
  | succ m ih =>
    simp only [sumFin, Int.mul_add]
    rw [ih]

private theorem sumFin_mul_right (n : Nat) (c : Int) (f : Nat → Int) :
    sumFin n f * c = sumFin n (fun i => f i * c) := by
  induction n with
  | zero => simp [sumFin]
  | succ m ih =>
    simp only [sumFin, Int.add_mul]
    rw [ih]

private theorem sumFin_swap (n m : Nat) (f : Nat → Nat → Int) :
    sumFin n (fun i => sumFin m (fun j => f i j)) =
    sumFin m (fun j => sumFin n (fun i => f i j)) := by
  induction n with
  | zero =>
    simp only [sumFin]
    induction m with
    | zero => rfl
    | succ k ihk => simp only [sumFin]; rw [← ihk]; omega
  | succ r ihr =>
    simp only [sumFin]
    rw [ihr, ← sumFin_add]

private theorem sumFin_succ_shift (n : Nat) (f : Nat → Int) :
    sumFin (n + 1) f = f 0 + sumFin n (fun k => f (k + 1)) := by
  induction n with
  | zero => simp [sumFin]
  | succ m ih =>
    change sumFin (m + 1) f + f (m + 1) = f 0 + (sumFin m (fun k => f (k + 1)) + f (m + 1))
    rw [ih]
    omega

private theorem sumFin_zero_tail (a b : Nat) (f : Nat → Int)
    (hab : a ≤ b) (hz : ∀ i, a ≤ i → i < b → f i = 0) :
    sumFin a f = sumFin b f := by
  induction b with
  | zero =>
    have ha : a = 0 := by omega
    subst ha; rfl
  | succ k ih =>
    by_cases hle : a ≤ k
    · have h1 := ih hle (fun i hi1 hi2 => hz i hi1 (Nat.lt_succ_of_lt hi2))
      have h2 := hz k hle (Nat.lt_succ_self k)
      simp only [sumFin]
      rw [h1, h2]
      omega
    · have ha : a = k + 1 := by omega
      subst ha; rfl

private theorem sumFin_le (n : Nat) (f g : Nat → Int)
    (h : ∀ i, i < n → f i ≤ g i) : sumFin n f ≤ sumFin n g := by
  induction n with
  | zero => simp [sumFin]
  | succ m ih =>
    simp only [sumFin]
    have h1 := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have h2 := h m (Nat.lt_succ_self m)
    omega

private theorem sumFin_mod_congr (n : Nat) (M : Int) (f g : Nat → Int)
    (h : ∀ i, i < n → f i % M = g i % M) :
    (sumFin n f) % M = (sumFin n g) % M := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumFin]
    rw [Int.add_emod, ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h m (Nat.lt_succ_self m), ← Int.add_emod]

private theorem sumFin_split_mod (N s : Nat) (hN : 0 < N) (f : Nat → Int)
    (hPer : ∀ i, f (i + N) = f i) :
    sumFin N (fun k => f (k + s)) = sumFin N f := by
  induction s with
  | zero =>
    apply sumFin_congr; intro k _; simp
  | succ r ih =>
    rw [← ih]
    -- Show ∑_{k=0}^{N-1} f(k + r + 1) = ∑_{k=0}^{N-1} f(k + r)
    cases N with
    | zero => omega
    | succ m =>
      have hL : sumFin (m + 1) (fun k => f (k + (r + 1))) =
          sumFin m (fun k => f (k + r + 1)) + f (m + r + 1) := by
        change sumFin m (fun k => f (k + (r + 1))) + f (m + (r + 1)) = _
        have h1 : sumFin m (fun k => f (k + (r + 1))) = sumFin m (fun k => f (k + r + 1)) := by
          apply sumFin_congr; intro k _; rw [Nat.add_assoc]
        have h2 : f (m + (r + 1)) = f (m + r + 1) := by rw [Nat.add_assoc]
        rw [h1, h2]
      have hR : sumFin (m + 1) (fun k => f (k + r)) =
          f (0 + r) + sumFin m (fun k => f (k + 1 + r)) := sumFin_succ_shift m (fun k => f (k + r))
      have hMid : sumFin m (fun k => f (k + r + 1)) = sumFin m (fun k => f (k + 1 + r)) := by
        apply sumFin_congr; intro k _; congr 1; omega
      have hWrap : f (m + r + 1) = f (0 + r) := by
        have : m + r + 1 = (0 + r) + (m + 1) := by omega
        rw [this, hPer (0 + r)]
      rw [hL, hR, hMid, hWrap]
      omega

private theorem sumFin_shift_modSub (N m : Nat) (hN : 0 < N) (f : Nat → Int)
    (hPer : ∀ i, f (i % N) = f i) :
    sumFin N (fun k => f (modSub N k m)) = sumFin N f := by
  have hStep : sumFin N (fun k => f (modSub N k m)) = sumFin N (fun k => f (k + (N - m % N))) := by
    apply sumFin_congr; intro k _
    unfold modSub
    have hm : m % N < N := Nat.mod_lt m hN
    have heq : k + N - m % N = k + (N - m % N) := by omega
    rw [heq, hPer]
  rw [hStep]
  apply sumFin_split_mod N (N - m % N) hN f
  intro i
  rw [← hPer (i + N), Nat.add_mod_right, hPer]

/-! ## Causal Power Series Ring Laws (`Int[[X]]`) for `CAT-COMP-01a` -/

private theorem causalConv_dirac_left (f : Nat → Int) (t : Nat) :
    causalConv diracDelta f t = f t := by
  unfold causalConv
  rw [sumFin_succ_shift]
  have hTail : sumFin t (fun k => diracDelta (k + 1) * f (t - (k + 1))) = 0 := by
    apply sumFin_zero; intro k _; simp [diracDelta]
  rw [hTail]
  simp [diracDelta]

private theorem causalConv_comm (f g : Nat → Int) (t : Nat) :
    causalConv f g t = causalConv g f t := by
  unfold causalConv
  -- Induction on `t` via reverse reindexing: ∑_{k=0}^{t} f(k) g(t-k) = ∑_{k=0}^{t} g(k) f(t-k)
  have hRev : ∀ (n : Nat) (h : Nat → Int),
      sumFin (n + 1) (fun k => h (n - k)) = sumFin (n + 1) h := by
    intro n
    induction n with
    | zero => intro h; simp [sumFin]
    | succ m ih =>
      intro h
      rw [sumFin_succ_shift]
      simp only [Nat.sub_zero]
      have hSub : sumFin (m + 1) (fun k => h (m + 1 - (k + 1))) =
          sumFin (m + 1) (fun k => h (m - k)) := by
        apply sumFin_congr; intro k _; congr 1; omega
      rw [hSub, ih h]
      simp only [sumFin]
      omega
  have h1 := hRev t (fun k => g k * f (t - k))
  rw [← h1]
  apply sumFin_congr
  intro k hk
  have hkk : t - (t - k) = k := by omega
  rw [hkk, Int.mul_comm]

private theorem causalConv_assoc (f g h : Nat → Int) (t : Nat) :
    causalConv (causalConv f g) h t = causalConv f (causalConv g h) t := by
  unfold causalConv
  -- Rewrite both sides as double sums over square `[0..t] × [0..t]` with indicator `i + j ≤ t`
  have hL : sumFin (t + 1) (fun k => sumFin (k + 1) (fun i => f i * g (k - i)) * h (t - k)) =
      sumFin (t + 1) (fun k => sumFin (t + 1) (fun i => if i ≤ k then f i * g (k - i) * h (t - k) else 0)) := by
    apply sumFin_congr; intro k hk
    rw [sumFin_mul_right]
    rw [← sumFin_zero_tail (k + 1) (t + 1) (fun i => if i ≤ k then f i * g (k - i) * h (t - k) else 0) (by omega)]
    · apply sumFin_congr; intro i hi
      have hle : i ≤ k := by omega
      simp [hle]
    · intro i hi1 _
      have hnot : ¬ (i ≤ k) := by omega
      simp [hnot]
  rw [hL, sumFin_swap]
  apply sumFin_congr; intro i hi
  -- Show ∑_{k=0}^{t} (if i ≤ k then f i * g (k-i) * h (t-k) else 0) = f i * ∑_{j=0}^{t-i} g j * h ((t-i) - j)
  rw [sumFin_mul_left]
  -- Split off `k < i` prefix which is 0, then shift `k = i + j`
  have hShift : ∀ (m : Nat) (F : Nat → Int),
      (∀ k, k < i → F k = 0) →
      i ≤ m →
      sumFin (m + 1) F = sumFin (m - i + 1) (fun j => F (i + j)) := by
    intro m F hZero him
    induction m with
    | zero =>
      have hi0 : i = 0 := by omega
      subst hi0; simp [sumFin]
    | succ r ih =>
      by_cases hle : i ≤ r
      · have hEq : r + 1 - i + 1 = (r - i + 1) + 1 := by omega
        rw [hEq]
        change sumFin (r + 1) F + F (r + 1) =
          sumFin (r - i + 1) (fun j => F (i + j)) + F (i + (r - i + 1))
        rw [ih hle]
        have hIdx : i + (r - i + 1) = r + 1 := by omega
        rw [hIdx]
      · have hir : i = r + 1 := by omega
        subst hir
        have hSub : r + 1 - (r + 1) + 1 = 1 := by omega
        rw [hSub]
        change sumFin (r + 1) F + F (r + 1) = 0 + F (r + 1 + 0)
        have hPre : sumFin (r + 1) F = 0 := sumFin_zero (r + 1) F (fun k hk => hZero k hk)
        rw [hPre, Int.zero_add, Nat.add_zero]
  have hZeroPrefix : ∀ k, k < i → (if i ≤ k then f i * g (k - i) * h (t - k) else 0) = 0 := by
    intro k hk
    have hnot : ¬ (i ≤ k) := by omega
    simp [hnot]
  rw [hShift t _ hZeroPrefix (by omega)]
  apply sumFin_congr; intro j hj
  have hle : i ≤ i + j := by omega
  have hs1 : i + j - i = j := by omega
  have hs2 : t - (i + j) = t - i - j := by omega
  simp only [hle, ↓reduceIte, hs1, hs2, Int.mul_assoc]

/-! ## 1. `CAT-COMP-01a`: Genuine Causal Power-Series ARMA/IIR Inverse & Transfer Factorization -/

theorem arma_iir_rational_shift_equiv : ArmaIirRationalShiftEquivProp := by
  have hPoly : ∀ (aRest b : List Int) (u : CausalSignal) (t : Nat),
      causalConv (armaDenSeq aRest) (armaRecStep aRest b u) t = causalConv (armaNumSeq b) u t := by
    intro aRest b u t
    change sumFin (t + 1) (fun k => armaDenSeq aRest k * armaRecStep aRest b u (t - k)) = causalConv (armaNumSeq b) u t
    rw [sumFin_succ_shift]
    have h0 : armaDenSeq aRest 0 * armaRecStep aRest b u (t - 0) = armaRecStep aRest b u t := by
      simp [armaDenSeq]
    rw [h0]
    have hUnf : armaRecStep aRest b u t =
        causalConv (armaNumSeq b) u t -
        sumFin t (fun k => armaDenSeq aRest (k + 1) * armaRecStep aRest b u (t - (k + 1))) := by
      rw [armaRecStep]
      congr 1
      apply sumFin_congr; intro k hk
      have hle : k + 1 ≤ t := by omega
      simp [hle]
    rw [hUnf]
    omega
  have hGreen : ∀ (aRest : List Int) (t : Nat),
      causalConv (armaDenSeq aRest) (iirImpulseResp aRest) t = diracDelta t := by
    intro aRest t
    change sumFin (t + 1) (fun k => armaDenSeq aRest k * iirImpulseResp aRest (t - k)) = diracDelta t
    rw [sumFin_succ_shift]
    have h0 : armaDenSeq aRest 0 * iirImpulseResp aRest (t - 0) = iirImpulseResp aRest t := by
      simp [armaDenSeq]
    rw [h0]
    have hUnf : iirImpulseResp aRest t =
        diracDelta t -
        sumFin t (fun k => armaDenSeq aRest (k + 1) * iirImpulseResp aRest (t - (k + 1))) := by
      rw [iirImpulseResp]
      congr 1
      apply sumFin_congr; intro k hk
      have hle : k + 1 ≤ t := by omega
      simp [hle]
    rw [hUnf]
    omega
  have hFactor : ∀ (aRest b : List Int) (u : CausalSignal) (t : Nat),
      armaRecStep aRest b u t = causalConv (iirImpulseResp aRest) (firFilter b u) t := by
    intro aRest b u t
    have hLeftEq : ∀ k, causalConv (iirImpulseResp aRest) (armaDenSeq aRest) k = diracDelta k := by
      intro k
      rw [causalConv_comm, hGreen aRest k]
    have hRightEq : ∀ k, causalConv (armaDenSeq aRest) (armaRecStep aRest b u) k = firFilter b u k := by
      intro k
      exact hPoly aRest b u k
    calc
      armaRecStep aRest b u t
          = causalConv diracDelta (armaRecStep aRest b u) t := (causalConv_dirac_left _ t).symm
      _ = causalConv (causalConv (iirImpulseResp aRest) (armaDenSeq aRest)) (armaRecStep aRest b u) t := by
          change sumFin (t + 1) (fun k => diracDelta k * armaRecStep aRest b u (t - k)) =
            sumFin (t + 1) (fun k => causalConv (iirImpulseResp aRest) (armaDenSeq aRest) k * armaRecStep aRest b u (t - k))
          apply sumFin_congr; intro k _
          rw [hLeftEq k]
      _ = causalConv (iirImpulseResp aRest) (causalConv (armaDenSeq aRest) (armaRecStep aRest b u)) t :=
          causalConv_assoc _ _ _ t
      _ = causalConv (iirImpulseResp aRest) (firFilter b u) t := by
          change sumFin (t + 1) (fun k => iirImpulseResp aRest k * causalConv (armaDenSeq aRest) (armaRecStep aRest b u) (t - k)) =
            sumFin (t + 1) (fun k => iirImpulseResp aRest k * firFilter b u (t - k))
          apply sumFin_congr; intro k _
          rw [hRightEq (t - k)]
  have hFir : ∀ (b : List Int) (u : CausalSignal) (t : Nat),
      armaRecStep [] b u t = firFilter b u t := by
    intro b u t
    rw [armaRecStep]
    have hZ : sumFin t (fun k => if k + 1 ≤ t then armaDenSeq [] (k + 1) * armaRecStep [] b u (t - (k + 1)) else 0) = 0 := by
      apply sumFin_zero; intro k _
      simp [armaDenSeq, coeffAt]
    rw [hZ]
    unfold firFilter
    omega
  exact ⟨hPoly, hGreen, hFactor, hFir⟩

/-! ## 2. `CAT-COMP-01b`: `Z/NZ` Cyclic-Group Pontryagin / DFT / NTT Homomorphism + Primitive Root + Zero-Padding -/

private theorem modSub_shift (N s k m : Nat) (hN : 0 < N) :
    modSub N (modSub N k m) s = modSub N (modSub N k s) m := by
  unfold modSub
  have hm : m % N < N := Nat.mod_lt m hN
  have hs : s % N < N := Nat.mod_lt s hN
  have h1 : (k + N - m % N) % N + N - s % N = (k + N - m % N) % N + (N - s % N) := by omega
  have h2 : (k + N - s % N) % N + N - m % N = (k + N - s % N) % N + (N - m % N) := by omega
  rw [h1, h2]
  have ha : ((k + N - m % N) % N + (N - s % N)) % N = ((k + N - m % N) + (N - s % N)) % N := by
    rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
  have hb : ((k + N - s % N) % N + (N - m % N)) % N = ((k + N - s % N) + (N - m % N)) % N := by
    rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
  rw [ha, hb]
  have heq : k + N - m % N + (N - s % N) = k + N - s % N + (N - m % N) := by omega
  rw [heq]

private theorem int_pow_mod_periodic (N : Nat) (M omega : Int) (hRoot : (omega ^ N) % M = 1 % M) :
    ∀ (a q : Nat), (omega ^ (a + q * N)) % M = (omega ^ a) % M := by
  intro a q
  induction q with
  | zero => simp
  | succ r ih =>
    have hExp : a + (r + 1) * N = (a + r * N) + N := by
      rw [Nat.succ_mul]; omega
    rw [hExp, Int.pow_add, Int.mul_emod, ih, hRoot, ← Int.mul_emod, Int.mul_one]

private theorem int_pow_mod_congr (N : Nat) (M omega : Int) (_hN : 0 < N) (hRoot : (omega ^ N) % M = 1 % M)
    (e1 e2 : Nat) (hMod : e1 % N = e2 % N) :
    (omega ^ e1) % M = (omega ^ e2) % M := by
  have h1 : e1 = e1 % N + (e1 / N) * N := by
    have := Nat.div_add_mod e1 N
    rw [Nat.mul_comm] at this
    omega
  have h2 : e2 = e2 % N + (e2 / N) * N := by
    have := Nat.div_add_mod e2 N
    rw [Nat.mul_comm] at this
    omega
  calc
    (omega ^ e1) % M = (omega ^ (e1 % N + (e1 / N) * N)) % M := by rw [← h1]
    _ = (omega ^ (e1 % N)) % M := int_pow_mod_periodic N M omega hRoot _ _
    _ = (omega ^ (e2 % N)) % M := by rw [hMod]
    _ = (omega ^ (e2 % N + (e2 / N) * N)) % M := (int_pow_mod_periodic N M omega hRoot _ _).symm
    _ = (omega ^ e2) % M := by rw [← h2]

private theorem dft_conv_hom_aux (N : Nat) (M omega : Int) (x h : Nat → Int) (r : Nat)
    (hN : 0 < N) (_hM : 0 < M) (hRoot : (omega ^ N) % M = 1 % M) :
    (dftAt N omega (cyclicConv N x h) r) % M =
    (dftAt N omega x r * dftAt N omega h r) % M := by
  unfold dftAt cyclicConv
  -- Expand LHS: ∑_k (∑_m x m * h(modSub N k m)) * ω^(r*k)
  have hExp1 :
      sumFin N (fun k => sumFin N (fun m => x m * h (modSub N k m)) * omega ^ (r * k)) =
      sumFin N (fun m => x m * sumFin N (fun k => h (modSub N k m) * omega ^ (r * k))) := by
    calc
      sumFin N (fun k => sumFin N (fun m => x m * h (modSub N k m)) * omega ^ (r * k))
          = sumFin N (fun k => sumFin N (fun m => (x m * h (modSub N k m)) * omega ^ (r * k))) := by
            apply sumFin_congr; intro k _; exact sumFin_mul_right N _ _
      _ = sumFin N (fun m => sumFin N (fun k => (x m * h (modSub N k m)) * omega ^ (r * k))) :=
            sumFin_swap N N _
      _ = sumFin N (fun m => sumFin N (fun k => x m * (h (modSub N k m) * omega ^ (r * k)))) := by
            apply sumFin_congr; intro m _
            apply sumFin_congr; intro k _
            exact Int.mul_assoc _ _ _
      _ = sumFin N (fun m => x m * sumFin N (fun k => h (modSub N k m) * omega ^ (r * k))) := by
            apply sumFin_congr; intro m _; exact (sumFin_mul_left N (x m) _).symm
  rw [hExp1]
  -- Expand RHS: (∑_m x m * ω^(r*m)) * (∑_j h j * ω^(r*j)) = ∑_m x m * (ω^(r*m) * ∑_j h j * ω^(r*j))
  have hExp2 :
      sumFin N (fun m => x m * omega ^ (r * m)) * sumFin N (fun j => h j * omega ^ (r * j)) =
      sumFin N (fun m => x m * (omega ^ (r * m) * sumFin N (fun j => h j * omega ^ (r * j)))) := by
    rw [sumFin_mul_right]
    apply sumFin_congr; intro m _
    exact Int.mul_assoc _ _ _
  rw [hExp2]
  apply sumFin_mod_congr
  intro m hm
  rw [Int.mul_emod, Int.mul_emod (x m)]
  congr 1
  -- Show (∑_k h(modSub N k m) * ω^(r*k)) % M = (ω^(r*m) * ∑_j h j * ω^(r*j)) % M
  rw [sumFin_mul_left]
  -- Replace ω^(r*k) with ω^(r*m) * ω^(r * modSub N k m) mod M
  have hInner :
      (sumFin N (fun k => h (modSub N k m) * omega ^ (r * k))) % M =
      (sumFin N (fun k => omega ^ (r * m) * (h (modSub N k m) * omega ^ (r * modSub N k m)))) % M := by
    apply sumFin_mod_congr
    intro k hk
    have hPowEq : (omega ^ (r * k)) % M = (omega ^ (r * m + r * modSub N k m)) % M := by
      apply int_pow_mod_congr N M omega hN hRoot
      -- Show (r * k) % N = (r * m + r * ((k + N - m % N) % N)) % N
      have hmMod : m % N = m := Nat.mod_eq_of_lt hm
      unfold modSub
      rw [hmMod]
      have hFact : r * m + r * ((k + N - m) % N) = r * (m + (k + N - m) % N) := (Nat.mul_add ..).symm
      rw [hFact, Nat.mul_mod r k, Nat.mul_mod r (m + (k + N - m) % N)]
      congr 1
      have hModAdd : (m + (k + N - m) % N) % N = (m + (k + N - m)) % N := by
        rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
      rw [hModAdd]
      have hSum : m + (k + N - m) = k + N := by omega
      rw [hSum, Nat.add_mod_right]
    have hAssoc : omega ^ (r * m) * (h (modSub N k m) * omega ^ (r * modSub N k m)) =
        h (modSub N k m) * (omega ^ (r * m) * omega ^ (r * modSub N k m)) := by
      rw [← Int.mul_assoc, Int.mul_comm (omega ^ (r * m)), Int.mul_assoc]
    rw [hAssoc, ← Int.pow_add, Int.mul_emod, hPowEq, ← Int.mul_emod]
  rw [hInner]
  -- Reindex `j = modSub N k m` over `Fin N`!
  have hReidx :
      sumFin N (fun k => omega ^ (r * m) * (h (modSub N k m) * omega ^ (r * modSub N k m))) =
      sumFin N (fun j => omega ^ (r * m) * (h j * omega ^ (r * j))) := by
    let g : Nat → Int := fun j => omega ^ (r * m) * (h (j % N) * omega ^ (r * (j % N)))
    have hg1 : sumFin N (fun k => omega ^ (r * m) * (h (modSub N k m) * omega ^ (r * modSub N k m))) =
        sumFin N (fun k => g (modSub N k m)) := by
      apply sumFin_congr; intro k _
      have hLt : modSub N k m < N := Nat.mod_lt _ hN
      simp [g, Nat.mod_eq_of_lt hLt]
    have hg2 : sumFin N g = sumFin N (fun j => omega ^ (r * m) * (h j * omega ^ (r * j))) := by
      apply sumFin_congr; intro j hj
      simp [g, Nat.mod_eq_of_lt hj]
    rw [hg1, ← hg2]
    exact sumFin_shift_modSub N m hN g (fun i => by simp [g])
  rw [hReidx]

theorem cyclic_group_dft_convolution : CyclicGroupDftConvolutionProp := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro N s hN x h k
    unfold cyclicConv cyclicShift
    apply sumFin_congr
    intro m _
    rw [modSub_shift N s k m hN]
  · intro N M omega x h r hN hM hRoot
    exact dft_conv_hom_aux N M omega x h r hN hM hRoot
  · refine ⟨4, 5, 2, rfl, rfl, rfl, ?_, ?_, ?_, ?_⟩ <;> decide
  · intro Lx Lh N x h hLx hLh hN k hk
    unfold linearConv cyclicConv
    have hLxN : Lx ≤ N := by omega
    rw [← sumFin_zero_tail Lx N _ hLxN]
    · apply sumFin_congr
      intro m hm
      unfold zeroPad
      simp only [hm, ↓reduceIte]
      by_cases hmk : m ≤ k
      · have hsub : modSub N k m = k - m := by
          unfold modSub
          have hmMod : m % N = m := Nat.mod_eq_of_lt (by omega)
          rw [hmMod]
          have hAdd : k + N - m = (k - m) + N := by omega
          rw [hAdd, Nat.add_mod_right]
          exact Nat.mod_eq_of_lt (by omega)
        rw [hsub]
        by_cases hkm : k - m < Lh
        · simp [hmk, hkm]
        · simp [hmk, hkm]
      · have hsubGe : Lh ≤ modSub N k m := by
          unfold modSub
          have hmMod : m % N = m := Nat.mod_eq_of_lt (by omega)
          rw [hmMod]
          have hBound : k + N - m < N := by omega
          rw [Nat.mod_eq_of_lt hBound]
          omega
        have hNotLt : ¬ (modSub N k m < Lh) := by omega
        simp [hmk, hNotLt]
    · intro i hi1 _hi2
      unfold zeroPad
      have hNot : ¬ (i < Lx) := by omega
      simp [hNot]

/-! ## 3–8. `CAT-COMP-02..07` Cross-Discipline Structural Proofs -/

theorem kalman_lqr_riccati_duality : KalmanLqrRiccatiDualityProp := by
  intro n m A p x
  calc
    sumFin m (fun i => p i * sumFin n (fun j => A i j * x j))
        = sumFin m (fun i => sumFin n (fun j => p i * (A i j * x j))) := by
          apply sumFin_congr; intro i _; exact sumFin_mul_left n (p i) _
    _ = sumFin n (fun j => sumFin m (fun i => p i * (A i j * x j))) := sumFin_swap m n _
    _ = sumFin n (fun j => sumFin m (fun i => (A i j * p i) * x j)) := by
          apply sumFin_congr; intro j _
          apply sumFin_congr; intro i _
          rw [← Int.mul_assoc, Int.mul_comm (p i) (A i j)]
    _ = sumFin n (fun j => (sumFin m (fun i => A i j * p i)) * x j) := by
          apply sumFin_congr; intro j _; exact (sumFin_mul_right m (x j) _).symm

private theorem semiringSum_congr {S : Type} (R : CommSemiring S) (n : Nat) (f g : Nat → S)
    (h : ∀ i, i < n → f i = g i) : semiringSum R n f = semiringSum R n g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [semiringSum]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h m (Nat.lt_succ_self m)]

private theorem semiringSum_add {S : Type} (R : CommSemiring S) (n : Nat) (f g : Nat → S) :
    semiringSum R n (fun i => R.add (f i) (g i)) = R.add (semiringSum R n f) (semiringSum R n g) := by
  induction n with
  | zero => simp only [semiringSum]; exact (R.add_zero R.zero).symm
  | succ m ih =>
    simp only [semiringSum]
    rw [ih]
    have h1 := R.add_assoc (semiringSum R m f) (semiringSum R m g) (R.add (f m) (g m))
    have h2 := R.add_assoc (semiringSum R m g) (f m) (g m)
    have h3 := R.add_comm (semiringSum R m g) (f m)
    have h4 := R.add_assoc (f m) (semiringSum R m g) (g m)
    have h5 := R.add_assoc (semiringSum R m f) (f m) (R.add (semiringSum R m g) (g m))
    rw [h1, ← h2, h3, h4, ← h5]

private theorem semiringSum_mul_left {S : Type} (R : CommSemiring S) (n : Nat) (c : S) (f : Nat → S) :
    R.mul c (semiringSum R n f) = semiringSum R n (fun i => R.mul c (f i)) := by
  induction n with
  | zero => simp only [semiringSum]; exact R.mul_zero c
  | succ m ih => simp only [semiringSum]; rw [R.mul_add, ih]

private theorem semiringSum_mul_right {S : Type} (R : CommSemiring S) (n : Nat) (c : S) (f : Nat → S) :
    R.mul (semiringSum R n f) c = semiringSum R n (fun i => R.mul (f i) c) := by
  induction n with
  | zero => simp only [semiringSum]; exact R.zero_mul c
  | succ m ih => simp only [semiringSum]; rw [R.add_mul, ih]

private theorem semiringSum_swap {S : Type} (R : CommSemiring S) (n m : Nat) (f : Nat → Nat → S) :
    semiringSum R n (fun i => semiringSum R m (fun j => f i j)) =
    semiringSum R m (fun j => semiringSum R n (fun i => f i j)) := by
  induction n with
  | zero =>
    simp only [semiringSum]
    induction m with
    | zero => rfl
    | succ k ihk => simp only [semiringSum]; rw [← ihk, R.add_zero]
  | succ r ihr => simp only [semiringSum]; rw [ihr, ← semiringSum_add]

theorem semiring_dp_elimination : SemiringDpEliminationProp := by
  intro S R n m a B c
  calc
    semiringSum R n (fun k => R.mul (a k) (semiringSum R m (fun j => R.mul (B k j) (c j))))
        = semiringSum R n (fun k => semiringSum R m (fun j => R.mul (a k) (R.mul (B k j) (c j)))) := by
          apply semiringSum_congr; intro k _; exact semiringSum_mul_left R m (a k) _
    _ = semiringSum R m (fun j => semiringSum R n (fun k => R.mul (a k) (R.mul (B k j) (c j)))) :=
          semiringSum_swap R n m _
    _ = semiringSum R m (fun j => semiringSum R n (fun k => R.mul (R.mul (a k) (B k j)) (c j))) := by
          apply semiringSum_congr; intro j _
          apply semiringSum_congr; intro k _
          exact (R.mul_assoc (a k) (B k j) (c j)).symm
    _ = semiringSum R m (fun j => R.mul (semiringSum R n (fun k => R.mul (a k) (B k j))) (c j)) := by
          apply semiringSum_congr; intro j _; exact (semiringSum_mul_right R n (c j) _).symm

theorem detailed_balance_stationary : DetailedBalanceStationaryProp := by
  intro n pi P S hDB hRow j hj
  calc
    sumFin n (fun i => pi i * P i j)
        = sumFin n (fun i => pi j * P j i) := by
          apply sumFin_congr; intro i hi; exact hDB i j hi hj
    _ = pi j * sumFin n (fun i => P j i) := (sumFin_mul_left n (pi j) _).symm
    _ = pi j * S := by rw [hRow j hj]

private theorem sympForm_drift (h : Int) (u v : Int × Int) :
    sympForm (driftShear h u) (driftShear h v) = sympForm u v := by
  rcases u with ⟨q1, p1⟩
  rcases v with ⟨q2, p2⟩
  unfold sympForm driftShear
  simp only []
  have h1 : (q1 + h * p1) * p2 = q1 * p2 + h * p1 * p2 := Int.add_mul q1 (h * p1) p2
  have h2 : p1 * (q2 + h * p2) = p1 * q2 + p1 * (h * p2) := Int.mul_add p1 q2 (h * p2)
  have h3 : h * p1 * p2 = p1 * (h * p2) := by rw [Int.mul_comm h p1, Int.mul_assoc]
  rw [h1, h2, h3]
  omega

private theorem sympForm_kick (h k : Int) (u v : Int × Int) :
    sympForm (kickShear h k u) (kickShear h k v) = sympForm u v := by
  rcases u with ⟨q1, p1⟩
  rcases v with ⟨q2, p2⟩
  unfold sympForm kickShear
  simp only []
  have h1 : q1 * (p2 + h * k * q2) = q1 * p2 + q1 * (h * k * q2) := Int.mul_add q1 p2 (h * k * q2)
  have h2 : (p1 + h * k * q1) * q2 = p1 * q2 + h * k * q1 * q2 := Int.add_mul p1 (h * k * q1) q2
  have h3 : q1 * (h * k * q2) = h * k * q1 * q2 := by
    rw [← Int.mul_assoc, Int.mul_comm q1 (h * k), Int.mul_assoc]
  rw [h1, h2, h3]
  omega

theorem symplectic_verlet_unit_jacobian : SymplecticVerletUnitJacobianProp := by
  intro h k u v
  dsimp only
  rw [sympForm_kick, sympForm_drift, sympForm_kick]

private theorem int_sq_nonneg (a : Int) : 0 ≤ a * a := by
  cases Int.le_total 0 a with
  | inl hge => exact Int.mul_nonneg hge hge
  | inr hle =>
    have hneg : 0 ≤ -a := by omega
    have heq : a * a = (-a) * (-a) := by rw [Int.neg_mul_neg]
    rw [heq]
    exact Int.mul_nonneg hneg hneg

theorem rayleigh_ritz_variational_bound : RayleighRitzVariationalBoundProp := by
  intro n lam c lamMin hMin
  rw [sumFin_mul_left]
  apply sumFin_le
  intro i hi
  have hDiff : 0 ≤ lam i - lamMin := by have := hMin i hi; omega
  have hSq : 0 ≤ c i * c i := int_sq_nonneg (c i)
  have hProd : 0 ≤ (lam i - lamMin) * (c i * c i) := Int.mul_nonneg hDiff hSq
  have hSub : (lam i - lamMin) * (c i * c i) = lam i * (c i * c i) - lamMin * (c i * c i) :=
    Int.sub_mul (lam i) lamMin (c i * c i)
  omega

private theorem laplacianEnergy_nonneg (x : Nat → Int) :
    ∀ edges : List (Nat × Nat × Int),
      (∀ e ∈ edges, 0 ≤ e.2.2) → 0 ≤ laplacianEnergy x edges
  | [], _ => Int.le_refl 0
  | (u, v, w) :: rest, h => by
    have hw : 0 ≤ w := h (u, v, w) (List.mem_cons_self ..)
    have hsq : 0 ≤ (x u - x v) * (x u - x v) := int_sq_nonneg (x u - x v)
    have hterm : 0 ≤ w * (x u - x v) * (x u - x v) := by
      rw [Int.mul_assoc]; exact Int.mul_nonneg hw hsq
    have hrest := laplacianEnergy_nonneg x rest (fun e he => h e (List.mem_cons_of_mem _ he))
    simp only [laplacianEnergy]
    omega

theorem coboundary_laplacian_conservation : CoboundaryLaplacianConservationProp := by
  intro x edges hNonneg
  refine ⟨laplacianEnergy_nonneg x edges hNonneg, ?_⟩
  induction edges with
  | nil => simp [laplacianEnergy]
  | cons hd tl ih =>
    rcases hd with ⟨u, v, w⟩
    have hw : 0 ≤ w := hNonneg (u, v, w) (List.mem_cons_self ..)
    have htl : ∀ e ∈ tl, 0 ≤ e.2.2 := fun e he => hNonneg e (List.mem_cons_of_mem _ he)
    have hrestNonneg : 0 ≤ laplacianEnergy x tl := laplacianEnergy_nonneg x tl htl
    have htermNonneg : 0 ≤ w * (x u - x v) * (x u - x v) := by
      rw [Int.mul_assoc]; exact Int.mul_nonneg hw (int_sq_nonneg (x u - x v))
    constructor
    · intro hZero
      simp only [laplacianEnergy] at hZero
      have hTermZero : w * (x u - x v) * (x u - x v) = 0 := by omega
      have hTailZero : laplacianEnergy x tl = 0 := by omega
      intro e he hPos
      rcases List.mem_cons.mp he with rfl | heTail
      · simp only [] at hPos ⊢
        have hProd : w * ((x u - x v) * (x u - x v)) = 0 := by
          rw [← Int.mul_assoc]; exact hTermZero
        rcases Int.mul_eq_zero.mp hProd with hw0 | hsq0
        · omega
        · rcases Int.mul_eq_zero.mp hsq0 with hdiff | hdiff <;> omega
      · exact (ih htl).mp hTailZero e heTail hPos
    · intro hAll
      have hTailZero : laplacianEnergy x tl = 0 :=
        (ih htl).mpr (fun e he hPos => hAll e (List.mem_cons_of_mem _ he) hPos)
      have hTermZero : w * (x u - x v) * (x u - x v) = 0 := by
        by_cases hwPos : 0 < w
        · have hEq : x u = x v := hAll (u, v, w) (List.mem_cons_self ..) hwPos
          rw [hEq]; simp
        · have hw0 : w = 0 := by omega
          rw [hw0]; simp
      simp only [laplacianEnergy]
      omega

/-! ## 9–12. `CAT-COMP-08`: Full-Product `oracle_invariant` 4th-Wall Fixed Point, Non-Vacuous Ring-0 Soundness & Active Wireheaded Countermodel -/

theorem reflective_tower_4th_wall_fixed_point : ReflectiveTower4thWallFixedPointProp := by
  intro W O Obj T Φ hsurj F_obj
  let diag : Obj → W := fun x => (T.reflect (F_obj (T.reify (Φ x x, T.o0)))).1
  obtain ⟨x0, hx0⟩ := hsurj diag
  refine ⟨(Φ x0 x0, T.o0), ?_, rfl⟩
  apply Prod.ext
  · exact congrArg (fun f => f x0) hx0
  · exact (T.oracle_invariant (F_obj (T.reify (Φ x0 x0, T.o0)))).symm

theorem loeb_ring0_anti_wireheading : LoebRing0AntiWireheadingProp := by
  refine ⟨?_, ?_, ?_⟩
  · intro W Cand Obj T ValidSpec hRing0 x c hAcc
    rw [T.oracle_invariant x] at hAcc
    exact hRing0 c hAcc
  · intro Stmt V s hProv
    exact V.sound s hProv
  · refine ⟨Bool, { Prov := fun b => b = true, SemTrue := fun b => b = true, sound := fun _ h => h }, true, false, rfl, rfl, ?_, ?_⟩
    · intro h; cases h
    · intro h; cases h

theorem henkin_self_praise_unsound_countermodel : HenkinSelfPraiseCountermodelProp := by
  refine ⟨Unit, Bool, Unit,
    (fun c => c),
    (fun _ => ()),
    (fun _ => ((), fun _ => true)),
    (fun _ => ()),
    ((), fun _ => true),
    false,
    rfl, rfl, rfl⟩

theorem content_addressed_envelope_unicity : ContentAddressedEnvelopeUnicityProp := by
  intro Payload Digest hash hInj p1 p2 id1 id2 h1 h2 hEq
  apply hInj
  rw [← h1, ← h2, hEq]

end AI4Math.CatCompression

-- Mandatory #print axioms audit block (checked cleanly across Lean 4.34.0, 4.36.0 & 4.29.0)
#print axioms AI4Math.CatCompression.arma_iir_rational_shift_equiv
#print axioms AI4Math.CatCompression.cyclic_group_dft_convolution
#print axioms AI4Math.CatCompression.kalman_lqr_riccati_duality
#print axioms AI4Math.CatCompression.semiring_dp_elimination
#print axioms AI4Math.CatCompression.detailed_balance_stationary
#print axioms AI4Math.CatCompression.symplectic_verlet_unit_jacobian
#print axioms AI4Math.CatCompression.rayleigh_ritz_variational_bound
#print axioms AI4Math.CatCompression.coboundary_laplacian_conservation
#print axioms AI4Math.CatCompression.reflective_tower_4th_wall_fixed_point
#print axioms AI4Math.CatCompression.loeb_ring0_anti_wireheading
#print axioms AI4Math.CatCompression.henkin_self_praise_unsound_countermodel
#print axioms AI4Math.CatCompression.content_addressed_envelope_unicity
