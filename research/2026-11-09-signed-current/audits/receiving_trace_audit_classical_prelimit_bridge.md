# Audit of the original classical prelimit transport bridge

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.

CANDIDATE_VERSION: `notes/classical_prelimit_common_folded_transport_bridge.md`, Git blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separate worker reconstructed the complete candidate and ROR at blob `e1d7c45d9de47a7899638bd64c6e40d005e209c3`, checked MRP1--7 at `24bf43568433987c8b6f000bae1ca60d227d8b25`, and used the already fully read FPR/AHB sources. The reviewer separately proposed the conditional classical transport estimate recorded in CTP, while the root recovered and supplied the original classical sequence bridge. That collaboration is disclosed. This is written scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: the original classical approximation and tails, essential-source repair, fixed-profile full-row realization, stopped folded coercivity, true-exit and square budgets, clipping, and fine-face error are checked. The inherited all-birth strong Markov selection theorem is used at its stated scope rather than independently re-proved. No derivative of the continuous ancient limit, uniform core-density bound, copied receiving estimate, or target theorem is checked.

VERDICT: NO_GAP_FOUND in the stated classical prelimit scope, including the now explicit strict-future-buffer convention checked in Section 6 below.

## 1. ROR supplies the actual classical sequence without its extra row budget

ROR2 constructs \(W_j\) by shifting the original classical failure
sequence strictly before its time cap and multiplying smooth compact
phase cutoffs. It explicitly gives:

- approximation of the same ancient \(U_\alpha\) on the growing box;
- the global bound \(C_T(1+R_j)^\alpha\);
- the true receiving-tail residual
  \(j^{-1}+C_TR_j^{\alpha-\sigma}+Ce_{n(j)}\to0\).

