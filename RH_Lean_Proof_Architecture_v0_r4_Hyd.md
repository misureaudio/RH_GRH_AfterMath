Here is a targeted map of the **remaining critical passages in the essay** and the exact local files/identifiers to inspect next—especially where an assumption or cross-reference still needs confirmation against the Lean source.

---

### 1. Where the remaining unverified critical points live

| Essay section | Critical claim / passage to check | Target files & identifiers to inspect |
|---|---|---|
| **§3 (Twist nonvanishing)** | How `exists_entireL_quadTwist_ne_zero` actually works (zero-density vs. finite box vs. real zeros) | `Lib/Analytic/QuadraticTwist.lean` (`exists_entireL_quadTwist_ne_zero`, `quadTwist`) and `New/Reduction/Zeros/PrimeError.lean` (`isPolar_primeRemainder`) |
| **§3 & §12 (The dictionary)** | Exact definition of `primeSum`, `jetSize`, `mainAmount`, and `totalRemainder_eq` | `New/Reduction/PrimeSums.lean` (or search for `def totalRemainder` / `theorem totalRemainder_eq`) |
| **§4 (Rig parameters & `N_-`)** | Check `log N_-` vs. the `"b^{m/2}-type powers"` prose, `IsSparse`, `q₂`, `ℓ₀`, `towerDeg` | `New/Reduction/Data/AdmissibleData.lean`, `Existence.lean`, `Magnitudes.lean`, `Sizes.lean` |
| **§6 (Formal groups & Katz)** | Check `c_℘ = ℘^(p+1)/p`, `v(p)` in $K$ vs. $E$, `katz_divisibility_limit`, `x^42` window, `vacuumScale^12` | `New/Derivatives/FormalGroup/Frobenius.lean`, `Divisibility/NormalForm.lean`, `Sharpness/OneCurve.lean`, `Sharpness/BoundAttained.lean` |
| **§5 & §7 (Composite lift & index)** | Exact definition of `c_B`, `g_ℓ`, `j_p`, seesaw scalar coprimality, `indexLe_normalizedPoincare` | `New/UpperBound/LocalDivisibility.lean`, `SeesawIdentity.lean`, `ElementaryDivisorTheorem.lean`, `New/Reduction/ShortAndEnough.lean` |
| **§8 (Spanning & frames)** | Check `b^-12`, `isSpread_of_second_moment`, `bad_types_rare`, `CutTailBound`, `SobolevBound` | `New/Spanning/SpanningTheorem.lean`, `Moments.lean`, `GlobalSieve.lean` |
| **§9–§10 (Path check + `LongForms`)** | Verify path of `CharacterLiftNorm.lean` (`Determinant/Norms` vs `OneLift`), `integral_forms_long`, `DenominatorLe`, `TwistingTheorem` | `New/Determinant/Twist/LongForms.lean`, `New/OneLift/TestedForms.lean`, `New/Congruences/FirstOrder.lean`, `TwistingTheorem.lean` |
| **§11 (Where `U(p,q)` enters!)** | **High priority:** see *how* the indefinite `U(p, q)` periods of `Periods.lean` connect to the rest of the proof, to fix the §5 vs. §11 contradiction | `New/Appendix/DiscreteSeries/PositionGroup.lean`, plus grep where `laplace_method` or `PositionGroup` is imported |

---

### 2. Quick commands to run in your local repo

Run these from the repo root to verify exact file paths, line counts, and where the key interfaces are imported:

```bash
# 1. Verify exact paths of files cited in the essay (especially CharacterLiftNorm, PrimeSums, PositionGroup)
find src -name "*CharacterLiftNorm*" -o -name "*PrimeSums*" -o -name "*PositionGroup*" -o -name "*OneCurve*" -o -name "*LongForms*"

# 2. Find where exists_entireL_quadTwist_ne_zero is proved (the heart of §3's Criterion.lean)
rg -n "exists_entireL_quadTwist_ne_zero" src/

# 3. Find where Periods.lean / PositionGroup / DiscreteSeries are actually consumed (resolves §5 vs §11)
rg -n "Appendix\.DiscreteSeries|PositionGroup|laplace_method" src/

# 4. Check the exact formula for N_- and the b^{m/2} vs b^m question in §4
rg -n "N_|IsSparse|towerDeg|vacuumScale|errorUnit" src/New/Reduction/Data/

# 5. Re-check the exact file/line statistics cited in the essay
find src -name "*.lean" | wc -l
find src -name "*.lean" -print0 | xargs -0 wc -l | tail -n 1
```

If you run those searches first and paste `PositionGroup.lean` + the `rg` hits (or `AdmissibleData.lean` / `PrimeSums.lean`), we can resolve the remaining architectural mysteries—especially **why indefinite `U(p, q)` discrete series (`Periods.lean`) appear in a definite-group proof** and **what `exists_entireL_quadTwist_ne_zero` relies on**.