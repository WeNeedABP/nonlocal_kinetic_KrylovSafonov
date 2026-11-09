# Audit of the same-path Galilean coarse observation

Date: 2026-11-09 UTC. Auditor: `/root/receiving_trace`.
Verdict: **NO_GAP_FOUND in the stated auxiliary identities and scope**.
This is an independent mathematical reconstruction, not formal verification
and not a resolution of the repository's unrestricted target.

## Exact source and audit scope

Reviewed `notes/galilean_coarse_noise_native_transport_identity.md` (GCN),
blob `b5ad7ba7e6e713ba0747922c84c97f1e9ae37e78`.
The predecessor, blob `f138eb45d78b582b1d0d0c6842014952f8414774`, is retained
under `versions/`. The only revision makes the actual prebirth exit flag
and the stopped cohort convention explicit in GCN8. I requested that
clarification during this audit. No source equation was otherwise changed.

I read GCN in full, checked its exact bytes, and checked the invoked
interfaces against the complete local FPC source,
`first_product_source_cohort_native_ledger.md`, blob
`df7c59b45683c4dee3b570780eceb1469e283adc`, and CPB v2,
`classical_prelimit_common_folded_transport_bridge.md`, blob
`9c264371414cff9e6206dfe9c9abb6c36147c00d`.
I authored the distinct TFV observation/fine-face source used in GCN3;
the overlap between the two notes is disclosed and has not been counted
as a new independent proof of TFV.

## Reconstruction

1. **The enlarged physical law is exact.** For fixed terminal parameter
   `L` and one independent fixed `R`, differentiating
   `Xhat=X+(t-L)R`, `Vhat=V+R` gives `dXhat=Vhat dt` and the original
   velocity jumps. At fixed `R` the inverse coordinate map is a
   deterministic bijection, so GCN2 gives the literal same common row
   on the enlarged phase. Increment evenness, the truncation convention,
   and both stable bounds survive unchanged. The mixture does not gain
   an unproved common Markov property after `R` is forgotten.

2. **Transport and raw curvature are paid on the original occupation.**
   The time derivative of the pulled-back field contributes
   `-R.grad_x W`; the transformed velocity contributes `+R.grad_x W`.
   They cancel exactly. A vertical jump changes only the original
   velocity by the same mark, giving GCN6. At the actual transformed
   state the field is exactly the original field, so CPB's three
   nonnegative stopped costs are unchanged before and after averaging
   `R`. No moment of `R` or copied-receiver derivative is needed. The
   original exit remains the stopping rule and retains its overshoot.

3. **The first-source corollary contains no counting factor.** The
   revised GCN8 selects the first birth while the original path is
   alive. Its left alive flag is predictable before the marked jump;
   hence it changes the incoming source measure but preserves the
   product law of the new velocity. A jump that itself exits gives zero
   subsequent stopped cost. Retaining the alive record and the original
   exit rule, disintegration in the one selected stopping time gives
   exactly the displayed equality. The selected population is a
   subpopulation of the original law, which proves the cost bound.
   Discarding already exited births costs at most the explicitly retained
   exit probability in any lower bound for cohort mass.

4. **The coarse score differentiates the independent source coordinate.**
   For `A_tau=grad_v-tau grad_x`, the derivative of
   `g(y-z-D_-tau R)` in `R` equals `-A_tau g`. Integration by parts
   therefore gives the positive sign in GCN11. Integrable derivatives
   of the Student density justify the distributional calculation and
   the positive-age versions. The latent coefficient weight does not
   depend on the independent `R`, so the same bounds apply to each
   nonnegative physical coefficient flux, without differentiating the
   coefficient. The posterior quotient bounds follow from the two
   positive colored densities and their relative derivative bounds.

5. **There is no free bracket gain.** Directly computing both
   commutators in GCN13 gives `+grad_x` and `-grad_x`. Their sum is zero.
   The physical receiving derivative remains
   `grad_v=A_tau+tau grad_x`; the transverse coordinate
   `x+tau v` is annihilated by `A_tau`. The note does not replace the
   physical derivative by the well-controlled oblique derivative.

6. **The projected path and its limitation are stated correctly.**
   The product rule for `A_t^L=X_t+(L-t)V_t` cancels the two transport
   terms. For `t<L`, scaling the velocity jump by `L-t` multiplies its
   stable measure by `(L-t)^sigma` and replaces its row argument by
   `h/(L-t)`. Evenness cancels the finite-annulus truncation correction.
   The deterministic clock in GCN16 removes only this scalar factor.
   Predictable projection to a smaller filtration preserves positivity,
   evenness, and upper/lower bounds, while it need not preserve the same
   row for the two tags. The proposed endpoint-overlap statement is
   therefore explicitly a further obligation; backward Harnack for one
   common row has not been substituted for it.

## Conclusion and retained gap

GCN supplies an exact enlarged-state interpretation, an unchanged native
transport payment, and useful oblique score identities. The physical
receiving derivative, hidden-parameter posterior refit, and uniform
endpoint overlap remain unproved. The source does not claim that these
identities control the complete normalized signed current or solve the
target.
