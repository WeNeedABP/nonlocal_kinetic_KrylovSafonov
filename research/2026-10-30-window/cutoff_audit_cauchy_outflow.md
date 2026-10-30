# Independent audit of the raw-Cauchy outflow approximation

Date: 2026-10-30. Reviewer: `/root/fixed_cutoff`.
Candidate: `root_cauchy_outflow_classical_approximation.md` (OCA), revised
OCA1c using pointwise Dyson integrals. The initially supplied global-BUC
time iteration was corrected during this review. This audit concerns
the added classical approximation and outflow interfaces, with inherited
SCH, BCS and CRH used at their saved exact scopes; it is not a fresh
whole-proof audit of those previously audited theorems.
Final reviewed source Git blob: `95d54f033fbceaa008d595460561df2aaeca6969`.

VERDICT: NO_GAP_FOUND in the revised added interface, including the
now-corrected phase-derivative wording recorded below. The unrestricted
research target is unchanged and remains unresolved.

## 1. A real initial gap and its written repair

The initial OCA1c proposed a Bochner iteration in
C([s0,s1];BUC^k). That was not justified. Even with smooth clocks,
cos(n y+m(s)r) need not vary continuously, or strongly measurably, in
the global BUC norm as s varies: r is unbounded. In characteristic
coordinates the shear adds n(s-s0)r, so the issue exists even for a
constant original clock. Root independently identified the same gap.

The revised proof instead uses pointwise Dyson integrals, uniform
supremum bounds on phase derivatives, and compact-local joint time-
phase continuity. This is sufficient, as follows.

For each fixed finite shell head, the residual jump measure has finite
mass. Differentiating its phase action up to k times gives a bounded
operator on C_b^k with a uniform-in-time finite bound; derivatives of
the coefficient in phase are bounded because n and m_l(s) are bounded
for that particular head and finite time slab. Characteristic shifts
are linear with bounded coefficients on the slab. Smooth data and the
bounded smooth potential have the same derivative property.

The additive characteristic-coordinate evolution is convolution with
a probability law of integrated stable increments. It commutes with
phase derivatives and does not increase their supremum norms. The jth
Dyson term therefore has the usual bound C^j T^j/j!, in each fixed
phase-derivative norm. Its actual time and mark integrals can be defined
pointwise. Local joint continuity and bounded derivative integrands
justify phase differentiation by dominated convergence. The uniformly
convergent series retains these derivative identities and continuity.

The additive time-dependent generator is the centered stable integral
in the direction (-(s-s0)z,z). Its small-mark piece is bounded by the
global C2 phase norm times integral_(|z|<1)|z|^2|z|^-2 dz; its large
piece is bounded by the function supremum times the finite tail mass.
Using two additional derivatives in the Dyson bounds thus justifies
termwise application of this generator and the pointwise integral
equation. Splitting marks into small, bounded middle, and large pieces
then proves compact-local continuity of its right side, and hence the
required classical time derivative. No global BUC time continuity is
needed in this corrected construction.

The first sentence of OCA1c now correctly says bounded PHASE
derivatives uniformly in time. Time derivatives are only bounded on
compact phase sets; m'_l(s)r is generally unbounded. This is a wording
correction to the revised proof, which nowhere needs global time-
derivative bounds.

## 2. Positive representation and approximation are properly scoped

The finite-head kernel is positive and has a literal additive baseline
plus finite adaptive proposals: on its finite perturbed mark band one
may lower the additive baseline from a0 to a0-epsilon and then add the
remaining nonnegative finite rate. Thus the signed residual used in
the analytic Dyson series does not assert a signed stochastic process.
Its classical solution is identified with the positive Feynman--Kac
expectation by bounded localized Dynkin and uniqueness of the bounded
variation-of-constants solution. The positivity representation gives
the N-independent global supremum A+T H.

