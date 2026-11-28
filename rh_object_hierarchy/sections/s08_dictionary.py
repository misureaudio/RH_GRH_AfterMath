TITLE = "Layer 7 — The dictionary: profit and loss per derivative (essay §8)"

CELLS = [
("md", r"""Fix a derivative (jet) order $j$. Three amounts are booked:

* **archimedean cost** $\mathrm{jetSize}(j) = \log j! + j\log(M/\Omega_E)$,
  $\Omega_E = \exp(\gamma_{EM}-\Re L'/L(1,\chi_K))\cdot 2\pi/\mathrm{rd}_E$ — the Arakelov norm of the
  $j$-th jet; for the applied reader, *the conditioning constant of differentiation at infinity*;
* **$p$-adic profit** $\mathrm{primeSum}(\cdot) = \sum_{n\le a}\Lambda_K(n)(\cdot)$ over the
  von-Mangoldt-weighted progression data, $\Lambda_K = \Lambda(1-\chi_K)$ concentrating on inert primes;
* **direction amount** $\sum_\tau(\mathrm{jetSize}(\kappa(\tau))-\mathrm{primeSum}(\kappa(\tau),\tau))$,
  and the **main amount** is $m\,k$ times it.

> **Archive anchor** (`New/Reduction/ShortAndEnough.lean:185-188`, verbatim):
> "`main = D.mainAmount` is `m k ∑_τ (s_∞(κ(τ)) - s_fin(κ(τ), τ))`, summed over all infinite places `τ`,
> where `k = D.k` is the rank of the source, `κ` the weight, `s_∞ = D.jetSize` the size of a derivative
> of given order and `s_fin = D.primeSum` the prime sum for its divisibility."""),

("code", r"""import math
# jetSize at toy numbers, with OMEGA computed from L'/L(1, chi_-7). Measured 2026-11-28:
# L'/L(1) = 0.015632 (conditionally convergent series, N = 4e6), so Omega_K ~= 4.16.
Nmax = 4_000_000
chi = lambda n: chi_K(n)
L1 = math.pi / math.sqrt(7)                      # class number formula, verified last section
Lp1 = dirichlet_Lprime_series(chi, 1.0, Nmax) / L1
gamma_EM = 0.5772156649015329
rdK = math.sqrt(7)                               # root discriminant of K = Q(sqrt(-7))
Omega = math.exp(gamma_EM - Lp1) * 2 * math.pi / rdK
print(f"L'/L(1, chi_-7) = {Lp1:.6f},  Omega_K = {Omega:.4f}")
assert 0.0150 < Lp1 < 0.0163 and 4.15 < Omega < 4.18
def jetSize(j, M=143):                           # toy level M = p0*p1 = 11*13
    return math.lgamma(j + 1) + j * math.log(M / Omega)
d10 = jetSize(10) - jetSize(9)
assert abs(d10 - (math.log(10) + math.log(143/Omega))) < 1e-12
print(f"jetSize(20) = {jetSize(20):.2f}; marginal cost jetSize(10)-jetSize(9) = log 10 + log(M/Omega)"
      f" = {d10:.4f}")
print("measured: the archimedean cost grows like log(j!) + j log(M/Omega) - differentiation is EXPENSIVE")
print("at infinity; the p-adic side must buy it back. That's the arbitrage.")"""),

("md", r"""## The prime remainder $R_q(x)$ and the exact dictionary

$$R_q(x) = \sum_{n\le x}\lambda(n)\Bigl(\frac1n-\frac1x\Bigr) - \frac{\log x}{\varphi(q)} - c_q,
\qquad \lambda(n) = \Lambda(n)\,(1-\chi_K(n))\ \text{on } n\equiv 1 \bmod q,$$

> **Archive anchor** (`New/Reduction/Zeros/PrimeError.lean:64-70`, docstring, verbatim): "The remainder
> `R_q(x) = sum_{n <= x} lambda(n) (1/n - 1/x) - log x / phi(q) - c_q`, with `lambda =
> lambdaKResidueClass d q` and `c_q = re G_q(1)`". And (`Reduction/PrimeSums.lean:178-183`): "The total
> remainder `∑_{τ ∈ Φ_a} (D.primeSum a τ - D.mainPrimeSum)` is `a (#Φ_b (R_{q₀}(x) - R_{q₀}(x₁)) +
> #Φ_a R₁(x₁))`" — `totalRemainder_eq`, an **equality of finite sums with no error term anywhere**.
> The geometric divisibility and the prime-counting are the same numbers read in two languages."""),

("code", r"""import numpy as np, math
# FULL reproduction of the worked example (essay / architecture essay SS3): d = 7, q = 16.
# Measured 2026-11-28; essay values quoted in comments.
rows = [(17, 'prime'), (49, '7^2'), (81, '3^4'), (97, 'prime'), (113, 'prime'), (193, 'prime')]
want = {17: 5.6664, 49: 1.9459, 81: 0.0, 97: 9.1494, 113: 0.0, 193: 0.0}
print(f"{'n':>5} {'type':6} {'chi_7(n)':>8} {'lambda(n)':>10}")
for n, typ in rows:
    assert abs(lambda_K(n) - want[n]) < 5e-5
    print(f"{n:>5} {typ:6} {chi_K(n):>8} {lambda_K(n):>10.4f}")
lam = lambda_table(N=4000)
cum1 = np.cumsum(lam / np.arange(1, 4001)); cum = np.cumsum(lam)
S50, S3200 = smooth_S(50, cum1, cum), smooth_S(3200, cum1, cum)
assert abs(S50 - 0.2208) < 5e-5 and abs(S3200 - 0.7329) < 5e-5
xs = np.arange(200, 3201)
dev = np.array([smooth_S(x, cum1, cum) - math.log(x)/8 for x in xs])
print(f"S(50) = {S50:.4f} (essay 0.2208)   S(3200) = {S3200:.4f} (essay 0.7329)")
print(f"deviation S(x) - log x/8 on [200,3200]: mean {dev.mean():.4f}, "
      f"min {dev.min():.4f}, max {dev.max():.4f}  (essay: -0.278 +- 0.008)")
assert abs(dev.mean() + 0.2813) < 2e-3 and abs(dev.min() + 0.2887) < 2e-3 and abs(dev.max() + 0.2760) < 2e-3
print('measured: the smoothed sum minus its main term is CONSTANT to within its drift - exactly')
print('R_q(x) = O_eps(x^-1/2+eps) at work (the constant is -c_q).')
# Pole side: residue factor 1/(phi(q) rho (1-rho)) at the first zeta zero. NOTE phi(16) = 8, not 16!
rho = 0.5 + 14.134729j
zfac = 1 / (8 * rho * (1 - rho))
assert abs(abs(zfac) - 6.2487e-4) < 1e-7 and abs(np.angle(zfac)) < 1e-9
print(f"residue factor at rho = 1/2 + 14.1347i: |{abs(zfac):.4e}|, arg 0 (essay: 6.25e-4)")
print("For zeros ON the line rho(1-rho) = 1/4 + gamma^2 is REAL, conjugate pairs add real parts.")
print("Landau does not care that the amplitude is small: a singularity is QUALITATIVE.")"""),

("code", r"""import numpy as np
# What the weight sees, structurally (n <= 10^4): lambda(n) != 0 forces chi(n) = -1 (inert) with ODD
# exponent, or 7 | n (ramified). Even powers of inert primes are invisible - chi is completely
# multiplicative: chi(3^4) = chi(3)^4 = +1, so 81 = 3^4 is skipped for that subtler reason.
bad = []
for n in range(2, 10_001):
    if lambda_K(n) != 0.0:
        c = chi_K(n)
        if not (c == -1 or n % 7 == 0):
            bad.append(n)
assert bad == []
print("measured: support(lambda) subset {odd powers of inert primes} ∪ {ramified powers}, n <= 10^4.")"""),

("md", r"""## Landau's theorem, and positivity manufactured by frequency alignment

**Landau (1905):** a Dirichlet series with real coefficients, convergent for $\Re s>\sigma_c$ and with
$a_n\ge0$ eventually, has a **singularity at $\sigma_c$** — positivity converts local regularity into
global contradiction. The archive's criterion (`Zeros/Criterion.lean`) derives: *if* the remainder obeys
the one-sided bound $R_q(x)\le A\,x^{\beta-1}$ uniformly over the admissible $d$'s, *then* no $L(s,\psi)$
has a zero with $\Re s>\beta$. The classical trick of multiplying coefficients by $1+\Re\,n^{-i\gamma}$
to force a **real** singularity at the zero's real part is what the next cell makes visible.

> **Archive anchor** (`Lib/Analytic/QuadraticTwist.lean`, header, verbatim):
> "`zero_density_quadTwist`: there are `O(X ^ (1 - δ / 2))` bad primes up to `X`. Such a count also
> follows from the large sieve inequality for real characters; the proof here needs only the
> Pólya–Vinogradov inequality, because theta series keep all sums short." — the hypothesis that the
> needed twist exists is **proved in-archive**, not assumed."""),

("code", r"""import numpy as np
# Manufactured positivity: f(s) = sum_n (1 + cos(gamma log n)) n^-s has NONNEGATIVE coefficients and
# a singularity at s = 1 (it is zeta(s) + Re zeta(s + i gamma)). Partial sums show the divergence.
gam = 14.134729
n = np.arange(1, 1_000_001, dtype=np.float64)
w = 1 + np.cos(gam * np.log(n))                   # >= 0: the coefficients are nonnegative
assert w.min() >= 0.0
S1 = np.sum(w / n)                                # s = 1: diverges like log N + Re zeta(1+i gamma)
S15 = np.sum(w / n**1.5)                          # s = 1.5: converges
print(f"partial sums to N = 1e6:  f(1) = {S1:.2f}   f(1.5) = {S15:.4f}   ratio = {S1/S15:.2f}")
assert 4.0 < S1/S15 < 6.0                          # measured 4.68 on 2026-11-28
print("measured: same series, two abscissae - at s=1 it grows like log N (singularity), at s=1.5 it")
print("converges. Positivity + Landau = a zero detected as a singularity that must not be there.")"""),
]
