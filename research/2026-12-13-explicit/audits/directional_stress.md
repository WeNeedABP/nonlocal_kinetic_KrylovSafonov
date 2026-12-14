# Adversarial review of the directional entropy criterion

## CANDIDATE_VERSION

* Source reviewed in full: research/2026-12-13-explicit/proof/directional.tex, lines 1–736.
* Git blob 7cd2df06801c74e9c5bf5323f1379fde931e310d, SHA-256 77bd746559f66e5c4a4f5893d9eca9ac758e3111936e4b83a803bd8b62dd4948. Both verified against the local file.
* Target as printed in research/2026-12-13-explicit/audit_packet.md, blob b54bdbde65c1482de6d2a91b772dc62433b0a0a8.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Fresh adversarial mathematical reading by the assigned directional stress reviewer, a separate AI agent in this session. I received the candidate identity, task and packet location. I read the local candidate and the relevant portions of the earlier overlap paper, recalculated the estimates and checked the tight numerical comparisons with rational arithmetic. I did not consult other reviews, compare newer papers or use external sources. This is a reasoned mathematical assessment without formal proof verification or independent human review.

## SCOPE_CHECKED_AND_NOT_CHECKED

I checked the entire sufficient-condition argument including the implicit strict alternative after (9), the equality case of (A), uniformity in the rule and starting law where claimed, both steps of the projection, the positive-mass argument and application to the problem in the packet. I checked [O] for its statement, applicable hypotheses and the argument supplying the implication used here. My verdict is on this candidate using [O] as a dependency. I did not audit the other directions or optimal-modulus claims of [O], the attribution or priority of ideas, ancillary PDFs, or the separate explicit-region papers.

The claimed sufficient condition is \(5d(2R-1)(1-s)\le1\), with \(R=\Lambda/\lambda\). It provides the requested uniform Euclidean Hölder estimate on that region, with the local classical convention of [O]. It does not decide the target at arbitrary tuples outside the covered region, give a necessary boundary or furnish an explicit Hölder exponent.

## VERDICT

NO_GAP_FOUND

## ISSUES

No material error found. Two details useful for reading the proof follow.

* In lines 488–494 the change of variables in the difference of entropies can be applied for almost every \(u>0\), by the finite-rate bound. For a point start the separate integrals may diverge at \(u=0\). That clock has zero measure. Alternatively the double integral over \((u,h)\) admits substitution directly, since \(\int\!\int h^{\beta-1} F_u(h)\,dh\,du\) on the triangle and on its dilation in \(h\) is finite by the same bound. There is no need to subtract two infinities.
* The later requirement \(pd(1-1/q)<2\) is compatible with all earlier choices. Pick one \(q\) in the intersection of the near-one intervals, fixing the tuple first. Constants can deteriorate arbitrarily as \(q\) approaches one. No uniform choice across tuples is used.

## MOST_FRAGILE_STEP_RECONSTRUCTED

The bottleneck is the entropy loss from increase of the velocity cutoff together with the error from replacing small jumps by directional diffusion. A factor of two here would matter. I obtained the following independently.

### Covariance and jump normalization, lines 126–219

The common dilation has \(D^\sigma=2d\Delta b^{-\Delta}/(\lambda|\mathbb S^{d-1}|)\) in the original Lebesgue normalization. The sheared jump is \(L_uw\). Undoing the shear at the current clock sends \(L_u\) to the velocity axis and the covariance Gramian to \(h^\rho M(h)\) in each coordinate. Its inverse velocity entry is \(4h^{-1-\rho}\). The determinant of \(aM(L)-M(1)\) is \(447/400\), with positive bottom entry. These facts also check dimension one. Differentiation fixing \(u+h\) loses the lower endpoint and differentiates the factor \(h^\rho\). The Gaussian with covariance \(2\theta G\) contributes \(\theta\dot G:D^2P\). The paired second moment carries a half, giving \(d h^\rho A_h(\omega)\) before directional averaging. This gives precisely (2), including the negative covariance term. The expectation formula applies directly in the sheared frame with bounded time-dependent jump directions. There are no fixed-time jumps. For \(h\) bounded below, the paired \(O(|w|^2)\) bound in \(L^1\) and \(L^\infty\) and finite tail mass justify integration in \(L^q\) and the absolutely continuous chain rule for \(H\), uniformly in \(\theta\in[a,1]\). No smoothness of a rule is required.

