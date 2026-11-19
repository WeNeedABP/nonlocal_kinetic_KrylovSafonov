# Independent audit of concave payment for a growing forecast metric

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate read completely:
`../notes/mollification_concave_metric_payment.md`, frozen blob
`d85d2f59f7b635d8ed00986321c704eb4a6d58da`.
Also read completely the current native pure-forecast source note,
the time-dependent metric ledger, and the historical SCM32 source
`../../2026-11-19-morning-continuation/notes/alternative_semiconcave_uniform_mollification_source.md`.

Verdict: **NO_GAP_FOUND** in the analytic estimate and the explicitly
conditional same-law stopped scope. The fixed-stage source realization,
strict low-strip buffer, full original receivers, and actual selected
law are essential hypotheses. No terminal singular-metric construction
or common-label estimate is proved by this verdict.

## 1. The full-mark concavity reserve

The upper quadratic support at the single source is sufficient. Its
minimum at `z0=-p/(2Q)` and nonnegativity imply
`P=|p|^2/(4Q)<=U(y)`. On the ball of radius `|z0|/2` centered at z0,
the receiver height drops by at least `3P/4`. Throughout the scalar
segment from that receiver to `u=U(y)+D`, the second derivative of
the concave power has magnitude at least
`beta(1-beta)u^(beta-2)`. The tangent remainder is consequently at
least `(9/32)beta(1-beta)u^(beta-2)P^2`.

The substitution z=cw changes the stable measure by `|c|^sigma`.
Every point of the chosen ball has norm at most `3|z0|/2`, so its
stable mass is at least
`ell |c|^sigma |B_1|2^(-d)(3/2)^(-d-sigma)|z0|^(-sigma)`.
Since `|z0|^(-sigma)=Q^(sigma/2)P^(-sigma/2)`, this proves C4 with
the stated explicit constant. No small-mark truncation, velocity
direction selection, receiver coefficient exchange, or receiving
symmetry is used. At P=0 the inequality is immediate. An infinite
nonnegative concavity remainder is allowed in this analytic statement.

## 2. Metric and source algebra

At a genuine differentiability contact of the pure forecast envelope,
the contact gradient is `2Q(Y-a)` and differentiating
`g(t,a-(T-t)v,v)` gives the original material derivative. Thus the
metric term is exactly `(Q'/Q)P`. Replacing it first by a function
of the mollified gradient would lose its variance; the candidate
correctly avoids that replacement.

Write `r=2-sigma/2>1`. Young's inequality against the C4 lower bound
has conjugate power
`r/(r-1)=(4-sigma)/(2-sigma)` and inverse coefficient power
`1/(r-1)=2/(2-sigma)`. Its height exponent is

    [(beta-1)r-(beta-2)]/(r-1)=beta+sigma/(2-sigma).

This reproduces every exponent in C8. The dependence on the fixed
concavity exponent and lower row bound is legitimate; no uniform
limit as beta approaches one is inferred.

For `D_epsilon=epsilon+int_t^T s`, the time derivative is exactly
minus the deterministic majorant s, while the jump operator of this
offset vanishes. The concave chain rule then produces minus the full
nonnegative Gamma, of which one half pays the metric term. The
remaining terms and signs in C10 are correct. The original source
appears at initial time through C11 and has not been discarded.

## 3. Critical clock and stopping

For C12, direct differentiation gives
`a=(2+2/sigma+p/log(e/c))/c` and
`K=Q0^(sigma/2)c^(-1)log(e/c)^(p sigma/2)`.
Therefore `a^m K^(-2/(2-sigma))` is bounded by

    C Q0^(-sigma/(2-sigma))
      c^(-1)log(e/c)^(-p sigma/(2-sigma)).

Its logarithmic exponent exceeds one exactly at the stated strict
threshold. The time integral is finite, including near the focus.
This payment uses the concavity reserve and is not the earlier
generic bound P<=U.

Before the declared low-strip stop, u is at most M, so the reaction
is at most `M^gamma d_Q u^beta`. The deterministic integrating
factor cancels it in Dynkin's formula. C14 is valid for bounded
STOPPING TIMES theta at most `t wedge tau`, under the stated actual
law/source hypotheses. Its endpoint is evaluated at theta, including
the true postjump exit value; no upper bound H is substituted there.
The nonnegative reserve can be retained by localization and Fatou.
The source offset and integrating factor are deterministic, so no
future conditioning occurs. C15 has the correct power of the
accumulated source and does not imply an O(T) bound when beta<1.

## 4. Fixed-stage regularization scope

On a fixed source-valid strict low compact, at a fixed classical
index, fixed positive epsilon and terminal truncation `T-delta`,
the original contact buffer supplies local time Lipschitz regularity.
The increasing concave transformation has semiconcavity coefficient
at most `beta epsilon^(beta-1)Q`; its negative second derivative is
favorable. Capped full receiving fields are bounded. The usual
Hessian-measure second-difference estimate gives local L1 of the
full fractional operator, including its negative part. Consequently
the a.e. source inequality can be convolved at this fixed stage.

The minimizing row for the transformed function reduces its generator
relative to the previously selected row. Thus it preserves the upper
source inequality and the original nonnegative costs as functions of
the source BEFORE any new law is chosen. Extremal smoothing then
incurs the positive absolute-curvature Jensen defect. SCM32's fixed
bounded Lipschitz semiconcave estimate makes that defect uniformly
small, with constants allowed to depend on this fixed stage. This
is the legitimate order described in Section 6.

In particular the candidate does not claim that the transformed
mollification equals a power of the mollified U, or that the
convolved metric charge equals the squared convolved gradient. The
retained costs are averaged original costs. They must still be
charged along the newly realized law, with every sign/core/tail
error and actual source exit included.

## 5. Remaining obligations

The common-label source has factor
`K(t)=Q0^(sigma/2)c^(-1)log(e/c)^(p sigma/2)`, which is not integrable
at fixed positive height. The candidate keeps this term separate;
C13 does not pay it. Nor does an estimate uniform on truncated
intervals by itself construct a single law through the singular
focus while mollifier, cutoffs, native index, and offset vary.

Those are genuine remaining tasks. Within the stated analytic and
fixed-truncation conditional scope, all new inequalities reconstruct.
