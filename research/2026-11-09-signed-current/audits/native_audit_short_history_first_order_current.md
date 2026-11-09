# Independent audit of the short-history first-order current

Date: 2026-11-09 UTC. Reviewer: /root/native_regularization.
Candidate: ../notes/short_history_two_face_first_order_current.md.
Exact blob: 0fa3f96ccfce87599af40b151f8a6d17b132f163.
Verdict: **NO GAP FOUND in the finite smooth diagnostic and its claimed scope.**

The complete candidate and its complete MHC source
(future_mark_history_risk_chronology.md,
3bfbcf49dcd1dbed4cb03c30656ff523669e5cc3) were read. I independently
recomputed the four-state rational certificate from its displayed initial
colored masses, physical rows and observation probabilities, rather than
relying only on the saved output. The residual results were exactly

    T=112/3125, G=3213/59375, J=217/11875,
    T-J=1043/59375.

For a finite positive mass vector m=(m0,m1), the risk perspective is
r(m)=m0 m1/(m0+m1), with derivative coefficients u squared and
(1-u) squared. If m^e is a mark-weighted incoming mass vector, the
no-event branch loses h times the sum of these vectors and the one-mark
branches add h r(m^e). Thus the incoming revelation rate is exactly

    sum_e [D r(m)[m^e]-r(m^e)].

The no-event contribution is included; it is not omitted as if the
source rate were independent of the tag posterior. Known additive marks
translate the observed endpoint without changing a revealed posterior.
The physical evolution and matching independent-copy change give -h T;
revealing the residual event at that endpoint removes h J. Hence
S=R-h(T+J)+O(h squared)=R-hG+O(h squared), with the stated signs.

In the displayed strict-positive four-state example all normalized
one-mark masses have positive denominators. Finite matrix exponentials
and event-series expansions therefore provide the stated locally
differentiable remainder. The same reasoning applies to the candidate's
finite smooth setting when its stipulated positive-denominator
neighborhood is retained. No smoothness statement across a degenerate
zero-intensity parameter boundary is needed for the countertest.

On t+tau=L and h=epsilon a(tau), differentiating this expansion yields
d_tau S=T-epsilon a'G-epsilon a d_tau G+O(epsilon squared).
At every fixed positive copy age its limit is T, not zero. The exact
positive rational example therefore rules out a generic assertion that
both moving faces contribute only an O(h/tau squared) risk error.

The result is correctly scoped. It does not use a genuine kinetic copy
from a zero-age atom, a full native source ledger, or FPR folded-row
structure. A separately paid first-order term could coexist with an
integrable second-order remainder. The candidate leaves that native
question open and does not convert the finite model into a target
counterexample.

