# Review of the signed quantile budget and its regularization cost

Date: 2026-10-25. Reviewer: `/root`, separate from author
`/root/phase_selection`, with shared project context. LLM scrutiny, not
formal verification. Full source reviewed after scope clarification:
`quantile_regularization_budget_20261025c.md`, Git blob
`1dbfe0c690c0d0c986fb46baa12fb41514dadc51`.

Verdict: **NO_GAP_FOUND within the stated smooth quantile-law scope.**
The cell-count-independent integrated upper bound is positive progress,
but its h-dependent cost does not close the unregularized transport premise.

## Relative generator estimates

The completed-square determinant formula in GPA2 gives the stated global
log-gradient and relative Hessian estimates, with eta bounded by C h^(-2/sigma).
Along a segment of length at most h^(1/sigma), integration of the global
log-gradient bound compares the endpoint and intermediate F_h values by
a structural factor. Centered Taylor expansion therefore gives the lower
small-jump bound relative to the base F_h, rather than merely an absolute
Hessian bound. Above that scale, positivity bounds the negative centered
increment by 2F_h. Both stable integrals scale as h^-1. This proves the
independent-jump lower bound without invoking a false pointwise upper sign.

For transport, the congruence factorization of C_h and C_h' gives
`0<C_h'<=C C_h/h`. The log-determinant derivative is bounded by C/h because
S+C_h>=C_h and the matrix dimension is two. The exact GPA transport identity
then adds g(h)eta<=C/h. The signs and h powers in QRB1 are correct.

The upper averaged sign requires the separate PMS convex-transfer result.
At review request, the author inserted its exact regime: integer beta>=2,
the structural slope bounds, `ell^2(N-2)>=2(beta+2)L^2`, and the GPA-small
kappa. The frozen source does not claim that sign for arbitrary populations
or arbitrary real beta. The conditional cell law is simply a permissible
initial measure for this averaged inequality; no iid-path coupling claim
is needed.

## Endpoints and actual-law moment control

The determinant upper envelope gives the correct coefficient
beta(1+2/sigma) in log(1/h). For the opposite endpoint, the trace bound
on S and the uniform bound on C_h give a logarithmic lower bound for F_h.
Jensen has the correct direction: log E F_h>=E log F_h. Summing cell masses
then returns one global phase log moment, without a small-cell denominator.

The maximal velocity tail proof is valid for predictable state-dependent
increment-even kernels. Before the first jump larger than a fixed fraction
of R, the retained compensated martingale has quadratic variation at most
C T R^(2-sigma). The L2 maximal bound and the large-jump rate give
C T R^-sigma. Symmetry removes the finite-band drift. Integrating the
tail pays maximal moments of any positive order below sigma and hence the
claimed logarithmic moment. The pathwise bound on X by the velocity
maximum then pays the spatial part. Compact support at later times is
not assumed.

## Signed identity, aging and limitations

Starting from the separately reviewed QLP identity, rearrangement gives
exactly QRB3.1. The generator quotient lies in [-C/h,0]; the upper flux
bound must therefore retain C T/h. The endpoint choices in the upper and
lower bounds use the initial and terminal log moments respectively and
are consistent with their signs. Parent boundary terms remain included.

For h=h0+t the additional derivative is nonpositive and has magnitude
at most C/h. Integrating gives the displayed logarithmic age cost. At a
fixed positive time the test still has h=t as h0 tends to zero, so this is
not convergence to the unregularized local-posterior functional. For a
decreasing remaining-time parameter, the GPA averaged upper sign applies
to G F_h-partial_h F_h, but supplies no uniform lower bound on its negative
magnitude. The source correctly retains that distinction.

A summable mixture keeps its weights. The estimate does not permit
discarding small weights on fine scales, nor does it imply a bound on
the unweighted h->0 flux. Finally, the whole argument assumes the smooth
moving-quantile identity, positive boundary densities, conservation and
the selected-parent face terms. Uniform estimates at actual approximation
levels alone do not pass those moving boundaries to a rough limiting law.
All of these restrictions are explicit in the repaired source.
