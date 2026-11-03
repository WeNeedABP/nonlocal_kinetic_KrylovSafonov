# Independent audit of the additive suppression amplification probe

Date: 2026-11-03. Auditor: `/root/defect`.
Candidate: `comm_suppression_endpoint_occupation_amplification.md` (SEO),
frozen `ad74b9db8565d56b2dada62fa69794854ac024ad`.
Verdict: **NO_GAP_FOUND in its stated finite-horizon one-color scope.**

I read the complete candidate and reconstructed its normalization, exact
profile, original and suppressed budgets, and both amplification exponents.

The rescaled original variables have `X'=V` and row `T_R nu_sigma`, where
`T_R=R^(sigma-2)`. Suppressing marks above R gives the exact displayed
truncated row. Its velocity second-moment rate is constant because
`T_R R^(2-sigma)=1`; the outgoing variable
`Y_t=X_t+(1-t)V_t` therefore has a uniformly bounded second moment.
The extra independent stable spatial noise has uniformly bounded tails
for its time parameter in `[0,1/(1+sigma)]`. A single fixed sufficiently
large bump consequently gives SEO5 uniformly in R and t.

The original terminal spatial stable time is `T_R/(1+sigma)`. On the fixed
support of the bump, stable scaling and continuity with positive value at
zero give `m_R` comparable to `T_R^(-d/sigma)` as R tends to zero. This uses
only a fixed additive density. The two laws are explicit, so there is no
rough-row existence assumption in the argument.

For `epsilon_R=alpha/m_R`, the displayed profile is exactly the original
backward conditional expectation of `epsilon_R F(X_1)`. Its source is zero,
its mean is alpha at all times, and its expected bracket is at most
`epsilon_R alpha`, because the bounded terminal payoff squared is at most
epsilon_R times that payoff. The true receiving energy is the same bracket
budget. Requiring epsilon_R below one fixed sufficiently small number is
compatible with alpha arbitrarily small at each fixed R.

Convolution preserves the fixed bump's Lipschitz constant. If the kinetic
distance is r at most one, then `|x-y|<=r^(1+sigma)<=r` and `|v-w|<=r`.
Thus the uniform increment bound `C epsilon_R r` is at most `r^alpha`
after the stated amplitude choice. At distances at least one the range
bound suffices. Returning to physical coordinates divides spatial
increments by `T_R>=1`, so it does not worsen that modulus. The unscaled
material equation has the original constant stable row.

On the last normalized interval of length `h_R=T_R^(-1/(1+sigma))`, the
remaining stable time is at most `1/(1+sigma)`. Hence the SAME original
profile has suppressed expectation at least `epsilon_R/2` throughout
that interval. Dividing by the constant original mean alpha gives the
endpoint factor `T_R^(d/sigma)`. Integrating the interval gives the factor
`T_R^[d/sigma-1/(1+sigma)]`; its exponent is positive because
`d(1+sigma)-sigma=d+(d-1)sigma>0`.

The new-law material source is exactly the negative removed-mark
generator. It is integrable at each fixed cutoff, and its expected total
variation is at least its net mean increment. This gives the endpoint
amplification lower bound for the source variation as well. The absolute
new-law errors still vanish when alpha tends to zero at fixed R; the
claimed obstruction concerns their ratio to alpha.

The conclusions are correctly limited. The label is constant, so its
actual Bayes risk is zero. The profile has no amplitude-one opposite
anchors and is not an ancient sharp-failure family. The lower work uses
positive elapsed times but remaining terminal age tending to zero.
Thus SEO refutes a mild scalar budget-transfer coefficient in this
auxiliary class, not a posterior trace based on the full normalized
opposite-anchor package, and not the repository target.
