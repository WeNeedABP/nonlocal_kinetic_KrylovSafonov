# Reconstruction of the sharp-profile whole-space martingale realization

Date: 2026-10-27. Reviewer: `/root/fresh_noise`.
Candidate: `sharp_profile_relaxed_martingale_realization_20261027a.md`,
frozen Git blob `24bf43568433987c8b6f000bae1ca60d227d8b25` (MRP).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent reconstruction of the
complete candidate, with shared mathematical development disclosed. The
reviewer independently formulated the exhaustion/relaxed-control route
and discussed its moment, martingale, and clipping interfaces with the
author before the final file was read. The reviewer then read the full
candidate, reread the complete applicable TVA statement and its frozen
independent reconstruction, and checked the STE/DSC inputs at their
stated scopes. This is additional written scrutiny, not formal verification
or a blind independent discovery.

VERDICT: **NO_GAP_FOUND in MRP1--7 within the stated predictable-control,
whole-space martingale and BV-source scope.** No common Markov kernel for
separately conditioned branches, uniqueness in law, or overlap result is
asserted or inferred.

## MRA1. Clipping, growing compacts, and the top-time cap

On each growing equation cylinder, the global growth estimate allows a
clipping height C_T R_n^alpha that leaves receiving velocities through a
fixed larger multiple of R_n unchanged. At base velocities <=R_n the
changed receivers are a stable-tail distance comparable to R_n away.
Integrating their O(|v'|^alpha+R_n^alpha) discrepancy gives the claimed
uniform O(R_n^(alpha-sigma)) source. Since alpha<sigma this tends to zero.
No clipping is performed where it would alter a local touching value in
the equation cylinder.

The small time shift is selected separately on each growing compact by
continuity. It puts TVA's entire compact interval strictly below the
ancient cap while approximating the ORIGINAL unshifted u there. TVA's
exact-source statement supplies a global bounded smooth realization,
exact physical ellipticity, and a constant stable small-jump component
plus finite adaptive remainder. Its convergence is on the entire
selected compact, not merely on one fixed smaller set. These are exactly
the features used by the process construction. No Holder estimate for
the approximants has been imported.

The finite-adaptive law is run globally and then stopped at actual exit.
The color at the exit includes the true velocity overshoot. Initial
points outside the growing cylinder are stopped immediately; their
contribution is paid by the same moment argument below.

## MRA2. The moment and overshoot bounds really give uniform integrability

The bounded-jump compensated martingale has uniformly bounded L2 maximal
norm on a finite interval. The large-jump process has finite rate and a
finite beta moment for beta<sigma. Subadditivity for beta<1 gives the
uniform velocity maximum moment; integrating velocity gives the spatial
one. Symmetry removes the annular compensation drift.

Before exit, the stopped color is bounded by C(1+sup|Z^n|)^alpha because
its approximation is uniform on the whole growing cylinder. At exit its
global bound is C R_n^alpha and the actual phase supremum is at least
R_n. Thus the same growth bound holds there, including initial exit.
The condition 4alpha<=4alpha_0<beta gives uniformly bounded fourth
moments of the stopped colors. This pays square integrability and all
martingale-limit expectation passages; merely knowing the exit
probability would not have been enough without the color growth bound.

The jump split at r/2 gives the uniform Aldous increment estimate:
the rate of larger jumps costs C delta r^(-sigma), and the small-jump
variance divided by r^2 has exactly the same cost. Compact containment
and this estimate give path tightness and rule out fixed-time jump atoms.
The integral map from velocity to position is continuous for converging
bounded cadlag paths in this setting, so the limiting transport is retained.

## MRA3. Relaxed controls preserve the generator class and the filtration

The weighted measure `(1 wedge |w|^2)nu(dw)` is finite. Its L1 space is
separable, making the bounded weak-star control set compact metrizable.
For a smooth compact phase test, divide the centered second difference
by `(1 wedge |w|^2)`. The resulting function is bounded and continuous
in the phase point in L1 of that finite measure. This proves the claimed
joint continuity of the generator under weak-star controls, while the
compact velocity support bounds its transport part.

The control measures have the same atomless time marginal. Under a joint
Skorokhod representation, the path integrand converges for almost every
time, uniformly in the compact control variable. The remaining weak
control-measure integral has discontinuities only at the countably many
path jump times, to which every control measure gives zero mass. Past
control restrictions also have no endpoint atom. These observations
justify passage of the test martingales with tests depending on I, the
past phase path, and the past control record.

Disintegration followed by left time averages gives a predictable control
version. Barycentering in the convex weak-star control set preserves
ellipticity and evenness; a measurable representative can be chosen and
symmetrized without changing the associated integrals. The generator
martingale problem then identifies the jump compensator and drift.
Localized coordinate/product tests, together with the bound
`int_(|w|<epsilon)|w|^2 K dw <=C epsilon^(2-sigma)`, exclude an extra
continuous velocity covariance. The construction neither assumes nor
proves uniqueness of the martingale problem.

## MRA4. The exact u, its energy, and the retained initial label

On compact path events the stopped approximants converge to u(-t,Z_t)
by continuity and local uniform approximation. Exit probability tends
to zero. The fourth-moment bound makes this convergence uniform enough
to pass martingale expectations with bounded past tests. The drift
integral is bounded by T H_n->0. No fixed-time jumps and cadlag paths
extend the resulting dense-time identities to all times. Tests involving
the retained I remain legitimate throughout.

STE's distance outside [0,1] is alpha times a logarithm times a small
power of the phase radius. The spare beta moment pays both its first
and second moments uniformly in alpha. The elementary inequality
`r^2-r<=dist(r,[0,1])+dist(r,[0,1])^2`, followed by the martingale mean
identity, bounds the total martingale energy by C alpha plus the initial
label discrepancy. The separate inequality
`M_0-M_0^2<=|M_0-I|` is correct for either binary I.

The jumps of u(-t,Z_t) are exactly its receiving-velocity increments.
Their compensator energy is at most its full martingale energy. The
candidate correctly allows a continuous martingale component of this
merely continuous function of Z; its absence is not required.

## MRA5. The clipped source and the live posterior identity

For `clip(r)=r+r^--(r-1)^+`, the two convex corrections have predictable
increasing parts whose expected terminal values are bounded by the
corresponding terminal negative/excess parts of M. Their sum is
O(alpha). Jump compensators have a dt density, and continuous local
time is continuous, so the resulting signed source B is continuous
predictable finite variation. Clipping decreases every jump magnitude.

For completeness, the square integrability of the new martingale part
can be checked directly from Tanaka: its continuous quadratic variation
is at most that of M, and its jumps are the clipped increments. The
convex jump correction is bounded by twice |Delta M|, so its compensated
martingale is also square integrable. Thus the asserted decomposition
does not rely on the false general implication that an arbitrary L1
finite-variation correction to a bounded process has an L2 martingale part.

The retained label mean identity gives the uniform E|b-I| bound. The
field b is one global clipping of u and retains the exact same-time
modulus, so it meets the sharp-color premise of NBM after spatial reflection.

For a smooth phase test, its martingale part is purely discontinuous.
Its continuous covariation with the possible continuous part of b is
therefore zero. The product formula contains precisely the full original
jump cross term and the finite-variation source measure; no extra source
jump product appears because B is continuous. Positive-horizon copy
kernels smooth both measures. On compact observation sets their positive
densities and the weak equations justify the continuous-BV perspective
chain rule; phase cutoffs and the nonnegative/cross/source bounds remove
the observation cutoff. The source costs at most 2H E TV(B), and the
cross term is bounded by C sqrt(H T alpha), as claimed.

## MRA6. The resulting interface and its limit

The construction realizes each fixed-alpha ancient profile itself under
an actual predictable even stable-comparable law. It closes the loss of
a sharp modulus in ordinary TVA approximants and supplies a paid global
BV source after clipping. Conditional state averaging gives the same
one-time mixture equations and color currents because b(t,z) is single
valued. It does not promote a history-dependent control to a common
Markov generator for separately conditioned branches.

The macroscopic initial-label reveal current and the same-clock projected
overlap remain unresolved. Their absence from this auxiliary theorem is
explicit and is preserved by this review.
