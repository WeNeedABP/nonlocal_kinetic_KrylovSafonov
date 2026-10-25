# Whole review of the implicit many-copy kinetic radius

Reviewer: `/root/signed_flux`. Date: 2026-10-25.
Frozen source: `many_copy_kinetic_log_radius_20261025.md`,
`71d35fb2d70e86a4dc66330d71214f1d84897824`.

Verdict: **NO_GAP_FOUND for KLR1--KLR4.** The reviewer independently
reconstructed the whole source. This is not formal verification. The
reviewer simultaneously derived an explicit-radius variant from the same
MLS/root discussion, so conceptual provenance is shared; the implicit
radius and the displayed proof here were authored by compactness_rigidity.
The verdict concerns the pointwise full generator, not rank selection or
the target estimate.

## KRA1 — Implicit differentiation and kinetic transport

For F(Q,S)=Q^sigma(Q-S), the Q derivative is
Q^sigma a with a=1+sigma-sigma S/Q in [1,1+sigma]. This proves uniqueness,
smoothness, Q_S=1/a and the stated lower bounds. Differentiating t=S/Q
gives t_S=(1+sigma)(1-t)/(Qa). Consequently
d(log Q)/d(log S)=t/a is increasing, as its derivative with respect to t
is (1+sigma)/a^2. The logarithmic convexity and all zero-radius limits
in KLR2 follow.

Since transport differentiates only Z, its exact contribution is
2 X dot V/(Q^(1+sigma)a). Substitution of
|X|<=Q^((1+sigma)/2)sqrt(1-t) and |V|=sqrt(Qt)
leaves 2sqrt(t(1-t))/a times Q^(-sigma/2), which is uniformly bounded.
The velocity-dominant endpoint t tending to one causes no singularity.

## KRA2 — Good coordinates and negative logarithmic cost

A centered particle jump has norm l|w|, l^2=1-1/n, and inner product
V_i dot w with the centered velocity vector. The good-coordinate threshold
and sum of squared components leave at most eight bad coordinates. At a
good coordinate the product of the two receiving squared velocity radii
is at least S^2; KLR2's convexity therefore proves the full-radius
nonnegative centered increment, not only a local Taylor sign.

On the annulus 4sqrt(Q)/l<|w|<5sqrt(Q)/l, each receiving velocity norm is
larger than3sqrt(Q), so the receiving implicit Q is larger than9Q.
The centered log increment is at least2log9. The even-generator factor
one half and the annulus stable volume give the asserted structural
positive lower bound for each good coordinate.

For a bad coordinate, normalization to Q=1 gives S<=1 and Z=1-S.
In a fixed sufficiently small jump ball, |S_new-S| is small, and
Q_S<=1 keeps Q_new uniformly away from zero. Further differentiation
of Q_S=1/a bounds g' and g'' for g(S)=log Q; hence the velocity Hessian
is bounded independently of n and epsilon. The negative second difference
is O(|w|^2), integrable because sigma<2.

On the remaining bounded annulus the square-completion inequality gives
Q_new>=l^2|w+V_i/l^2|^2. The negative logarithm has a uniformly integrable
translated point singularity in every d>=1, and the stable weight is
bounded away from the origin on that annulus. For |w|>=3/l the receiving
norm is at least two, so there is no negative contribution. This checks
the uniform bad-coordinate bound, including its dependence only on
d,sigma,Lambda.

## KRA3 — Summation and exact application scope

Summing n-8 positive contributions and at most eight negative ones gives
KLR3.3. Increasing n absorbs the kinetic transport constant and proves
the displayed positive full generator for every configuration. Far-jump
logarithmic integrability and epsilon>0 justify the principal-value test.
No continuity of the base-dependent coefficients or pair symmetry is used.

The source correctly separates this pointwise theorem from Dynkin's
formula, which still needs actual endpoint and localization bounds.
It also retains both important geometric limitations: fixed particles
have no rank-selection boundary, whereas selected blocks do; and joint
phase spread does not by itself exclude broad velocities at a common
spatial position. A truncated generator can use the proof only while
its positive annulus remains retained. No projected density or Holder
claim is included in this audit.
