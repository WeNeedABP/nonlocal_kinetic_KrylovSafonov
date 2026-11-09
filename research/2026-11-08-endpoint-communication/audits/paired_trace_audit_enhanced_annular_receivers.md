# Independent audit of enhanced scalar annular receiver sources

Date: 2026-11-09. Auditor: `/root/paired_trace`.
Candidate: `../notes/enhanced_annular_segment_receivers_and_born_current.md`,
blob `82d96c4214e4f1670b56d9ffdcda025aee382d0f` (EAS).

Verdict: **NO_GAP_FOUND in the stated scalar birth/source theorem.**
The result is for a revealed original-annulus index at literal birth.
It does not propagate a score through positive physical age and does
not give the hidden-mixture current bound or the general target.

## 1. Exact inputs read and audit scope

The EAS candidate and all of these inputs were read completely:

- GSB, `../notes/gamma_stable_receiver_dyadic_reveal_born_current.md`,
  `cfb435dc4e0f691e35cec53661e0001c5776df42`.
- JSF, `../notes/exact_positive_jump_segment_flux.md`,
  `e0188708ab2e323db9494e2faa0de5e1eea961cf`.
- SSR, `../notes/actual_segment_tensor_source_and_aligned_clock.md`,
  `8f47f6ada11c42eeccc6981fd85bf13532666ea2`.
- SLC, `../notes/segment_source_finite_positive_log_clock.md`,
  `6f839e31065f19a7f1d23f904088410ed41dde6e`.
- DRS, `../notes/dyadic_segment_radius_selection_and_regularized_pressure.md`,
  `c4820fec4f07e483e4896b82d268cd71a911dd2a`.

CBR `5dd3b3572b229db29b7b87e036d95964a0d24507`, SFC
`e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`, LHP
`dccb2993af8d7b11044a9082357c4e4ec7ac2c76` and CAP
`8d7628339d889c1fb8b759d78be4474338b9de7e` had also been read fully
in the immediately preceding audits. Their fixed additive stable and
kinetic-copy relative-score inputs are used at their stated scope;
no original variable-state heat-kernel estimate is inserted.

## 2. Annular kernel, mass and its actual cusp

Integrating `q-|r|` over `|r|<q` gives q squared. Fubini therefore
proves the mass formula in EAS2 with no missing factor two. The
scaled compact term has height at most C/a and mass bounded above
and below structurally. The fixed additive stable density has height
comparable with 1/a on `|r|<=a`, and its full tail gives EAS3.
The common denominator A_+ is structural and is NOT a separate
state-by-state normalization.

For positive r the first derivative of B_a is the stated negative
radial integral. At `a/2` that primitive is continuous, and at a
it tends to zero. At zero its one-sided values have difference
`-2 int_(a/2)^a k(z,q)q^(-1-sigma)dq`. This gives exactly the delta
mass in EAS4. There is no derivative of k, and no extra boundary
atom at `a/2` or a.

After multiplication by `a^(sigma-2)`, the regular second-derivative
part has size `O(a^(-3))` on the annulus, while the central delta
coefficient is `O(a^(-2))`. EAS3 therefore proves EAS5 as a measure
inequality. The first-derivative estimate is understood in its
weak/a.e. sense before convolution. It becomes an ordinary smooth
score after the strictly positive copy is applied. A bounded relative
second score for the uncopied cusp is neither true nor asserted.

## 3. Arbitrary priors and retained row histories do not alter the scores

Fix the incoming phase/history z before differentiating the receiving
variable. Then all derivatives fall on h_a(z,r) or on the independent
copy. This is valid for singular phase priors, arbitrary correlation
between phase and tag, and arbitrary retained dependence of k on the
incoming history. No derivative of that history or of its conditional
distribution is taken.

If `epsilon=tau^(1/sigma)<=a`, the fixed copy's first logarithmic
velocity score implies
`g_tau(o-z-(0,r))>=c g_tau(o-z)` for `|r|<=epsilon`.
Integrating the lower source density c/a on that interval proves
`P_i^a>=c epsilon p_i/a`. The delta term in the second derivative
then contributes at most `C a^(-2)p_i`, which is at most
`C/(a epsilon) P_i^a`. The regular part costs `C a^(-2)P_i^a` and
is smaller. These observations reconstruct EAS7--8 exactly.

