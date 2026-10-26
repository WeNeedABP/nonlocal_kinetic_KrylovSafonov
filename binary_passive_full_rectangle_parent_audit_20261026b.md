# Parent audit: binary full-rectangle passive first variation

Date: 2026-10-26. Reviewer: /root.
CANDIDATE_VERSION: binary_passive_full_rectangle_bound_20261026b.md,
Git blob 51b0539d739d9c618ee05f22a0b23b69b049e026.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Parent reconstruction of the complete proof.
The parent suggested extending the earlier diagonal estimate to a rectangle
and observed that subGaussian odd Lipschitz maps suffice. The author found the
decisive spatial-Schur split independently; this audit is therefore separate
reconstruction with shared research provenance, not a blind independent review.

SCOPE_CHECKED_AND_NOT_CHECKED: All q,h>0, scalar spatial binary atoms of equal
velocity, fixed mixing probability in (0,1), uniformly odd Lipschitz scalar
endpoint maps, fixed positive amplitude interval. No general-prior,
unequal-velocity, higher-dimensional, actual occupation, local-exit or Holder
conclusion is checked.

VERDICT: NO_GAP_FOUND.
ISSUES: No unresolved mathematical issue found in the frozen scope.

## Reconstruction

The copy scaling sends separation d to r=d*h^(-1-1/(2alpha)) and endpoint
normal variance q to k=q*h^(-1/alpha). Its Levy measure becomes
c_alpha*(dh/h)*k^(-1-alpha)dk. The rescaled map has the same Lipschitz constant
even if the original map depends on q; uniformity permits this dependence.

For C=[[M2,-M1],[-M1,M0]], B=M2-M1²/M0 and mu=M1/M0 lie in (0,infinity)
and [0,1], respectively. Direct inversion gives beta_v=r*mu/(a*B) and
D=2*r²/(a*B). The equal-velocity pre-posterior is exactly the stated logistic,
including its mixing-weight offset. Its directional second derivatives are
bounded by a constant times beta_v². Oddness centers the endpoint displacement,
so Taylor's remainder gives C*k*r²/B².

For any odd Lipschitz map T with T(0)=0, symmetry gives
E exp(t*T(B_k))=E cosh(t*T(B_k))<=E cosh(t*L*B_k).
Thus the conditional post-logit has the stated subGaussian variance proxy.
Splitting its classification loss at a fixed fraction of D gives the
exponential bound, with a constant depending on the fixed prior weight.
The exact identity for D²/(D+L²*k*beta_v²) gives the lower bound
c*r²/(B+k). Both the pre- and post-classification errors obey this bound.

The elementary min(kX,Y) integral is exact. The small-r estimate is
C*r^(2alpha)*B^(-2alpha). For k<=B, combine Taylor with the classification
bound exp(-c*r²/(2B)); the resulting expression is
C*r^(-2alpha)*u^(2alpha)*exp(-c*(1-alpha)*u/2), u=r²/B.
Its supremum is finite since alpha<1. For k>=B, the classification
bound integrates directly to C*r^(-2alpha). This large-r bound is
pointwise in C and requires NO positive stable-clock moments.

For the small-r average, B=(1,mu)C(1,mu)^T>=lambda_min(C), so all required
negative moments follow from the two-interval copy estimate (also supplied
by the later finite-frame proof). Hence the normalized current-size integral
is bounded by C*min(r^(2alpha),r^(-2alpha)). Its integral against dh/h equals
(1/gamma) times its integral against dr/r and is finite at both ends.
Tonelli applies because the integrands being bounded are absolute values.

At coincident spatial atoms the pre-posterior is constant and the first
variation is exactly zero, even if one permits separate latent-label maps.
A common translation changes only observation coordinates, and an affine
change of the two attached labels multiplies the first variation by their
squared difference. These final scope statements also check.

## What the result does not prove

This is a full-quadrant uniform FINITE bound. It is not uniform vanishing
as current cutoffs shrink over families with d tending to zero. The active
scale moves with d. It does not permit averaging nonlinear binary posteriors
to claim a many-atom theorem. It also bounds the unconditional first variation,
not the raw finite entropy gain; removing or weakening the coefficient-one
mixture defect would invalidate the intended use.
