# Independent audit: anchored Gaussian density and full posterior trace

Date: 2026-11-02. Auditor: /root/direct_contact.
Frozen source: `current_anchored_gaussian_density_trace.md`,
`8b6c55d7a2fd5ed2096308d709fbd0d1ab5f6cd1` (AGT1--8).

**Verdict: NO_GAP_FOUND in the stated selected extreme-law,
regular-pressure, fixed-gap/bounded-velocity localization scope.**
The exhaustion proves the claimed regular marked observation limit;
it does not give a rate uniform as the gap cutoff vanishes. The
singular-pressure and uncentered signed-secant debts remain.

## 1. The root selection is legitimate and the linearization is strong

For a fixed pair of cadlag velocity paths, transverse roots with gap
bounded below are finite on a compact time interval. Otherwise an
accumulating sequence of roots lies on one side of a limit time. The
corresponding left or right limit of W then either has nonzero sign,
which makes the spatial difference strictly monotone nearby, or is
zero, contradicting the gap lower bound. WCP excludes velocity jumps
at a meeting. Disjoint neighborhoods with fixed sign and a uniform
gap lower bound therefore exist; at retained bounded-velocity roots
the velocities can also be bounded on those neighborhoods.

The selected tube is a nonnegative part of the actual full W^2
Gaussian tube. Its graph/anchor label is assigned at the actual root,
not by evaluating an ordinary graph indicator at nearby tube times.
This distinction is necessary and is correctly maintained.

On each selected neighborhood, |D_t|>=c_delta |t-tau|. Rescaling
`t=tau+epsilon s`, continuity of W at the root and D'=W give the
linear Gaussian profile. The lower bound on |D| and the local velocity
bound give one integrable Gaussian envelope in s. The linear profile's
mass outside the chosen neighborhood tends to zero. Hence the
pathwise L1 linearization is valid, not merely weak convergence.

WCP7 bounds the full positive tube masses in L^p for p>1 (here the
H6 setting is more than sufficient). Fatou gives the analogous
integrability of the weighted root masses. Thus the L1 error is
uniformly integrable and tends to zero in expectation. Conditional
partner averaging is a contraction of this error. This proves AGT4
without exchanging a pointwise root limit with an unbounded sum.

## 2. An AC marked clock supplies an actual approximate identity

ECI identifies the selected partner-averaged anchored clock with an
L1 time density along almost every first path. Keeping the crossing
slope as an extra mark preserves this time marginal. The kernel
`|w| g_(sqrt(2)epsilon)(w r)` has mass one. On the fixed compact mark
set away from zero its L1 modulus in w is bounded uniformly in
 epsilon; differentiation of the Gaussian scale gives O(1/|w|).

A finite partition of the slope mark reduces the claim to ordinary
L1 approximate identities of the restricted clock densities. The
partition error is bounded by its mesh times the clock mass, and the
whole L1 difference is at most twice that mass. This proves L1
convergence in time and expectation. It establishes uniform
integrability of the selected tube densities with respect to dt dP;
AC of a weak limiting clock alone would not have supplied it.

## 3. The shared observation noise does not change the posterior being traced

For a bounded actual tag, ordinary noisy-observation recovery follows
by approximating its conditional mean in L1(dt mu_t^X) by bounded
continuous functions and using conditional-expectation contraction.
The function recovered is the full ordinary conditional mean, not a
mean in a selected subpopulation.

Conditionally on the two latent paths, the original shared Gaussian
observation has midpoint mean and variance epsilon^2/2. With
z=(X-X')/epsilon and n=(y-X)/epsilon its density relative to a standard
Gaussian is exactly

 sqrt(2) exp[-(n+z/2)^2+n^2/2].

Completing the square gives the upper bound
`sqrt(2) exp(z^2/4)`. On |z|<=R, after partner averaging the selected
joint observation measure is therefore dominated by C_R times the
selected tube density times the independent standard Gaussian law.
Its uniform integrability converts ordinary posterior recovery in
measure into recovery under that selected pressure measure.

The complementary |z|>R part has the exact Gaussian tail after the
same root rescaling. Pair-tube uniform integrability passes the tail
statement to expectation. Bounded posterior values then allow R to
increase. There is no assertion that the shared observation noise is
independent of the selected pair; the density comparison pays that
change explicitly.

## 4. Freezing at the true root and the unbounded velocity extension

For almost every first path, the bounded time function
`t->a(t,X_t)` has Lebesgue points almost everywhere. The selected
root clock is AC in time, so it gives no mass to its exceptional set.
The compact family of slope-dependent Gaussian kernels has a common
approximate-identity envelope. Lebesgue differentiation therefore
freezes the ordinary mean at the root uniformly over the slope mark.
Dominated convergence under the finite root clock and the L1
linearization transfer this to the actual selected tube.

For velocity means, bounded truncations are handled by the same
argument. The positive posterior inequality
`sigma E|V-V_L| <=2 sigma_(|V-V_L|)` and PWM's actual velocity-tail
payment remove the truncation. The analogous fixed-h source-label
tail payment uses HLS and does not impose an artificial truncated-label
source equation.

The posterior trace through AGT12 allows any bounded jointly
measurable tag. Identifying the actual two-copy tag marks in the
crossing limit additionally requires continuity at meetings, as in
the intended cadlag HLS/MDF labels with no jump there. An unrelated
pathological time-indexed tag is not covered by that latter step.

## 5. The regular-component exhaustion survives a Borel singular carrier

For fixed cutoffs the latent root-selected piece is positive and its
own weak base limit is the actual selected root measure. This holds
for a Borel root weight because that weight is kept on the root and
only the nearby continuous base tests are sent to the root. Thus the
singular-root piece has its specified singular base limit even if
the carrier is not closed. It is not being identified by weak limits
of indicators of shrinking neighborhoods of that carrier.

The two anchored orientations, with the symmetric factor one half,
exhaust the regular transverse pressure as the root gap and velocity
cutoffs are removed. WCP pays low-gap pressure mass; PWM pays velocity
tails. Positivity bounds every remaining latent piece by the full
observation measure, whose base limit is already known. No residual
piece can acquire unaccounted regular base mass after this exhaustion.

On the regular base component, PPA11 gives differentiability of H and
one completed inverse-chart fiber outside a Pi_ac-null set. Any
bounded observed chart lift with convergent base must therefore tend
to that same fiber. This identifies the regular part of every joint
marked chart subsequence, rather than only a chosen physical-base
projection.

Consequently the additional posterior center mark is u, the posterior
tag-mean mark is its ordinary mean a, and the centered tag interpolant
is the actual anchored tag on the nonzero-gap pair law. CTI's two
finite regular defects vanish separately. This is consistent with
MAF/TTC: averaged tagged pressure retains the other endpoint and can
still differ from a times ordinary pressure.

The proof gives no integrability of `(T-T')/(V-V')`, no rate uniform
in the gap cutoff, and no trace on the singular pressure component.
Those restrictions are mathematically essential to the verdict.
