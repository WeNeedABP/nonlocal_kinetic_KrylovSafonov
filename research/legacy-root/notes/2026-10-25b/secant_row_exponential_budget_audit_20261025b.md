# Independent audit of the exponential quantile-row budget

CANDIDATE_VERSION:

- Complete `secant_row_exponential_budget_20261025b.md`, final Git blob `2b9fb9bd69e49b34526f83cd1d95281696cc6c79`.
- SHA-256 `30446d5f4b026fd7e185101c15865101959b4e38b179ece38089df7ff2b079d0`.
- Initial version read at blob `2264d906f9514d3d1a91805f562e2ebf096a6f0f`; the final version adds the explicit spread normalization and qualifies posterior centering as described below.
- The current exact target in `checkpoint.md` and the complete procedure in `mathematical_research_goal.md` were read. This audit concerns auxiliary SRE1–4, not the full target.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:

A distinct LLM worker, `/root/extremal_profiles`, independently reconstructed the complete argument written by `/root/signed_transport`. The reviewer did not author SRE. The derivations below verify the Stieltjes-potential estimate, the rowwise exponential integral, the weighted entropy bound, and the Gaussian product inequality explicitly. This is additional mathematical scrutiny, not formal verification or external expert certification. No numerical evidence or uninspected external theorem is used. Only this audit file was written by the reviewer.

SCOPE_CHECKED_AND_NOT_CHECKED:

Checked: all nondecreasing scalar quantile maps on a finite mass interval, including jumps, flat portions and unbounded range; uniform constants in the local length scale; nonnegative measurable row weights; all positive inverse powers with a strictly higher comparison power; correct weights for two independent posterior blocks; and the stated conditional collision absorption. No positive density, finite support diameter, or posterior velocity moment is inserted into those assertions.

Not checked or claimed: existence of the compensating primitive mentioned in SRE4; its physical transport sign; a physical-time bound on the higher same-base inverse moment; unconditional absorption into an actual entropy balance; or any projected occupation or Hölder theorem. The CSG pointwise gradient-generator estimate is the subject of a separate whole-note audit.

VERDICT: **NO_GAP_FOUND** in the final candidate, within this scope.

ISSUES:

1. The initial version mentioned translation by each posterior's mean without saying that the mean must exist. Full stable velocity laws need not have a finite first moment. The author repaired this to arbitrary chosen finite centers, with means as an allowed special case when they exist. The proof requires no means.
2. The spread normalization was implicit in the initial version. The final version explicitly sets \(R_N^2=\sum_i|V_i-\overline V|^2\). The Gaussian identity below confirms the precise normalization and the coefficients \(k/N\), \(1-k/N\).
3. The spatial grid uses enlarged closed intervals and notes an inessential endpoint multiplicity. Four enlarged closed intervals can meet at a grid boundary, rather than three. This is already covered by the candidate's stated uniform multiplicity and changes only \(C_1\). Alternatively use the half-open enlarged cells \([(k-1)h,(k+2)h)\), for which the required inclusion still holds and the multiplicity is exactly three. No repair to the theorem is required.

MOST_FRAGILE_STEP_RECONSTRUCTED:

## 1. The Stieltjes row estimate, including singular quantiles

Fix a mass-label interval \(I=(a_0,a_1)\) on which \(X\) has oscillation at most \(3h\), and put \(L=a_1-a_0\). A monotone representative has a positive Stieltjes derivative \(dX\) with mass at most \(3h\) inside \(I\). Its countably many jump values at particular labels do not affect a Lebesgue-label integral. For almost every source \(a\), Tonelli on the right side of the source gives
\[
 \int_a^{a_1}\frac{X(c)-X(a)}{c-a}\,dc
 =\int_{(a,a_1)}\log\frac{a_1-a}{y-a}\,dX(y).
\]
The left side of the source similarly gives the logarithm \(\log((a-a_0)/(a-y))\). Both are bounded above by \(\log(L/|a-y|)\), a nonnegative function on \(I\). This proves SRE1.2 with extended nonnegative integrals; atoms of \(dX\) are included.

Let \(\mu=dX/(3h)\), a subprobability. Add its missing mass at a point with zero potential and apply Jensen to the exponential. Then
\[
 e^{W_I(a)/(6h)}
 \leq 1+\frac1{3h}\int_I\left(\frac L{|a-y|}\right)^{1/2}dX(y).
\]
For each \(y\in I\),
\[
 \int_I\left(\frac L{|a-y|}\right)^{1/2}da
 =2\sqrt L\big(\sqrt{y-a_0}+\sqrt{a_1-y}\big)
 \leq2\sqrt2\,L.
\]
Integration and \(dX(I)\leq3h\) yield
\(\int_Ie^{W_I/(6h)}\leq(1+2\sqrt2)L\).
This remains valid when the pointwise potential is infinite on a null set.

## 2. Globalization does not require an upper spatial diameter

