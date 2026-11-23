# Reconstructed scoped audit: long-horizon native height source

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.

Source re-read in full through GitHub during the execution outage:
`../notes/communication_long_horizon_decaying_native_height_source.md`,
**9932c3fe63b0a7c579891ec16332914faac15671**.

Verdict: **NO_GAP_FOUND** in its stated auxiliary source and direct-law
implementation scope. No communication or unrestricted Holder theorem
is asserted.

## Preservation status

The original pre-outage audit had local hash
**55bf666904c8f70cd5298785ed912a0645ae1b95** and reviewed source
**33ed9a2adbde6bad60d535d31fe2e0a6360b8164**. Its exact text was not
published before the environment became unavailable and is no longer
fully present in this agent's active context. This is a NEW, explicitly
reconstructed audit, not a claim to recover those missing bytes.

Before the outage I inspected the complete literal source diff from
33ed9a2a to 9932c3fe. It changes only provenance and the contribution
claim, not formulas or proofs. The source now credits the older MTP/GMT
decaying-source principle. This review rechecks the retained mathematics;
it does not claim independent discovery of that principle.

## 1. Radius, transport and full receiving curvature

The eighth-power radius is C1 in time/position and C2 in velocity.
The position exponent 8/(1+sigma)>2 for every admitted sigma.
The gauge comparison uses the weighted Young estimate
(t|v-v_i|)^(1/(1+sigma))<=C(t^(1/sigma)+|v-v_i|).

Differentiating rho^alpha along the actual kinetic transport gives the
two displayed terms in L4's proof. The time term is bounded by
C alpha(1+t)^(alpha/sigma-1). In the position term,
|X|^(8/(1+sigma)-1)|V|<=rho^(8-sigma); this gives the same bound.

For |w|<=c rho, the velocity Hessian is bounded by
C alpha rho^(alpha-2), so the entire small-mark integral has order
alpha rho^(alpha-sigma). On the complementary marks the scaling
w=rho z is exact. I independently reconstructed the logarithmic
estimate in L5. The possible cancellation receiver z near -u is
handled by the integrable function -log|u+z| on a bounded set away
from z=0, rather than by a false uniform pointwise logarithm bound.
The far logarithmic polynomial tail is integrable for alpha below
a fixed ceiling less than sigma. This proves the complete absolute
paired-curvature estimate, uniformly in the sender and the horizon.

## 2. Native heights and approximation order

The opposite-anchor barrier is the correct one in F_i. STE's global
coefficient 1+C_STE alpha gives complete nonnegativity. The sum of
the two heights is at least 1/alpha.

The same-time normalization is the eighth-power gauge of STF35's
antecedent STF, exact
**13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43**, re-read during this
reconstruction. Its unit anchor distance makes the opposite-anchor
radius at birth exactly 2^(1/8). L8 therefore gives a structural
UNSCALED birth bound. It is not an exact zero birth.

The complete receiving correction E_j is retained in both heights.
On a fixed chosen finite horizon, the approximation, exterior and
source errors can be sent to zero after alpha and that horizon
are fixed. The two literal corrections cancel the opposite-pair
approximation errors in L11; the nonnegative barriers can be dropped.
There is no new source evaluation on an unpaid auxiliary path.

## 3. Actual common law and the long-horizon budget

DCC's shared finite-annular selector applies because the global cap
active sets remain disjoint. The constant stable background retains
all receiving marks. Its pointwise two-cap source is the time-dependent
quantity C(1+t)^(alpha/sigma-1)+epsilon.

Stopped Dynkin and the bounded-cap conservative passage give L13.
The integral is exactly
(sigma/alpha)[(1+t)^(alpha/sigma)-1].
For alpha log(1+T_alpha) bounded, the elementary bound
(e^x-1)/x<=C on a bounded positive x interval gives its logarithmic
upper bound. Choosing epsilon after the requested finite T_alpha
makes epsilon T_alpha<=1. The same source is available on the pooled
base by PGC. No consistent law for all choices of horizon is assumed.

The source preserves the distinction between bounded native entrance,
exact zero birth, and a paid growing-horizon construction. It supplies
neither an endpoint density nor a same-calendar overlap theorem.
Those qualifications are necessary and are stated.

This reconstructed audit was saved as a GitHub blob. No matching local
write or exact recovery of the old audit hash is claimed.
