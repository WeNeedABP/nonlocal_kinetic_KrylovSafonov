# Independent audit of count-linear capped descendant work

Date: 2026-11-10 UTC. Reviewer: /root.
Verdict: **NO_GAP_FOUND in the stated native-work scope.**

Exact source reviewed: ../notes/count_linear_capped_source_descendant_native_work.md,
Git blob 5b79ba1d4966e28126ace25668a0059067ff50d9 (CWL).
The review reconstructs the uniform channel extension, optional-sum transfer,
accelerated drift and scaled endpoint cancellation. This is a written
mathematical audit, not a formal proof verification.

## 1. The dilated old channel has uniform native inputs

The even channel in CWL3 is a genuine subkernel of the SAME original
increment-even row. Its product component has old intensity
g_R(V)=R^{-sigma}g(V/R), bounded uniformly in R>=1. Thus every fixed
moment of its stopped old count is bounded uniformly. A selected
true exit jump belongs to this count.

For either immutable bit I, the receiving deficit is affine in the
clipped field, G_y=I+(1-2I)f_y. Pairing only the even incoming channel
gives exactly CWL7. Its total intensity is 2g_R(V), and its centered
second-difference coefficient is bounded by a fixed multiple of the
original stable measure. Therefore its uncounted receiving deficit
is bounded by C(G+A_f), with a constant independent of R. There is
no assertion of source-receiver symmetry.

These are precisely the channel-specific inputs to CWF. In the
folded product N_R H, the terminal negative height is bounded by
the original overshoot. The sharp CPB estimate E O_j^2 <= C alpha^2
+ o_j(1), together with the uniform old count second moment, gives
a contribution C alpha+o_j(1). A weaker overshoot-square bound would
not suffice, and CWL explicitly states this dependency. Subsequent
counted clipping and affine-deficit products use nonnegative actual
postjump receiving terms. This verifies the R-uniform version of
CWL8 in the original native order.

The NCJ product A G^2 then bounds the SAME optional square sum by
C D. At a selected event the additional product term is G_post^2;
its sign is favorable when isolating the jump square. The old
terminal deficit and old finite variation are covered by CWL8.
This gives CWL9 without a change of law.

## 2. Selected absolute jumps need only the counted first deficit

The elementary inequality |f_y-f_v| <= G_y+G_v uses one fixed bit
at both endpoints. It holds at an exiting receiver as well.
The marked product channel is finite, so its compensated expected
absolute jump sum is
E_old integral A [g_R(V)G_v + integral J_R(V,dy)G_y] dt.
CWL8 pays this by C D, uniformly in R. No absolute variation of
the full infinite small-jump process is asserted or required.

This is a substantive distinction from the optional square estimate:
it is available for the designated finite channel and is exactly
what is needed to pay the added reset drift after acceleration.

## 3. Literal capped weights and path-density domination

The full capped likelihood uses the actual predictable intensity:
lambda_t is a_* R^2 before the numerical count cap and a_* R^{-sigma}
after it. Its exponential likelihood factor is at most one, and
its count multiplier is bounded by
mathfrak A_R=(R^{2+sigma})^{K_R}. Thus the stated upper bound retains
the full likelihood cost.

The initial ground-state normalizer is R^{-sigma}a_0(R), where
a_0(R)=integral r_0(v)g(v/R)dv. Monotonicity of the radial Student
profile gives a_0(R)>=a_0(1)>0 for R>=1. The lower potential bound
V_R>=-C R^{-sigma}, and g_R<=C R^{-sigma}, imply the uniform
current-time density bound C_T mathfrak A_R. The same bound at
the fixed terminal time transfers any nonnegative common-path
functional, including optional sums.

The literal HST weight retains every postcap event. Pathwise,
L_h(t-) <= 1+N_R(t-)/(h a_R) <= P_{R,h}(1+N_R(t-)),
where P_{R,h}<=C R^sigma/h. Before the original exit this count
coincides with the stopped count in the native input. After exit
the stopped field is constant, so its work and jump sums acquire
no omitted contribution. This verifies the use of the same
domination for all the displayed work terms.

