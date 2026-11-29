# Pull Reverberations IV: `6731552ff1` → `553801f968` vs. the v6.2 Essay

Measured 28 Nov 2026 (late) against the local clone after the pull in `gitpull28_11_p3.md`
(`6731552ff1..553801f968`, 280 files, +3,817/−3,927, net −110). Successor to
`RH_Lean_Proof_Architecture_Pull_Reverberations_28_11_2026_p2.md` (note III, HEAD `6731552ff1`).
Window = **531 commits** (batches m62–m66); cumulative drift since the essay's pin
`d54def9a0e`: **5,734 commits**. Six off-main `rc-*` candidate branches (entirel, fibre, hua,
jacobi-pv, pieri, prime-density) plus `tauceti-tilt-v2` also moved this window — the
readability workstream is running in parallel, nothing merged to `main` from them yet.

## 1. Load-bearing parts: unchanged, re-verified at `553801f968`

- **Trust boundary byte-identical** — `git diff 6731552ff1..HEAD` empty for `Statements.lean`
  (20 ll.), `Main.lean` (26 ll.), `Challenge.lean`, `comparator.json`, `scripts/PrintAxioms.lean`,
  `lean-toolchain` = `v4.37.0-rc1`.
- **`New/Main.lean` changed for the first time — documentation only (47 → 49 ll.).** The header
  now spells out the reflection step the essay paraphrases in §2/§12: "the functional equation
  sends a zero at `s` for $\chi$ to a zero at `1 - s` for $\chi^{-1}$. Complex conjugation gives a zero
  at `1 - conj s` for $\chi$ itself." No theorem statement touched (zero `theorem|abbrev` diff
  lines). This *confirms* the essay's one-line "the functional equation reflects the zeros"
  against the upstream authors' own clarified wording.
- **All constants intact**: $128\varphi(q_0)+32$ (3 sites), $64\varphi(q_0)+3$ (3 sites), `26/y` floor bridge
  (5 sites), b^12 frame deviation (4 sites), `t = 5r`, q₂ exponent `s + 6`, `x^42` (5 sites),
  `18480`. **All 21 cited identifiers resolve.**
- Note I–III structural flags persist: Congruences→UpperBound import hole
  (`FitTwistsExist:14`, `SelmerHypotheses:9`; reverse 0 hits), Tau Ceti import in
  `New/Main.lean` (line 4; used in-proof at lines 37, 45).

## 2. Refreshed numeric drift (pin → `553801f968`)

| Item | v6.2 (pin) | HEAD now | note III | Δ note III→now |
|---|---|---|---|---|
| src total | 474,376 | **477,931** | 478,046 | −115 |
| **src file count** | **802** | **804** | 803 | **+1** (ValuativeIntegrality) |
| src/Lib | 284,032 | 286,494 | 286,423 | +71 |
| Reduction/Zeros | 769 (90/456/223) | 807 (119/478/210) | 807 (119/478/210) | 0 |
| Reduction/Data | 3,019 | 3,083 | 3,083 | 0 |
| PrimeSums.lean | 305 | 308 | 308 | 0 |
| Derivatives | 12,275 | 12,292 | 12,296 | −4 |
| UpperBound | 35,005 | 35,945 | 35,944 | +1 |
| ElementaryDivisors folder | 8,174 | 8,531 | 8,556 | −25 |
| ElementaryDivisorTheorem.lean | 1,222 | 1,235 | 1,235 | 0 |
| Spanning | 58,248 | 58,433 | 58,483 | −50 |
| Determinant | 21,769 | 21,399 | 21,430 | −31 |
| OneLift | 17,280 | 17,813 | 17,849 | −36 |
| Congruences | 34,682 | 35,107 | 35,157 | −50 |
| Appendix/DiscreteSeries | ~4,996 | 4,198 | 4,216 | −18 |
| Lib/Weil | 33,787 | 33,651 | 33,659 | −8 (still largest) |
| Lib/Adelic | 27,261 | 27,116 | 27,154 | −38 |
| Lib/SiegelWeil | 14,924 | 14,212 | 14,230 | −18 |
| Lib/GaloisRep | 19,291 | 19,283 | 19,285 | −2 |
| Lib/Shimura | 29,547 | 30,316 | 30,331 | −15 |
| Lib/ClassField | 23,557 | 24,853 | 24,811 | +42 |
| Lib/Cyclotomic | 3,717 | 3,589 | 3,590 | −1 |
| Lib/Analytic (QuadTwist home) | — | 3,022 | — | QuadTwist ±199 rewrite |
| MainInequality.lean | 162 | 167 | 167 | 0 |
| IntegralTargetForms.lean | 124 | 121 | 121 | 0 |
| OneSidedBound.lean | 270 | 284 | 284 | 0 |
| **New/Main.lean** | **44** | **49** | 47 | **+2 (doc comment)** |

