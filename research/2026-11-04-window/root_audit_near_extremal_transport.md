# Independent audit of native near-extremal transport

Date: 2026-11-04. Reviewer: /root.
Candidate: `core_near_extremal_transport_envelope.md`, Git blob
`a2df8ab8a4492258f59e4dff574ade80b5dc83b0`.
Verdict: **NO_GAP_FOUND within the stated selected-curve scope.**

The two upper bounds on a centered velocity difference are respectively
`2B|w|^2`, from the quadratic contact, and twice the global maximum gap.
Splitting the stable integral at `sqrt(D/B)` gives exactly
`C B^(sigma/2) D^(1-sigma/2)`. Its exponent is below one; the Bihari
calculation, rather than an ordinary linear Gronwall bound, is required.
The original backward equation then bounds the negative curvature from
above by transport plus this paid positive part and the true source.

Keeping a maximizing velocity fixed during a short free flight is an
admissible competitor at its endpoint. Taylor expansion therefore has
the displayed favorable envelope sign. For each fixed classical native
realization, the remainder is uniform on the compact reached by the
Euler polygons. One can stop on a larger compact, obtain the Bihari
bound there, and use the resulting velocity bound to remove the stop.
The mesh limit precedes all native-family limits.

With `B=A H^(-2/sigma)`, Bihari gives `D<=C A`. Hence every chosen
velocity stays within `C H^(1/sigma)` of its fixed center. Uniform path
convergence and weak convergence of the velocity occupations give a
relaxed active-set measure. Continuity of the finite-radius curvature
functional and the closed active graph pass the integrated scalar
inequality. The same positive-curvature bound pays its integral by
`C A`; no extra fractional loss remains after this choice of B.

This constructs selected limits of the Euler polygons. It does NOT
claim the inequality for every solution of the convexified differential
inclusion. That distinction is necessary: directional inequalities of a
nonsmooth envelope need not persist along an arbitrarily averaged
direction. The written source explicitly preserves the construction.

For a common receiver set, average the centered difference over a
symmetric increment ball. The average receiving deficit equals the
source deficit minus one half the averaged second difference.
Nonnegativity of the global deficit allows restriction to any fixed
receiver subset, while the stable density has a positive lower bound
on the bounded increment ball. This gives NET14 and, after integration,
NET15 on the selected position path, including relaxed velocities.

The revised essential-source argument takes ONE fixed classical radius
larger than both the desired receiver radius and the uniform bound for
`sqrt(D/B)`. The possible positive Borel exterior contribution is then
`C D R0^(-sigma)<=C B^(sigma/2)D^(1-sigma/2)`. Finite-annulus Pucci
expressions pass from nearby equation points, with the classical
Hessian controlling the smallest marks. No measurable row is evaluated
at a prescribed exceptional point, and no exterior continuity is used.

The theorem gives neither an endpoint Jacobian nor a lower common
component for the occupations obtained by varying the center. A path
crossing at one time is insufficient for its ordinary-time receiving
budget. It also supplies no change-of-law bound for SCG/CSL's selected
jump process. These remain genuine open interfaces.

## Related natural-scale contact calculation

I also read and independently differentiated
`challenge_natural_scale_contact_barrier_cancellation.md`, Git blob
`4cf8f184ad0ab8d2bbb2cf70222b031c75801403`.
With `a=1/(1+sigma)`, the transport derivative of the normalized radial
velocity penalty has the claimed common scale `R^(a-1)`.
At the inward far configuration, each positive spatial-power barrier
has `T log Phi=-2M A0 R^(a-1)+o(R^(a-1))`; its stable generator is
lower order. The two logarithmic source costs therefore require
`C0>2M`, whereas strict far coercivity requires `C0<2M`.
The equality case supplies neither strict property. This is a valid
obstruction to that specific confinement repair, not to every native
contact argument and not a counterexample to the target.
