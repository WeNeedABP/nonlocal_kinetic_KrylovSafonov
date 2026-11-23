# Independent audit of same-clock forecast-lattice separation

Date: 22 November 2026. Reviewer: `/root/original_communication`.
CANDIDATE_VERSION: `root_forecast_lattice_velocity_reset_spatial_separation.md`,
Git blob `e326bd2fcc586280832b0e76adc77fe2ed87ba92`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent line-by-line reconstruction
by a separate agent; not formal verification.
VERDICT: **NO_GAP_FOUND in the stated auxiliary range 0<sigma<1**.

## Literal construction and martingale

At a reset the unique barycentric rounding to neighboring lattice points
has mean equal to the actual forecast B_j, and variance
`(B_j-left)(right-B_j)<=L^2/4`. Dividing by Delta gives the stated
mean-zero velocity increment and bound r^2/4. This includes the initial
reset for the half-shifted lattice, where the two velocities are the
appropriately weighted neighbors of zero. Fresh randomizers and independent
future stable increments give the discrete martingale property.

Doob therefore bounds only the reset martingale, as required; no second
moment of the full stable process is used. The path identities F1 are exact
because the same stable noise drives the intervening segments and position
does not jump at a reset.

## Ordinary-time tube calculation

The identity `X_(t_j)=Y_(j-1)+I_j` follows by integrating the post-reset
velocity over one interval. Substituting
`Delta V_(t_j)=Y_j-X_(t_j)` in the next partial interval gives precisely
F7, including its `(1-theta)I_j` term. There is no omitted carry-over
noise. The first interval is separately discarded with mass Delta.

The stable maximal bound is applied to the preceding and current
interval separately at each observation time. Its total cost is
`C Delta eta^(-sigma)` after integration over time; multiplying by the
number of intervals would be an incorrect and unnecessary union bound.
The actual bounded-velocity event and F6 give
`|Y_j-Y_(j-1)|<=Delta R+e`, hence the integer slope bound used in F8.

For every fixed R the discarded velocity probability follows from
`sup|V|<=sup|J|+sup|M|`, the stable maximal tail at horizon one, and
Doob. Since position is the time integral of velocity from zero, its
restriction to [-R,R] is legitimate on that same event.

## Calendar-time separation and total variation

An intersection of the two spatial tube families forces F11. For fixed
nonzero integer m, the map theta -> m theta modulo one preserves uniform
measure on [0,1), so the exceptional phase measure is exactly `8e/L`
when the radius is below one quarter. There are at most 4K possible
nonzero differences of slopes. This gives F12 and its exponent b-2p.
The phase proportion has exactly the same total physical-time length
when repeated over N intervals. The observation time is retained throughout.

Outside this deterministic exceptional time set, A_0 and A_(1/2) are
disjoint. Each occupation is a probability with time marginal dt and
places at least `1-eps_(N,R)` on its own set. Splitting the common mass
over A_0 and its complement bounds it by `2 eps_(N,R)`. The quadratic
overlap is pointwise no larger than the common mass. The ordered limits
N first, then R, are sufficient for F2 and the total-variation limit two.

For the reference comparison, counting at most `C(R/L+1)` intervals
per arithmetic lattice and at most 2K+1 slopes gives F14. The integrated
stable reference has the displayed characteristic exponent, hence a
bounded spatial density on every time strip bounded away from zero.
The small initial time strip has its literal mass. The ordered limits
N, R, then the initial time cutoff prove the claimed maximal total-
variation separation from the reference.

## Scope retained

All exponent intervals in F3 are nonempty precisely for the claimed
sigma<1 range under the displayed crude `N r^2` variance bound. The
construction makes no native source, complementary-height, original
receiving-energy, or genuine contact-geometry claim. It consequently
excludes only the stated generic inference from small velocity-reset
variance and continuous position to same-clock spatial overlap. It does
not refute the classical PDE target or the stronger VCR hypotheses.
