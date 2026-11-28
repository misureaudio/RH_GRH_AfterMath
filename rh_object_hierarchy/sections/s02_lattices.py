TITLE = "Layer 1 — Lattices, class sets, tight frames (essay §2)"

CELLS = [
("md", r"""A **(euclidean) lattice** is a free $\mathbb{Z}$-module $\Lambda\cong\mathbb{Z}^r$ with a positive-definite
quadratic form; the **hermitian** analogue over $E$ replaces the form by $h:\Lambda\times\Lambda\to\mathcal{O}_E$,
$h(ax,y)=a\,h(x,y)$, $h(y,x)=\overline{h(x,y)}$. The proof uses **definite** (positive-definite everywhere)
lattices, and that choice is what makes everything finite: the class set
$$X \;=\; \Gamma\backslash G(\mathbb{A}_f)/K_M$$
— a **double coset space**: $g\sim\gamma g k$ with $\gamma$ a lattice automorphism and $k\equiv 1 \bmod M$ —
is a finite set of isomorphism classes of lattices in the genus of $\Lambda$. Everything downstream is a
matrix of size $|X|$.

> **Archive anchor** (`New/Derivatives/Vacuum/ShortVectors.lean`, header, verbatim):
> "A tight frame of length `h` is a finite family of vectors `y` of the lattice `a_0`, counted with
> multiplicities, such that `Sum y, (y† z) y = h z` for all `z`: a resolution of `h`."
> and: "`New.Data.exists_isTightFrame`: a tight frame of length `p0 p1 = D.M` with large multiplicities."
> The frames are built by solving the quadratic congruence $n z^2 + z + 1 \equiv 0 \pmod{q_1}$ with
> $n=(d+1)/4$ and stretching by roots of unity."""),

("code", r"""# Finite class sets, toy size: reduced positive-definite binary quadratic forms
# (= class sets of rank-2 definite lattices at toy level). Measured 2026-11-28.
for D in (-7, -15, -23):
    forms = reduced_forms(D)
    print(f"discriminant {D}: class number {len(forms)}, forms {forms}")
assert len(reduced_forms(-7)) == 1
assert len(reduced_forms(-15)) == 2
assert len(reduced_forms(-23)) == 3
print("measured: the genus has finitely many classes - a discrete 'compact orbit space'.")"""),

("md", r"""## Double cosets as state spaces

If $\Gamma$ and $K$ act on $G$ from the left and right, the double coset space $\Gamma\backslash G/K$
identifies configurations that are the same up to a discrete symmetry *on each side*. The smallest honest
example: $G=\mathrm{GL}_2(\mathbb{F}_3)$ with the Borel subgroup $B$ (upper-triangular matrices) on both
sides. $G/B$ is the set of lines in $\mathbb{F}_3^2$ (four points — the "class set"), and $B$ acts on it;
the orbits are the **Bruhat cells**."""),

("code", r"""# Double cosets B \ GL2(F3) / B. Measured 2026-11-28: |G|=48, |B|=12, |G/B|=4, |B\G/B|=2.
G, mm = gl2_fq(3)
B = [M for M in G if M[1][0] == 0]           # Borel: lower-left entry 0
assert len(G) == 48 and len(B) == 12
reps = double_coset_reps(G, B, B, mm)
print("double coset reps:", reps, "=> |B\\G/B| =", len(reps))
assert len(reps) == 2
# right cosets G/B = lines through the origin in F3^2:
lines = {frozenset(((v[0]*a) % 3, (v[1]*a) % 3) for a in range(3))
         for v in [(1,0),(0,1),(1,1),(1,2)]}
assert len(lines) == 4
print("|G/B| =", len(lines), "- four 'lattices up to level structure'; the double-coset glues them to 2 states.")"""),

("md", r"""## Tight frames

A family $\{f_i\}_{i=1}^m$ in an inner-product space is a **tight frame** with bound $h$ if
$\sum_i \langle x,f_i\rangle f_i = h\,x$ for all $x$ — the frame operator is a scalar. In the archive the
tight frames inside the ideal lattices of $K$ are the **spanning certificates** of layer 5: "the image spans"
becomes "a frame operator is a scalar, up to a second-moment error". The frame-theoretic reading:
$\|S-\mu I\|_{\mathrm{op}}\le\varepsilon<\mu \Rightarrow$ spanning with condition number $(\mu+\varepsilon)/(\mu-\varepsilon)$."""),

("code", r"""import numpy as np
# Tight frames, measured 2026-11-28: {+-e1, +-i e2} in C^2 gives S = 2I (each axis twice);
# the octahedron {+-e1,+-e2,+-e3} in R^3 gives S = 2I.
S4 = frame_operator([[1,0],[0,1j],[-1,0],[0,-1j]])
assert np.allclose(S4, 2*np.eye(2)), S4
S3 = frame_operator([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])
assert np.allclose(S3, 2*np.eye(3))
# A non-tight family: frame bounds A, B = extreme eigenvalues; conditioning B/A.
V = np.array([[1,0],[0,1],[1,1]], float)
S = frame_operator(V)
ev = sorted(np.linalg.eigvalsh(S))
mu, eps = (ev[0]+ev[1])/2, (ev[1]-ev[0])/2
print(f"non-tight family: bounds A={ev[0]:.3f} B={ev[1]:.3f}; mu={mu:.3f}, eps={eps:.3f}")
assert eps < mu                      # still spans: ||S - mu I|| < mu
print(f"condition number (mu+eps)/(mu-eps) = {(mu+eps)/(mu-eps):.3f}")
print("measured: 2I, 2I, and the perturbation criterion all behave as claimed.")"""),

("code", r"""# The frame congruence of essay SS2: n z^2 + z + 1 = 0 (mod q1) with n = (d+1)/4 = 2 (d = 7).
# Measured 2026-11-28: solvable exactly where (-7/q) = +1 - the SAME splitting law as Layer 0.
n = (7 + 1) // 4
res = {q: solve_quad_mod(n, 1, 1, q) for q in [3, 5, 7, 9, 11, 16, 21, 33]}
print("solutions of 2z^2+z+1 = 0 mod q:", res)
assert res[7] == [5] and res[11] == [2, 3] and res[16] == [13]
for qb in (3, 5, 9, 21, 33):
    assert res[qb] == []
# solvability <=> (-7/q) = +1 for q coprime to 14 (at q = 7 the symbol is 0, yet the congruence solves):
for q in [3, 5, 11, 16]:
    assert (len(res[q]) > 0) == (kronecker(-7, q) == 1)
print("measured: the frame construction's solvability is governed by the splitting law - Layer 0 feeding Layer 1.")"""),
]
