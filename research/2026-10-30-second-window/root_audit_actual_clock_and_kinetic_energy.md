# Root reconstruction of the actual clock lift and kinetic inverse energy

Date: 2026-10-30. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in the stated existing-law and nonconcentration
scopes.** This is a written independent reconstruction, not formal
verification. The exact unrestricted target remains unresolved.

Frozen sources read in full:

| Source | Git blob |
|---|---|
| clock_same_law_infinite_activity_lift.md (SLC) | 0ac7846692123919dd33a0fde7ac3a9e86608b18 |
| geometry_kinetic_replica_inverse_energy.md (KRE) | dabadf147a1e228a8a8a8384ab2efd01c5bafd71 |
| clock_operational_bridge_and_endpoint_bounds.md (OBC) | c8eef48671aee1e599c0e1840f5c5c3b80b1c0b4 |

GTC's frozen-row construction, blob
`86fa7af3b306a4043b5df81885b1d35ffba045de`, was reconstructed directly
and has the separate geometry audit. JKE and FSC have the separate
independent audit `geometry_audit_joint_clock_kernel_and_spatial_crossing.md`.

## 1. The marked clock preserves the original law

The Gaussian-mixture conditional size density is inverse gamma with
shape (d+sigma)/2 and scale |w|^2/2. Multiplying it by the original
compensator cancels precisely the stable radial factor. The predictable
tail transport then changes a_t(u)nu(du) to the single deterministic
measure nu(dq); the endpoint density remains the stated bounded tilt.
The marking is progressive, so it does not disclose future original
marks. The standard finite-band exponential calculation gives Poisson
future increments independent of the ENTIRE enlarged own past, not
merely the Poisson law of the clock as an unfiltered random measure.

This independence implies causality of the full-clock conditional path
kernel on countable raw-history generators. In a conditional product,
integrating all other coordinate-past tests leaves only a clock-past
factor. Each original coordinate martingale therefore remains a
martingale in the product past filtration. This step by itself would
not identify the simultaneous endpoint correlations; SLC does not stop
there.

## 2. The Palm identity pays the simultaneous-jump interface

At a finite-band clock event, average a full-clock test over the
independent future after that stopping time. The resulting test depends
only on strict clock past, the distinguished current mark, and strict
own history, so the marked compensator applies. Mecke's formula on the
other side inserts exactly that distinguished atom. Restoring the
independent future on the compensator side yields SLC7 as an identity
of history-and-endpoint kernels.

The full-clock test can depend on the inserted time and size. Deleting
the distinguished atom recovers the original configuration, so these
tests determine the required kernel identity. On each finite band,
the inserted-configuration law is absolutely continuous with respect
to the original Poisson law, with the band count as density. Thus the
argument does not evaluate an arbitrary conditional-law version on an
uncontrolled null set. Countable band exhaustion handles infinite
activity and the common exceptional set.

Tensorizing this identity gives the product endpoint compensator at
each shared atom. Joint integrability and individual sign symmetry pay
the change between joint-vector and marginal truncations; their drift
difference is an integrable odd term. Zero diagonal continuous
covariances force zero joint continuous covariance. These checks give
the actual GTC joint kernel for the exact given marginal law.

The standard-Borel own-history hypothesis is necessary for this
disintegration argument and is stated explicitly. The result does not
claim a construction on a non-disintegrable abstract probability space,
nor convergence to a selected law from arbitrary cutoff approximations.

## 3. Actual inverse spread and all affine hyperplanes

The frozen bridge has covariance between ell2 q and upp2 q on every
orthogonal projected subspace. For inverse radius power beta, the
negative trace term dominates the radial Hessian term when
m ell2>=2(beta+2)upp2. Integrating the bridge expectation over a clock
band of size R^2/m gives the exact negative power R^(-beta-sigma).
Bounded-test Dynkin at epsilon>0 and Jensen give SLC12; monotone
convergence now removes epsilon with no cutoff condition.

For each deterministic velocity direction, the same proof has rank
N-1 and constants uniform in that direction. A sphere net on the
event that the centered configuration has norm at most A uses at most
C(A/r)^(d-1) points. Choosing beta>d-1 makes the union bound vanish.
The resulting assertion concerns the entire rank-deficient configuration
set. Under conditional iid, any affine hyperplane of positive
conditional mass would give that set positive product mass. This
justifies the quantifier over EVERY clock-dependent affine hyperplane
without an unproved measurable choice of its normal.

