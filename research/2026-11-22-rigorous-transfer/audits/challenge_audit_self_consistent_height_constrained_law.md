# Independent audit of the self-consistent height-constrained annular law

Date: 22 November 2026.
Reviewer: /root/proof_challenge.
Source: communication_self_consistent_height_constrained_annular_law.md,
exact Git blob **4ffe43a1adbaaf37816e643bd8aa0240c35c258b**.
Antecedent checked in full: JCL35,
**c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58**; my separate JCL audit is
**570789198ec9087345d9cfbc75459ab445c54e47**.
Verdict: **NO_GAP_FOUND in the stated fixed-stage, fixed-annulus,
positive-observation-band scope.**

The complete predecessor fad83064a85010b67ad7c3e32d9a2dda20570f79
was read. The exact current delta was inspected: it corrects only the
three-regime stable product-cutoff commutator rate in section 7.
This review reconstructs the actual-law identification, not merely
the formal linear program or its occupation equation.

## 1. Constraint normalization and uniform strict feasibility

With m=nu/2 on E and q=a+theta 1_E, the full generator is
a L_1 plus int_E theta delta_w^2 f dm. Thus S6--S7 are exactly
(Y+L_q)f_i+delta J_i<=C+eta, including every background receiver.
The original comparison supplies at least eta slack in BOTH
constraints. At an inactive cap f_i=H the paired increments are
nonpositive; delta<=a gives the stated automatic inequality.
Retaining both constraints avoids an active-index discontinuity.

The common full-tail small-mark bound and bounded receiver heights
make L_1 f_i and J_i continuous at this fixed classical stage.
The annular d_i vary strongly in L^2(E,m). A reference control at
one parameter remains strictly feasible nearby; a continuous
reference policy is not needed.

## 2. Regularized control and value continuity

The even box 0<=theta<=Q is weakly compact in the finite-measure
Hilbert space. S8 is strictly concave and weakly upper semicontinuous.
For a convergent parameter sequence, every weak control limit is
feasible. Mixing any limiting feasible competitor with a fixed
strict reference by gamma gives gamma eta slack and hence a legal
nearby competitor. Sending the parameters and then gamma to their
limits proves the value lower bound; weak upper semicontinuity gives
the reverse bound. Uniqueness identifies the weak maximizer limit.
Convergence of the linear terms and values then forces convergence
of its squared norm, proving strong L^2 continuity for fixed kappa.

The same mixing argument proves continuity of the unregularized
value V without selecting a continuous unregularized optimizer.
The regularization error is at most kappa Q^2 m(E). The described
jointly Borel mark representative, clipping and symmetrization
change no parameter's L^2 class or constraint integral.

For the JSC and JCL examples, ell<=g_i<=1 bounds every posterior and
Euler test uniformly. Weak convergence of source probabilities gives
local uniform convergence of the observed arrays and tests. A fixed
limiting probability has positive Gaussian density on each compact;
no global density lower bound is used. Gaussian tail truncation
then gives local uniform convergence of the backprojection and A.
The same proof applies to the stipulated finite Gaussian bundle.

## 3. Genuine lagged laws and compactness

At a physical mesh birth only the marginal argument of the selector
is frozen. The fields, constraints and observation covariance retain
their actual time and phase arguments. Therefore every finite law
satisfies the pointwise source constraints at every intermediate
time.

The constant-a stable kinetic process plus a Poisson proposal clock
of rate Q nu(E) realizes this Borel feedback exactly: acceptance
theta/Q has generator int_E theta[phi(v+w)-phi(v)]nu(dw).
Evenness converts it into the paired expression with m=nu/2.
There are finitely many excess proposals on every finite strip,
so recursive construction needs no rough infinite-activity
state-dependent existence theorem.

