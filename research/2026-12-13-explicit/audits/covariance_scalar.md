# Covariance proof and independent scalar audit

## CANDIDATE_VERSION

Paths in this section are relative to `research/2026-12-13-explicit/`.

- First version, `versions/covariance_v1.tex`, Git blob `713a54ebb319509a93fb8e8014cd27774953f122`, SHA256 `ec14731611bb239906dcef2cbca5df51d148b859cfb192b21456bbae53cbd02f`.
- Revised version, `proof/covariance.tex`, Git blob `ad71c79f6a7d9f51d3033fca6318699820d52a4b`, SHA256 `9b6b095c90af9c6922182cac02582eb91f85ec3bd200b268c0ef41b660608f24`.
- `code/verify_scalar.py`, Git blob `b3478e5676c26365263159f274f1f972017784e3`. The recorded output is `code/scalar_result.txt`, Git blob `a88dfa73e0833cadf87e20fc18c7fc144e5ed5f6`.

I checked the hashes and compared the two TeX files. The change in lines 590–593 corrects the early-time argument in the projection. The scalar section is identical.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

This is a local review by a Codex subagent assigned the scalar and covariance checks. I saw the supplied manuscript and coefficient program before reconstructing the argument. I flagged the projection error to the parent, who supplied the revised candidate for comparison. I did not write either version. I reran the supplied certificate and separately wrote `work/independent_scalar.py` (Git blob `e6b0a0c400d8403612db462f66a6b164f980a54b`) using direct multiplication of rational polynomials and the binomial theorem. Both calculations used local Python 3.9.6. This is a mathematical audit with an independent arithmetic implementation, without external review or formal proof assistance.

## SCOPE_CHECKED_AND_NOT_CHECKED

I read the target in the packet and both versions of the covariance proof. I checked the Gaussian contact and all scalar steps, the sign of the shear, the uniform control of degenerating covariances, projection and the positivity argument. I read [O] for the implication used here, including its localization and passage from position overlap to regularity. I checked the statement of [T] and its applicability to the openness remark. I did not independently certify every result in [O] or the proof of [T]. The projection argument here contains enough detail to check directly without [G]. This report excludes the separate directional entropy paper. The claim under review is the stated sufficient condition, with no necessity assertion or resolution of the whole complementary regime.

## VERDICT

- `713a54ebb319509a93fb8e8014cd27774953f122` — **GAP_FOUND**. There is a local defect in the projection estimate under the stated condition on \(N\). The scalar lemma checks out.
- `ad71c79f6a7d9f51d3033fca6318699820d52a4b` — **NO_GAP_FOUND**. The only defect I found is repaired. This verdict uses the stated classical convention and [O], Theorem 1.

## ISSUES

In the first version the squared cost of \(r^\sigma N t^{N-1}\widehat\mu_t\) on the early part of the Fourier box, using the indicated volume bound up to \(r^{\sigma/2}\), is bounded above by a constant times

\[
r^{2\sigma+(2N-1)\sigma/2-d(p+1)}.
\]

For \(d=4,\sigma=1,p=2,N=8\) the stated requirement \(2N>d(p+1)/\sigma+2\) holds, yet this exponent is \(-5/2\). That upper bound fails to imply the needed \(O(r^{-\gamma})\) when \(\gamma<1\). This is a failure of the given inference. The estimate itself can be proved with exactly the original hypothesis. I proposed changing the split to \(r^\sigma\). The revision does so. The upper range still satisfies \(r^\sigma/t\le1\), and below that cutoff the squared cost is bounded by

\[
C r^{2\sigma-d(p+1)}\int_0^{r^\sigma}t^{2N-2}\,dt
=C' r^{(2N+1)\sigma-d(p+1)}.
\]

The exponent is positive. I found no further issue in the revised manuscript.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### Contact, normalization and signs

