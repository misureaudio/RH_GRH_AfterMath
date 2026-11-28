TITLE = "Layer 5 — Invariants of the lifted lattice: index, covolume, divisibility, L-values (essay §6)"

CELLS = [
("md", r"""The lifted object is a lattice $\Lambda'$, and the proof reads four numbers off it. For
$\Lambda\subseteq\Lambda'$ in a common real vector space: the **index** $[\Lambda':\Lambda]$ is the
determinant of the inclusion basis matrix; the **covolumes** satisfy
$\mathrm{covol}(\Lambda) = [\Lambda':\Lambda]\cdot\mathrm{covol}(\Lambda')$. An endomorphism $A$ is
**divisible by** $\ell^g$ if $A(\Lambda)\subseteq\ell^g\Lambda$; the maximal such $g$ is the divisibility
exponent, and the archive proves the composite lift maps integral source forms to forms divisible by
$\prod_\ell \ell^{g_\ell}$ with $g_\ell = \lfloor \mathrm{gain}(\ell)-\mathrm{err}(\ell)\rfloor$. The
**spanning certificate** is the tight frame of layer 1: the frame identity turns "the image spans" into
"a frame operator is close to the identity", bounded by a second-moment computation
(Gram deviation $\le b^{-12}D_X$ in Hilbert-Schmidt norm)."""),

("code", r"""import numpy as np
# Index and covolume, measured 2026-11-28: Lambda = <(2,0),(1,2)> has index 4 in Z^2.
A = np.array([[2, 0], [1, 2]])
idx = round(np.linalg.det(A))
assert idx == 4
covol = abs(np.linalg.det(A))            # covol(Lambda) = |det basis|, covol(Z^2)=1
assert covol == idx                      # covol(Lambda) = [Z^2 : Lambda] * covol(Z^2)
print(f"index [Z^2 : Lambda] = {idx}; covolume multiplicativity along the chain holds.")
# Divisibility exponent: largest g with A/g integral.
def div_exp(M, ell):
    g = 0
    M = M.copy()
    while np.all((M % ell) == 0):
        M = M // ell
        g += 1
    return g
assert div_exp(np.array([[4, 2], [0, 8]]), 2) == 1
assert div_exp(np.array([[8, 0], [0, 16]]), 2) == 3
print("measured: g_2([[4,2],[0,8]]) = 1, g_2([[8,0],[0,16]]) = 3 - the exponent the lift 'earns'.")
# Short vectors of E8: minimal norm^2 = 2, attained 240 times (the frame reservoir).
E8 = [x for x in ((a, b, c, d, e, f, g_, h) for a in (-1, 0, 1) for b in (-1, 0, 1)
        for c in (-1, 0, 1) for d in (-1, 0, 1) for e in (-1, 0, 1) for f in (-1, 0, 1)
        for g_ in (-1, 0, 1) for h in (-1, 0, 1)) if sum(x) % 2 == 0]
E8 += [tuple(0.5*s for s in sg) for sg in ((a, b, c, d, e, f, g_, h) for a in (-1, 1)
        for b in (-1, 1) for c in (-1, 1) for d in (-1, 1) for e in (-1, 1) for f in (-1, 1)
        for g_ in (-1, 1) for h in (-1, 1)) if (sum(sg) // 2) % 2 == 0]
nrm = sorted(round(sum(v*v for v in x), 6) for x in E8)
short = sum(1 for v in nrm if abs(v - 2) < 1e-9)
assert nrm[1] == 2 and short == 240
print(f"measured: E8 shortest norm^2 = {nrm[1]}, attained {short} times (112 +-1-type + 128 half-integral).")"""),

("md", r"""## Partial Hecke $L$-values at integer points

A ray-class character $\psi$ on $\mathcal{O}_E$ gives $L_S(s,\psi)=\prod_{\mathfrak{p}\in S}
(1-\psi(\mathfrak{p})N\mathfrak{p}^{-s})^{-1}$. The "central values" of the definite theory are values at
**integer points $z$ with $2z\ge4$** — deep inside the absolute-convergence region: each value is a
rapidly convergent Euler product, no factor vanishes, and nonvanishing is the estimate
$|L_S(z,\psi)-1|<1$. The norm of a lifted form is then an explicit multiple of such a value —
*no analytic continuation anywhere*.

> **Archive anchor** (`New/OneLift/HeckeValues/CharacterLiftNorm.lean`, header, verbatim):
> "For even rank `2 k >= 4` its squared norm is an explicit multiple of the value at `k` of the partial
> Hecke `L`-function of `X.u1Char^-1`, where `X.u1Char` is the character of the data."
> And (`New/Determinant/Twist/LongForms.lean`, header): "The main result `New.Data.integral_forms_long`
> bounds from below the covolume plus twice the index of a family of target forms that spans almost all
> of the target." """),

("code", r"""import numpy as np, math
# L(2, chi_-7): Euler product vs Dirichlet series. Measured 2026-11-28: 1.151926 vs 1.151925.
chi = lambda n: chi_K(n)
L2e = euler_product_L(chi, 2.0, 20000)
L2s = dirichlet_L_series(chi, 2.0, 200000)
print(f"Euler {L2e:.6f}   series {L2s:.6f}   |L-1| = {L2e-1:.3f}")
assert abs(L2e - L2s) < 1e-5
assert abs(L2e - 1.151926) < 5e-6
assert abs(L2e - 1) < 1                      # the archive's nonvanishing shape, verified
# Convergence of partial Euler products toward L(2):
pm = [50, 200, 800, 3200, 20000]
vals = [abs(euler_product_L(chi, 2.0, m) - 1) for m in pm]
import matplotlib.pyplot as plt
plt.figure(figsize=(5.2, 3.0))
plt.semilogx(pm, vals, 'o-')
plt.axhline(1.0, color='r', ls='--', label='|L-1| = 1 (nonvanishing bound)')
plt.xlabel('primes used'); plt.ylabel('|L_S(2, chi_-7) - 1|'); plt.legend(fontsize=8)
plt.title('an integral point: absolute convergence, no factor vanishes')
plt.tight_layout(); plt.show()
# The class number formula anchor: L(1, chi_-7) = 2 pi h / (w sqrt 7) = pi/sqrt7 (h=1, w=2).
L1 = dirichlet_L_series(chi, 1.0, 2_000_000)
assert abs(L1 - math.pi/math.sqrt(7)) < 1e-4
print(f"measured: L(2) = {L2e:.6f}, |L-1| = {L2e-1:.3f} < 1; L(1) = {L1:.5f} = pi/sqrt7 = {math.pi/math.sqrt(7):.5f}")"""),
]
