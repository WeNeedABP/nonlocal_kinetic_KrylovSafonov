# Independent audit of full Campbell diagonal response

Date: 2026-10-29. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in CDR's original-law source theorem.**

Frozen source:
`binary_campbell_full_diagonal_response.md`,
`94b0d36f480c71506206e5d534f35a74001ec35c`.
The DJC/EBD/SFC interfaces were previously read and reconstructed;
CDR and the exact FSR first-source proof were read completely here.

## 1. Correct cohort law and uniform conditional input

Disintegration is with respect to the recorded stopping-time birth
measure, not a future survival event. Optional sampling first gives
the post-birth martingale identities with the original past retained;
a countable test family and disintegration give them for almost every
birth time. The posterior is explicitly that of the LIVE field under
this conditional prior, with the birth clock observed. It is not the
original unconditioned posterior.

The DJC posterior score/risk estimate is prior-free. Its sharp-modulus
comparison estimator therefore supplies the same h-power without
assuming a conditional near-bit deficit at each birth. EBD's all-p
bracket bound is uniform over remaining horizons bounded by T.
The exponential estimate consequently survives the birth
disintegration with one fixed constant.

Independent copy marks at each later physical jump preserve the
original law. The birth jump itself is retained as the receiving
initial boundary and is excluded from the subsequent transform
by the predictable indicator S_j<t. Later occurrences of the
recorded channel are all still present.

## 2. Finite-measure entropy and exact martingale pairing

Each original path contributes to at most n recorded futures.
Thus the aggregate terminal clipped deficit is O(n alpha) and
the aggregate squared overshoot is O(n alpha^2). No pointwise
conditional bound is deduced from these aggregate statements.

Normalize the cohort measure of mass m only inside the entropy
calculation. For d=integral chi, its tilted probability has entropy
at most log(m/d). The conditional exponential bound then gives
d log(Cm/d)/(c sqrt(alpha)). Since d<=m<=n and d<=C n alpha,
this is bounded by C_n sqrt(alpha)log(e/alpha), with zero cases
handled separately. The overshoot pairing costs C_n sqrt(alpha).

The product with the original unclipped martingale has zero initial
term after conditioning at the birth. The signed transform makes
its jump covariation nonnegative and equal to the FULL absolute
field/readout cross integral. Its continuous covariation is zero.
Original square integrability and the finite bracket pay the
product identity; clipping only reduces the field increment.
This proves the all-mark, full-terminal source diagonal estimate.

## 3. BV source, endpoints and the surviving current

Post-birth clipping variation is counted at most n times. It
therefore costs O(n alpha), in the original predictable-BV sense.
For fixed alpha, DJC's covariance and posterior-energy bounds
are integrable all the way to h=0, uniformly over the conditional
priors. Thus the diagonal identity has a paid terminal corner.

The capped receiver deficit at finitely many stopping times is
O(n alpha) by original optional sampling and maximal overshoot.
Conditional expectation contracts that error, allowing the initial
live squared posterior to be replaced by the tag posterior.
The terminal replacement has the same aggregate control.
The residual identity is exactly initial tag variance plus
O_n(sqrt(alpha)log(e/alpha)); it does not identify the coefficient
covariance with the already paid increment cross term.

For FSR's first fresh receiver, the recorded intensity lies in
[q p_*,q], both normalized tag masses are bounded below, and
the conditional phase moments are uniform. The copied horizon
stays in [T/2,T]. Choosing a compact phase ball with positive
mass for each tag and using the positive stable copy density
on compact differences gives the asserted uniform birth
ambiguity lower bound. Integrating its positive birth rate
therefore leaves an order-one ORIGINAL fresh-cohort coefficient
current after all live and clipping contributions have vanished.

FSR's earlier triangle/log-strip lower budgets retain priority.
CDR pays a previously separate complete source-diagonal live
response; it supplies no positive-age upper bound for the
coefficient current and no transfer to a comparison law.
