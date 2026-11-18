# Independent audit: native Poisson resolvent and odd increments

Date: 2026-11-17 UTC. Auditor: `/root/receiving_exit`.
Identifier: **POR28-A2**, version 1.
Verdict: **NO_GAP_FOUND** in POR28 v2 at its stated integrated-native
scope. It does not close the optimized hinge source.

Candidate: `../notes/material_native_poisson_resolvent_odd_increment.md`,
version 2, exact blob `3cf41c2f31e6ffb9922e5cbbe6b4eb8c113cf2b2`.
The candidate was read in full. During review, version 1's use of a
lambda lower channel in the CPB specialization was clarified: the
actual folded row has lower bound lambda/2. Version 2 explicitly
selects ell=lambda/2. The correction changes only structural constants;
its exact prior version is preserved by the author.

## Bennett estimate and native conditional scope

The bounded predictable centered score has a deterministic upper
quadratic compensator c on each recent interval. Its exponential
martingale therefore gives the displayed sub-Gaussian bound for
|theta|<=1, without independence from the retained phase history.
For 0<=E<=1, normalizing E/epsilon gives entropy at most log(1/epsilon).
The entropy variational inequality applied to exp(theta|Q|), followed
by theta=min(1,sqrt(log(e/epsilon)/(Cc))), proves POR2 with both the
square-root and logarithmic terms. Concavity of
x sqrt(log(e/x)) and x log(e/x) gives the stated time-integrated bound.
The cancellation with I uses only that I is initial.

## Exact immediate-to-future identity

Every source S<=T has the complete future buffer [S,S+h] inside [0,H].
Condition on the actual source sigma field AFTER its jump: the original
future martingale increment has zero conditional mean, and the source
score is already known there. Event/age Fubini gives the rectangular
recent sum. Reversing the remaining drift integral gives exactly the
triangular weight 1-(t-S)/h and the coefficient h/c=1/a_r. This verifies
POR7 with its actual true receiving value and its stated sign. A source
that triggers the box stop has a frozen future label, which is fully
consistent with the same identity. No independent continuation appears.

For t<h the triangular recent sum is the uniform average of increments
M_t-M_u over [0,t], together with an atom of weight 1-t/h at u=0.
It is therefore still a convex average of recent martingale increments.
The blockwise exponential maximal estimate and a union bound prove
POR8; only deterministic quadratic-compensator bounds are needed.
Truncating at probability O(alpha^2), using E K=O(alpha) on the bounded
part and E K^2=O(alpha) on its tail, proves POR9. In particular this
argument never replaces E[count times A_W] by the product of their means.
The overshoot term in POR7 costs alpha/sqrt(c), since its true maximal
L2 norm is O(alpha). It is absorbed by the displayed POR10 bound.

## Odd-score identity and full-mark passage

The score sign[W(v+w)-W(v-w)] is predictable at the actual pre-source
state and odd in the selected annular mark. Multiplication by the
predictable indicator 1_(s<=tau_j) preserves centering and includes
the actual triggering jump. Pairing w and -w leaves exactly half the
absolute odd difference. Thus POR11 has the right factor and all
true receiver values.

The simpler C alpha normalized-annulus estimate uses the stated
one-sided inequality for the raw own error. Its even term is paid by
the native absolute paired curvature, its sender term by native
fidelity, and its receiver negative term by the deterministic AHB
range envelope evaluated at the REAL shifted velocity. For r<=1
the shifted velocity remains in the 2R_j approximation box when
R_j>2. Its ordinary beta moment is uniform. The far stable tail is
also integrable because alpha<sigma; beyond the approximation box
the bounded classical value costs M_j R_j^(-sigma), which vanishes
at fixed alpha.

Combining the two annular bounds gives POR12. The additive L_alpha
term from POR11 is absorbed by choosing the simpler branch when
r^(-sigma)<=L_alpha, and by the square-root branch when
r^(-sigma)>=L_alpha. The native moment errors can be made smaller
than the alpha and alpha^2 budgets at ONE sufficiently large j for
each fixed alpha. This choice is uniform in the bounded odd score
and hence uniform in r. The full small-mark weighted sum may then
be passed by its explicit dyadic majorant, not by a j-dependent
Taylor radius.

The Gaussian total-variation multiplier is C min(kappa r,1). After
horizon integration the deterministic kernel is bounded by C r^theta
for theta<min(1,sigma(1-gamma)). When gamma<1/2 one can choose
sigma/2<theta<min(1,sigma(1-gamma)), so the small-mark dyadic sum is
finite uniformly down to the Gaussian floor. The padding multiplier
p epsilon^(p-1) and alpha/delta normalization remain exactly as stated.
This verifies finiteness, not vanishing of the full source under the
proposed parameter schedule. The candidate explicitly keeps that gap.

The reviewed native inputs are CPB v2
`9c264371414cff9e6206dfe9c9abb6c36147c00d`, AHB
`1f03dfed40ed048469ae409ca9921d6bc36be82c`, and NCT28 v1
`39b6bfcc2f35c4bd30ec30441b9aa81e1a350a06`, previously independently
audited in this window. Fixed window:
2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
