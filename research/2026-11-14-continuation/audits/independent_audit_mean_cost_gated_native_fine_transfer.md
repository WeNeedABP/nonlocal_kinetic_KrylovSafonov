# Independent audit of mean-cost gated native fine transfer

Date: 2026-11-14 UTC. Reviewer: /root/covariance_gate.

Exact source read in full:

- MCF v1, `../notes/mean_cost_gated_balanced_replacement_preserves_complete_native_fine_budget.md`, blob `6089f1d8d659daccad4dc4132495015b6910bfac`.

Result: **PASS for the stated gated physical population and its complete
uniform native fine budget.** The rejected reaction is explicitly
unpaid. This is a proof audit of the auxiliary theorem, not a solution
of the original regularity problem.

## The cost and its original-law representation

The pointwise classifier estimate uses the same near-bit level sets as
LFB. A parent at a good level whose complete reference displacement
has length at most the fixed separation fraction is classified
correctly. All other cases are bounded by the bad-parent indicator or
the full tail probability in MCF1. Thus the estimate applies to any
finite current population and requires no moment bound for a new one.
Changing the separation fraction changes only structural constants.

The original-q value K is nonnegative and bounded by C(M-z), because
P^q g<=exp(C_g age)g and the running classifier cost is bounded.
The product identity for the natural ground transform gives exactly

    (partial_t+A_q)(g K)=g(D_QK+c_g K)=-g b/tau.

Consequently MCF5 holds in Duhamel form even for the Borel sharp
classifier; no derivative of that classifier is taken. Pairing this
value with the common ORIGINAL initial population and using Tonelli
gives MCF6 exactly. Only there is the original common-population
layer cake invoked. The structural one-time color rescalings preserve
its bound. The full displacement-tail contribution is carried along
with the bad-level contribution.

## Balanced source and the mean cancellation

At a fixed output, the acceptance probability in color i is a_i.
Multiplying the color-i marginal by its own acceptance and the other
color's acceptance probability gives the same raw density
beta a_post lambda a_0 a_1 in both colors. Receiving g cancels the
source divisor g(W), as in RWB. Every accepted receiver in color i
has K_i<=e_i+epsilon. Its birth cost is therefore at most
beta T_acc(e_i+epsilon), separately for each color.

The main uniform death rate is 2 beta T_acc/P, and P_i=P/2.
Its cost is exactly beta T_acc e_i. Subtracting it leaves only
epsilon beta T_acc. The additional scalar ground normalizations
are explicitly retained and cost at most C_g E_i. The physical
generator has already contributed -int b_i dmu_i/tau through the
original-q value equation. This reconstructs MCF14 with no missing
potential or death term.

The fixed-prefix mild construction is legitimate in the same
weighted variation framework as CRR. K is bounded on that prefix
and the gate is Lipschitz. The relevant conditional acceptance
numerators are bounded by their output masses. Multiplication by
a_post lambda cancels the possible reciprocal small-color masses
in their variation estimates. The actual uniform color masses
remain fixed and positive. No claim of uniformly finite original
unweighted mass at tau=0 is needed.

## Fine integration and current scope

Multiplying MCF14 by the ordinary-time factor exp(-C_g(t-t_0))
and using K(t_f)=0 gives MCF15. Since T_acc<=T_chi and the exact
RWB mean identity bounds the total receiving-g event clock by
C log(M/z_0), the choice epsilon_M=1/[1+log(M/z_min)] leaves a
uniform cost. The identity dt/tau=dz then gives MCF17 after the
initial horizon integration. The whole proof keeps the complete
displacement cost, so no new moment or current-theta/future-H
comparison is being silently assumed.

The fresh reference postprocessing preserves equality of the
accepted source colors, so CRR's old-posterior source/death gain
applies with T_acc. In the low-risk region it cancels T_acc/tau.
The remaining positive reaction is precisely T_rej/tau. Nothing in
the mean-cost cancellation estimates that rejection, nor does
positivity of the reference kernel ensure a nonzero acceptable
conditional receiver set at every output. The note correctly
retains this as an independent mathematical obligation.

The reviewer reconstructed the source/death algebra from RWB and
CRR and checked the original fine conversion through PBF's exact
bad-level potential and the stipulated LFB classifier separation.
The source MCF was authored separately by /root/repo_setup.
