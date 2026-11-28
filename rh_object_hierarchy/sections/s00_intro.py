TITLE = "The Tower of Objects — a runnable companion guide"

CELLS = [
("md", r"""This notebook is the **executable companion** to
*The Tower of Objects: A Definition-First Guide to the Algebraic Machinery of the Lean Riemann Hypothesis Formalization*
(`docs/RH_Lean_Object_Hierarchy_for_Applied_Mathematics_v1.md`), itself a companion to
*The Architecture of a Formal Proof of the Riemann Hypothesis* (v6.1).

The essay builds, layer by layer, the objects the Alpöge–Claude Lean formalization of RH/GRH
(`leanprover-community/riemann-hypothesis`, pinned commit `d54def9a0e`) constructs. Here every layer
comes with a **toy you can run**: the same object at a size a laptop can compute, with assertions on
concrete measured values.

> **Epistemics, once and for all.** The Lean archive is the authority on *what is proved*; the kernels
> (§1 of the Architecture essay) certify deduction, and statement matchers certify identity.
> This notebook does **not** re-verify any Lean proof. Its computations are *classical mathematics at
> toy size*, chosen to make each object's behavior visible: splitting of primes, theta coefficients,
> Hasse–Schmidt derivatives, double cosets, formal groups, Euler products, the prime-sum remainder
> $R_q(x)$. Where the archive's own header text is quoted, it is quoted verbatim from the pinned
> commit; the quotes document what the files say they prove. Toy ≠ theorem: the notebook never lets
> a picture masquerade as a proof."""),

("md", r"""## The tower at a glance

| layer | essay § | object | toy computed in this notebook | archive anchor (identifier) |
|---|---|---|---|---|
| 0 | §1 | ground data: $d$, $K$, $q_0$, $E$, weights | splitting table for $K=\mathbb{Q}(\sqrt{-7})$; $18480$; $\mathbb{Q}(\zeta_5)$ real subfield | `Data/AdmissibleData.lean` `m_mem` |
| 1 | §2 | lattices, class sets, tight frames | class numbers $h(-7)=1,h(-15)=2,h(-23)=3$; $B\backslash\mathrm{GL}_2(\mathbb{F}_3)/B$; frame operators $4I,2I$ | `Vacuum/ShortVectors.lean` |
| 2 | §3 | theta series, three readings | $\theta_{A_1},\theta_{A_2},\theta_{E_8}$ coefficients; modularity $E_4(2i)=2^{-4}E_4(i/2)$; Frobenius toy $\theta^3\equiv\theta(q^3)\bmod 3$ | `CompactLift/ThetaKernelDefs.lean` |
| 3 | §4 | jets, Hasse–Schmidt, Schur pieces | translation identity; Legendre $v_p(n!)$; hook/Weyl dims; symmetry-adapted filters | `thetaKernel` = `schurJet ∘ jetSeries` |
| 4 | §5 | theta lift as finite kernel | $4\times4$ kernel lift on $\mathbb{P}^1(\mathbb{F}_3)$; seesaw-as-Parseval | `DefiniteThetaLift.lean` `New.exists_lift_ofAlgForm_eq_smul` |
| 5 | §6 | index, covolume, divisibility, $L$-values | index 4 chain; 240 short E8 vectors; $L(2,\chi_{-7})=1.1519$, $\lvert L-1\rvert<1$ | `CharacterLiftNorm.lean`, `Determinant/Twist/LongForms.lean` |
| 6 | §7 | formal groups, Katz ceiling | $[3](T)$ for $y^2=x^3+x$ over $\mathbb{F}_3$ → height 2; $\gamma_p=\frac1{p-1}-\frac1{e(q_p-1)}$; Fekete | `Sharpness/OneCurve.lean` `katz_divisibility_limit` |
| 7 | §8 | the dictionary | full reproduction of the $d=7,q=16$ worked example; Landau demo | `Reduction/PrimeSums.lean` `totalRemainder_eq` |
| 8 | §9 | the sandwich | the squeeze algebra $m\,\mathrm{rem}\le f\,a\log^5 b$ | `Reduction/MainInequality.lean` `star_inequality` |"""),

("code", r"""# Environment. Standing rule: this notebook must run on the workspace venv kernel.
import sys, math, platform
import numpy as np, sympy as sp
print("python :", sys.executable)
print("version:", platform.python_version())
assert ".venv" in sys.executable.lower(), "kernel is NOT the workspace .venv!"
import matplotlib
print("matplotlib backend:", matplotlib.get_backend())
from rh_helpers import *
print("rh_helpers loaded.")"""),
]
