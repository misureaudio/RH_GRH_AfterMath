Everything in `Main.lean`, `Statements.lean`, and `New/Main.lean` matches your §1–§2 contract description down to the theorem names, exact wording, line counts (`20`, `26`, and `44` lines), `Mathlib`-only import in `Statements.lean`, and the `s ≠ 1` / `(χ ≠ 1 ∨ s ≠ 1)` Mathlib convention.

However, comparing §2 and §12 against `OneSidedBound.lean` turns up **two concrete mismatches** in how the final step actually works:

---

### 1. `New.grh` does not consume primitive data (§2)

In §2 ("The contract, verbatim"), the essay states:
> *"GRH is stated for all characters including imprimitive ones — the reduction to primitive characters is done inside the proof (`New.grh` consumes primitive data; `LFunction_eq_zero_re_of_isPrimitive` is derived, not assumed)..."*

In `OneSidedBound.lean`, `New.grh` has type `DirichletLNonvanishingRightOfHalf` and does **not** reduce to primitive characters:
```lean
theorem grh : DirichletLNonvanishingRightOfHalf := by
  intro q _ χ ρ hρ h_pole
  ...
  have h_induced : (χ.changeLevel (dvd_mul_left q 18480)).LFunction ρ ≠ 0 :=
    LFunction_ne_zero_of_primeRemainder_le ...
  rw [LFunction_changeLevel _ χ h_pole] at h_induced
  exact left_ne_zero_of_mul h_induced
```
Rather than reducing `χ` to a primitive character, `New.grh` takes an **arbitrary** `χ` modulo `q`, induces it *up* to `q₀ = 18480 * q` (`χ.changeLevel`), applies `LFunction_ne_zero_of_primeRemainder_le` at modulus `18480 * q`, and cancels the finitely many added Euler factors via `LFunction_changeLevel`. (It is still completely true that `LFunction_eq_zero_re_of_isPrimitive` is derived as a corollary of `LFunction_eq_zero_re` in `Main.lean`.)

---

### 2. How the continuous bound `(128 φ(q₀) + 32) y^(-1/2 + ε)` is actually derived (§12)

In §12 ("From `rem ≤ 0` to the one-sided bound"), the essay describes:
> *"to promote this to all large $x$ the file invokes the prime number theorem ... at a much larger cutoff $x_1$: the monotone-smoothed structure of $R_q$ (the weight $(1/n - 1/x)_+$ is monotone in $x$) lets the bound at the rig scales propagate to the continuous range between them, at the cost of $\varepsilon$ in the exponent [OneSided]."*

`OneSidedBound.lean` actually proves the bound differently—and the real proof cleanly explains where the exact constants come from:

1. **Data exist at every large integer `x`, not just sparse rig scales:** `eventually_exists_data_scales` produces admissible `D` with `D.x = x` for **all** sufficiently large `x : ℕ` (`∀ᶠ x : ℕ in atTop`), yielding at integers (`eventually_primeRemainder_natCast_le`):
   $$R_{q_0}(x) \le \bigl(64\,\varphi(q_0) + 3\bigr)\, x^{-1/2 + 6\varepsilon},$$
   where:
   - `64` comes from `(D.logB)^6 ≤ (2 x^ε)^6 = 64 x^(6ε)` divided by `D.m ≥ x^(1/2)`,
   - `3` comes from `|R_{q_0}(x₁)| + D.logB * |R_1(x₁)| ≤ x^(-2) + 2 x^ε * x^(-2) ≤ 3 x^(-1/2 + 6ε)` (via the PNT bound `eventually_abs_primeRemainder_le` applied at `x₁`, where `log x₁ ≥ x^(ε/12)`), and
   - the `ε` in the exponent comes from `D.logB ≤ 2 x^ε` (with `δ` chosen so `6δ ≤ ε`), not from interpolating across gaps.
2. **Real `y` comes from flooring `⌊y⌋₊` and a Lipschitz/difference bound, not monotonicity of `(1/n - 1/x)_+`:**
   Note that $R_q(y)$ subtracts $\log y / \varphi(q)$, so $R_q(y)$ is not monotone in $y$. Instead, `eventually_primeRemainder_le_mul_rpow` bridges `⌊y⌋₊` to `y` using:
   - `primeRemainder_sub_primeRemainder_floor_le`: $R_q(y) - R_q(\lfloor y \rfloor) \le 26 / y$ (derived from `abs_primeRemainder_sub_le`), and
   - `natFloor_rpow_le_two_mul_rpow`: $\lfloor y \rfloor^t \le 2 y^t$ for $y \ge 2$, $-1 \le t \le 0$.

   Combining them gives the exact constant:
   $$2\bigl(64\,\varphi(q_0) + 3\bigr) + 26 = 128\,\varphi(q_0) + 32.$$

