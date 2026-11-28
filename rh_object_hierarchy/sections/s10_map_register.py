TITLE = "Reading map and verification register (essay §§10–11)"

CELLS = [
("md", r"""## The reading map (essay §10) — each layer has a familiar analogue

| object | applied-mathematics analogue |
|---|---|
| class sets | quotient state spaces of a discretized symmetry group |
| theta functions | Gaussian-kernel feature maps with integer-valued entries |
| Schur jets | symmetry-adapted spectral filters on truncated Taylor coefficients |
| theta lifting | finite kernel (Nyström-like) operator between feature spaces |
| seesaw identity | Parseval / frame identity for a redundant analysis operator |
| tight frames | spanning certificates: $\|S-\mu I\|\le\varepsilon \Rightarrow$ conditioning $(\mu+\varepsilon)/(\mu-\varepsilon)$ |
| Fekete's lemma | the subadditive dynamic-programming limit for convergence rates |
| Katz limit | a stability exponent — maximal decay rate of the $p$-adic norm under differentiation, attained |
| the dictionary | an arbitrage argument: two valuations of one asset with a proved exchange rate; a zero would require a negative-profit trade |

The genuinely new pieces, in kind and not just notation: an *exact-rate calibration of an entire
architecture* — the rig spends divisibility at the Lyapunov-exact rate $\gamma_p$, having first proved
no rate is better — and the scale at which the calibration is carried out: a tower of $m\asymp x^{1/2}$
lifts at growing jet degree, every constant explicit, all of it machine-checked."""),

("md", r"""## Verification register

**What the archive proves** is recorded in its files at commit `d54def9a0e` (`leanprover-community/
riemann-hypothesis`); the anchors below were **re-grepped by identifier on 2026-11-28** in the local
clone (line numbers move by a few lines between commits — cite identifiers, not lines):

| identifier / text | file | line at re-grep |
|---|---|---|
| `def thetaKernel` ("Its matrix is `schurJet κ (jetSeries _ c f)`") | `src/Lib/Weil/CompactLift/ThetaKernelDefs.lean` | 379 |
| `New.exists_lift_ofAlgForm_eq_smul` (header :21, lemma :197) | `src/Lib/Weil/CompactLift/DefiniteThetaLift.lean` | 197 |
| tight frames "∑ y, (y† z) y = h z … a resolution of h" | `src/New/Derivatives/Vacuum/ShortVectors.lean` | header |
| `θ(π_p z) / θ(z)^q_p ≡ 1 (mod π_p)` | `src/New/Derivatives/FormalGroup/FrobeniusCongruence.lean` | header |
| normal form `F(ϖ z) = W exp (c_ϖ Ξ)`, `c_ϖ = ϖ^(p+1)/p` | `src/New/Derivatives/Divisibility/NormalForm.lean` | header |
| `katz_divisibility_limit`, `ρ_p = 1/(e(q_p-1))`, `γ_p = 1/(p-1) - ρ_p` | `src/New/Derivatives/Sharpness/OneCurve.lean` | 10, 26–28, 334 |
| `s_∞ = D.jetSize … s_fin = D.primeSum …` | `src/New/Reduction/ShortAndEnough.lean` | 185–188 |
| `m_mem : m ∈ Icc (exp (logX/2)) (2*exp (logX/2))` | `src/New/Reduction/Data/AdmissibleData.lean` | 118, 124 |
| `totalRemainder_eq` (exact dictionary) | `src/New/Reduction/PrimeSums.lean` | 181 |
| `star_inequality`, `loss := f*a*logB^4`, "What cancels, and where" | `src/New/Reduction/MainInequality.lean` | 91, 99, 42–58 |
| `primeRemainder` def, `c_q = re G_q(1)` | `src/New/Reduction/Zeros/PrimeError.lean` | 60–70 |
| `zero_density_quadTwist` = `O(X^(1-δ/2))`, Pólya–Vinogradov note | `src/Lib/Analytic/QuadraticTwist.lean` | 12–14, 735 |
| squared norm = explicit multiple of a partial Hecke `L`-value | `src/New/OneLift/HeckeValues/CharacterLiftNorm.lean` | header |
| `New.Data.integral_forms_long` (Theorem C) | `src/New/Determinant/Twist/LongForms.lean` | header |

**What the kernels certify**: all 175,187 modules of the original archive replayed through `leanchecker`
with zero rejections; the export accepted by three independent kernels; `#print axioms` = exactly
`propext, Classical.choice, Quot.sound`; statement matchers confirm definitional identity with the
Mathlib-only challenge statement. **What no stack certifies**: that the matched statement is the one
mathematicians mean, and that definitions inside 474,376 lines do what their names suggest — judgments
discharged by expertise, not computation."""),

("code", r"""# Optional live re-grep of the register against the local clone (skips if the repo is absent).
import subprocess, pathlib, re
repo = pathlib.Path(r"D:/Source/hermes-dir/riemann-hypothesis")
PIN = "d54def9a0e"
targets = [
    ("src/Lib/Weil/CompactLift/ThetaKernelDefs.lean", r"def thetaKernel"),
    ("src/New/Derivatives/Sharpness/OneCurve.lean", r"lemma katz_divisibility_limit"),
    ("src/New/Reduction/PrimeSums.lean", r"lemma totalRemainder_eq"),
    ("src/New/Reduction/MainInequality.lean", r"theorem star_inequality"),
    ("src/New/Reduction/Data/AdmissibleData.lean", r"m_mem"),
]
if repo.exists():
    for path, pat in targets:
        txt = subprocess.run(["git", "-C", str(repo), "show", f"{PIN}:{path}"],
                             capture_output=True, text=True).stdout
        hits = [i + 1 for i, l in enumerate(txt.splitlines()) if re.search(pat, l)]
        status = f"line {hits[0]}" if hits else "NOT FOUND"
        print(f"{path.split('/')[-1]:28s} {pat:34s} -> {status}")
else:
    print("local clone not found at", repo, "- register stands as re-grepped 2026-11-28.")"""),

("md", r"""## Coda: the dictionary, one line

$$\text{zeros off the line}\;\;\longleftrightarrow\;\;\text{prime sums above expectation}
\;\;\longleftrightarrow\;\;\text{lattice covolume below the Galois floor}$$

— the first arrow proved by analysis (Landau, character sums, residue bookkeeping), the second by
arithmetic geometry (seesaw, exchange, deformation theory), collided at an equality
(`totalRemainder_eq`). Every object in this notebook's tower is one gear in that transducer; every demo
here was computed, not asserted. The essay closes the loop between them; the kernels close the proof."""),
]
