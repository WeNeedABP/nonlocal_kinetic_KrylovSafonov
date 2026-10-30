# Independent reconstruction of the recent-cohort covariance trace

Date: 2026-10-30. Reviewer: /root.
Frozen source: scalar_recent_cohort_covariance_trace_budget.md,
883317ab28d93ef52cc9f03d30dc763028048fb6.

Verdict: NO_GAP_FOUND for RCD1--RCD6 at their stated actual-population
scope. The elementary source-to-moment attempt does not close the
unsmoothed trace. This is a mathematical reconstruction, not formal
verification. Root posed the closing question but did not supply the
proof or the additive-stable birth example.

## 1. Source decomposition and normalization

The source-disintegrated continuations are the actual birth kernels of
the given positive population. Integrating a restricted birth measure
over its first delta units of age gives a submeasure of the full
occupation. Thus delta C_delta<=beta is exact. There is no cancellation
or a replacement semigroup in this step. In CVR it follows directly
from mu=H+T_a mu, with the fixed actual kernel and nonnegative H.
Dividing by delta is indispensable even when a is bounded.

The finite source restriction has all births at least delta_0 before
the end of the observation horizon. Therefore all ages used in the
comparison exist, and the normalized cohort has the stated fixed mass.

## 2. Actual moment comparison after base convolution

For every entry g of Xi(v)=exp(-|v|^2)(1,v) tensor (1,v), the functions
g, its first two derivatives, and v g are bounded. Pairing the actual
generator with g(v) kappa_epsilon(y-(t,x)) gives three costs after
integrating in y: the time derivative, bounded by C/epsilon; the
transport derivative, also bounded by C/epsilon because v g is bounded;
and Lg, bounded structurally by the centered small-mark and bounded
large-mark estimates. Additional finite resets cost only their rate
times 2||g||, so no reset mark moment enters.

The resulting integrated difference is at most
C h(1+epsilon^(-1)). Fubini over the original source and averaging
0<h<delta yield the matrix total-variation estimate RCD2.3. The use
of a matrix norm merely changes a fixed dimensional constant.

Direct Gaussian integration gives
A_gamma=3^(-d/2) diag(1,I_d/3), so its least eigenvalue is
3^(-d/2-1). Positivity of matrix convolution and the source domination
then prove RCD3.1 for every measurable observed unit direction. Taking
that direction to be a Borel minimum eigenvector is legitimate for
finite-dimensional measurable symmetric matrices.

Choosing delta proportional to epsilon for sufficiently small epsilon
leaves a fixed fraction of the newborn matrix on the left. It gives
V_beta(epsilon)>=c epsilon L, with exactly the displayed scale loss.

## 3. The NGB comparison retains the correct observed law

The bounded-source spine and its bounded Feynman--Kac weight allow
NGB to be applied to this fixed population with comparison constants.
On a compact velocity subset of positive mass, a unit vector (u_0,u_v)
either has small |u_v|, making its affine velocity expression bounded
away from zero, or defines a genuine velocity slab with width comparable
to the expression's absolute value. The arbitrary Borel normal bound
therefore leaves a fixed positive fraction of this mass outside a
width c epsilon^(1/(1+sigma)) slab. The weighted quadratic moment is
at least a constant times its squared width.

Independent time smoothing can be conditioned upon before applying
the deterministic-time NGB estimate. A strip with a positive age margin
and a slightly larger surrounding strip pay the time convolution.
This does not assert a time-slice density. Source-rate truncation
constants remain fixed in this argument.

Consequently the combined lower bound is proportional to
max(epsilon,epsilon^(2/(1+sigma))). Each term vanishes. Neither a
uniform positive covariance nor a bound on an unsmoothed eigenvector
field follows from this calculation.

## 4. Rank deficiency and the PWI split

Write a finite positive matrix measure as M=K tau, tau=tr M. Its polar
K is bounded and measurable. Under approximate-identity observation,
the normalized smoothed polar is a conditional expectation of K.
Approximate K in L1(tau) by bounded continuous matrices; continuity
of translations for the approximation and conditional contraction
then give L1 recovery without a convergence rate. The smallest
eigenvalue is Lipschitz in the matrix entries. This proves RCD5.1 when
the original polar is rank deficient tau-almost everywhere.

PSH supplies this only on the singular projected component. The source
correctly does not infer that the entire population has this property
from disjoint colors alone.

The complete-current compensated-integrability estimate bounds
integral det(M_epsilon)^(1/d), and Holder gives
integral_A lambda_min(M_epsilon)<=C D |A|^(1/(d+1)).
Substitution into RCD3.1 retains both delta^(-1) and delta/epsilon.
An arbitrary null carrier supplies no neighborhood-volume rate that
cancels those factors. No restricted-current boundary trace was inserted.

## 5. The actual additive-stable source diagnostic

For V_h=V_0+L_h and X_h=hV_0+integral_0^h L_r dr, integration by parts
gives V_h-X_h/h=integral_0^h(r/h)dL_r. Its scalar projections have stable
scale proportional to h^(1/sigma), hence truncated second moment at
most C h. The phase unit normal (-c,e)/sqrt(1+c^2), c=e.x/h, gives a
weighted squared defect bounded by the same truncated residual. Its
recent-age average is therefore O(delta).

This uses full additive stable noise and independent Gaussian birth
velocity, so it directly rules out an age-uniform conditional spread
constant after observing the exact base. Every fixed positive age of
this example has a density; it is not a counterexample to overlap or
to the original Holder theorem.

## Exact remaining obligation

A closing argument must add an age-current compression estimate, a
quantitative covariance-degeneration rate incompatible with the lower
bound, or a signed source/entropy identity that survives the same
limits. The proved moment comparison supplies none of those. The
unrestricted authoritative target remains unresolved.
