# Independent source-geometry audit of moving null-carrier exclusion

Date: 2026-10-28. Reviewer: `/root/source_geometry`.
Reviewed source: counter_moving_null_carrier_exclusion.md, frozen blob
4348b98981da84ba8fead34ca6c05ce0305da1d0.
Verdict: **NO_GAP_FOUND in the stated actual-law conclusions**, with the
now explicit joint measurability premise for a random past-known frame.

The initial reconstruction reviewed b30bb6015d5bfaac75aa959a2fda7406e81b0f04.
The only later source change explicitly states the measurable-frame
convention checked in MNA4 below; this clarification was inspected and
does not change the argument or verdict.

The full MNC1--5 source and FCR1--2 were read. The reviewer independently
authored the preceding MFC AC-frame result; MNC's a.e.-differentiable
extension and all-dimensional graph argument are checked below rather
than inferred from that earlier result.

## MNA1. Null-preimage lemma needs no Lusin-N property of the forward map

At a differentiability point t with |f'(t)|>=1/n, the derivative limit
provides k such that |f(s)-f(t)|>=|s-t|/(2n) whenever
0<|s-t|<1/k. On the set of such points with fixed n,k, restricted to an
interval shorter than 1/k, the inverse of f is 2n-Lipschitz. Restrict
further to f^{-1}(N): its image lies in the null set N, so its inverse
image is null. This argument works in outer measure and then by a
countable union. It does not assume that f maps null sets to null sets,
that f is AC, or that f has bounded variation.

This is the correct direction for rough translations. A singular part
of a BV frame does not invalidate the argument, because its derivative
still exists and is finite almost everywhere and no Stieltjes chain rule
is asserted.

## MNA2. All-dimensional terminal graph escape

The McShane extension is finite on the entire base for a nonempty domain:
Lipschitz control against any one base point bounds every term in the
infimum below and bounds the infimum above. Its Lipschitz constant is L.
The frozen graph center q and its sign are therefore F_s-measurable.

With A=delta^(1/sigma), selecting the even pair of balls near plus/minus
A e and suppressing only residual jumps above epsilon A gives a bounded
mean-one likelihood on [s,t]. Its bound exp(C Lambda epsilon^(-sigma))
is independent of delta. The selected-channel one-jump probability q_eta
is positive and independent of epsilon. Residual small-jump quadratic
expectation is at most C Lambda epsilon^(2-sigma)A^2. Choosing epsilon
AFTER eta and q_eta pays the Doob failure by a direct union bound. Thus
no false conditional independence or polynomial-versus-rare-event
subtraction is used.

The same good event controls the entire velocity path: before the
selected jump its difference from V_s is the small residual; afterward
it is the one selected mark plus that residual. Hence integration gives
the stated position error, not just an endpoint velocity estimate.

The transverse-base perturbation P_e(V_t-V_s) has norm at most eta A,
while the x perturbation is at most (1+eta)delta A. Inserting these into
the global Lipschitz graph inequality gives MNC2.3 with the correct sign.
The fixed choices eta<1/[8(1+L)] and delta<1/[8(1+L)] leave a strict
positive gap. Upward conditional convergence is legitimate because the
actual law has no fixed-time velocity jump and X is continuous adapted.
The graph avoidance assertion is therefore valid in every dimension.

Local C1 phase hypersurfaces with nonzero velocity gradient admit
countably many relatively compact implicit-function charts; the graphs
are Lipschitz on smaller chart domains. The countable union is a valid
partial-mass conclusion, not merely a whole-support exclusion.

## MNA3. Smooth moving scalar null layers

For each deterministic t, H_t(x,v)=phi_t+v.grad_x phi is C1 on the open
phase region, and grad_v H_t=grad_x phi. MNC2 therefore removes the
zero-derivative event wherever the spatial gradient is nonzero. The
joint event is measurable, so Fubini removes those critical times along
almost every actual path.

On compact subintervals of residence in U, phi(t,X_t) is AC and has the
displayed classical chain derivative. MNC1 then removes the preimage of
N at all remaining noncritical times. Local exhaustion is countable.
The result only concerns scalar null layers for d>1, exactly as stated.

## MNA4. Past-known rough frames

For a deterministic Borel a.e.-differentiable c, its derivative can be
represented measurably using difference quotients with a finite default.
FCR2 gives P(V_t=c'(t))=0 at every time where that derivative is finite,
and Fubini plus MNC1 proves the claim.

For a random frame known at time s, read “frame” with its standard
measurability meaning: c(t,omega) is jointly measurable and each time
evaluation is F_s-measurable. Difference quotients then produce a
jointly measurable derivative version with F_s-measurable evaluations.
The same frozen-target escape works for each t>s. This verifies the
extension without revealing any part of the actual process's future.
A progressively selected c=X would violate this premise, as the source
correctly warns.

## MNA5. Scope of the consequence

The source does not infer that an arbitrary singular occupation has a
countable smooth-null-layer cover. Nor does it infer that either Borel
color has a Lebesgue-null support. These missing geometric premises are
essential. The result is a valid strengthening of MFC and a partial
carrier exclusion, with no claimed solution of the unrestricted target.