These statements precede and do not use ROR's logarithmic row-window
constraint. Dropping that later constraint is therefore legitimate for
the present use. The cutoff changes no interior classical derivative,
and its velocity tail error uses the actual exterior values before
they are replaced by zero. Reflection changes the kinetic convention
to \(X'=V\) with the sign recorded in CPB.

## 2. The pointwise Pucci repair removes the essential-source problem

For fixed \(j\), the velocity Hessian and the global amplitude of
\(W_j\) are bounded. The small-mark second difference and the large-mark
constant bound provide one integrable majorant for both Pucci
extremals. They are consequently continuous in phase and time.
The transport derivative is continuous as well.

The almost-everywhere source bound implies CPB4. A strict violation
at an interior point would persist on an open neighborhood of positive
Lebesgue measure, contradicting the original assertion. Thus the
interval inclusion holds everywhere before exit.

Interpolating the two extremal sign rows realizes every value between
their scalar generator values. The clipped interpolation fraction is
Borel, evenness is preserved, and the zero-length interval convention
is valid. The resulting \(k_j^*\) is only a pointwise comparison row.
No law transfer and no occupation-density claim are required to use
CPB5 on the possibly singular selected law.

## 3. Fixed-j construction reaches the exact full row

The full folded \(q_j\) is continuous in phase and time for each
nonzero mark and has fixed two-sided bounds. Its generator on compact
smooth tests is continuous and bounded by dominated convergence.

For each \(r>0\), the stated additive stable baseline plus finite
proposal perturbation constructs the cutoff law from every birth.
The generator error on a fixed smooth test is \(O(r^{2-\sigma})\),
uniformly in phase. Stable maximal moments and stopping-time
increment bounds give tightness; continuity of the limiting generator
passes the martingale identities. The limiting generator is \(q_j\),
not an unspecified relaxed row.

The common continuation then uses FPR's explicitly inherited
closed-graph/conditioning/pasting selection on this fixed generator.
The classical \(W_j\) formulas hold for every solution of that
martingale problem. Thus the selection does not have to carry a hidden
tag or choose different equations for the two initial colors.
Sending \(r\to0\) at fixed \(j\) supplies no uniform core-density bound,
and the candidate correctly does not claim one.

## 4. The folded cusp and true exit are both handled

The concavity identity gives
\[
\delta_w^2H=s(W_j)\delta_w^2W_j-R_w,\qquad R_w\ge0.
\]
Combining the exact pointwise row comparison with \(k_j^*\ge\lambda\)
gives the displayed negative curvature and concavity terms. The
source remainder \(s(W_j)g_j\le h_j\) adds a nonnegative contribution
to \(K\) in CPB6, with the correct sign.

At \(W_j=1/2\), the cusp's pointwise absolute second difference need
not have an integrable stable integral. This is not presumed in the
proof. The bounded classical raw semimartingale has a finite expected
concavity compensator after localization. Lower ellipticity pays the
paired nonnegative remainder on actual occupation. Combining it with
the finite raw second difference justifies the finite-annulus limit
and yields the continuous increasing \(K\).
No unaccounted continuous martingale local-time term is lost.

Before exit the same-profile range estimate applies to \(W_j\) up
to \(\delta_j\). At the true exit the global bound \(M_j\), multiplied
by the actual exit probability \(CR_j^{-\beta}\), gives precisely
\(R_j^{\alpha-\beta}\) in \(L^1\) and \(R_j^{2\alpha-\beta}\) in the
squared estimate. The overshooting velocity is never replaced by a
boundary value. Since \(4\alpha<\beta\), both errors vanish at fixed
\(\alpha\).

Optional sampling now gives CPB8. The pointwise inequalities CPB9
then pay \(|TW_j|\) and \(|L_{q_j}W_j|\) separately on the same
pre-exit occupation. This is exactly the conditional transport-use
estimate in CTP, now supplied with original classical inputs.

## 5. Square, clipping and fine-face estimates retain their errors

Integration by parts in \(K H_j^{\rm fold}\) gives the claimed bound
for \(E K_T^2\). The upper bound \(H_j^{\rm fold}\le1/2\) and lower
bound \(-O_j\) are enough. Cauchy--Schwarz absorbs the product
\(E[K_T(O_j+Th_j+\int\eta)]\), leaving CPB10.

The raw drift satisfies \(TV(B_j)\le Th_j+C K_T\).
To bound its martingale bracket, use
\(U^2-U\le\operatorname{dist}(U,[0,1])
+\operatorname{dist}(U,[0,1])^2\), the initial bit error, and the
product \(O_jTV(B_j)\). CPB7 and CPB10 pay that product without a
factor \(M_j\) in the final estimate. The usual two convex clipping
compensators then have total expected increase bounded by the
overshoot plus raw drift variation. The bounded-square identity for
the tag deficit pays the full clipped martingale bracket. This
reconstructs CPB11.

After exit the stopped live label need not be a function of the
current un-stopped phase. CPB12 correctly uses a separate continuous
phase estimator and adds the exit probability. At fixed \(j,t\), an
independent observation tending to \(Z_t\) makes that estimator
converge in probability and in bounded mean. Its remaining squared
prediction error is at most the exit probability, proving CPB13.
For a moving fine face the same argument is applied on strict
finite strips, using the absence of deterministic phase jumps and
retaining the exit event. Its integrated version follows by bounded
convergence.

## 6. A finite-buffer convention for the stopping-posterior corollary

OPRT/OPS define their canonical version using positive future averages,
so an invocation on a closed horizon \([0,T]\) requires the common family
and field to be constructed on a strictly larger finite strip.
Equivalently those results may first be invoked on every strict prefix
of the chosen construction strip.

The revised candidate explicitly makes this construction. ROR permits
any fixed finite strip and a strict shift before the ancient time cap.
Thus applying CPB on \(T+1\) and using its estimates
on \([0,T]\) supplies this convention without changing the claimed
native orders. This is a horizon bookkeeping point, not a density or
regularity premise. No future extension through the original cap is
required.

MOST_FRAGILE_STEP_RECONSTRUCTED: replacing an almost-everywhere
original source statement by a pointwise Pucci interval uses the
continuity of the fixed classical generator extremals before the
possibly singular common law is constructed. This removes exactly
the source-exception issue without assigning a pointwise equation to
the continuous ancient limit.

ISSUES: no material gap found under the explicit inherited selection
and finite-buffer conventions. The final scope remains prelimit and
pre-exit. Passing \(j\to\infty\) does not identify \(TU_\alpha\), nor
does ordinary-occupation transport payment transfer to copied or
source-receiving priors without another estimate.

Version record: the prior audit of CPB v1 is preserved at
`../versions/receiving_trace_audit_classical_prelimit_bridge_v1.md`,
blob `89742f5e5a5a3d76e76d84ce40318a8458ff1c34`. The candidate diff was
checked: it adds the explicit finite future buffer and its version record;
its mathematical formulas are unchanged.