### Uniform tilt and the jump error, lines 221–345

Gaussian translation and Hölder bound the tilted moment generating function by \(e^{t^2/2}\) even if \(H\) is small. With \(S=\partial_e\log P\), conditional Gaussian differentiation gives \(S=-\mathbb E[Z_1\mid z]\) and \(\partial_e S=-1+\operatorname{Var}(Z_1\mid z)\). Jensen gives initial integrability for integration by parts. Integrating the latter identity against \(P^q\) gives \(q\mathbb E S^2\le1\). Cutoff errors vanish by the exponential moments and Cauchy–Schwarz. The derivative of \(e^{-t^2/2}M(t)\) is bounded by \(C_T(q-1)\) on \([-T,T]\), from the same integration by parts and the bound at \(2t\). Thus even along arbitrary parameter sequences the limit is the standard normal. The squared continuous extension of \(J_\gamma/\gamma^3\) is uniformly integrable by the exponential bounds, so varying \(\gamma\) down to zero causes no loss.

For the normal, the term linear in the hyperbolic sine covariance cancels the linear subtraction. At \(\gamma^2=5/2\), using ratio \(1/10\) from term three onward gives the upper bound
\[
 \frac1{96}+\frac{25}{4\cdot4320}
 +\frac{625}{16\cdot322560}\frac{10}{9}
 =\frac{55729}{4644864}<\frac{121}{10000}.
\]
The ratio after term \(m\) is \((25/4)(2m+2)/[(2m+3)(2m+4)^2]\) at that endpoint. This verifies strict slack in (4).

Writing the paired Taylor error as \(D_wT_w\) produces the signed Gaussian factor \(J_\gamma\) in the paper, with the coefficient at the sender. The \(P^q\)-weighted norm of \(T_w/P\) is at most \(0.11 R\gamma^3 H^{1/2}\) in \(L^2\). The corresponding score norm for \(D_w\) is at most \(\gamma(H/q)^{1/2}\). Their product costs at most the bound of line 338. Integrating \(\gamma^4\) gives \(8d\Delta b^2/[(4-\sigma)h\theta^2]\), accounting for \(0.88\). For the tail the background is dissipative. The maximum of \((t^{q-1}-1)/t\) is \((q-1)c_q\), leaving a translated product \(P^{q-1}P(\cdot\pm L_uw)\) with integral at most \(H\). The tail mass is \(2d\Delta/(\sigma b^2h)\). Finally summing the \(2d\) score bounds in a covariance frame uses \(G=\Sigma/(2\theta)\), leaving exactly \(d(q-1)\rho H/h\).

### Entropy dissipation and comparison, lines 347–450

For \(U=PB\) both convolutions have the same heat generator. Along linear perturbations in \((P,U)\), the Hessian of \(P^q f(U/P)\) divided by \(P^q\) is the displayed quadratic in \(dP/P,dB\). Since \(f(B)/B=e^{-t}-1+t\) with \(t=\log(B/R_*)\le\log(7/3)\), one has \(Bf'(B)^2\le(14/3)f(B)\). Completing the square leaves at least \(\zeta_q/B\) on the \(dB\) term including the center by continuity. This verifies both (6) and the convexity needed for Gaussian comparison. The heat integrations by parts use bounded \(f,f',f''\) on the fixed ratio interval, conditional Gaussian derivative moments for both convolutions, and positive \(\theta\) bounded away from zero. These estimates permit cutoffs at infinity and integration over directions. Convexity of \(f\) and the two endpoint values give \(0\le f\le R\).

The first term of (2) costs at most \((D_\omega B)^2/[4(1-\theta)B]\) inside the expression after removing \(d h^\rho q(q-1)P^q\). The Gramian estimate cancels the four and leaves \(1/h\). The averaging weight removes the \(\theta=1\) singularity, leaving the entropy difference divided by \(Z\zeta_q\). The other terms give \(C_q\) with \(M=(1.5-\log(5/2))/Z\).

