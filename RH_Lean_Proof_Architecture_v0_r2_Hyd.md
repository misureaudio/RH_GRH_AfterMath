Comparing the four attached Lean files directly against the essay resolves several of the questions from the first pass—and reveals **concrete mismatches** between the essay's prose explanations and what the Lean proofs actually do.

---

### 1. `Criterion.lean` vs. §3 ("The criterion" and "A primer on the criterion")

**What the Lean proof actually does:**
In `New.LFunction_ne_zero_of_primeRemainder_le`, the proof does **not** allow `n'(s)` to be nonzero and look for cancellation between `n(s)` and `n'(s)`. Instead, right at the start, it invokes `exists_entireL_quadTwist_ne_zero`:
```lean
obtain ⟨d, hd, h_twist⟩ : ∃ d : Primes, ((d : ℕ) : ZMod q₀) = d₀ ∧
    ∀ (χ : DirichletCharacter ℂ q₀) (s : ℂ),
      β ≤ re s → |im s| ≤ |ρ.im| → entireL (quadTwist χ d) s ≠ 0 :=
  exists_entireL_quadTwist_ne_zero |ρ.im| hβ ((ZMod.isUnit_iff_coprime d₀ q₀).2 hd₀_cop) h_class
```
For that chosen prime `d ≡ d₀ [MOD q₀]`, **every** twisted $L$-function `entireL (quadTwist χ d)` is nonzero on the entire rectangle `β ≤ re s`, `|im s| ≤ |ρ.im|`. Consequently:
- `h_twist_order` proves `analyticOrderNatAt (entireL (quadTwist χ d)) s = 0` throughout the rectangle.
- The residue `r s` of the transform simplifies directly to `n s / φ q₀ / (s * (1 - s))`—there is **no `n'(s)` term** in `r s` on that box.
- Because `n x ≥ 0`, `x * (1 - x) ≥ 0` on `(β, 1]`, and `n x = 0` for `x ≥ 1` (`entireL_ne_zero`), `h_nonneg` gets `(r x).re ≥ 0` on all real `x > β`, and `h_polar.landau` immediately forces `r ρ = 0` (hence `n ρ = 0`, ruling out both complex and real zeros of `L(s, ψ)` in `re s > β`).

**Where the essay diverges from the code:**
1. **The primer's real-zero explanation is inaccurate:** The essay states that *"a real zero of $L(s,\psi)$ with $\psi\chi_K = \psi'$ (the self-conjugate case...) contributes to $n$ and $n'$ with the same sign and cancels from the residue; a zero that does not cancel appears with a definite sign... and the frequency-alignment trick applies."*
   - Neither happens in `Criterion.lean`: $\psi\chi_K$ has conductor divisible by $d$ (with $\gcd(d,q_0)=1$), so it is never $\psi' \bmod q_0$; there is no frequency-alignment factor $(1 + \Re n^{-i\gamma})$ (since the upper bound `primeRemainder d q₀ x ≤ A * x^(β-1)` gives nonnegativity directly); and real zeros are not handled by `n - n'` cancellation—rather, `exists_entireL_quadTwist_ne_zero` eliminates **all** zeros of the twists on the rectangle so `n' = 0` there, and `r x ≥ 0` directly forbids real (and complex) zeros of `L(s, ψ)` in `re s > β`.
2. **Worked example slip (from the first review):** In §3's table prose, $81 = 3^4$ vanishes from the weight because $81$ is an even power of $3$ ($\chi_7(3^4) = (-1)^4 = +1$), not because $3$ splits in $\mathbb{Q}(\sqrt{-7})$ ($3$ is inert there since $\left(\frac{-7}{3}\right) = \left(\frac{2}{3}\right) = -1$).

---

### 2. `MainInequality.lean` vs. §2 and §12 ("The sandwich")

**What matches:**
- The scale constraints in `star_inequality`'s docstring (`(log b)^100 ≤ x`, `x^10⁶ ≤ x₁`, `x₁^10⁶ ≤ b`, `log log b ≥ 10¹² P.constantBound`), `errorUnit = f * a * log³ b`, `loss = f * a * log⁴ b`, `indexPerDim = 10 * log (1 + 2 * b^2) * errorUnit`, the `1`, `20`, `3` error table, and the final bound `D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5` all match the essay accurately.
- Notice that the schematic inequality in §2 (`mainAmount ≤ (V + 2 δ) / dim ≤ mainAmount - (n / dim) m rem`) comes verbatim from `MainInequality.lean`'s module docstring (where it is qualified by `"Up to errors"`).

**Where the essay diverges or needs tightening:**
1. **§2 vs. §12 inequality mismatch:** In §12, the prose writes:
   `mainAmount ≤ (V + 2δ)/dim` and `V/dim ≤ mainAmount - (n/dim) m rem`
   without showing the `3 * loss` and `loss` terms (`h_long` is `dim * (mainAmount - 3 * loss) ≤ V + 2 * δ`, and `V = n * (mainAmount - m * rem + loss)`). Without those explicit error terms, the two inequalities in §12 would imply `m * rem ≤ 2δ / n` rather than matching §2's display. Harmonizing §2 and §12 with `h_long` and `h_main` (`4 * loss + 2 * indexPerDim`, then doubled via `n ≥ dim / 2` to `f * a * log⁵ b`) will make both sections exact.
2. **Error unit vs. final bound:** §2 says *"forces $\mathrm{rem} \le 0$, up to errors of the standing unit $f\,a\,\log^3 b$."* More precisely, `star_inequality` proves `m * D.totalRemainder ≤ f * a * log⁵ b` (with `errorUnit = f * a * log³ b` and `loss = f * a * log⁴ b` entering the intermediate steps).

---

