# Root audit of the fixed Student collision scope correction

Date: 2026-11-09 UTC. Auditor: `/root`.

Frozen source: FSS, `notes/fixed_student_collision_scope_clarification.md`,
blob `0e44acd85deb491bc337a7d67e39a6fa2b5ee683`.

Verdict: **CHECKED scope correction.** This corrects an overbroad
description in the earlier FST source and root audit, not the exact
tensor identities proved there. The frozen earlier bytes are retained.

Root inspected the precise LAR17--18 bound in
`positive_laplace_angular_receiving_refit.md`, blob
`172a5475a8568ade81dfd2e820f3d086007c6761`, and BVS's explicit use of
STP11 in `broad_velocity_observation_signed_spatial_current.md`, blob
`c77a8da6001003fd21ad3bdf1e1a70b9a60273e4`. They already bound the full
fixed vertical Student collision contribution by a fixed multiple of
the observed risk, with a retained stable negative square in LAR.

There is also a direct check from FST itself. The colorwise bounded
Student tensors give `N1-uN=P u(1-u)(A1-A0)` with bounded A_i. The
relative Hessian estimate is `|D_v^2u|<=C u(1-u)`. Their pairing is
therefore bounded by `C int P[u(1-u)]^2<=C Risk(P)`. The finite outer
current is already controlled. Hence the sentence in the earlier root
audit saying that these estimates do not automatically pay the fixed
label covariance is too broad in this particular fixed Student regime.

The complete transport correction remains `div_x J_H`, equivalently
the mixed derivative `-partial_x partial_v S_H`. The fixed vertical
score bound supplies no spatial derivative bound. The signed spatial
current and its complete faces remain the actual critical obligation.
For the Gaussian observation the label only has moment bounds and the
mixed term has a different exact form; its separate entropy analysis
is not a reopening of the already controlled Student collision clock.

Navigation should use this correction when describing FST's frontier.
Its same-law native alignment estimate remains valid and potentially
useful. No target estimate or new collision theorem is claimed here.