## 4. The all-order kinetic inverse potential

For k=1+sigma, the function |U|^(2k) is C2, including U=0. The three
velocity Hessian terms in KRE2 have exactly the displayed coefficients.
Discarding the nonpositive middle term and using |U|^(2k)<=H gives
KRE5 under n ell2>=2(beta+2k)upp2.

The decrement does not follow from that sign alone at U=0. KRE3
correctly supplies the missing quantitative step: for q~R^2/n and
bridge time in [1/2,1], the second moment is bounded below by a fixed
multiple of R^2 and the fourth moment is at most K4 R^4. The fourth
moment follows from Ito applied to |U|^4, with coefficient
2(n+2)upp2 q. Paley--Zygmund and a fourth-moment upper-tail cutoff
therefore leave a positive probability annulus. On this annulus the
negative drift integrates to a fixed multiple of R^(-beta).

The exact transport is bounded by
beta sqrt(a)/k times R^(-beta-sigma), because |U|<=R and
sqrt(a)|Y|<=R^k. Choosing a small absorbs it at every stable order.
All required derivatives and physical drift are bounded at fixed
epsilon. The finite-cutoff restriction epsilon^2>=n delta is essential
in that setting. SLC now independently supplies the actual infinite
kernel, so the same estimate also applies directly to the original-law
replicas and epsilon can be removed there.

## 5. Filling infinitely many actual jumps

Given the clock, an ordinary Brownian bridge conditioned on the actual
endpoint, followed by GTC's conditional-mean map, has precisely the
required tilted path law. Its auxiliary path is sampled independently
of the remaining original history given the endpoint; this introduces
no future information in the operational filtration before the bridge
endpoint. The endpoint itself retains its original value.

At fixed clock, the total sum of sizes is finite. Centered endpoint
increments have conditional second moments bounded by C q; hence
finite-band sums are martingales and their small-size tails converge
uniformly in conditional L2 by Doob. The original semimartingale jump
reconstruction identifies the limit. Summable Gaussian bridge-excursion
tails pay continuity at every accumulation point. Conditional increment
energy on any operational interval is bounded by C times its length,
using complete filled intervals and at most two partial end intervals.
This excludes an extra singular quadratic-variation part on the clock
range. The operational covariance bounds therefore hold on the entire
interval in the stated almost-everywhere sense.

The original initial velocity need not be integrable; the martingale
construction concerns its increment. A fixed-clock horizon has finite
conditional increment energy. Unconditional large-jump moments are not
inserted into this argument.

## 6. Endpoint barrier, stable moments, and the physical-time distinction

The inverse clock is continuous and constant on filled intervals.
Stieltjes change of variables gives Xhat=X0+integral M d tau; integration
by parts gives both the Galilean identity and the fixed-terminal
formula. Position is genuinely frozen inside a filled jump.

For the deterministic-direction barrier, write D=L L^T and H=L A L^T.
Differentiation gives the trace expression
p tr(B^-1 D)-kappa tr(B^-1 H) and the quadratic expression
-kappa z^T B^-1 D B^-1 z+2kappa^2 z^T B^-1 H B^-1 z.
Both are nonpositive for p=ell2/(2upp2), kappa=1/(2upp2).
At fixed positive E the test is bounded, so the stopped inequality
passes without an initial moment or a density assumption.

The position covariance proxy is exactly sum q(t-r)^2. Its stable
Laplace exponent integrates (t-r)^sigma over physical time, giving
t^(1+sigma)/(1+sigma). Mellin integration pays every negative moment.
For the full phase Gram matrix, pairing one early and one late clock
window gives det G^(2)>=t^2 A_t B_t/4. Their independent stable negative
moments verify the full kinetic scaling in OBC15.

Finally, the base Palm identity is exact because physical X is
continuous and f(t,X_t) is predictable for Borel f. It is constant
inside each bridge, so summing q times that value and applying the
clock compensator gives OBC16. The kinetic current still acts through
d tau, while operational covariance acts through du. Neither the
identity nor the endpoint barrier converts the former into the latter.
The claimed positive-power estimates are compatible with singular
measures and do not close spatial uniform integrability or the target.
