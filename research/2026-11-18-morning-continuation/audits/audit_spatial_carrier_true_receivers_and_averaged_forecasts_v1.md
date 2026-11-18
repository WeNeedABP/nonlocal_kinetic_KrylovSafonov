# Review of forecast projection from a true receiving-velocity fiber

18 November 2026. Independent written review by /root/audit_geometry.

~~~text
CANDIDATE_VERSION: RFA29 v1, de2bea7f7df52b206ec93a50a4aa3ecf7dcd4dbd
VERDICT: NO_GAP_FOUND for (2), (4), (5) and (6); scope qualification for section 4
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent Fourier, localization and Duhamel reconstruction
~~~

**SCOPE_CHECKED_AND_NOT_CHECKED.** The forecast and response estimates apply to the marked population \(b_s(x,v)m_s(dx)\,dv\), with its bounded velocity support, age-independent multiplier and stipulated spatial mass bounds. Every physical mark is included in the linear forcing. Its subsequent propagation in (5) is the specified constant-row reference. This supplies spatial Sobolev regularity of those projections. The [unrestricted classical target](../../../docs/research/TARGET.md) remains open. [Candidate path](../notes/geometry_spatial_carrier_true_receivers_and_averaged_forecasts.md)

## MOST_FRAGILE_STEP_RECONSTRUCTED

Fix \(s\) and take \(\widehat f(\xi)=\int e^{-ix\cdot\xi}f(x)dx\). At a true physical jump the position is unchanged. Conditioning a bounded compactly supported receiving-velocity subchannel on its sender position gives the displayed dominated fiber \(m_s(dx)dv\). This is an original marked poststate. With \(B_s(x,k)=\int e^{-ik\cdot v}b_s(x,v)dv\), the forecast transform is \(\int e^{-i\xi\cdot x}B_s(x,h\xi)m_s(dx)\). In \(k=h\xi,\ \ell=1/h\) the joint Jacobian is \(d\xi\,dh=\ell^{d-2}dk\,|d\ell|\). On the shell \(|k|\asymp Nb\), \(\ell^{d-2}\le C b^{2-d}\). Writing \(e=k/|k|\), \(\tau=|k|\ell\) gives an extra factor \(1/|k|\le C/(Nb)\) and \(|\tau|\asymp N\).

Gaussian majorization of the \(\tau\)-interval gives the positive kernel \(CN e^{-cN^2|e\cdot(x-x')|^2}\). A dyadic slab sum and (1) bound its row mass by \(C C_F N^{1-\beta}\). Slabs larger than unit width may also be covered by unit intervals before applying Gaussian decay. Schur's test applies to arbitrary complex \(B_s(x,k)\). Finally
\(\int |B_s(x,k)|^2dk=(2\pi)^d\int|b_s(x,v)|^2dv\), with the spatial measure independent of \(k\). The complete factor is \(b^{2-d}(Nb)^{-1}N^{1-\beta}=b^{1-d}N^{-\beta}\), as in (2). This change of variables requires the same \(b_s\) for all ages in the slab. PTC5 gives (1) for the spatial marginal of the actual predictable process on a positive elapsed-time strip by using the unit spatial projection and zero velocity projection.

## Shrinking-age localization and reassembly

Under (3), the intersection of a side-\(b\) cube with a slab of width \(a\le b\) takes \(O((1+b/a)^{d-1})\) radius-\(O(a)\) balls. Thus its mass is at most \(C b^{d-1}a^{1-\kappa}\); for larger \(a\) use the whole cube. Total mass supplies the harmless fixed-horizon extension for radii above one. The preceding Schur proof applies to the restricted finite measure itself, so the factor \(b^{d-1}\) cancels \(b^{1-d}\) without dividing by the mass of a cube.

A cube forecast is supported within distance \(2Bb\) of its cube. After shell localization only a bounded number of neighboring sender cubes contribute without a tail loss at each output cube. Bounded overlap controls the sum of their squared estimates. For distant cubes the Schwartz convolution kernel is restricted to \(|x|\ge b\) with \(L^1\) norm \(C_L(Nb)^{-L}\). The sum of the unsigned forecast densities has \(L^1\le C\) and \(L^\infty\le C b^{-\kappa}\). Thus the integrated squared tail is at most \(C_L b^{1-\kappa}(Nb)^{-2L}\le C_L N^{-(1-\kappa)}\) for \(Nb\ge1,\ 2L\ge1-\kappa\). This proves (4). For \(h\le N^{-1}\), the pushed total variation of a spatial ball of radius \(a\ge1/N\) is bounded by \(C a^{d-\kappa}\) because the forecast shift is at most \(B/N\). Dyadic summation of a Schwartz shell kernel then gives \(L^\infty\le C N^\kappa\), and \(L^1\le C\) gives the required \(L^2\le C N^{\kappa/2}\).

## Full mark multiplier and Sobolev exponent

For the constant reference with velocity generator \(cL_1\), the spatial backward character is \(e^{-i\xi\cdot(x+hv)}\exp[-c b_{d,\sigma}|\xi|^\sigma h^{1+\sigma}/(1+\sigma)]\). The symmetric pair at one sender supplies \(\cos(h\xi\cdot w)-1\). Consequently (5) has the stated frequency, damping and mark weight, even for a measurable mark-dependent multiplier fixed before \(h\). On an age slab Minkowski in \(w\) costs \(\int\min((Nb|w|)^2,1)d\nu=C(Nb)^\sigma\), and age Cauchy–Schwarz contributes \(b^{1/2}\), with \(dt\,dh=ds\,dh\). Combining with (4) gives (7). At \(b_N=N^{-\sigma/(1+\sigma)}\) the power reduces to
\[
 N^{\sigma-\beta/2}b_N^{\sigma+1/2}
     =N^{-\{1/(1+\sigma)-\kappa\}/2}.
\]
The small slabs sum geometrically, the large ones have exponential damping, and the region \(h\le N^{-1}\) costs at most \(C N^{-1+\kappa/2}\). The strict Sobolev slack gives summation in square mean and permits passage from finite physical annuli to the full mark integral. The near-full-dimensional ball premise at small contrast follows from AFC29's upper estimate, which is uniform in the target center.

**ISSUES.** Section 4's phrase “a controlled change of any spatial decoder” needs its observable and integration class specified. The displayed \(L^2\) estimate controls signed pairings of the density change with \(L^2\) tests, including bounded tests restricted to a finite-volume output region. On all of \(\mathbb R^d\) this use requires a dual integrability or tail argument. It also gives no upper bound on the mean squared change of the same arbitrary decoder under a noise increment. For example, on a smooth positive density a bounded indicator alternating on intervals much smaller than the blur can flip with order-one probability even as the blurred density approaches the original density. This observation affects the informal decoder interpretation, not the displayed Fourier and Sobolev estimates. The author was notified.

**SOURCE_AND_HYPOTHESIS_CHECKS.** I checked PTC (b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, matched review e186a2682c2534d91c2c9efce5d7206a1a6d5408), PFC v2 (39a3baa2c6322da24ab522acdcb4b3312ed6f5dc, version-specific review binding 301f687a9569ee6921a283cde868814e624f97db), PFG (d9c20641f954d9f09db3ab0d8a59f59c09aaf368), and AFC29 v1 (fae165fd714f52d8d4cb898bc92b0e88570ebd97). PFC has a different carrier orientation. No ordinary evolved sender density or continuation under the rough law is implied by the linear map in (5). This is a written mathematical review.