Derived (computed): share of original 477,931/17,374,215 = **2.751%** ✓ "2.7%"; muscle per
contract 477,931/20 = **23,896**; cumulative +3,555 lines vs pin (**+0.75%**).

## 3. New essay-facing facts from this window

1. **File count 803 → 804** — new `Lib/General/Algebra/ValuativeIntegrality.lean` (18 ll.,
   "the valuative criterion for integrality"; ATTRIBUTION shows its declaration relocated from
   `NoetherNormalization`/`PerfectAlgebras`). The essay's "802 files" is now off by two; the
   visible-trust-boundary arithmetic "90 lines" (20+26+44) becomes 95 with `New/Main` at 49.
2. **`QuadraticTwist.lean` rewritten in place (±199)** — the home of §3's weak density bound
   for quadratic twists. Statement-level check: one *helper* lemma removed
   (`legendreSym_eq_jacobiSym_ordCompl`), no theorem statement changed — golf, not semantics.
   The essay's §3 claims about the density input stand.
3. Biggest churn this window was background-library golf: `KummerFiniteness` ±164,
   `GLn/Branching/NormBound` ±161, `Derivatives/Divisibility/NullFrames` ±158,
   `CocycleCounts` ±142, `AlmostDescent` ±144, `RowsAndColumnsFromLabels` ±139,
   `StableSpacesStandardData` ±132, `BlochKato` ±121, `Etale/Basic` ±118, `ArtinMap` ±115 —
   all in `src/Lib` organs the essay describes at folder scale only.
4. GUIDE.md, INDEX.md, REFERENCES.md untouched this window (CONTENTS +1 entry, ATTRIBUTION
   bookkeeping). Note III's `CriticalPair.ratio` glossary state stands.

## 4. Bottom line for the essay

Fourth consecutive window with **no mathematical claim broken** — jaws, dictionary, sandwich,
rig constants, trust boundary, all names intact at `553801f968`; the only content change in any
essay-quoted file is a doc-comment clarification that *supports* the essay's reflection
sentence. Cumulative re-pin to-do list (carried from notes I–III, consolidated):

- (a) §2/§12: `New/Main.lean` "44 lines" → 49; "90 lines" of visible boundary → 95.
- (b) §12: "roughly 23,700 lines of muscle per line of contract" → ~23,900.
- (c) §"Two Editions"/§13: "802 files" → 804 (and the local "801 olean" count).
- (d) §3: "three files, 769 lines: Criterion 90, PrimeError 456, PrimeNumberTheorem 223" →
  807 (119/478/210); the two "90-line `Criterion.lean`" phrasings → "119-line".
- (e) §13: ClassField rounding "24k" → "25k" (24,853).
- (f) Folder counts in §§5–§11 (UpperBound 35,005 → 35,945; Spanning 58,248 → 58,433;
  Determinant 21,769 → 21,399; OneLift 17,280 → 17,813; Congruences 34,682 → 35,107;
  Derivatives 12,275 → 12,292; Lib/Weil 33,787 → 33,651; Lib/Adelic 27,261 → 27,116;
  Lib/SiegelWeil 14,924 → 14,212; src/Lib 284,032 → 286,494; Appendix ~5,000 → 4,198;
  EDT 1,222/8,174 → 1,235/8,531; Data 3,019 → 3,083; PrimeSums 305 → 308; MainInequality
  162 → 167; IntegralTargetForms 124 → 121; OneSidedBound 270 → 284; Existence 640 → 924).
- (g) §13 toolchain-drift sentence: still exactly true (`v4.37.0-rc1` unchanged since note I;
  pin-date statement "within the proof's first week" ages by days — refresh date at re-pin).

Total line drift is +0.75% and *decelerating* (net-negative for two windows running: −115 this
time), while commit distance grows (+531 → 5,734 cumulative). The artifact is converging back
toward the pinned shape; none of the drift is semantic.
