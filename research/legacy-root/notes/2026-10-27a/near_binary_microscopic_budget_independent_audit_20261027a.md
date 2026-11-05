# Reconstruction of the sharp near-binary microscopic budget

Date: 2026-10-27. Reviewer: `/root/physical_winners`.

CANDIDATE_VERSION: `near_binary_uniform_microscopic_copy_budget_20261027a.md`,
Git blob `fb6d9edbeccc4dc30efbe578a274903e74ef5add`.
Companion directed balance:
`standard_unrevealed_future_copy_balance_20261027a.md`,
Git blob `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction with shared
context. The reviewer authored VPP/OVP, independently checked ISS, and discussed
the risk-classification mechanism with the author before this review. The
reviewer identified and requested the explicit residual-current scope correction
now present in NBM5. This is not a fresh-context or blind review.

SCOPE_CHECKED_AND_NOT_CHECKED: the frozen mixed-prior classification bound,
reciprocal-logarithm risk, single-prior dyadic current telescope, and the
conditional actual residual absolute-current conclusion for a law satisfying
ALL the stated sharp-modulus, near-binary, source and energy hypotheses.
No assertion that TVA's classical approximants inherit that sharp modulus
has been checked or inferred. No macroscopic reveal estimate or target
resolution is included.

VERDICT: NO_GAP_FOUND within that stated conditional scope.

## 1. The classifier uses the sharp coefficient correctly

If F<=epsilon at z and F>=1-epsilon at z', its exact modulus gives
`d_k(z,z')>=exp(-C_0)(1-2epsilon)^(1/alpha)`. For epsilon<=1/8,
`log(1-2epsilon)>=-4epsilon`, proving the stated separation. The snowflaked
spatial norm is a metric because its exponent is below one, so distance to
a level set satisfies the usual triangle inequality. The nearest-set
classifier is Borel and is correct whenever the hidden point lies in its
correct threshold set and the copied kinetic distance is less than one
third of the separation. The error outside the threshold set is at most
`D alpha/epsilon` by Markov's inequality. If one set is empty, using the
other constant label gives the same bound.

The comparison estimator inequality is a risk inequality, not a replacement
of the old posterior inside the current. The proof retains that distinction.
The copied kinetic kappa moment is finite for the chosen strict sub-sigma
power; its scaling gives precisely the exponential noise error used in NBM3.
Taking epsilon=alpha s/(16sigma) up to s=sigma/alpha makes that error decay
exponentially and the classification error at most C/s. No critical moment
or false independence of hidden coefficients and marks is used.

## 2. Far microscopic horizons are not discarded

At s_alpha=sigma/alpha, the classifier risk is O(alpha). Monotonicity retains
that bound thereafter. The independent Hölder estimator gives the decaying
bound `C exp(-2alpha s/sigma)`. Integrating their minimum from s_alpha to
infinity costs at most `C log(e/alpha)`: the constant plateau has height
O(alpha), its duration is O(alpha^(-1) log(e/alpha)), and the remaining
exponential tail has bounded integral. This correctly includes horizons
much smaller than exp(-C/alpha).

This step is also the exact place where the genuine fine-scale Hölder
hypothesis is used. A bound of the form `|F(z)-F(z')|<=d_k(z,z')^alpha+o(alpha)`
does not give this integrable tail by itself. The candidate's hypothesis is
stronger and is stated explicitly.

## 3. Reconstructing the dyadic logarithmic telescope

Set r(s)=Risk(exp(-s)); it is nonincreasing, and
`e(exp(-s))=r(s)-r(s+log2)`. Cancellation of the translated intervals gives

    int_a^b e(exp(-s))ds<=log2 r(a),

including intervals shorter than log2. On a block [a,2a] below s_alpha,
`int r<=a r(a)` and `int e<=log2 r(a)`. Hölder applied to
`r^(1-gamma)e^gamma`, followed by r(a)<=C/a, gives C a^(-gamma).
The sum over a=S,2S,... is a convergent geometric series. A truncated last
block has no larger cost.

Above s_alpha, the total e debit is O(alpha), while the risk integral is
O(log(e/alpha)). Hölder gives exactly
`C alpha^gamma log(e/alpha)^(1-gamma)`. This verifies NBM1.3 and its iterated
uniform-small-tail limit. The fixed-horizon uniform bound then follows by
adding a finite logarithmic interval. Compactness of the prior is needed
only for a separate infinite coarse-horizon extension, as stated.

## 4. Standard-copy signs and the actual residual conclusion

For the standard reflected copy, the Lévy measure is
`A int_0^h (D_(-r))_#nu dr`; its auxiliary derivative is S_h at slope -h.
Differentiating the transport of that measure adds a second positive
endpoint S_h and the negative vertical endpoint -A nu. Thus the physical
compatible derivative is `2S_h-A nu`. At a frozen physical time,
`partial_h E=-D_(S_h)`. The live-color balance consequently gives

    (partial_t-partial_h)E=T_(K-A nu)+paid live errors.

This agrees independently with spatial reflection of the usual free
kinetic stable kernel equation. The additive passive current is -A D_0,
so its subtraction is exact, with no change of normalization.

On a microscopic rectangle 0<h<H, the two physical-time edges have total
length H and bounded values; the fine/coarse horizon difference is the
posterior risk at H. The signed RESIDUAL-current integral is therefore
bounded in absolute value by `C[H+T Risk(H)+sqrt(H T alpha)+H alpha]`.
Use this estimate together with the positive-current bound and
`|a|=2a_+-a`, first with a positive lower horizon and then by monotone
convergence of the absolute integrals. This yields the claimed actual
microscopic absolute limit for the channels representing K-A nu.

The scope correction is material: this argument alone does not give the
same absolute limit for the full K-current, because the negative additive
baseline term would need its own payment. The revised NBM5 now explicitly
uses the residual channels and retains the original K in the live solution
energy. Those are the correct, distinct quantities.

## 5. Exact remaining interface

The conditional actual theorem requires one existing law whose current
color simultaneously has the sharp global modulus and the O(alpha) source,
energy and near-binary budgets. Uniform approximation of a viscosity profile
by smooth realizations is not, by itself, preservation of its Hölder
seminorm at arbitrarily small scales. A separate martingale realization or
modulus-preserving approximation argument is needed before invoking this
note for every sharp failure profile.

Even once that interface is supplied, the theorem gives tightness of the
microscopic residual currents and a uniform mixed trace; its macroscopic
reveal contribution can remain order one. The audit found no claim to the
contrary in the frozen candidate.
