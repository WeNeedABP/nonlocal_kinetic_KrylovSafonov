# CANDIDATE_VERSION

`research/2026-12-13-characterization/proof/overlap.tex`, 705 lines.
Recomputed Git blob `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` and SHA-256
`eb48bfbf1ebc78a008befe467ed94eaffb3d4ab9dd1fb7626cf21820014ee6b9`.
Line references below identify this version.

# REVIEW_MODE_AND_ACTUAL_PROVENANCE

Adversarial mathematical review by an AI subagent of the authoring session.
I read the full local TeX and audit packet, reconstructed the probability
and scaling arguments, and checked the relevant companion statement.
This is a written argument check without external refereeing or formal
verification. I used no network sources, numerical certificates or
delegated reviews.

# SCOPE_CHECKED_AND_NOT_CHECKED

I checked both directions of Theorem 1, including the constants' dependence,
ordered limits, approximating rule classes, localization, modulus and
endpoint, and the consequences for arbitrary prescribed spatial starts.
I checked the last section's use of the companion openness theorem under
its stated hypotheses. I did not reprove the companion theorem, check the
PDF rendering, decide the geometry of the bad orders, or attempt a weaker
interpretation of classical solution than §1 specifies.

# VERDICT

NO_GAP_FOUND

# ISSUES

Two clarifications would help readers. Neither changes the estimates.

* Lines 124–125 use a common absolute clock. The second law at time
  $t\ge a$ has run for $t-a$. Explicit wording would prevent interpreting
  $t$ as elapsed time for each run, which would undermine the contraction
  argument with time-dependent rules.
* Lines 198–212 and 291–293 allow a brief localization sentence. After
  undoing the shear the ordinary time derivative can grow with velocity.
  Stop at the first phase exit from a ball of radius $N$, use the local
  jump formula, and send $N\to\infty$. Boundedness of the value, transport
  derivative and paired generator gives dominated convergence, since phase
  paths are bounded on each finite horizon. This also applies to the square
  of the backward solution. No first moment of the full velocity is needed.

# MOST_FRAGILE_STEP_RECONSTRUCTED

Consider failure at the Euclidean exponent $\gamma/p$, with
$0<\gamma<\min(1,\sigma)/4$. The time cap stays strictly inside the
classical strip. The quasi-distance bounds the Euclidean violation from
below in the weighted quotient since $d_\sigma\le C|z-z'|^{1/p}$ on
nearby core points and the weights there are positive uniformly. For
a pair approaching the supremum, $2L_j^\gamma\ge(1-o(1))S_j$, so
$L_j\to\infty$. The reverse frame rescales the centered spatial
increment by $-r_j^p$. In particular the transformed second start
satisfies $|y_j-a_jw_j/2|\le1$. On the enlarged strip the lesser weight
is at least $b_j/(2C_0)$, giving the growth factor
$(1+o(1))(2C_0)^\gamma$. A fixed loss independent of $\gamma$ here
would break the proof. Both the cutoff error and the cost of removing
the auxiliary exit are bounded, up to constants, by
$L_j^{\gamma-\sigma}/S_j=o(1)$, since $r_j\le L_j^{-1}$.
The martingale tail estimate on the bounded horizon supplies the
$2\gamma_0$ moment of the distance under every coupling through
the two marginals. This yields the expected excess $C\gamma+o(1)$
without requiring the two stopped paths to have a common filtration.

On $[2,3]$ mark a background jump $w$ at pre-velocity $v$ with the
probability of lines 604–605. It is bounded by one even for large jumps.
Changing variables to $u=v+w$ cancels the singular density exactly.
The rate is at most $\lambda |B_1|$, so there are finitely many flags
almost surely despite infinite background activity. The no-prior-flag
indicator, continuous position, and pre-velocity are predictable. The
compensation identity gives the successful stop measure before any
conditioning on its time. For either start at each early time, the event
of a bounded phase state and no earlier flag has probability at least
$3/4-1/4=1/2$. Thus the two successful time and post-velocity
marginals, restricted to bounded positions, dominate the same measure
of mass $m_0=\lambda h_0 |B_1|/[2(1+H)^{d+\sigma}]>0$.
Sampling positions from their respective conditional laws couples
this mass. The unmatched signed integral is at most
$1-m_0+C\gamma+o(1)$, whereas the total is $1+o(1)$.
Division by fixed $m_0$ yields a deterministic simultaneous pair with
a common velocity and gap at least $1-C'\gamma-o(1)$.

