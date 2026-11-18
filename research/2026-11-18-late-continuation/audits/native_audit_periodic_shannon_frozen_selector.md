# Independent audit of SHC31: the periodic true-Shannon frozen obstruction

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Source: `../notes/root_periodic_shannon_frozen_selector_obstruction.md`,
SHC31 version 2, exact blob
`21aae49dcf8b7b22babb691e41d8ce0396d68c4f`.

Verdict: **NO_GAP_FOUND at the stated frozen-source scope.**
This does not prove a macroscopic native counterexample or refute
PES15/NLA11. In particular SHC10 is a smooth transported calibration
field; it is not asserted to solve the original kinetic equation.
Its exact selected common row and the displayed local drift/source
inequalities are what the frozen argument uses.

## 1. Exact stable Fourier and periodic posterior argument

For Z=B-A and U=V+A, the stable exponent is
`a c_sigma int_0^1 |(s-1)xi+eta|^sigma ds`. At the torus modes
(1,1), (1,0), and (0,1), the Gaussian factors cancel in the proposed
independence comparison, while the stable exponents differ by the
strictly positive term `a c_sigma |2pi/P|^sigma`. This proves
nonindependence for every sigma in (0,2), without an invalid finite
stable variance calculation.

If every ratio in SHC2 were independent of eta, integrating in eta
would show that the conditional eta-density given s is invariant
under every corresponding shift L. Differences of those shifts
contain an open interval, so smooth positivity would force full
translation invariance and independence. Thus the selected L exists.
The change `(y_x,y_v)->(y_x-y_v,y_v)` is an invertible integer torus
map, and the physical direction D_1w changes only eta. The posterior
is genuinely noninvariant in that direction.

## 2. Whole-output and full-mark Shannon signs

The two positive periodic populations have bounded smooth true
logarithmic scores. Each backprojection B_i is bounded, smooth and
periodic in physical v. Its paired full-mark integrals are finite
by the second derivative near zero and boundedness at infinity.

The SHC5 pairing equals the ordinary translation-invariant entropy
current: summing the two original scores gives
`P KL(Ber(u(y))||Ber(u(y+D_1w)))`. Its orientation is correct.
The noninvariance makes D strictly positive. If N_- vanished, the
strictly positive Gaussian source density and continuity would make
both B_i midpoint-convex everywhere. Boundedness then makes both
constant, contradicting D>0. Thus N_->0 and
`A_abs=D+2N_-` exactly.

Choosing finite Lambda with `(1/2)D-Lambda N_-<0` is legitimate.
The smooth finite-M row is dominated by an integrable multiple of
the complete absolute paired curvature. Dominated convergence gives
SHC9, so one finite M already has a strict negative full current.
No selected output patch or deleted tail is involved.

## 3. Exact selector, material derivative and local native reserve

At t=0 the two spatial slices are flat in chi, including at EVERY
velocity receiver. Consequently the folded field is exactly
`alpha^2(C+M B_i(v))` there. Substitution into the exact CPB smoothing
denominator gives precisely q_M. This is one field-defined common
row, not a row chosen after inspecting an immutable tag.

Transport differentiates chi(x-tv) to zero. At the birth slices its
ordinary x and t derivatives also vanish before and after the compact
raw velocity average, proving SHC14 for every source velocity.
The full curvature is O(alpha squared) and the full jump square is
O(alpha to the fourth), uniformly along each Gaussian source slice.

The nonnegative time barrier in SHC15 can be chosen to dominate the
bounded local fold generator and the claimed strict local source.
There is no fold corner on these birth slices. The complete linear
reserve divided by alpha is O(alpha); the fixed-theta exponential
drift is O(theta alpha), and its full jump remainder is
O(theta squared alpha squared). These estimates use all actual
receivers at the birth. They do not assert a global fixed-future
source inequality.

## 4. Complete frozen current and exact limitation

The exact copy subtraction is aD. Since q_M is bounded below by
1/2 and a=1/16, it is also at most D_q/8. Hence both the exact
current `J_(q_M)-aD` and the sufficient expression
`J_(q_M)-D_q/8` are strictly negative as stated. The fixed-age
periodic raw replacement is O(alpha squared), and each fixed native
reserve displayed in the note vanishes, so neither changes the sign.

The result genuinely fills the missing true-Shannon calibration;
NGC's Brier calculation alone did not imply it. It rules out the
declared universal instantaneous source comparison. It supplies
neither the original classical equation for SHC10 nor the long
native history required by the target reduction. An actual-history
estimate remains a logically separate obligation.

## 5. Version 2: actual future obstruction for this transported template

I compared the frozen argument with version 1 and reread the complete
FHR31 first-record proof, exact blob
`d6a8bbb834c7aa901b4dc058dcfe8e0b396f942d`. The new scope sentence
does not change the frozen construction. Its Section 7 is a valid
application of that independently checked receiving theorem.

The bound `|W_alpha-chi(x-tv)|<=C_M alpha^2` is global, since both
periodic backprojections are bounded. It therefore includes every
true receiver, not only receivers near the original flat branches.
The exact material derivative is zero and the entrance bit error is
O(alpha squared). For the forecast coordinate `Y=X-tV`, the initial
velocity cancels and `dY=-t dV`. Hence the Gaussian entrance velocities
do not invalidate FHR's stopped maximal estimate or its common
first-record lower bound.

Under the stated genuine stop probability at most 1/8 for each tag,
the common receiving measure has mass at least
`c_sigma q_0 H^(1+sigma)/(R_0^sigma+q_1 H^(1+sigma))`.
The exact full-row identity gives
`|B_q W_alpha|<=q_1 A_W/2`; optional stopping includes the literal
receiving value. The triangle estimate at the common first record
therefore yields SHC20 with the displayed orientation and constants
absorbed into C_M. For fixed H its right side is strictly positive
for all sufficiently small alpha.

For small bounded H and fixed nonzero entrance-position radius,
`p_H>=c H^(1+sigma)`. The O(alpha) and O(alpha squared) work hypotheses
then give respectively `H<=C alpha^(1/(1+sigma))` and
`H<=C alpha^(2/(1+sigma))`. These are necessary conditions under the
small-stop premise. They make no assertion that the frozen negative
current persists through the shrinking interval.

Verdict for version 2: **NO_GAP_FOUND**, including the actual-history
nonextension of this particular transported template. The general
integrated current gate and the original regularity target remain
open. The original version-1 audit, blob
`7061952f82a5920979d7dd38788c131c7c758aa9`, is preserved at
`../versions/native_audit_periodic_shannon_frozen_selector_v1.md`.
