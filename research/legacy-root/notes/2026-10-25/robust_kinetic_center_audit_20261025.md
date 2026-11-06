# Whole audit of the full-jump bounded-score center

Date: 2026-10-25. Reviewer: `/root/signed_flux`.
CANDIDATE: `robust_kinetic_center_20261025.md`, RKC1–RKC5.
FROZEN HASH: `00aa8b54047201991686bd9f90183448a17de3cd`.
VERDICT: **NO_GAP_FOUND in the stated actual-law, concentrated-core,
nondegenerate-root and path-regularity scope.** No assertion that those
cores occur at enough compatible scales is included.

## Root existence and denominator

The repaired cutoff normalization 0<=zeta<=1 gives |chi|<=2, which
justifies the explicit 2epsilon0 constant in RKC1.4. Radiality makes
chi the gradient of a radial smooth potential; its derivative is
symmetric. At a center b in B_(r/2)(a), all core velocities lie inside
B_r(b), where Dchi_r=I. The complement has posterior mass at most
epsilon0 and contributes at worst -Cchi I. Thus D>=m_delta I/2 once
epsilon0 is sufficiently small.

On the boundary |b-a|=r/2, the radial component of the core score is
strictly inward, with margin (1/2-gamma)r; the tail score has magnitude
at most 2r epsilon0. The local potential with gradient -F is strictly
convex there and has an interior minimizer. Its gradient is zero only
once in this root ball. Strong monotonicity along the segment from a
to that root gives |b-a|<=2|F(a)|/m_delta and hence RKC1.4. The stated
permission to decrease the fixed gamma and epsilon0 makes all margins
compatible. Neither uniqueness outside the specified root ball nor a
global single center for a multimodal posterior is claimed.

## The full generator is genuinely bounded

The score has norm O(r) and second derivative norm O(1/r). Its even
second difference is therefore bounded by the smaller of C|w|^2/r
and Cr. Integrating below and above |w|=r gives C Lambda r^(1-sigma)
in every dimension. This bound holds at every base velocity and uses
no velocity moment. For |v-b|>=4r, the score vanishes at the base and
only receivers in B_(2r)(b) contribute. Their increments have length
at least |v-b|/2, proving the stated r^(d+1)|v-b|^(-d-sigma) tail bound.
No coefficient regularity or pair symmetry is inserted.

## Exact weak center equation

Holding b fixed, the forward transport term for the test
chi_r(v-b)phi_delta(x-y) is -integral chi_r v dot grad_x phi_delta.
Adding b dot F_x leaves exactly -integral chi_r(v-b)(v-b) dot grad phi.
The collision term is the actual L chi_r at each base, and bounded
killing contributes -integral q chi_r phi. This proves RKC3.2 with its
shown signs. Implicit differentiation of F(t,x,b(t,x))=0 uses F_b=-D,
which gives the two positive D factors in RKC3.1.

Transport integrands are velocity bounded on every compact center-b
region because the score is supported where |v-b|<=2r. This is enough
for the stipulated weak tests even if the full law has infinite first
or second moments. Input coefficients are never differentiated with
respect to output x or center b.

On the core, |v-b|<=C(gamma+epsilon0)r. On its complement the score
is at most 2r and |v-b||chi_r| is at most 4r^2. These give the two
posterior estimates preceding RKC3.3. Combining them with D^(-1)<=
2/m_delta, the logarithmic spatial-kernel derivative bound, and the
full collision bound proves RKC3.3–4. The collision term remains
Lambda r^(1-sigma); it is not set to zero as it would be for an
untruncated linear moment score.

## Common-time-set path evaluation

For fixed r and compact x,b sets, the score, its parameter derivatives,
and their transports are bounded smooth tests. Their full collision
integrands have finite uniform bounds from the same small/large split.
The weak equation therefore supplies locally bounded measurable time
derivatives of F, uniformly continuous with their first x,b derivatives.
The associated C1(x,b)-valued integral gives a common a.e. time set.
This is stronger than generic almost-everywhere differentiability in
space-time, which would not justify evaluation on a singular path.

Where the root remains uniformly nondegenerate on compact subsets,
the implicit root inherits the claimed Caratheodory regularity and
the actual AC-path chain rule. Positivity of m_delta is sufficient
locally; continuity of the smoothed positive-mass law and compactness
give a local positive lower bound. The source correctly allows these
regularity facts to remain explicit hypotheses if a particular actual
construction has not yet supplied the weak-test interface. No boundary
exit measure is silently treated as bounded killing.

## The first-tracking contradiction

On the pretracking good segment the initial core, annular anchor and
velocity persistence give |V-b|<=(2+3eta)r. The actual derivative of
b is its material derivative at b plus (V-b) dot grad b. The latter
is bounded by C(gamma+epsilon0)r^2/delta. Under
 delta>=L r^(1+sigma), all non-killing terms therefore have scale
r^(1-sigma), and the killing term has the stated additional r^sigma
factor after extracting that scale. Integrating over epsilon_time
r^sigma gives less than eta r/2 under the chosen constant. A first
attainment of displacement eta r is impossible while the same core
and good-event hypotheses persist. All stopping conventions are
consistent with the continuous center along X.

This proves a fixed-scale implication. Since the robust center depends
on both r and delta, the single-center all-shell AEB count is not yet
applicable without a coherence argument. The source explicitly leaves
that argument and the frequency/cost of core exits unresolved. A first
exit cannot be charged by its instantaneous occupation alone.

## Provenance and exact limit

The reviewer had independently audited the different moment-center
calculus MCT/AEK, but did not derive this bounded-score mechanism.
Every RKC formula was reconstructed from the frozen source. During
review the author made one normalization repair, explicitly adding
0<=zeta<=1; this verdict refers to the repaired hash above.

The result is a full-jump auxiliary mechanism and is not subject to the
finite-second-moment loophole of a raw pressure closure. It still does
not establish posterior-core availability, adjacent-scale coherence,
a one-sided-Lipschitz decomposition with a paid bad set, projected
uniform integrability, or the original Holder estimate.
