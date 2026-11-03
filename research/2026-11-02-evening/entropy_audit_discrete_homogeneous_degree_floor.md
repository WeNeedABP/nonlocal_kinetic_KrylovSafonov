# Audit of the bounded-period discrete homogeneous degree floor

Date: 2026-11-03. Auditor: `/root/entropy_gate`.
Reviewed source: `copy_discrete_homogeneous_profile_degree_floor.md`,
Git blob `e9b708a549d2fa5b01c101b5caa11964c53dbcce`.
Result: **NO_GAP_FOUND** in DHP1--6 in its stated scalar stationary,
punctured-plane patched-viscosity scope. This is an auxiliary result.

## Normalization and the noncharacteristic compactness

For each a_n in (1,A], integral powers of a_n send every nonzero
point into 1<=r<a_n. Normalization on the common compact annulus
1<=r<=A therefore yields exactly |U_n(z)|<=r(z)^gamma_n. This pays
both local bounds and a common sub-sigma velocity-tail majorant.
It also sends both signs to that same compact annulus. After negating
if necessary, a value one is attained there and a nonpositive value
is attained there. Passing those points to subsequences gives the
two distinct extremal inequalities used later; no uniform lower size
of the negative sign is needed.

The ordinary parabolic theorem checked independently in the HPD audit
gives equicontinuity on every compact subset of v!=0, because x or -x
is the time coordinate there. A diagonal subsequence consequently
has one continuous limit g on that open set. Both half-relaxed
limits agree with g there. The argument makes no claim of compactness
on v=0, so it does not assume the centered lemma it aims to avoid.

## Scaling invariance of separate limits

If a_n converges to a>1, applying the exact scaling to a realizing
sequence and then applying its inverse proves equality, rather than
only one inequality, for each half-relaxed limit under delta_a.
If a_n tends to one, choose integers m_n with a_n^(m_n) tending to
an arbitrary b>0. The amplitude factor is

    a_n^(m_n gamma_n)=(a_n^(m_n))^gamma_n -> 1.

Thus both separate limits are continuously degree zero in that case.
In either case a fixed compact annulus contains representatives of
every dilation orbit. Upper/lower semicontinuity gives attained
global extrema there. The bounds -1<=U_*<=U^*<=1 are valid at every
fixed nonzero point because gamma_n tends to zero; the normalized
point sequences force max U^*=1 and min U_*<=0.

## One-sided nonlocal stability and saturation

At a strict upper patched test, nearby upper contacts for U_n converge
to the limiting contact. For marks outside the smooth patch, the
limsup receiving values are bounded by U^* at the limiting receivers.
The integrand defining M^+ is increasing. Reverse Fatou with the
common sub-sigma tail majorant gives the necessary operator upper
bound, hence v U^*_x-M^+U^*<=0. The lower test, M^- and Fatou give
v U_*_x-M^-U_*>=0. The one possible receiving mark at the origin has
zero Lebesgue measure; at a nonzero-axis contact it is also separated
from the singular zero increment. No convergence of actual kernel
coefficients is used.

At an attained global maximum of U^*, a constant upper test has zero
transport term and every receiving difference is nonpositive. The
strict positive lower kernel forces equality almost everywhere on
the whole velocity fiber; send the arbitrary smooth patch radius
down to zero to include its omitted neighborhood. Upper
semicontinuity then upgrades equality to every nonzero point on that
fiber. The lower-limit minimum has the analogous conclusion by lower
semicontinuity. These saturation steps require only the respective
one-sided viscosity inequalities.

If the saturated fiber has x!=0, its contracting dilation copies
have x_l tending to zero and remain saturated at EACH fixed v.
For a discrete factor this uses the entire original saturated fiber
at the velocities a^l v. At v=+1 and -1 the two limits equal the SAME
continuous g. Sending l to infinity identifies both axis values
with the maximum for the upper limit and with the minimum for the
lower limit. A fiber already at x=0 gives the same conclusion
immediately. Thus the two extreme values coincide, contradicting
one equal to one and the other nonpositive.

## Provenance and boundaries

The complete exact inherited ST and PSH sources were fetched and
read during this audit:

- `../../stationary_holder.md`,
  `6284deb73f74ef832b40ac7e9d3773ce692776c7`;
- `../2026-10-28-window/planar_stationary_holder_all_velocity_dimensions.md`,
  `ca515cb48068f2035f7e33d02cae35c98bcd2384`.

They already prove arbitrary-contrast structural stationary Holder
estimates for bounded classical solutions, scalar in the active
position coordinate, including arbitrary velocity dimension in PSH.
DHP correctly does not claim a first exclusion of classical stationary
counterexample families. The precise punctured-plane continuous
patched-viscosity formulation and half-relaxed bounded-period proof
are what this receipt verifies. No unproved extension of ST to this
viscosity/removable-point scope is assumed.

An unbounded sequence of logarithmic periods can lose the common
compact annulus and the fixed contraction. Genuine physical-time
dependence also prevents the x-as-time reduction used for g. Neither
case is covered, and no reduction of the unrestricted target to a
discrete homogeneous family has been asserted.