The same stable background and bounded annular proposal process
give uniform velocity compact containment and increment bounds.
For 0<p<min(sigma,1), their p-moments imply the displayed bounds
when the initial law has that moment. Restricting an arbitrary
fixed initial law to a compact for these estimates, and charging
the omitted initial probability, gives the required uniform
bounded-Lipschitz time modulus without a moment assumption.
Position is the actual integral of velocity. Consequently the
probability curves have a uniformly weakly convergent subsequence
with no mass loss.

## 4. Occupation limit, Radon--Nikodym row and exact optimality

The finite measures rho_n=theta_n mu_t^n dt m obey
0<=rho_n<=Q mu_t^n dt m. Weak convergence of the product reference
measures and tightness preserve this domination in the limit.
Reflection invariance in w is also preserved. The Radon--Nikodym
density therefore has an even Borel representative in [0,Q].

Testing the constraints by nonnegative compact continuous functions
of (t,z) passes them to the occupation limit. The exceptional source
set is Borel and has mu_t dt measure zero. Replacing the row there
by the stipulated reference makes it feasible everywhere while
leaving every occupation integral unchanged.

The lagged and current finite-law marginals have uniformly vanishing
weak distance. On compact source sets, A and V therefore change by
o(1); outside, their uniform bounds and tightness pay the error.
S10 gives a vanishing integrated current-value gap. Joint local
continuity and the rho_n convergence pass this exact gap to the
limit. It is nonnegative by feasibility, so it vanishes almost
everywhere on the ACTUAL limiting marginal. No convergence of the
unregularized selectors is asserted or required.

## 5. Weak equation is the actual fixed-row law

For a smooth compact test, the constant generator is bounded
continuous; its nonlocal receiving tail is retained. The excess
term passes through rho_n. This proves S16 for the reconstructed
row, initially as a weak probability equation.

Here is a detailed check of the weak-to-mild passage. Fix a smooth
compact terminal test phi and use the free backward solution
u(s,z)=P^0_(t-s)phi(z). Its velocity derivatives are bounded on
the finite strip. Multiply it by phase cutoffs with velocity radius
L and position radius L^2. The transport cutoff derivative is
O(1/L). The stable generator of the cutoff itself is O(L^-sigma).
For the product commutator, split marks into |w|<=1,
1<|w|<=L and |w|>L. The first portion is O(1/L), the middle is
O(L^-sigma), O(log L/L), or O(1/L) respectively as sigma<1,
sigma=1, or sigma>1, and the last is O(L^-sigma).
Every bound tends to zero. The finite-annular perturbation's cutoff
error also tends uniformly to zero, since its jump size and rate
are bounded. Hence no first velocity moment is needed.

Passing the cutoffs gives S17 first on smooth compact tests.
Its right side defines a finite signed measure by integration of
bounded kernels; equality then extends as an equality of measures.
For two solutions the signed total variation difference is bounded
by 2Q nu(E) times its time integral. Gronwall yields uniqueness
of this FIXED Borel row's forward probability equation.
The ordinary Poisson-thinning process for that row supplies a
solution; uniqueness identifies its marginals with mu_t. Thus the
occupation-derived row really acts on its own conservative Markov
law, including all actual terminal receivers.

This argument does not claim uniqueness of the nonlinear
self-consistent optimizer evolution.

## 6. Material limits retained

The result is for one finite classical stage, one fixed controlled
annulus, positive source slack and one positive observation band
or a finite bundle chosen in advance. The full stable background
is never deleted. Neither a singular covariance limit nor a
zero-slack limit has been supplied.

The optimized objective is the raw q A current. JCL's ORIGINAL
material/source-completion term remains separate; this construction
does not silently replace its original row k by q. No positivity
of the optimized complete current, covariance-copy domination,
relative Jensen-gap clock, or target Holder theorem follows from
this existence result. A terminal-dependent optimizer would give
different histories unless a common observation bundle had been
specified beforehand.

The audit was preserved directly as a GitHub blob during the
observed execution-environment outage. It does not claim a local
save or a branch-reference update.
