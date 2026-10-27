# Independent audit of the angular plateau and joint Levy coupling

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.

Scope and versions:

- SGP6 in `stationary_subcritical_growth_profile_20261027a.md`, frozen
  full-file hash `ad2e9f7acd80e449437e3c916ad7cbb281095bea`, contributed
  by `/root/viscosity_approximation`. The reviewer authored SGP1--SGP5
  and later SGP7, so this is an independent check of SGP6 only.
- `full_dimensional_elliptic_levy_coupling_20261027a.md`, hash
  `d08f3a4dc47100278b2c31325b494b0ec6406fbe`, authored by
  `/root/direct_hitting`.

Verdict: **NO_GAP_FOUND in the stated auxiliary scopes.** Neither note
settles the exact all-order kinetic Holder target. The following records
the proof reconstruction and its limits, rather than relying on the
author's verification labels.

## A. Fixed angular plateau, exact contrast, and classical implication

Fix d=2, sigma in (0,2), beta_0=min(1/2,sigma/2), and the fixed even
angular plateau psi of SGP6. For V_beta(v)=|v|^beta psi(v/|v|), the
uniform annular Hessian bound follows directly from the fixed smooth
angular derivatives and beta in (0,beta_0]. The local centered integral
is bounded by H times the integral of r^(1-sigma). The far bound
4+2r^beta is valid because beta<1. Its radial integral is uniform since
beta_0<sigma. Thus both positive and negative increment integrals have
one beta-independent finite upper bound A_psi on |v|=1.

For w in B_1(8e_1), the coordinates of both receivers v+w and v-w obey
|coordinate 1|>=6 and |coordinate 2|<=2. Their normalized difference of
squares is therefore at least (36-4)/(36+4)=4/5. Both angular factors are
exactly +1 and both radii are >=6. Since V_beta(v)<=1, the centered
difference is >=2(6^beta-1)>=2 beta log 6. The opposite jump ball
B_1(8e_2) supplies the negative inequality using V_beta(v)>=-1.
Each ball has area pi, and |w|<=9. Hence each sign integral is at least
2 pi log(6) 9^(-2-sigma) beta, exactly as claimed.

Homogeneity extends the ratio bound to every v!=0. If I_+,I_->0,
choosing the positive-increment coefficient max(1,I_-/I_+) and the
negative-increment coefficient max(1,I_+/I_-) gives cancellation
a I_+-b I_-=0. Both coefficients lie in [1,A_psi/(c_sigma beta)].
The centered difference is even in w, so the realizing coefficient is
increment-even. The integrals, sign sets, and ratios are measurable.
There is no base-velocity regularity or source-receiver symmetry claim.

At zero, values at opposite positive-axis points sum to 2r^beta and
values at opposite negative-axis points sum to -2r^beta. A smooth test
touching at zero has paired sum O(r^2). Since beta<2, neither an upper
nor a lower test is possible. Thus the Pucci viscosity conditions there
are vacuous, while away from zero they follow from the exact classical
equation and admissible kernel. No undefined PV at zero is evaluated.

The passage to an obstruction in the original *bounded classical* class
uses an essential extra ingredient, TVA. Take a fixed smooth radial
cutoff equal to one on a ball containing B_1, and multiply V_beta by it.
This changes only far receivers for every base point in B_1. The error
is bounded by the integrable stable tail r^(beta-sigma-1), uniformly in
the base point. The clipped function is bounded and continuous and
satisfies a viscosity sandwich with finite uniform H on B_1. At zero
there are still no tests. TVA supplies uniformly bounded classical
approximants with a uniformly bounded source and local uniform limit
equal to the clipped profile.

To obtain physical kernel bounds [lambda,lambda Gamma] under the
repository convention with a (2-sigma) normalized factor, apply TVA at
normalized interval [lambda/(2-sigma),lambda Gamma/(2-sigma)]. Multiplying
the exact homogeneous equation by this fixed scalar changes neither its
zero residual nor its sign realization. A uniform original C^gamma
estimate for gamma>beta would pass to this locally uniform limit, which
is impossible along the positive velocity axis at zero. Thus the
admissible exponent ceiling C_sigma/Gamma for sufficiently large Gamma
is justified. It neither gives beta->0 at one fixed contrast nor rules
out a smaller positive exponent there.

## B. Exact full-dimensional Levy coupling

The isotropic baseline J_0=a(|w_1|^2+|w_2|^2)^(-(2d+sigma)/2) has
marginals (lambda/2)|w_i|^(-d-sigma), by scaling the integrated variable.
The residual marginal densities m_i are between ell=lambda/2 and
U=Lambda-lambda/2 times the stable density. Their radial tail functions
T_i(r) are continuous and strictly decreasing from infinity to zero.

For 0<a<b<infinity, the inverse image of [a,b) under T_i(|w|) is an
annulus of residual mass b-a. Its endpoint spheres have zero mass.
Consequently the bin E_(i,n) has mass 2^n. In the matched-bin product
sum, integration in the second variable gives exactly m_1(w_1), since
there is exactly one active bin for each nonzero first variable; the
opposite marginal follows identically. Tonelli applies to the
nonnegative summands even though the total masses are infinite. Values
on the coordinate axes are irrelevant null sets.

The tail bounds A_ell r^(-sigma)<=T_i(r)<=A_U r^(-sigma) imply comparable
radii on every matched bin, with ratio at most
R=(2A_U/A_ell)^(1/sigma). They also imply
2^(-n)<=(2/A_ell)|w_1|^sigma. Therefore the residual density is at most
(2U^2/A_ell)|w_1|^(-d)|w_2|^(-d-sigma). Each radius is at least
|(w_1,w_2)|/sqrt(1+R^2), so this has precisely the claimed full 2d
stable upper bound. The reserved isotropic baseline supplies the full
lower bound. The resulting density satisfies the Levy integrability
condition and is even in each coordinate separately.

Parameter integration makes (q,r)->T_i(q,r) jointly measurable. Each
bin indicator and the countable product sum is then jointly measurable;
the identical argument works with a predictable sigma-field in q.
There is no hidden inverse-map selection. Almost-everywhere input
versions can be changed on their measurable bad sets to an admissible
even representative before applying the construction.

For separable G(v,u)=phi_1(v)-phi_2(u), its joint centered difference is
the difference of the two individual centered differences. The exact
marginals and Fubini then give the desired generator identity. The
absolute integrability needed for Fubini follows by first integrating
the absolute centered difference of each phi against its own marginal.
This also extends to local C^2 functions with stable-integrable tails.

The warning about cutoffs is necessary and correct: equality is for
the absolutely convergent centered integrals or their limits, not for
distinct finite-radius joint and coordinate cutoffs. Likewise, separate
viscosity patches retain separability, while a general joint-ball patch
does not automatically do so. The note appropriately leaves that latter
operation for an additional argument.

This coupling supplies full ellipticity in pair velocity. It supplies
neither contraction of a kinetic distance nor spacetime occupation or
spatial contact localization. The stated scope preserves those remaining
obligations.
