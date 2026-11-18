# Independent review of FRP30 v1

Reviewer: /root/forecast_energy. Date: 2026-11-18.
Reviewed source: FRP30 v1, blob 66a4d36a3b2ae42ad1cff56ea54476808096fe90, notes/communication_frozen_true_receivers_raw_power_auxiliary_currents.md.
Verdict: **NO_GAP_FOUND in its declared unweighted auxiliary scope.**

## Checks reconstructed from the source

The improved gate bound uses a union bound on the five nonnegative clock components. The positive height record has its actual hitting tail \(C\alpha/u\); it is not estimated through its larger logarithmic first moment. The other four components have first moments \(O(\alpha)\). Integrating this tail only up to \(2\kappa\) gives the stated truncated first moment.

The true receiving mass bound retains the overshoot. In particular,
\(\Delta J^+\tau(H')\le H_S^+\) because a positive record increment has \(H'>0\) and then \(\tau(H')\le1\). Optional stopping of the actual folded semimartingale bounds \(EH_S^+\) by \(C\alpha\). Negative record increments are paid by the fixed raw moments. The optional work increment is paid by the full receiving inequality
\(\tau(H')B_r(H,H')\le C B_{r+m}(H,H')\).
Thus the weighted receiving gate mass is \(O(\alpha/\kappa+p_{\rm bad})\), without replacing \(C'\) by a cap and without a square-root loss.

The auxiliary continuation keeps the exact original receiving phase, height, clock, bit, and source component. Free flight after death has constant forecast intercept for a fixed horizon. The height and clock are frozen, and the physical jump row is exactly zero afterward. Thus the auxiliary current has no removal and no artificial dead-record stable generator. Its live row needs only the upper bound for the FNH estimate.

The full frozen population's added mass is bounded by the sum of its live truncated-clock mass and its actual receiving mass. This is a single collected measure. No sum of fractional powers of individual death masses is used.

The six-risk noise-weight lemma is valid. For each positive monomial with weights \(a,p,p\), conditional Jensen and Hölder apply to the corresponding linear aggregate, even when the three aggregates overlap. Since \(p\le1/3\), all three weights are at least \(p\), so the \(1/p\) noise moment dominates the other required moments. The gradients of the three gap-containing risks are indeed coordinatewise bounded by finite sums of these monomial gradients. The strict Student moment assumption gives the stated normalized-seed moment; a compound-Poisson large-jump/bounded-small-jump split also covers a noninteger moment order.

At every held output, each of the six actual first variations gives a nonnegative coefficient multiplying the same convex height power. Continuous clock immigration and actual receiving clock births have nonnegative coefficients. The full FNH receiving reserve is therefore nonnegative. Frozen records contribute no such current. Euler homogeneity bounds the live coefficient mass by the full risk, uniformly under the common four-coordinate positive mixing.

The unweighted current integration is legal: at each fixed physical time, all four frozen/live priors are independent of observation age. Their common-channel good-production integral is bounded by their small endpoint entropy. The growing-amplitude inverse clock, seed transport, and actual height source have the separately displayed integrable bounds. The common positive mixing preserves the exact chain and all positive coefficients; Fatou applies to the nonnegative native currents.

## Scope retained

The source does not apply lower ellipticity or DFG to records whose physical row is zero. It also does not transfer its growing-amplitude observation estimate to DFG's fixed small covariance, and does not multiply an unweighted small budget by a singular age weight without further payment.

These are material limits. For proportional colored priors the full frozen physical-minus-copy current can vanish while a particular FNH reserve and inverse term each have a nonzero \(1/r\) contribution. Consequently the missing signed comparison cannot be inferred from an upper bound on those separate positive reserves alone.

The note supplies a valid global auxiliary receiving construction. The exact weighted full-current transfer is still open.
