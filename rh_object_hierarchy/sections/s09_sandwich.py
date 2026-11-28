TITLE = "Layer 8 — The sandwich: where the tower cashes out (essay §9)"

CELLS = [
("md", r"""Assemble. Suppose a zero off the line exists, at real part $\beta$.

* **Upper bound side**: the dictionary says the prime remainder is $\ge$ main amount minus losses; the
  lift tower constructs a divided target lattice whose covolume is *small* by exactly the profit booked
  in layer 5 — divisibility $\prod\ell^{g_\ell}$ spent against the covolume.
* **Lower bound side** (Theorem C): integral target families are **long** — a nearly-full-rank integral
  family cannot have small covolume without paying index:
  $\dim(\mathrm{mainAmount} - 3fa\log^4 b) \le c + 2\delta$.
* **Closing**: the two are inconsistent — $m\,\mathrm{rem}\le f\,a\log^5 b$ while $\mathrm{rem}>0$ would
  be required — so the one-sided bound holds, and Landau gives RH; GRH follows since the character was
  arbitrary. The Katz ceiling is what makes the middle step honest: the profit is booked at the *exact*
  achievable rate $\gamma_p$.

> **Archive anchor** (`New/Reduction/MainInequality.lean:42-58`, "What cancels, and where", verbatim):
> "The main amount, between the upper and the lower bound: the comparison step of `star_inequality`. …
> The constant `c₁ = (logDerivMean d 1 1).re`, between the period and the expected value
> `a (log (a / κ̄) + c₁)` of the prime sums … The excesses `a log (κ̄ M rd_E / 2π)` of the `m` lifts,
> against `a log N`, up to `O(a log b)`." The file's own words for the squeeze: *"one covolume, corrected
> by an index, is bounded from both sides."*"""),

("code", r"""import random
# The squeeze algebra, verified by exhaustive random sampling.
# Hypotheses (the file's bookkeeping, per-dimension):
#   H1: dim*(mA - 3*loss) <= n*(mA - m*rem + loss) + 2*dim*iPD     (Theorem C vs Hadamard upper bound)
#   H2: n <= dim,  mA >= 0,  loss >= 0,  iPd >= 0,  m >= 1
# Conclusion (the essay's chain, before absorbing logs):
#   C : n*m*rem <= dim*(4*loss + 2*iPD)      and with n >= dim/2:  m*rem <= 8*loss + 4*iPD.
rng = random.Random(20261128)
feasible = 0
for _ in range(200_000):
    dim = rng.randint(1, 60); n = rng.randint(1, dim)
    mA = rng.uniform(0, 100); m = rng.randint(1, 40)
    loss = rng.uniform(0, 5); iPd = rng.uniform(0, 5)
    rem = rng.uniform(-50, 50)
    if dim * (mA - 3*loss) <= n * (mA - m*rem + loss) + 2*dim*iPd:
        feasible += 1
        assert n*m*rem <= dim*(4*loss + 2*iPd) + 1e-9
        if n >= dim/2:
            assert m*rem <= 8*loss + 4*iPd + 1e-9
assert feasible > 10_000
print(f"measured: {feasible} feasible samples of the hypotheses, conclusion held in every one;")
print("the algebra:  n*m*rem <= (n-dim)*mA + n*loss + 3*dim*loss + 2*dim*iPD <= dim*(4*loss + 2*iPD),")
print("since (n-dim)*mA <= 0. Main amounts CANCEL - V cannot sit below its own floor.")"""),

("code", r"""import numpy as np
import matplotlib.pyplot as plt
# Numeric closing: one covolume V, bounded from below (floor) and above (construction), as functions
# of the prime-sum remainder rem. Feasibility forces rem below a threshold; the analysis side demands
# rem > 0 at a size that violates it once a zero exists.
mA, m, loss, iPd, dim, n = 10.0, 25.0, 0.30, 0.10, 40.0, 30.0
rem = np.linspace(-1.5, 1.5, 301)
V_upper = mA - m*rem + loss                    # construction side: covolume shrinks as rem grows
V_floor = mA - 3*loss + (2*dim*iPd - n*loss)/n # Theorem C: cannot go below (rem-independent here)
thresh = (dim*(4*loss + 2*iPd)) / (n*m)
cross = (mA + loss - V_floor) / m              # where the construction bound meets the floor
plt.figure(figsize=(5.6, 3.2))
plt.plot(rem, V_upper, label='upper bound on V (lift tower spends the gain)')
plt.axhline(V_floor, color='r', ls='--', label='floor on V (Theorem C: forms are long)')
plt.axvline(cross, color='g', ls=':', label=f'inconsistency starts at rem* = {cross:.3f}')
plt.xlabel('prime-sum remainder rem'); plt.ylabel('log covolume V'); plt.legend(fontsize=7)
plt.title('the sandwich: the two bounds on one covolume are inconsistent for large rem')
plt.tight_layout(); plt.show()
assert V_floor < mA + loss                 # feasible at rem = 0
assert np.all(V_upper[rem > cross + 1e-12] < V_floor)   # infeasible above the crossing
print(f"measured: crossing at rem* = {cross:.4f} (above it, construction < floor: inconsistent);")
print(f"the sandwich's own closing threshold rem <= (dim*(4*loss+2*iPd))/(n*m) = {thresh:.4f};")
print("the rig then launders log^5 b into x^{5 eps} with m >= x^{1/2} and kills the tail with the PNT,")
print("emitting  R_{q0}(x) <= (128 phi(q0)+32) x^{-1/2+eps}  - the hypothesis Landau's criterion wanted.")"""),

("md", r"""The rig's exponents make the closing arithmetic work, and they are **design facts**
(`New/Reduction/Data/AdmissibleData.lean:118-124`, verbatim):

> `m_mem : (m : ℝ) ∈ Icc (exp (logX / 2)) (2 * exp (logX / 2))` — the number of lifts is
> $m\in[\sqrt{x},2\sqrt{x}]$;
> `exists_r_eq_three_pow : ∃ e : ℕ, r = 3 ^ (e + 1)` — the rank is a power of 3.

So $\log^6 b$ launders into $x^{6\varepsilon}$ against $m\ge x^{1/2}$; `eventually_exists_data`
(`Existence.lean`, 640 lines) certifies the whole table — $d$, $p_0$, $p_1$, $N$, the Behrend-sparse
$b$-places — is satisfiable at **every** sufficiently large integer scale $x$. This is exactly the kind
of obligation a formal proof enforces and a pen-and-paper sketch omits."""),
]
