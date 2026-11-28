# Pull Reverberations II: `7c4ccbd64d` → `88806fabff` vs. the v6.2 Essay

Measured 28 Nov 2026 against the local clone after the pull logged in `gitpull28_11.md`
(`8c828edadf..88806fabff`, 86 files, +215/−214). Successor to
`RH_Lean_Proof_Architecture_Pull_Reverberations_2026-11.md` (which mapped pin `d54def9a0e` →
`7c4ccbd64d`). Cumulative drift since the essay's pin is now **4,124 commits, 829 files,
+41,004/−35,521**; the increment since the previous note is **34 commits, 88 files,
+230/−225, with zero file additions or deletions** — pure proof golf (removal of `seal`
declarations, instance re-shuffling, `.1/.2` → `.val/.property`, `grind`/`simp` compression).
The increment's largest item, `Data/Magnitudes.lean` (+90 changed lines), splits the
scale-inequality driver into `scale_inequalities'` / `scale_inequalities_small` with ground
numerals for `grind`; the design inequalities themselves are untouched, so §4's description of
`Magnitudes.lean` as the rig's interval arithmetic stands.

## 1. What is re-verified at `88806fabff` (all green)

- **Trust boundary byte-identical since the pin**: `git diff d54def9a0e..HEAD` is empty for
  `src/Statements.lean` (20 ll.), `src/Main.lean` (26 ll.), `src/Challenge.lean`,
  `comparator.json`, `scripts/PrintAxioms.lean`, `lean-toolchain` (still
  `leanprover/lean4:v4.37.0-rc1`, so §13's toolchain sentence holds).
- **All 20 theorem identifiers cited in the essay resolve** at HEAD: `eventually_exists_data`,
  `eventually_exists_data_scales`, `totalRemainder_eq`, `katz_divisibility_limit`,
  `isSpread_of_second_moment`, `span_isShort_eq_top`, `indexLe_normalizedPoincare`,
  `enough_forms`, `covolumeLe_of_normSqAt_le`, `star_inequality`, `r_add_one`,
  `m_pow_eq_two_pow_towerExp`, `bad_types_rare`, `integral_forms_long`, `DenominatorLe`,
  `liftValuationBound`, `inner_trivialLift_self_eq_L`, `laplace_method`, `HasLargeGap`,
  `primeRemainder_sub_primeRemainder_floor_le`, `natFloor_rpow_le_two_mul_rpow`.
- **All design constants unchanged**: `(128 φ(q₀)+32)` (OneSidedBound:215), `(64 φ(q₀)+3)`
  (:140), the `26/y` floor bridge (:172), `6ε`; `‖P*P−1‖²_HS ≤ sourceDim/b¹²`
  (Unfolding/Moments:497); `t = 5r` (AdmissibleData:141); `q₂ = (q₀d)^(s+6)`; the `x^42`
  sharpness window (BoundAttained, four sites); `18480`; `m` = least 2-power ≥ √x, `r` = least
  3-power ≥ x⁵ (`eventually_exists_data`, Existence:886).
- **§11 consumer set still exactly** {DeepLevelPoincarePeriod, DeepLevelVanishing,
  Bessel/LargeFunction} — all three still import `Appendix.DiscreteSeries`.
- **§9.1 Exchange trio** `RemovingPlanes`, `OneSquare`, `TheoremForPartners` intact;
  §12 Lattices trio intact; §10 Selmer folder's cited files all intact.
- **Folder firewall**: the Congruences→UpperBound hole flagged in note I persists verbatim
  (`FitTwistsExist.lean:14 import New.UpperBound.Size.Estimates`;
  `GaloisRepresentations/SelmerHypotheses.lean:9 public import New.UpperBound.Objects.Rows`);
  the reverse direction `grep import New.Congruences src/New/UpperBound/` = 0 hits still.
  The Tau Ceti import in `New/Main.lean` (note I §3.2) persists.

## 2. Refreshed numeric drift (pin → `88806fabff`), supersedes note I's right column

| Item | v6.2 (pin) | HEAD | note I HEAD | Δ note I→now |
|---|---|---|---|---|
| src total | 474,376 | **479,430** | 479,436 | −6 |
| src file count | 802 | 802 | 802 | 0 |
| src/Lib | 284,032 | **286,805** | 286,837 | −32 |
| Reduction/Zeros | 769 (90/456/223) | 775 (90/461/224) | 775 | 0 |
| Reduction/Data | 3,019 | 3,094 | 3,037 | +57 |
| Derivatives | 12,275 (23 f) | 12,378 (23 f) | 12,381 | −3 |
| UpperBound | 35,005 | 36,118 | 36,098 | +20 |
| ElementaryDivisors folder | 8,174 | 8,670 | 8,674 | −4 |
| ElementaryDivisorTheorem.lean | 1,222 | 1,235 | 1,235 | 0 |
| Spanning | 58,248 | 58,784 | 58,803 | −19 |
| Determinant | 21,769 | 21,720 | 21,737 | −17 |
| OneLift | 17,280 | 17,931 | 17,934 | −3 |
| Congruences | 34,682 (53 f) | 35,266 (55 f) | 35,275 | −9 |
| Appendix/DiscreteSeries | ~4,996 (9 f) | 4,208 (8 f) | 4,208 (8 f) | 0 |
| Lib/SiegelWeil | 14,924 | 14,262 | 14,272 | −10 |
| Lib/Weil | 33,787 | 33,739 | 33,734 | +5 |
| Lib/Adelic | 27,261 | 27,237 | 27,241 | −4 |
| Lib/Shimura | 29,547 | 30,395 | 30,391 | +4 |
| Lib/ClassField | 23,557 | 24,798 | 24,798 | 0 |
| Lib/PadicHodge | 16,732 | 16,652 | 16,654 | −2 |
| Lib/GaloisRep | 19,291 | 19,261 | — | — |
| Lib/Cyclotomic | 3,717 | 3,584 | — | — |
| PrimeSums.lean | 305 | 307 | 307 | 0 |
| MainInequality.lean | 162 | 167 | — | — |
| IntegralTargetForms.lean | 124 | 121 | — | — |
| OneSidedBound.lean | 270 | 281 | — | — |
| New/Main.lean | 44 | 47 | 47 | 0 |

§13's roundings (27k/30k/24k/17k) still round identically; the "roughly 23,700 lines of muscle
per line of contract" ratio is now 479,430/20 ≈ 23,970. Lib/Weil remains the largest background
folder. The "2.7% of the original's lines" claim: 479,430 / 17,374,215 = 2.76%, holds.

## 3. Dead pointers the essay carries at HEAD (missed by note I)

These deletions landed inside pin→`7c4ccbd64d` but were not in note I's body:

1. **§11 primer cites `OneMinor` and `MinorSecondOrder`** — both deleted; merged into
   `New/Appendix/DiscreteSeries/MinorExpansion.lean` (473 ll.; the section name
   `SizeOfOneMinor` survives inside it). The primer's sentence "the second-order control of the
   minors (`OneMinor`, `MinorSecondOrder`)" names two files that no longer exist.
   §11's other named files (Periods, PositionGroup, StationaryPosition, GaussianShape,
   SteepParameters) all survive.
