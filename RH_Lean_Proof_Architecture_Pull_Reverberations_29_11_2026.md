# Pull Reverberations V: `553801f968` → `43205914f1` vs. the v6.2 Essay

Measured 29 Nov 2026 against the local clone after the pull in `gitpull29_11_p0.md`
(`553801f968..43205914f1`, 412 files, +8,251/−7,675, net +576). Successor to note IV
(`..._28_11_2026_p3.md`, HEAD `553801f968`). Window = **1,224 commits** — the largest yet
(batches m67–m104, 38 merged batches in ~24 h); cumulative since the pin `d54def9a0e`:
**6,958 commits**. The headline is the first **BROKEN** (not merely stale) essay-facing item
in five windows: an attribution claim in §4 is now false at the file it describes.

## 1. Load-bearing parts: still intact, re-verified at `43205914f1`

- **Trust boundary byte-identical**: `Statements.lean` (20 ll.), `Main.lean` (26 ll.),
  `Challenge.lean`, `comparator.json`, `scripts/PrintAxioms.lean`, `lean-toolchain`
  (`v4.37.0-rc1`) — empty diff.
- **All constants**: $128\varphi(q_0)+32$ (3 sites), $64\varphi(q_0)+3$ (3), `26/y` (5), b^12 frame deviation
  (4), `t = 5r`, `s + 6`, `x^42` (5), `18480`. **All 23 cited identifiers resolve**
  (incl. `New.zeros_on_line`, `New.zeta_zeros_on_line`).
- Notes I–IV flags persist: Congruences→UpperBound import hole (`FitTwistsExist:14`,
  `SelmerHypotheses:9`; reverse 0), Tau Ceti import in `New/Main.lean` (3 mentions).
- **`New/Main.lean` (48 ll.): proof rewrite, statement preserved.** The tactic proof of
  `New.zeta_zeros_on_line` was re-cast (`riemannHypothesis_iff_mem_Ioo` replaces the
  pole-case split); zero diff lines on any `theorem|lemma` header. Essay's reflection
  sentence unaffected.

## 2. BROKEN: §4's Behrend–Shapira attribution claim

Essay §4, on the `b`-places' sparsity: *"the file cites exactly that: Behrend's 1946 PNAS note
and Shapira's generalization to sets of linear equations [Beh46, Sha06], with an explicit count
of points on spheres."* **At `43205914f1` the file no longer cites them.** The window migrated
the construction out of the repository:

- `import Mathlib.Combinatorics.Additive.AP.Three.Behrend` removed from `Existence.lean`
  (−70 ll.); the local lemma `exists_three_term_free` and the multi-line Alon–Shapira
  citation block (with the Princeton PDF link) deleted; the INDEX.md table row
  "Behrend's construction for all bounded positive weights" deleted;
- the header now points to `TauCeti.exists_eq_and_eq_of_add_mul_modEq`
  (via `TauCeti.Combinatorics.Additive.NoRelation`) for "sets of Behrend's type";
- `grep -rin 'shapira' src` → zero hits repository-wide; "Behrend" survives only as an
  eponym in prose (`Existence.lean`, 7 mentions).

