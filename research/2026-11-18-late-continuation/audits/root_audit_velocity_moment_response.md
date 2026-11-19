# Independent audit of the smooth velocity-moment response

Date: 18 November 2026 UTC. Reviewer: `/root`.
Reviewed source: VMR31 v1, `notes/alternative_velocity_moment_shell_response.md`,
Git blob `2bf7abb926820e40dbe04412ee5fe4e3ce945a88`.
Verdict: **NO_GAP_FOUND in the new operator theorem and its stated conditional
actual-law application.** This is a written mathematical review, not formal
verification or a resolution of the unrestricted target.

## Scope and checked steps

I read the complete candidate and reconstructed VMR2--14 independently.
For the Gaussian subordination argument, the two separated slope intervals
give a uniform lower bound on the covariance quadratic form by the smaller
of the two subordinator increments. Their Laplace transforms give every
negative moment, so the joint phase kernel, including its actual correlated
position and velocity, has the required second-derivative L1 bounds.
Kinetic scaling sends the propagated physical mark to
`s^(-1/sigma)(w,w)`. Integrating the minimum of one and its squared length
gives exactly the `|w|^sigma` response factor.

In the Fourier calculation the source frequency is `eta+s xi`, not `s xi`.
For fixed initial `eta`, Cauchy--Schwarz uses the full scalar velocity
Fourier norm. The lower bound on the integral of `|r|^sigma` over an
interval holds uniformly over its location. Optimizing
`M^sigma h^(-sigma-1/2) min((h/M)^2,1)` over `h>=1` gives the two stated
powers and no critical logarithm. The separate low spatial-frequency
calculation uses finite lag and the Schwartz decay of the final velocity
weight; it supplies `M^(-2)`, which is sufficient in both ranges. There
is no illicit trace of a higher-dimensional Fourier L2 function here.

The low/high source split is performed on the same actual density for
every physical mark. Its low part has squared L2 norm at most `LH`, and
the high part has L1 norm at most `E/log L`. Integrating the mark annulus
therefore gives VMR13 with the claimed constants. The response is the
whole signed adjoint source, including the difference acting on the
coefficient-density product.

I also checked VMR19--20 directly by multiplying the conditional-moment
identities by `A_M`. The support bound `|v|<=B` supplies the displayed
constants without dividing by a small actual density. Positivity and
continuity of the additive law on a compact rectangle strictly after
time zero give a positive reference variance, hence the stated occupation
tail bound.

## Imported interface and limitations

I read all of EAD, `research/2026-10-28-window/entropy_approximation_square_dini.md`,
blob `c768eb6483a15983af4500de266b21f73296f129`, and all of TSR,
`counterexample_probe_temporal_shell_entropy_response.md`, blob
`8a3b85abace47cb09e57420bfe4725c7c62e374e`.
EAD's initial hypothesis is a finite positive phase moment; it does not
require finite initial density entropy. Its bound is exactly
`C(1+E_R)`, and a single bounded shell has a uniform critical remainder
budget. This verifies that the interface used in VMR15--17 matches the
written upstream theorem. EAD's full factorization/entropy-rectangle
dependency chain is **not newly re-certified by this audit**.

The actual covariance conclusion is scalar, uses a fixed smooth compact
velocity weight, and concerns one arbitrary microscopic shell over an
additive baseline. Neither uniform continuity of actual conditional
planes nor an unrestricted infinite-shell conclusion follows. For many
shells the global actual entropy grows with their number; it cannot be
replaced by a shell-local constant. The candidate states these limits
correctly.

Independent corroborating review: `communication_audit_velocity_moment_shell_operator.md`,
blob `784d6e62d7a968627c433a5882af18207c1db956`.
