# Whole review of multiplicative spatial core deficits

Reviewer: `/root/backward_coupling`. Date: 2026-10-25.

Complete frozen source reviewed:
`spatial_core_deficit_transfer_20261025.md`, Git blob
`f51b5a2ec66caebaf03cd42daad4e7e21a378779`.

**Verdict: NO_GAP_FOUND for SCD1–SCD4 in their stated fixed-time and
one-scale actual-law scopes.** No summable multiscale consequence or target
Holder theorem is established by this result.

## Provenance

I read and reconstructed the complete SCD candidate. I authored JWP and OED,
and have discussed core continuation with the SCD author; this review has
shared mechanism context and is not blind. The main fixed-time argument
uses only the displayed profile formulas and ordinary implicit-function
continuation. I also checked the stated SCE/AEB use at its exact scope.
No formal or external expert certification is implied.

## A1 — Both square-root factors are needed

For `Xi=-r^2 grad_U(psi(U/r)W)`, the center derivative matrix is uniformly
positive relative to M when the W-posterior has a nearly total sufficiently
narrow core. At U=0, the negative Hessian of the compact product contains
the fixed positive quadratic curvature of psi times W; derivatives of W
supply another nonnegative term. The complement has a globally bounded
matrix relative to W. The deficit lower bound controls that complement,
so the same local nondegeneracy proof as JOC applies.

Differentiating the profile explicitly gives
`|grad_z Xi|<=C(r/delta)W min(|U|/r,1)` and
`|grad_U W|<=C r^(-1)W min(|U|/r,1)`. The latter is immediate from
`|grad_U logW|=2p |U|/[r^2(1+|z|^2/delta^2+|U|^2/r^2)]`.
For Xi the same bounds follow from its compact smooth factors and odd
linear vanishing at U=0. Cauchy–Schwarz and
`E_W min(|U|^2/r^2,1)<=C D` produce the two square-root bounds in SCD1.2.

Holding b fixed, the deficit numerator A=M-Z has spatial logarithmic
bound `|grad_x A|<=C A/delta`. At a stationary root the center derivative
of Z vanishes, while that of M does not. Its contribution to the total
A derivative is bounded by

`(C M sqrt(D)/r)(C r sqrt(D)/delta)=C A/delta`.

Thus the two square-root factors yield the needed full deficit D. The
quotient rule with `|grad_x cal M|<=C cal M/delta` proves the multiplicative
bound for cal D. No center derivative of W has been discarded.

## A2 — Fixed spatial collar and root separation

Integrating `|grad_x D|<=C D/delta` along a spatial segment of length at
most delta keeps the deficit below `exp(C)tau`. Integrating the center
bound keeps its displacement at `C r sqrt(tau)`. The logarithmic mass bound
keeps M positive. Choosing tau below a fixed threshold excludes loss of
nondegeneracy, escape from the chosen center ball, or finite termination of
the branch.

The local concavity region can be made uniform throughout the spatial ball:
weights at x and y within delta are comparable by the fixed logarithmic
spatial derivative bound. A near-total velocity core at the original center
therefore remains near-total in the positive score-Hessian region after
small fixed center shifts. The matrix is positive throughout that center
ball. Consequently the root there is unique for each y, so continuations
along different spatial paths agree rather than acquiring monodromy.

The same argument at any qualifying root excludes another qualifying root
within a fixed rho r. Thus the set of roots is locally finite and uniformly
separated; it need not consist of one global cluster.

## A3 — The actual annular-mass transfer

For an actual annular point `(x,v)` with a strong root b, its continued root
at every y in `B_delta(x)` remains within `C r sqrt(tau)` of b. Small tau
makes this displacement at most `a r/2`. Thus v remains in the claimed
annulus about the continued root, and the joint weight is bounded below
by a constant times delta^(-d). Integrating that lower bound in y over the
whole delta-ball supplies the pointwise indicator majorization in SCD3.

After integration against the original measure mu, Tonelli gives the sum
of weighted outside-core masses at all qualifying roots. The bump deficit
bounds each such mass by `C tau M`. Core dominance then gives M<=2Z.
The compact supports of Z at rho r-separated centers have uniformly bounded
multiplicity, so their sum is bounded by a constant times the spatial
convolution `int W(y-x,0)dmu`. Integrating y yields `C||mu||` exactly.

This use of compact Z before summing the noncompact M tails is essential
and correct. It avoids a hidden phase-space integrability assumption on W.
The final estimate is with respect to the original measure mu, not a
posterior observation measure or an unproved pushforward density.

The measurability qualification is adequate: qualifying nondegenerate
roots admit countably many local continuous charts, their uniform local
separation permits enumeration without duplication, and compact parameter
restrictions give closed sets with compact center fibers. One may exhaust
those restrictions and apply Tonelli to the nonnegative sums.

## A4 — Emission consequence and exact threshold loss

At one fixed scale, SCE supplies the continued weak-core root and the
actual receiving annulus for each retained anchor window. A later annular
anchor would violate the earlier no-large-jump condition, so at most one
anchor contributes at a receiving time. Thus SCD3 bounds the total receiving
occupation, and SCE's conditioned compensation supplies the lower anchor
mass. Their combination is exactly SCD4.1.

The admissible SCE window constant shrinks at least with the gap between
strong and weak core thresholds. Therefore the ratio of the SCD outlier
bound to the emission lower bound need not become small as the threshold
shrinks. The candidate explicitly preserves this dependence and does not
claim absorption. Distinct scale/root annuli are not asserted to be
disjoint. These limitations prevent a full projected occupation conclusion.
