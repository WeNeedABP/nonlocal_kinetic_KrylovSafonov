# Independent audit: global own-height tail selector

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: GOT34, `notes/mollification_global_own_height_tail_selector.md`, exact Git blob **083ad87e3b54e5e919023d5fbe7c5ce364a01a7a**.
Verdict: **NO_GAP_FOUND in the stated finite-stage feedback construction and aggregate deterministic-time native scope.** The remaining scalar dual sign is unresolved.

I read the complete candidate. I had also read the complete PTS construction, ODP and its audit, ZDH and its audit, and the QFF/TQB/TNF/SWQ inputs during this window. I authored SWQ and the earlier NTR source reduction; this audit independently checks the new global constraint, penalty map and actual-law construction and does not count as an independent review of those older authored dependencies.

## 1. Constraint and dual

The source posterior is that of the actual live pair. Thus summing the additional own-field drift `(1-2i)L_u W_j` against that pair gives exactly G4, with its factor one half and signed source measure `s M=M_0-M_1`. This is a linear constraint on the common state-dependent control at a fixed physical time; it does not expose the individual path label to the acceptance rule.

For a nonzero `a_s`, the interval margin permits the strictly feasible control `-(lambda/2) sign(a_s)`. The support function of the interval has the displayed positive and negative parts, and the one-sided constraint yields a nonnegative multiplier. Its growth is coercive when `a_s` is nonzero in the finite weighted source-mark space. The minimizer's tie-set or right-derivative condition supplies the missing feasible control. If `a_s=0` the constraint is vacuous. This checks G6--7 including the stated degenerate case.

The multiplier is one scalar at each physical time, not an arbitrary source-state function. Conversely, it need not remain bounded as the finite parameters are removed. Both distinctions are essential.

## 2. Penalty and continuity

Differentiating G8 gives the control numerator `c-tau s a` divided by `2 eta r0`, with `tau=2 L_pen[A]_+`. The map `B_M(tau)` is decreasing because the pointwise product of `s a` and the clipped control decreases. Subtracting `2L_pen[B_M]_+` from the identity map is strictly increasing and gives a unique nonnegative root.

Zero control has value zero. Therefore the actual objective is nonnegative, its penalty is at most the declared uniform upper bound for the linear objective, and G11 follows. Comparison with an exactly feasible control gives G12, since its penalty vanishes and the quadratic regularization has the uniform finite integral `int min(|w|^2,1)nu(dw)`. The choice G13 then makes the excess aggregate drift at most `alpha eps_j^own` at each time without claiming convergence of controls or multipliers.

For G15, first subtract the signed measures `sM=M_0-M_1`, then integrate the remaining clipped-control difference against the other carrier. The PTS weighted posterior variation estimate controls that latter term. All denominators are positive on the finite annulus and all classical source quantities are bounded at the finite stage. The same argument controls the output-test contribution. The monotone scalar root comparison G16 is valid with constant one for the inverse monotone map, and yields the finite Lipschitz bound G17. Its constant is allowed to diverge with the regularizations; no uniform limiting contraction is claimed.

## 3. Realization on the actual live law

The constant lower-row baseline killed at the declared exit is a positive sub-Markov propagator. With the finite proposal rate bound, `N(M)+L0 M` is positive and has mass at most `L0` times the input mass: proposals staying in the box contribute positively and outgoing proposals are removed. Hence the damped renewal map preserves positivity and the unit mass bound. The finite Lipschitz estimate gives a contraction on sufficiently short intervals, followed by iteration.

Positive-time densities come from domination by the full constant baseline propagator; no original rough-row density estimate is used. Atomic initial data are compatible with the bounded measurable positive-time L1 formulation. Freezing the deterministic live marginal gives a Borel state-only row whose killed baseline/proposal construction has precisely this live marginal. The true crossing receiver is retained in that path construction.

## 4. Native budget and exits

The literal height slacks remain globally nonnegative, and their barrier bounds hold for every row in the same structural interval. Summing their stopped Dynkin identities against the actual live cohorts and using the global constraint therefore gives G19--21. The finite classical source box and subcritical receiving growth justify the stopped calculation and its tail limit without imposing the constraint on a differently localized cohort.

This proves an aggregate mean bound at deterministic times. It does not prove individual field subsolution inequalities, conditional future bounds, arbitrary additional stopping-time bounds, W square work, or inverse-power birth control. The candidate correctly avoids all of those transfers.

The same aggregate mean is sufficient for QFF's deterministic-time low-own-height core estimate. The deterministic pair barrier is unchanged. Upper-row exit tightness and the original anchors are also unchanged. The displayed clipped-W fidelity follows directly from the literal slack identity and `G_i>=-c0 alpha`; it is only an L1 classifier statement.

For the killed passive law, the removal source has total variation at most the actual exit probability, including any exit-time atom. The quadratic overlap has first variations in `[0,1]` and is globally one-Lipschitz in the sum total-variation norm. Integrating over the actual wedge gives G22 because `int_e^H(H/h)^delta dh<=H/(1-delta)`. The bounded-variation chain argument handles a removal atom without pretending it has an exact differential linearization.

## 5. Remaining obligation

The construction replaces the old pointwise two-sided parallel multiplier by a nonnegative global scalar multiplying `s delta^2 W`. This is a genuine strengthening of the available optimization class on a newly constructed actual law. It does not supply a sign for the reference current in that direction. None of NTR's former W square-work estimates, or other estimates specific to the old pointwise-drift law, can be imported to eliminate that direction without an additional proof.
