# Independent audit of horizon-weighted action and the prefix telescope

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Reviewed source: cutoff_cascade_weighted_occupation_action.md,
frozen 237f90b591a5aa5817e6c050d354eaf26233aa66.
Result: NO_GAP_FOUND in its stated weighted-action and canonical-prefix
scope. I read the full source and reconstructed each estimate. I did
not propose CWA1 or CWA3; the parent and source author disclosed their
contributions. The unrestricted target remains unresolved.

Dependencies already read and independently audited in full: GQA
ae9105d05414ada52e2324c29c989b9ae4b5a1a8 and SJO
ca310024bb28c5d9029029d5f69f7c8c61813722. Their audits are
scalar_audit_scalar_gram_action.md,
423c82035d19a7f96f9c299de0a77b0507382bfd, and
scalar_audit_small_shell_joint_occupation.md,
11376e508e3f2565d65ca4094c6ae21b1ffe6afe.

## CWA-A1. Weighted entropy from actual action stops

For deterministic finite pathwise action, the forward likelihood entropy
under the actual law is the integral of
k log(k/a0)-k+a0. The logarithm's martingale term is integrable: on a
fixed positive bounded range of k/a0, its square is bounded by a constant
times |k/a0-1|^2, so finite quadratic action pays the compensated integral.
The elementary inequality r log r-r+1<=(r-1)^2 gives the stated action
upper bound with coefficient one.

Uniform observation time retains time as a coordinate. The entropy
chain rule with that common time marginal followed by Tonelli yields
the weight T-max(tau,s), exactly as written. In particular contributions
before tau have weight T-tau, rather than T-s. Path-to-endpoint projection
and then phase-to-space projection are legitimate data-processing steps.

If the expected weighted action W is finite, then for every t<T,

    E integral_0^t q_s ds <=W/(T-t).

Thus cumulative action is finite almost surely on every strict
preterminal interval. Its integral path is continuous there. Stopping
at level m and splicing scalar increments therefore gives action at
most m and a law agreeing with the given law until that stop. The exit
time increases to T or beyond almost surely. The resulting occupation
TV error is bounded by the remaining observation length, which tends
to zero in expectation by bounded convergence.

The stopped law's expected weighted action is no larger than W: its
pre-stop path and action are the original ones and its post-stop action
vanishes. Every stopped comparison has the SAME scalar reference with
the same initial law. Lower semicontinuity of relative entropy against
that fixed reference therefore proves CWA1.2. A full terminal path
likelihood is neither constructed nor required.

The scalar phase density at positive times is bounded by SJO2's Fourier
calculation. The scalar spatial density has the analogous bound directly
from its characteristic exp[-c t^(1+sigma)|xi|^sigma]. Thus the binary
entropy inequality gives the stated Lebesgue UI modulus for both
phase-time and space-time occupation. The spatial conclusion does not
require projecting a Lebesgue UI estimate through an unbounded velocity
fiber; it follows from the already projected entropy bound and this
scalar spatial density bound.

## CWA-A2. Terminal shell weights

On a burst starting at a_j>=tau, the remaining-time weight is at most
T-a_j. Multiplication by its pathwise action bound A_j and summation
gives CWA2.1. The stable shell example uses a finite mark annulus of
radius delta_j, whose rate is O(delta_j^-sigma), active for
O(delta_j^sigma). Its bounded amplitude therefore gives bounded A_j.
The resulting summability of sum A_j(T-a_j) allows unweighted terminal
action to diverge. Nothing in this argument estimates a terminal marginal.

## CWA-A3. Canonical prefixes and the new L2 summation

The canonical-prefix premise is essential and explicit. Under the fixed
scalar reference, Z_j and Z_(j-1) agree before a_j, and Z_(j-1) stays
constant afterward. The last-burst density L_j satisfies, conditionally
on the retained past,

    E0[L_j|F_(a_j)]=1,
    E0[L_j^2|F_(a_j)]<=exp(A_j).

Consequently

    E0|Z_j-Z_(j-1)|^2
       =E0{Z_(j-1)^2 [E0(L_j^2|F_(a_j))-1]}
       <=exp(B_(j-1))[exp(A_j)-1].

The difference of these likelihood martingales is zero before a_j,
has bracket supported in burst j, and is constant afterward. Its bracket
mass is exactly its terminal L2 square. Applying SJO's product-rule
duality to this difference martingale therefore produces the same
short-horizon resolvent factor delta_j^((1+sigma)/2). The horizon bound
T-a_j<=L delta_j^sigma is sufficient: the test can be extended by zero
to the full comparison interval. All phase-density estimates still occur
under the scalar reference; an unproved bounded density for the incoming
perturbed prefix is not substituted.

This proves CWA3.2 with the displayed exp(B_(j-1)/2) cost. Absolute
summability gives an L2 limit. The scalar initial occupation density is
itself in L2 on [tau,T], since it has bounded density and finite mass,
so this is a limit of actual densities, not just signed differences.

For an existing full chronological cascade agreeing with prefix j before
a_(j+1), their occupation TV distance is at most 2(T-a_(j+1)). Thus
the L2 limit and the actual occupation are the same measure. This uses
exact path agreement of the specified construction and does not appeal
to uniqueness of an arbitrary Borel martingale problem. Existence at
the accumulation time is correctly left as a separate actual-law
premise.

The geometric example is arithmetically correct: A_j<=A_* gives the
series factor exp(j A_*/2)q^[j(1+sigma)/2], which is summable under
the displayed strict inequality. No control-independent finite total
action is inferred from it.

## CWA-A4. Scope and remaining action debt

For a generic row differing from the scalar baseline on every small
mark, q_s can equal infinity at every time. The remaining-time weight
does not regularize such instantaneous divergence. CWA therefore proves
a useful occupation criterion for actual controlled cascades but does
not supply that criterion for the unrestricted sharp family.

The prefix theorem likewise retains its exponential previous-action
factor and its exact canonical construction. The audit found no missing
factor, denominator change, or implicit scalar-history replacement in
the stated proofs, and no conclusion beyond their explicit hypotheses.
