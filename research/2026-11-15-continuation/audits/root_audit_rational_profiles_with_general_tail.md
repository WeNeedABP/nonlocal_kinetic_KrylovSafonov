# Independent audit of rational profiles with general spatial tails

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND in RTA v1**.

Full source reviewed:
`../notes/alternate_rational_profiles_with_spatially_varying_tails_and_moving_poles.md`,
Git blob `a263b3b540f5e35fddf9af41b4dc7f7d13a13b39`.
The note is jointly authored by the independent-route and lag workers;
this root review reconstructs the argument independently. The exact
inherited XIH source and audit were read for the moving-pole application,
with the scope recorded in the accompanying RMP review.

## Exterior elimination

The moving-pole derivative remains an angular polynomial of degree
`m+1`, and physical interpolation nodes have `|v|<=C_m a(t)`.
The PDE therefore bounds its norm by `C_m a(t)^(-sigma)(M+H)`
without controlling `a'`. Subtracting `A(t,x)` inside each velocity
integral proves the same full exterior collision bound as before;
spatial constancy of `A` is unnecessary at that step.

Expanding `T(v)=f_t+v f_x` at the two exterior signs, its antisymmetric
quotient is
`A_x+(a U+a^2 W)/v^2+O(a^3||f_t||+a^4||f_x||)`.
Two fixed exterior velocities cancel the entire common `v^(-2)`
coefficient. The remainder is `O(a^(3-sigma)(M+H))`, yielding the
uniform bound for `A_x`. The symmetric exterior expression is
`A_t+aB_x+O(a^2||f_t||+a^3||f_x||)`, whose error is bounded because
`sigma<2`. Thus `A_t+partial_x(aB)=R`, with `R` bounded, is an exact
identity. No time derivative of the asymptotic expansion or pole
speed is inserted in these calculations.

## Threshold damping and interpolation

Positive spatial mollification gives
`||A-A_l||<=ClF`, `||(A_l)_x||<=CF`, and
`||(A_l)_t||<=C(1+a_*/l)F`. If the global amplitude of `f-A_l`
exceeds a sufficiently large multiple of `lF`, its tail value cannot
be active. The relative angular tail estimate locates every active
extremum at `|v|<=C_m a(t)` and makes both receivers in a larger
full velocity tail at most half the extremal amplitude. At an active
extremum `f_x=(A_l)_x`, so the physical transport is bounded by
`C_m a(t)F`. The complete lower kernel gives the claimed damping.
The scalar barrier above the threshold yields
`D_l<=C[l+a_*^sigma+a_*^(sigma+1)/l]F` after `1/4`.
The exponentially decaying initial excess is absorbed by the
`a_*^sigma` term. With `l=a_*^((1+sigma)/2)` this proves the
amplitude exponent `beta=min(sigma,(1+sigma)/2)`.

The same mollification at radius `sqrt(delta_t)` proves the uniform
time-1/2 modulus of `A`; its spatial modulus is Lipschitz. This uses
the bounded-flux identity and `a_*<=1`, not a nonexistent uniform
bound on `A_t`.

The first tail coefficient is a linear angular derivative of `f-A`
and is bounded by `C_m||f-A||`. Spatial Bernstein therefore pays
`B_x`, hence the actual `A_t` and transport source on the later strip.
For a fixed pole, the largest conservative slope exponent of `f-A`
is `1+sigma-beta`; amplitude interpolation gives
`beta/(1+sigma)=min(sigma/(1+sigma),1/2)`. The time-1/2 tail modulus
is at least as strong. No external parabolic theorem is needed for
this fixed-pole conclusion.

For moving poles the true fixed-position parabolic source is at most
`Ca_*^[-(sigma-beta)]F`. The already Euclidean XIH consequence,
interpolated against amplitude `a_*^beta`, gives
`alpha_par*beta/sigma`; the spatial exponent is `beta/(1+sigma)`.
The finite time cover, full exterior bound and a.e.-to-classical
extension are the same legal interfaces checked in RMP. If `a_*`
is bounded below, spatial frequency is bounded and the direct
parabolic slice argument handles arbitrarily small current poles.

## Conclusion and scope

The fixed angular degree architecture is closed even with an arbitrary
spatially varying tail and arbitrary C1 pole motion, under the stated
frequency/maximal-pole relation. The angular degree remains fixed in
RTA. Its proof does not extend by assertion to unbounded degree,
other velocity bases, or the unrestricted target.
