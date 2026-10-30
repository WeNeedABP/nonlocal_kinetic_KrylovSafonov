# Audit of exact fixed finite-probe scalarization

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited file: `geometry_finite_probe_scalarization_from_annular_stability.md`,
Git blob `babe5ce19f7d6d57fba5f5a0855d46aa5cdcaa43`.
Verdict: **NO GAP FOUND in the exact FIXED-FINITE-FAMILY scalarization,
sharp enriched-cost bound, and finite-family dual coercivity.** Both
annular-approximation arguments, including the optional quantitative
coupling, reconstruct correctly. Constants depend on that fixed family;
no countable scalar closure or original Holder theorem follows here.

## 1. Probe normalization and uniform scalar Gram positivity

For compact smooth phase-time phi, its full scalar kinetic generator
is bounded. The actual test-martingale identity gives FPS2 with the
factor one half from the centered difference convention. Multiplication
by an initial tag indicator is legitimate. Within each tag choose an
independent subset of normalized probes; every discarded functional
relation gives an identically zero residual relation for all actual
rows, so the reduction loses no constraint.

The scalar transition lower component in FPS2 is valid. Split out a
strictly positive finite even density J from the scalar Levy measure.
Condition on exactly two J jumps in the separated time windows and on
the independent remainder. The linear jump-to-phase map has determinant
|r2-r1|^d. Initial and target compacts, a bounded remainder increment and
t in [tau,T] force both solved increments into a fixed compact, where
J has a positive minimum. The time-window measures are uniformly
positive, and the remainder's uniform beta moment makes the chosen
bounded-increment event have probability at least one half. Integrating
gives the displayed uniform lower density component. A full scalar
transition-density theorem is unnecessary.

The initial beta moment and tag masses give one initial compact
carrying at least p_*/2 in EACH tag. Thus the tagged scalar occupations
have the claimed lower bound on every fixed positive-time compact.
For w in the fixed bounded annulus E0, all centered probe differences
have a common compact phase support. If a linear combination has zero
Lebesgue Gram energy, continuity gives D_w psi=0 everywhere on that
region, then globally in velocity. For any fixed nonzero w in E0,
the sequence psi(v+n w) is affine in n; compact velocity support makes
it identically zero. This proves the null-space assertion. The full
time Gram matrix is positive definite on the chosen finite-dimensional
basis; its restriction to [tau,T] converges to it as tau decreases to
zero. The scalar lower component therefore gives a UNIFORM positive
g_* over all the allowed initial laws mu_alpha.

## 2. The same finite target fields surround zero for every alpha

The rows q^c are even, have globally bounded phase Lipschitz constants,
and differ from m only on E0. A sufficiently small fixed c ball keeps
them inside the enlarged structural interval. Removing E0 from the
scalar noise leaves a specified additive Levy process; finite dominating
E0 proposals and their state-dependent acceptance then construct the
law uniquely. Equivalently the finite bounded jump perturbation admits
the convergent Duhamel expansion. These arguments give uniqueness of
the physical martingale problem and Feller dependence on initial data.
No uniqueness for the rough TRC baseline is being assumed.

Until the first different acceptance, the coupled scalar and q^c paths
agree. The differing acceptance probability is bounded by C|c| uniformly
in the initial law, since the perturbation is uniformly bounded and its
mark annulus has finite rate. The integrated Gram entries are bounded
path functionals, so their expectations differ by O(|c|). The EXACT
identity R_alpha(c)=G_alpha(c)c therefore has the claimed O(epsilon²)
remainder at the 2n target vertices.

For a unit functional xi, the support of the unperturbed cross-polytope
is epsilon max_j |xi.G_alpha e_j|, at least epsilon g_*/sqrt(n).
Small uniform vertex errors decrease support by at most their norm.
Thus the actual target hull contains a fixed positive-radius ball.
The coefficient fields are independent of alpha; only their common
prescribed initial law varies.

## 3. Qualitative annular approximation is uniform in alpha

On E(delta,R) containing E0, the finite positive likelihood imposes the
chosen target row on the existing TRC law. Outside that annulus it leaves
the original actual row. For any compact smooth test, the discrepancy
from the target generator is uniformly bounded by
`C_phi(delta^(2-sigma)+R^(-sigma))`, independently of the rough old row
and alpha. Uniform initial moments and stable bounds give tightness.

If residual convergence were not uniform, choose a violating sequence,
pass its initial laws and actual paths to a subsequential limit, and
pass the smooth-test martingale identities with the vanishing error.
The limit solves the fixed target martingale problem. Its established
uniqueness and Feller dependence identify the same limit as the target
laws started from the limiting initial distribution. The bounded
endpoint and integrated scalar-probe functionals pass because the
limiting physical laws have no fixed-time jumps. This contradicts the
violation. Hence one fixed annulus achieves the required residual
accuracy simultaneously for every sufficiently small alpha and all
finitely many targets.

## 4. The quantitative coupling can preserve the GIVEN changed law