For `epsilon>=a`, the derivatives may instead fall entirely on the
fixed copy. The attached future/current coefficient need not equal
the incoming row used in the source kernel: CBR only requires its
actual latent value to remain in the fixed interval. Thus the stated
uniform born-current bound is valid with any such attachment, without
assigning it to an observed state or assuming a right-continuous
Markov coefficient at the birth instant.

For the posterior, write its odds as `P_1^a/P_0^a`. The first score
bounds its log derivative by C/a. The log second derivative is
bounded by `C/(a epsilon)`, since `epsilon<=a`. The logistic quotient
identities then prove both inequalities in EAS9. They also give
ambiguity moderation on observed velocity distances at most a.
The centred second difference and the two first-difference estimates
therefore give precisely the minimum in EAS10.

## 4. All order ranges and the normalized current integral

CBR's coefficient covariance is bounded by a structural constant
times the local ambiguity. Its curvature bound gives the first two
terms of the minimum in EAS11; its completed-square bound gives the
third term, including the entire large-mark tail. The three radial
integrals have sizes

    epsilon^(1-sigma)/a,
    a^(-1) int_epsilon^a r^(-sigma)dr,
    a^(-sigma),

up to structural factors. Thus:

- below order one their sum is O(a^(-sigma));
- at order one it is `O([1+log(a/epsilon)]/a)`;
- above order one it is `O(epsilon^(1-sigma)/a)`.

The ordinary copy gives `O(1/tau)` when `tau>=a^sigma`. Dividing by
the actual risk uses only `int P v_a^2<=r_a/4`. This verifies EAS12
and every case of EAS13.

Each displayed function is nonincreasing in a. At sigma=1, the
derivative of `[1+log(a/tau)]/a` is `-log(a/tau)/a^2` on `a>tau`;
the constant and variable pieces agree at a=tau. The other two
cases are immediate from their maxima/minima. Integration over
`0<tau<a^sigma` is uniformly finite, including the cusp exponent
`tau^(1/sigma-1)` above order one; the remaining integral is
logarithmic. This proves EAS14 uniformly down to zero copy time.

## 5. The risk ordering and Chebyshev step use the correct measure

For the SAME incoming prior, stable convolution followed by the
fixed copy gives risk r(u) nondecreasing in the stable time u.
This is the ordinary Markov conditional-expectation variance identity;
the prior may have any finite tag masses. Componentwise comparison
of the two positive birth densities transfers to their risks because
`xy/(x+y)` is nondecreasing in each variable and homogeneous.

As j increases, a_j decreases, so `r(a_j^sigma)` is nonincreasing
and `B_sigma(a_j,tau)` is nondecreasing. Their covariance under the
probabilities q_j is nonpositive. Explicitly, expand

    (1/2)sum_(j,l)q_jq_l(r_j-r_l)(B_j-B_l)<=0

for the comparable reference risks, then pass from finite truncations.
At a positive copy time, B_j is bounded by a structural multiple of
1/tau and the risks are bounded by the finite tag mass. Thus this
passage is harmless. Comparing the numerator and denominator to
the same reference risks proves EAS16. Variable incoming source
masses do not permit or require a change of the prior in this step.

Tonelli and `sum j q_j<infinity` give EAS17, since

    log(1+H/a_j^sigma)
                 <=log(1+H/R^sigma)+j sigma log 2.

An absent tag has zero current and is treated separately. With both
tags present, strict copy positivity gives positive risk at every
positive copy time; no division by an undefined rare-bin risk occurs.

## 6. Exact segment inheritance and source domination

With `beta=2-sigma`, the product

    q_j a_j^(sigma-2)=(1-2^(-beta))R^(sigma-2)

is independent of j. The annular segment measures telescope
positively to the original finite segment flux J_R, giving EAS18
tag by tag. At sigma>=1 the aggregate density can be infinite at
the exact incoming velocity; it is still a finite measure. The
positive measure telescope, rather than a finite assigned diagonal
value, is what is used.

For domination, `h_(a_j)<=C a_j^sigma nu` gives

    kappa_R q_j h_(a_j)
        <=C c_* (a_j/R)^(beta+sigma)nu
         =C c_* (a_j/R)^2nu.

