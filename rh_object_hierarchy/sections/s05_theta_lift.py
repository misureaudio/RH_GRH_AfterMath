TITLE = "Layer 4 — Theta lifting as a finite kernel operator (essay §5)"

CELLS = [
("md", r"""Let $X, X'$ be class sets (layer 1). A **theta lift** is an operator built from a kernel:
$$(Tf)(y) = \sum_{x\in X} K(x,y)\, f(x)$$
— an honest **matrix**, because $X$ is finite. The archive's kernel is the Schur-jet matrix of layer 3
evaluated on class pairs; the lift it defines is a **class sum**. The central identification
(`New.exists_lift_ofAlgForm_eq_smul`) says the classical analytic theta *integral* equals this class sum
times one explicit scalar, divided by the index of the level — the integral *is* a finite sum because the
quotient is compact.

> **Archive anchor** (`Lib/Weil/CompactLift/DefiniteThetaLift.lean`, header, verbatim):
> "`New.exists_lift_ofAlgForm_eq_smul`: the analytic theta lift `New.Space.lift` with the joint harmonic
> `New.jointHarmonic` as real datum is a constant (possibly zero), divided by the index of the level,
> times the lift `New.Kernel.lift` of algebraic forms by `New.thetaKernel`."
> Two structures organize repeated lifting: the **tower** ($m$ lifts, ranks stepping $t=5r$ per stage) and
> the **seesaw** — which the essay reads as "*a Parseval identity for a redundant analysis operator*".
> We compute both toys below."""),

("code", r"""import numpy as np
# Toy class set X = the 4 lines of F3^2 (from Layer 1). Kernel = isotropic coincidence count:
#   K(x,y) = #{ (v,w) in line_x x line_y : Q(v - w) = 0 },  Q(a,b) = a^2 + b^2.
# Over F3, -1 is not a square, so Q vanishes only at 0: K(x,y) = |line_x ∩ line_y| = 3 if x=y else 1.
lines = [(1, 0), (0, 1), (1, 1), (1, 2)]
def line_set(v):
    return {((v[0]*a) % 3, (v[1]*a) % 3) for a in range(3)}
L = [line_set(v) for v in lines]
K = np.array([[sum(1 for u in lx for w in ly if (u[0]-w[0])**2 + (u[1]-w[1])**2 == 0)
               for ly in L] for lx in L], dtype=float)
print("theta kernel K ="); print(K.astype(int))
assert np.array_equal(K, 2*np.eye(4) + np.ones((4, 4)))
ev = sorted(np.linalg.eigvalsh(K), reverse=True)
assert np.allclose(ev, [6, 2, 2, 2])
print("eigenvalues:", ev, "- invertible; the 'lift' of a delta at x is column x of K.")
# Tower: composites of the kernel operator are matrix powers. K^2 = 4I + 8J (eigs 36,4,4,4).
K2 = K @ K
assert np.array_equal(K2, 4*np.eye(4) + 8*np.ones((4, 4)))
print("K^2 = 4I + 8J, eigs", sorted(np.linalg.eigvalsh(K2), reverse=True),
      "- the m-fold lift is again a finite kernel operator, eigs^(m).")"""),

("md", r"""## The seesaw as Parseval

The seesaw identity relates two lifts through the same kernel in dual roles: for source forms in the
stable range, $\|\mathfrak{p}\,\varphi\|^2$ computed on the target side equals one constant $c$ times
quantities computable on the source side. The applied-math reading (essay §5): the norm of the *lifted*
coefficients equals a weighted norm of the *source* coefficients — a **Parseval identity for a redundant
analysis operator**, with a frame-theoretic constant."""),

("code", r"""import numpy as np
# Analysis operator A: f |-> (<f, f_k>)_k for the 6 rotations of a regular hexagon in R^2.
# A^T A (2x2) is the frame operator on R^2 ("lift o lowering"); A A^T (6x6) is the Gram matrix.
N = 6
F = np.array([[np.cos(2*np.pi*k/N), np.sin(2*np.pi*k/N)] for k in range(N)])
A = F                                  # f -> F f  : R^2 -> R^6 (lift)
S = A.T @ A                            # frame operator on R^2
assert np.allclose(S, (N/2)*np.eye(2)), S
f = np.array([0.31, -1.7])
assert abs(np.linalg.norm(A @ f)**2 - (N/2)*np.linalg.norm(f)**2) < 1e-12
print("lift o lower = (N/d) * Id exactly:", S, "- the tight (Parseval) case: seesaw constant c = N/d = 3.")
# Redundancy: the Gram side A A^T is rank 2 in dimension 6 - one scalar, but not invertible.
AA = A @ A.T
assert np.linalg.matrix_rank(AA) == 2 and abs(np.trace(AA) - N) < 1e-12
print("Gram side A A^T: rank", np.linalg.matrix_rank(AA), "of 6, trace", np.trace(AA),
      "- the sliver is exactly the kernel of the redundant analysis.")"""),

("md", r"""**Why finiteness is the whole trick.** In the *definite* setting the adelic quotients are finite sets,
so (i) the integral in the theta lift is a sum, (ii) the Schwartz space is the group ring of the lattice,
and (iii) the kernel is a finite sum a machine could evaluate — the proof never leaves finite
combinatorics until the analytic dictionary. The compactness replaces "modular forms on the upper
half-plane" by "functions on a finite set", and convergence questions disappear."""),
]
