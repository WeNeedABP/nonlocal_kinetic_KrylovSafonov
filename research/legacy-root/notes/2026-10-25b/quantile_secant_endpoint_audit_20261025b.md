# Whole auxiliary review: critical quantile secant endpoint

Date: 2026-10-25. Reviewer: `/root`.
Candidate: quantile_secant_endpoint_20261025b.md.
Frozen Git blob: aa19a75029646be40116b89ea0546fcb8911b900.
Verdict: NO_GAP_FOUND in QSE1--5's stated auxiliary scope.

Provenance: root read the complete candidate and previously read the full SBN
source. The author had sent the geometric idea before this review; this is a
separate reconstruction, not a fresh-context blind audit or formal proof.
No target proof or signed transport bound is certified.

## Geometric endpoint

Tonelli converts each secant length into an integral over intermediate y.
The two allowed sets of mass labels are ordered intervals of lengths A_y,B_y;
any gap between them only decreases the reciprocal mass-label distance.
The exact rectangle integral is
(A+B)log(A+B)-Alog A-Blog B, bounded by (A+B)log2.
Each X(a) contributes for y in an interval of length 2h, giving the stated
2hMlog2 bound. Atoms and gaps cause no extra boundary measure because y is
integrated against Lebesgue measure. Equal-position pairs contribute zero.
Holder interpolation gives the claimed h^gamma M^(2-gamma) exponent with a
constant uniform through gamma=1. The gamma=0 endpoint is separately bounded
by the half-square mass, as the candidate specifies.

## Exact transport and boundary signs

For smooth positive spatial mass, the material pair derivative satisfies
D ell=-(v-w) and D(c-a)=c_c(w)-c_a(v). These yield exactly the displayed
logarithmic derivative of omega. On the diagonal omega=1/m; the outgoing
quantile velocity difference is m(v-w), giving -integral m E chi dx after
converting da=m dx. Differentiating the decreasing cutoff gives the positive
outer term. Expanding the combined secant braces with mbar=(c-a)/ell gives
QSE3.2 with the displayed plus and minus signs. Neither separate singular
piece is integrable merely because the combined expression is regular.
The outer estimate follows by bounding its derivative by C/h and applying
QSE1; it is only O(M) and provides no new single-scale coercivity.

## Collision estimate and scope

At equal bases, exchange of the two samples reverses the odd test and
cancels the averaged generator even when the kernel depends measurably on
source velocity. The positive spatially convolved intensity measure has the
specified relative derivative bound, so comparing bases distance ell apart
costs O(ell/delta_s) while preserving the stable integrated C2 test bound
Cr^(-1-sigma). Applying ell<=h and QSE1 gives exactly
Ch^2/(delta_s r^(1+sigma)). This is critical, not summable, when delta_s and h
are comparable to r^(1+sigma).

The smooth mass-conserving identity explicitly assumes finite first moment,
positive mass, and boundary-flux justification. No raw full-stable first
moment is assigned when sigma<=1. Extending the identity through killing,
vacuum or weak laws is an additional obligation. The endpoint alone does not
pay the signed interior secant, collision-scale sum, or fine/coarse difference.
