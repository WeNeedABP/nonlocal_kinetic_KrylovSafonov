# Root audit of the logarithmic-work covariance probe

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND in the stated algebraic diagnostic**.

Full source reviewed:
`../notes/lag_logarithmic_native_velocity_work_does_not_algebraically_pay_the_hidden_spatial_covariance.md`,
Git blob `34e855eac723ba6df237ae34a144e944cd19c09a` (NPC v1).

For the genuine normalized Bellman pair, `|I-pi_0|=P_I/S` is exact.
The covariance decomposition is linear, and its second part is at
most `(Lambda-lambda)E[H_I|Y]` by the bounded coefficient range.
This is only a markwise coefficient bound. The note does not claim
that an arbitrary observation curvature or infinite mark integral
can be multiplied into it without further payment.

The frozen two-fiber construction has `G=delta`, own-bit cost delta
and no velocity dependence in either P coordinate. Thus its centered
velocity curvatures and physical jump entropies vanish. At the two
spatial source points the state determines the immutable color, so
the parity-based acceptance rule is a single common coefficient.
Both signs of an accepted mark flip the parity, and a rejected mark
already has the correct parity. The post-impulse supports are therefore
disjoint. A strictly positive full velocity receiver makes both
pre-impulse observation densities positive on every compact interval,
giving a positive incoming Bayes risk.

The ground receiver factors alter positive masses without altering
these supports. The ungrounded impulse is Markov; the corresponding
grounded positive impulse retains its actual mass reaction as in PPH.
One must not normalize that reaction away. Small independent Gaussian
noise gives a vanishing outgoing error by dominated convergence at
cell boundaries, while the incoming risk stays positive. The full
receiver tails and the constant physical core remain present.
The stated signed covariance is exactly the affine slope of pi_0
times `(-1)^parity Var(I|F)`.

Crucially, the frozen fields are not a full kinetic Bellman pair.
Their uncontrolled spatial transport derivative is not a paid
Doob--Meyer loss. The example tests only the listed velocity-work
quantities and source error; it does not make every hypothesis of
the native NGE/BPE theorem hold. At that precise scope it rules out
the proposed pointwise small-work absorption. It does not rule out
a time-integrated native transport cancellation or prove a target
counterexample. Those limitations are explicit and necessary.
