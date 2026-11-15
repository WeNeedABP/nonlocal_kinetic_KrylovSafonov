# Audit of the full-class inverse residual and threshold factor exclusion

Date: 2026-11-15 UTC. Reviewer: `/root/independent_route`.

Candidate IRC v2:
`../notes/lag_inverse_residual_selector_for_the_full_class_and_its_threshold_kernel.md`,
Git blob `6698f95d5c35eca629ea0759ba9c3b10654b0d02`.
Implementation:
`../code/lag_full_cauchy_inverse_residual_certificate.py`,
Git blob `7cc77cbaf9e5bb08ba9429445855c837db9fee0f`.
Inherited FRC backend: `f82b53607d2d8549cc31904563852b8c3db4ddef`,
independently checked in this reviewer's FRC audit
`6eb00527afbd1ef0145e4bf0f5589bc39e2971d7`.

**Verdict: CHECKED / NO_GAP_FOUND in the corrected v2 statement,
implementation, exact moving-threshold example, and recorded numerical
enclosures.** This is an inverse-source test for explicit smooth
functions, not a target counterexample or an evolution approximation.

The reviewer read all of IRC v1/v2 and the complete implementation,
independently reconstructed the scalar selection and Hilbert exclusion,
and reran the tests and both complete calibration certificates. The
reachable-interval idea had been supplied jointly by the parent and
author; the reviewer was not a coauthor. This is not formal verification.

## Correction required and resolved during review

Version 1 allowed any positive spatial period while reporting the
maximum over its ENTIRE spatial-period grid as a lower bound for
the source norm on the target x interval (-1,1). This can be false
when the period exceeds two, because some sampled phases need not
occur in that interval. The whole-period UPPER bound was unaffected.

Version 2 restricts the two-sided inverse certificate to 0<L_x<=2,
states this condition in IRC16, and rejects larger periods in code.
For L_x<2 every phase has an interior representative. At L_x=2 the
possible boundary phase is paid by continuity and the limiting
essential supremum. The underlying selector and mark identities
require no such restriction. All saved period-one calibrations are
unchanged. The v1 bytes are preserved as specified by the author.

## Exact selection and complete mark normalization

For fixed bands, independently varying q_b in [c-d,c+d] produces
the Minkowski sum of scalar intervals, hence exactly the centered
interval with radius d sum_b |L_b f|. The clipped scalar selector
attains its closest point to Tf, including zero radius and d=0.

For the full class, original increment evenness permits replacing
the increment by D_w f=(f(v+w)+f(v-w))/2-f(v). The same scalar
argument gives radius d integral |D_w f|nu_0, with endpoints
attained by the signed centered-difference selector. It is a single
measurable sending row with the original ellipticity and evenness
at EVERY mark. The explicit f remains classical, and the source is
its exact residual; smoothness of this selected coefficient is not
required by the authoritative target.

The Fourier identity is
D_w f=-2 sin^2(theta/2)P_z(theta). With both signs of w included,
the normalized folded density is (1/pi)J_R(w), and dw=(R/pi)dtheta.
The factors cancel to give exactly

    A=(1/R) integral_0^pi |P_z(theta)|dtheta,
    L_0 f=-(1/R) integral_0^pi P_z(theta)dtheta.

No factor two, pi, or small-mark interval is missing. Reality of P
follows by conjugate pairing after evaluation of the spatial modes.
The antiderivative, sign-certified cells, and ambiguous-cell bounds
are valid even at multiple roots and for the zero polynomial.
Coefficient intervals introduce conservative dependence but no
incorrect sign inference. The finite-band lower approximation is
monotone under refinement; its cell-mean proof gives precisely the
stated pi L h/(3R) error bound.

## Source norm and arithmetic

The full Cauchy multiplier bounds A[g] by K(g). The reverse triangle
inequality under the full mark integral then bounds the variation of
A[f] by K of each relevant derivative. For B=B_0+v f_x, differentiation
on |v|<=1 gives exactly the three constants IRC15; in particular the
v derivative retains the additional f_x term. Absolute value and
positive part have Lipschitz constant one, so this calculation does
not differentiate across the selector's moving zero set.

