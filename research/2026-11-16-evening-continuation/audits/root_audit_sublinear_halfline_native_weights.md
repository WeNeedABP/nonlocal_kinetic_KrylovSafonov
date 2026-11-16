# Independent review of SPH v2

CANDIDATE_VERSION: `native_sublinear_halfline_barriers_and_true_anchor_weights.md`,
Git blob `f81c1d2cecdb74193a22df62931ed8ff5a2f624f`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root` reconstructed the argument
independently of its author `/root/native_information`. This is an LLM
written mathematical review, not formal verification or external expert
certification. The root read the complete SPH argument, the complete
OAH source, and the corresponding SAO geometry. No numerical test was
needed for these estimates.

SCOPE_CHECKED_AND_NOT_CHECKED: The full scalar cutoff-uniform barrier,
its ground conjugation, exact anchor/shear Jacobian, resulting same-law
adjoint inequality, and remaining cap ledger were checked. The new
source/fine-face weights were compared to the exact already stated
OAH/GSL/FCL inputs. This does not independently re-audit their entire
historical native construction. It supplies no reference-row bound,
exit-prior payment, unrestricted Holder theorem, or target counterexample.

VERDICT: NO_GAP_FOUND at the stated auxiliary scope.

## Fragile barrier step reconstructed

With t=e-l>0, the pure centered power increment is t^p D_p(w/t).
On (0,1/2), D_1=0 and the p derivative is uniformly O(u^2),
including its cancellation of the constant and first u coefficients.
On [1/2,2] its negative part is O(1-p), since D_1>=0 there.
Integration against u^(-1-sigma) therefore gives a negative budget
bounded by C_sigma(1-p). On [2,3], every p>=3/4 has the fixed
strict positive floor 3^(3/4)-2. Choosing p_* close to one makes
the lambda-weighted crossing interval dominate the worst
Lambda-weighted negative contribution. This uses no tail integral
of the naked power and hence does not require p<sigma.

For a variable amplitude A, the odd first-order amplitude terms
pair to A'(e)w[(t+w)^p-(t-w)_+^p]. Its integral over w<=3t is
O(A(e)t^(p+1-sigma)); the second-order error is smaller by one
additional t. The positive main term is of order A(e)t^(p-sigma),
so a fixed sufficiently small t absorbs the amplitude errors.

The cutoff distinction is necessary and correct. If delta<=2t,
the retained interval includes all of [2t,3t]. If delta>2t, every
retained mark below the fixed r0 is already nonnegative by the
single positive receiver and the relative log-derivative bound.
No positive interval deleted by a cutoff is used. Marks beyond r0
have negative part bounded by their finite outgoing rate times F.
For t bounded away from zero the ordinary local Hessian bound
pays the small marks; at t<=0 all receiving terms are nonnegative.

## Conjugation and anchor transform

The identity L^G(B/G)=[LB-(B/G)LG]/G is exact for the frozen
original-even row. The cited Student-ground bound on LG/G then
preserves the one-sided lower inequality. The transformed row is
not asserted to be even.

The parameter calculation was checked directly:
pi_p(e)(B-T)^p de dT equals
chi(e)((B-r)e-xi)^p de dxi on xi>0 and e>xi/(B-r).
The factors e^(p+1), e^(-p), and e^(-1) cancel. Dividing the
pulled-back mass by G^2 leaves exactly a positive amplitude with
the inherited bounded relative derivatives, times the power hinge
over G. Detailed balance against G^2 de then transfers the bound
to arbitrary bounded nonnegative scores at positive cutoff.

The modified shear density has finite mass and stronger polynomial
decay than the inherited stable comparison density; it remains
positive on each fixed positive compact shear interval. Thus the
fixed coarse source interval retains its positive floor and the
true-anchor zero-offset fine face retains the cited native work
domination. Those conclusions keep the original order: profiles
fixed, physical cutoff removed at fixed native stage, then the
native limit. There is no uniform-in-all-profiles claim.

## Cap derivative and consequence

For p>0 the endpoint value of (L-tau)^p vanishes and its derivative
is integrable, including p<1. Integration by parts gives
partial_y g^(1)=K-l with K=p int_0^L (L-tau)^(p-1)n^tau d tau
and l=L^p n^0. Therefore the upper-anchor score survives, with
normalized scalar rate (p+1)/L. The written note correctly retains
the exit-versus-live posterior defect. SAO v2 includes the absolute
continuity regularity needed for these sublinear powers and shows
why this scalar change cannot itself supply an Osgood estimate.

ISSUES: No material mathematical gap found. The v2 reference
synchronization is substantive for scope hygiene: SAO v1's C1
profile class did not literally contain powers p<1; SAO v2 does.
SPH v1 is preserved separately and is not represented as the
reviewed byte version.

SOURCE_AND_HYPOTHESIS_CHECKS: OAH v1 blob
`eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87`; SAO v2 blob
`558319b8c7a2717d6a96528aabb255342328ba8a`. Exact stable order,
contrast, derivative, tail, dimension-one and actual-row restrictions
were retained throughout. The useful next step remains native
dynamic information, not another scalar cap substitution.
