# Independent audit of relative posterior variance identities

CANDIDATE_VERSION: `relative_variance.md`, Git blob `eaa5e152066349c65b8db434003c1610d70553cd`, sections RV1–RV4, inspected 2026-10-23.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent written reconstruction by the `partial_audit` worker, with inherited exact-target context. No formal proof assistant or numerical computation was used.

SCOPE_CHECKED_AND_NOT_CHECKED: RV1's finite-transition posterior identity and total-variation conversion; RV2's finite-rate density chain rule and exact dissipation; RV3's measure-valued fiber Poincaré inequality; and RV4's conditional velocity-only contraction. The infinite-activity assertion in RV2 is checked only as an implication from its expressly assumed chain rule, adjoint pairings, and integrability. RV5's quantitative kinetic observability problem, full measurable-kernel process construction, local exit treatment, and the target Hölder estimate are not proved by this audit.

VERDICT: NO_GAP_FOUND in the stated scope.

## RV1: reconstructing the posterior and normalization

Let the initial label be \(a_s=dQ_s/dP_s\). For every bounded measurable \(\varphi\), propagation by the same transition kernel gives
\[
\int\varphi(Z_t)a_s(Z_s)\,d\mathbb P
=\int\varphi\,dQ_t
=\int\varphi(Z_t)b_t(Z_t)\,d\mathbb P.
\]
Thus the conditional-expectation assertion is exact, with \(b_s=a_s\). Orthogonality of the conditional-expectation residual gives RV1.1. No ambient density is involved.

For the equal mixture, \(d\mu^1/dP=2b\) and \(d\mu^0/dP=2(1-b)\). The convention \(\|\mu^1-\mu^0\|_{\rm TV}=\tfrac12\int|d\mu^1-d\mu^0|\) therefore gives exactly \(\int|2b-1|dP\). Cauchy–Schwarz yields \(\sqrt{4R-1}\), because \(\int b\,dP=1/2\). Mutually singular starting laws have \(R_0=1/2\); a variance drop \(\delta\) consequently yields RV1.3. Necessarily \(0\le\delta\le1/4\), so its square root is defined.

## RV2: finite-rate chain rule and cancellation

If the total outgoing rate is bounded by \(M\), the forward gain and loss operators each have \(L^1\) norm at most \(M\); this uses only nonnegativity and the outgoing rate bound, not a bound on the incoming rate. Conjugation by the transport flow preserves these bounds and Lebesgue measure. The bounded time-dependent evolution is absolutely continuous in \(L^1\) along that flow. Its no-jump term is bounded below by \(e^{-Mt}p_0(x-tv,v)\), so it is positive almost everywhere for the stated positive initial density.

The two density components stay in the cone \(0\le Q\le p\). On that cone the perspective \(F(p,Q)=Q^2/p\), extended by zero at \((0,0)\), has bounded derivatives \(F_p=-b^2\) and \(F_Q=2b\) wherever \(p>0\). The absolutely continuous \(L^1\) evolution consequently admits the integrated chain rule; it does not require a uniform positive lower bound for \(p\).

