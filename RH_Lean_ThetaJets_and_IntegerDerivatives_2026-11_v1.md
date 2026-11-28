# Two Techniques of the RH Formalization: Definite Theta Lifting by Jets, and Derivatives of Integer-Valued Things

Deep-dive research note, 27 Nov 2026. Companion to `RH_Lean_Proof_Architecture_v6.md`; all code
claims re-measured at the essay's pin `d54def9a0e` (repo `Riemann-hypothesis`), external
bibliography verified 27 Nov 2026. Register: code claims carry file:line; literature claims carry
a verification mark; anything else is flagged as interpretation.

## 0. The one-paragraph answer

The proof's engine is a **theta correspondence cut down to definite (compact-quotient) unitary
groups, where the theta kernel is replaced by its matrix of jets** — Taylor coefficients along a
formal parameter, projected to Schur-functor coordinates — so that the automorphic integral
becomes an exact finite class sum with integral entries (§1). The arithmetic of those entries is
controlled by a second device: **differentiating the theta function along the formal group of the
CM abelian variety and asking how divisible the derivatives of an integer-valued object can be** —
a question Katz posed in 1977, whose height-two slope the archive attains exactly, by a
superadditivity argument forced by the formal group law (§2). The two are welded together at a
single dictionary point: the machine's basic quantity `directionAmount` is literally
"size of the j-th derivative minus divisibility gained by it", read simultaneously as a lattice
gain and as a prime sum (§3). §4 separates what is classical from what the archive appears to
make new; §5 resolves references and reports a surprise find.

## 1. The theta-lifting subclass

