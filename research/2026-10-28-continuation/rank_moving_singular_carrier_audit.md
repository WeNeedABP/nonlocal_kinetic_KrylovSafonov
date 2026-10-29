# Independent audit of moving singular quantile carriers

Date: 2026-10-28. Auditor: `/root/audit_new`.
Verdict: **NO_GAP_FOUND** for MSC's explicit deterministic construction
and its stated failure to provide a second bounded-speed current.

Audited source: `rank_moving_singular_quantile_carriers.md`, Git blob
`dccf3955bbedb73b43d735c099838c59bc4a0aff`. This is a full independent
read and reconstruction, not a formal verification.

* The total removed length is the stated convergent geometric series.
  At every stage it is less than one, which also verifies that each
  centered gap fits in its parent interval. The remaining nested
  intervals shrink to points and are pairwise separated at their first
  differing code, so every E point has a unique code. Symmetry and the
  identical future removals in each level-n interval give exactly
  `e 2^(-n)` Lebesgue mass in each code cylinder.
* Fixing one digit per block makes each nu_b singular and nonatomic.
  Agreement of the first n-1 fixed digits makes its masses agree on
  every such block cylinder, each of mass `2^(-m(n-1))`. This proves
  the uniform CDF-distance estimate, including points between allowed
  cylinders. The level-n time gap has exactly c times this size, so
  the Lipschitz estimate in time has no missing scale factor.
* Linear interpolation over complementary gaps preserves that Banach
  space Lipschitz bound. The uniform binary-cylinder mass estimate
  supplies joint continuity in the rank variable as well. Every
  interpolated measure remains a finite mixture of singular nonatomic
  measures. Averaging over E randomizes precisely the formerly fixed
  bits; hence the average is `e da`. This rules out a common rank-null
  carrier even after discarding a time-null exceptional set.
* `G=a+C` is a continuous strictly increasing map onto `[0,2]` and
  expands distances. Its inverse is 1-Lipschitz, so `G_# da` has a
  density bounded by one. Its Stieltjes derivative is `da+nu_t`, and
  pushing that derivative through G gives Lebesgue measure on `[0,2]`
  directly by testing intervals. Injectivity preserves mutual
  singularity. The two pushed measures therefore have complementary
  binary densities. Their weak time continuity follows from uniform
  time continuity of G and the identity that their sum is fixed.
* The reference current is exactly `G_#(G_t da)` and is bounded by
  `c^(-1)mu_1`. In any nontrivial gap, its continuous rank density is
  nonzero on a positive-measure set, so injectivity prevents its signed
  pushforward from vanishing. If the complementary color had an
  integrable-velocity path law, its current would be absolutely
  continuous with respect to mu_0. Their sum would have zero spatial
  derivative and compact spatial support, hence be zero. Mutual
  singularity would then force the nonzero reference current to be
  zero, a contradiction. This checks the key limitation rather than
  merely leaving it unverified.

The countertest disproves stationarity of the singular rank carrier
under the displayed quantile/flux hypotheses. It does not disprove the
two-L1-current criterion, and contains no actual stable production.

The auditor also read the complete neighboring
`rank_quantile_cantor_envelope.md`, Git blob
`7dea2b33eeafde8a940551bebf9db90346f0777a`. Its explicit formulas check: a
nonatomic Cantor quantile has no constant rank interval; the integrand
`(t-T(a))^2` is positive except at at most one rank; the one-dimensional
area formula gives L1 reference densities; and the displayed C2 path
has exactly the non-AC Cantor rank. Its observed occupation is a single
singular graph and is tangent to the reference envelope. Thus it does
not satisfy the second-occupation AC or actual source non-tangency
hypotheses. No claim about those additional hypotheses was used here.