Convolving the pair with coefficient \(A_h\) from covariance \(2G(h)\) to \(2aG(Lh)\) decreases the entropy. At the latter covariance the new coefficient ratio is the convex interpolation with parameter \(1-L^{-\rho}\) since the radial weight is \(r^{\Delta-1}\). For \(x<c\) the normalized upward drift is at most \(c/e<500/3171<0.158\). For \(x\ge c\) the log tangent gives \((1/2+\log(14/9))^2/6\), which is below \(0.158\) using \(\log(14/9)<0.45\) from the first four nonzero exponential-series terms. The drift vanishes at \(R=1\). This proves (8) with the indicated direction and cost over time \(\rho\log L\).

### Integrability and absorption, lines 452–527

Conditioning on proposals leaves background increments independent. The longest gap smooths any preceding law at scale \(l^{-d(2+\sigma)/\sigma}\) in supremum norm by the Fourier bound. Each proposal adds at most one translate of a subdensity to a retained subdensity. Poisson averaging has every required exponential-polynomial moment at fixed rate. Taking \(d(2+\sigma)(q-1)/\sigma<1\) makes the preliminary integrated bound finite. At the initial endpoint the determinant gives the same power of \(T\), now independently of the rule. Integration first in \(\varepsilon\) supplies \(h^\beta/\beta\) in the source integral. Positivity of the entropy and contraction bound the integrated difference by \(1-L^{-\beta}\) times the weighted entropy. Smoothing comparison at \(h/L\) costs \(L^\beta\) on changing variables, with the integration interval shortened. These reproduce the stated \(D_q\).

For fixed tuple, \((q-1)/\beta=q\sigma\), so the pure entropy endpoint term disappears in the limit, while \(\sigma\rho=\Delta\). For the bound on (9) the coefficients of \(R-1\) and \(R\) from the paper's rounded constants are \(45539989/13590000<3.36\) and \(1606/1125<1.43\). I checked the log and exponential roundings using the degree-12 exponential sum with upper tail bounded by the next term divided by \(1-x/14\) at the positive arguments \(2.141,0.916,1\). The remaining margin \(5R-5/2-[3.36(R-1)+1.43R+1]=0.21R-0.14\) is positive for \(R\ge1\). Thus even equality in (A) allows \(D_q<1\). The finite-rate constant disappears on absorption.

### Projection, lines 529–636

For \(h\) comparable to a sufficiently small multiple of \(r^\sigma\), the two diagonal covariance blocks after undoing shear are small multiples of \(r^{2p}\) and \(r^2\) because \(\sigma(3+\rho)=2p\) and \(\sigma(1+\rho)=2\). Positivity controls the cross block. The \(h\)-weight integrates on this interval to a constant times \(r^{\sigma\beta}\), yielding (10) for \(m_r\). The transport commutator has size \(r/r^p=r^{-\sigma}\) against a wider Gaussian. Small marks cost \(r^{-2}\int_0^r t^{1-\sigma}dt\), large ones \(O(r^{-\sigma})\) by Minkowski after the norm. Pointwise in each mark the sender law is dominated by \(R\nu_u\). Testing against Gaussian kernels with compact target tests avoids any starting moment assumption.

The two time weights have Fourier decay \(C/(1+h|\tau+v\cdot\xi|)\). On compact velocity support the squared integral in velocity is \(O((h|\xi|)^{-1})=O(r)\) by slicing. Interpolating the resulting \(L^2\) gain \(r^{1/2}\) with bounded \(L^1\) costs gives \(r^{1-1/q}\). On characteristics the \(L^q\) derivative gives the one-dimensional fundamental theorem, and \(u\in[1,2]\), \(h\le1\) avoid any extension boundary term. The source is multiplied by \(h\). Both contributions decay as \(r^{(q-1)^2/q^2}\). The inverse position Gaussian multiplier is smooth on the fixed annulus. The remaining velocity smoothing error has mass \(O(r^2)\) at each clock by Taylor cancellation, giving \(O(r^{2-pd(1-1/q)})\) in \(L^q\) after the shell. Both exponents are strictly positive, so dyadic summation gives convergence in \(L^q\), with the resulting function identified by distributional convergence.

