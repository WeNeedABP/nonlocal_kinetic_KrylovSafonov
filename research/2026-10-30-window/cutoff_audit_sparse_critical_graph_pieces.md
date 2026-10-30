# Independent audit of sparse critical partial-graph exclusion

Date: 2026-10-30. Auditor: /root/fixed_cutoff.

Reviewed source:
`root_sparse_critical_graph_piece_exclusion.md`, frozen git blob
`ddea55e741093ff1d6380a98b889c14df1f03415`.

**Verdict: NO_GAP_FOUND in SPG1--6 and the stated scope distinction.**
The argument supplies a genuinely weaker partial-graph premise than a
global critical Holder bound. It does not establish that the arbitrary
PSH graph admits such pieces.

For this review the complete OGE and LCG proofs were also read, including
the original-law factorial-count estimate and the conditional-terminal-
event refinement. The specific claims of NHC/NDO concerning their own
sparse scales are not inputs to SPG1--6 and are not independently
proved by this audit.

## 1. The local range is a measurable adapted object

For fixed radius h_n R_n and compact E, the correspondence

    z -> E intersect closed_ball(z,h_n R_n)

has closed graph and compact values, with emptiness a Borel condition.
The maximum of continuous bounded g over a nonempty fibre is upper
semicontinuous in the usual extended-value formulation; the minimum is
lower semicontinuous. Thus their finite values on nonempty fibres and
the resulting tie-broken sign are Borel in z. Substitution of the
retained x_c gives an F_(t-h_n)-measurable sign.

The local range has width at most R_n/8. Its midpoint is within R_n/16
of every g-value in the fibre. One of the two scalar velocities
e.V_(t-h_n)+/-R_n has distance at least R_n from that midpoint, giving
exactly the 15R_n/16 margin. No extension of g beyond E enters this
calculation.

## 2. Original-law one-jump probability

The desired-count lower bound is c_0 h_n R_n^(-sigma), from the pointwise
stable lower bound on the prescribed past-selected mark ball. The
large-count factorial bound is quadratic in q_n, not linear. The small
compensated-martingale bad event is at most
C q_n eta^(2-sigma)/delta^2. Choosing eta first and q_0 last therefore
leaves the positive lower bound c_0 q_n/2. The direction can depend on
the retained past because both possible balls have the same lower
bound and the choice is made before the annulus begins.

All drift corrections concern bounded symmetric annuli and vanish by
evenness. No full large-jump moment or a noise-free conditional law is
assumed.

## 3. The terminal inclusion uses only the partial graph

On a successful annulus followed by the stated future-good event, the
position lies within 4delta h_nR_n of the selected displacement
epsilon_n h_nR_n e/2. Hence its distance from x_c is strictly less than
h_nR_n. If X_t belongs to E, it is inside the selected compact fibre;
if that fibre was empty, X_t in E is impossible. In the nonempty case,
the velocity error 3delta R_n is smaller than the 15R_n/16 separation
from every value of g on that fibre.

Thus G intersect A_n is indeed contained in B_n. The conditional
remaining-interval maximal bound is at most
C delta^(-sigma)h_(n+1)R_n^(-sigma), which is uniformly at most 1/2
after the structural q_0 choice. No modulus outside E is paid.

## 4. Infinitely many trials versus the terminal martingale

The annulus endpoint is the next annulus starting time, so ordinary
iterated conditioning gives the displayed product bound for a finite
string of failed trials. Divergence of sum q_n forces infinitely many
successes almost surely, without independence.

Since A_n is measurable at its endpoint, the inclusion G intersect A_n
subset B_n implies

    P(G | F_(t-h_(n+1))) <= 1/2 on A_n.

The terminal graph event is F_(t-)-measurable because the actual velocity
has no deterministic-time jump. The bounded terminal martingale
converges to 1_G. On G it must eventually exceed 3/4, which is
incompatible with infinitely many A_n. This use of conditional future
cost, rather than an unconditional sum of those costs, is valid.

## 5. Sparse scales, closure, and time slices

From Omega_E(r_j)<=H r_j^gamma and gamma=1/(1+sigma), set
R_j=A r_j^gamma and h_j=r_j/(4R_j). Then

    q_j=h_j R_j^(-sigma)=1/(4A^(1+sigma))

is a fixed positive constant. Taking A large pays both the oscillation
and the small-q requirements. A subsequence enforces the annulus ratio
without changing this constant. Thus the liminf criterion is exact.

On a bounded nonclosed E, that same sequence forces uniform continuity
and hence a unique continuous extension to the compact closure. Pairs
in the closure at distance at most r_j/2 are limits of pairs in E at
distance at most r_j, so the extension inherits the sparse estimate
with constant 2^gamma H. No global concave majorant is inserted.

The fixed-time result permits countably many pieces with their own
sequences and constants. When the original graph event is jointly
Borel, its occupation vanishes by applying the fixed-time conclusion
and then Fubini. No measurable selection of the covers over time is
required for this implication.

The precise remaining obligation is a countable sparse-critical cover
of a positive part of the actual PSH graph, or a separate source/trace
argument. The theorem supplies no such cover from ordinary Lusin
continuity or the known normal-current identities alone.