After the chain rule, the decisive pointwise bracket at a jump \(v\to v'\) is
\[
2b(v)[b(v')-b(v)]-[b(v')^2-b(v)^2]
=-[b(v')-b(v)]^2.
\]
Multiplying by the *outgoing* weight \(p(v)K(v,v')\) and integrating gives precisely RV2.1–RV2.3, with no missing factor of two and no interchange symmetry assumption. Bounded labels and a finite total rate justify all pairings and Fubini steps.

The full-rate paragraph correctly retains its analytic hypotheses. Merely observing a locally quadratic small-jump ratio difference is not asserted to supply global chain-rule integrability, and weak convergence of the finite-rate laws is explicitly not used to pass the identity. The warning concerning adding a constant denominator is valid because \(L^*1\) need not vanish.

## RV3: the singular-measure issue and the constant

For every fixed \((x,v)\), Jensen with normalized Lebesgue measure on \(B_R\) gives
\[
|b(x,v)-\beta_R(x)|^2
\le |B_R|^{-1}\int_{B_R}|b(x,v)-b(x,w)|^2dw.
\]
For \(v,w\in B_R\), \(K(x,v,w)\ge\lambda(2R)^{-d-\sigma}\) except on the irrelevant diagonal. Integrating against the arbitrary conditional measure \(\pi_x\), then against \(\eta\), yields
\[
\frac{(2R)^{d+\sigma}}{\lambda|B_R|}
=\frac{2^{d+\sigma}}{\lambda|B_1|}R^\sigma
\]
as the exact constant multiplying the dissipation. This works even for atomic \(\pi_x\). Replacing the Lebesgue mean by the conditional weighted mean can only decrease the squared error.

The version caveat is necessary and is correctly stated: an arbitrary \(P\)-almost-everywhere posterior does not determine its value at all velocity destinations integrated with Lebesgue measure. RV3 itself fixes a Borel extension, whereas RV1 needs none. This audit does not use RV3 to manufacture a measure-valued infinitesimal dissipation identity.

## RV4: tail decomposition and contraction

Let the outside mass be \(\varepsilon\le\delta\). Conditional variance decomposition writes total variance as the inside and outside conditional variances, weighted by their masses, plus \(\varepsilon(1-\varepsilon)\) times the squared difference of their means. Since the label lies in \([0,1]\), the last two contributions are each at most \(\delta\). RV3 therefore implies
\(-R'\ge c_R(R-q^2-2\delta)\) whenever RV2's identity is justified. Integrating this scalar differential inequality gives RV4.1.

For \(q=1/2\), \(R_0-q^2\le1/4\). If \(\delta<1/8\), then \(2\delta<1/4\), and the right side of RV4.1 is strictly less than \(1/4\) for every positive time. RV1.2 gives strict total-variation contraction. Its constants depend on the chosen radius and uniform tail bound, as stated. Stable upper bounds can furnish those tails for an existing process with the specified pure-jump characteristics; this is not a process-existence argument.

ISSUES: No material gap found in RV1–RV4. The remaining kinetic spatial-label variance is genuinely absent from the instantaneous fiber estimate. In particular, the velocity-only contraction cannot be cited as kinetic mixing, and the finite-rate approximation cannot be cited as an automatic full-rate dissipation theorem.

MOST_FRAGILE_STEP_RECONSTRUCTED: The perspective chain rule is valid at arbitrarily small positive density because its derivatives remain bounded on \(0\le Q\le p\); outgoing finite rate, rather than pair symmetry or an incoming-rate bound, makes the adjoint cancellation integrable.

SOURCE_AND_HYPOTHESIS_CHECKS: The audited arguments use conditional expectation, elementary \(L^1\) evolution/chain-rule facts, Jensen, and the exact lower kernel bound. No external theorem with additional coefficient regularity is invoked.

## Addendum: independent audit of RV7

CANDIDATE_VERSION: `relative_variance.md`, Git blob
`7c2703924f53f56272541745085a71607c89f6ad`, section RV7 only,
inspected 2026-10-23. This is a later scope than the frozen RV1–RV4
review above. The reviewer authored RV6 and RV8, but did not author
RV7; those adjacent sections are not independently audited here.

VERDICT: NO_GAP_FOUND in RV7's exact smoothed equation, covariance
estimate, singular-scale differential inequality and stated endpoint
limitation, conditional on the expressly assumed shared weak forward
laws. This does not construct such laws for every target kernel or
justify the separately conditional unsmoothed dissipation identity.

First, the reference normalization is now explicit and consistent:
the raw stable measure is used throughout RV7, and the exponent
contains its matching dimensional constant. The coefficient interval
for the remaining generator is therefore exactly
\([\lambda-c,\Lambda-c]\), with \(c=\lambda/2\).

For a posterior probability \(\pi_z\), the covariance is
\(c_{w,h}=\mathbb E_{\pi_z}[(b-b_h)(k_w-a_{w,h})]\).
The elementary bound
\(\operatorname{Var}_{\pi_z}k_w\le(\Lambda-\lambda)^2/4\)
gives RV7.1 with its stated factor. Integrating posterior variance
against \(p_h\) gives \(R-R_h\), exactly, even when \(P\) is singular.

In the equation for \(q_h\), decompose
\(S_h(k_wQ)=a_{w,h}p_hb_h+p_hc_{w,h}\).
The triangular commutator from N7 acts identically on both components.
Applying the perspective derivative \(2b_h\,dq_h-b_h^2\,dp_h\)
then gives a negative square for each common jump and the additional
term \(2\int p_hc_{w,h}\delta_wb_h\). No interchange symmetry of the
base-point kernel is used. The coefficient's increment evenness
survives posterior averaging, so the error equals the second-difference
form RV7.4 with no extra factor of two.

The weak justification at fixed positive \(h\) is sufficient:
\(\|\delta_w^2g_h\|_1\le
\min(4,C_h|w|^2)\) makes the symmetric jump source integrable in
\(w\). The triangular auxiliary generators have the same type of
bound in their mixed displacement directions. Thus the smoothed
right sides are \(L^1\) and the bounded perspective derivatives
justify the characteristic chain rule. This does not require a
positive lower bound for the original density or a velocity moment.

For the delicate local estimate, split the smoothing intensity into
two independent convolution factors. Put one velocity derivative on
each factor and use N13's score bound. This proves the second score
bound RV7.6. Differentiating the quotient twice gives
\[
\partial_{ij}b_h
=\mathbb E_{\pi_z}[(b-b_h)g_{h,ij}/g_h]
 -\mathbb E_{\pi_z}[g_{h,i}/g_h]\,\partial_jb_h
 -\mathbb E_{\pi_z}[g_{h,j}/g_h]\,\partial_ib_h.
\]
Cauchy–Schwarz therefore gives RV7.7. The shift-ratio bound compares
the two posterior densities in both directions; minimizing squared
error over constants then yields \(V_h(z+(0,u))\le C V_h(z)\)
for \(|u|\le h^{1/\sigma}\). Taylor's second-difference formula
now gives the stated \(|w|^2h^{-2/\sigma}\sqrt{V_h(z)}\) bound.

Multiplication by the covariance bound and integration over
\(|w|\le h^{1/\sigma}\) gives precisely
\(C(\Lambda-\lambda)h^{-1}(R-R_h)\). For the complementary jumps,
Young's inequality in RV7 absorbs \(\lambda/4\) of the square
term and leaves at most
\(C(\Lambda-\lambda)^2/(\lambda h)\,(R-R_h)\).
Since the auxiliary jump measure of \(B_h\) is bounded by that of
\(M_h\), subtraction of \(\partial_hR_h\) leaves no positive
uncontrolled auxiliary term. This proves RV7.5 and its stated
vanishing-contrast dependence.

Finally, along \(h=H-t\),
\(J'=R'-(\partial_tR_h-\partial_hR_h)\).
If the unsmoothed identity is separately valid, this is bounded below
by \(-\mathcal E-C_*J/(H-t)\), not above. The integrating factor
is \((H/(H-t))^{C_*}\), so the direction in RV7.8 is correct.
Vanishing unweighted \(J\) does not control its weighted endpoint;
even the separate rate \(J=O(H-t)\) guarantees vanishing only for
\(C_*<1\). The source correctly leaves the full-contrast conclusion
open.

MOST_FRAGILE_STEP_RECONSTRUCTED: posterior variance at shifted
observation points is comparable on the smoothing velocity scale,
which turns the second derivative estimate into a same-point
\(V_h\) bound after multiplication by the coefficient covariance.
This supplies the small-jump estimate without an unproved derivative
bound on the original coefficient.
