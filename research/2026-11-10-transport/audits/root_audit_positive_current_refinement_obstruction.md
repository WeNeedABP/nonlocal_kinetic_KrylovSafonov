# Independent audit of the positive-current refinement obstruction

Date: 2026-11-10 UTC. Auditor: /root.
Verdict: NO_GAP_FOUND in the frozen-prior method-obstruction scope.

Frozen source: notes/positive_current_finite_copy_refinement_obstruction.md,
Git blob 89f3d23a049dfb2c843332b83a90841ddaf5787f. Read completely.
The construction was independently reconstructed, including its signed
cancellation and the distinction from a native kinetic counterexample.

## Binary construction and smoothing

Each cell has exactly the prescribed duty-cycle mass
p_epsilon(x_k)=1/2+epsilon cos x_k. Summing the roots of unity gives
mean tag 1/2 for every N>=2. Subtracting a test's left-endpoint value
cell by cell gives the stated O(N^{-1}) weak approximation, with
the additional epsilon times supremum norm accounting for the change
of the duty cycle within a cell.

At either fixed positive stable-copy age, the kernel and its first
three derivatives are bounded on the circle. Apply that same test
estimate uniformly to translated kernel derivatives through order two.
Thus the actual binary posterior is C2-close to
1/2+epsilon exp(-kappa_sigma t) cos x, with error epsilon^3 after
choosing N last. Both fixed ages are covered by the same choice.
No fractional tag has replaced the explicit binary function.

The common coefficient q=q_0+(q_1-q_0)I(Z) is a single measurable
source-state row in the fixed interval and is increment-even. Since
I is a deterministic function of the latent state, its conditional
coefficient means given each color are exactly q_i. This construction
does not assign two unrelated rows to two overlapping phase states.

## Current and finite-refinement orders

On cos(o)<=-3/4 and pi/2<=|w|<=pi, the paired second difference
has a positive first-order term at least epsilon a_tau/2, while the
receiving square is O(epsilon^2). The posterior variance is bounded
below. Hence T_w>=c epsilon on this fixed positive-measure rectangle.

Globally, the C2 approximation gives
|d_w|<=C epsilon min(|w|^2,1) and
E_w<=C epsilon^2 min(|w|^2,1).
Their stable integrals are finite for every 0<sigma<2, proving the
two-sided first-order bound on the integrated positive current.

The posterior's mean is exactly 1/2, so Brier risk is
1/4 minus its squared mean-zero amplitude. The C2 error epsilon^3
creates only an O(epsilon^4) error in that squared amplitude.
At the two fixed ages the risk difference is therefore
epsilon^2(a_{tau/C}^2-a_tau^2)/2+O(epsilon^4).
Its leading coefficient is strictly positive for every fixed C>1.
This proves the failure of a uniform linear comparison with the
positive current, including an allowed fixed factor 1/tau.

FPI's exact matched-statistic lower bound has denominator
1+h A(o)/U(o), which stays uniformly bounded here because U is
bounded below and A(o)<=C epsilon. Its finite-learning gain is
therefore at least c_h epsilon. The proposed analogous comparison
for that gain fails as well, with its curvature selector retained.

## Signed cancellation and exact scope

For u_*=1/2+b cos x, the covariance is Delta(1/4-b^2 cos^2 x).
Its product with d_w has zero mean, since both the first and third
cosine moments vanish. The square has mean b^2(1-cos w), and its
product with the odd cosine part of the mean coefficient also
integrates to zero. Thus the complete signed current is exactly

    -[(q_0+q_1)/2+c_0] b^2(1-cos w).

The C2 error in the true binary posterior controls the full
integrand difference by C epsilon^3 min(|w|^2,1), so its stable
integral is O(epsilon^3). The signed current remains strictly
negative at leading order epsilon^2. Its positive and negative
first-order pieces cancel. The diagnostic consequently does not
exclude a signed scale comparison that preserves that cancellation.

Smoothing the coefficient at sufficiently fine scale preserves
its fixed interval and approximates it in L1. Positive-copy
convolution and the posterior lower bounds control the conditional
coefficient errors uniformly, so the positive-current obstruction
is not tied to coefficient discontinuity.

The prior is not asserted to solve the actual forward kinetic
equation for this row, and its striped field has no claimed small
native transport/curvature work. No bounded classical target
counterexample is supplied. This result rules out a generic
positive-part/FPI-gain refinement telescope; additional native
physical compatibility remains available and untested by it.
