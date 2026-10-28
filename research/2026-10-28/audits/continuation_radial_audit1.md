# Scoped independent reconstruction of the Hilbert-label continuation

Date: 27 October 2026. ## Scope and verdict

I read `work/continuation_radial.md` completely and reconstructed its new
arguments against the full AE4--AE5 proof in `sources/angular_entropy.md`,
the triangular-flow commutator and scalar entropy inequalities in
`sources/scalar_entropy.md`, and the actual-process projected-occupation
and comparison interfaces in `sources/projected_hitting.md` and
`sources/conditional_holder_bridge.md`.

**Verdict: NO SUBSTANTIVE GAP FOUND in the stated classical proper-subclass
theorem, conditional on the cited established AE4 reference-kernel input
and the previously audited growth/covering/tail iteration.**

This review independently reconstructs the new Hilbert-valued variance
extension, its physical-entropy application, the actual-coefficient cutoff
closure, the examples, and the intrinsic lower bound on its structural cost.
It is a written mathematical review within the current collaboration, not
external peer review or formal verification. I did not originate the
Hilbert-label candidate. I do not assert the unrestricted original theorem.

## 1. The structural hypothesis and symmetry

The proposed hypothesis is

$$

k(t,x,v,r\theta)=\kappa(t,r,\theta)
 +\langle A(t,x,v,\theta),B(t,r,\theta)\rangle_H,

$$

with separable real Hilbert space H, strongly measurable vector factors,
`||A||<=M`, `||B||<=1`, and both the baseline and final coefficient in the
fixed admissible ellipticity interval. Physical-time dependence of the
baseline and radial vectors causes no new derivative: the auxiliary scale
evolution keeps physical time fixed. Their independence of x and v is
essential, and is stated correctly.

Only the resulting k must be even in the increment. If needed, taking all
factors from a Borel representative of each antipodal pair preserves that
coefficient and its bounds. A measurable hemisphere selector exists in every
dimension, including the two-point sphere in dimension one. Thus the radial
centered-difference formula does not require an unstated symmetry assumption
on each original factor separately.

## 2. The Hilbert posterior lemma really is dimension independent

For a fixed probability prior and a bounded Hilbert label a, Bochner
convolution is legitimate, `||q_h||<=M p_h`, and

$$

0\le R_h=\int \|q_h\|^2/p_h\le M^2.

$$

In finite dimension, summing the scalar quadratic identities gives exactly
the squared-Hilbert-norm dissipation. The operation does not spend an M²
budget on every coordinate: the sum of all coordinate variances is R_h and
is bounded by the single M². Signed coordinates are allowed because the
quadratic identity uses q²/p, not the positivity of q. A common denominator
regularization p+delta gives the usual integrated justification.

The AE4 short-jump comparison uses only positive density weights and
`||a+b||²<=2||a||²+2||b||²`. Its reference density-ratio estimate and its
randomized directional and two-shear paths therefore have precisely the
same dimension-independent constants for Hilbert labels.

The long-jump common-observation identity is Hilbert conditional variance:

$$

E\|a\|^2-E\|E[a\mid Z]\|^2
 =E\|a-E[a\mid Z]\|^2.

$$

The two-edge estimate and the overlap lower bound apply unchanged. Thus the
long-jump contribution is bounded by the same nonnegative dyadic sum of
`R_h-R_(4*2^(j*sigma)*h)`. The logarithmic telescope spends at most
`M² log A` for each scale multiplier A. Its summability is valid for every
fixed sigma>0, with permitted dependence on sigma.

For separable H, orthogonal projections of a give projections of its
posterior. Their squared difference norms increase to the full norm.
Tonelli and monotone convergence therefore prove the asserted infinite
dimensional bound. No compactness of the label range and no finite rank
are required.

## 3. Why the continuum of radial labels shares one budget

At fixed physical time and direction, after reserving c=lambda/2, the
posterior scalar coefficient is exactly

$$

b_{r,\theta,h}
 =\kappa(t,r,\theta)-c
  +\langle b^A_{\theta,h},B(t,r,\theta)\rangle_H.

$$

It remains in `[lambda/2,Lambda-lambda/2]` because it is the posterior
average of k-c. Between two receiving endpoints the baseline cancels and
the same vector B occurs at both points. Cauchy--Schwarz with `||B||<=1`
gives H8. The directional Hilbert posterior estimate then bounds the whole
radial integral, rather than estimating each radial label separately.
This is a genuinely stronger conclusion than multiplying the finite-label
estimate by a label count.

The flowed forward equation is the usual isotropic triangular commutator
with the remaining physical generator kept as a radial integral. At each
fixed positive auxiliary scale, the scalar quantity being differenced is
`S_h((k_r-c) mu_t)`. Its L1 norm and L1 velocity Hessian are bounded uniformly
in r and theta, because k is uniformly bounded. The O(r²) small-radius
bound and finite large-radius mass justify all radial integrals directly.
There is no illegitimate sum of Hilbert-coordinate generator norms.

