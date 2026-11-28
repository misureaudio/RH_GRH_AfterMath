# r4 Verification Campaign — Findings Log (sequential)
Pin: d54def9a0e. Rule: ADOPT requires proof-body citation (file:line of `by`/term proof). Register split: docstring-level = "the file documents…"; body-level = assertive.

## Phase 0 — ground truth (DONE 2026-11-27, transcribed from sweep)

Reviewer-path audit: 16/24 OK; 8 MISS with corrected locations:
- New/Derivatives/FormalGroup/Frobenius.lean → `New/Derivatives/FormalGroup/FrobeniusCongruence.lean`
- New/UpperBound/LocalDivisibility.lean → `New/UpperBound/Divisibility/LocalDivisibility.lean`
- New/UpperBound/SeesawIdentity.lean → `New/UpperBound/Seesaw/SeesawIdentity.lean`
- New/UpperBound/ElementaryDivisorTheorem.lean → `New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean` (+FrobeniusFactors, TwistingData)
- New/Spanning/SpanningTheorem.lean → `New/Spanning/SecondMoment/SpanningTheorem.lean`
- New/Spanning/Moments.lean → `New/Spanning/Unfolding/Moments.lean` (+MomentBounds)
- New/Spanning/GlobalSieve.lean → `New/Spanning/MainTerm/GlobalSieve.lean`
- New/Congruences/FirstOrder.lean → dir `New/Congruences/FirstOrder/` (incl. DenominatorBound.lean)
- New/Congruences/TwistingTheorem.lean → `New/Congruences/Selmer/TwistingTheorem.lean`
(That's 9 corrected rows; reviewer item counted FirstOrder+Twisting once each.)

Identifier homes: `def primeSum`, `def jetSize`, `IsSparse` → Data/AdmissibleData.lean; `def mainAmount`, `totalRemainder_eq` → Reduction/PrimeSums.lean; `towerDeg` NOT in Data (Derivatives/Field/*, Congruences/LocalLoss/Basic.lean); `vacuumScale` → Sharpness/BoundAttained + Vacuum/* + AuxiliaryForms/LastPath; `katz_divisibility_limit` → Sharpness/{LeastValuation,OneCurve}; `indexLe_normalizedPoincare` → MainInequality + ShortAndEnough; `integral_forms_long` → Determinant/Twist/LongForms + MainInequality; `isSpread_of_second_moment` → SecondMoment/{FewTranslates,SpanningTheorem}; `bad_types_rare` → SecondMoment/SpanningTheorem; `CutTailBound` → Spanning/Bessel/{Basic,FillingData,Orthonormality}; `SobolevBound` → Bessel/OpenCellBound; `DenominatorLe` → FirstOrder/DenominatorBound + FitTwistsExist + OneLift/{HeckeValues/CentralAction,TestedForms}.

**§11 consumer trace (file level, done):** Appendix.DiscreteSeries consumed outside Appendix by exactly:
1. `src/New/Determinant/AuxiliaryForms/DeepLevelPoincarePeriod.lean`
2. `src/New/Determinant/AuxiliaryForms/DeepLevelVanishing.lean`
3. `src/New/Spanning/Bessel/LargeFunction.lean`
`laplace_method` appears only inside Appendix (Periods.lean, PositionGroup.lean).

## Phase 1 — §11 U(p,q) consumer trace (DONE 2026-11-27)

Body-level reads: `PositionGroup.lean` header (9–32), `positionGroup` def (97), `period_lower_bound_of_surjective` (430–451), `exists_volume_le_mul_norm_integral_dsCoeff` (682–696, proof begins 697: stationary position of U(ε) in U(ε⊕1), w=(i₀,v), y=w⁻¹).

**VERDICT v5 §11 core: CONFIRMED at body level.** R = flag-lowering stabilizer {g ∈ U(ε) : (g−1)A≤j ⊆ A≤j−1} (def line 95–98 verbatim); bound transfer along S →* U(ε)×U(η) proper+onto ✓; floor ν{‖j₁‖,‖j₂‖ ≤ β+1} ≤ β^(20(card n+card m)²)·‖∫ laplaceIntegrand‖ ✓ (line 449–451); thresholds β ≥ 10¹² (440), h ≥ 10³⁰((card n+card m)²·log β)³ (441), card n+card m+L ≤ β (440) — matches essay's "β dominating dimensions and parameters". Second output (essay didn't mention, fine): dsCoeff pairing over U(ε) with conjugated U(ε⊕1) coefficient, ∃y ‖y‖²≤β, vol ball ≤ β^(20(2n+1)²)·|∫| (691–696) — this is the exact object DeepLevelVanishing needs.

**F1 (ADOPT, §11):** essay's consumer list wrong in both directions. Verified: `ThetaKernelEstimates` does NOT import the Appendix (its imports = `Lib.DiscreteSeries.Holomorphic.{ModelFunction,PeaksAwayFromCusp}` + ExchangeData — different archimedean component, holomorphic discrete series in Lib); the third true consumer is `Spanning/Bessel/LargeFunction.lean` (line 4: `public import New.Appendix.DiscreteSeries.PositionGroup`). Full verified consumer set outside Appendix = {DeepLevelPoincarePeriod (imports SteepParameters), DeepLevelVanishing (imports PositionGroup), Bessel/LargeFunction (imports PositionGroup)}. Replacement sentence drafted (keep in log for fix_v6):
"The output is a *period floor*: exactly three files outside the appendix consume it — `Determinant/AuxiliaryForms/DeepLevelPoincarePeriod` and `DeepLevelVanishing` (§9's auxiliary deep-level forms, where the halving argument needs a lower bound for the pairing of two discrete-series coefficients) and `Spanning/Bessel/LargeFunction` (§8's Bessel average, a discrete-series period large at a point of bounded size) — and §12's error unit can spend a floor but not an existence statement. The theta-kernel estimates of §9.3 draw on a different archimedean ingredient: they import the holomorphic discrete-series library in `src/Lib`, not this appendix."

**F2 (ADOPT candidate, §8 — finalize in Phase 7):** v5 §8 says "`Spanning/Moments.lean` introduces `LargeFunction` (a smooth compactly supported function on the unipotent radical with Sobolev-controlled tail, `CutTailBound`, `SobolevBound`)". Verified: `Unfolding/Moments.lean` contains NO `LargeFunction` (it is the second-moment file: `P_s = P* ρ(s) P`, Hilbert–Schmidt, `HasAmplitudeBlocks`, `besselTranslate`); `LargeFunction.lean` (Bessel/) is about the *Bessel average of discrete-series coefficients* (`besselAverage`: integrable, `isBesselFunction_besselAverage`, `convolve_besselAverage`, `besselBallVolume_le_of_period`); `CutTailBound`/`SobolevBound` live in `Bessel/{Basic,CutTailBound,SobolevBound,OpenCellBound}.lean`. Phase 7 must read Bessel/Basic + FillingData to identify the actual compactly-supported test function (if any) before rewriting.

**F3 (no change):** §5-vs-§11 resolution stands and is now consumer-grounded: definite source group (§5, stdSpace homSigns all 1) untouched by Appendix; U(p,q) enters as archimedean ambient of the lift tower's auxiliary forms — steep parameters verified downstream at every infinite place (`Data.exists_isSteep`, DeepLevelPoincarePeriod docstring: lowest K-type vanishes on + block, alternates in [−3B,−B], B = D.liftWeight 0 τ). Reviewer's "contradiction" is resolved as of v3; F1 makes the seam explicit.

## Phase 2 — §3 twist nonvanishing (DONE 2026-11-27)

Body-level read: `Lib/Analytic/QuadraticTwist.lean` header (whole 5-step scheme + literature note) + `exists_entireL_quadTwist_ne_zero` proof body 786–834. Statement-level: `New/Reduction/Zeros/PrimeError.lean:425` `isPolar_primeRemainder`.

**CONFIRMED at body level:** class = invertible a mod N all of whose primes ≡ 7 mod 8, coprime to N (795); proof = wlog β<1, β = 1/2+9δ (803), by_contra all primes bad ⇒ count =O(X^{1−δ/2}) via `zero_density_quadTwist` (815–823) ⇒ `LSeriesSummable f (1−δ/4)` (824) ⇒ contradicts Dirichlet divergence of Σ log p/p over the class (docstring 791: "the prime number theorem for progressions is not needed"). Essay §3's "weak zero-density bound … played against the divergence of Σ log p/p" = verbatim mechanism ✓. `isPolar_primeRemainder`: for d ≡ 7 mod 8 prime to q, transform of v ↦ R_q(e^v) has at most simple poles re s > 0, none at 1, residue (n(s) − n′(s))/(φ(q)s(1−s)) ✓ matches §3; entireL = L·(s−1) if principal; quadTwist ψ d = ψχ_K ✓.

**F4 (ADOPT, enhancement):** file header states the density estimate needs ONLY the Pólya–Vinogradov inequality ("Such a count also follows from the large sieve … the proof here needs only the Pólya–Vinogradov inequality, because theta series keep all sums short") — one sentence to add to §3 (Siegel paragraph or primer), feeds the explicit/elementary motif. Scheme: zeros in box ⇒ J(χ,T) > T^{2δ} (three-lines, `three_lines_bound_of_LFunction_eq_zero` l.210); mean square of Jacobi-symbol theta series ≪ T^{2+δ} (Pólya–Vinogradov); reciprocity (n/d)=(−d/n°) closes with T²=NX.

**F5 (ADOPT):** [Jut75]/[HB95] † can DROP — independently verified online: Jutila, Acta Arith. 27 (1975), 191–198, DOI 10.4064/aa-27-1-191-198 (impan.pl); Heath-Brown, Acta Arith. 72 (1995) no. 3, 235–275, DOI 10.4064/aa-72-3-235-275 (EUDML/DOI). Add pages to entries; footnote legend: only [Kat82] remains venue-unverified.

## Phase 3 — dictionary defs (DONE 2026-11-27)

Def-level reads: `Data/AdmissibleData.lean` 248–268 (`primeSum`, `errorUnit`, `jetSize`, `directionAmount`), `Reduction/PrimeSums.lean` 63–89 (`mainAmount`, `mainPrimeSum`, `totalRemainder`, `card_aPlaces`, `f_eq_card_aPlaces_mul`), `totalRemainder_eq` 181–188.

**CONFIRMED:** primeSum y σ = Σ_{ν≤a} Λ_K(ν)(y/ν − κ(−νσ))₊ ✓; jetSize = log j! + j log(M/Ω), Ω = exp(γ−Re L′/L(1,χ_K))·2π/rd_E ✓; directionAmount = Σ_σ(jetSize κ σ − primeSum κ σ σ) ✓; mainAmount = m·k·directionAmount ✓ ("m k times it" ✓, k = r+1−m source rank); mainPrimeSum = a(log a − mean log κ + Re logDerivMean) = a(log(a/κ̄)+c₁) ✓; totalRemainder = Σ_{τ∈Φ_a}(primeSum a τ − mainPrimeSum) ✓; errorUnit = f·a·log³b (AdmissibleData:259) ✓. All four bookkeeping names (`primeSum_le`, `jetSize_mem_Icc`, `directionAmount_mem_Icc`, `le_mainAmount`) exist in PrimeSums.lean ✓.

**F6 (ADOPT, correction):** essay line 100 "This is the hinge of the whole proof, and it is 185 lines." → PrimeSums.lean = **305 lines** (wc -l, 2026-11-27). Correct 185→305.

**F7 (ADOPT, enhancement):** give the exact identity — `totalRemainder_eq`: rem = a·(#Φ_b·(R_{q₀}(x) − R_{q₀}(x₁)) + #Φ_a·R₁(x₁)) (PrimeSums:181–185, proof is 4 lines of rewriting — body-level). One display in §3 dictionary paragraph.

## Phase 4 — §4 rig parameters & N₋ (DONE 2026-11-27)

**CONFIRMED (body-level):** N₋ = κ̄ᵐ(M·rd_E/2π)^{m−1}·b^{−15/2} verbatim in `logLevelMin_mem_Icc` docstring (AdmissibleData 335–341); bounds m·log b ≤ log N₋ ≤ 24m·log b proved (344–366) under L ≥ 7, m ≥ 2, κ∈[1,b], M∈[b²⁰,b²²], q₁d ≤ b; rd_E ≤ q₁d via conductor-in-different (288–300). towerDeg s = 3·ℓ₀·2^s, ℓ₀ = least power of 3 above 27s (= 3^{⌊log₃ s⌋+4}) ✓ (AdmissibleData 36–37, Existence:22). q₂ = (q₀d)^{s+6} ✓ (FieldsAndPlaces:178). IsSparse def AdmissibleData:62 ✓. Weights: `cast_weight` (Magnitudes:115) — weight σ = a/x on b-places, a/x₁ else ✓; a = x·b ✓ (cast_a:90).

**F8 (ADOPT, enhancement):** Data structure axioms (AdmissibleData 112–128) + `Sizes.lean` lemmas give the rig's rigid arithmetic, absent from essay §4: **m = 2^{e+1} a power of two with towerExp = 22(e+1)**, i.e. `m_pow_eq_two_pow_towerExp: m²² = 2^towerExp` (Sizes:73); **m ∈ [x^{1/2}, 2x^{1/2}]** (m_mem, consistent with OneSidedBound's use D.m ≥ x^{1/2}); **r ∈ [x⁵, 3x⁵]** (r_mem); towerExp ≤ 32 logX; **f ∈ [m²², q₁]** and Even f (Sizes:90,100); q₂ ≤ x^{33(q₀d)}; log classNumber(E) ≤ x³⁰ (Sizes:122). Add 1–2 sentences to §4 "Levels and ranks" (power-of-two m + 2^s=m²² + m≈x^{1/2}, r≈x⁵).

## Phase 5 — §6 formal groups & Katz (DONE 2026-11-27)

**CONFIRMED:** Derivatives folder = 23 files / 12,275 lines ✓ (re-measured find -exec cat); `c_ϖ = ϖ^(p+1)/p` verbatim (FormalGroup/Exponent.lean:14, normal-form "integral up to one exponential exp(c_ϖ Ξ₁)"); `katz_divisibility_limit` (Sharpness/OneCurve.lean:334, docstring:10): "for every n some g ∈ 𝒪[[y]] has v(g⁽ⁿ⁾(0)) ≤ γ_p n" ✓; superadditivity of least valuation "by the integrality of the group law" (OneCurve:13, 261) ✓; x⁴² window "κ ≤ l ≤ κ + x^42" (BoundAttained:13, 328, 337, 377) ✓; `vacuumScale^12` loss ("twelveTaylor", BoundAttained:284; intVacuum = vacElem × vacuumScale^rank:27) ✓; files NearPairs/LeastValuation/Couplings/Cases all exist ✓; `norm_gal_vacuumRoot` in Field/WeilData.lean ✓.

**F9 (ADOPT, path correction):** essay §6 cites `FormalGroup/Frobenius.lean` (line ~210) — no such file; actual `FormalGroup/FrobeniusCongruence.lean`. Fix path. (`FormalGroup/Exponent.lean` ✓ exists; also Resolution.lean, ThetaProducts.lean in that dir.)

## Phase 6 — §5/§7 lift, index, seesaw (DONE 2026-11-27)

**CONFIRMED:** `g_l = ⌊gain_l − err_l⌋` (ShortAndEnough:43); `c_B = ∏ l^{−g_l}` over `smallNonsplitPrimes ∪ {N}` (ShortAndEnough:47–49, = "non-split ℓ < x₁ and the level" ✓); `j_p` = collisionExponent = ⌈2mfa/p⌉ ✓ verbatim (Divisibility/LocalDivisibility:29); loss unit f·a·log²b/p, ×m if p ≡ ±1 mod m (ShortColumns:103–108); `seesaw_identity` body-level (Seesaw/SeesawIdentity.lean:628–633): ∃ c ∈ ℂˣ, ∀ twist ϑ, ∃ chain datum Ψ, lowerChain ϑ (poincareAt g t φ) = c • compositeLift ϑ Ψ φ — "for every twist simultaneously" ✓ and c≠0 ✓, c built as (c₀·C/residueMatrixCount^…)^{-1}-normalization ⇒ "congruence-level nonvanishing" ✓; `span_isShort_eq_top` (Size/ShortColumns:25), `localPrimeSum` (76) ✓; PieriCone.lean, RootLemma.lean, DefectCount.lean exist in ElementaryDivisors/ ✓; `indexLe_normalizedPoincare` (ShortAndEnough): index ≤ #t·finrank(source)·2·errorUnit ✓; Lib/Weil = 33,787 lines ✓ exact.

**F10 (ADOPT, path corrections in §5/§7 prose):** `UpperBound/LocalDivisibility.lean` → `UpperBound/Divisibility/LocalDivisibility.lean`; `UpperBound/ElementaryDivisorTheorem.lean` → `UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean`; `UpperBound/ShortColumns.lean` → `UpperBound/Size/ShortColumns.lean`.

**F11 (ADOPT, correction):** "(the folder's centerpiece, 3,800 lines)" — ElementaryDivisorTheorem.lean = **1,222 lines**; the ElementaryDivisors folder (10 files) = **8,174 lines**. Neither is 3,800. Rewrite with measured numbers (suggest: "the folder's centerpiece — 1,222 lines inside a 8,174-line folder").

**F12 (ADOPT, correction):** exceptional-prime gloss wrong: actual `IsExceptional` (ShortColumns:117–124) = χ_K(p)=−1 ∧ ¬(m∣p±1) ∧ o₀ p odd ∧ o₀ p ≤ 𝔯:=⌈log_m p⌉, where o₀ = order of −p in place classes mod q₁; docstring: "for e = o₀, the place named by −p^e is an a-place". Essay's "p^{e−1} < m" inverts the inequality (m and p swapped); rewrite: "inert p, not ±1 mod m, with ord_{q₁}(−p) odd and ≤ ⌈log_m p⌉".

## Phase 7 — §8 spanning & frames (DONE 2026-11-27)

**CONFIRMED:** Spanning = 58,248 lines ✓, UpperBound = 35,005 ✓ (exact re-measure); both §8 display inequalities verbatim in `Unfolding/Moments.lean`: ‖P* P − 1‖² ≤ b⁻¹² D_X (`hilbertSchmidtNorm_sub_one_sq_le`:26, body 455) and Σ‖P_s‖² ≤ (1+9b⁻⁴) 𝒟_main (`sum_hilbertSchmidtNorm_sq_le`:27, body 574) — essay display ✓✓; `isSpread_of_second_moment` body (SecondMoment/FewTranslates.lean:324–331): unitary ρ + symmetric commuting projection + near-isometry ε + HS-moment bound ⇒ IsSpread (3/2 ε) — essay's "perturbation form" framing OK at this precision; Welch cited in file's literature note ✓ (essay's Welch paragraph safe); `bad_types_rare` body (SecondMoment/SpanningTheorem.lean:239–244): goodIdempotentAbove central per level prime, ((1−e)·coeff 1).re ≤ (b⁸)⁻¹/2 ✓ "complements have small coefficient at 1"; Unfolding files BesselLevelStructure/Link/ReducedPoints/Climbing all exist ✓; MainTerm has GlobalSieve/BadTypes/KloostermanSum/SiegelTopBound ✓; GlobalSieve header "One-sided Poisson summation … sieve over all places" ✓ (essay's "namesake" phrase loose but defensible); Frames/ folder exists ✓ (§13 table).

**F2-final (ADOPT, rewrite §8 sentence):** replace "Spanning/Moments.lean introduces LargeFunction (a smooth compactly supported function on the unipotent radical with Sobolev-controlled tail, CutTailBound, SobolevBound) and evaluates the moment against it" with (draft for fix_v6): "the pair-sum is organized by Bessel models: `Spanning/Bessel/LargeFunction.lean` builds the *Bessel average* of a discrete-series coefficient — a genuine Bessel function, large at a point of bounded length, absolutely convergent under the large-gap hypothesis, reproduced by the discrete-series kernel (the §11 appendix supplies the floor) — and `Unfolding/Moments.lean` evaluates the second moment of `P_s = P* ρ(s) P` against the Bessel data; tail decay of the coefficients is `Bessel/CutTailBound.lean`, their Sobolev control `Bessel/SobolevBound.lean`."

## Phase 8 — §9–§10 determinant/congruences (DONE 2026-11-27)

**CONFIRMED:** sizes exact: Determinant 21,769; OneLift 17,280; Congruences 34,682; Lib/SiegelWeil 14,924. `integral_forms_long` theorem at Determinant/Twist/LongForms.lean:255 with docstring "**Theorem C: integral forms are long**": lin.indep y, n ≥ (1−4/b²)·targetDim, IndexLe y δ, CovolumeLe y c ⊢ targetDim·(mainAmount − 3·f a logB⁴) ≤ c + 2δ ✓ matches §12's h_long use. `denominatorLe_clearingBound` (FirstOrder/DenominatorBound.lean:1321) + class `DenominatorLe` exponent β log ℓ ✓. `TwistingTheorem` header: "one tame character whose first D.m powers have small ramification, short Selmer groups on the main summands, and ratios of L-values of small valuation" ✓ = essay's "uniform over twist family" ✓✓. `falseLiftsAt` (TestedForms:377) + `IsOrthogonalToFalseLifts` (384) ✓ in TestedForms ✓.

**F13 (ADOPT, path):** §9 cites `Determinant/LongForms.lean` — actual `New/Determinant/Twist/LongForms.lean`.

**F14 (ADOPT, attribution swap in C2):** essay: "`OneLift/TestedForms.lean` defines the *comparison operator* U_ϑ = n_Aut h k² glue glue*" — TestedForms defines the false-lift subspace (`falseLiftsAt`) and orthogonality predicate; the comparison operator's gluing maps live in `OneLift/ComparisonOperator/GluingMaps.lean`. Rewrite: "TestedForms.lean defines the false-lift subspace and the orthogonality predicate; the comparison operator … lives in ComparisonOperator/GluingMaps.lean".

**F15 (ADOPT, sharpening):** §9's gloss of Theorem C ("covolume bounded below by source covolume times explicit elementary factors") → cite the real display: `dim·(mainAmount − 3 f a log⁴ b) ≤ c + 2δ` under n ≥ (1−4/b²)·dim. One-sentence edit, keeps prose flow.

## Phase 9 — scale re-measurement (DONE 2026-11-27)

**CONFIRMED exact:** src total 474,376 ✓; src/Lib 284,032 ✓ ("284k" ✓); Derivatives "23 files, 12,275 lines" ✓✓; Reduction/Zeros "three files, 769 lines" ✓✓ (3 .lean + 1 stray .md); Determinant 21,769 ✓; OneLift 17,280 ✓; Congruences 34,682 ✓; Lib/SiegelWeil 14,924 ✓; Lib/Weil 33,787 ✓; Lib/Adelic 27,641 ✓. §Open-problems roundings all fair: Shimura 29,547≈"30k" ✓, ClassField 23,557≈"24k" ✓, PadicHodge 16,732≈"17k" ✓, Adelic "27k" ✓. (Real folder names are `Lib/ClassField`, `Lib/Analytic`; the 148,737/29,320/17,546-type numbers flagged in this phase's STARTED note were transcription artifacts — they appear NOWHERE in the essay; grep for them returns nothing.)

**F16 (ADOPT, correction):** §4 "Reduction/Data/ (six files, 1,660 lines)" — file count ✓ but measured **3,019 lines**. Correct the number.

## Phase 10 — triage → v6 (DONE 2026-11-27)

fix_v6.py: 17 unique-match replacements (F1,F2,F4,F5×2,F6,F7,F8,F9,F10×3,F11,F12,F13,F14×2,F15,F16) applied to v5-copy → RH_Lean_Proof_Architecture_v6.md (17,959 words). PDF built with wrapper: 29 pp, figure p.5, %%EOF, all pymupdf probes True (see Verification Note §12). Note §12 appended (r4-campaign changelog). v5 untouched.








