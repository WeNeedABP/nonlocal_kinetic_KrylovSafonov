# Independent audit of multidimensional switching-time minorization

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Candidate: `root_multidimensional_switching_minorization.md`, MSM1--6,
exact blob `0b26a292f820e9b5fcf2ba1db0cc47e71cfb2e23`, with the 3d-jump
construction, midpoint cancellation and MSM11 constant.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent child reconstruction
of the parent's extension. The auditor authored the earlier scalar
STC mechanism, so this is not independent discovery of that scalar
idea. The multidimensional covering, deterministic time/mark-dependent
row extension and volume constant were checked separately from the
parent's derivation. No formal proof assistant was used.

SCOPE_CHECKED_AND_NOT_CHECKED: all claims MSM1--6, for deterministic
additive even stable-comparable velocity rows and deterministic Borel
velocity-only transport with bounded error. No arbitrary-row target
application, stopped-cylinder estimate or full-density assertion was
checked or inferred.

VERDICT: NO_GAP_FOUND.

## AMA1. Actual channel and residual probability

For |w|<=Q0, the lower row is at least lambda Q0^(-d-sigma),
so a0=(lambda/2)Q0^(-d-sigma) is indeed dominated by every time row.
Both the channel and residual are symmetric. Deterministic intensity
measures allow their construction independently with actual sum equal
in law to the required additive process. This is stronger than a
formal floor subtraction for a state-dependent law, and that extra
restriction is explicitly retained.

For the residual, marks above M/2 have rate bounded by C M^(-sigma).
The centered marks below M/2 form a square-integrable vector martingale
with E|M_T|^2 bounded by C T M^(2-sigma). Doob's inequality gives
the claimed C T M^(-sigma) maximal estimate after numerical-radius
adjustment. Neither bound depends on Q0. Therefore selecting M before
the finite-channel radius is legitimate and ensures P(G)>=1/2 without
a circular good-event argument.

## AMA2. Exact schedules, marks and final velocity

There are 3d chronologically ordered jumps in disjoint bands. The
Poisson Janossy density is exp(-lambda0 T) a0^(3d) times their time
and mark volumes, without a factorial. Every mark except the last
is integrated over a d-dimensional unit ball; n=3d-1 is the correct
count. Before the last mark, the ideal cumulative offset is R e_d
plus the sum of at most n unit errors. Hence its required last mark
has norm at most R+W+n, exactly as stated. The final-velocity variable
is an affine translation of the last d-dimensional mark, with absolute
Jacobian determinant one.

The final mark is independent of the reserved middle times after
conditioning on residual B and target z: B_T does not depend on those
times for this additive residual law. This is the crucial chronology
that would fail for general original rough rows.

## AMA3. Reconstructed fragile vector covering step

In a block of length Delta, t^-+t^+ lies in
[23Delta/24,25Delta/24], so the midpoint m lies in
[23Delta/48,25Delta/48]. Its distance to both endpoints of
[Delta/3,2Delta/3] is at least 7Delta/48. The radius Delta/8
Euclidean ball about the vector of midpoints lies within the whole
product time box.

Moving the middle time of block i by a signed amount a replaces a
velocity offset by that offset plus z_i^0 for an interval of signed
length -a. All later cumulative marks agree. Thus the affine part of
the endpoint changes by -z_i^0 a. For the bounded b=g-v part, the
two integrands differ only on that interval and their difference has
norm at most 2r. Summing the disjoint block intervals gives

    |E(tau)-E(eta)|<=2r sum_i |tau_i-eta_i|
                      <=2r sqrt(d)|tau-eta|.

This is valid for Borel g; no hidden velocity continuity occurs.
The error matrix A-2R I has columns of norm at most one, hence
operator norm at most sqrt(d). Both singular-value bounds in MSM6
follow.

At the midpoint schedule, the ideal -R e_i and +R e_i offsets have
equal durations in each block. Their position contributions cancel
before summing blocks. Cumulative nuisance errors are at most n,
and after the final reset the actual offset is w, bounded by W.
This proves the R-independent C0 bound. Choosing R without this
cancellation would have been circular; the candidate uses it correctly.

The map Phi_y has norm displacement at most
(C0+rT+Y)/(2R-sqrt(d)) and Lipschitz ratio at most
2r sqrt(d)/(2R-sqrt(d))<1/2. MSM8 therefore makes it a self-map
contraction on the closed allowed ball. The unique fixed point solves
H(tau)=y. This is joint d-dimensional covering, not an invalid product
of separate coordinate coverage statements.

## AMA4. Measurability and measure constant

For fixed residual path, the shifted path V^(tau) is jointly Borel in
the time and scheduling variables. Composition with Borel g and
integration give a Borel endpoint map, and the explicit interval
estimate makes H continuous and Lipschitz in tau. The dependence on
the nuisance marks, outer times and final z is measurable as well.
No measurable choice of the fixed-point inverse is required: Fubini
uses Borel preimages of Borel target sections.

The outer-measure cube-covering estimate is valid even when an image
is not initially asserted Borel. One can apply it directly to each
cube's intersection with the parameter box, picking a point in that
intersection to bound image diameter. This avoids any need to claim
a vector-valued extension with exactly the same Lipschitz constant.
All extra numerical factors can be absorbed in the stated C_d.

The 2d outer time bands each have length Delta/24. Integrating their
volumes, the n nuisance unit balls and the final velocity, and then
using P(G)>=1/2 gives exactly

    exp(-lambda0 T) a0^(3d) omega_d^(3d-1) (Delta/24)^(2d)
           /[2 C_d L_H^d]

as the lower phase-density-component constant. The d reserved time
volumes are replaced by the spatial volume bound, not multiplied
again by the full middle-band lengths.

## AMA5. Uniform time interval and scope

On T in [T_a,T_b] with T_a>0, take the residual bound and C0 at the
larger endpoint and the parameter-ball radius at the smaller endpoint.
A single sufficiently large R and Q0 works; exponential and band
prefactors have positive uniform bounds. Fubini then gives the stated
time-integrated occupation estimate, also after deterministic time
shifts of the measurable rows and transport.

The conclusion is fully consistent with a spatial atom from a flat
velocity band: it asserts a positive component supplied by selected
larger excursions. It does not imply full absolute continuity or a
scale-invariant altered-transport Holder estimate. The source-dependent
residual and physical-position-dependent transport limitations are
correctly stated and remain load-bearing. No repair to the proof is
required within its stated proper class.
