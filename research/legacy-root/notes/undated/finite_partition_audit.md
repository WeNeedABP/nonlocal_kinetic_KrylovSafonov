# Audit of the finite increment-partition Holder theorem

CANDIDATE_VERSION: `finite_partition_holder.md`, frozen Git blob
`c1f131132eb2b8abd9dac27175ff265e7dca5034`. The complete prior version
`ff333bc24d6cd5665389c3997d15b9f220ec5849` was read; the subsequent
Borel-representative clarification was read and checked.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker mathematical review
by `/root/conditional_bridge_audit`, following its earlier AH and CB
reviews. The complete target, mandatory research procedure and dependency
proofs were previously read. The reviewer read FP1–FP4 completely and
rechecked the AE1 finite-partition statement and proof. A second worker,
`kakeya_source_check`, independently reconstructed FP2. The reviewer
communicated one measurability precision to the author before the final
freeze. This is not a fresh blinded expert review or formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: The exact target-shaped interior estimate
for the explicit C1(t,x)/C2(v) classical domain, when the coefficient is
constant on each of N fixed symmetric measurable increment regions and
its N base coefficients are arbitrary measurable in [lambda,Lambda].
All d>=1 and sigma=2s in (0,2) are included. Constants may depend on N,
but not on partition geometry or coefficient regularity. Essential
solution/source norms and bounded measurable exterior velocity data
are retained. The unrestricted kernel class and any bound uniform as
N tends to infinity are not included.

VERDICT: **NO_GAP_FOUND for FP1–FP4 at the frozen hash, within this
precise partial-theorem scope.**

## Representative clarification

The original FP2 called the inverse jointly Borel while assuming only
measurability of b. A completed-Lebesgue measurable time factor need
not be Borel. The final FP2 explicitly assumes jointly Borel b. FP3
chooses bounded Borel representatives before applying that construction.

For the fixed increment regions, choose Borel representatives, intersect
each with its reflection, and make the resulting symmetric sets disjoint
by first-index assignment. Their leftover complement is Borel and
Levy-null and can be assigned to one cell. The result is an actual
symmetric Borel partition agreeing with the original partition up to
Levy-null sets. Since the regions are fixed independently of the base,
this modification changes no collision operator at any base point.
Base coefficient representatives may change a joint base-null set;
the original PDE and later comparison are used almost everywhere.
The theorem's original measurable-coefficient scope is therefore retained.

## FP2 reconstructed

For fixed (t,z,theta), put

\[
 A(r)=\sigma\int_r^\infty b(t,z,q\theta)q^{-1-\sigma}\,dq.
\]

The positive lower bound makes A continuous and strictly decreasing,
with limits infinity at zero and zero at infinity. Its bounds are
lambda*r^(-sigma)<=A(r)<=Lambda*r^(-sigma). Thus there is exactly one
R(s)>0 with A(R(s))=s^(-sigma), and

\[
 \lambda^{1/\sigma}s\le R(s)\le\Lambda^{1/\sigma}s.
\]

Parameter integration preserves Borel measurability. The equivalence
{R(s)>r}={A(r)>s^(-sigma)} for rational positive r gives joint Borel
measurability of the inverse. Evenness in theta is inherited from b.

The same equivalence gives

\[
 \int_{\{s:R(s)>r\}}s^{-1-\sigma}\,ds
 =\int_{A(r)^{-1/\sigma}}^\infty s^{-1-\sigma}\,ds
 =A(r)/\sigma
 =\int_r^\infty b(t,z,q\theta)q^{-1-\sigma}\,dq.
\]

Equality of these tails determines the measures on every interval
bounded away from zero and then the full sigma-finite measures. Sphere
integration proves the exact pushforward of the isotropic stable
measure. No radial derivative, angular derivative, or regularity of
partition boundaries is being assumed.