The scalar pair inequality uses only the positive lower bound on these
posterior scalar coefficients. Its error is bounded by H8 and then the
Hilbert posterior lemma. The entropy rectangle has the same signs as
AE5: `-partial_h H=E_B<=E_M`, so integrating the physical inequality in h
and t bounds the small-scale time-integrated entropy by the initial
smoothing entropy, scale-one entropy, and `C T M²`. The former two have the
same integrable logarithmic bound as before. Convex lower semicontinuity
and approximate identity convergence give the asserted full spacetime
density and entropy bound.

## 4. Actual cutoff law and the a.e. source interface

Extending A by zero gives the admissible x,v-independent baseline outside
the equation region. Replacing k by lambda below a fixed increment cutoff
preserves the factorization: modify the baseline there and multiply B by
the indicator of the complementary radial region. Neither M nor the
ellipticity constants change.

There is an explicit process for this modified coefficient: additive
symmetric truncated-stable velocity noise below the cutoff, plus finite
Poisson proposals above it with Borel acceptance probability k/Lambda;
position is its exact integrated velocity. Recursion at the finitely many
proposals is well defined for arbitrary Borel base coefficients. Evenness
removes the finite-annulus compensation drift. All large jumps and their
exit overshoots are retained. The process has the required conditional
restart and a weak forward probability law. No existence theorem for the
untruncated rough kernel is needed.

Applying the proved entropy estimate to every deterministic start gives
absolute continuity of the actual spacetime occupation. Therefore fixed
Lebesgue-null exceptions in the source inequality have zero occupation,
including after stopping. This is precisely the missing ingredient that
would make an actual-coefficient proof invalid without either density or
an everywhere-valid extremal selection. Here it is supplied.

For a nonnegative classical supersolution g, choose the receiving-velocity
cutoff chi equal to one at all comparison centers. At those centers
`L_k(chi*g)<=L_k g`: every removed receiving value is nonnegative.
The cutoff approximation error is bounded by the displayed
`C (Lambda-lambda)||D_v²G|| epsilon^(2-sigma)` on the fixed compact
comparison region. A positive linear-time correction gives a supersolution
for the actual cutoff law. The derivative bound belongs to the individual
classical test and disappears when the cutoff tends to zero.

The entropy estimate implies projected occupation by splitting its density
at level A0, with the velocity-volume factor explicitly included. Its
constant is independent of the cutoff and of the initial point. Thus PH1,
support accessibility, restart, the classical stopped comparison, and the
already established growth/covering/tail iteration apply. Both normalized
signs use the same original coefficient; an extremal selector is neither
used nor asserted to preserve the subclass.

The factorization is closed under kinetic translations and dilations:
physical time changes only by a deterministic affine map, and radius only
by a deterministic positive factor. These preserve the x,v-independence of
kappa and B. Spatial reflection for backward transport and angular
reflection preserve the same bounds as well.

## 5. Examples and sharp obstruction to a uniform budget

All four example classes satisfy the factorization directly. In particular,
countably many active-shell coordinates define strongly measurable ell²
labels because coordinate measurability and the asserted finite ell² bound
give strong measurability in a separable Hilbert space. At most m full-size
defects at each base point give `M²<=m(Lambda-lambda)²`, even when the active
indices vary arbitrarily with the base and angle. This is not an amplitude
smallness assumption and not a finite global label count.

The hypercube lower bound is correct. For N independent sign patterns,
averaging against the signs removes any state-independent baseline and
gives `delta*N<=M*(sum||B_j||²)^(1/2)<=M*sqrt(N)`.
It allows arbitrary Hilbert dimension and baseline, so it proves an intrinsic
factorization-cost obstruction rather than merely an inefficient coordinate
choice. Realizing the finitely many signs on disjoint Borel base sets is
compatible with the original measurability assumptions.

Consequently the candidate cannot establish the unrestricted kernel theorem
with constants depending only on the original ellipticity tuple. It does
establish a coherent all-order, arbitrary-contrast, infinite-label subclass.

## 6. Minor presentation recommendations

These are precision suggestions, not substantive gaps:

1. State explicitly that the Hessian norm in the cutoff error is taken on
   the fixed compact comparison region enlarged by the small receiving
   increments; a global solution derivative bound is unnecessary.
2. Write the positive time correction as `e_epsilon*(t-t_left)` for a
   chosen left endpoint of the comparison time strip, or explain once that
   `t+1` uses the normalized strip `[-1,0]`.
3. Avoid describing the full theorem as "dimension free" without specifying
   **Hilbert-label dimension**; constants still depend on physical d.
4. In the final manuscript name the inherited constant-reference gradient
   input and the inherited growth/covering argument separately from the new
   Hilbert-valued calculation.