The sum is geometric. Choosing c_* structurally small therefore
places the entire countable collection below half the ORIGINAL
actual lower stable floor. The total rate is at most kappa_R,
because the unnormalized mass of each h_a is at most one. Disjoint
marking implements these as genuine channels of the same physical
jumps, even for a predictable row retaining the complete history.

The source is even and has a full stable tail. Its sub-sigma mark
moments are uniform for `R<=1`: each h_a is comparable with p_(a^sigma),
so its moment of order b in (0,sigma) is at most `C a^b`; averaging
over j gives at most `C R^b`. No finite first large-mark moment is
claimed when sigma<=1.

These facts also pay the usual native field inheritance on its OWN
TSC law. The normalized aggregate kernel is at most `C R^sigma nu`
and has mass at most one. Even pairing of its true receiver values
therefore costs the full original absolute second-difference action
times `C R^sigma`, plus the original nonnegative deficit and the
paid Lyapunov/range envelope. Its full-tail Lyapunov term is bounded
using a sub-sigma exponent, rather than SSR's compact-mark R squared
estimate. The actual postsource conditional estimate can then be
applied before compensation, exactly as in LHP. No curvature value
at birth, future count, or law change is substituted for that step.

## 7. Variable compensators, information faces and countable bins

For each bin the compensator a_j(t) is bounded by kappa_R q_j.
This proves the pathwise floor in EAS20. On a fixed diagonal the
weight is an actual compensated-count martingale, and its variance
is at most `||f||_2^2/(kappa_R q_j)`. Multiplication by the TRUE bin
mass q_j before summation gives EAS21, because `sum sqrt(q_j)` is
finite. This is a joint TV bound retaining the physical phase,
initial tag and revealed bin; it does not assume independence of a
future endpoint from a source count.

The aggregate weight is exactly

    1+kappa_R^(-1) int f(dN_all-a_all dt),

where the aggregate count has rate at most kappa_R. Thus the actual
local-moment/output-cutoff argument applies to the aggregate and
controls the sum of absolute physical fluxes of its positive bins.
For these full-tail marks, the needed extension is LHP's sub-sigma
source-moment argument with the upper rate bound, not the compact-
increment shortcut in SSR. Conditional future moment estimates are
applied at true postsource states; predictable compensation uses
the actual incoming rate. This requires no source-state regularity.

At a positive copy floor, the uniform copy scores also bound the
phase current by the total positive bin mass. Hence countable sums
and spatial output cutoffs are justified before the fine-copy face
is taken. The ordinary dummy bin is independent, but the actual
descendant bin is not claimed to be so.

Inside a bin, the exact directed source is `q_j f(g_j-m_j)` with
the TRUE incoming rate-weighted partner. Its spatial projection
vanishes tag by tag. SLC's error-square identity proves EAS22 and
the finite positive log clock after summing the bins. The negative
square retains BOTH the literal birth risk and its refit against
the actual cohort posterior, exactly as in EAS23.

Perspective Lipschitz continuity compares the actual revealed
information with the ordinary independently labelled information
at all four faces. It also bounds the extra reveal information by
twice the joint TV discrepancy. These are complete SIGNED current
comparisons. DRS's outer-radius switching uses the same ordinary
independently labelled reference and the geometric `R^(sigma/2)`
error; its interface TV series is therefore summable. No positive
current part or normalized tensor is transferred by that argument.

## 8. Supported conclusion and preserved limitations

EAS supplies a true positive scalar source containing the exact
annular segment flux, with a controlled central cusp, a uniform
revealed-bin normalized birth-current integral, and a paid actual
variable-rate cohort reveal. Its algebra works for every
`0<sigma<2`, arbitrary finite priors, and retained row histories.

The score proof fixes a literal birth density. A positive-age
descendant need not preserve it. The birth tensor uses the ordinary
incoming prior, while the current uses the actual weighted prior;
their source square and refit remain distinct. Revealing the annulus
also changes the posterior, so EAS17 is not a hidden-mixture bound.
Finally the scalar radial derivative proof does not extend to an
arbitrary angular row in dimensions greater than one. None of these
remaining obligations is bypassed in the audited candidate.
