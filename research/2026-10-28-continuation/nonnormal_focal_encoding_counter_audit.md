# Independent audit of the nilpotent focal encoding

Date: 2026-10-28. Auditor: `/root/counter_new`.
Source read in full: `nonnormal_focal_nilpotent_encoding.md`, blob
`deafb636cca9f0364ae44874246b813cfcda5e7c`.
Verdict: **NO_GAP_FOUND** in the stated exact algebra and conditional
compact classical-solution reduction. No general Borel approximation
or unrestricted nonnormal Holder theorem follows.

Direct substitution verifies both recovered coordinates:

    z1/N = v2+(x1-t v1)/N,
    z2+(t/N)z1 = x2+(t x1-t^2 v1)/N.

The t v2 terms cancel exactly. Thus their base error is O(1/N) on
the stated fixed compact cylinder. This is convergence of arguments;
it alone would not give convergence of an arbitrary Borel coefficient,
and the source explicitly disclaims that inference.

For w2 nonzero, substituting w1=|w2|u gives the marginal stable-kernel
identity with the displayed positive finite c_sigma. The amplitude is
even in w2, so the two-dimensional lifted kernel is increment-even;
its ellipticity constants are exactly lambda/c_sigma and
Lambda/c_sigma. Symmetric baseline values on the measure-zero plane
w2=0 preserve this property and do not affect the generator.

Since the lifted function is independent of x1,v1, its transport is
the original one-dimensional transport and its symmetric velocity
second difference depends only on w2. Integrating that absolutely
integrable centered expression in w1 gives exactly the claimed lifted
operator; there is no principal-value Fubini exchange of an uncentered
first difference.

Uniform base Lipschitz continuity of the amplitude gives an O(1/N)
factor, with its fixed Lipschitz norm included in the constant. The
small-w2 integral is finite using the local enlarged Hessian norm and
the exponent 2-sigma>0. The complementary integral is finite using
the global bound on u and sigma>0. The local base region must include
the perturbed arguments for sufficiently large N, as provided by the
compact-interior setting; an estimate on a larger compact cylinder can
be used before rescaling. No bound on derivatives of exterior data is
required for the tail estimate.

Under a hypothetical Holder estimate uniform over all nonnormal focal
matrices, the lifted source norm is bounded by the original source norm
plus this vanishing residual. The estimate is applied for each fixed u
and fixed base-Lipschitz coefficient and then N tends to infinity. Its
uniform constant therefore loses dependence on both that Lipschitz norm
and the individual compact Hessian bound. Restriction to x1=v1=0 gives
the indicated lower-dimensional compact-cylinder estimate.

The compact classical regularity and base-Lipschitz premises remain
essential to this argument. Extending the implication to arbitrary
measurable base dependence or to an exhaustion without paid boundary
residuals would require another argument, which the source does not
claim.
