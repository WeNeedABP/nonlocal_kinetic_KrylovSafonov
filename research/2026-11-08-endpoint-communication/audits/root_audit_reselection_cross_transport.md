# Independent audit: reselection trace and instantaneous cross transport

Date: 2026-11-08. Reviewer: /root. Review status: **NO_GAP_FOUND in the stated auxiliary scopes.** This is a written mathematical audit, not formal verification or a resolution of the exact target.

## Frozen candidates

- notes/reselection_two_envelope_cross_transport_trace.md, Git blob 8008a64afec14f15b4aaca2f4324bf5ba65f4d0c (CT).
- notes/reselection_instantaneous_cross_transport_calibration.md, Git blob 4a716ba07251e2f02211039d4f1405b735b7be61 (IC).

Both complete candidates were read. This review independently reconstructs their displayed algebra, stop accounting, source hypotheses and calibration. Historical NSE/NUP/NTR source and audit versions are identified in CT; those inherited construction results are reused in their recorded scope, rather than freshly certified here in every detail.

## 1. The smooth shock identity has the correct scope and normalization

For a smooth branch envelope, differentiation in the center gives D_i,c=2b(c-v_i). With center noise sqrt(2)dB, the scalar gap Z=D_1-D_0 has quadratic variation 8b^2|v_1-v_0|^2dt. A positive lower branch separation makes the zero set have zero ordinary time by the occupation formula. It does not imply a finite crossing count.

Writing min(D_0,D_1)=(D_0+D_1-|Z|)/2 gives exactly the local-time contribution -L^0(Z)/2 for the symmetric local time specified in CT. The drift of Z under the v_0 flight is a_1-a_0+(v_0-v_1)·grad_x D_1+Delta_c Z; under v_1 it uses grad_x D_0 instead. Thus CT3 has both signs and the inactive-branch issue right. The note does not apply the contact source estimate to an arbitrary inactive local minimum or assert a rough limiting Tanaka formula.

## 2. The common-state finite-mesh ledger keeps its indispensable debit

For a genuine global minimizer of h_i+b|v-c|^2, positivity gives delta_q^2 h_i >= -2 min(b|q|^2,D_i). Integrating its negative part against the full stable tail gives C b^(sigma/2)D_i^(1-sigma/2). The finite-radius positive part consequently has coefficient lambda/2 in CT7. The continuous native source cap allows its Riemann sums; the candidate has explicitly excluded an unjustified mesh evaluation of a merely integrable source representative.

Under one predictable common flight V, the old-minimizer Taylor derivative is T h_i+(V-v_i)·grad_x h_i. Hence the signed B in CT6 is required, regardless of which envelope supplies V. Both postflight minimizers are chosen before the same fresh Gaussian increment. Each exact convex-center identity contributes mean 2bdh, so summing the two gives 4bdh. Their martingale terms have mean zero even though their increments are correlated. The nonnegative Bregman terms remain separate. The final exit-causing increment and predictable alive indicator are kept.

At a fixed classical field all remainders vanish on the fixed localization as mesh goes to zero. Retaining the joint marked occupation of V,v_0,v_1 suffices for the gradient terms; separate weak convergence would not. CT10 states the result for precisely this new common-state construction and does not import a path budget from a different selected law.

## 3. Complementarity gives the displayed necessary cost

For u in the common receiving ball, positivity at the reflected receiver gives h_i(u) <= (delta_(u-v_i)^2 h_i(v_i))_+ +2D_i. Since |u-v_i|<=R, its integral is bounded by R^(d+sigma)P_i+2|B_r|D_i. Summing and using h_0+h_1=alpha^-1+2KQ with Q positive gives CT11, with c_r=|B_r|R^(-d-sigma). The diagonal receiver is irrelevant to the Lebesgue integral.

Combining CT11 with CT10 produces the coefficient lambda c_r/(2alpha) in CT12 and the additional lambda c_r H times the horizon on its right. Dropping nonnegative terminal and Bregman terms is legitimate. Replacing the signed B integral by its positive part proves CT13. The two premises of CT14 are stated as unproved for the native continuation; neither follows merely from bounded initial envelopes.

For smooth envelopes, Delta v=-grad_c Z/(2b). Midpoint transport gives B=-Delta v·grad_x Z/2, which is CT15. The two endpoint choices yield respectively -Delta v·(grad_x S+grad_x Z)/2 and Delta v·(grad_x S-grad_x Z)/2, exactly CT16. Its selector is explicitly distinct from the finite-index NUP union selector.

## 4. The calibration is an actual shrinking-strip example

The step F has seminorm at most exp[-alpha log(L_0/C_F)]. The oscillatory perturbation has seminorm at most alpha(3+o(1)), since alpha log(alpha^-2) tends to zero. The fixed margin log(L_0/C_F)>5 therefore leaves at least alpha of slack. The literal bounded classical field W=W^0+tJ, J=-v W^0_x-LW^0, has source t(vJ_x+LJ). The chosen positive strip makes both source and total perturbation at most alpha^2. Full tails are retained: v Lchi is bounded even when sigma<1, because Lchi decays as |v|^(-1-sigma). The x-independent LF term creates no problematic v-weighted spatial derivative. Its smoothness and bounded velocity derivatives justify LJ by the small/large-mark split.

At t=x=0, the profiles reduce exactly to the step plus the fixed barrier. Bounded competitors give compact winners; their limits are 0 and L_0 because the limiting objectives are strictly decreasing on the left plateau and increasing on the right plateau. The barrier has zero x derivative there and chi equals one at both winners. Thus their x derivatives are exactly N and -N; the common velocity cancels and B=(v_1-v_0)N for every V.

The full receiving curvature is O(alpha^-1), whereas N=alpha^-2. The local branch convexity argument is valid: the step curvature has the favorable sign near each limiting endpoint, and the fixed barrier's negative second derivative near L_0 is dominated by the quadratic penalty. Consequently the individual center Hessians are uniformly bounded in a fixed center neighborhood. Source zero at the initial instant and receiving bounds do not pay this cross term.

The strip length tends to zero and may be far smaller than any fixed native block. This is sufficient to disprove the specified instantaneous estimate and insufficient to disprove the original Hölder estimate or a time-integrated native estimate. That distinction is made throughout the candidate.

## Remaining obligation

The common-law signed debit still needs a uniform integrated upper bound, with a compatible positive lifetime, or another argument that prevents native opposite-color overlap from being lost through this debit. A finite local-time budget and instantaneous source/curvature control alone do not establish it.
