# Independent audit of the recent-source entropy production criterion

Date: 2026-10-30. Reviewer: /root, reconstructing /root/label_geometry's complete argument.
CANDIDATE_VERSION: geometry_recent_entropy_production_lower_bound.md, a508b224ae7e1400a5723ac91abb8b46bbefe8b6.
REVIEW_MODE: separate live-agent mathematical reconstruction, not formal verification.
VERDICT: NO_GAP_FOUND at the stated conditional scope.

## Reconstruction

The common smoothing and corrected equal background preserve n_h<=m/h for h<1 and the incoming domination by A m, A>=1. RAD's exact inequality gives

    H'_e(h)+H_e(h)/h<=P_e(h)+B_e(h)+T_e(h)

with the signs in EPD2. The spatial cutoff term has the plus sign integral F.grad psi, and the physical-time cutoff term is integral E.partial_t psi. The latter is age integrable under the logarithmic cap. The available local flux only pays a WEIGHTED age integral of B; the proof correctly leaves B in its main conclusion.

At a fixed positive age, the convex perspective is bounded on the ratio interval [0,1/h]. Jensen gives the upper entropy convergence bound for a positive common approximate identity; the equal background has ratio one and zero truncated-entropy cost. Weak lower semicontinuity gives the reverse bound with the compact cutoff. Thus H_e(h)->H(h). The logarithmic cap permits dominated convergence on every fixed [a,b], a>0.

The RSE concentration argument localizes to a compact positive portion of the singular source. Its continuous normal approximations and short actual birth continuations may be retained inside the region where psi=1. Fixed positive recent mass in arbitrarily m-small sets yields H(h)->infinity by Jensen, without a numerical divergence rate.

Integration in h, then removal of smoothing at fixed a,b, yields

    liminf_e int_a^b(P_e+B_e)dh
       >=H(b)-H(a)+int_a^b H(h)dh/h-C_b.

The cap bounds H(a)/log(b/a) uniformly. Since H(h)->infinity, the logarithmic Cesaro average of H(h) also tends to infinity. This proves the superlogarithmic necessary signed-production statement exactly in the indicated order of limits.

The optional weighted variant requires its stated weighted integrability before age zero is included. Its physical-time debit after division by delta is O(delta[1+log(1/delta)]). The spatial debit need not vanish. A purely commutator conclusion needs a separate global flux/exhaustion or boundary argument, explicitly retained in the source.

## Consequence and remaining obligation

The source yields a new precise CONDITIONAL success criterion: an at-most-logarithmic upper bound on the same signed age-integrated commutator PLUS spatial cutoff flux would contradict a positive singular source. The proof supplies the lower bound under the singular-source premise. It supplies no upper bound, no smoothing-free chain rule and no complete spatial communication theorem.

MOST_FRAGILE_STEP_RECONSTRUCTED: fixed-positive-age entropy convergence before the lower age endpoint tends to zero; retaining the spatial boundary term when normalizing by log(1/a).
SOURCE/HYPOTHESIS CHECKS: RAD and RSE exact inputs; bounded self-source; retained positive-age birth horizon; local mass/flux; no regularity of a Borel normal or restriction of its current silently assumed.