---

### Quick Checklist of All Corrections to Apply to `RH_Lean_Proof_Architecture_v0.md`

Across all eight `.lean` files inspected so far, here is the complete list of edits that will bring the essay into strict alignment with the Lean code (plus the internal math fixes):

1. **§2 ("The contract, verbatim"):** Replace *"`New.grh` consumes primitive data"* with *"`New.grh` handles arbitrary characters directly by inducing them up to `18480 * q` (`changeLevel`)."*
2. **§2 & §12 ("The sandwich"):** Match `MainInequality.lean`'s exact inequalities (`dim * (mainAmount - 3 * loss) ≤ V + 2 * δ` and `V = n * (mainAmount - m * rem + loss)`, giving `m * rem ≤ f * a * log⁵ b` via `loss = f a log⁴ b` and `errorUnit = f a log³ b`).
3. **§3 ("The criterion" & primer):**
   - Replace the `n - n'` cancellation / $\psi\chi_K = \psi'$ / frequency-alignment story with what `Criterion.lean` actually does: `exists_entireL_quadTwist_ne_zero` chooses `d ≡ d₀ [MOD q₀]` so that **all** twists `entireL (quadTwist χ d)` are nonzero on `{β ≤ re s, |im s| ≤ |ρ.im|}`, making `n'(s) = 0` on that box and `r s = n(s) / (φ(q₀) s (1 - s))` directly `≥ 0` on `(β, ∞)`.
   - Fix the worked example ($n = 81$): `81 = 3^4` vanishes from $\lambda$ because $81$ is an **even power** of $3$ ($\chi_7(3^4) = (-1)^4 = +1$), not because $3$ splits in $\mathbb{Q}(\sqrt{-7})$ ($3$ is inert there).
4. **§9.2 & §9.3 (`CharacterLiftNorm.lean`):**
   - Clarify that `L(k, u1Char⁻¹)` at `k = z ≥ 2` is nonzero by absolute convergence of its Euler product, **not** rational on its own; it is `algPart = ‖trivialLift‖² / N(Q)^(2z-1)` (and `integralAlgebraicPart`) that is algebraic/rational, with the quotient-volume/$\zeta_F(2k)$ factor `C` accounting for the difference.
   - Verify the file's directory path (`New/Determinant/Norms/CharacterLiftNorm.lean` vs. `OneLift/CharacterLiftNorm.lean`).
5. **§11 (`Periods.lean`):**
   - Change `SL_2(ℝ)` / `(SL_2 × SL_2, diag)` to indefinite unitary groups `U(p, q)` (`USign ε × USign η`).
   - Remove the contradictory claim that the definite source group $G$ has non-compact local groups at $\infty$; `Periods.lean` is about indefinite `USign ε × USign η` (used via `PositionGroup`), whereas the definite groups in `CharacterLiftNorm.lean` (`stdSpace E Unit`, `stdSpace E n`) are compact at $\infty$.
   - State that `laplace_method` bounds the **volume of the ball** `{‖g‖ ≤ β+1, ‖g'‖ ≤ β+1}` by `β^(20 (card n + card m)²) ‖∫ θ‖`, and remove references to `CutTailBound`/`SobolevBound` from §11's primer (those belong to `Spanning/Moments.lean`).
6. **§12 (`OneSidedBound.lean`):** Replace the "rig-scale monotonicity" explanation with the actual integer-to-real step: admissible data exist for **every** large integer `x`, and `primeRemainder_sub_primeRemainder_floor_le` (`≤ 26/y`) plus `⌊y⌋^t ≤ 2 y^t` produce `128 φ(q₀) + 32 = 2(64 φ(q₀) + 3) + 26`.

If you want any other files checked (for example, `New/Reduction/PrimeSums.lean`, `New/Reduction/Data/AdmissibleData.lean`, or `New/Derivatives/Sharpness/OneCurve.lean`), feel free to share them in the same way.