# Independent audit of the reverse Stein bridge conditionals

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Audited source: [RSB](root_reverse_stein_bridge_conditionals.md), Git blob
`01563a8a768897ce7d5d8c87170b94bd140320c2`.
Result: **NO GAP FOUND in the conditioned dynamics, covariance and tail
bounds, or their stated actual-law attachment scope.**

Full path reversibility of the stationary SDR limit identifies the law
of its reversed past, conditional on Z_0=w, with the conditional future
law from that same stationary process. The latter solves the OU
martingale problem from w for p-almost every w: retain indicators of
Z_0 in the ordinary martingale tests, then disintegrate on a countable
core. This argument does not require that the final rough diffusion be
Markov or that its martingale problem be unique.

Under r=1-u and t=-log(1-r), the derivative of sqrt(1-r) contributes
`-Ybar/(2(1-r))`; the OU drift contributes the same term. The time-changed
covariance contributes tau without an extra scalar factor. This gives
RSB1 exactly. Differentiating `Ybar_r/(1-r)` cancels its drift and proves
the variation-of-constants formula RSB2 with its displayed u multiplier.

Conditional Ito isometry then gives covariance between

    ell u^2 int_0^(1-u)(1-r)^(-2)dr I

and the same expression with L. The integral is `(1-u)/u`, proving
RSB3. The scalar bracket in any direction e has upper bound
`L|e|^2u(1-u)`. The bounded-bracket exponential martingale inequality
therefore gives RSB4 for both signs of its real parameter. Integration
of the resulting tails proves every positive moment bound in RSB5,
with constants independent of w. A common rational-time full endpoint
set, path continuity and these uniform integrability bounds extend the
assertions to the stated fractions.

SDR's endpoint-conditioned auxiliary kernel depends on the original path
only through its frozen parameter and actual endpoint. Its weighted
endpoint null-set argument covers all actual atoms. Thus conditioning on
the whole ORIGINAL path fixes those arguments but does not introduce any
other dependence into the auxiliary bridge. Scaling by sqrt(Q) proves
the mean and covariance assertions in RSB3, and the tower property proves
the displayed identity with any bounded original-path observable F.
The increment formulation avoids an original first-velocity-moment
assumption.

The last warning is essential: a Gaussian observation containing the
auxiliary current coordinate is not an original-path observable. RSB6
cannot be used to replace the incoming posterior under that additional
conditioning. RSB correctly preserves this remaining trace obligation.
