# Audit of the native finite-horizon current calibration

Date: 2026-11-15 UTC. Reviewer: /root/independent_route.
Status: **CHECKED / NO_GAP_FOUND in the stated auxiliary scope**.
This records a written mathematical review, not formal verification.

## Exact reviewed version and provenance

Reviewed `../notes/spatial_two_horizon_native_current_calibration.md`,
THC version 1, Git blob
`c8b09a4961f4afb0b5e88a2880ad282d3798d88c`.

The reviewer read the complete note and independently reconstructed the
source posterior expansion, current formula, common-row sign alignment,
and initial-law differentiation. The author supplied a clarification of
the one-proposal density argument before the review. The terminal focal
example is inherited from TFO/FTS; its mathematical mechanism had already
been checked in this reviewer's TFO audit. This is not an independent
reconstruction of the earlier singular-carrier existence theorem.

## 1. Physical current and factors

The pathwise identity dS_i=(T_i-t)dV eliminates ballistic drift without a
first velocity moment. Applying the complete compensated original jump
generator to bounded smooth tests gives THC2 with the original true exit
and receiving values. Conditional rows stay between the stated bounds,
but their color-dependent conditional averages need not agree.

For the Brier envelope, freeze the posterior u at the differentiation
time. The receiving loss difference is

    (I-u(S+hw))^2-(I-u(S))^2
      =|u(S+hw)-u(S)|^2-2(I-u(S))[u(S+hw)-u(S)].

Evenness turns the last factor of two into the centered second
difference used in THC3. The posterior response has zero conditional
mean. Thus R'=D-C has the displayed sign and no missing factor of two.
The constant q_0 part of C vanishes for each fixed w by conditioning on
S; no independence of I and the phase is inserted.

## 2. One admissible original row for all horizons

The two Student translates give the likelihood ratio in THC6 exactly.
Bounded derivatives of log r and the odd Taylor expansion give

    u_(i,delta)(z)=1/2-delta ell'(z/h_i)/(2h_i)+O(delta^3)

uniformly in z. Differentiation of the exact likelihood ratio gives the
global receiving-increment bound C delta min(|w|,1). Its square has a
finite integral against the entire stable measure for every 0<sigma<2.

At X_0=(2I-1)delta the smooth phase function theta_delta equals I.
Consequently the actual source B_(i,delta)/delta tends to

    -(I-1/2) Delta_w^2 ell'(V)/(2h_i).

All finitely many limits are positive scalar multiples of the same
random function. The tanh of their sum therefore gives a strictly
positive order-delta coefficient current for every horizon. Strictness
follows because a bounded function tending to zero at infinity whose
second difference vanishes for a fixed nonzero w is zero on every
w-lattice; ell' is not zero. A nonzero smooth annular chi supplies a set
of positive mark measure, and the Student density is strictly positive.

The current integrals have bounded majorants on the fixed annulus, so
the limit in THC14 is ordinary dominated convergence. In contrast the
full physical dissipation is O(delta^2), by the full-mark bound above.
One small positive delta works for the finite horizon list.

The row q_delta reads only the actual phase (x,v), is even in the
original mark w, and stays strictly between lambda and Lambda. Its
derivatives may depend on delta, which is allowed here. It is constant
outside the fixed finite annulus. None of these checks require a
projected Markov replacement or a hidden-label coefficient.

## 3. Actual conservative law and initial derivative

The baseline q_0-epsilon chi is even and stable comparable. The remaining
row is a nonnegative bounded rate supported on a finite annulus. Its
Poisson proposal construction therefore produces the complete original
law by finite interlacing, retaining every baseline small and large mark.
The accepted row and its symmetric compensation agree with q_delta.

For zero proposals, S_i(t) is an independent convolution of the source
output with the baseline stochastic integral. The source has integrable
first two derivatives. Paired small increments and finite large-mark
mass give its strong L1 generator derivative; the factor h_i-u is
continuous at u=0 and is bounded away from zero for small t.

For one proposal, condition on the entire baseline path. The final
output is still affine in the initial velocity with slope h_i, plus an
independent baseline displacement and the accepted shift (h_i-u)w.
The acceptance probability evaluated at its actual pre-proposal phase
converges to its source value. For each fixed initial v this convergence
is uniform over u<=t along baseline paths continuous from the right at
zero; bounded convergence in r(v)dv then gives the weighted L1 limit.
Translation continuity gives the receiving-density limit. Finite
proposal intensity permits integration over u and w. The probability of
at least two proposals is O(t^2), so it contributes o(t) in total
variation. This verifies the claimed colored L1 derivative using the
actual continuation, rather than a frozen proxy for later times.

The integrated Brier map has bounded first partial derivatives on the
positive quadrant. The strictly positive source densities and colored
L1 derivatives suffice for its chain rule. More explicitly, approximate
the limiting density derivative by pieces bounded relative to the
source density; on each such piece the scalar chain rule and domination
apply, and the global Lipschitz bound pays the L1 approximation error.
Equivalently one may use a Lipschitz extension and note that the negative
part of f+t h is o(t) when f>0 a.e. and h is integrable. No global L1
Frechet differentiability assertion is needed. The initial derivative
is therefore precisely the physical current already checked above.

## 4. Joint observation and bracket scope

The displayed inverse of (S_1,S_2) is algebraically correct when the
horizons are distinct. It reveals the whole phase and hence the source
bit in this example, destroying the positive source Brier loss.
The instantaneous joint jump remains rank one.

For retained compensated marks |w|<=r, the lower bracket coefficient is
2lambda r^(2-sigma)/(2-sigma). Integrating the rank-one directions gives

    G_J=j m tensor m+(j^3/12)(1,1) tensor (1,1),
    det G_J=(T_2-T_1)^2 j^4/12.

This is a genuine block bracket lower bound with no large-mark second
moment. The inherited focal example does show that this bound alone
does not imply a terminal spatial or joint density. This use is within
the already checked TFO/FTS scope.

## Verdict and limitation

The finite-horizon simultaneous negative-current theorem THC4--15 is
supported by the written proof and by the checks above. It is a genuine
full-row initial-law calibration, stronger than an arbitrary frozen
prior calculation. It supplies no synchronized old-source near-bit
field and no native low-work package. Neither the target Holder theorem
nor an estimate using those additional premises is refuted. There is no
unresolved mathematical obligation internal to the stated calibration.
