# Independent audit of the complete subcritical-prior current

Date: 23 November 2026 UTC. Auditor: /root.
Status: PASS under the exact whole-prior projected-diameter restriction.

Reviewed SCC37, notes/repair_complete_subcritical_projected_prior_current.md,
exact Git blob 6f8adb9e45648f5b16d739e1be32bd9a3c803856.
SDH's base estimate was independently audited at
efdb816c0e85be74c70d3ec1fd5ea48aa8f29810.

The original base and colored posterior means lie in the same projected
convex hull. Thus the directional logarithmic gradient bound holds for
the original ratio and for its floored Euler test. Passing its pointwise
translation bounds through the positive Gaussian convolution proves C4
for the same backprojection. Gaussian log-semiconvexity gives C5.

Writing the harmonic mean through the average of two exponentials gives
C6. The average logarithmic term is bounded by r^2/2 and the log-cosh
term by D^2*r^2/[2(k-1)]. The original assumption pD^2<=1 and c>=2
justify C7. The separate directional Lipschitz bound gives the Dr term.

Independent nonnegative receiver minimization of each power minus its
linear tangent gives C9 exactly. It is a lower bound for every pair of
true capped receivers. For small harmonic deficit, its exponential is
controlled linearly. For all remaining marks the actual cap gives
2k*u^(k-1)*phi, which supplies the required saturation. Thus C10 covers
every receiving mean and both height-curvature signs.

The same-prior Holder argument in C11 is valid because kp>=1 and
u^(k-1)<=u^(k(1-p)) for 0<=u<=1. Multiplication by the literal colored
Euler test cancels the powers and leaves pP. The intrinsic floor only
reduces that test. The radial split at D and k/D gives all three stable
rates and the exact fixed-c factors in C14, including the far tail.

Finally C15 retains the original source term and an entire global
constant-row joint floor. Applying the negative-part estimates only to
q-a0 does not consume that floor. The total source-price bound is C11
multiplied by k/H, and the two-slot source budget in C16 is correct.
Consequently C17 is a complete restricted material/physical estimate.

BRH37 may now be applied to this retained floor with its general-prior
scope. This yields a complete Fisher-reserve bound for this restricted
class, with its explicit W_sigma(p,D) error and scalar source budget.
It does not show that a native stable history has subcritical projected
diameter, nor allow posterior refitting on local packets. The original
unrestricted target remains open.
