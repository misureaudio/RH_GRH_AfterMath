TITLE = "Layer 6 — Formal groups, Frobenius, Fekete, and the Katz ceiling (essay §7)"

CELLS = [
("md", r"""A one-dimensional commutative **formal group** over a ring $R$ is a power series
$F(Y,Z)\in R[[Y,Z]]$ with $F(Y,0)=Y$, $F(Y,Z)=F(Z,Y)$, and associativity
$F(F(Y,Z),W)=F(Y,F(Z,W))$. Examples: $\hat{\mathbb{G}}_a = Y+Z$ (additive),
$\hat{\mathbb{G}}_m = Y+Z+YZ$ (multiplicative — write $1+F=(1+Y)(1+Z)$). Every algebraic group has a
formal group: the group law in a local coordinate at the identity. Iterating gives $[m](T)$; over a
$p$-adic ring $[p](T) = a_1T + a_2T^2 + \cdots$; if the first nonzero coefficient mod $p$ is $a_{p^h}$
the group has **height** $h$ ($\hat{\mathbb{G}}_a$: $\infty$; $\hat{\mathbb{G}}_m$: $1$; supersingular
elliptic curves: $2$)."""),

("code", r"""import sympy as sp
Y, Z, W = sp.symbols('Y Z W')
def trunc(e, n):
    terms = [t for t in sp.Add.make_args(sp.expand(e))
             if sp.Poly(t, Y, Z, W).total_degree() <= n]
    return sp.expand(sum(terms)) if terms else sp.Integer(0)
F = Y + Z + Y*Z
lhs = trunc(F.subs({Y: trunc(F.subs({Y: Y, Z: Z}), 6), Z: W}), 6)
rhs = trunc(F.subs({Y: Y, Z: trunc(F.subs({Y: Z, Z: W}), 6)}), 6)
assert sp.simplify(lhs - rhs) == 0
print("F = Y+Z+YZ is associative up to total degree 6 - a formal group law.")
# [3] on the multiplicative group: (1+T)^3 - 1 = 3T + 3T^2 + T^3; mod 3 only T^3 survives: height 1.
T = sp.symbols('T')
c = [(sp.expand((1+T)**3 - 1)).coeff(T, k) for k in range(4)]
print("[3](T) coefficients (T^1..T^3):", c[1:], " mod 3:", [int(x) % 3 for x in c[1:]])
assert [int(x) % 3 for x in c[1:]] == [0, 0, 1]
# additive: [3](T) = 3T == 0 mod 3 at every order: height infinity.
print("additive [3](T) = 3T = 0 mod 3: height = infinity.  multiplicative: height = 1.")"""),

("md", r"""## Height 2, computed

The case the archive needs: the theta series is expanded at the CM abelian variety attached to the
lattice — and the local model behaves like a **supersingular elliptic curve at $p=3$**, whose formal
group has height 2. We compute $[3](T)$ for $E: y^2 = x^3 + x$ over $\mathbb{F}_3$ from the chord-and-
tangent law, in the local parameter $t=-x/y$ (measured 2026-11-28 — the exact polynomial below is
computed, not quoted):""" ),

("code", r"""import sympy as sp
from fractions import Fraction
T = sp.symbols('T'); x = sp.symbols('x')
# local parameter: t = -x/y on y^2 = x^3 + x  =>  x = T^-2 + w with  w = -T^2 - T^2 w^2 (contracting)
N = 16
w = sp.Integer(0)
for _ in range(6):
    w = sp.expand((-T**2 - T**2*w**2).series(T, 0, N).removeO())
xT = T**-2 + w
# doubling and tripling in x-coordinates only (Y^2 = x^3+x eliminates y):
lam2 = (3*x**2 + 1)**2 / (4*(x**3 + x))
x2 = sp.simplify(lam2 - 2*x)
x3 = sp.simplify(lam2 + 2*(3*x**2+1)/(x2 - x) + 4*(x**3+x)/(x2 - x)**2 - x2 - x)
num, den = sp.fraction(sp.together(x3))
x3T = (sp.series(num.subs(x, xT), T, 0, 20).removeO() /
       sp.series(den.subs(x, xT), T, 0, 20).removeO())
R = sp.series(x3T/(x3T**2 + 1), T, 0, 16).removeO()      # = [3](T)^2 since t^2 = x/(x^2+1)
T3 = sp.expand(sp.series(3*T*sp.sqrt(sp.series(R/T**2, T, 0, 15).removeO()/9), T, 0, 16).removeO())
print("[3](T) =", T3)
assert T3 == 3*T - 96*T**5 + 2432*T**9 - 62976*T**13    # measured 2026-11-28, exact
def mod3(cf):
    f = Fraction(sp.nsimplify(cf))
    return (f.numerator * pow(f.denominator, -1, 3)) % 3
first_unit = min(k for k in range(1, 14) if mod3(T3.coeff(T, k)) != 0)
print(f"coefficients mod 3: 3T=0, T^5 coeff -96=0, T^9 coeff 2432=2 (unit) => first unit at T^9")
assert first_unit == 9 == 3**2
print("measured: [3](T) = 3T - 96T^5 + 2432T^9 - 62976T^13; first unit mod-3 coefficient at T^(3^2)")
print("=> HEIGHT 2, exactly as the essay's table (additive inf / multiplicative 1 / supersingular 2).")"""),

("md", r"""## Frobenius congruence and normal form (essay §7, verbatim archive headers)

> `New/Derivatives/FormalGroup/FrobeniusCongruence.lean`: "This file proves that `θ(π_p z) / θ(z) ^ q_p`
> is `1` modulo `π_p` in `𝒪[[y]]`. For `g = -log θ` it follows that `q_p g(z) - g(π_p z)` lies in
> `π_p 𝒪[[y]]`." — reducing mod $\mathfrak{p}$ turns the isogeny coordinate change into the $q_p$-power
> map, so at the **test degrees $n=q_p^{\,j}$ differentiation and Frobenius coincide** (we verified the
> toy $\theta^3\equiv\theta(q^3)\bmod 3$ in Layer 2).

> `New/Derivatives/Divisibility/NormalForm.lean`: "the couplings `Γ_e` and the normal form
> `F(ϖ z) = W exp (c_ϖ Ξ)` with `W` integral, `c_ϖ = ϖ ^ (p + 1) / p` and `Ξ = ∑_{e ∈ S} ∑_j λ_{e j}
> Γ_e ^ p ^ j`" — all $p$-adic content of the derivatives lives in finitely many *coupling* coordinates
> whose divisibility can be checked explicitly."""),

("md", r"""## Superadditivity and Fekete's lemma

For the class of integral series arising here, $m(n)=\min_g v(g^{(n)}(0))$ satisfies
$m(m'+n')\ge m(m')+m(n')$ modulo explicit carry corrections — **the group law forces the minimum
valuation to supergrow** — and **Fekete's lemma** (for a superadditive sequence, $a_n/n$ converges to
$\sup a_n/n$) identifies the exact slope along the Frobenius-exact degrees $n=q_p^{\,j}$. Fekete is the
subadditive dynamic-programming limit you already use for convergence rates."""),

("code", r"""# Fekete's lemma on the cleanest superadditive sequence: a(n) = floor(n log 2). Measured 2026-11-28.
g = math.log(2)
viol = [(m_, n_) for m_ in range(1, 200) for n_ in range(1, 200)
        if math.floor((m_+n_)*g) < math.floor(m_*g) + math.floor(n_*g)]
assert viol == []
slopes = [math.floor(n*g)/n for n in (10, 100, 1000, 5000)]
assert abs(slopes[-1] - g) < 2e-4
print("a(n)=floor(n log 2): 0 superadditivity violations up to 200x200; a(n)/n ->", g)
print("slopes at n=10,100,1000,5000:", [round(s, 6) for s in slopes], "= sup a_n/n (Fekete).")"""),

("code", r"""from fractions import Fraction
# The Katz ceiling. gamma_p = 1/(p-1) - rho_p, rho_p = 1/(e (q_p - 1)).  Measured 2026-11-28:
rows = []
for p, e, qp in [(3,1,9), (5,1,25), (13,1,169), (17,1,289), (7,2,7)]:
    rho = Fraction(1, e*(qp-1)); gam = Fraction(1, p-1) - rho
    rows.append((p, e, qp, rho, gam))
for p, e, qp, rho, gam in rows:
    print(f"p={p:2d} e={e} q_p={qp:3d}:  rho_p={str(rho):7s}  gamma_p = {str(gam):8s} = {float(gam):.6f}")
gam = {r[0]: r[4] for r in rows}
assert gam[3] == Fraction(3, 8) and float(gam[3]) == 3/(9-1)          # = p/(p^2-1), inert unramified
assert gam[5] == Fraction(5, 24) and gam[13] == Fraction(13, 168)
assert gam[7] == Fraction(1, 12) != Fraction(7, 48)                   # ramified: e=2 changes the law!
print("inert unramified (e=1, q_p=p^2): gamma_p = p/(p^2-1) - Katz's classical height-two bound exactly;")
print("ramified p=7 (e=2): gamma_7 = 1/12, NOT 7/48 - the closed form needs e=1.")
import matplotlib.pyplot as plt
ps = list(range(3, 41))
gi = [float(Fraction(p, p*p-1)) for p in ps]
plt.figure(figsize=(5.2, 3.0))
plt.plot(ps, gi, 'o-', label=r'$\gamma_p=\frac{p}{p^2-1}$ (inert)')
plt.plot(ps, [1/(p-1) for p in ps], '--', label=r'$1/(p-1)$ (the $1/(p-1)$ ceiling)')
plt.xlabel('p'); plt.ylabel('max valuation growth per derivative'); plt.legend(fontsize=8)
plt.title('the Katz rate ceiling: differentiating buys divisibility at exactly gamma_p')
plt.tight_layout(); plt.show()"""),

("code", r"""# The two-bound arithmetic from the reviewer thread (v0_r1 note, section 7.1). Measured 2026-11-28:
for p in (3, 5):
    n = p**4 - 1
    s = sum(n // p**j for j in range(1, 10, 2))          # sum over ODD j
    print(f"p={p}: sum_(j odd) floor((p^4-1)/p^j) = {s} = p^3+p-2;  Katz display p^3+p = {p**3+p}")
    assert s == p**3 + p - 2
print("Sitting below Katz's display at composite multiples is a property of THAT DISPLAY (sharp only at")
print("powers of p); 'can fail by one' is a statement about actual valuations. The claims are compatible.")"""),

("md", r"""> **Archive anchor** (`New/Derivatives/Sharpness/OneCurve.lean`, verbatim):
> "`New.CMLattice.katz_divisibility_limit`: for every `n` some `g ∈ 𝒪[[y]]` has `v(g⁽ⁿ⁾(0)) ≤ γ_p n`,
> where `γ_p = 1 / (p - 1) - ρ_p`." … "`varpiValuation d p` is `ρ_p = 1 / (e (q_p - 1))`, with `e` the
> ramification index" … "At inert primes the rate `γ_p` is that of Katz, Divisibilities, congruences, and
> Cartier duality."
> The ceiling is the **exchange rate**: differentiating an integer-valued theta function $p$-adically
> buys divisibility at *exactly* $\gamma_p$ per order, never more — which is what makes the profit booked
> on the sandwich's upper side honest."""),
]