## 4. Transfer precedes actual compensation

The square sum in CWL14 is first transferred as one nonnegative
path functional. Only after this transfer is it compensated under
the actual capped law. Its new compensator is the full actual
Gamma_cap, including both the ground-state row and the accelerated
designated reset. The predictable pre-event weight includes the
actual exiting jump. No extra global domination constant for the
fast transformed row is needed.

The identical procedure applied to the selected absolute sum gives
E_cap integral L_h lambda_t P_eta_R |f_y-f_v| dt
<= C mathfrak A_R P_{R,h} D. Since lambda_t>=a_R,
the acceleration correction
(lambda_t-a_R)(P_eta_R f-f)
is bounded in absolute value by this integrand. This reconstructs
CWL16--17 with neither a lambda_hi factor nor deletion of a rare cap
event. After the cap the correction is zero while its ordinary
selected events remain in the weight and the optional sums.

## 5. Both scale factors in the ground-state correction are necessary

The old NMS estimate is uniform for the family b_R(v)=g(v/R):
its sup norm and Lipschitz norm are uniformly bounded. Its counted
entropy and even-receiving inputs are exactly the uniform inputs
already checked above. Consequently
E_old integral A |Gamma_q(b_R,f)| dt <= C D Phi_sigma(D).
Multiplication by R^{-sigma} gives the corresponding bound for
Gamma_q(g_R,f).

For the actual correction Gamma_q(g_R,f)/g_R(V), retain the
endpoint factor g_R(V_t) in the exact current-time likelihood
before cancellation. The remaining normalization is
1/(R^{-sigma}a_0(R)), which contributes R^sigma. It cancels the
R^{-sigma} from Gamma_q(g_R,f). The only remaining scale loss is
the pathwise shot-weight bound P_{R,h}. This verifies CWL21.
Replacing the initial normalizer by a_0(R) prematurely would give
an incorrect scale; the source displays both factors correctly.

The NMS modulus Phi_sigma is exactly the audited piecewise modulus:
constant for sigma<1, a double logarithm at sigma=1, and
log(e/D)^{1-1/sigma} for sigma>1. No endpoint-uniform or optimal
constant is claimed.

## 6. Stopped-field package, limits and exclusions

The clipped field's original predictable variation already contains
its clipping compensators. Changing law adds the covariation drift
Gamma_q(g_R,f)/g_R(V) and the finite designated-channel acceleration
drift. Their absolute integrability was proved separately, so the
localized semimartingale identity passes to the stopped field. This
checks CWL22--23.

The source population's own receiving source and a derivative of
h are not terms in this field-only variation. The source explicitly
keeps them separate. Its exit estimate also correctly retains the
square root of the old exit probability rather than claiming a new
linear native bound for that separate event.

Fixing alpha,R,h before removing the original classical and exit
errors is essential. With R^2 log R=o(log(1/alpha)) and h=R^{-1/2},
the likelihood, polynomial weight, and NMS logarithm together cost
alpha^{-o(1)}. Thus the displayed work is alpha^{1-o(1)} after the
prescribed limit. This statement does not improve the separate
spatial fine-risk estimate by relabeling its deficit.

The result proves count-linear work transfer for the actual native
field under capped descendants. It does not prove uniform
integrability of their spatial occupation, a literal Borel normal
trace, or a current estimate for a different measurable normal
field. It also leaves the original signed heterogeneous copied
current open.

Load-bearing inputs used in this reconstruction are CWL's exact
listed CWF, NCJ, NCE, NMS, FCD, CAC, HST, WNC/WJD and CPB sources
and their matching written audits. The relevant CWF and NMS
arguments were reconstructed directly; the scaled likelihood and
literal shot conventions were checked against the displayed exact
CWL formulas and the established source identities.

This audit was written through the functioning GitHub connector
while the local executor was unavailable. No local execution or
numerical experiment is claimed.
