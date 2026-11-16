# Independent audit: the third outgoing-phase interaction

Date: 2026-11-16 UTC. Reviewer: /root.

Target: `../notes/fourier_third_interaction_joint_clock_packet_schur_bound.md`,
TCS26 v1, Git blob **094d76e2b37a50ce824fb5d25022ebdc122c27a1**.

Verdict: **NO_GAP_FOUND in the stated third-order, finite-family,
outgoing-phase Fourier-measure proper class.** This is a written independent
mathematical review, not formal verification. It neither supplies an all-order
majorant nor enlarges the coefficient class to arbitrary measurable rows.

## 1. Exact characteristic orientation and positive mass

I read the complete frozen note and reconstructed its characteristic
orientation directly. At physical time t-tau, multiplying an incoming
character by one cosine shifts the spatial frequency by plus or minus n_j
and the velocity frequency by plus or minus [zeta_j-(t-tau)n_j]. After
further free transport, the incoming frequency at backward age b is exactly

    b(n+S_j)+Z_j-t S_j.

Thus the mark symbol is evaluated before that mark's own shift. The final
free interval has endpoint tn+Z_3, as used in TCS15. No frequency/mark
matching was inserted. Each cosine supplies its actual factor 1/2 and two
signs; its full positive label budget is bounded by the stable symbol.

For a fixed incoming affine frequency, integration of the first jump-clock
density against its own survival factor is at most 1/b. Iterating this
bound gives TCS14 for the actual ordered ages. Finite union intensity makes
the coefficient expansion unambiguous for each finite family. The bound is
uniform in that intensity. A coefficient is the coefficient of epsilon^3,
not the third derivative; no factorial is missing from this convention.

The conversion from squared coefficient to positive mass is legitimate:
the initial characteristic is bounded by M, the positive total third-word
mass is bounded structurally, and hence |R_part|^2 is bounded by a structural
multiple of M^2 times that part's positive mass. Splitting the latter's
damping into localization and waiting-clock portions retains both uses.

## 2. Adaptive clock and packet bounds

The normalization R=|y|+|H|^(1/(1+sigma)) places the normalized constant
and slope in a compact set avoiding their simultaneous zero. The affine
integral on an interval is comparable to the sum of the constant and slope
contributions. This proves the lower bound by min(s,s^(1+sigma)), including
opposite constant/slope directions and their internal zero. The mark
quadratic bound loses at most (1+s)^2. Therefore TCS3 has an integrable
structural envelope. Adjacent dyadic radii give TCS4 without a hidden
dependence on the incoming frequency.

For TCS8--9, I checked the two distinct anti-concentration mechanisms:

- If |S|>=4N, conditioning on c,t leaves a uniformly distributed affine
  segment in a, with slope |n+S| comparable to |S|. The common small-ball
  scale is |S|L. The common-center error, including c in [0,2h], is at most
  C_h[|S|+(q+1)NL]. The ratio has logarithm bounded by C_h(1+log N+log(q+2)).
- If |S|<4N, either the a-segment has slope at least N/2, or the t-segment
  has slope |S| at least N/2. In the second case its length is 1/N. Both
  give a structural positive small-ball scale; a common upper variation
  C_h N(q+2) suffices.

These estimates are uniform over real n in the frequency annulus, over
the specified bounded time cells, and over the independent c-law. A far
common center gives only a bounded number of comparable annuli. Otherwise
the low band probabilities have a geometric square-root tail. The low
g-squared tail follows from the small-ball estimate with any fixed exponent
strictly below min(1,2 sigma); the upper tail has exponent 2(2-sigma)>0.
Both are summable. This justifies the sums outside the suprema.

## 3. The correlation that is retained

The important point in TCS12 is that the actual first adaptive-clock band
indicator I_ell remains inside the expectation. Only after the second
clock has been bounded on that band is its density normalized into an
independent law on [0,2h]. That law depends on ell but not on the a,t,n
variables or the second mark label. Dropping a+c<t is an explicitly
positive enlargement, and c remains bounded by 2h.

The third-label sum is bounded by its shell-budget decomposition, followed
by Cauchy--Schwarz:

    E[I_ell g] <= P(I_ell)^(1/2) (E[g^2])^(1/2).

The packet estimate for g is uniform in the second label's prefix. The
second-label beta budget can therefore be summed at the common radius
2^ell. The surviving fractional band probability is summed using TCS8.
The q-block weights have the stated summable logarithmic moment. This
proves the claimed (1+log N)^2 bound without discarding a correlation that
the estimate needs.

## 4. Long intervals, lattice sum, and time cells

One of the four actual free intervals has length at least t/4. On each
case, affine norm equivalence on that interval gives the claimed
localization with constants depending on h. In the middle cases, the
intercept is Z_j-tS_j. In the final case, it is tn+Z_3. These are different
intercepts, and the proof uses each in the correct place.

When a prefix |S_j|>=N/2, its one-dimensional projection along time gives
a decaying envelope whose total supremum over cells of length 1/N is
bounded. Consequently the weighted time integral is at most C_h/N times
the largest normalized cell integral of the remaining nonnegative weight.
In the final case the same statement uses |n|>=N. The spatial factor has
a uniformly bounded translated lattice sum. Taking the supremum in n of
the remaining cell average before this lattice sum is valid and is exactly
why the sum/sup order of TCS10 and TCS12 is sufficient.

When a prefix is smaller than N/2, its remaining spatial frequency is at
least N/2; the exponential absorbs the annular lattice cardinality and all
the polynomial factors asserted in the note. The finitely many low
frequencies relative to the fixed h are handled by the positive mass bound.

Thus the four cases cost, respectively, a structural multiple of

    M^2/N, M^2/N, M^2(1+log N)/N, M^2(1+log N)^2/N.

## 5. Scope retained

The result gives the claimed dyadic third-coefficient bound and hence
L2_t H_x^s for s<1/2 at this fixed order. The positive-domain enlargements
do not preserve an ordered-simplex volume factor. In particular the proof
does not supply 1/2!, a factorial at general order, a convergent amplitude
sum uniform in frequency, or an arbitrary-contrast theorem. TCS26 states
these remaining obligations accurately.

