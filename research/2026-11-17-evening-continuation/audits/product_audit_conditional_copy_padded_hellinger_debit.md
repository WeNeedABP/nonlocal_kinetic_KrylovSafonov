# Independent audit of CPH28 v1

Date: 2026-11-17 UTC. Auditor: `/root/product_current`.

**Verdict: NO_GAP_FOUND in the stated receiving lemma and weighted conditional interface.**
The source is
`notes/receiving_conditional_copy_padded_hellinger_debit.md`, CPH28 v1,
Git blob `203550292c339b52f4060eec2822bbe13cd2c620`.
The exact target remains unresolved: the intermediate covariance-age debit in
CPH11 is an explicit unpaid premise, not an estimate furnished by this lemma.

## Scope reconstructed independently

The two original conditional laws are probability laws at birth and finite
alive sublaws later. The symmetric mixture has the **fixed** denominator
`1+2 epsilon`. Conditional on its new immutable group bit, every copy is drawn
independently from that same mixture path law and retains the original path's
actual row, initial original color, stop, and receiving phase. Consequently
the joint alive sublaw is exactly `pi_i Q_i^(tensor k)`. No conditional
normalization by a time-dependent survival mass has entered the calculation.
The original bit and the new group bit are different objects, and the source
pays this difference at the fine face. This is essential to the conclusion.

The mixture formula implies

    epsilon/(1+epsilon) <= q_1/q_0 <= (1+epsilon)/epsilon

for every positive Gaussian observation, including after common partial
deletions of the two original colors. The assertion is algebraic and needs
no regularity or lower local mass of the physical law.

## Receiving first variation and all normalization factors

For `b(a,b)=ab/(a+b)`, the two positive density derivatives are respectively
`u^2` and `(1-u)^2`, where `u=p_1/(p_0+p_1)`. At a color-zero removal,
`u^2 <= sqrt(p_1/p_0)`. Multiplication by the exact factor `pi_0` leaves
`sqrt(pi_0 pi_1)`. In every ordinary coordinate other than the receiving
coordinate, the resulting integral is

    integral q_0 sqrt(q_1/q_0) = integral sqrt(q_0 q_1).

In the receiving coordinate, the integral is against the actual receiving
measure convolved with the same Gaussian. The global ratio bound limits it
by `sqrt((1+epsilon)/epsilon)` times its physical-time mass. This verifies
CPH7, including its coefficient and the exponent `k-1` on the affinity.
The color-one calculation interchanges the two colors. Nonnegative selected
receiving submeasures retain the same bound, so the SGC small-mark selector
does not require an evenness claim about that selector or the receiver law.

## Literal atoms

The tensor telescoping formula CPH8 is correct: coordinates before the
selected index have post-atom laws, coordinates after it have pre-atom laws,
and the selected coordinate carries the actual removed submeasure. Thus it
partitions all jointly removed paths by their first removed coordinate,
without double counting simultaneous removals in several coordinates.

Deleting each coordinate along its own linear pre/post segment gives a
monotone path in the two **joint** observed color densities. Integrating the
Brier derivative along this path equals the entire pre/post Brier loss.
At every stage the active one-coordinate density remains the same fixed
symmetric mixture of a common interpolation of the original two colors.
The ratio bound therefore applies to its contemporaneous posterior.
Other-coordinate affinities are pre or post affinities; monotonicity of
both color submeasures gives `A_post <= A_pre`. Summing the `k` segments
proves CPH9 with the displayed pre-atom affinity. The proof is valid for
non-jump deterministic-time atoms. The source correctly invokes the
absolutely continuous Levy compensator only to exclude deterministic-time
nonzero physical jumps; it does not infer absence of continuous exit atoms.

## Clock, endpoints, and limits

The process has block-axis jumps. Applying the one-block SGC calculation
separately gives the sum `k Gamma`; no isotropic stable kernel in the full
product dimension is asserted. The integrating factor is exactly
`(T-s)^(-k Gamma)`: its derivative cancels the lower-order loss in CPH10.
The resulting direction and all three weights in CPH11 are correct.
Large killed marks already paid by the SGC sender cancellation are not
charged a second time.

For fixed compact positive initial color cores, common coarse Gaussian
lower and upper bounds on a fixed output ball give a lower Brier bound
of the form `c_1 c_0^k`; no bound uniform in `k` is claimed. The symmetric
mixture changes each finite density by `O(epsilon)` in L1. Since both Brier
derivatives lie in `[0,1]`, its one-copy fine risk changes by `O(epsilon)`.
The affinity bound follows from Cauchy--Schwarz applied to
`sqrt(q_0+q_1) sqrt(q_0 q_1/(q_0+q_1))`; the total mass is at most two.
Finally, `ab/(a+b) <= sqrt(ab)/2` and exact product factorization give
CPH14. Moving the original fixed positive `pi_i` between conditional and
unnormalized quantities costs only the declared fixed-prior constants.

The receiver estimate is uniform in receiver position, so expanding-box
overshoots introduce no hidden moment assumption. The source retains the
classical approximation and true box limits at fixed alpha, k, epsilon,
and positive observation floor before any coupled small-parameter limit.

## Practical limitation

The global ratio cap costs `epsilon^(-1/2)`, the coarse face deteriorates
exponentially in `k`, and the physical clock is `k Gamma`. The exact
intermediate-age integral in CPH11 has not been bounded by the available
total gray mass. Its fine-only affinity factor cannot be substituted at
earlier ages. CPH28 states all of these limitations explicitly and does not
claim a native Holder conclusion or an unchanged original posterior.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