### 3. `Periods.lean` vs. §11 ("The Archimedean appendix")

This file completely explains the §5 vs. §11 contradiction flagged earlier:

**What the Lean file actually proves:**
- `Periods.lean` is about `j : S →* USign ε × USign η`, where `USign ε` is the **indefinite** unitary group `U(p, q)` (`ε` has `+1` on `X` and alternating signs `+, -, +, ...` on `Fin M`). Its docstring explicitly says: *"Near 1 a discrete series coefficient of U(p,q) is an explicit phase..."*
- As the essay rightly notes, `l.dsCoeff` is the discrete series coefficient defined via Flensted-Jensen's integral and normalized to `1` at the identity, and the proof establishes cone positivity `‖z‖ ≤ 2 re z + 12 exp(-100 T)` (and with decaying error) for `laplaceIntegrand`.
- The main theorem `IsLaplaceDatum.laplace_method` concludes integrability of `laplaceIntegrand` and bounds the **volume of the ball** `{‖(j s).1‖ ≤ β + 1 ∧ ‖(j s).2‖ ≤ β + 1}` by `β ^ (20 * (card n + card m)²) * ‖∫ θ‖`.

**Where §11 diverges from `Periods.lean`:**
1. **Group mismatch (`SL_2 × SL_2` and definite $G$):**
   - §11 claims that `Periods.lean` treats *"discrete series of $\mathrm{SL}_2(\mathbb{R})$-type groups — the archimedean components of the automorphic forms on the source side at the infinite places"*, and its primer names `(G, H) = (SL_2 × SL_2, diag)`. In fact, `Periods.lean` works directly on **indefinite unitary groups `U(ε) × U(η)` (`U(p, q)`)**, not `SL_2 × SL_2`.
   - More importantly, §11 says *"the source group $G$ is definite (compact quotient), but its local groups at the infinite places are not compact"*, which is contradictory: in `CharacterLiftNorm.lean`, the definite groups `stdSpace E Unit` and `stdSpace E n` have signs `1` (`homSigns 1 1`), so their archimedean factors are compact unitary groups. The indefinite `U(p, q)` groups in `Periods.lean` belong to `PositionGroup` (the stationary-position setup), not to a definite group having non-compact archimedean factors.
2. **Minor technical slips in §11:**
   - The essay says *"the integral is bounded by $\beta^C \|\int \theta\|$"*; `laplace_method` actually bounds the **measure (volume) of the large ball** `ν {‖g‖ ≤ β+1, ‖g'‖ ≤ β+1}` by `β^(20 (card n + card m)²) ‖∫ θ‖`.
   - The primer invokes `CutTailBound` and `SobolevBound` (which come from `Spanning/Moments.lean`); in `Periods.lean`, the decay comes from `HasLargeGap h` and `(2 / ‖g ⊕ g'‖) ^ c`.

---

### 4. `CharacterLiftNorm.lean` vs. §9.2 & §9.3

**What the Lean file actually proves:**
- `New.Data.CriticalPair.trivialLift` constructs the scaled character lift `φ` from `U(1)` to the definite `U(n)` (`card n = 2 * z`, `z ≥ 2`).
- `algPart` is defined as `‖trivialLift H ϑ‖ ^ 2 / ϑ.normQ ^ (card n - 1)`, and `integralAlgebraicPart` multiplies this by `chosenGroupOrder * denomBound ^ 2`.
- `LValueData.inner_trivialLift_self_eq_L` expresses `inner ℂ X.trivialLift X.trivialLift` as:
  $$C \cdot \left(\prod_i (q_i - 1)\right) \cdot \mathrm{hookNumber} \cdot \mathrm{card}(\mathrm{WeylIndex}) \cdot X.\mathrm{u1Char}^{-1}.L(X.\mathrm{places}, k) \cdot N(Q)^{\mathrm{card}\,n - 1},$$
  with `k = card n / 2 = z > 1` (`2z ≥ 4`), where `C = vol([U(n)]) * vol([U(1)]) / eulerProd placeSign k` (`eulerProd placeSign k` being $\zeta_F(2k)$ when $E/F$ is unramified at finite places).

**Where §9.2 & §9.3 diverge from the code:**
1. **False rationality claim for `L(z, ψ)`:**
   - §9.2 and §9.3's primer state that for `2z ≥ 4`, the Euler product $L(z, \psi) = \prod_p (1 - \psi(p)p^{-z})^{-1}$ is *"a concrete rational number, not a critical value requiring transcendence theory."*
   - That is mathematically false (e.g. $\zeta(2) = \pi^2/6$), and `CharacterLiftNorm.lean` does **not** claim it. What is rational/algebraic (up to `chosenGroupOrder * denomBound ^ 2`) is `algPart = ‖trivialLift‖^2 / N(Q)^(2z-1)` (because `trivialLift` is built from algebraic forms), whereas `L(k, u1Char⁻¹)` appears multiplied by the archimedean/volume factor `C`. In the region `k ≥ 2`, the Euler product gives absolute convergence and **nonvanishing** (`≠ 0`), not rationality of `L(k)` on its own.
2. **File path tag (`OneLift` vs. `Determinant`):**
   - §9.2 cites `OneLift/CharacterLiftNorm.lean` (`[OLHeckeValues]`), whereas the attached file imports `New.Determinant.Norms.AdjointThetaLift` and uses `New.Determinant` namespaces/docstrings (likely `New/Determinant/Norms/CharacterLiftNorm.lean`). Double-check its exact path in your checkout (`find src -name CharacterLiftNorm.lean`) so the essay's file paths and tags match the repository tree.

---

If you'd like to share `Statements.lean`, `Main.lean`, `New/Main.lean`, or `OneSidedBound.lean` next, I can check §§1–2 and §12 against those as well.