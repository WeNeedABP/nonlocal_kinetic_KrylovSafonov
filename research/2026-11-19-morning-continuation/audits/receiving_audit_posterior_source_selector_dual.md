# Independent audit: posterior-current/source selector dual

Date: 2026-11-19 UTC. Reviewer: /root/receiving.
Target: ../notes/alternative_posterior_source_selector_exact_dual.md
Frozen Git blob: 8599bc4a6f86d340695f19c5cda88bb15166295b.

Verdict: **NO_GAP_FOUND in the stated frozen-prior algebraic and
source-certificate scope.** This is not a feedback-law existence audit,
a native-history closure, or a target theorem.

## 1. Current and live-field separation

I read the complete frozen note and independently reconstructed PSD2--3.
At a current optimum u, the supporting Brier loss at sending (z,F) is
F^2-2F G(z)+H(z). Moving z while holding its sending F fixed gives
the stated vertical second-difference coefficient
c=delta^2H-2 fbar delta^2G. Pairing the even physical mark gives the
factor 1/2 in PSD3. Conditional expectation uses fbar=E[F|Z], so a
single state row does not receive the hidden label.

I also checked the full live-field first variation. Its jump action
is delta^2[F^2-2FG+H]/2, and its prescribed material tangent contributes
2(F-G)TF. The original equation determines TF with its original row;
changing the auxiliary row cannot replace that original tangent.
The note correctly keeps the complete NBC live correction and does
not call the frozen-sending objective the entire native current.

The differentiation is an envelope-theorem calculation at the
posterior minimizer. The observer is fixed in this calculation;
observer time/age derivatives belong to the separate balance.

## 2. Exact dual, including a=0 and atoms in the ratio

Write a=delta^2U and q_*=m-r sign(a). Off {a=0}, every admissible row
is uniquely q=q_*+2r sign(a)theta, 0<=theta<=1. Direct substitution gives

    E(q)=r int |a|theta,
    J(q)-J(q_*)=r int sign(a)c theta.

On {a=0}, the source is zero and the maximizing row is m+r sign(c).
Its gain over q_*=m is (r/2)int|c|, exactly the separate term in PSD7.

For a multiplier gamma>=0, subtracting gamma times source cost
leaves the pointwise positive part
r[sign(a)c-gamma|a|]_+. This gives the stated upper dual inequality.

For its reverse, the measure r|a|dmu dnu is finite under the explicit
integrability premise. The positive benefit/cost ratio has decreasing
finite-measure tails. If the useful total cost exceeds delta>0, a
finite positive threshold and a constant fractional purchase on its
tie level spend exactly delta. If useful total cost is <=delta, the
zero multiplier buys all useful channels. This includes an atom of
the ratio distribution without requiring atomlessness of phase or
mark space. At delta=0, E=0 forces theta=0 almost everywhere off
{a=0}; the limiting infinite multiplier in the dual is legitimate.

For a<0 the sign in PSD8 still has the correct direction: a useful
negative c chooses the lower row precisely when -c/|a|>gamma.
At c=gamma a, the note's stated tie mixture means the corresponding
mixture between q_* and q_*+2r sign(a), as in its threshold proof.
No independently optimized hidden-tag rows are introduced.

I checked the weak-star alternative as well: weighting the product
measure by |a|+|c|+min(1,|w|^2) makes it finite, and both displayed
linear functionals are weak-star continuous after dividing by that
weight. This establishes attainment, not dynamic implementability.

## 3. Source reserve and statewise formulation

PSD10--11 are the exact identity

    L_q U=L_(q_*)U+(1/2)int(q-q_*)delta^2U nu.

Thus a nonnegative allowed debit eta c_U A_U+s_0 consumes precisely
that fraction of the declared U-curvature reserve. The original
contact curvature, material source, true exits, and other faces
remain. The note does not transfer a budget from an old law.

The statewise threshold can be chosen Borel by rational-level tail
tests and the measurable tie fraction. The per-state statement uses
the corresponding per-state finite integrals (or an explicitly
retained annular version); the integrated hypothesis alone only
supplies these almost everywhere under its frozen sending measure.
This is consistent with the note's requirement that an application
establish the actual full-tail pointwise/source passage.

The feedback issue and the auxiliary-age issue are both retained.
A frozen posterior calculation alone does not construct a law whose
own posterior has the selected feedback, and one physical row cannot
be chosen independently for every auxiliary age on one rectangle.

## 4. Further algebra and provenance scope

Independently, the midpoint source debit is
(r/2)int|a|. For the constant row, translation invariance and the
nonlocal carré-du-champ identity give
J(m)=m int P(y)|u(y+(0,w))-u(y)|^2 dy nu(dw)>=0,
with the coefficient and symmetrization in PSD13 correct.

If a=epsilon c, all useful channels have benefit/cost ratio
1/epsilon. Until they are exhausted, the value is exactly
J(q_*)+delta/epsilon. This verifies PSD14 and also shows why
source/current linearity alone supplies no free positivity.

The descriptions of FSC28, NGC31, OBC28 and LPC28 in Section 4 are
explicitly inherited context; this review does not replace their
separate source/audit records. None of those descriptions is needed
for the new exact dual proved in Sections 1--3 or the algebra just
checked. The note preserves their different risks and positive
source-deficit versus native-limit scopes.

## 5. Remaining obligation

The unproved step is a quantitative lower bound for this exact dual
on the actual native history, with the original live-field tangent,
one common age-integrated physical row, and all source and boundary
faces. The dual neither establishes that bound nor refutes its
possibility. No mathematical revision is requested.