2. **`Lib/Adelic/Witt/SmoothWitt.lean` deleted** (identifier `SmoothWitt`: 0 hits at HEAD);
   content now in `Witt/WittTheorem.lean` + `Witt/IwasawaDecomposition.lean`. §9.1's phrase
   "(Exchange's smooth-local Witt)" pointed at that support file; the Exchange folder's own
   files are intact, so only the parenthetical's referent moved.
3. Other A/D since the pin, no essay names attached: deleted
   `Lib/GLn/SchurModule/LeadingRows`, `Lib/Weil/MixedModel/TargetZeroTerm`,
   `Lib/SiegelWeil/{NeighbourLattices, Tower/FunctionalEquation, OneVector/ClassGaussSums,
   OneVector/ResidueClasses, OneVector/SemilocalDensityBounds}`,
   `New/Determinant/Exchange/ConeImage`; created
   `Lib/ClassField/GaloisCohomology/{ClassCounts, Cohomology}`,
   `Lib/ClassField/GreenbergWiles/{RelationClasses, SelmerClasses}`,
   `Lib/ClassField/Places/AbsoluteValues`, `Lib/PadicComparison/Primitive/TiltProducts`,
   `Lib/SiegelWeil/RallisInner/{DualDatum, VacuumSummability}`,
   `New/Congruences/Selmer/{TiedClasses, TiedClassCounts}`. The new Galois-cohomology /
   Greenberg–Wiles / tied-class files extend exactly the Selmer-class-sum side §10 describes
   (`ClassSums`, `StickelbergerSystems`, the `Mirror` descent); §10's account survives and gains
   machinery, contradicting nothing.

## 4. Erratum candidate independent of the pull

**"`Existence.lean` (640 lines)" (§4) matches nothing**: measured at the pinned commit it was
917 raw lines (827 excluding blank/comment lines); at HEAD, 913. Every other size cited in the
essay reproduces the pin exactly under the same measurement method (verified: 474,376 total,
802 files, 3,019 Data, 8,174 ElementaryDivisors, 1,222 EDT, 4,996 Appendix, 769 Zeros with
90/456/223), so this is a v6.2 internal error, not drift.

## 5. Bottom line for the essay

The pull changes **no mathematical claim** in v6.2: the two jaws, the dictionary, the sandwich
constants, the rig design, the trust boundary and every cited theorem name are intact at
`88806fabff`. What ages is the substrate: totals drift +1.1%, ~25 file-level numbers in the
essay's tables and prose are now pin-historical (correctly labelled as such — the essay states
its pin), §11's primer carries two dead filenames, and note I's two structural flags
(Congruences→UpperBound import hole; Tau Ceti import in `New/Main.lean`) still stand and remain
the only architecture-sentence edits a re-pin would require. If a v7 re-pins, the to-do list is
note I §5's items (a)–(d), plus: refresh table §2 above; replace `OneMinor`/`MinorSecondOrder`
with `MinorExpansion`; reword §9.1's "smooth-local Witt" parenthetical to name
`Lib/Adelic/Witt/WittTheorem`; fix the Existence line count; and note that the Selmer folder of
§10 has grown `TiedClasses`/`TiedClassCounts` and a `Lib/ClassField/GaloisCohomology` +
`GreenbergWiles` backend.