Let \(C\) maximize the determinant-weighted energy for a fixed rule and initial law. Adding \(y/r_v^2\) to \(C_{22}\) leaves the positive leading minor unchanged and multiplies the determinant by \(1+y\). Thus for every \(y>-1\) the contact comparison gives \(H(y)\le(1+y)^{-k}\). Since the difference of right and left sides has a minimum of zero at zero, comparison of derivatives gives \(\mathbb E U=k\) and \(\mathbb E U^2\le k(k+1)\). The negative values of \(y\) guarantee the exponential moment needed below. This uses shape maximization for one fixed process. The stronger bound uniform in proposal rate comes later.

The normalized Gaussian convolution is nonnegative with squared norm one, integrated over time and phase. In the jump pairing both convolutions acquire the same normalization, so the unnormalized jump term is twice \(E(C)\) times the normalized integral. The excess multiplier is bounded between zero and \((\Lambda-\lambda)m\) by positivity of convolution. Gaussian averaging gives \(\mathbb E_g\cos(w\cdot\eta)=e^{-yU}\), and \(\cos^2 q=(1+\cos(2q))/2\) gives \(A=2l-l(4y)/2\). The Gaussian density mixed with \(y^{-1-s}dy\) is proportional to \(r_v^{-2s}|w|^{-d-2s}\), so the jump bound has the factor \(r_v^{2s}\) outside and integrand \((R-1)P-l\). Absolute integrability near zero follows from the quadratic translation estimate, or from \(A=O(y^2)\) and Cauchy–Schwarz. The tail is integrable for \(s>0\).

The identity \(4P=2\int m\mathbb E_g|D|-2l\) gives \(4P\le B=aA+a^{-1}-2l\). For large marks, \(B=(b/y)A+a^{-1}-l(4y)/2\ge1/2-b/y\). Put \(z=\mathbb E_g\int_{Y>m}mY\). Nonnegativity gives \(z\le H(y)\) and \(\mathbb E_g\int_{Y>m}m^2\ge z^2\), since the averaged squared norm of \(Y\) is at most one. Thus \(P\le z-z^2\le y^{-k}-y^{-2k}\) on \(y\ge8^{1/k}\). The latter comparison uses monotonicity below \(1/2\). This yields the stated subtraction with the factor four.

### Rotation and small marks

With fixed Gaussian inputs, write the two quadratics as \(a_0+a_1\cos\theta\) and \(a_0-a_1\sin\theta\). Their half-sum and half-difference are \(a_0+(a_1/\sqrt2)\cos(\theta+\pi/4)\) and \((a_1/\sqrt2)\sin(\theta+\pi/4)\). The squared difference before taking absolute values has angular mean \(a_1^2\). After taking absolute values it has mean \(2a_1^2 I(\sqrt2 a_0/a_1)\) for nonzero amplitude. The two roots \(t_-<0<t_+\) for \(0<x<1\) obey \(t_-^2+t_+^2=1\), so their arcsines differ by \(\pi/2\). The square-root boundary contribution to the derivative integral is \(\sqrt{1-t_-^2}-\sqrt{1-t_+^2}=t_++t_-=-x\). The two active functions coincide at the moving boundaries, and hence

\[
I'(x)=\frac2\pi(\pi x/2-x)>0.
\]

For \(x\ge1\) the pointwise minimum is nondecreasing. The minimum angular integral is \(I(0)=1/2-1/\pi\), by writing the minimum as \((1-|\cos 2\theta|)/2\). For each fixed angle the Gaussian pair has correlation \(\rho=1/\sqrt2\). The original mean squared difference, averaged over Gaussian inputs, is \(2(1-\rho^2)\operatorname{Var}Q=\operatorname{Var}Q\) by conditioning and expanding the quadratic. The corresponding absolute-value mean squared difference is at most \(2\operatorname{Var}|Q|\) by the common Gaussian representation and conditional independence. Combining these proves the claimed factor \(1/2-1/\pi\).

