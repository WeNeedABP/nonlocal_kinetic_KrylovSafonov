# Independent audit of RDC36

21 November 2026 UTC. Reviewer: `/root`.

**Verdict: no gap found in the uniform finite-cap endpoint estimates,
the cap/log(cap) lower obstruction, or the declared off-cone activity
and relative bounds.** These concern the positive additive observer;
they are not density statements for an arbitrary physical row.

Exact complete source reviewed:
`../notes/current_large_cap_endpoint_ridge_and_offcone_copy_activity.md`,
Git blob `6eeabb1a2b18628e27982db2aab622396c3eac35`.
The reviewer also opened the primary Hou--Zhang arXiv:2410.18614v2
and checked assumption (1.4), Theorem 1.1 and its derivative estimates.
The theorem's coefficient is a function of the jump mark only. Every
use below has that scope; none applies it to an arbitrary physical row.

## Uniform profile

The small physical marks have uniformly bounded higher moments and a
uniform stable lower Fourier exponent on a fixed birth interval. All
Fourier derivatives are polynomially bounded: the first uses its sine
factor and the rest use the finite second and higher moments. This
indeed gives uniform Schwartz bounds for every fixed derivative of q_C.
The full stable profile is bounded below by a fixed multiple of
(1+|z|)^(-2(d+sigma)), so it dominates these Schwartz bounds.

The large-mark measures are finite and dominated by their full stable
counterpart. Their Poisson expansions thus give the source's domination
by p_infty convolved with that full compound-Poisson law. This last law
has the mark-only coefficient a(1+1_(|w|>1)), between a and 2a, so the
primary upper theorem applies exactly as stated. This validates R5;
positive convolution alone would not have justified it.

The fixed small-copy density is positive, and the added bounded-mark
law has uniformly bounded second moment. Its uniformly positive mass
on one fixed ball gives the compact lower bound R10. Positivity of the
fixed copy follows from its nondegenerate small Fourier core and finite
packets in two separated birth directions, as used for the earlier
positive CBF observer. The zero-large-mark Poisson term transfers the
bound to p_C.

## Endpoint ridge

One mark of size R with birth time within O(1/R) of the recent endpoint
leaves a bounded spatial displacement. Its density costs R^(-d-sigma)
and its birth interval costs R^(-1). The true cap admits this entire
packet whenever R is large and R<=C/2. Together with the compact core
this proves the lower density R^(-d-sigma-1); R5 gives the matching upper.

For B_C, a vertical mark returning R*theta to a bounded velocity ball
costs R^(-d-sigma) and lands on the uniform core lower bound. The paired
small-mark term and the negative large-mark sending term cost only
O(R^(-d-sigma-1)). Thus B_C is positive and has the claimed lower order.
The matching absolute upper follows from the elementary convolution of
an integrable (1+|v|)^(-d-sigma-1) envelope with the stable large-mark
tail. Consequently its ratio to p_C grows like R, while its logarithmic
information grows like log R. Taking R comparable to C verifies R13.

## Off-cone region

The profile's line-integral representation and its spatial marginal
give R16. In the large-mark part, the stable mark weight is bounded by
C R_z^(-d-sigma), and the spatial marginal contributes another such
factor because |x| is comparable to R_z. In the remaining part, the
phase radius stays comparable to R_z and the uniform convolution
inequality R17 applies. The factor s^(beta-d) in its second piece is
bounded precisely because beta=d+sigma>d. Small paired marks are paid
by R5 and local comparability of the profile.

For |v|<=|x|/2 and 1<<|x|<=c_0 C, the inverse of the two-birth phase
map gives two marks comparable to |x|. Both remain within their actual
birth-dependent caps, and their Jacobian is uniformly bounded away
from zero. Their density product is |x|^(-2(d+sigma)), matching the
profile on this region. Therefore the activity bound is genuinely
relative to p_C there, as claimed in R18.

All statements retain one fixed cap during the age differentiation.
The complete vertical boundary generator is used, not the different
phase age generator. The initial polynomial gain from LCD36 survives,
but the actual weighted mass on the endpoint ridge is not controlled
by this observer calculation. A physical occupation or receiving-current
payment remains necessary before using it in a closing argument.

Primary source: H. Hou and X. Zhang, *Heat kernel estimates for nonlocal
kinetic operators*, arXiv:2410.18614v2, 4 December 2024,
<https://arxiv.org/html/2410.18614v2>.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
