# Adjudication of the r6 (Hyd) Review of `v6.1`

*Measured 28 November 2026 against the local checkout `D:\Source\hermes-dir\riemann-hypothesis`
(working HEAD `8c828edad`, 27 Nov 2026). All file content quoted below was read with
`git show d54def9a0e:<path>` at the essay's pinned commit `d54def9a0e` (26 Nov 2026); where a
line count differs between the two commits both are given. This note adjudicates
`RH_Lean_Proof_Architecture_v6_1_r6_Hyd.md`; it does not modify it or `v6.1`.*

## Verdict in one paragraph

Both of the r6 review's two "substantive discrepancies" are **real and confirmed at the pinned
commit** — the §6 derivative-convention regression and the §4–§5 rank/tower misdescription. Its
three "clean" verifications (§3 `QuadraticTwist`, §11 `PositionGroup`, §3 `totalRemainder_eq`,
plus the `directionAmount` summation-range detail) are also confirmed. But the review's
"Consolidated Errata Checklist" is contaminated by stale carry-overs: **items 1, 5 and 6 describe
defects that do not exist in the on-disk `v6.1`** (they were flagged in r5 and fixed in `v6.1`),
its `PrimeSums.lean` line count (~246) is wrong at every commit we can measure, and its
description of the current §4 parameter table ("`r ~ log x`, `m ~ log x`") does not match the
table `v6.1` actually contains. Two further consequences of discrepancy B, which r6 did not state,
must ride along in the `v6.2` edit (§4 prose "step by which each lift raises the hermitian rank"
and the §5 compactness paragraph).

## Claim-by-claim, with evidence

