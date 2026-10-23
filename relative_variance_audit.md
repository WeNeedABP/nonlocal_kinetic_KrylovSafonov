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