For the state estimate, write u=R(z,s), v=R(z',s), with v>=u. Uniform
base Lipschitz continuity yields

\[
 \sigma\lambda v^{-1-\sigma}(v-u)
 \le A_{z'}(u)-A_{z'}(v)
 =A_{z'}(u)-A_z(u)
 \le L|z-z'|u^{-\sigma}.
\]

The radial bounds imply
u^(-sigma)<=lambda^(-1)s^(-sigma) and
v^(1+sigma)<=Lambda^(1+1/sigma)s^(1+sigma). Consequently

\[
 |R(z,s)-R(z',s)|
 \le\frac{\Lambda^{1+1/\sigma}}{\sigma\lambda^2}
 L|z-z'|s,
\]

exactly FP2.5. Interchanging z and z' treats the opposite order. The
constant is independent of the radial geometry.

For F(z,s theta)=R(z,s,theta)theta, the small-reference-jump squared
growth and squared Lipschitz bounds are integrable because
int_0^1 s^(1-sigma)ds<infinity. Hence the same Picard contraction with
linear kinetic drift as in AH3 constructs the small-noise process.
Reference marks s>1 have finite intensity, so interlacing constructs
the full nonexplosive process. Large marks need no second moment.
Measurable time dependence and uniform state Lipschitz continuity on
bounded time intervals suffice. The measurable noise construction and
pathwise uniqueness supply strong Markov restart.

The difference between reference and output compensation has integrand

\[
 F(w)\bigl(1_{|F(w)|\le1}-1_{|w|\le1}\bigr).
\]

It is supported in the reference annulus between
min(1,Lambda^(-1/sigma)) and max(1,lambda^(-1/sigma)). The annulus is
bounded away from zero, so the integral is absolutely convergent.
The integrand is odd and the reference measure is symmetric, making
the integral zero. Thus the compensator and symmetric drift convention
are exactly those required in CB. There is no continuous martingale
part. Classical stopped jump calculus and stochastic continuity follow
from the same growth bounds as in AH3.

## FP3: the entropy input has the claimed scope

The dependency `angular_entropy.md` at
`afbb41377b07fb255b50a9f6ea2f25b41e82cfcc` explicitly extends AE1 from
angular cells to arbitrary fixed symmetric measurable increment
partitions. Its independent audit `angular_audit.md` at
`c4560d6a4d86244798ea656d32cccffdffa9fd01` checks this exact extension.

The reason is concrete. For nu_j=1_(E_j)nu, each A_j is a fixed
translation-invariant symmetric generator, nu_j<=nu, and sum A_j=A_0.
It commutes with the isotropic convolution smoother. Each coefficient
posterior lies in the same interval [m,M]. Its minimum-weight error
energy is at most the full isotropic error energy, which the scalar
two-edge shear path bounds by its variance dissipation. Integrating
that dissipation costs at most M^2-m^2 for each j. Summation therefore
costs N(M^2-m^2), without a reciprocal cell measure or shape constant.
The entropy rectangle proof gives precisely C[1+(1+N)T].

Mollifying the N base coefficients preserves the fixed partition and
all stable bounds. For each n their Lipschitz constants are finite,
uniformly over increments, so FP2 supplies actual existing weak laws.
They meet the premise of AE1. The entropy constant does not depend on
their Lipschitz constants. Splitting the joint density above M and
stopping in a fixed velocity ball gives FP3.2, uniformly in all initial
states. Conditional restart and backward reflection are legitimate for
these actual processes. Thus no unproved occupation premise remains
for this subclass.

## FP4 and closure of the Holder argument

For a fixed compact-velocity classical test G, the restricted generators
L_jG are bounded by the integrals of min(|w|^2,1) against nu_j. The sum
of those integrals is the single finite isotropic integral, independent
of partition shape. The exact error

\[
 e_n=\sum_{j=1}^N(a_{j,n}-a_j)L_jG
\]

is uniformly bounded and tends to zero locally in L1, since N is fixed.
The entropy density split gives the same uniform-start/stop expectation
bound as AH4.4. Sending n to infinity and then the density threshold
to infinity removes the comparison error for the original fixed G.

The essential-norm clipping, nonnegative velocity cutoff, null-set
avoidance and overshoot handling are exactly the verified AH5 steps.
The underlying original coefficient remains in the finite-partition
class. CB2's support estimates use only stable bounds. The hitting
estimate additionally uses the uniform modulus whose permitted new
dependence is N. Each comparison limit is taken before the exact
stack inclusion and polynomial radius bound are used in covering.
Thus there is no infinite family of unremoved approximation errors.

Under velocity dilation by r, the partition becomes {r^(-1)E_j}.
This is again a fixed symmetric partition with N cells. Since the
estimate is uniform over all shapes, the class is closed under every
NB2 scaling; retaining the very same sets at each scale is unnecessary.
Galilean changes affect only base variables. Exterior tail clipping
alters the source, not the kernel, and the audited NB2 tail integral
is unchanged. The resulting exponent and constant may depend on N
and have exactly the remaining dependencies asserted in FP1.2.

The AH proof dependency is frozen at
`54209e05906e058ee9f1bef5db5f7d3e871734cf`, with review
`angular_holder_audit.md` at
`970d13f7606982d9971a533478f544e09ca39ca6`. The later AH whole-file
hash `62e895a2a7d0db0982908ac9bca8ee460b641e0c` adds only its status
ledger. CB and NB2 dependency hashes remain those listed in the AH
audit. No new external theorem is needed for the radial transport.

This establishes an additional proper subclass, not uniform control
as the number of independently varying radial regions grows. It is
therefore consistent with the previously checked many-shell entropy
obstruction and does not decide the full target in any dimension.
