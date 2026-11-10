# Independent audit of the replicated Frostman current diagnostic

Date: 2026-11-10 UTC. Reviewer: /root.
Verdict: **NO_GAP_FOUND in the stated frozen-prior scope.**

Exact source reviewed:
../notes/replicated_frostman_array_and_full_signed_current.md,
Git blob 3da73618f27b9ac7c6d38ca000e4152c2ed4ce65 (RFA).
The root read this source in full and reconstructed the array,
projection, signed-current and live-field arguments. This is a
written mathematical audit, not formal verification.

## 1. Fixed prototype and the array geometry

The SFR/CRD first-order current coefficient is strictly positive
for Brier entropy and for the whole regularized power family
eta in [0,1/2]. On a posterior interval separated from 0 and 1,
the relevant derivatives are uniformly bounded and the second
derivative is uniformly negative. The same small mode amplitude,
then large finite interval, then fine approximation therefore
preserve one positive margin for both functionals. Compact smoothing
of the raw color densities is legitimate because the copied densities
and their full stable-generator densities converge in L1; compact
translations of the positive Cauchy kernel preserve the global
posterior bounds. The phase mask, rather than disjoint supports
of these smoothed raw densities, supplies the literal bit.

At width delta=tau^2, each block has mass delta^beta and there are
N=floor(delta^{-beta}/log(e/tau)) blocks. Their spacing s is much
larger than delta for every fixed beta<1. Below delta, the bounded
raw prototype density gives mass C delta^{beta-1}r<=Cr^beta.
Between delta and s, one meets only a bounded number of blocks.
Above s, the grid count gives C(delta^beta+N delta^beta r).
These prove the uniform Frostman bound at every radius, including
the transition ranges up to fixed prototype-support constants.
The smooth background does not violate this bound.

## 2. The phase lift really satisfies all linear projection bounds

The periodic mask normalizer has a uniform positive lower bound.
Indeed a bounded primitive of chi_i minus its period average,
followed by integration by parts against the fixed smooth zeta,
gives error C delta/tau=Ctau uniformly in the focal coordinate.
Consequently the joint (Y,V) law is dominated by a fixed multiple
of rho_array(Y) zeta(V), without altering its prescribed Y marginal.

On this law X=Y-tau V and the supported mask makes S(X/delta)=I.
Thus the bit is a deterministic function of actual position.
For a^2+b^2=1, aX+bV=aY+(b-a tau)V. At tau<=1/4, at least
one displayed coefficient has a fixed lower bound. Conditioning
in the dominating product law and using either the Y Frostman
bound or the bounded V density proves the all-projection bound.
This is not just a focal-coordinate nonconcentration statement.

All constants are uniform in tau. The source correctly says
that this matches the form of PTC's positive power inequality;
it does not construct the positive-age law to which PTC applies.

## 3. The field and the exact common selector

The patterned spatial field has amplitude
(delta/C_0)^{alpha/2} and a global spatial alpha/2 seminorm at
most one. Cutting at flat intervals, leaving buffers longer than
one, and placing the outer joins beyond those buffers prevents a
short segment from adding independent transition estimates.
Segments of length at least one are paid by the range bound.

The alpha^2 phi(v) perturbation leaves the field in [0,1] for
the stated margins. At every incoming prior point the spatial
profile is flat and lies entirely on one side of 1/2 for all
receiving velocities. With |V|<=1 and |w|<=1/4, phi is exactly
quadratic at both receivers. The formula
psi(2/sqrt(5))=2/3 therefore gives q_0=1 and q_1=3 exactly,
using one common phase-defined FPR row. No hidden-label row
has been substituted.

The total active mass is asymptotic to 1/log(e/tau). Multiplying
its pointwise deficit O(alpha log(C_0/delta)) by that mass gives
a uniform O(alpha) global deficit. This dilution is essential:
the active conditional deficit by itself is not O(alpha).
All velocity curvature, square, drift and entropy estimates are
then direct consequences of the alpha^2 velocity perturbation
and the compact incoming velocity support. The source correctly
limits these statements to the frozen instant.

## 4. No factor N is lost in the copy comparison

The stable prototype density and its stable-generator density
have integrable Cauchy tails. Summing the stable density over
a grid of rescaled spacing d=s/delta tending to infinity gives
a uniform supremum bound independent of the number of centers.