No lower bound on the separation $D$ is needed. For fixed prescribed
$b,T>0$, $r=(D/b)^{1/p}$ lies in $(0,(2H/b)^{1/p}]$ once the
gap is positive. The first three time units determine $H$ independently
of the rule and horizon, so the final horizon can be set in advance.
Under the boosted rotation in lines 654–656 the factor $r^\sigma$
in time cancels $r^{-\sigma}$ in the mark measure, and the new annulus
has radii divided by $r$. There is no uniform cutoff requirement.
The two new launches are deterministic for each $j$. Coupling their
terminal laws needs only the common mass guaranteed by the infimum,
since the expectation bounds are marginal. This gives
$P_{b,T}\le C_{b,T}\gamma$ upon taking $j\to\infty$ first.
Larger $\gamma$ in the stated range are covered by $P_{b,T}\le1$.
For $(b,T)=(1,2)$ this gives $\beta_*\ge cP$, with the factor
$1/p$ absorbed. Badness permits $\gamma\downarrow0$ at every
fixed $b,T$.

# SOURCE_AND_HYPOTHESIS_CHECKS

* The marked target text agrees byte for byte with the marked text
  in the local checkpoint. I used the packet's problem statement.
  I did not authenticate the separate launch file. The sender multiplier
  is the original kernel multiplied by $|w|^{d+\sigma}$, with evenness
  at the sender only. No receiver symmetry is required. The compact
  extensions use precisely the local regularity in §1. Clipping at the
  essential bound changes the tail equation only on a null set by Fubini.
  The paired extremal endpoints are continuous, so the projected
  residual holds everywhere on each closed interior region. Choosing
  the interpolated endpoint rule yields one Borel even annular rule
  on that region for both starts.
* For annular rules, compensation cancels each truncated odd drift.
  Large marks cost $Ch r^{-\sigma}$ in probability and the small
  martingale has second moment at most $Ch r^{2-\sigma}$. Smooth
  and fractional dyadic approximations in the original occupation
  measure control the first discrepant decision even on singular state
  laws. Mirror faces in mark space are null. A Bernoulli field shared
  by both starts gives the required averaged marginals up to a time
  slice collision of probability $O(\rho^2 T\Delta)$ per run. A
  single signed test selects one deterministic field. This proves
  equality of extrema without requiring variation approximation of
  each fractional law by a single binary rule. If $\lambda=\Lambda$
  the excess is empty. Rotations and scalings are used on the annular
  class before transferring infima back to dyadic rules.
* In the shear, spatial translations preserve the norms through any
  derivative order. The paired stable generator loses two derivatives
  and the smooth finite excess is bounded in each order. The simplex
  bound permits solution and differentiation using two extra orders.
  Reflected time and space give the required source sign. Smooth
  tests recover variation by regularity of finite Borel measures.
* Occupation variation includes the unmatched initial mass $a$.
  The lower comparison gives $M(b)\le2\omega(\sqrt3 b)$. For the
  upper comparison, the smooth boundary test controls the sum of
  discarded masses, including the initial discard, by discrete
  Gronwall. The error term is bounded by a constant times
  $a+\sum_i\Delta_i D(t_i)+D(1)$. Common-clock Markov contraction
  controls the last term by the average and gives convergence of the
  left sums. Applying the local estimate at $b/K$ and subdividing
  the convex core proves the same-argument comparison for the full
  stated range. The small-time position tail yields
  $M(b)\ge c b^{\sigma/p}$. Division by negative $\log b$ gives
  the claimed liminf and the endpoint requires bounded normalized
  modulus exactly as stated.
* Goodness gives uniform terminal overlap from a small neighborhood
  for every end time in $[3/2,2]$. The two prescribed background
  jumps from $e_1$ give displacement $-e_1$ and zero final velocity.
  Conditioning on large drivers preserves the small martingale bound,
  by independence and conditional evenness. Independent time-one states
  therefore give terminal overlap at least $m^2/2$, and integrating
  yields $A\ge m^2/4$.
* The square identity bounds the integrated velocity energy by terminal
  testing error. Averaging over $B_H$ costs $CH^\sigma$ on bounded
  velocities and the remaining tail costs $CH^{-\sigma}$.
  Since the two averaged squares sum to at least $1/2$, optimizing
  bounds the observed overlap by $C\sqrt{b_0}$ per rule and yields
  $P\ge cA^2$. A fixed interval of positive length only changes the
  constants. With $P_{b,T}=0$, translations and rotations give the
  claimed arbitrary starts. At $T=1$, terminal variation tending
  to two forces integrated variation tending to two, so $M(b)=2$.
* The local companion source `thresholds.tex` hashes to Git blob
  `50b7746bb5cd83f07008a261c2822928fb35a93c`. Its Theorem 1 states
  relative openness for the same normalized ratio, order and core.
  Annular classes are nested in the upper bound. Openness puts a
  finite infimum of the failure ratios in the failure set. No order
  interval conclusion follows from this argument alone.