| r6 claim | Verdict | Evidence (pinned commit unless noted) |
|---|---|---|
| **A.** `katz_divisibility_limit` proves a bound on `n!·[zⁿ]g` (the derivative `g⁽ⁿ⁾(0)`), not on `[yⁿ]g`; `v6.1` §6's `[yⁿ]` version is a regression against `v0` | **CONFIRMED** | `Sharpness/OneCurve.lean` L334–335: `lemma katz_divisibility_limit (n : ℕ) : ∃ f ∈ C.integralSeriesRing, ((p : ℝ) ^ (-gammaPrime d p)) ^ n ≤ ‖n ! * coeff n f‖`; docstring L332–333 "whose derivative `f⁽ⁿ⁾(0) = n! · coeff n f` has norm at least `p ^ (-n γ_p)`"; module header L10–11 `v(g⁽ⁿ⁾(0)) ≤ γ_p n`. `maxDerivNorm` (L162–165) is `sSup ‖n! · coeff n g‖` over `integralSeriesRing = 𝒪[[y]] ⊂ ℂ_[p]⟦X⟧`; `norm_deriv_le_one` (L206–215) proves `((n+1)!)·coeff (n+1) g = n!·coeff n (d⁄dX g)` — so `coeff` reads the ambient additive coordinate and the ring is stable under `d/dX`. The `1/(p−1)` of `γ_p` does come from `rpow_pow_le_norm_factorial_succ` (calc L320–327), as r6 says. `v0` L250 has `v(g^{(n)}(0)) ≤ γ_p n`; `v6.1` L230 has `v([yⁿ] g) ≤ γ_p n`. |
| **B.** Source rank is `k = r + 1 − m`, target rank `r`; chain ranks `n_j = k + j(t+1)` step `t+1 = 5r+1`; `posRank j = k + j − 1` plus signs of `W_j` (rank `r`), from `(r+1−m, m−1)` at `j=1` to definite `(r,0)` at `j=m` | **CONFIRMED** | `Data/AdmissibleData.lean` L113 "The rank `r` of the target … `spaceW`", L203 "The rank `k = r + 1 - m` of the source; the subtraction is exact by `r_add_one`", L206 "The number `t = 5 r`; consecutive ranks `n j` differ by `t + 1`", L228–229 `def n (j) := D.k + j * (D.t + 1)`, L232–234 `abbrev posRank (j) := D.k + j - 1`. `PrimeSums.lean` L64–65 "the source has rank `k = D.k = r + 1 - m` and the target has rank `r = D.r`", L290–291 `m ∈ [√x, 2√x]`, `r ∈ [x⁵, 3x⁵]`. Endpoints: `Objects/LiftChains.lean` L37 "The rank 𝗇_j = k + j(t + 1) of X_j", L47–48 "Each kernel lifts forms on `Gf E (n j)` to forms on `Gf E (n (j + 1))`"; `Seesaw/SeesawIdentity.lean` header "On the definite space `Y_m` … `D.poincareAt`: the Poincaré map `𝒫` from forms on `X_0` to forms on `Y_0`", `liftY ϑ j` from `Y_j` to `Y_(j+1)`. `mainAmount = D.m * D.k * D.directionAmount` (`PrimeSums` L66) matches the essay's "m k times". |
| §3 matches `QuadraticTwist.lean`; mechanism as r6 describes (tail cut `u ≥ 1/T`, square/non-square `(n m)°` split, Hadamard three-lines, `J > T^{2δ}`, `O(X^{1−δ/2})` bad primes, no large sieve) | **CONFIRMED** | `Lib/Analytic/QuadraticTwist.lean` header L14 "Pólya–Vinogradov inequality, because theta series keep all sums short"; L17 `thetaTailIntegral` on `u ≥ 1/T` (def L65, `Ioi T⁻¹` at L79); L22–24 "`Γ_j L 𝓜 − Γ_j²` is `≪ T^(4δ)` on `re s = 1/2` and `≪ 1/T` on `re s = 2` … three-lines theorem" (`open HadamardThreeLines` L61; `three_lines_bound_of_LFunction_eq_zero` L210); `eventually_rpow_lt_thetaTailIntegral` L278 (`T^{2δ} < J`); `sum_sq_thetaSeries_jacobiSym_le` L539–542 (`≤ C·(T²·u^{−2δ})`), comment L543 "expand the square into a sum over pairs `(n, m)` with the inner sum `∑_v (−v / (n m)°)`", header L26–27 "pairs with `(n n')°` a square trivially and the others by Pólya–Vinogradov"; L536 "It replaces Heath-Brown's quadratic large sieve … the effective length `1/u` of the sums is at most `T`"; `zero_density_quadTwist` L12, L734–738 `O(X^{1−δ/2})`. (Notation: the file's header writes `(n n')°`, its code comment `(n m)°`; r6's `(nm)°` conflates the two harmlessly.) |
| §11 matches `PositionGroup.lean`, incl. `IsSteep.exists_volume_le_mul_norm_integral_dsCoeff` as the `d = 0` / single-column `v₁` / stabilizer case, and `IsStationary.period_lower_bound_of_surjective` | **CONFIRMED** | `Appendix/DiscreteSeries/PositionGroup.lean` header L15, L17–18 ("the period in a stationary position with one vector `v₁`, where `R` is the stabilizer of `v₁` in `U(ε ⊕ 1)`"); L430 `theorem IsStationary.period_lower_bound_of_surjective`; L588 "a position … with `d = 0`: `v` has a single column `v₁`". |
| `totalRemainder_eq` matches §3's displayed identity verbatim | **CONFIRMED** | `PrimeSums.lean` L179–184: `D.totalRemainder = D.a * (#D.bPlaces * (primeRemainder P.d P.q₀ D.x − primeRemainder P.d P.q₀ D.x₁) + #D.aPlaces * primeRemainder P.d 1 D.x₁)`. |
| `directionAmount` sums over **all** `σ : D.Φ`; `totalRemainder` over `D.aPlaces` | **CONFIRMED** | `PrimeSums.lean` L269 "summed over all `f`" (and L282 `∑ τ : D.Φ`); L77 `totalRemainder := ∑ τ ∈ D.aPlaces, …`. `v6.1` §3 leaves `Σ_τ` unqualified — the clarification is warranted. |
| "`PrimeSums.lean` in this attachment is ~246 lines rather than 305" | **REFUTED** | 305 lines at `d54def9a0e` (the essay's number, exact); 307 at HEAD `8c828edad`. The number 246 is not reproducible at either commit. **Keep "305" in `v6.2`.** |
| Checklist 1: fix `\\chi` / `\\,q` in §2 | **STALE** | Raw-substring scan of on-disk `v6.1`: zero literal double-backslash tokens (`\\chi`, `\\,q`, `\\log`, `\\vartheta`, `\\Lambda`, `\\frac` all 0 hits). Flagged by r5 (its item 2), applied in `v6.1`. |
| Checklist 5: missing verb "while the comparison operator …"; bare `|WeylIndex|` | **STALE** | Neither string exists in on-disk `v6.1` ("while the comparison": 0 hits); L283 already reads `|\mathrm{WeylIndex}|` and the sentence carries its verb ("is defined in `ComparisonOperator/GluingMaps`"). r5 items 3–4, applied. |
| Checklist 6: drop "the essay's earlier draft note…" (§10); update `[Kat82]` venue per ThetaJets v1 | **STALE** | "earlier draft"/"draft note": 0 hits in `v6.1` (r5 item flagged, applied). `[Kat82]` (L391) already reads *J. Fac. Sci. Univ. Tokyo Sect. IA Math.* **28** (1981), 667–678 (1982), identical to the RESOLVED venue in `RH_Lean_ThetaJets_and_IntegerDerivatives_2026-11_v1.md` L180–184. |
| Checklist 2 (fix §4 table + §5 ranks) | **SUBSTANCE RIGHT; CURRENT-STATE DESCRIPTION WRONG** | The fixes to §5 are needed (L177–184: "hermitian dimension `r + t`", "dimension `6r`", "ranks stepping `r + j t`", "five extra dimensions per step"). But r6's claim that the §4 table "lists `r ~ log x`, `m ~ log x`" is false of on-disk `v6.1`: the table already gives `r ∈ [x⁵, 3x⁵]` power of 3 (file: `exists_r_eq_three_pow`, `AdmissibleData` L124) and `m ∈ [x^{1/2}, 2x^{1/2}]` power of 2 (L117). What must change is the `t` row's "spent in" cell ("source rank `r+t`") and step value, plus a new `k` row — not the ranges. |
| Checklist 3 | **HALF RIGHT** | The `directionAmount` clarification: yes (above). The line-count hint: no (305 stands). |
| Checklist 4 | **RIGHT** | This is discrepancy A. |

## Consequences of B that r6 did not state (must ride in the same v6.2 pass)

1. **§4 prose, "Levels and ranks"** (L135): "the step `t = 5r` by which each lift raises the
   hermitian rank (§5)" — what rises is the **auxiliary** rank `n_j` (by `t+1` per step); the
   `W_j`/`Y_j` tower keeps rank `r` throughout and only its **signature** moves (one plus sign per
   step, `posRank j = k + j − 1`).
2. **§5 compactness paragraph.** With `k = r+1−m` the sentence "source … hermitian dimension
   `r + t` … chosen anisotropic at the infinite places so that its adelic quotient is *compact*"
   cannot survive as written. Per `SeesawIdentity.lean` the definite endpoint is `Y_m` (target of
   `𝒫`-then-chain, rank `r`), the source side is `X_0` of rank `n_0 = k`, and the intermediate
   `W_j = (k+j−1,\; r−k−j+1)` are indefinite for `j < m` (`W_1 = (r+1−m, m−1)`). The essay's §11
   sentence "§9.2's lift lands in `stdSpace` with all signs `1`" is already consistent with this
   picture (`stdSpace : Space E n 1`, `Lib/Adelic/Unitary/Defs.lean` L553); §5 should be rewritten
   to match, keeping the compactness argument attached to the definite side of each stage.
3. **Hyd's §6 mechanism gloss** "`norm_coeff_formalParam_of_eq_primeNorm_pow` gives
   `v([z^{n+1}] formalParam) = −n ρ_p`" — the file gives the inequality direction (`norm ≥ p^{nρ_p}`
   feeding the calc); fine as prose, but `v6.2` should phrase the mechanism as a bound, not an
   equality.

## Ready-to-apply v6.2 errata (what survives adjudication)

1. **§6.** Restore `v(g^{(n)}(0)) ≤ γ_p n` with `g^{(n)}(0) = n!\,[z^n]g` in the ambient additive
   coordinate (`f ∈ 𝒪[[y]] ⊂ ℂ_p[[z]]`, ring stable under `d/dz`); the file's own two-sided frame is
   `0 ≤ v(f^{(n)}(0)) ≤ γ_p n` (`norm_deriv_le_one` gives the floor, `katz_divisibility_limit`
   attains the ceiling). Revise the Hasse–Schmidt primer to say the derivative (not the raw
   coefficient) is the quantity the lemma bounds; drop the "divided-power bounds on `c_n`" phrasing.
2. **§5 + §4 table + §4 prose.** Source rank `k = r + 1 − m` (chain stage 0, `n_0 = k`); chain
   ranks `n_j = k + j(t+1)`, `t = 5r`, step `t+1 = 5r + 1`; `W_j` rank `r` with `posRank j = k+j−1`
   plus signs, `(r+1−m, m−1)` at `j=1` → definite `(r,0)` at `j=m`; target `H` = definite rank `r`
   at `Y_m`; delete "dimension `6r`" and "ranks stepping `r + jt`"; fix the `t` row and add a `k`
   row to the table; fix the §4 prose per Consequence 1.
3. **§3.** Add "(summed over all `f` places)" to the direction-amount display; keep "305 lines".
4. **No-ops.** Checklist items 1, 5, 6 — verified already applied in `v6.1`; a v6.2 that "fixes"
   them would be editing nothing (or worse, re-introducing r5's text).

## v6.2 revision record (applied 28 Nov 2026)

`RH_Lean_Proof_Architecture_v6_2.md` created as a copy of `v6_1.md` (untouched) with exactly the
adjudicated edits — 9 patches, 29 changed lines (404 → 407):

| # | Location | Edit |
|---|---|---|
| 1 | §2, jaw two | "large definite unitary group … smaller one" → source rank $k = r + 1 - m$, target rank $r$, auxiliary ranks to $n_m = r + 1 + 5mr$ |
| 2 | §3, dictionary | direction amount qualified "summed over all $f$ places" |
| 3 | §4, Levels and ranks | "step $t = 5r$ by which each lift raises the hermitian rank" → auxiliary ranks $n_j = k + j(t+1)$ grow by $t+1$; $W_j$ keep rank $r$, signature moves |
| 4 | §4, parameter table | new $k$ row; $t$ row re-scoped to chain step $t+1$ |
| 5 | §5, The two groups | source rank $k = r + 1 - m$ (was "$r+t$, i.e. $6r$"); added chain display $n_j = k + j(t+1)$, `posRank` signature path $(r+1-m, m-1) \to (r,0)$, definite endpoint $Y_m$ |
| 6 | §5, lift tower | "ranks stepping $r + jt$" → "through the chain ranks $n_j = k + j(t+1)$"; "five extra dimensions per step" → rank slack $t = 5r$ |
| 7 | §6, sharpness | $v([y^n]g) \le \gamma_p n$ → $v(g^{(n)}(0)) = v(n!\,[z^n]g) \le \gamma_p n$, with the $n!$-load-bearing sentence and the two named source lemmas |
| 8 | §6, primer | Hasse–Schmidt paragraph rewritten as "Derivative valuations": $\mathcal{O}[[y]] \subset \mathbb{C}_p[[z]]$, `norm_deriv_le_one` floor, `maxDerivNorm` submultiplicativity, Fekete along $n = q_p^j$ |
| 9 | §6, Katz primer | "$v(c_n)$" → "$v(g^{(n)}(0))$" |

Post-edit verification: zero hits for the retired strings (`dimension $6r$`, `r + j\,t`,
`[y^n]\,g`, "five extra", "raises the hermitian", `v(c_n)`, "246"); no literal double-backslash
tokens introduced (items 1/5/6 of the r6 checklist confirmed no-ops). Two corroborations found
while patching: `LabelsAndIndexTypes.lean` L36 confirms labels are degree $r$ (essay unchanged),
and `AdmissibleData.lean` L138 instantiates `IsSparse` at $L = (r+1-m)(5r) = k\,t$ — so the
essay's pre-existing "primes $\ell \le kt$" in §4 was already written with $k$ = source rank,
independent support for the r6-B correction.

## Note on the review's provenance

The r6 note inspected *attached* copies of the five files; its `PrimeSums.lean` line count (~246)
matches neither the pinned commit (305) nor HEAD (307), and its §4-table description matches no
`v6.1` on disk — consistent with some of its reading having been done against `v6`-era text or
trimmed attachments. Its two substantive findings, by contrast, check out exactly against the
pinned commit, and its "clean" verdicts were independently reproduced here. Calibration: trust
r6's discrepancies, distrust its checklist arithmetic.