The complete tempered array is this WHOLE stable array convolved
with CRD's finite signed inverse measure M_tau, with
||M_tau-delta_0||_TV<=Ctau. Applying this estimate once to the
uniformly bounded array gives a global Ctau error. Summing N
separate pointwise errors would be weaker and is not the proof
used in the source.

Near any one block, all other stable blocks contribute at most
C_R d^{-2}, uniformly in its index. The background contributes
O(delta/m), and both errors vanish. Hence the total posterior
converges locally, uniformly in the block index, to the prototype
posterior. Since m/delta tends to infinity while K*P remains
bounded, the ACTUAL full reference ratio Q/P tends to c on
each such rescaled compact region.

## 5. Entire signed generator contributions add

For each block, the exact tangent has scale m/(delta tau).
The generator convergence in L1 has error Ctau per normalized
prototype. Pair it first with the uniformly bounded fixed-eta
functional derivative, then truncate the fixed integrable
generator tail, and only then use the uniform local coefficient
limit. This order proves a uniform error for each normalized
block. Summing and dividing by N gives the stated limit without
an uncontrolled receiving-tail interaction.

The fixed smooth backgrounds have tangent norm O(tau).
The literal reference tangent is also O(tau), by commuting the
generator onto K and using its L1 second derivative. Both terms
are paired with the TOTAL functional derivatives, including the
c dot P component of dot Q. Thus the proof does not replace the
total posterior by isolated-block posteriors inside the current.

For the actual FPR/natural row, the discrepancy from q_i ell
has even part O(w^2), odd part O(|w|) on small marks, and an
integrable complete tail. The total composite functional
derivatives have the requisite first and second output scores.
Even pairing costs a bounded integral; the odd first difference
costs at most C_eta log(e/tau). This is negligible relative to
1/[tau log(e/tau)]. The calculation includes the adjoint reference
derivative, so the actual reference tangent is retained in this
row comparison as well.

The kinematic flight cancels against the explicit ballistic
derivative even with the correlated nonzero incoming velocities.
Consequently the complete actual frozen current, including its
negative color square or full concavity defect, has the claimed
positive leading asymptotic.

## 6. Risk, own-field errors and quantifier order

The lower risk bound follows from concavity and homogeneity.
For the upper bound, the explicit Voronoi decoder has active
escape error O(1/d+tau), by the Cauchy tail and the same total
variation inverse estimate. The smooth distant backgrounds cost
O(tau^3), using the actual finite second moment of the tempered
copy. These are bounded decoder estimates, not a decomposition
of the full current.

At fixed tau and eta, the live field differs from the bit
uniformly by e+O(alpha^2), and in the full prior by O(alpha).
The relative copied posterior bounds and the L1 norm C/tau of
the actual frozen density tangent control the complete
functional-derivative change. The condition
C_eta alpha log(e/tau)^2 ->0 makes it negligible at the leading
current scale. The extra physical field cross and BV terms are
also explicitly bounded and smaller. Choosing eta first, tau
next, alpha last is legal for this frozen diagnostic. No
prescribed polynomial eta(tau) law or single chronological
family is inferred.

## 7. Exact interpretation

The construction refutes a generic pointwise integrable-clock
bound based only on frozen moment, projection-concentration,
normalized field and receiving-deficit premises. It also shows
that PTC alone does not repair the fixed-reference current:
many small blocks can satisfy every sublinear projection
concentration bound while their full currents add.

It does not give a product birth, an actual positive-age
realization, a fixed structural future, or a classical solution
with uniformly small equation residual. The temporal history
and the original CPB contradiction package remain additional
requirements. This is not a counterexample to the authoritative
Holder target.

Exact sources inspected for this reconstruction include RFA,
CRD 36c0e1aa2777178d787ba37574583f1f8332a8d8 with its audit
7c347b92ea58fe498afccdb174c9accefe501430, SFR v2
0f7147e2882bfee47f10c80b645d672b03ada6af, DNC
33a3ec774873e748fc2344ae209a381696b9b25a, BRP
eac97c5503aef4ae3a4c8e34e9c179c865c9896e, and the full PTC
source b2e48bd3e2adf15c23fc469d1f9b6860b004ccca.
TBC/LFC/BLF supply the exact established copy and live-field
conventions checked in this window.

The audit used immutable connector reads and analytic estimates.
No local execution or numerical experiment is claimed.