**What is lifted.** The dual pair is $(U(V_n), U(V_{n'}))$ for hermitian spaces over the rig's CM
field $E$, with $V_n$ the *standard definite space* `stdSpace E n` (`homSigns` all $+1$ —
essay §5's definiteness, verified at `Determinant/Norms/CharacterLiftNorm.lean` in the r4
campaign) and weight governed by `New.IsLiftWeight`: the weight "goes up from rank
$n$ to the larger rank $n'$" with columns $\kappa$ kept and a block $(e_a)$ appended
(`Lib/Weil/CompactLift/DefiniteThetaLift.lean`, header + `IsHCParam.paramsCorrespond_iff`). Each
lift step raises hermitian rank by $t = 5r$; the tower has $m$ steps (§4's parameters).

**The subclass, precisely.** Definite $U(n)$ has *compact* automorphic quotient, so the theta
integral $\int_{[U(n)]}\theta(g,h)f(g)\,dg$ is — literally — a finite sum, and the file's central
identification upgrades it to an algebra statement:
`New.exists_lift_ofAlgForm_eq_smul`: *the analytic theta lift, with the joint harmonic as real
datum, is a constant (possibly zero), divided by the index of the level, times the lift of
algebraic forms by* `New.thetaKernel` — "the algebraic lift is a class sum with the matrix of
jets" (header, `DefiniteThetaLift.lean`). The kernel's jet map is
`Matrix.toLin'.1` after `schurJet` after `jetSeries` (`CompactLift/ThetaKernelDefs.lean:371-376`):
**take the Taylor series of the theta function along monomials (`New.Space.jetSeries`,
`Construction/ThetaJets.lean`), project to the Schur jet, read off the matrix.** The
equivariance proof is one idea: "the theta function of `schurCoeffPoly A v` tensored with `f` is
a coefficient of the jet matrix at $(\gamma,\gamma')$ and at $(1,1)$, and the two values agree
because $\gamma$ and $\gamma'$ are rational" (ibid., proof comment).

**Why this subclass buys the proof three things and costs one.** Buys: (i) *no analysis* — no
Eisenstein series, no analytic continuation anywhere in §§5–7 (essay §5's representation-theory
remark; the archimedean input is quarantined in the §11 appendix); (ii) *integrality* — the
kernel matrix entries are class sums of theta values, i.e. weighted lattice-point counts, so the
lift is a lattice map and its cokernel/colength is an arithmetic object; (iii) *visibility of
divisibility* — congruences of finite class sums are checkable at finite level, which is what
makes Theorem A's $\prod\ell^{g_\ell}$ divisibility a combinatorial statement
(`UpperBound/Divisibility/*`, `ElementaryDivisors/*`). Costs: the Rallis inner product formula
cannot be quoted from the analytic theory (it lives with analytic continuation) — so the archive
re-proves the needed identity by two-way counting over the finite isotropic set
(`Determinant/Exchange`, Witt machinery; essay §9).

**The frame half.** The same definite setting supplies the spanning direction: a **tight frame in
the ideal lattice** $\mathfrak a_0$ — a finite family with $\sum y\,(y^\dagger z) = h\,z$, "a
resolution of $h$" — of length $h \le (dq_1)^6$ prime to $q_1$, built by solving the quadratic
congruence $nz^2+z+1\equiv 0 \pmod{q_1}$ with $n = (d+1)/4$, then stretched by roots of unity to
every large length, in particular to $p_0p_1 = D.M$ with large multiplicities
(`Derivatives/Vacuum/ShortVectors.lean`, header; verified identifiers
`exists_isTightFrame_coprime`, `exists_isTightFrame`). The tight frame is what lets the lift be
written as a sum of rank-one pieces with denominators controlled *away from* the level primes
(essay §5, §9.3's use).

**Genealogy (literature).** The infinite-dimensional counterpart — theta correspondence for
unitary dual pairs, seesaw duality, inner product formulas — is classical: Rallis's injectivity
in the stable range [Ral84, Compositio 52, verified], Kudla's seesaw [Kud84], Kudla–Rallis first
term identity [KR94 †], Harris–Kudla–Sweet theta dichotomy for unitary groups [HKS96 †] (essay's
legend; † = confirmed via the repo's REFERENCES.md, not a primary source). The *finite shadow*
the archive uses has its own older genealogy: Hecke operators as matrices on class numbers of
definite quaternion algebras (Brandt matrices, 1920s–30s) are the same phenomenon — theta lifts
on compact quotients collapsing to class sums. The archive's `GaloisRep/BaseChange/ShintaniLift`
keeps contact with the Shintani (half-integral weight) lift. Interpretation, not a literature
claim: what is *not* classical in the code above is that the class-sum kernel is not the theta
function itself but its **Schur-jet matrix**, used as the primary operator.

## 2. Derivatives extended to integers

**The dictionary is the device.** The r4 campaign verified the interface line verbatim:
"s$_\infty$ = `D.jetSize` **the size of a derivative of given order** and s$_{fin}$ = `D.primeSum`
**the prime sum for its divisibility**" (`Reduction/ShortAndEnough.lean:196-197`), and
$\mathrm{directionAmount} = \sum_\sigma\bigl(\mathrm{jetSize}(\kappa\sigma) - \mathrm{primeSum}(\kappa\sigma,\sigma)\bigr)$,
$\mathrm{mainAmount} = m\,k\,\mathrm{directionAmount}$
(`Data/AdmissibleData.lean:248-268`, `Reduction/PrimeSums.lean:63-89`). So the *entire*
prime-sum machinery of §§3–4 is bookkeeping for a sequence of differentiation operations: each
derivative order $j$ carries an archimedean *cost*
$$\mathrm{jetSize}(j) \;=\; \log j! \;+\; j\log(M/\Omega_E), \qquad
\Omega_E = \exp(\gamma_{EM} - \mathrm{Re}\,L'/L(1,\chi_K))\cdot 2\pi/\mathrm{rd}_E$$
— the Arakelov-theoretic norm of the $j$-th jet of the relevant line bundle, with the Euler–
Mascheroni constant and the logarithmic derivative at $1$ of $L(s,\chi_K)$ as the normalizing
constant (verified def at `AdmissibleData.lean`) — and a $p$-adic *profit* measured in prime
sums. "Extending derivatives to integers" is this: **the input being differentiated is a
generating function of integers** (theta values = weighted lattice counts, integral up to the
normalization), the derivatives are taken in the $p$-adic formal group, and their divisibility is
the arithmetic currency of the proof.

**The local mechanism** (`Derivatives/FormalGroup/` + `Divisibility/NormalForm.lean`, headers
verified): restrict the theta function to the formal group of the CM abelian variety ($d\equiv 7
\bmod 8$, $K = \mathbb{Q}(\sqrt{-d})$, $p$ inert). Then:
- *Frobenius congruence* (`FormalGroup/FrobeniusCongruence.lean`, header):
  $\theta(\pi_p z)/\theta(z)^{q_p} \equiv 1 \bmod \pi_p$ in $\mathcal{O}[[y]]$; for $g =
  -\log\theta$: $q_p g(z) - g(\pi_p z) \in \pi_p\mathcal{O}[[y]]$. At inert primes the
  coefficient of $z^{p-1}$ in the formal parameter $x$ is a unit (recursion).
- *Normal form* (`NormalForm.lean` header): any integral theta-type $F$ behaves as
  $F(\varpi z) = W\exp(c_\varpi \Xi)$ with $W$ integral and $c_\varpi = \varpi^{p+1}/p$;
  integrality of $F(\varpi Z)$ in degrees $\le B$ reduces to divisibility of finitely many
  *couplings* $\Gamma_e(Z)$, $e \le \log_p B$ — differentiation of the integer-valued series
  collapses to divisibility of its coupling coordinates.
- *Arithmetic differentiation*: `dvd_pderiv_pow_pow` (NormalForm.lean:286) uses Mathlib's
  `pderiv` — the Hasse–Schmidt/Buium-style $p$-derivation, $(\varphi x \mapsto \varphi x^p)$ —
  to show $p \mid \mathrm{pderiv}_y(\Gamma^{p^e})$: the derivative-of-integers formalism is
  literal in the code, not a metaphor.

**The Katz limit and why it is the crux.** `New.CMLattice.katz_divisibility_limit`
(`Sharpness/OneCurve.lean:13-14`): for every $n$ there is $g \in \mathcal{O}[[y]]$ with
$v(g^{(n)}(0)) \le \gamma_p n$, $\gamma_p = \frac{1}{p-1} - \rho_p$, $\rho_p = 1/(e(q_p-1))$
(header line 30). The proof: the *least* valuation of $g^{(n)}(0)$ over integral $g$ is
**superadditive in $n$ "by the integrality of the group law"** (header line 8), so a Fekete-type
argument at the test degrees $n = q_p^{\,j}$, where the Frobenius congruence is an equality,
fixes the slope. This is the same object Katz studied: in 1977 Katz asked for a lower bound on
$v((D^n f)(0))$ for $D$ the normalized invariant derivation of a height-$h$ formal group and $f$
integral, answering it at $h = 2$ (for functions whose $p$-torsion translates sum to zero) with
slope $p/(p^2-1)$ [verified via the Hexagon note + Katz's bibliography, 27 Nov 2026]. The
archive's inert unramified case has $e = 1$, $q_p = p^2$, and
$\gamma_p = \frac{1}{p-1} - \frac{1}{p^2-1} = \frac{p}{p^2-1}$ — **exactly Katz's height-two
slope**, computed independently in the formal group.

**Sharpness as design philosophy** (essay §6): the automorphic side *achieves* divisibility at
rate $\gamma_p$ (the gains $g_\ell$), and the Katz side shows no integral object can be *more*
divisible — so the rig's exponents are calibration, not slack, and the remaining budget
(`vacuumScale^12`, "twelveTaylor", `BoundAttained.lean:284`) is what the sharpness example costs.
The squeeze — same slope achieved and forbidden — is what lets a lower bound on lattice covolume
be *true arithmetic* rather than an estimate.

## 3. How the two techniques couple

Chain (each link verified in the r4 campaign, file-level): short source forms on definite $U(n)$
(`Size/ShortColumns`, `span_isShort_eq_top`) → jet-theta lift tower of $m$ steps
(`DefiniteThetaLift` + `Seesaw/SeesawIdentity`: $\exists c \in \mathbb{C}^\times$ valid for every twist) → the composite lift is divisible by
$\prod \ell^{g_\ell}$ with $g_\ell = \lfloor \mathrm{gain}_\ell - \mathrm{err}_\ell \rfloor$, the gain being
exactly the prime-sum side of `directionAmount` (`Divisibility/LocalDivisibility`,
`ShortAndEnough:43`) → divide out and keep integrality + spanning (Theorem A) → the divided
target lattice has covolume $\le$ (source covolume)·$e^{-m\cdot\text{directionAmount}}$-type
upper bound, while Rallis-as-two-countings gives the lower bound (Theorem C, `Twist/LongForms`:
$\dim(\mathrm{mainAmount} - 3fa\log^4 b) \le c + 2\delta$) → contradiction with §3's
criterion unless the prime remainder is $\le 0$. The derivatives *are* the transducer: taking
$j$-th jets is the operation whose archimedean cost is `jetSize(j)` and whose $p$-adic profit is
the prime sum; the contradiction is a profit-and-loss statement about differentiating
integer-valued theta functions $m$ times through the tower.

## 4. What is classical, what appears new (honest ledger)

Classical, and the archive stands on it: theta correspondence/seesaw/inner-product formalism
[Ral84][Kud84][KR94][HKS96]; finite theta lifts as class sums (Brandt-matrix phenomenon);
Hasse–Schmidt higher derivations (1932–34) and $p$-derivations (Buium); the Cartier-operator
slope philosophy and the 1977 divisibility question [Katz, Astérisque 41–42 "Formal groups and
$p$-adic interpolation" — verified via the Hexagon note's citation]; superadditivity + Fekete as
folklore; tight frames; Arakelov normalization of jets.

Appears new (as far as the verified code shows — flagged as interpretation):
1. **The jet matrix as the lift itself.** Not "theta lift, then look at derivatives", but the
   algebraic lift *defined* by `schurJet` after `jetSeries` on finite double cosets, with the analytic
   lift identified with it up to one explicit scalar (`exists_lift_ofAlgForm_eq_smul`).
2. **A derivative-order dictionary into prime-number-theory scales.** The jet order enters
   $\mathrm{jetSize}(j) = \log j! + j\log(M/\Omega_E)$ with $\Omega_E$ built from $L'/L(1,\chi_K)$, and the
   resulting `directionAmount` is what `totalRemainder_eq` equates to prime remainders — a
   closed identity between differentiation bookkeeping and explicit PNT error terms.
3. **Exact-rate calibration of a whole architecture.** The Katz slope is used as a *design
   constraint* (every spent divisibility first shown unimprovable), which is visible in how
   tightly $t = 5r$, $q_2 = (q_0 d)^{s+6}$ and the $x^{42}$ window are tuned.
4. **Scale.** All of the above carried through a tower of $m \asymp x^{1/2}$ lifts at jet degrees
   growing with $x$, with every constant explicit and kernel-checked.

## 5. Reference resolutions and a surprise

- **[Kat82] venue RESOLVED** (the essay's last unverified entry): N. M. Katz, *Divisibilities,
  congruences, and Cartier duality*, **J. Fac. Sci. Univ. Tokyo Sect. IA Math. 28 (1981),
  667–678 (1982)**, Zbl 0559.14032 (from Katz's own bibliography citation string, found via
  ResearchGate/SemanticScholar, 27 Nov 2026). Ready-made v6.1 erratum: update the entry, and the
  legend sentence "only [Kat82] remains venue-unverified" can drop the exception.
- **Hexagon note (2611.00938v2)**: *Divisibility of invariant derivatives on formal groups of
  every height, on a question of Katz* — proves the slope $c_h = \frac1{p-1} - \frac1{p^h-1}$
  bound (constant $h-1$, both optimal) for every one-dimensional formal group over any
  $p$-torsion-free $\mathbb{Z}_{(p)}$-algebra and **every** integral $f$ — dropping Katz's
  translates-sum-to-zero hypothesis and Bannai–Kobayashi's Lubin–Tate restriction — together
  with a second bound $\sum_{h\,\nmid j}\lfloor n/p^j\rfloor$, itself sharp at the powers of
  $p$. On the height-two exception the abstract reads, verbatim: "At height two it follows that
  Katz's bound holds for every integral function except at the orders divisible by $p^2-1$,
  where it can fail by one, and it does fail at the first of them." (v0 said "fails by exactly
  one at orders divisible by $p^2-1$" — an overstatement, corrected here after external review;
  see §7.1.) The note states: "The height-two case is the local exponent in the
  second step of the timeline in Alpöge's note on the Riemann hypothesis, where the bound is
  stated with a logarithmic loss; for integral functions on the formal group the loss is the
  constant 1." So the §6 mechanism is recognized externally as a special case (height 2) of
  Katz's 1977 problem — and the general theorem, with optimal constants, landed in Nov 2026.
  **Provenance caveat, quoted from the abstract: "The results and their proofs were produced by
  GPT-6 Astra (ChatGPT Pro mode). They were checked by Claude Opus 5.5 at effort high and at
  effort max; the text was written by Claude Opus 5.5 at effort max and edited by Claude Fable
  5.2 at effort max. No human has checked them."** — the technique's generalization is itself a
  machine-verified-only artifact, which makes the essay's §1/§13 epistemology discussion a live
  issue rather than a closing remark.
- Kudla-lineage venues verified 27 Nov 2026 (for the "derivatives at CM points compute
  arithmetic" cousin tradition — Kudla's program): Kudla–Rapoport, *Cycles on Siegel threefolds
  and derivatives of Eisenstein series*, Ann. Sci. ENS **33** (2000) 695–756; Kudla–Rapoport–
  Yang, *Derivatives of Eisenstein series and Faltings heights*, Comment. Math. **140** (2004)
  887–951; Kudla, *Special cycles and derivatives of Eisenstein series*, MSRI Publ. **49**
  (2004), 243–270. (Different mechanism — archimedean Green functions and heights, not
  $p$-adic jet divisibility — but the same moral: a derivative of an automorphic object at a
  special point is an arithmetic invariant.)

## 6. Interpretation guide (why this deserves the word "novel")

For the analyst: the novelty is that **differentiation acquires an exact arithmetic exchange
rate**. In classical applications (Serre's $\theta = q\,d/dq$ mod $p$, $p$-adic families, the
Kudla program) derivatives of automorphic objects produce arithmetic information *qualitatively*.
Here the exchange rate is a computed slope: $j$ derivatives cost $\log j! + j\log(M/\Omega_E)$
archimedean volume and buy exactly $\gamma_p$ per order $p$-adically, no more (Katz) — and the
whole proof is a balance sheet run on those two lines until the books cannot close unless RH
holds. For the geometer: the definite setting is what makes this possible — replacing
automorphic integrals by class sums turns the theta correspondence into a *correspondence of
integral models*, and the jet matrix into a morphism of lattices; the formal group is the local
coordinate chart in which "divisible" becomes computable. For the numerical analyst: the Katz
slope is a stability threshold — iterate the differentiation operator and the $p$-adic norm
decays at exactly $p^{-\gamma_p}$ per step; the rig is tuned to spend divisibility at the
Lyapunov-exact rate, which is why the archive says no exponent is wasted.

## 7. Review addendum (r0, reviewer tag "Hyd", 27 Nov 2026)

The external review (v0_r0_Hyd) lacked repo and November-2026 access; its four checks have now
been run against the local clone (pin `d54def9a0e`, re-measured 27 Nov 2026) and a fresh fetch
of the Hexagon abstract.

**7.1. §5 wording corrected (the review's real catch).** v0's "fails by exactly one at orders
divisible by $p^2-1$" overstated the abstract, which says "can fail by one … and it does fail at
the first of them" — quoted verbatim in §5. The reviewer's counterexample arithmetic is correct
as a computation but does not contradict the abstract: they evaluated the *second bound* at
$n = p^4-1$, getting $\lfloor(p^4-1)/p\rfloor + \lfloor(p^4-1)/p^3\rfloor = p^3 + p - 2$, i.e.
two below Katz's value $p(p^4-1)/(p^2-1) = p^3 + p$; but the second bound is claimed sharp only
at powers of $p$, so sitting below Katz's display at composite multiples is a property of that
display, not a failure amount for the valuations. "Can fail by one" is a statement about actual
valuations; the two claims are compatible.

**7.2. The c1 identification: confirmed, with one refinement.** The `MainInequality.lean`
docstring section "What cancels, and where" (lines 44-58) states the reviewer's bookkeeping
almost verbatim: "The constant c1 = (logDerivMean d 1 1).re, between the period and the expected
value a (log (a / kbar) + c1) of the prime sums: `jetSize_sub_mainPrimeSum_le`", and "The
excesses a log (kbar M rd_E / 2 pi) of the m lifts, against a log N, up to O(a log b)"
(`mul_jetSize_sub_mainPrimeSum_sub_le`), with kbar the geometric mean of the weights over the
$f$ places. Refinement: the actual definition (`Zeros/PrimeError.lean:65`) is richer than the
reviewer's q = 1 shadow — logDerivMean averages, over all Dirichlet characters psi mod q, the
difference of the log derivatives of `entireL (quadTwist psi d)` and `entireL psi`, minus 1,
divided by the totient; the reviewer's expression (real part of L'/L at 1 of the quadratic
character, minus the Euler–Mascheroni constant, minus 1) is exactly its q = 1 case, using the
pole of the trivial `entireL` at 1. The cancellation structure they claimed is the file's own.

**7.3. Reviewer gap 1 (the analytic reduction) closes in the repo — better than expected.**
`Lib/Analytic/QuadraticTwist.lean` proves a genuine zero-density theorem for quadratic twists,
`zero_density_quadTwist`: O(X^(1 - delta/2)) bad primes up to X, and its header prices the input
explicitly: "Such a count also follows from the large sieve inequality for real characters; the
proof here needs only the Polya-Vinogradov inequality, because theta series keep all sums short."
The route is a truncated mollifier for Gamma_j / L on re s = 2, a three-lines argument at a
hypothetical zero, mean values of theta series with Jacobi-symbol coefficients bounded by
Polya-Vinogradov, and quadratic reciprocity. `exists_entireL_quadTwist_ne_zero` is at line 795
and is consumed at `Zeros/Criterion.lean:59`: the hypothesis the reviewer worried about is
discharged by a *proved* density estimate, not an assumed one — and the genre they guessed
(Heath-Brown-type) is right, with Pólya–Vinogradov substituted for the large sieve.

**7.4. Reviewer gap 2 (where indefinite U(p,q) enters) confirmed.**
`Appendix/DiscreteSeries/PositionGroup.lean` works on U(epsilon), the unitary group of a
diagonal sign matrix (indefinite signatures allowed), bounding periods from below by Laplace's
method in stationary positions; its consumers outside the Appendix are exactly three files —
`Determinant/AuxiliaryForms/DeepLevelPoincarePeriod.lean`, `DeepLevelVanishing.lean`, and
`Spanning/Bessel/LargeFunction.lean` — so the archimedean, indefinite input enters the definite
proof only through Poincare-period lower bounds and Bessel asymptotics, as v6's §11 quarantine
claim asserts.

v1 = v0 + the §5 correction + this addendum; v0 kept unchanged.