The martingale second moment for marks below \(A\) is \(O(tA^{2-\sigma})\) and larger marks cost \(O(tA^{-\sigma})\) in probability. Evenness cancels each annular drift, also after stopping. For tight starts this controls absolute velocity and integrated position uniformly. Low-frequency tests with smooth velocity cutoff have bounded transport and paired jump generator uniformly in the spatial translate, giving equicontinuity. Combined with local \(L^1\) control from the high-frequency \(L^q\) tails this gives local compactness. Position tightness treats the remaining spatial tails of the cutoff occupations themselves. Increasing velocity cutoffs to one gives the full result in \(L^1\) by uniform approximation.

### Positivity and passage to the infimum, lines 638–724

Predictable labeling alone preserves the original compensator. The intensity in absolute post-velocity dominates a constant times \(h^{d+\sigma}\) on the launch ball, giving uniform post-velocity at rate \(ch^\sigma\). The pre-state and no-prior-selection probabilities yield a lower bound \(1/2-ch^\sigma\ge1/4\) for eligibility. The conditional future estimate gives retention probability at least one half for large fixed \(B\) because \(h r^{-\sigma}=1\).

On a cube, scaling elapsed time, velocity and position by \(h,r,hr\) preserves the class and constants. The restriction is dominated by an unconditional cutoff occupation in this frame. The spatial Jacobian costs \((hr)^{-d(q-1)}\) in the \(q\)-power. Cube centers separated at scale \(hr\) for \(1<t<2\) and bounded retention radii give bounded overlap. Since \(\sum p_j^q\le(\max p_j)^{q-1}\le C(hr)^{d(q-1)}\), the mixture cancels the entire cost. One may average these dominated measure kernels by disintegration and Jensen. The change \(u=l+ht\) at fixed \(t\) has unit derivative in \(l\), so the normalized observation retains its uniform \(L^q\) bound. The factor \(h\) is required only when comparing the selected observation with the actual occupation, producing \(ch^{1+\sigma}\).

The ideal position density is at least \(1/(|B_1|(2D)^d)\) on \(B_{M+1}\) for every eligible prehistory and \(t\in[1,2]\). The spatial error is at most \(2Bhr\). For a fixed positive-measure trimmed set, first choose a nonnegative compactly supported approximation with errors small in \(L^1\) and \(L^{q/(q-1)}\), then fix \(h\) sufficiently small for its time margins and spatial modulus. This gives positive mass uniformly in the sequence for that set. Testing any zero set of a putative limit, after restriction to bounded space and interior times, proves positivity almost everywhere. Simultaneous \(L^1\) convergence passes to the integrated minimum by its Lipschitz bound. The common dilation preserves the observed overlap, so the contradiction is with exactly the recorded time-position test.

## SOURCE_AND_HYPOTHESIS_CHECKS

I verified the local blob bff14ffdcaf62b8cfa62d87f78c7cace50dd566c of research/2026-12-13-characterization/proof/overlap.tex. Its lines 66–161 specify the target domains, essential data norms, local classical assumptions, common rule, starts and time record. Its Section 2 permits Borel annular excess and supplies the localization from arbitrary measurable multipliers. Its position-to-terminal comparison in lines 460–497 and the small-exponent argument in lines 499–679 give the needed direction \(A>0\Rightarrow P>0\Rightarrow\) good. In particular the former uses energies of complementary conditional tests, while the latter selects simultaneous equal-velocity starts before kinetic rescaling. The dyadic rules needed in [O] are contained in the class controlled here before normalization. Dilation need not preserve the dyadic grid because all resulting Borel annular rules are covered. The candidate does not impose its process cutoff on the PDE kernel.

The classical convention includes continuous first time and spatial derivatives and two continuous velocity derivatives locally, or the conditions listed by [O] on local first derivatives, continuous transport derivative and locally uniform paired absolute small tails. Exterior velocity values only need the prescribed bound. A broader interpretation involving only pointwise principal-value convergence is outside this review. The kernel substitution \(k=|w|^{d+\sigma}K(t,x,v,v+w)\) is exact off zero. No exchange symmetry, spatial coefficient regularity or common annular cutoff was introduced. [P] and [U] are contextual credits. The needed projection and positivity arguments are supplied in this candidate itself.
