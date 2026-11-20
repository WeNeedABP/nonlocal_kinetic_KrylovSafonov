# Independent analytic audit of full phase concave metric payment

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Frozen candidate read fully:
`../notes/mollification_full_phase_concave_metric.md`, blob
`8762a2589b94759d5548b838952e428a7dc15fb6`.
Its pure-forecast foundation was independently audited in
`challenge_audit_concave_metric_payment.md`, blob
`791df38959f2dc8b880b307d65b0e464dc742423`.

Verdict: **NO_GAP_FOUND in the analytic statements F1--F19 and their
declared focal contact geometry.** The terminal-law passage mentioned
in Section 3 is inherited from a separate candidate and is not certified
by this analytic audit. In particular no common-row overlap conclusion
is inferred.

## 1. Actual jump geometry

For the block diagonal quadratic penalty, nonnegativity of the envelope
and its supporting quadratic give `P_Y+P_V<=U`. Restriction to the
actual mark plane `(cw,w)` has quadratic coefficient `K=Qc^2+B` and
gradient `p_J=c p_Y+p_V`. Weighted Cauchy gives
`|p_J|^2/(4K)<=P_Y+P_V`. Applying the audited gradient-ball proof in
the original w variable yields F4, with all original receiving marks.
The restriction is essential: the separate spatial gradient cannot
replace p_J because the two terms in p_J can cancel.

## 2. Fixed velocity penalty

Under F6, `|c p_Y|^2=4Qc^2P_Y>=16BU>=4|p_V|^2`.
Thus `|p_J|>=|c p_Y|/2` and
`P_J>=Qc^2P_Y/(4K)>=P_Y/8` when Qc^2>=B. The reserve controls the
metric source on this sector by precisely the earlier Young exponents.
On its complement the bound on P_Y gives F8. If Qc^2<B, the same
linear remainder dominates the whole source using P_Y<=U. This checks
the global F9 estimate, including its extra reaction.

The derivative of `Q0 c^(-2-2/sigma)log(eT/c)^p` is the stated positive
logarithmic derivative. Since `log(eT/c)>=1` and p>0, the new reaction
is bounded by a constant times
`(B/Q0)c^(2/sigma-1)`, whose integral is
`(B/Q0)(sigma/2)T^(2/sigma)`. This verifies F11--F12. The other Young
coefficient is the previously checked critical integrable clock.

The decreasing source offset cancels the deterministic source on every
strict preterminal interval. On a low strip the resulting reaction is
linear in u^beta with the two declared integrable coefficients. At
the terminal time a zero offset is handled by the positive-offset
limit, not by differentiating the power at zero.

## 3. Signed Riccati option

The relation `B'/B^2=-2Q'/(c^2Q^2)` gives a positive increasing 1/B.
The right side integrated in absolute value is finite by the same
`c^(2/sigma-1)log(eT/c)^(-p)` calculation. Consequently B(T)>0.
Substituting the exact p gradients into the metric derivative gives

    Q'/(4c^2Q^2)(|c p_Y|^2-2|p_V|^2).

The inequality in F18 is the identity
`2|a+b|^2-(|a|^2-2|b|^2)=|a+2b|^2>=0`.
It retains the negative velocity-precision derivative rather than
discarding it. Thus the ENTIRE signed metric source is controlled by
the genuine jump-plane quantity P_J.

Young's coefficient is

    [a K/(Qc^2)]^((4-sigma)/(2-sigma))
                       K^(-sigma/(2-sigma))
      =a^((4-sigma)/(2-sigma))
             (Qc^2)^(-sigma/(2-sigma))[1+B/(Qc^2)]^2,

up to a fixed numerical factor. This proves the exact exponent two
in F19. If `B(0)=kappa Q0 T^(-2/sigma)`, B decreases while Qc^2
increases, so the ratio is at most kappa. A change of variables c=Tz
in F17 gives
`1/B(T)=Q0^(-1)T^(2/sigma)[kappa^(-1)+C_(sigma,p)]`.
This verifies both comparability and the preserved positive focal
velocity precision.

## 4. Contact geometry and scaling

If U<H at a contact, the two nonnegative penalty terms give
`|v-V|<=sqrt(H/B)` and `|a-Y|<=sqrt(H/Q)` separately. Since the
physical center is X=Y-cV and the contact position is a-cv, their
difference is bounded by the right side of F15 and tends to zero.
For bounded g, near-minimizers stay in a bounded velocity neighborhood
of each fixed center V, while a-Y tends to zero. Continuity of g on
these compact sets gives the stated focal observable. This verifies
the pointwise geometry; it is not a proof that a selected stochastic
law has already passed to that focal observable.

Multiplying g,Q,B and the deterministic source offset by alpha
multiplies u and every P by alpha. Both sides of the concavity reserve
and the Young remainder scale as alpha^beta. Thus the native scaling
statement is consistent and cannot remove the original source.

The separate terminal construction, source buffers, true stopped
endpoint, and common-color receiving comparison remain to be supplied
in their stated scopes. The analytic metric improvement itself checks.
