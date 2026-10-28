# Independent audit of critical and subcritical jump-tilt costs

Date: 2026-10-28. Auditor: /root/general_closure.
Source: coupling_critical_drift_tilt_cost.md,
git blob 7f6d64b5ede5fae2a8b01712e192cfad4ce30852.
DTC's likelihood and characteristic convention was also read in full.
Verdict: NO GAP FOUND in the stated bounded-relative-tilt class.

At sigma=1, splitting the absolutely convergent drift integral at r gives
C E^(1/2) r^(1/2) from the inner-ball second moment and C log(1/r) from
the outer bounded tilt. With r=1/E for E>=1, this implies
|b|<=C(1+log E); E<1 gives a structural bound by whole-ball
Cauchy--Schwarz. The claimed exponential large-b lower bound follows.

For the construction, the matrix integral of (w tensor w)/|w| has
eigenvalues comparable to log(1/r), by both stable bounds in every
direction. The choice ell=1+A|b| and r=exp(-ell) makes
eta=M_r^-1 b satisfy |eta|<=1/2 for a fixed sufficiently large A.
The odd angular tilt f=(eta.w)/|w| on that annulus realizes
integral w fK=M_r eta=b EXACTLY. Its squared budget is bounded by
C |b|^2 ell^(-2) exp(ell), hence by C exp(A|b|).
This remains valid for arbitrary anisotropic measurable even rows.

At sigma<1, the total first moment over the unit increment ball is
finite, giving the displayed uniform drift ceiling. A fixed-annulus
covariance is uniformly positive definite, so the proposed linear
tilt realizes every sufficiently small vector b and has cost
b^T M^-1 b comparable to |b|^2. Whole-ball Cauchy--Schwarz pays the
matching lower bound. The note correctly does not identify the entire
attainable vector set or its boundary.

All finite-budget drift integrals are absolutely convergent by the
finite local second moment. The tilt is predictable when b and the row
are predictable. The actual unit-truncation drift changes with the
POSITIVE sign integral w fK, as stated. Importing DTC means an actual
path-law change requires its deterministic integrable upper bound on
the predictable squared budget, or the corresponding stopped version;
pointwise finiteness alone is not asserted to give a global likelihood.
Bounded |f|<=1/2 makes the entropy/Hellinger integrands comparable to
f^2 and pays that imported likelihood criterion.

The final scope warning is correct: these are costs within bounded
relative changes on unit increments. They do not synchronize distinct
rough rows, supply a spatial shift quasi-invariance theorem, or exclude
every possible coupling. The terminal magnitude in DTC is bounded
at sigma=1 and tends to zero at sigma<1, so the supercritical logarithmic
divergence is not incorrectly transferred to these orders.

