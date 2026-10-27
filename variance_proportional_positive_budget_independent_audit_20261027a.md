# Reconstruction of the variance-proportional positive passive budget

Date: 2026-10-27. Reviewer: `/root/fresh_noise`.
Candidate: `compatible_copy_variance_proportional_positive_budget_20261027a.md`,
frozen Git blob `3b115efa204bae90a7b8e2262e64eff5ca97fd07` (VPP).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent reconstruction of the
complete VPP proof. The reviewer supplied ISS, the bounded band-score
input, during shared-context mathematical development. Before reading
VPP, the author sent its main signed-pair identity and optimization.
This is therefore a separate proof check with disclosed collaboration,
not a blind independent discovery. The reviewer independently checked
the algebra, all current restrictions, exponents, variance dependence,
and endpoint integrability against SCP and the source-checked ISS input.

VERDICT: **NO_GAP_FOUND within VPP's frozen-prior positive-current scope.**
No actual mixed-population entropy closure or target theorem was checked
or inferred.

## VPA1. Signed pairing and the removal of the readout-energy term

The two residuals obey delta=u-v. Expanding
`2(au+bv)-(a-b)(u-v)` gives `(a+b)(u+v)` exactly. Substitution into
the even-current pairing therefore produces the displayed negative
square with coefficient one half. Keeping its sign is legitimate for
an upper estimate, and would not be legitimate for an absolute estimate.

For the remaining first term, the Cauchy--Schwarz weights are
`(a+b)delta^2` and
`(a-b)^2(au+bv)^2/(a+b)^3`. The second is at most
`C epsilon_w^2(au^2+bv^2)` by weighted Jensen and the likelihood score
bound. After bounding the true hidden-state current density by the
common Gaussian envelope, the first square integrates to twice the
readout jump energy. The two residual squares each integrate to the
old posterior risk. Thus VPP2.3 has precisely the factor
`sqrt(R I D)`, with no extra D term. The current was not made independent
of the hidden state in an equality.

A symmetric displacement restriction is valid in the paired change of
variables. In particular the small/large mark split used later preserves
both directions and the equality, for every q and current direction.
The stable Gaussian-envelope integration and Cauchy--Schwarz over q and
directions retain the positive part before these integrations.

## VPA2. The favorable large-mark bound uses only the old law

The pre-minus-post squared-residual identity is exact for the old
posterior. Dropping the nonnegative post residual bounds the positive
current by the pre residual restricted to large marks. The mark may
still depend on the hidden state. Its probability is bounded by the
state-independent Gaussian envelope before the hidden variable and
output are integrated. The stable tail beyond R h^(1/sigma) is
C R^(-sigma)/h. This proves the linear old-risk bound and explains why
SCP's earlier fractional variance loss is unnecessary for positive parts.
There is no claim that the same bound pays negative currents.

## VPA3. The small-mark debit and optimization

ISS6 gives exactly `int p|grad_v m|^2 <= C h^(-2/sigma)e(h)`.
The full-copy likelihood comparison controls the shifted density along
the segment used in the fundamental theorem of calculus. Its integrated
polynomial factor is `R^(M+2-sigma)`, so K=M+2-sigma is correct.
VPP2 then gives the small-mark contribution
`C h^(-1) R^(K/2) sqrt(Risk*e)`.

Since 0<=e<=Risk, the balancing choice
`R=(Risk/e)^(1/(K+2sigma))` is admissible. Both terms become
`C h^(-1) Risk^(1-gamma)e^gamma`, with
`gamma=sigma/(K+2sigma)`. Vanishing e or vanishing risk is treated by
limits or by the zero posterior derivative; no zero division is needed.

## VPA4. Full-horizon endpoints and small variance

The exact degraded-channel telescope integrates e(h)dh/h to
(log2)Var(F). The fine-horizon risk bound follows by comparing the
posterior to the assumed Holder extension. Its fractional moments are
uniform in the stipulated range 2eta<sigma. Direct integration of the
minimum of V and C H^2 h^(2eta/sigma) gives
`C V[1+log_+(H/sqrt(V))]/eta`, including the case where the crossing
point lies outside (0,1). Holder's inequality therefore retains exactly
one power of V, and produces the stated inverse-exponent power 1-gamma.

For large h, SCP's relative first/second derivative bounds and compact
prior yield posterior amplitude and velocity gradient proportional to
sqrt(V). Splitting jump sizes at h^(1/sigma) gives an integrable absolute
current at cost C_B V. The remaining finite h interval uses risk,e<=V.
There is no omitted horizon or current-size range.

If V<=C alpha and eta>=c alpha, the function
`V[1+log_+(H/sqrt(V))]^(1-gamma)` is bounded by a constant multiple of
`alpha[log(e/alpha)]^(1-gamma)` for bounded H and small alpha. The stated
vanishing positive budget follows. This implication uses no small
pointwise oscillation of the color.

## VPA5. Preserved limitation

The result applies to a single near-constant prior, including an actual
individual low or high population when the stated compactness and Holder
premises hold. The mixture of the two populations usually has variance
of order one. Neither the sign of a branch-reveal derivative nor a bound
for that mixed current follows from VPP. The exact earlier ARE reveal
identity retains an order-one information defect even when the two
within-branch variances vanish. This limitation is explicitly stated in
the candidate and survives this review.
