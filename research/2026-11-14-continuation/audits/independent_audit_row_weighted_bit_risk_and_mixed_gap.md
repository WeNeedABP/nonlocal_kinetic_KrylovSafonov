# Independent audit of the row-weighted bit risk and mixed gap

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Verdict: **PASS within the one-channel and same-input scopes stated.**

Audited source: `../notes/row_weighted_bit_risk_identity_and_mixed_amplitude_gap.md`,
RQB version 1, exact blob
`cca0809e068ad19cc8c37c98636bd783d3a1f98a`.

## 1. Complete current and the exact density cross

All four output moments evolve under the same auxiliary symmetric
translation generator L. The jump product rule gives
partial_a u=Lu+Gamma_L(p,u)/p, with the density correction retained.
The coefficient-weighted bit error is evaluated using this original
posterior u, so lambda R_I<=J_q<=Lambda R_I follows directly, without
changing the denominator to a coefficient-weighted posterior.

For the frozen source-coefficient physical channel, its forward
moments are Lv and Lw. Differentiating the actual Brier risk and
using symmetry gives the complete reverse current

    C_q=2 int (w-uv)Lu-int v Gamma_Lu.

The favorable square is included. Differentiating J_q gives the
term -2 int (w-uv)partial_a u plus
-2 int u Lw+int u^2 Lv. The latter equals -C_q. Substitution of
the quotient identity therefore yields exactly

    partial_a J_q=-2C_q-int v Gamma_Lu
                         -2 int [(w-uv)/p]Gamma_L(p,u).

This checks both the factor two and the sign in RQB7. For a finite
jump channel, bounded u,q and integrable p make these expressions
integrable. The source correctly requires additional compensated
square/cross justification before any infinite-activity passage.

For constant p on a normalized torus, the density cross vanishes.
Integrating the identity leaves the true negative square and the
two J_q endpoints; discarding the nonnegative final J_q gives the
claimed upper bound by (Lambda/2)R_I(a_0). This is a scalar-row,
single-channel result. It is not a bound for independently changing
coefficients at every physical mark.

## 2. The marked diagonal remains distinct

For q_w and physical channel L_w, the derivative in the identity
must be along that same L_w. Differentiating the same J_(q_w)
under the complete stable semigroup instead acts on every L_z.
The source does not identify these different derivatives, sum an
infinite unweighted collection of bounded potentials, or drop the
density cross. This precise distinction is consistent with FBW's
full-mark calibration. Amplitude-dependent terminal weights would
also have separate derivatives, as explicitly stated.

## 3. Same-input finite-amplitude matrix inequality

Because the coarser channel is a Markov postprocessing of the fine
one, T_1=S T_0 with S a contraction in the corresponding output
L2 spaces. Hence A=T_0^*T_0-T_1^*T_1 satisfies 0<=A<=Id on the
single latent L2 space. Cauchy--Schwarz for A^(1/2) gives RQB10.
For a bit, the diagonal form is exactly the increase of its Brier
risk between those two observations.

Ordinary Cauchy--Schwarz in z gives the O(sqrt(M-z_0)) integrated
mixed gap. Using int_(z_0)^M z^(-2)dz<=1/z_0 gives the displayed
weighted tail bound. Priors or coefficients may vary between
separate comparisons, but each comparison must keep its own input
and latent coefficient fixed at the two amplitudes. The source
states this requirement and the need to verify the actual larger
noise bit-risk experiment before importing a native fine budget.

No correction is required. The exact remaining obligations are
the density cross, the full marked-channel aggregation, and their
identification with the actual signed native current. A positive
mixed-gap inequality alone does not supply that identification.
