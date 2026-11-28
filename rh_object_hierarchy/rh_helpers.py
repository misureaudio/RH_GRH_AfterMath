"""Shared toy primitives for the RH object-hierarchy notebook.

Every function here is classical, elementary, and demo-level: it exists to make
the objects of `docs/RH_Lean_Object_Hierarchy_for_Applied_Mathematics_v1.md`
computable at toy size. Nothing in this module touches the Lean archive; the
archive remains the authority on what is proved.
"""
from __future__ import annotations
import math
from fractions import Fraction
from functools import reduce
import itertools
import numpy as np

# ---------------------------------------------------------------- valuations
def vp(n: int, p: int) -> int:
    """p-adic valuation of a nonzero integer."""
    n = int(n)
    assert n != 0
    v = 0
    n = abs(n)
    while n % p == 0:
        n //= p
        v += 1
    return v

def vp_frac(x, p: int) -> int:
    """p-adic valuation of a rational (Fraction/int/float-free)."""
    f = Fraction(x)
    return vp(f.numerator, p) - vp(f.denominator, p)

def padic_abs(x, p: int) -> float:
    return float(p) ** (-vp_frac(x, p))

# ---------------------------------------------------------------- characters
def legendre(a: int, p: int) -> int:
    """Legendre symbol (a/p), p an odd prime."""
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def kronecker(a: int, n: int) -> int:
    """Kronecker symbol (a/n), full integer n."""
    if n == 0:
        return 1 if abs(a) == 1 else 0
    if n < 0:
        return ((-1) if a < 0 else 1) * kronecker(a, -n)
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    r = 1
    if v:
        a2 = a % 8
        r *= {1: 1, 3: -1, 5: -1, 7: 1}[a2] ** v
    for p in _primes_up_to(n):
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e and e % 2 == 1:
            r *= legendre(a, p)   # (a/p) directly; no reciprocity flip needed
    return r