For fixed N, the convergence of the coefficient laws uses uniform
generator convergence in L1(new time;C(compact phase)). The limiting
generator is phase-continuous at each fixed new time, even with Borel
clocks, because finite heads are continuous and the centered C2 tail
is summable. Under a Skorokhod coupling, phase paths converge at almost
every deterministic new time; the integrated generator passage is
therefore justified without phase occupation absolute continuity.

The same distinction pays the residual data: bounded Caratheodory data
are strongly measurable as C(K)-valued functions for each compact K,
and smoothing gives L1(time;C(K)) convergence. The varying-data error
is deterministic in this norm; fixed-data evaluation uses phase
continuity and dominated convergence. Stable compact containment pays
the complements of compact sets. Null-time modifications are harmless
because new time is a deterministic path coordinate. A fixed-time
terminal datum is paid by continuity and absence of deterministic
velocity-jump atoms. No full-phase density has been inserted.

## 3. Both spatial boundaries and original t=1 are paid

The cutoff G is supported strictly inside a larger live reciprocal
velocity cone. The product residual is computed throughout that cone,
including points where the cutoff vanishes. Only outside the larger
cone does the proof use positive separation from the cutoff support.
Thus the global import bound does not incorrectly assume uniform
separation at the cutoff support boundary.

For a backward path with Y'=−R, zero penalty integral would put R in
the fixed bounded positive interval K0 for almost every time. Such a
path cannot reach the upper edge b, because Y is nonincreasing. It
cannot reach the lower edge a either when its initial lower margin d
and the slab length satisfy r_+ T<d/2. Thus every genuine spatial exit
has strictly positive accumulated penalty. Its residual weight tends
to zero as N increases, and the remaining payoff is bounded by the
same global Feynman--Kac bound. This proves the limit E_N->G without
continuity of an exit map or an unjustified endpoint trace.

The artificial b is always strictly below original t=1. Each b gives
an ordinary interior classical trace and individual finite derivative
bounds. No bound on those derivatives is used uniformly in b. The
final passage b upward to one occurs only after the nested estimate
has removed those individual bounds from the right side.

## 4. Half-open boxes and scaling

For inner/outer radii r<R let delta=R-r. SCH at sigma=1 has time and
velocity scales proportional to delta and position scale proportional
to delta^2. Compact velocity centers keep Galilean shifts bounded.
The outer new-time and LOWER-position margins are of order delta,
so a sufficiently small structural proportionality constant places
the initial new-time face and guarantees the penalty condition above.

Near the common upper edge b, the SCH cylinder for the CLASSICAL
approximant may extend above b. This is allowed: those approximants
and their global receiving bounds are defined there. Passing their
estimate to G requires pointwise convergence only at the queried
pair, whose positions are strictly below b. It does not require a
limit field or residual equation beyond b.

Under normalization the Euclidean gamma seminorm costs at most
C delta^(-2 gamma). The normalized source and the representation's
receiving contribution each involve a factor of order delta times
the residual norm. The latter has the proved delta^-1 logarithmic
bound. Consequently the stated weaker delta^-3 inequality is valid.
Distant pairs have the same bound directly from the supremum.

At each fixed b, H_b(2) is finite by the original solution's classical
regularity on a larger compact box ending at b<1. The CRH logarithmic
absorption gives H_b(1)<=C F0 with C independent of b; the remainder
2^(-6m)H_b(2) is sent to zero before b changes. Every pair below
original t=1 eventually lies inside one such b-box. This exact order
removes the final-time margin without assuming endpoint regularity.

## 5. Scope of the reviewed conclusion

The added argument establishes the final-time extension for the stated
d=1, sigma=1, positive-cone reciprocal sparse-shell proper class with
its supplied global target Fourier structure and arbitrary finite
Borel clocks. It does not treat general measurable stable-comparable
kernels, sigma>1 raw reciprocal shells, or arbitrary sign velocity
cones. Its complete dependence on inherited SCH/BCS/CRH remains explicit.

Review provenance: genuine separate worker `/root/fixed_cutoff`, reading
the complete OCA candidate, complete SCH and CRH statements/proofs, and
the stated revised approximation argument. This is mathematical
inspection, not machine or formal verification.
