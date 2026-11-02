# Independent audit of the universal actual entropy stochastic identity

Date: 2026-11-02. Auditor: /root/rank_source.
Verdict: NO_GAP_FOUND in the explicitly stated scalar bounded-jump
H6 scope. This is an auxiliary identity, not a receiving trace or a
resolution of the target.

Audited source: root_actual_entropy_stochastic_chain.md (AES),
bd8d836d137b6a4711e26ef4ac6fa45b6b5ee3b8.
Supporting WCP source inspected in full:
rank_universal_weighted_crossing_pressure.md,
5bcb52cbbf46275b1e57798ebeffcb5b6f1038ca.

## 1. The smoothed identity retains the correct actual source

With partner-only Gaussian smoothing,

    U_eta,e(t,x)=E'[eta(V'_t)F_e(x-X'_t)],

the partner product formula gives

    partial_t U_eta,e=G_eta,e-E'[V' eta(V')g_e(x-X')].

The first path is fixed for the independent partner expectation;
its position is absolutely continuous. Evaluating at X_t therefore
leaves exactly E'[eta(V') (V-V')g_e(D)]dt after subtracting the
cumulative G_eta,e source. No eta-dependent partner generator term
is omitted. The primitive is continuous FV at every fixed e.
The product rule with V then produces W^2 eta(V')g_e(D), with no
factor 1/2. The latter factor belongs to canonical pair pressure,
not to the conditional meeting clock used here.

The argument for eta=v uses the true martingale convention L v=0,
not absolute first jump variation. Its spatial/time derivatives at
fixed e are controlled by the first and second velocity moments.
This is valid at sigma>=1 as well as sigma<1.

## 2. Uniform primitive convergence is stronger than occupation convergence

The compact family of nonatomic marginals has a uniform centered
interval modulus. Otherwise a convergent time/center subsequence and
the closed-interval portmanteau bound create an atom in its limit.
Uniform tightness prevents the centers escaping to infinity.

The actual generator of a fixed compact C2 eta is uniformly bounded.
Thus its signed cumulative source has spatial modulus at most a
constant times this same marginal interval modulus, uniformly for
almost every t. Gaussian smoothing therefore converges uniformly
in x and essentially uniformly in t even when the coefficient/source
is merely measurable in time. No time continuity of L_t eta is used.
For the linear entropy, Cauchy--Schwarz gives the required weighted
spatial modulus and its source is zero.

These estimates give a deterministic uniform-in-time error for the
smoothed adapted primitive evaluated along ANY first position path.
The actual bounded bracket then gives the maximal L2 stochastic
integral limit directly. The product endpoint has the same limit
from the H2 bound. The limiting combination is continuous because
its two V-jump contributions cancel; the individual primitive has
not been declared BV.

## 3. The WCP clock identification survives the velocity label

For a bounded continuous label eta(V'), a fixed nonzero speed cutoff
gives finitely many transverse meetings and ordinary pathwise Gaussian
tube convergence. Neither velocity jumps at a meeting. The compact
label therefore has the correct limiting value eta(V'_r).

WCP's subquadratic bound removes the small-speed tube, and the same
bound applies after multiplying by the bounded label. The global
Gaussian W^2 tube has uniform sixth moment under H6 by its bounded
martingale-transform representation. The actual limiting weighted
clock inherits this moment by Fatou. Thus L1 convergence upgrades to
Lp for every p<6, and conditioning on the first path contracts the
same norms. No inverse-speed estimate is used.

Equality at a countable dense set of deterministic times identifies
the right-continuous conditional cumulative measure with the already
continuous stochastic expression. This yields a single full-path
null set and hence all time endpoints simultaneously. Random genuine
source intervals are substituted only afterward. This avoids any
limiting operation under a future-conditioned Palm law. The retained
finite-rate source has finitely many births almost surely, so that
one null set also removes all its source windows.

## 4. The running-maximum bound does not require BV of the primitive

For continuous adapted A starting at zero, M=sup|A| is continuous
adapted increasing. The ratio A/M, set to zero at M=0, is predictable
and bounded by one. Hence Z=integral(A/M)dV has conditional maximal
second moment at most C h. Stochastic associativity gives

    integral A dV=integral M dZ=M_h Z_h-integral Z dM.

Only M is integrated in the BV sense. Therefore
|integral A dV|<=2 M_h sup|Z| without assuming A is BV or a
semimartingale. This is exactly the distinction needed to remove
the proper-CIE restriction from CMF's weighted trace corollary.

The random geometric normalization is used after this estimate; it
is not placed in the stochastic integrand. Conditional expectation
at each actual stopping source pays source-Palm summation.

## 5. Scope retained

The identity is universal for the stated pure-jump bounded-bracket
H6 auxiliary law and does not need a whole graph. The graph is used
later in USP for source-point chart differentiation. AES proves
neither unweighted count finiteness nor BV of rank, and supplies no
ordinary graph value on later pressure. Those limitations are stated
correctly in the audited source.
