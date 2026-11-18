# Review of the two focal-ball exponents at every stable order

18 November 2026. Independent written review by /root/audit_geometry.

~~~text
CANDIDATE_VERSION: AFC29 v1, fae165fd714f52d8d4cb898bc92b0e88570ebd97
VERDICT: NO_GAP_FOUND
REVIEW_MODE_AND_ACTUAL_PROVENANCE: frozen-text review and independent reconstruction
~~~

**SCOPE_CHECKED_AND_NOT_CHECKED.** I checked (1) for the stated existing predictable, increment-even kinetic laws and (2) for the two constructed deterministic rows. The fixed compact on the lower bounds is independent of target radius. The exponent slopes may depend on \(d,\sigma\). Other constants can deteriorate with contrast and the specified geometry. The exponent comparisons concern single-center ball probabilities. The [classical Hölder target](../../../docs/research/TARGET.md) remains open. [Frozen candidate](../notes/geometry_all_order_focal_ball_exponents_and_contrast.md)

## Profile and generator

For \(p=\sigma/2\), the subordinator normalized by \(E e^{-zS}=e^{-z^p}\) gives the probability density \(P\) with Fourier transform \(e^{-|\xi|^\sigma}\) in the convention \(\widehat f(\xi)=\int e^{-i\xi\cdot x}f(x)dx\). The negative-moment identity justifies Gaussian differentiation on compacts. The Laplace-transform upper tail is \(O(L^{-p})\). One point in \([L,2L]\), none elsewhere above \(L\), and an independent small-point sum at most \(L\) give the matching lower mass on \([L,3L]\). At \(|z|=b\) use \(L=b^2\) for the lower bound. For each of the first two derivatives the dyadic regions below \(S=b^2\) have a summable Gaussian factor \(e^{-2^k/8}\). These give (4), including \(D=d+\sigma\).

The isotropic generator has symbol \(-b_{d,\sigma}|\xi|^\sigma\). Differentiating \(t^{-d/\sigma}P(\cdot/t^{1/\sigma})\) at \(t=1\) gives (5), including \(1/\sigma\). For \(|z|=b\gg1\), the local paired Hessian integral costs \(C b^{-D-2} b^{2-\sigma}\). On the complementary marks both arriving terms integrate to at most \(C b^{-D}\int P\) and the departing term costs \(C b^{-\sigma}P(z)\). This proves (6) with the absolute row bound and yields the two margins \(eP\) upon changing \(d\) by \(\pm C_1 e/m\).

The forecast \(Y_l=X_l+(T-l+u)V_l-y\) has no transport drift. Its rescaled generator and the sign of the dilation are as displayed. The fixed-radius terminal interval has operational length \(1/A\) for every \(u\). The upper estimate follows by relative-generator Gronwall and \(P\) bounded below on the unit ball. It is uniform in \(y\) and the initial phase because its only initial profile factor is at most \(\sup P\). On the same operational interval the conditional entrance into the unit ball from any \(z\) pays \(c\langle z\rangle^{-D}\). The indicated compact gate and finite landing intensity give this probability by first-mark compensation before imposing postmark stability.

## MOST_FRAGILE_STEP_RECONSTRUCTED

The commutator before multiplication by the row is the paired form of \(P(z+w)(\chi(z+w)-\chi(z))\). On \(|w|\le\langle z\rangle/4\), the derivative estimates for \(P,\chi\) and the mean value theorem bound its Hessian by \(C\kappa P(z)\langle z\rangle^{-2}\). The linear term cancels at this same source. On the exterior any negative increment of \(\chi\) occurs farther from the origin, so \(P(z+w)\le P(z)\) there. Its cost is bounded by \(C\Lambda\kappa P(z)\int_{|w|>\langle z\rangle/4}\log(1+|w|/\langle z\rangle)\,d\nu\), which is \(O(\Lambda\kappa P(z))\). For \(|z|\ge M\), arrivals to \(B_1\) contribute at least \(c\lambda(1-\chi(z))P(z)\). They are disjoint from the negative marks. Adding \(Pz\cdot\nabla\chi\) costs \(O(\kappa P)\). Thus (8) pays the cutoff everywhere. Where \(\chi\ge1/2\) use the retained positive margin of the original test. Elsewhere use the positive receiving component. A fixed small \(\kappa>0\) works at fixed strict contrast.

Increasing the uncut lower exponent by \(\eta>0\) pays each dyadic velocity trim using the core-entrance floor on this compact support. The dyadic radius ratios for \(0\le u\le u_0\) stay in a compact subset of \((0,1)\), and the physical excursions form a summable geometric series. These are the hypotheses actually used in SFB29 and FEF29. This gives the lower bound on a single fixed compact path box, including for the thick-row exponent.

## Sharp examples, endpoints and version scope

For the two constructed rows, a fixed large annulus gives strictly negative curvature on any compact sender set, and large senders have positive arrivals near the origin with mass comparable to \(P(z)\). After smoothing the sign, the gain or loss is at least \(ceP\), since \(\chi_0\) vanishes near zero. Lowering the plus-row dilation exponent by \(2c_2\eta\) retains a positive margin for the compact cutoff. The terminal exponent after trimming is \(d-c_2\eta\). Raising the minus-row exponent by \(c_2\eta\) retains the negative supermartingale sign for the upper bound. These rows remain within the same original ellipticity bounds in every dimension.

On any closed substrip before \(T\), their physical nonconstant marks have a positive lower cutoff. A state-independent compensated small process and a finite sequence of accepted proposals give the genuine law there. Evenness cancels the annular drift. Concatenate to \(T\), where the large-mark count is almost surely finite and the small compensated martingale has finite total second moment. Setting \(V_T=V_{T-}\) therefore gives the required terminal law. The examples and the universal exponents give bounds proportional to relative contrast on both sides of \(d\) as \(\eta\downarrow0\).

**ISSUES.** No material gap in (1)–(2). At zero contrast the exact translated stable forecast density is conditional on the initial phase. For a random initial phase the unconditional density is the corresponding mixture. The compact-path argument is made at each fixed strict contrast.

**SOURCE_AND_HYPOTHESIS_CHECKS.** SFB29 v1 (f59f3ef98ad76cebb2c74072f73eb5d89923dd6e), FEF29 v1 (b195755a5ba85d219d70d19528dd701c0a9de40b) and FPH29 v1 (a61c161df3d0b22348ac1b73eff9ec08163f7774) were previously reviewed by this reviewer. The new all-order profile, logarithmic cutoff commutator and the two signed rows were checked from the frozen AFC text. This is a written mathematical review.
