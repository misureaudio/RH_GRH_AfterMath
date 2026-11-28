TITLE = "Layer 2 — The theta series: one object, three readings (essay §3)"

CELLS = [
("md", r"""For a lattice $(\Lambda,Q)$ the **theta series** is $\theta_\Lambda(z)=\sum_{\lambda\in\Lambda}
e^{2\pi i z\,Q(\lambda)}$; the coefficient of $e^{2\pi i z m}$ counts representations of $m$ by $Q$.
Analytically one often uses $\theta_\Lambda(it)=\sum_\lambda e^{-2\pi t Q(\lambda)}$ — the
Gaussian-smoothed lattice sum of **Ewald summation**. In the definite setting the role of $\theta$ is played
by a function on class sets whose values are weighted lattice-point counts: *integers up to a fixed
normalization*. That one sentence licenses **three readings** of the same array of numbers:

1. **automorphic**: a function on $X$ with prescribed transformation laws;
2. **generating function**: expand as a power series, read coefficients (layer 3 — jets);
3. **$p$-adic**: expand in a local coordinate at a prime (layer 6 — formal groups).

The theorem the archive proves is a consistency statement among the three readings."""),

("code", r"""import numpy as np
# Theta coefficients by brute force. Measured 2026-11-28.
a1 = theta_coeffs('A1', 12)     # sum q^{n^2}
a2 = theta_coeffs('A2', 10)     # x^2 + x y + y^2
e8 = theta_coeffs('E8', 5)      # = Eisenstein E4: 240 * sigma_3(m)
print("theta_A1 m=0..12:", a1)
print("theta_A2 m=0..10:", a2)
print("theta_E8 m=0..5 :", e8)
assert a2[1:11] == [6, 0, 6, 6, 0, 0, 12, 0, 6, 0]
assert e8[1:]  == [240, 2160, 6720, 17520, 30240]
print("measured: A2 represents m=1,3,4,7,9 (and not 2,5,6,8,10); E8 = 240*sigma_3 exactly.")"""),

("code", r"""# Reading 1 (automorphic): modular transformation E4(2i) = 2^{-4} E4(i/2).
# Measured 2026-11-28: both sides 1.000836988..., relative error 2.2e-16.
lhs, rhs = e4_q(2.0), 2**-4 * e4_q(0.5)
rel = abs(lhs - rhs) / abs(lhs)
print(f"E4(2i) = {lhs:.9f}   2^-4 E4(i/2) = {rhs:.9f}   rel err = {rel:.2e}")
assert rel < 1e-12
# Gaussian smoothing / Poisson (Ewald): phi(t) = sum_n e^{-pi t n^2} satisfies phi(t) = t^{-1/2} phi(1/t).
def phi(t, R=40):
    return sum(np.exp(-np.pi * t * n * n) for n in range(-R, R + 1))
for t in (2.0, 5.0):
    err = abs(phi(t) - t**-0.5 * phi(1/t))
    assert err < 1e-9
    print(f"phi({t}) = {phi(t):.10f}, t^-1/2 phi(1/t) = {t**-0.5*phi(1/t):.10f}, err {err:.2e}")
print("measured: transformation laws hold numerically - the 'automorphic reading' is checkable.")"""),

("code", r"""# Reading 3 (p-adic, toy): the Frobenius congruence. Over F_3, the cube of theta_A1's q-expansion
# equals theta_A1(q^3) - the 'freshman's dream' that the archive's header states for real:
#   "theta(pi_p z) / theta(z)^q_p is 1 modulo pi_p in O[[y]]"  (FormalGroup/FrobeniusCongruence.lean)
from collections import Counter
N = 120
th = Counter()
for k in range(-int(N**0.5) - 1, int(N**0.5) + 2):
    th[k * k] += 1
def mulmod(A, B):
    out = Counter()
    for i, ai in A.items():
        for j, bj in B.items():
            if i + j <= N:
                out[i + j] = (out[i + j] + ai * bj) % 3
    return out
p1 = {i: c % 3 for i, c in th.items() if c % 3}
cube = mulmod(mulmod(p1, p1), p1)
theta_q3 = {3*i: c % 3 for i, c in th.items() if c % 3 and 3*i <= N}   # cube is truncated at N
assert all(cube.get(k, 0) == v for k, v in theta_q3.items())
assert all(v == 0 for k, v in cube.items() if k not in theta_q3)
print(f"measured: theta_A1(q)^3 == theta_A1(q^3) mod 3 up to degree {N}: True - differentiation at the")
print("special degrees q_p^j will coincide with Frobenius; that coincidence is Layer 6's engine.")"""),

("md", r"""> **Archive anchor** (`Lib/Weil/CompactLift/ThetaKernelDefs.lean`, `thetaKernel` docstring, verbatim):
> "Its matrix is `schurJet κ (jetSeries _ c f)`: the jets along `schur κ` of the Taylor series of the
> theta function of `f`, with derivatives scaled by `c`."
> The composite `jetSeries` → `schurJet` → `Matrix.toLin'` (essay §4) is the object built in reading 2 —
> the next section."""),
]