The midpoint remainder has the correct half-grid widths in time and
space and width 1/n_v in velocity. The corrected chart condition pays
the lower bound. The source H is continuous, which justifies both
point evaluation and the essential-norm statement even when the
selected q has mark-boundary discontinuities.

The integer cosine range includes all interior integer extrema of
cos(pi r), including intervals crossing a period boundary. Its full-
period case, sign-certified antiderivative, absolute lower bound and
length-times-range upper bound are correct. Adaptive subdivision
maintains a partition and adds directed cell bounds. Failure to reach
the requested tolerance leaves a wider valid enclosure and is reported.
The scalar positive-part enclosure uses the upper radius for its lower
bound and the lower radius for its upper bound, in the correct order.
All frequency/time algebra uses the already checked FRC backend.

## The moving threshold is outside every bounded Hilbert factorization

For f=-3cos(phi)+cos(2phi), the exact mark polynomial is
2cos(2phi)[cos(theta)-r(v)], with r=3cos(phi)/(2cos(2phi))-1.
The displayed derivative of r is positive on the chosen interval.
Its image contains (2/3,3/4). The inequality
J(r)<=2+pi r<2pi r there proves saturation xi=-1, including its sign.
Thus q_*=2+sign(cos(theta)-r) has values one and three as claimed.

The two smooth changes of variables have nonzero derivative on a
smaller interior square, so an a.e. factorization would give one for
1_(y>r). The ordered shrinking intervals really have all y in J_m
above all r in I_n exactly when n>=m. Their normalized Bochner
averages retain the uniform factor bounds and satisfy the triangular
matrix identity by Fubini, regardless of null modifications.

For weak subsequences b_(n_j)->b and c_(m_l)->c, first fixing n_j
and sending l to infinity gives <b_(n_j),c>=0, hence <b,c>=0.
Reversing the order gives <b,c_(m_l)>=1, hence <b,c>=1. This is a
valid Hilbert weak-compactness contradiction. Additional time/space
variables in HHC are removed by Fubini at a good section; subtraction
of the constant adds only one bounded Hilbert coordinate. The example
therefore genuinely leaves HHC even for jointly a.e. representations.
It remains a smooth-profile coefficient-class example, with a finite
source and no target violation.

## Material calibrations checked

I reran the self-test, including the new rejection of periods above
two, and independently recomputed the full-class and one-band
certificates. Every recomputed field agrees with the saved result.
The exact central formulas are A(0)=sqrt(3)/2+pi/12 and
|h_*(0)|=5pi/12-sqrt(3)/2. Over the whole target velocity interval,
L_0 f is positive and increasing with |v|, and at |v|=1 the mark
polynomial has one sign. This independently verifies the common
global optimum 3pi/(4sqrt(2)), enclosed by the reported bounds.

Exact material bindings:

- Self-test: `420cadb1af1aef6443806325721966a52f7be022`.
- Full-class input/result:
  `562c5b008cb08c6bd87406bdda6b3f927136829b` /
  `654fc743042f6120f658afc5c250d9552f68b17e`.
- One-band input/result:
  `f4be2e08653af30ace20810d7323830feecce31e` /
  `4dee5ee884e9800fe6a5c93eb229eb2274b08369`.

I also exercised the corrected endpoint period L_x=2 on the exact
profile f=t sin(pi x), for which A=0 and
h=sin(pi x)+pi t v cos(pi x). The certificate includes the actual
transport remainder in its lower/upper source grid bounds. This is
a consistency check; the analytic estimates above justify its scope.

The accepted result supplies a full-mark, full-class admissible row
and source for each explicitly defined profile, with a rigorous
two-sided residual test. A low pointwise residual does not replace
the complete source supremum, and a finite certificate does not
establish the target's fixed-tuple/every-exponent failure criterion.