The Fourier multiplier for \(Q_w\) is \(-(w\cdot\eta)^2/2\) with \(w\cdot\eta\) of variance \(2yU\). This gives the squared norms \(3y^2\mathbb E U^2\) and \(y^2\mathbb E U^2\) before and after averaging the quadratic. The integrated variance is their difference. Applying the rotation inequality pointwise yields the contraction with squared constant \((2+2/\pi)/3\). Taylor's remainder contributes at most \(\sqrt{105}\,y^2\sqrt{\mathbb E U^4}/6\) in the joint norm. Using \(H(-9/10)\le10^{1/4}\) and maximizing \(u^4e^{-9u/10}\) gives \(\mathbb E U^4<14\), making this error at most \(7y^2\). Comparing absolute values and then comparing the joint norms of \(Q_w,D\) costs at most \(14y^2\) in total. Completing the square in \(\sqrt A\) leaves the saving

\[
\frac{1-\rho_0^2}{a}-28y^2
\ge y\left(\frac{1}{9(3/2+10^{-4})}-28\cdot10^{-4}\right)
>\frac7{100}y.
\]

Here the simple bound \(\pi>3\) suffices.

### Integration and exact certification

The positive integral representations of \(u^s\) and \(u^{1+s}\) give opposite comparisons against the shape-\(k\) Gamma law. The equal means cancel the linear term for the latter. Writing \(A\) in terms of \(e^{-q}-1+q\) yields the multiplier \(4^{1+s}/2-2=2(4^s-1)\) on the \(1+s\) moment. The remaining negative term is \(-4^s I/2\), for which \(I\ge B_0\) is in the correct direction. The exact large-mark integral of the subtraction, with \(T=8^{1/k}\), is

\[
\frac{T^{-s}}s\left(\frac{k}{2(s+k)}-\frac{bs}{T(1+s)}+\frac{s}{16(s+2k)}\right).
\]

Using \(T\ge4096\) and \(B_0 E_0=\pi/\sin(\pi s)\) gives at least \(B_0 E_0 H_0\). The small-mark saving is exactly \((7/100)h^{1-s}/(1-s)=B_0E_0T_0\). These recover the printed scalar bound with the multiplier three from \(2b\).

I checked the Euler product by expanding each factor as \(n(n+s+k)/((n+s)(n+k))\). The tail fractions sum to at least \(sk/4\), using the integral of \(x^{-2}\) from four to infinity. The exponential and reciprocal estimates both have the upper-bound direction. The coefficient multiplying \(4^s\) is positive at \(k_0\), since \(6(k_0+s)-(1+s)=3/[2(1+s)]+5s-1>0\). The Taylor tail for the positive exponential uses successive ratios at most \(1.387/8\) from the seventh term onwards. The fourth-degree alternating exponential estimate follows from the sign of the fifth derivative remainder at a negative argument. The logarithmic inequalities and the coefficient \(5/4\) were rechecked with rational bounds.

For the sinc bounds, with \(t=\min(s,1-s)\), the cubic sine bound and \(\pi^2<10\) give \(\sin(\pi s)\ge\pi t(1-5t^2/3)\ge\pi s(1-s)\). The direct cubic bound at \(s\) gives the first lower factor in \(H_*\). The bracket there is positive since \(u\le8\), so a negative first factor is harmless. Both exponential bases are positive, and their powers underestimate the exponentials by the verified logarithm bounds. Finally \(M_*-H_*-T_*\ge2/3-1/2-1/16-7/100>0\), legitimizing the upper bound on \(E_0\).

In the supplied program I checked the positive denominator, all substitutions, and the coefficient update for multiplication by \(X-i\). Running `python3 -B code/verify_scalar.py` in the research directory reproduced `code/scalar_result.txt` exactly. For the second implementation I multiplied out the common denominator first. In particular the bracket in \(H_*\), times \((1+u)(2+u)\), becomes \(1+9u/16+u^2/16-3s(1+u)(2+u)/8192\). For \(P_0(s)=\sum_i a_i s^i\) I directly formed

\[
c_j=\sum_{i\le j} a_i {100-i\choose j-i}.
\]