The **mathematics stands** — the rig still uses Behrend-type sparse exponent sets exactly as
§4 describes — but the sentence asserting *what the file cites* is false and must be rewritten
at re-pin (suggested: "the construction now lives upstream in Tau Ceti's
`Combinatorics.Additive.NoRelation`, after Behrend [Beh46] and Alon–Shapira/Shapira
[Sha06]"). External references [Beh46], [Sha06] themselves remain correct.

## 3. The Tau Ceti harvest — an essay-facing trend, now measurable

Second upstream migration in two windows (note IV: `New/Main` reflection via Tau Ceti
equivalences; this window):

1. **PieriCone.lean deleted (−533)** — `src/New/UpperBound/ElementaryDivisors/PieriCone.lean`
  ("the Pieri cone, the step map and the slab", 379 ll. of content) removed; `DefectCount.lean`
  now `public import TauCeti.MeasureTheory.Measure.Lebesgue.PieriCone` and opens
  `pieriCone`, `pieriStepMap`, `degreeSlab` from it. The essay §5's description ("a *Pieri
  cone* calculation … the branching of unipotent characters under parabolic induction") still
  matches the artifact's *concept and location in the argument* — the essay cites the concept
  and `[UBEDT]`, not the deleted file — so this is REFRESH, not BROKEN.
2. Behrend sets → Tau Ceti (§2 above).

Consequence for §13's open problem (i): the harvesting of the archive's background is
happening in public — but into **Tau Ceti**, not Mathlib. The essay's "self-contained
background … harvesting it into Mathlib is a multi-year community project" should note the
Tau Ceti channel at re-pin. (REFERENCES.md reflects the churn: 228→227 checked citations,
66→67 place-confirmed; Kronecker-limit citation restyled to the TIFR reprint.)

## 4. Refreshed numeric drift (pin → `43205914f1`)

| Item | v6.2 (pin) | HEAD now | note IV | Δ note IV→now |
|---|---|---|---|---|
| src total | 474,376 | **478,505** | 477,931 | +574 |
| src file count | **802** | **803** | 804 | −1 (PieriCone del.) |
| src/Lib | 284,032 | 287,473 | 286,494 | +979 |
| Reduction/Zeros | 769 (90/456/223) | **829 (119/492/218)** | 807 (119/478/210) | +22 |
| Reduction/Data | 3,019 | 3,014 | 3,083 | −69 |
| Existence.lean | 640 | 854 | 924 | −70 |
| PrimeSums.lean | 305 | 307 | 308 | −1 |
| Derivatives | 12,275 | 12,362 | 12,292 | +70 |
| UpperBound | 35,005 | 35,498 | 35,945 | −447 |
| ElementaryDivisors folder | 8,174 | **8,014** | 8,531 | −517 |
| ElementaryDivisorTheorem.lean | 1,222 | 1,245 | 1,235 | +10 |
| Spanning | 58,248 | 58,396 | 58,433 | −37 |
| Determinant | 21,769 | 21,304 | 21,399 | −95 |
| OneLift | 17,280 | 17,858 | 17,813 | +45 |
| Congruences | 34,682 | 35,202 | 35,107 | +95 |
| Appendix/DiscreteSeries | ~4,996 | 4,316 | 4,198 | +118 |
| Lib/Weil | 33,787 | 33,817 | 33,651 | +166 |
| Lib/Adelic | 27,261 | 27,346 | 27,116 | +230 |
| Lib/SiegelWeil | 14,924 | 14,299 | 14,212 | +87 |
| Lib/GaloisRep | 19,291 | **19,291** | 19,283 | +8 (back to pin value) |
| Lib/Shimura | 29,547 | 30,580 | 30,316 | +264 |
| Lib/ClassField | 23,557 | 24,884 | 24,853 | +31 |
| Lib/Cyclotomic | 3,717 | 3,592 | 3,589 | +3 |
| Lattices/Heights.lean | (128 at note IV-era) | 108 | 128 | −20 (retitled) |
| MainInequality.lean | 162 | 167 | 167 | 0 |
| OneSidedBound.lean | 270 | 284 | 284 | 0 |
| New/Main.lean | 44 | 48 | 49 | −1 |

Derived (computed): share of original **2.754%** ✓; muscle per contract **23,925**; cumulative
**+4,129 lines (+0.87%)** — the shrink streak ended with a net-positive window.

## 5. Bottom line for the essay

The theorem architecture is untouched — jaws, dictionary, sandwich, rig constants, trust
boundary, all names — for the fifth window running. But the drift has crossed from cosmetic
into **attributional**: §4's "the file cites exactly that" sentence is now false, and two
organ-motifs (Pieri cone, Behrend sets) have moved from the repository into Tau Ceti.
Consolidated re-pin to-do list (carried forward, updated):

- (h) **NEW, BROKEN** — §4: rewrite the Behrend–Shapira citation sentence (construction now
  in Tau Ceti `Combinatorics.Additive.NoRelation`; local cites removed).
- (i) **NEW** — §5: note the Pieri cone's home is Tau Ceti `TauCeti/MeasureTheory/Measure/Lebesgue/PieriCone` (concept and
  role unchanged); §13(i): acknowledge the Tau Ceti harvest channel alongside Mathlib.
- (a) §2/§12: `New/Main.lean` "44 lines" → 48; visible boundary "90 lines" → 94.
- (b) §12: "~23,700" → ~23,900 muscle-per-contract.
- (c) "802 files" → 803 (PieriCone deleted; ComplexEmbeddings + ValuativeIntegrality added).
- (d) §3: Zeros "769 (90/456/223)" → 829 (119/492/218); the two "90-line Criterion" mentions.
- (e) §13: ClassField "24k" → "25k" (24,884).
- (f) folder counts per §4 table above (notably EDT folder 8,174 → 8,014 — now *below* the
  pinned figure; UpperBound 35,005 → 35,498; src/Lib 284,032 → 287,473; Existence 640 → 854;
  Heights retitled "Height bounds for families over pairs", 128 → 108).
- (g) §13 toolchain sentence: `v4.37.0-rc1` unchanged; refresh dates.
