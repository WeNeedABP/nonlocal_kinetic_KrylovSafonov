# Independent audit of BHC38 and FSR38

Date: 24 November 2026 UTC. Auditor: `/root`.

CANDIDATE_VERSION:

- BHC38, `../notes/reserve_binary_high_response_cross_color_joint.md`,
  `0eaa652c48043ef72b0ef78a835059e8ed78bd8a`.
- FSR38, `../notes/reserve_finite_shift_one_sided_receiving_credit.md`,
  `a1448e6a526cc5ac742a0b7d36022bf93183548a`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent full written reconstruction
by the root of a collaborating analyst's two notes. The root communicated
the broader simplex research question but did not supply these proofs.
This is ordinary written scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: checked the exact binary joint allocation,
its physical-noise moment bound, the scalar finite-shift inequality, exact
constant-row disintegration and one-sided canonical-source energy. No
source-dependent rough-row positivity, amplified Fisher reserve, complete
native-history closure or target theorem is checked or inferred.

VERDICT: NO_GAP_FOUND in the stated auxiliary scopes.

## BHC38 reconstruction

With t=c s, the binary source equation becomes
a=t^(m-1)B=1+k(1-t). The maximum principle gives t<=1 on each active
class. QPW's normalization yields Z=k sum int(1-t), and Q_i<=M per
slot implies Z<=M. Markov's inequality therefore gives H3 with its
exact denominator k(1-b).

Integrating H4 first in the base source gives the original Euler joint;
integrating in the colored source gives P R_i^p times the original base
posterior. The base-source marginal is exactly J_i mu, bounded by mu.
On the event that the base source has the same color and t<=b this
pays H3 once, because the two color classes are disjoint. On t>b the
base posterior mass is at most R_i/b^m. Multiplication by the source
t^m<=a^m and R_i^(p-1) leaves R_i^p<=1. This proves H5.

For H6 apply Holder to t^(m-1) exp(lambda p|xi|^2) in the ORIGINAL
base posterior, with exponents m/(m-1),m. Multiplication by R_i^(p-1)
leaves R_i^(p/2)<=1. Concavity with exponent p/2 then gives precisely
M(1-4lambda)^(-np/4), using the genuine Gaussian moment. There is a
factor at most two when summing slots; it is absorbed in the displayed
dimension-dependent constant of H8. For H7 the same-color restriction
counts each base source once. Jensen on an event of actual mass delta
then gives the entropy-moment bound delta log(CM/delta). The continuous
zero-mass case and the use of the physical projection are legitimate.
The O(log k/k) error is explicitly retained and is not called O(p).

## FSR38 reconstruction

The unpenalized scalar function has unique minimum T=t^(-1/(m-1)).
When T<=1, its penalized minimum lies between T and 1, because the
Euler equation is t theta^(m-1)+a theta=1+a. On that interval its
second derivative is at least 2(m-1)/T. Completing the two quadratics
gives exactly

    F_a-F_0 >= a(m-1)/(m-1+a T) (1-T)^2.

Replacing T in the denominator by 1 only weakens this positive bound.
For T>1 nonnegativity of the added penalty gives F_a>=F_0; the proof
does not claim a false symmetric quadratic credit in that regime.

At a nonzero source, put a=K0/chi and multiply by C=chi s^2. This
produces the coefficient K0 s^2 (m-1)chi/((m-1)chi+K0) in F6.
The integrated J increment equals int C(A_h-1) under the original
prior by the exact BRH convolution identity. Thus the remaining free
term is precisely Bcal(h). This is an additive allocation in a single
minimization inequality; it neither duplicates the receiver square nor
the covariance copy. The identity is global and constant-row only.

For binary native sources, chi=k(1/s-1)>=1. If k<=c0/p, the lower
bound on the rational coefficient in F8 follows directly. The same
maximum principle holds for the unit-feature canonical extension at
every phase: B>=c^(m-2), and the defining scalar map evaluated at
1/c is at least one. Its logarithmic response is
1/(m-1+k/chi), no larger than 1/(m-1). Integration between any two
positive B values proves F10 with the correct direction. Consequently
F11 is a full-mark, one-sided positive source-shrink energy, with its
already-declared native-energy payment kept separately.

The phrase 'a wholly zero slot has zero current' in FSR refers to the
analytic optimized-s free/regularized relaxation being considered.
For the original QSE functional, an absent slot can still have the
off-prior Euler receiving value (k+1)v'^2 and a positive incoming birth;
that term is not negative and is not discarded in a target identity.
This convention is consistent with the source's explicit QRR lower
relaxation and does not license identifying the original raw current
with zero at new colored receivers.

## Remaining obligation

The cross-color triple displacement in BHC38 has not been bounded by
the positive finite-shift shrink energy in FSR38. That comparison, its
rough-row counterpart and the full native parameter order remain open.
These two results sharpen the required analytic bridge without proving it.