Running `python3 -B work/independent_scalar.py` from the workspace root gives degree 80 for \(P_0\), and sign counts \((0,1,100)\) in negative, zero, positive order for the transformed coefficients. The only zero is \(c_0\). Their SHA256 digest in the supplied serialization is `920023ef05f4a5cb5eef5e952387b8b06e10247f3c5f2bee978b0fb678622261`, identical in both computations. Strict positivity on the open interval follows. At each fixed \(s\), continuity therefore permits \(k<k_0\) close enough, and \(I\ge B_0\) gives the stated relative bound on \(\int P\) with some \(0<\epsilon_s<2s\). At \(R-1=1/(2s)\) the residual coefficient of \(I\) is at most \(-\epsilon_s/(2s)\), so the endpoint has strict dissipation.

## SOURCE_AND_HYPOTHESIS_CHECKS

- **Uniformity and transport.** Conditioning on proposal times and marks leaves the additive background independent. A free gap of length at least \(t/(n+1)\) produces a density bound, and a fixed proposal multiplies that bound by at most two. Averaging yields the required finite-rate bound. The dyadic time-cost exponent is \(2N-(d-2k)(p+1)/\sigma\), since phase scaling contributes \((\det D_a)^{-d}\) and the covariance determinant contributes \((\det D_a)^{2k}\). The term in the shear formula has a minus sign because forward flight differentiates \(W_C(\xi,\eta-h\xi)\). The two-copy derivative depends on relative velocity and is bounded. The multiplier estimate \(|\eta|^4W_C\lesssim r_v^4 W_{C/2}\) follows by matrix Cauchy–Schwarz and exponential decay, uniformly in orientation. This gives the absolute jump bound for all covariances.
- **Escape of the covariance.** The global determinant bound and fixed-rule contact give a uniform bound for \(r_v\) at the selected maxima. Divergence would force \(\det C\to0\), \(r_y/r_x\to0\). Shearing by \(-l r_y/r_x\) keeps velocity scale bounded for each fixed range of \(l\). Dropping \(-e_1\) gives an upper bound on the derivative, which yields the needed lower bound on energy when integrated backwards. The trimming losses follow by multiplying one quadratic coefficient by \(1+c^{-2}\) or \(1/2\), respectively. The separated strips have disjoint interiors, and on each trimmed strip \(|Y|\le (1+B)A\). Widening this coordinate costs \((1+B)^{2k}\), sublinear in the number of strips. Taking the number of strips first gives the contradiction.
- **Projection and positivity.** With the revised cutoff, the characteristic estimate needs no initial velocity moment. After the time average the count is bounded by \(2r^{-a}/(|\xi|r^\sigma)\), producing \(r^{1-a-\gamma}=r^a\) for the squared shell integral. A compact smooth velocity cutoff gives the summable spatial tail and time continuity on bounded frequencies. Tightness yields strong \(L^1\) compactness after removing the cutoff. Predictable marking can realize the launch density because the additive kernel dominates a constant times \(h^{d+\sigma}\) on the targeted ball. Conditional on launch and prehistory, the post-velocity is uniform, and future drivers remain fresh. Retaining an event depending on the future gives a submeasure dominated by the unrestricted cutoff observation. Uniform conditional \(L^2\) bounds survive rescaling and summing by bounded tube overlap and \(\sum_j p_j^2\le\max_j p_j\lesssim(hr)^d\). The time change and Cauchy–Schwarz preserve the bound after averaging over launches. This justifies approximating a fixed positive-measure set before choosing \(h\). Each strong limit is positive almost everywhere, forcing nonzero overlap.
- **Reduction.** I checked the Git blobs of [O] and [T] against the packet. The two laws in [O], Theorem 1, use the same binary rule, fixed resting starts, and the recorded uniform time in \([1,2]\). These are included among the rules covered by the covariance proof. The implication uses \(A^2\le C P\) from squared backward solutions and then the normalized-pair argument for \(P>0\). [O] handles the local equation by clipping to the essential bound, cutting off within a classical region, charging omitted receivers, and selecting a single even annular rule by projection onto the attainable interval of operator values. It does not require a smooth approximation of the original state-dependent kernel in a uniform norm. The convention on classical derivatives and uniform paired small-increment tails matches the candidate. The normalization and relative openness stated in [T], Theorem 1, imply the critical-ratio remark. One could also infer a strict improvement at each fixed \(s\) directly from the scalar slack by taking \(R-1<1/(2s-\epsilon_s)\).
