# Root audit of the translating-periodic martingale obstruction

Date: 2026-10-28. Reviewer: `/root`.
Source: `rank_translating_periodic_martingale_obstruction.md`, Git blob
`d727bc4a64f9bc859f85352919eac5eba74e4bd1`.
VERDICT: NO_GAP_FOUND in TPM1--TPM5 with the stated true-martingale,
spatial-second-moment and translating-periodicity hypotheses.

The reviewer independently reconstructed the argument. Conditional Fubini
first uses E|V_r|<=E|V_b|; it does not assume the L2 conclusion it is proving.
For a fixed positive forward increment, conditional Jensen then supplies
a uniform velocity L2 bound on every interior compact time interval.
The two-time martingale covariance identity gives

    d/dt E[(X_t-ct)(V_t-c)] = E[(V_t-c)^2].

All its factors are locally L2. This justifies the distributional identity
g''=2E[(V-c)^2] for g=E[(X-ct)^2], without a fourth moment or a stochastic
integral expectation. The translation law first identifies E V=c and then
makes g periodic. An interval of length strictly greater than two periods
is enough: equal values at three consecutive period points force equality
in convexity, and the resulting constant intervals cover the interior.
Continuity and the integral relation recover the endpoints for X.

The integer tiling gives the two claimed period-one translation laws
exactly. Under hypothetical martingale representations of BOTH marginal
families, their densities become r_0(x-t), r_1(x+t). The substitution
(t,x) -> (x-t,x+t) has absolute Jacobian two. Compact support order gives
the asserted total overlap 1/2. In the Gaussian version, full support
instead supplies a positive rectangle of intercept pairs crossing in any
prescribed open time interval. Neither calculation assumes L2 densities.

The conclusion is a marginal obstruction to repairing BOTH existing
Hencl populations, not a uniqueness theorem for one population or an
exclusion of every nonperiodic segregated martingale law. True integrable
martingality is essential; symmetric stable characteristics of order at
most one do not automatically provide it. Killing and conditioning are
not silently included. The unrestricted target remains open.
