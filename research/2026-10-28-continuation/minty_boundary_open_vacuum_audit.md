# Independent audit of open dual-vacuum rigidity

Date: 2026-10-28. Auditor: /root/minty_boundary.
Source: entropy_compatibility_open_vacuum_rigidity.md,
Git blob da9043ce3f2982b909f62c5d246959322fe6a9c9.
Outcome: NO GAP FOUND in EOV1--2 under their explicit local hypotheses.

The full source was read and both arguments independently reconstructed.
On an E'-filled open rectangle, the AC mixed and etaeta derivatives
vanish distributionally, so Phi=g(h)+beta eta. Convexity allows a
singular g'' initially; the proof does not discard it formally. If g
is nonaffine, its monotone subgradient range on an interior interval
contains a positive-length interval I. For every t in I the same chosen
h works for all eta in a smaller fixed interval J. Local supporting
planes are global supporting planes for a convex function, so conjugacy
puts every (h,eta), eta in J, in the subgradient of W=U+y²/2 at
(t,beta). This creates a vertical slice jump of at least |J| for every
t in I. The exact slicing identity for D_yy W then creates positive
mass on I times {beta}, contradicting W2,1. The full subgradient-image
localization stated in the source is needed and correctly retained.
Overlapping-rectangle exhaustion proves affinity on each connected
open vacuum component, without asserting anything on empty-interior E'.

For EOV2, continuity of Phi_eta fixes the band width to
beta_+-beta_-. Continuity of Phi_h then makes a' constant; differentiating
the lower-interface identity gives b''=(a')². Thus the ordinary Hessian
has determinant zero throughout the regular band. MDI's exact formula
r-u²=1/A11 is strictly positive at every ordinary finite Airy point
with A11>0, so the contradiction is correctly restricted to an ordinary
occupied region of positive area. Fractal interfaces, singular curvature,
and non-open interlacing are explicitly excluded from the conclusion.
