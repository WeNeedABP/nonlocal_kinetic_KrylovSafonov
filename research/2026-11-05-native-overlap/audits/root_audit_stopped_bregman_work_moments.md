# Independent audit of stopped native Bregman-work moments

Date: 2026-11-06. Auditor: `/root`.
Candidate: `../notes/receiving_geometry_stopped_bregman_work_moments.md`.
Frozen Git blob: `49f9c9b735d676b9c0a24615eddb249b09e2c288`.
Verdict: **NO_GAP_FOUND in the fixed-height, fixed-localization scope.**

The complete candidate was read and reconstructed against NSE and NBG
at their exact cited versions. This audit does not identify a rough
Hessian evaluated on a path or bound a spatial endpoint Jacobian.

The restart maximum increment is paid: NSE's uniform lower bound
for M, its upper increment from time zero, and the normalized
anchor upper bound for M(0) give `M(t')-M(t)<=C alpha` for all
times on the fixed strip. At an alive restart the normalized
height is bounded by L. The original conditional ledger therefore
has the same Bihari bound with a changed finite initial constant.
Its Taylor error is uniform over grid restart times at each fixed
field because every tail sum is bounded by the full error sum.
No Markov property is needed for the conditional remaining-work
bound; the future winner choices remain predictable.

The postflight height bound and one local competitor confine all
winners on a unit center neighborhood to a fixed velocity ball.
Thus the convex slice is uniformly Lipschitz there and
`R<=C|xi|` for small increments. Its global upper bound follows
directly from G<=M and the exact Bregman formula. Gaussian tail
bounds then control the maximum over even nonuniform deterministic
meshes using `sum h_j<=H`. In particular the small-increment
claim does not follow from a first moment alone.

For the ordered products, all factors through a given step are
measurable just after that step. Conditioning the strictly later
sum there pays it by K_L and gives the claimed recursion. Grouping
the p-th power by distinct indices gives exactly
`k! S(p,k) delta^(p-k)`. The maximum-increment estimate makes the
truncated and original sums coincide with probability tending
to one at fixed delta, so Portmanteau and then delta tending to
zero give the factorial moment bounds for every retained limit.
The stronger prelimit Lp passage is also justified: the sum of
the Lp norms of the rare large-increment tails tends to zero by
the explicit Gaussian estimate. Summing the limiting moments
proves the stated exponential-moment bound for q<1/K_L.

Finally split each squared increment into a part at most delta
times the increment and a Gaussian large-increment tail. Their
summed expectations tend to zero after the displayed iterated
limits. The realized-minus-compensator sum is consequently a
vanishing L2 martingale. The same holds for bounded predictable
continuous base tests. On the fixed compact, tight positive work
measures and a countable determining test family show that their
weak limits agree. Uniform higher moments retain the expectation
relation with NBG's deterministic work measure.

The common measure can still have time atoms, and it is not an
occupation measure multiplied by a rough Hessian. The fixed
height stop and its order remain part of the theorem.
