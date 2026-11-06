# Independent audit of the unrevealed Cauchy posterior budget

Date: 2026-10-27. Reviewer: `/root/viscosity_approximation`.
Reviewed source: `unrevealed_cauchy_posterior_budget_20261027a.md`,
Git blob `a78c153208a8d2f24b7ae332b53c95142bdf8033`.
Verdict: **NO_GAP_FOUND in UCP1--UCP6 with the stated frozen-prior and
fixed-hidden-velocity scope.** This is an independent reconstruction of
the proof, not an invocation of an external regularity theorem.

## UCA1. The state-dependent paired identity is exact

For fixed hidden state, changing `(o,j)` to `(o+j,-j)` is legitimate
because the pushed Gaussian current is even. Averaging the original
and changed expressions gives exactly

    (1/2) (a-b) [m(o+j)-m(o)] [2F-m(o)-m(o+j)].

The current density remains indexed by the hidden state throughout.
The derivative bounds on its canonical map imply the common Gaussian
envelope in UCP2, without any regularity in the hidden state.

The Cauchy logarithmic-gradient bound and the two elementary expansions
`u+v=2u-delta=2v+delta` give UCP2.3. Weighted Cauchy--Schwarz then gives
the two terms in UCP2.4. In particular, integrating the two posterior
error terms really gives `E_pre I_q`: the current has first been
bounded by an envelope independent of the hidden state. Integrating
the two `(a+b)delta^2` terms gives twice `D_q` by evenness and a change
of observation variable. There is no comparison of the true shifted
observation law with the original observation law.

Direct integration of the envelope against `q^(-3/2)dq` gives a
constant multiple of `|j|^(-2)`. The corresponding truncated second
moment is a constant multiple of `1/t`. Thus the absolute value before
the current-channel integral in UCP2.5 is justified.

## UCA2. Matched energy, fine scales and coarse scales

Both the total and colored observation densities solve the same
Cauchy heat equation. Differentiating the quadratic perspective and
using self-adjointness gives

    E'(t) = - integral p_t Gamma_L(m_t).

This identity has the factor convention used in the source. For
compactly supported priors, the densities have Cauchy tails and their
derivatives have the corresponding integrable bounds on any compact
positive time interval. Truncation therefore justifies the formal
calculation. Conditional-mean optimality against a bounded Holder
extension proves the fine-time error bound, uniformly for
`beta <= beta_0 < 1/2`.

Writing `A=H R^beta/sqrt(V)`, the integral of
`min(V,C H^2 t^(2 beta))/t` over `(0,R)` is bounded by
`C V [1+log_+(A)]/beta`, including the case in which the equality point
is outside the interval. Combining it with `integral D <= V` gives
the claimed square-root logarithm.

For `t>=R`, the explicit Cauchy kernel has
`|k_t''| <= C t^(-2) k_t`. Integrating this estimate over a translation
of size at most `R`, and using the likelihood-ratio comparison, proves
the second estimate in UCP4. The cancellation
`E(F-F_bar)=0` then yields both the stated posterior amplitude and its
derivative bound. Splitting the Levy integral at jump size `t` gives
`Gamma_L m_t <= C V R^2 t^(-3)`. Hence `E(infinity)=0`, the full
dissipation is exactly `V`, and the coarse cross term is at most `C V`.
The conclusion applies unchanged to singular priors.

## UCA3. Exact rare-level calculation

The rational posterior in UCP5.1 follows by a common denominator. Its
decomposition into a shifted Cauchy kernel and its harmonic conjugate
gives UCP5.2 by differentiating only the observation semigroup
parameter. With `a=1-p`, `c=sqrt(t^2+pa)`, and `q=t+c`, substitution
gives `dt=(c/q)dq`. The numerator then simplifies to `a^2+q^2`, leaving

    A_p(t) dt = pa dq / [q(a^2+q^2)].

The lower endpoint is `sqrt(pa)`. Integrating gives
`p log(1/p)/(2a)` with the displayed sign. The additive quadratic
charge is exactly `p(1-p)` by the already proved perspective identity.
For the extra fair hidden sign, the common-atom cross coefficient is
`epsilon delta a (c_+-c_-)`; multiplication by the preceding integral
gives precisely the first term in UCP5.5. The negative quadratic term
is retained. That example is correctly excluded from the single-valued
Holder-color premise when the unresolved sign changes the color.

## UCA4. Kinetic interpretation and limits

The characteristic exponent of a free Cauchy kinetic position
increment is `h^2 |xi|/2`. For one fixed hidden velocity, the change
of observation parameter `t=h^2/2` pays exactly the factor `h` in the
velocity-current pushforward. The current maps can be rescaled in the
Gaussian parameter without changing their fixed derivative bounds.

For an actual process, differentiating the expectation of
`k_(a h^2/2)(o-X_t-hV_t)` shows that the transport term in physical
time and the hidden-velocity term in the horizon derivative cancel.
The remaining identity is the signed one in UCP6.2. It does not turn
the actual state-dependent current into an additive Cauchy generator.

The source explicitly retains the moving projected-prior term for a
general phase prior and the failure of a general kinetic color to be
a function of `Y+hV`. Neither a full-phase frozen-prior theorem nor
an actual-law entropy closure follows from the proved statement.
These limits are material and are consistent with the result.