The optional stronger construction is also valid. On E(delta,R) outside
E0 the changed process already has deterministic scalar compensator.
On E0, give each actual jump a conditionally uniform acceptance
coordinate below q^a/L, and add independent rejected proposals above
that predictable threshold. The union has deterministic compensator
L nu(dw)dt du. Its exponential formula identifies a Poisson proposal
measure. Jointly with the deterministic scalar channels outside E0,
it forms the corresponding independent Poisson components. This is a
marking/augmentation of the given changed law, not a replacement of it.
Its original small-jump noise need NOT be independent of those proposals.

Attach independent scalar target noises below delta and above R. Use
the common intermediate jumps and common E0 proposals to construct the
target. The independent external noises and deterministic proposal
components give exactly the unique target law. Before the first E0
acceptance mismatch or a large jump in either process, the difference
of physical velocities is just the difference of the two small-jump
martingales. Their quadratic rates are O(delta^(2-sigma)). Doob's
inequality bounds the expected maximal velocity difference by
C delta^(1-sigma/2); integrating it bounds position as well. At the
comparison stopping time use the pre-jump difference; the small-jump
martingales have no simultaneous E0 or large jump.

The globally Lipschitz E0 target acceptance gives mismatch probability
O(delta^(1-sigma/2)) by compensation up to that stop. Large-jump
probability is O(R^(-sigma)) for both laws. On the complementary event,
the uniform path difference controls each probe payoff by the stated
Lipschitz constants; the initial terms cancel because initial states and
tags are coupled identically. On the bad event the bounded payoff costs
at most two. This proves FPS8, uniformly in the initial law and alpha.
For smooth compact probes, A_m phi is globally Lipschitz: derivatives
commute with the scalar collision operator and its centered-difference
bounds, while the compactly supported transport term has bounded
phase derivatives. Thus D is finite as asserted.

## 5. Likelihood stopping: approximation and enriched cost both survive

For the finite annular change, the likelihood's squared drift is
`Z² integral_E (q_new-q_old)²/q_old nu`. Its structural bound and
Gronwall give E Z_T²<=H_E uniformly in alpha. Finite-rate exponential
bounds also justify the true-martingale property conditionally on the
initial sigma field.

Stopping at the first exit of [B^(-1),B] leaves the density between
(rho B)^(-1) and rho B. Continuous crossings land on a barrier and
one-jump overshoots are bounded by the structural row ratio. On an
upper exit, Z_tau>=B and optional sampling of the original likelihood
and its square give

    Q(upper exit)=E_ref[Z_tau 1_upper]
                 <=B^(-1)E_ref Z_(tau wedge T)²<=H_E/B.

On a lower exit, Z_tau<=B^(-1), giving the other term. The stopped and
unstopped laws have the same exit probability and agree in density on
no exit. Their bounded-payoff difference is therefore at most twice
that probability. The vector error includes the harmless sqrt(n)
factor when choosing B. A fixed B pays the required accuracy uniformly
in alpha.

For sharp cost, use the EXISTING enriched field decomposition. Finite-
annulus Girsanov adds precisely one half the even row difference paired
with D_w U to its source, only before the likelihood stop. The original
continuous martingale part has zero covariation with this purely
discontinuous likelihood. The added source variation is bounded by
C K. Bounded density by rho B transfers the raw curvature and squared
source/curvature cost with only that fixed factor. The own-law range
and new source L2 bound promote the new martingale. Thus the stopped
vertex laws are actual enriched laws of cost C_family alpha, with no
classical differentiation of U.

## 6. Exact mixing, coercivity, and the scope of the conclusion

The two successive vertex errors total at most r/2, so the stopped
hull still contains B(0,r/2) by its support inequalities. Finite convex
mixing of those ACTUAL laws realizes zero, or any point in that ball,
exactly. Each component has the same initial tagged phase distribution;
an initial independent mixture coin preserves it and the enriched
class. Cost is affine in the enriched law. This proves FPS3 without
an unattained-law or approximate-residual substitution.

Selecting the adverse point of this ball for a dual multiplier c gives
V_alpha(c)<=alpha(C_family-(r/2)|c|). Since V_alpha(0)>=0 and the value
is finite continuous concave, its global maximum is attained in a
fixed family-dependent ball, uniformly in alpha. Thus the former
fixed-finite-family amplitude obstruction has been removed.

The displayed size estimate follows from
`delta^(-sigma)~(D/r)^(2sigma/(2-sigma))`, the exponential H_E bound,
and B of order sqrt(n)(H_E+1)/r. The constants may be very large and
involve the smallest Gram eigenvalue as well as derivative norms.
The note correctly makes no complexity-uniform claim.

Finally the stopped vertices and mixtures have two-sided bounded
densities relative to the SAME baseline. These measure inequalities
pass to any simultaneous weak limit on the tagged physical path space.
A fixed-family limit is therefore equivalent to the selected baseline
limit and inherits its same readable bit and baseline-good deterministic
times. The family-dependent density bounds need not remain controlled
as more or finer probes are imposed. The countable passage and its
possible loss of readability remain genuinely unproved.