Partition spatial values into half-open cells of width \(h\). If \(X(a)\in[kh,(k+1)h)\), every \(c\) with \(0<|X(c)-X(a)|<h\) belongs to the preimage of \([(k-1)h,(k+2)h)\). Monotonicity makes that preimage an interval, up to irrelevant label endpoints, with oscillation at most \(3h\). Hence \(W_h(a)\leq W_{I_k}(a)\).

Each label belongs to exactly at most three such enlarged half-open preimages, so \(\sum_k|I_k|\leq3M\). The countable sum of nonnegative integrals is legitimate even for unbounded \(X\). Thus one can take \(C_0=6\) and, with this endpoint convention, \(C_1=3(1+2\sqrt2)\). Flat quantile portions cause no difficulty because equal spatial values are assigned zero row weight.

## 3. The weighted estimate and the strict exponent gap

For \(F\geq0\) and \(z=W_h/(6h)\), Young's inequality gives
\[
 Fz\leq F\log F-F+e^z\leq F\log(1+F)+e^z,
\]
with \(0\log0=0\). Integration proves SRE2.1. This version has nonnegative terms on the final right side and has no undefined subtraction of infinite integrals.

Let \(q>p>0\), \(D_a=\mathbb E R_e^{-q}\), and \(F_a=\mathbb E R_e^{-p}\). Since \(p/q\in(0,1)\), conditional Jensen gives \(F_a\leq D_a^{p/q}\). For that fixed exponent ratio,
\[
 z^{p/q}\log(1+z^{p/q})\leq C_{p,q}(1+z),\qquad z\geq0.
\]
The large-\(z\) assertion follows from the strictly sublinear power, and the small-\(z\) part is bounded directly. This proves SRE2.2 uniformly in the regularizer \(e>0\). The strict inequality \(q>p\) matters; the proof would not absorb \(z\log(1+z)\) into \(1+z\) at \(q=p\).

## 4. Exact mixed-Gaussian Young weights

For scalar velocities and \(r>0\), completing the square gives
\[
 e^{-r\sum_i(v_i-\overline v)^2}
 =\sqrt{\frac{Nr}{\pi}}\int_{\mathbb R}
             \prod_{i=1}^N e^{-r(v_i-y)^2}\,dy.
\]
Combine this with
\[
 (e^2+R_N^2)^{-p/2}
 =\frac1{\Gamma(p/2)}\int_0^\infty
      r^{p/2-1}e^{-re^2}e^{-rR_N^2}\,dr.
\]
For \(Q_\pi(r,y)=\int e^{-r(v-y)^2}\pi(dv)\), expectation under independent blocks yields the positive integrand
\(Q_\pi^kQ_\nu^{N-k}\). Weighted arithmetic-geometric mean is exactly
\[
 Q_\pi^kQ_\nu^{N-k}
 \leq\frac{k}{N}Q_\pi^N+\frac{N-k}{N}Q_\nu^N.
\]
All factors outside this product are the same for the mixed and the two pure expectations. Tonelli therefore proves SRE3.1 with precisely the displayed weights. The cases \(k=0,N\) reduce to equality. The same calculation in vector velocities replaces the square-root prefactor by \((Nr/\pi)^{d/2}\); no moment hypothesis is used.

Applying this inequality to separately translated probability laws is legitimate. The pure-law inverse spreads are unchanged by their own translations. The mixed spread must be computed using the translated samples, as the candidate explicitly states; translating the pure terms does not silently leave an unshifted mixed term.

Finally integrate over \(a<c\). The first pure term has the right-hand row integral of \(K_h(a,c)\), and the second has the left-hand row integral. Since each coefficient lies in \([0,1]\), their sum is bounded by \(\int W_h(a)F_a\,da\). SRE2.2 then gives SRE3.2. No one-pair inverse singularity is substituted for the whole-copy radius.

## 5. What the absorption statement establishes

For a collision term bounded by a whole-copy inverse first power, choose any fixed \(q>1\); SRE3.2 bounds it by \(C_qh\int(1+D_a)\,da\). If an **actual** balance already supplies a term \(-c\int D_a\,da\), a fixed \(h<c/(2C_q)\) absorbs that part and leaves the finite mass term \(C_qhM\). This implication is correct and uniform in the smoothing parameter. It does not prove the requisite physical-time balance, construct its primitive, or control its extra transport terms. Those obligations remain explicit in SRE4.

SOURCE_AND_HYPOTHESIS_CHECKS:

The proof above is self-contained using monotone Stieltjes derivatives, Tonelli, Jensen, elementary logarithmic integrals, Gaussian completion of squares and the positive Laplace representation. The strict exponent gap, independence within the sampled product laws, fixed total mass, nondecreasing quantile map, and correct mixed-centering convention are all retained. References to CTT or a future primitive are conditional applications and are not promoted to established transport estimates by this audit.
