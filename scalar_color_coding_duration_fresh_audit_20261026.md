# Separate whole-proof audit of the scalar color-coding duration estimate

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.

Candidate read completely: `scalar_color_coding_duration_20261026.md`,
frozen Git blob `76ab3cacf693f5d23896b96f246996649762488e`.
Verdict: **NO_GAP_FOUND** in SCD1--7's stated scalar-amplitude/BV scope.

The reviewer had previously read and audited the full FCE identity and
its SIC/AVI inputs. The reviewer did not propose the scalar time change
or its BV duration proof. The broader discussion of coefficient/color
coding was shared among workers; this is a separate complete
reconstruction of the displayed candidate.

At the snapshot in SCD1, color is constant in velocity at each physical
position, so both outgoing Gamma and the Brownian color/disclosure
increments vanish. The different frozen linear slopes nevertheless
produce different centered velocity variances. The statistic
`cos(v/sqrt(q))` has final conditional means
`exp[-(b_i^2 q+2a C_vv)/(2q)]`; their difference is bounded below on
the stated normalized copied-clock event. Conditional Cauchy--Schwarz
therefore gives positive posterior color variance. At the entrance,
the two spatial Gaussian translates merge as d tends to zero, so the
posterior color variance tends to zero. This checks the possibility
of a positive combined interpolation contribution at a snapshot;
it does not assert persistence under the PDE.

For the actual model, `phi_d'=a_d^sigma` and
`g_d=a_d^(-sigma) composed with phi_d^(-1)`. Before changing clocks,
the derivative of the inverse-coordinate position is `g_d(Y_s)V_s`.
The physical clock has derivative exactly g_d(Y_s), leaving physical
position derivative V. Its inverse derivative is `a_d(X_t)^sigma`,
which changes the additive stable generator to precisely the claimed
scalar-amplitude kernel. Since the clock speeds are bounded above and
below, the construction is global and nonexplosive on finite physical
horizons. No spatial derivative of the coefficient enters these bounds.

The two operational positions differ by the fixed Delta. The stable
stochastic-integral representation gives characteristic exponent
`c|xi|^sigma s^(sigma+1)/(sigma+1)`, so its density supremum is
`C s^(-1-1/sigma)`. Combining this with the BV translation inequality
gives the minimum of a constant and
`C TV(b)|Delta| s^(-1-1/sigma)`. Integrating at their crossing scale
gives the exponent `theta=sigma/(1+sigma)` and precisely the powers
of the sup norm, variation and shift in SCD4.2. The exponent on time
is greater than one for every admitted sigma, so the all-time
integral is finite. Deterministic translations by y_0+v_*s do not
change the density bound.

Composition with an increasing bi-Lipschitz map and dilation preserve
the total variations of g_d and beta_d; the BV product inequality
therefore controls b_d uniformly. The clock disagreement is bounded
pathwise by the full nonnegative shift-occupation integral for g_d.
If both increasing clocks have slope at least m, evaluating one clock
at the inverse of the other proves the inverse disagreement at most
the clock disagreement divided by m. This verifies SCD5 uniformly
over all nonnegative physical times, with finite expectations.

For a finite interval I, the actual change of variables dt=g_d(Y_s)ds
gives the two operational-time integrals exactly. To compare them,
first replace the integrand on one fixed interval and then move its
two endpoints. The first difference is bounded by the full all-time
BV shift integral. The latter two differences are bounded by the sup
norm of b_d times the absolute inverse-clock endpoint discrepancies.
This argument works even when the two operational intervals are
disjoint. Taking expectations and using Fubini yields SCD6.1, with
constant independent of I,d and the common initial velocity.

The order of absolute value and time integration is important and is
correctly retained. The proof bounds
`|integral_I (P_t beta_d(x_1,v_*)-P_t beta_d(x_0,v_*))dt|`.
It does not bound the integral of the absolute pointwise difference.
A gap of one fixed sign and size at least kappa throughout I therefore
forces the claimed duration bound. No conclusion is drawn for gaps
that cancel in time.

The law is an actual infinite-activity member of the target kernel
class, but the theorem is limited to the scalar spatial amplitude,
common initial velocity and uniformly BV profiles. Classicality of
the semigroup colors is not assumed without proof. The argument
neither bounds the full FCE Hessian residual nor gives same-time
spatial overlap or the unrestricted Holder estimate.