def _primes_up_to(m: int):
    if m < 2:
        return []
    sieve = bytearray([1]) * (m + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(m**0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(2, m + 1) if sieve[i]]

def is_prime(m: int) -> bool:
    if m < 2:
        return False
    for f in range(2, int(math.isqrt(m)) + 1):
        if m % f == 0:
            return False
    return True

def chi_K(n: int, d: int = 7) -> int:
    """The quadratic character of Q(sqrt(-d)) at n, for d = 7: chi(n) = (n mod 7 / 7).
    (Valid for d = 7 since -7 = 1 mod 4 and 2 is a square mod 7.)"""
    assert d == 7
    return legendre(n % 7, 7)

def splitting(p: int, d: int = 7) -> str:
    """'split' | 'inert' | 'ramified' of the prime p in Q(sqrt(-d)), d=7."""
    if p == d:
        return "ramified"
    return "split" if kronecker(-d, p) == 1 else "inert"

# ------------------------------------------------------------ von Mangoldt
def von_mangoldt(n: int) -> float:
    n = int(n)
    if n < 2:
        return 0.0
    for f in range(2, math.isqrt(n) + 1):
        if n % f == 0:
            t = n
            k = 0
            while t % f == 0:
                t //= f
                k += 1
            return math.log(f) if t == 1 else 0.0
    return math.log(n)

def lambda_K(n: int, q: int = 16, d: int = 7) -> float:
    """lambda(n) = Lambda(n) (1 - chi_K(n)) on n = 1 mod q, 0 elsewhere."""
    if n % q != 1:
        return 0.0
    v = von_mangoldt(n)
    if v == 0.0:
        return 0.0
    return v * (1 - chi_K(n, d))

def lambda_table(q: int = 16, d: int = 7, N: int = 4000):
    """Vectorized lambda(n) for n = 1..N."""
    n = np.arange(1, N + 1, dtype=np.int64)
    lam = np.array([von_mangoldt(k) for k in range(1, N + 1)])
    chi = np.array([chi_K(k, d) for k in range(1, N + 1)])
    out = lam * (1.0 - chi)
    out[n % q != 1] = 0.0
    return out

def smooth_S(x: float, lam_cum1, lam_cum, d: int = 7, q: int = 16) -> float:
    """S(x) = sum_{n<=x} lambda(n) (1/n - 1/x) via cumulative sums (lam_cum1 = cumsum(lam/n))."""
    m = int(x)
    return lam_cum1[m - 1] - lam_cum[m - 1] / x

# ------------------------------------------------------------------ theta
def theta_coeffs(kind: str, N: int) -> list[int]:
    """Coefficients m = 0..N of the theta series of A1, A2 or E8."""
    if kind == "A1":
        c = np.zeros(N + 1)
        for k in range(-int(N**0.5) - 1, int(N**0.5) + 2):
            m = k * k
            if 0 <= m <= N:
                c[m] += 1
        return c.astype(int).tolist()
    if kind == "A2":
        c = np.zeros(N + 1)
        R = int(math.sqrt(N)) + 2
        for x in range(-R, R + 1):
            for y in range(-R, R + 1):
                m = x * x + x * y + y * y
                if m <= N:
                    c[m] += 1
        return c.astype(int).tolist()
    if kind == "E8":
        out = [1]
        for m in range(1, N + 1):
            out.append(240 * sum(dd ** 3 for dd in range(1, m + 1) if m % dd == 0))
        return out
    raise ValueError(kind)

def e4_q(t: float, terms: int = 400) -> float:
    """E4(it) = 1 + 240 sum sigma_3(n) q^n, q = e^{-2 pi t}."""
    q = math.exp(-2 * math.pi * t)
    acc = 1.0
    qn = 1.0
    for n in range(1, terms + 1):
        qn *= q
        acc += 240 * sum(dd ** 3 for dd in range(1, n + 1) if n % dd == 0) * qn
    return acc

# ------------------------------------------------------- lattices / cosets
def reduced_forms(D: int):
    """Reduced positive-definite binary quadratic forms b^2-4ac = D (D < 0)."""
    out = []
    for a in range(1, int((-D / 3) ** 0.5) + 2):
        for b in range(-a, a + 1):
            if (D - b * b) % (4 * a):
                continue
            c = (b * b - D) // (4 * a)
            if a > c:
                continue
            if a == c and b < 0:
                continue
            if a == abs(b) and b < 0:
                continue
            if b * b - 4 * a * c == D:
                out.append((a, b, c))
    return out

def double_coset_reps(G, H, K, mm):
    """Reps of H\\G/K for finite groups given as lists, mm = multiplication."""
    reps = []
    covered = set()
    for g in G:
        if g in covered:
            continue
        reps.append(g)
        for h in H:
            for k in K:
                covered.add(mm(mm(h, g), k))
    return reps

def gl2_fq(q: int):
    """GL2 over F_q as tuples ((a,b),(c,d)); returns (G, mult, identity)."""
    F = range(q)
    def mm(A, B):
        return (((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % q,
                 (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % q),
                ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % q,
                 (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % q))
    G = []
    for a, b, c, d in itertools.product(F, F, F, F):
        if (a * d - b * c) % q != 0:
            G.append(((a, b), (c, d)))
    I = ((1 % q, 0), (0, 1 % q))
    G.sort(key=lambda M: (M[1][0], M[1][1], M[0][0], M[0][1]))
    G.remove(I)
    G.insert(0, I)
    return G, mm

def frame_operator(vectors):
    """S = sum_i v_i v_i^dagger for a list of real/complex vectors."""
    V = np.array(vectors, dtype=complex if any(np.iscomplexobj(v) for v in vectors) else float)
    return V.conj().T @ V

# ------------------------------------------------------------------ L-fn
def euler_product_L(chi_fn, z: float, pmax: int) -> float:
    acc = 1.0
    for p in _primes_up_to(pmax):
        c = chi_fn(p)
        if c != 0:
            acc *= 1.0 / (1.0 - c * p ** (-z))
    return acc

def dirichlet_L_series(chi_fn, z: float, N: int) -> float:
    n = np.arange(1, N + 1, dtype=np.float64)
    cv = np.array([chi_fn(k) for k in range(1, N + 1)], dtype=np.float64)
    return float(np.sum(cv / n ** z))

def dirichlet_Lprime_series(chi_fn, z: float, N: int) -> float:
    n = np.arange(1, N + 1, dtype=np.float64)
    cv = np.array([chi_fn(k) for k in range(1, N + 1)], dtype=np.float64)
    return float(-np.sum(cv * np.log(n) / n ** z))

# ------------------------------------------------------------ congruences
def solve_quad_mod(a: int, b: int, c: int, q: int):
    return [z for z in range(q) if (a * z * z + b * z + c) % q == 0]

# ------------------------------------------------------------------ unit checks
if __name__ == "__main__":
    # splitting (measured 2026-11-28)
    primes = [p for p in range(2, 40) if is_prime(p)]
    sp_set = {p for p in primes if splitting(p) == "split"}
    in_set = {p for p in primes if splitting(p) == "inert"}
    assert sp_set == {2, 11, 23, 29, 37}, sp_set
    assert in_set == {3, 5, 13, 17, 19, 31}, in_set
    # lambda table (essay values, measured)
    for n, want in [(17, 5.6664), (49, 1.9459), (81, 0.0), (97, 9.1494), (113, 0.0), (193, 0.0)]:
        assert abs(lambda_K(n) - want) < 5e-5, (n, lambda_K(n))
    # S(x) (measured)
    lam = lambda_table(N=4000)
    cum1 = np.cumsum(lam / np.arange(1, 4001))
    cum = np.cumsum(lam)
    assert abs(smooth_S(50, cum1, cum) - 0.2208) < 5e-5
    assert abs(smooth_S(3200, cum1, cum) - 0.7329) < 5e-5
    # theta (measured)
    assert theta_coeffs("A2", 10)[1:11] == [6, 0, 6, 6, 0, 0, 12, 0, 6, 0]
    assert theta_coeffs("E8", 5)[1:] == [240, 2160, 6720, 17520, 30240]
    assert abs(e4_q(2.0) - 2 ** -4 * e4_q(0.5)) / e4_q(2.0) < 1e-12
    # class numbers (measured)
    assert len(reduced_forms(-7)) == 1
    assert len(reduced_forms(-15)) == 2
    assert len(reduced_forms(-23)) == 3
    # GL2(F3) double cosets (measured 48 / 12 / 4 / 2)
    G, mm = gl2_fq(3)
    B = [M for M in G if M[1][0] == 0]
    assert len(G) == 48 and len(B) == 12
    reps = double_coset_reps(G, B, B, mm)
    assert len(reps) == 2, reps
    # tight frames (measured 2I, 2I - each axis enters twice via the +- pair)
    S4 = frame_operator([[1, 0], [0, 1j], [-1, 0], [0, -1j]])
    assert np.allclose(S4, 2 * np.eye(2))
    S8 = frame_operator([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]])
    assert np.allclose(S8, 2 * np.eye(3))
    # frame congruence (measured)
    assert solve_quad_mod(2, 1, 1, 7) == [5]
    assert solve_quad_mod(2, 1, 1, 11) == [2, 3]
    assert solve_quad_mod(2, 1, 1, 16) == [13]
    for qbad in (3, 5, 9, 21, 33):
        assert solve_quad_mod(2, 1, 1, qbad) == []
    # L-values (measured)
    L2e = euler_product_L(lambda n: chi_K(n), 2.0, 20000)
    L2s = dirichlet_L_series(lambda n: chi_K(n), 2.0, 200000)
    assert abs(L2e - L2s) < 1e-5 and abs(L2e - 1.151926) < 5e-6
    assert abs(dirichlet_L_series(lambda n: chi_K(n), 1.0, 2_000_000) - math.pi / math.sqrt(7)) < 1e-4
    print("helpers OK")
